"""Exact finite adversary and positive-overlap checks. Run with Python 3."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

sites = range(5)
edges = tuple(combinations(sites, 2))
g = (-1, -1, 0, 1, 1)


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def edge(x, y):
    return (min(x, y), max(x, y))


def low_kernel(x, y):
    if x == y or max(x, y) < 2:
        return Q(0)
    return Q(1, 3) if min(x, y) < 2 else Q(1, 6)


def histories():
    # Bob's shift s aligns the second survivor with the first.
    # Alice sees the two pairs after alignment and s.
    groups = defaultdict(list)
    for x, y, e, f in product(sites, repeat=4):
        mass = low_kernel(y, f) / 100 if x != e else 0
        if not mass:
            continue
        s = (y - x) % 5
        a, b = edge(x, e), edge(y, f)
        aligned = edge(*((i - s) % 5 for i in b))
        if a == aligned:
            cuts = [r for r in edges if len(set(r) & set(a)) == 1]
            check(len(cuts) == 6, "separating cuts")
        else:
            cuts = [tuple(sorted(set(a) ^ set(aligned)))]
        for r in cuts:
            check((x in r) != (e in r) and (x in r) != ((f - s) % 5 in r), "separation")
            groups[e, f, s, r].append((x, y, a, b, mass / len(cuts)))

    out = Counter()
    for (e, f, s, r), group in groups.items():
        total = sum(row[-1] for row in group)
        # u,v are the two redrawn pairs. z is the independent fresh
        # projection of the ORIGINAL high-prior survivor.
        for (x, y, a, b, p), (w, t, u, v, q) in product(group, repeat=2):
            check((x in r) == (w in r), "common sides")
            for zed in sites:
                if zed == x:
                    continue
                z = edge(x, zed)
                out[x, y, a, b, e, f, s, r, int(x in r), u, v, z] += p * q / (4 * total)
    check(sum(out.values()) == 1 and len(out) == 8040, "history mass")
    return out


def series(x):
    # log x for 1 <= x <= 2. The upper error is less than 10^-15.
    check(1 <= x <= 2, "argument")
    u = (x - 1) / (x + 1)
    return sum(2 * u**j / j for j in range(1, 31, 2))


unit = 10**15
check(18 * unit < 31 * 8 * 3**31, "tail")
log2lo = series(Q(2))


@lru_cache(None)
def log_ratio_bounds(x):
    # Directed integer bounds on -log x in units of 10^-15.
    check(0 < x <= 1, "probability")
    k = 0
    while x < 1:
        x *= 2
        k += 1
    estimate = (k * log2lo - series(x)) * unit
    return estimate // 1 - 1, estimate // 1 + k + 1


def test_adversary():
    law = histories()
    labels = "xyabefsrduvz"
    total = lcm(*(mass.denominator for mass in law.values()))
    atoms = [(row, int(mass * total)) for row, mass in law.items()]
    check(sum(count for _, count in atoms) == total, "integer masses")

    @lru_cache(None)
    def entropy(key):
        positions = tuple(labels.index(ch) for ch in key)
        counts = Counter()
        for row, count in atoms:
            counts[tuple(row[i] for i in positions)] += count
        lower = upper = 0
        for count, mult in Counter(counts.values()).items():
            lo, hi = log_ratio_bounds(Q(count, total))
            lower += count * mult * lo
            upper += count * mult * hi
        return Q(lower, total * unit), Q(upper, total * unit)

    def H(key):
        return entropy("".join(sorted(set(key))))

    def evaluate(*terms):
        lower = upper = Q(0)
        for sign, key in terms:
            a, b = H(key)
            lower += sign * (a if sign > 0 else b)
            upper += sign * (b if sign > 0 else a)
        return lower, upper

    def mi(a, b, c=""):
        return [(1, a + c), (1, b + c), (-1, c), (-1, a + b + c)]

    def negate(seq):
        return [(-sign, key) for sign, key in seq]

    def report(name, expression, lo, hi):
        lower, upper = evaluate(*expression)
        check(Q(lo) < lower <= upper < Q(hi), name)
        print(f"{name} in ({lo}, {hi})")

    report(
        "actual orientation",
        [(1, "dabsrz"), (-1, "absrz")],
        ".04332169878",
        ".04332169879",
    )
    report(
        "redrawn orientation",
        [(1, "duvsrz"), (-1, "uvsrz")],
        ".09377604947",
        ".09377604949",
    )
    report(
        "high first gap",
        mi("x", "uvr", "sz") + negate(mi("x", "b", "sa")),
        "-.19146160665",
        "-.19146160663",
    )
    report("Y", [(1, "xyefsr"), (-1, "efsr")], ".91245163194", ".91245163196")
    # Let A=(a,b), B=(u,v), V=z, O=x and N=y.
    delta = mi("ab", "s") + mi("xy", "uvr", "s")
    low = mi("b", "s") + mi("y", "uvr", "s")
    fresh = mi("z", "uvsr")
    penalty = mi("a", "y", "bs")
    back = mi("z", "y", "uvsr") + mi("x", "uvr", "szy")
    report(
        "N first identity residual",
        delta + negate(low + fresh + back) + penalty,
        "-1e-11",
        "1e-11",
    )
    report("N first overlap", penalty, ".51986038541", ".51986038543")
    report("N first rebate", back, ".72000000000", ".72200000000")
    check(
        all((row[1] - row[0]) % 5 == row[6] for row, _ in atoms),
        "zero remaining high information",
    )


def test_injective_reply():
    cuts = set()
    for a in edges:
        shift = 1 if a[1] - a[0] in (1, 4) else 2
        cut = edge(*((x + shift) % 5 for x in a))
        check(len(set(a) & set(cut)) == 1, "separating code")
        cuts.add(cut)
    check(len(cuts) == 10, "injective code")
    # Conditional on s and the second edge, the survivor has two
    # equally likely choices. The independent z distinguishes with
    # probability 3/4. With both edges observed, there are two choices
    # only on the event that the aligned first and second edges coincide.
    coincidence = sum(
        low_kernel(y, f) / 100
        for x, y, e, f in product(sites, repeat=4)
        if x != e and (f - y) % 5 == (e - x) % 5
    )
    check(coincidence == Q(1, 4), "ambiguity mass")
    check(coincidence * Q(3, 4) == Q(3, 16), "injective rebate")
    print("injective reply  rebate (3/16) log 2  penalty (3/4) log 2")


def test_paid_overlap():
    # m(edge) is the conditional mean of the site score on that edge.
    m = {a: Q(g[a[0]] + g[a[1]], 2) for a in edges}
    second = sum(v * v for v in m.values()) / 10
    variance = sum(
        Q(2, 5) * low_kernel(x, y) * Q((g[x] - g[y]) ** 2, 4) for x, y in edges
    )
    check(second == Q(3, 10) and variance == Q(19, 30), "score moments")
    theta = Q(1, 20)
    lower = theta**2 * second * variance / 2
    upper = lower / (1 - theta**2)
    check(lower == Q(19, 80000) and upper == Q(19, 79800), "overlap bounds")
    check(upper < Q("0.001080") - Q(".000780492"), "high surplus pays overlap")
    check(theta**2 * Q(4, 5) ** 2 / 2 == Q(".0008"), "generic bound too large")
    # With only this bit the side-size bound works even without
    # assuming any numerical low-prior late certificate.
    check(3**37 > 2**57 and 3**100 > 4**63, "side-size comparison")
    print("positive overlap in [19/80000, 19/79800]")
    theta = Q(1, 50)
    check(theta**2 / (2 * (1 - theta**2)) < Q(".000200081"), "noisy cross bit")
    check(Q(".001080") - Q(".000780492") > Q(".000200081"), "cross budget")
    print("arbitrary local reports plus a cross bit at bias 0.02 pass the overlap test")


if __name__ == "__main__":
    test_adversary()
    test_injective_reply()
    test_paid_overlap()
