"""Verify the mean refund bound 0.282561 f at seven flags, with f = 0.0375."""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, factorial, isqrt, lcm

if not __debug__:
    raise RuntimeError("enable assertions")

P = F(3, 80)
D = F(5, 2) ** 7
M = 10**9
peak = int(P * M)
knots = [
    6321,
    6283,
    6245,
    6204,
    6163,
    6120,
    6075,
    6028,
    5979,
    5928,
    5874,
    5818,
    5758,
    5694,
    5626,
    5552,
    5471,
    5369,
    5198,
    5024,
    4849,
    4671,
    4492,
    4311,
    4128,
    3943,
    3757,
    3568,
    3378,
    3185,
    2991,
]


def exp_upper(x):
    # Taylor remainder. For x <= 13/10, e^x < 4.
    assert x <= F(13, 10)
    t = F(4)
    for j in range(18, 0, -1):
        t = 1 + x * t / j
    return t


def log_upper(x):
    z = (x - 1) / (x + 1)
    assert abs(z) < 1
    return 2 * (
        sum(z**n / n for n in range(1, 24, 2)) + abs(z) ** 25 / (25 * (1 - z * z))
    )


def ceil(x):
    return -((-x) // 1)


def subdivide(ctrl, depth):
    """Check Bernstein coefficients, bisecting at the midpoint if needed."""
    if min(ctrl) >= 0:
        return
    assert depth
    n = len(ctrl) - 1
    left, right = [], []
    for i in reversed(range(n + 1)):
        left.append(ctrl[0] << i)
        right.append(ctrl[-1] << i)
        ctrl = [a + b for a, b in zip(ctrl, ctrl[1:])]
    subdivide(left, depth - 1)
    subdivide(right[::-1], depth - 1)


@cache
def rows(n):
    den = lcm(*(comb(n, j) for j in range(n + 1)))
    return [
        [comb(i, j) * den // comb(n, j) for j in range(i + 1)] for i in range(n + 1)
    ]


def positive(poly, p):
    n = len(poly) - 1
    norm = [a * 10 ** (6 * j) * p ** (n - j) for j, a in enumerate(poly)]
    ctrl = [sum(x * y for x, y in zip(r, norm)) for r in rows(n)]
    subdivide(ctrl, 4)


@cache
def majorant(k):
    # D0 times E((k/1000)(1-u^2)), indexed by powers of u^2.
    powers = [0] * 19
    for d in range(19):
        scale = (
            (4 if d == 18 else 1)
            * factorial(18)
            // factorial(d)
            * k**d
            * 1000 ** (18 - d)
        )
        for j in range(d + 1):
            powers[j] += (-1) ** j * comb(d, j) * scale
    return powers


def band(k):
    """Enclose the shape penalty and peak on the closed band [k,k+1]/1000."""
    a = F(k, 1000)
    if k < 1000:
        g = (a - exp_upper(a - 2) / a) * M // 1 - 1
    else:
        i, r = divmod(k - 999, 10)
        g = ((10 - r) * knots[i] + r * knots[min(i + 1, 30)] - 120) * 10000
    p = isqrt(k * 10**12 // 4000)
    assert p > 0 and 4 * p * p <= a * 10**12 and g > 0
    for endpoint in [k, k + 1]:
        val = F(endpoint, 1000)
        assert val * (val - F(g, M)) >= exp_upper(val - 2)
        D0 = factorial(18) * 1000**18
        b = endpoint * 10**6
        fixed, moving = [0] * 41, [0] * 39
        fixed[0] = moving[0] = D0 * (b - g) * 10**6
        moving[1] = 2 * g * D0 * 10**6
        moving[2] = D0 * (M - b - g) * 10**6
        fixed[2] = moving[2] + 2 * g * p * D0
        for j, v in enumerate(majorant(endpoint)):
            fixed[4 + 2 * j] -= p * p * 1000 * v
            moving[2 + 2 * j] -= 10**15 * v
        for _ in [0, 1]:
            assert sum(moving) == 0
            for j in range(1, len(moving)):
                moving[j] += moving[j - 1]
            assert moving.pop() == 0
        positive(fixed, p)
        positive(moving, p)
    top = F(k + 1 if k < 1000 else k, 1000)
    bound = min(peak, ceil((P + 1 - top + log_upper(top)) * M))
    return g, bound, k, k + 1


def projections():
    # Bound the Taylor remainder used by exp_upper and majorant.
    x = F(13, 10)
    assert (
        sum(x**k / factorial(k) for k in range(18))
        + x**18 / factorial(18) / (1 - x / 19)
        < 4
    )
    assert all(P + 1 - x + log_upper(x) < 0 for x in [F(3, 4), F(13, 10)])
    bands = [band(i) for i in range(750, 1300)]
    counts = []
    for num, den, price in [(3, 5, 100), (12, 25, 109), (1, 1, 100)]:
        count = 0
        for (g, u, _, i), (h, v, j, _) in product(bands, repeat=2):
            excess = u + v - peak * price // 100
            if excess <= 0:
                continue
            count += 1
            assert min(g, h) * num >= excess * den
            assert (num * g - den * excess) * (
                num * h - den * excess
            ) * 3 * j >= num * num * g * h * 2 * i
        counts.append(count)
    assert len(bands) == 550 and counts == [237465, 216067, 237465]
    print("projection bands", len(bands), "edge tests", *counts)
    # At seven only a two-peak cap on active or inactive triples is needed
    # on two balanced changes when the opposite volume is 648/D.
    grouped = []
    for i in range(0, len(bands), 10):
        r = bands[i : i + 10]
        grouped.append((min(a[0] for a in r), max(a[1] for a in r), r[0][2], r[-1][3]))
    arg = F(648, 1) / D * F(2, 3) ** 2
    tests = 0
    for (g, u, _, i), (h, v, j, _), (b, w, k, _) in product(grouped, repeat=3):
        e = u + v + w - 2 * peak
        if e <= 0:
            continue
        tests += 1
        assert min(g * h - e * (g + h), b - e) >= 0
        assert (g * h - e * (g + h)) * (
            b - e
        ) * j * k * arg.denominator >= arg.numerator * i * 1000 * g * h * b
    assert len(grouped) == 55 and tests == 93470
    print("triple tests", tests, "of", len(grouped) ** 3, "at", arg)


def logs(z):
    if z >= 1:
        return F(1)
    if z <= 1 - P:
        return F(0)
    return max(F(0), 1 - sum((1 - z) ** n / n for n in range(1, 16)) / P)


@cache
def volume(v, omit=F(0)):
    if v >= 1 - omit:
        return F(1)
    return logs(omit + v * exp_upper(1 - v / (1 - omit)))


@cache
def slope(i):
    if i >= 20:
        return 0
    x = F(i, 20)
    a = F(0)
    for n in range(1, 41):
        trial = a + F(1, 2**n)
        if trial**2 * exp_upper(1 - trial) <= x:
            a = trial
    return ceil((1 - a) * exp_upper(1 - a) * 10**12)


@cache
def cap(size, weak):
    v = F(size) / D
    if v <= F(3, 4):
        return F(0)
    best = F(1)
    for i in range(21):
        for j in range(21 - i):
            y = F(5 * i + weak * j, 100)
            b = sum(
                comb(weak, d) * 2 ** (weak - d) * slope(i + j * d)
                for d in range(weak + 1)
            )
            best = min(best, y + v * F(b, 3**weak * 10**12))
    return F(ceil(M * min(volume(v), logs(best))), M)


def singletons(j):
    """Pair on one axis or bound the volume after omitting rare names."""
    k = 7 - j
    pair = omit = 0
    if j <= 3:
        for a, b in product(range(j + 1), range(k + 1)):
            v = 4**a * 3**b * 2 ** (k - b) / D
            if b:
                pair += (
                    comb(j, a)
                    * comb(k - 1, b - 1)
                    * min(F(109, 100), volume(v) + volume(v * F(2, 3)))
                )
            omit += (
                comb(j, a)
                * comb(k, b)
                * min(volume(v * F(2, 3) ** t, F(4 * t, 25)) for t in range(b + 1))
            )
    else:
        for a, b in product(range(j), range(k + 1)):
            v = 4**a * 3**b * 2 ** (k - b) / D
            count = comb(j - 1, a) * comb(k, b)
            pair += count * min(1, volume(v) + volume(4 * v))
            omit += count * (volume(v) + volume(v, F(1, 3)))
    return max(pair, omit)


def balanced(strong):
    # Symmetrize by the strong and weak axes, then explicitly certify
    # a nonnegative rational combination of valid inequalities.
    from collections import Counter

    pop = int.bit_count

    def category(m):
        return pop(m), pop(m >> strong)

    masks = [i for i in range(128) if pop(i) >= 4]
    counts = Counter(category(i) for i in masks)
    constraints = {}
    for total, weak in counts:
        constraints[((total, weak),)] = cap(3**total * 2 ** (7 - total), weak)
    for i in masks:
        for j in masks:
            if i & j != j:
                continue
            if pop(i ^ j) == 1 and (i ^ j) < 1 << strong:
                constraints[(category(i), category(j))] = F(1)
            elif pop(i) == 6 and pop(j) == 4:
                for k in masks:
                    if pop(k) == 4 and (i ^ j) & k == (i ^ j):
                        constraints[tuple(sorted(map(category, [i, j, k])))] = F(2)
    rows = []
    width = len(counts) + len(constraints)
    for index, (terms, rhs) in enumerate(constraints.items()):
        vec = [F(terms.count(x)) for x in counts] + [F(0)] * len(constraints) + [rhs]
        vec[len(counts) + index] = F(1)
        rows.append(vec)
    obj = [F(-x) for x in counts.values()] + [F(0)] * (1 + len(constraints))
    for _ in range(500):
        col = next((c for c in range(width) if obj[c] < 0), None)
        if col is None:
            break
        base = min((r for r in rows if r[col] > 0), key=lambda r: r[-1] / r[col])
        base[:] = [x / base[col] for x in base]
        for row in [*rows, obj]:
            if row is not base and row[col]:
                row[:] = [x - row[col] * y for x, y in zip(row, base)]
    else:
        raise ArithmeticError("unresolved combination")
    dual = obj[len(counts) : width]
    assert min(dual) >= 0
    for cat, count in counts.items():
        assert sum(t * key.count(cat) for key, t in zip(constraints, dual)) >= count
    return sum(t * value for value, t in zip(constraints.values(), dual))


def refund():
    projections()
    single = [ceil(singletons(j) * 10**6 / 128) for j in range(1, 8)]
    balanced_caps = [ceil(balanced(h) * 10**6 / 128) for h in range(8)]
    print("one to seven singleton axes", *single)
    print("zero to seven strong balanced axes", *balanced_caps)
    assert single == [282561, 261287, 237540, 240893, 201068, 219644, 171875]
    assert balanced_caps == [
        221923,
        230447,
        246284,
        264347,
        276523,
        281250,
        281250,
        281250,
    ]
    assert max(*single, *balanced_caps) <= 282561


if __name__ == "__main__":
    refund()
