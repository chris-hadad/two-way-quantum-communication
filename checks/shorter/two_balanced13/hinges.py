"""Decode dense hinge records, signed charges and rare vertical exceptions."""

from functools import cache
from math import prod
from pathlib import Path
import gzip
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from first import ROOT, BASE, unpack
from direct import keys, digest, load, THRESHOLD

EXTRA = "c223242be71ad33df6700c177c2e6ea5eeaa44ed6110f837459ee100547cb49f"


@cache
def powers(k):
    if k in (11, 12):
        return load(k)[0]
    raw = (ROOT / "extra.json.gz").read_bytes()
    assert digest(raw) == EXTRA
    return dict(json.loads(gzip.decompress(raw)))[k]


def active(z):
    for i, x in enumerate(BASE["states"]([c for tag, c in z])):
        if sum(x) >= 4:
            for h, n in enumerate(x):
                if n:
                    yield i, h


def compact(z, W, E, wu, unit, tau):
    indexes = list(active(z))
    selected = {(s, i, h): v for s, i, h, v in E}
    assert len(selected) == len(E)
    coefficients = [selected.pop((s, i, h), 0) for s in range(4) for i, h in indexes]
    assert not selected
    return [wu, unit, tau, W, coefficients]


def expand(z, item):
    wu, unit, tau, w, coefficients = item
    assert wu > 0 and unit > 0 and unit % 8 == 0 and 0 <= tau <= 8
    assert len(w) == prod(c + 1 for tag, c in z)
    indexes = list(active(z))
    assert len(coefficients) == 4 * len(indexes)
    edges = []
    for pos, v in enumerate(coefficients):
        if v:
            s, index = divmod(pos, len(indexes))
            i, h = indexes[index]
            edges.append(
                [s, i, h, *[v * unit * max(0, j - tau) // 8 for j in range(9)]]
            )
    return [v * wu for v in w], edges


def evaluate(eng, k, z, item, g):
    w, e = expand(z, item)
    return eng.price(z, w, powers(k), e, g)


def required(k):
    if k not in (11, 12):
        return keys(k)
    rows = (
        gzip.decompress((ROOT / f"refine{k}.txt.gz").read_bytes()).decode().splitlines()
    )
    pending = [unpack(bytes.fromhex(row.split()[0])) for row in rows]
    assert sorted(set(pending)) == pending and all(
        int(row.split()[1]) < THRESHOLD for row in rows
    )
    return pending
