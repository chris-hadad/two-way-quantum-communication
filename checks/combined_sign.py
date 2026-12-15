"""Cell definitions for the two overlapping products. All weights are integers."""

import itertools as it
import math

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


SITES = tuple(range(5))
EDGES = tuple(it.combinations(SITES, 2))
F = (1, 1, -1, -1, 0)
G = (1, 1, -1, 0, -1)
SIGNS = (-1, 1)
CUTS = tuple((i,) for i in SITES) + EDGES


def text_axis(c, a):
    def lab(t, swap):
        return "".join(sorted(str(1 - i if swap and i < 2 else i) for i in t))

    return min(lab(c, b) + ":" + lab(a, b) for b in (0, 1))


def canonical(c, a):
    return ",".join(sorted(text_axis(ci, ai) for ci, ai in zip(c, a)))


def trits(x):
    return tuple(math.prod(mark[j] for j in x) for mark in (F, G))


def likelihood(x, sign):
    return 2 + sign * sum(trits(x))


def prior(name):
    if name == "dense":
        return {
            a: 3 if F[a[0]] * F[a[1]] < 0 else 2
            for a in EDGES
            if F[a[0]] * F[a[1]] <= 0
        }
    weights = {"missing": (0, 2, 1), "full": (1, 13, 7)}[name]
    return {a: weights[k] for a in EDGES if weights[k := sum(j >= 2 for j in a)]}


def coarse(name):
    """Screen the dependence cost and room before cuts."""
    import collections
    from combined_logs import UNIT, interval, fmt

    p = prior(name)
    z = sum(p.values())
    assert all(sum(v for a, v in p.items() if i in a) * 5 == 2 * z for i in SITES)
    rows = collections.defaultdict(collections.Counter)
    hist = collections.Counter()
    for a in it.product(p, repeat=3):
        w = math.prod(p[ai] for ai in a)
        hist[sum(likelihood(x, 1) for x in it.product(*a))] += w
        for x in it.product(*a):
            e = tuple(sum(ai) - xi for ai, xi in zip(a, x))
            for s in SIGNS:
                rows[e, s][x] += likelihood(x, s) * w
    total = 32 * z**3

    def entropy(d, i):
        return sum(m * interval(sum(d.values()), m)[i] for m in d.values() if m)

    assert 2 * sum(k * w for k, w in hist.items()) == total
    uncut = [sum(entropy(d, i) for d in rows.values()) for i in (0, 1)]
    h = [
        sum(w * entropy({1: k, -1: 32 - k}, i) for k, w in hist.items()) for i in (0, 1)
    ]
    info = [UNIT * total - h[1], UNIT * total - h[0]]
    assert info[1] * 10000 < 25 * total * UNIT
    assert interval(5**6, 2**6 * 3**5)[0] * 10000 > 66 * UNIT
    assert uncut[0] * 10 > total * 46 * UNIT
    print(
        name,
        "dependence in bits",
        fmt(*info, total * UNIT),
        "H(X|E,s)",
        fmt(*uncut, total * UNIT),
    )


if __name__ == "__main__":
    for name in ("missing", "full", "dense"):
        coarse(name)
