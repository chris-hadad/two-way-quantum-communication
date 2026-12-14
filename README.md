# Two-way quantum communication from one optimized probe

Can a sender generate entanglement faster by adjusting each channel input to earlier messages from the receiver?

**Our proof gives a negative answer** for finite-dimensional memoryless channels with free two-way classical communication and no initially shared entanglement. Alice can approach capacity by preparing the same optimized pair of systems each time, keeping one and sending the other. The labs may still need to distill arbitrarily many outputs together.

**14 December 2026 UTC · Tenth damping edition · Internal research results.** Chris Hadad directed this work. AI systems developed the mathematics and code and performed internal reviews. We invite scrutiny. There is no outside validation, formal verification or claim of priority. [AI contributions](AI-ASSISTANCE.md) · [Provenance and corrections](PROVENANCE.md)

**[Read the proof](proof/README.md)** &nbsp; · &nbsp; **[Run a check](checks/README.md)** &nbsp; · &nbsp; **[Challenge the argument](#where-to-challenge-the-argument)**

## What can the receiver afford to reveal?

Alice sends two excitations across five sites. Bob saves the
blocks where one excitation survives. A joint measurement lets
him say something about the survivors without reading their
individual locations. Alice then divides each block so its two
occupied sites fall on opposite sides. This can leave entanglement
that the laboratories can recover together.

**One well-chosen bit can help.** In a [three-block experiment](damping/majority.md)
Bob announces which of two site types has a majority. Waiting
for this bit improves the best earlier decision by exactly
**one sixth of an ebit per saved block**, even if Bob may skip
the test. Telling Alice all three types loses that entire gain.
The final rate on this input is still only 0.764160… ebits
per saved block.

**Can this beat three rails when survival is very low?**
Improving the leading coefficient in either [channel setup](damping/ordered-rate.md)
requires **more than 1.320802… ebits per saved block**. Here
are three upper bounds, rounded up, on the stated diagonal
measurements followed by joint distillation.

| What Bob reports | Ebits per saved block |
| --- | ---: |
| [Any noisy Boolean rule](damping/predicates.md) on one binary site label per survivor, with product reports on disjoint triples or quadruples | 1.320000 |
| [Any number of exact parity checks](damping/syndromes.md) on fixed binary labels, including overlapping checks | 1.292482 |
| [Any joint report](damping/bias.md) when changing one survivor multiplies each outcome likelihood by at most 5.25 in either direction | 1.320796 |

Each allows arbitrary correlated preparations of the occupied
pairs and joint replies by Alice. The [general ordered problem](damping/limits.md#what-remains-unresolved)
is open. At positive survival the two-survivor contribution
can [reverse the comparison](damping/prepared.md#why-the-limit-matters).

[Check the finite bounds](checks/README.md#one-noisy-rule)
· [Test the order of decisions](damping/missing.md)
· [Read the evidence and limits](PROVENANCE.md#the-order-of-the-messages)

## Can a bit predictable from the losses still help?

The majority bit has a surprising property. Anyone who knew
the lost sites would already know it. Neither laboratory can
read the losses. The [earlier two-block example](damping/answer.md)
and the [common-part rule](damping/common.md) explain the
fixed-input effect. When the [input law changes with the
bank](damping/changing.md), even very small probabilities can
matter. We give a comparison that still works on independent
inputs with different laws at every position.

### Which preparations can beat the three-rail slope?

There are also tests on the preparation itself. For example
take the most likely pair on each block and average its
probability. At 18% or more a [second possible survivor](damping/resampling.md)
rules out a leading gain in the ordered experiment. At 25% or
more a [bound before measuring](damping/transpose.md)
applies even under PPT operations. A [test of hidden pair
correlations](damping/cycles.md) can detect a problem even
when all small subsets have uniform inputs.

## What if Alice decodes less?

On a very lossy qubit link Bob can sometimes help by saying
less about what survived. Alice sends two excitations across
five sites, retaining a quantum label for the occupied pair.
Bob saves the blocks with exactly one survivor. He can send a
joint message without reading the survivor locations. Alice
uses her labels and his message to divide the sites on each
block, placing the two occupied endpoints on opposite sides.

Group three saved blocks. On each give two sites opposite
signs and the other three a zero. Bob can send a noisy indication of
the product of the three survivor marks without recording
the marks separately.

[One noisy bit on three blocks](damping/separate.md) leaves
more entanglement than any scheme choosing these divisions
one pair at a time on independent inputs. Here the order is fixed or specified by Bob’s message, and
Alice can use the past but cannot look ahead at later pairs.
The gain is only
about **7.34 × 10⁻²⁸ ebits per triple**. What matters is
the difference in tasks. Even if Alice could choose all the
divisions jointly, making her recover the individual site
marks on these same inputs would drive the rate below **1.2**
ebits per saved block. The noisy bit lets her keep more than
**1.29248**.

Can this improve the three-rail coefficient to first order
as survival tends to zero? That requires **more than 1.320802… ebits per saved
block**. We can rule it out in several settings, including
two that allow fully joint decisions by Alice.

| Setting on the five-site blocks | Upper bound in ebits per saved block |
| --- | ---: |
| [Independent pairs and ordered decisions](damping/decisions.md) one pair at a time, any joint message | 1.292482 |
| [Independent pairs and reliable recovery](damping/posterior.md) of fine symbols generated separately, any joint divisions | 1.320053 |
| [Original uniform pairs](damping/fresh.md), arbitrary joint diagonal report and crossing divisions | 1.320685 |

All three tests use diagonal measurements until the crossing
reply, followed by collective distillation. The [ordinary
high-loss optimum](damping/README.md#two-regimes-of-survival)
is open. The [larger gain over independent crossing](damping/gain.md) uses
correlated preparation. It too misses the target.

[Why a bin helps](damping/coding.md#how-much-a-ranking-saves)
· [Run the small comparison](checks/README.md#how-much-to-decode)
· [Check the physical rates](damping/rates.md#comparisons)
· [How these results were obtained](PROVENANCE.md#which-information-must-be-recovered)

## Can the gain grow when the same signals are used twice?

Yes, when the strength of each weak test is held fixed.
[Four triples sharing six signals](damping/sharing.md)
beat two disjoint signed triples at that individual
strength. The [gain grows](damping/growth.md) on connected
groups, but a [bound at every strength](damping/overlap.md)
limits that family to fewer than 1.32076 ebits per saved
block with at most two tests per signal.

### Where the cost can hide

A [hidden translation](damping/hiding.md) can make the initial
cost per signal tend to zero while preserving the rate of
an experiment that pays that cost later. The distribution
of the survivors can even be exactly uniform on every small
subset. That is a different test from using the original
uniform occupied pairs in the table above.

## Other results on amplitude damping

* Through half survival, [four block sizes](damping/interval.md)
  give the optimum for uniform fixed-weight inputs with
  an announced count and one direction of messages per group.
  At half survival the best such rate is about 0.274391
  ebits per use. A [two-way code](damping/parity.md)
  exceeds 0.306301.
* After [one particular bit](damping/halves.md), a [local
  decoder](damping/local.md) improves the yield on those
  measured states. For a [range of target ranks](damping/seven.md)
  two larger operation classes have different optima on
  every finite bank. The result does not separate their
  asymptotic rates.
* On the full channel we find the [exact rate with two
  stronger forms of assistance](damping/README.md#what-additional-coordination-would-buy)
  and an [exponential upper bound](damping/exponent.md)
  valid even with ordinary feedback. At half survival any
  attempt to make 126 Bell pairs with 252 calls has target
  overlap below 0.000599.

### Can unequal weights beat three rails?

[Unequal filters on the original eight-site pair](damping/unequal.md)
cannot beat the three-rail slope with positive reverse information
and diagonal accumulated receiver effects. A [coherent
comparison](damping/merge.md) exposes a limit of that proof.

## Why the answer is surprising

An adaptive protocol can use earlier successes and failures to decide what to send next. In our construction for reproducing the rate with a fixed input, the two laboratories restore a coherent quantum label from an ordinary random sample. The obvious matrix solution acts on both labs at once. It could use as much entanglement as the protocol creates.

[The key cancellation](proof/finite.md#the-absolute-rotations-cancel) lets the labs implement only small relative rotations. [The conversion](proof/conversion.md) accounts for every failure and the additional Bell pairs. It preserves the correlations with a reference for the specified experiment. This still leaves a hard optimization over two-way state distillation.

For one continuous reading copy, open [reading.html](reading.html), choose **Download raw file** on GitHub, and open the saved file in a current browser. The equations work offline. The [Markdown chapters](proof/README.md#reading-order-and-dependencies) can be read directly here.

## Try to catch a mistake

From the repository root, with Python, NumPy and the standard `lzma` module available, run

```sh
python3 -B checks/replay.py
```

The [full four-flag sweep](checks/README.md#full-four-flag-sweep)
additionally requires a separate C++17 command. The Python replay
checks its source, count and hardest case.

In the [three-site example](proof/experiment.md#a-small-rejection-with-no-floating-point-premise), cutting off small singular values changes one observable by about **0.028**. With a tolerance of 0.05 it looks fine. The full state changes by **0.074** in trace norm and fails. The replay includes both that failure and checks of the repair.

## What else is in this edition?

| Result | Evidence and limit |
| --- | --- |
| [Four rotations](proof/tangent.md) | A computer-assisted bound below 0.016 full trace error at every block length for a specified qutrit example. The general proof has a separate vanishing-error argument. |
| [Entanglement cost](proof/cost.md) | Square-root growth can be necessary at fixed accuracy when the sampled block is supplied. [Two examples](proof/coefficient.md) also have an exact leading coefficient at vanishing error. |
| [Amplitude damping at half survival](damping/parity.md) | A direct code gives more than **0.3063014185 ebits per use** by preserving a hidden count. The replay checks a full 252-use policy. |
| [When almost nothing survives](damping/vacuum.md) | A sharp bound for a class of receiver measurements followed by reverse hashing. Whether any two-way protocol beats three rails to first order remains open. |
| [Pooling rare successes](damping/pool.md) | On two eight-site successes a single joint diagonal receiver message cannot beat three rails to first order with the stated hashing rule. The result includes soft weights and a reply. |
| [After a partition](damping/continuation.md) | For those same pairs, if Bob projects the 64 survivor pairs into at least nine nonempty groups after Alice’s message, even unrestricted joint distillation afterward cannot reach the threshold. |

## Where to challenge the argument

* Can a report with [sharply biased conditional decisions](damping/bias.md)
  beat three rails to first order while paying for all outcomes?
  Try [the checksum obstruction](damping/limits.md) before bounding
  the cost of using later pairs.

* In the [two-flag example](damping/answer.md), can a different
  joint message beat the best reply to the parity bit, after
  counting the information revealed at every outcome?
* What extra constraints on the [second survivor](damping/resampling.md)
  follow from having to implement the two messages in order?
  Can they rule out a leading win on all prepared inputs?

* Can a shared clock frequency leave a residual correlation after the [common rotations cancel](proof/finite.md#the-absolute-rotations-cancel)? Check the returned auxiliary registers as well as the signal.
* Does [replacing calls from last to first](proof/conversion.md#one-threshold-and-the-last-to-first-argument) preserve the ideal reference and the promised input on every replacement?
* Can a receiver with measurements spanning many surviving excitations beat the [high-loss bound for small blocks](damping/vacuum.md)? The [finite test](damping/README.md#how-narrow-is-that-finite-test) has a very narrow useful range.
* Can an ordered protocol retain enough of the [three-signal
  advantage](damping/triple.md#the-complete-list) with both
  laboratories merging labels? A [complete counterexample](damping/coherent.md)
  defeats one proposed correction. A different cut detects it.
* Can an intermediate Alice reply save more information about
  the [lost sites](damping/rotation.md#ordered-probabilities-and-clipping)
  than it reveals about Bob’s surviving state?
* Can a local protocol keep enough [interference](damping/phase.md) without paying too much on the other outcomes? Check [what a different threshold rules out](damping/cancellation.md).
* Can a more general receiver report evade both
  [orientation bounds](damping/overlap.md#the-necessary-comparison)?
  The [single sum](damping/sums.md) and a [product of
  overlapping tests](damping/growth.md) behave differently.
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

To report a discrepancy, open a GitHub issue with the revision, chapter and equation or the command, expected result and actual output. A small example or a reference to earlier work is especially useful.

[Prior work](REFERENCES.md) · [How to cite this revision](PROVENANCE.md#citing-and-correcting-a-revision) · [Rebuild the reading copy](checks/README.md#reading-copy)
