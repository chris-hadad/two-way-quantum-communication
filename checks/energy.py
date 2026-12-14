"""Outward rational tests for the conditional product bound. Natural logs."""

from fractions import Fraction as Q
from math import isqrt

from fresh import ln

if not __debug__:
    raise SystemExit("Enable assertions.")

DELTA = Q("0.00130")
STEP = Q("0.012")
UNIT = 10**12


def root(x, up=True):
    assert x >= 0
    lo = isqrt((x.numerator * UNIT**2) // x.denominator)
    return Q(lo + int(up), UNIT)


def inputs():
    # Costs of five nested signed level sets by their sizes.
    t = Q("0.026")
    assert t**2 > DELTA / 2
    edge = Q("0.065")
    p = 2 * edge
    upper = (
        p * ln(1 / p, True)
        + (1 - p) * ln(1 / (1 - p), True)
        + edge * ln(3, True)
        + (Q("0.6") + t) * ln(2, True)
    )
    assert upper < Q("0.892") < ln(Q("2.5"), False) - DELTA
    costs = (Q("0.2") - t, edge, Q("0.2") - 2 * t, Q("0.2") - t, Q("0.2") - 2 * t)
    lower = 1 / (2 * sum(1 / b for b in costs))
    assert lower > STEP
    gap = ln(Q("2.5"), True) - 5 * ln(3, False) / 6
    assert DELTA - gap > Q("0.0005195")
    print("Pair expansion, energy and threshold pass.", float(upper), float(lower))


def box(d0, d1, i0, i1, k, depth=0):
    """Enclose D(prior endpoint||uniform) and the two pair divergences."""
    if d0 + i0 > DELTA:
        return 0, 0, Q(0)
    s = root(d1 / 2)
    beta = 2 * root(i1 / STEP) + i1 / STEP
    g = DELTA - d0 - i0
    base = Q(k, 5) - s
    d = base * (1 - beta) - root(g)
    if d > g and beta < 1:
        err = root(g / (d - g))
        den = root(Q("0.2") - s, False)
        low = root(1 - beta, False) - 2 * err / den
        high = root(1 + beta) + 2 * err / den
        affinity = 2 * root(d * (1 - d), False) - err
        if low > 0 and affinity > 0:
            ratio = (high / low) ** 2
            assert ratio >= 1
            cost = root(g * (3 + ratio + 1 / ratio) / 4) / affinity
            total = cost + s + Q(k, 5)
            if total < Q(1, 2):
                return 1, depth, total
    assert depth < 24, (d0, d1, i0, i1, k)
    # Split the larger axis. The two closed boxes cover their parent.
    if i1 - i0 >= d1 - d0:
        mid = (i0 + i1) / 2
        cases = [(d0, d1, i0, mid), (d0, d1, mid, i1)]
    else:
        mid = (d0 + d1) / 2
        cases = [(d0, mid, i0, i1), (mid, d1, i0, i1)]
    a, b, c = zip(*(box(*case, k, depth + 1) for case in cases))
    return sum(a), max(b), max(c)


if __name__ == "__main__":
    inputs()
    for side in (1, 2):
        count, depth, worst = box(Q(0), DELTA, Q(0), DELTA, side)
        assert count > 0 and worst < Q(1, 2)
        print(
            "Small side, boxes, depth, upper test",
            side,
            count,
            depth,
            f"{float(worst):.12f}",
        )
