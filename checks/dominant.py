"""Dominant answers at five and six flags. Run python3 -BS checks/dominant.py."""

from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def lower_log(x):
    x = Q(x)
    assert x > 0
    power = 0
    while x < 1:
        x *= 2
        power -= 1
    while x > 2:
        x /= 2
        power += 1

    def series(z):
        assert 0 <= z <= Q(1, 3)
        low = 2 * sum(z**j / j for j in range(1, 36, 2))
        return low, low + 2 * z**37 / (37 * (1 - z * z))

    return series((x - 1) / (x + 1))[0] + power * series(Q(1, 3))[int(power < 0)]


def upper_exp(x):
    x = Q(x)
    assert abs(x) <= 3
    if x < 0:
        return 1 / positive_series(-x)[0]
    return positive_series(x)[1]


def positive_series(x):
    assert 0 <= x <= 3
    value = term = Q(1)
    for i in range(1, 37):
        term *= x / i
        value += term
    return value, value + term * x / 37 / (1 - x / 38)


def psi(x):
    return 1 - x + x * lower_log(x) if x else Q(1)


def out(x):
    return (10**12 * x).__floor__()


def partitions(n, largest):
    if not n:
        yield ()
    for i in range(min(largest, n), 0, -1):
        for rest in partitions(n - i, i):
            yield (i,) + rest


def line(p, M, c, b1, b2, b3, s, C, alpha, r1, r2, r3):
    e = 1 - p

    def B(a):
        return p * (1 - upper_exp(a / p))

    def L(d, r):
        # Endpoint values of a single supporting tangent in the share r.
        assert d > 0 and 0 < r <= 1
        t = e + (p - e) * r
        return p + d * min(
            e * (lower_log(e / t) - r), p * (lower_log(d * r * p / t) - 1) + (1 - r) * e
        )

    assert 0 < c and b1 <= b2 and M >= 4
    assert B(c) >= -b1 and B(2 * c) >= -b2
    assert L(M, r1) > c * M - b1 and L(M / 2, r2) > c * M - b2
    assert B(-3 * s) >= b3 and s > 0

    # Groups of five, through h=4. Their cost increases thereafter.
    gain14 = 4 * B(-c) - b1 - 5 * C
    gain23 = 3 * B(-2 * c) - 2 * b2 - 5 * C
    assert min(gain14, gain23) > 0

    # A group of three split 1+2. One positive slope through h=11/6,
    # one global negative slope. Beyond this point the first cost suffices.
    H = Q(11, 6)
    gain12 = B(alpha) + 2 * B(-alpha - 3 * s) - 3 * b3
    assert gain12 > 0
    Bhi = p * (1 - 1 / upper_exp(-alpha / p))
    assert L(H, r3) > max(Bhi + alpha * H, 3 * (b3 - s * H))

    gain = [0, Q(5, 2) * c - b1, Q(5, 2) * c - b2, b3 - Q(5, 2) * s, 0, C]
    averages = {z: sum(k * gain[k] for k in z) / 5 for z in partitions(5, 5)}
    assert len(averages) == 7 and min(averages.values()) >= C
    print("split margins 1+2, 1+4, 2+3", *map(out, (gain12, gain14, gain23)))
    print("partition bounds", {z: out(y) for z, y in averages.items()})


def physical(n, p, M, c, C, u, L, tau, y, reported, j, bad):
    assert Q(1, 2) < p < 1 and 0 < u < 1 and 0 < c and 0 < C
    D = Q(5, 2) ** n
    assert L <= M * u and psi(u) > C
    assert D > L > 4 and (D - L) / n <= tau
    A = Q(11, 4)
    assert upper_exp(1) < A
    assert (D - L) / tau > 1
    assert upper_exp(1 + ((D - L) / tau - 1) / L) < A * L
    q = 2 * A / tau
    assert y > 1 and 1 - upper_exp(1 - 1 / y) / y**2 >= q
    # Tangent at y, evaluated at L/4.
    factor = 1 + (L / 4 - y) / y**2
    assert factor > 0 and L / 4 - factor * upper_exp(1 - 1 / y) > 0
    # Enclose the exact bound and target in opposite directions.
    B = (1 - upper_exp(-C)) / (1 + c * tau / p)
    Bhi = (1 - 1 / upper_exp(C)) / (1 + c * tau / p)
    target = n * (lower_log(Q(5, 2)) + Q(5, 6) * lower_log(Q(1, 3)))
    targethi = -n * (lower_log(Q(2, 5)) + Q(5, 6) * lower_log(3))
    assert B > reported and B > targethi
    for count, total in ((j, 5 ** (n - 1)), (bad, n * 5 ** (n - 1))):
        assert (total - count) * B > total * targethi
        assert (total - count - 1) * Bhi < total * target
    print(
        "n,p",
        n,
        p,
        "bound",
        out(B),
        "target ceiling",
        -out(-targethi),
        "exceptional words",
        j,
        "bad lines",
        bad,
        "word margin",
        out((1 - Q(j, 5 ** (n - 1))) * B - targethi),
    )


def run():
    print("Bounds and margins scaled by 10^12.")
    for row in [
        "2/3 5.31 .022 .0224 .0456 .0462 .0165 .00652 .06 .1678 .3624 .562",
        ".95 17 .05 .0514 .1055 .102 .036 .0147 .25 .00924 .0219 1",
    ]:
        line(*map(Q, row.split()))
    for n, row, j, bad in [
        (5, "2/3 5.31 .022 .00652 .885 4.69 19 1.36 .00399433", 14, 71),
        (5, ".95 17 .05 .0147 .8 13.6 17 2 .00770158", 308, 1541),
        (6, ".95 17 .05 .0147 .8 13.6 38.5 2 .00482186", 90, 540),
    ]:
        physical(n, *map(Q, row.split()), j, bad)


if __name__ == "__main__":
    run()
