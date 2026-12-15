"""Four-flag physical tests for dependence and subset accounting.

Integer masses through message generation and all fine-law comparisons.
Entropy and KL checks here are floating diagnostics.
"""

from collections import defaultdict
from itertools import product
from math import fsum, log, prod

from ten_change import check, edges, mark_table, units

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

C = log(2.5)
mark = mark_table()


def H(counts, total):
    return fsum(v * log(total / v) for v in counts.values()) / total


def close(x, y, label):
    if abs(x - y) > 2e-10:
        raise ArithmeticError((label, x, y))


def marginal(rows, fn):
    out = defaultdict(int)
    for x, e, a, s, r, m in rows:
        out[fn(x, e, a, s, r)] += m
    return out


def make(mode):
    prior = {}
    for a in product(range(10), repeat=4):
        i, j, k, fourth = a
        if mode == "parity":
            if mark[i][j] == mark[k][fourth]:
                prior[a] = 2 * prod(units[z] for z in a)
        elif mode == "block" and mark[i][j] and k == fourth:
            prior[a] = 2 * units[i] * units[j] * 1000
    check(sum(prior.values()) == 10**8, "prior")
    if mode == "parity":
        check(len(prior) == 38**2 + 62**2, "support")
        for i in (0, 2):
            table = defaultdict(int)
            for a, u in prior.items():
                table[a[i : i + 2]] += u
            check(
                all(
                    table[x, y] == 10000 * units[x] * units[y]
                    for x, y in product(range(10), repeat=2)
                ),
                "two-pair marginal",
            )
        costs = []
        for i in range(4):
            others = defaultdict(int)
            for a, u in prior.items():
                others[a[:i] + a[i + 1 :]] += u
            costs.append(
                fsum(
                    u * log(100 * u / (units[a[i]] * others[a[:i] + a[i + 1 :]]))
                    for a, u in prior.items()
                )
                / 10**8
            )
        check(min(costs[::2]) > 0.668279 and min(costs[1::2]) > 0.176442, "all others")
        print("conditional pair costs", *costs)
    rows = []
    for a, u in prior.items():
        for s in (0, 1):
            # The report chooses one bit of the binary site encoding as a cut.
            # Each slot gets the first available separating bit in a joint order.
            order = tuple((i + s + sum(a) % 2) % 3 for i in range(3))
            cuts = tuple(
                next(bit for bit in order if ((edges[h][0] ^ edges[h][1]) >> bit) & 1)
                for h in a
            )
            for x in product(*(edges[h] for h in a)):
                e = tuple(sum(edges[h]) - x[j] for j, h in enumerate(a))
                check(all(((x[i] ^ e[i]) >> cuts[i]) & 1 for i in range(4)), "cut")
                flag = not sum((i + 1) * v for i, v in enumerate(x)) % 5
                w = 3 if s == int(flag) else 1
                rows.append((x, e, a, s, cuts, u * w))
    total = sum(v[-1] for v in rows)
    check(total == 10**8 * 16 * 4 and len(rows) == 32 * len(prior), "normalization")
    return rows, total


def laws(rows, total, order, xi):
    sums = [0.0] * 4
    marked = {0, 2}
    for i in order:
        t = order.index(i)
        prev = order[:t]
        later = order[t + 1 :]
        pos = [p for p, x in enumerate(prev) if x in marked]

        def slot():
            return [0] * 20

        groups = defaultdict(slot)
        history = defaultdict(lambda: [0, 0])
        for x, e, a, s, r, m in rows:
            u = tuple(x[j] for j in prev)
            b = tuple(a[j] for j in later)
            key = (u, b, s)
            side = int(x[i] == edges[a[i]][1])
            groups[key][2 * a[i] + side] += m
            history[(key, a[i], tuple(a[j] for j in prev), r)][side] += m
        for (key, h, _, _), cnt in history.items():
            coarse = groups[key]
            check(
                cnt[0] * coarse[2 * h + 1] == cnt[1] * coarse[2 * h],
                "shared orientation",
            )
        del history
        display = defaultdict(slot)
        for (u, b, s), cnt in groups.items():
            other = groups[u, b, 1 - s]
            coarse = display[tuple(u[p] for p in pos), b, s]
            x0 = [0] * 5
            x1 = [0] * 5
            for n, v in enumerate(cnt):
                a = edges[n // 2][n % 2]
                x0[a] += v
                x1[a] += other[n]
                coarse[n] += v
            for n, v in enumerate(cnt):
                if v:
                    a = edges[n // 2][n % 2]
                    check(v * x1[a] == other[n] * x0[a], "S preserves companion")
                    sums[0] += v / total * log(40 * v / (units[n // 2] * x0[a]))
        for cnt in display.values():
            mass = sum(cnt)
            v = [0] * 5
            for j, n in enumerate(cnt):
                v[edges[j // 2][j % 2]] += n
            y = [cnt[2 * h] + cnt[2 * h + 1] for h in range(10)]
            yref = [
                units[h] * (v[x] + v[e]) for h, (x, e) in enumerate(edges)
            ]  # scale 40
            check(sum(yref) == 40 * mass, "projected reference")
            local = sum(z * log(40 * z / m) for z, m in zip(y, yref) if z)
            old = sum(
                z * log(100 * z / (40 * mass * w)) / 40
                for z, w in zip(yref, units)
                if z
            )
            new = sum(z * log(100 * z / (mass * w)) for z, w in zip(y, units) if z)
            site = sum(z * log(5 * z / mass) for z in v if z)
            sums[1] += local / total
            sums[2] += (old - new) / total
            sums[3] += ((site if i in marked else 0) - new) / total
    close(sums[0], xi, "reverse identity")
    check(-1e-10 <= sums[1] <= xi + 1e-10, "display projection")
    S = marginal(rows, lambda x, e, a, s, r: s)
    A = marginal(rows, lambda x, e, a, s, r: (s, a))
    U = marginal(rows, lambda x, e, a, s, r: (s, (x[0], x[2])))
    start = (
        fsum(
            v * log(v * 10**8 / (S[s] * prod(units[i] for i in a)))
            for (s, a), v in A.items()
        )
        / total
    )
    end = fsum(v * log(v * 25 / S[s]) for (s, x), v in U.items()) / total
    close(sums[3], end - start, "hybrid telescoping")
    print("order", order, "xi, projection, divergence price, net replacement", *sums)


def evaluate(mode):
    rows, n = make(mode)
    N = 4 if mode == "parity" else 2

    def ent(fn):
        return H(marginal(rows, fn), n)

    S = marginal(rows, lambda x, e, a, s, r: s)
    XS = marginal(rows, lambda x, e, a, s, r: (x[:N], s))
    AF = marginal(rows, lambda x, e, a, s, r: (a, s, r))
    residual = N * log(5) - ent(lambda x, e, a, s, r: x[:N])
    xi = log(2) - residual
    AoverS = (
        ent(lambda x, e, a, s, r: a[:N])
        + H(S, n)
        - ent(lambda x, e, a, s, r: (a[:N], s))
    )
    check(AoverS >= -1e-10, "nonnegative pair information")
    Y = ent(lambda x, e, a, s, r: (x[:N], e[:N], s, r)) - ent(
        lambda x, e, a, s, r: (e[:N], s, r)
    )
    T = ent(lambda x, e, a, s, r: (x[:N], a, s)) - ent(lambda x, e, a, s, r: (a, s))
    early = H(XS, n) - H(S, n)
    overlap = (
        ent(lambda x, e, a, s, r: (x[:N], a[:N], s))
        - ent(lambda x, e, a, s, r: (a[:N], s))
        - T
    )
    if mode == "parity":
        for order in ((0, 1, 2, 3), (2, 0, 3, 1)):
            laws(rows, n, order, xi)
    groups = defaultdict(list)
    for x, e, a, s, r, w in rows:
        groups[e, s, r].append((x, a, w))
    rows.clear()
    count = 0
    full = 0.0
    costs = defaultdict(lambda: [0.0] * (10 * N))
    joint = defaultdict(float)
    for (e, s, r), v in groups.items():
        t = sum(z[-1] for z in v)
        count += len(v) ** 2
        for x, a, w in v:
            c = costs[x[:N], s]
            for y, b, u in v:
                # Given x, b and the reports the cut identifies e and y.
                # This particular (x,b,F) therefore occurs on just this row.
                m = w * u / t
                for i in range(N):
                    c[10 * i + b[i]] += m
                if N == 4:
                    full += m / n * log(AF[b, s, r] / m)
                else:
                    joint[x[:N], b, s, r] += m
    if N != 4:
        full = H(joint, n) - H(AF, n)
    else:
        close(full, T + Y, "all-word resampling")
    J = early - full
    Q = Y + T - full
    delta = residual + AoverS + J
    check(Q >= -1e-10, "Q nonnegative")
    close(delta, N * C - Y + overlap + Q, "subset identity")
    projection = 0.0
    for key, c in costs.items():
        for i in range(N):
            vec = c[10 * i : 10 * i + 10]
            close(sum(vec) / XS[key], 1.0, "redraw normalization")
            projection += (
                fsum(v * log(v * 100 / (p * XS[key])) for v, p in zip(vec, units) if v)
                / n
            )
    check(projection <= delta + xi + 1e-10, "marginal divergence")
    print(mode, "mass", n, "rows", len(groups), "redraws", count)
    print(
        "r, xi, T, Y, Delta_N, P, Q, redraw projection",
        residual,
        xi,
        T,
        Y,
        delta,
        overlap,
        Q,
        projection,
    )


if __name__ == "__main__":
    evaluate("parity")
    evaluate("block")
