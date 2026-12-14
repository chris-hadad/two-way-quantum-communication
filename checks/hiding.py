"""Costs of a hidden translation and a small physical test of the order."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

if not __debug__:
    raise SystemExit("Enable assertions.")


def log_bounds(x):
    assert isinstance(x, Q) and x >= 1
    shift = 0
    while x > 2:
        x /= 2
        shift += 1

    def ln(z):
        a = (z - 1) / (z + 1)
        lo = sum(2 * a**j / j for j in range(1, 60, 2))
        return lo, lo + 2 * a**61 / (61 * (1 - a * a))

    return tuple(b + shift * c for b, c in zip(ln(x), ln(Q(2))))


def six_cost():
    # Actual q on the four-triple experiment, with one unit 1/72 per site.
    t = Q(1, 125000)
    mu = 64 * Q(121, 320) * t
    triples = ((0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5))
    total = lo = hi = Q()
    for mask in product(range(2), repeat=6):
        a = [12 if i else 16 for i in mask]
        b = [15 if i else 14 for i in mask]
        p = (
            prod(a)
            + mu
            * sum(prod(b[i] if i in e else a[i] for i in range(6)) for e in triples)
        ) / ((1 + 4 * mu) * 72**6)
        freq = prod(2 if i else 3 for i in mask)
        ll, lh = log_bounds(1 / p)
        assert lh < 12
        total += freq * p
        lo += freq * p * ll
        hi += freq * p * lh
    assert total == 1
    d_lo = 6 * log_bounds(Q(5))[0] - hi
    d_hi = 6 * log_bounds(Q(5))[1] - lo
    assert Q(56743, 10**6) < d_lo < d_hi < Q(56744, 10**6)
    print("D of six-signal noise (nats)", float(d_lo), float(d_hi))
    copies = 10**10
    n = 6 * copies
    eps, frac = Q(1, 1000), Q(1, 2000)
    # l ln 5 is in [copies*(D-2 eps)-ln5, copies*(D-2 eps)].
    space_lo = copies * (d_lo - 2 * eps) - log_bounds(Q(5))[1]
    space_hi = copies * (d_hi - 2 * eps)
    h = frac * log_bounds(1 / frac)[1] + (1 - frac) * log_bounds(1 / (1 - frac))[1]
    assert space_lo - n * (h + frac * log_bounds(Q(4))[1]) > 10**8
    assert 2 * copies * eps**2 / 12**2 > 138 and copies * eps > 138
    # 4 exp(-138) < 10^-58. Upper-bound binary entropy by one bit.
    assert 138 > log_bounds(Q(4))[1] + 58 * log_bounds(Q(10))[1]
    err = Q(1, 10**58)
    assert (2 * copies * eps + log_bounds(Q(5))[1] + 1 + err * space_hi) / n < Q(
        334, 10**6
    )
    # h(e) <= e ln(1/e) + e. Leave more than 1.04e-14 bits per six.
    entropy_err = err * (1 + 58 * log_bounds(Q(10))[1] + n * log_bounds(Q(5))[1])
    assert entropy_err < Q(1, 10**45)
    print("n, exact marginal size, error below 10^-58", n, int(frac * n))


def small():
    # The repetition subspace {(z,z,z)} in three coordinates. Each base
    # pair is supported by cut 34. The report uses a noisy mark test on
    # the first coordinate. The small channel intentionally decodes poorly.
    sites = range(5)
    words = list(product(sites, repeat=3))
    pairs = list(combinations(sites, 2))
    f = (1, -1, 0, 0, 0)

    def density(x, z):
        return prod(3 if (i - z) % 5 >= 3 else 2 for i in x)

    def decode(x):
        # Ties by the noise representative, not by the translation.
        return max(sites, key=lambda z: (density(x, z), tuple((i - z) % 5 for i in x)))

    q = {x: density(x, 0) for x in words}
    assert sum(q.values()) == 12**3
    total = 5 * 12**3
    histories = Counter()
    survivor = Counter()
    losses = Counter()
    pre = Counter()
    cuts = {z: frozenset(((3 + z) % 5, (4 + z) % 5)) for z in sites}
    for a in product(pairs, repeat=3):
        eligible = [
            z for z in sites if all(len(side & cuts[z]) == 1 for side in map(set, a))
        ]
        pre[a] = len(eligible)
        if not eligible:
            continue
        assert sum(Q(1, pre[a]) for _ in eligible) == 1
        for x in product(*a):
            e = tuple(i + j - k for (i, j), k in zip(a, x))
            for z in eligible:
                histories[x, e, z] += 1
                survivor[x, z] += 1
                losses[e, z] += 1
    assert survivor == losses and sum(histories.values()) == total
    assert all(survivor[x, z] == density(x, z) for x in words for z in sites)
    for i in range(3):
        for label in sites:
            assert (
                sum(w for (x, z), w in survivor.items() if x[i] == label) * 5 == total
            )
    assert len(set(sum(survivor[x, z] for z in sites) for x in words)) > 1
    assert sum(pre.values()) * 2**3 == total and min(pre.values()) == 0
    assert max(pre.values()) > 1
    raw = defaultdict(Counter)
    dec = {x: decode(x) for x in words}
    errors = [0] * 5
    for (x, e, z), count in histories.items():
        errors[z] += count * (dec[x] != z)
        for s in (-1, 1):
            for mode, key in enumerate((z, dec[x])):
                raw[mode][x, e, z, s] += count * (2 + s * f[(x[0] - key) % 5])
    assert min(errors) == max(errors) and 0 < errors[0] < 12**3
    assert all(sum(hist.values()) == 4 * total for hist in raw.values())
    dist = sum(abs(w - raw[1][key]) for key, w in raw[0].items())
    assert 0 < dist <= 8 * sum(errors)
    for x in words:
        assert all(
            (dec[x] + z) % 5 == dec[tuple((i + z) % 5 for i in x)] for z in sites
        )
        assert sum(2 + s * f[(x[0] - dec[x]) % 5] for s in (-1, 1)) == 4
    print(
        "Three-axis null words, decoder error, actual total variation",
        sum(v == 0 for v in pre.values()),
        Q(errors[0], 12**3),
        Q(dist, 8 * total),
    )


if __name__ == "__main__":
    six_cost()
    small()
