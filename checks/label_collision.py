"""Rational proof of conditional copy tests. Run with python3 label_collision.py."""

from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(condition):
    if not condition:
        raise ArithmeticError("certificate check failed")


# All entries are millionths of a nat. Codes 0 and 1 mean A and B.
# Global entries are tilt AA, tilt AB, tilt BB, occupied singleton bonus,
# cross skew. A side key is (A count on +, B count on +).
# A side entry is (AA fairness, BB fairness, h). Each h key gives the
# label on +, the label on -, and the coarse copy label, in that order.
DATA = {
    "2+3": (
        2,
        False,
        4430,
        (157403, 46976, -234509, 0, -23488),
        {
            (0, 1): (0, -244290, {"101": 2252, "111": 267656}),
            (1, 0): (-67029, 0, {"000": -658}),
            (0, 2): (0, -198597, {"111": 397194}),
            (1, 1): (
                -245192,
                -191688,
                {
                    "000": 544122,
                    "001": 272649,
                    "010": 271300,
                    "011": -16079,
                    "100": -183360,
                    "101": 183014,
                    "110": 165837,
                    "111": 516352,
                },
            ),
        },
    ),
    "1+4": (
        1,
        False,
        6890,
        (0, 204389, -116901, 0, -77653),
        {
            (0, 1): (0, -81575, {"101": -30069, "111": 101067}),
            (0, 2): (0, -152757, {"101": -52123, "111": 296590}),
            (1, 1): (0, -50116, {"011": 101664, "111": 239736}),
        },
    ),
    "1+1+3": (
        2,
        True,
        1626,
        (16759, -6896, -97231, 99624, -23391),
        {
            (0, 1): (0, -101698, {"101": -5794, "111": 100027}),
            (0, 2): (0, -96321, {"101": -11555, "111": 192641}),
            (1, 1): (0, -53415, {"001": -14737, "011": 7797, "101": 14395, "111": 207729}),
        },
    ),
}


def micro(x):
    return Q(x, 10**6)


def up(x):
    return Q(-((-x * 10**12) // 1), 10**12)


@lru_cache(None)
def exp_upper(x):
    # The thirteenth derivative on [-1, 1] is at most e < 3.
    check(abs(x) <= 1)
    p = sum(x**j / factorial(j) for j in range(13))
    return up(p + 3 * abs(x) ** 13 / factorial(13))


@lru_cache(None)
def log_mean_exp_upper(entries):
    # P_27(y) - log(1+y) has derivative y**27/(1+y) and minimum 0.
    y = sum(map(exp_upper, entries)) / len(entries) - 1
    check(y > -1)
    return up(sum((-1) ** (j + 1) * y**j / j for j in range(1, 28)))


def minimum(v00, v01, v10, v11):
    # Row/column 0 is A, present with probability t.
    a = v00 - v01 - v10 + v11
    b = v01 + v10 - 2 * v11
    if a > 0 and 0 < -b < 2 * a:
        return v11 - b * b / (4 * a)
    return min(v00, v11)


def verify(name, a, ternary, threshold, globals_, cuts):
    counts = (a, 5 - a)
    tau = tuple(map(micro, globals_[:3]))
    bonus, skew = map(micro, globals_[3:])
    check(bonus >= 0 and (ternary or bonus == 0))
    check(not ternary or a == 2)
    mins = []
    for k in (1, 2):
        for small_a in range(min(k, a) + 1):
            plus = (small_a, k - small_a)
            sides = (plus, tuple(x - y for x, y in zip(counts, plus)))
            fa, fb, h = cuts.get(plus, (0, 0, {}))
            check(not ternary or fa == 0)
            for d in (0, 1):  # side of both survivors
                for z in (0, 1):  # label of loss
                    if sides[1 - d][z] == 0:
                        continue

                    def entry(y, w):
                        kind = y + z
                        ts = [tau[kind]] * a + [Q(0)] * (5 - a)
                        if kind == 1:
                            ts[0] += bonus
                        value = (tau[kind] if w == 0 else 0) - log_mean_exp_upper(tuple(ts))
                        if kind == 1 and y == w == 0:
                            value += bonus / sides[d][0]  # collision lower bound
                        value += skew * (z - y)
                        if y == z:
                            value += (1 - 2 * d) * micro((fa, fb)[y])
                        u, v = (y, z) if d == 0 else (z, y)
                        tilt = micro(h.get(f"{u}{v}{w}", 0))
                        check(not (ternary and w == 0) or tilt == 0)
                        norm = (tilt,) * sides[0][w] + (Q(0),) * sides[1][w]
                        return value + (1 - d) * tilt - log_mean_exp_upper(norm)

                    if all(sides[d]):
                        val = minimum(*(entry(y, w) for y in (0, 1) for w in (0, 1)))
                    else:
                        single = int(sides[d][0] == 0)
                        val = entry(single, single)
                    mins.append((val, plus, d, z))
    val, cut, d, z = min(mins)
    print(
        name,
        "cases",
        len(mins),
        "limiting cut",
        cut,
        "d z",
        d,
        z,
        "lower bound in 1e-9 nats",
        val * 10**9 // 1,
    )
    check(val >= micro(threshold))


if __name__ == "__main__":
    for name, args in DATA.items():
        verify(name, *args)
