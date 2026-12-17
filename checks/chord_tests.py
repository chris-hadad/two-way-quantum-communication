"""Direct small-grid calculations for the continuous continuation at 23."""

import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from pathlib import Path
from random import Random
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("Run with assertions enabled")

q = run_path(str(Path(__file__).with_name("twentythree.py")))


def ceiling(x):
    return -(-x.numerator // x.denominator)


def brute(group, grid):
    """Enumerate dual breakpoints. Each neighbor contributes to the SAME budget."""
    out = [0] * (grid + 1)
    for j in range(1, grid + 1):
        def dual(x, price):
            value = (grid - x) * price
            for y, width in group:
                value += width * max(y[b] - price * max(0, b - x) for b in range(x, grid + 1))
            return value / sum(m for _, m in group)

        if j == grid:
            p = F(max(y[-1] - y[-2] for y, _ in group))
        else:
            slopes = {F(0)}
            for y, _ in group:
                slopes.update(F(y[b] - y[a], b - a) for a, b in combinations(range(j, grid + 1), 2))
            _, p = min((dual(j, value), -value) for value in slopes)
            p = -p
        for x in (j - 1, j):
            out[x] = max(out[x], ceiling(dual(x, p)))
    return out


def ordinary(counts, charges, heights):
    G = len(heights[0]) - 1
    previous = {}
    amount = 0
    for u, w in zip(q["positions"](counts), charges, strict=True):
        k = sum(u)
        mult = 1
        group = []
        for j, (t, m) in enumerate(zip(u, counts, strict=True)):
            mult *= comb(m, t)
            if t:
                prev = u[:j] + (t - 1,) + u[j + 1:]
                group.append((previous[prev], t))
        amount += mult * w
        before = brute(group, G) if group else [0] * (G + 1)
        top = 0
        row = []
        for x, h in zip(before, heights[k], strict=True):
            top = max(top, x + comb(23, k) * max(0, h - w))
            row.append(top)
        previous[u] = row
    return previous[counts][-1], amount


def controls(executable):
    random = Random(315)
    cases = 0
    for grid in (3, 6):
        rows = [[random.randrange(1, 20000) for _ in range(grid + 1)] for _ in range(24)]
        for z in [(22, 0, 1, 0), (19, 2, 1, 1), (0, 0, 0, 20, 1, 1, 0, 1)]:
            fees = tuple(random.randrange(0, 19000) for _ in q["positions"](z))
            expected = ordinary(z, fees, rows)
            roots = [q["move_origin"](z, fees, i) for i in (0, 1, 2, 4)] if len(z) == 8 else [(z, -1, fees)]
            h = q["packed"](rows, []) + [str(len(roots))]
            for counts, _, charges in roots:
                h.append(" ".join(map(str, ((len(z).bit_length()), *counts, -1, *charges))))
            data = "\n".join(h) + "\n"
            raw = subprocess.check_output([str(executable)], input=data, text=True)
            result = [list(map(int, s.split())) for s in raw.splitlines()]
            assert len(result) == len(roots)
            assert tuple(result[0][:2]) == expected
            assert all(y[1] == expected[1] for y in result)
            for i in range(1, len(roots)):
                assert q["move_origin"](roots[i][0], roots[i][2], 1 << (i - 1)) == roots[0]
            cases += len(roots)
    # The manual position counts test integer origin changes.
    # Nonzero high charges at every k ensure all input levels participate.
    bad = ["", data + "12", data.rsplit(maxsplit=1)[0], "-1", "1025",
           data.replace("\n4 ", "\n9 ", 1)]
    for value in bad:
        outcome = subprocess.run([str(executable)], input=value, text=True, capture_output=True)
        assert outcome.returncode == 2
    print("Synthetic vertex counts and rejected inputs", cases, len(bad))


def linear():
    # The same price is needed at both ends of each interval. Optimizing
    # separately can miss the interior even for a single predecessor type.
    # For G=k=3 and y=(0,0,1,1), at x=3/2 the value is one,
    # above the chord from 2/3 at one to one at two.
    witness = None
    for y in product(range(5), repeat=4):
        if list(y) != sorted(y):
            continue
        for k in range(2, 5):
            def exact(x):
                # Candidate prices from all suffix breakpoints, including x.
                i = int(x)
                points = [(x, y[i] + (x - i) * (y[i + 1] - y[i]))]
                points += [(F(t), y[t]) for t in range(i + 1, 4)]
                slopes = {F(0)} | {(b - a) / (v - u) for (u, a), (v, b) in combinations(points, 2)}
                return min(p * (3 - x) / k + max(v - p * (t - x) for t, v in points) for p in slopes)
            for a in (0, 1):
                left, mid, right = (exact(F(a) + t) for t in (F(0), F(1, 2), F(1)))
                if 2 * mid > left + right:
                    witness = y, k, a, left, mid, right
                    break
            if witness:
                break
        if witness:
            break
    assert witness == ((0, 0, 1, 1), 3, 1, F(2, 3), F(1), F(1))
    print("Separate endpoint optimization fails", witness)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    cfg = parser.parse_args()
    linear()
    with TemporaryDirectory() as folder:
        engine = cfg.engine.resolve() if cfg.engine else Path(folder) / "prices"
        if not cfg.engine:
            q["build"](engine)
        controls(engine)
