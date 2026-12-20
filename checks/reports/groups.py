"""Exact controls for grouping first-report outcomes.

The eighteen-outcome test requires the five control pairs to cross the
fixed two-versus-three partition at every control site.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

if not __debug__:
    raise SystemExit("Enable assertions.")


def grid(m, k):
    """Total squared loss times 12 m (m-1)^2 for equal spacing."""
    a, b = divmod(m, k)
    return (k - b) * (a**3 - a) + b * ((a + 1) ** 3 - a - 1)


def all_intervals():
    # Independently minimize all interval partitions by the last group.
    n = 65
    row = {0: 0}
    for k in range(1, n + 1):
        next_row = {}
        for m in range(k, n + 1):
            cost = min(old + (m - j) ** 3 - (m - j) for j, old in row.items() if j < m)
            assert cost == grid(m, k)
            if k < m:
                assert cost > grid(m, k + 1)
            next_row[m] = cost
        row = next_row
    print("interval partitions checked through", n, "points")


def simplex_groups():
    # A group of r equally likely simplex vertices contributes (r-1)/(2m).
    m = 449
    for r in range(1, m + 1):
        assert Q(comb(r, 2), m * r) == Q(r - 1, 2 * m)
    full = Q(m - 1, 2 * m)
    for k in range(1, m + 1):
        grouped = full - Q(m - k, 2 * m)
        assert grouped == Q(k - 1, 2 * m)
    # The gain coefficient of the best reduced bit relative to a new bit.
    assert Q(1, m) / Q(1, 2) == Q(2, 449)
    print(
        "449 vertices: grouping losses and the reduced-bit coefficient ratio 2/449 checked"
    )


def gate():
    sites = tuple(Q(s * j, 18) for j in range(1, 10) for s in (-1, 1))
    weights = []
    for h in range(32):
        if h < 31:
            row = [Q(1, 160) + Q(9, 20) * (j // 2 == h % 8) for j in range(16)] + [
                Q(0)
            ] * 2
        else:
            row = [Q(99999, 1600000)] * 16 + [Q(1, 200000)] * 2
        assert min(row) >= 0 and sum(row) == 1
        assert sum(a * b for a, b in zip(row, sites)) == 0
        weights.append(row)
    assert sum(max(w) for w in zip(*weights)) == Q("7.30001")
    assert sum(sum(row[-2:]) for row in weights) / 32 == Q(1, 3200000)
    # Enumerate every pair in the complete context. Other contexts may
    # merge an unused answer at zero cost, so contribute only zero here.
    groups = [
        a * b * (x - y) ** 2 / (a + b)
        for (a, x), (b, y) in combinations(zip(weights[-1], sites), 2)
    ]
    assert len(groups) == 153 and min(groups) >= Q(1, 400000 * 18**2)
    t = Q(1, 10**26)
    assert Q(".0015") / (32 * 800000 * 18**2) > 100 * 2744**3 * t
    # Every crossing control word has exactly one orientation per H.
    for a in product(tuple(product(range(2), range(2, 5))), repeat=5):
        counts = [0] * 32
        for x in product(*a):
            h = sum((name >= 2) << j for j, name in enumerate(x))
            counts[h] += 1
            e = [sum(pair) - name for pair, name in zip(a, x)]
            assert h == sum((name < 2) << j for j, name in enumerate(e))
        assert counts == [1] * 32
    print(
        "crossing control words",
        6**5,
        "orientations each",
        32,
        "complete-context pairs",
        153,
    )


if __name__ == "__main__":
    all_intervals()
    simplex_groups()
    gate()
    print(
        "18 versus at most 17 grouped outcomes: margins checked at 0 < t <= 1e-26 under the crossing support."
    )
