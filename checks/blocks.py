"""Reconstruct both operation comparisons from the original labels.

Use python3 -BS blocks.py. Integer tests, exact small matrices and
rational powers decide the comparisons. Logs only format the output.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def half(i):
    return i // 4


def sign(x):
    return half(x[0]) ^ half(x[1])


def majority(s):
    return half(s[1])


def split(s):
    return half(s[0]) != half(s[-1])


def profile(s, x):
    match = sum(i in a for i, a in zip(x, s, strict=True))
    return ("M" if half(x[0]) == majority(s[0]) else "D") + str(match)


def loss_label(s, x):
    return tuple(tuple(i for i in a if i != j) for a, j in zip(s, x, strict=True))


def labels(bit):
    words = [s for s in combinations(range(8), 3) if split(s)]
    # Integer indicator sum and difference on the original sites.
    cells = [x for x in product(range(8), repeat=2) if sign(x) == bit]
    groups = defaultdict(list)
    sums = defaultdict(list)
    count = Counter()
    jump_sets = {}
    for s in product(words, repeat=2):
        five = majority(s[0]) ^ majority(s[1]) == bit
        h = 0
        for x in cells:
            kind = profile(s, x)
            if kind.endswith("2"):
                h += 1
                e = loss_label(s, x)
                assert jump_sets.setdefault(e, five) == five
                assert (sum(map(split, e)) != 1) == five
            if not five:
                continue
            count[kind] += 1
            delta = tuple(
                (tuple(i for i in a if i != j), -1 if j in a else j)
                for a, j in zip(s, x, strict=True)
            )
            xi = tuple(tuple(sorted((*a, j))) for a, j in zip(s, x, strict=True))
            groups[delta].append((s, x))
            sums[xi].append((s, x))
        assert h == (5 if five else 4)
    assert count == {k: 1152 * n for k, n in COUNTS.items()}
    return groups, sums


COUNTS = dict(M2=4, M1=8, M0=4, D2=1, D1=6, D0=9)
DIFF_SIZE = dict(M2=18, M1=3, M0=1, D2=16, D1=4, D0=1)
SUM_SIZE = dict(M2=1, M1=3, M0=9, D2=1, D1=2, D0=8)


def block_tag(rows, table):
    (k,) = set(profile(s, x) for s, x in rows)
    assert len(rows) == table[k]
    return k


def positive(rows):
    """Rational elimination, including a semidefinite boundary."""
    m = [list(row) for row in rows]
    for i in range(len(m)):
        if m[i][i] < 0:
            return False
        if not m[i][i]:
            if any(m[i][i:]):
                return False
            continue
        for j in range(i + 1, len(m)):
            for k in range(i + 1, len(m)):
                m[j][k] -= Q(m[i][j] * m[i][k], m[i][i])
    return True


def matmul(a, b):
    cols = tuple(zip(*b, strict=True))
    return tuple(
        tuple(sum(x * y for x, y in zip(row, col)) for col in cols) for row in a
    )


def shifted(a, scale, direction):
    return tuple(
        tuple(scale * (i == j) + direction * x for j, x in enumerate(row))
        for i, row in enumerate(a)
    )


@cache
def check_small(k, a, b, v, transposed):
    # a and b are the two tests multiplied by eight. v is the majority
    # comparison. The whole phase comparison is one on every such block.
    for data in (a, b, v):
        assert data == tuple(zip(*data, strict=True))
    assert not any(map(any, matmul(a, b)))
    if not transposed:
        for data, norm in ((a, 50), (b, 56), (v, 18)):
            assert positive(data) and positive(shifted(data, norm, -1))
        assert set(map(sum, a)) == {50 if k == "M2" else 0}
        assert set(map(sum, b)) == {56 if k == "D2" else 0}
        return
    for data in (a, b):
        assert positive(shifted(data, 8, 1)) and positive(shifted(data, 8, -1))
    # Orthogonal ranges and both bounds certify |a|+|b| <= 8 I.
    if k.startswith("M"):
        assert all(x == 1 for row in v for x in row)
    elif k != "D0":
        assert not any(map(any, v))
    else:
        assert set(map(sum, v)) == {4}
        assert all(v[i][i] == 0 for i in range(8))
        # V^3 = 16 V, trace(V^2) = 32 gives trace norm eight.
        sq = matmul(v, v)
        assert matmul(sq, v) == tuple(tuple(16 * x for x in row) for row in v)
        assert sum(sq[i][i] for i in range(8)) == 32
        # Fault: delete the impossible D1 block. Within this sum block
        # the row sum of the combined test rises above eight.
        changed = [[x + max(0, y) for x, y in zip(r, s)] for r, s in zip(a, b)]
        assert set(map(sum, changed)) == {10}


def difference_entry(k, x, y):
    distance = sum(i != j for i, j in zip(x, y))
    a = (8, 4, 2)[distance] if k == "M2" else 0
    b = (8, 5, 2)[distance] if k == "D2" else 0
    if k == "D1":
        b = 3 if x == y else -1
    return a, b, int(k.startswith("M"))


def check_blocks(bit):
    diff, summed = labels(bit)
    swapped = {}
    kinds = Counter()
    for pairs in diff.values():
        k = block_tag(pairs, DIFF_SIZE)
        kinds[k] += 1
        a, b, v = matrices = [[], [], []]
        for s, x in pairs:
            entries = []
            for t, y in pairs:
                values = difference_entry(k, x, y)
                entries.append(values)
                assert ((s, y), (t, x)) not in swapped
                swapped[(s, y), (t, x)] = values
            for block, row in zip(matrices, zip(*entries)):
                block.append(row)
        check_small(k, tuple(a), tuple(b), tuple(v), False)
    assert kinds["M2"] == 256 and kinds["D2"] == 72
    norm_v = norm_u = 0
    entries = len(swapped)
    for pairs in summed.values():
        k = block_tag(pairs, SUM_SIZE)
        a, b, v = matrices = [[], [], []]
        for p in pairs:
            row = [swapped.pop((p, q)) for q in pairs]
            for block, values in zip(matrices, zip(*row)):
                block.append(values)
        check_small(k, tuple(a), tuple(b), tuple(v), True)
        norm_u += len(pairs)
        if k.startswith("M") or k == "D0":
            norm_v += len(pairs)
    assert not swapped and (norm_u, norm_v) == (32 * 1152, 25 * 1152)
    print(
        "XOR",
        bit,
        "difference and sum blocks",
        len(diff),
        len(summed),
        "entries",
        entries,
        "norms per grid",
        norm_u // 1152,
        norm_v // 1152,
    )


# Independent draws in an auxiliary shape are used only to design a
# distribution over *distinct* codes. No off-support projector is omitted.
def shapes(u):
    if u == "M":
        e = ((0, 4), (0, 4))
        one = list(product((1, 2), repeat=2))
        yield Q(3, 7), e, one
        yield Q(4, 7), e, one + list(product((5, 6), repeat=2))
    else:
        e = ((4, 5), (4, 5))
        for p, r in [(Q(1, 14), 1), (Q(13, 14), 2)]:
            yield p, e, list(product(range(r), range(4)))


def grid(e, x):
    return tuple(tuple(sorted((*a, i))) for a, i in zip(e, x, strict=True))


P = {"M": Q(4, 5), "D": Q(1, 5)}
R = {"M": Q(28, 5), "D": Q(112, 15)}


def check_shapes():
    total = Counter()
    table = {}
    for u in P:
        probs = Counter()
        for w, e, cells in shapes(u):
            for x, y in product(cells, repeat=2):
                s = grid(e, x)
                assert all(map(split, s))
                assert loss_label(s, x) == e
                k = profile(s, y)
                assert (x == y) == k.endswith("2")
                probs[k] += w / len(cells) ** 2
        assert sum(probs.values()) == 1
        assert probs[u + "2"] == 1 / R[u]
        for k in COUNTS:
            total[k] += P[u] * R[u] * probs[k]
        table[u] = probs
    for k, n in COUNTS.items():
        assert total[k] <= Q(n, 5)
        assert (total[k] == Q(n, 5)) == (k != "D1")
    print("Profile probabilities", table)
    print("Profile load bounds", dict(total))


def check_without_replacement(n):
    # Sum the inclusion probabilities of the entire uniform subset family.
    # For each ambient word this is m/d, and for distinct words it is
    # m(m-1)/(d(d-1)). Symmetry is used only for the final orbit spreading.
    load = Counter()
    wrong = Counter()
    for t in product(P, repeat=n):
        mass = prod(P[u] for u in t)
        r = prod(R[u] for u in t)
        m = 1 + r // 2
        terms = []
        for shape in product(*(shapes(u) for u in t)):
            d = prod(len(cells) for _, _, cells in shape)
            w = prod(prob for prob, _, _ in shape)
            if d < m:
                continue
            w *= 1 - Q(1, d)
            assert Q(comb(d - 1, m - 1), comb(d, m)) == Q(m, d)
            if m > 1:
                assert Q(comb(d - 2, m - 2), comb(d, m)) == Q(m * (m - 1), d * (d - 1))
            counts = []
            for _, e, cells in shape:
                profiles = Counter(
                    profile(grid(e, x), y) for x, y in product(cells, repeat=2)
                )
                counts.append(profiles)
            terms.append((d, w, counts))
        normal = sum(w for d, w, _ in terms)
        assert normal >= Q(1, 2)
        for d, w, counts in terms:
            for j in product(*counts):
                pairs = prod(c[k] for c, k in zip(counts, j))
                physical = all(k.endswith("2") for k in j)
                if physical:
                    assert pairs == d
                mult = Q(1) if physical else Q(pairs * (m - 1), d * (d - 1))
                load[j] += mass * w * mult / normal
                # Deliberately sample the two hidden types equally.
                wrong[j] += Q(1, 2**n) * w * mult / normal
    size = 0
    for j in product(COUNTS, repeat=n):
        cap = prod(Q(COUNTS[k], 5) for k in j)
        assert 0 <= load[j] <= cap
        if all(k.endswith("2") for k in j):
            assert load[j] == cap
        size += 1
    assert wrong[("D2",) * n] > Q(1, 5**n)
    print(
        "Distinct code profiles at length",
        n,
        size,
        "wrong D-only ratio",
        wrong[("D2",) * n] * 5**n,
    )


def ln_interval(x):
    """Bound ln(x) after reducing each argument to [1, 2]."""
    if x > 2:
        return tuple(a + b for a, b in zip(ln_interval(x / 2), ln_interval(Q(2))))
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    lo = sum(2 * z**j / j for j in range(1, 44, 2))
    return lo, lo + 2 * z**45 / (45 * (1 - z * z))


def rates():
    pure = 8**4
    sep = pure * R["M"] ** 4 * R["D"]
    ppt = pure * Q(25, 4) ** 4 * 7
    assert sep < 18**6 < 3**16 < ppt < Q(64, 9) ** 9
    assert Q(4, 5) * Q(25, 4) + Q(1, 5) * 7 == Q(32, 5)
    # Prove the prefixes of both the rate and the coefficient.
    unit = ln_interval(Q(2))
    for value, pair, slope in [
        (sep, "2.76024129279", "0.51754524239"),
        (ppt, "2.82030885346", "0.52880791002"),
    ]:
        low, high = ln_interval(value)
        for divisor, prefix in [(9, pair), (48, slope)]:
            assert Q(prefix) < low / unit[1] / divisor
            assert high / unit[0] / divisor < Q(prefix) + Q(1, 10**11)
        print("Bits per pair and leading coefficient, truncated", pair, slope)


if __name__ == "__main__":
    for first in (0, 1):
        check_blocks(first)
    check_shapes()
    for length in (1, 2, 3):
        check_without_replacement(length)
    rates()
