"""Exact checks of the classical readouts and the limiting conic certificates."""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
import sys

if not __debug__ or sys.argv[1:]:
    raise SystemExit("Enable assertions and use no arguments")


@dataclass(frozen=True)
class Bounds:
    """Closed rational interval. Division below uses positive denominators."""

    lo: F
    hi: F

    def __add__(self, other):
        b = interval(other)
        return Bounds(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Bounds(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        b = interval(other)
        ends = [x * y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Bounds(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = interval(other)
        assert b.lo > 0
        return self * Bounds(1 / b.hi, 1 / b.lo)

    def __rtruediv__(self, other):
        return interval(other) / self


def interval(x):
    if isinstance(x, Bounds):
        return x
    assert type(x) in (int, F)
    return Bounds(F(x), F(x))


def root(x, digits=12):
    x, unit = interval(x), 10**digits
    assert 0 <= x.lo <= x.hi
    lo = isqrt((x.lo * unit**2).__floor__())
    hi = isqrt((x.hi * unit**2).__floor__()) + 1
    assert lo**2 <= x.lo * unit**2 <= x.hi * unit**2 < hi**2
    return Bounds(F(lo, unit), F(hi, unit))


H, C = F(1, 3), F(2, 3)  # h^2 and c^2
HALF = F(1, 2)
LOWER = F(".712212811")
GRID = (F(-1), F(0), F(1))


def variance():
    # The identities below are quadratic at most in each variable.
    # Here r,t stand for either same-label differences or opposite-label
    # sums, and h is free. For differences use (r_i+r_j)^2-r^2=4r_i r_j.
    for h, r, t in product(GRID, repeat=3):
        s, w = r - h * t, t - h * r
        assert s + h * w == (1 - h * h) * r
        assert s * s - w * w == (1 - h * h) * (r * r - t * t)
    for n, length2 in ((2, C), (3, HALF)):
        assert length2 * 2 * (1 - F(1, n)) == C
        for z in product(GRID, repeat=n):
            # z_i = b_i*r_i in the same-label inequality.
            pairs = sum(x * y for x, y in combinations(z, 2))
            gaps = sum((x - y) ** 2 for x, y in combinations(z, 2))
            assert 2 * n * pairs + gaps == (n - 1) * sum(z) ** 2

    d = LOWER

    def shifted(t, p):
        return t * t + 2 * t * p / d + p * p

    # For an active name, d*x+p >= |g*p| implies
    # p >= -d*x/(1+g) = -(1-g)*x/d. This includes x=0.
    g = root(1 - d * d, 18)
    assert 0 < g.lo < g.hi < 1
    for x, y, p, q in product(GRID, repeat=4):
        # The active distance equation supplies the second moment about
        # the old center. Recentring s at shift p adds p^2 to the difference.
        assert d * d * shifted(x, p) == (d * x + p) ** 2 - (1 - d * d) * p * p
        assert x * x + y * y == HALF * ((x + y) ** 2 + (x - y) ** 2)
        K = 1 - x * x - y * y
        slack = (1 + p + q) ** 2 - shifted(x, p) - shifted(y, q)
        assert slack == K + 2 * (1 - x / d) * p + 2 * (1 - y / d) * q + 2 * p * q
        if q == -p:
            assert slack == K + 2 * (y - x) * p / d - 2 * p * p

    # D=(3c-1)/2. Compare the constant and c coefficients of
    # 4(c-D)^2 and 4h^2(D^2-1/2), then check the unsquared signs.
    c = root(C, 18)
    D = 1 / c - HALF
    assert 3 * C == 2 and 1 + C == H * (9 * C - 1) and -2 == -6 * H
    assert 0 < D.lo < D.hi < c.lo and D.lo**2 > HALF
    assert H / 2 == C / 4  # h/sqrt(2)=c/2 in the binary witness
    print(
        "Active variance identities and the binary equality c = D + h sqrt(D^2-1/2) passed."
    )


def lower_bound():
    d = LOWER
    c, h, r = (root(x, 18) for x in (C, H, HALF))
    D = 1 / c - HALF
    ell, b = (c + r) / 2, (c - r) / 2
    assert r.hi < d < D.lo and b.lo > 0
    assert ell.lo > d + root((H + 2 * b * b) * (d * d - HALF), 18).hi

    m = 1 / (2 * d)
    k = 1 - 2 * m * m
    delta = F(".025")
    assert 0 < k == 1 - m / d < HALF and m > F(".702")
    assert m - root(k / 2, 18).hi > F(".617")
    assert m - delta > F(".677")
    assert 4 * root(k, 18).hi < h.lo

    def norm2(a, q):
        return a * a + 2 * a * q / d + q * q

    # These two differences control the derivative in a and the second
    # derivative in q. In particular the first square root grows at least
    # as fast as a for positive a and nonnegative q.
    ratio = 1 / d**2 - 1
    for a, q in product(GRID, repeat=2):
        assert (a + q / d) ** 2 - norm2(a, q) == ratio * q * q
        assert (a / d + q) ** 2 - norm2(a, q) == ratio * a * a
    assert ratio > 0 and c.lo > r.hi
    # The positive part of F'' is at most h*L^2/k^(3/2), with
    # L=k at a=m and L=0 at a=m+delta. Norm squared increases in q.
    for a, end, minimum in (
        (m, F(".20"), F(".0006")),
        (m + delta, F(".35"), F(".003")),
    ):
        L = max(0, 1 - a / d)
        assert L == (k if a == m else 0)
        top = norm2(a, end)
        assert c.lo * a * a * ratio / (top * root(top, 18).hi) > h.hi * L * L / (
            k * root(k, 18).lo
        )
        for q in (F(0), end):
            value = (
                c * root(norm2(a, q), 18)
                + (2 * m - a) * r
                - 1
                - q
                - h * root(k + 2 * L * q, 18)
            )
            assert value.lo > minimum
    offset = delta / d
    assert k + F(".7") * (k - offset) < 0  # y >= m+delta would force q_B<.35

    # x=m-z, y=m+z, 0<=z<delta. Substitute both pairs of
    # opposite-sign shifts. The terms discarded in the two upper
    # bounds are nonpositive. Each identity is quadratic at most.
    for z, p, q in product(GRID, repeat=3):
        x, y = m - z, m + z
        K = 1 - x * x - y * y
        assert K == k - 2 * z * z
        first = K - 2 * (1 - x / d) * p + 2 * (1 - y / d) * q - 2 * p * q
        second = K + 2 * (1 - x / d) * q - 2 * (1 - y / d) * p - 2 * p * q
        assert (
            first + 2 * z * z + 2 * z * (p + q) / d == k * (1 + 2 * q) - 2 * (k + q) * p
        )
        assert second + 2 * z * z + 2 * (delta - z) * (p + q) / d == (
            k - 2 * (k - offset) * p - 2 * (p - k - offset) * q
        )

    # p_A is bounded by a decreasing fraction of q_B. For q_A the
    # fraction in p_B also decreases. Check the derivative numerators.
    pA, pB, qB = F(".05"), F(".13"), F(".20")
    assert k * (2 * k - 1) < 0 and k * (1 + 2 * qB) / (2 * (k + qB)) < pA
    assert 0 < k < offset < k + offset < pB
    assert 2 * (k - offset) * (k + offset) - k < 0
    assert (k - 2 * (k - offset) * pB) / (2 * (pB - k - offset)) < pB

    # H(t,p)=ratio*p^2 / (t-p/d + sqrt(norm2(t,-p))).
    # The denominator increases in t and decreases in p on the box.
    # Check both partial derivative signs and positivity at the worst corner.
    t = F(".677")
    assert t > pB / d and t / d > pB and norm2(t, -pB) > 0

    def loss(t, p):
        return t - p / d - root(norm2(t, -p), 18)

    losses = loss(t, pA) + loss(F(".702"), pB)
    assert 1 - pA - pB == F(".82")
    assert losses.hi < F(".019") < F(".82") * (1 / d - 1 / D.lo)
    denominator = t - pB / d + root(norm2(t, -pB), 18).lo
    assert ratio < F("1.1") * denominator
    assert F("1.1") * (c.hi + r.hi) < 2
    # Check the interpolation including zero shifts. These endpoint
    # controls use the smallest allowed B interval [-.13,.20].
    for p, q in product((F(0), pA), (F(0), pB)):
        law = [(F(0), F(1))] if p + q == 0 else [(-p, q / (p + q)), (q, p / (p + q))]
        for shift, weight in law:
            mix = (qB + shift) / (pB + qB)
            assert weight >= 0 and 0 <= mix <= 1
            assert -pB * mix + qB * (1 - mix) == -shift
        assert sum(w for s, w in law) == 1 and sum(s * w for s, w in law) == 0
        assert sum(s * s * w for s, w in law) == p * q
    print("All finite readout lower-bound comparisons at d=0.712212811 passed.")


def centers(a, q):
    # First two components are coefficients of t1,t2 along e. Then
    # come the components along u_+,u_- and the radius.
    return (
        [(1, 0, i * a, 0, a) for i in (-1, 1)]
        + [(0, -1, 0, i, 1) for i in (-1, 1)]
        + [(0, 0, 0, 0, q)]
    )


def contacts():
    # Write u=sqrt(6a). With a=u^2/6 and q=a/(1+a+u), clear
    # (1+a+u)^4. All identities have degree at most ten in u.
    for u in map(F, range(11)):
        a = u * u / 6
        q = a / (1 + a + u)
        one, two = 2 * a * q + q * q, 2 * q + q * q
        cross = q * (u - q)
        assert cross * cross == one * two
        assert one + two + 2 * cross == 2 * a
        for left, right in combinations(centers(a, q), 2):
            i, j, x, y, _ = [v - w for v, w in zip(left, right, strict=True)]
            distance2 = i * i * one + j * j * two + 2 * i * j * cross + x * x + y * y
            assert distance2 == (left[4] + right[4]) ** 2


def raw(a, m, q, ht1, ht2, cd, transverse, g):
    # Return 2(1+m) times the score directly from the five input effects.
    # Rows contain label, output weight, signed direction and height.
    rows = [(1, HALF, i, 0) for i in (-1, 1)]
    rows += [(-1, HALF / (1 + m), i, -m) for i in (-1, 1)]
    rows += [(-1, m / (1 + m), 0, 1)]
    total = 0
    for (label, w, i, z), (s, t, x, y, radius) in zip(rows, centers(a, q), strict=True):
        longitudinal = label * (s * ht1 + t * ht2)
        side = x if label == 1 else y * transverse
        total += w * ((1 + z * g) * (longitudinal - radius) + cd * i * side)
    return (1 + m) * total


def reduced(a, m, q, ht1, ht2, cd, transverse, g):
    A = (cd - 1) * a + ht1 + ht2 - 1
    B = A + (1 + g) * (1 - ht2 - q)
    return A + cd * transverse + m * B


def score(a, m, d):
    u = root(6 * a, 18)
    q = a / (1 + a + u)
    assert 0 < q.lo < q.hi < u.lo  # positive t1*t2 in the contact identity
    t1 = root(2 * a * q + q * q, 18)
    t2 = root(2 * q + q * q, 18)
    h, c = root(H, 18), root(C, 18)
    g, w = root(1 - d * d, 18), root(1 - m * m, 18)
    assert 0 < m < 1 and LOWER < d < (1 / c - HALF).lo
    # Both output POVMs are normalized, with unit Bloch directions.
    signed, third = HALF / (1 + m), m / (1 + m)
    assert 2 * HALF == 2 * signed + third == 1 and 2 * m * signed == third
    assert (1 - m * g - d * w).lo > 0 and (1 - h * t2 - q).lo > 0
    direct = raw(a, m, q, h * t1, h * t2, c * d, w, g)
    A = (c * d - 1) * a + root(2 * a * H, 18) - 1
    B = A + (1 + g) * (1 - h * t2 - q)
    formula = A + c * d * w + m * B
    return min(direct.lo, formula.lo), max(direct.hi, formula.hi)


def witnesses():
    contacts()
    # Multiplying the direct sum by 1+m cancels the only denominator
    # depending on m. Both expressions are affine in each argument.
    for values in product((F(0), F(1)), repeat=8):
        assert raw(*values) == reduced(*values)
    a, m = F(".331459"), F(".493545")
    assert score(a, m, F(".712216033"))[0] > F("2e-10")
    assert score(a, m, F(".712216032"))[1] < 0
    print(
        "All ten contacts passed. At d=0.712216033 the five-outcome score times 2(1+m) exceeds 2e-10."
    )

    # Trine. For r=1/sqrt(2), h*t1=(5r-3)/3, h*t2=1-r, q=3r-2.
    # Check each quadratic by reducing modulo 2r^2-1.
    def trine_terms(r):
        a, q = F(1, 3), 3 * r - 2
        first, second = (5 * r - 3) / 3, 1 - r
        return (
            q * (1 + a + 2 * r) - a,
            first**2 - H * (2 * a * q + q * q),
            second**2 - H * (2 * q + q * q),
        )

    assert (
        trine_terms(F(-1)) == trine_terms(F(1)) == tuple(-v for v in trine_terms(F(0)))
    )
    assert C * (1 - HALF**2) == HALF
    for r, cd, d, g in product((F(0), F(1)), repeat=4):
        A = (cd - 1) / 3 + (5 * r - 3) / 3 + 1 - r - 1
        B = A + (1 + g) * (1 - (1 - r) - (3 * r - 2))
        assert 2 * (A + r * d + HALF * B) == 2 * r * d + cd + (2 - 2 * r) * g - 2
    d = F(".71225")
    r = root(HALF, 18)
    assert 5 * r.lo > 3 and 3 * r.lo > 2 and r.hi < 1
    six = (2 * r + root(C, 18)) * d + (2 - 2 * r) * root(1 - d * d, 18) - 2
    assert min(2 * score(F(1, 3), HALF, d)[0], six.lo) > F(".0000019")
    print("At d=0.71225 six times the X and trine score exceeds 0.0000019.")


def visibility():
    h, c = root(H), root(C)
    a = b = F(".34683661")
    p, q = F(".72166180"), F(".40287708")
    j1, j2 = root(a * q), root(b * p)
    # Both channel inequalities are equalities by choice of the radicals.
    for v, margin in ((F(".8370243"), F("5e-8")), (F(".83702431"), F(0))):
        x, y, m = 1 + h * v, 1 - h * v, c * v
        assert 0 < v < 1 and a == b and min(a, b, p, q) > 0
        assert x.lo > max(a, p) and y.lo > max(b, q)
        size = (m - j1) * (m - j1) + (m - j2) * (m - j2)
        assert ((x - a) * (y - q) - size).lo > margin
        assert ((y - b) * (x - p) - size).lo > margin
    L, R, s, t, u, w = map(
        F,
        (
            ".860717084",
            ".509083589",
            ".080019274",
            "1.581964666",
            ".352926854",
            ".798613435",
        ),
    )
    assert min(L, R, s, t, u, w) > 0
    assert L * L + R * R < 1 and (root(s * w) + root(t * u)).lo > 1
    assert s + t > L * L / w + R * R / u
    # Difference between the two sides of the dual bound is affine in v.
    v = F(".8370244")
    slope = 2 * c * (L + R) + h * ((t + w) - (s + u))
    gap = 2 * c * v * (L + R) - (s + u) * (1 + h * v) - (t + w) * (1 - h * v)
    assert slope.lo > 0 and gap.lo > F("1.8e-7")
    assert (slope * v - (s + u + t + w)).lo > F("1.8e-7")
    assert (slope * F(".8370243") - (s + u + t + w)).hi < 0
    print(
        "Strict primal and dual margins passed. The right limit lies in (0.8370243, 0.8370244)."
    )


if __name__ == "__main__":
    variance()
    lower_bound()
    witnesses()
    visibility()
