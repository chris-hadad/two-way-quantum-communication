"""Direct support, conditioning and inverse tests for the two sign protocols."""

from collections import defaultdict
from itertools import product
from math import prod

import numpy as np
from sharp_histories import source, kernels, DEN

if not __debug__:
    raise RuntimeError("Enable assertions")


def verify(dense, mode):
    f, p, choices = source(dense)
    ptotal = sum(p.values()) ** 3
    edge = [a for a in p if p[a]]
    rows = {}
    incidence = defaultdict(lambda: defaultdict(set))
    for a in product(edge, repeat=3):
        r = dict(kernels(a, 1, mode, f, p, choices, dense))
        assert sum(r.values()) == DEN
        rows[a] = r
        m = prod(p[t] for t in a)
        assert m * max(r.values()) * 10**5 > DEN * ptotal
        for x in product(*a):
            e = tuple(i + j - v for (i, j), v in zip(a, x))
            for c, z in r.items():
                for s in (1, -1) if mode == "earlier" else (0,) if mode == "omit" else (1,):
                    factor = 1 + s * prod(f[i] for i in x)
                    if not factor:
                        continue
                    assert m * z * factor * 10**6 >= 2 * DEN * ptotal * (16 if mode == "earlier" else 8)
                    incidence[c][a].add((s, e))
    cuts = sorted(incidence)
    assert len(cuts) == (9 if dense and mode == "later" else 8 if dense else 64)
    base = []
    for c in cuts:
        a0 = max(incidence[c], key=lambda a: rows[a][c])
        assert 10 * rows[a0][c] >= DEN
        touched = set(incidence[c][a0])
        for _ in range(2):
            touched |= {j for js in incidence[c].values() if touched & js for j in js}
        assert all(touched & js for js in incidence[c].values())
        if c == ((4,),) * 3:
            a = ((0, 2), (0, 4), (0, 4))
        elif dense:
            a = tuple((v[0], 4) for v in c)
        else:
            a = tuple((0, 2) if v == (0, 1) else v for v in c)
        base.append([rows[a].get(t, 0) for t in cuts])
    # A numerical inverse is only a proposal. Verify its residual using
    # unbounded integer products. ||M^-1|| <= ||X||/(1-||I-XM||).
    scale = 10**10
    x = np.rint(np.linalg.inv(np.array(base, dtype=float) / DEN) * scale).astype(np.int64).tolist()
    err = max(
        sum(
            abs(sum(a * b for a, b in zip(row, col)) - (i == j) * scale * DEN)
            for j, col in enumerate(zip(*base))
        )
        for i, row in enumerate(x)
    )
    upper = max(sum(map(abs, row)) for row in x)
    assert err * 10**6 < scale * DEN
    assert upper * DEN < 40 * (scale * DEN - err)
    print(
        "support",
        dense,
        mode,
        len(cuts),
        sum(map(len, incidence.values())),
        "inverse below 40, residual below 1e-6",
    )


if __name__ == "__main__":
    for dense in (False, True):
        for mode in ("earlier", "omit", "later"):
            verify(dense, mode)
    verify(True, "short")
