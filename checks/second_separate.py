"""Run with Python 3.10+ and assertions enabled. Standard library, one thread."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod

if not __debug__:
    raise SystemExit("Enable assertions.")

V = tuple(range(5))
f = (1, -1, 0, 0, 0)
P = tuple(combinations(V, 2))
cuts = tuple(a for a in P if not all(f[j] for j in a))
signs = (-1, 1)
c = F(121, 320)
scale = 10**82


def fg(a):
    return sum(f[j] for j in a)


def cross(a, small):
    return (a[0] in small) != (a[1] in small)


def support():
    # Coefficients of p(a) * 36(1+u) in ascending powers of u.
    qd = {
        a: (
            sum(2 for b in cuts if not fg(b) and cross(a, b)),
            sum(1 for b in cuts if fg(b) and cross(a, b)),
        )
        for a in P
    }
    assert Counter(qd.values()) == {(0, 6): 1, (4, 3): 6, (4, 4): 3}
    for a in P:
        orbit = [qd[tuple(sorted(g[j] for j in a))] for g in permutations(V)]
        assert tuple(map(sum, zip(*orbit))) == (432, 432)

    # Verify the Alice instrument on all 1000 words. Last two columns are
    # the coefficients of s*c*t (all Q) and -s*u**3 (all D).
    mass = defaultdict(lambda: [0] * 6)
    hist = Counter()
    for B in product(cuts, repeat=3):
        d, G = sum(bool(fg(b)) for b in B), prod(map(fg, B))
        for A in product(*(tuple(a for a in P if cross(a, b)) for b in B)):
            m = mass[A]
            m[d] += 2 ** (3 - d)
            if d == 0:
                m[4] += 8 * prod(map(fg, A))
            m[5] += G

        # Each row is one labeled, actual lost tuple e after the full
        # cut and survivor-side transcript. Group only after enumerating x.
        for sides in product((0, 1), repeat=3):
            X = [tuple(j for j in V if (j not in b) == r) for b, r in zip(B, sides)]
            E = [tuple(j for j in V if j not in z) for z in X]
            for e in product(*E):
                row = Counter()
                for x in product(*X):
                    fx = tuple(f[j] for j in x)
                    tilt = 0 if d else prod(f[j] + f[k] for j, k in zip(x, e))
                    row[fx, tilt] += 1
                hist[d, G, sum(sides), tuple(sorted(row.items()))] += 1
    assert len(mass) == 1000
    for A, m in mass.items():
        poly = [1]
        for a in A:
            q, w = qd[a]
            tmp = [0] * (len(poly) + 1)
            for i, p in enumerate(poly):
                tmp[i] += q * p
                tmp[i + 1] += w * p
            poly = tmp
        assert m[:4] == poly and m[4] == 64 * m[5] == 64 * prod(map(fg, A))
    assert sum(bool(m[5]) for m in mass.values()) == 216
    assert sum(hist.values()) == 729 * 125
    assert (
        sum(n * sum(k for _, k in row) for (_, _, _, row), n in hist.items())
        == 729 * 12**3
    )
    print("One-site orbit, 1000 words, 91125 loss rows, 1259712 cells OK")
    return hist


def log_bounds(n):
    z = F(n - 1, n + 1)
    v = 2 * sum(z**k / k for k in range(1, 320, 2))
    return v, v + 2 * z**321 / (321 * (1 - z * z))


L2, U2 = log_bounds(2)
L3, U3 = log_bounds(3)


def floors(h):
    return int(h * scale // 1)


def hbounds(x, order):
    # Outward rounding for (1+x) ln(1+x).
    assert abs(x) < F(1, 500)
    y = x + sum((-x) ** k / (k * (k - 1)) for k in range(2, order + 1))
    rem = abs(x) ** (order + 1) / (order * (order + 1) * (1 - abs(x)))
    return floors(y - rem), -floors(-y - rem)


def root(t):
    # Lower endpoint for t**(1/3).
    lo, hi = 0, scale
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if F(mid, scale) ** 3 <= t:
            lo = mid
        else:
            hi = mid
    assert F(lo, scale) ** 3 <= t < F(hi, scale) ** 3
    return F(lo, scale)


def rate(hist, u, bob, alice, fine=False):
    a, b = u.numerator, u.denominator
    t = u**3 / (64 * c)
    z = root(t) if fine else None
    if fine:
        assert bob == alice == 1
    reports = tuple(product(signs, repeat=3 if fine else 1))
    den = (6 * (a + b)) ** 3 * 12**3 * len(reports)
    # Coefficients for sum_x w_x ln(w_x) - N*(S/N) ln(S/N).
    entropy_loss = Counter()
    mass = count_large = F(0)
    for (d, G, r, row), mult in hist.items():
        n = 2 ** (3 - r) * 3**r
        for y in reports:
            s = prod(y)
            k = mult * (2 * b) ** (3 - d) * a**d * (1 - s * alice * G)
            if not k:
                continue
            total = F(0)
            for (fx, tilt), multiplicity in row:
                w = (
                    prod(1 + j * z * v for j, v in zip(y, fx))
                    if fine
                    else 1 + s * bob * t * prod(fx)
                ) * (1 + s * alice * c * t * tilt)
                assert w > 0
                entropy_loss[w - 1] += k * multiplicity
                total += multiplicity * w
            entropy_loss[total / n - 1] -= k * n
            mass += k * total
            count_large += k * total * r
    assert mass == den
    shift = count_large / den - F(3, 2)
    assert shift == alice * c * t * (z**3 if fine else bob * t) / (3 * (1 + u) ** 3)
    dl = dh = 0
    for x, k in entropy_loss.items():
        if k:
            lo, hi = hbounds(x, 18 if fine else 6)
            dl += min(k * lo, k * hi)
            dh += max(k * lo, k * hi)
    dl, dh = F(dl, scale * den), F(dh, scale * den)
    assert 0 <= dl <= dh
    # Natural units. The fine readout has |d H/dz| < 20 nats in this
    # whole bracket by the row derivative ln(S/w_i) and the weight bound.
    err = F(20, scale) if fine else 0
    gl, gh = sorted([shift * (L3 - U2), shift * (U3 - L2)])
    lo, hi = gl - dh - err, gh - dl + err
    if not fine:
        # Independent leading-order calculation from the side sizes.
        q = ((bob + alice * c) ** 2 + 6 * (alice * c) ** 2) / 54
        m = bob**2 * (F(5, 72) * u + F(25, 288) * u**2)
        d3 = bob**2 * u**3 * (F(5, 12) ** 3 - F(13, 72) ** 3) / 2
        leading_loss = (q + m + d3) * t**2 / (1 + u) ** 3
        assert leading_loss - 20 * t**3 <= dl <= dh <= leading_loss + 20 * t**3
        if alice * bob:
            assert (
                gl - leading_loss - 20 * t**3 > 0 or gh - leading_loss + 20 * t**3 < 0
            )
    bits = [x / y for x in (lo, hi) for y in (L2, U2)]
    assert max(bits) - min(bits) < F(1, 10**51)
    return min(bits), max(bits)


def show(pair):
    d = 10**49
    lo, hi = pair

    def fmt(a):
        return (
            ("-" if a < 0 else "") + str(abs(a) // d) + "." + str(abs(a) % d).zfill(49)
        )

    return "[" + fmt(lo * d // 1) + ", " + fmt(-(-hi * d // 1)) + "]"


if __name__ == "__main__":
    hist = support()
    print("Outward bounds for excess in bits per three flags")
    for u in (F(3, 5000), F(1, 1000)):
        print("u =", u)
        main = rate(hist, u, 1, 1)
        rev = rate(hist, u, -1, 1)
        assert rev == rate(hist, u, 1, -1)
        assert main == rate(hist, u, -1, -1)
        print("proposed", show(main))
        print("reverse", show(rev))
        print("fair Bob, same Alice", show(rate(hist, u, 0, 1)))
        print("same Bob, unchanged prior reply", show(rate(hist, u, 1, 0)))
        assert rate(hist, u, 0, 0) == (0, 0)
        print("both untilted [0, 0]")
        fine = rate(hist, u, 1, 1, True)
        print("fine reported", show(fine))
        print("fine charge", show((main[0] - fine[1], main[1] - fine[0])))
