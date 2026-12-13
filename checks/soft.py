"""Rational checks of the one-message bound and a clipped physical transcript."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


@cache
def series(x):
    # ln(x) for 1 <= x <= 2, with a geometric bound on the remainder.
    assert 1 <= x <= 2
    t = (x - 1) / (x + 1)
    lo = sum(2 * t**i / i for i in range(1, 51, 2))
    return lo, lo + 2 * t**51 / (51 * (1 - t * t))


@cache
def ln(x):
    x = Q(x)
    p = x.numerator.bit_length() - x.denominator.bit_length()
    p -= x < Q(2) ** p
    a = series(x / Q(2) ** p)
    b = series(Q(2))
    return tuple(a[i] + p * b[i if p >= 0 else 1 - i] for i in range(2))


def binary(p, q, *, upper=False):
    """Choose the same rigorous endpoint of both positively weighted logs."""
    side = int(upper)
    return p * ln(p / q)[side] + (1 - p) * ln((1 - p) / (1 - q))[side]


def price():
    eps, t = Q(9, 1000), Q(89, 1000)
    lo, hi = Q(1, 16), Q(3, 28)
    assert t - 8 * Q(3, 100) / 3 == eps
    assert ln(Q(64, 9))[1] - eps < Q(16, 9) * ln(Q(3))[0]
    assert binary(Q(35, 1000), Q(1, 64)) > eps
    for p in [Q(28, 100), Q(48, 100)]:
        assert 2 * binary(p / 3, Q(1, 8)) > eps
    assert 2 * binary(Q(88, 300), Q(2, 8)) > eps
    for k, bound in product(range(4), [lo, hi]):
        h = k * bound
        paid = h + (k - 1) * (Q(1, 8) - hi) if k else lo
        assert t - paid < ln(Q("1.09") - h)[0]
    q = Q(".315")
    assert lo - 1 - ln(q)[1] - t > 0
    assert -ln(q)[1] - 1 + q > Q(".47")
    assert 2 * Q(".12") ** 2 + lo > t
    assert Q(".28") + Q(".03") / Q(".28") - lo > Q(".324")
    assert Q(".12") / Q(".88") - 2 * lo > Q(".011")
    assert lo + Q(".199") / 5 - Q(1, 25) / (8 * (1 - Q(25, 47))) > Q(".0916")
    w = Q(".12")
    assert Q(".188") - w - 2 * w * w / Q(".47") - Q(8, 9) * (Q(1, 8) - w) > 0
    for b, minimum in [(Q(0), Q(".0904")), (Q(1, 8), Q(".0906"))]:
        a = 2 * (1 - b / Q(".47")) + Q(4, 9)
        linear = -b - Q(".011") - Q(8, 9) * (Q(".25") - b)
        constant = (
            lo
            + (Q(".324") - b) * b
            + Q(".011") * (Q(".52") - b)
            + Q(4, 9) * (Q(".25") - b) ** 2
        )
        assert constant - linear**2 / (4 * a) > minimum > t
    upper = (ln(Q(64, 9))[1] - eps) / ln(2)[0]
    pair, slope = "2.817090743190", "0.528204514349"
    for value, displayed in [(upper, pair), (3 * upper / 16, slope)]:
        assert Q(displayed) - Q(1, 10**12) < value < Q(displayed)
    print("Soft upper in bits per pair", pair, "slope", slope)
    assert eps - ln(Q(64, 9))[1] + Q(16, 9) * ln(3)[0] > Q(1, 10000) * ln(64)[1]


def transfer():
    eps = Q(".0008")
    for t in range(2, 9):
        assert binary(Q(".32") / 2**t, Q(1, 5**t)) > eps * t
    p, q = Q(".32") / 2**9, Q(1, 5**9)
    assert Q(".003817") < binary(p, q) < binary(p, q, upper=True) < Q(".003818")
    assert binary(p, q, upper=True) < 9 * eps
    for p in (Q(".36"), Q(".44")):
        assert binary(p / 2, Q(1, 5)) > eps
    assert binary(Q(".84") / 2, Q(2, 5)) > eps
    assert Q(1, 16) - 1 - ln(Q(".32"))[1] - Q(".089") > 0
    assert -ln(Q(".32"))[1] - 1 + Q(".32") > Q(".45")
    assert 2 * Q(".105") ** 2 + Q(".03") / Q(".44") > Q(".089")
    assert Q(".03") / Q(".44") > Q(".068")
    assert Q(".36") + Q(".03") / Q(".36") - Q(1, 8) - Q(".03") / Q(".44") > Q(".249")
    a = 1 + 2 * (1 - Q(".125") / Q(".45"))
    assert Q(".068") + Q(".16") * Q(".249") - Q(".409") ** 2 / (4 * a) > Q(".09")
    assert Q(".089") - Q(".03") * Q(5, 2) > 8 * eps
    assert ln(Q(5, 2))[1] - eps < Q(5, 6) * ln(3)[0]
    print("Five-site screens pass through eight successes, fail at nine")


def entropy(keys):
    # Decimal evaluation is only for the independent entropy-chain check.
    from math import log

    counts = Counter()
    for record, weight in keys:
        counts[record] += weight
    n = sum(counts.values())
    return sum(w * log(n / w) for w in counts.values()) / n


def transcripts():
    # Use a nonuniform Alice prior, three overlapping Bob messages
    # and Alice's response which sometimes reveals S. The last choice
    # forces genuine negative signed rates, hence exercises clipping.
    triples = list(map(frozenset, combinations(range(8), 3)))
    weights = {s: 1 + (sum(s[0]) * sum(s[1])) % 5 for s in product(triples, repeat=2)}
    norm = sum(weights.values())
    assert (
        norm * (factorial(3) * factorial(5)) ** 2 * len(weights)
        == norm * factorial(8) ** 2
    )
    bob = {}
    for i, j in product(range(8), repeat=2):
        a, b = (i + j) % 4 + 1, (2 * i + j) % 3 + 1
        bob[i, j] = (a, b, 10 - a - b)
        assert min(bob[i, j]) > 0 and sum(bob[i, j]) == 10
    data = []
    pp = Counter()
    pm = Counter()
    psm = Counter()
    pxm = Counter()
    for s, u in weights.items():
        for x in product(*s):
            e = tuple(a - {i} for a, i in zip(s, x))
            for m, v in enumerate(bob[x]):
                live = 1 + (sum(s[m % 2]) + m) % 3
                for j, w in [(None, live), (s, 5 - live)]:
                    record = (s, x, e, m, j)
                    weight = u * v * w
                    data.append((record, weight))
                    pp[x] += weight
                    pm[m] += weight
                    psm[s, m] += weight
                    pxm[x, m] += weight
    total = sum(pm.values())
    assert total == 9 * 10 * 5 * norm
    for s, u in weights.items():
        for m in pm:
            conditional = sum(pxm[x, m] for x in product(*s))
            assert conditional * u * 50 <= max(pp.values()) * psm[s, m]
    # H(S|leaf)-H(E|leaf) is positive for the unrevealed branches.
    retained = []
    negative_mass = 0
    for m in pm:
        entries = [(z, w) for z, w in data if z[3] == m and z[4] is None]
        y = entropy((z[0], w) for z, w in entries) - entropy(
            (z[2], w) for z, w in entries
        )
        assert y > 0
        retained.append(y * sum(w for _, w in entries) / total)
    expanded = []
    for record, w in data:
        s, x, e, m, j = record
        if j is not None:
            negative_mass += w
        expanded.append(((s, x, e, m, j, s if j is not None else e), w))
    assert 0 < negative_mass < total

    def h(*indices):
        return entropy((tuple(z[i] for i in indices), w) for z, w in expanded)

    initial = h(0) + h(1) - h(0, 1)
    message = h(0) + h(3) - h(0, 3)
    remaining = h(1, 3) + h(3, 4, 5) - h(3) - h(1, 3, 4, 5)
    assert abs(initial - message - remaining - sum(retained)) < 2e-10
    print(
        "Clipped chain rule",
        len(data),
        "histories",
        "discarded mass",
        Q(negative_mass, total),
    )


if __name__ == "__main__":
    price()
    transfer()
    transcripts()
