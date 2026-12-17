"""An obstruction to all separately concave crossing prices on full splits.

Run python3 -BS split_prices.py. Only the certificate file beside this
program is needed. All comparisons are exact. See the proof for why
the five finite witnesses cover every length from five onward.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import json
from math import comb, prod
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions.")

RATIO = F(5, 2)
EXCESS = F(18, 10**6)
INPUT = Path(__file__).with_name("split_prices.json")
COUNTS = {
    5: (10, 1, 555),
    6: (9, 1, 254),
    7: (10, 1, 443),
    8: (11, 1, 771),
    9: (13, 2, 1292),
}


@lru_cache(None)
def logarithm(m):
    """Enclose ln m. Reduce the argument to [1,2] before summing."""
    assert isinstance(m, int) and m >= 1
    k = (m - 1).bit_length() - 1 if m > 1 else 0
    v = F(m, 2**k)
    z = (v - 1) / (v + 1)
    assert 0 <= z <= F(1, 3)
    lo = 2 * sum(z**i / i for i in range(1, 34, 2))
    hi = lo + 2 * z**35 / (35 * (1 - z * z))
    if k:
        a, b = logarithm(2)
        lo, hi = lo + k * a, hi + k * b
    return lo, hi


def supports(n, code):
    """Count row and column degrees at every occupied cell in every split."""
    counts = [Counter() for _ in range(n + 1)]
    if n == 5:
        assert len(set(code)) == len(code) and all(0 <= x < 4**n for x in code)
        m = len(code)
        for k in range(n + 1):
            for axes in combinations(range(n), k):
                mask = sum(3 << (2 * i) for i in axes)
                rows = Counter(x & mask for x in code)
                cols = Counter(x & ~mask for x in code)
                counts[k].update((rows[x & mask], cols[x & ~mask]) for x in code)
    else:
        # Each component of length > 1 satisfies one modular sum constraint.
        assert sum(b for b, _ in code) == n
        assert all(1 <= b <= n and 1 <= h <= 4 for b, h in code)

        def size(t, b, h):
            return h ** (t if b == 1 else max(t - 1, 0))

        m = prod(size(b, b, h) for b, h in code)
        for row_sizes in product(*(range(b + 1) for b, _ in code)):
            r = c = 1
            ways = m
            for k, (b, h) in zip(row_sizes, code):
                r *= size(b - k, b, h)
                c *= size(k, b, h)
                ways *= comb(b, k)
            counts[sum(row_sizes)][r, c] += ways
    assert m > 0
    for k, table in enumerate(counts):
        assert sum(table.values()) == m * comb(n, k)
        assert all(1 <= r <= 4 ** (n - k) and 1 <= c <= 4**k for r, c in table)
    return m, counts


def interior(total):
    """Express the needed chord value at a positive noninteger argument."""
    i = total.numerator // total.denominator
    assert 1 <= i < total < i + 1
    return [(i, i + 1 - total), (i + 1, total - i)]


def positive_tables(record, residual, hits):
    n = record["size"]
    weight = F(0)
    score = F(0)
    for code, num, den in record["leaves"]:
        assert num > 0 and den > 0
        p = F(num, den)
        m, cells = supports(n, code)
        score += p * logarithm(m)[0]
        weight += p
        for k in range(n + 1):
            unit = p / (m * comb(n, k))
            hits[k] += unit * sum(r * w for (r, _), w in cells[k].items())
            if k in residual:
                missing = m * m * comb(n, k)
                for (r, c), w in cells[k].items():
                    residual[k][r, c] -= unit * w
                    missing -= r * c * w
                assert missing >= 0
                residual[k][0, 0] -= unit * missing
    assert weight == 1
    return score


def null_tables(record, residual, hits):
    n = record["size"]
    for j, num, den in record["null"]:
        assert 0 <= j < n and num > 0 and den > 0
        p = F(num, den)
        for k in range(n + 1):
            unit = p / comb(n, k)
            hits[k] += unit * comb(j, k)
            if k in residual:
                for inside in range(k + 1):
                    ways = comb(j, inside) * comb(n - j, k - inside)
                    # First argument checks the column, second checks the row.
                    residual[k][int(j - inside == n - k), int(inside == k)] -= (
                        unit * ways
                    )


def subtract_slopes(record, residual):
    n = record["size"]
    for k, flip, fixed, lo, m, hi, num, den in record["slopes"]:
        assert k in residual and flip in (0, 1) and num > 0 and den > 0
        bound = 4 ** (k if flip else n - k)
        assert 0 <= fixed <= 4**n // bound and 1 <= lo < m <= bound
        assert hi == 0 or m < hi <= bound

        def key(i):
            return (fixed, i) if flip else (i, fixed)

        p = F(num, den)
        h = residual[k]
        h[key(m)] -= p / (m - lo)
        h[key(lo)] += p / (m - lo)
        if hi:
            h[key(hi)] += p / (hi - m)
            h[key(m)] -= p / (hi - m)
        else:
            h[key(0)] += p


def verify(record):
    n = record["size"]
    counts = tuple(len(record[key]) for key in ("leaves", "null", "slopes"))
    assert counts == COUNTS[n]
    residual = {}
    for k in range(1, n // 2 + 1):
        residual[k] = Counter(
            {
                (r, c): u * v
                for r, u in interior(RATIO ** (n - k))
                for c, v in interior(RATIO**k)
            }
        )
    hits = [F(0)] * (n + 1)
    score = positive_tables(record, residual, hits)
    null_tables(record, residual, hits)
    assert hits == [RATIO ** (n - k) for k in range(n + 1)]
    subtract_slopes(record, residual)
    assert all(not any(row.values()) for row in residual.values())
    gap = score - F(5 * n, 6) * logarithm(3)[1]
    assert gap > n * EXCESS
    return counts, int(score * 10**12), int(gap * 10**12)


def controls(records):
    """Both a physical perturbation and two price perturbations must fail."""
    from copy import deepcopy

    for case in range(3):
        rec = deepcopy(records[0])
        if case == 0:
            rec["leaves"][0][0][0] = 1023
        elif case == 1:
            rec["slopes"][0][-2] += 1
        else:
            rec["null"][0][0] -= 1
        try:
            verify(rec)
        except AssertionError:
            continue
        raise AssertionError("A changed witness passed.")
    print(
        "Rejected a changed support, a unit numerator error and a false null pattern."
    )


if __name__ == "__main__":
    data = json.loads(INPUT.read_bytes())
    assert [row["size"] for row in data] == list(range(5, 10))
    for row in data:
        print(row["size"], *verify(row))
    controls(data)
    print("Every split and subset moment passed at all five base lengths.")
