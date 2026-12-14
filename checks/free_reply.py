"""When a bit known at the loss record changes the best cut. Exact positive-root kernels, flags and costs."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod

from prices import EDGES, SITES, entropy, ln

PAIRS = tuple(product(EDGES, repeat=2))
SMALL = (0, 1)
ZERO, ONE = F(0), F(1)
RARE = F(1, 10**6)
MARK = tuple(product((0, 1), repeat=2))
EARLY = tuple(F(7, 6)/(F(36, 2**sum(ij))-1) for ij in MARK)
SIMPLE = (F(4, 25), F(6, 25), F(6, 25), F(9, 25))
TUNED = tuple(F(k, 10**12) for k in
              (158445225839, 237431986961, 237431986961, 366690800239))


def prior(a, chosen=(SMALL, SMALL)):
    counts = tuple(len(set(e).intersection(h)) for e, h in zip(a, chosen))
    return {(0, 2): F(7, 60), (2, 0): F(7, 60), (1, 1): F(1, 120)}.get(counts, ZERO)


def h(x):
    return tuple(int(i < 2) for i in x)


def parity(x):
    return sum(h(x)) % 2


def split(a, r):
    return all((x in c) != (y in c) for (x, y), c in zip(a, r))


@cache
def response(a, marks):
    cuts = [r for r in PAIRS if split(a, r) and all(c[0] < 2 <= c[1] for c in r)]
    if not split(a, (SMALL, SMALL)):
        return tuple((r, F(1, len(cuts))) for r in cuts)
    dist = defaultdict(F)
    dist[SMALL, SMALL] = 1-sum(marks)
    for r in cuts:
        ij = tuple(int(e[0] in c) for e, c in zip(a, r))
        dist[r] = marks[MARK.index(ij)] / (2**sum(ij))
    return tuple((r, w) for r, w in dist.items() if w)


def marks_for(which, s):
    if which == "early":
        return EARLY
    if which == "omit":
        return EARLY
    if which == "reverse":
        return SIMPLE if not s else (ZERO,)*4
    if not s:
        return (ZERO,)*4
    return TUNED if which == "tuned" else SIMPLE


def check_columns():
    for a in PAIRS:
        assert sum(prior(a, chosen) for chosen in PAIRS) == 1
    for chosen in PAIRS:
        assert sum(prior(a, chosen) for a in PAIRS) == 1
    for w in (EARLY, TUNED, SIMPLE, (ZERO,)*4):
        for a in PAIRS:
            dist = response(a, w)
            assert all(split(a, r) and mass > 0 for r, mass in dist)
            assert sum(mass for r, mass in dist) == 1
    for x in product(SITES, repeat=2):
        assert sum(int(parity(x) == s) for s in (0, 1)) == 1
    # Local identities hold on every column, so their ordered product
    # covers the entire rectangle including incompatible local inputs.
    assert len(PAIRS)*len(SITES)**2 == 2500
    assert sum(prior(a) > 0 for a in PAIRS) == 42
    assert sum(EARLY)*F(3, 10) == F(1291, 13600)
    print("All 100 filter columns, 25 Bob words and 400 reply columns passed.")


def law(which, noise):
    joint = {}
    for a in PAIRS:
        p = (1-noise)*prior(a)+noise/100
        if not p:
            continue
        for x in product(*a):
            e = tuple(sum(d)-i for d, i in zip(a, x))
            s = parity(x)
            if not noise:
                assert s == parity(e)
            for r, mass in response(a, marks_for(which, s)):
                assert split(a, r)
                side = tuple(int(i in c) for i, c in zip(x, r))
                assert all(int(j in c) == 1-b for j, c, b in zip(e, r, side))
                report = None if which == "omit" else (h(x) if which == "fine" else s)
                joint[a, x, e, report, r, side] = p*mass/4
    assert sum(joint.values()) == 1
    return joint


def project(joint, positions):
    out = Counter()
    for row, p in joint.items():
        out[tuple(row[i] for i in positions)] += p
    return out


def evaluate(which, noise=ZERO):
    joint = law(which, noise)
    rows = project(joint, (2, 3, 4))
    ranks = Counter(row[2:5] for row in joint)
    low = high = ZERO
    smallest = ONE
    for row, p in joint.items():
        q = p/rows[row[2:5]]
        smallest = min(smallest, q)
        lower, upper = ln(1/q)
        low += p*lower
        high += p*upper
        assert ranks[row[2:5]] <= prod(2 if b else 3 for b in row[-1])
    assert max(ranks.values()) <= 9
    if which == "simple" and not noise:
        assert project(joint, (3,)) == {(1,): F(17, 20), (0,): F(3, 20)}
        assert smallest == F(18, 211)
        assert Counter(ranks.values()) == {2: 144, 3: 216, 4: 81, 9: 4}
    result = low/(2*ln(2)[1]), high/(2*ln(2)[0])
    print(which, noise, "per flag x 10^14 in", result[0]*10**14//1,
          -(-result[1]*10**14//1), "rank range", min(ranks.values()), max(ranks.values()),
          "smallest weight", smallest)
    if which in ("simple", "reverse", "fine"):
        ledger(joint, (low, high))
    return result


def ledger(joint, result):
    # A, X, E, S, R, T are 0,1,2,3,4,5.
    @cache
    def H(key):
        probs = project(joint, tuple(map(int, key))).values()
        return entropy(probs), entropy(probs, True)

    def cost(pos, neg, c=(ZERO, ZERO)):
        return tuple(sum(H(k)[j] for k in pos)-sum(H(k)[1-j] for k in neg)+c[j] for j in (0, 1))

    def info(x, y, z=""):
        return cost((z+x, z+y), (z, z+x+y))

    charges = [cost((), ("1",), ln(25)), info("0", "3"), info("1", "4", "3"),
               info("0", "5", "34"), info("1", "2", "345")]
    assert max(-x[0] for x in charges) < F(1, 10**26)
    for j in (0, 1):
        total = result[j]+sum(c[j] for c in charges)
        assert abs(total-ln(F(25, 4))[j]) < F(1, 10**26)
    print("Five charges, bits per two (rounded)", *(round(float(c[1]/ln(2)[0]), 10) for c in charges))


def upper_bits(x):
    return ln(x)[1]/ln(2)[0]


def main():
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check_columns()
    old = evaluate("early")
    omit = evaluate("omit")
    assert old == omit
    simple = evaluate("simple")
    tuned = evaluate("tuned")
    reverse = evaluate("reverse")
    fine = evaluate("fine")
    assert reverse[1] < old[0] and fine[1] < simple[0]
    assert F(1004145336807, 10**13) < simple[0]-old[1]
    assert simple[1]-old[0] < F(1004145336808, 10**13)
    assert simple[1] < tuned[0]
    # Early mixed edges have price log2(6). One row has two
    # possible branches only when the corresponding loss types compete.
    pure = F(1, 2)+sum(upper_bits(F(36, 36-2**sum(z))) for z in MARK)/4
    ub = (F(7, 10)*pure+F(3, 10)*upper_bits(6))/2
    assert old[0] <= ub and ub-old[0] < F(1, 10**27)
    # The improved upper price at odd outcomes, using an upward sqrt(2).
    a = F(1393869590676334, 10**15)
    root = F(1414213562373095048801688725, 10**27)
    assert 2 < root**2 and 3*a > F(13, 4)
    pure = F(1, 2)+sum(upper_bits(6*a/(6*a-r)) for r in (1, root, root, 2))/4
    ub2 = (F(7, 10)*pure+F(3, 10)*(upper_bits(6)+upper_bits(a)/2))/2
    assert tuned[0] <= ub2 and ub2-tuned[0] < F(1, 10**19)
    print("Both supporting prices and both feasible kernels agree.")
    perturbed = evaluate("simple", RARE)
    fixed = evaluate("early", RARE)
    hb = entropy((RARE, 1-RARE), True)/ln(2)[0]
    assert (1-RARE)*(simple[0]-ub)-(4*RARE+hb)/2 > F(1004, 10000)
    assert perturbed[0] > fixed[1]+F(1, 10)
    assert hb < F(22, 10**6)
    joint = law("simple", RARE)
    full = project(joint, (2, 3))
    losses = project(joint, (2,))
    low = (entropy(full.values())-entropy(losses.values(), True))/ln(2)[1]
    high = (entropy(full.values(), True)-entropy(losses.values()))/ln(2)[0]
    assert F("0.000010489479389") < low < high < F("0.000010489479390")
    print("Perturbation through 10^-6 and information cost passed.")


if __name__ == "__main__":
    main()
