"""Verify the three-balanced part at 21. The input groups can be checked separately."""

import argparse
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from math import prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Assertions required")
ROOT = Path(__file__).resolve().parent
single = run_path(str(ROOT / "singles.py"))
Engine, states, D, BANK, C = (single[k] for k in ("Engine", "states", "D", "BANK", "C"))
PIN = {
    "faces": "ae14e235f28b3dc5c7ea3581c383f8b2bfa599c0d66728a5578bf1f324d64b14",
    "direct": "fe080c154f5a7eea238b848ea6db578eda04aeb0dbd6ba963bb3c9014efd3528",
    "schedule": "b36827ba0de72032955979f2ac248643b94f96668b3d9fe063018ee9727290d1",
    "powerfees": "f34a961159d079eb08a6db8e5eb843233c7ba252708266ba2bd99db20578b39e",
    "explicit": "b1bc52227febf4ec66dd7894c66d162f451b0cb1816001a1da34c319122db9d6",
}
UNIT = BANK // 10**6
assert UNIT * 10**6 == BANK
SIGNS = ((0, 0, 0, 0), (0, 1, 0, 1), (0, 0, 1, 1))


def load(name, directory=ROOT):
    data = (directory / (name + ".json")).read_bytes()
    assert sha256(data).hexdigest() == PIN[name], name
    return json.loads(data)


def sizes(face):
    a, b, c = face
    s = (a + b + c) // 2
    assert 0 <= a <= b <= c <= s <= 21 and 2 * s == a + b + c
    return (21 - s, s - b, s - a, s - c)


def placements(face):
    dims = sizes(face)
    for exc, v in enumerate(dims):
        if v:
            for rev in states([d - (j == exc) for j, d in enumerate(dims)]):
                for b in (0, 1):
                    yield (face, exc, rev, b)


def geometry(key):
    face, exc, rev, b = key
    dims = sizes(face)
    left = tuple(
        d - r - (i == exc) for i, (d, r) in enumerate(zip(dims, rev, strict=True))
    )
    assert min(left + rev) >= 0 and min(dims[exc], 1) == 1 and b in (0, 1)
    return left + rev + (1,)


def reindex(dims, flips):
    """Origin change in the whole count box. First dimension varies fastest."""
    ix = [0]
    for d, f in zip(dims, flips, strict=True):
        if d:
            order = range(d, -1, -1) if f else range(d + 1)
            stride = len(ix)
            ix = [v + stride * k for k in order for v in ix]
    return ix


def charge(engines, dims, signs, W):
    """All orientations of the fee must have the same fair total."""
    assert len(W) == prod(d + 1 for d in dims)
    payment = None
    total = 0
    for e, mask in zip(engines, signs, strict=True):
        value, paid = e.order(dims, [W[i] for i in reindex(dims, mask)])
        if payment is None:
            payment = paid
        assert paid == payment
        total += value
    return total + payment, payment


def fourth(key, W):
    """Pull back the three-center price to the singleton candidate."""
    face, exc, rev, b = key
    dims = geometry(key)
    stride = [1]
    for d in sizes(face)[:3]:
        stride.append(stride[-1] * (d + 1))
    start = b * stride[exc] + sum(x * y for x, y in zip(rev, stride, strict=True))
    ix = [start]
    offsets = stride + [-v for v in stride] + [(1 - 2 * b) * stride[exc]]
    for d, step in zip(dims, offsets, strict=True):
        if d:
            ix = [z + k * step for k in range(d + 1) for z in ix]
    assert min(ix) >= 0 and max(ix) < len(W)
    return dims, [W[i] for i in ix]


def signs4(exc, b):
    return tuple(x + x + (x[exc],) for x in SIGNS) + ((0, 0, 0, 0, 1, 1, 1, 1, b),)


def pooled(dims, exc, b, table):
    out = []
    for v in states(dims):
        z = [v[i] + v[i + 4] + (v[8] if i == exc else 0) for i in range(4)]
        u = [dims[i] + dims[i + 4] + (i == exc) - 2 * z[i] for i in range(4)]
        k = sum(z)
        ranks = sorted(
            min(16, max(10, a)) for a in (k, k + u[1] + u[3], k + u[2] + u[3])
        )
        t = sum(v[:4]) + sum(dims[4:8]) - sum(v[4:8])
        out.append(table.get((*ranks, v[8] ^ b, min(15, t)), 6000000))
    return out


def key(row):
    face, exc, rev, b = row
    return tuple(face), exc, tuple(rev), b


def data():
    faces = {}
    for a, b, c, score, W in load("faces"):
        face = a, b, c
        assert face not in faces and len(W) == prod(d + 1 for d in sizes(face))
        faces[face] = score, W
    possible = {
        (a, b, c)
        for a, b, c in combinations_with_replacement(range(22), 3)
        if c <= a + b and a + b + c <= 42 and (a + b + c) % 2 == 0
    }
    assert len(faces) == 406 and faces.keys() == possible
    marked = [face for face, (score, _) in faces.items() if score < -965]
    assert len(marked) == 47
    assert (
        min(score for face, (score, _) in faces.items() if face not in marked) == -949
    )
    direct = {key(row) for row in load("direct")}
    valid = {p for face in marked for p in placements(face)}
    assert len(valid) == 46018 and len(direct) == 3254 and direct <= valid
    return faces, marked, direct


def groups():
    """Verify powers and every three-candidate price."""
    faces, marked, _ = data()
    powers = run_path(str(ROOT / "powers.py"))
    checked = {}
    for m, row in load("powerfees"):
        assert m not in checked
        v = powers["estimate"](21, m, 61, 480 if m == 2 else 120, row)
        checked[m] = 1000 * (C - v) // UNIT
    assert set(checked) == {2, 3, 4} and min(checked.values()) >= 2050000
    print("M2 through M4, savings in billionths", checked)
    with Engine() as e:
        e.start(21, 0, 61, 144)
        least = 10**12
        for face, (score, W) in faces.items():
            v, _ = charge([e] * 3, sizes(face), SIGNS, W)
            assert 2 * (3 * C - v) >= (2 * score - 1) * UNIT
            least = min(least, 1000 * (3 * C - v) // UNIT)
        assert least >= -1935000
        print(len(faces), "faces, minimum saving in billionths", least)
        print(
            "Maximum excess in the unmarked set, millionths",
            -min(s for face, (s, _) in faces.items() if face not in marked),
        )
        print(e.orderings, "orderings", e.active, "active cells", e.cells, "cells")


def common(group):
    """Use the three-center fee on the fourth candidate too."""
    faces, marked, direct = data()
    with Engine() as e:
        e.start(21, 1, 61, 50)
        single["apply"](e, 14, single["F"](3, 5), {11: 1630, 12: 1225}, 1)
        least = BANK
        for j, face in enumerate(marked):
            if group is not None and j % 8 != group:
                continue
            score, W = faces[face]
            for p in placements(face):
                if p in direct:
                    continue
                dims, fees = fourth(p, W)
                value, _ = e.order(dims, fees)
                low = C - value + score * UNIT - UNIT // 2
                assert low >= 18 * UNIT
                least = min(low, least)
        if group is None:
            assert e.orderings == 46018 - 3254
        assert e.orderings
        print(
            "Common payment group",
            group,
            "minimum saving in billionths",
            1000 * least // UNIT,
        )
        print(e.orderings, "orderings", e.active, "active cells", e.cells, "cells")


def individual():
    """Use one higher clipping level for the entire tuple."""
    _, _, direct = data()
    table = {tuple(row[:-1]): row[-1] for row in load("schedule")}
    overrides = {key(row[:4]): row[4] for row in load("explicit")}
    assert len(overrides) == 725 and len(table) == 1005 and overrides.keys() <= direct
    with Engine() as e, Engine() as h:
        for grid in [40, 80]:
            e.start(21, 0, 140, grid)
            h.start(21, 1, 140, grid)
            least = BANK
            count = 0
            for p in sorted(direct):
                if (grid == 80) != (p in overrides):
                    continue
                dims = geometry(p)
                face, exc, rev, b = p
                W = (
                    [v * 10000 for v in overrides[p]]
                    if grid == 80
                    else pooled(dims, exc, b, table)
                )
                cost, _ = charge((e, e, e, h), dims, signs4(exc, b), W)
                low = (140000 - 21 * 781) * UNIT - cost
                assert low >= 18 * UNIT
                least = min(least, low)
                count += 1
            print(
                "Direct grid",
                grid,
                "count",
                count,
                "minimum saving in billionths",
                1000 * least // UNIT,
            )
        assert h.orderings == len(direct)
        print(
            e.orderings + h.orderings,
            "orderings",
            e.active + h.active,
            "active cells",
            e.cells + h.cells,
            "cells",
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "part", nargs="?", default="all", choices=["all", "groups", "common", "direct"]
    )
    parser.add_argument("--group", type=int, choices=range(8))
    args = parser.parse_args()
    assert args.group is None or args.part == "common"
    if args.part in ("all", "groups"):
        groups()
    if args.part in ("all", "direct"):
        individual()
    if args.part in ("all", "common"):
        common(args.group)


if __name__ == "__main__":
    main()
