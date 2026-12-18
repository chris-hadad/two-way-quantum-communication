"""Check single, pair and face prices. Return precisely the placements still due."""

from hashlib import sha256
import json
from math import prod
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise SystemExit("Assertions required")
HERE = Path(__file__).resolve().parent
c = run_path(str(HERE / "core.py"))
s = c["s"]
D = c["D"]
states = c["states"]
PINS = {
    18: "c07527349806e5c97a92a253f123f8d79fe98fe9b811fb38a2a064ddc728bc8f",
    19: "3998cc22e293f16e49acbba1c7bd46eb9d510b4f971b0639bb19bd776b328a3a",
}
MIN = {18: (-1510, 650, 1920), 19: (-1210, 665, 2000)}
EXPECTED = {18: (54509, 164, 8074, 79), 19: (32283, 0, 10273, 796)}


def load(n):
    raw = (HERE / f"basic{n}.json").read_bytes()
    assert sha256(raw).hexdigest() == PINS[n]
    return json.loads(raw)


def saved(n, count, value):
    """Floor the total saving in billionths."""
    return (count * (55000000 - 781000 * n) * 2**n - 40 * value) // (4 * 2**n)


def single(n, e, prices):
    power = run_path(str(HERE.parent / "mixed/powers.py"))
    assert len(prices) == 6
    result = []
    for m in range(n + 1):
        if 1 <= m <= 6:
            G = 1024 if m == 1 else 896 if m == 2 else 480
            v = power["estimate"](n, m, 55, G, prices[m - 1])
        else:
            e.start(n, m, 55, 240 if m == 0 else 64)
            v, w = e.order([n - m, m], [0] * ((n - m + 1) * (m + 1)))
            assert not w
        result.append(saved(n, 1, v))
    print(n, "single savings in billionths", result, flush=True)
    assert all(result[m] >= 1000 * MIN[n][m] for m in range(3))
    assert min(result[3:]) >= (2740000 if n == 18 else 2440000)
    # Shapes with at most one balanced candidate, or at most two and no M1.
    v = MIN[n]
    assert min(v[0] + 3 * v[1], 2 * v[0] + 2 * v[2]) >= 8
    assert 2 * v[0] + v[1] + min(result[3:]) // 1000 >= 8


def reverse(z, bits):
    idx = [0]
    for v, b in zip(z, bits, strict=True):
        step = len(idx)
        idx = [
            k * step + i for k in (range(v, -1, -1) if b else range(v + 1)) for i in idx
        ]
    return idx


def covered(n, key, h, W, e, mixed):
    if len(key) == 1:
        (d,) = key
        z = (n - d, d)
        signs = [(0, 0), (0, 1)]
        engines = [e, e]
    elif len(key) == 3:
        z = s["face"](n, *key)
        signs = [(0, 0, 0, 0), (0, 1, 0, 1), (0, 0, 1, 1)]
        engines = [e] * 3
    else:
        d, a, b, u, v = key
        z = c["first_two"](key, n)
        signs = [(0, 0, 0, 0, 0), (0, 0, 1, 1, a), (0, 1, 0, 1, b)]
        engines = [e, e, mixed]
    assert len(W) == prod(i + 1 for i in z)
    cost = 0
    paid = None
    for engine, flip in zip(engines, signs, strict=True):
        val, q = engine.order(z, [W[i] for i in reverse(z, flip)])
        if paid is None:
            paid = q
        assert paid == q
        cost += val
    return saved(n, len(signs), cost + paid) >= 1000 * h - 500


def swap(key):
    d, a, b, u, v = key
    return d, a, b ^ a, u, d - a - v


def take_first(key):
    d, a, b, u, v = key
    return (v, b) <= (d - a - v, b ^ a)


def alternative(key, e, r):
    d, a, b, u, v = key
    # Read the last candidate relative to the two original centers.
    aa = e[2] + e[3] + e[4] * a
    bb = sum(r[5:])
    uu = r[0] + r[1] + r[4] * (1 - a)
    vv = r[2] + r[3] + r[4] * a
    return d, aa, bb, uu, vv


def checked(n):
    rows, prices, triple = load(n)
    table = {}
    with s["mix"]["Engine"]() as e, s["mix"]["Engine"]() as mixed:
        single(n, e, prices)
        e.start(n, 0, 55, 144)
        for a, h, W in rows:
            key = tuple(a)
            assert key not in table and covered(n, key, h, W, e, mixed)
            table[key] = h
        possible = {k for k, z in s["all_three"](n)} | {(d,) for d in range(n + 1)}
        assert table.keys() == possible
        assert min(v for k, v in table.items() if len(k) == 3) >= (
            -2730 if n == 18 else -2420
        )
        wanted = {
            key
            for key, z in s["all_two"](n)
            if n == 18 and key[0] >= 17 and take_first(key)
        }
        if wanted:
            e.start(n, 0, 55, 152)
            mixed.start(n, 1, 55, 152)
        for h, k, W in triple:
            key = tuple(k)
            wanted.remove(key)
            assert covered(n, key, h, W, e, mixed)
            table[key] = h
        assert not wanted
        print(
            n,
            "balanced rows and BBM1 rows",
            len(rows),
            len(triple),
            "orderings",
            e.orderings + mixed.orderings,
            "active",
            e.active + mixed.active,
            "all",
            e.cells + mixed.cells,
            flush=True,
        )
    return table


def remaining(n, table, mark):
    counters = [0] * 4
    lowmin = 10**9
    due = set()
    for three in (False, True):
        source = s["all_three"](n) if three else s["all_two"](n)
        for key, z in source:
            for m in (1, 2):
                if not three and (swap(key) < key if m == 1 else not take_first(key)):
                    continue
                if three:
                    score = table[key]
                elif m == 2 and n == 18 and key[0] >= 17:
                    score = table[key]
                else:
                    score = table[key[:1]] + MIN[n][1]
                initial = score + MIN[n][m] - 2
                if initial >= 8:
                    lowmin = min(lowmin, initial)
                    continue
                charge = (
                    s["low_three"](z, 55)
                    if three
                    else s["low_two"](z, key[1], key[2], 55)
                )
                for e, values in mark.score(z, m, charge, s["low"](n, m, 55)):
                    for i, v in enumerate(values):
                        margin = initial + v // (2**n * 100)
                        if margin >= 8:
                            lowmin = min(lowmin, margin)
                            continue
                        if not three and m == 1:
                            alt = alternative(key, e, c["decode"](z, e, i))
                            if min(alt, swap(alt)) < key:
                                continue
                        row = c["shape"](n, key, e, i)
                        assert row not in due
                        due.add(row)
                        counters[2 * three + m - 1] += 1
    assert tuple(counters) == EXPECTED[n] and lowmin >= 8
    print(
        n,
        "placements screened",
        mark.count,
        "shapes",
        mark.calls,
        "splits",
        mark.jobs,
        "minimum micro nats",
        lowmin,
        "remaining",
        counters,
        flush=True,
    )
    return sorted(due)


if __name__ == "__main__":
    for n in map(int, sys.argv[1:] or (18, 19)):
        table = checked(n)
        with s["Mark"]() as mark:
            cases = remaining(n, table, mark)
            count = sum(prod(i + 1 for h, i in row) for row in cases)
            print(n, "direct total", len(cases), count)
