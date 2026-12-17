"""Check four first answers at 24 flags. Python standard library and C++17."""

import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
calc = run_path(str(HERE / "coincidence.py"))
quartet = calc["quartet"]
three = calc["three"]
D, scale = quartet["D"], 10**9
n, lam = 24, F(968, 1000)
UNIT = D * 2**n
GAP = F(781 * n, 10**6)
SINGLE, OTHER = -1300000, 1540000  # savings in billionths
PIN = "48f2b55cf25b4d6d23b85c363a6859ad9ac18f62aad70c74976c3a550d495276"


def read():
    data = (HERE / "fees24.json").read_bytes()
    if sha256(data).hexdigest() != PIN:
        raise ValueError("Changed price schedule")
    return json.loads(data)


def pairs(data, compute):
    schedules, grids = {}, {}
    for milli in (80, 90):
        f = F(milli, 1000)
        goal = (f - GAP) / 4
        bound, fees = {}, {}
        for d, grid, saving, *prices in data["pairs" + str(milli)]:
            assert 0 <= d <= n and d not in bound
            keys = [(i, j) for i, j in combinations_with_replacement(range(13, 17), 2)
                    if (i + j - d) % 2 == 0]
            assert min(prices) >= 0 and grid in (2048, 8192)
            table = {(x, y): v * (D // 1000) for (a, b), v in zip(keys, prices, strict=True)
                     for x, y in ((a, b), (b, a))}
            fees[d] = table
            bound[d] = 2 * saving * 1000
            if compute:
                if (f, grid) not in grids:
                    grids[f, grid] = three["rows"](n, lam, f, grid)
                amount = three["pair"]["centers"](n, d, grids[f, grid], table)
                assert (goal * UNIT - amount) * 10**6 >= saving * UNIT
        schedules[milli] = bound, fees
    assert set(schedules[80][0]) == set(range(n + 1))
    if compute:
        print("Verified pair rows", *(len(t[0]) for t in schedules.values()), flush=True)
    return schedules


def face_bounds(data, executable):
    claims = {}
    for grid in (512, 1536):
        requests = []
        for a, b, c, g, p, saving in data["triangles"]:
            assert g in (512, 1536)
            if g != grid:
                continue
            t = (a, b, c)
            assert t not in claims and a <= b <= c
            claims[t] = 1000 * saving
            requests.append((t, calc["triples"](n, t), p))
        if executable:
            got = calc["evaluate"](executable, n, lam, F(80, 1000), 3, grid,
                                   data["profiles"], requests)
            assert all(v >= claims[t] for t, v in got.items())
    return claims


def face_savings(schedules, direct):
    edge, fees = schedules[80]
    face = {}
    for t in quartet["triangles"](n):
        rebate = quartet["least"](n, t, fees) * scale // UNIT
        separate = max(edge[d] for d in t) + SINGLE
        shared = (sum(edge[d] for d in t) + rebate) // 2
        face[t] = max(shared, separate, direct.get(t, separate))
    assert direct.keys() <= face.keys()
    return face


def joint_savings(schedules, face, ds):
    a = schedules[80][0]
    b = schedules[90][0]
    values = [face[t] for t in calc["faces"](ds)]
    bounds = [max(values) + SINGLE, sum(values) // 3]
    for edge in (a, b):
        for i in range(3):
            u, v = ds[i], ds[i + 3]
            if u in edge and v in edge:
                bounds.append(edge[u] + edge[v])
    return max(bounds)


def cover(schedules, direct):
    face = face_savings(schedules, direct)
    mixed = min(2 * (OTHER + SINGLE), min(face.values()) + OTHER)
    assert mixed > 0
    count = easy = 0
    best = 10**12
    pending = set()
    for ds in calc["opposite_pairs"](n):
        count += 1
        slack = joint_savings(schedules, face, ds)
        if slack > 0:
            easy += 1
            best = min(best, slack)
        else:
            pending.update(calc["quadruples"](n, ds))
    print("Distance arrays, elementary covers and remaining coordinate types",
          count, easy, len(pending), flush=True)
    print("Mixed and elementary full margins in billionths", mixed, best)
    assert (len(face), count, len(pending)) == (575, 79819, 639)
    return pending


def arrays(data, executable):
    requests = {}
    for *counts, index in data["arrays"]:
        z = tuple(counts)
        assert z not in requests and len(z) == 8 and sum(z) == n and min(z) >= 0
        requests[z] = index
    if executable:
        tasks = [(z, z, p) for z, p in requests.items()]
        got = calc["evaluate"](executable, n, lam, F(80, 1000), 4, 256, data["profiles"], tasks)
        lowest = min(got, key=got.get)
        print("Least direct margin in billionths, type", got[lowest], lowest, flush=True)
        assert got[lowest] > 0
    return set(requests)


def verify(executable, only=None):
    data = read()
    schedules = pairs(data, only in (None, "pairs"))
    direct = face_bounds(data, executable if only in (None, "faces") else None)
    pending = cover(schedules, direct)
    assert pending == arrays(data, executable if only in (None, "arrays") else None)
    if only:
        print("Partial check only", only)
    else:
        print("All pair, face and four-center checks passed at 24")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path, help="Previously compiled and verified cube.cpp")
    parser.add_argument("--only", choices=("pairs", "faces", "arrays", "cover"))
    args = parser.parse_args()
    if args.engine or args.only in ("pairs", "cover"):
        verify(args.engine.resolve() if args.engine else None, args.only)
    else:
        with TemporaryDirectory() as directory:
            engine = Path(directory) / "cube"
            calc["build"](engine)
            verify(engine, args.only)
