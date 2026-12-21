"""Exact arithmetic for the two tetrahedron tests. No floating-point roots."""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, permutations, product
import sys


@dataclass(frozen=True)
class Pair:
    """a + r sqrt(d) for d fixed throughout one calculation."""

    a: F
    r: F = F(0)

    def __add__(self, other):
        p = as_pair(other)
        return Pair(self.a + p.a, self.r + p.r)

    __radd__ = __add__

    def __neg__(self):
        return Pair(-self.a, -self.r)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        p = as_pair(other)
        return Pair(self.a * p.a + d * self.r * p.r, self.r * p.a + self.a * p.r)

    __rmul__ = __mul__

    def __truediv__(self, n):
        assert type(n) is int and n > 0
        return self * F(1, n)

    def positive(self):
        if not self.r:
            return self.a > 0
        if self.a * self.r >= 0:
            return self.r > 0
        return (self.a**2 - d * self.r**2) * self.a > 0


def as_pair(x):
    if type(x) is Pair:
        return x
    assert type(x) in (int, F)
    return Pair(F(x))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def scale(a, x):
    return tuple(a * t for t in x)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


# Work in Bloch axes divided by sqrt(3). A vector v here has norm^2 (v.v)/3.
N = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
zero = (Pair(0),) * 3
root = Pair(0, 1)


def geometry():
    assert tuple(map(sum, zip(*N))) == (0, 0, 0)
    scores = []
    for n, m in product(N, repeat=2):
        assert dot(n, m) == (3 if n == m else -1)
        z = add(n, scale(-1, m))
        scores.append(F(dot(z, z), 12))
    assert scores.count(F(2, 3)) == 12 and scores.count(0) == 4
    # The normalized edge directions from one vertex determine a plane.
    # Check their common projection c and the forbidden trine.
    for k in range(4):
        diff = [add(N[k], scale(-1, m)) for j, m in enumerate(N) if j != k]
        assert all(dot(n, N[k]) == 4 and dot(n, n) == 8 for n in diff)
        a, b, c = diff
        assert (dot(a, b), dot(b, c), dot(a, c)) == (4, 4, 4)
        rays = [add(n, scale(F(1, 3), N[k])) for i, n in enumerate(N) if i != k]
        assert tuple(map(sum, zip(*rays))) == (0, 0, 0)
        assert all(dot(r, r) == F(8, 3) for r in rays)
    assert F(8, 9) > F(2, 3)
    # Every proper tetrahedron permutation extends to an orthogonal map.
    # Check transitivity and the threefold stabilizer action.
    group = [
        p
        for p in permutations(range(4))
        if sum(p[i] > p[j] for i, j in combinations(range(4), 2)) % 2 == 0
    ]
    assert len(group) == 12
    for i, j in permutations(range(4), 2):
        assert len({p[i] for p in group}) == 4
        assert len({p[j] for p in group if p[i] == i}) == 3
    # The mixed-sign extreme with zero second coordinate needs both
    # parts of the convex hull. It is outside the ellipse by itself.
    t = F(1, 3)
    assert 1 - 2 * t / 3 + t * t == F(8, 9) < 1
    assert add(scale(F(3, 4), (1, t)), scale(F(1, 4), (1, -1))) == (1, 0)
    print("Four rays, six edges, all 16 assignments and four trines passed")


def add_effect(table, i, sign, a, x):
    assert a.positive() and dot(x, x) == 3 * a * a
    w, v = table[i, sign]
    table[i, sign] = (w + a, add(v, x))


def white(relaxed):
    assert d == (2 if relaxed else 6)
    if relaxed:
        v = (4 + root) / 7
        assert (1 - v) * (3 + root) == Pair(1)
        assert (v - F(77345908, 10**8)).positive()
        assert (F(77345909, 10**8) - v).positive()
    else:
        c = root / 3
        v = (9 + 2 * root) / 19
        assert (3 - 2 * c) * v == Pair(1)
        assert (v - F(73152523, 10**8)).positive()
        assert (F(73152524, 10**8) - v).positive()
    A, B = (1 + v) / 2, (1 - v) / 2
    result = {(i, s): (Pair(0), zero) for i, s in product(range(4), (1, -1))}
    for i, j in combinations(range(4), 2):
        total = zero
        for k, ell in ((i, j), (j, i)):
            diff, both = add(N[k], scale(-1, N[ell])), add(N[k], N[ell])
            if relaxed:
                # s=cB in the radial construction. Express each vector in
                # n_i-n_j and n_i+n_j to cancel the remaining radicals.
                p = add(scale((3 * v - root * B) / 4, diff), scale(root * B / 2, both))
                q = add(scale(root * B / 4, diff), scale(-root * B / 2, both))
                add_effect(result, k, 1, A / 12, scale(F(1, 12), p))
                add_effect(result, k, -1, B / 12, scale(F(1, 12), q))
                assert (A + B) / 12 == Pair(F(1, 12))
                total = add(total, add(p, q))
            else:
                axis = scale(root / 4, diff)
                add_effect(result, k, 1, v / 12, scale(v / 12, axis))
                total = add(total, axis)
        assert total == zero
    if not relaxed:
        for i in range(4):
            add_effect(result, i, 1, B / 4, scale(B / 4, N[i]))
            for j in range(4):
                add_effect(result, j, -1, B / 16, scale(-B / 16, N[i]))
    for i, n in enumerate(N):
        assert result[i, 1] == (A / 4, scale(v / 4, n))
        assert result[i, -1] == (B / 4, zero)
    # At the rank boundary, b(x+y) = c(sqrt(A^2-x^2)+B).
    # Thus x = sqrt(2)*(sqrt(A^2-x^2)+B) there.
    if relaxed:
        t = v * root / 2 - B
        assert t.positive() and t * t == A * A - v * v
    print("Rank" if relaxed else "Physical", "threshold, 8 exact flag effects passed")


def examples():
    # b/c=1/sqrt(2). Check membership by squaring only positive sides.
    assert d == 2
    for A, x in ((F(3, 5), F(59, 100)), (F(7, 8), F(3, 4))):
        B = 1 - A
        t = root * x / 2 - B
        assert B > 0 and A > x > B
        assert t.positive() and (A * A - x * x - t * t).positive()
        assert (x - B) ** 2 > F(2, 3) * (A - B) ** 2
    print("Both rational witnesses pass the relaxation and fail simulation")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 1:
        sys.exit("Enable assertions and supply no arguments")
    d = 6
    geometry()
    white(False)
    d = 2
    white(True)
    examples()
