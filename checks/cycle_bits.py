"""Exact threshold checks and finite controls for the replica inequalities."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import fsum, log2


SITES = tuple(range(5))
EDGES = tuple(combinations(SITES, 2))
U = Q(1017, 1000)
T = 2 * U**3 - U**2 + 3 * U - 3
Z2 = (2 + 3 / T) / 5
Z0 = (3 + 2 * U**2) / 5


def thresholds():
    a = Q(317, 500)
    b = 1 - a
    x = Q(955248, 10**6)
    y = Q(896051, 10**6)
    assert x**12 > b / a and y**12 > 2 * b**2
    v = (2 * x + y + 2) / 2
    assert 3**1625 * b**150 > 2**81 * v**1800
    assert T > U**2 and Z0 > Z2 and Z0 == (T / U + U + 3 / U) / 5
    assert Z2**27 * Z0**123 * Q(5, 2)**150 < 3**125
    print("exact certificates passed")
    print("rounded color bound", 65 * log2(3) / 6 + log2(b) - 12 * log2(v))
    print("atom divergence bound", -(9 * log2(Z2) + 41 * log2(Z0)) / 50)
    print("gap allowed", log2(5 / 2) - 5 * log2(3) / 6)


def fg(a, w, pair):
    k = len(set(a).intersection(pair))
    f = int(k == 2 and w not in pair) - int(k == 1 and w in pair and w not in a)
    g = (2 * (k == 1 and w in a and w in pair)
         + 2 * (k == 0 and w in pair) - (k == 1))
    return f, g


def local_cases():
    triples = [(e, x, w) for e, x, w in product(SITES, repeat=3)
               if x != e and w != e]
    for pair in EDGES:
        for a in EDGES:
            z = sum(T**(-f) * U**g for f, g in (fg(a, w, pair) for w in SITES)) / 5
            assert z == (Z2 if a == pair else Z0)
        for e, x, w in triples:
            sum_f = sum_g = exceptional = orientation = 0
            for i, j in ((x, w), (w, x)):
                a = (e, i)
                mixed = (e in pair) != (i in pair)
                f, g = fg(a, j, pair)
                sum_f += f
                sum_g += g
                exceptional += mixed and i in pair and j in pair and i != j
                orientation += mixed * (2 * (i in pair) - 1)
            assert sum_f == -exceptional
            assert sum_g == orientation - 2 * exceptional
    for order in permutations(SITES):
        # Determine membership from actual adjacent pairs in the order.
        cycle = {frozenset(p) for p in zip(order, order[1:] + order[:1])}
        for e, x, w in triples:
            mismatch = (frozenset((e, x)) in cycle) != (frozenset((e, w)) in cycle)
            i, j, k = [order.index(v) for v in (e, x, w)]
            assert mismatch == (((i + j - 2 * k) % 5 == 0)
                                + ((i + k - 2 * j) % 5 == 0))
    print("all local swaps, normalizers and 120 cycle orders passed")


def bob(x, mode):
    if mode == "reveal":
        return {x: Q(1)}
    if mode == "joint":
        q = Q(sum(x)**2 % 7, 6)
        return {0: q, 1: 1 - q, 2: Q(0)}
    return {0: Q(1)}


def alice(a, s, mode):
    if mode == "fixed":
        return {((0, 1),) * len(a): Q(1)}
    left = tuple((u,) for u, v in a)
    if mode != "joint":
        return {left: Q(1)}
    right = tuple((v, next(i for i in SITES if i not in (u, v))) for u, v in a)
    q = Q((s + sum(u + v for u, v in a)) % 5, 4)
    return {left: q, right: 1 - q}


def entropy(masses):
    return -fsum(float(p) * log2(p) for p in masses if p)


def experiment(name, law, mode):
    n = len(next(iter(law)))
    assert sum(law.values()) == 1
    groups = defaultdict(lambda: defaultdict(Q))
    for a, prior in law.items():
        for bits in product((0, 1), repeat=n):
            x = tuple(edge[b] for edge, b in zip(a, bits))
            e = tuple(edge[1 - b] for edge, b in zip(a, bits))
            for s, ps in bob(x, mode).items():
                for r, pr in alice(a, s, mode).items():
                    p = prior * ps * pr / 2**n
                    if not p:
                        continue
                    assert all((i in cut) != (j in cut) for i, j, cut in zip(x, e, r))
                    groups[e, s, r][x] += p
    aw = defaultdict(Q)
    score = 0.0
    eta = fmean = gmean = Q(0)
    pair = (0, 1)
    for (e, s, r), xs in groups.items():
        total = sum(xs.values())
        score += float(total) * entropy(p / total for p in xs.values())
        for x, px in xs.items():
            a = tuple(tuple(sorted(edge)) for edge in zip(x, e))
            for w, pw in xs.items():
                p = px * pw / total
                aw[a, w] += p
                for edge, i, j in zip(a, x, w):
                    f, g = fg(edge, j, pair)
                    fmean += p * f
                    gmean += p * g
                    if i in pair and j in pair and j not in edge and edge != pair:
                        eta += p
    assert sum(aw.values()) == 1 and fmean == -eta and gmean == -2 * eta
    if mode == "fixed":
        assert eta > 0
    if mode == "reveal" or len(law) == 1:
        assert score == 0
    hw = entropy(aw.values()) - entropy(law.values())
    assert hw + 1e-12 >= score + n
    d = log2(5) - hw / n
    atom = sum(max(sum(p for a, p in law.items() if a[i] == edge)
                   for edge in EDGES) for i in range(n)) / n
    assert d + 1e-12 >= -atom * log2(Z2) - (1 - atom) * log2(Z0)
    colors = defaultdict(Q)
    for a, p in law.items():
        colors[tuple(v - u in (1, 4) for u, v in a)] += p
    v = Q(2 * 955248 + 896051 + 2 * 10**6, 5 * 10**6)
    hc = entropy(colors.values()) / n
    assert hc + 1e-12 >= score / n + log2(Q(183, 500)) - 12 * (d + log2(v))
    print(name, "score", round(score / n, 7), "color", round(hc, 7),
          "maximum atom", atom, "exceptional", eta / n)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    thresholds()
    local_cases()
    uniform = {(a,): Q(1, 10) for a in EDGES}
    heavy = {(a,): Q(9, 50) if a == (0, 1) else Q(41, 450) for a in EDGES}
    cross = {(a,): Q(1, 6) for a in EDGES if a[0] < 2 <= a[1]}
    repeated = {(a, a): Q(1, 10) for a in EDGES}
    experiment("point", {((0, 1),): Q(1)}, "joint")
    experiment("uniform", uniform, "joint")
    experiment("one heavy", heavy, "joint")
    experiment("revealed", repeated, "reveal")
    experiment("fixed cut", cross, "fixed")
    experiment("correlated", repeated, "joint")
    experiment("correlated, fixed cut", {(a, a): p for (a,), p in cross.items()}, "fixed")
