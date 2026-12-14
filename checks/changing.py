"""Small direct law checks of the proof. Pure Python, one process, no inputs."""

from collections import defaultdict
from itertools import combinations, product
from math import log, prod, sqrt

if not __debug__:
    raise SystemExit("This checker requires assert statements. Run without -O.")


def entropy(values):
    return -sum(p * log(p) for p in values if p > 0)


def binary(p):
    return entropy([p, 1 - p])


def phi(u):
    v = min(max(0, u), 0.8)
    return binary(v) + v * log(4)


def H(law, *fields):
    mass = defaultdict(float)
    for row, p in law:
        mass[tuple(row[k] for k in fields)] += p
    return entropy(mass.values())


def C(law, x, *given):
    return H(law, x, *given) - H(law, *given)


def info(law, x, y, *given):
    return C(law, x, *given) - C(law, x, y, *given)


def check_le(a, b):
    assert a <= b + 1e-9, (a, b)


def separates(mask, edge):
    return sum(x in mask for x in edge) == 1


def trial(name, n, defect, dependence):
    # N is a triangle. B is an isolated edge. A light bridge can join them.
    # The visible test has two disjoint bipartite components.
    triangle = name == "mixed"
    balanced = name == "exact"
    visible = name == "visible"
    linked = name == "linked"
    fixed_signal = balanced or visible or linked
    t = 0.03
    base = {(0, 1): 0.24, (0, 2): 0.2, (1, 2): 0.26, (3, 4): 0.3} if triangle else {
        (a, b): 1 / 6 for a in (0, 1) for b in (2, 3, 4)
    }
    if visible:
        base = {(0, 2): 0.5, (1, 3): 0.25, (1, 4): 0.25}
    law = []
    prepared = []
    average = defaultdict(lambda: defaultdict(float))
    light = 0
    for j in range(2):
        shift = 0 if fixed_signal else j

        def move(x):
            return (x + shift) % 5

        def pair(edge):
            return tuple(sorted(map(move, edge)))

        def label(x):
            y = (x - shift) % 5
            if visible:
                return min(3, y)
            return max(2, y) if triangle else int(y >= 2)

        def kind(edge):
            if edge == bridge:
                return "light"
            if triangle and edge != pair((3, 4)):
                return "N"
            return "B"

        weights = {pair(a): p * (1 - defect) for a, p in base.items()}
        bridge = pair((2, 3) if triangle else (0, 1))
        if defect:
            weights[bridge] = defect
        assert all((p < t) == (kind(a) == "light") for a, p in weights.items())
        for a in product(weights, repeat=n):
            pa = (1 - dependence) * prod(weights[e] for e in a)
            if len(set(a)) == 1:
                pa += dependence * weights[a[0]]
            if visible:
                # The component is shared, with independent edges inside it.
                if len({edge[0] for edge in a}) != 1:
                    continue
                pa *= 2 ** (n - 1)
            k = tuple(map(kind, a))
            light += pa * k.count("light") / 2
            fixed = (move(3),) if triangle else tuple(sorted([move(0), move(1)]))
            prepared.append((j, a, k, pa / 2, fixed))
            for bits in product(range(2), repeat=n):
                x = tuple(edge[b] for edge, b in zip(a, bits))
                e = tuple(edge[1 - b] for edge, b in zip(a, bits))
                d = tuple(map(label, x))
                # Bob's law uses X alone. Include a noisy, nonlocal report.
                report = tuple(int(v < 2) for v in x)
                signals = [(report, 1)] if fixed_signal else [
                    (report, 0.91), ((sum(x) % 2,), 0.09)
                ]
                for s, ps in signals:
                    # Alice uses every edge, her own coin and Bob's report.
                    coin = int(sum(map(sum, a)) % 7 == 0)
                    responses = [((fixed,) * n, 1)] if fixed_signal else [
                        (tuple((edge[(s[i % len(s)] + coin + c) % 2],)
                               for i, edge in enumerate(a)), pc)
                        for c, pc in [(0, 0.76), (1, 0.24)]
                    ]
                    for r, pr in responses:
                        assert all(map(separates, r, a))
                        row = dict(j=j, a=a, x=x, e=e, d=d, s=s, r=r)
                        prob = pa * ps * pr / 2 ** (n + 1)
                        for i in range(n):
                            row[i, "u"] = (s, d, x[:i], e[i + 1:])
                            for key in ("a", "x", "e", "r", "d"):
                                row[i, key] = row[key][i]
                            row[i, "nx"] = x[i] if k[i] == "N" else -1
                            average[i, j, a[i]][r[i]] += prob
                        law.append((row, prob))

    # Reconstruct the pre-orientation kernel independently of the realized X.
    fresh = []
    for j, a, k, pj, fixed in prepared:
        kernels = []
        for i, edge in enumerate(a):
            m = average[i, j, edge]
            if k[i] == "N":
                kernels.append([(r, p / sum(m.values())) for r, p in m.items()])
            else:
                kernels.append([(fixed if k[i] == "B" else (edge[0],), 1)])
        for choices in product(*kernels):
            r = tuple(v[0] for v in choices)
            assert all(map(separates, r, a))
            for bits in product(range(2), repeat=n):
                x = tuple(edge[b] for edge, b in zip(a, bits))
                e = tuple(edge[1 - b] for edge, b in zip(a, bits))
                row = dict(j=j, e=e, x=x, r=r)
                for i in range(n):
                    for key in ("x", "e", "r"):
                        row[i, key] = row[key][i]
                fresh.append((row, pj * prod(v[1] for v in choices) / 2**n))
    for data in (law, fresh):
        assert abs(sum(p for _, p in data) - 1) < 1e-10
    T = sum(C(law, (i, "a"), "j") for i in range(n)) - C(law, "a", "j")
    L = info(law, "x", "s", "e")
    gamma = reverse = residual = z = local = earlier = 0
    for i in range(n):
        u, x, e, r, a, d = ((i, key) for key in ("u", "x", "e", "r", "a", "d"))
        reverse += info(law, u, e, x, "j")
        gamma += info(law, u, x, e, d, "j")
        residual += info(law, u, x, d, "j")
        z += info(law, (i, "nx"), r, a, "j")
        local += C(law, x, e, r, "s", "j")
        earlier += C(fresh, x, e, r, "j")
    Y = C(law, "x", "e", "s", "r")
    witness = C(fresh, "x", "e", "r")
    check_le(reverse, T)
    check_le(gamma + reverse, L + 2 * T)
    check_le(z, info(law, "x", "s", "d", "j"))
    check_le(info(law, "x", "s", "d", "j"), residual)
    check_le(residual, 640 * max(0, gamma + reverse) / t)
    penalty = n * (phi(light / n) + phi(sqrt(max(0, z) / (2 * n))))
    check_le(local, earlier + penalty)
    check_le(earlier, witness + T)
    check_le(Y, witness + T + penalty + C(law, "j", "e"))
    check_le(witness, n * log(6) / 2)
    if balanced:
        assert abs(Y - n * log(6) / 2) < 1e-10
        assert abs(info(law, "x", "s", "a") - n * log(2)) < 1e-10
        assert abs(L) < 1e-10
    if triangle:
        assert z > 0.001 and reverse > 0.001, (z, reverse)
    print(f"{name:6} n={n} T={T:.7f} L={L:.7f} gamma_sum={gamma + reverse:.7f}"
          f" z={z:.7f} Y={Y:.7f} witness={witness:.7f}")

    # Independently expand the reverse entropy budget and the exact fresh gap.
    tx = sum(C(law, (i, "x"), "j") for i in range(n)) - C(law, "x", "j")
    te = sum(C(law, (i, "e"), "j") for i in range(n)) - C(law, "e", "j")
    xi = T - tx
    reverse_budget = (sum(C(law, (i, "e"), (i, "x"), "j") for i in range(n))
                      - C(law, "e", "x", "j"))
    assert abs(te - tx) < 1e-9
    assert abs(reverse_budget - xi) < 1e-9
    check_le(reverse, xi)
    check_le(gamma + reverse, L + 2 * xi)

    def fresh_tc(*keys):
        parts = sum(H(fresh, "j", *((i, k) for k in keys)) for i in range(n))
        return parts - H(fresh, "j", *keys) - (n - 1) * H(fresh, "j")

    fresh_gap = earlier - C(fresh, "x", "e", "r", "j")
    ter = fresh_tc("e", "r")
    assert abs(fresh_tc("x", "e", "r") - T) < 1e-9
    assert abs(fresh_gap - (T - ter)) < 1e-9
    check_le(te, ter)
    check_le(0, fresh_gap)
    check_le(fresh_gap, xi)
    check_le(earlier, witness + xi)
    check_le(Y, witness + xi + penalty + C(law, "j", "e"))
    eta = max(0, L + 2 * xi) / n
    uniform_penalty = n * (phi(10 * t) + phi(sqrt(320 * eta / t)))
    check_le(penalty, uniform_penalty)
    check_le(Y, witness + xi + uniform_penalty + C(law, "j", "e"))
    if dependence > 0:
        assert 1e-6 < xi < T - 1e-6
        assert reverse > 1e-6 and fresh_gap > 1e-6
    if linked:
        assert abs(fresh_gap - xi) < 1e-9
    if visible:
        assert abs(T - (n - 1) * log(2)) < 1e-9 and abs(xi) < 1e-9
        assert abs(Y - n * log(2) / 4) < 1e-9
    print(f"{name:7} tx={tx:.7f} xi={xi:.7f} reverse={reverse:.7f}"
          f" fresh_gap={fresh_gap:.7f} ter={ter:.7f}")


def block_test():
    edges = list(combinations(range(5), 2))
    law = []
    for a, b in product(edges, repeat=2):
        p = (0.75 / 100 + 0.25 * (a == b) / 10) / 4
        for i, j in product((0, 1), repeat=2):
            row = dict(edges=(a, b), e=(a[1-i], b[1-j]), x=(a[i], b[j]), a=a, b=b)
            law.append((row, p))
    assert abs(sum(p for _, p in law) - 1) < 1e-10
    for key in ("edges", "x"):
        reached = {law[0][0][key]}
        while True:
            outputs = {r["e"] for r, _ in law if r[key] in reached}
            bigger = {r[key] for r, _ in law if r["e"] in outputs}
            if reached == bigger:
                break
            reached = bigger
        assert reached == {r[key] for r, _ in law}
    pair_cost = info(law, "a", "b")
    per_site = C(law, "x", "e") / 2
    assert pair_cost > 0
    assert per_site >= 13 * log(4) / 16 > log(6) / 2
    print(f"blocks pair_cost={pair_cost:.7f} H(X|E)/n={per_site:.7f}")


if __name__ == "__main__":
    trial("exact", 2, 0, 0)
    trial("noisy", 2, 0.008, 0.05)
    trial("mixed", 3, 0.012, 0.22)
    trial("linked", 2, 0, 0.65)
    trial("visible", 3, 0, 0)
    block_test()
