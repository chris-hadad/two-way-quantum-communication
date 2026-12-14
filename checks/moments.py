"""Single-thread checks for the fresh-input bounds. Standard library only."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb

if not __debug__:
    raise SystemExit("Enable assertions.")


sites = range(5)
edges = tuple(combinations(sites, 2))


def ln_interval(x):
    """Bound ln(x) on [1,2] using positive terms and a geometric tail."""
    assert 1 <= x <= 2
    v = (x - 1) / (x + 1)
    lo = 2 * sum(v**j / j for j in range(1, 16, 2))
    return lo, lo + 2 * v**17 / (17 * (1 - v * v))


def local_moments():
    # One-site crossed-edge basis. Check Gram matrices on four independent
    # centered contrasts, without assuming orthogonality of the contrasts.
    cols = [[int(i == j) - int(i == 4) for i in sites] for j in range(4)]
    for a, b in product(cols, repeat=2):
        norm = F(sum(x * y for x, y in zip(a, b)), 5)
        gram = [[F(0) for _ in range(3)] for _ in range(3)]
        cond = F(0)
        for c in edges:
            large = [i for i in sites if i not in c]

            def basis(u, i, j):
                m3 = F(sum(u[r] for r in large), 3)
                m2 = F(sum(u[r] for r in c), 2)
                return ((m3 + m2) / 2, (u[i] - m3) / 2, (u[j] - m2) / 2), (m3, m2)

            for i, j in product(large, c):
                x, ax = basis(a, i, j)
                y, by = basis(b, i, j)
                assert (F(a[i] - a[j], 2) + 5 * sum(x)) == 6 * x[1] + 4 * x[2]
                for s, t in product(range(3), repeat=2):
                    gram[s][t] += x[s] * y[t] / 60
                cond += (ax[0] * by[0] + ax[1] * by[1]) / 120
        assert cond == F(13, 48) * norm
        for s, t in product(range(3), repeat=2):
            assert gram[s][t] == (
                norm * (F(1, 96), F(5, 24), F(5, 32))[s] if s == t else 0
            )
    # Strictly positive margin for all k, by the decreasing majorant after 3.
    delta_lo, delta_hi = [v / 2 for v in ln_interval(F(3, 2))]
    assert F(1, 5) < delta_lo < delta_hi < F(203, 1000)
    slope = F(122, 100)
    for k in (1, 2, 3):
        assert F(3, 8) ** k * (slope * k - 1) ** 2 / (1 - F(1, 2) ** k) < F(43, 100)
    assert F(3, 8) * (1 + slope / (3 * slope - 1)) ** 2 < 1
    assert (1 - F(13, 48) - F(43, 100)) / 2 > F(14, 100)
    # Only total size nine on three selected axes can have positive curvature.
    for k in (1, 2, 3, 4, 5):
        for d in range(2 * k, 3 * k + 1):
            if (k, d) == (3, 9):
                assert (2 * d * delta_lo - 1) ** 2 > 2**k - 1
            else:
                assert (
                    max((2 * d * z - 1) ** 2 for z in (delta_lo, delta_hi)) < 2**k - 1
                )
    assert F(16, 9) < 2
    # Adverse direction from the preliminary-filter calculation.
    assert (18 * delta_lo - 1) ** 2 > 7
    d = float(delta_lo)
    for k in (1, 2, 3, 4, 8, 16):
        response = sum(
            comb(k, m)
            * comb(m, r)
            * (1 / 96) ** (k - m)
            * (5 / 24) ** r
            * (5 / 32) ** (m - r)
            * ((6 * r + 4 * (m - r)) * d - 1) ** 2
            / (1 - 2 ** (-m))
            for m in range(1, k + 1)
            for r in range(m + 1)
        )
        print(
            "Order",
            k,
            "fresh surplus quadratic coefficient",
            (response - 1 + (13 / 48) ** k) / 2,
        )


if __name__ == "__main__":
    local_moments()
