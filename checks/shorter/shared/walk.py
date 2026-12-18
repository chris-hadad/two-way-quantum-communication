"""Check a horizontal traversal with fixed vertical potentials."""

from math import comb
from itertools import accumulate
from pathlib import Path
from runpy import run_path
import json
import sys

here = Path(__file__).resolve().parent
ref = run_path(str(here / "check.py"))
A, F, D = (ref[k] for k in ("A", "F", "D"))


def restore(n, row):
    d, g, cuts, vertical = row[:4]
    r = n - d
    assert 0 <= d <= n // 2 and 0 < g <= 128
    assert len(row) in (4, 6, 7)
    assert set(ref["table"](cuts, 2, 1)) == {
        (t, j) for t in range(r // 2 + 1) for j in range(d // 2 + 1)
    }
    assert all(t <= r and 0 < j <= d for t, j in ref["table"](vertical, 2, g + 1))
    if len(row) > 4:
        assert all(type(x) is int for z in row[4:6] for x in z)
        assert (
            len(row[4]) == len(row[5]) in (n + 1, (r + 1) * (d + 1))
            and min(row[5]) >= 0
        )
    if len(row) > 6:
        assert all(type(x) is int for z in row[6] for x in z)
        size = len(row[4])
        assert all(
            p >= 2 and len(z) in (size, 2 * size) and all(x >= 0 for x in z[size:])
            for p, *z in row[6]
        )
    data = [
        n,
        d,
        g,
        {14: 975, 16: 970, 17: 970}.get(n, 960),
        150,
        [[t, j, w * 1000] for t, j, w in cuts],
        [],
        [[t, j, t, j - 1, *[x * 1000 for x in v]] for t, j, *v in vertical],
    ]
    if len(row) > 4:
        data.extend([[x * 1000 for x in v] for v in row[4:6]])
    if len(row) > 6:
        data.append([[p, *[x * 1000 for x in v]] for p, *v in row[6]])
    return data


def advance(groups, G, divisor, floor=0):
    """Common price for all neighbors and both ends, chosen at right endpoint."""
    if not groups:
        return [0] * (G + 1)
    assert all(m > 0 and len(v) == G + 1 for m, v in groups)
    hulls = [[G] for _ in groups]
    floors = [floor] * G if type(floor) is int else floor
    assert len(floors) == G and min(floors) >= 0
    out = [None] * (G + 1)
    for r in range(G, 0, -1):
        if r < G:
            for (_, v), h in zip(groups, hulls):
                while len(h) > 1:
                    k, j = h[-2:]
                    if (v[k] - v[j]) * (j - r) < (v[j] - v[r]) * (k - j):
                        break
                    h.pop()
                h.append(r)
        positions = [len(h) - 1 for h in hulls]
        budget = G - r
        num, den = (max(0, max(v[G] - v[G - 1] for _, v in groups)) if r == G else 0), 1
        while budget > 0:
            num, den, take = 0, 1, None
            for i, (m, v) in enumerate(groups):
                pos = positions[i]
                if pos == 0:
                    continue
                a, b = hulls[i][pos], hulls[i][pos - 1]
                if (v[b] - v[a]) * den > num * (b - a):
                    num, den, take = v[b] - v[a], b - a, i
            if take is None or budget <= den * groups[take][0]:
                break
            budget -= den * groups[take][0]
            positions[take] -= 1
        # If the whole-interval charge raises the chosen price, find
        # the supporting endpoint of every suffix hull at that price.
        floor = floors[r - 1]
        if num * G < floor * den:
            num, den = floor, G
            for i, ((_, v), h) in enumerate(zip(groups, hulls)):
                pos = len(h) - 1
                while pos:
                    lo, hi = h[pos], h[pos - 1]
                    if (v[hi] - v[lo]) * den <= num * (hi - lo):
                        break
                    pos -= 1
                positions[i] = pos
        left = right = 0
        for (m, v), h, pos in zip(groups, hulls, positions):
            k = h[pos]
            z = v[k] * den - num * (k - r)
            left += m * max(v[r - 1] * den, z - num)
            right += m * z
        for k, s in ((r - 1, left), (r, right)):
            value = -(
                ((num * G - floor * den) * (k - G) - s * G) // (G * den * divisor)
            )
            out[k] = max(value, out[k]) if out[k] is not None else value
    return out


def walk(data, G, with_vertical=True, exact_drift=False):
    n, d, g, L, f, cuts, prices, edges = data[:8]
    r = n - d
    fees = ref["table"](cuts, 2, 1)
    samples = ref["table"](edges, 4, g + 1)
    zero = [0] * (G + 1)
    phi = {}
    if with_vertical:
        for (t, j, u, h), v in samples.items():
            if t == u and h == j - 1:
                assert all(a <= b for a, b in zip(v, v[1:]))
                w = []
                for x in range(G):
                    i, a = divmod(x * g, G)
                    w.append((v[i] * (G - a) + v[i + 1] * a) // G)
                phi[t, j] = w + [v[-1]]
    rates = A["rows"](n, F(L, 1000), F(f, 1000), G)
    total = 0

    def idx(t, j):
        return t + j if len(theta) == n + 1 else t * (d + 1) + j

    def cap(means, drift):
        assert len(means) == len(drift) == len(theta) and min(drift) >= 0
        top = 0
        R, U = (n, 0) if len(theta) == n + 1 else (r, d)

        def restrictions(m):
            return [(a, b) for a in range(m + 1) for b in range(m - a + 1)]

        for a, b in restrictions(R):
            for c, h in restrictions(U):
                value = 0
                for t in range(a, R - b + 1):
                    for j in range(c, U - h + 1):
                        amount = means[idx(t, j)]
                        if b:
                            amount += b * drift[idx(t + 1, j)]
                        if h:
                            amount += h * drift[idx(t, j + 1)]
                        value += (
                            comb(R - a - b, t - a) * comb(U - c - h, j - c) * amount
                        )
                top = max(top, 4 * value)
        return top

    if len(data) > 8:
        theta, beta = data[8:10]
        assert len(theta) in (n + 1, (r + 1) * (d + 1))
        total = cap(theta, beta)
    else:
        theta = beta = [0] * (n + 1)
    size = len(theta)
    high = [[0] * (G + 1) for _ in range(size)]
    slopes = [[0] * G for _ in range(size)]
    rebate = [[0] * (G + 1) for _ in range(size)]
    for p, *a in data[10] if len(data) > 10 else ():
        multipliers = a[size:] or [0] * size
        a = a[:size]
        assert type(p) is int and p >= 2
        total += cap(a, multipliers)
        base = (2 * G) ** p
        for x in range(G + 1):
            exact = (2 * x) ** p
            tangent = min(
                (2 * left + 1) ** (p - 1) * (p * 2 * x - (p - 1) * (2 * left + 1))
                for left in (x - 1, x)
                if 0 <= left < G
            )
            for k, y in enumerate(a):
                high[k][x] -= y * (tangent if y > 0 else exact) // base
                if multipliers[k] and exact_drift:
                    rank = k if size == n + 1 else sum(divmod(k, d + 1))
                    high[k][x] += -((-rank * multipliers[k] * exact) // base)
                    rebate[k][x] += multipliers[k] * tangent // base
                elif x < G and multipliers[k]:
                    slopes[k][x] += p * multipliers[k] * x ** (p - 1) // G ** (p - 1)
    for j in range(d + 1):
        prior = zero
        for t in range(r + 1):
            w = fees[min(t, r - t), min(j, d - j)][0]
            c = comb(r, t)
            total += c * comb(d, j) * w
            groups = []
            m = max(1, t)
            if t:
                groups.append((t, prior))
            if j and ((t, j) in phi or exact_drift):
                groups.append((j, [m * c * v for v in phi.get((t, j), zero)]))
            if exact_drift:
                groups = [
                    (mult, [v - m * c * z for v, z in zip(values, rebate[idx(t, j)])])
                    for mult, values in groups
                ]
            upper = advance(
                groups, G, m, [(beta[idx(t, j)] + q) * c * m for q in slopes[idx(t, j)]]
            )
            sub = phi.get((t, j + 1), zero)
            prior = list(
                accumulate(
                    [
                        u
                        + c * (max(0, v - w) - (d - j) * b + high[idx(t, j)][i])
                        - (theta[idx(t, j)] * c * i // G)
                        for i, (u, b, v) in enumerate(zip(upper, sub, rates[t + j]))
                    ],
                    max,
                )
            )
        total += 4 * comb(d, j) * prior[-1]
    return F(f, 1000) - F(total, D * 2**n)


def together(data, G):
    n, d, g, L, f, cuts, _, _ = data
    r = n - d
    fees = ref["table"](cuts, 2, 1)
    rates = A["rows"](n, F(L, 1000), F(f, 1000), G)
    total = 0
    prior = {}
    for t in range(r + 1):
        for j in range(d + 1):
            k = t + j
            w = fees[min(t, r - t), min(j, d - j)][0]
            total += comb(r, t) * comb(d, j) * w
            groups = []
            if t:
                groups.append((t, prior[t - 1, j]))
            if j:
                groups.append((j, prior[t, j - 1]))
            top = advance(groups, G, max(k, 1))
            prior[t, j] = list(
                accumulate(
                    [u + comb(n, k) * max(0, v - w) for u, v in zip(top, rates[k])], max
                )
            )
    total += 4 * prior[r, d][-1]
    return F(f, 1000) - F(total, D * 2**n)


if __name__ == "__main__":
    for name in sys.argv[1:]:
        data = json.loads(Path(name).read_bytes())
        for G in [32, 128, 512]:
            print(
                name,
                G,
                *[walk(data, G, state) * 10**12 // 1 for state in [True, False]],
                flush=True,
            )
