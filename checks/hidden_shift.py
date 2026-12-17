"""Two finite checks on conditional entanglement. All logarithms are base two."""

from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, prod

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

getcontext().prec = 60
UNIT = 1 << 80
LN2 = Decimal(2).ln()


@lru_cache(None)
def log(n):
    """A scaled logarithm with absolute error below two grid units."""
    assert isinstance(n, int) and 0 < n < 10**60
    return int(Decimal(n).ln() * UNIT / LN2)


def entropy(weights):
    weights = list(weights)
    total = sum(weights)
    return F(total * log(total) - sum(w * log(w) for w in weights if w), total * UNIT)


# Seven flags. Each row is indexed by 3*h+t. Its columns are the
# early numerator, then the four late numerators. Use 1/2 on nulls.
P = 1 << 26
HALF = P // 2
REPLIES = (
    (39167378, 52583573, 30489949, 8184220, 36346315),
    (38579068, 54262236, 30322083, 8375560, 34964393),
    (38128992, 53693005, 30286722, 8769753, 34282091),
    (25294894, 30187034, HALF, 16506053, 16902480),
    (26727660, 31321038, HALF, 20189721, 18481011),
    (27269261, 32381485, HALF, 19795020, 19526527),
    (33543232, 32076255, 40069112, HALF, HALF),
    (33855311, 33327650, 40229503, HALF, 17097351),
    (35123758, 34597984, 41644093, HALF, 25529272),
    (27340387, 6173952, 26802601, 39226975, HALF),
    (27439279, 9281836, 26696222, 39342728, HALF),
    (26569691, 8070378, 25479365, 41582505, HALF),
    (26786813, 18618578, 8057318, 26736403, 39585647),
    (27648341, 21525776, 8259789, 27536599, 42509426),
    (29241677, 25349304, 8677863, 27919676, 46269120),
)
SILENT = (32085012, 32089220, 32092506)
TOTAL = 651 * 5 * 2**14


def compositions(n, m):
    if m == 1:
        yield (n,)
    else:
        for j in range(n + 1):
            for tail in compositions(n - j, m - 1):
                yield (j,) + tail


def words(counts):
    return factorial(7) // prod(factorial(c) for c in counts)


def valid(j):
    return (j[1] + 2 * j[2]) % 3 == 0 and (max(j) <= 4 or j == (0, 5, 2))


def presentations():
    """Check the ambiguity rule on every multiset, starting at shift zero."""
    shapes = list(product(range(2), range(3)))
    counts = Counter()
    for hist in compositions(7, 6):
        a = [(k, 2 + j) for (k, j), m in zip(shapes, hist) for _ in range(m)]
        legal = []
        for h in range(5):
            pairs = [((x - h) % 5, (y - h) % 5) for x, y in a]
            if all((x < 2) != (y < 2) for x, y in pairs):
                high = [max(p) - 2 for p in pairs]
                if valid(tuple(high.count(i) for i in range(3))):
                    legal.append(h)
        if 0 in legal:
            j = tuple(hist[i] + hist[i + 3] for i in range(3))
            low = sum(hist[3:])
            plus = j == (4, 3, 0) and low == 2
            minus = j == (0, 5, 2) and low == 3
            assert legal == ([0, 2] if plus else [0, 3] if minus else [0])
            counts[len(legal)] += 5 * words(hist)
    assert counts == {1: 409290, 2: 2 * 3675}


def seven_histograms():
    # Categories are (low index, high index, high survives).
    cats = list(product(range(2), range(3), range(2)))
    terms = Counter()
    for hist in compositions(7, 12):
        j = tuple(
            hist[2 * i] + hist[2 * i + 1] + hist[2 * i + 6] + hist[2 * i + 7]
            for i in range(3)
        )
        if not valid(j):
            continue
        ones = sum(hist[6:])
        if j == (0, 5, 2) and ones == 3:
            continue  # This presentation is counted with its partner.
        t = hist[8] + hist[9] if j == (4, 3, 0) and ones == 2 else -1
        x, e = [0] * 5, [0] * 5
        for count, (low, high, survives) in zip(hist, cats):
            x[2 + high if survives else low] += count
            e[low if survives else 2 + high] += count
        for h in range(5):
            shifted = x[-h:] + x[:-h]
            s = min(range(4), key=lambda i: shifted[i] + shifted[i + 1])
            loss = tuple(e[-h:] + e[:-h])
            terms[loss, s, h, t] += words(hist)
    assert sum(c for (*_, t), c in terms.items() if t >= 0) == 3675 * 128
    assert sum(c * (1 + (t >= 0)) for (*_, t), c in terms.items()) == TOTAL
    return terms


def price(terms, timing):
    """Evaluate the positive witness and its cross-entropy upper bound."""
    rows = Counter()
    items = []
    for (loss, s, h, t), count in terms.items():
        if timing == "silent":
            s = 0
        distinct = words(loss)
        assert count % distinct == 0
        group = (h, t, s if timing == "late" else 0)
        options = [(h, P)]
        if t >= 0:
            p = (
                SILENT[t]
                if timing == "silent"
                else REPLIES[3 * h + t][group[2] + (timing == "late")]
            )
            assert 0 < p < P
            options = [(h, p), ((h + 2) % 5, P - p)]
        for r, numerator in options:
            mass = len(options) * numerator
            row = (loss, s, r)
            rows[row] += count // distinct * mass
            items.append((row, group, mass, count, len(options)))
    cost = Counter()
    score = total = 0
    for row, group, mass, count, choices in items:
        loss, s, r = row
        surprise = log(rows[row]) - log(mass)
        score += count * mass * surprise
        total += count * mass
        cost[group, r] += count * choices * P * surprise
    assert total == P * TOTAL
    upper = sum(max(cost[g, r] for r in range(5)) for g in {g for g, r in cost})
    assert upper >= score
    return F(score, total * UNIT), F(upper, total * UNIT)


def seven():
    presentations()
    terms = seven_histograms()
    for timing, lower, upper in [
        ("early", "6.08632918", "6.08632920"),
        ("late", "6.08687149", "6.08687154"),
        ("silent", "7.34086842", "7.34086843"),
    ]:
        trial, ceiling = price(terms, timing)
        assert F(lower) + F(4, UNIT) < trial <= ceiling < F(upper) - F(4, UNIT)
        print(f"Seven, {timing:<6}    {lower} < optimum < {upper}")


# Thirty-two flags. Keep the first name to compute the one-site marginal.
def half(first=None):
    counts = Counter({(0, 0, True): 1})
    for i in range(16):
        new = Counter()
        for (k, residue, ok), weight in counts.items():
            for x in range(5) if i or first is None else (first,):
                r = (residue + x) % 5
                end = i in (7, 15)
                new[k + (x < 2), 0 if end else r, ok and (not end or r == 0)] += weight
        counts = new
    return counts


def replies(c):
    weight = 1 + 7 * 2**c
    return F(log(8 * 6**16), UNIT) - F(weight * log(weight), UNIT * 8 * 2**c)


def thirty_two():
    # Joint law of the first name and both actual bits.
    first = Counter()
    last = half()
    for x in range(5):
        for (m, _, ok), a in half(x).items():
            for (n, _, test), b in last.items():
                preferred = (2 * (m >= 7) + (n >= 7)) ^ (3 if ok and test else 0)
                for s in range(4):
                    first[x, s] += a * b * (2045 if s == preferred else 1)
    den = 2048 * 5**32
    assert sum(first.values()) == den
    joint, rows, reports = Counter(), Counter(), Counter()
    large = 0
    for (x, s), mass in first.items():
        reports[s] += mass
        for e in range(5):
            if e == x:
                continue
            # Mixture at one coordinate after summing out all other cuts.
            weights = []
            for r in combinations(range(5), 2):
                if (x in r) == (e in r):
                    continue
                high = e if x in r else x
                crosses = (x < 2) != (e < 2)
                factor = 2 * int((high < 2) == bool(s // 2)) if crosses else 1
                weight = 1 + 7 * factor
                weights.append(weight)
                rows[e, r, s] += mass * weight
                joint[x, e, r, s] += mass * weight
                large += mass * weight * (x not in r)
            assert len(weights) == 6 and sum(weights) == 48
    assert sum(joint.values()) == sum(rows.values()) == den * 4 * 48
    rank = 32 * (1 + F(large, den * 4 * 48) * (F(log(3), UNIT) - 1))
    tie = F(32 * 5 * log(3), 6 * UNIT)
    hs = entropy(reports.values())
    noise = entropy([2045, 1, 1, 1])
    reply = sum(
        F(comb(16, c) * 3**c * 2 ** (16 - c), 5**16) * replies(c) for c in range(17)
    )
    full = F(32 * log(20), UNIT) + noise + 2 * reply
    marginal = entropy(rows.values())
    lower = full - hs - 32 * (marginal - hs)
    upper = 32 * (entropy(joint.values()) - marginal)
    margin = F(1024, UNIT)
    assert F("42.36933074") + margin < rank < F("42.36933075") - margin
    assert F("42.26566668") + margin < tie < F("42.26566669") - margin
    assert F("33.08908") + margin < lower < upper < F("37.12111") - margin
    assert F("1.97755") + margin < hs - noise < F("1.97756") - margin
    assert upper < F(16 * log(6), UNIT) < tie < rank
    print("Thirty-two, entropy  33.08908 < yield < 37.12111")
    print(f"Mean log rank        {float(rank):.12f}")
    print(f"Leading tie          {float(tie):.12f}")
    print(f"First information    {float(hs - noise):.12f}")
    print(f"Silence              {float(F(16 * log(6), UNIT)):.12f}")


if __name__ == "__main__":
    seven()
    thirty_two()
