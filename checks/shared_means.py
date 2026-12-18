"""Rational replay of the 21-flag shared-means countertest."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from math import comb, isqrt
from pathlib import Path


if not __debug__:
    raise SystemExit("Enable assertions")
HERE = Path(__file__).resolve().parent
N, R, D = 21, 18, 3
BASE = F(5, 2) ** N
Q = 10**14
SCALE = 10**17
EPS = F(1, 10**7)
CELLS = list(product(range(R + 1), range(D + 1)))
PINS = {
    "edge_means.json": "66f4d1bb5f83d280d57a51ba9dfd643be8f9e5885652c6d2ceb649936f67bebf",
    "physical_means.json": "b06cd17bffb8c4eea33f4e3feea2afaae762b3f40743c2b8dc793918c7860423",
}


def ceil(x):
    return -(-x * SCALE // 1)


def bounds(x):
    assert 1 <= x <= 2
    y = (x - 1) / (x + 1)
    approx = 2 * sum(y**j / j for j in range(1, 50, 2))
    err = 2 * y**51 / (51 * (1 - y * y))
    return approx * SCALE // 1, ceil(approx + err)


LN2 = bounds(F(2))


def log_hi(x):
    assert x > 0
    n = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / F(2) ** n
    if y < 1:
        y *= 2
        n -= 1
    return bounds(y)[1] + n * LN2[int(n >= 0)]


def price(k, x, m):
    assert 0 <= k <= N and 0 < x <= 1 and type(m) is int
    size = 3**k * 2 ** (N - k)
    assert 1 <= m <= size * x
    z = (1 - x) * (size - m) / m
    h = x + z + F(2 * isqrt(x * z * SCALE**2 // 1), SCALE)
    assert h > 0
    return log_hi(BASE / m), ceil(size / BASE / h - 1)


def sparse(row, grid):
    assert len(row) % 2 == 0
    dist = Counter()
    last = 1
    for a, w in zip(row[::2], row[1::2]):
        assert type(a) is type(w) is int and last < a <= grid and w > 0
        dist[a] = F(w, Q)
        last = a
    dist[1] = 1 - sum(dist.values())
    assert dist[1] >= 0
    return +dist


def visit(grid, record, held):
    roots, rows, local = record
    laws = {c: Counter() for c in CELLS}
    votes = {c: Counter() for c in CELLS}
    assert [v[0] for v in roots] == ([0, 1, 2, 3] if held else [3])
    for j, *law in roots:
        laws[R, j] = sparse(law, grid)
    nodes = {}
    for t, j, i, v, *edges in rows:
        assert (t, j, i) not in nodes and all(type(z) is int for z in (t, j, i, v))
        assert 1 <= i <= grid and 0 <= v <= Q
        nodes[t, j, i] = (F(v, Q), edges)
    for t, j in sorted(CELLS, key=sum, reverse=True):
        parents = [(t - 1, j, t, R - t + 1), (t, j - 1, j * (not held), D - j + 1)]
        active = [row for row in parents if row[2]]
        assert sum(laws[t, j].values()) == 1
        for i, freq in laws[t, j].items():
            assert freq > 0
            v, edges = nodes.pop((t, j, i), (F(0), [[]] * len(active)))
            if v:
                votes[t, j][i] = freq * v
            budget = grid - i
            for (u, h, width, amount), edge in zip(active, edges, strict=True):
                fraction = F(1) if held else F(amount, N - t - j + 1)
                for w, p in sparse(edge, grid).items():
                    budget -= width * p * max(0, w - i)
                    laws[u, h][w] += freq * fraction * p
            assert budget >= 0
    assert not nodes
    probes = {(k, i): price(k, F(i, grid), m) for k, i, m in local}
    assert len(probes) == len(local)
    assert set(probes) == {(sum(c), i) for c in CELLS for i in votes[c]}
    return laws, votes, probes


def orbit(c):
    t, j = c
    return list(product((t, R - t), (j, D - j)))


def neighbors(t, j):
    return [
        (u, h, m)
        for u, h, m in [(t - 1, j, t), (t + 1, j, R - t), (t, j - 1, j), (t, j + 1, D - j)]
        if m
    ]


def excesses(mu):
    def nu(k):
        return sum(comb(R, t) * comb(D, j) * mu[t, j] for t, j in CELLS if t + j == k) / comb(N, k)

    return 18 * nu(17) - 17 * nu(18) - 1, 13 * mu[12, 1] - 12 * mu[13, 1] - 1


def check_means(mu):
    assert set(mu) == set(CELLS)
    assert sum(len(neighbors(*c)) for c in CELLS) == 258
    assert sum(2 ** len(neighbors(*c)) - 1 for c in CELLS) == 788
    slack = {}
    for (t, j), here in mu.items():
        slack[t, j] = 1 - here - sum(m * max(0, mu[u, h] - here) for u, h, m in neighbors(t, j))
    assert min(slack.values()) >= 0
    e0, e3 = excesses(mu)
    assert max(e0, e3) <= 0
    print(
        "E0 E3 upper/trillion, minimum edge slack lower/trillion",
        -(-(10**12) * e0 // 1),
        -(-(10**12) * e3 // 1),
        10**12 * min(slack.values()) // 1,
    )


def hinges(law):
    return {c: sum(max(0, x - F(1, 2)) * p for x, p in row.items()) for c, row in law.items()}


def shared_test(mu, law):
    h = hinges(law)
    gap = mu[13, 1] - 1 + sum(m * (h[t, j] - h[13, 1]) for t, j, m in neighbors(13, 1))
    assert gap > F(".21233")
    return gap * 10**12 // 1


def bare():
    """A separate example with no conditional walk."""
    M = 250111042
    center = F(51, 100)
    low = cost = slope = 0
    h = {}
    for c in CELLS:
        ranks = sorted((sum(d) for d in orbit(c)), reverse=True)
        assert ranks[1] > ranks[2] and ranks[1] >= 11
        t, j = c
        k = t + j
        if k < ranks[1]:
            h[c] = center - F(1, 2)
            continue
        size = 3**k * 2 ** (N - k)
        m = min(size, M)
        assert (m == size) == (k == 11)
        x = F(m, size)
        other = 2 * center - x
        assert 1 <= size * other <= size
        h[c] = (max(0, x - F(1, 2)) + max(0, other - F(1, 2))) / 2
        mass = F(2 * comb(R, t) * comb(D, j), 2**N)
        low += mass * (k == 11)
        cost += mass * log_hi(BASE / m)
        slope += mass * (m / BASE - 1)
    assert low == F(88179, 262144)
    assert cost < F(".012737") * SCALE and slope < F("-.001653")
    gap = center - 1 + sum(m * (h[t, j] - h[13, 1]) for t, j, m in neighbors(13, 1))
    up = 10 * (h[9, 2] - h[8, 2]) + center - 1
    assert F("-.00409") < gap < 0 and up == F(191, 100)
    assert 11 * (h[10, 2] - h[11, 2]) + center - 1 > 1
    print("Bare means, rank-11 weight, test and upward gap", low, gap, up)


def verify(grid, record, held, mu=None):
    laws, votes, probes = visit(grid, record, held)
    before = {c: sum(F(i, grid) * p for i, p in row.items()) for c, row in laws.items()}
    if mu is None:
        mu = {c: (1 - EPS) * x + EPS / 2 for c, x in before.items()}
    reserve = {c: (mu[c] - (1 - EPS) * before[c]) / EPS for c in CELLS}
    assert all(F(49, 100) <= x <= F(51, 100) for x in reserve.values())
    final, selected = {}, {}
    spent = intercept = slope = leftover = error = F(0)
    for t, j in CELLS:
        c = t, j
        total = sum(sum(votes[d].values()) for d in orbit(c))
        error = max(error, abs(total - 1))
        add = (1 - (1 - EPS) * total) / 4
        assert 0 <= add <= EPS
        x = reserve[c]
        row = final[c] = Counter({F(i, grid): p * (1 - EPS) for i, p in laws[c].items()})
        row[x] += EPS
        assert sum(row.values()) == 1 and sum(u * p for u, p in row.items()) == mu[c]
        selected[c] = (1 - EPS) * sum(votes[c].values()) + add
        weight = F(4 * comb(R, t) * comb(D, j), 2**N)
        for i, freq in votes[c].items():
            cost, grad = probes[t + j, i]
            p = weight * freq * (1 - EPS)
            spent += p
            intercept += p * cost
            slope += p * grad
        leftover += weight * add
        assert price(t + j, x, 1)[1] < -99 * SCALE // 100
    assert spent + leftover == 1 and all(sum(selected[d] for d in orbit(c)) == 1 for c in CELLS)
    intercept += leftover * log_hi(BASE)
    slope -= leftover * F(99, 100) * SCALE
    print(
        "held" if held else "full",
        "rows, probes, error upper/trillion, cost and slope upper/trillion",
        len(record[1]),
        len(probes),
        -(-error * 10**12 // 1),
        -(-intercept * 10**12 // SCALE),
        -(-slope * 10**12 // SCALE),
    )
    limit = {22: 16296162634, 40: 16372751211}[grid]
    assert intercept <= limit * SCALE // 10**12 and slope <= -99000 * SCALE // 10**12
    assert error < F(1, 10**12)
    print("shared hinge lower/trillion", shared_test(mu, final))
    width = max(
        max(number.numerator.bit_length(), number.denominator.bit_length())
        for row in final.values()
        for pair in row.items()
        for number in pair
    )
    print(
        "final atoms, largest numerator or denominator in bits",
        sum(map(len, final.values())),
        width,
    )
    if not held:
        check_means(mu)
    return mu, final, selected


def decode(name, raw):
    if sha256(raw).hexdigest() != PINS[name]:
        raise ValueError("Changed or incomplete policy " + name)
    return json.loads(raw)


def data(name):
    return decode(name, (HERE / name).read_bytes())


def replay(rows):
    target = -N * log_hi(F(2, 5)) - F(5 * N, 6) * log_hi(F(3))
    assert target > F(".016390317665") * SCALE
    grid, a, b = rows
    full = verify(grid, a, False)
    fixed = verify(grid, b, True, full[0])
    reject(full, fixed)
    return full, fixed


def aligned(rows):
    grid, v, w, a, b = rows
    # Only the common means come from this convex mixture of genuine fields.
    v, w = F(v, 10**12), F(w, 10**12)
    assert min(v, w) > 0 and 2 * v + F(5, 2) * w <= 1
    mu = {
        (t, j): (1 - EPS) * (1 - v - w + v * j / 3 + w * (j == 2) / 3) + EPS / 2 for t, j in CELLS
    }
    full = verify(grid, a, False, mu)
    fixed = verify(grid, b, True, mu)
    h = hinges(full[1])
    gap = 13 * (h[12, 0] - h[13, 0]) + mu[13, 0] - 1
    vote_gap = fixed[2][13, 3] - full[2][13, 3]

    def second(row):
        return sum(x * x * p for x, p in row[1][13, 0].items())

    discrepancy = second(fixed) - second(full)
    assert gap > F(".915476") and vote_gap > F(".479293") and discrepancy > F(".104164")
    print(
        "full downward hinge, vote gap and second moment gap lower/trillion",
        *(v * 10**12 // 1 for v in (gap, vote_gap, discrepancy)),
    )
    return full, fixed


def reject(full, fixed):
    mu, law, vote = full
    other = fixed[1]
    peak = max(
        sum(
            sign * F(comb(t, a) * comb(R - t, b), comb(R, a + b) * comb(a + b, a))
            for t, sign in ((12, -1), (13, 2), (14, -1))
        )
        for a in range(R + 1)
        for b in range(R + 1 - a)
    )
    curvature = 2 * mu[13, 0] - mu[12, 0] - mu[14, 0]
    assert peak == F(5, 612) and curvature > F(".035055")
    p, q = hinges(law), hinges(other)
    all_excess = 13 * (p[12, 0] - p[13, 0]) + mu[13, 0] - 1
    held_excess = 3 * (q[10, 2] - q[10, 3]) + mu[10, 3] - 1
    assert all_excess > F(".76188") and held_excess > F(".073238")
    assert abs(vote[13, 3] - fixed[2][13, 3]) > F(".42344")
    print(
        "curvature and two hinge excesses lower/trillion",
        *(v * 10**12 // 1 for v in (curvature, all_excess, held_excess)),
    )


def controls():
    # Two balanced axes. Enumerate all nonempty rectangular endpoint supports.
    from collections import defaultdict

    sites = list(product(range(2), range(3), range(2), range(3)))

    def projection(support):
        values = []
        for i, j in product(range(2), repeat=2):
            row = defaultdict(int)
            for x in support:
                row[x[1 - i], x[3 - j]] += 1
            values.append(F(sum(v * v for v in row.values()), len(support) * (2 + i) * (2 + j)))
        return values

    def excess(values, reverse=False):
        s = 1 - 2 * reverse
        return max(
            x - 1 + sum(max(0, s * (values[i ^ mask] - x)) for mask in (1, 2))
            for i, x in enumerate(values)
        )

    count = 0
    for masks in product(range(1, 4), range(1, 8), range(1, 4), range(1, 8)):
        support = [x for x in sites if all(m >> i & 1 for m, i in zip(masks, x))]
        vals = projection(support)
        assert vals == [
            F(masks[i].bit_count() * masks[2 + j].bit_count(), (2 + i) * (2 + j))
            for i, j in product(range(2), repeat=2)
        ]
        assert excess(vals) <= 0
        count += 1
    assert count == 441
    parity = projection([x for x in sites if x[0] == x[2]])
    assert parity == [F(1, 2)] * 3 + [F(1)]
    assert excess(parity) == 0 and excess(parity, True) == 1
    # Distinct supports at distinct vertices make a fake law.
    adverse = [F(1), F(1), F(1), F(1, 3)]
    assert excess(adverse) == F(2, 3)
    assert (
        max(adverse[i ^ mask] - x - (1 - x) for i, x in enumerate(adverse) for mask in (1, 2)) <= 0
    )
    # A distinguished ordinary register has low projection 1/2 and high 1.
    for length, k in ((21, 18), (18, 13)):
        here = F(1, 2) + F(k, 2 * length)
        prev = F(1, 2) + F(k - 1, 2 * length)
        assert k * (prev - here) <= 1 - here < k * (here - prev)
    print(count, "rectangles plus parity, sign and separate-support controls passed")


def marked_fields():
    # Replay each marked amplitude on all 6**3 endpoint words.
    sites = list(product(*(range(2), range(3)) * 3))
    for pattern in product(range(2), repeat=3):
        j = sum(pattern)
        size = 3**j * 2 ** (3 - j)

        def project(weight):
            row = Counter()
            norm = 0
            for z in sites:
                amplitude = weight(z)
                assert amplitude >= 0
                norm += amplitude**2
                row[tuple(z[2 * i + 1 - h] for i, h in enumerate(pattern))] += amplitude
            return F(sum(x * x for x in row.values()), size * norm)

        for s in (-1, 1):
            one = three = F()
            for i in range(3):
                a, b = [u for u in range(3) if u != i]
                one += project(lambda z: 1 + s * (-1) ** z[2 * i])
                three += project(
                    lambda z: 1 + s * (-1) ** (z[2 * a] + z[2 * b]) * (z[2 * i + 1] - 1)
                )
            assert one / 3 == F(1, 2) + F(j, 6)
            assert three / 3 == F(3, 5) + F(2, 15) * (j == 2)
    print("96 marked projection checks passed")


def corrupt():
    for name in PINS:
        raw = (HERE / name).read_bytes()
        for trial in (b"", raw[:-1], bytes([raw[0] ^ 1]) + raw[1:]):
            try:
                decode(name, trial)
            except ValueError:
                continue
            raise AssertionError("Corruption missed")
    print("Two missing-content, two truncation and two changed-byte controls passed")
    for failure in ("root", "sum", "vote", "box"):
        grid, _, _, full, _ = data("physical_means.json")
        roots, rows, local = full
        if failure == "root":
            roots.clear()
        if failure == "sum":
            row = next(row for row in rows if row[0] >= 2 and row[2] < grid)
            row[4] = [grid, Q]
        if failure == "vote":
            rows[0][3] = Q + 1
        if failure == "box":
            local[0][2] = 3**N + 1
        try:
            visit(grid, full, False)
        except AssertionError:
            continue
        raise AssertionError("Missed " + failure)
    print("Four modified policy controls passed")


if __name__ == "__main__":
    controls()
    marked_fields()
    corrupt()
    bare()
    replay(data("edge_means.json"))
    aligned(data("physical_means.json"))
