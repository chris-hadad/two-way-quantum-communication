"""Recompute the physical pool and the correlated switch with certified signs."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, factorial, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def log_series(t):
    """Bound ln((1+t)/(1-t)) for 0 <= t <= 1/3."""
    assert 0 <= t <= Q(1, 3)
    s = sum(2 * t**j / j for j in range(1, 51, 2))
    return s, s + 2 * t**51 / (51 * (1 - t * t))


LN2 = log_series(Q(1, 3))


@cache
def log2(x):
    """Rational lower and upper endpoints with 18 decimal places."""
    assert x >= 1
    x = Q(x)
    a = x.numerator.bit_length() - x.denominator.bit_length()
    a -= x < 2**a
    lo, hi = log_series((x - 2**a) / (x + 2**a))
    d = 10**18
    return Q(a) + (lo * d // LN2[1]) / Q(d), Q(a) + (-(-hi * d // LN2[0])) / Q(d)


def combine(*terms):
    """Sum a list of (exact coefficient, interval) pairs."""
    return tuple(sum(c * x[j if c >= 0 else 1 - j] for c, x in terms) for j in (0, 1))


def interpolation(r):
    i = int(r)
    return combine((i + 1 - r, log2(i)), (r - i, log2(i + 1)))


def print_interval(label, x):
    assert 0 <= x[1] - x[0] < Q(1, 10**14)
    print(label, f"{float(x[0]):.12f}")


def histories(n, k, v):
    """Apply both Kraus choices at each site. Entries are squared amplitudes."""
    counts = Counter()
    one = []
    for word in combinations(range(n), k):
        s = frozenset(word)
        for jump in product((0, 1), repeat=n):
            w = Q(1, comb(n, k))
            x, e = set(), set()
            for i, lost in enumerate(jump):
                if i not in s:
                    if lost:
                        w = 0
                        break
                elif lost:
                    e.add(i)
                    w *= 1 - v
                else:
                    x.add(i)
                    w *= v
            if w:
                q = len(x)
                counts[q] += w
                assert s == x | e and not x & e
                if q == 1:
                    one.append((s, next(iter(x)), frozenset(e), w))
    assert sum(counts.values()) == 1
    for q in range(k + 1):
        assert counts[q] == comb(k, q) * v**q * (1 - v) ** (k - q)
    if counts[1]:
        assert len(one) == comb(n, k) * k
        assert all(w == counts[1] / len(one) for *_, w in one)
    return one


def reach():
    for n, k, t, count in [(8, 3, 2, 28224), (5, 2, 2, 400), (5, 2, 3, 8000)]:
        r = Q(n, k)
        separate = combine((t, interpolation(r)))
        need = combine((t * r / 3, log2(3)))
        joint = interpolation(r**t)
        print(n, k, t)
        for label, x in [("separate", separate), ("needed", need), ("joint", joint)]:
            print_interval(label, x)
        diff = combine((1, joint), (-1, need))
        print_interval("joint minus needed", diff)
        assert separate[1] < min(need[0], joint[0])
        if n == 5 and t == 2:
            assert diff[1] < -Q(1, 1000)
        elif n == 5:
            assert diff[0] > Q(26, 10000)
        else:
            assert diff[0] > Q(11, 1000)
        for v in (Q(0), Q(1), Q(1, 1000), Q(1, 2)):
            one = histories(n, k, v)
        pairs = Counter()
        for data in product(one, repeat=t):
            s, x, e, _ = zip(*data)
            assert all(a == b | {c} for a, b, c in zip(s, e, x))
            pairs[(s, x, e)] += 1
        assert len(pairs) == count and set(pairs.values()) == {1}
        print("distinct joint histories", len(pairs))
    # Four-site adverse case reserved independently. A triple passes on
    # 9 out of 12 paths. Those with two occupied sites in it carry zero.
    one = histories(4, 2, Q(2, 5))
    branches = Counter((x < 3, len(s & {0, 1, 2})) for s, x, _, _ in one)
    assert branches == {(True, 1): 3, (True, 2): 6, (False, 1): 3}
    assert log2(3)[1] / 4 < 1


def entropy_num(frequencies):
    return combine(*[(m, log2(m)) for m in frequencies.values() if m])


def score(branches, total):
    """All branch masses are integers with the same total denominator."""
    positive = []
    mass = erased = 0
    for rows in branches.values():
        s, x, e = Counter(), Counter(), Counter()
        for (a, b, c), w in rows.items():
            s[a] += w
            x[b] += w
            e[c] += w
        w = sum(s.values())
        assert w == sum(x.values()) == sum(e.values()) > 0
        assert all(
            len({(z[i], z[j]) for z in rows}) == len(rows)
            for i, j in combinations(range(3), 2)
        )
        mass += w
        # Signed H(S)-H(E) times the unnormalized path mass.
        y = combine((1, entropy_num(e)), (-1, entropy_num(s)))
        if y[0] <= 0 <= y[1]:
            assert prod(m**m for m in e.values()) == prod(m**m for m in s.values())
            y = (Q(0), Q(0))
        if y[0] > 0:
            positive.append((Q(1, total), y))
        else:
            erased += w
    assert mass == total
    return combine(*positive), Q(erased, total)


GROUP = (0, 0, 0, 1, 1, 1, 2, 2)
SWAP = (0, 1, 6, 3, 4, 5, 2, 7)
COLOR = (GROUP, tuple(GROUP[i] for i in SWAP))


def cells(x, protocol):
    c, d = (tuple(key[i] for i in x) for key in COLOR)
    if protocol == "parity" and 1 not in c:
        return Counter({("pair", c[0] == c[1]): 2})
    if protocol in ("soft", "reply", "restore"):
        return Counter((c, d))
    return Counter({c: 2})


def transversal(s, variant):
    return all(len({COLOR[variant][i] for i in a}) == 3 for a in s)


def switches():
    one = histories(8, 3, Q(1, 2))
    original = [(a, i, e) for a, i, e, _ in one]
    # Sum of relabeled projectors on a given S is verified by counting
    # the permutation orbit of S. Bob's conditional POVM covers every x.
    pairs = tuple(product(range(8), repeat=2))
    for mode in ("baseline", "fixed", "parity", "soft", "reply", "restore"):
        t = int(mode != "baseline") + 1
        weights = {}
        for a, b in product(original, repeat=2):
            s, x, e = zip(a, b)
            weights[s] = tuple(int(transversal(s, z)) for z in range(t))
        assert len(weights) == 56**2
        norm = sum(map(sum, weights.values()))
        assert norm == t * 18**2
        mult = norm * (factorial(3) * factorial(5)) ** 2
        assert mult * 56**2 == norm * factorial(8) ** 2
        bob = {x: cells(x, mode) for x in pairs}
        assert all(sum(b.values()) == 2 for b in bob.values())
        # Sum the squared multipliers over the response tree for every
        # input, including the physically impossible pairs. A zero first
        # filter need not have a nonzero descendant on that Alice input.
        complete = Counter()
        for a in set(weights.values()):
            for x, outcomes in bob.items():
                for w in outcomes.values():
                    replies = a if mode in ("reply", "restore") else (sum(a),)
                    for z, u in enumerate(replies):
                        if mode == "restore":
                            group = tuple(COLOR[z][i] for i in x)
                            assert group in product(range(3), repeat=2)
                        complete[a, x] += w * u
        assert all(
            complete[a, x] == 2 * sum(a) for a in weights.values() for x in pairs
        )
        branches = defaultdict(Counter)
        for a, b in product(original, repeat=2):
            s, x, e = zip(a, b)
            if not sum(weights[s]):
                continue
            for c, w in bob[x].items():
                if mode in ("reply", "restore"):
                    replies = enumerate(weights[s])
                else:
                    replies = [(None, sum(weights[s]))]
                for z, u in replies:
                    if u:
                        key = (c, z)
                        if mode == "restore":
                            key += (tuple(COLOR[z][i] for i in x),)
                        branches[key][s, x, e] += w * u
        result, erased = score(branches, norm * 9 * 2)
        separate = combine((2, interpolation(Q(8, 3))))
        if mode == "baseline":
            assert result[0] <= separate[1] and result[1] >= separate[0]
        else:
            assert result[1] < separate[0]
        print(mode, "branches", len(branches), "discarded", erased)
        print_interval("bits/pair", result)
        main = combine((Q(3, 16), result))
        print_interval("leading coefficient", main)
        half = combine((Q(3, 128), result), (Q(1, 32), log2(18)), (Q(1, 64), log2(56)))
        print_interval("half survival", half)


def information():
    # Each short part contributes a 1/6 probability on its two rails.
    # At most two possible short parts leave at least four sites at 1/9.
    upper = combine((Q(4, 9), log2(9)), (Q(5, 9), log2(Q(36, 5))), (-1, log2(3)))
    need = combine((Q(8, 9), log2(3)))
    assert 3 * upper[1] / 8 < Q("0.527293") and upper[1] < need[0]
    print_interval("two short parts per success, upper", upper)
    # With three disjoint doublets, six sites each have mass 7/54.
    third = combine((Q(2, 9), log2(9)), (Q(7, 9), log2(Q(54, 7))), (-1, log2(3)))
    assert third[0] > need[1]
    print_interval("three disjoint short parts, screen", third)
    probs = Counter()
    for key in COLOR:
        for x, y in product(range(8), repeat=2):
            probs[x, y] += Q(1, 18 * key.count(key[x]) * key.count(key[y]))
    assert sum(probs.values()) == 1
    exact = combine(*[(p, log2(1 / p)) for p in probs.values()], (-1, log2(9)))
    assert exact[1] < 2 * upper[0]
    print_interval("matched switch information per pair", exact)


if __name__ == "__main__":
    reach()
    switches()
    information()
