"""Exact 4 by 16 entropy check. Run python3 -BS checks/table.py, with assertions."""

from fractions import Fraction as Q
from itertools import product
from math import isqrt

if not __debug__:
    raise SystemExit("Enable assertions for the table certificate.")

A, B, C, D = map(Q, (".061", "1.68925", ".021", ".0082"))
L, K, H = map(Q, (".005", "13.5", "5"))
SCALE = 10**8
N = 23


def log_bounds(x):
    """Enclose ln(x), reducing to the odd series on [1,2]."""
    assert x > 0
    if x < 1:
        lo, hi = log_bounds(1 / Q(x))
        return -hi, -lo
    if x > 2:
        k = 0
        while x > 2:
            x = Q(x) / 2
            k += 1
        lo, hi = log_bounds(x)
        l2, h2 = log_bounds(2)
        return lo + k * l2, hi + k * h2
    z = (Q(x) - 1) / (x + 1)
    lo = sum(2 * z**j / j for j in range(1, 34, 2))
    return lo, lo + 2 * z**35 / (35 * (1 - z * z))


def down(x):
    return (x.numerator * SCALE) // x.denominator


def check_colors():
    """The coefficients (cost per ordered pair) before and after AM-GM."""
    # Each corner can be marked in neither, one or both orientations.
    for p, q, u, v in product((0, 1), repeat=4):
        i, j = p + q, u + v
        f, g = p + v, q + u
        # Distinct rows and columns. The two directions charge one
        # half of each corner in the symmetric lower bound.
        gain = [0, Q(".00245"), L]
        assert (A + (gain[i] + gain[j]) / 2) ** 2 <= ((A + L * f / 2) * (A + L * g / 2))
        for base, loss, delta, extra in [
            (A + D, L * H, Q(".000698"), Q(".000778")),
            (A + C, L * K, Q(".006885"), Q(".00985")),
        ]:
            assert base > loss and extra >= delta
            if i == j == 1:
                err = 2 * delta if p != u else 0
            elif i == 1 or j == 1:
                err = extra / 2
            else:
                err = 0
            lower = base - loss * (i + j) / 4 - err
            assert 0 < lower
            assert lower**2 <= (base - loss * f / 2) * (base - loss * g / 2)


def shifts(m):
    if m <= 17:
        return Q(".35"), Q(".36")
    if m <= 19:
        return Q(".32"), Q(".34")
    return Q(".25"), Q(".27")


def correction(r, c, s, t):
    """Upper charge for the worst mark, including the unmarked case."""
    theta = -Q(([0] * 12 + [4, 10, 16, 22, 30])[r], 100)
    first = (
        L * K * H / 2 - Q(".006885") - Q(".000698"),
        L * H / 2 + Q(".000778"),
        L * K / 2 + Q(".00985"),
        Q(".00245"),
    )
    worst = Q(0)
    for a, b, d, e in [(0, 0, 0, 0), first, (L * K * H, L * H, L * K, L)]:
        rr, cc = r - 1, c - 1
        value = a - b * rr - d * cc + e * rr * cc
        p = r * (e * cc - b) - theta
        q = c * (e * rr - d)
        left = s - D * r - theta
        right = t - C * c
        cross = Q(e * r * c) / 2
        if r == 1:
            cross = p = 0
        if c == 1:
            cross = q = 0
        det = left * right - cross**2
        assert left > 0 and det > 0
        penalty = (p * p * right + q * q * left - 2 * p * q * cross) / (4 * det)
        worst = max(worst, penalty - value)
    return worst


def bounds(m):
    """Build integer lookup tables, rounding only in the adverse direction."""
    s, t = shifts(m)
    u = Q(isqrt((10**12 * m) // N), 10**6)
    curvature = (2 * u * u * log_bounds(u)[0] - u * u + 1) / (u - 1) ** 2
    rem = curvature - (A + L) * m - s - t
    assert rem > 0
    base = B + A * m - log_bounds(m)[1]
    # A cell key is 5*r + c. The second index is the sum of the two
    # missing counts, for the row and column of the cell respectively.
    terms = [None] * 85
    for r in range(1, min(m, 16) + 1):
        for c in range(1, min(4, m - r + 1) + 1):
            val = base + D * r + C * c - correction(r, c, s, t)
            row = []
            for j in range(2 * m + 1):
                amount = val + L * j / 2
                harmonic = (
                    down(rem * amount / (rem + amount)) if rem + amount > 0 else None
                )
                row.append((down(amount), harmonic))
            terms[5 * r + c] = row
    return terms


def certificate():
    """Enumerate columns as nonzero four-bit masks, allowing ties."""
    costs = [None] + [bounds(m) for m in range(1, N)]
    bits = [tuple(i for i in range(4) if mask >> i & 1) for mask in range(16)]
    degree = [0] * 4
    adjacent = [0] * 4
    columns = []
    counts, checked = [0] * N, [0] * N
    minimum = [10**12] * N

    def visit(m, start):
        counts[m] += 1
        if m and degree[0] >= degree[1] >= degree[2] >= degree[3]:
            checked[m] += 1
            cost = costs[m]
            low, total, harmonic = 10**12, 0, 0
            for group in columns:
                c = len(group)
                other = 2 * m - sum(degree[i] for i in group)
                for i in group:
                    u, v = cost[5 * degree[i] + c][other - adjacent[i]]
                    low = min(low, u)
                    total += u
                    if v is None:
                        harmonic = -(10**16)
                    else:
                        harmonic += v
            # At contact all masses exceed 1/N. Both terms below are
            # lower bounds in SCALE units per unit of probability.
            margin = max((total + (N - m) * low) // N, harmonic // m)
            assert margin > 0, (m, columns, margin)
            minimum[m] = min(minimum[m], margin)
        if len(columns) == 16:
            return
        for mask in range(start, 16):
            group = bits[mask]
            c = len(group)
            if m + c >= N:
                continue
            columns.append(group)
            for i in group:
                degree[i] += 1
                adjacent[i] += c
            visit(m + c, mask)
            for i in group:
                degree[i] -= 1
                adjacent[i] -= c
            columns.pop()

    visit(0, 1)
    # Independent count by number of columns and total size.
    table = [[0] * N for _ in range(17)]
    table[0][0] = 1
    for c in [1] * 4 + [2] * 6 + [3] * 4 + [4]:
        for k in range(1, 17):
            for m in range(c, N):
                table[k][m] += table[k - 1][m - c]
    assert counts == [sum(row[m] for row in table) for m in range(N)]
    print("size, all masks up to column permutation, tested, lower bound / 10^8")
    for m in range(1, N):
        assert checked[m]
        print(m, counts[m], checked[m], minimum[m])
    print("Total", sum(counts) - 1, sum(checked), "minimum", min(minimum))


if __name__ == "__main__":
    check_colors()
    price = A * Q(125, 8) + B + C * Q(5, 2) + D * Q(25, 4)
    assert price == Q(21969, 8000) < Q(5, 2) * log_bounds(3)[0]
    assert A + B + C + D + L * K * H + 1 < log_bounds(N)[0]
    certificate()
