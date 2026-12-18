"""Rational cost test for any quartet with a block of common high choices per pair."""

from runpy import run_path
from pathlib import Path
from fractions import Fraction
from math import comb, prod
from itertools import product, accumulate
from functools import lru_cache
import json
from hashlib import sha256

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

R = Path(__file__).resolve().parent
cross = run_path(str(R / "shortblocks/proof.py"))
S = cross["M"]
D = cross["D"]
assert S == 10**11 and D == 10**10
engine = run_path(str(R / "mixed/engine.py"))


def proposal(types):
    n = sum(d for h, d in types)
    L = [d for h, d in types]
    high = [[(2 * h >> c) & 1 for h, d in types] for c in range(4)]
    single = [[(h >> (5, 6, 3, 4)[c]) & 1 for h, d in types] for c in range(4)]
    ms = [sum(b * d for b, d in zip(v, L)) for v in single]
    pos = max(
        [i for i, (h, d) in enumerate(types) if h in (3, 5, 6)], key=lambda i: L[i]
    )
    pairs = [[c for c in range(4) if high[c][pos] == b] for b in (0, 1)]
    r = L[pos]
    d = n - r
    V = [v[::-1] for v in product(*(range(i + 1) for i in L[::-1]))]
    ids = {v: i for i, v in enumerate(V)}

    def change(v, c):
        return tuple(m - b if a else b for a, b, m in zip(high[c], v, L))

    Fli = [[ids[change(v, c)] for v in V] for c in range(4)]
    return n, L, single, ms, pos, pairs, r, d, V, ids, Fli


@lru_cache(maxsize=None)
def heights(n, m, f, G, LAM):
    assert D == 100 * engine["D"]
    return [
        [100 * x for x in row] for row in engine["scalar"](n, m, f, G, multiplier=LAM)
    ]


def move(v, h, step):
    return v[:h] + (v[h] + step,) + v[h + 1 :]


def price(data, G):
    """Return a lower bound on the fair deficit for one specified geometry."""
    assert all(type(x) is int for x in data["grid"] + data["W"])
    for tag in ("types", "powers", "cross", "arcs", "score"):
        assert all(type(x) is int for row in data[tag] for x in row)
    assert all(0 <= h < 128 and c > 0 for h, c in data["types"])
    assert data["L"] == 960 and data["f"] == 160
    assert type(G) is int and G >= 2

    n, L, single, ms, pos, pairs, r, d, V, ids, Fli = proposal(data["types"])
    assert (
        data["n"] == n
        and n <= 13
        and r > 0
        and len(set(t for t, v in data["types"])) == len(L)
    )

    def code(v):
        return v[pos] * (d + 1) + sum(v) - v[pos]

    def wt(v):
        return prod(comb(z, x) for x, z in zip(v, L))

    grid = data["grid"]
    g = data["G"]
    assert (
        grid[0] == 0
        and grid[-1] == 8 * g
        and len(grid) == g + 1
        and sorted(set(grid)) == grid
    )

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

    selected = [(k * G + 4 * g) // (8 * g) for k in grid]
    f = data["f"]
    lam = data["L"]
    H = [heights(n, m, f, G, lam) for m in ms]
    W = [10 * w for w in data["W"]]
    assert len(W) == len(V) and min(W) >= 0
    total = sum(w * wt(v) for w, v in zip(W, V))
    zero = [0] * (G + 1)
    K = (r + 1) * (d + 1)
    P = [[[] for k in range(K)] for c in range(4)]
    for c, p, *vals in data["powers"]:
        assert len(vals) == 3 * K and 0 <= c < 4
        u, e, m = vals[:K], vals[K : 2 * K], vals[2 * K :]
        total += 10 * cross["cap"](r, d, u, e, m)
        lo, hi = cross["powers"](p, G)
        for k in range(K):
            P[c][k].append((u[k], e[k], m[k], lo, hi))
    cap = [[] for _ in pairs]
    for h, p, q, *vals in data["cross"]:
        assert len(vals) == K and 0 <= h < 2
        total += 10 * cross["cap"](r, d, vals)
        cap[h].append((vals, cross["powers"](p, G), cross["powers"](q, G)))
    Vt = {}
    for c, idx, h, *row in data["arcs"]:
        assert (
            0 <= c < 4
            and 0 <= h < len(L)
            and h != pos
            and 0 <= idx < len(V)
            and V[idx][h]
            and row == sorted(row)
        )
        assert (c, idx, h) not in Vt
        Vt[c, idx, h] = interp(row)
    score = {(c, idx): interp(row) for c, idx, *row in data["score"]}
    assert set(score) == {(c, i) for _, c in pairs for i in range(len(V))}
    assert len(score) == len(data["score"])

    # Accumulate only continuation, charges and marked transfers here.
    # The two first-answer refunds are combined at the same word later.
    def one(prev, c, idx, t):
        v = V[idx]
        assert v[pos] == t
        j = sum(v) - t
        b = sum(e * x for e, x in zip(single[c], v))
        h = H[c][(t + j - b) * (ms[c] + 1) + b]
        sign = code(v)
        R = [0] * (G + 1)
        T = [0] * (G + 1)
        A = [0] * (G + 1)
        for u, e, m, lo, hi in P[c][sign]:
            k = 10 * (e * t + m * j - u)
            for i, x in enumerate(hi if k >= 0 else lo):
                A[i] -= (-k * x) // S
                R[i] += 10 * e * lo[i] // S
                T[i] += 10 * m * lo[i] // S
        C = comb(r, t)
        den = max(t, 1)
        groups = []
        if t:
            groups.append((t, [a - den * C * b for a, b in zip(prev, R)]))
        for k, u in enumerate(v):
            if k == pos:
                continue
            if u:
                groups.append(
                    (
                        u,
                        [
                            den * C * (y - b)
                            for y, b in zip(Vt.get((c, idx, k), zero), T)
                        ],
                    )
                )
            if u < L[k]:
                inc = Vt.get((c, ids[move(v, k, 1)], k))
                if inc:
                    A = [x - (L[k] - u) * y for x, y in zip(A, inc)]
        advance = cross["advance"](groups, G, den)
        return h, [x + C * y for x, y in zip(advance, A)]

    for group, (c, b) in enumerate(pairs):
        # Hold marked orientations fixed, with their binomial weights.
        for marked in V:
            if marked[pos]:
                continue
            prev = [zero, zero]
            for t in range(r + 1):
                C = comb(r, t)
                i0 = ids[move(marked, pos, t)]
                orig = Fli[c][i0]
                i1 = Fli[b][orig]
                assert V[i1][pos] == t and Fli[b][i1] == orig
                q = code(V[i0])
                X, xpay = one(prev[0], c, i0, t)
                Y, ypay = one(prev[1], b, i1, t)
                fee = W[orig]
                terms = [
                    (v[q] * 10, A[int(v[q] < 0)], B[int(v[q] < 0)])
                    for v, A, B in cap[group]
                    if v[q]
                ]
                y = list(
                    accumulate([v + C * u for v, u in zip(ypay, score[b, i1])], max)
                )
                low = []
                ny = [None] * (G + 1)
                best = None
                for i, A in enumerate(X):
                    row = [max(A, B, fee) - fee for B in Y]
                    for mul, xs, ys in terms:
                        p = mul * xs[i]
                        row = [val - p * ys[j] // (S * S) for j, val in enumerate(row)]
                    curr = [C * val + xpay[i] + ypay[k] for k, val in enumerate(row)]
                    if t == r:
                        best = max(curr) if best is None else max(best, max(curr))
                        continue
                    # The trial subset only chooses the first vector.
                    # All knots constrain the second vector.
                    left = max(curr[k] - y[k] for k in selected)
                    low.append(left)
                    for k, v in enumerate(curr):
                        if ny[k] is None or v - left > ny[k]:
                            ny[k] = v - left
                if t == r:
                    total += wt(marked) * best
                else:
                    prev = [list(accumulate(low, max)), list(accumulate(ny, max))]
    return Fraction(f, 1000) - Fraction(total, D * 2**n)


TABLE = {
    "pair13_mixed.json": (
        "ff75064fc9e9cb5db6d55d5f70326fc4e39d141610602246cc09fd8b4954534d",
        [[6, 12], [21, 1]],
        10238610172,
    ),
    "pair13_balanced.json": (
        "b8dbea6c75f5a4220fd974622a124213722e06fb76ade7baebe0aebdb7300de5",
        [[1, 1], [3, 11], [5, 1]],
        10235244532,
    ),
    "pair13_two_marks.json": (
        "9cd10b3bf25ba5f097407f5a959df603b5651dbc7c9d6632246123ebe5f9f29c",
        [[1, 1], [3, 11], [4, 1]],
        10373742922,
    ),
}


def controls():
    """A full, labeled two-pair check with one singleton and both sign classes."""
    m = 3
    for n in (3, 7, 13):
        for scale in (8, 23):
            actual = heights(n, 0, 160, scale, 960)
            baseline = cross["scalar"](n, Fraction(24, 25), Fraction(4, 25), scale)
            assert actual == [
                [100 * ((k + 99) // 100) for k in row] for row in baseline
            ]
    data = {
        "n": m,
        "G": 2,
        "grid": [0, 9, 16],
        "types": [[6, 2], [21, 1]],
        "f": 160,
        "L": 960,
        "W": [180000000] * 6,
        "powers": [],
        "arcs": [],
        "cross": [],
        "score": [[c, k, 0, 0, 0] for c in (1, 3) for k in range(6)],
    }
    # Force a zero refund excess throughout. Setting an arbitrary
    # nonnegative fee on all words is permissible.
    assert price(data, 8) == Fraction(-2, 100)
    for p in (1, 2, 6):
        # Positive price pays the full cap, negative price can earn
        # the full local correction. The other contribution is zero.
        for sign in (-1, 1):
            row = [0, p, 2, *([sign * 10**6] * 6)]
            assert cross["cap"](2, 1, row[3:]) == (8 * 10**6 if sign > 0 else 0)
            adjusted = price({**data, "cross": [row]}, 13)
            assert adjusted == Fraction(-21, 1000)
    n, L, mask, counts, k, groups, r, d, V, ids, flip = proposal(data["types"])
    assert counts == [0, 0, 0, 1] and groups == [[0, 1], [2, 3]]
    for x in range(8):
        a = (x & 3).bit_count()
        origin = ids[(a, x >> 2)]
        for c, sign in enumerate((0, 4, 3, 7)):
            v = x ^ sign
            assert V[flip[c][origin]] == ((v & 3).bit_count(), v >> 2)
    print("Six scalar grids, signed products and eight common words checked")


if __name__ == "__main__":
    controls()
    for name, (digest, shape, least) in TABLE.items():
        raw = (R / name).read_bytes()
        assert sha256(raw).hexdigest() == digest
        data = json.loads(raw)
        assert data["types"] == shape
        bound = price(data, 136)
        assert bound * 10**12 // 1 == least and least > 781000000 * 13
        print(name, len(raw), bound, least, flush=True)
