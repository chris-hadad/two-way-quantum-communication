# Results on feedback and distillation

[Research home](README.md) · [Capacity theorem](proof/README.md) · [Damping guide](damping/README.md) · [Qubit instruments](instruments/README.md) · [All chapters](contents.md)

Choose the question first. The first three comparisons concern what the labs do **after** saving quantum states. The fourth returns to the channel. A gain against silence on a fixed state can disappear if the silent protocol can choose another state.

* **Can a message help?** [Two blocks](#can-feedback-already-help-on-two-blocks) · [One nonlinear bit](#can-a-single-bit-beat-silence) · [The one-bit paper](#one-nonlinear-bit-and-its-companion) · [An extra answer](#how-much-does-an-extra-answer-help)
* **What must the labs know?** [Matching small states](#how-much-can-small-quantum-states-tell-us) · [Information left after a message](#how-much-can-the-receiver-reveal) · [Predicting a bit from losses](#can-a-bit-predictable-from-the-losses-still-help)
* **Which operations are allowed?** [Measurement order](#what-does-the-order-of-two-measurements-cost) · [Partial decoding](#what-if-alice-decodes-less) · [Overlapping signals](#can-the-gain-grow-when-the-same-signals-are-used-twice)
* **What rate can a channel attain?** [Direct and assisted rates](#other-results-on-amplitude-damping) · [The half-survival comparisons](damping/half-survival.md) · [Open tests](questions.md#amplitude-damping)

## What changed in the latest comparison?

* At two saved blocks, take any two of 100 balanced ways to cut the sites and mix their uniform crossing laws. [All 4,950 pairs](damping/mixed-inputs.md) now have a sharp bound even for arbitrary finite stochastic first answers and replies. This leaves arbitrary laws on all 100 occupied words open.
* At eight, [two families of dependent preparations](damping/hidden-parity.md) cannot tie three rails to first order. The proof keeps the same preparation for every first answer and charges the reply on its actual distribution. [Check both results](checks/README.md#feedback).

## Can feedback already help on two blocks?

Alice sends two excitations across five sites. Bob counts one
survivor. Save two such blocks. If Bob tells Alice **any
deterministic function** of the two surviving names, even with
25 possible answers, they cannot beat the best yield with Bob
silent in [this order of measurements](damping/first-tests.md).
The exact optimum is log₂ 6 ebits per two blocks on repetition.

The bound also holds for [any noisy report of one yes or no property](damping/two-noisy.md), including asymmetric errors and
any number of outcomes. It extends to a bit with probabilities
[zero, one and any common middle value](damping/ternary.md) in
**any** arrangement. A bit with arbitrary probabilities on an arbitrary input remains open.
[Three blocks give a tiny gain](damping/gain.md#a-weak-test-of-three-survivors).

**Two ways to change the preparation.** Give Alice a free choice
of [63 weights](damping/two-crossings.md). No finite first report
beats optimized silence on that support. Only a line of mixtures
attains it. On [a different family](damping/three-choices.md)
three answers beat every two-answer experiment, even when Alice
can redesign the input for the bit. The advantage survives
[erasing the measured answer](damping/three-trial.md).
Both yields are below unrestricted silence.

* [Try the five-by-five grid](damping/two-saved.md#a-grid-that-defeats-the-first-count)
  · [Run the checks](checks/README.md#first-measurements)
  · [Can a projective measurement simulate the weak test?](damping/weak-simulation.md)
* [A rare bit can witness a gain on a fixed input](damping/extracting-a-bit.md)
  · [Why the best input can change when Alice waits](damping/moving-support.md)
* The higher three-rail target at **eight blocks** needs
  [more than 2,330 effective survivor words](damping/eight-tests.md)
  after the answer, alongside a detectable signal under uniform
  testing. [Uniform replacement noise](damping/detector-noise.md)
  can rule it out even when every word remains possible.

## How much can small quantum states tell us?

On 500 saved five-site blocks, even **all of Bob's system plus
any 55 complete blocks** can have exactly the same density matrix
for two inputs. In the [ordered experiment](paper/matching.md)
the better input gives **over 7.21 more ebits per 500 blocks**
on repetition. Bob can skip his first message there and beat
every joint conversation on the other input. The difference
persists across arbitrarily many copies. The unrestricted
distillation rates remain open.

**[Matching quantum marginals and different yields in ordered entanglement distillation](paper/matching.pdf)**

The [matching preprint](paper/matching.md) starts with six words at
eight blocks and gives a second explicit construction at 54.
The claim at 500 is an existence theorem. The [previous note](damping/same-marginals.md)
gives a weaker guarantee on the long examples.

[Zenodo, DOI 10.5281/zenodo.25471898](https://zenodo.org/records/25471898)
· [Hexagon, 2612.05267v1](https://hexagonmath.org/abs/2612.05267v1)
· [Editable source](paper/matching.typ) · [Check the proof](paper/matching.md#where-to-challenge-the-proof)
· [Run the calculations](checks/README.md#the-matching-paper)
· [AI use](AI-ASSISTANCE.md#the-matching-paper)

## How much does an extra answer help?

**Can a 449th answer help?** [Yes, on eight saved blocks](damping/how-many.md)
when the detector's likelihoods must stay close in a specified
root-mean-square distance. At sufficiently small positive bounds,
every extra answer up to 449 improves on the best shorter
experiment, even with the input reoptimized. The gain is tiny.
The [same input must work for all answers](damping/one-preparation.md#one-price-across-answers).

* [Why 449](damping/simplex.md) · [What a shorter report loses](damping/shortening.md)
* [Why the order of limits matters](damping/report-limits.md#a-hard-subexponential-cap)
  · [What a leading tie would require](damping/rms.md)
* [Run the six checks](checks/README.md#how-many-answers) with standard-library Python.

This leaves open whether a report of **unrestricted strength**
can reach the three-rail benchmark at eight blocks.

## One nonlinear bit and its companion

**[One nonlinear bit versus complete linear reports in entanglement distillation](paper/one-bit.pdf)**

Chris Hadad · 19 December 2026 · Public preprint · Internal review only

On Zenodo, cite [the article, DOI 10.5281/zenodo.25457944](https://zenodo.org/records/25457944)
and [the extended proof record, DOI 10.5281/zenodo.25458091](https://zenodo.org/records/25458091).
These are the same two PDFs as in this repository. The
[Hexagon version of the article](https://hexagonmath.org/abs/2612.05074v1)
and [the Hexagon companion](https://hexagonmath.org/abs/2612.05075v1)
are typeset from LaTeX. Use the files here for page references.
The later studies have their own arguments and checks.

In the five-site experiment, any complete linear syndrome of positive
rank leaves less entanglement than the optimum with Bob silent. A single nonlinear bit can improve even the best
early choice of measurements. The gain is very small. Start
with the [three-block example](damping/gain.md) to see what
changes when Bob reverses his answer.

[Source and bibliography](paper/one-bit.typ) · [Six numerical checks](paper/README.md#reproduce-the-paper) · [AI use](AI-ASSISTANCE.md#the-focused-paper) · [What changed](PROVENANCE.md#the-one-bit-paper-and-the-extended-record)

```sh
python3 -IBS checks/replay.py --one-bit
```

The paper needs only standard-library Python for its calculations.
The [extended proof record](paper/record.md) contains the work on
larger alphabets through the four-answer theorem. The
[seven-block note](damping/noisy-seven.md) has its own proof
and numerical check.

## What does the order of two measurements cost?

Save five-site blocks in which one of two excitations reaches
Bob. Alice can prepare a joint distribution on all the occupied
pairs. Bob reports something about the surviving sites. Alice
then splits the sites into two groups at each position, separating
the occupied pair. Can they match the high-loss rate of sending
one excitation over three rails?

**Four possible first answers fall short at every length.**
Through **seven saved blocks** the same is true of every finite
first report. A leading tie in this experiment would need at
least eight blocks and at least five first answers. We do not
know if any number suffices.

* [Seven blocks, any finite report](damping/noisy-seven.md).
  Start with [one block](damping/noisy-seven.md#where-a-false-gain-comes-from).
  Throwing away a noisy answer seems to leave 1.50 bits of
  entanglement. The physical state pays less than half an ebit.
  At seven, a [single adjustment on each word](damping/noisy-lines.md#the-same-word-on-seven-lines)
  lets us bound all the answers together.

* [The four-answer proof by length](damping/reversals.md) allows Bob to
  measure the entire word with a noisy instrument. The input
  and reply can be optimized together. In the two conversions
  the leading coefficients are below **0.528320541** and
  **0.528320651** respectively. Three rails give **0.52832083357…**.
* [Try a uniform product](damping/reversals.md#a-calculation-that-fails-even-on-a-product).
  At nine and eleven blocks a tempting bound pays each answer
  too much. There is only one distribution of occupied pairs
  and one unit of probability to spend on each word.
* [Reverse a pair](damping/reversals.md#one-law-under-every-reversal).
  A letter that seldom triggers a particular answer can be
  lost on the other side of the cut. At six we can rule out an
  arbitrarily detailed report. At [13 through 21](damping/shared-edges.md)
  different orders of reversal have to use the same state.
* [Why the probabilities matter](damping/hidden-shift.md). At 32 flags
  the mean log rank exceeds the target. The actual entanglement in
  the same example falls short by more than five ebits. At seven
  flags, waiting for an answer can improve the choice of cuts even
  though omitting that measurement does better still.
* On [one fixed input](damping/error-directions.md) a fourth answer
  can still add exactly **one eighth of an ebit** over the best
  three. Bob locates a single error in a ternary codeword. Four
  exposed outcomes suffice if he can revisit a site. With disjoint
  queries on proper subsets the minimum is twelve.
* On [four blocks](damping/four-axis.md) the upper bound
  in this order is 3.662030 nats. A complete list of product
  operations on the same spaces can exceed 3.665144. At
  [five blocks](damping/split-limits.md), testing every split
  with a family of separately concave functions still admits
  a winning product list. Neither list supplies a way to
  carry out the operations in the prescribed local order.

These results cover one stochastic report followed by one joint
stochastic separating reply, with collective distillation allowed
afterward. The ordinary two-way capacity of the damping channel
remains open.

## Can a single bit beat silence?

Save the five-site blocks where one of two excitations reaches
Bob. He reports a property of the **whole survivor word**.
Alice then divides the sites to separate the two ends of each
occupied pair. Each outcome must preserve coherence among the
alternatives it leaves open.

**Yes.** One [explicit binary projection](damping/threshold.md)
beats the best early choice of cuts, even if Alice could change
the input and Bob could stay silent. A [complete linear report](damping/density.md)
over five elements loses at least 0.18 nats per rank against
that same global ceiling. This linear bound holds for every joint
input. The restriction is on what is measured and announced.
It does not exclude computing a syndrome coherently.

* [A shorter deterministic bit](damping/sign-words.md) needs
  999,424 saved flags in one construction. Bob tests many
  signed sums and announces only whether any reached the
  threshold. The original example used 93.6 billion flags.
* [A fully noisy bit](damping/quartic.md) on 2.8 million flags
  adds over $`2.66238\cdot10^{-11}`$ ebits per flag.
  Even the less likely answer is possible on every word.
  The gain is small and assumes ideal operations.
* [Both decisions can be fixed](damping/fixed-maps.md) on
  repetition with vanishing rate loss. The number of possible
  answers can then grow.

**Can one bit beat three rails at high loss? No in this order.**
[For every length](damping/one-bit.md), even with arbitrary
correlations in the prepared pairs, the best binary report
and joint separating reply leave less than **1.32077394**
ebits per flag. They would need more than 1.32080208.
The [finite proof](damping/mask-prices.md) pays for the two
answers on the same survivor words. The calculation includes
noisy measurements, zeros and cuts isolating one site.

The [balanced-design bound](damping/balanced.md) permits
any number of first answers on a narrower class of inputs.
The ordinary two-way rate remains open. The [three-answer bounds](damping/three-reports.md)
use a single receiver report followed by joint separating cuts.

### An earlier comparison on a line of inputs

The [balanced segment](damping/ten-edges.md) includes
both a missing pair and all ten pairs equally likely. A
sharper estimate holds there. [At the weak limit](damping/weak-length.md)
with a free input, three blocks give the best gain per block
as the whole report tends uniformly to an uninformative one.
The [earlier rare bit](damping/bank-bit.md) has a zero in its likelihood.
The quartic report stays positive but can be far from constant.

[Pirandola's December revision](https://arxiv.org/html/2611.29650v2#S6)
gives an identical-probe reduction for qubit damping
and exact capacities with stronger assistance. Read
[the two approaches](damping/complementary.md) alongside
the general argument here. The ordinary two-way damping
rate is still open.

### The missing edge and fixed survival

At one endpoint the earlier [nine-edge bound](damping/five-names.md)
is stronger. The [changes of support](damping/new-edges.md)
and [two-product example](damping/combined.md) remain
useful tests. The leading comparison is not a claim
at every survival probability. At 9% survival the
[rank-ten outcome](damping/ordered-rate.md#two-rates-per-channel-use)
raises that input's direct rate above three rails
even when Bob skips the first report.

## How much can the receiver reveal?

Send two excitations among five sites. Save the blocks
where just one survives. Bob can report a pattern across
all those blocks without measuring the individual survivors.
Alice can then use the report to split each pair of
occupied sites. Joint distillation follows.

A [three-rail code](https://arxiv.org/html/2410.22295v2#S2.SS2)
sets the high-loss benchmark. Improving its leading
coefficient in either [five-site construction](damping/experiment.md)
takes more than **1.320802… ebits per saved block**.
The information bound leaves just 0.001126… ebits of room.

**One binary label per survivor cannot do it.** Even
when Bob reports an arbitrary noisy function of the whole
label string, the rate is below the benchmark at every
length. The following upper bounds allow arbitrary
correlations in the prepared pairs and joint separating
replies. Each number is rounded up.

| What the report can use | Ebits per saved block |
| --- | ---: |
| [One binary label per survivor](damping/labels.md) | 1.315537 |
| [Two sites named separately, the other three alike](damping/labels.md) | 1.319583 |
| [Products of two plus, two minus and one zero marks](damping/products.md) on disjoint groups of at least three, combined arbitrarily | 1.320792 |
| [Exact parity checks](damping/syndromes.md) on fixed binary labels | 1.292482 |

**What if Bob can use every site name?** On a
[triangle of three site classes](damping/triangle.md)
a different proof bounds the yield by 1.320730 under
the specified preparation. For arbitrary preparations we
can exclude both [moderate conditional biases](damping/bias.md)
and [nearly complete disclosure](damping/sharp.md).
The [unrestricted ordered question](damping/limits.md#what-remains-unresolved)
remains open. None of these bounds settles general two-way
distillation. At positive survival the ranking of the
codes can [reverse](damping/prepared.md#why-the-limit-matters).

### One reply out of 3,375

In the [sharp sign experiment](damping/sign.md) with
the [dense preparation](damping/sign.md#two-preparations),
waiting for Bob's bit helps when the measurement is
required. Every optimal reply must sometimes isolate the same
neutral site in **all three** positions. Forbidding just
that cut tuple lowers the optimum. We give a [proof of uniqueness](damping/unique.md) and check the allowed
and unused replies. Even the optimum loses to omission.
In contrast, [waiting for the majority](damping/majority.md)
on a different input can beat omission by one sixth of an
ebit per saved block.

[Reproduce the sign results](checks/README.md#sharp-reports)
· [How the proofs were checked](PROVENANCE.md#sharp-reports-and-a-necessary-reply)
· [Earlier finite calculations](damping/predicates.md)

## Can a bit predictable from the losses still help?

The majority bit has a surprising property. Anyone who knew
the lost sites would already know it. Neither laboratory can
read the losses. The [earlier two-block example](damping/answer.md)
and the [common-part rule](damping/common.md) explain the
fixed-input effect. When the [input law changes with the bank](damping/changing.md), even very small probabilities can
matter. We give a comparison that still works on independent
inputs with different laws at every position.

### Which preparations can beat the three-rail slope?

There are also tests on the preparation itself. For example
take the most likely pair on each block and average its
probability. At 18% or more a [second possible survivor](damping/resampling.md)
rules out a leading gain in the ordered experiment. At 25% or
more a [bound before measuring](damping/transpose.md)
applies even under PPT operations. A [test of hidden pair correlations](damping/cycles.md) can detect a problem even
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
reply, followed by collective distillation. The [ordinary high-loss optimum](damping/README.md#two-regimes-of-survival)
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
* After [one particular bit](damping/halves.md), a [local decoder](damping/local.md) improves the yield on those
  measured states. For a [range of target ranks](damping/seven.md)
  two larger operation classes have different optima on
  every finite bank. The result does not separate their
  asymptotic rates.
* On the full channel we find the [exact rate with two stronger forms of assistance](damping/README.md#what-additional-coordination-would-buy)
  and an [exponential upper bound](damping/exponent.md)
  valid even with ordinary feedback. At half survival any
  attempt to make 126 Bell pairs with 252 calls has target
  overlap below 0.000599.

### Can unequal weights beat three rails?

[Unequal filters on the original eight-site pair](damping/unequal.md)
cannot beat the three-rail slope with positive reverse information
and diagonal accumulated receiver effects. A [coherent comparison](damping/merge.md) exposes a limit of that proof.

## What else is in this edition?

| Result | Evidence and limit |
| --- | --- |
| [Four rotations](proof/tangent.md) | A computer-assisted bound below 0.016 full trace error at every block length for a specified qutrit example. The general proof has a separate vanishing-error argument. |
| [Entanglement cost](proof/cost.md) | Square-root growth can be necessary at fixed accuracy when the sampled block is supplied. [Two examples](proof/coefficient.md) also have an exact leading coefficient at vanishing error. |
| [Amplitude damping at half survival](damping/parity.md) | A direct code gives more than **0.3063014185 ebits per use** by preserving a hidden count. The replay checks a full 252-use policy. |
| [When almost nothing survives](damping/vacuum.md) | A sharp bound for a class of receiver measurements followed by reverse hashing. Whether any two-way protocol beats three rails to first order remains open. |
| [Pooling rare successes](damping/pool.md) | On two eight-site successes a single joint diagonal receiver message cannot beat three rails to first order with the stated hashing rule. The result includes soft weights and a reply. |
| [After a partition](damping/continuation.md) | For those same pairs, if Bob projects the 64 survivor pairs into at least nine nonempty groups after Alice’s message, even unrestricted joint distillation afterward cannot reach the threshold. |

[Questions to test](questions.md#feedback-on-saved-blocks) · [Check a specific result](checks/README.md#checks-by-result) · [Back to the questions above](#results-on-feedback-and-distillation)
