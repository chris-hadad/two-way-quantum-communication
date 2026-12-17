"""Single-reply costs with subset averaging. Run python3 -BS mixed_22.py."""

from fractions import Fraction as F
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

N = 22
TARGET = 15
ONE = {11: 2600, 12: 4300, 13: 3000}
TWO = {10: 1000, 11: 1500, 12: 600}
lam, f = F(965, 1000), F(77, 1000)
helper = run_path(
    str(Path(__file__).resolve().parent / "transfer.py")
)
common = helper["common"]
D = common["D"]
ceil = common["ceil"]
parents = common["parents"]
h = common["cap"](f, lam)
unit = D * 2**N
micro = unit // 10**6
goal = unit * (f - F(781 * N, 10**6)) / 4
assert D == 10**12 and unit % 10**6 == 0 and goal.denominator == 1
goal = int(goal)


def factor(t):
    assert (TARGET + 1) // 2 <= t <= TARGET
    return F(t, TARGET)


def add(row, price, cap):
    """Pay at the target, rounding upward on the lower bin edge."""
    G = len(row)
    out = []
    for i, value in enumerate(row):
        charge = price * min(cap, F(G - i, G))
        out.append(value + ceil(charge.numerator, charge.denominator))
    return out


def subtract(row, linear, price, cap):
    """The deduction has a linear branch and a constant branch."""
    constant = price * cap // 1
    return [max(v - constant, w) for v, w in zip(row, linear, strict=True)]


def one(grid=8192, ratio=factor):
    r = N - 1
    cap = F(3, 5)
    prices = {t: a * (micro // 2) for t, a in ONE.items()}
    assert micro % 2 == 0
    target = sum(price * ratio(t) for t, price in prices.items())
    low = high = [0] * grid
    for k in range(r + 1):
        a = lam * F(4, 5) ** r * F(2, 5) * F(3, 2) ** k
        if k:
            low = parents(low, k)
            old = high
            high = parents(old, k)
            if k in prices:
                price = prices[k]
                linear = helper["short"]["charged"](old, k, price)
                high = subtract(high, linear, price, cap * ratio(k))
        low = helper["add_level"](low, comb(r, k), a, grid, h)
        high = helper["add_level"](high, comb(r, k), 4 * a, grid, h)
        if k == TARGET:
            low = add(low, target, cap)
    return max(low) + max(high)


def two(grid=512, ratio=factor):
    r = N - 2
    cap = F(4, 5)
    target = sum(rate * ratio(t) for t, rate in TWO.items())
    previous = {}
    visited = set()
    for k in range(N + 1):
        current = {}
        for j in range(max(0, k - r), min(k, 2) + 1):
            t = k - j
            a = lam * F(4, 5) ** r * F(2, 5) ** 2 * F(3, 2) ** t * 4**j
            x, y = previous.get(j), previous.get(j - 1)
            row = common["transition"](x, y, t, j) if k else [0] * grid
            if j == 2 and t in TWO:
                price = helper["scaled_price"](N, t, j, TWO[t]) // 1
                linear = helper["linear_two"](x, y, t, j, price)
                row = subtract(row, linear, price, cap * ratio(t))
                visited.add((t, j))
            row = helper["add_level"](row, comb(N, k), a, grid, h)
            if (t, j) == (TARGET, 1):
                price = helper["scaled_price"](N, t, j, target)
                row = add(row, price, cap)
                visited.add((t, j))
            current[j] = row
        previous = current
    assert visited == {(t, 2) for t in TWO} | {(TARGET, 1)}
    assert list(previous) == [2]
    return max(previous[2])


def verify():
    s = common["CHAIN"](lam * F(4, 5) ** N, N, h, 8192)
    costs = [one(), two()]
    for k in range(3, N + 1):
        costs.append(common["joint_shape"](N, k, lam, h, 256 if k == 3 else 64))
    assert len(costs) == N
    assert s < goal + 1542 * micro
    assert max(costs) < goal - 1565 * micro
    margins = [
        (4 * goal - b * s - (4 - b) * max(costs)) * 10**9 // unit for b in range(3)
    ]
    assert min(margins) > 46000
    print("Height upper in trillionths", h)
    print(
        "Mean upper billionths at 0,1,2,3 or more",
        *(ceil(x * 10**9, unit) for x in (s, costs[0], costs[1], max(costs[2:]))),
    )
    print(
        "Excess upper billionths by singleton count",
        *(ceil((x - goal) * 10**9, unit) for x in [s, *costs]),
    )
    print("Margins in billionths at 0,1,2 balanced candidates", margins)


if __name__ == "__main__":
    verify()
