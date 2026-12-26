"""Verify the integrated traces and measure sensitivity to single-step omissions."""
import json
from pathlib import Path
from build import closure, LIM, Certificate, closure_spec, closure_model, verify, same_obligation
from certo import closure as C
from hashlib import sha256

here = Path(__file__).resolve().parent
traces = json.loads((here.parent/'audit/s6-certificate.json').read_text('utf8'))
results = []
for rec in traces['profiles']:
    t, p = rec['t'], rec['p']
    data = (here/'certs'/f'short_{t}{p}.json').read_bytes()
    cert = Certificate.from_dict(json.loads(data))
    spec = closure_spec(t,p)
    fresh = closure(spec,LIM)
    if fresh.certificate is None or fresh.certificate.payload['rounds'] != rec['rounds']:
        raise ValueError(('regeneration',t,p))
    old = Certificate.from_dict(json.loads((here/'certs'/f'imported_{t}{p}.json').read_bytes()))
    if not verify(old).ok or not same_obligation(old,spec)['same']:
        raise ValueError(('imported',t,p))
    v = verify(cert)
    if not (v.ok and v.degree == 'complete' and v.solver_free
            and same_obligation(cert, closure_spec(t,p))['same'] is True
            and cert.payload['rounds'] == rec['rounds']):
        raise ValueError((t,p))
    model = C.WordModel(closure_model(t,p))
    targets = set(model.targets())
    rounds = C.read_rounds(rec['rounds'])
    def complete(rs):
        replay = C.replay(model, [x for x in rs if x])
        return replay['problem'] is None and targets <= set(replay['excluded'])
    if not complete(rounds):
        raise ValueError('full trace')
    required = optional = required_targets = mergers = 0
    for j,rd in enumerate(rounds):
        for i,(word,mv) in enumerate(rd):
            changed = [list(x) for x in rounds]
            changed[j].pop(i)
            if complete(changed):
                optional += 1
            else:
                required += 1
                required_targets += word in targets
        if j:
            mergers += not complete(rounds[:j-1]+[rounds[j-1]+rd]+rounds[j+1:])
    if required_targets != rec['targets'] - rec['initial_forbidden']:
        raise ValueError('missing omission failure')
    results.append(dict(t=t,p=p,required=required,optional=optional,
        target_omissions_rejected=required_targets,mergers=len(rounds)-1,
        mergers_rejected=mergers,sha256=sha256(data).hexdigest()))
for graph in json.loads((here.parent/'audit/report.json').read_bytes())['examples']:
    for entry in graph['results']:
        pi = ''.join(map(str,entry['permutation']))
        file = here/'certs'/f"extremal_{graph['signatureCount']}_{pi}.json"
        cert = Certificate.from_dict(json.loads(file.read_bytes()))
        if not verify(cert).ok or cert.kind != ('cnf_model' if entry['realizable'] else 'drat'):
            raise ValueError(file.name)
print(json.dumps(results,indent=2))
