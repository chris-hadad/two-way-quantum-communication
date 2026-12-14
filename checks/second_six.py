"""Six public flags. An independent computation. All checks and intervals are exact."""

from collections import Counter
from dataclasses import dataclass, field
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import prod

if not __debug__:
    raise SystemExit("Enable assertions.")

AXES = ((0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5))
T, C, J = 125000, 40000000, 121
mu = F(64 * J, C)
f = (1, -1, 0, 0, 0)
labels = frozenset(range(5))
edges = tuple(map(frozenset, combinations(labels, 2)))
Qcuts = tuple(e for e in edges if not e & {0, 1})
Dcuts = tuple(e for e in edges if len(e & {0, 1}) == 1)


def sitesign(e):
    return sum(f[z] for z in e)


def cross(a, c):
    return int(len(a & c) == 1)


signs = (-1, 1)
scale = 10**72


@dataclass(frozen=True)
class Interval:
    low: F
    high: F

    def __add__(self, other):
        if not isinstance(other, Interval):
            other = Interval(F(other), F(other))
        return Interval(self.low + other.low, self.high + other.high)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.high, -self.low)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if not isinstance(other, Interval):
            other = Interval(F(other), F(other))
        bounds = [x * y for x in (self.low, self.high) for y in (other.low, other.high)]
        return Interval(min(bounds), max(bounds))

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, Interval):
            assert other.low > 0
            return self * Interval(1 / other.high, 1 / other.low)
        return self * F(1, other)

    def __str__(self):
        digits = 54

        def bound(q, up):
            v = q * 10**digits
            n = -(-v.numerator // v.denominator) if up else v.numerator // v.denominator
            return (
                ("-" if n < 0 else "")
                + str(abs(n) // 10**digits)
                + "."
                + str(abs(n) % 10**digits).zfill(digits)
            )

        assert self.low <= self.high and self.high - self.low < F(1, 10**60)
        return "[" + bound(self.low, False) + ", " + bound(self.high, True) + "]"


@cache
def logbound(x):
    """Outward fixed-point integer bounds on 10^72 ln x, via atanh."""
    assert x > 0
    if x == 1:
        return 0, 0
    r = (x - 1) / (x + 1)
    a = r * r
    n = 10 if abs(r) < F(1, 10000) else 90
    t = r
    s = F(0)
    for j in range(n):
        s += 2 * t / (2 * j + 1)
        t *= a
    rem = 2 * abs(t) / ((2 * n + 1) * (1 - a))
    assert rem * scale < 1
    bottom, h = (s - rem) * scale, (s + rem) * scale
    return bottom.numerator // bottom.denominator, -(-h.numerator // h.denominator)


def ln(x):
    bottom, h = logbound(F(x))
    return Interval(F(bottom, scale), F(h, scale))


ln2, lnratio = ln(2), ln(F(3, 2))
baseline = 1 + lnratio / ln2 / 2


def site_history(cuts, keep_loss):
    # Integrate under a uniform crossing pair followed by a fair survivor.
    # For fixed survivor side and loss, every survivor on that side occurs once.
    h = Counter()
    for cut in cuts:
        for side in [cut, labels - cut]:
            for loss in labels - side:
                xs = tuple(sorted(f[x] for x in side))
                assert all(cross({x, loss}, cut) for x in side)
                h[(xs, f[loss] if keep_loss else 0)] += F(len(xs), 12 * len(cuts))
    assert sum(h.values()) == 1
    out = []
    for (xs, g), w in h.items():
        assert (6 * w).denominator == 1
        out.append((int(6 * w), len(xs), g, tuple(Counter(xs).items())))
    return tuple(out)


Q = site_history(Qcuts, True)
Q0 = site_history(Qcuts, False)
D = {s: site_history([c for c in Dcuts if sitesign(c) == s], False) for s in signs}


def trivals(z, E):
    return tuple(z[i] * z[j] * z[k] for i, j, k in E)


def check_support():
    # Each category is an exact quotient by local neutral permutations.
    assert len(Qcuts) == 3 and len(Dcuts) == 6
    counts = Counter()
    for a in edges:
        pushed = Counter(frozenset(p[i] for i in a) for p in permutations(range(5)))
        assert pushed == Counter({e: 12 for e in edges})
        q = F(sum(cross(a, c) for c in Qcuts), 18)
        dp, dm = [
            F(sum(cross(a, c) for c in Dcuts if sitesign(c) == s), 36) for s in (1, -1)
        ]
        assert q == (0 if a == {0, 1} else F(1, 9))
        assert dp > 0 and dm > 0 and dp - dm == q * sitesign(a) / 4
        counts[q, dp, dm, sitesign(a)] += 1
    assert len(counts) == 4
    print("Local edge classes (Q, D+, D-, V, multiplicity)")
    for k, w in sorted(counts.items()):
        print(" ", *(str(x) for x in k), w)
    # In units 1/36, all local densities are integers.
    data = [
        (int(36 * q), int(36 * p), int(36 * m), g, z)
        for (q, p, m, g), z in counts.items()
    ]
    supported = total = zero = 0
    for word in product(data, repeat=6):
        q, p, m, v, z = zip(*word)
        q0 = prod(q)
        mult = prod(z)
        mask = {i for i in range(6) if q[i] == 0}
        base = C * q0
        sectors = []
        for triple in AXES:
            outer = prod(q[i] for i in range(6) if i not in triple)
            full = outer * prod(p[i] + m[i] for i in triple)
            signed = outer * prod(p[i] - m[i] for i in triple)
            even = odd = 0
            for sig in product(signs, repeat=3):
                val = outer * prod((p if s == 1 else m)[i] for s, i in zip(sig, triple))
                if prod(sig) == 1:
                    even += val
                else:
                    odd += val
            assert 2 * even == full + signed and 2 * odd == full - signed
            assert bool(full) == bool(even) == bool(odd) == mask.issubset(triple)
            sectors.append((2 * odd, 2 * even))
            base += 64 * J * full
        assert bool(base) == any(mask.issubset(e) for e in AXES)
        V = trivals(v, AXES)
        for b in product(signs, repeat=4):
            m0 = C + J * sum(u * s for u, s in zip(V, b))
            assert m0 > 0
            reply = q0 * m0 + 64 * J * sum(
                a[0 if s == 1 else 1] for s, a in zip(b, sectors)
            )
            assert reply == base
        total += mult * base
        if base:
            supported += mult
        else:
            zero += mult
    assert total == (C + 4 * 64 * J) * 36**6 and supported + zero == 10**6
    print("Prepared words with positive / zero mass", supported, zero)
    for z in product((-1, 0, 1), repeat=6):
        U = trivals(z, AXES)
        for mode in ("A", "B"):
            bs, bden = messages(mode, 4)
            likelihoods = [bob(mode, U, b) for b in bs]
            assert min(likelihoods) > 0 and sum(likelihoods) == len(bs) * bden
    print(
        "All orbit marginals, 4^6 edge classes x 16 signs and 3^6 survivor classes verified"
    )


def messages(mode, k):
    if mode == "Aplus":
        return [(s,) * k for s in signs], T
    if mode == "A":
        return [(-s,) + (s,) * (k - 1) for s in signs], T
    return list(product(signs, repeat=k)), T**k


def bob(mode, U, b):
    if mode in ("A", "Aplus"):
        return T + sum(u * s for u, s in zip(U, b))
    return prod(T + u * s for u, s in zip(U, b))


@dataclass
class Hist:
    mass: int = 0
    side2: int = 0
    mean: Counter = field(default_factory=Counter)
    point: Counter = field(default_factory=Counter)

    by_message: Counter = field(default_factory=Counter)

    def sample(self, n, k, a, b, ws):
        # a includes multiplicity of this history and the common 6^n/k.
        s = 0
        for w, m in ws:
            assert w > 0
            self.point[w] += w * m * a
            s += w * m
        self.mean[s, k] += s * a
        self.mass += s * a
        self.by_message[b] += s * a
        self.side2 += (2 * large_count(n, k) - n) * s * a

    def score(self, den, ref):
        assert self.mass == sum(self.mean.values()) == sum(self.point.values())
        lo = hi = 0
        for (s, k), v in self.mean.items():
            bottom, h = logbound(F(s, k * den))
            lo += bottom * v
            hi += h * v
        for w, v in self.point.items():
            bottom, h = logbound(F(w, den))
            lo -= h * v
            hi -= bottom * v
        loss = Interval(F(-hi, scale * ref), F(-lo, scale * ref))
        assert loss.low >= 0
        return Score(F(self.mass, ref), F(self.side2, 2 * ref), loss)


@cache
def large_count(n, k):
    return next(j for j in range(n + 1) if k == 3**j * 2 ** (n - j))


@dataclass(frozen=True)
class Score:
    mass: F
    side: F
    loss: Interval

    def __add__(self, other):
        return Score(
            self.mass + other.mass, self.side + other.side, self.loss + other.loss
        )

    def __mul__(self, scalar):
        return Score(self.mass * scalar, self.side * scalar, self.loss * scalar)

    def gain(self):
        return (lnratio * self.side - self.loss) / ln2


def histories(site, E, main):
    n = len(site)
    for h in product(*site):
        weights, sizes, loss, opts = zip(*h)
        k = prod(sizes)
        a = prod(weights) * (6**n // k)
        cases = Counter()
        for choices in product(*opts):
            x, m = zip(*choices)
            U = trivals(x, E)
            V = trivals(tuple(s + t for s, t in zip(x, loss)), E) if main else ()
            cases[U, V] += prod(m)
        assert sum(cases.values()) == k
        yield k, a, [(u, v, z) for (u, v), z in cases.items()]


def score_family(n, E):
    r = len(E)
    modes = ("A", "B", "Aplus") if E == AXES else ("A", "B")
    mess = {o: messages(o, r) for o in modes}
    hist = {(o, h): Hist() for o in modes for h in ("M", "Q", "D", "earlyD")}
    for k, a, cases in histories([Q] * n, E, True):
        for o in modes:
            for b in mess[o][0]:
                w = [
                    (bob(o, u, b), C + J * sum(x * s for x, s in zip(v, b)), m)
                    for u, v, m in cases
                ]
                hist[o, "M"].sample(n, k, a, b, ((x * y, m) for x, y, m in w))
                hist[o, "Q"].sample(n, k, a, b, ((x, m) for x, y, m in w))
    for j, e in enumerate(E):
        for sig in product(signs, repeat=3):
            site = [Q0] * n
            for i, s in zip(e, sig):
                site[i] = D[s]
            for k, a, cases in histories(site, E, False):
                for o in modes:
                    for b in mess[o][0]:
                        w = [(bob(o, u, b), m) for u, v, m in cases]
                        hist[o, "earlyD"].sample(n, k, a, b, w)
                        if b[j] == -prod(sig):
                            hist[o, "D"].sample(n, k, a, b, w)
    results = {}
    for o in modes:
        bs, bden = mess[o]

        def extract(h, d, factor):
            return hist[o, h].score(d, d * len(bs) * 6 ** (2 * n) * factor)

        M = extract("M", C * bden, 1)
        Qonly = extract("Q", bden, 1)
        aux = extract("D", bden, 4)
        earlyD = extract("earlyD", bden, 8)
        assert M.mass == 1 + r * F(J, C * T * 27)
        assert aux.mass == r * (1 - F(1, T * 12**3))
        assert (
            Qonly.mass == 1
            and Qonly.side == 0
            and earlyD.mass == r
            and earlyD.side == 0
        )
        full = M + aux * mu
        early = Qonly + earlyD * mu
        assert full.mass == early.mass == 1 + r * mu
        assert M.side == r * F(J, C * T * 18)
        assert mu * aux.side == 5 * M.side
        assert full.side == r * F(J, C * T * 3)
        # The total probability of b can also be computed before the reply.
        # Only the product of all four moments in the full B test can survive.
        for b in bs:

            def by_b(h, d, factor):
                return F(hist[o, h].by_message[b], d * 6 ** (2 * n) * factor)

            m_b = by_b("M", C * bden, 1) + mu * by_b("D", bden, 4)
            e_b = by_b("Q", bden, 1) + mu * by_b("earlyD", bden, 8)
            corr = 0
            if o == "B" and E == AXES:
                corr = F(prod(b), T**4) * (
                    F(1, 3) ** 6 + r * mu * F(5, 12) ** 3 * F(1, 3) ** 3
                )
            assert m_b == e_b == 1 + r * mu + corr
        result = full.gain() / full.mass
        results[o] = dict(
            gain=result,
            raw=full.gain(),
            early=early.gain() / early.mass,
            no_tilt=Qonly.gain(),
            side=lnratio * full.side / ln2 / full.mass,
            loss=full.loss / ln2 / full.mass,
            main_cost=M.loss / ln2 / full.mass,
            aux_cost=aux.loss * mu / ln2 / full.mass,
        )
    return results


def run():
    check_support()
    print("t", F(1, T), "ct", F(J, C), "mu", mu)
    print("Baseline in bits per accepted flag", baseline)
    print("One two-survivor flag in bits", 3 + ln(F(5, 4)) / ln2)
    families = {
        "one": (3, AXES[:1]),
        "disjoint": (6, ((0, 1, 2), (3, 4, 5))),
        "meet2": (6, AXES[:2]),
        "meet3": (6, AXES[:3]),
        "four": (6, AXES),
    }
    res = {}
    for name, (n, E) in families.items():
        print("\n", name, "n", n, "triples", len(E))
        res[name] = score_family(n, E)
        for o in res[name]:
            data = res[name][o]
            print(o, "gain in bits per block", data["gain"])
            print(o, "gain per triple", data["gain"] / len(E))
            if name == "four":
                for key in (
                    "side",
                    "loss",
                    "main_cost",
                    "aux_cost",
                    "early",
                    "no_tilt",
                ):
                    print(o, key, "bits per block", data[key])
                print(o, "gain per accepted flag", data["gain"] / 6)
                print(o, "rate per accepted flag", baseline + data["gain"] / 6)
                print(o, "coefficient of v(1-v) in per-use gain", data["gain"] / 15)
            assert data["early"].high < 0 and data["no_tilt"].high < 0
        print("B minus A, block", res[name]["B"]["gain"] - res[name]["A"]["gain"])
    assert res["one"]["A"] == res["one"]["B"]
    print("\nControlled differences in bits")
    print(
        "A minus Aplus, block", res["four"]["A"]["gain"] - res["four"]["Aplus"]["gain"]
    )
    for o in ("A", "B"):
        one, dis, pair, tri, four = [res[name][o]["gain"] for name in families]
        print(o, "four minus disjoint", four - dis)
        print(o, "four minus two independent single runs", four - 2 * one)
        print(o, "four minus twice disjoint", four - 2 * dis)
        print(o, "four minus four single runs", four - 4 * one)
        print(o, "pair minus disjoint", pair - dis)
        u, ud, w, r, z = [res[name][o]["raw"] for name in families]
        print(o, "raw disjoint minus two singles", ud - 2 * u)
        print(o, "raw incident pair interaction", w - 2 * u)
        print(o, "raw triangle interaction", r - 3 * w + 3 * u)
        print(o, "raw four interaction", z - 4 * r + 6 * w - 4 * u)
    for o in ("A", "B"):
        one, dis, pair, tri, four = [res[name][o]["gain"] for name in families]
        assert min(one.low, dis.low, pair.low, tri.low, four.low) > 0
        assert four.low > 2 * one.high > dis.high and four.high < 2 * dis.low
        assert pair.high < dis.low
    a, b = (res["four"][mode]["gain"] for mode in ("A", "B"))
    assert F(104147390039, 10**25) < a.low < a.high < F(104147390040, 10**25)
    assert F(104147390330, 10**25) < b.low < b.high < F(104147390331, 10**25)
    assert (b - a).low > F(29076, 10**27)
    print("Finished. Every printed interval is rounded outward.")


if __name__ == "__main__":
    run()
