"""Replay the first bit, all replies and both receiver measurements."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, log2, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

LOW, HIGH = frozenset(range(4)), frozenset(range(4, 8))
SITES = LOW | HIGH
TRIPLES = tuple(map(frozenset, combinations(range(8), 3)))
CELLS = tuple(product(range(8), repeat=2))
WORDS = tuple(product(TRIPLES, repeat=2))


def mixed():
    return tuple((LOW - {a}, HIGH - {b}, frozenset({a, b})) for a in LOW for b in HIGH)


def pure():
    out = []
    for whole in [LOW, HIGH]:
        rest = SITES - whole
        for partner in rest - {min(rest)}:
            part = frozenset({min(rest), partner})
            out.append((part, rest - part, whole))
    return tuple(out)


def allowed(triple):
    return 0 < len(triple & LOW) < 3


def transversal(triple, parts):
    return all(len(triple & part) == 1 for part in parts)


def parity(x):
    return int((x[0] in LOW) != (x[1] in LOW))


def part_label(parts, i):
    (label,) = (k for k, group in enumerate(parts) if i in group)
    return label


def rank(parts, message):
    """Count allowed entries in the two announced parts, at this first bit."""
    return sum(parity(x) == message for x in product(*parts))


def entropy(groups):
    n = sum(groups.values())
    return sum(count * log2(n / count) for count in groups.values()) / n


def split_check():
    assert len(TRIPLES) == 56 and sum(map(allowed, TRIPLES)) == 48
    assert 48 * factorial(3) * factorial(5) * 56 == 48 * factorial(8)
    assert len(WORDS) * len(CELLS) == 200704
    assert len(WORDS) * 9 == 28224
    for s in TRIPLES:
        # Each possible loss has its own label. A retained word goes to one
        # compatible basis state for every subset of non-jumping excitations.
        for count in range(4):
            survivors = list(map(frozenset, combinations(s, count)))
            assert len(survivors) == comb(3, count)
            for x in survivors:
                assert not x & (s - x) and (s - x) | x == s
    # No reliance on consistency between the two laboratories.
    for menu, n in [(mixed(), 6), (pure(), 2)]:
        for s in TRIPLES:
            covered = [p for p in menu if transversal(s, p)]
            assert len(covered) == (n if allowed(s) else 0)
            if not covered:  # Deterministic completion on zero support.
                covered = [menu[0]]
            assert sum(Fraction(1, len(covered)) for _ in covered) == 1
        for pair in product(menu, repeat=2):
            for x in CELLS:
                assert parity(x) in (0, 1)
                labels = tuple(part_label(p, i) for p, i in zip(pair, x, strict=True))
                assert all(0 <= z < 3 for z in labels)
    # Each rule is complete separately on every local input, including
    # inputs that cannot be obtained from the chosen occupied words.
    hist = Counter()
    marginal = Counter()
    for s in WORDS:
        if all(map(allowed, s)):
            c = Counter(parity(x) for x in product(*s))
            assert sorted(c.values()) == [4, 5]
            hist[c[0]] += 1
            marginal.update(product(*s))
    assert hist == {4: 1152, 5: 1152}
    assert set(marginal.values()) == {324}
    assert 324 * len(CELLS) == 48**2 * 9
    # A faulty repeat of the initially uniform grid would assign weight
    # to a history that Bob has already excluded.
    s = ({0, 1, 4}, {0, 1, 4})
    assert sum(parity(x) == 0 for x in product(*s)) == 5
    assert sum(Fraction(1, 9) for x in product(*s) if parity(x) == 0) != 1
    assert parity((0, 4)) == 1


def check_channel(message, use_mixed):
    menu = mixed() if use_mixed else pure()
    choices = {s: [p for p in menu if transversal(s, p)] for s in TRIPLES}
    factor = (6 if use_mixed else 2) ** 2
    den = 48**2 * 9 * factor  # Count of equal-weight terms before the first bit.
    # Expand forward, keeping the inaccessible loss label within each branch.
    histories = defaultdict(Counter)
    after_reply = defaultdict(Counter)
    for s in WORDS:
        if not all(map(allowed, s)):
            continue
        for x in product(*s):
            if parity(x) != message:
                continue
            e = (s[0] - {x[0]}, s[1] - {x[1]})
            for p, q in product(choices[s[0]], choices[s[1]]):
                j = (p, q)
                y = (part_label(p, x[0]), part_label(q, x[1]))
                after_reply[j][x] += 1
                histories[j, y][e] += 1
    assert sum(sum(t.values()) for t in after_reply.values()) == den // 2
    assert len(after_reply) == len(menu) ** 2
    reply_information = 0.0
    for j, counts in after_reply.items():
        conditional_size = prod(len(part) for a in j for part in a)
        for x, n in counts.items():
            assert parity(x) == message
            # Complete law of X at a fixed reply. The other occupied
            # positions correspond exactly to the choices in unused parts.
            assert n == conditional_size // prod(
                len(a[part_label(a, z)]) for a, z in zip(j, x, strict=True)
            )
        assert len(counts) == 32
        reply_information += (5 - entropy(counts)) * sum(counts.values()) / den
    hits = Counter()
    discarded = 0
    for (j, y), count in histories.items():
        parts = [a[z] for a, z in zip(j, y, strict=True)]
        d = rank(parts, message)
        assert set(count.values()) == {d} and d > 0
        # Every fixed loss admits the same d replacements on this branch,
        # each possible word has one surviving cell and all amplitudes agree.
        hits[d] += sum(count.values())
        if d == 1:
            discarded += sum(count.values())
    assert sum(hits.values()) == den // 2
    dist = {d: Fraction(2 * n, den) for d, n in hits.items()}
    assert not discarded
    if use_mixed:
        assert dist == {9: Fraction(4, 9), 3: Fraction(4, 9), 2: Fraction(1, 9)}
    else:
        assert dist == {4: Fraction(4, 9), 8: Fraction(4, 9), 16: Fraction(1, 9)}
    total = sum(p * log2(d) for d, p in dist.items())
    # Each part pair has at most one hit on an occupied grid.
    # These positive rates equal the entire terminal mutual information.
    first = log2(32) - (4 * log2(4) + 5 * log2(5)) / 9
    second_loss = first - 2 * reply_information - total
    assert second_loss >= -1e-12
    print("bit", message, "mixed", use_mixed, "leaves", len(histories), dist)
    print(
        "first remainder, reply loss, second loss, terminal",
        first,
        2 * reply_information,
        second_loss,
        total,
    )
    return total


def main():
    split_check()
    s0 = check_channel(0, True)
    s1 = check_channel(1, False)
    assert abs(check_channel(0, False) - s1) < 1e-12
    # Strict comparisons after multiplying through by 18 and exponentiating.
    assert 2 ** (9 * 5) > 4**4 * 5**5 * 3**16
    assert 2**25 * 3**12 < 2**48 < 18**12 < 3**32
    assert 2**12 * 6**3 * 7**2 > 3**16  # count-only interpolation still high
    print(
        "separate, target, mixed, both pure",
        2 * log2(18) / 3,
        16 * log2(3) / 9,
        (s0 + s1) / 2,
        s1,
    )
    for y in [(s0 + s1) / 2, s1, 2 * log2(18) / 3]:
        print(
            "slope and matched half survival",
            3 * y / 16,
            (3 * y / 2 + 2 * log2(18) + log2(56)) / 64,
        )


if __name__ == "__main__":
    main()
