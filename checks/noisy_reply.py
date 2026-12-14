"""Rational verification for the full-support perturbation. Run with python3 -B."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from second_reply import A, M, H, G, bits, words, orientations, branch, cross
from second_reply import probability, kernel, rate, show

eps = F(1, 10**6)
trial = {z: F(3, 5)**sum(z) * F(2, 5)**(2-sum(z)) for z in bits}
fixed = dict.fromkeys(bits, F(0))


def prior(y, t, h=(H, H)):
    return (1-t)*probability(y, h) + t/100


def adaptive(y, s):
    if branch(y):
        return kernel(y, trial if s else fixed)
    choices = [c for c in product(G, repeat=2) if cross(y, c)]
    return {c: F(1, len(choices)) for c in choices}


def both_types(y):
    # Independent fixed cuts for mixed edges, separating G on pure ones.
    choices = [[H] if len(k & H) == 1 else [g for g in G if len(g & k) == 1]
               for k in y]
    return {c: F(1, len(choices[0])*len(choices[1])) for c in product(*choices)}


def binary(p, weight=F(1)):
    return [(weight*r, 1/r) for r in (p, 1-p) if r]


def entropy(histogram):
    assert sum(sum(row.values()) for row in histogram.values()) == 1
    return rate([(p, sum(row.values())/p) for row in histogram.values()
                 for p in row.values() if p])


def intersects(a, b):
    assert max(a[0], b[0]) <= min(a[1], b[1])


def actual(t):
    for y in words:
        assert sum(prior(y, t, h) for h in words) == 1
    for h in words:
        assert sum(prior(y, t, h) for y in words) == 1
    policy, full, single, double, K = [defaultdict(Counter) for _ in range(5)]
    errors = F(0)
    for y in words:
        p = prior(y, t)/4
        if not p:
            assert not branch(y) and t == 0
            continue
        for x, e, s in orientations(y):
            r = tuple(int(j in H) for j in x)
            assert s == r[0] ^ r[1]
            K[x][e] += p
            single[e][s] += p
            double[e][r] += p
            errors += p * (s != (sum(j in H for j in e) == 1))
            for reply, hist, law in ((s, policy, adaptive(y, s)),
                                     (r, full, both_types(y))):
                assert sum(law.values()) == 1 and min(law.values()) >= 0
                for c, q in law.items():
                    if q:
                        assert cross(y, c)
                        hist[e, reply, c][x] += p*q
    assert errors == F(12, 25)*t
    if t:
        assert len(K) == 25 and all(len(row) == 16 for row in K.values())
        assert all(p/sum(row.values()) >= t/400 for row in K.values()
                   for p in row.values())
        assert min(len(x.keys() & z.keys()) for x, z in product(K.values(), repeat=2)) == 9
        assert all(set(row) == {0, 1} for row in single.values())
    # Exact leakage formula from the three loss-type patterns.
    leakage = []
    for old, background, wrong in ((3, 16, 6), (34, 48, 24), (3, 36, 18)):
        mass = F(old, 40)*(1-t) + F(background, 100)*t
        leakage += binary(F(wrong, 100)*t/mass, mass)
    intersects(entropy(single), rate(leakage))
    both_formula = rate([(A-F(1, 20)*t, 2), (M*(1+t), 6)])
    intersects(entropy(full), both_formula)
    if not t:
        intersects(entropy(double), rate(binary(F(3, 17), F(17, 20))))
    print(f"epsilon = {t}, direct squared-amplitude law")
    for name, hist in (("Adaptive", policy), ("I(X;S|E)", single),
                       ("I(X;both types|E)", double), ("Both types rate", full)):
        show(name, entropy(hist))
    return entropy(policy)


def main():
    original = actual(F(0))
    noisy = actual(eps)
    early0 = rate([(A, 2), (M, 6)] + [(A/2, F(36, 36-2**sum(z))) for z in bits])
    loss = rate(binary(eps) + [(eps, 6)])
    assert noisy[0] >= (1-eps)*original[1]
    lower = ((1-eps)*(original[0] - early0[1]) - loss[1])/2
    assert lower > F(10040245365, 10**11)
    print("Uniform advantage per physical one-count flag exceeds 0.10040245365")
    assert rate(binary(F(17, 1000)) + [(F(17, 1000), 16)])[1] < F(1, 5)
    print("A mean TV of at most 0.017 cannot pay 0.2 bits per word.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
