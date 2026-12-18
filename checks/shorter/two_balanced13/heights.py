"""Independent rank-dependent truncations and a grouped comparison of their minimum."""

from itertools import accumulate
from pathlib import Path
from hashlib import sha256
from math import comb, prod
import json
import gzip
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from first import ROOT, FIELD, S, flip, report, read, groups, decode

DEN = 10**9
CLIP = 180000000
TARGET = 10153000
GRID = 512


def residual(data, G):
    """Return exact upper ceilings on E[h-d]+ in billionths for each supplied shape."""
    period, terms = data
    cost = {}
    H = {}
    for m, h, T, E in terms:
        r = 13 - m
        assert m not in H and 0 <= m <= 7
        assert len(h) == (r + 1) * (m + 1) and 0 <= min(h) <= max(h) <= CLIP
        assert len({p for p, a, b in T}) == len(T)
        v = FIELD["field"]
        add, sub, total = v["prepare"](13, m, T, G)
        U = v["scalar"](13, m, 180, G, 960)
        phi = {}
        for ix, axis, *p in E:
            j, t = divmod(ix, r + 1)
            assert axis == 1 and 1 <= j <= m and len(p) == period + 1
            assert p[0] == 0 and p == sorted(p) and (t, j) not in phi
            phi[t, j] = [
                (p[k] * (G - b) + p[k + 1] * b) // G
                for k, b in (divmod(i * period, G) for i in range(G))
            ] + [p[-1]]
        assert len(phi) == (r + 1) * m
        zero = [0] * (G + 1)
        for j in range(m + 1):
            prev = zero
            for t in range(r + 1):
                c = comb(r, t)
                d = max(1, t)
                curves = []
                if t:
                    curves.append(
                        (
                            t,
                            [
                                a - d * c * b
                                for a, b in zip(prev, sub[t, j], strict=True)
                            ],
                        )
                    )
                if j:
                    curves.append(
                        (
                            j,
                            [
                                d * c * (a - b)
                                for a, b in zip(phi[t, j], sub[t, j], strict=True)
                            ],
                        )
                    )
                step = v["advance"](curves, G, d)
                idx = t * (m + 1) + j
                prev = list(
                    accumulate(
                        (
                            u + c * (max(0, 10 * y + h[idx] - CLIP) + a - (m - j) * w)
                            for u, y, a, w in zip(
                                step,
                                U[idx],
                                add[t, j],
                                phi.get((t, j + 1), zero),
                                strict=True,
                            )
                        ),
                        max,
                    )
                )
            total += comb(m, j) * prev[-1]
        H[m] = h
        cost[m] = -(-total // 8192)
    return cost, H


def fee(z, x, c, m, H):
    y = flip(z, x, c)
    j = sum(i for i, (tag, h) in zip(y, z) if c >= 2 and (2 << c) & tag)
    return H[m][(sum(y) - j) * (m + 1) + j]


def tot(shape, H, b, m):
    n = 0
    for high in S["states"]([v for _, v in shape]):
        val = min(
            fee(shape, high, c, offset, H) for c, offset in enumerate((0, 0, b, m))
        )
        n += val * prod(comb(v, t) for t, (_, v) in zip(high, shape, strict=True))
    return n


def screens(data, b, m, left, solver, g=GRID, test=False):
    costs, h = residual(data, g)
    budget = costs[b] + costs[m] + 2 * costs[0] + TARGET
    # Down-round only the minimum credit, into 10^-8 units and onto a micro-nat lattice.
    H = {k: [x // 1000 * 100 for x in a] for k, a in h.items()}
    assert H.keys() == {0, b, m}
    report("costs", b, m, g, costs, budget, min(min(v) for v in H.values()) * 10)
    count = passed = states = trials = 0
    min_good = 10**9
    worst = 10**9
    result = []
    for key, z, items in left:
        dims = tuple(c for _, c in z)
        pending = []
        first = [
            min(fee(z, x, 0, 0, H), fee(z, x, 1, 0, H), fee(z, x, 2, b, H))
            for x in S["states"](dims)
        ]
        # Simplify a uniform floor before invoking the transform.
        if min(min(first), min(H[m])) * 10 > budget:
            best = min(min(first), min(H[m])) * 10 - budget
            min_good = min(min_good, best)
            k = sum(len(ids) for e, ids in items)
            count += k
            passed += k
            continue
        answers = dict(solver.score(dims, m, first, H[m]))
        for e, ids in items:
            v = answers[tuple(e)]
            missed = []
            for i in ids:
                if test and trials < 25 and count % 17 == 0:
                    assert v[i] == tot(decode(z, e, i), H, b, m)
                    trials += 1
                score = v[i] * 10 // 8192 - budget
                count += 1
                if score > 0:
                    min_good = min(min_good, score)
                    passed += 1
                else:
                    missed.append(i)
                    worst = min(worst, score)
                    states += prod(c + 1 for tag, c in decode(z, e, i))
            if missed:
                pending.append((e, missed))
        if pending:
            result.append((key, z, pending))
    assert count == sum(len(ids) for key, z, items in left for e, ids in items)
    report(
        "rank",
        b,
        m,
        "pass",
        passed,
        "of",
        count,
        "least",
        min_good,
        "still",
        count - passed,
        "minimum",
        worst,
        "states",
        states,
        "controls",
        trials,
    )
    return result


def ranks():
    data = (ROOT / "ranks.json.gz").read_bytes()
    assert (
        sha256(data).hexdigest()
        == "68c6ef4d883ca4b7239bc1f116220dd2aaaeaa0295fd40d81322c60264aae6a7"
    )
    rows = json.loads(gzip.decompress(data))
    assert [key for key, *_ in rows] == [11, 12, 13, 14, 15, 16, 17, 22]
    return {key: row for key, *row in rows}


def reconstruct():
    from first import verify_prices, pack

    price_file = ROOT / "prices.json.gz"
    verify_prices(price_file)
    prices = read(price_file)
    with S["Mark"]() as solver:
        for key, data in ranks().items():
            b, m = divmod(key, 10)
            rows = groups(prices, b, m, solver)
            chosen = screens(data, b, m, rows, solver, test=True)
            raw = [
                pack(decode(z, e, i))
                for k, z, batches in chosen
                for e, ids in batches
                for i in ids
            ]
            assert len(raw) == len(set(raw))
            content = "".join(k.hex() + "\n" for k in sorted(raw)).encode()
            expected = (
                gzip.decompress((ROOT / f"pending{key}.txt.gz").read_bytes())
                if raw
                else b""
            )
            assert expected == content
            report("retained", key, len(raw), sha256(content).hexdigest())


if __name__ == "__main__":
    reconstruct()
