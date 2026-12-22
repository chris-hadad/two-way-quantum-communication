# Two-way quantum communication from one optimized probe

Can a sender generate entanglement faster by adjusting each channel input to earlier messages from the receiver?

**Our proof gives a negative answer** for finite-dimensional memoryless channels with free two-way classical communication and no initially shared entanglement. Alice can approach capacity by preparing the same optimized pair of systems each time, keeping one and sending the other. The labs may still need to distill arbitrarily many outputs together.

**22 December 2026 UTC · A draft on qubit instruments and two tests of preparation · Internal research results.** Chris Hadad directed this work. AI systems developed the mathematics and code and performed internal reviews. We invite scrutiny. There is no outside validation, formal verification or claim of priority. [AI contributions](AI-ASSISTANCE.md) · [Provenance and corrections](PROVENANCE.md)

**[Read the new qubit draft](paper/qubit-instruments.pdf)** &nbsp; · &nbsp; **[Read the matching paper](paper/matching.pdf)** &nbsp; · &nbsp; **[Read the one-bit paper](paper/one-bit.pdf)** &nbsp; · &nbsp; **[Read the channel proof](proof/README.md)** &nbsp; · &nbsp; **[Run a check](checks/README.md)** &nbsp; · &nbsp; **[Challenge the argument](#where-to-challenge-the-argument)**

[Singh and Wilde](https://arxiv.org/html/2612.25102v1#S3)
also obtain this capacity formula. Their proof makes each
individual output accurate. **What does it cost to get the whole
state right?** For a fixed experiment repeated n times, the
[joint simulation](proof/joint-simulation.md) works with one
common probe output per call plus order $`\sqrt n`$ extra
Bell pairs at fixed accuracy. That order can be necessary.
Their qutrit example pinpoints the difference. At 1,600 calls,
each pair can be within 0.5% of its target while the joint
error is over 47%, in half trace norm. [Compare the two
proofs and the key result](REFERENCES.md#joint-and-individual-outputs).

## Can a bit and a qubit hide a four-outcome measurement?

**Draft 2 · [Projective simulation of qubit instruments and the limits of classical readout](paper/qubit-instruments.pdf)**

Store the second bit in one of two pure qubit states. How far
apart can they be before a classical simulation fails?

* **One record for all questions.** Up to trace distance 1/2,
  one classical record can answer every later finite readout
  request. The exact cutoff for a single record remains open.
* **A new simulator for each question.** The sharp cutoff for
  matching every finite readout is about 0.712216. Above it, a
  binary measurement at one label and a three-outcome measurement
  at the other can expose the failure. See the
  [new appendix](paper/qubit-instruments.md#what-the-draft-adds).

Returning the qubit itself is harder. Even for arbitrarily close
distinct states in this family, simulation requires more than
16% input depolarization. The maximum visibility jumps to one
when the states coincide.

[Try the example](paper/qubit-instruments.md) · [Editable source](paper/qubit-instruments.typ)
· [Checks](checks/README.md#the-qubit-draft) · [AI contributions](AI-ASSISTANCE.md#the-qubit-draft)

### A test with two bits

Encode two tetrahedron vertices under each classical
label. A binary reading of the output qubit recovers a measurement
that no random projective measurement on the input can simulate.
[The example](instruments/shared-choice.md) passes every stated
rank condition in [Khandelwal and Tavakoli, Theorem 1](https://journals.aps.org/prl/pdf/10.1103/bhr5-g71p#page=3).
It gives a counterexample to the sufficiency direction of their
Theorem 2 under [their simulation rule](instruments/shared-choice.md#the-simulation-model).
The [preprint version](https://arxiv.org/html/2503.00956v2#S3)
also states the theorem. We give a [replacement condition](instruments/shared-choice.md#a-replacement-for-the-missing-condition)
and [sharp error bounds](instruments/sharp-bounds.md).

* [Try the four-label example at visibility 3/4](instruments/white-noise.md)
  · [Why the authors' Pauli thresholds survive](instruments/pauli.md)
  · [Run the checks](checks/README.md#qubit-instruments)

## Can feedback already help on two blocks?

Alice sends two excitations across five sites. Bob counts one
survivor. Save two such blocks. If Bob tells Alice **any
deterministic function** of the two surviving names, even with
25 possible answers, they cannot beat the best yield with Bob
silent in [this order of measurements](damping/first-tests.md).
The exact optimum is log₂ 6 ebits per two blocks on repetition.

The bound also holds for [any noisy report of one yes or no
property](damping/two-noisy.md), including asymmetric errors and
any number of outcomes. It extends to a bit with probabilities
[zero, one and any common middle value](damping/ternary.md) in
**any** arrangement. A bit with arbitrary probabilities remains open.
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

## Preprint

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
that cut tuple lowers the optimum. We give a [proof of
uniqueness](damping/unique.md) and check the allowed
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

For the [qubit draft](paper/qubit-instruments.md),
[preparation comparisons](damping/two-crossings.md) and
[necessary tests at eight](damping/eight-tests.md) use CPython
3.12+ with the standard library.

```sh
python3 -IBS checks/instruments/verify.py
python3 -IBS checks/readouts/verify.py
python3 -IBS checks/preparation/verify.py
python3 -IBS checks/eight-tests/verify.py
```

For [one bit with three levels](damping/ternary.md), also run
the [short-bank checks](checks/README.md#short-bank) and
the earlier [first measurements](damping/first-tests.md). The
[full grid calculation](checks/README.md#ternary) requires a
little-endian ARM64 target with NEON. Use CPython 3.12+ with
C++20 `clang++`, signed 128-bit integers and `-ftrapv`.

```sh
python3 -IBS checks/detectors/verify.py
```

```sh
python3 -IBS checks/short-bank/verify.py
python3 -IBS checks/ternary/verify.py
```

For [the matching paper](paper/matching.md), check the explicit
matrices, weight enumerator and both rate guarantees.

```sh
python3 -IBS checks/matching/verify.py
```

For [the earlier note](damping/same-marginals.md), check the
quantum matrix entries and the comparison under joint messages.

```sh
python3 -IBS checks/marginals/verify.py
```

For [the report-size study](damping/how-many.md) the following
command checks the finite numbers, including a trial that
loses to silence when the signal is too strong.

```sh
python3 -IBS checks/reports/verify.py
```

For the [one-bit paper](paper/README.md), use the six checks above.
For the [seven-block note](checks/README.md#any-finite-report-at-seven)
use standard-library Python with LZMA and a C++20 clang++ compiler.
That check takes about half a minute on the development machine.

```sh
python3 -IBS checks/seven/verify.py
```

For the broader project, use a complete checkout. From the repository root, with Python
3.12 or later, NumPy, the standard `lzma` module and `clang++`
with C++17 and signed 128-bit integers available, run

```sh
python3 -B checks/replay.py
```

Four further checks use C++17. Follow the
[balanced verification](checks/README.md#balanced-designs),
[ten-edge verification](checks/README.md#all-ten-edges),
[full four-flag sweep](checks/README.md#full-four-flag-sweep)
and [four-class certificate](checks/README.md#four-class-certificate).
The replay checks the data and builds the comparison programs
in temporary directories. Keep the full `checks/shorter/`,
`checks/line_simplex/` and `checks/reversals/` folders. The [short tests](checks/README.md#five-letters-and-shorter-orders)
help isolate a failed step. The four further checks above are
needed for the other complete results.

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

* [The qubit draft](paper/qubit-instruments.md#where-to-challenge-the-proof)
  gives a score with just five joint outcomes. Test whether a
  different allocation of three active names at both labels
  can evade the comparison in Section 10.4.
* In the [63-word comparison](damping/two-crossings.md#four-representative-tables),
  check the weight attached to a table when the original site law
  is correlated. For a different family [test the deduction for a bit](damping/bit-price.md).

* Can the simulator use an identity projector and an arbitrary
  channel to beat [the qubit witness](instruments/shared-choice.md#the-two-bit-test)?
  Check exactly when the first label is determined and why
  reading a second bit yields only a binary measurement at
  that setting. Try the [visibility test](instruments/white-noise.md#a-short-way-to-test-the-discrepancy)
  with the output noise specified there.
* Could a bit with **three strictly interior probabilities** on
  the 25 survivor words beat silence at two blocks? The
  [three-level calculation](damping/ternary.md) assumes that
  the extreme probabilities are zero and one when all three
  levels occur. [Moving the input](damping/moving-support.md)
  can matter even for a single fixed table.

* For the [two preparations](damping/same-marginals.md),
  does the [test at the same loss](damping/matched-small.md#a-weighted-compatibility-test)
  still work if one first message spans many copies? How many
  more positions could agree at a prescribed gap?

* At eight blocks, what happens beyond the
  [quadratic comparison](damping/simplex.md)? The answer count
  stops helping at that order. Could higher orders distinguish
  still larger alphabets? In the [communication proof](damping/report-cost.md)
  does empirical accuracy suffice to retain the stated yield?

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

* Can a shared clock frequency leave a residual correlation after the [common rotations cancel](proof/finite.md#the-absolute-rotations-cancel)? Check the returned auxiliary registers as well as the signal.
* Can the [accuracy dependence](proof/joint-simulation.md#accuracy-and-the-order-of-limits)
  be improved? Check the step where a public sample must become
  a coherent program without access to a channel environment.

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
