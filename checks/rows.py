"""Check row prices, free flags and the transposed column blocks."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, log2

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def prices():
    z = ((F(2, 3), F(12, 25), F(1, 3), F(1, 3)),
         (F(31, 45), F(11, 20), F(26, 69), F(1, 3)),
         (F(77, 100), F(2, 3), F(1, 2), F(1, 3)))
    worst = F(28, 5)**5
    balanced = F(16, 5)**5
    for a, b in product(range(1, 5), range(5)):
        d, e = 4-a, 4-b
        if not e:
            continue
        y = z[a-1][b] if d else F(1)
        if d:
            n = 4*(a-b)**2+9*a*b
            upper = F(isqrt(n*10**12-1)+1, 2*10**6)
            assert upper**2 >= F(n, 4)
            lam = a+b+upper
            la = 64*lam**2*d*d*e/(27*(1-y)**2*y)
            worst = max(worst, la)
            if a == b == 2:
                balanced = max(balanced, la)
        if e >= 2:
            lb = 4*a*e**4/y**4
            worst = max(worst, lb)
            if a == b == 2:
                balanced = max(balanced, lb)
    assert worst**200 < 2**2631
    assert balanced**1000 < 2**12633
    assert 2**(2795*9) < 3**16000
    print('upper bits', (12+log2(worst))/9, 'balanced', (12+log2(balanced))/9)


def flags():
    # Reduce eight-site labels only after checking both XOR values.
    triples = list(combinations(range(8), 3))
    keep = [s for s in triples if s[0] < 4 <= s[-1]]
    by_mask = Counter()
    for s, t in product(keep, repeat=2):
        q = s[1] // 4
        m = q ^ (t[1] // 4)
        for i, j in product(s, t):
            if (i // 4) ^ (j // 4) == m:
                loss = tuple(u for u in s if u != i)
                mixed = (loss[0] // 4 != loss[-1] // 4)
                assert mixed == (q == i // 4)
                by_mask[m, s, q, i, loss] += 1
    assert sum(by_mask.values()) == 2*1152*5
    for mask in range(1, 255):
        zero = {i for i in range(8) if mask >> i & 1}
        free, types = {}, defaultdict(Counter)
        for (m, s, q, i, loss), n in by_mask.items():
            c = len(zero.intersection(s))
            assert c == len(zero.intersection(loss)) + int(i in zero)
            if c not in (1, 2):
                continue
            u, = (x for x in s if (x in zero) == (c == 1))
            t = u // 4
            a = q == t
            tag = int((i in zero) != (c == 1))
            flag = (a, t if not a else None) if not tag else t
            original = free.setdefault((m, c, tag, loss), flag)
            assert original == flag
            assert n % 24 == 0  # column triples of the indicated majority
            types[m, s, a][tag, i // 4 == t] += n // 24
        for (_, _, a), hits in types.items():
            expected = {(0, True): 2, (1, True): 2, (1, False): 1} if a else {
                (0, True): 1, (1, False): 4}
            assert hits == expected
    print('254 nonconstant masks and both XORs checked')


def columns():
    def label(s, x, sign):
        return tuple(int(i in s)+sign*int(i == x) for i in range(8))

    letters = defaultdict(list)
    for s in combinations(range(8), 3):
        if s[0] >= 4 or s[-1] < 4:
            continue
        q = s[1] // 4
        for x in range(4*q, 4*q+4):
            letters[label(s, x, -1)].append((s, x, q))
    blocks = defaultdict(set)
    for e, support in letters.items():
        assert all((x in s) == (min(e) >= 0) for s, x, _ in support)
        for (s, x, q), (t, y, r) in product(support, repeat=2):
            root = label(s, y, 1)
            assert root == label(t, x, 1)
            blocks[q, r, root].add(((s, y), (t, x)))
    histogram = Counter()
    for (q, r, _), block in blocks.items():
        d = len({a for a, b in block})
        assert d == len({b for a, b in block})
        assert len(block) == d*d
        histogram[q, r, d] += 1
    for q in (0, 1):
        assert histogram[q, q, 1] == 48
        assert histogram[q, q, 3] == 16
        assert histogram[q, 1-q, 2] == 36
    assert len(histogram) == 6
    print('column block counts', dict(histogram))


if __name__ == '__main__':
    flags()
    columns()
    prices()
