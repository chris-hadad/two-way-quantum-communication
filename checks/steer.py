"""Exact noisy preferences and the cost of changing the filling.

Run python3 -BS checks/steer.py. All probability weights and strict signs use
integers or rationals. Floating point only formats the results.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

DIMS = (2, 3, 3)
SIGNS = (-1, 1)
HISTORIES = 56**2 * 9
UNIT = 10**18


def atanh_bound(x):
    """Return lower and upper natural logs for rationals in [1,2]."""
    assert 1 <= x <= 2
    t = (x - 1) / (x + 1)
    lo = 2 * sum(t**j / j for j in range(1, 47, 2))
    return lo, lo + 2 * t**47 / (47 * (1 - t * t))


LN2 = atanh_bound(Q(2))


@cache
def log_floor(x):
    """The true base-two log times UNIT lies in [result, result + 2]."""
    x = Q(x)
    assert x >= 1
    k = x.numerator.bit_length() - x.denominator.bit_length()
    k -= x < 2**k
    lo, hi = atanh_bound(x / 2**k)
    base = UNIT * k + (UNIT * lo // LN2[1])
    assert base + 2 >= UNIT * (k + hi / LN2[0])
    return base


def partition_types():
    """Enumerate all ordered partitions of the eight actual rails."""
    out = Counter()
    seen = Counter()
    rails = set(range(8))
    for a in combinations(range(8), 2):
        for b in combinations(sorted(rails.difference(a)), 3):
            parts = a, b, tuple(sorted(rails.difference(a, b)))
            assert sorted(sum(parts, ())) == list(range(8))
            plus = tuple(sum(j < 4 for j in g) for g in parts)
            out[plus] += 1
            for word in product(*parts):
                s = tuple(sorted(word))
                other = next(y for y in a if y != word[0])
                seen[s, word[0], other] += 1
    assert out.total() == 560 and len(out) == 10
    assert len(seen) == 56 * 3 * 5 and set(seen.values()) == {12}
    return out


def records():
    """Aggregate partitions and actual lost positions at fixed hit group."""
    counts = Counter()
    for p, num in partition_types().items():
        for g in range(3):
            for z in product(SIGNS, repeat=3):
                if z[g] < 0:
                    continue  # placeholder for the survivor
                freq = prod(
                    p[i] if z[i] == 1 else DIMS[i] - p[i]
                    for i in range(3) if i != g
                )
                if freq:
                    counts[g, z, p[g], p[0]] += num * freq
    out = []
    for (g, z, num_plus, short_plus), count in counts.items():
        choices = []
        for color, copies in ((1, num_plus), (-1, DIMS[g] - num_plus)):
            if copies:
                word = z[:g] + (color,) + z[g + 1:]
                fill = 2 * short_plus - 2 - word[0]
                assert fill in SIGNS
                choices.append((color, copies, word, fill))
        assert sum(x[1] for x in choices) == DIMS[g]
        out.append((count, g, choices))
    assert sum(n * DIMS[g] for n, g, _ in out) == 56 * 3 * 180
    return out


def likelihoods(w, h, joint):
    """Alice chooses a short representative and its unoccupied partner.

    Entries are ratios to the uniform partition probability 1/180^2.
    """
    def tilt(m, a, other, c, d):
        mean = h * a - (1 - h) * 3 * a / 5
        scale = 1 - m * w * other * mean
        if not scale:
            return Q(1)
        return (1 - m * w * other * (h * c + (1 - h) * d)) / scale

    vals = {}
    for m in SIGNS:
        for x, y in product(product(SIGNS, repeat=3), repeat=2):
            a, b = Q(sum(x), 3), Q(sum(y), 3)
            for f, g in product(SIGNS, repeat=2):
                first = tilt(m, a, b if joint else 1, x[0], f)
                second = tilt(m, b, a, y[0], g) if joint else 1
                assert first >= 0 and second >= 0
                vals[m, x, y, f, g] = first * second
    return vals


def check_masses(u, w, h, joint):
    """All local inputs by their signs. Measure also the crossed probabilities."""
    weights = likelihoods(w, h, joint)
    sums = [Q(0), Q(0)]
    for i, j in product(range(4), repeat=2):
        excess = [Q(0), Q(0)]
        count = prod(comb(4, n) * comb(4, 3 - n) for n in (i, j))
        words = tuple((1,) * n + (-1,) * (3 - n) for n in (i, j))
        unused = tuple((1,) * (4 - n) + (-1,) * (1 + n) for n in (i, j))
        for m in SIGNS:
            total = Q(0)
            for indices in product(range(3), repeat=2):
                x, y = (z[g:] + z[:g] for z, g in zip(words, indices, strict=True))
                for f, g in product(*unused):
                    p = weights[m, x, y, f, g] / 225
                    total += p
                    # The probability that the chosen unused site was Bob's
                    # crossed input is measured with Bob's actual message law.
                    excess[0] += p * (1 + m * u * f * (Q(sum(y), 3) if joint else 1)) / 10
                    excess[1] += p * (1 + m * u * Q(sum(x), 3) * (g if joint else 1)) / 10
            assert total == 1
        for axis in range(2):
            sums[axis] += count * (1 - excess[axis]) / 56**2
    if h == 1:
        assert sums == [Q(4, 5)] * 2
    for x, y in product(SIGNS, repeat=2):
        p = [(1 + m * u * x * (y if joint else 1)) / 2 for m in SIGNS]
        assert min(p) >= 0 and sum(p) == 1
    return weights, sum(sums) / 2


def score(u, w, h, joint=True):
    u, w, h = map(Q, (u, w, h))
    weights, crossed = check_masses(u, w, h, joint)
    states = records()
    prob = Counter()
    gross = Counter()
    for m in SIGNS:
        for (count, g, rows), (other, j, cols) in product(states, repeat=2):
            q = []
            for (c, n, x, f), (d, k, y, p) in product(rows, cols):
                a = weights[m, x, y, f, p]
                b = 1 + m * u * c * (d if joint else 1)
                if a * b:
                    q.append((n * k, a * b))
            total = sum(n * t for n, t in q)
            for n, t in q:
                mass = count * other * n * t
                prob[total / t] += mass
                gross[DIMS[g] * DIMS[j]] += mass
    denominator = 2 * HISTORIES * 180**2
    assert prob.total() == gross.total() == denominator

    def lower(freq):
        return sum(m * log_floor(x) for x, m in freq.items()) / denominator

    y = Q(lower(prob))
    apparent = Q(lower(gross))
    assert y <= apparent + 2
    assert y <= 2 * UNIT + Q(5, 3) * crossed * (log_floor(Q(3, 2)) + 2)
    print(
        "pair" if joint else "row", u, w, h,
        f"support {float(apparent/UNIT):.12f} yield {float(y/UNIT):.12f}",
        "crossed", crossed,
    )
    return y, apparent, crossed


def main():
    base = Q(2, 3) * log_floor(18)
    target = Q(16, 9) * log_floor(3)
    c = log_floor(Q(3, 2))
    assert target > 2 * UNIT + Q(5, 3) * Q("0.8387318278") * (c + 2)
    assert target + 4 < 2 * UNIT + Q(5, 3) * Q("0.8387318279") * c
    y, apparent, _ = score(0, 0, 1)
    assert y == apparent and abs(y - base) <= 2
    for u, w in [("0.1", "0.1"), ("0.1", "-0.1"), ("0.1", "0.02"), (1, 1)]:
        assert score(u, w, 1)[0] + 2 < base
    y, gross, _ = score("0.5", 1, 1)
    assert y + 2 < base < target < target + 4 < gross
    assert score("0.5", 1, 1, False)[0] + 2 < base
    repair, _, _ = score("0.5", 1, "0.5")
    assert y + 2 < repair < base - 2
    failure, _, crossed = score(1, 1, 0)
    assert crossed > Q("0.838732") and failure + 2 < base
    print("All trial signs and crossed thresholds pass.")


if __name__ == "__main__":
    main()
