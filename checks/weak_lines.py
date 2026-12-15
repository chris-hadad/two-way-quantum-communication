"""Independent integer price certificate for two constant marked coefficients."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

# Integer inputs for a feasible reference law and trial prices.
UNIT = 10**22
P = 10**42
DUAL = (
    (
        33139285534683017012272160354,
        13018594980046998803340469428315786,
        -2651360906188695591077645388454416198,
    ),
    (
        33139285534698352659525079312,
        13018588342941069314632300009666126,
        -2651360213919796875488241734085292545,
    ),
)
# Add to UNIT. Keys are the number of marked large endpoints and sV.
MAIN = {
    (0, 0): (909208487704, 909208023664),
    (1, 0): (702570195034, 702569836458),
    (2, 0): (371948926769, 371948736935),
    (3, -1): (-171957979878879727, -171957936065943837),
    (3, 1): (171955582874684941, 171955539062972429),
}
# Add to UNIT. Keys sort the three local codes 2 f_i(j_i) - f_i(l_i).
AUX = {
    "000": (-826518618422477, -826518407804352),
    "001": (-666269742930025, -666269572549142),
    "002": (-683194014402684, -683193840628964),
    "003": (-522945136613471, -522945003076994),
    "011": (-3087523202903027, -3087522415503578),
    "012": (1326738033914099, 1326737696844285),
    "013": (-1094515908616632, -1094515628667635),
    "022": (-1658064501481759, -1658064080426707),
    "023": (351867350892667, 351867261104284),
    "033": (-219703471112222, -219703414488059),
    "111": (163865542874864750, 163865501124704121),
    "112": (-144861438618937310, -144861401713939888),
    "113": (22090831568341525, 22090825936184033),
    "122": (121474750285831302, 121474719348099977),
    "123": (-24713919634050960, -24713913329464113),
    "133": (-1528000024573277, -1527999632384558),
    "222": (-96685355892213177, -96685331278470941),
    "223": (26447210386542004, 26447203641624059),
    "233": (1382186711626475, 1382186360694735),
    "333": (71782210789845, 71782196497158),
}

T = (4547581670012854131191578, 4547580510346296454907596)
S = 10**60
A = sum(2 * S // (d * 5**d) for d in range(1, 101, 2))  # ln(3/2)
pairs = tuple(combinations(range(5), 2))
F = (1, -1, 0, 0, 0)
N = (0, 0, 1, 2, -3)
cols = tuple(product(range(6), repeat=3))
R = range(216)
axes = range(3)
ori = tuple(product((0, 1), repeat=3))


@lru_cache(maxsize=100000)
def log_close(num, den):
    a, b = num - den, num + den
    assert 1000 * abs(a) <= b
    z, y = a, b
    value = 0
    for d in range(1, 21, 2):
        value += (2 * S * z) // (d * y)
        z *= a * a
        y *= b * b
    return value


def labels(cut):
    return tuple(tuple(product(j, [d for d in range(5) if d not in j])) for j in cut)


def local(cut):
    sides = labels(cut)
    return tuple(tuple(sides[i][c] for i, c in enumerate(row)) for row in cols)


def make_boxes():
    out = []
    for o in ori:
        boxes = defaultdict(list)
        for i, w in enumerate(cols):
            key = tuple(c // 3 if b else c % 3 for c, b in zip(w, o))
            boxes[key].append(i)
        out.append(tuple(tuple(a) for a in boxes.values()))
    return tuple(out)


boxes = make_boxes()


def scores(cut, s):
    w = local(cut)
    v, h = [], []
    for row in w:
        y = [F[j] + F[large] for j, large in row]
        v.append(s * prod(y))
        h.append(
            s
            * sum(
                (N[j] + N[large]) * y[i - 1] * y[i - 2]
                for i, (j, large) in enumerate(row)
            )
        )
    u, z = [], []
    for o in ori:
        first, second = [], []
        for row in w:
            x, y, r = (edge[b] for edge, b in zip(row, o))
            first.append(s * F[x] * F[y] * F[r])
            second.append(
                s * (N[x] * F[y] * F[r] + F[x] * N[y] * F[r] + F[x] * F[y] * N[r])
            )
        u.append(first)
        z.append(second)
    return v, h, u, z


def raw(row, cut, s, index):
    if all(a >= 2 for a, b in cut):
        j = sum(int(bool(F[large])) for a, large in row)
        return UNIT + MAIN[j, s * prod(F[large] for a, large in row)][index]
    sig = [F[a] + F[b] for a, b in cut]
    assert prod(sig) == -s
    code = "".join(
        sorted(str(e * (2 * F[j] - F[large])) for e, (j, large) in zip(sig, row))
    )
    return UNIT + AUX[code][index]


def base_values(a, bt):
    # a in S units. bt is s*tau*U in S units.
    g = [-8 * log_close(x, S) for x in a]
    for o, bb, cells in zip(ori, bt, boxes):
        side = (2 * sum(o) - 3) * A // 2
        for box in cells:
            mean = log_close(sum(a[i] * (S + bb[i]) for i in box), len(box) * S * S)
            for i in box:
                g[i] += (
                    (S + bb[i]) * (side + mean - log_close(S + bb[i], S))
                    - bb[i] * log_close(a[i], S)
                ) // S
    return [h // 8 for h in g]


def primal(index):
    def table(cut, s):
        a = [raw(row, cut, s, index) for row in local(cut)]
        moment = sum(
            x * prod(F[j] + F[large] for j, large in row)
            for row, x in zip(local(cut), a)
        )
        return a, moment

    main, m = table(((3, 4),) * 3, 1)
    aux, z = table(((0, 4),) * 3, -1)
    assert m > 0 and z > 0
    den = 108 * (z * sum(main) + m * sum(aux))
    priors = {s: defaultdict(int) for s in (-1, 1)}
    mass = merit = 0
    counts = defaultdict(int)
    t = prices(index)[0]
    for cut in product(pairs, repeat=3):
        sig = prod(F[i] + F[j] for i, j in cut)
        if all(j >= 2 for j, large in cut):
            signs = (-1, 1)
        elif sig:
            signs = (-sig,)
        else:
            continue
        for s in signs:
            a, h = table(cut, s)
            assert min(a) > 0
            if len(signs) == 2:
                assert sum(a) == sum(main) and h == s * m
                a = [x * 4 * z for x in a]
            else:
                assert sum(a) == sum(aux) and h == -s * z
                a = [x * m for x in a]
            counts[s, len(signs)] += 1
            for row, x in zip(local(cut), a):
                key = tuple(tuple(sorted(edge)) for edge in row)
                priors[s][key] += x
            u = scores(cut, s)[2]
            for o, cells, bb in zip(ori, boxes, u):
                side = (2 * sum(o) - 3) * A // 2
                for box in cells:
                    values = [a[i] * (S + t * bb[i]) for i in box]
                    total = sum(values)
                    mass += total
                    assert 32 * min(values) > total
                    merit += sum(
                        c * (side + log_close(total, c * len(box))) for c in values
                    )
    assert counts == {(-1, 2): 27, (1, 2): 27, (-1, 1): 108, (1, 1): 108}
    assert priors[1] == priors[-1] and len(priors[1]) == 1000
    assert sum(priors[1].values()) == den and mass == 16 * den * S
    return Q(merit, S * mass)


def jacobi(g):
    # Apply the inverse negative Hessian at the uniform score and weights.
    groups = [(g, 0)]
    for stride in (1, 6, 36):
        nxt = []
        for old, k in groups:
            mean, center = [0] * 216, [0] * 216
            for start in range(0, 216, 6 * stride):
                for j in range(start, start + stride):
                    x, y, z, p, q, r = old[j : j + 6 * stride : stride]
                    lo, hi = x + y + z, p + q + r
                    total = lo + hi
                    a, b, c = 3 * (x + p), 3 * (y + q), 3 * (z + r)
                    mean[j : j + 6 * stride : stride] = [total] * 6
                    center[j : j + 6 * stride : stride] = [
                        a - 2 * hi,
                        b - 2 * hi,
                        c - 2 * hi,
                        a - 2 * lo,
                        b - 2 * lo,
                        c - 2 * lo,
                    ]
            nxt.extend(((mean, k), (center, k + 1)))
        groups = nxt
    ans = [0] * 216
    for v, k in groups:
        m = (0, 21, 7, 3)[k]
        for i, r in enumerate(v):
            ans[i] += m * r
    return [g[i] + (ans[i] - groups[0][0][i] * 21) // (21 * 216) for i in R]


def prices(index):
    t = T[index] * S // 10**29
    lam, p, q = (j * S // P for j in DUAL[index])
    # A tiny recentering, chosen here to balance the two active cuts.
    shift = (1212842229866286918844, 866034786342529919949)[index]
    return t, lam, p - 15 * A * t // (16 * S) + shift, q - 15 * A // 16


def linear(a, b, d):
    g = [0] * 216
    r = [S * x // y for x, y in zip(d, a)]
    for bb, cells in zip(b, boxes):
        for box in cells:
            val = S * sum(d[i] * bb[i] for i in box) // sum(a[i] * bb[i] for i in box)
            for i in box:
                g[i] += bb[i] * (val - r[i]) // S
    return [x // 8 for x in g]


def solve(a, b, f, tol):
    x = [0] * 216
    g = f
    for _ in range(14):
        if max(g) - min(g) < tol:
            return x
        x = [r + i for r, i in zip(x, jacobi(g))]
        g = [r + i for r, i in zip(f, linear(a, b, x))]
    raise ArithmeticError(max(g) - min(g))


base_cache = {}


def trial(v, omega, u, z, index):
    # Search only. The final check recomputes all coefficients from scratch.
    t, _, p, q = prices(index)
    key = index, tuple(v), tuple(tuple(r) for r in u)
    if key not in base_cache:
        bt = [[r * t for r in row] for row in u]
        a = [S] * 216
        for _ in range(14):
            g = [x - p * h for x, h in zip(base_values(a, bt), v)]
            if max(g) - min(g) < 10**10:
                break
            a = [r + i for r, i in zip(a, jacobi(g))]
        else:
            raise ArithmeticError(max(g) - min(g))
        base_cache[key] = a
    a = base_cache[key]
    b = [[S + t * r for r in row] for row in u]
    y = (a,)
    zero = [0] * 216
    for degree in range(1, 5):
        g = higher(y + (zero,), b, z)[0][-1]
        if degree == 1:
            g = [x - q * h for x, h in zip(g, omega)]
        y += (solve(a, b, g, 10**27 if degree == 1 else 10**48),)
        if degree >= 2:
            yield y


def series(values, unit, M, high):
    c = values[0]
    assert c > 0
    p = [S] + [S * x // c for x in values[1:]]
    logs = [log_close(c, unit)]
    for j in range(1, M + 1):
        logs.append(p[j] - sum(k * logs[k] * p[j - k] for k in range(1, j)) // (S * j))
    for j in range(1, M + 2):
        high[j] = max(high[j], abs(p[j]) + 1)
    assert max(map(abs, logs)) < 100 * S
    return logs


def higher(y, b, z):
    m = len(y) - 1
    high = [[0] * (m + 2) for _ in range(3)]
    lp = [series([row[i] for row in y] + [0], S, m, high[0]) for i in R]
    out = [[0] * 216 for _ in y]
    for o, bb, zz, cells in zip(ori, b, z, boxes):
        side = (2 * sum(o) - 3) * A // 2
        for box in cells:
            c = [0] * (m + 2)
            for j, row in enumerate(y):
                c[j] += sum(row[i] * bb[i] for i in box)
                c[j + 1] += S * sum(row[i] * zz[i] for i in box)
            lc = series(c, len(box) * S * S, m, high[1])
            for i in box:
                lb = series([bb[i], S * zz[i]] + [0] * m, S, m, high[2])
                last = 0
                for j in range(m + 1):
                    here = lc[j] - lp[i][j] - lb[j] + (side if j == 0 else 0)
                    out[j][i] += bb[i] * here // S + zz[i] * last
                    last = here
    return [[x // 8 for x in row] for row in out], high


MULTIPLIER = Q(1003, 1000)


def estimate(high):
    delta = Q(1, 1000)
    m = len(high[0]) - 2
    bound = 0
    for h in high:
        p = [Q(x, S) for x in h]
        v = sum(x * delta**i for i, x in enumerate(p))
        assert v < 1 and max(p) < 100
        q = [Q(0)]
        for j in range(1, m + 1):
            q.append(p[j] + sum((k * q[k] * p[j - k] for k in range(1, j)), Q(0)) / j)
            assert isinstance(q[-1], Q)
        rem = (m + 1) * p[m + 1]
        for k in range(1, m + 1):
            rem += (
                k
                * q[k]
                * sum(p[i] * delta ** (k + i - 1 - m) for i in range(m + 1 - k, m + 2))
            )
        bound += MULTIPLIER * rem / ((m + 1) * (1 - v)) + 3 * q[m]
    assert isinstance(bound, Q)
    return bound


delta = Q(1, 1000)
eps = Q(1, 10**48)
target = Q(1755029, 10**7)
reserve = Q(3, 10**46)


def certify(cut, s, index, reference):
    v, h, u, z = scores(cut, s)
    t, lam, p, q = prices(index)
    assert max(map(abs, h)) <= 9 and max(map(abs, v)) <= 1
    b = [[S + t * x for x in row] for row in u]
    # At most one product is nonzero. Check both ends of the affine
    # likelihood on the entire interval, including the neutral names.
    for marked, neutral, base in zip(u, z, b, strict=True):
        for x, y, p0 in zip(marked, neutral, base, strict=True):
            assert x * y == 0 and abs(y) <= 3
            assert 0 < p0 * 1000 - abs(y) * S
            assert p0 * 1000 + abs(y) * S <= MULTIPLIER.numerator * S
    assert delta == Q(1, 1000) and MULTIPLIER.denominator == 1000
    for y in trial(v, h, u, z, index):
        m = len(y) - 1
        out, high = higher(y, b, z)
        const = Q(max(x - p * i for i, x in zip(v, out[0])), S) - reference + 2 * eps
        slope = Q(max(abs(x - q * i) for i, x in zip(h, out[1])), S) + eps
        cap = Q(max(out[2]), S) + eps
        for j in range(3, m + 1):
            cap += (Q(max(map(abs, out[j])), S) + eps) * delta ** (j - 2)
        cap += estimate(high) * delta ** (m - 1)
        margin = -cap - target
        assert isinstance(margin, Q)
        if margin > 0 and const + slope**2 / (4 * margin) < reserve:
            return m, margin, const + slope**2 / (4 * margin)
    raise ArithmeticError((cut, s, index, const, slope, cap))


def run():
    # At the negative sign and (4,0,0), the endpoint attains the cap.
    assert -N[4] * F[0] * F[0] == 3
    assert 1 + 3 * delta == MULTIPLIER > Q(10001, 10000)
    assert Q(2, 5**101 * 101) / (1 - Q(1, 25)) < Q(1, S)
    assert Q(2, 1000**21 * 21) / (1 - Q(1, 10**6)) < Q(1, S)
    assert sum(len(box) for cells in boxes for box in cells) == 8 * 216
    for index in range(2):
        t, lam, p, q = prices(index)
        assert 0 < t * 10000 < S and 0 < lam * 10**13 < S
        assert (abs(p) + 100) * 10**4 < S and abs(q) + 100 < S
        value = primal(index)
        assert 3 * Q(1, 10**42) + eps < value - Q(lam, S) < 5 * Q(1, 10**42) - eps
        print(
            "tau numerator",
            T[index],
            "feasible gain in nats times 1e42 between",
            DUAL[index][0] + 3,
            "and",
            DUAL[index][0] + 5,
            flush=True,
        )
        counts = defaultdict(int)
        records = []
        for cut in combinations_with_replacement(pairs, 3):
            for s in (-1, 1):
                order, margin, offset = certify(cut, s, index, value)
                counts[order] += 1
                records.append((margin, offset, cut, s))
        assert len(records) == 440
        margin, _, cut, s = min(records)
        print(
            "Orders",
            dict(counts),
            "minimum spare curvature exceeds",
            margin * 10**12 // 1,
            "e-12 at",
            cut,
            s,
            "maximum offset below",
            max(x[1] for x in records) * 10**50 // 1 + 1,
            "e-50",
            flush=True,
        )
    print("Certified excess over feasible point below 3e-46 - 0.1755029 xi^2 nats.")


if __name__ == "__main__":
    run()
