"""Count exposed proper-group transcripts at equality. Run python3 -BS transcripts.py."""

from itertools import permutations

from tetracode import (
    C,
    D,
    F,
    AXES,
    Counter,
    combinations,
    code,
    cut,
    decoder,
    defaultdict,
    directions,
    disjoint,
    lg,
    offset,
    orientations,
    product,
    third,
    verify_code,
)


def equivariance():
    # No assumption of site-name symmetry. This enumeration is on colors.
    for perm in permutations(AXES):
        assert any(
            {tuple(a[p] * t % 3 for p, t in zip(perm, signs)) for a in code}
            == set(code)
            for signs in product((1, 2), repeat=4)
        )


def subsets(items):
    for k in range(1, len(items) + 1):
        yield from combinations(items, k)


def right_supports(left):
    """Necessary support test at equality. Discard a branch on the first conflict."""
    right = tuple(product(C, repeat=4 - len(left[0])))
    columns = {}
    for v in right:
        active = []
        for x in left:
            u = x + v
            if u in decoder:
                j, a = decoder[u]
                active.append((j, a, u[j]))
        columns[v] = active

    def extend(i, used, selected):
        if i == len(right):
            if used and all(
                any(used.get(b) == (j, mask) for b in directions[a, j])
                for a, (j, mask) in used.items()
            ):
                yield selected
            return
        yield from extend(i + 1, used, selected)
        v = right[i]
        row = used.copy()
        for j, a, t in columns[v]:
            k, bits = row.get(a, (j, 0))
            if k != j:
                return
            row[a] = (j, bits | (1 << t))
        yield from extend(i + 1, row, selected + (v,))

    yield from extend(0, {}, ())


def lower_bound():
    equivariance()
    # No rectangle here is entirely off support once both rows of the
    # first block are different, as a codeword is fixed by two coordinates.
    pairs = tuple(product(C, repeat=2))
    boxes = [(left, right) for left in subsets(pairs) for right in right_supports(left)]
    assert len(boxes) == len({u for u, v in boxes}) == len({v for u, v in boxes}) == 9
    assert {(len(u), len(v)) for u, v in boxes} == {(4, 4)}
    print("balanced rectangles", len(boxes), "all with unique continuation support")

    punctured = {a[1:] for a in code}
    possible = defaultdict(set)
    single = tuple((u,) for u in C)
    for left in subsets(single):
        # With only one color, every nonpuncture needs an absent partner.
        if len(left) == 1:
            continue
        rights = set(right_supports(left))
        freqs = Counter(len(set(v) - punctured) for v in rights)
        print("singleton support", left, "nonpuncture counts", sorted(freqs.items()))
        if len(left) == 3:
            assert freqs == {0: 124}
        else:
            assert freqs == {0: 124, 3: 30, 6: 15}
        missing = next(iter(set(single) - set(left)), None)
        for v in rights:
            extra = set(v) - punctured
            if not extra:
                continue
            possible[v].add(left)
            assert all(a[1:] not in v for a in code if a[:1] != missing)
    assert len(possible) == 3 * 45 and all(
        len(choices) == 1 for choices in possible.values()
    )
    print(
        "nonpunctured continuation supports",
        len(possible),
        "all with unique singleton support",
    )


def second(t, v, pack):
    if v in {a[1:] for a in code}:
        if pack and (t,) + v in code:
            return next(a for a in code if a[0] == t)
        return None
    (c,) = [a for a in code if a[0] == t and disjoint(a[1:], v)]
    return c


def attainment(pack):
    hist = orientations()
    den = 9 * 16 * 144 * 4
    rows = defaultdict(dict)
    counts = Counter()
    assert all(
        second(t, v, pack) is None or second(t, v, pack)[0] == t
        for t, v in product(C, product(C, repeat=3))
    )
    for a, _, x, e, u, _, _, m in hist:
        for t in C:
            if t == u[0]:
                continue
            c = second(t, u[1:], pack)
            if c is None or t == a[0]:
                choices = [(cut(a, d, 0), 1) for d in directions[a, 0]]
            else:
                d = third(a, c)
                (j,) = [i for i in AXES if a[i] == d[i]]
                assert d in directions[a, j] and j != 0
                choices = [(cut(a, d, j), 2)]
            for r, z in choices:
                assert disjoint(a, r)
                row = rows[t, c, r, e]
                assert x not in row
                row[x] = z * m
                counts[t, c] += z * m
    for t in C:
        masses = sorted(F(m, den) for (z, c), m in counts.items() if z == t)
        assert masses == (
            [F(1, 24), F(1, 12), F(1, 12), F(1, 8)] if pack else [F(1, 12)] * 4
        )
    lossless = lg(den) - sum(D(m) * lg(m) / den for m in counts.values())
    assert abs(lossless - (lg(3) + 2 - (3 * lg(3) - 4) / 8 if pack else lg(12))) < D(
        "1e-60"
    )
    bits, ranks, flat = D(0), Counter(), Counter()
    for row in rows.values():
        total = sum(row.values())
        bits += total * lg(total) - sum(m * lg(m) for m in row.values())
        ranks[len(row)] += total
        if len(set(row.values())) == 1:
            flat[len(row)] += total
    assert abs(bits / den - offset - D(".5")) < D("1e-60")
    assert len(rows) == 2940 and sum(map(len, rows.values())) == 19136
    print(
        "exposed answers",
        len(counts),
        "histories",
        sum(map(len, rows.values())),
        "rows",
        len(rows),
    )
    print("bits", f"{bits / den:.14f}", "transcript entropy", f"{lossless:.14f}")
    for k, tally in (("ranks", ranks), ("flat", flat)):
        print(k, " ".join(f"{r}={F(m, den)}" for r, m in sorted(tally.items())))


if __name__ == "__main__":
    verify_code()
    lower_bound()
    attainment(False)
    attainment(True)
