"""Integer check for paired candidates and mixed powers."""

from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import accumulate
from math import comb
from pathlib import Path
from runpy import run_path
import json
import sys

if not __debug__:
    raise SystemExit("Require assertions.")
here = Path(__file__).resolve().parent
walk = here.parent / "shared/walk.py"
assert (
    sha256(walk.read_bytes()).hexdigest()
    == "16799dada838db8e9341110e2c761781c0ec08e2b66b2250477e8c7b274b8b07"
)
assert (
    sha256((walk.parent / "check.py").read_bytes()).hexdigest()
    == "efce5fb3af1408539f10c0e62d0b3c725fbf3b74c3d01ac81ecdd8663ad0b1a5"
)
base = run_path(str(walk))
scalar = base["A"]["rows"]
advance = base["advance"]
D = 10**10
M = 10**11


@lru_cache(maxsize=40)
def powers(p, G):
    assert type(p) is int and 1 <= p <= 128
    if p == 1:
        return [(x * M) // G for x in range(G + 1)], [
            -((-x * M) // G) for x in range(G + 1)
        ]
    lo = [M] * (G + 1)
    hi = [-((-M * x**p) // G**p) for x in range(G + 1)]
    base = (2 * G) ** p
    for left in range(G):
        mid = min(2 * left + 1, 2 * left * p // (p - 1))
        for i in (left, left + 1):
            value = (M * (2 * i * p - (p - 1) * mid) * mid ** (p - 1)) // base
            lo[i] = min(lo[i], value)
    assert min(lo) >= 0
    return lo, hi


def cap(r, d, z, e=None, marked=None):
    def idx(i, j):
        return (d + 1) * i + j

    assert len(z) == (r + 1) * (d + 1)
    if e:
        assert min(e) >= 0 and len(e) == len(z)
        assert min(marked) >= 0 and len(marked) == len(z)
    best = 0
    for a in range(r + 1):
        for b in range(r + 1 - a):
            for h in range(d + 1):
                for k in range(d + 1 - h):
                    value = 0
                    for i in range(a, r + 1 - b):
                        for j in range(h, d + 1 - k):
                            amount = z[idx(i, j)]
                            if e and b:
                                amount += b * e[idx(i + 1, j)]
                            if marked and k:
                                amount += k * marked[idx(i, j + 1)]
                            value += (
                                comb(r - a - b, i - a) * comb(d - h - k, j - h) * amount
                            )
                    best = max(best, value)
    return best


def verify(data, G, use_coarse=True):
    assert len(data) in (10, 11)
    n, d, g, L, f, cuts, unary, cross, rawmark, rawscore = data[:10]
    grid = data[10] if len(data) > 10 else [8 * i for i in range(g + 1)]
    assert all(type(u) is int for u in grid)
    assert (
        grid == sorted(set(grid))
        and len(grid) == g + 1
        and (grid[0], grid[-1]) == (0, 8 * g)
    )
    r = n - d
    assert all(type(a) is int for a in (n, d, g, L, f, G))
    assert 0 <= d <= r and min(g, L, f, G) > 0
    for rows in (cuts, unary, cross, rawmark, rawscore):
        assert all(type(a) is int for row in rows for a in row)
    size = (len(unary[0]) - 1) // 3
    R, H = (r, d) if size == (r + 1) * (d + 1) else (n, 0)
    assert size == (R + 1) * (H + 1)

    def idx(t, j):
        return t * (H + 1) + j

    def pair(t, j):
        return t * (d + 1) + j

    def interp(q):
        assert len(q) == g + 1
        out = []
        k = 0
        for i in range(G):
            x = i * 8 * g
            while grid[k + 1] * G <= x:
                k += 1
            v = x - grid[k] * G
            den = G * (grid[k + 1] - grid[k])
            out.append(10 * (q[k] * (den - v) + q[k + 1] * v) // den)
        return out + [10 * q[-1]]

    rates = scalar(n, F(L, 1000), F(f, 1000), G)
    fee = {(t, j): 10 * w for t, j, w in cuts}
    assert len(fee) == len(cuts) and min(fee.values()) >= 0
    assert set(fee) == {(t, j) for t in range(1 + r // 2) for j in range(1 + d // 2)}
    score = {(t, j): interp(q) for t, j, *q in rawscore}
    assert len(score) == len(rawscore)
    assert all(0 <= t <= r and d <= 2 * j <= 2 * d for t, j in score)
    mark = {(t, j): interp(q) for t, j, *q in rawmark}
    assert len(mark) == len(rawmark)
    for (t, j), q in mark.items():
        assert 0 <= t <= r and 1 <= j <= d and all(a <= b for a, b in zip(q, q[1:]))
    zero = [0] * (G + 1)
    total = 0
    charge = [[0] * (G + 1) for _ in range(size)]
    rebate = [[0] * (G + 1) for _ in range(size)]
    vertical = [[0] * (G + 1) for _ in range(size)]
    for p, *row in unary:
        assert len(row) == 3 * size
        z, e, em = row[:size], row[size : 2 * size], row[2 * size :]
        if H == 0:
            assert e == em
        total += 40 * cap(R, H, z, e, em)
        lo, hi = powers(p, G)
        for k in range(size):
            t, j = divmod(k, H + 1)
            a = (e[k] * t + em[k] * j) * 10
            for i in range(G + 1):
                charge[k][i] -= 10 * z[k] * (lo[i] if z[k] >= 0 else hi[i]) // M
                charge[k][i] -= -a * hi[i] // M
                rebate[k][i] += 10 * e[k] * lo[i] // M
                vertical[k][i] += 10 * em[k] * lo[i] // M
    for p, q, *a in cross:
        assert 1 <= p <= q <= 128 and len(a) == (r + 1) * (d + 1)
        if p == q:
            assert all(
                a[pair(t, j)] == a[pair(t, d - j)]
                for t in range(r + 1)
                for j in range(d + 1)
            )
        total += (20 if p == q else 40) * cap(r, d, a)
    selected = (
        [(k * G + 4 * g) // (8 * g) for k in grid] if use_coarse else range(G + 1)
    )
    for j in range(d // 2 + 1):
        h = d - j
        mult = comb(d, j) * (1 + (h != j))
        prev = [zero, zero]
        for t in range(r + 1):
            C = comb(r, t)
            m = max(1, t)
            w = fee[min(t, r - t), j]
            total += C * mult * w
            terms = []
            for p, q, *a in cross:
                for b, c, val in [
                    (p, q, a[pair(t, j)]),
                    (q, p, a[pair(t, h)] if p != q else 0),
                ]:
                    if val:
                        terms.append(
                            (
                                10 * val,
                                powers(b, G)[int(val < 0)],
                                powers(c, G)[int(val < 0)],
                            )
                        )
            both = []
            for flag, k in enumerate((j, h)):
                ix = idx(t, k)
                groups = []
                if t:
                    groups.append(
                        (t, [v - m * C * b for v, b in zip(prev[flag], rebate[ix])])
                    )
                if k:
                    groups.append(
                        (
                            k,
                            [
                                m * C * (v - b)
                                for v, b in zip(mark.get((t, k), zero), vertical[ix])
                            ],
                        )
                    )
                cont = advance(groups, G, m)
                both.append(
                    [
                        u + C * (a - (d - k) * b)
                        for u, b, a in zip(cont, mark.get((t, k + 1), zero), charge[ix])
                    ]
                )
            xpay, ypay = both
            y = list(
                accumulate(
                    [v + C * s for v, s in zip(ypay, score.get((t, h), zero))], max
                )
            )
            low = []
            ny = [None] * (G + 1)
            terminal = None
            for i, A in enumerate(rates[t + j]):
                row = [max(A, B, w) - w for B in rates[t + h]]
                for a, xs, ys in terms:
                    v = a * xs[i]
                    row = [cost - v * yj // (M * M) for cost, yj in zip(row, ys)]
                P = [C * cost + xpay[i] + ypay[k] for k, cost in enumerate(row)]
                if t == r:
                    terminal = max(P) if terminal is None else max(terminal, max(P))
                    continue
                a = max(P[k] - y[k] for k in selected)
                low.append(a)
                for k, v in enumerate(P):
                    if ny[k] is None or v - a > ny[k]:
                        ny[k] = v - a
            if t == r:
                total += 2 * mult * terminal
            else:
                prev = [list(accumulate(low, max)), list(accumulate(ny, max))]
    return F(f, 1000) - F(total, D * 2**n)


CASES = {
    130: (384, "a0e53bf9d53b19987dc6bda82b11d83561c315f718b32318c09184d40c454e94"),
    131: (400, "85e559ca6494c0db55ab827925a2e6ff90b46a3abdf65aef4cb4058e4d293f34"),
    132: (252, "6690946acc2288df91192a91750096ecf6f41fb7e56b4b39081a35874a15688e"),
    133: (432, "42d6f2d6ca74b8dc1f02cec480dc8b388b8a49affd08b90c097c476952f10560"),
    134: (200, "91fc49f9a3c6df15514b3c7b7a32bd9166b1078e65cc78d149912b13392160eb"),
    135: (320, "1be254afafbea276d911e995d33347389d1b36723c8f14011aa22554b34f602f"),
    136: (200, "f05f818daf0175ed730f6a01bc5fe16ae85b5eb8d97c7f30eddf78e5a0358f22"),
}


def read(case):
    grid, pin = CASES[case]
    raw = (here / f"p{case}.json").read_bytes()
    assert sha256(raw).hexdigest() == pin
    record = json.loads(raw)
    n, d = divmod(case, 10)
    assert record[:2] == [n, d] and record[3:5] == [960, 150]
    return record, grid, len(raw)


if __name__ == "__main__":
    for case in list(map(int, sys.argv[1:])) or sorted(CASES):
        data, G, size = read(case)
        a = verify(data, G)
        n, d = data[:2]
        assert a > F(n * 781, 10**6)
        points = (n - d + 1) * (d // 2 + 1) * (G + 1) ** 2
        print(n, d, G, size, points, a * 10**12 // 1, flush=True)
