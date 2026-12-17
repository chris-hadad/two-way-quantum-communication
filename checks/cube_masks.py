"""Exact four-mask bound on the common orientation cube. Run python3 -BS cube_masks.py."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import comb
from itertools import combinations_with_replacement

if not __debug__:
    raise RuntimeError("Enable assertions")

U = 10**10
L = 10**18
SHAPES = ((3, 2), (2, 2), (4, 1), (3, 1), (2, 1), (1, 1))
# lambda hundredths and fee thousandths. Special seven and nine values below.
PARAM = {
    8: (99, 29),
    10: (103, 29),
    11: (99, 79),
    12: (98, 36),
    13: (102, 74),
    14: (101, 37),
    15: (105, 68),
    16: (91, 73),
    17: (98, 32),
    18: (95, 75),
    19: (102, 32),
    20: (100, 73),
    21: (95, 39),
    22: (100, 87),
    23: (88, 61),
    24: (103, 91),
    25: (91, 92),
    26: (104, 102),
    27: (94, 90),
    28: (108, 101),
    29: (97, 87),
    30: (97, 164),
    31: (97, 91),
    32: (95, 155),
    33: (97, 107),
    34: (91, 102),
}
# VALUES stores lambda in thousandths and f in ten-thousandths.
VALUES = {n: (a * 10, b * 10) for n, (a, b) in PARAM.items()}
VALUES.update({7: (1054, 370), 9: (1000, 658)})


def logs(v):
    t = F(v - 1, v + 1)
    z = 2 * sum(t**j / j for j in range(1, 121, 2))
    a = int(z * L)
    assert (z + 2 * t**121 / (121 * (1 - t * t))) * L < a + 1
    return a


LOG2, LOG3, LOG5 = map(logs, (2, 3, 5))


@cache
def reward(n, a, b):
    # At V=2**a*3**b/(5/2)**n, upper [f+ln V-lambda(V-1)]_+ in U.
    la, f = VALUES[n]
    v = (2 ** (a + n)) * 3**b
    d = 5**n
    log = (a + n) * (LOG2 + 1) + b * (LOG3 + 1) - n * LOG5
    ans = f * (U // 10000) + (log * U + L - 1) // L - (la * (U // 1000) * (v - d)) // d
    return max(0, ans)


def special(n):
    k = (n + 1) // 2
    unit = reward(n, n - k, k)
    fee = VALUES[n][1] * (U // 10000)
    assert n in (7, 9) and k >= 1 and unit > 0
    for i in range(n + 1):
        assert reward(n, n - i, i) == (unit if i == k else 0)
    if n == 7:
        for i in range(n):
            assert reward(n, 1 + 2 * i, 0) <= (unit if i == k else 0)
    # AA and AB intersection conditions. Count orientations matching k bits.
    aa = []
    ab = []
    for d in range(n + 1):
        aa.append(
            sum(
                comb(d, i) * comb(n - d, j)
                for i in range(d + 1)
                for j in range(n - d + 1)
                if i + j == k == d - i + j
            )
        )
        if d < n:
            ab.append(
                sum(
                    comb(d, i) * comb(n - 1 - d, j)
                    for i in range(d + 1)
                    for j in range(n - d)
                    if i + j == k and d - i + j in (k, k - 1)
                )
            )
    assert aa[0] == comb(n, k) and not any(aa[1::2]) and min(aa[::2]) > 0
    assert ab[-1] == 0 and min(ab[:-1]) > 0
    qa, qb = min(aa[::2]), min(ab[:-1])
    a0, b0 = comb(n, k), 2 * comb(n - 1, k)
    assert min(qa, b0 // 2) >= qb

    @cache
    def payoff(rank):
        a = b = 0
        while rank % 2 == 0:
            rank //= 2
            a += 1
        while rank % 3 == 0:
            rank //= 3
            b += 1
        assert rank == 1
        return reward(n, a, b)

    masks = []
    if n == 7:
        for c in range(1 << n):
            mask = sum(1 << x for x in range(1 << n) if (c ^ x).bit_count() == k)
            masks.append((c.bit_count() % 2, mask))
    caps = [0] * 3
    total = 0
    for code in combinations_with_replacement(range(6), n):
        if code.count(0) == n or (code.count(0) == n - 1 and code.count(1) == 1):
            continue
        if n == 7 and code.count(1) == 1 and code.count(2) == 6:
            continue
        total += 1
        if n == 9:
            hist = Counter({1: 1})
            for j in code:
                a, b = SHAPES[j]
                nxt = Counter()
                for r, x in hist.items():
                    nxt[r * a] += x
                    nxt[r * b] += x
                hist = nxt
            raw = sum(x * payoff(r) for r, x in hist.items())
            caps = [max(v, raw) for v in caps]
            continue
        ranks = [1]
        for j in code:
            ranks = [x * y for y in SHAPES[j] for x in ranks]
        levels = Counter()
        for x, r in enumerate(ranks):
            w = payoff(r)
            if w:
                levels[w] += 1 << x
        raw = sum(w * bits.bit_count() for w, bits in levels.items())
        mins = [raw, raw]
        for parity, mask in masks:
            diff = sum(
                min(unit, w) * (bits & mask).bit_count() for w, bits in levels.items()
            )
            mins[parity] = min(mins[parity], diff)
        for i, v in enumerate((raw, raw - min(mins), raw - sum(mins))):
            caps[i] = max(caps[i], v)
    assert total == comb(n + 5, 5) - 2 - (n == 7)
    best = 0
    for a in range(5):
        for b in range(5 - a):
            o = 4 - a - b
            raw = (a * a0 + b * b0) * unit
            if a == 0:
                value = raw + o * caps[0]
            elif a == 1:
                value = raw + o * caps[1] - (qb * unit if b >= 2 else 0)
            elif a == 2:
                value = max(
                    raw + o * caps[0] - (qb if b else qa) * unit,
                    (a * a0 + min(b, 1) * b0) * unit + o * caps[2],
                )
            else:
                value = raw + o * caps[0] - (a - 2) * qa * unit
            best = max(best, value)
    gap = fee * 2**n - best
    assert gap > 810 * 10**4 * n * 2**n
    print(
        "Special",
        n,
        "signatures",
        total,
        "R",
        unit,
        "caps",
        caps,
        "intersections",
        qa,
        qb,
        "per flag billionths",
        gap // (10 * n * 2**n),
    )


def union(n, count, ks):
    if not count:
        return 0
    size = sum(comb(n, i) for i in ks)
    if count == 1:
        return size
    overlaps = []
    for d in range(n + 1):
        overlaps.append(
            sum(
                comb(d, i) * comb(n - d, j)
                for i in range(d + 1)
                for j in range(n - d + 1)
                if i + j in ks and d - i + j in ks
            )
        )
    edges = max(min(overlaps[::2]), min(overlaps[: 1 + 2 * n // 3]))
    return min(2**n, count * size - (count - 2) * edges - min(overlaps))


@cache
def scales(h):
    return tuple((2**a * 3**b, a, b) for a in range(h + 1) for b in range(h - a + 1))


def regular(n):
    fee = VALUES[n][1] * (U // 10000)
    d = 2**n
    full = [reward(n, n - i, i) for i in range(n + 1)]
    charges = [0] * 5
    low = 0
    for level in sorted(set(full) - {0}):
        ks = {i for i, v in enumerate(full) if v >= level}
        for count in range(5):
            charges[count] += (level - low) * union(n, count, ks)
        low = level
    budget = d * (fee - 880 * 10**4 * n)
    assert charges[4] < budget
    # A single maximum on a non-full signature in units U times 2^n.
    cap = min((budget - charges[m] - 1) // (4 - m) for m in range(4))
    assert cap > 0

    @cache
    def scaled(k, single, a, b):
        if k:
            return scaled(k - 1, single, a + 1, b) + scaled(k - 1, single, a, b + 1)
        if single:
            return scaled(0, single - 1, a, b) + scaled(0, single - 1, a + 2, b)
        return reward(n, a, b)

    tested = 0
    for k in range(n):
        for single in range(n + 1 - k):
            h = n - k - single
            slope = 0
            den = 1
            cells = []
            for q, a, b in scales(h):
                z = (scaled(k, single, a, b) << h) - cap
                x = q - 2**h
                if x > 0:
                    if z * den > slope * x:
                        slope, den = z, x
                else:
                    cells.append((z, x))
            assert all(z * den <= x * slope for z, x in cells), (n, k, single, h)
            tested += len(scales(h))
    print(
        "Regular",
        n,
        "non-full cap",
        cap,
        "total weights",
        tested,
        "balanced counts",
        charges,
    )
    scaled.cache_clear()


if __name__ == "__main__":
    assert sorted(VALUES) == list(range(7, 35))
    for n in sorted(VALUES):
        if n in (7, 9):
            special(n)
        else:
            regular(n)
