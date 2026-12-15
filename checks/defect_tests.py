"""Small five-name experiments for the extension, including negative controls."""

from collections import Counter, defaultdict, namedtuple
from itertools import combinations, product
from math import fsum, log

from joint_redraw import K, PI, check, cls, entropy, replies, report
from prefix_slack import LINES, RHO

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


rho = float(RHO)
lines = [(float(a), float(b)) for a, b in LINES]
edges = tuple(combinations(range(4), 2))
prior = {b: (4 if b[0] == 0 else 1) / 15 for b in edges}
Item = namedtuple("Item", "a m b u v x e s r")


def slack(mass):
    return max(a - b * mass for a, b in lines)


def distribution(mode):
    joint = Counter()
    for b in product(edges, repeat=2):
        for z in (0, 1):
            bad = ((0, 1), (3, 4))[z]
            high = z
            weight = prior[b[0]] * prior[b[1]] / 2
            if mode == "pairwise":
                high ^= b[0][0] == 0
            if mode == "dependent":
                weight *= (4 if b[0] == b[1] else 1) * (3 if z == (b[0][0] == 0) else 1)
            n = [high, high]
            if mode == "completion":
                # Changes only names at unused entries, after the pairs are fixed.
                for i in range(2):
                    if b[i][0]:
                        n[i] = (sum(b[1 - i]) + b[i][1]) % 2
            a = tuple(
                tuple(n[i] if j == 0 else j + 1 for j in edge)
                for i, edge in enumerate(b)
            ) + (bad,)
            m = tuple(n), bad
            for orient in product((0, 1), repeat=3):
                x = tuple(edge[o] for edge, o in zip(a, orient))
                e = tuple(edge[1 - o] for edge, o in zip(a, orient))
                u = tuple(map(cls, x[:2]))
                v = tuple(map(cls, e[:2]))
                for s, ps in report(x, "changing"):
                    for r, pr in replies(a, s):
                        joint[Item(a, m, b, u, v, x, e, s, r)] += weight * ps * pr / 8
    total = fsum(joint.values())
    return [(w, p / total) for w, p in joint.items()]


def h(joint, key):
    marginal = Counter()
    for w, p in joint:
        marginal[key(w)] += p
    return entropy(marginal.values())


def kl(row, base):
    return fsum(p * log(p / base[i]) for i, p in row.items() if p)


def rows(joint, key, event):
    part = defaultdict(Counter)
    for w, p in joint:
        part[key(w)][event(w)] += p
    for k, row in part.items():
        mass = fsum(row.values())
        yield k, mass, Counter({a: p / mass for a, p in row.items()})


def hybrid(joint, order, xi, initial):
    # In the hybrid order, each step has a random retained part of its past.
    change = mismatch = pay = final = early = fine = chain = 0
    for k, i in enumerate(order):
        before, after = order[:k], order[k + 1 :]

        def full_key(w):
            return (
                w.u[i],
                w.s,
                w.m,
                tuple(w.u[j] for j in before),
                tuple(w.b[j] for j in after),
            )

        for key, mass, row in rows(joint, full_key, lambda w: w.v[i]):
            chain += mass * kl(row, K[key[0]])
        for bits in product((0, 1), repeat=k):
            prob = rho ** sum(bits) * (1 - rho) ** (k - sum(bits))
            kept = [j for j, b in zip(before, bits) if b]
            skipped = [j for j, b in zip(before, bits) if not b]

            def revealed(w):
                return w.s, w.m, tuple(w.u[j] for j in kept)

            def partial(w):
                return revealed(w), tuple(w.b[j] for j in after)

            def refined(w):
                return partial(w), tuple(w.b[j] for j in skipped)

            # v and y are measured under the identical hybrid conditioning.
            for _, mass, law in rows(joint, partial, lambda w: (w.u[i], w.b[i])):
                v, y, mv = Counter(), Counter(), Counter()
                for (u, b), p in law.items():
                    v[u] += p
                    y[b] += p
                for u, t in v.items():
                    for other, c in enumerate(K[u]):
                        if c:
                            mv[tuple(sorted((u, other)))] += t * c
                change += prob * mass * (rho * kl(v, PI) - kl(y, prior))
                mismatch += prob * mass * kl(y, mv)
                pay += prob * mass * rho * slack(v[0])
                check(rho * kl(v, PI) - kl(mv, prior), rho * slack(v[0]), "le")
            for _, mass, f in rows(joint, refined, lambda w: w.u[i]):
                fine += prob * mass * rho * slack(f[0])
            for _, mass, q in rows(joint, revealed, lambda w: w.u[i]):
                final += prob * mass * rho * kl(q, PI)
            for _, mass, q in rows(
                joint, lambda w: (w.s, tuple(w.x[j] for j in kept)), lambda w: w.u[i]
            ):
                early += prob * mass * rho * kl(q, PI)
    check(chain, xi)
    check(mismatch, xi, "le")
    check(initial + change, final)
    check(early, final, "le")
    check(pay, fine, "le")
    return mismatch, fine - pay


def test(mode):
    joint = distribution(mode)
    h_m = h(joint, lambda w: w.m)
    h_b = h(joint, lambda w: w.b)
    h_bm = h(joint, lambda w: (w.b, w.m))
    omega = h_m - h_bm - fsum(p * sum(log(prior[x]) for x in w.b) for w, p in joint)
    du = (
        h_m
        - h(joint, lambda w: (w.u, w.m))
        - fsum(p * sum(log(PI[x]) for x in w.u) for w, p in joint)
    )
    xi = omega - du
    h_ms = h(joint, lambda w: (w.m, w.s))
    ibs = h_bm + h_ms - h_m - h(joint, lambda w: (w.b, w.m, w.s))
    h_s = h(joint, lambda w: w.s)
    a0 = h(joint, lambda w: w.a) + h_s - h(joint, lambda w: (w.a, w.s))
    check(ibs, a0, "le")
    check(
        a0, h(joint, lambda w: (w.a, w.m)) + h_s - h(joint, lambda w: (w.a, w.m, w.s))
    )
    y, t, info = 0, 0, 0
    for i in range(3):
        yi = h(joint, lambda w: (w.x[: i + 1], w.e, w.s, w.r)) - h(
            joint, lambda w: (w.x[:i], w.e, w.s, w.r)
        )
        ti = h(joint, lambda w: (w.x[: i + 1], w.a, w.s)) - h(
            joint, lambda w: (w.x[:i], w.a, w.s)
        )
        hi = h(joint, lambda w: (w.x[: i + 1], w.s)) - h(
            joint, lambda w: (w.x[:i], w.s)
        )
        check(yi + ti, hi, "le")
        y += yi
        t += ti
        info += hi - yi - ti
    check(yi, log(2.5), "le")
    check(3 * log(2.5) - y, 3 * log(5) - h(joint, lambda w: w.x) + a0 + info)
    mismatch, extra = hybrid(joint, (0, 1), xi, omega + ibs)
    hybrid(joint, (1, 0), xi, omega + ibs)
    print(
        f"{mode:12} Omega={omega:.8f} xi={xi:.8f} hybridKL={mismatch:.8f} "
        f"extraSlack={extra:.8f} Y={y:.8f} T={t:.8f}"
    )
    if mode == "coupled":
        check(omega, 0)
    if mode == "completion":
        check(0.01, omega, "le")
    if mode == "pairwise":
        for j in (0, 1):
            check(h_b + h(joint, lambda w: w.m[j]), h(joint, lambda w: (w.b, w.m[j])))
        check(omega, entropy((0.8, 0.2)))
    return y, t, a0


if __name__ == "__main__":
    base = test("coupled")
    alternate = test("completion")
    for x, y in zip(base, alternate):
        check(x, y)
    test("pairwise")
    test("dependent")
