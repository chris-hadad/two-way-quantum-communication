"""Finite adverse examples, using raw physical outcome tables as a cross-check."""

from collections import defaultdict
from itertools import combinations, permutations, product
from math import comb, fsum, log, prod, sqrt

from cut_masks import C as EXACT_C, D as EXACT_D

if not __debug__:
    raise SystemExit("Enable assertions.")

C, D = float(EXACT_C), float(EXACT_D)
TOL = 4e-10
LABELS = range(5)
EDGES = list(combinations(LABELS, 2))
DIRECTED = list(permutations(LABELS, 2))
CUTS = {
    a: [
        k
        for k in range(1, 32)
        if k.bit_count() <= 2 and ((k >> a[0]) ^ (k >> a[1])) & 1
    ]
    for a in EDGES
}


def near(a, b):
    if abs(a - b) > TOL:
        raise ArithmeticError((a, b))


def below(a, b):
    if a > b + TOL:
        raise ArithmeticError((a, b))


def front(x, mode):
    if mode == "silent":
        return [(0, 1)]
    if mode == "reveal":
        return [(x, 1)]
    if mode == "parity":
        return [(sum(x) % 5, 1)]
    z = (x[0] + 2 * x[1] + x[0] * x[1]) % 5
    p = (0, 1 / 8, 1 / 2, 3 / 4, 1)[(x[0] ** 2 + x[1]) % 5]
    return [(z, p), ((z + 1) % 5, 1 - p)]


def back(a, s, mode):
    if mode == "silent":
        return [((k,), 1 / 6) for k in CUTS[a[0]] if k.bit_count() == 2]
    if mode == "reveal":
        return [(tuple(1 << z for z in s), 1)]
    z = sum((i + 2) * (x + 2 * y) for i, (x, y) in enumerate(a)) + s

    def cut(t):
        return tuple(CUTS[pair][(z + 3 * i + t) % 8] for i, pair in enumerate(a))

    if mode == "parity":
        return [(cut(0), 1)]
    p = (0, 1 / 3, 2 / 3, 1)[z % 4]
    return [(cut(0), p), (cut(5), 1 - p)]


def pick(values, subset):
    return tuple(values[i] for i in subset)


def entropy(masses):
    return -fsum(p * log(p) for p in masses if p)


def h(rows, what, given):
    joint, base = defaultdict(float), defaultdict(float)
    for row in rows:
        event = given(row)
        base[event] += row[-1]
        joint[event, what(row)] += row[-1]
    return entropy(joint.values()) - entropy(base.values())


def xlog(x):
    return x * log(x) if x else 0.0


def single(v):
    dx = log(5) + sum(xlog(x) for x in v)
    da = log(10) + sum(xlog((v[i] + v[j]) / 4) for i, j in EDGES)
    g = 0.0
    for i, j in EDGES:
        x, y = v[i], v[j]
        g += (
            min(
                xlog(x) + xlog(y) - xlog(x + y) - x * log(k / 5) - y * log(1 - k / 5)
                for k in (1, 2, 3, 4)
            )
            / 4
        )
    p = min(v)
    a = (1 + 3 * p) / 4
    b = max(
        0.0,
        xlog(p)
        + xlog(1 - p)
        + log(5)
        - (1 - p) * log(4)
        - (xlog(a) + xlog(1 - a) - a * log(0.4) - (1 - a) * log(0.6)) / C,
    )
    below(dx - da / C, b)
    below(b + D, g)
    return g, b, dx - da / C


def make_table(n, mode):
    initial, final = [], []
    for endpoints in product(DIRECTED, repeat=n):
        x, e = zip(*endpoints)
        a = tuple(tuple(sorted(t)) for t in endpoints)
        for s, ps in front(x, mode):
            if ps == 0:
                continue
            initial.append((x, e, a, s, ps / 20**n))
            for r, pr in back(a, s, mode):
                if pr == 0:
                    continue
                o = tuple((mask >> z) & 1 for z, mask in zip(x, r))
                for i in range(n):
                    near(((r[i] >> e[i]) & 1) + o[i], 1)
                    decoded = tuple(z for z in a[i] if (r[i] >> z) & 1 == o[i])
                    if decoded != (x[i],):
                        raise ArithmeticError("orientation map")
                amplitude = sqrt(ps) * sqrt(pr) / sqrt(20**n)
                final.append((x, e, a, s, r, o, amplitude**2))
    near(fsum(z[-1] for z in initial), 1)
    near(fsum(z[-1] for z in final), 1)
    return initial, final


def check_case(n, mode):
    rows, output = make_table(n, mode)
    idx = set(range(n))
    hx = h(output, lambda z: z[0], lambda z: (z[1], z[3], z[4]))
    near(hx, h(output, lambda z: z[0], lambda z: (z[1], z[3], z[4], z[5])))
    near(
        h(rows, lambda z: z[0], lambda z: (z[2], z[3])),
        h(output, lambda z: z[0], lambda z: (z[2], z[3], z[4])),
    )
    gap = n * log(2.5) - hx
    below(n * C * D, gap)
    if mode == "silent":
        near(hx, log(6) / 2)
    if mode == "reveal":
        near(hx, 0)

    def info(j, observed):
        return (
            len(j) * log(5)
            + len(observed) * log(10)
            - h(rows, lambda z: (pick(z[0], j), pick(z[2], observed)), lambda z: z[3])
        )

    def localized(i, j, observed):
        table = defaultdict(lambda: [0.0] * 5)
        for x, _, a, s, w in rows:
            table[s, pick(x, j), pick(a, observed)][x[i]] += w
        out = [0.0] * 3
        for vec in table.values():
            weight = sum(vec)
            stats = single([v / weight for v in vec])
            for k in range(3):
                out[k] += weight * stats[k]
        return out

    lookup, stats = {}, {}
    for state in product(range(3), repeat=n):
        j = tuple(i for i in idx if state[i] == 0)
        observed = tuple(i for i in idx if state[i] == 1)
        lookup[j, observed] = info(j, observed)
        for i in idx - set(j) - set(observed):
            stats[i, j, observed] = localized(i, j, observed)

    base = lookup[(), tuple(range(n))]
    if mode == "parity":
        for i in idx:
            near(lookup[(i,), ()], 0)
        near(lookup[tuple(range(n)), ()], log(5))

    averaged = 0.0
    for size in range(n + 1):
        for b in permutations(range(n), size):
            rhs = base - lookup[tuple(sorted(b)), ()]
            for t, i in enumerate(b):
                j = tuple(sorted(b[:t]))
                observed = tuple(sorted(idx - set(j) - {i}))
                rhs += stats[i, j, observed][0]
            below(rhs, gap)
            averaged += rhs * C**size * (1 - C) ** (n - size) / prod(range(1, size + 1))

    # Integrate the interpolating polynomial by Simpson's rule, exact here
    # since each derivative and reveal integrand has degree at most n-1 <= 2.
    integral = 0.0
    for t, weight in [(0.0, 1 / 6), (C / 2, 4 / 6), (C, 1 / 6)]:
        slope = forced = 0.0
        for (i, j, observed), (g, b, f) in stats.items():
            extra = n - len(j) - len(observed) - 1
            mass = t ** len(j) * (1 - t / C) ** len(observed) * (t / C - t) ** extra
            full = tuple(sorted(idx - set(j) - {i}))
            gj, bj, _ = stats[i, j, full]
            below(b, bj)
            below(D, gj - f)
            forced += mass * gj
            slope += mass * f
        direct = 0.0
        for (j, observed), cost in lookup.items():
            factors = [(t, 1)] * len(j) + [(1 - t / C, -1 / C)] * len(observed)
            factors += [(t / C - t, 1 / C - 1)] * (n - len(j) - len(observed))
            direct += cost * sum(
                dz * prod(y for z, (y, _) in enumerate(factors) if z != k)
                for k, (_, dz) in enumerate(factors)
            )
        near(direct, slope)
        integral += C * weight * (forced - slope)
    near(integral, averaged)
    below(n * C * D, averaged)
    print(mode, n, "flags,", len(output), "positive paths, all checks passed")


def check_physical():
    for v in (0.0, 1 / 1000, 1 / 2, 1.0):
        prob = [0.0] * 3
        for _ in EDGES:
            for k in range(3):
                amp = sqrt(v) ** k * sqrt(1 - v) ** (2 - k) / sqrt(10)
                prob[k] += comb(2, k) * amp**2
        for k, w in enumerate(((1 - v) ** 2, 2 * v * (1 - v), v * v)):
            near(prob[k], w)
        near(sum(prob), 1)
    print("Count probabilities and zero-probability endpoints checked")


if __name__ == "__main__":
    check_physical()
    for case in ((1, "silent"), (2, "reveal"), (2, "coupled"), (3, "parity")):
        check_case(*case)
