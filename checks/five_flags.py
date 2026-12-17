"""Five flags. Switch restrictions and the product test on the ten middle boxes."""

from functools import cache
from itertools import combinations, product
from math import ceil, comb, prod

from flag_geometry import (
    R, active_refunds, affinity, check_rate, compatible, loss_at_least, partitions, tangent,
)

if not __debug__:
    raise SystemExit("Enable assertions")

D = R(3125, 32)
FEE = R(162, 10000)
SIZES = range(83, 119)
UNITS = 10000
PEAK = 15950
TARGET = 128000
# Both tables use 1/10000 as the unit for D times the normalized quantities.
H = {m: 100 * k for m, k in zip(SIZES, (
    4448, 4553, 4658, 4763, 4867, 4970, 5073, 5175, 5277, 5379, 5480, 5580,
    5681, 5780, 5880, 5979, 6078, 6176, 6142, 6105, 6065, 6025, 5983, 5939,
    5893, 5846, 5796, 5743, 5688, 5629, 5567, 5501, 5429, 5349, 5259, 5102,
))}
U = dict(zip(SIZES, (
    1207, 3065, 4784, 6368, 7820, 9142, 10339, 11413, 12365, 13200, 13920, 14526,
    15023, 15410, 15692, 15870, 15947, 15924, 15803, 15586, 15276, 14873, 14380,
    13799, 13131, 12377, 11540, 10620, 9620, 8540, 7383, 6149, 4840, 3457, 2002, 475,
)))
B = R(44, 100)
SCALE = 10**10


def prices():
    upper = active_refunds(D, FEE, 1 - FEE, SIZES, lambda m: R(H[m], UNITS) / D)
    assert U == {m: ceil(D * UNITS * u) for m, u in upper.items()}
    assert all(0 < U[m] <= PEAK and 1000 * U[m] < 27 * H[m] for m in SIZES)
    assert 8 * PEAK < TARGET
    assert 1 - 2 * R(27, 1000) == R(946, 1000)
    print("Deficit at J = 3.0007", check_rate(5, FEE, R(TARGET, UNITS) / D / 32))
    return upper


def balanced_switches():
    largest = []
    for m in SIZES:
        maximum = -1
        for r in range(m // 3 + 1):
            # Fix the rare count r and maximize over a >= b >= r.
            tops = dict.fromkeys(SIZES, 0)
            for a in range((m - r + 1) // 2, m - 2 * r + 1):
                b = m - r - a
                # f(y) sums the squared minima with a, b and r.
                f = [3 * j * j for j in range(r + 1)]
                f += [r * r + 2 * j * j for j in range(r + 1, b + 1)]
                f += [r * r + b * b + j * j for j in range(b + 1, a + 1)]
                f += [f[-1]] * (118 - a)
                for n in SIZES:
                    # By piecewise convexity and symmetry only 0,r,b,a matter.
                    top = max(f[n], f[r] + f[n - r], f[b] + f[n - b])
                    if a <= n:
                        top = max(top, f[a] + f[n - a])
                    tops[n] = max(tops[n], top)
            for n, z in tops.items():
                if not compatible(m, n, z, m * n, U, H):
                    continue
                maximum = max(maximum, r)
                assert r <= 14 and 100 * r <= 14 * m
                assert m - 2 * r > 72 and m - 4 * r > 48
                assert m - 4 * r > 64 or m >= 94
                needed = U[m] + U[n] - 2 * PEAK + 2200 * r
                assert loss_at_least(H[m], H[n], z, m * n, needed)
        largest.append(maximum)
    assert min(largest) >= 0
    print("Largest possible rare counts by high set size", largest)


def singleton_switches():
    # A largest fiber at most m/2 already fails the common angle bound.
    assert R(118, 2 * 83) < R(946, 1000)**2
    for m, n in product(SIZES, repeat=2):
        for a in range(m // 2 + 1, m - 11):
            top = min(a, n)**2 + (m - a)**2
            assert not compatible(m, n, top, m * n, U, H)
    # Restricting two singleton switches leaves too many words.
    assert 83 - 2 * 11 > 48
    assert 83 * (1 - 3 * R(14, 100)) - 11 > 32
    assert R(48, 83) + R(28, 100) < R(946, 1000)**2


def one_singleton():
    assert R(2 * 14, 83) < R(59, 100)**2
    assert 2 * R(27, 1000) < R(14, 100) * (1 - R(59, 100))
    for m in range(83, 97):
        # Every high name in an active 96-word box has mass above .14.
        z = affinity(R(14, 100), R(m - 64, m))
        assert z < 1 - R(U[m], H[m])
    for k in (9, 10, 11):
        # Missing vertices spoil at most two tests apiece. Each
        # surviving test costs at least 30 rare words over its edges.
        assert k * PEAK - 550 * 30 * (2 * k - 17) < TARGET


def all_balanced():
    # Two disjoint low pairs would average the all-high indicator over
    # every axis. Each loss is strictly below (1 - m/243)/2.
    for m, n in product(SIZES, range(83, 109)):
        z = R(108, 2 * n) * (1 + R(m, 243))
        assert not compatible(m, n, z.numerator, z.denominator, U, H)
    assert max(2 * t + comb(5 - t, 2) for t in range(1, 5)) <= 8
    print("Singleton and all-balanced reductions passed")


@cache
def product_losses(shape):
    """Lower bounds on product-test failure, rounded down at every split."""
    losses = [0] * (prod(shape) + 1)
    if len(shape) == 1:
        return losses
    for width in sorted(set(shape)):
        rest = list(shape)
        rest.remove(width)
        sub = product_losses(tuple(rest))
        for m in range(1, len(losses)):
            best = min(slice_cost(x, sub) for x in partitions(m, prod(rest), width))
            losses[m] = max(losses[m], best // (m * m))
    return losses


def slice_cost(x, sub):
    # The diagonal terms and both orders of every off-diagonal pair.
    return sum(a * a * sub[a] for a in x) + sum(
        max(b * (a - b) * SCALE, a * b * (sub[a] + sub[b]))
        for a, b in combinations(x, 2)
    )


def middle(upper):
    shape = (2, 2, 3, 3, 3)
    assert prod(shape) == 108
    cells = [x for x in product((2, 3), repeat=5) if tuple(sorted(x)) == shape]
    assert len(cells) == 10
    even = [T for T in product((0, 1), repeat=5) if sum(T) in (2, 4)]
    parity = max(
        sum(sum(a == b for a, b, t in zip(i, j, T) if t) % 2 == 0 for j in cells)
        for i in cells for T in even
    )
    assert parity == 6
    # The product test uses the common B and unscaled U(m/D).
    for m in SIZES:
        tangent(m / D, 1 - FEE, B)
    penalty = B - max(upper.values())
    assert penalty > 0
    beta = product_losses(shape)
    assert beta[108] == 0 and beta[98] > R(48, 1000) * SCALE
    for k, limit in ((9, 114062), (10, 126735)):
        maximum, size = max(
            (k * u - penalty * (k - parity) * R(beta[m], SCALE), m)
            for m, u in upper.items() if m <= 108
        )
        assert maximum < R(limit, 10**6) < R(TARGET, UNITS) / D
        print("Middle cells, maximizing size, upper millionths", k, size, ceil(10**6 * maximum))


if __name__ == "__main__":
    upper = prices()
    balanced_switches()
    singleton_switches()
    one_singleton()
    all_balanced()
    middle(upper)
