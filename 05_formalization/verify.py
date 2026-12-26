"""Check the finite replay, the local Lean audit output, and preprint metadata."""
import json, subprocess, re, sys
from pathlib import Path
from hashlib import sha256
import os
os.chdir(Path(__file__).resolve().parent)
def require(ok, what):
    if not ok:
        raise ValueError(what)

paper=Path('../01_manuscript/stars-en.md').read_text(encoding='utf8')
require(not re.search(r'^\$$',paper,re.M) and paper.count('$')%2 == 0 and '\t' not in paper, 'math delimiters or tabs')
body,refs=paper.split('## References')
require(set(re.findall(r'\[(\d+)[,\]]',body)) == set(re.findall(r'^\[(\d+)\]',refs,re.M)) == set(map(str,range(1,20))), 'references')
subprocess.run([sys.executable, 'lean/generate_traces.py', '--check'], check=True)
report=json.loads(subprocess.check_output(['node','audit/check.js']))
require(report==json.loads(Path('audit/report.json').read_text()), 'S6 report differs')
for r in report['s6']:
    values=[r[k] for k in ['targets','initial','deletions','pairings','switchAttempts']]
    row='| $(%d,%d)$ | '%(r['t'],r['p'])+' | '.join(f'{n:,}' for n in values)+' |'
    require(row in paper and r['remaining']==0, row)
for ex in report['examples']:
    perms=[''.join(map(str,w['permutation'])) for w in ex['results'] if w['realizable']]
    require(len(perms)==ex['signatureCount'],ex['name'])
    if len(perms)!=6:
        require(', '.join(perms) in paper, ex['name'])
print('PASS manuscript table, citations and finite replay')
def load(path):
    return json.loads(Path(path).read_bytes())

companion=Path('companion-en.md').read_text(encoding='utf8')
expect=['theorem_1_1','lemma_1_2','lemma_2_1','lemma_2_2','corollary_3_1','corollary_3_2','lemma_4_1','theorem_7_1']
require(re.findall(r'^theorem (\w+)',Path('lean/Paper.lean').read_text(encoding='utf8'),re.M)==expect,'Paper roster')
require(all(name in companion for name in expect),'companion index')
for source in [paper,companion]:
    require('Preprint 1.0' in source and '10.5281/zenodo.25645081' in source,'metadata')
    require(all(((Path('../01_manuscript') if source==paper else Path('.'))/f).is_file() for f in re.findall(r'\]\((figures/\w+.svg)\)',source)),'figures')
check=load('certo/report.json')
require(check['ok'] and check['certo']=='0.41.0','CERTO record')
totals=[0]*5
for r,crt,rec,neg in zip(report['s6'],check['profiles'],load('audit/s6-certificate.json')['profiles'],load('audit/negative.json'),strict=True):
    tag=f"{r['t']}{r['p']}"
    f=Path(f'certo/certs/short_{tag}.json')
    require(neg['sha256']==sha256(f.read_bytes()).hexdigest(),tag)
    require(load(f)['payload']['rounds']==rec['rounds'],tag+' short rounds')
    require(neg['optional']==0 and neg['required']==r['deletions'],tag+' omissions')
    for i,(key,other) in enumerate(zip(['targets','initial','deletions','pairings','switchAttempts'],['targets','initial','exclusions','responses','choices'])):
        require(r[key]==crt['short'][other],key)
        totals[i]+=r[key]
require(totals==[88,32,93,1342,8102] and '| Total | '+' | '.join(f'{n:,}' for n in totals)+' |' in paper,'totals')
for x,y in zip(report['examples'],check['extremal'],strict=True):
    require(sorted(y['orders'])==sorted(w['permutation'] for w in x['results'] if w['realizable']),x['name'])
print('PASS CERTO traces, three examples and counts')
require(load('audit/joins.json')==json.loads(subprocess.check_output([sys.executable,'audit/joins.py'])),'joins')
print('PASS 9,216 labeled joins including the two-order example')
paths=load('audit/single_path.json')
require(paths==json.loads(subprocess.check_output([sys.executable,'audit/single_path.py'])),'table replay')
depth={'A':0,'B':0}
for k,v in paths.items():
    w=v['word']
    require('| $'+k+f"$ | {w[:3]} {w[3:6]} | {w[6:9]} | {w[9:]} | {v['colors']} |" in paper,k)
    cut=dict(C='00',D='33',E='30',F='30',G='30',H='22',I='11',J='33',K='00',L='33')
    row=next(l for l in paper.splitlines() if l.startswith('| $'+k+'$ |'))
    for pair,choice in v['paths'].items():
        x,y=cut[k]
        label=pair.replace('x','x_'+x).replace('y','y_'+y).replace('13','(1,3)')
        require(label+r'\to '+choice['to']+'$' in row,(k,pair))
        require(choice['reverse']==(k=='J' and pair=='1x'),(k,choice))
        line=next(l for l in companion.splitlines() if re.search(r'(?:^|&)\s*'+k+r'&',l))
        require(choice['rename'] in line,(k,choice))
    depth[k]=1+max(depth[p['to']] for p in v['paths'].values())
require(max(depth.values())==5 and sum(r['pairings'] for r in paths.values())==202,'single paths')
print('PASS single path coverage, 202 pairings and depth 5')
for stem,file in [('Checks','supplement'),('SinglePath','single_lean')]:
    src=Path(f'supplement/{stem}.lean').read_text(encoding='utf8')
    out=Path(f'audit/{file}.log').read_text(encoding='utf8')
    got=re.findall(r"'([^']+)' depends on axioms: \[([^\]]+)\]",out)
    require([n for n,_ in got]==re.findall(r'^#print axioms (\S+)',src,re.M) and
            len(got)==(3 if stem=='Checks' else 2) and not re.search('error:|warning:',out) and
            all(set(a.split(', ')) <= {'propext','Classical.choice','Quot.sound'} for _,a in got),file)
print('PASS five supplementary axiom records')
if not Path('audit/lean.log').exists():
    raise SystemExit('Awaiting audit/lean.log from the clean build')
log=Path('audit/lean.log').read_text(encoding='utf-8-sig')
names=re.findall(r'^#print axioms (\S+)', Path('lean/Audit.lean').read_text(),re.M)
observed=re.findall(r"'([^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)",log)
require(names==[n for n,_ in observed] and len(set(names))==len(names)>0, 'incomplete axiom report')
require(len(names)==362 and names[-8:]==['TwoStars.Paper.'+x for x in expect],'audit roster')
require(not re.search(r'error:|warning:|sorryAx|native_decide',log),'diagnostics')
axioms={a.strip() for _,entry in observed for a in entry.split(',') if a.strip()}
require(axioms <= {'propext','Classical.choice','Quot.sound'}, str(axioms))
sources=list(Path('lean').glob('*.lean'))
roots={'Pole.avoidance','Pole.classification','Pole.sharp','Pole.catalog_size',
       'Pole.in_catalog','Pole.realize_catalog','Pole.joining','Palette.six_palettes'}
require({'TwoStars.' + n for n in roots} <= set(names), 'missing graph theorem in audit')
local={f.stem:f for f in sources}
seen=set()
def visit(name):
    if name in seen or name not in local:
        return
    seen.add(name)
    for dep in re.findall(r'^import ([\w.]+)',local[name].read_text(encoding='utf8'),re.M):
        visit(dep)
visit('Audit')
require(seen == set(local), 'local files outside the audit import closure: '+str(set(local)-seen))
print('PASS all',len(seen),'local Lean files in audit import closure and eight required endpoints')
for f in sources:
    require(not re.search(r'\b(sorry|admit|axiom|native_decide)\b',f.read_text(encoding='utf8')),str(f))
print('PASS recorded audit of',len(names),'declarations, including',sum(n.startswith('TwoStars.') for n in names),'local')
print('Axioms:',sorted(axioms))
freeze=json.loads(Path('audit/freeze.json').read_text())
require(freeze['status']=='PASS' and freeze['empty_project_build'] and freeze['unchanged'], 'clean build')
require(freeze['counts']==len(names) and freeze['axioms']==sorted(axioms), 'freeze audit mismatch')
require(freeze['log_sha256']==sha256(Path('audit/lean.log').read_bytes()).hexdigest(), 'log hash')
lock=json.loads(Path('lean/galvin.json').read_text())
require(lock['revision']==freeze['galvin_source'], 'dependency revision')
files={f.name for f in sources} | {'vendor/'+k for k in lock['blobs'] if k.endswith('.lean')}
require(set(freeze['sources'])==files and len(files)==108, 'incomplete source manifest')
require(set(freeze['results'])=={k.removeprefix('vendor/')[:-5].replace('/','.') for k in files}, 'module names')
for k, record in freeze['results'].items():
    require(record['returncode']==0 and re.fullmatch('[0-9a-f]{64}', record['sha256']),k)
    obj=Path('lean/.build',*k.split('.')).with_suffix('.olean')
    if obj.exists():
        require(sha256(obj.read_bytes()).hexdigest()==record['sha256'],str(obj))
for file, digest in freeze['sources'].items():
    path=Path('lean')/file
    if path.parent.name=='lean' or Path('lean/vendor').exists():
        require(sha256(path.read_bytes()).hexdigest()==digest,file)
print('PASS clean project record, 108 module results, available source/object hashes and bound axiom log')

