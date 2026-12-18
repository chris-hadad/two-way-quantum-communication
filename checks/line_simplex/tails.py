"""Exact scalar estimates for the unrestricted five-letter calculation."""

from fractions import Fraction as R
from math import factorial, isqrt
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Use assertions.")


@lru_cache(None)
def exp(x):
    assert abs(x) <= 3
    v = R(1)
    for j in range(36, 0, -1):
        v = 1 + x * v / j
    return R(int(v * 10**12) + 2, 10**12)


assert R(3**37, factorial(37)) / (1 - R(3, 38)) < R(1, 10**12)


def root(x):
    return R(isqrt(int(x * 10**24)), 10**12)


H = R("19.54")
rho = R(".87")
lo, hi = R(".92"), R("1.04")
U = R("3.006")
A = R("1.056")


def F(h):
    return 1 - rho / lo + rho * h / H


def constants():
    assert 5 * H > R(5, 2) ** 5
    assert 1 + (R(".015") + R(".041") * (1 - R(".369"))) / R(".75") < A
    assert exp(A + rho / H) < U < H / 4 / hi
    assert R(5, 2) ** 5 / lo < 107
    assert 1 - exp(-R(".004245")) > R("1.082") * R(".00391497")
    assert R(4) + exp(-R(".2")) < 5 / exp(R(".0369"))
    assert R(5, 2) ** 30 < 3**25 * (exp(6 * R(".003905")) - R(3, 10**12))
    assert H / hi > 13 > 4 * U and H / lo < 22
    # singleton threshold
    assert exp(2 * rho / lo) < 1 + H / (2 * hi)
    # at low h use m <= 1/2
    assert 2 * exp(A - 2 * (1 - F(R(1, 2)))) < 1
    # at high h use the tangent at h/4.
    for u in (R(10), H / lo):
        assert 4 * exp(A - 4 * (1 - F(u)) / u) < u
    # 4 exp(A - 4 (1-F(u))/u)/u is decreasing
    assert 4 * rho / lo < 10


def marked():
    worst = (R(100),)
    count = 0
    for j in range(1300):
        left, h = R(j, 100), R(j + 1, 100)
        fee = R(".008") if 300 <= j < 600 else R(0)
        b = 1 - F(h) + fee
        for k in range(1, 5):
            n = 4 - k
            if n:
                assert b > 0
                m = max(b, h / n)
                e = exp(A - b / m)
                t = e * b / m**2
                c = e * (1 - b / m)
            else:
                t = c = 0
            u = U - 2 * root(U * t * fee) + t * fee
            slack = min(
                x + k * (H / hi - x) / 4 - n * c - t * x - k * u for x in (left, h)
            )
            worst = min(worst, (slack, j, k))
            count += 1
    print("marked", count, "minimum in millionths", int(worst[0] * 10**6), worst[1:])
    assert count == 5200 and worst[0] > R(".046")


if __name__ == "__main__":
    constants()
    marked()
