# Reproduce the checks

Run this from the repository root with Python 3.10 or later, the Python
`lzma` module and NumPy installed.

```sh
python3 -B checks/replay.py
```

The replay verifies the SHA-256 of every script it calls and the cut table,
then runs the scripts in separate processes with assertions enabled. It sets
common numerical-library thread limits to one. The computation is offline.
The repository pins LF line endings and preserves the XZ policy as binary.
If a hash fails, check the revision and the checkout settings before
running anything from a modified copy.
On the tested build, CPython 3.14.8 and NumPy 2.4.3 on arm64, this
took about 30 seconds with peak memory below 150 MiB per subprocess.
Allow more time on other machines. Most of the time goes to the parity
policy and the four-rotation enclosure. [Replay and input hashes](replay.py)

For a fast check using only the Python standard library, use `python3 -BS checks/certify.py` for the 252-use lower
bound and `python3 -BS checks/ceiling.py` for the partition-bound identities.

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

## Reading the output

The replay finishes with `All checks passed.` Trace error is the full trace
norm of the state difference, with the orthogonal failure contribution
included in the finite qutrit checks. `X` and `Y` are real and imaginary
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

The final line before the success message starts with
`Parity certificate` and must give the integer ratio

```text
3442697943788660178497611000192822172070033692 / 11239575580059434063334002009414774199014129664
```

This gives more than 0.3063014185 ebits per use. Both 252-use
calculations read the same cut data. The second one reoptimizes
the smaller states and adds coherent actions. The
[matched baseline](../damping/parity.md#checking-the-number) switches
off those actions while retaining the same reoptimization.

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
source listings. Use
the repository for the executable files and compressed table.
The numbered equations 1 through 23 belong to the main note.
The damping chapters have their own local notation and numbering.

To rebuild the optional reading copy, use Node.js 24 and npm.
From a clean checkout run

```sh
npm ci --prefix tools --ignore-scripts --no-audit --no-fund
node tools/reading.cjs > rebuilt.html
cmp reading.html rebuilt.html
```

The first command needs the npm registry or a populated local
cache. The [lockfile](../tools/package-lock.json) pins the exact
Markdown and MathJax build dependencies. The [builder](../tools/reading.cjs)
reads the same Markdown files used on GitHub. It compiles the
math at build time, checks references and joins the chapters
with the supplied [styles](../tools/reading.css) and
[template](../tools/template.html). The final comparison is silent
on a byte match. The scientific checks require none of these
optional build tools.
