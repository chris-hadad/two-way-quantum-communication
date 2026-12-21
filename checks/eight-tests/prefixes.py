"""Outward bounds for the product comparison along survivor prefixes."""

from fractions import Fraction
from functools import cache
from math import factorial

if not __debug__:
    raise SystemExit("Refusing optimized Python because the checks use assertions.")

# Logarithms and powers below are in units of 1/Q. Endpoints are dyadic
# subdivisions of 1/3 or 1/4, so the subdivision itself is exact.
Q = 3 * 2**32 * 10**8


def up(n, d):
    return -(-n // d)


def log_small(n, d):
    """Upper bound on Q ln(n/d), 1 <= n/d <= 2."""
    assert d <= n <= 2 * d
    z = up(Q * (n - d), n + d)
    power = z
    result = 1  # tail from degree 41 is below 1 unit
    for j in range(1, 41, 2):
        result += up(2 * power, j)
        power = up(power * z * z, Q * Q)
    return result


assert 2 * Q * 9 < 41 * 3**41 * 8
LOG2 = log_small(2, 1)
LOW2 = int(sum(Fraction(2 * Q, j * 3**j) for j in range(1, 41, 2)))


def log_up(n, d):
    assert n > 0 and d > 0
    offset = 0
    while n < d:
        n *= 2
        offset -= LOW2
    while n > 2 * d:
        d *= 2
        offset += LOG2
    return offset + log_small(n, d)


@cache
def k(x):
    """Upper bound on Q * (h(x/Q) - (x/Q) ln 2)."""
    if not x:
        return 0
    return up(x * log_up(Q, 2 * x) + (Q - x) * log_up(Q, Q - x), Q)


def root_floor(integer, degree):
    lo, hi = 0, 1 << up(integer.bit_length(), degree)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**degree <= integer:
            lo = mid
        else:
            hi = mid
    return lo


@cache
def a(x):
    """Enclose Q * ((x/Q)^(8/7) + (1-x/Q)^(8/7))^(7/4)."""
    t = sum(root_floor(j**8 // Q, 7) for j in (x, Q - x))
    return (root_floor(t**7 // Q**3, 4),
            min(Q, 1 + root_floor((t + 2)**7 // Q**3, 4)))


@cache
def weight(t):
    """Upper bound on Q exp( (4/11) (.3) t/(2Q) )."""
    assert 0 <= t <= 2 * Q
    term = total = Q
    for j in range(1, 14):
        term = up(term * 3 * t, 55 * Q * j)
        total += term
    return total + 1


# The argument for weight is <= 1/9. In the moment series the factor
# exp((4/11) .3 sum p) is <= e < 3, and (4/11)(7/5)^8 < 6.
assert 2 * Q < 9**14 * factorial(14)
assert 4 * 7**8 < 6 * 11 * 5**8
assert Q * 6 * 6**44 < factorial(44)
DEN = [11**j * factorial(j) * Q**7 for j in range(44)]


def moment(lo, hi, m, r):
    """Upper bound on 8 Q L/11. m high F entries and r active tails."""
    low_a, high_a = a(hi)[0], a(lo)[1]
    small = up(Q * 5 * high_a, 5 * high_a + 2 * m * (Q - high_a))
    large = up(Q * 5 * (2 * Q - low_a), 5 * low_a + 2 * m * (Q - low_a))
    assert 5 * large <= 7 * Q
    t = min(m, r)  # align larger tail weights with the larger F entries
    w = weight(2 * hi)
    large_sum = t * w + (m - t) * Q
    small_sum = (2 * weight(Q - (1 + r) * lo)
                 + (1 + r - t) * w + (2 - m - r + t) * Q)
    series = 1
    for j, den in enumerate(DEN):
        z = up(small_sum + large_sum, 5)
        series += up(z**8 * 4**j, den)
        small_sum = up(small_sum * small, Q)
        large_sum = up(large_sum * large, Q)
    return log_up(series, Q) - (4 * 37 * Q // (11 * 25))


def corner(lo, hi, m, r):
    high_a = a(lo)[1]
    g = -4 * log_up(high_a, Q)
    result = (up(11 * moment(lo, hi, m, r), 8)
              + up(276 * k(hi), 1000)
              + 4 * log_up(4 * Q + high_a, 5 * Q)
              - 20 * r * lo // 1000 - 8 * (2 - m) * g // 1000)
    return 1000000 * result < 14560 * Q


def tails(lo, hi):
    return 276 * k(hi) + 20 * hi - 1520 * (Q - a(lo)[1]) < 42 * Q // 1000


def cover(test, stop, *args):
    def split(lo, hi):
        if test(lo, hi, *args):
            return 1
        assert (lo + hi) % 2 == 0 and hi > lo + 1, (test, args, lo, hi)
        mid = (lo + hi) // 2
        return split(lo, mid) + split(mid, hi)

    return split(0, stop)


def comparisons():
    # Control the interpolation in the normalized scores.
    assert 6**4 > 2 * 5**4
    assert 11 * Fraction(6, 55)**2 / 2 < Fraction(".552")
    assert Fraction(".008") * Fraction(6, 5) * Fraction(24, 5) < Fraction(".08")
    assert 14560 + 2 * 42 == 14644

    # At deficit .006244 per bank, compare the lower bound with ln(2311).
    rhs = (8 * (-1000 * log_up(2, 5) - 276 * LOG2) - (8 * 14644 + 12 * 6244) * Q // 1000)
    assert 724 * log_up(2311, 1) < rhs
    print("The product comparison alone requires effective size above 2311.")

    # Group by list hit. Even at this error the upper bound is below ln(2311).
    n, size, miss = 5**8, 2081, 96
    hit = 10000 - miss
    assert (hit * log_up(size * 10000, hit * 2311)
            + miss * log_up((n - size) * 10000, miss * 2311) < 0)
    assert 99 + n > 100 * 3907 and 5**8 < 2**100
    print("Mean list size 2081 requires error above .0096.")


if __name__ == "__main__":
    print("Tail intervals", cover(tails, Q // 4))
    for m in range(3):
        print("High entries", m, "intervals by active tails",
              [cover(corner, Q // 3, m, r) for r in range(3)])
    comparisons()
