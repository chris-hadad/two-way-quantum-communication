"""Enumerate the named-site experiments and bound the spectra after erasure."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import isqrt, prod
import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Enable assertions and omit arguments")


# All logarithms are bounded by rational intervals. Use base two for yields.
SCALE = 10**42


def ln_interval(n, d):
    """Enclose ln(n/d) in units of 1/SCALE for 1 <= n/d <= 2."""
    assert 0 < d <= n <= 2 * d
    u, v = n - d, n + d
    lo, hi = u * SCALE // v, -(-u * SCALE // v)
    lower = upper = 0
    for j in range(1, 102, 2):
        lower += 2 * lo // j
        upper -= -2 * hi // j
        lo, hi = lo * u**2 // v**2, -(-hi * u**2 // v**2)
    # Twice the omitted odd series is at most (9/4) * (1/3)^103.
    assert 9 * SCALE < 4 * 3**103
    return lower, upper + 1


LN2_LO, LN2_HI = ln_interval(2, 1)


@cache
def surprise(p):
    """Enclose -log2(p) after exact removal of a power of two."""
    assert 0 < p <= 1
    n, d = p.denominator, p.numerator
    k = n.bit_length() - d.bit_length()
    if d << k > n:
        k -= 1
    lo, hi = ln_interval(n, d << k)
    return k + Q(lo, LN2_HI), k + Q(hi, LN2_LO)


def show(label, lo, hi):
    """Print endpoints rounded outwards to 14 places."""
    assert 0 <= lo <= hi and hi - lo < Q(1, 10**30)
    d = 10**14

    def render(k):
        return f"{k // d}.{k % d:014d}"

    print(label, render(lo * d // 1), render(-(-hi * d // 1)))


SITES = range(5)
COLORS = range(3)
COLOR = (0, 1, 1, 2, 2)
NAMES = ((0,), (1, 2), (3, 4))
PAIRS = tuple(combinations(SITES, 2))
WORDS = tuple(product(PAIRS, repeat=2))
SURVIVORS = tuple(product(SITES, repeat=2))
SIDES = tuple((i,) for i in SITES) + PAIRS
PLUS = ((1, 2), (2, 0), (0, 1))
MINUS = tuple(a[::-1] for a in PLUS)
DELTA = Q(1, 10**8)
EPS = Q(1, 10**7)


def crosses(pair, side):
    return len(set(pair) & set(side)) == 1


CUTS = {
    a: tuple(
        r for r in product(SIDES, repeat=2) if all(crosses(e, c) for e, c in zip(a, r))
    )
    for a in WORDS
}


def lesser(a):
    return tuple((e[0],) for e in a)


def added(a, s):
    if s != 2:
        return lesser(a)
    return tuple(next(c for c in PAIRS if c not in NAMES and crosses(e, c)) for e in a)


def cycle(mode, eps):
    """Return omission weights times reply kernels, and the report table."""
    rules = {}
    for sign, words in ((1, PLUS), (-1, MINUS)):
        for i, a in enumerate(words):
            w = Q(2 if sign > 0 else 1, 9)
            if mode == "silent":
                row = (
                    {PLUS[j]: w / 2 for j in COLORS if j != i}
                    if sign > 0
                    else {PLUS[i]: w}
                )
                rules[a] = (row,)
            else:
                replies = [a[::-1] if s == i else words[s] for s in COLORS]
                rules[a] = tuple(
                    {replies[s]: w * (1 - eps), replies[(s + 1) % 3]: w * eps}
                    for s in COLORS
                )
    reports = {}
    for i, j in product(COLORS, repeat=2):
        if mode == "silent":
            reports[i, j] = (Q(1),)
        else:
            reports[i, j] = tuple(
                (1 - eps) * Q(2 if s in (i, j) else int(i == j), 4) + eps / 3
                for s in COLORS
            )
    return rules, reports


def binary():
    """A feasible witness. Each reply row includes the omission mass."""
    x, z, w, f, g, h, j, a, b = map(
        Q,
        (
            ".234007658679935",
            ".186740518587638",
            ".13262565177978",
            ".00209370287108019",
            ".000465370252631857",
            ".00115220107930659",
            ".00090708056360262",
            ".488451323399107",
            ".480124146484429",
        ),
    )
    y, p, t = Q(1, 3) - x, Q(2, 3) - x - z, x - w
    rules = {
        (1, 2): ({(0, 1): x - f, (2, 1): f}, {(2, 0): x}),
        (2, 1): ({(1, 0): g, (1, 2): y - g}, {(0, 2): y}),
        (2, 0): ({(1, 1): z}, {(0, 2): z}),
        (0, 2): ({(1, 1): w}, {(2, 0): w}),
        (0, 1): ({(1, 0): h, (1, 2): p - h}, {(2, 0): p}),
        (1, 0): ({(0, 1): t - j, (2, 1): j}, {(0, 2): t}),
    }
    first = {(0, 0): a, (2, 2): b, (0, 2): Q(1), (2, 0): Q(1)}
    reports = {
        u: (first.get(u, Q(0)), 1 - first.get(u, Q(0)))
        for u in product(COLORS, repeat=2)
    }
    return rules, reports


def instruments(mode):
    assert mode in ("ideal", "trial", "silent", "binary")
    d, eps = (DELTA, EPS) if mode == "trial" else (Q(0), Q(0))
    rules, report = binary() if mode == "binary" else cycle(mode, eps)
    mass = {a: sum(rows[0].values()) for a, rows in rules.items()}
    assert set(mass) == set(PLUS + MINUS) and sum(mass.values()) == 1
    assert sum(mass[a] for a in PLUS) == Q(2, 3)
    assert mass[PLUS[0]] + mass[MINUS[0]] == Q(1, 3)
    assert all(
        sum(row.values()) == mass[a] and min(row.values()) >= 0
        for a, rows in rules.items()
        for row in rows
    )
    b = {x: report[tuple(COLOR[i] for i in x)] for x in SURVIVORS}
    pi, replies = {}, {}
    for a in WORDS:
        occupied = [{COLOR[i] for i in pair} for pair in a]
        scale = Q(0)
        if all(len(z) == 2 for z in occupied):
            omission = tuple(3 - sum(z) for z in occupied)
            if omission in mass:
                scale = (1 - d) / prod(len(NAMES[i]) for z in occupied for i in z)
        pi[a] = d / 100 + (scale * mass[omission] if scale else 0)
        for s in range(len(b[0, 0])):
            row = Counter()
            if scale:
                for cut, m in rules[omission][s].items():
                    row[tuple(NAMES[k] for k in cut)] += m * scale
            if d:
                row[added(a, s)] += d / 100
            assert sum(row.values()) == pi[a]
            replies[a, s] = (
                {r: v / pi[a] for r, v in row.items() if v}
                if pi[a]
                else {lesser(a): Q(1)}
            )
    check(pi, b, replies)
    return pi, b, replies


def check(pi, b, replies):
    assert set(pi) == set(WORDS) and sum(pi.values()) == 1 and min(pi.values()) >= 0
    assert set(b) == set(SURVIVORS)
    count = len(b[0, 0])
    assert all(
        len(row) == count and min(row) >= 0 and sum(row) == 1 for row in b.values()
    )
    assert set(replies) == set(product(WORDS, range(count)))
    for (a, s), row in replies.items():
        assert (
            sum(row.values()) == 1
            and min(row.values()) >= 0
            and set(row) <= set(CUTS[a])
        )


def timing(pi, b, replies, omit):
    """Average the reply over reports and all four orientations at each pair word."""
    early = {}
    for a in WORDS:
        row = Counter()
        for x in product(*a):
            for s, weight in enumerate(b[x]):
                for r, chance in replies[a, s].items():
                    row[r] += weight * chance / 4
        for s in range(1 if omit else len(b[0, 0])):
            early[a, s] = row
    return pi, ({x: (Q(1),) for x in b} if omit else b), early


def measure(pi, b, replies):
    check(pi, b, replies)
    rows = defaultdict(Counter)
    for a in WORDS:
        for x in product(*a):
            e = tuple(sum(pair) - i for pair, i in zip(a, x))
            for s, weight in enumerate(b[x]):
                for r, chance in replies[a, s].items():
                    m = pi[a] * weight * chance / 4
                    if m:
                        assert all((i in c) != (j in c) for i, j, c in zip(x, e, r))
                        assert x not in rows[s, r, e]
                        rows[s, r, e][x] = m
    assert sum(sum(row.values()) for row in rows.values()) == 1
    return rows


def entropy(weights):
    m = sum(weights)
    lo = hi = Q(0)
    for w in weights:
        if w:
            a, b = surprise(w / m)
            lo += w * a
            hi += w * b
    return lo, hi


def verify(tag, bounds, floor):
    show(tag, *bounds)
    unit = Q(1, 10 ** len(floor.split(".")[1]))
    assert Q(floor) < bounds[0] <= bounds[1] < Q(floor) + unit


def pure(tag, rows, counts, floor):
    assert (len(rows), sum(map(len, rows.values()))) == counts
    bounds = tuple(map(sum, zip(*(entropy(row.values()) for row in rows.values()))))
    verify(tag, bounds, floor)
    return bounds


def root(x):
    k = isqrt(x.numerator * SCALE**2 // x.denominator)
    return Q(k, SCALE), Q(k + 1, SCALE)


def eigenvalue(block):
    assert 1 <= len(block) <= 2
    if len(block) == 1:
        return Q(0), Q(0)
    u, v = block
    a, b = sum(u.values()), sum(v.values())
    if all(u[x] * b == v[x] * a for x in u.keys() | v.keys()):
        return Q(0), Q(0)
    lo = hi = Q(0)
    for x in u.keys() & v.keys():
        i, j = root(u[x] * v[x])
        lo, hi = lo + i, hi + j
    small = (1 - root((a - b) ** 2 + 4 * hi**2)[1] / (a + b)) / 2
    large = (1 - root((a - b) ** 2 + 4 * lo**2)[0] / (a + b)) / 2
    assert 0 < small <= large <= Q(1, 2)
    return small, large


def erase(rows):
    blocks = defaultdict(list)
    for (s, r, e), row in rows.items():
        blocks[r, e].append(row)
    ranks = Counter()
    diag = [Q(0), Q(0)]
    cost = [Q(0), Q(0)]
    for block in blocks.values():
        diagonal = Counter()
        for row in block:
            diagonal.update(row)
        m = sum(diagonal.values())
        d = entropy(diagonal.values())
        eigen = eigenvalue(block)
        ranks[len(block), 1 + int(eigen[0] > 0)] += 1
        for i, t in enumerate(eigen):
            diag[i] += d[i]
            cost[i] += m * entropy((t, 1 - t))[i]
    assert ranks == {(1, 1): 144, (2, 1): 230, (2, 2): 100}
    verify("Erased diagonal", diag, "2.21746998827530")
    verify("Erased spectrum", cost, "0.00000030043809")
    bounds = (diag[0] - cost[1], diag[1] - cost[0])
    verify("Erased yield", bounds, "2.21746968783721")
    return bounds


def rates(tag, bounds, threshold):
    # The threshold increases in log2(3), decreases in log2(10) and the yield.
    three, ten = surprise(Q(1, 3)), surprise(Q(1, 10))
    assert bounds[1] < 5 * three[0] / 3 < 5 * three[1] / 3 < ten[0]
    cutoff = tuple(
        (5 * three[i] / 3 - bounds[1 - i]) / (ten[1 - i] - bounds[1 - i])
        for i in (0, 1)
    )
    verify(tag + " direct threshold", cutoff, threshold)
    if tag == "Trial":
        direct = [(bounds[i] + ten[i]) / 20 for i in (0, 1)]
        split = [(bounds[i] + three[i]) / 64 for i in (0, 1)]
        verify("Direct at half", direct, "0.27696990294603")
        verify("Split at half", split, "0.05941300726178")


def controls():
    assert len(WORDS) == 100 and len(SURVIVORS) == 25 and len(SIDES) ** 2 == 225
    assert all(len(cuts) == 64 for cuts in CUTS.values())
    for i, j in PAIRS:
        hits = Counter(tuple(sorted((g[i], g[j]))) for g in permutations(SITES))
        assert hits == {pair: 12 for pair in PAIRS}
    pi, b, q = instruments("ideal")
    key = next(a for a, p in pi.items() if not p)
    for args in (
        ({**pi, key: 1}, b, q),
        (pi, {**b, (0, 0): (1, 1, 0)}, q),
        (pi, b, {**q, (key, 0): {key: 1}}),
    ):
        try:
            check(*args)
        except AssertionError:
            continue
        raise AssertionError("Accepted an invalid instrument")
    print("Permutation and cut counts checked, three invalid instruments rejected")


def main():
    controls()
    pure("Silence", measure(*instruments("silent")), (67, 240), "2.06290729184695")
    bit = pure(
        "Binary witness", measure(*instruments("binary")), (54, 232), "2.21406445978604"
    )
    rates("Binary", bit, "0.38591365808613")
    ideal = measure(*instruments("ideal"))
    pure("Ideal", ideal, (84, 360), "2.21747003953640")
    assert len({(r, e) for s, r, e in ideal}) == len(ideal)
    pi, b, q = instruments("trial")
    assert min(pi.values()) > 0 and all(min(row) > 0 for row in b.values())
    for x in SITES:
        assert b[x, x] == tuple(
            (1 - EPS) * Q(2 if s == COLOR[x] else 1, 4) + EPS / 3 for s in COLORS
        )
    rows = measure(pi, b, q)
    y = pure("Trial", rows, (804, 2160), "2.21746996403327")
    assert max(map(len, rows.values())) == 16
    assert min(min(v.values()) / sum(v.values()) for v in rows.values()) == Q(
        1, 120000004
    )
    early = measure(*timing(pi, b, q, False))
    pure("Early", early, (1422, 3840), "1.89484958289380")
    grouped = measure(*timing(pi, b, q, True))
    pure("Grouped", grouped, (474, 1280), "2.02285939162328")
    erased = erase(rows)
    assert erased[1] < y[0] and erased[0] > Q("2.21746968")
    rates("Trial", y, "0.38402017422546")
    rates("Erased", erased, "0.38402032826585")


if __name__ == "__main__":
    main()
