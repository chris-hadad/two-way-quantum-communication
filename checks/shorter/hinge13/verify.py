"""Exact thirteen-copy full-order checks with signed prices in both directions."""

import contextlib
import functools
import gzip
import hashlib
import itertools
import json
import math
import pathlib
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "mixed14"))
from scalar import rewards, ceil

HERE = pathlib.Path(__file__).resolve().parent
N = 13
D = 10**9
BANK = D << N
EXPECTED = {
    (0, 1, 0, 9, 0, 2, 1, 0),
    (0, 1, 0, 9, 1, 1, 1, 0),
    (0, 1, 1, 10, 0, 1, 0, 0),
    (0, 1, 0, 10, 0, 1, 0, 1),
    (0, 1, 0, 8, 0, 3, 1, 0),
    (0, 1, 0, 9, 0, 2, 0, 1),
    (0, 1, 0, 9, 1, 2, 0, 0),
    (0, 1, 1, 9, 0, 1, 1, 0),
    (0, 3, 0, 9, 0, 1, 0, 0),
    (0, 2, 0, 9, 0, 2, 0, 0),
    (0, 1, 0, 8, 0, 2, 2, 0),
    (0, 1, 0, 8, 1, 2, 1, 0),
    (0, 1, 0, 7, 0, 5, 0, 0),
    (0, 1, 0, 7, 0, 4, 1, 0),
    (0, 2, 0, 8, 0, 3, 0, 0),
    (0, 1, 0, 8, 0, 3, 0, 1),
    (0, 1, 0, 8, 0, 4, 0, 0),
    (0, 2, 0, 9, 0, 1, 1, 0),
    (0, 1, 0, 7, 0, 4, 0, 1),
    (0, 2, 0, 9, 0, 1, 0, 1),
    (0, 1, 0, 6, 0, 6, 0, 0),
    (0, 2, 0, 7, 0, 4, 0, 0),
    (0, 2, 0, 9, 2, 0, 0, 0),
    (0, 1, 0, 6, 0, 5, 0, 1),
    (0, 2, 0, 6, 0, 5, 0, 0),
}


def words(xs):
    return " ".join(map(str, xs)) + "\n"


def say(*args):
    print(*args, flush=True)


@contextlib.contextmanager
def compile_engine():
    yield HERE / "hinge"


def patterns(z):
    return (x[::-1] for x in itertools.product(*(range(v + 1) for h, v in z[::-1])))


def subcube(theta, minus, plus):
    best = 0
    for a in range(N + 1):
        for b in range(N + 1 - a):
            cost = 0
            for u in range(N - a - b + 1):
                k = u + b
                item = theta[k]
                if a:
                    item += a * minus[k + 1]
                if b:
                    item += b * plus[k - 1]
                cost += math.comb(N - a - b, u) * item
            best = max(best, cost)
    return best


@functools.cache
def powers(p, g):
    assert 1 <= p <= 32
    return [
        (
            min(
                (2 * a + 1) ** (p - 1) * (p * 2 * i - (p - 1) * (2 * a + 1))
                for a in (i - 1, i)
                if 0 <= a < g
            ),
            (2 * i) ** p,
        )
        for i in range(g + 1)
    ]


def shifts(terms, g):
    def zero():
        return [[0] * (g + 1) for k in range(N + 1)]

    current, down, up = zero(), zero(), zero()
    cap = 0
    for p, theta, minus, plus in terms:
        for row in (theta, minus, plus):
            assert len(row) == N + 1 and all(type(v) is int for v in row)
        assert min(minus + plus) >= 0
        cap += subcube(theta, minus, plus)
        den = (2 * g) ** p
        bounds = powers(p, g)
        for k in range(N + 1):
            t = k * minus[k] + (N - k) * plus[k] - theta[k]
            for i, (lower, higher) in enumerate(bounds):
                current[k][i] += ceil(t * (higher if t >= 0 else lower), den)
                down[k][i] += lower * minus[k] // den
                up[k][i] += lower * plus[k] // den
    return cap, current, down, up


class Engine:
    def __init__(self, exe, g, fee=160):
        self.exe = exe
        self.g = g
        self.fee = fee

    def __enter__(self):
        self.child = subprocess.Popen(
            [self.exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
        )
        self.send([self.g])
        for k in range(N + 1):
            self.send(10 * v for v in rewards(N, 0, k, 0, self.g, self.fee, 960))
        return self

    def __exit__(self, *args):
        if self.child.poll() is None:
            self.send([0])
        self.child.stdin.close()
        assert self.child.stdout.read() == "" and self.child.wait() == 0

    def send(self, values):
        self.child.stdin.write(words(values))

    def assess(self, data):
        z, f, K, W, E, T = data
        assert f == self.fee and K > 0 and sum(m for h, m in z) == N
        assert all(0 <= h < 8 and m > 0 for h, m in z)
        assert len(W) == math.prod(m + 1 for h, m in z)
        assert all(0 <= c < 4 and len(v) == K + 1 for c, i, h, *v in E)
        assert all(0 <= c < 4 for c, *v in T)
        self.send([K, len(z), *(x for item in z for x in item), *W])
        total = 0
        for c in range(4):
            terms = [q[1:] for q in T if q[0] == c]
            self.send([int(bool(terms))])
            if terms:
                cap, A, B, C = shifts(terms, self.g)
                total += cap
                for k in range(N + 1):
                    for arr in (A, B, C):
                        self.send(arr[k])
            edges = [q[1:] for q in E if q[0] == c]
            self.send([len(edges)])
            for q in edges:
                self.send(q)
        self.child.stdin.flush()
        costs = list(map(int, self.child.stdout.readline().split()))
        assert len(costs) == 5
        check = sum(
            math.prod(math.comb(r, x) for (_, r), x in zip(z, v)) * w
            for v, w in zip(patterns(z), W, strict=True)
        )
        assert check == costs[0]
        return ((f * 1000000 - 781000 * N) << N) - sum(costs) - total


def schedules():
    pinned = (HERE / "digests.json").read_bytes()
    assert (
        hashlib.sha256(pinned).hexdigest()
        == "af5a7ce9da157733ea57cbe624d074914d2c3a7da5cf7f23604aff7604b26eb5"
    )
    pins = json.loads(pinned)
    for path, (compressed, plain, length) in sorted(pins.items()):
        data = (HERE / path).read_bytes()
        assert hashlib.sha256(data).hexdigest() == compressed
        buf = gzip.decompress(data)
        assert len(buf) == length and hashlib.sha256(buf).hexdigest() == plain
        yield from json.loads(buf)


def geometry(z):
    counts = dict(z)
    assert len(counts) == len(z) and list(counts) == sorted(counts)
    assert all(type(h) is int and type(m) is int and 0 <= h < 8 and m > 0 for h, m in z)
    assert sum(counts.values()) == N
    return tuple(counts.get(h, 0) for h in range(8))


def ledger():
    """Recompute one positive integer numerator per complete count vector."""
    seen = {}
    with compile_engine() as exe:
        for key, rows in itertools.groupby(schedules(), key=lambda v: (v[1], v[3][1])):
            g, fee = key
            assert fee == 160
            with Engine(exe, g, fee) as engine:
                for _, G, stored, data in rows:
                    counts = geometry(data[0])
                    assert counts in EXPECTED and counts not in seen
                    actual = engine.assess(data)
                    assert actual == stored and actual >= 5000 * (1 << N)
                    seen[counts] = actual
                    say(counts, actual, "/", BANK, "nats")
    assert set(seen) == EXPECTED and len(seen) == 25
    return seen


def main():
    seen = ledger()
    say(
        "credited count vectors",
        len(seen),
        "least margin",
        min(seen.values()),
        "/",
        BANK,
    )


if __name__ == "__main__":
    main()
