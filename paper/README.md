# One nonlinear bit versus complete linear reports in entanglement distillation

**Preprint 1.0 · 16 December 2026 · Pending outside review and submission**

[Read the 21-page paper](one-bit.pdf) · [Editable Typst source and bibliography](one-bit.typ) · [Repository overview](../README.md)

Bob sees a word of surviving excitations. Which part of that
word should he actually measure? One nonlinear decision can
leave more entanglement than the best strategy that omits the
report. Every complete linear answer falls short of that same
global ceiling when its rank is positive. Even the best binary
answer in this ordered experiment cannot beat three rails to
first order at high loss.

The advantage over silence is a mathematical distinction at
very large bank sizes. The result does not settle unrestricted
channel capacity. Chris Hadad directed the project. Codex
developed the mathematics, computation, writing and internal
review. See the [contributions](../AI-ASSISTANCE.md) and
[version record](../PROVENANCE.md#one-bit-at-every-length).

## Reproduce the paper

In a checkout of this revision run the following from the root.
Use Python 3.10 or later with assertions enabled. The nine
programs need only the standard library. Allow a few minutes
and about 400 MiB of free working memory on a recent laptop.

```sh
python3 -BS checks/replay.py --paper
```

The [runner](../checks/replay.py) verifies the digests of
all nine programs before starting them. Require exit zero and
**All nine paper and companion checks passed.** This is a
focused replay. The [full project checks](../checks/README.md)
also need NumPy and a C++17 compiler. No scientific check
loads the PDF or needs the typesetter.

| Where to look | Argument and program |
| --- | --- |
| Sections 1–2 | [The physical state and the credit for each count](../damping/counted.md). Check that announcing a side leaves the alternatives within the box coherent. |
| Theorem 1 | [Counting compatible names](../damping/density.md) with [density.py](../checks/density.py). [The five-cycle correction](../damping/line-price.md) with [line_price.py](../checks/line_price.py) checks 1,024 choices at each of two prices. |
| Theorem 2 | [The specified measurement](../damping/threshold.md) with [threshold.py](../checks/threshold.py). The paper option prints the six diagnostic groups from the 181 retained score bins. It uses lower grid entries, conditional frequencies from a twelve-group convolution, and the contributions to the lower estimate divided by the lower yes probability. Only the directed final calculation decides the sign. |
| Section 12 | [Sign words](../damping/sign-words.md) with [sign_words.py](../checks/sign_words.py). [Positive quartic odds](../damping/quartic.md) and [error bounds](../damping/quartic-check.md) with [quartic.py](../checks/quartic.py). |
| Earlier noisy comparison | [Four million flags](../damping/bank-bit.md) with [bank_steps.py](../checks/bank_steps.py) and [bank_cycle.py](../checks/bank_cycle.py). The stronger lower bound needs the report divergence in the second check. |
| Section 13 | [Fixing the decisions](../damping/fixed-maps.md) with [fixed_maps.py](../checks/fixed_maps.py). The output alphabet can change on repetition. |
| Theorem 3 and Appendix A | [All lengths](../damping/one-bit.md) and [the small-length certificate](../damping/mask-prices.md) with [one_bit.py](../checks/one_bit.py). The arithmetic covers both cut shapes. The proof connects it to all priors and likelihoods. |

For a quick entry to the linear argument, or to repeat the
group diagnostic and a deliberately wrong sign, run

```sh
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
    timestamp=1797379200,
)
PY
cmp paper/one-bit.pdf rebuilt.pdf
```

The build is offline once the typesetter is available.
A byte comparison passed with the pinned package on Apple
silicon. A different engine version or platform may produce
a different PDF. Inspect the actual formulas before using
a rebuilt copy. Links to the earlier proofs in the paper
are fixed to their original public revision. Use the relative
paths above for the matching supplement.

Report any error with the revision, equation, failing input
or command. The repository keeps older editions in its history.
