"""Exact checks of the two logical channels and the threshold, using Python alone."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, log2

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

sites = tuple(range(8))
triples = tuple(combinations(sites, 3))
words = tuple(product(range(2), range(4), range(4)))


def half(x):
    return x // 4


def majority(t):
    return int(sum(map(half, t)) >= 2)


def perm_check():
    split = sum(len(set(map(half, t))) == 2 for t in triples)
    assert (len(triples), split) == (56, 48)
    # Every image of a fixed triple has 3! 5! extensions.
    assert split * factorial(3) * factorial(5) == factorial(8) * 6 // 7


def terms():
    # Single-survivor summands after conditioning on a fixed permutation.
    # Only the common amplitude is omitted.
    single = []
    for t in triples:
        if len(set(map(half, t))) < 2:
            continue
        for i in t:
            lost = tuple(x for x in t if x != i)
            single.append((t, i, lost))
    assert len(single) == 144
    by_branch = defaultdict(lambda: defaultdict(dict))
    for (a, i, lost), (b, j, other) in product(single, repeat=2):
        parity = half(i) ^ half(j)
        if parity:
            b = tuple(sorted(x ^ 4 for x in b))
            j ^= 4
            other = tuple(sorted(x ^ 4 for x in other))
        assert half(j) == half(i)
        same = majority(a) == majority(b)
        x = (half(i), i % 4, j % 4)
        row = by_branch[parity, same][x]
        assert (a, b) not in row
        row[a, b] = (lost, other)
    assert len(by_branch) == 4
    for same, m in [(True, 180), (False, 144)]:
        assert by_branch[0, same] == by_branch[1, same]
        rows = by_branch[0, same]
        assert set(rows) == set(words)
        assert {len(row) for row in rows.values()} == {m}
        assert len(set().union(*rows.values())) == 1152
        # Columns are mutually orthogonal on A x E.
        assert len({(a, e) for row in rows.values() for a, e in row.items()}) == 32 * m
    assert 2 * 32 * (180 + 144) == len(single) ** 2
    return {same: by_branch[0, same] for same in (True, False)}


def actual_gram(rows):
    # Inverted sparse coordinate list for the complementary map. Each
    # environment matrix unit contributes an outer product to its Gram.
    coordinates = defaultdict(list)
    for k, (x, y) in enumerate(product(words, repeat=2)):
        for a, e in rows[x].items():
            if a in rows[y]:
                coordinates[e, rows[y][a]].append(k)
    gram = Counter()
    for indices in coordinates.values():
        gram.update(product(indices, repeat=2))
    return gram


def gram_check(same, rows):
    gram = actual_gram(rows)
    indices = tuple(product(words, repeat=2))
    for j, ((t, i, k), (s, row_site, h)) in enumerate(indices):
        for z, ((u, a, b), (v, c, d)) in enumerate(indices):
            xx = int((i, row_site) == (a, c))
            yy = int((k, h) == (b, d))
            tr1 = int(i == row_site and a == c)
            tr2 = int(k == h and b == d)
            target = 0
            if t == s and u == v:
                if t == u:
                    if same:
                        target = 16 * xx * yy + 32 * (xx * tr2 + tr1 * yy) + 100 * tr1 * tr2
                    else:
                        target = 24 * (xx * tr2 + tr1 * yy) + 96 * tr1 * tr2
                elif same:
                    target = 81 * tr1 * tr2
            elif t != s and (t, s) == (u, v):
                target = 18 * xx * yy
            assert target == gram[j, z], (same, j, z, gram[j, z], target)
    print('same' if same else 'different', len(indices)**2, 'Gram entries checked,', len(gram), 'nonzero')


def enclosure(x, p, q, digits=12):
    # Enclose x^(p/q) from both sides without floating point.
    x = F(x) ** p
    scale = 10**digits
    target = x.numerator * scale**q
    lo, hi = 0, 1
    while hi**q * x.denominator <= target:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**q * x.denominator <= target:
            lo = mid
        else:
            hi = mid
    assert lo**q * x.denominator <= target < hi**q * x.denominator
    return F(lo, scale), F(hi, scale)


def threshold_check():
    p = F(12, 11)
    lower = F('1.563')
    assert (lower + 2)**6 < 2**11
    constants = []
    for jj, jt, tt, v, m, kmax, theta, hmax in [
        (16, 32, 100, 81, 180, F('232.003'), F('.632'), F('1.004')),
        (0, 24, 96, 0, 144, F('197.766'), F('.092'), F('1.000001')),
    ]:
        a, b, c = tt + F(jt, 2) + F(jj, 16), F(jt, 4) + F(jj, 16), F(jj, 16)
        assert a >= 2*b and b >= c >= 0  # guarantees positive partial-trace coefficients after powering
        moments = [sum(weight * enclosure(x, 6, 5)[side] for weight, x in [(1, a), (6, b), (9, c)])
                   for side in (0, 1)]
        kmin = enclosure(16 * moments[0]**5, 1, 6)[0]
        assert 16 * moments[1]**5 < kmax**6
        assert v * enclosure(16, 1, 6)[1] + 18 < theta * kmin
        assert 1 + (2 * theta / 12) * (2 * theta / (p * lower))**11 < hmax
        constants.append(1152 * kmax * hmax / m**2)
    S, D = constants
    # Charge the two initial flag types, then
    # forward messages on a variable cut and on the final target itself.
    def ln_bounds(value):
        ratio = (value - 1) / (value + 1)
        assert 0 <= ratio < 1
        low = 2 * sum(ratio**k / k for k in range(1, 122, 2))
        return low, low + 2 * ratio**123 / (123 * (1 - ratio**2))

    top = F(323121, 100000)
    assert 5*ln_bounds(S)[1] + 4*ln_bounds(D)[1] < 9 * top * ln_bounds(F(2))[0]
    target = F(281771, 100000)
    assert 16 * ln_bounds(F(3))[0] > 9 * target * ln_bounds(F(2))[1]
    assert 2*target - top - F(155, 66) > F(55, 1000)
    assert F(7, 6)*target - top > F(56, 1000)
    # 9 (2 * 2.790 - (5/6) * 31/11) = 7998/275
    assert (S**5 * D**4)**275 < 2**7998
    assert 2**(279 * 9) < 3**(16 * 100)
    upper = (5 * log2(S) / 9 + 4 * log2(D) / 9 + 155 / 66) / 2
    print('Uniform split, XOR and public four/five-hit flags, without prior entanglement.')
    print('Bob compresses to at most 31/11 qubits per measured pair before any further Alice bits.')
    print('Pair upper bound (for display only)', upper, 'coefficient', upper * 3 / 16)
    print('With this cut, even PPT continuation gives a rate below 2.790 ebits per measured pair, below (16/9) log2(3).')


if __name__ == '__main__':
    perm_check()
    for flag, rows in terms().items():
        gram_check(flag, rows)
    threshold_check()
