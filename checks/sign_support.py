"""Exact supplementary checks for full support and uniqueness.

Imported by sign_optima.py. All inputs represent the original pair and cut
labels, with the sign fixed to plus by relabeling the first axis.
"""

from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Verification requires enabled assertions. Drop -O or PYTHONOPTIMIZE.")


def inverse_norm(matrix):
    """Infinity norm by rational Gauss-Jordan elimination."""
    n = len(matrix)
    work = [r + [Fraction(i == j) for j in range(n)] for i, r in enumerate(matrix)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if work[j][i] != 0)
        work[i], work[pivot] = work[pivot], work[i]
        scale = work[i][i]
        row = work[i] = [x / scale for x in work[i]]
        for j in range(n):
            factor = work[j][i]
            if i != j and factor:
                work[j] = [x - factor * y for x, y in zip(work[j], row)]
    assert all(work[i][j] == (i == j) for i in range(n) for j in range(n))
    return max(sum(abs(x) for x in row[n:]) for row in work)


def verify(D, mode, menus, allowed, neutral, chart, label, reply, Q, units, width):
    """Check every active tuple, including signs and orientation zeros in chart."""
    selected = list(product(menus, repeat=3))
    if D and mode == "adaptive":
        selected.append(neutral)

    def choose(C):
        if C == neutral:
            return ((0, 2), (0, 4), (0, 4))
        if D:
            return tuple((c[0], 4) for c in C)
        return tuple((0, 2) if c == (0, 1) else c for c in C)

    def entry(A, C):
        if any(a not in allowed[c] for a, c in zip(A, C)):
            return Fraction(0)
        return Fraction(reply(D, mode, C, label(A, D, 1)), units)

    matrix = [[entry(choose(R), C) for C in selected] for R in selected]
    assert len({choose(R) for R in selected}) == len(selected)
    assert all(sum(row) == 1 for row in matrix)
    norm = inverse_norm(matrix)
    assert norm < 40
    max_radius = 0
    min_anchor = Fraction(1)
    min_oriented = Fraction(1)
    for C in selected:
        K, P, rows, n, scale = chart(C, D, mode)
        alpha = [reply(D, mode, C, k) for k in K]
        root = alpha.index(max(alpha))
        min_anchor = min(min_anchor, Fraction(alpha[root], units))
        assert all(rows)
        least = min(p * a * b for p, a, row in zip(P, alpha, rows) for _, b in row)
        min_oriented = min(min_oriented, Fraction(least, units * Q**3 * scale))
        reached = {root}
        radius = 0
        while len(reached) < len(K):
            # Two cells communicate when a positive (sign,E) row contains both.
            visible = {r for i in reached for r, b in rows[i] if b > 0}
            others = {i for i, row in enumerate(rows) if any(r in visible and b > 0 for r, b in row)}
            assert reached < others
            reached = others
            radius += 1
        max_radius = max(max_radius, radius)
    assert min_anchor >= Fraction(1, 10)
    assert max_radius <= 3
    assert min_oriented >= Fraction(2, 10**6)
    assert width < Fraction(3, 10**14)
    # D_bits >= squared Hellinger distance without the factor 1/2.
    eps = Fraction(1, 5000)
    assert width < min_oriented * eps**2
    assert 1 / min_anchor < 4**2
    root_error = 2 * max_radius * eps
    displacement = root_error * (8 + root_error)
    assert displacement < Fraction(1, 100)
    assert norm * displacement < Fraction(2, 5)
    # The diagonal anchors of the optimal policy exceed 3/5 in trial units.
    # Therefore the perturbed matrix is invertible and every entry persists.
    assert 1 - norm * displacement > max(norm * displacement, displacement)
    print(
        "  graph radius",
        max_radius,
        "minimum oriented cell",
        min_oriented,
        "minimum anchor",
        min_anchor,
        "inverse norm ≤",
        -(-norm.numerator // norm.denominator),
    )
