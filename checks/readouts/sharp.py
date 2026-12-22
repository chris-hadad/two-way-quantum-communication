"""Integer interval checks for the exact five-outcome threshold.

Use the accompanying verify.py for the full calculation. The grid spacing
is 10^-36. Products, reciprocals and square roots round outwards.
Jet carries both first derivatives and all three second derivatives.
"""

from math import isqrt
import sys

if not __debug__ or sys.argv[1:]:
    raise SystemExit("Enable assertions and use no arguments")

DIGITS = 36
DEN = 10**DIGITS


def scaled(x):
    if type(x) is int:
        return x * DEN
    assert type(x) is str
    if x.startswith("-"):
        return -scaled(x[1:])
    whole, _, frac = x.partition(".")
    assert len(frac) <= DIGITS and (whole or frac)
    return int((whole or "0") + frac.ljust(DIGITS, "0"))


def dec(n):
    a, b = divmod(abs(n), DEN)
    return ("-" if n < 0 else "") + f"{a}.{b:0{DIGITS}d}".rstrip("0").rstrip(".")


class Interval:
    """Pair of scaled integer endpoints, including exact decimal input."""

    __slots__ = "l", "r"

    def __init__(self, lo, hi):
        assert type(lo) is type(hi) is int and lo <= hi
        self.l, self.r = lo, hi

    def __repr__(self):
        return f"[{dec(self.l)}, {dec(self.r)}]"

    def __neg__(self):
        return Interval(-self.r, -self.l)

    def __add__(self, y):
        if isinstance(y, Jet):
            return NotImplemented
        y = val(y)
        return Interval(self.l + y.l, self.r + y.r)

    __radd__ = __add__

    def __sub__(self, y):
        if isinstance(y, Jet):
            return NotImplemented
        y = val(y)
        return Interval(self.l - y.r, self.r - y.l)

    def __rsub__(self, y):
        return val(y) - self

    def __mul__(self, y):
        if isinstance(y, Jet):
            return NotImplemented
        if type(y) is int:
            if y < 0:
                return Interval(self.r * y, self.l * y)
            return Interval(self.l * y, self.r * y)
        y = val(y)
        corners = self.l * y.l, self.l * y.r, self.r * y.l, self.r * y.r
        return Interval(min(corners) // DEN, -(-max(corners) // DEN))

    __rmul__ = __mul__

    def recip(self):
        assert self.l * self.r > 0, self
        # floor division is toward minus infinity even for negative divisors
        return Interval(DEN**2 // self.r, -(-(DEN**2) // self.l))

    def __truediv__(self, y):
        if isinstance(y, Jet):
            return NotImplemented
        return self * val(y).recip()

    def __rtruediv__(self, y):
        return self.recip() * y

    def __pow__(self, power):
        assert power == 2
        z = self * self
        return Interval(max(0, z.l), z.r)

    def sqrt(self):
        assert self.l >= 0, self
        a, b = isqrt(self.l * DEN), isqrt(self.r * DEN)
        return Interval(a, b + (b * b != self.r * DEN))

    def mag(self):
        return Interval(max(-self.l, self.r), max(-self.l, self.r))

    def right(self):
        return Interval(self.r, self.r)

    def left(self):
        return Interval(self.l, self.l)

    def inside(self, lo, hi):
        assert scaled(lo) < self.l <= self.r < scaled(hi), (lo, self, hi)

    def above(self, lo):
        assert self.l > scaled(lo), (self, lo)

    def below(self, hi):
        assert self.r < scaled(hi), (self, hi)

    def encloses_zero(self):
        assert self.l <= 0 <= self.r, self


def val(x, y=None):
    if isinstance(x, Interval):
        assert y is None
        return x
    return Interval(scaled(x), scaled(x if y is None else y))


zero, one = val(0), val(1)


class Jet:
    """Value, first derivatives and symmetric Hessian, all interval valued."""

    __slots__ = "a", "x", "v", "xx", "xv", "vv"

    def __init__(self, a, x=zero, v=zero, xx=zero, xv=zero, vv=zero):
        self.a, self.x, self.v = a, x, v
        self.xx, self.xv, self.vv = xx, xv, vv

    def __add__(self, b):
        if not isinstance(b, Jet):
            return Jet(self.a + b, self.x, self.v, self.xx, self.xv, self.vv)
        return Jet(
            self.a + b.a,
            self.x + b.x,
            self.v + b.v,
            self.xx + b.xx,
            self.xv + b.xv,
            self.vv + b.vv,
        )

    __radd__ = __add__

    def __neg__(self):
        return self * -1

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return (-self) + b

    def __mul__(self, b):
        if not isinstance(b, Jet):
            return Jet(
                self.a * b,
                self.x * b,
                self.v * b,
                self.xx * b,
                self.xv * b,
                self.vv * b,
            )
        return Jet(
            self.a * b.a,
            self.x * b.a + self.a * b.x,
            self.v * b.a + self.a * b.v,
            self.xx * b.a + 2 * self.x * b.x + self.a * b.xx,
            self.xv * b.a + self.x * b.v + self.v * b.x + self.a * b.xv,
            self.vv * b.a + 2 * self.v * b.v + self.a * b.vv,
        )

    __rmul__ = __mul__

    def __pow__(self, power):
        assert power == 2
        return self * self

    def recip(self):
        # Differentiate f * inv = 1 twice.
        r = self.a.recip()
        x, v = -self.x * r * r, -self.v * r * r
        return Jet(
            r,
            x,
            v,
            -r * (self.xx * r + 2 * self.x * x),
            -r * (self.xv * r + self.x * v + self.v * x),
            -r * (self.vv * r + 2 * self.v * v),
        )

    def __truediv__(self, b):
        if isinstance(b, Jet):
            return self * b.recip()
        return self * val(b).recip()

    def __rtruediv__(self, b):
        return self.recip() * b

    def sqrt(self):
        # Differentiate root * root = f twice.
        root = self.a.sqrt()
        z = (2 * root).recip()
        x, v = self.x * z, self.v * z
        return Jet(
            root,
            x,
            v,
            (self.xx - 2 * x * x) * z,
            (self.xv - 2 * x * v) * z,
            (self.vv - 2 * v * v) * z,
        )


H = (one / 3).sqrt()
C = (val(2) / 3).sqrt()
HALFROOT = val(".5").sqrt()
A_BOX = val(".3314590173", ".3314590175")
D_BOX = val(".7122160326958", ".7122160326960")


def geometry(x, d, e):
    """Identities exploit x+y=1/d, g^2=1-d^2."""
    y, g = 1 / d - x, (1 - d**2).sqrt()
    u = y / d
    T2 = y**2 + e * (2 * u + e)
    K = 1 - (one / d) ** 2 / 2 - 2 * (x - one / (2 * d)) ** 2 + 2 * e * (1 - u)
    j = T2 / (g * u)
    rho = (1 + e / u) / g
    P = 2 * (u - 1) * j
    return K, T2, rho, j, P


def compare(x0, v0, d, e):
    x, v = Jet(x0, x=one), Jet(v0, v=one)
    K, T2, rho, j, P = geometry(x, d, e)
    Lp, Lm = 1 + rho, 1 - rho * v
    Lp.a.above(0)
    Lm.a.above(0)
    wp, wm = (K + P / Lp).sqrt(), (K - P * v / Lm).sqrt()
    # Cov_lambda(Z,W)=v*slope. Var_lambda(Z)=v*Lp*Lm.
    slope = P / (wp + wm)
    var = v * slope**2 / (Lp * Lm)
    w = (K - var).sqrt()
    U = 1 + e - C * x + H * w
    U1 = rho * U - j + H * slope
    F = 2 * U**2 - T2 - var
    G = 2 * U * v * U1 + (val(2) / 3) * U**2 * (1 - 2 * v) - (1 - v) * var
    WZ = rho * v * w + v * slope
    return F, G, U, U1, w.a, WZ.a, wp.a, wm.a


def witness(a, d):
    q = a / (1 + a + (6 * a).sqrt())
    t1, t2 = (q * (2 * a + q)).sqrt(), (q * (2 + q)).sqrt()
    A, B = a - H * t1, 1 - H * t2
    M = A + B - C * d * a
    N = (1 + (1 - d**2).sqrt()) * (B - q) - M
    score = (C * d) ** 2 + N**2 - M**2
    return score, M, N, q, A, B, t1, t2


def calibrated(a, d):
    _, M, _, q, A, B, *_ = witness(a, d)
    g = (1 - d**2).sqrt()
    # g p(B-q) = lambda_B + q
    mass = (M - B + q) / g
    p, p2 = mass / (B - q), 2 * q / (1 + 2 * q)
    S = A + q + mass
    x = C * a / S
    e = (p2 - p) * (B - q) / S
    rho = geometry(x, d, e)[2]
    v = (1 - p2) / (rho + p2)
    F, G, U, U1, *_ = compare(x, v, d, e)
    t = -F.v / G.v
    return x, e, v, t, F.x + t * G.x, G.v, U1.a


def tiles(box, n):
    """Closed, contiguous cover including both endpoints."""
    points = [box.l + (box.r - box.l) * i // n for i in range(n + 1)]
    assert n > 0 and points[0] == box.l and points[-1] == box.r
    for a, b in zip(points, points[1:]):
        yield Interval(a, b)


def multiplier(x, v, d, e, t):
    K, T2, rho, j, P = geometry(x, d, e)
    F, G, U, U1, w, wz, wp, wm = compare(x, v, d, e)
    psi = F + t * G
    f = 1 + t * (1 - 2 * v) / 3
    c0 = 2 * f * H * U.a + t * H * v * U1.a + w + t * wz
    c1 = t * (H * U.a + w)
    Dp = (c0 + c1) / wp
    Dm = (c0 - c1 * v) / wm
    # Interpolate at 1, -v. Rationalize the difference of W's.
    slope = P / (wp + wm)
    D1 = (c1 * wm - (c0 - c1 * v) * slope / ((1 + rho) * (1 - rho * v))) / (wp * wm)
    D1.below(0)
    D0 = Dm + v * D1
    gam0 = D0 - 1 - t * rho * v
    gam1 = D1 - t
    A1 = c1 * D0 - c0 * D1
    A1.above(0)
    (gam0 + gam1 * rho * v).above(0)
    D = D0 + D1 * val("-.71", 1)
    kappa = (rho * D0 - D1) * A1**2 / (Dp * Dm**2 * D)
    return {
        "Psi_xx": psi.xx,
        "Schur": psi.vv + psi.xv**2 / (-psi.xx - 200),
        "U": U.a,
        "U_x": U.x,
        "U_v": U.v,
        "U1_x": U1.x,
        "U1_v": U1.v,
        "Wp": wp,
        "Wm": wm,
        "D": D,
        "gam0": gam0,
        "tilt": -gam1 / gam0,
        "m2 coefficient": T2 * gam1**2 / (gam0 + gam1 * rho * v),
        "kappa": kappa,
        "D1/A1": 1 / (c1 * D0 / D1 - c0),
        "D0/A1": D0 / A1,
        "prefactor^2/kappa": H**2 * (rho * D0 - D1) / (Dp * D),
    }


def union(values):
    seq = list(values)
    return Interval(min(z.l for z in seq), max(z.r for z in seq))


def hull(rows):
    """Coordinatewise hull over tiles, retaining no point samples."""
    it = iter(rows)
    data = dict(next(it))
    for row in it:
        assert data.keys() == row.keys()
        for k, z in row.items():
            data[k] = union((data[k], z))
    return data


def calibration():
    a, d = A_BOX, D_BOX
    T, M, N, q, A, B, t1, t2 = witness(Jet(a, x=one), Jet(d, v=one))
    T.v.above("1.09")
    N.a.above(0)
    (M.a - N.a).above(0)
    # Midpoint value plus the full a-derivative enclosure times the offset.
    mid = val(".3314590174")
    low = witness(mid, d.left())[0] + T.x * (a - mid)
    high = witness(mid, d.right())[0] + T.x * (a - mid)
    low.below(0)
    high.above(0)
    # Optional refinement using the mean-value theorem along the segment
    # from the midpoint to any zero. All further checks use the full d box.
    mid_d = val(".7122160326959")
    refined = mid_d - (witness(mid, mid_d)[0] + T.x * (a - mid)) / T.v
    refined.inside(".7122160326958817302", ".7122160326958817307")
    # Feasible calibration probabilities and positive unsquared distances.
    M, q, A, B = M.a, q.a, A.a, B.a
    g = (1 - d**2).sqrt()
    (1 - (1 - g) / d**2).above(0)
    (B - q).above(0)
    (M - B + q).above(0)
    p = (M - B + q) / (g * (B - q))
    p2 = 2 * q / (1 + 2 * q)
    p.inside(0, 1)
    p2.inside(0, 1)
    S = A + q + p * (B - q)
    S.above(0)
    (t1.a - H * (a + q)).above(0)
    (t1.a + t2.a - H * (a + 1)).above(0)
    # The interval forms of the three calibration identities must contain zero.
    for residual in [
        t1.a + t2.a - (2 * a).sqrt(),
        S - (A + q - (1 - g) * C * a / d) / (1 - (1 - g) / d**2),
        p2 / 2 - (1 - p2) * q,
    ]:
        residual.encloses_zero()
    low = calibrated(a.left(), d)[4]
    high = calibrated(a.right(), d)[4]
    low.above(".000000006")
    high.below("-.000000006")
    # Sufficiently fine to separate the stated x endpoints.
    results = [calibrated(aa, d) for aa in tiles(a, 16)]
    x, e, v, t = [union(row[i] for row in results) for i in range(4)]
    x.inside(".691683092", ".691683095")
    e.inside("-.006119", "-.006118")
    v.inside(".4999989", ".49999892")
    t.inside("-.000178", "-.000177")
    union(row[5] for row in results).below("-.33")
    union(row[6] for row in results).mag().below(".000001")
    (v - val(".5")).mag().below(".0000011")
    # Agreement with the original, normalized five balls at their zero score.
    # These enclosures test consistency. The face signs give existence.
    F, G, U, U1, w, wz, wp, wm = compare(x, v, d, e)
    for residual in [
        F.a,
        G.a,
        F.x + t * G.x,
        F.v + t * G.v,
        wp - (t1.a - H * (a + q)) / S,
        wm - (t1.a + t2.a - H * (a + 1)) / S,
        U.a - C**2 * (q + (1 - q) * p2) / S,
        U.a * (2 * (v - val(".5")) - 4 * (v - val(".5")) ** 2) / 3
        + U1.a * (1 - 4 * (v - val(".5")) ** 2) / 2,
    ]:
        residual.encloses_zero()
    return x, e, v, t


def loss(t, k, p):
    """Coefficient of p² in t-k p-sqrt(t²-2tk p+p²).

    Lower bound on denominator uses the smallest t and largest k, p for p>=0.
    For negative p the denominator only grows at fixed t, k.
    """
    (t - k * p).above(0)
    root = (t**2 - 2 * t * k * p + p**2).sqrt()
    root.above(0)
    return (k**2 - 1) / (t - k * p + root)


def shifts(d, short=False):
    """Bound all four shifts at the lower estimate or on the calibration interval."""
    m = 1 / (2 * d)
    k = 1 - 2 * m**2
    inv = 1 / d
    D = 1 / C - val(".5")
    k.inside(0, ".5")
    (m - (k / 2).sqrt()).above(".617")
    (m - val(".025")).above(".677")
    m.above(".702")
    (H - 4 * k.sqrt()).above(0)
    if short:
        L, b = (C + HALFROOT) / 2, (C - HALFROOT) / 2
        (L - d - (H**2 + 2 * b**2).sqrt() * (d**2 - val(".5")).sqrt()).above(
            ".0000000019"
        )
    (C - D - H * (D**2 - val(".5")).sqrt()).encloses_zero()

    def endpoint(a, q, b):
        return (
            C * (a**2 + 2 * a * q / d + q**2).sqrt()
            + (2 * m - a) * HALFROOT
            - 1
            - q
            - H * (k + 2 * b * q).sqrt()
        )

    cap = val(".20")
    f0, f1 = endpoint(m, zero, k), endpoint(m, cap, k)
    for f in (f0, f1):
        f.above(".0006" if short else ".00058")
    r = m**2 + 2 * m * cap / d + cap**2
    (-C * m**2 * (inv**2 - 1) / (r * r.sqrt()) + H * k.sqrt()).below(0)
    a = m + val(".025")
    cap2 = val(".35")
    (1 - a / d).below(0)
    (k + 2 * cap2 * (1 - a / d)).below(0)
    for q in (zero, cap2):
        endpoint(a, q, zero).above(".003")
    # The first square root has strictly negative second derivative,
    # the last is constant for a=m+.025.
    (C * a**2 * (inv**2 - 1)).above(0)
    (2 * k - 1).below(0)  # p_A bound decreases in q_B
    (k * (1 + 2 * cap) / (2 * (k + cap))).below(".05")
    p, q = val(".05"), val(".13")
    joint = p**2 * loss(val(".677"), inv, p) + q**2 * loss(val(".702"), inv, q)
    joint.below(".019")
    (val(".82") * (inv - 1 / D)).above(".019")
    z = val(".025") / d
    (q - k - z).above(0)
    (2 * (k - z) * (k + z) - k).below(0)  # q_A bound decreases in p_B
    q_bound = (k - 2 * (k - z) * q) / (2 * (q - k - z))
    q_bound.below(".13" if short else ".123")
    loss(val(".677"), inv, q).below("1.1")
    (val("1.1") * (C + HALFROOT)).below(2)
    (val("1.1") * C).below(".90")


def bracket():
    """Check the initial lower bound and both separating examples."""
    shifts(val(".712212811"), short=True)
    a, m, d = val(".331459"), val(".493545"), val(".712216033")
    _, M, N, *_ = witness(a, d)
    score = -M + C * d * (1 - m**2).sqrt() + m * N
    score.above(".0000000002")
    d = val(".71225")
    trine = (val(2).sqrt() + C) * d + (2 - val(2).sqrt()) * (1 - d**2).sqrt() - 2
    trine.above(".0000019")
    _, M, N, *_ = witness(one / 3, d)
    (trine - 2 * (-M + C * d * val(".75").sqrt() + N / 2)).encloses_zero()


def eps(x, d, e):
    K, T2, *_ = geometry(x, d, e)
    return 1 + e + H * K.sqrt() - C * x - HALFROOT * T2.sqrt()


def geom_row(x, d, e):
    K, T2, rho, j, P = geometry(x, d, e)
    T = T2.sqrt()
    return {
        "K": K,
        "rho": rho,
        "j": j,
        "P": P,
        "T2": T2,
        "angle": T * (rho * HALFROOT - (rho**2 - 1).sqrt()),
    }


def confine(x0, d, e):
    # Original and shifted mixtures stay strictly within the B segment.
    xi = val("-.05", ".123")
    for eta in (-xi, e - xi):
        eta.inside("-.13", ".20")
    left, right = val("-.0032"), val(".0015")
    for offset in (left, right):
        eps(x0 + offset, d, zero).below(0)
    eps(x0, d, zero).above(".000022")  # Concavity now excludes both exteriors.
    whole = x0 + val("-.0032", ".0015")
    y = 1 / d - whole
    u = y / d
    K, T2, *_ = geometry(whole, d, e)
    K.inside(".012", ".016")
    (H / K.sqrt()).above(2)
    whole.above(".688")
    T2.sqrt().above(".701")
    (1 / d).inside(1, "1.42")
    (u + e).above(0)
    (1 / (1 - (1 - d**2) / (1 + e / u) ** 2).sqrt()).inside(1, "1.42")
    # Loss bound after changing the shift.
    ax = loss(val(".688"), val("1.42"), val(".13"))
    by = loss(val(".701"), val("1.42"), val(".13"))
    (C * ax + HALFROOT * by).below(2)
    der = H * (y - whole + e / d) / K.sqrt() - C + HALFROOT * (y + e / d) / T2.sqrt()
    der.below(0)
    eps(x0 + left, d, e).below(".000119")
    eps(x0 + val(".000085"), d, e).below(0)
    early = x0 + val("-.0032", ".000085")
    info = hull(geom_row(x, d, e) for x in tiles(early, 64))
    info["K"].inside(".0139", ".0142")
    info["j"].inside(".704", ".710")
    info["rho"].inside("1.415", "1.417")
    info["P"].inside(0, ".0068")
    info["T2"].below(".51")
    info["angle"].mag().below(".0009")
    (H / val(".0142").sqrt() - 2).above("2.7")


def alpha_error(eps_upper):
    return (val("1.15") * eps_upper.sqrt() + val(".0012")) / val(".495")


def J_bound(eps_upper):
    return val("2.1") * alpha_error(eps_upper)


def variance_reduction(x0, d, e, n=64):
    k = val(".67")
    # Positivity of both brackets and decrease of v(1-rho*v).
    rho, v = val("1.415", "1.417"), val(".439", ".561")
    ((1 + rho) * v - 1).above(0)
    (1 - 2 * rho * v).below(0)
    (k * v - k**2 * val(".51") * val(".061") ** 2 / (val(".0139") * val(".737"))).above(
        0
    )
    (k * val(".0068") / val(".0139")).below(".33")

    def row(offset):
        x = x0 + offset
        # epsilon decreases. Take its value at the left edge.
        upper = eps(x0 + offset.left(), d, e).right()
        J = J_bound(upper)
        J.below(".061")
        V = val(".5") - J
        K, T2, rho, j, P = geometry(x, d, e)
        ell = k * P / K
        gain = (
            k * V
            - k**2 * V * (1 + rho) * (1 - rho * V)
            - k**2 * T2 * J**2 / (K * (1 - ell * rho * (1 - V)))
        )
        return {"margin": H * gain * P**2 / (2 * K * K.sqrt()) - upper, "gain": gain}

    info = hull(row(a) for a in tiles(val("-.0032", "-.0004"), n))
    info["margin"].above(".0000029")
    info["gain"].above(0)
    eps(x0 - val(".0004"), d, e).below(".000024")
    J_bound(val(".000024")).below(".030")


def circle():
    """Loss, covariance determinant and the common change of height."""
    E = val(".000119")
    hi_K = val(".0142")
    lo_U = val(".701") * HALFROOT
    hi_U = val(".51").sqrt() * HALFROOT
    lo_U.above(".495")
    (1 + val(".90") / val("2.7")).below("1.34")
    # Expand 2(U-T/sqrt(2))(U+T/sqrt(2)).
    (2 * (2 * hi_U + val("1.34") * E) * val("1.34")).below("2.8")
    (1 + 2 * lo_U * H / hi_K.sqrt()).above(5)
    (val(".0009") + val("1.417") * val("1.34") * E).below(".0012")
    (val("2.8") * (one / 3 + H**2 / 5)).sqrt().below("1.15")
    r = alpha_error(E)
    (one / 3 - r).above(0)
    # prod(alpha) = 1/27 - r^2/6 + prod(f_i) when r=norm(f).
    lower = one / 27 - r**2 / 6 - r**2 * r / (3 * val(3).sqrt())
    lower.above(0)
    ((val(".5") + 9 * r / (3 * val(3).sqrt())) / (4 * lower)).sqrt().below("2.1")
    J_bound(E).below(".061")
    # Uniformly for ell <= .33, J < .061.
    ell, V, v = val(".33"), val(".439"), val(".561")
    (1 - ell * val("1.417") * v).above(".737")
    (val("1.415") - ell * (1 + val("1.417"))).above(0)  # numerator of mu / v
    (1 - val("1.5") * val(".13") * 2).above(0)
    D = 2 * (1 + ell) * (val("2.8") * E / 5).sqrt()
    D.below(".022")
    F = (1 + ell) * val(".061") + ell * v.sqrt() / 2
    F.below(".206")
    extra = -3 * val(".704") * (1 - ell) * V + val("2.25") / val(".737") * (
        val(".022") ** 2 + val(".51") * val(".206") ** 2
    )
    extra.below("-.50")
    inc = val(".90") / H
    cost = 2 * inc * (val("1.33") * hi_K).sqrt() + inc**2 * E / val("2.7")
    cost.below(".45")


def rectangle(x0, d, e, t, nx=4, nv=4):
    box = x0 + val("-.0004", ".000085")
    (1 + e - C * box + H * val(".0142").sqrt()).below(".505")
    (-1 / val("1.415")).above("-.71")  # L>0 implies Z>-.71
    data = hull(
        multiplier(x, v, d, e, t)
        for x in tiles(box, nx)
        for v in tiles(val(".47", ".53"), nv)
    )
    data["Psi_xx"].below(-499)
    data["Schur"].below(".023")
    data["U"].inside(".495", ".501")
    data["U_x"].mag().below(2)
    data["U_v"].mag().below(2)
    data["U1_x"].mag().below(6)
    data["U1_v"].mag().below(".002")
    data["Wp"].above(0)
    data["Wm"].above(0)
    data["D"].inside("5.5", "7.5")
    data["gam0"].above(0)
    data["tilt"].inside(0, ".33")
    data["m2 coefficient"].inside(0, ".024")
    data["kappa"].inside(".000005", ".00085")
    data["D1/A1"].mag().below(2)
    data["D0/A1"].mag().below(255)
    data["prefactor^2/kappa"].inside(0, ".21")


def errors():
    """Bound the angular errors and check tight rational equalities."""
    t, J, a = val(".000178"), val(".030"), val(".0000011")
    (1 - 2 * t).above(0)
    (3 - 6 * t).above("2.99")
    om = 1 / (val(".25") - J**2)
    om.below("4.02")
    (2 * om).sqrt().below("2.84")
    err = 4 * t * val(".505") ** 2 / 3
    (err * val("2.84")).below(".00018")
    (err * val("4.02") * a).below(".0000000004")
    # First quadratic form, diagonal slack and determinant.
    f = 1 + 2 * t * J / 3
    r, s = val("1.68"), val(".00025")
    slack = r - 1 - 2 * f * H**2
    slack.above(0)
    (slack * s - t**2 * (1 + H**2) ** 2).above(0)
    # Second quadratic form in A_2 and mathcal E.
    slack = val("2.1") - r - s
    slack.above(0)
    (slack * (60 - 4 * r - 255**2 * s) - (2 * r + 255 * s) ** 2).above(0)
    (val("5.5") - val("2.1")).above(3)
    assert (val(".00085") * val(".5")).r == scaled(".000425")
    (1 - 60 * val(".000425")).above(".95")
    # Young inequality is exact here.
    assert (4 * val(".006") * val(".00000135")).l == (val(".00018") ** 2).r
    (
        (val(".95") - val(".60")) * val(".000005")
        - val(".00000135")
        - val(".0000000004")
    ).above(0)
    assert (val(".006") + val(".024")).r == scaled(".030")
    val(".018").below(".024")
    # Triangle and Cauchy bounds for the angular covariance.
    H.below(".58")
    val(".21").sqrt().below(".46")
    (4 * J + 4 * J**2).below(".124")
    val(3).sqrt().below("1.74")
    (val(".58") * (1 + val(".124") / 3)).below(".61")
    (val(".46") * (1 + val(".124") / 3)).below(".49")
    small = val(".000001")
    ((2 * a + 4 * a**2) / 3).below(".000001")
    (4 * (J + a)).below(".13")
    # Subtract the distinguished configuration, group costs by J*, |dx|, sqrt(E).
    assert (2 * val(".495")).l == (3 * val(".330")).r
    J_cost = (
        val(".501") * 4 * (J + a) / 3 + 2 * small + val(".001") + small * val(".13")
    )
    (val(".330") - J_cost).above(".30")
    (3 + 2 * small).below("3.2")
    omega_cost = (
        (val(".501") * 8 * a**2 / 3 + small) * val("2.84") / val(".000005").sqrt()
    )
    (val(".49") + omega_cost).below(".50")
    final = (
        val(".030")
        / val(".30") ** 2
        * (
            val("1.74") ** 2 / val("2.99")
            + val(".61") ** 2 / 3
            + val(".50") ** 2 / val(".60")
            + val("3.2") ** 2 / 100
        )
    )
    final.below(1)


def main():
    bracket()
    shifts(D_BOX)
    x0, e, _, t = calibration()
    confine(x0, D_BOX, e)
    circle()
    variance_reduction(x0, D_BOX, e)
    rectangle(x0, D_BOX, e, t)
    errors()
    print("Calibration signs, 16 scale slices and both shift ranges passed.")
    print(
        "The central excess exceeds 0.000022. Geometry and variance bounds passed on 64 intervals each."
    )
    print(
        "The 4 by 4 Hessian and multiplier checks passed. The final Cauchy factor is below one."
    )


if __name__ == "__main__":
    main()
