# What reaches the receiver after amplitude damping?

The excited state of a qubit may relax to its ground state on
the way to Bob. Write $`v`$ for the probability it survives. In
the basis $`|0\rangle,|1\rangle`$ the two Kraus operators are

```math
 K_0=\mathop{\mathrm{diag}}\nolimits(1,\sqrt v),\qquad
 K_1=\sqrt{1-v}|0\rangle\langle1|.
```

Alice and Bob may exchange classical messages in both directions.
The rate counts ebits per use of this channel, averaging over
every branch. There is no shared entanglement initially.

## Two regimes of survival

**When half the excitations survive**, a [coherent parity
protocol](parity.md) gives more than **0.3063014185 ebits per use**.
The [published upper comparison](https://arxiv.org/html/2611.29650v1)
is $`\log_2(5/4)=0.32192809\ldots`$. The lower bound is a direct
construction. Its proof uses a finite menu of choices and asymptotic
distillation of repeated outcomes. It works independently of the
general capacity proof.

**When almost nothing survives**, the question concerns the
coefficient of $`v`$ as $`v`$ approaches zero. The three-rail protocol
gives $`\log_2(3)/3=0.528320833573\ldots`$. The upper comparison gives
$`1/(e\ln2)=0.5307378454\ldots`$. We prove that three rails are
sharp for [a class of filters that can keep different survivor
counts coherent](vacuum.md). The unrestricted coefficient and
the exact rate at one half both remain open.

## New tests of the first measurement

Two [saved blocks](counted.md) give Alice 100 possible words of
occupied pairs. With free weights on [63 of the words](two-crossings.md),
the optimum over every finite first measurement is exactly log₂ 6
ebits per two blocks. A [second comparison](three-choices.md)
lets her trade six omission weights under two constraints. There,
[three answers beat every bit](bit-price.md), even with the
specified small component of arbitrary preparation noise.

On [two saved blocks](first-tests.md), any [deterministic report](two-saved.md)
or [noisy report of a binary property](two-noisy.md) leaves at
most log₂ 6 ebits per pair on repetition. Alice can optimize
the initial pair distribution and her joint separating cuts.
The same ceiling holds for [a bit with probabilities zero, t and
one](ternary.md) at any common t, and for [any table on four
quadrants](quadrant-table.md).

**Why optimize the input?** A gain over silence on the *same*
input always has [a binary witness](extracting-a-bit.md). For
a [particular bit](moving-support.md), Alice must shift over
27% of the first pair's mass off the original cut to attain
the late optimum, which still falls short of optimized silence.
[Pricing that change](optimizing-input.md) distinguishes the
claim from a [comparison of two fixed replies](timing.md).
[Twenty-five answers](column-scales.md) suffice for the
unrestricted first measurement at two blocks.

At every length the [additive calculation](additive-reports.md)
covers some reports using many different probabilities, without
assuming that Bob measured which position supplied his signal.

A weak three-block instrument [does beat silence](gain.md).
Its [projective simulation](weak-simulation.md) depends on how
often its eigenvalues repeat. That calculation asks for the full
instrument on every input. A related [qubit example](../instruments/shared-choice.md)
distinguishes a condition on ranks from a simulation.

For the leading coefficient at eight blocks, try [the list
test](word-lists.md) if Bob's answer leaves few words possible,
or [the noise test](detector-noise.md) if its likelihoods are
averaged over possible replacements of the names. Even [different
answers in one measurement](detector-noise.md#different-tests-for-different-answers)
can qualify in different ways. The [effective number of words](eight-tests.md)
must exceed 2,330 at a tie. At the same time, a [test of one and
two positions](eight-signal.md) must detect a signal under a
uniform input law.

## What the small reductions miss

Given the complete quantum state on every group of up to
55 of 500 saved blocks, even together with Bob's entire
system, can we estimate the yield in the ordered experiment?
The [matching paper](../paper/matching.md) gives two inputs
differing by more than 7.21 ebits per 500 blocks on repetition.
See [the explicit pair at 54](../paper/matching.pdf) and the
[earlier research note](same-marginals.md). Every initial
subset passes a natural entropy test. The
[eight-block example](matched-small.md#six-words-at-eight)
starts with just six binary words. The
[large construction](matched-long.md) keeps the loss in the
silent lower bound to at most four bits over the whole collection.

## First messages with more than two answers

On **eight saved blocks** an additional answer can help at
every step through 449 under a [small bound on likelihood diameter](how-many.md).
The proof allows the choice of input to change with the experiment.
The sharp number comes from [three positions at a time](simplex.md).
Compare [shortening a fixed list](shortening.md) with [compressing
a sequence of decisions](report-cost.md) while retaining its yield.

At **any length from eight** a tie with the three-rail coefficient
requires the sum of the uniform RMS norms of the first likelihoods
to exceed 1.28373. The [moment proof](rms.md) includes arbitrarily
rare answers. Its test is consistent with a [strict gain over
silence](rare-columns.md) even while diameter tends to zero.

For [one fixed preparation](permutations.md) of three flags
the exact yields with one, two, three and at least four
possible first answers are **2.25, 2.5, 2.75 and 2.875 ebits**
per triple. The [rate calculation](answer-rate.md) prices one
message about many triples. The later cuts can still depend
on every pair and the first answer.

On [two saved flags](biased-cycle.md) the answer can turn on
the input probabilities. With equally likely directions of a
cycle, a redesigned bit ties the optimum. Any interior bias makes
a third answer strictly better. With a third flag the difference
survives even on a [grid with one word missing](grid-rows.md).

On [four saved flags](error-directions.md) a receiver who can
revisit a site needs just four outcomes to realize the optimum
on one joint input. For disjoint queries on proper subsets, he
needs twelve. The [controls](error-controls.md) include a single
deletion from a row of 40 alternatives.

For **arbitrary joint inputs** in this measurement order,
[at most four possible first answers fall short at every length](reversals.md).
The [missing-letter bound](reversals.md#a-letter-that-can-be-lost)
covers any finite first report through six flags. The [later
proof](noisy-seven.md) extends that exclusion to seven in both
leading comparisons with three rails. A tie needs **at least
eight flags and at least five first answers**.

See how a [uniform input defeats a simple bound](reversals.md#a-calculation-that-fails-even-on-a-product).
The [earlier frequency argument](three-answers.md) also excludes five
answers from 89 flags, six from 128 and seven from 165. Both cut
sizes and stochastic first and second choices are included.

Try the [calculation at 22](backward-prices.md). Holding a single
orientation fixed changes the bound. For another test, the
[seven-flag example](six-projections.md) separates what each
box could do in isolation from what they can all do together.
A [concrete measurement](hidden-shift.md) at 32 flags has enough
rank on average and still falls far short. Try the
[21-flag test](common-means.md) to see why the correlations
between orders matter. The earlier [nearly constant positive
likelihoods](five-letter.md) give a separate proof on a narrower
domain at five flags.

## Two different targets for the receiver

The sender Alice can give her occupied pair of sites a
separating cut. Waiting for a report from Bob may put the
survivor on a bigger side. Making the report may also
destroy the entanglement that a big side would have saved.

| Question | Answer in the five-site experiment |
| --- | --- |
| Can a deterministic bit beat the best early cuts? | [Yes](threshold.md), even charging the common negative answer. [Sign words](sign-words.md) shorten the bank to 999,424 saved flags. [A fully noisy bit](quartic.md) gives the larger guaranteed gain per flag. |
| Can a binary first report beat three rails to leading order? | [No at any length](one-bit.md), even on a correlated preparation. [Keeping one name fixed](mask-prices.md#an-isolated-name) settles several of the hardest short cases. |
| Can three answers match the triple-rail slope? | [No](three-reports.md). Check the [three missed words](three-words.md), [four to six flags](flag-counts.md), [opposite chains](opposite-chains.md) and [longer collections](long-flags.md). |
| How can a product list win on four blocks when Bob and Alice cannot? | [The four splits together](four-axis.md) test how local outcomes refine previous outcomes. See [the wider terminal bound](four-local.md) and [a hidden transcript](four-columns.md). |
| Which argument rules out four answers at five and six flags? | [Price five likelihoods in order](line-prices.md). A family of comparisons using [every split](split-limits.md) fails at both lengths. |
| Could a deterministic first report win with more labels at five or six? | [No](dominant.md). The argument also works for some noisy reports. |
| Can a noisy first report of any finite size match three rails at five, six or seven flags? | No. See [the missing-letter proof at five and six](reversals.md#a-letter-that-can-be-lost) and [the proof at seven](noisy-seven.md). The [first proof at five](line-simplex.md) gives a separate check. |
| What rules out four answers on 7–12 blocks? | [Compare the same endpoints across reversals](reversals.md). At nine and eleven the largest charges have to be assigned to actual words. |
| Inside 7–12 can a local rule cover some words? | [Predicting an answer from two letters](partial-words.md) on just four ordered pairs can force a strict loss. |
| What if the survivor distribution is nearly uniform on its support? | [The earlier mass test](large-boxes.md) gives a quantitative bound at 7–12 even before comparing reversals. |
| What gives a converse from 13 through 21? | [Price changes at adjacent orientations](shared-edges.md) before adding the four contributions. |
| Why did an earlier infinite-range estimate start at 33? | [Prices chosen after six pairs](suffix-prices.md) cover 33. A [common scale and signed harmonics](signed-tail.md) cover 34 and beyond. |
| What do the earlier necessary tests tell us at 32? | [Informative answers](first-information.md) and [dependent endpoints](rounded-masks.md). At 27 even [a dependent block of 15](dependent-block.md) can be insufficient. |
| Is the whole value of a linear test enough? | [No](density.md). We count possible names on a fixed loss and bound how much Alice can exploit the syndrome. |
| Do randomized reports improve the best rate on repetition? | [Both decisions can be fixed](fixed-maps.md) with a logarithmic cost in the number of repetitions. No shared seed is needed. |
| Does any fixed independent balanced design with pair masses capped at $`2/15`$ beat three rails at first order? | [No](balanced.md). One argument pays for [a change of companion](companion.md), the other for [a change of prediction](split-forecast.md). |

[Read the revised preprint](../paper/README.md), [start with the experiment](counted.md) or
[run the six paper checks](../paper/README.md#reproduce-the-paper).
The paper presents the one-bit and linear results. The separate
[extended record](../paper/record.md) gives the six theorems,
including the all-length result for four answers. These results
concern a particular order of operations.
The unrestricted high-loss coefficient remains open.

## A whole segment of five-site preparations

In the [one-count state](counted.md) Bob can report on
all the surviving labels. Alice then separates each
occupied pair. Give 01 probability d, each of its six
mixed alternatives probability $`(.4-d)/3`$ and each pair
of the remaining three names probability $`(.2+d)/3`$.
For $`0\le d\le.1`$ each site is equally likely to survive.

| Comparison | Result and assumptions |
| --- | --- |
| [All ten edges](ten-edges.md) | At any fixed d, every length and all joint reports in this order, fewer than 1.320800 ebits per saved block. A leading win requires more than 1.32080208. |
| [Changing and correlated inputs](variable.md) | The bound extends to varying independent positions within each of two ranges. A [mixed estimate](join.md) has an explicit overlap cost and a checksum that defeats one attempted proof. |
| [Small signals](response.md) | At fixed length a weak informative first measurement loses to omission on a larger class of balanced product laws. At three positions this holds when every likelihood deviates from its outcome probability by at most .4% of that probability. |
| [Best length](weak-length.md) | When both the input and response are free, three positions are optimal for the gain per position as the single whole-word signal tends uniformly to a constant channel. [A Latin square](latin.md) realizes the sharp coefficient. |
| [Concrete timing comparisons](witnesses.md) | On the one-percent law two prescribed signs have a strict gain from waiting. Both still lose to omission. See also the [retuned weak product](weak-lines.md) on another preparation and the larger gain per block from [one noisy bit](bank-bit.md). |

The [proof with all likelihoods](ten-check.md) uses an
integer calculation. The [second proof range](projection.md)
constrains a fresh pair drawn through the original
physical channel. [Verification guide](../checks/README.md#all-ten-edges)

## All counts, with one direction of messages afterward

On uniform labels for every subset of a fixed size, Bob's
count leaves a pure state of **three** registers. Complement
Alice's original label and the three sets partition the
sites. If the receiving lab holds at least as many sites
as the environment, a coherent split of its set can simulate
the environment's marginal including its correlations with
the sender. If it holds fewer, the roles reverse.
[This gives the exact one-way rates](direction.md#every-count-on-a-uniform-input).

The [all-integer comparison](interval.md) identifies the
four winners through half survival. At low survival the
single-excitation three-site code remains optimal here all
the way to $`2\ln(6/5)/\ln(12/5)`$. The two-excitation
six-site code catches it there. At half survival four
excitations on thirteen sites give the best rate in this
family. The [two-way protocol](parity.md) beats every
member by more than $`0.03191`$ ebits per use. These are
operational statements about a specified choice of input
and measurement, followed by arbitrarily large distillation
in the allowed direction.


## What additional coordination would buy

Three rules for the same physical channel give a useful comparison.

* **LOCC** lets Alice and Bob make local quantum operations and
  exchange classical messages, including feedback. This is the
  original problem.
* **Separable operations (SEP)** specify an entire list of product
  Kraus operators with effects summing to the identity. Finding
  such a list can be easier than implementing it through a sequence
  of decisions by the two labs.
* **PPT operations** here are channels that stay completely positive
  when conjugated by the partial transpose on Bob's input and output.
  They include all separable operations.

Define $`F`$ as the expectation of the projector on the target
maximally entangled state, including failed branches. At survival
$`0< v< 1`$ our arguments give the following results.

| Question | What follows |
| --- | --- |
| How much can the larger classes extract? | Both have entanglement generation capacity $`\log_2(1+v(1-v)^{(1-v)/v})`$ ebits per call. [The count states](sector.md) · [Full rate](exponent.md#matching-the-exponent-with-sep) |
| How quickly must $`F`$ fall above that rate? | We give a [finite bound and the exact exponent](exponent.md) for SEP and PPT. The bound applies to LOCC. [An alternative proof](strip.md) shows where LOCC attains that exponent. |
| Must SEP and LOCC agree on a finite target? | [Two specific one-survivor blocks](finite.md) give $`F=1`$ under SEP and $`F\le1-1/220500`$ under LOCC for a Bell pair. The proof is uniform over the number of local rounds. |

The upper curve is [Pirandola's](https://arxiv.org/html/2611.29650v1).
The constructions here realize it under the two enlarged
operation sets. [Version 2 and the two sampling rules](complementary.md)
explain the overlap with the revised preprint. Their limit at high loss has coefficient $`1/(e\ln2)`$.
A finite separation at one rank does not show that the asymptotic
LOCC capacity is smaller. These results and the following
restrictions do not depend on the optimized-probe proof.

## Where can a high-loss improvement still hide?

Keep the blocks on which Bob sees exactly one excitation and
process them together. This [paired experiment](pool.md) starts
from two eight-site blocks with three original excitations each.
To improve the linear coefficient the pair would have to yield more than
$`16\log_2(3)/9\approx2.8177111124`$ ebits, including the failures.

**Unequal weights before any bit.** Give each public
outcome its positive reverse coherent information.
In particular, negative outcomes earn zero. Ask whether
the labs can reach the joint size comparison of about
2.828760 bits by an actual sequence of local decisions.
A [complete list above the target](pool.md#what-can-go-wrong-with-a-complete-list)
is known when no local ordering is required.

| Question | Result |
| --- | --- |
| Can more frequent long groups help? | [A weighted reply](steering.md) gives a nominal 2.818152 bits if every group were maximally entangled. The true yield is about 2.461506. With the [specified filling rule](filling.md), even unrestricted later local distillation cannot improve on independent partitions. |
| Can any sequence of weighted diagonal filters win? | [The bound](unequal.md) is below 2.817035, even for arbitrary Alice operations if Bob's accumulated effects on credited refined paths are diagonal. He may [revisit any disjoint pair](unequal.md#revisits-and-the-rate) with joint processing at Alice. |
| What if there are many compatible survivors of a word? | [A random subset in the proof](hits.md) recovers the correct entropy and price after summing over losses. [A second proof](stationary.md) checks the resulting six-by-six inequality independently. |
| What if both labs group many signals? | With the diagonal receiver condition, [acyclic groupings](forests.md) have an exact optimum for every block size and bank length. There is a quantitative limit for weak interactions around long cycles. |
| What if Bob mixes labels coherently? | [Two distinct terms](phase.md) bound the possible excess. A [complete coherent instrument](merge.md) clears the target and passes a whole interval of order tests. The [cancellation calculation](cancellation.md) rules out a leading gain from a family that includes it. |

Earlier arguments give a [sharper comparison for flat effects](ordered.md),
a different bound for [a single joint receiver message](soft.md)
and a [five-site stream result](stream.md). The [information
remaining](information.md) after a particular announcement
can constrain even unrestricted continuation. See the
[grid test](palette.md) and the [bound for nine or more
receiver groups](continuation.md). These results do not
determine general two-way distillation.

### The first measurement and a choice after feedback

On a fresh eight-site pair, [every nontrivial sharp first
measurement by Bob](first.md) leaves too little even for joint
PPT distillation afterward. The two proofs of the difficult
rank seven charge [overlap with impossible inputs](first.md#cost-of-overlap)
and [binary entropy curvature](curvature.md), respectively.
With the stated conditional products the [target overlap](strong.md)
decays exponentially above the bound. A [stopping test](stopping.md)
applies to general conversations on the pairs without requiring
that product structure.

Now let Alice speak first. Split the eight sites on each axis
into parts of sizes 3, 3 and 2. Bob groups the nine rectangles,
announces the class containing his cell and keeps all coherence
inside. A [first estimate](classes.md) can leave seeming gains
that disappear once we [retain the occupation data](groups.md).
With four or more classes, only a split into three sites
and five on each axis can improve the linear coefficient,
up to symmetry. The winning construction uses a separable
operation. Whether LOCC can win on this split remains open.
[One actual exchange](exchange.md) shows why preserving phase
alone may fail. A [signed swap](rival.md) illustrates a cost
hidden even from a comparison with the correct hit counts.

For [balanced pairs of modes](basis.md), a double occupation
leaves the same mode as the survivor in the loss register.
With the [corrected integer estimate](line.md), [acyclic
groupings](acyclic.md) still give exactly the independent
score in the stated terminal bases. A [different bound](pairs.md)
treats arbitrary two-site blocks when Bob's effects factor
over the signals.

### Three successes on five sites

One side of the three-plus-five split supplies precisely the
five-site state. Alice can also prepare it directly by sending
two excitations on five sites and keeping the count-one
outputs. [Both normalizations](guesses.md#physical-rate-and-error)
give the same strict target for improving the linear
coefficient when the three-site outputs are used separately.

A crossing reply separates the two occupied sites in every
retained word. This makes [the yield left at the reply](gain.md#what-is-a-crossing)
exactly computable even for collective distillation afterward.
An ordinary joint exchange can now beat the independent crossing
value. The difference per triple is about $`4.78\cdot10^{-14}`$
ebits. [Accounting for the initial message](gain.md#from-an-ideal-rate-to-a-physical-comparison)
already excludes a leading win over three rails in that example.
The [weak-measurement calculation](variation.md) explains the
special role of three. The [full strength bound](binary.md)
shows why the gain remains tiny in the specified family.

| Change in the experiment | Consequence |
| --- | --- |
| Make Alice choose the cuts before Bob's signal | The [independent ceiling](gain.md#how-strong-is-the-independent-comparison) holds at every length. |
| Keep the original uniform pairs without filtering | A [sufficiently weak informative diagonal test](variation.md#what-happens-without-the-preliminary-filter) followed by a crossing reply falls below independent crossing at each fixed length. The neighborhood can depend on length. |
| Require a particular two-signal report | Both [timing optima](timing.md) fall short despite a strict difference. |
| Fix independent random cuts and change when Bob acts | A [one-bit difference](timing.md#should-bob-wait-for-alice) in the limit is sensitive to which outputs may be scored separately. |
| Permit both endpoints on one side | The [ambiguous examples](ambiguity.md) beat all crossing replies for the same prior and unrefined product of Bob's first instruments. A different joint report recovers their rates. |

### When triples share signals

It is possible to amplify the weak effect at a fixed
per-triple strength. In the [six-signal example](sharing.md)
Bob marks two sites on each axis with opposite signs. Using
four triples that share axes gives a larger gain than the
best two disjoint signed triples at the same strength cap.
The actual rate still loses to the [earlier example](gain.md)
at its better strength.

| What Bob reports | What limits the result |
| --- | --- |
| A [sum of signed triple products](sums.md) on any number of signals, with marks fixed per axis within each outcome | The gain above independent crossing is at most $`\log_2(3/2)`$ ebits for the entire group. There is also a uniform bound below three rails. |
| [A string of signs](growth.md) using each axis twice | An explicit construction gains in proportion to the number of triples, with both a lower and an upper estimate. |
| [Any binning of signs](overlap.md) from distinct triples, with at most two tests per axis | A different bound applies at all strengths, to all initial priors and crossing replies. It leaves fewer than 1.32076 ebits per original success. |
| A [sufficiently weak diagonal measurement](flat.md) on exactly uniform survivor strings, followed by a crossing reply | At each fixed length the yield cannot exceed independent crossing, even with correlated pairs. The [explicit estimate](radius.md) gives a sufficient range and a quadratic penalty. |

The last two hypotheses are different. By using a [hidden
translation](hiding.md) at growing length, one can retain
the asymptotic crossing rate of any fixed experiment while
making its full initial divergence from uniform arbitrarily
small **per signal**. This construction includes a joint
decision on the survivor string. No access to the losses
or prior entanglement is needed.

### How much does Alice have to decode?

A fine hint need never be measured. Suppose Bob assigns
weights to all possible rankings of the five sites. He can
announce just a group of possible rankings. In the quantum
operation he takes the square root **after** summing their
probabilities. Learning the ranking first and then erasing
his notes can destroy coherence.

When the goal is to recover the ranking at Alice, she can
use her pairs to resolve the uncertainty. The [coding proof](coding.md)
identifies the precise saving for a fixed reply. It includes
what the cuts themselves disclose. A simple change in which
part Bob reveals can turn a negative entropy difference
into a positive one.

| What is allowed | What is known |
| --- | --- |
| A fixed fine channel and fixed reply, repeated independently, with any code recovering the whole fine word at vanishing error | [The optimum for these rules](coding.md#the-theorem-for-decoded-hints) and [an integer bound](levels.md) account for all outcomes, including decoding mistakes. |
| A joint report, followed by [ordered choices](decisions.md) using independent groups of one or two flags | The sharp one-flag ceiling is half the log of six. Groups of two cannot beat three rails to first order. It is enough to reproduce the desired decisions approximately. |
| Learning [just a noisy parity](separate.md) and choosing three divisions together | There is a strict gain above every ordered one-pair choice even with independent pair preparations. The earlier, larger gain uses correlated preparations. |
| [Arbitrary joint divisions](posterior.md) with independent pair preparations and any encoding of independent fine channels | Requiring reliable recovery of the fine word leaves at most 1.320053 ebits per flag. The [local estimate](mixture.md) accounts for sparse pairs and two orientation laws. |
| [Unfiltered uniform pairs](fresh.md), with both messages joint | Even without a decoding requirement, any diagonal receiver report followed by crossing cuts leaves at most 1.320685 ebits per flag. Several nonuniform and correlated cases also admit a strict bound. |

These statements concern the crossing experiment. An unrestricted
coherent operation before the crossing or a different way of
finishing an ambiguous branch requires its own calculation.
See [the transcript and both physical coefficients](rates.md)
and [how to reproduce the comparisons](../checks/README.md#how-much-to-decode).

### Reports on all five names

On [one preparation](five-names.md) a forbidden edge
creates two sites with identical companion distributions.
Bob may still distinguish the two names. A [random
sample](sample.md) and the [second possible survivor](redraw.md)
together exclude a leading win. [Changing the law](new-edges.md)
keeps a strict bound under explicit costs, including a
case with all ten edges.

For arbitrary input laws, [a positive gap](site-gap.md)
separates all independent preparations from the information
ceiling, uniformly in their weights and length. This is
too small to rule out an advantage over three rails in
general. A [side-probability test](side-odds.md)
with a [scalar certificate](power-mean.md) can exclude
an improvement even when individual orientations are
certain to Alice.

In the [overlapping measurement](combined.md), [revealing
the component tests](hidden-sign.md) reduces the yield.
With the input free, a [single optimal cut](single-cut.md)
works at either timing. See the [rates, resources and
errors](counted.md) and [verification instructions](../checks/README.md#the-missing-edge).

### Sharp reports at any length

Start with [the measured histories](experiment.md). The
[sign experiment](sign.md) shows how an optimal response
can depend on a rare choice. Its [support proof](unique.md)
charges every joint column, including the unused tuples.

* [Binary labels and a three-site class](labels.md) constrain
  arbitrary joint reports on such labels, with a separate
  test for adaptive choices and hidden information.
* [Products of signs](products.md) test another kind of
  three-valued observation. Bob can combine all the products
  in a single measurement. The numerical certificate for
  short groups is joined to an analytic bound for long ones.
* [The triangle law](triangle.md) restricts which pairs are
  prepared. It permits an arbitrary first report on the
  actual survivor sites and prices changes in the source.
* [Low remaining uncertainty](sharp.md) excludes reports
  that let Alice identify nearly every survivor given her
  pairs. The unrestricted comparison at intermediate
  uncertainty is open.

[Run the checks](../checks/README.md#sharp-reports)
· [Proof and contribution map](../PROVENANCE.md#sharp-reports-and-a-necessary-reply)

### Testing one actual conversation

Can giving Alice less detail improve the outcome? See
[the majority of three](majority.md) for an exact gain,
including the cost of reporting one additional fact.
[On another preparation](missing.md) waiting helps when
the report is required, but omitting it is better even
than the optimal reply. These examples distinguish the
value of timing from the best absolute rate.

* [One Boolean function](predicates.md) of three or four
  binary survivor labels fails at every error probability.
  The calculation includes all separating cuts.
* [Exact parity checks](syndromes.md) on fixed binary
  labels have a sharp ceiling across an arbitrary bank.
  A rank count avoids charging a dependent bit twice.
* [Moderate conditional bias](bias.md) gives a bound for
  any joint report and preparation, even when the answer
  at an individual position depends on all the pairs.
  [A checksum](limits.md) defeats a stronger estimate.
* [Changing priors](changing.md) can preserve or remove a
  gain from low-cost information. The quantitative test
  uses the dependence lost in choosing a random endpoint.

[Use the actual row weights](ordered-rate.md) ·
[Reproduce the bounds](../checks/README.md#one-noisy-rule)

### Preparing the pairs before Bob speaks

What if the pairs are unevenly weighted or correlated?
Start with [two flags and one shared bit](answer.md).
The bit indicates whether the surviving labels have
different types. Alice can decide how to divide the
sites without Bob ever recording the separate types.
The comparison gives the best choice before and after
that test, including joint processing on repetitions.
The [common part](common.md) also determines what is
possible at vanishing conditional information cost on
any fixed finite group law.

For an upper bound, [draw another possible survivor](resampling.md)
at fixed loss and transcript. This is a probability argument.
If the original pair and the new survivor are too strongly
related, the rate must fall. A [cycle test](cycles.md)
uses this even when all pairs are equally frequent at
each position. Alternatively, [complete the partial
transpose](transpose.md) before further measurements.
The two tests cover different classes of operations.
[Rate comparisons](prepared.md) include both the direct
five-site input and the three-plus-five split.

### Earlier bounds on the triple

| Question | Where to look |
| --- | --- |
| What if a very good branch is rare? | A [wrong guess](guesses.md) can still yield entanglement. The last test recovers the full remaining yield, but the guess has already cost too much. |
| How close can repeated returns get? | The [ordered bound](triple.md) and its [integer certificate](table.md) exclude three rails for diagonal terminal receiver effects and positive reverse hashing. [Changing the sender](senders.md) is allowed with its own orthogonality requirement. |
| Does the same argument handle interference? | A [complete coherent list](coherent.md) defeats a linear repair. [Rotated doubles](double.md) can change the loss entropy in either direction. |
| Do the initial occupied words matter? | [Two missing pairs](crossing.md) constrain even the separable score. [Repeated parity checks](affine.md) followed by new parts have the exact independent rate in the given class. |
| How many signals can interact? | [One joint message](length.md) on any number still misses the target for the specified score. [Noncommuting effects](rotation.md) can retain this obstruction. [A quantitative test](continuous.md) measures ways to escape it. |
| What survives more powerful distillation? | [Complex first projections and rank bounds](prefix.md) price the whole remaining PPT rate, including a specified feedback step between receiver reports. |

### What can one public bit change?

Divide each block into halves of four, keeping triples that
meet both halves by a complete relabeling measurement. Bob reports
whether his two surviving sites have matching half bits. He
keeps both positions coherent. The [worked example](halves.md)
follows a reply through a second measurement. Doing the simple
thing and processing the original successes separately gives
about 2.77995 bits per pair. The high-loss target is higher.

Now fix that public bit measurement and vary the decoder. Each
number below is an exact asymptotic optimum in the stated model,
shown rounded in ebits per pair. All four rows use the same input.

| What the decoder may do | Rate |
| --- | ---: |
| [Diagonal product filters and reverse hashing](tight.md), with no requirement that the filters be chosen locally in sequence | 2.760241293 |
| [PPT with a restriction on the fidelity effect](signs.md) in the original site basis, as defined below | 2.760241293 |
| [Unrestricted PPT operations](ppt.md) | 2.820308853 |
| [One global channel preserving separable states](preserving.md), without an extension requirement | 2.821151058 |

For the second row, a site-basis pair lists the occupied sites
and the survivors. It is compatible if both survivors were
occupied on their respective axes. Allow the fidelity effect to
act on the **entire span of compatible pairs**, requiring it to
vanish on the other pairs. This span is larger than the range
of the input density matrix. Alternatively, allow action on the
other pairs too, but require nonnegative real part **entry by
entry** between any two incompatible pairs in that basis.

The first [upper bound](comparison.md) even allows arbitrary
initial sender filters and a joint receiver effect across many
pairs. Its matching construction uses the displayed uniform
split preparation. The first two rows give the same number through
different arguments. Neither is a claim about the unrestricted
local rate. The last row uses a different meaning of preserving
separability from a list of product operators.

The key diagnostic is [a rank-six target on one pair](signs.md#perfect-targets-and-the-fluctuation-scale).
When testing the proposed PPT solution, try dropping the
terms on impossible inputs. Nothing in the input state changes,
but the resulting decoder fails its partial-transpose test.
The [replay](../checks/README.md#feedback-and-decoding) checks
that failure alongside the exact bounds.

## How much can the labs keep?

Here is a route through the new calculations. The common
input is the measured pair just described. Each retained
triple has two occupied sites in one half, called its
majority half, and one in the other. Given the bit and
Alice's two triples, the pair of survivor positions has
four or five possibilities, called hits. Alice can report
which count applies without disturbing the state. The
more detailed loss pattern is still hidden. All costs
below refer to operations **after** these reports.

| Try this question | Result and boundary |
| --- | --- |
| Does it matter who speaks? | With [one direction only](direction.md#after-the-measured-bit), the rate is at most $`2/9`$ from Alice to Bob and $`2.557728`$ in reverse, in ebits per pair. A [two-way local decoder](local.md) reaches $`2.697689`$ rounded. The best pre-bit independent comparison here yields about $`2.77995`$. |
| Can a useful decoder exploit a negative term? | [A local conversion](local.md#negative-target-entries-on-a-successful-conversion) has aggregate $`-5/9072`$ on impossible inputs and preserves the gain. An alternate completion has the same overlap and zero there. [Splitting rows](rows.md) already limits the entire later rate to below $`2.795`$ under the stated hypotheses. |
| Can the larger classes always match each other? | [At seven](seven.md) SEP falls short of PPT by more than $`1/108864`$ in overlap. A strict gap holds for all ranks from $`7^n`$ through $`16^n-1`$ on $`n`$ measured pairs. Its size can depend on $`n`$. At [six](ranks.md) the exact restricted SEP overlap is about $`0.986330`$ if Bob's nonzero columns are orthogonal. The unrestricted SEP and LOCC rank-six optima are open. |
| What must a winning local decoder do? | Bob must [merge many alternatives of the same word](coherence.md). Under [subexponential growth of the restricted Gram norms](sharpness.md), even SEP stops at $`2.760241293`$ rounded. At the high-loss target Alice must [send over 0.056 more bits per pair](weighted.md) by the final output. |
| Why not simply learn which sites were lost? | [Resolving a hidden binary pattern](readout.md) already spends too much under the stated readout restrictions. [Linear parities](linear.md) and even [nonlinear one-way orientation messages](nonlinear.md) that recover it reliably leave at most $`8/3`$ bits per pair. [Feedback between checks](adaptive.md) raises that value in an experiment with SEP continuation. [The product code](packing.md) reaches the PPT rate on the resolved components. |

The high-loss threshold here is about **2.817711** ebits
per pair. It is reached in the larger PPT model. The
smaller bounds apply to different restrictions. Combining
those restrictions as if they exhausted all local protocols
would leave a gap in the argument. [Checks, inputs and
adverse cases](../checks/README.md#tests-after-the-count)


## An example with twelve sites

Suppose the sender put four excitations among twelve sites and
the receiver found three survivors. The environment knows which
site lost an excitation. If Bob reports the exact number of survivors in half of the
block, the new public record may distinguish the original
allocations, even for the same lost position.
The resulting loss of coherence can cost real entanglement.

Alice instead chooses a division with two possibilities. Either
both sides started with two excitations or one side started with
all four. She records and reports the division, keeping the
allocation coherent. Bob reports only the parity of his count.
The side with an odd count contains the loss. A second division
there locates the loss within a triple, still keeping both original
allocations possible. Nothing about this procedure asks the
environment where the loss was.

With the [specified amplitudes](parity.md#four-excitations),
each transcript leaves 144 equally likely sender labels and three
equally likely lost positions. Reverse hashing gives
$`\log_2(144/3)=\log_2 48`$ bits. The best ordinary recursive
count cut on this same sector gives $`\log_2 45`$. This difference
is conditional. The [integer calculation](../checks/parity.py)
prices every use in a 252-site code that can encounter this and
other sectors on its way down a binary tree.

## Why a quantum high-loss coefficient exists

This section uses [the general optimized-probe result](../proof/conversion.md#passage-to-the-rate).
[Pirandola's revised paper](complementary.md#what-the-probe-argument-needs)
also gives the needed input reduction for this channel.
The direct lower bounds and the restrictions on particular
instruments do not require it. For a single input with population
$`x`$ define

```math
 \begin{gathered}
 \rho_{x,v}=|\psi\rangle\langle\psi|+x(1-v)|10\rangle\langle10|,
  \\
 |\psi\rangle=\sqrt{1-x}|00\rangle+\sqrt{xv}|11\rangle .
 \end{gathered}
```

These are the outputs from purifying diagonal inputs.
A general input at population $`x`$ and its conjugate by the
Pauli $`Z`$ average to the diagonal input. Alice can steer its
purification into that equiprobable ensemble and announce which
alternative she obtained. The channel commutes with $`Z`$ conjugation,
so local corrections recover the same probe output in either case.
Hence the supremum in the capacity argument can be restricted
to these $`\rho_{x,v}`$.

Let $`0<u<v<1`$. Set

```math
 \begin{gathered}
 d=(1-x)(1-u)+x(1-v), \\
 y=\frac{x(1-v)}{d},\qquad
 \lambda=\frac{u(1-v)}{v(1-u)} .
 \end{gathered}
```

Bob's successful filter $`\mathop{\mathrm{diag}}\nolimits(\sqrt\lambda,1)`$
on $`\rho_{y,u}`$ gives exactly
$`[u(1-v)/(v d)]\rho_{x,v}`$ before normalization, including the
off-diagonal term. The complementary Kraus operator is
$`\mathop{\mathrm{diag}}\nolimits(\sqrt{1-\lambda},0)`$. The success probability
is at least $`\lambda`$. On repeated independent trials keep a
fraction just below that probability to make any shortage unlikely.
It follows that $`(1-v)Q_2(\mathrm{𝒜}_v)/v`$ is nonincreasing.
Its supremum equals the high-loss coefficient

```math
 \lim_{v\downarrow0}\frac{Q_2(\mathrm{𝒜}_v)}{v}
 \ \in\ \left[\frac{\log_2 3}{3},\frac1{e\ln2}\right].
```

Here $`\mathrm{𝒜}_v`$ denotes the survival channel. The upper
endpoint uses [Pirandola's bound](https://arxiv.org/html/2611.29650v1)
$`\log_2[1+v(1-v)^{(1-v)/v}]`$. The leading coefficient would
improve if a probe yield $`D`$ at some fixed $`x,v`$ satisfied

```math
                 \frac{(1-v)D}{v(1-xv)}>\frac{\log_2 3}{3}.
```

This sufficient test follows by keeping the exact success
probability as $`u`$ tends to zero. It does not require exchanging
a limit and a maximum.

## How narrow is that finite test?

The published fixed-population bound gives
$`D\le h_2(xv)-x h_2(v)`$, with $`h_2`$ binary entropy in bits.
Write $`\theta=x(1-v)/(1-xv)`$. Substituting
$`x=\theta/(1-v+v\theta)`$ into the test, the upper bound on
its left side in nats becomes

```math
 -\theta\ln\theta-\sum_{j\ge1}
 \frac{v^j[(1-\theta)-(1-\theta)^{j+1}]}{j(j+1)} .
```

Expand $`(1-z)\ln(1-z)=-z+\sum_{k\ge2}z^k/[k(k-1)]`$
for $`0\le z<1`$. Every correction is nonpositive.
The leading term already requires $`1/3<\theta<0.404`$.
Then $`\theta(1-\theta)>2/9`$ and the first correction requires
$`v<9(1/e-\ln(3)/3)<0.015079`$.
[An integer check](../checks/ceiling.py) verifies the signs.
This confines a particular finite certificate. It does not
exclude other ways to determine the coefficient.

[Count cuts](partitions.md) · [Parity and the rate certificate](parity.md) · [High-loss proof](vacuum.md) · [Prior work](../REFERENCES.md#amplitude-damping)
