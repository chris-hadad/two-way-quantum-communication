"""Ordinary endpoint dilation at floor .79, for every positive scale."""

from fractions import Fraction as Q
from sizes import UNIT, exponentials

if __name__ == "__main__" or not __debug__:
    raise SystemExit("Use python3 -IBS verify.py DIRECTORY")


P = 1000
SMALL = (0, 100, 200, 240, 260, 270, 280)
MID = (280, 284, 290, 305, 330, 420, 650, 950)
B = (880, 880, 880, 880, 800, 650, 300)

# Thousandths. Damping exponents by integer k in increasing order.
POSITIVE = (3040, 2620, 2475)
NEGATIVE = (4140, 2920, 2600)
LOW_COST = (4560, 4100, 3700, 3500, 3450, 3356)
MID_COST = (1773, 1793, 1840, 1920, 2020, 2100, 1870)

GRID = 1 << 13
LIMIT = 60 * GRID
LOW, HIGH = exponentials(GRID, LIMIT)


def phi(a, d):
    # phi(a/d). Linear interpolation, |phi''| <= 6.
    j, r = divmod(GRID * a, d)
    assert d > 0 and 0 <= j < LIMIT
    loss = -(-6 * UNIT // (8 * GRID**2))
    lo = ((d - r) * j * LOW[j] + r * (j + 1) * LOW[j + 1]) // (GRID * d)
    hi = -(-((d - r) * j * HIGH[j] + r * (j + 1) * HIGH[j + 1]) // (GRID * d))
    return lo - loss, hi + loss


def upper(a, b, d):
    if a <= d <= b:
        return UNIT
    return phi(b if b < d else a, d)[1]


def curvature(a, b, d):
    # Upper (v-2) exp(1-v), in units of 1/(GRID*UNIT). Peak at 3.
    j = -(-b * GRID // d) if b < 3 * d else max(3 * GRID, a * GRID // d)
    return (j - 2 * GRID) * (LOW[j] if j < 2 * GRID else HIGH[j])


def regular():
    # x in [.95,4], y=1-1/x in [-1/19,3/4]. Cost (19/10)(1-x)^2/x.
    D, n = 1 << 22, 256
    U = 76 * D
    floor = 760 * UNIT // P

    def visit(a, b, left, h):
        # v in [a,b]/D, y in [left,h]/U.
        total = 0
        for i in range(n):
            z = a * (U * n - max(i * h, (i + 1) * h))
            w = b * (U * n - min(i * left, (i + 1) * left))
            total += (2 * (n - i) - 1) * curvature(z, w, U * n * D)
        if 5 * max(a * a * total, b * b * total) < (
            19 * (floor - upper(a, b, D)) * n**2 * GRID * D**2
        ):
            return 1
        if 4 * U * (b - a) > b * (h - left):
            c = (a + b) // 2
            assert a < c < b
            return visit(a, c, left, h) + visit(c, b, left, h)
        m = (left + h) // 2
        assert left < m < h
        return visit(a, b, left, m) + visit(a, b, m, h)

    assert 5 * 40**2 * curvature(10, 10, 1) < 19 * GRID * (floor - upper(40, 40, 1))
    return visit(0, 40 * D, -4 * D, 57 * D)


def low(c, s, a, xmax):
    # m=a*x, h=s*x. Replace phi(v/x) by its maximum over 0 < x <= xmax.
    D = 1 << 24
    assert P < s < a <= 5 * P

    def visit(left, h):
        other = UNIT if left * P <= D * xmax else phi(min(left * P, 59 * D * xmax), D * xmax)[1]
        if P * (P * D * other + ((a - s) * D + (s - P) * h) * upper(left, h, D)) < a * c * D * UNIT:
            return 1
        m = (left + h) // 2
        assert left < m < h, (c, a, xmax, left, h)
        return visit(left, m) + visit(m, h)

    return visit(0, 16 * D)


def middle(c, b, a, xmin, xmax):
    # G=x*phi(v/x)+(m-h+v*(h-x))*phi(v)-m*c. h=1-b*(1-x)^2.
    D = P * (1 << 22)
    assert 0 < b <= P and P < a <= 2500 and 280 <= xmin < xmax <= 950

    def corner(x, v):
        # Return an upper bound on G times P^2 D^3 UNIT.
        M = a * (D - x) ** 2
        H = P * D**2 - b * (D - x) ** 2
        R = D * (M - H) + v * (H - x * P * D)
        f = phi(v, D)[R >= 0]
        return P**2 * D**2 * x * phi(v, x)[1] + P * R * f - c * M * D * UNIT

    def visit(left, h, i, j, li, lj, hi, hj):
        err = (2 * (h - left) ** 2 + 5 * (j - i) ** 2) * P**2 * D * UNIT
        if max(li, lj, hi, hj) + err < 0:
            return 1
        assert min(h - left, j - i) > 1, (c, b, a, left, h, i, j)
        if h - left > j - i:
            m = (left + h) // 2
            mi, mj = corner(m, i), corner(m, j)
            return visit(left, m, i, j, li, lj, mi, mj) + visit(m, h, i, j, mi, mj, hi, hj)
        m = (i + j) // 2
        lm, hm = corner(left, m), corner(h, m)
        return visit(left, h, i, m, li, lm, hi, hm) + visit(left, h, m, j, lm, lj, hm, hj)

    left, h, j = xmin * D // P, xmax * D // P, 16 * D
    return visit(left, h, 0, j, corner(left, 0), corner(left, j), corner(h, 0), corner(h, j))


def dilations(positive, negative, extra=Q(19, 10)):
    c, s, root = 790, 1500, 461
    small, mid = LOW_COST, MID_COST
    assert phi(root, P)[0] * P > c * UNIT
    assert (s - P) * (P - root) * c >= (P - c) * P**2
    assert 0 < s - P < P and 280 * s < P**2 and 420 < root < 650
    assert len(SMALL) == len(small) + 1 and len(MID) == len(mid) + 1 == len(B) + 1
    assert SMALL[0] == 0 and SMALL[-1] == MID[0] == 280 and MID[-1] == 950
    assert len(positive) == len(negative) == 3
    assert positive[0] >= positive[1] >= positive[2]
    assert negative[0] >= negative[1] >= negative[2]
    for j in (1, 2):
        for i in range(j + 2, 5):
            assert Q(i, j) ** negative[i - 2] >= Q(j + 1, j) ** negative[j - 1]
    for left, h, a in zip(SMALL, SMALL[1:], small):
        assert 0 <= left < h
        for k, power in enumerate(positive, 1):
            r = Q(power, P)
            assert 2 <= r <= 5
            x = Q(left, P)
            u = k + x * Q(s, P)
            g = Q(s, P) - 1
            rate = Q(a, P) + extra * g**2 * x / (k + g * x)
            if not x:
                assert a >= r * s
            else:
                assert x * rate < u
                assert (1 - x * rate / u) ** r.denominator <= (k / u) ** r.numerator
    last = P
    for left, h, b, a in zip(MID, MID[1:], B, mid):
        assert 0 < b <= last
        last = b
        # Check h(x)>=s*x through the left root. Concavity suffices.
        for end in (left, min(h, root)):
            if left <= end <= root:
                assert P**3 - b * (P - end) ** 2 >= end * s * P
        assert 2 * b * (P - left) ** 2 <= P**3
        for k, power in enumerate(negative, 2):
            r = Q(power, P)
            assert 2 <= r <= 5
            z = (1 - Q(h, P)) ** 2
            u = k - Q(b, P) * z
            q = 1 - Q(left, P)
            g = 1 - Q(b, P) * q
            rate = Q(a, P) + extra * g**2 / (k - 1 + q * g)
            assert z * rate < u
            assert (1 - z * rate / u) ** r.denominator <= (u / k) ** r.numerator


def value(t, upper=False):
    return Q(phi(t.numerator, t.denominator)[upper], UNIT)


def reject(fn, *args):
    try:
        fn(*args)
    except AssertionError:
        return
    raise AssertionError("Passed a defective schedule")


def controls():
    # The .79 comparison must allow a genuine real center.
    p = Q(4, 5), Q(1, 5)
    for k, t in enumerate((Q(2, 5), Q(19, 20)), 1):
        assert sum(x * value(t / x) for x in p) > Q(4, 5) > value(k * t, True)
    # Both costs adjacent to .28 fail if raised to these values.
    x = Q(28, 100)
    for h, m, v in (
        (Q(3, 2) * x, Q(337, 100) * x, Q(806, 1000)),
        (1 - Q(88, 100) * (1 - x) ** 2, Q(178, 100) * (1 - x) ** 2, Q(1293, 1000)),
    ):
        r = m - h + v * (h - x)
        assert x * value(v / x) + r * value(v, r < 0) - m * Q(79, 100) > Q(1, 4000)
    reject(low, 790, 1500, 3370, 280)
    reject(middle, 790, 880, 1780, 280, 284)
    # A negative raw slope at u=7/4 with probabilities (1,1,5)/7.
    u = Q(7, 4)
    assert 2 * Q(3, 2) * Q(1, 4) + 1 == u
    assert 2 * Q(7, 2) * Q(1, 4) + Q(19, 10) * Q(1, 4) ** 2 / Q(5, 4) > u
    reject(dilations, POSITIVE, NEGATIVE, 0)
    reject(dilations, (3040, 2620, 2600), NEGATIVE)
    reject(dilations, POSITIVE, (4500, 2920, 2600))


def verify():
    assert (6 + 16) * phi(16, 1)[1] * 400 < 760 * UNIT // P - phi(16, 1)[1]
    assert phi(18, 10)[0] * P > 800 * UNIT
    assert Q(76, 100) * (Q(8, 10) + Q(10, 18)) > 1
    assert Q(142, 100) ** 718 < 2**414 < Q(1543808, 10**6) ** 718
    assert all((1 + r) * Q(3, 4) ** r > 1 for r in (2, 5))
    dilations(POSITIVE, NEGATIVE)
    nlow = sum(low(790, 1500, a, h) for a, h in zip(LOW_COST, SMALL[1:], strict=True))
    nmid = sum(
        middle(790, b, a, x, h) for b, a, x, h in zip(B, MID_COST, MID[:-1], MID[1:], strict=True)
    )
    counts = regular(), nlow, nmid
    assert counts == (387, 370, 7940)
    controls()
    print("Dilation .79 (thousandths)", POSITIVE, NEGATIVE, counts, flush=True)
