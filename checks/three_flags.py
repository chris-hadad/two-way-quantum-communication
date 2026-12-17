"""Three flags. Price three words outside the union of three covering sets."""

from functools import cache
from itertools import product
from math import ceil

from flag_geometry import (
    R, RATE, ROOT_GRID, exp_bounds, log_bounds, loss_at_least, partitions, tangent,
)

if not __debug__:
    raise SystemExit("Enable assertions")

D = R(125, 8)
PRICE = R(98, 1000)
LIFT = R(1032, 10000)
LIMIT = R(31, 100)
BASE = dict(zip(range(12, 20), (R(j, 1000) for j in (490, 246, 90, 12, 4, 57, 163, 316))))
H = dict(zip(range(12, 20), (R(j, 10) for j in (0, 57, 68, 79, 89, 92, 85, 0))))


def prices():
    # Bound the log of the maximum extra exponential cost divided by LIFT.
    assert 1 - log_bounds(LIFT / PRICE)[0] - (
        (1 - PRICE) / PRICE * log_bounds(1 / (1 - PRICE))[0]) < 0
    assert 3 * LIFT < LIMIT <= min(BASE[12], BASE[19])
    assert 12 / D < 1 < 19 / D
    for m in range(12, 20):
        A = m / D
        assert D - m * exp_bounds(1 - A)[1] >= BASE[m]
        # Round the coefficient up to make the scalar test harder.
        B = R(ceil(ROOT_GRID * H[m] * exp_bounds(A - 1)[1] / m), ROOT_GRID)
        tangent(A, R(1), B, outside=1 - PRICE)
    exact = 3 * PRICE / 125
    omitted = (3 - R(114, 10000)) * PRICE / 125
    assert exact == R(2352, 10**6) and exact > omitted > 3 * RATE
    assert log_bounds(R(5, 2))[1] - R(5, 6) * log_bounds(3)[0] < RATE
    print("Deficits for three answers and with omitted mass", exact, omitted)


def pair_at_least(m, n, z, bound=LIMIT):
    return loss_at_least(H[m], H[n], z.numerator, z.denominator, bound - BASE[m] - BASE[n])


@cache
def table(k, b, d):
    """All positive-fiber lists still possible below the cutoff."""
    cases = {}
    for m, n in product(range(13, 19), repeat=2):
        if BASE[m] + BASE[n] >= LIMIT:
            continue
        for first, second in product(partitions(m, k, b), partitions(n, k, d)):
            x = tuple(i for i in first if i)
            y = tuple(j for j in second if j)
            z = R(sum(min(i, j)**2 for i in x for j in y), m * n)
            if not pair_at_least(m, n, z):
                cases[x, y] = z
    return cases


def pairs():
    full, near, extra = (8, 8), (8, 7), (8, 8, 1)
    regular = {
        (full, full), ((7, 7), (7, 7)), (full, near), (near, full),
        (near, near), (extra, full),
    }
    for k in (8, 9, 12):
        cases = table(k, 3, 2)
        assert set(cases) == regular
        for (x, y), z in cases.items():
            # If a positive intersection is smaller than its maximum,
            # the squared numerator loses at least this much.
            m, n = sum(x), sum(y)
            loss = min(2 * min(i, j) - 1 for i in x for j in y)
            if x == y and len(set(x)) == 1:
                # Three equalities around the square force the fourth.
                loss *= 2
            assert pair_at_least(m, n, z - R(loss, m * n))
    additional = {
        ((16,), (16,)), ((15,), (15,)), ((14,), (14,)),
        ((15, 1), (15,)), ((15,), (16,)), ((16,), (15,)),
    }
    assert set(table(16, 3, 2)) == regular | additional | {((15,), (15, 1))}
    assert set(table(16, 4, 1)) == additional

    # Both orders of the exceptional pair, including the first prefix.
    z = R(129, 136)
    assert table(8, 3, 2)[extra, full] == z
    assert BASE[17] >= LIFT / 3
    assert pair_at_least(17, 16, z, R(29, 100))
    assert LIFT < 7 * LIFT / 3 < R(29, 100)

    # A pair of one-low cells has a member full on the common axis.
    five_full = (3,) * 5
    assert table(3, 6, 6)
    for x, y in table(3, 6, 6):
        assert five_full in (x, y)
        assert all(sum(v) != 15 or v == five_full for v in (x, y))
    assert 15 % 9 != 0

    # In a triple with a size-17 cell split its coefficient between
    # the adjacent comparison and the other comparison.
    assert loss_at_least(H[17] / 2, H[16], z.numerator, z.denominator, R(15, 100))
    for shape in ((4, 9, 4), (4, 6, 6), (8, 3, 2), (12, 3, 2)):
        for (x, y), z in table(*shape).items():
            if 17 in (sum(x), sum(y)):
                n = sum(x) + sum(y) - 17
                assert n in (15, 16)
                assert loss_at_least(H[17] / 2, H[n], z.numerator, z.denominator, R(11, 100))
    assert BASE[17] + 2 * min(BASE[15], BASE[16]) + R(15 + 11, 100) > LIMIT
    print("Adjacent and opposite fibers, exceptional prefixes and triples passed")


def covering():
    # Fix one center at zero by permuting the five names on each axis.
    words = list(product(range(5), repeat=3))
    cubes, layers = [], []
    for center in words:
        counts = [sum(x == y for x, y in zip(center, w)) for w in words]
        cubes.append(sum(1 << i for i, k in enumerate(counts) if k == 0))
        layers.append(sum(1 << i for i, k in enumerate(counts) if k == 1))
    assert min((layers[0] & b).bit_count() for b in layers) == 17
    assert 2 * 48 - 17 + 36 <= 122 and 3 * 36 <= 122
    gaps = []
    for k in range(4):
        a, b, c = [cubes] * (3 - k) + [layers] * k
        gaps.append(125 - max((a[0] | v | w).bit_count() for v, w in product(b, c)))
    assert gaps == [6, 3, 5, 26]

    # A slice of a pair of boxes is contained in two opposite rectangles
    # or one 4 by 3 rectangle. A missing row and column have nine sites.
    assert 25 - 8 - 13 >= 3
    assert 9 - max(3 + 3, 4 + 3 - 1) >= 3
    print("Missed words with zero through three layers", gaps)


if __name__ == "__main__":
    prices()
    pairs()
    covering()
