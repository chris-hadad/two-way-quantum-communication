"""Check the 22-step subset factor and compare the unscaled transfer."""

from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

proof = run_path(str(Path(__file__).with_name("mixed_22.py")))
K = proof["TARGET"]


def check_subsets():
    count = 0
    assert K == 15
    for t in sorted(set(proof["ONE"]) | set(proof["TWO"])):
        factor = proof["factor"](t)
        subsets = list(combinations(range(K), t))
        for r in range(1, K + 1):
            observed = sum(sum(x < r for x in chosen) == 1 for chosen in subsets)
            assert observed == r * comb(K - r, t - 1)
            assert F(observed, len(subsets)) <= factor
            assert (F(observed, len(subsets)) == factor) == (r == 1)
            count += len(subsets)
        assert comb(20, t) * comb(20 - t, K - t) == comb(20, K) * comb(K, t)
    # At t below half the population two forbidden positions can defeat t/K.
    assert 2 * comb(13, 6) * K > 7 * comb(15, 7)
    # Uniform mass on the 15 one-forbidden components gives constant
    # source increase t/K and target loss one. Test both caps.
    for t, cap in [(11, F(3, 5)), (10, F(4, 5))]:
        u = F(t, K)
        assert min(u, cap) > u * cap == min(u, u * cap)
    print("Component and subset comparisons", count)


def check_cost():
    def full(t):
        return F(1)

    goal, unit = proof["goal"], proof["unit"]
    one = proof["one"](ratio=full)
    two = proof["two"](ratio=full)
    assert one > goal - 1542 * proof["micro"]
    print(
        "Savings with factor one, lower billionths",
        *((goal - z) * 10**9 // unit for z in (one, two)),
    )


if __name__ == "__main__":
    check_subsets()
    check_cost()
