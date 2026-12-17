# One nonlinear bit versus complete linear reports in entanglement distillation

**Chris Hadad · Preprint 4.0 · 17 December 2026 · Pending outside review and submission**

[Read the 107-page paper](one-bit.pdf) · [Editable Typst source and bibliography](one-bit.typ) · [Repository overview](../README.md)

Which information should the receiver actually measure? Keep
five-site blocks in which one of two excitations survives
amplitude damping. Bob measures a property of the whole word
of surviving sites. Alice then chooses cuts separating the two
occupied sites at every position.

One nonlinear bit can beat the best early choice of cuts.
Announcing a complete linear syndrome of positive rank always
loses against that benchmark. A third answer can outperform
every bit on a fixed input. **Even three answers fall strictly
short of the triple-rail coefficient at every length** in the
two high-loss conversions. The preparation and both stochastic
rules can be redesigned. Ordinary two-way capacity remains open.

A fourth answer can also help on a fixed input. Yet
[on four saved blocks](../damping/four-axis.md) **any finite number
of answers falls short**, and with four answers only lengths
**7–21** remain open. Use the clickable reading guide on page 3.
The proofs concern the stated measurement order.

## What changed

Version 4.0 strengthens Theorem 6. It excludes four answers
at **22 through 32 flags**, for every joint preparation in the
specified measurement order. The earlier results stand. Use
[the common-orientation proof](../damping/competing-answers.md)
or go straight to Appendix K.

* One reply must work for every reversal of the occupied pairs.
  K.1–K.5 turn this constraint into a bound on how much a
  projection can change when one pair is reversed.
* Only one answer can be used on each word. The calculations
  from 22 through 30 exploit this fact where a separate bound
  on each answer is insufficient. In K.19–K.22, keeping a
  single bit fixed changes the comparison at 22.
* Three companion examples test what the proof can miss.
  Try the [32-flag rank calculation](../damping/hidden-shift.md),
  [one backward walk](../damping/backward-prices.md) or
  [six projections at seven](../damping/six-projections.md).
  The [five-letter test](../damping/five-letter.md) treats
  larger first alphabets when the likelihoods are nearly
  constant on the positive part of each line.

[Version 3.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/734e1951a11ec65861400a1bfca82bfb5b523a2b/paper/one-bit.pdf) added Theorems 5 and
6, Proposition 3 and Appendices I–L. It compared [a local
measurement order](../damping/four-axis.md) with a separable
instrument at four flags. A fourth answer can add exactly
[one eighth of an ebit](../damping/error-directions.md) to the
best three on a fixed input. The former signed comparison in
Appendix K is preserved in that revision and in the chapters on
[signed sums](../damping/signed-tail.md) and [length 33](../damping/suffix-prices.md).

[Version 2.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/f00eb1f5b02486b068da210e3059b5fc6a1296b7/paper/one-bit.pdf) added [Theorem 4](../damping/three-reports.md), the
[biased two-flag example](../damping/biased-cycle.md) and
Appendices D–H. The first three theorem bounds are unchanged.
Use Section 2 for the model and Table 4 for the proof by length.
The newly settled lengths for three answers are **4 through 20**.
At three, Section 7 applies [an earlier bound](../damping/three-reports.md#why-three-flags-were-already-covered)
for any finite first alphabet. Appendix E gives a separate proof
for three answers.
At three flags try to cover all 125 survivor words. At five
look for ten simultaneous approximations to uniform survivor
sets. For 7–24, start with the [nine-flag example](../damping/opposite-chains.md).
For the infinite tail try removing the lower bound on a
reciprocal probability in [the two-price check](../damping/long-flags.md).
The resulting comparison fails on two distinct contrasts.

Theorem 2 certifies a gain above $`1.08\cdot10^{-13}`$
nats **in total** on 93.6 billion saved blocks. Table 5
gives gains **per block** in ebits for other protocols.
The reported block lengths suffice for the proofs. The
paper makes no claim of practical feasibility.

Chris Hadad directed this work. OpenAI Codex developed
the mathematical arguments and protocols, wrote the
verification software and drafted the manuscript.
The first-page disclosure and the contribution statement
after Section 7 describe the extensive AI use and the
limits of the internal checks. We make no claim of independent
human verification. See the [AI use record](../AI-ASSISTANCE.md#the-common-orientations)
and the [revision history](../PROVENANCE.md#one-word-and-four-answers).

## Reproduce the paper

In a checkout of this revision run the following from the root.
Use Python 3.10 or later with the standard library and assertions
enabled. Have `clang++` with C++17 on the path. The check builds
the integer programs in temporary directories. Allow about
15–30 minutes and 600 MiB of working memory on a recent laptop.

```sh
python3 -BS checks/replay.py --paper
```

The [runner](../checks/replay.py) verifies 65 input digests before
starting the calculations. The paper gives the runner's own
SHA-256 under “Computational methods and availability.” Require exit
zero and **All 55 paper and companion checks passed.**
The [full project checks](../checks/README.md) also need NumPy.
The [program guide](../checks/README.md#four-answers-on-one-word)
describes the data and checks for the new calculations.
No scientific check loads the PDF or needs the typesetter.

| Where to look | Argument and program |
| --- | --- |
| Proposition 1 and Section 2.3 | [The physical state and the credit for each count](../damping/counted.md). Check that announcing a side leaves the alternatives within the box coherent. |
| Theorem 1 in Section 3 | [Counting compatible names](../damping/density.md) with [density.py](../checks/density.py). [The five-cycle correction](../damping/line-price.md) with [line_price.py](../checks/line_price.py) checks 1,024 choices at each of two prices. |
| Theorem 2 in Section 4 and Appendix A | [The specified measurement](../damping/threshold.md) with [threshold.py](../checks/threshold.py). The paper option prints the six diagnostic groups from the 181 retained score bins. It uses lower grid entries, conditional frequencies from a twelve-group convolution, and the contributions to the lower estimate divided by the lower yes probability. Only the directed final calculation decides the sign. |
| Section 6.1 | [Sign words](../damping/sign-words.md) with [sign_words.py](../checks/sign_words.py). [Positive quartic odds](../damping/quartic.md) and [error bounds](../damping/quartic-check.md) with [quartic.py](../checks/quartic.py). |
| Earlier noisy comparison | [Four million flags](../damping/bank-bit.md) with [bank_steps.py](../checks/bank_steps.py) and [bank_cycle.py](../checks/bank_cycle.py). The stronger lower bound needs the report divergence in the second check. |
| Proposition 2 in Section 6.2 | [Fixing the decisions](../damping/fixed-maps.md) with [fixed_maps.py](../checks/fixed_maps.py). The output alphabet can change on repetition. |
| Theorem 3 in Section 5 and Appendices B and C | [All lengths](../damping/one-bit.md) and [the small-length certificate](../damping/mask-prices.md) with [one_bit.py](../checks/one_bit.py). The arithmetic covers both cut shapes. The proof connects it to all priors and likelihoods. |
| Theorem 4, Appendix D | [The shared pair law and the projection argument](../damping/three-reports.md) with [flag_geometry.py](../checks/flag_geometry.py). |
| Appendix E | [Three missed words](../damping/three-words.md) with [three_flags.py](../checks/three_flags.py), then [four flags](../damping/flag-counts.md#four-flags) with [four_flags.py](../checks/four_flags.py). |
| Appendix F | [The switching and two-copy arguments](../damping/flag-counts.md#five-flags) with [five_flags.py](../checks/five_flags.py) and [six_flags.py](../checks/six_flags.py). |
| Appendix G | [Opposite orders](../damping/opposite-chains.md) with [opposite_chains.py](../checks/opposite_chains.py). Match the 18 rows of Table 19. |
| Appendix H | [Five prefixes](../damping/long-flags.md) with [long_flags.py](../checks/long_flags.py). Match Table 20 and the coefficients in Table 21. The driver also runs the [earlier comparison](../damping/three-answers.md) and adverse controls in [three_answers.py](../checks/three_answers.py) and [three_controls.py](../checks/three_controls.py). |
| Section 6.3 | [Best bit and unrestricted optimum](../damping/biased-cycle.md), [realized ranks and timing](../damping/grid-rows.md) with [cycle_controls.py](../checks/cycle_controls.py) and [cycle_rows.py](../checks/cycle_rows.py). |
| Theorem 5, Appendix I | [Four splits](../damping/four-axis.md) with [four_axis.py](../checks/four_axis.py) and [four_orbits.py](../checks/four_orbits.py). Compare the six single-split tests and five orbit templates with Tables 23 and 24. |
| Theorem 6 through six | [table.py](../checks/table.py) checks the earlier [three-flag lemma](../damping/table.md). Appendix E gives a second proof for three answers. Use Theorem 5 at four and [the ordered likelihoods](../damping/line-prices.md) at five and six with [five.py](../checks/five.py), [six_ordered.py](../checks/six_ordered.py) and [line_controls.py](../checks/line_controls.py). See Tables 25 and 26. |
| Theorem 6, Appendix K | [One word and four answers](../damping/competing-answers.md). [Joint estimates](../checks/README.md#four-answers-on-one-word) at 22 through 28 and 30, [individual estimates](../checks/projections.py) at 29 and 31 and [from 32 onward](../checks/drift_tail.py), [rate conversion](../checks/projection_rates.py). |
| Proposition 3, Appendix L | [The ternary code](../damping/error-directions.md), [deletion and timing](../damping/error-controls.md), [tetracode.py](../checks/tetracode.py) and [transcripts.py](../checks/transcripts.py). |

The earlier three-flag [stochastic experiment](../damping/gain.md)
in Section 6.1 is separate from the 55 checks. The four
commands below check it, the junction calculation, the six
score ranges in Table 3 and the wrong-sign control, respectively.

```sh
python3 -BS checks/gain.py
python3 -BS checks/line_price.py
python3 -BS checks/threshold.py --groups
python3 -BS checks/quartic.py --controls
```

## Rebuild the PDF

The single source contains the formulas, tables, links and
references. It reads no companion files. With the Python
`typst` package version **0.15.2** available, use this command
from the repository root in a fresh directory tree. It writes
`rebuilt.pdf`. The embedded engine reports Typst 0.15.1 in PDF
metadata. Only its bundled fonts are used.

```sh
python3 -B - <<'PY'
import typst
typst.compile(
    "paper/one-bit.typ",
    root="paper",
    output="rebuilt.pdf",
    ignore_system_fonts=True,
    timestamp=1797465600,
)
PY
cmp paper/one-bit.pdf rebuilt.pdf
```

The build is offline once the typesetter is available.
A byte comparison passed with the pinned package on Apple
silicon. A different engine version or platform may produce
a different PDF. Inspect the actual formulas before using
a rebuilt copy. The paper links to the [original supplement with nine
programs](https://github.com/chris-hadad/two-way-quantum-communication/tree/ece89a9e13a7723e894751e055435576eceefa2d)
for the retained calculations and gives relative program names for the
new arguments. Take the driver, sources and proofs from the **same
revision as this paper**. The [December 16 long-length
comparison](https://github.com/chris-hadad/two-way-quantum-communication/blob/29857a941bd8b9eb9187d4f133fde598919b1af7/damping/three-answers.md)
already includes all five lists of coefficients used in Appendix H.

## Cite a specific version

Chris Hadad, *One nonlinear bit versus complete linear reports
in entanglement distillation*, preprint, version 4.0,
17 December 2026. Include the repository and the full Git
revision when referring to a proof or check. The [original
21-page version](https://github.com/chris-hadad/two-way-quantum-communication/blob/ece89a9e13a7723e894751e055435576eceefa2d/paper/one-bit.pdf) uses different
section and equation numbers. The [28-page revision
1.1](https://github.com/chris-hadad/two-way-quantum-communication/blob/73acd922e02f06f5fc28b7f3cd1a0bc5ba7834f5/paper/one-bit.pdf)
was the last version before Theorem 4. The [59-page revision 2.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/f00eb1f5b02486b068da210e3059b5fc6a1296b7/paper/one-bit.pdf)
was the last before Theorems 5 and 6. The [95-page revision
3.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/734e1951a11ec65861400a1bfca82bfb5b523a2b/paper/one-bit.pdf) gave the signed proof from 33
and left lengths 7 through 32 open.

Report any error with the revision, equation, failing input
or command. The repository keeps older editions in its history.
