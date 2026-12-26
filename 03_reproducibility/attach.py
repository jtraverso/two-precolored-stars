"""Build the portable source archive and attach it to both manuscript PDFs."""
from hashlib import sha256
import json,zipfile
from pathlib import Path
import pymupdf
root=Path(__file__).resolve().parents[1]
f=root/'05_formalization'
z=f/'TwoStars-Lean-v1.0.zip'
record=json.loads((f/'audit/freeze.json').read_bytes())
files=[p for p in f.rglob('*') if p.is_file() and p.relative_to(f).parts[0] in ('lean','audit','supplement','certo','verify.py','README.md','LICENSE') and not {'.build','vendor','__pycache__'}.intersection(p.parts)]
with zipfile.ZipFile(z,'w') as a:
 for p in sorted(files):
    i=zipfile.ZipInfo(p.relative_to(f).as_posix(),date_time=(2026,12,26,0,0,0))
    i.create_system=3
    i.external_attr=0o100644<<16
    a.writestr(i,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
digest=sha256(z.read_bytes()).hexdigest()
meta=dict(status='PASS',version='1.0',archive=z.name,sha256=digest,files=len(files),project=95,dependency=13,queried=record['counts'],axioms=record['axioms'],lean=record['lean'],mathlib_cache=record['mathlib_cache'],galvin_source=record['galvin_source'],build='audit/freeze.json',log_sha256=record['log_sha256'])
(f/'FREEZE.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf8',newline='\n')
for p in (root/'01_manuscript').glob('stars-??.pdf'):
 with pymupdf.open(p) as d:
    if d.embfile_names() and d.embfile_get(z.name)==z.read_bytes():continue
    if d.embfile_names():
        assert d.embfile_names()==[z.name]
        d.embfile_del(z.name)
    d.embfile_add(z.name,z.read_bytes(),filename=z.name,desc="Lean source, certificates and audit records")
    data=d.tobytes(garbage=3,deflate=True)
 with pymupdf.open(stream=data,filetype='pdf') as d: assert d.embfile_get(z.name)==z.read_bytes()
 p.write_bytes(data)
print('Attached',z.name,digest)
