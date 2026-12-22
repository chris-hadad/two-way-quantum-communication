# Extended proof record for five-site entanglement distillation

[Papers and citations](README.md#papers-and-citations) · [Cite this record](README.md#technical-companion) · [Research home](../README.md)

**Chris Hadad · Technical companion · 19 December 2026 · Internal checks only**

[Zenodo companion](https://zenodo.org/records/25458091) · [Zenodo article](https://zenodo.org/records/25457944) · [Hexagon companion](https://hexagonmath.org/abs/2612.05075v1)

Page references below use the repository and Zenodo PDF.
Hexagon has a separate LaTeX edition.

[Read the record](record.pdf) · [Editable source](record.typ) · [One-bit paper](README.md) · [Corrections and history](../PROVENANCE.md#the-one-bit-paper-and-the-extended-record)

This is the reference for **Theorems 4–6, Propositions 2–3
and Appendices D–V**. It keeps the full experiment, shared
lemmas, original numbering and earlier proofs in one place.
The [one-bit paper](one-bit.pdf) stands on its own. It has
different equation numbers and a much shorter verification path.

Which information should the receiver actually measure? Keep
five-site blocks in which one of two excitations survives
amplitude damping. Bob measures a property of the whole word
of surviving sites. Alice then chooses cuts separating the two
occupied sites at every position.

One nonlinear bit can beat the best early choice of cuts.
Announcing a complete linear syndrome of positive rank always
loses against that benchmark. On a fixed input a third answer
can beat every bit and a fourth can beat every report with
three answers. **Even four possible answers
fall short of the leading three-rail coefficient at every length.**
The comparison allows arbitrary joint preparation and both
stochastic rules. The record excludes a leading tie for every
finite first report through six saved blocks.

The statements concern the specified order of measurements.
Ordinary two-way capacity remains open. See page 3 for a
clickable reading guide or go to page 21 for Theorem 6.

## Proof by length

The [long preprint](https://github.com/chris-hadad/two-way-quantum-communication/blob/5dad2b6fdbfe84dad82288af8640d1567901ac0b/paper/one-bit.pdf) completed the four-answer proof in Theorem 6 and added
the finite-alphabet result at six. [Read the argument by
length](../damping/reversals.md).

The [later seven-flag note](../damping/noisy-seven.md) excludes
both leading three-rail ties for every finite first alphabet in
the same ordered experiment. It allows arbitrary joint
preparations, stochastic reports and either shape of separating
cut at each position. The labs use one positive diagonal square
root per announced outcome, then perform the prescribed local
readouts. A leading tie would need at least eight saved blocks
and at least five first answers. Neither condition is known to
suffice.

| Page | Appendix | What to test |
| ---: | --- | --- |
| 136 | R | [Through six](../damping/reversals.md#a-letter-that-can-be-lost), compare a missing letter with the actual loss. At seven, combine four columns and bound the excess over the line budget. |
| 144 | S | [One law on pairs](../damping/reversals.md#one-law-under-every-reversal) under every reversal. Count the swap signs on two copies of the amplitude. A dominant pattern can spare half the orientations. |
| 158 | T | At eight, ten and twelve, assign one size to each end of a pair. At twelve use 17.0248 for the total in Table 57. |
| 166 | U | [Test the uniform product](../damping/reversals.md#a-calculation-that-fails-even-on-a-product) at nine and eleven. Check that adjacent comparisons charge each orientation at most once. |
| 177 | V | [Use the initial preparation](../damping/reversals.md#paying-once-for-each-word) to limit repeated cuts. Check how often the same word could pay a large charge. |

For the shortest proof through six, use the definitions in J, the line masses in M and the estimate in R. The other arguments at these lengths give separate checks.

[Version 5.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/62a7f1a3aae93536379ad2a3725d6e19d17d2c40/paper/one-bit.pdf)
added the [full five-letter simplex](../damping/line-simplex.md)
in Appendix M and the [shared projections](../damping/shared-edges.md)
at 13–21 flags in N and O. [Matching every mean](../damping/common-means.md)
can still miss a restriction. [The prediction test](../damping/partial-words.md)
in P also works with larger first alphabets at 7–12. [The mass estimate](../damping/large-boxes.md)
in Q bounds the deficit for four answers in terms of the actual
probability of exceptional survivor sets.

[Version 4.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/b4073adfc236dbccdfdfd86ab8276f2664b20cb1/paper/one-bit.pdf) excluded four answers
at **22 through 32 flags**, for every joint preparation in the
specified measurement order. The earlier results stand. Use
[the common-orientation proof](../damping/competing-answers.md)
or go straight to Appendix K.

* One reply must work for every reversal of the occupied pairs.
  K.1–K.5 turn this constraint into a bound on how much a
  projection can change when one pair is reversed.
* The answer likelihoods sum to one on each word. The calculations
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
That revision settled the new lengths **4 through 20**.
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
human verification. See the [AI use record](../AI-ASSISTANCE.md#reversing-pairs-and-counting-answers)
and the [revision history](../PROVENANCE.md#four-answers-at-every-length).

## Reproduce the extended record

In a checkout matching the extended record, run the following
from the root.
Use Python 3.12 or later with LZMA, the standard library and assertions
enabled. Have `clang++` with C++17 and signed 128-bit integers
on the path. The check builds temporary programs and unpacks
the pinned numerical files in a fresh directory. Allow several
hours, two GiB of working memory and a GiB of free space. The
[program guide](../checks/README.md#six-flags-and-the-last-four-answer-cases)
gives short tests and partial restarts.

```sh
python3 -BS checks/replay.py --paper
```

The [runner](../checks/replay.py) verifies 485 input digests before
starting the calculations. The record gives the runner’s own
SHA-256 under “Computational methods and availability.” Require exit
zero and **All 60 paper and companion checks passed.**
The [full project checks](../checks/README.md) also need NumPy.
The [program guide](../checks/README.md#six-flags-and-the-last-four-answer-cases)
describes the data and checks for the record's calculations.
No scientific check loads the PDF or needs the typesetter.

| Where to look | Argument and program |
| --- | --- |
| Proposition 1 and Section 2.3 | [The physical state and the credit for each count](../damping/counted.md). Check that announcing a side leaves the alternatives within the box coherent. |
| Theorem 1 in Section 3 | [Counting compatible names](../damping/density.md) with [density.py](../checks/density.py). [The five-cycle correction](../damping/line-price.md) with [line_price.py](../checks/line_price.py) checks 1,024 choices at each of two prices. |
| Theorem 2 in Section 4 and Appendix A | [The specified measurement](../damping/threshold.md) with [threshold.py](../checks/threshold.py). The `--paper` option prints the six diagnostic groups from the 181 retained score bins. It uses lower grid entries, conditional frequencies from a twelve-group convolution, and the contributions to the lower estimate divided by the lower yes probability. Only the directed final calculation decides the sign. |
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
| Theorem 6 through six, separate comparisons | [table.py](../checks/table.py) checks the earlier [three-flag lemma](../damping/table.md). Appendix E gives a second proof for three answers. Use Theorem 5 at four and [the earlier four-answer bounds](../damping/line-prices.md) at five and six with [five.py](../checks/five.py), [six_ordered.py](../checks/six_ordered.py) and [line_controls.py](../checks/line_controls.py). See Tables 25 and 26. For any finite alphabet through six use Appendix R and `python3 -IBS checks/reversals.py 6`. |
| Theorem 6, Appendix K | [One word and four answers](../damping/competing-answers.md). [Joint estimates](../checks/README.md#four-answers-on-one-word) at 22 through 28 and 30, [individual estimates](../checks/projections.py) at 29 and 31 and [from 32 onward](../checks/drift_tail.py), [rate conversion](../checks/projection_rates.py). |
| Proposition 3, Appendix L | [The ternary code](../damping/error-directions.md), [deletion and timing](../damping/error-controls.md), [tetracode.py](../checks/tetracode.py) and [transcripts.py](../checks/transcripts.py). |

Theorem 6 uses two earlier collections of checks. For Appendix M run
[real_lines.py](../checks/real_lines.py) with its `line_simplex`
directory. For Appendices N and O run [four_answers.py](../checks/four_answers.py)
with `shorter` and the earlier projection modules. Both are included
in `--paper` and in the general replay. The test in Appendix P uses
[partial_words.py](../checks/partial_words.py). The one in Appendix Q
uses [large_boxes.py](../checks/large_boxes.py). See [the earlier
program guide](../checks/README.md#five-letters-and-shorter-orders)
for the expected output.

For Appendices R–V use [reversals.py](../checks/reversals.py) with
the entire `checks/reversals/` directory, [projections.py](../checks/projections.py)
and the matching [runner](../checks/replay.py). The option `words`
checks the final sum at nine and eleven, assuming the local prices.
Run the complete command to check those premises too. The `--paper` option and the general replay include
[all the reversal checks](../checks/README.md#six-flags-and-the-last-four-answer-cases).
The six-check `--one-bit` option omits them.

```sh
python3 -IBS checks/reversals.py words
python3 -IBS checks/reversals.py
```

The earlier three-flag [stochastic experiment](../damping/gain.md)
in Section 6.1 is separate from the 60 checks. The four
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
    "paper/record.typ",
    root="paper",
    output="rebuilt.pdf",
    ignore_system_fonts=True,
    timestamp=1797638400,
)
PY
cmp paper/record.pdf rebuilt.pdf
```

The build is offline once the typesetter is available.
A byte comparison passed with the pinned package on Apple
silicon. A different engine version or platform may produce
a different PDF. Inspect the actual formulas before using
a rebuilt copy. This record links to the [original supplement with nine
programs](https://github.com/chris-hadad/two-way-quantum-communication/tree/ece89a9e13a7723e894751e055435576eceefa2d)
for the retained calculations and gives relative program names for the
new arguments. Take the driver, sources and proofs from the **same
revision as this record**. The [December 16 long-length
comparison](https://github.com/chris-hadad/two-way-quantum-communication/blob/29857a941bd8b9eb9187d4f133fde598919b1af7/damping/three-answers.md)
already includes all five lists of coefficients used in Appendix H.

## Earlier versions

Chris Hadad, *Extended proof record for five-site entanglement
distillation*, technical companion, 19 December 2026,
[DOI 10.5281/zenodo.25458091](https://doi.org/10.5281/zenodo.25458091).
For a repository citation use the path `paper/record.pdf` and the full Git
revision for this corrected companion. For the previous numbered
preprint use [version 6.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/5dad2b6fdbfe84dad82288af8640d1567901ac0b/paper/one-bit.pdf) and
[its exact source](https://github.com/chris-hadad/two-way-quantum-communication/blob/5dad2b6fdbfe84dad82288af8640d1567901ac0b/paper/one-bit.typ).
The [original
21-page version](https://github.com/chris-hadad/two-way-quantum-communication/blob/ece89a9e13a7723e894751e055435576eceefa2d/paper/one-bit.pdf) uses different
section and equation numbers. The [28-page revision
1.1](https://github.com/chris-hadad/two-way-quantum-communication/blob/73acd922e02f06f5fc28b7f3cd1a0bc5ba7834f5/paper/one-bit.pdf)
was the last version before Theorem 4. The [59-page revision 2.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/f00eb1f5b02486b068da210e3059b5fc6a1296b7/paper/one-bit.pdf)
was the last before Theorems 5 and 6. The [95-page revision
3.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/734e1951a11ec65861400a1bfca82bfb5b523a2b/paper/one-bit.pdf) gave the signed proof from 33
and left lengths 7 through 32 open. The [107-page revision
4.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/b4073adfc236dbccdfdfd86ab8276f2664b20cb1/paper/one-bit.pdf) added 22 through 32. The [136-page revision
5.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/62a7f1a3aae93536379ad2a3725d6e19d17d2c40/paper/one-bit.pdf) added 13 through 21.

Report any error with the revision, equation, failing input
or command. The repository keeps older editions in its history.
