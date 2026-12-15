"""Independent integer/rational enclosures for the subset proof."""

from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Checks require assertions")


def exp_bounds(v):
    # Envelope for a rational exponential by summing through degree 17.
    assert 0 <= v <= 2
    low = sum(v**j / factorial(j) for j in range(18))
    return low, low + v**18 / factorial(18) / (1 - v / 19)


def entropy_le(m, cap):
    # Compare exponentials after raising to the common denominator.
    t = 3 * m
    n = t.denominator
    count = t.numerator
    assert t < F(3, 5)
    assert (1 / m) ** count * (2 / (1 - t)) ** (n - count) < exp_bounds(cap)[0] ** n


def odds_test(radius):
    # Combinations, including repetitions, since permutation does not change a product.
    nearest = 0
    failed = []
    for ks in combinations_with_replacement((1, 2, 3, 4), 3):
        a, b = [
            prod(k * 200 + d for k in ks) - prod(1000 - k * 200 - d for k in ks)
            for d in (-radius, radius)
        ]
        assert b >= a
        if a <= 0 <= b:
            failed.append(ks)
        if b < 0:
            nearest = max(
                nearest,
                F(
                    prod(k * 200 + radius for k in ks),
                    prod(1000 - k * 200 - radius for k in ks),
                ),
            )
    return nearest, failed


def main():
    for m_1000, target in [(30, F(59, 100)), (200, F(1, 2))]:
        rate = F(16, 17) * (1 - F(m_1000, 1000))
        assert rate > target and exp_bounds(rate)[0] * (1 - target) > 1
    nearest, bad = odds_test(24)
    assert not bad
    assert odds_test(25)[1] == [(1, 2, 4), (1, 3, 4)]
    print("Nearest product below one at radius .024", nearest)
    print("Unordered failures at radius .025", odds_test(25)[1])
    h0 = F(733, 1000)
    coefficient = F(78, 10**8)
    strength = F(368, 10000)
    retention = F(184, 1000)
    eta_max = F(59, 10**5)
    light = F(1, 5) - eta_max
    heavy = F(4, 25) + F(22, 5) * eta_max
    assert heavy + strength < light <= heavy + F(37, 1000)
    assert 1 - heavy / light > retention
    assert F(176, 824) > F(21, 100)
    assert F(21, 100) * strength - eta_max > F(7, 1000)
    rows = [(2, 21, 95, 733, 817), (8, 40, 90, 817, 1033), (30, 59, 69, 1033, 1610)]
    for site, eta_raw, edge, cap, next_cap in rows:
        eta = F(eta_raw, 10**5)
        m = F(site, 1000)
        b = F(59, 100) * m
        error = F(edge, 1000)
        # Contributions of c1, c2, c4+c5 and c6 upper bounded separately.
        quad = (1 / light) ** 2 + (F(2, 5) / strength) ** 2 * (1 + 2 / b + 1)
        assert eta**2 * quad < error**2
        assert 2 * (error + m) < F(1, 5)
        assert F(1, 5) - F(3, 2) * error >= F(57, 1000)
        entropy_le(m, F(cap, 1000))
        assert 2 * eta**2 > coefficient * (F(next_cap, 1000) - h0)
        print("Entropy cap", F(cap, 1000), "edge error below", error)

    # Use half the c6 comparison charge even on the initial pass.
    def quad(m):
        return 1 + (4 / m + 1 + 2) / retention**2

    assert eta_max**2 * quad(F(57, 1000)) < F(3, 100) ** 2
    assert eta_max**2 * (quad(F(17, 100)) + 3 / F(7, 1000)) < F(24, 1000) ** 2
    assert exp_bounds(F(161, 100))[0] > 5
    c = F(91629, 10**5)
    assert exp_bounds(c)[1] < F(5, 2)
    paid = coefficient * (c - h0) / (6 + coefficient)
    assert paid > F(23, 10**9)
    print(
        "Certified lower gap",
        paid,
        "nats, scaled by 1e12 and floored",
        paid * 10**12 // 1,
    )


if __name__ == "__main__":
    main()
