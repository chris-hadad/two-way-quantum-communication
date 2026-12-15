"""Physical weak variation. Standard library only, one thread."""

from collections import defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def scalar_check():
    # ln(3/2) = 2 atanh(1/5). Bound the omitted powers geometrically.
    lo = sum(F(2, (2 * j + 1) * 5 ** (2 * j + 1)) for j in range(12))
    hi = lo + F(2 * 25, 25 * 5**25 * 24)
    assert F(40546510810, 10**11) < lo < hi < F(40546510811, 10**11)

    def upper(m, r):
        # r marked axes with u=1/36. Of those, l carry a large endpoint.
        q = F(13, 18) ** m * int(m == r) - 1
        for large_count in range(r + 1):
            h = m - r + large_count
            if not h:
                continue
            for i in range(m - r + 1):
                size = 3 * h - i
                weight = F(
                    comb(r, large_count) * comb(m - r, i) * 5**large_count,
                    36**r * 4 ** (m - r),
                )
                q += (
                    max((a * size - 1) ** 2 for a in (lo, hi))
                    * weight
                    / (1 - F(1, 2**h))
                )
        return q / 2

    for m in range(1, 8):
        q, r = max((upper(m, r), r) for r in range(m + 1))
        print(f"degree {m}, high vertices {r}, Q upper {float(q):.12f}")
        if m == 1:
            assert r == 1 and q < -F(1323851477, 10**10)
            assert q == F(5, 36) * ((3 * hi - 1) ** 2 - 1)
        else:
            assert q < -F(18, 100)
    tail = (F(13, 18) ** 8 - 1) / 2 + (24 * hi - 1) ** 2 / 256
    assert tail < -F(165, 1000) and (27 * hi - 1) ** 2 < 2 * (24 * hi - 1) ** 2
    print(f"tail Q upper {float(tail):.12f}")

    # Concentration on a single cut with positive contamination.
    q_fixed = ((9 * lo - 1) ** 2 / 7 - 1) / 54
    q_mixed = (1 - F(3, 100000)) * q_fixed - F(3, 200000)
    assert q_mixed > F(33, 10**6)
    print(f"unbalanced adverse Q lower {float(q_mixed):.12f}")


sites = tuple(range(5))
edges = tuple(combinations(sites, 2))


def crossing(c, a):
    return len(set(c) & set(a)) == 1


def weight(c, pair):
    # Equal mixture of the uniform design and the pair/triangle design.
    return D(1) / 20 + (
        D(1) / 5 if c == pair else D(1) / 10 if not set(c) & set(pair) else D(0)
    )


def physical(n):
    """Reconstruct from oriented edges. Use 1 or 2 flags only."""
    assert n in (1, 2)
    getcontext().prec = 48
    a = (D(3) / 2).ln()
    b = (D(8) / 9).ln()
    zero = D(0)
    base = n * D(6).ln() / 2
    f, h = tuple(map(D, (-2, -1, 0, 1, 2))), tuple(map(D, (0, 1, -1, 2, -2)))
    pairs = ((0, 1), (1, 3))
    axes = tuple(range(n))
    words = tuple(product(edges, repeat=n))
    m0 = {c: prod(weight(c[i], pairs[i]) for i in axes) for c in words}
    oriented = {
        w: [(x, tuple(sum(e) - y for e, y in zip(w, x))) for x in product(*w)]
        for w in words
    }
    g = {x: f[x[0]] * (1 + h[x[1]] if n == 2 else 1) for x in product(sites, repeat=n)}
    assert sum(g.values()) == 0
    price = {}
    for w, rows in oriented.items():
        price[w] = sum(
            n * b * g[x]
            + a / 2 * sum(g[x[:i] + (y,) + x[i + 1 :]] for i in axes for y in sites)
            for x, _ in rows
        ) / len(rows)
    blocks = {}
    p = defaultdict(D)
    q_early = q_late = zero
    for c, mass in m0.items():
        cross = tuple(w for w in words if all(crossing(c[i], w[i]) for i in axes))
        assert len(cross) == 6**n
        boxes = defaultdict(list)
        for w in cross:
            p[w] += mass / 6**n
            for x, e in oriented[w]:
                boxes[e].append((w, x))
        sizes = {e: D(len(box)).ln() for e, box in boxes.items()}
        means = {e: sum(g[x] for w, x in box) / len(box) for e, box in boxes.items()}

        def apply_P(u):
            avg = {e: sum(u[w] for w, x in box) / len(box) for e, box in boxes.items()}
            return {w: sum(avg[e] for x, e in oriented[w]) / 2**n for w in cross}

        v = {
            w: sum(g[x] * (sizes[e] - 1) + means[e] for x, e in oriented[w]) / 2**n
            - price[w]
            for w in cross
        }
        assert abs(sum(v.values())) < D("1e-41")
        # The polynomial below inverts I-P at 0, 1/4, 1/2.
        pv = apply_P(v)
        ppv = apply_P(pv)
        k = {w: v[w] + (2 * pv[w] + 8 * ppv[w]) / 3 for w in cross}
        pk = apply_P(k)
        assert max(abs(k[w] - pk[w] - v[w]) for w in cross) < D("1e-41")
        var = (
            sum((g[x] - means[e]) ** 2 for e, box in boxes.items() for w, x in box)
            / 12**n
        )
        q_early -= mass * var / 2
        q_late += mass * (sum(v[w] * k[w] for w in cross) / 6**n - var) / 2
        blocks[c] = (k, boxes)
    assert min(p.values()) > 0 and abs(sum(p.values()) - 1) < D("1e-42")

    def moments(y, designated):
        norm = sum(z * z for z in y) / 5
        u = (
            sum(weight(c, designated) * (sum(y[j] for j in c) / 12) ** 2 for c in edges)
            / norm
        )
        return norm, u

    nf, uf = moments(f, pairs[0])
    nh, uh = moments(h, pairs[1])

    def spectral(us, late):
        q = prod(26 * u for u in us) - 1
        if late:
            V = [{0: u, 2: D("0.25") - 9 * u, 3: D("0.25") - 4 * u} for u in us]
            for d in product((0, 2, 3), repeat=len(us)):
                if any(d):
                    q += (
                        (a * sum(d) - 1) ** 2
                        * prod(v[j] for v, j in zip(V, d))
                        / (1 - D(2) ** (d.count(0) - len(d)))
                    )
        return q / 2

    inverse = {
        c: {
            w: prod(1 if set(bi) & set(wi) else -2 for bi, wi in zip(c, w))
            for w in words
        }
        for c in words
    }

    def law(t, late):
        # Solve for the mass of each tilted crossing law in the original
        # preparation. The resulting q(c|w,s) is allocation[c,w] / p[w].
        m = m0
        if late:
            for _ in range(24):
                delta = defaultdict(D)
                for c, (k, boxes) in blocks.items():
                    for w, value in k.items():
                        delta[w] += m[c] * value / 6**n
                new = {
                    c: m0[c] - t * sum(inverse[c][w] * delta[w] for w in words)
                    for c in words
                }
                err = max(abs(new[c] - m[c]) for c in words)
                m = new
                if err < D("1e-40"):
                    break
            else:
                raise AssertionError("mass solver")
        assert min(m.values()) > 0
        marginal = defaultdict(D)
        score = total = zero
        for c, (k, boxes) in blocks.items():
            alloc = {w: m[c] * (1 + t * z if late else 1) / 6**n for w, z in k.items()}
            assert min(alloc.values()) > 0
            for w, z in alloc.items():
                marginal[w] += z
            for box in boxes.values():
                law_x = [alloc[w] * (1 + t * g[x]) / 2**n for w, x in box]
                s = sum(law_x)
                total += s
                score += s * s.ln() - sum(z * z.ln() for z in law_x)
        assert max(abs(p[w] - marginal[w]) for w in words) < D("1e-37")
        assert abs(total - 1) < D("1e-37")
        return score

    t = D("1e-6")
    for late, target in ((False, q_early), (True, q_late)):
        predicted = nf * spectral((uf,), late)
        if n == 2:
            predicted += nf * nh * spectral((uf, uh), late)
        assert abs(predicted - target) < D("1e-40")
        actual = ((law(t, late) + law(-t, late)) / 2 - base) / t**2
        print(
            f"n={n} {'late ' if late else 'early'} Q {target:.12f}, physical {actual:.12f}"
        )
        assert abs(actual - target) < D("1e-8")
    assert q_early < q_late < 0


if __name__ == "__main__":
    scalar_check()
    physical(1)
    physical(2)
