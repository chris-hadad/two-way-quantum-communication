"""One-candidate bounds at 23 and 24. Run python3 -BS transfer.py."""
from fractions import Fraction as F
from itertools import accumulate
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

short = run_path(str(Path(__file__).resolve().parent / "mixed_cuts.py"))
common = short["common"]
D = common["D"]
ceil = common["ceil"]
parents = common["parents"]
insert = common["insert"]
transition = common["transition"]
rewards = common["rewards"]
assert D == 10**12

# Lambda, f in thousandths. One-singleton fees at 12, 13, 14 in
# millionths, then the excess limit and saving target in millionths.
ROWS = {
    24: (968, 80, (2000, 4000, 2700), 1300, 1540),
    23: (965, 73, (2900, 2300, 1700), 800, 1200),
}


def constants(n):
    l0, f0, rates, excess, saving = ROWS[n]
    lam, f = F(l0, 1000), F(f0, 1000)
    unit = D * 2**n
    goal = unit * (f - F(781*n, 10**6)) / 4
    assert goal.denominator == 1
    return lam, common["cap"](f, lam), rates, unit, int(goal), excess, saving


def add_level(row, multiplicity, A, G, h):
    if A <= F(1, 2):
        return row
    return [s + multiplicity*v for s, v in zip(row, rewards(A, G, h), strict=True)]


def pay(row, G, price):
    """Add price times min(3/5, 1 - xi), rounding upward."""
    return [s + ceil(price * min(3*G, 5*(G-i)), 5*G) for i, s in enumerate(row)]


def subtract_cap(ordinary, linear, price):
    """Cope with the cap by taking the larger of two upper bounds."""
    flat = 3*price // 5
    return [max(x-flat, y) for x, y in zip(ordinary, linear, strict=True)]


def one(n, G=2048, transfer=True):
    lam, h, rates, unit, *_ = constants(n)
    r = n-1
    prices = {k: a * (unit // (2*10**6)) for k, a in enumerate(rates, 12)}
    assert unit % (2*10**6) == 0 and max(prices) < 16 <= r
    low, high = [0]*G, [0]*G
    for k in range(r+1):
        A = lam * F(4, 5)**r * F(2, 5) * F(3, 2)**k
        if k:
            low = parents(low, k)
            old = high
            high = parents(old, k)
            if transfer and k in prices:
                price = prices[k]
                linear = short["charged"](old, k, price)
                high = subtract_cap(high, linear, price)
        low = add_level(low, comb(r, k), A, G, h)
        high = add_level(high, comb(r, k), 4*A, G, h)
        if transfer and k == 16:
            low = pay(low, G, sum(prices.values()))
    return max(low) + max(high)


def linear_two(left, right, a, b, price):
    """Charge only the a balanced reversals. The b others share the budget."""
    assert a > 0 and b > 0 and price >= 0
    k = a+b
    x, y = list(accumulate(left, max)), list(accumulate(right, max))
    G = len(x)
    assert len(y) == G
    first, second = [G-1], [G-1]
    out = [ceil(a*x[-1] + b*y[-1], k)]*G
    for i in range(G-3, -1, -1):
        j = i+1
        insert(first, x, j)
        insert(second, y, j)
        u, v = len(first)-1, len(second)-1
        budget = G-i
        value = a*x[j] + b*y[j]
        while budget and (u or v):
            if u:
                start_index, r = first[u], first[u-1]
                dx, lx = (x[r]-x[start_index])*G - price*k*(r-start_index), r-start_index
            if v:
                start_index, r = second[v], second[v-1]
                dy, ly = (y[r]-y[start_index])*G, r-start_index
            if not v or (u and dx*ly >= dy*lx):
                step, gain, width = a*lx, dx, lx
                u -= 1
            else:
                step, gain, width = b*ly, dy, ly
                v -= 1
            if gain <= 0:
                break
            used = min(step, budget)
            value += ceil(used*gain, G*width)
            budget -= used
        out[i] = ceil(value, k)
    return out


def scaled_price(n, t, j, millionths):
    """Scale a fair-mean amount by the inverse probability of its rank type."""
    return F(D * 2**n * millionths * comb(n, t+j),
             10**6 * comb(n-2, t) * comb(2, j))


def two(n, G=512, transfer=True):
    lam, h, *_ = constants(n)
    r = n-2
    previous = {}
    seen = []
    for k in range(n+1):
        current = {}
        for j in range(max(0, k-r), min(k, 2)+1):
            t = k-j
            A = lam * F(4, 5)**r * F(2, 5)**2 * 4**j * F(3, 2)**t
            x, y = previous.get(j), previous.get(j-1)
            row = transition(x, y, t, j) if k else [0]*G
            if transfer and j == 2 and 11 <= t <= 13:
                price = scaled_price(n, t, j, 500) // 1
                row = subtract_cap(row, linear_two(x, y, t, j, price), price)
                seen.append((t, j))
            row = add_level(row, comb(n, k), A, G, h)
            if transfer and (t, j) == (14, 1):
                price = scaled_price(n, t, j, 1500)
                row = pay(row, G, ceil(price.numerator, price.denominator))
                seen.append((t, j))
            current[j] = row
        previous = current
    assert list(previous) == [2]
    if transfer:
        assert seen == [(11, 2), (12, 2), (14, 1), (13, 2)]
    return max(previous[2])


def verify(n):
    lam, h, _, unit, goal, excess, saving = constants(n)
    values = [common["CHAIN"](lam*F(4, 5)**n, n, h, 2048), one(n), two(n)]
    for m in range(3, n+1):
        values.append(common["joint_shape"](n, m, lam, h, 256 if m == 3 else 64))
    assert len(values) == n+1
    balanced, other = values[0], max(values[1:])
    assert (balanced-goal)*10**6 < excess*unit
    assert (goal-other)*10**6 > saving*unit
    assert all(b*balanced + (4-b)*other < 4*goal for b in range(3))
    print("n, shapes, upper billionths at 0, 1, 2, >=3 singletons",
          n, len(values), *(ceil(v*10**9, unit) for v in (*values[:3], max(values[3:]))))
    print("Balanced excess upper and other saving lower in billionths",
          ceil((balanced-goal)*10**9, unit), (goal-other)*10**9//unit)
    return balanced, other


if __name__ == "__main__":
    for n in ROWS:
        verify(n)
