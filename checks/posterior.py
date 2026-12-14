"""Check the two discrepancy terms on joint physical probability laws."""

from collections import defaultdict
from itertools import combinations, product
from math import fsum, log

if not __debug__:
    raise SystemExit("Enable assertions.")

C = log(5 / 2) - 0.00130
TOL = 2e-11


def pmf(rows, names):
    columns = names.split()
    out = defaultdict(float)
    for p, row in rows:
        out[tuple(row[k] for k in columns)] += p
    return out


def kernel(rows, target, given):
    out = defaultdict(list)
    den = pmf(rows, given)
    for key, p in pmf(rows, given + " " + target).items():
        out[key[:-1]].append((key[-1], p / den[key[:-1]]))
    return out


def h(rows, target, given=""):
    def entropy(names):
        return -fsum(p * log(p) for p in pmf(rows, names).values())

    return entropy(target + " " + given) - entropy(given)


def info(rows, x, y, given=""):
    return h(rows, x, given) - h(rows, x, given + " " + y)


def close(x, y):
    assert abs(x - y) < TOL, (x, y)


def subset(v, indices):
    return tuple(v[i] for i in indices)


def original(case):
    # Five possible edges on four sites. Each marginal has entropy above C.
    edges = tuple(combinations(range(4), 2))[:-1]
    mixed = case == "mixed"
    raw = []
    for j, k in product(range(5), repeat=2):
        weight = 1 if case == "product" else (4 if j == k else 1)
        if mixed and (j - k) % 5 in (2, 3):
            continue
        a = (edges[j], edges[k])
        if mixed:
            # Revealing this low pair flags edge 0 at the first high site.
            a += ((int(j == 0), 4),)
        n = len(a)
        for x in product(*a):
            other = tuple(u + v - z for (u, v), z in zip(a, x))
            if case == "product":
                s = int(x[0] == 0)
                pw = (x[1] + 1) / 5
            else:
                s = int(x[0] == x[1])
                pw = (1 + (x[0] + 2 * x[1] + 3 * x[-1] + s) % 7) / 8
                if mixed and x[0] == 0 and x[1] == 0:
                    pw = 1e-10
            # A single random bit selects a tuple of singleton cuts.
            pr = (1 + (j + 3 * k + 2 * s) % 4) / 5
            for w, t in product((0, 1), repeat=2):
                r = tuple(pair[(t + s + j * k + i) % 2] for i, pair in enumerate(a))
                p = (weight / 2**n) * (pw if w else 1 - pw) * (pr if t else 1 - pr)
                d = dict(A=a, X=x, E=other, S=s, R=r, W=w, U=(s, w))
                for i in range(n):
                    for name in ("A", "X", "E"):
                        d[name + str(i)] = d[name][i]
                raw.append((p, d))
    total = fsum(p for p, _ in raw)
    return [(p / total, d) for p, d in raw]


def site_laws(rows, i, g):
    fresh = kernel(rows, "AG", "B")
    position = g.index(i)
    actual = []
    for p, d in rows:
        b = d["B"]
        for z, pz in fresh[b,]:
            v = (d["T"], d["EG"][:position], z[position + 1 :])
            actual.append(
                (
                    p * pz,
                    dict(
                        a=d["A"][i],
                        x=d["X"][i],
                        y=d["E"][i],
                        b=d["U"],
                        v=v,
                        z=z[position],
                    ),
                )
            )
    return actual


def one_site(rows, i):
    pa = pmf(rows, "a")
    px = pmf(rows, "x")
    pax = pmf(rows, "a x")
    pb = pmf(rows, "b")
    pv = pmf(rows, "v")
    pab = pmf(rows, "a b")
    pxb = pmf(rows, "x b")
    pbv = pmf(rows, "b v")
    pyv = pmf(rows, "y v")
    pabv = pmf(rows, "a b v")
    paxbv = pmf(rows, "a x b v")
    pzv = pmf(rows, "z v")
    pzbv = pmf(rows, "z b v")
    endpoint = {x: p for (x,), p in px.items()}
    channel = {(a, x): p / endpoint[x] for (a, x), p in pax.items()}
    refs = {(b, x): p / pb[b,] for (x, b), p in pxb.items()}
    q = {}
    for (b,) in pb:
        for (a,) in pa:
            q[b, a] = sum(refs.get((b, x), 0) * channel[a, x] for x in a)
    mixed = defaultdict(float)
    for (b, v), p in pbv.items():
        for (a,) in pa:
            mixed[v, a] += p * q[b, a] / pv[v,]
    # Evaluate each local premise directly on the original conditional laws.
    dpi = fsum(p * log(5 * p) for p in endpoint.values())
    dzp, dzm, g, orient = (defaultdict(float) for _ in range(4))
    for (z, v), p in pzv.items():
        zv = p / pv[v,]
        dzp[v] += zv * log(zv / pa[z,])
        dzm[v] += zv * log(zv / mixed[v, z])
    for (a, x, b, v), p in paxbv.items():
        assert v[0][1][i] in a  # The cut is fixed by v.
        y = sum(a) - x
        d = pyv[y, v] / pv[v,]
        joint = p / pbv[b, v]
        actual = p / pabv[a, b, v]
        ref = refs[b, x]
        expected = ref * channel[a, x] / q[b, a]
        # Cross-check the alternative reference orientation from the premise.
        denom = sum(refs.get((b, j), 0) / endpoint[j] for j in a)
        close(expected, ref / endpoint[x] / denom)
        g[v] += p / pv[v,] * (log(joint / (ref * d)) + log(actual))
        orient[v] += p / pv[v,] * log(actual / expected)
    values = {v: dpi + dzp[v] + dzm[v] + g[v] + orient[v] for (v,) in pv}
    assert min(values.values()) >= 0.00130 - TOL

    def average(terms):
        return fsum(p * terms[v] for (v,), p in pv.items())

    posterior = fsum(p * log((p / pb[b,]) / q[b, a]) for (a, b), p in pab.items())
    unprojected = fsum(
        p * log((p / pbv[b, v]) / q[b, z]) for (z, b, v), p in pzbv.items()
    )
    r = info(rows, "a", "b", "x")
    s = info(rows, "x", "v", "a b")
    t = info(rows, "z", "v", "b")
    err = r + s + t
    F = h(rows, "x y", "b v") - h(rows, "y", "v") + info(rows, "z", "b", "v")
    loss = unprojected - average(dzm)
    close(dpi + average(dzp) + average(g), log(5 / 2) - F + err)
    close(average(orient), r + s - posterior)
    close(unprojected, t + posterior)
    close(F, log(5 / 2) + 2 * err - loss - average(values))
    assert min(loss, posterior, r - posterior) >= -TOL
    assert F <= C + 2 * err + TOL
    return dict(
        F=F,
        err=err,
        posterior=posterior,
        orient=average(orient),
        mixture=average(dzm),
        loss=loss,
        count=len(values),
        minimum=min(values.values()),
        excess=average(dzm) - t,
    )


def generate(case):
    source = dict(near="product", permuted="mixed").get(case, case)
    rows = original(source)
    if case == "near":
        # Perturb only the prior, leaving all orientation and observation kernels intact.
        rows = [(p * (1.003 if d["A"][0] == d["A"][1] else 1), d) for p, d in rows]
        total = fsum(p for p, _ in rows)
        rows = [(p / total, d) for p, d in rows]
    if case == "permuted":
        # The low site now separates the high sites, which are in reverse order.
        for _, d in rows:
            for k in ("A", "X", "E", "R"):
                d[k] = subset(d[k], (1, 2, 0))
                if k != "R":
                    for j, value in enumerate(d[k]):
                        d[k + str(j)] = value
    return rows


def verify(case):
    rows = generate(case)
    n = len(rows[0][1]["A"])
    g = tuple(i for i in range(n) if h(rows, f"X{i}", f"E{i}") > C)
    low = tuple(i for i in range(n) if i not in g)
    assert g == ((0, 2) if case == "permuted" else (0, 1))
    for _, d in rows:
        d["XL"] = subset(d["X"], low)
        j = d["S"], subset(d["A"], low), d["XL"]
        d.update(J=j, B=(j, d["W"]), T=(j, d["R"]))
        for k in ("A", "X", "E"):
            d[k + "G"] = subset(d[k], g)

    def tc(k, cond=""):
        return sum(h(rows, k + str(i), cond) for i in range(n)) - h(rows, k, cond)

    D = tc("X", "U") + tc("A") - tc("X")
    cost = info(rows, "X", "W", "A S")
    retained = info(rows, "XG", "W", "A S XL")
    lhs = h(rows, "X", "E S R")
    high = h(rows, "XG", "EG T")
    assert lhs <= high + len(low) * C + TOL
    assert retained <= cost + TOL
    fresh = kernel(rows, "AG", "B")
    joint = [(p * pz, dict(d, Z=z)) for p, d in rows for z, pz in fresh[d["B"],]]
    fresh_gain = info(joint, "Z", "W", "T") - info(rows, "AG", "W", "T")
    site_base = 0
    results = []
    for i in g:
        actual = site_laws(rows, i, g)
        results.append(one_site(actual, i))
        site_base += h(actual, "x y", "b v")
    chain_gain = site_base - h(rows, "XG EG", "B T")

    def total(k):
        return fsum(d[k] for d in results)

    assert min(fresh_gain, chain_gain) >= -TOL
    close(total("F") + retained - high, fresh_gain + chain_gain)
    assert total("err") <= D + TOL
    assert high <= retained + len(g) * C + 2 * total("err") + TOL
    assert lhs <= cost + n * C + 2 * D + TOL
    if case == "product":
        close(D, 0)
        close(total("err"), 0)
    if case == "near":
        assert 1e-9 < D < 1e-5
    if case in ("mixed", "permuted"):
        assert cost > retained + 0.02 and 0.0096 < total("posterior") < 0.0097
    print(
        f"{case}  high indices={g}  local premises={int(total('count'))}"
        f"  minimum={min(d['minimum'] for d in results):.10g}"
    )
    print(
        f"  D={D:.10g}  sum e={total('err'):.10g}  posterior={total('posterior'):.10g}"
        f"  orientation={total('orient'):.10g}  mixture={total('mixture'):.10g}"
        f"  loss={total('loss'):.10g}"
    )
    print(
        f"  max site mixture minus t={max(d['excess'] for d in results):.10g}"
        f"  lhs={lhs:.10g}  cost={cost:.10g}  2D={2 * D:.10g}"
    )
    return max(d["excess"] for d in results)


if __name__ == "__main__":
    print(f"tolerance={TOL}")
    excesses = [
        verify(case) for case in ("product", "near", "correlated", "mixed", "permuted")
    ]
    assert max(excesses) > 1e-6
    print("All linear checks passed.")
