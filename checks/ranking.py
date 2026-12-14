"""Fine announcements, ideal and actual cuts, and a finite wrong decoder."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product

if not __debug__:
    raise SystemExit("Enable assertions.")

SITES = range(5)
EDGES = tuple(combinations(SITES, 2))
SCALE = 10**60
TERMS = 70


@cache
def unit_log(a, b):
    """Integer bounds on SCALE ln(a/b), b <= a <= 2b."""
    assert 0 < b <= a <= 2 * b
    m, n = a - b, a + b
    lo = sum(2 * SCALE * m**j // (j * n**j) for j in range(1, 2 * TERMS, 2))
    # The series argument is at most 1/3. The omitted tail costs <1 unit.
    assert 18 * SCALE < 8 * (2 * TERMS + 1) * 3 ** (2 * TERMS + 1)
    return lo, lo + TERMS + 1


LN2 = unit_log(2, 1)


@cache
def integer_log(a):
    assert isinstance(a, int) and a > 0
    k = a.bit_length() - 1
    u = unit_log(a, 1 << k)
    return tuple(x + k * y for x, y in zip(u, LN2))


def linear_log(coeffs, total=1):
    """Bounds in bits, allowing rational coefficients of either sign."""
    assert total > 0
    lower, upper = 0, 0
    for mass, factor in coeffs.items():
        ends = [factor * x for x in integer_log(mass)]
        lower += min(ends)
        upper += max(ends)
    bounds = [Q(x, total * y) for x in (lower, upper) for y in LN2]
    return min(bounds), max(bounds)


def inside(interval, low, high):
    a, b = interval
    assert Q(low) < a <= b < Q(high), (float(a), float(b), low, high)
    return float((a + b) / 2)


class Law:
    """Finite joint law, with nonnegative integer masses and named columns."""

    def __init__(self, names, rows):
        self.pos = {key: i for i, key in enumerate(names)}
        self.rows = Counter()
        for row, mass in rows:
            assert len(row) == len(names)
            assert isinstance(mass, int) and mass >= 0
            if mass:
                self.rows[row] += mass
        self.total = sum(self.rows.values())
        assert self.total > 0
        self.maps = {}

    def marginal(self, keys):
        if keys not in self.maps:
            table = Counter()
            indexes = [self.pos[k] for k in keys]
            for row, mass in self.rows.items():
                table[tuple(row[j] for j in indexes)] += mass
            self.maps[keys] = table
        return self.maps[keys]

    def price(self, *terms):
        """Bounds for a linear combination of entropies in bits."""
        c = Counter()
        for factor, names in terms:
            c[self.total] += factor * self.total
            for mass, n in Counter(self.marginal(names).values()).items():
                c[mass] -= factor * mass * n
        return linear_log(c, self.total)

    def charge(self, key, given):
        return self.price((1, key + given), (-1, given))


def columns(weights, numerator, denominator):
    for order in permutations(SITES):
        for x, e in permutations(SITES, 2):
            a = tuple(sorted((x, e)))
            sign = 1 if order[x] < order[e] else -1
            for cut in EDGES:
                side = x not in cut
                if side == (e in cut):
                    q = denominator + (1 if side else -1) * sign * numerator
                    yield (x, e, a, order, cut, side), weights[order[x]] * q


def ranking(weights, num, den):
    law = Law("xeaurt", columns(weights, num, den))
    assert law.total == 20 * 24 * sum(weights) * 6 * den
    assert len(law.marginal("xe")) == 20
    assert set(law.marginal("xe").values()) == {law.total // 20}
    assert all((x in r) != (e in r) for x, e, r in law.marginal("xer"))
    # Sum over all six legal cuts at fixed input, even on zero-weight orders.
    for x in SITES:
        assert sum(weights[u[x]] for u in permutations(SITES)) == 24 * sum(weights)
    for a in EDGES:
        for u in permutations(SITES):
            i, j = sorted(a, key=u.__getitem__)
            counts = Counter(i in r for r in EDGES if (i in r) != (j in r))
            assert counts == {True: 3, False: 3}
    fine = law.charge("x", "eru")
    usable = law.charge("u", "a")
    hidden = law.charge("u", "er")
    delta = law.price((1, "uer"), (-1, "er"), (-1, "ua"), (1, "a"))
    flat = law.price((1, "xuer"), (-1, "er"), (-1, "ua"), (1, "a"))
    raw = law.charge("x", "er")
    # Five losses in order: first term is zero. Check all the rest.
    assert set(law.marginal("x").values()) == {law.total // 5}
    for key, given, other in (
        ("a", "", "u"),
        ("x", "u", "r"),
        ("a", "ur", "t"),
        ("x", "urt", "e"),
    ):
        c = law.price(
            (1, key + given), (1, other + given), (-1, given), (-1, key + other + given)
        )
        assert c[1] >= 0
    identity = law.price(
        (1, "a"),
        (1, "u"),
        (-1, "au"),
        (1, "xu"),
        (1, "ru"),
        (-1, "u"),
        (-1, "xru"),
        (1, "aur"),
        (1, "tur"),
        (-1, "ur"),
        (-1, "atur"),
        (1, "xtur"),
        (1, "etur"),
        (-1, "tur"),
        (-1, "xetur"),
        (1, "xeru"),
        (-1, "eru"),
        (-1, "x"),
    )
    inside(identity, "-1.00000000000000000001", "-0.99999999999999999999")
    values = fine, usable, hidden, delta, flat, raw
    if weights == (5, 4, 3, 2, 1):
        # These entries are printed as lower bounds, not nearest roundings.
        floor = {
            Q(0): 118194625,
            Q(1, 8): 118408508,
            Q(1, 4): 116576887,
            Q(1, 2): 106210250,
            Q(-1, 8): 115971164,
        }[Q(num, den)]
        assert floor <= 10**8 * flat[0] <= 10**8 * flat[1] < floor + 1
    print("Rank weights", weights, "bias", Q(num, den))
    print("Fine, decode, residual, difference, bin expression, uncharged")
    print(" ".join(f"{float(a):.12f}" for a, b in values))
    assert all(b - a < Q(1, 10**50) for a, b in values)
    return values


def actual(assignment, reverse=False):
    """U is the indicator of a marked survivor. Send one bit per two flags."""

    def marked(x):
        return int(x < 2)

    def decode(edges, s):
        # Among the orientations matching the bin, choose the modal fine word.
        hist = Counter(tuple(map(marked, x)) for x in product(*edges))
        possible = [u for u in hist if assignment(*u) == s]
        if not possible:
            return None
        return min(possible, key=lambda u: (-hist[u], u))

    def reply(edges, u):
        # Favor putting a predicted survivor on the large side.
        cuts = []
        for a, j in zip(edges, u):
            choices = sorted(a, key=lambda i: (marked(i) == j, i))
            other = next(i for i in SITES if i not in a)
            cuts.append(tuple(sorted((choices[0], other))))
        return tuple(cuts)

    rows, errors, null = [], 0, 0
    for a in product(EDGES, repeat=2):
        dec = {s: decode(a, s) for s in (0, 1)}
        for u in dec.values():
            null += int(u is None)
            assert all(
                len(set(r).intersection(w)) == 1
                for r, w in zip(reply(a, u or (0, 0)), a)
            )
        for x in product(*a):
            e = tuple(sum(w) - i for w, i in zip(a, x))
            true = tuple(map(marked, x))
            s = assignment(*true)
            u = dec[s]
            assert u is not None
            if reverse:
                u = tuple(1 - b for b in u)
            errors += int(u != true)
            r = reply(a, u)
            sides = tuple(int(i in part) for i, part in zip(x, r))
            assert sides == tuple(int(i not in part) for i, part in zip(e, r))
            rows.append(((x, e, a, s, r, true, reply(a, true), sides), 1))
    law = Law("xeasruqt", rows)
    assert law.total == 400
    y = law.charge("x", "esr")
    ideal = law.charge("x", "esq")
    fine = law.charge("x", "esru")
    surplus = law.charge("u", "esr")
    # U is a function of X. This identity uses the actual, possibly wrong cuts.
    inside(law.price((1, "xesr"), (-1, "xesru")), "-1e-50", "1e-50")
    assert y[0] <= fine[1] + surplus[1] and y[1] >= fine[0] + surplus[0]
    print("Two flags: errors, null columns, actual, ideal, resolved, hidden")
    print(errors, null, *(f"{float(c[0]):.12f}" for c in (y, ideal, fine, surplus)))
    return errors, null, y


def split(den, flip):
    # The public label is the two-element orbit under the given involution.
    def tagged():
        for (x, e, a, u, r, side), mass in columns((5, 4, 3, 2, 1), 1, den):
            opposite = tuple(flip[i] for i in u)
            yield (x, e, a, u, r, min(u, opposite)), mass

    assert all(flip[flip[i]] == i for i in SITES)
    law = Law("xeaurv", tagged())
    assert len(law.marginal("v")) == 60
    assert len(set(law.marginal("v").values())) == 1
    h_a = law.charge("u", "av")
    h_e = law.charge("u", "erv")
    gain = law.price((1, "uerv"), (-1, "erv"), (-1, "uav"), (1, "av"))
    y = law.price((1, "xuerv"), (-1, "erv"), (-1, "uav"), (1, "av"))
    print("Public split", flip, "bias", Q(1, den), "decode, residual, gain, total")
    print(*(f"{float(a):.12f}" for a, b in (h_a, h_e, gain, y)))
    return gain, y


def main():
    w = (5, 4, 3, 2, 1)
    fine, cost, hidden, diff, flat, _ = ranking(w, 1, 8)
    inside(fine, "1.16869122", "1.16869124")
    inside(cost, "6.8447528", "6.8447530")
    inside(hidden, "6.8601467", "6.8601468")
    inside(diff, "0.0153938", "0.0153939")
    inside(flat, "1.1840850", "1.1840852")
    better, improved = split(8, (4, 3, 2, 1, 0))
    inside(better, "0.0158471", "0.0158473")
    assert improved[0] > flat[1] and improved[1] < Q("1.185")
    reversal = ranking(w, 1, 4)
    inside(reversal[3], "-0.000455", "-0.000454")
    rescued, repaired = split(4, (0, 4, 3, 2, 1))
    inside(rescued, "0.0043659", "0.0043660")
    assert repaired[0] > reversal[0][1]
    defeat = ranking(w, 1, 2)
    inside(defeat[3], "-0.07695", "-0.07694")
    inside(defeat[5], "1.34122", "1.34124")
    inside(ranking(w, 0, 1)[4], "1.18194", "1.18195")
    inside(ranking(w, -1, 8)[4], "1.15971", "1.15972")
    sparse = ranking((8, 1, 1, 0, 0), 1, 2)
    inside(sparse[3], "0.208", "0.209")
    inside(sparse[4], "0.639", "0.640")
    parity = actual(lambda a, b: a ^ b)
    wrong = actual(lambda a, b: a ^ b, True)
    single = actual(lambda a, b: a)
    constant = actual(lambda a, b: 0)
    assert len({c[0] for c in (parity, wrong, single, constant)}) >= 3
    assert wrong[0] > parity[0] and constant[0] >= parity[0]
    assert tuple(row[:2] for row in (parity, wrong, single, constant)) == (
        (72, 16),
        (328, 16),
        (120, 40),
        (204, 100),
    )
    for row, value in zip(
        (parity, wrong, single, constant),
        ("1.30710531", "0.71044516", "1.45097750", "1.75097750"),
    ):
        inside(row[2], Q(value) - Q("1e-8"), Q(value) + Q("1e-8"))


if __name__ == "__main__":
    main()
