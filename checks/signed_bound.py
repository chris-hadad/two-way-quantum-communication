"""Prove a uniform upper price for a binary signed report."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction as F
from math import exp, log, prod
from functools import cache

if not __debug__:
    raise SystemExit("Enable assertions.")
MARK = (1, -1, 0, 0, 0)
# small side has zero, one or both marked sites. -1 flips one mark.
CUT = {0: (3, 4), 1: (0, 4), 2: (0, 1), -1: (1, 4), 3: (4,), 4: (0,), -4: (1,)}


def table(shape):
    # Store one cost row per word type, after testing each actual word.
    axes = [
        list(product(CUT[k], [j for j in range(5) if j not in CUT[k]])) for k in shape
    ]
    words = list(product(*axes))
    V = [prod(MARK[i] + MARK[j] for i, j in a) for a in words]
    types = {}

    # states equivalent by permuting like axes, neutral labels, and flipping
    # marks on axes with both marks together (total parity unchanged).
    def key(a):
        both = []
        split = []
        for k, (i, j) in zip(shape, a):
            if abs(k) in (1, 4):
                split.append(
                    (
                        abs(k),
                        (1 if k > 0 else -1) * MARK[i],
                        (1 if k > 0 else -1) * MARK[j],
                    )
                )
            else:
                both.append((k, MARK[i] + MARK[j]))
        return (
            tuple(sorted(split)),
            tuple(sorted((k, u == 0) for k, u in both)),
            prod(u for k, u in both),
        )

    # An axis with no marked endpoint absorbs a change of parity.
    typ = [types.setdefault(key(a), len(types)) for a in words]
    assert len(words) == prod(len(CUT[k]) * (5 - len(CUT[k])) for k in shape)
    M = len(types)
    cnt = list(map(typ.count, range(M)))
    rows = [Counter() for _ in words]
    for mask in product((0, 1), repeat=len(shape)):
        xs = [prod(MARK[p[b]] for p, b in zip(a, mask)) for a in words]
        es = [tuple(p[1 - b] for p, b in zip(a, mask)) for a in words]
        den = {}
        for y, e, u in zip(xs, es, typ):
            den.setdefault(e, Counter())[u, y] += 1
        label = {e: tuple(sorted(d.items())) for e, d in den.items()}
        for row, x, e in zip(rows, xs, es):
            row[x, label[e]] += 1
    states = [None] * M
    for v, t, r in zip(V, typ, rows):
        if states[t] is None:
            states[t] = (v, r)
        else:
            assert states[t] == (v, r)
    assert all(sum(row.values()) == 2 ** len(shape) for _, row in states)
    return 2 ** len(shape), states, cnt


LIMIT = F(1, 2500)
DEG = 4


def zeros():
    return [F(0)] * (DEG + 1)


def add(x, y, w=1):
    assert len(x) == len(y)
    return [a + w * b for a, b in zip(x, y)]


def weighted(x, v):
    return x + [0] if not v else add(x + [0], [0] + x, v)


def logseries(x):
    assert x[0] == 1
    a = zeros()
    for i in range(1, DEG + 1):
        a[i] = x[i] - F(sum(j * a[j] * x[i - j] for j in range(1, i)), i)
    assert sum(abs(u) * LIMIT**i for i, u in enumerate(x) if i) < F(1, 2)
    # Bound the derivative difference by its polynomial residual.
    tail = sum(
        (
            abs(
                sum(
                    j * a[j] * x[i - j]
                    for j in range(1, DEG + 1)
                    if 0 <= i - j < len(x)
                )
                - (i * x[i] if i < len(x) else 0)
            )
            * LIMIT ** (i - DEG - 1)
        )
        for i in range(DEG + 1, DEG + len(x))
    )
    assert isinstance(tail, F)
    return a, 2 * tail / (DEG + 1)


def coefficients(n, tab, y, alpha):
    # Evaluate the proposed rational forecasts on the actual cost rows.
    m, rows, _ = tab
    L = [
        0,
        -F(5 * n, 2 * m) * alpha,
        F(629998, 100000) if n == 3 else F(3, 2),
        -108 if n == 3 else 0,
        0,
    ]

    @cache
    def rowlog(d):
        p = [0] * (DEG + 2)
        for (j, u), multiplicity in d:
            p = add(p, weighted(y[j], u), multiplicity)
        size = p[0]
        k = next(k for k in range(n + 1) if 2 ** (n - k) * 3**k == size)
        series, t = logseries([v / size for v in p])
        series[0] = (2 * k - n) * alpha / 2
        return series, t

    @cache
    def num(i, x):
        return logseries(weighted(y[i], x))

    for i, (v, row) in enumerate(rows):
        c = zeros()
        tail = F()
        for (x, d), mul in row.items():
            pos, t1 = rowlog(d)
            neg, t2 = num(i, x)
            logs = add(pos, neg, -1)
            c = add(c, weighted(logs, x)[: DEG + 1], F(mul, m))
            tail += (abs(x * logs[-1]) + (t1 + t2) * (1 + LIMIT)) * F(mul, m)
        yield add(c, L, -v), tail


def resampling(tab):
    m, rows, _ = tab

    def T(i):
        a = [0] * len(rows)
        for (x, d), mul in rows[i][1].items():
            size = sum(o for (j, u), o in d)
            for (j, u), o in d:
                a[j] += F(o * mul, m * size)
        return a

    return [T(i) for i in range(len(rows))]


def solve(A, rhs, w):
    # Generate predictor coefficients. No optimality of the solution is needed.
    N = len(rhs)
    a = [
        [int(i == j) - x + F(w[j], sum(w)) for j, x in enumerate(A[i])] + [r]
        for i, r in enumerate(rhs)
    ]
    for j in range(N):
        a[j] = [v / a[j][j] for v in a[j]]
        for i in range(N):
            if i != j and a[i][j]:
                a[i] = add(a[i], a[j], -a[i][j])
    return [p[-1] for p in a]


def taylor(n, tab, alpha):
    # Make the row prices nearly equal one order at a time, then certify.
    _, rows, w = tab
    y = [[F(1)] + [F(0)] * DEG for i in rows]
    A = resampling(tab)
    for k in range(1, DEG + 1):
        u = [s[k] for s, t in coefficients(n, tab, y, alpha)]
        bias = sum(v * c for v, c in zip(u, w)) / sum(w)
        coef = solve(A, [v - bias for v in u], w)
        for i, c in enumerate(coef):
            y[i][k] = c if k == 1 else F(round(c * 10**24), 10**24)
    c = list(coefficients(n, tab, y, alpha))
    poly = [max(p[k] for p, t in c) for k in range(DEG + 1)]
    assert (
        all(p[0] == 0 for p, t in c)
        and poly[0] == 0
        and max(abs(p[1]) for p, t in c) == 0
        and all(type(v) is F for v in poly)
    )
    assert all(isinstance(t, F) and t >= 0 for p, t in c)
    a, b, d = poly[2:]
    tail = max(t for p, t in c)

    # Bound the polynomial after the exact constant and linear cancellations.
    bmax = b + max(0, d + tail * LIMIT) * LIMIT
    if a <= 0:
        assert a + max(0, bmax) * LIMIT < 0
        return F(0)
    assert n == 3 and bmax < 0 and a + bmax * F(7, 10**5) < 0
    # Bound x²(A+Bx) on small subintervals including the critical point.
    high = F()
    for j in range(70):
        left, right = F(j, 10**6), F(j + 1, 10**6)
        B = b + max(0, d + tail * right) * right
        assert B < 0
        x = min(right, max(left, -2 * a / (3 * B)))
        high = max(high, x * x * (a + B * x))
    return high


def propose(tab, n, t, price):
    # Floating proposals only. endpoint() checks every word with integers.
    m, rows, _ = tab
    vs = []
    dens = {}
    for v, r in rows:
        xx = []
        for (u, d), ct in r.items():
            if d not in dens:
                dens[d] = len(dens)
            xx.append(
                (
                    dens[d],
                    ct * (1 + t * u) / m,
                    log(1 + t * u if 1 + t * u else 1) + n * log(6) / 2,
                )
            )
        vs.append((price * v, xx))
    terms = [[(j, c * (1 + t * y)) for (j, y), c in d] for d in dens]
    w = [1.0] * len(rows)
    for k in range(160):
        totals = [log(sum(c * w[j] for j, c in vals) or 1) for vals in terms]
        g = [
            sum(a * (totals[i] - d - log(z)) for i, a, d in xx) - b
            for (b, xx), z in zip(vs, w)
        ]
        if max(g) < -0.01 * t * t or max(g) - min(g) < 1e-13:
            break
        w = [z * exp((v - max(g)) / (1 + t)) for z, v in zip(w, g)]
    return [max(1, round(z * 10**21)) for z in w]


def multiplier(n, t):
    a = log(1.5)
    if n == 2:
        return -5 * n * a * t / 2 ** (n + 1) / (1 + 3 * t)
    if t > 0.06:
        return -0.011
    return -5 * n * a * t / 2 ** (n + 1) + 6.29 * t * t / (1 + 17 * t)


def gettabs(n):
    cs = list(combinations_with_replacement(range(5), n))
    cs += [z[:-1] + (-z[-1],) for z in cs if set(z) <= {1, 4}]

    # Confirm coverage, including singleton sides and both possible parities.
    def canonical(sides):
        kind = []
        parity = 1
        for side in sides:
            marks = sum(j < 2 for j in side)
            kind.append(marks + (3 if len(side) == 1 else 0))
            if 1 in side:
                parity *= -1
        kind.sort()
        if set(kind) <= {1, 4}:
            kind[-1] *= parity
        return tuple(kind)

    cuts = [p for k in (1, 2) for p in combinations(range(5), k)]
    assert {canonical(sides) for sides in product(cuts, repeat=n)} == set(cs)
    return {z: table(z) for z in cs}


def mesh(n):
    # These proposals are checked for ordering and coverage in certify().
    j = 400000
    unit = 10**9
    while j < unit:
        u = j / unit
        yield j, unit
        rate = 0.16 if n == 2 else min(0.14, 0.85 * u**0.5)
        step = min(int(rate * j * (1 - u) ** 0.5), int((unit - j) * 0.5))
        assert step > 0
        if unit - j < 3 * 10**6:
            step = unit - j
        j += step
    yield j, unit


UNIT = 10**25


def reduced(n, d):
    # Lower and upper for UNIT times ln(n/d) on [1,2].
    assert d <= n <= 2 * d
    z = UNIT * (n - d) // (n + d)
    q = z
    v = 0
    for i in range(1, 60, 2):
        v += q // i
        q = q * z * z // (UNIT * UNIT)
    return 2 * v, 2 * v + 3000


L2, H2 = reduced(2, 1)
L6 = reduced(3, 2)[0] + 2 * L2


def log_upper(n, d):
    assert 0 < d <= n
    j = n.bit_length() - d.bit_length()
    if n < d << j:
        j -= 1
    return j * H2 + reduced(n, d << j)[1]


def endpoint(n, tab, j, unit, price):
    m, rows, _ = tab
    w = propose(tab, n, j / unit, price / UNIT)

    @cache
    def den(d):
        return sum(c * w[q] * (unit + j * x) for (q, x), c in d)

    @cache
    def bound(i, x, d):
        b = unit + x * j
        if not b:
            return 0
        return b * (2 * log_upper(den(d), b * w[i]) - n * L6)

    return max(
        F(sum(mul * bound(i, x, d) for (x, d), mul in row.items()), 2 * m * unit * UNIT)
        - F(price * v, UNIT)
        for i, (v, row) in enumerate(rows)
    )


def certify(n):
    tabs = gettabs(n)
    small = []
    lo, hi = reduced(3, 2)
    for s, tab in tabs.items():
        if all(abs(i) < 3 for i in s):
            for alpha in (F(lo, UNIT), F(hi, UNIT)):
                small.append(taylor(n, tab, alpha))
    assert len(small) == (14 if n == 2 else 22)
    assert max(small) == 0 if n == 2 else max(small) < F(47813, 10**18) * F(L2, UNIT)
    assert F(lo, UNIT) > F(2, 5) and F(hi, UNIT) < F(41, 100)
    assert F(1, 5) > 8 * LIMIT  # uniform forecast on any unbalanced cut
    print(
        "Weak test, axes, balanced shapes, gain ceiling (bits)",
        n,
        len(small) // 2,
        format(float(max(small) * UNIT / L2), ".10g"),
    )
    last = LIMIT
    prev = None
    for k, (j, q) in enumerate(mesh(n)):
        t = F(j, q)
        price = round(UNIT * multiplier(n, j / q))
        now = max(endpoint(n, tab, j, q, price) for tab in tabs.values())
        if k:
            assert last < t <= 1
            defect = (t - last) ** 2 / (8 * (1 - t)) if t < 1 else t - last
            assert max(prev, now) + defect < 0, (k, t, prev, now, defect)
        else:
            assert t == last
        last = t
        prev = now
    assert last == 1
    print("Full interval, axes, shapes, panels", n, len(tabs), k)


if __name__ == "__main__":
    certify(2)
    certify(3)
