"""Run from the root with python3 -BS checks/transpose.py. Standard library only, deterministic, single thread."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt, prod


SITES = range(5)
EDGES = tuple(combinations(SITES, 2))
TRIPLES = tuple(combinations(SITES, 3))
HEAVY = (0, 1)
H, N, L = range(3)


def group(d):
    return 2 - len(set(d).intersection(HEAVY))


def completion(u, s):
    """Diagonal on |d,w> outside the incidence support, before the factor 1/2."""
    z = {}
    for triple in TRIPLES:
        inside = tuple(combinations(triple, 2))
        if HEAVY in inside:
            special, t = HEAVY, u
        elif sum(x < 2 for x in triple) == 1:
            special = next(d for d in inside if group(d) == L)
            t = s
        else:
            special, t = inside[0], Q(1, 2)
        for d in inside:
            w, = set(triple).difference(d)
            z[d, w] = 2 * t if d == special else 1 / t - 1
    return z


def original(z, edges=EDGES):
    """Construct the actual unweighted matrix in the pair and site basis."""
    r = {}
    for e in SITES:
        v = [(d, x) for d in edges for x in d if e in d and e != x]
        for i, j in product(v, repeat=2):
            r[i, j] = Q(1, 2)
    gamma = r.copy()
    for (d, w), value in z.items():
        if d in edges and value:
            assert w not in d and value > 0
            gamma[(d, w), (d, w)] = value / 2
    return r, gamma


def assert_psd(matrix, basis):
    """Exact Schur complements. A zero pivot requires a zero remaining row."""
    rows = [[matrix.get((i, j), Q()) for j in basis] for i in basis]
    assert rows == [list(row) for row in zip(*rows)]
    rank = 0
    for k, row in enumerate(rows):
        assert row[k] >= 0
        if not row[k]:
            assert not any(row[k:])
            continue
        rank += 1
        for i in range(k + 1, len(rows)):
            if rows[i][k]:
                scale = rows[i][k] / row[k]
                for j in range(k, len(rows)):
                    rows[i][j] -= scale * row[j]
    return rank


def original_check(z, edges=EDGES):
    r, gamma = original(z, edges)
    basis = list(product(edges, SITES))
    transpose = {((d, y), (f, x)): c for ((d, x), (f, y)), c in gamma.items()}
    delta = {ij: c - r.get(ij, 0) for ij, c in gamma.items()}
    for (d, x), (f, y) in product(basis, repeat=2):
        value = transpose.get(((d, x), (f, y)), Q())
        if d == f and x == y:
            expected = Q(1, 2) if x in d else z[d, x] / 2
        else:
            expected = Q(int(x not in d and y not in f
                             and set(d) | {x} == set(f) | {y}), 2)
        assert value == expected
    ranks = tuple(assert_psd(m, basis) for m in (r, delta, gamma, transpose))
    return ranks


def costs(b, z):
    weights = [b, b, Q(1), Q(1), Q(1)]
    mean = {d: sum(weights[x] * (1 if x in d else z[d, x])
                   for x in SITES) / 2 for d in EDGES}
    squared = {d: mean[d]**2 / prod(weights[x] for x in d) for d in EDGES}
    groups = tuple(squared[d] for d in (HEAVY, (0, 2), (2, 3)))
    assert all(squared[d] == groups[group(d)] for d in EDGES)
    return weights, mean, groups


def sparse_check(p, b, z):
    """n=2, m=2. Verify local filtering and pinching in the coupled basis.

    Diagonal filters have rational squares. Entry magnitudes are compared via
    their squares, possible because all these matrix entries are nonnegative.
    """
    r, gamma = original(z)
    weights, mean, _ = costs(b, z)
    local = defaultdict(list)
    for ((d, x), (f, y)), c in gamma.items():
        local[d, f].append((x, y, c, ((d, x), (f, y)) in r))
    ratio = {(a, x): prod(weights[i] for i in x) / prod(mean[d] for d in a)
             for a in p for x in product(SITES, repeat=2)}
    entries = []
    rho_trace = sigma_trace = Q()
    for a, f in product(p, repeat=2):
        for i, j in product(local[a[0], f[0]], local[a[1], f[1]]):
            x, y = (i[0], j[0]), (i[1], j[1])
            c, in_rho = i[2] * j[2], i[3] and j[3]
            left, right = ratio[a, x], ratio[f, y]
            # Diagonal local congruences commute with the Bob transpose.
            assert left * right == ratio[a, y] * ratio[f, x]
            raw_sq = p[a] * p[f] * c**2
            entries.append((a + x, f + y, left, right, raw_sq * left * right,
                            raw_sq if in_rho else None))
            if a == f and x == y:
                sigma_trace += p[a] * c * left
                if in_rho:
                    rho_trace += p[a] * c
    assert sigma_trace == rho_trace == 1
    retained = coherent = 0
    block_ratio = {}
    for i, j in product(entries, repeat=2):
        left = tuple(tuple(sorted(k)) for k in zip(i[0], j[0]))
        right = tuple(tuple(sorted(k)) for k in zip(i[1], j[1]))
        if left != right:
            continue
        retained += 1
        scalar = i[2] * j[2]
        assert scalar == i[3] * j[3] == block_ratio.setdefault(left, scalar)
        if i[5] is not None and j[5] is not None:
            assert i[4] * j[4] == i[5] * j[5] * scalar**2
            coherent += i[0] != i[1] or j[0] != j[1]
    assert retained < len(entries)**2 and coherent > 0
    return len(entries), retained, coherent


def log_bounds(q):
    """Rational enclosure by the odd-power expansion of 2 atanh((q-1)/(q+1))."""
    assert 1 <= q <= 5
    x = (q - 1) / (q + 1)
    n = 55
    lo = 2 * sum(x**(2 * k + 1) / (2 * k + 1) for k in range(n))
    return lo, lo + 2 * x**(2 * n + 1) / ((2 * n + 1) * (1 - x**2))


def sqrt_bounds(n):
    den = 10**18
    floor = isqrt(n * den**2)
    return Q(floor, den), Q(floor + 1, den)


def main():
    b = Q(41, 40)**2
    z = completion(Q(33620, 71321), Q(1, 2))
    print("universal ranks R, delta, Gamma, PT", original_check(z))
    g, k = Q(167321, 71321), Q(4081, 1600)
    assert costs(b, z)[2] == (g*g, k*k, k*k)
    assert g < k and g**3 * k**9 < 3**10
    gl, gu = log_bounds(g)
    kl, ku = log_bounds(k)
    tl, tu = log_bounds(Q(3))
    gap = 5 * tl / 6 - (gu + 3 * ku) / 4
    assert gap > Q(7559, 10**8)
    assert 5 * tu / 6 - (gl + 3 * kl) / 4 < Q(7560, 10**8)
    print("universal nats", float((gu + 3 * ku) / 4), "gap", float(gap))

    bh = Q(7, 16)
    zh = completion(Q(7, 128), Q(2, 7))
    print("heavy ranks R, delta, Gamma, PT", original_check(zh))
    gh, gn2, gt = Q(11, 8), Q(112), Q(7, 4)
    assert costs(bh, zh)[2] == (gh**2, gn2, gt**2)
    assert gh * gt < gn2 and (gh**13 * gn2**3 * gt**21)**5 < 2**218
    l2, u2 = log_bounds(Q(2))
    hl, hu = log_bounds(gh)
    ll, lu = log_bounds(gt)
    # 112 = 2^6 * (7/4).
    lo = (13 * hl + 18 * l2 + 24 * ll) / 40
    hi = (13 * hu + 18 * u2 + 24 * lu) / 40
    assert Q(1083728, 10**6) < lo / u2 < hi / l2 < Q(1083729, 10**6)
    print("heavy nats", float(hi), "bits", float(hi / l2))

    a, A = sqrt_bounds(13)
    c, C = sqrt_bounds(7)
    lower = (1 + 3 / A, (a + 2 * c - 1) / 2, Q(3, 2) + 2 / C)
    upper = (1 + 3 / a, (A + 2 * C - 1) / 2, Q(3, 2) + 2 / c)
    raw_l = log_bounds((83 + 12 * a + 24 * c) / 80)[0]
    raw_u = log_bounds((83 + 12 * A + 24 * C) / 80)[1]
    inn_l = sum(w * log_bounds(x)[0] for w, x in zip((13, 6, 21), lower)) / 40
    inn_u = sum(w * log_bounds(x)[1] for w, x in zip((13, 6, 21), upper)) / 40
    assert Q(863757, 10**6) < raw_l < raw_u < Q(863758, 10**6)
    assert Q(829887, 10**6) < inn_l < inn_u < Q(829888, 10**6)
    print("heavy original nats", float(raw_u), "inner-log nats", float(inn_u))

    # Rank-deficient examples with one or two edges from a triple.
    one, two = EDGES[:1], EDGES[:2]
    for subset in (one, two):
        sparse = {(d, w): Q(0) for d in subset for w in SITES if w not in d}
        if len(subset) == 2:
            sparse[(0, 1), 2] = Q(2, 3)
            sparse[(0, 2), 1] = Q(3, 2)
        print("active edge count", len(subset), "ranks", original_check(sparse, subset))

    edges = [d for d in EDGES for _ in range((13, 1, 7)[group(d)])]
    assert len(edges) == 40
    for shift in (0, 20):
        coupled = Counter(zip(edges, edges[shift:] + edges[:shift]))
        p = {a: Q(w, 40) for a, w in coupled.items()}
        for i in range(2):
            assert all(sum(w for a, w in p.items() if a[i] == d) == Q(edges.count(d), 40)
                       for d in EDGES)
        def naive(values):
            return sum(w * values[group(d)] * values[group(f)] for (d, f), w in p.items())
        if shift == 0:
            assert naive(lower) > ((83 + 12 * A + 24 * C) / 80)**2
        else:
            assert naive(upper) < ((83 + 12 * a + 24 * c) / 80)**2
        print("shift", shift, "naive tensor trace", float(naive(upper)),
              "entries, retained, coherent", sparse_check(p, bh, zh))
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
