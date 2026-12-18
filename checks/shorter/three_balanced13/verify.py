"""Replay the three-balanced part at 13 flags, with one or more singleton cuts."""

import argparse
from base64 import b64decode
from hashlib import sha256
import json
import zlib
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("Assertions required")
HERE = Path(__file__).resolve().parent
ranks = run_path(str(HERE / "ranks.py"))
prices = run_path(str(HERE / "prices.py"))
basic = prices["basic"]
prior = basic["prior"]
c = basic["c"]
PINS = {
    "edges.json": "23dccb3674fcb2fc47b264d448504562db686aea9ba3adb0b7d9a3bebb7aac06",
    "initial.json": "541fa23752a0c68bb735fae9bc8778a7feefebfa9a27a40ca46045479e9dc7d7",
    "fees.json": "ff0039c8926d356dc17132e7067e4faeb2d9b3fe3f37b7c750a0b246910e6e71",
    "fine.z": "432f200ecf1ef94d07ba4b4accdf17febdd962eec561161978a714fd6c850cf3",
}


def blob(name):
    data = (HERE / name).read_bytes()
    assert sha256(data).hexdigest() == PINS[name], name
    return data


def add_manifest(name):
    data = json.loads(blob(name))
    assert not PINS.keys() & data.keys()
    PINS.update(data)


def payload(name):
    return json.loads(zlib.decompress(blob(name)))


def hinge(z, w, codes):
    raw = iter(b64decode(codes, validate=True))
    E = []
    for label in range(4):
        for i, v in enumerate(c["states"](c["dims"](z))):
            if sum(v) < 4:
                continue
            for h, count in enumerate(v):
                if count:
                    slope = next(raw) - 64
                    if slope:
                        E.append(
                            [
                                label,
                                i,
                                h,
                                *[125000 * slope * max(0, j - 5) for j in range(9)],
                            ]
                        )
    assert next(raw, None) is None
    return [z, 160, 8, [100000 * x for x in w], [], E]


def exception(z):
    key = tuple(map(tuple, z))
    assert sum(v for h, v in key) == 13
    return key


def special(pending):
    paired = run_path(str(HERE.parent / "paired_orders.py"))
    name = "pair13_mixed.json"
    data = (HERE.parent / name).read_bytes()
    digest, z, _ = paired["TABLE"][name]
    assert sha256(data).hexdigest() == digest
    row = json.loads(data)
    assert row["types"] == z == [[6, 12], [21, 1]]
    pending.remove(basic["normalize"](z))
    v = paired["price"](row, 136)
    assert v >= paired["Fraction"](10158, 10**6)
    g, row = payload("fine.z")
    assert row[1] == 160 and g == 4096
    pending.remove(exception(row[0]))
    fine = prices["field"]["four"](row, g, multiplier=960)
    assert fine >= 3000
    print(
        "Paired price in trillionths, fine saving in billionths",
        v * 10**12 // 1,
        fine,
        flush=True,
    )
    return fine


def direct_group(m, cases, dr, eng, limit=None):
    pending = set(cases)
    low = 10**9
    if m == 1:
        low = special(pending)
    fixed, hinges = payload(f"fees{m}.z")
    if fixed:
        dr.start(96, [])
    for start in range(0, len(fixed), 120):
        tasks = []
        for z, w in fixed[start : start + 120]:
            pending.remove(exception(z))
            assert all(type(x) is int for x in w)
            tasks.append((z, [v * 10000 for v in w]))
        for task, score in zip(tasks, dr.batch(tasks), strict=True):
            assert score >= 5000, (task[0], score)
            low = min(low, score)
    for z, w, coefficients in hinges:
        pending.remove(exception(z))
        value = eng.value(hinge(z, w, coefficients), 96, True)
        assert value >= 5000, (z, value)
        low = min(value, low)
    print(
        m,
        "explicit fees, signed hinges",
        len(fixed),
        len(hinges),
        "minimum so far",
        low,
        flush=True,
    )
    marked = (
        payload("edges1a.z") + payload("edges1b.z")
        if m == 1
        else payload(f"edges{m}.z")
        if m <= 5
        else []
    )
    for g, row in marked:
        pending.remove(exception(row[0]))
        value = eng.value(row, g)
        assert value >= 5000, (row[0], value)
        low = min(value, low)
    g, table = payload(f"profile{m}.z")
    dr.start(g, [(6000000, {int(k): v for k, v in table.items()})])
    ordinary = sorted(pending)
    if limit:
        ordinary = ordinary[:: max(1, len(ordinary) // limit)]
    for start in range(0, len(ordinary), 300):
        batch = ordinary[start : start + 300]
        for z, value in zip(batch, dr.batch([(z, 0) for z in batch]), strict=True):
            assert value >= 5000, (z, value)
            low = min(low, value)
    print(
        m,
        "marked, profile rows checked, profile rows due, minimum",
        len(marked),
        len(ordinary),
        len(pending),
        low,
        flush=True,
    )
    return low


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--singletons", type=int, choices=range(1, 14), nargs="+")
    args = parser.parse_args()
    for name in ("initial.json", "fees.json", "edges.json"):
        add_manifest(name)
    faces = basic["verified"]()
    other = ranks["read"]()
    with TemporaryDirectory() as d:
        path = Path(d)
        ranks["command"](path / "rank")
        for kind in ["direct13", "charged13"]:
            prices["build"](kind, path / kind)
        with (
            basic["s"]["Mark"]() as mark,
            prices["Direct"](path / "direct13") as dr,
            prices["Charged"](path / "charged13") as eng,
        ):
            answers = {}
            for m in args.singletons or range(1, 14):
                rows = basic["remaining"](faces, mark, m)
                if m in other:
                    rows = ranks["charge"](m, rows, *other[m], path / "rank")
                if m == 13:
                    assert not rows
                else:
                    answers[m] = direct_group(m, rows, dr, eng)
            print("Direct margins in billionths", answers)
            print(
                "Ordinary roles, states, distinct, charged tuples",
                4 * dr.count,
                dr.states,
                dr.distinct,
                eng.count,
            )


if __name__ == "__main__":
    main()
