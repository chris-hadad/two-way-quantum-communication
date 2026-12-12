"""Conditional enumeration for parity, keeping the recorded environment."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb
from eight import logs, subsets
from parity import UNIT, four, three


def weighted_entropy(weights):
    z = sum(weights)
    return sum(w * logs(z / w)[0] for w in weights)


def check(n, k, d):
    """Fix each announced subset by symmetry and multiply by its orbit size."""
    sites = frozenset(range(n))
    first = frozenset(range(d))
    f = n - d
    if k == 3:
        p = F(1, 50)
        prior = {1: 1 - p, 3: p}
        formula = three(d, f, p)
    else:

        def ratio(x, y):
            return F((x // 2 - 1) * (x - x // 2 - 1), 4 * comb(y, 2))

        m = {0: ratio(f, d), 2: F(2), 4: ratio(d, f)}
        prior = {i: z / sum(m.values()) for i, z in m.items()}
        a, x = four(d, f)
        b, y = four(f, d)
        formula = (x + y) / (a + b)
    rows = defaultdict(list)
    for s in subsets(sites, k):
        i = len(s & first)
        if i not in prior:
            continue
        w = prior[i] * comb(n, d) / (comb(n, k) * k * comb(k, i) * comb(n - k, d - i))
        for e in s:
            x = s - {e}
            odd = len(first & x) % 2
            if k == 3 and not odd:
                assert e in first
                rows[odd, None].append((s, x, e, i, w))
                continue
            h = first if k == 4 and odd else sites - first
            assert e in h
            r = len(h) // 2
            g = frozenset(sorted(h)[:r])
            m = len(s & h)
            assert m in (2, 4)
            if len(g & s) != m // 2:
                continue
            z = w * comb(len(h), r) / (comb(m, m // 2) * comb(len(h) - m, r - m // 2))
            lost = len(g & x) < len((h - g) & x)
            assert lost == (e in g)
            rows[odd, lost].append((s, x, e, i, z))
    gross = dephased = mass = F(0)
    for events in rows.values():
        A = Counter()
        E = Counter()
        Eby = defaultdict(Counter)
        pairs = set()
        for s, x, e, i, w in events:
            assert (x, e) not in pairs
            pairs.add((x, e))
            A[s] += w
            E[e] += w
            Eby[i][e] += w
            mass += w
        assert len(set(E.values())) == 1
        for record in Eby.values():
            assert set(record) == set(E) and len(set(record.values())) == 1
        # Distinct occupations correspond to orthogonal sender records.
        # The environment distributions are identical across these records.
        a = weighted_entropy(A.values()) - weighted_entropy(E.values())
        bonus = weighted_entropy([sum(w.values()) for w in Eby.values()])
        gross += a
        dephased += a - bonus
    assert mass == 1
    assert abs(gross - formula / UNIT) < F(1, 10**12)
    assert dephased < gross
    print(
        (n, k, d),
        "fixed-set paths",
        sum(map(len, rows.values())),
        "gross",
        float(gross),
        "dephased signed",
        float(dephased),
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    for triple in [
        (8, 3, 3),
        (10, 3, 4),
        (11, 3, 4),
        (8, 4, 4),
        (9, 4, 4),
        (11, 4, 5),
        (12, 4, 6),
    ]:
        check(*triple)
