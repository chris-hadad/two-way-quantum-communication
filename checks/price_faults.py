"""Bounded regression tests. Run python3 price_faults.py PATH_TO_VERTEX."""

from decimal import Decimal as R, getcontext
from pathlib import Path
from subprocess import run
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


if len(sys.argv) == 1:
    print("Fault tests require the compiled verifier. See the four-class commands.")
    raise SystemExit(0)
if len(sys.argv) != 2:
    raise SystemExit("Use price_faults.py PATH_TO_VERIFIER")

exe = str(Path(sys.argv[1]).resolve())
rows = Path(__file__).with_name("price-controls.txt").read_text().splitlines()


def invoke(data, rc, *terms, prices=False):
    result = run(
        [exe, *(["--prices"] if prices else []), "/dev/stdin"],
        input=data,
        text=True,
        capture_output=True,
        timeout=10,
    )
    output = result.stdout + result.stderr
    if (
        result.returncode != rc
        or "ACCEPT" in output
        or any(t not in output for t in terms)
    ):
        raise AssertionError((rc, terms, result.returncode, output))


def line(a):
    return " ".join(map(str, a)) + "\n"


invoke(rows[0], 0, "PRICES_ONLY row=1 masks=4096", prices=True)
invoke("\n".join(rows[1:]), 1, "REJECT mask=71 ", "REJECT mask=1075 ", prices=True)
invoke(rows[0], 1, "insufficient vertex bound at index 0")
for text, reason in [
    ("", "missing subtree"),
    ("0\n", "missing subtree"),
    ("5\n" * 56, "bad split"),
    ("6\n", "bad split"),
    ("-1\n", "bad token"),
    ("1\t2\n", "bad separator"),
    ("0\x00\n", "bad separator"),
    (rows[0] + " 1\n", "bad token"),
    ("9" * 30, "bad integer"),
    ("9" * 1025, "bad length"),
]:
    invoke(text, 1, reason)
for idx, value, reason in [
    (1, 31500000001, "bad tilt"),
    (5, 80000000000001, "bad beta"),
    (7, 0, "bad h"),
    (8, 123, "h row sum"),
]:
    a = rows[0].split()
    a[idx] = value
    invoke(line(a), 1, reason)

# Put each vertex just to either side of the required bound independently.
# The common all-below case reaches the price check and must fail there.
getcontext().prec = 60
scale = 10**12
log2, log3 = R(2).ln(), R(3).ln()
z, b, c = R(".0315"), R(".016"), R(".023")
gamma = R(".085")
constant = R(".003") * log3 + R(".002505")


def gain(*xs):
    return -gamma * ((12 + sum((-x / gamma).exp() for x in xs)) / 15).ln()


g0, g1, g3 = gain(z, z, z), gain(b, c, min(b, c)), gain(c, c, c)
beta = [
    int((constant + g0 - R(".0036") * log2 - R(".0085")) * scale) - 2,
    int((constant + g1) * scale) - 2,
]
beta.append(int(2 * (constant + log2 + g1) * scale) - beta[1] - 2)
beta.append(int((3 * (constant + log3) + 2 * g1 + g3) * scale) - sum(beta[1:]) - 2)
a = [int(x * scale) for x in (z, b, c)] + beta + rows[0].split()[7:]
invoke(line(a), 1, "insufficient prices at leaf 1 mask 0")
for u in range(4):
    f = a[:]
    f[3 + u] += 5
    invoke(line(f), 1, "insufficient vertex bound at index " + str(u))

# In the first child the vertex of higher index is replaced.
a[4] += 5
a[5:7] = [0, 0]
invoke("0\n" + line(a), 1, "record=2", "insufficient prices at leaf 1 mask 0")
invoke("1\n" + line(a), 1, "record=2", "insufficient vertex bound at index 1")
print(
    "PASS price controls, syntax, depth, vertex boundaries and first-child orientation"
)
