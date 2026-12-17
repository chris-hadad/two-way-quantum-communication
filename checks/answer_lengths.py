"""Rate comparisons and length coverage, for the original signed calculation."""

from fractions import Fraction as Q
from math import isqrt
from opposite_chains import MEANS
from signed_tail import CASES

if not __debug__:
    raise SystemExit("Enable assertions.")


def ln(q):
    """Enclose ln for positive rationals by range reduction and a positive series."""
    q = Q(q)
    assert q > 0
    if q < 1:
        a, b = ln(1 / q)
        return -b, -a
    if q > 2:
        a, b = ln(q / 2)
        x, y = ln(2)
        return a + x, b + y
    z = (q - 1) / (q + 1)
    p = 2 * sum(z**i / i for i in range(1, 52, 2))
    return p, p + 2 * z**53 / (53 * (1 - z * z))


def up(q, scale=10**12):
    return -((-q * scale) // 1)


def lower(q, scale=10**12):
    return (q * scale) // 1


def dummy(n, size, d, F, G, w):
    # Put null contrast entries in the initial fixed-price product.
    w = Q(w)
    assert Q(5, 4) < w < 5 and n <= size and (size == 34 or n >= 27)
    M = Q(isqrt((Q(2, 5) * w * 10**40) // 1), 10**20)
    assert M > 0 and M**2 <= Q(2, 5) * w

    def price(j):
        return ((1 + w * Q(1 + j, 3 + 2 * j)) / (2 * M)) ** (size - n)

    return Q(F) * price(1) + Q(G) * price(d)


RATE = Q(".000781")
LONG = Q("4.0001")
Q2, L2 = ln(2)
Q3, L3 = ln(3)
D0, D1 = ln(Q(5, 2))


def short():
    assert Q(".000780491317") < D0 - 5 * L3 / 6 <= D1 - 5 * Q3 / 6 < Q(".000780491318")
    # Per-bank upper bounds on yield for 1–4 and deficit floors for 5–6.
    v4 = Q("3.66203")
    small = [ln(6)[1] / 2, (3 * ln(6)[1] + ln(7)[1]) / 4, Q(21969, 8000), v4]
    deficits = [(n * D0 - v) / n for n, v in enumerate(small, 1)]
    assert Q(10, 3) * Q3 - v4 > Q(".000010962227")
    five = Q(343540597, 86566750000) - Q(336290373, 13850680000) / 400
    six = Q(142009807, 30300000000)
    deficits.extend([five / 5, six / 6])
    assert min(deficits) > RATE
    print("1–6 deficit per flag, lower trillionths", *(lower(v) for v in deficits))
    assert (15 * ln(39)[0] + ln(40)[0]) / 16 > Q("3.665144009") > Q(10, 3) * L3


def ceilings():
    # The common single-reply inputs, then the 34- and 33-entry comparisons.
    fees = [
        (5, Q(".0162"), Q(".004096"), Q("3.0017")),
        (6, Q(".024"), Q(".006325"), Q("3.053")),
    ]
    caps = [MEANS[n][2] for n in range(7, 25)]
    for n, k in enumerate(caps, 7):
        fees.append((n, Q(3, 80), Q(3 * k, 80 * 10**6), Q("3.023")))
    fees.append((25, Q(".12211980"), Q(".0339") * Q(".99494"), Q("3.023")))
    fees.append(
        (26, Q(".112690"), dummy(26, 34, 8, ".013537", ".007979", "2.28"), Q("3.138"))
    )
    extra = ("3.295", "3.417", "3.539", "3.658", "3.775", "3.889")
    for n, J, w in zip(
        range(27, 33), extra, (228, 229, 230, 231, 231, 232), strict=True
    ):
        fees.append(
            (
                n,
                Q(".112624769"),
                dummy(n, 33, 7, ".012269854", ".009442322", Q(w, 100)),
                Q(J),
            )
        )
    fees.extend(
        [
            (33, Q(".112624769"), Q(".021712176"), LONG),
            (34, Q(".112690"), Q(".021516"), LONG),
        ]
    )
    assert [r[0] for r in fees] == list(range(5, 35))
    for n, c, k, j in fees:
        margin = c - j * k - n * RATE
        assert margin > 0 and j >= Q("3.0017")
        print(
            "Flags, J in ten-thousandths, cap upper and bank slack lower in trillionths",
            n,
            int(j * 10000),
            up(k),
            lower(margin),
        )
    # Clipping gives a list test under the physical prior at 32.
    n, c, k, j = fees[-3]
    lam = Q(".956592234")
    low, high = ln(lam)
    Klo, Khi = c + lam - 1 - high, c + lam - 1 - low
    assert 0 < k < Klo
    assert k / Klo < Q(".19834")
    assert (c - n * RATE) / Khi > Q(".77144")
    assert (c - n * RATE - 3 * k) / Khi > Q(".17644")


def later():
    # Read both price coefficients from each original row to avoid
    # a second, potentially inconsistent transcription of their sums.
    rows = CASES
    assert rows[4][0:2] == (52, 81) and sum(rows[4][4:6]) == 27_000_000
    rho = Q(".99494")
    ns = []
    for a, b, c, _, f, g, _ in rows:
        k = f + g
        margin = min(
            c - LONG * k * rho ** (n - a) - n * 781000 for n in range(a, b + 1)
        )
        if a == 52:
            assert margin > 1_301_409
        for n in range(a, b + 1):
            assert c - LONG * k * rho ** (n - a) > n * 781000
            ns.append(n)
    assert ns == list(range(35, 300))
    assert LONG * (rho / (1 - RATE / 2)) ** 300 < 1 and rho < 1 - RATE / 2
    print("Signed comparison checked from 35 to 299, Jensen from 300")


def rates():
    slopes = (Q(".528320541"), Q(".528320651"))
    for title, y in [
        ("Uniform", (D1 - RATE) / Q2),
        ("Four, all labels", Q("3.66203") / (4 * Q2)),
    ]:
        direct = 2 * y / 5
        split = L3 / (8 * Q2) + y / 4
        print(
            title,
            "upper trillionths per flag, direct and split",
            up(y),
            up(direct),
            up(split),
        )
        assert direct < slopes[0] and split < slopes[1]
    assert Q3 / (3 * L2) > Q(".5283208335")
    C = (4 + 2 * L3 / Q2) / 3
    assert C + Q(1, 2) < Q("2.889975001") < 2 * ln(6)[0] / L2
    assert Q("3.4906015629") < Q(5, 2) + Q(5, 8) * Q3 / L2
    assert Q(5, 2) + Q(5, 8) * L3 / Q2 < Q("3.4906015630")
    print("Earlier calculation through 6 and from 33. For the extension run projection_rates.py.")


if __name__ == "__main__":
    short()
    ceilings()
    later()
    rates()
