"""Check the additive box bound and two physical examples with integers.

Run python3 -IBS checks/short-bank/additive.py from the repository root.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Assertions required")

LOW = Q(4054, 10000)
SCALE = 10**8
LIMIT = Q(8, 9)


def constants():
    assert 6**3 < 3**5
    assert 1 + sum(4 * 5**i for i in range(8)) == 5**8 == 390625
    # log(3/2) = 2 atanh(1/5), including a geometric upper remainder.
    t = Q(1, 5)
    lower = 2 * (t + t**3 / 3 + t**5 / 5)
    upper = lower + 2 * t**7 / (7 * (1 - t**2))
    assert Q(2, 5) < LOW < lower < upper < Q(42, 100)
    # Removing a fourth name. Use exp(1) > 1 + 1 + 1/2 + 1/6.
    assert Q(4, 5) ** 2 < Q(2, 3)
    assert Q(2, 5) ** 2 * Q(8, 3) * Q(4, 5) > Q(1, 3)
    # Strict comparison near c + t = 0.
    assert 20 * Q(2, 3) ** 10 < Q(2, 5)
    assert LIMIT * Q(4, 5) / (1 + Q(4, 50)) > Q(1, 2)
    assert [k * Q(2, 3) ** k for k in range(1, 5)] == [Q(2, 3), LIMIT, LIMIT, Q(64, 81)]


@lru_cache(None)
def bound(i, d):
    """Upper bound for SCALE * exp(-alpha / (i/d))."""
    assert i >= 0 and d > 0
    if not i:
        return 0
    p, q = LOW.numerator * d, LOW.denominator * i
    # Scale the degree-ten lower bound on exp(p/q) by 10! q^10.
    den = sum(factorial(10) // factorial(k) * p**k * q ** (10 - k) for k in range(11))
    return (SCALE * factorial(10) * q**10 + den - 1) // den


def pair(c, t, d):
    """Upper bound for SCALE * F_(c/d)(t/d)."""
    return bound(t, d) + bound(c + t, c + d)


def cover():
    visits = Counter()

    def visit(c, t, u, d):
        # Closed cube with lower corner (c,t,u)/d and width 1/d.
        v = d - c - t - u
        if v < u or t > u + 1:
            visits["outside"] += 1
        elif 100 * t >= 21 * d:
            visits["concave"] += 1
        elif 10 * (c + t + 2) <= d and 100 * u >= 21 * d:
            visits["small"] += 1
        elif 9 * sum(pair(c + 1, w, d) for w in (t + 1, u + 1, v)) < 16 * SCALE:
            visits["strict"] += 1
        else:
            assert d < 256, (c, t, u, d)
            visits["split"] += 1
            for h, j, k in product(range(2), repeat=3):
                visit(2 * c + h, 2 * t + j, 2 * u + k, 2 * d)

    visit(0, 0, 0, 1)
    assert visits == dict(outside=1089, concave=404, small=48, strict=4242, split=826)
    assert sum(visits.values()) == 1 + 8 * visits["split"]
    leaves = sum(visits.values()) - visits["split"]
    assert leaves == 5783
    print("2 by 3 box with", leaves, "leaves", sorted(visits.items()))


def adverse():
    # A Boolean OR with one cell missing. The box estimate fails.
    matrix = ((1, 1, 1), (1, 0, 1))
    charge = [
        sum(row) + sum(col[j] for col in matrix)
        for row in matrix
        for j, value in enumerate(row)
        if value
    ]
    ratio = sum(Q(2, 3) ** k for k in charge) / LIMIT**2
    assert sorted(charge) == [4, 4, 4, 5, 5]
    assert ratio == Q(13, 12)
    print("OR box", ratio)


NAMES = tuple(range(5))
EDGES = list(combinations(NAMES, 2))
CUTS = list(combinations(NAMES, 1)) + EDGES
REPLIES = list(product(CUTS, repeat=2))
G = (0, 1)
J = (2, 3)
Z = (4,)


def legal(a, r):
    return all((lo in side) != (hi in side) for (lo, hi), side in zip(a, r))


def cuts(s, options, neutral):
    """Reply weights in quarters. The first legal tuple fills null inputs."""
    if neutral:
        return {(G, G) if (G, G) in options else options[0]: 4}
    choices = [r for r in ((G, G), (J, J)) if r in options]
    if not choices:
        return {options[0]: 4}
    # Switch the favored cut after changing the answer.
    if s:
        choices.reverse()
    law = Counter([choices[0], choices[0], choices[-1]])
    extra = (Z, choices[0][1])
    law[extra if extra in options else choices[0]] += 1
    return law


def credit(rows, total):
    # Integer weights at every row and cell. Result equals exp(total * Y).
    assert sum(sum(cells.values()) for cells in rows.values()) == total
    return Q(
        prod(sum(c.values()) ** sum(c.values()) for c in rows.values()),
        prod(v**v for c in rows.values() for v in c.values()),
    )


def millibits(ratio, total):
    """Outward bounds on 1000 * log2(ratio) / total."""
    k = ratio.numerator.bit_length() - ratio.denominator.bit_length()
    return (k - 1) * 1000 // total, ((k + 1) * 1000 + total - 1) // total


def histories(neutral):
    assert len(EDGES) ** 2 == 100 and len(REPLIES) == 225
    # The two entries per label represent the two summands. Append a
    # third, identically null label to the bit in each example.
    den = 3 if neutral else 24
    likelihood = {}
    for i, j in product(NAMES, repeat=2):
        u, v = (int(i in G), 2 * int(j in G)) if neutral else (i, 5 * j)
        top = 1 if neutral else 4
        pieces = ((u, v), (top - u, den - top - v), (0, 0))
        assert sum(map(sum, pieces)) == den
        assert min(z for p in pieces for z in p) >= 0
        likelihood[i, j] = pieces
    assert len({sum(b[0]) for b in likelihood.values()}) == (4 if neutral else 25)
    coarse = defaultdict(Counter)
    fine = defaultdict(Counter)
    prior = inspected = changed = singleton = 0
    for a in product(EDGES, repeat=2):
        options = [r for r in REPLIES if legal(a, r)]
        assert len(options) == 64
        mass = int((G, G) in options) + (0 if neutral else int((J, J) in options))
        prior += mass
        rules = [cuts(s, options, neutral) for s in range(3)]
        changed += int(mass > 0 and rules[0] != rules[1])
        for s, rule in enumerate(rules):
            assert set(rule).issubset(options) and sum(rule.values()) == 4
            assert min(rule.values()) > 0
            for x in product(*a):
                e = tuple(lo + hi - z for (lo, hi), z in zip(a, x))
                pieces = likelihood[x][s]
                for r in options:
                    inspected += 1
                    w = mass * rule.get(r, 0)
                    if not w or not sum(pieces):
                        continue
                    singleton += int(Z in r)
                    coarse[e, s, r][x] += w * sum(pieces)
                    for k, part in enumerate(pieces):
                        if part:
                            fine[e, s, k, r][x] += w * part
    assert prior == (36 if neutral else 72)
    assert inspected == 76800
    total = prior * 4 * den * 4
    paid, refined = credit(coarse, total), credit(fine, total)
    # Dropping the summand label reproduces the classical probabilities.
    merged = defaultdict(Counter)
    for (e, s, k, r), cells in fine.items():
        merged[e, s, r].update(cells)
    assert merged == coarse
    if neutral:
        assert changed == singleton == 0
        assert paid == refined == 6**total
        assert {len(c) for c in coarse.values()} == {4, 6, 9}
        assert all(len(set(c.values())) == 1 for c in coarse.values())
        print("The neutral report ties with uniform rows of sizes 4, 6 and 9")
    else:
        assert (changed, singleton) == (16, 181)
        # Both cells lie in one actual row. Their summands have disjoint
        # supports, so measuring the summand kills this off-diagonal entry.
        row = coarse[(2, 2), 0, (G, G)]
        assert row[0, 1] > 0 and row[1, 0] > 0
        assert likelihood[0, 1][0] == (0, 5) and likelihood[1, 0][0] == (1, 0)
        assert 1 < refined < paid < 6**total
        assert millibits(paid, total) == (2335, 2336)
        assert millibits(refined, total) == (2237, 2238)
        print("25 probabilities, bounds in millibits per two blocks")
        print("One root", millibits(paid, total), "split", millibits(refined, total))
    print(
        f"{inspected} locations, total weight {total}, "
        f"{changed} changed replies, {singleton} positive singleton locations"
    )


if __name__ == "__main__":
    constants()
    cover()
    adverse()
    histories(True)
    histories(False)
