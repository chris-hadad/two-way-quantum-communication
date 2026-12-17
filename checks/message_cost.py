"""Shared likelihood information bound. Run python3 -BS message_cost.py."""

from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from signed_tail import engine, contrast, Q
from opposite_chains import MEANS
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
HERE = Path(__file__).resolve().parent
H = 10**9
RATE = F(781, 10**6)
XCAP = tuple(MEANS[i][2] for i in range(7, 25))


def ceil(a, b):
    return -(-a // b)


def upward(x):
    return ceil(x.numerator, x.denominator)


def exp_bound(y):
    k = min(3 * Q, max(-3 * Q, ceil(y, 4)))
    assert y <= 12 * Q
    x = engine.exp_bounds(k)[1]
    return ceil(x**4, Q**3)


def scalar(t, e, coef):
    assert 8 <= t <= 17 and 50 <= e <= 90 and max(map(abs, coef)) < H
    engine.Q, engine.H, engine.COEF = Q, H, coef
    engine.exp_bounds.cache_clear()
    engine.cosines.cache_clear()
    engine.check_identity()
    floor = 10000
    roots = engine.positive(floor=floor)
    a = 100 * t - e
    aux = ceil(sum(abs(w) * j * j for j, w in enumerate(coef)), 4 * H) + 2 * t

    def power(z):
        return ceil((100 * t - 50) * z - a * (engine.exp_bounds(z)[0] - Q), 100)

    def bound(z):
        assert z % 2 == 0
        v = sum(
            h * row[int(h < 0)] for h, row in zip(coef, engine.cosines(abs(z) // 2))
        )
        ans = v - H * exp_bound(power(z))
        assert ans >= 0, (t, e, z / Q, ans / (Q * H))
        return ans

    for z in (-3 * Q, 3 * Q):
        assert power(z) < -12 * Q and H * exp_bound(power(z)) < floor * Q
        p, q = engine.exp_bounds(z)
        assert a * q < (100 * t - 50) * Q if z < 0 else a * p > (100 * t - 50) * Q
    stack = [(-3 * Q, 3 * Q, bound(-3 * Q), bound(3 * Q))]
    count = 0
    while stack:
        x, y, b, c = stack.pop()
        if 8 * min(b, c) * Q >= H * aux * (y - x) ** 2:
            count += 1
            continue
        assert y - x > Q // (1 << 20)
        z = (x + y) // 2
        v = bound(z)
        stack.extend([(x, z, b, v), (z, y, v, c)])
    print("Bernstein and scalar", roots, count, flush=True)


def log_bounds(x):
    x = F(x)
    assert 0 < x
    z = (x - 1) / (x + 1)
    assert abs(z) < F(9, 10)
    M = 60
    a = 2 * sum(z**i / i for i in range(1, 2 * M, 2))
    err = 2 * abs(z) ** (2 * M + 1) / ((2 * M + 1) * (1 - z * z))
    return a - err, a + err


def rate(n, t, e, m, cost):
    b = F(cost, 1000) * F(99494, 100000) ** (n - m)
    # Maximum of exp(t*z-a*(e^z-1)) using exp(z)>=1+z+z^2/2 on z>=0.
    x = F(e, 100) ** 2 / (2 * (t - F(e, 100)))
    top = F(1, 1 - x)
    base = -t * n * RATE - log_bounds(b)[1]
    if n <= 24:
        p = 1 - n * RATE / F(3, 80)
        q = F(XCAP[n - 7], 10**6) * top / b
        if q < p:
            base += (
                p * log_bounds(p / q)[0] + (1 - p) * log_bounds((1 - p) / (1 - q))[0]
            )
    assert base > 0
    return int(10**6 * base / log_bounds(2)[1])


def adverse(m, coef):
    # The scalar check has configured the same cosine and exponential series.
    if m == 28:
        # Removing the last .0002 of the constant term would miss the
        # certified floor at base angle 3022/1024.
        c = engine.cosines(3022 * Q // 1024)
        val = sum(h * cs[int(h >= 0)] for h, cs in zip(coef, c)) - 200000 * Q
        assert val < 3000 * Q
    if m != 11:
        return

    def adverse_entry(z):
        low, high = engine.exp_bounds(z)
        a, b = F(low, Q), F(high, Q)
        ang = []
        for cs in engine.cosines(z):
            r = 1 - 2 * a * (1 - F(cs[0], Q)) / (1 + a) ** 2
            ang.append(F(isqrt(int(Q * Q * r)), Q))
        prices = []
        for d in (1, 6):
            u = (b * b + d) / (3 + 2 * d)
            q = 10 * (u if u <= 1 else (1 + u) ** 2 / 4) / (1 + a) ** 2
            prices.append(F(1 + isqrt(int(Q * Q * q)), Q))
        return ang, prices

    x, p = adverse_entry(Q // 64)
    y, q = adverse_entry(55 * Q // 64)
    lhs = sum(F(abs(c), H) * u**3 * v**8 for c, u, v in zip(coef, x, y))
    rhs = sum(F(c, 1000) * u**3 * v**8 for c, u, v in zip((106, 433), p, q))
    assert lhs > F(332, 1000) > F(327, 1000) > rhs
    print("Former path allowance fails at multiplicities 3 and 8")


def main():
    rows = json.loads((HERE / "information_scores.json").read_text())
    rho = F(99494, 100000)
    assert 10 * rho**2 > 5 and (10 * rho**2 - 5) ** 2 > 24
    assert F(5, 2) ** 6 < 3**5 * (1 + 6 * RATE + 18 * RATE**2)
    assert F(14, 10) ** 2 / (2 * F(71, 10)) < F(1, 2)
    targets = {
        7: 1045,
        9: 1041,
        11: 1046,
        14: 1107,
        18: 1207,
        24: 1449,
        28: 1595,
        32: 1663,
    }
    assert [n for m, last, *_ in rows for n in range(m, last + 1)] == list(range(7, 35))
    for m, last, t, e, f, g, h in rows:
        info = [rate(n, t, e, m, f + g) for n in range(m, last + 1)]
        assert min(info) > 1000 * targets[m]
        print(
            "Prefix",
            m,
            "through",
            last,
            "information millionths of a bit",
            info,
            flush=True,
        )
        scalar(t, e, tuple(h))
        adverse(m, tuple(h))
        contrast(m, f * 10**6, g * 10**6, tuple(h))


if __name__ == "__main__":
    main()
