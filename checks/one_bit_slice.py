"""Hold one bit fixed for two different center arrangements. All fees in nats."""

from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
proof = run_path(str(HERE / "three_centers.py"))
simple = proof["pair"]
linear = run_path(str(HERE / "affine_refunds.py"))
D = linear["D"]
ceil = proof["ceil"]
assert D == 10**10

# Opposite pairs at distances 1, n−1 and n, then an exceptional mixed triple.
PAIRS = {
    20: (965, (0, 0, 0, 0, 0, 33, 68411, 108764, 115936, 65236)),
    21: (945, (9823, 14510, 25746, 0, 0, 9305, 121330, 120278, 107708, 108736, 96407)),
    22: (965, (0, 0, 0, 0, 0, 0, 4, 71084, 100477, 116719, 50070)),
}
TRIPLE = (
    {9: 20272, 12: 43720, 13: 37470, 14: 54088, 15: 295},
    {8: 1190, 9: 19073, 12: 43722, 13: 843, 14: 49007, 15: 40},
)
LAMBDA, FEE = F(".965"), F(".077")
SOURCES = {11: 2600, 12: 4300, 13: 3000}


def ordinary(rows, fees):
    r = len(fees) - 1
    assert len(rows) == r + 1
    scores = [0] * len(rows[0])
    for t, (row, fee) in enumerate(zip(rows, fees, strict=True)):
        if t:
            scores = simple["parents"](scores, t)
        scores = [a + comb(r, t) * max(0, b - fee) for a, b in zip(scores, row, strict=True)]
    return max(scores)


def split(n):
    r = n - 1
    price, cuts = PAIRS[n]
    lam, f = F(price, 1000), F(".15")
    unit = simple["D"]
    table = proof["rows"](n, lam, f, 4096)
    fees = [cuts[min(t, r - t)] * (unit // 10**6) for t in range(n)]
    paid = sum(comb(r, t) * w for t, w in enumerate(fees))
    total = 2 * paid + 4 * sum(ordinary(table[j:j+n], fees) for j in (0, 1))
    slack = f - F(n * 781, 10**6) - F(total, unit * 2**n)
    assert slack > F(".00003")
    print("Fixed-bit quartets, length and lower margin in billionths", n, slack * 10**9 // 1)
    return slack


def balanced_part():
    # Only three of those centers. The cutoff can now depend on the special bit.
    grid = 512
    table = linear["rows"](22, LAMBDA, FEE, grid)

    def along(rows, charges):
        earlier = [0] * (grid + 1)
        for k, (row, charge) in enumerate(zip(rows, charges, strict=True)):
            if k:
                earlier = continuous([(k, earlier)], grid, 0)
            best = 0
            for i, value in enumerate(row):
                best = max(best, earlier[i] + comb(21, k) * max(0, value - charge))
                earlier[i] = best
        return earlier[-1]

    total = 0
    for j in (0, 1):
        fees = [TRIPLE[j].get(t, 0) * (D // 10**6) for t in range(22)]
        paid = sum(comb(21, t) * v for t, v in enumerate(fees))
        total += paid + along(table[:-1], fees) + along(table[1:], fees)
        total += along(table[j:j+22], fees[::-1])
    claim = 3 * (FEE - F(22 * 781, 10**6)) / 4
    excess = F(total, D * 2**22) - claim
    assert excess < F(".001620")
    print("Fixed-bit triple, upper excess in billionths", -(-excess * 10**9 // 1))
    return excess


def continuous(groups, grid, penalty):
    """Price both ends of every interval. Deduct a capped drift penalty if present."""
    G = grid
    k = sum(a for a, _ in groups)
    hulls = [[G] for _ in groups]
    out = [0] * (G + 1)
    # If p is smaller than the charge k*penalty/G, the separable dual
    # endpoint with exactly that charge is a valid replacement.
    if penalty:
        loose = [0] * (G + 1)
        for a, y in groups:
            m = 0
            for i in range(G, -1, -1):
                m = max(G * y[i], m - k * penalty)
                loose[i] += m * a
        loose = [ceil(v, G * k) for v in loose]
    for i in range(G, 0, -1):
        if i < G:
            for (_, y), hull in zip(groups, hulls, strict=True):
                simple["insert"](hull, y, i)
        pos = [len(h) - 1 for h in hulls]
        budget = G - i
        p, q = (max(y[G] - y[G-1] for _, y in groups) if i == G else 0), 1
        while budget:
            p, q, selected = 0, 1, None
            for j, u in enumerate(pos):
                if not u:
                    continue
                _, y = groups[j]
                lo, hi = hulls[j][u], hulls[j][u - 1]
                if (y[hi] - y[lo]) * q > p * (hi - lo):
                    p, q, selected = y[hi] - y[lo], hi - lo, j
            if selected is None or groups[selected][0] * q >= budget:
                break
            budget -= groups[selected][0] * q
            pos[selected] -= 1
        a0, a1 = 0, 0
        for j, (a, y) in enumerate(groups):
            end = hulls[j][pos[j]]
            value = q * y[end] - p * (end - i)
            a0 += a * max(q * y[i - 1], value - p)
            a1 += a * value
        for x, base in ((i - 1, a0), (i, a1)):
            upper = ceil(base + p * (G - x), k * q)
            if penalty:
                flat = upper - k * penalty // 25
                if p * G >= q * k * penalty:
                    reduced = upper - penalty * (G - x) // G
                else:
                    reduced = loose[x]
                upper = max(flat, reduced)
            out[x] = max(out[x], upper)
    return out


def arrangement(d, flag, extra, high, rows, G):
    """The last candidate. Its singleton may or may not occupy the exceptional site."""
    z = (21 - d, d, 0) if extra == 2 else (20 - d, d, 1)
    levels = [[] for _ in range(22)]
    for u in product(*(range(x + 1) for x in z)):
        levels[sum(u)].append(u)
    unit = 2**21 * (D // 10**6)
    previous = {}
    for k, level in enumerate(levels):
        current = {}
        price = SOURCES.get(k, 0) * unit if high else 0
        paid = sum(v * j for j, v in SOURCES.items()) * unit if not high and k == 15 else 0
        for u in level:
            first, other, single = u
            t = first + d - other
            if extra == 2:
                j = high ^ flag
            else:
                j = single ^ extra
                t += high ^ flag
            fee = TRIPLE[j].get(t, 0) * (D // 10**6)
            groups = []
            for index, count in enumerate(u):
                if count:
                    child = u[:index] + (count - 1,) + u[index+1:]
                    groups.append((count, previous[child]))
            before = continuous(groups, G, price) if k else [0] * (G + 1)
            v, top = [], 0
            for i, value in enumerate(before):
                bonus = ceil(paid * min(3*G, 5*(G - i)), 75 * G) if paid else 0
                top = max(top, value + comb(21, k) * max(0, rows[k][i] - fee) + bonus)
                v.append(top)
            current[u] = v
        previous = current
    return previous[z][-1]


def fourth():
    G = 160
    assert G % 5 == 0
    h = linear["cost"](LAMBDA, FEE)
    start = LAMBDA * F(4, 5)**21 * F(2, 5)
    tables = [[linear["row"](start * 4**j * F(3, 2)**k, h, G) for k in range(22)]
              for j in range(2)]
    count, largest = 0, 0
    for d in range(22):
        for flip in (0, 1):
            for extra in ((0, 1, 2) if d <= 20 else (2,)):
                amount = sum(arrangement(d, flip, extra, j, table, G)
                             for j, table in enumerate(tables))
                count += 1
                largest = max(largest, amount)
    saving = (FEE - F(22 * 781, 10**6)) / 4 - F(largest, D * 2**22)
    assert count == 128 and saving > F(".001640")
    print("Fourth placements, saving lower in billionths", count, saving * 10**9 // 1)
    return saving


if __name__ == "__main__":
    for n in PAIRS:
        split(n)
    assert fourth() - balanced_part() > F(".000020")
