"""Replay a one-balanced group or the full cover at length 13."""

import argparse
import json
from gzip import decompress
from hashlib import sha256
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Assertions required")
ROOT = Path(__file__).resolve().parent
direct = run_path(str(ROOT / "direct.py"))
screen = direct["screen"]
charges = screen["prices"]
vertical = run_path(str(ROOT / "vertical.py"))
HASHES = json.loads((ROOT / "digests.json").read_bytes())
LIMIT = 5000


def read(name, directory=ROOT):
    data = (directory / name).read_bytes()
    assert sha256(data).hexdigest() == HASHES[name], name
    return json.loads(decompress(data) if name.endswith("gz") else data)


def layout(raw):
    return tuple(map(tuple, raw))


def check_prices():
    charges["singles"]()
    own, marked = charges["schedules"]()
    for key, floor in screen["COSTS"].items():
        assert own[key] >= floor
    for w, floor in screen["FIRST"].items():
        if w:
            assert own[1, 7, 7, w] >= floor
    given = {(m, d, b): v for m, d, b, v in read("marked.json")}
    assert given.keys() == marked.keys()
    for k, x in given.items():
        assert marked[k] >= x
    print("Rank and marked prices", len(own), len(given), flush=True)


def coverage(m, expected):
    marked = {(m0, d, b): v for m0, d, b, v in read("marked.json")}
    pending, counts = screen["remaining"](m, marked)
    assert counts == (
        {
            "placements": 28977668,
            "low": 41064,
            "first": 13444,
            "rank": 13444,
            "direct": 853,
        }
        if m == 2
        else {
            "placements": 8525200,
            "low": 373866,
            "first": 373866,
            "rank": 122564,
            "direct": 61975,
        }
    )
    assert pending == expected
    print(m, "placements and remaining counts", dict(counts), flush=True)


def encode(z):
    return [list(pair) for pair in z]


def keys(m):
    rows = read(f"placements{m}.json.gz")
    result = [layout(row) for row in rows]
    assert len(set(result)) == len(rows) == (853 if m == 2 else 61975)
    for z in result:
        assert tuple(sorted(z)) == z and sum(n for a, n in z) == 13
        assert all(0 <= a < 128 and not a & 32 and n >= 1 for a, n in z)
        assert [sum(n for a, n in z if a & u) for u in (64, 8, 16)] == [1, 1, m]
    return sorted(result)


def ordinary_two():
    records = read("ordinary2.json.gz")
    jobs = [(layout(z), [w * 10000 for w in row]) for z, row in records]
    assert len(jobs) == len(set(z for z, _ in jobs)) == 477
    return jobs


def ranks(m, selected, fields):
    with direct["Direct"]() as verifier:
        if m == 2:
            assert set(z for z, _ in ordinary_two()) | fields == set(keys(m))
            verifier.start(2, 96, [])
            chosen = set(selected)
            jobs = [(z, w) for z, w in ordinary_two() if z in chosen]
            values = direct["batch"](verifier, jobs)
            assert all(s >= LIMIT for s in values)
            print(
                "M2 ordinary count and least saving",
                len(values),
                min(values, default=None),
            )
        else:
            powers, _, table = read("profiles.json.gz")
            work = [z for z in selected if z not in fields]
            second = read("alternate.json.gz")
            passes = [
                (48, table, 9000),
                (96, table, 9000),
                (192, table, 7500),
                (192, second, 7500),
            ]
            for grid, fees, floor in passes:
                if not work:
                    break
                verifier.start(1, grid, powers, fees)
                pending = []
                minimum = None
                for i in range(0, len(work), 128):
                    block = work[i : i + 128]
                    values = verifier.batch([(z, 0) for z in block])
                    for z, value in zip(block, values, strict=True):
                        if value < floor:
                            pending.append(z)
                        else:
                            minimum = value if minimum is None else min(value, minimum)
                print(
                    grid,
                    "alternate" if fees is second else "first",
                    "trials, left, least saving",
                    len(work),
                    len(pending),
                    minimum,
                    flush=True,
                )
                work = pending
            assert not work, (len(work), work[:5])
        print(
            "Count, cells, distinct",
            verifier.count,
            verifier.states,
            verifier.distinct,
            flush=True,
        )


def edge_rows(m):
    for name in sorted(HASHES):
        if name.startswith(f"field{m}-"):
            data = (ROOT / name).read_bytes()
            assert sha256(data).hexdigest() == HASHES[name]
            for line in decompress(data).splitlines():
                yield json.loads(line)


def edges(m, selected, full, want):
    powers = read("profiles.json.gz")[m - 1]
    minimum = None
    done = set()
    domain = set(selected)
    with vertical["Signed"]() as checker:
        for grid, raw, samples, row, links, unit in edge_rows(m):
            z = layout(raw)
            if z not in domain:
                assert not full
                continue
            assert z in want and z not in done
            W = [v * unit for v in row]
            E = [e[:3] + [v * unit for v in e[3:]] for e in links]
            score = checker.four([z, 160, samples, W, powers, E], grid)
            assert score >= LIMIT, (m, z, grid, score)
            minimum = score if minimum is None else min(minimum, score)
            done.add(z)
        if m == 1:
            for grid, raw, fee, samples, W, terms, E in read("last.json.gz"):
                z = layout(raw)
                if z not in domain:
                    assert not full
                    continue
                assert fee == 160 and z in want and z not in done
                score = checker.four([z, fee, samples, W, terms, E], grid)
                assert score >= LIMIT
                minimum = score if minimum is None else min(minimum, score)
                done.add(z)
    assert done == want & domain
    print(m, "vertical count and least saving", len(done), minimum, flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "part",
        nargs="?",
        default="all",
        choices=("all", "prices", "screen", "rank", "edges"),
    )
    parser.add_argument("--last", choices=(1, 2), type=int)
    parser.add_argument("--segment", choices=range(16), type=int)
    args = parser.parse_args()
    if args.segment is not None:
        assert args.last and args.part in ("rank", "edges")
    if args.part in ("all", "prices"):
        check_prices()
    if args.part != "prices":
        for m in [args.last] if args.last else [2, 1]:
            raw = keys(m)
            if args.part in ("all", "screen"):
                coverage(m, set(raw))
            if args.part == "screen":
                continue
            fields = {layout(r) for r in read(f"vertical-keys{m}.json.gz")}
            assert fields <= set(raw)
            if m == 2:
                ordinary = {z for z, _ in ordinary_two()}
                assert (
                    len(fields) == 376
                    and not fields & ordinary
                    and fields | ordinary == set(raw)
                )
            selected = raw if args.segment is None else raw[args.segment :: 16]
            if args.part in ("all", "rank"):
                ranks(m, selected, fields)
            if args.part in ("all", "edges"):
                edges(m, selected, args.segment is None, fields)


if __name__ == "__main__":
    main()
