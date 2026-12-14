"""Ordered report experiments on the original five-site channel, Python 3."""

from collections import Counter, defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import lcm

if not __debug__:
    raise SystemExit("Enable assertions for the physical replay.")
getcontext().prec = 48
FIVE = range(5)
PAIRS = list(combinations(FIVE, 2))
WORDS = list(product(PAIRS, repeat=3))
CELLS = list(product(FIVE, repeat=3))
UNIT = 2 * lcm(*range(1, 17))
MASS = 8000 * UNIT


@lru_cache(None)
def log(n):
    return D(n).ln()


def channel():
    """Expand every jump mask on one input. Count before tensoring."""
    one = set()
    for v in (Q(1, 2), Q(13, 97), Q(1, 1000)):
        by_count = Counter()
        for s in PAIRS:
            for flags in product(range(2), repeat=5):
                e = tuple(i for i, f in enumerate(flags) if f)
                if not set(e) <= set(s):
                    continue
                x = tuple(i for i in s if i not in e)
                w = v ** len(x) * (1 - v) ** len(e) / 10
                by_count[len(x)] += w
                if len(x) == 1:
                    assert w == v * (1 - v) / 10
                    one.add((s, x[0], e[0]))
        assert [by_count[i] for i in range(3)] == [(1 - v) ** 2, 2 * v * (1 - v), v**2]
    assert len(one) == 20
    edges = {(s, x): e for s, x, e in (tuple(zip(*a)) for a in product(one, repeat=3))}
    assert len(edges) == 8000
    assert len({(x, e) for (_, x), e in edges.items()}) == len(edges)
    assert len({(s, e) for (s, _), e in edges.items()}) == len(edges)
    return edges


def entropy(counts):
    total = sum(counts.values())
    # Homogeneous entropy in nats. Every probability has integer numerator.
    return total * log(total) - sum(k * log(k) for k in sorted(counts.values()))


def value(rows):
    """Return integer mass, signed hash, I(S;X), H(X|E), and I(E;X)."""
    s, x, e = Counter(), Counter(), Counter()
    for a, b, c, w in rows:
        s[a] += w
        x[b] += w
        e[c] += w
    mass = sum(s.values())
    joint = mass * log(mass) - sum(w * log(w) for w in sorted(r[3] for r in rows))
    hs, hx, he = map(entropy, (s, x, e))
    mutual = hs + hx - joint
    private = joint - he
    leak = he + hx - joint
    assert min(mutual, private, leak) >= D("-1e-30")
    assert abs(hs - he - mutual + leak) < D("1e-30")
    return mass, hs - he, mutual, private, leak


def announce(x, sign, shift):
    residue = (sum(x) + shift) % 5
    if sign:
        plus = 1 if not residue else 2 * int(residue <= 2)
        return plus, 2 - plus
    return tuple(2 * int(residue == i) for i in FIVE)


def mask(x, d):
    return sum(1 << i for i in range(3) if x[i] == d[i])


def complement(s, x):
    return tuple(sum(pair) - i for pair, i in zip(s, x))


def sum_word(s):
    return sum(map(sum, s)) % 5


def split(weights, axis):
    """A minor from nonnegative weights indexed by triples, sparse zeros."""
    rows = defaultdict(dict)
    for x, w in weights.items():
        if w:
            rows[x[axis]][x[:axis] + x[axis + 1 :]] = w
    if not rows:
        return None
    a = next(iter(rows))
    c = next(iter(rows[a]))
    for b in rows:
        for j in sorted(rows[a].keys() | rows[b].keys()):
            entries = (
                rows[a][c],
                rows[a].get(j, 0),
                rows[b].get(c, 0),
                rows[b].get(j, 0),
            )
            if entries[0] * entries[3] != entries[1] * entries[2]:
                return (a, b, c, j, entries)
    return None


def witness(alpha, beta):
    return [split(g, i) for g in (alpha, beta) for i in range(3)]


def build(edges, initial, sign):
    """All column weights, including rejection columns on impossible pairs."""
    counts = Counter()
    alph = defaultdict(dict)
    leaves = defaultdict(list)
    rejection = 0
    dead = 0
    shifts = range(5) if initial else (0,)
    reports = (0, 1) if sign else FIVE
    for t in shifts:
        shift = -3 * t if initial else 0
        beta = {x: announce(x, sign, shift) for x in CELLS}
        assert all(sum(r) == 2 and min(r) >= 0 for r in beta.values())
        for s in WORDS:
            if initial and sum_word(s) != t:
                continue
            assert not initial or (sum_word(s) + 2 * shift) % 5 == 0
            guesses = {}
            for j in reports:
                choices = {complement(s, y): beta[y][j] for y in product(*s)}
                denom = sum(choices.values())
                if initial and sign:
                    assert denom == 8
                if not denom:
                    rejection += 1
                    guesses[j] = {None: UNIT // 2}
                else:
                    assert UNIT % (2 * denom) == 0
                    guesses[j] = {
                        d: UNIT * w // (2 * denom) for d, w in choices.items() if w
                    }
                    for d, w in guesses[j].items():
                        alph[t, j, d][s] = w
                assert sum(guesses[j].values()) * 2 == UNIT
            # Check the full effect sum on every (word, cell), without
            # inferring completeness on impossible labels from the state.
            for x in CELLS:
                cost = 0
                for j, bx in enumerate(beta[x]):
                    if not bx:
                        continue
                    for d, a in guesses[j].items():
                        w = a * bx
                        cost += w
                        if d is None:
                            dead += w
                            assert (s, x) not in edges
                        elif (s, x) in edges:
                            e = edges[s, x]
                            z = mask(x, d)
                            assert (z == 0) == (d == e)
                            leaves[t, j, d, z].append((s, x, e, w))
                assert cost == UNIT
                misses = tuple(int(xi not in pair) for pair, xi in zip(s, x))
                counts[misses] += 1
    for pat in product(range(2), repeat=3):
        assert counts[pat] == 20 ** (3 - sum(pat)) * 30 ** sum(pat)
    assert sum(counts.values()) == 125000
    assert sum(w for r in leaves.values() for *_, w in r) == MASS
    assert all(len(set((s, x) for s, x, _, _ in r)) == len(r) for r in leaves.values())
    # A table indexed by all columns, with the distinguished rejection
    # outcome, gives exactly one Bob subset per live (x, d).
    print(
        "columns with zero reply denominator",
        rejection,
        "dead input mass",
        Q(dead, UNIT),
    )
    return leaves, alph


def inspect_leaves(leaves, alph, initial, sign):
    by_size = defaultdict(Counter)
    sample, score = None, D(-1)
    for (t, j, d, z), r in sorted(leaves.items()):
        m, signed, _, _, _ = value(r)
        # Given S,d and the mask the hit is unique. The E-decomposition
        # gives a matching upper bound on even collective PPT processing.
        assert len({a for a, *_ in r}) == len(r)
        assert abs(signed - value(r)[3]) < D("1e-30")
        key = z.bit_count()
        a = alph[t, j, d]
        b = {x: announce(x, sign, -3 * t)[j] for x in CELLS if mask(x, d) == z}
        assert all(a[s] * b[x] == w for s, x, _, w in r)
        tests = witness(a, b)
        item = by_size[key]
        item["mass"] += m
        item["leaves"] += 1
        item["signed"] += signed
        item["score"] += max(D(0), signed)
        if signed < D("-1e-30"):
            item["clipped"] += m
        if abs(signed) < D("1e-30"):
            item["null"] += m
        if all(tests):
            item["joint"] += m
            item["joint score"] += max(D(0), signed)
            if signed > score:
                sample = (t, j, d, z), m, signed, tests
                score = signed
    total = Counter()
    for key, row in sorted(by_size.items()):
        total.update(row)
        print(
            "agreements",
            key,
            row["leaves"],
            "mass",
            Q(row["mass"], MASS),
            "joint",
            Q(row["joint"], MASS),
            "net and clipped bits",
            fmt(row["signed"]),
            fmt(row["score"]),
        )
    assert sample is not None and sample[2] > 0
    print(
        "coupled witness",
        sample[0],
        "mass",
        Q(sample[1], MASS),
        "conditional bits",
        f"{sample[2] / sample[1] / log(2):.12f}",
    )
    for proof in sample[3]:
        print(proof)
    print(
        "total",
        total["leaves"],
        "mass",
        Q(total["mass"], MASS),
        "joint",
        Q(total["joint"], MASS),
        fmt(total["joint score"]),
        "negative",
        Q(total["clipped"], MASS),
        "zero",
        Q(total["null"], MASS),
        "score",
        fmt(total["score"]),
    )
    assert total["mass"] == MASS and not total["clipped"]
    expected = {
        (True, True): (5500, Q(29, 128), "1.281445079686"),
        (False, True): (1900, Q(3224201, 14414400), "2.092246186220"),
        (True, False): (2250, Q(19, 32), "2.122650390738"),
        (False, False): (2250, Q(19, 32), "2.122650390738"),
    }[initial, sign]
    assert (total["leaves"], Q(total["joint"], MASS), fmt(total["score"])) == expected
    return total["score"]


def fmt(n):
    return f"{D(n) / MASS / log(2):.12f}"


def prefix(leaves, length):
    # Combining repeated occurrences of (S,X) restores the actual prefix,
    # rather than copying a hidden choice into the public transcript.
    tmp = defaultdict(Counter)
    for leaf, rows in leaves.items():
        for s, x, e, n in rows:
            tmp[leaf[:length]][s, x, e] += n
    return {k: [(s, x, e, n) for (s, x, e), n in d.items()] for k, d in tmp.items()}


def budgets(leaves, score):
    before = None
    best = None
    stopped = {}
    chain = D(0)
    for depth in reversed(range(5)):
        groups = prefix(leaves, depth) if depth < 4 else leaves
        current = {}
        for k, rows in sorted(groups.items()):
            m, signed, mutual, private, leak = value(rows)
            current[k] = m, signed, mutual, private
            if depth == 4:
                chain += leak if signed > 0 else mutual
            price = min(mutual, private)
            if best is not None:
                price = min(price, best[k])
            stopped[k] = price
        assert sum(w for w, *_ in current.values()) == MASS
        if depth in (3, 4):
            # Given E,d, membership in the last reported subset is fixed.
            assert abs(sum(v[3] for v in current.values()) - score) < D("1e-29")
        best = defaultdict(D)
        for k in current:
            best[k[:-1]] += stopped[k]
        signed, mutual, private = [
            sum(row[i] for row in current.values()) for i in (1, 2, 3)
        ]
        change = D(0) if before is None else mutual - before
        assert change >= D("-1e-30")
        chain += change
        before = mutual
        print(
            "depth",
            depth,
            len(current),
            "signed, I, H(X|E), optimal stop, next cost",
            *(fmt(i) for i in (signed, mutual, private, sum(best.values()), change)),
        )
    assert abs(chain + score - before) < D("1e-29")
    assert abs(before / MASS - 3 * (log(5) - log(2))) < D("1e-35")
    return before - chain


def any_guess(edges, initial, sign):
    """Certify a ceiling for every distribution of guesses on the eight hits."""
    powers = 1
    clairvoyant = 1

    # Upper-bound each conditional pure-state rank by support. The best
    # distribution for this linear upper estimate can use one guess per row.
    @lru_cache(None)
    def rank(t, j, e, d):
        return sum(
            1
            for x in product(*(FIVE if a == b else (a,) for a, b in zip(d, e)))
            if all(a != b for a, b in zip(x, e))
            and announce(x, sign, -3 * t)[j]
            and (not initial or (sum(x) + sum(e)) % 5 == t)
        )

    for s in WORDS:
        t = sum_word(s) if initial else 0
        for j in range(2) if sign else FIVE:
            active = [
                (edges[s, x], announce(x, sign, -3 * t)[j])
                for x in product(*s)
                if announce(x, sign, -3 * t)[j]
            ]
            best = 1
            for d in product(*s):
                value = 1
                for e, w in active:
                    choices = rank(t, j, e, d)
                    assert choices
                    value *= choices**w
                best = max(best, value)
            powers *= best
            for e, w in active:
                clairvoyant *= rank(t, j, e, e) ** w
    # Denominator 8000*2 for the two-unit weights.
    assert powers < 2**48000 and powers <= clairvoyant

    def bits(power):
        shift = power.bit_length() - 80
        return (log(power >> shift) / log(2) + shift) / 16000

    print(
        "All guesses, unearned exact loss",
        *(f"{bits(p):.12f}" for p in (powers, clairvoyant)),
    )


def controls():
    # A matched pair plus a nonconstant third factor. Both sides should
    # have dependence across only the first two cuts.
    alpha = {(a, b, c): 1 + int(0 in c) for a, b, c in WORDS if a == b and 4 in a}
    beta = {(i, j, k): k + 1 for i, j, k in CELLS if i == j != 4}
    assert list(map(bool, witness(alpha, beta))) == [True, True, False] * 2
    assert 6**3 < 3**5
    assert 15**3 * 16**5 > 3**20
    assert 6**9 * 7**3 < 3**20


def recover_split():
    """Reconstruct the three-plus-five split before tensoring or grouping."""
    words = list(combinations(range(8), 3))
    for s in words:
        assert sum(len(set(s) & set(part)) == 1 for part in words) == 30
    for part in words:
        rest = sorted(set(range(8)) - set(part))
        on_three, on_five = set(), set()
        for s in words:
            inside = sorted(set(s) & set(part))
            if len(inside) != 1:
                continue
            a = inside[0]
            for x in s:
                e = tuple(j for j in s if j != x)
                if x in part:
                    assert a == x and set(e) <= set(rest)
                    on_three.add((a, e))
                else:
                    (y,) = set(e) - {a}
                    assert x != y and y in rest and a in e
                    on_five.add((a, rest.index(x), rest.index(y)))
        assert on_three == set(product(part, combinations(rest, 2)))
        assert on_five == {(a, i, j) for a, i, j in product(part, FIVE, FIVE) if i != j}
        assert (len(on_three), len(on_five)) == (30, 60)
    assert len(words) * 3 == 168
    print("56 complete split choices: 30 rank-three and 60 five-site histories each")


def main():
    controls()
    recover_split()
    edges = channel()
    for initial, sign in product([True, False], repeat=2):
        print("announced sum", initial, "sign only", sign)
        leaves, alph = build(edges, initial, sign)
        score = inspect_leaves(leaves, alph, initial, sign)
        assert abs(budgets(leaves, score) - score) < D("1e-29")
        assert score / MASS < 3 * log(6) / 2
        any_guess(edges, initial, sign)


if __name__ == "__main__":
    main()
