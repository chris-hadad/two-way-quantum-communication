"""First reports at eight blocks. See damping/word-lists.md."""

from fractions import Fraction as Q
from math import comb, exp, factorial

import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Enable assertions and use no arguments")

A, B = Q(".9"), Q(".1")
X = tuple(map(Q, ("0", ".06", ".1", ".15", ".195")))
TRIPLE, QUARTET = Q(".589"), Q(".94")
T = 15
CUTOFF = tuple(map(Q, ("0", "1", "1", "1", "1.3", "1.7", "2.1", "2.4", "2.87")))


def require(ok):
    if not ok:
        raise AssertionError("certificate inequality failed")


def exp_bounds(x):
    # A rational enclosure from Taylor's theorem, since e^xi < 3 on [-1,1].
    require(isinstance(x, (Q, int)) and abs(x) <= 2)
    if abs(x) > 1:
        lower, upper = exp_bounds(Q(x) / 2)
        require(lower > 0)
        return lower**2, upper**2
    poly = Q(1)
    for k in range(14, 0, -1):
        poly = 1 + x * poly / k
    margin = 3 * abs(Q(x)) ** 15 / factorial(15)
    return poly - margin, poly + margin


def score_check():
    # For each mixture, E exp(-F/15) <= exp(-target/15).
    for k in range(1, 9):
        c = CUTOFF[k]
        d = sum(comb(k, j) * max(0, c - j) for j in range(k + 1)) / 2**k
        upper = [exp_bounds((max(0, c - j) / d - 1) / T)[1] for j in range(k + 1)]
        for n3 in range(k + 1):
            pmf = [Q(1)]
            for p in [Q(3, 5)] * n3 + [Q(4, 5)] * (k - n3):
                pmf = [u * (1 - p) + v * p for u, v in zip(pmf + [0], [0] + pmf)]
            target = (TRIPLE * n3 + QUARTET * (k - n3)) / 8
            require(sum(pmf) == 1)
            require(sum(w * v for w, v in zip(pmf, upper)) < exp_bounds(-target / T)[0])
    print("All 44 nonempty mixtures certified. Empty selection gives zero.")


def polygon(x, heights):
    for i, right in enumerate(X[1:]):
        if x <= right:
            return heights[i] + (x - X[i]) * (heights[i + 1] - heights[i]) / (
                right - X[i]
            )
    return heights[-1]


def tangent_guess(p, target):
    # Floating point locates candidate rational witnesses only.
    v = float(p) * exp(float(target))
    low, high = 0.0, 2.0
    for _ in range(31):
        a = (low + high) / 2
        s = 0.9 * a + 0.1
        if s * exp(0.9 * a / s) >= v:
            high = a
        else:
            low = a
    return Q(int(high * 10**8) + 1, 10**8)


def slope_ok(a, p, target):
    # H'(a)-ln(p) >= target, H(v)=v ln(.9v+.1).
    s = A * a + B
    return s >= p * exp_bounds(target - A * a / s)[1]


def intercept(a):
    return A * a * a / (A * a + B)


def scalar_check(alpha, loss, heights):
    # For p<=.03 the second tangent pays -ln(1-p)>=p over its value at p=0.
    start = Q(".03")
    b = Q(1) if alpha == A else Q(".96968838")
    require(intercept(b) <= alpha)
    require(slope_ok(0, start, alpha - loss + start))
    require(slope_ok(b, Q(1), alpha - loss))
    slopes = [
        (h1 - h0) / (x1 - x0) for x0, x1, h0, h1 in zip(X, X[1:], heights, heights[1:])
    ]
    require(
        1 >= slopes[0] and slopes == sorted(slopes, reverse=True) and slopes[-1] >= 0
    )
    # The infimum over conditional endpoint masses increases with p.
    # Thus price at left >= polygon at right - loss is sufficient.
    for i in range(300, 1950):
        left, right = Q(i, 10000), Q(i + 1, 10000)
        target = alpha + polygon(right, heights) - loss
        a = tangent_guess(left, target)
        b = tangent_guess(1 - left, target)
        require(a >= 0 and b >= 0 and intercept(a) + intercept(b) <= alpha)
        require(slope_ok(a, left, target) and slope_ok(b, 1 - left, target))
    print("  scalar endpoints, 1650 closed intervals and plateau certified")


def simplex_check(heights):
    # R = p3+p4+p5. By monotonicity stop at R=.2.
    # On each segment the lower bound is a convex quadratic.
    scale = 8 * T * heights[-1]
    for count, weight in [(1, TRIPLE), (2, QUARTET), (3, QUARTET)]:
        candidates = []
        for left, right in zip(X, X[1:] + (Q(1),)):
            low, high = left * count, min(Q(".2"), right * count)
            if low > high:
                continue
            slope = (
                weight
                * (polygon(right, heights) - polygon(left, heights))
                / ((right - left) * count)
            )
            r = max(low, min(high, Q(".2") - slope / scale))
            candidates.append(
                weight * polygon(r / count, heights) + scale / 2 * (Q(".2") - r) ** 2
            )
        require(min(candidates) >= TRIPLE * heights[-1])
        print("  tail vertex", count, "minimum", min(candidates))


def proves(heights, loss, support, gap):
    target = TRIPLE * heights[-1] - loss
    bound = target - (1 + T * heights[-1]) * Q(gap)
    lower, upper = exp_bounds(bound)
    value = A + B * support / Q(5, 2) ** 8
    require(value < lower or value > upper)
    return value < lower


def run(alpha, loss, heights):
    alpha, loss = Q(alpha), Q(loss)
    heights = (Q(0), *map(Q, heights))
    print("Dual coefficient", alpha, "loss", loss)
    scalar_check(alpha, loss, heights)
    simplex_check(heights)
    print(
        "  n coefficient",
        8 * T * heights[-1],
        "right side",
        TRIPLE * heights[-1] - loss,
    )
    if alpha == A:
        require(TRIPLE * heights[-1] > Q(".049299"))
        require(proves(heights, loss, 2067, ".0064"))
        require(not proves(heights, loss, 2068, ".0064"))
        require(proves(heights, loss, 2072, ".006266"))
        print("  n=8 verifies .0064 at 2067, .006266 at 2072")
    else:
        require(proves(heights, loss, 2076, ".0064"))
        require(not proves(heights, loss, 2077, ".0064"))
        require(proves(heights, loss, 2072, ".006515"))
        require(proves(heights, loss, 2081, ".006248"))
        require(not proves(heights, loss, 2082, ".006248"))
        require(TRIPLE * heights[-1] - loss == Q(".0500662"))
        print("  n=8 requires mean above 2076 at .0064 and 2081 at .006248")


def perturb():
    size = Q(5, 2) ** 8
    tail = 1 + 256 * 4000 * B / A
    low = exp_bounds(Q(".0492993") - (1 + Q("1.2555")) * Q(".00699"))[0]
    require(tail < (low / (A + B * 2000 / size)) ** 4000)
    require(exp_bounds(Q(".006244") * 6 / 8)[0] > Q(15625, 15552))

    # List Fano, H(eps)+(1-eps)log K+eps log(N-K), and the tie yield.
    def log_interval(x):
        n, y = 0, Q(x)
        while y >= 2:
            n += 1
            y /= 2

        def approx(u):
            require(1 <= u <= 2)
            z = (u - 1) / (u + 1)
            require(2 * z**41 / (41 * (1 - z * z)) < Q(1, 10**19))
            return 2 * sum(z**j / j for j in range(1, 41, 2))

        a = approx(y) + n * approx(Q(2))
        return a, a + (1 + n) * Q(1, 10**19)

    for i in (0, 1):
        e = Q(1, 4000)
        ordinary = (1 - e) * log_interval(2000 / (1 - e))[i] + e * log_interval(
            (5**8 - 2000) / e
        )[i]
        require(Q("7.60454") < ordinary < Q("7.604545"))
        require(Q("7.32408") < Q(20, 3) * log_interval(3)[i] < Q("7.324085"))
    print(
        "List of 2000 with error 1/4000, gap above .00699. Fano 7.60454, target 7.32408."
    )


if __name__ == "__main__":
    score_check()
    perturb()
    run(".9", "0", (".055", ".07", ".079", ".0837"))
    run(".87", ".00047", (".056", ".0715", ".0809", ".0858"))
