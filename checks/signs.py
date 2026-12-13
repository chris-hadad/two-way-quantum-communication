"""Exact original-coordinate checks for the two restrictions on a PPT test."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product

from blocks import (
    DIFF_SIZE,
    SUM_SIZE,
    block_tag,
    labels,
    majority,
    positive,
    shifted,
    sign,
    split,
)

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def value(k, x, y):
    # Endpoint tests in units of 1/180. Between them use convexity.
    d = sum(i != j for i, j in zip(x, y))
    if k == "M2":
        if x[0] // 4 != y[0] // 4:
            left, right = 0, 32
        else:
            left = right = 180 >> d
    elif k == "D2":
        left, right = 180, (180, 116, 52)[d]
    else:
        left = right = 0
    w = {"D2": (3, 0, 1)[d], "D1": int(d > 0)}.get(k, 1)
    # For unit overlap, use u=4/19 in units of 1/76.
    exact = {180: 76, 90: 38, 45: 19, 32: 16, 116: 44, 52: 12, 0: 0}[right]
    return left, right, exact, w


@cache
def before(k, lft, rgt, exact, w):
    for a, rm, rd in [(lft, 720, 2880), (rgt, 1008, 1344), (exact, 448, 448)]:
        assert all(x >= 0 for row in a for x in row)
        assert a == tuple(zip(*a))
        assert positive(a)
        val = rm if k == "M2" else rd if k == "D2" else 0
        assert set(map(sum, a)) == {val}
        assert positive(shifted(a, val, -1))
    assert w == tuple(zip(*w))
    if k == "D2":
        assert positive(tuple(tuple(4 * x - 3 for x in r) for r in w))
    elif k == "D1":
        assert not positive(w)
    else:
        assert all(x == 1 for r in w for x in r)


def five(bit):
    differences, sums = labels(bit)
    matrix = {}
    for pairs in differences.values():
        k = block_tag(pairs, DIFF_SIZE)
        blocks = [[], [], [], []]
        for s, x in pairs:
            row = []
            for t, y in pairs:
                item = value(k, x, y)
                row.append(item)
                assert ((s, y), (t, x)) not in matrix
                matrix[(s, y), (t, x)] = item
            for a, r in zip(blocks, zip(*row)):
                a.append(r)
        before(k, *map(tuple, blocks))
    trace = 0
    for group in sums.values():
        k = block_tag(group, SUM_SIZE)
        for p in group:
            left, right, exact, w = zip(*(matrix.pop((p, q)) for q in group))
            assert sum(left) <= 180 and sum(right) <= 180 and sum(exact) <= 76
            target = {"D2": 3, "D1": 0}.get(k, 1)
            assert set(w) == {target}
            trace += target
    assert not matrix and trace == 28 * 1152
    print("XOR", bit, "five-hit trace per grid", trace // 1152)


@cache
def check_four(m):
    assert positive(m) and positive(shifted(m, 16, -1))
    assert set(map(sum, m)) == {16}


def four(bit):
    triples = [s for s in combinations(range(8), 3) if split(s)]
    fibers = defaultdict(list)
    cells = [x for x in product(range(8), repeat=2) if sign(x) == bit]
    for s in product(triples, repeat=2):
        if majority(s[0]) ^ majority(s[1]) == bit:
            continue
        for x in product(*s):
            if sign(x) == bit:
                e = tuple(tuple(t for t in a if t != i) for a, i in zip(s, x))
                fibers[e].append((s, x))
    rows = Counter()
    for e, family in fibers.items():
        (axis,) = (i for i, pair in enumerate(e) if split(pair))
        assert len(family) == 12
        m = []
        for s, x in family:
            row = []
            for t, y in family:
                coeff = 1 + int(x[axis] == y[axis])
                row.append(coeff)
                assert y in cells
                rows[s, y] += coeff
            m.append(tuple(row))
        check_four(tuple(m))
    assert len(rows) == 1152 * 32 and set(rows.values()) == {2}
    print("XOR", bit, "four-hit loss blocks", len(fibers), "transpose rows", len(rows))


def control():
    # Alice tests a constant local vector, Bob the alternating one.
    terms = defaultdict(int)
    potential = 0
    for i, j, k, h in product(range(2), repeat=4):
        key = (
            i if i != k else None,
            j if j != h else None,
            k if i != k else None,
            h if j != h else None,
        )
        if i == k and j == h:
            potential += (-1) ** (k + h)
        else:
            terms[key] += (-1) ** (k + h)
    one = two = 0
    for key, v in terms.items():
        if key.count(None) == 2:
            one += v * v - 2  # J - I on the two selected positions
        else:
            two += v * v
    assert (one, two, potential) == (-8, 4, 0)
    print(
        "Local signed control outside",
        Q(one + two, 16),
        "physical amplitude",
        potential,
    )


def pressure():
    # Test several interior optimizers, the zero-derivative identity
    # in the decoder parameter and the two coefficient endpoints.
    for u in (Q(0), Q(1, 20), Q(1, 10), Q(8, 45)):
        rm, rd = 4 + 9 * u, 16 - 48 * u
        assert 4 * rm + Q(3, 4) * rd == 28
        assert Q(4, 3) <= rd / rm <= 4
        assert 4 * 9 - 48 * Q(3, 4) == 0
    for b in (Q(3, 4), Q(4, 5), Q(9, 10), Q(1)):
        assert 4 * (1 - b) * 28 + (4 * b - 3) * 32 == 16 * (1 + b)
    assert 8**4 * Q(28, 5) ** 4 * Q(112, 15) < 18**6 < 3**16 < 43750000
    assert 43750000 < 8**4 * Q(32, 5) ** 5
    assert Q(28) / (4 + Q(3, 4)) == Q(112, 19)
    assert 5 < Q(448, 76) < 6 < Q(25, 4) < 7
    u = Q(5, 24)
    assert Q(8, 45) < u < Q(4, 19)
    assert 4 + 9 * u == Q(47, 8) and 16 - 48 * u == 6
    assert (4 + 4 * Q(47, 48) + 1) / 9 == (4 + Q(28, 6) + Q(1, 4)) / 9 == Q(107, 108)
    assert (4 + 4 * Q(4, 6) + 1) / 9 == Q(23, 27)
    print("Rate signs and tilted trace identities pass")


if __name__ == "__main__":
    for bit in range(2):
        five(bit)
        four(bit)
    control()
    pressure()
