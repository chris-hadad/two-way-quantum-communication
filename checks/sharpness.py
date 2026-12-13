"""Shape budgets and perfect integer ranks. Run python3 -BS sharpness.py."""

from fractions import Fraction as Q
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

AVAILABLE = (4, 8, 4, 1, 6, 9)


def shape(h, rows, columns):
    return list(product([h], range(rows), range(columns)))


def counts(code, is_m):
    assert len(set(code)) == len(code)
    hist = [0] * 6
    for (h, i, j), (k, r, s) in product(code, repeat=2):
        if h != k:
            assert is_m
            hist[5] += 1
        else:
            hist[(0 if is_m else 3) + (i != r) + (j != s)] += 1
    return tuple(hist)


M4 = shape(0, 2, 2)
M8 = M4 + shape(1, 2, 2)
D4 = shape(1, 1, 4)
D16 = shape(1, 4, 4)


def distribution(is_m, r):
    small, large = (M4, M8) if is_m else (D4, D16)
    w = (Q(1, r) - Q(1, len(large))) / (Q(1, len(small)) - Q(1, len(large)))
    assert 0 <= w <= 1
    assert w == (8 / r - 1 if is_m else (16 / r - 1) / 3)
    return [(small, w), (large, 1 - w)]


def row(is_m, r):
    return tuple(
        r * sum(w * counts(shape, is_m)[j] / len(shape)**2
                for shape, w in distribution(is_m, r))
        for j in range(6)
    )


def endpoints():
    # Every scaled two-word cost is affine in u because r times
    # either mixing probability is affine. Endpoints therefore suffice.
    for u in (Q(0), Q(8, 45), Q(4, 19)):
        rm, rd = 4 + 9 * u, 16 - 48 * u
        m, d = row(True, rm), row(False, rd)
        assert m == (1, 2, 1, 0, 0, rm - 4)
        assert d == (0, 0, 0, 1, rd / 4 + 2, 3 * rd / 4 - 3)
        assert all(4 * x + y <= c for x, y, c in zip(m, d, AVAILABLE))
        assert 4 * m[5] + d[5] == 9
        assert 4 * rm + Q(3, 4) * rd == 28
        if u == Q(8, 45):
            assert (rm, rd) == (Q(28, 5), Q(112, 15))
        if u == Q(4, 19):
            assert rm == rd == Q(112, 19)
    print("Verified all affine shape budgets, including the D0 equality.")


def sampling():
    # Every mixed/singleton count up to seven five-hit inputs.
    cases = 0
    for u in (Q(0), Q(1, 10), Q(8, 45), Q(4, 19)):
        for n in range(1, 8):
            for k in range(n + 1):
                parameters = [(True, 4 + 9 * u)] * k + [(False, 16 - 48 * u)] * (n - k)
                r = prod(rate for _, rate in parameters)
                m = 1 + r // 2
                reciprocal = total = Q(0)
                for combo in product(*(distribution(*param) for param in parameters)):
                    d = prod(len(code) for code, _ in combo)
                    w = prod(p for _, p in combo)
                    reciprocal += w / d
                    if d >= m:
                        total += w * (1 - Q(1, d))
                assert reciprocal == 1 / r
                assert total >= 1 - (m - 1) / r >= Q(1, 2)
                assert (m - 1) / total <= r and m >= r / 2
                cases += 1
    print(f"Verified exact distinct-word reweighting in {cases} cases.")


def integer_codes():
    assert 5 < Q(112, 19) < 6
    m = counts(M4 + [(1, 0, 0)], True)
    d = counts(D4 + [(1, 1, 0)], False)
    assert m == (5, 8, 4, 0, 0, 8)
    assert d == (0, 0, 0, 5, 14, 6)
    assert all(4 * x + y <= 5 * c for x, y, c in zip(m, d, AVAILABLE))
    print("Verified the two exact rank-five profile lists.")


if __name__ == "__main__":
    endpoints()
    sampling()
    integer_codes()
