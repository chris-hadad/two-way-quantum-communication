"""Global upper prices and actual witness lower bounds on a common grid."""

from collections import defaultdict
import itertools as it
import json
from math import prod, log
from pathlib import Path
import sys

from combined_grid import Grid, np, orbit, sort_axis
from combined_sign import canonical, prior, trits, CUTS, SIGNS
from combined_logs import UNIT, fmt, interval

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def policy(grid):
    table = json.loads(Path(__file__).with_name(grid.name + ".json").read_text())[
        grid.mode
    ]
    assert all(type(v) is int and v > 0 for v in table.values())
    keys = [canonical(grid.r[c], a) for c, a in zip(grid.cut, grid.word)]
    assert set(table) <= set(keys)
    q = [table.get(k, 0) for k in keys]
    tot = [0] * len(grid.cols)
    for col, m, u in zip(grid.col, grid.mult, q):
        tot[col] += int(m) * u
    for i, a in enumerate(grid.cols):
        assert tot[i] > 0 and tot[i] % orbit(a) == 0
        tot[i] //= orbit(a)
    p = prior(grid.name)
    return [
        (u * prod(p[t] for t in a), tot[col] * sum(p.values()) ** 3)
        for u, a, col in zip(q, grid.word, grid.col)
    ]


def forecast(g, w, verbose):
    z = np.array([n / d for n, d in w])
    u = np.maximum(z, 1.0e-68)
    lam = np.bincount(g.col, g.gradient(u) * z * g.mult) / g.p
    scale = np.bincount(g.cut, z)
    v = np.where(scale[g.cut] > 0, u, 1.0)
    for k in range(45):
        ax = (g.gradient(v) - lam[g.col]) / g.e
        norm = np.full(len(g.r), -np.inf)
        np.maximum.at(norm, g.cut, ax)
        if verbose and k in (0, 3, 8, 15, 24, 44):
            p = np.zeros_like(g.p)
            np.maximum.at(p, g.col, ax * g.e)
            print(
                "step",
                k,
                "upper excess",
                round(p @ g.p / log(2), 12),
                "cuts over",
                int(sum(norm > 1.0e-8)),
                "worst",
                g.r[int(norm.argmax())],
                round(max(norm), 7),
            )
        v = np.maximum(v * np.exp(ax - norm[g.cut]), 1.0e-70)
    return v


M = 1 << 100


def proof(name, mode):
    g = Grid(name, mode)
    w = policy(g)
    forecast_weights = [
        max(1, round(float(r) * (1 << 300))) for r in forecast(g, w, False)
    ]
    p = prior(name)
    assert sum(p.values()) > 0
    signs = {"plus": (1,), "minus": (-1,), "early": SIGNS, "omit": (0,)}[mode]
    channel = 16 if mode == "omit" else 32
    bucket = defaultdict(int)
    for cut in it.product(CUTS, repeat=3):
        bucket[tuple(sorted(map(sort_axis, cut)))] += 1
    assert set(bucket) == set(g.r) and all(orbit(t) == b for t, b in bucket.items())
    lookup = {a: i for i, a in enumerate(g.cols)}
    assert len(lookup) == len(g.cols)
    prices = [0] * len(lookup)
    count = [0] * len(lookup)
    lower, upper = defaultdict(int), defaultdict(int)
    mass = defaultdict(int)
    cursor = 0
    for k, r in enumerate(g.r):
        samples, controls = [], []
        test, ll, hh = defaultdict(int), defaultdict(int), defaultdict(int)
        for a in it.product(*([q for q in p if len(set(q) & set(c)) == 1] for c in r)):
            col = lookup[tuple(sorted(map(sort_axis, a)))]
            assert (g.word[cursor], g.cut[cursor], g.col[cursor]) == (a, k, col)
            count[col] += orbit(r)
            n, d = w[cursor]
            lo, hi = n * M // d, (n * M + d - 1) // d
            v = forecast_weights[cursor]
            for x in it.product(*a):
                e = tuple(sum(i) - j for i, j in zip(a, x))
                u, t = trits(x)
                for s in signs:
                    b = 2 + s * (u + t)
                    if b:
                        test[e, s] += b * v
                        samples.append((cursor, col, e, s, b, v))
                    if not n:
                        continue

                    def add(label, side, z):
                        if z:
                            key = (label, e, s, side)
                            ll[key] += z * lo
                            hh[key] += z * hi
                            controls.append((key, z * lo, z * hi))

                    add("actual", 0, b)
                    if len(signs) == 1 and s:
                        add("read_trits", (u, t), b)
                        add("read_coin", 0, 1 + s * u)
                        add("read_coin", 1, 1 + s * t)
                        add("reverse", 0, 4 - b)
                        add("fair", 0, 2)
            cursor += 1
        bills = defaultdict(int)
        for cell, col, e, s, b, v in samples:
            bills[cell] += b * interval(test[e, s], b * v)[1]
            prices[col] = max(prices[col], bills[cell])
        for key, lo, hi in controls:
            label = key[0]
            lower[label] += bucket[r] * lo * interval(max(ll[key], hi), hi)[0]
            assert lo > 0
            upper[label] += bucket[r] * hi * interval(hh[key], lo)[1]
            mass[label] += bucket[r] * lo
    assert cursor == len(g.word)
    assert count == [orbit(a) * 512 for a in g.cols]
    assert sum(count) == 512 * len(p) ** 3
    unit = UNIT * M * channel
    bound = sum(z * prod(p[t] for t in a) * orbit(a) for a, z in zip(g.cols, prices))
    bound = (bound * M + sum(p.values()) ** 3 - 1) // sum(p.values()) ** 3
    assert lower["actual"] <= upper["actual"] <= bound + unit // 10**12
    assert (bound - lower["actual"]) * 10**6 < unit
    print(
        name,
        mode,
        "primal",
        fmt(lower["actual"], upper["actual"], unit),
        "upper",
        fmt(bound, bound, unit)[1],
        "inequalities",
        cursor,
        sum(count),
    )
    return lower, upper, mass, unit, bound


def check(name):
    omit, minus, plus, early = (
        proof(name, m) for m in ("omit", "minus", "plus", "early")
    )
    unit = minus[3]
    assert unit == plus[3] == early[3] and unit == 2 * omit[3]
    for key in minus[0]:
        lo = minus[0][key] + plus[0][key]
        hi = minus[1][key] + plus[1][key]
        assert unit // UNIT - 10**8 < minus[2][key] + plus[2][key] <= unit // UNIT
        print(name, key, fmt(lo, hi, unit))
        if key == "actual":
            assert lo > early[4]
            assert lo * 10000 > 36585 * unit
        elif key in ("reverse", "read_trits", "read_coin"):
            assert hi < early[0]["actual"]
        elif key == "fair":
            assert hi < 2 * omit[0]["actual"]
    assert 2 * omit[0]["actual"] > minus[4] + plus[4]


if __name__ == "__main__":
    for name in sys.argv[1:] or ("missing", "full", "dense"):
        check(name)
