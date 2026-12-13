"""Exact row and column checks for repeated local decisions.

The cost coefficients are in thousandths. Upward rounding occurs
before each addition to a row score. No numerical solver is used.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, product
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

UNIT = 10**9
A, T, L, KA, KB = 136, 10, 20, 8, 6
B = Q("0.9315")
MATCH = A + 2 * T
assert A + T - (max(KA, KB) - 1) * L > 0


def exp_lower(x):
    assert x >= 0
    return sum(x**i / factorial(i) for i in range(17))


LIMIT = int(UNIT * exp_lower(B))


@cache
def credit(n):
    """Round up max over h >= 1 of exp(-(n+MATCH*(h-1))/(1000*h))/h."""
    assert n > 0
    if n <= 1000 + MATCH:
        inv = exp_lower(Q(n, 1000))
    else:
        inv = Q(n - MATCH, 1000) * exp_lower(1 + Q(MATCH, 1000))
    return -((-UNIT * inv.denominator) // inv.numerator)


@cache
def row(m, degrees):
    """Upper bound for one row with the given whole-column degrees."""
    r = len(degrees)
    absent = m - sum(degrees)
    assert r and absent >= 0 and max(degrees) <= KB
    best = 0
    for flags in product((0, 1), repeat=r):
        losses = tuple((KB - c) * use for c, use in zip(degrees, flags, strict=True))
        common = A * m + T * r + L * (absent - sum(losses))
        terms = (
            credit(common + T * c + KA * L * loss)
            for c, loss in zip(degrees, losses, strict=True)
        )
        best = max(best, sum(terms))
    return best


def joint(start):
    """Exact maximum of the row bounds over grids with these column sums."""
    m = sum(start)

    @cache
    def visit(left, steps):
        if not any(left):
            return 0
        assert steps > 0 and max(left) <= steps
        # Omit empty rows. Labels of columns with the same degree are
        # interchangeable, but retaining all masks simplifies the check.
        best = -1
        available = [i for i, k in enumerate(left) if k]
        for flags in product((0, 1), repeat=len(available)):
            if not any(flags):
                continue
            chosen = tuple(i for i, f in zip(available, flags, strict=True) if f)
            after = tuple(k - (i in chosen) for i, k in enumerate(left))
            if max(after) > steps - 1:
                continue
            best = max(
                best, row(m, tuple(start[i] for i in chosen)) + visit(after, steps - 1)
            )
        assert best >= 0
        return best

    return visit(start, 6)


def proof():
    elementary, refined = Counter(), Counter()
    closest = (0, None)
    for r in range(1, 7):
        for d in combinations_with_replacement(range(1, 7), r):
            # Other columns have at most six edges each.
            for m in range(sum(d), sum(d) + 6 * (6 - r) + 1):
                if m in (7, 8):
                    continue
                score = Q(m * row(m, d), r)
                assert score < LIMIT, (m, d, score)
                elementary[m] += 1
                if score > closest[0]:
                    closest = score, (m, d)
    print("Direct row tests", elementary.total(), "sizes", len(elementary))
    for m in (7, 8):
        for j in range(1, 7):
            for d in combinations_with_replacement(range(1, 7), j):
                if sum(d) != m:
                    continue
                score = joint(d)
                assert score < LIMIT, (m, d, score)
                refined[m] += 1
                if score > closest[0]:
                    closest = score, (m, d)
    print(
        "Full degree profiles",
        dict(refined),
        "largest numerator",
        closest,
        "limit",
        LIMIT,
    )
    assert set(elementary) | set(refined) == set(range(1, 37))
    val = B + (A * Q(64, 9) + T * Q(16, 3)) / 1000

    def lower_ln(x):
        z = (x - 1) / (x + 1)
        return sum(2 * z**i / i for i in range(1, 41, 2))

    assert val < Q(16, 9) * lower_ln(Q(3))
    assert val / lower_ln(Q(2)) < Q("2.816061")
    print("Nats per pair", val, "below 2.816061 bits")


if __name__ == "__main__":
    proof()
