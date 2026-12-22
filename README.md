# Two-way quantum communication from one optimized probe

**Can a sender share more entanglement by changing each input in response to feedback?** Our proof says that repeating one well-chosen input can approach the same rate. The labs can still use feedback and process many outputs together.

[Start with an example](start.md) · [Proof in five steps](proof/README.md#the-proof-in-five-steps) · [Run a check](#try-to-catch-a-mistake) · [Papers and citations](paper/README.md#papers-and-citations) · [All chapters](contents.md)

**Scope.** A finite-dimensional memoryless channel, free classical messages both ways and no initial shared entanglement. The rate counts Bell pairs per channel use in the limit of many uses and vanishing error. The ordinary capacity of the amplitude damping channel remains open.

**22 December 2026 · Internal results.** Chris Hadad directed the project. AI systems developed the mathematics and code and performed the internal reviews. No outside validation, formal verification or claim of priority. [Contributions](AI-ASSISTANCE.md) · [Evidence and corrections](PROVENANCE.md)

## Why the answer is surprising

A channel with four input levels might transmit two perfectly and erase the other two. Giving all four equal weight yields half a Bell pair per use. Using only the good two yields one. [This example from Das, Bäuml and Horodecki](proof/reconstruction.md#why-optimizing-matters) explains why the choice of input matters. Why can we make that choice once, even if later messages tell us what went wrong?

The [capacity argument](proof/README.md) reduces the rate to the two-way distillable entanglement of a probe output, optimized over input states.

```math
 Q_2(\mathrm{𝒩})=\sup_{\tau}
 E_D\!\left((\mathrm{id}\otimes\mathrm{𝒩})
          (|\phi_\tau\rangle\langle\phi_\tau|)\right).
```

[Singh and Wilde](REFERENCES.md#joint-and-individual-outputs) give the same formula. Our proof preserves correlations across the entire specified experiment. A [cancellation](proof/finite.md#the-absolute-rotations-cancel) makes the operation across labs affordable. Follow [the last-to-first replacement](proof/conversion.md#one-threshold-and-the-last-to-first-argument) and [the proof of (18)](proof/conversion.md#passage-to-the-rate). The supremum needs no continuity assumption on state distillation. Attainment uses an additional continuity theorem.

<a name="what-else-is-in-this-edition"></a>

## Find a result

<a name="other-results-on-amplitude-damping"></a>
<a name="can-unequal-weights-beat-three-rails"></a>

**[Amplitude damping](damping/README.md).** Compare [a 252-use code](damping/parity.md#checking-the-number) with [recent protocols at half survival](damping/half-survival.md). When almost nothing survives, [can anyone beat three rails?](damping/README.md#why-a-quantum-high-loss-coefficient-exists)

<a name="can-feedback-already-help-on-two-blocks"></a>
<a name="how-much-can-small-quantum-states-tell-us"></a>
<a name="how-much-does-an-extra-answer-help"></a>
<a name="what-does-the-order-of-two-measurements-cost"></a>
<a name="can-a-single-bit-beat-silence"></a>
<a name="an-earlier-comparison-on-a-line-of-inputs"></a>
<a name="the-missing-edge-and-fixed-survival"></a>
<a name="how-much-can-the-receiver-reveal"></a>
<a name="one-reply-out-of-3375"></a>
<a name="can-a-bit-predictable-from-the-losses-still-help"></a>
<a name="which-preparations-can-beat-the-three-rail-slope"></a>
<a name="what-if-alice-decodes-less"></a>
<a name="can-the-gain-grow-when-the-same-signals-are-used-twice"></a>
<a name="where-the-cost-can-hide"></a>

**[Feedback on saved blocks](damping/first-tests.md).** In a fixed measurement order, when is it worth learning which sites survived? New results cover [all 4,950 pairs of uniform balanced designs](damping/mixed-inputs.md) at two blocks and [hidden correlations at eight](damping/hidden-parity.md). [More results by question](results.md)

<a name="can-a-bit-and-a-qubit-hide-a-four-outcome-measurement"></a>
<a name="a-test-with-two-bits"></a>

**[Qubit instruments](instruments/README.md).** In a separate simulation problem, can a device pass every requested test yet fail to return the right quantum state?

<a name="preprint"></a>

**[Papers](paper/README.md#papers-and-citations).** One bit, its technical companion, matching quantum marginals and qubit simulation. Each has a guide, PDF, editable source, versioned citation and checks.

## Try to catch a mistake

For a fixed experiment repeated n times, the [joint simulation](proof/joint-simulation.md) uses one probe output per call plus at most order $`\sqrt n`$ extra Bell pairs at fixed accuracy. That order can be necessary. From the repository root with Python 3.12+ and the standard library, run

```sh
python3 -BS checks/joint_flags.py
```

At 1,600 calls look for **0.00332419** individual error and **0.47762336** joint error in half trace norm. This checks [one example and its resource cost](proof/joint-simulation.md#lower-bound-and-an-exact-answer). The [reproduction guide](checks/README.md) separates quick checks from longer verifications.

## Where to challenge the argument

[Channel proof](questions.md#channel-capacity) · [Ordered reports](questions.md#feedback-on-saved-blocks) · [Damping](questions.md#amplitude-damping) · [Qubit simulation](questions.md#qubit-instruments)

Please [open an issue](https://github.com/chris-hadad/two-way-quantum-communication/issues) with the revision, passage or command, expected result and discrepancy. [Prior work](REFERENCES.md) · [Cite this revision](PROVENANCE.md#citing-and-correcting-a-revision)

**Read offline.** On GitHub, open [reading.html](reading.html) and choose **Download raw file**. Open the saved file (about 13 MB) in a current browser for searchable chapters and equations without scripts. Keep the commit link with it. [Read chapter by chapter here](contents.md).
