"""Small exhaustive tests for the first-report reconstruction. Standard library only."""

from collections import defaultdict
from itertools import combinations, product
from math import ceil, fsum, isclose, log2, prod, sqrt

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

NAMES = tuple(range(5))
PAIRS = tuple(combinations(NAMES, 2))


def check(x, y):
    assert isclose(x, y, rel_tol=2e-11, abs_tol=2e-11), (x, y)


def entropy(weights):
    return fsum(-w * log2(w) for w in weights if w > 0)


def diameters(words, b):
    k = len(next(iter(b.values())))
    for w in words:
        assert all(v > 0 for v in b[w])
        check(fsum(b[w]), 1)
    p = [fsum(b[w][i] for w in words) / len(words) for i in range(k)]
    profiles = [[b[w][i] / p[i] for w in words] for i in range(k)]
    result = {1: 0, 2: 0, 3: 0, 5: 0, "inf": 0}
    for a, c in combinations(profiles, 2):
        diff = [abs(x - y) for x, y in zip(a, c)]
        for q in (1, 2, 3, 5):
            result[q] = max(
                result[q], (fsum(v**q for v in diff) / len(words)) ** (1 / q)
            )
        result["inf"] = max(result["inf"], max(diff))
    return result, p


def split(words, on_typical, m, eps, use_copies=True):
    counts = [sum(row == j for row in on_typical.values()) for j in range(m)]
    copies = [
        max(1, ceil(m * cnt / len(on_typical))) if use_copies else 1 for cnt in counts
    ]
    rows = [j for j in range(m) for _ in range(copies[j])]
    k = len(rows)
    assert m <= k <= 2 * m
    b = {}
    for w in words:
        if w in on_typical:
            b[w] = [
                (1 - eps) * (on_typical[w] == j) / copies[j] + eps / k for j in rows
            ]
        else:
            b[w] = [1 / k] * k
    diam, p = diameters(words, b)
    assert min(p) >= eps / k - 1e-12
    if use_copies:
        t = len(on_typical) / len(words)
        assert (
            max(cnt / size for cnt, size in zip(counts, copies)) <= len(on_typical) / m
        )
        assert diam[1] <= 12 * t / eps and diam["inf"] <= 2 * m / eps
    for q in (2, 3, 5):
        assert diam[q] <= diam[1] ** (1 / q) * diam["inf"] ** (1 - 1 / q) + 1e-10
    return b, rows, diam, p


def fixed_and_skewed_controls():
    print("Fixed pair {0,1}, U=X. Enumerated finite words and all report pairs.")
    for n in (1, 2, 3, 4):
        words = list(product(NAMES, repeat=n))
        index = dict(zip(product((0, 1), repeat=n), range(2**n)))
        m = 2**n
        eps = 1 / (n + 1)
        b, rows, di, p = split(words, index, m, eps)
        for q in (1, 2, 3, 5):
            check(di[q], m * (1 - eps) * (2 / 5**n) ** (1 / q))
        check(di["inf"], m * (1 - eps))
        check(di[2] ** 2, 2 * (1 - eps) ** 2 * (4 / 5) ** n)
        check(fsum(b[w][j] for w, j in index.items()) / m, 1 - eps + eps / m)
        for ph in p:
            check(ph, 1 / m)
        print(
            f"N={n}  size={m}  D1={di[1]:.8f}  D2^2={di[2] ** 2:.8f}  Dinf={di['inf']:.8f}"
        )
    print(f"Exact asymptotic squared RMS exponent {log2(4 / 5):.9f} bits per copy.")

    print("Skewed row loads. The split and unsplit comparisons use identical padding.")
    for n, length in [(4, 16), (2, 25)]:
        words = list(product(NAMES, repeat=n))
        heavy = {w: int(i == 0) for i, w in enumerate(words[:length])}
        _, rows, di, p = split(words, heavy, 8, 1 / 10)
        _, _, unsplit, _ = split(words, heavy, 8, 1 / 10, False)
        print(
            f"T={length}/{len(words)}  K={len(rows)}  min p={min(p):.8f}  D2^2={di[2] ** 2:.8f}  unsplit D2^2={unsplit[2] ** 2:.8f}"
        )
        if n == 4:
            assert di[2] < unsplit[2]


def cut_kernel(a, u):
    third = min(set(NAMES) - set(a))
    return (
        (frozenset((a[u],)), (1 + u) / 3),
        (frozenset((a[1 - u], third)), (2 - u) / 3),
    )


def row_decoder(pair_word, row):
    candidates = [(0, row), (1, 1 - row)]
    return next(
        (
            v
            for v in candidates
            if all(u in (lo % 2, hi % 2) for u, (lo, hi) in zip(v, pair_word))
        ),
        candidates[0],
    )


def push(table, key, weight):
    table[key] += weight


def h(table):
    return entropy(table.values())


def coherent_control():
    # A small code checks the finite identities. Its coordination error is unrestricted.
    words = list(product(NAMES, repeat=2))
    assignments = {w: (w[0] + w[1]) % 2 for w in words if w[0] != 4 or w[1] == 4}
    b, rows, _, p = split(words, assignments, 2, 1 / 9)
    assert max(p) > min(p)
    prior = {a: (i + 1) / 55 for i, a in enumerate(PAIRS)}
    # Exhaustively check Alice's transitive preparation for one site.
    from itertools import permutations

    for a in PAIRS:
        check(
            fsum(
                10 * prior[tuple(sorted(g[j] for j in a))] / 120
                for g in permutations(NAMES)
            ),
            1,
        )
    by_branch = defaultdict(dict)
    classical = defaultdict(float)
    hv, yz, yz_hv, yz_hvf, zf_hv, zfh, yzfh = (defaultdict(float) for _ in range(7))
    zfv_i, v_i = defaultdict(float), defaultdict(float)
    for aw in product(PAIRS, repeat=2):
        for x in product(*aw):
            e = tuple(hi if v == lo else lo for (lo, hi), v in zip(aw, x))
            source = prod(prior[a] for a in aw) / 4
            for report, prob in enumerate(b[x]):
                v = row_decoder(aw, rows[report])
                options = [cut_kernel(a, u) for a, u in zip(aw, v)]
                for reply in product(*options):
                    r = tuple(step[0] for step in reply)
                    rprob = prod(step[1] for step in reply)
                    side = tuple(j in cut for cut, j in zip(r, x))
                    assert all((j in cut) != s for cut, j, s in zip(r, e, side))
                    alice_e = tuple(
                        next(j for j in pair if (j in cut) != s)
                        for pair, cut, s in zip(aw, r, side)
                    )
                    assert alice_e == e
                    branch = (report, r, side, alice_e)
                    amp = sqrt(source) * sqrt(prob) * sqrt(rprob)
                    assert (aw, x) not in by_branch[branch]
                    by_branch[branch][aw, x] = amp
                    mass = source * prob * rprob
                    push(classical, (branch, x), mass)
                    push(hv, (report, v), mass)
                    push(yz, (x, e), mass)
                    push(yz_hv, (x, e, report, v), mass)
                    push(yz_hvf, (x, e, report, v, r), mass)
                    push(zf_hv, (e, r, report, v), mass)
                    push(zfh, (e, r, report), mass)
                    push(yzfh, (x, e, r, report), mass)
                    for j in range(2):
                        push(zfv_i, (e[j], r[j], v[j]), mass / 2)
                        push(v_i, v[j], mass / 2)
    check(fsum(classical.values()), 1)
    schmidt = 0
    for branch, states in by_branch.items():
        # This support has one nonzero entry per occupied row and column.
        assert (
            len({aw for aw, x in states}) == len({x for aw, x in states}) == len(states)
        )
        norm2 = fsum(amp**2 for amp in states.values())
        for (aw, x), amp in states.items():
            check(amp**2, classical[branch, x])
        schmidt += norm2 * entropy(amp**2 / norm2 for amp in states.values())
    raw = h(yzfh) - h(zfh)
    check(schmidt, raw)
    assert raw > 0
    cond_v = h(yz_hvf) - h(zf_hv)
    lower = h(yz) + h(yz_hvf) - h(yz_hv) - h(hv) - 2 * (h(zfv_i) - h(v_i))
    assert lower <= cond_v + 1e-10 and cond_v <= raw + 1e-10
    assert h(hv) <= log2(2 * len(rows)) + 1e-10
    print(
        f"Two copies, both cut shapes. Branches={len(by_branch)}, amplitudes={len(classical)}."
    )
    print(
        f"Mean Schmidt entropy={schmidt:.9f}, actual conditional entropy={raw:.9f}, with V={cond_v:.9f}, finite lower bound={lower:.9f}."
    )


def positive_yield_test():
    # K_{2,3}. U identifies the survivor's part, A gives no information about U.
    # Alice uses the common bipartition or a singleton of the presumed loss.
    target = (1 + log2(3)) / 2
    for eps in (0, 0.01):
        yzhf, zhf, yz, hv, zfv = (defaultdict(float) for _ in range(5))
        for a in product((0, 1), (2, 3, 4)):
            for u in (0, 1):
                x, e = a[u], a[1 - u]
                for report in (0, 1):
                    for r in (frozenset((0, 1)), frozenset((a[1 - report],))):
                        assert (x in r) != (e in r)
                        mass = ((1 - eps) * (report == u) + eps / 2) / 24
                        for table, key in (
                            (yzhf, (x, e, report, r)),
                            (zhf, (e, report, r)),
                            (yz, (x, e)),
                            (hv, (report, report)),
                            (zfv, (e, r, report)),
                        ):
                            push(table, key, mass)
        check(fsum(yzhf.values()), 1)
        raw = h(yzhf) - h(zhf)
        bound = h(yz) + 1 - h(hv) - (h(zfv) - h(hv))
        check(raw, (1 - eps / 4) * target)
        check(bound, raw - entropy((eps / 2, 1 - eps / 2)))
        assert bound > 1
        print(
            f"K(2,3), beta=1, epsilon={eps}. Target={target:.9f}, actual={raw:.9f}, finite lower bound={bound:.9f}."
        )


def zero_cost_test():
    pairs = ((0, 1), (0, 2), (1, 2), (3, 4))
    p_x, p_ax, p_aux, p_au, p_u = (defaultdict(float) for _ in range(5))
    for a in pairs:
        for x in a:
            for u in (0, 1):
                pu1 = 1 / 4 if x < 3 else 3 / 4
                mass = (pu1 if u else 1 - pu1) / 8
                for table, key in (
                    (p_x, x),
                    (p_ax, (a, x)),
                    (p_aux, (a, u, x)),
                    (p_au, (a, u)),
                    (p_u, u),
                ):
                    push(table, key, mass)
    beta = h(p_ax) + h(p_au) - 2 - h(p_aux)
    ainfo = 2 + h(p_u) - h(p_au)
    check(beta, 0)
    assert ainfo > 0
    di, p = diameters(NAMES, {x: (1,) for x in NAMES})
    assert not any(di.values())
    print(
        f"Disconnected support. beta={beta:.9f}, I(A;U)={ainfo:.9f}, singleton diameters all zero."
    )


def critical_test():
    from math import erfc, exp, lgamma, log

    lo, hi = 0, 0.5
    for _ in range(60):
        v = (lo + hi) / 2
        if entropy((v, 1 - v)) < 2 * (log2(5) - 2):
            lo = v
        else:
            hi = v
    p = (0.5, (1 - v) / 2, v / 2)
    check(log2(5) - entropy(p), 1)
    ell = [log2(5 * x) for x in p]
    sigma = sqrt(fsum(w * (r - 1) ** 2 for w, r in zip(p, ell)))
    print(
        f"Critical exact-support case. v={v:.10f}, sigma={sigma:.10f}, CLT limit={erfc(0.5 / sqrt(2)) / 2:.9f}."
    )
    for n in (64, 256, 1024):
        logfact = [lgamma(j + 1) for j in range(n + 1)]
        parts = [[j * log(prob) - logfact[j] for j in range(n + 1)] for prob in p]
        tail, total = 0, 0
        for i in range(n + 1):
            for j in range(n - i + 1):
                k = n - i - j
                weight = exp(logfact[n] + parts[0][i] + parts[1][j] + parts[2][k])
                total += weight
                if i * ell[0] + j * ell[1] + k * ell[2] <= n - sigma * sqrt(n) / 2:
                    tail += weight
        check(total, 1)
        assert 0.25 < tail < 0.36
        print(f"N={n}  multinomial lower-tail probability={tail:.9f}")


def type_test():
    weights = (1 / 2, 1 / 3, 1 / 6)
    m = 5
    types = defaultdict(float)
    ranks = defaultdict(int)
    for word in product(range(3), repeat=m):
        hist = tuple(word.count(i) for i in range(3))
        types[hist] += prod(weights[j] for j in word)
        ranks[hist] += 1
    value = fsum(mass * log2(ranks[hist]) for hist, mass in types.items())
    check(value + h(types), m * entropy(weights))
    print(
        f"Five repeats of one rank-three branch. Mean log rank={value:.9f}, type charge={h(types):.9f}."
    )


if __name__ == "__main__":
    fixed_and_skewed_controls()
    coherent_control()
    positive_yield_test()
    zero_cost_test()
    critical_test()
    type_test()
    print("First-report reconstruction controls passed.")
