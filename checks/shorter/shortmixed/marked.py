"""A traversal on the largest block with a nondecreasing price on each off-axis edge."""

from pathlib import Path
from runpy import run_path
from math import comb, prod
from itertools import accumulate

HERE = Path(__file__).resolve().parent
c = run_path(str(HERE / "core.py"))
shared = run_path(str(HERE.parent / "shared/walk.py"))


def shift(z, v, label):
    return tuple(
        d - i if (2 * code >> label) & 1 else i
        for (code, d), i in zip(z, v, strict=True)
    )


def mult(dims, v):
    return prod(comb(d, i) for d, i in zip(dims, v, strict=True))


def move(v, h, step):
    return v[:h] + (v[h] + step,) + v[h + 1 :]


def evaluate(z, K, G, W, edges):
    dims = c["dims"](z)
    n = sum(dims)
    r = dims.index(max(dims))
    cells = list(c["states"](dims))
    assert 1 <= K <= 128 and 1 <= G <= 1024 and len(W) == len(cells)
    assert all(type(w) is int and 0 <= w <= 20000000 for w in W)
    table = dict(zip(cells, W, strict=True))
    phi = {}
    for label, i, h, *q in edges:
        assert 0 <= label < 4 and 0 <= i < len(cells) and 0 <= h < len(z) and h != r
        v = cells[i]
        assert v[h] > 0 and (label, v, h) not in phi
        assert len(q) == K + 1 and q == sorted(q) and q[0] == 0
        assert all(type(w) is int for w in q)
        phi[label, v, h] = [
            (q[j] * (G - u) + q[j + 1] * u) // G
            for j, u in (divmod(x * K, G) for x in range(G))
        ] + [q[-1]]
    zero = [0] * (G + 1)
    total = sum(mult(dims, v) * table[v] for v in cells)
    for label in range(4):
        single = [
            i for i, (code, d) in enumerate(z) if label >= 2 and code & (2 << label)
        ]
        count = sum(dims[i] for i in single)
        rates = c["s"]["mix"]["scalar"](n, count, 160, G)
        for fixed in cells:
            if fixed[r]:
                continue
            prior = zero
            for t in range(dims[r] + 1):
                v = move(fixed, r, t)
                j = sum(v[i] for i in single)
                rate = rates[(sum(v) - j) * (count + 1) + j]
                w = table[shift(z, v, label)]
                C = comb(dims[r], t)
                m = max(1, t)
                groups = [(t, prior)] if t else []
                sub = zero
                for h, d in enumerate(dims):
                    if h == r:
                        continue
                    if (label, v, h) in phi:
                        groups.append((v[h], [m * C * y for y in phi[label, v, h]]))
                    q = phi.get((label, move(v, h, 1), h))
                    if q is not None:
                        sub = [x + (d - v[h]) * y for x, y in zip(sub, q, strict=True)]
                adv = shared["advance"](groups, G, m)
                prior = list(
                    accumulate(
                        [
                            y + C * (max(x - w, 0) - u)
                            for x, y, u in zip(rate, adv, sub, strict=True)
                        ],
                        max,
                    )
                )
            total += mult(dims, fixed) * prior[-1]
    return 160000000 - 781000 * n - (-(-total * 10 // 2**n))
