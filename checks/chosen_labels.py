"""Exact law checks, then floating entropy diagnostics, for the adaptive addendum."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import log

if not __debug__:
    raise RuntimeError("Enable assertions")


SITES = (1, 2, 3, 4, 5)
FIRST = (0, 1, 2, 2, 2)
SECOND = tuple(tuple(int(i not in (1, j)) for i in SITES) for j in (2, 3, 4))
EDGES = tuple(product((1, 2, 3), (4, 5)))
ALL = tuple(product(SITES, repeat=2))


def report(a, w, alternating):
    # All pairs in these examples cross the same public cut 123 | 45.
    opening = sum(sum(edge) for edge in a) % 2 if alternating else 0
    coins = [(0, Q(1, 3)), (1, Q(2, 3))] if alternating else [(0, Q(1))]
    for coin, prob in coins:
        i = opening ^ coin
        j = 1 - i
        first = FIRST[w[i] - 1]
        reply = (a[i][first % 2] + first) % 3 if alternating else 0
        partitions = [None, None]
        partitions[i] = FIRST
        partitions[j] = SECOND[(first + reply) % 3]
        last = partitions[j][w[j] - 1]
        yield (opening, i, first, reply, last), tuple(partitions), prob


def exponential(a, w, transcript, partitions):
    # Arbitrary positive, nonconstant label and cut-side tests.
    result = 1
    for edge, site, part in zip(a, w, partitions):
        label = part[site - 1]
        tilt = [1 + (k + 2 * sum(edge)) % 7 for k in part]
        within = [2 + (x <= 3) * (1 + sum(transcript) % 3) for x in SITES if part[x - 1] == label]
        result *= Q(5 * tilt[site - 1], sum(tilt))
        result *= Q(len(within) * (2 + (site <= 3) * (1 + sum(transcript) % 3)), sum(within))
    return result


def entropy(dist):
    assert sum(dist.values()) == 1
    return sum(-v * log(v) for v in dist.values())


def check(mode):
    support = list(product(EDGES, repeat=2))
    if mode == "sharp":
        support = [((j, 4), (1, 5)) for j in (1, 2, 3)]
    alternating = mode == "alternating"
    prior = Q(1, len(support))
    q = defaultdict(Q)
    moments = defaultdict(Q)
    fine = defaultdict(lambda: defaultdict(Q))
    hidden = defaultdict(Q)
    hidden_y = defaultdict(Q)
    hidden_part = defaultdict(Q)
    partitions_seen = {}
    for a in support:
        for w in ALL:
            for t, parts, b in report(a, w, alternating):
                assert partitions_seen.setdefault(t, parts) == parts
                q[a, w, t] += prior * b / 25
                moments[a] += b * exponential(a, w, t, parts) / 25
        for orientation in product((0, 1), repeat=2):
            y = tuple(edge[d] for edge, d in zip(a, orientation))
            e = tuple(edge[1 - d] for edge, d in zip(a, orientation))
            for t, parts, b in report(a, y, alternating):
                mass = prior * b / 4
                fine[e, t][y] += mass
                hidden[e, t[-1]] += mass
                hidden_y[e, t[-1], y] += mass
                hidden_part[e, t[-1], parts] += mass
    assert sum(q.values()) == 1 and set(moments.values()) == {1}
    copy = defaultdict(Q)
    value = 0
    for (e, t), cells in fine.items():
        total = sum(cells.values())
        for y, py in cells.items():
            value += py * log(total / py)
            a = tuple(tuple(sorted(edge)) for edge in zip(y, e))
            for w, pw in cells.items():
                copy[a, w, t] += py * pw / total
    assert sum(copy.values()) == 1
    gap = sum(p * log(p / q[key]) for key, p in copy.items())
    assert abs(gap + value - 2 * log(2.5)) < 1e-11
    assert gap >= 0.00443 + 0.001626
    if alternating:
        print(mode, "fine yield", value, "KL", gap)
        return
    coarse = entropy(hidden_y) - entropy(hidden)
    charge = entropy(hidden_part) - entropy(hidden)
    assert charge > 0 and abs(coarse - value - charge) < 1e-11
    if mode == "sharp":
        assert value == 0 and abs(charge - log(3) / 2) < 1e-11
    print(mode, "fine yield", value, "merged yield", coarse, "charge", charge)


if __name__ == "__main__":
    assert len(set(zip(*SECOND))) == 5
    for mode in ("adaptive", "sharp", "alternating"):
        check(mode)
    # Invalid look-ahead. Select singleton W after seeing W. At fixed coloring
    # this test averages one, but the actual all-singleton hits cost log 4.
    fixed = [Q(4)] + [Q(1, 4)] * 4
    assert sum(fixed) / 5 == 1 and sum(fixed[0] for _ in SITES) / 5 == 4
    assert log(4) > log(2.5)
    print("Invalid postselection example violates normalization as expected.")
