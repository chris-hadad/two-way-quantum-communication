"""Check every price at both exterior intervals, independently of the C++ runs."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
import hashlib
import lzma
from pathlib import Path
import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Use python3 -IBS exterior.py")
here = Path(__file__).resolve().parent
tree = here / "family.tree.xz"
packed = tree.read_bytes()
assert (
    hashlib.sha256(packed).hexdigest()
    == "07eb3133794c35fd95f7db7829147a16864e59dbac59bfaf046a677fd52d474f"
)
data = lzma.decompress(packed)
assert (
    hashlib.sha256(data).hexdigest()
    == "955e44ca9f1596179352b57cb782b50d585e5892e74e934d02bbd98cf3b20e43"
)
rows = iter(data.decode("ascii").splitlines())
den = 60 << 36
initial = [(den // n, den // 5 if n == 5 else 0) for n in range(1, 6)]
counts = Counter()
k, f, z = map(F, [".84", ".005485", ".9711"])


@cache
def slack(code, weight, is_p, greatest):
    """Two scalar halves. Use the worst allowed incidence and q."""
    price, w = F(code, 10**8), F(weight, 10**8)
    floating = code == -1142000
    s, rho = (F(".01106"), F(".9644")) if floating else (F(".01023"), F(".892"))
    intercept = k + (1 - k - rho) / z - F(".00194")
    q = F(".0225") if is_p else F("-.046")
    bonus = 0 if is_p else F(".00313") * (5 * F(greatest, den) - 1)
    return min(
        intercept
        + u * h
        - q
        + (h - F(5, 2)) * (-u if floating else price)
        + w * (F(".3835") - 1)
        - f
        - (u - s) / 2
        - bonus
        for h in (0, F(1, 2), 10, 630)
        for u in (F(".008"), F(".01142"))
    )


def inspect(points, depth=0):
    assert depth <= 36
    fields = next(rows).split()
    if fields[0] == "s":
        assert len(fields) == 3
        i, j = map(int, fields[1:])
        assert 0 <= i < 5 and 0 <= j < 5 and i != j
        sums = tuple(x + y for x, y in zip(points[i], points[j]))
        assert not any(x % 2 for x in sums)
        mid = tuple(x // 2 for x in sums)
        margins = []
        for a in (i, j):
            child = points.copy()
            child[a] = mid
            margins.append(inspect(child, depth + 1))
        return min(margins)
    p, w = map(int, fields[:2])
    top = max(x for x, y in points)
    last = max(y for x, y in points)
    is_p = fields[2:] == ["P"]
    if is_p:
        assert w == 0 and (p == -1142000 or -800000 <= p <= 1100000)
    else:
        assert len(fields) == 2 and p <= 3500000 and 0 <= w <= 6400000
        assert (p + 1142000) * den >= 10**7 * top
        assert w == 0 or last * 20 <= den
    counts[is_p] += 1
    score = slack(p, w, is_p, top)
    assert score >= 0
    return score


minimum = inspect(initial)
assert next(rows, None) is None and counts == {True: 13360, False: 2491}
print("exterior leaves", sum(counts.values()), "endpoints", 8 * sum(counts.values()))
print("minimum margin in trillionths, rounded down", minimum * 10**12 // 1)
