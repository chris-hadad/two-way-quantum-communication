"""Replay the mixed part at 15, including the exception schedules."""

import argparse
from array import array
from hashlib import sha256
import json
import zlib
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Assertions required")
HERE = Path(__file__).resolve().parent
base = run_path(str(HERE / "basic.py"))
c = base["c"]
s = base["s"]
signed = base["signed"]
held = run_path(str(HERE.parent / "shortmixed/held.py"))
PINS = {
    "refine11.z": "57492b5a7f8d326f0b995e2d9086a1468ed59501aa05f9e71f692fc712839f41",
    "refine21.z": "c706d36dc5008c417713b093dd921b65f64475e40ea01eaa45012d57b4774d10",
    "refine10.z": "1cffa387bf5d04d30631267cca2648813e59a72d5a80f54143a3f249a2b42b9f",
    "refine20.z": "6ee4482d687b4231ce2fbbb497867a151d789b8c18f6b889c896f7d5505e6c7a",
    "refine30.z": "e06aac30555cdfa1658bd252df15ef9e5ff65afb260089db2990321868196c5c",
}


def mask(z):
    slots = [i for i, (code, size) in enumerate(z) if code & 16]
    live = max(slots, key=lambda i: z[i][1])
    return [0, 0, 0, sum(1 << i for i in slots if i != live)]


def schedule(m, b):
    """Read the two canonical JSON arrays one record at a time."""
    name = f"refine{m}{b}.z"
    raw = (HERE / name).read_bytes()
    assert sha256(raw).hexdigest() == PINS[name]
    data = zlib.decompress(raw).decode("ascii")
    decoder = json.JSONDecoder()
    assert data[:2] == "[["
    pos = 2
    for block in range(2):
        if block:
            assert data[pos : pos + 3] == "],["
            pos += 3
        if data[pos] == "]":
            continue
        while True:
            value, pos = decoder.raw_decode(data, pos)
            yield block, value
            if data[pos] == "]":
                break
            assert data[pos] == ","
            pos += 1
    assert data[pos:] == "]]"


def prices():
    out = {}
    for m, b, g, P in base["read"]("profiles.json"):
        assert (m, b) not in out
        table = {int(k): v for k, v in P.items()}
        assert (
            len(table) == len(P)
            and min(table.values()) >= 0
            and max(table.values()) <= 20000000
        )
        out[m, b] = (g, table)
    assert out.keys() == base["COUNTS"].keys()
    return out


def certified(dr, engine, edge, m, b, rows, profile):
    g, P = profile
    fixed = {}
    marked = set()
    margins = []

    def checked(z, score):
        assert score >= 5000, (m, b, z, score)
        margins.append(score)

    for block, record in schedule(m, b):
        if not block:
            z, W = record
            key = tuple(map(tuple, z))
            assert key not in fixed and all(
                type(x) is int and 0 <= x <= 2000 for x in W
            )
            fixed[key] = array("H", W)
        else:
            grid, data = record
            key = tuple(map(tuple, data[0]))
            assert key not in fixed and key not in marked
            marked.add(key)
            checked(key, edge.four(data, grid))
    assert fixed.keys() | marked <= set(rows)
    ordinary = [z for z in rows if z not in fixed and z not in marked]
    print(
        m,
        b,
        "edge rows and minimum",
        len(marked),
        min(margins, default=None),
        flush=True,
    )
    for custom in (True, False):
        group = list(fixed) if custom else ordinary
        grid = (108 if m == 3 else 96) if custom else g
        if m != 3:
            dr.start(15, 160, grid, [] if custom else [(6000000, P)])

        def prices_for(z):
            if custom:
                return [x * 10000 for x in fixed[z]]
            if m == 3:
                return [P.get(k, 6000000) for k in c["profile_keys"](z)]
            return 0

        for start in range(0, len(group), 200):
            cases = group[start : start + 200]
            tasks = [(z, prices_for(z)) for z in cases]
            if m == 3:
                for z, W in tasks:
                    checked(z, held["evaluate"](engine, z, 160, grid, mask(z), W))
            else:
                for z, cost in zip(cases, dr.batch(tasks), strict=True):
                    checked(z, cost)
        print(
            m,
            b,
            "custom" if custom else "profile",
            len(group),
            "grid",
            grid,
            "minimum so far",
            min(margins),
            flush=True,
        )
    assert len(margins) == len(rows)
    return min(margins)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family", choices=["11", "21", "10", "20", "30"])
    args = parser.parse_args()
    groups = base["shapes"]()
    profiles = prices()
    results = {}
    with (
        c["Direct"]() as dr,
        base["mixed"]["Engine"]() as cr,
        signed["Signed"]() as edge,
    ):
        for (m, b), rows in groups.items():
            if args.family and args.family != f"{m}{b}":
                continue
            results[m, b] = certified(dr, cr, edge, m, b, rows, profiles[m, b])
        print(
            "Ordinary rows, states, distinct and held orders, states",
            dr.count,
            dr.states,
            dr.distinct,
            cr.orderings,
            cr.cells,
        )
    print("Direct savings in billionths", results, flush=True)


if __name__ == "__main__":
    main()
