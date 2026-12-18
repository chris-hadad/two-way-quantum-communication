"""Integer mixed bounds for a full order or a marked traversal."""

from pathlib import Path
from runpy import run_path
import subprocess

HERE = Path(__file__).resolve().parent
basic = run_path(str(HERE / "basic.py"))
c = basic["c"]
scalar = basic["engine"]["scalar"]
field = basic["fields"]
N = 13


def build(kind, path):
    assert kind in ("charged13", "direct13")
    from shutil import copy

    copy(HERE / kind, path)


def line(a):
    return " ".join(map(str, a)) + "\n"


class Direct(c["Direct"]):
    def start(self, grid, profiles):
        if self.n:
            self.send([0])
        self.n = N
        self.f = 160
        self.send([N, grid])
        for m in range(14):
            for row in scalar(N, m, 160, grid):
                self.send(row)
        self.send([len(profiles)])
        for default, table in profiles:
            self.send([default, len(table)])
            self.p.stdin.write("".join(line([k, v]) for k, v in table.items()))


class Charged:
    def __init__(self, exe):
        self.exe = exe
        self.count = 0

    def __enter__(self):
        self.p = subprocess.Popen(
            [self.exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
        )
        self.g = None
        return self

    def __exit__(self, *args):
        if self.p.poll() is None:
            self.p.stdin.write("0\n")
        self.p.stdin.close()
        assert self.p.stdout.read() == ""
        assert self.p.wait() == 0

    def band(self, m, f, terms):
        key = m, f, tuple((p, tuple(a), tuple(b)) for p, a, b in terms)
        if key not in self.cached:
            idx = len(self.cached)
            A, B, total = field["prepare"](N, m, terms, self.g)
            pieces = [line([2, idx, m])]
            for v, pair in zip(scalar(N, m, f, self.g), sorted(A), strict=True):
                pieces.extend([line(10 * x for x in v), line(A[pair]), line(B[pair])])
            self.p.stdin.write("".join(pieces))
            self.cached[key] = (idx, total)
        return self.cached[key]

    def value(self, data, g, full=False):
        from math import prod

        z, f, K, W, T, E = data
        assert (
            f == 160
            and sum(v for h, v in z) == N
            and len(W) == prod(v + 1 for h, v in z)
        )
        assert all(0 <= u[0] < 4 for u in T + E)
        if self.g != g:
            self.g = g
            self.cached = {}
            self.p.stdin.write(line([1, g]))
        counts = [sum(v for h, v in z if i >= 2 and h & (2 << i)) for i in range(4)]
        bands = [
            self.band(counts[i], f, [x[1:] for x in T if x[0] == i]) for i in range(4)
        ]
        rows = [
            line([4 if full else 3, 4, K, len(z), *(v for x in z for v in x)]),
            line(W),
        ]
        for i, (idx, _) in enumerate(bands):
            entries = [x[1:] for x in E if x[0] == i]
            rows.append(line([idx, len(entries)]))
            for t in entries:
                assert len(t) == K + 3
                rows.append(line(t))
        self.p.stdin.write("".join(rows))
        self.p.stdin.flush()
        scores = list(map(int, self.p.stdout.readline().split()))
        assert len(scores) == 5
        total = sum(scores) + sum(v for idx, v in bands)
        self.count += 1
        return 1000000 * f - 781000 * N - (-(-total // (1 << N)))
