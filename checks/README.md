# Reproduce the checks

[Research home](../README.md) · [Papers](#papers) · [Checks by result](#checks-by-result) · [All chapters](../contents.md) · [Requirements for the full project](#complete-coverage)

**Can each output look right while the joint state is far off?**
From the repository root, use CPython 3.12 or later with assertions
enabled. This example needs only the standard library.

```sh
python3 -BS checks/joint_flags.py
```

In the `1600` row, compare `joint r=0` with `individual r=0`.
At equal probe supply the joint error rounds to **0.47762336**, while
the individual error rounds to **0.00332419**. Both use half the trace
norm. Look for this line above the table, then check that the
program finishes with exit status zero.

```text
At m=1600 verified 1% thresholds of 93 extra probes or 61 ebits.
```

[Why those are the minimum budgets](../proof/joint-simulation.md#lower-bound-and-an-exact-answer)
· [More joint-state checks](#joint-error-at-exact-probe-supply)
· [Questions to test](../questions.md)

For [the 252-use damping code](#damping-at-half-survival) use `checks/parity.py`.
For [the 180-site comparison](#the-180-site-comparison) use `checks/feedback/verify.py --counts`.

## Papers

The checks cover finite examples and inequalities. The
[papers](../paper/README.md#papers-and-citations) supply the
reductions and limiting arguments.

| Paper | Checks to run |
| --- | --- |
| [Qubit instruments](../paper/qubit-instruments.md) | [Both instrument and readout verifiers](#the-qubit-draft). Standard library, a few seconds. |
| [Matching quantum marginals](../paper/matching.md) | [Matching paper verifier](#the-matching-paper). Standard library, a few seconds. The [earlier note](#matching-quantum-states) has its own check. |
| [One nonlinear bit](../paper/README.md) | [Six checks](#one-bit-paper). Standard library, about a minute. |
| [Extended proof record](../paper/record.md#reproduce-the-extended-record) | [60 checks](#the-preprint-and-its-companion-results). LZMA and C++17, several hours. Add the [one-bit run](#one-bit-paper) for the three-block example. |

## Checks by result

The twelve `checks/*/verify.py` commands run separately from
[replay.py](replay.py). Two cover the [qubit draft](#the-qubit-draft)
and one covers the [matching paper](#the-matching-paper).
The other nine cover the notes below.

| Result | Verifier and extra requirements |
| --- | --- |
| Crossing mixtures and eight-flag tests | [Feedback](#feedback). Standard library. Add NumPy for the separate [180-site comparison](#the-180-site-comparison). |
| Two-block preparation comparisons | [Preparation](#changing-the-preparation). Standard library. |
| Necessary tests at eight blocks | [Eight tests](#eight-tests). Standard library. |
| Earlier matching examples | [Matched preparations](#matching-quantum-states). Standard library. |
| Size of the first report | [Report sizes](#how-many-answers). Standard library. |
| Any finite first report at seven blocks | [Seven blocks](#any-finite-report-at-seven). LZMA and C++20. |
| Deterministic and noisy binary predicates | [First measurements](#first-measurements). C++20. |
| Changing the input and the quadrant bound | [Short bank](#short-bank). C++20. |
| A bit with probabilities zero, one and a common middle value | [Ternary grid](#ternary) plus [first measurements](#first-measurements) and [short bank](#short-bank). C++20 and **little-endian ARM64 with NEON** for the grid. |

Allow an hour for the [grid](../damping/ternary.md) alone on a
recent Apple silicon Mac. The `--sample` option gives partial
results only.

## Complete coverage

Use an intact checkout of one revision and run from its root.
All scientific checks work offline. Use a POSIX shell, CPython
3.12 or later with assertions enabled, and **LF line endings
for files and output**. On Windows use Linux Python in WSL.
The instrument, readout, preparation and feedback verifiers hash the exact
output bytes, so CRLF can fail even with correct inputs.

1. Run the [historical replay](#historical-replay) with NumPy,
   `lzma` and C++17. Allow several hours. Add [the ordinary rate](#damping-at-half-survival)
   for the matched baseline and [the one-bit run](#one-bit-paper)
   for the Table 3 breakdown.
2. Complete four additional C++17 checks for [balanced designs](#balanced-designs),
   [all ten edges](#all-ten-edges), the [four-class certificate](#four-class-certificate)
   and the [full four-flag sweep](#full-four-flag-sweep).
   Check [all four completion markers](#reading-the-output).
3. Run all [twelve separate verifiers](#checks-by-result), including
   the three for the qubit and matching papers. Add the second
   [feedback command](#the-180-site-comparison) for the 180-site calculation. If your machine cannot
   run the [ARM64 sweep](#ternary), report the grid as unchecked.

For compiled checks, use `clang++` on the path with signed and
unsigned 128-bit integers, overflow traps (`-ftrapv`) and a temporary
directory that allows execution. Follow each driver’s flags.
Require each verification command to finish successfully with the
stated output. Some [failure controls](#failure-controls) deliberately
exit nonzero. Building the [reading copy](#reading-copy) is optional.

## Feedback

Use CPython 3.12 or later with the standard library and assertions
enabled. For **all 4,950 pairs of uniform balanced designs** run both commands from the root.
Keep the seven files in `checks/preparation/` and the eight files in
`checks/feedback/` together. Allow a minute and 256 MiB for each.

The first command covers the 1,800 cases where the small sides meet
in one site at both positions. The second checks the disjoint and
mixed cases and the numerical bounds at eight. The 900 pairs with
one cut in common use [an analytic argument](../damping/disjoint-inputs.md#one-cut-in-common).
For the eight-block calculations alone, run just the second command.

```sh
python3 -IBS checks/preparation/verify.py
python3 -IBS checks/feedback/verify.py
```

Require exit zero and empty standard error from both. The
[preparation check](#changing-the-preparation) ends with
**All two-block preparation checks passed.** The [feedback verifier](feedback/verify.py)
checks seven input digests before and after each run. Its last
line is **Disjoint, mixed and eight-block checks passed.**

* [Row tests](feedback/disjoint.py) cover the [disjoint case](../damping/disjoint-inputs.md) in 108 intervals. [Totals](feedback/totals.py) checks 654 sets of nine coefficients. The charge identities and the matrix inequalities are different steps.
* [Mixed crossings](feedback/mixed.py) verifies the [remaining geometry](../damping/mixed-inputs.md) using [17 price tables](feedback/selectors.txt). Look for 216 exact and 4,260 strict supports plus 264 strict supports for each weight test.
* [Hidden parity](feedback/parity.py) uses [two coefficient tables](feedback/parity.json) to verify [strict losses at eight](../damping/hidden-parity.md). The conservative floors are 6,370,904,865 and 6,258,510,888 trillionths of a nat per bank for mixtures of parity laws without replacement and the wider shortfall test. The leading tie requires less than 6,243,930,540 in those units. The 252-use channel code uses a [different program with the same filename](#damping-at-half-survival).

## The 180-site comparison

For the [comparison with Pirandola at 180 sites](../damping/half-survival.md), keep all eight files in `checks/feedback/`. Use CPython 3.12+ and NumPy
(tested with 2.4.3) in the interpreter's ordinary installation or
virtual environment. The child uses `-IB` to load it. Allow a minute
and 256 MiB.

```sh
python3 -IBS checks/feedback/verify.py --counts
```

[Counts](feedback/counts.py) checks 910 small cases and 73 survivor
counts. The rate difference lies between 0.000785915439 and
0.000785915441 per use. Require exit zero, empty standard error and
**180-site comparison passed.** This command checks only the 180-site
calculation. It does not check the
reported 480-site policy.

The proofs explain the physical measurements and limiting rates.
On any discrepancy check the revision, missing files, line endings,
assertions and Python environment, then restart with a fresh copy.
A failed inequality in one of the adverse examples is expected. A
failed verifier is not.

## The qubit draft

Use CPython 3.12 or later with the standard library and assertions
enabled, in an environment with LF output. Keep
`checks/readouts/` with its six files and the
[original three-file kit](#qubit-instruments) intact. Run both
from the repository root.

```sh
python3 -IBS checks/instruments/verify.py
python3 -IBS checks/readouts/verify.py
```

The [readout verifier](readouts/verify.py) checks all five input
digests before launching the programs, checks the outputs and
reads the inputs again. Require exit zero, empty standard error
and the final line **All readout, visibility and Pauli checks passed.**
Allow a few seconds and 128 MiB on a recent laptop.

| Input | Check in the [draft](../paper/qubit-instruments.md) |
| --- | --- |
| [readouts.py](readouts/readouts.py) | Sections 3 and 4. Variance identities, shift bounds, both five-outcome scores, limiting primal and dual certificates. |
| [frames.py](readouts/frames.py) | Section 4. Recover the two labeled maps, including nonzero correlations in both transverse directions, the transpose sign and singular cases. |
| [pauli.py](readouts/pauli.py) | Section 8. The quartic discriminant on an exact 25 by 25 grid, visibility roots, both radicands and the auxiliary signs. |
| [sharp.py](readouts/sharp.py) | Section 10. The stationary comparison, the exclusion on 64 intervals, the Hessian and interpolation bounds on 16 rectangles and the final error estimates. |
| [endpoint.py](readouts/endpoint.py) | Section 10.10. Integer polynomial identities, derivative sign, isolation and the last decimal brackets. |

The second command produces 17 lines. In `sharp.py` the 16 scale
slices give tight interval bounds used in the later calculations.
The rounded numbers printed in the manuscript are for orientation.
The source supplies the proofs of the reductions and the degree
bounds behind interpolation. These checks alone cannot establish
that the proposed model covers every projective simulation.

## Changing the preparation

Keep the seven files of `checks/preparation/` together. With the
same Python requirements run

```sh
python3 -IBS checks/preparation/verify.py
```

The [verifier](preparation/verify.py) should print 39 lines ending
**All two-block preparation checks passed.** Require exit zero and
empty standard error. Allow a minute and 256 MiB on a recent laptop.
The numerical tests require no solver, extra modules or network.

* [rows.py](preparation/rows.py) checks [all 2,032 supports](../damping/row-certificate.md)
  using [prices.txt](preparation/prices.txt) and [anchors.txt](preparation/anchors.txt).
  It also tests two obstructions to changing the support.
* [coverage.py](preparation/coverage.py) checks the [63-word lifting](../damping/two-crossings.md)
  using all site cuts, four tables, moving probabilities and an
  irregular law with 63 distinct positive weights.
* [choices.py](preparation/choices.py) checks the [price of a binary report](../damping/bit-price.md),
  the exact main optimum over every finite alphabet and the
  enlargement by a component of weight at most $`10^{-8}`$.
* [trial.py](preparation/trial.py) rebuilds the [physical trial](../damping/three-trial.md),
  the redesigned bit, early choice and grouping, and the
  spectra after erasure. Yields here are in ebits per two
  saved blocks.

On an input error, restore the whole folder from the same
revision in a fresh directory without extra files. On a failed
child check, inspect the output line endings and the Python
environment as well. Stop on any unexplained difference.
Do not replace an expected hash to accept a different result.

## Qubit instruments

From the repository root use CPython 3.12+ with assertions
and LF output. Keep the three files in `checks/instruments/` together. Only
the standard library is required. Allow a few seconds and
128 MiB. No network or data download.

```sh
python3 -IBS checks/instruments/verify.py
```

Require exit zero and **All qubit instrument checks passed.**
The [runner](instruments/verify.py) checks both file and output
hashes. [The geometric calculation](instruments/flags.py) checks
the tetrahedron, six edges, three-vertex tests, both sets of
eight effects at the respective thresholds, and two rational
witnesses. [The polynomial calculation](instruments/pauli.py)
checks the determinant identity on a 25 by 49 interpolation
grid and the coefficient signs, endpoint and interior controls.
At sharpness 4/5, the physical root is strictly between .70213448
and .70213449. A further positive root exceeds one.

Read [the simulation definition and counterexample](../instruments/shared-choice.md)
first. The checks support the calculations. The arguments about
all simulators, [sharpness](../instruments/sharp-bounds.md),
[equality](../instruments/equality.md), [convexity](../instruments/white-noise.md)
and [the physical root](../instruments/pauli.md) require the proofs.

## Short bank

Keep the seven files of `checks/short-bank/` together. Use
CPython 3.12+ with assertions, the standard library and
`clang++` on the path, with C++20, signed 128-bit integers
and overflow traps. The temporary directory must allow
execution. Allow a minute and 512 MiB on a recent laptop.

```sh
python3 -IBS checks/short-bank/verify.py
```

Require exit zero and **All short-bank checks passed.**
The [runner](short-bank/verify.py) checks six digests before
working on copies. Its compiler flags are
`-std=c++20 -O3 -Wall -Wextra -Werror -ftrapv`.

* [Columns and extraction](short-bank/columns.py). All 24
  comparisons for [the biased cycle](../damping/extracting-a-bit.md),
  four scales down to one part in a trillion, a [change in column
  count](../damping/column-scales.md) and the off-diagonal test
  in both orders.
* [Early and late choices](short-bank/optimize.py) with the
  [integer weights](short-bank/weights.json). The [bit on a strip](../damping/moving-support.md)
  has 31 and 203 occupied final rows for the two explicit protocols.
  [Global bounds](../damping/optimizing-input.md) use 9,640
  attainable rows. The upper bound at the second position does
  not certify zero exceptional mass.
* [Additive reports](short-bank/additive.py). The [box proof](../damping/additive-reports.md)
  includes 826 subdivisions and a failed extension. The physical
  tests include 76,800 locations per experiment.
* [Quadrant proof](../damping/quadrant-table.md). The
  [integer check](short-bank/quadrants.cpp) covers three sizes
  and three modes each. The [separate check](short-bank/quadrants.py)
  reads its coefficients and verifies 542 moment tests, original
  histories and a counterexample to using one price on every
  answer. Floating weights are proposals. Require success at
  every integer comparison. Counts of trial steps can depend
  on the compiler.

## Ternary

Use CPython 3.12+ with assertions, the standard library and
a **little-endian ARM64** host with NEON. The five files of
`checks/ternary/` require an executable temporary directory
and the same C++20 compiler and flags as the short-bank group.
The full calculation takes about 35 minutes on our test machine,
excluding the prerequisite groups. Allow an hour and 512 MiB
on a recent Apple silicon Mac. A different processor would
require a verified port of the packed integer operations.

```sh
python3 -IBS checks/ternary/verify.py
```

For [the three-level bit theorem](../damping/ternary.md) also
run the [short-bank](#short-bank) and [first-measurement](#first-measurements)
commands. These cover the quadrants and binary predicates
excluded from the main enumeration.

The [runner](ternary/verify.py) starts by authenticating all
four sources. It checks a [separate orbit count and the entropy
bounds](ternary/controls.py) and compiles a [scalar comparison](ternary/scalar.cpp)
in place of the [sweep's](ternary/sweep.cpp) main function.
The scalar file is a source fragment. There are 6,912,000
comparisons. The [second program](ternary/fallback.cpp) checks
the deterministic gap on 1,501 classes and detects six neutral
classes. The sweep covers all 16,233,870 classes at each of
ten stages, including the endpoint classification. All streams
are regenerated and checked against their individual SHA-256
values before the final union is accepted.

Require 28,436 profiles in that union, 21,975 special endpoints,
zero unresolved, exit zero and **All ternary checks passed.**
See [why the subdivisions cover the continuum](../damping/ternary-intervals.md).
For a quick diagnostic append `--sample`. It leaves 74 profiles
to the last calculation and provides **incomplete** coverage.
After any failed, altered or interrupted run, restart the full
command on the original files.

## Eight tests

Keep the four files of `checks/eight-tests/` together.
Use CPython 3.12+ with assertions and the standard library.
Allow ten seconds and 128 MiB on a recent laptop.

```sh
python3 -IBS checks/eight-tests/verify.py
```

Require exit zero and **All eight-block checks passed.**
The [runner](eight-tests/verify.py) authenticates all three
sources. [The prefix test](eight-tests/prefixes.py) includes the
2,005 tail intervals. [The swap calculation](eight-tests/swap.py)
raises the effective size requirement to more than 2,330 and
includes the three-name test. [The uniform signal](eight-tests/signal.py)
checks 2,816 orientations and two nonuniform profiles. Its score
must exceed .07383. Read [why these requirements use different
probability laws](../damping/eight-tests.md) before applying them.

## First measurements

Keep the seven files of `checks/detectors/` together. From the
repository root use CPython 3.12 or newer, assertions enabled,
and `clang++` on the path with C++20, signed 128-bit integers and
signed overflow traps. The temporary directory must allow execution.
The check uses no network or third-party Python libraries.

```sh
python3 -IBS checks/detectors/verify.py
```

Require exit zero and **All first-measurement checks passed.**
The [runner](detectors/verify.py) checks the six input digests
before and after the run. Allow several minutes and 512 MiB on
a recent laptop. The C++ programs use
`-std=c++20 -O3 -Wall -Wextra -Werror -ftrapv`. To check only the list and noise
constants, run the two Python files individually with `python3 -IBS`.
The earlier replay commands do not include this folder.

| File | What to check |
| --- | --- |
| [rectangles.cpp](detectors/rectangles.cpp) | All 114,528,672 distinguished cases in [the deterministic proof](../damping/two-saved.md#exhaustion-on-the-grid). Only the final weights suffice in the opening control. |
| [binary.cpp](detectors/binary.cpp) | [Any finite channel from a binary predicate](../damping/two-noisy.md). Of 1,507 classes, 1,505 use 1,193,300 signed knot pairs altogether. Require zero uncovered cases. Trial weights are floating proposals. A successful certificate uses integer comparisons. |
| [corners.py](detectors/corners.py) | The unweighted product 1,440, an independent Burnside count, [the small-bias bounds](../damping/weak-inputs.md), the four-line charge, endpoint ties and the original three-answer example. |
| [lists.py](detectors/lists.py) | [List sizes](../damping/word-lists.md) for both choices of the coefficient, 44 binomial comparisons, 1,650 intervals per coefficient, the elementary tail minima, error allowance and ordinary entropy control. All acceptance tests are rational. |
| [noise.py](detectors/noise.py) | The [replacement experiment](../damping/detector-noise.md), three sets of 75 inequalities, a failed single-letter extension and a rule with 198 answers on 390,625 words. |
| [visibility.py](detectors/visibility.py) | Rational rotations, the qutrit witness and the two scalar bounds for [projective simulation](../damping/weak-simulation.md). |

For the list comparisons, a degree-fourteen Taylor polynomial
uses a remainder at most three times the first omitted absolute
term on the unit interval about zero. Larger arguments use
halving and squaring. For the noise comparisons the series
through degree 22 uses twice the next absolute term on that
interval. The logarithms use the odd series in the argument
`(x-1)/(x+1)` with a geometric tail bound. For C++ rounding
see [the arithmetic](../damping/two-noisy.md#arithmetic-and-verification).
An unsuccessful search or interrupted calculation verifies
no claim. Restart from the beginning with the original sources.
The physical reductions, interpolation and infinite families
require reading the proofs.

## The matching paper

For the [matching paper](../paper/matching.pdf), keep all three
files of `checks/matching/` together. Use CPython 3.12 or
later with assertions enabled. No external package or data
file is needed. Run from the repository root.

```sh
python3 -IBS checks/matching/verify.py
```

Require exit zero and **Both ordered-yield paper checks passed.**
Allow a few seconds. The [runner](matching/verify.py) verifies
both source hashes before and after the calculations.

| Program | Compare with the [manuscript](../paper/matching.md#where-to-challenge-the-proof) |
| --- | --- |
| [example.py](matching/example.py) | Eq. (19) by 378 intersections. At 54, Eqs. (28)–(30) by three bases, direct enumeration of 262,144 words, both high-input tests and polynomial division. |
| [rates.py](matching/rates.py) | Lower bounds at 8 and 54, all lengths through 35, the padded transition at 36–39, both long ranges and the three limiting estimates. |

These are finite and one-sided arithmetic checks. The operation
order, matching reductions, counting bounds and proof of
existence at unbounded lengths require the arguments in the
paper. The earlier four-file calculation below tests the
physical law and provides a separate enumeration at eight.

## Matching quantum states

For the [two positive inputs](../damping/same-marginals.md)
keep all four Python files in `checks/marginals/`. Run from
the repository root with CPython 3.12 or later and assertions
enabled. The standard library suffices.

```sh
python3 -IBS checks/marginals/verify.py
```

The [runner](marginals/verify.py) checks the other three files
by SHA-256 before and after executing them. Use the intact
revision to restart after any failure. Allow about ten seconds
on a recent laptop. Require exit zero and **All three
matched-preparation checks passed.**

| File | What to check |
| --- | --- |
| [physical.py](marginals/physical.py) | The two endpoint traces and a two-block instrument. All 694 positive redraw atoms obey the ratio identity. On 210 the first likelihood would change if evaluated on the second draw. |
| [words.py](marginals/words.py) | Every initial subset at eight and the low input at ten. Six witnesses times 6,561 patterns give the two integer coefficients. On a small field example 1,056 matrix entries agree with the formula. Replacing the field construction by a linear projection can break the off-diagonal test. |
| [bounds.py](marginals/bounds.py) | Rational checks of the finite list and the constants in both uniform tails. The minimum at 8 through 35 exceeds .0359 nats per flag. From 36 the separate estimates exceed .0305 through 39 and .0304 thereafter. From 500 the eleven-percent comparison exceeds .0086. |

The proofs supply the [joint-message bound](../damping/matched-small.md)
and [existence at large lengths](../damping/matched-long.md).
The script checks finite counts and inequalities. It does not
construct the large codes or simulate all possible conversations.

## How many answers?

For the [likelihood and communication results](../damping/how-many.md)
keep just the seven Python files in `checks/reports/`. Run the
following from the repository root with CPython 3.12 or later
and assertions enabled. Only the standard library is needed.

```sh
python3 -IBS checks/reports/verify.py
```

The [runner](reports/verify.py) checks the other six files by
SHA-256 before and after executing them. Missing, linked or
changed inputs stop the comparison. Start again from the intact
revision. Require exit zero and **All six first-report checks
passed.** Allow a minute and 512 MiB for this selection on a
recent laptop. It is separate from the historical replays.

| File | Check and limit |
| --- | --- |
| [simplex.py](reports/simplex.py) | Rational bounds on the eigenvalue, constants, 100,576 distances and the strict steps through 449 answers at eight blocks. The [proof](../damping/simplex.md) gives the result at general length. |
| [boxes.py](reports/boxes.py) | Integer and rational checks of 12,082,455 count classes at lengths 8 through 128. At eight the squared sum of RMS norms must exceed 1.64817669 for a leading tie. See [the two moments](../damping/rms.md) for the analytic tail and physical weights. |
| [groups.py](reports/groups.py) | Interval partitions through 65 points, all 7,776 five-control inputs and each of their 32 orientations. The [18-answer example](../damping/shortening.md#eighteen-answers-outside-the-small-maximum-test) restricts the support of the five control pairs. |
| [physical.py](reports/physical.py) | Original Schmidt lists at two and three answers. Equal suffix classes are grouped at eight flags. A 65-digit decimal test, including an example that loses at the larger strength. The upper bound on all protocols comes from the proof. |
| [compression.py](reports/compression.py) | Counts and numerical controls for the [communication proof](../damping/report-cost.md). They include 4,800 squared amplitudes on a small code, unequal row probabilities, two cut shapes, disconnected support and a boundary where the error criterion matters. The code limit is analytic. |
| [triple.py](reports/triple.py) | The [retuned triple on longer banks](../damping/rare-columns.md) from the original integer allocations. Check the two replies at the same input, conditional entropy, orientation information, concentration estimates for the likelihood ratio and the effect of a separate rejection. |

Use these controls to challenge the calculations. A replay alone
cannot establish the common-input argument, the empirical coding
theorem or the physical interpretation of an instrument.

## Joint error at exact probe supply

[The joint-state theorem](../proof/joint-simulation.md) uses the
finite clock and the weak-rotation construction. Start with the
resource obstruction. Both commands use local calculations.

```sh
python3 -BS checks/joint_flags.py
python3 -B checks/joint_simulation.py
```

* [Flagged dimensions](joint_flags.py) uses integers and fractions.
  It counts cyclic projection windows, including indivisible
  dimensions, and compares label strings with binomial sums.
  At 1,600 qutrit calls look for the **minimum** 1% half-distance
  budgets of 93 extra probes or 61 extra Bell pairs, and
  0.47762336 joint error at equal supply.
* [Joint simulation](joint_simulation.py) requires NumPy. It tests
  the complex transpose, one-pair hybrid, correlated padding,
  steering with noncommuting supports, a change in restricted
  environment rank, the clock products and a small post-channel
  alignment. A shortcut with the exponential of a difference
  changes the physical unitary. The matrix comparisons use the
  absolute tolerances in the script. The one-axis lower bound
  is rounded down. This is a finite test of steps of the proof.
  The large circuit itself is an analytic construction.

## Three answers and larger reports

Run the following from the repository root. They use only
standard Python with assertions enabled. The files import
neighboring arithmetic, so keep the directory together.

```sh
python3 -BS checks/permutations.py
python3 -BS checks/answer_rate.py
python3 -BS checks/three_answers.py
python3 -BS checks/three_controls.py
python3 -BS checks/twenty.py
```

| Program | What it checks |
| --- | --- |
| [permutations.py](permutations.py) | The [three-flag source](../damping/permutations.md) and all binary mergers, timings, rank distributions and four-word count control. The unrestricted upper bounds also use the class reduction in the proof. |
| [answer_rate.py](answer_rate.py) | [All 15,625 prediction maps](../damping/answer-rate.md#an-integer-certificate). Check the 18 exceptional determinant polynomials and the rational root bracket. The proof supplies the coding and asymptotic steps. |
| [three_answers.py](three_answers.py) | All 18 rows of the [message bound](../damping/three-answers.md), including the overlap of the ranges and the infinite tail. Look for thresholds 21, 42, 89, 128 and 165. An unresolved interval stops the test. |
| [three_controls.py](three_controls.py) | The forbidden pair-dependent first answer breaks the reciprocal moment on a full law. Sparse support loses paths. Negative controls cover a missing range, an invalid mesh, the original negative cosine value and the wrong polynomial seed. Repeating one contrast 21 times gives a ratio above .0313025, ruling out a cap of .0313 for those parameters. |
| [twenty.py](twenty.py) | [The obstruction at 20](../damping/twenty.md). Look for upper costs 999962 and 999964 in millionths and 22 Bernstein intervals for degree 130. The obstruction is to the fixed-price argument. |

Allow about half a minute and 200 MiB for these five
standard-library programs. Two also appear in the extended run below. The
[all-length proof](../damping/three-reports.md) makes no change
to the older frequency checks or to their obstruction at 20.

## One-bit paper

Use CPython 3.12 or later with assertions and the standard library.

```sh
python3 -IBS checks/replay.py --one-bit
```

Require exit zero and **All six one-bit checks passed.**
The [six programs](../paper/README.md#reproduce-the-paper)
cover the linear bound, the three-block example, the binary
projection and the all-length limit on a bit. The runner prints the
six score ranges for Table 3. The `--paper` option selects the
extended record and omits both direct three-block calculations.

## The preprint and its companion results

The original `--paper` option reproduces the [extended proof record](../paper/record.md),
including the larger-alphabet calculations. Use [the one-bit run](#one-bit-paper)
to add both direct three-block checks.

Use CPython 3.12 or later with assertions and `lzma` from the
standard library. Use `clang++` with C++17, signed 128-bit integers
and `-ftrapv`. Allow several hours, two GiB of working memory
and a GiB of free temporary space. Run from the repository root.

```sh
python3 -BS checks/replay.py --paper
```

Look for **All 60 paper and companion checks passed.**
Keep the [runner](replay.py) with all 485 inputs listed in its PAPER
tuple, including the three complete subdirectories. The driver checks
the SHA-256 of every selected input before starting any calculation.
The general run checks 716 inputs and launches 269 top-level
checks, including the reversal calculations, the prediction test and the
large-box test. The separate balanced-design command below uses
its own additional inputs. The earlier [triple bound](../damping/three-reports.md#why-three-flags-were-already-covered)
is included along with the separate argument in Appendix E.

## Any finite report at seven

Start with the [one-block example](../damping/noisy-seven.md#where-a-false-gain-comes-from)
or go directly to the [local inequality](../damping/noisy-lines.md#the-local-inequality).
From the root of the checkout run

```sh
python3 -IBS checks/seven/verify.py
```

This checks the full stored partition. To construct it afresh
as well, run

```sh
python3 -IBS checks/seven/verify.py --regenerate
```

Use Python 3.12 or later with LZMA and assertions, plus clang++
with C++20, signed 128-bit integers and signed overflow trapping.
The [arithmetic assumptions](../damping/noisy-lines.md#two-arithmetic-routes)
include nearest IEEE binary64 with gradual underflow. Use the
driver's compilation flags. Neither NumPy nor a network connection
is needed. Allow about 30 seconds for verification or 2½ minutes
including generation on a recent arm64 Mac, with a few hundred
MiB free. The checks use a temporary folder. If interrupted,
rerun the command from the beginning.

The [driver](seven/verify.py) checks eight inputs in its folder
before computation and again on completion. It is independent
of all three modes of the [earlier replay](replay.py). Its
own SHA-256 is
`8961615785782a06737257df3ad276ac8ab91d71e77dc3530b75d60a8fc45547`.
The eight inputs are

* [The example](seven/example.py), [scalar bounds](seven/scalar.py),
  [two competing profiles and matching controls](seven/prices.py)
  and [exterior checks](seven/exterior.py). These use rational
  arithmetic, including series or integer bounds on transcendental
  functions and square roots.
* [The price tree](seven/family.tree.xz), [its generator](seven/generate.cpp),
  [the verifier](seven/verify.cpp) and [its arithmetic](seven/bounds.hpp).
  The 276,924 uncompressed bytes have SHA-256
  `955e44ca9f1596179352b57cb782b50d585e5892e74e934d02bbd98cf3b20e43`.

Expect 15,851 leaves, all 15 cuts at each leaf, 4,517,535
initial interior regions and 126,808 exterior tests. Compare
the [refinements and margins](../damping/noisy-lines.md#two-arithmetic-routes).
Refinement choices can differ across machines. The verifier
must reject seven bad trees, including a missing child and
a legal price that fails the inequality on the whole simplex.
In generation mode a one-node budget must stop unfinished,
then a complete run must match the stored partition byte for byte.
Require exit zero and **Seven saved blocks, all finite first
alphabets. Numerical inequalities passed.** A partial calculation
proves nothing about the unvisited regions. The programs check
the numerical inequalities. The physical reduction, signed
transfers, matching and final averaging require reading the proof.

## Six flags and the last four-answer cases

[The argument by length](../damping/reversals.md) and Appendices R
through V of the [extended record](../paper/record.pdf) use these checks.
From the repository root, Python with LZMA and clang++ suffice.
No numerical Python packages or presaved executables are required.

~~~sh
python3 -IBS checks/reversals.py
~~~

The run checks 48 new files including its own driver, as well as
the earlier [projection coefficients](projections.py). It builds
13 programs in a temporary directory. Both `python3 -BS checks/replay.py --paper` and the general
replay include it. The six-check `--one-bit` command omits it. Look for
**All reversal checks passed at six through twelve flags.**
At six the first alphabet may be any finite size. The four-answer
conclusion at all lengths needs the earlier results as well.

For a partial replay append one or more distinct group names to
the command. Every numbered group includes its prerequisites.
When the resulting list omits a group, the final line identifies it as partial. To use local
programs you built and verified from this revision, the optional
argument `--compiled DIRECTORY` goes last. It expects the names in
[the build list](reversals.py). The complete build recipe is below.

| Group | Evidence to compare |
| --- | --- |
| `6` | [The six-position calculation](reversals/short/revsix.cpp) checks 13,502 terminal simplices, every five-letter cut and both incidence endpoints. The exposure of a missing name is measured against the pre-report probability in the entire orientation. |
| `7` | [The clipped comparison](reversals/short/verify.py) checks 148,454 terminal simplices, with one shared tree for rows 1 and 2. [The columns](reversals/short/revcolumns.cpp) and [the earlier fee](reversals/short/refund.py) are required. A one-node budget must stop with status 3. |
| `signs` | [The signed comparison](reversals/signs/verify.py) includes the dispersed and merged branches and the ordinary change of scale. At nine a large signed mass can leave a positive refund. Keep that part of the charge. |
| `8`, `10`, `12` | Reproduce respectively [24,310](reversals/eight/verify.py), [92,378](reversals/ten/verify.py) and [293,930](reversals/twelve/verify.py) layouts. Compare 46, 113 and 561 second-stage cases. At twelve 17.020 applies in the small-swap calculation. Use 17.0248 for the entire proof. |
| `scales` | [One integer for two bounds](reversals/scales/check.py) with 4,989 tabulated probability boxes, plus regular regions. Check 190 exceptional ternary boxes, groups of up to four factors, and [the nine-position edge](reversals/scales/edge.py). |
| `words` | [The same preparation at every answer](reversals/words/verify.py). The totals over 3,060 and 123,410 lists round up to 14.319740194675 and 56.128129974835. The corresponding budgets are 14.321152 and 56.133632. Raising the ordinary allowances to 3.270 and 13.410 fails this test. |
| `9`, `11` | [The two complete counts](reversals/odd/verify.py) check 48,620 and 167,960 layouts. Check all 669 and 70 finer cases including 218 pieces at nine that share a cost between neighbors. The [price calculation](reversals/odd/prices.py) includes both ends of every error range. A zero slack on a fully charged class A case is allowed. |
| `controls` | [Damaged inputs](reversals/odd/controls.py), including a missing range, a false slope and an edge with its gain charged at only one end. This short check runs without a compiler. |

The numerical tables are upper bounds used in a proof. They do
not describe measurements the parties can perform. In particular
the two-copy comparisons use the pre-report amplitude. The edge
weights can cover a vertex only once in total. The conversion
to channel use counts and the joint law in the [ordered
model](../paper/record.typ) also require mathematical arguments.
After any failed build, incomplete check or interruption, use
the original files and repeat the affected group from the start.

## Five letters and shorter orders

Run from the repository root. The first command checks Appendix M,
the second checks N and O, and the third checks P. The fourth
tests two inadequate comparisons at 21. The last checks Appendix Q.
The general run includes all five.

```sh
python3 -BS checks/real_lines.py
python3 -BS checks/four_answers.py
python3 -BS checks/partial_words.py
python3 -IBS checks/shared_means.py
python3 -BS checks/large_boxes.py
```

* [Five flags, arbitrary finite alphabets](../damping/line-simplex.md).
  The [driver](real_lines.py) builds [the integer comparison](line_simplex/orient.cpp)
  with overflow trapping. The [tail estimates](line_simplex/tails.py)
  and [controls](line_simplex/controls.py) precede the
  [sixteen groups](line_simplex/replay.py). Compare 82,991 leaves
  and the [tree digests](line_simplex/tree-hashes.txt). For a
  quick test append `04` to the command. Use all groups for
  the result.
* [Four answers, 13 through 21](../damping/shared-edges.md).
  The [driver](four_answers.py) uses the `shorter` subdirectory.
  It expands the new XZ inputs only after checking the compressed
  bytes. The uncompressed data have separate pins. The checks
  also read gzip and zlib data by group. The public checkout
  does not need any saved executables, search state or optimizer.
  Append `--controls` to run the small and adverse cases. To
  repeat one or more lengths append their distinct numbers.
  The program can run three single-threaded groups at once.
  Append `--jobs 1` to run them successively using less memory.
  At each length from 14 to 21 check all three stages, including
  the [two-block prices](shorter/shared/evidence.py),
  [other balanced cases](shorter/axes.py) and the mixed comparison.
  Use the sums of the columns in the balanced table of Appendix N
  and the counts in its last table. A negative intermediate
  saving is allowed. A final nonpositive margin fails the check.
* Mixed prices use [21](shorter/mixed/verify.py) and [20](shorter/mixed/twenty.py)
  with the [single estimates](shorter/mixed/singles.py), [18 and 19](shorter/shortmixed/verify.py),
  [16 and 17](shorter/midmixed/verify.py), [15](shorter/mixed15/verify.py)
  and [14](shorter/mixed14/verify.py). The latter tests the new
  [signed potentials](shorter/mixed14/charged.cpp). Look for
  132,617 direct placements at 14. Restoring only the best-looking
  cases or refitting a table after a failure is insufficient.
* At **13** use `python3 -BS checks/four_answers.py 13`.
  [The balanced calculation](shorter/shorter.py) and [its last
  54 orbits](shorter/coverage13.py) give 4,356. With mixed cuts
  use the cases of [one or no balanced answer](shorter/mixed13cover/verify.py),
  [two](shorter/two_balanced13/replay.py) and [three](shorter/three_balanced13/verify.py).
  In particular all 41,370 cases at two include [two joint
  prices](shorter/mixed_pairs.py). With the argument `13` alone
  all steps run. For separate partial checks append `--part`
  with `balanced`, `three`, `two` or `one-or-none`.
  The prices couple candidates on the same orientation.
  [The example](../damping/shared-edges.md#at-thirteen-keep-the-two-refunds-together)
  gives an exact fraction for a case that needed a finer grid.
* At 7–12, [predicting on four partial words](../damping/partial-words.md)
  gives a short sufficient condition. [The full enumeration](partial_words.py)
  checks all six lengths and the example with holes.
* [A limitation on using means](../damping/common-means.md).
  The [checker](shared_means.py) uses [edge_means.json](edge_means.json)
  and [physical_means.json](physical_means.json). It tests all 76
  preselection means, an impossible joint use of the laws at adjacent
  counts, support slopes and damaged inputs. This diagnostic has
  no role in the proof of an achievable rate.
* [When survivor probabilities are nearly uniform](../damping/large-boxes.md).
  The [integer and rational check](large_boxes.py) covers all six
  lengths from 7 through 12. Look for 116,280 triples of site
  patterns at seven and the six `Large-box exception test` lines.
  These give the length, peak in millionths, lower bound and
  penalty in billionths, and allowed actual probability in millionths.
  Use a single length for a partial check.

In each case require all applicable comparisons and a zero exit.
After missing, damaged or interrupted input restore the original
bytes from the same revision and rerun the affected group.
A subset of the groups cannot verify a whole theorem.

## Four answers on one word

Start with the [common orientation argument](../damping/competing-answers.md)
and Appendix K. The extended run uses Python's standard library
and builds temporary executables with `clang++`. The earlier checks compare
complete sets of center distances and conditional continuations.
Individual commands can be run as `python3 -BS checks/NAME.py`
using the linked filenames below. Keep all the inputs together.

| Case | What to verify |
| --- | --- |
| Projection and scalar price | [projections.py](projections.py) and [drift_controls.py](drift_controls.py). Check 29 and 31, sharply differing laws and a reweighting that defeats a separate estimate at 30. |
| 32 onward | [drift_tail.py](drift_tail.py) checks 10,797 shapes through 149, a different estimate through 299, then the geometric tail. |
| 27, 28, 30 | [competing.py](competing.py) checks the common spheres, two kinds of predecessor and the saving on a triangle. |
| 25 and 26 | [mixed_cuts.py](mixed_cuts.py) and [mixed_checks.py](mixed_checks.py) treat one singleton cut. [quartet.py](quartet.py), [three_centers.py](three_centers.py) and [center_checks.py](center_checks.py) treat all six distances. Look for 426,456 and 526,960 extensions. |
| 24 | [transfer.py](transfer.py) and [transfer_checks.py](transfer_checks.py) compare both singleton choices. [twentyfour.py](twentyfour.py) reads [fees24.json](fees24.json). [coincidence.py](coincidence.py) and [cube.cpp](cube.cpp) handle the 639 remaining coordinate arrays. [small_cubes.py](small_cubes.py) checks the grouping and malformed inputs. |
| 23 | [mixed_23.py](mixed_23.py), [mixed_fees_23.json](mixed_fees_23.json) and [mixed_23_checks.py](mixed_23_checks.py) include every singleton count. Use [affine_refunds.py](affine_refunds.py) with [affine_checks.py](affine_checks.py). [twentythree.py](twentythree.py) checks [fees23.json](fees23.json) with [linear_prices.cpp](linear_prices.cpp). [chord_tests.py](chord_tests.py) shows why separately optimized endpoints can give an invalid bound. |
| 22 | [mixed_22.py](mixed_22.py) and [mixed_22_checks.py](mixed_22_checks.py) use the fraction of a fixed set sampled. [twentytwo.py](twentytwo.py) verifies [fees22.json](fees22.json) with the same engine compiled for 22. [one_bit_slice.py](one_bit_slice.py) is essential for the two reserved cases, including all 128 placements of the fourth answer. |
| Both slopes | [projection_rates.py](projection_rates.py) checks the length ranges and the stronger bounds on the sum of likelihood maxima. |

The inputs are rational price choices. The final tests verify
that the inequalities hold, regardless of how the prices were
found. Options that check only coverage or a subset of the jobs
do not verify the whole theorem.

The full repository run also checks [one compulsory report
at seven and the rank comparison at 32](hidden_shift.py),
[overlapping reports on five-letter lines](five_letter.py),
[the seven-flag counterexample](six_projections.py), and
[the backward calculation](drift.py) with [its data](drift.json).
For the last one compare the low prices at all 16 lengths with
the upward-direction failure before inferring any physical gain.

### Reusing compiled programs

The usual command builds each program when needed. To reuse
a local build of the 30 numerical programs, run this entire
block in a shell at the repository root. Enable assertions.
The input hashes cover the sources. Use only trusted local
executables built from this revision. The last command also
runs all 60 extended checks.

```sh
set -eu
work=$(mktemp -d "${TMPDIR:-/tmp}/two-way.XXXXXXXX")
clang++ -std=c++17 -O3 -Wall -Wextra -Werror checks/cube.cpp -o "$work/cube"
clang++ -std=c++17 -O3 -Wall -Wextra -Werror checks/linear_prices.cpp -o "$work/prices"
clang++ -std=c++17 -O3 -Wall -Wextra -Werror -DCHECK_22 checks/linear_prices.cpp -o "$work/prices22"
clang++ -std=c++17 -O3 -ftrapv checks/line_simplex/orient.cpp -o "$work/orient"
for source in checks/shorter/axes.cpp checks/shorter/*/*.cpp; do
    name=$(basename "$source" .cpp)
    clang++ -std=c++17 -O3 -Wall -Wextra -Werror "$source" -o "$work/$name"
done
python3 -IBS checks/reversals.py --build "$work"
python3 -BS checks/replay.py --paper --compiled "$work"
```

### Earlier calculations retained in the extended run

| Added to the paper check in version 3.0 | What to test |
| --- | --- |
| [table.py](table.py) | [Four by sixteen](../damping/table.md) at three saved flags. The last line is `Total 12470139 967329 minimum 8601`. |
| [four_axis.py](four_axis.py) | [The four splits](../damping/four-axis.md) in Theorem 5, including 31,124 degree profiles, real weights and the single-split obstruction. |
| [four_orbits.py](four_orbits.py) | A complete list paying for all 6,250,000 input pairs. Check the weights on ranks 39 and 40 in Appendix I. |
| [five.py](five.py) and [six_ordered.py](six_ordered.py) | [Ordered likelihoods](../damping/line-prices.md) in Appendix J. At five flags the program checks 5,823 designations. At six it checks 5,398. Keep the programs together. The second reuses the first. |
| [line_controls.py](line_controls.py) | Clipping in a four-answer experiment, actual versus uniform excess and a five-answer example with zero local cost. The transfer argument is in Appendix J of the [record](../paper/record.pdf). |
| [signed_tail.py](signed_tail.py) and [shared_scale.py](shared_scale.py) | [Bounds from 34](../damping/signed-tail.md). Keep both prices on the same scale at 34. For 52–81 the prices sum to .027. |
| [adaptive33.py](adaptive33.py) and [adaptive33.json](adaptive33.json) | [The comparison at 33](../damping/suffix-prices.md) checks every suffix witness and covers every possible prefix. Look for 18,443 suffix intervals, 5,341 prefix midpoints and the traversal of both halves of a subdivided interval. |
| [adaptive_controls.py](adaptive_controls.py) | Why a single allocation and a simpler pair of prices each fail. |
| [answer_lengths.py](answer_lengths.py) | [Which lengths are covered](../damping/four-answers.md#which-lengths-are-covered). Check the allowed J at each length, the infinite tail and the two slope comparisons. |
| [tetracode.py](tetracode.py) and [transcripts.py](transcripts.py) | [Four reports](../damping/error-directions.md) and [the physical controls](../damping/error-controls.md). Check all 5,888 orientations of the occupied pairs and distinguish a coherent merger from erasure. |

The following additional checks run in the general Python replay.
Some apply to larger alphabets. Others test a proposed strategy in the
[earlier challenge at 32 flags](../damping/four-answers.md#a-challenge-at-32-flags).

| Program or data | What it tests |
| --- | --- |
| [dominant.py](dominant.py) | [Any finite alphabet at five and six flags](../damping/dominant.md) when one answer dominates at enough words. Check the seven partitions and the first exception count beyond each guarantee. |
| [column_checks.py](column_checks.py) | [Posterior and hidden-transcript costs](../damping/four-columns.md). The price comparisons are rational. The five-flag entropy example is a floating-point diagnostic. |
| [four_lift.py](four_lift.py) | [Diagonal accumulated effects](../damping/four-local.md), in both directions and including the limitation on the hashing sender. |
| [split_prices.py](split_prices.py), [split_prices.json](split_prices.json) | [Why testing all splits can fail](../damping/split-limits.md). Check five complete lists and the false witnesses. |
| [message_cost.py](message_cost.py), [information_scores.json](information_scores.json) | [Information in the first answer](../damping/first-information.md). Eight scores, with list tests at the shorter lengths. |
| [cube_masks.py](cube_masks.py) | [The same orientation cube](../damping/orientation-cube.md) for all four answers. |
| [rounding.py](rounding.py) and [rounded_counts.py](rounded_counts.py) | [Arbitrarily biased endpoints](../damping/rounded-masks.md). Check the price bounds and the count extension. |
| [rounded_blocks.py](rounded_blocks.py) | [A dependent block of sites](../damping/dependent-block.md), including continuations after a null prefix. |

| New program in version 2.0 | Check |
| --- | --- |
| [flag_geometry.py](flag_geometry.py) | Shared [scalar estimates](../damping/three-reports.md#the-scalar-and-projection-tests). Includes failures of the outside-domain and strict angle comparisons. |
| [three_flags.py](three_flags.py) | [Three missed words](../damping/three-words.md). The four counts for zero through three layers must be 6, 3, 5, 26. |
| [four_flags.py](four_flags.py) | [Common axes](../damping/flag-counts.md#four-flags), both singleton and balanced cut changes and two adverse laws. |
| [five_flags.py](five_flags.py) | [Integer fibers and the two-copy calculation](../damping/flag-counts.md#five-flags). Require 114062 and 126735 in millionths for the two middle cases. |
| [six_flags.py](six_flags.py) | [Strong and weak positions](../damping/flag-counts.md#six-flags). Include all three concentration bounds. |
| [opposite_chains.py](opposite_chains.py) | [Seven through 24](../damping/opposite-chains.md). Check all 18 maximizing count pairs and their upper means against Table 19, including 282561 at seven and 165296 at 24. |
| [long_flags.py](long_flags.py) | [The shorter tail](../damping/long-flags.md). Five ranges cover 25 through 234, then one geometric comparison. Look for 24099, 1872, 8236, 426 and 203 accepted rectangles. |
| [cycle_controls.py](cycle_controls.py) | Bounds on 18 timing pairs and the [biased cycle](../damping/biased-cycle.md). Twelve maximizing sharp partitions on a fixed slice. The unrestricted optimum and exact bit gap rely on the proof. |
| [cycle_rows.py](cycle_rows.py) | [Actual histories](../damping/grid-rows.md), including the full grid, the deletion of probability $`1/23040`$ and perturbations. |

Version 2.0 also runs [three_answers.py](three_answers.py) and
[three_controls.py](three_controls.py) above. The nine original paper programs remain in the run. Six
are described under [One bit or a linear report](#one-bit-or-a-linear-report).

| Other original check | What to look for |
| --- | --- |
| [one_bit.py](one_bit.py) | [All lengths](../damping/one-bit.md) and [the finite prices](../damping/mask-prices.md). The 35 exceptional cases go through a common-name calculation. Require the last line reporting all lengths and a deficit above 0.0008 nats per flag. |
| [sign_words.py](sign_words.py) | [The shorter deterministic measurements](../damping/sign-words.md). The examples use 999,424 and 16,777,216 flags. Both count false hits and the negative response. |
| [quartic.py](quartic.py) | [The noisy experiments](../damping/quartic.md) and [the error bounds](../damping/quartic-check.md). This also uses the arithmetic in [bank_cycle.py](bank_cycle.py). Both report probabilities stay positive. |

For the six score ranges in Table 3 of the paper use the
`--groups` option of [threshold.py](threshold.py). The full
181-bin calculation checks the sign independently of that
rounded display. The [paper guide](../paper/README.md#rebuild-the-pdf)
also gives the separate typesetting command. The general
repository replay includes all 60 extended checks.
Appendix A details the group calculation. Appendices B and C
give the short-length enumeration and all the integer tables
used by [one_bit.py](one_bit.py). For the three-block example in Section 4.1 of the paper and Section 6.1 of the record use `--one-bit` or the general replay.

The six theorem certificates in the record use integer and rational
bounds. The additional clipping examples in `line_controls.py`
use rational masses and floating-point entropy diagnostics. The sign-word calculation uses outward decimal
intervals at 55 digits. The sample entropy identities for
fixed tables use floating point, while the bounds on the
cost of repetition use rational enclosures. The cyclic example
uses 220-digit decimal arithmetic and explicit error bounds
for its timing comparisons. The formula for the bit gap
has a separate analytic proof. The four-answer example uses exact
integer masses and 80-digit decimal arithmetic in the mixed controls.
The optimality and transcript bounds have direct proofs in Appendix L.

## One bit or a linear report

These companion calculations use standard-library Python with assertions.
Use [the paper guide](../paper/README.md#reproduce-the-paper) for the exact
six programs selected by `--one-bit`.
For a fast way into the proof, start with the central
density. From the repository root run

```sh
python3 -BS checks/line_price.py
python3 -BS checks/density.py
python3 -BS checks/threshold.py
python3 -BS checks/bank_steps.py
python3 -BS checks/bank_cycle.py --pilot
python3 -BS checks/bank_cycle.py --fault
python3 -BS checks/bank_cycle.py --full
python3 -BS checks/fixed_maps.py
```

| Check | Expected result |
| --- | --- |
| [Five-cycle](line_price.py) and [remaining endpoints](density.py) | The two prices at the [junction](../damping/line-price.md) pass 1,024 patterns each. Lower margins are 181,085 and 180,878 millionths of a nat. The other program checks the neighboring intervals and both tails. |
| [Deterministic bit](threshold.py) | Look for 1,000 words, 181 bins, the probability between 101310939 and 101310940 in units of $`10^{-20}`$ and the lower gain 10818141 in the same units of nats. The [actual partition](../damping/threshold.md) specifies both outcomes. The last check uses its own target for concentration. |
| [Positive recurrence](bank_steps.py) | The normalizing mass exceeds 1.000067713. The [error bounds](../damping/bank-steps.md) explain the precision of each comparison. |
| [Cyclic sum](bank_cycle.py) | The pilot checks a small instance. The fault reverses the cross term, which must give incompatible intervals. The full run, also the default, verifies a gain over .000067714575 nats on four million flags. [Derivation and enclosures](../damping/bank-cycle.md) |
| [Fixed tables](fixed_maps.py) | An example with 144 histories checks the identity within $`10^{-12}`$ nats. With a million repetitions the first guaranteed net gain is at least 26,149 thousandths of a nat. [Proof for all lengths](../damping/fixed-maps.md) |

Allow about two minutes and 250 MiB on a recent laptop.
The inequalities used for the signs of the gains are
directed. The printed floating diagnostics are for
comparison. No program verifies the entire entropy
argument or measures a quantum device.

## Balanced designs

Use the same Python and a C++17 compiler named clang++
or c++ with signed 128-bit integers and the leading-zero
builtin. Run from the root.

```sh
python3 -BS checks/balanced.py --complete
```

The [runner](balanced.py) verifies the nested hashes
before running code, builds in a temporary directory and
runs one check at a time. Without the option it checks
the files, headers, expansions and scalar comparison
only. Allow about 20 minutes and 500 MiB for the full
run. Time and subdivision counts depend on the machine
and on floating proposals. Require exit zero and the
line **Complete balanced check passed. 84 projection
rows, six early bands and two late covers.**

1. [The cycle proof](../damping/pentagons.md) uses
   [row construction](balanced/rows.py), [potentials](balanced/prices.py)
   and [the first checker](balanced/proof.cpp). The
   [controls](balanced/controls.py) show a failed price
   without a physical witness.
2. [Changing the companion](../damping/companion.md)
   adds [nine rows](balanced/stationary.py) with [transition data](balanced/qprices.py),
   then [27 rows](balanced/span.py) from the [interval](balanced/single.py)
   and [triangle](balanced/double.py). The two lists in the
   last check number their endpoints separately. The
   [second checker](balanced/stationary.cpp) verifies the
   transition and its cost. [A failed estimate](balanced/witness.py)
   uses [nine profiles](balanced/nine.py) and tests a transition
   changed by one unit.
3. [The early argument](../damping/light.md) uses the
   [six bands](balanced/bands.py), [interpolation](balanced/run.py),
   [28 endpoint cases](balanced/all.cpp), [integer solver](balanced/solver.hpp),
   [scalar bounds](balanced/margins.py) and [physical tests](balanced/early_tests.py).
   The latter include 1,336 histories at tolerance $`10^{-10}`$
   and deliberately bad corrections.
4. [The late calculation](../damping/joint-cost.md)
   uses the [driver](balanced/costs.cpp), [price code](balanced/costs.hpp),
   [arithmetic probes](balanced/bounds_test.cpp) and [failure tests](balanced/test_costs.py).
   The [cover wrapper](balanced/covers.py) checks the
   [5,969-row file](balanced/one-light.txt.xz) at ten
   endpoints and the [12,017-row file](balanced/two-light.txt.xz)
   at six. Both are XZ-compressed ASCII rows of 219 signed
   integers in [this order](../damping/local-costs.md#input-and-output).
   The [geometric verifier](balanced/ball.cpp) uses exactly
   their first five fields and the allowed relabelings.
   [Fixtures](balanced/fixtures.py) check 48 points,
   malformed inputs and false covers. Both real tables
   also face missing, altered and impossible price controls.

A complete run establishes the bounds on the printed
families of inequalities. [The proof](../damping/balanced.md)
connects them to probabilities, orders of conditioning,
the repeated experiment and the two slopes.

## All ten edges

The [segment result](../damping/ten-edges.md) requires a
compiled calculation in addition to the Python replay.
Use a C++17 compiler named clang++ or c++ on PATH with
64-bit integers, signed 128-bit integers and the
leading-zero builtin. From the root run

```sh
python3 -BS checks/ten_edges.py --complete
```

The [driver](ten_edges.py) checks the compressed and
expanded hashes, compiles the four new programs in a
temporary directory and rejects malformed or incomplete
inputs. Use a normal Python environment with assertions.
The standard Python replay alone checks the data, the
margins and other examples. It does **not** establish the
two interval bounds. Allow approximately six additional
minutes on the tested computer and 200 MiB of temporary
space. Hardware and compiler differences affect the search.
Do not enable fast-math flags. A search that fails to close
a box leaves the certificate unproved on that run.

| Input | What to check |
| --- | --- |
| [Constants and rates](ten_join.py) | Verify both slopes, the masking cost per label and per bank, and the arithmetic where the two bounds meet. |
| [Early tests](ten_prefix.cpp) | Look for **DIRECT OK** with 18 knots and 4,870,810 assignment and slope combinations, including the [erasure estimates](../damping/selection.md). |
| [Fresh projection](ten_dense.cpp) | Require all seven rows, ten sorted regions apiece and **PASS for [0.01573, 0.1]**. See the [loss-dependent price](../damping/projection.md). |
| [Complete ten-edge data](ten-edges.txt.xz) | The 22,672,988-byte binary expands to 55,587,083 bytes of ASCII. The [format](../damping/ten-check.md#how-to-read-the-input) specifies every field. |
| [Interval verifier](ten_angles.cpp) | Require 20,940 paired rows and the **COVERED** line for 0 and 16,000 in millionths, floor 712 and biases 4,800 and 4,450. Both endpoint prices, every fine likelihood and the whole coarse simplex are needed. |
| [Other price proof](ten_rows.cpp) | Check all 41,880 endpoint rows by a second method. The program prints progress to standard error. Look for **PASS rows=20940 endpoints=41880** with a minimum slack floor of at least 10,000 units of $`10^{-15}`$. It checks prices only. |

The final line must be **PASS all four ten-edge programs**
and the command must exit successfully. The primary
calculation used 60,595,868 price boxes and 17,478,429
simplex nodes in the reference build. The other price
program checked 44,415,868 leaves with a minimum certified
slack of 101,358 units. Counts can change with numerical
proposals. The integer inequalities are mandatory.

The tests include a valid row used on its own. It passes
the edge prices but leaves the posterior simplex
uncovered. Other intentional failures include an altered
price at either endpoint, a missing row, a wrong tilt,
an early cutoff and trailing data. [Original histories](ten_redraw.py)
test the two predictions and reversal at an individual
prefix. [Dependent pairs](ten_change.py) and [the parity
example](ten_histories.py) test the perturbation prices.
[Crossing the two ranges](mixed_cost.py) has two
exact countertests at the same first report.

## Weak and sharp reports

These checks run in the main Python command. Follow
[the two timings](../damping/witnesses.md) for units.
Some comparisons are much smaller than machine epsilon
at the scale of the full yield. Use the integer endpoints.

* [Perturbation formula](weak_response.py), [low degrees
  and local experiments](weak_checks.py), [three-flag
  matrix bounds](weak_radius.py) and [the length test](length_test.py).
  The last program checks exact tails through length 256,
  the crossing inverse, and 24 adverse conditional laws.
  It supplements the [proof at every length](../damping/weak-length.md).
  [The Latin example](latin_gain.py) verifies all 1,000
  input words at both signs and the cost of the
  extra distinction.
* [Five-name witness](marked_gain.py) and [tie-class
  calculation](weak_ties.py). [Rare marked pairs](weak_prices.py)
  prices every crossing reply on a family of nearby signs.
  [Two full intervals](weak_lines.py) checks the retuned
  two-mark reference and the effect of changing the other
  coefficient. [First support calculation](weak_support.py)
  and [the optimizer certificate](weak_timing.py) check
  both compulsory timings on the one-percent input.
  Compare 1,000 balanced cuts early with 892 per sign late.
* [Three-mark measurement](marks.py) with [integer
  guides](mark-inputs.json), [disclosed settings](binary_marks.py),
  [conditional entropy functions](marked_profiles.py) and
  [physical histories and rates](cost_triples.py).
  The positive trial tables are constructed with NumPy
  then checked by integer calculations on every orbit.
  The guide and the fitted kernel hashes must agree.
  Compare the actual late reply with the reversed one.
* [Complementary sectors](complementary.py) compares
  two counting rules on 3,275 sectors. Read the
  [comparison with the December revision](../damping/complementary.md)
  for the scope of that calculation.

## The missing edge

The [main argument](../damping/five-names.md) has **two
computational parts**. The Python replay checks the
random sample, continuous estimates, rates, data and
fixed-prior comparisons. For the complete proof also
run the four-class C++ verifier below. The [older
four-flag calculation](#full-four-flag-sweep) has its own
separate command.

### Four-class certificate

Use a C++17 compiler with signed and unsigned 128-bit
integers and the count-leading-zeros builtin. These
commands assume a Unix environment with `/dev/stdin`.
From the repository root run

```sh
python3 -BS checks/prefix_slack.py
work=$(mktemp -d "${TMPDIR:-/tmp}/joint.XXXXXXXX")
clang++ -std=c++17 -O3 -Wall -Wextra -Werror checks/four_classes.cpp -o "$work/sites"
python3 -BS checks/four_data.py "$work/sites"
```

The first command imports [the 80 tests](sample_edges.py)
and verifies [seven linear corrections](prefix_slack.py),
including all 560 price checks. For the second calculation,
require exit zero, the **ACCEPT** line with 48,905 leaves,
97,809 records, 195,620 vertex checks, maximum depth 46,
and 200,314,880 placement checks. The price controls must
also pass. The final argument to [the data reader](four_data.py)
is the path of the executable you just built. With no
argument the script checks only the data and recomputes
the vertices in decimal arithmetic. A price-only run of
the executable misses the coverage test and cannot
certify the result.

* [The table](late.txt.xz) is a 10,383,044-byte XZ file.
  It expands to 25,397,071 bytes of ASCII. [The proof](../damping/redraw.md#tree-format)
  gives the preorder format. [The verifier](four_classes.cpp)
  checks all subtrees, both orientations, every row sum
  and each of the four bounds at all 4,096 assignments
  per leaf. The predictions are fitted. Only the exact
  directed checks supply the certificate. Failure to
  find a witness for any row leaves that row unresolved.
* [Regression tests](price_faults.py) use [three trial
  rows](price-controls.txt). Two intentionally fail.
  They came from an incorrect numerical fit near a change
  of tangent. The script also tests truncated input,
  invalid depths, normalization, vertex thresholds and
  subdivision order.
* [Five-name checks](joint_redraw.py) test the same-row
  exchange, an omitted high representative and a minority
  orientation shortcut. [Changing inputs](defect_tests.py)
  tests two ordinary positions with a third arbitrary one,
  including a hidden table independent of the other word
  and the class edges separately but informative about
  the edges when used together with that word.
  [Rates and limits](site_rates.py) includes the separate
  three-support calculation, rank error and the balanced
  positive-support test. The direct probability examples
  use numerical diagnostics. The claimed constants use
  rational bounds.

### Other preparations and reports

* [Graph and odds checks](graph_gap.py) cover all 26
  allowed labeled graphs in [the gap argument](../damping/site-gap.md).
  An [independent calculation](graph_again.py) uses
  integer exponential inequalities. At radius .024 the
  cyclic odds intervals all miss one, while .025 fails.
* The [coarse side bound](../damping/side-odds.md) uses
  [the stronger scalar estimate](side_moments.py), with
  686 verified rectangles. [The previous estimate](side_price.py)
  uses different coordinates. [Original examples](side_trials.py)
  check sharp and coarse probabilities in both orders.

### Overlapping signs

Run the full Python replay with NumPy for these results.
The component and history scripts can also be used separately.

* [The test and screen](combined_sign.py) define the
  marks and three inputs. [Direct histories](sign_histories.py)
  give all ranks and the conditional probabilities on
  the explicit [missing](missing.json), [full](full.json)
  and [dense](dense.json) tables. The single-cut proxy
  has [six integer weights](one-cut.json). Entropy
  identities on these tables use tolerance `1e-9` bits.
  The rank lower tests use integer rounding.
* [The explicit tables](combined_checks.py) are checked
  with [grid forecasts](combined_grid.py) and [integer
  logarithm intervals](combined_logs.py). The same
  arithmetic is used for [the revealed settings](hidden_settings.py)
  and [the tie probabilities](combined_fine.py). The upper
  comparisons retain every unused cut.
* [Another optimizer](sign_bounds.py) uses the [original
  cut and site symmetries](sign_cells.py) and [Newton
  updates](sign_newton.py) to propose the 17 separate
  comparisons and then verifies their bounds. It prints
  enclosures in bits. It checks widths below $`10^{-13}`$
  before display rounding and the nine-place table for
  all three fixed inputs. [Reading both products](sign_reading.py)
  also admits a bound before further cuts.
* For the [free optimum](../damping/single-cut.md),
  [the single-cut calculation](one_cut.py) supplies
  trial predictions. [Integer bounds](one_cut_bound.py)
  include 511,784 off-menu choices on plus and 511,272 on
  minus. Require the common value beginning 3.796580753473
  and upper excesses below −.068825 and −.137205 respectively.
  The [recorded trial](one-cut.json) includes both margins.
  A [second support test](combined_support.py) uses
  different trial weights and 286 classes of cuts.

Some scripts are helper modules and print nothing alone.
The optimization routines are sources of candidates.
A different numerical platform may give different trial
points or fail a test. The certified conclusions require
the indicated intervals and complete coverage.

## Sharp reports

Start with the [one-label obstruction](../damping/labels.md)
and [the two actual sign inputs](../damping/sign.md).
The commands below use only the Python standard library
unless NumPy is indicated. Keep the files together.

```sh
python3 -BS checks/site_labels.py
python3 -BS checks/product_signs.py
python3 -BS checks/triangle_price.py
python3 -BS checks/sign_optima.py
python3 -BS checks/sharp_histories.py
```

* [Site labels](site_labels.py) checks 2,625 rows on the
  original sites, including both orders of singleton labels.
  The subdivisions end on 52,665 cones. [A second set of
  predictions](label_collision.py) checks 41 grouped cases
  with scalar quadratics. [Adaptive choices](chosen_labels.py)
  tests changing partitions, the cost of hiding them and
  a violation of the assignment rule. [Local countertests](local_countertest.py)
  include a real row of probability 3/1000 where charging
  every forced bit would require mass 4/3.
* [Product tests](product_signs.py) combine exact checks of
  37,713 multisets with a moment estimate at growing size.
  The short cases have 526, 1,798, 5,142 and 2,732 distinct
  tables within their respective pair types. The [second
  calculation](trit_joint.py) uses NumPy for proposals and
  keeps the multisets separate. It imports [array counts
  and directed logs](trit_boxes.py). Floating-point search
  only proposes positive multipliers. Each program retests
  every column and product with integers. A failure to fit
  a table cannot certify the opposite conclusion.
* [The triangle proof](../damping/triangle.md) includes the
  entire probability simplex. [Check 1](triangle_price.py)
  uses [1,008 triangles](triangle-data.txt) and rejects five
  corrupted inputs. [Check 2](triangle_again.py) uses the
  [other half](triangle-second.txt), with 1,022 triangles.
  [The conditioning tests](triangle_tests.py) verify the
  likelihood ratios and detect an omitted site name.
  The two plain text files are preorder trees of splits
  and integer probabilities. They accompany the programs.
* [Sign optima](sign_optima.py) checks 120 and 84 classes of
  cut tuples on two inputs. Look for `dense adaptive`
  between 3.63213281899 and 3.63213281900 and `dense short`
  between 3.63207051198 and 3.63207051199. It calls the
  [support and inverse test](sign_support.py) for all seven
  optimizations. [Examples](sign_rows.py) include the
  rank-32 row and intentionally incomplete column.
  [Cut geometry](cut_geometry.py) independently checks
  the graph distances and inverse bound. It uses NumPy to
  propose an inverse and checks the residual by integer
  multiplication.
* [Direct enumeration](sharp_histories.py) sums the
  original site probabilities, with both signs, reversal,
  omission, added noise, all six orientation orders and the
  [earlier checksums](../damping/limits.md). The log rates
  are enclosed by directed squaring. Entropy identities
  are diagnostics with absolute tolerance `4e-11` in nats
  or in the stated comparison units. [Rates and errors](sharp_rates.py)
  also checks a two-triple joint reading and the finite
  concentration margins.
* [Orientation price](orientation_price.py) proves two
  one-variable inequalities by directed integer roots and
  log and exponential bounds. The [fresh endpoint tests](fresh_endpoints.py)
  reconstruct the mixed chains and disprove an exchange
  after conditioning on one prefix. The distinction
  between the two draws is used in [the proof](../damping/sharp.md).

Use the main replay to run all these checks. The discovery
fits for the triangle subdivisions are unnecessary. The
tests check constants, finite reductions and physical
examples. The arguments about arbitrary group size,
observation order, completeness and operational rates
are in the mathematical chapters.

## One noisy rule

The [historical Python replay](#historical-replay) checks the [entire triple certificate](predicate_three.py),
the [orbit counts](predicate_count.py) for both sizes and the
two worst cases. **The full four-flag sweep is a separate C++ step.**
The replay verifies its source hash but does not compile or run it.
The [proof](../damping/predicates.md) explains how the finite checks
cover arbitrary reporting probabilities. From the repository root
these individual Python checks use only the standard library.

```sh
python3 -BS checks/predicate_count.py
python3 -BS checks/predicate_three.py
python3 -BS checks/literal_three.py
python3 -BS checks/literal_four.py
```

The three-flag certificate visits 4,480 groups and 224,256
combinations of a cut tuple and a rule. Expect
`FULL_MAX upper_per_flag=3437989/2605056`.
The [literal triple](literal_three.py) and [literal quadruple](literal_four.py)
rebuild boxes directly from sites and use integer powers.
The latter tests 65,536 boxes at the largest four-flag price.
It cannot establish the upper bound on every rule by itself.

### Full four-flag sweep

Use a C++17 compiler with unsigned 128-bit integers and assertions
enabled. The [single source](predicate_four.cpp) needs no additional
libraries. Run in a shell with a writable temporary directory.
The following keeps the executable out of the checkout.

```sh
work=$(mktemp -d "${TMPDIR:-/tmp}/predicate.XXXXXXXX")
clang++ -std=c++17 -O3 -Wall -Wextra -Werror checks/predicate_four.cpp -o "$work/four"
"$work/four"
```

On an Apple silicon Mac the default triple run took tens of seconds
and the four-flag sweep took under a minute after compilation.
Allow extra time on other machines. Check exit zero, the complete
census, zero unresolved cases and both final lines.

```text
cumulative masks=26384 groups=1038792 cuts=174799760 unresolved=0
FULL_MAX k=4 mask=fffe key=0001 ticks=-32,20 upper_per_flag=4491473/3407872
```

The optional arguments are a count limit per class (zero means
all), a number of singleton-color axes (−1 means all) and a time
budget in seconds (default 300, maximum 380). Budget checks are
between masks and before the final report. Exit 2 is incomplete,
exit 1 is inconclusive and exit 3 rejects the command.
A `SUBSET_MAX` run can exit zero after a successful partial check.
Neither that marker nor `CUSTOM_GRID_MAX` establishes the stated
full result.

### Failure controls

The Python control stands alone. Run it from the repository root.
**Expect exit 1** with the weaker estimate below.

```sh
python3 -BS checks/predicate_three.py 16 1024
```

For the compiled tests first [set up the temporary folder and compile four](#full-four-flag-sweep).
Use the same shell. Check that the `work` variable still names that folder.
The normal subset run and compilation should exit zero. **Expect
exit 1 only from the last command** in this block.

```sh
"${work:?use the full four-flag setup first}/four" 8 0 10
clang++ -std=c++17 -O3 -DCELLS=4 checks/predicate_four.cpp -o "${work:?setup required}/coarse"
"${work:?setup required}/coarse" 8 0 10
```

The coarser triple test gives 8287/2048 bits per triple and cannot
certify the sign. The normal subset reports eight masks only.
The four-cell version has seven unresolved masks among those
eight. Neither failure implies a physical gain. Assertions are
required even with compiler optimization.

## Ordered reports

All of the following are included in the Python replay. The
files use only the standard library. Run them at the repository
root with the files kept together.

```sh
python3 -BS checks/conditional_rates.py
python3 -BS checks/endpoint_floor.py
python3 -BS checks/checksum.py
python3 -BS checks/syndromes.py
python3 -BS checks/binary_trial.py
python3 -BS checks/changing.py
```

* [conditional_rates.py](conditional_rates.py) encloses the
  logarithms and both [physical coefficients](../damping/ordered-rate.md).
  It extracts powers of two, sums 25 odd powers for twice the
  inverse hyperbolic tangent, and bounds the positive remainder
  by a geometric series. It also checks all 56 three-site
  choices, 9,216 labelled earlier prices and two sufficient
  concentration sizes.
* [endpoint_floor.py](endpoint_floor.py) checks both sides of
  the [posterior comparison](../damping/bias.md) with exact
  probabilities and finite entropy tolerances. The 16% floor
  gives a margin above 0.00000454 nats per flag against the
  leading threshold. A rare event can lower the minimum to
  one part in a hundred million. [checksum.py](checksum.py)
  tests the correction and [two failures](../damping/limits.md).
* [syndromes.py](syndromes.py) checks the [binary bound](../damping/syndromes.md)
  on 1,124,864 row and matrix cases. Compare 97/81 with
  the corrected 52/81. [binary_trial.py](binary_trial.py)
  uses another valid weight table on all 512 three-by-three
  binary matrices, correlated inputs and a nonuniform example.
* [changing.py](changing.py) tests the [varying-input proof](../damping/changing.md).
  Look for a dependence charge of about 0.5629464 nats that
  is attained in the reconstruction. Five direct examples
  and a separate two-position test use numerical tolerances
  at most a billionth for the entropy comparisons.

```sh
python3 -BS checks/ordered_tables.py
python3 -BS checks/role_check.py
python3 -BS checks/modular_price.py
python3 -BS checks/modular_early.py
python3 -BS checks/modular_late.py
python3 -BS checks/modular_control.py
```

* [ordered_tables.py](ordered_tables.py) uses actual labelled
  probabilities for both triple experiments and checks the
  three and five terms in the same deficit to within two
  ten-billionths of a bit. Scores use directed integer
  logarithms. [role_check.py](role_check.py) enumerates all
  3,375 cut tuples, classifies their feasible roles and
  evaluates the posteriors in the proposed optimal families.
  For 1,296 other feasible tuples it checks classification
  only. The [prediction proof](../damping/majority.md#why-a-better-cut-cannot-earn-more)
  bounds arbitrary randomized replies and establishes the
  two optima together with the attaining witnesses.
* [modular_price.py](modular_price.py) bounds both optima for
  [the noisy residue](../damping/missing.md) with fitted
  forecasts and integer comparisons. The [early](modular_early.py)
  and [late](modular_late.py) verifiers instead start from
  fixed tables and cover 3,984 labelled inequalities per
  full comparison before separately pricing the three outcomes
  in the late case. They extract 96 binary digits of each log
  using lower and upper integer squaring on a 256-bit grid.
  Any uncertain next digit stops the calculation. The [control](modular_control.py)
  reproduces a sign error from averaging the orientations too
  soon. The correct score for the simple response is 3.74055836…
  bits per triple. The compulsory earlier optimum is about
  3.71837563 and omission gives about 3.87744375.

The examples check finite instances and failure cases. Read
the proofs for extensions to correlated inputs, arbitrarily
large banks and the order of limits.

## Prepared pairs

Run these from the repository root. The first three use
only the standard library.

```sh
python3 -BS checks/free_reply.py
python3 -BS checks/prices.py
python3 -BS checks/transpose.py
```

* [free_reply.py](free_reply.py) checks the [two-flag
  protocol](../damping/answer.md). The first calculation
  prints integers in units of ten to the minus fourteen
  ebits per flag. Dividing by ten to the fourteenth gives
  about 0.595600 for the best early decision and 0.696014
  for the simple response. Check the sign reversal and
  the loss of coherence when both survivor types are read.
  [second_reply.py](second_reply.py) verifies the bounds on
  all 225 cut pairs by a separate accounting of within-class
  entropy and the remaining ambiguity. [noisy_reply.py](noisy_reply.py)
  imports that calculation to test the [positive-noise
  limit](../damping/common.md#why-the-law-must-be-fixed).
* [prices.py](prices.py) checks the 18% condition,
  [cycle entropy](../damping/cycles.md), full-support
  example and parity limits. It encloses logarithms by
  extracting powers of two, evaluating 38 terms of the
  odd-power series for twice the inverse hyperbolic tangent,
  and allowing both integer rounding and the geometric
  tail. At length eight the parity bound excludes a
  leading win. At nine the same estimate falls short.
  [cycle_bits.py](cycle_bits.py) uses integer powers
  and a different price. [resampling.py](resampling.py)
  verifies exact identities on two coupled messages using
  prime exponents and counts the legal replacements directly.
* [transpose.py](transpose.py) checks the [PPT comparison](../damping/transpose.md)
  using exact rational elimination, local counts and two
  correlated preparations for which simply multiplying
  marginal traces fails in opposite directions. Look for
  a ceiling below 1.083729 bits on the 13/40 law.
  [prepared.py](prepared.py) checks the two [physical
  coefficients](../damping/prepared.md), the 56 splits,
  a finite-survival reversal and a sufficient bank size.
* [product_credit.py](product_credit.py) uses NumPy
  to check the [extension to complete lists](../damping/resampling.md#a-broader-version-and-its-boundary).
  It forms the pure-state amplitudes and reduced spectra.
  Absolute and relative tolerances are two trillionths.
  Using the wrong posterior or checking only physical
  inputs fails separate controls.

```sh
python3 -BS checks/second_reply.py
python3 -BS checks/noisy_reply.py
python3 -BS checks/cycle_bits.py
python3 -BS checks/resampling.py
python3 -BS checks/prepared.py
python3 -B checks/product_credit.py
```

Keep these files together. The full replay checks all
the input hashes, including those of the shared routines,
before running the comparisons. The programs check finite
inequalities and examples. The proofs of the limits and
the measurement order are in the chapters.

## How much to decode

Start with these two calculations of [a single noisy bit on
three independently prepared flags](../damping/separate.md).
Run the commands at the repository root. Both use the standard library.

```sh
python3 -BS checks/separate.py
python3 -BS checks/second_separate.py
```

Look for a gain of **7.3424881 × 10⁻²⁸ ebits per triple**,
a loss when the sign is reversed and a loss when the odds
rise to 1/1000. The first program prints the gain beside the
change in log size. The latter is much larger. The second
prints the full decimal intervals. The difference cannot
be recovered by subtracting the rounded rates.

* [separate.py](separate.py) checks the prior for all 1,000
  pair words, the later probabilities on cut representatives,
  all five information charges, the compulsory earlier price
  and the conditional loss simulator. [second_separate.py](second_separate.py)
  counts all 91,125 loss rows and verifies the entropy defect
  by an independent series. It also prices revealing the
  three noisy signs.
* [ranking.py](ranking.py) verifies both [public splittings](../damping/coding.md#how-much-a-ranking-saves)
  of the rankings, all orientations and a two-block
  deliberately incorrect decoder. It supplies the log
  intervals for several other scripts. [limits.py](limits.py)
  tests count probabilities, all three-plus-five assignments
  and the conversion to rates. Keep the programs together.

```sh
python3 -BS checks/ranking.py
python3 -BS checks/limits.py
python3 -BS checks/levels.py
python3 -BS checks/decision_order.py
python3 -BS checks/posterior.py
python3 -BS checks/energy.py
```

* [levels.py](levels.py) tests the [group inequality](../damping/levels.md)
  on 125 original cases with one to three flags and the
  common information estimate on 1,000 finite laws. All
  probabilities are rational. Entropy comparisons use a
  tolerance of 2 × 10⁻¹² nats. [decision_order.py](decision_order.py)
  checks the chain identity, all six orders on three unequal
  groups, missed cuts and an example with illegal dependence
  on a later pair, at a tolerance of 5 × 10⁻¹¹ nats.
* [posterior.py](posterior.py) checks five joint laws and
  both terms that share a posterior divergence in [the
  refinement argument](../damping/posterior.md). It uses
  2 × 10⁻¹¹ nats of tolerance. [energy.py](energy.py)
  uses rational square-root enclosures to verify [the
  decisive scalar inequalities](../damping/mixture.md)
  over the full two-dimensional budget, with 35 and 27
  accepted boxes for the two cut sizes.

```sh
python3 -BS checks/cut_masks.py
python3 -BS checks/all_masks.py
python3 -BS checks/bank_cases.py
python3 -BS checks/fresh.py
```

The [unfiltered converse](../damping/fresh.md) uses the
supporting planes in [cut_masks.py](cut_masks.py). It checks
42 patterns and 140 secant intervals. Floating point proposes
trial vectors. Integer powers and rational bounds on logs
decide acceptance. The lower bound on the mean deficit is
0.000861951297636 nats per flag. [all_masks.py](all_masks.py)
repeats the certificate without the monotonicity reduction
on all 1,024 patterns. [bank_cases.py](bank_cases.py) tests
the prefix and derivative arguments at up to three flags
with a tolerance of 4 × 10⁻¹⁰ nats. [fresh.py](fresh.py)
checks the change of reference, dependence prices and a
hidden parity. The all-length conclusions and the code
selection step need the mathematical proofs. The scripts
do not build the large codes or simulate laboratory noise.

## Sharing signals

For the seventh damping edition, start with the two independent
calculations of the [six-signal experiment](../damping/sharing.md).
Use the repository root. These programs use the standard library.

```sh
python3 -BS checks/six.py
python3 -BS checks/second_six.py
python3 -BS checks/disjoint.py
```

Look for these rounded changes in ebits per six.

```text
single 1 change in bits 1.0414739003943e-14 1.0414739003943e-14
product 1 change in bits 1.04147390330198e-14 1.04147390330198e-14
```

The two printed endpoints round to the same value in each
case. [six.py](six.py) checks signed integer log bounds
before display. It verifies the crossing marginal on all
1,000 triple words, all 15,625 survivor probabilities,
nonproduct effects at both labs, early choices, an uninformative
coin, reversed signs and a lottery with the same coarse sign
likelihood. The last three controls lose to independent crossing.

[second_six.py](second_six.py) counts ordered alternatives
by their side sizes and mark lists. A means the one-sign
test and B the four signs. Aplus changes the sign pattern.
The code also tests fewer triples, including two disjoint
ones under a common preparation and two isolated experiments.
It verifies the log-series tail at each argument, calculates
the rank shift and the entropy loss separately, and prints
outward intervals. The [disjoint ceiling](disjoint.py) uses
[signed_bound.py](signed_bound.py) to check a coefficient
for every prior and reply in the signed triple comparison.
The code assumes those two files are in the same directory.

The following programs check the estimates at growing size.

```sh
python3 -BS checks/growth.py
python3 -BS checks/sums.py
python3 -BS checks/product.py
python3 -BS checks/twice.py
python3 -BS checks/flat.py
python3 -BS checks/radius.py
python3 -BS checks/hiding.py
```

* [growth.py](growth.py) checks [the matching law](../damping/growth.md)
  on networks of 6, 9, 12 and 15 axes, the ordered triple
  moments and rational error bounds. The normalized lower
  coefficient in nats is above 0.00002722.
* [sums.py](sums.py) checks the [variance and information
  bounds](../damping/sums.md), including every orientation
  of 4,096 six-axis word types. The triple coefficients need
  not be equal.
* [product.py](product.py) checks the two-sign distance,
  tilted mark means, the direct six-axis expansion and connected
  sets on simple graphs. [twice.py](twice.py) checks the
  [published bound](../damping/overlap.md), including multiple
  shared axes and the decisive numerical contradiction. Look for an upper
  orientation bias below 0.153 and a lower one above 0.1537
  under the hypothesis of a near-optimal rate.
* [flat.py](flat.py) checks all 57 extreme covers, the
  local spaces and a hidden mixture with [uniform survivors](../damping/flat.md).
  [radius.py](radius.py) tests a separate matrix identity
  and the constants in the [finite radius](../damping/radius.md).
* [hiding.py](hiding.py) checks the cost of [delaying the
  translation](../damping/hiding.md), including a small code
  with error probability 45/64 and all the original label
  probabilities. The large code is proved to exist. The
  script does not attempt to build it.

These are finite checks of the stated arguments. The programs
do not certify laboratory precision, global optimality, or
the correctness of a limit by sampling a few sizes.

## A small positive difference

For the sixth damping edition, run these from the repository
root. The first two programs use different ways of handling
the same [triple](../damping/gain.md). Both use integer
bounds for the sign, with no numerical libraries.

```sh
python3 -BS checks/gain.py
python3 -BS checks/second_gain.py
```

The [first program](gain.py) reports the lower and upper
endpoints in units of $`10^{-31}`$ ebits per triple.

```
Gain in units of 10^-31 bits, floor and ceiling 478098168888563765 478098168888563766
```

It checks the common prior, nonproduct effects, physical
masses, two negative controls and the smallest nonzero
Schmidt probabilities used in the finite estimate. The
[second program](second_gain.py) explicitly enumerates
the 1,728 relabelings. It computes the excess log size
and entropy cost separately and checks the same interval
using row probabilities. Reversing the sign or replacing
the report with an independent coin gives a loss with the
same Alice rules. Simply subtracting two short decimal
printouts is unreliable here.

Four more standard-library programs run in the full replay.

```sh
python3 -BS checks/signed_bound.py
python3 -BS checks/moments.py
python3 -BS checks/reply.py
python3 -BS checks/ambiguity.py
```

* [signed_bound.py](signed_bound.py) verifies an upper bound
  on the [whole parameter interval](../damping/binary.md).
  Expect 7 and 11 balanced shapes near zero, then 18 and 39
  shapes including singletons. It checks every interval
  between proposed knots and both endpoints. The grid and
  some forecasts may be proposed numerically. Only rational
  checks determine acceptance.
* [moments.py](moments.py) tests the [endpoint contrasts](../damping/variation.md),
  including all positive orders through five and the constants
  in the recurrence. The proof for larger orders and the
  compactness argument are analytical.
* [reply.py](reply.py) certifies [the cost of committing
  early](../damping/timing.md) on all 100 occupied words with
  a fixed two-signal report. Probabilities and prediction ratios
  are rational. Fewer than a million entropy terms of magnitude
  below 10,000 use 55-digit decimals with correctly rounded
  natural logs. Even allowing $`10^{-42}`$ per addition and
  $`10^{-46}`$ per weighted term gives error below $`10^{-34}`$
  bit before display rounding. Each prediction uses at most
  16 cells and all log arguments are ratios of integer masses.
  The large-bank timing argument is separate and analytic.
* [ambiguity.py](ambiguity.py) enumerates the actual
  [ambiguous outcomes](../damping/ambiguity.md) and checks
  the rate inequalities with rational bounds on the logs.
  It evaluates the binning error bound without building the
  exponentially large code.

## Historical replay

```sh
python3 -B checks/replay.py
```

Use CPython 3.12 or later with assertions, NumPy, `lzma` and
`clang++` with C++17 and `-ftrapv`. Allow several hours on
a recent laptop, two GiB of working memory and a GiB of free
temporary space. We tested CPython 3.14.8 and NumPy 2.4.3 on
macOS on Apple silicon. Time varies with machine load.

The [runner](replay.py) verifies 716 SHA-256 digests before
launching 269 top-level checks in separate processes. It sets
common numerical-library thread limits to one and builds
comparison programs in temporary directories. Keep the complete
`checks/shorter/`, `checks/line_simplex/`, `checks/reversals/`
and `checks/balanced/` folders. The balanced driver verifies its
own 27 inputs. Preserve XZ, gzip and zlib inputs as binary. On a
hash failure, check the revision and checkout settings before
running a modified copy.

The [last line](#reading-the-output) confirms the historical run
only. This run includes all six one-bit programs and all 60 extended
programs. Only `--one-bit` and `--paper` pass `--groups` to
[threshold.py](threshold.py) for Table 3. Run the [matched ordinary
comparison](#damping-at-half-survival) separately.

For one example from the replay, try `python3 -B checks/physical.py`
with NumPy. In the [three-site experiment](../proof/experiment.md#a-small-rejection-with-no-floating-point-premise)
the cutoff changes one observable by about **0.028**. At tolerance
0.05 that looks acceptable, yet the full trace norm of the state
difference is about **0.074**. The replay also tests [the repair](../proof/experiment.md#testing-the-walk-including-a-repair).

[What the scripts check](#what-the-scripts-check) · [Shorter tests](#five-letters-and-shorter-orders)
· [Adverse controls](#adverse-controls)

## What the scripts check

**Original channel controls.** Apply Kraus matrices to the entire reference and input. Compare the two probe choices, erasure, query routing, the heralded Bell branch and the three- and six-use damping rates. [controls.py](controls.py), [examples](../proof/reconstruction.md), [damping](../damping/README.md)

**Routing.** Compare a direct joint twirl with its type expansion, evaluate the correlated marginal, recover the query from both Pauli-complement examples and check the rectangular polar on noncommuting states. [check_routing.py](check_routing.py), [conversion](../proof/conversion.md)

**Finite qutrit experiment.** Evaluate the laboratory-frame signal and full trace norm by dense polar decomposition, dephasing and singular-value cutoff at one to three sites. [physical.py](physical.py), [experiment](../proof/experiment.md)

**Clock walk.** Run a small explicit walk and compare it with the compressed calculation. Test centered sampling, amplification and returned work at one to three sites. [walk.py](walk.py), [finite construction](../proof/finite.md), [experiment](../proof/experiment.md)

**Four rotations.** Apply all four rotations as dense gates at one to four sites. Verify the all-size overlap polynomial through degree 48 with signed 64-bit fixed-point interval centers and integer error radii. [short.py](short.py), [enclose.py](enclose.py), [four-rotation construction](../proof/tangent.md)

**Cost and steering.** Check the resolvent correction, coupled-state witness, resource arithmetic, complex steering and the coherent binomial shift at the displayed sizes. [crosscheck.py](crosscheck.py), [cost](../proof/cost.md), [leading coefficient](../proof/coefficient.md)

**Damping certificates and identities.** Replay the exact 252-use policy at survival one-half. Check small terminal and split cases for both orientations of the partition bound and evaluate the binomial identities and slope-screen inequalities. [certify.py](certify.py), [ceiling.py](ceiling.py), [damping](../damping/README.md)

**Parity.** Compute both one-loss actions and the final guess from complete word histories. Check the small ordinary optima and propagate the new actions through the entire 252-use code. [eight.py](eight.py), [histories.py](histories.py), [parity.py](parity.py), [derivation](../damping/parity.md)

**High loss.** Enclose the constants with rational arithmetic and compare the entropy reduction to complex physical states, including reference correlations. [vacuum.py](vacuum.py), [derivation](../damping/vacuum.md)

The scripts check the stated examples, numerical identities and finite
certificates. The mathematical arguments establish the channel reductions,
the analytic tail of the four-rotation enclosure and the general
partition bound. [Conversion](../proof/conversion.md),
[four rotations](../proof/tangent.md), [damping](../damping/README.md)

## Damping at half survival

The [later 180-site example](../damping/half-survival.md) has a [separate check](#the-180-site-comparison).

To check the **252-use rate above 0.3063014185 ebits per use**,
keep [the cut table](cuts-252.txt.xz), [certify.py](certify.py)
and [parity.py](parity.py) together. Use the standard library
including `lzma`.

```sh
python3 -BS checks/parity.py
```

Require exit zero and a line beginning `Parity certificate` and
ending `beats 0.3063014185`. Compare the [exact integers](#reading-the-output)
and the [physical argument](../damping/parity.md#checking-the-number).
To isolate the effect of the coherent actions, compare with the
first row below. All three rates are achievable lower bounds.

| Comparison | Command and expected output |
| --- | --- |
| Same optimization through size 72, coherent actions disabled | `python3 -BS checks/parity.py --ordinary` prints `Ordinary comparison` and `beats 0.305020785266`. |
| [Original cut policy](../damping/partitions.md#a-finite-rate-certificate) | `python3 -BS checks/certify.py` prints `Certificate` and `beats 0.3050207852`. The final `Hashing alone fails the target` is an expected control. |

For the [small parity examples](#what-the-scripts-check) run
`python3 -BS checks/eight.py` and `python3 -BS checks/histories.py`.
For the [partition bound](../damping/partitions.md#why-bigger-count-cuts-cannot-improve-the-leading-coefficient)
run `python3 -BS checks/ceiling.py`.

## Additional damping checks

From the repository root each command below can also be run
separately. Only the exponent experiment here needs NumPy. As
with the first calculations, run with Python assertions enabled.

| Check | Reproduction and limit |
| --- | --- |
| [Count sectors](sectors.py) | `python3 -BS checks/sectors.py` checks exact mismatch weights through 25 sites, builds two small separable instruments and tests 13,275 rows after partial transpose. The uniform-code fault gives load $`4/3`$ on a forbidden pair. [Proof](../damping/sector.md) |
| [Adaptive overlap](exponent.py) | `python3 -B checks/exponent.py` compares 520 dual identities, a two-use experiment with actual feedback and a three-phase completion. Matrix and scalar tolerance is $`3\cdot10^{-11}`$ absolute. The 252-call bound is exact. [Exponent](../damping/exponent.md) |
| [Bell conversion](finite.py) | `python3 -BS checks/finite.py` verifies 108 product leaves on all 144 input columns, the 18 loss records, the disjointness eigenvalues and the rational gap constant. The uniform LOCC bound requires [the proof](../damping/finite.md). |
| [Pair rates](pool.py) | `python3 -BS checks/pool.py` reconstructs 28,224 paired histories and two smaller comparisons. It scores the hidden switch with all messages and failures. [Rates](../damping/pool.md) |
| [One receiver message](soft.py) | `python3 -BS checks/soft.py` encloses the scalar signs for the [posterior bound](../damping/soft.md) and [stream extension](../damping/stream.md). A 169,344-history fixture exercises a real negative branch and checks the entropy chain within $`2\cdot10^{-10}`$. |
| [Receiver partitions](palette.py) | `python3 -BS checks/palette.py` bounds 79,403 sorted size profiles and checks the assignment condition on all color triples. [Grid proof](../damping/palette.md) and [unrestricted continuation](../damping/continuation.md) |

The log enclosures use the odd series for twice the inverse
hyperbolic tangent after reduction by powers of two. The argument
has magnitude at most $`1/3`$. The omitted tail starting at degree
51 is bounded by $`2z^{51}/(51(1-z^2))`$ for nonnegative $`z`$.
The exact signs and rational checks apply to the indicated
inequalities. The analytic proofs establish the asymptotic
statements, including uniformity over the number of rounds in
the finite Bell example.

## Feedback and decoding

For the quickest way into the new question, run
`python3 -BS checks/signs.py`. It uses the shared label and
matrix routines in [blocks.py](blocks.py). These six programs
need only the Python standard library. The complete replay
checks their hashes along with those above.

| Program | What should survive a challenge |
| --- | --- |
| [halves.py](halves.py) | The first bit leaves four or five hits on each retained grid. Recompute all replies, impossible input choices and terminal ranks. The [mixed response](../damping/halves.md) gives about 2.44553 bits per pair. |
| [ordered.py](ordered.py) | Check [the many-round inequality](../damping/ordered.md) on 5,540 row cases and 31 full column profiles. The rational certificate rounds every upper term up and the comparison limit down. |
| [contrary.py](contrary.py) | A separate decimal calculation enumerates 1,000,704 matrices with sorted column degrees. A legal weighted branch defeats the proposed extension by more than 0.01596 nats in the single-branch inequality. The sign of that failure uses rational arithmetic. |
| [comparison.py](comparison.py) | Verify every [fixed-loss comparison](../damping/comparison.md) on 200,704 input pairs, including words contained entirely in one half. Reducing the singleton diagonal by one makes the matrix test fail. |
| [blocks.py](blocks.py) | Rebuild the two [PPT effects](../damping/ppt.md), apply partial transpose to every matrix entry under both XOR outcomes and check the two comparison norms. Verify [complete diagonal sampling](../damping/tight.md) through three five-hit factors. The wrong hidden-type weights overfill a physical column. |
| [signs.py](signs.py) | Check the [restricted optimum](../damping/signs.md) and rank-six coefficients, including the correction on one-coordinate mismatches. The local control gives a signed contribution of −1/4 on impossible inputs before normalization and zero on the physical vector. |

For example, the ordered calculation reports

```text
Nats per pair 7027/3600 below 2.816061 bits
```

The block calculation displays these two lines. Each decimal
is a prefix of an exact value, verified by a rational enclosure.

```text
Bits per pair and leading coefficient, truncated 2.76024129279 0.51754524239
Bits per pair and leading coefficient, truncated 2.82030885346 0.52880791002
```

For the first line, the [proof](../damping/comparison.md) and
[attainment](../damping/tight.md) cover arbitrary bank size.
The second line uses a larger operation class. Inferring that
either number is an optimum for unrestricted LOCC would go
beyond the calculations. No simulation of an infinite sequence
of quantum operations is part of the checks.

## Tests after the count

Start with [the integer certificate](interval.py). It takes
about a second on the tested machine and needs only Python's
standard library. From the repository root run

```sh
python3 -BS checks/interval.py
```

It prints three disjoint switch brackets and the half-survival
rate. The last value should start with **0.27439102**.
The largest code tested directly is not a limit on the
theorem. The [analytic tail](../damping/interval.md#removing-large-blocks)
handles all larger codes. [subsets.py](subsets.py) applies
the two physical Kraus matrices through seven sites. It
checks 828 reduced-state simulations and rejects 156
dephased replacements. [direction.py](direction.py) tests
both marginals of the additional receiver, off-diagonal
channel entries and the signed forward construction.

The checks below also run in the main replay. They are
deterministic on the indicated inputs. Only the nonlinear
noise check uses NumPy among these additions.

| Program | Question it checks |
| --- | --- |
| [local.py](local.py) | Do all 28,224 histories, both Fourier outcomes and the signs survive the [two-way measurement](../damping/local.md)? The two rational designs give $`221/243`$ and $`305/333`$ overlap. |
| [rows.py](rows.py) | Does the [upper price](../damping/rows.md) cover 254 nonconstant row masks, both parities and the transposed columns? |
| [ranks.py](ranks.py) | Which supports win [at ranks six and seven](../damping/ranks.md)? Checks the two small spectra, the integer mask budgets and the rational margin for the unrestricted rank-seven obstruction. |
| [rectangles.py](rectangles.py) | Does the [exchange calculation](../damping/seven.md#a-numerical-gap-at-seven) account for all 36,864 five-hit product inputs and 115,200 nonzero transposed entries? This also tests a complex branch on the whole space. |
| [coherence.py](coherence.py) and [sharpness.py](sharpness.py) | Test the signed example, [profile charges](../damping/sharpness.md), distinct-word sampling and two perfect rank-five masks. The compression test checks the dimension and union-bound inequalities proving existence. It does not construct the large measurement. |
| [weighted.py](weighted.py) | Check all 1,048,576 entries of each of the two complementary Gram matrices including zeroes. Verify the constants in the [feedback and memory bound](../damping/weighted.md) with integer and rational arithmetic. |
| [readout.py](readout.py) | Reconstruct both XORs and trace out one physical coordinate. Check all 464 binary linear codes through length five. Exact arithmetic tests the [price and signs](../damping/readout.md). The entropy comparison in small examples allows $`10^{-11}`$ absolute error. |
| [noise.py](noise.py) | Check both the physical and sharp bases of the [nonlinear message inequality](../damping/nonlinear.md) with biased and correlated distributions. The grid and tensor checks use $`3\cdot10^{-12}`$ absolute tolerance, alongside 100-digit tests. A fair bit fails at base 0.65. |
| [packing.py](packing.py) | Test the actual crossed-label multiplicities of [complete product codes](../damping/packing.md), the affine examples and exact signs comparing the [adaptive groups](../damping/adaptive.md). |

Each listed file can be run using the same command as the
interval check with the filename replaced. For [noise.py](noise.py)
use the following command so that Python can load NumPy.

```sh
python3 -B checks/noise.py
```

The proofs establish the universal statements. For example,
the [finite separation](../damping/seven.md) uses a polynomial
argument for arbitrary joint maps. Neither the small matrix
replay nor a numerical comparison at a selected dimension can
replace that step.


## Unequal weights and coherent outputs

From the repository root start with the main certificate.

```sh
python3 -BS checks/unequal.py
```

Look for the exact final line

```text
Certified matrices 20831 singular 1 mean limit ln(8) minus 5707/45000
```

A singular case is expected. The probability distribution
is uniform there on a two-by-four rectangle up to swapping
axes and relabeling. The [proof of the cutoff](../damping/unequal.md#first-contact-and-deletion)
excludes a counterexample with more than fourteen cells.
The computation does not have to search a grid of weights.

| Program | What it checks |
| --- | --- |
| [unequal.py](unequal.py) | Two ordered tests, an entropy remainder and integer leading minors. It counts orbits again by averaging over permutations. |
| [stationary.py](stationary.py) and [orbits.py](orbits.py) | [The second proof](../damping/stationary.md) uses different bounds, stationary points and color choices. The audit checks the support counts and expands the coefficients directly. Its example decimal values are diagnostics. |
| [hits.py](hits.py) | [Multiple hits](../damping/hits.md) on 52 losses and 2,296 subsets, including a proposed stronger price comparison that fails. |
| [steer.py](steer.py) | [The weighted experiment](../damping/steering.md) on the original labels, including all completions and impossible inputs. Rational intervals distinguish group sizes from yield. |
| [forests.py](forests.py) | [The grouping theorem](../damping/forests.md) tested on all six orders of a path, a pair of parallel edges and small cycles. It uses exact integer weights and rational cycle checks. Floating entropy tests use slack or absolute tolerances up to $`10^{-12}`$ with the standard relative tolerance for isclose. |
| [merge.py](merge.py) | The [coherent list](../damping/merge.md), both orientations, all effect entries, cancellation outcomes, four corners of the threshold square and contrary controls. |
| [cancellation.py](cancellation.py) | A second mixture and an [upper bound for a continuous family](../damping/cancellation.md) by counting rectangles and bounding derivatives with rational intervals. |
| [interference.py](interference.py) | [Both interference terms](../damping/phase.md) on actual columns, including two complete instruments, nonreal phases, singular matrices and a zero physical mass with positive diagonal mass. Spectral comparisons use $`2\cdot10^{-10}`$ times a mass scale. |

Run any of these programs with the same command and its own
filename, except for the last, which uses NumPy.

```sh
python3 -B checks/interference.py
```

The entropy estimates use natural logarithms within their proofs
unless bits are specified. All rates in the [pair comparison](../damping/unequal.md)
are in ebits per successful pair. Use the actual success frequency
before comparing rates per channel use.

## Who measures first, and what survives?

For the fifth damping edition a short entry point is the check of the
[complete three-signal list](../damping/triple.md#the-complete-list).
Run it from the repository root.

```sh
python3 -BS checks/incidence.py
```

Both crossed tests give $`49/40`$ on that list, where local
ordering would require a nonpositive sum. The preselected
lottery succeeds with probability $`1/512`$. For the full
continuous-weight certificate run

```sh
python3 -BS checks/table.py
```

The expected last line is

```text
Total 12470139 967329 minimum 8601
```

These are the column multisets, the number tested after sorting
the row degrees and the smallest certified margin in units of
$`10^{-8}`$ at a hypothetical contact. This last number is a
check on an inequality, not the gap to the optimal protocol.
The search visits no grid of real or complex weights.

### Reproduce each new calculation

All 24 additions run as part of the [historical replay](#historical-replay). They
also run individually. Run each linked script from the repository root. Use `-B`
instead of `-BS` for the NumPy group, for example
`python3 -B checks/rotation.py`.
For direct numerical runs on a multi-threaded installation,
set the numerical thread limits as in [the runner](replay.py).

| Standard library | What to check |
| --- | --- |
| [line.py](line.py) | The counterexample and the repaired [integer estimate](../damping/line.md), including 800 subintervals for the first segment. |
| [parity_trace.py](parity_trace.py) | [Two sign conventions](../damping/rival.md), 1,680 signed matchings, 70 splits and an exact comparison after partial transposition. |
| [guesses.py](guesses.py) | Four [complete trees](../damping/guesses.md) on all 125,000 pairs of local inputs. The best-guess ceiling uses integer products. Entropies use 48-digit decimals. |
| [table.py](table.py) and [incidence.py](incidence.py) | The continuous [table proof](../damping/table.md), both [crossed sums](../damping/senders.md), all eight mismatch classes, an imaginary off-diagonal entry and its compensating outcome. |
| [coherent.py](coherent.py) | [A complete list](../damping/coherent.md) with 144 cancelling entries. Test the stated cut and both other cuts on the very same list. |
| [crossing.py](crossing.py) and [alternatives.py](alternatives.py) | [One support restriction](../damping/crossing.md) on 1,020 cases, 4,096 physical histories, both 28-shape and 23-transcript tests and [the rank-13 branch](../damping/affine.md). |
| [length.py](length.py) | The [five-symbol estimate](../damping/length.md) and both exact discard thresholds, plus the failure of an entropy ordering after an extra reply. |

| NumPy | What to check |
| --- | --- |
| [first.py](first.py) and [curvature.py](curvature.py) | [Sharp first measurements](../damping/first.md) and [an independent inequality](../damping/curvature.md), including a complex flat-diagonal rank-seven projection, all matrix units and the noncommuting logarithm. |
| [strong.py](strong.py) | The [overlap estimates](../damping/strong.md) and the failure of a one-copy substitution for the marginal comparison. |
| [classes.py](classes.py) and [groups.py](groups.py) | All [21,147 groupings](../damping/classes.md) and the refined [four-class test](../damping/groups.md). Floating updates propose candidates. Integer comparisons decide the claimed signs. |
| [exchange.py](exchange.py) | [Changing a phase](../damping/exchange.md) at fixed column norms changes the actual mean. Check both complementary reports. |
| [acyclic.py](acyclic.py) and [pairs.py](pairs.py) | [The mode basis](../damping/basis.md), [three mismatch tests](../damping/acyclic.md) and 415 rational subintervals for [unequal two-site blocks](../damping/pairs.md). |
| [rival.py](rival.py) | A separate [signed-swap calculation](../damping/rival.md#how-physical-misses-reduce-the-forecast) using the original miss projector, plus the diagonal control. |
| [orientations.py](orientations.py) | An independent [two-direction calculation](../damping/senders.md), including complex columns, a non-diagonal environment and 81 terminal prices. |
| [double.py](double.py) | The [rotated double](../damping/double.md) gives an exact overcharge of $`41/1000`$ in a proposed proof. The calculation imports [incidence.py](incidence.py). |
| [rotation.py](rotation.py) and [endpoints.py](endpoints.py) | [Changing the measurement basis](../damping/rotation.md) by report and by earlier labels in a product basis. Check the actual entropy before reading those labels. |
| [continuous.py](continuous.py) | [Perturbing the basis](../damping/continuous.md) can make every direction entangled. The example includes rank loss. |
| [prefix.py](prefix.py) | All 125 ranks, a singular Alice filter and [twenty complete feedback histories](../damping/prefix.md#checks-in-the-original-coordinates), including both signs and both probability laws. |

The direct spectral and entropy examples are diagnostics.
Each program specifies its tolerances. For example the
three-signal complex measurements allow $`5\cdot10^{-10}`$
absolute error on matrix identities. Exact comparisons use
integer arithmetic or explicitly bounded series. The
mathematical arguments give the domain of each result.

## Reading the output

The last line of the Python replay is

```text
Offline replay passed. Run the additional checks in checks/README.md for complete coverage.
```

Look for the [balanced completion line](#balanced-designs),
`PASS all four ten-edge programs` in [the ten-edge check](#all-ten-edges),
`ACCEPT` in the [four-class check](#four-class-certificate)
and `FULL_MAX` in the [four-flag sweep](#full-four-flag-sweep).
Each command must exit successfully.

The [joint-state example](#joint-error-at-exact-probe-supply) uses
half the trace norm. In the [cutoff experiment](../proof/experiment.md),
trace error is the full trace norm of the state difference, including
the orthogonal failure contribution. `X` and `Y` are real and imaginary
parts of the label coherence observable. At three sites the dense
`X` is about `0.771957306`, the cutoff `X` is about `0.743591318` and
the cutoff full trace error is about `0.074012157`. The walk's printed
Taylor allowance is in ebits under the protocol's accounting.
[Experiment](../proof/experiment.md)

Most floating-point matrix equalities use absolute tolerance
`2e-11` with zero relative tolerance. The recovered routing values
compared to six-place reference values use absolute tolerance `5e-7`.
The scripts give their individual norm and probability margins. Near-zero
residuals and signed zero can vary across numerical libraries.
[Physical controls](controls.py), [routing](check_routing.py),
[qutrit experiment](physical.py)

Look for these exact integer lines in a successful run.

```text
Certificate 3428304169443958808377134244704878386586298092 11239575580059434063334002009414774199014129664 beats 0.3050207852
Numerator 65434889818 over 1125899906842624
```

The first pair is the numerator and denominator of an achievable rate
lower bound in ebits per use. The verifier traverses 35,826 states and
reaches all 21,411 rules in the compressed cut table. Each ASCII row
`n k q sign i left` specifies a sector with `n` sites, `k` input
excitations and `q` survivors. A negative sign exchanges parties and
complements the strings before the cut. After choosing the orientation,
the first group contains `i` occupied sites and `left` unoccupied sites.
The rule's value uses exact combinatorial weights and downward rounding in
units of $`2^{-48}`$. [Cut table](cuts-252.txt.xz), [damping](../damping/README.md)

The second pair above bounds the weighted sum of enclosed coefficient
magnitudes for the squared distance associated with the ideal four
rotations. With the analytic tail below `0.0000003`, the squared
distance is below `0.00006` and the ideal full trace error is below
`0.0155`. [Enclosure](enclose.py), [tail and trace bound](../proof/tangent.md)

The line beginning with
`Parity certificate` must give the integer ratio

```text
3442697943788660178497611000192822172070033692 / 11239575580059434063334002009414774199014129664
```

This gives more than 0.3063014185 ebits per use. Both 252-use
calculations read the same cut data. The second one reoptimizes
the smaller states and adds coherent actions. The
[matched baseline](../damping/parity.md#checking-the-number) switches
off those actions while retaining the same reoptimization.

Three additional lines confirm the finite comparison, the
exponential test and the analytic bound. The displayed upper
limits round outward, as verified by rational comparisons.

```text
Centered singular gap 1 overlap deficit 1/220500
252 calls, target 126 Bell pairs: overlap at most 0.000598950713
Soft upper in bits per pair 2.817090743190 slope 0.528204514349
```

## Adverse controls

- The routing checks deliberately select a wrong output port and change
  the prior. They also remove reference coherence while leaving both
  individual marginals fixed. The joint error detects these changes.
  [Physical controls](controls.py), [routing](check_routing.py)
- Reversing the walk's factors can leave the measured `X` within
  `0.05` of its target while the full trace error exceeds `0.05`.
  Omitting the last of the four rotations also exceeds that full trace
  error threshold on the sampled blocks. [Walk](walk.py), [rotations](short.py)
- The rate verifier rejects malformed counts and duplicate rules. Its
  empty-table control prints `Hashing alone fails the target` after
  checking the same initial state with only the hashing leaves.
  The replay also rejects missing or changed inputs before running any
  checks. [Rate verifier](certify.py), [replay](replay.py)
- A Bell pair checks the denominator in the partition bound. Replacing
  `c+1` by `c+2` gives half the actual one-ebit yield. [Partition check](ceiling.py)

## Reading copy

The [downloadable note](../reading.html) already contains the
mathematics in native MathML. It uses no network to display the
equations and runs no scripts when opened. It includes all the
chapters, a guide to the checks, the disclosure pages and the Python
and C++ source listings. Use
the complete checkout for executable files and numerical tables.
Keep `checks/shorter/`, `checks/line_simplex/`, `checks/reversals/`,
`checks/seven/`, `checks/reports/`, `checks/marginals/`,
`checks/matching/`, `checks/detectors/`, `checks/instruments/`,
`checks/readouts/`, `checks/preparation/`, `checks/short-bank/`,
`checks/ternary/`, `checks/eight-tests/` and `checks/feedback/` intact.
The [shared-mean comparison](shared_means.py) uses
[edge_means.json](edge_means.json) and [physical_means.json](physical_means.json).
The full inventory consists of [the runner](replay.py),
the nested [balanced-design verifier](balanced.py), the
[seven-block](seven/verify.py), [first-report](reports/verify.py),
[matching note](marginals/verify.py), [matching paper](matching/verify.py),
[first-measurement](detectors/verify.py), [qubit](instruments/verify.py),
[qubit draft](readouts/verify.py), [preparation](preparation/verify.py),
[short-bank](short-bank/verify.py), [ternary](ternary/verify.py),
[eight-block](eight-tests/verify.py) and [feedback](feedback/verify.py) verifiers,
and the inputs listed by these programs. The [22](fees22.json), [23](fees23.json)
and [24](fees24.json) prices, [mixed cuts at 23](mixed_fees_23.json)
and [backward comparisons](drift.json) are still required.
The two npm files in `tools/` are separate build inputs.
The numbered equations 1 through 23 belong to the main note.
The damping chapters have their own local notation and numbering.

To rebuild the optional reading copy, use Node.js 24 and npm.
From a clean checkout run

```sh
npm ci --prefix tools --ignore-scripts --no-audit --no-fund
node tools/reading.cjs --index > rebuilt-index.md
cmp contents.md rebuilt-index.md
node tools/reading.cjs > rebuilt.html
cmp reading.html rebuilt.html
```

The first command needs the npm registry or a populated local
cache. The [lockfile](../tools/package-lock.json) pins the exact
Markdown and MathJax build dependencies. The [builder](../tools/reading.cjs)
reads the same Markdown files used on GitHub. It compiles the
math at build time, checks references and joins the chapters
with the supplied [styles](../tools/reading.css) and
[template](../tools/template.html). Use the chapter and subject lists in the builder to change
the order. Regenerate `contents.md` with `--index` before rebuilding
the book. Both comparisons are silent on a byte match. The scientific checks require none of these
optional build tools.
