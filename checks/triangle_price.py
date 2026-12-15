"""Verify a conditional entropy inequality on the entire three-letter simplex."""

from fractions import Fraction as F
from functools import cache
from itertools import product, combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

Q = 2**30
UNIT = 10**15
DEN = 10**9
EDGES = list(combinations(range(3), 2))
K = ((0, 2, 2), (1, 0, 3), (1, 3, 0))
COST = 2000 * UNIT
OFFSET = 1148 * COST // 100000


def atanh(a, b):
    """Enclose UNIT times log(a/b) for b <= a <= 2b."""
    assert 0 < b <= a <= 2 * b
    u, v = a - b, a + b
    z, y = u, v
    low = 0
    for j in range(1, 36, 2):
        low += (2 * UNIT * z) // (j * y)
        z *= u * u
        y *= v * v
    assert 2 * UNIT * 9 < (37 * 8) * 3**37
    return low, low + 19


LOG2 = atanh(2, 1)


@cache
def neglog(b, a=DEN):
    """Enclose -UNIT times log(b/a) for 0 < b <= a."""
    assert 0 < b <= a
    shift = (a // b).bit_length() - 1
    pair = atanh(a, b << shift)
    return tuple(value + shift * bound for value, bound in zip(pair, LOG2))


def coefficients(row):
    assert len(row) == 27 and all(0 < value < DEN for value in row)
    costs = [(neglog(p), neglog(DEN - p)) for p in row]
    beta = [0, 0, 0]
    for j, winners in enumerate(product((0, 1), repeat=3)):
        for x in range(3):
            mu = 0
            intervals = []
            for h, edge in enumerate(EDGES):
                if x not in edge:
                    continue
                other = sum(edge) - x
                bit = edge.index(x)
                lo, hi = costs[3 + 3 * j + h][bit]
                lo, hi = 2000 * lo, 2000 * hi
                if bit == winners[h]:
                    t = (sorted({0, 1, 2} - {other})).index(x)
                    r, s = costs[other][t]
                    lo += 2027 * r
                    hi += 2027 * s
                mu += K[x][other] * hi
                intervals.append((lo - OFFSET * (other == 0), hi - OFFSET * (other == 0)))
            (a, b), (c, d) = intervals
            span = max(b - c, d - a)
            # All coefficients are upper bounds in units 1/(4*COST).
            beta[x] = max(beta[x], mu + (span * span + 32 * COST - 1) // (32 * COST))
    return beta


def vertex(point, beta):
    assert min(point) >= 0 and sum(point) == Q
    entropy = sum(v * neglog(v, Q)[0] for v in point if v)
    numerator = sum(c * v for c, v in zip(beta, point)) - 8000 * entropy
    numerator += 108 * (Q - point[0]) * LOG2[1]
    numerator += (5 * point[0] - Q) * (1435 * 8000 * UNIT // 500000)
    assert numerator <= 11528 * 8000 * UNIT * Q // 10**6, (point, numerator)
    return numerator


def verify(lines):
    full = ((Q, 0, 0), (0, Q, 0), (0, Q // 2, Q // 2))
    stack = [(full, 0)]
    leaves = splits = depth = 0
    worst = -(10**40)
    for line in lines:
        assert stack
        points, k = stack.pop()
        row = tuple(map(int, line.split()))
        if len(row) == 1:
            i = row[0]
            assert i in range(3)
            a, b, c = points[i:] + points[:i]
            assert all((u + v) % 2 == 0 for u, v in zip(a, b))
            mid = tuple((u + v) // 2 for u, v in zip(a, b))
            stack.extend([((mid, b, c), k + 1), ((a, mid, c), k + 1)])
            splits += 1
        else:
            beta = coefficients(row)
            worst = max(worst, *(vertex(p, beta) for p in points))
            leaves += 1
            depth = max(k, depth)
    assert not stack and splits == leaves - 1
    return leaves, depth, F(worst, 8000 * UNIT * Q)


def adverse(lines):
    i = next(i for i, row in enumerate(lines) if len(row.split()) == 27)
    for candidate in (
        lines[:-1],
        ["3"] + lines[1:],
        ["0 " * 27],
        lines + ["0"],
        lines[:i] + ["500000000 " * 27] + lines[i + 1 :],
    ):
        try:
            verify(candidate)
        except AssertionError:
            continue
        raise AssertionError("accepted corrupt partition or price")


def main():
    lines = Path(__file__).with_name("triangle-data.txt").read_text("ascii").splitlines()
    n, d, hi = verify(lines)
    print("triangle leaves, depth, maximum", n, d, hi)
    assert (n, d) == (1008, 27)
    adverse(lines)
    bound = F(11528, 10**6)
    total = F(neglog(2, 5)[1], UNIT) + bound
    goal = F(5 * neglog(1, 3)[0], 6 * UNIT)
    assert total + 16 * F(318, 10**8) < F(2027, 2000) * goal
    upper = total / F(2027, 2000)
    assert upper < goal - F(50, 10**6)
    assert upper < F(132073, 10**5) * F(LOG2[0], UNIT)
    assert 25 * (F(neglog(2, 5)[0], UNIT) - upper) > F(2 * neglog(2, 5)[1] - neglog(1, 6)[0], 2 * UNIT)
    print("robustness, slack and five negative controls passed")


if __name__ == "__main__":
    main()
