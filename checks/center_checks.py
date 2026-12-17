"""Small exact comparisons for the shared predecessor and center calculations."""

from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
from random import Random
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled")

quartet = run_path(str(Path(__file__).with_name("quartet.py")))
three = quartet["three"]


def price_test():
    # One price for the entire budget, never one allowance per class.
    random = Random(3997)
    count = 0
    for g in range(2, 12):
        for width in (1, 2, 3, 4, 8):
            for _ in range(8):
                sizes = [random.randrange(1, 5) for _ in range(width)]
                y = [sorted(random.choices(range(31), k=g)) for _ in sizes]
                values = three["pay"](sizes, y)
                for i, actual in enumerate(values):
                    j = min(i + 1, g - 1)
                    slopes = {F(0)}
                    for row in y:
                        for a in range(j, g):
                            slopes.update(F(row[b] - row[a], b - a) for b in range(a + 1, g))
                    upper = min(
                        (s * (g - i) + sum(w * max(row[b] - s * (b - j) for b in range(j, g))
                         for w, row in zip(sizes, y, strict=True))) / sum(sizes) for s in slopes)
                    assert actual == -(-upper.numerator // upper.denominator)
                    count += 1
    print("Verified by price enumeration", count)


def bins():
    # At each label use an arbitrary mixture of indicators of subcubes,
    # containing independently specified forbidden low and high registers.
    random = Random(2603)
    count = fees = 0
    for n in range(1, 7):
        N = 2**n
        for trial in range(30):
            centers = 0, random.randrange(N), random.randrange(N)
            points = [tuple((x ^ c).bit_count() for c in centers) for x in range(N)]
            g = 8 + trial % 3
            ranks = [[random.randrange(40) for _ in range(g)] for _ in range(n + 1)]
            if trial % 2:
                ranks[0] = [0] * g
            ranks[n][-1] += 1
            fee = {}
            for x, y in combinations_with_replacement(range(n + 1), 2):
                fee[x, y] = fee[y, x] = random.randrange(20)
            expected = sum(max(fee[a, b], fee[b, c], fee[a, c]) for a, b, c in points)
            direct = [0] * N
            bound = expected
            for i in range(3):
                left, right = (i + 1) % 3, (i + 2) % 3
                ds = (points[centers[i]][left], points[centers[i]][right],
                      points[centers[left]][right])
                residual, total, _, _ = three["residual"](n, ds, ranks, fee)
                assert total == expected
                bound += residual
                subs = [(0, 0)] + [(random.randrange(N), random.randrange(N)) for _ in range(6)]
                actual = 0
                for x in range(N):
                    a, b, c = points[x]
                    u = x ^ centers[i]
                    hit = sum(not ((u & h) or (~u & lo)) for h, lo in subs)
                    reward = ranks[points[x][i]][min(g - 1, g * hit // len(subs))]
                    actual += max(0, reward - max(fee[a, b], fee[b, c], fee[a, c]))
                    direct[x] = max(direct[x], reward)
                assert actual <= residual
                count += N
            assert sum(direct) <= bound
            fees += expected
    print("Subcube orientation choices and total fees", count, fees)


if __name__ == "__main__":
    price_test()
    bins()
