"""Replay disjoint per-geometry rows after the family-wide price checks."""

from collections import Counter
from hashlib import sha256
import gzip
import json
from pathlib import Path
from runpy import run_path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from first import ROOT, unpack, report
from hinges import required, powers, evaluate
from adjusted import Signed, hybrid
from direct import checker

PAIRED = {"060c1d01": 27502, "01010301060a1d01": 40740}


def rows(path, pins):
    compressed = path.read_bytes()
    assert sha256(compressed).hexdigest() == pins[path.name]
    return json.loads(gzip.decompress(compressed))


def family(k, pins):
    wanted = set(required(k))
    assert len(wanted) == len(required(k))
    counts = Counter()
    floors = {}
    log = {}

    def accept(z, method, g, value):
        assert z in wanted and value > 0, (method, k, g, z, value)
        wanted.remove(z)
        counts[method, g] += 1
        if value < floors.get((method, g), 10**12):
            floors[method, g] = value
            log[method, g] = z

    fees = sorted(p for p in pins if p.startswith(f"fees{k}-"))
    if fees:
        with checker() as dr:
            prior = None
            for name in fees:
                entries = rows(ROOT / name, pins)
                for off in range(0, len(entries), 64):
                    batch = entries[off : off + 64]
                    g = batch[0][1]
                    assert all(n == g for key, n, W in batch)
                    if g != prior:
                        dr.start(k, g, powers(k), {})
                        prior = g
                    tasks = [
                        (unpack(bytes.fromhex(key)), [10000 * x for x in W])
                        for key, n, W in batch
                    ]
                    for (z, w), v in zip(tasks, dr.batch(tasks), strict=True):
                        accept(z, "individual", g, v)
                report("checked", name, len(entries))
    with hybrid() as eng:
        for name in sorted(p for p in pins if p.startswith(f"hinges{k}-")):
            entries = rows(ROOT / name, pins)
            for key, g, *item in entries:
                z = unpack(bytes.fromhex(key))
                accept(z, "full", g, evaluate(eng, k, z, item, g))
            report("checked", name, len(entries))
    paths = sorted(p for p in pins if p.startswith(f"vertical{k}-"))
    if paths:
        with Signed() as eng:
            for name in paths:
                for key, g, intervals, wu, eu, W, E, *special in rows(
                    ROOT / name, pins
                ):
                    z = unpack(bytes.fromhex(key))
                    assert wu > 0 and eu > 0 and len(special) <= 1
                    T = special[0] if special else powers(k)
                    data = [
                        z,
                        160,
                        intervals,
                        [wu * w for w in W],
                        T,
                        [
                            [a, i, h, *(x * eu for x in values)]
                            for a, i, h, *values in E
                        ],
                    ]
                    accept(z, "vertical", g, eng.four(data, g))
    if k == 11:
        joint = run_path(str(ROOT.parent / "mixed_pairs.py"))
        for key, floor in PAIRED.items():
            g, _, _ = joint["read"](key)
            margin = joint["cost"](key) - joint["TARGET"]
            value = margin * 10**9 // 1
            assert value >= floor
            accept(unpack(bytes.fromhex(key)), "paired", g, value)
    for stage, count in sorted(counts.items()):
        print(k, *stage, count, floors[stage], log[stage], flush=True)
    report("pending", k, len(wanted))
    assert not wanted


if __name__ == "__main__":
    pins = {
        name: h
        for h, name in map(
            str.split, (ROOT / "certificates.sha256").read_text().splitlines()
        )
    }
    for name, h in pins.items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == h
    for k in map(int, sys.argv[1:] or (11, 12, 13, 14, 15, 22)):
        family(k, pins)
    report("complete")
