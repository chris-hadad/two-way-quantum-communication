"""Verify the common-prior and signed word bounds for four first answers.

Run python3 -IBS verify.py DIRECTORY with an absolute build directory
containing revwords and revlayers. Both lengths run in sequence. The
one-reply price inequalities are hypotheses here, checked separately.
At eleven the optional M allowance can be unused by the price schedules.
"""

import subprocess
import sys
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from math import comb
from pathlib import Path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

# Regression checks on the complete stdout of each freshly run program.
# The comparison uses the live tables, including the intersection minima.
OUTPUTS = {
    "revwords": "7e447203bbff86fbd5510e81940d9d715fbba91de53ee822fd78197fa9d09246",
    "revlayers": "5e2eaf09a4d103cc51268c1ad86b8e7f2010ed14d8ad4cbc03ccacd1000d2f92",
}


def tables(folder):
    for name in OUTPUTS:
        if not (folder / name).is_file():
            raise SystemExit(f"Missing executable {name}")
    results = []
    for name, digest in OUTPUTS.items():
        output = subprocess.check_output([folder / name], stdin=subprocess.DEVNULL)
        if sha256(output).hexdigest() != digest:
            raise SystemExit(f"Unexpected output from {name}")
        results.append(output.decode("ascii").splitlines())
    return results


def intersections(n, lines):
    rows = [tuple(map(int, line.split())) for line in lines]
    assert len(rows) == 14 and all(row[0] in (9, 11) and len(row) == 6 for row in rows)
    rows = [row[1:] for row in rows if row[0] == n]
    assert [row[0] for row in rows] == list(range(7))
    if n == 9:
        placements = [817190, 2877930, 1918620, 9418680, 1598850, 6279120, 28256040]
    else:
        placements = [
            4457400,
            17651304,
            11767536,
            66192390,
            9806280,
            44128260,
            233112330,
        ]
    assert [row[1] for row in rows] == placements
    # Group by number of B masks, minimizing over their placement patterns.
    groups = [rows[:1], rows[1:2], rows[2:4], rows[4:]]
    pair = tuple(min(row[4] for row in group) for group in groups[:3])
    three = tuple(min(row[2] for row in group) for group in groups)
    four = tuple(min(row[3] for row in group) for group in groups)
    print("intersections", n, sum(placements), pair, three, four)
    return pair, three, four


def rawlog(x):
    # Positive odd series through degree 55, with a geometric tail bound.
    assert 1 <= x <= 2
    y = (x - 1) / (x + 1)
    base = sum(2 * y ** (2 * i + 1) / (2 * i + 1) for i in range(28))
    return base, base + 2 * y**57 / (57 * (1 - y * y))


@cache
def logband(x):
    x = F(x)
    assert x > 0
    if x < 1:
        a, b = logband(1 / x)
        return -b, -a
    t = 0
    while x > 2:
        x /= 2
        t += 1
    return tuple(a + t * b for a, b in zip(rawlog(x), rawlog(F(2))))


def prior(n, p, q, single):
    delta = F(781 * n, 10**6)
    assert n * (logband(F(5, 2))[1] - F(5, 6) * logband(3)[0]) < delta
    zeta = [973, 974, 974] if n == 9 else [972, 970, 971]
    for (d, r, cap), z in zip([(n, 1, p), (n, 2, p + q), (n - 1, 1, single)], zeta):
        lower, upper = F(), F(1)
        for h in range(d + 1):
            uniform = F(comb(d, h) * 3**h * 2 ** (d - h), 5**d)
            fair = F(comb(d, h), 2**d)
            multiplier = max(F(1), cap * fair / (r * z * uniform))
            lower += F(cap, 1000) * fair * logband(multiplier)[0]
            upper += r * uniform * (multiplier - 1)
        certified = lower - logband(upper)[1]
        assert certified > delta
        print(
            "prior",
            n,
            d,
            r,
            "floor at 1e-12",
            certified * 10**12 // 1,
            "gap floor",
            (certified - delta) * 10**12 // 1,
        )
    H = F(35 if n == 9 else 36, 1000)
    assert logband(1 + F(3562 if n == 9 else 3666, 100000))[0] > H
    k = (n + 1) // 2
    for h in range(k):
        if h == k - 1:
            discount = F(4548 if n == 9 else 6675, 100000)
        else:
            discount = F(46 if n == 9 else 50, 100)
        ratio = F(3**h * 2 ** (n - h) * 2**n, 5**n)
        spare = (1 - discount) * ratio - 1 - logband(ratio)[1] - H
        assert 0 < ratio < 1 and spare > 0
        if h >= k - 2:
            print("discount", n, h, "gap floor at 1e-12", spare * 10**12 // 1)
    assert n * (logband(F(5, 2))[0] - logband(6)[1] / 2) > delta
    return H - delta


@cache
def low(n, i, j, ignored):
    # First mask full or B, true second count strictly below k.
    k = (n + 1) // 2
    eligible = []
    kind = (0,) * (n - i - j) + (1,) * i + (2,) * j
    for omitted in sorted(set(kind)) if ignored else [-1]:
        work = list(kind)
        if ignored:
            work.remove(omitted)
        hist = {(0, 0): 1}
        for d in work:
            new = {}
            for (x, y), v in hist.items():
                for a, b, w in ((0, 0, 2 - d), (0, 1, d), (1, 0, d), (1, 1, 3 - d)):
                    key = (x + a, y + b)
                    new[key] = new.get(key, 0) + w * v
            hist = new
        assert sum(hist.values()) == 5 ** len(work)
        eligible.append(
            sum(
                hist[k, h]
                * (1 if not ignored else 4 if h < k - 1 else 2 if omitted == 0 else 1)
                for h in range(k)
            )
        )
    return min(eligible)


def compare(n, positive, signed):
    pair, three, four = intersections(n, positive)
    # Rows contain the C, A and B residuals in millionths. The second
    # row deliberately raises C beyond the reach of these estimates.
    if n == 9:
        p, q, single, credit, deep = 488, 349, 516, 4548, 46000
        letter_fee = dict(A=3562, B=3562)
        rows = [(3269000, 0, 58641), (3270000, 0, 58641)]
        expected = F(5593648513544821, 390625000000000)
    else:
        p, q, single, credit, deep = 455, 313, 478, 6675, 50000
        letter_fee = dict(A=3666, B=2000, M=2000)
        rows = [(13400000, 0, 6983769), (13410000, 0, 6983769)]
        expected = F(68515783660686461, 1220703125000000)

    limit = prior(n, p, q, single) * 2**n
    k = (n + 1) // 2
    vol = 3**k * 2 ** (n - k)
    count = {
        t: vol * (2 * comb(n - 1, k) if t == "B" else comb(n, k)) for t in letter_fee
    }
    direct, intersect = {}, {}
    totals = []
    rates = []
    for line in signed:
        kind, bank, *data = line.split()
        assert int(bank) in (9, 11)
        if int(bank) != n:
            continue
        if kind == "direct":
            tag, val = data
            assert tag not in direct
            direct[tag] = int(val)
        elif kind == "direction":
            i, j, full, omitted = map(int, data)
            assert (
                (i, j) not in intersect and min(i, j, full, omitted) >= 0 and i + j <= n
            )
            intersect[i, j] = full, omitted
        elif kind == "placements":
            totals.append(tuple(map(int, data)))
        else:
            assert kind == "rates"
            rates.append(tuple(map(int, data)))
    assert rates == [
        (letter_fee["A"], letter_fee["B"], credit, deep, p, q, 1000 - p - q)
    ]
    assert totals == [(comb(n + 14, n), 34 * comb(n + 13, n - 1))]
    assert len(intersect) == comb(n + 2, 2) and tuple(pair[:2]) == intersect[0, 0]
    assert set(direct) == {
        "".join(s) for s in product(letter_fee, repeat=3) if s.count("B") <= 1
    }

    print(
        "signed",
        n,
        "placements",
        *totals[0],
        "geometries",
        len(intersect),
        "direct",
        len(direct),
    )
    # Denominators in unsigned prices are 10^5, within-label weights divide W,
    # and all products of mixtures divide T. Keep everything exact.
    assert 0 < p < single < p + q < 1000
    W = 1000 * (p + q)
    T = 2 * W * W
    mass = [0, single, p + q, 1000]
    weights = [
        (),
        (W,),
        (1000 * p, 1000 * q),
        tuple(x * (p + q) for x in (p, q, 1000 - p - q)),
    ]
    for ws in weights[1:]:
        assert all(x > 0 for x in ws) and sum(ws) == W
    assert all(W > 2 * w for w in weights[3])
    tags = ["".join(x) for m in range(4) for x in product(letter_fee, repeat=m)]

    def scale(x):
        v = x * T
        assert v.denominator == 1
        return int(v)

    def normalized(tag):
        return zip(tag, weights[len(tag)])

    gross = {
        tag: sum(w * count[c] * letter_fee[c] for c, w in normalized(tag)) * (T // W)
        for tag in tags
    }

    @cache
    def union_value(t):
        def correction(group):
            a, b = len(group), group.count("B")
            if a < 2:
                return 0
            if a == 2:
                return pair[b]
            if a == 3:
                return three[b]
            assert a == 4
            v = sum(four[s.count("B")] for s in combinations(group, 3))
            return F(v, 2)

        # At eleven only A has an excess above the common B/M rate.
        value = letter_fee["B"] * correction(t) + (
            letter_fee["A"] - letter_fee["B"]
        ) * correction("A" * t.count("A"))
        assert value.denominator == 1
        return int(value)

    knots = sorted({0, W, 1000 * p, (p + q) * p, (p + q) ** 2})
    sections = list(zip(knots, knots[1:]))

    def at(tag, x):
        for c, w in normalized(tag):
            if x < w:
                return c
            x -= w
        raise ArithmeticError("interval outside mixture")

    selected = {t: [at(t, x) for x, y in sections] for t in tags if t}

    # A positive hit with the opposite count low already earns the first
    # deduction. Reserve a competitor payment only on the disjoint remainder.
    @cache
    def two(ab, equal, opponent):
        # Work in price units before the weight scale T.
        weights_ab = (F(1, 2),) * 2 if equal else tuple(F(x, W) for x in weights[2])
        u = [min(a * letter_fee[c], (1 - a) * credit) for a, c in zip(weights_ab, ab)]
        samples = []
        for (i, j), row in intersect.items():
            if i + j < (1 if equal else 2):
                continue
            lows = [low(n, i, j, c == "B") for c in ab]
            discount = sum(z * t for z, t in zip(u, lows))
            if opponent:
                w = F(letter_fee[opponent])
                remaining = [
                    (
                        row[opponent == "B"]
                        if c != "B"
                        else max(0, pair[1 + (opponent == "B")] - lows[e]),
                        u[e],
                    )
                    for e, c in enumerate(ab)
                ]
                for amount, cap in sorted(remaining, reverse=True):
                    budget = min(cap, w)
                    discount += amount * budget
                    w -= budget
            samples.append(discount)
        return min(samples)

    @cache
    def directed(t, other):
        if len(t) < 2:
            return 0
        if len(t) == 2:
            expansion = [(t, W)]
        else:
            # Three-vector lists are convex mixtures of equal pairs.
            expansion = [
                (t[:i] + t[i + 1 :], W - 2 * v) for i, v in enumerate(weights[3])
            ]
            assert sum(v for ab, v in expansion) == W
            for i in range(3):
                assert (
                    sum(v for j, (_, v) in enumerate(expansion) if i != j)
                    == 2 * weights[3][i]
                )
        opponent = list(normalized(other)) or [("", W)]
        return scale(
            sum(
                F(v * w, W * W) * two(ab, len(t) == 3, c)
                for ab, v in expansion
                for c, w in opponent
            )
        )

    def union_saving(group):
        return sum(
            (y - x) * union_value("".join(selected[t][a] for t in group))
            for a, (x, y) in enumerate(sections)
        ) * (T // W)

    @cache
    def saving(group):
        size = len(group)
        if size == 1:
            (t,) = group
            return max(
                directed(t, ""),
                gross[t] - direct[t] * (T // 1000) if t in direct else 0,
            )
        coupled = union_saving(group)
        if size == 2:
            coupled = max(coupled, directed(*group), directed(*group[::-1]))
        # Disjoint groups can use different estimates. Hold the last
        # entry on one side to count each bipartition once.
        for split in range(1, 1 << (size - 1)):
            v = tuple(t for i, t in enumerate(group) if split >> i & 1)
            u = tuple(t for i, t in enumerate(group) if not (split >> i & 1))
            coupled = max(coupled, saving(v) + saving(u))
        return coupled

    def bound(group):
        # Common initial intervals couple whole normalized lists. The
        # inner quantile coupling is used only for the union estimate.
        cuts = sorted({0, 1000, *(mass[len(t)] for t in group)})
        base = sum(mass[len(t)] * gross[t] for t in group)
        for x, y in zip(cuts, cuts[1:]):
            portion = tuple(t for t in group if mass[len(t)] > x)
            if portion:
                base -= (y - x) * saving(portion)
        return base * 10 * 2**n

    # The word fee scale is 10^-5, the residual scale 10^-6 and
    # 1/D = 2^n/5^n. The extra 1000 pays for the outer mixture weights.
    denom = 1000 * T * 10**6 * 5**n
    residuals = []
    for c, a, b in rows:
        tariff = dict(A=a, B=b, M=6252496)
        residuals.append(
            {
                t: (
                    (1000 - mass[len(t)]) * c * T
                    + mass[len(t)]
                    * sum(w * tariff[z] for z, w in normalized(t))
                    * (T // W)
                )
                * 5**n
                for t in tags
            }
        )
    winners = [(-1, ())] * len(rows)
    checked = 0
    for group in combinations_with_replacement(tags, 4):
        checked += 1
        price = bound(group)
        for j, table in enumerate(residuals):
            total = price + sum(table[t] for t in group)
            if total > winners[j][0]:
                winners[j] = total, group
    assert checked == comb(len(tags) + 3, 4)
    assert F(winners[0][0], denom) == expected

    # Worked examples. Report word amounts before division by D.
    unit = T * 100000
    if n == 9:
        assert winners[0][1] == ("", "", "ABA", "BAA")
        active = ("ABA", "BAA")
        assert [F(gross[t], unit) for t in active] == [
            F("16773.14568384"),
            F("16503.64305408"),
        ]
        assert F(union_saving(active), unit) == F("3360.2426208")
        separate = sum(saving((t,)) for t in active)
        assert separate == sum(gross[t] - direct[t] * (T // 1000) for t in active)
        assert F(separate, unit) == F("3758.1721632")
        # ABA expands to AA with mass .302, AB or BA otherwise.
        # The other list BAA selects B with mass .488.
        assert two("AB", True, "A") == two("BA", True, "A") == 330838560
        assert two("AB", True, "B") == two("BA", True, "B") == 398160360
        assert two("AA", True, "A") == 323144640
        assert two("AA", True, "B") == 502669440
        assert F(directed(*active[::-1]), unit) == F("3550.89026448")
        assert F(directed(*active), unit) == F("3779.04063888")
        assert saving(active) == directed(*active)
    else:
        assert winners[0][1] == ("", "", "A", "BBB")
        active = ("A", "BBB")
        assert F(gross["A"], unit) == F("395104.46976")
        assert F(gross["BBB"], unit) == F("195955.2")
        assert saving(("BBB",)) == 0
        assert saving(active) == union_saving(active)
        assert F(saving(active), unit) == F("39441.6")
        assert F(single * saving(active), 1000 * unit) == F("18853.0848")
    print("active", *active, "saving on the common interval", F(saving(active), unit))
    print("lists", n, checked, "ceiling", limit)
    for j, (val, group) in enumerate(winners):
        result = F(val, denom)
        print(
            "adverse" if j else "bound",
            n,
            *rows[j],
            [t or "C" for t in group],
            result,
            "round up at 1e-12",
            -(-result * 10**12 // 1),
        )
        if j:
            assert result > limit
        else:
            assert result < limit


def physical(n):
    edges = list(combinations(range(5), 2))
    cuts = list(map(set, edges))
    indicator = [[int(len(set(e) & s) == 1) for s in cuts] for e in edges]
    assert {sum(r) for r in indicator} == {6}
    assert {sum(r) for r in zip(*indicator)} == {6}
    assert F(6**n, 60**n) == F(1, 10**n)
    for name in range(5):
        assert sum(F(1, 20) for e in edges if name in e) == F(1, 5)
        assert sum(F(22 + 2 * ((s + name) % 4), 100) for s in range(4)) == 1
    # The same balanced reply can receive positive C and several masks.
    label_weights = set()
    for s in range(4):
        assigned = []
        for j, cut in enumerate(cuts):
            a = 1 + (s + j) % 7
            b = 2 + s
            m = int(n == 11)
            c = 17 - a - b - m
            assert min(a, b, c) > 0 and a + b + c + m == 17
            names = set(range(5)) - cut
            for omitted in names:
                assert len(cut | (names - {omitted})) == 4 and omitted not in cut
            assigned.append((a, b, m, c))
        label_weights.add(tuple(sum(col) for col in zip(*assigned)))
    assert len(label_weights) == 4
    k = (n + 1) // 2
    D = F(5, 2) ** n
    H = F(".035" if n == 9 else ".036")
    small = F(".04548" if n == 9 else ".06675")
    deep = F(".46" if n == 9 else ".50")
    v = [3**h * 2 ** (n - h) / D for h in range(n + 1)]
    assert sum(comb(n, h) * v[h] for h in range(n + 1)) == 2**n
    credits = sum(comb(n, h) * v[h] * (small if h == k - 1 else deep) for h in range(k))
    fixed_cut = n * (logband(F(5, 2))[0] - logband(6)[1] / 2)
    assert fixed_cut > F(781 * n, 10**6)
    # A fixed cut of mass one fails each cap. For a uniform input and
    # random cuts every balanced reply, even mixed across A, B, M and C,
    # instead passes the local condition with the varying first kernel.
    upper = 2**n * (F(".28") * H - F(".22") * fixed_cut)
    lower = -F(".28") * credits
    assert upper < lower < 0
    print("physical", n, "residual slack floor at 1e-6", (lower - upper) * 10**6 // 1)


def pair_savings(n):
    z = 3562 if n == 9 else 3666
    rates = [z] if n == 9 else [z, 2000]
    credit, deep = (4548, 46000) if n == 9 else (6675, 50000)
    first = F(488, 837) if n == 9 else F(455, 768)
    checked = 0
    fault = False
    for a in [F(1, 2), first]:
        for u, v, w in product(rates, rates, [0, *rates]):
            caps = [min(a * u, (1 - a) * credit), min((1 - a) * v, a * credit)]
            for left in (min(caps[0], w), min(caps[0], max(0, w - caps[1]))):
                right = min(caps[1], w - left)
                assert (
                    0 <= left <= caps[0] and 0 <= right <= caps[1] and left + right <= w
                )
                for x, y, q in product(
                    [-deep, -credit, 0, u], [-deep, -credit, 0, v], [0, w]
                ):
                    P = a * max(0, x) + (1 - a) * max(0, y)
                    N = a * max(0, -x) + (1 - a) * max(0, -y)
                    room = P + q - max(0, P - N, q)
                    hit1 = caps[0] if x > 0 and y < 0 else 0
                    hit2 = caps[1] if y > 0 and x < 0 else 0
                    both1 = left if q and x > 0 else 0
                    both2 = right if q and y > 0 else 0
                    assert hit1 + hit2 + (y >= 0) * both1 + (x >= 0) * both2 <= room
                    fault |= hit1 + hit2 + both1 + both2 > room
                    checked += 1
    assert fault
    print("deductions", n, checked, "unrestricted double charge fails")


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_absolute():
        raise SystemExit(
            "Use python3 -IBS verify.py DIRECTORY with an absolute directory."
        )
    positive, signed = tables(Path(sys.argv[1]))
    for n in (9, 11):
        physical(n)
        pair_savings(n)
        compare(n, positive, signed)


if __name__ == "__main__":
    main()
