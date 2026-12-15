"""All strengths through 10^-4. Exact per-word checks for every balanced cut."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb

from marked_gain import EDGES, FIT, L, ORIENT, SCALE, T, log_int, u, words

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

RADIUS = Q(1, 10000)
ALPHAS = Q(40546510, 10**8), Q(40546511, 10**8)
A = Q(485, 10**7)
PRICE = (A, -Q(117, 10000), -Q(22, 1000), -Q(2911, 100000))
COST = tuple(A - y for y in PRICE)
MAX_OTHER = Q(151, 10**8)


def hard_cost(word, rows, sign):
    """A separate finite check on the disclosed, stronger product."""
    n = 10000
    den = 10**24
    y = [
        round(den * sum(a * (sign * RADIUS) ** i for i, a in enumerate(col)))
        for col in zip(*word)
    ]
    assert min(y) > 0
    totals = [0] * 125
    for a, row in zip(y, rows):
        for e, g, d in row:
            totals[e] += a * (n + sign * g)
    worst = -SCALE
    for a, row in zip(y, rows):
        excess = sum(
            (n + sign * g) * (log_int(totals[e]) - log_int(a * (n + sign * g)))
            for e, g, d in row
        )
        v = sum(g for e, g, d in row)
        excess -= 12 * n * log_int(6) + 3 * sign * v * (log_int(8) - log_int(9))
        excess = Q(excess, 8 * n) - Q(6 * sign * v * SCALE, n**2)
        worst = max(worst, excess + 10**7)
    return worst / SCALE


def certify(c, alpha, hard_sign=0):
    # Map every crossing word and orientation to its loss row.
    idx = {x: i for i, x in enumerate(ORIENT)}
    rows = []
    width = [0] * 125
    for a in words(c):
        row = []
        for x in product(*a):
            e = tuple(i + j - k for (i, j), k in zip(a, x))
            d = sum(2 if j in small else 3 for j, small in zip(x, c))
            row.append((idx[e], u(x), d))
            width[idx[e]] += 1
        rows.append(row)
    assert len(rows) == 216 and min(width) == 8 and max(width) == 27

    def forward(v, power=0):
        out = [Q()] * 125
        for y, row in zip(v, rows):
            for e, g, d in row:
                out[e] += y * g**power
        return [y / n for y, n in zip(out, width)]

    def back(v, power=0):
        return [sum(v[e] * g**power for e, g, d in row) / 8 for row in rows]

    def correction(v):
        avg = sum(v) / 216
        t = [y - avg for y in v]
        out = t[:]
        for n in (22, 8, 64):
            t = back(forward(t))
            out = [a + Q(n, 21) * b for a, b in zip(out, t)]
        assert sum(out) == 0
        return out, avg

    means = [Q(sum(g for e, g, d in row), 8) for row in rows]
    word = [[Q(1)] * 216]
    loss = [[Q(1)] * 125]
    log_word = [[Q()] * 216]
    log_loss = [[Q()] * 125]
    price = []
    for k in range(1, 4):
        word.append([Q()] * 216)
        loss.append(forward(word[k - 1], 1))
        for seq, logs in ((word, log_word), (loss, log_loss)):
            logs.append(
                [
                    a - sum(i * logs[i][j] * seq[k - i][j] for i in range(1, k)) / Q(k)
                    for j, a in enumerate(seq[k])
                ]
            )
        v = back(log_loss[k])
        vg = back(log_loss[k - 1], 1)
        costs = []
        for j, row in enumerate(rows):
            gk = Q(sum(g**k for e, g, d in row), 8)
            r = v[j] - log_word[k][j] - Q((-1) ** (k - 1), k) * gk
            if k == 1:
                r += alpha * Q(sum(g * d for e, g, d in row), 8)
            else:
                r += (
                    vg[j]
                    - means[j] * log_word[k - 1][j]
                    - Q((-1) ** (k - 2), k - 1) * gk
                )
                if k == 2:
                    r -= 48 * hard_sign * means[j]
            costs.append(r)
        h, avg = correction(costs)
        p = forward(h)
        assert all(a + b - z == avg for a, b, z in zip(costs, back(p), h))
        for t, inc in ((word, h), (log_word, h), (loss, p), (log_loss, p)):
            t[k] = [x + y for x, y in zip(t[k], inc)]
        price.append(avg)
    if hard_sign:
        return hard_cost(word, rows, hard_sign)
    loss.append(forward(word[3], 1))
    for column in word + loss + log_word + log_loss:
        assert max(map(abs, column)) <= 1
    assert price[0] == 0
    r = c.count((0, 4))
    bound = price[1] + abs(price[2]) * RADIUS + 25 * RADIUS**2
    assert bound < PRICE[r]
    return bound


def hidden_loss(cost):
    return A - (1 - MAX_OTHER) * cost + 4 * MAX_OTHER / (1 - RADIUS**2)


def expected(d):
    return sum(COST[r] * comb(3, r) * d**r * (1 - d) ** (3 - r) for r in range(4))


def main():
    # ln(3/2) = 2 atanh(1/5).
    lower = sum(Q(2, i * 5**i) for i in range(1, 19, 2))
    assert ALPHAS[0] < lower < lower + Q(50, 24 * 19 * 5**19) < ALPHAS[1]
    assert RADIUS / (1 - RADIUS) < Q(1, 1000)
    assert Q(4 + 2 + 6 + 12, 4) / Q(999, 1000) < 7
    assert 3 * 7 * (1 + RADIUS) + 3 < 25
    # Even an unbalanced cut meets the price with three split axes.
    assert -ALPHAS[0] / 2 + 6 * RADIUS < PRICE[3] * RADIUS**2
    assert -ALPHAS[0] / 2 + 6 * RADIUS + 6 * RADIUS**2 < -Q(18, 10**14)
    counts = Counter(
        tuple(sorted(sum(j < 2 for j in ci) for ci in c))
        for c in product(EDGES, repeat=3)
    )
    reps = ((3, 4), (0, 4), (0, 1))
    for shape in combinations_with_replacement(range(3), 3):
        c = tuple(reps[i] for i in shape)
        bound = max(certify(c, alpha) for alpha in ALPHAS)
        hard = max(certify(c, Q(405465108108164, 10**15), s) for s in (-1, 1))
        assert hard < -Q(18, 10**14)
        print(shape, counts.pop(shape), "upper coefficient", f"{float(bound):.12g}")
    assert not counts
    d = Q(1, 100)
    assert list(COST) == sorted(COST)
    assert all(q >= Q(97, 10000) * r for r, q in enumerate(COST))
    assert hidden_loss(Q(47, 10000) * COST[1]) < 0
    assert hidden_loss(expected(Q(16, 10000))) < 0
    assert hidden_loss(Q(97, 10000) * 3 * Q(19, 10000)) < 0
    for tau, xi in (*FIT, (int(T * L), 0)):
        t = Q(tau + 9 * xi, L)
        assert 0 < t <= RADIUS and 0 <= Q(9 * xi, tau + 9 * xi) <= MAX_OTHER
        upper = hidden_loss(expected(d)) * t**2
        print("Independent d=.01 excess, nats, upper", float(upper))
        assert upper < -Q(61, 10**14)
        assert hidden_loss(Q(97, 10000) * 3 * d) * t**2 < -Q(48, 10**14)
    # Coarse omission mixture at every d in [0,.1].
    for d in (Q(0), Q(1, 10)):
        weights = (Q(3, 5) - 3 * d, 6 * d, Q(2, 5) - 3 * d)
        assert min(weights) >= 0 and sum(weights) == 1
        assert weights[1] / 6 == d and weights[1] + 2 * weights[2] == Q(4, 5)


if __name__ == "__main__":
    main()
