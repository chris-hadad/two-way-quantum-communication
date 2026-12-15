"""Rational comparison for a 16 percent prefix. Run with python3 -B.

The final arithmetic assumes the late price. It does not test the late tree.
"""

from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import factorial

from sample_edges import binary, check, check_witness, coefficients, hi, lo, propose

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


RHO = Q(".16")
EPS = Q(".0036")
SLOPE = Q(".00989468")
H = (Q(1), Q(".66870361"), Q(".5080614"))
EARLY = Q(".0021488")
LATE = Q(".000895")
PIH = Q(2, 5)
LINES = [
    (Q(a), Q(b))
    for a, b in [
        (".208", "1"),
        (".08", ".3"),
        (".03", ".1"),
        (".01575", ".05"),
        (".00674", ".02"),
        (".00366", ".01"),
        ("0", "0"),
    ]
]


def check_tangents():
    for a, b in LINES:
        best = []
        for counts in combinations_with_replacement(range(3), 3):
            for bits in product((0, 1), repeat=3):
                v = coefficients(counts, bits, EPS, SLOPE, H)
                v[0] -= b
                best.append(-check_witness(v, propose(v)) - a)
        check(len(best) == 80 and min(best) > EARLY)
        print(
            "80 tangents",
            a,
            b,
            "spare >",
            int((min(best) - EARLY) * 10**9),
            "times 10^-9",
        )


def binary_gap(s):
    return binary((2 + s) / 3, Q(4, 5), lo) / RHO - binary(s, PIH, hi)


def low_coeff(s):
    # a times a_{1+2a} is increasing in a. See the random prefix argument.
    t = 2 * (1 - s) / (2 + s)
    b = 1 + 2 * t
    mixed = (b * lo(b) - b + 1) / (6 * t) if t else Q(0)
    ll = (Q(3, 2) * lo(Q(3, 2)) - Q(1, 2)) / 3
    return mixed + ll


def low_shortfall(s):
    # Maxima of three affine upper bounds on consecutive intervals.
    c = low_coeff(s) / RHO
    r, t = Q(".43"), Q(".73")
    return max(
        Q(0),
        r * (Q(5, 6) - c),
        *(hi(Q(3, 2)) - Q(1, 3) + z * (Q(2, 3) - c) for z in (r, t)),
        *(hi(2) - Q(1, 2) + z * (Q(1, 2) - c) for z in (t, Q(2))),
    )


def check_scalar():
    half = Q(1, 2)
    turn = 2 * RHO / (1 - RHO)
    check(low_coeff(half) > RHO * Q(5, 6))
    points = [Q(0)] + [(a - c) / (b - d) for (a, b), (c, d) in zip(LINES, LINES[1:])]
    check(points == sorted(points) and points[-1] < turn < PIH < half)
    check(LINES[-1] == (0, 0))
    gaps = []
    for s, (a, b) in zip(points, LINES):
        check(a - b * s == max(c - d * s for c, d in LINES))
        gaps.append(binary_gap(s) + a - b * s)
    check(min(gaps) > 0)
    print(
        "7 binary endpoints through 0.5, nonstationary slack >",
        int(min(gaps) * 10**9),
        "times 10^-9",
    )
    tail = [
        binary_gap(Q(i, 500)) - (1 - Q(i, 500)) * low_shortfall(Q(i + 1, 500))
        for i in range(250, 500)
    ]
    check(min(tail) > 0)
    print("250 intervals from 0.5 to 1, slack >", int(min(tail) * 10**9), "times 10^-9")


def compare(rho, allowed, rounding):
    price = rho * EARLY + (1 - rho) * LATE
    gap = hi(Q(5, 2)) - 5 * lo(3) / 6
    spare = price - Q("1.285") * gap
    mixed = spare - allowed * (price + EPS * gap)
    check(spare - Q("2e-12") > rounding and mixed > 0)
    print(
        "Assuming late bound, prefix",
        rho,
        "price",
        price,
        "uniform spare >",
        int(spare * 10**12),
        "times 10^-12",
    )
    print(
        "Mixed threshold exceeds",
        int(spare * 10**10 / (price + EPS * gap)),
        "times 10^-10",
    )
    print("At defect fraction", allowed, "spare >", int(mixed * 10**12), "times 10^-12")
    print("Uniform score drop >", int(spare * 10**12 / Q("1.2886")), "times 10^-12")


def check_hh():
    c = 5 * lo(3) / 6
    drop = Q(".00007192")
    r = Q(".0000064")
    v = PIH + (1 - PIH) * r
    cost = r * hi(v / r) + (v - r) * hi(v / (v - r))
    check(lo(v / r) + PIH * lo((v - r) / v) > 5 * hi(3) / 6)
    check(drop + r * (c - drop) - cost > Q(".000000704"))
    print("HH extension verified through 0.0000064")


def balanced():
    d = Q(".000003")
    k = d / (1 - d)
    early_max = hi(5) + EPS * 5 * hi(3) / 6 + PIH * SLOPE - EARLY
    late_max = hi(4) + EPS * 5 * hi(3) / 6 + Q(".0315") + PIH * Q(".0085") - LATE
    bound = Q("1.62")
    check(max(early_max, late_max) < bound)
    e_lower = sum(Q(1, factorial(i)) for i in range(13))
    error = (
        Q("1.085") * 9 * k * k
        + Q(".006") * k
        + 5 * d * bound
        + d * (Q("2.5") * hi(Q("2.5")) + 5 / e_lower)
    )
    c = 5 * lo(3) / 6
    spare = RHO * EARLY + (1 - RHO) * LATE - Q("1.285") * (hi(Q("2.5")) - c)
    ordinary = (spare - error) / Q("1.2886")
    entropy_cost = d * hi(1 / d) + (1 - d) * hi(1 / (1 - d))
    result = (1 - d) * ordinary + d * c - entropy_cost
    check(result > Q(".000005029"))
    print("Balanced d=0.000003 ordinary drop >", int(ordinary * 10**12), "times 10^-12")
    print("Balanced full score drop >", int(result * 10**12), "times 10^-12")


if __name__ == "__main__":
    check_tangents()
    check_scalar()
    compare(Q(".095"), Q(".0109"), Q(".000011179"))
    compare(RHO, Q(".08437"), Q(".00009267665"))
    check_hh()
    balanced()
