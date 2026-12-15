"""One-dimensional moment bound and final constants. Standard library only."""

from fractions import Fraction as F
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Assertions required")

N = 10**15
p = F(5, 18)
beta = 1 - p
s = F(54, 1000)


@lru_cache(None)
def reduced(x):
    assert 1 <= x <= 2
    y = (x - 1) / (x + 1)
    a, b = y.numerator, y.denominator
    value = 0
    for k in range(1, 38, 2):
        value += (2 * N * a**k) // (k * b**k)
    # At most 19 downward roundings. The tail is below one grid unit.
    return F(value, N), F(value + 20, N)


@lru_cache(None)
def ln(x):
    x = F(x)
    assert x > 0
    power = 0
    while x < 1:
        x *= 2
        power -= 1
    while x >= 2:
        x /= 2
        power += 1
    a, b = reduced(x)
    c, d = reduced(F(2))
    if power < 0:
        c, d = d, c
    return a + power * c, b + power * d


@lru_cache(None)
def root(x, k):
    # A float only proposes the first integer to test.
    assert 0 <= x <= 1
    a, b = x.numerator * N**k, x.denominator
    y = int(float(x) ** (1 / k) * N)
    while y**k * b > a:
        y -= 1
    while (y + 1) ** k * b <= a:
        y += 1
    assert y**k * b <= a < (y + 1) ** k * b
    return F(y, N), F(y + 1, N)


@lru_cache(None)
def power_mean(m, t):
    a, b = root(m**5, 18)
    c, d = root((1 - t) ** 13 * (1 - t * m) ** 5, 18)
    return t * a + c, t * b + d


def secant(x):
    assert 0 < x < 1
    return (1 - root(x**18, 13)[1]) / (1 - x)


def height(m, t):
    assert t > 0
    return -ln(m)[0] + ((1 - t) / t * ln((1 - t) / (1 - t * m))[1] if t < 1 else 0)


def drop(m, t):
    if t == 0:
        return beta + p * m - root(m**5, 18)[1]
    return (1 - power_mean(m, t)[1]) / t


def credit(m, y):
    if m >= y / 4:
        return 0
    return s * (y / 4 - m + m * ln(4 * m / y)[0])


def main():
    m0 = F(1, 10000)
    assert -m0 * ln(m0)[0] < credit(m0, F(38, 100))
    assert N * 2 * 9 < 39 * 8 * 3**39
    c, d = root(F(1, 5**5), 18)
    ratio = (5 * ln(5)[1] - 4) / (5 * beta + p - 5 * d)
    assert 0 < ratio < 13 * F(38, 100) * secant(c)
    cases = [38, 39, 41, 45, 50, 62]
    for start, end in zip(cases, cases[1:]):
        r = 13 * F(start, 100)
        y = 1 - F(end, 100)
        stack = [(m0, F(1, 5), F(0), F(1), 0)]
        count = depth = 0
        while stack:
            a, b, left, h, z = stack.pop()
            assert z < 30
            cost = height(a, h) - r * secant(power_mean(a, h)[0]) * drop(b, left)
            if b * h * cost <= credit(b, y):
                count += 1
                depth = max(depth, z)
            elif z % 2:
                mid = (left + h) / 2
                stack.extend([(a, b, left, mid, z + 1), (a, b, mid, h, z + 1)])
            else:
                mid = (a + b) / 2
                stack.extend([(a, mid, left, h, z + 1), (mid, b, left, h, z + 1)])
        print(start, end, count, depth)
    high = max(F(62, 100) * ln(k)[1] + F(38, 100) * ln(5 - k)[1] for k in range(1, 5))
    assert ln(6)[1] + s * (
        ln(4)[1] - F(62, 100) * ln(3)[0] - F(38, 100) * ln(2)[0]
    ) < F(182, 100)
    assert (
        F(1, 2) * ln(6)[1] + s * high + 23 * ln(F(5, 2))[1] + F(182, 100) * F(6, 10**5)
        < (24 + s) * F(5, 6) * ln(3)[0]
    )
    assert F(1, 2) * ln(6)[1] + s * high + 23 * ln(F(5, 2))[1] < (24 + s) * (
        F(5, 6) * ln(3)[0] - F(4, 10**6)
    )
    assert (F(1, 2) * ln(6)[1] + s * high + 23 * ln(F(5, 2))[1]) / (
        (24 + s) * ln(2)[0]
    ) < F(1320796, 10**6)
    print("Upper bound below target by 4e-6 nats, below 1.320796 bits.")


if __name__ == "__main__":
    main()
