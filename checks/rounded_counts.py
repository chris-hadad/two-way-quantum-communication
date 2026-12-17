"""Scalar threshold checks and the integer-volume obstruction. Run python3 -BS rounded_counts.py."""

from fractions import Fraction as Q
from math import factorial
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

PRICES = run_path(str(Path(__file__).with_name("rounding.py")))["PRICES"]


def exponential(x):
    assert abs(x) <= 3
    t = sum(x**j / factorial(j) for j in range(31))
    e = 2 * abs(x) ** 31 / factorial(31)
    return t - e, t + e


def logarithm(x):
    u = (x - 1) / (x + 1)
    assert abs(u) < Q(1, 10)
    t = 2 * sum(u**j / j for j in range(1, 21, 2))
    e = 2 * abs(u) ** 21 / (21 * (1 - u * u))
    return t - e, t + e


def constants():
    c = Q(935, 1000)
    a, b = Q(67, 100), Q(1415, 1000)
    assert a * exponential(1 - a)[1] < c
    assert b * exponential(1 - b)[1] < c
    v = Q(100, 43)
    assert v * exponential(1 - v)[1] < a * c
    assert exponential(b - 4)[1] < (1 - b / 2) ** 2


def support_fee():
    # A side for which no common rank works at the 30-site support prices.
    cap = Q(97, 100) * exponential(1 - Q(97, 100) - Q(164, 1000))[1]
    for k in range(1, 5):
        t = Q(18, 100) if k < 4 else Q(4, 10)
        F = t * (exponential(1 - 10 * t)[0] + 3 * exponential(1 - Q(10, 3) * t)[0])
        rank = k * t * exponential(1 - k * t)[1]
        assert F - max(rank, cap) > Q(16, 10000)
    print("Support prices at 30 fail the rounding test at each rank, gap above .0016")


def obstruction():
    # A uniform subset of m high-side words with independent losses.
    # Compare with every allowed product, including artificial sizes.
    for n, (price, fee) in PRICES.items():
        la, f = Q(price, 1000), Q(fee, 10000)
        q = la * Q(2, 5) ** n
        m = int(1 / q + Q(1, 2))
        assert 1 <= m < 3**n
        ranks = {
            2 ** (2 * i + j) * 3**k
            for i in range(n + 1)
            for j in range(n - i + 1)
            for k in range(n - i - j + 1)
        }
        below = max(k for k in ranks if q * k <= 1)
        above = min(k for k in ranks if q * k >= 1)
        # log phi(q*m) minus the log of the largest allowed denominator.
        true = logarithm(q * m)[0] + 1 - q * m
        cap = max(
            logarithm(la)[1] + 1 - f - la,
            *(logarithm(q * k)[1] + 1 - q * k for k in (below, above)),
        )
        gap = true - cap
        assert gap > 0
        if n == 13:
            assert gap > Q(450123, 10**9) > Q(45, 100000) > n * Q(29, 10**6)
            print(
                "Thirteen",
                m,
                below,
                above,
                "log gap above",
                int(gap * 10**9),
                "billionths",
            )
    print("Every integer mask fails the indicated row at all 28 lengths")


if __name__ == "__main__":
    constants()
    support_fee()
    obstruction()
