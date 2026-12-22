"""Integer proof on two pairs of intersecting cuts. No search or fitting."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path


S = 10**24
BASE = Path(__file__).parent


@cache
def series(a, b):
    """Lower endpoint for S log(a/b) on [1,2], error below 41 units."""
    assert b <= a <= 2 * b
    u, v = a - b, a + b
    return sum(2 * S * u**i // (i * v**i) for i in range(1, 80, 2))


@cache
def logval(a, b=1):
    """Absolute error below 1000 units, including signed powers of two."""
    assert a > 0 and b > 0
    k = 0
    while a < b:
        a *= 2
        k -= 1
    while a > 2 * b:
        b *= 2
        k += 1
    assert abs(k) <= 20
    return k * series(2, 1) + series(a, b)


def positive(matrix):
    """Sylvester's criterion by fraction-free elimination."""
    a = [row[:] for row in matrix]
    n = len(a)
    prev = 1
    for k in range(n):
        pivot = a[k][k]
        assert pivot > 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j], rem = divmod(a[i][j] * pivot - a[i][k] * a[k][j], prev)
                assert rem == 0
        prev = pivot


def geometry(mixed, three=False):
    """The diagonal price indices determine the entire restricted row."""
    meet = ((0, 1), (0, 2))
    sizes = ((2, 2, 1) if mixed else (1, 1, 1, 2), (1, 1, 1, 2))
    colors = [range(len(v)) for v in sizes]
    x = list(product(*colors))
    m = [prod(s[i] for i, s in zip(u, sizes)) for u in x]
    cuts = [
        [c for k in range(1, len(v)) for c in combinations(v[:-1], k)] for v in colors
    ]
    preps = list(zip(((0,), (1,)) if mixed else meet, meet))
    if three:
        preps = list(product(meet, repeat=2))[:3]

    def crosses(edges, cut):
        return all((i in c) != (j in c) for (i, j), c in zip(edges, cut))

    words = [
        a
        for a in product(*(combinations(v, 2) for v in colors))
        if any(crosses(a, r) for r in preps)
    ]
    index = {a: i for i, a in enumerate(words)}

    def rows(cut):
        for e in x:
            pairs = []
            for i, u in enumerate(x):
                a = tuple(tuple(sorted(v)) for v in zip(u, e))
                if crosses(a, cut) and a in index:
                    pairs.append((index[a], i))
            if pairs:
                yield tuple(pairs)

    def restrict(key):
        return [[a * len(x) + j for _, j in key] for a, _ in key], [
            m[i] for _, i in key
        ]

    ties = [row for c in preps for row in rows(c)]
    groups = {}
    occurrences = Counter()
    for cut in product(*cuts):
        for row in rows(cut):
            occurrences[len(row)] += 1
            for k in range(1, len(row) + 1):
                for key in combinations(row, k):
                    groups[key] = restrict(key)
    assert all(key in groups for key in ties)
    print(
        "mixed" if mixed else ("three" if three else "meeting"),
        "words",
        len(words),
        "row counts",
        sorted(occurrences.items()),
        "supports",
        len(groups),
        "ties",
        len(ties),
    )
    return len(words) * len(x), ties, groups


def prices(n):
    lines = (BASE / "prices.txt").read_text().splitlines()
    scale = int(lines[0])
    assert scale > 0 and len(lines) == 29
    vals = []
    for line in lines[1:]:
        row = list(map(int, line.split()))
        assert len(row) == 48
        vals.extend(zip(row[::3], row[1::3], row[2::3]))
    assert len(vals) == n
    h = []
    for a, b, c in vals:
        assert abs(a) + abs(b) <= 100 * scale
        center = (a * logval(2) + b * logval(3) + c * S) // scale
        assert 9 * S // 10000 < center < 2 * S
        h.append((center - 100001, center + 100001))
    return scale, vals, h


def exponents(v):
    a = b = 0
    while v % 2 == 0:
        v //= 2
        a += 1
    while v % 3 == 0:
        v //= 3
        b += 1
    assert v == 1
    return a, b, 0


def stationarity(scale, vals, g, m):
    for i in range(len(m)):
        for k in range(3):
            assert sum(vals[t][k] for t in g[i]) == scale * (
                exponents(sum(m))[k] - exponents(m[i])[k]
            )
            for j in range(i):
                assert m[i] * vals[g[i][j]][k] == m[j] * vals[g[j][i]][k]


def hessian(g, h, logs):
    """Approximate S times J. Each entry is within S/10^14 of its target."""
    a = []
    for i, row in enumerate(g):
        line = []
        for j, index in enumerate(row):
            u, v = h[index], h[g[j][i]]
            low = isqrt(u[0] * v[0])
            high = isqrt(u[1] * v[1]) + 1
            assert high - low + 1000 < S // 10**14
            line.append(low + (2 * S + logs[i] if i == j else 0))
        a.append(line)
    positive(
        [
            [v - (S // 10**12 if i == j else 0) for j, v in enumerate(row)]
            for i, row in enumerate(a)
        ]
    )
    return a


def certificate(g, h, data, unit):
    n = len(g)
    assert len(data) == n + n * (n + 1) // 2
    y, d = data[:n], data[n:]
    assert all(0 < v <= unit for v in y)
    assert all(abs(v) <= unit for v in d)
    z = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            z[j][i] = z[i][j] = d[i * (i + 1) // 2 + j]
    positive(z)
    a = hessian(g, h, [logval(v * v, unit * unit) for v in y])
    # The scalar bound is in units of S * unit^2. Use the l1 residual.
    val = (S - S // 10**10) * unit**2
    for i in range(n):
        v = sum(a[i][j] * y[j] for j in range(n))
        val += y[i] * (v - 3 * S * y[i])
        val -= unit * sum(a[i][j] * z[i][j] for j in range(n))
        residual = abs(y[i] * (v - 2 * S * y[i]) - S * unit * z[i][i])
        val -= (2 * unit * residual + y[i] - 1) // y[i]
    assert val > 0
    return val


def meeting():
    n, ties, groups = geometry(False)
    assert (n, len(groups), len(set(ties))) == (448, 2032, 32)
    scale, vals, h = prices(n)
    data = iter((BASE / "anchors.txt").read_text().splitlines())
    unit = int(next(data))
    assert unit > 0
    bounds = []
    for key, (g, m) in groups.items():
        if key in ties:
            stationarity(scale, vals, g, m)
            hessian(g, h, [logval(v, sum(m)) for v in m])
        else:
            bounds.append(certificate(g, h, list(map(int, next(data).split())), unit))
    assert next(data, None) is None
    print(
        "strict supports",
        len(bounds),
        "minimum lower margin times 10^9",
        min(bounds) * 10**9 // (S * unit**2),
    )


def obstruction(three):
    """A linear combination of necessary equations and indicator inequalities."""
    n, ties, groups = geometry(not three, three)
    assert (n, len(groups), len(ties)) == ((512, 4080, 48) if three else (168, 308, 24))
    factors = {
        0: -20,
        1: 3,
        3: 1,
        4: -10,
        5: 3,
        6: -44,
        7: -6,
        8: 44,
        9: -24,
        11: -44,
        12: 22,
        13: -46,
        15: -44,
        17: -11,
        19: -9,
        20: 2,
        21: -11,
        22: 9,
        23: -9,
        25: 18,
        26: -120,
        27: 12,
        28: -36,
        29: 12,
        30: -60,
        31: 12,
        32: -20,
        33: 1,
        35: 8,
        37: -24,
        39: -9,
        41: -2,
        42: -44,
        43: -9,
        45: -18,
        46: -120,
        47: -6,
        64: 40,
        65: -29,
        67: -22,
        69: -2,
        70: 18,
        71: -9,
        72: 62,
        73: -24,
        75: -9,
        77: -78,
        79: -66,
        80: 40,
        81: -27,
        83: -29,
        84: 20,
        85: -27,
        86: 16,
        87: -36,
        89: -20,
        90: 62,
        91: -18,
        92: 11,
        93: -20,
        94: 9,
        95: -18,
        96: 106,
        97: -24,
        99: -44,
        100: 22,
        101: -46,
        103: -44,
        105: -42,
        107: -48,
        108: 24,
        109: -48,
        111: -48,
        136: 19,
        142: 2,
        150: 7,
        169: 22,
        172: 2,
        180: 22,
        189: 2,
        194: 2,
        205: 9,
        236: 18,
        247: 42,
        249: 6,
        257: 19,
        265: 2,
        270: 7,
        284: 9,
        285: 9,
        304: 22,
        306: 2,
        314: 22,
        324: 18,
        340: 42,
        342: 6,
    }
    if three:
        factors = {
            33: -1,
            34: 4,
            35: -1,
            37: -2,
            39: -2,
            41: -2,
            42: 4,
            43: -2,
            45: -4,
            47: -4,
            64: -1,
            65: 1,
            66: -2,
            67: 1,
            68: -2,
            69: 1,
            71: 1,
            76: -2,
            97: -2,
            101: -2,
            105: -4,
            107: -4,
            108: 4,
            109: -4,
            111: -4,
            118: 4,
            120: -4,
            122: -8,
            124: -4,
            126: -8,
            224: 2,
            225: -2,
            227: -2,
            228: 2,
            229: -2,
            231: -2,
            238: -4,
            240: 4,
            241: -4,
            245: -4,
            248: -4,
            250: -8,
            252: -4,
            254: -8,
            288: 1,
            289: -1,
            290: 2,
            291: -1,
            292: 2,
            293: -1,
            295: -1,
            300: 2,
            320: 2,
            321: -1,
            323: -1,
            328: 4,
            329: -2,
            330: 4,
            331: -2,
            356: -2,
            357: -2,
            358: -4,
            359: -2,
            364: -4,
            365: -4,
            366: -8,
            367: -4,
            1434: 2,
            1696: 4,
            3579: 8,
            3800: 2,
            3810: 2,
            3949: 4,
            3959: 4,
        }
    lhs = [0] * n
    logs = Counter()
    index = 0
    for key in ties:
        g, m = groups[key]
        for i, v in enumerate(m):
            a, b = factors.get(index, 0), factors.get(index + 1, 0)
            index += 2
            for j, w in enumerate(m):
                lhs[g[i][j]] += a
                lhs[g[j][i]] += b * w
            logs[sum(m)] += a + v * b
            logs[v] -= a + v * b
    assert index == (384 if three else 128)
    for g, m in groups.values():
        if len(m) == 1:
            continue
        a = factors.get(index, 0)
        assert a >= 0
        index += 1
        for i, v in enumerate(m):
            for t in g[i]:
                lhs[t] += a * v
            logs[sum(m)] += a * v
            logs[v] -= a * v
    assert index == (4336 if three else 380) and max(factors) < index and max(lhs) <= 0
    num = prod(j**v for j, v in logs.items() if v > 0)
    den = prod(j ** (-v) for j, v in logs.items() if v < 0)
    assert num > den
    lower = sum(v * logval(j) - 1000 * abs(v) for j, v in logs.items())
    assert lower > (587 if three else 2446) * S // 100
    print(
        "obstruction nonzero factors",
        len(factors),
        "right side lower bound times 10000",
        lower * 10000 // S,
    )


if __name__ == "__main__":
    import sys

    if not __debug__ or sys.argv[1:]:
        raise SystemExit("Enable assertions and omit arguments")
    meeting()
    obstruction(False)
    obstruction(True)
