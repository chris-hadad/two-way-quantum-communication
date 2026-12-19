"""Join the proved length bounds and compare both physical slopes. Nats until conversion."""

from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
RATE = F(781, 10**6)
J = F(40001, 10000)


def ln(t):
    z = (t - 1) / (t + 1)
    assert F(0) <= z <= F(1, 2)
    s = 2 * sum(z**i / i for i in range(1, 62, 2))
    return s, s + 2 * z**63 / (63 * (1 - z**2))


def upper(v):
    return -(-v * 10**12 // 1)


def credit():
    lo2, hi2 = ln(F(2))
    lo3, hi3 = ln(F(3))
    lo5, hi5 = ln(F(5, 2))
    threshold = lo3 / (3 * hi2)
    gap = hi5 - F(5, 6) * lo3
    assert F(".00078049131") < lo5 - F(5, 6) * hi3 < gap < F(".00078049132") < RATE
    bits = (hi5 - RATE) / lo2
    direct = 2 * bits / 5
    split = hi3 / (8 * lo2) + bits / 4
    assert bits < F("1.320801351")
    assert direct < F(".528320541") < split < F(".528320651") < F(".5283208335") < threshold
    assert F("42.26566668") < 32 * 5 * lo3 / (6 * hi2) < 32 * 5 * hi3 / (6 * lo2) < F("42.26566670")
    print("Per flag, direct, split upper trillionths", *map(upper, (bits, direct, split)))
    print("Three-rail lower trillionths", threshold * 10**12 // 1)


def join():
    # The cases at 1..6 are inherited. Run answer_lengths.py for the earlier proof.
    known = set(range(1, 7))
    for face in ({22}, {23}, {24}, {25, 26}, {27, 28, 30}, {29, 31}, set(range(32, 300))):
        assert not known.intersection(face)
        known.update(face)
    # Only the full calculations in four_answers.py establish 13 through 21.
    shorter = set(run_path(str(HERE / "four_answers.py"))["MIXED"])
    assert shorter == set(range(13, 22)) and known.isdisjoint(shorter)
    known.update(shorter)
    earlier_gap = sorted(set(range(1, 300)) - known)
    assert earlier_gap == list(range(7, 13))
    for n, fee, bound in [(29, 889, 16510771), (31, 924, 16807414)]:
        assert F(fee, 10000) - J * F(bound, 10**9) > RATE * n
    # Use the lower slack at J=4 and the original bound on the mean charge
    # to certify the extra .0001 for an arbitrary finite alphabet.
    tail = run_path(str(HERE / "drift_tail.py"))
    drift = min(tail["finite"](n)[0] for n in range(32, 150))
    quadratic = min(tail["quadratic"](n)[0] for n in range(150, 300))
    assert drift >= F(8642063, 10**12) > (J - 4) * F(".18") / 4
    assert quadratic >= F(10409833669, 10**12) > (J - 4) / 8
    assert F(1, 2) - J * F(".949")**56 > 300 * RATE
    rho = F(".99494")
    assert rho < 1 - RATE / 2 and J * rho**300 < F(".982") * (1 - RATE / 2)**300
    print("Effective count at most 4.0001 at 29 and all lengths from 31")
    print("The earlier four-answer arguments cover 1 to 6 and 13 onward, including four_answers.py at 13 to 21.")
    print("For the exclusion at 7 to 12 use reversals.py and Appendices R through V.")


if __name__ == "__main__":
    credit()
    join()
