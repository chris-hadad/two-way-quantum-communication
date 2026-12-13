"""Integer certificates for the all-rank comparison under orthogonal Bob columns."""

from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def shape_cells(shape):
    return [(i, j) for i, size in enumerate(shape) for j in range(size)]


def incidence_price(cells):
    return [[int(i == k or j == m) for i, j in cells] for k, m in cells]


def strict_below(matrix, limit):
    a = [[(limit if i == j else 0) - x for j, x in enumerate(row)] for i, row in enumerate(matrix)]
    while a:
        if a[0][0] <= 0:
            return False
        a = [[a[0][0] * x - r[0] * y for x, y in zip(r[1:], a[0][1:])] for r in a[1:]]
    return True


def shape_checks(k, limit):
    checked = 0
    for rows in combinations_with_replacement(range(5), 4):
        if sum(rows) != k:
            continue
        cells = shape_cells(rows[::-1])
        matrix = incidence_price(cells)
        # A hook has a single central cell adjacent to all the others.
        hook = any(sum(row) == k for row in matrix)
        assert strict_below(matrix, limit) == (not hook)
        if hook:
            assert sorted(rows) in ([0, 1, 1, 4], [1, 1, 1, 4], [1, 1, 1, 3])
        checked += 1
    assert checked == 7
    return checked


def price_bounds():
    left, right = Q(17, 4), Q(43, 10)

    def residual(y):
        return 1 + 3 / (y - 3) + 2 / (y - 2) - y

    assert residual(left) > 0 > residual(right)
    assert 12 / ((right - 3) * (right - 2)) > 1 + 3 / (left - 3) ** 2 + 2 / (left - 2) ** 2
    assert (Q(23, 5) - 2) ** 2 < 7 and 3 * Q(23, 5) - 12 > 1
    for _ in range(55):
        mid = (left + right) / 2
        if residual(mid) > 0:
            left = mid
        else:
            right = mid
    assert Q(53, 54) < (49 + left) / 54 < (49 + right) / 54 < Q(80, 81)
    assert (49 + right) / 54 < Q(107, 108)
    print("rank six and seven", float((49 + left) / 54), (55 + sqrt(7)) / 63)


def gap():
    # Centered projection inequality, then the slack at target rank seven.
    assert Q(9 * 49, 16) - 3 * (7 - Q(49, 16)) == Q(63, 4)
    assert Q(2, 3 * 7) < Q(1, 10) < Q(32, 100) ** 2
    assert (1152 - Q(1, 10)) / 7 > Q(1282, 100) ** 2
    assert Q(125, 10) ** 2 > 156
    assert 18432 * (Q(1152, 7) + Q(663552, 72)) * Q(4, 3) < 156**3 * Q(63, 8) ** 2
    assert Q(2, 3) / (7 * 9 * 1152) == Q(1, 108864)
    print("Rank-seven stability estimate gives a gap larger than 1/108864")


def masks():
    side = list(product(range(3), repeat=2))
    for shape, expected in [
        ((4, 0), (4, 8, 4, 0)),
        ((3, 3), (6, 12, 0, 18)),
        ((5, 1), (6, 12, 8, 10)),
    ]:
        a, b = shape
        low = side[:a] if b else list(product(range(2), repeat=2))
        cells = [(0, *x) for x in low] + [(1, *x) for x in side[:b]]
        counts = [0] * 4
        for (h, i, j), (g, u, v) in product(cells, repeat=2):
            counts[3 if h != g else int(i != u) + int(j != v)] += 1
        assert tuple(counts) == expected
    for d in (1, 9):
        p = Q(9 - d, 8)
        assert 0 <= p <= 1 and 8 * p + d == 9 and 4 * (4 + 2 * p) + d == 25
    print("Three mixed masks and both endpoints of the budget checked")


if __name__ == "__main__":
    print("Shapes at six and seven", shape_checks(6, Q(17, 4)), shape_checks(7, Q(23, 5)))
    price_bounds()
    gap()
    masks()
