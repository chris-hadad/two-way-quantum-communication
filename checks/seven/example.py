"""Outward check of the ten-report example, with and without a retained record."""

from fractions import Fraction as F
from itertools import combinations
from math import isqrt
import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Run with assertions and no arguments")

names = range(5)
pairs = list(combinations(names, 2))
unit = 10**55


def log2(x):
    """Natural logarithm series, then divide by a separate enclosure for ln 2."""
    x = F(x)
    assert x > 0
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x >= 2:
        x /= 2
        k += 1

    def series(z):
        low = sum(2 * z**i / i for i in range(1, 100, 2))
        return low, low + 2 * z**101 / (101 * (1 - z * z))

    a, b = series((x - 1) / (x + 1))
    l2, u2 = series(F(1, 3))
    return k + a / u2, k + b / l2


def sqrt_range(r):
    a = isqrt(r.numerator * unit**2 // r.denominator)
    return F(a, unit), F(a + 1, unit)


def plog(r):
    if not r:
        return F(0), F(0)
    a, b = log2(r)
    return r * a, r * b


def law(pair, x, j, noise):
    a = (1 - noise) / 4 if x in j else F(0)
    isolated = set(pair) - set(j)
    cuts = tuple(isolated) if len(isolated) == 1 else pair
    return a + noise / 10, {r: F(1, len(cuts)) for r in cuts}


def check(noise):
    a, b = (5 - 3 * noise) / 20, noise / 10
    m = 3 * (2 * a + b) / 2
    r = (7 * a + 3 * b) / 2
    assert 4 * a + 6 * b == 1 and r == F(7, 8) - 3 * noise / 8
    # In every orientation Bob's full column and each reply sum to one.
    # Averaging the reply over both orientations before merging gives a fair endpoint.
    for pair in pairs:
        posterior = {i: F(0) for i in pair}
        for x in pair:
            total = F(0)
            for j in pairs:
                weight, row = law(pair, x, j, noise)
                total += weight
                assert weight >= 0 and set(row) <= set(pair) and sum(row.values()) == 1
                for y, v in row.items():
                    posterior[y] += weight * v / 2
            assert total == 1
        assert set(posterior.values()) == {F(1, 2)}
    # Direct sums given each loss. Compare the diagonal, the complete
    # list of fine rows and the off-diagonal amplitudes after erasure.
    lo, hi = sqrt_range(a * b / 2)
    cmin, cmax = a + b / 2 + 4 * lo, a + b / 2 + 4 * hi
    for e in names:
        survivors = [x for x in names if x != e]
        matrix = []
        for j in pairs:
            v = []
            for x in survivors:
                wt, q = law((x, e), x, j, noise)
                v.append(wt * q.get(e, 0))
            target = [a, a, b / 2, b / 2] if e not in j else [a / 2, 0, 0, 0]
            assert sorted(v) == sorted(target)
            matrix.append(v)
        for i, j in combinations(range(4), 2):
            assert sum(row[i] for row in matrix) == sum(row[j] for row in matrix) == r
            products = [row[i] * row[j] for row in matrix]
            assert sorted(products) == sorted(
                [a * a, b * b / 4] + [a * b / 2] * 4 + [0] * 4
            )
    # Yields in bits. The erasure score grows with the off-diagonal c.
    t = b / (2 * a + b)
    fine = [m * (1 - plog(t)[i] - plog(1 - t)[i]) for i in (1, 0)]
    erased = []
    for i, c in enumerate((cmin, cmax)):
        y = (r - c) / (4 * r)
        x = 1 - 3 * y
        assert 0 < y < F(1, 4) < x < 1
        erased.append(r * (2 + plog(x)[i] + 3 * plog(y)[i]))
    assert erased[0] > 0 and erased[1] < fine[0] <= fine[1] < 1
    assert fine[1] - fine[0] < F(1, 10**40)
    assert erased[1] - erased[0] < F(1, 10**40)
    if noise in (F(0), F(1, 3)):
        assert 2 * r > log2(F(5, 2))[1]
    if noise == 1:
        assert 2 * r == 1
    print(
        "noise",
        noise,
        "fine, erased, fresh, diagonal (bits, lower 1e-12)",
        *(int(value * 10**12) for value in [fine[0], erased[0], 1, 2 * r]),
    )


for noise in (F(0), F(1, 3), F(1)):
    check(noise)

assert F(12, 5) ** 2 > 5 and F(12, 5) ** 3 < 16
assert F(3, 2) > log2(F(5, 2))[1]
assert log2(F(5, 2))[0] > 5 * log2(3)[1] / 6
