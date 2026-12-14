"""Exact checks of the even K5 support bound. Python 3 standard library, serial."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


V = range(5)
EDGES = list(combinations(V, 2))
CUTS = tuple(mask for mask in range(1, 32, 2) if mask != 31)


def color(x, y):
    assert x != y
    return int((x-y) % 5 in (1, 4))


def side(mask, x):
    return (mask >> x) & 1


@lru_cache(None)
def straddlers(edge):
    x, y = edge
    return tuple(m for m in CUTS if side(m, x) != side(m, y))


def opposite(edge, w, mask):
    choices = [z for z in edge if side(mask, z) != side(mask, w)]
    assert len(choices) == 1
    return choices[0]


@lru_cache(None)
def shifts(edge, w):
    return frozenset(color(*edge) ^ color(w, opposite(edge, w, m))
                     for m in straddlers(edge))


def local():
    for w in V:
        counts = Counter()
        for edge in EDGES:
            assert len(straddlers(edge)) == 8
            actual = shifts(edge, w)
            midpoint = (3 * sum(edge)) % 5
            predicted = ({0} if w in edge else {1} if w == midpoint else {0, 1})
            assert actual == predicted
            counts[color(*edge), actual] += 1
        for c in [0, 1]:
            assert [counts[c, frozenset(h)] for h in [{0}, {1}, {0, 1}]] == [2, 1, 2]
    print("all 5 letters, 10 edges, 8 separating cuts per edge verified")


def allowed_count(k):
    return (10**k - (6**k - 2**k)//2)//2


def support_check():
    # Count actual edges and attainable XOR sets. Repeated vertices are
    # unnecessary since local counts were verified for all possible letters.
    spectrum = Counter({(0, frozenset({0})): 1})
    for k in range(1, 21):
        new = Counter()
        for (old_c, options), cnt in spectrum.items():
            for edge in EDGES:
                group = frozenset(a ^ b for a in options for b in shifts(edge, k % 5))
                new[old_c ^ color(*edge), group] += cnt
        spectrum = new
        even = sum(cnt for (c, _), cnt in spectrum.items() if c == 0)
        accept = sum(cnt for (c, h), cnt in spectrum.items() if c == 0 and 0 in h)
        assert even == 10**k//2
        assert accept == allowed_count(k)
    # Literal five-coordinate enumeration, without the preceding recurrence.
    success = 0
    for edges in product(EDGES, repeat=5):
        if sum(color(*e) for e in edges) % 2:
            continue
        feasible = [tuple({color(w, z) for z in edge if z != w})
                    for w, edge in zip(V, edges)]
        success += any(sum(cols) % 2 == 0 for cols in product(*feasible))
    assert success == allowed_count(5) == 48064
    print("exact support counts k = 1..20, explicit k = 5 count", success, "of 50000")


def log_bounds(r, terms=70):
    # ln(r) = 2 sum_{j>=0} t^(2j+1)/(2j+1). The remainder is
    # bounded in magnitude by the first omitted term over 1-t^2.
    t = (r - 1)/(r + 1)
    assert isinstance(t, F) and abs(t) < 1
    partial = 2*sum(t**(2*j+1)/(2*j+1) for j in range(terms))
    err = 2*abs(t)**(2*terms+1)/((2*terms+1)*(1-t*t))
    return partial-err, partial+err


def signs():
    ll, lu = log_bounds(F(5, 2))
    tl, tu = log_bounds(F(3))
    scale = 10**12
    for k in range(1, 21):
        total, accept = 10**k//2, allowed_count(k)
        left = 5**(6*k) * accept**6
        right = 3**(5*k) * 2**(6*k) * total**6
        assert (left < right if k <= 8 else left > right)
        al, au = log_bounds(F(accept, total))
        low, high = 5*tl/6-lu-au/k, 5*tu/6-ll-al/k
        assert low > 0 if k <= 8 else high < 0
        if k <= 10:
            print("k =", k, "target - upper, nats/site in 10^-12 units:",
                  (low*scale)//1, "to", -((-high*scale)//1))


@lru_cache(None)
def factors(number):
    """Exact formal log signature via prime exponents."""
    assert number > 0
    ans = Counter()
    d = 2
    while d*d <= number:
        while number % d == 0:
            ans[d] += 1
            number //= d
        d += 1
    if number > 1:
        ans[number] += 1
    return ans


def log_term(signature, x, weight):
    for p, power in factors(x.numerator).items():
        signature[p] += power * weight
    for p, power in factors(x.denominator).items():
        signature[p] -= power * weight


def hterm(signature, joint, base, sign):
    # Total-mass times conditional entropy. No zero-mass cells enter.
    assert sum(joint.values()) == sum(base.values())
    for weight in joint.values():
        log_term(signature, weight, -sign * weight)
    for weight in base.values():
        log_term(signature, weight, sign * weight)


def independent_given(triples):
    # Each count is indexed by (conditioning value, left, right).
    left, right, base = Counter(), Counter(), Counter()
    for (c, u, v), weight in triples.items():
        left[c, u] += weight
        right[c, v] += weight
        base[c] += weight
    return all(weight * base[c] == left[c, u]*right[c, v]
               for (c, u, v), weight in triples.items())


def block_edges(k):
    return tuple(a for a in product(EDGES, repeat=k)
                 if sum(color(*e) for e in a) % 2 == 0)


def orientation_rows(blocks):
    for raw in product(*(block_edges(k) for k in blocks)):
        edges = sum(raw, ())
        for bits in product(range(2), repeat=len(edges)):
            x = tuple(edge[bit] for edge, bit in zip(edges, bits))
            e = tuple(edge[1-bit] for edge, bit in zip(edges, bits))
            yield edges, x, e


def fixture(bob_reveals=False):
    # Two independent groups of lengths 2 and 1. The first message mixes
    # both groups with genuine zeros. Alice's common coin also couples them.
    blocks = (2, 1)
    aa, xx, xa, axsr, asr = (Counter() for _ in range(5))
    esr, xesr, xs, ss, axs, ass = (Counter() for _ in range(6))
    posterior = defaultdict(Counter)
    rows = []
    for a, x, e in orientation_rows(blocks):
        aa[a] += 1
        xx[x] += 1
        xa[x, a] += 1
        z = (x[0] + 2*x[1] + 3*x[2]) % 5
        bob = [(x, 4)] if bob_reveals else [(0, z), (1, 4-z)]
        for s, ns in bob:
            if not ns:
                continue
            t = (sum(sum(edge) for edge in a) + (s[0] if bob_reveals else s)) % 3
            for j, nr in enumerate([t, 2-t]):
                if not nr:
                    continue
                r = tuple(straddlers(edge)[j] for edge in a)
                weight = ns * nr
                rows.append((a, x, e, s, r, weight))
                axsr[(a, s), x, r] += weight
                asr[a, s, r] += weight
                esr[e, s, r] += weight
                xesr[x, e, s, r] += weight
                xs[x, s] += weight
                ss[s] += weight
                axs[a, x, s] += weight
                ass[a, s] += weight
                posterior[e, s, r][x] += weight
    ambient = prod(10**k//2 for k in blocks)
    degree = prod(4**k//2 for k in blocks)
    assert len(aa) == ambient and len(xx) == 5**sum(blocks)
    assert set(aa.values()) == {2**sum(blocks)} and set(xx.values()) == {degree}
    assert set(xa.values()) == {1} and independent_given(axsr)
    assert len(xs) < len(xx)*len(ss)
    assert any(len(tab) > 1 for tab in posterior.values()) != bob_reveals

    wesr, ws, aws, awsr = (Counter() for _ in range(4))
    for a, x, e, s, r, weight in rows:
        for w, num in posterior[e, s, r].items():
            value = F(weight * num, esr[e, s, r])
            assert e == tuple(opposite(edge, letter, mask)
                              for edge, letter, mask in zip(a, w, r))
            assert (color(w[0], e[0]) ^ color(w[1], e[1])) == 0
            assert color(w[2], e[2]) == 0
            wesr[w, e, s, r] += value
            ws[w, s] += value
            aws[a, w, s] += value
            awsr[(a, s), w, r] += value
    assert xesr == wesr and xs == ws
    assert independent_given(awsr) == bob_reveals
    # H(W|A,S,R) = H(X|A,S) + Y.
    sig = Counter()
    hterm(sig, awsr, asr, 1)
    hterm(sig, axs, ass, -1)
    hterm(sig, xesr, esr, -1)
    assert not any(sig.values())
    # n ln(5/2)-Y = ln|Omega|-H(A|W,S)+I(W;R|A,S).
    sig = Counter()
    mass = sum(ss.values())
    log_term(sig, F(5, 2), sum(blocks) * mass)
    hterm(sig, xesr, esr, -1)
    log_term(sig, ambient, -mass)
    hterm(sig, aws, ws, 1)
    hterm(sig, aws, ass, -1)
    hterm(sig, awsr, asr, 1)
    assert not any(sig.values())
    print("exact original-variable identities, 2+1 sites, Bob reveals =", bob_reveals,
          "R term positive =", not independent_given(awsr))


def overcount():
    triples = Counter()
    for a, x, e in orientation_rows((1, 1)):
        s = int(x[0] == 0) ^ int(x[1] == 0)
        triples[(s, a[0]), x[0], a[1]] += 1
    assert not independent_given(triples)
    print("XOR control witnesses strict overcount from conditioning on earlier X")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    local()
    support_check()
    signs()
    fixture()
    fixture(True)
    overcount()
