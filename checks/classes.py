"""Predictors and priors for unions of the nine balanced rectangles."""

from collections import Counter
from itertools import product
from math import prod

import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

sizes = [3, 3, 2]
counts = [
    c
    for c in product(range(4), repeat=3)
    if sum(c) == 3 and all(x <= y for x, y in zip(c, sizes))
]
d = [x * y for x in sizes for y in sizes]
hs = [[x * y for x in a for y in b] for a, b in product(counts, repeat=2)]
balanced = [1] * 9
target = 3**16
baseline = 18**6


def partition(arr):
    if not arr:
        yield ()
        return
    i, *rest = arr
    for p in partition(rest):
        yield ((i,), *p)
        for j in range(len(p)):
            yield (*p[:j], (i,) + p[j], *p[j + 1 :])


def permute(p, v):
    return tuple(sorted(tuple(sorted(v[i] for i in y)) for y in p))


def partitions():
    swaps = [
        [
            3 * ((i // 3) ^ a if i // 3 < 2 else 2) + ((i % 3) ^ b if i % 3 < 2 else 2)
            for i in range(9)
        ]
        for a, b in product(range(2), repeat=2)
    ]
    swaps += [[(i % 3) * 3 + i // 3 for i in a] for a in swaps]
    for p in partition(range(9)):
        p = tuple(sorted(p))
        orbit = {permute(p, v) for v in swaps}
        if p == min(orbit):
            yield p, len(orbit)


def forecast(p, q):
    """Exact worst nine-hit product under rectangle forecast q."""
    assert min(q) > 0 and all(type(x) is int for x in q)
    ratio = [0] * 9
    for z in p:
        for i in z:
            ratio[i] = d[i] * sum(q[j] for j in z)
    top, bottom = 0, 1
    for h in hs:
        num = prod(x**k for x, k in zip(ratio, h))
        den = prod(x**k for x, k in zip(q, h))
        for z in p:
            g = sum(h[i] for i in z)
            den *= g**g
        if top * den < bottom * num:
            top, bottom = num, den
    return top, bottom


def log_bound(x):
    """Integer bounds on 10^20 times ln(x)."""
    assert x > 0 and type(x) is int
    scale = 10**20

    def atanh2(a, b):
        assert 0 <= 3 * a <= b
        lo = sum(2 * scale * a**t // (b**t * t) for t in range(1, 47, 2))
        # 23 downward roundings. Tail <= 2*scale/(47*3^47*(1-1/9)) < 1.
        return lo, lo + 24

    e = x.bit_length() - 1
    a, b = atanh2(x - 2**e, x + 2**e)
    c, f = atanh2(1, 3)
    return a + e * c, b + e * f


def escapes(p, prior):
    """Lower certificate for the information comparison only."""
    assert min(prior) >= 0 and all(type(x) is int for x in prior)
    q = [sum(x * h[i] for x, h in zip(prior, hs)) for i in range(9)]
    low = -16 * sum(prior) * log_bound(3)[1]
    for z in p:
        for i in z:
            if q[i]:
                low += q[i] * (
                    log_bound(d[i] * sum(q[j] for j in z))[0] - log_bound(q[i])[1]
                )
        for h, x in zip(hs, prior):
            g = sum(h[i] for i in z)
            if g and x:
                low -= x * g * log_bound(g)[1]
    return low > 0


def suggest(p, ceiling):
    """Floating proposal only. All decisions are verified afterward."""
    mat = np.array([[int(i in z) for z in p] for i in range(9)])
    h = np.array(hs)
    g = h @ mat
    penalty = (g * np.log(np.maximum(1, g))).sum(1)
    zones = mat @ mat.T
    r = np.full(len(hs), 1.0 / len(hs))
    for _ in range(4000):
        q = r @ h
        score = h @ np.log(d * (q @ zones) / q) - penalty
        if max(score) < np.log(ceiling) - 1e-9:
            return np.maximum(1, np.rint(q * 10**11)).astype(np.int64).tolist(), None
        if r @ score > np.log(target) + 1e-8:
            return None, np.rint(r * 10**12).astype(np.int64).tolist()
        r *= np.exp((score - np.log(target)) / 9)
        r /= r.sum()
    raise AssertionError(p)


def six(p):
    rows = [(5, 5, 5), (6, 5, 4), (5, 6, 4)]
    for a, b in product(rows, repeat=2):
        x, y = forecast(p, [u * v for u in a for v in b])
        if 8 * x <= 675**3 * y:
            return True
    return False


def parity_max(p):
    """Check the exact optimizer without floating point."""
    # q = 1 + t * slope. Both moved and balanced counts have fixed class sums.
    slope = [0, 1, -1, 1, 2, 0, -1, 0, -2]
    assert all(sum(slope[i] for i in z) == 0 for z in p)
    # Enclose the smaller root of 19 - 105 t + 38 t^2.
    scale = 10**7
    lo, hi = 1946668, 1946669

    def quadratic(k):
        return 19 * scale**2 - 105 * scale * k + 38 * k * k

    assert quadratic(lo) > 0 > quadratic(hi)
    # Divide each nine-hit product by that for the balanced row. For
    # the same three alphabet counts and their two signed changes the
    # ratio is exactly one by the displayed quadratic.
    ties = 0
    for h in hs:
        g = [sum(h[i] for i in z) for z in p]
        ratio = [x - 1 for x in h]
        if all(x == len(z) for x, z in zip(g, p)):
            a = [
                sum(c for c, r in zip(ratio, slope) if r == j)
                for j in [-2, -1, 0, 1, 2]
            ]
            if a == [-a[-1], -a[-1], 0, a[-1], a[-1]]:
                u = prod(x ** max(0, c) for x, c in zip(d, ratio))
                v = prod(x ** max(0, -c) for x, c in zip(d, ratio))
                if u * 8 ** max(0, a[-1]) * 27 ** max(0, -a[-1]) == v * 27 ** max(
                    0, a[-1]
                ) * 8 ** max(0, -a[-1]):
                    ties += 1
                    continue
        top = prod(len(z) ** x for z, x in zip(p, g))
        bottom = prod(x**x for x in g)
        for r, c, di in zip(slope, ratio, d):
            if c > 0:
                top *= (di * scale) ** c
                bottom *= (scale + min(lo * r, hi * r)) ** c
            elif c < 0:
                top *= (scale + max(lo * r, hi * r)) ** (-c)
                bottom *= (di * scale) ** (-c)
        assert top < bottom
    assert ties == 5


def six_class_example():
    """Verify equality for the stated 4 to 1 mixture."""
    p = ((0,), (1,), (2,), (3, 7), (4, 8), (5, 6))
    changed = [x for x in (1, 2, 0) for _ in range(3)]
    q = [4 * a + b for a, b in zip(balanced, changed)]
    for h in (balanced, changed):
        num, den = 1, 1
        for z in p:
            g = sum(h[i] for i in z)
            assert g == len(z)
            den *= g**g
            for i in z:
                num *= (d[i] * sum(q[j] for j in z)) ** h[i]
                den *= q[i] ** h[i]
        assert 8 * num == 675**3 * den


def main():
    assert len(counts) == 9 and len(hs) == 81
    assert 7**9 < target
    six_class_example()
    all_counts, same, escape = Counter(), Counter(), Counter()
    five = []
    for p, n in partitions():
        k = len(p)
        all_counts[k] += n
        x, y = forecast(p, balanced)
        if x <= baseline * y:
            same[k] += n
        if k >= 6:
            assert six(p)
            continue
        ceiling = 7**9 if k == 5 else target
        if x < ceiling * y:
            continue
        x, y = forecast(p, d)
        if x < ceiling * y:
            continue
        q, w = suggest(p, ceiling)
        if q is not None:
            x, y = forecast(p, q)
            assert x < ceiling * y
        else:
            assert escapes(p, w)
            escape[k] += n
            if k >= 5:
                five.append(p)
    assert sum(all_counts.values()) == 21147
    # Each entry gives the number of groupings, the number whose maximum
    # is the balanced value, and the number above the three-rail threshold.
    assert [(all_counts[k], same[k], escape[k]) for k in range(9, 0, -1)] == [
        (1, 1, 0),
        (36, 36, 0),
        (462, 462, 0),
        (2646, 2270, 0),
        (6951, 2623, 4),
        (7770, 448, 48),
        (3025, 14, 362),
        (255, 0, 217),
        (1, 0, 1),
    ]
    assert five == [((0,), (1, 2), (3, 6), (4, 8), (5, 7))]
    parity_max(five[0])
    print("classes   total  at balanced rate  exceeds target (information only)")
    for k in range(9, 0, -1):
        print(f"{k:7} {all_counts[k]:7} {same[k]:17} {escape[k]:15}")
    print("five-class representative", five[0])
    prior = [0] * len(hs)
    for a, b in product(counts, repeat=2):
        if a == b == (1, 1, 1):
            x = 60
        elif (a == (1, 1, 1) and b == (1, 2, 0)) or (a == (1, 2, 0) and b == (1, 1, 1)):
            x = 20
        else:
            x = 0
        prior[9 * counts.index(a) + counts.index(b)] = x
    assert escapes(five[0], prior)


if __name__ == "__main__":
    main()
