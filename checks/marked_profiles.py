"""Check information costs and orientation tails on the rational replies."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from marks import (
    A,
    C,
    CUTS,
    EARLY,
    EVENT,
    MARKS,
    ORDER,
    P,
    X,
    add,
    lg,
    outward,
)


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def difference(x, y):
    return x[0] - y[1], x[1] - y[0]


def entropy(joint, total):
    rows = Counter()
    for (key, _), w in joint.items():
        rows[key] += w
    assert sum(rows.values()) == total
    lo = hi = 0
    for (key, _), w in joint.items():
        low, high = lg(rows[key], w)
        lo += w * low
        hi += w * high
    return F(lo, P * total), F(hi, P * total)


def tails(records, total, fine):
    # At a fixed cut representative and sign, or a fixed sign for fine.
    zero = small = counted = 0
    for order in ORDER:
        for i, k in enumerate(order):
            rows = defaultdict(lambda: [0, 0])
            for a, d, w in records:
                key = (
                    a if fine else tuple(a[j] for j in order[i + 1 :]),
                    tuple(d[j] for j in order[:i]),
                )
                rows[key][d[k]] += w
            for left, right in rows.values():
                t = left + right
                m = min(left, right)
                zero += t * (m == 0)
                small += t * (50 * m < (8 if fine else 19) * t)
                counted += t
    assert counted == 18 * total
    return F(zero, counted), F(small, counted)


def diagnose(p, kernels, norm):
    hx, hs, hsa, hxs, hxas, hxes, hsum, hall = [Counter() for _ in range(8)]
    fine = (F(0), F(0))
    den = 48 * sum(p.values())
    for s in EARLY:
        records = []
        for a, v in p.items():
            for x, e, pair in EVENT[a]:
                w = v * pair[s]
                if w:
                    hx[None, x] += w
                    hs[None, s] += w
                    hsa[a, s] += w
                    hxs[s, x] += w
                    hxas[(a, s), x] += w
                    hxes[(e, s), x] += w
                    hsum[(e, sum(MARKS[x])), x] += w
                    hall[(e, MARKS[x]), x] += w
                    bits = tuple(int(i > j) for i, j in zip(X[x], X[e]))
                    records.append((A[a], bits, w))
        total = sum(w for _, _, w in records)
        fine = add(fine, tuple(v * F(total, den) for v in tails(records, total, True)))
    hx, hs, hsa, hxs, hxas, hxes, hsum, hall = (
        entropy(h, den) for h in (hx, hs, hsa, hxs, hxas, hxes, hsum, hall)
    )
    site = difference(tuple(F(3 * v, P) for v in lg(5)), hx)
    first = add(site, difference(hs, hsa))

    hxr, hdr, y = [Counter() for _ in range(3)]
    coarse = (F(0), F(0))
    for s, kernel in enumerate(kernels):
        for c, weights in kernel.items():
            records = []
            for a, v in weights.items():
                for x, e, pair in EVENT[a]:
                    w = v * pair[s]
                    if w:
                        side = tuple(int(j in CUTS[i]) for i, j in zip(C[c], X[e]))
                        hxr[(s, c), x] += w
                        hdr[(s, c), side] += w
                        y[(s, c, e), x] += w
                        records.append((A[a], side, w))
            total = sum(w for _, _, w in records)
            coarse = add(
                coarse,
                tuple(v * F(total, 48 * norm) for v in tails(records, total, False)),
            )
    hxr, hdr, y = (entropy(h, 48 * norm) for h in (hxr, hdr, y))
    information = (
        first,
        difference(hxs, hxr),
        difference(hdr, hxas),
        difference(difference(hxr, hdr), y),
    )
    budget = tuple(F(3 * v, P) for v in lg(5, 2))
    residual = difference(budget, y)
    for q in information:
        residual = difference(residual, q)
    assert residual[0] <= 0 <= residual[1] and residual[1] - residual[0] < F(1, 10**18)
    for label, interval in zip(
        [
            "site plus I(A;S)",
            "I(X;R|S)",
            "I(A;D|S,R)",
            "I(X;E|S,R,D)",
            "H(X|A,S)",
            "H(X|E,S)",
            "read sum",
            "read W,U,V",
            "yield",
        ],
        (*information, hxas, hxes, hsum, hall, y),
    ):
        print(label, *outward(*interval, 8))
    for label, probs in [("fine", fine), ("coarse", coarse)]:
        print(label, [outward(z, z, 8) for z in probs])
    assert hsum[1] < y[0] and hall[1] < y[0]
    assert hxas[0] > F(1, 4) and fine[1] > F(1, 1000) and coarse[1] > F(1, 1000)
    return first, difference(budget, tuple(F(5 * v, 2 * P) for v in lg(3)))
