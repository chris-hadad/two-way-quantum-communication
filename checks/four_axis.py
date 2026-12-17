"""Real four-axis comparison and single-split obstruction. See Appendix I."""

from collections import defaultdict
from itertools import combinations, product
from math import comb, isqrt, lcm
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

A, B = Q(5, 2), Q(125, 8)


def log_bounds(value):
    """Bracket ln(value) by positive series after division by powers of two."""
    x = Q(value)
    assert x >= 1
    if x > 2:
        lo, hi = log_bounds(x / 2)
        a, b = log_bounds(2)
        return lo + a, hi + b
    z = (x - 1) / (x + 1)
    lo = sum(2 * z**j / j for j in range(1, 34, 2))
    return lo, lo + 2 * z**35 / (35 * (1 - z**2))


def point(r, c):
    return (Q(1) / r if r else Q(0), Q(1) / c if c else Q(0))


def jensen():
    # Zero as a denominator denotes infinity, i.e. a coordinate value of zero.
    mass = defaultdict(Q, {point(B, A): A * B})

    def split(src, left, right, amount):
        a, b, c = map(lambda rc: point(*rc), (left, src, right))
        (i,) = (j for j in range(2) if a[j] != c[j])
        assert a[1 - i] == b[1 - i] == c[1 - i]
        q = (c[i] - b[i]) / (c[i] - a[i])
        assert 0 < q < 1 and 0 < amount <= mass[b]
        mass[b] -= amount
        mass[a] += amount * q
        mass[c] += amount * (1 - q)

    split((B, A), (B, 3), (B, 2), A * B)
    split((B, 3), (43, 3), (13, 3), Q(375, 16))
    split((43, 3), (43, 0), (43, 1), Q(903, 160))
    split((43, 0), (0, 0), (1, 0), Q(301, 80))
    split((B, 2), (19, 2), (13, 2), Q(2275, 148))
    split((B, 2), (19, 2), (10, 2), Q(75, 296))
    split((13, 2), (13, 3), (13, 1), Q(1053, 296))
    split((10, 2), (10, 4), (10, 1), Q(9, 148))
    split((10, 1), (13, 1), (1, 1), Q(3, 148))

    supports = (
        (Q(7, 160), [(43, 1)]),
        (Q(119, 592), [(19, 2)]),
        (Q(621, 2960), [(13, 2), (13, 1)]),
        (Q(117, 5920), [(19, 2), (1, 1)]),
        (Q(1553, 2960), [(13, 3)]),
        (Q(3, 2960), [(10, 4)]),
    )
    assert sum(weight for weight, _ in supports) == 1
    lo = hi = Q(0)
    for weight, blocks in supports:
        assert sum(r for r, _ in blocks) <= 64
        assert sum(c for _, c in blocks) <= 4
        m = sum(r * c for r, c in blocks)
        for r, c in blocks:
            mass[point(r, c)] -= weight * Q((r * c) ** 2, m)
            mass[point(0, 0)] -= weight * Q((r * c) * (m - r * c), m)
        a, b = log_bounds(m)
        lo += weight * a
        hi += weight * b
    mass[point(1, 0)] -= Q(7, 80)
    assert all(amount == 0 for amount in mass.values())
    assert Q("3.662637565326") < lo <= hi < Q("3.662637565327")
    assert lo - Q(10, 3) * log_bounds(3)[1] > Q(".0005966")
    print("Nine Jensen steps, six supports, one null. Lower bound > 3.662637565326.")


# Tensor Bernstein test in three variables.
GRID = 10**5
SCALE = 10**6


def interpolation(n):
    """Inverting the Bernstein evaluation matrix at 0, 1/n, ..., 1."""
    mat = [
        [Q(comb(n, k) * i**k * (n - i) ** (n - k), n**n) for k in range(n + 1)]
        + [Q(int(i == k)) for k in range(n + 1)]
        for i in range(n + 1)
    ]
    for i in range(n + 1):
        pivot = mat[i][i]
        mat[i] = [v / pivot for v in mat[i]]
        for k in range(n + 1):
            if k != i:
                mat[k] = [v - mat[k][i] * w for v, w in zip(mat[k], mat[i])]
    assert all(
        row[: n + 1] == [int(i == k) for k in range(n + 1)] for i, row in enumerate(mat)
    )
    factor = lcm(*(v.denominator for row in mat for v in row[n + 1 :]))
    return [[int(v * factor) for v in row[n + 1 :]] for row in mat], factor


def arrangement(step, n):
    return [
        tuple(i + j * step for j in range(n + 1))
        for i in range(45)
        if i // step % (n + 1) == 0
    ]


LINES = [arrangement(9, 4), arrangement(3, 2), arrangement(1, 2)]
CORNERS = [i + j + k for i in (0, 36) for j in (0, 6) for k in (0, 2)]
WEIGHTS = [interpolation(n) for n in (4, 2, 2)]


def convert(v, unit):
    """Scale by a common positive denominator, storing it separately."""
    for lines, (rows, factor) in zip(LINES, WEIGHTS):
        unit *= factor
        for line in lines:
            inp = [v[i] for i in line]
            for i, row in zip(line, rows):
                v[i] = sum(x * y for x, y in zip(inp, row))
    return unit


def bisect(v, axis):
    """Two Bernstein arrays at the half split, scaled by 2**degree."""
    left, right = [0] * 45, [0] * 45
    for line in LINES[axis]:
        if axis == 0:
            i, j, k, ell, n = line
            a, b, c, d, e = v[i], v[j], v[k], v[ell], v[n]
            left[i] = 16 * a
            left[j] = 8 * (a + b)
            left[k] = 4 * (a + 2 * b + c)
            left[ell] = 2 * (a + 3 * b + 3 * c + d)
            right[n] = 16 * e
            right[ell] = 8 * (d + e)
            right[k] = 4 * (c + 2 * d + e)
            right[j] = 2 * (b + 3 * c + 3 * d + e)
            left[n] = right[i] = a + 4 * b + 6 * c + 4 * d + e
        else:
            i, j, k = line
            a, b, c = v[i], v[j], v[k]
            left[i] = 4 * a
            left[j] = 2 * (a + b)
            right[k] = 4 * c
            right[j] = 2 * (b + c)
            left[k] = right[i] = a + 2 * b + c
    return left, right


def bound(v, xs, unit):
    """Bound max(0,-P/x). Only subdivision order uses heuristics."""
    best = 0
    tolerance = 4
    pending = [(v, xs, unit)]
    while pending:
        vec, grid, den = pending.pop()
        if min(vec) >= 0:
            continue
        lower = max(-(vec[i] * SCALE // (grid[i // 9] * den)) for i in CORNERS)
        best = max(best, lower)
        target = (best + tolerance) * den
        if all(
            z * SCALE + target * grid[i // 9] >= 0 for i, z in enumerate(vec) if z < 0
        ):
            continue
        # Bisect the dimension of greatest absolute second difference.
        axes = [
            max(
                abs(vec[i] + vec[k] - 2 * vec[j])
                for line in lines
                for i, j, k in zip(line, line[1:], line[2:])
            )
            for lines in LINES
        ]
        axis = axes.index(max(axes))
        assert axes[axis] > 0
        xlow, xhigh = grid, grid
        if axis == 0:
            xlow = tuple(x + grid[0] for x in grid)
            xhigh = tuple(x + grid[4] for x in grid)
        left, right = bisect(vec, axis)
        new_den = den * (8 if axis == 0 else 4)
        pending.append((left, xlow, new_den))
        pending.append((right, xhigh, new_den))
    return best + tolerance


def charge(r, j, n, lo, hi, top, sv, tv, theta, gamma, L, pr, pc):
    """Bound the adverse contribution with n marks, on a full real box."""
    assert 0 < lo <= top <= hi
    if n == 0 and theta == 0:
        return 0
    coeff = [sv, tv, theta, gamma, n * L / 2, pr if n == 1 else 0, pc if n == 1 else 0]
    mult = lcm(*(v.denominator for v in coeff))
    s, t, shift, g, f, row, col = (int(v * mult) for v in coeff)
    U = 4 * GRID
    xs = tuple(4 * lo + i * (hi - lo) for i in range(5))
    ys = tuple(4 * lo + 2 * i * (top - lo) for i in range(3))
    zs = tuple(4 * lo + 2 * i * (hi - lo) for i in range(3))
    vec = []
    for x in xs:
        for y0 in ys:
            y = x if r == 1 else y0
            for z0 in zs:
                z = x if j == 1 else z0
                R, C = r * y, j * z
                P, T = 36 * x - R, 11 * x - 2 * C
                q = (
                    s * ((y - x) ** 2 + (y - U) ** 2)
                    + t * ((z - x) ** 2 + (z - U) ** 2)
                    + shift * y * (y - x)
                )
                p = x * (
                    4 * U * q + 4 * g * (x - 4 * lo) * (x - U) ** 2 + 2 * U * f * P * T
                )
                p -= row * (R * T) ** 2 + 4 * col * (C * P) ** 2
                vec.append(p)
    # The polynomial values use 4 mult U^4. Dividing by x/U absorbs one U.
    unit = convert(vec, 4 * mult * U**3)
    return bound(vec, xs, unit)


# Four-axis charge and the joint degree comparison.
a, b, c, d, L = map(
    Q, (".0233081875", "2.59067639453125", ".0327957", ".00504885", ".00291")
)
k, h, K, H = 36, Q(11, 2), 35, Q(9, 2)
N = 61
base = a + b + c + d
af = a + (d - L * H) / 2
pairs = tuple(combinations(range(4), 2))


def down(x, factor=10**10):
    return Q((x * factor) // 1, factor)


def up(x, factor=10**10):
    return Q(int(x * factor) + 1, factor)


def sqrt_down(x, grid=GRID):
    return isqrt(x.numerator * grid**2 // x.denominator)


def lower_log(x):
    return down(log_bounds(x)[0])


def upper_log(x):
    return up(log_bounds(x)[1])


ln = [None] + [(lower_log(m), upper_log(m)) for m in range(1, N)]


def nearest():
    """Minimum sums of geometric means at a cell with n individual marks."""
    mid = a + (3 * d + c) / 4 - L * (K + 3 * H) / 8
    assert 0 < mid < af
    out = [Q(1)] * 9
    for flags in product((0, 1), repeat=8):
        amount = Q(0)
        for axis in range(4):

            def term(orient):
                loss = K * flags[2 * axis + orient]
                loss += H * sum(
                    flags[2 * i + 1 - orient] for i in range(4) if i != axis
                )
                z = mid - L * loss / 8
                assert z > 0
                return z

            amount += 3 * Q(sqrt_down(term(0) * term(1), 10**8), 10**8)
        n = sum(flags)
        out[n] = min(out[n], amount)
    return out


near = nearest()


def far(n):
    return a + d / 2 - L * H * (2 + min(n, 2)) / 8


def limits(m):
    """A single scalar decreasing test at the largest square root of mass."""
    assert 15 <= m < N
    lo = sqrt_down(Q(m, N))
    ell = Q(lo, GRID)
    assert 0 < ell < 1 and all(af <= far(n) < (1 + ell) / m for n in range(9))

    def excluded(y):
        x = Q(y, GRID)
        s = m * (1 + ell * x) / (x * (ell + x))
        left = ln[m][1] - 2 * lower_log(x) - base
        return all(
            left < n * L * K * H / 8 + far(n) * (s - 13) + near[n] for n in range(9)
        )

    if excluded(GRID):
        return None
    low, hi = GRID, 2 * GRID
    assert excluded(hi)
    while hi - low > 1:
        z = (low + hi) // 2
        if excluded(z):
            hi = z
        else:
            low = z
    high = Q(hi, GRID)
    smin = down(m * (1 + ell * high) / (ell + high))
    assert smin > 16 * high
    rho = down((2 * ell**2 * (-upper_log(1 / ell)) - ell**2 + 1) / (1 - ell) ** 2)
    return lo, hi, smin, rho


def preliminary():
    root = Q(625, 16) * a + b + Q(5, 2) * c + Q(125, 8) * d
    assert root == Q("3.66203") < Q(10, 3) * ln[3][0]
    assert d < L * H / 2
    for j in range(4):
        p = a + (d * j + c * (j == 3) + L * (4 - h * j - k * (j == 3))) / 4
        assert p > 0
    assert 1 + base + L * K * H < lower_log(N)
    assert ln[14][1] < base
    print("Root", root, "nats. Contact count below", N)


# Each row gives lambda, row variance, column variance, and four row allocations.
CASES = [
    (380, 80, 180, (95, 61, 40, 23)),
    (210, 100, 220, (99, 75, 60, 40)),
    (250, 60, 130, (96, 63, 42, 28)),
    (200, 30, 90, (96, 63, 42, 28)),
    (90, 20, 15, (96, 63, 42, 28)),
]


def charges(m, chart, interval):
    lo, hi, smin, rho = interval
    ell, high = Q(lo, GRID), Q(hi, GRID)
    l0, sv, tv, frac = CASES[chart]
    lam, sv, tv = Q(l0, 1000), Q(sv, 1000), Q(tv, 1000)
    Y = [None] + [af * (smin - 4 * j * high) for j in range(1, 5)]
    A = [None] + [Y[j] * Q(frac[j - 1], 100) for j in range(1, 5)]
    assert A[1] > A[2] > A[3] > A[4] > 0
    gamma = Q(2, 3) / high
    costs = [[Q(0)] * 4]
    for r in range(1, m + 1):
        top = min(hi, sqrt_down((m - (m - r) * ell**2) / r) + 1)
        assert top >= GRID
        theta = Q(1, 5) * max(0, min(Q(38, 25), Q(r - 28, 9)))
        cap = min(A[1], A[4] * max(1, Q(4 * (r - 16), 9)))
        ratio = cap / A[4]
        inflate = (ratio + 1) ** 2 / (4 * ratio)
        worst = max(
            (cap / v + v / cap - 2) / (j - 1)
            for j in range(2, 5)
            if (v := min(A[j], cap)) > 0
        )
        inflate = min(inflate, 1 + Q(m - r, r) * high / ell * worst)
        vals = []
        for j in range(1, 5):
            if r + j > m + 1:
                vals.append(Q(0))
                continue
            pr = up(L**2 * inflate / (16 * min(A[j], cap)), 10**12) if r > 1 else 0
            pc = up(L**2 / (16 * (Y[j] - A[j])), 10**12) if j > 1 else 0
            value = max(
                charge(r, j, n, lo, hi, top, sv, tv, theta, gamma, L, pr, pc)
                for n in range(3)
            )
            vals.append(Q(value, SCALE))
        costs.append(vals)
    return lam, rho + b - ln[m][1] - L * m / 2 - lam - sv - tv, costs


def profiles(m):
    for i in range(m // 4 + 1):
        for j in range(i, (m - i) // 3 + 1):
            for r in range(j, (m - i - j) // 2 + 1):
                yield i, j, r, m - i - j - r


def worst(m, rows, chart):
    lam, room, costs = chart
    initial = (a + L) * m + b + c - ln[m][1]
    beta = [initial + (d - L) * r for r in rows]
    terms = []
    for i, j in pairs:
        r, s = rows[i], rows[j]
        if r == 0:
            continue
        v = c - L * (r + s) / 2
        ref = r if v < 0 else 0
        beta[i] += v * ref / r
        beta[j] += v * ref / s
        terms.append((i, j, r, s, v, ref))
    center = sum(r * x for r, x in zip(rows, beta)) / m
    assert center <= room, ("variance budget", m, rows, center, room)
    total = m * center * lam - sum(r * (x - center) ** 2 for r, x in zip(rows, beta))
    extra = Q(0)
    for r in rows:
        plain = max(costs[r][:3])
        total -= r * plain * lam
        extra += max(0, costs[r][3] - plain)
    for i, j, r, s, v, ref in terms:
        wi, wj = c - L * s / 2, c - L * r / 2
        p = 2 * v * (lam + 2 * center - beta[i] - beta[j])
        g = 3 * v**2 * (Q(1, r) + Q(1, s))
        aa = 3 * (wi**2 / r + wj**2 / s) - g
        bb = p - 3 * (wi**2 + wj**2) + 2 * ref * g
        if (i, j) == (0, 1):
            bb -= lam * extra
        cc = -ref * (p + ref * g)
        if aa > 0 and 0 < -bb < 2 * aa * r:
            total += cc - bb**2 / (4 * aa)
        else:
            total += cc + min(0, r * (aa * r + bb))
    return total / (m * lam)


def price(m):
    interval = limits(m)
    if interval is None:
        print(m, "excluded by the largest entry")
        assert m < 21
        return 0
    assert m >= 21
    extra = (
        Q(0)
        if m < 42
        else Q(
            [
                46,
                127,
                206,
                283,
                355,
                431,
                507,
                582,
                656,
                732,
                806,
                878,
                949,
                1056,
                1135,
                1222,
                1306,
                1389,
                1470,
            ][m - 42],
            10000,
        )
    )
    case = sum(m > boundary for boundary in (40, 44, 48, 53))
    chart = charges(m, case, interval)
    minimum, where, count = Q(100), None, 0
    for rows in profiles(m):
        bonus = extra * (sum(r * ln[r][0] for r in rows if r) / m - 3 * ln[m][1] / 4)
        value = worst(m, rows, chart) + bonus
        assert value > Q(89, 10**6), (m, rows, value)
        if value < minimum:
            minimum, where = value, rows
        count += 1
    print(m, interval[:2], count, int(minimum * 10**8), where, flush=True)
    return count


if __name__ == "__main__":
    jensen()
    preliminary()
    checked = sum(price(size) for size in range(15, N))
    assert checked == 31124
    print("Passed", checked, "degree tuples at sizes 21 through 60.")
