"""Exact controls on original two-site labels for the two-block calculations."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, prod
import sys

names = frozenset(range(5))
sides = [frozenset(s) for n in (1, 2) for s in combinations(names, n)]
words = tuple(product(names, repeat=2))
large = frozenset(range(3))
small = names - large
cut = (small, small)


def charge():
    # One marked corner, at strength 1/16. A four-corner sum
    # counts each of the four full lines twice.
    g = {x: 4096 + (256 if x == (0, 0) else -256) for x in words}
    distinct = sum((int(i < 2) + int(j < 2)) * g[i, j] for i, j in words)
    repeated = sum(
        g[i, x] + g[x, j] for i, j in product(range(2), repeat=2) for x in names
    )
    assert distinct == 19 * 4096 and repeated == 2 * distinct
    assert F(repeated - distinct, 4 * 256) == 76
    # At t<=1/46 logarithmic prices from the weak column's entropy reserve.
    assert F(88, 4096) < F(1, 46)
    assert F(12, 5) / 46 < F(".625") * F(2, 23)
    assert F(1, 4096) < F(1, 2 * 1296)
    # Tail and rounding bounds for the fixed-point logarithms.
    L = 2**38
    assert 2 * L * F(1, 3) ** 33 / (33 * (1 - F(1, 9))) < 1
    assert 58 * 100 + L // 2**30 + 513 < 10000
    assert L * F(1, 2**14) ** 2 / 2 == 512


def quadrant(r, x):
    return tuple(product(*(s if a in s else names - s for s, a in zip(r, x))))


def fixed():
    # Rebuild the anchor test from sets, without bit-row sums.
    pairs = tuple(combinations(names, 2))
    for m in (99, 231, 7399):
        positive = {x for x in words if (m >> (5 * x[0] + x[1])) & 1}
        anchors = 0
        best = 0
        for a in product(pairs, repeat=2):
            eligible = list(
                product(
                    *(
                        [s for s in sides if len(s.intersection(edge)) == 1]
                        for edge in a
                    )
                )
            )
            assert len(eligible) == 64
            corners = tuple(product(*a))
            ref = []
            for r in eligible:
                if any(len(s) != 2 for s in r):
                    continue
                q = [set(quadrant(r, x)) for x in corners]
                if all(cell <= positive or not cell & positive for cell in q):
                    ref.append(prod(len(cell) for cell in q if cell <= positive))
            if not ref:
                continue
            anchors += 1
            assert min(ref) == max(ref)
            for r in eligible:
                cells = {x: positive.intersection(quadrant(r, x)) for x in corners}
                cost = prod(len(cell) for x, cell in cells.items() if x in positive)
                assert cost <= ref[0]
                if any(cell and x not in positive for x, cell in cells.items()):
                    assert cost < ref[0]
                best = max(best, cost)
        assert anchors == 36 and best == len(positive)
        print("Endpoint mask", m, "anchors", anchors, "largest product", best)


def crossing():
    # A three-answer asymmetric channel. One exact hole and one bias magnitude
    # below 1/46 are present. Alice uses one fixed cut pair.
    b = ((F(0), F(1, 2), F(1, 2)), (F(33, 128), F(63, 128), F(1, 4)))
    assert all(sum(row) == 1 for row in b)
    mid = [(p + q) / 2 for p, q in zip(*b)]
    bias = [(q - p) / (p + q) for p, q in zip(*b)]
    assert bias == [1, -F(1, 127), -F(1, 3)]
    assert sum(c * t for c, t in zip(mid, bias)) == 0
    # The plus column is allocated in proportion to the two deficits.
    for j in (1, 2):
        a = -mid[j] * bias[j]
        for i in (0, 1):
            assert a * (1 + (2 * i - 1) * bias[0]) + b[i][j] == a + mid[j]
    assert sum(-mid[j] * bias[j] for j in (1, 2)) == mid[0]

    C = {(i, j) for i in large for j in large if i != j}
    assert sum(1 << (5 * i + j) for i, j in C) == 3238
    rows = defaultdict(dict)
    # The two small endpoints are independent and the two large ones are
    # uniform on C. The fixed reply cut crosses every occupied pair.
    for hi, lo in product(C, product(small, repeat=2)):
        # For the scaled column 2 1_C, (2 beta k + alpha m)/4 = ln 2.
        pairs = tuple(zip(hi, lo))
        k = sum(2 for x in product(*pairs) if x in C)
        m = sum(2 * ((x[0] in pairs[0]) + (x[1] in pairs[1])) for x in C)
        assert k == 2 and m == 8 and F(8, 9) ** (2 * k) * F(3, 2) ** m == 2**4
        for bits in product((0, 1), repeat=2):
            x = tuple(edge[i] for edge, i in zip(pairs, bits))
            e = tuple(edge[1 - i] for edge, i in zip(pairs, bits))
            assert (x in C) == (x in quadrant(cut, hi))
            for s, p in enumerate(b[int(x in C)]):
                if p:
                    assert x not in rows[e, s, cut]
                    rows[e, s, cut][x] = p / 96
    # All Schmidt lists are uniform. The scaled first column earns (ln 6)/2
    # against ln 2, even though the full yield is strictly below ln 6.
    sizes = defaultdict(F)
    first = defaultdict(F)
    for (e, s, r), row in rows.items():
        assert len(set(row.values())) == 1
        sizes[len(row)] += sum(row.values())
        if s == 0:
            first[len(row)] += sum(row.values()) / mid[0]
    assert dict(first) == {6: F(1, 2)} and 6 > 2**2
    assert dict(sizes) == {4: F(3, 4), 6: F(1, 4)} and 4**3 * 6 < 6**4
    print("Asymmetric posterior sizes", dict(sizes), "scaled first column", dict(first))


def stochastic():
    # ln(3/2) = 2 atanh(1/5). Bound the tail by a geometric series.
    lo = sum(2 * F(1, 5) ** n / n for n in range(1, 12, 2))
    hi = lo + 2 * F(1, 5) ** 13 / (13 * (1 - F(1, 25)))
    assert F(".40546510") < lo < hi < F(".40546511")
    d = F(1, 16)
    assert (1 + d) / (1 - d) == F(17, 15) and 6 * d < (1 - d) / 2
    bound = {2: F(".190"), 3: F(".217")}
    m = {4: F(".208"), 5: F(".343"), 6: F(".478")}

    def a(i):
        return 2 * (1 - F(1, i))

    def b(i, j):
        return bound[i] + a(5 - j) * m[i + 5 - j]

    V = H = 0
    for i, j in product((2, 3), repeat=2):
        for alpha in (lo, hi):
            assert abs(alpha * i - 1) < bound[i]
            assert abs(alpha * (i + j) - 1) / 3 < m[i + j]
            assert max((alpha * i - 1) ** 2, (alpha * (i + j) - 1) ** 2 / 3) < F(".685")
        assert a(i) * b(i, j) + a(j) * b(j, i) + a(i) * a(j) * m[i + j] < F("2.35")
        V += (b(i, j) ** 2 + b(j, i) ** 2 + m[i + j] ** 2) / 4
        H += a(i * j) ** 2 / 4
    assert V < F(".94") and H < F("2.742")
    L, rho, c = F(".622"), F(".08"), 1 / (2 * (1 + d))
    tau = 1 - d - d * d / (1 + d) - rho
    assert 0 < 1 / (2 * (tau - F("2.35") * d / 3)) < L
    vmax, wmax = F(".058"), F(".127")
    assert 2 * L * F(".94") * d * d / rho < vmax
    assert 2 * c * F("2.742") * d * d / rho < wmax
    assert L * F(".685") * (1 + vmax / (2 * (1 - vmax / 3))) < F(".439")
    assert c * (1 - wmax / 2) > F(".440")
    print("Rational stochastic bounds passed")


def reserve():
    """Use the norm estimates (2) from the weak-input proof."""
    d, rho, kappa = F(1, 23), F(".054"), F(2, 23)
    c = 1 / (2 * (1 + d))
    tau = 1 - d - d * d / (1 + d) - rho - kappa
    L = F(".642")
    assert 0 < 1 / (2 * (tau - F("2.35") * d / 3)) < L
    vmax, wmax = F(".043"), F(".093")
    assert 2 * L * F(".94") * d * d / rho < vmax
    assert 2 * c * F("2.742") * d * d / rho < wmax
    assert L * F(".685") * (1 + vmax / (2 * (1 - vmax / 3))) < F(".450")
    assert c * (1 - wmax / 2) > F(".456")

    assert F(2, 5) * ((1 - d) / 2 - 6 * d) > kappa * F(".625")
    print("Small-bias interval and reserve passed")


def count():
    # Burnside count. A complemented fixed mask would have exactly 12.5 ones.
    ps = tuple(permutations(range(5)))
    total = 0
    for p, q, flip in product(ps, ps, (False, True)):
        move = [
            5 * q[j] + p[i] if flip else 5 * p[i] + q[j]
            for i, j in product(range(5), repeat=2)
        ]
        seen = set()
        fixed = 1
        for i in range(25):
            if i not in seen:
                fixed *= 2
                while i not in seen:
                    seen.add(i)
                    i = move[i]
        total += fixed
    assert total == 1507 * 4 * factorial(5) ** 2
    print("Burnside count", total // (4 * factorial(5) ** 2))


def adverse():
    table = ("00000", "11111", "00000", "00001", "11111")
    values = []
    for color, rows, cols in (("0", {0, 2, 3}, {0, 2}), ("1", {1, 3, 4}, {0, 2, 3})):
        assert 0 in cols and 1 not in cols
        for subset in (cols, names - cols):
            values.append(sum(table[i][j] == color for i, j in product(rows, subset)))
    assert values == [6, 8, 6, 5] and prod(values) == 1440 > 1296
    print("The unweighted grid fails", values)


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:]:
        raise SystemExit("Enable assertions")
    charge()
    count()
    stochastic()
    reserve()
    adverse()
    fixed()
    crossing()
