"""Exact first screens for mixed tuples at 16 and 17 flags."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from math import comb
from pathlib import Path
from runpy import run_path
import json

if not __debug__:
    raise SystemExit("Assertions required")
ROOT = Path(__file__).resolve().parent
field = run_path(str(ROOT / "fields.py"))
engine = field["mixed"]
powers = run_path(str(ROOT.parent / "mixed/powers.py"))
forms = run_path(str(ROOT.parent / "shortmixed/core.py"))
screen = forms["s"]
D = engine["D"]
assert D == screen["D"] == 10**8
FLOORS = {16: (-1770, 760, 2250, 3150), 17: (-1620, 840, 2360, 3200)}
PINS = json.loads((ROOT / "digests.json").read_bytes())


def read(name, path=ROOT):
    buf = (path / name).read_bytes()
    assert sha256(buf).hexdigest() == PINS[name], name
    return json.loads(buf)


def powers_only(n, m, terms):
    G = 256
    table = field["scalar"](n, m, 55, G)
    corrections = [[0] * (G + 1) for row in table]
    total = 0
    for p, row in terms:
        assert type(p) is int and 1 <= p <= 32 and len(row) == len(table)
        total += powers["charge"](n - m, m, row)
        limits = powers["bounds"](p, G)
        for out, w in zip(corrections, row, strict=True):
            for i, endpoint in enumerate(limits):
                out[i] += w * endpoint[w > 0]
    for j, (values, corr) in enumerate(zip(table, corrections, strict=True)):
        a, b = divmod(j, m + 1)
        total += (
            comb(n - m, a)
            * comb(m, b)
            * max(x - y // (D * D) for x, y in zip(values, corr, strict=True))
        )
    return total


def singles(n):
    savings = {}
    base = 55000 - 781 * n
    for m, samples, terms, edges in read(f"single{n}.json"):
        savings[m] = field["single"](n, m, samples, terms, edges)
    assert savings.keys() == {1, 2, 3}
    for m, terms in read(f"power{n}.json"):
        assert 4 <= m <= 7
        savings[m] = base * 250 - field["up"](powers_only(n, m, terms) * 10, 1 << n)
    assert savings.keys() == set(range(1, 8))
    with engine["Engine"]() as e:
        for m in [0, *range(8, n + 1)]:
            e.start(n, m, 55, 50 if m else 240, multiplier=970)
            score, paid = e.order([n - m, m], [0] * ((n - m + 1) * (m + 1)))
            assert paid == 0
            savings[m] = base * 250 - field["up"](score * 10, 1 << n)
    floors = FLOORS[n]
    assert all(savings[m] >= floors[min(3, m)] * 1000 for m in range(n + 1))
    b, a, c, d = floors
    assert min(b + 3 * a, 2 * b + 2 * c, 2 * b + d + a) >= 12
    print(
        n,
        "single savings in billionths",
        *(savings[k] for k in range(n + 1)),
        flush=True,
    )


@cache
def low(n, m):
    lam = F(97, 100)
    result = []
    for t in range(n - m + 1):
        for j in range(m + 1):
            V = F(4, 5) ** (n - m) * F(2, 5) ** m * F(3, 2) ** t * 4**j
            value = 0
            if lam * V <= 1:
                _, high = screen["logs"](V)
                value = max(0, (D * (lam * (V - 1) - high - F(55, 1000))) // 1)
            result.append(min(D // 5, value))
    return result


def geometry(n, key):
    if type(key) is int:
        return (n - key, key), ((0, 0), (0, 1))
    if len(key) == 3:
        return screen["face"](n, *key), ((0, 0, 0, 0), (0, 1, 0, 1), (0, 0, 1, 1))
    _, a, b, _, _ = key
    return forms["first_two"](key, n), (
        (0, 0, 0, 0, 0),
        (0, 0, 1, 1, a),
        (0, 1, 0, 1, b),
    )


def price_inputs(n):
    p = read(f"pairs{n}.json")
    pairs = {d: (score, w) for score, d, w in p}
    assert len(pairs) == len(p) == n + 1 and set(pairs) == set(range(n + 1))
    triangles = {}
    for name in ["triangles", "faces"]:
        for score, key, prices in read(f"{name}{n}.json"):
            assert tuple(key) not in triangles
            triangles[tuple(key)] = score, prices
    eligible = {key for key, z in screen["all_three"](n)}
    for key, z in screen["all_two"](n):
        d, a, b, u, v = key
        if (v, b) <= (d - a - v, b ^ a) and pairs[d][0] + 2 * FLOORS[n][1] < 12:
            eligible.add(key)
    assert triangles.keys() == eligible
    assert (
        min(v[0] for key, v in triangles.items() if len(key) == 3) + FLOORS[n][3] >= 12
    )
    return pairs, triangles


def first_prices(n):
    pairs, triangles = price_inputs(n)
    with engine["Engine"]() as e, engine["Engine"]() as h:
        e.start(n, 0, 55, 128, multiplier=970)
        h.start(n, 1, 55, 128, multiplier=970)
        for key, (target, W) in {**pairs, **triangles}.items():
            dims, signs = geometry(n, key)
            where = list(engine["states"](dims))
            lookup = dict(zip(where, W, strict=True))
            payment = None
            cost = 0
            for i, mask in enumerate(signs):
                worker = h if i == 2 and len(dims) == 5 else e
                prices = [
                    lookup[
                        tuple(
                            d - x if b else x
                            for d, x, b in zip(dims, v, mask, strict=True)
                        )
                    ]
                    for v in where
                ]
                score, paid = worker.order(dims, prices)
                if payment is None:
                    payment = paid
                assert payment == paid
                cost += score
            lhs = (55000 - 781 * n) * len(signs) * 25 * (1 << n) - (cost + payment)
            assert 2 * lhs >= (2 * target - 1) * 100 * (1 << n), (key, target)
        print(
            n,
            "pairs and triangles",
            len(pairs),
            len(triangles),
            "orderings",
            e.orderings + h.orderings,
            "cells",
            e.cells + h.cells,
            flush=True,
        )


def other_signature(key, special, flips):
    d, a, b, u, v = key
    assert sum(special) == 1 and len(flips) == 10
    i = special.index(1)
    sign = int(i in (2, 3) or (i == 4 and a))
    singleton = flips[i + 5]
    x = flips[0] + flips[1] + flips[4] * (1 - a)
    y = flips[2] + flips[3] + flips[4] * a
    y, singleton = min((y, singleton), (d - sign - y, singleton ^ sign))
    return d, sign, singleton, x, y


def rebates(n, key):
    z, signs = geometry(n, key)
    rows = []
    for x in engine["states"](z):
        caps = []
        for i, mask in enumerate(signs):
            v = [d - y if b else y for d, y, b in zip(z, x, mask, strict=True)]
            if i == 2 and len(z) == 5:
                caps.append(low(n, 1)[2 * sum(v[:-1]) + v[-1]])
            else:
                caps.append(low(n, 0)[sum(v)])
        rows.append(min(caps))
    return z, rows


def remaining(n, m, b, mark):
    pairs, triangles = price_inputs(n)
    out = set()
    floor = FLOORS[n]
    eligible = {
        key
        for key, (s, w) in triangles.items()
        if len(key) == 3 + 2 * b and s + floor[m] < 12
    }
    for key in sorted(eligible):
        if b and m == 2 and pairs[key[0]][0] + floor[1] + floor[2] > 12:
            continue
        initial = triangles[key][0] + floor[m]
        z, rows = rebates(n, key)
        for special, values in mark.score(z, m, rows, low(n, m)):
            for j, cost in enumerate(values):
                if initial + cost // (100 * (1 << n)) >= 12:
                    continue
                if b and m == 1:
                    other = other_signature(
                        key, special, forms["decode"](z, special, j)
                    )
                    assert other in triangles
                    if other < key or other not in eligible:
                        continue
                shape = forms["shape"](n, key, special, j)
                assert len(shape) <= 10
                out.add(shape)
    return out
