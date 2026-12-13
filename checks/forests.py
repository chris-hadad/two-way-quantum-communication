"""Reproduce the challenge with integer weights, exact conditionals and nats."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import exp, expm1, fsum, isclose, log


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


a = log(3 / 2)
b = log(2) - 2 * a
balanced = log(18) / 3
penalty = log(6) - a - b
coefficient = 4 * 5 * exp(-2 - b) / a


def entropy(counts):
    mass = sum(counts.values())
    return -fsum(w / mass * log(w / mass) for w in counts.values() if w)


def check_path():
    """An alternating length-three incidence path, with the sites numbered from 0."""
    left = {2: 1, 3: 2, 4: 1}
    right = {(3, 5): 2, (4, 6): 1, (5, 7): 1, (5, 6): 3, (6, 7): 2, (2, 2): 1}
    joint = {(0, 3): 1, (2, 3): 2, (0, 4): 2, (3, 4): 3, (2, 4): 1,
             (4, 5): 3, (4, 6): 1, (0, 6): 2, (4, 2): 1}
    last = {5: 2, 6: 1, 7: 3}
    paths = []
    for i, (j, third_digit), (p, q), r in product(left, right, joint, last):
        x = tuple((0, 1, digit) for digit in (i, j, third_digit))
        y = p, q, r
        z = tuple(tuple(v for v in xi if v != yi) if yi in xi else None
                  for xi, yi in zip(x, y))
        w = left[i] * right[j, third_digit] * joint[p, q] * last[r]
        paths.append((x, y, z, w))
    physical = [row for row in paths if None not in row[2]]
    weight = sum(row[-1] for row in physical)

    def distribution(fn):
        counts = Counter()
        for x, y, z, w in physical:
            counts[fn(x, y, z)] += w
        return counts

    classical = entropy(distribution(lambda x, y, z: x)) - entropy(
        distribution(lambda x, y, z: z))
    # Alice merges the first letter. Eve's two sectors are each rank one.
    state_a = distribution(lambda x, y, z: x[1:])
    state_e = distribution(lambda x, y, z: y[0] == 0)
    rci = entropy(state_a) - entropy(state_e)
    collapsed = -entropy(state_e)
    assert 0 < rci < classical and collapsed < 0
    print("path", "physical weight", weight, "A", sorted(state_a.values()),
          "E", sorted(state_e.values()))
    print("RCI, diagonal bound, collapsed RCI", rci, classical, collapsed)
    tables = 0
    empty = 0
    for order in permutations(range(3)):
        terms = []
        costs = []
        for index, e in enumerate(order):
            groups = defaultdict(Counter)
            for x, y, z, w in paths:
                if any(z[i] is None for i in order if i != e):
                    continue
                context = (tuple(z[i] for i in order[:index]),
                           tuple(x[i] for i in order[index + 1:]))
                groups[context][x[e], y[e]] += w
            terms.append(0.0)
            costs.append(0)
            for table in groups.values():
                tables += 1
                u = Counter()
                v = Counter()
                valid = Counter()
                losses = Counter()
                for (xi, yi), w in table.items():
                    u[xi] += w
                    v[yi] += w
                    if yi in xi:
                        valid[xi] += w
                        losses[tuple(j for j in xi if j != yi)] += w
                mass = sum(u.values())
                assert all(table[xi, yi] * mass == u[xi] * v[yi]
                           for xi, yi in product(u, v))
                costs[-1] += mass
                q = sum(valid.values())
                if not q:
                    empty += 1
                    continue
                value = entropy(valid) - entropy(losses)
                assert value <= a * mass / q + b + 1e-12
                terms[-1] += value * q / weight
        assert isclose(fsum(terms), classical, abs_tol=1e-12)
        assert max(0, classical) <= 3 * b + a * sum(costs) / weight + 1e-12
        if order == (0, 1, 2):
            print("one telescope", terms, "relaxed weights", costs)
    assert empty > 0
    print("orders", 6, "tables", tables, "zero physical mass", empty)


def check_parallel():
    counts = Counter()
    for i, j in product(range(2, 8), repeat=2):
        x = ((0, 1, i), (0, 1, i))
        y = (j, j)
        counts[tuple(yi in xi for xi, yi in zip(x, y))] += 1
    physical = counts[True, True]
    relaxed = [sum(w for flags, w in counts.items() if flags[i]) for i in range(2)]
    assert relaxed[0] == relaxed[1] == physical == 6
    c_one = relaxed[0] / physical
    c_all = sum(counts.values()) / physical
    value = log(physical)
    assert 2 * (a * c_one + b) < value <= 2 * (a * c_one + b) + penalty
    assert value == log(c_all)
    print("parallel", value, "false tree bound", 2 * (a * c_one + b))


def check_transversals():
    sites = frozenset(range(8))
    labels = Counter()
    bins = Counter()
    partitions = 0
    for first in combinations(sites, 3):
        rest = sites.difference(first)
        for second in combinations(rest, 3):
            third = tuple(rest.difference(second))
            partitions += 1
            for x in product(first, second, third):
                labels[frozenset(x)] += 1
                for j in range(3):
                    bins[j] += 1
    assert partitions == 560 and len(labels) == 56 and set(labels.values()) == {180}
    assert bins[0] == bins[1] == bins[2] == 18 * partitions
    print("transversals", partitions, "common multiplicity", labels[frozenset((0, 1, 2))])


def check_cycles():
    # The closing-edge cavity is an open binary path of g interactions.
    for g in (2, 4, 8, 12):
        for t in (Fraction(1, 3), Fraction(3, 4), Fraction(1)):
            m, d = t.numerator, t.denominator
            endpoints = Counter()
            for bits in product((-1, 1), repeat=g + 1):
                weight = 1
                for u, v in zip(bits, bits[1:]):
                    weight *= d + m * u * v
                endpoints[bits[0], bits[-1]] += weight
            same = endpoints[1, 1]
            opposite = endpoints[1, -1]
            delta = Fraction(same - opposite, same + opposite)
            assert delta == t ** g
            assert delta <= (2 * t / (1 + t * t)) ** g
            print("g", g, "t", t, "conditional TV", delta)


def check_singletons():
    for m in (1, 2, 3, 4, 10, 20):
        slope = log(1 + 1 / m)
        intercept = log(m) - m * slope
        # Positive versus zero mandatory loss mass and unbalanced survivor mass.
        for p in range(33):
            for q in range(33 - p):
                for r in range(33 - p - q):
                    s = (32 - p - q - r) / 32
                    score = fsum(v / (s + v) * exp(-slope / (s + v))
                                 for v in (p / 32, q / 32, r / 32) if v)
                    assert score <= exp(intercept) + 1e-14
        for size in (m, m + 1):
            assert isclose(log(size), slope * size + intercept, abs_tol=1e-14)
    print("single-edge grid", 6 * 6545, "cases")


if __name__ == "__main__":
    check_singletons()
    check_path()
    check_parallel()
    check_transversals()
    check_cycles()
    gap = 8 * log(3) / 9 - balanced
    print("cycle penalty constants", penalty, coefficient)
    print("necessary rank fraction, mixing power", gap / penalty, expm1(gap) / coefficient)
    print("bits per success, leading coefficient", balanced / log(2), 3 * balanced / (8 * log(2)))
