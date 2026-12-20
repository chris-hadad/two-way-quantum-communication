"""Directed checks for the normalized likelihood diameter comparison.

The upper and lower proofs are analytic.
All signs and displayed decimal bounds here use rational arithmetic.
Exact positive-diameter sufficiency beyond the quadratic order remains open.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def log_bounds(x):
    assert 1 < x <= 3
    z = (Q(x) - 1) / (x + 1)
    value = sum(2 * z**k / k for k in range(1, 119, 2))
    return value, value + 2 * z**119 / (119 * (1 - z * z))


L2, H2 = log_bounds(2)
L3, H3 = log_bounds(3)
LA, HA = log_bounds(Q(3, 2))
LOW, HIGH = ((9 * x - 1) ** 2 / 7 - 1 for x in (LA, HA))


def upper_decimal(x, places):
    return -(-x * 10**places // 1)


def lower_decimal(x, places):
    return x * 10**places // 1


def root(n):
    """Enclose the root using a decreasing rational function."""
    assert n >= 3
    terms = [
        (Q(comb(n - 3, j), 2 ** (n - 3)), Q(6, 5) ** (j + 3) * Q(4, 5) ** (n - j - 3))
        for j in range(n - 2)
    ]
    assert sum(p for p, w in terms) == 1
    assert sum(p * w for p, w in terms) == Q(6, 5) ** 3

    def reciprocal(s):
        return sum(p / (1 + s * w) for p, w in terms)

    low, high = Q(0), Q(1)
    assert (1 + HIGH) * reciprocal(high) < 1
    for _ in range(89):
        mid = (low + high) / 2
        value = reciprocal(mid)
        if (1 + LOW) * value > 1:
            low = mid
        else:
            assert (1 + HIGH) * value < 1
            high = mid
    assert (1 + LOW) * reciprocal(low) > 1
    assert (1 + HIGH) * reciprocal(high) < 1
    return low, high


def spectrum():
    assert Q(".00259804562") < LOW < HIGH < Q(".00259804563")
    hot = []
    for m in range(1, 5):
        for d in range(2 * m, 3 * m + 1):
            pair = [(a * d - 1) ** 2 for a in (LA, HA)]
            assert max(pair) < 2 * (2**m - 1)
            if min(pair) > 2**m - 1:
                hot.append((m, d))
            else:
                assert max(pair) < 2**m - 1
    assert hot == [(3, 9)]
    assert (15 * HA - 1) ** 2 < 2 * (12 * LA - 1) ** 2
    edges = tuple(combinations(range(5), 2))
    for c, e in product(edges, repeat=2):
        terms = [
            1 if set(x) & set(e) else -2 for x in edges if len(set(c) & set(x)) == 1
        ]
        assert len(terms) == 6 and sum(terms) == 6 * (c == e)
    assert all(sum(1 if set(x) & set(e) else 2 for x in edges) == 13 for e in edges)
    # For j divide the squared-parameter bound by 64 * 49**n.
    # Replace sqrt(6) by 5/2. Each term decreases starting at n=1.
    x, y = Q(15, 2) * Q(5, 2) / 49, Q(65, 4) * Q(5, 2) / 49
    assert 0 < x < y < 1 and x + y / 32 < 1
    e = Q(1, 100)
    z = Q("2.021")
    err = 1 + (z + 2) * (2 + e) / 2 + z**3 / (3 * (1 - z * e))
    assert err < 9 and 2 * 9 * (1 + e) + 8 < 30
    assert 4 * e + e**2 < LA / 2 and 30 + 8 + Q(3, 2) < 100
    print("100 inverse entries, 14 spectral cases and error bounds passed")


def simplex():
    """Check a rational Gram factorization for the 449 centered columns."""
    m = 449
    # Direction j is (1,...,1,-j,0,...)/sqrt(2j(j+1)), with j ones.
    # Contribution from positions after the last nonzero special entry.
    tail = [Q(0)] * (m + 1)
    for j in range(m - 1, 0, -1):
        tail[j] = tail[j + 1] + Q(1, 2 * j * (j + 1))
    for i in range(m):
        norm = tail[i + 1] + Q(i, 2 * (i + 1))
        assert norm == Q(m - 1, 2 * m)
        for j in range(i + 1, m):
            dot = tail[j + 1] - Q(1, 2 * (j + 1))
            assert dot == -Q(1, 2 * m)
            assert 2 * (norm - dot) == 1
    print("simplex", m, "squared distances", comb(m, 2))


def main():
    spectrum()
    simplex()
    old = Q(0)
    print(
        "n, outcomes, enclosing alpha endpoints in 1e-18, smallest gap floor in 1e-15"
    )
    for n in range(3, 9):
        count = 1 + 8 * comb(n, 3)
        low, high = root(n)
        assert old < low
        old = high
        bound = 8 * 7**n
        t = Q(1, 10**34)
        assert t * bound <= Q(1, 200)
        assert count == (9, 33, 81, 161, 281, 449)[n - 3]
        for k in range(2, count + 1):
            delta = low / (4 * k * (k - 1)) - 100 * bound**3 * t
            assert delta > 0
        if n == 3:
            assert low < LOW * Q(5, 6) ** 3 < HIGH * Q(5, 6) ** 3 < high
        print(
            n,
            count,
            lower_decimal(low, 18),
            upper_decimal(high, 18),
            lower_decimal(delta, 15),
        )
        if n == 8:
            print("ebits per bank per squared diameter, enclosing endpoints in 1e-18")
            for k in (2, 3, 448, 449):
                a = Q(k - 1, 4 * k)
                print(
                    k, lower_decimal(a * low / H2, 18), upper_decimal(a * high / L2, 18)
                )
            assert low / (8 * H2) > Q(".00027128843833685")
            assert high / (8 * L2) < Q(".00027128843833686")
            assert Q(112, 449) * low / H2 > Q(".00054136846492164")
            assert Q(112, 449) * high / L2 < Q(".00054136846492165")
            # Even the best second-order coefficient plus the full error
            # inside the finite radius is far below the required gain.
            assert (high / 4 + bound**2 / 4) / (200 * bound) ** 2 < 8 * (
                L3 / 3 - H2 / 2
            )
    print(
        "Every adjacent outcome count through the quadratic saturation count checked at 0 < t <= 1e-34."
    )


if __name__ == "__main__":
    main()
