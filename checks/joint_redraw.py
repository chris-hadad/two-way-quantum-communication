"""Finite tests directly on five names, before class reduction.

Tests exercise probability identities, code normalization, conditional
orientation formulas, and negative controls. They do not prove the late price.
"""

from collections import defaultdict, Counter
from itertools import product, combinations
from math import fsum, log, exp

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


NAMES = tuple(range(5))
CLASSES = tuple(range(4))
PAIR = {
    (i, j): (1 / 15 if i < 2 else 1 / 30)
    for i, j in product(NAMES, repeat=2)
    if i != j and j >= 2
}
PAIR.update({(i, j): 1 / 15 for i in NAMES[2:] for j in NAMES[:2]})
P = {edge: 2 * p for edge, p in PAIR.items() if edge[0] < edge[1]}
K = tuple(
    tuple(k / 6 for k in row)
    for row in ((0, 2, 2, 2), (4, 0, 1, 1), (4, 1, 0, 1), (4, 1, 1, 0))
)
PI = (0.4, 0.2, 0.2, 0.2)
THETA = (1, 0.66870361, 0.50806140)
EPS, SLOPE, PRICE = 0.0036, 0.00989468, 0.0021488
TARGET = 5 * log(3) / 6
TOL = 2e-10
A, LAMBDA = 0.0315, 0.2


def xlogx(x):
    return x * log(x) if x else 0


def phi(s):
    return max(0, A + LAMBDA * log(s))


def kl(t, s):
    if s == 1:
        return 0 if t == 1 else float("inf")
    return xlogx(t) + xlogx(1 - t) - t * log(s) - (1 - t) * log(1 - s)


def hl(t, z, include_minority=True):
    b = exp(-A / LAMBDA)
    T = max(t, 1 - t)
    value = max(0, t * z - LAMBDA * kl(T, min(T, b)))
    if include_minority and t < (1 - b) / (2 - b):
        value = max(value, t * (z - A) + LAMBDA * (xlogx(1 - 2 * t) - 2 * xlogx(1 - t)))
    return value


def ll(t, z1, z2):
    T = max(t, 1 - t)

    def gain(c):
        return max(0, c * A + LAMBDA * (xlogx(T + c) - xlogx(T) - xlogx(1 + c)))

    return max(
        gain(1), t * z1 + gain(1 - t), (1 - t) * z2 + gain(t), t * z1 + (1 - t) * z2
    )


def price_checks():
    n = 0
    for i in range(101):
        t = i / 100
        T = max(t, 1 - t)
        for z in (0, A * 0.43, A):
            h, low_price = hl(t, z), ll(t, z, A * 0.27)
            for j in range(201):
                d = 0.5 + j / 400
                penalty = LAMBDA * kl(T, d)
                p = phi(d)
                check(t * max(0, z - p) - penalty, h, "le")
                check(
                    t * max(p, z) + (1 - t) * max(p, A * 0.27) - penalty,
                    low_price,
                    "le",
                )
                n += 2
    check(hl(0.01, A, False) + 1e-5, hl(0.01, A), "le")
    print(
        n, "scalar comparisons, omitted minority loss", hl(0.01, A) - hl(0.01, A, False)
    )


def check(a, b, kind="eq"):
    if not (abs(a - b) < TOL if kind == "eq" else a <= b + TOL):
        raise ArithmeticError((a, kind, b))


def cls(x):
    return max(0, x - 1)


def side(x, mask):
    return (mask >> x) & 1


def entropy(t):
    return -fsum(v * log(v) for v in t if v > 0)


def H(joint, *indices):
    marginal = Counter()
    for items, p in joint.items():
        marginal[tuple(items[j] for j in indices)] += p
    return entropy(marginal.values())


def report(x, law):
    if law == "flat":
        return [(0, 1)]
    if law == "name":
        return [(0 if x[0] == 0 else 1, 1)]
    if law == "coupled":
        return [((x[0] + 2 * x[1]) % 3, 1)]
    if law == "changing":
        a = (1 + sum((i + 2) * v for i, v in enumerate(x))) % 7
        b = (2 + x[0] * x[-1] + x[-1]) % 5
        return [(s, t / (a + b + 2)) for s, t in enumerate((a, b, 2)) if t]
    if law == "sparse":
        return [(0 if x[-1] in ((0, 1) if x[0] < 2 else (2, 3)) else 1, 1)]
    raise ValueError(law)


def replies(a, s):
    u = sum(3 * i + j for i, j in a) + s
    weights = (1 + u % 4, 1 + (3 * u + 2) % 5, 2 + u % 2)
    for nonce, weight in enumerate(weights):
        masks = []
        for i, j in a:
            if nonce < 2:
                mask = 1 << (i, j)[nonce]
            else:
                # A cut of size two or three. Selection varies with the word.
                mask = 1 << i
                other = [x for x in NAMES if x != i and x != j]
                mask |= 1 << other[(s + i + j) % 3]
                if u % 2:
                    mask |= 1 << other[(s + i + j + 1) % 3]
            check(side(i, mask) + side(j, mask), 1)
            masks.append(mask)
        yield (nonce, tuple(masks)), weight / sum(weights)


def words(n, law):
    joint = Counter()
    for edges in product(PAIR, repeat=n):
        x, e = zip(*edges)
        a = tuple(tuple(sorted(t)) for t in edges)
        p0 = 1
        for edge in edges:
            p0 *= PAIR[edge]
        for s, ps in report(x, law):
            for r, pr in replies(a, s):
                d = tuple(side(i, mask) for i, mask in zip(x, r[1]))
                joint[x, e, a, s, r, d] += p0 * ps * pr
    check(fsum(joint.values()), 1)
    return joint


def code(u, B):
    if 0 not in B:
        return 1 / len(B)
    count = len(B) - 1
    return THETA[count] if u == 0 else (1 - THETA[count]) / count


def prediction(x, e, mask, w):
    u, v = cls(x), cls(e)
    if side(x, mask) == side(e, mask) or u == v or w[x] == 0:
        return 0
    # Even a null high class gets a representative for predicting low names.
    mix = w[:2] if sum(w[:2]) else (0.5, 0.5)
    lg = 0
    for high, prob in enumerate(mix):
        B = {u}
        for j, name in enumerate((high, 2, 3, 4)):
            if j != v and side(name, mask) == side(x, mask):
                B.add(j)
        lg += prob * log(code(u, B))
    return w[x] * exp(lg)


def tf_bf(f):
    tval, bval = 0, 0
    for u, v in combinations(CLASSES, 2):
        a, b = f[u] * K[u][v], f[v] * K[v][u]
        if not a + b:
            continue
        tval += (a + b) * entropy((a / (a + b), b / (a + b)))
        other = sorted(set(CLASSES) - {u, v})
        costs = []
        for placement in product((0, 1), repeat=2):
            U = {u} | {k for k, j in zip(other, placement) if j}
            V = set(CLASSES) - U
            costs.append(-a * log(code(u, U)) - b * log(code(v, V)))
        bval += max(costs)
    return tval, bval


def redraw(n, joint):
    rows, reference = defaultdict(Counter), Counter()
    directions = defaultdict(Counter)
    q = defaultdict(Counter)
    for (x, e, a, s, r, d), p in joint.items():
        rows[e, s, r][x] += p
        reference[a, s, r, d] += p
        for i in range(n):
            directions[s, r, d[:i]][d[i]] += p
            q[s, x[:i]][cls(x[i])] += p
    red, observed = Counter(), Counter()
    exchanged, restricted = 0, 0
    for (e, s, r), row in rows.items():
        mass = fsum(row.values())
        for w, pw in row.items():
            ap = tuple(tuple(sorted(edge)) for edge in zip(e, w))
            dw = tuple(side(k, mask) for k, mask in zip(w, r[1]))
            for x, px in row.items():
                d = tuple(side(k, mask) for k, mask in zip(x, r[1]))
                check(float(d == dw), 1)
                p = px * pw / mass
                red[x, ap, s, r] += p
                observed[ap, s, r, d] += p
                for i in range(n):
                    dd = directions[s, r, d[:i]]
                    val = phi(max(dd.values()) / fsum(dd.values()))
                    diff = p * val * ((min(x[i], e[i]) >= 2) - (ap[i][0] >= 2))
                    exchanged += diff
                    pri = q[s, x[:i]]
                    if pri[0] / fsum(pri.values()) > 0.4:
                        restricted += diff
    check(exchanged, 0)
    for key in reference.keys() | observed.keys():
        check(reference[key], observed[key])
    j = H(red, 0, 2) + H(red, 1, 2, 3) - H(red, 2) - H(red, 0, 1, 2, 3)
    div = 0
    for i in range(n):
        by_xs = defaultdict(Counter)
        for (x, ap, s, r), p in red.items():
            by_xs[x, s][ap[i]] += p
        for row in by_xs.values():
            total = fsum(row.values())
            div += fsum(p * log(p / (total * P[a])) for a, p in row.items())
    return j, div, restricted


def site(i, joint):
    q, post, blind, ori, direction = (defaultdict(Counter) for _ in range(5))
    for (x, e, a, s, r, d), p in joint.items():
        z = s, x[:i]
        q[z][x[i]] += p
        future = a[i + 1 :]
        reps = (a[i][0],) if a[i][0] < 2 else (0, 1)
        for h in reps:
            post[z, future, h][cls(x[i])] += p / len(reps)
        blind[z, future][cls(x[i])] += p
        ori[z, a][x[i]] += p
        direction[s, r, d[:i]][d[i]] += p
    tval, bval = Counter(), Counter()
    for (z, future, h), row in post.items():
        weight = fsum(row.values())
        t, b = tf_bf([row[u] / weight for u in CLASSES])
        tval[z] += weight * t
        bval[z] += weight * b
    blind_cost = 0
    for row in blind.values():
        weight = fsum(row.values())
        blind_cost += weight * tf_bf([row[u] / weight for u in CLASSES])[0]
    w, upper = {}, 0
    for z, row in q.items():
        tot = fsum(row.values())
        qh = row[0] + row[1]
        w[z] = tuple((row[x] / qh if qh else 0) for x in (0, 1)) + (1, 1, 1)
        m = qh * entropy(w[z][:2])
        qclass = [qh, row[2], row[3], row[4]]
        val = (
            (1 + EPS) * bval[z]
            + EPS * m
            + tval[z]
            + sum(p * log(pi) for p, pi in zip(qclass, PI))
            + SLOPE * (qh - 0.4 * tot)
        )
        check(val, tot * (EPS * TARGET - PRICE), "le")
        upper += m + bval[z]
    pred, tor, side_loss = 0, 0, 0
    for (x, e, a, s, r, d), p in joint.items():
        z = s, x[:i]
        mask = r[1][i]
        row = [prediction(k, e[i], mask, w[z]) for k in NAMES]
        check(fsum(row), 1, "le")
        pred -= p * log(row[x[i]])
        true = ori[z, a][x[i]] / fsum(ori[z, a].values())
        coarse = direction[s, r, d[:i]]
        coarse = coarse[d[i]] / fsum(coarse.values())
        tor -= p * log(true)
        side_loss += p * log(true / coarse)
    check(pred, upper, "le")
    check(tor, fsum(tval.values()))
    return tor, side_loss, pred, blind_cost - tor


def test(n, law):
    joint = words(n, law)
    hs = H(joint, 3)
    hxs = H(joint, 0, 3) - hs
    t = H(joint, 0, 2, 3) - H(joint, 2, 3)
    y = H(joint, 0, 1, 3, 4) - H(joint, 1, 3, 4)
    a0 = H(joint, 2) + hs - H(joint, 2, 3)
    side_loss = (
        H(joint, 5, 3, 4) + H(joint, 2, 3, 4) - H(joint, 3, 4) - H(joint, 5, 2, 3, 4)
    )
    j, div, restricted = redraw(n, joint)
    check(hxs, t + y + j)
    check(n * log(2.5) - y, a0 + j)
    check(side_loss, j, "le")
    check(div, a0 + j, "le")
    tseq, lseq, pred, blind = (
        fsum(row) for row in zip(*(site(i, joint) for i in range(n)))
    )
    check(t, tseq)
    check(side_loss, lseq)
    check(y, pred, "le")
    erased = 0
    for bits in product((0, 1), repeat=n):
        k = sum(bits)
        seen = Counter()
        for (x, e, a, s, r, d), p in joint.items():
            seen[s, tuple(x[i] for i, b in enumerate(bits) if b)] += p
        erased += 0.095**k * 0.905 ** (n - k) * (hs + H(seen, 1) - H(seen, 0, 1))
    check(erased, a0, "le")
    print(
        f"{law:9} n={n} Y/n={y / n:.7f} J={j:.7f} L={side_loss:.7f} "
        f"KLsum={div:.7f} erasureSlack={a0 - erased:.7f} omittedNameBias={blind:.7f} "
        f"restrictedExchange={restricted:.4g}"
    )
    return blind


if __name__ == "__main__":
    check(fsum(PAIR.values()), 1)
    check(fsum(P.values()), 1)
    price_checks()
    test(1, "flat")
    check(0.01, test(1, "name"), "le")
    for law in ("coupled", "changing", "sparse"):
        test(2, law)
