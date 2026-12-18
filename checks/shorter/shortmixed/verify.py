"""Check low-volume and direct mixed calculations with one common multiplier."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
from collections import defaultdict

if not __debug__:
    raise SystemExit("Assertions required")
HERE = Path(__file__).resolve().parent
base = run_path(str(HERE / "basic.py"))
c, s = base["c"], base["s"]
held = run_path(str(HERE / "held.py"))
marked = run_path(str(HERE / "marked.py"))
PINS = {
    "overrides19": "643b2fb9f2ac7e6c5b44fe074631cceb98189439e748cd846bdb3d0b0f175fda",
    "overrides18": "26c2f5039b3534277e4af4506f0e29d906c2b7515d29e2322fef93a99ebd114b",
    "profiles18": "88a94183dadaf384359ba1c434dd990fd544f1fa8699029cfe9388ddf503ef71",
    "profiles19": "68eac4a6991d8b4dd7c97cf85bbc7e368ab407b8c6791c85c8afef54f52b65bf",
}


def read(name):
    raw = (HERE / (name + ".json")).read_bytes()
    assert sha256(raw).hexdigest() == PINS[name]
    return json.loads(raw)


def kind(z):
    m = sum(v for t, v in z if t & 16)
    k = sum(v for t, v in z if t & 8)
    return {(1, 1): 0, (0, 1): 1, (0, 2): 2, (1, 2): 3}[k, m]


def proofs(n):
    profiles = []
    for g, rows in read(f"profiles{n}"):
        rates = {int(k): v for k, v in rows.items()}
        assert len(rates) == len(rows) and 2 <= g <= 512
        profiles.append((g, (0, rates)))
    assert len(profiles) == 3
    explicit = {}
    records, prices = read(f"overrides{n}")
    for shape, g, mask, w in records:
        key = tuple(map(tuple, shape))
        assert key not in explicit and 2 <= g <= 512
        assert len(mask) in (0, 4) and all(type(v) is int and 0 <= v <= 2000 for v in w)
        explicit[key] = (g, mask, [v * 10000 for v in w])
    edge = {}
    for shape, K, G, W, fields in prices:
        key = tuple(map(tuple, shape))
        assert key not in explicit and key not in edge
        edge[key] = (K, G, W, fields)
    return profiles, explicit, edge


def replay(n, cases, part=None):
    prices, explicit, edge = proofs(n)
    assert edge.keys() <= set(cases)
    assert explicit.keys() <= set(cases)
    selected = cases if part is None else [z for z in cases if kind(z) == part]
    ordinary = defaultdict(list)
    fixed = []
    minima = []
    for z in selected:
        j = kind(z)
        if z in edge:
            value = marked["evaluate"](z, *edge[z])
            assert value >= 4000, (z, value)
            print(n, "marked edges", z, "margin", value, flush=True)
            minima.append(value)
        elif z in explicit:
            g, mask, fees = explicit[z]
            if mask:
                fixed.append((z, g, mask, fees))
            else:
                ordinary[-1, g].append((z, fees))
        else:
            assert j < 3
            ordinary[j, prices[j][0]].append((z, 0))
    with c["Direct"]() as dr, s["mix"]["Engine"]() as engine:
        for z, g, mask, w in fixed:
            value = held["evaluate"](engine, z, 160, g, mask, w)
            assert value >= 4000, (z, value)
            minima.append(value)
        print(
            n,
            "held",
            len(fixed),
            "minimum",
            min(minima, default=None),
            "orderings and states",
            engine.orderings,
            engine.cells,
            flush=True,
        )
        for (j, g), rows in sorted(ordinary.items()):
            profile = [prices[j][1]] if j >= 0 else []
            second = []
            count = 0
            low = 10**9
            for grid in (g, 76):
                if not rows:
                    break
                dr.start(n, 160, grid, profile)
                for begin in range(0, len(rows), 200):
                    segment = rows[begin : begin + 200]
                    for task, value in zip(segment, dr.batch(segment), strict=True):
                        if value < 4000:
                            assert j >= 0 and grid != 76, (task[0], value)
                            second.append(task)
                        else:
                            count += 1
                            low = min(low, value)
                            minima.append(value)
                print(
                    n,
                    "profile",
                    j,
                    "grid",
                    grid,
                    "processed",
                    len(rows),
                    "passing cumulatively",
                    count,
                    "minimum",
                    low,
                    flush=True,
                )
                rows, second = second, []
        print(
            n, "four-candidate rows, states, distinct", dr.count, dr.states, dr.distinct
        )
    assert len(minima) == len(selected) and min(minima) >= 4000
    print(n, "covered direct", len(selected), "minimum in billionths", min(minima))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int, choices=[18, 19])
    parser.add_argument(
        "--part",
        type=int,
        choices=range(4),
        help="Check a single direct family after redoing the base proof",
    )
    args = parser.parse_args()
    n = args.length
    assert not (n == 19 and args.part == 3)
    with s["Mark"]() as mark:
        cases = base["remaining"](n, base["checked"](n), mark)
    replay(n, cases, args.part)


if __name__ == "__main__":
    main()
