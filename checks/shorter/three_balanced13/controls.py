"""Cross-check actual sign changes, unusual shapes and signed powers."""

from itertools import accumulate
from math import comb
from pathlib import Path
from random import Random
from runpy import run_path
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("Enable assertions")
HERE = Path(__file__).resolve().parent
v = run_path(str(HERE / "verify.py"))
base = v["basic"]
prices = v["prices"]
c = prices["c"]
field = prices["field"]
rng = Random(18613)


def decode(z, y):
    counts = []
    for label in range(4):
        t = j = 0
        for (code, d), a in zip(z, y, strict=True):
            b = d - a if (2 * code >> label) & 1 else a
            if label >= 2 and code & (2 << label):
                j += b
            else:
                t += b
        counts.append((t, j))
    return counts


def key(z, y):
    a, b, d = sorted(t for t, j in decode(z, y)[:3])
    t, j = decode(z, y)[3]
    return (((16 * a + b) * 16 + d) * 16 + j) * 16 + t


def joint(z, g, W, T, P):
    """Signed full order by the independent Python suffix calculation."""
    sizes = [d for h, d in z]
    cells = list(c["states"](sizes))
    fees = dict(zip(cells, W, strict=True))
    total = sum(field["weight"](y, z) * w for y, w in fees.items())
    for label in range(4):
        m = sum(d for h, d in z if label >= 2 and h & (2 << label))
        rows = prices["scalar"](13, m, 160, g)
        add, sub, cap = field["prepare"](13, m, [u[1:] for u in T if u[0] == label], g)
        curves = {}
        for i, y in enumerate(cells):
            k = sum(y)
            j = sum(a for a, (h, d) in zip(y, z) if label >= 2 and h & (2 << label))
            t = k - j
            w = fees[field["flip"](y, z, label)]
            C = comb(13, k)
            groups = []
            local = [0] * (g + 1)
            for h, d in enumerate(sizes):
                if y[h]:
                    before = curves[field["move"](y, h, -1)]
                    q = P[label, y, h]
                    a = list(
                        accumulate([x + k * C * b for x, b in zip(before, q)], max)
                    )
                    groups.append(
                        (y[h], [x - k * C * y0 for x, y0 in zip(a, sub[t, j])])
                    )
                if y[h] < d:
                    link = P[label, field["move"](y, h, 1), h]
                    local = [x + (d - y[h]) * a for x, a in zip(local, link)]
            prev = field["advance"](groups, g, max(1, k))
            current = rows[(m + 1) * t + j]
            curves[y] = list(
                accumulate(
                    [
                        a + C * (max(0, 10 * x - w) + extra - r)
                        for a, x, extra, r in zip(
                            prev, current, add[t, j], local, strict=True
                        )
                    ],
                    max,
                )
            )
        total += cap + curves[tuple(sizes)][-1]
    return 149847000 - (-(-total // 8192))


def test(z, g, engine, dr):
    L = [d for h, d in z]
    cells = list(c["states"](L))
    W = [rng.randint(0, 160000000) for _ in cells]
    E = []
    P = {}
    T = []
    for label in range(4):
        m = sum(d for h, d in z if label >= 2 and h & (2 << label))
        for p in [1, 4]:
            a = (14 - m) * (m + 1)
            T.append(
                [
                    label,
                    p,
                    [rng.randint(-100000, 100000) for _ in range(a)],
                    [rng.randint(0, 90000) for _ in range(a)],
                ]
            )
        for i, y in enumerate(cells):
            for h, x in enumerate(y):
                if x:
                    q = [rng.randint(-200000, 200000) for _ in range(g + 1)]
                    E.append([label, i, h, *q])
                    P[label, y, h] = q
    for T0 in [[], T]:
        result = engine.value([z, 160, g, W, T0, E], g, True)
        assert result == joint(z, g, W, T0, P)
        E0 = [
            [label, i, h, *sorted([0] + [abs(a) for a in q[1:]])]
            for label, i, h, *q in E
            if h != L.index(max(L))
        ]
        data = [z, 160, g, W, T0, E0]
        assert engine.value(data, g) == field["four"](data, g, multiplier=960)
    if not any(h & 8 for h, d in z):
        table = {key(z, y): rng.randint(0, 16000000) for y in cells}
        dr.start(g, [(6000000, table)])
        a, b = dr.batch([(z, 0), (z, [table[key(z, y)] for y in cells])])
        assert a == b


def run():
    with TemporaryDirectory() as d:
        folder = Path(d)
        for tag in ["charged13", "direct13"]:
            prices["build"](tag, folder / tag)
        with (
            prices["Charged"](folder / "charged13") as engine,
            prices["Direct"](folder / "direct13") as dr,
        ):
            for z in [
                [(3, 12), (20, 1)],
                [(1, 1), (3, 10), (19, 1), (21, 1)],
                [(1, 1), (18, 11), (21, 1)],
                [(16, 13)],
                [(6, 10), (11, 1), (21, 2)],
            ]:
                for g in (8, 15):
                    test(z, g, engine, dr)
            print("Signed, ordinary scores checked", engine.count, dr.count)
    assert base["normalize"]([(6, 12), (21, 1)]) == ((3, 12), (21, 1))
    ranks = v["ranks"]
    for m, (K, rows) in ranks["read"]().items():
        for count, h, T, E in rows:
            if count > 6:
                continue
            z = [(0, 13 - count), (16, count)]
            W = [
                180000000 - h[i * (count + 1) + j]
                for j in range(count + 1)
                for i in range(14 - count)
            ]
            assert ranks["actual"]([count, h, T, E], K, 24) == field["evaluate"](
                13, z, 180, W, 3, 24, K, T, E, 960
            )


if __name__ == "__main__":
    run()
