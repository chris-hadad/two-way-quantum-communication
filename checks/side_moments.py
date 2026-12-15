"""One-thread exact interval proof for two arbitrary prior floor constants."""

from fractions import Fraction as Q
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


N = 10**18


def root(a, d):
    """Floor of the positive d-th root, by integer Newton."""
    if not a:
        return 0
    y = 1 << ((a.bit_length() + d - 1) // d)
    while True:
        z = ((d - 1) * y + a // y ** (d - 1)) // d
        if z >= y:
            assert y**d <= a < (y + 1) ** d
            return y
        y = z


@lru_cache(maxsize=20000)
def up(x, p):
    assert x >= 0 and p > 0
    y = (x**p.numerator) * (N**p.denominator)
    return Q(1 + root(y.numerator // y.denominator, p.denominator), N)


def series(x):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    y = sum(2 * z**j / j for j in range(1, 37, 2))
    # The positive tail is <= 2 z^37 / (37 (1-z^2)).
    high = y + 2 * z**37 / (37 * (1 - z * z))
    return Q((N * y).__floor__(), N), Q((N * high).__ceil__(), N)


two = series(Q(2))


@lru_cache(maxsize=5000)
def log_bounds(x):
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    x = x * Q(2) ** (-e)
    if x < 1:
        x *= 2
        e -= 1
    left, h = series(x)
    return left + min(e * two[0], e * two[1]), h + max(e * two[0], e * two[1])


@lru_cache(maxsize=5000)
def a_up(v):
    return v * log_bounds(v)[1] / (1 - v) if v else Q(0)


@lru_cache(maxsize=5000)
def b_up(v, r):
    return (up(v, r) - v) / (1 - v)


@lru_cache(maxsize=5000)
def bprime_lo(v, r):
    return (r * (1 - v) / v + 1) * (up(v, r) - Q(1, N)) / (1 - v) ** 2 - 1 / (
        1 - v
    ) ** 2


def certify(gap, r, theta, k, lo, hi, v0, m0):
    a, c = Q(lo, 1000), (1 - Q(hi, 1000)) / k
    b = gap * a
    q = 1 / r
    v0, m0 = Q(v0, 1000), Q(m0, 1000)
    assert 0 < v0 < m0 < c < 1 and 1 < q < 2 and b * (1 - r) > 1
    slope = -log_bounds(v0)[0] + (1 + b - b * q) * v0 + b * q * up(v0, 1 - r) - (1 + b)
    assert slope < 0, (a, c, v0, slope)

    leaves = 0
    worst = Q(-10)

    def check(x, y, left, h, depth):
        nonlocal leaves, worst
        if x >= h:
            return
        assert depth < 22, (a, c, x, y, left, h)
        p = (left + h) / 2
        rate = log_bounds(p)[0] + 1 + theta * log_bounds(p / c)[0]
        bias = p + theta * (p - c)
        # A(v) convex. B(v) concave, M=m+(1-m)B(v).
        # Use a chord for A and the tangent at y for B.
        by = b_up(y, r)
        bx = by - (y - x) * bprime_lo(y, r)
        val = Q(-10)
        for v, t in ((x, bx), (y, by)):
            for m in (left, h):
                M = m + (1 - m) * t
                lhs = (1 - m) * a_up(v) + bias - rate * m + b * (up(M, q) - m)
                val = max(val, lhs)
        if h == m0:
            # Need both value and derivative strictly negative at m0.
            Bmin = max(Q(0), b_up(x, r) - Q(1, N) / (1 - x))
            Mmax = h + (1 - h) * by
            val = max(
                val, (1 - h) * a_up(x) - h * log_bounds(h)[0] + b * (up(Mmax, q) - h)
            )
            val = max(
                val,
                -y * log_bounds(y)[0] / (1 - y)
                - log_bounds(h)[0]
                - 1
                - b
                + b * q * up(Mmax, q - 1) * (1 - Bmin),
            )
        if val < 0:
            leaves += 1
            worst = max(worst, val)
            return
        z = (x + y) / 2
        for u, w in ((x, z), (z, y)):
            for s, t in ((left, p), (p, h)):
                check(u, w, s, t, depth + 1)

    check(Q(0), v0, Q(0), m0, 0)
    print(
        f"alpha [{lo}/1000,{hi}/1000], c≥{c}, v0={v0}, m0={m0}, "
        f"{leaves} rectangles, maximum certified residual < {float(worst) / 2:.4g}",
        flush=True,
    )


def conclusion(total, theta, bad_charge, e):
    def low(x):
        return log_bounds(Q(x))[0]

    def high(x):
        return log_bounds(Q(x))[1]

    a = Q(62, 100)
    g_low = a * low(3) + (1 - a) * low(2)
    g_high = a * high(3) + (1 - a) * high(2)
    assert a * (high(4) + Q(1, 3) - low(Q(4, 3))) < g_low
    assert (1 + theta) * high(4) - theta * g_low < bad_charge
    gap = (
        (1 + total + theta) * Q(5, 6) * low(3)
        - high(6) / 2
        - total * high(Q(5, 2))
        - theta * g_high
        - bad_charge * e
    )
    assert gap > 0
    print(f"For e≤{e}, numerator gap > {int(gap * 10**10)}/10^10")


def main():
    print("Original price and floor")
    for bounds in [(380, 390, 50, 110), (390, 420, 45, 110), (420, 620, 25, 80)]:
        certify(13, Q(13, 18), Q(54, 1000), 4, *bounds)
    conclusion(23, Q(54, 1000), Q(182, 100), Q(6, 100000))
    print("Stronger price and floor")
    for bounds in [
        (380, 385, 120, 175),
        (385, 400, 110, 175),
        (400, 450, 80, 150),
        (450, 620, 50, 100),
    ]:
        certify(12, Q(8, 11), Q(75, 1000), 3, *bounds)
    conclusion(21, Q(75, 1000), Q(142, 100), Q(748, 1000000))


if __name__ == "__main__":
    main()
