# Preparations and first reports

[Amplitude damping](README.md) · [The experiment](experiment.md) · [All chapters](../contents.md)

[Two saved blocks](#new-tests-of-the-first-measurement) · [Matching marginals](#what-the-small-reductions-miss) · [More answers](#first-messages-with-more-than-two-answers) · [Two targets](#two-different-targets-for-the-receiver) · [Varying the input](#a-whole-segment-of-five-site-preparations)

Which comparison matters? For two blocks the benchmark is silence with an optimized preparation. For a channel at high loss we compare with the leading coefficient of three rails. See also the [mixture theorem](mixed-inputs.md) and [limits on dependent preparations at eight](hidden-parity.md).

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
The same ceiling holds for [a bit with probabilities zero, t and one](ternary.md) at any common t, and for [any table on four quadrants](quadrant-table.md).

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

For the leading coefficient at eight blocks, try [the list test](word-lists.md) if Bob's answer leaves few words possible,
or [the noise test](detector-noise.md) if its likelihoods are
averaged over possible replacements of the names. Even [different answers in one measurement](detector-noise.md#different-tests-for-different-answers)
can qualify in different ways. The [effective number of words](eight-tests.md)
must exceed 2,330 at a tie. At the same time, a [test of one and two positions](eight-signal.md) must detect a signal under a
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
Compare [shortening a fixed list](shortening.md) with [compressing a sequence of decisions](report-cost.md) while retaining its yield.

At **any length from eight** a tie with the three-rail coefficient
requires the sum of the uniform RMS norms of the first likelihoods
to exceed 1.28373. The [moment proof](rms.md) includes arbitrarily
rare answers. Its test is consistent with a [strict gain over silence](rare-columns.md) even while diameter tends to zero.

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
covers any finite first report through six flags. The [later proof](noisy-seven.md) extends that exclusion to seven in both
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
between orders matter. The earlier [nearly constant positive likelihoods](five-letter.md) give a separate proof on a narrower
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
