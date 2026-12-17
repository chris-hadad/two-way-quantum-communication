"""Four flags. Fiber lists, commuting averages and the shared marginal test."""

from collections import Counter
from itertools import product
from math import ceil

from flag_geometry import (
    R, active_refunds, affinity, check_rate, compatible, exp_bounds, log_bounds,
    loss_at_least, partitions,
)

if not __debug__:
    raise SystemExit("Enable assertions")

D = R(625, 16)
FEE = R(13, 1000)
SIZES = range(34, 47)
# The integer tables bound D times the refund in units of 1/10000.
UNITS = 10000
TARGET = 20570
PEAK = 5090
MIDDLE = 3413
U = dict(zip(SIZES, (826, 2279, 3413, 4246, 4793, 5070, 5090, 4865, 4408, 3730,
                     2840, 1749, 464)))
H = {m: 100 * k for m, k in zip(SIZES, (
    1879, 1984, 2086, 2188, 2289, 2389, 2463, 2425, 2383, 2336, 2284, 2224, 2153,
))}


def prices():
    upper = active_refunds(D, FEE, 1 - FEE, SIZES, lambda m: R(H[m], UNITS) / D)
    assert U == {m: ceil(D * UNITS * u) for m, u in upper.items()}
    assert all(0 < U[m] <= PEAK and 2 * U[m] < H[m] for m in SIZES)
    assert max(U[m] for m in SIZES if m <= 36) <= MIDDLE
    assert 4 * PEAK < TARGET
    total = R(TARGET, UNITS) / D
    assert total == R(526592, 10**7)
    assert FEE - 3 * total / 16 == R(31264, 10**7)
    print("Deficit at J = 3.0007", check_rate(4, FEE, total / 16))


def lists(k, b, d):
    """k common survivors, b and d changed survivors. Test every pair of lists."""
    for m in range(34, min(46, k * b) + 1):
        for n in range(34, min(46, k * d) + 1):
            for x, y in product(partitions(m, k, b), partitions(n, k, d)):
                top = sum(min(i, j)**2 for i in x for j in y)
                if compatible(m, n, top, m * n, U, H):
                    yield m, n, x, top


def low_edges():
    count = 0
    for m, n, x, top in lists(18, 3, 2):
        count += 1
        assert x[-1] <= 3
        # A different 36-word box cannot be high on the changed axis.
        for t in (34, 35, 36):
            z = affinity(R(x[-1], m), R(t - 24, t))
            assert not compatible(m, t, z.numerator, z.denominator, U, H)
        for p in (1, 2):
            # Divide by p to charge a whole or a half share of the low cell.
            needed = p * U[m] + U[n] - (p + 1) * MIDDLE
            assert loss_at_least(p * H[m], H[n], top, m * n, needed)
    assert count == 14
    assert max(6 * MIDDLE, 4 * MIDDLE + PEAK, 3 * MIDDLE + 2 * PEAK) <= TARGET
    print("Balanced switches with 18 common survivors", count)


def averaging(k, b, d, volume, expected, exception=None):
    # The numerator of the first averaging loss has denominator k*m.
    largest = dict.fromkeys(SIZES, 0)
    for m, n, x, top in lists(k, b, d):
        largest[m] = max(largest[m], k * m - sum(i * i for i in x))
    assert tuple(largest.values()) == expected
    for m in SIZES:
        q, r = divmod(m, volume)
        lower = k * (volume * m - q * volume**2 - r**2)
        # Two such losses must cover the loss on the union.
        assert (2 * largest[m] * volume < lower) == (m != exception)
    print("Averaging numerators", (k, b, d), expected)


def rare(m):
    return int(m in (39, 41, 43))


def switches():
    counts = []
    for k in (24, 27, 36, 48):
        count = 0
        for m, n, x, top in lists(k, 3, 2):
            count += 1
            if k == 24:
                assert m - 2 * x[-1] > 32
            if k == 27:
                assert m - 3 * x[-1] > 24
            if k == 48:
                assert x[-1] <= 4
            if k in (24, 36):
                # In a five-cell violation each pair exceeds TARGET - 3*PEAK.
                needed = U[m] + U[n] - (TARGET - 3 * PEAK)
                if not loss_at_least(H[m], H[n], top, m * n, needed):
                    assert x[-1] <= rare(m)
        counts.append(count)
    for k in (36, 48, 64):
        count = 0
        for m, n, x, top in lists(k, 4, 1):
            count += 1
            assert m - x[0] <= 3
        counts.append(count)
    assert counts == [261, 261, 292, 508, 18, 150, 150]
    assert 34 - 2 * 3 > 16 and 34 - 3 - 2 * 4 > 16
    print("Further balanced and singleton switches", counts)


def one_singleton():
    # Split the all-high refund between its two one-low neighbors.
    half_bound = 5050
    for m in SIZES:
        assert m - 3 * rare(m) > 32
        for n in SIZES:
            z = affinity(R(rare(n), n), R(m - 32 - 2 * rare(m), m))
            needed = U[m] + 2 * U[n] - 2 * half_bound
            assert loss_at_least(H[m], 2 * H[n], z.numerator, z.denominator, needed)
    assert 2 * half_bound + 2 * PEAK <= TARGET


def example(pairs, active, size):
    """Check the active rectangles and bound all other orientations, including nulls."""
    assert len(set(pairs)) == len(pairs)
    count = 0
    for mask in product((0, 1), repeat=4):
        survivors, losses = Counter(), Counter()
        for pair in pairs:
            survivors[tuple(pair[k][i] for i, k in enumerate(mask))] += 1
            losses[tuple(pair[1 - k][i] for i, k in enumerate(mask))] += 1
        if active(mask):
            assert len(survivors) == size and size * len(losses) == len(pairs)
            count += 1
        else:
            # Zero-mass words contribute zero. Drop squared affinities on the rest.
            K = sum(exp_bounds(1 - (1 - FEE) * len(pairs) / (D * x))[1]
                    for x in survivors.values()) / D
            assert K < 1
    lo, hi = log_bounds(size / D)
    lower = D * (lo + 1) - (1 - FEE) * size
    upper = D * (hi + 1) - (1 - FEE) * size
    assert 2 < count * lower <= count * upper < R(TARGET, UNITS)
    return count


def examples():
    high = product(range(3), repeat=4)
    low = product((3, 4), repeat=4)
    assert example(list(product(high, low)), lambda cell: sum(cell) == 2, 36) == 6
    # Removing two diagonal pairs on the first axes makes a correlated law.
    high = (x for x in product(range(4), range(3), range(2), range(2))
            if x[:2] not in ((0, 0), (1, 1)))
    low = product((4,), (3, 4), (3, 4), (3, 4))
    assert example(list(product(high, low)), lambda cell: cell[:2] == (0, 0), 40) == 4
    print("Independent and correlated examples passed")


if __name__ == "__main__":
    prices()
    low_edges()
    averaging(9, 9, 4, 27, (0, 8, 16, 22, 16, 24, 26, 26, 24, 16, 22, 16, 8))
    averaging(12, 8, 3, 48, (0, 11, 22, 31, 22, 33, 32, 35, 0, 0, 44, 0, 0), 44)
    assert 2 * U[44] + PEAK + 2 * MIDDLE <= TARGET
    switches()
    one_singleton()
    examples()
