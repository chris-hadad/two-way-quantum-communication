# Where to challenge the argument

[Research home](README.md) · [How to reproduce a result](checks/README.md) · [Corrections](PROVENANCE.md#citing-and-correcting-a-revision)

Please [open a GitHub issue](https://github.com/chris-hadad/two-way-quantum-communication/issues) with the revision, chapter and equation, or the command, expected result and actual output. A small example or a reference to earlier work is especially useful. Remove private information before posting.

[Channel capacity](#channel-capacity) · [Feedback on saved blocks](#feedback-on-saved-blocks) · [Amplitude damping](#amplitude-damping) · [Qubit instruments](#qubit-instruments)

## Channel capacity

* Can a shared clock frequency leave a residual correlation after the [common rotations cancel](proof/finite.md#the-absolute-rotations-cancel)? Check the returned auxiliary registers as well as the signal.
* Can the [accuracy dependence](proof/joint-simulation.md#accuracy-and-the-order-of-limits)
  be improved? Check the step where a public sample must become
  a coherent program without access to a channel environment.

* Does [replacing calls from last to first](proof/conversion.md#one-threshold-and-the-last-to-first-argument) preserve the ideal reference and the promised input on every replacement?

* Is the [step from a fixed experiment to the asymptotic rate](proof/conversion.md#passage-to-the-rate) valid when the output is imperfect? Check where the proof uses continuity to replace a supremum by a maximum.

## Feedback on saved blocks

### Two blocks and a free preparation

* [All mixtures of two uniform balanced crossings](damping/mixed-inputs.md) obey the silent bound. Can three crossings help? On the mixed support try changing the two shared rows independently. Check the [choice of prices](damping/mixed-prices.md) before averaging.
* In the [63-word comparison](damping/two-crossings.md#four-representative-tables),
  check the weight attached to a table when the original site law
  is correlated. For a different family [test the deduction for a bit](damping/bit-price.md).
* Could a bit with **three strictly interior probabilities** on
  the 25 survivor words beat silence at two blocks? The
  [three-level calculation](damping/ternary.md) assumes that
  the extreme probabilities are zero and one when all three
  levels occur. [Moving the input](damping/moving-support.md)
  can matter even for a single fixed table.

### At eight and beyond

* Can the [hidden parity comparison](damping/hidden-parity.md) survive correlations involving fewer than eight positions? Test a word with zero probability under the actual preparation. Can the same set of answers attain a small loss on both the preparation and the reply?
* For the [two preparations](damping/same-marginals.md),
  does the [test at the same loss](damping/matched-small.md#a-weighted-compatibility-test)
  still work if one first message spans many copies? How many
  more positions could agree at a prescribed gap?

* At eight blocks, what happens beyond the
  [quadratic comparison](damping/simplex.md)? The answer count
  stops helping at that order. Could higher orders distinguish
  still larger alphabets? In the [communication proof](damping/report-cost.md)
  does empirical accuracy suffice to retain the stated yield?

### Counting reports and replies

* At [seven blocks](damping/noisy-lines.md#matching-the-prices),
  can different answers share a price at each name without
  paying twice for predicting the lost site? Check especially
  the [last average](damping/noisy-lines.md#the-last-average).
* At [five flags](damping/line-simplex.md), does one set of
  prices really cover both halves of every cut throughout a
  simplex of likelihoods? Does the [additional loss test](damping/reversals.md#a-letter-that-can-be-lost)
  spend a different part of the deficit at six?
* At [21 flags](damping/shared-edges.md), which of the
  [mean constraints](damping/common-means.md) survive when
  a calculation on each edge has to use both of its actual
  endpoint distributions?
* At three flags, can the [same three missed words](damping/three-words.md)
  be charged across every likelihood, including the exceptional
  adjacent pair? At five, can the [ten middle boxes](damping/flag-counts.md#five-flags)
  evade the two-copy test? At 20 the old [fixed-price obstruction](damping/twenty.md)
  leaves room for the new [opposite orders](damping/opposite-chains.md).
* At [nine flags](damping/reversals.md#paying-once-for-each-word)
  how often could the same cut appear in the replies to one answer?
  Can a fifth answer reach three rails at eight flags or beyond?
  With the input fixed instead, can an unrestricted report improve
  the [color curve](damping/answer-rate.md) beyond the range of
  its six-state certificate?

* Would a much smaller [deterministic measurement](damping/sign-words.md)
  still beat silence? How much of the [linear loss](damping/density.md)
  survives a coherent coarse measurement?

### Dependence and information cost

* Can the two [balanced-design bounds](damping/balanced.md)
  be combined for arbitrary lists of independent inputs?
  Both have to pay for the same first message.

* Can a single report exploit dependence between
  positions from the two ranges of the [balanced family](damping/ten-edges.md)?
  The [overlap estimate](damping/join.md) identifies a possible
  cost. Can the unused information pay it?
* The [weak limit](damping/weak-length.md) picks a
  Latin square. What changes when the measurement is
  strong enough that some reply probabilities hit zero?
  The [one-percent example](damping/weak-timing.md)
  gives a test with a known change of support.

* Can the [small general gap](damping/site-gap.md) reach
  the three-rail threshold on arbitrary independent
  inputs? The odds on a triangle and the side comparisons
  must use one likelihood.

* Can a report evade the [one-label price](damping/labels.md)
  and [the orientation constraints](damping/sharp.md) while
  retaining enough entanglement? Count even the rare replies.

* In the [two-flag example](damping/answer.md), can a different
  joint message beat the best reply to the parity bit, after
  counting the information revealed at every outcome?
* What extra constraints on the [second survivor](damping/resampling.md)
  follow from having to implement the two messages in order?
  Can they rule out a leading win on all prepared inputs?

## Amplitude damping

* Can the [half-survival comparison](damping/half-survival.md) be extended using a reproducible larger policy? Which part of a gain survives reoptimizing the comparison protocol?
* Can a receiver with measurements spanning many surviving excitations beat the [high-loss bound for small blocks](damping/vacuum.md)? The [finite test](damping/README.md#how-narrow-is-that-finite-test) has a very narrow useful range.
* Can an ordered protocol retain enough of the [three-signal advantage](damping/triple.md#the-complete-list) with both
  laboratories merging labels? A [complete counterexample](damping/coherent.md)
  defeats one proposed correction. A different cut detects it.
* Can an intermediate Alice reply save more information about
  the [lost sites](damping/rotation.md#ordered-probabilities-and-clipping)
  than it reveals about Bob’s surviving state?
* Can a local protocol keep enough [interference](damping/phase.md) without paying too much on the other outcomes? Check [what a different threshold rules out](damping/cancellation.md).
* Can a more general receiver report evade both
  [orientation bounds](damping/overlap.md#the-necessary-comparison)?
  The [single sum](damping/sums.md) and a [product of overlapping tests](damping/growth.md) behave differently.
* Can a physically useful message evade both the
  [product-posterior test](damping/posterior.md) and
  [the prior constraint](damping/fresh.md) on the same
  inputs? Price the decisions using the actual cut data.
* Does the [uniform-survivor limit](damping/flat.md) extend to
  strong measurements? Check the full word distribution and
  the [delayed announcement](damping/hiding.md#where-the-cost-returns).

* Can the two laboratories achieve [perfect rank six](damping/ranks.md) after the first bit with local decisions alone? What if the receiver can merge labels coherently?
* Can a protocol beat three rails while meeting both the [communication cost](damping/weighted.md) and the [column overlap requirement](damping/coherence.md)? A negative contribution to the [test on impossible inputs](damping/signs.md) is necessary and can occur even in a lower-rate operation.
* Does the [separable construction](damping/sector.md#select-distinct-words-without-overspending-any-profile) leave room to complete every impossible input? Try the [short check](checks/sectors.py) before testing larger examples.

## Qubit instruments

* [The qubit draft](paper/qubit-instruments.md#where-to-challenge-the-proof)
  gives a score with just five joint outcomes. Test whether a
  different allocation of three active names at both labels
  can evade the comparison in Section 10.4.
* Can the simulator use an identity projector and an arbitrary
  channel to beat [the qubit witness](instruments/shared-choice.md#the-two-bit-test)?
  Check exactly when the first label is determined and why
  reading a second bit yields only a binary measurement at
  that setting. Try the [visibility test](instruments/white-noise.md#a-short-way-to-test-the-discrepancy)
  with the output noise specified there.

[Prior work](REFERENCES.md) · [All chapters](contents.md)
