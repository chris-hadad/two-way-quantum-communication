"""Integer certificate for all diagonal product lists after crossing."""

from itertools import combinations, combinations_with_replacement, product
from math import isqrt
from functools import lru_cache
from fractions import Fraction as F

SCALE = 10**6
STEP = 10**6
TYPES = tuple(combinations_with_replacement(range(5), 3))
PRICES = dict(
    zip(
        TYPES,
        [
            2397665,
            374924,
            2160897,
            2308642,
            152692,
            553281,
            146142,
            463946,
            331752,
            1944020,
            2024737,
            63728,
            2257623,
            235870,
            198168,
            429237,
            319407,
            552834,
            237876,
            72488,
            237876,
            170878,
            514966,
            282837,
            130464,
            1964529,
            1879417,
            32026,
            1995233,
            97516,
            78524,
            2274067,
            239371,
            135450,
            65642,
        ],
        strict=True,
    )
)


def price(s, x):
    def code(i, j):
        if i == 2:
            return 3 + int(j == 2)
        return 2 if j == 2 else int(i == j)

    return PRICES[tuple(sorted(map(code, s, x)))] + (
        100 if all(i != j for i, j in zip(s, x)) else 0
    )


def physical():
    """Directly check all rows. Prices have denominator 8*SCALE here."""
    cell = (0, 0, 1, 1, 2)
    words = list(combinations(range(5), 2))
    crossed = [s for s in words if cell[s[0]] != cell[s[1]]]
    assert len(crossed) == 8
    hits = 0
    total = 0
    max_bill = 0
    for word in product(crossed, repeat=3):
        omitted = tuple(3 - cell[i] - cell[j] for i, j in word)
        bill = 0
        for y in product(range(5), repeat=3):
            total += 1
            groups = tuple(cell[i] for i in y)
            if all(i in row for i, row in zip(y, word)):
                hits += 1
                e = tuple(sum(row) - i for i, row in zip(y, word))
                assert all(
                    {cell[u], v, m} == {0, 1, 2} for u, v, m in zip(e, groups, omitted)
                )
                bill += 8 * price(omitted, groups)
            elif any(i == j for i, j in zip(omitted, groups)):
                bill += price(omitted, groups) * 2 ** groups.count(2)
        assert bill == 8 * sum(price(omitted, g) for g in product(range(3), repeat=3))
        max_bill = max(max_bill, bill)
    assert (hits, total, max_bill) == (4096, 64000, 8 * 21944136)
    assert len(list(product(words, repeat=3))) * 2**3 == 8000
    log2 = 2 * sum(F(1, j * 3**j) for j in range(1, 40, 2))
    assert 693147180559945 <= log2 * 10**15
    assert (log2 + F(3, 41 * 3**41)) * 10**15 < 693147180559946
    assert F(max_bill, 64 * SCALE) < F(3957338, 10**6) * log2
    print("Crossing hits, full pairs, maximum scaled bill:", hits, total, max_bill)


@lru_cache(None)
def lowlog(x, y):
    # 2 atanh series on [0,1/3], using fixed point with round-down.
    assert x >= y > 0
    shift = max(0, x.bit_length() - y.bit_length() - 1)
    y <<= shift
    while x >= 2 * y:
        shift += 1
        y <<= 1
    assert shift <= 64 and y <= x < 2 * y
    acc = 10**15
    r = acc * (x - y) // (x + y)
    t = r
    u = 0
    for j in range(1, 32, 2):
        u += t // j
        t = t * r * r // (acc * acc)
    return (shift * 693147180559945 + 2 * u) * SCALE // acc


def support_check(e):
    cells = list(product(*[tuple(j for j in range(3) if j != i) for i in e]))
    words = [tuple(3 - i - j for i, j in zip(e, x)) for x in cells]
    g = [
        [isqrt(price(s, y) * price(t, x)) for t, y in zip(words, cells)]
        for s, x in zip(words, cells)
    ]
    w = [2 ** (3 - x.count(2)) for x in cells]

    def val(i, k):
        return lowlog(w[i] * STEP**2, k * k) - g[i][i]

    def minx(i):
        lower_bound, upper_bound = 1, STEP
        assert val(i, lower_bound) > SCALE and val(i, upper_bound) + 2 < 0
        while lower_bound + 1 < upper_bound:
            m = (lower_bound + upper_bound) // 2
            if val(i, m) > SCALE:
                lower_bound = m
            else:
                upper_bound = m
        assert val(i, lower_bound) + 2 < 2 * SCALE
        return lower_bound

    mins = [minx(i) for i in range(8)]
    checked = 0

    def verify(bounds):
        nonlocal checked
        checked += 1
        for k in range(16):
            norm = sum(upper_bound**2 for lower_bound, upper_bound in bounds.values())
            if norm <= STEP**2:
                return
            for i, (lower_bound, upper_bound) in bounds.items():
                lo = sum(g[i][j] * a for j, (a, b) in bounds.items() if i != j)
                hi = sum(g[i][j] * b for j, (a, b) in bounds.items() if i != j)
                if (val(i, lower_bound) + 2) * lower_bound < lo or val(
                    i, upper_bound
                ) * upper_bound > hi:
                    return
                a, b = lower_bound, upper_bound
                while a + 1 < b:
                    m = (a + b) // 2
                    if (val(i, m) + 2) * m < lo:
                        b = m
                    else:
                        a = m
                upper_bound = b
                a, b = lower_bound, upper_bound
                while a + 1 < b:
                    m = (a + b) // 2
                    if val(i, m) * m > hi:
                        a = m
                    else:
                        b = m
                lower_bound = a
                bounds[i] = (lower_bound, upper_bound)
        raise AssertionError((e, bounds))

    for mask in range(1, 256):
        verify({i: (mins[i], STEP) for i in range(8) if mask >> i & 1})
    assert checked == 255
    print(e, checked, "supports passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit(
            "Verification requires assertions. Use Python without -O or PYTHONOPTIMIZE."
        )
    physical()
    for k in range(4):
        support_check((2,) * k + (0,) * (3 - k))
