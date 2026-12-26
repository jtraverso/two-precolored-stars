"""Clean project + Galvin build. Supply a pinned, already built package directory."""
import os, re, sys, hashlib, json, subprocess, time
from pathlib import Path
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED

here = Path(__file__).resolve().parent
os.chdir(here)
audit = here.parent / 'audit'
cache = Path(sys.argv[1]).resolve()
out = here / '.build'
if out.exists():
    raise SystemExit('Use a fresh directory without lean/.build')
pin = 'c55e6e786f49471c72fbddbec5415808896aec1e'
if subprocess.check_output(['git','-C',cache/'mathlib','rev-parse','HEAD'],text=True).strip()!=pin:
    raise SystemExit('Unexpected mathlib revision')
if Path('lean-toolchain').read_text().strip()!=(cache/'mathlib/lean-toolchain').read_text().strip():
    raise SystemExit('Unexpected toolchain')
lean = Path(subprocess.check_output(['elan','which','lean'], text=True).strip())
env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str,[out]+[p/'.lake/build/lib/lean' for p in sorted(cache.iterdir()) if p.is_dir()])))
def stamp(): return datetime.now(timezone.utc).isoformat()
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save():
    tmp=audit/'freeze.tmp'
    tmp.write_text(json.dumps(report,indent=2)+'\n',encoding='utf8',newline='\n')
    tmp.replace(audit/'freeze.json')
src={}
for base in (here, here/'vendor'):
    for f in (base.glob('*.lean') if base==here else base.rglob('*.lean')):
        name='.'.join(f.relative_to(base).with_suffix('').parts)
        if name in src: raise ValueError(name)
        src[name]=f
deps={n:set(re.findall(r'^(?:public |meta |private )*import ([\w.]+)',f.read_text(encoding='utf8'),re.M)) & src.keys() for n,f in src.items()}
def closure(n,seen):
    if n in seen: return
    seen.add(n)
    for m in deps[n]: closure(m,seen)
seen=set()
closure('Audit',seen)
if seen!=src.keys():raise ValueError(src.keys()-seen)
def hashes():return {p.relative_to(here).as_posix():digest(p) for p in sorted(src.values())}
report=dict(status='RUNNING',start=stamp(),lean=subprocess.check_output([lean,'--version'],text=True).strip(),
            mathlib_cache=pin,galvin_source='84dcda4c2a760f2b52b7e813affe7e6968f8bfce',
            empty_project_build=True,workers=4,threads=3,sources=hashes(),results={})
out.mkdir()
save()
def build(n):
    start=time.monotonic()
    p=src[n]
    rel=Path(*n.split('.')).with_suffix('.lean')
    obj=out/rel.with_suffix('.olean')
    obj.parent.mkdir(parents=True,exist_ok=True)
    run=subprocess.run([lean,'-j3','-o',obj,rel],cwd=here if p.parent==here else here/'vendor',env=env,
        stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    log=run.stdout.decode('utf8').replace('\r\n','\n')
    if n=='Audit' or log:
        (audit/('lean.log' if n=='Audit' else n+'.log')).write_text(log,encoding='utf8',newline='\n')
    if run.returncode or not obj.exists() or re.search(r'error:|warning:|sorryAx|native_decide',log):raise RuntimeError(n+' '+log[:500])
    return dict(seconds=round(time.monotonic()-start,2),sha256=digest(obj),returncode=0)
try:
    done=report['results']
    pending=set(src)
    active={}
    with ThreadPoolExecutor(4) as pool:
        while pending or active:
            for n in sorted(k for k in pending if deps[k]<=done.keys())[:4-len(active)]:
                pending.remove(n)
                active[pool.submit(build,n)]=n
            if not active:raise ValueError('cycle')
            for f in wait(active,return_when=FIRST_COMPLETED).done:
                n=active.pop(f)
                done[n]=f.result()
                print(len(done),len(src),n,stamp(),flush=True)
                save()
    report['unchanged']=hashes()==report['sources']
    if not report['unchanged']:raise ValueError('source changed')
    names=re.findall(r'^#print axioms (\S+)',src['Audit'].read_text(),re.M)
    obs=re.findall(r"'([^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)",(audit/'lean.log').read_text(encoding='utf8'))
    axs=sorted({a.strip() for _,v in obs for a in v.split(',') if a.strip()})
    if names!=[n for n,_ in obs] or len(set(names))!=362 or axs!=['Classical.choice','Quot.sound','propext']:raise ValueError('axiom audit')
    report.update(status='PASS',axioms=axs,counts=len(names),log_sha256=digest(audit/'lean.log'))
except BaseException as error:
    report.update(status='FAILED',failure=str(error))
    raise
finally:
    report['end']=stamp()
    save()
