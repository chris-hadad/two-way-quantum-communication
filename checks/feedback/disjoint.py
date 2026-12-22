"""Row tests for two uniform crossings with disjoint small sides on each axis.

Run python3 -IBS disjoint.py. See damping/disjoint-rows.md for the reduction,
the exact equality cases and the error bounds. Floats only propose anchors.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import isqrt, log as flog
import sys

if (
    not __debug__
    or sys.argv[1:]
    or sys.implementation.name != "cpython"
    or sys.version_info < (3, 12)
):
    raise SystemExit("Use CPython 3.12+ with assertions and no arguments")

S = 10**28
safe = F(1, 10**10)


@cache
def log_unit(x):
    """Floor the 40 odd terms through degree 79. Loss below 41 scaled units."""
    assert 1 <= x <= 2
    u = (x - 1) / (x + 1)
    a, b = u.numerator, u.denominator
    return sum(2 * S * a**j // (j * b**j) for j in range(1, 80, 2))


def log(x):
    x = F(x)
    assert x > 0
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x >= 2:
        x /= 2
        k += 1
    assert abs(k) <= 24
    return F(log_unit(x) + k * log_unit(F(2)), S)


def root(x):
    assert isinstance(x, (int, F)) and F(9, 1000) < x <= 4
    return F(isqrt(int(x * S * S)), S)


alpha, L, log2 = log(F(3, 2)), log(3), log(2)
C, T = 2 * alpha, L + alpha
x, w, w1, r, lam, delta = [F(j, 1000) for j in (533, 302, 274, 700, 86, 150)]
K = C - r / 4
c = K - x
D = 2 * L - r
stats = Counter()
margins = []


def pair(a, b, x):
    return [[a, x], [x, b]]


def triple(a, b, c, x, y, z=0):
    return [[a, x, y], [x, b, z], [y, z, c]]


def central(a, b, d, i, g, h, w):
    return [[a, g, h, r / 2], [g, b, w, 0], [h, w, d, 0], [r / 2, 0, 0, i]]


def sub(B, ids):
    return [[B[i][j] for j in ids] for i in ids]


def positive(J):
    # Exact Schur complements.
    while J:
        if J[0][0] <= 0:
            return False
        J = [[x - h[0] * y / J[0][0] for x, y in zip(h[1:], J[0][1:])] for h in J[1:]]
    return True


def propose(B):
    """Damped Newton for g = 0 starting at ones. Return a rational trial point."""
    A = [list(map(float, row)) for row in B]
    n = len(A)
    y = [1.0] * n

    def system(y):
        out = []
        for i, row in enumerate(A):
            line = row.copy()
            line[i] += 2 + 2 * flog(y[i])
            line.append(2 * y[i])
            for j, previous in enumerate(out):
                a = line[j] / previous[j]
                line = [b - a * c for b, c in zip(line, previous)]
            if line[i] < 1e-7:
                return None
            out.append(line)
        for i in reversed(range(n)):
            row = out[i]
            row[-1] = (
                row[-1] - sum(row[j] * out[j][-1] for j in range(i + 1, n))
            ) / row[i]
        return [row[-1] for row in out]

    for _ in range(18):
        t = system(y)
        if t is None or max(abs(a - b) for a, b in zip(y, t)) < 1e-8:
            break
        for _ in range(24):
            if min(t) > 0.01 and system(t) is not None:
                break
            t = [(a + b) / 2 for a, b in zip(y, t)]
        else:
            break
        y = t
    return [F(min(10**7, round(z * 10**7) + 10), 10**7) for z in y]


@cache
def check_cached(key, exact):
    # For an exact stationary vector, use the given normalized squares in J.
    # In that case g and f below are consistency checks of algebraic identities.
    B = list(map(list, key))
    if exact:
        sq = [F(z, sum(exact)) for z in exact]
        y = list(map(root, sq))
    else:
        y = propose(B)
        sq = [z * z for z in y]
    if not all(F(1, 100) < a <= 1 for a in y):
        return False
    J = [
        [x + ((2 + log(sq[i])) if i == j else 0) for j, x in enumerate(row)]
        for i, row in enumerate(B)
    ]
    if not positive(
        [[x - safe * (i == j) for j, x in enumerate(row)] for i, row in enumerate(J)]
    ):
        return False
    g = [sum(x * z for x, z in zip(row, y)) - 2 * y[i] for i, row in enumerate(J)]
    f = sum((x - z) * z for x, z in zip(g, y))
    if exact:
        assert max(map(abs, g)) < safe and abs(1 + f) < safe
        stats["exact"] += 1
        return True
    margin = 1 + f - 2 * sum(max(gi * yi, gi * (yi - 1)) for gi, yi in zip(g, y)) - safe
    if margin <= 0:
        return False
    margins.append(margin)
    return True


def check(name, B, exact=None, skip=(), strict=True):
    """Test all nonsingleton supports, apart from stated analytic reductions."""
    assert all(isinstance(v, (int, F)) and 0 <= v < 100 for row in B for v in row)
    assert B == list(map(list, zip(*B)))
    for n in range(2, len(B) + 1):
        for ids in combinations(range(len(B)), n):
            if ids == (0, 3) and len(B) == 4:
                assert B[3][3] >= D and B[0][3] == r / 2
                continue  # First and last alone follow from the cone test.
            if ids in skip:
                continue
            M = sub(B, ids)
            weights = (exact or {}).get(ids, ())
            if not check_cached(tuple(map(tuple, M)), weights):
                if strict:
                    raise AssertionError(
                        (name, ids, [list(map(float, row)) for row in M])
                    )
                return False
    stats[name] += 1
    return True


def transfer(a):
    return pair(alpha - a / 2, L - a, a * root(F(1, 2)))


def fixed():
    """Shared estimates, the receiver and the cone for two equal middle cells."""
    assert F(1, 2) < K - lam < K < K * K / (K - lam) < C - F(64, 1000) - safe
    assert (
        r > log2 + safe
        and T - x - w1 > alpha + safe
        and T - x - log2 > F(255, 1000) + safe
    )
    assert D > L + safe
    check("Z", transfer(K * K / (K - lam)), {(0, 1): (2, 1)})
    # Receiver, one middle cell.
    check("receiver", triple(0, T - K - w1, D, x * root(F(1, 2)) + c, r / 2))
    # Equal middle cells, both components, restricted to h >= p/10.
    check(
        "both", triple(0, T - K - log2, D, K, r / 2), {(0, 1, 2): (4, 4, 1)}, ((1, 2),)
    )
    p = F(1, 101)
    edge = (
        (1 - p) * (T - K - log2)
        + 2 * K * root(p * (1 - p))
        + p * log(p)
        + (1 - p) * log(1 - p)
    )
    check("boundary", pair(edge, D, root(p) * r / 2))
    assert -log(F(31, 40)) + safe < F(255, 1000) and -log(F(9, 40)) + safe < D
    assert log(101) > 1 + safe
    assert (1 + log(101) + F(255, 1000)) / 10 < 2 * (x - F(82, 1000)) - safe
    # gamma(z) = delta/(1+sqrt(1-delta*z*z/x)).
    gam = F(82, 1000)
    assert (x - gam) ** 2 < x * (x - delta)
    assert lam > gam * gam * (1 / x + 1 / c) + safe
    # Mixed reply 01 on the donor and 02 in either component.
    check("HaVc", pair(0, T - x - w1, root(F(39, 100) * x)))
    for a in (0, 1):
        check(
            "mixed",
            triple(
                alpha + F(64, 1000) * a,
                0,
                L - F(116, 1000) * a,
                root(x * (K - lam)),
                0,
                root(w1 * r),
            ),
            {} if a else {(0, 2): (2, 1)},
        )


def balanced():
    """The two components have the same parameters in their own coordinates."""
    X, W, E, F1, H, P, ee, ff, hh, y, b, ep, sg = [
        F(j, 100000)
        for j in (
            52966,
            27142,
            835,
            30786,
            37994,
            67934,
            9926,
            26483,
            28445,
            61097,
            39033,
            10535,
            12743,
        )
    ]
    # X, P, Q are the three possible X_P values. p, q, z are B_P at I, J, M.
    Q = 2 * (K - E) - P
    p, q, z = T - W - 2 * H, T - W - 2 * F1, T - W - X
    assert min(p, q, z) > alpha + safe and min(P, Q) > X + safe and C - sg > y + safe
    check(
        "bc0",
        central(K - X, z, z, D, X * root(F(1, 2)), X * root(F(1, 2)), W),
        {(0, 1, 2, 3): (4, 2, 2, 1)},
    )
    check("bc1", central(ee, p, q, 2 * L, root(P * hh), root(Q * ff), W))
    # Ha Vc and He Ph, respectively, at the three relevant vertices.
    for U, d in [(X, z), (P, p), (Q, q)]:
        check("ba", pair(0, d, root(U * b)))
    for e, h, V, d in [
        (E + K - X - ee, H + X / 2 - hh, X, z),
        (E, H, P, p),
        (E, H, Q, q),
    ]:
        check("be", pair(e, d, root(h * V)))
    f = min(F1, F1 + X / 2 - ff)
    check("bz", transfer(y), {(0, 1): (2, 1)})

    def choice(a):
        return (C - sg, L - 2 * b + ep) if a else (y, L - y)

    # Hd Pg Vf has two independent binary corrections. Qd Ve Rg has one.
    for a, j in product((0, 1), repeat=2):
        U, g = choice(a)
        V, h = choice(j)
        check(
            "bt",
            triple(alpha - y / 2, g, h, root(U * y / 2), root(V * f), W),
            {} if a else {(0, 1): (2, 1)},
        )
    for a in (0, 1):
        check(
            "bm",
            triple(alpha + sg * a, 0, L - 2 * ep * a, root(y * X), 0, root(W * r)),
            {} if a else {(0, 2): (2, 1)},
        )


def moving(lo, hi):
    """Try lower matrices valid for the donor on the entire interval [lo, hi]."""
    assert 0 <= lo < hi <= 1 and hi - lo >= F(1, 8192)
    # Suffixes l and h bound m, Y, k, tau and ell (a) from below or above.
    ml, mh = 1 - hi, 1 - lo
    yl, yh = K - lam * hi * hi, K - lam * lo * lo
    kl = K * K / (K - lam * lo)
    tl, th = K * yl / (K - lam * lo), K * yh / (K - lam * hi)
    al, ah = yl * yl / (K - lam * lo), yh * yh / (K - lam * hi)
    if K - mh / 8 < x + safe and yl * (K - mh / 8) < x * (K - lam) + safe:
        return "product"
    # ell >= Y >= K-lambda follows from Y >= K-lambda*z.
    # Main vertex. mid bounds B_P + w from below. Cap c / m at one half.
    vi = root(x * (x - delta * hi * hi))
    mid = T - x - c * hi + (lam * lo + delta * ml) * lo * lo
    if mid - log2 < F(255, 1000) + safe:
        return "mean"
    tests = [
        (
            "one",
            triple(min(c / mh, F(1, 2)), mid - w, D, vi * root(F(1, 2)), r / 2),
            (),
        ),
        (
            "He0",
            pair(F(65, 1000) + F(35, 1000) * lo, mid - w, root(F(305, 1000) * x)),
            (),
        ),
    ]
    # At I, lower bounds p and q on B_P and B_Q use zY + m tau = ell.
    X = K - mh / 8
    p = T - F(610, 1000) - (K - F(610, 1000)) * hi + lam * lo**3 - w
    q = T - ah - mh / 100 - w
    if min(p, q, mid - w) < alpha + safe:
        return "diagonal"
    V = root(X * (x - delta * hi * hi) / 2)
    tests.extend(
        [
            (
                "leak",
                central(
                    min(c / mh + F(60, 1000) - F(35, 1000) * hi, F(1, 2)),
                    p,
                    q,
                    2 * L - r * hi,
                    V,
                    V,
                    w,
                ),
                (),
            ),
            ("He1", pair(F(1, 8), min(p, q), root(F(305, 1000) * X)), ()),
        ]
    )
    for j in (0, 1):
        # Hd Pg Vf. For j=0 the top-left binary is Z(tau), verified separately.
        U = al + j * (C - th - F(64, 1000))
        g = L - th + j * (kl - F(722, 1000))
        B = triple(
            alpha - th / 2,
            g,
            L - yh,
            root(U * kl / 2),
            root(yl * (tl / 2 + F(5, 1000))),
            root(w * w1),
        )
        if j == 0:
            # Replace this entire block by a PSD lower bound with its
            # exact equality direction. A pointwise lower off-diagonal
            # would lose that property on the omitted binary support.
            M = transfer(min(th, K * K / (K - lam)))
            for i in range(2):
                B[i][:2] = M[i]
        tests.append(("dt" + str(j), B, () if j else ((0, 1),)))
    for name, B, skip in tests:
        if not check(name, B, skip=skip, strict=hi - lo <= F(1, 8192)):
            return name
    return None


def cover(a=F(0), b=F(1)):
    reason = moving(a, b)
    if not reason:
        stats["intervals"] += 1
        return
    assert b - a > F(1, 8192), (reason, a, b)
    cover(a, (a + b) / 2)
    cover((a + b) / 2, b)


def incidence():
    """Rebuild every nonsingleton row from isolated colors and opposite sites."""
    words = dict(
        zip("HPQRUVW", ("0101", "0201", "0102", "0202", "1201", "0112", "1212"))
    )
    wanted = {
        "00": ["HePhQfRi", "HdPg", "HbQc", "QdRg", "PbRc"],
        "11": ["HaUgVcWi", "HbUh", "HdVf", "VbWh", "UdWf"],
        "01": ["HePh", "HdPgVf", "HaVc"],
        "10": ["HeQf", "HbQcUh", "HaUg"],
        "02": ["QfRi", "QdVeRg", "QaVb"],
        "20": ["PhRi", "PbUeRc", "PaUd"],
        "12": ["VcWi", "VbQaWh", "VeQd"],
        "21": ["UgWi", "UdPaWf", "UePb"],
        "22": ["RaWe"],
    }
    for label, target in wanted.items():
        rows = {}
        for w, (i, j, k, last) in words.items():
            if label[0] in (i, j) and label[1] in (k, last):
                for u, v in product((i, j), (k, last)):
                    loss = (i + j).replace(u, "") + (k + last).replace(v, "")
                    rows.setdefault(loss, []).append(
                        w + "abcdefghi"[3 * int(u) + int(v)]
                    )
        assert sorted(sorted(r) for r in rows.values() if len(r) > 1) == sorted(
            sorted(s[j : j + 2] for j in range(0, len(s), 2)) for s in target
        )


if __name__ == "__main__":
    incidence()
    fixed()
    balanced()
    cover()
    assert stats["exact"] == 6 and stats["intervals"] == 108
    assert min(margins) > F(26, 10**6)
    print("All nine reply lists and the balanced and imbalanced row tests passed.")
    print(stats["intervals"], "dyadic intervals covered [0,1] with six exact supports.")
    print("Strict tangent margins exceed 0.000026.")
