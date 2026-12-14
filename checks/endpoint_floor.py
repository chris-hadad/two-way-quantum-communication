"""Independent finite checks. Uses only the standard library."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import fsum, log, log1p


M = Q(4, 25)
B, C = log(6) / 2, log(2.5)
PAIRS = tuple(combinations(range(5), 2))
CROSS = tuple((v, w) for v in range(2) for w in range(2, 5))


def logs(q):
    """Enclose ln q by the positive atanh series after power-of-two reduction."""
    def near(x):
        z = (x - 1) / (x + 1)
        assert 0 <= z <= Q(1, 3)
        v = 2 * sum(z ** (2 * k + 1) / (2 * k + 1) for k in range(28))
        return v, v + 2 * z ** 57 / (57 * (1 - z * z))

    q = Q(q)
    assert q > 0
    power = 0
    while q < 1:
        q *= 2
        power -= 1
    while q >= 2:
        q /= 2
        power += 1
    lo, hi = near(q)
    a, b = near(Q(2))
    return lo + min(power * a, power * b), hi + max(power * a, power * b)


def margins():
    def h_upper(x):
        return -x * logs(x)[0] - (1 - x) * logs(1 - x)[0]

    base = 5 * logs(3)[0] / 6 - (M * logs(6)[1] / 2 + 4 * logs(Q(5, 2))[1]) / (M + 4)
    pi = Q(1, 500000)
    error = M * (2 * h_upper(pi / 2) + pi * logs(4)[1]) + 2 * h_upper(M * pi)
    assert base > Q(454, 10**8)
    assert base - error / (M + 4) > Q(846, 10**9)
    print("Certified lower margins, decimal approximations", float(base), float(base - error / (M + 4)))


def bit(v, cut):
    return (cut >> v) & 1


def bob(x, mode):
    parity = sum(v >= 2 for v in x) % 2
    if mode == "constant":
        return (Q(1), Q(0))
    if mode == "deterministic":
        return (Q(parity), 1 - Q(parity))
    if mode == "tilted":
        return (1 - M, M) if parity else (M, 1 - M)
    salt = Q(1, 10**6) if mode == "salt" else Q(0)
    f = (sum((i + 3) * v for i, v in enumerate(x)) ** 2 + sum(x)) % 11
    b = M + (1 - 2 * M) * f / 10
    rare = Q(1, 10**8)
    w = rare if parity else 1 - rare
    return ((1 - salt) * b, (1 - salt) * (1 - b), salt * w, salt * (1 - w))


def alice(a, s, joint):
    choices = [tuple(k for k in range(1, 31, 2) if bit(u, k) != bit(v, k)) for u, v in a]
    if not joint:
        return ((tuple(3 if 3 in cuts else cuts[0] for cuts in choices), Q(1)),)
    seed = sum((i + 1) * (u + 2 * v) for i, (u, v) in enumerate(a)) + 3 * s
    p = Q(1 + seed % 8, 9)
    return tuple((tuple(cuts[(seed + i + 3 * z) % len(cuts)] for i, cuts in enumerate(choices)), w)
                 for z, w in enumerate((p, 1 - p)))


def experiment(n, mode, joint):
    """Enumerate the original pair words, assignments, loss words and public kernels."""
    for x in product(range(5), repeat=n):
        assert sum(bob(x, mode)) == 1 and min(bob(x, mode)) >= 0
    for a in product(PAIRS, repeat=n):
        for s in range(len(bob((0,) * n, mode))):
            kernel = alice(a, s, joint)
            assert sum(p for _, p in kernel) == 1
            for r, p in kernel:
                assert p > 0 and all(bit(u, k) != bit(v, k) for (u, v), k in zip(a, r))
    pairs = PAIRS if joint else CROSS
    rows = []
    for a in product(pairs, repeat=n):
        prior = Q(3, 4 * len(pairs) ** n) + Q(int(len(set(a)) == 1), 4 * len(pairs))
        for x in product(*a):
            e = tuple(u + v - y for (u, v), y in zip(a, x))
            for s, b in enumerate(bob(x, mode)):
                if not b:
                    continue
                for r, q in alice(a, s, joint):
                    o = tuple(bit(y, k) for y, k in zip(e, r))
                    rows.append((prior * b * q / 2**n, a, x, e, s, r, o))
    assert sum(row[0] for row in rows) == 1
    return rows


def h(t):
    return -t * log(t) - (1 - t) * log1p(-t) if 0 < t < 1 else 0.0


def check(n, mode, joint):
    rows = experiment(n, mode, joint)
    weights = [float(row[0]) for row in rows]

    def H(*columns):
        masses = defaultdict(float)
        for key, w in zip(zip(*columns), weights):
            masses[key] += w
        return -fsum(p * log(p) for p in masses.values())

    def info(x, y, *given):
        return H(x, *given) + H(y, *given) - H(x, y, *given) - H(*given)

    def close(x, y):
        assert abs(x - y) < 1e-10, (x, y)

    prob, A, X, E, S, R, sides = zip(*rows)
    W = tuple(zip(S, R))
    Y = H(X, E, W) - H(E, W)
    D, J = info(A, sides, W), info(X, E, W, sides)
    close(n * C - Y, n * log(5) - H(X) + info(A, S) + info(X, R, S) + D + J)
    prefix = current = c = d = forward = reverse = local = 0.0
    pi = Q(0)
    smallest = Q(1)
    for i in range(n):
        Z = tuple(x[:i] for x in X)
        T = tuple(a[i + 1:] for a in A)
        earlier = tuple(o[:i] for o in sides)
        L = tuple(o[i] for o in sides)
        ai, xi, ei = (tuple(word[i] for word in words) for words in (A, X, E))
        F = tuple(zip(W, T, earlier))
        # Compute both assignment probabilities even when only one occurs.
        masses = defaultdict(lambda: [Q(0), Q(0)])
        for a, s, z, v, w in zip(A, S, Z, xi, prob):
            masses[a, s, z][a[i].index(v)] += w
        floor = min(min(t) / sum(t) for t in masses.values())
        smallest = min(floor, smallest)
        bad = sum((sum(t) for t in masses.values() if min(t) < M * sum(t)), Q(0))
        pi += bad / n
        local_i = H(xi, W, L, Z, T) - H(W, L, Z, T)
        assert local_i <= B + 1e-10
        local += local_i
        forward += info(xi, T, W, Z)
        reverse += info(ai, Z, W, T)
        prefix += info(ai, earlier, W, T)
        current += info(ai, tuple(zip(earlier, L)), W, T)
        ci = info(ei, tuple(zip(Z, xi)), F, L)
        di = info(ai, L, F, Z)
        c += ci
        d += di
        error = 2 * h(float(bad / 2)) + float(bad) * log(4) + 2 * h(float(M * bad)) / float(M)
        assert info(ai, Z, F) <= 2 * (ci + di) / float(M) + error + 1e-10
    close(forward, reverse)
    assert prefix <= current + 1e-10 and c + current <= J + D + 1e-10 and d <= D + 1e-10
    assert Y <= local + forward + 1e-10
    error = float(M) * (2 * h(float(pi / 2)) + float(pi) * log(4)) + 2 * h(float(M * pi))
    assert (float(M) + 4) * Y / n <= float(M) * B + 4 * C + error + 1e-10
    if mode == "constant":
        close(Y, B)
    if mode == "salt":
        assert 0 < pi <= Q(1, 10**6) and smallest == Q(1, 10**8)
    if mode == "joint":
        assert pi == 0 and min(D, J, forward, d) > 1e-5
    if mode == "tilted":
        assert smallest == M and pi == 0
        if n == 1:
            # Failure of an alleged per-report bound by B.
            branch = [(x, p) for p, _, x, _, s, _, _ in rows if s == 0]
            side = sum(p for x, p in branch if x[0] >= 2) / sum(p for _, p in branch)
            assert side == 1 - M and float(side) * log(3) + float(1 - side) * log(2) > B
    if mode == "deterministic":
        # The assignment at each site is fair given A,S, yet the prefix fixes the last.
        for i in range(n):
            site = tuple(x[i] for x in X)
            close(H(site, A, S) - H(A, S), log(2))
        assert pi == Q(1, n) and smallest == 0
    print(f"{mode:13s} n={n} rows={len(rows)} min={smallest} pi={pi} Y/n={Y/n:.12g} "
          f"D={D:.8g} J={J:.8g} correction={forward:.8g}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    margins()
    check(1, "constant", False)
    check(1, "tilted", False)
    check(3, "tilted", False)
    check(2, "joint", True)
    check(2, "salt", True)
    check(2, "deterministic", False)
