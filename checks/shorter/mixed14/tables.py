"""Integer data for fourteen-site comparisons."""

from fractions import Fraction as F
import contextlib
import functools
import math
import itertools
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scalar import rewards

N = 14


def say(*args):
    print(*args, flush=True)


@contextlib.contextmanager
def executable():
    yield Path(__file__).with_name("chains")


@functools.cache
def negative_log(q):
    """Enclose -log(q) for 0<q<=1."""
    assert 0 < q <= 1
    if q < F(1, 2):
        n = 0
        while q < F(1, 2):
            q *= 2
            n += 1
        return tuple(a + n * b for a, b in zip(negative_log(q), negative_log(F(1, 2))))
    x = (1 - q) / (1 + q)
    lower = 2 * sum(x**k / k for k in range(1, 40, 2))
    return lower, lower + 2 * x**41 / (41 * (1 - x * x))


def words(nums):
    return " ".join(map(str, nums)) + "\n"


def table(i, m, grid, fee=48, use=False, n=N, lam=975):
    yield words([1, i, n, m, grid, int(use)])
    for t in range(n - m + 1):
        for j in range(m + 1):
            yield words(rewards(n, m, t, j, grid, fee, lam))


def run(exe, commands):
    data = "".join(commands) + "0\n"
    out = subprocess.run([exe], input=data, capture_output=True, text=True)
    if out.returncode:
        raise RuntimeError(out.returncode, out.stderr[-1000:])
    results = out.stdout.splitlines()
    code, states, rows = results.pop().split()
    assert code == "END"
    say(
        "input bytes",
        len(data),
        "output bytes",
        len(out.stdout),
        "states",
        states,
        "distinct rows",
        rows,
    )
    return [tuple(map(int, line.split())) for line in results]


def job(z, records, W=None, special=None):
    head = [3, len(z), *z, len(records), *itertools.chain.from_iterable(records)]
    if W is not None:
        assert len(W) == math.prod(v + 1 for v in z)
        return words(head + [0, *W])
    if special is not None:
        return words(head + [1, special])
    return words(head + [2])


def cases(z):
    axes = [range(v + 1) for v in z[::-1]]
    return (v[::-1] for v in itertools.product(*axes))


def fair(z, W):
    return sum(
        w * math.prod(math.comb(a, h) for a, h in zip(z, j))
        for j, w in zip(cases(z), W, strict=True)
    )
