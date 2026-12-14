"""Physical crossing tests in both directions. All effects are unscaled here."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import log2

if not __debug__:
    raise SystemExit("Enable assertions for incidence tests.")

FIVE = range(5)
EDGES = list(combinations(FIVE, 2))
WORDS = list(product(EDGES, repeat=3))
SITES = list(product(FIVE, repeat=3))


def grid(*sizes):
    return list(product(*(range(n) for n in sizes)))


def contains(word, x):
    return all(i in part for part, i in zip(word, x))


def hits(alpha, beta):
    pattern = Counter()
    for (s, t, u), a in alpha.items():
        for (i, j, k), b in beta.items():
            pattern[i not in s, j not in t, k not in u] += a * b
    return pattern


def crossed(alpha, beta):
    """Twice each G, computed by its actual word and site slices."""
    one, two, row, col = (Counter() for _ in range(4))
    forward, backward = Counter(), Counter()
    for (s, t, u), a in alpha.items():
        one[s] += a
        two[t, u] += a
        for j in product(t, u):
            forward[s, j] += a
        for i in s:
            backward[t, u, i] += a
    for (i, j, k), b in beta.items():
        row[i] += b
        col[j, k] += b

    def phi(f, g):
        return f * g - min(f, 0) * min(g, 0)

    first = second = 0
    for s in one:
        for j, k in col:
            u = sum(beta.get((i, j, k), 0) for i in s)
            first += phi(2 * one[s] - 29 * forward[s, (j, k)], col[j, k] - 6 * u)
    for t, u in two:
        for i in row:
            v = sum(beta.get((i, j, k), 0) for j, k in product(t, u))
            second += phi(two[t, u] - 6 * backward[t, u, i], 2 * row[i] - 29 * v)
    return first, second


def price(alpha, beta):
    pat = hits(alpha, beta)
    tr = sum(alpha.values()) * sum(beta.values())
    row = sum(v for (i, j, k), v in pat.items() if not i)
    col = sum(v for (i, j, k), v in pat.items() if not j and not k)
    p = pat[False, False, False]
    a, b = crossed(alpha, beta)
    assert tr == sum(pat.values())
    return p, Q(1220 * tr + 33785 * p + 420 * col + 164 * row + 25 * (a + b), 20000)


def adversaries():
    shapes = [
        (93, grid(2, 2, 4)),
        (6, [(i, j, (i + j) % 4) for i, j in grid(4, 4)]),
        (5, [tuple(i + z for i in s) for s in grid(2, 2, 2) for z in (0, 2)]),
    ]
    size, actual = Counter(), Counter()
    crossed1 = crossed2 = lottery = total = 0
    for prob, shape in shapes:
        for drop in range(17):
            for perm in permutations(range(3)):
                w = Q(prob, 104 * 6) * (Q(5, 8) if drop == 16 else Q(3, 128))
                code = [
                    tuple(x[j] for j in perm) for k, x in enumerate(shape) if k != drop
                ]
                m = len(code)
                size[m] += w
                # Alice's and Bob's accepting effects on this orbit.
                a = {tuple((i, 4) for i in x): 1 for x in code}
                b = dict.fromkeys(code, 1)
                p, bill = price(a, b)
                assert p == m
                total += w * bill / m
                g1, g2 = crossed(a, b)
                crossed1 += w * g1 / (2 * m)
                crossed2 += w * g2 / (2 * m)
                for key, count in hits(a, b).items():
                    actual[key] += w * 8000 * count / m
                lottery += w * m / 8000
    assert size == {15: Q(3, 8), 16: Q(5, 8)}
    assert lottery == Q(1, 512)
    assert crossed1 > 0 and crossed2 > 0
    assert total == Q(21969, 8000) + Q(1, 400) * (crossed1 + crossed2)
    for match in product([True, False], repeat=3):
        assert actual[match] == 20 ** (3 - sum(match)) * 30 ** sum(match)
    print(
        "All eight patterns",
        sorted(actual.values()),
        "SEP crossings",
        crossed1,
        crossed2,
        "mean price",
        total,
        "lottery success",
        lottery,
    )
    assert 15**3 * 16**5 > 3**20
    # A real matching, alongside a spectator. Compare both outcomes.
    a = {((i, 4), (i, 4), s): 1 for i in range(4) for s in EDGES}
    events = []
    for keep in (True, False):
        b = {(i, j, k): 1 for i, j, k in SITES if ((i == j and i < 4) == keep)}
        p, bill = price(a, b)
        events.append((Q(p, 320), Q(bill, 320), *(Q(g, 640) for g in crossed(a, b))))
    assert events[0][0] == Q(1, 4) and events[1][0] == Q(3, 4)
    assert min(events[0][2:]) > 0
    assert max(x + y for x, y in zip(events[0][2:], events[1][2:])) <= 0
    print("Cyclic acceptance and rejection, each with both prices", events)


def directions():
    # One word with multiple hits, one survivor with multiple words.
    one = [(0, 3), (0, 4), (1, 2)]
    words = list(product(one, repeat=3))
    a = dict.fromkeys(words[:-1], 1)
    full = dict.fromkeys(SITES, 1)
    assert len(a) == 26
    # A nonuniform Alice prior can already make both charges negative.
    assert price(a, full)[0] == 208
    assert price(a, full)[1] <= Q(21969, 8000) * 208
    # For signs +/- the only off-diagonal entries are +/- i times
    # |333><444| and their conjugates, in units of 1/3.
    clipped = 0
    bills = []
    for plus in [True, False]:
        b = {x: (2 if 0 not in x else 0) for x in SITES}
        if not plus:
            b = {x: 3 - v for x, v in b.items()}
        p, bill = price(a, b)
        bills.append(bill)
        assert (1 if plus else 0) == b[3, 3, 3] - 1
        assert b[3, 3, 3] == b[4, 4, 4]
        # Exact eigenvalue lists of the receiver and loss marginals.
        rx, loss, labels = Counter(), Counter(), Counter()
        for s in a:
            assert not (contains(s, (3,) * 3) and contains(s, (4,) * 3))
            for x in product(*s):
                e = tuple(sum(pair) - k for pair, k in zip(s, x))
                rx[x] += b[x]
                loss[e] += b[x]
                labels[s] += b[x]
        assert rx[3, 3, 3] == rx[4, 4, 4] == b[3, 3, 3]
        assert sum(loss.values()) == sum(rx.values()) == p

        def h(counts):
            return log2(p) - sum(v * log2(v) for v in counts.values() if v) / p

        nominal = h(rx) - h(loss)
        rx[3, 3, 3] += 1
        rx[4, 4, 4] -= 1
        forward = h(rx) - h(loss)
        assert forward < nominal and min(rx.values()) >= 0
        assert (p * max(0, forward) * 0.693148) < bill
        if plus:
            assert p == 112 and forward > 1 and forward > h(labels) - h(loss)
        clipped += p * max(0, forward) / (208 * 3)
        print(
            "Forward",
            plus,
            "mass",
            Q(p, 208 * 3),
            "signed",
            forward,
            "nominal",
            nominal,
            "diagonal reverse comparison",
            h(labels) - h(loss),
        )
    assert sum(bills) <= price(a, full)[1] * 3
    print("Forward-only mean", clipped, "price", float(sum(bills) / (3 * 208)))


if __name__ == "__main__":
    a, b = dict.fromkeys(WORDS, 1), dict.fromkeys(SITES, 1)
    assert price(a, b) == (8000, 21969) and crossed(a, b) == (0, 0)
    adversaries()
    directions()
