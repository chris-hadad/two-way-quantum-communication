"""Check the coefficients in damping/disjoint-charges.md and the original sites."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Use assertions without arguments")

AXIS = range(5)
BOXES = tuple(map(frozenset, combinations(AXIS, 2)))
SHAPES = tuple(frozenset([x]) for x in AXIS) + BOXES
WORDS = list(product(AXIS, repeat=2))
GROUP = (0, 0, 1, 1, 2)
TABLES = list(product((0, 1), (2, 3), (0, 1), (2, 3)))


def costs(alpha, big, z, s, u, v, case):
    """Each charge names its nine coefficients, including unused entries."""
    two, total, rate = 2 * alpha, alpha + big, F(".700")
    K = two - rate / 4
    scalar = K - F(".086") * z
    Y = K - F(".086") * z * z
    p = 1 - u - v
    assert p >= 0 and scalar > 0
    if case == "even":
        m = F(1)
        k = ell = tau = F(".61097")
        beta, eps, sigma = F(".39033"), F(".10535"), F(".12743")
        w = F(".27142")
        X, E, h, f = F(".52966"), F(".00835"), F(".37994"), F(".30786")
        price = F(".67934")
        center0 = [K - X, X / 2, X / 2]
        center1 = [F(".09926"), F(".28445"), F(".26483")]
        targets = [price, 2 * (K - E) - price]
        main_b = total - X - w
        extra_b = [total - 2 * b - w for b in (h, f)]
    elif case == "low":
        m = 1 - z
        k, ell, tau = K * K / scalar, Y * Y / scalar, K * Y / scalar
        beta, eps, sigma = F(".39"), F(".058"), F(".064")
        w, X, E, h, f = F(".302"), F(".533"), F(".125"), F(".305"), tau / 2 + F(".005")
        rate0 = (X - F(".15") * z * z) / 2
        center0 = [(K - X) / m, rate0, rate0]
        center1 = [center0[0] + F(".060") - F(".035") * z, rate0, rate0]
        targets = [K - m * E] * 2
        main_b = total - z * Y - 2 * m * rate0 - w
        extra_b = [total - z * Y - 2 * m * b - w for b in (h, f)]
    else:
        assert case == "high" and not u and not v
        m = 1 + s
        k = ell = tau = Y
        w, X = F(".274"), F(".533")
        center0 = [(K - X) / m, X / 2, X / 2]
        center1 = center0
        beta = eps = sigma = E = h = f = F(0)
        targets = extra_b = [F(0), F(0)]
        main_b = total - X + (K - X) * s - w
    assert k * ell == tau * tau
    # The silent price in each component has four possibly repeated
    # contributions for each survivor, weighted by the loss multiplicity.
    needed = Counter()
    for (i, j), (a, b) in product(product(range(3), repeat=2), repeat=2):
        if (0 in (i, a) and i != a) and (0 in (j, b) and j != b):
            counts = (2, 2, 1)
            cost = (0, alpha, big)
            needed["abcdefghi"[3 * i + j]] += F(
                counts[i] * counts[j] * counts[a] * counts[b], 4
            ) * (cost[i] + cost[j])
    base = {letter: F(0) for letter in "abcdefghi"}
    common = Counter(base)
    # Combine the three charges using the allocations on H, *including*
    # the cross adjustments. Retain both asymmetries until the last sum.
    for ix, group in enumerate(("ehf", "ehf", "efh")):
        mass = (p, u, v)[ix]
        vector = (center0, center1, center1)[ix]
        for label, price in zip(group, vector, strict=True):
            common[label] += 4 * m * p * mass * price
        if ix:
            for label, a0, a1, b in zip(
                group, center0, center1, (E, h, f), strict=True
            ):
                common[label] += 4 * m * mass * (b + p * (a0 - a1))
    common["i"] += m * rate * p
    extra = Counter(base)
    for j, (main, alt, spoke, other, frac) in enumerate(
        (("d", "g", "h", "f", v), ("b", "c", "f", "h", u))
    ):
        # I replaces the b,c charge. J replaces d,g.
        A = m * frac
        common[main] += 4 * (m - A) * (alpha - tau / 2)
        common[alt] += 4 * ((m - A) * k / 2 + A * beta)
        extra[main] += 2 * (ell + A * (two - tau - sigma)) + 2 * (alpha + A * sigma)
        extra[alt] += 2 * (big - tau + A * (k - 2 * beta + eps)) + big - 2 * A * eps
        extra["e"] += 2 * (p * X + u * targets[j] + v * targets[1 - j])
        extra[spoke] += 2 * (p * main_b + u * extra_b[j] + v * extra_b[1 - j])
        extra[other] += 2 * w
    extra["e"] += rate
    extra["i"] += 2 * big - rate + m * rate * (u + v)
    actual = {i: common[i] + extra[i] - needed[i] for i in base}
    predicted = base.copy()
    if case != "even":
        step = -z if case == "low" else s
        X1, X2 = (K, Y) if case == "low" else (Y, K)
        predicted.update(
            b=step * (4 * alpha - 2 * Y),
            d=step * (4 * alpha - 2 * Y),
            c=step * 2 * X1,
            g=step * 2 * X1,
            f=step * 2 * X2,
            h=step * 2 * X2,
            i=step * rate,
        )
    assert actual == predicted, (case, actual, predicted)
    return actual


def vertex_totals():
    grid = (F(0), F(1, 4), F(1, 2))
    cases = 0
    for alpha, L in product((F(".39"), F(".40"), F(".45")), (F(1), F("1.2"))):
        for u, v in product(grid, repeat=2):
            costs(alpha, L, 0, 0, u, v, "even")
            cases += 1
        for z in (F(k, 5) for k in range(5)):
            for s in (F(1, 8), F(5)):
                more = costs(alpha, L, z, s, F(0), F(0), "high")
                cases += 1
                for u, v in product(grid, repeat=2):
                    less = costs(alpha, L, z, s, u, v, "low")
                    assert all(
                        s * less[r] + z * more[t] == 0
                        for r, t in zip("abcdefghi", "edfbachgi", strict=True)
                    )
                    cases += 1
    print(
        "Balanced, donor, receiver and cross-component totals",
        cases,
        "sets of nine coefficients",
    )


def crosses(edge, side):
    return len(set(edge) & side) == 1


def names():
    pairs = list(product(BOXES, repeat=2))
    families = set()
    totals = Counter()
    for a, b in combinations(pairs, 2):
        cases = tuple(sorted(len(x & y) for x, y in zip(a, b, strict=True)))
        totals[cases] += 1
        if cases != (0, 0):
            continue
        words = frozenset(
            pt
            for pt in product(BOXES, repeat=2)
            if any(
                all(crosses(x, c) for x, c in zip(pt, k, strict=True)) for k in (a, b)
            )
        )
        assert len(words) == 56
        families.add(words)
    assert totals == {(0, 0): 450, (0, 1): 1800, (0, 2): 300, (1, 1): 1800, (1, 2): 600}
    assert len(families) == 450
    # Classify every original site incidence and all legal cut restrictions.
    union = set()
    cells = 0
    for k in (0, 1):
        edges = [
            tuple(sorted(g))
            for g in BOXES
            if crosses(g, BOXES[0] if k == 0 else frozenset([2, 3]))
        ]
        assert len(edges) == 6
        coefficients = Counter()
        oriented = Counter()
        for A in product(edges, repeat=2):
            union.add(A)
            legal = [[cut for cut in SHAPES if crosses(edge, cut)] for edge in A]
            assert list(map(len, legal)) == [8, 8]
            # Price the two whole rows and two whole columns directly.
            for r, c in WORDS:
                coefficients[r, c] += F(int(r in A[0]) + int(c in A[1]), 144)
            # Replacing one survivor by every possible site counts each
            # line twice, once for each choice on the replaced axis.
            for x in product(*A):
                for j in range(2):
                    for z in range(5):
                        y = list(x)
                        y[j] = z
                        oriented[tuple(y)] += F(1, 144)
            reps = 0
            for T in TABLES:
                choices = (T[:2] + (4,), T[2:] + (4,))
                if any(not set(edge) <= set(choices[j]) for j, edge in enumerate(A)):
                    continue
                reps += 1
                for R in product(*legal):
                    for j in range(2):
                        selected = [x in R[j] for x in choices[j]]
                        pick = selected.index(sum(selected) == 1)
                        assert pick in {GROUP[x] for x in A[j]}
                    cells += 4
            copies = prod(1 if y == 4 else 2 for edge in A for y in edge)
            assert reps * copies == 16
        assert all(oriented[x] == 2 * coefficients[x] > 0 for x in WORDS)
        # The four-line form has two log(8/9) terms per orientation.
        # Check both formal coefficients by testing two independent inputs.
        for alpha, L in ((1, 0), (0, 1)):
            for x in WORDS:
                d = [2 if GROUP[j] == k else 3 for j in x]
                p = F(prod(5 - n for n in d), 144)
                rhs = p * sum(alpha * (n - 3) + L for n in d)
                assert 2 * (L - 3 * alpha) * p + alpha * coefficients[x] == rhs
                # Independent representative average of the reduced price plus name term.
                bill = F(0)
                for T in TABLES:
                    if x[0] not in T[:2] + (4,) or x[1] not in T[2:] + (4,):
                        continue
                    mult = prod(1 if y == 4 else 2 for y in x)
                    reduced = sum(
                        (0, alpha, L)[
                            (0 if GROUP[y] == k else 1 if GROUP[y] < 2 else 2)
                        ]
                        for y in x
                    )
                    name_cost = sum(y != 4 for y in x) * (L - alpha)
                    bill += p * mult * (reduced + name_cost) / 16
                assert bill == rhs
    print("All pair types", sorted(totals.items()))
    print(
        "Physical families",
        len(families),
        "named words",
        len(union),
        "representative orientations",
        cells,
    )
    assert len(union) == 56 and cells == 2 * 16 * 4 * 64 * 4


if __name__ == "__main__":
    vertex_totals()
    names()
