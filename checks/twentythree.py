"""Verify the continuous projection comparison at 23. Include the mixed-shape companion."""

import argparse
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations_with_replacement, product
import json
from math import prod
from pathlib import Path
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
geometry = run_path(str(HERE / "coincidence.py"))
scalar = run_path(str(HERE / "affine_refunds.py"))
UNIT = 10**8
N = 23
LAM = F(945, 1000)
PIN = "a8f1193ee3fe963beb48023171287358b40fbec474d0294884b632ba93073117"
SINGLE = 845000
GUARD = 5000


def build(executable, n=N):
    assert n in (22, 23)
    options = ["-DCHECK_22"] if n == 22 else []
    subprocess.run(["clang++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror", *options,
                    str(HERE / "linear_prices.cpp"), "-o", str(executable)], check=True)


def prices():
    content = (HERE / "fees23.json").read_bytes()
    if sha256(content).hexdigest() != PIN:
        raise ValueError("Changed 23-flag price schedule")
    return json.loads(content)


def knots(f, grid, n=N, lam=LAM):
    assert scalar["D"] == 100 * UNIT
    raw = scalar["rows"](n, lam, F(f, 1000), grid)
    assert len(raw) == n + 1 and all(len(row) == grid + 1 for row in raw)
    return [[(x + 99) // 100 for x in row] for row in raw]


def packed(rows, profiles):
    result = [str(len(rows[0]) - 1)]
    result.extend(" ".join(map(str, row)) for row in rows)
    result.append(str(len(profiles)))
    for profile in profiles:
        fees = dict(zip(combinations_with_replacement(range(12, 16), 2), profile, strict=True))
        result.append(" ".join(str(fees.get(pair, 0) * (UNIT // 1000))
                               for pair in combinations_with_replacement(range(len(rows)), 2)))
    return result


def positions(counts):
    # Mixed-radix storage with the FIRST count changing fastest.
    for u in product(*(range(x + 1) for x in reversed(counts))):
        yield u[::-1]


def move_origin(z, values, bit):
    """Swap vertex one with the vertex specified by bit 1, 2 or 4."""
    assert len(z) in (4, 8) and bit in (0, 1, 2, 4) and bit < len(z)
    if bit == 0:
        return z, -1, values
    mapping = [j ^ (len(z) - 1 - bit) if j & bit else j for j in range(len(z))]
    assert all(mapping[mapping[i]] == i for i in range(len(z)))
    other = tuple(z[j] for j in mapping)
    fees = dict(zip(positions(z), values, strict=True))
    shifted = []
    for u in positions(other):
        origin = tuple(z[i] - u[j] if i & bit else u[j] for i, j in enumerate(mapping))
        shifted.append(fees[origin])
    return other, -1, tuple(shifted)


def batch(executable, labels, f, grid, profiles, requests, n=N, lam=LAM):
    uses = {}
    for name, counts, profile, values in requests:
        assert name not in uses and sum(counts) == n and min(counts) >= 0
        assert len(counts) == 2**(labels - 1)
        if profile >= 0:
            assert profile < len(profiles) and not values
            uses[name] = [(geometry["recenter"](counts, labels, j), profile, ())
                          for j in range(labels)]
        else:
            assert profile == -1 and len(values) == prod(x + 1 for x in counts)
            uses[name] = [move_origin(counts, values, bit) for bit in (0, 1, 2, 4)[:labels]]
    keys = sorted({item for items in uses.values() for item in items})
    lines = packed(knots(f, grid, n, lam), profiles)
    lines.append(str(len(keys)))
    for z, code, values in keys:
        lines.append(" ".join(map(str, (labels, *z, code, *values))))
    result = subprocess.run([str(executable)], input="\n".join(lines) + "\n",
                            check=True, stdout=subprocess.PIPE, text=True)
    totals = {}
    nodes = rows = 0
    for key, line in zip(keys, result.stdout.splitlines(), strict=True):
        amount, paid, states, computed = map(int, line.split())
        assert 0 < computed <= states <= prod(x + 1 for x in key[0])
        assert 0 <= min(amount, paid) <= max(amount, paid) <= 2**n * UNIT // 5
        totals[key] = amount, paid
        nodes += states
        rows += computed

    answers = {}
    goal = labels * (f * 1000 - 781 * n) * (UNIT // (4 * 10**6)) * 2**n
    for name, roots in uses.items():
        assert len({totals[v][1] for v in roots}) == 1
        amount = totals[roots[0]][1] + sum(totals[v][0] for v in roots)
        answers[name] = (goal - amount) * 10 // 2**n
    print("Labels, fee, grid, requests, vertices, states, distinct rows",
          labels, f, grid, len(uses), len(keys), nodes, rows, flush=True)
    return answers


def face_bounds(data, executable):
    cells, thresholds = [], {}
    for a, b, c, index, margin in data["faces"]:
        t = a, b, c
        assert t not in thresholds
        thresholds[t] = margin
        cells.append((t, geometry["triples"](N, t), index, ()))
    assert set(thresholds) == set(geometry["quartet"]["triangles"](N))
    if executable:
        proved = batch(executable, 3, 73, 160, data["profiles"], cells)
        assert all(proved[key] >= v for key, v in thresholds.items())
    return thresholds


def uncovered(faces):
    remaining = set()
    least = 10**10
    total = easy = 0
    for ds in geometry["opposite_pairs"](N):
        total += 1
        values = [faces[t] for t in geometry["faces"](ds)]
        margin = max(max(values) - SINGLE, sum(values) // 3)
        if margin > GUARD:
            least = min(least, margin)
            easy += 1
        else:
            remaining.update(geometry["quadruples"](N, ds))
    print("Faces, distances, covered by faces, remaining types, floor in billionths",
          len(faces), total, easy, len(remaining), least, flush=True)
    assert (len(faces), total, len(remaining)) == (514, 63624, 7031)
    return remaining


def tasks(data, remaining):
    choice = {}
    for *initial, grid, index in data["overrides"]:
        z = tuple(initial)
        assert z not in choice and 0 <= index < len(data["profiles"])
        choice[z] = 73, grid, index, ()
    for *initial, fee, grid, values in data["direct"]:
        z = tuple(initial)
        assert z not in choice and len(values) == prod(x + 1 for x in z)
        choice[z] = fee, grid, -1, tuple(values)
    assert choice.keys() <= remaining and len(choice) == 448 + 138
    groups = defaultdict(list)
    for z in sorted(remaining):
        fee, grid, index, values = choice.get(z, (73, 48, 0, ()))
        groups[fee, grid].append((z, z, index, values))
    return groups


def verify(executable):
    data = prices()
    remaining = uncovered(face_bounds(data, executable))
    groups = tasks(data, remaining)
    if not executable:
        print("Coverage only, numerical claims not checked")
        return
    margins = {}
    for (fee, grid), jobs in sorted(groups.items()):
        margins.update(batch(executable, 4, fee, grid, data["profiles"], jobs))
    assert margins.keys() == remaining and min(margins.values()) > GUARD
    print("Least direct margin in billionths", min(margins.values()), min(margins, key=margins.get))
    print("All balanced cases passed at 23")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--engine", type=Path, help="Previously compiled and verified linear_prices.cpp")
    group.add_argument("--cover", action="store_true", help="Check schedule coverage only")
    options = parser.parse_args()
    if options.cover or options.engine:
        verify(options.engine.resolve() if options.engine else None)
    else:
        with TemporaryDirectory() as directory:
            binary = Path(directory) / "prices"
            build(binary)
            verify(binary)
