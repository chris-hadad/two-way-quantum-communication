"""One receiver intervention and the cost of prior replies. Exact constants."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import log2

if not __debug__:
    raise SystemExit("Enable assertions for the length check.")


def ln(x):
    if x < 1:
        lo, hi = ln(1 / Q(x))
        return -hi, -lo
    if x > 2:
        lo, hi = ln(Q(x) / 2)
        a, b = ln(2)
        return lo + a, hi + b
    z = (Q(x) - 1) / (x + 1)
    lo = sum(2 * z**i / i for i in range(1, 52, 2))
    return lo, lo + 2 * z**53 / (53 * (1 - z * z))


def decay(x):
    assert 0 <= x <= 18
    term = total = Q(1)
    for j in range(1, 100):
        term *= -Q(x) / j
        total += term
    return total, total - term


def binary_upper(p):
    assert 0 < p < Q(1, 2)
    return -p * ln(p)[0] - (1 - p) * ln(1 - p)[0]


def scalar():
    """Check the two support ranges in the entropy inequality."""
    y, cut = Q(".002"), Q(".15")
    assert decay(Q("6.99"))[1] < Q(".001")
    for d, a in [(2, Q(".36")), (3, Q(".50"))]:
        low, high = decay(Q(18, d))
        ml, mh = ln(d)[0] - 1 - 18 * a * high, ln(d)[1] - 1 - 18 * a * low
        bl, bh = (
            1 / Q(d) + a * (1 + Q(18, d)) * low,
            1 / Q(d) + a * (1 + Q(18, d)) * high,
        )
        assert ml > -Q(".31") and 324 * a * high < d
        assert 18 - 162 * y >= Q("17.5")
        assert 18 * a - 162 * a * y + ml >= Q("5.99")
        assert -ln(y)[0] - 1 - 18 * a * decay(18 * y)[0] < ml
        assert -ln(cut)[1] - 1 - 18 * a * decay(18 * cut)[1] > mh
        assert -cut * ln(cut)[0] + a * decay(18 * cut)[1] - ml * cut < a
        small = a + Q(".001")
        assert bl > small if d == 2 else bh < small
        assert mh + d * bh + (5 - d) * small - 1 - ln(a)[0] < ln(6)[0] + Q(".007")
    print("Five-symbol log-sum bound and both tangencies pass.")


def constants():
    density = ln(Q(5, 2))[1]
    limit = ln(6)[1] + Q(".007") + 16 * density
    for target, frac, price in [
        (Q("1.3201") * ln(2)[0], Q(".00305"), Q(".00065")),
        (Q(5, 6) * ln(3)[0], Q(".00188"), Q(".0129")),
    ]:
        assert (density - target) / (density - Q(1, 2)) < frac
        assert 18 * target - limit - binary_upper(frac) / 2 > price
        print(
            "Discard probability below",
            float(frac),
            "interior cost above",
            float(price),
        )
    assert ln(6)[1] / 2 < Q("1.3201") * ln(2)[0]
    gain = 2 * (ln(6)[0] + Q(".007") - ln(5)[1]) + 16 * (2 * ln(Q(5, 2))[0] - 1)
    assert gain > Q("13.69")
    slack = Q(".00000114")
    assert decay(Q("13.69"))[1] < slack
    assert (limit + slack / 2) / 18 < Q("1.319218") * ln(2)[0]
    assert 15 * ln(3)[0] - limit - slack / 2 > Q(".019772") > Q(".0285") * ln(2)[1]
    print(
        "Full discard interval, rate below 1.319218 bits and .019772 reply requirement pass."
    )
    assert Q("1.3201") * ln(2)[1] < Q(5, 6) * ln(3)[0]


def test():
    # Alice first fixes a balanced cut (all relabelings complete it).
    # Bob reports sides on the first two coordinates, holds the third.
    # Alice reports both determined losses AND a bit about the third
    # edge, sometimes isolating one word on which Bob still has two hits.
    pairs = list(combinations(range(5), 2))
    choices = [s for s in pairs if s[0] < 2 <= s[1]]
    assert all(sum(len(set(s) & set(c)) == 1 for c in pairs) == 6 for s in pairs)
    groups = [defaultdict(list) for _ in range(3)]
    for s in product(choices, repeat=3):
        for x in product(*s):
            e = tuple(sum(row) - j for row, j in zip(s, x))
            sides = tuple(j < 2 for j in x[:2])
            for depth, flag in enumerate(
                (sides, (sides, e[:2]), (sides, e[:2], s[2] == (0, 2)))
            ):
                groups[depth][flag].append((s, x, e))

    def assess(g):
        def entropy(items):
            total = sum(items.values())
            return total * log2(total) - sum(n * log2(n) for n in items.values())

        sums = [0.0] * 4
        for rows in g.values():
            s, x, e = [entropy(Counter(axis)) for axis in zip(*rows)]
            for k, term in enumerate((s - e, max(0.0, s - e), x - e, len(rows))):
                sums[k] += term
        assert sums[3] == 1728
        return [v / sums[3] for v in sums[:3]]

    before, reveal, extra = map(assess, groups)
    assert before[2] <= 1e-12 and reveal[2] > 2.5
    assert abs(before[0] - reveal[0]) < 1e-12 and extra[0] < reveal[0]
    # A negative terminal score: one fixed edge and no Bob split on it.
    edge = [
        (s, x, e) for rows in groups[0].values() for s, x, e in rows if s[2] == (0, 2)
    ]
    assert len(edge) == 288
    assert all(
        len({item[1][2] for item in edge if item[0] == s}) == 2
        for s in {v[0] for v in edge}
    )
    negative = defaultdict(list)
    for s, x, e in edge:
        negative[s].append((s, x, e))
    # Revealing S completely can also reveal the first two hits. The
    # residual uncertainty of the third endpoint gives signed value -1.
    signed = []
    for rows in negative.values():
        for sides in product((False, True), repeat=2):
            terms = [z for z in rows if tuple(j < 2 for j in z[1][:2]) == sides]
            assert len(terms) == 2 and len({z[2] for z in terms}) == 2
            signed.append(-1)
    assert sum(signed) == -144
    print(
        "Complement disclosure changes bias, extra split lowers signed score, negative paths",
        len(signed),
    )


if __name__ == "__main__":
    scalar()
    constants()
    test()
