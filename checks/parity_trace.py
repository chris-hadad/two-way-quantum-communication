"""Exact PPT comparison after the announced signed swap. Standard library only."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import log2

if not __debug__:
    raise SystemExit(
        "Verification requires assertions. Use Python without -O or PYTHONOPTIMIZE."
    )

sites = tuple(range(8))
triples = list(combinations(sites, 3))
losses = list(combinations(sites, 2))
matching = tuple(zip(sites[::2], sites[1::2]))


def matchings(rest):
    if not rest:
        yield ()
    else:
        for k in range(1, len(rest)):
            for tail in matchings(rest[1:k] + rest[k + 1 :]):
                yield ((rest[0], rest[k]),) + tail


def hadamard(subset, pairs, signs):
    """Yield output words, numerator, and power of sqrt(2) in denominator."""
    local = []
    power = 0
    for eps, (i, j) in zip(signs, pairs):
        left, right = i in subset, j in subset
        if left and right:
            local.append([("d", 1)])
        elif left or right:
            local.append([("+", 1 if left else eps), ("-", 1 if left else -eps)])
            power += 1
        else:
            local.append([("0", 1)])
    for choice in product(*local):
        sign = 1
        for _, s in choice:
            sign *= s
        yield "".join(c for c, _ in choice), sign, power


def balanced(word):
    return abs(word.count("+") - word.count("-")) == 1


def instrument():
    # Accumulate every matrix entry of 8 P_X in the incoming site basis.
    total = Counter()
    num_x = 0
    for pairs in matchings(sites):
        for signs in product((1, -1), repeat=4):
            num_x += 1
            rows = defaultdict(list)
            for t in triples:
                for w, s, h in hadamard(t, pairs, signs):
                    if balanced(w):
                        rows[w].append((t, s, h))
            assert len(rows) == 48
            for row in rows.values():
                for (t, a, h), (u, b, k) in product(row, repeat=2):
                    assert h == k
                    total[t, u] += a * b * (8 >> h)
    assert num_x == 1680
    assert all(
        7 * total[t, u] == 8 * 6 * num_x * (t == u)
        for t, u in product(triples, repeat=2)
    )
    zs = list(combinations(sites, 4))
    assert len(zs) == 70
    assert all(sum(0 < len(set(t) & set(z)) < 3 for z in zs) == 60 for t in triples)
    assert 7**2 * 6 * 60 == 6**2 * 7 * len(zs)
    print("Instrument averages checked on 56 inputs, 1680 X and 70 Z choices.")


def physical(xaxis):
    """Apply the single-survivor Kraus map before combining the axes.

    A site triple t and survivor i determine the unique physical loss pair.
    All physical triples have unit amplitude with the common scalar removed.
    In the X case transform all three legs and rephase their minus coordinates.
    The integers are coefficients in units of 1/8. No rounding.
    """

    def transform(subset):
        if xaxis:
            yield from hadamard(subset, matching, (1, 1, 1, 1))
        else:
            yield "".join("+" if j in subset else "0" for j in sites), 1, 0

    c = Counter()
    for t in triples:
        for i in t:
            ell = tuple(j for j in t if j != i)
            for (a, sa, ha), (b, sb, hb), (e, se, he) in product(
                transform(t), transform((i,)), transform(ell)
            ):
                power = ha + hb + he
                assert power % 2 == 0 and power <= 6
                c[a, b, e] += sa * sb * se * (8 >> (power // 2))
    nonzero = {k: v for k, v in c.items() if v}
    for a, b, e in nonzero:
        phase = (-a.count("-") + b.count("-") + e.count("-")) % 4
        assert phase in (0, 2)
        nonzero[a, b, e] *= 1 - phase
    assert len(nonzero) == 168 and set(nonzero.values()) == {8}
    assert list(Counter(e for a, b, e in nonzero).values()).count(6) == 28
    return nonzero


def charge(word):
    labels = {"0": (0, 0), "+": (1, 0), "-": (1, 1), "d": (2, 0)}
    return tuple(labels[c] for c in word)


def combine(a, b, direction):
    return tuple(
        (u + direction * v, p ^ q) for (u, p), (v, q) in zip(charge(a), charge(b))
    )


def blocks(values):
    result = defaultdict(set)
    for key, value in values.items():
        result[value].add(key)
    return {frozenset(v) for v in result.values()}


def edges(partition):
    # Unit matrix entries on and only on the Cartesian squares of the blocks.
    return {(u, v) for block in partition for u, v in product(block, repeat=2)}


def axis(xaxis):
    coeff = physical(xaxis)
    ok = balanced if xaxis else lambda a: 0 < a[:4].count("+") < 3
    A = {a for a, b, e in coeff if ok(a)}
    B = {b for a, b, e in coeff}
    assert (len(A), len(B)) == (48, 8)
    sign = {b: (1 if ("+" in (b if xaxis else b[:4])) else -1) for b in B}
    raw = {(a, b): charge(e) for a, b, e in coeff if ok(a)}
    assert len(raw) == 144 and len(set(raw.values())) == 28
    diff = {(a, b): combine(a, b, -1) for a, b in product(A, B)}
    assert {key: e for key, e in diff.items() if e in set(raw.values())} == raw

    # The omitted rows are singleton blocks in both partitions. This test
    # names those rows using physical occupation and sign, not spectral data.
    omitted = set()
    if xaxis:
        for a, b in diff:
            j = next(i for i, letter in enumerate(b) if letter != "0")
            if "d" not in a and a.count(b[j]) == 2 and a[j] in "+-" and a[j] != b[j]:
                omitted.add((a, b))
    assert len(omitted) == (24 if xaxis else 0)
    assert omitted.isdisjoint(raw)
    sums = {key: combine(*key, 1) for key in diff}
    for part in (diff, sums):
        counts = Counter(part.values())
        assert all(counts[part[row]] == 1 for row in omitted)
    candidate = {key: e for key, e in diff.items() if key not in omitted}
    k_blocks = blocks(raw)
    q_blocks = blocks(candidate)
    assert k_blocks.issubset(q_blocks)  # Q - K is a sum of positive blocks.
    transposed = {((a, d), (c, b)) for (a, b), (c, d) in edges(q_blocks)}
    assert transposed == edges(blocks({key: sums[key] for key in candidate}))
    print(
        "X" if xaxis else "Z",
        "tr K",
        len(raw),
        "tr Q",
        len(candidate),
        "Q blocks",
        len(q_blocks),
        "partial transpose entries",
        len(transposed),
    )
    counts = [Counter(sign[b] for a, b in rows) for rows in (raw, candidate)]
    half = 180 if xaxis else 192
    assert counts == [{1: 72, -1: 72}, {1: half, -1: half}]
    return counts


def main():
    instrument()
    x, z = axis(True), axis(False)
    for parity in (1, -1):
        traces = [sum(cx[s] * cz[parity * s] for s in (1, -1)) for cx, cz in zip(x, z)]
        assert traces == [10368, 69120]
        assert 3 * traces[1] == 20 * traces[0]
        print("parity", parity, "physical and comparison traces", traces)
    assert 20**3 < 18**2 * 3**3
    assert 20**9 < 3**25
    print("PPT bound in ebits per pair", log2(20 / 3))
    print("upper and benchmark coefficients", 3 / 16 * log2(20 / 3), log2(3) / 3)


if __name__ == "__main__":
    main()
