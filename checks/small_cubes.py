"""Check the directed count, the compiled continuation and failure behavior."""

import argparse
from itertools import combinations_with_replacement, permutations, product
from math import comb
from pathlib import Path
from random import Random
from runpy import run_path
from tempfile import TemporaryDirectory
import subprocess

if not __debug__:
    raise SystemExit("Run with assertions enabled")

core = run_path(str(Path(__file__).with_name("coincidence.py")))
three = core["three"]
ORDERS = list(permutations(range(4)))


def canonical(words):
    """First center is zero. Relabel and complement coordinates as necessary."""
    bits = tuple(zip(*words, strict=True))
    return min(tuple(sorted(tuple(x[order[i]] ^ x[order[0]] for i in range(1, 4))
                            for x in bits)) for order in ORDERS)


def shape(z):
    return tuple((k >> 2, (k >> 1) & 1, k & 1) for k, h in enumerate(z) for _ in range(h))


def small():
    total = orbits = impossible = 0
    for n in range(1, 6):
        words = list(product(range(2), repeat=n))
        truth = set()
        for i, j, k in combinations_with_replacement(words, 3):
            truth.add(canonical([words[0], i, j, k]))
            total += 1
        seen = set()
        for distances in core["opposite_pairs"](n):
            arrays = list(core["quadruples"](n, distances))
            impossible += not arrays
            for z in arrays:
                a, b, c = zip(*shape(z), strict=True)
                rows = [words[0], a, b, c]
                distance = tuple(sum(x != y for x, y in zip(rows[i], rows[j], strict=True))
                                 for i, j in [(0, 1), (0, 2), (1, 2), (2, 3), (1, 3), (0, 3)])
                assert distance == distances
                seen.add(canonical(rows))
        assert truth == seen
        orbits += len(truth)
    print("Small center sets, distinct orbits and infeasible extensions", total, orbits, impossible)


def compiled(executable):
    random = Random(2413)
    count = 0
    for n in range(1, 8):
        g = n + 4
        rows = [[0 if k < n // 2 else random.randrange(1000) for _ in range(g)]
                for k in range(n + 1)]
        fees = {(i, j): random.randrange(500) for i, j in combinations_with_replacement(range(n + 1), 2)}
        fees.update({(j, i): v for (i, j), v in fees.items()})
        tasks = [(core["triples"](n, ds), 0) for ds in core["quartet"]["triangles"](n)]
        got = core["solve"](executable, rows, 3, [fees], tasks)
        for (z, _), result in got.items():
            _, u, v, w = z
            ds = u + w, v + w, u + v
            cost, paid, nodes, _ = three["residual"](n, ds, rows, fees)
            assert (cost, paid, nodes) == result
            count += 1

        # Directly follow every high set on the labelled cube, without grouping
        # bits of the same type. Check that symmetry reduction preserves the bound.
        for _ in range(8):
            centers = [0] + [random.randrange(1 << n) for _ in range(3)]
            tags = [sum(((centers[h] >> j) & 1) << (h - 1) for h in range(1, 4)) for j in range(n)]
            z = tuple(tags.count(i) for i in range(8))
            keys = [(core["recenter"](z, 4, j), 0) for j in range(4)]
            got = core["solve"](executable, rows, 4, [fees], list(dict.fromkeys(keys)))
            for j, center in enumerate(centers):
                charge = 0
                scores = {}
                for x in range(1 << n):
                    k = x.bit_count()
                    ranks = [(x ^ center ^ c).bit_count() for c in centers]
                    fee = max(fees[a, b] for i, a in enumerate(ranks) for b in ranks[:i])
                    charge += fee
                    children = [scores[x ^ (1 << y)] for y in range(n) if x & (1 << y)]
                    before = three["pay"]([1] * k, children) if k else [0] * g
                    top = 0
                    out = []
                    for initial, reward in zip(before, rows[k], strict=True):
                        top = max(top, initial + comb(n, k) * max(0, reward - fee))
                        out.append(top)
                    scores[x] = out
                assert got[keys[j]][:2] == (top, charge)
                count += 1
    print("Compiled vertices compared to exact Python calculations", count)


def negative(executable):
    # n=1, G=2, two centers, two rows of rewards, one case, one bit,
    # three unordered rank prices.
    base = "1 2 2 0 2 1 3 1 1 0 2 1 3"
    def run(text):
        return subprocess.run([str(executable)], input=text, capture_output=True, text=True)

    assert run(base).returncode == 0
    failures = [base + " 0", base[:-1], base.replace("1 2 2", "25 2 2"), "",
                base.replace("2 1 3 1", "2 -1 3 1"), base.replace("1 1 0", "1 1 1")]
    for data in failures:
        result = run(data)
        assert result.returncode == 2 and "Invalid input" in result.stderr
    print("Invalid engine inputs rejected", len(failures))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path, help="Previously compiled and verified cube.cpp")
    args = parser.parse_args()
    small()
    with TemporaryDirectory() as directory:
        target = args.engine.resolve() if args.engine else Path(directory) / "cube"
        if not args.engine:
            core["build"](target)
        compiled(target)
        negative(target)
