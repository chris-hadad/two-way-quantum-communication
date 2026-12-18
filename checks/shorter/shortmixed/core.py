"""Shared geometry and checked four-origin recursion for mixed placements."""

from pathlib import Path
from runpy import run_path
from math import prod
import subprocess

HERE = Path(__file__).resolve().parent
s = run_path(str(HERE / "screen.py"))
D = s["D"]
states = s["states"]


def first_two(key, n):
    d, a, b, u, v = key
    return (n - 1 - d + a - u, u, d - a - v, v, 1)


def colors(key):
    if len(key) == 3:
        return (0, 1, 2, 3)
    d, a, b, u, v = key
    return (0, 2, 1, 3, 8 + a + 2 * b)


def decode(z, e, k):
    dims = s["split"](z, e)
    rev = []
    for x in dims:
        rev.append(k % (x + 1))
        k //= x + 1
    assert k == 0
    return tuple(rev)


def shape(n, key, e, k):
    z = s["face"](n, *key) if len(key) == 3 else first_two(key, n)
    dims = s["split"](z, e)
    r = decode(z, e, k)
    codes = colors(key)
    ans = []
    for i, (size, flips) in enumerate(zip(dims, r, strict=True)):
        code = codes[i % len(z)] + 16 * (i >= len(z))
        if size > flips:
            ans.append((code, size - flips))
        if flips:
            ans.append((code + 4, flips))
    assert all(0 <= c <= 31 and x > 0 for c, x in ans) and sum(x for c, x in ans) == n
    return tuple(sorted(ans))


def dims(shape):
    return tuple(v for c, v in shape)


def code(ranks):
    v = 0
    for a in ranks:
        v = 128 * v + a
    return v


def profile_keys(shape):
    b = 2 if any(c & 8 for c, v in shape) else 3
    for x in states(dims(shape)):
        k = [sum(x), 0, 0, 0]
        for (c, z), i in zip(shape, x, strict=True):
            k[1] += z - i if c & 1 else i
            k[2] += (z - i if c & 2 else i) * (32 if c & 8 else 1)
            k[3] += (z - i if c & 4 else i) * (32 if c & 16 else 1)
        yield code(sorted(k[:b]) + sorted(k[b:]))


class Direct:
    def __init__(self, exe=None):
        self.exe = exe
        self.count = self.states = self.distinct = 0

    def __enter__(self):
        if not self.exe:
            self.exe = str(HERE / "direct")
        self.p = subprocess.Popen(
            [self.exe], stdout=subprocess.PIPE, stdin=subprocess.PIPE, text=True
        )
        self.n = 0
        return self

    def send(self, v):
        self.p.stdin.write(" ".join(map(str, v)) + "\n")

    def __exit__(self, *args):
        if self.n:
            self.send([0])
        self.send([0])
        self.p.stdin.close()
        assert self.p.stdout.read() == ""
        assert self.p.wait() == 0

    def start(self, n, f, g, profiles):
        if self.n:
            self.send([0])
        self.n = n
        self.f = f
        self.send([n, g])
        for m in range(3):
            for y in s["mix"]["scalar"](n, m, f, g):
                self.send(y)
        self.send([len(profiles)])
        for default, table in profiles:
            self.send([default, len(table)])
            for key, value in table.items():
                self.send([key, value])

    def batch(self, tasks):
        assert 0 < len(tasks) <= 10000
        self.send([len(tasks)])
        for z, w in tasks:
            assert sum(dims(z)) == self.n
            self.send([len(z), *(a for row in z for a in row)])
            if type(w) is int:
                self.send([w])
            else:
                assert len(w) == prod(v + 1 for v in dims(z))
                self.send([-1, *w])
        self.p.stdin.flush()
        rows = []
        for z, w in tasks:
            cost, paid, total, distinct = map(int, self.p.stdout.readline().split())
            assert total == prod(v + 1 for v in dims(z)) and 0 < distinct <= 4 * total
            assert 0 <= paid <= cost
            self.count += 1
            self.states += 4 * total
            self.distinct += distinct
            rows.append(
                (1000000 * self.f - 781000 * self.n) - (-(-cost * 10 // 2**self.n))
            )
        return rows
