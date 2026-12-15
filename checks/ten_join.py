"""Rational join of the early, late and projected bounds. Run with asserts."""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Enable assertions")

# Forecast weights use 1e-8. Band slopes use thousandths and knots millionths.
WEIGHTS = {
    2: (
        105867931,
        98778493,
        67032005,
        98949527,
        104042976,
        101457007,
        103951406,
        101474736,
        101729174,
    ),
    5: (
        107777763,
        98397451,
        76337949,
        98609648,
        105391637,
        101927238,
        104535884,
        101919498,
        102154758,
    ),
    8: (
        107082431,
        98115637,
        84366482,
        98335020,
        104786691,
        101472405,
        104045001,
        101625110,
        101686091,
    ),
    13: (
        104829471,
        97982297,
        93239382,
        98204870,
        102961789,
        100473677,
        102817890,
        100678860,
        100657646,
    ),
}
BANDS = [
    (
        2,
        [
            (0, 0, 0),
            (14, 0, 0),
            (30, 0, 0),
            (100, 0, 0),
            (3000, 0, 0),
            (4500, 0, 0),
            (250, 300, 0),
            (600, 600, 0),
            (1000, 1000, 0),
            (1800, 1000, 0),
            (1800, 1500, 0),
            (600, 2500, 0),
        ],
        [(0, 157200, 2147, 12852), (2400, 162550, 2092, 9661)],
    ),
    (
        5,
        [
            (0, 0, 0),
            (200, 0, 0),
            (1000, 0, 0),
            (4500, 0, 0),
            (500, 400, 0),
            (1200, 1000, 0),
            (1800, 1500, 0),
            (600, 2500, 0),
        ],
        [(2400, 155750, 2151, 16044), (3600, 158950, 2125, 14824)],
    ),
    (
        8,
        [
            (0, 0, 0),
            (200, 0, 0),
            (800, 0, 0),
            (1000, 0, 0),
            (1800, 0, 0),
            (4500, 0, 0),
            (400, 300, 0),
            (600, 1000, 0),
            (1200, 1000, 0),
            (1800, 1500, 0),
            (600, 2500, 0),
        ],
        [
            (3600, 151700, 2195, 12089),
            (5000, 155450, 2203, 11715),
            (6200, 158550, 2155, 10281),
        ],
    ),
    (
        13,
        [
            (0, 0, 0),
            (100, 0, 0),
            (250, 0, 0),
            (400, 0, 0),
            (600, 0, 0),
            (1000, 0, 0),
            (250, 300, 0),
            (300, 400, 0),
            (600, 600, 0),
            (1800, 1000, 0),
            (250, 2500, 0),
            (500, 2000, 0),
        ],
        [
            (6200, 149200, 2267, 4199),
            (10000, 158350, 2343, 5394),
            (15000, 169650, 2369, 2817),
            (16000, 171850, 2370, 2255),
            (25000, 191500, 2355, -1826),
            (40000, 209250, 2148, -3569),
        ],
    ),
    (
        None,
        [
            (0, 0, 0),
            (10, 400, 0),
            (15, 850, 0),
            (20, 1500, 0),
            (20, 2000, 0),
            (25, 3000, 0),
            (25, 5000, 0),
            (-5, 0, 500),
            (-5, 0, 1500),
            (-5, 0, 3000),
            (-5, 0, 5000),
        ],
        [
            (40000, 207900, 1987, -705),
            (50000, 232300, 2114, -534),
            (60000, 255750, 2222, -387),
            (75000, 275950, 2364, -208),
            (100000, 284050, 2536, 0),
        ],
    ),
]

D = 10**6
EDGES = tuple(combinations(range(5), 2))
M = Q(127, 100)
EPS = Q(36, 10000)
LATE = Q(712, D)


@cache
def log_bounds(x):
    """Natural log. Reduce by powers of 2 to the interval [1,2]."""
    x = Q(x)
    assert x > 0
    k = 0
    while x > 2:
        k += 1
        x /= 2
    while x < 1:
        k -= 1
        x *= 2
    r = (x - 1) / (x + 1)
    assert 0 <= r <= Q(1, 3)
    a = 2 * sum(r**j / j for j in range(1, 65, 2))
    b = a + 2 * r**65 / (65 * (1 - r * r))
    if k:
        lo, hi = log_bounds(2)
        a += k * (lo if k > 0 else hi)
        b += k * (hi if k > 0 else lo)
    return a, b


LOG2 = log_bounds(2)
C = log_bounds(Q(5, 2))
C3 = tuple(Q(5, 6) * x for x in log_bounds(3))
KAPPA = C[1] - C3[0]


def late_join():
    current = 0
    worst = None
    specific = {}
    count = 0
    for number, (_, _, knots) in enumerate(BANDS, 1):
        assert knots[0][0] == current
        for j, (d, r, e, bias) in enumerate(knots):
            assert (not j or d > current) and 0 < r < D and e > 712
            assert abs(bias) * 117 <= 2 * D
            credit = Q(117 * r * e, 100 * D**2) + Q(D - r, D) * LATE
            lower = (credit - M * KAPPA) / (M + EPS)
            worst = min(worst or (lower, d, number), (lower, d, number))
            specific[d] = lower
            current = d
            count += 1
            print("small", number, d, "excess in 1e-12 nats", lower * 10**12 // 1)
            if current == 16000:
                break
        if current == 16000:
            break
    assert current == 16000 and count == 11
    assert worst[1:] == (2400, 2)
    assert worst[0] > Q("0.00000145522")
    assert specific[10000] > Q("0.00003306946")
    assert specific[0] > Q("0.0000029322")
    return worst[0], specific


def fresh_join():
    # Same order and units as the entries checked by ten_dense.cpp.
    target = (780510, 820000, 875000, 800000, 900000, 970000, 1080000)
    a, b, c = target[:3]
    assert a < b < c and min(target[2:]) > c - 80000
    u = Q(1600 - 1573, 3000 - 1573)
    left = (a * (1 - u) ** 2 + 2 * b * u * (1 - u) + c * u**2) / 10**9
    assert left < Q(min(target[2:]), 10**9)
    assert left - KAPPA > Q("0.0000015186")
    print("large", "excess in 1e-12 nats", (left - KAPPA) * 10**12 // 1)
    return left - KAPPA, Q(target[-1], 10**9) - KAPPA


def rates(gap, flag, direct, split):
    bits = (C3[1] - gap) / LOG2[0]
    slopes = (2 * bits / 5, log_bounds(3)[1] / (8 * LOG2[0]) + bits / 4)
    upper = [Q(i) for i in (flag, direct, split)]
    assert bits < upper[0] and all(a < b for a, b in zip(slopes, upper[1:]))
    assert max(upper[1:]) < log_bounds(3)[0] / (3 * LOG2[1])
    print("upper bounds", flag, direct, split)


def prior(d):
    d = Q(d)
    p = (d,) + ((Q(2, 5) - d) / 3,) * 6 + ((Q(1, 5) + d) / 3,) * 3
    assert min(p) >= 0 and sum(p) == 1
    for x in range(5):
        assert sum(w for e, w in zip(EDGES, p) if x in e) == Q(2, 5)
    return p


def h(row, end):
    w = sum(row)
    return sum(i * log_bounds(w / i)[end] for i in row if i)


def omission_template(p, end):
    # Constant first report. Uniform over the eight separating cuts.
    records = {}
    for (i, j), w in zip(EDGES, p):
        for e, x in ((i, j), (j, i)):
            choices = [r for r in range(1, 16) if ((r >> i) ^ (r >> j)) & 1]
            assert len(choices) == 8
            for r in choices:
                a = records.setdefault((e, r), [Q(0)] * 5)
                a[x] += w / 16
    assert sum(map(sum, records.values())) == 1
    return sum(h(row, end) for row in records.values())


def labels(specific, dense):
    p, u, v = prior("0.01"), prior(0), prior("0.1")
    assert all(10 * x == 9 * y + z for x, y, z in zip(p, u, v))
    for price, a, b in (
        (h, "0.02743083557", "0.02743083558"),
        (omission_template, "0.02246800135", "0.02246800136"),
    ):
        lo, hi = [
            price(p, k) - (9 * price(u, 1 - k) + price(v, 1 - k)) / 10 for k in (0, 1)
        ]
        assert Q(a) < lo <= hi < Q(b)
        print(price.__name__, "between", a, b)
    binary = h((Q(1, 10), Q(9, 10)), 1)
    lower = (9 * specific[0] + dense) / 10
    assert binary < Q("0.325083") and 10000 * lower > binary
    print("bank mixture threshold", binary // lower + 1)


def parity(specific):
    p = prior("0.01")
    # Use exactly 25 HL-HL, 8 HL-LL, 2 HH-HL and 3 HH-LL words.
    mixed, low = range(1, 7), range(7, 10)
    mark = set(
        list(product(mixed, repeat=2))[:25]
        + list(product(mixed, low))[:8]
        + [(0, 1), (0, 2)]
        + [(0, j) for j in low]
    )
    assert len(mark) == 38
    assert sum(p[i] * p[j] for i, j in mark) == Q(1, 2)
    locals_ = []
    for reverse in (False, True):
        a = []
        for j in range(10):
            u = sum(p[i] for i in range(10) if ((j, i) if reverse else (i, j)) in mark)
            a.append(p[j] * h((u, 1 - u), 0))
        locals_.append(sum(a))
    assert min(locals_) > Q("0.01")
    print("conditional costs lower in millionths", *(x * D // 1 for x in locals_))
    n = 10**12
    s = Q(833, 10**9)
    assert n * s * s > LOG2[1]
    cost = M * LOG2[1] / n + 35 * s
    assert specific[10000] - cost / (M + EPS) > Q("0.000010")
    print("parity", n, "gap > 0.000010 nats")


def perturbation_checks():
    assert Q(16, 1) / (sum(Q(1, i) for i in (1, 1, 2, 6, 24, 120)) ** 2) < Q(9, 4)
    ratio = Q(10036, 10000) * log_bounds(4 * 10**10)[1]
    price = Q(1, 10) * log_bounds(10**10)[1] + Q("0.024")
    fee = Q("0.17") * log_bounds(480000000)[1]
    assert ratio + price + fee < 31
    assert -Q("0.27") * LOG2[1] > -1
    assert Q("1.17") * (Q("0.708") * 32 + 6) < 35
    assert 2 * Q("0.708") ** 2 > 1


if __name__ == "__main__":
    assert Q("0.000780491317") < C[0] - C3[1] <= KAPPA < Q("0.000780491318")
    low, values = late_join()
    high, full = fresh_join()
    assert low < high and values[10000] / LOG2[1] > Q("0.000047709")
    rates(low, "1.320800", "0.528320", "0.52832031")
    rates(values[10000], "1.32075438", "0.52830176", "0.52830891")
    rates(full, "1.320370", "0.528148", "0.52821281")
    assert (1 - Q("0.00186")) * (KAPPA + low) > KAPPA
    assert (1 - Q("0.04064")) * (KAPPA + values[10000]) > KAPPA
    labels(values, full)
    parity(values)
    perturbation_checks()
