"""Exact cover by pairs, triangles and single replies at 25 and 26 flags."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
three = run_path(str(HERE / "three_centers.py"))
pair = three["pair"]
D, ceil = pair["D"], pair["ceil"]

# One row for each successive d from zero. Keys are unordered pairs of ranks,
# in lexicographic order starting at 13 (n=25) or 14 (n=26), ending three
# ranks later. Keep only pairs whose sum has parity d. Units are thousandths.
CUTS = {
    25: (
        (10, 0, 40, 0, 31, 44), (31, 0, 16, 35),
        (14, 14, 35, 0, 35, 30), (26, 0, 20, 31),
        (10, 14, 44, 10, 35, 38), (26, 0, 24, 34),
        (20, 24, 50, 20, 40, 60), (26, 0, 26, 36),
        (12, 24, 50, 20, 40, 50), (30, 6, 31, 43),
        (0, 14, 34, 10, 34, 0), (26, 6, 35, 36),
        (0, 14, 34, 10, 34, 0), (26, 16, 40, 36),
        (0, 18, 34, 14, 38, 0), (20, 10, 44, 26),
        (0, 26, 36, 36, 31, 30), (14, 4, 28, 14),
        (0, 26, 27, 40, 31, 22), (16, 26, 44, 35),
        (0, 30, 22, 46, 30, 0), (10, 12, 40, 0),
        (0, 10, 16, 0, 0, 0), (14, 0, 0, 0),
        (0, 0, 0, 0, 0, 0), (0, 0, 0, 0),
    ),
    26: (
        (35, 0, 35, 0, 35, 31), (60, 0, 20, 40),
        (39, 0, 35, 22, 39, 26), (60, 0, 26, 44),
        (39, 0, 50, 24, 44, 30), (60, 0, 31, 54),
        (40, 10, 50, 20, 30, 44), (56, 10, 26, 50),
        (50, 20, 60, 30, 56, 39), (60, 10, 44, 56),
        (50, 30, 50, 31, 40, 44), (50, 10, 39, 35),
        (40, 40, 50, 20, 35, 35), (50, 30, 44, 35),
        (35, 48, 60, 35, 44, 35), (40, 0, 58, 10),
        (30, 46, 50, 35, 31, 24), (38, 0, 50, 4),
        (20, 46, 50, 28, 26, 20), (38, 4, 48, 4),
        (16, 38, 40, 38, 12, 0), (35, 12, 31, 0),
        (14, 20, 36, 0, 0, 0), (16, 0, 0, 0),
        (10, 0, 0, 0, 0, 0), (0, 0, 0, 0),
        (0, 0, 0, 0, 0, 0),
    ),
}


def paired(n, d):
    low = n // 2 + 1
    keys = [(i, j) for i, j in combinations_with_replacement(range(low, low + 4), 2)
            if (i + j - d) % 2 == 0]
    return {(x, y): v * (D // 1000) for (i, j), v in zip(keys, CUTS[n][d], strict=True)
            for x, y in ((i, j), (j, i))}


def least(n, ds, fees):
    """Sum the least of the three pair cutoffs over the whole coin cube."""
    a, b, c = ds
    w, *sides = three["types"](n, a, b, c)
    total = 0
    low = n // 2 + 1
    for x, y, z in product(range(low, low + 4), repeat=3):
        fee = min(fees[a].get((x, y), 0), fees[b].get((x, z), 0), fees[c].get((y, z), 0))
        if not fee:
            continue
        # High counts in the two agreeing centers outside the common coordinates.
        for i in range(w + 1):
            multiplicity = comb(w, i)
            for t, diff in zip(sides, (y + z - c, x + z - b, x + y - a), strict=True):
                u, odd = divmod(diff, 2)
                if odd or not 0 <= u - i <= t:
                    multiplicity = 0
                    break
                multiplicity *= comb(t, u - i)
            total += multiplicity * fee
    return total


def valid(n, a, b, c):
    s = a + b + c
    return s % 2 == 0 and 2 * max(a, b, c) <= s <= 2 * n


def triangles(n):
    return [t for t in combinations_with_replacement(range(n + 1), 3) if valid(n, *t)]


def configurations(n):
    """First three edges 12,13,23 sorted. Enumerate 14,24,34 in full."""
    possible = {(x, y): [z for z in range(n + 1) if valid(n, x, y, z)]
                for x in range(n + 1) for y in range(n + 1)}
    for a, b, c in triangles(n):
        for d in range(n + 1):
            for e in possible[a, d]:
                for f in possible[b, d]:
                    if valid(n, c, e, f):
                        yield a, b, c, d, e, f


def cover(n, edge, single, faces):
    counts = [0, 0, 0]
    worst, where = 0, None
    for a, b, c, d, e, f in configurations(n):
        p = min(edge[a] + edge[f], edge[b] + edge[e], edge[c] + edge[d])
        u = (faces[a, b, c], faces[tuple(sorted((a, d, e)))],
             faces[tuple(sorted((b, d, f)))], faces[tuple(sorted((c, e, f)))])
        costs = p, min(u) + single, ceil(sum(u), 3)
        best = min(costs)
        counts[costs.index(best)] += 1
        if best > worst:
            worst, where = best, (a, b, c, d, e, f)
    return worst, where, counts


def edge_bounds(n, lam, f):
    assert len(CUTS[n]) == n + 1
    fees = [paired(n, d) for d in range(n + 1)]
    grids = {}
    amounts = []
    for d, table in enumerate(fees):
        grid = 8192 if n == 26 and 9 <= d <= 25 else 2048
        if grid not in grids:
            grids[grid] = three["rows"](n, lam, f, grid)
        amounts.append(2 * pair["centers"](n, d, grids[grid], table))
    return amounts


def verify(n):
    unit = D * 2**n
    lam, f, excess, saving = {25: (960, 80, 560, 1140), 26: (968, 89, 1110, 1530)}[n]
    lam, f = F(lam, 1000), F(f, 1000)
    goal = (f - F(781 * n, 10**6)) * unit / 4
    assert goal.denominator == 1
    goal = int(goal)
    # Independent of how the single-reply estimates were obtained. The companion
    # mixed-cut check verifies the same limits in the same units.
    single, other = goal + excess * unit // 10**6, goal - saving * unit // 10**6
    assert all(m * single + (4 - m) * other < 4 * goal for m in range(3))
    edge = edge_bounds(n, lam, f)
    print(n, "pair slacks in billionths", [(2 * goal - p) * 10**9 // unit for p in edge], flush=True)
    direct = three["direct"]() if n == 26 else {}
    fees = [paired(n, d) for d in range(n + 1)]
    faces = {}
    for t in triangles(n):
        shared = least(n, t, fees)
        upper = ceil(sum(edge[i] for i in t) - shared, 2)
        via_one = min(edge[i] for i in t) + single
        faces[t] = min(upper, via_one, direct.get(t, via_one))
    assert set(direct) <= faces.keys()
    mixed = max(max(faces.values()) + other, 2 * (single + other))
    full, where, counts = cover(n, edge, single, faces)
    print(n, "faces, covers, total, worst", len(faces), counts, sum(counts), where, flush=True)
    print(n, "mixed and full slack in billionths",
          *((4 * goal - v) * 10**9 // unit for v in (mixed, full)), flush=True)
    assert max(mixed, full) < 4 * goal


if __name__ == "__main__":
    for length in (25, 26):
        verify(length)
