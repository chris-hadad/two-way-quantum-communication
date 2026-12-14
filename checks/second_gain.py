"""Standalone finite check. Run with ordinary Python 3.10+ on one thread."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import lcm, prod

if not __debug__:
    raise SystemExit("Enable assertions.")


f = (1, -1, 0, 0, 0)
t = F(91, 2000000)
c = F(121, 320)
h = F(4054651, 10000000)
sites = tuple(range(5))
pairs = list(combinations(sites, 2))
orientations = list(product((0, 1), repeat=3))


def value(word):
    return prod(f[j] + f[large_endpoint] for j, large_endpoint in word)


def other_perturbation(word):
    factors = [
        {0: F(1, 12), 2: f[j] - F(1, 2), 3: f[large_endpoint] + F(1, 3)}
        for j, large_endpoint in word
    ]
    result = F(0)
    for d in product((0, 2, 3), repeat=3):
        k = sum(i != 0 for i in d)
        if k:
            term = prod(row[i] for row, i in zip(factors, d))
            result += term * (h * sum(d) - 1) / (2**k - 1)
    return result


def law(small, sign):
    endpoints = list(product(small, sorted(set(sites) - set(small))))
    weights = {}
    for word in product(endpoints, repeat=3):
        a = c * value(word) if sign == 1 else -other_perturbation(word)
        weights[word] = 1 + t * a
    norm = sum(weights.values())
    assert len(weights) == norm == 216 and min(weights.values()) > 0
    print("raw weight range", min(weights.values()), max(weights.values()))
    return {word: p / norm for word, p in weights.items()}


def mean(distribution):
    return sum(p * value(a) for a, p in distribution.items())


main = law((3, 4), 1)
other = law((0, 4), -1)
m, z = mean(main), mean(other)
assert m == t * c * F(8, 27) and m > 0 and z > 0
w = z / (m + z)
print("m, z, main mass, other mass", m, z, w, 1 - w)
components = [(main, w, 1), (other, 1 - w, -1)]


def check_marginals():
    # Enumerate the actual product permutations, with no symmetry reduction.
    group = [
        (p + q, 1 if p[0] == 0 else -1)
        for p in permutations((0, 1))
        for q in permutations((2, 3, 4))
    ]
    pair_ids = {pair: i for i, pair in enumerate(pairs)}
    maps = {
        (g, p): pair_ids[tuple(sorted((g[p[0]], g[p[1]])))]
        for g, _ in group
        for p in permutations(sites, 2)
    }
    denominator = lcm(
        *(
            int((mass * p).denominator)
            for dist, mass, _ in components
            for p in dist.values()
        )
    )
    reply = {s: [0] * 1000 for s in (-1, 1)}
    cosets = Counter()
    for (g, r), (k, u), (last_perm, v) in product(group, repeat=3):
        parity = r * u * v
        cosets[parity] += 1
        for dist, mass, sign in components:
            out = reply[sign * parity]
            for (a, b, d), p in dist.items():
                wid = 100 * maps[g, a] + 10 * maps[k, b] + maps[last_perm, d]
                out[wid] += int(denominator * mass * p)
    assert cosets == {-1: 864, 1: 864}
    assert reply[1] == reply[-1] and sum(reply[1]) == denominator * 864
    assert min(reply[1]) > 0
    print(
        "equal marginals, positive words",
        len(reply[1]),
        "minimum",
        F(min(reply[1]), denominator * 864),
    )


def scores(distribution, sign):
    # For each fixed oriented cut the opposite-side tuple y can be
    # projected on Alice. The Schmidt weights are row-normalized over x.
    entropy, dimension = Counter(), Counter()
    for orient in orientations:
        rows = Counter()
        cells = {}
        size = prod(2 + i for i in orient)
        for word, p in distribution.items():
            x = tuple(a[i] for a, i in zip(word, orient))
            y = tuple(a[1 - i] for a, i in zip(word, orient))
            cell = p * (1 + sign * t * prod(f[j] for j in x)) / 8
            assert cell > 0 and (y, x) not in cells
            cells[y, x] = cell
            rows[y] += cell
        assert len(cells) == 216 and size * len(rows) == 216
        for (y, x), p in cells.items():
            entropy[rows[y] / p] += p
            dimension[F(size)] += p
    assert sum(entropy.values()) == 1 + sign * t * mean(distribution) / 8
    assert sum(entropy.values()) == sum(dimension.values())
    return entropy, dimension


S = 10**45
N = 48
assert 9 * S < 4 * (2 * N + 1) * 3 ** (2 * N + 1)


def log_reduced(a, b):
    # Return scaled lower and upper integers bounding ln(a / b).
    assert b <= a <= 2 * b
    p, q = a - b, a + b
    low = sum((2 * S * p**j) // (j * q**j) for j in range(1, 2 * N, 2))
    # Each floor loses less than one unit. The tail costs < 1 unit
    # by summing a geometric bound with (p/q)^2 <= 1/9.
    return low, low + N + 1


log2 = log_reduced(2, 1)


@cache
def log_interval(ratio):
    a, b = ratio.numerator, ratio.denominator
    assert a >= b > 0
    k = 0
    while a >= 2 * b:
        b *= 2
        k += 1
    lo, hi = log_reduced(a, b)
    return lo + k * log2[0], hi + k * log2[1]


def interval(*terms, bits=False):
    lo = hi = F(0)
    for factor, counter in terms:
        for r, mass in counter.items():
            a, b = log_interval(r)
            weight = factor * mass
            lo += min(weight * a, weight * b)
            hi += max(weight * a, weight * b)
    if bits:
        quotients = [n / d for n in (lo, hi) for d in log2]
        return min(quotients), max(quotients)
    return lo / S, hi / S


def display(name, bounds, digits=31):
    def fixed(n):
        whole, remainder = divmod(abs(n), 10**digits)
        return ("-" if n < 0 else "") + str(whole) + "." + str(remainder).zfill(digits)

    lo, hi = bounds
    assert lo <= hi
    print(
        name,
        "[",
        fixed((lo * 10**digits) // 1),
        ",",
        fixed(-((-hi * 10**digits) // 1)),
        "]",
    )


if __name__ == "__main__":
    check_marginals()
    # A uniform independently crossing fixed cut with Bob's bias disabled.
    control_E, control_D = scores(dict.fromkeys(main, F(1, 216)), 0)
    assert (
        control_E
        == control_D
        == {F(8): F(1, 8), F(12): F(3, 8), F(18): F(3, 8), F(27): F(1, 8)}
    )
    dist_scores = [scores(dist, s) for dist, mass, s in components]
    assert (
        sum(
            mass * sum(score[0].values())
            for (_, mass, _), score in zip(components, dist_scores)
        )
        == 1
    )
    E = [(w, dist_scores[0][0]), (1 - w, dist_scores[1][0])]
    D = [(w, dist_scores[0][1]), (1 - w, dist_scores[1][1])]
    ref = (F(3, 2), {F(6): F(1)})
    minus_ref = (-ref[0], ref[1])
    display("dimension change, nats", interval(*D, minus_ref))
    display("entropy deficit, nats", interval(*D, *((-u, a) for u, a in E)))
    delta = interval(*E, minus_ref)
    display("net, nats", delta)
    bits = interval(*E, minus_ref, bits=True)
    display("net, bits", bits)
    assert (
        F(478098168888563765, 10**31)
        < bits[0]
        <= bits[1]
        < F(478098168888563766, 10**31)
    )
    display("reference, bits", interval(ref, bits=True))
    display("new, bits", interval(*E, bits=True))
    quadratic = [
        F(8, 27) * t * t * ((9 * F(log_bound, S) - 1) * c / 8 - (7 * c * c + 1) / 16)
        for log_bound in log_interval(F(3, 2))
    ]
    display("quadratic forecast, nats", quadratic)
    assert 0 < delta[0] < delta[1] < quadratic[0]
