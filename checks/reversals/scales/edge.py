"""Constants for the flat edge inequality at error at most .064."""

from fractions import Fraction as Q
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path
import sys


def require(ok, what):
    if not ok:
        raise ValueError(what)


def ternary():
    # Recover just the integer-three boxes from the dual-floor profile.
    blob = (Path(__file__).resolve().parent / "prof3.txt").read_bytes()
    require(
        sha256(blob).hexdigest()
        == "897c1f0a0ba71d5dccf40012c8df23f6521df416ea4fee1f8d27cb087c5a99bb",
        "ternary data",
    )
    M = 10**6
    data = iter(blob.splitlines())
    todo = [([0] * 3, [M] * 3)]
    lows = []
    while todo:
        a, b = todo.pop()
        while True:
            old = a[:], b[:]
            for i in range(3):
                a[i] = max(max(a[: i + 1]), M - sum(b) + b[i])
                b[i] = min(
                    min(b[i:]), M - sum(a) + a[i], (M - sum(a[:i]) + 2 - i) // (3 - i)
                )
            if any(x > y for x, y in zip(a, b)) or (a, b) == old:
                break
        if any(x > y for x, y in zip(a, b)):
            continue
        if any(
            k * a[-k] >= 640000
            and k * b[2] <= 1370000
            and (k == 3 or k * b[2 - k] <= 160000)
            and min(sum(b[:-k]), M - sum(a[-k:])) <= 150000
            for k in (1, 2, 3)
        ):
            continue
        record = next(data)
        if record == b".":
            _, i = max((y - x, i) for i, (x, y) in enumerate(zip(a, b)))
            t = (a[i] + b[i]) // 2
            require(a[i] <= t < b[i], "zero split")
            lower, upper = a[:], b[:]
            lower[i] = upper[i] = t
            todo.extend([(lower, b), (a, upper)])
        elif int(record.split()[0]) == 3:
            lows.append(a[0])
    require(
        next(data, None) is None and len(lows) == 469 and min(lows) >= 104167,
        "full three",
    )
    print("ternary full boxes", len(lows), "minimum millionths", min(lows))


def down(x):
    return Q(isqrt((x.numerator * 10**18) // x.denominator), 10**9)


def up(x):
    return down(x) + Q(1, 10**9)


def spectral():
    H, err, y = Q(".035"), Q(".064"), Q(".104167")
    bound, count, skip = Q(1), 0, 0
    for i in range(129):
        h, h1 = Q(i, 2000), Q(i + 1, 2000)
        for j in range(129 - i):
            c, c1 = Q(j, 2000), Q(j + 1, 2000)
            gap = max(0, down((1 - err) * h) - up((err - h - c) * c1)) ** 2
            count += 1
            if gap > H:
                skip += 1
                continue
            z2 = (err - c) / (1 - H)
            u = up(c1) + up(h1 * z2) + up(H - gap)
            v = down(y * (1 - z2)) - up((1 - y) * h1) * u / (1 - H)
            require(v > 0 and v * v >= Q(".0692"), "marginal")
            bound = min(bound, v * v)
    print(
        "spectral cells",
        count,
        "discarded",
        skip,
        "lower billionths",
        int(bound * 10**9),
    )


def phi_upper(v):
    # Degree eleven leaves a nonnegative remainder for either sign.
    return v / sum((v - 1) ** j / factorial(j) for j in range(12))


def scalar():
    H = Q(".035")
    require(phi_upper(Q(".7")) < 1 - H and phi_upper(Q("1.5")) < 1 - H, "outer regions")
    require(phi_upper(Q(".35") / Q(".041")) < Q(".01"), "small coordinate")
    require(Q(".99") * Q(".0692") - H * (Q("1.99") - H) == Q(".000083"), "determinant")
    for x in [Q(".041"), Q(".175")]:
        require(x * (1 - phi_upper(Q(".35") / x)) > H, "concave deficit")
    for t in [Q(".35"), Q(".5")]:
        v = phi_upper(Q(".8")) * (1 + (t - Q(".4")) / 2)
        v += phi_upper(Q("1.2")) * (1 - (t - Q(".4")) / 2)
        require(v < 2 - H, "uniform tangent")
    print("flat edge bounds passed")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 1:
        raise SystemExit("Use no arguments and enable assertions.")
    ternary()
    spectral()
    scalar()
