"""Direct entropies and all-cut upper bounds for instruments reading more information."""

from collections import defaultdict
import itertools as it
import math

from combined_logs import UNIT, fmt, interval
from combined_grid import Grid, np, orbit
from combined_sign import prior, trits, SIGNS

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def direct(name):
    p = prior(name)
    rows, histories = defaultdict(int), []
    for a in it.product(p, repeat=3):
        mass = math.prod(p[t] for t in a)
        for x in it.product(*a):
            e = tuple(sum(t) - i for t, i in zip(a, x))
            y = trits(x)
            for k, outcome in enumerate((y, sum(y))):
                rows[k, e, outcome] += mass
                histories.append((k, e, outcome, mass))
    # Both marginals have probability one. Each log is unconditional on A.
    den = UNIT * 8 * sum(p.values()) ** 3
    for k, lab in enumerate(("read U,V", "read U+V")):
        lo = hi = 0
        for j, e, r, m in histories:
            if j == k:
                a, b = interval(rows[k, e, r], m)
                lo += m * a
                hi += m * b
        print(name, lab, fmt(lo, hi, den))
        assert hi * 10 < 36 * den


def coins(name, mark):
    # Four intervals of length 1/4 in the tie probability plus a separate
    # central price for the exact half. All integer likelihoods have scale 8.
    p = prior(name)
    ends = [(j - 1, j, j + 1) for j in (1, 3, 5, 7)] + [(4, 4, 4)]
    scores = [0] * (2 * len(ends))
    for sign, mode in zip(SIGNS, ("minus", "plus")):
        g = Grid(name, mode, lambda y: 2 * y[mark])
        proposal = g.norm(np.ones_like(g.e))
        v = g.steps(g.nesterov(proposal, 65), 5, 1)
        w = [max(1, round(float(r) * (1 << 380))) for r in v]
        prices = [[0] * len(g.cols) for _ in range(2 * len(ends))]
        start = 0
        for k, r in enumerate(g.r):
            stop = start
            while stop < len(g.word) and g.cut[stop] == k:
                stop += 1
            rows = defaultdict(lambda: [0, 0])
            samples = []
            for i in range(start, stop):
                a = g.word[i]
                for x in it.product(*a):
                    s = trits(x)[mark]
                    if s == -sign:
                        continue
                    e = tuple(sum(t) - j for t, j in zip(a, x))
                    rows[e][int(s == 0)] += w[i]
                    samples.append((i, e, s))
            for j, (left, m, h) in enumerate(ends):
                if sign == -1:
                    left, m, h = 8 - left, 8 - m, 8 - h
                low, high = defaultdict(int), defaultdict(int)
                for i, e, s in samples:
                    a, b = rows[e]
                    beta = 8 if s else m
                    charge = interval(8 * a + m * b, beta * w[i])[1]
                    low[i] += (8 if s else left) * charge
                    high[i] += (8 if s else h) * charge
                for z, bills in enumerate((low, high)):
                    best = prices[2 * j + z]
                    for i, val in bills.items():
                        best[g.col[i]] = max(best[g.col[i]], val)
            start = stop
        assert start == len(g.word)
        assert sum(orbit(g.r[k]) for k in g.cut) == len(p) ** 3 * 512
        for j, price in enumerate(prices):
            scores[j] += sum(
                v * orbit(a) * math.prod(p[t] for t in a) for v, a in zip(price, g.cols)
            )
    den = UNIT * 64 * sum(p.values()) ** 3
    print(
        name,
        "fg"[mark],
        "max over tie",
        fmt(max(scores), max(scores), den)[1],
        "fair tie",
        fmt(scores[-1], scores[-1], den)[1],
    )
    assert max(scores) * 10000 < den * 36583
    return scores[-1], den


if __name__ == "__main__":
    for name in ("missing", "full", "dense"):
        direct(name)
        a, d = coins(name, 0)
        # Missing and full are invariant under swapping site 3 with site 4.
        b = coins(name, 1)[0] if name == "dense" else a
        print(name, "revealed selector", fmt(a + b, a + b, 2 * d)[1])
        assert (a + b) * 1000 < 2 * d * 3541
