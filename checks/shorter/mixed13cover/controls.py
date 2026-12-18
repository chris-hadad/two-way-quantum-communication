"""Small direct comparisons and restart controls for one balanced label."""

from itertools import accumulate, product
from math import comb, prod
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory
import subprocess

ROOT = Path(__file__).resolve().parent
verification = run_path(str(ROOT / "verify.py"))
direct, screen, prices = (verification[k] for k in ("direct", "screen", "charges"))
field = prices["field"]
D = 10**8


def literal_codes(z, word):
    counts = [0] * 4
    offset = 0
    for code, size in z:
        for _ in range(size):
            bit = (word >> offset) & 1
            for c in range(4):
                if bit ^ ((2 * code >> c) & 1):
                    counts[c] += 32 if code & (32, 64, 8, 16)[c] else 1
            offset += 1
    return counts


def ranks():
    for x, s in [((2, 2, 5, 3), (1,)), ((1, 6, 2, 2), (1, 3))]:
        dims = screen["axes"](x, s)
        for m in (1, 2):
            candidates = list(screen["prior"]["marks"](dims, m))
            special = candidates[len(candidates) // 2]
            size = prod(v + 1 for v in screen["prior"]["split"](dims, special))
            for k in (size // 3, size - 1):
                z = screen["geometry"](x, s, special, k)
                matrices = screen["masks"](z)
                sets = [
                    screen["shifted"](screen["base_mask"](mask, 6, 8), reverse)
                    for reverse, mask in matrices
                ]
                for word in range(8192):
                    a = literal_codes(z, word)
                    assert a[0] == word.bit_count()
                    for i, (sign, mask) in enumerate(matrices):
                        value = word ^ sign
                        j = (value & mask).bit_count()
                        t = value.bit_count() - j
                        assert a[i + 1] == 32 * j + t
                        assert ((sets[i] >> word) & 1) == (
                            j == mask.bit_count() and 6 <= t <= 8
                        )
    # A rank fee can overlap two other prices on the same orientation.
    for a, b, c, d in product((0, 5, 8, 10), repeat=4):
        vals = [a, b, c, d]
        full = sum(vals) - max(vals)
        assert full == min(a, b) + min(max(a, b), c) + min(max(a, b, c), d)
    print("Binary word comparisons", 8 * 8192, "overlap checks", 4**4)


def brute_mark():
    trials = 0
    with screen["prior"]["Mark"]() as checker:
        for z, special in [((0, 0, 0, 12), (1,)), ((2, 3, 4, 2), (2, 3))]:
            dims = screen["axes"](z, special)
            for m in [1, 2]:
                rows = screen["triple_data"](z, special, True)[0]
                levels = [screen["prior"]["low"](13, s, 45) for s in [0, 1, 1, m]]
                batch = checker.score(dims, m, rows, levels[3])
                e, computed = batch[len(batch) // 2]
                for j in [0, len(computed) // 3, len(computed) - 1]:
                    shape = screen["geometry"](z, special, e, j)
                    amount = 0
                    for word in range(8192):
                        a = literal_codes(shape, word)
                        amount += min(
                            L[(x % 32) * (h + 1) + x // 32]
                            for L, x, h in zip(levels, a, [0, 1, 1, m], strict=True)
                        )
                    assert amount == computed[j]
                    trials += 1
    print("Common-cube transform checks", trials)


def python_order(z, W, c, grid, terms):
    """Raw rows with no memoization, from the signed interval oracle."""
    dims = [v for code, v in z]
    mask = (32, 64, 8, 16)[c]
    m = sum(size for code, size in z if code & mask)
    extra, sub, total = field["prepare"](13, m, terms, grid)
    heights = prices["base"]["scalar"](13, m, 160, grid)
    table = dict(zip(field["states"](dims), W, strict=True))
    scores = {}
    for state in table:
        k = sum(state)
        j = sum(v for v, (code, _) in zip(state, z, strict=True) if code & mask)
        label = (k - j, j)
        rate = heights[(k - j) * (m + 1) + j]
        fee = table[field["flip"](state, z, c)]
        mult = comb(13, k)
        groups = []
        for axis, n in enumerate(state):
            if n:
                prev = scores[field["move"](state, axis, -1)]
                groups.append(
                    (
                        n,
                        [
                            a - k * mult * (y // 10)
                            for a, y in zip(prev, sub[label], strict=True)
                        ],
                    )
                )
        continued = field["advance"](groups, grid, max(1, k))
        scores[state] = list(
            accumulate(
                [
                    x + mult * (max(0, v - fee) + field["up"](w, 10))
                    for x, v, w in zip(continued, rate, extra[label], strict=True)
                ],
                max,
            )
        )
    return scores[tuple(dims)][-1], total


def engines():
    powers, other, table = verification["read"]("profiles.json.gz")
    lookup = dict(table)
    with direct["Direct"]() as check, verification["vertical"]["Signed"]() as signed:
        for z in [((0, 2), (3, 10), (93, 1)), ((3, 11), (20, 1), (93, 1))]:
            m = sum(d for a, d in z if a & 16)
            T = powers if m == 1 else other
            dims = [d for _, d in z]
            count = prod(d + 1 for d in dims)
            for g in (6, 15):
                for charged in (True, False):
                    U = T if charged else []
                    check.start(m, g, U, table)
                    W = [(i * 1234567 + 3578) % 16000000 for i in range(count)]
                    if m == 1:
                        W = []
                        for state in field["states"](dims):
                            word = offset = 0
                            for t, size in zip(state, dims, strict=True):
                                word |= ((1 << t) - 1) << offset
                                offset += size
                            digits = literal_codes(z, word)
                            key = direct["forms"]["code"](
                                [digits[0], *sorted(digits[1:])]
                            )
                            W.append(lookup.get(key, 1200) * 5000)
                    got = check.batch([(z, W)])[0]
                    if m == 1:
                        assert check.batch([(z, 0)])[0] == got
                    total = sum(
                        w * field["weight"](v, z)
                        for v, w in zip(field["states"](dims), W, strict=True)
                    )
                    payment = 0
                    for c in range(4):
                        score, price = python_order(
                            z, W, c, g, [x[1:] for x in U if x[0] == c]
                        )
                        total += score
                        payment += price
                    total += field["up"](payment, 10)
                    assert got == 160000000 - 781000 * 13 - field["up"](
                        10 * total, 8192
                    )
            R = [10 * x for x in W]
            edges = []
            axis = dims.index(max(dims))
            for i, x in enumerate(field["states"](dims)):
                for h, v in enumerate(x):
                    if v and h != axis and i % 3 == 0:
                        edges.append([i % 4, i, h, 0, 200000, 600000, 600000])
            assert signed.four([z, 160, 3, R, T, edges], 24) == direct["vertical"](
                z, R, T, edges, 24, 3
            )
        for exe, msg in [
            (check.exe, "13 1"),
            (check.exe, "0 1"),
            (signed.exe, "3 0 1"),
        ]:
            bad = subprocess.run([exe], input=msg, text=True, capture_output=True)
            assert bad.returncode != 0
    print("Eight direct and two vertical agreements, three failure controls")


def recovery():
    with TemporaryDirectory() as path:
        dest = Path(path)
        name = "profiles.json.gz"
        try:
            verification["read"](name, dest)
            raise RuntimeError("Missing input accepted")
        except FileNotFoundError:
            pass
        (dest / name).write_bytes(b"corrupt")
        try:
            verification["read"](name, dest)
            raise RuntimeError("Corrupt input accepted")
        except AssertionError:
            pass
        (dest / name).write_bytes((ROOT / name).read_bytes())
        assert verification["read"](name, dest) == verification["read"](name)
    print("Rank profile restored and reloaded")


if __name__ == "__main__":
    ranks()
    brute_mark()
    engines()
    recovery()
