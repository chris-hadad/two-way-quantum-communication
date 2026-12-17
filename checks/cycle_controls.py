"""Two cyclic flags. Verify the binary prices and timing controls.

All proposals are checked afresh. Only Python's standard library is used.
Run python3 -BS checks/cycle_controls.py from the repository root.
"""

from collections import Counter, defaultdict
from decimal import Decimal, getcontext
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import exp, log, log2, sqrt

if not __debug__:
    raise SystemExit("Enable assertions")
getcontext().prec = 220
D = Decimal
M = 10**36  # Common denominator for the proposed replies.
WORDS = tuple(product(range(3), repeat=2))
OMISSIONS = tuple(x for x in WORDS if x[0] != x[1])
plus = ((0, 1), (1, 2), (2, 0))
weights = {a: (2 if a in plus else 1) for a in OMISSIONS}
valid = {
    a: tuple(x for x in WORDS if all(i != j for i, j in zip(x, a))) for a in OMISSIONS
}
opp = {
    (a, x): tuple(3 - i - j for i, j in zip(a, x)) for a in OMISSIONS for x in valid[a]
}
cycle = tuple(next(a for a in plus if i not in a) for i in range(3))


def target(a, s):
    if s not in a:
        return a[::-1]
    return cycle[s] if a in plus else cycle[s][::-1]


# Each first measurement has denominator 4, including all nine class columns.
noisy = tuple(
    tuple(2 if s in x else 1 if x[0] == x[1] else 0 for x in WORDS) for s in range(3)
)
sharp_id = (0, 1, 0, 1, 2, 2, 0, 2, 2)
sharp = tuple(tuple(4 * int(s == j) for j in sharp_id) for s in range(3))
sym_bit = ((0, 0, 0, 0, 2, 4, 0, 4, 2), (4, 4, 4, 4, 2, 0, 4, 0, 2))
omit = ((4,) * 9,)


@lru_cache(None)
def lb(x):
    return D(x).ln() / D(2).ln()


def expected(P):
    return (
        sum(
            p * (lb(1 + 2 * (1 - p) / p) + 2 * lb(1 + (1 - p) / (2 * p)) + 1)
            for p in (P, 1 - P)
        )
        / 4
    )


def verify_mechanics():
    for i, side in product(range(3), (0, 1)):
        words = tuple(x[::-1] if side else x for x in cycle)
        a = words[i]
        diag = (i, i)
        assert opp[a, diag] == a[::-1] and opp[a, a[::-1]] == diag
        for j in range(3):
            if i == j:
                continue
            k = 3 - i - j
            assert opp[a, words[j]] == words[k]
            assert target(a, k) == words[k]
        for r, x in product(valid[a], repeat=2):
            e = opp[a, x]
            row = {opp[b, e] for b in OMISSIONS if e in valid[b] and r in valid[b]}
            if e == diag:
                assert row == ({a, a[::-1]} if r == diag else {x})
            elif x == diag:
                assert len(row) == (1 if r == diag else 3 if r == e else 2)
            else:
                assert len(row) == (3 if r == e else 2 if r == a[::-1] else 1)

    # Count all incidences, including those a particular strategy might discard.
    cells = Counter(
        (opp[a, x], r) for a in OMISSIONS for x in valid[a] for r in valid[a]
    )
    assert Counter(cells.values()) == {1: 48, 2: 15, 3: 6}
    assert sum(cells.values()) == 96


def check_answer(b):
    assert b and all(len(row) == len(WORDS) and min(row) >= 0 for row in b)
    assert all(sum(col) == 4 for col in zip(*b))


def is_sharp(blocks):
    return all(v in (0, 4) for b in blocks for row in b for v in row)


@lru_cache(None)
def data(blocks):
    # A block contains one or more likelihood rows whose label was read and
    # erased. Separate blocks here share one reply policy (the early case).
    # Orthogonal sharp sectors can be priced separately with the same reply.
    if any(len(b) > 1 for b in blocks) and is_sharp(blocks):
        return data(tuple((v,) for b in blocks for v in b))
    groups = defaultdict(list)
    for k, likelihoods in enumerate(blocks):
        for i, a in enumerate(OMISSIONS):
            for j, r in enumerate(valid[a]):
                for x in valid[a]:
                    latent = tuple(y[WORDS.index(x)] for y in likelihoods)
                    if sum(latent):
                        groups[k, r, opp[a, x]].append(
                            (4 * i + j, weights[a] * sum(latent), latent)
                        )
    built = []
    for row in groups.values():
        if len(row) < 2:
            continue
        codes = tuple(w for _, _, w in row)
        # All latent columns proportional reduces to the ordinary pure case.
        same = len({tuple(Q(x, sum(y)) for x in y) for y in codes}) == 1
        built.append((tuple((j, w) for j, w, _ in row), None if same else codes))
    return built


@lru_cache(None)
def gram(codes, checking):
    """Gram data of the conditional pure rays. Use Decimal for the check."""
    root = (lambda x: D(x).sqrt()) if checking else sqrt
    vec = [tuple(root(v) / root(sum(row)) for v in row) for row in codes]
    inner = [[sum(x * y for x, y in zip(a, b)) for b in vec] for a in vec]
    n = len(codes)
    cross = [
        [(1 - inner[i][j] ** 2) if i != j else 0 for j in range(n)] for i in range(n)
    ]
    determinant = 0
    if len(codes[0]) == n == 3:
        # In a three-element row all three rays are linearly independent.
        a, b, c = inner[0][1], inner[1][2], inner[0][2]
        determinant = 1 - a * a - b * b - c * c + 2 * a * b * c
        assert determinant > 0
    return cross, determinant


def cubic(t, d, checking):
    # Eigenvalues of a full-erasure row with all three distinct rays.
    square = (lambda x: x.sqrt()) if checking else sqrt
    z = square(1 - 3 * t)
    low_root = (1 - z) / 3
    u = (1 + z) / 3

    def f(x):
        return x * ((x - 1) * x + t) - d

    if checking:
        assert f(low_root) > D("1e-72") and f(u) < -D("1e-72")
    for a, b, sign in ((d * 0, low_root, 1), (low_root, u, -1), (u, d * 0 + 1, 1)):
        for _ in range(400 if checking else 58):
            j = (a + b) / 2
            if sign * f(j) < 0:
                a = j
            else:
                b = j
        yield (a + b) / 2


def corrections(codes, mass, checking):
    """Gradient of the mixed-row penalty, in bits (nats for the proposal)."""
    ln = lb if checking else log
    root = (lambda x: x.sqrt()) if checking else sqrt
    cross, det = gram(codes, checking)
    n = len(mass)
    total = sum(mass)
    p = [(D(x) if checking else x) / total for x in mass]
    t = sum(p[i] * p[j] * cross[i][j] for i, j in combinations(range(n), 2))
    v = [sum(p[j] * cross[i][j] for j in range(n)) for i in range(n)]
    if det:
        d = det * p[0] * p[1] * p[2]
        roots = list(cubic(t, d, checking))
        if checking:
            # A posteriori opposite signs on disjoint brackets. Bisection
            # chooses centers only, and is not needed for their validity.
            radius = D("1e-104")
            for z, side in zip(roots, (1, -1, 1)):
                for a in (-1, 1):
                    y = z + a * radius
                    assert a * side * (y * ((y - 1) * y + t) - d) > D("1e-150")
            assert min(roots[i + 1] - roots[i] for i in (0, 1)) > 2 * radius
            assert min(roots) > D("1e-36")
            assert min(abs(3 * z * z - 2 * z + t) for z in roots) > D("1e-36")
        return [
            sum(
                ln(z) * (z * z - v[i] * z + d / p[i]) / (3 * z * z - 2 * z + t)
                for z in roots
            )
            for i in range(n)
        ]
    if not t and not checking:
        return [0] * n
    if checking:
        assert 1 - 4 * t >= -D("1e-190")
    gap = root(max(0, 1 - 4 * t))
    if gap < (D("1e-21") if checking else 1e-8):
        return [-ln(2)] * n
    h = (1 + gap) / 2
    low_root = t / h
    if checking:
        assert low_root > D("1e-36")
    return [ln(h) + (ln(low_root) - ln(h)) * (v[i] - low_root) / gap for i in range(n)]


def slopes(blocks, q, checking):
    result = [D(0) if checking else 0] * 24
    ln = lb if checking else log
    for row, codes in data(blocks):
        masses = [q[j] * w for j, w in row]
        total = sum(masses)
        adj = corrections(codes, masses, checking) if codes else [0] * len(row)
        for (j, w), m, g in zip(row, masses, adj):
            result[j] += w * (ln(total) - ln(m) + g)
    return result


def propose(blocks, steps):
    # For proposals only. The checked primal and upper use every integer.
    q = [0.25] * 24
    scale = [
        weights[a]
        * sum(
            sum(y[WORDS.index(x)] for block in blocks for y in block) for x in valid[a]
        )
        for a in OMISSIONS
    ]
    for iteration in range(steps):
        if steps > 500:
            if iteration % 12 == 0:
                start = q[:]
            if iteration % 12 == 1:
                first = q[:]
            if iteration % 12 == 2:
                # Squared extrapolation followed by ordinary updates.
                d = [x - y for x, y in zip(first, start)]
                e = [x - y - z for x, y, z in zip(q, first, d)]
                r = sqrt(sum(z * z for z in d) / (1e-50 + sum(z * z for z in e)))
                r = min(r, 1e6)
                if r > 2 and iteration + 100 < steps:
                    for k in range(0, 24, 4):
                        t = [
                            max(1e-15, start[j] + r * (2 * d[j] + r * e[j]))
                            if q[j] > 1e-13
                            else q[j]
                            for j in range(k, k + 4)
                        ]
                        q[k : k + 4] = [x / sum(t) for x in t]
        slope = slopes(blocks, q, False)
        for i, den in enumerate(scale):
            if not den:
                continue
            real = [
                max(1e-15, q[j] * exp(slope[j] / den)) for j in range(4 * i, 4 * i + 4)
            ]
            total = sum(real)
            q[4 * i : 4 * i + 4] = [x / total for x in real]
    result = []
    for i in range(6):
        row = [max(1, round(x * M)) for x in q[4 * i : 4 * i + 4]]
        row[row.index(max(row))] += M - sum(row)
        result.extend(row)
    return tuple(result)


@lru_cache(None)
def certify(blocks, steps=2600):
    if is_sharp(blocks):
        if any(len(b) > 1 for b in blocks):
            return certify(tuple((r,) for b in blocks for r in b), steps)
        if len(blocks) == 3:
            steps = max(steps, 14000)
    q = propose(blocks, steps)
    assert min(q) > 0 and all(sum(q[t : t + 4]) == M for t in range(0, 24, 4))
    slope = slopes(blocks, q, True)
    # A word has weight 1/9 or 2/9. Orientation and signal each
    # have denominator four. Homogeneity gives the lower endpoint.
    primal = sum(y * g for y, g in zip(q, slope)) / (144 * M)
    upper = sum(max(slope[t : t + 4]) for t in range(0, 24, 4)) / 144
    return primal, upper, q


def integer_price(mask):
    """Outward upper bound in units of 1/(144*128), entirely by powers."""
    b = tuple(4 * ((mask >> i) & 1) for i in range(9))
    blocks = ((b,),)
    q = propose(blocks, 130)
    assert min(q) > 0 and all(sum(q[j : j + 4]) == M for j in range(0, 24, 4))
    prices = [0] * 24
    for row, codes in data(blocks):
        assert not codes
        masses = [q[j] * w for j, w in row]
        total = sum(masses)
        power = total**128
        for (j, w), m in zip(row, masses):
            y = max(0, round(128 * log2(total / m)))
            if (m**128 << y) < power:
                y += 1
            assert (m**128 << y) >= power
            prices[j] += w * y
    return sum(max(prices[j : j + 4]) for j in range(0, 24, 4))


def partition_bound():
    # A suffix outside the top 13 has at least 13 replacements with
    # the same first part. Labels are immaterial.
    costs = [0] + [integer_price(m) for m in range(1, 512)]
    best = [[(0, ())]]
    for mask in range(1, 512):
        first = mask & -mask
        options = []
        part = mask
        while part:
            if first & part:
                options.extend(
                    (costs[part] + v, (part,) + tail) for v, tail in best[mask ^ part]
                )
            part = (part - 1) & mask
        best.append(sorted(options, reverse=True)[:13])
    ties = set()
    for i in range(3):
        j, k = sorted(set(range(3)) - {i})
        for x, y in product((0, 1), repeat=2):
            words = [cycle[i], cycle[i][::-1]] + [(j, j)] * x + [(k, k)] * y
            mask = sum(1 << WORDS.index(w) for w in words)
            ties.add(frozenset((mask, 511 ^ mask)))
    assert {frozenset(parts) for v, parts in best[-1][:12]} == ties
    bound = best[-1][12][0]
    assert len(ties) == 12 and bound < 108 * 128 and 5**5 * 3**15 > 2**35
    print("Outside the twelve partitions:", bound, "/ 18432 class bits")
    print("Deterministic optimum including names and third flag:", fmt(deterministic()))


def deterministic():
    return (5 * lb(5) + 15 * lb(3) - 8) / 36


def bit_gap(p):
    return (1 + p * lb(p) + (1 - p) * lb(1 - p)) / 12


def cases(measurement):
    check_answer(measurement)
    yield "full", tuple((x,) for x in measurement)
    for j in range(3):
        other = tuple(v for i, v in enumerate(measurement) if i != j)
        yield "merge" + str(j), ((measurement[j],), (tuple(map(sum, zip(*other))),))
        yield "erase" + str(j), ((measurement[j],), other)
    yield "eraseAll", (measurement,)


def fmt(v):
    return f"{v + D(4) / 3 + lb(6) / 2:.12f}"


def exp_test(num, den, q, below):
    a = num**q.denominator
    b = (den**q.denominator) << q.numerator
    assert a < b if below else a > b


def interval():
    # Bounds by integer powers, independent of a library log implementation.
    exp_test(17, 14, Q(".28"), False)
    exp_test(10, 7, Q(".5145"), False)
    exp_test(10, 3, Q("1.7369"), False)
    exp_test(3, 2, Q(".6"), True)
    assert Q(3, 7) * Q(".7369") > Q(".65") * Q(".4855")
    assert Q(".486") * Q(".35") < Q(".171") < Q(".21") * 3 * Q(".28")
    assert Q(".417") * 3 * Q(".28") > Q(".35")
    for t, h, m in [
        (Q(".5"), Q(".39"), Q(".57")),
        (Q(".28"), Q(".63"), Q("1.2")),
        (Q(".71"), Q(".205"), Q(".25")),
    ]:
        # Enclose 2^t by bisection and integer powers.
        den = 10**6
        lo, hi = den, 2 * den
        y = (den**t.denominator) << t.numerator
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            if mid**t.denominator < y:
                lo = mid
            else:
                hi = mid
        assert lo**t.denominator < y < hi**t.denominator
        assert 1 - t * t * den / (lo - den) > h
        price = m + t * den / (hi - den)
        exp_test(lo, lo - den, Q(int(price * 10000), 10000), True)
        if 2 * t == 1:
            exp_test(hi, hi - den, Q("1.72"), False)

    print("96 incidences and the central interval constants checked")


# Rounded ebits on the three flags. A number here passes only if the
# full lower-to-upper interval including the error allowance rounds to it.
def comparisons():
    yield "Silence", (omit,), ("3.35538854", "3.35538854")
    yield "Bit", tuple((row,) for row in sym_bit), ("3.21523905", "3.50314261")
    sharp_values = [
        ("3.08496250", "3.31453646"),
        ("3.15690946", "3.38648342"),
        ("3.08496250", "3.23801181"),
        ("3.30995876", "3.38648342"),
        ("3.08496250", "3.16148715"),
        ("3.09486062", "3.38648342"),
        ("3.08496250", "3.23801181"),
        ("3.08496250", "3.08496250"),
    ]
    noisy_values = (
        [("3.22017552", "3.50995129")]
        + [("3.30307910", "3.40721208"), ("3.14003222", "3.27759191")] * 3
        + [("3.05453393", "3.05453393")]
    )
    for name, kernel, values in (
        ("Sharp", sharp, sharp_values),
        ("Noisy", noisy, noisy_values),
    ):
        for (key, blocks), row in zip(cases(kernel), values, strict=True):
            yield name + " " + key, blocks, row


def timing(blocks, early):
    groups = (blocks,) if early else tuple((b,) for b in blocks)
    prices = [certify(group) for group in groups]
    return tuple(sum(p[j] for p in prices) for j in (0, 1))


def controls():
    extra = D(4) / 3 + lb(6) / 2
    error = D("1e-14")
    largest = D(0)
    print("Each line gives early lower and upper, then late lower and upper.")
    for name, blocks, targets in comparisons():
        check_answer(tuple(v for b in blocks for v in b))
        line = []
        for early, target_value in zip((True, False), targets):
            low, high = timing(blocks, early)
            assert -error < high - low < D("1e-9")
            assert (
                f"{low + extra - error:.8f}"
                == target_value
                == f"{high + extra + error:.8f}"
            )
            line.extend((fmt(low), fmt(high)))
            largest = max(largest, high - low)
        print(name, *line)
    print(f"Largest gap before rounding: {largest:.4g}")


if __name__ == "__main__":
    verify_mechanics()
    interval()
    print("Three answers", fmt(expected(D(2) / 3)))
    print("Two answers", fmt(expected(D(2) / 3) - bit_gap(D(2) / 3)))
    controls()
    partition_bound()
