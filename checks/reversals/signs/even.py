"""Eight, ten and twelve. A fixed leading event can erase its entire active half."""

from fractions import Fraction as Q
from functools import cache
from math import comb, isqrt

from sizes import B, FLOOR, RULES, UNIT, sweep, upper, window

if __name__ == "__main__" or not __debug__:
    raise SystemExit("Use python3 -IBS verify.py DIRECTORY")

S = 10**6
# Nonconstant mass thresholds by number of singleton cuts at twelve.
TWELVE = (448, 428, 431, 372, 390, 233, 268, 152, 143, 86, 70, 0, 156)


def price(n, fee, mass, volume):
    """One convex upper bound chosen before either signed event fires."""
    v = Q(volume * 2**n, 5**n)
    degree = 30 if n == 12 else 20
    d = sum((1 - v) ** k / k for k in range(2, degree + 1)) if v < 1 else 0
    if d * S >= fee * (1 - v):
        raw = max(0, fee - int(d * S))
        return raw, min(raw, int(mass * min(v, 1)))
    return fee, mass


@cache
def character(n, i, j):
    # Sum (-1)^intersection over all j-subsets for a fixed i-subset.
    return sum((-1) ** k * comb(i, k) * comb(n - i, j - k) for k in range(min(i, j) + 1))


def xor_sizes(n, a, b):
    return range(abs(a - b), min(a + b, 2 * n - a - b) + 1, 2)


def shape(n, fee, j, p, short=False):
    """Maximize over all distinct signed events by the two cut types."""
    r = n - j
    mass = p if p <= fee else p - fee
    assert 0 <= mass <= fee and (not short or (n == 10 and p > fee))
    layers = {
        (a, b): price(n, fee, mass, 4**a * 3**b * 2 ** (r - b))
        for a in range(j + 1)
        for b in range(r + 1)
    }
    R, W = {}, {}
    for x in range(j + 1):
        for y in range(r + 1):
            if (x + y) % 2:
                continue
            R[x, y] = W[x, y] = 0
            for (a, b), (raw, saving) in layers.items():
                t = character(j, x, a) * character(r, y, b)
                R[x, y] += t * raw
                W[x, y] += t * saving
    base = R.pop((0, 0))
    if p <= fee:
        loss = W[0, 0] - max(abs(W[i]) for i in R)
        assert loss % 2 == 0
        return base - loss // 2

    # eps is +1 for first sign zero. The absolute value optimizes
    # the second sign, except at equal masks where it must be opposite.
    best = 0
    for x, y in R:
        for eps in (1, -1):
            if short and (x + y != 2 or (eps == 1 and x == j and j > 0)):
                continue
            v = 2 * base - W[0, 0] + eps * (2 * R[x, y] - W[x, y])
            for a, b in R:
                for z in xor_sizes(j, x, a):
                    for w in xor_sizes(r, y, b):
                        if z == w == 0:
                            score = 2 * (base - W[0, 0] + eps * (R[x, y] - W[x, y]))
                        else:
                            score = v + abs(W[a, b] + eps * W[z, w])
                        assert score % 4 == 0
                        best = max(best, score)
    return best // 4


def labelled_eight():
    # Direct control with labelled orientations. Each mask gives both
    # signed events, even when geometrically equivalent under symmetry.
    cube = range(256)
    events = [
        sum(1 << i for i in cube if ((i & m).bit_count() + a) % 2)
        for m in range(1, 256)
        if m.bit_count() % 2 == 0
        for a in (0, 1)
    ]
    assert len(set(events)) == 254
    totals = []
    for j in range(9):
        groups = {}
        for i in cube:
            a = (i & ((1 << j) - 1)).bit_count()
            b = i.bit_count() - a
            raw, saving = price(8, 16000, 12600, 4**a * 3**b * 2 ** (8 - j - b))
            if raw:
                groups[raw, saving] = groups.get((raw, saving), 0) | (1 << i)
        best = 0
        for first in events:
            left = [(r, s, bits & ~first) for (r, s), bits in groups.items()]
            initial = sum(r * bits.bit_count() for r, _, bits in left)
            for second in events:
                if first != second:
                    best = max(
                        best, initial - sum(s * (bits & second).bit_count() for _, s, bits in left)
                    )
        totals.append(best)
    return totals


def adverse():
    # A correlated pair of four-name ends in uniform superposition
    # has reduced purity 1/4 on a single high and 1 on both or neither.
    # Reversing the sign of its only nonconstant event overcharges both highs.
    for bits in range(4):
        purity = Q(1, 4) if bits in (1, 2) else Q(1)
        mass = Q(3, 8) * (bits.bit_count() % 2)
        assert 1 - 2 * mass == purity and 1 - 2 * (Q(3, 8) - mass) != purity

    # The smaller of two separately valid refunds need not be convex.
    def clipped(x):
        return min(Q(1, 2), 1 - x)

    assert 2 * clipped(Q(1, 2)) > clipped(0) + clipped(1)


def dispersion():
    for n, fee, leading, nu, thresholds, target in (
        (8, 16000, 15752, 12800, [28600] * 9, 620800),
        (10, 22000, 21540, 16300, [38000] * 11, 3584000),
        (12, 26000, 25340, 19200, [100 * p for p in TWELVE], 17024800),
    ):
        assert len(thresholds) == n + 1 and max(thresholds) == {8: 28600, 10: 38000, 12: 44800}[n]
        residual = max(thresholds) - fee
        assert 0 < residual < leading < fee and residual < 35000
        assert residual * S < nu * (S - nu) and nu < S // 2
        if n == 12:
            assert sum(Q(2 * leading, S) ** k / (2 * k) for k in range(1, 10)) * S > fee
        else:
            assert leading * (S + leading) >= fee * S
        scores = [shape(n, fee, j, p) for j, p in enumerate(thresholds)]
        print("Dispersed", n, scores, flush=True)
        assert max(scores) == target
        if n == 8:
            assert scores == labelled_eight()
        if n == 10:
            short = [shape(n, fee, j, 34600, True) for j in range(n + 1)]
            assert 12600 * S < 12800 * (S - 12800) and 16100 * (S - 16100) < 16000 * S
            assert max(short) == 3573706
            print("Restricted first sign", n, short, flush=True)
        if n == 12:
            # A smaller threshold on the balanced layout breaks this budget.
            assert shape(n, fee, 0, 44700) > (fee - 781 * n) * 2 ** (n - 2)


def sqrt_hi(x):
    return Q(isqrt(x * 10**24 // 1) + 1, 10**12)


def geometry91(row):
    fee, nu, A, L, e, R, blk, dr = (Q(x, S) for x in row)
    d = (sqrt_hi(nu) + sqrt_hi(fee)) ** 2
    a0 = Q(87 if row == EIGHT else 83, 100)
    a1 = Q(963 if row == EIGHT else 950, 1000)
    assert d < dr and 1 - (sqrt_hi(nu) + sqrt_hi(d)) ** 2 >= a0
    h = (sqrt_hi(fee) + nu / 2) ** 2 / a0
    assert 1 - h - nu > a1
    assert Q(88, 100) * a1 >= blk
    assert Q(22, 3) * nu**2 / 4 <= R
    t = A / (A - 1) * d / a1
    assert fee + A * nu + t * h < Q(6, 100)
    assert Q(27, 100) * (1 + Q(96, 100)) ** 2 >= 1 and Q(96, 100) ** 2 < 1 - Q(6, 100)
    assert Q(27, 100) * (fee + A * nu) ** 2 <= e
    assert t + Q(27, 100) * t * (2 * (fee + A * nu) + t * h) <= L


# Fee, error, A, L, e, R, mixed coefficient, singleton fraction.
EIGHT = (16000, 12800, 1190000, 385000, 273, 301, 846000, 60000)
TEN = (22000, 12800, 1240000, 385000, 390, 301, 836000, 80000)
LONG = (22000, 16300, 1270000, 388000, 495, 488, 836000, 80000)


def table(row, schedule):
    # The current key applies up to the next knot or to infinity.
    # Key 0 is the far row. None uses J alone.
    fee, nu, A, L, e, R, blk, dr = row
    assert nu * dr % S == 0
    small = nu * dr // S
    out = []
    for i, key in schedule:
        j = schedule[len(out) + 1][0] if len(out) + 1 < len(schedule) else i
        if key is None:
            values = fee + R, fee + R, fee + R - blk * nu // S, fee + R
        else:
            C, _, s, q, d = RULES[key]
            assert i != j or s * i > 40 * S
            penalty = max(0, upper(s * i, s * j, 40 * S) - FLOOR)
            raw = fee - d + (B * R + C * e + S - 1) // S + (q * penalty + UNIT - 1) // UNIT
            crossed = B * blk - C * L
            assert crossed >= 0
            values = (
                raw - (-C * A * nu // S**2),
                raw,
                raw - crossed * nu // S**2,
                raw - (-C * A * small // S**2),
            )
        out.append((i, tuple(max(0, v) for v in values)))
    return out


# fmt: off
SCHEDULE = [(0, 0), (25, 1024), (27, 1024), (28, 1152), (30, 1152),
            (31, 1296), (32, 1296), (33, 1296), (34, None), (48, 1944),
            (49, 1944), (50, 1944), (51, 1944), (52, 12288), (53, 12288),
            (59, 0), (60, 0), (61, 0), (62, 0)]
TEN_STEPS = [(0, 0), (25, 1024), (27, 1024), (28, 1024), (29, 1152),
             (30, 1152), (31, 1152), (32, 1296), (33, 1296), (34, 1296),
             (35, None), (45, 1728), (46, 1728), (47, 1944),
             (48, 1944), (49, 1944), (50, 1944), (51, 1944),
             (52, 12288), (53, 12288), (59, 0), (60, 0), (61, 0), (62, 0)]
LONG_STEPS = [(0, 1024), (27, 1024), (28, 1024), (29, 1152), (30, 1152),
              (31, 1296), (32, 1296), (33, None), (49, 1944), (50, 1944),
              (51, 1944), (52, 12288), (53, 12288), (60, 0), (61, 0),
              (62, 0), (67, 1024)]


# fmt: on


def geometry79(h, nu):
    sq = sqrt_hi
    d = (sq(h) + sq(nu)) ** 2
    assert d < Q(1, 10) and 1 - (sq(nu) + sq(d)) ** 2 >= Q(4, 5)
    m = (sq(h) + nu / 2) ** 2 * 5 / 4
    assert 1 - nu - m >= Q(9, 10)
    assert 1 - nu - (sq(h) + nu / 2) ** 2 * 10 / 9 >= Q(94, 100)
    assert h + Q(6, 100) <= Q(94, 1000)
    assert 1 - Q(94, 1000) > Q(95, 100) ** 2
    assert Q(94, 1000) < Q(25, 1000) * (1 + Q(95, 100)) ** 2


def ceil(x):
    return -(-x // 1)


@cache
def planes(key, fee, err):
    H, nu = Q(fee, S), Q(err, S)
    C, _, _, _, d = (Q(k, S) for k in (RULES[key] if key != -1 else (0,) * 5))
    G = Q(1025, 1000) * C
    T = (Q(7, 10) if C else Q(1)) - C / 40
    w = T * (T + G) / (T + Q(6, 100) * G)
    assert T > 0
    result = []
    for j in (4, 8, 12, 18, 25, 50):
        delta = Q(j, 100)
        slope = Q(94, 100) * (1 - delta) * w - G
        if slope < 0:
            continue
        r = w * (1 / delta - 1) * nu**2 / 4
        result.append((j, tuple(H - d + z for z in (r + G * nu, r, -slope * nu, r + G * nu / 10))))
    return result


def price_table(fee, err):
    data = []
    for i in range(241):
        best = (10**20,)
        for key, (_, _, s, q, _) in [(-1, (0,) * 5), *RULES.items()]:
            correction = Q(q, S) * (window(s, i, 80) - Q(91, 100)) if q else 0
            for de, raw in planes(key, fee, err):
                row = tuple(max(0, ceil((r + correction) * S)) for r in raw)
                a, b, c, _ = row
                best = min(best, (9 * a + b + 2 * c, key, de, row))
        if not data or best[-1] != data[-1][-1]:
            data.append((i, best[-1]))
    return data


def verify(exe):
    adverse()
    dispersion()
    # At ten the larger error is needed only when the merged pair
    # contains all singleton cuts (at least one) and the first sign is zero.
    v = Q(3**8 * 2**10, 5**10)
    assert v < 1 and (1 - v) ** 2 / 2 > Q(22, 1000)
    for n, params, knots, expected in (
        (8, EIGHT, SCHEDULE, [571030, 585670, 585670, 586848, 568608]),
        (10, TEN, TEN_STEPS, [2497712, 2538228, 2510802, 3520896, 3461596]),
        (10, LONG, LONG_STEPS, [2592320, 2698368, 2671856, 3507480, 3316356]),
    ):
        geometry91(params)
        totals = sweep(exe, n, 40, table(params, knots), restricted=(params == LONG))
        assert totals == expected and max(totals) < (620800 if n == 8 else 3584000)
    geometry79(Q(26000, S), Q(19200, S))
    totals = sweep(exe, 12, 80, price_table(26000, 19200))
    assert totals == [15193416, 15590064, 15590064, 12950832, 13248508]
