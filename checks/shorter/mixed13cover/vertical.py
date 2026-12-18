"""Run the 13-flag signed edge calculation with exact power endpoints."""

from pathlib import Path
from runpy import run_path
from functools import lru_cache
from itertools import product
from math import prod
import subprocess

HERE = Path(__file__).resolve().parent
fields = run_path(str(HERE.parent / "midmixed/fields.py"))


def line(values):
    return " ".join(map(str, values)) + "\n"


@lru_cache(maxsize=64)
def scalar(m, g, powers):
    add, sub, total = fields["prepare"](13, m, powers, g)
    rows = fields["scalar"](13, m, 160, g, multiplier=960)
    parts = [line([len(rows), total])]
    for i, key in enumerate(product(range(14 - m), range(m + 1))):
        parts.append(line(10 * x for x in rows[i]))
        parts.append(line(add[key]))
        parts.append(line(sub[key]))
    return "".join(parts)


class Signed:
    def __init__(self, exe=None):
        self.exe = exe

    def __enter__(self):
        if not self.exe:
            self.exe = str(HERE / "edges13")
        self.p = subprocess.Popen(
            [self.exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
        )
        return self

    def __exit__(self, *args):
        self.p.stdin.write("0\n")
        self.p.stdin.close()
        assert self.p.stdout.read() == ""
        assert self.p.wait() == 0

    def four(self, data, g):
        z, f, m, W, T, E = data
        assert f == 160 and 2 <= g <= 1024 and len(W) == prod(d + 1 for _, d in z)
        assert all(0 <= c < 4 for c, p, a, b in T)
        p = self.p
        p.stdin.write(line([g, len(z), m, *(x for pair in z for x in pair)]))
        p.stdin.write(line(W))
        p.stdin.write(line([len(E)]))
        for e in E:
            assert len(e) == m + 4
            p.stdin.write(line(e))
        for c in range(4):
            powers = tuple((v, tuple(a), tuple(b)) for h, v, a, b in T if h == c)
            count = sum(d for t, d in z if t & (32, 64, 8, 16)[c])
            p.stdin.write(scalar(count, g, powers))
        p.stdin.flush()
        return int(p.stdout.readline())
