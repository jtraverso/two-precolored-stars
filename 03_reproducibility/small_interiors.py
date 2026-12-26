"""Exhaust the interiors in Further questions, independently of the Lean proof."""
from collections import Counter
from itertools import permutations, product
import json


def interiors(n):
    # The first three vertices of each part carry the three ports in label order.
    assert n in (3, 4, 5)
    degrees = (3, 3, 3) + (4,) * (n - 3)

    def good(totals):
        # Fix the left vertices of a shore. Each right vertex may lie on
        # either side, so its minimum contribution is min(x, d-x).
        return sum(min(x, d - x) for x, d in zip(totals, degrees)) >= 3

    # Up to complementation we need at most two left vertices. An empty
    # left side gives at least one whole degree for every nonempty shore.
    rows = {d: [r for r in product(*(range(k + 1) for k in degrees))
                if sum(r) == d and good(r)] for d in set(degrees)}
    options = rows[3] + rows[4] if n > 3 else rows[3]
    pairs = {r: {s for s in options if good(tuple(a + b for a, b in zip(r, s)))}
             for r in options}

    def extend(prefix, remaining):
        i = len(prefix)
        for r in rows[degrees[i]]:
            if i == n - 1 and r != remaining:
                continue
            if not all(r in pairs[s] for s in prefix):
                continue
            rest = tuple(a - b for a, b in zip(remaining, r))
            if min(rest) < 0:
                continue
            if i == n - 1:
                yield prefix + (r,)
            else:
                yield from extend(prefix + (r,), rest)

    yield from extend((), degrees)


def identity_matrices(n):
    # A port color is a matching missing its two prescribed vertices.
    # The fourth color is a perfect matching. Addition in base 8 has
    # no carries since a cell gets at most four edges.
    sums = {0}
    for color in (0, 1, 2, None):
        ids = [i for i in range(n) if i != color]
        matchings = [sum(8 ** (n*i + j) for i, j in zip(ids, perm))
                     for perm in permutations(ids)]
        sums = {s + m for s in sums for m in matchings}
    return sums


def orbit(grid):
    # For up to five vertices per part, reversal generates every
    # permutation fixing the first three indices pointwise.
    def flip(rows):
        return rows[:3] + rows[3:][::-1]

    other = tuple(map(flip, grid))
    return {grid, flip(grid), other, flip(other)}


def missing_orders(grid, possible):
    n = len(grid)
    # Reindex the three right port columns to test all six orders.
    cols = [sum(grid[i][j] * 8 ** (n*i) for i in range(n)) for j in range(n)]
    tail = sum(cols[j] * 8 ** j for j in range(3, n))
    for order in permutations(range(3)):
        matrix = tail + sum(cols[j] * 8 ** i for i, j in enumerate(order))
        if matrix not in possible:
            yield order


def check(n):
    possible = identity_matrices(n)
    if n == 3:
        # Outside the cut hypothesis, the hexagon in Table 1 misses exactly 012.
        hexagon = ((1, 2, 0), (0, 1, 2), (2, 0, 1))
        assert list(missing_orders(hexagon, possible)) == [(0, 1, 2)]
    counts = Counter()
    labeled = 0
    for grid in interiors(n):
        labeled += 1
        group = orbit(grid)
        if grid == min(group):
            counts[len(group)] += 1
        for order in missing_orders(grid, possible):
            raise ValueError((grid, order))
    assert sum(k * v for k, v in counts.items()) == labeled
    return dict(side=n, matrices=labeled, orbits=sum(counts.values()),
                orbits_by_size=dict(sorted(counts.items())),
                orders_tested=6 * labeled, missing=0)


if __name__ == '__main__':
    print(json.dumps([check(n) for n in (3, 4, 5)], indent=2))
