"""Physical Latin-square sign. Integer columns and directed entropy on all rows."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions required")
from marked_gain import LN2, log_int

NAMES = range(5)
PAIRS = list(combinations(NAMES, 2))
MAIN = ((3, 4),) * 3
KS, KD = 378455, 10**6


def mode(x):
    return 2 - 6 * (sum(x) % 3 == 0)


def first(x):
    if max(x) < 3:
        return 1 - 2 * (sum(x) % 3 == 0), 0
    return 0, int(x == (3, 3, 3)) - int(x == (4, 4, 4))


def inverse_weight(c):
    j, v = [], 1
    for u, w in c:
        if u >= 3:
            return 0
        if w >= 3:
            j.append(u)
        else:
            j.append(3 - u - w)
            v *= -2
    return v * mode(j)


@cache
def crossing(c):
    return tuple((i, j) for i in c for j in NAMES if j not in c)


def tables():
    weights = {c: inverse_weight(c) for c in product(PAIRS, repeat=3)}
    assert weights[MAIN] == sum(weights.values()) == 0
    assert sum(map(abs, weights.values())) == 4608
    assert sum(v != 0 for v in weights.values()) == 729
    answer = Counter()
    priors = []
    for s in (-1, 1):
        law = defaultdict(lambda: [0, 0])
        cuts = rows = branches = 0
        for c, j in weights.items():
            w = KS * (abs(j) - s * j)
            if not w and c != MAIN:
                continue
            cuts += 1
            by_e = defaultdict(Counter)
            for a in product(*(crossing(t) for t in c)):
                if c == MAIN:
                    b, k = 24 * KD, 8 * s * KS * mode(tuple(y for _, y in a))
                else:
                    b, k = 0, w
                code = tuple(tuple(sorted(p)) for p in a)
                law[code][0] += b
                law[code][1] += k
                for x in product(*a):
                    y = tuple(u + v - z for (u, v), z in zip(a, x))
                    main, h = first(x)
                    by_e[y][b, k, s * main, s * h] += 1
                    branches += 1
            assert len(by_e) == 125
            for row in by_e.values():
                assert sum(row.values()) in (8, 12, 18, 27)
                answer[tuple(sorted(row.items()))] += 1
                rows += 1
        assert rows == cuts * 125 and branches == cuts * 216 * 8
        print("sign", s, "cuts", cuts, "labels", rows, "histories", branches)
        priors.append(law)
    assert priors[0] == priors[1] and len(priors[0]) == 1000
    assert all(k > 0 for _, k in priors[0].values())
    for i, t in enumerate((24 * KD, 4608 * KS)):
        assert sum(v[i] for v in priors[0].values()) == t * 216
    assert sum(answer.values()) == 731 * 125
    print("prior words", len(priors[0]), "distinct patterns", len(answer))
    return answer


def gain(rows, den, split=True, reverse=False):
    assert den >= 1000
    mult = -1 if reverse else 1
    total = (24 * KD * den + 4608 * KS) * 216 * 16 * den**2
    seen = y = 0
    for row, r in rows.items():
        cells = []
        for (b, k, u, v), n in row:
            t = (b * den + k) * (den**2 + mult * (den * u + split * v))
            assert t > 0
            cells.append((t, n))
        z = sum(t * n for t, n in cells)
        for t, n in cells:
            assert 32 * t > z
            y += t * n * r * (log_int(z) - log_int(t))
        seen += z * r
    assert seen == total
    delta = 2 * y - 3 * total * log_int(6)
    exact = [
        F(delta + i * total * 10**6, 2 * total * d)
        for i in (-5, 5)
        for d in (LN2, LN2 + 400)
    ]
    assert max(exact) - min(exact) < F(1, 10**53)
    return min(exact), max(exact)


def report(rows, den):
    words = list(product(NAMES, repeat=3))
    mark = {x: den * first(x)[0] + first(x)[1] for x in words}
    assert max(map(abs, mark.values())) == den
    assert (
        len({tuple(mark[i, j, k] for j, k in product(NAMES, repeat=2)) for i in NAMES})
        == 5
    )
    a, b = gain(rows, den)
    print(
        "inverse strength", den, "gain times 1e35", a * 10**35 // 1, -(-b * 10**35 // 1)
    )
    return a, b


if __name__ == "__main__":
    data = tables()
    low, high = report(data, 80000)
    no_tie = gain(data, 80000, False)
    assert F("9.2667073214e-15") < low <= high < F("9.2667073215e-15")
    assert F("5.5004404915e-22") < no_tie[0] - high
    assert no_tie[1] - low < F("5.5004404916e-22")
    assert gain(data, 80000, True, True)[1] < -F("5e-11")
    assert report(data, 40000)[1] < 0
    assert report(data, 86000)[0] > F("9.42e-15")
    print(
        "distinct names, tie cost, reversed replies, larger and smaller strengths passed"
    )
