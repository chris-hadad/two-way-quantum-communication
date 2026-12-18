"""Independent small comparisons for both directed charges in the n=13 checker."""

from fractions import Fraction as F
from itertools import accumulate, combinations
from math import comb, prod, ceil
from pathlib import Path
import random
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify import (
    N,
    Engine,
    compile_engine,
    shifts,
    subcube,
    schedules,
    patterns,
    geometry,
    say,
    rewards,
)


def physical():
    # A dependent pair of high registers (1+I)/sqrt(18), a deterministic
    # third low register and otherwise independent uniform registers.
    A = [[1 + (i == j) for i in range(3)] for j in range(3)]
    assert sum(sum(x * x for x in row) for row in A) == 18
    assert F(sum(sum(row) ** 2 for row in A), 3 * 18) == F(8, 9)
    assert F(sum(map(sum, A)) ** 2, 9 * 18) == F(8, 9)
    x = [(8 if i & 3 else 9) * (2 if i & 4 else 1) for i in range(1 << N)]
    assert all(
        sum(max(0, x[v ^ (1 << h)] - a) for h in range(N)) <= 18 - a
        for v, a in enumerate(x)
    )
    data = next(
        data
        for _, g, num, data in schedules()
        if geometry(data[0]) == (0, 1, 0, 7, 0, 5, 0, 0)
    )
    z, f, K, W, E, T = data
    tags = [tag for tag, count in z for i in range(count)]
    direct = 0
    orient = []
    for c in range(4):
        mask = sum(1 << i for i, code in enumerate(tags) if ((code * 2) >> c) & 1)
        visited = set()
        charge = 0
        for word in range(1 << N):
            v = word ^ mask
            visited.add(v)
            loc = 0
            for tag, r in reversed(z):
                count = sum((v >> i) & 1 for i, k in enumerate(tags) if tag == k)
                loc = loc * (r + 1) + count
            charge += W[loc]
        assert len(visited) == 1 << N
        orient.append(charge)
    assert len(set(orient)) == 1
    for c, p, theta, minus, plus in T:
        direct = 0
        for v, a in enumerate(x):
            k = v.bit_count()
            direct += theta[k] * a**p
            for h in range(N):
                w = minus[k] if v >> h & 1 else plus[k]
                direct += w * max(0, x[v ^ (1 << h)] ** p - a**p)
        assert direct <= 18**p * subcube(theta, minus, plus)
    # In this physical example an upward step removes the deterministic
    # low. Dropping the upward term of the cap would give zero.
    gain = sum(max(0, x[v | 4] - x[v]) for v in range(1 << N))
    assert gain > 0 and gain <= 18 * subcube([0] * 14, [0] * 14, [1] * 14)
    assert subcube([0] * 14, [0] * 14, [0] * 14) == 0
    say(
        "complete-word counts",
        1 << N,
        "payment in each origin",
        orient[0],
        "powered component rows",
        len(T),
        "upward gain numerator",
        gain,
    )


def edge_cancellation():
    # Check both directions on the actual integer-cube incidences. Credit
    # u->v at v's argument, independently collect all incoming terms at v.
    def price(u, h, x):
        return ((u * 23 + 17 * h + 7 * (u >> h)) % 47 - 23) * max(x - 3, 0)

    credit = debit = 0
    for word in range(1 << N):
        here = word.bit_count()
        for h in range(N):
            other = word ^ (1 << h)
            credit += price(word, h, other.bit_count())
            debit += price(other, h, here)
    assert credit == debit and credit != 0
    say("directed edge incidences", N * (1 << N), "both totals", credit)


def exhaustive(curves, m, G):
    # All nonnegative suffix secants and zero. Use the largest minimizing
    # price at the right knot, with the last interval handled explicitly.
    limits = [[] for _ in range(G + 1)]
    for i in range(1, G + 1):
        prices = {F(0)}
        for mult, V in curves:
            for a, b in combinations(range(min(i, G - 1), G + 1), 2):
                if V[b] >= V[a]:
                    prices.add(F(V[b] - V[a], b - a))

        def upper(x, p):
            return (
                p * (G - x)
                + sum(
                    mult * max(V[b] - p * (b - x) for b in range(x, G + 1))
                    for mult, V in curves
                )
            ) / m

        val, neg = min((upper(i, p), -p) for p in prices)
        limits[i].append(val)
        limits[i - 1].append(upper(i - 1, -neg))
    return [ceil(max(v)) for v in limits]


def shifted(v, h, offset):
    return v[:h] + (v[h] + offset,) + v[h + 1 :]


def reference(data, G):
    z, f, K, W, E, T = data
    nodes = list(patterns(z))
    d = len(z)
    cuts = dict(zip(nodes, W, strict=True))
    total = sum(
        w * prod(comb(m, k) for (_, m), k in zip(z, v)) for v, w in cuts.items()
    )
    for c in range(4):
        cap, A, B, C = shifts([row[1:] for row in T if row[0] == c], G)
        total += cap
        aux = {}
        for who, idx, h, *q in E:
            if c != who:
                continue

            def knot(x):
                a, b = divmod(x * K, G)
                return q[a] if not b else q[a] + int(F((q[a + 1] - q[a]) * b, G))

            aux[nodes[idx], h] = [knot(x) for x in range(G + 1)]
        bounds = {}
        zero = [0] * (G + 1)
        for v in nodes:
            k = sum(v)
            w = comb(N, k)
            denom = max(1, k)
            groups = []
            due = zero
            for sign, offset in ((-1, 0), (1, d)):
                for h, (_, size) in enumerate(z):
                    mult = v[h] if sign < 0 else size - v[h]
                    if not mult:
                        continue
                    u = shifted(v, h, sign)
                    old = bounds[u] if sign < 0 else zero
                    auxout = aux.get((v, offset + h), zero)
                    auxin = aux.get((u, d - offset + h), zero)
                    pre = accumulate(
                        (x + denom * w * y for x, y in zip(old, auxout)), max
                    )
                    charge = (B if sign < 0 else C)[k]
                    groups.append(
                        (mult, [x - denom * w * y for x, y in zip(pre, charge)])
                    )
                    due = [a + mult * b for a, b in zip(due, auxin)]
            cont = exhaustive(groups, denom, G)
            U = rewards(N, 0, k, 0, G, f, 960)
            where = tuple(
                m - a if ((tag * 2) >> c) & 1 else a for (tag, m), a in zip(z, v)
            )
            bounds[v] = list(
                accumulate(
                    (
                        x + w * (max(10 * u - cuts[where], 0) + a - b)
                        for x, u, a, b in zip(cont, U, A[k], due)
                    ),
                    max,
                )
            )
        total += bounds[nodes[-1]][-1]
    return (f * 10**6 - 781000 * N) * (1 << N) - total


def dual():
    rng = random.Random(81823)
    G = 4
    tested = 0
    with compile_engine() as exe, Engine(exe, G) as e:
        for z in (((1, 1), (3, 12)), ((1, 1), (3, 7), (5, 5)), ((2, 12), (6, 1))):
            for K in (3, 5):
                cells = list(patterns(z))
                fee = [rng.randrange(160000001) for _ in cells]
                terms = []
                edges = []
                for c in range(4):
                    for i, x in enumerate(cells):
                        for h, (a, (_, b)) in enumerate(zip(x, z)):
                            for direction, w in enumerate((a, b - a)):
                                if w and rng.randrange(2):
                                    q = [
                                        rng.randint(-1500000, 1500000)
                                        for _ in range(K + 1)
                                    ]
                                    edges.append([c, i, h + direction * len(z), *q])
                    for p in (1, 2, 4):
                        terms.append(
                            [
                                c,
                                p,
                                [rng.randrange(-100000, 100001) for _ in range(14)],
                                [rng.randrange(150000) for _ in range(14)],
                                [rng.randrange(150000) for _ in range(14)],
                            ]
                        )
                data = [z, 160, K, fee, edges, terms]
                own = e.assess(data)
                assert own == reference(data, G)
                tested += 1
    say("signed tables with exact secant enumeration", tested)


if __name__ == "__main__":
    physical()
    edge_cancellation()
    dual()
