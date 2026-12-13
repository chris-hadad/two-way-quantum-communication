"""Original-site tests for the list bound and the linear syndrome calculation."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import log2

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def history(bit):
    triples = [s for s in combinations(range(8), 3) if s[0] < 4 <= s[-1]]
    cells = [x for x in product(range(8), repeat=2) if (x[0] ^ x[1]) >> 2 == bit]
    diffs = defaultdict(list)
    sums = defaultdict(list)
    counts = Counter()
    for s in product(triples, repeat=2):
        h = s[0][1] >> 2
        if (s[1][1] >> 2) ^ h != bit:
            continue
        for x in cells:
            terms = tuple((*a, b) for a, b in zip(s, x))
            pos = tuple(tuple(sorted(v)) for v in terms)
            neg = tuple(
                tuple(int(i in a) - int(i == b) for i in range(8)) for a, b in zip(s, x)
            )
            same = h == x[0] >> 2
            good = all(b in a for a, b in zip(s, x))
            counts[h, same, good] += 1
            diffs[neg].append((s, x, same, good))
            sums[pos].append((s, x, same))
    assert sum(counts.values()) == 32 * 1152
    for h in range(2):
        assert [counts[h, same, True] for same in (True, False)] == [2304, 576]
    crossed = {}
    actual = Counter()
    for block in diffs.values():
        (kind,) = {(same, good) for _, _, same, good in block}
        if kind[1]:
            actual[len(block)] += 1
            assert len(block) == (18 if kind[0] else 16)
        for s, x, same, good in block:
            row = Counter()
            for t, y, _, _ in block:
                key = (s, y, t, x)
                assert key not in crossed
                crossed[key] = same
                if same and good:
                    flip = (x[0] ^ y[0]) >> 2
                    row[flip] += 1 if flip else 4 >> sum(i != j for i, j in zip(x, y))
            if same and good:
                assert row == {0: 16, 1: 9}
    assert actual == {18: 256, 16: 72}
    prices = Counter()
    for block in sums.values():
        (same,) = {same for _, _, same in block}
        for s, x, _ in block:
            h = s[0][1] >> 2
            for t, y, _ in block:
                # The transposed V and U-V partition each all-ones sum block.
                change = h != t[0][1] >> 2
                observed = crossed.pop((s, x, t, y))
                assert observed == (same or change)
            if same:
                prices[h, "within"] += 1
            else:
                prices[h, "D"] += 1
                distinct = all(b not in a for a, b in zip(s, x))
                if distinct:
                    # Off-diagonal four-by-four blocks of ones give two J4's in abs(V).
                    assert Counter(t[0][1] >> 2 for t, _, _ in block) == {0: 4, 1: 4}
                    prices[h, "across"] += 1
                else:
                    assert all(t[0][1] >> 2 == h for t, _, _ in block)
    assert not crossed
    for h in range(2):
        assert [prices[h, k] for k in ("within", "across", "D")] == [9216, 5184, 9216]
    print("XOR", bit, "rows", sum(counts.values()), "mixed and singleton losses", actual)


def trace_check():
    # Trace either member of one site pair, or one member on each of two.
    for dims in (1, 2):
        for choices in product(range(2), repeat=dims):
            full = Counter()
            restricted = Counter()
            for sites in product(range(4), repeat=2 * dims):
                pairs = [sites[2 * i : 2 * i + 2] for i in range(dims)]
                for right in product(*(set((p, p[::-1])) for p in pairs)):
                    terms = list(zip(pairs, right, choices))
                    if all(a[c] == b[c] for a, b, c in terms):
                        rest = tuple((a[1 - c], b[1 - c]) for a, b, c in terms)
                        full[rest] += 1
                        if all(a != b for a, b in pairs):
                            restricted[rest] += 1
            assert len(full) == 4**dims
            assert all(all(i == j for i, j in k) for k in full)
            assert set(full.values()) == {4**dims}
            assert set(full) == set(restricted) and set(restricted.values()) == {3**dims}
    # Allowing both parties to inspect all sites invalidates both replacements.
    flags = Counter()
    for i, j, r, s in product(range(4), repeat=4):
        report = (i == r, j == s)
        flags[report, "A"] += int(i != r and j != s)
        flags[report, "B"] += 1
    equal, missed = (True, True), (False, False)
    assert flags[equal, "A"] < Q(9, 16) * flags[equal, "B"]
    assert flags[missed, "A"] > Q(3, 4) * flags[missed, "B"]
    print("Traces over one member per coordinate give 3/4 and 9/16")


def subspaces(n):
    """All binary subspaces, generating by adjoining one vector at a time."""
    layer = {frozenset([0])}
    while layer:
        yield from sorted(layer, key=sorted)
        layer = {
            c | {x ^ y for y in c}
            for c in layer
            for x in range(1 << n)
            if x not in c
        }


def entropy(weights):
    return -sum(float(q) * log2(float(q)) for q in weights if q)


def coding(n):
    words = range(1 << n)
    z = Q(9, 16)
    noise = [Q(4 ** (n - x.bit_count()), 5**n) for x in words]
    erasure = entropy([Q(1, 5), Q(4, 5)])
    mass = [erasure ** x.bit_count() * (1 - erasure) ** (n - x.bit_count()) for x in words]
    count = 0
    for c in subspaces(n):
        count += 1
        w = sum(z ** x.bit_count() for x in c)
        residual = 0.0
        classes = defaultdict(int)
        for d in words:
            classes[min(d ^ x for x in c)] += noise[d]
            restricted = [x for x in c if not x & d]
            residual += mass[d] * log2(sum((x & d) == x for x in c))
            # A nontrivial translate, checked as an array rather than a dimension.
            a = [x ^ (d >> 1) for x in restricted]
            expected = sum(z ** x.bit_count() for x in restricted)
            assert sum(z ** (x ^ a[0]).bit_count() for x in a) == expected <= w
            if n <= 4:
                assert all(sum(z ** (x ^ y).bit_count() for x in a) == expected for y in a)
        assert sum(classes.values()) == 1
        assert log2(float(w)) <= residual + 1e-11
        assert residual <= n * erasure - entropy(classes.values()) + 1e-11
    assert count == (1, 2, 5, 16, 67, 374)[n]
    print("Length", n, "linear codes", count)


def rates():
    assert Q(25, 16) ** 5 < Q(5**5, 4**4)
    factors = [Q(5**4 * 80, 9), Q(28, 5) ** 4 * Q(112, 15)]
    assert 2**12 < factors[0] < factors[1]
    for factor, margin in zip(factors, [18393, 10344]):
        # 0.18393 and 0.10344 extra list bits per five hits, checked by integer powers.
        ratio = Q(3**16, 8**4) / factor
        assert ratio**20000 > 2**margin
        y = (12 + log2(float(factor))) / 9
        print("List size one, bits per pair and slope", y, 3 * y / 16)
    # A two-position parity check is exact on the all-mixed orientation code.
    assert 4**2 * (1 + Q(9, 16) ** 2) == Q(337, 16)
    assert Q(337, 16) < Q(25, 4) ** 2
    # On a mixed and a singleton position the shortened code has dimension zero.
    assert not [x for x in (0, 3) if x and not x & 1]


if __name__ == "__main__":
    for bit in (0, 1):
        history(bit)
    trace_check()
    for size in range(1, 6):
        coding(size)
    rates()
