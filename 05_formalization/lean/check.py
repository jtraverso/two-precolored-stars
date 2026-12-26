"""Replay the pinned Galvin import closure and check the local root with an existing Mathlib cache."""
import os, re, subprocess, sys
from pathlib import Path

here = Path(__file__).resolve().parent
os.chdir(here)
cache = Path(sys.argv[1]).resolve()
toolchain = Path('lean-toolchain').read_text().strip()
assert (cache/'mathlib/lean-toolchain').read_text().strip() == toolchain
lean = Path(subprocess.check_output(['elan','which','lean'], text=True).strip())
out = here/'.build'
os.environ['LEAN_PATH'] = os.pathsep.join(map(str,[out]+[p/'.lake/build/lib/lean' for p in cache.iterdir() if p.is_dir()]))
done = {}
def compile_module(name):
    if name in done:
        return done[name]
    path = Path(name.replace('.','/')+'.lean')
    root = here if path.exists() else here/'vendor'
    source = root/path
    target = out/path.with_suffix('.olean')
    m = source.stat().st_mtime_ns
    for dep in re.findall(r'^(?:public |meta |private )*import ([\w.]+)',source.read_text(encoding='utf8'),re.M):
        if not dep.startswith(('Mathlib','Std','Lean.','Batteries')):
            m=max(m,compile_module(dep))
    if name=='Audit' or not target.exists() or target.stat().st_mtime_ns < m:
        target.parent.mkdir(exist_ok=True,parents=True)
        print('Checking', name, flush=True)
        result = subprocess.run([lean,'-j3','-o',target,path],cwd=root)
        if result.returncode:
            sys.exit(result.returncode)
    done[name]=target.stat().st_mtime_ns
    return done[name]
compile_module(sys.argv[2] if len(sys.argv)>2 else 'Audit')
