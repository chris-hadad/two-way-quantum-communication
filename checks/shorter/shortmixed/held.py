"""Allow a separate fixed choice of bits at every candidate, with one common W."""

from fractions import Fraction as F
from math import comb, prod
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
c = run_path(str(HERE / "core.py"))
s = c["s"]


def evaluate(engine, z, f, g, hold, W):
    dims = c["dims"](z)
    n = sum(dims)
    stride = [prod(v + 1 for v in dims[:i]) for i in range(len(z))]
    assert len(hold) == 4 and len(W) == prod(v + 1 for v in dims)
    paid = None
    cost = 0
    for label, mask in enumerate(hold):
        assert 0 <= mask < 1 << len(z)

        def single(i):
            return label >= 2 and bool(z[i][0] & (2 << label))

        free = sorted([i for i in range(len(z)) if not (mask >> i) & 1], key=single)
        fixed = [i for i in range(len(z)) if (mask >> i) & 1]
        current = [dims[i] for i in free]
        m = sum(dims[i] for i in free if single(i))
        assert free and (not m or m == current[-1])
        total = 0
        for digits in c["states"]([dims[i] for i in fixed]):
            point = [0] * len(z)
            weight = 1
            shift = F(1)
            for i, a in zip(fixed, digits, strict=True):
                point[i] = a
                weight *= comb(dims[i], a)
                shift *= (
                    F(2, 5) ** dims[i] * 4**a
                    if single(i)
                    else F(4, 5) ** dims[i] * F(3, 2) ** a
                )
            fees = []
            for y in c["states"](current):
                for i, a in zip(free, y, strict=True):
                    point[i] = a
                index = sum(
                    k * (d - a if (2 * code >> label) & 1 else a)
                    for (code, d), a, k in zip(z, point, stride, strict=True)
                )
                fees.append(W[index])
            engine.start(sum(current), m, f, g, shift)
            val, p = engine.order(current, fees)
            cost += weight * val
            total += weight * p
        if paid is None:
            paid = total
        assert paid == total
    return 1000000 * f - 781000 * n - (-(-(cost + paid) * 10 // 2**n))
