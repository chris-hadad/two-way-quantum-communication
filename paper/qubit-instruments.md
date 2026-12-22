# Projective simulation of qubit instruments and the limits of classical readout

[Papers and citations](README.md#papers-and-citations) · [Cite this article](README.md#qubit-instruments) · [Research home](../README.md)

**Chris Hadad · Draft 2 · 22 December 2026 · Preprint · Internal AI review**

[Zenodo, DOI 10.5281/zenodo.25530656](https://zenodo.org/records/25530656) · [Hexagon 2612.06042v1](https://hexagonmath.org/abs/2612.06042v1)

The repository and Zenodo PDFs agree. Hexagon builds its own PDF from the LaTeX source.

[Read the tagged PDF](qubit-instruments.pdf) · [Editable Typst source](qubit-instruments.typ)
· [Reproduce the calculations](../checks/README.md#the-qubit-draft)
· [Contributions](../AI-ASSISTANCE.md#the-qubit-draft)
· [Versions and corrections](../PROVENANCE.md#the-qubit-draft)

A device reports a bit and hands you a qubit. You can ask to read the
qubit in any basis. Even if the device can match the statistics for
**every** test you request, it may be unable to return the right state.

This draft studies a particular simulator. A random setting chooses a
projective measurement of the input qubit. Given its outcome and the
setting, the simulator may run a channel on the projected state and
announce a classical label. It may use the identity projector, keeping
the whole input. Then the setting alone fixes the distribution of the
label. We compare the complete maps, including on an entangled input.

## Try the example

Start with the [four tetrahedral effects](../instruments/shared-choice.md).
Write the name of a vertex as two signs a,b. Report a and prepare
the output qubit in one of two pure states according to b. In
Bloch coordinates use

```math
  (b d,0,\sqrt{1-d^2}),\qquad 0\le d\le1 .
```

At one the second sign can be read perfectly. The two bits together
reveal a measurement that random projective measurements on the input
cannot simulate. Still the instrument passes the rank conditions of
[Khandelwal and Tavakoli](../REFERENCES.md#qubit-instruments).
This contradicts the **sufficiency** direction of Theorem 2 under
their Eq. (1). Their necessary conditions stand.

At distance one half a single classical record can reproduce any
finite readout. It contains the second sign half the time and an
erasure otherwise. The classical response may depend on the test.
Yet no allowed simulator returns the correct qubit. The issue persists
for every positive distance, even as the states become arbitrarily
close. At zero, announcing a and preparing a constant state works.

## What the draft adds

* **Sections 3 and 10.** With a simulator chosen for each requested
  test, all binary readouts work through $`\sqrt{3/2}-1/2`$, sharply.
  Allowing every finite readout lowers the threshold to
  $`0.71221603269588173045\ldots`$. A binary test at one label and
  a three-outcome test at the other suffice for every larger
  distance. Section 3 alone gives a short interval proof. The
  computer-assisted appendix proves the exact bound and identifies
  it by one root of a degree-18 polynomial.
* **Section 4.** A seven-variable convex optimization gives the
  maximum input visibility for positive d. Its limit as d decreases
  to zero lies between 0.8370243 and 0.8370244. Exactly at zero
  the answer is one. The maps themselves converge in diamond norm.
* **Section 8.** A construction using two Euclidean lengths recovers
  the unsharp Pauli white-noise threshold in the original paper.
  It also shows which two signs to change in its auxiliary formulas.
  The three thresholds reported by the authors survive. The draft
  also treats noise restricted to simulable instruments.

Sections 1, 2 and 5–8 give full arguments for the
[earlier research note](https://github.com/chris-hadad/two-way-quantum-communication/blob/ddaeed79ba9f257948db8df6618b7ce417faeaae/instruments/shared-choice.md)
and its companion calculations. The sharp diamond norm guarantee
$`1-\sqrt{2/3}`$ concerns instruments that pass the rank test.
For equality in this or any of three sharp visibility bounds there
must be a binary reading, chosen using the label, that recovers a
tetrahedral measurement after relabeling, with a common choice of
input axes.

## Where to challenge the proof

1. In Theorem 1 swap the order of two labels. The fully separable
   extension must still work. An example of two decompositions that
   cannot be paired would not rule out finding different ones.
2. In Section 3.5 each side can use three names. Check which means
   stay fixed when the weights change, and why the two changes can
   cancel. Replacing the three names with two without paying for
   a change of weights would give an incomplete argument.
   For the exact endpoint, check the
   change in the weights in Section 10.4 and the inequality controlling
   the last angular error in Section 10.9. Keep the full interval
   endpoints throughout Section 10.11.
3. In Section 4.1 keep the sign from transposing the second Pauli
   matrix. Test the split construction at a zero diagonal entry and
   with both corner correlations present.
4. In Section 6.4 allow a channel at the identity projector. Its
   constraint supplies the last step forcing orthogonality.
5. In Section 7 check the action of white noise on the **output**.
   Depolarizing only the input gives a different answer. In Section 8
   check that the physical root lies in the visibility interval.

## Rebuild the PDF

Install the Python package `typst==0.15.2` separately. Its embedded
engine identifies itself as Typst 0.15.1. Use the bundled fonts.
From the root of a fresh checkout run

```sh
python3 -B - <<'PY'
import typst
typst.compile(
    "paper/qubit-instruments.typ",
    root="paper",
    output="rebuilt.pdf",
    ignore_system_fonts=True,
    timestamp=1797897600,
)
PY
cmp paper/qubit-instruments.pdf rebuilt.pdf
```

The source includes the bibliography. Use the exact revision for
a byte comparison on the tested Apple silicon setup. Other platforms
or engines can change the bytes.

For a GitHub citation include the author, title, Draft 2, manuscript
date, this repository's full Git revision and `paper/qubit-instruments.pdf`.
The draft is separate from the papers on [one bit](README.md),
[larger alphabets](record.md) and [matching marginals](matching.md).
Please report any error with the revision and the affected argument
or calculation.
