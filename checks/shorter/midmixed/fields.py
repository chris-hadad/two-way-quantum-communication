"""Integer upper bounds with simultaneous powered charges and directed edges."""

from itertools import accumulate, product
from math import comb, prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Assertions required")
ROOT = Path(__file__).resolve().parent
mixed = run_path(str(ROOT.parent / "mixed/engine.py"))
states = mixed["states"]
D = 10**9
assert D == 10 * mixed["D"]


def scalar(n, m, f, grid, multiplier=970):
    return mixed["scalar"](n, m, f, grid, multiplier=multiplier)


def flip(v, z, c):
    return tuple(
        d - x if (a * 2 >> c) & 1 else x for x, (a, d) in zip(v, z, strict=True)
    )


def weight(v, z):
    return prod(comb(d, x) for x, (_, d) in zip(v, z, strict=True))


def move(v, i, j):
    return v[:i] + (v[i] + j,) + v[i + 1 :]


def up(a, b):
    return -(-a // b)


def advance(groups, G, divisor):
    """Each group may have a nonmonotone signed curve, restricted to y >= x."""
    if not groups:
        return [0] * (G + 1)
    result = [None] * (G + 1)
    hulls = [[G] for _ in groups]
    for i in range(G, 0, -1):
        if i < G:
            for (_, row), stack in zip(groups, hulls, strict=True):
                while len(stack) > 1:
                    b, a = stack[-2:]
                    if (row[b] - row[a]) * (a - i) < (row[a] - row[i]) * (b - a):
                        break
                    stack.pop()
                stack.append(i)
        pos = [len(stack) - 1 for stack in hulls]
        budget = G - i
        p, q = (
            (max([0] + [row[G] - row[G - 1] for _, row in groups]) if i == G else 0),
            1,
        )
        while budget:
            p, q, take = 0, 1, None
            for h, (_, row) in enumerate(groups):
                if pos[h]:
                    x, y = hulls[h][pos[h]], hulls[h][pos[h] - 1]
                    if (row[y] - row[x]) * q > p * (y - x):
                        p, q, take = row[y] - row[x], y - x, h
            if take is None or groups[take][0] * q >= budget:
                break
            budget -= groups[take][0] * q
            pos[take] -= 1
        left, right = (G - i + 1) * p, (G - i) * p
        for j, (mult, row) in enumerate(groups):
            k = hulls[j][pos[j]]
            top = q * row[k] - p * (k - i)
            left += mult * max(q * row[i - 1], top - p)
            right += mult * top
        a, b = up(left, divisor * q), up(right, divisor * q)
        result[i - 1] = a
        result[i] = max(result[i], b) if result[i] is not None else b
    return result


def prepare(n, m, powers, G):
    """Term at current argument, deduction at any predecessor, subcube payment."""
    r = n - m
    labels = list(product(range(r + 1), range(m + 1)))
    add = {z: [0] * (G + 1) for z in labels}
    sub = {z: [0] * (G + 1) for z in labels}
    total = 0
    for p, theta, beta in powers:
        assert type(p) is int and 1 <= p <= 32 and min(beta) >= 0
        w = dict(zip(labels, theta, strict=True))
        d = dict(zip(labels, beta, strict=True))
        best = 0
        for a, b, c in product(range(r + 1), range(r + 1), range(m + 1)):
            if a + b > r:
                continue
            value = sum(
                comb(r - a - b, t - b)
                * comb(m - c, j)
                * (w[t, j] + a * d.get((t + 1, j), 0) + c * d.get((t, j + 1), 0))
                for t in range(b, r - a + 1)
                for j in range(m - c + 1)
            )
            best = max(best, value)
        total += best
        den = (2 * G) ** p
        for i in range(G + 1):
            lo = min(
                (2 * offset + 1) ** (p - 1) * (2 * i * p - (2 * offset + 1) * (p - 1))
                for offset in (i - 1, i)
                if 0 <= offset < G
            )
            exact = (2 * i) ** p
            for z in labels:
                top = d[z] * sum(z) - w[z]
                add[z][i] += up(top * (exact if top >= 0 else lo), den)
                sub[z][i] += d[z] * lo // den
    return add, sub, total


def evaluate(n, z, f, W, c, grid, samples, powers, edges, multiplier=970):
    dims = [d for a, d in z]
    assert 1 <= len(z) <= 10 and sum(dims) == n
    nodes = list(states(dims))
    axis = dims.index(max(dims))
    r = dims[axis]
    special = [int(c >= 2 and (a >> (c + 1)) & 1) for a, d in z]
    m = sum(x * y for x, y in zip(special, dims, strict=True))
    add, sub, total = prepare(n, m, powers, grid)
    heights = scalar(n, m, f, grid, multiplier)
    prices = dict(zip(nodes, W, strict=True))
    assert samples > 0 and min(W) >= 0
    potentials = {}
    for i, k, *w in edges:
        assert len(w) == samples + 1 and w[0] == 0 and w == sorted(w)
        assert (
            0 <= i < len(nodes) and 0 <= k < len(dims) and k != axis and nodes[i][k] > 0
        )
        assert (nodes[i], k) not in potentials
        potentials[nodes[i], k] = [
            w[a] + (w[a + 1] - w[a]) * b // grid
            for a, b in (divmod(i * samples, grid) for i in range(grid))
        ] + [w[-1]]
    zero = [0] * (grid + 1)
    for v in nodes:
        if v[axis]:
            continue
        prev = zero
        for t in range(r + 1):
            current = move(v, axis, t)
            j = sum(x * y for x, y in zip(current, special, strict=True))
            q = sum(current) - j, j
            mult = comb(r, t)
            divisor = max(1, t)
            groups = [(t, prev)] if t else []
            inc = zero
            for k, d in enumerate(dims):
                if k == axis:
                    continue
                if current[k]:
                    row = potentials.get((current, k), zero)
                    groups.append((current[k], [divisor * mult * w for w in row]))
                edge = (move(current, k, 1), k)
                if edge in potentials:
                    inc = [
                        w + x * (d - current[k])
                        for w, x in zip(inc, potentials[edge], strict=True)
                    ]
            groups = [
                (a, [x - divisor * mult * y for x, y in zip(row, sub[q], strict=True)])
                for a, row in groups
            ]
            step = advance(groups, grid, divisor)
            fee = prices[flip(current, z, c)]
            costs = heights[q[0] * (m + 1) + j]
            prev = list(
                accumulate(
                    [
                        x + mult * (max(0, 10 * v0 - fee) + y - a)
                        for x, v0, y, a in zip(step, costs, add[q], inc, strict=True)
                    ],
                    max,
                )
            )
        total += weight(v, z) * prev[-1]
    return total


def single(n, m, samples, powers, edges, multiplier=970, f=55, grid=384):
    z = [(0, n - m), (16, m)]
    cost = evaluate(
        n,
        z,
        f,
        [0] * ((m + 1) * (n - m + 1)),
        3,
        grid,
        samples,
        powers,
        edges,
        multiplier,
    )
    return (f * 1000 - 781 * n) * 250 - up(cost, 1 << n)


def four(data, grid, multiplier=970):
    z, fee, samples, W, powers, edges = data
    n = sum(d for _, d in z)
    total = sum(
        weight(v, z) * w for v, w in zip(states([d for _, d in z]), W, strict=True)
    )
    for c in range(4):
        total += evaluate(
            n,
            z,
            fee,
            W,
            c,
            grid,
            samples,
            [r[1:] for r in powers if r[0] == c],
            [r[1:] for r in edges if r[0] == c],
            multiplier,
        )
    return 10**6 * fee - 781000 * n - up(total, 1 << n)
