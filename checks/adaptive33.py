"""Exact adaptive price at 33 flags. Run python3 -IBS adaptive33.py."""

from collections import Counter
from functools import cache
from hashlib import sha256
from math import isqrt, comb, lcm
from pathlib import Path
import json

if not __debug__:
    raise SystemExit("Enable assertions.")

C, LAM, F, G = 112624769, 956592234, 12269854, 9442322
N = 33
K = 6
H = 10**9
D = 7
Q = 1 << 80
T = 1 << 20
R = 128
V = 1 << 34
CAP = 1 << 17
SOURCE = "7570abbfb3f8e9682f147093c3cc2b3cad27bcf09fb17422d8aa5cac1144013e"
payload = Path(__file__).with_name("adaptive33.json").read_bytes()
assert sha256(payload).hexdigest() == SOURCE


def reject(x):
    raise ValueError("An integer coefficient is required.")


data = json.loads(payload, parse_float=reject, parse_constant=reject)
assert set(data) == {"A", "B", "profiles", "grid", "endpoints", "midpoints"}
A, B = data["A"], data["B"]
assert len(A) == len(B) == 37 and B[0] == 0
FREQ = [j for j, (a, b) in enumerate(zip(A, B)) if a or b]
WEIGHTS = [isqrt(A[j] ** 2 + B[j] ** 2) + 1 for j in FREQ]
stats = Counter()


# The one-variable enclosures, harmonic recurrence, Bernstein test,
# chord estimate and geometric root primitive also serve at length 34.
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
    """Lower bounds on the two price products at a common reciprocal scale."""
    a = (s * s + Q**2) // (5 * Q)
    b = (s * s + 7 * Q**2) // (17 * Q)

    def band(b, left, right, num, den):
        assert b > 0
        disc = 4 * R * R * a * b
        for i in range(R + 1):
            h = (2 * i - R) * (a - b)
            root = (isqrt((h * h + disc) * Q**4) - h * Q**2) // (2 * R * a * b)
            w = min(right, max(left, root))
            # Scale in [w,w+1]/Q, lower numerator and upper denominator.
            z = 4 * (w + 1) * (Q + t) ** 2
            low1 = 10 * Q * (Q**2 + a * w) ** 2 // z
            low2 = 10 * Q * num**2 * (Q**2 + b * w) ** 2 // (z * den**2)
            yield isqrt(geometric(low1, low2, i))

    high = band(b, 5 * Q // 4, 5 * Q, 1, 1)
    low = band((25 * b - 8 * Q) // 35, Q, 5 * Q // 4, 7, 5)
    return tuple(map(min, high, low))


def point(p, h, width):
    return tuple(h), tuple(x * (Q - width) // Q for x in p)


@cache
def endpoint(z):
    x = z * Q // T
    s, t = exp(x)
    return s, t, prices(s, t), [p for p, q in trig(2 * x)]


def interval(a, b):
    """Enlarge to geometric endpoint pairs, or a single tail vector."""
    s, t, p0, left = endpoint(a)
    _, v, p1, right = endpoint(b)
    width = (a - b) ** 2 * (Q // (8 * T * T))
    if a == b:
        assert a == 2 * T and s * s + 2 * s * Q > 33 * Q**2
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


def rates(f, g):
    return tuple(
        geometric(f * R * Q // k, g * R * Q // (R - k), k)
        if 0 < k < R
        else (f if k == R else g) * Q
        for k in range(R + 1)
    )


@cache
def powers(a, b, n):
    unit = Q ** (n - 1)
    return tuple(
        (tuple(ceil(x**n, unit) for x in h), tuple(x**n // unit for x in p))
        for h, p in interval(a, b)
    )


def bisect_pair(a, b):
    return (
        tuple(isqrt(u * v) + 1 for u, v in zip(a[0], b[0])),
        tuple(isqrt(u * v) for u, v in zip(a[1], b[1])),
    )


def profile_split(t):
    assert type(t) is int and 0 < t < CAP
    return rates(t, CAP - t)


def verify_suffix(row):
    t, *weights = row
    assert len(weights) == len(FREQ) and all(type(w) is int and w >= 0 for w in weights)
    budget = profile_split(t)

    def ends(pair):
        out = []
        for h, p in powers(*pair, N - K):
            left = tuple(ceil(x * y * V, H * Q) for x, y in zip(h, weights))
            right = tuple(x * y * V // (CAP * Q * Q) for x, y in zip(p, budget))
            cost = sum(left)
            mask = sum(1 << i for i, x in enumerate(right) if x >= cost)
            out.append((left, right, mask))
        return out

    def bridge(a, b, depth, *, control=False):
        if a[2] & b[2]:
            return True
        if not depth:
            return False
        # Keep the endpoint and its passing exponents together when
        # reordering. Both recursive comparisons receive the full triple.
        if (a[2] & -a[2]) > (b[2] & -b[2]):
            a, b = b, a
        x, p, u = a
        y, q, v = b
        i, j = u.bit_length() - 1, (v & -v).bit_length() - 1
        if i > j:
            i, j = 0, R
        if not control:
            stats["suffix midpoint tests"] += 1
        z = tuple(isqrt(a * b) + 1 for a, b in zip(x, y))
        cost = sum(z)
        if (
            (u >> i) & 1
            and (v >> j) & 1
            and min(p[i] * q[i], p[j] * q[j]) >= cost * cost
        ):
            return True
        # Restrict to the bracket if possible. Assigning zero to an
        # untried right side is conservative, even after further splits.
        r = [0] * (R + 1)
        mask = 0
        for k in range(i, j + 1):
            r[k] = isqrt(p[k] * q[k])
            if r[k] >= cost:
                mask |= 1 << k
        if not mask:
            r = [isqrt(a * b) for a, b in zip(p, q)]
            mask = sum(1 << k for k, x in enumerate(r) if x >= cost)
            if not mask:
                return False
        else:
            if not mask & u:
                for k in range(i):
                    r[k] = isqrt(p[k] * q[k])
            if not mask & v:
                for k in range(j + 1, R + 1):
                    r[k] = isqrt(p[k] * q[k])
        mid = z, r, mask
        return bridge(a, mid, depth - 1, control=control) and bridge(
            mid, b, depth - 1, control=control
        )

    if row is data["profiles"][5]:
        # This coarse segment has no common payment at fraction 11/16.
        # Both traversal orders must require finer intervals.
        left = ends((786432, 819200))[0]
        right = ends((32768, 65536))[0]
        assert left[2] and right[2]

        def probe(a, b):
            x = a**5 * b**11
            for _ in range(4):
                x = isqrt(x)
            return x

        assert sum(map(probe, left[0], right[0])) > 1 + max(
            map(probe, left[1], right[1])
        )
        assert not bridge(left, right, 16, control=True)
        assert not bridge(right, left, 16, control=True)

    grid = [(x, x + T // 2) for x in range(0, 2 * T, T // 2)] + [(2 * T, 2 * T)]
    table = {}
    accepted = set()
    for _ in range(25):
        cut = set()
        points = []
        for a in grid:
            if a not in table:
                table[a] = ends(a)
            for j, v in enumerate(table[a]):
                if not v[2]:
                    cut.add(a)
                points.append((a + (j,), v))
        points.sort(key=lambda t: t[1][2].bit_count())
        for i, (a, x) in enumerate(points):
            if a[:2] in cut:
                continue
            for b, y in points[:i]:
                if b[:2] in cut or x[2] & y[2] or (a, b) in accepted:
                    continue
                if bridge(x, y, 16):
                    accepted.add((a, b))
                elif a[1] - a[0] >= b[1] - b[0]:
                    cut.add(a[:2])
                    break
                else:
                    cut.add(b[:2])
        if not cut:
            stats["suffix endpoint pairs"] += len(points) * (len(points) - 1) // 2
            stats["suffix intervals"] += len(grid)
            return
        new = []
        for a, b in grid:
            if (a, b) not in cut:
                new.append((a, b))
                continue
            assert b - a >= 2
            m = (a + b) // 2
            new.extend([(a, m), (m, b)])
        grid = new
    raise AssertionError("Unresolved suffix.")


def verify_prefix():
    grid = data["grid"]
    assert grid[-1] == [2 * T, 2 * T]
    here = 0
    points = []
    for a, b in grid[:-1]:
        assert type(a) is int and type(b) is int and a == here and a < b <= 2 * T
        points.extend(powers(a, b, K))
        here = b
    assert here == 2 * T
    points.extend(powers(2 * T, 2 * T, K))
    budget = rates(F, G)
    weights = [p[1:] for p in data["profiles"]]

    def mask(h, proof):
        angles, prices = h
        pay = tuple(x * y // Q for x, y in zip(prices, budget))
        m = max(pay)
        assert m > 0 and proof
        assert all(
            type(i) is int and type(c) is int and 0 <= i < len(weights) and c > 0
            for i, c in proof
        )
        total = sum(c for _, c in proof)
        assert total <= H
        for j, (v, w) in enumerate(zip(angles, WEIGHTS, strict=True)):
            assert H * H * v * w <= m * sum(c * weights[i][j] for i, c in proof)
        stats["mixture terms"] += len(proof)
        ok = sum(1 << i for i, c in enumerate(pay) if c * H >= m * total)
        assert ok
        return ok

    certificates = iter(data["midpoints"])

    def bridge(a, x, b, y, depth):
        if x & y:
            return
        assert depth < 15
        mid = bisect_pair(a, b)
        z = mask(mid, next(certificates))
        stats["prefix midpoints"] += 1
        bridge(a, x, mid, z, depth + 1)
        bridge(mid, z, b, y, depth + 1)

    masks = [mask(z, p) for z, p in zip(points, data["endpoints"], strict=True)]
    for i, a in enumerate(points):
        for j, b in enumerate(points[:i]):
            bridge(a, masks[i], b, masks[j], 0)
    assert next(certificates, None) is None
    stats["prefix endpoint pairs"] = len(points) * (len(points) - 1) // 2


def check():
    assert N == 33 and K == 6 and D == 7 and Q % (8 * T * T) == 0
    assert C - 4 * (F + G) == 25776065 > 781000 * N
    assert 0 < C < H and 0 < LAM < H and min(F, G) > 0
    assert 5**6 * 10**12 < 64 * 3**5 * (10**12 + 6 * 781 * 10**6 + 18 * 781**2)
    # The linear price correction is financed by its other low-side value.
    assert 4 * 34 < 6 * 25 and (17 + 4 + 7) * 25 + 34 <= 34 * 25
    # After sorting, both normalized prices increase in w beyond 5.
    assert 5 * 2 >= 5 and 5 * (8 * 25 - 34) >= 17 * 35
    # For the z>=2 tail include the positive bump at the low end.
    s = exp(2 * Q)[0]
    assert s * s + 2 * s * Q > 33 * Q**2
    print("Score slack in billionths", C - 4 * (F + G) - 781000 * N)
    print("Bernstein", bernstein(), "scalar", scalar())
    for row in data["profiles"]:
        verify_suffix(row)
    verify_prefix()
    print("Verified", len(data["profiles"]), "suffix prices", dict(stats))


if __name__ == "__main__":
    check()
