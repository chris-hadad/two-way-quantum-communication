"""Uniform, tilted and correlated input constants. Natural logs."""

from fractions import Fraction as Q
from itertools import combinations, product

from ranking import SCALE, integer_log

if not __debug__:
    raise SystemExit("Enable assertions.")

RHO = Q("0.29172")
GAMMA = Q("0.0029547213")
KAPPA = Q("0.22")
TARGET_GAP = Q("0.000780492")


def ln(x, up):
    x = Q(x)
    a, b = integer_log(x.numerator), integer_log(x.denominator)
    return Q(a[up] - b[not up], SCALE)


def change(lam, b, lower):
    # Upper approximation of b^(1-1/lam), checked by integer powers.
    p = b.numerator ** (lam - 1) * SCALE**lam
    q = b.denominator ** (lam - 1)
    lo, hi = 0, 6 * SCALE
    while hi - lo > 1:
        z = (hi + lo) // 2
        if z**lam * q < p:
            lo = z
        else:
            hi = z
    assert lo**lam * q < p <= hi**lam * q
    assert lam * (b - Q(hi, SCALE)) - (b - 1) > lower * (b * ln(b, True) - b + 1)


def compare(a, first, second, tolerance=0):
    def rate(beta):
        return a * second / (a * first / RHO + (beta - a * first) / KAPPA)

    r0 = rate(1)
    rmin = rate(1 + Q(3, 2) * (1 - a))
    assert 0 < rmin <= r0 < 1
    # The tangent to the rational function plus the divergence quadratic.
    y = r0 * a * first * GAMMA
    slope = y * r0 / (a * second * KAPPA)
    loss = y - Q("8.48") * slope**2 / (4 * (1 - r0))
    if tolerance:
        assert a >= Q("0.99")
        loss -= (1 + 80 + 65) * tolerance
    assert loss > TARGET_GAP
    print(
        "Minimum individual edge mass, dependence, guaranteed deficit",
        *(f"{float(x):.12g}" for x in (a / 10, tolerance, loss)),
    )
    return loss


def scalar_checks():
    assert ln(Q(5, 2), True) - 5 * ln(3, False) / 6 < TARGET_GAP
    assert RHO * GAMMA == Q("0.000861951297636")
    assert Q("0.91") * RHO * GAMMA > TARGET_GAP
    # Zero endpoint tests for the unrestricted contraction constant.
    for k in range(1, 5):
        v = [Q(0)] * k + [Q(1, 5 - k)] * (5 - k)
        a = [(x + y) / 4 for x, y in combinations(v, 2)]
        da = sum(x * ln(10 * x, False) for x in a if x)
        dx = sum(x * ln(5 * x, True) for x in v if x)
        assert da > KAPPA * dx
    first, second = Q("0.98"), Q("0.979")
    change(80, Q(5), first)
    change(65, Q(5, 2), second)
    change(65, Q(5, 2) / Q("0.99"), second)
    r = Q("0.2837")
    assert second / r >= first / RHO + (1 - first) / KAPPA
    assert first * GAMMA * r > Q("0.0008214")
    assert 1 + 80 + 65 == 146
    assert Q("0.0008214") - 146 * Q("2.8e-7") > TARGET_GAP
    assert compare(Q("0.96"), Q(1), Q(1)) > Q("0.000781")
    compare(Q("0.99"), first, second, Q("1.25e-7"))


def dependence_test():
    # A fair latent parity constraint can remove half the words with
    # exactly uniform endpoints, including the entire endpoint string.
    cycle = {tuple(sorted((j, (j + 1) % 5))) for j in range(5)}
    edges = list(combinations(range(5), 2))
    assert all(sum(x in a for a in cycle) == 2 for x in range(5))
    seen = {}
    for a in product(edges, repeat=3):
        if sum(e in cycle for e in a) % 2:
            continue
        for x in product(*a):
            seen.setdefault(x, set()).add(a)
    assert len(seen) == 125 and all(len(v) == 32 for v in seen.values())
    assert all(len({a[2] for a in words}) == 4 for words in seen.values())
    # Given both later pairs and the three endpoints, the first pair
    # has just two choices. The other two reverse steps have four each.
    for x, words in seen.items():
        prefixes = {a[1:] for a in words}
        assert len(prefixes) == 16
        assert all(sum(a[1:] == t for a in words) == 2 for t in prefixes)
    assert ln(2, True) < 2500000 * Q("2.8e-7")
    print("Exactly flat endpoint words, one bit of joint edge dependence verified.")


if __name__ == "__main__":
    scalar_checks()
    dependence_test()
