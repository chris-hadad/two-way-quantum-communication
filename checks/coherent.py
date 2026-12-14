"""Exact coherent leaf, local completions and unordered list. Run python3 -BS checks/coherent.py."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, lcm

if not __debug__:
    raise SystemExit(
        "Verification requires assertions. Use Python without -O or PYTHONOPTIMIZE."
    )

sites = tuple(product(range(4), repeat=3))
columns = tuple(product(range(4), repeat=2))
root = F(21969, 8000)
a, b, c, d, L = map(F, [".061", "1.68925", ".021", ".0082", ".005"])
assert a * F(125, 8) + b + c * F(5, 2) + d * F(25, 4) == root


def log_bounds(x):
    # 2 atanh((x-1)/(x+1)), with a geometric tail.
    y = (F(x) - 1) / (x + 1)
    assert abs(y) < 1
    h = sum(2 * y**k / k for k in range(1, 201, 2))
    err = 2 * abs(y) ** 201 / (201 * (1 - y * y))
    return h - err, h + err


def columns_of(x, axis):
    return x[:axis] + x[axis + 1 :]


def crossing(z, k=F(29, 2), h=6, axis=0):
    # The two orientations agree because the tables coincide on both sides.
    row, col = Counter(), Counter()
    for x, v in z.items():
        row[x[axis]] += v
        col[columns_of(x, axis)] += v
    s = 0
    for x in sites:
        f = row[x[axis]] - k * z.get(x, 0)
        g = col[columns_of(x, axis)] - h * z.get(x, 0)
        s += f * g - min(f, 0) * min(g, 0)
    return s


def patterns(z):
    # Bit i is set iff receiver coordinate i belongs to the word.
    w = Counter()
    for x, u in z.items():
        assert x in sites
        for y, v in z.items():
            m = sum((1 << i) for i in range(3) if y[i] in (4, x[i]))
            w[m] += u * v
    return w


def incidence(w, mask):
    return sum(q for m, q in w.items() if (m & mask) == mask)


def price(z):
    w = patterns(z)
    return (
        a * incidence(w, 0)
        + b * w[7]
        + c * incidence(w, 6)
        + d * incidence(w, 1)
        + L * crossing(z)
    )


def fourier_control(g):
    # 16 groups of size g on 4 rows. Evaluate the coefficients in Z[i].
    active = [(i, *j) for i in range(4) for j in columns[: 4 * g]]
    z = {x: F(1, g) for x in active}
    unit = ((1, 0), (0, 1), (-1, 0), (0, -1))
    for u, v in product(range(g), repeat=2):
        roots = [unit[((u - v) * j * 4 // g) % 4] for j in range(g)]
        s = tuple(map(sum, zip(*roots)))
        assert s == (g if u == v else 0, 0)  # both completeness and path amplitudes
    p = 16
    assert patterns(z)[7] == F(16, g)
    lo, hi = log_bounds(16)
    assert (price(z) > p * hi) if g == 1 else (price(z) < p * lo)
    n = len(active)
    assert (8000 - 8 * n) + 7 * n + g * p == 8000
    print("Fourier", g, "price", price(z), "full mean (nats)", float(g * p * lo / 8000))


def merge(t, verify=False):
    heavy = [(i, *j) for i in range(2) for j in columns[:7]]
    light = [[(i, *j) for j in columns[7:]] for i in range(2)]
    z = {x: F(1) for x in heavy}
    z.update({x: t / 9 for group in light for x in group})
    neg = [{x: t / 9, y: t / 9} for group in light for x, y in combinations(group, 2)]
    assert len(z) == 32 and len(neg) == 72
    p = 14 + 2 * t * t
    assert t <= 1 and 2 * t / 9 <= 1  # nonzero nonunit eigenvalues of the effects
    assert len(heavy) + sum(sum(z[x] for x in group) ** 2 for group in light) == p
    assert all(
        sum((1 if i == 0 else -1) * v for i, v in enumerate(pair.values())) == 0
        for pair in neg
    )
    # Local completions when each product is selected in a separate experiment.
    for branch, mass in [(z, p)] + [(pair, 0) for pair in neg]:
        first = 8 * sum(branch.values())
        assert 0 <= mass <= first <= 8000
        assert (8000 - first) + (first - mass) + mass == 8000
    if verify:
        # Characters of all product input labels on the positive support.
        idx = {x: i + 1 for i, x in enumerate(light[0] + light[1])}
        out = {x: x if x in heavy else x[0] for x in z}
        entries = Counter()
        for x, y in product(z, repeat=2):
            u, v = idx.get(x, 0), idx.get(y, 0)
            key = (out[x], out[y], (u - v) % 19, (u * u - v * v) % 19)
            entries[key] += 1
            if x != y:
                assert entries[key] == 1
            elif x in idx:
                assert key == (x[0], x[0], 0, 0)
        assert sum(entries.values()) == 1024
        assert sorted(v for v in entries.values() if v > 1) == [9, 9]
        # Recompute all twirl-surviving off-diagonal entries, in both directions.
        terms = Counter()
        for group in light:
            for x, y in product(group, repeat=2):
                if x != y:
                    terms[x, y] += z[x] * z[y]
        for pair in neg:
            x, y = pair
            terms[x, y] -= pair[x] * pair[y]
            terms[y, x] -= pair[x] * pair[y]
        assert len(terms) == 144 and not any(terms.values())
        assert all(crossing(pair) == 0 for pair in neg)
    lp, hp = log_bounds(p)
    lt, ht = log_bounds(t * t)
    return [z] + neg, p, (lp - 2 * t * t * ht / p, hp - 2 * t * t * lt / p)


def obstruction():
    block, p, h = merge(F(1), verify=True)
    z, pair = block[:2]
    q = patterns(z)[7]
    assert (p, q, price(z)) == (16, F(128, 9), F(153871, 3750))
    lower = (p * h[0] - price(z)) / (p - q)
    upper = price(pair) / patterns(pair)[7]
    assert lower > F("1.87264849") and upper == F("1.84865")
    assert sum(map(price, block)) < p * h[0]
    print("gamma lower, upper", float(lower), float(upper))


def orbit(zs, p, interval):
    w = Counter()
    for z in zs:
        w.update(patterns(z))
    assert w[7] == p
    g = sum(crossing(z) for z in zs)
    costs = [
        p,
        incidence(w, 0),
        incidence(w, 6),
        incidence(w, 1),
        incidence(w, 2) + incidence(w, 4),
        incidence(w, 3) + incidence(w, 5),
        g,
    ]
    return ([F(x, p) for x in costs], interval, w, p, zs)


def ordinary(rows, order):
    z = {(i, *j): 1 for i, r in enumerate(rows) for j in order[:r]}
    n = sum(rows)
    return orbit([z], n, log_bounds(n))


def solve(prototypes):
    rhs = [1, F(125, 8), F(5, 2), F(25, 4), F(25, 2), 5, 0]
    A = [[u[0][i] for u in prototypes] + [F(r)] for i, r in enumerate(rhs)]
    for i in range(len(A)):
        j = next(j for j in range(i, len(A)) if A[j][i])
        A[i], A[j] = A[j], A[i]
        A[i] = [x / A[i][i] for x in A[i]]
        for j in range(len(A)):
            if j != i:
                A[j] = [x - A[j][i] * y for x, y in zip(A[j], A[i])]
    weights = [r[-1] for r in A]
    assert all(x > 0 for x in weights)
    assert [
        sum(x * o[0][i] for x, o in zip(weights, prototypes)) for i in range(7)
    ] == rhs
    return weights


def full_list():
    lex = columns
    square = sorted(columns, key=lambda x: (max(x), x))
    third = [(3, 0), (1, 2), (0, 0), (0, 2), (3, 2), (2, 2)]
    prototypes = [
        ordinary((8, 8), lex),
        ordinary((1, 7, 7), lex),
        ordinary((3, 6, 6), third),
        ordinary((4, 6, 6), square),
        ordinary((5, 5, 5), lex),
        ordinary((5, 5, 5), square),
        orbit(*merge(F(93, 100), verify=True)),
    ]
    weights = solve(prototypes)
    denom = lcm(*(w.denominator for w in weights))
    print("weights over", denom, [int(w * denom) for w in weights])
    total = Counter()
    sums = [F(0)] * 4
    mean = [F(0)] * 2
    for mass, (_, interval, w, p, zs) in zip(weights, prototypes):
        # Orbit includes independent permutations on all three axes, and 2 <-> 3.
        assert 8000 * mass / (2 * factorial(5) ** 3 * p) < 1
        for m, x in w.items():
            swapped = (m & 1) + ((m & 2) << 1) + ((m & 4) >> 1)
            for s in m, swapped:
                total[s] += 4000 * mass * x / p
        for j in range(2):
            mean[j] += mass * interval[j]
        for z in zs:
            for j, value in enumerate(
                [
                    price(z),
                    crossing(z),
                    crossing(z, k=80),
                    (crossing(z, axis=1) + crossing(z, axis=2)) * F(1, 2),
                ]
            ):
                sums[j] += mass * value / p
    assert sum(total.values()) == 1000 * 125
    assert all(
        total[m] == 20 ** m.bit_count() * 30 ** (3 - m.bit_count()) for m in range(8)
    )
    assert sums == [root, 0, F(6579595, 12969584), F(696962489, 778175040)]
    assert F("2.74619800") < mean[0] <= mean[1] < F("2.74619801")
    assert root + F(".000073") < mean[0] and mean[1] < F(5, 2) * log_bounds(3)[0]
    print("price, G, G(80,6), G on other cuts", *sums)
    print("mean (nats)", float(mean[0]), "excess above price", float(mean[0] - root))


if __name__ == "__main__":
    for g in (1, 2, 4):
        fourier_control(g)
    obstruction()
    full_list()
