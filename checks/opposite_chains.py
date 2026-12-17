"""Mean refund bounds from opposite chains, including shapes with no strong axes."""

from functools import cache, lru_cache
from itertools import product
from math import ceil, comb

from flag_geometry import R, check_rate, log_bounds, sqrt_bounds, tangent

if not __debug__:
    raise SystemExit("Enable assertions")

UNITS = 10**9
GRID = 20
SCALE = 10**8
KNOTS = (
    367, 379, 390, 401, 412, 423, 434, 445, 456, 466, 477, 488, 498, 509,
    519, 530, 540, 550, 561, 571, 581, 591, 601, 612, 622, 631, 628, 624,
    620, 616, 611, 607, 602, 597, 592, 587, 581, 575, 569, 562, 554, 546,
    536, 518, 501, 483, 466, 448, 430, 411, 393, 374, 355, 336, 317, 298,
)
# Upward millionths before averaging, for each alternative in the six shapes.
EXCEPTIONS = {
    (7, 1): (35998699, 36167801), (7, 4): (30834297, 19144181),
    (7, 6): (28114321, 22057161), (8, 1): (68521220, 63923487),
    (8, 4): (62989237, 45299554), (9, 1): (137473471, 134991441),
}
# Maximizing singleton and strong counts, then the upper mean in millionths.
MEANS = {
    7: (1, 0, 282561), 8: (3, 0, 272576), 9: (1, 0, 268503),
    10: (1, 0, 250948), 11: (2, 0, 246957), 12: (1, 0, 233649),
    13: (0, 13, 209473), 14: (1, 0, 218962), 15: (0, 15, 203473),
    16: (1, 15, 197007), 17: (0, 17, 190951), 18: (1, 17, 191006),
    19: (0, 19, 176198), 20: (1, 19, 183656), 21: (1, 20, 169050),
    22: (1, 21, 175056), 23: (1, 22, 167048), 24: (1, 23, 165296),
}


def coefficient(i):
    """Linear interpolation of the knots for 1000 B, rounded down."""
    a, b = divmod(i - 750, 10)
    if b == 0:
        return KNOTS[a]
    return ((10 - b) * KNOTS[a] + b * KNOTS[a + 1]) // 10


def intervals(P):
    """Return active interval endpoints, upper refunds and lower coefficients."""
    rows = []
    for i in range(750, 1300):
        left, right = R(i, 1000), R(i + 1, 1000)
        p = sqrt_bounds(left / 4)[0]
        b = min(coefficient(i), coefficient(i + 1)) - 1
        assert b > 0
        # Use a common p and B at both ends to allow interpolation.
        for A in (left, right):
            tangent(A, R(1), R(b, 1000), p=p)
        A = min(right, max(left, R(1)))
        high = min(int(P * UNITS), ceil(UNITS * (P + 1 + log_bounds(A)[1] - A)))
        if high > 0:
            rows.append((i, i + 1, high, b))
    for A in (R(3, 4), R(13, 10)):
        assert P + 1 + log_bounds(A)[1] - A < 0
        tangent(A, R(1), R(0))
    return rows


def edge(rows, cut, limit):
    """Floor cut/1000 on all three high masses. The limit uses refund units."""
    assert limit >= max(row[2] for row in rows)  # one inactive endpoint
    r = 3 * cut * 1000
    tests = 0
    for (_, m, a, g), (n, _, b, h) in product(rows, repeat=2):
        excess = a + b - limit
        if excess > 0:
            assert 2 * excess <= r * (g + h)
            assert excess * ((g + h) * r - excess) * 3 * n <= r**2 * g * h * (3 * n - 2 * m)
            tests += 1
    assert tests > 0
    return tests


def thresholds(rows, peak):
    """Invert the three-active-cell inequality for each quarter-peak target."""
    groups = []
    for i in range(0, len(rows), 10):
        block = rows[i:i + 10]
        groups.append((block[0][0], block[-1][1], max(x[2] for x in block),
                       min(x[3] for x in block)))
    limits = [10**6] * 12
    for (_, m, a, g), (n, _, b, h), (third, _, c, k) in product(groups, repeat=3):
        # Clear the denominator of t = gh/(g+h), including the unit conversion.
        denom = 10**12 * g * h * k
        linear = 10**6 * (g * h + (g + h) * k)
        excess = a + b + c
        assert 2 * (g + h) * excess <= linear
        for j in range(12):
            if excess <= 0:
                break
            z = denom - excess * (linear - (g + h) * excess)
            bound = n * third * z * 1000 // (denom * m)
            limits[j] = min(limits[j], bound)
            excess -= peak // 4
    assert min(limits) > 0
    return tuple(limits)


def exp_upper(x, degree):
    """On [0,1] the exponential tail is at most twice the next term."""
    assert 0 <= x <= 1
    term = total = R(1)
    for i in range(1, degree + 1):
        term = term * x / i
        total += term
    return total + 2 * term * x / (degree + 1)


@cache
def slope(j):
    """Find a tangent with intercept at most j/20. Round its slope up."""
    if j >= GRID:
        return 0
    lo, hi = 0, SCALE
    while hi - lo > 1:
        mid = (hi + lo) // 2
        a = R(mid, SCALE)
        if a * a * exp_upper(1 - a, 18) <= R(j, GRID):
            lo = mid
        else:
            hi = mid
    a = R(lo, SCALE)
    assert a * a * exp_upper(1 - a, 18) <= R(j, GRID)
    return ceil(SCALE * (1 - a) * exp_upper(1 - a, 18))


@cache
def lines(w, cut):
    """Weak high axes. Word counts include names of zero probability."""
    weights = [comb(w, d) * 2**(w - d) for d in range(w + 1)]
    assert sum(weights) == 3**w
    rows = set()
    for x in range(GRID):
        for y in range(GRID - x + 1):
            intercept = R(x, GRID) + R(cut * y * w, 1000 * GRID)
            if intercept >= 1:
                continue
            b = sum(t * slope(x + y * d) for d, t in enumerate(weights))
            rows.add((ceil(SCALE * intercept), ceil(R(b, 3**w))))
    # Discard lines with no smaller intercept and no smaller slope.
    kept = []
    for a, b in sorted(rows):
        if not kept or b < kept[-1][1]:
            kept.append((a, b))
    return kept


@cache
def weak_cap(V, w, cut, P):
    """Upper refund in peak units when w weak axes are high."""
    assert isinstance(V, R) and V > 0 and w >= 0
    u, v = V.numerator, V.denominator
    z = R(min(a * v + b * u for a, b in lines(w, cut)), SCALE * v)
    if z >= 1:
        return R(1)
    if z <= 1 - P:
        return R(0)
    # All omitted terms of log(1 - (1-z)) are negative.
    upper = 1 - sum((1 - z)**i / i for i in range(1, 5)) / P
    return R(max(0, ceil(SCALE * upper)), SCALE)


def exception(n, j, P):
    """Direct counting at six shapes with no strong axes."""
    assert (n, j) in EXCEPTIONS
    k = n - j
    D = R(5, 2)**n

    @cache
    def cap(volume, outside=R(0)):
        y = volume / D
        if outside >= 1 or y >= 1 - outside:
            return R(1)
        x = outside + y * exp_upper(1 - y / (1 - outside), 28)
        if x >= 1:
            return R(1)
        z = (x - 1) / (x + 1)
        # Five negative terms give an upper bound.
        log_x = 2 * sum(z**i / i for i in range(1, 10, 2))
        value = max(R(0), 1 + log_x / P)
        return R(1 + int(10**7 * value), 10**7) if value else R(0)

    def total(singletons, balanced, term):
        return sum(comb(singletons, a) * comb(balanced, b) * term(a, b)
                   for a in range(singletons + 1) for b in range(balanced + 1))

    def volume(a, b):
        return 4**(j - a) * 3**(k - b) * 2**b

    # a and b count low axes. For a pair, volume(a,b) is the high member.
    if j == 1:
        paired = total(j, k - 1, lambda a, b: min(
            R(109, 100), cap(volume(a, b)) + cap(volume(a, b + 1))))
        sparse = total(j, k, lambda a, b: min(
            cap(volume(a, b + t), R(16 * t, 100)) for t in range(k - b + 1)))
    else:
        assert j in (4, 6)
        # Jensen on the high masses gives effective overlap at most
        # 2m/(3n) when every mass is <= 2/3. Otherwise retain one name.
        paired = total(j - 1, k, lambda a, b: min(
            R(1), cap(volume(a, b)) + cap(volume(a + 1, b))))
        sparse = total(j - 1, k, lambda a, b:
                       cap(volume(a + 1, b)) + cap(volume(a + 1, b), R(1, 3)))
    assert (ceil(10**6 * paired), ceil(10**6 * sparse)) == EXCEPTIONS[n, j]
    return max(paired, sparse)


@lru_cache(20000)
def path(caps, weights):
    """Optimal one-chain sum for every integer allowance at its first vertex."""
    assert len(caps) == len(weights)
    previous = (0,) * (GRID + 1)
    for cap, weight in zip(reversed(caps), reversed(weights)):
        current = [previous[GRID]]
        for value in range(1, cap + 1):
            current.append(max(current[-1], value * weight + previous[GRID - value]))
        previous = tuple(current + [current[-1]] * (GRID - cap))
    return previous


class Chains:
    """One fee P and one threshold cut/1000 for all shapes at a length."""

    def __init__(self, P, cut):
        assert (P * UNITS / 4).denominator == 1 and 0 < cut <= 333
        self.P, self.cut = P, cut
        self.peak = int(P * UNITS)
        rows = intervals(P)
        self.bins = len(rows)
        # The singleton case has the same effective overlap and
        # multiplier one, at least the balanced multiplier 3*cut/1000.
        assert 3 * cut <= 1000
        self.edges = edge(rows, cut, self.peak)
        self.limits = thresholds(rows, self.peak)
        self.exception_edges = edge(rows, 160, 109 * self.peak // 100)

    @cache
    def triple(self, v):
        for j, limit in enumerate(self.limits):
            if v * 10**6 <= limit:
                return j * (GRID // 4)
        return 3 * GRID

    @cache
    def occupancy(self, V, w):
        if V <= R(3, 4):
            return 0
        value = weak_cap(V, w, self.cut, self.P)
        if V < 1:
            value = min(value, max(0, (self.P + 1 + log_bounds(V)[1] - V) / self.P))
        return ceil(GRID * value)

    def paired(self, h, first, second):
        weights = tuple(comb(h, i) for i in range(h + 1))
        C, V = first
        E, Z = second
        # Include either chain empty, even if both have positive caps.
        p, q = path(C, weights)[GRID], path(E, weights)[GRID]
        best = max(p, q)
        if min(p, q) == 0:
            return best
        for a, x in enumerate(C):
            if not x:
                continue
            for b, y in enumerate(E):
                if not y:
                    continue
                assert a + b >= h
                # Each later level uses the opposite base volume. The
                # third cell can coincide with the later cell at the top.
                u = tuple(self.triple(Z[b] * R(2, 3)**k) for k in range(1, h - a + 1))
                v = tuple(self.triple(V[a] * R(2, 3)**k) for k in range(1, h - b + 1))
                for lo in range(0, x + y, GRID // 4):
                    hi = lo + GRID // 4
                    # A zero later level stays feasible even if the
                    # three-active-cell bound is below the bin floor.
                    c = (x,) + tuple(min(i, max(0, k - lo)) for i, k in zip(C[a + 1:], u))
                    e = (y,) + tuple(min(i, max(0, k - lo)) for i, k in zip(E[b + 1:], v))
                    left, right = path(c, weights[a:]), path(e, weights[b:])
                    splits = range(max(0, hi - GRID), min(GRID, hi) + 1)
                    best = max(best, max(left[i] + right[hi - i] for i in splits))
        return best

    def envelope(self, n, j, h):
        w = n - j - h
        D = R(5, 2)**n
        counts = product(range(j + 1), range(w + 1))
        if h == 0:
            if (n, j) in EXCEPTIONS:
                assert self.exception_edges
                return exception(n, j, self.P) / 2**n
            return sum(comb(j, a) * comb(w, b) * weak_cap(
                4**a * 3**b * 2**(w - b) / D, b, self.cut, self.P)
                for a, b in counts) / 2**n

        def side(a, b):
            volumes = tuple(4**a * 3**(b + s) * 2**(n - j - b - s) / D
                            for s in range(h + 1))
            return tuple(self.occupancy(V, b) for V in volumes), volumes

        total = mass = 0
        for a, b in counts:
            other = (j - a, w - b)
            if (a, b) > other:
                continue
            copies = 1 if (a, b) == other else 2
            weight = copies * comb(j, a) * comb(w, b)
            mass += weight
            total += weight * self.paired(h, side(a, b), side(*other))
        assert mass == 2**(j + w)
        return R(total, GRID * 2**(n + 1))

    def maximum(self, n):
        assert n >= 7 and R(96, 100)**n * R(2, 3) < R(3, 4)**2
        cases = [(self.envelope(n, j, h), j, h)
                 for j in range(n + 1) for h in range(n - j + 1)]
        assert len(cases) == (n + 1) * (n + 2) // 2
        value, j, h = max(cases)
        rounded = ceil(10**6 * value)
        check_rate(n, self.P, self.P * R(rounded, 10**6))
        return j, h, rounded


def controls(chains):
    # Exhaust the integer allowances on short paths, including interior zeros.
    weights = (1, 3, 3, 1)
    for caps in ((0, 20, 0, 20), (9, 14, 13, 7), (20, 0, 19, 4)):
        direct = [0] * (GRID + 1)
        for v in product(*(range(k + 1) for k in caps)):
            if all(a + b <= GRID for a, b in zip(v, v[1:])):
                score = sum(a * b for a, b in zip(v, weights))
                direct[v[0]] = max(direct[v[0]], score)
        assert path(caps, weights) == tuple(max(direct[:i + 1]) for i in range(GRID + 1))
    for j, bound in enumerate(chains.limits):
        assert chains.triple(R(bound, 10**6)) == j * (GRID // 4)
        assert chains.triple(R(bound + 1, 10**6)) == (j + 1) * (GRID // 4)
    # The empty chain and the clamped volume need no active comparison.
    assert chains.occupancy(R(3, 4), 0) == 0
    empty = ((0, 0), (R(1, 2), R(3, 4)))
    other = ((GRID, GRID), (R(1), R(3, 2)))
    assert chains.paired(1, empty, other) == chains.paired(1, other, empty) == GRID
    # Distinct opposing patterns must have the same total in either order.
    first = ((0, 9, 19), (R(3, 5), R(9, 10), R(27, 20)))
    second = ((0, 13, 20), (R(2, 3), R(1), R(3, 2)))
    assert chains.paired(2, first, second) == chains.paired(2, second, first)


def main():
    chains = Chains(R(375, 10000), 200)
    assert (chains.bins, chains.edges, chains.exception_edges) == (550, 237465, 216067)
    assert chains.limits == (
        341310, 374752, 405007, 435372, 466544, 498445,
        531177, 564729, 599587, 640247, 691262, 765642,
    )
    controls(chains)
    print("Active bins and two edge counts", chains.bins, chains.edges, chains.exception_edges)
    print("Triple thresholds in millionths", chains.limits)
    print("Length, singleton count, strong count and mean in millionths")
    for n in range(7, 25):
        result = chains.maximum(n)
        assert result == MEANS[n], (n, result)
        print(n, *result)


if __name__ == "__main__":
    main()
