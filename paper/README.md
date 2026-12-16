# One nonlinear bit versus complete linear reports in entanglement distillation

**Chris Hadad · Preprint 1.1 · 16 December 2026 · Pending outside review and submission**

[Read the 28-page paper](one-bit.pdf) · [Editable Typst source and bibliography](one-bit.typ) · [Repository overview](../README.md)

Which part of a survivor word should the receiver measure?
We keep five-site amplitude-damping blocks in which one of
two excitations survives. The receiver makes a diagonal
measurement of the word of surviving sites. The sender
replies with a cut separating the endpoints of each
occupied pair. Each outcome preserves coherence among
the alternatives it retains.

Measuring one nonlinear bit can preserve more entanglement
than the best early choice of cuts. Measuring a complete
linear syndrome of positive rank always falls short of
that benchmark. Even the best binary report in this order
cannot improve the leading coefficient of triple-rail
encoding at high loss. The unrestricted two-way capacity
of the channel remains open.

Theorem 2 certifies a gain above $`1.08\cdot10^{-13}`$
nats **in total** on 93.6 billion saved blocks. Table 4
gives gains **per block** in ebits for other protocols.
The reported block lengths suffice for the proofs. The
paper makes no claim of practical feasibility.

Chris Hadad directed this work. OpenAI Codex developed
the mathematical arguments and protocols, wrote the
verification software and drafted the manuscript.
The first-page disclosure and the contribution statement
after Section 7 describe the extensive AI use and the
limits of the internal checks. We make no claim of independent
human verification. See the [AI use record](../AI-ASSISTANCE.md#the-preprint-and-the-one-bit-limit)
and the [revision history](../PROVENANCE.md#preprint-revision).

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
| Proposition 1 and Section 2.3 | [The physical state and the credit for each count](../damping/counted.md). Check that announcing a side leaves the alternatives within the box coherent. |
| Theorem 1 in Section 3 | [Counting compatible names](../damping/density.md) with [density.py](../checks/density.py). [The five-cycle correction](../damping/line-price.md) with [line_price.py](../checks/line_price.py) checks 1,024 choices at each of two prices. |
| Theorem 2 in Section 4 and Appendix A | [The specified measurement](../damping/threshold.md) with [threshold.py](../checks/threshold.py). The paper option prints the six diagnostic groups from the 181 retained score bins. It uses lower grid entries, conditional frequencies from a twelve-group convolution, and the contributions to the lower estimate divided by the lower yes probability. Only the directed final calculation decides the sign. |
| Section 6.1 | [Sign words](../damping/sign-words.md) with [sign_words.py](../checks/sign_words.py). [Positive quartic odds](../damping/quartic.md) and [error bounds](../damping/quartic-check.md) with [quartic.py](../checks/quartic.py). |
| Earlier noisy comparison | [Four million flags](../damping/bank-bit.md) with [bank_steps.py](../checks/bank_steps.py) and [bank_cycle.py](../checks/bank_cycle.py). The stronger lower bound needs the report divergence in the second check. |
| Proposition 2 in Section 6.2 | [Fixing the decisions](../damping/fixed-maps.md) with [fixed_maps.py](../checks/fixed_maps.py). The output alphabet can change on repetition. |
| Theorem 3 in Section 5 and Appendices B and C | [All lengths](../damping/one-bit.md) and [the small-length certificate](../damping/mask-prices.md) with [one_bit.py](../checks/one_bit.py). The arithmetic covers both cut shapes. The proof connects it to all priors and likelihoods. |

The earlier three-flag [stochastic experiment](../damping/gain.md)
in Section 6.1 is separate from the nine programs. The four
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
    timestamp=1797379200,
)
PY
cmp paper/one-bit.pdf rebuilt.pdf
```

The build is offline once the typesetter is available.
A byte comparison passed with the pinned package on Apple
silicon. A different engine version or platform may produce
a different PDF. Inspect the actual formulas before using
a rebuilt copy. The links in the manuscript
point to the [frozen computational supplement](https://github.com/chris-hadad/two-way-quantum-communication/tree/ece89a9e13a7723e894751e055435576eceefa2d).
All nine programs and the driver are unchanged. The relative
links above include the revised proof explanations.

## Cite a specific version

Chris Hadad, *One nonlinear bit versus complete linear reports
in entanglement distillation*, preprint, version 1.1,
16 December 2026. Include the repository and the full Git
revision when referring to a proof or check. The [original
21-page version](https://github.com/chris-hadad/two-way-quantum-communication/blob/ece89a9e13a7723e894751e055435576eceefa2d/paper/one-bit.pdf) uses different
section and equation numbers.

Report any error with the revision, equation, failing input
or command. The repository keeps older editions in its history.
