"""Shared scalar, projection and rate comparisons for the flag counts."""

from fractions import Fraction as R
from functools import cache
from math import isqrt

if not __debug__:
    raise SystemExit("Enable assertions")

ROOT_GRID = 10**12
RATE = R(781, 10**6)
J = R(30007, 10000)


def sqrt_bounds(x):
    assert isinstance(x, (int, R)) and x >= 0
    k = isqrt(int(x * ROOT_GRID**2))
    return R(k, ROOT_GRID), R(k + 1, ROOT_GRID)


@cache
def exp_bounds(x):
    """Taylor polynomial of degree 46 and a geometric tail."""
    assert isinstance(x, (int, R)) and abs(x) <= 5
    if x < 0:
        lo, hi = exp_bounds(-x)
        return 1 / hi, 1 / lo
    x = R(x)
    term = total = R(1)
    for k in range(1, 47):
        term = term * x / k
        total += term
    return total, total + (term * x / 47) / (1 - x / 48)


@cache
def log_bounds(x):
    """Twice the inverse hyperbolic tangent through degree 89."""
    assert isinstance(x, (int, R)) and x > 0
    x = R(x)
    if x < 1:
        lo, hi = log_bounds(1 / x)
        return -hi, -lo
    z = (x - 1) / (x + 1)
    assert z <= R(1, 2)
    total = 2 * sum(z**k / k for k in range(1, 91, 2))
    return total, total + 2 * z**91 / (91 * (1 - z * z))


def tangent(A, lam, B, *, p=None, outside=None):
    """Check Appendix D on the whole domain p <= z <= y."""
    assert A > 0 and lam > 0 and B >= 0
    alpha = lam * A
    if outside is None:
        outside = lam
    if p is None:
        p = sqrt_bounds(A / 4)[0]
    assert 0 < p <= 1 and p * p <= A / 4 and outside > 0
    slope = alpha - B
    assert slope > 0
    assert A * exp_bounds(1 - alpha)[0] * slope * exp_bounds(1)[0] * outside**2 >= 1

    # The two endpoint tests agree at y = p. At z = y the remaining
    # minimum is at one, by the increasing cubic in the log derivative.
    T = 1 - alpha - B * (1 - 2 * p)
    assert slope * p**2 + T > exp_bounds(alpha * (1 - 1 / p**2))[1]
    assert 3 * slope * p**2 + 2 * alpha * p + alpha * (1 - alpha + B) > 0
    assert slope + alpha + alpha * (1 - alpha + B) + alpha * (1 - alpha - B) > 0

    # At z = p only the larger root in x = y^2 can add a minimum.
    disc = (T - alpha * slope)**2 + 8 * slope * alpha * T
    if disc > 0:
        lo, hi = sqrt_bounds(disc)
        lo = max(p**2, (alpha * slope - T + lo) / (4 * slope))
        hi = (alpha * slope - T + hi) / (4 * slope)
        if hi >= p**2:
            assert lo * (slope * lo + T) >= p**2 * exp_bounds(alpha * (1 - 1 / hi))[1]


def active_refunds(D, fee, lam, sizes, coefficient):
    """Return upper bounds on U(m/D) after checking both clamped tails."""
    assert sizes.step == 1 and sizes.start > 1
    upper = {}
    for m in range(sizes.start - 1, sizes.stop + 1):
        A = m / D
        u = fee + log_bounds(A)[1] + lam * (1 - A)
        if m in sizes:
            tangent(A, lam, coefficient(m))
            assert u > 0
            upper[m] = u
        else:
            tangent(A, lam, R(0))
            assert u < 0
            assert lam * A < 1 if m < sizes.start else lam * A > 1
    return upper


def loss_at_least(g, h, num, den, bound):
    """Test L(g,h,num/den) >= bound, checking the sign before squaring."""
    assert g >= 0 and h >= 0 and den > 0 and num >= 0
    a = g + h - 2 * bound
    return a >= 0 and den * a**2 >= den * (g - h)**2 + 4 * g * h * num


def compatible(m, n, num, den, U, h):
    """Strict angle test for two active cells, assuming 0 < U/h < 1/2."""
    a = (h[m] - U[m]) * (h[n] - U[n])
    b = U[m] * U[n]
    left = (a + b) * den - h[m] * h[n] * num
    return left < 0 or left**2 < 4 * a * b * den**2


def affinity(p, q):
    """Upper bound on squared binary affinity, with p <= q."""
    assert 0 <= p <= q <= 1
    s, t = p * q, (1 - p) * (1 - q)
    return s + t + 2 * sqrt_bounds(s * t)[1]


@cache
def partitions(total, cap, slots):
    """Nonincreasing fiber sizes, retaining all empty fibers."""
    if slots == 0:
        return ((),) if total == 0 else ()
    return tuple(
        (k,) + rest
        for k in range((total + slots - 1) // slots, min(total, cap) + 1)
        for rest in partitions(total - k, k, slots - 1)
    )


def check_rate(n, fee, mean):
    """The mean is the normalized refund sum divided by 2^n."""
    assert n >= 4 and mean >= 0
    assert log_bounds(R(5, 2))[1] - R(5, 6) * log_bounds(3)[0] < RATE
    deficit = fee - J * mean
    assert deficit > n * RATE
    return deficit


def self_test():
    for x in (R(0), R(1, 7), R(1), R(5, 2)):
        lo, hi = sqrt_bounds(x)
        assert lo**2 <= x < hi**2
        a, b = exp_bounds(x)
        assert exp_bounds(-x) == (1 / b, 1 / a)
        if x:
            y = x if x >= 1 else 1 + x
            a, b = log_bounds(y)
            assert log_bounds(1 / y) == (-b, -a)
    assert partitions(3, 3, 3) == ((1, 1, 1), (2, 1, 0), (3, 0, 0))
    assert partitions(5, 2, 2) == ()
    assert loss_at_least(1, 1, 1, 4, R(1, 2))
    assert not loss_at_least(1, 1, 1, 4, R(3, 2))
    # Equality in the angle test does not allow two positive refunds.
    U, h = {1: 1}, {1: 4}
    assert not compatible(1, 1, 1, 4, U, h)
    assert compatible(1, 1, 2, 4, U, h)
    tangent(R(1), R(1), R(1, 2))
    for args in (dict(p=R(51, 100)), dict(outside=R(1, 2))):
        try:
            tangent(R(1), R(1), R(1, 2), **args)
        except AssertionError:
            continue
        raise AssertionError("Invalid scalar test passed")
    # An equality at the stated J passes a weaker check using only three.
    mean = R(1, 200)
    try:
        check_rate(4, 4 * RATE + J * mean, mean)
    except AssertionError:
        pass
    else:
        raise AssertionError("The rate comparison must be strict")
    print("Scalar enclosures, fiber counts and strict projection tests passed")


if __name__ == "__main__":
    self_test()
