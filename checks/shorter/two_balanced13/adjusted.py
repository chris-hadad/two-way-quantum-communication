"""Signed full orders and fixed-axis prices using the pinned thirteen-site engines."""

from contextlib import contextmanager
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from first import PARENT, FIELD, BASE

SOURCE = PARENT / "three_balanced13/charged13.cpp"
assert (
    sha256(SOURCE.read_bytes()).hexdigest()
    == "81b0b69251e744a246237fc0ab63f62e9291bbf12a91901d06f512bdaf59e977"
)
EDGE = PARENT / "mixed13cover/vertical.py"
assert (
    sha256(EDGE.read_bytes()).hexdigest()
    == "a9612861e23b56fb9e2a189946f45775798396b8e5f76e1d9558d5c456f0fbf2"
)
assert (
    sha256(EDGE.with_name("edges13.cpp").read_bytes()).hexdigest()
    == "60dbc5b5ad38d001d1485837d9fda5efb85b43ba29eef9e333f715624513827d"
)
Signed = run_path(str(EDGE))["Signed"]


def line(seq):
    return " ".join(map(str, seq)) + "\n"


def sizes(z):
    return (0, 0, *(sum(h for tag, h in z if tag & b) for b in (8, 16)))


class Hybrid:
    def __init__(self, exe):
        self.p = subprocess.Popen(
            [exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
        )
        self.g = None

    def band(self, m, terms):
        key = m, tuple((p, tuple(t), tuple(b)) for p, t, b in terms)
        if key not in self.cached:
            idx = len(self.cached)
            A, B, cap = FIELD["field"]["prepare"](13, m, terms, self.g)
            packet = [line([2, idx, m])]
            for h, cell in zip(
                BASE["scalar"](13, m, 160, self.g, multiplier=960),
                sorted(A),
                strict=True,
            ):
                packet.extend([line(10 * x for x in h), line(A[cell]), line(B[cell])])
            self.p.stdin.write("".join(packet))
            self.cached[key] = idx, cap
        return self.cached[key]

    def price(self, z, W, T, E, g):
        assert sum(h for tag, h in z) == 13 and len(z) <= 10
        assert len(W) == prod(h + 1 for tag, h in z)
        assert all(0 <= v[0] <= 3 for v in E + T)
        if self.g != g:
            self.cached = {}
            self.g = g
            self.p.stdin.write(line([1, g]))
        bands = [
            self.band(m, [row[1:] for row in T if row[0] == s])
            for s, m in enumerate(sizes(z))
        ]
        packet = [line([4, 4, 8, len(z), *(i for pair in z for i in pair)]), line(W)]
        for s, (idx, _) in enumerate(bands):
            subset = [r[1:] for r in E if r[0] == s]
            packet.append(line([idx, len(subset)]))
            for r in subset:
                assert len(r) == 11
                packet.append(line(r))
        self.p.stdin.write("".join(packet))
        self.p.stdin.flush()
        values = list(map(int, self.p.stdout.readline().split()))
        assert len(values) == 5
        total = sum(values) + sum(cap for idx, cap in bands)
        return 149847000 - (-(-total // 8192))

    def close(self):
        if self.p.poll() is None:
            self.p.stdin.write("0\n")
        self.p.stdin.close()
        assert self.p.stdout.read() == "" and self.p.wait() == 0


@contextmanager
def hybrid():
    obj = Hybrid(SOURCE.with_suffix(""))
    try:
        yield obj
    finally:
        obj.close()
