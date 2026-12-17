"""Exact checks for the six projections on seven flags. Run without -O."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product


if not __debug__:
    raise SystemExit("Run with assertions enabled")
D = F(5, 2) ** 7
U, V, W = 7, 56, 64
ALL = U | V | W
FLIP = (0, U, ALL, V | W)
MARK = (U, V, U, V)


@lru_cache(None)
def logarithm(x):
    """Return rational lower and upper endpoints for ln x."""
    assert isinstance(x, F) and x > 0
    z = (x - 1) / (x + 1)
    total = 2 * sum(z**k / k for k in range(1, 100, 2))
    err = 2 * abs(z) ** 101 / (101 * (1 - z * z))
    return total - err, total + err


def exp_upper(x):
    assert 0 <= x <= 1
    term = total = F(1)
    for i in range(1, 14):
        term *= x / i
        total += term
    return total + 2 * term * x / 14


def embedding():
    # Each preparation column, then all possible ordered choices at the pair {0,1}.
    pairs = list(combinations(range(5), 2))
    for i, j in pairs:
        counts = Counter(tuple(sorted((p[i], p[j]))) for p in permutations(range(5)))
        assert counts == Counter({a: 12 for a in pairs})
        singleton = {i}
        assert (i in singleton) != (j in singleton)
    assert 120**7 == 12**7 * 10**7
    for s in range(4):
        cuts = [{2, 3, 1 ^ ((FLIP[s] >> j) & 1)} for j in range(7)]
        assert all(sum((i in c) != (j in c) for i, j in pairs) == 6 for c in cuts)
        for o in range(128):
            high = sum(int(((o >> j) & 1) in c) << j for j, c in enumerate(cuts))
            assert high == o ^ FLIP[s]
            assert (ALL ^ o) ^ FLIP[s] == ALL ^ high
    print(
        "Checked 10 permutation columns, 4 x 128 orientations and 6 crossing pairs per cut"
    )


def projections():
    # Unscaled amplitude a + b sqrt(28). Sum over surviving high registers
    # before squaring. Uniform low and unmarked registers integrate to one.
    table = {}
    for mask in range(16):
        fibers = defaultdict(lambda: [0, 0])
        for indices in product(range(3), repeat=4):
            word = [2 if i == 0 else -1 for i in indices]
            a, b = 10 + sum(word[:3]), word[3]
            assert a > 0 and (b >= 0 or a * a > 28 * b * b)
            key = tuple(i for j, i in enumerate(indices) if not (mask >> j) & 1)
            fibers[key][0] += a
            fibers[key][1] += b
        assert sum(a * b for a, b in fibers.values()) == 0
        numerator = sum(a * a + 28 * b * b for a, b in fibers.values())
        denom = 162 * 81 * 3 ** mask.bit_count()
        xi = F(numerator, denom)
        key = ((mask & 7).bit_count(), mask >> 3)
        assert xi == 1 - F(key[0] + 28 * key[1], 81)
        table[key] = xi
    assert table[0, 0] == 1
    targets = [table[1, 0]] * 3 + [table[0, 1], table[0, 0]]
    assert [81 * v for v in targets] == [80, 80, 80, 53, 81]
    assert 81 * table[3, 1] == 50 and 4 - sum(targets) + table[3, 1] == 0
    return table


def selector(table):
    winners = Counter()
    by_label = [Counter() for _ in range(4)]
    good = 0
    for o in range(128):
        options = []
        for s in range(4):
            high = o ^ FLIP[s]
            k, d, w = high.bit_count(), (high & MARK[s]).bit_count(), high >> 6
            box = 3**k * 2 ** (7 - k)
            size = box * table[d, w]
            v = size / D
            lo, hi = logarithm(v)
            options.append((v - 1 - hi, v - 1 - lo, abs(v - 1), s, k, d, w, size))
        best, *others = sorted(options)
        assert all(b[0] - best[1] > F(".00594") and b[2] > best[2] for b in others)
        s, k, d, w, size = best[3:]
        assert size.denominator == 1 and 2 <= size <= 3**k * 2 ** (7 - k)
        winners[k, d, w, int(size)] += 1
        by_label[s][int(size)] += 1
        hit = all(k <= 3 + 2 * w for _, _, _, _, k, d, w, size in options)
        assert hit == (
            (o & U).bit_count() in (1, 2) and (o & V).bit_count() == 1 + (o >> 6)
        )
        good += hit
    assert good == 36 and all(h == by_label[0] for h in by_label)
    assert by_label[0] == Counter(
        {424: 1, 432: 1, 600: 3, 612: 9, 624: 6, 632: 9, 640: 3}
    )
    assert winners == Counter(
        {
            (3, 0, 0, 432): 4,
            (4, 0, 1, 424): 4,
            (4, 1, 0, 640): 12,
            (5, 1, 1, 624): 12,
            (4, 2, 0, 632): 36,
            (5, 2, 1, 612): 36,
            (4, 3, 0, 624): 12,
            (5, 3, 1, 600): 12,
        }
    )
    print("Checked 128 unique winners and all eight support counts")
    mean = sum(m * n for m, n in by_label[0].items()) / (32 * D)
    assert mean == F(78064, 78125) == F(".9992192")
    cost_lo, cost_hi = [
        -sum(n * logarithm(m / D)[i] for m, n in by_label[0].items()) / 32
        for i in (1, 0)
    ]
    assert F(".004633565671") < cost_lo <= cost_hi < F(".004633565672")
    a, b = logarithm(F(5, 2))
    c, d = logarithm(F(3))
    assert (
        F(".005463439221")
        < 7 * (a - 5 * d / 6)
        <= 7 * (b - 5 * c / 6)
        < F(".005463439222")
    )
    print("Mean v = .9992192, .004633565671 < -mean ln v < .004633565672")
    print("Target in (.005463439221, .005463439222), 36 common zero refunds")


def grouping(groups):
    assert sum(groups) == ALL and all((g & h) == 0 for g, h in combinations(groups, 2))
    m = len(groups)
    for high, low in product(range(128), repeat=2):
        passed = [not (high & g or low & (ALL ^ g)) for g in groups]
        weight = m - 1 - sum(passed) + (not high)
        if low:
            assert weight >= m - 2 + (not high)
        else:
            assert weight == max(0, sum(bool(high & g) for g in groups) - 1)
        for i in range(4):
            if not passed[i] and (low or high != groups[i]):
                assert weight >= 1
    print(f"Checked {m + 1} projections on all 16384 endpoint component supports")


def stability():
    grouping([1, 2, 4, W, V])
    T = F(3, 2000)
    eps = F(1, 4000)
    assert 6 * eps == T
    assert F(".785") ** 2 < F(50, 81) - eps - T / 4
    assert F(50, 81) + eps < F(".786") ** 2
    assert 2 * F(".07275") ** 2 < F(1, 81) - eps - T
    interaction = 3 * F(3, 2) ** 3 - 1 - 2 - F(3, 2)
    assert interaction == F(45, 8)
    assert T * interaction < F(".0919") ** 2
    t, M = F(".66"), F(".7645")
    assert F(".786") - 3 * F(".07275") + F(".0919") < t
    assert t / 2 < M < 2 * t
    assert 2 * (t * t + M * M - t * M) / 3 < F(28, 81) - eps - T
    assert (F(".785") + M) ** 2 / 3 > F(".8")
    print("T <= .0015, one special symbol has probability > .80")


def refunds():
    for r, p in [(F(3**3 * 2**4, D), F(1)), (F(3**5 * 2**2, 3 * D), F(".8"))]:
        assert 0 < r < p
        assert 1 - p + r * exp_upper(1 - r / p) < F(".95")
    assert F(".05") + logarithm(F(".95"))[1] < 0
    assert F(36, 128) * F(".05") == F(".0140625") > 7 * F(".000781")
    assert F(".389") * F(".0140625") > F(".005463439222")
    print("K* < .95 on the specified patterns, f - mean max R >= .0140625")
    print("A leading tie requires qualifying probability < .389")


if __name__ == "__main__":
    embedding()
    selector(projections())
    stability()
    refunds()
