"""Integer rounding, real sizes and scalar prices on the merged half."""

from array import array
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import factorial, comb
import subprocess

if __name__ == "__main__" or not __debug__:
    raise SystemExit("Use python3 -IBS verify.py DIRECTORY")

UNIT, GRID = 10**16, 1 << 15
LIMIT = 45 * GRID
FLOOR = 91 * UNIT // 100


def exponentials(grid, limit):
    # exp(1-j/grid). The Taylor tails are smaller than twice the next term.
    e = sum(Q(1, factorial(i)) for i in range(25))
    g = sum(Q(1, grid**i * factorial(i)) for i in range(7))
    gl = int(UNIT / (g + Q(2, factorial(7) * grid**7)))
    gu = int(UNIT / g) + 1
    e0 = int(UNIT * e)
    e1 = int(UNIT * (e + Q(2, factorial(25)))) + 1
    lo, hi = array("Q"), array("Q")
    for _ in range(limit + 1):
        lo.append(e0)
        hi.append(e1)
        e0, e1 = e0 * gl // UNIT, -(-e1 * gu // UNIT)
    return lo, hi


LOW, HIGH = exponentials(GRID, LIMIT)


def upper(a, b, d):
    """Upper phi on [a/d,b/d], in units of 1/UNIT."""
    assert 0 <= a <= b and d > 0
    if a <= d <= b:
        return UNIT
    j = -(-b * GRID // d) if b < d else min(LIMIT, a * GRID // d)
    return -(-j * HIGH[j] // GRID)


def lower(a, d):
    """Lower phi(a/d)."""
    assert a >= 0 and d > 0
    j = a * GRID // d if a <= d else -(-a * GRID // d)
    return j * LOW[j] // GRID if j <= LIMIT else 0


def curvature(a, b, d):
    # Upper (x-2) exp(1-x) multiplied by GRID * UNIT.
    j = -(-b * GRID // d) if b < 3 * d else min(LIMIT, max(3 * GRID, a * GRID // d))
    return (j - 2 * GRID) * (LOW[j] if j < 2 * GRID else HIGH[j])


def regular():
    # z in [a,b]/D, 1-1/x in [u,v]/(9D), in the integral remainder.
    D, n = 1 << 22, 256

    def high(a, b, u, v, depth=0):
        cost = 0
        for j in range(n):
            t = a * (9 * D * n - max(j * v, (j + 1) * v))
            w = b * (9 * D * n - min(j * u, (j + 1) * u))
            cost += (2 * (n - j) - 1) * curvature(t, w, 9 * D**2 * n)
        if 5 * max(a * a * cost, b * b * cost) < (
            16 * (FLOOR - upper(a, b, D)) * n**2 * GRID * D**2
        ):
            return 1
        assert depth < 42, (a, b, u, v)
        if 36 * D * (b - a) > b * (v - u):
            m = (a + b) // 2
            assert a < m < b
            return high(a, m, u, v, depth + 1) + high(m, b, u, v, depth + 1)
        m = (u + v) // 2
        assert u < m < v
        return high(a, b, u, m, depth + 1) + high(a, b, m, v, depth + 1)

    def low(a, b):
        other = UNIT if 100 * a <= 23 * D else upper(100 * a, 100 * a, 23 * D)
        if (4 * D - a) * upper(a, b, D) + D * other < 4 * D * FLOOR:
            return 1
        m = (a + b) // 2
        assert a < m < b
        return low(a, m) + low(m, b)

    assert 5 * 27**2 * curvature(9, 9, 1) < 16 * GRID * (FLOOR - upper(27, 27, 1))
    return high(0, 27 * D, -11 * D, 6 * D), low(0, 4 * D)


def vertices(k, bounds):
    out = set()
    for code in product(range(3), repeat=4):
        rem = Q(100 * k) - sum(pair[i] for i, pair in zip(code, bounds) if i < 2)
        m = code.count(2)
        if not m and rem:
            continue
        x = rem / m if m else 0
        if any(i == 2 and not a <= x <= b for i, (a, b) in zip(code, bounds)):
            continue
        row = tuple(sorted(Q(x if i == 2 else pair[i]) / 100 for i, pair in zip(code, bounds)))
        assert sum(row) == k and min(row) >= 0 and max(row) <= 3
        out.add(row)
    return sorted(out)


def exceptional():
    D = 1 << 21
    # Slope in hundredths. Bounds in hundredths on the four x_i.
    groups = []
    for k in (2, 3):
        low = (0, Q(34 * k, k + 1))
        groups.append(
            (k, 15 if k == 2 else 30, [(34, 45)] + [(34, 100 * k)] * (k - 1) + [low] * (4 - k))
        )
    groups.append((3, 50, [(34, 300)] * 3 + [(23, Q(51, 2))]))
    for r, s in enumerate((55, 31, 9)):
        groups.append((4, s, [(34, 45)] + [(34, 65)] * r + [(65, 400)] * (3 - r)))

    def check(k, w, slope, start, stop):
        # Pass endpoints in units 1/(100D).
        pairs = [(x.numerator, x.denominator) for x in w if x]
        denominator = 1
        for _, b in pairs:
            denominator *= b

        def visit(a, b):
            f = sum((denominator // v) * u * upper(a * v, b * v, 100 * D * u) for u, v in pairs)
            g = min(lower(a, 100 * D), lower(b, 100 * D))
            if 100 * f < k * denominator * (slope * g + (100 - slope) * FLOOR):
                return 1
            m = (a + b) // 2
            assert a < m < b, (k, w, slope, a, b)
            return visit(a, m) + visit(m, b)

        return visit(start * D, stop * D)

    # Beyond 30 the left side is at most phi(10).
    assert upper(10, 10, 1) * 100 < 45 * FLOOR
    total = leaves = 0
    for k, s, bounds in groups:
        for w in vertices(k, bounds):
            total += 1
            leaves += check(k, w, s, 0, 3000)
    exceptions = total, leaves
    assert total == 40
    assert min(lower(i, 100) for i in (63, 149)) > FLOOR
    total = leaves = 0
    for k in range(1, 5):
        limit = min(23, Q(34 * k, k + 1))
        for w in vertices(k, [(45, 100 * k)] * k + [(0, limit)] * (4 - k)):
            if all(x in (0, 1) for x in w):
                continue
            total += 1
            leaves += check(k, w, 0, 0, 63) + check(k, w, 0, 149, 3000)
    assert total == 16
    return exceptions, (total, leaves)


P = 10**6
B = 700000

# C, alpha, multiplier s, coefficient q, guaranteed d in millionths.
RULES = {
    0: (1500000, -24055, 980000, 457205, 38600),
    1024: (1000000, -56312, 900000, 367616, 28700),
    1152: (1200000, -110773, 830000, 431803, 26800),
    1296: (800000, -104375, 760000, 339480, 14380),
    1728: (600000, 79945, 1320000, 216776, 7280),
    1944: (1000000, 74777, 1180000, 325275, 21220),
    2048: (1500000, 66181, 1110000, 429367, 32800),
    6912: (1500000, -109844, 865000, 482642, 33900),
    7776: (1200000, -133084, 795000, 440379, 22420),
    11664: (1200000, 108078, 1215000, 360624, 19980),
    12288: (1200000, 70981, 1145000, 372156, 26360),
}


def scalar(rule):
    """Prove the two-variable envelope, minimizing the quadratic in z first."""
    C, a, s, q, d = rule
    D = 1 << 28
    A = P - B + a
    assert A > 0 and C + B > P and q > 0 and d > 0 and s > 0

    def passes(lo, hi, rmax, rmin):
        # lo <= Dy <= hi and 0 <= z <= y. The term in y^2 is increasing.
        J = B + C - rmax
        assert J > 0
        rem = (C - a - d) * UNIT + q * (rmin - FLOOR)

        def one(left, u, slope, rest):
            # slope * z^2 - 2 C z + rest/(UNIT D^2), on [left/D,u/D].
            if slope * left <= C * D <= slope * u:
                return rest * slope >= C**2 * UNIT * D**2
            w = left if slope * left > C * D else u
            return rest + UNIT * w * (slope * w - 2 * C * D) >= 0

        return one(0, lo, J, rem * D**2 + UNIT * A * lo**2) and one(lo, hi, A + J, rem * D**2)

    # For y >= 8, use the unrestricted minimum of the quadratic in z.
    assert (64 * A + C - a - d - q) * (B + C - P) > C * C
    assert passes(0, 8 * D, -(-upper(16, 16, 1) * P // UNIT), 0)

    def visit(left, u, i, j, depth):
        # y in [left,u]/D and r in [i,j]/D.
        high = -(-upper(i, j, D) * P // UNIT)
        low = min(lower(s * i * left**2, P * D**3), lower(s * j * u**2, P * D**3))
        if passes(left, u, high, low):
            return 1
        assert depth < 48, (rule, left, u, i, j)
        if 2 * (u - left) > j - i:
            m = (left + u) // 2
            return visit(left, m, i, j, depth + 1) + visit(m, u, i, j, depth + 1)
        m = (i + j) // 2
        return visit(left, u, i, m, depth + 1) + visit(left, u, m, j, depth + 1)

    return visit(0, 8 * D, 0, 16 * D, 0)


def peak91():
    """A single real size at all scales for an arbitrary name distribution."""
    grid = 1 << 20

    def step(left, r, kind):
        # v is in [left,r]/grid. The two endpoint coefficients are b/5.
        high = upper(left, r, grid)
        low = min(lower(left, grid), lower(r, grid))
        if kind == 1:
            good = 100 * (high + upper(5 * left, 5 * r, 2 * grid)) < 182 * UNIT
        elif kind == 2:
            correction = (r - grid) * (high if r >= grid else low)
            good = (
                100 * grid * upper(18 * left, 25 * r, 10 * grid) + 40 * correction
                < 91 * UNIT * grid
            )
        else:
            b = kind
            # phi(av) <= phi(a) (1 + (1-a)(v-1)phi(v))
            k = min(b * (left - grid), b * (r - grid))
            f = 5 * grid * UNIT + k * (low if k >= 0 else high)
            a = 5 - b
            good = 5 * grid * UNIT * upper(a * left, a * r, 5 * grid) < lower(a, 5) * f
        if good:
            return 1
        mid = (left + r) // 2
        assert left < mid < r, (kind, left, r)
        return step(left, mid, kind) + step(mid, r, kind)

    # Ratio test only needs [2/5,1], extending it to [0,1].
    count = step(0, grid, 1) + step(0, 20 * grid, 2)
    for b in (3, -4):
        count += step(0, 15 * grid // 16, b)
        count += step(17 * grid // 16, 20 * grid, b)
    # Near one use exp(1/20) <= 20/19.
    assert 1 - Q(1, 48) > Q(17, 16) * Q(16, 25) * Q(20, 19)
    # v >= 20. Both phi(v) and (v-1) phi(v) decrease.
    assert 100 * upper(8, 8, 1) < UNIT and 100 * 19 * upper(20, 20, 1) < UNIT
    assert 2 * min(lower(2, 5), lower(9, 5)) > UNIT
    return count


def peak79():
    grid = 1 << 26

    def step(left, r, kind):
        # v in [left,r]/grid, all function values in units of UNIT.
        high = upper(left, r, grid)
        low = min(lower(left, grid), lower(r, grid))
        if kind == 1:
            good = 100 * (high + upper(5 * left, 5 * r, grid)) < 158 * UNIT
        elif kind == 2:
            coef = 15 * grid - 38 * (left - grid)
            av = upper(left, 2 * r, 5 * grid)
            good = 85 * av * grid + coef * (high if coef >= 0 else low) < 79 * UNIT * grid
        elif kind == 3:
            coef = 70 * (r - grid)
            av = upper(19 * left, 50 * r, 10 * grid)
            good = 100 * av * grid + coef * (high if coef >= 0 else low) < 79 * UNIT * grid
        else:
            # b=kind/10, a=1-b.
            A = 10 - kind
            c = min(kind * (left - grid), kind * (r - grid))
            f = 10 * grid * UNIT + c * (low if c >= 0 else high)
            good = 10 * grid * UNIT * upper(A * left, A * r, 10 * grid) < lower(A, 10) * f
        if good:
            return 1
        mid = (left + r) // 2
        assert left < mid < r, (kind, left, r)
        return step(left, mid, kind) + step(mid, r, kind)

    count = step(0, grid, 1)
    count += step(0, 30 * grid, 2) + step(0, 30 * grid, 3)
    for b in (6, -9):
        count += step(0, 15 * grid // 16, b) + step(17 * grid // 16, 30 * grid, b)
    assert Q(17, 16) * Q(81, 100) * Q(16, 15) < 1 - Q(1, 48)
    assert 100 * upper(6, 6, 1) < 5 * UNIT and 100 * 29 * upper(30, 30, 1) < UNIT
    assert 2 * min(lower(4, 10), lower(19, 10)) > UNIT
    return count


def root_checks():
    # Roots of the two envelope derivatives to 4 decimal places.
    for a, sign in ((6475, 1), (13946, -1)):
        for j in (a, a + 1):
            c = 24750 - sign * (10000 - j)
            if (j == a) == (sign == 1):
                assert c * upper(j, j, 10000) * 100 < 24750 * 79 * UNIT
            else:
                assert c * lower(j, 10000) * 100 > 24750 * 79 * UNIT


def damp(u):
    # Enclose u^(99/40) from above for 0 <= u <= 1.
    assert 0 <= u <= 1
    scale = 10**10
    x = (scale**40 * u.numerator**99 - 1) // u.denominator**99
    left, r = -1, scale
    while r - left > 1:
        m = (left + r) // 2
        if m**40 > x:
            r = m
        else:
            left = m
    return Q(r, scale)


@cache
def window(s, i, grid):
    # Argument s times [i/grid,(i+1)/grid), with the last bin extending
    # to infinity. Maximize toward one, enclosing the optimum on either side.
    assert 0 <= i <= 3 * grid and s > 0
    left = Q(s * i, grid * P)
    r = Q(s * (i + 1), grid * P)
    assert i < 3 * grid or left > 1
    floor = Q(79, 100)
    if left <= 1 <= r:
        return Q(1)
    a, b = Q(6475, 10000), Q(6476, 10000)
    c, d = Q(13946, 10000), Q(13947, 10000)
    if r < 1:
        v = max(b, r)
        t = min(1, r / a)
    else:
        v = min(c, left)
        t = min(1, d / left)
    cap = Q(upper(v.numerator, v.numerator, v.denominator), UNIT)
    assert cap >= floor
    return floor + (cap - floor) * damp(Q(t))


def sweep(exe, n, grid, prices, restricted=False):
    """Maxima by mark type (even lengths) or ordered capacity pair (odd)."""
    rows = list(prices)
    data = [f"{n} {grid} {int(restricted)} {len(rows)}"]
    data.extend(" ".join(map(str, (k, *row))) for k, row in rows)
    text = subprocess.check_output([exe], text=True, input="\n".join(data) + "\n")
    count, *totals = map(int, text.split())
    odd = n % 2
    axes, oriented = (5, 8) if restricted else (6, 10)
    # Unmarked ordinary axes form a multiset. The second marked axis
    # may have the same ordered dimensions as the first.
    unmarked = [comb(n - 2 - t + axes - 1, axes - 1) for t in range(3)]
    assert count == (
        (2 - odd) * unmarked[0]
        + (3 - odd) * oriented * unmarked[1]
        + comb(oriented + 1, 2) * unmarked[2]
    )
    assert len(totals) == 5 + odd and min(totals) >= 0
    print("Merged", n, grid, restricted, len(rows), count, totals, flush=True)
    return totals


def verify():
    # The integer estimate needs four entries at most, including zeros.
    assert Q(34, 100) * sum(Q(1, i) for i in range(1, 5)) < 1
    counts = regular(), exceptional()
    assert counts == ((152, 19), ((40, 699), (16, 53)))
    print("Rounding .91", counts)
    assert (peak91(), peak79()) == (332, 666)
    root_checks()
    print("Real sizes .91 and .79", 332, 666)
    leaves = [(k, scalar(row)) for k, row in RULES.items()]
    assert len(leaves) == 11 and sum(n for _, n in leaves) == 213749
    print("Scalar rectangles", leaves, flush=True)
