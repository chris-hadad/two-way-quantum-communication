"""A limitation of the conditional drift method, checked independently of any optimizer."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from math import comb, isqrt
from pathlib import Path

if not __debug__:
    raise SystemExit("Run with assertions enabled")

G = 96
Q = 10**16
EXTRA = F(1, 10**7)
PIN = "26ae78502da1d30d69e12ef18c5901a4918957e4413145c2c6721d023b84bbe0"


def up(x):
    return F(-(-x * Q // 1), Q)


def series(x):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    s = 2 * sum(z**j / j for j in range(1, 40, 2))
    return F(s * Q // 1, Q), up(s + 2 * z**41 / (41 * (1 - z**2)))


LN2 = series(F(2))


def log_hi(x):
    assert x > 0
    k = 0
    while x > 2:
        x /= 2
        k += 1
    while x < 1:
        x *= 2
        k -= 1
    return series(x)[1] + k * LN2[int(k >= 0)]


def root_lo(x):
    return F(isqrt(x * Q**2 // 1), Q)


def probe(n, k, i, m, weight, grid=G):
    """Intercept and slope for one legal box considered in isolation."""
    assert 0 <= k <= n and 1 <= i <= grid and 0 <= weight <= 10**10
    size = 3**k * 2**(n - k)
    v = size * F(2, 5)**n
    p, r, xi = F(m, size), F(weight, 10**10), F(i, grid)
    assert 0 < p <= xi <= 1
    if p == 1:
        assert xi == r == 1
        return log_hi(1 / v), v - 1
    # Lower bounds on the two squared amplitudes relative to uniform.
    a = (1 - xi) * (1 - p) / p
    high = xi + a + 2 * root_lo(xi * a)
    intercept = slope = F(0)
    if r:
        assert high > 0
        intercept = r * log_hi(r / (p * v))
        slope = r / high
    if r < 1:
        b = (1 - xi) * p / (1 - p)
        low = xi + b - 2 * (root_lo(xi * b) + F(1, Q))
        assert low > 0
        intercept += (1 - r) * log_hi((1 - r) / ((1 - p) * v))
        slope += (1 - r) / low
    return up(intercept), up(v * slope - 1)


def flow(n, records):
    """Read a backwards policy, propagate exact mass and charge every positive move."""
    origin = 2 * n - 1
    assert records[0][0] == origin
    remaining = Counter({(origin, records[0][1]): F(1)})
    reach, choice, mean = Counter(), Counter(), Counter()
    previous = origin
    for code, i, select, *moves in records:
        assert 0 <= code <= previous and 1 <= i <= G and select in (0, 1)
        previous = code
        marked, t = divmod(code, n)
        k = t + marked
        mass = remaining.pop((code, i))
        assert mass > 0
        reach[code] += mass
        mean[code] += mass * F(i, G)
        if select:
            choice[code, i] += mass
        budget = F(G - i)
        for multiplicity, shift in ((t, 1), (marked, n)):
            if not multiplicity:
                continue
            a, b, num, den, *moves = moves
            assert 0 <= num < den and 1 <= a <= G
            assert (num == 0 and b == 0) or (num > 0 and 1 <= b <= G)
            for j, part in ((a, F(den - num, den)), (b, F(num, den))):
                if part:
                    remaining[code - shift, j] += mass * multiplicity * part / k
                    budget -= multiplicity * part * max(0, j - i)
        assert not moves and budget >= 0
    assert not remaining
    for code in range(2 * n):
        j, t = divmod(code, n)
        assert reach[code] == F(comb(n - 1, t), comb(n, t + j))
        mean[code] /= reach[code]
    return choice, mean


def verify(row):
    n, mix, probes = row["n"], row["mix"], row["probes"]
    assert 7 <= n <= 22
    numbers = {(k, i): probe(n, k, i, m, r) for k, i, m, r in probes}
    assert len(numbers) == len(probes)
    total = sum(w for w, _ in mix)
    votes, used = Counter(), set()
    averages = Counter()
    claimed = cost = slope = F(0)
    for weight, records in mix:
        assert weight > 0
        choice, mean = flow(n, records)
        for code, xi in mean.items():
            averages[code] += F(weight, total) * ((1 - EXTRA) * xi + EXTRA / G)
        for (code, i), mass in choice.items():
            j, t = divmod(code, n)
            k = t + j
            unit = F(weight, total) * mass * comb(n, k)
            votes[code] += unit / comb(n - 1, t)
            c, b = numbers[k, i]
            used.add((k, i))
            actual = 4 * (1 - EXTRA) * unit / 2**n
            claimed += actual
            cost += actual * c
            slope += actual * b
    assert used == numbers.keys()
    t = n // 2 - 1
    here = averages[n + t]
    excess = (n - 1 - t) * (averages[n + t + 1] - here) - (1 - here)
    assert excess > F(".884")

    # Supply the remaining probability at each orientation, including a
    # repeated rank when n is odd. All four vertices use the same mixture.
    leftover = F(0)
    for t in range(n):
        mass = sum(votes[x + n * j] for x in (t, n - 1 - t) for j in (0, 1))
        assert abs(mass - 1) < F(1, 10**8)
        gap = 1 - (1 - EXTRA) * mass
        assert 0 <= gap <= 4 * EXTRA
        leftover += F(comb(n - 1, t), 2**(n - 1)) * gap
    assert claimed + leftover == 1
    for k in range(n + 1):
        c, b = probe(n, k, 1, 1, 10**10)
        assert c < 21 and b < -F(99, 100)
    cost += 21 * leftover
    slope -= F(99, 100) * leftover
    assert slope < -F(1, 10**8)
    target = n * (-log_hi(F(2, 5)) - F(5, 6) * log_hi(F(3)))
    assert target - cost > F(".000040")
    print(n, len(mix), len(probes), "intercept upper in billionths",
          -(-cost * 10**9 // 1), "gap lower in billionths", (target - cost) * 10**9 // 1,
          "upward violation in millionths", excess * 10**6 // 1)
    return target - cost


def data():
    raw = Path(__file__).with_name("drift.json").read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("Changed drift witness")
    result = json.loads(raw)
    assert [row["n"] for row in result] == list(range(7, 23))
    return result


if __name__ == "__main__":
    rows = data()
    worst = min(verify(row) for row in rows)
    print("Lengths, policies, states and scalar pairs", len(rows), sum(len(x["mix"]) for x in rows),
          sum(len(nodes) for row in rows for _, nodes in row["mix"]), sum(len(x["probes"]) for x in rows))
    print("Least separation in billionths", worst * 10**9 // 1)
