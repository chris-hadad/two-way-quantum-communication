"""Verify the two eight-block bounds. Run python3 -IBS parity.py."""

import sys

# Reject a search path containing the caller's directory before other imports.
# ruff: noqa: E402
if (
    __name__ != "__main__"
    or len(sys.argv) != 1
    or not (sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode)
    or sys.flags.optimize
    or sys.flags.inspect
    or sys.flags.interactive
):
    print("Use python3 -IBS parity.py without arguments or optimization.")
    raise SystemExit(2)

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from pathlib import Path
import json

DATA = Path(__file__).resolve().with_name("parity.json")
DIGEST = "323665c9f528c6155d2281bf060b74d515046c9d1fbdf0e6b44544d5294bde57"
D = F(5, 2) ** 8
BETA = F(".55")
UNIT = 10**9
SITES = range(5)
EDGES = tuple(combinations(SITES, 2))
SIDES = tuple((i,) for i in SITES) + EDGES

# Singleton count, number of marks, lower endpoint of H, price at x=0.
# A zero in the last column keeps the default price.
ROWS = [(j, 0, 0, 0) for j in range(6)] + [
    (6, 0, 0, ".0265"),
    (6, 1, ".41", ".01"),
    (6, 1, ".48", 0),
    (7, 0, 0, ".026"),
    (7, 1, ".76", ".009"),
    (7, 1, ".83", ".00475"),
    (7, 2, F(6, 7), 0),
    (8, 0, 0, ".015"),
    (8, 2, ".91", 0),
]

# At x=2 use the tangent point and exponent indexed by j, marks, y.
TANGENTS = {
    (6, 1, 0): (".37", ".05"),
    (6, 1, 1): (".16", ".20"),
    (7, 1, 1): (".30", ".09"),
    (7, 2, 1): (".28", ".14"),
    (8, 2, 0): (".64", ".04"),
}


def coefficients():
    if DATA.is_symlink() or not DATA.is_file() or DATA.stat().st_size != 4138:
        raise ValueError
    raw = DATA.read_bytes()
    if sha256(raw).hexdigest() != DIGEST:
        raise ValueError
    return json.loads(raw)


@cache
def directed(x, operation, sign):
    """Move outward on both sides of a monotone, correctly rounded operation."""
    x = F(x)
    with localcontext() as ctx:
        ctx.prec = 68
        y = Decimal(x.numerator) / Decimal(x.denominator)
        y = y.next_plus() if sign > 0 else y.next_minus()
        z = getattr(y, operation)()
        assert z.is_finite()
        return F(z.next_plus() if sign > 0 else z.next_minus())


def log_lo(x):
    return directed(x, "ln", -1)


def log_hi(x):
    return directed(x, "ln", 1)


def exp_hi(x):
    return directed(x, "exp", 1)


def orientation_checks():
    # Six singleton cuts. Clear k^2 + t^4 and bound the difference
    # on each interval via the coefficients at t=(i+s)/1024, 0<=s<=1.
    k = 4**6 / D
    assert k > F(13, 8) ** 2
    coeff = [
        k * k / 20,
        -k * k / 2,
        13 * k * k / 10,
        F(0),
        F(1, 20) - 2 * k,
        -F(1, 2),
        F(13, 10),
    ]
    for i in range(1664):
        shifted = [
            sum(comb(t, r) * coeff[t] * i ** (t - r) / 1024**t for t in range(r, 7))
            for r in range(7)
        ]
        assert shifted[0] + sum(min(c, 0) for c in shifted[1:]) > 0

    # For each positive replacement at x=0, test both branches at the split.
    for row, upper, split in [
        (6, ".41", ".7785"),
        (7, ".48", ".83"),
        (9, ".76", ".78"),
        (10, ".83", ".85"),
        (11, F(6, 7), ".9"),
        (13, ".91", ".8"),
    ]:
        j, _, _, price = ROWS[row]
        mean = directed(1 - F(upper), "sqrt", -1)
        gap = mean / 2 - F(".35") if row == 6 else max(0, mean - F(625, 16) / 2**j) ** 2
        q = F(split)
        assert min(1 - q + q * log_lo(q), q * gap) > F(price)


@cache
def price(row, x, y, d):
    j, marks, h, base = ROWS[row]
    if x == 0 and base:
        return F(base)
    q = D / (4 ** (j - x) * 2**y * 3 ** (8 - j - y))
    if x == 2 and (j, marks, y) in TANGENTS:
        z, a = map(F, TANGENTS[j, marks, y])
        factor = (1 - a * (F(h) * (1 - F(d, marks)) - z) / (1 - z)) / (1 + a)
        assert factor >= 0
        return 1 - factor * exp_hi(a * (1 - log_lo(q) + log_hi(1 - z)))
    if q <= 1:
        return F(0)
    if log_lo(q) >= 1:
        return F(1)
    assert log_hi(q) < 1
    return 1 - q + q * log_lo(q)


def counts(shape):
    return product(*(range(k + 1) for k in shape))


def elementary(values):
    """Coefficients of the product of 1 + value times an indeterminate."""
    p = [1]
    for v in values:
        p = [x + y * v for x, y in zip(p + [0], [0] + p)]
    return p


def evaluate(coeff, polys):
    return sum(
        w * polys[0][a] * polys[1][b] * polys[2][c] for (a, b, c), w in coeff.items()
    )


class Row:
    """Group axes by unmarked singleton, balanced and marked singleton."""

    def __init__(self, index, values):
        self.index = index
        j, marks, _, _ = ROWS[index]
        shape = self.shape = (j - marks, 8 - j, marks)
        keys = [c for c in counts(shape) if 1 <= sum(c) <= 4]
        assert len(keys) == len(values)
        self.coeff = dict(zip(keys, values))
        assert all(w <= 0 for c, w in self.coeff.items() if sum(c) == 1)

        # All possible edge counts, followed by all small-side hit counts.
        local = ((-2, 3), (-4, 1, 6), (-2, 3))
        height_polys = [
            [
                elementary(F(n, 5) for n in word)
                for word in combinations_with_replacement(v, t)
            ]
            for v, t in zip(local, shape)
        ]
        self.heights = [
            F(evaluate(self.coeff, p), UNIT) for p in product(*height_polys)
        ]
        self.boxes = []
        for hits in counts(shape):
            p = [
                elementary([F(15 - 3 * k, 20)] * v + [F(-3 * k, 20)] * (n - v))
                for n, v, k in zip(shape, hits, (1, 2, 1))
            ]
            normal = F(evaluate(self.coeff, p), UNIT)
            a, b, c = hits
            self.boxes.append((hits, normal, price(index, a + c, b, c)))

        self.squares = {}
        for key, w in self.coeff.items():
            u, v = key[0] + key[2], key[1]
            value = F(w, UNIT) ** 2 * F(".24") ** u * F(".36") ** v
            self.squares[u, v] = self.squares.get((u, v), 0) + value * prod(
                comb(a, b) for a, b in zip(shape, key)
            )

    def variance(self, beta, unary, alpha=1, excess=0, correction=0):
        total = 0
        for (u, v), square in self.squares.items():
            factor = alpha * F(5, 8) ** u * F(9, 10) ** v + excess
            if unary and u + v == 1:
                factor = unary[v]
            if u + v == 4:
                factor *= 1 + correction**4
            total += square * factor
        return beta * total


def setup(table, beta, height):
    assert len(table) == 15
    rows = [Row(i, values) for i, values in enumerate(table)]
    assert sum(len(r.coeff) for r in rows) == 187
    assert sum(len(r.heights) for r in rows) == 798
    assert sum(len(r.boxes) for r in rows) == 350
    assert max(max(r.heights) for r in rows) == height
    assert (exp_hi(height) - 1 - height) / height**2 < beta <= BETA
    return rows


def crosses(side, edge):
    return len(set(side).intersection(edge)) == 1


def overlap_checks():
    # Squared, normalized inner product including the squared weight ratio.
    def overlap(left, right):
        k, j = len(left), len(right)
        dot = 5 * len(set(left).intersection(right)) - k * j
        ratio = F(8, 3) ** ((j == 1) - (k == 1))
        return ratio * F(dot**2, k * (5 - k) * j * (5 - j))

    for side in SIDES:
        for edge in EDGES:
            observed = max(overlap(side, t) for t in SIDES if crosses(t, edge))
            miss = F(3, 8) if len(side) == 1 else F(2, 3)
            assert observed == (1 if set(side).intersection(edge) else miss**2)


def unary_forms(alpha, excess):
    def projector(side):
        a = [5 * (x in side) - len(side) for x in SITES]
        norm = sum(x * x for x in a)
        return [F(i * j, norm) for i in a for j in a]

    pairs = Counter()
    for i, j in EDGES:
        k = min(x for x in SITES if x not in (i, j))
        pairs[(i,), tuple(sorted((i, k)))] += F(alpha, 10)
    pairs[(0,), (0, 1)] += excess
    assert len(pairs) == 5
    for choice in product((0, 1), repeat=5):
        matrices = [[0] * 25, [0] * 25]
        for v, (sets, mass) in zip(choice, pairs.items()):
            for k, entry in enumerate(projector(sets[v])):
                matrices[v][k] += mass * entry
        yield matrices


def positive(alpha, excess, fees):
    """Test each quadratic form by exact positive pivots."""
    small, large = fees
    for left, right in unary_forms(alpha, excess):
        matrix = [
            int(i % 6 == 0) - x / small - y / large
            for i, (x, y) in enumerate(zip(left, right))
        ]
        for i in SITES:
            pivot = matrix[6 * i]
            if pivot <= 0:
                return False
            for j in range(i + 1, 5):
                q = matrix[5 * j + i] / pivot
                for k in range(i + 1, 5):
                    matrix[5 * j + k] -= q * matrix[5 * i + k]
    return True


@cache
def incident(k, hit):
    # Fix the first k-hit companions inside the cut. Negate all four signs
    # if needed to make d nonnegative. Retain both choices at d=0.
    out = set()
    for signs in product((-1, 1), repeat=4):
        d = 5 * sum(signs)
        if d >= 0:
            e = sum(
                sign * (5 * (hit + (i < k - hit)) - 2 * k)
                for i, sign in enumerate(signs)
            )
            out.add((d, e))  # 20|d| and adjusted 20e
    return sorted(out)


@cache
def polynomials(k, n, hits):
    out = set()
    for inside, outside in product(
        combinations_with_replacement(incident(k, 1), hits),
        combinations_with_replacement(incident(k, 0), n - hits),
    ):
        p = [1, 0, 0, 0, 0]
        half = full = 0
        for d, e in inside + outside:
            half += d == 10
            full += d == 20
            p = [x * d + y * e for x, y in zip(p, [0] + p)]
        if any(p):
            out.add((half, full, tuple(p)))
    return tuple(sorted(out))


@cache
def transfer(row, hits):
    # At fixed hit counts, retain signed extrema grouped by magnitudes.
    out = {}
    groups = [polynomials(k, n, z) for k, n, z in zip((1, 2, 1), row.shape, hits)]
    for first, second, third in product(*groups):
        half = first[0] + second[0] + third[0]
        full = first[1] + second[1] + third[1]
        if half + full < 4:
            continue
        value = evaluate(row.coeff, (first[2], second[2], third[2]))
        lo, hi = out.get((half, full), (0, 0))
        out[half, full] = min(lo, value), max(hi, value)
    return {
        key: (F(lo, UNIT * 20**8), F(hi, UNIT * 20**8)) for key, (lo, hi) in out.items()
    }


def graphs():
    counts = Counter()
    for graph in combinations(EDGES, 5):
        degrees = tuple(sorted(sum(i in pair for pair in graph) - 2 for i in SITES))
        counts[degrees] += 1
    assert counts == {
        (-2, 0, 0, 1, 1): 30,
        (-1, -1, 0, 0, 2): 30,
        (-1, -1, 0, 1, 1): 60,
        (-1, 0, 0, 0, 1): 120,
        (0, 0, 0, 0, 0): 12,
    }
    return sorted(counts)


@cache
def distribution(axes):
    # Word counts, with sign 0 when at least one d is zero.
    p = {(0, 0, 1): 1}
    for axis in axes:
        q = Counter()
        for a in axis:
            for (half, full, sign), mult in p.items():
                q[
                    half + (abs(a) == 1),
                    full + (abs(a) == 2),
                    sign * ((a > 0) - (a < 0)),
                ] += mult
        p = q
    assert sum(p.values()) == 5**8
    return p


def graph_bound():
    def score(axis, side):
        b = F(".24") * F(5, 8) if len(side) == 1 else F(".36") * F(9, 10)
        return sum(axis[i] for i in side) ** 2 / (25 * b)

    def average(axis):
        return (
            sum(max(score(axis, t) for t in SIDES if crosses(t, e)) for e in EDGES) / 10
        )

    axes = graphs()
    assert max(sum(a * a for a in axis) * F(2, 15) for axis in axes) == F(4, 5)
    high = max(map(average, axes))
    assert high == F(1418, 2025)
    return high


def parity(rows, beta, fees, correction, use_sign):
    weight = F("1.184054")
    assert positive(1, 0, fees)
    states = [
        (u, v, s)
        for u in range(9)
        for v in range(9 - u)
        for s in ((1, -1) if u + v == 8 else (0,))
    ]
    charges = {}
    for row in rows:
        fee = row.variance(beta, fees, correction=correction)
        for hits, normal, c in row.boxes:
            bounds = transfer(row, hits)
            # With all incident signs positive we get the ordinary transfer.
            assert bounds[0, 8] == (min(normal, 0), max(normal, 0))
            cost = normal + weight * c - fee
            for key in states:
                u, v, sign = key
                lo, hi = bounds.get((u, v), (0, 0))
                error = (
                    min(lo, -hi)
                    if not sign or not use_sign
                    else (lo if sign > 0 else -hi)
                )
                val = (cost + error) / (1 + weight)
                if key not in charges or charges[key] > val:
                    charges[key] = val
    assert len(charges) == 54 and min(charges.values()) < 0
    averages = [
        sum(charges[k] * n for k, n in distribution(axes).items()) / 5**8
        for axes in combinations_with_replacement(graphs(), 8)
    ]
    assert len(averages) == 495
    return min(averages)


def deficient(rows, delta, slope, beta, loss, fees=None):
    # Freeze the variance bound at alpha=.77 and show that the margin
    # is increasing after multiplication by the positive denominator.
    start = F(".77")
    weight = F("1.36")
    assert slope < F(1, 10)
    if fees:
        for a in (start, F(1)):
            assert positive(a, 1 - a + delta + slope * (a - start), fees)
    scores = []
    for row in rows:
        fee = row.variance(beta, fees, start, 1 - start + delta)
        for hits, normal, c in row.boxes:
            score = (start * (normal + weight * c - fee) - delta * loss) / (
                1 + start * weight
            )
            scores.append((score, row.index, hits))
    bound = min(scores)
    assert (bound[0] + delta * loss) / start > slope * loss
    return bound


def main():
    try:
        tables = coefficients()
    except (OSError, ValueError):
        print("Missing or altered parity.json")
        raise SystemExit(2) from None
    orientation_checks()
    overlap_checks()
    tie = F(4, 3) * log_hi(F(15625, 15552))
    assert tie < F(".006243930540")
    assert F(".981") * F(".00637090486") > tie
    assert 4 * F(2, 5) ** 8 < F(".002722")
    results = []
    sharp = F(".54252")
    rows = setup(tables["parity"], sharp, F(".240000023344"))
    for beta, fees, correction, use_sign, target in [
        (BETA, (F(326, 555), F(435, 555)), F(4, 5), False, 6370904860),
        (sharp, (F(".59181"), F(".770")), graph_bound(), True, 6428116250),
    ]:
        low = parity(rows, beta, fees, correction, use_sign)
        assert low > F(target, 10**12) > tie
        results.append(f"parity beta={beta} floor={low * 10**12 // 1}")

    sharp = F(".544407")
    height = F(".2500001652")
    rows = setup(tables["holes"], sharp, height)
    assert height + 1 / (4 * BETA) < F(".706")
    for d, s, base_target, sharp_target in [
        (".00008", ".0066", 6265588170, 6348721110),
        (".00010", ".0114", 6258510880, 6341754220),
    ]:
        for beta, loss, fees, target in [
            (BETA, F(".706"), None, base_target),
            (sharp, height + 1 / (4 * sharp), (F(".68723"), F(".855")), sharp_target),
        ]:
            low, row, hits = deficient(rows, F(d), F(s), beta, loss, fees)
            assert low > F(target, 10**12) > tie
            results.append(
                f"deficient d={d} slope={s} beta={beta} floor={low * 10**12 // 1} row={row} hits={hits}"
            )

    # Failure controls and a sign check. A failed lower bound gives no achievable rate.
    assert deficient(rows, F(".0002"), F(".0114"), BETA, F(".706"))[0] < tie
    assert not positive(1, 0, (F(".5"), F(".7")))
    # Here the exact tangent at argument zero is negative. Both the
    # exponential and the subtracted multiplier exceed one.
    z, a = map(F, TANGENTS[8, 2, 0])
    assert 1 - log_hi(D / 4**6) + log_lo(1 - z) > 0
    assert (1 + a * z / (1 - z)) / (1 + a) > 1
    assert price(14, 2, 0, 2) < 0
    print("Two tables of 187 coefficients, 798 heights and 350 boxes each")
    print("252 graphs, 5 degree patterns, 495 multisets and 54 word states")
    print("Deficit floors in 10^-12 nats per bank, tie below 6243930540")
    print(*results, sep="\n")
    print("Controls passed")


main()
