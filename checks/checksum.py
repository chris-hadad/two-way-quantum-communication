"""Run with Python 3. No imports outside the standard library."""

from collections import defaultdict
from itertools import combinations, product
from math import fsum, log, sqrt
from random import Random


rng = Random(2043721)
edges = list(combinations(range(5), 2))
cuts = [k for k in range(1, 16)]
b0 = log(6) / 2
u = log(2.5)
t = 5 * log(3) / 6


def tail_bound(m, tau):
    h = -fsum(x * log(x) for x in (tau, 1 - tau) if x > 0)
    return (b0 + 4 * u / m + (1 + 2 / m) * h + tau * log(6)) / (1 + 4 / m)


def weights(values):
    total = fsum(values)
    return [a / total for a in values]


def law(e):
    a, b = e
    return (0 if b < 2 else 2 if a < 2 else 1) / 15


def cut_side(c, v):
    return (c >> v) & 1


def random_law(events, lower=0):
    return weights([lower + rng.random() ** 2 for _ in events])


def generate(n, mode):
    twin = mode == "hostile"
    aa = list(product(edges, repeat=n))
    if mode in ("hostile", "soft", "mixed"):
        p = [product_law(a) for a in aa]
    elif mode == "checksum":
        p = [6.0**(-n) if all(v < 2 <= w for v, w in a) else 0 for a in aa]
    else:
        p = random_law(aa)
    b = {}
    q = {}
    for a, pa in zip(aa, p):
        if not pa:
            continue
        for bits in product(range(2), repeat=n):
            x = tuple(e[j] for e, j in zip(a, bits))
            e = tuple(v[1 - j] for v, j in zip(a, bits))
            if x not in b:
                if twin:
                    c = tuple(5 if v < 2 else v for v in x)
                    parity = x.count(1) % 2
                    b[x] = [((c, parity), 1)]
                elif mode == "checksum":
                    c = tuple(int(v < 2) for v in x)
                    first = sum(v for v in x if v < 2) % 2
                    second = sum(v - 2 for v in x if v >= 2) % 3
                    b[x] = [((c, first, second), 1)]
                elif mode == "soft":
                    # Same discriminating feature with a bounded two-output kernel.
                    alpha = 0.16 if x.count(1) % 2 else 0.84
                    b[x] = [(0, alpha), (1, 1 - alpha)]
                else:
                    b[x] = list(enumerate(random_law(range(3), 0.9 if mode == "joint" else 0)))
            for s, ps in b[x]:
                if (a, s) not in q:
                    if twin:
                        r = tuple(3 if v < 2 else 1 << v for v, _ in a)
                        q[a, s] = [(r, 1)]
                    elif mode == "checksum":
                        q[a, s] = [((3,) * n, 1)]
                    else:
                        choices = [[c for c in cuts if cut_side(c, v) != cut_side(c, w)]
                                   for v, w in a]
                        rr = [tuple(rng.choice(c) for c in choices) for _ in range(2)]
                        q[a, s] = list(zip(rr, random_law(rr)))
                for r, pr in q[a, s]:
                    d = tuple(cut_side(c, v) for c, v in zip(r, x))
                    assert all(cut_side(c, v) != y for c, v, y in zip(r, e, d))
                    yield pa * ps * pr / (2**n), (a, x, e, s, r, d)


def product_law(a):
    result = 1
    for v in a:
        result *= law(v)
    return result


def check(n, mode):
    rows = list(generate(n, mode))
    assert abs(fsum(w for w, _ in rows) - 1) < 1e-12
    cache = {}

    def entropy(*keys):
        key = tuple(sorted(set(keys)))
        if key not in cache:
            pmf = defaultdict(float)
            for w, row in rows:
                pmf[tuple(row[j] for j in key)] += w
            cache[key] = -fsum(v * log(v) for v in pmf.values())
        return cache[key]

    def h(a, *f):
        return entropy(a, *f) - entropy(*f)

    def info(a, b, *f):
        return h(a, *f) - h(a, *b, *f)

    A, X, E, S, R, D = range(6)
    B = S, R
    y = h(X, E, *B)
    ell = info(D, [A], *B)
    g = info(X, [E], D, *B)
    delta = n * u - y
    leak = info(A, [S])
    xr = info(X, [R], S)
    assert abs(delta - (n * log(5) - h(X) + leak + xr + ell + g)) < 1e-10
    m = 0.5
    tail = 0.0
    c = reverse = l0 = j = pp = qq = mixed = 0
    for i in range(n):
        rows = [(w, (a, x, e, s, r, d, x[:i], a[i+1:], d[:i], a[i], x[i], e[i], d[i]))
                for w, (a, x, e, s, r, d, *_) in rows]
        cache.clear()
        Z, AF, DP, AI, XI, EI, DI = range(6, 13)
        F = (*B, AF, DP)
        counts = defaultdict(lambda: [0.0, 0.0])
        local_counts = defaultdict(lambda: [0.0, 0.0])
        for w, row in rows:
            f = row[A], row[S], row[Z]
            counts[f][int(row[XI] == row[A][i][1])] += w
            local_counts[tuple(row[k] for k in (*F, AI, Z))][row[DI]] += w
        tail += fsum(sum(v) for v in local_counts.values() if min(weights(v)) < 0.3)
        m = min(m, min(min(weights(p)) for p in counts.values()))
        c += info(XI, [AF], *B, Z)
        reverse += info(AI, [Z], *B, AF)
        l0 += info(AI, [DP], *B, AF)
        j += info(AI, [Z], *F)
        pp += info(DI, [AI, Z], *F)
        qq += info(EI, [XI, Z], *F, DI)
        yi = h(XI, DI, *B, Z, AF)
        assert yi <= b0 + 1e-10
        mixed += yi
    assert abs(c - reverse) < 1e-10 and abs(c - l0 - j) < 1e-10
    assert y <= mixed + c - g + 1e-10
    assert pp <= ell + 1e-10 and qq <= ell + g - l0 + 1e-10
    assert m * j / 2 <= pp + qq + 1e-10
    assert m * c <= 2 * (g + 2 * ell) + 1e-10
    assert (m + 4) * y <= n * (m * b0 + 4 * u) + 1e-10
    assert y / n <= tail_bound(0.3, min(1.0, tail / n)) + 1e-10
    if mode == "hostile":
        expected = (0.4 * n - 1 + 0.6**n) * log(2)
        assert max(abs(y - expected), abs(c - expected), abs(ell), abs(g), abs(xr)) < 1e-10
    if mode == "checksum":
        expected = n * b0 - (1 - 2**(-n)) * log(6)
        assert max(abs(y - expected), abs(c - expected), abs(ell), abs(g), abs(xr)) < 1e-10
        assert abs(mixed) < 1e-10 and abs(leak - (1 - 2**(-n)) * log(6)) < 1e-10
    print(f"{mode:8} n={n} rows={len(rows):5} m={m:.8f} Y={y:.8f} c={c:.8f} "
          f"L={ell:.8f} G={g:.8f} I(A;S)={leak:.8f}")


def test_scalars():
    for _ in range(10000):
        w = weights([rng.random() ** 7 for _ in range(rng.randint(1, 5))])
        h = -fsum(x * log(x) for x in w)
        assert h <= log(2) + log(1.5) * (fsum(map(sqrt, w)) ** 2 - 2) + 1e-12
        s, z = (10 ** rng.uniform(-5, 5) for _ in range(2))
        def f(x, y):
            return x * log(x / y) - x + y
        assert f(s, z) + f(s, 1) >= min(1, s) * f(1, z) / 2 - 1e-10
    print("Scalar checks passed. Required m =", 4 * (u - t) / (t - b0))
    assert tail_bound(0.3, 0.0001) < 0.915426 < t
    print("Small posterior tail bound =", tail_bound(0.3, 0.0001))
    n = 128
    eps = 0.0001
    heps = -eps * log(eps) - (1 - eps) * log(1 - eps)
    y0 = n * b0 - (1 - 2**(-n)) * log(6)
    ratio = ((1 - eps) * y0 - n * heps) / (n * u - (1 - eps) * y0)
    assert ratio > 25.53 > (t - b0) / (u - t)
    print("Smoothed checksum lower bound =", ratio, "required upper bound =", (t - b0) / (u - t))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    test_scalars()
    for name in ("joint", "mixed", "soft", "hostile"):
        check(2, name)
    check(3, "hostile")
    check(3, "checksum")
