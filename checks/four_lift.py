"""Check the transfer from real four-axis tables to local trees.

Run with python3 -BS four_lift.py. The table proof uses four_axis.py.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import log, prod

if not __debug__:
    raise SystemExit("Assertions are required")

SITES = tuple(1 << i for i in range(5))
PAIRS = tuple(i | j for i, j in combinations(SITES, 2))
AXES = range(4)
# Take both orientations while keeping the same lab in the first factor.
# Each threshold is stored doubled. Complementary rows must exchange thresholds.
CUTS = tuple((1 << j, 72, 11) for j in AXES) + tuple(
    (15 ^ (1 << j), 11, 72) for j in AXES
)
a, b, c, d, L = map(Q, ".0233081875 2.59067639453125 .0327957 .00504885 .00291".split())
BOUND = Q(366203, 100000)


def project(x, rows):
    return tuple(t for j, t in enumerate(x) if rows & (1 << j))


def mask(u, v):
    return sum(1 << j for j in AXES if u[j] & v[j])


def incident(u, v):
    return all(i & j for i, j in zip(u, v, strict=True))


def coefficient(pattern):
    """Bilinear part only, before the eight subtractions."""
    r = pattern.bit_count()
    column = Q(sum(pattern | (1 << j) == 15 for j in AXES), 4)
    return (a + L + (b + 198 * L) * (r == 4)
            + (c - 36 * L) * column + (d - Q(11, 2) * L) * Q(r, 4))


def physical(alpha, beta, cuts=CUTS):
    """Evaluate the crossing formula directly on physical labels."""
    patterns = Counter()
    for u, x in alpha.items():
        for v, y in beta.items():
            patterns[mask(u, v)] += x * y
    total = sum(patterns.values())
    assert total == sum(alpha.values()) * sum(beta.values())
    price = a * total + b * patterns[15]
    for j in AXES:
        row = 1 << j
        price += sum(w * (c * (m | row == 15) + d * bool(m & row))
                     for m, w in patterns.items()) / 4
    sub = Counter()
    gross = []
    for rows, k, h in cuts:
        cols = 15 ^ rows
        left, right = defaultdict(dict), defaultdict(dict)
        for u, x in alpha.items():
            left[project(u, rows)][project(u, cols)] = x
        for v, y in beta.items():
            right[project(v, cols)][project(v, rows)] = y
        signed = 0
        for i, aa in left.items():
            for j, bb in right.items():
                f = 2 * sum(aa.values()) - k * sum(
                    x for word, x in aa.items() if incident(word, j))
                g = 2 * sum(bb.values()) - h * sum(
                    y for word, y in bb.items() if incident(word, i))
                signed += f * g
                if f < 0 and g < 0:
                    sub[rows, i, j] = f * g
        gross.append(signed)
    expanded = price + L * sum(gross) / 32
    if cuts == CUTS:
        assert expanded == sum(coefficient(m) * w for m, w in patterns.items())
    return expanded - L * sum(sub.values()) / 32, sub, patterns


def all_labels():
    # Enumerate all 6,250,000 pairs using the actual occupied sets and sites.
    counts = [0] * 16
    words = tuple(product(SITES, repeat=4))
    for i, j, k, m in product(PAIRS, repeat=4):
        for x, y, z, t in words:
            counts[bool(i & x) + 2 * bool(j & y) + 4 * bool(k & z) + 8 * bool(m & t)] += 1
    assert sum(counts) == 50**4
    atoms = {}
    for m, n in enumerate(counts):
        r = m.bit_count()
        assert n == 20**r * 30**(4 - r)
        u = (3,) * 4
        v = tuple(1 if m & (1 << j) else 4 for j in AXES)
        pr, sub, _ = physical({u: 1}, {v: 1})
        assert pr == physical({v: 1}, {u: 1})[0] > 0
        assert pr == coefficient(m) - (m == 15) * L * 35 * Q(9, 2)
        assert len(sub) == 8 * (m == 15)
        atoms[r] = (float(coefficient(m)), float(pr))
    assert a + c - 35 * L == Q("-.0457461125")
    assert coefficient(7) == Q(".00001")
    assert a + d - Q(9, 2) * L == Q(".0152620375")
    # Both threshold tests are strict at uniform columns on either side.
    for total, hit in [(5, 2), (10, 4)]:
        for rows, k, h in CUTS:
            nr, nc = rows.bit_count(), 4 - rows.bit_count()
            assert k * hit**nc > 2 * total**nc
            assert h * hit**nr > 2 * total**nr
    assert a * Q(625, 16) + b + c * Q(5, 2) + d * Q(125, 8) == BOUND
    print("Label counts", counts, "bilinear and corrected atom weights", atoms)


def entropy_mass(weights):
    s = sum(weights)
    return s * log(s) - sum(w * log(w) for w in weights if w) if s else 0.0


def retained(name, alpha, beta, *, mixed_subsets=None):
    """First lab is receiver. Sum every possible retained subset on each live loss."""
    price, exact, patterns = physical(alpha, beta)
    rev, other, _ = physical(beta, alpha)
    assert price == rev
    assert exact == {(15 ^ r, j, i): w for (r, i, j), w in other.items()}
    cells = defaultdict(list)
    s, receiver, loss = Counter(), Counter(), Counter()
    for u, x in alpha.items():
        for v, y in beta.items():
            if incident(u, v):
                e = tuple(i ^ j for i, j in zip(u, v))
                assert all(z in SITES for z in e)
                cells[e].append((u, v))
                s[u] += y
                receiver[u] += x * y
                loss[e] += x * y
    assert sum(receiver.values()) == sum(loss.values()) == patterns[15]
    paid, sub, raw = Counter(), Counter(), Counter()
    expected = 0.0
    subsets = 0
    for e, edges in cells.items():
        for u, v in edges:
            for w, y in edges:
                assert mask(u, y) == sum(1 << j for j in AXES if u[j] == w[j])
                raw[u, y] += 1
        denom = prod(s[u] for u, v in edges)
        marg = Counter()
        total = 0
        for choose in product((False, True), repeat=len(edges)):
            numer = prod(beta[v] if keep else s[u] - beta[v]
                         for keep, (u, v) in zip(choose, edges))
            if not numer:
                continue
            subsets += 1
            total += numer
            prob = Q(numer, denom)
            live = [edge for keep, edge in zip(choose, edges) if keep]
            weights = [alpha[u] * s[u] for u, v in live]
            expected += float(prob) * entropy_mass(weights)
            for u, v in live:
                marg[u] += numer * s[u]
                for w, y in live:
                    paid[u, y] += prob * alpha[u] * s[w]
            for rows, k, h in CUTS:
                cols = 15 ^ rows
                zrow, tcol = Counter(), Counter()
                for u, v in live:
                    zrow[project(u, rows)] += alpha[u]
                    tcol[project(v, cols)] += s[u]
                for u, v in live:
                    i, j = project(u, rows), project(v, cols)
                    f = k * alpha[u] - 2 * zrow[i]
                    g = h * s[u] - 2 * tcol[j]
                    if f > 0 and g > 0:
                        sub[rows, i, j] += prob * f * g
        assert total == denom
        assert all(marg[u] == denom * beta[v] for u, v in edges)
    assert all(paid[u, v] == alpha[u] * beta[v] for edges in cells.values() for u, v in edges)
    assert all(w <= alpha[u] * beta[v] for (u, v), w in paid.items())
    assert all(sub[key] >= w for key, w in exact.items())
    lifted = sum(w * coefficient(mask(u, v)) for (u, v), w in paid.items()) - L * sum(sub.values()) / 32
    signed = entropy_mass(receiver.values()) - entropy_mass(loss.values())
    mass = patterns[15]
    assert lifted <= price
    # These two entropy diagnostics use floats only. No general table claim is tested here.
    assert -1e-10 <= max(0.0, signed) / mass <= expected / mass + 1e-10
    assert expected / mass <= float(lifted / mass) + 1e-10
    print(name, "hits/losses/subsets/crossings/max raw reuse",
          sum(map(len, cells.values())), len(cells), subsets, len(exact), max(raw.values()),
          "signed, expected, lifted, physical", *(round(x / mass, 8) for x in
          (signed, expected, float(lifted), float(price))))
    if mixed_subsets is not None:
        assert (sum(map(len, cells.values())), len(cells), subsets) == (144, 75, mixed_subsets)
        assert max(raw.values()) == 2 and len(patterns) == 16 and len(exact) == 235
        assert signed > 0
    return signed


def fixtures():
    # Each coordinate is a bit set. Site 0 is mask 1. Include changes on all four axes.
    axes = [(2,) * 4, (4,) * 4] + [
        tuple(4 if i == j else 2 for i in AXES) for j in AXES
    ] + [(8, 2, 2, 2), (16, 2, 2, 2)]
    alpha = {tuple(1 | i for i in x): w for x, w in zip(axes, (7, 9, 2, 5, 3, 11, 7, 1))}
    # Closing a triangle permits a miss to occur at two different losses.
    alpha[6, 3, 3, 3] = 2
    beta = {x: 1 + (j * j + 11 * j) % 23 for j, x in enumerate(product(SITES, repeat=4))}
    for x in axes:
        beta[x] += 700
    wrong = CUTS[:4] + tuple((r, h, k) for r, k, h in CUTS[4:])
    assert physical(alpha, beta, wrong)[0] != physical(alpha, beta)[0]
    for aa, bb in [(alpha, beta), (beta, alpha)]:
        base = physical(aa, bb)[0]
        part = {u: w // 2 for u, w in aa.items()}
        rest = {u: w - part[u] for u, w in aa.items()}
        assert physical(part, bb)[0] + physical(rest, bb)[0] <= base
    retained("Alice receives", alpha, beta, mixed_subsets=812)
    retained("Bob receives", beta, alpha, mixed_subsets=204)
    many = {u: 1 + i % 7 for i, u in enumerate(product((3, 6, 10, 18), repeat=4))}
    assert len(many) == 256
    assert retained("256 hits on one survivor", {(2,) * 4: 3}, many) < 0
    assert retained("16 hits on one occupation", {(3,) * 4: 1}, beta) < 0


def direction_control():
    # Three pure spectators. On the remaining flag the real output amplitudes,
    # scaled by two, are indexed by (Alice pair, Bob output, loss, squared amplitude).
    terms = [(3, 0, 1, 1), (3, 1, 0, 1), (5, 0, 2, 1),
             (5, 1, 0, 1), (6, 1, 2, 2), (6, 1, 1, 2)]

    def gram(axis):
        out = Counter()
        for x, y in product(terms, repeat=2):
            if all(x[j] == y[j] for j in range(3) if j != axis):
                assert x[3] == y[3]  # Every surviving product has identical amplitudes.
                out[x[axis], y[axis]] += x[3]
        return out

    assert gram(0) == {(3, 3): 2, (5, 5): 2, (6, 6): 4, (3, 5): 1, (5, 3): 1}
    assert gram(2) == {(0, 0): 2, (1, 1): 3, (2, 2): 3, (1, 2): 2, (2, 1): 2}
    actual = (entropy_mass([1, 3, 4]) - entropy_mass([2, 1, 5])) / 8
    proxy = (entropy_mass([2, 2, 4]) - entropy_mass([2, 3, 3])) / 8
    assert 3**3 * 4**4 < 2**2 * 5**5 and 2**4 * 4**4 > 2**2 * 3**6
    assert actual > 0 > proxy
    print("Diagonal receiver only, signed nats and classical proxy", actual, proxy)


def rates():
    def enclosed(n):
        t = Q(n - 1, n + 1)
        lo = sum(2 * t**j / j for j in range(1, 128, 2))
        return lo, lo + 2 * t**129 / (129 * (1 - t*t))

    lo2, hi2 = enclosed(2)
    lo3, hi3 = enclosed(3)
    # On two constant arrays of ones, compare the two choices of norm to 4 ln 4.
    uniform = b + 4 * c + 64 * d - 42 * L
    assert a + uniform < 8 * lo2 < 8 * hi2 < 256 * a + uniform
    print("Uniform table payments per hit, Euclidean and l1", float(a + uniform), float(256 * a + uniform))
    gap = Q(10, 3) * lo3 - BOUND
    y = BOUND / (4 * lo2)
    direct = 2 * y / 5
    split = hi3 / (8 * lo2) + y / 4
    assert gap > Q(".000010962227") and y < Q("1.320798131")
    assert direct < Q(".528319253") < lo3 / (3 * hi2)
    assert split < Q(".528319846") < lo3 / (3 * hi2)
    print("Nats, gap, bits per flag, slopes, target", BOUND, float(gap), float(y),
          float(direct), float(split), float(lo3 / (3 * hi2)))


if __name__ == "__main__":
    all_labels()
    fixtures()
    direction_control()
    rates()
