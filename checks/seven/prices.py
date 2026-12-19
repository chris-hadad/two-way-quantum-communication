"""Rational constants, matching controls and local adversaries at seven."""

from fractions import Fraction as F
from itertools import combinations
from math import factorial
import sys

if not __debug__ or len(sys.argv) != 1:
    raise RuntimeError("Use assertions and no arguments")


def upper(x):
    assert abs(x) <= 3
    out = F(1)
    for i in range(36, 0, -1):
        out = 1 + x * out / i
    return out + F(3**37, factorial(37)) / (1 - F(3, 38))


k, lam, lo, hi, charge, f = map(
    F, (".84", ".145", "-.046", ".0225", ".00313", ".005485")
)
smin, smax = F(".008"), F(".01142")
D = F(5, 2) ** 7


def constants():
    assert D < F(".9711") * 630
    assert k * (1 - upper(-f / k)) > F(".00546713") > F(".005467")
    assert (D * upper(F("-.005467"))) ** 6 < 3**35
    for s, ceiling in [(".01106", ".9644"), (".01023", ".8920")]:
        assert F(s) * D / 7 < F(ceiling)
    assert F(".9711") * upper(F(".02455") / k) < 1
    assert upper(F(".05") / k) < F("1.062")
    assert max(hi + F("2.5") * F(".011"), lo + F("2.5") * F(".035")) == F(".05")
    assert lo - F("2.5") * smax + F(".050") == F("-.02455")
    assert 1 - lo / k < F("1.06")
    assert 4 * upper(F("1.06") - F("3.5")) < F(".5")
    for x, y in ((420, 136), (400, 135), (210, 110), (100, 72), (50, 42)):
        assert F(x, 1000) / k <= F(".5")
        assert F(y, 1000) < lam * (1 - upper(-F(x, 145)))
    # The exponential table iterates both signs of a step of size 1/10000.
    unit = 10**14
    for sign in (-1, 1):
        x = F(sign, 10000)
        base = unit + sign * 10**10 + 500000 + sign * 16 - int(sign < 0)
        assert unit * upper(x) < base + 1 and unit > base * upper(-x)
    assert upper(F(1, 10000)) < 1 + F(1, 10000) + F(1, 10**8)


def ordinary_pair():
    # A two-letter side, the other side absent. All half heights vary freely.
    def bounds(q, p):
        x = (-q - 2 * p) / k
        return (
            k * (1 - upper(x)) - q - F("2.5") * p,
            k * (1 - 1 / upper(-x)) - q - F("2.5") * p,
        )

    s = F(".01106")
    assert bounds(lo, -s)[1] < F(".0027")
    assert bounds(hi, -s)[0] > F(".00552")
    # Concavity gives the entire slope interval for each endpoint price.
    for u in (smin, smax):
        for q, refund in ((lo, charge), (hi, 0)):
            assert bounds(q, -u)[0] + refund > f + (u - s) / 2
    # A common q in the allowed interval cannot pay both profiles without
    # matching. The two-name test needs q>.013 by the quadratic exponential.
    cutoff = F(".013")
    assert s / 2 - (2 * s - cutoff) ** 2 / (2 * k) < f
    assert F(".008") / 2 < f
    # Eliminate w with a convex combination of the two four-name supports.
    # The resulting cap increases in p for p<=0, and decreases in q at p>=0.
    # Every selected h minimizer lies in the interior test interval.
    r = F(".3835")
    assert (2 + 2 * r) / upper(hi / k) > F("2.5")
    assert 2 / upper((hi + 4 * F(".035")) / k) > F(".5")
    assert 4 * upper((-lo + 4 * smax) / k) < 10
    p0 = F(".023")
    x, y = [(-cutoff - d * p0) / k for d in (2, 4)]
    a, b = 1 / upper(-x), 1 / upper(-y)
    height = k * (1 - (1 - r) * a - r * b) - cutoff - F("2.5") * p0
    d_lo = 2 * (1 - r) * a + 4 * r * b - F("2.5")
    d_hi = 2 * (1 - r) * upper(x) + 4 * r * upper(y) - F("2.5")
    assert height + max(-p0 * d_lo, (F(".035") - p0) * d_hi) < F(".00252") < f


def match(columns):
    # Each column is (uses the low q everywhere, five unnormalized heights).
    t = [sum((b[i] for low, b in columns if low), F()) for i in range(5)]
    assert all(sum(b[i] for _, b in columns) == 1 for i in range(5))
    top = max(t)
    weighted = [F() for _ in range(5)]
    correction = F()
    for low, b in columns:
        if low:
            correction += charge * (5 * max(b) - sum(b)) / 5
        for i, weight in enumerate(b):
            factor = (top - t[i]) / (1 - t[i]) if t[i] < 1 else F(0)
            assert 0 <= factor <= 1
            q = lo if low else hi - (hi - lo) * factor
            weighted[i] += q * weight
            if not low:
                correction -= charge * weight * factor / 5
    assert weighted == [hi - (hi - lo) * top] * 5
    assert correction >= 0
    return correction


def mixtures():
    # All Q occupancy vertices of the five-cube, partial overlap, and the
    # case where several Q answers peak on distinct names.
    zero = (F(0),) * 5
    for n in range(32):
        x = tuple(F(n >> i & 1) for i in range(5))
        assert match([(True, x), (False, tuple(1 - t for t in x)), (False, zero)]) == 0
    x = tuple(map(F, ("1", ".9", ".3", ".2", ".4")))
    y = tuple(1 - t for t in x)
    assert match([(True, x), (False, y)]) == 0
    dense = [(True, tuple(F(i != j, 4) for i in range(5))) for j in range(5)]
    assert match(dense) == charge / 4
    cycle = [
        (False, tuple(F(i in (j, (j + 1) % 5), 2) for i in range(5))) for j in range(5)
    ]
    assert match(cycle) == 0
    triangle = [(False, tuple(F(i in (0, 1)) for i in range(5)))]
    triangle += [
        (False, tuple(F(i in e, 2) for i in range(5)))
        for e in combinations(range(2, 5), 2)
    ]
    assert match(triangle) == 0
    for p in (F(".01"), F(".25"), F(".5"), F(".99")):
        blend = [
            (low, tuple(t * v for v in b))
            for t, rows in ((p, triangle), (1 - p, dense))
            for low, b in rows
        ]
        assert match(blend) == (1 - p) * charge / 4


if __name__ == "__main__":
    constants()
    ordinary_pair()
    mixtures()
    print("Constant, two- and four-name, and matching controls passed.")
