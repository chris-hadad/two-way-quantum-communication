"""Real histories and the four-axis affine bound. Run python3 -IBS column_checks.py."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import fsum, log

if not __debug__:
    raise SystemExit("Enable assertions.")

SITES = tuple(range(5))
PAIRS = tuple(combinations(SITES, 2))
WORDS = tuple(product(SITES, repeat=4))
UNIT = 10**14
A, B, C, D, L = (
    int(F(x) * UNIT)
    for x in (".0233081875", "2.59067639453125", ".0327957", ".00504885", ".00291")
)
U4 = F(366203, 100000)


def parts(word, i, swap):
    first, rest = (word[i],), word[:i] + word[i + 1 :]
    return (rest, first) if swap else (first, rest)


@lru_cache(None)
def projections(pair_tuple):
    return tuple(product(*pair_tuple))


def direction(alpha, beta, axis, swap):
    """Twice each linear factor, with the variables in their physical order."""
    left, right = Counter(), Counter()
    cross, sites = Counter(), Counter()
    k, h = (11, 72) if swap else (72, 11)
    for a, mass in alpha.items():
        i, outside = parts(a, axis, swap)
        left[i] += mass
        for j in projections(outside):
            cross[i, j] += mass
    for x, mass in beta.items():
        inside, j = parts(x, axis, swap)
        right[j] += mass
        sites[inside, j] += mass
    hits = row = col = linear = deduction = original = 0
    for i, p in left.items():
        choices = projections(i)
        for j, q in right.items():
            u = cross[i, j]
            v = sum(sites[x, j] for x in choices)
            hits += u * v
            col += u * q
            row += p * v
            f, g = 2 * p - k * u, 2 * q - h * v
            original += f * g - max(-f, 0) * max(-g, 0)
            linear += max(f, 0) * g
            deduction += max(-f, 0) * max(g, 0)
    assert linear - deduction == original
    return hits, (col if swap else row), (row if swap else col), linear, deduction


def price(a, b):
    """Return the affine price and the exact correction in probability units."""
    mass = sum(a.values()) * sum(b.values())
    affine = penalty = 0
    hits = sum(p * sum(b.get(x, 0) for x in projections(word)) for word, p in a.items())
    for i in range(4):
        first = direction(a, b, i, False)
        second = direction(a, b, i, True)
        assert first[:3] == second[:3] and first[0] == hits
        base = A * mass + B * hits + C * first[2] + D * first[1]
        affine += 8 * base + L * (first[3] + second[3])
        penalty += L * (first[4] + second[4])
    assert affine >= penalty >= 0
    unit = 32 * UNIT * 16 * sum(a.values())
    return F(affine, unit), F(penalty, unit)


def alphabet(a):
    weights = Counter()
    for word, p in a.items():
        for x in projections(word):
            weights[x] += p
    assert sum(weights.values()) == 16 * sum(a.values())
    return weights


def verify(name, a, labels):
    pi = alphabet(a)
    full = dict.fromkeys(WORDS, 1)
    active = dict.fromkeys(pi, 1)
    null = {x: 1 for x in full if not pi[x]}
    initial, fee = price(a, full)
    assert fee == 0 and initial <= U4
    applied, unused = price(a, null)
    supported, residual = price(a, active)
    assert initial == applied + supported and applied >= unused
    plain = loss = all_plain = all_loss = 0
    for label in labels:
        beta = {x: label(x) for x in full if label(x)}
        # Cutting to support is for the accounting only.
        h = {x: b for x, b in beta.items() if pi[x]}
        lin, penalty = price(a, h)
        full_linear, full_fee = price(a, beta)
        assert full_linear - full_fee >= lin - penalty
        total = sum(pi[x] * b for x, b in h.items())
        if not total:
            assert lin == penalty == 0
        else:
            # Explicit posterior splitting in rational arithmetic.
            post = {x: F(pi[x] * b, total) for x, b in h.items()}
            assert sum(post.values()) == 1
            assert all(w * total / pi[x] == h[x] for x, w in post.items())
        plain += lin
        loss += penalty
        all_plain += full_linear
        all_loss += full_fee
    den = {sum(g(x) for g in labels) for x in full}
    assert len(den) == 1
    scale = den.pop()
    assert all_plain == scale * initial and plain == scale * supported
    assert all_plain - all_loss >= plain - loss and loss >= scale * residual
    drops = U4 - initial, applied, loss / scale
    assert 0 <= sum(drops) <= U4
    print(
        name,
        "support",
        len(a),
        len(pi),
        "deductions",
        *(str(x) for x in drops),
        "ceiling",
        float(U4 - sum(drops)),
    )
    return drops


def masks():
    crossings = ((0, 3), (0, 4), (1, 3), (1, 4), (2, 3), (2, 4))
    rectangles = dict.fromkeys(product(crossings, repeat=4), 1)
    uniform = dict.fromkeys(product(PAIRS, repeat=4), 1)
    adverse = {}
    for u, v in product(range(4), range(3)):
        if (u, v) in [(0, 0), (1, 1)]:
            continue
        for w, z in product(range(2), repeat=2):
            for i, j, k in product((3, 4), repeat=3):
                adverse[(u, 4), (v, i), (w, j), (z, k)] = 1
    assert len(adverse) == 320
    silent = [lambda x: 1]
    assert verify("Uniform, silent", uniform, silent) == (0, 0, 0)

    def check_sum(s):
        def rule(x):
            return int(sum(x) % 5 == s)

        return rule

    complete = [check_sum(s) for s in range(5)]
    gamma = verify("Uniform, checksum", uniform, complete)
    assert gamma[:2] == (0, 0) and gamma[2] > 0
    assert verify("Rectangular, silent", rectangles, silent) == (0, 0, 0)

    def selected(x):
        return int(
            x[0] < 4
            and x[1] < 3
            and (x[0], x[1]) not in ((0, 0), (1, 1))
            and x[2] != 2
            and x[3] != 2
        )

    assert sum(map(selected, WORDS)) == 160
    assert (
        verify(
            "Correlated, four active boxes",
            adverse,
            [selected, lambda x: 1 - selected(x)],
        )[1]
        > 0
    )

    def sharp(x):
        return (x[0] + x[2] + x[3]) % 4

    def noisy(s):
        return lambda x: 1 + 12 * int(sharp(x) == s)

    verify("Correlated, positive", adverse, [noisy(s) for s in range(4)])
    verify(
        "One pair word, unused answer",
        {((0, 1),) * 4: 1},
        [lambda x: int(x[0] == 4), lambda x: int(x[0] != 4)],
    )


def ent(c):
    m = sum(c.values())
    return fsum(v / m * log(m / v) for v in c.values() if v)


def repeated():
    # A repeated position controls which of two disjoint groups is read next.
    choices = ((0, 2), (1, 2), (0, 3), (1, 3))
    pairs = [
        tuple(choices[j] for j in ix)
        for ix in product(range(4), repeat=5)
        if sum(ix) % 8 == 0
    ]
    weights = Counter()
    for a in pairs:
        for x in product(*a):
            e = tuple(sum(b) - y for b, y in zip(a, x))
            if x[0] & 1:
                q = ((x[1] + x[3] + x[0]) % 2, (x[2] + x[4] + x[0]) % 2)
            else:
                q = ((sum(x) + x[0]) % 2, 0)
            # Suppress the repeated letter, retain the two answers.
            weights[x, e, q, x[0]] += 1

    def H(*fields):
        c = Counter()
        for k, w in weights.items():
            c[tuple(k[i] for i in fields)] += w
        return ent(c)

    # Fixed cut 01|234, so R is constant.
    Y = H(0, 1, 2) - H(1, 2)
    fine = H(0, 1, 2, 3) - H(1, 2, 3)
    leakage = H(1, 2, 3) - H(1, 2)
    assert abs(Y - fine - leakage) < 1e-12 and 0 < leakage <= log(2) + 1e-12
    assert leakage <= H(2, 3) - H(2) + 1e-12
    print("Repeated letter", len(pairs), sum(weights.values()), Y, fine, leakage)


if __name__ == "__main__":
    masks()
    repeated()
