"""Physical branch checks with one common edge prior.

The actual Schmidt entropies use 65-digit decimal arithmetic. Only the
two- and three-outcome constructions are evaluated from physical branches.
"""

from collections import Counter, defaultdict
from decimal import Decimal as D, getcontext
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

getcontext().prec = 65
zero, one = D(0), D(1)
log2 = D(2).ln()
delta = D("1.5").ln() / 2
lam = (18 * delta - 1) ** 2 / 7


def inactive(n):
    # j is the number of small survivor sides among the last n-3 sites.
    r = n - 3
    groups = [
        (D(comb(r, j)) / 2**r, D("0.8") ** j * D("1.2") ** (r - j), 2**j * 3 ** (r - j))
        for j in range(r + 1)
    ]
    lo, hi = zero, one
    for _ in range(200):
        mid = (lo + hi) / 2
        phi = lam * sum(p / (1 + mid * w) for p, w, N in groups)
        if phi > 1:
            lo = mid
        else:
            hi = mid
    norm = sum(p * w / (1 + mid * w) ** 2 for p, w, N in groups).sqrt()
    # Multiplicity p under fair signs, density w of the uniform word law
    # relative to fair signs, number N of surviving suffix words, profile H.
    return mid, [(p, w, N, one / (1 + mid * w) / norm) for p, w, N in groups]


def prediction(n, m):
    rho, groups = inactive(n)
    size = min(m, 8 * comb(n, 3) + 1)
    return (D(5) / 3) ** 3 * rho / (16 * log2) * (size - 1) / (2 * size)


def physical_table(m):
    # All edges and cuts are unordered pairs. The cut's pair is its small side.
    names = range(5)
    edges = tuple(combinations(names, 2))
    edge_words = list(product(edges, repeat=3))
    words = list(product(names, repeat=3))
    separates = {c: tuple(a for a in edges if len(set(c) & set(a)) == 1) for c in edges}
    anchor = ((0, 1),) * 3
    contrast = (0, 0, 1, -1, 0)
    if m == 2:
        first = [contrast, tuple(-v for v in contrast)]
    elif m == 3:
        first = [
            tuple(0 if j < 2 else (2 if j == i else -1) for j in names)
            for i in (2, 3, 4)
        ]
    else:
        raise ValueError(m)
    factors = [(f, contrast, contrast) for f in first]
    chi = [{x: prod(f[j] for j, f in zip(x, fs)) for x in words} for fs in factors]
    assert all(sum(row.values()) == 0 for row in chi)
    assert all(sum(row[x] for row in chi) == 0 for x in words)

    # v2 is twice the one-site compensation weight.
    def v2(f, c):
        return sum(f[j] for j in c) * (1 if min(c) < 2 else 2)

    V8 = [
        {c: prod(v2(f, a) for a, f in zip(c, fs)) for c in edge_words} for fs in factors
    ]
    assert all(row[anchor] == 0 and sum(row.values()) == 0 for row in V8)
    M8 = {c: max(abs(row[c]) for row in V8) for c in edge_words}
    # Store exact integer coefficients (u,v) for mass scale * (u + v * shift).
    # q[A] is prepared first, independent of Bob's report.
    q = {a: [0, 0] for a in edge_words}
    reply = [defaultdict(list) for _ in range(m)]
    for c, M in M8.items():
        if c != anchor and not M:
            continue
        for a in product(*(separates[cut] for cut in c)):
            q[a][0] += int(c == anchor)
            q[a][1] += M
            for i in range(m):
                if c == anchor:
                    z = tuple(next(j for j in edge if j >= 2) for edge in a)
                    coeffs = (1, 8 * chi[i][z])
                else:
                    coeffs = (0, M - V8[i][c])
                if coeffs != (0, 0):
                    reply[i][a].append((c, coeffs))
    # On the support the Alice kernel is the ratio coeffs/q[A].
    # At q[A] = 0 a deterministic separating tuple completes the kernel.
    for i in range(m):
        for a in edge_words:
            assert [sum(value[k] for c, value in reply[i][a]) for k in (0, 1)] == q[a]
            assert all(value[0] or value[1] > 0 for c, value in reply[i][a])
    assert sum(u for u, v in q.values()) == 216
    assert sum(v for u, v in q.values()) == 216 * sum(M8.values())
    # Enumerate every orientation of every edge word in the first three sites.
    # Group by (report, cut, side, bath) for the Schmidt normalizer.
    records = defaultdict(dict)
    for a in edge_words:
        for orientation in product((0, 1), repeat=3):
            x = tuple(edge[s] for edge, s in zip(a, orientation))
            e = tuple(edge[1 - s] for edge, s in zip(a, orientation))
            for i in range(m):
                for c, (u, v) in reply[i][a]:
                    side = tuple(xx in cc for xx, cc in zip(x, c))
                    assert all((ee in cc) != ss for ee, cc, ss in zip(e, c, side))
                    survivors = records[i, c, side, e]
                    assert x not in survivors
                    survivors[x] = (u, v, chi[i][x])
    # Group identically weighted Schmidt lists. This only compresses arithmetic.
    multiplicity = Counter(tuple(sorted(row.values())) for row in records.values())
    print(
        "m =",
        m,
        "three-site prefix",
        len(edge_words),
        "edge words",
        len(words),
        "Bob words",
        len(records),
        "nonempty branches",
        sum(map(len, records.values())),
        "Schmidt entries",
    )
    return multiplicity, sum(M8.values()), chi


def yield_change(table, n, t):
    multiplicity, buffer, chi = table
    m = len(chi)
    words = list(chi[0])
    d2 = sum((chi[0][x] - chi[1][x]) ** 2 for x in words)
    amp = (D(125) / d2).sqrt()
    rho, groups = inactive(n)
    mean = sum(p * H for p, w, N, H in groups)
    shift = t * amp * mean * (18 * delta - 1) / 56
    scale = 1 / (216 * (1 + buffer * shift))
    mass = entropy = zero
    means = [zero] * m
    diameter2 = Counter()
    for p, w, N, H in groups:
        # All last sites have the same cut {0,1} and independent uniform
        # crossing edges. Given the side signs, the kernel is constant on
        # suffix words, and each suffix bath value leaves N uniform survivors.
        b = [{x: (one + t * amp * H * row[x]) / m for x in words} for row in chi]
        assert all(
            abs(sum(row[x] for row in b) - 1) < D("1e-60")
            and min(row[x] for row in b) > 0
            for x in words
        )
        for i in range(m):
            means[i] += p * w * sum(b[i].values()) / 125
            for j in range(i):
                diameter2[i, j] += (
                    p * w * sum((m * b[i][x] - m * b[j][x]) ** 2 for x in words) / 125
                )
        for row, count in multiplicity.items():
            # q[A] times Alice's conditional probability is scale*(u+shift*v).
            # Each prefix orientation has weight 1/8, each report mean 1/m.
            joint = [
                scale * (u + shift * v) / 8 * (one + t * amp * H * sign) / m
                for u, v, sign in row
            ]
            total = sum(joint)
            assert all(z > 0 for z in joint)
            mass += p * count * total
            entropy += p * count * sum(z * (N * total / z).ln() for z in joint)
    assert all(abs(value - one / m) < D("1e-60") for value in means)
    assert all(abs(value.sqrt() - t) < D("1e-60") for value in diameter2.values())
    assert abs(mass - 1) < D("1e-60")
    return (entropy - D(n) / 2 * D(6).ln()) / log2


if __name__ == "__main__":
    print("lambda_33", lam)
    for n in (3, 8):
        for m in (2, 3, 9, 449, 450):
            print(
                "predicted ebits per bank per t^2",
                n,
                m,
                format(prediction(n, m), ".17g"),
            )
    assert prediction(3, 9) == prediction(3, 449) == prediction(3, 450)
    assert prediction(8, 449) == prediction(8, 450)
    for m in (2, 3):
        table = physical_table(m)
        for n in (3, 8):
            previous = one
            for exponent in (4, 6, 8, 10, 12):
                t = D(10) ** -exponent
                gain = yield_change(table, n, t)
                ratio = gain / t**2
                error = abs(ratio - prediction(n, m))
                print(
                    "n",
                    n,
                    "m",
                    m,
                    "width",
                    t,
                    "gain",
                    format(gain, ".13g"),
                    "gain/t^2",
                    format(ratio, ".16g"),
                    "absolute coefficient error",
                    format(error, ".8g"),
                )
                assert error < previous
                if exponent == 4:
                    assert gain < 0
                else:
                    assert gain > 0
                previous = error
            assert previous < D("1e-10")
