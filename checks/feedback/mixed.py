"""Two balanced crossings with one disjoint and one intersecting axis.

Run python3 -IBS mixed.py. See damping/mixed-inputs.md for the result
and damping/mixed-rows.md for the proofs of the rational checks.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import isqrt, log as flog
from pathlib import Path
import stat
import sys

if (
    not __debug__
    or sys.argv[1:]
    or sys.implementation.name != "cpython"
    or sys.version_info < (3, 12)
):
    raise SystemExit("Use CPython 3.12+ with assertions and no arguments")


def read_data():
    path = Path(__file__).absolute().with_name("selectors.txt")
    digest = "96032d5253915e68888c01a0d6bca7a97a2d937c50b2df986ccbfeffe6562df5"
    try:
        if stat.S_ISREG(path.lstat().st_mode):
            data = path.read_bytes()
            if sha256(data).hexdigest() == digest:
                return data.decode("ascii").splitlines()
    except OSError:
        pass
    raise SystemExit("Missing or altered selectors.txt")


S = 10**28
safe = F(1, 10**10)


@cache
def log_unit(x):
    assert 1 <= x <= 2
    u = (x - 1) / (x + 1)
    a, b = u.numerator, u.denominator
    return sum(2 * S * a**j // (j * b**j) for j in range(1, 80, 2))


def log(x):
    x = F(x)
    assert x > 0
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x >= 2:
        x /= 2
        k += 1
    assert abs(k) <= 24
    return F(log_unit(x) + k * log_unit(F(2)), S)


def root(x):
    assert 0 < x <= 9
    return F(isqrt(int(x * S * S)), S)


m = [a * b for a, b in product((2, 2, 1), (1, 1, 1, 2))]
words = [
    "0103",
    "0112",
    "0102",
    "0113",
    "0203",
    "0212",
    "0202",
    "0213",
    "0101",
    "0123",
    "1203",
    "1212",
    "1201",
    "1223",
]
tags = "HJABCDEFUVWXYZ"


def reflect(i):
    return 4 * [1, 0, 2][i // 4] + [0, 2, 1, 3][i % 4]


refl = [reflect(i) for i in range(12)]


def swap(i):
    return i if i < 2 else i + 6 if i < 8 else i - 6


def rows():
    """Map each cut pair and loss to its list of (word, survivor) cells."""
    out = {}
    for a in "012":
        for c in ["0", "1", "2", "3", "01", "02", "03"]:
            data = defaultdict(list)
            for idx, e in enumerate(words):
                f, g = e[:2], e[2:]
                if a not in f or len(set(c) & set(g)) != 1:
                    continue
                for s, t in product(f, g):
                    u = f.replace(s, "") + g.replace(t, "")
                    y = int(s) * 4 + int(t)
                    data[u].append((idx, y))
            out[a + c] = dict(data)
    return out


rl = rows()
margins = []


def positive(J):
    # Exact Schur complements.
    while J:
        if J[0][0] <= 0:
            return False
        J = [[x - h[0] * y / J[0][0] for x, y in zip(h[1:], J[0][1:])] for h in J[1:]]
    return True


def propose(B):
    # Newton for g=0 starting at ones, damp until J stays positive.
    A = [list(map(float, row)) for row in B]
    n = len(A)
    y = [1.0] * n

    def system(y):
        out = []
        for i, row in enumerate(A):
            line = row.copy()
            line[i] += 2 + 2 * flog(y[i])
            line.append(2 * y[i])
            for j, previous in enumerate(out):
                a = line[j] / previous[j]
                line = [b - a * c for b, c in zip(line, previous)]
            if line[i] < 1e-7:
                return None
            out.append(line)
        for i in reversed(range(n)):
            row = out[i]
            row[-1] = (
                row[-1] - sum(row[j] * out[j][-1] for j in range(i + 1, n))
            ) / row[i]
        return [row[-1] for row in out]

    for _ in range(18):
        t = system(y)
        if t is None or max(abs(a - b) for a, b in zip(y, t)) < 1e-8:
            break
        for _ in range(24):
            if min(t) > 0.01 and system(t) is not None:
                break
            t = [(a + b) / 2 for a, b in zip(y, t)]
        else:
            break
        y = t
    return [F(min(10**7, round(z * 10**7) + 10), 10**7) for z in y]


@cache
def check_cached(key, exact):
    B = list(map(list, key))
    assert 2 <= len(B) <= 5
    if exact:
        sq = [F(z, sum(exact)) for z in exact]
        y = list(map(root, sq))
    else:
        y = propose(B)
        sq = [z * z for z in y]
    if not all(F(1, 100) < a <= 1 for a in y):
        return False
    J = [
        [x + ((2 + log(sq[i])) if i == j else 0) for j, x in enumerate(row)]
        for i, row in enumerate(B)
    ]
    if not positive(
        [[x - safe * (i == j) for j, x in enumerate(row)] for i, row in enumerate(J)]
    ):
        return False
    g = [sum(x * z for x, z in zip(row, y)) - 2 * y[i] for i, row in enumerate(J)]
    f = sum((x - z) * z for x, z in zip(g, y))
    if exact:
        assert max(map(abs, g)) < safe and abs(1 + f) < safe
        return True

    # J_ii >= 0 gives y_i >= exp(-1-B_ii/2).
    def lower(diag):
        q = 10**10
        a = int((1 - (1 + (diag + safe) / 2) / 4096) * q)
        for _ in range(12):
            a = a * a // q
        assert 0 < a < q
        return F(a, q)

    margin = (
        1
        + f
        - 2
        * sum(
            max(gi * (yi - lower(B[i][i])), gi * (yi - 1))
            for i, (gi, yi) in enumerate(zip(g, y))
        )
        - safe
    )
    if margin <= 0 and all(F(1, 100) < z < 1 for z in g):
        # Test one additional quadratic form of the minimizer's Hessian.
        # For L_i <= exp(-1-B_ii/2), J_ii <= 2*(y_i/L_i - 1).
        # Use the vector with coordinates +/-sqrt(g_i L_i).
        u = [root(z * lower(B[i][i])) for i, z in enumerate(g)]
        margin -= min(
            2
            * sum(
                s[i] * s[j] * u[i] * u[j] * B[i][j]
                for i, j in combinations(range(len(g)), 2)
            )
            for s in product((-1, 1), repeat=len(g))
        )
    if margin <= 0:
        return False
    margins.append(margin)
    return True


PREPARING = ("001", "102")
STARS = tuple(a + b for a, b in product("01", "0123"))
D = 10**14
SPECIAL = [0, 3, 4, 7, 9]
MAIN = [{tuple(row) for row in rl[r].values()} for r in PREPARING]
COVER = [{a for row in g for a, i in row} for g in MAIN]


def multiplicity(w):
    return (2 if "2" in w[:2] else 4) * (2 if "3" in w[2:] else 1)


def decode(lines):
    assert len(lines) == 14
    table = {}
    for a, line in enumerate(lines):
        values = list(map(int, line.split()))
        assert len(values) == 36
        for i in range(12):
            z = tuple(F(v, D) for v in values[3 * i : 3 * i + 3])
            assert sum(map(abs, z)) < 40
            table[a, i] = z
    return table


def exact(table, side):
    for row in MAIN[side]:
        M = sum(m[i] for a, i in row)
        for a, i in row:
            u, v, z = map(sum, zip(*(table[a, j] for b, j in row)))
            assert u.denominator == v.denominator == 1 and z == 0
            assert F(2) ** int(u) * F(3) ** int(v) == F(M, m[i])
            for b, j in row:
                assert all(
                    m[i] * p == m[j] * q
                    for p, q in zip(table[a, j], table[b, i], strict=True)
                )


def prices(lines):
    assert len(lines) == 246
    tables = [decode(lines[14 * t : 14 * t + 14]) for t in range(17)]
    for t, table in enumerate(tables):
        for s in range(2):
            if t == 16 or s != t % 2:
                exact(table, s)
    return [
        {key: u * log(2) + v * log(3) + w for key, (u, v, w) in tab.items()}
        for tab in tables
    ]


def differences(tables):
    base = tables[-1]
    return [
        [
            sum(multiplicity(words[a]) * (p[a, i] - base[a, i]) for a in COVER[t % 2])
            for i in range(12)
        ]
        for t, p in enumerate(tables[:-1])
    ]


def reply_prices(tables, diff, lines, r, envelope=None):
    """Adjust one reply. For each error test take a uniform entrywise lower bound."""
    base = tables[-1]
    out = base.copy()
    f, k = map(int, r)
    active = sorted({a for row in rl[r].values() for a, i in row})
    factors = [F(int(v), D) for v in lines[238 + STARS.index(r)].split()]
    assert len(factors) == 2 * len(active) == 10 and all(0 < z < 1 for z in factors)
    h = int("0213"[k]) if f else k
    for j, a in enumerate(active):
        word = swap(a) if f else a
        group = h if h != 3 else 3 + SPECIAL.index(word)
        for i in range(12):
            y = refl[i] if f else i
            pair = [(factors[2 * j + s], 2 * group + s) for s in (0, 1)]
            out[a, i] -= sum(v * diff[t][y] for v, t in pair)
            if envelope is None:
                continue

            def amount(corner):
                # Reflect the auxiliary table only. Keep the reference fixed.
                loss = []
                for b in range(14):
                    w = swap(b) if f else b
                    loss.append(
                        abs(sum(v * (tables[t][w, y] - base[b, i]) for v, t in corner))
                    )
                if kind == "sum":
                    return max(loss)
                assert kind == "max"
                return sum(
                    z * multiplicity(w) for w, z in zip(words, loss, strict=True)
                )

            kind, den = envelope
            out[a, i] -= max(map(amount, [pair[:1], pair[1:], pair])) / den
    return out


def matrix(q, sub):
    return tuple(tuple(root(q[a, j] * q[b, i]) for b, j in sub) for a, i in sub)


def supports(r):
    for row in rl[r].values():
        for n in range(2, len(row) + 1):
            yield from combinations(row, n)


def verify(tables, diff, lines):
    tally = Counter()
    for t, p in enumerate(tables):
        checked = set()
        for r in rl:
            moved = t == 16 and r in STARS
            q = reply_prices(tables, diff, lines, r) if moved else p
            assert all(F(".001") < z < 3 for z in q.values())
            for sub in supports(r):
                key = (r if moved else None, sub)
                if key in checked:
                    continue
                checked.add(key)
                tie = not moved and any(
                    sub in MAIN[s] for s in range(2) if t == 16 or t % 2 != s
                )
                weights = tuple(m[i] for a, i in sub) if tie else ()
                assert check_cached(matrix(q, sub), weights), (t, r, sub)
                tally["exact" if tie else "strict"] += 1
                if sum(words[a][:2] == "01" for a, i in sub) == 3:
                    tally["triple"] += 1
    assert tally == {"exact": 216, "strict": 4260, "triple": 552}
    assert check_cached.cache_info().misses == 4454
    assert min(margins) > F(47, 10**6)
    print("216 exact and 4260 strict supports, including 552 with a triple")
    print("4454 matrix checks, least strict tangent margin above 0.000047")


def verify_errors(tables, diff, lines):
    check_cached.cache_clear()
    margins.clear()
    for kind, den in [("sum", 500), ("max", 10000)]:
        used = 0
        for r in STARS:
            q = reply_prices(tables, diff, lines, r, (kind, den))
            assert all(F(".0001") < z < 3 for z in q.values())
            for sub in supports(r):
                assert check_cached(matrix(q, sub), ()), (kind, r, sub)
                used += 1
        assert used == 264
        print(kind, "error ratio 1/" + str(den), "passes 264 strict supports")
    assert min(margins) > F(111, 10**6)
    print("Least strict tangent margin above 0.000111 on both lower tables")


def adverse(tables, diff, lines):
    (triple,) = [row for row in rl["03"].values() if len(row) == 3]
    assert triple == [(0, 0), (3, 1), (9, 2)]
    direct = sum(tables[-1][a, j] for a, i in triple for b, j in triple)
    assert 3 * log(3) - direct > F(".30391")
    # At larger error ratios a lower table can fail even if the actual bound holds.
    for kind, den in [("sum", 200), ("max", 5000)]:
        for r, vals in [
            ("03", [505, 494, 370, 330, 506]),
            ("13", [505, 506, 494, 370, 330]),
        ]:
            q = reply_prices(tables, diff, lines, r, (kind, den))
            assert all(F(".0001") < z < 3 for z in q.values())
            (row,) = [row for row in rl[r].values() if len(row) == 5]
            y = [F(z, 1000) for z in vals]
            mass = sum(z * z for z in y)
            B = matrix(q, row)
            form = sum(
                u * v * B[i][j] for i, u in enumerate(y) for j, v in enumerate(y)
            )
            gap = form + sum(z * z * log(z * z / mass) for z in y)
            assert gap < F("-.000218") - safe
    print("Unadjusted triple and four larger lower-table counterchecks passed")


def color_checks():
    assert len(rl) == 21 and [len(g) for g in MAIN] == [12, 12]
    assert COVER[0] & COVER[1] == {0, 1}
    assert COVER[0] | COVER[1] == set(range(14))
    assert [sum(multiplicity(words[a]) for a in A) for A in COVER] == [36, 36]
    assert [tags[a] for a in SPECIAL] == list("HBCFV")

    def reflected(s, p):
        return "".join(sorted(p[int(t)] for t in s))

    for a, w in enumerate(words):
        assert words[swap(a)] == reflected(w[:2], "102") + reflected(w[2:], "0213")
        assert multiplicity(w) == multiplicity(words[swap(a)])
    assert all(m[refl[i]] == m[i] for i in range(12))
    assert {swap(a) for a in COVER[0]} == COVER[1]

    # Each preparing row contains an exclusive word. Each survivor occurs
    # on an exclusive word for either preparation, with no restriction on loss.
    for b in (0, 1):
        exclusive = COVER[b] - COVER[1 - b]
        assert all(any(a in exclusive for a, i in row) for row in MAIN[b])
        assert {i for row in MAIN[b] for a, i in row if a in exclusive} == set(
            range(12)
        )
    seen = {0}
    while True:
        boxes = [{i for a, i in row} for row in MAIN[0] | MAIN[1]]
        new = seen.union(*(box for box in boxes if seen & box))
        if new == seen:
            break
        seen = new
    assert len(seen) == 12


def physical_checks():
    """Check the physical words, restrictions, and nearest extra crossings."""
    edges = list(combinations(range(5), 2))
    pairs = list(product(edges, repeat=2))
    parts = (((0, 1), (2, 3), (4,)), ((0,), (1,), (2,), (3, 4)))
    reps = list(product(*(product(*axis) for axis in parts)))
    assert len(reps) == 8
    active = {r: {a for row in g.values() for a, i in row} for r, g in rl.items()}
    cuts = [(i,) for i in range(5)] + edges
    replies = list(product(cuts, repeat=2))
    assert len(replies) == 225

    def accepts(R, w):
        return all((u in cut) != (v in cut) for cut, (u, v) in zip(R, w))

    def lift(T, w):
        return tuple(
            tuple(sorted(s[int(i)] for i in e)) for s, e in zip(T, (w[:2], w[2:]))
        )

    def project(T, R):
        for r in rl:
            if all(
                len({(site in cut) == (str(j) in side) for j, site in enumerate(t)})
                == 1
                for cut, t, side in zip(R, T, (r[0], r[1:]))
            ):
                return r
        return None

    covered = {R: {w for w in pairs if accepts(R, w)} for R in replies}
    assert all(sum(w in v for v in covered.values()) == 64 for w in pairs)
    original = [((0, 1), (0, 1)), ((2, 3), (0, 2))]
    A, B = [covered[R] for R in original]
    union = A | B
    assert (len(A), len(B), len(A & B), len(union)) == (36, 36, 12, 60)
    weights = Counter()
    choices = set(replies)
    for T in reps:
        lifted = [lift(T, w) for w in words]
        for a, w in enumerate(lifted):
            assert (w in A, w in B) == (a in COVER[0], a in COVER[1])
            weights[w] += multiplicity(words[a])
            for i, j in product(words[a][:2], words[a][2:]):
                u, v = words[a][:2].replace(i, ""), words[a][2:].replace(j, "")
                assert m[4 * int(i) + int(j)] * m[4 * int(u) + int(v)] == multiplicity(
                    words[a]
                )
        for R in replies:
            r = project(T, R)
            assert {a for a, w in enumerate(lifted) if w in covered[R]} == active.get(
                r, set()
            )
            if r not in PREPARING:
                choices.discard(R)
    assert set(weights) == union and set(weights.values()) == {8}
    assert choices == set(original)
    extra = {R: covered[R] - union for R in pairs}
    assert {R for R, v in extra.items() if not v} == set(original)
    assert min(len(v) for v in extra.values() if v) == 4
    assert {R for R, v in extra.items() if len(v) == 4} == {
        (u, (3, 4)) for u in [(0, 1), (2, 3)]
    }
    assert extra[((0, 1), (3, 4))] == {lift(T, "0223") for T in reps}
    assert rl["03"]["10"] == [(0, 3)]
    assert rl["102"]["10"] == [(0, 3), (8, 1), (10, 11), (12, 9)]
    assert 5**5 > 9 * 4**4
    print(
        "60 physical words, 8 representative tables, 225 replies and two nearest additions passed"
    )


def main():
    lines = read_data()
    color_checks()
    physical_checks()
    tables = prices(lines)
    diff = differences(tables)
    verify(tables, diff, lines)
    verify_errors(tables, diff, lines)
    adverse(tables, diff, lines)


if __name__ == "__main__":
    main()
