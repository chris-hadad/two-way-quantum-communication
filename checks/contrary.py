"""Separate verification of the integer comparison and the unequal-weight fault."""

from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import log

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


@cache
def envelope(n):
    """Upper decimal check in thousandths, separate from the rational proof."""
    with localcontext() as ctx:
        ctx.prec = 50
        x = Decimal(n) / 1000
        c = Decimal("0.156")
        h = max(Decimal(1), x - c)
        return int((-(x + c * (h - 1)) / h).exp() * 10**12 / h) + 1


@cache
def charge(n, cols):
    # Optimize over a signed coefficient for each touched column,
    # paying the full degree for every untouched column.
    if not cols:
        return 0
    best = 0
    for deltas in product(*[(0, d - 6) for d in cols]):
        values = []
        for c, delta in zip(cols, deltas):
            single = len(cols) + c
            price = 136 * n + 10 * single
            price += 20 * ((n - sum(cols)) + sum(deltas) - 8 * delta)
            values.append(envelope(price))
        best = max(best, sum(values))
    return best


def direct():
    limit = int(Decimal("0.9315").exp() * 10**12)
    # Recompute the local row estimates by projecting all full column profiles.
    checked = set()
    for degrees in combinations_with_replacement(range(7), 6):
        m = sum(degrees)
        if m in (0, 7, 8):
            continue
        for r in range(1, 7):
            for cols in combinations((d for d in degrees if d), r):
                assert m * charge(m, cols) < r * limit
                checked.add((m, cols))
    assert len(checked) == 5540
    choices = {
        d: [sum(1 << (6 * i) for i in subset) for subset in combinations(range(6), d)]
        for d in range(7)
    }
    # An adjacency matrix is a 36-bit integer. Fix one ordering of the
    # full column sizes, then exhaust every subset in each named column.
    for m, number in [(7, 234312), (8, 766392)]:
        total = high = 0
        for cols in combinations_with_replacement(range(7), 6):
            if sum(cols) != m:
                continue
            prices = [0] * 64
            for mask in range(1, 64):
                active = tuple(c for i, c in enumerate(cols) if mask & (1 << i))
                if 0 not in active:
                    prices[mask] = charge(m, active)
            items = [[x << i for x in choices[d]] for i, d in enumerate(cols)]
            for config in product(*items):
                code = sum(config)
                value = sum(prices[(code >> j) & 63] for j in range(0, 36, 6))
                high = max(high, value)
                total += 1
        assert total == number and high < limit
        print("Full alternative matrices", m, total, "max times 10^12", high)


def crossed(alpha, beta):
    # Normalized independent laws. Enumerate the off-support pairs too.
    U, W, C = Counter(), Counter(), Counter()
    V = defaultdict(Q)
    p = F = Q()
    for (s, t), a in alpha.items():
        U[s] += a
        for j in t:
            W[s, j] += a
        for (i, j), b in beta.items():
            p += a * b * (i in s and j in t)
            F += a * b * (int(i in s) + int(j in t))
    for (i, j), b in beta.items():
        C[j] += b
        for s in U:
            if i in s:
                V[s, j] += b
    G = Q()
    for s, j in product(U, C):
        f, d = U[s] - 8 * W[s, j], C[j] - 6 * V[s, j]
        G += f * d - min(0, f) * min(0, d)
    return p, F, G


def prices():
    # The 7- and 8-cell unordered graph mixture. Count all crossed pairs
    # at fixed losses before averaging over orientations and relabelings.
    def graph(lengths):
        return [(i, j) for i, r in enumerate(lengths) for j in range(r)]

    total = Counter()
    paid = Q()
    for wt, support in [(5, graph((3, 3, 1))), (3, graph((4, 3))), (1, graph((4, 4)))]:
        n = len(support)
        for arcs in (support, [(j, i) for i, j in support]):
            a = {((i, 6, 7), (j, 6, 7)): Q(1, n) for i, j in arcs}
            b = dict.fromkeys(arcs, Q(1, n))
            p, _, g = crossed(a, b)
            assert p == Q(1, n)
            paid += Q(wt * n, 18) * g
            for s, t in a:
                for i, j in b:
                    total[i in s, j in t] += Q(wt, 18 * n)
    assert total == {
        (True, True): 1,
        (False, True): Q(5, 3),
        (True, False): Q(5, 3),
        (False, False): Q(25, 9),
    }
    assert paid == Q(29, 63)
    # The four-edge matching is one outcome of a real ordered tree.
    a = {((i, 4), (i, 4)): Q(1, 4) for i in range(4)}
    b = {(i, i): Q(1, 4) for i in range(4)}
    rest = {
        (i, j): Q(1, 21) for i, j in product(range(5), repeat=2) if i != j or i == 4
    }
    pa, _, ga = crossed(a, b)
    pr, _, gr = crossed(a, rest)
    assert 4 * ga + 21 * gr <= 0 < ga
    assert 4 * pa + 21 * pr == 4 and pa == Q(1, 4)
    print("Unordered charge times 64/9", paid, "ordered cyclic charges", ga, gr)
    # A legal branch refuting the proposed unrestricted pointwise price.
    a = {((i, 6, 7), (0, 6, 7)): Q(2 if i < 3 else 1, 9) for i in range(6)}
    b = {(i, 0): Q(1 if i < 3 else 3, 12) for i in range(6)}
    p, F, G = crossed(a, b)
    assert (p, F, G) == (Q(5, 36), Q(41, 36), -Q(7, 3))
    value = Q(".136") + Q(".9315") * p + Q(".010") * F + Q(".020") * G
    assert value == Q(16567, 72000)
    assert sum(a.values()) == sum(b.values()) == 1
    post = Counter(
        a[s, t] * b[i, j] / p for s, t in a for i, j in b if i in s and j in t
    )
    assert post == {Q(2, 15): 3, Q(1, 5): 3}

    def floor_ln(x):
        z = (x - 1) / (x + 1)
        return sum(2 * z**i / i for i in range(1, 65, 2))

    assert p * sum(n * q * floor_ln(1 / q) for q, n in post.items()) > value + Q(
        ".01596"
    )
    print(
        "Unequal price",
        value,
        "actual",
        -float(p) * sum(n * q * log(q) for q, n in post.items()),
    )


if __name__ == "__main__":
    direct()
    prices()
