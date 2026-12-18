"""Check simultaneous four-candidate prices at length 13."""

from math import prod
from pathlib import Path
from runpy import run_path
import subprocess

ROOT = Path(__file__).resolve().parent
screen = run_path(str(ROOT / "screen.py"))
charges = screen["prices"]
field = charges["field"]
core = charges["base"]
forms = run_path(str(ROOT.parent / "shortmixed/core.py"))
FEE = 160


class Direct(forms["Direct"]):
    def __enter__(self):
        if not self.exe:
            self.exe = str(ROOT / "pcheck")
        self.p = subprocess.Popen(
            [self.exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
        )
        self.n = 0
        return self

    def start(self, last, grid, powers, table=None):
        if self.n:
            self.send([0])
        self.n, self.f = 13, FEE
        self.send([13, grid])
        for m in range(3):
            for row in core["scalar"](13, m, self.f, grid):
                self.send(row)
        cap = 0
        rows = []
        for c, m in enumerate([0, 1, 1, last]):
            terms = [v[1:] for v in powers if v[0] == c]
            current, deduction, price = field["prepare"](13, m, terms, grid)
            cap += price
            rows.append((m, current, deduction))
        self.send([field["up"](cap, 10)])
        for m, current, deduction in rows:
            self.send([m])
            for table0, upper in ((current, True), (deduction, False)):
                for values in table0.values():
                    self.send(
                        [field["up"](x, 10) if upper else x // 10 for x in values]
                    )
        if table is None:
            self.send([0])
        else:
            self.send([1, 6000000, len(table)])
            for code, value in table:
                self.send([code, value * 5000])


def origin(z, c):
    # Use the fourth slot of the original single-origin evaluator for
    # each role, preserving every coordinate class and its local order.
    return [
        (4 * ((2 * a >> c) & 1) + 16 * int(bool(a & (32, 64, 8, 16)[c])), n)
        for a, n in z
    ]


def vertical(z, W, powers, arcs, grid, samples):
    assert sum(d for a, d in z) == 13
    assert len(W) == prod(d + 1 for a, d in z) and min(W) >= 0
    total = sum(
        field["weight"](v, z) * w
        for v, w in zip(field["states"]([d for a, d in z]), W, strict=True)
    )
    for c in range(4):
        total += field["evaluate"](
            13,
            origin(z, c),
            FEE,
            W,
            3,
            grid,
            samples,
            [row[1:] for row in powers if row[0] == c],
            [row[1:] for row in arcs if row[0] == c],
            multiplier=960,
        )
    return 10**6 * FEE - 13 * 781000 - field["up"](total, 8192)


def batch(dr, jobs):
    answer = []
    for i in range(0, len(jobs), 128):
        answer.extend(dr.batch(jobs[i : i + 128]))
    return answer
