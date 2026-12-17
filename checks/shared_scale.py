"""Verify one signed complex trigonometric score and its two common-scale prices."""

from functools import cache
from math import isqrt, comb, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")

N = 34
C, LAM, F, G = 112690000, 957049319, 13537000, 7979000
A = (
    12143683,
    23461455,
    21508020,
    18519770,
    15099427,
    11353911,
    7831165,
    4590430,
    2097781,
    283515,
    -728527,
    -1251134,
    -1184316,
    -901500,
    -451868,
    -197819,
    0,
    0,
    77143,
    113639,
    183381,
    106476,
    76987,
    6513,
    19998,
    5221,
    25355,
    0,
    7290,
    0,
    -22679,
    -77820,
    -67235,
    -34920,
    21907,
    38896,
    39637,
)
B = (
    0,
    -113363,
    -199606,
    -264386,
    -306801,
    -325910,
    -319399,
    -287409,
    -235480,
    -179303,
    -137683,
    -91998,
    -49859,
    -7460,
    4283,
    11112,
    0,
    0,
    4962,
    16761,
    15660,
    15967,
    14738,
    10825,
    3017,
    -1191,
    -4085,
    0,
    -425,
    0,
    -11978,
    -13508,
    -9724,
    175,
    5113,
    7558,
    3956,
)
H = 10**9
D = 8
Q = 1 << 80
T = 1 << 20
R = 64
assert len(A) == len(B) == 37 and B[0] == 0
FREQ = [j for j, (a, b) in enumerate(zip(A, B)) if a or b]
WEIGHTS = [isqrt(A[j] ** 2 + B[j] ** 2) + 1 for j in FREQ]


def ceil(a, b):
    return -(-a // b)


@cache
def exp(x):
    """exp(x/Q) outward in units Q."""
    assert -3 * Q <= x <= 3 * Q
    if x < 0:
        a, b = exp(-x)
        return Q * Q // b, ceil(Q * Q, a)
    a = b = lo = hi = Q
    for i in range(1, 33):
        a, b = a * x // (i * Q), ceil(b * x, i * Q)
        lo += a
        hi += b
    return lo, hi + b


def times(a, b):
    vals = [x * y for x in a for y in b]
    return min(vals) // Q, ceil(max(vals), Q)


def trig(x):
    """Interval powers of cos(x)+i sin(x), including zero frequency."""
    assert abs(x) <= 4 * Q

    def series(s):
        a = b = lo = hi = Q if not s else abs(x)
        for k in range(1, 24):
            den = (2 * k + s) * (2 * k + s - 1) * Q * Q
            a, b = a * x * x // den, ceil(b * x * x, den)
            if k % 2:
                lo -= b
                hi -= a
            else:
                lo += a
                hi += b
        lo -= b
        hi += b
        return (-hi, -lo) if s and x < 0 else (lo, hi)

    def intersect(u, v):
        u, v = max(-Q, u), min(Q, v)
        assert u <= v
        return u, v

    p, q = series(0), series(1)
    s, t = (Q, Q), (0, 0)
    yield s, t
    for _ in range(1, len(A)):
        a, b = times(p, s), times(q, t)
        c, d = times(p, t), times(q, s)
        s, t = intersect(a[0] - b[1], a[1] - b[0]), intersect(c[0] + d[0], c[1] + d[1])
        yield s, t


def bernstein():
    """Use the tangent half-angle transform on both signs, including infinity."""
    m = len(A) - 1
    deg = 2 * m
    c = [0] * (deg + 1)
    for j, (a, b) in enumerate(zip(A, B)):
        for k in range(2 * j + 1):
            base = comb(2 * j, k) * (b if k % 2 else a) * (-1) ** (k // 2)
            for r in range(m - j + 1):
                c[k + 2 * r] += base * comb(m - j, r)
    assert c[0] == sum(A) and c[-1] == sum((-1) ** j * a for j, a in enumerate(A))
    # Independent exact complex evaluation at several integer ratios.
    for t in (-5, -2, -1, 1, 2, 5):
        x, y, z = 1, 0, 1 + t * t
        total = 0
        for j, (a, b) in enumerate(zip(A, B)):
            total += (a * x + b * y) * z ** (m - j)
            x, y = x * (1 - t * t) - 2 * t * y, y * (1 - t * t) + 2 * t * x
        assert total == sum(v * t**j for j, v in enumerate(c))
    den = lcm(*(comb(deg, k) for k in range(deg + 1)))

    def test(row, depth):
        if min(row) > 0:
            return 1
        assert row[0] > 0 and row[-1] > 0 and depth < 22
        left = []
        right = []
        for k in range(deg, -1, -1):
            left.append(row[0] << k)
            right.append(row[-1] << k)
            row = [x + y for x, y in zip(row, row[1:])]
        return test(left, depth + 1) + test(right[::-1], depth + 1)

    return [
        test([v * sgn**k * (den // comb(deg, k)) for k, v in enumerate(c)], 0)
        for sgn in (-1, 1)
    ]


def scalar():
    assert exp(3 * Q // 2)[1] < 5 * Q
    curvature = ceil(
        4 * sum(w * j * j for w, j in zip(WEIGHTS, FREQ)) + 5 * (LAM + 7 * H), 4 * H
    )

    def bound(x):
        assert x % 2 == 0
        val = sum(
            a * p[int(a < 0)] + b * q[int(b < 0)] for a, b, (p, q) in zip(A, B, trig(x))
        )
        m = (C + LAM) * Q + x * H
        rhs = Q * (val + LAM * exp(x // 2)[0]) - m * exp(-x // 2)[int(m >= 0)]
        assert rhs > 0, (x / Q, rhs / (Q**2 * H))
        return rhs

    for s in (-3, 3):
        a, b = exp(s * Q)
        assert LAM * a > (C + LAM + s * H) * Q
        assert LAM * b < H * Q if s < 0 else LAM * a > H * Q
    stack = [(-3 * Q, 3 * Q, bound(-3 * Q), bound(3 * Q))]
    count = 0
    while stack:
        x, y, a, b = stack.pop()
        if 8 * min(a, b) >= H * curvature * (x - y) ** 2:
            count += 1
            continue
        assert y - x >= Q // (1 << 22)
        z = (x + y) // 2
        v = bound(z)
        stack.extend(((x, z, a, v), (z, y, v, b)))
    return count


def geometric(x, y, k):
    """floor bound on x^(k/R) y^(1-k/R) in arbitrary common units."""
    assert 0 <= k <= R and R & (R - 1) == 0
    if k == R:
        return x
    while k:
        z = isqrt(x * y)
        k *= 2
        if k >= R:
            y = z
            k -= R
        else:
            x = z
    return y


def prices(s, t):
    # Lower normalized prices for exp(z) in [s,t] / Q.
    a = (s * s + Q * Q) // (5 * Q)
    b = (s * s + D * Q * Q) // ((3 + 2 * D) * Q)
    disc = 4 * R * R * a * b
    out = []
    for k in range(R + 1):
        h = (2 * k - R) * (a - b)
        w = max(Q, (isqrt((h * h + disc) * Q**4) - h * Q * Q) // (2 * R * a * b))
        # w/Q ≤ optimizer ≤ (w+1)/Q.
        den = 4 * (w + 1) * (Q + t) ** 2
        left = 10 * Q * (Q**2 + a * w) ** 2 // den
        right = 10 * Q * (Q**2 + b * w) ** 2 // den
        out.append(isqrt(geometric(left, right, k)))
    return tuple(out)


def budget(k):
    if k == 0:
        return G * Q
    if k == R:
        return F * Q
    return geometric(F * R * Q // k, G * R * Q // (R - k), k)


BUDGET = tuple(budget(k) for k in range(R + 1))
UNIT = Q ** (N - 1)


@cache
def endpoint(z):
    x = z * Q // T
    s, t = exp(x)
    return s, t, prices(s, t), [p for p, q in trig(2 * x)]


def point(p, h, width):
    u = tuple(ceil(x**N, UNIT) for x in h)
    v = tuple(((x * (Q - width) // Q) ** N // UNIT) * y // Q for x, y in zip(p, BUDGET))
    return u, v


def interval(a, b):
    """Enlarge to geometric endpoint pairs, or a single tail vector."""
    s, t, p0, left = endpoint(a)
    _, v, p1, right = endpoint(b)
    width = (a - b) ** 2 * (Q // (8 * T * T))
    if a == b:
        assert a == 2 * T and s * s + 2 * s * Q > (3 + 3 * D) * Q**2
        return [point(p0, [Q] * len(FREQ), 0)]
    first, second = [], []
    for j in FREQ:
        k = 2 * j
        x, y = left[j], right[j]
        cmin = max(-Q, min(x[0], y[0]) - width * k * k)
        cmax = min(Q, max(x[1], y[1]) + width * k * k)
        bot = Q - ceil(2 * s * Q * (Q - cmin), (Q + s) ** 2)

        def high(m, c):
            return min(Q, isqrt(Q**2 - 2 * m * Q * Q * (Q - c) // (Q + m) ** 2) + 1)

        cap = high(v, cmax)
        scale = ceil(width * ((1 + k * k) * Q + bot), 4 * bot) if bot > 0 else Q
        # Select the common cap or inflated pair together on the interval.
        ca = cb = cap
        if scale < Q:
            ha = ceil(high(t, x[1]) * Q, Q - scale)
            hb = ceil(high(v, y[1]) * Q, Q - scale)
            if ha * hb < cap * cap:
                ca, cb = ha, hb
        first.append(ca)
        second.append(cb)
    return [point(p0, first, width), point(p1, second, width)]


def mask(z):
    """Bit k certifies the common-scale geometric comparison at k/R."""
    value = sum(w * x for w, x in zip(WEIGHTS, z[0]))
    return sum(1 << i for i, x in enumerate(z[1]) if x >= value)


def cover(a, b, ma, mb, depth=0):
    """Both endpoints with the same weight imply the full real segment."""
    if ma & mb:
        return True
    if depth >= 15:
        return False
    h, p = a
    g, q = b
    mid = (
        tuple(isqrt(x * y) + 1 for x, y in zip(h, g)),
        tuple(isqrt(x * y) for x, y in zip(p, q)),
    )
    m = mask(mid)
    return bool(
        m and cover(a, mid, ma, m, depth + 1) and cover(mid, b, m, mb, depth + 1)
    )


def contrast():
    grid = [(0, 2 * T), (2 * T, 2 * T)]
    table = {}
    for _ in range(30):
        points = []
        for p in grid:
            if p not in table:
                table[p] = [(z, mask(z)) for z in interval(*p)]
            points.extend((p, z, m) for z, m in table[p])
        cut = {p for p, z, m in points if not m}
        for i, (p, x, a) in enumerate(points):
            if p in cut:
                continue
            for j in range(i):
                q, y, b = points[j]
                if q in cut:
                    continue
                if not cover(x, y, a, b):
                    if p[1] - p[0] >= q[1] - q[0]:
                        cut.add(p)
                        break
                    cut.add(q)
        if not cut:
            return len(grid), len(points), len(points) * (len(points) - 1) // 2
        new = []
        for a, b in grid:
            if (a, b) in cut:
                assert b - a >= 2, (a / T, b / T)
                m = (a + b) // 2
                new.extend(((a, m), (m, b)))
            else:
                new.append((a, b))
        grid = new
        assert len(grid) < 600
    raise AssertionError("unresolved grid")


if __name__ == "__main__":
    assert 0 < C < H and 0 < LAM < H and min(F, G) > 0
    assert N == 34 and D == 8 and Q % (8 * T * T) == 0
    assert C - 4 * (F + G) == 26626000 > 781000 * N
    assert 5**6 * 10**12 < 64 * 3**5 * (10**12 + 6 * 781 * 10**6 + 18 * 781**2)
    print("Bank deficit lower, billionths", C - 4 * (F + G))
    print("Bernstein", bernstein(), "scalar", scalar())
    print("Grid", contrast())
