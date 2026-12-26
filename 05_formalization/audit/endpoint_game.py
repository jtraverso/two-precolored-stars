"""Bounded minimax test of the endpoint rule with one path per move.
Pairings can vary adversarially at each move, without a fixed underlying graph.
This does not give a lower bound on distances between graph colorings.
"""
from functools import lru_cache
from itertools import permutations, combinations
from single_path import rows, matchings
import json

maps = [str.maketrans("0123",''.join(p)) for p in permutations("0123")]
def normal(s):
    pairs = sorted(zip(s[:3],s[3:6]))
    return (''.join(a for a,b in pairs)+''.join(b for a,b in pairs)
            +''.join(sorted(s[6:9]))+''.join(sorted(s[9:])))
@lru_cache(None)
def representative(s):
    flip = s[3:6]+s[:3]+s[9:]+s[6:9]
    return min(normal(r.translate(p)) for r in (s,flip) for p in maps)
@lru_cache(None)
def adversary(s,ab):
    I = [i for i,c in enumerate(s) if c in ab]
    sw = str.maketrans(ab,ab[::-1])
    def outcome(i,j):
        v = list(s)
        v[i],v[j] = s[i].translate(sw),s[j].translate(sw)
        return representative(normal(''.join(v)))
    return sorted({tuple(sorted({outcome(i,j) for i,j in matching}))
                   for matching in matchings(s,I)},key=lambda z:(len(z),z))
@lru_cache(None)
def force(s,d):
    if s in ('012120012012','012120013013'): return True
    if not d:return False
    for a,b in combinations('0123',2):
        if all(any(force(t,d-1) for t in opts) for opts in adversary(s,a+b)):
            return True
    return False

results={}
for k in 'ABCDJKL':
    s=representative(rows[k][0])
    results[k]=next(d for d in range(7) if force(s,d))
print(json.dumps(results,indent=2))
