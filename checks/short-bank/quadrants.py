"""Rational checks of the analytic regions and full physical histories."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import re
import sys

if not __debug__ or sys.argv[1:]:
    raise SystemExit("Run python3 -IBS checks/short-bank/quadrants.py")

SCALE = 10**30


def core(n, d):
    assert d <= n <= 2*d
    z = F(n-d, n+d)
    # Tail of twice the odd series from degree 65 onward.
    assert F(9, 4*65*3**65) < F(1, SCALE)
    return int(SCALE * sum(2*z**k/k for k in range(1, 65, 2)))


L2 = core(2, 1)


@lru_cache(None)
def logint(n):
    assert n > 0
    e = n.bit_length()-1
    low = e*L2 + core(n, 2**e)
    return low, low+2*(1+e)


def high(n):
    return F(logint(n)[1], SCALE)


def low(n):
    return F(logint(n)[0], SCALE)


def exponential_upper(x):
    assert abs(x) <= F(1, 4)
    term = total = 1
    for k in range(1, 13):
        term = term*x/k
        total += term
    # Term 13 and higher have consecutive ratios at most 1/56.
    return total + abs(term*x)*56/(13*55)


small = frozenset((0, 1))
classes = (small, small)
edges = list(combinations(range(5), 2))
words = list(product(edges, repeat=2))
cuts = [frozenset(c) for s in (1, 2) for c in combinations(range(5), s)]
replies = list(product(cuts, repeat=2))
neutral = (small, small)
other = (frozenset((2, 3)),)*2


def crossing(a, r):
    return all(len(set(i) & j) == 1 for i, j in zip(a, r))


legal = {a: [r for r in replies if crossing(a, r)] for a in words}
assert len(words) == 100 and len(replies) == 225
assert all(len(rows) == 64 for rows in legal.values())


def interaction(a, mode):
    j, k = (len(set(edge)-group) for edge, group in zip(a, classes))
    if mode == 0:
        return 0
    if len(classes[1]) == 1:
        return (((25, -22), (-22, 25)), ((34, -49), (-49, 21)))[mode-1][j-1][k-1]
    if len(classes[0]) == 1:
        return (((10, 0, -8), (-4, 0, 20)), ((0, 0, -48), (-8, 0, 20)))[mode-1][j-1][k]
    return 48*(1-j)*(1-k) - 18*(mode == 2 and j+k == 3)


def check_patches():
    # Analytic regions in the quadrant chapters, including the worst signed transfers.
    alpha = low(3)-high(2)
    upper = high(3)-low(2)
    beta = 3*low(2)-2*high(3)
    assert alpha > F(2, 5) and beta > -F(3, 25) and 2*beta+2*alpha > 0
    assert F(49, 1000)*4/23 < F(5, 8)*2/23
    source = Path(__file__).with_name("quadrants.cpp").read_text()
    if len(classes[0]) == 2:
        # Check the balanced formula against both tables of transfers.
        assert "t.h = !m ? 0 : 48*(1-f)*(1-g) - (m==2 && f+g==3 ? 18 : 0);" in source
        tables = (((48, 0, -48), (0, 0, 0), (-48, 0, 48)),
                  ((48, 0, -48), (0, 0, -18), (-48, -18, 48)))
        for a, mode in product(words, (1, 2)):
            f, g = (len(set(edge)-group) for edge, group in zip(a, classes))
            assert interaction(a, mode) == tables[mode-1][f][g]
    else:
        # Compare each singleton price on all original inputs, before
        # using these numbers in the analytic near-constant region.
        raw = source.split("constexpr int prices[2][2][6] = {")
        assert len(raw) == 2
        entries = list(map(int, re.findall(r"-?\d+", raw[1].split("};")[0])))
        assert len(entries) == 24
        for a, mode in product(words, (1, 2)):
            f, g = (len(set(edge)-group) for edge, group in zip(a, classes))
            ix = 12*(len(classes[1])-1) + 6*(mode-1) + 3*(f-1) + g
            assert entries[ix] == interaction(a, mode)
        if len(classes[1]) == 2:
            assert interaction(((2, 3), (0, 1)), 2) == -8
    cap = 49 if len(classes[1]) == 1 else 48
    assert max(abs(interaction(a, mode)) for a, mode in product(words, (1, 2))) == cap
    moments = []
    for r in replies:
        if any(len(side) != 2 or side == group for side, group in zip(r, classes)):
            continue
        for mode, sign in ((1, 1), (2, -1)):
            mean = sum(exponential_upper(F(-4*sign*interaction(a, mode), 1000))
                       for a in words if crossing(a, r))/36
            assert mean < F(9993, 10000)
            moments.append(mean)
    assert len(moments) == 2*(9 if len(classes[0]) == 2 else 10)*(9 if len(classes[1]) == 2 else 10)
    # Case 5, one large entry. At zero take limits.
    eps = F(1, 256)
    assert (1+3*eps)/(4-eps) < alpha
    assert eps*high(64*256) < F(48, 1000)*(1-2*eps)
    assert eps*high(64*256) + F(96, 1000) < alpha/2
    # Cases 4 and 6, one unsplit class.
    assert F(9, 8)**3*F(2, 3)**16 > F(1, 10)**3
    for den, mean in ((64, F(1, 2)), (32, F(3, 4))):
        eps = F(1, den)
        assert 1/(4-eps) < alpha
        assert eps/2*(high(80*den)+high(2)+4*upper) + F(96, 1000) < (
            2*beta*eps + alpha*mean)
    # Case 7, change of forecast on the unsplit singleton.
    eps = F(1, 32)
    err = F(3, 32)*F(49, 1000)
    assert alpha - 1/(4-eps) > F(14, 100)
    assert alpha*F(30, 16) > 4*err + eps*high(40*32)
    assert (alpha+beta)*F(15, 32) > err
    assert F(9, 8)*F(2, 3)**5*(1-F(11, 1000)) > F(1, 10)
    assert 2*err*16/15 < F(11, 1000)
    assert 1-alpha*F(30, 16) < F(31, 100)
    assert upper*F(48, 15)-1 < F(31, 100)
    assert exponential_upper(F(31, 1500)+F(22, 1000)) < F(21, 20)
    assert F(21, 20) < min(F(25, 22), F(49, 42))
    # Case 8, one large entry with an unused singleton.
    eps = F(1, 64)
    assert (2+2*eps)/(8-eps) < alpha
    assert eps*high(128*64) + F(48, 1000)*eps < alpha/2
    assert eps/(8-eps) + 3*eps*high(128*64) < 2*alpha
    # Roundoff in the C++ odd series and positive chord charge.
    assert 2*18*6 < 256-1
    assert F(9*2**56, 4*37*3**37) < 1
    assert sum(F(1, n) for n in (1, 1, 2, 6, 24)) > F(8, 3)
    print("analytic regions", len(moments), "moments below .9993")


def index(x):
    return 2*(x[0] not in classes[0]) + (x[1] not in classes[1])


def orientation(a):
    for i, j in product(range(2), repeat=2):
        yield (a[0][i], a[1][j]), (a[0][1-i], a[1][1-j])


def line(a, b):
    corners = sum(b[index(x)] for x, _ in orientation(a))
    lines = sum(b[index((i, j))] for i in a[0] for j in range(5))
    lines += sum(b[index((i, j))] for j in a[1] for i in range(5))
    # 4 L(a,b) as integer coefficients of ln 2 and ln 3.
    return 6*corners-lines, lines-4*corners


def compression():
    # Rebuild every loss row in original names. The compressed indices
    # include the side containing the survivor and the class of the loss.
    shapes = ((0, 1), (0, 2), (1, 0), (1, 1), (2, 0))
    d, f = map(len, classes)
    seen = set()
    count = 0
    for r in replies:
        m = [[(len(side & group), len(side-group)),
              (len(group-side), 5-len(group|side))] for side, group in zip(r, classes)]
        seen.add(tuple(shapes.index(t[0]) for t in m))
        rows = Counter()
        for a in words:
            if not crossing(a, r):
                continue
            terms = [[int(next(i for i in edge if (i in cut) == side) not in group)
                      for side in (True, False)] for edge, cut, group in zip(a, r, classes)]
            aa, bb = terms
            for j in range(4):
                i, k = divmod(j, 2)
                t = sum(2*int(2*x+y == j) for x, y in product(aa, bb))
                u = aa.count(i)*(5-f if k else f) + bb.count(k)*(5-d if i else d)
                assert (3*t-u, u-2*t) == line(a, [int(cell == j) for cell in range(4)])
            for x, e in orientation(a):
                i, k = map(int, (x[0] not in r[0], x[1] not in r[1]))
                assert index(x) == 2*aa[i]+bb[k]
                assert index(e) == 2*aa[1-i]+bb[1-k]
                rows[e, index(x)] += 1
                count += 1
        for (e, cell), n in rows.items():
            i, k = divmod(cell, 2)
            assert n == m[0][int(e[0] in r[0])][i]*m[1][int(e[1] in r[1])][k]
    assert count == 25600 and len(seen) == (3+d)*(3+f)
    print("physical row and line checks", count)


def add_term(interval, coeff, n):
    lo, hi = logint(n)
    interval[0] += coeff*(lo if coeff > 0 else hi)
    interval[1] += coeff*(hi if coeff > 0 else lo)


def physical(name, columns, prior, kind):
    total = [sum(b[index(x)] for b in columns) for x in product(range(5), repeat=2)]
    assert len(set(total)) == 1 and total[0] > 0
    assert all(min(b) >= 0 for b in columns)
    assert len(prior) == len(words) and min(prior.values()) >= 0
    # Prior, first kernel and reply are integer masses with denominators
    # sum(prior), total[0], 128. Histories are squares of the actual roots.
    den = sum(prior.values())*4*total[0]*128
    hist = Counter()
    for i, a in enumerate(words):
        choices = legal[a]
        for s, b in enumerate(columns):
            fav = neutral if kind == "anchor" else other if kind == "obstacle" else None
            if fav not in choices:
                fav = choices[(17*i+11*s+2) % 64]
            q = [int(r == fav)*128 if kind != "free" else 1+64*(r == fav)
                 for r in choices]
            assert sum(q) == 128 and min(q) >= 0
            for x, e in orientation(a):
                for r, h in zip(choices, q):
                    mass = prior[a] * b[index(x)] * h
                    if mass:
                        hist[s, e, r, x] += mass
    assert sum(hist.values()) == den
    rows = Counter()
    for (s, e, r, x), mass in hist.items():
        rows[s, e, r] += mass
    y = [[0, 0] for _ in columns]
    for (s, e, r, x), mass in hist.items():
        add_term(y[s], mass, rows[s, e, r])
        add_term(y[s], -mass, mass)
        if kind == "anchor":
            assert rows[s, e, r] == mass*(2+(x[0] not in small))*(2+(x[1] not in small))
    excess = []
    for s, b in enumerate(columns):
        entry = y[s].copy()
        for a in words:
            for base, j in zip((2, 3), line(a, b)):
                add_term(entry, -prior[a]*128*j, base)
        excess.append(entry)
        lam = b[0]-b[1] if classes[0] != classes[1] else b[0]-b[1]-b[2]+b[3]
        threshold = F(13, 16) if len(classes[1]) == 1 else F(1, 2)
        for mode, applies in enumerate((abs(lam)<=threshold*max(b), lam>=0 or -lam>=threshold*max(b),
                                       lam<=0 or lam>=threshold*max(b))):
            if not applies:
                continue
            shift = sum(prior[a]*interaction(a, mode) for a in words) * (4*128*lam)
            if kind != "anchor":
                assert entry[1]*1000 <= shift*SCALE
            else:
                assert shift == 0 and entry[0] <= 0 <= entry[1]
    if kind != "anchor":
        assert sum(t[1] for t in y) < den*logint(6)[0]
    else:
        assert sum(t[0] for t in y) <= den*logint(6)[1]
        assert sum(t[1] for t in y) >= den*logint(6)[0]
    if kind == "free":
        assert len(set(r for _, _, r, _ in hist)) == 225
    if kind == "obstacle":
        assert F(20, 1000) < F(excess[0][0], SCALE*den)
        assert F(excess[0][1], SCALE*den) < F(21, 1000)
    print(name, len(hist), len(rows), "Y", round(sum(t[0] for t in y)/(SCALE*den), 12),
          "first excess", round(excess[0][0]/(SCALE*den), 12))


def histories():
    channel = [(12, 0, 0, 2), (1, 8, 9, 1), (6, 4, 4, 3), (4, 5, 5, 4), (5, 11, 10, 18)]
    assert len(set(zip(*channel))) == 4
    assert [sum(b[j] for b in channel) for j in range(4)] == [28]*4
    assert [b[0]-b[1]-b[2]+b[3] for b in channel] == [14, -15, 1, -2, 2]
    prior = {a: 1+i%7 for i, a in enumerate(words)}
    physical("all cuts", channel, prior, "free")
    if classes != neutral:
        return
    physical("neutral", channel, {a: int(crossing(a, neutral)) for a in words}, "anchor")
    swap = [(u, w, v, x) for u, v, w, x in channel]
    assert channel[1][index((0, 2))] == swap[1][index((2, 0))] == 8
    assert channel[1][index((2, 0))] == swap[1][index((0, 2))] == 9
    physical("axis swap", swap, prior, "free")
    # A 3/8 vs 5/8 mixture on 16 vs 4 equally weighted crossing words.
    def mix(a):
        if not crossing(a, other):
            return 0
        t = tuple(len(set(i) & small) for i in a)
        return {(1, 1): 3, (0, 0): 20}.get(t, 0)
    witness = {a: mix(a) for a in words}
    assert Counter(witness.values()) == {3: 16, 20: 4, 0: 80}
    physical("one price fails", [(6, 0, 0, 1), (0, 6, 6, 5)], witness, "obstacle")


if __name__ == "__main__":
    single = frozenset((0,))
    for classes in (neutral, (single, single), (single, small)):
        print("class sizes", *map(len, classes))
        check_patches()
        compression()
        histories()
