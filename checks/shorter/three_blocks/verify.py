"""Exact continuous paired replay with an orientation fee for each pair."""

from fractions import Fraction as F
from hashlib import sha256
from itertools import accumulate, product
from math import comb
from pathlib import Path
from runpy import run_path
import json
import sys

if not __debug__:
    raise SystemExit("Require assertions.")
here = Path(__file__).resolve().parent
prior = here.parent / "shortblocks/proof.py"
assert (
    sha256(prior.read_bytes()).hexdigest()
    == "6637e835c9f895ecd7b3521cad8399ef9f1eb6a22f9844224f6c1c979e5d36cc"
)
previous = run_path(str(prior))
scalar, advance, powers, cap, D, M = (
    previous[k] for k in ("scalar", "advance", "powers", "cap", "D", "M")
)


def orientations(split):
    r, a, b = split
    assert r > 0 and a > 0 and b >= 0
    d = a + b
    for t, u, v in product(range(r + 1), range(a + 1), range(b + 1)):
        first = t, min(u + v, d - u - v)
        other = r - t, min(u + b - v, a - u + v)
        yield first, other, comb(r, t) * comb(a, u) * comb(b, v)


def payment(split, fee):
    return sum(mult * max(fee[i], fee[j]) for i, j, mult in orientations(split))


def orbit(split, t, u, v):
    r, a, b = split
    return min((t, u, v), (t, a - u, b - v), (r - t, u, b - v), (r - t, a - u, v))


def pairs(sizes):
    for x in product(*(range(c + 1) for c in sizes)):
        y = tuple(n - k for n, k in zip(sizes, x))
        if (sum(x), x) > (sum(y), y):
            continue
        mult = 1 + (x != y)
        for n, k in zip(sizes, x):
            mult *= comb(n, k)
        yield x, y, mult


# Same interval and moment calculation as shortblocks/proof.py.
# Keep t unreduced, pay on the full joint cube and allow d>r.
def verify(data, G, split):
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
    assert 0 < d < n and min(g, L, f, G) > 0
    assert tuple(split[:1]) == (r,) and sum(split) == n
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
    detailed = len(cuts[0]) == 4
    sizes = split[1:] if detailed else (d,)
    fee = {tuple(tag): 10 * w for *tag, w in cuts}
    assert len(fee) == len(cuts) and min(fee.values()) >= 0
    if detailed:
        total = 0
        keys = set()
        for t, u, v in product(*(range(c + 1) for c in split)):
            key = orbit(split, t, u, v)
            keys.add(key)
            total += comb(r, t) * comb(sizes[0], u) * comb(sizes[1], v) * fee[key]
        assert keys == set(fee)
    else:
        assert set(fee) == {(t, j) for t in range(r + 1) for j in range(1 + d // 2)}
        total = payment(split, fee)
    score = {
        (z[0], tuple(z[1 : 1 + len(sizes)])): interp(z[1 + len(sizes) :])
        for z in rawscore
    }
    assert len(score) == len(rawscore)
    assert set(score) == {(t, y) for t in range(r + 1) for _, y, _ in pairs(sizes)}
    if detailed:
        mark = {(t, (u, v), k - 1): interp(q) for t, u, v, k, *q in rawmark}
    else:
        mark = {(t, (j,), 0): interp(q) for t, j, *q in rawmark}
    assert len(mark) == len(rawmark)
    for (t, counts, axis), q in mark.items():
        assert 0 <= t <= r and 0 <= axis < len(sizes) and counts[axis] > 0
        assert all(0 <= k <= N for k, N in zip(counts, sizes))
        assert all(a <= b for a, b in zip(q, q[1:]))
    zero = [0] * (G + 1)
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
    selected = [(k * G + 4 * g) // (8 * g) for k in grid]
    for low_marks, high_marks, mult in pairs(sizes):
        j = sum(low_marks)
        h = d - j
        prev = [zero, zero]
        for t in range(r + 1):
            C = comb(r, t)
            m = max(1, t)
            w = fee[orbit(split, t, *low_marks)] if detailed else fee[t, j]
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
            for flag, counts in enumerate((low_marks, high_marks)):
                k = sum(counts)
                ix = idx(t, k)
                groups = []
                if t:
                    groups.append(
                        (t, [v - m * C * b for v, b in zip(prev[flag], rebate[ix])])
                    )
                debit = [0] * (G + 1)
                for axis, z in enumerate(counts):
                    if z:
                        potential = mark.get((t, counts, axis), zero)
                        groups.append(
                            (
                                z,
                                [
                                    m * C * (v - b)
                                    for v, b in zip(potential, vertical[ix])
                                ],
                            )
                        )
                    if z < sizes[axis]:
                        parent = counts[:axis] + (z + 1,) + counts[axis + 1 :]
                        incoming = mark.get((t, parent, axis), zero)
                        debit = [
                            a + (sizes[axis] - z) * b for a, b in zip(debit, incoming)
                        ]
                cont = advance(groups, G, m)
                both.append(
                    [u + C * (a - b) for u, b, a in zip(cont, debit, charge[ix])]
                )
            xpay, ypay = both
            y = list(
                accumulate([v + C * s for v, s in zip(ypay, score[t, high_marks])], max)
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


PINS = {
    "prices.json": "9c8c2b5108fb1271d76fc9c43b1cab3aa3787a6995d80fe783fed223e2fdf433",
    "merged.json": "c8ce57f2faf54b4b892070c93903f217b816b16beb9493ee16f014f5d7ecfbc3",
}
DETAIL = {(8, 4, 1), (6, 6, 1)}
CASES = {
    (r, a, b)
    for r in range(1, 13)
    for a in range(1, r + 1)
    for b in range(1, a + 1)
    if r + a + b == 13
} - {(5, 4, 4)}


def parse(name, raw):
    assert sha256(raw).hexdigest() == PINS[name]
    rows = json.loads(raw)
    table = {(r, a, b): (G, data) for r, a, b, G, data in rows}
    expected = CASES if name == "prices.json" else DETAIL
    assert set(table) == expected and len(table) == len(rows)
    for split, (G, data) in table.items():
        r, a, b = split
        assert data[:2] == [13, a + b] and data[3:5] == [960, 150]
        assert type(G) is int and G > 0
        assert (len(data[5][0]) == 4) == (split in DETAIL and name == "prices.json")
    return table


def read(name="prices.json"):
    return parse(name, (here / name).read_bytes())


if __name__ == "__main__":
    prices = read()
    work = [tuple(map(int, sys.argv[1:]))] if len(sys.argv) > 1 else prices
    count = 0
    print("r a b g G coordinates knot pairs lower in trillionths")
    for split in work:
        r, a, b = split
        G, data = prices[split]
        sizes = (a, b) if split in DETAIL else (a + b,)
        nrows = (r + 1) * len(list(pairs(sizes)))
        tests = nrows * (G + 1) ** 2
        count += tests
        bound = verify(data, G, split)
        assert bound > F(781 * 13, 10**6)
        print(*split, data[2], G, nrows, tests, bound * 10**12 // 1, flush=True)
    print("Groups and knot pairs", len(work), count)
