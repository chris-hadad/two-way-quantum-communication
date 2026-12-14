"""Integer bounds for unrestricted cut kernels after the fixed noisy report."""

from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb, prod

from modular_early import CUTS, EDGES, RESPONSE, UNIT, count, likelihoods, log, menu, primal, show


WITNESS = (
    ((10000000000000000000000,),
     (2079290086482152259619, 7920709913517847740381),
     (709903468067150045783, 4172262495325832511377, 5117834036607017442840),
     (451033450502463120999, 3024394998134207542221, 5882207325978748710425,
      642364225384580626355)),
    ((10000000000000000000000,),
     (10000000000000000000000, 0),
     (5535715183522180194935, 0, 4464284816477819805065),
     (1197793572050745867322, 0, 4227382270114281897008, 4574824157834972235670)),
    ((10000000000000000000000,),
     (10000000000000000000000, 0),
     (10000000000000000000000, 0, 0),
     (3083722392118913703169, 0, 0, 6916277607881086296831)),
)

# Inactive cuts. Columns 0..3 give the factor for each t. Column 4
# overrides column 3 only on HNN, up to permutations of the blocks.
BASE = ((10000, 5555, 3727, 3952, 3952),
        (10000, 19203, 26361, 10450, 14336),
        (10000, 7618, 12403, 11091, 8956))
FACTORS = ((7201, 6578, 10000), (7717, 8246, 15863), (6369, 7254, 12312))


def inactive(s, cuts, a):
    t = count(a)
    idx = 4 if t == 3 and sorted(cuts) == list('HNN') else t
    f, g, h = FACTORS[s]

    def factor(c, edge):
        if c == 'J' and edge[0] < 2:
            return f
        if c == 'J' and edge[1] < 2:
            return g
        if c == 'L' and edge[1] < 2:
            return h
        return 10000

    return BASE[s][idx] * prod(factor(c, e) for c, e in zip(cuts, a))


def report_total(t, s):
    hits = sum(comb(t, k) * 2**(3 - t) for k in range(t + 1) if k % 3 == s)
    return 8 * 4 + 13 * hits


def upper():
    bound = Fraction(0)
    for s, table in enumerate(WITNESS):
        best = [0] * 4
        active_min = [None] * 4
        inactive_max = [0] * 4
        families = inequalities = active_count = 0
        for cuts in combinations_with_replacement(CUTS, 3):
            families += 1
            j = cuts.count('H')
            active = set(cuts) <= {'H', 'N'} and table[3][j] > 0
            active_count += int(active)
            bins = Counter()
            data = []
            for a in product(*(EDGES[c] for c in cuts)):
                t = count(a)
                w = menu(t, j, table) if active else inactive(s, cuts, a)
                assert w > 0
                events = [(e, b) for (e, report), b in likelihoods(a) if report == s]
                assert len(events) == 8 and sum(b for e, b in events) == report_total(t, s)
                data.append((t, w, events))
                for e, b in events:
                    bins[e] += w * b
            for t, w, events in data:
                inequalities += 1
                charge = sum(b * (log(bins[e]) - log(w * b)) for e, b in events)
                best[t] = max(best[t], charge)
                if active:
                    if active_min[t] is None or charge < active_min[t]:
                        active_min[t] = charge
                else:
                    inactive_max[t] = max(inactive_max[t], charge)
        assert (families, inequalities, active_count) == (35, 3984, 4 - s)
        print('s', s, 'families', families, 'active', active_count,
              'labelled inequalities', inequalities)
        for t, price in enumerate(best):
            b = report_total(t, s)
            den = b * UNIT
            low = Fraction(active_min[t] - b, den)
            high = Fraction(price + b, den)
            margin = low - Fraction(inactive_max[t] + b, den)
            assert margin > Fraction(38, 100000)
            assert high - low < Fraction(1, 10**20)
            show(f'conditional price t={t}', low, high)
            bound += Fraction(comb(3, t) * 4**t * b, 125 * 200) * high
    return bound


def main():
    low, high = primal(WITNESS)
    cap = upper()
    assert low <= cap < low + Fraction(1, 10**20)
    assert Fraction(37405584439, 10**10) < low <= cap < Fraction(37405584444, 10**10)
    show('witness', low, high)
    show('later optimum', low, cap)
    l0, h0 = primal(RESPONSE)
    show('improvement over thousandths', low - h0, cap - l0)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    main()
