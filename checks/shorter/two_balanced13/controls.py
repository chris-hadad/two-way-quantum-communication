"""Adverse mixed controls for the signed full-order pricing and its encoding."""

from itertools import accumulate
from math import comb, prod
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from first import BASE, report
from hinges import expand, compact, active, powers
from adjusted import sizes, hybrid
from first import FIELD, flip


def support(G, d, rows):
    """Nonnegative price supporting all neighboring rows on one cell."""
    if not rows:
        return [0] * (G + 1)
    ans = [None] * (G + 1)
    stacks = [[] for _ in rows]
    for r in range(G, 0, -1):
        for stack, (_, a) in zip(stacks, rows):
            while len(stack) > 1:
                b, c = stack[-1], stack[-2]
                if (a[b] - a[r]) * (c - b) > (a[c] - a[b]) * (b - r):
                    break
                stack.pop()
            stack.append(r)
        # A position on each rank's suffix hull, initially r.
        pos = [len(s) - 1 for s in stacks]
        left = G - r
        if left == 0:
            p, q = max([0] + [a[G] - a[G - 1] for _, a in rows]), 1
        while left:
            p, q = 0, 1
            for i, ptr in enumerate(pos):
                if ptr:
                    v = rows[i][1]
                    x = stacks[i][ptr]
                    y = stacks[i][ptr - 1]
                    if (v[y] - v[x]) * q > p * (y - x):
                        p, q, who = v[y] - v[x], y - x, i
            if p == 0 or q * rows[who][0] >= left:
                break
            left -= q * rows[who][0]
            pos[who] -= 1
        hi = p * (G - r)
        lo = hi + p
        for ix, (k, v) in enumerate(rows):
            h = stacks[ix]
            b = pos[ix]
            x = h[b]
            # Either adjacent slope certifies the support on the whole hull.
            if b:
                y = h[b - 1]
                assert (v[y] - v[x]) * q <= p * (y - x)
            if b + 1 < len(h):
                y = h[b + 1]
                assert (v[x] - v[y]) * q >= p * (x - y)
            z = v[x] * q - p * (x - r)
            hi += k * z
            lo += k * max(q * v[r - 1], z - p)
        for a, value in ((r - 1, lo), (r, hi)):
            v = -(-value // (q * d))
            if ans[a] is None or v > ans[a]:
                ans[a] = v
    return ans


def line(v, i, g):
    if i == g:
        return v[-1]
    k, r = divmod(i * 8, g)
    a = (v[k + 1] - v[k]) * r
    return v[k] + (abs(a) // g) * (1 if a >= 0 else -1)


def reference(z, W, T, E, g):
    dims = [c for tag, c in z]
    digits = list(BASE["states"](dims))
    lookup = dict(zip(digits, W, strict=True))
    total = sum(
        w * prod(comb(n, t) for n, t in zip(dims, x)) for x, w in lookup.items()
    )
    negative = False
    for s, m in enumerate(sizes(z)):
        H = BASE["scalar"](13, m, 160, g, multiplier=960)
        A, B, cap = FIELD["field"]["prepare"](13, m, [q[1:] for q in T if q[0] == s], g)
        total += cap
        edges = {
            (digits[i], h): [line(v, r, g) for r in range(g + 1)]
            for c, i, h, *v in E
            if c == s
        }
        zero = [0] * (g + 1)
        dp = {}
        for x in digits:
            k = sum(x)
            j = sum(cnt for cnt, (tag, size) in zip(x, z) if s >= 2 and tag & (2 << s))
            t = k - j
            c = comb(13, k)
            groups = []
            remove = zero[:]
            for h, cnt in enumerate(x):
                if cnt:
                    y = (*x[:h], cnt - 1, *x[h + 1 :])
                    phi = edges.get((x, h), zero)
                    raw = [a + k * c * b for a, b in zip(dp[y], phi)]
                    negative |= raw != sorted(raw)
                    adjusted = list(accumulate(raw, max))
                    groups.append(
                        (cnt, [u - k * c * b for u, b in zip(adjusted, B[t, j])])
                    )
                if cnt < dims[h]:
                    v = (*x[:h], cnt + 1, *x[h + 1 :])
                    incoming = edges.get((v, h), zero)
                    remove = [u + (dims[h] - cnt) * b for u, b in zip(remove, incoming)]
            add = support(g, max(k, 1), groups)
            w = lookup[flip(z, x, s)]
            row = H[(m + 1) * t + j]
            values = [
                v + c * (max(0, 10 * h - w) + a - b)
                for v, h, a, b in zip(add, row, A[t, j], remove, strict=True)
            ]
            dp[x] = list(accumulate(values, max))
        total += dp[tuple(dims)][-1]
    assert negative
    return 149847000 - (-(-total // 8192))


def check():
    rng = random.Random(17913)
    tests = [
        (11, ((5, 12), (27, 1))),
        (12, ((5, 11), (25, 1), (18, 1))),
        (22, ((5, 11), (29, 2))),
        (15, ((5, 8), (16, 3), (20, 1), (29, 1))),
    ]
    n = 0
    with hybrid() as eng:
        for k, z in tests:
            assert sizes(z)[2:] == divmod(k, 10)
            w = [rng.randrange(1600) for _ in BASE["states"]([c for tag, c in z])]
            e = [
                [s, i, h, rng.randrange(-26, 27)]
                for s in range(4)
                for i, h in active(z)
            ]
            packet = compact(z, w, e, 100000, 400000, 5)
            W, E = expand(z, packet)
            assert E == [
                [s, i, h, *[v * 50000 * max(0, j - 5) for j in range(9)]]
                for s, i, h, v in e
                if v
            ]
            try:
                expand(z, packet[:-1] + [packet[-1][:-1]])
            except AssertionError:
                pass
            else:
                raise AssertionError("truncated transfer accepted")
            for g in (7, 13):
                assert eng.price(z, W, powers(k), E, g) == reference(
                    z, W, powers(k), E, g
                )
                n += 1
    report("signed mixed comparisons", n)


if __name__ == "__main__":
    check()
