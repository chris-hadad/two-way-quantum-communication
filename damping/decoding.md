# High loss and decoding

[Amplitude damping](README.md) · [Rates and regimes](README.md#two-regimes-of-survival) · [All chapters](../contents.md)

* **Measurement order.** [First measurements](#the-first-measurement-and-a-choice-after-feedback) · [Three successes](#three-successes-on-five-sites) · [Shared signals](#when-triples-share-signals) · [Decoding less](#how-much-does-alice-have-to-decode)
* **Which sites to report.** [Five names](#reports-on-all-five-names) · [Sharp reports](#sharp-reports-at-any-length) · [One conversation](#testing-one-actual-conversation) · [Prepared pairs](#preparing-the-pairs-before-bob-speaks)
* **After a bit.** [What changes](#what-can-one-public-bit-change) · [What the labs keep](#how-much-can-the-labs-keep)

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
and a [five-site stream result](stream.md). The [information remaining](information.md) after a particular announcement
can constrain even unrestricted continuation. See the
[grid test](palette.md) and the [bound for nine or more receiver groups](continuation.md). These results do not
determine general two-way distillation.

### The first measurement and a choice after feedback

On a fresh eight-site pair, [every nontrivial sharp first measurement by Bob](first.md) leaves too little even for joint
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
With the [corrected integer estimate](line.md), [acyclic groupings](acyclic.md) still give exactly the independent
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

The last two hypotheses are different. By using a [hidden translation](hiding.md) at growing length, one can retain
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
Bob may still distinguish the two names. A [random sample](sample.md) and the [second possible survivor](redraw.md)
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

In the [overlapping measurement](combined.md), [revealing the component tests](hidden-sign.md) reduces the yield.
With the input free, a [single optimal cut](single-cut.md)
works at either timing. See the [rates, resources and errors](counted.md) and [verification instructions](../checks/README.md#the-missing-edge).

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
each position. Alternatively, [complete the partial transpose](transpose.md) before further measurements.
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

The common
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
would leave a gap in the argument. [Checks, inputs and adverse cases](../checks/README.md#tests-after-the-count)
