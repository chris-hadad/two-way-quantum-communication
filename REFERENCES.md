# Prior work and the comparisons it supports

[Research home](README.md) · [Capacity](#the-capacity-question) · [Joint and individual outputs](#joint-and-individual-outputs) · [Recent damping results](#recent-half-survival-results) · [First measurements](#first-measurements) · [Qubit instruments](#qubit-instruments) · [Search limits](#limits-of-the-search)

**Literature check updated 22 December 2026 UTC.** This is a reading
guide to the dependencies and nearby claims. Version labels
identify the preprints we read. Unversioned links may change
with later revisions. Our comparison is limited to the material
we could examine. A search cannot certify priority. We distinguish our
arguments and software from the ingredients we use. The linked
papers and their figures are not redistributed.

The [four-answer proof at every length](damping/reversals.md)
and [the earlier comparison at five flags](damping/line-simplex.md)
concern measurements after saving five-site successes.
The three-rail benchmark and original larger-rail question
come from [Abdelhadi et al.](https://arxiv.org/abs/2410.22295v2).
The reply order and the physical accounting in the [one-bit paper](paper/README.md) and [extended record](paper/record.md) matter when comparing
with the channel results below. A complete separable list can
outperform the ordered protocols.

## Recent half-survival results

[Stefano Pirandola, v3, Appendix J.1](https://arxiv.org/html/2611.29650v3#A10.SS1) characterizes ordinary two-way capacity, with an input population budget, by a supremum over finite local circuits and excitation sectors. The test uses unconditional Bell infidelity, including failed branches. Twirling and hashing convert a sufficiently good finite test into a rate. This supplies improving lower bounds without an accuracy stopping rule. See also [what the previous revision established](#december-revision-on-amplitude-damping).

[Appendix J.3–J.5](https://arxiv.org/html/2611.29650v3#A10.SS3) gives exact-count splits and coherent options, including a ten-site split and decisions with one or two losses. Compare [our earlier twelve-site example](damping/README.md#an-example-with-twelve-sites). [Our reconstruction](damping/half-survival.md) checks the ten-site operation and the 180-site examples with and without it. We quote the 480-site rate and its comparison from [equations (220)–(222)](https://arxiv.org/html/2611.29650v3#A10.SS5) separately. We did not locate the decisions required to check that larger policy in the materials we examined.

[Xinglang Zhang and Zhiqing Cui](https://github.com/DelicateNorman/pc-90327/blob/74797320bf36d8e339a2a60f4683a76db141e62b/submission/proof.md) give related recursive splits and an exact one-survivor extraction when the number of excitations divides the block length. Their [Physics Commons submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/3269) includes an exact result for a restricted two-excitation channel. Compare the [fixed-count state and cuts](damping/partitions.md) and [three rails](damping/partitions.md#three-rails-and-six-uses). Their 132-site result and Pirandola's 480-site result concern channel uses. The [two-block comparison](damping/mixed-inputs.md) and [eight-block exclusions](damping/hidden-parity.md) concern an ordered procedure on saved successes. Neither kind of bound answers the unrestricted high-loss question.

## First measurements

* [Abdelhadi, Jochym-O'Connor, Siddhu and Smolin, v2, §2.4,
  Eq. (7)](https://arxiv.org/html/2410.22295v2#S2.SS4) give
  the one-loss mixture for weight two. Keeping a register for
  the lost name purifies that mixture in [our experiment](damping/first-tests.md).
  Their Eq. (3) gives the three-rail reference. Our additional
  restrictions concern the order of local filters and the final
  readout. See [the capacity comparison](#december-revision-on-amplitude-damping).
* Using a positive vector to bound a monotone homogeneous
  map is classical. See [Akian, Gaubert, Grand-Clément and
  Guillaud, v1, Theorem 12](https://arxiv.org/pdf/1904.05151v1#page=13)
  for nonlinear Collatz–Wielandt formulas and credit. The
  [grid proof](damping/two-saved.md) only needs the directly
  verified inequality on all rectangles. [The noisy
  calculation](damping/two-noisy.md) uses a line price related
  to [our earlier expansion](damping/variation.md).
* For list decoding see [Sason, v1, Corollary 2, Eq. (193)](https://arxiv.org/pdf/1911.02436v1#page=32)
  and the earlier sources cited there. The usual Fano bound
  uses the alphabet, list size and error probability. The
  [support comparison](damping/word-lists.md) also uses the
  orientations and the same physical preparation at every answer.
* [Leppäjärvi and Sedlák, v1, Definition 4](https://arxiv.org/html/2010.15816v1#S4)
  describe postprocessing a quantum instrument. For our
  [replacement calculation](damping/detector-noise.md) the
  probabilities are combined before the positive roots are
  taken. No finer measurement is required.
* [Khandelwal and Tavakoli, v2, Eq. (1)](https://arxiv.org/html/2503.00956v2#S2)
  define simulation by projective measurements and processing
  of both outputs. Their [mixture convention](https://arxiv.org/html/2503.00956v2#S4.SS1)
  includes noise chosen to help the simulator. They also
  study [unsharp measurements of a basis](https://arxiv.org/html/2503.00956v2#S5).
  We use the definition directly to test a [different binary
  instrument](damping/weak-simulation.md) with three eigenspaces.
  Its number of classical outcomes stays two in both dimensions.

## Qubit instruments

Our [example and repair](instruments/shared-choice.md) refer
to [Shishir Khandelwal and Armin Tavakoli, *Simulating Quantum
Instruments with Projective Measurements and Quantum Postprocessing*](https://journals.aps.org/prl/pdf/10.1103/bhr5-g71p),
Eq. (1), Theorems 1 and 2, and [Supplement C, after Eq. (16)](https://journals.aps.org/prl/supplemental/10.1103/bhr5-g71p/SuppMat.pdf#page=3).
The [preprint v2](https://arxiv.org/abs/2503.00956v2) also
gives the [four-label example](https://arxiv.org/pdf/2503.00956v2#page=3).
We state the noise channel explicitly in [our calculation](instruments/white-noise.md).
The [Pauli thresholds](instruments/pauli.md) are results of
Khandelwal and Tavakoli. We give independent arguments for the
three stated noise models. We have not audited all applications
of the rank conditions.

The underlying four-outcome **measurement** and its noise
threshold are established results. Our question is what one
can conclude for an instrument that also retains a quantum output.

* [Hirsch and coauthors, Lemma 2 and Appendix D](https://arxiv.org/pdf/1609.06114v4#page=6)
  give the guarantee for all noisy qubit measurements.
  [Oszmaniec and coauthors](https://arxiv.org/pdf/1609.06139v2#page=3)
  give the tetrahedral threshold. For the normalized directions
  compare [Rout, Horodecki and Bhattacharya](https://arxiv.org/pdf/2611.33559v1#page=13).
  [Guerini and coauthors](https://arxiv.org/pdf/1705.06343v2#page=18)
  relate simulation of qubit measurements to joint measurability
  with the antipodal measurement.
* The [proof with intersecting balls](instruments/sharp-bounds.md#expanding-balls)
  uses the Euclidean expansion constant in
  [Grünbaum, Theorem 3](https://faculty.washington.edu/moishe/branko/BG13.Covering.intersection.Minkow.pdf).
  We include the geometry to track [all equality cases](instruments/equality.md).
* For related questions about the most noise-tolerant
  nonprojective measurements see [Cobucci and coauthors](https://arxiv.org/html/2508.03652v2).
  [Strömberg's 2026 thesis record](https://lup.lub.lu.se/student-papers/search/publication/9229631)
  also addresses simulation of measurements and instruments.
  We make no priority claim.

The [new manuscript](paper/qubit-instruments.md) examines the journal
and preprint versions under the stated input simulation model.
The two signs discussed in Section 8 occur in [Supplement D,
Eq. (31)](https://journals.aps.org/prl/supplemental/10.1103/bhr5-g71p/SuppMat.pdf#page=5)
and [Appendix D of v2](https://arxiv.org/pdf/2503.00956v2#page=12).
This issue in the white-noise construction leaves the authors'
critical visibility unchanged.

For classical decisions versus reproducing quantum outputs, see
[Matsumoto's erasure example](https://arxiv.org/pdf/1409.5658v1#page=3)
and [Jenčová on comparing binary experiments](https://arxiv.org/abs/1110.4792v2).
The statistical distinction in Section 3.1 is already present
in Matsumoto. Here the erasure record has to come from the
specified projective simulator, and all ways of returning the
actual quantum state must be ruled out.

For the joint measurement interpretation compare
[Yu and coauthors, Theorem 1](https://arxiv.org/pdf/0805.1538v2#page=1),
[Gühne and coauthors, Section III.A](https://arxiv.org/abs/2112.06784v3)
and [Kiukas, McNulty and Pellonpää, Propositions 1 and 2](https://arxiv.org/pdf/2011.07239v3#page=2).
The readout question changes when one allows both outcomes of a
projective setting to be sent to a single label.

## Entanglement and reduced states

The [standalone paper](paper/matching.md) adds a construction
at 54 blocks and uses the [MacWilliams identity](https://doi.org/10.1002/j.1538-7305.1963.tb04003.x)
to improve the finite bounds at growing lengths. It derives
the needed binary identity directly. For related results about
the cost of forming correlated copies see also [Wyderka and
coauthors](https://arxiv.org/abs/2612.27106v1) and the discussion
of concurrent work in [Lami and coauthors, Section I.1](https://arxiv.org/html/2612.29274v1#S1.SS1).

The [matching inputs](damping/same-marginals.md) concern the
yield of two specified preparations under the same ordered
measurements. Three nearby questions help locate the claim.

* [Brandão and Eisert, v3, Theorem 1](https://arxiv.org/pdf/0709.3835v3#page=3)
  characterize the set of states that admit undistillable
  correlations across copies with the same bipartite marginals.
  They identify it with the convex hull of the undistillable
  states and explicitly set rates aside. Here two particular
  inputs agree on whole groups of positions. We compare **rates**
  in a restricted order, including joint messages across
  independent repetitions of these inputs.
* [Baio, Chruściński, Horodecki, Messina and Sarbicki, v2](https://arxiv.org/abs/1904.07650v2)
  study entanglement given local density matrices, including
  candidates maximizing negativity. [Kandpal, Arvind and Dorai, v1](https://arxiv.org/abs/2609.04896v1)
  study inference of multipartite entanglement from reduced
  states on small systems. Our two examples give exactly
  identical data to any method supplied just the indicated
  marginals.
* [Lami, Li, Regula, Wang and Zhu, v1, Theorem 1](https://arxiv.org/pdf/2612.29274v1#page=4)
  show product optimality for the entanglement cost of forming
  states with prescribed bipartite marginals. Our comparison
  goes in the distillation direction. The state preparation
  here is a public local filter on saved channel outputs.

For [the code states](damping/matched-small.md#matching-positive-amplitudes)
we use the link between uniform projections, minimum distance
and quantum reductions in [Goyeneche and Życzkowski, v2,
p. 5](https://arxiv.org/pdf/1404.3586v2#page=5).
See also [Rötteler and Wocjan, Theorem 10](https://arxiv.org/pdf/quant-ph/0409135v1#page=16)
on dual distance, [Shi, Li, Chen and Zhang, v2](https://arxiv.org/abs/2009.12497v2)
on uniform states and masking, and [Bajalan and Boyvalenkov,
Theorem 3](https://arxiv.org/pdf/2506.03688v1#page=5)
on irredundant arrays. For random linear distance estimates
see [Hao, Huang, Livshyts and Tikhomirov, v2](https://arxiv.org/abs/1912.12833v2).
The [three-basis estimate](damping/matched-long.md#low-input-from-three-bases)
uses elementary counts for its particular distribution of
generator columns.

The small states in our comparison have positive off-diagonal
entries in the logical basis. We match their values by including
the cross terms in one amplitude vector and, at large lengths,
by a [field product](damping/matched-long.md#high-input-from-a-field-product)
on the high side. The [swap at a common loss](damping/matched-small.md#an-identity-that-pays-for-the-loss)
and its weighted count turn these constructions into a
quantitative yield separation. No claim of priority follows
from these comparisons.

## Likelihoods and communication

The [new comparison](damping/how-many.md) uses the same
saved five-site state as the one-bit study. It asks how a
bound on the spread of a detector's likelihoods changes the
usefulness of another answer.

* [Lim and McCann](https://arxiv.org/abs/2001.11851v1) characterize
  maximum variance under a diameter constraint. We use that
  classical simplex bound after deriving the dimension and
  norm of the profitable directions from the measurement.
  The nearest-mean argument for [a shorter list](damping/shortening.md)
  is the usual squared-error principle. See [Lloyd](https://doi.org/10.1109/TIT.1982.1056489).
* For the [asymptotic question](damping/report-cost.md),
  [Wyner and Ziv](https://doi.org/10.1109/TIT.1976.1055508)
  provide the source coding setting with information at the
  decoder. [Cuff, Permuter and Cover, Lemma 14](https://arxiv.org/pdf/0909.2408v2#page=18)
  give the empirical coordination construction with side
  information. We use that mechanism. Our comparison requires
  the same table to preserve entanglement yield and control
  the likelihoods on the full uniform word space, even when
  their normalized distance has a negative exponential rate.
* For the norm sum and its limiting maximum see
  [Esposito, Gastpar and Issa, Theorem 3.1](https://arxiv.org/pdf/2405.08352v3#page=7)
  and [Issa, Wagner and Kamath](https://arxiv.org/abs/1807.07878v1).
  We state the input distribution whenever using this measure.
  The diameter of the normalized columns is a separate quantity.
* [Wilde, Hayden, Buscemi and Hsieh](https://arxiv.org/abs/1206.4121v2)
  study quantum measurement simulation, including quantum side
  information. Here it suffices to reproduce empirical frequencies
  and retain at least the specified conditional entropy. The
  labs may change the measurement. [Wilde's two-round weak
  measurement](https://arxiv.org/abs/2610.04831v1) compares
  randomness distillation on isotropic states. Our output is
  entanglement in the ordered five-site experiment.

The [earlier weak bound](damping/weak-length.md) controls the
maximum on every word. The [new limit](damping/report-limits.md)
uses uniform averages. In [the earlier decoding task](damping/coding.md)
Alice has to recover a specified fine record. The different
requirements matter to both the statements and the proofs.

## Seven blocks and erasure

[Abdelhadi et al., Sections 2.2 and 2.4](https://arxiv.org/html/2410.22295v2#S2.SS2)
give the three-rail rate and study weight-two encodings.
[Pirandola, v2](https://arxiv.org/html/2611.29650v2)
analyzes the sectors and the different assistance classes.
The [seven-block comparison](damping/noisy-seven.md) fixes the order
after saving seven five-site successes. It excludes an arbitrary
finite noisy first report in that experiment. It does not give
a general LOCC converse matching the three-rail lower bound.

For the [one-block example](damping/noisy-seven.md#where-a-false-gain-comes-from)
we use [Devetak and Winter, Theorem 10](https://arxiv.org/pdf/quant-ph/0306078#page=7)
for the hashing lower bound on a maximally correlated state.
Comparing with the separable diagonal gives the matching upper
bound. See also [the earlier measurement references](#measurements-and-coherence)
and [the distinction from locking a classical bit](#losing-a-classical-bit).
Here the labs can use a finer answer before discarding it.
Changing the measurement changes which reply Alice can implement
in the first place.

## Joint and individual outputs

[Vishal Singh and Mark M. Wilde, *Two-way assisted quantum
and secret-key capacities from bipartite state distillation*,
v1](https://arxiv.org/abs/2612.25102v1) gives the same optimized
probe formula for finite-dimensional memoryless channels.
[Theorem 3.1 and Corollary 3.4](https://arxiv.org/html/2612.25102v1#S3)
include the average-input bound for a fixed locally initialized
protocol and the uniform continuity application to the quantum
part of Open Problem S7. Our [capacity proof](proof/conversion.md#passage-to-the-rate)
uses the same state-continuity result for attainment and the
modulus. Their [Section 6](https://arxiv.org/html/2612.25102v1#S6)
also gives a secret-key formula, key continuity where two-way
quantum capacity is positive, and a channel/state continuity
equivalence. The Bell supply in our proof cannot be assumed
available from any state with positive key.

* [Their Theorem 3.2](https://arxiv.org/html/2612.25102v1#S3.SS1)
  controls each reference–output marginal at exact supply.
  [Appendix B](https://arxiv.org/html/2612.25102v1#A2) gives
  the qutrit pinching example and the limiting joint error of
  one half. The [finite optimum](proof/joint-simulation.md#lower-bound-and-an-exact-answer)
  here evaluates that error at every size, solves the cases
  with extra probes or Bell pairs and covers arbitrary block
  dimensions with maximally entangled conditional inputs.
* We use [their two averages](https://arxiv.org/html/2612.25102v1#S5)
  on a different auxiliary state to obtain a quantitative
  joint bound from independent probe outputs. The earlier
  [coherent-program argument](proof/finite.md) and its
  [cost](proof/cost.md) are essential to our implementation.
  The qubit threshold in [their Appendix E](https://arxiv.org/html/2612.25102v1#A5)
  prices a port-selection protocol with a different resource.
  For the multi-port optimization see also
  [Mozrzymas, Studziński and Kopszak](https://arxiv.org/abs/2011.09256).
* Square-root scales also occur in
  [Harrow and Lo](https://arxiv.org/abs/quant-ph/0204096)
  and [Hayden and Winter](https://arxiv.org/abs/quant-ph/0204092)
  on pure-state dilution. Here classical messages are free.
  The lower bound measures additional initial entanglement
  for a fixed joint experiment with independent mixed resources
  and an inaccessible reference.

## Bosonic channels and marginal simulation

[Version 2, Appendix G](https://arxiv.org/html/2612.27191v2#A7) adds a finite-circuit formulation for the indicated Gaussian channels. Its energy assumptions matter. The comparison below describes the earlier version.

[Stefano Pirandola, Matthew Barber, Leonardo Banchi and Gaetana
Spedalieri, *Two-way quantum and secret-key capacities of bosonic
channels*, v1](https://arxiv.org/abs/2612.27191v1) give state
optimization formulas for memoryless bosonic channels with a
mean photon budget and take its limit for unrestricted rates.
Their [Appendix C](https://arxiv.org/html/2612.27191v1#A3)
controls marginals. Figure 4 highlights the distinction from
a joint product approximation. Appendix B addresses the joint
distillation target. Their note added identifies the related
finite-dimensional result of Singh and Wilde. Our [joint-error
calculation](proof/joint-simulation.md) concerns a fixed finite
experiment and the cost of a product approximation at the
simulation step. The finite-dimensional proof here does not
extend its error estimates to arbitrary photon budgets.

## What the order of the measurements adds

The [four-block result](damping/four-axis.md) compares one ordered
instrument with a complete list of diagonal product operations on
the very same spaces. Three pieces of background matter here.

* [Bennett and coauthors, v4](https://arxiv.org/abs/quant-ph/9804053v4)
  distinguish joint and local discrimination of orthogonal product
  states. See also [Chitambar and coauthors, v2](https://arxiv.org/abs/1210.4583v2)
  on local operations and classical communication. Our list pays
  for every diagonal input and achieves the support interpolation
  for the stated separating cuts. We know no way to implement it
  by local operations and classical communication.
* [Ma and Ishwar, v4, Theorem 1](https://arxiv.org/pdf/0908.3512v4#page=10)
  characterize an interactive coding problem using concavity in
  separate arguments. [Filmus, Hatami, Li and You, Section 3.1](https://arxiv.org/abs/1703.07833v1)
  use local concavity conditions for information complexity. In
  our comparison, one sum of weights splits at a measurement while
  the other stays fixed. The terminal charge is the entropy paid
  on matched weights. The [limitation from five blocks](damping/split-limits.md)
  concerns a specified family of such comparisons.
* The [Error Correction Zoo, equation (1)](https://errorcorrectionzoo.org/c/tetracode)
  gives the generator matrix of the classical ternary tetracode.
  The [four-answer example](damping/error-directions.md) encodes
  omitted colors by that code. Appendix L proves the optimization
  over measurements and the cost of disjoint queries on proper subsets
  for the specified preparation.

The restriction on the [sum of likelihood maxima](damping/three-answers.md)
uses the full alphabet. The [information bound](damping/first-information.md)
uses the actual input and Shannon information. These two quantities
can behave very differently on words of small prior probability.

## Three answers and the product test

The [three-answer argument](damping/three-reports.md) uses the
five-site one-survivor problem from the [weight-two comparison](#amplitude-damping).
The restriction is to one diagonal measurement of the survivor
word followed by a joint separating reply. Both parties can keep
coherence within the alternatives of an outcome. The restriction
does not follow from a theorem about general channels, and the
broader separable class admits [a different answer](damping/triple.md).

* [Harrow and Montanaro, v6, Theorem 1 and Section 2](https://arxiv.org/pdf/1001.0017v6#page=3)
  study the product test by local swaps on two copies. We use
  the expression for the acceptance probability as a mean of
  purities. At [five flags](damping/flag-counts.md#five-flags)
  the test is applied to abstract normalized indicators of
  survivor sets. Appendix F of the [extended record](paper/record.pdf)
  derives the required integer recursion and the inequality for
  nine or ten orientations. The laboratories need not perform
  a swap test.
* [Issa, Wagner and Kamath, Theorem 1](https://arxiv.org/pdf/1807.07878v1#page=7)
  identify the logarithm of the sum of the maximum transition
  probabilities as maximal leakage. We take each maximum over
  all survivor words. Restricting the maximum to orientations
  of an individual pair word gives a different parameter, used
  in [the binary proof](damping/one-bit.md).
* The [cycle](damping/biased-cycle.md) uses the same conditioning
  on a table of names as the [earlier comparison](damping/permutations.md).
  Its two-position biased input and separate optimizations are
  specific to this experiment. The [calculation for erasing a
  measurement result](damping/grid-rows.md#erased-labels) uses
  [Devetak and Winter's hashing inequality](https://arxiv.org/pdf/quant-ph/0306078#page=7)
  for the achievable rate and the separable comparison for
  the converse. The row states are maximally correlated.

## Signed swaps and an approximate product

The comparison under [reversals](damping/reversals.md#same-names-different-losses)
uses two mathematical copies of a vector on the ends of the
occupied pairs. The underlying product test and the bound on
product overlap are established tools.

* [Foulds, Kendon and Spiller, v3](https://arxiv.org/abs/2009.07613v3)
  use controlled swaps to detect entanglement. For the joint
  law of the local signs and the vanishing probability of odd
  Hamming weight on a pure input, see [Beckey, Gigena, Coles
  and Cerezo, Propositions 2 and 3](https://arxiv.org/pdf/2104.06923v3#page=3)
  in the qubit setting. Appendix S uses the commuting swaps on
  endpoint spaces of different dimensions. Orthogonality and
  the full swap suffice for the parity identity.
* [Soleimanifar and Wright, Theorem 8 and Section 2.2](https://arxiv.org/pdf/2201.01824v1#page=6)
  give the sharp upper branch of product-test acceptance as
  a function of squared product overlap. [Beckey, Granha Jeronimo
  and Wu, Theorem 1.1](https://arxiv.org/pdf/2607.21477v1#page=4)
  give the exact curve for all overlaps. We need the branch
  above one half. At a product-test failure probability below
  one quarter, the squared product overlap is at least the
  larger root of the equation equating failure to the product
  of the root and its complement. Appendix S includes a short
  Schmidt-decomposition argument for this implication.

In the five-site problem each orientation selects exactly one
end at every position. We use the signs on these particular
subsets, including the case of a dominant parity and the cost
on its two halves. The comparison then has to work at the loss
distribution after the report. The product-test bound alone
does not settle the entropy question.

### How large can a single pattern be?

[Morelli and Huber, Theorem A, Eqs. (4) and (5)](https://arxiv.org/html/2612.17074v1#S1)
give a shorter route to one step of Appendix S.4. The following
is a consequence of their linear entropy inequalities.

Take two identical copies of the pure state in Appendix S.2 of the
[extended record](paper/record.pdf). At each
position multiply the two endpoint swap signs to get the sign
of the swap of that whole position. Let U be the set of negative
positions and P the probability that U is nonempty. Fix three
distinct positions. Let b, c and t be the probabilities of
exactly one, two and three negative signs among these three.

Label the three positions 1, 2 and 3. For a subset S of them, the linear entropy
$`\tau_S=1-\mathop{\mathrm{Tr}}(\rho_S^2)`$ is twice the probability
of an odd number of negative signs on S. Apply the cited
inequalities to the three-position marginal. Each of
$`2\tau_1,2\tau_2,2\tau_3,2\tau_{123}`$ is at most
$`\tau_{12}+\tau_{13}+\tau_{23}=4(b+c)`$.
Adding the four left sides gives $`8(b+c)+16t`$.
Hence $`2t\le b+c`$ and $`3t\le b+c+t\le P`$.

Any specified pattern U of size at least four requires three
specified negative signs. Its probability is at most P/3, even
before requiring a particular parity on the low endpoints.
Since the full swap fixes the two copies, U has even size.
A nonempty pattern of probability greater than P/3 must
therefore have size two. This dispenses with the small residual
hypothesis for that implication. It leaves the remaining
estimates and the physical rate bounds unchanged.

## The first message on many triples

The [color example](damping/permutations.md) uses a source
with correlated omissions and a particular physical order.
The [one-message rate](damping/answer-rate.md) uses a classical
[covering argument](https://gwern.net/doc/cs/algorithm/information/1959-shannon.pdf)
and the [decoder side-information inequality](https://web.mit.edu/6.962/www/www_fall_2001/kusuma/wynerziv.pdf).
For the role of an encoder that knows which positions matter,
compare [Martinian, Wornell and Zamir](https://arxiv.org/pdf/cs/0408062#page=3).
The conversion of an actual reply to a prediction on six
permutations, the matrix check over all prediction maps and
the attainment by a coherent color measurement belong to this
specific problem.

[Anthony M. Polloreno, v1, Theorem 1](https://arxiv.org/html/2611.40660v1)
compares joint and separate preprocessing of a degradable shared
state under a forward communication budget and obtains a strict
intermediate-budget advantage. Our alphabet constraint is on
Bob’s first public message only. Classical messages for the
joint separating reply, loss recovery and subsequent distillation
remain free. The restrictions and the input states differ.

## Losing a classical bit

[Ao-Xiang Liu, Xue-Hao Yu and Cong-Feng Qiao, *Locking Two-Way
Distillable Entanglement and the Secret Key Rate with One
Classical Bit*, v1](https://arxiv.org/abs/2612.26590v1) show in
[Theorem 1](https://arxiv.org/html/2612.26590v1) that discarding
one classical bit per copy can cost a growing amount of two-way
distillable entanglement and key. In their examples the bit is
already a register of the state. A coherent merger in the
[five-site calculation](damping/hidden-shift.md) instead changes
what is measured in the first place. Erasing a finer record
afterward can leave an incoherent mixture. Those operations
have separate ledgers in [the finite examples](damping/grid-rows.md#timing-and-mergers).

## Measurements and coherence

The [paper](paper/README.md) asks how much of a survivor
word to measure. Its setting uses the weight-two encoding
of [Abdelhadi, Jochym-O’Connor, Siddhu and Smolin](https://arxiv.org/html/2410.22295v2#S2.SS4).
For the high-loss benchmark and the larger operation
classes see [the December revision](#december-revision-on-amplitude-damping).

* [Czechlewski, Grudka, Ishizaka and Wójcik](https://arxiv.org/abs/0811.4046v2)
  use local weight projections that retain the alternatives
  inside a weight sector. They compare bisection and hashing
  after the counts and apply the protocol to amplitude damping.
  Here we fix a survivor sector, allow any joint preparation
  on the pairs and test one announced bit followed by a
  joint separating reply.
* [Jicun Li, Wei Xie, Jun Wu, Honglin Chen and Xiang-Yang Li](https://arxiv.org/pdf/2608.18440v3#page=2)
  use a two-label projection on a qutrit to preserve a Bell
  component. Theorem 1 gives a separation between LOCC and
  local stabilizer operations with classical communication in
  that model. Their result is a precedent for the value of a
  coarse measurement. Our [rank price](damping/density.md)
  concerns a complete linear answer on a different resource,
  allowing an arbitrary later separating reply. It gives no
  general stabilizer converse.

For [the reported state](damping/counted.md), we apply
[pure-state concentration](https://arxiv.org/abs/quant-ph/9511030v1)
to the rows after learning the loss. The ensemble upper bound
is also a special case of [Leditzky, Datta and Smith, v4,
Theorem 3.7](https://arxiv.org/pdf/1701.03081v4#page=21).
The [one-bit paper](paper/README.md) gives the finite overlap
bound directly by [data processing](https://link.springer.com/article/10.1007/BF01609396).
The additional point here is that the laboratories can identify
the row by local operations using the announced cuts.

The orientation statistic in the [long-length bound](damping/one-bit.md#lengths-26-through-109)
has a classical interpretation. Take the fair orientation word
as input and the pair word together with the report as output.
The logarithm of M is the maximal leakage of that channel by
[Issa, Wagner and Kamath, v1, Theorem 1](https://arxiv.org/pdf/1807.07878v1#page=7).
The auxiliary output includes the pair word only in this
classical comparison. The actual receiver has no such record.

The [all-length proof](damping/one-bit.md) and
[experiments with sign words](damping/sign-words.md)
use the joint probabilities of allowed histories. Holding
one endpoint distribution fixed across the other sides,
and paying for incorrect projections on a large list,
are specific to these arguments. We use the elementary
orthogonality of binary characters and the root bound for
polynomials over a field. We claim no new coding theorem
for those ingredients.

## Columns and public decisions

This edition asks what a complete linear report can cost
in the [five-site experiment](damping/counted.md), and what
is gained by retaining only one decision.

* [Edmonds, Theorem 1](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p67_A1b.pdf)
  gives the partition criterion for independent classes.
  [Devriendt and Mulas, v3](https://arxiv.org/abs/2306.15267v3)
  treat uniform density and the constant point in the base
  polytope. We give the arguments needed for the retained
  columns in [the rank bound](damping/density.md#keeping-several-bases).
  These ingredients are classical. The side count, charge
  for orientation information and five-output calculation
  concern this particular reporting problem.
* For related entropy bounds in finite groups compare
  [Abbe, Li and Madiman](https://arxiv.org/abs/1512.00135v4)
  on weighted sums and
  [Madiman, Wang and Woo](https://arxiv.org/abs/1710.00812v4)
  on prime cyclic groups. We prove the scalar inequality
  used for two bases directly. A bound on full public
  syndromes is narrower than one on arbitrary stabilizer
  protocols. For an example of the different coding
  question see [Matsumoto](https://arxiv.org/abs/quant-ph/0209091v4).
* [Li and El Gamal, v4, Theorem 1](https://arxiv.org/pdf/1701.02827v4#page=2)
  provide the strong functional representation theorem
  used to [fix the two decisions](damping/fixed-maps.md).
  The sharper bound in [Li, v1, Theorem 8](https://arxiv.org/pdf/2611.13397v1#page=7)
  also applies. We include a finite proof with enough
  precision for the example. The application here must
  preserve coherence within a public answer and pay the
  conditional information about the loss. The fixed
  tables are chosen before running the protocol.
* For the geometry behind [the five-cycle argument](damping/pentagons.md)
  compare [Behrend on fractional perfect matchings with
  prescribed degrees](https://arxiv.org/abs/1301.7356v1).
  We prove the needed five-vertex decomposition and the
  mixed inequalities separately. The degree description
  by itself cannot justify a reduction to tests only at
  the extreme laws.

The calculations use the [three-rail reference](https://arxiv.org/html/2410.22295v2#S2.SS2).
The [December revision](#december-revision-on-amplitude-damping)
remains directly relevant. A gain over an omitted report
does not by itself improve the channel lower bound at leading
order. We found no matching quantitative separation in the
comparisons examined. This is a limited literature check.

## December revision on amplitude damping

The [version list](https://arxiv.org/abs/2611.29650)
records a 22 November version and a 13 December 2026
revision adding Section VI. The [new section](https://arxiv.org/html/2611.29650v2#S6)
and [Appendix I](https://arxiv.org/html/2611.29650v2#A9)
are material to the comparison. The earlier guide
linked the first version for the sector simulation,
exact resource relative entropy and upper curve.
The revision also supplies the identical diagonal
probe reduction for ordinary amplitude damping, and
the exact SEP and completely PPT-preserving capacities,
including population constraints. In particular,
equations (46), (48) and (49) overlap the damping
statements in this project. Neither route settles
the ordinary capacity.

Our [general proof and damping specialization](https://github.com/chris-hadad/two-way-quantum-communication/commit/31374b4c64097435e72a1875c3fb8b6874cb4149)
and [assisted results](https://github.com/chris-hadad/two-way-quantum-communication/commit/a069c73aa86236ec7bb0b4f2c9face7de10f8018)
are preserved in the repository history. The
[technical comparison](damping/complementary.md)
distinguishes joint output error from control of
pairs of runs and shows the duality between the
two finite sampling constructions. Version dates
alone do not determine priority or influence.

For two other distinctions, [simulation cost](https://arxiv.org/abs/2612.03467)
asks how much shared entanglement is needed to reproduce
a channel. [Das, Bäuml and Horodecki](https://arxiv.org/pdf/2612.02372v1#page=30),
Proposition S15, discuss a fixed Choi comparison.
The first question here concerns generation of entanglement
with the input optimized.

## Subset entropy and weak reports

The [entropy comparison](damping/response.md#a-finite-bound-with-arbitrary-replies)
uses a fractional-cover inequality of the type surveyed by
[Madiman and Tetali](https://arxiv.org/abs/0901.0044).
For channel contraction see [Polyanskiy and Wu](https://arxiv.org/abs/1508.06025).
For perspective on complex norm bounds see [Ivanisvili
and Kalantzopoulos](https://arxiv.org/abs/2407.18053)
for a Gaussian setting and [Arhancet](https://arxiv.org/abs/1403.6737)
on analyticity of semigroups. The [all-length argument](damping/weak-length.md)
here proves its complex perturbation estimate for a
specific finite map between survivor and pair functions.
No Gaussian or semigroup hypothesis is imposed.
The physical task uses unlimited classical communication.
The [limited interaction problem](https://arxiv.org/abs/1601.00899)
has a different resource constraint.

## The capacity question

* [Horodecki, Horodecki and Horodecki, *Binding entanglement
  channels*](https://arxiv.org/abs/quant-ph/9904092) and
  [Das, Bäuml and Horodecki, Theorem S2, v1](https://arxiv.org/html/2612.02372v1#S2.SS4)
  connect positivity with Choi-state distillability. Postselecting
  a string of Bell outcomes loses rate.
  [Proposition S15](https://arxiv.org/html/2612.02372v1#S9.SS3)
  is especially important here. Part (a) supplies the subspace
  counterexample. Part (b) shows why one cannot simply subtract the
  distillable entanglement of arbitrary shared input memory.
  [Open Problem S7](https://arxiv.org/html/2612.02372v1#S14)
  asks about continuity, including rank-deficient channels with
  positive capacity.
* [Pirandola, Laurenza, Ottaviani and Banchi](https://arxiv.org/abs/1510.08863)
  develop teleportation stretching for adaptive communication.
  [Pirandola, Laurenza, Lupo and Pereira, Lemma 2, v4](https://arxiv.org/html/1803.02834#S2.SS4)
  give a port-based comparison for arbitrary protocols. Equation
  (17) there uses $`nM`$ Choi states to bound the error by $`n\delta_M`$.
  [Takagi et al., Corollary 5, v1](https://arxiv.org/html/2609.40215v1#S4)
  give a universal Choi lower bound and capacity under teleportation
  covariance. Our conversion fixes the experiment and its input,
  designs the probe for it, keeps the reference and accounts for
  the number of probes required.
* [Schmitt and Sutter, *Distillable entanglement is continuous*,
  v1](https://arxiv.org/html/2610.35722v1), Theorem 1.2, supplies
  state continuity for attainment and the continuity estimate
  after (18). Lemma 2.2 covers assisted distillation. Our
  [rate proof](proof/conversion.md#passage-to-the-rate) also
  removes the sublinear Bell supply directly.
* [Berta et al.](https://arxiv.org/abs/1108.5357),
  [Tang et al., v1](https://arxiv.org/abs/2609.28592v1) and
  [Fang, v1](https://arxiv.org/html/2612.03467v1) study costs of
  realizing channels. In particular, Fang treats qubit channels
  against adaptive tests. The resources in (15) are outputs of the
  channel on probes and a small additional supply of Bell pairs.
* [Devetak and Winter, Theorem 10](https://arxiv.org/pdf/quant-ph/0306078)
  give the hashing inequality used for achievability.
  [Winter, Lemma 2](https://arxiv.org/pdf/1507.07775) gives the
  conditional entropy estimate for almost perfect Bell pairs.

## Implementing and pricing the conversion

* [Berry, Childs, Cleve, Kothari and Somma](https://arxiv.org/abs/1412.4687)
  give the truncated Taylor method. Here both the register routing
  and the initial entanglement supply must be counted.
* [Kahn and Guţă](https://arxiv.org/abs/0804.3876) provide background
  on local asymptotic normality. [Jones, *Von Neumann algebras*](https://math.berkeley.edu/~vfr/MATH20909/VonNeumann2009.pdf#page=32)
  covers Kaplansky density. Chapter 3 develops the particular
  two-vector calculation including tied eigenvalues. Chapters 1
  and 2 do not use this limit.
* [Cirac, Dür, Kraus and Lewenstein](https://arxiv.org/abs/quant-ph/0007057)
  and [Berry](https://arxiv.org/abs/quant-ph/0608137) are precedents
  for small-angle gates, random signs and correction. The stock
  estimate in (22) handles the entire growing list of shrinking
  rotations, including truncated preparation and overflow.
* [Nielsen, Theorem 1](https://arxiv.org/pdf/quant-ph/9811053)
  gives the deterministic pure-state majorization criterion.
  [Vidal](https://arxiv.org/abs/quant-ph/9902033) treats probabilistic
  conversion. For square-root scales in dilution and second-order
  pure-state conversion see [Harrow and Lo](https://arxiv.org/abs/quant-ph/0204096),
  [Datta and Leditzky](https://arxiv.org/abs/1403.2543) and
  [Kumagai and Hayashi](https://arxiv.org/abs/1306.4166). Our
  comparison starts with a publicly sampled, changing mixed block
  and tests the output after the environment has been discarded.

## Amplitude damping

* [García-Patrón, Pirandola, Lloyd and Shapiro](https://arxiv.org/abs/0808.0210)
  develop reverse coherent information.
  [Czechlewski, Grudka, Ishizaka and Wójcik, v2](https://arxiv.org/pdf/0811.4046v2)
  combine weight measurements, bisection and one-way hashing on
  mixtures of a pure entangled state and an orthogonal product
  state. Their pure-pair-plus-vacuum description is closely related
  by a local bit flip. Here compatible subset measurements can impose
  a chosen occupancy, and the two parties can preserve a superposition
  of several occupancies when they announce a parity.
* [Abdelhadi, Jochym-O'Connor, Siddhu and Smolin, v2](https://arxiv.org/html/2410.22295v2#S2.SS2),
  [Physical Review Research 8, 013018 (2026)](https://journals.aps.org/prresearch/abstract/10.1103/8kdf-37gp),
  give the three-rail protocol in (3), optimize weight-one
  encodings and investigate weight two in §2.4. Their damping
  probability is one minus the survival probability used here.
* [Pirandola, 22 November 2026, v1](https://arxiv.org/html/2611.29650v1),
  especially (2), (22)–(23), Appendix C and the fixed-population
  argument in Appendix E, gives the sector resources, their exact
  additive relative entropy of entanglement and the upper curve.
  [The phase-covariant extension, 1 December, v1](https://arxiv.org/html/2612.01368v1)
  also concerns regularized relative entropy. That quantity is an
  upper comparison. Both [the project's construction](damping/sector.md)
  and [the revised damping paper](damping/complementary.md)
  give attainment under SEP and PPT assistance. LOCC is still open.
* [Pirandola, 25 September, v1](https://arxiv.org/abs/2609.31609)
  gives series for other capacities and analytical bounds on assisted
  rates. An earlier check used [the 25 September Zenodo edition](https://zenodo.org/records/22964748).
  Theorem IV.1, equation (26), bounds the two-way rates by optimized
  reverse coherent information from below and a balanced-squashing
  calculation from above. The November sector comparison improves
  the upper bound.
* [Barber and Pirandola, v1](https://arxiv.org/abs/2611.33317)
  give examples where a related converse is strict. For the broader
  open question see [Open Quantum Problems, C13](https://open-quantum-problems.vercel.app/p/C13).

## Strong converses and operation classes

* [Pirandola, v1, Appendices B–E](https://arxiv.org/html/2611.29650v1#A2)
  gives the exact simulation on fixed input weight, the phase
  comparison, the replica argument for an adaptive experiment
  and the upper curve. We keep the full sequence of probabilities
  and bound the overlap on each one. The [second proof](damping/strip.md)
  interpolates the Kraus operators directly.
* [Rains, v2, Theorem 3.1](https://arxiv.org/pdf/quant-ph/0008047)
  gives the PPT distillation test used in [the sector proof](damping/sector.md#exact-ppt-overlap).
  [Lami, v2, 3 December 2026](https://arxiv.org/pdf/2610.12454v2)
  uses three-lines interpolation for PPT state distillation,
  including strong converse bounds. [Barber and Pirandola, v2](https://arxiv.org/html/2610.26783v2)
  give exact PPT-assisted capacities for bosonic Gaussian channels
  and use photon-sector estimates. Our states have qubit occupations
  and an explicit test on each finite sector. The [separable
  construction](damping/sector.md#a-separable-protocol-with-less-than-one-ebit-of-loss)
  needs an additional argument about every incompatible pair.
* [Oohama, Theorem 4, page 3](https://arxiv.org/pdf/1701.06545)
  records the Dueck–Körner formula for the classical strong
  converse exponent. For the binary Z-channel a zero input can
  only give a zero output. Substitution gives [the same exponent](damping/exponent.md#result)
  after converting units. The quantum proof does not assume the
  classical theorem or a classical reduction of the input.
* [Chitambar and Duan, v2, Theorem 2](https://arxiv.org/pdf/0811.3739)
  already distinguish mixed-to-pure transformations by SEP and LOCC
  in three local dimensions. [Childs, Leung, Mančinska and Ozols](https://arxiv.org/pdf/1206.5822)
  bound discrimination error by examining an intermediate stage
  of an LOCC protocol. Our [finite separation](damping/finite.md)
  uses two amplitude-damping sectors and bounds overlap at a given
  target rank even in the closure of LOCC.

## Feedback and decoding

* [Chitambar et al., v2](https://arxiv.org/abs/1210.4583)
  describe LOCC instruments and distinguish finite protocols
  from their closure. [Liu, Cuff and Verdú, v3, Definitions
  5–6](https://arxiv.org/pdf/1601.00899#page=8) use separate
  concavity for interactive secret key generation. In [our
  calculation](damping/ordered.md) the two laws describe local
  labels sampled independently in the proof. Conditioning on
  incidence recovers the relevant quantum probabilities.
* [Rains, Theorem 3.1](https://arxiv.org/pdf/quant-ph/0008047)
  gives the one-shot PPT test. [Lami, v2, Theorem 1](https://arxiv.org/pdf/2610.12454v2)
  and the absolute-value variant give a regularized measurement
  formulation. We use a pair of orthogonal effects and an
  explicit comparison on the [measured state](damping/ppt.md).
  The [sign restriction](damping/signs.md) concerns the whole
  pulled-back test in the stated basis.
* [Brandão and Datta, v2, Theorem 1](https://arxiv.org/pdf/0905.2673)
  and [Regula, Fang, Wang and Gu, v2, Lemma 13](https://arxiv.org/pdf/1906.01648v2#page=9)
  discuss the non-entangling test. [Chitambar et al.,
  v2](https://arxiv.org/abs/1711.03835) show why a tensor
  product of such channels needs care. Our [global
  comparison](damping/preserving.md) proves the product overlap
  bound directly, applying one channel to the whole bank.
  [Lami and Regula, v2](https://arxiv.org/abs/2307.11008)
  impose a further dual restriction. [Lin, Li and Fang,
  v3](https://arxiv.org/abs/2601.10190) treat universal
  distillation and exponents for several free operation classes.

## One-way protocols, parity checks and codes

* [Leditzky, Datta and Smith, v4, Propositions 2.4 and 2.6
  and Theorem 2.8](https://arxiv.org/pdf/1701.03081#page=7)
  give one-way distillation results for degradable states
  and bounds via decompositions. The [partition isometry](damping/direction.md)
  applies these facts to all uniform count states. [Ahmed,
  Smith and Wu, v1](https://arxiv.org/abs/2603.23417) study
  further conditions in the absence of degradability.
* [Bennett, DiVincenzo, Smolin and Wootters, v2](https://arxiv.org/pdf/quant-ph/9604024)
  and [Vollbrecht and Verstraete, v2](https://arxiv.org/pdf/quant-ph/0404111)
  are precedents for local parity readout, recurrence and
  hashing. Here the posterior concerns the orientations of
  occupied grids and actual survivors. Reading a loss type
  can cost usable coherence. [Christandl and Ferrara, v3](https://arxiv.org/abs/1609.04696)
  give related background on hidden systems and private states.
* [Abawonse, Hązła and O'Donnell, Theorem 4](https://arxiv.org/pdf/2508.06940#page=5)
  prove the linear code weight inequality used here in the
  binary case. See also [Samorodnitsky and Sberlo, v2](https://arxiv.org/abs/2008.07236)
  and [Erez, Ordentlich and Shamai](https://arxiv.org/pdf/2401.14710).
  We include the argument for the chosen probabilities and
  give a [separate inequality](damping/nonlinear.md) for
  arbitrary posterior distributions.
* [Biswas et al.](https://arxiv.org/abs/2212.10664) study
  finite mixed-state transformations with separable operations.
  [Zhu and Wang, v1](https://arxiv.org/abs/2608.12135)
  discuss limitations of a proposed bound for exact PPT
  distillation. Here we compare [separable and PPT maps](damping/seven.md)
  on the same measured input for each finite bank. No
  asymptotic separation is inferred from strict finite gaps.


## Ordered filters and conditional entropy

* [Liu, Cuff and Verdú, v3](https://arxiv.org/pdf/1601.00899v3#page=8)
  use marginal concavity for interactive communication.
  [Wunderlich, v1, Appendix B](https://arxiv.org/pdf/2611.11488v1#page=23)
  gives a computer-assisted information-complexity
  comparison using a separately concave function. Here
  the [two crossed tests](damping/unequal.md#a-price-that-depends-on-order)
  concern the local basis of a quantum instrument, including
  inputs of zero physical probability.
* [Sakai and Iwata, v1, equation (64) and Theorem 5](https://arxiv.org/pdf/1602.04577#page=15)
  give sharp relations between conditional Shannon entropy
  and the expected norm of a conditional law. At order one
  half this yields the [scalar interpolation](damping/filling.md#a-cost-for-a-nonuniform-array)
  used to bound the contribution of long parts. We give the
  short argument needed for this case.
* [Bareiss](https://www.ams.org/mcom/1968-22-103/S0025-5718-1968-0226829-0/S0025-5718-1968-0226829-0.pdf)
  gives integer-preserving elimination. The [first certificate](checks/unequal.py)
  tests leading principal minors by this method. For the
  relative entropy comparison in [the interference proof](damping/phase.md),
  see also [Frenkel, v4](https://arxiv.org/abs/2208.12194)
  on data processing by integral formulas.
* [Rebeschini and van Handel](https://arxiv.org/abs/1308.4117)
  give background on Dobrushin comparison. The
  [bank argument](damping/forests.md#certifying-small-influence-around-a-long-cycle)
  includes a direct finite coupling and derives the
  likelihood-ratio estimate it uses.

## First measurements and information left for a reply

* [Plenio, Virmani and Papadopoulos, Theorem 4](https://arxiv.org/pdf/quant-ph/0002075#page=2)
  give a comparison for coherent information by subtracting
  a marginal relative entropy. For the [first measurement](damping/first.md#a-local-marginal-can-be-subtracted)
  we use a regularized comparison that pays for later distillation.
  See [Ogawa and Hayashi](https://arxiv.org/abs/quant-ph/0110125)
  on pinching and [Piani](https://arxiv.org/abs/0904.2705)
  on restricted measurements and relative entropy. Related
  questions include [conditional relative entropy, v1](https://arxiv.org/abs/2611.27769)
  and [extensions with a prescribed marginal, v2](https://arxiv.org/abs/2502.01749).
* [Nussbaum and Szkoła](https://arxiv.org/abs/quant-ph/0607216)
  introduced the spectral distributions used in the
  [overlap calculation](damping/strong.md). For the local
  projection see [Li](https://arxiv.org/pdf/1208.1400#page=9).
  Related finite-blocklength work includes [Tomamichel
  and Hayashi](https://arxiv.org/abs/1208.1478) and
  [Lizarribar-Carrillo, Vazquez-Vilar and Koch, v1](https://arxiv.org/abs/2610.39784).
* [Horodecki, Oppenheim, Sen De and Sen](https://arxiv.org/abs/quant-ph/0405185)
  relate information gathered locally to output entanglement.
  [Polloreno, v1](https://arxiv.org/abs/2611.40660) studies a
  collective advantage with limited forward communication
  on a different state. Our [endpoint inequalities](damping/rotation.md)
  track the difference between information in the receiver
  and loss registers. Measurement of the loss is only a proof
  device. See [Cohen](https://arxiv.org/abs/2310.05362)
  for necessary conditions on approximating instruments and
  [Li, Zhu and Wang, v2](https://arxiv.org/abs/2510.06909) for an
  optimization approach at fixed round number.

## Crossing replies and endpoint information

* [Bennett, Bernstein, Popescu and Schumacher](https://arxiv.org/abs/quant-ph/9511030)
  give the Schmidt projection method of entanglement concentration.
  In [the five-site example](damping/gain.md#what-is-a-crossing)
  the side announcement lets Alice separate the pure-state labels
  using her own register. Our [finite estimate](damping/gain.md#a-sufficient-bank-size)
  applies [Hoeffding's bounded-sum inequality](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf)
  to classical samples from the resulting Schmidt laws. The estimate
  gives a sufficient bank size.
* [Slepian and Wolf](https://web.mit.edu/6.454/www/www_fall_2001/kusuma/slepwolf.pdf)
  supply the classical coding precedent for [binning in the first
  report](damping/ambiguity.md#a-same-order-crossing-repair).
  The argument here accounts for what that public bin can cost
  in remaining entanglement. The recovery is specific to the
  stated measurements and hypotheses.
* [State discrimination with post-measurement information](https://arxiv.org/abs/quant-ph/0608014)
  and [adaptive entanglement-assisted communication](https://arxiv.org/abs/2611.11333)
  study other ways that the order can matter. In [our timing
  comparisons](damping/timing.md) the resource being counted
  is the entanglement left after a conversation. No preshared
  entanglement is available.

## Overlapping tests and preparation

* The [all-strength proof](damping/overlap.md) uses positive
  correlation of decreasing events on independent bits, the
  Harris–Kleitman inequality. See [the statement and background](https://www.math.ucla.edu/~gladkovna/Papers/Induction_hypercube_inequalities.pdf#page=1).
  The short induction, orientation test and counts of connected
  sets are included in the chapter.
* [Ong, Johnson and Kellett, Theorem 3](https://arxiv.org/pdf/1106.1969#page=6)
  give a classical comparison for linear codes over finite
  fields with additive noise. Here the [translation code](damping/hiding.md)
  is inside the two laboratories' local measurements. We
  prove the packing, dual distance and output entropy
  estimates directly. There is no additional noiseless
  communication of a quantum register.
* [Weak measurement and compression](https://arxiv.org/abs/2610.04831)
  address a randomness task. [Superadditivity with limited
  forward communication](https://arxiv.org/abs/2611.40660)
  concerns another distillation setting. In our examples
  classical communication is free. The order, the state
  retained at each outcome and the requirement to separate
  each pair determine the comparison.

## Coding a hidden decision

* [Gündüz, Erkip and Poor, Corollary 4.1](https://arxiv.org/pdf/0805.2995#page=2)
  and [Villard and Piantanida, Corollary 1](https://arxiv.org/pdf/1009.3891#page=5)
  give antecedents for the lossless equivocation expression.
  [Our reduction](damping/coding.md#the-theorem-for-decoded-hints)
  takes the fine receiver hint as the source, Alice's
  occupied pairs as side information, and the losses **and
  Alice's subsequent reply** as the comparison information.
  We constrain no classical communication rate. The order,
  the quantum instrument for a bin and the price of a decoding
  error require separate arguments.
* For the binning and reconstruction steps see also
  [Yassaee, Aref and Gohari, Theorem 1 and Lemma 1](https://arxiv.org/pdf/1203.0730#page=9).
  The short code-selection proof here uses the conditional
  surprise and a collision bound.
* [Li and El Gamal, Proposition 1](https://arxiv.org/pdf/1701.02827#page=9)
  give the same level-set integral, minus mutual information,
  as a lower bound for excess functional information.
  [Their Gray–Wyner paper](https://arxiv.org/pdf/1701.03207#page=4)
  records the separate definition of Wyner common
  information. The [argument for arbitrary groups](damping/levels.md)
  proves a bound for every mixture of conditionally independent
  variables and gives a concave remainder used in allowing
  approximate decisions. We do not claim the integral itself
  as new.

## Prepared pairs, common information and PPT comparison

* [Gács and Körner](https://cs-web.bu.edu/faculty/gacs/papers/commoninf.pdf#page=1)
  introduced the classical common information used here.
  For the graph definition see [Salamatian, Cohen and Médard,
  Section II](https://arxiv.org/pdf/1601.06882#page=2).
  [Polyanskiy and Wu](https://arxiv.org/abs/1508.06025)
  discuss strong data-processing inequalities in information
  theory. Our [component argument](damping/common.md) proves
  its finite-channel estimate and compares the resulting
  decision rule with the actual collective cut choice.
* [Rains, Theorem 3.1](https://arxiv.org/pdf/quant-ph/0008047#page=5)
  formulates distillation fidelity with operations preserving
  positive partial transpose. The [new comparison](damping/transpose.md)
  uses the individual triangles in the transposed state,
  local weights and projection onto count classes of a
  comparison state. It concerns a prepared input whose
  occupied pairs can have any joint law. The unfiltered
  [sector comparison](damping/sector.md) and the
  [original ordered question](damping/coding.md#input-order-and-score)
  have different hypotheses.
* [Devetak and Winter, Theorem 10](https://arxiv.org/pdf/quant-ph/0306078#page=7)
  support the positive coherent information used as credit
  on ambiguous leaves. The [product comparison](damping/resampling.md#a-broader-version-and-its-boundary)
  also explains why a zero value there leaves open more
  elaborate distillation.

## Conditional reports and the new comparisons

The [three-rail reference](https://arxiv.org/html/2410.22295v2#S2.SS2)
is the coefficient to beat in the two [channel calculations](damping/ordered-rate.md).
The [sector upper bound](https://arxiv.org/html/2611.29650v1)
does not determine the optimum with both local messages in
their specified order. The [PPT comparison](damping/transpose.md)
and [after-reply entropy](damping/ordered-rate.md#one-budget)
bound different stages of the experiment.

The [proof for changing sources](damping/changing.md) uses
the common-part graph and conditional information. Compare
[the graph definition](https://arxiv.org/pdf/1601.06882#page=2),
[strong data processing](https://arxiv.org/abs/1508.06025)
and [key agreement with nearly no discussion](https://arxiv.org/abs/1904.11383).
The last study limits public discussion. In our setting
the length of a message is free. Its extra information
given the losses can still matter. We give the path,
entropy and decision arguments directly. The binary rank
count and the affine upper prices for Boolean rules are
derived in the corresponding chapters.

## Testing sharp reports

For the [second draw](damping/experiment.md#two-comparisons-on-the-same-histories)
we use the finite variational bound on relative entropy.
Compare [Mutual Information Bounds via Adjacency Events,
Lemma 1](https://arxiv.org/pdf/1507.06296#page=4).
Testing whether a quadratic is nonnegative on a cone by
subdivision also has precedent. See [Sponsel, Bundfuss and
Dür](https://link.springer.com/article/10.1007/s10898-011-9766-2)
and their reference 11. We give the [actual subdivision](damping/labels.md#reproducing-the-certificate)
and the separate [triangle check](damping/triangle.md#verifying-all-probabilities)
in full. These classical tools have no implication on
their own for the allowed quantum operations.

We rechecked the rate in [equation (3) for three rails](https://arxiv.org/html/2410.22295v2#S2.SS2)
and the earlier sector comparison. The [series calculations](https://arxiv.org/abs/2609.31609)
include a squashing upper bound and a reverse information
lower bound on assisted rates. The restrictions here
depend on the actual measured histories. They leave the
ordinary high-loss optimum open.

## Full site reports

For the [rate comparison](damping/counted.md) we used
the triple-rail rate of [Abdelhadi and collaborators,
equation (3)](https://arxiv.org/html/2410.22295v2#S2.SS2)
and compared [the fixed-excitation upper bound](https://arxiv.org/html/2611.29650v1).
The [extension to phase-covariant channels](https://arxiv.org/html/2612.01368v1)
also concerns upper bounds. [Wilde's feedback potential](https://arxiv.org/abs/2610.04831)
addresses classical communication and randomness.
The operational target and assistance matter in each
comparison.

The [sampling argument](damping/sample.md) compares
two classical observations and explicitly pays the
shortfall in one of the single-letter estimates.
The [joint redraw](damping/redraw.md) uses an exponential
tilt of relative entropy. See the [earlier method
references](#conditional-reports-and-the-new-comparisons)
and [tests on sharp reports](#testing-sharp-reports).
The arguments here give the required inequalities
directly. A renewed search of arXiv and public records
on damping, feedback, two-way capacity and distillation
found no solution to these same ordered comparisons.
This was a bounded search.

## Limits of the search

We looked for adaptive versus parallel protocols, teleportation
simulation, feedback, optimized inputs, amortized gains, state and
channel continuity, small rotations, dilution, weight encodings,
loss sectors and assisted damping rates. We followed primary
papers and relevant journal links, checked the [QIP list](https://qipconference.org/2027/accepted-papers/)
and [ISIT recent results](https://2026.ieee-isit.org/recent-results-session),
and searched public repositories and deposits. The new comparison
adds assisted qubit capacity, exponential converses, mixed-to-pure
conversion, separable and PPT distillation, and LOCC approximation. We also checked unequal filters,
conditional entropy bounds, interaction, local order tests,
first measurements, coherent groupings, crossing partitions,
post-measurement information, adaptive collective distillation,
overlapping weak measurements, secure source coding, common
information, coding with side information, joint decision rules,
parallel swap outcomes and the product-test acceptance curve.
Indexes, especially
for new work, need not be complete. Public code searches were noisy.
Private work, inaccessible versions and developments after this
date remain outside the check. Please identify a close antecedent
by a version and a theorem or protocol that can be compared directly.
