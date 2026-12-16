"""All lengths, arbitrary joint preparations, one binary survivor report.

Standard-library integer and rational certificate. No search is needed.
Read the proof before interpreting a pass as a bound on a physical rate.
"""

from collections import Counter
from fractions import Fraction as R
from functools import cache, lru_cache
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod

if not __debug__:
    raise RuntimeError("Enable Python assertions")


# Axis type records the two small-side sizes and their intersection.
TYPES = [(i, j, k) for i in (1, 2) for j in (1, 2) for k in range(min(i, j) + 1)]
GRID = 65536
SCALE = 10**18
TARGET = R(8, 10**4)


def harmonic():
    # Upper-integrate 1/(1-t) by right endpoints with upward rounding.
    values = [0]
    for d in range(GRID - 1, 0, -1):
        values.append(values[-1] + (SCALE + d - 1) // d)
    return values


UPPER = harmonic()


@cache
def log_lower(x):
    """Lower bound on log(x), x >= 1.  The error is < 10^-16 for x <= 3."""
    assert x >= 1
    z = (x - 1) / (x + 1)
    a, b = z.numerator, z.denominator
    scale = 10**24
    return R(2 * sum(scale*a**k // (b**k*k) for k in range(1, 61, 2)), scale)


@cache
def marks(n, size):
    # Either a free level for a small box or a threshold for buying a large one.
    numerator = size * 2**n
    norm = 5**n
    if numerator >= norm:
        return 0, GRID * (numerator - norm) // numerator
    if 3 * numerator < norm:
        return GRID - 1, 0
    inv = R(norm, numerator)
    level = GRID * (1 + inv * (log_lower(inv) - 1))
    return min(GRID - 1, level.numerator // level.denominator), 0


def segment(n, start, end, words, paid):
    # Sum positive layers with unchanged marked sets over (start, end].
    # Input counts have denominators 5**n and 2**n respectively.
    if words <= 0:
        return 0
    count = words * 2**n
    cost = paid * 5**n
    last = min(end, GRID - (GRID * cost + count - 1) // count)
    if last <= start:
        return 0
    return max(0, count * (last - start) * SCALE -
               cost * GRID * (UPPER[last] - UPPER[start]))


def denominator(n):
    return 10**n * SCALE * GRID


@cache
def volume(n, k):
    # All box sizes and multiplicities of a single reply with k singleton cuts.
    out = Counter()
    for a in range(k + 1):
        for b in range(n - k + 1):
            size = 4**(k - a) * 2**b * 3**(n-k-b)
            out[size] += comb(k, a) * comb(n-k, b)
    assert sum(out.values()) == 2**n
    assert sum(m * s for s, m in out.items()) == 5**n
    return out


@cache
def profile(n, k):
    out = Counter()
    for size, multiplicity in volume(n, k).items():
        free, paid = marks(n, size)
        out[free, False] += size * multiplicity
        out[paid, False] += size * multiplicity
        out[paid, True] += multiplicity
    return [(i, out[i, False], out[i, True])
            for i in sorted({k for k, _ in out if k}, reverse=True)]


def marginal(n, i, j):
    changes = sorted(profile(n, i) + profile(n, j), reverse=True)
    words, paid, score = -5**n, 0, 0
    for ix, (top, a, b) in enumerate(changes):
        words += a
        paid += b
        bottom = changes[ix+1][0] if ix+1 < len(changes) else 0
        score += segment(n, bottom, top, words, paid)
    return score


def families(n, i, j):
    # Exact multiplicities of intersections classified in four blocks.
    for k in range(max(0, i+j-n), i+1):
        blocks = zip(("01", "23", "45", "678"), (k, i-k, j-k, n-i-j+k))
        for v in product(*(combinations_with_replacement(key, count) for key, count in blocks)):
            yield "".join("".join(b) for b in v)


@cache
def group(kind, k):
    """One block of k equivalent axes, indexed by the two small-side counts."""
    a, b, c = TYPES[int(kind)]
    table = {(0, 0): 1}
    for _ in range(k):
        nxt = Counter()
        for (i, j), t in table.items():
            for u, v, w in ((0, 0, 5-a-b+c), (1, 0, a-c),
                            (0, 1, b-c), (1, 1, c)):
                if w:
                    nxt[i+u, j+v] += t*w
        table = nxt
    assert sum(table.values()) == 5**k
    return table


@lru_cache(maxsize=192)
def joint(key):
    if not key:
        return {(1, 1): 1}
    a, b, _ = TYPES[int(key[-1])]
    table = Counter()
    for (u, v), m in group(key[-1], 1).items():
        x = a if u else 5-a
        y = b if v else 5-b
        for (r, s), weight in joint(key[:-1]).items():
            table[r*x, s*y] += m*weight
    assert sum(table.values()) == 5**len(key)
    return table


def intersection(key, i, j, needed):
    # Prefix sums for marking both tails of the two size distributions.
    n = len(key)
    sizes = [sorted(volume(n, k)) for k in (i, j)]
    rank = [{v: p for p, v in enumerate(s)} for s in sizes]
    a, b = map(len, sizes)
    table = [[0] * (b+1) for _ in range(a+1)]
    for (x, y), m in joint(key).items():
        table[rank[0][x]+1][rank[1][y]+1] = m
    for x in range(1, a+1):
        for y in range(1, b+1):
            table[x][y] += table[x-1][y] + table[x][y-1] - table[x-1][y-1]
    assert table[a][b] == 5**n
    levels, options = [], []
    for k, s in zip((i, j), sizes):
        levels.append([marks(n, v)[0] for v in s])
        high = [(len(s), 0)]
        for pos, v in reversed(list(enumerate(s))):
            if v * 2**n < 5**n:
                break
            high.append((pos, high[-1][1] + volume(n, k)[v]))
        options.append(high)
    score = start = 0
    for end in sorted(set(levels[0]+levels[1]) - {0}):
        low, left = (sum(v >= end for v in s) for s in levels)
        best = 0
        for h, p in options[0]:
            for g, q in options[1]:
                # Remove [low,h) rows and [left,g) columns, then restore the overlap.
                words = (5**n - table[h][b] + table[low][b] - table[a][g] +
                         table[a][left] + table[h][g] - table[h][left] -
                         table[low][g] + table[low][left])
                best = max(best, segment(n, start, end, words, p+q))
        score += best
        if 100*score >= 102*needed:
            break
        start = end
    return score


# Additional high-side subsets. Bit indices enumerate the small-side counts
# in lexicographic order over the consecutive axis-type blocks.
EXTRA = {
    "0666778": [21847, 283991, 292831, 292863, 17070079],
    "66666666788": [6, 7, 23, 55, 63, 319, 447, 17104895, 19202047, 19791871],
    "666668": [4095, 3971, 3584, 2048],
    "6666678": [16771119, 16678914, 16678912, 15204352],
    "6666688": [261431, 261383, 256006, 256000, 212992],
    "0666668": [16777215, 16772695, 16748119, 16748035, 16746496, 16648192, 16646144],
    "0666677": [1073741823, 1073703679, 1073375999, 1073375235, 1073364993,
                 1073364992, 1070612480, 1070596096],
    "0666678": [1099511627775, 1099510486367, 1099487417695, 1099487412235,
                 1099486986240, 1099109498880, 1099108974592],
    "0666688": [1073741823, 1073703647, 1073703503, 1073375823, 1073375311,
                 1073365065, 1073364992, 1070612480, 1070596096],
    "0666777": [4294967295, 4294892415, 4293712767, 4293707777, 4293689344,
                 4274552832, 4274520064],
    "666666688": [16771135, 16728071, 16728064, 16384000],
    "666666778": [4398027768575, 4396846940171, 4396846940160, 4321273970688],
}


def refine(key):
    n = len(key)
    counts = Counter(key)
    assert all(TYPES[int(k)][0] == TYPES[int(k)][1] for k in counts)
    pats = list(product(*(range(k+1) for k in counts.values())))
    mult = [prod(comb(k, i) for k, i in zip(counts.values(), p)) for p in pats]
    sizes = [prod(v**i * (5-v)**(k-i)
                  for (kind, k), i in zip(counts.items(), p)
                  for v in [TYPES[int(kind)][0]]) for p in pats]
    levels = [marks(n, v)[0] for v in sizes]
    grid = [(i, j, prod(group(kind, k).get((a, b), 0)
                       for (kind, k), a, b in zip(counts.items(), p, q)))
            for i, p in enumerate(pats) for j, q in enumerate(pats)]
    assert sum(t for _, _, t in grid) == 5**n and sum(mult) == 2**n
    score = start = 0
    for end in sorted(set(levels)-{0}):
        choices = []
        for bits in [0, *EXTRA[key]]:
            high = [v * 2**n >= 5**n and (bits >> i) & 1 for i, v in enumerate(sizes)]
            marked = [bool(p or level >= end) for p, level in zip(high, levels)]
            words = sum(p for i, j, p in grid if marked[i] and marked[j])
            paid = 2*sum(m for m, p in zip(mult, high) if p)
            choices.append((words, paid))
        edges = [start + (end-start)*v//16 for v in range(17)]
        score += sum(max(segment(n, a, b, words, cost) for words, cost in choices)
                     for a, b in zip(edges, edges[1:]))
        start = end
    return score


# Full-word prices in thousandths, grouped by the count of the first three
# small sides in each reply, and the fourth site's small/large memberships.
SCORES = {
    "6667": [1005, 998, 782, 1005, 1005, 782, 902, 997, 1005, 782, 782,
             1001, 997, 782, 782, 1176, 1052, 1052, 747, 1132, 902, 1052],
    "6668": [927, 977, 927, 977, 926, 977, 927, 977, 1274, 1003, 806, 1007],
}
# Tangency points for the pre-report masses. They need not sum to one.
POINTS = {
    "6667": [[234, 257, 0, 0, 3088, 2303, 2059, 2059],
             [0, 400, 0, 0, 2105, 2689, 1602, 3204],
             [596, 570, 1776, 2396, 2255, 2407],
             [538, 1067, 1100, 2581, 2133, 2581],
             [1758, 1627, 3205, 3410], [1152, 2212, 2011, 4625],
             [5240, 4760], [3507, 6493]],
    "6668": [[474, 37, 5693, 3795], [370, 2222, 4444, 2963],
             [1258, 3861, 4880], [1545, 6184, 2270],
             [3433, 6567], [3328, 6672], [10000], [10000]],
}


def tangent(a, w, p):
    if p <= a*w:
        return R(0), 1/w
    x = 1 - a*w/p
    assert 0 < x < 1
    f = a * (sum(x**j / factorial(j) for j in range(15)) + R(3, factorial(15)))
    return x*f, f*(1-x)/p


def full(key):
    # x,y = numbers of small sides on the first three axes; d,e are 0
    # for a small side at the last site and 1 for a large one.
    h = TYPES[int(key[-1])][-1]
    last = [[h, 2-h], [2-h, 1+h]]
    groups = {}
    for x in range(4):
        for y, d, e in product(range(4-x), range(2), range(2)):
            m = comb(3, x)*comb(3-x, y)*2**(x+y)*last[d][e]
            if m:
                groups[x, y, d, e] = m
    assert sum(groups.values()) == 625

    def ordered(g):
        x, y, d, e = g
        return min(g, (y, x, e, d))

    names = sorted({ordered(g) for g in groups})
    assert len(names) == len(SCORES[key])
    w = dict(zip(names, map(lambda z: R(z, 1000), SCORES[key])))
    score = 1 - sum(m*w[ordered(g)]/625 for g, m in groups.items())
    for x, d in product(range(4), range(2)):
        mult = comb(3, x)
        parts = [(R(16*m, 625*mult), w[ordered(g)])
                 for g, m in groups.items() if g[0] == x and g[2] == d]
        assert sum(a for a, _ in parts) == R(16*2**x*3**(3-x)*(2+d), 625)
        points = POINTS[key][2*x+d]
        assert len(parts) == len(points)
        lines = [tangent(a, t, R(p, 10000)) for (a, t), p in zip(parts, points)]
        f = sum(b for b, _ in lines) + max(m for _, m in lines)
        # Both answers contribute equally by exchange. Use log(f) <= f-1.
        score -= R(mult, 8) * max(0, f-1)
    return score / 4


W = R(7, 8)
# Trial support points times 10000, in ascending order of the first retained level.
ANCHORS = {
    (3, 3): (3735, 4065, 5716),
    (3, 4): (3507, 4065, 5716),
    (4, 3): (3623, 3720, 4774, 6860),
    (4, 4): (3248, 3640, 4774, 6860),
    (5, 3): (3653, 3686, 4079, 5667, 8232),
    (5, 4): (3256, 3352, 4079, 5667, 8232),
}


def exp_upper(x):
    assert 0 <= x <= 1
    return sum(x**i/factorial(i) for i in range(13)) + 2*x**13/factorial(13)


def one_tangent(alpha, w, p, y):
    """Upper bound on F(y) using the tangent at p, valid on the whole unit interval."""
    assert alpha > 0 and w > 0 and 0 <= p <= 1 and 0 <= y <= 1
    if p <= w*alpha:
        return y / w
    multiplier = 1 + (y-p)*w*alpha/p**2
    assert multiplier > 0
    return alpha*exp_upper(1-w*alpha/p)*multiplier


def named(n, size):
    # Equal cut sizes in the other n-1 positions, with i large sides.
    den = R(5, 2)**n
    levels = [(R(2)**(n-1-i)*3**i/den, comb(n-1, i)) for i in range(n)]
    single = sum(m*max(0, one_tangent(a, W, R(1), R(1))-1) for a, m in levels)
    other = 0
    assert len(ANCHORS[n, size]) == n
    for k, num in enumerate(ANCHORS[n, size]):
        p = R(num, 10_000)
        for y in (R(0), R(1)):
            val = sum(m*(one_tangent(a, W, p, y)
                         + one_tangent((size-1)*a, R(1), 1-p, 1-y)-1)
                      for a, m in levels[k:])
            other = max(other, val)
    # Size 3 uses one distinguished name. Opposing singletons use two.
    copies = 1 if size == 3 else 2
    floor = copies*((1-W)/5 - (single+other)/2**n)
    print(n, size, "named price per flag (billionths)", floor*10**9//n)
    assert floor > n*TARGET
    return floor



# The numerical arithmetic below is separate from the two-mask calculation.
# For length >= 26 use the effective number M of first answers per pair word.
M_MAX = R(1003, 500)
LAMBDA = R(431, 500)
QUOTA = R(509, 500)
UNIT = 10**12


@cache
def log_upper(x):
    assert R(1, 2) <= x <= 3
    return -log_lower(1/x) if x < 1 else log_lower(x) + R(1, 10**16)


def small_and_tail():
    # The positive odd series for x<=3 has z<=1/2. Include flooring.
    assert R(60, 10**24) + R(8, 3*61*2**61) < R(1, 10**16)
    C = log_lower(R(5, 2))
    c = R(5, 6)*log_lower(R(3))
    B = log_upper(R(6, 4))/2+log_upper(R(2))
    assert C > B + TARGET
    log7 = log_upper(R(7, 4)) + 2*log_upper(R(2))
    assert 2*C > (6*B+log7)/4 + 2*TARGET
    assert log_upper(R(5, 2)) - c < R(781, 10**6)
    assert log_upper(R(5, 2))-TARGET-c < -R(19, 10**6)
    # Reject even exact equality at the announced rounded coefficients.
    high = (log_upper(R(5, 2))-TARGET)/log_lower(R(2))
    assert high < R("1.32077394")
    assert 2*high/5 < R(".52830958")
    assert log_upper(R(3))/(8*log_lower(R(2))) + high/4 < R(".52831380")
    # For n >= 110 use the conditional variance bound.
    a, A = log_lower(R(3, 2))/2, log_upper(R(3, 2))/2
    b = log_upper(R(2))
    gap = C - TARGET - B
    gap_hi = log_upper(R(5, 2)) - TARGET - log_lower(R(3, 2))/2 - log_lower(R(2))
    assert 0 < gap <= gap_hi and 2*a**3 > (b*b-a*a)*gap_hi
    assert 110*gap**2 > (M_MAX-1)*A**2
    print("Lengths 1, 2 and 110 onward, rate and slope conversions passed")


def quota_range():
    assert log_upper(R(1, 2)) - LAMBDA/2 + QUOTA < 0
    least = 1
    for n in range(26, 110):
        raw = 5**n

        @cache
        def upper(volume):
            x = volume << n
            if 2*x < raw:
                return 0
            z = min(R(x, raw), 1/LAMBDA)
            reward = UNIT*(log_upper(z)-LAMBDA*z+QUOTA)
            return max(0, -((-reward)//1))

        choose = [[comb(k, i) for i in range(k+1)] for k in range(n+1)]
        best = 0
        for j in range(n+1):
            total = sum(w*v*upper((3**i) << (n-j-i+2*k))
                        for i, w in enumerate(choose[n-j])
                        for k, v in enumerate(choose[j]))
            best = max(total, best)
        low = (QUOTA-LAMBDA-M_MAX*best/(UNIT << n))/n
        assert low > TARGET, (n, low)
        least = min(least, low)
        upper.cache_clear()
        log_upper.cache_clear()
        log_lower.cache_clear()
    print("Lengths 26–109, quota minimum (billionths)", least*10**9//1)


def layers(common):
    # The same estimate on a single small side at length one is insufficient.
    assert marginal(1, 0, 0) == 0
    for key in SCORES:
        assert full(key) > TARGET
        print(key, "full price per flag (millionths)", full(key)*10**6 // 1)
    for key in EXTRA:
        n = len(key)
        assert refine(key) > TARGET*n*denominator(n), key
    handled = 0
    for n in range(3, 26):
        needed = int(TARGET * n * denominator(n)) + 1
        total = screened = joint_count = subset = priced = 0
        exceptions = []
        lowest = 1
        for i in range(n+1):
            for j in range(i, n+1):
                total += 1
                m = marginal(n, i, j)
                if m >= needed:
                    screened += 1
                    lowest = min(lowest, R(m, n * denominator(n)))
                    continue
                for key in families(n, i, j):
                    z = intersection(key, i, j, needed)
                    joint_count += 1
                    if z < needed and key in EXTRA:
                        z = refine(key)
                        subset += 1
                    if z >= needed:
                        lowest = min(lowest, R(z, n * denominator(n)))
                    elif key in SCORES:
                        lowest = min(lowest, full(key))
                        priced += 1
                    else:
                        exceptions.append(key)
        assert all(3 <= n <= 5 and k[0] in "04" and set(k[1:]) <= set("678")
                   for k in exceptions), exceptions
        for key in exceptions:
            size = 4 if key[0] == "0" else 3
            lowest = min(lowest, common[n, size]/n)
        assert lowest > TARGET
        handled += len(exceptions)
        print(n, total, screened, joint_count, subset, priced, len(exceptions),
              lowest*10**9 // 1, flush=True)
    assert handled == 35


if __name__ == "__main__":
    small_and_tail()
    common = {(n, size): named(n, size) for n in (3, 4, 5) for size in (3, 4)}
    layers(common)
    quota_range()
    print("All lengths passed. Deficit exceeds 0.0008 nats per saved flag.")
