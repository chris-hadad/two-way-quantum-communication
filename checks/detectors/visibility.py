"""Rational bounds on projective simulation of the three-block weak instrument."""

from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Enable assertions and use no arguments")

T = F(91, 2000000)
R = F(4, 117)
SCALE = 10**32


def roots(x):
    y = isqrt(x.numerator * SCALE**2 // x.denominator)
    lo, hi = F(y, SCALE), F(y + 1, SCALE)
    assert 0 <= lo and lo * lo <= x < hi * hi
    return lo, hi


def sector(angle):
    t = F(angle)
    p, q = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
    assert p > 0 and q >= 0 and p * p + q * q == 1
    return p, q


def primal(angles, x, y):
    p, q = sector(angles[0])
    u, v = sector(angles[1])
    r, s = sector(angles[2])
    a = (p * u, F(0), R * q * v)
    b = (F(1), q * r, 1 - R + R * p * s)
    d = (a[0] - a[2]) * (b[1] - b[2]) - (b[0] - b[2]) * (a[1] - a[2])
    coef = ((x - 1) * (b[1] - b[2]) - (y - 1) * (b[0] - b[2])) / d
    m = ((y - 1) * (a[0] - a[2]) - (x - 1) * (a[1] - a[2])) / d
    w = 1 - coef * a[2] - m * b[2]
    assert w > 0 and coef > 0 and m > 0
    assert (x, y, 1) == tuple(w + coef * g + m * h for g, h in zip(a, b))
    return w + roots(coef * coef + m * m)[1]


def witness(a, b):
    c = R * (1 - a - b)
    assert a > b > c > 0
    z = c**2 + (a**2 - c**2) * (b**2 / (b**2 - c**2) + (1 - b - c) ** 2 / (a**2 - b**2))
    assert z < 1

    def upper(t, a, b):
        u, v = a * a - c * c, b * b - c * c
        return roots((t * t * u + v) * (c * c / u + b * b / v))[1] - b - c

    s = F(3, 5)
    assert upper(s, b, a) < 0
    for t in (s, F(1)):
        total = 1 + max(0, upper(t, a, b)) + max(0, upper(t, b, a))
        assert total**2 * (1 + s**2) < (1 + t * s) ** 2


def main():
    labels = [prod(v) for v in product((1, -1, 0, 0, 0), repeat=3)]
    assert [labels.count(i) for i in (1, -1, 0)] == [4, 4, 117]
    x, y = roots(1 + T), roots(1 - T)
    # Rank test in dimension three, in units of 1/5.
    assert [
        sum((3, 1, 1)[:i]) ** 2 + sum((3, 1, 1)[: 3 - i]) ** 2 for i in range(4)
    ] == [25] * 4
    qutrit = 25 / (3 * x[0] + y[0] + 1) ** 2
    assert qutrit < F(".999981801")
    # Initial comparison. The second operator uses the complement direction.
    simple = max(primal((F(1, 3), 0, 0), i, j) for i, j in product(x, y))
    assert simple < F("1.000008") < F("1.000009") < (3 * x[0] + y[0] + 1) / 5
    assert 1 / simple**2 > F(".99998548")
    a, b = map(F, (".472342766", ".15549442"))
    witness(a, b)
    angles = (".363954189867", ".011299336151", ".048645741469")
    d = max(primal(angles, i, j) for i, j in product(x, y))
    lo, hi = 1 / d**2, 1 / (a * x[0] + b * y[0] + 1 - a - b) ** 2
    assert F(".99998558388102") < lo < hi < F(".99998558388108")
    # A difference limited to the last decimal place is not the claim.
    assert lo > F(".999981801") > qutrit
    print("Multiplicity 1,1,1 upper .999981801")
    print("Multiplicity 4,4,117 bracket .99998558388102 .99998558388108")


if __name__ == "__main__":
    main()
