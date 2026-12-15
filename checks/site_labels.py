"""Exact logarithmic prices for three types of site partition.

All integers in WEIGHTS are relative weights. We normalize them on the
actual alphabets. Rewards and gaps are in millionths of a nat. Run with
assertions. No optimizer is required.
"""

from functools import cache
from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")

# Per partition: (gap, mixed reward, like-color rewards, label weights,
#                 side weights). Use increasing class sizes. A cut is
# always specified by its smaller side. A missing side entry is (1,1).
WEIGHTS = {
    (1, 4): (
        6890,
        77735,
        {("01", 1): 1000000, ("02", 1): 152707, ("11", 1): 50130},
        {"01": (1173569, 956608), "11": (909686, 1022578)},
        {
            ("01", "10", 1): (2233496, 588835),
            ("01", "11", 1): (2676653, 441116),
            ("02", "10", 1): (973869, 1026131),
            ("02", "11", 1): (1147143, 852857),
            ("11", "01", 1): (1078393, 973869),
            ("11", "11", 1): (1190381, 936540),
        },
    ),
    (2, 3): (
        4430,
        23488,
        {("01", 1): 891738, ("02", 1): 198591, ("10", 0): 423607, ("11", 0): 245395, ("11", 1): 191724},
        {"00": (1095918, 936055), "01": (1028313, 981124), "11": (863136, 1091243)},
        {
            ("01", "11", 1): (2245331, 377335),
            ("02", "11", 1): (1122665, 754669),
            ("10", "00", 0): (1399965, 600035),
            ("11", "00", 0): (1265197, 734803),
            ("11", "00", 1): (1189669, 905166),
            ("11", "01", 0): (1135325, 864675),
            ("11", "01", 1): (988959, 1005520),
            ("11", "10", 0): (908013, 1091987),
            ("11", "10", 1): (1126813, 936594),
            ("11", "11", 0): (1082590, 917410),
            ("11", "11", 1): (1367726, 816137),
        },
    ),
    (1, 1, 3): (
        1626,
        23382,
        {("001", 2): 789427, ("002", 2): 96279, ("011", 2): 53423},
        {
            "01": (1010075, 1010075, 993283),
            "02": (1077670, 975523, 982269),
            "12": (975523, 1077670, 982269),
            "22": (942295, 942295, 1038470),
        },
        {
            ("001", "20", 2): (996143, 1001929),
            ("001", "22", 2): (2124010, 437995),
            ("002", "20", 2): (996143, 1007715),
            ("002", "22", 2): (1062005, 875990),
            ("011", "10", 2): (990217, 1004892),
            ("011", "12", 2): (1005196, 997402),
            ("011", "20", 2): (1009593, 995203),
            ("011", "22", 2): (1142957, 928521),
        },
    ),
}

UNIT = 10**6
GRID = 10**16
SITES = range(5)
CUTS = [frozenset(c) for k in (1, 2) for c in combinations(SITES, k)]


@cache
def log_lower(value):
    """Bound ln(value) from below in units of 1/GRID."""
    # ln(value) = 2 atanh(t). Bound the tail in absolute value.
    t = (value - 1) / (value + 1)
    assert abs(t) < 1
    s = sum(2 * t**k / k for k in range(1, 50, 2))
    err = 2 * abs(t) ** 51 / (51 * (1 - t * t))
    assert err < F(1, GRID)
    return (s - err) * GRID // 1


def digits(seq):
    return "".join(map(str, seq))


def factors(n, colors, cut, pair, w):
    """Return (label weight, side weight), each of reference mean one."""
    _, _, _, label, side = WEIGHTS[n]
    z = colors[w]
    a, b = (colors[i] for i in sorted(pair, key=lambda j: j not in cut))
    assert len(set(pair) & cut) == 1
    alphas = label[digits(sorted((a, b)))]
    f = F(5 * alphas[z], sum(d * t for d, t in zip(n, alphas)))
    counts = tuple(sum(colors[i] == label for i in cut) for label in range(len(n)))
    # Interchange identical singletons only for the side table.
    if n == (1, 1, 3):

        def flip(i):
            return 1 - i if i < 2 else i

        counts, a, b, z = min(
            (counts, a, b, z), ((counts[1], counts[0], counts[2]), flip(a), flip(b), flip(z))
        )
    weights = side.get((digits(counts), digits((a, b)), z), (1, 1))
    mean_sum = counts[z] * weights[0] + (n[z] - counts[z]) * weights[1]
    return f, F(n[z] * weights[int(w not in cut)], mean_sum)


def reward(n, colors, cut, x, e):
    """Zero-mean orientation term, in millionths."""
    _, mu, fixed, _, _ = WEIGHTS[n]
    i, j = colors[x], colors[e]
    if i != j:
        return mu * ((n[i] < n[j]) - (n[i] > n[j]))
    r = digits(sum(colors[z] == label for z in cut) for label in range(len(n)))
    if n == (1, 1, 3):
        r = min(r, r[1] + r[0] + r[2])
    return fixed[r, i] * (1 if x in cut else -1)


def cover(mat, depth=0):
    """Check a symmetric integer form on the nonnegative orthant."""
    assert depth < 40
    m = len(mat)
    assert all(mat[i][i] >= 0 for i in range(m))
    pairs = [(mat[i][j], i, j) for i, j in combinations(range(m), 2) if mat[i][j] < 0]
    if not pairs:
        return 1
    _, a, b = min(pairs)
    # Every nonnegative combination uses at least as much of ray a as
    # of ray b, or vice versa. Replace the less used ray by their sum.
    count = 0
    for j in (a, b):
        new = [row[:] for row in mat]
        for i in range(m):
            new[j][i] = new[i][j] = mat[a][i] + mat[b][i]
        new[j][j] = mat[a][a] + mat[b][b] + 2 * mat[a][b]
        count += cover(new, depth + 1)
    return count


def verify(n):
    counts = [0, 0, 0, 0]
    patterns = sorted(set(permutations(tuple(i for i, k in enumerate(n) for _ in range(k)))))
    for colors in patterns:
        for cut in CUTS:
            for pair in combinations(SITES, 2):
                if len(set(pair) & cut) != 1:
                    continue
                counts[0] += 1
                assert sum(reward(n, colors, cut, *p) for p in (pair, pair[::-1])) == 0
                ws = [factors(n, colors, cut, pair, w) for w in SITES]
                assert sum(v for v, _ in ws) == 5
                for z, d in enumerate(n):
                    assert sum(t for w, (_, t) in enumerate(ws) if colors[w] == z) == d
                assert all(v > 0 and t > 0 for v, t in ws)
            for e in SITES:

                def entry(x, w):
                    both = prod(factors(n, colors, cut, (x, e), w))
                    h = reward(n, colors, cut, x, e)
                    return log_lower(both) - (GRID // UNIT) * (h + WEIGHTS[n][0])

                xs = [x for x in SITES if (x in cut) != (e in cut)]
                mat = [[entry(i, j) + entry(j, i) for j in xs] for i in xs]
                counts[1] += 1
                counts[2] += cover(mat)
                if any(x < 0 for row in mat for x in row):
                    counts[3] += 1
    print(
        n,
        "gap in millionths",
        WEIGHTS[n][0],
        "columns, rows, pieces, rows with negative entries",
        counts,
    )
    assert counts[:2] == [80 * len(patterns), 75 * len(patterns)]
    assert counts[2] == {(1, 4): 8115, (2, 3): 19890, (1, 1, 3): 24660}[n]
    assert counts[-1] > 0


if __name__ == "__main__":
    for sizes in WEIGHTS:
        verify(sizes)
