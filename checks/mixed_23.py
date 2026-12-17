"""Mixed tuples at 23 flags and lambda .945. Run python3 -BS mixed_23.py."""

import json
from fractions import Fraction as F
from hashlib import sha256
from functools import cache
from itertools import combinations_with_replacement
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

N = 23
HERE = Path(__file__).resolve().parent
transfer = run_path(str(HERE / "transfer.py"))
# Each call receives its own fee table.
transfer["ROWS"][N] = (945, 73, (2900, 2300, 1700), 842, 1277)
common = transfer["common"]
D = common["D"]
lam, h, _, unit, goal, excess, saving = transfer["constants"](N)
assert D == 10**12 and unit == D * 2**N and lam == F(945, 1000)
assert h == 74570351489 and goal * 10**8 == unit * 1375925
assert unit % 10**6 == 0
micro = unit // 10**6
ceil = common["ceil"]

# Thousandths on unordered rank pairs from 12..15, lexicographic
# order retaining only sums of the same parity as the distance.
PIN = "6d1539d49471e8c61e71975e26baa1089d1cdf16e1fd3ba5cac6bae6c08e7ffb"


def read_prices(blob):
    if sha256(blob).hexdigest() != PIN:
        raise ValueError("Changed mixed-case price table")
    entries = json.loads(blob)
    assert [d for d, *_ in entries] == list(range(21))
    for d, grid, *values in entries:
        assert grid == (1024 if d <= 9 else 2048 if d <= 12 else 4096)
        fees(d, values)
    return entries


def singles():
    all_balanced = common["CHAIN"](lam * F(4, 5) ** N, N, h, 4096)
    others = [transfer["one"](N, 4096), transfer["two"](N, 512)]
    for m in range(3, N + 1):
        grid = 256 if m == 3 else 64
        others.append(common["joint_shape"](N, m, lam, h, grid))
    assert len(others) == N
    assert all_balanced < goal + excess * micro
    assert max(others) < goal - saving * micro
    return all_balanced, others


@cache
def rows(grid):
    out = []
    for k in range(N + 1):
        a = lam * F(4, 5) ** N * F(3, 2) ** k
        out.append(common["rewards"](a, grid, h) if 2 * a > 1 else [0] * grid)
    assert next(k for k, v in enumerate(out) if max(v)) == 12
    return out


def fees(d, amounts):
    assert 0 <= d <= 20 and len(amounts) == (4 if d % 2 else 6)
    assert all(type(v) is int and 0 <= v <= 75 for v in amounts)
    keys = [
        (i, j)
        for i, j in combinations_with_replacement(range(12, 16), 2)
        if (i + j - d) % 2 == 0
    ]
    return {
        (a, b): v * (D // 1000)
        for (i, j), v in zip(keys, amounts, strict=True)
        for a, b in ((i, j), (j, i))
    }


def end(d, grid, amounts):
    return common["centers"](N, d, rows(grid), fees(d, amounts))


def triples():
    return {
        t
        for t in combinations_with_replacement(range(N + 1), 3)
        if sum(t) % 2 == 0 and 2 * t[2] <= sum(t) <= 2 * N
    }


def cover(faces, bounds):
    assert faces == triples() and len(faces) == 514
    assert set(bounds) == set(range(21))
    short = max(bounds[i] for i in range(13))
    assert short < goal + 211 * micro
    balanced, other = goal + excess * micro, goal - saving * micro
    easy = max(k * balanced + (4 - k) * other for k in range(3))
    hard = [t for t in faces if t[0] >= 13]
    assert len(hard) == 17 and max(t[2] for t in hard) == 20
    worst, where = max((sum(bounds[d] for d in t), t) for t in hard)
    assert worst < 3 * goal + 1257 * micro
    near = 2 * short + balanced + other
    far = worst + other
    upper = max(easy, near, far)
    assert upper < 4 * goal - 13 * micro
    return where, tuple((4 * goal - u) * 10**9 // unit for u in (easy, near, far))


def verify():
    data = read_prices((HERE / "mixed_fees_23.json").read_bytes())
    s, t = singles()
    print(
        "Single upper, nats in billionths",
        *(ceil(v * 10**9, unit) for v in (s, t[0], t[1], max(t[2:]))),
    )
    bounds = {d: end(d, grid, row) for d, grid, *row in data}
    print(
        "Pair excess per end, upper billionths",
        [ceil((v - goal) * 10**9, unit) for v in bounds.values()],
    )
    where, margins = cover(triples(), bounds)
    print("Sorted triples, short and long", 514, 497, 17)
    print("Worst long triple, three margins in billionths", where, margins)


if __name__ == "__main__":
    verify()
