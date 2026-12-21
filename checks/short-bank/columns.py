"""Check paired prices and a three-direction column exchange in site coordinates."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Enable assertions and omit arguments")

N = range(5)
X = tuple(product(N, repeat=2))
E = tuple(combinations(N, 2))
A = tuple(product(E, repeat=2))
R = tuple(product(tuple(combinations(N, 1)) + E, repeat=2))
legal = {
    a: tuple(r for r in R if all(len(set(e) & set(c)) == 1 for e, c in zip(a, r)))
    for a in A
}
assert len(A) == 100 and len(R) == 225 and all(len(v) == 64 for v in legal.values())
Q = 10**42


@cache
def series(n, d):
    assert d <= n <= 2 * d
    # Twice the odd series with 48 floors. Tail below one scaled unit.
    assert 2 * Q * 9 < 8 * 97 * 3**97
    z = F(n - d, n + d)
    return sum((2 * Q * z**j) // j for j in range(1, 97, 2))


@cache
def log(p):
    # Exact rational within (50*(1+abs(k)))/Q of the natural log.
    assert p > 0
    n, d = p.numerator, p.denominator
    k = n.bit_length() - d.bit_length()
    if n << max(-k, 0) < d << max(k, 0):
        k -= 1
    assert abs(k) < 128
    return F(series(n << max(-k, 0), d << max(k, 0)) + k * series(2, 1), Q)


def verify(pi, cols, replies):
    assert len(cols) == len(replies) and all(b.keys() == set(X) for b in cols)
    assert all(sum(b[x] for b in cols) == 1 for x in X)
    assert min(b[x] for b in cols for x in X) >= 0
    assert pi.keys() == set(A) and sum(pi.values()) == 1 and min(pi.values()) >= 0
    return [column(pi, b, q) for b, q in zip(cols, replies)]


def column(pi, b, q):
    rows = defaultdict(F)
    labels = defaultdict(F)
    price = cell = F()
    assert q.keys() == set(A) and max(b.values()) <= 2
    for a in A:
        assert set(q[a]) <= set(legal[a]) and sum(q[a].values()) == 1
        assert min(q[a].values()) >= 0
        k = sum(b[x] for x in product(*a))
        m = sum(b[i, j] for i in a[0] for j in N) + sum(
            b[i, j] for j in a[1] for i in N
        )
        price += pi[a] * (2 * log(F(8, 9)) * k + log(F(3, 2)) * m) / 4
        for x in product(*a):
            e = tuple(sum(edge) - i for edge, i in zip(a, x))
            if not pi[a] * b[x]:
                continue
            for r, pr in q[a].items():
                v = pi[a] * pr * b[x] / 4
                if v:
                    cell += v * log(v)
                    rows[e, r] += v
                    labels[x] += v
    y = sum(v * log(v) for v in rows.values()) - cell
    assert sum(rows.values()) == sum(labels.values())
    return y, price, labels


def check_total(vals):
    y = sum(a for a, _, _ in vals)
    assert sum(sum(labels.values()) for _, _, labels in vals) == 1
    assert abs(sum(b for _, b, _ in vals) - log(6)) < F(1, 10**32)
    assert 0 < y < log(6) - F(1, 100)
    return y


def number(x):
    # Diagnostic only. All assertions above and below use rationals.
    return float(x)


C = {(i, j) for i, j in X if i < 3 and j < 3 and i != j}
cut = ((3, 4), (3, 4))
pi = {a: F(int(cut in legal[a] and (a[0][0], a[1][0]) in C), 24) for a in A}
fixed = {a: {cut if cut in legal[a] else legal[a][0]: F(1)} for a in A}
assert sum(bool(p) for p in pi.values()) == 24
original = [(0, F(1, 2), F(1, 2)), (F(33, 128), F(63, 128), F(1, 4))]
control = [{x: original[x in C][s] for x in X} for s in range(3)]
old = verify(pi, control, [fixed] * 3)
assert old[0][0] - old[0][1] > F(1, 40)
assert abs(4 * check_total(old) - log(6) - 3 * log(4)) < F(1, 10**32)
print(
    "three-answer control",
    number(check_total(old)),
    "first excess",
    number(old[0][0] - old[0][1]),
)


def paired(z, t, u, reverse=False):
    f = {
        x: 2 * z - 1 if x == ((1, 0) if reverse else (0, 1)) else F(1 if x in C else -1)
        for x in X
    }
    d, m = t * u / (t + u), u / (t + u)
    scaled = [{x: 1 + t * f[x] for x in X}, {x: 1 - u * f[x] for x in X}]
    p = {x: m + d * f[x] for x in X}
    assert min(p.values()) == m - d and max(p.values()) == m + d
    assert d / m == t and d / (1 - m) == u and len(set(p.values())) == 3
    b = [p, {x: 1 - p[x] for x in X}]
    vals = verify(pi, b, [fixed] * 2)
    y = check_total(vals)
    comp = F()
    for j, scale in enumerate([t, u]):
        v, price, stats = column(pi, scaled[j], fixed)
        comp += (v - price) / scale
        a, h, actual = vals[j]
        assert max(abs(d * v / scale - a), abs(d * price / scale - h)) < F(1, 10**32)
        assert {x: r * d / scale for x, r in stats.items()} == actual
    assert abs(d * comp - y + log(6)) < F(1, 10**32)
    stats = vals[0][2]
    print(
        "reverse",
        int(reverse),
        "middle",
        z,
        "strengths",
        t,
        u,
        "01 and 10",
        stats[0, 1],
        stats[1, 0],
        "mass",
        sum(stats.values()),
        "Y",
        number(y),
        "excesses",
        *[number(v - w) for v, w, _ in vals],
    )
    return y, stats, vals[0][0] - vals[0][1]


v1, s1, _ = paired(F(1, 2), F(1), F(1))
v2, s2, _ = paired(F(1, 2), F(1), F(1), True)
assert v1 == v2 and (s1[0, 1], s1[1, 0]) == (F(1, 48), F(1, 24))
assert s1 == {(j, i): p for (i, j), p in s2.items()} and s1 != s2
tiny = F(1, 10**12)
for z, t, u in [
    (tiny, F(1), F(1)),
    (1 - tiny, F(1), F(1)),
    (F(3, 5), F(9, 10), F(2, 9)),
    (F(3, 8), tiny, 2 * tiny),
    (F(1, 2), F(1), tiny / (2 - tiny)),
]:
    _, stats, first = paired(z, t, u)
    if u == tiny / (2 - tiny):
        assert sum(stats.values()) == tiny * F(11, 48) and first > tiny / 20


def colors(a):
    return tuple(tuple(i // 2 for i in edge) for edge in a)


def missing(a):
    if any(i == j for i, j in colors(a)):
        return None
    return tuple(3 - i - j for i, j in colors(a))


cycle = ((0, 1), (1, 2), (2, 0))
cyc, qs = {}, [{}, {}, {}]
for a in A:
    word = missing(a)
    cyc[a] = F()
    if word and word[0] != word[1]:
        direct = word in cycle
        size = (2, 2, 1)
        cyc[a] = F(
            2 if direct else 1,
            9
            * size[colors(a)[0][0]]
            * size[colors(a)[0][1]]
            * size[colors(a)[1][0]]
            * size[colors(a)[1][1]],
        )
        i = 3 - sum(word)
        for s, q in enumerate(qs):
            r = next(v for v in cycle if s not in v)
            if direct == (s == i):
                r = r[::-1]
            q[a] = {tuple(tuple(j for j in N if j // 2 == c) for c in r): F(1)}
    else:
        for q in qs:
            q[a] = {legal[a][0]: F(1)}


def likelihood(x, s):
    i, j = (y // 2 for y in x)
    return F(1, 2) if s in (i, j) else F(int(i == j), 4)


dists = [{x: likelihood(x, s) for x in X} for s in range(3)]
cy = check_total(verify(cyc, dists, qs))
assert F(221746, 100000) * log(2) < cy < F(221748, 100000) * log(2)
print("biased cycle, bits", number(cy / log(2)))

# Price any silent choice at the class level. Forecast from weights on
# compatible omissions conditional on every actual loss and reply.
names = range(3)
oc = tuple((i, j) for i, j in product(names, repeat=2) if i != j)
scores = {}
for r in product(names, repeat=2):
    options = {w for w in oc if all(i != j for i, j in zip(r, w))}
    assert len(options) == (2 if r[0] == r[1] else 3)
    weights = {
        w: 2 if r in oc and r not in cycle and w == r[::-1] else 1 for w in options
    }
    for w in options:
        factors = []
        for e in product(names, repeat=2):
            if all(i != j for i, j in zip(w, e)):
                factors.append(
                    F(
                        sum(
                            weights[u]
                            for u in options
                            if all(i != j for i, j in zip(u, e))
                        ),
                        weights[w],
                    )
                )
        assert len(factors) == 4
        val = factors[0] * factors[1] * factors[2] * factors[3]
        assert val <= (6 if w in cycle else 12)
        scores[r, w] = val
assert len(scores) == 24
omit = {}
for a in A:
    if not cyc[a]:
        omit[a] = {legal[a][0]: F(1)}
        continue
    w = missing(a)
    opts = [r for r in cycle if (r, w) in scores]
    assert len(opts) == (2 if w in cycle else 1)
    assert all(scores[r, w] == (6 if w in cycle else 12) for r in opts)
    omit[a] = {
        tuple(tuple(j for j in N if j // 2 == c) for c in r): F(1, len(opts))
        for r in opts
    }

silent = check_total(verify(cyc, [dict.fromkeys(X, F(1))], [omit]))
assert abs(12 * silent - 16 * log(2) - 2 * log(6) - log(12)) < F(1, 10**32)
g = cy - silent
K = sum(max(b.values()) for b in dists)
assert K == F(3, 2)


def rho(t):
    return t + (1 - t) * log(1 - t)


for t in (F(1, 4), F(1, 10**12), F(1, 2), F(3, 4)):
    scores = []
    for b, q in zip(dists, qs):
        plus = {x: 2 * t * v for x, v in b.items()}
        minus = {x: 1 - plus[x] for x in X}
        scores.append(check_total(verify(cyc, [plus, minus], [q, omit])))
    bound = (t * g - rho(t) + K * rho(t / K)) / K
    assert min(scores) - silent > bound + F(1, 10**34)
    print(
        "cycle scale",
        t,
        "bits",
        number(min(scores) / log(2)),
        "gain nats",
        number(min(scores) - silent),
        "bound",
        number(bound),
    )
    if t == F(1, 4):
        assert bound > F(976, 100000) and min(scores) - silent > F(1636, 100000)
        assert min(scores) > F(208651, 100000) * log(2)
    if t == F(1, 10**12):
        assert bound > F(714, 10**16)
print("cycle silent bits", number(silent / log(2)))


# Three independent directions, followed by a fourth dependent column.
p = {a: F(1, 100) for a in A}
b0 = {x: F(x[0] + 1, 12) for x in X}
b1 = {x: F(x[1] + 1, 12) for x in X}
b2 = {x: 1 - b0[x] - b1[x] for x in X}
b3 = {x: b0[x] + b1[x] for x in X}
assert len(set(zip(b0.values(), b1.values(), b2.values()))) == 25
assert b0[4, 0] - b0[0, 0] == b1[0, 4] - b1[0, 0] == F(1, 3)
q = [
    {a: {legal[a][(13 * k + 7 * s) % 64]: F(1)} for k, a in enumerate(A)}
    for s in range(4)
]
q[3] = {a: {r: F(1, 64) for r in legal[a]} for a in A}


def test(t):
    cols = [
        {x: z * b[x] for x in X}
        for z, b in zip([1 - t, 1 - t, F(1), t], [b0, b1, b2, b3])
    ]
    vals = verify(p, cols, q)
    for col, (_, _, stats) in zip(cols, vals):
        assert sum(col.values()) == 25 * sum(stats.values())
    return check_total(vals)


left, mid, right = (test(t) for t in (F(), F(2, 5), F(1)))
assert abs(5 * mid - 3 * left - 2 * right) < F(1, 10**32) and right > left + F(1, 10)
assert len(set(b3.values())) == 9
print("scale endpoints and 2/5 point, nats", number(left), number(right), number(mid))
