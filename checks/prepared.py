"""Original channel counts, the split, concentration and slope conversions."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

from prices import entropy, ln


def blocks():
    for n, k in ((3, 1), (5, 2), (8, 3)):
        states = tuple(combinations(range(n), k))
        split = Counter()
        counts = Counter()
        for a in states:
            for flag in product((0, 1), repeat=k):
                x = tuple(i for i, b in zip(a, flag) if b)
                counts[len(x)] += 1
                if k == 3 and len(x) == 1:
                    parts = [u for u in states if len(set(a).intersection(u)) == 1]
                    assert len(parts) == 30
                    for u in parts:
                        split[u, x[0] in u, x, tuple(i for i in a if i not in x)] += 1
        assert counts == {j: len(states)*comb(k, j) for j in range(k+1)}
        for v in (F(0), F(1, 1000), F(1, 2), F(1)):
            probs = [counts[j]*v**j*(1-v)**(k-j)/len(states) for j in range(k+1)]
            assert sum(probs) == 1 and probs[1] == k*v*(1-v)**(k-1)
        print("Sites, excited, ordered histories by survivor count", n, k, sorted(counts.items()))
        if k == 3:
            assert len(split) == len(states)*90 and set(split.values()) == {1}
            for u in states:
                small = [(x, e) for g, yes, x, e in split if g == u and yes]
                large = [(x, e) for g, yes, x, e in split if g == u and not yes]
                assert len(small) == 30 and len(large) == 60
                # For each spectator label, the surviving coherences have all
                # three qutrit alternatives or exactly the twenty directed pairs.
                assert len(set(e for x, e in small)) == 10
                assert all({x[0] for x, y in small if y == e} == set(u) for _, e in small)
                for z in u:
                    hist = {(x[0], w) for x, e in large if z in e for w in e if w != z}
                    assert hist == {(i, j) for i, j in product(set(range(8))-set(u), repeat=2) if i != j}
    print("All 56 three-site splits, with the unused labels retained, passed.")


def slopes():
    l3 = ln(3)[1]/ln(2)[0]
    target = 5*ln(3)[0]/(6*ln(2)[1])
    assert F("1.32080208393") < target <= 5*l3/6 < F("1.32080208394")
    for upper, direct, split in (
        ("1.320729", "0.528292", "0.528303"),
        ("1.320785", "0.528315", "0.528317"),
        ("1.001362", "0.400545", "0.448461"),
        ("1.320779", "0.528312", "0.528316"),
        ("1.269119", "0.507648", "0.515401"),
        ("1.320408", "0.528164", "0.528223"),
        ("1.320694", "0.528278", "0.528294"),
        ("1.083729", "0.433492", "0.469053"),
    ):
        assert F(upper) < target
        assert 2*F(upper)/5 < F(direct) < F("0.5283208")
        assert F(upper)/4+l3/8 < F(split) < F("0.5283208")
    gap = F("0.1004145336807")
    assert 2*gap/5 > F("0.0401658") and gap/4 > F("0.0251036")
    assert 15**3*2**20 > 3**20
    assert (F(3, 8)*15+F(5, 8)*16)/20**3 == F(1, 512)
    print("Both slope columns and the separate product-list signs passed.")


def finite_survival():
    p = (F(27, 50), F(23, 50))
    assert max(p)/3 == F(18, 100)
    y = [(entropy(p, bool(j))+ln(3)[j])/2 for j in (0, 1)]
    v = F(9, 100)
    direct = [(2*v*(1-v)*y[j]+v*v*ln(10)[j])/5 for j in (0, 1)]
    reference = [v*x/3 for x in ln(3)]
    assert 2*y[1]/5 < ln(3)[0]/3 and direct[0] > reference[1]
    for pair, floor, digits in ((y, 129017046, 8), ([2*z/5 for z in y], 51606818, 8),
                                (direct, 4764750, 8), (reference, 4754887, 8)):
        assert floor < pair[0]*10**digits/ln(2)[1] <= pair[1]*10**digits/ln(2)[0] < floor+1
    print("At 9 percent survival the lower slope gives the larger direct rate.")


def concentration():
    # At 18/211 the smallest Schmidt weight of the rational reply exceeds 1/16.
    assert F(18, 211) > F(1, 16)
    words = 100000
    target = 130000
    mean = 2*F("0.69601439809219")
    margin = words*mean-target-1
    assert margin > 0 and 2*margin**2/(16*words) > 105
    assert target > 2*F("0.59559986441149")*words
    for k in range(1, 25):
        for n in range(500):
            whole, left = divmod(n, k)
            assert whole*k+left == n and 0 <= left < k
    print("Whole groups and finite concentration exponent above 105 passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    blocks()
    slopes()
    finite_survival()
    concentration()
