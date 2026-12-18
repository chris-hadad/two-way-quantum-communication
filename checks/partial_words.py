"""Check cylinder prices and the perforated four-answer example. No input files."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import isqrt, prod


if not __debug__:
    raise SystemExit("Enable assertions.")

H = Q(7, 5)
SCALE = 10**15


@cache
def radical(num, den):
    a = isqrt(num * SCALE**2 // den)
    assert a*a*den <= num*SCALE**2 < (a+1)**2*den
    return Q(a, SCALE), Q(a+1, SCALE)


def log_loss(z):
    """Enclose -ln(z) using the positive series in 1-z."""
    x = 1-z
    assert 0 <= x <= Q(1, 4)
    value = sum(x**i / i for i in range(1, 18))
    return value, value + x**18 / (18*z)


def balanced_and_mixed(k, a):
    """Uniform average of exp(g) for a singleton cuts on k free axes."""
    axes = [(1, 4)]*a + [(2, 3)]*(k-a)
    counts = Counter(prod(sides) for sides in product(*axes))
    assert sum(w*b for b, w in counts.items()) == 5**k
    total = [Q(0), Q(0)]
    for b, w in counts.items():
        other, rem = divmod(4**a * 6**(k-a), b)
        assert rem == 0 and counts[other] == w
        for i, t in enumerate(radical(other, b)):
            total[i] += w*b * min(H, max(1/H, t))
    return tuple(z / 5**k for z in total)


def check_table():
    # 6 times the threshold per flag is ln(15625/15552).
    threshold = log_loss(Q(15552, 15625))
    assert Q(780, 10**6) < threshold[0]/6 < threshold[1]/6 < Q(781, 10**6)
    robust = [5566, 7296, 8491, 9948, 10970, 12233]
    exact = [15644, 18614, 21532, 24399, 27217, 29985]
    for n in range(7, 13):
        k = n-2
        g = balanced_and_mixed(k, 0)
        for a in range(1, k+1):
            assert balanced_and_mixed(k, a)[1] < g[0]
        prices = []
        for pair, floor in [(radical(24**k, 25**k), exact[n-7]),
                            ([v+(H-1/H)*Q(56, 1000) for v in g], robust[n-7])]:
            lower = log_loss((21+4*pair[1])/25)[0]
            upper = log_loss((21+4*pair[0])/25)[1]
            assert floor < lower*10**6 <= upper*10**6 < floor+1
            assert floor > 781*n
            prices.append(floor)
        print("Length and two floors in millionths", n, *prices)


def answer(x):
    if x[0] < 2 and x[1] < 2:
        y = x[2:]
        hole = (sum(y) % 5 == 0 and
                sum(i*t for i, t in enumerate(y)) % 5 == 0)
        return (2*x[0] + x[1] + int(hole)) % 4
    odd = x[::2].count(3) % 2
    even = x[1::2].count(3) % 2
    return 2*odd + even


def perforated():
    names = range(5)
    table = {x: answer(x) for x in product(names, repeat=7)}
    assert set(table.values()) == set(range(4))
    holes = Counter(x[:2] for x, s in table.items()
                    if max(x[:2]) < 2 and s != 2*x[0]+x[1])
    assert holes == {y: 125 for y in product(range(2), repeat=2)}
    for fixed in holes:
        for a, b in combinations(range(2, 7), 2):
            # Count the complete 25-letter faces within each designated cylinder.
            faces = Counter()
            for y in product(names, repeat=5):
                x = fixed + y
                if table[x] != 2*x[0]+x[1]:
                    faces[tuple(x[i] for i in range(2, 7) if i not in (a, b))] += 1
            assert len(faces) == 125 and set(faces.values()) == {1}

    empty = []
    for i in range(7):
        stats = [Counter() for _ in range(4)]
        for y in product(names, repeat=6):
            line = [y[:i]+(j,)+y[i:] for j in names]
            counts = Counter(table[x] for x in line)
            if len(counts) == 1:
                assert i >= 2 and all(max(x[:2]) < 2 for x in line)
            for s in range(4):
                stats[s][counts[s]] += 1
        for counts in stats:
            assert max(counts) >= 4
            empty.append(counts[0])
    needed = sum(w for sides in product((2, 3), repeat=6)
                 for w in [prod(sides)] if 4*w*128 < 78125)
    assert min(empty) == 5125 > needed == 2800
    exact_cap = log_loss((21+4*radical(24, 25)[0])/25)[1]
    assert exact_cap < Q(324, 100000)
    whole = balanced_and_mixed(5, 0)[1] + (H-1/H)*Q(1, 25)
    lower = log_loss((21+4*whole)/25)[0]
    assert lower > Q(7333, 10**6)
    print("Perforated mask", len(table), "words", sum(holes.values()), "holes",
          min(empty), "empty lines or more versus", needed, "required")


if __name__ == "__main__":
    check_table()
    perforated()
