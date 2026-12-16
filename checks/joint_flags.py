"""Small exact checks for the joint optimum and the simultaneous marginal bound."""

from fractions import Fraction as Q
from itertools import product
from math import isqrt, prod


def cyclic_checks(dims, k):
    """Form the density on matching coordinates directly from the windows."""
    n = prod(dims)
    counts = [[0] * n for _ in range(n)]
    for start in range(n):
        window = [(start + j) % n for j in range(k)]
        for i, j in product(window, repeat=2):
            counts[i][j] += 1
    # The density is this Gram matrix divided by n*k. Diagonal counts
    # certify measurement completeness. Row sums certify the ideal eigenpair.
    assert all(counts[i][i] == k for i in range(n))
    assert all(sum(row) == k * k for row in counts)
    stride = 1
    total = Q(0)
    for d in dims:
        reduced = [[0] * d for _ in range(d)]
        for i, j in product(range(n), repeat=2):
            a, b = (i // stride) % d, (j // stride) % d
            if i - a * stride == j - b * stride:
                reduced[a][b] += counts[i][j]
        for a, b in product(range(d), repeat=2):
            h = abs(a - b) * stride
            observed = Q(reduced[a][b], n * k)
            assert observed == Q(max(0, k - h) + max(0, k - n + h), d * k)
            assert 0 <= Q(1, d) - observed <= Q(h, d * k)
        row_bound = max(1 - Q(sum(row), n * k) for row in reduced)
        assert row_bound <= Q((d - 1) * stride, 2 * k)
        total += row_bound
        stride *= d
    if k == n:
        assert total == 0
    else:
        floor_log_ratio = (n // k).bit_length() - 1
        assert total <= floor_log_ratio + Q(3, 2)


def qutrit_by_strings(m, r, b):
    """Enumerate raw label strings, including the probability of each one."""
    joint = marginal = Q(0)
    gaps = {}
    for labels in product((0, 1), repeat=2 * m + r):
        x, y = sum(labels[:m]), sum(labels[m:])
        weight = Q(2 ** (x + y), 3 ** len(labels))
        gap = max(0, x - y - b)
        gaps[gap] = gaps.get(gap, Q(0)) + weight
        joint += weight * (1 - Q(1, 2**gap))
        marginal += weight * Q(gap, 2 * m)
    assert sum(gaps.values()) == 1
    assert joint <= 1 - gaps[0]
    for a in range(1, m + 1):
        tail = sum(w for g, w in gaps.items() if g >= a)
        assert (1 - Q(1, 2**a)) * tail <= joint
    return joint, marginal


def qutrit_by_sums(m, r, b):
    """One pass over the demand count, with integer-weighted supply prefixes."""
    c_x = c_y = 1
    weight = moment = tilted = 0
    joint = lost = 0
    for x in range(m + 1):
        # Add the newly losing count y. Previously accumulated y's also lose.
        y = x - b - 1
        if y >= 0:
            weight += c_y << y
            moment += y * (c_y << y)
            tilted += c_y << (2 * y)
            c_y = c_y * (m + r - y) // (y + 1)
        joint += c_x * ((weight << x) - (tilted << b))
        lost += (c_x << x) * ((x - b) * weight - moment)
        c_x = c_x * (m - x) // (x + 1)
    denominator = 3 ** (2 * m + r)
    return Q(joint, denominator), Q(lost, 2 * m * denominator)


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    layouts = [
        (1,), (2,), (3,), (2, 2), (2, 3), (3, 2), (2, 1, 3),
        (3, 3, 2), (2, 2, 2, 2), (5, 3),
    ]
    branch_count = 0
    for dims in layouts:
        for k in range(1, prod(dims) + 1):
            cyclic_checks(dims, k)
            branch_count += 1
    print(f"Checked {branch_count} cyclic measurements on {len(layouts)} layouts.")
    grid_count = 0
    for m in range(1, 5):
        for r in range(3):
            for b in range(m + 1):
                joint, marginal = qutrit_by_sums(m, r, b)
                assert (joint, marginal) == qutrit_by_strings(m, r, b)
                assert (joint == 0) == (b >= m)
                assert 36 * m * marginal**2 <= 1
                grid_count += 1
    print(f"Checked {grid_count} qutrit budgets by two exact methods.")
    for params, expected in [
        ((1, 0, 0), Q(1, 9)), ((2, 0, 0), Q(13, 81)),
        ((2, 1, 0), Q(17, 243)), ((2, 0, 1), Q(2, 81)),
    ]:
        joint, marginal = qutrit_by_sums(*params)
        assert joint == expected
        print(f"{params} joint {joint}, individual {marginal}")
    for m, extra, bells in ((100, 23, 15), (400, 46, 30), (1600, 93, 61)):
        target = Q(1, 100)
        assert qutrit_by_sums(m, extra, 0)[0] <= target < qutrit_by_sums(m, extra - 1, 0)[0]
        assert qutrit_by_sums(m, 0, bells)[0] <= target < qutrit_by_sums(m, 0, bells - 1)[0]
        print(f"At m={m} verified 1% thresholds of {extra} extra probes or {bells} ebits.")
    print("       m   joint r=0    r=sqrt(m)       r=m/5    individual r=0")
    for m in (25, 100, 400, 1600, 6400):
        base, single = qutrit_by_sums(m, 0, 0)
        root, _ = qutrit_by_sums(m, isqrt(m), 0)
        linear, _ = qutrit_by_sums(m, m // 5, 0)
        assert 0 < linear <= root < base < Q(1, 2)
        assert 36 * m * single**2 <= 1
        print(f"{m:8} {float(base):11.8f} {float(root):12.8f}"
              f" {float(linear):11.4e} {float(single):17.8f}")


if __name__ == "__main__":
    main()
