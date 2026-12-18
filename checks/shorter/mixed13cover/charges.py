"""Single-candidate estimates, optional rank fees and their joint payment."""

from functools import lru_cache
from gzip import decompress
from hashlib import sha256
from itertools import accumulate, product
import json
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Assertions required")
ROOT = Path(__file__).resolve().parent
N = 13
FEE = 45
DEN = 10**9
C = (1000 * FEE - 781 * N) * 250
field = run_path(str(ROOT.parent / "midmixed/fields.py"))
base = field["mixed"]
old = run_path(str(ROOT.parent / "mixed/powers.py"))
up = field["up"]
B = -1763686
M = (0, 124006, 1197487)
MARK = 12000000
DIGEST = "ae54c964a33d0b2a4f32e3e5efdb24c3972d92170378c7d5799550123d1d0645"


def inputs():
    data = (ROOT / "charges.json.gz").read_bytes()
    assert sha256(data).hexdigest() == DIGEST
    return json.loads(decompress(data))


@lru_cache(maxsize=6)
def prepare(m, g, period, terms, edges):
    r = N - m
    take, give, total = field["prepare"](N, m, terms, g)
    profiles = base["scalar"](N, m, FEE, g, multiplier=960)
    phi = {}
    for t, j, *w in edges:
        assert 0 <= t <= r and 1 <= j <= m and (t, j) not in phi
        assert (
            len(w) == period + 1 and w[0] == 0 and all(u <= v for u, v in zip(w, w[1:]))
        )
        phi[t, j] = [
            w[a] + (w[a + 1] - w[a]) * b // g
            for a, b in (divmod(i * period, g) for i in range(g))
        ] + [w[-1]]
    assert len(phi) == (r + 1) * m
    return take, give, total, profiles, phi


def charge(data, distance=None):
    """A fee on the candidate's own ranks or on balanced rank 8."""
    m, lower, upper, thousandths, period, terms, edges = data
    r = N - m
    d, b = distance if distance is not None else (0, 0)
    assert 0 <= d <= r and 0 <= b <= m
    assert m in (1, 2) and 0 <= lower <= upper <= r and 0 <= thousandths <= 45
    assert distance is None or not thousandths
    G = 224 if distance is not None else 1024
    key = tuple((p, tuple(t), tuple(g)) for p, t, g in terms)
    add, sub, total, H, phi = prepare(m, G, period, key, tuple(map(tuple, edges)))
    zero = [0] * (G + 1)
    for u, v in product(range(m - b + 1), range(b + 1)):
        j = u + v
        prev = {}
        for t in range(r + 1):
            mult = comb(r, t)
            q = max(1, t)
            incoming = phi.get((t, j + 1), zero)
            current = {}
            for y in range(max(0, t + d - r), min(d, t) + 1):
                groups = []
                if t - y:
                    groups.append((t - y, prev[y]))
                if y:
                    groups.append((y, prev[y - 1]))
                if j:
                    groups.append((j, [q * mult * x for x in phi[t, j]]))
                groups = [
                    (k, [x - q * mult * a for x, a in zip(w, sub[t, j], strict=True)])
                    for k, w in groups
                ]
                step = field["advance"](groups, G, q)
                if distance is None:
                    fee = thousandths * 10**6 if lower <= t <= upper and j == m else 0
                else:
                    fee = MARK if t + d - 2 * y + u + b - v == 8 else 0
                row = H[t * (m + 1) + j]
                current[y] = list(
                    accumulate(
                        [
                            x + mult * (max(0, 10 * h - fee) + a - (m - j) * z)
                            for x, h, a, z in zip(
                                step, row, add[t, j], incoming, strict=True
                            )
                        ],
                        max,
                    )
                )
            prev = current
        total += comb(m - b, u) * comb(b, v) * prev[d][-1]
    if distance is None:
        total += thousandths * 10**6 * sum(comb(r, t) for t in range(lower, upper + 1))
    return C - up(total, 1 << N)


def singles():
    prices, extra, powers = inputs()
    unshifted = {row[0]: row for row in prices if not row[3]}
    assert set(unshifted) == {1, 2}
    savings = {}
    with base["Engine"]() as e:
        for m in [0, *range(10, 14)]:
            e.start(N, m, FEE, 48 if m else 1024)
            size = (N - m + 1) * (m + 1)
            for value in [0, MARK // 10] if m == 0 else [0]:
                fees = [value if t == 8 else 0 for t in range(size)]
                cost, pay = e.order([N - m, m], fees)
                score = C - up(10 * (cost + pay), 1 << N)
                if not m:
                    assert score >= B
                savings[m] = score
    for m in [1, 2]:
        savings[m] = charge(unshifted[m])
        assert savings[m] >= M[m]
    f, m, period, terms, E = extra
    assert (f, m) == (FEE, 3)
    savings[m] = field["single"](N, m, period, terms, E, multiplier=960, f=f, grid=384)
    for m, coefficients in powers:
        assert 4 <= m <= 9
        savings[m] = C - up(10 * old["estimate"](N, m, FEE, 512, coefficients), 1 << N)
    assert min(savings[m] for m in range(3, 14)) > 2300000
    assert B + 2 * M[2] + M[1] > 10000
    print("Single savings in billionths", *(savings[i] for i in range(14)), flush=True)
    return savings


def schedules():
    all_prices = inputs()[0]
    own = {tuple(row[:4]): charge(row) for row in all_prices if row[3]}
    marked = {}
    for row in all_prices:
        m, _, _, fee = row[:4]
        if not fee:
            for d, b in product(range(N - m + 1), range(m + 1)):
                marked[m, d, b] = charge(row, (d, b))
    return own, marked


if __name__ == "__main__":
    singles()
    print(schedules())
