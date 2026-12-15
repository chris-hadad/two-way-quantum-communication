"""A local table that evades the two class projections, and adverse controls."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

CLASSES = [(0,), (1, 2), (3, 4)]
COLOR = {j: i for i, group in enumerate(CLASSES) for j in group}


def local():
    # Each conditional survivor row is sampled twice with replacement.
    masses = Counter()
    swapped = Counter()
    true = Counter()
    for i, j in permutations((1, 2)):
        rows = [
            (Q(3, 40), i, 0, {i: Q(1)}),
            (Q(3, 4), i, i, {0: Q(1, 5), j: Q(4, 5)}),
            (Q(1, 20), 0, i, {0: Q(1)}),
            (Q(1, 8), 0, 0, {i: Q(4, 5), j: Q(1, 5)}),
        ]
        for mass, cut, loss, row in rows:
            prob = {x: p / len(CLASSES[t]) for t, p in row.items() for x in CLASSES[t]}
            assert sum(prob.values()) == 1
            for e, x, w in product(CLASSES[loss], prob, prob):
                assert (COLOR[x] == cut) == (COLOR[w] == cut) != (COLOR[e] == cut)
                m = mass * prob[x] * prob[w] / (2 * len(CLASSES[loss]))
                true[e, x] += m
                a = tuple(sorted((e, x)))
                masses[a, w] += m
                swapped[e, x, w, cut] += m
    assert sum(masses.values()) == 1
    for (e, x, w, cut), m in swapped.items():
        assert m == swapped[e, w, x, cut]
    for a, b in combinations(range(5), 2):
        p = Q(0) if COLOR[a] == COLOR[b] else Q(1, 10) if a == 0 else Q(3, 20)
        assert true[a, b] == true[b, a] == p / 2
        for w in range(5):
            assert masses[(a, b), w] == p / 5
    print("two draws", len(swapped), "atoms, all ordered pairs and conditional sites")


def triangles():
    # Marginalizing the shared sign creates dependence on every pair of axes.
    p = (Q(1, 5), Q(1, 5), Q(3, 5))
    laws = [(p[0] + t, p[1] - t, p[2]) for t in (Q(1, 2000), Q(-1, 2000))]
    for q in laws:
        assert sum(q) == 1 and min(q) > 0
        assert sum((v - w) ** 2 / w for v, w in zip(q, p)) == Q(1, 400000)
    assert sum(q[0] ** 2 for q in laws) / 2 - p[0] ** 2 == Q(1, 2000) ** 2
    for n in (1, 2, 4, 6):

        def mass(word):
            return sum(prod(q[j] for j in word) for q in laws) / 2

        assert sum(mass(w) for w in product(range(3), repeat=n)) == 1
    print("shared bias, dependence and divergence allowance passed")


def competing():
    # A row in which the nonlinear rule forces two orientations at each
    # solution. There are four allowed actual sites, two of each color.
    row = [w for w in product((1, 2, 3, 4), repeat=3) if sum(j <= 2 for j in w) == 2]
    assert len(row) == 24 and Q(len(row), 20**3) == Q(3, 1000)
    for w in row:
        pairs = tuple((0, j) for j in w)
        valid = [x for x in product(*pairs) if sum(j in (1, 2) for j in x) == 2]
        assert len(valid) == 2
        assert all(all(x[i] == j for x in valid) for i, j in enumerate(w) if j in (1, 2))
    assert sum(Q(1, 4) * Q(2, 9) for _ in row) == Q(4, 3)
    # Every binary coloring misses at least a fifth on the dense law.
    edges = {
        (a, b): (0 if COLOR[a] == COLOR[b] else 2 if a == 0 else 3) for a, b in combinations(range(5), 2)
    }
    assert sum(edges.values()) == 20
    assert (
        min(
            sum(m for (a, b), m in edges.items() if labels[a] == labels[b])
            for labels in product((0, 1), repeat=5)
        )
        == 4
    )
    cycles = []
    for p in permutations(range(1, 5)):
        cycles.append(sum(edges[tuple(sorted((a, b)))] for a, b in zip((0,) + p, p + (0,))))
    assert (min(cycles), max(cycles)) == (7, 13)
    # Disjoint groups including the repeated six-flag test.
    assert comb(15, 1) ** 3 == 3375 and 10**3 * 125 == 125000
    print("forced positions, missed edges and all 24 oriented cycles checked")


if __name__ == "__main__":
    local()
    triangles()
    competing()
