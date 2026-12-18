"""Literal four-role words and exact adverse controls for folded fees."""

from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from itertools import permutations, product
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Require assertions.")

V = run_path(str(Path(__file__).resolve().parent / "verify.py"))


def relabel():
    # Normalize each column by bit zero of its permuted four-role string.
    seen = set()
    for p in permutations(range(4)):
        changed = []
        for h in (3, 5, 6):
            word = 2 * h
            bits = [(word >> i) & 1 for i in p]
            changed.append(
                sum((b ^ bits[0]) << (k - 1) for k, b in enumerate(bits) if k)
            )
        assert sorted(changed) == [3, 5, 6]
        seen.add(tuple(changed))
    assert len(seen) == 6


def check_words(split, fee):
    r, a, b = split
    n, d = sum(split), a + b
    detailed = len(next(iter(fee))) == 3
    origins = [0] * 4
    for k, h in enumerate([3] * r + [5] * a + [6] * b):
        for role in range(4):
            origins[role] |= (((2 * h) >> role) & 1) << k
    full = Counter()
    by_pair = Counter()
    frequencies = Counter()
    marked_flows = Counter()
    classes = Counter()
    incoming = Counter()
    detailed_pairs = Counter()
    paid = 0
    mask = (1 << r) - 1
    for o in range(1 << n):
        counts = []
        triples = []
        for center in origins:
            x = o ^ center
            t = (x & mask).bit_count()
            j = (x >> r).bit_count()
            frequencies[t, j] += 1
            if j:
                marked_flows[t, j - 1] += j
            counts.append((t, j))
            u = ((x >> r) & ((1 << a) - 1)).bit_count()
            v = (x >> (r + a)).bit_count()
            triples.append((t, u, v))
            classes[t, u, v] += 1
            if u:
                incoming[t, u - 1, v, 1] += u
            if v:
                incoming[t, u, v - 1, 2] += v
        keys = []
        for i, k in ((0, 3), (2, 1)):
            t, j = counts[i]
            u, h = counts[k]
            assert t == u and j + h == d
            keys.append((t, min(j, h)))
            m = triples[i][1:]
            p = triples[k][1:]
            assert m[0] + p[0] == a and m[1] + p[1] == b
            detailed_pairs[min(m, p, key=lambda z: (sum(z), z))] += 1
        assert keys[0][0] + keys[1][0] == r
        full[tuple(keys)] += 1
        by_pair[keys[0][1], keys[1][1]] += 1
        if detailed:
            assert all(V["orbit"](split, *x) == min(triples) for x in triples)
            paid += fee[min(triples)]
        else:
            paid += max(fee[x] for x in keys)
    for (t, j), count in frequencies.items():
        assert count == 4 * comb(r, t) * comb(d, j)
        assert count * (d - j) == marked_flows[t, j]
    assert len(frequencies) == (r + 1) * (d + 1)
    grouped = Counter()
    for i, k, m in V["orientations"](split):
        grouped[i, k] += m
    assert full == grouped
    assert all(m == full[j, i] for (i, j), m in full.items())
    if detailed:
        assert paid == sum(
            comb(r, t) * comb(a, i) * comb(b, j) * fee[V["orbit"](split, t, i, j)]
            for t, i, j in product(range(r + 1), range(a + 1), range(b + 1))
        )
    else:
        assert paid == V["payment"](split, fee)
    for (t, u, v), count in classes.items():
        assert count == 4 * comb(r, t) * comb(a, u) * comb(b, v)
        assert count * (a - u) == incoming[t, u, v, 1]
        assert count * (b - v) == incoming[t, u, v, 2]
    assert detailed_pairs == {x: mult * (2 << r) for x, y, mult in V["pairs"]((a, b))}
    assert Counter(
        {
            j: sum(amt for (i, h), amt in by_pair.items() if i == j)
            for j in range(d // 2 + 1)
        }
    ) == {x[0]: mult * (1 << r) for x, y, mult in V["pairs"]((d,))}
    return len(full)


def adverse():
    # At 11+1+1 choose t=7,u=v=0. For uniform crossing inputs the
    # first pair includes rank seven, and the second has rank five twice.
    fee = {(t, j): int((t, j) == (7, 0)) for t in range(12) for j in range(2)}
    assert ((7, 0), (4, 1), comb(11, 7)) in set(V["orientations"]((11, 1, 1)))
    assert V["payment"]((11, 1, 1), fee) == 2 * comb(11, 7) * 2
    # d(v)=lambda(v-1)-log v, strictly decreasing for v<1.
    v = F(4, 5) ** 13
    high = v * F(3, 2) ** 7
    low = v * F(3, 2) ** 5
    assert F(93, 100) < high < 1 and 0 < low < F(42, 100)
    # log(1/h) <= 1/h-1. The other direction uses the first term
    # of twice the odd series for log(1/l).
    assert 1 / high - 1 < F(1, 10)
    assert F(96, 100) * (low - 1) + 2 * (1 - low) / (1 + low) > F(15, 100)
    # Paying only the smaller fee or their average undercharges this word.
    assert max(0, 1) > F(1, 2) > min(0, 1)


def regression():
    # Zero the third block to recover the old common-fee calculation.
    data, _, _ = V["previous"]["read"](132)
    expected = V["previous"]["verify"](data, 32)
    old = {(t, j): w for t, j, w in data[5]}
    data[5] = [[t, j, old[min(t, 11 - t), j]] for t in range(12) for j in range(2)]
    assert V["verify"](data, 32, (11, 2, 0)) == expected
    data[5] = [[t, j, 0, w] for (t, j), w in old.items()]
    data[8] = [[t, j, 0, 1, *z] for t, j, *z in data[8]]
    data[9] = [[t, j, 0, *z] for t, j, *z in data[9]]
    assert V["verify"](data, 32, (11, 2, 0)) == expected


def damaged(prices):
    def reject(func):
        try:
            func()
        except (AssertionError, KeyError, ValueError):
            return
        raise AssertionError("Damaged input passed")

    path = V["here"] / "prices.json"
    reject(lambda: V["parse"]("prices.json", path.read_bytes()[:-1]))
    for case in range(5):
        split = (8, 4, 1)
        data = deepcopy(prices[split][1])
        if case == 0:
            data[5].pop()
        if case == 1:
            data[8][0][3] = 0
        if case == 2:
            data[9].pop()
        if case == 3:
            data[6][0][-1] = -1
        if case == 4:
            data[7][0][-1] += 1
        reject(lambda: V["verify"](data, 8, split))
    assert V["read"]() == prices


def contrasts(prices):
    for split, (G, data) in V["read"]("merged.json").items():
        assert prices[split][0] == G and data[6:8] == prices[split][1][6:8]
        value = V["verify"](data, G, split)
        print("Merged", split, "G", G, "trillionths", value * 10**12 // 1, flush=True)
        assert value < 13 * F(780, 10**6)


if __name__ == "__main__":
    relabel()
    adverse()
    regression()
    prices = V["read"]()
    damaged(prices)
    for split, (G, data) in prices.items():
        check_words(split, {tuple(z[:-1]): z[-1] for z in data[5]})
    print(
        "24 permutations, fee-sign control, two-block regression, 6 bad inputs and",
        len(prices) * 2**13,
        "orientations",
        flush=True,
    )
    contrasts(prices)
