# One nonlinear bit versus complete linear reports in entanglement distillation

[Separate paper on matching quantum marginals](matching.md) · [All research results](../README.md)

**Chris Hadad · 19 December 2026 · Public preprint · Internal review only**

[Zenodo article](https://zenodo.org/records/25457944) · [Zenodo companion](https://zenodo.org/records/25458091) · [Hexagon article](https://hexagonmath.org/abs/2612.05074v1)

The Zenodo PDF matches the file here. Hexagon uses a separate
pdfLaTeX build with 30 pages. The section and equation numbers
are shared. Page references here use the 27-page version.

[Read the paper](one-bit.pdf) · [Editable Typst source](one-bit.typ) · [Check the calculations](#reproduce-the-paper) · [Extended proof record](record.md)

Bob knows that one excitation survived. How much should he learn about
where it arrived? A measurement can help Alice choose a cut while
destroying some of the entanglement they could otherwise distill.

In this paper a block has five sites and two occupied positions. Alice
can prepare a joint distribution on the occupied pairs of all saved
blocks. Bob uses one positive diagonal filter per answer. Alice then
chooses separating cuts. The laboratories can distill jointly afterward.
One bit limits **Bob's first answer**, with other communication allowed.

## Three results

| Question | Result | Where to look |
| --- | --- | --- |
| What does a complete linear measurement cost? | At least 0.18 nats per unit of rank over the five-element field, relative to the best early choice of cuts. | Theorem 1, [the column argument](../damping/density.md) and [the five-cycle](../damping/line-price.md) |
| Can one bit improve that early optimum? | Yes. A noisy test works on three blocks. A deterministic projection gives a strict gain on 93.6 billion blocks. Its certified excess of more than 1.08 × 10⁻¹³ nats is for the **entire collection**. | Section 4.1, [the two tables](../damping/gain.md), Theorem 2 and [the rare outcome](../damping/threshold.md) |
| Can one bit match the higher three-rail benchmark? | No. Even with stochastic rules the yield per block is below 1.32077394 ebits at every length. A leading tie in either channel construction needs more than 1.32080208. | Section 2.3, Theorem 3 and [all lengths](../damping/one-bit.md) |

The positive examples establish a distinction between measurements.
The margins are tiny. Neither the unrestricted distillation problem nor
the ordinary two-way capacity of the channel is settled here.

**One check to try by hand.** In Section 4.1, average the two response
tables over the permitted permutations. The preparation must agree
for the two signs on every pair word. Changing the relative mass of
the tables generally destroys this property. At the correct weights,
reversing Bob's bias while keeping the replies turns the gain into a loss.

## Reproduce the paper

Use Python 3.12 or later with assertions enabled. No compiler, NumPy,
data archive or network connection is needed. From the repository root run

```sh
python3 -IBS checks/replay.py --one-bit
```

The [runner](../checks/replay.py) checks all six SHA-256 digests
before starting the first calculation. Require exit zero and
**All six one-bit checks passed.** Allow roughly a minute on a
recent laptop. For a minimal copy keep the runner and the following
six files together in `checks/`. You can also run each file directly.

| Program | What to compare |
| --- | --- |
| [density.py](../checks/density.py) | Endpoints and unbounded interval for Theorem 1. At the junction the unconstrained comparison alone gives less than 0.18. |
| [line_price.py](../checks/line_price.py) | 1,024 patterns for each of two prices. The lower margins round down to 181,085 and 180,878 millionths per rank. |
| [gain.py](../checks/gain.py) | The three-block common preparation, positive gain and two losing controls. |
| [second_gain.py](../checks/second_gain.py) | Direct permutation enumeration and row ratios. Compare 4.78098 × 10⁻¹⁴ ebits per triple with the first calculation. |
| [threshold.py](../checks/threshold.py) | The 181 score bins, both outcomes and the finite concentration estimate. The runner supplies `--groups` for Table 3. |
| [one_bit.py](../checks/one_bit.py) | Both cut shapes, 5,236 joint patterns in the middle range and the two long-length arguments. Compare Table 5 and the Appendix C witnesses. |

The PDF links directly to these [six programs at a fixed revision](https://github.com/chris-hadad/two-way-quantum-communication/tree/5dad2b6fdbfe84dad82288af8640d1567901ac0b/checks).
Their contents are unchanged. At that earlier revision run them
individually. The `--one-bit` convenience option was added here.
A successful run verifies the finite inequalities under the
reductions in the paper. Read the reductions separately.

## Rebuild the PDF

The source contains the tables, formulas and bibliography. With
the Python package `typst==0.15.2` installed, run from the repository
root in a fresh checkout.

```sh
python3 -B - <<'PY'
import typst
typst.compile(
    "paper/one-bit.typ",
    root="paper",
    output="rebuilt.pdf",
    ignore_system_fonts=True,
    timestamp=1797638400,
)
PY
cmp paper/one-bit.pdf rebuilt.pdf
```

The embedded engine identifies itself as Typst 0.15.1. The pinned
build on Apple silicon reproduced the PDF byte for byte. A different
engine or platform can change the output.

## Cite a specific version

Chris Hadad, *One nonlinear bit versus complete linear reports in
entanglement distillation*, preprint, 19 December 2026,
[DOI 10.5281/zenodo.25457944](https://doi.org/10.5281/zenodo.25457944).
For a repository citation include the full Git revision and the path `paper/one-bit.pdf`.
The date alone also occurs on an earlier, much longer document.

The [extended proof record](record.md) preserves the proofs about
larger alphabets, fixed-input examples and the historical numbered
references, with [corrections](../PROVENANCE.md#the-one-bit-paper-and-the-extended-record).
It has a different verification command. The [published long preprint](https://github.com/chris-hadad/two-way-quantum-communication/blob/5dad2b6fdbfe84dad82288af8640d1567901ac0b/paper/one-bit.pdf)
and [earlier versions](record.md#earlier-versions) remain available.

Chris Hadad directed the research. OpenAI Codex developed the arguments,
protocols, verification programs and manuscript. The review is internal.
See [AI contributions and limitations](../AI-ASSISTANCE.md#the-focused-paper).
To flag an error please give the revision, passage, equation and a
counterexample or failing command where applicable.
