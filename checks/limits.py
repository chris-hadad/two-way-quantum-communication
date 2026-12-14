"""Physical accounting, code size, and the limits of the new exclusions."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt

from fresh import GAMMA, RHO, ln
from ranking import LN2, SCALE, linear_log

if not __debug__:
    raise SystemExit("Enable assertions.")


def physical():
    for n, k in ((5, 2), (8, 3)):
        for v in (Q(0), Q(1, 10**4), Q(1, 2), Q(1)):
            counts = Counter()
            words = list(combinations(range(n), k))
            for occupied in words:
                for mask in product((0, 1), repeat=k):
                    x = tuple(j for j, b in zip(occupied, mask) if b)
                    e = tuple(j for j, b in zip(occupied, mask) if not b)
                    counts[len(x)] += v ** len(x) * (1 - v) ** len(e) / len(words)
                if k == 3:
                    parts = [
                        part
                        for part in combinations(range(8), 3)
                        if len(set(part).intersection(occupied)) == 1
                    ]
                    assert len(parts) == 30
                    assert sum(x in part for part in parts for x in occupied) == 30
                    assert sum(x not in part for part in parts for x in occupied) == 60
            assert sum(counts.values()) == 1
            assert all(
                counts[j] == comb(k, j) * v**j * (1 - v) ** (k - j)
                for j in range(k + 1)
            )
    y = linear_log({6: Q(1, 2)})
    threshold = linear_log({3: Q(5, 6)})
    assert y[1] < threshold[0]
    assert 6**9 * 7**3 < 3**20
    assert 15**3 * 2**20 > 3**20
    sizes = {15: Q(3, 8), 16: Q(5, 8)}
    assert sum(m * p for m, p in sizes.items()) / 20**3 == Q(1, 512)
    for gap, cap, direct, split in (
        (Q("0.0013"), "1.320053", "0.528022", "0.528134"),
        (RHO * GAMMA, "1.320685", "0.528274", "0.528292"),
        (Q("0.00081"), "1.32076", "0.528304", "0.528311"),
    ):
        upper = (ln(Q(5, 2), True) - gap) * SCALE / LN2[0]
        assert upper < Q(cap) < threshold[0]
        assert 2 * upper / 5 < Q(direct)
        assert upper / 4 + 3 * threshold[1] / 20 < Q(split)
        print(
            "One-count and two coefficient ceilings",
            *(
                f"{float(x):.12f}"
                for x in (upper, 2 * upper / 5, upper / 4 + 3 * threshold[1] / 20)
            ),
        )
    print(
        "Independent, leading threshold",
        *(f"{float(x[0]):.12f}" for x in (y, threshold)),
    )


def ranking_cost():
    n, slack = 10**10, Q("0.001")
    assert 2 * n * slack**2 / 64 == Q("312.5")
    assert n * slack == 10**7
    assert 312 > 440 * ln(2, True)
    # h(e) <= 1 bit. Allow one bit for each of the two indicators and bin rounding.
    assert Q("1.1840850") - 2 * slack - Q(3, n) - Q(10, 2**439) > Q("1.18208")
    assert ln(Q(5, 2), True) - Q("0.00130") + Q("0.0005195") < 5 * ln(3, False) / 6
    print("Finite ranking margin and decoding threshold passed.")


def hidden_information():
    # Every mark word has positive likelihood at either noisy parity.
    for n in (1, 2, 3):
        for a in product(combinations(range(5), 2), repeat=n):
            count = Counter()
            for x in product(*a):
                u = tuple((1, -1, 0, 0, 0)[i] for i in x)
                count[u] += 1
            assert len(count) == 2 ** sum(e[0] < 2 for e in a)
            assert max(count.values()) == min(count.values())
    print("Fine mark ambiguity on every word through three flags passed.")


def order_and_groups():
    directed = [(x, e) for x in range(5) for e in range(5) if (x < 2) != (e < 2)]
    groups = Counter()
    losses = Counter()
    for (x, e), _ in product(directed, repeat=2):
        losses[e] += 1
        groups[e, x == 0] += 1
    terms = Counter()
    for size in losses.values():
        terms[size] += size
    for size in groups.values():
        terms[size] -= size
    assert sum(losses.values()) == 144
    low, high = linear_log(terms, 144)
    assert low <= Q(1, 2) <= high and high - low < Q("1e-50")
    for k in range(1, 12):
        for flags in range(500):
            symbols, spare = divmod(flags, k)
            blocks = isqrt(symbols)
            length, direct = divmod(symbols, blocks) if blocks else (0, 0)
            assert blocks * length * k + direct * k + spare == flags
            assert 0 <= spare < k and (direct < blocks or not symbols)
    print("Half-bit hidden-order error and group accounting passed.")


if __name__ == "__main__":
    physical()
    ranking_cost()
    hidden_information()
    order_and_groups()
