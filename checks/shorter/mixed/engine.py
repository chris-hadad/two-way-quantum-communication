"""Common charged-ordering calculation in units of 1/D."""

from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path
import subprocess

if not __debug__:
    raise SystemExit("Assertions required")
ROOT = Path(__file__).resolve().parent
BASE = ROOT.parents[1]
for file, digest in (
    (
        "projections.py",
        "d8bf94db63d089351f26aeffa60e54c520952e150e8803700809cd1861bb143f",
    ),
    (
        "affine_refunds.py",
        "7f3aa0fe179a90b6fb5e51bd4e4a5bbfd2433585b0e641772c7a5d84a9cc879f",
    ),
):
    assert sha256((BASE / file).read_bytes()).hexdigest() == digest
affine = run_path(str(BASE / "affine_refunds.py"))
D = 10**8
assert affine["D"] == 100 * D


def up(x, y):
    return -(-x // y)


def ceil(x):
    return up(x.numerator, x.denominator)


@lru_cache(maxsize=40)
def scalar(n, m, f, grid, shift=F(1), multiplier=960):
    lam = F(multiplier, 1000)
    h = affine["cost"](lam, F(f, 1000))
    scale = lam * shift * F(4, 5) ** (n - m) * F(2, 5) ** m
    assert h <= 19 * affine["Q"] // 100 and scale > 0
    return [
        [up(v, 100) for v in affine["row"](scale * F(3, 2) ** t * 4**j, h, grid)]
        for t in range(n - m + 1)
        for j in range(m + 1)
    ]


class Engine:
    def __init__(self):
        self.process = None
        self.orderings = self.active = self.cells = 0

    def __enter__(self):
        self.exe = str(ROOT / "order")
        return self

    def __exit__(self, *args):
        self.close()

    def close(self):
        if self.process is None:
            return
        self.send([0, 0])
        self.process.stdin.close()
        assert self.process.stdout.read() == ""
        assert self.process.wait() == 0
        self.process = None

    def send(self, row):
        self.process.stdin.write(" ".join(map(str, row)) + "\n")

    def start(self, n, m, f, grid, shift=F(1), multiplier=960):
        table = scalar(n, m, f, grid, shift, multiplier)
        if self.process is None:
            self.process = subprocess.Popen(
                [self.exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
            )
        else:
            self.send([0])
        self.n, self.m, self.grid = n, m, grid
        self.send([1, n, m, grid])
        for row in table:
            self.send(row)

    def prices(self, charges, additions):
        data = [2]
        for t in range(self.n - self.m + 1):
            for j in range(self.m + 1):
                rate, cap = charges.get((t, j), (0, 0))
                extra = additions.get((t, j), [])
                assert len(extra) in (0, self.grid + 1)
                data.extend(
                    [
                        rate * (t + j) // self.grid,
                        (rate * cap) // 1,
                        int(bool(extra)),
                        *extra,
                    ]
                )
        self.send(data)

    def order(self, dims, fees):
        dims = [d for d in dims if d]
        assert sum(dims) == self.n and (not self.m or dims[-1] == self.m)
        size = 1
        for v in dims:
            size *= v + 1
        assert len(fees) == size
        self.send([1, len(dims), *dims, *fees])
        self.process.stdin.flush()
        value, total, cells = map(int, self.process.stdout.readline().split())
        self.orderings += 1
        self.active += cells
        self.cells += size
        return value, total


def states(dims):
    return (rev[::-1] for rev in product(*(range(v + 1) for v in dims[::-1])))


def dose(n, m, t, j, a):
    return F(2**n * D * comb(n, t + j), 10**6 * comb(n - m, t) * comb(m, j)) * a


def apply(engine, K, cap, rates, j, mode=None):
    n, m, grid = engine.n, engine.m, engine.grid
    assert 0 < cap <= 1 and 0 <= j <= m
    assert all(K + 1 <= 2 * t <= 2 * K for t in rates)
    assert not (grid * cap) % 1
    charges, additions = {}, {}
    if mode != "low":
        charges = {
            (t, j): (dose(n, m, t, j, price), cap * t / K) for t, price in rates.items()
        }
    if mode != "high":
        j0 = 0 if mode == "low" else j - 1
        assert 0 <= j0 <= m
        amount = dose(n, m, K, j0, sum(F(t, K) * p for t, p in rates.items()))
        additions[K, j0] = [
            ceil(amount * min(cap, F(grid - i, grid))) for i in range(grid + 1)
        ]
    engine.prices(charges, additions)
