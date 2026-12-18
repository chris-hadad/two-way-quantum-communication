"""Integer verification of interval prices, with no optimizer or knot-law assumption."""

from fractions import Fraction as F
from hashlib import sha256
import json
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Assertions must be enabled.")
ROOT = Path(__file__).resolve().parent
PHASE = ROOT.parents[1]


def pinned(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest
    return data


pinned(
    PHASE / "projections.py",
    "d8bf94db63d089351f26aeffa60e54c520952e150e8803700809cd1861bb143f",
)
pinned(
    PHASE / "affine_refunds.py",
    "7f3aa0fe179a90b6fb5e51bd4e4a5bbfd2433585b0e641772c7a5d84a9cc879f",
)
A = run_path(str(PHASE / "affine_refunds.py"))
D = A["D"]
assert D == 10**10


def natural(x):
    return type(x) is int and x >= 0


def table(rows, nkey, width):
    data = {}
    for row in rows:
        assert len(row) == nkey + width and all(map(natural, row))
        key = tuple(row[:nkey])
        assert key not in data
        data[key] = row[nkey:]
    return data


def check(payload):
    n, d, G, L, f, cuts, prices, edges = payload
    assert (
        all(map(natural, (n, d, G, L, f)))
        and 2 * d <= n
        and n > 0
        and G > 0
        and L > 0
        and f > 0
    )
    r = n - d
    V = {(t, j) for t in range(r + 1) for j in range(d + 1)}
    fee = table(cuts, 2, 1)
    assert set(fee) == {(min(t, r - t), min(j, d - j)) for t, j in V}
    p = table(prices, 2, G)
    assert set(p) <= V
    potentials = table(edges, 4, G + 1)
    src = {v: [] for v in V}
    dst = {v: [] for v in V}
    for (t, j, u, k), q in potentials.items():
        v, z = (t, j), (u, k)
        assert v in p and z in V and abs(t - u) + abs(j - k) == 1
        a, b = {
            (t - 1, j): (t, r - t + 1),
            (t + 1, j): (r - t, t + 1),
            (t, j - 1): (j, d - j + 1),
            (t, j + 1): (d - j, j + 1),
        }[z]
        assert comb(r, t) * comb(d, j) * a == comb(r, u) * comb(d, k) * b
        src[v].append((a, q))
        dst[z].append((b, q))
    rates = A["rows"](n, F(L, 1000), F(f, 1000), G)
    total = 0
    largest = 0
    for v in sorted(V):
        t, j = v
        w = fee[min(t, r - t), min(j, d - j)][0]
        reward = rates[t + j]
        vals = []
        for left, price in enumerate(p.get(v, [0] * G)):
            for i in (left, left + 1):
                score = G * max(0, reward[i] - w) + price * (G - i)
                score -= G * sum(b * q[i] for b, q in dst[v])
                for a, q in src[v]:
                    score += a * max(
                        G * y - price * max(k - i, 0) for k, y in enumerate(q)
                    )
                vals.append(score)
        total += comb(r, t) * comb(d, j) * (G * w + 4 * max(vals))
        largest = max(largest, max(map(abs, vals)))
    denom = G * D * (2**n)
    deficit = F(f, 1000) - F(total, denom)
    margin = deficit - F(781 * n, 10**6)
    print(
        n,
        d,
        G,
        L,
        f,
        len(V),
        len(potentials),
        2 * G * (G + 1) * len(potentials),
        largest,
        total,
        denom,
        deficit * 10**12 // 1,
        margin * 10**12 // 1,
    )
    return deficit


def first():
    payload = json.loads(
        pinned(
            ROOT / "p213.json",
            "b0d6ff3da0d9909431fa92cd8b88577cfa177c9930b1075362c846d6da4e6534",
        )
    )
    assert payload[:5] == [21, 3, 32, 960, 150]
    assert check(payload) > F(16477974, 10**9)


if __name__ == "__main__":
    first()
