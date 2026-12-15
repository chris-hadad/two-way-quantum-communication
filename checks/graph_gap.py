"""Exact independent checks for a larger joint-prior gap. No external modules."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod


if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def require(ok):
    if not ok:
        raise ArithmeticError("failed bound")


def reduced_log(x):
    require(1 <= x <= 2)
    y = (x - 1) / (x + 1)
    left = 2 * sum(y**j / j for j in range(1, 33, 2))
    return left, left + 2 * y**33 / (33 * (1 - y * y))


def bounds(x):
    n = 0
    while x > 2:
        n += 1
        x /= 2
    return tuple(a + n * b for a, b in zip(reduced_log(x), reduced_log(F(2))))


def tilt():
    for m, target in [(F(".03"), F(".59")), (F(".2"), F(".5"))]:
        r = F(16, 17) * (1 - m)
        # 1 - exp(-r) > target via the positive fourth-order Taylor bound.
        require((1 - target) * (1 + r + r**2 / 2 + r**3 / 6 + r**4 / 24) > 1)


def edges():
    names = set(range(5))
    pairs = list(map(frozenset, combinations(names, 2)))
    indicators = 0
    for e in names:
        for x, w in product(names - {e}, repeat=2):
            a, b = {x, e}, {w, e}
            for pair in pairs:
                lhs = int(b == pair and x not in pair)
                lhs -= int(len(pair & b) == 1 and x in pair - b)
                require(lhs <= int(b == pair) - int(a == pair))
                indicators += 1
    # Enumerate the entire complement as zero, one, or two disjoint edges.
    count = 0
    for n in range(3):
        for missing in combinations(pairs, n):
            if len(set().union(*missing)) != 2 * n:
                continue
            count += 1
            graph = set(pairs) - set(missing)
            triangles = []
            for triple in combinations(names, 3):
                number = sum(edge <= set(triple) for edge in graph)
                require(number >= 2)
                if number == 3:
                    triangles.append(set(triple))
            require(set.union(*triangles) == names)
            for four in combinations(names, 4):
                require(any(a | b == set(four) for a, b in combinations(graph, 2)))
    require(count == 26)
    print("frequent-pair implications", indicators, "matching complements", count)


def intervals(radius):
    def odds(y):
        return y / (1 - y)

    bad = []
    maximum = F(0)
    for triple in product((1, 2, 3, 4), repeat=3):
        lower, upper = [
            prod(odds(F(j, 5) + s * radius) for j in triple) for s in (-1, 1)
        ]
        if lower <= 1 <= upper:
            bad.append(triple)
        else:
            maximum = max(maximum, min(upper, 1 / lower))
    return bad, maximum


def budget():
    rows = [
        (".002", ".00021", ".095", ".733"),
        (".008", ".00040", ".090", ".817"),
        (".030", ".00059", ".069", "1.033"),
    ]
    k, P = F(".0368"), F(".184")
    slope = F(".00000078")
    for (m, eta, delta, cap), next_cap in zip(rows, [".817", "1.033", "1.61"]):
        m, eta, delta, cap = map(F, (m, eta, delta, cap))
        floor = F(".2") - eta
        maximum = F(".16") + F("4.4") * eta
        require(maximum + k < floor)
        require(1 - maximum / floor > P)
        error_squared = eta**2 * (
            (F(".4") / k) ** 2 * (2 / (F(".59") * m) + 2) + 1 / floor**2
        )
        require(error_squared < delta**2)
        require(2 * (F(".4") + delta) + 2 * m < 1)
        require(F(".2") - F("1.5") * delta >= F(".057"))
        require(eta**2 * (1 + (4 / F(".057") + 2) / P**2) < F(".03") ** 2)
        require(F(".21") * k - eta > F(".007"))
        require(
            eta**2 * (1 + (4 / F(".17") + 3) / P**2 + 3 / F(".007")) < F(".024") ** 2
        )
        entropy = 3 * m * bounds(1 / m)[1] + (1 - 3 * m) * bounds(2 / (1 - 3 * m))[1]
        require(entropy < cap)
        require(2 * eta**2 > slope * (F(next_cap) - F(".733")))
        print("threshold m", m, "certified entropy below", cap)
    require(bounds(F(5))[1] < F("1.61"))
    require(F(".176") / F(".824") > F(".21"))
    require(F(".16") + F("4.4") * eta + F(".037") >= floor)
    gap = (bounds(F(5, 2))[0] - F(".733")) * slope / (6 + slope)
    require(gap > F(23, 10**9))
    print("gap rounded down in 1e-12 nats", gap * 10**12 // 1)


def prior_proof():
    # Checks of the original 3e-12 constants without the amended subset bound.
    eps = F(".00001")
    t, k = F(".01"), F(".035")
    require(2 * (F(".16") + F("4.4") * eps + k) < 2 * (F(".2") - eps))
    for m, delta in [(t, F(".047")), (F(".12"), F(".0046"))]:
        require(
            F(".4") * (4 * (1 + 1 / m) + 2) * eps / k + eps / (F(".2") - eps) < delta
        )
    require(2 * F(".447") + 2 * t < 1)
    require(F(".2") - F("1.5") * F(".047") > F(".12"))
    require(F("1.5") * F(".0046") < F(".007"))
    require(F(".18") / F(".82") > F(".21"))
    low = F(".087")
    require(k / (2 * (F(".2") + eps)) > low)
    require(
        F(".042") * (F(".2") - eps) / (F(".2") + eps) - 2 * F("1.21") * eps / low
        > F(".04")
    )
    require(F(".014") + 2 * eps / (F(".08") * low - 2 * eps) < F(".02"))
    threshold = F(3, 10**12)
    risk = 6 * threshold / (2 * eps**2)
    mass = F(".03")
    h = mass * bounds(F(100))[1] + (1 - mass) * bounds(2 / (1 - mass))[1]
    require(h < F(".841"))
    require(
        (1 - risk) * F(".841") + risk * bounds(F(5))[1] < bounds(F(5, 2))[0] - threshold
    )
    print("original scalar comparisons passed")


if __name__ == "__main__":
    prior_proof()
    tilt()
    edges()
    for radius in (".02", ".024", ".025"):
        failures, nearest = intervals(F(radius))
        require((radius == ".025") == bool(failures))
        print(
            "radius",
            radius,
            "products enclosing one",
            len(failures),
            "largest separated reciprocal or upper bound",
            nearest,
        )
    budget()
