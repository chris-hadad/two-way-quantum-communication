"""Verify the six- and seven-flag inequalities using freshly built solvers."""

import os
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from runpy import run_path
from subprocess import run
import sys

if not __debug__:
    raise RuntimeError("Assertions required")

HERE = Path(__file__).resolve().parent


def upper(x):
    """Rational upper bound on exp(x) by the first 45 terms and a tail."""
    assert abs(x) <= 4
    y = F(1)
    for i in range(44, 0, -1):
        y = 1 + x * y / i
    return y + F(4**45, factorial(45)) / (1 - F(4, 46))


def scalars(n):
    D = F(5, 2) ** n
    A, U = F("1.04"), F("2.92")
    if n == 6:
        rho, lo, hi, H = map(F, (".828", ".913", "1.05", "40.7"))
        t, w, rate = map(F, (".067", ".0634", ".144"))
        qs = [F("-.04")]
        rewards = [135, 110, 72, 42]
        assert all(F(5, 2) ** j < j * H for j in range(1, 7))
        assert D / lo < 268
    else:
        rho, lo, hi = map(F, (".844", ".935", "1.11"))
        H = rho / F(".01266")
        t, w, rate = map(F, (".0672", ".055", ".13"))
        qs = [F(0), F("-.012"), F("-.035")]
        rewards = [124, 104, 69, 41]
        assert D / lo < 660
    V = H / 4
    slope = rho / H
    assert upper(A + slope) < U < V / hi
    assert upper(2 * rho / lo) < 1 + 2 * V / hi
    assert 4 * rho / lo < 10
    # Use an upper bound on the lower scale in each scalar floor.
    # At h=1/2 the exponent must be paired with its own row's scale.
    for q in qs:
        z0 = lo if n == 6 else upper(q - F(5, 2) * slope)
        assert lo <= z0 <= hi
        b = rho / z0 - slope / 2
        assert b > F(1, 2) and 2 * upper(1 - q - 2 * b) < 1
        assert 4 * upper(1 - q - 4 * (rho / z0 - 10 * slope) / 10) < 10
    # Signed table increments and the positive partial step in line.h.
    unit = 10**14
    for sign in [-1, 1]:
        x = F(sign, 10000)
        base = unit + sign * 10**10 + 500000 + sign * 16 - int(sign < 0)
        assert unit * upper(x) < base + 1 and unit > base * upper(-x)
    assert upper(F(1, 10000)) < 1 + F(1, 10000) + F(1, 10**8)
    # Loss and incidence prices are paid by different terms of the deficit.
    for k, c in zip([400, 210, 100, 50], rewards, strict=True):
        assert F(c, 1000) < rate * (1 - upper(-F(k, 1000) / rate))
    assert (4 + upper(-2 * t)) * upper(F(".379") * t) < 5
    if n == 6:
        assert 2 * V / hi > 4 * U and 3 + V / hi - F(3, 4) > 4 * U
        assert U + upper(A - 1) * 3 / (rho / lo - 3 * slope) < V / hi
        assert hi * w / (6 * t) > rate
        delta = F(".005302707")
        assert 1 - upper(-F(".0062")) > (1 + hi * w / (6 * t)) * delta
        assert 1 - upper(-F(".0062")) > (1 + hi * w / (5 * t)) * F(".00515")
        assert delta > 6 * F(".000781")
        assert D * upper(-6 * F(".000781")) < 3**5
        # Four active names, mixed 2+2 and 4+0 splits. The cost without
        # the loss price vanishes even at the required average half mass.
        assert F(3, 4) * 2 + F(1, 4) * 4 == F(5, 2)
        assert F(3, 4) * F(1, 5) + F(1, 4) == F(2, 5)
        assert F(3, 4) * F(1, 2) * F(1, 5) * F(".135") > F(".0062")
    else:
        assert V / hi > 4 * U
        eta, fee = F(".26"), F(".0375")
        assert slope * D / 7 - rho < eta and rho > F(3, 4) * slope * D / 7
        assert 21 * upper(1 + fee) + D * upper(fee) / 4 < D
        assert upper(1 + fee) < V / rho
        assert upper(fee) - 1 < F(".038212")
        assert fee * (1 - 2 * F(".282561")) > F(".016307")
        assert hi * w / (7 * t) < rate
        # Two-name stress test. Omitting the concentration estimate and
        # increasing H to D/7 would leave too little on this local example.
        tail = F(1, 2) / (D - 2)
        assert tail * D + (1 - tail) * 2 == F(5, 2)
        target = F(".0034") + F(".009936") / 5
        assert tail * (1 + 6 * rho + F(".035")) < F(".005014") < target
        assert target < F(".0064") < tail * (1 - rho + slope * D)
        delta = F(".005467")
        assert delta == 7 * F(".000781") and D**6 * upper(-6 * delta) < 3**35
        for excess in [F(0), F(1, 2)]:
            g = F(".0034") + F(".009936") * excess
            saved = F(".016307") - F(".038212") * excess
            assert 1 - upper(-g) + eta * saved > (1 + rate + eta) * delta + F(".000006")
    print("scalar checks passed", n, flush=True)


# A split replaces vertex i on the first descent and j on the second.
# Reconstruct the exact starting domains and bisect the longest edges again.
def roots(row):
    unit = 120 << 45
    u = [tuple([unit // k] * k + [0] * (5 - k)) for k in range(1, 6)]
    if row is None:
        yield u
        return
    for index in (1, 3):
        t = u.copy()
        t[index] = tuple(unit * x // 6 for x in (2, 2, 1, 1, 0))
        if row in (1, 4):
            for j in range(1, 5):
                # Intersection with beta_1 = 2 beta_2.
                v = t[j]
                nums = [unit * (x + (v[0] if i == 0 else 0)) for i, x in enumerate(v)]
                assert all(x % (unit + v[0]) == 0 for x in nums)
                edge = tuple(x // (unit + v[0]) for x in nums)
                assert edge[0] == 2 * edge[1] and sum(edge) == unit
                if row == 1:
                    yield [edge, *t[1:]]
                t[j] = edge
        yield t


def check_tree(row, data, coverage):
    nodes, leaves, depth, *_ = coverage
    pending = [(root, 0) for root in roots(row)][::-1]
    assert nodes == 2 * leaves - len(pending)
    assert data.endswith(b"\n") and data.count(b"\n") == nodes
    count = deepest = sum_p = sum_w = 0
    for line in data.splitlines():
        assert pending
        simplex, d = pending.pop()
        assert d <= depth
        deepest = max(deepest, d)
        if line.startswith(b"s "):

            def length(edge):
                a, b = edge
                return sum((x - y) ** 2 for x, y in zip(simplex[a], simplex[b]))

            i, j = max(((i, j) for i in range(5) for j in range(i)), key=length)
            assert line == f"s {i} {j}".encode()
            sums = [x + y for x, y in zip(simplex[i], simplex[j])]
            assert all(x % 2 == 0 for x in sums)
            mid = tuple(x // 2 for x in sums)
            for v in (j, i):
                child = simplex.copy()
                child[v] = mid
                pending.append((child, d + 1))
        else:
            p, w = map(int, line.split())
            assert line == f"{p} {w}".encode()
            if row is None:
                assert -2030000 <= p <= 3360000 and 0 <= w <= 6340000
            else:
                assert -1266000 <= p <= 3900000 and 0 <= w <= 5500000
            # Equal weight on each root, halved at each bisection.
            sum_p += p << (depth - d)
            sum_w += w << (depth - d)
            count += 1
    assert (len(data), sum_p, sum_w) == TOTALS[row]
    assert not pending and count == leaves and deepest == depth


# Nodes, leaves, maximum depth, h intervals, trials, half evaluations, prices.
COVERAGE = {
    None: (27003, 13502, 36, 6251388, 8135204, 16615738, 10),
    4: (1064, 533, 11, 704844, 973845, 1172972, 35),
    3: (57786, 28894, 40, 21953200, 28559369, 39185638, 35),
    0: (107596, 53799, 40, 41493437, 51887708, 71934076, 35),
    1: (130446, 65228, 39, 48154728, 59697668, 83997115, 35),
}

# Bytes and the sum of each price over leaves with relative simplex volumes,
# scaled by two to the maximum depth. The C++ bounds certify each leaf.
TOTALS = {
    None: (242905, -78713857739520000, 28673356135296000),
    4: (9910, -952436000, 3099856000),
    3: (499381, -109126356436992000, 1695797884895232000),
    0: (922139, -340946903449600000, 1478331116908544000),
    1: (1148749, -792006722049280000, 3798707684376576000),
}


def traversal(directory, row):
    label = "six" if row is None else "row 1+2" if row == 1 else f"row {row}"
    cmd = [directory / "revsix"] if row is None else [directory / "revseven", str(row)]
    stop = run([*cmd, "--stop"], capture_output=True)
    assert (
        stop.returncode == 3
        and not stop.stdout
        and stop.stderr.startswith(b"unfinished 2 ")
    )
    result = run(cmd, capture_output=True, check=True)
    coverage = COVERAGE[row]
    status = " ".join([f"pass {label}", *map(str, coverage)])
    assert result.stderr == (status + "\n").encode()
    data = result.stdout
    check_tree(row, data, coverage)
    # Reject a truncation, a damaged split, an invalid price and even an
    # in-range one-digit change to a price.
    start = data.index(b"-1266000 " if row is not None else b"-2030000 ")
    for bad in (
        data[:-1],
        b"s 0 0" + data[5:],
        data[:start] + b"9" + data[start + 1 :],
        data[: start + 2] + b"0" + data[start + 3 :]
        if row is not None
        else data[: start + 3] + b"0" + data[start + 4 :],
    ):
        try:
            check_tree(row, bad, coverage)
        except (AssertionError, ValueError):
            continue
        raise RuntimeError("Damaged tree accepted")
    print(status, "bytes", len(data), flush=True)
    return coverage[1]


def verify(n, directory):
    assert directory.is_absolute() and directory.is_dir()
    for key in (
        "OPENBLAS_NUM_THREADS",
        "BLIS_NUM_THREADS",
        "MKL_NUM_THREADS",
        "OMP_NUM_THREADS",
        "OMP_THREAD_LIMIT",
        "NUMEXPR_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
    ):
        os.environ[key] = "1"
    scalars(n)
    run_path(str(HERE / f"physical{n}.py"))["physical"]()
    if n == 6:
        count = traversal(directory, None)
        print("PASS 6 finite alphabets", count, "leaves")
    else:
        run_path(str(HERE / "refund.py"))["refund"]()
        result = run([directory / "revcolumns"], check=True, capture_output=True)
        assert not result.stderr
        assert result.stdout == (
            b"6508883 138428 77391 10679958\n0 600000\n1 56000\n2 408000\n4 64000\n"
        )
        print("column counts and margins", result.stdout.decode(), end="", flush=True)
        count = sum(traversal(directory, row) for row in (4, 3, 0, 1))
        print("PASS 7 four answers", count, "leaves")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in {"6", "7"}:
        raise SystemExit("usage: python3 -IBS verify.py N DIRECTORY")
    verify(int(sys.argv[1]), Path(sys.argv[2]))
