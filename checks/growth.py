"""Rational checks for the connected matching construction and its limits."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod

if not __debug__:
    raise SystemExit("Enable assertions.")

F = (1, -1, 0, 0, 0)
C = Q(121, 320)
T = Q(1, 125000)
MU = 64 * C * T
LAMBDA = C * T * T
Q0 = LAMBDA / 27
COVER = 1 - T / 1728
R = Q(38, 100) * T


def logs(x):
    z = (x - 1) / (x + 1)
    assert isinstance(z, Q) and 0 < z < Q(1, 2)
    lo = sum(2 * z**j / j for j in range(1, 81, 2))
    return lo, lo + 2 * z**81 / (81 * (1 - z**2))


def constants():
    alpha = Q(40546510, 10**8)
    assert alpha < logs(Q(3, 2))[0]
    assert C / (1 - R) ** 3 < Q(38, 100)
    assert 3 * Q(38, 100) / (1 - R) ** 4 < 2
    assert 4 * C + (2 * Q(38, 100)) ** 2 / (2 * (1 - 2 * R)) < 4
    assert MU * COVER + Q0 == MU
    a = C * (Q(1, 27) + 4 * Q0) + C**2 * (Q(8, 27) + 4 * Q0) / (
        2 * (1 - R) ** 6 * (1 - R**2) ** 2
    )
    b = (MU * (Q(5, 4) ** 3 - 1) + (1 + MU / 4) ** 3) / (54 * (1 - T**2))
    k = (1 - 4 * Q0) * (alpha * 9 * C / 27 + C**2 / 54) - a
    coef = (1 - 4 * MU) * k - b
    assert k > 0 and coef > Q(2722, 10**8)
    assert 2 * Q(27, 10**6) > Q(112, 100) * Q(4812, 10**8)
    log2_lo, log2_hi = logs(Q(2))
    assert Q(2, 3) * Q(27, 10**6) * T**2 > Q(166, 10**17) * log2_hi
    assert 3 * Q(38, 100) / (1 - R) ** 4 < Q(125, 100)
    assert 1 + C / (1 - R) ** 3 < Q(14, 10)
    assert C * Q(125, 100) + Q(14, 10) * C * T / (1 - R) ** 3 < Q(48, 100)
    error = Q(14, 10) * Q(48, 100) + Q(14, 10) ** 3 / 2
    error += Q(28, 10) ** 3 / (3 * (1 - Q(28, 10) * T))
    assert error < 10
    delta = (2 * (9 * logs(Q(3, 2))[1] - 1) * C - 7 * C * C - 1) / 54
    assert Q(2, 3) * (delta + 10 * T) * T**2 < Q(789, 10**17) * log2_lo
    p = Q(1, 3) + MU / 6
    d = (1 - p) * logs((1 - p) * Q(5, 3))[0] - p * logs(Q(2, 5) / p)[1]
    assert p < Q(2, 5) and d > Q(945, 100000)
    assert logs(Q(5, 2))[1] - d < Q(13083, 10000) * log2_lo
    print("Coefficient lower bound, initial cost lower bound", float(coef), float(d))


def local():
    for small in ((3, 4), (0, 4), (1, 4)):
        cells = [
            (x, e) for x, e in permutations(range(5), 2) if (x in small) != (e in small)
        ]
        assert len(cells) == 12
        totals = [0] * 6
        for row in product(cells, repeat=3):
            u = prod(F[x] for x, e in row)
            v = prod(F[x] + F[e] for x, e in row)
            g = sum(1 if x not in small else -1 for x, e in row)
            marked_loss = int(all(F[e] for x, e in row))
            data = [u * v, v**2, u, g * u, u**2, marked_loss]
            totals = [x + y for x, y in zip(totals, data)]
            if small == (3, 4):
                assert u * v == abs(u)
                if marked_loss:
                    assert u == 0 and abs(v) == 1
        if small == (3, 4):
            assert totals == [64, 512, 0, 0, 64, 64]
        else:
            s = -F[small[0]]
            assert s * totals[2] == -1 and s * totals[3] == 15
            assert totals[4] == totals[5] == 125
    print("Main and split moments on actual ordered triples passed.")


def network(prism):
    vertices = range(2 * prism) if prism else range(4)
    if prism:
        pairs = [(i, (i + 1) % prism) for i in range(prism)]
        pairs += [(a + prism, b + prism) for a, b in pairs]
        pairs += [(i, i + prism) for i in range(prism)]
    else:
        pairs = list(combinations(vertices, 2))
    return tuple(frozenset(i for i, p in enumerate(pairs) if j in p) for j in vertices)


def matchings(graph):
    out = [frozenset()]
    for j in graph:
        out += [k | {j} for k in out if all(j.isdisjoint(e) for e in k)]
    return out


def check(graph):
    m = len(graph)
    n = len(set.union(set(), *graph))
    assert 3 * m == 2 * n
    assert all(len(j) == 3 for j in graph)
    assert all(len(i & j) <= 1 for i, j in combinations(graph, 2))
    pool = matchings(graph)
    normal = sum(MU ** len(k) for k in pool)
    z = total = touched = free = positions = indicators = Q()
    for k in pool:
        hit = set.union(set(), *k)
        prior = MU ** len(k)
        indicators += prior * sum(Q(5, 4) ** len(hit & e) for e in graph)
        eligible = [e for e in graph if not hit & e]
        for a in matchings(eligible):
            w = (MU * COVER) ** len(k) * Q0 ** len(a)
            z += w
            total += w * len(k)
            free += w * len(eligible)
            used = set.union(set(), *a)
            untouched = [j for j in eligible if not j & used]
            touched += w * len(untouched)
            positions += w * (3 * len(a) + len(k) * 15 * T / (1728 * COVER))
    assert z == normal
    assert total == MU * COVER * touched
    assert touched >= (1 - 4 * Q0) * free >= (1 - 4 * Q0) * (1 - 4 * MU) * m * z
    assert positions == 18 * Q0 * touched
    assert indicators <= m * z * (MU * (Q(5, 4) ** 3 - 1) + (1 + MU / 4) ** 3)
    # Hostile activities, including assignments not generated by real words.
    for signs in product((-1, 1), repeat=m):
        u = {j: C * T * s for j, s in zip(graph, signs)}
        terms = [prod(u[j] for j in k) for k in pool]
        h = sum(terms)
        assert h > 0
        for j in graph:
            den = sum(p for p, k in zip(terms, pool) if j not in k)
            assert den > 0 and abs(h - den) <= R * den
    print("Axes, triples, matchings, adverse assignments", n, m, len(pool), 2**m)


if __name__ == "__main__":
    constants()
    local()
    for size in (0, 3, 4, 5):
        check(network(size))
