"""Small complete controls and one adverse geometry on the actual four-center engine."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations_with_replacement, product
from pathlib import Path
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("Use assertions.")

HERE = Path(__file__).resolve().parent
a = run_path(str(HERE / "axes.py"))


def words(z):
    n = sum(z)
    counts = Counter()
    positions = [h for h, d in enumerate(z) for _ in range(d)]
    centers = [
        sum(1 << j for j, h in enumerate(positions) if (h * 2 >> c) & 1)
        for c in range(4)
    ]
    for v in range(2**n):
        ranks = tuple((v ^ u).bit_count() for u in centers)
        counts[max(ranks)] += 1
    return tuple(counts[i] for i in range(n // 2 + 3))


def histogram(exe):
    families = 0
    for n in range(3, 7):
        cases = [
            tuple(c.count(i) for i in range(8))
            for c in combinations_with_replacement(range(8), n)
        ]
        rows = a["histogram"](exe, n, cases)
        for row, z in zip(rows, cases, strict=True):
            assert row[1:] == words(z)
        families += len(cases)
    print("literal histograms", families)


def charges(exe):
    n = 6
    data = {"n": n, "lambda": 960, "low": 2}
    zlist = a["joins"](n)[1]
    profile = [(29 * i + 11 * i * i + 83) % 1400 for i in range(210)]
    fees = dict(zip(combinations_with_replacement(range(7), 4), profile, strict=True))
    jobs = []
    for z in zlist:
        values = []
        for v in a["points"](z):
            ranks = []
            for role in range(4):
                x = sum(
                    t if role == 0 or not (i & (1 << (role - 1))) else d - t
                    for i, (t, d) in enumerate(zip(v, z, strict=True))
                )
                ranks.append(max(0, x - 1))
            values.append(10000 * fees[tuple(sorted(ranks))])
        jobs.append((z, -1, tuple(values)))
    result = a["batch"](exe, data, 16, [], jobs)
    simple = a["batch"](exe, data, 16, [profile], [(z, 0, ()) for z in zlist])
    assert result == simple
    print("explicit and symmetric charges", len(result))


def indicators():
    n, grid = 5, 13
    rows = [
        [
            p,
            *[k * k - p * k - 5 for k in range(n + 1)],
            *[(2 * k + p) % 5 for k in range(n + 1)],
        ]
        for p in (1, 2, 3, 7)
    ]
    cap, change, rebate = a["moments"](n, grid, rows)
    expected = 0
    for _, *costs in rows:
        best = 0
        for requirements in product((-1, 0, 1), repeat=n):

            def matches(v):
                return all(
                    c == -1 or c == ((v >> i) & 1) for i, c in enumerate(requirements)
                )

            value = 0
            for x in range(2**n):
                k = x.bit_count()
                if matches(x):
                    value += costs[k]
                else:
                    for j in range(n):
                        if x & (1 << j) and matches(x ^ (1 << j)):
                            value += costs[n + 1 + k]
            best = max(best, value)
        expected += 4000 * best
    assert expected == cap
    for k in range(n + 1):
        for j in range(grid):
            for offset in range(8):
                x = F(7 * j + offset, 7 * grid)
                exact = sum((k * w[k + n + 1] - w[k]) * 1000 * x**p for p, *w in rows)
                lower = sum(w[k + n + 1] * 1000 * x**p for p, *w in rows)
                assert (7 - offset) * change[k][j] + offset * change[k][
                    j + 1
                ] >= 7 * exact
                assert (7 - offset) * rebate[k][j] + offset * rebate[k][
                    j + 1
                ] <= 7 * lower
    print("signed caps", expected, "samples", (n + 1) * grid * 8)


def adverse(exe):
    d = a["checked"](20)
    target = (0, 4, 0, 12, 0, 4, 0, 0)
    raw = (HERE / "axes20.json").read_bytes().splitlines(keepends=True)
    del raw[raw.index(b'"cuts": [\n') + 1]
    assert sha256(b"".join(raw)).hexdigest() == (
        "43e4e27af29a4ecaa9568ee283490a18e396253085bb4177e73037e47de6d075"
    )
    [(cells, *freq)] = a["histogram"](exe, 20, [target])
    assert cells == 25 and tuple(freq) == words(target)
    data = a["unpack"](d, 1024, 40, [[0] * 210])
    [(single, paid, _, _)] = a["run"](exe, data + ["1", "20 0 0 0 0 0 0 0 0"])
    assert paid == 0
    credit = a["rebates"](20, F(24, 25), F(1, 25))
    first = (4000000 - 78100 * 20) * 10 + 10 * (
        sum(w * x for w, x in zip(freq, credit, strict=True)) - 4 * single
    ) // 2**20
    assert tuple(d["cuts"][0][0]) == target
    original = a["batch"](exe, d, 42, d["profiles"], [(target, 0, ())])[target]
    fixed = a["batch"](exe, d, 160, [], [(target, -1, tuple(d["cuts"][0][1]))])[target]
    print("adverse", first, original, fixed, flush=True)
    assert (first, original, fixed) == (2495, -1450818, 4068938)


def reject(exe):
    tests = (
        "",
        "3 0 1\n1 1 1 0 0 0 0",
        "3 0 1\n1 1 1 1 0 0 0 0",
        "7 0 1\n7 0 0 0 0 0 0 0\n1",
        "6 1 1025",
        "22 0 1",
    )
    for source in tests:
        r = subprocess.run([str(exe)], input=source, capture_output=True, text=True)
        assert r.returncode == 2 and "Invalid input" in r.stderr
    print("damaged inputs rejected", len(tests))


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        program = Path(tmp) / "axes"
        a["build"](program)
        histogram(program)
        charges(program)
        indicators()
        reject(program)
        adverse(program)
