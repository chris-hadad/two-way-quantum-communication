"""Exact profile budgets and explicit separable/PPT instruments on damping sectors."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def subsets(n, q):
    return [frozenset(x) for x in combinations(range(n), q)]


def families(n, k, q):
    """Return the auxiliary law, before dropping short lists."""
    c, h = k - q, n - k
    for a in range(q + 1) if c else [q]:
        d = comb(h + a, a)
        p = Q(d * (comb(k - a - 1, q - a) if c else 1), comb(n, q))
        yield a, d, p


def profiles(blocks):
    """Simultaneously charge every nonphysical profile on a product."""
    ratio = prod(Q(comb(n, q), comb(k, q)) for n, k, q in blocks)
    m = 1 + int(ratio // 2)
    full, used = Counter(), Counter()
    norm = weight = 0
    for sample in product(*(families(*b) for b in blocks)):
        a, size, ps = zip(*sample)
        d, p = prod(size), prod(ps)
        norm += p
        h = tuple(n - k for n, k, _ in blocks)
        if d >= m:
            weight += p * Q(d - 1, d)
        for j in product(*(range(min(s, t) + 1) for s, t in zip(a, h))):
            count = prod(comb(s, i) * comb(t, i) for s, t, i in zip(a, h, j))
            full[j] += p * Q(count, d)
            if d >= m and any(j):
                used[j] += p * Q(d - 1, d) * Q((m - 1) * count, d - 1)
    assert norm == sum(full.values()) == 1
    assert ratio / 2 < m <= ratio
    assert weight * ratio >= m - 1
    for j in product(*(range(min(q, n - k) + 1) for n, k, q in blocks)):
        expected = prod(
            Q(comb(k, q - i) * comb(n - k, i), comb(n, q))
            for (n, k, q), i in zip(blocks, j)
        )
        assert full[j] == expected
        if any(j):
            assert used[j] <= ratio * expected * weight
        else:
            assert expected * ratio == 1
    if m > 1:
        assert weight > 0 and sum(used.values()) == weight * (m - 1)
    return m


def enumerate_codes(n, k, q):
    """Actually enumerate all retained subcodes and all site permutations."""
    a_basis, b_basis = subsets(n, k), subsets(n, q)
    z = len(a_basis) * comb(k, q)
    m = profiles([(n, k, q)])
    assert m >= 2
    ambient = [(a, d, p * Q(d - 1, d)) for a, d, p in families(n, k, q) if d >= m]
    w = sum(p for _, _, p in ambient)
    load = Counter()
    outcomes = 0
    loss = frozenset(range(k - q))
    for a, d, p in ambient:
        core = frozenset(range(k - q, k - a))
        words = [y for y in b_basis if not y & loss and y >= core]
        assert len(words) == d
        scale2 = z * p / (w * m * factorial(n) * comb(d, m))
        for code in combinations(words, m):
            for g in permutations(range(n)):
                e = frozenset(g[i] for i in loss)
                cells = [frozenset(g[i] for i in y) for y in code]
                paths = []
                for i, x in enumerate(cells):
                    s = e | x
                    for j, y in enumerate(cells):
                        load[s, y] += scale2
                        if y <= s:
                            paths.append((i, j, s - y))
                assert paths == [(i, i, e) for i in range(m)]
                outcomes += 1
    zero = 0
    for s, y in product(a_basis, b_basis):
        remainder = 1 - load[s, y]
        assert 0 <= remainder <= 1
        if y <= s:
            assert remainder == 0
        elif remainder:
            zero += 1
    print("Explicit SEP", (n, k, q), "rank", m, "leaves", outcomes, "residual", zero)
    return zero


def ppt(n, k, q):
    # Form every nonzero test entry from actual loss histories. Transpose
    # the receiver indices, then check row sums even on impossible inputs.
    c = k - q
    ratio = Q(comb(n, q), comb(k, q))
    occupied, surviving = subsets(n, k), subsets(n, q)
    fibers = defaultdict(list)
    for s, x in product(occupied, surviving):
        if x <= s:
            fibers[s - x].append((s, x))
    rows, transposed, support = Counter(), Counter(), set()
    for entries in fibers.values():
        for (s, x), (t, y) in product(entries, repeat=2):
            j = len(y - x)
            f = 1 / (ratio * comb(c + j, j))
            rows[s, x] += f
            transposed[s, y] += f
            support.add(((s, y), (t, x)))
    assert len(rows) == len(occupied) * comb(k, q)
    assert set(rows.values()) == {1}
    assert len(transposed) == len(occupied) * len(surviving)
    assert set(transposed.values()) == {1 / ratio}
    assert all((b, a) in support for a, b in support)
    return len(transposed)


def paired():
    # The three size-seven/eight shapes. Independent swaps of the axes
    # are averaged before comparing all four mismatch orbit masses.
    shapes = ((Q(5, 9), 3, 3, 7), (Q(3, 9), 2, 4, 7), (Q(1, 9), 2, 4, 8))
    used = Counter()
    for weight, r, c, size in shapes:
        edges = list(product(range(r), range(c)))[:size]
        for x, y in product(edges, repeat=2):
            row = ({x[0], 6, 7}, {x[1], 6, 7})
            mismatch = tuple(int(i not in s) for s, i in zip(row, y))
            used[mismatch] += weight / (2 * size)
            used[mismatch[::-1]] += weight / (2 * size)
            if not any(mismatch):
                assert x == y
    assert used == {(0, 0): 1, (1, 0): Q(5, 3), (0, 1): Q(5, 3), (1, 1): Q(25, 9)}
    assert 7**8 * 8 > 3**16 > 18**6
    print("Paired (8,3,1) SEP", "all", sum(used.values()) * 28224, "physical", 28224)


def main():
    count = 0
    for n in range(1, 26):
        for k in range(n + 1):
            for q in range(k + 1):
                profiles([(n, k, q)])
                count += 1
    print("Exact lists", count)
    for blocks in [
        [(8, 3, 1)] * 2,
        [(5, 2, 1)] * 3,
        [(10, 6, 4)],
        [(3, 2, 1), (4, 3, 1), (8, 3, 2), (6, 3, 0), (5, 2, 2)],
    ]:
        print("Guaranteed SEP rank", blocks, profiles(blocks))
    assert enumerate_codes(5, 3, 2) > 0
    enumerate_codes(4, 2, 1)
    # A uniform random size-two code on the four possible survivor
    # words of two (3,2,1) copies overspends the double mismatch.
    words = list(product((0, 1), repeat=2))
    rate = Q(
        sum(all(i != j for i, j in zip(x, y)) for x, y in combinations(words, 2)), 6
    )
    assert rate / Q(1, 4) == Q(4, 3) > 1
    print("Rejected uniform-code load", rate / Q(1, 4))
    total = sum(
        ppt(n, k, q) for n in range(1, 8) for k in range(n + 1) for q in range(k + 1)
    )
    print("PPT rows including off support", total)
    paired()


if __name__ == "__main__":
    main()
