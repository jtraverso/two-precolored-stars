"""Two Stars, Section 6, as a certo `ClosureSpec`: data only.

PRIVATE: the manuscript is under review. Nothing here goes into the public
certo repository.

Profile (t, p): the 6 - p original positions (the first left one is omitted when
p = 1), then t left cut positions and t - p right ones.
"""
from certo import ClosureSpec

PROFILES = [(3, 0), (2, 0), (3, 1), (2, 1)]
BASE = ("012120", "012201")


def closure_spec(t, p, **kw):
    n = 6 - p
    free = "abc"[:t - p]
    left, right = list(range(n, n + t)), list(range(n + t, n + 2 * t - p))
    return ClosureSpec(
        title="Two Stars, profile t={} p={}".format(t, p),
        positions=n + 2 * t - p, colours=4, responses="signed",
        signs=[1] * (3 - p) + [-1] * 3 + [1] * t + [-1] * (t - p),
        blocks=[b for b in (left, right) if b],
        targets=[z[p:] + z[:p] + free + free for z in BASE],
        initial={"distinct": left, "among": "targets"}, **kw)
