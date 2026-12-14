"""Finite all-cut prices at both timings of the noisy three-outcome report."""

from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb, fsum, log2, prod

if not __debug__:
    raise SystemExit("Run with assertions enabled")

# Each pair of counts gives H,L sites on the smaller side.
SHAPES = ((0, 1), (0, 2), (1, 0), (1, 1), (2, 0))
SIZE = (2, 3)
BITS = 80
UNIT = 1 << BITS
P = (1, 12, 48, 64)  # numerator of t mixed out of three, denominator 125

# Per-word proposals for the average cost *conditional* on s and t.
# The upper test optimizes over every legal mixed pair choice, including
# possibilities never seen by the displayed witness.
LATE = (
    (2.1703623924, 3.0697557035, 3.8629412885, 3.8774437567),
    (5.9130294021, 3.5776790222, 3.4201097959, 4.0381024661),
    (5.7066597661, 5.0364882077, 3.6051525899, 3.7167850361),
)
EARLY = (3.472132340232, 3.526678319881, 3.559339206423, 3.877443751082)

# Feasible reply distributions over the number of HH cuts, denominator 10^9.
REPLIES = (
    ((10**9,), (207929006, 792070994), (70990347, 417226260, 511783393),
     (45103345, 302439502, 588220705, 64236448)),
    ((10**9,), (10**9, 0), (553571518, 0, 446428482),
     (119779357, 0, 422738227, 457482416)),
    ((10**9,), (10**9, 0), (10**9, 0, 0), (308372239, 0, 0, 691627761)),
)
BEFORE = ((10**9,), (545624994, 454375006), (293716044, 525277185, 181006771),
          (97092072, 268463421, 196661402, 437783105))


@lru_cache(maxsize=None)
def binary_log(x):
    """Return a lower and upper bound on UNIT times log2 of a positive integer."""
    k = x.bit_length() - 1
    assert 0 <= k <= 192
    scale = 1 << 192
    start = x << (192 - k)

    def iterate(up):
        val = start
        bits = k
        for _ in range(BITS):
            val = (val * val + (scale - 1 if up else 0)) // scale
            carry = int(val >= 2 * scale)
            if carry:
                val = (val + up) // 2
            assert scale <= val <= 2 * scale
            bits = 2 * bits + carry
        return bits + (up and val > scale)

    lo, hi = iterate(False), iterate(True)
    assert 0 <= hi - lo <= 2
    return lo, hi


def axes(shape):
    """Allowed colors of small and large endpoints and their label counts."""
    for a, b in ((0, 1), (1, 0), (1, 1)):
        small, large = shape[a], SIZE[b] - shape[b]
        if small * large > 0:
            yield (a, b), (small, large)


def diagram(shapes):
    counts, terms, labels = [], [], {}
    for actions in product(*(axes(shape) for shape in shapes)):
        counts.append(sum(colors[0] != colors[1] for colors, _ in actions))
        cells = []
        for o in product(range(2), repeat=3):
            survivor = tuple(a[0][i] for a, i in zip(actions, o))
            losses = tuple(a[0][1-i] for a, i in zip(actions, o))
            times = prod(a[1][i] for a, i in zip(actions, o))
            for s in range(3):
                key = (s, o, losses)
                row = labels.setdefault(key, len(labels))
                b = 17 if survivor.count(0) % 3 == s else 4
                cells.append((s, row, times, b))
        terms.append(cells)
    return counts, terms, len(labels)


def fit(cells, nrows, goals):
    # Fit positive weights. No convergence assumption. Only the final
    # integer row sums and per-action inequalities authorize the bound.
    w = [1.] * len(cells)
    den = [sum(x[3] for x in a) for a in cells]
    for step in range(140):
        totals = [0.] * nrows
        for value, a in zip(w, cells):
            for _, row, times, b in a:
                totals[row] += value * times * b
        increments = [fsum(b * log2(totals[r] / (value*b)) for _, r, _, b in a) / d - target
                      for a, value, d, target in zip(cells, w, den, goals)]
        height = max(increments)
        if height < -1e-8:
            break
        if step < 139:
            w = [max(1e-28, u * 2.0**(delta-height)) for u, delta in zip(w, increments)]
    scale = 10**32 / max(w)
    return [max(1, round(v * scale)) for v in w]


def charges(cells, nrows, weights):
    assert min(weights) >= 0
    totals = [0] * nrows
    for value, a in zip(weights, cells):
        for _, row, times, b in a:
            totals[row] += value * times * b
    costs = []
    for value, action in zip(weights, cells):
        if not value:
            costs.append((0, 0))
            continue
        low = high = 0
        for _, row, _, b in action:
            assert totals[row] >= value * b
            down, up = binary_log(totals[row])
            left, right = binary_log(value*b)
            low += b * (down-right)
            high += b * (up-left)
        costs.append((low, high))
    return costs


def certify(early):
    tables = (BEFORE,) if early else REPLIES
    assert all(len(table) == 4 and all(min(row) >= 0 and len(row) == t+1
               and sum(row) == 10**9 for t, row in enumerate(table)) for table in tables)
    prices = [[0] * 4 for _ in tables]
    num = 0
    action_count = 0
    seen = defaultdict(list)
    for shapes in combinations_with_replacement(SHAPES, 3):
        counts, terms, nrows = diagram(shapes)
        num += 1
        action_count += len(counts)
        inside = set(shapes) <= {(2, 0), (0, 2)}
        j = shapes.count((2, 0))
        for s, table in enumerate(tables):
            selected = [[c for c in a if early or c[0] == s] for a in terms]
            goals = [(EARLY if early else LATE[s])[t] for t in counts]
            weights = fit(selected, nrows, goals)
            assert all(x > 0 for x in weights)
            for t, (_, v) in zip(counts, charges(selected, nrows, weights)):
                prices[s][t] = max(prices[s][t], v)
            if inside:
                primal = [2**t * table[t][j] * (24 // (comb(t, j) * 2**(3-j))) for t in counts]
                for t, (v, _) in zip(counts, charges(selected, nrows, primal)):
                    seen[s, t, j].append(v)
    assert num == 35 and action_count == 222
    denom = 200 * UNIT * 125
    high = Q(sum(x*y for row in prices for x, y in zip(P, row)), denom)
    lower = 0
    for s, table in enumerate(tables):
        for t, row in enumerate(table):
            for j, m in enumerate(row):
                # Label relabelings preserving the cut and the group type
                # are transitive on the supported words with the same t,j.
                assert len(set(seen[s, t, j])) == 1
                lower += P[t] * m * seen[s, t, j][0]
    low = Q(lower, 10**9 * denom)
    assert low <= high
    if early:
        left, right = "3.718375633250", "3.718375633251"
    else:
        left, right = "3.7405584439", "3.7405584443"
    assert Q(left) < low <= high < Q(right)
    print("early" if early else "late", num, "types", action_count, "actions",
          f"strictly between {left} and {right} bits per triple")
    return low, high


if __name__ == "__main__":
    for early in (False, True):
        certify(early)
