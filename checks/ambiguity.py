"""Exact branch probabilities and rational enclosures for the two witnesses."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations

if not __debug__:
    raise SystemExit("Enable assertions.")


def natural_log_unit(x):
    """Bound ln(x) on [1,2] by the atanh series and its geometric tail."""
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    n = 32
    lo = 2 * sum(z**j / j for j in range(1, 2 * n, 2))
    return lo, lo + 2 * z ** (2 * n + 1) / ((2 * n + 1) * (1 - z * z))


LN2 = natural_log_unit(F(2))


def log2(x):
    """Return a rational lower approximation accurate to 10^-25."""
    x = F(x)
    assert x > 0
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x >= 2:
        x /= 2
        k += 1
    a, b = natural_log_unit(x)
    lo, hi = k + a / LN2[1], k + b / LN2[0]
    grid = 10**26
    result = F((lo * grid).__floor__(), grid)
    assert result <= lo and hi - result < F(1, 10**25)
    return result


def entropy(weights):
    total = sum(weights)
    return sum(w * log2(total / w) for w in weights if w)


def h(p):
    return entropy([p, 1 - p])


def branch_score(branch):
    # Each oriented term gives a unique value for each pair of labels.
    marginals = [defaultdict(F) for _ in range(3)]
    for term, mass in branch.items():
        for marginal, label in zip(marginals, term):
            marginal[label] += mass
    ha, _, he = (entropy(list(m.values())) for m in marginals)
    hxe = entropy(list(branch.values())) - he
    hxa = entropy(list(branch.values())) - ha
    assert ha - he == hxe - hxa
    return ha - he, hxe, hxa


TOL = F(1, 10**20)  # Each rate combines fewer than 100 normalized log terms.


def witness(epsilon, r, k, test_slope):
    labels = (1, 2, 3, 4, 5)
    high = {3, 4}
    edges = {(1, 2): r, (3, 5): k, (4, 5): k}
    edges.update({(i, j): F(1) for i in (1, 2) for j in high})
    z = sum(edges.values())
    p = {edge: weight / z for edge, weight in edges.items()}
    # Alice's 120 public effects sum to one separately at every input edge.
    for edge in combinations(labels, 2):
        assert (
            sum(
                p.get(tuple(sorted(pi[i - 1] for i in edge)), F(0)) / 12
                for pi in permutations(labels)
            )
            == 1
        )

    w = {1: epsilon, 2: epsilon, 3: F(1), 4: F(1), 5: F(0)}
    branches = defaultdict(dict)
    for edge, prior in p.items():
        for x, loss in (edge, edge[::-1]):
            for s, effect in ((1, w[x]), (0, 1 - w[x])):
                if not effect:
                    continue
                if s:
                    reply = "keep"
                    cut = {5}
                elif edge == (1, 2):
                    reply = "discard"
                    cut = {1}
                else:
                    reply = "cross"
                    cut = high
                if not s:
                    assert (x in cut) != (loss in cut)
                term = (edge, x, loss)
                branches[s, reply, x in cut][term] = prior * effect / 2
    assert sum(sum(b.values()) for b in branches.values()) == 1
    assert len(branches) == 4
    scores = {key: branch_score(b) for key, b in branches.items()}
    for (s, reply, _), (value, hxe, hxa) in scores.items():
        assert value >= -TOL
        if not s:
            assert hxa == 0 and value == hxe
        if reply == "discard":
            assert value == 0
    value, hxe, hxa = scores[1, "keep", False]
    mass = sum(branches[1, "keep", False].values())
    achieved = sum(max(F(0), v[0]) for v in scores.values())
    a, b, c, d = (r * epsilon / z, 2 / z, 2 * epsilon / z, k / z)
    assert mass == a + b + c + d
    assert abs(hxa - a - (b + c) * h(epsilon / (1 + epsilon))) < TOL
    p_low = a / (a + b)
    assert abs(hxe - ((a + b) * h(p_low) + b + c + d)) < TOL
    pre = (2 * (1 - epsilon) + k) / z
    fallback = 2 * (1 - epsilon) / z + pre * h(d / pre)
    assert abs(achieved - value - fallback) < TOL
    upper = fallback + (a + b) * (1 + h(p_low) - h(p_low / 2)) + c + d
    gap = achieved - upper
    assert achieved < log2(6) / 2 - TOL
    if test_slope:
        assert value / mass > 5 * log2(3) / 6 + TOL
        assert gap > F(5, 10**6) + TOL
    else:
        assert gap > F(208, 10**5) + TOL
        # Purely analytic existence check. No large block is instantiated.
        length = 10**14
        delta = F(1, 2000)
        assert 1 + 1 / epsilon < 2**9
        assert length * delta / 2 > 100
        error = 4 * 9**2 / (length * delta**2) + F(1, 2**100)
        # At most five extra singleton labels per input. Round up the bin size.
        penalty = delta + F(2, length) + 3 * error
        assert penalty < F(54, 10**5)
        assert gap - penalty > F(15, 10000) + TOL
    print(f"epsilon={epsilon}, r={r}, k={k}")
    for name, result in (
        ("P(s=1)", mass),
        ("s=1 score", value / mass),
        ("overall", achieved),
        ("fixed-filter crossing upper", upper),
        ("gap at least", gap),
        ("bin entropy per input", hxa),
    ):
        print(f"  {name:<30} {float(result):.15f}")


if __name__ == "__main__":
    witness(F(1, 65536), F(65537, 2), F(1, 65536), True)
    witness(F(1, 256), F(24), F(255, 256), False)
