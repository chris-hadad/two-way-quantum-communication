"""Independent free-input certificate. Python standard library only."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import log2

from combined_logs import UNIT, fmt, interval

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


H = (0, 1)
EDGES = tuple(combinations(range(5), 2))
CUTS = tuple((i,) for i in range(5)) + EDGES
TRIAL = {
    (3, 0, 0): 3358735373113,
    (2, 0, 1): 4263863337387,
    (1, 0, 2): 4777675170043,
    (1, 1, 1): 4690420303298,
    (0, 0, 3): 5043310350028,
    (0, 1, 2): 4860481843745,
}
SCALE = UNIT * 32


def key(a):
    return (sum(2 in t for t in a), *sorted(sum(j in t for t in a) for j in (3, 4)))


def canonical(r):
    axes = []
    for c in r:
        twin = tuple(sorted(1 - t if t in H else t for t in c))
        axes.append(min(c, twin))
    return tuple(sorted(axes))


def joint(a, sign):
    # Mark 4 or 3 as neutral. Every other L site has the same minus sign.
    result = []
    for x in product(*a):
        value = (-1) ** sum(t >= 2 for t in x) * ((4 not in x) + (3 not in x))
        b = 2 + sign * value
        if b:
            result.append((tuple(sum(i) - j for i, j in zip(a, x)), b))
    return result


def crossings(c):
    return list(product(*([a for a in EDGES if len(set(a) & set(d)) == 1] for d in c)))


def prices(rows, trial, exact):
    sums = defaultdict(int)
    for row, v in zip(rows, trial):
        for e, b in row:
            sums[e] += v * b
    for row, v in zip(rows, trial):
        if exact:
            lo = hi = 0
            for e, b in row:
                a, z = interval(sums[e], b * v)
                lo += a * b
                hi += z * b
            yield lo, hi
        else:
            yield sum(b * log2(sums[e] / (b * v)) for e, b in row)


def check():
    supported = crossings((H,) * 3)
    w = [TRIAL[key(a)] for a in supported]
    assert len(w) == 216 and min(w) * 300 > sum(w)
    # Product laws would have equal cross products after freezing axis three.
    xx, xy, yy = (TRIAL[i] for i in ((3, 0, 0), (2, 0, 1), (1, 0, 2)))
    assert xx * yy * 105 < xy * xy * 100
    target = {}
    for s in (-1, 1):
        rows = [joint(a, s) for a in supported]
        assert all(rows)
        for a, bounds in zip(supported, prices(rows, w, True)):
            target[a, s] = bounds
    lo = min(target[a, -1][0] + target[a, 1][0] for a in supported)
    hi = max(target[a, -1][1] + target[a, 1][1] for a in supported)
    assert (
        (hi - lo) * 10**12 < SCALE and lo * 10 > 37 * SCALE and lo * 100 > 374 * SCALE
    )
    print("all active combined prices", fmt(lo, hi, SCALE, 14))
    cuts = Counter(canonical(r) for r in product(CUTS, repeat=3))
    assert len(cuts) == 286 and cuts[(H,) * 3] == 1
    assert sum(mult * len(crossings(c)) for c, mult in cuts.items()) == 1000 * 512
    for s in (-1, 1):
        slack = SCALE
        counts = 0
        for c in cuts:
            if c == (H,) * 3:
                continue
            words = crossings(c)
            rows = [joint(a, s) for a in words]
            size = [sum(b for _, b in row) for row in rows]
            bound = [
                target[a, s][0] if (a, s) in target else 374 * k * UNIT // 100
                for k, a in zip(size, words)
            ]
            v = [1.0] * len(words)
            for _ in range(5):
                v = [
                    v0 * 2.0 ** ((z - lam / UNIT) / k) if k else 1.0
                    for v0, z, lam, k in zip(v, prices(rows, v, False), bound, size)
                ]
            trial = [max(1, round(x * 10**15)) for x in v]
            for k, lam, (_, cost) in zip(size, bound, prices(rows, trial, True)):
                counts += 1
                if k:
                    slack = min(slack, lam - cost)
                else:
                    assert lam == cost == 0
        print(
            "sign", s, "other cells", counts, "minimum slack", fmt(slack, slack, SCALE)
        )
        assert slack * 1000 > 9 * SCALE


if __name__ == "__main__":
    check()
