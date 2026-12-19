"""Rational enclosures for the scale arguments."""

from fractions import Fraction as F
from functools import cache, lru_cache
from math import factorial

Q = 1 << 94


def require(test, *details):
    if not test:
        raise ArithmeticError(*details)


def ceil(x, y):
    return -(-x // y)


def scaled(x):
    return (Q * x.numerator) // x.denominator


def small_exp(p):
    """Bound exp(p/256) at integral 0 <= p <= 256 by positive series."""
    t = s = F(1)
    for k in range(1, 33):
        t = t * p / (256 * k)
        s += t
    return scaled(s), -scaled(-s - 2 * t / 33)


def reciprocal(pair):
    low_end, h = pair
    return Q * Q // h, ceil(Q * Q, low_end)


def times(left, right):
    return left[0] * right[0] // Q, ceil(left[1] * right[1], Q)


E = small_exp(256)
COARSE = [E, (Q, Q)]
for _ in range(62):
    COARSE.append(times(COARSE[-1], reciprocal(E)))
FINE = [reciprocal(small_exp(i)) for i in range(256)]
require(Q < factorial(10) * 256**10)
require(Q * 3**63 < 32 * 8**63)


@lru_cache(260000)
def exp1(v, d):
    """Q times exp(1 - v/d), v >= 0, d > 0."""
    require(v >= 0 and d > 0)
    if v >= 64 * d:
        return 0, 32
    j, remain = divmod(v * 256, d)
    m, i = divmod(j, 256)
    p = Q * remain // (256 * d)
    # Nine terms at the truncated argument. The first term is exact.
    # Every later term is short by under two integer units.
    term = p
    s = Q - p
    for k in range(2, 10):
        term = term * p // (k * Q)
        s += -term if k % 2 else term
    return times(times(COARSE[m], FINE[i]), (s - 20, s + 20))


@lru_cache(260000)
def atom(v, d):
    if v >= 64 * d:
        return 0, 2048
    lo, hi = exp1(v, d)
    return lo * v // d, ceil(hi * v, d)


@cache
def phi(x):
    a, b = atom(x.numerator, x.denominator)
    return F(a, Q), F(b, Q)


def exact(x):
    return (x, x)


def combination(*pairs):
    """Upper bound on sum of scalar times interval."""
    return sum(c * ab[c > 0] for c, ab in pairs if c)


def remainder(v, y, direction=1):
    """Upper enclosure for direction * R from the high comparison."""
    if not y:
        return combination((direction * v * (v - 2) / 2, phi(v)))
    return combination(
        (direction, phi(v * (1 - y))), (-direction * (1 + (v - 1) * y), phi(v))
    ) / (y * y)


def chords(function, start, end, curvature):
    """The true gap has second derivative at most curvature. Use lower endpoints."""
    stack = [(start, end, function(start), function(end))]
    covered = 0
    while stack:
        a, b, ga, gb = stack.pop()
        require(min(ga, gb) > 0 and b - a > F(1, 1 << 35), a, b, ga, gb)
        if min(ga, gb) * 8 >= curvature * (b - a) ** 2:
            covered += 1
        else:
            c = (a + b) / 2
            gc = function(c)
            stack.extend(((a, c, ga, gc), (c, b, gc, gb)))
    return covered


def surface(function, xr, yr, cxx, cyy):
    """Coordinate chord lower bound on a rectangle."""
    stack = [(*xr, *yr)]
    values = {}
    covered = 0
    while stack:
        a, b, c, d = stack.pop()
        for p in ((a, c), (a, d), (b, c), (b, d)):
            if p not in values:
                values[p] = function(*p)
                require(values[p] > 0, p, values[p])
        bottom = min(values[a, c], values[a, d], values[b, c], values[b, d])
        loss1, loss2 = cxx * (b - a) ** 2, cyy * (d - c) ** 2
        if 8 * bottom >= loss1 + loss2:
            covered += 1
        elif loss1 >= loss2:
            h = (a + b) / 2
            stack.extend(((a, h, c, d), (h, b, c, d)))
        else:
            h = (c + d) / 2
            stack.extend(((a, b, c, h), (a, b, h, d)))
    return covered
