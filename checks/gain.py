"""A strictly positive rate gain. Certify the full prior and signed log sum."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import lcm, prod

if not __debug__:
    raise SystemExit("Enable assertions.")

SITES = tuple(range(5))
EDGES = list(combinations(SITES, 2))
F = (1, -1, 0, 0, 0)
SMALL = ((3, 4), (0, 4))
T = Q(91, 2_000_000)
SIGNS = (1, -1)
K = 10**52


def contrast(a):
    return prod(F[i] + F[j] for i, j in a)


def correction(a):
    # Here a consists of pairs (small endpoint, large endpoint).
    terms = [{0: Q(1, 12), 2: F[j] - Q(1, 2), 3: F[k] + Q(1, 3)} for j, k in a]
    total = Q()
    for d in product((0, 2, 3), repeat=3):
        k = sum(v != 0 for v in d)
        if k:
            total += (
                (Q(4054651, 10**7) * sum(d) - 1)
                / (2**k - 1)
                * prod(vec[v] for vec, v in zip(terms, d))
            )
    return total


def component(i):
    c = SMALL[i]
    edges = list(product(c, [j for j in SITES if j not in c]))
    weights = {}
    for a in product(edges, repeat=3):
        change = -correction(a) if i else Q(121, 320) * contrast(a)
        weights[a] = 1 + T * change
    assert len(weights) == 216 and min(weights.values()) > 0
    assert sum(weights.values()) == 216
    return weights


def orbit(a):
    return tuple(sum(x < 2 for x in e) for e in a), contrast(a)


def check_orbits(laws, masses):
    # Verify actual group orbits, component masses and equality on every word.
    full = list(product(EDGES, repeat=3))
    classes = Counter(map(orbit, full))
    assert sum(classes.values()) == 1000
    actions = [
        (s, p + q)
        for s, p in zip(SIGNS, [(0, 1), (1, 0)])
        for q in permutations((2, 3, 4))
    ]
    # Check all pair multiplicities within one axis, for either prescribed swap.
    for a in EDGES:
        for s in SIGNS:
            seen = Counter(tuple(sorted(g[j] for j in a)) for z, g in actions if z == s)
            eligible = [
                b for b in EDGES if orbit((b,)) == (orbit((a,))[0], s * contrast((a,)))
            ]
            assert seen == {b: 6 // len(eligible) for b in eligible}
    # Check every 3-axis coset on a representative of every orbit.
    for key in classes:
        a = next(w for w in full if orbit(w) == key)
        for s in SIGNS:
            hist = Counter()
            for g in product(actions, repeat=3):
                if prod(z for z, _ in g) == s:
                    hist[
                        tuple(tuple(sorted(p[j] for j in e)) for (_, p), e in zip(g, a))
                    ] += 1
            target = key[0], s * key[1]
            assert sum(hist.values()) == 864 and len(hist) == classes[target]
            assert set(hist.values()) == {864 // classes[target]}
            assert all(orbit(w) == target for w in hist)
    priors = []
    for s in SIGNS:
        out = Counter()
        for i, table in enumerate(laws):
            for a, weight in table.items():
                counts, v = orbit(a)
                out[counts, s * (-1) ** i * v] += masses[i] * weight / 216
        priors.append({a: out[orbit(a)] / classes[orbit(a)] for a in full})
    assert priors[0] == priors[1]
    p = priors[0]
    assert min(p.values()) > 0 and sum(p.values()) == 1
    assert sum(p[a] * contrast(a) for a in full) == 0
    # The survivor law is no longer uniform. Price this first disclosure.
    px = Counter()
    for a in full:
        for x in product(*a):
            px[x] += p[a] / 8
    assert len(px) == 125 and sum(px.values()) == 1
    low = high = 0
    for v in px.values():
        dl, dh = log_int(v.denominator)
        nl, nh = log_int(v.numerator)
        low += v * (dl - nh)
        high += v * (dh - nl)
    assert Q(3924926, 10**6) < low / LOG2[1] - 3
    assert high / LOG2[0] - 3 < Q(3924927, 10**6)
    print("Initial mutual information, bits", format(float(low / LOG2[1] - 3), ".10f"))
    # On each lab's two marked alternatives the one-versus-two split
    # of the plus outcome contains a nonsingular 2 by 2 submatrix.
    for i in range(3):
        words = [
            tuple(
                ((j if k == i else h if k == (i + 1) % 3 else 0), 3) for k in range(3)
            )
            for j, h in product((0, 1), repeat=2)
        ]
        assert len({p[w] for w in words}) == 1
        u, v, w, z = [laws[0][tuple((j, k) for k, j in word)] for word in words]
        assert u * z != v * w
        assert [(1 + T * contrast(word)) / 2 for word in words] == [
            (1 + T) / 2,
            (1 - T) / 2,
            (1 - T) / 2,
            (1 + T) / 2,
        ]
    # All initial orbit effects, even when the true history misses.
    for a in EDGES:
        visits = Counter(tuple(sorted(g[j] for j in a)) for g in permutations(SITES))
        assert visits == dict.fromkeys(EDGES, 12)
    assert Q(1000, 120**3) * 12**3 * sum(p.values()) == 1
    for x in product(SITES, repeat=3):
        assert sum((1 + s * T * prod(F[j] for j in x)) / 2 for s in SIGNS) == 1
    return p


@cache
def log_unit(n, d):
    # Outward integer enclosure of K times ln(n/d) for 1 <= n/d <= 2.
    assert d <= n <= 2 * d
    a, b = n - d, n + d
    lo = sum((2 * K * a**i) // (i * b**i) for i in range(1, 120, 2))
    assert 2 * K * 9 < 8 * 121 * 3**121
    return lo, lo + 61


LOG2 = log_unit(2, 1)


def log_int(x):
    e = x.bit_length() - 1
    return tuple(a + e * b for a, b in zip(log_unit(x, 2**e), LOG2))


def score(laws, masses, probe):
    # Every term is measured relative to a representative cut. The sign
    # of U in those coordinates is opposite on the second template.
    weighted = [
        Q(v, 216 * 8) * p for p, table in zip(masses, laws) for v in table.values()
    ]
    den = lcm(*(w.denominator for w in weighted)) * T.denominator
    coeff = Counter()
    total = 0
    for i, table in enumerate(laws):
        rows = Counter()
        minimum = {}
        sigma = (-1) ** i * probe
        for a, value in table.items():
            for x in product(*a):
                e = tuple(j + k - y for (j, k), y in zip(a, x))
                u = prod(F[y] for y in x)
                w = den * masses[i] * value * (1 + T * sigma * u) / (216 * 8)
                assert w.denominator == 1 and w > 0
                rows[e] += w.numerator
                minimum[e] = min(minimum.get(e, w.numerator), w.numerator)
                total += w.numerator
                coeff[w.numerator] -= 2 * w.numerator
        assert len(rows) == 125
        assert all(32 * minimum[e] > rows[e] for e in rows)
        for mass in rows.values():
            coeff[mass] += 2 * mass
    assert total == den and sum(coeff.values()) == 0
    coeff[6] -= 3 * den
    low = high = 0
    for k, c in coeff.items():
        lo, hi = log_int(k)
        low += min(lo * c, hi * c)
        high += max(lo * c, hi * c)
    ratios = [Q(x, 2 * den * y) for x in (low, high) for y in LOG2]
    return min(ratios), max(ratios)


def main():
    laws = [component(i) for i in range(2)]
    m, z = [sum(v * contrast(a) for a, v in w.items()) / 216 for w in laws]
    assert m > 0 and z > 0
    masses = z / (m + z), m / (m + z)
    p = check_orbits(laws, masses)
    print(
        "Prior support, other-template mass before likelihood",
        sum(t > 0 for t in p.values()),
        float(masses[1]),
    )
    for probe in (1, 0, -1):
        lo, hi = score(laws, masses, probe)
        assert hi - lo < Q(1, 10**44)
        if probe == 1:
            assert (
                Q(478098168888563765, 10**31) < lo < hi < Q(478098168888563766, 10**31)
            )
            bank, slack = 10**30, Q(2, 10**14)
            assert lo > Q(25, 10**15) + slack + Q(1, bank)
            assert 2 * bank * slack**2 / 25 == 32
            print(
                "Gain in units of 10^-31 bits, floor and ceiling",
                lo * 10**31 // 1,
                -(-hi * 10**31 // 1),
            )
        else:
            assert hi < 0
        print(
            "Signed gain per triple, probe",
            probe,
            format(float(lo), ".12g"),
            format(float(hi), ".12g"),
        )


if __name__ == "__main__":
    main()
