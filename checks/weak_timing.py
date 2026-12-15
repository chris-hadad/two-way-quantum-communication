"""Independent primal and dual check of a fixed prior at two timings."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions.")

S = 10**36
W = S // 10**29
TAU = 4547580510346296454907596 * W
XI = 759170852437784893 * W
F = (1, -1, 0, 0, 0)
N = (0, 0, 1, 2, -3)
sites = range(5)
pairs = tuple(combinations(sites, 2))
pair_index = {p: i for i, p in enumerate(pairs)}
kinds = [sum(x < 2 for x in p) for p in pairs]
sigma = [sum(F[x] for x in p) for p in pairs]
triples = tuple(combinations_with_replacement(range(10), 3))
orbit = {p: i for i, p in enumerate(triples)}
mu = [(1, 3, 6)[len(set(t)) - 1] for t in triples]
p0 = [prod((7, 13, 1)[kinds[i]] for i in x) * (S // 10**6) for x in triples]
m0 = [prod((19, 1, 37)[kinds[i]] for i in x) * (S // 10**6) for x in triples]
R = range(len(triples))
J = range(216)
axes = range(3)
bits = tuple(product((0, 1), repeat=3))
alpha = sum(2 * S // (i * 5**i) for i in range(1, 65, 2))


def bias(x, y, z):
    return TAU * F[x] * F[y] * F[z] + XI * (
        N[x] * F[y] * F[z] + F[x] * N[y] * F[z] + F[x] * F[y] * N[z]
    )


def ordered_pairs(i):
    return tuple(product(pairs[i], [t for t in sites if t not in pairs[i]]))


local = [ordered_pairs(i) for i in range(10)]


def build(r):
    cells = defaultdict(list)
    ids = []
    for j, e in enumerate(product(*(local[t] for t in triples[r]))):
        ids.append(orbit[tuple(sorted(pair_index[tuple(sorted(p))] for p in e))])
        for o in bits:
            u, v, w = (edge[b] for edge, b in zip(e, o))
            y = tuple(edge[1 - b] for edge, b in zip(e, o))
            cells[y].append((j, bias(u, v, w)))
    boxes = []
    for y, rows in cells.items():
        size = len(rows)
        assert len(set(j for j, _ in rows)) == size
        k = sum(a in pairs[i] for a, i in zip(y, triples[r]))
        assert size == 3**k * 2 ** (3 - k)
        boxes.append(((2 * k - 3) * alpha // 2, rows))
    assert len(boxes) == 125 and len(ids) == 216
    return ids, boxes


objects = tuple(build(r) for r in R)
ids, boxes = zip(*objects)


def inverse_incidence():
    # The one-axis inverse of the uniform crossing average has entries
    # 1 at intersecting pairs and -2 at disjoint pairs. Verify the
    # full product after reducing by exchange of all three coordinates.
    values = [[1 if set(a) & set(b) else -2 for b in pairs] for a in pairs]
    out = []
    for i, j, k in triples:
        row = [0] * len(triples)
        for a, b, c in product(range(10), repeat=3):
            row[orbit[tuple(sorted((a, b, c)))]] += (
                values[i][a] * values[j][b] * values[k][c]
            )
        out.append(row)
    for r in R:
        test = [0] * len(triples)
        for a in ids[r]:
            test = [i + j for i, j in zip(test, out[a])]
        assert all(x == 216 * (j == r) for j, x in enumerate(test))
        assert sum(m0[j] for j in ids[r]) == 216 * p0[r]
    return out


V = inverse_incidence()


def apply_v(y):
    return [sum(a * b for a, b in zip(row, y)) for row in V]


def proj(g):
    # Integer numerator of the inverse negative Hessian at zero bias
    # applied on the centered subspace. Denominator = 21*216.
    components = [(g, 0)]
    for step in (1, 6, 36):
        nxt = []
        for old, k in components:
            mean, contrast = [0] * 216, [0] * 216
            for start in range(0, 216, 6 * step):
                for j in range(start, start + step):
                    sl = slice(j, j + 6 * step, step)
                    a, b, c, d, e, f = old[sl]
                    i, h, tail_value = 3 * (a + d), 3 * (b + e), 3 * (c + f)
                    mn, mx = a + b + c, d + e + f
                    mean[sl] = [mn + mx] * 6
                    contrast[sl] = [
                        i - 2 * mx,
                        h - 2 * mx,
                        tail_value - 2 * mx,
                        i - 2 * mn,
                        h - 2 * mn,
                        tail_value - 2 * mn,
                    ]
            nxt.extend(((mean, k), (contrast, k + 1)))
        components = nxt
    z = [21 * 216 * x - 21 * components[0][0][0] for x in g]
    for vec, k in components[1:]:
        coef = (0, 21, 7, 3)[k]
        for j, x in enumerate(vec):
            z[j] += x * coef
    return z


den = 21 * 216


def invert(mat):
    n = len(mat)
    a = [list(map(Q, row)) + [Q(j == i) for j in range(n)] for i, row in enumerate(mat)]
    for k in range(n):
        pivot = a[k][k]
        assert pivot > 0
        a[k] = [x / pivot for x in a[k]]
        for i in range(n):
            if i != k:
                c = a[i][k]
                a[i] = [x - c * y for x, y in zip(a[i], a[k])]
    return [row[n:] for row in a]


def response(inactive):
    # Derivative of the inactive masses under changes in their
    # price slack, at the uniform crossing laws.
    h = [[0] * len(inactive) for _ in inactive]
    for r in R:
        v = [[V[a][i] for a in ids[r]] for i in inactive]
        p = list(map(proj, v))
        wt = mu[r] * m0[r]
        for i in range(len(inactive)):
            for j in range(i + 1):
                h[i][j] += wt * sum(x * y for x, y in zip(v[i], p[j]))
    return invert(
        [
            [
                Q(h[max(i, j)][min(i, j)], S * 216 * den * mu[k])
                for j in range(len(inactive))
            ]
            for i, k in enumerate(inactive)
        ]
    )


def gradient(r, raw, signs):
    # Search only. No lower or upper bound uses this approximate log.
    g = [0] * 216
    for side, edges in boxes[r]:
        for s in signs:
            values = [raw[j] * (S + s * u) for j, u in edges]
            total = sum(values)
            size = len(edges)
            for (j, u), c in zip(edges, values):
                numer, div = total - size * c, total + size * c
                assert abs(numer) * 1000 <= div
                z = S * numer // div
                h = z
                w = z * z // S
                for k in (3, 5, 7, 9, 11):
                    z = z * w // S
                    h += z // k
                g[j] += (S + s * u) * (side + 2 * h)
    return [x // (S * 8 * len(signs)) for x in g]


def mass_adjust(raw, m):
    delta = [0] * len(triples)
    for r in R:
        for a, w in zip(ids[r], raw[r]):
            delta[a] += mu[r] * m[r] * (w - S)
    change = apply_v([d // (multy * 216 * S) for d, multy in zip(delta, mu)])
    return [x - u for x, u in zip(m0, change)]


def solver(signs, iterations):
    # With all relative cut weights uniform, V converts a discrepancy of
    # crossing averages to a word price. Keep the inactive multiplier
    # adjustable to enforce the 28 zero masses in compressed coordinates.
    inactive = (
        []
        if len(signs) == 2
        else [i for i, t in enumerate(triples) if prod(sigma[x] for x in t) == signs[0]]
    )
    inv = response(inactive)
    a = [[S] * 216 for _ in R]
    m = m0[:]
    slack = [0] * len(triples)
    for step in range(iterations):
        g = [gradient(r, a[r], signs) for r in R]
        price = apply_v([sum(row) // 216 + v for row, v in zip(g, slack)])
        candidate = []
        for r in R:
            adj = proj([x - price[t] for t, x in zip(ids[r], g[r])])
            candidate.append([y + z // den for y, z in zip(a[r], adj)])
        new = mass_adjust(candidate, m)
        if inactive:
            ds = [0] * len(triples)
            for i, row in zip(inactive, inv):
                ds[i] = -round(sum(w * new[t] for t, w in zip(inactive, row)))
                slack[i] += ds[i]
            correction = apply_v(ds)
            price = [x + y for x, y in zip(price, correction)]
            for r in R:
                adj = proj([correction[t] for t in ids[r]])
                candidate[r] = [y - z // den for y, z in zip(candidate[r], adj)]
            new = mass_adjust(candidate, m)
            for i in inactive:
                new[i] = 0
        a, m = candidate, new
    return a, m, price, slack


def log_close(num, div):
    # Check this log independently of the approximate solver.
    a, b = num - div, num + div
    assert b > 0 and 1000 * abs(a) <= b
    u, v = a, b
    acc = 0
    for k in range(1, 14, 2):
        acc += (2 * S * u) // (k * v)
        u *= a * a
        v *= b * b
    return acc


def show_interval(label, lo, hi):
    assert lo <= hi and hi - lo < Q(5, 10**33)
    print(label, "times 1e32 in", lo * 10**32 // 1, -((-hi) * 10**32 // 1), flush=True)


def certify(signs, steps):
    a, m, price, slack = solver(signs, steps)
    assert max(map(abs, price)) * 1000 < S
    inactive = 0
    errors = [0] * len(triples)
    marg = [0] * len(triples)
    for r in R:
        total_raw = sum(a[r])
        assert total_raw > 0 and all(
            abs(216 * x - total_raw) * 10000 < total_raw for x in a[r]
        )
        if len(signs) == 1 and prod(sigma[t] for t in triples[r]) == signs[0]:
            assert m[r] == 0 and slack[r] * 10**8 >= 8 * S
            inactive += mu[r]
        else:
            assert slack[r] == 0 and m[r] * total_raw * 10**7 > 9 * 216 * S * S
        g = [0] * 216
        for side, edges in boxes[r]:
            size = len(edges)
            for s in signs:
                c = [a[r][j] * (S + s * u) for j, u in edges]
                total = sum(c)
                assert 32 * min(c) > total
                for (j, u), wt in zip(edges, c):
                    g[j] += (S + s * u) * (side + log_close(total, wt * size))
        for j, k in enumerate(ids[r]):
            diff = g[j] // (8 * len(signs) * S) - price[k] + slack[r]
            errors[r] = max(errors[r], abs(diff) + 1000)
            marg[k] += mu[r] * m[r] * a[r][j]
    assert inactive == (0 if len(signs) == 2 else 108)
    value = Q(sum(cnt * x * y for cnt, x, y in zip(mu, p0, price)), S * S)
    dev = max(abs(Q(x, cnt * p * 216 * S) - 1) for x, cnt, p in zip(marg, mu, p0))
    err = Q(max(errors), S)
    assert dev < Q(1, 10**28) and err < Q(2, 10**33)
    lo = value - err - (2 * dev / (1 - dev)) ** 2
    hi = value + err
    assert lo < hi < 0
    print(
        "Signs",
        signs,
        "inactive",
        inactive,
        "price error in 1e-36 units <=",
        max(errors),
        "marginal relative error <",
        (dev * 10**32) // 1 + 1,
        "e-32",
    )
    show_interval("Loss", -hi, -lo)
    return lo, hi


def controls():
    assert len(triples) == 220 and sum(mu) == 1000
    assert sum(v * w for v, w in zip(mu, p0)) == S and min(p0) * 10**6 == S
    assert all(
        sum((7, 13, 1)[kinds[i]] for i, e in enumerate(pairs) if d in e) == 40
        for d in sites
    )
    assert all(10000 * abs(bias(*x)) < S for x in product(sites, repeat=3))
    assert Q(2, 65 * 5**65) / (1 - Q(1, 25)) < Q(1, S)
    assert Q(2, 15 * 1000**15) / (1 - Q(1, 10**6)) < Q(1, S)
    # Numeric implications for exact optimizer support, for the conditional support calculation.
    gap = Q(5, 10**33)
    inactive = gap / Q(8, 10**8)
    assert 16 * gap / (Q(999, 1000) * (Q(1, 10**6) - inactive)) < Q(1, 10**20)
    assert 13**3 / (1 - Q(13**3, 10000)) < 3000
    assert gap < Q(1, 10**32)
    assert 3000 * (4 * Q(1, 10**16) + Q(1, 10**28)) < Q(1, 10**11)
    assert 16 * gap / Q(8, 10**7) < Q(1, 10**24)
    assert 13**3 * Q(2, 10000) < 1


if __name__ == "__main__":
    controls()
    early = certify((1, -1), 5)
    late = tuple((x + y) / 2 for x, y in zip(certify((-1,), 6), certify((1,), 6)))
    show_interval("Optimized late loss", -late[1], -late[0])
    lower, upper = late[0] - early[1], late[1] - early[0]
    assert lower > 0 and upper - lower < Q(1, 10**32)
    print("Waiting gain times 1e32 in", lower * 10**32 // 1, -((-upper) * 10**32 // 1))
