"""Certificates on shared orientations. Run python3 -BS competing.py."""

from fractions import Fraction as F
from itertools import accumulate, combinations_with_replacement, product
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled")

projection = run_path(str(Path(__file__).parent / "projections.py"))
D = projection["D"]
parents = projection["parents"]
rewards = projection["rewards"]
CHAIN = projection["chain"]
assert D == 10**12

# Coefficients in thousandths, row d//2 for center distance d.
# Equal parity (15,15), (15,17), (16,16), (16,18), (17,17), (18,18).
EVEN = (
    (40, 0, 40, 0, 40, 50),
    (40, 0, 50, 10, 50, 40),
    (50, 10, 50, 20, 50, 50),
    (60, 20, 50, 20, 50, 50),
    (60, 20, 50, 30, 50, 40),
    (30, 10, 50, 30, 20, 10),
    (50, 50, 60, 30, 50, 50),
    (40, 50, 60, 40, 40, 50),
    (30, 50, 60, 30, 40, 30),
    (20, 40, 60, 40, 30, 20),
)
# Opposite parity (15,16), (16,17), (17,18).
ODD = (
    (70, 30, 50),
    (60, 30, 50),
    (50, 20, 30),
    *((50, 30, 30),) * 4,
    *((40, 60, 10),) * 3,
)


def fees(n, d):
    if n == 30:
        t = 40 if d <= 4 else 50 if d <= 10 else 60 if d <= 16 else 65
        values = {(16, 17): 40, (17, 17): t, (17, 18): 30}
    elif n == 28:
        if d % 2:
            keys = [(15, 16), (16, 17), (17, 18)]
            values = dict(zip(keys, ODD[d // 2], strict=True))
        else:
            keys = [(15, 15), (15, 17), (16, 16), (16, 18), (17, 17), (18, 18)]
            values = dict(zip(keys, EVEN[d // 2], strict=True))
    else:
        raise ValueError(n)
    return {(x, y): D // 1000 * v for (a, b), v in values.items() for x, y in ((a, b), (b, a))}


def ceil(x, y):
    return -(-x // y)


def cap(f, lam):
    # h = f + lambda - 1 - log(lambda), to 12 decimals, rounded up.
    z = 1 - lam
    assert 0 < z < 1
    h = f + sum(z**k / k for k in range(2, 12)) + z**12 / (12 * (1 - z))
    g = ceil(h.numerator * D, h.denominator)
    assert g * 100 <= 19 * D
    return g


def insert(hull, y, j):
    # Nondecreasing upper concave hull of the suffix starting at j.
    while len(hull) > 1:
        a, b = hull[-2:]
        if (y[a] - y[b]) * (b - j) < (y[b] - y[j]) * (a - b):
            break
        hull.pop()
    hull.append(j)


def transition(left, right, a, b):
    """Two predecessor classes of sizes a and b, one shared budget."""
    k = a + b
    if not a:
        return parents(right, k)
    if not b or left is right:
        return parents(left, k)
    x = list(accumulate(left, max))
    y = list(accumulate(right, max))
    G = len(x)
    assert len(y) == G
    first, second = [G - 1], [G - 1]
    result = [ceil(a * x[-1] + b * y[-1], k)] * G
    for i in range(G - 3, -1, -1):
        j = i + 1
        insert(first, x, j)
        insert(second, y, j)
        budget = G - i
        if budget >= k * (G - 1 - j):
            continue
        m, h = len(first) - 1, len(second) - 1
        value = a * x[j] + b * y[j]
        while budget:
            assert m or h
            if m:
                p, q = first[m], first[m - 1]
                dx, lx = x[q] - x[p], q - p
            if h:
                p, q = second[h], second[h - 1]
                dy, ly = y[q] - y[p], q - p
            if not h or (m and dx * ly >= dy * lx):
                step, gain, width = a * lx, dx, lx
                m -= 1
            else:
                step, gain, width = b * ly, dy, ly
                h -= 1
            used = min(step, budget)
            value += ceil(gain * used, width)
            budget -= used
        result[i] = ceil(value, k)
    return result


def centers(n, d, rows, charge):
    """One end of an edge, including half of its common cutoff."""
    previous = {}
    half = 0
    for k, row in enumerate(rows):
        if not max(row) and not previous:
            assert not any(i == k and v for (i, _), v in charge.items())
            continue
        current, known = {}, {}
        size = comb(n, k)
        for j in range(max(0, k + d - n), min(k, d) + 1):
            fee = charge.get((k, k + d - 2 * j), 0)
            if fee:
                half += comb(d, j) * comb(n - d, k - j) * fee
            x, y = previous.get(j), previous.get(j - 1)
            # Identical subproblems can share a bound. Keep both predecessors
            # alive for this entire level. Their arrays are never mutated.
            key = (id(x), id(y), fee, 0 if x is y or not x or not y else j)
            if key not in known:
                old = transition(x, y, k - j, j) if previous else [0] * len(row)
                known[key] = [s + size * max(0, v - fee) for s, v in zip(old, row, strict=True)]
            current[j] = known[key]
        previous = current
    assert list(previous) == [d]
    assert half % 2 == 0
    return max(previous[d]) + half // 2


def joint_shape(n, m, lam, h, G):
    """All positions in the same random order. Mark the singleton cuts."""
    previous = {}
    a = lam * F(4, 5) ** (n - m) * F(2, 5) ** m
    for k in range(n + 1):
        current = {}
        for j in range(max(0, k + m - n), min(m, k) + 1):
            value = a * 4**j * F(3, 2) ** (k - j)
            x, y = previous.get(j), previous.get(j - 1)
            row = transition(x, y, k - j, j) if k else [0] * G
            if value > F(1, 2):
                row = [v + comb(n, k) * t for v, t in zip(row, rewards(value, G, h), strict=True)]
            current[j] = row
        previous = current
    return max(previous[m])


def other(n, m, lam, h, goal):
    """An upper bound at every shape with at least one singleton."""
    start = lam * F(4, 5) ** (n - m) * F(2, 5) ** m
    r = n - m
    terms = [(start * 4**j, comb(m, j)) for j in range(m + 1)]
    raw = sum(
        w * comb(r, k) * h
        for u, w in terms for k in range(r + 1)
        if u * F(3, 2) ** k > F(1, 2)
    )
    if raw < goal:
        return raw
    for grid in (64, 256, 1024, 4096):
        if n == 28 and m <= 2:
            bound = joint_shape(n, m, lam, h, grid)
        else:
            bound = sum(w * CHAIN(u, r, h, grid) for u, w in terms)
        if bound < goal:
            return bound
    raise ValueError((n, m, "singleton comparison unresolved"))


def three_way(n, ds, charges):
    """Sum the minimum edge cutoff on the triangle, on all 2**n coins."""
    a, b, c = ds
    # t_i coordinates where i alone differs. w coordinates all agree.
    s = sum(ds) // 2
    t, w = (s - c, s - b, s - a), n - s
    assert min(*t, w) >= 0 and 2 * s == sum(ds)
    total = 0
    for x, y, z in product(range(15, 19), repeat=3):
        fee = min(charges[a].get((x, y), 0), charges[b].get((x, z), 0),
                  charges[c].get((y, z), 0))
        if not fee:
            continue
        for i in range(w + 1):
            weight = comb(w, i)
            for length, diff in zip(t, (y + z - c, x + z - b, x + y - a), strict=True):
                if diff % 2 or not 0 <= diff // 2 - i <= length:
                    weight = 0
                    break
                # Count highs at which the two agreeing centers are high.
                weight *= comb(length, diff // 2 - i)
            total += weight * fee
    return total


def verify(n, price, fee, grid):
    unit = D * 2**n
    lam, f = F(price, 1000), F(fee, 10000)
    h = cap(f, lam)
    goal = (f - F(781 * n, 10**6)) * unit / 4
    assert goal.denominator == 1
    # Separate losses allowed from the isolated balanced reply.
    excess = {27: 250, 28: 840, 30: 490}[n] * unit // 10**6
    q = max(other(n, m, lam, h, goal - excess) for m in range(1, n + 1))
    start = lam * F(4, 5)**n
    rows = []
    for k in range(n + 1):
        a = start * F(3, 2)**k
        rows.append(rewards(a, grid, h) if a > F(1, 2) else [0] * grid)
    single = centers(n, 0, rows, {})
    assert single < goal + excess
    print("Length, balanced and other upper billionths", n, ceil(10**9*single, unit),
          ceil(10**9*q, unit), flush=True)
    if n == 27:
        levels = (15, 16)
        value = D * 12 // 1000
        modified = [([max(0, x - value) for x in row] if k in levels else row)
                    for k, row in enumerate(rows)]
        bound = centers(n, 0, modified, {}) + value * sum(comb(n, i) for i in levels)
        intersections = [
            sum(comb(d, i) * comb(n - d, j)
                for i in range(d + 1) for j in range(n - d + 1)
                if i + j in levels and d - i + j in levels)
            for d in range(19)
        ]
        saving = value * min(intersections)
        assert all(m * bound + (4 - m) * q - max(0, m - 2) * saving < 4 * goal
                   for m in range(5))
        print("Restored upper billionths, least overlap, saving in billionths",
              ceil(10**9*bound, unit), min(intersections), saving*10**9//unit)
        return
    reach = 19 if n == 28 else 20
    charges = [fees(n, d) for d in range(reach + 1)]
    bounds = [centers(n, d, rows, table) for d, table in enumerate(charges)]
    assert max(bounds) < goal
    print("Half-pair upper billionths", n, [ceil(10**9*v, unit) for v in bounds], flush=True)
    # A triangle and an isolated fourth center force shorter distances.
    short = 2 * (n - 1 - reach)
    worst, count = 0, 0
    for a, b, c in combinations_with_replacement(range(short + 1), 3):
        if a + b < c or (a + b + c) % 2:
            continue
        count += 1
        extra = three_way(n, (a, b, c), charges) if n == 28 else 0
        total = single + bounds[a] + bounds[b] + bounds[c] - extra // 2
        assert total < 4 * goal, (a, b, c)
        worst = max(worst, total)
    print("Triangles, worst bank slack in billionths", count, int((4*goal-worst)*10**9/unit))


if __name__ == "__main__":
    verify(27, 960, 850, 4096)
    verify(28, 964, 970, 2048)
    verify(30, 960, 1070, 2048)
