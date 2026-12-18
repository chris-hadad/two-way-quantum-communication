"""Exact first screens at fourteen copies. No numerical optimizer is required."""

from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import accumulate
from math import comb, prod
from pathlib import Path
from runpy import run_path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import scalar
from tables import negative_log, cases, executable, fair, job, run, say, table

ROOT = Path(__file__).resolve().parent
field = run_path(str(ROOT.parent / "midmixed/fields.py"))
mid = run_path(str(ROOT.parent / "midmixed/cover.py"))
screen = mid["screen"]
forms = mid["forms"]
N = 14
D = 10**8
LAMBDA = 975
FEE = 48
FLOOR = (-1730, 585, 1749, 2960)
C = (1000 * FEE - N * 781) * 250


@cache
def manifest():
    buf = (ROOT / "digests.json").read_bytes()
    assert (
        sha256(buf).hexdigest()
        == "be02f47b0210a5550068ed1d154c4bd1149302580d5ce9a2b3cf9354749ef076"
    )
    return json.loads(buf)


def read(name):
    # Both wire and decoded bytes are checked before use.
    pins = manifest()
    buf = (ROOT / name).read_bytes()
    packed, plain, length = pins[name]
    assert sha256(buf).hexdigest() == packed
    raw = gzip.decompress(buf)
    assert sha256(raw).hexdigest() == plain and len(raw) == length
    return json.loads(raw)


@cache
def scalar_table(m, f, G):
    return [
        scalar.rewards(N, m, t, j, G, f, LAMBDA)
        for t in range(N - m + 1)
        for j in range(m + 1)
    ]


def parameters(z, c):
    flag = 1 << (c - 1) if c else 0
    mask = sum(1 << i for i, (tag, count) in enumerate(z) if tag & flag)
    single = sum(
        1 << i for i, (tag, count) in enumerate(z) if c >= 2 and tag & (2 << c)
    )
    m = sum(count for i, (tag, count) in enumerate(z) if single >> i & 1)
    return m, mask, single


def orders(exe, records, f, G):
    roles = {parameters(z, c)[0] for z, cs, W in records for c in cs}
    package = []
    for m in sorted(roles):
        package.extend(table(m, m, G, f, n=N, lam=LAMBDA))
    for z, cs, W in records:
        assert all(0 <= a <= 31 and b > 0 for a, b in z) and sum(b for a, b in z) == N
        package.append(job([size for _, size in z], [parameters(z, c) for c in cs], W))
    prices = []
    for (z, cs, W), row in zip(records, run(exe, package), strict=True):
        assert row[0] == fair([b for a, b in z], W)
        prices.append(
            (1000 * f - N * 781) * 250 * len(cs) - scalar.ceil(10 * sum(row), 1 << N)
        )
    return prices


def certificate(z, cs, f, W, G, k, terms, edges):
    """Charged count walk with a fixed largest group. Costs use 1e-9 units."""
    sizes = [size for _, size in z]
    assert sum(sizes) == N and len(z) <= 10
    nodes = list(cases(sizes))
    assert len(nodes) == len(W) and min(W) >= 0
    cost = fair(sizes, W)
    by_vertex = dict(zip(nodes, W, strict=True))
    axis = sizes.index(max(sizes))
    r = sizes[axis]
    zero = [0] * (G + 1)
    for c in cs:
        m, mask, sg = parameters(z, c)
        assert not (sg >> axis & 1)
        powers = [q[1:] for q in terms if q[0] == c]
        add, sub, total = field["prepare"](N, m, powers, G)
        heights = scalar_table(m, f, G)
        price = {}
        for cand, index, h, *q in edges:
            if cand != c:
                continue
            assert 0 <= h < len(sizes) and h != axis and 0 <= index < len(nodes)
            assert len(q) == k + 1 and q == sorted(q) and q[0] == 0
            assert nodes[index][h] > 0 and (nodes[index], h) not in price
            price[nodes[index], h] = [
                ((G - u) * q[a] + u * q[a + 1]) // G
                for a, u in (divmod(i * k, G) for i in range(G))
            ] + [q[-1]]
        for fixed in nodes:
            if fixed[axis]:
                continue
            previous = zero
            for t in range(r + 1):
                v = field["move"](fixed, axis, t)
                j = sum(v[i] for i in range(len(z)) if (sg >> i) & 1)
                pair = sum(v) - j, j
                refund = heights[pair[0] * (m + 1) + j]
                w = by_vertex[field["flip"](v, z, c)]
                weight = comb(r, t)
                divisor = max(t, 1)
                groups = [(t, previous)] if t else []
                removed = zero
                for h, size in enumerate(sizes):
                    if h == axis:
                        continue
                    if v[h]:
                        groups.append(
                            (
                                v[h],
                                [divisor * weight * x for x in price.get((v, h), zero)],
                            )
                        )
                    if size > v[h]:
                        nxt = field["move"](v, h, 1), h
                        if nxt in price:
                            removed = [
                                a + (size - v[h]) * b
                                for a, b in zip(removed, price[nxt])
                            ]
                adjusted = [
                    (
                        count,
                        [x - divisor * weight * y for x, y in zip(values, sub[pair])],
                    )
                    for count, values in groups
                ]
                upper = field["advance"](adjusted, G, divisor)
                previous = list(
                    accumulate(
                        (
                            a + weight * (max(0, 10 * b - w) + d - e)
                            for a, b, d, e in zip(
                                upper, refund, add[pair], removed, strict=True
                            )
                        ),
                        max,
                    )
                )
            total += field["weight"](fixed, z) * previous[-1]
        cost += total
    return (1000 * f - N * 781) * 250 * len(cs) - scalar.ceil(cost, 1 << N)


def power_only(m, terms):
    G = 480
    r = N - m
    den = (2 * G) ** max(p for p, w in terms)
    total = 0
    for p, w in terms:
        assert 1 <= p <= 32 and len(w) == (r + 1) * (m + 1)
        total += scalar.obstacle(terms, r, m, p)[0]
    assert len(dict(terms)) == len(terms)
    for index, reward in enumerate(scalar_table(m, FEE, G)):
        t, j = divmod(index, m + 1)
        lower = [0] * (G + 1)
        for p, w in terms:
            mul = w[index] * (den // ((2 * G) ** p))
            for x in range(G + 1):
                basis = (
                    (2 * x) ** p
                    if mul <= 0
                    else min(
                        (2 * i + 1) ** (p - 1) * (p * 2 * x - (p - 1) * (2 * i + 1))
                        for i in (x - 1, x)
                        if 0 <= i < G
                    )
                )
                lower[x] += mul * basis
        residual = max(u - v // den for u, v in zip(reward, lower))
        total += comb(r, t) * comb(m, j) * residual
    return C - scalar.ceil(total * 10, 1 << N)


def singles(exe, individual, powers):
    score = {}
    for m, samples, terms, prices in individual:
        z = ((0, N - m), (16, m))
        G = 640 if m <= 2 else 512
        edges = [[3, t + (N + 1 - m) * j, 1, *v] for t, j, *v in prices]
        score[m] = certificate(
            z,
            (3,),
            FEE,
            [0] * ((N - m + 1) * (m + 1)),
            G,
            samples,
            [[3, *q] for q in terms],
            edges,
        )
    assert set(score) == set(range(5))
    for m, terms in powers:
        assert 5 <= m <= 8
        score[m] = power_only(m, terms)
    records = []
    for m in range(9, N + 1):
        shape = tuple((tag, num) for tag, num in [(0, N - m), (16, m)] if num)
        records.append((shape, (3,), [0] * ((N + 1 - m) * (m + 1))))
    score.update(enumerate(orders(exe, records, FEE, 60), 9))
    assert set(score) == set(range(N + 1))
    say("single floors in billionths", [score[m] for m in range(N + 1)])
    assert all(score[m] >= 1000 * FLOOR[min(m, 3)] for m in score)
    b, a, c, d = FLOOR
    assert min(b + 3 * a, 2 * b + 2 * c, 2 * b + a + d) > 10


def shapes(tag):
    if len(tag) == 1:
        (d,) = tag
        return ((0, N - d), (1, d))
    if len(tag) == 3:
        return tuple(enumerate(screen["face"](N, *tag)))
    return tuple(zip(forms["colors"](tag), forms["first_two"](tag, N), strict=True))


def costs(data):
    out = {}
    for score, key, W in data:
        assert tuple(key) not in out
        out[tuple(key)] = score, W
    return out


def basic(exe):
    individual, powers, pairs, faces, mixed, replaced = read("basic.json.gz")
    singles(exe, individual, powers)
    pairs = costs(pairs)
    faces = costs(faces)
    mixed = costs(mixed)
    assert set(pairs) == {(d,) for d in range(N + 1)}
    assert set(faces) == {k for k, z in screen["all_three"](N)}
    assert set(mixed) == {
        k
        for k, z in screen["all_two"](N)
        for d, a, b, u, v in [k]
        if (v, b) <= (d - a - v, b ^ a) and pairs[d,][0] + 2 * FLOOR[1] < 10
    }
    for G, items in ((164, pairs | faces), (156, mixed)):
        seq = [
            (
                tuple((a, v) for a, v in shapes(key) if v),
                range(2 if len(key) == 1 else 3),
                W,
            )
            for key, (score, W) in items.items()
        ]
        got = orders(exe, seq, FEE, G)
        for (key, (score, W)), value in zip(items.items(), got, strict=True):
            assert value >= 1000 * score, (key, score, value)
    for tag, score, data in replaced:
        z, f, k, W, terms, edges = data
        key = tuple(tag)
        assert f == FEE and list(map(tuple, z)) == [(a, v) for a, v in shapes(key) if v]
        assert certificate(z, range(3), f, W, 180, k, terms, edges) >= 1000 * score
        assert score > faces[key][0]
        faces[key] = score, None
    assert min(v for v, w in faces.values()) + FLOOR[3] >= 10
    say("base pairs, faces, mixed triples", len(pairs), len(faces), len(mixed))
    return pairs, faces, mixed


@cache
def low(m):
    out = []
    for t in range(N - m + 1):
        for j in range(m + 1):
            V = Fraction(2 ** (N + N - m - t) * 3**t * 4**j, 5**N)
            if V >= 1:
                out.append(0)
            else:
                lo, hi = (
                    max(
                        0,
                        min(
                            D // 5,
                            (
                                D
                                * (
                                    Fraction(LAMBDA, 1000) * (V - 1)
                                    - Fraction(FEE, 1000)
                                    + p
                                )
                            )
                            // 1,
                        ),
                    )
                    for p in negative_log(V)
                )
                assert lo == hi
                out.append(lo)
    return out


def dispatch(mark, pairs, tables, m, b):
    threshold = FLOOR[m]
    selected = {
        key
        for key, (floor, W) in tables.items()
        if floor + threshold < 10
        and (not b or pairs[key[0],][0] + threshold + FLOOR[1] < 10)
    }
    pending = set()
    for key in sorted(selected):
        z, signs = mid["geometry"](N, key)
        rows = []
        for v in cases(z):
            q = []
            for h, flips in enumerate(signs):
                x = tuple(
                    d - u if flip else u for u, d, flip in zip(v, z, flips, strict=True)
                )
                q.append(
                    low(1)[2 * sum(x[:-1]) + x[-1]] if b and h == 2 else low(0)[sum(x)]
                )
            rows.append(min(q))
        for e, vals in mark.score(z, m, rows, low(m)):
            for j, val in enumerate(vals):
                rebate = val // (100 * (1 << N))
                if tables[key][0] + threshold + rebate >= 10:
                    continue
                if b and m == 1:
                    other = mid["other_signature"](key, e, forms["decode"](z, e, j))
                    assert other in tables
                    if other < key or tables[other][0] + threshold + rebate >= 10:
                        continue
                shape = forms["shape"](N, key, e, j)
                assert len(shape) <= 10
                pending.add(shape)
    say(
        "class",
        m,
        b,
        "eligible",
        len(selected),
        "direct",
        len(pending),
        "states per origin",
        sum(prod(1 + v for tag, v in z) for z in pending),
    )
    return sorted(pending)


if __name__ == "__main__":
    with executable() as exe:
        pairs, faces, mixed = basic(exe)
    with screen["Mark"]() as mark:
        for b, tables in enumerate((faces, mixed)):
            for m in (1, 2):
                dispatch(mark, pairs, tables, m, b)
