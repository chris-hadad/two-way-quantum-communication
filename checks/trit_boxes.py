"""Count the survivor boxes and supply integer logs for trit_joint.py."""

from functools import lru_cache
from itertools import combinations_with_replacement as multisets
from itertools import product
from math import comb
import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np  # noqa: E402 (thread caps precede the numerical import)


def local_options(a, b):
    rest = [0, 1, 1, -1, -1]
    rest.remove(a)
    rest.remove(b)
    opts = set()
    for mask in range(8):
        sides = [[a], [b]]
        for i, u in enumerate(rest):
            sides[(mask >> i) & 1].append(u)
        if a == b and 0 not in sides[0]:
            continue
        opts.add(tuple((len(side), sum(map(abs, side)), sum(side)) for side in sides))
    return sorted(opts)


OPTIONS = [local_options(a, b) for a, b in ((0, 1), (1, -1), (1, 1))]


def data(k, h, d):
    types = h, d, k - h - d
    rows = list(product(*(multisets(opts, n) for n, opts in zip(types, OPTIONS))))
    cuts = np.array([sum(row, ()) for row in rows], dtype=np.int64)
    ori = np.array(list(product((0, 1), repeat=k)))
    labels = np.array([[0, 1]] * h + [[1, -1]] * d + [[1, 1]] * (k - h - d))
    t = labels[np.arange(k), ori].prod(axis=1) % 3
    m = np.ones((len(rows), len(ori), 3), dtype=np.int64)
    for i in range(k):
        m *= cuts[:, i, ori[:, i], :]
    v, n, z = m.transpose(2, 0, 1)
    boxes = np.stack((v - n, (n + z) // 2, (n - z) // 2), axis=2)
    return t, boxes


SCALE = 10**12


def log_unit_lower(n, d):
    """Lower bound for SCALE * ln(n/d) for 1 <= n/d <= 2."""
    assert d <= n <= 2 * d
    p, q = n - d, n + d
    a, b = p, q
    result = 0
    for i in range(1, 28, 2):
        result += (2 * SCALE * a) // (i * b)
        a *= p * p
        b *= q * q
    return result


LN2_LO = log_unit_lower(2, 1)
# Fourteen floors lose <14. The tail at z=1/3 is bounded by
# 2 SCALE / (29 * 3**29 * (1 - 1/9)) < 1.
assert 18 * SCALE < 8 * 29 * 3**29
LN2_HI = LN2_LO + 15


@lru_cache(maxsize=100000)
def log_lower(n, d):
    assert n > 0 and d > 0
    power = 0
    while n >= 2 * d:
        power += 1
        d *= 2
    while n < d:
        power -= 1
        n *= 2
    return log_unit_lower(n, d) + power * (LN2_LO if power >= 0 else LN2_HI)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    assert list(map(len, OPTIONS)) == [6, 8, 3]
    for k in (3, 4, 5, 6):
        count = 0
        for h in range(4 if k == 6 else 0, k + 1):
            for d in range(k - h + 1):
                t, boxes = data(k, h, d)
                assert min(t) >= 0 and max(t) <= 2
                assert np.all(boxes >= 0) and np.all(boxes[:, np.arange(len(t)), t] > 0)
                assert np.all(boxes.sum(axis=1) == [5**k-4**k, 4**k//2, 4**k//2])
                count += len(boxes)
        assert count == (11550 if k == 6 else comb(k + 16, k))
        print("product boxes", k, count)
