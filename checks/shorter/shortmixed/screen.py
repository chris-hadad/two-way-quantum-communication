"""Low volume rebate against one mixed candidate, in units of 1e-8."""

from pathlib import Path
from runpy import run_path
from math import prod
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement
import subprocess

HERE = Path(__file__).resolve().parent
D = 10**8
mix = run_path(str(HERE.parent / "mixed/engine.py"))
states = mix["states"]
assert mix["D"] == D
logs = run_path(str(HERE.parent / "axes.py"))["interval"]
if not __debug__:
    raise SystemExit("Assertions required")


@cache
def low(n, m, f):
    lam = F(24, 25)
    caps = []
    for t in range(n - m + 1):
        for j in range(m + 1):
            V = F(4, 5) ** (n - m) * F(2, 5) ** m * F(3, 2) ** t * 4**j
            if lam * V > 1:
                cap = 0
            else:
                a, b = logs(V)
                cap = max(0, (D * (lam * (V - 1) - b - F(f, 1000))) // 1)
                assert cap == max(0, (D * (lam * (V - 1) - a - F(f, 1000))) // 1)
            caps.append(min(D // 5, cap))
    return caps


def face(n, a, b, c):
    h = (a + b + c) // 2
    assert a <= b <= c <= h <= n and 2 * h == a + b + c
    return (n - h, h - b, h - a, h - c)


def all_three(n):
    for a, b, c in combinations_with_replacement(range(n + 1), 3):
        if c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * n:
            yield (a, b, c), face(n, a, b, c)


def low_three(z, f):
    n = sum(z)
    L = low(n, 0, f)
    return [
        L[max(i + j + k + w, i + z[1] - j + k + z[3] - w, i + j + z[2] - k + z[3] - w)]
        for i, j, k, w in states(z)
    ]


def all_two(n):
    for d in range(n + 1):
        for a in (0, 1):
            z = d - a
            if not 0 <= z < n:
                continue
            for u, v in states([n - z - 1, z]):
                for b in (0, 1):
                    yield (d, a, b, u, v), (n - z - 1 - u, u, z - v, v, 1)


def low_two(z, a, b, f):
    n = sum(z)
    L, M = low(n, 0, f), low(n, 1, f)
    return [
        min(
            L[max(i + j + k + w + t, i + j + z[2] + z[3] - k - w + (t ^ a))],
            M[2 * (i + z[1] - j + k + z[3] - w) + (t ^ b)],
        )
        for i, j, k, w, t in states(z)
    ]


def marks(z, m):
    for indices in combinations_with_replacement(range(len(z)), m):
        e = tuple(indices.count(j) for j in range(len(z)))
        if all(x <= y for x, y in zip(e, z)):
            yield e


def split(z, e):
    return tuple(a - b for a, b in zip(z, e, strict=True)) + e


class Mark:
    def __init__(self, exe=None):
        self.exe = exe
        self.calls = self.jobs = self.count = 0

    def __enter__(self):
        if not self.exe:
            self.exe = str(HERE / "mark")
        self.p = subprocess.Popen(
            [self.exe], stdout=subprocess.PIPE, stdin=subprocess.PIPE, text=True
        )
        return self

    def __exit__(self, *args):
        self.p.stdin.write("0\n")
        self.p.stdin.close()
        assert self.p.stdout.read() == ""
        assert self.p.wait() == 0

    def score(self, z, m, rows, levels):
        n = sum(z)
        assert len(rows) == prod(d + 1 for d in z) and len(levels) == (m + 1) * (
            n - m + 1
        )
        es = list(marks(z, m))
        data = [n, m, len(z), *z, *rows, *levels, len(es)]
        for e in es:
            data.extend(e)
        self.p.stdin.write(" ".join(map(str, data)) + "\n")
        self.p.stdin.flush()
        self.calls += 1
        out = []
        for e in es:
            num, *v = map(int, self.p.stdout.readline().split())
            assert num == len(v) == prod(d + 1 for d in split(z, e))
            self.jobs += 1
            self.count += num
            out.append((e, v))
        return out
