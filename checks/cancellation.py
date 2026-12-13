"""Exact rational checks. Run with python3 -BS checks/cancellation.py, without -O."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
K0, K1 = F(34, 5), F(29, 5)
rails = range(8)
outside = range(6)
loss = frozenset([6, 7])
triples = list(map(frozenset, combinations(rails, 3)))
labels = {x: loss | {x} for x in outside}
incidence = Counter(x in T for x in rails for T in triples)
assert incidence == {True: 168, False: 280}
assert all(sum(x in T for T in triples) == 21 for x in rails)
assert {(x, y, labels[x] - {y}) for x in outside for y in outside
        if y in labels[x]} == {(x, x, loss) for x in outside}
D = 168**2
caps = (F(1), F(10, 3), F(25, 9))
assert tuple(p / F(D) for p in (168**2, 2 * 168 * 280, 280**2)) == caps
assert D == comb(8, 2)**2 * 36

# Each column is given by its squared norm on either side, output label
# (equal on both sides), and sign on Alice. Bob has positive sign.
def match(cells):
    return {x: (F(1), x, 1) for x in cells}


A = match(list(product(range(4), range(2)))[:-1])
B = match([(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0), (2, 1)])
C = match(product(range(4), range(2)))
low = list(product(range(2), range(3, 6)))


def merged(t):
    h = match(product(range(2), range(3)))
    h.update({x: (t / 6, 'low', 1) for x in low})
    return [h] + [{x: (t / 6, 'low', 1), y: (t / 6, 'low', -1)}
                  for x, y in combinations(low, 2)]


def transpose(branch):
    return {x[::-1]: data for x, data in branch.items()}


def positive(x):
    return max(x, 0)


def g(branch, k):
    alpha = {(labels[i], labels[j]): norm
             for (i, j), (norm, _, _) in branch.items()}
    beta = {x: data[0] for x, data in branch.items()}
    total = F(0)
    for T in triples:
        u = sum(a for (t, _), a in alpha.items() if t == T)
        for j in rails:
            q = sum(a for (t, s), a in alpha.items() if t == T and j in s)
            c = sum(b for (_, y), b in beta.items() if y == j)
            v = sum(b for (x, y), b in beta.items() if x in T and y == j)
            a, b = u - k*q, c - k*v
            total += a*b - positive(-a)*positive(-b)
    return total


def pure_output(branch):
    # Only a matching input at the specified losses can survive.
    amplitude = Counter()
    for norm, out, sign in branch.values():
        amplitude[out] += norm * sign
    return sorted(x*x for x in amplitude.values() if x)


def effect_after_twirl(branches):
    diagonal, off = Counter(), Counter()
    for branch in branches:
        # Enumerate all potentially nonzero entries of the two local Grams.
        pairs = [(x, u) for x in branch for u in branch
                 if branch[x][1] == branch[u][1]]
        for (x, u), (y, v) in product(pairs, repeat=2):
            # Entry <x,y|M|u,v> has character -x+u+y-v on the low cells.
            powers = Counter()
            for z, sign in [(x, -1), (u, 1), (y, 1), (v, -1)]:
                if branch[z][1] == 'low':
                    powers[z] += sign
            if any(k % 3 for k in powers.values()):
                continue
            if x == u and y == v:
                diagonal[x, y] += branch[x][0] * branch[y][0]
            else:
                assert x == y and u == v and x != u
                off[x, u] += (branch[x][0] * branch[u][0]
                              * branch[x][2] * branch[u][2])
    assert all(value == 0 for value in off.values())
    assert len(off) == (30 if len(branches) > 1 else 0)
    return diagonal


def summary(branches):
    mass = [F(0)] * 3
    for (x, y), value in effect_after_twirl(branches).items():
        both = [y[i] in labels[x[i]] for i in range(2)]
        mass[2-sum(both)] += value
    assert mass[0] == sum(sum(pure_output(b)) for b in branches)
    return tuple(mass + [sum(g(b, k) for b in branches) for k in (K0, K1)])


H = merged(F(4, 5))
assert [pure_output(b) for b in [A, B, C]] == [[1]*7, [1]*7, [1]*8]
assert pure_output(H[0]) == [F(16, 25)] + [1]*6
assert len(H) == 16 and all(not pure_output(b) for b in H[1:])
assert [g(b, K0) for b in H[1:]].count(F(8, 225)) == 6
groups = [[A], [B], [C], H]
rows = [summary(group) for group in groups]
assert rows == [(7, 24, 18, 3, 3), (7, 22, 20, 4, 4), (8, 32, 24, 0, 0),
                (F(166, 25), F(586, 25), F(1292, 75),
                 -F(17552, 1875), -F(14572, 1875))]
for name, group, row in zip('ABCH', groups, rows):
    assert summary([transpose(b) for b in group]) == row
    print(name, *row)
weights = [F(n, 11105208) for n in (123648, 925280, 109289, 435000)]
totals = tuple(sum(w*y for w, y in zip(weights, col)) for col in zip(*rows))
assert totals == caps + (0, F(86420, 1388151))
print('normalized totals', *totals)

# Natural logs via atanh on [1,2] with geometric bound on the positive tail.
def ln12(x):
    assert 1 <= x <= 2
    z = (x - 1) / F(x + 1)
    n = 24
    value = sum(2*z**(2*i+1) / (2*i+1) for i in range(n))
    return value, value + 2*z**(2*n+1) / ((2*n+1)*(1-z*z))


ln2lo, ln2hi = ln12(F(2))
assert F(69, 100) < ln2lo <= ln2hi < F(70, 100)


def log2bounds(x):
    exponent = 0
    x = F(x)
    assert x > 0
    while x < 1:
        exponent -= 1
        x *= 2
    while x > 2:
        exponent += 1
        x /= 2
    lo, hi = ln12(x)
    return exponent + lo / ln2hi, exponent + hi / ln2lo


def reward(t):
    n = 6 + t*t
    lo, hi = log2bounds(n)
    if not t:
        return n*lo, n*hi
    left_log, h = log2bounds(t*t)
    return n*lo - t*t*h, n*hi - t*t*left_log


def fixed_interval(lo, hi, digits=13):
    scale = 10**digits
    def show(n):
        return f'{n // scale}.{n % scale:0{digits}d}'
    assert 0 <= lo <= hi
    return '[' + show(lo*scale//1) + ', ' + show(-(-hi*scale//1)) + ']'


L = [7*(weights[0]+weights[1])*left_log + 24*weights[2] + weights[3]*r
     for left_log, r in zip(log2bounds(7), reward(F(4, 5)))]
target = [F(16, 9)*left_log for left_log in log2bounds(3)]
assert (1-F(1, 5000))**2 * L[0] > target[1]
print('bits per pair', fixed_interval(*L))
print('benchmark per pair', fixed_interval(*target))
print('gain in leading coefficient',
      fixed_interval(F(3, 16)*(L[0]-target[1]), F(3, 16)*(L[1]-target[0])))

# The independent obstruction at k=29/5. All price constants are rational.
a, b, c = F(157919, 100000), F(19609, 100000), F(1205, 100000)
k = K1
bound = a + F(55, 9)*b + F(10, 3)*c
assert bound == F(633979, 225000) and bound < target[0]
assert min(a, b-(2*k-3)*c, b+2*c) > 0


def partitions(m, limit=6, slots=6):
    if m == 0:
        yield ()
    elif slots:
        for size in range(1, min(limit, m)+1):
            for tail in partitions(m-size, size, slots-1):
                yield (size,)+tail


assert 5 > 2*(6-k)*(k-1)
for m in range(1, 37):
    floor = 0
    if 6 <= m <= 9:
        rect = max(sum(i*comb(r, 2) for i, r in enumerate(degrees))
                   for degrees in partitions(m))
        assert rect == [3, 3, 6, 9][m-6]
        floor = m*(m-1) - 4*rect
        star = m*(m-1) - 4*comb(m-6, 2) - 2*(6-k)*(6*k-m)
        assert star > floor
    assert a*m + b*m*(m-1) + c*floor >= m*log2bounds(m)[1]
print('all matching projectors, sizes 1 through 36, pass the upper bound')


def cost(t):
    G = (-6*(k-2)*positive(3+t/2-k)
         - (k-2)*t*positive(3-(k-3)*t/6) + t*t/3)
    return a*(6+t*t) + b*(30+12*t+2*F(t*t)*(1-F(1, 6))) + c*(18+6*t+t*t+2*G)


for t in map(F, [0, '0.8', '1.3', 6, 7]):
    group = merged(t)
    n, bound1, bound2, _, G = summary(group)
    assert n == 6+t*t and bound1 == 18+6*t+t*t
    assert bound2 == 12+6*t+F(2, 3)*t*t
    assert a*n + b*(bound1+bound2) + c*(bound1+2*G) == cost(t)
A0 = 6*a + 30*b + 18*c
B0 = 12*b + c*(6 - 6*(k-2))
C0 = a + F(5, 3)*b + c*(F(5, 3) + (k-3)*(k-2)/3)
cut = 2*(k-3)
assert cut == F(28, 5) < 18/(k-3)
assert A0 > reward(F(0))[1] and B0 > 0 and C0 > 0
p, q = F(83, 100), F(85, 100)
for w in (p, q, cut):
    assert cost(w) == A0 + B0*w + C0*w*w
assert cost(p) - reward(p)[1] > F(6, 1000)
left_log, h = log2bounds(1+6/(p*p))
assert -F(1, 40) < B0 + 2*C0*p - 2*p*h <= B0 + 2*C0*p - 2*p*left_log < 0
assert 2*C0 - 2*h + 24/((6+p*p)*ln2hi) > 2
assert B0 + 2*C0*q - 2*q*log2bounds(1+6/(q*q))[1] > 0
assert F(6, 1000) - (q-p)*F(1, 40) > 0
assert 2*a*cut - 12*c*(k-2) > 17 > 4 > 12/(cut*ln2lo)
print('variable-weight derivative and value bounds verified')
print('restricted LOCC upper bound', bound, fixed_interval(bound, bound))
print('PASS')
