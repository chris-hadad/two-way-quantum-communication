# One nonlinear bit versus complete linear reports in entanglement distillation

**Chris Hadad · Preprint 2.0 · 17 December 2026 · Pending outside review and submission**

[Read the 59-page paper](one-bit.pdf) · [Editable Typst source and bibliography](one-bit.typ) · [Repository overview](../README.md)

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

## What changed

Version 2.0 adds [Theorem 4](../damping/three-reports.md), the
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
human verification. See the [AI use record](../AI-ASSISTANCE.md#the-three-answer-proof)
and the [revision history](../PROVENANCE.md#three-answers-at-every-length).

## Reproduce the paper

In a checkout of this revision run the following from the root.
Use Python 3.10 or later with assertions enabled. The twenty
programs need only the standard library. Allow a few minutes
and about 400 MiB of free working memory on a recent laptop.

```sh
python3 -BS checks/replay.py --paper
```

The [runner](../checks/replay.py) verifies the digests of
all twenty programs before starting them. Require exit zero and
**All twenty paper and companion checks passed.** This is a
focused replay. The [full project checks](../checks/README.md)
also need NumPy and a C++17 compiler. No scientific check
loads the PDF or needs the typesetter.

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

For the earlier result used in the discussion, run
`python3 -BS checks/table.py` separately. Its [support calculation](../damping/table.md)
ends with `Total 12470139 967329 minimum 8601`. Theorem 4
uses its own proof at three and the twenty-program replay above.

The earlier three-flag [stochastic experiment](../damping/gain.md)
in Section 6.1 is separate from the twenty programs. The four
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
in entanglement distillation*, preprint, version 2.0,
17 December 2026. Include the repository and the full Git
revision when referring to a proof or check. The [original
21-page version](https://github.com/chris-hadad/two-way-quantum-communication/blob/ece89a9e13a7723e894751e055435576eceefa2d/paper/one-bit.pdf) uses different
section and equation numbers. The [28-page revision
1.1](https://github.com/chris-hadad/two-way-quantum-communication/blob/73acd922e02f06f5fc28b7f3cd1a0bc5ba7834f5/paper/one-bit.pdf)
was the last version before Theorem 4.

Report any error with the revision, equation, failing input
or command. The repository keeps older editions in its history.
