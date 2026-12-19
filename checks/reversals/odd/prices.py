"""Rational orientation costs for the two odd lengths. Standard library only."""

from fractions import Fraction as Q
from functools import cache, lru_cache
from itertools import product
from math import factorial, isqrt

if not __debug__ or __name__ == "__main__":
    raise SystemExit("Use verify.py with assertions enabled.")

M = 1 << 96
G = 10**9
FLOOR = Q(".79")
SECOND = Q(".72")
UP = Q("2.475")
DOWN = Q("2.60")
FAST = Q("2.92")
RIGHT = Q("1.90")


@lru_cache(20000)
def exponential(x):
    # Enclose exp(x/512) by Horner then square nine times.
    assert -256 <= x <= 4
    n, d = x.numerator, 512 * x.denominator
    a = b = M
    for k in range(30, 0, -1):
        if n >= 0:
            a, b = M + a * n // (d * k), M - (-b * n // (d * k))
        else:
            a, b = M + b * n // (d * k), M - (-a * n // (d * k))
    a -= 1
    b += 1
    assert a > 0
    for _ in range(9):
        a, b = a * a // M, -(-b * b // M)
    return Q(a, M), Q(b, M)


def phi(v):
    assert v >= 0
    if v >= 80:
        v = Q(80)
    return v * exponential(1 - v)[1]


@cache
def knee(up, rate, floor):
    # On the decreasing side every root used here is below 2.
    a, b = (Q(0), Q(1)) if up else (Q(1), Q(2))
    assert 1 < rate <= 4 and (rate - 1) * phi(Q(2)) < rate * floor
    for _ in range(36):
        s = (a + b) / 2
        low_end, h = [s * t for t in exponential(1 - s)]
        if up:
            lower, upper = (rate * floor - (rate - 1 + s) * v for v in (h, low_end))
        else:
            lower, upper = ((rate + 1 - s) * v - rate * floor for v in (low_end, h))
        if lower > 0:
            a = s
        else:
            assert upper < 0
            b = s
    return a, b


@lru_cache(16000)
def power(x, rate):
    assert 0 <= x <= 2
    if x in (0, 1):
        return x
    scale = 10**12
    k = rate.denominator
    # Round x up before raising it, then enclose the positive kth root.
    top = -(-x * scale // 1)
    v = (scale**k * top**rate.numerator - 1) // scale**rate.numerator
    a, b = 0, scale if x <= 1 else 16 * scale
    assert b**k > v
    while b - a > 1:
        m = (a + b) // 2
        if m**k > v:
            b = m
        else:
            a = m
    return Q(b, scale)


@cache
def window(y, down, start, stop):
    # start <= total upward shift <= stop, or stop=None.
    assert y > 0 and start >= 0 and (stop is None or start <= stop)
    low_end, h = (y * z for z in exponential(start))
    factor = exponential(-UP * start)[1]
    if low_end <= 1 <= h:
        excess = 1 - FLOOR
    elif h < 1:
        lo, hi = knee(True, UP, FLOOR)
        if stop is not None:
            end = h * exponential(stop - start)[1]
            lo, hi = min(lo, end), min(hi, end)
        lo, hi = max(h, lo), max(h, hi)
        excess = power(h / lo, UP) * max(0, phi(hi) - FLOOR)
    else:
        lo, hi = knee(False, down, FLOOR)
        lo, hi = min(lo, low_end), min(hi, low_end)
        excess = power(hi / low_end, down) * max(0, phi(lo) - FLOOR)
    return FLOOR + factor * excess


@cache
def other(y, strong):
    if strong:
        return min(1, SECOND + Q(".732") / y**3)
    # The global maximum of x^r (phi(x)-.72) also covers y below the peak.
    a, b = knee(False, RIGHT, SECOND)
    return (
        Q(1) if y <= 1 else min(Q(1), SECOND + power(b / y, RIGHT) * (phi(a) - SECOND))
    )


@cache
def laws(box):
    # Enlarge the sorted probability box to coordinate bounds at fixed sum.
    a, b, c, d = (Q(i, 10000) for i in box)
    c = max(a, c)
    d = min(d, (1 - a) / 2)
    b = min(b, d)
    left = [a, c, max(c, (1 - b) / 2, 1 - b - d)]
    right = [b, d, 1 - a - c]
    values = set()
    for row in product(*[(low_end, h, -1) for low_end, h in zip(left, right)]):
        free = row.count(-1)
        rem = 1 - sum(max(Q(0), z) for z in row)
        if not free and rem:
            continue
        p = tuple(rem / free if x == -1 else x for x in row)
        if all(low_end <= x <= h for low_end, h, x in zip(left, right, p)):
            assert sum(p) == 1
            values.add(tuple(sorted(x for x in p if x)))
    assert values
    return values


@cache
def explicit(y, box):
    # Remaining sides are full. For each one of the extremal laws, the
    # second derivative in the dilation variable is bounded below by -16.
    k = 128
    best = Q(0)
    rows = laws(box)
    probs = sorted(set(x for row in rows for x in row))
    for i in range(1, k + 1):
        x = Q(i, k)
        w = power(x, FAST)
        t = y * x / 2
        parts = {p: p * phi(t / p) for p in probs}
        val = max(sum(parts[p] for p in row) for row in rows)
        best = max(best, w * (val - FLOOR))
    return FLOOR + best + Q(2, k * k)


def floor_log(z):
    assert 0 <= z <= Q(".04")
    return sum((-1) ** (k - 1) * z**k / k for k in range(1, 11))


@cache
def volume(v):
    assert 0 < v <= 1
    return sum((1 - v) ** j / j for j in range(2, 61))


@cache
def cubic(n, hi, r, b, c):
    assert 0 <= hi <= Q(".112") and r >= 1 and 3 * hi * r <= 1
    assert 0 < b <= 1 and c > 0
    total = r + c
    z = 1 + b
    assert z <= 3 * total
    v = min(
        [total / 3]
        + [
            (i * (i - 1) * total + j * (j - 1) * z) / ((i + j) * (i + j - 1))
            for i in range(2, n - 1)
            for j in range(2, n - i + 1)
        ]
    )
    a, u = (1 - hi) * b, hi * r * (total - v)
    # x^3 + A x^2 + B x + C on the positive half-line.
    A, B, C = a + c + v - u, a * c + (a + c) * v - u * z, a * c * v
    assert A > 0 and C > 0
    if B < 0:
        lhs = 2 * A**3 - 9 * A * B + 27 * C
        assert lhs >= 0 and lhs**2 >= 4 * (A * A - 3 * B) ** 3


@cache
def slopes(n, H, hi, beta, C, kb, kc):
    j = H + hi
    low = Q(isqrt((1 - j) * G * G // 1), G)
    delta = Q(-(-(10**7 * j / (1 + low) ** 2) // 1), 10**7)
    T = beta - C * delta
    gamma = (1 + delta) * C
    assert T > 0 and (1 + low) ** 2 * delta >= j
    cubic(n, hi, 1 + gamma / T, kb, kc)
    return gamma + T * kc, T * kb, -T


def constants(n):
    assert n in (9, 11) and 2 * M < (1 << 31) * factorial(31)
    if n == 9:
        H, P, L = Q(".035"), Q(".0535"), Q(".0315")
        B0, threshold, big, left, right, m0 = 2592, 2916, 5832, 1536, 8748, 3888
        fees = (0, 35620, 35620)
        allowances = (3269000000, 0, 58641000)
    else:
        H, P, L = Q(".036"), Q(".039"), Q(".0245")
        B0, threshold, big, left, right, m0 = 17496, 18000, 34992, 9216, 55296, 23328
        fees = (0, 36660, 20000, 20000)
        allowances = (13400000000, 0, 6983769000, 6252496000)
    D = Q(5, 2) ** n
    assert volume(B0 / D) > H and B0 < D < big
    nu = Q(".057")
    assert nu * (1 - nu) > P and Q(".239") ** 2 > nu and Q(".190") ** 2 > H
    assert 1 - (2 * Q(".239") + Q(".190")) ** 2 > Q(".55")
    for a in [Q(".55"), Q(".888")]:
        assert a * (1 - nu - a) > (Q(".190") + nu / 2) ** 2
    # One charge for the large endpoint error, one member of each
    # complementary pair and either independent or complementary signs.
    f = fraction(Q(".064"), L)
    k = Q(".060")
    cubic(n, Q(".112"), Q(1), k, k)
    for e in [Q(".064"), Q(".112")]:

        def term(p):
            return max(0, H + e * k - e * (1 + k) * p)

        assert (
            2 ** (n - 3) * sum(term(p) for p in (0, f, 1 - f, 1)) * G <= allowances[0]
        )
        assert 2 ** (n - 2) * (term(f) + term(1 - f)) * G <= allowances[0]
    return H, D, L, threshold, big, left, right, m0, fees, allowances


def fraction(lo, L):
    return min(Q(1), max(Q(1, 2), (1 + 5 * L / (lo * (1 - lo))) / 6)) if lo else Q(1)


def read_rates(rows):
    assert len(rows) == len({tuple(r) for r in rows}) and 0 < len(rows) <= 1200
    data = []
    for row in rows:
        assert all(type(k) is int for k in row)
        d, C, B, a, s, q = (Q(k, 10**6) for k in row)
        assert C - a >= d > 0 and q > 0 and C > 0 and B > 0
        assert B + C > 1 and 1 - B + a > 0 and a + C >= 0
        assert Q(".50") <= s <= Q("1.65")
        data.append((d, C, B, s, q))
    return data


class Costs:
    def __init__(self, obj):
        self.n = obj["n"]
        (
            self.H,
            self.D,
            self.L,
            self.low,
            self.big,
            self.left,
            self.right,
            self.core,
            self.fees,
            self.allow,
        ) = constants(self.n)
        self.rates = read_rates(obj["rates"])
        assert self.left * Q("1.65") < self.D < Q(self.right, 2)
        assert obj["limit"] == self.allow[0]
        self.used = set()
        self.rows = self.terms = self.vertices = 0
        self.margin = Q(1)

    def point(self, key, ctx, hi, tag, z, item):
        B, m, a, h = key
        down, strong, step, box = ctx
        i, kind, b0, c0, weight = item
        assert all(type(v) is int for v in item) and 0 < weight <= G
        assert kind in (0, 1, 2) and -3 <= i < len(self.rates)
        base = self.H
        if kind:
            assert z > 0
            base -= floor_log(z)
            if kind == 1:
                assert B == self.core and (tag in (1, 3) or m == self.core)
            else:
                assert tag == 2 and m == self.core and B > self.core
        if i >= 0:
            self.used.add(i)
            d, C, beta, s, q = self.rates[i]
            assert kind != 1
            if kind == 2:
                value = (Q(".704") - 2 * z) * q
                assert value > z
                C += z * value / (value - z)
                base += q - d
            else:
                req = max(0, h) * step
                end = a * step if h == 0 else None
                y = s * m / self.D
                w = min(window(y, down, req, end), other(y, strong))
                if box and a == 1:
                    w = min(w, explicit(y, box))
                base += q * w - d
        else:
            assert kind != 2
            if i == -3:
                assert kind == 1
                return base, (Q(0),) * 3
            C = Q(0)
            beta = Q(1)
            if i == -2:
                v = min(Q(1), (1 + z * bool(kind)) * B / self.D)
                beta = v
                base -= volume(v)
        return base, slopes(self.n, self.H, hi, beta, C, Q(b0, G), Q(c0, G))

    def table(
        self,
        rows,
        lo,
        hi,
        tag=0,
        part=0,
        layout=(),
        step=0,
        box=(),
        basic=False,
        paired=False,
    ):
        assert 0 <= part <= 1000 and 0 <= tag < len(self.fees)
        assert (tag != 0 or not part) and 0 <= lo < hi <= 64000
        lo, hi, step = Q(lo, 10**6), Q(hi, 10**6), Q(step, 10**6)
        z = Q(self.fees[tag] * part, G)
        down = FAST if layout and "1414" not in layout else DOWN
        strong = bool(layout) and "1413" not in layout and "1414" not in layout
        ctx = down, strong, step, tuple(box)
        f = fraction(lo, self.L)
        keys = set()
        d = layout.count("2323")
        edges = {}
        if paired:
            assert self.n == 9 and not tag and d > 0
            for row in rows:
                counts, edge = row[4:6]
                assert type(edge) is int and 0 <= edge <= G
                assert counts and 0 <= counts[-1] <= d
                assert not edge or counts[-1] < d
                edges[tuple(counts)] = edge
            assert len(edges) == len(rows)
        for row in rows:
            B, m, a, h = row[:4]
            values, items = row[-2:]
            key = (B, m, a, h)
            assert paired or key not in keys
            assert len(row) == (8 if paired else 6)
            assert all(type(v) is int for v in key)
            keys.add(key)
            assert self.low <= B <= self.big and self.left <= m <= self.right
            assert (a, h) == (-1, -1) or 0 <= h <= a <= self.n
            if m in (self.left, self.right):
                assert (a, h) == (-1, -1)
            assert len(values) == (3 if basic else 9)
            assert all(type(v) is int and 0 <= v <= G for v in values)
            assert items and sum(item[-1] for item in items) == G
            r = [self.point(key, ctx, hi, tag, z, item) for item in items]
            base = sum(t[0] * it[-1] for t, it in zip(r, items))
            costs = [sum(t[1][j] * it[-1] for t, it in zip(r, items)) for j in range(3)]
            incident = 0
            if paired:
                counts, edge = row[4:6]
                k = counts[-1]
                if edge:
                    assert (*counts[:-1], k + 1) in edges
                incident = (d - k) * edge + k * edges.get((*counts[:-1], k - 1), 0)
                assert 0 <= incident <= G
            for j, price in enumerate(values):
                coeff = (
                    costs[j] if basic else f * costs[j // 3] + (1 - f) * costs[j % 3]
                )
                raw = base + max(lo * coeff, hi * coeff)
                if incident:
                    raw = (1 - Q(incident, G)) * max(0, raw) + self.H * incident / 2
                diff = price - raw
                assert diff >= 0, (lo, hi, key, j, float(diff / G), items, values)
                self.margin = min(self.margin, diff / G)
            self.rows += 1
            self.terms += len(items)
            self.vertices += len(values)

    def report(self):
        assert self.used == set(range(len(self.rates)))
        print(
            "Prices",
            self.rows,
            self.terms,
            self.vertices,
            "minimum excess in trillionths",
            self.margin * 10**12 // 1,
        )
