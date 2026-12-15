"""Integer verification of the single-cut solution and strict unused-cut bounds."""

from one_cut import onecut, data, update, reps, base, N, np
from decimal import Decimal, localcontext
from itertools import product, combinations, permutations
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


# Reconstruct original ordered orientations, without tensor arrays.
sites = range(5)
edges = list(combinations(sites, 2))
cuts = list(combinations(sites, 1)) + edges
support = [[j for j, (x, y) in enumerate(edges) if (x in c) != (y in c)] for c in cuts]
labels = list(product(range(10), repeat=3))
primary = (5, 5, 5)


def compatible(c):
    return [100 * a + 10 * b + d for a, b, d in product(*(support[k] for k in c))]


def terms(a):
    i, j, k = labels[a]
    out = [[], []]
    f = (1, 1, -1, -1, 0)
    g = (1, 1, -1, 0, -1)
    for p, q, r in product((0, 1), repeat=3):
        x, y, z = edges[i][p], edges[j][q], edges[k][r]
        e = 25 * edges[i][1 - p] + 5 * edges[j][1 - q] + edges[k][1 - r]
        val = f[x] * f[y] * f[z] + g[x] * g[y] * g[z]
        for s, h in enumerate((2 + val, 2 - val)):
            if h:
                out[s].append((e, h))
    return out


events = [terms(a) for a in range(1000)]
counts = [[sum(h for e, h in row) for row in pair] for pair in events]
assert {j for j, c in enumerate(counts) if 0 in c} == {0}
assert counts[0] == [32, 0]
assert all(sum(c) == 32 for c in counts)
main = compatible(primary)
assert len(main) == 216 and main == list(base)


def kind(a):
    lo = [edges[j][1] for j in labels[a]]
    return (lo.count(2), min(lo.count(3), lo.count(4)))


types = {kind(a): a for a in main}
assert len(types) == 6


def candidate():
    # Decimal is used only to generate six integers.
    with localcontext() as ctx:
        ctx.prec = 45
        q = {j: Decimal(1) / 216 for j in types}
        multiplicity = Counter(map(kind, main))
        for _ in range(100):
            y = defaultdict(Decimal)
            for a in main:
                for s in range(2):
                    for e, h in events[a][s]:
                        y[s, e] += q[kind(a)] * h
            score = {
                k: sum(
                    h * (y[s, e] / (q[k] * h)).ln()
                    for s in range(2)
                    for e, h in events[a][s]
                )
                / 32
                for k, a in types.items()
            }
            if max(score.values()) - min(score.values()) < Decimal("1e-37"):
                break
            t = {k: q[k] * (score[k] * Decimal("1.5")).exp() for k in types}
            den = sum(multiplicity[k] * t[k] for k in types)
            q = {k: v / den for k, v in t.items()}
        return {a: int(q[kind(a)] * 10**36) for a in main}


# Scale of every logarithm enclosure. All analytical inequalities below use bits.
P = 1 << 108
L = 40
assert 2 * P * 9 < 8 * (2 * L + 1) * 3 ** (2 * L + 1)


def logarithm(u, v):
    # Floor each of 40 terms for ln(u/v) when 1 <= u/v <= 2.
    assert v <= u <= 2 * v
    a, b = u - v, u + v
    return sum(2 * P * a**j // (j * b**j) for j in range(1, 2 * L, 2))


ln2 = logarithm(2, 1)


def normalize(y, x):
    assert y >= x > 0
    n = y.bit_length() - x.bit_length()
    if y < x << n:
        n -= 1
    return n, x << n


@lru_cache(maxsize=None)
def log_interval(y, x):
    n, d = normalize(y, x)
    z = logarithm(y, d)
    return n * P + P * z // (ln2 + L + 1), n * P + (P * (z + L + 1) + ln2 - 1) // ln2


# Faster unconditional upper bound for inactive cuts. Use a grid point and
# ln(1+t) <= t to avoid calling the long series for each orientation.
GRID = 4096


@lru_cache(maxsize=None)
def grid(j):
    return logarithm(j, GRID) + L + 1


def log_cap(y, x):
    n, d = normalize(y, x)
    j, r = divmod(y * GRID, d)
    lnupper = grid(j) + (r * P + j * d - 1) // (j * d)
    return n * P + (lnupper * P + ln2 - 1) // ln2


def primary_proof(q):
    total = sum(q.values())
    lower = {}
    upper = {}
    for s in range(2):
        sums = defaultdict(int)
        for a in main:
            for e, h in events[a][s]:
                sums[e] += h * q[a]
        for a in main:
            row = [(h, log_interval(sums[e], q[a] * h)) for e, h in events[a][s]]
            lower[s, a] = sum(h * x[0] for h, x in row)
            upper[s, a] = sum(h * x[1] for h, x in row)
    lo = Fraction(sum(q[a] * (lower[0, a] + lower[1, a]) for a in main), 32 * P * total)
    hi = Fraction(max(upper[0, a] + upper[1, a] for a in main), 32 * P)
    assert lo <= hi and hi - lo < Fraction(1, 10**28)
    assert min(q.values()) * 300 > total
    # From Pinsker, each node-to-row ratio discrepancy is bounded by
    # (16 or 8)*300*sqrt(2*gap). Connect with two row and two column steps.
    err = Fraction(1, 10**8)
    assert (48 * 300) ** 2 * 2 * (hi - lo) < err**2
    assert (2 * err / (1 - err)) * 2 < Fraction(1, 10**6)

    # A nonzero determinant between the first two low endpoints, third fixed at 2.
    def qlow(x, y, z):
        return q[
            100 * edges.index((0, x)) + 10 * edges.index((0, y)) + edges.index((0, z))
        ]

    diagonal = qlow(2, 2, 2) * qlow(3, 3, 2)
    off = qlow(2, 3, 2) * qlow(3, 2, 2)
    assert diagonal * (1 + err) ** 2 < off * (1 - err) ** 2
    return lo, hi, lower, err


def cover():
    # Partition all 3,375 cut triples by explicit bijections on the original sites.
    # Every generated action permutes tuples, preserving both signal likelihoods.
    covered = set()
    classes = []
    for c in sorted(product(range(15), repeat=3)):
        if c in covered:
            continue
        orbit = set()
        for perm in permutations(range(3)):
            for flip in (0, 1):
                for swaps in product((0, 1), repeat=3):
                    transformed = []
                    for i, b in enumerate(swaps):
                        p = (b, 1 - b, 2, 3 + flip, 4 - flip)
                        transformed.append(
                            cuts.index(tuple(sorted(p[x] for x in cuts[c[perm[i]]])))
                        )
                    orbit.add(tuple(transformed))
        assert min(orbit) == c and not orbit.intersection(covered)
        if c == primary:
            assert orbit == {primary}
        covered.update(orbit)
        classes.append((c, len(orbit)))
    assert len(covered) == 15**3
    assert [c for c, n in classes] == reps()
    return classes


def unused(s, classes, lo, lower):
    # Choose positive predictions. All subsequent calculations are integer bounds.
    _, R, ex = onecut()
    lam = np.full(1000, R)
    lam[base] = ex[s] * 32 / N[s, base]
    d = data(s)
    z, _ = update(d, lam, 30)
    i = 0
    worst = Fraction(-999)
    total = 0
    for k, (c, mult) in enumerate(classes):
        rows = {}
        for a in compatible(c):
            n = counts[a][s]
            if not n:
                continue
            assert d[0][i] == a and d[1][i] == k
            rows[a] = 1 + int(float(z[i]) * (1 << 80)) // n
            i += 1
        if c == primary:
            continue
        total += mult * len(rows)
        sums = defaultdict(int)
        for a, t in rows.items():
            assert t > 0
            for e, h in events[a][s]:
                sums[e] += h * t
        for a, t in rows.items():
            n = counts[a][s]
            cap = Fraction(
                sum(h * log_cap(sums[e], h * t) for e, h in events[a][s]), n * P
            )
            ref = Fraction(lower[s, a], n * P) if (s, a) in lower else lo
            worst = max(worst, cap - ref)
    assert len(z) == i
    assert total == 1000 * 8**3 - 216 - (8**3 if s == 1 else 0)
    # Strict margins before the change from trial to exact prices.
    margin = Fraction((68825, 137205)[s], 10**6)
    assert worst < -margin
    assert margin - Fraction(1, 10**6) > Fraction(68, 1000)
    return {"unused_input_cut_pairs": total, "largest_excess_upper": ceiling(worst, 10)}


def ceiling(q, n):
    return str((q * 10**n).__ceil__()) + "e-" + str(n)


def floor(q, n):
    return str((q * 10**n).__floor__()) + "e-" + str(n)


def interval(x, y, n):
    return [floor(x, n), ceiling(y, n)]


if __name__ == "__main__":
    q = candidate()
    lo, hi, lower, err = primary_proof(q)
    classes = cover()
    terms = [unused(s, classes, lo, lower) for s in range(2)]
    lower_log, u = log_interval(6, 1)
    assert Fraction(3 * lower_log, 2 * P) > hi
    result = {
        "common_value": interval(lo, hi, 27),
        "omission": interval(
            Fraction(3 * lower_log, 2 * P), Fraction(3 * u, 2 * P), 27
        ),
        "cut_orbits": len(classes),
        "unused_positive_negative": terms,
        "main_denominator": sum(q.values()),
        "relative_radius": str(err),
        "numerator_by_type": {str(k): q[a] for k, a in types.items()},
    }
    expected = json.loads(Path(__file__).with_name("one-cut.json").read_text())
    if result != expected:
        raise ValueError("Recheck the optimum, cut counts and recorded price margins")
    print("Optimized sign, early and late", result["common_value"])
    print("Other cut bounds", result["unused_positive_negative"])
