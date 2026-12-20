"""One-sided checks for the error estimates and rate bounds in the paper."""

from fractions import Fraction as Q
from math import comb
import sys


def log_floor(x):
    """Lower bound on ln(x), with a rational geometric tail for ln(2)."""
    x = Q(x)
    assert x > 0
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2) ** k:
        k -= 1

    def series(y):
        assert 1 <= y <= 2
        z = (y - 1) / (y + 1)
        return sum(2 * z**i / i for i in range(1, 34, 2))

    # The first omitted term is at most 2/(35*3^35), ratio at most 1/9.
    tail = Q(9, 4 * 35 * 3**35)
    return series(x / Q(2) ** k) + k * series(Q(2)) + min(k, 0) * tail


def log_ceil(x):
    return -log_floor(1 / Q(x))


def h_up(x):
    return -x * log_floor(x) - (1 - x) * log_floor(1 - x)


def show(x):
    assert x > 0
    return f"{int(x)}.{(x % 1) * 10**9 // 1:09d}"


L2 = log_ceil(2)
D = Q(".02042")
MU = Q(".68284271247462")


def short():
    assert Q(1, 1000) / 2 >= Q(1, 4000)
    assert log_floor(2) > 3 * log_ceil(Q(5, 4))
    assert h_up(Q(".001")) < Q(".008")

    def gap(n, p):
        return (-Q(".999") * log_ceil(p) - Q(".008") - L2) / n - D

    six = Q(".315711")
    pair, triple = [Q(4**j + 3**j - 2**j, 5**j) for j in (2, 3)]
    assert (pair, triple) == (Q(".84"), Q(".664"))
    table = {}
    for n in range(8, 36):
        if n == 8:
            p = six
        elif n == 10:
            p = six * pair
        else:
            k = (n + 2) // 3
            u, v = 3 * k - n, n - 2 * k
            assert min(u, v) >= 0 and 2 * u + 3 * v == n
            p = pair**u * triple**v
        table[n] = gap(n, p)
    assert min(table, key=table.get) == 8
    assert table[8] > Q(".0359") and table[10] > Q(".042")
    assert -Q(".999") * log_ceil(triple) / 3 - D > Q(".115")
    print("8 to 35, minimum at 8, gap above", show(table[8]))
    for n in (9, 10, 11, 13):
        print(n, "gap above", show(table[n]))
    x = (-Q(".874") * log_ceil(Q(".00032")) - Q(".38") - 3 * L2) / 54 - D
    assert x > Q(".064")
    print("Explicit 54, gap above", show(x))


def long(n, q, lam, vol, m, eta, h, prob, zero, cap, g):
    t = int((n + 1) * q)
    assert t == n * q and 2 <= t < n / 2
    assert h_up(q) < lam * log_floor(2)
    atom = comb(n, t) * q**t * (1 - q) ** (n - t)
    assert (1 - q) * atom / (1 - 2 * q) < vol
    # The bound on the bad high maps decreases with n.
    assert ((Q(5, 2) * vol) ** 2) * 2**m < 2 ** int((1 - 2 * lam) * n)
    assert 2 * lam * n == int(2 * lam * n)
    assert (eta - Q(1, 2**m)) / 2 >= Q(1, 4000)
    assert Q(t, t + m) * log_floor(2) > log_ceil(Q(5, 4))
    assert h_up(eta) < h
    c = Q("1.01")
    assert (1 - Q(1, 2**12)) ** -3 < c
    if n == 36:
        assert (q, lam, m) == (Q(1, 18), Q(1, 3), 3)
        assert 1 - c * vol * (1 + Q(1, 4096)) > prob
        factor = 1
    else:
        assert (n, q, lam, m) == (500, Q(".11"), Q(1, 2), 4)
        assert Q("11.314") ** 2 > 2**7
        assert 1 - c * vol * (Q("11.314") + Q(1, 8)) > prob
        factor = Q(1, 8)

    assert -log_ceil(MU) - lam * L2 > g
    # Check the zero-word factor by raising to an integer power.
    mu_lo = MU - Q(1, 10**14)
    assert (mu_lo - Q(".4")) ** 2 < Q(".08") < (MU - Q(".4")) ** 2
    assert Q(4, 5) ** n < zero * mu_lo**n * 2 ** int(n * lam)
    assert factor + c * zero / prob < cap
    charge = (1 - eta) * log_ceil(cap) + h + m * L2
    assert (1 - eta) * log_floor(cap) + h + m * log_floor(2) > 0
    active = (1 - eta) * g - D - charge / n
    print("From", n, "active gap above", show(active))
    if n == 36:
        for size in range(36, 40):
            a = size - size % 3
            assert size // 18 == a // 18
            x = Q(a, size) * ((1 - eta) * g - charge / a) - D
            print(size, "gap above", show(x))
        assert Q(36, 38) * (active + D) - D > Q(".03665")
    else:
        assert active > Q(".0100")
        assert 5 / L2 > Q("7.21")


def limits():
    for q in (Q(1, 18), Q(".11")):
        r = max(log_ceil(Q(5, 4)), h_up(q))
        x = -log_ceil(MU) - r - log_ceil(Q(25, 24)) / 2
        assert x > (Q(".1379") if q == Q(1, 18) else Q(".01456"))
        print("Limiting gap at", q, "above", show(x))
    assert -log_ceil(MU) - L2 / 2 - log_ceil(Q(25, 24)) / 2 > Q(".0145")
    assert h_up(Q(1, 18)) < log_floor(Q(5, 4))
    # Finite, fixed-parameter surprise comparison, in bits.
    assert Q(1, 4000) ** 2 > Q(1, 2**24)
    assert 2**4 / Q(1, 2**24) == 2**28
    assert 2 * 8 * 784 == 4 * 56**2


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:]:
        raise SystemExit("Run with assertions enabled and no arguments.")
    assert log_ceil(Q(25, 24)) / 2 < D
    short()
    long(
        36,
        *map(Q, ["1/18", "1/3", ".30"]),
        3,
        *map(Q, [".126", ".38", ".69", ".075", "1.11", ".15"]),
    )
    long(
        500,
        Q(".11"),
        Q("1/2"),
        Q(".07"),
        4,
        *map(Q, [".063", ".24", ".19", ".0001", ".13", ".0349"]),
    )
    limits()
