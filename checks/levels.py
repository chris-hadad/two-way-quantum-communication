"""Finite regression checks in the original (A,X,E,V,U,R) coordinates."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, fsum, log, log1p
from random import Random

if not __debug__:
    raise SystemExit("Enable assertions.")


rng = Random(663419)
sites = range(5)
pairs = list(combinations(sites, 2))
cuts = range(1, 31, 2)  # site 0 on side 1, omitting the trivial cut
eps = 2e-12


def weights(size):
    a = [rng.choice([0, 0, 1, 1, 2, 3, 17, 99]) for _ in range(size)]
    a[rng.randrange(size)] += 1
    return tuple(F(x, sum(a)) for x in a)


def crosses(mask, i, j):
    return ((mask >> i) ^ (mask >> j)) & 1


def marginal(law, *positions):
    dist = defaultdict(F)
    for row, w in law.items():
        dist[tuple(row[i] for i in positions)] += w
    return dist


def entropy(law, *positions):
    return fsum(-p * log(p) for p in marginal(law, *positions).values())


def generate(k, mode):
    """Use exact rational masses. No inference from the predictor or bound."""
    omega = list(product(sites, repeat=k))
    labels = list(product(pairs, repeat=k))
    if mode == "fixed":
        labels = [a for a in labels if all(crosses(3, *pair) for pair in a)]
    if mode == "random":
        labels = rng.sample(labels, min(7, len(labels)))
        pa = weights(len(labels))
        q = {x: weights(3) for x in omega}
    else:
        pa = [F(1, len(labels))] * len(labels)
        q = {x: (F(1),) for x in omega}
    law = defaultdict(F)
    for a, p in zip(labels, pa):
        if not p:
            continue
        # Enumerate the two orientations of each occupied pair independently.
        for v in range(len(q[omega[0]])):
            if mode == "random":
                # Choose separately for each (a,v,u), shared by every x.
                options = [
                    [mask for mask in cuts if crosses(mask, *pair)] for pair in a
                ]
                kernels = [
                    list(zip(rng.sample(list(product(*options)), 3), weights(3)))
                    for _ in range(3)
                ]
            for x in product(*a):
                e = tuple(i + j - xi for (i, j), xi in zip(a, x))
                if mode == "random":
                    latent = list(zip(range(3), weights(3), kernels))
                elif mode == "fixed":
                    latent = [(0, F(1), [((3,) * k, F(1))])]
                else:
                    # U=X. Together with A it can force the cut isolating E.
                    r = tuple(1 if ei == 0 else 31 ^ (1 << ei) for ei in e)
                    latent = [(x, F(1), [(r, F(1))])]
                for u, pu, kernel in latent:
                    for r, pr in kernel:
                        mass = p * q[x][v] * pu * pr / (2**k)
                        if mass:
                            law[a, x, e, v, u, r] += mass
    return law, q


def constants(k):
    b = F(5, 2) ** k
    n = int(b)
    c = log1p(1 / n)
    d = log(n) - c * n
    return c, d, d + c * b


def loss(z, c, d):
    t = c / z
    return d + (t if t <= 1 + c else 1 + c + log(t - c))


def verify(k, mode):
    law, q = generate(k, mode)
    A, X, E, V, U, R = range(6)
    c, d, target = constants(k)
    assert sum(law.values()) == 1
    pa = marginal(law, A)
    pax = marginal(law, A, X)
    pav = marginal(law, A, V)
    pavx = marginal(law, A, V, X)
    pavu = marginal(law, A, V, U)
    pavux = marginal(law, A, V, U, X)
    pavur = marginal(law, A, V, U, R)
    pavxr = marginal(law, A, V, X, R)
    for (a, x, e, v, u, r), w in law.items():
        assert all(tuple(sorted(t)) == pair for pair, t in zip(a, zip(x, e)))
        assert all(crosses(mask, *pair) for mask, pair in zip(r, a))
        assert pax[a, x] == pa[a,] / (2**k)
        assert pavx[a, v, x] == pax[a, x] * q[x][v]
        assert w * pavu[a, v, u] == pavux[a, v, u, x] * pavur[a, v, u, r]

    h = entropy(law, X, E, R, V) - entropy(law, E, R, V)
    info = (
        entropy(law, A, V, U)
        + entropy(law, A, V, X, R)
        - entropy(law, A, V)
        - entropy(law, A, V, U, X, R)
    )
    assert h - info <= target + eps
    layers = []
    forecasts = []
    columns = defaultdict(dict)
    for (a, v, x, r), p in pavxr.items():
        columns[a, v, r][x] = p / pavx[a, v, x]
    for (a, v, r), column in columns.items():
        qa = sum(q[x][v] for x in product(*a))
        total = sum(row[v] for row in q.values())
        assert qa * pa[a,] / (2**k) == pav[a, v]
        lx = {}
        for x in column:
            e = tuple(i + j - xi for (i, j), xi in zip(a, x))
            cell = [
                y
                for y in q
                if all(crosses(mask, yi, ei) for mask, yi, ei in zip(r, y, e))
            ]
            weight = sum(q[y][v] for y in cell)
            scores = {y: loss(q[y][v] / weight, c, d) for y in cell if q[y][v]}
            assert fsum(exp(-value) for value in scores.values()) <= 1 + eps
            lx[x] = scores[x]
            forecasts.append(pavxr[a, v, x, r] * lx[x])
        prev = F(0)
        for level in sorted(set(column.values())):
            chosen = [x for x in column if column[x] >= level]
            alpha = sum(pavx[a, v, x] for x in chosen) / pav[a, v]
            layers.append(-pav[a, v] * (level - prev) * alpha * log(alpha))
            value = fsum(q[x][v] * (lx[x] + log(alpha)) for x in chosen)
            assert value <= alpha * (d * qa + c * total) + eps
            prev = level
    layer, forecast = fsum(layers), fsum(forecasts)
    assert layer <= info + eps and h <= forecast + eps
    assert forecast - layer <= target + eps
    if mode == "fixed":
        assert abs(h - k * log(6) / 2) < eps and abs(info) < eps
    if mode == "isolate":
        assert abs(h - k * log(4)) < eps and abs(info - k * log(2)) < eps
        assert h > target
    return h, info, layer, target - (h - info), target - (forecast - layer)


def markov():
    # Arbitrary finite X-U-R channels, independently of the crossing problem.
    px = weights(rng.randrange(1, 10))
    nu, nr = rng.randrange(1, 8), rng.randrange(1, 7)
    pu = [weights(nu) for _ in px]
    pr = [weights(nr) for _ in range(nu)]
    law = {
        (x, u, r): p * q * t
        for x, p in enumerate(px)
        for u, q in enumerate(pu[x])
        for r, t in enumerate(pr[u])
        if p * q * t
    }
    cost = entropy(law, 1) + entropy(law, 0, 2) - entropy(law, 0, 1, 2)
    xr = marginal(law, 0, 2)
    parts = []
    for r in range(nr):
        col = {x: xr[x, r] / p for x, p in enumerate(px) if p}
        levels = sorted(set(col.values()) | {F(0)})
        for lo, hi in zip(levels, levels[1:]):
            alpha = sum(px[x] for x in col if col[x] >= hi)
            parts.append(-(hi - lo) * alpha * log(alpha))
    gap = cost - fsum(parts)
    assert gap >= -eps
    return gap


if __name__ == "__main__":
    assert __debug__, "Checks require enabled assertions."
    for k in (1, 2, 3):
        for mode in ("fixed", "isolate") if k <= 2 else ("fixed",):
            print(
                k,
                mode,
                "H I layer slack predictor_slack",
                *(f"{t:.12g}" for t in verify(k, mode)),
            )
        tests = [verify(k, "random") for _ in range(40)]
        print(
            k,
            "random 40 minimum objective and predictor slacks",
            *(f"{min(t[i] for t in tests):.12g}" for i in (3, 4)),
        )
    gaps = [markov() for _ in range(1000)]
    print("1000 Markov checks, minimum gap", f"{min(gaps):.12g}")
    print("PASS")
