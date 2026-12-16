"""Reproduce the two physical laws and challenge the interval calculations."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, isqrt

import three_answers as v
from three_answers import complete, inputs


def require(condition, name):
    if not condition:
        raise AssertionError(name)


def weights(mapping):
    total = sum(mapping.values())
    return {k: F(endpoint_name, total) for k, endpoint_name in mapping.items()}


def check_law(full):
    sites = range(5)
    pairs = list(combinations(sites, 2))
    words = list(product(sites, repeat=2))
    prior = weights({a: 1 + (i * i + 3 * i) % 11
                     for i, a in enumerate(product(pairs, repeat=2))
                     if full or i in (0, 1, 8, 13, 21, 34, 55, 65)})
    sides = [(i,) for i in sites] + [(0, 1), (2, 3)]
    laws = defaultdict(dict)
    for a, mass in prior.items():
        choices = [[side for side in sides if (u in side) != (endpoint_name in side)]
                   for u, endpoint_name in a]
        for s in range(3):
            kernel = weights({r: 1 + ((1 + s) * (j + a[0][1]) + j * a[1][0]) % 7
                              for j, r in enumerate(product(*choices))})
            for r, w in kernel.items():
                laws[s, r][a] = mass * w

    # The third likelihood vanishes on the entire sparse support.
    report = {x: weights({0: 2 + x[0] * x[1], 1: 1 + sum(x), 2: int(x == (4, 4))})
              for x in words}
    J = sum(max(b[s] for b in report.values()) for s in range(3))
    require(J == sum(max(t * b[s] for b in report.values())
                     for s in range(3) for t in (F(2, 7), F(5, 7))), 'label split')
    inverse = actual = divergence_lower = 0
    illegal = defaultdict(lambda: [0, 0, 0])
    posterior = [0, 0, 0]
    for (s, r), law in laws.items():
        prefix = defaultdict(int)
        endpoint = defaultdict(int)
        for a, w in law.items():
            for i, pair in enumerate(a):
                prefix[a[:i]] += w
                for endpoint_name in pair:
                    endpoint[a[:i], endpoint_name] += w

        def forecast(a, x):
            f = 1
            for i, site in enumerate(x):
                z = prefix[a[:i]]
                side_size = len(r[i]) if site in r[i] else 5 - len(r[i])
                f *= endpoint[a[:i], site] / z if z else F(1, side_size)
            return f

        rowmass, used_forecast, fixed_x = defaultdict(int), defaultdict(int), defaultdict(int)
        for a, p in law.items():
            # One and the same pre-report kernel weight for all four orientations.
            for x in product(*a):
                e = tuple(sum(pair) - u for pair, u in zip(a, x))
                f = forecast(a, x)
                require(f > 0, 'forecast support')
                w = p * report[x][s] / 4
                if w:
                    used_forecast[e] += f
                actual += w
                posterior[s] += w
                inverse += w / f
                rowmass[e] += w
                fixed_x[x] += p / f
                illegal[a, x][s] += p / (4 * f)
        for e in words:
            options = [[endpoint_name for endpoint_name in sites if (endpoint_name in side) != (u in side)]
                       for u, side in zip(e, r)]
            total = sum(forecast(tuple(tuple(sorted(t)) for t in zip(e, x)), x)
                        for x in product(*options))
            require(total == 1 and used_forecast[e] <= 1, 'row normalization')
            # KL(P||F) >= 1 - sum_{P>0} F by ln y >= 1-1/y.
            divergence_lower += rowmass[e] * (1 - used_forecast[e])
        require(all(fixed_x[x] <= prefix[()] for x in words), 'killed paths')
        if full:
            require(all(fixed_x[x] == prefix[()] for x in words), 'complete paths')
    budget = F(25, 4)
    require(actual == 1 and divergence_lower > 0, 'entropy comparison')
    require(inverse == budget if full else inverse < budget, 'reciprocal budget')
    require((posterior[2] > 0) == full, 'null answer')
    forbidden = sum(max(z) for z in illegal.values())
    if full:
        require(forbidden > budget, 'test should detect answer depending on hidden pair')
    print('full' if full else 'sparse', 'J =', J, 'inverse =', inverse,
          'KL lower bound >=', int(10**6 * divergence_lower), 'e-6',
          'illegal inverse >=', int(10**6 * forbidden), 'e-6')


if not __debug__:
    raise SystemExit("Enable assertions")


def reject(fn, *args):
    try:
        fn(*args)
    except AssertionError:
        return
    raise AssertionError("The deliberately defective case passed")


def contacts(rows):
    v.configure(rows[0], 32)
    q = v.Q
    for j in range(1, 21):
        w = F(20, j)
        values = []
        for r in v.PARAM:
            half = r[1:-1]
            h = 0 if j == 10 else half[abs(j-10)-1]*(1 if j > 10 else -1)
            price = 1 + F(r[0], v.S)*(w-3) + w*F(h, v.S)
            values.append(10*price**2/(4*w))
        for m, p in enumerate(v.prices(0, q)):
            assert F(p, q)**(2*v.R) <= values[0]**m * values[1]**(v.R-m)
    # Direct comparison of powers against both endpoints of the linear pieces.
    for m in range(v.R+1):
        for a, b in ((17, 251), (999999937, 3105407)):
            assert v.geometric(a, b, m)**v.R <= a**m*b**(v.R-m)
    # All 23 harmonics in the longest row, by an unreduced alternating series.
    v.configure(rows[-1], 32)
    for z in (0, v.Q//32, v.Q, 2*v.Q, 3*v.Q):
        for k, (lo, hi) in enumerate(v.cosines(z)):
            y = F(k*z, v.Q)
            power = partial = F(1)
            for i in range(1, 151):
                power *= -y*y/((2*i-1)*(2*i))
                partial += power
            assert F(lo, v.Q) <= partial-power <= partial <= F(hi, v.Q)
    v.configure(rows[0], 32)
    assert v.Q == q and len(v.cosines(q)) == 18


def faults(rows):
    reject(complete, rows[1:])
    reject(complete, [row for row in rows if row["m"] != 89])
    reject(v.configure, rows[0], 31)
    v.configure(dict(rows[0], end=22), 32)
    reject(v.contraction)
    bad = list(rows[0]["weights"])
    bad[0] = ".013612892"
    v.configure(dict(rows[0], weights=bad), 32)
    reject(v.positive)
    v.configure(rows[0], 32)
    # The erroneous second-kind start gives U_1=2u rather than T_1=u.
    def wrong_seed(x):
        past, now, total = F(0), F(1), F(0)
        for h in v.COEF:
            total += h*now
            past, now = now, 2*x*now-past
        return total
    assert wrong_seed(F(1)) > sum(v.COEF) == sum(v.polynomial())
    assert wrong_seed(F(-1)) != v.polynomial()[0]
    v.configure(dict(rows[0], cap=".0313"), 32)
    cell = v.interval(v.Q//4, v.Q//4+v.Q//65536)
    assert not v.weights(cell, cell, v.STEPS)
    v.configure(rows[0], 32)
    v.check_identity()


def repeated(z, w, n, target):
    # A single repeated contrast in the analytic relaxation.
    assert n in (20, 21) and 0 < z <= F(1, 4)
    ts = [z**i/factorial(i) for i in range(28)]
    t, upper = sum(ts), sum(ts)+ts[-1]
    u = ((t-1)/(t+1))**2
    numerator = denominator = 0
    for k, h in enumerate(v.COEF):
        angle = k*z
        cosine = sum((-1)**j*angle**(2*j)/factorial(2*j) for j in range(16))
        sq = u+(1-u)*(1+cosine)/2
        assert sq > 0 and angle <= F(17, 4)
        lo = F(isqrt(int(sq*10**24)), 10**12)
        numerator += F(h, v.H) * lo**n
    weight = F(v.ALPHA, v.H)
    for r, a in zip(v.PARAM, (weight, 1-weight)):
        b, d = F(r[0], v.S), F(r[1], v.S)
        assert F(1, 2) < 1/w < F(11, 20)
        fee = 1+b*(w*upper**2-3)+d*(20-10*w)
        square = 10*fee**2/(w*(1+t)**2)
        hi = F(isqrt(int(square*10**24))+1, 10**12)
        denominator += a*hi**n
    assert numerator > target*denominator > 0


if __name__ == "__main__":
    data = list(inputs())
    check_law(True)
    check_law(False)
    contacts(data)
    faults(data)
    repeated(F(3, 64), F(39, 20), 20, F(".0332139"))
    repeated(F(1, 4), F(99, 50), 21, F(".031302"))
    repeated(F(1, 4), F(3957, 2000), 21, F(".0313025"))
    print("Knot, frequency, incomplete range, small cap and 20-flag controls passed")
