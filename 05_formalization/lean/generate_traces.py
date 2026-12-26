"""Translate the four paper traces to Lean data. Lean rechecks all moves."""
from pathlib import Path
import json, sys
here = Path(__file__).resolve().parent
records = json.loads((here.parent / 'audit/s6-certificate.json').read_text())['profiles']
assert sorted((r['t'],r['p']) for r in records)==[(2,0),(2,1),(3,0),(3,1)]
for rec in records:
    t,p=rec["t"],rec["p"]
    tag=f'{t}{p}'
    rs=[]
    for rd in rec['rounds']:
        entries=[]
        for step in rd:
            w,(a,b)=step.split(':')
            entries.append('(['+','.join(w)+'],'+a+','+b+')')
        rs.append('[\n    '+',\n    '.join(entries)+']')
    data='[\n  '+',\n  '.join(rs)+']'
    source=f"""-- Generated from audit/s6-certificate.json by generate_traces.py
import Switch
namespace TwoStars.Switch
set_option maxHeartbeats 20000000
set_option maxRecDepth 20000

def rounds{tag} : List (List Step) := {data}

theorem replay{tag} : replay {t} {p} (lifts {t} {p}) rounds{tag} = true := by
  decide +kernel

theorem progress{tag} : Progress {t} {p} :=
  progress_of_replay _ _ _ replay{tag}
end TwoStars.Switch
"""
    path = here / f'Trace{tag}.lean'
    if '--check' in sys.argv:
        if path.read_text(encoding='utf-8') != source:
            raise ValueError(f'Lean data differ from certificate in {path.name}')
    else:
        path.write_text(source, encoding='utf-8', newline='\n')
