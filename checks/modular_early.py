"""Exact dyadic bounds for the fixed three-block report, using labelled sites."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from math import comb, prod


RESPONSE = (
    ((1000,), (208, 792), (71, 417, 512), (45, 302, 589, 64)),
    ((1000,), (1000, 0), (554, 0, 446), (120, 0, 423, 457)),
    ((1000,), (1000, 0), (1000, 0, 0), (308, 0, 0, 692)),
)
EARLY = (
    (10000000000000000000000,),
    (5456249942657721164898, 4543750057342278835102),
    (2937160440789235388745, 5252771844759643652017, 1810067714451120959238),
    (970920723716858865723, 2684634208832859548607, 1966614017855149577990,
     4377831049595132007680),
)
CUTS = {'H': (0, 1), 'N': (2, 3), 'J': (0, 2), 'I': (0,), 'L': (2,)}
EDGES = {
    c: [(u, v) for u in side for v in range(5)
        if v not in side and (u >= 2 or v >= 2)]
    for c, side in CUTS.items()
}
BITS = 96
UNIT = 1 << BITS


@cache
def log(n):
    """Floor of 2**BITS times log2(n), checked entirely with integers."""
    k = n.bit_length() - 1
    p = 256
    assert 0 <= k <= p
    lo = hi = n << (p - k)
    for _ in range(BITS):
        lo, hi = lo * lo, hi * hi
        threshold = 2 << (2 * p)
        b = int(lo >= threshold)
        assert b or hi < threshold
        k = 2 * k + b
        lo >>= p + b
        hi = (hi + (1 << (p + b)) - 1) >> (p + b)
    return k


def show(label, low, high, places=24):
    def format_integer(n):
        q, r = divmod(n, 10**places)
        return f'{q}.{r:0{places}d}'
    assert low <= high
    lower = (low * 10**places) // 1
    h = -((-high * 10**places) // 1)
    print(label, f'[{format_integer(lower)}, {format_integer(h)}]')


def count(a):
    return sum(u < 2 or v < 2 for u, v in a)


def likelihoods(a):
    for x in product(*a):
        e = tuple(u + v - b for (u, v), b in zip(a, x))
        signal = sum(b < 2 for b in x) % 3
        for s in range(3):
            yield (e, s), 17 if signal == s else 4


def menu(t, j, q):
    ways = comb(t, j) * 2**(3 - j)
    assert 24 % ways == 0
    return 2**t * q[t][j] * (24 // ways)


def primal(qs):
    scale = qs[0][0][0]
    for q in qs:
        for t, row in enumerate(q):
            assert len(row) == t + 1 and min(row) >= 0 and sum(row) == scale
    den = 30**3 * 25 * scale * 24
    score = mass = 0
    for j in range(4):
        copies = comb(3, j) * 3**(3 - j)
        bins = Counter()
        for a in product(*([EDGES['H']] * j + [EDGES['N']] * (3 - j))):
            for key, b in likelihoods(a):
                w = b * menu(count(a), j, qs[key[1]])
                if w:
                    bins[key] += w
                    score -= copies * w * log(w)
        for w in bins.values():
            score += copies * w * log(w)
            mass += copies * w
    assert mass == den
    return Fraction(score - den, UNIT * den), Fraction(score + den, UNIT * den)


def dual():
    best = [0] * 4
    worst_menu = [None] * 4
    outside = [0] * 4
    families = constraints = 0
    for cuts in combinations_with_replacement(CUTS, 3):
        families += 1
        inside = set(cuts) <= {'H', 'N'}
        rows = Counter()
        items = []
        for a in product(*(EDGES[c] for c in cuts)):
            t = count(a)
            if inside:
                w = menu(t, cuts.count('H'), EARLY)
            else:
                w = prod(3 if c == 'J' and min(edge) >= 2 else 2
                         for c, edge in zip(cuts, a))
            assert w > 0
            events = list(likelihoods(a))
            assert len(events) == 24 and sum(b for key, b in events) == 200
            items.append((t, w, events))
            for key, b in events:
                rows[key] += b * w
        for t, w, events in items:
            constraints += 1
            price = sum(b * (log(rows[key]) - log(b * w)) for key, b in events)
            best[t] = max(best[t], price)
            if inside:
                if worst_menu[t] is None or price < worst_menu[t]:
                    worst_menu[t] = price
            else:
                outside[t] = max(outside[t], price)
    assert families == 35
    assert constraints == 3984
    print('cut families', families, 'labelled inequalities', constraints)
    for t, price in enumerate(best):
        assert price - worst_menu[t] + 400 < Fraction(200 * UNIT, 10**20)
        assert worst_menu[t] - outside[t] - 400 > Fraction(200 * UNIT * 16, 1000)
        show(f'menu charge t={t}', Fraction(worst_menu[t] - 200, 200 * UNIT),
             Fraction(price + 200, 200 * UNIT))
    return sum(Fraction(comb(3, t) * 4**t * (p + 200), 125 * 200 * UNIT)
               for t, p in enumerate(best))


def main():
    if not __debug__:
        raise ValueError('Run without -O')
    early, hi = primal((EARLY,) * 3)
    upper = dual()
    assert early < hi and early <= upper < early + Fraction(1, 10**20)
    show('early optimum', early, upper)
    for perm in permutations(range(3)):
        lower, h = primal(tuple(RESPONSE[s] for s in perm))
        show(f'response {perm}', lower, h)
        if perm == (0, 1, 2):
            actual = lower, h
        if perm in ((1, 2, 0), (2, 0, 1)):
            assert h < early
    lower, h = actual
    assert lower - upper > Fraction(2218, 100000)
    show('advantage over compulsory early', lower - upper, h - early)
    omit = Fraction(3 * log(6), 2 * UNIT), Fraction(3 * (log(6) + 1), 2 * UNIT)
    assert omit[0] > h
    show('omission optimum', *omit)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
