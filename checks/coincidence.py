"""Compute joint refund bounds from a table of coordinate counts and cutoffs."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations
from math import prod
from pathlib import Path
from runpy import run_path
import subprocess

if not __debug__:
    raise SystemExit("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
quartet = run_path(str(HERE / "quartet.py"))
three = quartet["three"]
D = quartet["D"]
UNIT = 10**8


def build(target):
    subprocess.run(
        ["clang++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror",
         str(HERE / "cube.cpp"), "-o", str(target)], check=True)


def triples(n, distances):
    """Bits 0 and 1 tell whether centers two and three differ from center one."""
    a, b, c = distances
    w, first, second, third = three["types"](n, a, b, c)
    return w, second, third, first


def quadruples(n, distances):
    """Edges 12,13,23,34,24,14. Bits 2,1,0 correspond to labels two, three, four."""
    a, b, c, d, e, f = distances
    assert (a + b - c) % 2 == (a + f - e) % 2 == (b + f - d) % 2 == 0
    ab, af, bf = (a + b - c) // 2, (a + f - e) // 2, (b + f - d) // 2
    for h in range(min(ab, af, bf) + 1):
        counts = (f - af - bf + h, b - ab - bf + h, bf - h,
                  a - ab - af + h, af - h, ab - h, h)
        full = (n - sum(counts), *counts)
        if min(full) >= 0:
            yield full


def recenter(z, labels, selected):
    """Make one center the origin and sort over relabelings of the other centers."""
    def relabel(order):
        counts = [0] * len(z)
        for j, x in enumerate(z):
            bits = 2 * j
            index = sum(((((bits >> selected) ^ (bits >> i)) & 1) << b)
                        for b, i in enumerate(order))
            counts[index] = x
        assert sorted(counts) == sorted(z)
        return tuple(counts)
    return min(relabel(order) for order in permutations(set(range(labels)) - {selected}))


def opposite_pairs(n):
    """Enumerate by three lexicographically sorted pairs of opposite edges."""
    valid = quartet["valid"]
    pairs = combinations_with_replacement(range(n + 1), 2)
    for (a, d), (b, e), (c0, f0) in combinations_with_replacement(pairs, 3):
        choices = [(c0, f0)]
        if a != d and b != e and c0 != f0:
            choices.append((f0, c0))
        for c, f in choices:
            if (valid(n, a, b, c) and valid(n, a, e, f)
                    and valid(n, d, b, f) and valid(n, d, e, c)):
                yield a, b, c, d, e, f


def faces(t):
    a, b, c, d, e, f = t
    return tuple(tuple(sorted(v)) for v in ((a, b, c), (a, e, f), (d, b, f), (d, e, c)))


def solve(executable, bounds, labels, tables, tasks):
    """Return one residual, full common charge and state count per distinct task."""
    n, grid = len(bounds) - 1, len(bounds[0])
    assert tasks and all(len(row) == grid for row in bounds)
    active = next(k for k, row in enumerate(bounds) if max(row))
    assert 0 <= active <= n
    data = [f"{n} {grid} {labels}"]
    data.extend(" ".join(map(str, row)) for row in bounds)
    data.append(str(len(tasks)))
    packed = [" ".join(str(table.get((i, j), 0))
                       for i, j in combinations_with_replacement(range(n + 1), 2))
              for table in tables]
    for z, index in tasks:
        assert len(z) == 2**(labels - 1) and min(z) >= 0 and sum(z) == n
        assert len(tables) > index >= 0 and prod(a + 1 for a in z) * grid <= 32000000
        data.extend((" ".join(map(str, z)), packed[index]))
    result = subprocess.run([str(executable)], input="\n".join(data) + "\n", text=True,
                            check=True, stdout=subprocess.PIPE)
    out = {}
    for key, line in zip(tasks, result.stdout.splitlines(), strict=True):
        cost, paid, states = map(int, line.split())
        assert key not in out and 0 < states <= prod(a + 1 for a in key[0])
        assert 0 <= cost <= UNIT * 2**n // 5 and 0 <= paid <= UNIT * 2**n // 5
        out[key] = cost, paid, states
    return out


def evaluate(executable, n, lam, f, labels, grid, profiles, requests):
    """Amounts returned are lower bounds on savings in billionths of a nat."""
    low = n // 2 + 1
    tables = []
    for profile in profiles:
        assert len(profile) == 10 and all(0 <= x <= 190 for x in profile)
        tables.append({pair: value * (UNIT // 1000) for pair, value in zip(
            combinations_with_replacement(range(low, low + 4), 2), profile, strict=True)})
    bounds = [[quartet["ceil"](v * UNIT, D) for v in row]
              for row in three["rows"](n, lam, f, grid)]
    keys = {}
    for name, z, index in requests:
        assert name not in keys
        keys[name] = [(recenter(z, labels, j), index) for j in range(labels)]
    tasks = sorted({k for line in keys.values() for k in line})
    values = solve(executable, bounds, labels, tables, tasks)
    savings = {}
    budget = labels * (f - F(781 * n, 10**6)) / 4
    for name, line in keys.items():
        assert len({values[k][1] for k in line}) == 1
        upper = values[line[0]][1] + sum(values[k][0] for k in line)
        savings[name] = (budget - F(upper, UNIT * 2**n)) * 10**9 // 1
    print(labels, "centers, grid", grid, "arrays, distinct vertices, active states",
          len(requests), len(tasks), sum(row[2] for row in values.values()), flush=True)
    return savings
