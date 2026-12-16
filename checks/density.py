"""Rational endpoint certificate for complete linear reports. Only display uses floats."""

from fractions import Fraction as Q
from functools import cache
from math import factorial


@cache
def power(value, exponent, upper=True):
    """Floor or strict upper dyadic neighbor by integer power comparisons."""
    p, q = Q(exponent).as_integer_ratio()
    x, y = Q(value).as_integer_ratio()
    assert p > 0 and x > 0
    unit = 1 << 44
    goal = (x**p * unit**q) // (y**p)
    a, b = 0, 1 << ((goal.bit_length()+q-1)//q)
    while b-a > 1:
        mid = (a+b)//2
        if mid**q <= goal:
            a = mid
        else:
            b = mid
    assert a**q <= goal < b**q
    return Q(b if upper else a, unit)


def exponential(x, upper=True):
    x = Q(x)
    assert 0 < x < 2
    # After degree 20 the ratio of consecutive terms is below one half.
    return (sum(x**i/factorial(i) for i in range(21))
            + (2*x**21/factorial(21) if upper else 0))


def mass(m, d, upper=True):
    if m == 1:
        return Q(1)
    a = power(m, d, upper)
    if m == 4:
        return (a+4)/5
    root = power(5, Q(1, 2), upper)
    return (a+2*power((root+1)/2, d, upper)+2*power((root-1)/2, d, upper))/5


def mean(m, d, t, upper=True):
    return sum(power(mass(i, d, upper), 1/t, upper) for i in (m, 5-m))/2


def check_end(d, k, c, gain):
    t = c*(d-k)
    w = max(mean(m, d, t) for m in (1, 2))
    delta = {1: Q(5, 2), 2: 5 / power(8, Q(1, 2), False), 3: Q(25, 16)}
    lhs = exponential(gain) * power(delta[k], c) * power(w, t)
    rhs = power(6, d/2, False)
    assert lhs < rhs
    print(f"d={str(d):>5} k={k} C={str(c):>7} gain>{float(gain):.4f}"
          f" ratio upper bound {float(lhs/rhs):.10f} (rounded display)")


JUNCTION = Q(51, 14)


def check():
    a, b = Q(63, 100), Q(101, 100)

    for left, right, k, c in ((2, JUNCTION, 1, a), (JUNCTION, 6, 2, b),
                              (6, 12, 3, 2)):
        for d in (left, right):
            gain = Q(1786, 10000) if d == JUNCTION else Q(18, 100)
            check_end(Q(d), k, Q(c), gain)
    # The junction improvement is in line_price.py.

    # Common low and high density tails.
    assert exponential(Q(4, 10)) < Q(3, 2) < exponential(Q(41, 100), False)
    assert 4 < exponential(Q(139, 100), False)
    u, v = Q(655, 1000), Q(96, 1000)
    assert (8*u-3)**2 > 5 and 0 < 3-8*v and (3-8*v)**2 < 5
    assert 8*u < 7 and 7*(u**6+v**6) < Q(74, 100)
    for m in (2, 3, 4):
        assert exponential(Q(138, 100))*mass(m, 12) < m**12
    assert Q(138, 100)-Q(41, 100)**2-Q(74, 100) > Q(18, 100)
    assert 12*Q(2, 10)+Q(69, 100)-Q(139, 100)**2-Q(74, 100) > Q(18, 100)
    print("All endpoint and tail bounds passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
