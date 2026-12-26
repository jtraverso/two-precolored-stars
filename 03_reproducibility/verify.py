"""Verify the paper package locally without changing the evidence."""
from pathlib import Path
from hashlib import sha256
import re,subprocess,sys,os,json,zipfile
from urllib.parse import unquote
import pymupdf
from xml.etree import ElementTree
if not __debug__:raise SystemExit('Run Python without -O')
root=Path(__file__).resolve().parents[1]
os.chdir(root)
f=Path("05_formalization")
a=Path("02_validation/v1.0")
def read(p):return Path(p).read_text(encoding="utf8")
def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def write(p,s):p.write_text(s,encoding="utf8",newline="\n")
def load(p):return json.loads(read(p))
def normalize(q):return unquote(q).replace('%28','(').replace('%29',')')
def formula(s):
 for x,y in [(' y ',' and '),(' tienen el mismo color',' have the same color'),('componentes de ','components of '),('colores iguales en los extremos','equal end colors'),('lados opuestos de la bipartición','opposite sides of the bipartition'),('Primero','First'),('Segundo','Second')]:
    s=s.replace('\\text{'+x+'}','\\text{'+y+'}')
 return re.findall(r'\$\$.*?\$\$|\$[^$]+\$',s,re.S)
refresh='--record' in sys.argv
output=subprocess.check_output([sys.executable,'-X','utf8',f/'verify.py']).decode().replace('\r','')
print(output)
if refresh:write(a/'replay.txt',output)
else:assert output==read(a/'replay.txt')
meta=load(f/'FREEZE.json')
z=f/meta['archive']
assert sha(z)==meta['sha256']
with zipfile.ZipFile(z) as arc:
 assert not arc.testzip() and len(arc.namelist())==len(set(arc.namelist()))==meta['files']
 for key in arc.namelist():assert arc.read(key)==(f/key).read_bytes(),key
 assert len([k for k in arc.namelist() if k.startswith('lean/') and k.endswith('.lean')])==95
sample=json.loads(subprocess.check_output([sys.executable,'03_reproducibility/small_interiors.py']))
assert [(r['side'],r['matrices'],r['orbits'],r['orders_tested'],r['missing']) for r in sample]==[
    (3,1,1,6,0),(4,159,159,954,0),(5,47091,11895,282546,0)]
assert sample[-1]['orbits_by_size']=={'1':9,'2':231,'4':11655}
assert sum(r['orders_tested'] for r in sample)==283506
if refresh:write(a/'small_interiors.json',json.dumps(sample,indent=2)+'\n')
else:assert load(a/'small_interiors.json')==sample
print('PASS small interiors, 47,251 matrices and 283,506 order tests')
results={}
m=Path('01_manuscript')
for dir,stem,count in [(m,'stars',2),(f,'companion',1),(Path('06_proof_ledger'),'ledger',0)]:
 en,es=[read(dir/(stem+'-'+lang+'.md')) for lang in ['en','es']]
 assert formula(en)==formula(es),(stem,'math parity')
 assert re.findall(r'\d+',en)==re.findall(r'\d+',es),(stem,'number order')
 assert re.findall(r'`[^`]*`',en)==re.findall(r'`[^`]*`',es),(stem,'code')
 assert re.findall(r'^#+ .*?(\d+(?:\.\d+)?)\b',en,re.M)==re.findall(r'^#+ .*?(\d+(?:\.\d+)?)\b',es,re.M),stem
 if stem=='stars':
    assert en.split('## References')[1]==es.split('## Referencias')[1]
    assert len(re.findall('^#### ',en,re.M))==8
 for lang in ['en','es']:
    name=stem+'-'+lang
    md,tex,pdf=[dir/(name+'.'+ext) for ext in ['md','tex','pdf']]
    src=read(md)
    assert not re.search(r'\b(?:(?i:private draft|v0\.[56])|TODO|FIXME|TBD)\b|undefined|\?\?',src)
    log=a/(name+'.log')
    assert not re.search(r'Overfull|Missing character|Warning:|LaTeX Error|Undefined control sequence|^! ',read(log),re.M),name
    figs=re.findall(r'!\[.+?\]\((figures/[^)]+)\)',src)
    assert len(figs)==count and read(tex).count(r'\begin{figure}')==count
    for g in figs:
        ElementTree.parse(dir/g)
        assert g[:-4]+'.tex' in read(tex)
    assert read(tex).count(r'\begin{table}')==(3 if stem=='stars' else 0)
    with pymupdf.open(pdf) as d:
        links=set(normalize(l['uri']) for pg in d for l in pg.get_links() if 'uri' in l)
        want={normalize(y) for y in re.findall(r'\]\(((?:https://|mailto:).*?)\)(?=,| ·|  |\n|$)',src)}
        assert len(want)==(24 if stem=='stars' else 4) and want==links,(name,len(want),want-links,links-want)
        assert d.metadata['title']==src.splitlines()[0][2:]
        assert d.metadata['author']=='Juan Pablo Traverso Gianini'
        assert ('palettes' if lang=='en' else 'paletas') in d.metadata['keywords']
        if stem=='stars':
            assert 'https://github.com/jtraverso/two-precolored-stars/blob/main/05_formalization/companion-'+lang+'.pdf' in links
            assert 'https://doi.org/10.37236/6303' in links
        assert all(len(pg.get_text().strip())>250 for pg in d),name
        assert all(27 < box[0] and box[2] < pg.rect.width-27 and box[1]>15 and box[3]<pg.rect.height-9 for pg in d for box in pg.get_text('blocks')),name
        assert len([p for p in d if len(p.get_drawings())>=14])>=count
        text='\n'.join(p.get_text() for p in d)
        assert all(v in text for v in ('Preprint 1.0','25645081','Juan Pablo Traverso Gianini'))
        assert not any(v in text for v in ('\ufffd','??','Private draft'))
        if stem=='stars':
            assert 'Paper.lean' in text and '05_formalization' in text
            assert d.embfile_names()==[z.name] and d.embfile_get(z.name)==z.read_bytes()
            assert all('['+str(j)+']' in text for j in range(1,20))
        results[name]=dict(pages=len(d),figures=count,formula_segments=len(formula(src)),unique_links=sorted(links),sha256={p.as_posix():sha(p) for p in [md,tex,pdf,log]+[dir/g for g in figs]+[dir/(g[:-4]+'.tex') for g in figs]})
    print('PASS',name,results[name]['pages'],'pages',len(want),'links')
report={'status':'PASS','version':'1.0','documents':results,'archive_sha256':sha(z),'records':{p.as_posix():sha(p) for p in [a/'small_interiors.json',f/'audit/freeze.json',f/'audit/lean.log',f/'lean/Paper.lean',f/'audit/s6-certificate.json',f/'verify.py',*sorted(Path('03_reproducibility').glob('*.py')),Path('03_reproducibility/layout.tex')]}}
if refresh:write(a/'report.json',json.dumps(report,indent=2,ensure_ascii=False)+'\n')
else:
 assert load(a/'report.json')==report
 manifest=Path('04_integrity/SHA256SUMS')
 files={p.as_posix() for p in Path('.').rglob('*') if p.is_file() and not {'.git','__pycache__','.build','vendor'}.intersection(p.parts) and p!=manifest}
 rows={s[66:]:s[:64] for s in read(manifest).splitlines()}
 assert set(rows)==files,(files-set(rows),set(rows)-files)
 for path,h in rows.items():assert sha(path)==h,path
 print('PASS SHA-256',len(files),'files')
