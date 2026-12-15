"""All original cuts, both signs. Run as python3 sign_optima.py without -O.

All acceptance tests use integer arithmetic. Floats only propose trial rows
for unused cuts and display the already certified small integer bounds.
"""

from collections import Counter, defaultdict
from itertools import product, combinations, permutations
from math import prod, comb, gcd
from fractions import Fraction
from sign_support import verify
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Verification requires enabled assertions. Drop -O or PYTHONOPTIMIZE.")
SCALE = 10**14
UNITS = 192 * SCALE
LOG = 2**66
N = 18
CUTS = list(combinations(range(5), 1)) + list(combinations(range(5), 2))
ORIENT = list(product((0, 1), repeat=3))
NEUTRAL = ((4,),) * 3
DPLUS = {1: 13844510902277, 2: 16455040941798, 3: 16142021042655}
DOUT = {-1: 2530822671811, 1: 17583706433607}
SPARSE = {
    (0, 0): [],
    (1, 0): [49157558966302],
    (2, 0): [25163886922078, 52162537072585],
    (3, -1): [11123533717539, 36994240490830, 34546187294722],
    (3, 1): [13464537633457, 39670655185118, 32627991878060],
}
for key, row in SPARSE.items():
    row.append(SCALE - sum(row))
SHORT = {1: 16387569524768, 2: 19483301054797, 3: 19083475747046}


def ceil(a, b):
    return -(-a // b)


def lognat(a, b):
    # ln(a/b), 1 <= a/b <= 2. Expand 2 atanh(z), 0<=z<=1/3.
    assert b <= a <= 2 * b
    p = a - b
    q = a + b
    u, v = p, q
    acc = 0
    for j in range(N):
        acc += (2 * LOG * u) // (v * (2 * j + 1))
        u *= p * p
        v *= q * q
    # Omitted tail <= 2 z^(2N+1)/((2N+1)(1-z^2)).
    return acc, acc + N + ceil(2 * LOG * u * q * q, v * (2 * N + 1) * (q * q - p * p))


L2, U2 = lognat(2, 1)


@lru_cache(maxsize=100000)
def logratio(a, b):
    assert a >= b > 0
    if a == b:
        return 0, 0
    t = a.bit_length() - b.bit_length()
    if a < b << t:
        t -= 1
    lo, hi = lognat(a, b << t)
    return t * LOG + (lo * LOG) // U2, t * LOG + ceil(hi * LOG, L2)


def original(D):
    global f, weights, Q, allowed, menus
    f = (1, 1, -1, -1, 0) if D else (1, -1, 0, 0, 0)
    weights = {}
    for a in combinations(range(5), 2):
        x, y = (f[i] for i in a)
        if D and x * y != 1:
            weights[a] = 3 if x * y else 2
        if not D and not x * y:
            weights[a] = 2 if x or y else 1
    Q = sum(weights.values())
    assert Q == (20 if D else 15)
    menus = [(0, 1), (2, 3)] if D else [(0, 1), (2, 3), (2, 4), (3, 4)]
    allowed = {c: [a for a in weights if sum(i in c for i in a) == 1] for c in CUTS}
    # Actual initial basis columns, using each distinct permuted mask once.
    edges = list(combinations(range(5), 2))
    masks = set(
        tuple(weights.get(tuple(sorted((p[i], p[j]))), 0) for i, j in edges)
        for p in permutations(range(5))
    )
    assert len(masks) == (15 if D else 10)
    assert all(10 * sum(m[j] for m in masks) == len(masks) * Q for j in range(10))
    assert all(sum(m) == Q for m in masks)
    # The orientation marginal makes both signs fair overall.
    assert sum(w * (f[a] + f[b]) for (a, b), w in weights.items()) == 0


def label(A, D, s):
    z = tuple(f[i] + f[j] for i, j in A)
    return (sum((x == 0) == D for x in z), s * prod(z))


def reply(D, mode, C, K, s=1):
    k, d = K
    if D:
        if mode in ("early", "omit"):
            return UNITS // 2**k
        if not k:
            m = DOUT[d] if mode == "adaptive" else 0
            return 192 * (m if C == NEUTRAL else SCALE - m)
        positive = prod(f[c[0]] for c in C) == s
        p = (DPLUS if mode == "adaptive" else SHORT)[k]
        return 192 * (p if positive else SCALE - p) // 2 ** (k - 1)
    t = C.count((0, 1))
    if mode == "adaptive":
        return 192 * SPARSE[K][t] // (comb(k, t) * 2 ** (3 - t))
    return UNITS // 2 ** (k + 3 - t)


def active(D, mode, C):
    return all(c in menus for c in C) or (D and mode == "adaptive" and C == NEUTRAL)


def profile(A):
    out = []
    for o in ORIENT:
        E = tuple(a[i] for a, i in zip(A, o))
        x = prod(f[a[1 - i]] for a, i in zip(A, o))
        out.append((E, x))
    return out


def chart(C, D, mode):
    A = list(product(*(allowed[c] for c in C)))
    K = [label(a, D, 1) for a in A]
    P = [prod(weights[i] for i in a) for a in A]
    signs = (1, -1) if mode == "early" else (0,) if mode == "omit" else (1,)
    rows = []
    ids = {}
    for a in A:
        row = []
        for E, x in profile(a):
            for s in signs:
                if 1 + s * x:
                    row.append((ids.setdefault((s, E), len(ids)), 1 + s * x))
        # Total orientation coefficients are 1+d/8 for a fixed plus
        # message and 1 for early or omission (including the 1/2 average).
        assert len({j for j, b in row}) == len(row)
        assert sum(b for _, b in row) == (
            8 * len(signs) if mode in ("omit", "early") else 8 + label(a, D, 1)[1]
        )
        rows.append(row)
    return K, P, rows, len(ids), 8 * len(signs)


def scores(w, data, exact):
    K, P, rows, n, scale = data
    assert min(w) > 0
    sums = [0] * n
    ranks = [0] * n
    for m, row in zip(w, rows):
        for j, b in row:
            sums[j] += b * m
            ranks[j] += 1
    assert min(sums) > 0
    if not exact:
        from math import log2

        return [sum(b * log2(sums[j] / (m * b)) for j, b in row) / scale for m, row in zip(w, rows)]
    lowers = []
    uppers = []
    for m, row in zip(w, rows):
        lower = upper = 0
        for j, b in row:
            a, d = sums[j], m * b
            g = gcd(a, d)
            lo, hi = logratio(a // g, d // g)
            lower += b * lo
            upper += b * hi
        lowers.append(lower // scale)
        uppers.append(ceil(upper, scale))
    return lowers, uppers, Counter(ranks), sum(sums)


def trial(data, price):
    # A floating heuristic only. The returned positive integers are checked
    # from scratch below, with rigorous logs, on every supported pair.
    w = [1.0] * len(price)
    for _ in range(60):
        r = [a - p / LOG for a, p in zip(scores(w, data, False), price)]
        if max(r) < -0.05:
            break
        w = [m * 2 ** (0.9 * z) for m, z in zip(w, r)]
        peak = max(w)
        w = [m / peak for m in w]
    return [max(1, round(10**11 * m)) for m in w]


def decimal(a, b, upper=False, n=11):
    z = (ceil if upper else intdiv)(a * 10**n, b)
    return f"{z // 10**n}.{z % 10**n:0{n}d}"


def intdiv(a, b):
    return a // b


def check(D, mode):
    original(D)
    by_type = Counter()
    support = Counter()
    minimum_mass = Q**3 * UNITS
    swap = (2, 3, 0, 1, 4) if D else (1, 0, 2, 3, 4)

    def flip(c):
        return tuple(sorted(swap[i] for i in c))

    assert all(swap[swap[i]] == i and f[swap[i]] == -f[i] for i in range(5))
    assert all(weights[flip(a)] == weights[a] for a in weights)
    assert all({flip(a) for a in allowed[c]} == set(allowed[flip(c)]) for c in CUTS)
    assert all(
        active(D, mode, C) == active(D, mode, (flip(C[0]), *C[1:])) for C in product(CUTS, repeat=3)
    )
    sign_totals = Counter()
    for X in product(range(5), repeat=3):
        y = prod(f[i] for i in X)
        assert (1 + y) + (1 - y) == 2 and abs(y) <= 1

    for A in product(weights, repeat=3):
        P = prod(weights[a] for a in A)
        K = label(A, D, 1)
        by_type[K] += P
        # Every supported original column, both signs, all orientations.
        B = (flip(A[0]), *A[1:])
        assert label(B, D, -1) == K
        axes = [[c for c in CUTS if a in allowed[c]] for a in A]
        candidates = [C for C in product(*axes) if active(D, mode, C)]
        for s in (1, -1):
            Ks = label(A, D, s)
            b = [1 + s * y for _, y in profile(A)]
            assert sum(b) == 8 + Ks[1] and min(b) >= 0 and max(b) <= 2
            sign_totals[s] += P * sum(b)
            probs = [reply(D, mode, C, Ks, s) for C in candidates]
            mirror = [reply(D, mode, (flip(C[0]), *C[1:]), Ks, -s) for C in candidates]
            assert probs == mirror
            assert all(0 < x <= UNITS for x in probs) and sum(probs) == UNITS
            assert 1 <= len(probs) <= 27
            minimum_mass = min(minimum_mass, P * max(probs))
            if s == 1:
                support[len(probs)] += 1
    assert sign_totals[1] == sign_totals[-1] == 8 * Q**3
    assert minimum_mass * 10**5 > Q**3 * UNITS
    assert sum(by_type.values()) == Q**3
    # Each class consists of independent relabelings preserving f and axis
    # permutations. Both preserve all masses, row sums, labels and gradients.
    groups = defaultdict(list)
    for C in product(CUTS, repeat=3):
        groups[tuple(sorted(tuple(sorted(f[i] for i in c)) for c in C))].append(C)
    assert len(groups) == (120 if D else 84)
    assert sum(len(cc) for cc in groups.values()) == 15**3
    prices = defaultdict(int)
    costs = defaultdict(list)
    lower = upper = public = 0
    ranks = Counter()
    n_active = 0
    for orbit in groups.values():
        C = orbit[0]
        assert len({active(D, mode, c) for c in orbit}) == 1
        if not active(D, mode, C):
            continue
        n_active += len(orbit)
        data = chart(C, D, mode)
        K, P, _, _, mult = data
        w = [p * reply(D, mode, C, k) for p, k in zip(P, K)]
        lo, hi, hist, total = scores(w, data, True)
        for rank, n in hist.items():
            ranks[rank] += n * len(orbit)
        for p, k, a, b in zip(w, K, lo, hi):
            prices[k] = max(prices[k], b)
            costs[k].append(a)
            lower += len(orbit) * p * a
            upper += len(orbit) * p * b
        public += len(orbit) * total
    assert public == mult * Q**3 * UNITS
    assert prices.keys() == by_type.keys()
    upper_dual = sum(p * prices[k] for k, p in by_type.items()) * UNITS
    den = Q**3 * LOG * UNITS
    assert lower <= upper <= upper_dual and (upper_dual - lower) * 10**11 < den
    discrepancy = max(prices[k] - min(costs[k]) for k in prices)
    assert 0 <= discrepancy and discrepancy * 10**8 < LOG
    gap = 100 * LOG
    outsider = None
    priced = 0
    for orbit in groups.values():
        C = orbit[0]
        if active(D, mode, C):
            continue
        if mode == "short" and C == NEUTRAL:
            assert len(orbit) == 1
            continue
        priced += len(orbit)
        data = chart(C, D, mode)
        P = [prices[k] for k in data[0]]
        w = trial(data, P)
        _, hi, _, _ = scores(w, data, True)
        delta = min(p - b for p, b in zip(P, hi))
        assert delta * 20 > LOG, (D, mode, C, delta / LOG)
        if delta < gap:
            gap = delta
            outsider = C
    assert n_active + priced + int(mode == "short") == 15**3
    # Direct integer-enclosed perturbation bounds proving strict exclusion.
    # h=1e-8. For every column, raise the largest active entry m by h.
    # The active derivative falls by <= (9/8)*log2(1+h/m), including
    # the full orientation factor. Every active derivative starts within
    # discrepancy of its price. Compare the exact coefficient of T.
    h = Fraction(1, 10**8)
    hm = h * Fraction(Q**3 * UNITS, minimum_mass)
    ratio = 1 + hm
    _, logloss = logratio(ratio.numerator, ratio.denominator)
    penalty = Fraction(discrepancy, LOG) + Fraction(9 * logloss, 8 * LOG)
    width = Fraction(upper_dual - lower, den)
    margin = Fraction(gap, LOG) - penalty - width / h
    assert 0 <= penalty < Fraction(5, 1000)
    assert 0 <= width / h < Fraction(1, 1000)
    assert Fraction(gap, LOG) > Fraction(5, 100)
    assert margin > Fraction(44, 1000)
    # The displayed decimal endpoints enclose the objective exactly.
    lower_tick = lower * 10**11 // den
    upper_tick = ceil(upper_dual * 10**11, den)
    assert upper_tick == lower_tick + 1
    assert lower_tick * den <= lower * 10**11 <= upper_dual * 10**11 <= upper_tick * den
    print(
        ("dense" if D else "sparse"),
        mode,
        "primal ≥",
        decimal(lower, den),
        "dual ≤",
        decimal(upper_dual, den, True),
        "width < 1e-11",
    )
    print(
        "  active",
        n_active,
        "unused",
        priced,
        "reply fanout",
        dict(sorted(support.items())),
        "ranks",
        dict(sorted(ranks.items())),
    )
    print("  upper prices", [(k, decimal(v, LOG, True, 13)) for k, v in sorted(prices.items())])
    if outsider:
        print("  unused slack ≥", decimal(gap, LOG), "representative", outsider)
    print(
        "  minimum largest assigned prior mass",
        Fraction(minimum_mass, Q**3 * UNITS),
        "derivative penalty ≤",
        decimal(penalty.numerator, penalty.denominator, True),
        "exclusion margin ≥",
        decimal(margin.numerator, margin.denominator),
    )
    verify(D, mode, menus, allowed, NEUTRAL, chart, label, reply, Q, UNITS, width)
    return lower, upper_dual


if __name__ == "__main__":
    for D in [True, False]:
        modes = ["early"] + (["short"] if D else []) + ["adaptive", "omit"]
        previous = 0
        for mode in modes:
            lower, upper = check(D, mode)
            assert lower > previous
            previous = upper
