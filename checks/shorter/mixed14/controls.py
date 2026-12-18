"""Direct tests of mixed increment prices and signed corrections at fourteen."""

import itertools
import math
import random
import sys
from fractions import Fraction
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from base import N, cases, fair, field, parameters, read, say, scalar_table, scalar
from charged import build, Signed


def trunc(num, den):
    return num // den if num >= 0 else -((-num) // den)


def brute(curves, divisor, G):
    # Enumerate all suffix secants. These curves have already had their
    # cumulative maxima taken, including signed corrections.
    if not curves:
        return [0] * (G + 1)
    result = [[] for _ in range(G + 1)]
    for i in range(1, G + 1):
        candidates = {Fraction(0)}
        for _, y in curves:
            for a, b in itertools.combinations(range(min(i, G - 1), G + 1), 2):
                candidates.add(Fraction(y[b] - y[a], b - a))

        def value(x, p):
            return (
                p * (G - x)
                + sum(
                    m * max(y[j] - p * (j - x) for j in range(x, G + 1))
                    for m, y in curves
                )
            ) / divisor

        optimum, negative = min((value(i, p), -p) for p in candidates)
        result[i].append(optimum)
        result[i - 1].append(value(i - 1, -negative))
    return [math.ceil(max(v)) for v in result]


def reference(z, k, G, W, edges, brute_force=False):
    sizes = [v for _, v in z]
    nodes = list(cases(sizes))
    idx = {w: i for i, w in enumerate(nodes)}
    charge = fair(sizes, W)
    for c in range(4):
        sites, mask, single = parameters(z, c)
        refunds = scalar_table(sites, 160, G)
        potential = {}
        for who, i, h, *q in edges:
            if c != who:
                continue
            potential[nodes[i], h] = [
                q[a] + trunc((q[a + 1] - q[a]) * r, G)
                for a, r in (divmod(t * k, G) for t in range(G))
            ] + [q[-1]]
        zero = [0] * (G + 1)
        bound = {}
        for v in nodes:
            t = sum(v)
            C = math.comb(N, t)
            j = sum(x for h, x in enumerate(v) if (single >> h) & 1)
            groups = []
            debit = [0] * (G + 1)
            for h, x in enumerate(v):
                if x:
                    neighbor = field["move"](v, h, -1)
                    q = potential.get((v, h), zero)
                    a = [p + t * C * b for p, b in zip(bound[neighbor], q)]
                    groups.append((x, list(itertools.accumulate(a, max))))
                if x < sizes[h]:
                    q = potential.get((field["move"](v, h, 1), h), zero)
                    debit = [a + (sizes[h] - x) * b for a, b in zip(debit, q)]
            fn = (
                brute
                if brute_force
                else lambda curves, div, g: field["advance"](curves, g, div)
            )
            continuation = fn(groups, max(t, 1), G)
            U = refunds[(t - j) * (sites + 1) + j]
            fee = W[idx[field["flip"](v, z, c)]]
            bound[v] = list(
                itertools.accumulate(
                    (
                        x + C * (max(0, 10 * u - fee) - b)
                        for x, u, b in zip(continuation, U, debit)
                    ),
                    max,
                )
            )
        charge += bound[tuple(sizes)][-1]
    return 160000000 - N * 781000 - scalar.ceil(charge, 1 << N)


def signed(engine):
    rng = random.Random(57462)
    total = 0
    for z in (
        ((6, 13), (21, 1)),
        ((3, 2), (6, 11), (29, 1)),
        ((1, 3), (5, 9), (18, 1), (27, 1)),
        ((0, 5), (5, 4), (6, 3), (18, 2)),
    ):
        sizes = [v for a, v in z]
        nodes = list(cases(sizes))
        for trial in range(3):
            k, G = ((8, 7), (8, 16), (5, 12))[trial]
            fees = [rng.randrange(0, 160000001) for _ in nodes]
            edges = []
            for c, i in itertools.product(range(4), range(len(nodes))):
                for h, x in enumerate(nodes[i]):
                    if x and rng.randrange(4) == 0:
                        q = [rng.randrange(-1600000, 1600001) for _ in range(k + 1)]
                        edges.append([c, i, h, *q])
            got = engine.price([z, 160, k, fees, [], edges], G, full=True)
            expected = reference(z, k, G, fees, edges, brute_force=(total == 0))
            assert got == expected, (z, got, expected)
            total += 1
    assert trunc(-7, 3) == -2
    # If a signed edge makes the adjusted curve decrease, removing
    # the part below x before the cumulative maximum is unsafe.
    y = [0, -1, -2]
    assert max(y) > max(y[1:])
    say("independent signed all-order tables", total)


def literal():
    tests = 0
    n, m = 6, 2
    rng = random.Random(269)
    coeff = [rng.randrange(-8100, 8101) for _ in range(15)]
    repairs = [rng.randrange(5000) for _ in range(15)]
    r = n - m
    actual = 0
    for spec in itertools.product(*([(-1, 0, 1)] * r + [(-1, 0)] * m)):

        def passes(x):
            return all(a < 0 or a == b for a, b in zip(spec, x))

        total = 0
        for x in itertools.product((0, 1), repeat=n):
            k = sum(x[:r]) * (m + 1) + sum(x[r:])
            if passes(x):
                total += coeff[k]
            else:
                total += repairs[k] * sum(
                    bit and passes(x[:j] + (0,) + x[j + 1 :]) for j, bit in enumerate(x)
                )
        actual = max(actual, total)
        tests += 1
    assert field["prepare"](n, m, [(1, coeff, repairs)], 4)[2] == actual
    # The high direction on a singleton can fail while the low direction
    # cannot. A required high at a singleton would be spurious.
    assert tests == 324
    say("literal subcube and downward increment tests", tests)


def cancellation():
    groups = (3, 4, 2, 5)
    bits = [j for j, v in enumerate(groups) for _ in range(v)]
    rng = random.Random(3610)
    prices = {
        (v, h): rng.randrange(-13, 14) for v in cases(groups) for h in range(4) if v[h]
    }
    # Direct orientation incidence on a dependent physical law. For the
    # first two balanced high registers the normalized amplitude is
    # (1+I)/sqrt(18). All other registers are uniform.
    credit = debit = 0
    for word in range(1 << N):
        v = tuple(
            sum(word >> j & 1 for j, a in enumerate(bits) if a == h) for h in range(4)
        )
        for i, h in enumerate(bits):
            if word >> i & 1:
                at_previous = 8 if (word ^ (1 << i)) & 3 else 9
                credit += prices[v, h] * max(0, 8 * at_previous - 45)
            else:
                at_current = 8 if word & 3 else 9
                debit += prices[field["move"](v, h, 1), h] * max(0, 8 * at_current - 45)
    assert credit == debit and credit != 0
    say("signed incidence on", 1 << N, "words", credit, debit)


def worked(engine):
    # Fix the common fee table at its final value on both runs.
    local = run_path(str(Path(__file__).with_name("verify.py")))
    data = local["hinge"](read("hinge10-00.json.gz")[2])
    assert data[0] == ((3, 1), (4, 1), (5, 1), (6, 10), (21, 1))
    assert min(r[-1] for r in data[-1]) < 0 < max(r[-1] for r in data[-1])
    with_prices = engine.price(data, 96, full=True)
    data[-1] = []
    without = engine.price(data, 96, full=True)
    assert (without, with_prices) == (-1923811, 5637)
    say(
        "same geometry and W, without and with signed corrections", without, with_prices
    )


if __name__ == "__main__":
    literal()
    cancellation()
    with build() as exe, Signed(exe) as engine:
        signed(engine)
        worked(engine)
