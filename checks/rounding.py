"""Four-label rounding proof. Run python3 -BS rounding.py with assertions."""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

GRID, UNIT, STEP = 4096, 10**16, 1 << 24
CAP = 935 * UNIT // 1000
LAST = 81 * GRID


def table():
    # Enclose exp(1-j/GRID) using directed products.
    e = sum(Q(1, factorial(i)) for i in range(25))
    eps = Q(2, factorial(25))
    q = sum(Q(1, GRID**i * factorial(i)) for i in range(7))
    rem = Q(2, GRID**7 * factorial(7))
    a, b = int(e * UNIT), int((e + eps) * UNIT) + 1
    lower, upper = int(UNIT / (q + rem)), int(UNIT / q) + 1
    low, high = [], []
    for _ in range(LAST + 1):
        low.append(a)
        high.append(b)
        a, b = a * lower // UNIT, (b * upper + UNIT - 1) // UNIT
    return low, high


LOW, HIGH = table()


def phi(a, b, d):
    # Upper phi on [a/d,b/d] in UNIT.
    if a <= d <= b:
        return UNIT
    j = (b * GRID + d - 1) // d if b < d else min(LAST, a * GRID // d)
    return (j * HIGH[j] + GRID - 1) // GRID


def h(a, b, d):
    # Upper (x-2) exp(1-x) in GRID*UNIT. This function peaks at 3.
    j = (
        (b * GRID + d - 1) // d
        if b < 3 * d
        else min(LAST, max(3 * GRID, a * GRID // d))
    )
    return (j - 2 * GRID) * (LOW if j < 2 * GRID else HIGH)[j]


def high_names():
    n, y = 128, 9 * STEP
    assert 5 * 27**2 * h(9, 9, 1) < 16 * GRID * (CAP - phi(27, 27, 1))

    def check(a, b, u, v, depth=0):
        # z in [a,b]/STEP and the transformed y-variable in [u,v]/y.
        total = 0
        for i in range(n):
            left = a * (n * y - max(i * v, (i + 1) * v))
            right = b * (n * y - min(i * u, (i + 1) * u))
            total += (2 * (n - i) - 1) * h(left, right, STEP * n * y)
        if 5 * max(a * a * total, b * b * total) < (
            16 * (CAP - phi(a, b, STEP)) * n * n * GRID * STEP**2
        ):
            return 1
        assert depth < 42
        if (b - a) * 4 * y > (v - u) * b:
            m = (a + b) // 2
            assert a < m < b
            return check(a, m, u, v, depth + 1) + check(m, b, u, v, depth + 1)
        m = (u + v) // 2
        assert u < m < v
        return check(a, b, u, m, depth + 1) + check(a, b, m, v, depth + 1)

    print("High-name rectangles", check(0, 27 * STEP, -16 * STEP, 6 * STEP))


def low_names():
    def check(a, b, depth=0):
        upper = UNIT if a * 100 <= 27 * STEP else phi(a * 100, a * 100, 27 * STEP)
        if (4 * STEP - a) * phi(a, b, STEP) + STEP * upper < 4 * STEP * CAP:
            return 1
        assert depth < 22
        m = (a + b) // 2
        return check(a, m, depth + 1) + check(m, b, depth + 1)

    print("Low-name intervals", check(0, 4 * STEP))


def tails():
    # On [.68,1.41] the affine estimate alone handles a negative slope.
    for j in (68, 141):
        assert j * LOW[(j * GRID + 99) // 100] > 100 * CAP
    total = cells = 0
    for k in range(1, 5):
        low, high = Q(9 * k, 25 * (k + 1)), Q(9, 25)
        seen = set()
        # i high names at their lower limit, j low names at their upper
        # limit, r low names free. All remaining low names are zero.
        for i, j, r in product(range(k + 1), range(5 - k), range(5 - k)):
            if j + r > 4 - k:
                continue
            rem, m = k - i * high - j * low, k - i + r
            if m == 0 and rem:
                continue
            x = rem / m if m else 0
            if (i < k and x < high) or (r and not 0 <= x <= low):
                continue
            w = tuple(sorted([high] * i + [low] * j + [x] * m))
            if w in seen or all(q in (0, 1) for q in w):
                continue
            seen.add(w)
            assert sum(w) == k and max(w) <= 3
            total += 1

            def check(a, b, depth=0):
                bound = sum(
                    q
                    * phi(
                        a * q.denominator, b * q.denominator, STEP * 100 * q.numerator
                    )
                    for q in w
                    if q
                )
                if bound < k * CAP:
                    return 1
                assert depth < 22
                z = (a + b) // 2
                return check(a, z, depth + 1) + check(z, b, depth + 1)

            cells += check(0, 68 * STEP) + check(141 * STEP, 300 * STEP)
    print("Nonuniform tail extrema", total, "intervals", cells)


# Each row gives lambda in thousandths and f in ten-thousandths.
PRICES = {
    7: (1054, 370),
    8: (990, 290),
    9: (1000, 658),
    10: (1030, 290),
    11: (965, 663),
    12: (980, 360),
    13: (975, 546),
    14: (980, 547),
    15: (1010, 549),
    16: (975, 546),
    17: (1055, 535),
    18: (1015, 548),
    19: (1020, 320),
    20: (995, 549),
    21: (950, 390),
    22: (955, 539),
    23: (920, 516),
    24: (995, 549),
    25: (960, 541),
    26: (1035, 544),
    27: (995, 549),
    28: (1050, 537),
    29: (1015, 548),
    30: (985, 668),
    31: (975, 546),
    32: (905, 501),
    33: (975, 546),
    34: (940, 531),
}


def thirty(full, charges, budget):
    # A is full and B omits one bit via (2,2). With two A's and any B,
    # one pair among those three centers has distance at most twenty.
    active = {i for i, v in enumerate(full) if v}
    assert active == {16, 17}
    assert charges[2] == 2 * charges[1]
    b = 2 * sum(comb(29, i) * full[i] for i in active)
    least = 1 << 30
    for common in (29, 30):
        for d in range(21):
            overlap = sum(
                comb(d, i) * comb(common - d, j)
                for i in range(d + 1)
                for j in range(common - d + 1)
                for e in range(31 - common)
                if i + j + e in active and d - i + j in active
            )
            least = min(least, overlap)
    assert charges[2] + 2 * b - least * min(full[i] for i in active) < budget
    print("Thirty, nearest pair lower bound", least)
    return b


def masks():
    source = Path(__file__).resolve().with_name("cube_masks.py")
    cover = run_path(str(source))
    assert set(PRICES) == set(range(7, 35))
    assert all(PRICES[n] == cover["VALUES"][n] for n in (7, 9))
    # Apply the rounding prices to this copy of the counting code.
    cover["VALUES"].update(PRICES)
    reward, unit = cover["reward"], cover["U"]
    reward.cache_clear()
    count = 0
    for n, (price, fee) in PRICES.items():
        z = Q(fee, 10000) + Q(price, 1000) - 1
        assert abs(z) < 1
        upper = sum(z**j / factorial(j) for j in range(21)) + Q(2, factorial(21))
        assert 935 * upper < price
        if n in (7, 9):
            cover["special"](n)
            continue
        full = [reward(n, n - i, i) for i in range(n + 1)]
        low, charges = 0, [0] * 5
        for level in sorted(set(full) - {0}):
            ks = {i for i, v in enumerate(full) if v >= level}
            for m in range(5):
                charges[m] += (level - low) * cover["union"](n, m, ks)
            low = level
        budget = (fee * (unit // 10000) - 810 * (unit // 10**6) * n) << n
        assert charges[4] < budget
        cap = min((budget - charges[m] - 1) // (4 - m) for m in range(4))
        assert cap > 0
        if n == 30:
            b_cap = thirty(full, charges, budget)
            assert b_cap > cap
            assert all(charges[m] + (4 - m) * b_cap < budget for m in (0, 1, 3))

        @cache
        def value(k, j, a, b):
            if k:
                return value(k - 1, j, a + 1, b) + value(k - 1, j, a, b + 1)
            if j:
                return value(0, j - 1, a + 2, b) + value(0, j - 1, a, b)
            return reward(n, a, b)

        for k in range(n):
            for j in range(n + 1 - k):
                h = n - k - j
                if n == 30 and k == 29 and j == 0:
                    assert 2 * value(k, j, 1, 0) == b_cap
                    for x, y in ((3, 1), (2, 1), (1, 1)):
                        sizes = {1: (0, 0), 2: (1, 0), 3: (0, 1)}
                        assert value(k, j, *sizes[x]) + value(k, j, *sizes[y]) <= cap
                    continue
                t = 1 << h
                pairs = [
                    (q - t, t * value(k, j, a, b) - cap)
                    for q, a, b in cover["scales"](h)
                ]
                count += len(pairs)
                num, den = 0, 1
                for x, z in pairs:
                    if x > 0 and z * den > num * x:
                        num, den = z, x
                assert all(z * den <= num * x for x, z in pairs), (n, k, j)
        value.cache_clear()
    print("Regular scale tests", count, "all 28 lengths passed")


if __name__ == "__main__":
    high_names()
    low_names()
    tails()
    masks()
