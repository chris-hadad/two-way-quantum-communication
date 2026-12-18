"""Cross-check exact signed C++ values, including negative intermediate scores."""

from pathlib import Path
from random import Random
from runpy import run_path
from itertools import product
import subprocess

if not __debug__:
    raise SystemExit("Assertions required")
HERE = Path(__file__).resolve().parent
base = run_path(str(HERE / "basic.py"))
signed = base["signed"]
field = signed["fields"]
rnd = Random(907)


def sample(z, powers, interacting):
    dims = [d for h, d in z]
    nodes = list(field["states"](dims))
    axis = dims.index(max(dims))
    W = [rnd.randrange(160000001) for _ in nodes]
    P = []
    E = []
    for c in range(4):
        count = sum(d for h, d in z if c >= 2 and h & (2 << c))
        size = (16 - count) * (count + 1)
        for a in powers:
            P.append(
                [
                    c,
                    a,
                    [rnd.randrange(-2000000, 2000001) for _ in range(size)],
                    [rnd.randrange(2000001) for _ in range(size)],
                ]
            )
        if interacting:
            for i, v in enumerate(nodes):
                for h, k in enumerate(v):
                    if h != axis and k and rnd.randrange(3) == 0:
                        q = [0] + sorted(rnd.randrange(50000001) for _ in range(9))
                        E.append([c, i, h, *q])
    return [z, 160, 9, W, P, E]


def order_tests():
    shapes = [
        [(3, 2), (6, 12), (29, 1)],
        [(1, 1), (6, 12), (17, 1), (20, 1)],
        [(6, 12), (21, 3)],
        [(1, 2), (3, 10), (11, 1), (18, 2)],
    ]
    count = 0
    with signed["Signed"]() as engine:
        for z, (p, interacting), g in product(
            shapes, [((), False), ((), True), ((1, 3, 8), True)], (11, 32)
        ):
            row = sample(z, p, interacting)
            assert engine.four(row, g) == field["four"](row, g, multiplier=960)
            count += 1
        for raw in ["1100", "16 0", "16 1 0", "6 1 16 0 16", "7 1 8 32 15", "0 2"]:
            answer = subprocess.run(
                [engine.exe], input=raw + "\n", text=True, capture_output=True
            )
            assert answer.returncode == 2 and "Invalid" in answer.stderr
    print("Exact signed comparisons", count)


def component_tests():
    count = 0
    for n in (4, 5):
        for m in range(n + 1):
            r = n - m
            q = list(product(range(r + 1), range(m + 1)))
            theta = [rnd.randrange(-10000, 10000) for _ in q]
            beta = [rnd.randrange(10001) for _ in q]
            price = dict(zip(q, theta))
            drift = dict(zip(q, beta))
            low = 0
            for rules in product(*([(-1, 0, 1)] * r + [(-1, 0)] * m)):

                def passed(word):
                    return all(d < 0 or d == x for d, x in zip(rules, word))

                total = 0
                for bits in product((0, 1), repeat=n):
                    idx = sum(bits[:r]), sum(bits[r:])
                    if passed(bits):
                        total += price[idx]
                    else:
                        for h, x in enumerate(bits):
                            if x and passed(bits[:h] + (0,) + bits[h + 1 :]):
                                total += drift[idx]
                low = max(low, total)
                count += 1
            assert low == field["prepare"](n, m, [(1, theta, beta)], 8)[2]
    print("Literal powered component checks", count)


if __name__ == "__main__":
    component_tests()
    order_tests()
