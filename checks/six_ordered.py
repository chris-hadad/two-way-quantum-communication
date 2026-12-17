"""Six flags, four answers. Run python3 -IBS six_ordered.py."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import runpy

if not __debug__:
    raise SystemExit("Enable assertions.")

lib = runpy.run_path(str(Path(__file__).with_name("five.py")))
copositive, TABLE, EM = lib["copositive"], lib["TABLE"], lib["EM"]
ORDERS, INDICES = lib["ORDERS"], lib["INDICES"]
B, N, S = lib["B"], lib["N"], lib["S"]
MID = 5 * N // 2
UNIT = 200000
EXCESS = 2518
PRICE = 252
stats = Counter()

# Type (ordinary or distinguished), followed by five price prefix sums.
FORMS = (
    (0, 790, 3683, 1823, -347, -2517),
    (0, 877, 1499, 2167, -214, 5037),
    (0, 2020, 3494, 2940, -420, 1260),
    (0, 2942, 3680, 1909, -416, -2517),
    (0, 3173, 3776, 4405, -558, 3778),
    (0, 3256, 3673, 1902, -423, 1),
    (0, 4405, 3750, 3080, -526, 2519),
    (0, 5289, 3648, 1752, -620, -2517),
    (0, 5411, 3683, 1513, -657, -2517),
    (0, 5934, 3607, 1794, -654, 7555),
    (1, -2372, 2917, 1276, -620, -2517),
    (1, -1896, -3537, 1752, -145, -2517),
    (1, 5289, 3393, 1496, -876, -2517),
    (0, 943, 703, 463, -54, 6296),
    (1, 6350, 3315, 1740, -1018, -3776),
    (0, 6350, 3592, 2017, -741, -3776),
)
QUIET = (2, 1688, 3376, 5064, -428, 1260)
FOUR = (-3035, -2758, -2758, -1575, 6350)
PRICES = {
    (): ((-5492, 1688, 1688, 1688, 1688),),
    (1,): ((-5033, 629, 629, 629, 3147),),
    (1, 1): ((-3637, -697, -697, 1886, 1887),),
    (2,): ((-3706, -632, -632, -631, 4343),),
    (1, 1, 1): ((-2528, -1837, 616, 616, 616),),
    (2, 1): ((-2292, -1978, -1978, 669, 3062),),
    (3,): ((-2515, -1796, -1796, -1795, 5385),),
    (1, 1, 1, 1): ((-5285, 377, 377, 377, 378),),
    (2, 1, 1): ((-3360, -1044, -554, -498, 1680),),
    (2, 2): ((-3218, -3218, -1110, 1885, 1885),),
    (3, 1): ((-2372, -1897, -1896, -1641, 5289),),
    (2, 1, 1, 1): ((-3641, -1217, -955, -837, 1615),),
    (2, 2, 1): ((-2325, -2101, -1771, 424, 738),),
    (3, 1, 1): ((-2170, -2170, -1860, -1728, 2893),),
    (3, 2): ((-4509, -2131, -2130, 655, 3080),),
    (5,): ((-2743, -2742, -2742, -2742, 5934),),
}


def covered(row, kind):
    assert len(row) == 5
    a, b, c, d, e = row
    return any(
        tag == kind
        and a <= A
        and a + b <= B
        and a + b + c <= C
        and a + b + c + d <= D
        and a + b + c + d + e <= E
        for tag, A, B, C, D, E in (*FORMS, QUIET)
    )


def markers():
    assert EXCESS == 2518 and PRICE == 252
    assert all(
        kind in (0, 1)
        and len(q) == 5
        and all(x <= 6350 * i for i, x in enumerate(q, 1))
        for kind, *q in FORMS
    )
    parts = {
        a[::-1]
        for n in range(5)
        for a in combinations_with_replacement(range(1, 6), n)
        if sum(a) <= 5
    }
    assert set(PRICES) == parts - {(4,), (4, 1)}
    a, b, c, d, e = FOUR
    assert a <= b == c <= d <= e and sum(FOUR) + 2 * EXCESS == 5 * PRICE
    assert covered([d + EXCESS, b + EXCESS, c + EXCESS, a + EXCESS, e], 0)
    assert covered([e, a, d, b, c], 1)
    assert covered([e, b, d, c, a], 0)
    for groups, bases in PRICES.items():
        special = groups == (3, 1)
        m = sum(groups)
        assert all(
            len(base) == 5
            and sum(base) == 5 * PRICE - (EXCESS // 2) * (m - int(special))
            for base in bases
        )
        patterns = sorted({p for base in bases for p in permutations(base)})
        labels = tuple(i for i, k in enumerate(groups) for _ in range(k)) + (-1,) * (
            5 - m
        )

        def legal(p, i, j, t):
            bonus = 0 if t >= 0 else EXCESS
            left = [p[z] + bonus for z in range(5) if labels[z] == i and z != j]
            mid = [p[z] for z in range(5) if labels[z] != i and z not in (j, t)]
            arr = (
                sorted(left, reverse=True)
                + ([] if t < 0 else [p[t]])
                + sorted(mid, reverse=True)
                + [p[j] + bonus * (labels[j] == i)]
            )
            return covered(arr, 2 if not groups else int(t >= 0))

        masks = []
        for i in range(4):
            states = []
            for j in range(5):
                if labels[j] == i and groups[i] != 5:
                    continue
                choices = range(5) if special and i == 1 else (-1,)
                for t in choices:
                    if t >= 0 and (labels[t] == i or t == j):
                        continue
                    states.append(
                        sum(1 << a for a, p in enumerate(patterns) if legal(p, i, j, t))
                    )
            assert states
            masks.append(states)
        for a, b, c, d in product(*masks):
            assert a & b & c & d, (groups, a, b, c, d)
            stats["orders"] += 1
    print(
        "Parts",
        len(parts),
        "regular orders",
        stats["orders"],
        "prefix prices",
        len(FORMS),
        flush=True,
    )


@lru_cache(None)
def single(x, y, k, second=False):
    best = (-1, 0, 0, 0)
    for i, d, u, w in TABLE:
        h = x if i <= 100 else y
        den = 100 * h * B + (i - 100) * d * k * N
        if den <= 0:
            continue
        p = S * h * i * d
        a = S - (p * i + 100 * den - 1) // (100 * den)
        if a < 0:
            continue
        o = S - (p * u + B * den - 1) // (B * den)
        v = S - (p * w + B * den - 1) // (B * den)
        reward = 40 * a + (3 * min(95 * S // 100, o) if second else 0)
        if k == 1:
            a = min(a, EM)
            v = min(v, EM)
            o = S
        best = max(best, (reward, a, o, v))
    score, a, o, v = best
    assert score >= 0 and 0 <= a <= min(o, v)
    return a, o, v


ONE = tuple((-i, k) for k in range(1, 5) for i in range(6 - k))
ALL = ORDERS + ONE + ((0, 0),)


@lru_cache(None)
def form(x, y, k, ell, quiet):
    # One ordinary mask after dropping the opposite half to the linear charge.
    if not ell:
        w = S * ((6100 if quiet else 5290) * N + 2110 * x) // (100000 * N)
        return w, tuple(12 * i * w for i, j in INDICES)
    if k <= 0:
        i = -k
        a, r, w = single(x, y, ell)
        w = min(w, S * ((6100 if quiet else 5290) * N + 2110 * x) // (100000 * N))
        c = 12 * (r - a) // ell

        def val(j, m):
            z = max(0, min(ell, j - i))
            return 12 * (j * w + (r - w) * z) - c * z * max(0, min(ell, m - i))

        return min(a, w), tuple(val(j, m) for j, m in INDICES)
    # Both halves take the ordinary option.
    choose = 7 * N <= 4 * x and 4 * y <= 9 * N
    a, r, u = single(x, y, k, choose and k == 3 and ell == 2)
    b, s, v = single(x, y, ell, choose and ell == 3 and k == 2)
    r = min(r, s)
    if k + ell < 5:
        w = min(u, v, EM)
        a, b = min(a, w), min(b, w)
        if k > 1:
            r = min(r, (k * w - a) // (k - 1))
        if ell > 1:
            r = min(r, (ell * w - b) // (ell - 1))
        w = min(r, w)
    else:
        w = r
    a, b = min(a, r), min(b, r)
    assert min(a, b, r, w) >= 0
    c = 12 * (r - a) // k
    d = 12 * (r - b) // ell

    def val2(i, j):
        return (
            12 * (i * r + max(0, i - k - ell) * (w - r))
            - c * min(i, k) * min(j, k)
            - d * max(0, min(ell, i - k)) * max(0, min(ell, j - k))
        )

    return min(a, b, w), tuple(val2(i, j) for i, j in INDICES)


FEE = tuple(
    (kind, tuple(12 * (S // UNIT) * p[i - 1] for i, j in INDICES))
    for kind, *p in (*FORMS, QUIET)
)
IX = tuple(1 if i == 1 else 0 for i, j in INDICES)
MX = tuple(map(max, zip(*(row for kind, row in FEE))))


def checkmat(v, row, total, extra):
    mat = [[0] * 5 for _ in range(5)]
    for a, b, (i, k) in zip(v, row, INDICES):
        mat[i - 1][k - 1] = mat[k - 1][i - 1] = a - total * b - extra[i - 1]
    stats["matrices"] += 1
    if copositive(mat):
        return True
    stats["inconclusive"] += 1
    return False


def test(v, total, addition, money, quiet):
    # The optional adjustment is bounded by both beta1/2 and beta1-beta2.
    # A convex combination of the two majorants remains a majorant.
    extra = max(money, 0)
    if addition:
        v = [a + addition * i for a, (i, j) in zip(v, INDICES)]
    if all(a >= total * b + extra * e for a, b, e in zip(v, MX, IX)):
        return True
    for r, (kind, q) in enumerate(FEE):
        if (kind == 2) != quiet:
            continue
        E = (kind == 1) * extra
        if all(a >= total * b + E * e for a, b, e in zip(v, q, IX)):
            continue
        if E == 0:
            ok = checkmat(v, q, total, [0] * 5)
        else:
            ok = any(
                checkmat(v, q, total, [E * (8 + j) // 16] + [E * (8 - j) // 16] * 4)
                for j in [8, 0, 4, 6, 2, 7, 5, 3, 1]
            )
        if not ok:
            stats["row"] = r
            return False
    return True


def pair(t, u, p, P, quiet):
    total = t + u
    if total == 0:
        return True
    if (t * p[0] + u * P[0]) * UNIT >= 7610 * total * S:
        return True
    return test(
        [t * a + u * b for a, b in zip(p[1], P[1])],
        total,
        0,
        total * (12 * S // UNIT) * EXCESS,
        quiet,
    )


def edge(x, y, k, ell, quiet):
    p = form(x, y, k, ell, quiet)
    # Low h uses the upper slope cap with the smallest shortfall.
    # High h uses the lower slope cap with the smallest excess.
    if y <= MID:
        gain = (3800 if quiet else 4272) * (MID - y)
        bonus = EXCESS * N - 2020 * (MID - y)
    else:
        gain = 9000 * (x - MID)
        bonus = EXCESS * N
    stats["edges"] += 1
    if test(
        [a * N for a in p[1]],
        N,
        (12 * S // UNIT) * gain,
        (12 * S // UNIT) * bonus,
        quiet,
    ):
        return
    if y - x <= 1:
        raise AssertionError(
            (x / N, y / N, k, ell, "edge", stats, (*FORMS, QUIET)[stats["row"]])
        )
    m = (x + y) // 2
    edge(x, m, k, ell, quiet)
    edge(m, y, k, ell, quiet)


def rect(x, y, X, Y, k, ell, K, L, quiet):
    stats["boxes"] += 1
    p = form(x, y, k, ell, quiet)
    P = form(X, Y, K, L, quiet)
    if pair(X - MID, MID - x, p, P, quiet) and pair(Y - MID, MID - y, p, P, quiet):
        return
    if max(y - x, Y - X) <= 1:
        raise AssertionError(
            (
                x / N,
                y / N,
                X / N,
                Y / N,
                k,
                ell,
                K,
                L,
                stats,
                (*FORMS, QUIET)[stats["row"]],
            )
        )
    if y - x >= Y - X:
        m = (x + y) // 2
        rect(x, m, X, Y, k, ell, K, L, quiet)
        rect(m, y, X, Y, k, ell, K, L, quiet)
    else:
        m = (X + Y) // 2
        rect(x, y, X, m, k, ell, K, L, quiet)
        rect(x, y, m, Y, k, ell, K, L, quiet)


def constants():
    """Certify the transfer on the exact parameters needed in this comparison."""
    assert S == 10**8 and UNIT == 200000 and (12 * S) % (16 * UNIT) == 0
    assert (N, MID) == (16384, 40960)
    assert (
        len(FORMS) == 16
        and QUIET[0] == 2
        and all(x <= 6350 * i for i, x in enumerate(QUIET[1:], 1))
    )
    assert 6350 + EXCESS // 2 < 7610
    assert len(ALL) == len(set(ALL)) == 25
    assert set(ORDERS) == {(k, j) for k in range(1, 5) for j in range(1, 6 - k)}
    lower, upper = lib["elo"], lib["eup"]
    D = F(5, 2) ** 6
    H = F("42.4")
    rho = F(".895")
    eta = F(".515")
    kap = F(".43")
    assert 6 * H >= D + 10
    # Retained clipped comparison. Check 1 - (e / 4.5)^(400/103)
    # by raising the desired inequality to an integer power.
    zeta = lower(-F(".026"))
    assert upper(-F(".026")) - F(".95") < F(".024336")
    assert eta * zeta > kap
    e = upper(1)
    assert e < F("4.5")
    assert (e / F("4.5")) ** 400 < (1 - kap / (eta * zeta)) ** 103
    hi = F("1.12")
    cap = rho + kap / 2
    assert 10 * (1 / hi - 18 / H) > F("4.5")
    extra = 10 * (1 / hi - 5 / H) - F("4.5")
    assert 3 * e < 5 + extra and 40 <= H and 18 * hi < H
    for h in (H, D):
        assert upper(1 + (cap * h / H - rho) / 2) < h / (4 * hi)
    assert rho / H >= F(".02110") and kap / H >= F(".01010")
    assert upper(F("2.5") * F(".045")) <= hi
    for quiet in (0, 1):
        lo = F(".9535") if quiet else F(".945")
        w = F(".061") if quiet else F(".0529")
        base = F(".019") if quiet else F(".02136")
        bonus = 0 if quiet else F(".0101")
        assert w <= 1 - rho / lo
        assert extra / (5 + extra) > 1 - rho / lo + cap * 5 / H
        assert 1 - rho / lo + cap * 18 / H <= 1
        assert lower(-F("2.5") * (base + bonus / 10)) > lo
        # At h >= 7, each half pays at least the capped supporting line.
        highest = F(7610, UNIT)
        for j in range(28, 44):
            x, y = j * (N // 4), (j + 1) * (N // 4)
            need = highest + (base + bonus / 2) * (F(y, N) - F("2.5"))
            assert (w + F(".0211") * F(x, N)) >= need
            for k in range(1, 5):
                assert single(x, y, k)[0] >= S * need
        # Above 11 the entire linear alternative also keeps the
        # distinguished excess. These checks use the actual range of h.
        assert 4 * e < 11 and 1 >= w + cap * 18 / H
        for h in (F(11), D / lo):
            assert highest + base * (h - F("2.5")) <= w + rho * h / H
    assert F(3800, UNIT) == F(".019") and F(4272, UNIT) == F(".02136")
    assert F(2020, UNIT) == F(".0101") and F(9000, UNIT) == F(".045")
    # Finish with the common line lower bound and the clipped estimate.
    a = F(PRICE, UNIT)
    g = F(EXCESS, UNIT)
    assert a == F(".00126") and g == F(".01259")
    w = 1 - (a + g / 2) / 2
    f = F(".024") - 2 * F(".4048") / 64
    assert f == F(".01135")
    floor = (w * a + eta * f) / (1 + eta)
    slope = (w * g - eta * F(".024336")) / (1 + eta)
    assert floor > F(".00468679") and slope > 0
    assert lower(F(".004686")) * 3**5 > D
    print("Deficit lower line", floor, "plus", slope, "times uniform excess")


def run(quiet):
    step = N // 4
    for x in range(0, 7 * N, step):
        for k, ell in ALL:
            edge(x, x + step, k, ell, quiet)
    for x in range(0, MID, step):
        for X in range(MID, 7 * N, step):
            for (k, ell), (K, L) in product(ALL, ALL):
                rect(x, x + step, X, X + step, k, ell, K, L, quiet)


if __name__ == "__main__":
    constants()
    markers()
    run(True)
    run(False)
    print(
        "Capped slope tests",
        stats["edges"],
        "rectangles",
        stats["boxes"],
        "matrix tests",
        stats["matrices"],
    )
