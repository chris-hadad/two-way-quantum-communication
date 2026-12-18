"""Thirteen flags, two balanced candidates, exact first comparisons and coverage."""

from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("assertions required")

ROOT = Path(__file__).resolve().parent
PARENT = ROOT.parent
N = 13
FIELD = run_path(str(PARENT / "mixed13cover/charges.py"))
S = run_path(str(PARENT / "shortmixed/screen.py"))
BASE = FIELD["base"]
BANK = 8711750
assert BANK == (45000 - 13 * 781) * 250
LOW = (
    -1763686,
    124006,
    1197487,
    2370878,
    2386254,
    2711785,
    3293155,
    3319579,
    3596824,
    3897508,
    3403715,
    4137672,
    3814772,
    4712393,
)


def report(*args):
    print(*args, flush=True)


def types(b):
    """Counts relative to B0. Class labels encode B1, M, and M's singleton."""
    for d in range(N + 1):
        for a in range(b + 1):
            k = d - a
            if not 0 <= k <= N - b:
                continue
            for i, j, u, v in product(
                range(b - a + 1), range(a + 1), range(N - b - k + 1), range(k + 1)
            ):
                if (v, j) > (k - v, a - j):
                    continue
                key = (d, a, i, j, u, v)
                sizes = (N - b - k - u, u, k - v, v, b - a - i, i, a - j, j)
                yield (
                    key,
                    tuple(
                        (tag, h)
                        for tag, h in zip((0, 2, 1, 3, 8, 10, 9, 11), sizes)
                        if h
                    ),
                )


def key1(raw):
    if len(raw) == 1:
        return raw[0]
    d, a, b, u, v = raw
    return d, a, b * (1 - a), b * a, u, v


def decode(z, e, index):
    tags = []
    for m in (0, 1):
        for (tag, c), w in zip(z, e, strict=True):
            size = w if m else c - w
            index, r = divmod(index, size + 1)
            if r < size:
                tags.append((tag + 16 * m, size - r))
            if r:
                tags.append((tag + 16 * m + 4, r))
    assert not index
    return tuple(sorted(tags))


def signature(shape, which):
    bit, flag = (2, 8) if which == 2 else (4, 16)
    d = a = i = j = u = v = 0
    for tag, c in shape:
        opposite = tag & 1
        d += opposite * c
        if tag & flag:
            a += opposite * c
            if tag & bit:
                if opposite:
                    j += c
                else:
                    i += c
        elif tag & bit:
            if opposite:
                v += c
            else:
                u += c
    v, j = min((v, j), (d - a - v, a - j))
    return d, a, i, j, u, v


def pack(z):
    return bytes(x for pair in z for x in pair)


def unpack(blob):
    return tuple(zip(blob[::2], blob[1::2], strict=True))


def flip(z, data, who):
    return tuple(
        (c - a if (tag * 2 >> who) & 1 else a)
        for (tag, c), a in zip(z, data, strict=True)
    )


def verify_prices(path):
    got = FIELD["singles"]()
    assert all(got[i] >= LOW[i] for i in range(14))
    assert LOW[0] * 2 + LOW[1] + min(LOW[8:]) > 0
    assert LOW[0] * 2 + LOW[2] + min(LOW[3:]) > 0
    Q = read(path)
    pairs = {d: ((0, 13 - d), (1, d)) for d in range(14)}
    expected = pairs | dict(types(1))
    assert expected.keys() == Q.keys()
    minima = {}
    with BASE["Engine"]() as e, BASE["Engine"]() as h:
        for obj, m in ((e, 0), (h, 1)):
            obj.start(13, m, 45, 160, multiplier=960)
        for key, z in expected.items():
            score, w = Q[key]
            dims = [k for tag, k in z]
            nodes = list(BASE["states"](dims))
            lookup = dict(zip(nodes, w, strict=True))
            vertices = 2 if type(key) is int else 3
            paid = None
            total = 0
            for who in range(vertices):
                fees = [lookup[flip(z, x, who)] for x in nodes]
                v, b = (e if who < 2 else h).order(dims, fees)
                if paid is None:
                    paid = b
                assert paid == b
                total += v
            assert score == BANK * vertices - (10 * (total + paid) + 8191) // 8192
            minima[vertices] = min(score, minima.get(vertices, score))
        report("certified", len(expected), "least", minima, "states", e.cells + h.cells)


def read(path):
    raw = path.read_bytes()
    if path.suffix == ".gz":
        assert (
            sha256(raw).hexdigest()
            == "42897f9dabaf3406dcb13bf3900ea5f43bc3ab8e8309034f7b7af6405980b807"
        )
    rows = json.loads(gzip.decompress(raw) if path.suffix == ".gz" else raw)
    q = {key1(k): (s, w) for s, k, w in rows}
    assert (
        len(q) == len(rows) == 973
        and q.keys() == set(range(14)) | dict(types(1)).keys()
    )
    return q


def triple(prices, b, key):
    d = key[0]
    best = max(2 * LOW[0], prices[d][0]) + LOW[b]
    if b == 1:
        best = max(best, prices[key][0])
    return best


@cache
def lower(m):
    return S["low"](N, m, 45)


def lows(z, b):
    dims = tuple(c for _, c in z)
    L, M = lower(0), lower(b)
    for x in S["states"](dims):
        q = max(sum(x), sum(flip(z, x, 1)))
        y = flip(z, x, 2)
        j = sum(a for (tag, c), a in zip(z, y) if tag & 8)
        yield min(L[q], M[(sum(y) - j) * (b + 1) + j])


def volume(z, m):
    """Coefficient formula independent of subset and center-order loops."""
    acc = [1] + [0] * m
    for tag, h in z:
        acc = [
            sum((h + 1 - j) * (1 + j) * acc[i - j] for j in range(min(h, i) + 1))
            for i in range(m + 1)
        ]
    return acc[m]


def test():
    for b in (1, 2):
        seen = set()
        for k, z in types(b):
            assert sum(h for tag, h in z) == 13 and len(z) <= 6
            assert k == signature(z, 2) and k not in seen
            seen.add(k)
        print("signatures", b, len(seen), flush=True)
    z = ((0, 3), (2, 3), (1, 3), (3, 3), (9, 1))
    dims = [c for _, c in z]
    selected = 0
    with S["Mark"]() as solver:
        for m in (1, 2, 3, 6):
            count = 0
            for e, arr in solver.score(dims, m, list(lows(z, 1)), lower(m)):
                count += len(arr)
                for i in (0, len(arr) // 2, len(arr) - 1):
                    shape = decode(z, e, i)
                    assert signature(shape, 2) == signature(z, 2)
                    if selected % 12 == 0:
                        assert literal(shape) == arr[i]
                    selected += 1
            assert count == volume(z, m)
    report("tested", selected)


def literal(shape):
    tags = [a for a, c in shape for _ in range(c)]
    assert len(tags) == 13
    cols = []
    for s, mask in enumerate((0, 0, 8, 16)):
        center = sum(1 << i for i, tag in enumerate(tags) if tag * 2 >> s & 1)
        marks = sum(1 << i for i, tag in enumerate(tags) if tag & mask)
        m = marks.bit_count()
        L = lower(m)
        cols.append(
            [
                L[
                    ((x ^ center) & ~marks).bit_count() * (m + 1)
                    + ((x ^ center) & marks).bit_count()
                ]
                for x in range(8192)
            ]
        )
    return sum(map(min, zip(*cols)))


def screen(prices, b, m, solver, keep=None):
    stats = Counter()
    for key, z in types(b):
        score = triple(prices, b, key) + LOW[m]
        if score > 0:
            stats["closed"] += 1
            continue
        stats["test"] += 1
        dims = [c for tag, c in z]
        count = 0
        for e, arr in solver.score(dims, m, list(lows(z, b)), lower(m)):
            count += len(arr)
            need = (-score * 8192) // 10
            for i, rebate in enumerate(arr):
                if rebate > need:
                    continue
                if b == m:
                    shape = decode(z, e, i)
                    other = signature(shape, 3)
                    if (
                        other < key
                        or triple(prices, b, other) + LOW[b] + rebate * 10 // 8192 > 0
                    ):
                        stats["also"] += 1
                        continue
                stats["pending"] += 1
                stats["zero"] += int(rebate == 0)
                if keep is not None:
                    keep(key, z, e, i, score, rebate)
        assert count == volume(z, m)
        stats["tested placements"] += count
    report((b, m), dict(stats))
    return stats


def all_screens(prices):
    with S["Mark"]() as solver:
        for b, m in [(1, j) for j in range(1, 8)] + [(2, 2)]:
            screen(prices, b, m, solver)


def groups(prices, b, m, solver):
    packed = {}

    def keep(key, z, e, i, gap, rebate):
        if key not in packed:
            packed[key] = (z, {})
        packed[key][1].setdefault(e, []).append(i)

    stats = screen(prices, b, m, solver, keep)
    assert (
        sum(len(ids) for z, items in packed.values() for ids in items.values())
        == stats["pending"]
    )
    return [(key, z, list(items.items())) for key, (z, items) in packed.items()]


if __name__ == "__main__":
    name = ROOT / "prices.json.gz"
    if sys.argv[1:] == ["controls"]:
        test()
    else:
        verify_prices(name)
        all_screens(read(name))
