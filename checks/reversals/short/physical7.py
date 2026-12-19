"""Physical order, null conventions, clipping and the opposite-loss test."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("enable assertions")

N, d = 5**7, 128
D = F(N, d)
f = F(3, 80)
rho, sigma, eta = F(".844"), F(".01266"), F(".26")
V = rho / (4 * sigma)
uniform = list(product(range(5), repeat=7))


@cache
def factors(n):
    assert isinstance(n, int) and n > 0
    ans = Counter()
    j = 2
    while j * j <= n:
        while n % j == 0:
            ans[j] += 1
            n //= j
        j += 1
    if n > 1:
        ans[n] += 1
    return ans


def addlog(expr, weight, num, den=1):
    if not weight:
        return
    for k, m in factors(num).items():
        expr[k] += weight * m
    for k, m in factors(den).items():
        expr[k] -= weight * m


@cache
def lowerlog(prime):
    # ln(prime) in units 10^-20. The tail at z<=1/3 after
    # exponents 1..49 is at most 2*(1/3)^51/(51*(1-1/9)).
    s = prime.bit_length() - 1

    def series(z):
        return 2 * sum(z**n / n for n in range(1, 51, 2))

    x = series(F(prime - (1 << s), prime + (1 << s))) + s * series(F(1, 3))
    assert s <= 50
    return x * 10**20 // 1


def value(expr):
    low = high = F(expr[0])
    for p, n in expr.items():
        if not (p and n):
            continue
        x = lowerlog(p)
        low += F(n * (x + (2 if n < 0 else 0)), 10**20)
        high += F(n * (x + (2 if n > 0 else 0)), 10**20)
    return low, high


def order(large, small):
    gap = large.copy()
    gap.subtract(small)
    assert value(gap)[0] >= 0


def b(x):
    if x == (3, 1, 1, 1, 1, 1, 1):
        return (0, 0, 0, 20)
    i = (sum(x) + prod(1 + c for c in x)) % 3
    return tuple((0, 5, 15)[(i + j) % 3] for j in range(3)) + (0,)


def physical():
    words = [
        (1,) * 7,
        (3, 1, 1, 1, 1, 1, 1),
        (1, 2, 1, 1, 1, 1, 1),
        (1, 2, 3, 2, 1, 2, 1),
        (2, 1, 2, 1, 2, 1, 2),
        (2, 1, 1, 2, 1, 2, 2),
        (1, 1, 2, 2, 1, 1, 2),
    ]
    prior = [400, 1, 2, 3, 4, 5, 6]
    Q = 11
    unit = sum(prior) * Q * d * 20

    def reply(i, s, r):
        y = 1 + (2 * i + 3 * s) % 10
        return [y, Q - y][r]

    def side(name, r, h):
        return int(name == 0 or name == 4 and (r + h) % 2)

    def oriented(a, pattern):
        return (
            tuple(c * t for c, t in zip(a, pattern)),
            tuple(c * (1 - t) for c, t in zip(a, pattern)),
        )

    all_b = {x: b(x) for x in uniform}
    assert all(min(y) >= 0 and sum(y) == 20 for y in all_b.values())
    Bsum = Counter()
    clipped_sum = Counter()
    for x, u in all_b.items():
        for r in range(2):
            label = tuple(1 - side(c, r, i) for i, c in enumerate(x))
            for s, likelihood in enumerate(u):
                Bsum[r, s, label] += likelihood
                clipped_sum[r, s, label] += min(10, likelihood)
    prior_x = Counter()
    for a, w in zip(words, prior):
        for pattern in product(range(2), repeat=7):
            prior_x[oriented(a, pattern)[0]] += w
    predicted = Counter()
    by_loss = defaultdict(Counter)
    total, psi, k, j, grouped, clipped, kept = [Counter() for _ in range(7)]
    positive_L = zero = 0
    Ltotal = F(0)
    for s, r in product(range(4), range(2)):
        weights = [w * reply(i, s, r) for i, w in enumerate(prior)]
        W = sum(weights)
        for orient in product(range(2), repeat=7):
            joint = Counter()
            for a, weight in zip(words, weights):
                x, e = oriented(a, orient)
                assert all(
                    side(t, r, h) != side(u, r, h) for h, (t, u) in enumerate(zip(x, e))
                )
                joint[x, e] += weight
                predicted[s, x] += weight
            base = Counter()
            for (x, e), weight in joint.items():
                base[x] += weight
            lik = {x: all_b[x][s] for x in base}
            mass = {(x, e): weight * lik[x] for (x, e), weight in joint.items()}
            T = sum(mass.values())
            if not T:
                zero += 1
            bsum = Bsum[r, s, orient]
            assert bsum >= sum(lik.values())
            # The sum over absent x contributes W*b/D even at T=0.
            bx = Counter({0: W * bsum / D - T})
            addlog(bx, T, N, d)
            perloss = Counter()
            for (x, e), m in mass.items():
                perloss[e] += m
                by_loss[s, r, e][x] += m
            for (x, e), m in mass.items():
                if m:
                    addlog(bx, m, m, perloss[e])
            total.update(bx)
            raw_sum = Counter()
            for cap in [20, 10]:
                hist = {
                    (x, e): weight * min(cap, lik[x])
                    for (x, e), weight in joint.items()
                }
                xi, ei = Counter(), Counter()
                for (x, e), m in hist.items():
                    xi[x] += m
                    ei[e] += m
                t = sum(hist.values())
                bcap = bsum if cap == 20 else clipped_sum[r, s, orient]
                bp = Counter({0: W * bcap / D - t})
                kl, mi = Counter(), Counter()
                for x, wx in base.items():
                    addlog(bp, xi[x], N * wx, d * W)
                    addlog(kl, xi[x], min(cap, lik[x]) * W, t)
                for (x, e), m in hist.items():
                    addlog(mi, m, m * t, xi[x] * ei[e])
                if cap == 20:
                    full = bp.copy()
                    psi.update(full)
                    k.update(kl)
                    j.update(mi)
                    raw_sum.update(full)
                    raw_sum.update(kl)
                    raw_sum.update(mi)
                    raw_sum.subtract(bx)
                    assert not any(raw_sum.values())
                    first, second, third = full, kl, mi
                else:
                    order(second, kl)
                    order(third, mi)
                    first.subtract(bp)
                    kept.update(first)
                    clipped.update(bp)
                    clipped.update(kl)
                    clipped.update(mi)
            # Compare grouped opposite-loss tests at a varying line minimum.
            for i in range(7):
                groups = defaultdict(Counter)
                for (x, e), m in mass.items():
                    if not m:
                        continue
                    line = x[:i] + x[i + 1 :]
                    name = min(
                        range(5), key=lambda t: all_b[line[:i] + (t,) + line[i:]][s]
                    )
                    if side(name, r, i) != side(x[i], r, i):
                        groups[line, name][int(e[i] == name)] += m
                for (line, name), pair in groups.items():
                    ref = sum(v for a, v in zip(words, weights) if name in (0, a[i]))
                    for actual, exp in [(pair[1], ref), (pair[0], W - ref)]:
                        addlog(grouped, actual, actual * W, exp * sum(pair.values()))
            near = Counter()
            for x, weight in base.items():
                for i in range(7):
                    for t in range(5):
                        if x[i] != t and side(x[i], r, i) == side(t, r, i):
                            near[x[:i] + (t,) + x[i + 1 :]] += weight
            charge = F(0)
            for x, neighbor in near.items():
                if 4 * neighbor <= 3 * W:
                    continue
                a = all_b[x][s]
                charge += (
                    max(0, sigma * D * neighbor / (7 * W) - rho)
                    * max(0, a * W - V * T / rho)
                    / D
                )
            if charge:
                positive_L += 1
                assert value(bx)[0] >= f * T + charge / eta
                Ltotal += charge
    assert (positive_L, zero) == (234, 266) and Ltotal > 0
    assert all(predicted[s, x] == Q * m for x, m in prior_x.items() for s in range(4))
    assert sum(sum(row.values()) for row in by_loss.values()) == unit
    direct = Counter()
    addlog(direct, unit, N, d)
    for row in by_loss.values():
        for m in row.values():
            addlog(direct, m, m, sum(row.values()))
    diff = direct.copy()
    diff.subtract(total)
    assert not any(diff.values())
    km = k.copy()
    km.update(j)
    order(Counter({x: 7 * y for x, y in km.items()}), grouped)
    both = kept.copy()
    both.update(clipped)
    order(direct, both)
    print("boxes", 4 * 2 * d, "null", zero, "positive transfer", positive_L)
    print(
        "deficit psi K J grouped clipped kept transfer in billionths",
        *(value(x)[0] * 10**9 // unit for x in [direct, psi, k, j]),
        value(grouped)[0] * 10**9 // (unit * 7),
        *(value(x)[0] * 10**9 // unit for x in [clipped, kept]),
        Ltotal * 10**9 // unit,
    )


if __name__ == "__main__":
    physical()
