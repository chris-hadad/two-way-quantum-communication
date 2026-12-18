"""Replay exact mixed-tuple coverage. The input groups can be checked separately."""

import argparse
from gzip import decompress
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path
import json

if not __debug__:
    raise SystemExit("Assertions required")
ROOT = Path(__file__).resolve().parent
cover = run_path(str(ROOT / "cover.py"))
field, forms, screen = (cover[k] for k in ("field", "forms", "screen"))
COUNTS = {
    16: {"10": 19707, "11": 52379, "20": 2220, "21": 2032},
    17: {"10": 15184, "11": 27665, "20": 3084},
}


class Direct(forms["Direct"]):
    def start(self, n, grid, profile):
        if self.n:
            self.send([0])
        self.n, self.f = n, 160
        self.send([n, grid])
        for m in range(3):
            for row in field["scalar"](n, m, self.f, grid):
                self.send(row)
        if profile is None:
            self.send([0])
        else:
            self.send([1, 6000000, len(profile)])
            for code, a in profile:
                self.send([code, a * 5000])


def adaptive(name, directory=ROOT):
    raw = (directory / name).read_bytes()
    assert sha256(raw).hexdigest() == cover["PINS"][name], name
    for line in decompress(raw).splitlines()[1:-1]:
        yield json.loads(line.removesuffix(b","))


def shape(z):
    return tuple(map(tuple, z))


def schedules(n, kind):
    profile = cover["read"](f"fees{kind}-{n}.json")
    special = {}
    for g, z, *details in adaptive(f"adapt{kind}-{n}.json.gz"):
        key = shape(z)
        assert key not in special
        special[key] = g, details
    return profile, special


def cases(n, kind, mark):
    m, b = map(int, kind)
    pending = cover["remaining"](n, m, b, mark)
    assert len(pending) == COUNTS[n][kind], (kind, len(pending))
    return sorted(pending)


def replay(n, kind, mark, ordinary, part, segment):
    profile, exceptions = schedules(n, kind)
    raw = cases(n, kind, mark)
    assert exceptions.keys() <= set(raw)
    if segment is not None:
        raw = raw[segment::8]
    counts = [0, 0, 0]
    floors = [10**9] * 3
    states = 0
    for i, grid in enumerate((48, 96)):
        if part not in ("all", "rank" if not i else "cuts"):
            continue
        ordinary.start(n, grid, None if i else profile)
        jobs = []
        for z in raw:
            if z not in exceptions:
                if not i:
                    jobs.append((z, 0))
            elif i and exceptions[z][0] == grid:
                (W,) = exceptions[z][1]
                jobs.append((z, [x * 10000 for x in W]))
        for offset in range(0, len(jobs), 250):
            values = ordinary.batch(jobs[offset : offset + 250])
            counts[i] += len(values)
            floors[i] = min(floors[i], min(values))
            assert min(values) >= 5000, (n, kind, grid, offset, min(values))
        del jobs
    if part in ("all", "fields"):
        for z in raw:
            if z not in exceptions:
                continue
            grid, data = exceptions[z]
            if grid == 96:
                continue
            assert data[0] == 160 and grid > 96
            states += prod(v + 1 for a, v in z)
            low = field["four"]([z, *data], grid)
            counts[2] += 1
            floors[2] = min(floors[2], low)
            assert low >= 5000, (z, low)
    if part == "all":
        assert sum(counts) == len(raw)
    print(
        n,
        "class",
        kind,
        "segment",
        segment,
        "scheduled",
        len(raw),
        "rank, cuts, fields",
        counts,
        "minimum billionths",
        [x if c else None for x, c in zip(floors, counts, strict=True)],
        "field cells",
        states,
        flush=True,
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("length", type=int, choices=(16, 17))
    parser.add_argument(
        "part",
        nargs="?",
        default="all",
        choices=("all", "base", "direct", "rank", "cuts", "fields"),
    )
    parser.add_argument("--kind", choices=("10", "11", "20", "21"))
    parser.add_argument("--segment", choices=range(8), type=int)
    args = parser.parse_args()
    n = args.length
    if args.kind:
        assert args.kind in COUNTS[n]
    if args.segment is not None:
        assert args.kind is not None
    if args.part in ("base", "all"):
        assert not args.kind
        cover["singles"](n)
        cover["first_prices"](n)
    if args.part != "base":
        with screen["Mark"]() as mark, Direct() as ordinary:
            for kind in [args.kind] if args.kind else COUNTS[n]:
                replay(
                    n,
                    kind,
                    mark,
                    ordinary,
                    "all" if args.part == "direct" else args.part,
                    args.segment,
                )
            print(
                "Placements before rebates",
                mark.count,
                "ordinary cases, cells, distinct",
                ordinary.count,
                ordinary.states,
                ordinary.distinct,
            )


if __name__ == "__main__":
    main()
