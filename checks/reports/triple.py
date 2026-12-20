"""Rebuild the two-mark triple, its finite gated product and communication exponents.

The integer weights MAIN and AUX and the fitted strength are reproduced
from the second entries of the public checks/weak_lines.py tables MAIN,
AUX and T. They are included here so this calculation is self-contained.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import prod

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

MAIN = {
    (0, 0): 909208023664,
    (1, 0): 702569836458,
    (2, 0): 371948736935,
    (3, -1): -171957936065943837,
    (3, 1): 171955539062972429,
}
AUX = {
    "000": -826518407804352,
    "001": -666269572549142,
    "002": -683193840628964,
    "003": -522945003076994,
    "011": -3087522415503578,
    "012": 1326737696844285,
    "013": -1094515628667635,
    "022": -1658064080426707,
    "023": 351867261104284,
    "033": -219703414488059,
    "111": 163865501124704121,
    "112": -144861401713939888,
    "113": 22090825936184033,
    "122": 121474719348099977,
    "123": -24713913329464113,
    "133": -1527999632384558,
    "222": -96685331278470941,
    "223": 26447203641624059,
    "233": 1382186360694735,
    "333": 71782196497158,
}
NUM, DEN = 4547580510346296454907596, 10**29
TAU = F(NUM, DEN)
SITES = range(5)
TRIPLES = tuple(product(SITES, repeat=3))
MARKS = (1, -1, 0, 0, 0)
U = {x: prod(MARKS[i] for i in x) for x in TRIPLES}
TWO = tuple(combinations(SITES, 2))
SCALE = 10**42


def base(n, d):
    # Positive odd series, no rounded powers.
    assert 0 < d <= n <= 2 * d
    a, b = n - d, n + d
    total = 0
    for i in range(1, 91, 2):
        total += 2 * SCALE * a**i // (i * b**i)
    return total


LN2 = base(2, 1)
assert 2 * 9 * SCALE < 8 * 91 * 3**91


@cache
def logint(n):
    k = n.bit_length() - 1
    assert 0 <= k < 500
    return k * LN2 + base(n, 1 << k)


def raw(s, c, pairs):
    signs = tuple(sum(MARKS[i] for i in side) for side in c)
    v = prod(MARKS[left] + MARKS[right] for left, right in pairs)
    if any(signs):
        key = sorted(
            str(z * (2 * MARKS[left] - MARKS[right]))
            for z, (left, right) in zip(signs, pairs)
        )
        bump = AUX["".join(key)]
    else:
        bump = MAIN[sum(right < 2 for _, right in pairs), s * v]
    return 10**22 + bump


def tables(s):
    for c in product(TWO, repeat=3):
        main = all(min(side) >= 2 for side in c)
        if not main and prod(sum(MARKS[i] for i in side) for side in c) != -s:
            continue
        edges = [[(i, j) for i in side for j in SITES if j not in side] for side in c]
        rows = []
        for pairs in product(*edges):
            a = tuple(tuple(sorted(e)) for e in pairs)
            w = raw(s, c, pairs)
            assert 999 * 10**19 < w < 1001 * 10**19
            rows.append((a, w))
        yield main, rows


def moments(rows):
    return sum(w * prod(MARKS[i] + MARKS[j] for i, j in a) for a, w in rows)


def build():
    priors = []
    cells = [Counter() for _ in range(3)]
    boxes = [Counter() for _ in range(3)]
    labels = Counter()
    rank_counts = Counter()
    for s in (1, -1):
        cuts = list(tables(s))
        assert Counter(row[0] for row in cuts) == {True: 27, False: 108}
        (m,) = {s * moments(r) for main, r in cuts if main}
        (z,) = {-s * moments(r) for main, r in cuts if not main}
        assert m > 0 and z > 0
        p = Counter()
        for main, rows in cuts:
            per_loss = {e: [] for e in TRIPLES}
            for a, w in rows:
                mass = w * (4 * z if main else m)
                p[a] += mass
                for x in product(*a):
                    e = tuple(i + j - t for (i, j), t in zip(a, x))
                    per_loss[e].append((mass, s * U[x]))
            for e, row in per_loss.items():
                rank_counts[len(row)] += 1
                for j, strength in enumerate((NUM, -NUM, 0)):
                    nums = [w * (DEN + strength * u) for w, u in row]
                    total = sum(nums)
                    assert 32 * min(nums) > total
                    cells[j].update(nums)
                    boxes[j][total] += 1
            labels[s, main] += sum(
                sum(w * (DEN + NUM * u) for w, u in row) for row in per_loss.values()
            )
        assert len(p) == 1000 and min(p.values()) > 0
        priors.append(p)
    assert priors[0] == priors[1]
    assert rank_counts == {8: 7290, 12: 14580, 18: 9720, 27: 2160}
    total = sum(priors[0].values()) * 16 * DEN
    assert sum(labels.values()) == total
    assert labels[1, True] == labels[-1, True]
    assert labels[1, False] == labels[-1, False]

    def score(hist):
        assert sum(m * n for m, n in hist.items()) == total
        return sum(m * n * logint(m) for m, n in hist.items())

    for j in range(3):
        v = F(score(boxes[j]) - score(cells[j]), total) - 3 * F(logint(6), 2)
        # Every integer logarithm has error < 500*46 units.
        margin = 4 * 500 * 46
        lo = (v - margin) / (LN2 + (46 if v > 0 else 0))
        hi = (v + margin) / (LN2 + (46 if v < 0 else 0))
        show(("intended", "reversed", "coin")[j] + " gain bits", lo, hi, 10**29)
        if j == 0:
            assert F("4.78098828995126e-14") < lo < hi < F("4.78098828995127e-14")
        else:
            assert hi < F("-5e-11")
    print("one triple ranks", sorted(rank_counts.items()))
    print("unrestricted aux mass", float(F(2 * labels[1, False], total)))
    p = priors[0]
    # A full symmetry check of pair prior, separate from survivor symmetry.
    by_class = {}
    for a, mass in p.items():
        key = tuple(sum(j < 2 for j in e) for e in a)
        assert by_class.setdefault(key, mass) == mass
    xmass = Counter()
    for a, w in p.items():
        xmass.update({x: w for x in product(*a)})
    den = 8 * sum(p.values())
    assert len(xmass) == 125 and sum(xmass.values()) == den
    by_count = {}
    for x, mass in xmass.items():
        count = sum(i < 2 for i in x)
        assert by_count.setdefault(count, mass) == mass
    ratio = [F(125 * by_count[i], den) for i in range(4)]
    print("P_X/U", list(map(float, ratio)))
    logs = [F(logint(r.numerator) - logint(r.denominator), SCALE) for r in ratio]
    freq = [
        F(sum(m for x, m in xmass.items() if sum(i < 2 for i in x) == j), den)
        for j in range(4)
    ]
    print("counts", list(map(float, freq)))
    print("logs", list(map(float, logs)))
    print("D", float(sum(p * value for p, value in zip(freq, logs))))
    return ratio, freq, logs


def exp_upper(z):
    # Exact Taylor polynomial and a uniform remainder majorant.
    assert abs(z) < F(1, 10)
    return 1 + z + z**2 / 2 + z**3 / 6 + abs(z) ** 4 / 20


def cutoff_checks(ratio, freq, logs):
    err = F(500 * 46, SCALE)
    mean = sum(p * z for p, z in zip(freq, logs))
    assert F(".02832044401325") < mean - err < mean + err < F(".02832044401326")
    assert F(".03707585647828") < freq[3] < F(".03707585647829")
    assert freq[3] * TAU**2 < F("8e-11")
    assert 0 < TAU < F("5e-5")
    assert logs[0] - err > F(".315") and logs[3] - err > F("-.546")
    assert logs[0] + err < F(".316") and logs[3] + err < F("-.545")
    assert max(logs[1:]) + 2 * err < logs[0]
    assert logs[3] + logs[0] + 2 * err < 0
    for a, divisor, rate, k in [
        (F(".024"), 12, F(".000168"), 300000),
        (F(".028"), 192, F(".00000092"), 56000000),
        (F(".030"), -32, F(".000025"), 300000),
    ]:
        mgf = sum(
            p * exp_upper((a - z) / divisor + err / abs(divisor))
            for p, z in zip(freq, logs)
        )
        assert mgf < 1 - rate
        if divisor > 0:
            assert k * rate >= 50
        else:
            assert k * rate >= 7
        print("cut", float(a), "tilt", divisor, "1 - upper mgf", float(1 - mgf))
    assert F(27, 10) ** 50 > 3 * 10**21
    assert F(27, 10) ** 7 > 1000
    assert F("4.78098828995126e-14") / 3 - F(1, 10**21) > F("1.5936626e-14")
    assert 2 * 10**31 * F("2e-14") ** 2 / 36 > 220

    # A nontrivial four-triple gate. Integrate by mark counts and parity.
    # Each atom is (one-triple uniform mass, mark count, signed product).
    atoms = [
        (F(27, 125), 0, 0),
        (F(54, 125), 1, 0),
        (F(36, 125), 2, 0),
        (F(4, 125), 3, -1),
        (F(4, 125), 3, 1),
    ]
    k = 4
    signs = list(product([-1, 1], repeat=k))
    uniform, actual = Counter(), Counter()
    gap = Counter()
    agree = Counter()
    gates = []
    check = F(0)
    for xs in product(atoms, repeat=k):
        mass = prod(x[0] for x in xs)
        lik = prod(ratio[x[1]] for x in xs)
        score = sum(logs[x[1]] for x in xs)
        assert abs(score - F(".024") * k) > k * err
        keep = score > F(".024") * k
        if keep:
            gates.append(mass)
            r = sum(x[1] == 3 for x in xs)
            check += 2 * mass * ((1 + TAU**2) ** r - (1 - TAU**2) ** r)
        cols = [
            prod(DEN + NUM * s * x[2] for s, x in zip(sign, xs)) if keep else DEN**k
            for sign in signs
        ]
        assert sum(cols) == 2**k * DEN**k
        for j, col in enumerate(cols):
            uniform[j] += mass * col
            actual[j] += mass * lik * col
            gap[j] += mass * (col - cols[0]) ** 2
            agree[j] += mass * abs(col - cols[0])
    assert set(uniform.values()) == set(actual.values()) == {DEN**k}
    assert (
        set(agree) == set(uniform)
        and agree[0] == 0
        and min(agree[j] for j in range(1, 16)) > 0
    )
    assert max(gap.values()) == gap[15] == check * DEN ** (2 * k)
    assert 0 < sum(gates) < 1
    assert (
        check / sum(gates) ** 2 > check
    )  # separating a rejection increases this pair distance
    print("k=4 uniform accepted", float(sum(gates)), "diameter squared", float(check))


def show(label, lo, hi, scale=10**15):
    assert lo <= hi
    print(
        label,
        "endpoints in units of 1/" + str(scale),
        lo * scale // 1,
        -(-hi * scale // 1),
    )


def unit_log(x):
    assert 1 <= x <= 3
    z = (F(x) - 1) / (F(x) + 1)
    v = sum(2 * z**j / j for j in range(1, 121, 2))
    return v, v + 2 * z**121 / (121 * (1 - z**2))


def information(t):
    # D(Ber((1+t)/2) || Ber(1/2))
    assert 0 < t < 1
    low = sum(t ** (2 * j) / (2 * j * (2 * j - 1)) for j in range(1, 6))
    return low, low + t**12 / (132 * (1 - t**2))


def orientation():
    main, aux = [], []
    for actual_main, rows in tables(1):
        (main if actual_main else aux).append(rows)
    (m,) = {moments(r) for r in main}
    (z,) = {-moments(r) for r in aux}
    assert min(m, z) > 0
    marked = MARKS
    complete = all_crossing = product_mass = 0
    for family, weight in ((main, 4 * z), (aux, m)):
        for rows in family:
            for a, unit in rows:
                v = prod(marked[i] + marked[j] for i, j in a)
                values = [prod(marked[i] for i in x) for x in product(*a)]
                assert sum(values) == v
                complete += unit * weight
                all_crossing += v**2 * unit * weight
                product_mass += sum(value**2 for value in values) * unit * weight
    p = F(product_mass, 8 * complete)
    c = F(all_crossing, complete)
    assert F(".03707585647828") < p < F(".03707585647829")
    assert 0 < c < 1
    t = TAU
    l2, h2 = unit_log(2)
    a, b = information(t)
    x, y = information(t / 8)
    low = p * a - c * y
    high = p * b - c * x
    assert 0 < low < high < F("4e-11")
    show("mixed marked pairs on all axes", c, c)
    assert F("4.8407085006e-11") < low / h2 < high / l2 < F("4.8407085007e-11")
    show("triple orientation beta (nats)", low, high, 10**21)
    show("triple first bits", low / h2, high / l2, 10**21)
    dl, dh = F(".02832044401325"), F(".02832044401326")
    show("natural exponent of squared RMS diameter", low - dh, high - dl)
    assert high - dl < -F(".02832044397")


if __name__ == "__main__":
    cutoff_checks(*build())
    orientation()
