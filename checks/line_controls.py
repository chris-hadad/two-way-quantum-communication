"""Full stochastic mixture and two adverse controls for the five-site prices."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import fsum, log

if not __debug__:
    raise SystemExit("Enable assertions.")

D = F(5, 2) ** 5
WORDS = tuple(product(range(5), repeat=5))
CUTS = (
    ((0, 1), (0,), (0, 1), (0,), (0, 1)),
    ((0,), (0, 3), (0,), (0, 4), (0,)),
)
PAIRS = ((0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4))


def entropy(c):
    total = sum(c.values())
    return fsum(a / total * log(total / a) for a in c.values() if a)


def psi(m):
    return 1 - m + m * log(m) if m else 1


def test():
    # Scores are exact rational numbers before logarithms. At either reply
    # all unsupported inputs can use any complete choice of separating cuts.
    pairs = [
        a
        for a in product(PAIRS, repeat=5)
        if all(
            sum(j in cut for j in b) == 1
            for family in CUTS
            for b, cut in zip(a, family)
        )
    ]
    p = {a: 1 + sum(b[1] for b in a) % 5 for a in pairs}
    den = sum(p.values())
    pi = Counter()
    actual = Counter()
    for a, c in p.items():
        for x in product(*a):
            pi[x] += F(c, 32 * den)
    assert sum(pi.values()) == 1
    costs = [0.0, 0.0, 0.0]
    common, count, occupied = Counter(), 0, 0
    for s in range(4):
        # A checksum with two levels of noise, zero likelihoods and true overlap.
        def col(x):
            offset = (sum(x) - s) % 4
            return F(((11, 3, 2, 0) if x[0] != 3 else (7, 4, 3, 2))[offset], 16)

        for x in WORDS:
            common[x] += col(x)
        for r, cuts in enumerate(CUTS):

            def reply(a):
                k = 1 + (s + a[2][1]) % 3
                return F(k if r else 4 - k, 4)

            mu = sum(c * reply(a) for a, c in p.items()) / den
            assert mu > 0
            for i in product((0, 1), repeat=5):
                all_x = list(
                    product(
                        *[
                            [j for j in range(5) if (j in t) == bit]
                            for t, bit in zip(cuts, i)
                        ]
                    )
                )
                m = Counter()
                rows = [Counter(), Counter()]
                mass = [Counter(), Counter()]
                for a, c in p.items():
                    x = tuple(
                        next(j for j in b if (j in cut) == bit)
                        for b, cut, bit in zip(a, cuts, i)
                    )
                    e = tuple(sum(b) - j for b, j in zip(a, x))
                    prob = c * reply(a) / (mu * den)
                    m[x] += D * prob
                    for k, lik in enumerate([col(x), min(col(x), F(1, 2))]):
                        rows[k][x, e] += prob * lik
                        mass[k][e] += prob * lik
                    actual[x, e, s, r] += mu * prob * col(x) / 32
                assert sum(m.values()) == D
                terms = []
                for k in range(2):
                    t = sum(mass[k].values())
                    cap = F(1, 2) if k else 1
                    g = float(sum(min(col(x), cap) for x in all_x) / D)
                    if t:
                        g += t * (log(D) - 1 - entropy(rows[k]) + entropy(mass[k]))
                    terms.append(g)
                terms.append(
                    fsum(float(max(col(x) - F(1, 2), 0) / D) * psi(m[x]) for x in all_x)
                )
                assert terms[0] + 1e-12 >= terms[1] + terms[2] and terms[1] >= -1e-12
                count += 1
                occupied += bool(sum(mass[0].values()))
                for k, v in enumerate(terms):
                    costs[k] += float(mu / 32) * v
    assert min(common.values()) == max(common.values()) == 1
    assert sum(actual.values()) == 1
    marg = Counter()
    for (x, e, s, r), v in actual.items():
        marg[e, s, r] += v
    gap = log(D) - entropy(actual) + entropy(marg)
    assert abs(gap - costs[0]) < 1e-11
    chosen = F(3, 16) * sum(1 for x in WORDS if x[0] != 3)
    excess = chosen / 3125
    real = F(3, 16) * sum(v for x, v in pi.items() if x[0] != 3)
    assert real != excess and real <= F(1, 2)
    print(
        "Pairs",
        len(p),
        "cells",
        count,
        occupied,
        "actual and uniform excess",
        real,
        excess,
    )
    print(
        "Full deficit, clipped part and retained charge", *(round(c, 9) for c in costs)
    )

    # At fixed Q, lowering a smaller likelihood can increase Ent_Q.
    def functional(a, b):
        mean = (a + b) / 2
        return sum(v * log(v / mean) / 2 for v in (a, b) if v)

    assert functional(0, 1) > functional(1, 1) == 0
    # A fifth label makes the extra uniform .001 term false on the line.
    b = [[F(i != j, 4) for i in range(5)] for j in range(5)]
    assert all(sum(row) == 1 for row in b) and all(sum(col) == 1 for col in zip(*b))
    assert max(map(max, b)) < F(1, 2)
    assert F(3, 4) * 2 + F(1, 4) * 4 == F(5, 2)
    for row in b:
        support = [j for j, v in enumerate(row) if v]
        for h in [2, 4]:
            major = set(support[:h])
            low_mass = {
                j: (h if h == 4 and not row[j] else int(bool(row[j]))) for j in range(5)
            }
            for side in [major, set(range(5)) - major]:
                assert sum(low_mass[j] for j in side) == h
                assert all(not row[j] or low_mass[j] == 1 for j in side)
                assert len({row[j] for j in side if low_mass[j]}) == 1
    print("Five unmarked answers admit zero local cost")


if __name__ == "__main__":
    test()
