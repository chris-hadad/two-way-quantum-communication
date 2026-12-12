"""Arithmetic checks for the two-orientation upper bound and the slope screen."""

from fractions import Fraction as F
from math import comb, factorial


def coefficients(a, b, c):
    """b L(1+a/(c+1)) as a rational combination of logs."""
    low, r = divmod(a, c + 1)
    return {low + 1: F(b * (c + 1 - r), c + 1), low + 2: F(b * r, c + 1)}


def terminal(a, b, c):
    n = a + b + c
    bound = coefficients(a, b, c)
    lhs = max(comb(n, a), comb(n, b), comb(n, c))
    rhs = comb(n, c) ** (c + 1)
    for k, x in bound.items():
        assert (x * (c + 1)).denominator == 1
        rhs *= k ** int(x * (c + 1))
    return lhs ** (c + 1) <= rhs


def split(a, b, c, i, left):
    total = comb(b + c, b)
    mass = cost = 0
    for t in range(max(0, i - c), min(b, i) + 1):
        w = comb(i, t) * comb(b + c - i, b - t)
        mass += w
        cost += w * (F(left * t, 1 + i - t) + F((a - left) * (b - t), 1 + c - i + t))
    assert mass == total
    assert cost <= total * F(a * b, c + 1)


def log_enclosure(x, m=100):
    assert 1 <= x <= 3
    y = (x - 1) / (x + 1)
    low = 2 * sum(y ** (2 * i + 1) / (2 * i + 1) for i in range(m))
    return low, low + 2 * y ** (2 * m + 1) / ((2 * m + 1) * (1 - y * y))


def check():
    tests, cuts, trials = 0, 0, 0
    for n in range(1, 16):
        for a in range(n + 1):
            for b in range(n - a + 1):
                c = n - a - b
                assert terminal(a, b, c)
                tests += 1
                for i in range(0, b + c + 1):
                    for left in range(0, a + 1):
                        split(a, b, c, i, left)
                        cuts += 1
    for v in [F(1, 200), F(1, 4), F(1, 2), F(9, 10)]:
        for k in range(1, 45):
            value = sum(
                comb(k, b) * v**b * (1 - v) ** (k - b) * F(b, k - b + 1)
                for b in range(k + 1)
            )
            assert value == v * (1 - v**k) / (1 - v)
            trials += 1
    # Replacing c+1 by c+2 on a single Bell pair gives half its actual yield.
    assert coefficients(1, 1, 0)[2] == 1 and coefficients(1, 1, 1)[2] == F(1, 2)
    z = F(101, 250)
    lo, hi = log_enclosure(F(3))
    assert z * log_enclosure(1 / z)[1] < lo / 3
    e = sum(F(1, factorial(i)) for i in range(20))
    assert 9 * (1 / e - lo / 3) < F(15079, 1000000)
    assert 1 / z < e < 3 and hi < F(11, 10)
    print(
        tests,
        "terminal cases,",
        cuts,
        "direct cuts including all exchanges,",
        trials,
        "binomial shifts, two slope screens and Bell control",
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check()
