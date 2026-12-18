"""Signed mixed-candidate prices. Table construction stays in exact integers."""

from contextlib import contextmanager
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from base import (
    ROOT,
    field,
    scalar_table,
    parameters,
    N,
    scalar,
    read,
    certificate,
    say,
)


@contextmanager
def build():
    yield ROOT / "charged"


class Signed:
    def __init__(self, path):
        self.path = path

    def __enter__(self):
        self.child = subprocess.Popen(
            [self.path], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
        )
        self.grid = None
        return self

    def send(self, values):
        self.child.stdin.write(" ".join(map(str, values)) + "\n")

    def __exit__(self, *args):
        if self.child.poll() is None:
            self.send([0])
        self.child.stdin.close()
        assert self.child.stdout.read() == ""
        assert self.child.wait() == 0

    def band(self, m, f, terms):
        key = m, f, tuple((p, tuple(a), tuple(b)) for p, a, b in terms)
        if key not in self.cached:
            j = len(self.cached)
            add, sub, total = field["prepare"](N, m, terms, self.grid)
            self.send([2, j, m])
            for v, pair in zip(scalar_table(m, f, self.grid), sorted(add), strict=True):
                self.send(10 * x for x in v)
                self.send(add[pair])
                self.send(sub[pair])
            self.cached[key] = (j, total)
        return self.cached[key]

    def price(self, data, g, count=4, full=False):
        z, f, k, W, terms, edges = data
        assert sum(size for tag, size in z) == N and len(W) == prod(z)
        if self.grid != g:
            self.cached = {}
            self.grid = g
            self.send([1, g])
        bands = []
        for c in range(count):
            m = parameters(z, c)[0]
            bands.append(self.band(m, f, [q[1:] for q in terms if q[0] == c]))
        assert not full or not terms
        self.send(
            [4 if full else 3, count, k, len(z), *(n for pair in z for n in pair)]
        )
        self.send(W)
        for c, (ident, _) in enumerate(bands):
            selected = [q[1:] for q in edges if q[0] == c]
            assert all(len(q) == k + 3 for q in selected)
            self.send([ident, len(selected)])
            for row in selected:
                self.send(row)
        self.child.stdin.flush()
        out = list(map(int, self.child.stdout.readline().split()))
        assert len(out) == count + 1
        price = sum(out) + sum(c for ident, c in bands)
        return count * (f * 1000 - N * 781) * 250 - scalar.ceil(price, 1 << N)


def prod(z):
    result = 1
    for _, v in z:
        result *= v + 1
    return result


def improve(engine, mixed, controls=False):
    rows = read("triple.json.gz")
    seen = set()
    from base import shapes

    minima = []
    for i, (value, key, data) in enumerate(rows):
        key = tuple(key)
        assert key not in seen and key in mixed and value > mixed[key][0]
        seen.add(key)
        z, f, k, W, terms, edges = data
        assert f == 48 and list(map(tuple, z)) == [(a, b) for a, b in shapes(key) if b]
        raw = engine.price(data, 112, 3)
        assert raw >= 1000 * value, (value, key, raw)
        if controls and i % 40 == 0:
            assert raw == certificate(z, range(3), f, W, 112, k, terms, edges)
        minima.append(raw - 1000 * value)
        mixed[key] = value, None
    say(
        "charged triples",
        len(rows),
        "minimum above reported floor, billionths",
        min(minima),
    )


if __name__ == "__main__":
    from base import costs, screen, dispatch

    raw = read("basic.json.gz")
    pairs = costs(raw[2])
    mixed = costs(raw[4])
    with build() as exe, Signed(exe) as engine:
        improve(engine, mixed, True)
    with screen["Mark"]() as mark:
        for m in (1, 2):
            dispatch(mark, pairs, mixed, m, 1)
