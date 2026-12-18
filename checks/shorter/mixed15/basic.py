"""Fifteen flags, all mixed geometries under the ordered four-answer law."""

from pathlib import Path
from runpy import run_path
from hashlib import sha256
from math import prod
import json
import zlib

if not __debug__:
    raise SystemExit("Assertions required")
HERE = Path(__file__).resolve().parent
prior = run_path(str(HERE.parent / "shortmixed/basic.py"))
c, s = prior["c"], prior["s"]
mixed = s["mix"]
signed = run_path(str(HERE / "signed.py"))
powers = run_path(str(HERE.parent / "mixed/powers.py"))
fields = signed["fields"]
N = 15
FEE = 48
SAVINGS = (-1520, 590, 1960, 2785, 3430)
PINS = {
    "base.json": "6b969e571f81813c1186d02653770cfb265b477f40cbef258796dc8af411fa30",
    "profiles.json": "f7e73d068ee140f505d3e5669620e14726942f44d8a9c152f83e5e20da85e7e1",
}


def read(name, pins=PINS):
    data = (HERE / name).read_bytes()
    assert sha256(data).hexdigest() == pins[name]
    return json.loads(zlib.decompress(data) if name.endswith(".z") else data)


def margin(k, cost):
    # Cost in 1e-8 nats summed over all orientations
    return (FEE * 1000 - 781 * N) * 250 * k - (-(-cost * 10 // 2**N))


def single(e, terms, plain):
    assert len(terms) == 5 and len(plain) == 3
    scores = []
    for m in range(N + 1):
        if 1 <= m <= 5:
            score = fields["single"](
                N, m, *terms[m - 1], multiplier=960, f=48, grid=1024
            )
        elif 6 <= m <= 8:
            score = margin(1, powers["estimate"](N, m, FEE, 640, plain[m - 6]))
        else:
            e.start(N, m, FEE, 112 if m else 1024)
            value, paid = e.order([N - m, m], [0] * ((N - m + 1) * (m + 1)))
            assert paid == 0
            score = margin(1, value)
        assert score >= 1000 * SAVINGS[min(m, 4)], (m, score)
        scores.append(score)
    b, x, y, z, u = SAVINGS
    assert min(b + 3 * x, 2 * b + 2 * y, 2 * b + x + z) >= 10
    print("Single savings in billionths", scores, flush=True)


def measured(engines, z, signs, W, saving):
    assert len(W) == prod(v + 1 for v in z)
    total = 0
    common = None
    for engine, sign in zip(engines, signs, strict=True):
        val, p = engine.order(z, [W[i] for i in prior["reverse"](z, sign)])
        if common is None:
            common = p
        assert common == p
        total += val
    assert margin(len(signs), total + common) >= saving * 1000 - 500, (z, signs, saving)


def canonical(key):
    d, a, b, u, v = key
    v, b = min((v, b), (d - a - v, b ^ a))
    return d, a, b, u, v


def checked():
    terms, plain, pairs, triples, faces, extra = read("base.json")
    bb = {}
    bbm = {}
    bbb = {}
    with mixed["Engine"]() as e, mixed["Engine"]() as h:
        single(e, terms, plain)
        e.start(N, 0, FEE, 144)
        h.start(N, 1, FEE, 144)
        for value, d, W in pairs:
            assert d not in bb and 0 <= d <= N
            bb[d] = value
            measured([e, e], (N - d, d), [(0, 0), (0, 1)], W, value)
        assert len(bb) == N + 1
        needed = {
            key
            for key, z in s["all_two"](N)
            if canonical(key) == key and bb[key[0]] + 2 * SAVINGS[1] < 20
        }
        for value, k, W in triples:
            key = tuple(k)
            needed.remove(key)
            bbm[key] = value
            d, a, b, u, v = k
            measured(
                [e, e, h],
                c["first_two"](key, N),
                [(0, 0, 0, 0, 0), (0, 0, 1, 1, a), (0, 1, 0, 1, b)],
                W,
                value,
            )
        assert not needed
        signs = [(0, 0, 0, 0), (0, 1, 0, 1), (0, 0, 1, 1)]
        for value, k, W in faces:
            key = tuple(k)
            assert key not in bbb
            bbb[key] = value
            measured([e] * 3, s["face"](N, *key), signs, W, value)
        assert bbb.keys() == {k for k, z in s["all_three"](N)}
        better = bbb.copy()
        e.start(N, 0, FEE, 480)
        for value, k, W in extra:
            key = tuple(k)
            assert value > better[key]
            measured([e] * 3, s["face"](N, *key), signs, W, value)
            better[key] = value
        assert min(better.values()) + SAVINGS[4] >= 12
        print(
            "Pairs, mixed triples, balanced triples, refinements",
            len(bb),
            len(bbm),
            len(bbb),
            len(extra),
            "orders, active, cells",
            e.orderings + h.orderings,
            e.active + h.active,
            e.cells + h.cells,
            flush=True,
        )
    return bb, bbm, bbb


def placements(m, b, screen, tables):
    bb, bbm, bbb = tables
    keep = set()
    rows = bbm if b else bbb
    for key, value in rows.items():
        score = max(value, bb[key[0]] + SAVINGS[1]) if b else value
        if score + SAVINGS[m] >= 12:
            continue
        if b:
            z = c["first_two"](key, N)
            current = s["low_two"](z, key[1], key[2], FEE)
        else:
            z = s["face"](N, *key)
            current = s["low_three"](z, FEE)
        for e, vals in screen.score(z, m, current, s["low"](N, m, FEE)):
            for i, amt in enumerate(vals):
                bonus = amt // (100 * 2**N)
                if score + SAVINGS[m] + bonus >= 12:
                    continue
                if b and m == 1:
                    alt = canonical(prior["alternative"](key, e, c["decode"](z, e, i)))
                    if alt < key or bbm[alt] + SAVINGS[m] + bonus >= 12:
                        continue
                row = c["shape"](N, key, e, i)
                assert row not in keep
                keep.add(row)
    return sorted(keep)


COUNTS = {(1, 1): 41830, (2, 1): 25297, (1, 0): 18352, (2, 0): 6285, (3, 0): 2194}


def shapes():
    tables = checked()
    result = {}
    with s["Mark"]() as screen:
        for pair, want in COUNTS.items():
            before = screen.count
            result[pair] = placements(*pair, screen, tables)
            assert len(result[pair]) == want
            cells = sum(prod(v + 1 for h, v in z) for z in result[pair])
            print(
                "Family, screened, remaining, cells",
                pair,
                screen.count - before,
                want,
                cells,
                flush=True,
            )
        print(
            "Marking calls, splits, all placements",
            screen.calls,
            screen.jobs,
            screen.count,
            flush=True,
        )
    return result


if __name__ == "__main__":
    result = shapes()
    print("Total due", sum(map(len, result.values())))
