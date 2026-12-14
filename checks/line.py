"""Rational bounds for the integer slopes and the first-segment repair."""

from fractions import Fraction as Q
from math import factorial


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def log_bounds(x):
    # Use the odd series for twice atanh, with a geometric upper tail.
    assert 1 <= x <= 3
    t = (x - 1) / (x + 1)
    s = sum(2 * t**j / j for j in range(1, 50, 2))
    return s, s + 2 * t**51 / (51 * (1 - t * t))


def exp_lower(x):
    assert x >= 0
    return sum(x**j / factorial(j) for j in range(20))


def exp_upper(x):
    assert 0 <= x <= 4
    return exp_lower(x) + Q(5, 4) * x**20 / factorial(20)


def later():
    stop = Q("0.406")
    a2_lo, a2_hi = log_bounds(Q(3, 2))
    assert a2_hi < stop
    assert (2 + stop) * Q(4, 5) * stop < 1
    # Geometric error and large-occupation cases in the proof.
    assert (1 - Q(4, 5) * stop**2) * Q(3, 20) / (1 + Q(3, 20) * stop**2) > Q(1, 8)
    assert Q(1, 4) * (Q(3, 8) - stop**2 / 4) / (1 + Q(3, 8)) > stop**2 / 8
    z = 4 * stop / 3
    assert Q(3, 4) * (1 - z * exp_upper(1 - z)) > stop**2 / 8
    # The small-occupation bound is uniform for 0 < a <= stop.
    assert Q(5, 4) > 3 * stop
    assert 1 / (Q(4, 5) * stop**3 * exp_lower(Q(5, 4) / stop)) < Q(86, 100)
    assert Q(8, 9) * (1 - Q(2, 5) * stop**3) > Q(86, 100)
    assert a2_lo > Q("0.4054")
    print("Uniform rational endpoints for every integer m >= 2 pass.")


def first():
    a, upper_a = log_bounds(Q(2))
    c = Q("0.531")
    assert 1 / (a * exp_lower(Q(1))) < c
    assert c * Q("0.88") / Q("0.94") < Q(1, 2)
    # Counterexample at one loss before redistributing the charges.
    v = Q(39, 40)
    bad = 1 / exp_upper(upper_a / v) + (1 - v) / exp_upper(upper_a * (1 + v / 2))
    assert bad > Q("0.50010")
    print("First test, lower bound (rounded)", float(bad))
    # v <= 1/5. Compare both functions after division by v, at v=1/5.
    assert a > Q(1, 5) and Q(4, 5) > upper_a
    assert Q(1, 32) < (1 - 1 / exp_lower(a / 10)) / 2
    # The transfer when one paired mode has mass at least 0.85.
    z = Q("0.85")
    tau = Q("0.3")
    assert c / ((1 + z / 2 - (1 - z)) * exp_lower(a * tau)) < a / 2
    assert a / 2 > 1 - z
    assert 1 / exp_lower(a * (Q(1, 2) + 1 / (2 * (1 - z)))) < (1 - z) / 2
    assert (1 / exp_lower(a * (Q(1, 2) + z - tau * (1 - z) / z)) + (1 - z) / 2) < Q(
        1, 2
    )
    # Active contribution loses at least 1/10 of the relative deficit.
    assert (1 - Q("0.12") / Q("0.2")) * (1 - Q(71, 100)) > Q(1, 10)
    assert Q(71, 100) ** 2 > Q(1, 2)
    # Bound the two summands in opposite directions on each v interval.
    top = Q(0)
    for j in range(200, 1000):
        lo, hi = Q(j, 1000), Q(j + 1, 1000)
        cut = 1 - z / lo
        ceiling = Q("0.12")
        aterm = 1 / exp_lower(a / hi)
        for u in (Q(0), ceiling, min(ceiling, max(Q(0), hi * cut))):
            upper = aterm * (1 - max(cut, u / hi) / 10) + c * (1 - lo) / (
                1 + lo / 2 - u
            )
            top = max(top, upper)
    assert top < Q("0.4994")
    print("First line, 800 closed intervals. Upper bound (rounded)", float(top))


if __name__ == "__main__":
    later()
    first()
