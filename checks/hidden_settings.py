"""Hidden binary settings and the price of announcing a setting. Standard library."""

from collections import defaultdict, Counter
from itertools import product
from math import prod

from combined_logs import interval, UNIT, fmt
from combined_sign import CUTS, prior, trits

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


MARKS = ((1, 1, -1, -1, -1), (1, 1, -1, 1, -1), (1, 1, -1, -1, 1), (1, 1, -1, 1, 1))


def settings(x):
    # x_i is sixteen times the probability that M=N={i}.
    d = {(0, 0, 0): 2 + sum(x)}
    for index in product((0, 1), repeat=3):
        if not any(index):
            continue
        single = sum(index) == 1
        for m in (1, 2):
            d[tuple(m * i for i in index)] = 1 - x[index.index(1)] if single else 1
        if single:
            d[tuple(3 * i for i in index)] = x[index.index(1)]
    assert sum(d.values()) == 16
    return {s: w for s, w in d.items() if w}


def charge(name, setting):
    p = prior(name)
    cols, costs = [], []
    for mark in setting:
        f = MARKS[mark]
        count, options = Counter(), defaultdict(set)
        for edge, v in p.items():
            colors = tuple(sorted(f[i] for i in edge))
            count[colors] += v
            for r in CUTS:
                if len(set(edge) & set(r)) != 1:
                    continue
                i, j = edge if edge[0] in r else edge[::-1]
                u = sum(f[t] for t in r)
                options[colors].add(((f[i], len(r), u), (f[j], 5 - len(r), sum(f) - u)))
        assert set(options) == set(count)
        cols.append(count)
        costs.append(options)
    bounds = {i: interval(i, 1)[1] for i in range(1, 65)}
    total = 0
    for a in product(*cols):
        best = [0, 0]
        for cut in product(*(cost[t] for cost, t in zip(costs, a))):
            price = [0, 0]
            for x in product(*cut):
                s = prod(t[0] for t in x)
                size = prod(t[1] for t in x)
                diff = prod(t[2] for t in x)
                assert (size + s * diff) % 2 == 0
                price[int(s > 0)] += bounds[(size + s * diff) // 2]
            best = list(map(max, best, price))
        total += sum(best) * prod(v[t] for t, v in zip(a, cols))
    return total


def check():
    unique = set()
    for corner in product((0, 1), repeat=3):
        d = settings(corner)
        assert len(d) == 15 - sum(corner)
        unique.update(tuple(sorted(s)) for s in d)
        for x in product(range(5), repeat=3):
            u = sum(w * prod(MARKS[i][j] for i, j in zip(s, x)) for s, w in d.items())
            assert u == 8 * sum(trits(x))
    assert len(unique) == 8
    for name in ("missing", "full", "dense"):
        den = 8 * UNIT * sum(prior(name).values()) ** 3
        worst = max(charge(name, s) for s in sorted(unique))
        assert worst * 1000 < den * 3539
        print(name, "binary revealed upper", fmt(worst, worst, den)[1])


if __name__ == "__main__":
    check()
