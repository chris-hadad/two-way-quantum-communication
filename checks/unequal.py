"""Rational certificate for the ordered weighted pair bound.

Run python3 -BS checks/unequal.py. See damping/unequal.md for the reduction.
All matrix entries below are scaled by UNIT. No numerical solver.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial, gcd, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

UNIT = 2_000_000
A, C, L = (266_000, 25_800, 37_800)
OFFSET = 8 * A + 6 * C  # b = ln(8) - OFFSET / UNIT
K = Q(34, 5)
HALF = 18_270  # present corner with two marks
DIAGONAL = (0, 599_120, 1_271_580)
PENALTY = (0, 63_980, 112_860)
SQUARE = 18_000
LIMIT = 14


def logarithm(x):
    """Lower and upper rational bounds for ln(x), x >= 1."""
    x = Q(x)
    assert x >= 1
    k = x.numerator.bit_length() - x.denominator.bit_length()
    k -= x < 2**k

    def series(t):
        assert 0 <= t <= Q(1, 3)
        lo = 2 * sum(t**j / j for j in range(1, 45, 2))
        return lo, lo + 2 * t**45 / (45 * (1 - t * t))

    reduced = series((x - 2**k) / (x + 2**k))
    two = series(Q(1, 3))
    return tuple(u + k * v for u, v in zip(reduced, two, strict=True))


def constants():
    """Check the support cut, entry comparisons and final strict signs."""
    r = Q(8, 3)
    saving = (OFFSET - A * r**2 - 2 * C * r) / UNIT
    assert saving == Q(5707, 45000)
    root = logarithm(8)[1] - saving
    assert root < Q(16, 9) * logarithm(3)[0] - Q("0.000469")
    assert root < Q("2.817035") * logarithm(2)[0]
    assert root * Q(3, 16) < Q("0.528194") * logarithm(2)[0]
    price = A + C
    change = L * (K - 1)
    assert price > change and A + L > 0 and K >= r
    full = logarithm(8)[1] + (A + 2 * C + L * (K - 1) ** 2 - OFFSET) / UNIT
    assert logarithm(8)[0] > Q(OFFSET, UNIT)
    assert logarithm(15)[0] + Q(1, 30) > 1 + full

    # Distinct rows and columns. A missing corner has both flags.
    for u, v, s, t in product(range(2), repeat=4):
        g = (0, HALF // 2, L // 2)
        assert (A + g[u + v] + g[s + t]) ** 2 <= (
            (A + Q(L * (u + t), 2)) * (A + Q(L * (v + s), 2))
        )
    assert L >= HALF * 2
    # Adjacent cells. On opposite marks a two-class estimate refunds
    # part of the loss, with a diagonal deduction on each marked edge.
    half_change = price - change / 2
    extra = 36_672
    assert 0 < half_change - extra
    assert (half_change - extra) ** 2 <= price * (price - change)
    assert DIAGONAL[1] + extra <= L * (K - 1) ** 2 / 2
    assert DIAGONAL[2] <= L * (K - 1) ** 2
    for h, g in product(range(3), repeat=2):
        low = price - PENALTY[h] - PENALTY[g]
        assert low > 0
        if h == g == 1:
            assert low <= half_change - Q(extra, 2)
        else:
            # The two directed numbers of deductions are distributed
            # as unevenly as the flags of these two cells permit.
            u = (h >= 1) + (g == 2)
            v = h + g - u
            assert low**2 <= (price - change * u / 2) * (price - change * v / 2)
    for h in (1, 2):
        assert PENALTY[h] ** 2 <= SQUARE * (
            DIAGONAL[h] - 2 * Q(12, 5) * PENALTY[h]
        )
    return saving


def entropy_bounds(m):
    """Round down the quadratic remainder and b - ln(m)."""
    y = Q(isqrt(10**12 * m // 15), 10**6)
    assert 0 < y < 1 and y**2 <= Q(m, 15)
    d = (1 - y**2 - 2 * y**2 * logarithm(1 / y)[1]) / (1 - y) ** 2
    shift = logarithm(Q(8, m))[0] if m <= 8 else -logarithm(Q(m, 8))[1]
    return int(UNIT * d), (UNIT * shift // 1) - OFFSET


def shapes(left, rows=(0,) * 6, col=5, cap=6):
    """Columns have decreasing degrees. Sort rows after every choice."""
    if not left:
        yield rows
        return
    for r in range(min(cap, left), 0, -1):
        if left > (col + 1) * r:
            break
        seen = set()
        for ones in combinations(range(6), r):
            more = list(rows)
            for i in ones:
                more[i] |= 1 << col
            key = tuple(sorted(more))
            if key not in seen:
                seen.add(key)
                yield from shapes(left - r, key, col - 1, r)


def graphs(m):
    """Remove relabelings of equal-degree columns. Keep both sides of ties."""
    seen = set()
    for g in shapes(m):
        if g in seen:
            continue
        a = tuple(sorted((x.bit_count() for x in g), reverse=True))
        b = tuple(sum((x >> j) & 1 for x in g) for j in range(5, -1, -1))
        assert sum(a) == sum(b) == m and tuple(sorted(b, reverse=True)) == b
        swaps = [1 << j for j in range(5) if b[5 - j] == b[4 - j] > 0]
        pending = [g]
        seen.add(g)
        while pending:
            row = pending.pop()
            for bit in swaps:
                new = tuple(sorted(
                    x ^ (3 * bit if (x ^ (x >> 1)) & bit else 0) for x in row
                ))
                if new not in seen:
                    seen.add(new)
                    pending.append(new)
        # The price and sphere test are symmetric under transposition.
        yield a >= b, tuple(
            (i, j) for i, x in enumerate(g) for j in range(6) if (x >> j) & 1
        )


def orbit_totals():
    """Independently count all row/column orbits by the fixed-point formula."""
    types = Counter()
    for perm in permutations(range(6)):
        seen = set()
        lengths = []
        for i in range(6):
            if i in seen:
                continue
            n = 0
            while i not in seen:
                seen.add(i)
                n += 1
                i = perm[i]
            lengths.append(n)
        types[tuple(sorted(lengths))] += 1
    out = [0] * (LIMIT + 1)
    for (r, s), (u, v) in product(types.items(), repeat=2):
        p = [1] + [0] * LIMIT
        for i, j in product(r, u):
            count = gcd(i, j)
            size = i * j // count
            for _ in range(count):
                for k in range(LIMIT, size - 1, -1):
                    p[k] += p[k - size]
        for k, n in enumerate(p):
            out[k] += s * v * n
    return [Q(n, factorial(6) ** 2) for n in out]


def positive(matrix):
    """Positive leading principal minors by fraction-free elimination."""
    m = [row.copy() for row in matrix]
    n = len(m)
    prev = 1
    for k, top in enumerate(m):
        pivot = top[k]
        if pivot <= 0:
            return False
        for i in range(k + 1, n):
            row = m[i]
            for j in range(i, n):
                row[j] = (row[j] * pivot - top[i] * top[j]) // prev
        prev = pivot
    return True


def test(g, d, shift, counts, equality):
    """Try the negative-square bound first, then resolve individual flags."""
    n = len(g)
    pos = set(g)
    assert len(pos) == n
    rows = [[k for k, (s, _) in enumerate(g) if s == i and k != u]
            for u, (i, _) in enumerate(g)]
    cols = [[k for k, (_, t) in enumerate(g) if t == j and k != u]
            for u, (_, j) in enumerate(g)]
    neighbors = [r + c for r, c in zip(rows, cols, strict=True)]
    order = sorted(range(n), key=lambda u: -len(neighbors[u]))
    mat = [[A + C * ((i == s) + (j == t))
            + (L // 2) * (((i, t) not in pos) + ((s, j) not in pos))
            for s, t in g] + [-d] for i, j in g]
    mat.append([-d] * n + [n * d])
    for i in range(n):
        mat[i][i] += d + shift

    def square(u, sign):
        # Add sign times 0.009 (sum of neighbors - 2.4 x_u)^2.
        r = neighbors[u]
        mat[u][u] += sign * 144 * (SQUARE // 25)
        for i in r:
            mat[u][i] -= sign * 12 * (SQUARE // 5)
            mat[i][u] -= sign * 12 * (SQUARE // 5)
            for j in r:
                mat[i][j] += sign * SQUARE

    def resolve(u, h, sign):
        mat[u][u] += sign * DIAGONAL[h]
        for i in neighbors[u]:
            mat[u][i] -= sign * PENALTY[h]
            mat[i][u] -= sign * PENALTY[h]
        for i in rows[u]:
            for j in cols[u]:
                mat[i][j] += sign * h * (HALF // 2)
                mat[j][i] += sign * h * (HALF // 2)

    def visit(depth, marks):
        if positive(mat):
            counts[depth] += 1
            return
        if depth == n:
            dims = sorted((len({i for i, _ in g}), len({j for _, j in g})))
            assert n == 8 and dims == [2, 4] and marks == 0, (g, marks)
            assert d + shift > 0 and all(sum(row) == 0 for row in mat)
            assert positive([row[:n] for row in mat[:n]])
            equality.append(g)
            counts[depth] += 1
            return
        u = order[depth]
        square(u, 1)
        for h in range(3):
            resolve(u, h, 1)
            visit(depth + 1, marks + h)
            resolve(u, h, -1)
        square(u, -1)

    for u in range(n):
        square(u, -1)
    visit(0, 0)


def main():
    saving = constants()
    assert HALF % 2 == L % 2 == SQUARE % 25 == 0
    assert positive([[3, 2], [2, 2]])
    assert not positive([[3, 2], [2, 1]])
    assert not positive([[4, 2], [2, 1]])
    totals = orbit_totals()
    overall = Counter()
    equality = []
    for m in range(1, LIMIT + 1):
        d, shift = entropy_bounds(m)
        counts = Counter()
        checked = seen = 0
        for keep, g in graphs(m):
            seen += 1
            if keep:
                test(g, d, shift, counts, equality)
                checked += 1
        assert seen == totals[m]
        assert sum(n * 3 ** (m - k) for k, n in counts.items()) == checked * 3**m
        print(m, "orbits", seen, "tested", checked, "certified", counts.total(),
              "max depth", max(counts), flush=True)
        overall.update(counts)
    assert len(equality) == 1
    print("Certified matrices", overall.total(), "singular", len(equality),
          "mean limit ln(8) minus", saving)


if __name__ == "__main__":
    main()
