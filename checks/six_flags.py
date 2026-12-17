"""Six flags. Balanced edges, weak high names and the singleton alternatives."""

from itertools import product
from math import ceil, comb

from flag_geometry import (
    R, active_refunds, affinity, check_rate, compatible, exp_bounds, sqrt_bounds,
)

if not __debug__:
    raise SystemExit("Enable assertions")

D = R(15625, 64)
FEE = R(24, 1000)
LAM = R(95, 100)
SIZES = range(204, 320)
BALANCED = R(25296, 10**6)
OVERALL = R(253, 10000)
UNITS = 10**9
PEAK = int(BALANCED * UNITS)


def coefficient(m):
    """Projection coefficient in units of 1/10000."""
    return min(6000, 3900 + 40 * (m - 204), 6000 - 25 * (m - 278), 5500 - 70 * (m - 306))


def prices():
    upper = active_refunds(D, FEE, LAM, SIZES, lambda m: R(coefficient(m), 10000))
    u = {m: ceil(value * UNITS) for m, value in upper.items()}
    assert all(0 < u[m] <= PEAK for m in SIZES)
    assert all(100 * u[m] <= 44 * PEAK for m in range(204, 217))
    # One inactive endpoint still gives M + 2T <= one peak.
    assert 2 * max(u[m] for m in range(204, 217)) < PEAK
    assert D * BALANCED == R(1581, 256) and BALANCED < OVERALL
    print("Deficit at J = 3.0007", check_rate(6, FEE, 16 * OVERALL / 64))
    return u


def weak_highs(u):
    caps = (R(1), R(1), R(60, 100), R(30, 100), R(25, 100))
    for highs in (3, 4):
        for weak in range(1, highs + 1):
            volume = 2**(6 - highs + weak) * 3**(highs - weak)
            q = R(14 * weak, 100)
            largest = -1
            for m in SIZES:
                if m > 2**(6 - highs) * 3**highs:
                    break
                p = max(R(0), 1 - R(volume, m))
                a = max(R(0), sqrt_bounds(p * (1 - q))[0] - sqrt_bounds(q * (1 - p))[1])
                largest = max(largest, (R(u[m], UNITS) - R(coefficient(m), 10000) * a**2)
                              / BALANCED)
            if highs == 3:
                assert largest < 0
            else:
                assert largest <= caps[weak]
    # Count the four-high cells when at most three directions are strong.
    for h, target in enumerate((375, 425, 625, 930)):
        total = sum(comb(6 - h, w) * comb(h, 4 - w) * caps[w] for w in range(5))
        assert total == R(target, 100)
        assert total + R(44, 100) * comb(h, 3) + (6 if h else 7) < 16
    assert 2 + 2 * 4 + 3 * caps[2] + 4 == R(158, 10) < 16
    print("Weak high names and level counts passed")


def adjacent(u, *, low_box_216, floor):
    """The special bound needs a 216-word low box, not just a small set size."""
    assert floor in (0, 14) and (floor or low_box_216)
    limit = PEAK // 2 if low_box_216 and floor else PEAK
    tests = 0
    for m, n in product(SIZES, repeat=2):
        if low_box_216 and n > 216:
            continue
        gap = u[m] + u[n] - limit
        if gap <= 0:
            continue
        g, h = coefficient(m), coefficient(n)
        budget = 1000 * min(g, h) * floor
        need = gap * (g + h) * m * n
        for r in range(m // 3 + 1):
            a = m - 2 * r
            if low_box_216:
                a = min(a, 108)
            b = m - r - a
            if low_box_216 and b > 108:
                continue
            tests += 1
            top = min((m - r) * n + 2 * r * r, 2 * (a * a + b * b + r * r))
            # The linear lower bound for L uses both coefficients.
            if g * h * 100000 * (m * n - top) >= need:
                continue
            # The restricted rare-name event uses the smaller coefficient.
            # Check signs first. No division by 1 - sqrt(2r/n) is valid.
            assert budget >= gap and (budget - gap)**2 * n >= 2 * r * budget**2
    assert tests > 0
    print("Low box 216 required, floor in percent, positive-excess triples",
          low_box_216, floor, tests)


def singleton_switches():
    # Here U and H bound D times the refund, in units of 1/10000.
    H = {m: 10000 * min(m - 110, 150, 420 - m) for m in SIZES}
    upper = active_refunds(D, FEE, LAM, SIZES, lambda m: R(H[m], 10000) / D)
    U = {m: ceil(D * 10000 * u) for m, u in upper.items()}
    assert all(0 < U[m] <= 61760 and 1000 * U[m] < 44 * H[m] for m in SIZES)
    assert max(U[m] for m in range(204, 217)) < 61760 // 2
    assert R(61760, 10000) < D * OVERALL

    # A largest high count a <= m/2 contradicts the common angle bound.
    assert R(319, 2 * 204) < (1 - 2 * R(44, 1000))**2
    removed, retained = 0, 320
    for m, n in product(SIZES, repeat=2):
        for a in range(m // 2 + 1, m + 1):
            top = min(a, n)**2 + (m - a)**2
            if compatible(m, n, top, m * n, U, H):
                removed = max(removed, m - a)
                retained = min(retained, m - 2 * (m - a))
    assert removed <= 54 and 144 < retained < 320
    assert R(54, 204) < R(52, 100)**2
    assert 2 * R(44, 1000) < R(19, 100) * (1 - R(52, 100))
    assert affinity(R(96, 204), R(81, 100)) < 1 - R(44, 1000)
    print("Most removed by one singleton switch and least retained after two", removed, retained)


def concentration(volume, outside):
    gamma = LAM * volume / (D * (1 - outside))
    assert gamma < 1
    # The exponential factor includes the additive term f + lambda - 1.
    bound = (outside * exp_bounds(LAM + FEE - 1)[1] / LAM
             + volume * exp_bounds(LAM + FEE - gamma)[1] / D)
    assert bound < 1
    print("Volume, omitted mass, upper exponential bound in ten-thousandths",
          volume, outside, ceil(10000 * bound))


if __name__ == "__main__":
    u = prices()
    weak_highs(u)
    adjacent(u, low_box_216=False, floor=14)
    adjacent(u, low_box_216=True, floor=0)
    adjacent(u, low_box_216=True, floor=14)
    # The proportional fibers (102,102,102) and (102,102) have 2r=n.
    assert u[306] + u[204] <= PEAK // 2
    singleton_switches()
    concentration(128, R(28, 100))
    concentration(162, R(14, 100))
    concentration(64, R(56, 100))
    assert max(1 + 2 * t + comb(6 - t, 2) for t in range(7)) <= 16
