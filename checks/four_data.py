"""Read the complete four-class table. Pass the verifier executable for the proof."""

from decimal import Decimal as D, localcontext
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import lzma
from pathlib import Path
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

ROOT = Path(__file__).resolve().parent
FILE = ROOT / "late.txt.xz"
PLAIN = "7b05aae84240706bb328ce1196f7f0de9e223f2b8bea7a289614115494657ba2"
PACKED = "7acfeb2dd5e19e1985058ef49f4a0c54b3d181f75185bdeb4c1aec85869552fa"
SUCCESS = (
    "ACCEPT vertices and prices, leaves=48905 records=97809 "
    "vertices=195620 max_depth=46 masks=200314880"
)
EDGES = tuple(combinations(range(4), 2))
DEN = 6 << 50


@lru_cache(None)
def entropy(p):
    return sum(-D(t) / DEN * (D(t) / DEN).ln() for t in p if t)


@lru_cache(None)
def gain(b, c, d):
    return (
        -D(".085")
        * ((12 + sum((-D(x) / 85000000000).exp() for x in (b, c, d))) / 15).ln()
    )


def read_tree():
    raw = FILE.read_bytes()
    if sha256(raw).hexdigest() != PACKED:
        raise ValueError("Wrong compressed tree")
    data = lzma.decompress(raw)
    if len(data) != 25397071 or sha256(data).hexdigest() != PLAIN:
        raise ValueError("Wrong expanded tree")
    return data


def vertices(data):
    # Second traversal with an explicit stack and higher decimal precision.
    root = [
        (DEN, 0, 0, 0),
        (0, DEN, 0, 0),
        (0, DEN // 2, DEN // 2, 0),
        (0, DEN // 3, DEN // 3, DEN // 3),
    ]
    stack = [(root, 0)]
    ln2, ln3 = D(2).ln(), D(3).ln()
    count = depth = 0
    worst = D(1)
    for row in data.splitlines():
        cell, level = stack.pop()
        v = [int(x) for x in row.split()]
        if len(v) == 1:
            assert 0 <= v[0] < len(EDGES) and level < 50
            a, b = EDGES[v[0]]
            mid = tuple((x + y) // 2 for x, y in zip(cell[a], cell[b]))
            assert sum(mid) == DEN
            for i in (a, b):
                child = cell.copy()
                child[i] = mid
                stack.append((child, level + 1))
        else:
            assert len(v) == 43 and min(v) >= 0
            z, b, c = v[:3]
            assert max(z, b, c) <= 31500000000 and max(v[3:7]) <= 15 * 10**12
            assert all(v[7:])
            for i in range(7, 43, 9):
                for left, right in ((0, 2), (2, 4), (4, 6), (6, 9)):
                    assert sum(v[i + left : i + right]) == 10**12
            g = gain(b, c, min(b, c))
            slope = [
                a - D(y) * D("1e-12")
                for a, y in zip((gain(z, z, z), g, g, gain(c, c, c)), v[3:7])
            ]
            for p in cell:
                assert p[1] >= p[2] >= p[3] >= 0 and sum(p) == DEN
                score = (
                    entropy(p)
                    + (
                        sum(x * y for x, y in zip(slope, p))
                        - D(".0036") * p[0] * ln2
                        - D(".0085") * (p[0] - D(".4") * DEN)
                    )
                    / DEN
                    + D(".003") * ln3
                )
                worst = min(worst, score)
            count += 1
            depth = max(level, depth)
    assert not stack and count == 48905 and depth == 46
    assert D(".00089515") < worst < D(".00089517")
    print(
        "Four-class data",
        count,
        "leaves, 195620 vertex diagnostics, depth",
        depth,
        flush=True,
    )


def proof(exe, data):
    # No shell or source build is needed here. Use the specified local executable.
    with tempfile.TemporaryDirectory() as work:
        tree = Path(work) / "prices.txt"
        tree.write_bytes(data)
        result = subprocess.run([str(exe), str(tree)], capture_output=True, check=False)
        if (
            result.returncode
            or result.stdout != (SUCCESS + "\n").encode()
            or result.stderr
        ):
            raise RuntimeError(
                (result.returncode, result.stdout[-400:], result.stderr[-400:])
            )
        print(SUCCESS, flush=True)
    test = ROOT / "price_faults.py"
    subprocess.run([sys.executable, "-BES", str(test), str(exe)], check=True)


if __name__ == "__main__":
    if len(sys.argv) > 2:
        raise SystemExit("Use four_data.py [PATH_TO_VERTEX]")
    tree = read_tree()
    with localcontext() as ctx:
        ctx.prec = 42
        vertices(tree)
    if len(sys.argv) == 2:
        proof(Path(sys.argv[1]).resolve(strict=True), tree)
    else:
        print("Data only. Run with the C++ verifier for the full inequality.")
