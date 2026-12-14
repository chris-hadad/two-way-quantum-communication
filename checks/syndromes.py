"""Check the binary rank count and challenge it with literal five-site rows."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

if not __debug__:
    raise SystemExit("Run with assertions enabled")

G = [0, Q(4, 3), Q(2), Q(3), Q(9, 2)]
H = [0, Q(3, 2), Q(2), Q(3), Q(4)]


def tables():
    for k in range(1, 5):
        assert H[k] * H[5 - k] == G[k] * G[5 - k] == 6
        assert H[k] >= k and G[k] >= k
        for t in range(1, 5):
            assert Q(1, 3) <= G[t] / H[k] <= 3
            assert Q(1, 9) <= G[t] ** 2 / 6 <= 9
            for u in range(max(0, t + k - 4), min(k, t) + 1):
                q = 1 - (t - u) / G[t]
                assert 0 <= u / G[t] <= q <= 1
                assert u / H[k] <= min(1, 2 * q)
    # 36*(5 ln 3 / 6 - ln 6 / 2) > ln 2.
    assert 3**30 > 2 * 6**18


def basis(cols, mask):
    span = {0}
    selected = 0
    for i, v in enumerate(cols):
        if mask >> i & 1 and v not in span:
            selected |= 1 << i
            span |= {a ^ v for a in span}
    return selected


def syndrome(cols, mask):
    s = 0
    for i, x in enumerate(cols):
        if mask >> i & 1:
            s ^= x
    return s


def corners(n, width):
    # Check each residual binary system and its weights without rank pruning.
    words = range(1 << n)
    count = 0
    for cols in product(range(1 << width), repeat=n):
        pivots = [basis(cols, x) for x in words]
        result = [syndrome(cols, x) for x in words]
        for free in words:
            bound = 1 << free.bit_count()
            cells = Counter()
            sizes = Counter()
            for x in words:
                key = x & ~free, result[x]
                cells[key] += 1 << (free & pivots[x]).bit_count()
                sizes[key] += 1
            assert set(sizes.values()) == {bound >> pivots[free].bit_count()}
            assert max(cells.values()) <= bound
            count += len(cells)
    print(n, "positions", width, "equations", count, "nonempty corner cells")


def literal():
    # Independent of the fractional estimates. Enumerate all single-row
    # types on three sites of a word, and all binary checks of rank <= 2.
    kinds = set()
    for size in (1, 2):
        for high in combinations(range(5), size):
            for loss in range(5):
                for t in range(1, 5):
                    for side in combinations(set(range(5)) - {loss}, t):
                        alt = set(high) if loss not in high else set(range(5)) - set(high)
                        kinds.add((len(alt), t, len(alt.intersection(side))))
    assert kinds == {(k, t, u) for k, t in product(range(1, 5), repeat=2)
                     for u in range(max(0, t + k - 4), min(k, t) + 1)}
    types = [(1, 2, 1), (4, 4, 4), (1, 4, 1), (2, 4, 2), (3, 3, 3)]
    assert set(types) <= kinds
    tested = 0
    weights = []
    for k, t, u in sorted(kinds):
        a = ((t - u) / G[t], u / G[t], u / H[k])
        assert all(36 % v.denominator == 0 for v in a)
        weights.append(tuple(int(36 * v) for v in a))
    for cols in product(range(4), repeat=3):
        records = []
        for x in range(8):
            selected = basis(cols, x)
            records.append((syndrome(cols, x), *(((x >> i) & 1) +
                                                 ((selected >> i) & 1) for i in range(3))))
        for a, b, c in product(weights, repeat=3):
            masses = [0] * 4
            for d, i, j, k in records:
                masses[d] += a[i] * b[j] * c[k]
            assert max(masses) <= 36**3
            tested += 1
    print(tested, "labelled row types and two-equation matrices")


def hostile():
    # One parity. Loss 000. Changed colors use sites 1,2.
    sides = ((1, 2, 3, 4), (1, 2, 3, 4), (1, 2))
    total = wrong = Q(0)
    for x in product(*sides):
        active = sum(1 << i for i, z in enumerate(x) if z in (1, 2))
        if active.bit_count() % 2:
            def mass(pivots):
                return prod(1 / (H[2] if pivots >> j & 1 else G[len(d)])
                            for j, d in enumerate(sides))

            wrong += mass(active)
            total += mass(basis((1, 1, 1), active))
    assert wrong == Q(97, 81) and total <= 1
    # The free-corner count fails for a nonlinear weight-two slice.
    assert sum(1 for x in range(8) if x.bit_count() == 2) * 2**2 > 2**3
    print("charging every change", wrong, "basis charge", total)


if __name__ == "__main__":
    tables()
    hostile()
    corners(4, 2)
    corners(3, 3)
    literal()
