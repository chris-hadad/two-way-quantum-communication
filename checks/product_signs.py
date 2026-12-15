"""Normalized tests for joint readings of products of three-valued site marks.

The table and every accepted bound use integer arithmetic. Floating point
only searches for a short list of multipliers for an individual cut.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import prod, log, exp
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")

MARKS = (-1, -1, 0, 1, 1)
KINDS = {"D": (1, 1), "N": (0, 1), "O": (-1, 1)}
SITES = range(5)
SCALE = 10**11
RATE = Fraction(10007884, 10000000)


def axes():
    """Enumerate both orientations at all actual pair and cut choices."""
    types = {v: set() for v in KINDS}
    cuts = [c for i in (1, 2) for c in combinations(SITES, i)]
    for a in combinations(SITES, 2):
        labels = tuple(MARKS[i] for i in a)
        for cut in cuts:
            if len(set(a).intersection(cut)) != 1:
                continue
            for sign in (1, -1):
                name = tuple(sorted(j * sign for j in labels))
                if name not in KINDS.values():
                    continue
                key = next(key for key, val in KINDS.items() if name == val)
                action = []
                for x in a:
                    sites = [j for j in SITES if (j in cut) == (x in cut)]
                    action.append(
                        (
                            sign * MARKS[x],
                            len(sites),
                            sum(abs(MARKS[j]) for j in sites),
                            sum(sign * MARKS[j] for j in sites),
                        )
                    )
                types[key].add(tuple(sorted(action)))
    assert list(map(len, types.values())) == [3, 6, 8]
    return {key: sorted(vals) for key, vals in types.items()}


def cases(kind, options):
    """Return sorted rows (true trit plus one, counts of -, 0, +)."""
    levels = [combinations_with_replacement(options[c], kind.count(c)) for c in KINDS]
    seen = set()
    for group in product(*levels):
        counts = []
        for x in product(*sum(group, ())):
            t, size, active, diff = (prod(factors) for factors in zip(*x))
            assert active >= abs(diff) and (active - diff) % 2 == 0
            counts.append((1 + t, (active - diff) // 2, size - active, (active + diff) // 2))
        key = tuple(sorted(counts))
        if key not in seen:
            seen.add(key)
            yield key


def parameters(kind):
    k = len(kind)
    if k == 3:
        prob, b = 2569400, 1000000
        if kind.count("N") >= 2:
            prob, b = 2564450, 1000025
        if kind == "NOO":
            prob, b = 2572874, 1005380
        p = Fraction(prob, 10**7)
        return p, Fraction(399, 400), Fraction(b, 10**6)
    return Fraction(126, 125) * Fraction(4, 5) ** k / 2, Fraction(1), Fraction(1)


def propose(rows, kind, p, tilt, b):
    """Try multiplicative scaling of three auxiliary mixture weights."""
    n = len(kind)
    eta = 2 ** kind.count("N")
    w = 5**n
    norm = 1 - 2 * p * (1 - tilt)
    limits = [float(w * f / norm) for f in (p, 1 - 2 * p, p)]
    y = [1 / v for v in limits]
    multiplicities = sorted(Counter(rows).items())
    cells = [(*key, freq) for key, freq in multiplicities]
    lengths = [sum(c[-1] for c in cells if c[0] == t) for t in range(3)]
    base = 1.0007885**n / float(tilt * b) ** (1 / eta)
    targets = [base * float(b), base, base * float(b)]
    for i in range(5000):
        u, v, w0 = y
        totals = [i0 * u + i1 * v + i2 * w0 for _, i0, i1, i2, _ in cells]
        logs = [0.0, 0.0, 0.0]
        for (t, _, _, _, c), z in zip(cells, totals):
            logs[t] += c * log(z)
        factors = [
            target * exp(logsum / float(length)) if length else 0
            for target, length, logsum in zip(targets, lengths, logs)
        ]
        sums = [0.0, 0.0, 0.0]
        for (t, i0, i1, i2, c), z in zip(cells, totals):
            mult = c * factors[t] / z
            sums[0] += i0 * mult
            sums[1] += i1 * mult
            sums[2] += i2 * mult
        ratios = [cost / limit for cost, limit in zip(sums, limits)]
        if max(ratios) < 1 - 1e-9:
            values = [round(SCALE * factors[c[0]] / z) for c, z in zip(cells, totals)]
            return list(zip(cells, values)), i
        upd = [yi * ratio**1.45 for yi, ratio in zip(y, ratios)]
        peak = max(upd)
        y = [max(yi / peak, 1e-12) for yi in upd]
    raise ArithmeticError(("no certificate", kind, rows))


def check(rows, kind, p, tilt, b, table):
    """Check the three whole-column sums and all true fiber products."""
    k = len(kind)
    eta = 2 ** kind.count("N")
    assert 0 < p < Fraction(1, 2) and tilt > 0 and b > 0
    assert len(rows) == 2**k
    assert sum(t != 1 for t, *_ in rows) * eta == 2**k
    assert tuple(sorted(c[:4] for c, v in table for _ in range(c[4]))) == rows
    assert all(isinstance(v, int) and v > 0 for c, v in table)
    norm = 1 - 2 * p * (1 - tilt)
    for u, f in enumerate([p, 1 - 2 * p, p]):
        totals = sum(c[u + 1] * c[4] for c, v in table)
        assert totals == (5**k - 4**k if u == 1 else 4**k // 2)
        score = sum(c[u + 1] * c[4] * v for c, v in table)
        assert norm * score <= f * 5**k * SCALE
    for t in range(3):
        fiber = [(v, c[4]) for c, v in table if c[0] == t]
        length = sum(count for _, count in fiber)
        if not length:
            continue
        val = prod(v**count for v, count in fiber)
        requirement = RATE**k * (b if t != 1 else 1)
        if tilt * b == 1:
            assert val >= (SCALE * requirement) ** length
        else:
            assert val**eta * (tilt * b) ** length >= (SCALE * requirement) ** (eta * length)


def small():
    options = axes()
    expected = {3: (969, 526), 4: (4845, 1798), 5: (20349, 5142), 6: (11550, 2732)}
    for k in (3, 4, 5, 6):
        count = peak = initial = 0
        for letters in combinations_with_replacement("DNO", k):
            kind = "".join(letters)
            if k == 6 and kind.count("N") < 4:
                continue
            p, tilt, b = parameters(kind)
            initial += prod(
                len(list(combinations_with_replacement(options[c], kind.count(c)))) for c in KINDS
            )
            for rows in cases(kind, options):
                table, i = propose(rows, kind, p, tilt, b)
                check(rows, kind, p, tilt, b, table)
                count += 1
                peak = max(i, peak)
        assert (initial, count) == expected[k] and peak < 5000
        print("length", k, "multisets", initial, "distinct within types", count, flush=True)


def large():
    q, a, b, c = (Fraction(23, 20), Fraction(53, 50), Fraction(43, 40), Fraction(83, 80))
    for k, h, loss in [(6, 2, Fraction(0)), (7, 2, Fraction(0)), (7, 6, Fraction(9, 64))]:
        power = h // 2 - loss
        moment = a**h + Fraction(4, 5) ** k * (b**h - c**h)
        assert q**power.numerator >= (moment * RATE**k) ** power.denominator
    # k >= 8, h = floor(k/3). Bound the correction per selected axis
    # by its maximum at k=8 and use log(1+t) <= t.
    assert Fraction(4, 5) * b < a
    corr = Fraction(4, 5) ** 8 * (b - c) * b / (a * a)
    assert corr < Fraction(61, 10000)
    # log(q) < .14, log(sqrt(q)/a) > .0116
    assert 1 + Fraction(14, 100) + Fraction(14, 100) ** 2 / 2 + Fraction(14, 100) ** 3 / 6 > q
    ratio = q / (a * a)
    assert (ratio - 1) / (ratio + 1) > Fraction(116, 10000)
    assert Fraction(116 - 61, 10000) - Fraction(14, 6400) > 4 * (RATE - 1)
    # Lower and upper comparisons via 2(z-1)/(z+1) <= ln z <= z-1 at z >= 1.
    assert 2 * (RATE - 1) / (RATE + 1) > Fraction(788, 10**6)
    assert Fraction(5, 2) ** 6 < 3**5 * RATE**6
    # Show the rounded statement itself is strict.
    assert (Fraction(5, 2) ** 6 / 3**5 - 1) / 6 < Fraction(788, 10**6)
    print("growth, trit tilt and strict comparison verified")


if __name__ == "__main__":
    small()
    large()
