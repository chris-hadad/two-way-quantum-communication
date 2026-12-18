"""Check each retained fourteen-copy mixed configuration in its stated units."""

import argparse
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import charged
from base import (
    N,
    basic,
    cases,
    costs,
    dispatch,
    executable,
    forms,
    manifest,
    read,
    say,
    scalar_table,
    screen,
)


class Direct(forms["Direct"]):
    def start(self, g, profile=None):
        if self.n:
            self.send([0])
        self.n = N
        self.f = 160
        self.send([N, g])
        for m in range(3):
            for r in scalar_table(m, 160, g):
                self.send(r)
        if profile is None:
            self.send([0])
        else:
            self.send([1, 6000000, len(profile)])
            for key, val in profile.items():
                self.send([int(key), val])


def prices(kind, subset=None):
    pins = manifest()
    template = None
    for name in sorted(pins):
        keys = (subset,) if subset else ("explicit", "hinge", "field", "extra")
        if name.startswith(tuple(k + kind for k in keys)):
            for row in read(name):
                if subset == "explicit" and name.startswith(
                    "explicit" + kind + "-delta"
                ):
                    if template is None:
                        _, raw = read(f"profile{kind}.json.gz")
                        template = {int(k): v for k, v in raw.items()}
                    z, differences = row
                    row = [
                        z,
                        [
                            int(x) + (template.get(key, 6000000) + 5000) // 10000
                            for x, key in zip(
                                differences, forms["profile_keys"](z), strict=True
                            )
                        ],
                    ]
                yield name, row


def shape(z):
    result = tuple(map(tuple, z))
    assert list(result) == sorted(result) and sum(v for c, v in result) == N
    assert len(set(c for c, v in result)) == len(z)
    return result


def hinge(row):
    raw, tick, wunit, tau, W, slopes = row
    z = shape(raw)
    assert tick > 0 and tick % 8 == 0 and wunit > 0 and 0 <= tau < 8
    it = iter(slopes)
    edges = []
    for c in range(4):
        for i, v in enumerate(cases([b for a, b in z])):
            if sum(v) < 5:
                continue
            for h, k in enumerate(v):
                if k:
                    slope = next(it)
                    assert type(slope) is int
                    if slope:
                        edges.append(
                            [
                                c,
                                i,
                                h,
                                *[
                                    max(0, j - tau) * (tick // 8) * slope
                                    for j in range(9)
                                ],
                            ]
                        )
    sentinel = object()
    assert next(it, sentinel) is sentinel
    return [z, 160, 8, [x * wunit for x in W], [], edges]


def prepare():
    raw = read("basic.json.gz")
    pairs = costs(raw[2])
    faces = costs(raw[3])
    mixed = costs(raw[4])
    for key, floor, price in raw[5]:
        faces[tuple(key)] = floor, None
    for floor, key, price in read("triple.json.gz"):
        mixed[tuple(key)] = floor, None
    return pairs, faces, mixed


def partitions(kind, mark, pairs, faces, mixed):
    m, b = map(int, kind)
    universe = set(dispatch(mark, pairs, mixed if b else faces, m, b))
    assert len(universe) == {"10": 23751, "20": 22606, "11": 61168, "21": 25092}[kind]
    claimed = {}
    for name, row in prices(kind):
        z = shape(row[0])
        assert z in universe and z not in claimed, (z, name, claimed.get(z))
        claimed[z] = name
    rank = sorted(universe - set(claimed))
    say(kind, "all ranked", len(rank), "other proofs", len(claimed))
    return rank, claimed


def check_direct(kind, part, rank, engine, sample=False):
    for task in ("rank", "explicit"):
        if part not in (task, "all", "direct"):
            continue
        if task == "rank":
            grid, profile = read(f"profile{kind}.json.gz")
            engine.start(grid, profile)
            if sample:
                rank = rank[:: max(1, len(rank) // 50)]
                say("sample only", kind, len(rank))
            jobs = ((z, 0) for z in rank)
        else:
            engine.start(96)
            jobs = (
                (shape(row[0]), [v * 10000 for v in row[1]])
                for _, row in prices(kind, "explicit")
            )
        floor = 10**10
        count = 0
        while True:
            batch = list(itertools.islice(jobs, 250))
            if not batch:
                break
            values = engine.batch(batch)
            count += len(values)
            floor = min(floor, min(values))
            assert floor >= 5000, (kind, task, min(zip(values, batch))[0])
        say(kind, task, count, "least billionths", floor)


def check_charged(kind, part, engine):
    for task in ("hinge", "field", "extra"):
        if part not in (task, "all", "direct"):
            continue
        floor = 10**10
        count = 0
        for name, row in prices(kind, task):
            if task == "hinge":
                bound = engine.price(hinge(row), 96, full=True)
            else:
                z, G, k, u, w, W, T, E = row
                assert 0 < u and 0 < w
                fields = [[c, i, h, *[v * u for v in q]] for c, i, h, *q in E]
                data = [z, 160, k, [x * w for x in W], T, fields]
                bound = engine.price(data, G, full=task == "extra")
            assert bound >= 5000, (kind, task, row[0], bound)
            floor = min(floor, bound)
            count += 1
        if count:
            say(kind, task, count, "least billionths", floor)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "part",
        nargs="?",
        default="all",
        choices=(
            "base",
            "rank",
            "explicit",
            "hinge",
            "field",
            "extra",
            "direct",
            "all",
        ),
    )
    parser.add_argument("--kind", choices=("10", "20", "11", "21"))
    parser.add_argument("--sample-rank", action="store_true")
    args = parser.parse_args()
    if args.part in ("base", "all"):
        with executable() as exe:
            pairs, faces, mixed = basic(exe)
        with charged.build() as exe, charged.Signed(exe) as engine:
            charged.improve(engine, mixed, True)
    else:
        pairs, faces, mixed = prepare()
    with screen["Mark"]() as mark:
        for kind in [args.kind] if args.kind else ["10", "20", "11", "21"]:
            rank, claimed = partitions(kind, mark, pairs, faces, mixed)
            if args.part in ("all", "rank", "direct", "explicit"):
                with Direct() as engine:
                    check_direct(kind, args.part, rank, engine, args.sample_rank)
                    say(
                        "ordered states",
                        engine.states,
                        "distinct rows",
                        engine.distinct,
                    )
            if args.part in ("all", "hinge", "field", "extra", "direct"):
                with charged.build() as exe, charged.Signed(exe) as engine:
                    check_charged(kind, args.part, engine)


if __name__ == "__main__":
    main()
