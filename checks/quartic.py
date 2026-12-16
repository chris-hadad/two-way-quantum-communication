"""Two fully noisy one-bit protocols. See damping/quartic.md and quartic-check.md.

Run python3 -BS checks/quartic.py from the repository root. The two cases
run sequentially and use only integers and fractions for certification.
"""

import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial

import bank_cycle as u
from bank_cycle import (
    ONE as one,
    ZERO as zero,
    S,
    add,
    box,
    cadd,
    cmul,
    cscale,
    div,
    down,
    exp_box as exp,
    log_box as ln,
    log_rat as log,
    mul,
    overlap,
    scale,
    sub,
)

if not __debug__:
    raise SystemExit("Enable assertions")

# Keyed by group count m. beta, the two quadratic coefficients and the
# common linear coefficient are all given in millionths.
configs = {
    350000: (610, 200, (7567, 1384, 81), 9260, (196, 195), (46240, -441), -519, 8192, 2500),
    1400000: (960, 400, (33238, 9698, 976), 45200, (393, 391), (67150, -3380), -5060, 16384, 5000),
}


def configure(m):
    global t, w, hscale, odds, pa, pb, M, J, cutoff
    d, hscale, odds, beta, unitz, av, bv, M, cutoff = configs[m]
    t, w = F(1, d), F(16, d + 7)
    J = M // 2
    # bank_cycle uses these parameters for the Bernoulli costs and roots.
    u.BETA, u.M = F(beta, 10**6), M
    pa = [F(a, 10**6 * z * z) for a, z in zip(av, unitz)]
    pb = [F(0), F(bv, 10**6 * unitz[1])]


def likelihood(x):
    j = F(x * x, hscale * hscale)
    oddsnum = odds[0] + j * (odds[1] + j * odds[2])
    return oddsnum / (10**6 + oddsnum)


def physical():
    """Enumerate crossings. Correct the pair law for scores only."""
    f = [1, -1, 0, 0, 0]
    small = list(combinations(range(5), 2))
    neutral = [c for c in small if min(c) >= 2]
    split = [c for c in small if min(c) < 2 <= max(c)]

    def entries(c):
        for x, e in product(range(5), repeat=2):
            if (x in c) != (e in c):
                side = [i for i in range(5) if (i in c) == (x in c)]
                z = f[e] + F(sum(f[i] for i in side), len(side))
                yield tuple(sorted((x, e))), f[x], int(x not in c), z

    raw = Counter()
    for choices in (neutral, split):
        for c, k in product(choices, repeat=2):
            sign = sum(f[i] for i in c) * sum(f[i] for i in k)
            for (a, x, g, z), (b, r, h, y) in product(entries(c), entries(k)):
                v = sum(f[i] for i in a) * sum(f[i] for i in b)
                # Only split tuples have nonintegral conditional means.
                assert bool(sign) == (0 < abs(z * y) < 1)
                raw[sign, a, b, v, x * r, g + h - 1, z * y] += 1
    assert sum(raw.values()) == 45 * 144

    laws, ref = {}, {}
    for s in (0, 1, -1):
        pairs, law, zraw = Counter(), Counter(), Counter()
        for (sign, a, b, v, h, size_difference, z), freq in raw.items():
            wt = w * (1 + s * sign) / 36 if sign else (1 - w) / 9
            if not wt:
                continue
            prob = freq * wt / 144
            pairs[a, b] += prob
            val = z if not (s and sign) else F(0)
            zraw[val] += prob
            law[v, h, size_difference, val] += prob / (1 + s * t * v)
        if not s:
            basepairs = pairs
        assert len(pairs) == 100 and sum(pairs.values()) == 1
        for (a, b), pr in basepairs.items():
            v = sum(f[i] for i in a) * sum(f[i] for i in b)
            assert pairs[a, b] == pr * (1 + s * t * v)
        assert sum(law.values()) == 1
        assert all(abs(z) <= 1 and zraw[-z] == p for z, p in zraw.items())
        assert sum(z * z * p for z, p in zraw.items()) < F(3, 25)
        marg = Counter()
        for (v, h, size_difference, z), p in law.items():
            marg[v, h] += p
        if not s:
            common = marg
        assert marg == common
        for v0 in (-1, 0, 1):
            assert (
                sum(size_difference * p for (v, h, size_difference, z), p in law.items() if v == v0)
                == 0
            )
        laws[s], ref[s] = law, zraw
    assert ref[1] == ref[-1]
    for s in (0, 1):
        assert {
            (-v, -h, size_difference, -z): p for (v, h, size_difference, z), p in laws[s].items()
        } == laws[-s]
    assert sum(p for z, p in ref[0].items() if 0 < abs(z) < 1) == w
    assert all(z in (-1, 0, 1) for z in ref[1])
    return laws, ref, common


def normalizers(ref, m, order=48):
    """Compute log reference moments with a geometric remainder."""
    result = []
    for s in (0, 1):
        a, b, raw = pa[s], pb[s], ref[s]
        mu = [sum(z ** (2 * j) * p for z, p in raw.items()) for j in range(order + 1)]
        moments, value = [F(1)], F(1)
        for j in range(1, order + 1):
            r = sum(
                mu[i] * (m * comb(2 * j - 1, 2 * i - 1) - comb(2 * j - 1, 2 * i)) * moments[j - i]
                for i in range(1, j + 1)
            )
            moments.append(r)
            value += r * sum(
                a ** (j - i) * b ** (2 * i) / (factorial(j - i) * factorial(2 * i))
                for i in range(j + 1)
            )
        rho = (2 * abs(a) + b * b) * m / 5
        assert 0 <= rho < F(1, 4)
        tail = rho ** (order + 1) / (1 - rho)
        lam = log(value - tail)[0], log(value + tail)[1]
        assert -S < lam[0] <= lam[1] < S
        result.append(lam)
    return result


def scores(laws, fault):
    """One group, weighted by score, raw mark, log size, and log tilt."""
    tables = []
    for s in (0, 1):
        tab = defaultdict(lambda: [zero, zero, zero, zero])
        for (v, h, size_difference, z), p in laws[s].items():
            if fault == "split" and not s and abs(z) < 1:
                z = F(0)
            L, e = scale(log(F(3, 2)), size_difference), log(1 + s * t * v)
            cell = tab[v, h]
            d = add(add(L, e), box(pa[s] * z * z + pb[s] * z))
            for j, val in enumerate((mul(box(p), d), box(p * z), mul(box(p), L), mul(box(p), e))):
                cell[j] = add(cell[j], val)
        tables.append(tab)
    return tables


def transform(m, a, b, maxk, maxl, half, laws, marg, roots, lam, fault=None):
    """One row per nonnegative pair frequency, after the survivor sum."""
    assert a <= M and M % a == M % b == 0 and b == 2 * (len(half) - 1)
    assert 2 * maxk <= a and 2 * maxl <= b and m >= 2
    assert 2 * marg[0, 0] > 1
    filters, tab = u.filter_spectrum(half, maxl, roots), scores(laws, fault)
    pref = [box(pa[s] * m * (m - 1) * (-1 if fault == "cross" else 1)) for s in (0, 1)]
    probs = {cell: box(p) for cell, p in marg.items()}
    rows = []
    for i in range(maxk + 1):
        ma = mh = md = zero
        nought = plus = boxdelta = omission = (zero, zero)
        for j in range(-maxl + int(2 * maxl == b), maxl + 1):
            H, D, C = filters[abs(j)]
            phi = zero
            first, pair = [(zero, zero)] * 2, [(zero, zero)] * 2
            bd = ell = (zero, zero)
            for cell, p in probs.items():
                v, h = cell
                unit = roots[(v * i * (M // a) + h * j * (M // b)) % M]
                phi = add(phi, mul(p, unit[0]))
                for s in (0, 1):
                    t0, t1, t2, t3 = tab[s][cell]
                    first[s] = cadd(first[s], cscale(unit, t0))
                    if t1 != zero:
                        pair[s] = cadd(pair[s], cscale(unit, t1))
                bd = cadd(bd, cscale(unit, sub(tab[1][cell][2], tab[0][cell][2])))
                if j == 0:
                    ell = cadd(ell, cscale(unit, tab[1][cell][3]))
            assert phi[0] > 0
            q = u.power(phi, m - 2)
            qm = mul(q, phi)
            allm = mul(qm, phi)
            qm = scale(qm, m)
            if j == 0:
                ma = allm
                omission = cscale(ell, qm)
            mh, md = add(mh, mul(allm, H)), add(md, mul(allm, D))
            boxdelta = cadd(boxdelta, cscale(bd, mul(qm, C)))
            for s in (0, 1):
                off = cscale(cmul(pair[s], pair[s]), mul(q, pref[s]))
                v = cadd(cscale(first[s], qm), off)
                val = sub(v[0], mul(lam[s], allm)), v[1]
                if s:
                    plus = cadd(plus, cscale(val, C))
                else:
                    nought = cadd(nought, cscale(val, H))
        assert nought[1][0] <= 0 <= nought[1][1]
        mult = 1 if i == 0 or 2 * i == a else 2
        rows.append(
            tuple(scale(x, mult) for x in (ma, mh, md, nought[0], *plus, *boxdelta, *omission))
        )
    return rows


def inverse(y, a, rows, roots, tail):
    """Invert conjugate pairs. Mark reversal recovers the negative sign."""
    out = [zero] * 10
    for i, row in enumerate(rows):
        c, s = roots[i * y * (M // a) % M]
        for j, x in enumerate(row):
            out[j] = add(out[j], mul(x, s if j in (5, 7, 9) else c))
    res = out[:4]
    for j in (4, 6, 8):
        res.extend((add(out[j], out[j + 1]), sub(out[j], out[j + 1])))
    return tuple(add(down(x, a), tail) for x in res)


def fixture(laws, ref, marg, unit):
    """Compare every joint entry to direct summation over two groups."""
    lam = normalizers(ref, 2, order=8)
    for s in (0, 1):
        sm = zero
        for (z, p), (v, r) in product(ref[s].items(), repeat=2):
            sm = add(sm, mul(box(p * r), exp(box(pa[s] * (z + v) ** 2 + pb[s] * (z + v)))))
        overlap(ln(sm), lam[s])
    half = [F(1, 7), F(2, 5), F(4, 5)]
    target = [[zero] * 10 for _ in range(4)]
    for s in (0, 1, -1):
        for ((v, h, size_difference, z), p), ((v2, h2, l2, z2), q) in product(
            laws[s].items(), repeat=2
        ):
            row = target[(v + v2) % 4]
            it = abs(h + h2)
            a = half[it]
            L = scale(log(F(3, 2)), size_difference + l2)
            b = 1 - a if s else a
            i = abs(s)
            ell = log((1 + t * s * v) * (1 + t * s * v2))
            term = sub(box(pa[i] * (z + z2) ** 2 + pb[i] * s * (z + z2)), lam[i])
            mass = box(p * q)
            k = 3 if s == 0 else (4 if s == 1 else 5)
            row[k] = add(row[k], mul(box(p * q * b), add(add(L, ell), term)))
            if not s:
                row[0] = add(row[0], mass)
                row[1] = add(row[1], box(p * q * a))
                row[2] = add(row[2], mul(mass, u.bern(a)))
                for i in (6, 7):
                    row[i] = sub(row[i], mul(box(p * q * (1 - a)), L))
            else:
                row[k + 2] = add(row[k + 2], mul(box(p * q * b), L))
                row[k + 4] = add(row[k + 4], mul(mass, ell))
    for fault in (None, "cross", "split"):
        rows = transform(2, 4, 4, 2, 2, half, laws, marg, unit, lam, fault)
        mismatches = set()
        for y in range(4):
            for i, (x, r) in enumerate(zip(inverse(y, 4, rows, unit, zero), target[y])):
                assert max(x[1] - x[0], r[1] - r[0]) < S // 10**30
                try:
                    overlap(x, r)
                except u.Mismatch:
                    mismatches.add(i)
        if fault is None:
            assert not mismatches
        elif fault == "split":
            assert mismatches == {3}
        else:
            assert mismatches == {3, 4, 5}
    print("PASS two-group sums and both injected faults")


def weighted(r, x, y):
    return add(mul(r, x), mul(sub(one, r), y))


def verify(m, controls):
    configure(m)
    flags = 2 * m
    print("Saved flags", flags, flush=True)
    laws, ref, marg = physical()
    unit = u.roots()
    fixture(laws, ref, marg, unit)
    half = [likelihood(x) for x in range(J // 2 + 1)]
    assert all(F(1, 150) < y < F(19, 20) for y in half)
    assert log(1 / u.BETA)[1] < 5 * S and 0 < u.BETA < F(1, 2)
    K = 80
    vprob = (1 - w) * F(4, 9) + w / 4
    assert vprob == 8 * marg[1, 1] and marg[1, 0] == 3 * marg[1, 1]
    assert (m - 2) * 8 * 3 * vprob * (K + 1) ** 2 / (4 * M**2) > 90
    assert m + m * t / (1 - t) + max(map(abs, pb)) * m + max(map(abs, pa)) * m**2 + 1 < 4 * m
    assert 4 * m * J * 10**25 * 10**90 < 27**90
    if controls:
        print("PASS physical laws, likelihood bounds and frequency cutoff")
        return
    lam = normalizers(ref, m)
    for item in lam:
        print("log row normalizer", u.display(item, 23))
    r = box(F(1, 10**25))[1]
    rows = transform(m, M, J, K, K, half, laws, marg, unit, lam)
    norm = rare = report = early = boxgain = retained = zero
    for y in range(cutoff + 1):
        row = inverse(y, M, rows, unit, (-r, r))
        a, h, d, _, _, _, bp, bm, ep, em = row
        val, g, _, ratio = u.row_value(row[:6])
        assert -4 * S < g[0] <= g[1] < 4 * S
        assert S // 10**7 < ratio[0] <= ratio[1] < S - S // 10**7
        assert a[0] > 0 and h[0] > 0 and sub(a, h)[0] > 0
        mult = 1 if not y else 2
        density = scale(exp(g), mult)
        val = scale(val, mult)
        norm = add(norm, val)
        retained = add(retained, scale(a, mult))
        rare = add(rare, mul(density, h))
        report = add(report, mul(density, d))
        boxgain = add(boxgain, mul(density, weighted(ratio, bp, bm)))
        kl = weighted(ratio, ln(scale(ratio, 2)), ln(scale(sub(one, ratio), 2)))
        term = sub(weighted(ratio, ep, em), mul(a, add(g, kl)))
        early = add(early, mul(density, term))
    gain = ln(norm)
    rare, report, boxgain = [div(z, norm) for z in (rare, report, boxgain)]
    omission = add(gain, div(early, norm))
    low = add(gain, u.report_kl(rare))
    assert S < norm[0] <= norm[1] < 2 * S
    assert low[0] > 0 and boxgain[0] > low[1] and omission[1] < 0
    print("Gains and costs in nats per bank")
    for name, x in [
        ("retained B mass", retained),
        ("N", norm),
        ("ln N", gain),
        ("rare probability", rare),
        ("report refund", u.report_kl(rare)),
        ("late lower", low),
        ("upper from boxes", boxgain),
        ("report divergence", report),
        ("omission lower", omission),
        ("compulsory early lower", sub(omission, report)),
    ]:
        print(name, u.display(x, 19))

    extra = div(low, scale(u.LN2, flags))
    short = m == 350000
    claim = F("1.19374e-12" if short else "2.66238e-11")
    assert F(extra[0], S) > claim
    print("lower increment in ebits per flag", u.display(extra, 26))
    basey = div(log(F(6)), scale(u.LN2, 2))
    log3 = div(log(F(3)), u.LN2)
    for kind, gainbits in [("lower", extra), ("upper", div(boxgain, scale(u.LN2, flags)))]:
        y = add(basey, gainbits)
        direct = down(scale(y, 2), 5)
        split = down(add(log3, scale(y, 2)), 8)
        print(
            kind,
            "ebits per flag",
            u.display(y, 18),
            "direct slope",
            u.display(direct, 18),
            "split slope",
            u.display(split, 18),
        )
    assert y[1] * 6 < 5 * log3[0] and 3 * max(direct[1], split[1]) < log3[0]
    # The direct rate also has a quadratic term at fixed survival v=1/2.
    direct_half = down(add(scale(add(basey, extra), 2), div(log(F(10)), u.LN2)), 20)
    assert 6 * direct_half[0] > log3[1]
    print("direct lower at half survival", u.display(direct_half, 16))
    diluted = down(add(scale(low, 9), omission), 10)
    loss = sub(add(boxgain, omission), report)
    assert diluted[0] > 0 and loss[0] > 0
    print("lower at .9 H", u.display(diluted, 19))
    print("swap deficit against compulsory early, lower", u.display(loss, 19))

    # With extra disclosure, an ordinary neutral group restricts 9 entries to at most 7.
    assert (1 - (1 - w) / 4) / (1 - t) < F(4, 5)
    exceptional_log = add(add(log(F(3)), scale(one, 4)), scale(log(F(4, 5)), m))
    assert exceptional_log[1] < -1000 * log(F(10))[1]
    penalty = mul(box(1 - F(1, 10**1000)), log(F(9, 7)))
    deficit = add(sub(omission, boxgain), penalty)
    assert F(deficit[0], S) > F(239, 1000)
    print("disclosure deficit against omission, lower", u.display(deficit, 19))

    banks = 10**29
    span = add(
        add(scale(log(F(3)), flags), add(scale(one, 8), log(F(150 * 10**7)))),
        scale(log((1 + t) / (1 - t)), m),
    )
    assert span[1] < 2 * flags * u.LN2[0]
    bonus = F(1 if short else 25, 10**12)
    slack = F(19, 10**14)
    assert F(extra[0], S) - bonus - F(1, banks * flags) > slack
    assert banks * slack**2 / 2 > 1000
    supply = F(1, 10**13)
    assert banks * flags * supply**2 / 4 > 1000
    # B < .9 and .69 < ln(2) < 1. The fixed-target exponent per flag is below .91 nats.
    assert log(F(6))[1] * 5 < 9 * S and 69 * S < 100 * u.LN2[0] <= 100 * u.LN2[1] < 100 * S
    assert F(69, 100) * bonus - F(9, 10) * supply - F(3, banks * flags) > F(6, 10**13) * F(91, 100)
    print("PASS quartic report, timing, disclosure and finite error", flush=True)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--controls"]):
        raise SystemExit("Run without arguments or with --controls")
    for groups in configs:
        verify(groups, bool(sys.argv[1:]))
