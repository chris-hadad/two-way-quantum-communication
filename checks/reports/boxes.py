"""Directed bounds on the sum of the uniform RMS norms of the likelihoods.

The scalar inequalities and analytic tail are proved separately. All
finite box-count bounds here are evaluated with integers and fractions.
The weighted width is W sqrt(1 - sum(p_s^2)), for uniform report means p_s.
"""

from fractions import Fraction as Q
from functools import cache
from math import comb

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

S = 10**18
DELTA = Q(781, 10**6)
TIGHT_DELTA = Q(780492, 10**9)
TIGHT_FLOOR = Q("1.64817669")


def log_pair(x):
    """Enclose S ln(x) by integers. All calls have 1 <= x <= 3."""
    assert 1 <= x <= 3
    z = (Q(x) - 1) / (x + 1)
    lower = 2 * S * sum(z**k / k for k in range(1, 91, 2))
    upper = lower + 2 * S * z**91 / (91 * (1 - z * z))
    return lower // 1, -(-upper // 1)


L2, H2 = log_pair(2)
L3, H3 = log_pair(3)
LC, HC = log_pair(Q(5, 2))
LIST = [
    # Last n, 1000 H, 1000 b, 1000 tau, lower bound in millionths
    (8, 3900, 51700, 1078, 1647966),
    (12, 3900, 32000, 1070, 1693044),
    (20, 4100, 21000, 1100, 1773518),
    (34, 4600, 16000, 1120, 1914035),
    (50, 5400, 11000, 1180, 2141797),
    (74, 6600, 10000, 1250, 2436941),
    (100, 8000, 9000, 1300, 2883030),
    (128, 10000, 9000, 1390, 3413177),
]


def lower_bound(n, h, b, tau):
    """Evaluate the dual bound using the coarser gap DELTA."""
    assert 2 * b >= h > 0 and tau >= 1000
    m = 2 * b - h
    lt, ht = log_pair(Q(tau, 1000))
    a_lo = Q((2 * h + m) * S - 2 * b * ht, 2000 * S)
    price = Q(m, 2 * tau)
    den = 5**n

    @cache
    def penalty(e, i):
        """Round S times the whole scalar maximum upward."""
        v = 3**i << (n + e)
        if 1000 * v >= tau * den:
            return -(-S * h**2 // (4000 * tau))
        z = e * H2 + i * H3 - n * LC - lt
        # 2000 S times an upper bound on the numerator before squaring.
        w = 2 * h * S + 2 * b * z + m * S - m * S * 1000 * v // (tau * den)
        if w <= 0:
            return 0
        return -(-(w**2) * den // (4 * 2000**2 * S * v))

    roots = []
    count = 0
    for j in range(n + 1):
        # j singleton cuts have k four-name sides. The other n-j
        # cuts have i large sides. All 2**n orientations are included.
        parts = [comb(j, k) for k in range(j + 1)]
        pairs = [comb(n - j, i) for i in range(n - j + 1)]
        total = 0
        for i, w in enumerate(pairs):
            total += w * sum(
                u * penalty(n - j - i + 2 * k, i) for k, u in enumerate(parts)
            )
        roots.append(total)
        count += len(parts) * len(pairs)
    penalty.cache_clear()

    root = max(roots)
    margin = a_lo - price - Q(b, 1000) * n * DELTA - Q(root, S * 2**n)
    return margin, roots.index(root), count


def band(first, last, h, b, tau, floor):
    worst = (Q(1000), 0, -1)
    count = 0
    for n in range(first, last + 1):
        margin, j, classes = lower_bound(n, h, b, tau)
        assert margin > Q(floor, 10**6)
        if n == 8:
            assert j == 0
            sharp = margin + Q(b, 1000) * n * (DELTA - TIGHT_DELTA)
            assert sharp > TIGHT_FLOOR
            print("n=8 leading-tie test at gap .000780492: squared L2 > 1.64817669")
        else:
            assert margin > TIGHT_FLOOR
        worst = min(worst, (margin, n, j))
        count += classes
    print(
        first,
        last,
        "classes",
        count,
        "minimum at",
        *worst[1:],
        "floor in millionths",
        floor,
    )
    return count


def example():
    # One diagonal enhancement per report column, all other words equal.
    labels = 5**8
    theta = Q(1, 1000)
    baseline = (1 - theta) / labels
    peak = baseline + theta
    assert labels == 390625 and peak + (labels - 1) * baseline == 1
    assert 0 < baseline < peak < 1
    sum_maxima = labels * peak
    second_moment = (peak**2 + (labels - 1) * baseline**2) / labels
    l2_squared = labels**2 * second_moment
    assert sum_maxima == 1 + (labels - 1) * theta > 391
    assert l2_squared == 1 + (labels - 1) * theta**2 < Q("1.391")

    # All uniform report means equal 1/labels. Two normalized columns
    # differ at exactly two words, giving equality in the width bound.
    p = Q(1, labels)
    diameter_squared = 2 * labels * theta**2
    assert l2_squared == labels * second_moment / p
    assert l2_squared == 1 + (1 - labels * p**2) * diameter_squared / 2
    print(
        f"{labels} labels: sum of maxima {float(sum_maxima):.3f}, squared L2 {float(l2_squared):.6f}"
    )


def main():
    assert Q(HC, S) - Q(5 * L3, 6 * S) < TIGHT_DELTA < DELTA
    rate = Q(LC, 2 * S) - 3 * DELTA / 2 - Q(H2 + H3, 4 * S) - Q(H3 - L2, S) ** 2 / 32
    assert rate > Q(".0038964")
    coarse = Q("1.647966")
    assert 129 * rate * S > log_pair(TIGHT_FLOOR)[1]
    assert 1 + Q("1.13839") ** 2 / 2 < coarse
    assert 1 + Q("1.13857") ** 2 / 2 < TIGHT_FLOOR
    assert Q("1.28373") ** 2 < coarse

    first, total = 8, 0
    for row in LIST:
        total += band(first, *row)
        first = row[0] + 1
    assert first == 129
    assert total == comb(132, 4) - comb(11, 4) == 12082455
    print("classes through 128", total, "analytic tail from 129")
    print(
        "At n >= 8, a leading tie requires squared L2 > 1.64817669 and weighted width > 1.13857"
    )

    # Holding the eight-site dual slope fixed at nine is insufficient.
    old, _, _ = lower_bound(9, 3900, 51700, 1078)
    assert Q("1.52") < old < Q("1.53")
    print("Fixed eight-site slope at n=9: lower bound in (1.52, 1.53)")
    example()


if __name__ == "__main__":
    main()
