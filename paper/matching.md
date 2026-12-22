# Matching quantum marginals and different yields in ordered entanglement distillation

[Papers and citations](README.md#papers-and-citations) · [Cite this article](README.md#matching-marginals) · [Research home](../README.md)

**Chris Hadad · 21 December 2026 · Preprint · Internal review only**

[Zenodo, DOI 10.5281/zenodo.25471898](https://zenodo.org/records/25471898)
· [Hexagon, 2612.05267v1](https://hexagonmath.org/abs/2612.05267v1)

The PDF here matches the Zenodo file. Hexagon provides editable
LaTeX and its own typeset PDF. The [later first-measurement
note](../damping/first-tests.md) is separate.

[Read the PDF](matching.pdf) · [Editable Typst source](matching.typ) · [Reproduce the numbers](../checks/README.md#the-matching-paper) · [Contributions](../AI-ASSISTANCE.md#the-matching-paper)

Take eight saved blocks. Label the five sites of each block
around a pentagon. A zero selects one of its edges and a one
selects a diagonal. In both cases sum coherently over every
choice and over which of the two excitations survives.

Use all 128 even-parity strings on one input. On the other use

~~~text
00000000   11111100   11100011   10011011   01010110   00101101
~~~

Add a positive amplitude on the whole binary cube as in Eq. (9).
One observer can keep Bob's entire system and any one complete
block, even its lost excitation. Every such density matrix agrees
between the inputs. This includes the coherences. The two
laboratories themselves have no access to the lost excitation.

## What the difference means

Bob can first report on all surviving names. Alice then announces
a cut separating each occupied pair. Both use one positive diagonal
operator per outcome, after a fixed preparation. On the first input
Bob can skip this first report and still beat every such dialogue on
the second, including dialogues across arbitrarily many independent
copies. At eight, the gap exceeds **0.41 ebits per copy of the
eight blocks** on repetition.

| Saved blocks | Complete blocks matched in addition to Bob | Strict gap in nats per block |
| ---: | --- | ---: |
| 8 | Any one | 0.0359 |
| 54 | Any three | 0.064 |
| Every n from 8 | The larger of one and n/18 rounded down | 0.0359 |
| Every n from 500 | 11% of n rounded down | 0.0100 |

The first two examples are explicit. The long ranges use
existence proofs and can use different inputs. At 500 the
comparison gives **over 7.21 ebits per 500 blocks** on repetition.
An ebit is ln 2 nats. The observer's allowance applies separately
within each copy. The result leaves unrestricted distillable
entanglement and ordinary channel capacity open.

## Where to challenge the proof

1. **Can the off-diagonal entries differ?** Section 3 calculates
   the cross terms of a single vector. Comparing the probabilities
   alone would miss them. In Section 6.1 a field product makes the
   two outputs on the same completion independent.
2. **Can joint messages remove the loss?** Section 4 makes a
   second mathematical draw only after fixing the actual loss
   and both reports. In the definition of Q just before Eq. (13),
   Bob's first likelihood is evaluated on the original survivor.
   Check how it cancels against Eq. (4) in the ratio in Eq. (14).
   Section 4.3 conditions on every mixture bit before the draw
   and pays for removing those bits.
3. **Does conditioning on distance cost too much?** In Eq. (27)
   the first term of the dual weight enumerator is fixed. Only
   the excess needs the penalty in Eq. (35). Theorem 2 gives
   a tradeoff at growing length. Section 7.1 bounds what that
   particular estimate can prove.
4. **Do the rates count failures?** Use the weighted error condition
   following Eq. (5) and the finite concentration calculation in
   Section 8. The fixed-parameter bound is separate from the
   growing-parameter limit.

## From note to paper

The [earlier research note](../damping/same-marginals.md) gives
the [same six words](../damping/matched-small.md), the
[three-basis construction](../damping/matched-long.md) and
[its own checks](../checks/README.md#matching-quantum-states).
The paper adds the explicit 54-block states, improves the two
long-range guarantees, and gives a limiting curve and a bound
on the counting method. Use the paper for those statements.
The earlier one-bit article and extended proof record establish
the experimental context. They are separate preprints on Zenodo,
[10.5281/zenodo.25457944](https://zenodo.org/records/25457944)
and [10.5281/zenodo.25458091](https://zenodo.org/records/25458091).

## Rebuild the paper

The [source](matching.typ) includes the bibliography, tables
and all proofs. The [three-file calculation](../checks/README.md#the-matching-paper)
uses only standard-library Python. To rebuild the PDF, install
the Python package `typst==0.15.2` and run from the repository root
in a fresh checkout.

```sh
python3 -B - <<'PY'
import typst
typst.compile(
    "paper/matching.typ",
    root="paper",
    output="rebuilt.pdf",
    ignore_system_fonts=True,
    timestamp=1797811200,
)
PY
cmp paper/matching.pdf rebuilt.pdf
```

For an exact citation use Chris Hadad, *Matching quantum marginals
and different yields in ordered entanglement distillation*,
21 December 2026, the full Git commit and `paper/matching.pdf`.
AI systems developed the mathematics, software and text under
Chris Hadad's direction. Internal review can share mistakes.
See the [history](../PROVENANCE.md#the-matching-paper) and
[related work](../REFERENCES.md#entanglement-and-reduced-states).
