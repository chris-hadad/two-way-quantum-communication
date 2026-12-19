"""Common scales and their right envelope. Run python3 -IBS check.py."""

from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from itertools import accumulate, product
from pathlib import Path
from runpy import run_path
import sys

ROOT = Path(__file__).resolve().parent
bounds = run_path(str(ROOT / "bounds.py"))
F = bounds["F"]
Q = bounds["Q"]
atom = bounds["atom"]
ceil = bounds["ceil"]
chords = bounds["chords"]
combination = bounds["combination"]
exp1 = bounds["exp1"]
phi = bounds["phi"]
remainder = bounds["remainder"]
require = bounds["require"]
surface = bounds["surface"]

GRID = W = 10**6
MASS = 12 * GRID
TIME = 1 << 36


def regular_checks():
    f = F(".72")
    b = F(".30")
    z = F(".20")
    s = F("1.15")
    low_end = F(".575")
    n = 0
    for endpoint, cost in ((650, 97), (780, 112), (950, 126), (1250, 143), (1660, 159)):
        h, a = F(endpoint, 1000), F(cost, 100)
        require(3 * b <= a <= F("1.59"))
        X = max(h, 1)
        require(24**2 * phi(F(24) / X)[1] / 2 + (a + b) * phi(F(24))[1] < a * f)

        def high(v, y):
            return a * f - combination((a + b * (1 - v), phi(v))) - remainder(v, y)

        n += surface(high, (F(0), F(24)), (1 - 1 / low_end, 1 - 1 / h), 28, 5 * X**4)
        low_end = h
    for a, c in ((F(3), f), (F("3.5"), F(".79"))):

        def low(v):
            return (
                a * c
                - (1 if v <= z else phi(v / z)[1])
                - (a - s + (s - 1) * v) * phi(v)[1]
            )

        require(phi(F(6))[1] * (a - s + (s - 1) * 6) + 1 < a * c)
        n += chords(low, F(0), z, 18) + chords(low, z, F(6), 168)
    return n


def trim(a, b):
    d = len(a)
    while True:
        low_end = list(
            accumulate((max(x, GRID - sum(b) + y) for x, y in zip(a, b)), max)
        )
        h = [
            min(y, GRID - sum(a) + x, ceil(GRID - sum(a[:i]), d - i))
            for i, (x, y) in enumerate(zip(a, b))
        ]
        h = list(accumulate(h[::-1], min))[::-1]
        if any(x > y for x, y in zip(low_end, h)):
            return None
        if low_end == a and h == b:
            return low_end, h
        a, b = low_end, h


def extrema(a, b):
    rows = set()
    for choices in product(*[(12 * x, 12 * y, -1) for x, y in zip(a, b)]):
        free = choices.count(-1)
        left = MASS - sum(max(0, z) for z in choices)
        if not free and left:
            continue
        z = tuple(left // free if p < 0 else p for p in choices)
        if all(12 * x <= v <= 12 * y for x, v, y in zip(a, z, b)):
            require(sum(z) == MASS)
            rows.add(tuple(sorted(p for p in z if p)))
    require(rows)
    return rows


def decode(d, counts):
    lines = iter((ROOT / f"prof{d}.txt").read_text().splitlines())
    stack = [([0] * d, [GRID] * d)]
    while stack:
        box = trim(*stack.pop())
        if not box:
            continue
        a, b = box
        if any(
            k * a[-k] >= 640000
            and k * b[-1] <= 1370000
            and (
                k == d
                or (
                    k * b[-k - 1] <= 160000
                    and min(sum(b[:-k]), GRID - sum(a[-k:])) <= 150000
                )
            )
            for k in range(1, d + 1)
        ):
            counts["regular"] += 1
            continue
        token = next(lines)
        if token == ".":
            i = max(range(d), key=lambda j: (b[j] - a[j], j))
            m = (a[i] + b[i]) // 2
            require(a[i] < m < b[i])
            stack.extend(((a[:i] + [m] + a[i + 1 :], b), (a, b[:i] + [m] + b[i + 1 :])))
        else:
            yield a, b, tuple(map(int, token.split()))
    require(next(lines, None) is None)


@lru_cache(40000)
def term(t, p):
    return exp1(t * MASS, TIME * p)[1]


def intervals(rows, profiles, cap):
    def margin(t):
        upper = max(sum(term(t, p) for p in row) for row in rows)
        lower = min(
            cap,
            *(
                slope * atom(t * u, TIME * W)[0] + offset
                for u, slope, offset in profiles
            ),
        )
        return lower - ceil(W * upper * t, TIME)

    knots = [TIME >> 17 << i for i in range(21)] + [12 * TIME]
    ends = [(t, margin(t)) for t in knots]
    stack = list(zip(ends, ends[1:]))
    n = 0
    while stack:
        (a, x), (b, y) = stack.pop()
        require(x > 0 and y > 0 and a < b, profiles, rows, a, b, x, y)
        if 8 * a * a * min(x, y) >= 3 * (b - a) ** 2 * W * Q:
            n += 1
        else:
            t = (a + b) // 2
            require(a < t < b)
            mid = (t, margin(t))
            stack.extend((((a, x), mid), (mid, (b, y))))
    return n


def attenuation(u, h, k, positive, negative):
    if u == k * W or (u > k * W and not positive):
        return True
    x, y = sorted((u, k * W))
    r = F(positive if u > k * W else negative, 1000)
    return F(h, W) ** r.denominator <= F(x, y) ** r.numerator


def check_boxes(d):
    counts = Counter()
    for a, b, (k, u, h, v, j) in decode(d, counts):
        if counts["boxes"] % 128 == 0:
            term.cache_clear()
            atom.cache_clear()
            exp1.cache_clear()
        require(1 <= k <= d and W <= min(u, v) <= max(u, v) <= d * W)
        require(0 <= min(h, j) <= max(h, j) <= 999700)
        if d == 2:
            require(u <= 1350000 if k == 1 else u >= 1680000)
        require(
            attenuation(
                u,
                h,
                k,
                3040 if k == 1 else 2475,
                3200 if k == 2 else 2920 if k == 3 else 2600,
            )
        )
        negative = 3000 if d <= 3 or k <= 2 else 2180 if k == 3 else 1900
        if not attenuation(v, j, k, 0, negative):
            require(
                d == k == 3
                and a[0] >= 120000
                and b[0] <= 145000
                and a[1] >= 370000
                and b[2] <= 510000
            )
            require(attenuation(v, j, k, 0, 2180))
            counts["exceptional"] += 1
        cap = W * Q
        if d == 3 and k == 2:
            require(b[0] <= 156250 and a[1] >= 104167)
            cap -= ceil(704 * b[0] * W * Q, 1000 * GRID)
        rows = extrema(a, b)
        profiles = ((u, h, (W - h) * 79 * Q // 100), (v, j, (W - j) * 72 * Q // 100))
        counts["boxes"] += 1
        counts["extrema"] += len(rows)
        counts["intervals"] += intervals(rows, profiles, cap)
    print("dimension", d, dict(counts), flush=True)


def blocks():
    """Condition successively on each exceptional ternary vector."""
    names = set(range(24, 30)) | set(range(74, 103))
    vectors = [
        (a, b, 200 - a - b)
        for a in range(24, 30)
        for b in range(74, 103)
        if b <= 200 - a - b <= 102
    ]
    knots = [
        (256 + i) * (TIME >> 12) * (1 << octave)
        for octave in range(9)
        for i in range(256)
    ] + [32 * TIME]
    require(knots[0] == TIME // 16 and TIME in knots)
    tail = [phi(32 / F("1.53") ** n)[1] for n in range(5)]
    require(max(tail) < F(".1"))
    error = (F(100, 12) + 2 * F(100, 37)) / (8 * 200**2)
    surcharge = ceil(Q * error.numerator, error.denominator)

    def lookup(t, p):
        # The argument is (t/TIME)/(3*p/200).
        num, den = 200 * t, 3 * p
        if n == 1:
            return atom(num, TIME * den)[1]
        if num < knots[0] * den:
            return ceil(3 * num * Q, TIME * den)
        if num >= knots[-1] * den:
            return ceil(Q * tail[n - 1].numerator, tail[n - 1].denominator)
        i = bisect_right(knots, num // den) - 1
        x, y = knots[i], knots[i + 1]
        return ceil(
            (y * den - num) * prev[i] + (num - x * den) * prev[i + 1], (y - x) * den
        ) + ceil(Q * (y - x) ** 2, 8 * x * x)

    prev = []
    for n in range(5):
        if not n:
            upper = [atom(t, TIME)[1] for t in knots]
        else:
            upper = []
            for t in knots:
                cells = {p: p * lookup(t, p) for p in names}
                value = max(cells[a] + cells[b] + cells[c] for a, b, c in vectors)
                upper.append(ceil(value, 200) + surcharge)
        if n < 4:
            start = knots.index(TIME)
            gap = [
                Q * (720 * t**3 + 732 * TIME**3) // (1000 * t**3) - z
                for t, z in zip(knots, upper)
            ]
        else:
            start = 0
            gap = [
                (657 * 72 * Q + 34300 * atom(7 * t, 10 * TIME)[0]) // 100000 - z
                for t, z in zip(knots, upper)
            ]
        margins = []
        for i in range(start, len(knots) - 1):
            x, y = knots[i : i + 2]
            curvature = 2 if n == 4 else 1 + F(12 * 732 * TIME**3, 1000 * x**3)
            loss = ceil(
                Q * (y - x) ** 2 * curvature.numerator,
                8 * x * x * curvature.denominator,
            )
            margins.append(min(gap[i : i + 2]) - loss)
        require(min(margins) > 0, n, min(margins))
        print("block", n, "minimum margin in millionths", min(margins) * 10**6 // Q)
        prev = upper


def obstruction():
    p = (F(7, 57), F(25, 57), F(25, 57))
    for t, f, r, low_end, h, k in (
        (".27", ".79", "2.475", ".6475", ".6477", 2),
        (".60", ".72", "2.5", "1.5128", "1.5131", 3),
        (".60", ".73", "3", "1.5504", "1.5508", 3),
    ):
        t, f, r, low_end, h = map(F, (t, f, r, low_end, h))
        g = sum(w * phi(t / w)[0] for w in p)
        y = k * t
        if k == 2:
            require(y < low_end < h < 1)
            require(
                (r - 1 + low_end) * phi(low_end)[1] < r * f < (r - 1 + h) * phi(h)[0]
            )
            top, ratio = phi(h)[1], y / low_end
        else:
            require(1 < low_end < h < y)
            require(
                (r + 1 - h) * phi(h)[1] < r * f < (r + 1 - low_end) * phi(low_end)[0]
            )
            top, ratio = phi(low_end)[1], h / y
        require(g > f and top > f)
        require(((g - f) / (top - f)) ** r.denominator > ratio**r.numerator)
    print("incompatible one-factor bounds checked")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    require(len(sys.argv) == 1)
    require(max(F(12, 1 << 17), phi(F(12))[1]) < F(".72") * F(".0003"))
    print("regular cells", regular_checks(), flush=True)
    obstruction()
    blocks()
    for dimension in (2, 3, 4):
        check_boxes(dimension)
