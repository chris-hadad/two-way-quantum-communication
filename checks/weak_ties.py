"""Independent integer reconstruction, using standard-library Python only."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
digits = range(5)
f = (1, -1, 0, 0, 0)
n = (0, 0, 1, 2, -3)
axes = range(3)
pairs = tuple(combinations(digits, 2))
words = tuple(product(digits, repeat=3))
indices = {w: i for i, w in enumerate(words)}
F = tuple(prod(f[d] for d in w) for w in words)
Z = tuple(
    sum(n[w[i]] * prod(f[w[j]] for j in axes if j != i) for i in axes) for w in words
)
den_b = 2 * 10**29
scale = 10**70
bit_error = Q(1, 10**66)
regret_bits = Q(6, 10**48)


def report(title, mid, error, unit_exp, places=20):
    """An outward integer enclosure, printed with decimal scaling."""
    units = 10 ** (places + unit_exp)
    low = (mid - error) * units // 1
    high = -((error - mid) * units // 1)
    assert high - low <= 2

    def digits_of(x):
        whole, rest = divmod(abs(x), 10**places)
        return ("-" if x < 0 else "") + f"{whole}.{rest:0{places}d}"

    print(
        f"{title} in [{digits_of(low)}, {digits_of(high)}] e-{unit_exp} bits",
        flush=True,
    )


def gain_h(endpoints):
    rows = [
        (Q(1, 12), Q(f[j]) - Q(1, 2), Q(f[large]) + Q(1, 3)) for j, large in endpoints
    ]
    h = Q(0)
    for d in product(range(3), repeat=3):
        count = sum(i != 0 for i in d)
        if count:
            total = sum((0, 2, 3)[i] for i in d)
            h += (
                (Q(4054651, 10**7) * total - 1)
                / (2**count - 1)
                * prod(row[i] for row, i in zip(rows, d))
            )
    return h


# The canonical auxiliary cut has one positive mark and one neutral
# on its small side. The f-values of its endpoints specify H completely.
aux_patterns = {
    tuple((f[j], f[large]) for j, large in p): gain_h(p)
    for p in product(product((0, 4), (1, 2)), repeat=3)
}


def v_aux(pattern):
    return prod(a + b for a, b in pattern)


def auxiliary(t, corr):
    def raw(pattern):
        return 1 - t * aux_patterns[pattern] + t * corr * (v_aux(pattern) - Q(1, 216))

    patterns = [
        tuple((f[j], f[large]) for j, large in p)
        for p in product(product((0, 4), (1, 2, 3)), repeat=3)
    ]
    val = {p: raw(p) for p in aux_patterns}
    assert sum(val[p] for p in patterns) == 216
    z = sum(val[p] * v_aux(p) for p in patterns) / 216
    return val, z


def main_vd(endpoints):
    v = prod(f[j] + f[large] for j, large in endpoints)
    d = sum(
        (n[large] - n[j]) * prod(f[endpoints[r][1]] for r in axes if i != r)
        for i, (j, large) in enumerate(endpoints)
        if large >= 2
    )
    return v, d


def all_cuts():
    # Each elementary pair is indexed from 0 to 9.
    for small in product(pairs, repeat=3):
        marks = tuple(sum(f[a] for a in side) for side in small)
        if all(side[0] >= 2 for side in small):
            signs = (-1, 1)
        elif prod(marks):
            signs = (-prod(marks),)
        else:
            continue
        large = [tuple(a for a in digits if a not in side) for side in small]
        endpoints = tuple(
            product(*(product(j, large) for j, large in zip(small, large)))
        )
        edge_indices = tuple(
            sum(
                base * pairs.index(tuple(sorted(edge)))
                for base, edge in zip((100, 10, 1), p)
            )
            for p in endpoints
        )
        if len(signs) == 2:
            patterns = tuple(main_vd(p) for p in endpoints)
        else:
            patterns = tuple(
                tuple((s * f[j], s * f[large]) for s, (j, large) in zip(marks, p))
                for p in endpoints
            )
        assert len(set(edge_indices)) == 216
        boxes = [[] for _ in words]
        for row, p in enumerate(endpoints):
            for bx in product((0, 1), repeat=3):
                x = tuple(edge[b] for edge, b in zip(p, bx))
                e = tuple(edge[1 - b] for edge, b in zip(p, bx))
                boxes[indices[e]].append((indices[x], row))
        for e, box in zip(words, boxes):
            assert len(set(x for x, _ in box)) == len(box)
            assert len(box) == prod(3 if i in side else 2 for i, side in zip(e, small))
        yield signs, edge_indices, patterns, boxes


@lru_cache(maxsize=50000)
def near_log(num, den):
    """Return log(num/den) in units 1/scale, absolute error < 13 units."""
    a, b = num - den, num + den
    assert abs(a) * 1000 <= b
    # Twelve terms. Absolute tail <= 2e-75/(25*(1-1e-6)).
    u, v = a, b
    result = 0
    for odd in range(1, 24, 2):
        result += (2 * scale * u) // (v * odd)
        u *= a * a
        v *= b * b
    return result


def log_integer(value):
    # 150 terms. Absolute tail <= 2*2^-301/(301*(1-1/4)).
    assert value in (2, 3)
    return sum(
        (2 * scale * (value - 1) ** d) // ((value + 1) ** d * d)
        for d in range(1, 301, 2)
    )


log2, log3 = log_integer(2), log_integer(3)
box_log = {2**j * 3 ** (3 - j): j * log2 + (3 - j) * log3 for j in range(4)}


def check(name, t, k, eta, corr, tau, xi, cuts, rule="free"):
    val, z = auxiliary(t, corr)
    m = t * k * Q(8, 27)
    w = z / (z + m)
    assert Q(99, 100) < w < 1
    if name == "baseline":
        assert m == Q(11011, 2160000000)
        assert z == Q(1727434927659661, 373248000000000000)
    main = {
        (s, v, d): 1 + s * (t * k * v + 5 * eta * d)
        for s in (-1, 1)
        for v in range(-1, 2)
        for d in range(-5, 6)
    }
    assert min(min(main.values()), min(val.values())) > Q(999, 1000)
    assert max(max(main.values()), max(val.values())) < Q(1001, 1000)
    # Signed pre-Bob masses, including Alice's choice of cut.
    main = {key: x * w / (27 * 216) for key, x in main.items()}
    aux = {key: x * (1 - w) / (108 * 216) for key, x in val.items()}
    denom = lcm(*(x.denominator for x in (*main.values(), *aux.values())))

    def as_int(x):
        assert denom % x.denominator == 0
        return x.numerator * (denom // x.denominator)

    main = {key: as_int(x) for key, x in main.items()}
    aux = {key: as_int(x) for key, x in aux.items()}
    assert den_b % tau.denominator == den_b % xi.denominator == 0
    B = [int(tau * den_b) * u + int(xi * den_b) * v for u, v in zip(F, Z)]
    # Orthogonal projection of a score onto a tie subspace.
    classes = defaultdict(list)
    for i, x in enumerate(words):
        if rule == "one":
            key = (2 if x[0] == 3 else x[0], x[1], x[2])
        elif rule == "four":
            key = tuple(2 if d == 3 else d for d in x)
        elif rule == "three":
            key = tuple(min(d, 2) for d in x)
        else:
            assert rule == "free"
            key = x
        classes[key].append(i)
    for block in classes.values():
        q, r = divmod(sum(B[i] for i in block), len(block))
        assert r == 0
        for i in block:
            B[i] = q
    assert max(map(abs, B)) * 10000 < den_b
    prior = {-1: [0] * 1000, 1: [0] * 1000}
    counts = defaultdict(int)
    num = 0
    weight = 0
    orientations = 0
    g = [0] * 125
    for signs, edges, patterns, boxes in cuts:
        for s in signs:
            if len(signs) == 2:
                raw = [main[s, v, d] for v, d in patterns]
                assert (
                    10**6 * min(raw) * (den_b - max(map(abs, B)))
                    > 10 * 16 * denom * den_b
                )
                assert Q(sum(raw), denom) == w / 27
                assert sum(r * v for r, (v, d) in zip(raw, patterns)) == s * m * sum(
                    raw
                )
            else:
                raw = [aux[p] for p in patterns]
                assert Q(sum(raw), denom) == (1 - w) / 108
                assert sum(r * v_aux(p) for r, p in zip(raw, patterns)) == z * sum(raw)
            counts[s, len(signs)] += 1
            for i, q in zip(edges, raw):
                prior[s][i] += q
            for box in boxes:
                J = len(box)
                a = [raw[i] * (den_b + s * B[x]) for x, i in box]
                D = sum(a)
                weight += D
                orientations += J
                assert 32 * min(a) > D
                for (x, i), c in zip(box, a):
                    log_ratio = box_log[J] + near_log(D, J * c)
                    num += c * log_ratio
                    g[x] += s * raw[i] * log_ratio
    assert counts == {(-1, 2): 27, (1, 2): 27, (-1, 1): 108, (1, 1): 108}
    assert prior[-1] == prior[1] and sum(prior[1]) == denom and min(prior[1]) > 0
    assert weight == 16 * den_b * denom and orientations == 270 * 216 * 8
    assert min(prior[1]) * 10**6 > denom
    # Completeness on the entire Cartesian space of Alice and Bob labels.
    for i in range(1000):
        assert all(
            sum((den_b + s * b) * prior[s][i] for s in (-1, 1))
            == 2 * den_b * prior[1][i]
            for b in B
        )
    # Two labels on each axis, differing only by mark. The denominators
    # coincide. The main reply has a nonzero minor on each flattening.
    mark_words = [
        sum(m * pairs.index((d, 3)) for m, d in zip((100, 10, 1), x))
        for x in product((0, 1), repeat=3)
    ]
    assert len({prior[1][i] for i in mark_words}) == 1 and t * k > 0
    net = Q(num, weight) - Q(3, 2) * (log2 + log3)
    assert 69 * scale < 100 * log2 and 100 * (log2 + 151) < 70 * scale
    assert 0 < num < (4 * log2 - 466) * weight and abs(net) < 4 * scale
    grad = [
        Q(sum(g[i] for i in block), 16 * denom * scale) for block in classes.values()
    ]
    if name.startswith("weak") or rule != "free":
        assert sum(map(abs, grad)) + Q(466, scale) < Q(1, 10**27)
        assert abs(sum(grad)) + Q(466, scale) < Q(1, 10**60)
    if name.startswith("weak"):
        # All mark contexts. Two and three are the closest neutral names.
        for d, e in pairs:
            margin = (
                Q(759, 10**14)
                if (d, e) == (2, 3)
                else Q(4, 10**5)
                if d < 2
                else Q(3, 10**11)
            )
            for u, v in product((0, 1), repeat=2):
                assert abs(B[indices[d, u, v]] - B[indices[e, u, v]]) > margin * den_b
    return net / log2, tuple(Q(i, denom) for i in prior[1])


def certify_bounds(cuts):
    # Number of shared main boxes per sign for each edge of the Hamming graph.
    shared = defaultdict(int)
    for signs, _, _, boxes in cuts:
        if len(signs) == 2:
            for box in boxes:
                for i, j in combinations(sorted(x for x, _ in box), 2):
                    shared[i, j] += 1
    edges = [
        (i, j)
        for i, j in combinations(range(125), 2)
        if sum(a != b for a, b in zip(words[i], words[j])) == 1
    ]
    assert len(edges) == 750 and min(shared[i, j] for i, j in edges) >= 72
    # Jensen pair, path diameter, and optimization allowance in bits.
    A, cmin, G = Q(1, 10000), Q(1, 10**5), Q(1, 10**27)
    assert cmin * (1 - A) / 8 > Q(1, 10**6)
    assert 3 * 1000 * (1 + A) ** 2 < 4000
    assert ((4000 * G) ** 2 / 4 + Q(2, 10**60)) / Q(69, 100) < regret_bits
    # Ties other than site pair 2,3 and all ties involving a mark.
    factor = 4 * 72 * cmin * (1 - A) / (2 * (1 + A) ** 4)
    assert (factor * Q(3, 10**11) ** 2 - 2 * G) / Q(70, 100) > Q(18, 10**25)
    assert (factor * Q(4, 10**5) ** 2 - 2 * G) / Q(70, 100) > Q(3, 10**12)
    # Per-log error and division into bits.
    assert 2 * scale * Q(1, 1000) ** 25 < 25 * (1 - Q(1, 1000) ** 2)
    assert 2 * scale * Q(1, 2) ** 301 < 301 * Q(3, 4)
    assert (Q(466 + 3 * 151, scale) + Q(4 * 151, scale) / Q(69, 100)) / Q(
        69, 100
    ) < bit_error
    # Finite-bank constants. Pure-state surprisal belongs to [0,5].
    assert 2 * 10**55 * Q(1, 10**25) ** 2 / 25 == 8000
    assert Q(2, 10**25) / 3 + Q(4, 10**27) / 3 + Q(4, 10**27) + Q(10, 10**60) < Q(
        8, 10**26
    )


def run():
    cuts = tuple(all_cuts())
    certify_bounds(cuts)
    data = {}
    pre = (Q(454758, 10**10), Q(378128, 10**6))
    eta, corr = Q(1, 10**11), Q(3, 10000)
    tuned = (Q(4547580510346296454907596, 10**29), Q(759170852437784893, 10**29))
    other = (Q(4547581670012854131191578, 10**29), Q(759170852041891107, 10**29))
    base = Q(91, 2_000_000)
    cases = {
        "baseline": (base, Q(121, 320), 0, 0, base, 0),
        "binary uncorrected": (*pre, 0, 0, pre[0], 0),
        "binary corrected": (*pre, 0, corr, pre[0], 0),
        "weak uncorrected": (*pre, eta, 0, *other),
        "weak corrected": (*pre, eta, corr, *tuned),
    }
    for name, params in cases.items():
        data[name] = check(name, *map(Q, params), cuts)
        report(name + " above independent", data[name][0], bit_error, 14)
        if name != "baseline":
            diff = data[name][0] - data["baseline"][0]
            assert diff - 2 * bit_error > Q(34, 10**21)
            report(name + " above baseline", diff, 2 * bit_error, 20)
    for label in ("uncorrected", "corrected"):
        y, prior = data["weak " + label]
        ybin, pbin = data["binary " + label]
        assert prior == pbin and ybin - y > 2 * bit_error
        report("binary minus weak " + label, ybin - y, 2 * bit_error, 21)
        params = cases["weak " + label]
        for rule in ("one", "four", "three", "free"):
            name = rule + " " + label
            args = params if rule != "free" else (*params[:4], pre[0], 0)
            val, p = check(name, *map(Q, args), cuts, rule=rule)
            assert p == prior
            cost = y - val
            if rule == "free":
                report(
                    "same reply, deleting xi and using t " + label,
                    cost,
                    2 * bit_error,
                    23,
                )
                continue
            assert cost > Q(51, 10**26) and cost < Q(44, 10**24)
            if rule == "one":
                assert cost < Q(52, 10**26)
            elif rule == "four":
                assert cost < Q(155, 10**26)
            report(
                "same reply, optimum gap " + name,
                cost,
                2 * bit_error + regret_bits,
                {"one": 25, "four": 24, "three": 23}[rule],
            )
    return data


if __name__ == "__main__":
    run()
