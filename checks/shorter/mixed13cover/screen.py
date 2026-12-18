"""Count the triples and test their extensions with shared low-volume and rank prices."""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import comb, prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Assertions required")
ROOT = Path(__file__).resolve().parent
prices = run_path(str(ROOT / "charges.py"))
prior = run_path(str(ROOT.parent / "shortmixed/screen.py"))
states = prior["states"]
B, M = prices["B"], prices["M"]
TARGET = 10000
N = 13
BANK = 1 << N
TAGS = (64, 8, 16)
COSTS = {
    (1, 7, 7, 5): 109059,
    (1, 7, 7, 8): 101971,
    (1, 7, 7, 10): 95209,
    (1, 7, 8, 5): 30464,
    (2, 5, 8, 10): 1182990,
    (2, 5, 8, 5): 1223384,
    (2, 6, 7, 10): 1187006,
    (2, 6, 7, 5): 1209630,
    (2, 6, 8, 10): 1231614,
    (2, 6, 8, 5): 1190419,
    (2, 6, 9, 5): 1192749,
    (2, 6, 9, 10): 1229865,
}
FIRST = {0: M[1], 5: 109060, 8: 101972, 10: 95210, 13: 85574, 16: 40160}


def triples():
    for count in (1, 2):
        for i, j, k in combinations_with_replacement(range(14 - count), 3):
            z = (i, j - i, k - j, N - count - k)
            for sp in product(range(4), repeat=count):
                swapped = tuple((v >> 1) + 2 * (v % 2) for v in sp[::-1])
                if (z[1], sp) <= (z[2], swapped):
                    yield z, sp


def axes(z, sp):
    return z + (1,) * len(sp)


def signatures(z, sp):
    """First label is all ordinary, then two labels with one singleton each."""
    for v in states(axes(z, sp)):
        a, b, c, d = v[:4]
        t = a + c + z[1] - b + z[3] - d
        u = a + b + z[2] - c + z[3] - d
        if len(sp) == 2:
            t += v[-1] ^ (sp[-1] & 1)
            u += v[4] ^ (sp[0] >> 1)
        yield v, sum(v), (t, v[4] ^ (sp[0] & 1)), (u, v[-1] ^ (sp[-1] >> 1))


def triple_data(z, sp, first):
    L, H = prior["low"](N, 0, 45), prior["low"](N, 1, 45)
    dims = axes(z, sp)
    cells = [0] * 8
    rows = []
    for v, k, (t, j), (u, h) in signatures(z, sp):
        rows.append(min(L[k], H[2 * t + j], H[2 * u + h]))
        if first:
            value = (k == 8) + 2 * (t == 7 and j) + 4 * (u == 7 and h)
            cells[value] += prod(comb(n, x) for n, x in zip(dims, v, strict=True))
    if not first:
        return rows, 0
    assert sum(cells) == BANK
    gain = 0
    for a, b in product(FIRST, repeat=2):
        union = sum(
            c * max(12 * bool(i & 1), a * bool(i & 2), b * bool(i & 4))
            for i, c in enumerate(cells)
        )
        gross = 12 * comb(13, 8) + (a + b) * comb(12, 7)
        delta = (gross - union) * 10**6 // BANK + FIRST[a] + FIRST[b] - 2 * M[1]
        gain = max(gain, delta)
    return rows, gain


def geometry(z, sp, e, index):
    dims = axes(z, sp)
    hue = (0, 1, 2, 3, sp[0] + (72 if len(sp) == 1 else 64))
    if len(sp) == 2:
        hue += (sp[1] + 8,)
    result = []
    for h, size in enumerate(prior["split"](dims, e)):
        code = hue[h % len(hue)] + 16 * (h >= len(hue))
        index, flips = divmod(index, size + 1)
        if size > flips:
            result.append((code, size - flips))
        if flips:
            result.append((code + 4, flips))
    assert index == 0
    return tuple(sorted(result))


def permutation_table(p):
    return [
        sum(
            ((a >> i) & 1) * (1 << j) + int(bool(a & TAGS[i])) * TAGS[j]
            for j, i in enumerate(p)
        )
        for a in range(128)
    ]


ORBIT = {
    1: [permutation_table(p) for p in permutations(range(3))],
    2: [permutation_table(p) for p in [(0, 1, 2), (1, 0, 2)]],
}


def canonical(z, m):
    return min(tuple(sorted((p[a], n) for a, n in z)) for p in ORBIT[m])


def masks(z):
    """Relative reversal mask and singleton mask on one arbitrary expansion."""
    flips = [0, 0, 0]
    special = [0, 0, 0]
    cursor = 0
    for a, n in z:
        run = ((1 << n) - 1) << cursor
        for i in range(3):
            if a & (1 << i):
                flips[i] |= run
            if a & TAGS[i]:
                special[i] |= run
        cursor += n
    assert cursor == N
    return tuple(zip(flips, special))


def bitmap(words):
    return sum(1 << i for i in words)


HALF = tuple(bitmap(x for x in range(BANK) if not x & 1 << i) for i in range(N))
RANK8 = bitmap(x for x in range(BANK) if x.bit_count() == 8)


@lru_cache(maxsize=1024)
def base_mask(special, a, b):
    return bitmap(
        i
        for i in range(BANK)
        if i & special == special and a <= (i & ~special).bit_count() <= b
    )


def shifted(value, flips):
    while flips:
        step = flips & -flips
        keep = HALF[step.bit_length() - 1]
        value = ((value & keep) << step) | ((value >> step) & keep)
        flips -= step
    return value


class Rank:
    def __init__(self, marked):
        self.marked = marked

    @lru_cache(maxsize=4096)
    def options(self, flips, special):
        m = special.bit_count()
        d, b = (flips & ~special).bit_count(), (flips & special).bit_count()
        zero = max(M[m], self.marked[m, d, b])
        out = [(0, 0, zero)]
        for (mm, lo, hi, w), net in COSTS.items():
            if mm == m:
                active = shifted(base_mask(special, lo, hi), flips)
                out.append(
                    (w, active, net + w * 10**6 * (RANK8 & active).bit_count() // BANK)
                )
        return out

    def sufficient(self, z, initial):
        """Cover the union by paying the largest price once on each word."""
        u, v, p = (self.options(*key) for key in masks(z))
        for a, A, x in u:
            for b, C, y in v:
                subtotal = (
                    initial
                    + x
                    + y
                    + min(a, b) * 10**6 * (A & C & ~RANK8).bit_count() // BANK
                )
                if a >= b:
                    high, low, top, bot = A, C, a, b
                else:
                    high, low, top, bot = C, A, b, a
                for w, D, s in p:
                    overlap = (
                        min(w, top) * (high & D & ~RANK8).bit_count()
                        + min(w, bot) * (low & D & ~(high | RANK8)).bit_count()
                    )
                    if subtotal + s + overlap * 10**6 // BANK >= TARGET:
                        return True
        return False


def remaining(m, marked, segment=None):
    assert m in (1, 2)
    rank = Rank(marked)
    seen, unresolved = set(), set()
    stats = Counter()
    keys = list(triples())
    assert len(keys) == 3955
    with prior["Mark"]() as mark:
        for i, (z, sp) in enumerate(keys):
            if segment is not None and i % 8 != segment:
                continue
            levels, gain = triple_data(z, sp, m == 2)
            for e, values in mark.score(axes(z, sp), m, levels, prior["low"](N, m, 45)):
                for idx, rebate in enumerate(values):
                    start = B + 10 * rebate // BANK
                    if start + 2 * M[1] + M[m] >= TARGET:
                        continue
                    stats["low"] += 1
                    if start + 2 * M[1] + M[m] + gain >= TARGET:
                        continue
                    stats["first"] += 1
                    layout = geometry(z, sp, e, idx)
                    if m == 1:
                        key = canonical(layout, m)
                        packed = bytes(x for part in key for x in part)
                        if packed in seen:
                            continue
                        seen.add(packed)
                    stats["rank"] += 1
                    if not rank.sufficient(layout, start):
                        unresolved.add(canonical(layout, m) if m == 1 else layout)
        stats["placements"] = mark.count
    stats["direct"] = len(unresolved)
    rank.options.cache_clear()
    return unresolved, stats
