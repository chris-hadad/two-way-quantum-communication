"""Verified signed cosine envelope. Run python3 -BS signed_tail.py, assertions enabled."""

from fractions import Fraction as F
from functools import cache
from math import isqrt
from long_flags import Q, bridge, engine, lower

if not __debug__:
    raise RuntimeError("Enable assertions")

T = 1 << 20
H = 10**9
RATE = F(781, 10**6)
RHO = F(99494, 100000)
# fmt: off
CASES = (
    (35, 35, 106866000, 952492368, 11822000, 8014000,
     (11796927, 0, 20425362, 4251570, 13355982, 9331361, 6521916, 11554399,
      2953871, 10063221, 2249105, 6702791, 2337409, 3729868, 1787054, 1973519,
      746785, 925088, 0, 0, -162944, -724905, -120987, -911244, -170618, -618942,
      -308373, -226709, -237178, -34067, -137182)),
    (36, 37, 106127000, 953413230, 11855000, 7465000,
     (6830503, 9029740, 12769392, 9012941, 11223358, 8680940, 8880903, 8083918,
      6471751, 7063378, 4329946, 5654353, 2636196, 4021998, 1418771, 2391571,
      616787, 993072, 110418, 0, -209190, -516161, -412102, -612038, -496736,
      -412447, -495990, -243779, -288947, 0, -236577)),
    (38, 41, 112703000, 951165514, 12700000, 7750000,
     (6387741, 11903233, 12029780, 11475638, 10893809, 10137742, 9334269, 8448437,
      7523651, 6582568, 5636918, 4722154, 3839142, 3021919, 2265898, 1599032,
      1011213, 523698, 121710, -183591, -403285, -548781, -604649, -639328, -552086,
      -548467, -298252, -503137, 0, -217728, -80865)),
    (42,51,128750000,944901437,14250000,8950000,
     (10187660, 10327498, 17804098, 11544411, 14616836, 10837216, 11957711,
      8963535, 9379420, 6646305, 6917024, 4244694, 4761618, 1995528, 3086263,
      51853, 1999515, -1497583, 1490576, -2543438, 1288958, -2737254, 702886,
      -1586904, -579703, 0, -883910)),
    (52,81,157790000,934630056,17600000,9400000,
     (10483279, 19582901, 20011915, 18174064, 17648419, 15532471, 14345127, 12114089,
      10614505, 8452081, 6959819, 5035703, 3798537, 2229279, 1403007, 229644,
      -126011, -939355, -850587, -1396373, -957302, -1346941, -700445, -1017621,
      -340412, -599110, -80691, -223771, 0, 0)),
    (82,299,337000000,866464505,45000000,15500000,
     (32187225, 62180099, 58906663, 52806378, 45723543, 37332795, 28863779, 20497409,
      13016498, 6619958, 1669763, -1840109, -3908957, -4765952, -4632637, -3855009,
      -2694640, -1480801, -355493, 443469, 983903, 1091553, 1068027, 677897,
      457965, -67096, -98059, -508737, -201837, -439679)),
)
# fmt: on


def ceil(a, b):
    return -(-a // b)


def scalar(c, lam, coeff):
    # Configure the series and polynomial primitives on this signed vector.
    engine.Q, engine.H, engine.COEF = Q, H, coeff
    engine.exp_bounds.cache_clear()
    engine.cosines.cache_clear()
    assert 0 < c < H and 0 < lam < H
    engine.check_identity()
    leaves = engine.positive()
    if coeff in [case[-1] for case in CASES[:3]]:
        bad = engine.cosines(3 * Q // 8)
        assert sum(abs(h) * cs[1] for h, cs in zip(coeff, bad)) < -3_000_000 * Q
        assert sum(max(h, 0) * cs[1] for h, cs in zip(coeff, bad)) < -1_000_000 * Q
    exp = engine.exp_bounds
    assert exp(3 * Q // 2)[1] < 5 * Q
    curvature = ceil(
        sum(abs(h) * j * j for j, h in enumerate(coeff)) + 5 * (lam + 7 * H), 4 * H
    )

    def bound(x):
        assert x % 2 == 0
        p = sum(h * cs[int(h < 0)] for h, cs in zip(coeff, engine.cosines(abs(x) // 2)))
        g = (lam + c) * Q + x * H
        val = Q * (p + lam * exp(x // 2)[0]) - g * exp(-x // 2)[int(g >= 0)]
        assert val > 0, (x, val)
        return val

    stack = [(-3 * Q, 3 * Q, bound(-3 * Q), bound(3 * Q))]
    total = 0
    while stack:
        x, y, a, b = stack.pop()
        if 8 * min(a, b) >= H * curvature * (x - y) ** 2:
            total += 1
            continue
        assert y - x >= Q // (1 << 22)
        z = (x + y) // 2
        v = bound(z)
        stack.extend(((x, z, a, v), (z, y, v, b)))
    for x in (-3, 3):
        lo, hi = exp(x * Q)
        assert lam * lo > (lam + c + x * H) * Q
        assert lam * hi < H * Q if x < 0 else lam * lo > H * Q
    print("Scalar", leaves, total, "negative coefficients", sum(h < 0 for h in coeff))


def contrast(n, f, g, coeff):
    """All real lists at length n. Use outward endpoint envelopes."""
    assert 0 < f < H and 0 < g < H and coeff[0] > 0 and Q % (8 * T * T) == 0
    root = isqrt(22 * Q * Q) - Q
    unit = Q ** (n - 1)
    freq = [(j, abs(h)) for j, h in enumerate(coeff) if h]
    mult = [x[1] for x in freq]

    @cache
    def ends(a):
        z = a * Q // T
        lo, hi = engine.exp_bounds(z)
        cs = engine.cosines(z)
        p = lower(lo, 1)
        q = (
            lower(lo, 6)
            if lo > root
            else lower(hi, 6)
            if hi <= root
            else isqrt(10 * root**2 // 225)
        )
        return lo, hi, p, q, cs

    def point(p, q, angular, width):
        er = Q - width
        return (
            (p * er // Q) ** n // unit,
            (q * er // Q) ** n // unit,
            tuple(ceil(v**n, unit) for v in angular),
        )

    def interval(a, b):
        s, t, p0, q0, left = ends(a)
        u, v, p1, q1, right = ends(b)
        width = (a - b) ** 2 * (Q // (8 * T * T))
        if a == b:
            assert a == 2 * T and s > root
            return [point(p0, q0, [Q] * len(freq), 0)]
        first, second = [], []
        for j, _ in freq:
            x, y = left[j], right[j]
            cmin = max(-Q, min(x[0], y[0]) - width * j * j)
            cmax = min(Q, max(x[1], y[1]) + width * j * j)
            bot = Q - ceil(2 * s * Q * (Q - cmin), (Q + s) ** 2)

            def high(t, c):
                return min(
                    Q, isqrt(Q * Q - 2 * t * Q * Q * (Q - c) // (Q + t) ** 2) + 1
                )

            cap = high(v, cmax)
            inflation = ceil(width * ((1 + j * j) * Q + bot), 4 * bot) if bot > 0 else Q
            # The common cap and geometric interpolation are two bounds
            # on the entire interval. Use one choice for BOTH endpoints.
            ca = cb = cap
            if inflation < Q:
                ha = ceil(high(t, x[1]) * Q, Q - inflation)
                hb = ceil(high(v, y[1]) * Q, Q - inflation)
                if ha * hb < cap * cap:
                    ca, cb = ha, hb
            first.append(ca)
            second.append(cb)
        return [point(p0, q0, first, width), point(p1, q1, second, width)]

    def sums(z):
        a, b, h = z
        return f * a, g * b, sum(x * y for x, y in zip(h, mult))

    def cover(x, y, a, b, d=0):
        if a[0] + a[1] < a[2] or b[0] + b[1] < b[2]:
            return False
        if bridge(a, b):
            return True
        if d == 15:
            return False
        z = (
            isqrt(x[0] * y[0]),
            isqrt(x[1] * y[1]),
            tuple(isqrt(u * v) + 1 for u, v in zip(x[2], y[2])),
        )
        c = sums(z)
        return cover(x, z, a, c, d + 1) and cover(z, y, c, b, d + 1)

    grid = [(0, 2 * T), (2 * T, 2 * T)]
    cache_points = {}
    for _ in range(32):
        points = []
        for pair in grid:
            if pair not in cache_points:
                cache_points[pair] = [(z, sums(z)) for z in interval(*pair)]
            points.extend((pair, z, v) for z, v in cache_points[pair])
        cut = set()
        for pair, z, v in points:
            if v[0] + v[1] < v[2]:
                cut.add(pair)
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
            print(
                "Contrast intervals",
                len(grid),
                "endpoints",
                len(points),
                "pairs",
                len(points) * (len(points) - 1) // 2,
            )
            return
        now = []
        for a, b in grid:
            if (a, b) in cut:
                assert b - a >= 2, (a / T, b / T)
                m = (a + b) // 2
                now.extend(((a, m), (m, b)))
            else:
                now.append((a, b))
        grid = now
        assert len(grid) < 512
    raise AssertionError("Not resolved")


def verify(n, end, c, lam, f, g, coeff):
    gaps = [F(c, H) - 4 * F(f + g, H) * RHO ** (k - n) - k * RATE for k in (n, end)]
    assert end >= n > 0 and min(gaps) > 0, (n, gaps)
    scalar(c, lam, coeff)
    contrast(n, f, g, coeff)
    print(
        "Lengths",
        n,
        end,
        "slack billionths",
        int(min(gaps) * H),
    )


if __name__ == "__main__":
    assert 10 * RHO**2 > 5 and (10 * RHO**2 - 5) ** 2 > 24
    assert F(5, 2) ** 6 < 3**5 * (1 + 6 * RATE + 18 * RATE**2)
    assert not bridge((400, 1, 100), (1, 400, 100))
    assert [m for n, end, *_ in CASES for m in range(n, end + 1)] == list(
        range(35, 300)
    )
    for case in CASES:
        verify(*case)
    assert 4 * (RHO / (1 - RATE / 2)) ** 300 < 1
    print("Jensen from 300")
