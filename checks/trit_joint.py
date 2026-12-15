"""Orientation multiplier certificates for a joint report on disjoint trits."""


from fractions import Fraction as F
from math import prod

from trit_boxes import data, np, log_lower, SCALE

ETA = F(788, 10**6)
UNIT = 10**11


def budgets(k, h, d):
    if k >= 4:
        return F(4, 5) ** k * F(126, 125) / 2, F(1), F(1)
    if (h, d) == (1, 2):
        return F(256977, 10**6), F(399, 400), F(10054, 10000)
    if h <= 1:
        return F(25663, 10**5), F(399, 400), F(1)
    return F(25613, 10**5), F(399, 400), F(40001, 40000)


def requirements(k, h, lam, ratio):
    """Exact upper thresholds on the two required geometric means."""
    x = k * ETA
    assert 0 < x < 1
    # For degree >=4, the ratio of consecutive terms is <= x/5.
    exp_hi = 1 + x + x * x / 2 + x**3 / 6 + x**4 / (24 * (1 - x / 5))
    base = np.exp(float(x)) * float(lam * ratio) ** (-(2 ** (-h)))
    bounds = []
    for factor in (1, ratio, ratio):
        g = int(UNIT * base * float(factor)) + 2
        assert F(g, UNIT) ** (2**h) * lam * ratio > (exp_hi * factor) ** (2**h)
        bounds.append(g)
    return bounds


def propose(k, bounds, budget, t, boxes, steps=2200):
    """All floating calculations merely propose rational multipliers."""
    budget = np.array(budget, dtype=float)
    targets = np.array(bounds, dtype=float) * (1 + 1e-9) / UNIT
    masks = np.eye(3)[t]
    cnt = masks.sum(0)
    Q = np.ones((len(boxes), 3))
    answer = np.zeros(boxes.shape[:2])
    active = np.arange(len(boxes))
    for j in range(steps):
        u = boxes[active]
        v = np.einsum("bsi,bi->bs", u, Q[active])
        gm = np.exp(np.einsum("bs,si->bi", np.log(v), masks) / np.maximum(1, cnt))
        g = (gm * targets)[:, t] / v
        answer[active] = g
        cv = np.einsum("bs,bsi->bi", g, u) / (5**k * budget)
        todo = cv.max(1) > 1 - 1e-8
        active = active[todo]
        if not len(active):
            break
        Q[active] *= cv[todo]
        Q[active] = np.maximum(Q[active] / Q[active].max(1, keepdims=True), 1e-40)
    return np.rint(answer * UNIT).astype(np.int64).tolist()


def check(k, h, d):
    t, boxes = data(k, h, d)
    f, lam, ratio = budgets(k, h, d)
    assert 0 < f < F(1, 2) and lam > 0 and ratio > 0
    budget = [1 - 2 * f, f / lam, f / lam]
    bounds = requirements(k, h, lam, ratio)
    proposals = propose(k, bounds, budget, t, boxes)
    weights = [UNIT * 5**k * b for b in budget]
    fibers = [[i for i, u in enumerate(t.tolist()) if u == j] for j in range(3)]
    assert sum(map(len, fibers)) == 2**k
    assert len(fibers[1]) + len(fibers[2]) == 2 ** (k - h)
    assert len(proposals) == len(boxes)
    for ix, (rows, proposal) in enumerate(zip(boxes.tolist(), proposals)):
        assert min(proposal) > 0 and len(proposal) == len(rows) == 2**k
        for j in range(3):
            mass = sum(row[j] * v for row, v in zip(rows, proposal))
            assert mass < weights[j], (k, h, d, ix, j, "mass")
            assert prod(proposal[i] for i in fibers[j]) >= bounds[j] ** len(fibers[j]), (
                k,
                h,
                d,
                ix,
                j,
                "geometric",
            )
    return len(proposals)


def lo(x):
    return F(log_lower(x.numerator, x.denominator), SCALE)


def analytic():
    tau = F(23, 20)
    a, b, c = F(53, 50), F(43, 40), F(83, 80)
    assert a == 1 + (tau - 1) * F(2, 5)
    assert b == 1 + (tau - 1) / 2
    assert c == 1 + (tau - 1) / 4
    for k, j, eps in ((6, 2, 0), (7, 2, F(1, 32)), (7, 6, F(13, 64))):
        norm = a**j + F(4, 5) ** k * (b**j - c**j)
        lower = (j - eps) * lo(tau) / 2 + lo(1 / norm)
        assert lower > ETA * k
        print("moment bound", k, j, eps, "at least", lower)
    beta = lo(tau) / 2 + lo(1 / a)
    assert beta > F(116, 10000)
    penalty = F(4, 5) ** 8 * (b - c) / a
    assert F(4, 5) * b / a < 1
    assert penalty * b / a < F(61, 10000)
    assert penalty * (b / a) ** 6 < F(65, 10000)
    assert F(55, 10000) / 4 > ETA
    assert -F(13, 128) * lo(1 / tau) < F(143, 10000)
    assert F(51, 10000) * 7 - F(143, 10000) > 8 * ETA
    assert -lo(F(2, 5)) - ETA < F(5, 6) * lo(3)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    analytic()
    for k in (3, 4, 5, 6):
        total = 0
        for h in range(k + 1):
            if k == 6 and h < 4:
                continue
            for d in range(k - h + 1):
                total += check(k, h, d)
        assert total == {3: 969, 4: 4845, 5: 20349, 6: 11550}[k], (k, total)
        print("k", k, "certified types", total)
