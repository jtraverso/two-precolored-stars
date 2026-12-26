"""Audit Corollary 3.2 over the 16 labeled families of Corollary 3.1."""
from collections import Counter
from itertools import permutations, product
import json

orders = frozenset(permutations(range(3)))
families = {orders} | {orders - {p} for p in orders}
families.update(frozenset(p for p in orders if p[i] != j)
                for i,j in product(range(3), repeat=2))
if len(families) != 16:
    raise ValueError('catalog')

def choices(F,G,h,pi):
    # Read g off the three desired images g(h(f(i))) = pi(i).
    good = []
    for f in F:
        g = [None]*3
        for i in range(3):
            g[h[f[i]]] = pi[i]
        if tuple(g) in G:
            good.append(''.join(map(str,f)))
    return sorted(good)

sizes = Counter()
equal = 0
for F,G,h,pi in product(families,families,orders,orders):
    n = len(choices(F,G,h,pi))
    if n < max(2, len(F) + len(G) - 6):
        raise ValueError((F,G,h,pi))
    equal += int(n == len(F) + len(G) - 6)
    sizes[n] += 1

missing = frozenset(p for p in orders if p[0] != 0)
witness = choices(missing,missing,(0,1,2),(1,0,2))
if witness != ['120','210'] or sum(sizes.values())!=9216:
    raise ValueError(witness)
print(json.dumps(dict(tested=sum(sizes.values()),by_size=dict(sorted(sizes.items())),
                      equality=equal,sharp_example=witness),indent=2))
