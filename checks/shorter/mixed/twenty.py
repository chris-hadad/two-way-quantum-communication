"""Length 20 with at least one singleton. Run python3 -IBS twenty.py."""

import argparse
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Assertions required")

ROOT = Path(__file__).resolve().parent
v = run_path(str(ROOT / "verify.py"))
two = run_path(str(ROOT / "double.py"))
Engine, charge, key, signs4, pooled = (
    v[k] for k in ("Engine", "charge", "key", "signs4", "pooled")
)
BANK = v["BANK"] // 2
UNIT = BANK // 10**6
C = (70000 - 20 * 781) * UNIT // 4
assert UNIT * 10**6 == BANK and C * 4 == (70000 - 20 * 781) * UNIT

PIN = {
    "power": "4259cea2510eb4b61b445fb2c710bd2bc896ec62f32b1b7f2ffeabab515fc6ab",
    "faces": "db9e85aade11acb36a98bec699c008456921b9133ce47db2f77463770e5c2a2e",
    "pairs": "4667e581eb6d8666c101a84ceea5b07913290bf22e584359b237a137d47a67d3",
    "triangles": "317e418279c83e48578f413c018afb0e03e27c5d75d87f2bfca72868e4896ec6",
    "double": "56536c5cfb71ed7b92a518d2846bc5cddb38ae3957187c11943082de7484844a",
    "direct": "855c5b62bf6fb6d0e54a2f07424a27348273b4840386cd0d1d8629a2cf590d2c",
    "schedule": "2b2360f8c473a25af46788f138a510e3290e0087447abea371a7b8c5c0419165",
    "explicit": "76a009dd9ccd35d5a8223e71c1dea73c1475271d2792df5e6c30460b783ed647",
}


def load(name, directory=ROOT):
    data = (directory / (name + "20.json")).read_bytes()
    assert sha256(data).hexdigest() == PIN[name], name
    return json.loads(data)


def report(e, h=None):
    engines = [e] if h is None else [e, h]
    print(
        "Orderings, active and total cells",
        *(
            sum(getattr(x, k) for x in engines)
            for k in ("orderings", "active", "cells")
        ),
    )


def singles():
    powers = run_path(str(ROOT / "powers.py"))
    floors = {}
    for m, prices in load("power"):
        G = (0, 1536, 1024, 192, 192)[m]
        floors[m] = C - powers["estimate"](20, m, 70, G, prices)
    assert set(floors) == {1, 2, 3, 4}
    with Engine() as e:
        for m in [0, *range(5, 21)]:
            e.start(20, m, 70, 40 if m else 240)
            score, _ = e.order([20 - m, m], [0] * ((m + 1) * (21 - m)))
            floors[m] = C - score
        report(e)
    print(
        "Single savings in billionths", *(1000 * floors[i] // UNIT for i in range(21))
    )
    assert floors[0] >= -1710 * UNIT and floors[1] >= 1125 * UNIT
    assert min(floors[m] for m in range(2, 21)) >= 2740 * UNIT


def pair_cover():
    pairs = dict(load("pairs"))
    assert set(pairs) == set(range(17))
    passing = {tuple(q): W for q, W in load("triangles")}
    all_cases = {q for d in range(17, 21) for q in two["singles"](d)}
    assert len(all_cases) == 294 and len(passing) == 286 and passing.keys() <= all_cases
    missed = all_cases - passing.keys()
    rows = {
        (tuple(dims), tuple(map(tuple, extra))): W for dims, extra, W in load("double")
    }
    assert len(rows) == 104 and set(two["shapes"](missed)) == rows.keys()
    with Engine() as e, Engine() as h:
        e.start(20, 0, 70, 160)
        h.start(20, 1, 70, 160)
        low = BANK
        for d, W in pairs.items():
            total, _ = charge([e, e], (20 - d, d), [(0, 0), (0, 1)], W)
            low = min(low, 2 * C - total)
        assert low >= -2200 * UNIT
        print("Least pair saving in billionths", 1000 * low // UNIT)
        low = BANK
        for (d, a, b, u, y), W in passing.items():
            k = d - a
            dims = (19 - k - u, u, k - y, y, 1)
            signs = ((0, 0, 0, 0, 0), (0, 0, 1, 1, a), (0, 1, 0, 1, b))
            total, _ = charge([e, e, h], dims, signs, W)
            low = min(low, 3 * C - total)
        assert low >= -1092 * UNIT
        print("Least triangle saving in billionths", 1000 * low // UNIT)
        e.start(20, 0, 140, 80)
        h.start(20, 1, 140, 80)
        low = BANK
        for (dims, extra), W in rows.items():
            total, payment = 0, None
            for i, (signs, order) in enumerate(two["orientations"](dims, extra)):
                changed = [dims[j] for j in order]
                indices = two["mapping"](dims, signs, order)
                assert len(W) == len(indices)
                score, paid = (e if i < 2 else h).order(
                    changed, [W[j] * 10000 for j in indices]
                )
                if payment is None:
                    payment = paid
                assert paid == payment
                total += score
            low = min(low, (140000 - 20 * 781) * UNIT - total - payment)
        assert low > 20 * UNIT
        print(
            "Least direct saving for two singletons in billionths", 1000 * low // UNIT
        )
        report(e, h)


def sizes(face):
    a, b, c = face
    s = (a + b + c) // 2
    assert 0 <= a <= b <= c <= s <= 20 and 2 * s == a + b + c
    return 20 - s, s - b, s - a, s - c


def geometry(p):
    face, exc, rev, _ = p
    return (
        tuple(
            d - r - (i == exc)
            for i, (d, r) in enumerate(zip(sizes(face), rev, strict=True))
        )
        + rev
        + (1,)
    )


def data():
    faces = {(a, b, c): (score, W) for a, b, c, score, W in load("faces")}
    assert len(faces) == 358
    assert set(faces) == {
        (a, b, c)
        for a, b, c in combinations_with_replacement(range(21), 3)
        if c <= a + b and a + b + c <= 40 and (a + b + c) % 2 == 0
    }
    marked = [face for face, (score, _) in faces.items() if score < -1100]
    valid = set()
    for face in marked:
        for exc, n in enumerate(sizes(face)):
            if n:
                ordinary = tuple(d - (i == exc) for i, d in enumerate(sizes(face)))
                for rev in v["states"](ordinary):
                    for b in range(2):
                        valid.add((face, exc, rev, b))
    direct = {key(row) for row in load("direct")}
    assert (
        len(marked) == 18
        and len(valid) == 10320
        and len(direct) == 1831
        and direct <= valid
    )
    return faces, valid - direct, direct


def faces():
    table, remaining, _ = data()
    with Engine() as e:
        e.start(20, 0, 70, 144)
        low = BANK
        for face, (score, W) in table.items():
            cost, _ = charge([e] * 3, sizes(face), v["SIGNS"], W)
            assert (3 * C - cost) * 2 >= (2 * score - 1) * UNIT
            low = min(low, 3 * C - cost)
        assert low >= -2560 * UNIT
        print("Least face saving in billionths", 1000 * low // UNIT)
        e.start(20, 1, 70, 50)
        v["single"]["apply"](
            e, 14, v["single"]["F"](3, 5), {10: 1450, 11: 2000, 12: 1000}, 1
        )
        low = BANK
        for p in sorted(remaining):
            face, exc, rev, b = p
            score, W = table[face]
            dims = geometry(p)
            stride = [1]
            for d in sizes(face)[:3]:
                stride.append(stride[-1] * (d + 1))
            base = (
                sum(r * q for r, q in zip(rev, stride, strict=True)) + b * stride[exc]
            )
            ix = [base]
            for d, step in zip(
                dims,
                stride + [-s for s in stride] + [(1 - 2 * b) * stride[exc]],
                strict=True,
            ):
                if d:
                    ix = [h + j * step for j in range(d + 1) for h in ix]
            assert min(ix) >= 0 and max(ix) < len(W)
            value, _ = e.order(dims, [W[i] for i in ix])
            low = min(low, C - value + score * UNIT - UNIT // 2)
        assert low >= 20 * UNIT
        print("Least common-fee saving in billionths", 1000 * low // UNIT)
        report(e)


def direct():
    _, _, keys = data()
    table = {tuple(row[:-1]): row[-1] for row in load("schedule")}
    overrides = {key(row[:4]): row[4] for row in load("explicit")}
    assert len(table) == 790 and len(overrides) == 720 and overrides.keys() <= keys
    with Engine() as e, Engine() as h:
        for grid in [40, 80]:
            e.start(20, 0, 140, grid)
            h.start(20, 1, 140, grid)
            low = BANK
            for p in sorted(keys):
                if (grid == 80) != (p in overrides):
                    continue
                _, exc, _, b = p
                dims = geometry(p)
                W = (
                    [v * 10000 for v in overrides[p]]
                    if grid == 80
                    else pooled(dims, exc, b, table)
                )
                cost, _ = charge((e, e, e, h), dims, signs4(exc, b), W)
                low = min(low, (140000 - 20 * 781) * UNIT - cost)
            assert low > 20 * UNIT
            print("Least direct saving in billionths at", grid, 1000 * low // UNIT)
        assert h.orderings == len(keys)
        report(e, h)


def main():
    parts = {"singles": singles, "pairs": pair_cover, "faces": faces, "direct": direct}
    parser = argparse.ArgumentParser()
    parser.add_argument("part", nargs="?", default="all", choices=["all", *parts])
    part = parser.parse_args().part
    for name, fn in parts.items():
        if part in ("all", name):
            fn()


if __name__ == "__main__":
    main()
