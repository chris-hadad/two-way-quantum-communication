// Regenerate reading.html locally. There is no runtime JavaScript in the note.
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const md = require('markdown-it')({ html: false, linkify: false });
const root = path.resolve(__dirname, '..');
const chapters = [
  // Begin here
  ['intro', 'start.md', 'What can a reply change?'],
  // Channel capacity and joint simulation
  ['guide', 'proof/README.md', 'The capacity proof in five steps'],
  ['clock', 'proof/finite.md', 'The finite clock'],
  ['conversion', 'proof/conversion.md', 'From calls to probes'],
  ['limit', 'proof/limit.md', 'An alternative limit proof'],
  ['joint-simulation', 'proof/joint-simulation.md', 'The price of the whole joint state'],
  ['reconstruction', 'proof/reconstruction.md', 'Checks of the reasoning'],
  ['inputs', 'proof/originals.md', 'The qutrit inputs'],
  ['experiment', 'proof/experiment.md', 'A failed cutoff'],
  ['rotations', 'proof/tangent.md', 'Four rotations'],
  ['families', 'proof/cost-input.md', 'Two cost questions'],
  ['stock', 'proof/cost.md', 'Cost at fixed accuracy'],
  ['leading', 'proof/coefficient.md', 'Cost at vanishing error'],
  // Papers and citations
  ['preprint', 'paper/README.md', 'Papers, citations and the one-bit article'],
  ['record', 'paper/record.md', 'Extended proof record'],
  ['matching-paper', 'paper/matching.md', 'Matching marginals and ordered distillation'],
  ['qubit-paper', 'paper/qubit-instruments.md', 'Qubit instruments and classical readout'],
  // Damping rates and assisted operations
  ['damping', 'damping/README.md', 'Amplitude damping and the high-loss limit'],
  ['half-survival', 'damping/half-survival.md', 'Comparing protocols at half survival'],
  ['cuts', 'damping/partitions.md', 'What the cuts can achieve'],
  ['parity', 'damping/parity.md', 'Keeping two counts coherent'],
  ['vacuum', 'damping/vacuum.md', 'The high-loss obstruction'],
  ['complementary', 'damping/complementary.md', 'Two approaches to damping probes'],
  ['sector', 'damping/sector.md', 'What separable operations can achieve'],
  ['exponent', 'damping/exponent.md', 'The strong converse and its exponent'],
  ['strip', 'damping/strip.md', 'A direct interpolation and high rates'],
  ['separation', 'damping/finite.md', 'A Bell pair that separates the models'],
  ['interval', 'damping/interval.md', 'Four codes through half survival'],
  // Which first report to use
  ['measured', 'damping/experiment.md', 'What survives the two measurements?'],
  ['first-tests', 'damping/first-tests.md', 'What can Bob learn?'],
  ['reports-guide', 'damping/reports.md', 'Preparations and first reports'],
  ['counted', 'damping/counted.md', 'From a cut to a channel rate'],
  ['prepared', 'damping/prepared.md', 'What the prepared flags earn per use'],
  ['rates', 'damping/rates.md', 'From the transcript to a rate'],
  ['timing', 'damping/timing.md', 'The value of waiting for a message'],
  ['ambiguity', 'damping/ambiguity.md', 'Allowing an ambiguous reply'],
  // Mixtures of two crossing designs
  ['mixed-inputs', 'damping/mixed-inputs.md', 'All mixtures of two designs and the last case'],
  ['mixed-prices', 'damping/mixed-prices.md', 'Choosing prices for a whole answer'],
  ['mixed-rows', 'damping/mixed-rows.md', 'Testing every possible row'],
  ['mixed-weights', 'damping/mixed-weights.md', 'Changing all 60 weights'],
  ['mixed-equality', 'damping/mixed-equality.md', 'Equality and the return to physical sites'],
  ['disjoint-inputs', 'damping/disjoint-inputs.md', 'A common cut or disjoint sides'],
  ['disjoint-charges', 'damping/disjoint-charges.md', 'Dividing the cost of the shared word'],
  ['disjoint-rows', 'damping/disjoint-rows.md', 'Proving the bounds with moving charges'],
  ['two-crossings', 'damping/two-crossings.md', 'A free choice of 63 weights'],
  ['row-certificate', 'damping/row-certificate.md', 'An entropy bound on every row'],
  ['three-choices', 'damping/three-choices.md', 'Three answers with a changing input'],
  ['bit-price', 'damping/bit-price.md', 'What every bit loses'],
  ['three-trial', 'damping/three-trial.md', 'Erasing the reported answer'],
  // Two blocks and noisy reports
  ['two-saved', 'damping/two-saved.md', 'Every deterministic report on two blocks'],
  ['two-noisy', 'damping/two-noisy.md', 'A noisy report of a binary property'],
  ['ternary', 'damping/ternary.md', 'One bit with three possible probabilities'],
  ['ternary-intervals', 'damping/ternary-intervals.md', 'Covering the whole interval'],
  ['ternary-forecasts', 'damping/ternary-forecasts.md', 'Forecasts on the original rows'],
  ['ternary-endpoints', 'damping/ternary-endpoints.md', 'When an endpoint can tie'],
  ['ternary-checks', 'damping/ternary-checks.md', 'Counting and checking the grids'],
  ['quadrant-table', 'damping/quadrant-table.md', 'Four arbitrary distributions on two saved blocks'],
  ['quadrant-prices', 'damping/quadrant-prices.md', 'Why the adjustments cancel'],
  ['quadrant-small', 'damping/quadrant-small.md', 'Forecasts when some probabilities are small'],
  ['quadrant-singleton', 'damping/quadrant-singleton.md', 'Forecasts for a rare singleton color'],
  ['quadrant-checks', 'damping/quadrant-checks.md', 'Covering all four likelihoods'],
  ['moving-support', 'damping/moving-support.md', 'When the best preparation has to change'],
  ['optimizing-input', 'damping/optimizing-input.md', 'Pricing a change in the preparation'],
  ['extracting-a-bit', 'damping/extracting-a-bit.md', 'Extracting a useful bit from any number of answers'],
  ['column-scales', 'damping/column-scales.md', 'How many first answers are necessary?'],
  ['weak-inputs', 'damping/weak-inputs.md', 'The two-block comparison at small bias'],
  // Seven and eight saved blocks
  ['noisy-seven', 'damping/noisy-seven.md', 'Seven blocks, any finite report'],
  ['noisy-lines', 'damping/noisy-lines.md', 'Charging a word on all seven lines'],
  ['eight-tests', 'damping/eight-tests.md', 'What the first report must leave at eight blocks'],
  ['eight-prefixes', 'damping/eight-prefixes.md', 'A bound using earlier positions'],
  ['eight-swap', 'damping/eight-swap.md', 'Exchanging two survivors'],
  ['eight-signal', 'damping/eight-signal.md', 'A signal on one or two positions'],
  ['eight-boxes', 'damping/eight-boxes.md', 'One pair law for every orientation'],
  ['hidden-parity', 'damping/hidden-parity.md', 'A hidden parity and missing survivors'],
  ['parity-measurement', 'damping/parity-measurement.md', 'Two bounds from one measurement'],
  ['parity-prices', 'damping/parity-prices.md', 'One choice of marks for 256 orientations'],
  ['parity-variance', 'damping/parity-variance.md', 'Averaging the cuts before squaring'],
  ['parity-checks', 'damping/parity-checks.md', 'The signed sum and the shortfall'],
  ['word-lists', 'damping/word-lists.md', 'How long a list must the answer leave?'],
  ['detector-noise', 'damping/detector-noise.md', 'Uniform replacements before reporting'],
  // One bit and linear reports
  ['density', 'damping/density.md', 'The price of a full linear report'],
  ['line-price', 'damping/line-price.md', 'A five-cycle at the critical density'],
  ['threshold', 'damping/threshold.md', 'A deterministic bit beats silence'],
  ['sign-words', 'damping/sign-words.md', 'A shorter bit from sign words'],
  ['one-bit', 'damping/one-bit.md', 'What one bit cannot do at high loss'],
  ['mask-prices', 'damping/mask-prices.md', 'The cost of two possible replies'],
  ['quartic', 'damping/quartic.md', 'A fully noisy bit with quartic odds'],
  ['quartic-check', 'damping/quartic-check.md', 'Checking the two quartic reports'],
  ['fixed-maps', 'damping/fixed-maps.md', 'Fixing both decisions'],
  ['bank-bit', 'damping/bank-bit.md', 'A noisy bit on four million flags'],
  ['bank-steps', 'damping/bank-steps.md', 'Checking the random walk'],
  ['bank-cycle', 'damping/bank-cycle.md', 'A second calculation on two cyclic groups'],
  ['predicates', 'damping/predicates.md', 'Can a noisy Boolean rule beat three rails?'],
  ['majority', 'damping/majority.md', 'One bit about three types'],
  ['syndromes', 'damping/syndromes.md', 'Exact parity reports on any number of flags'],
  // Three and four answers
  ['three-reports', 'damping/three-reports.md', 'Three answers at every length'],
  ['three-words', 'damping/three-words.md', 'Three missed words'],
  ['flag-counts', 'damping/flag-counts.md', 'Counting orientations at four, five and six'],
  ['opposite-chains', 'damping/opposite-chains.md', 'Two opposite orders'],
  ['long-flags', 'damping/long-flags.md', 'Five cosine comparisons'],
  ['biased-cycle', 'damping/biased-cycle.md', 'When a bit stops being enough'],
  ['grid-rows', 'damping/grid-rows.md', 'A grid with one word missing'],
  ['permutations', 'damping/permutations.md', 'What a third answer buys'],
  ['answer-rate', 'damping/answer-rate.md', 'A quarter bit per triple'],
  ['three-answers', 'damping/three-answers.md', 'How many answers can reach three rails?'],
  ['twenty', 'damping/twenty.md', 'Why changing the cosine sum is insufficient'],
  ['reversals', 'damping/reversals.md', 'Four answers at every length'],
  ['four-answers', 'damping/four-answers.md', 'What four answers can buy'],
  ['error-directions', 'damping/error-directions.md', 'A fourth answer from one error'],
  ['error-controls', 'damping/error-controls.md', 'Erased labels and a missing survivor'],
  // Proving the four-answer bound
  ['line-simplex', 'damping/line-simplex.md', 'Five blocks and any finite report'],
  ['shared-edges', 'damping/shared-edges.md', 'Different orders on the same state'],
  ['partial-words', 'damping/partial-words.md', 'Predicting an answer on some words'],
  ['large-boxes', 'damping/large-boxes.md', 'When the surviving names are almost uniform'],
  ['common-means', 'damping/common-means.md', 'Why matching the means is insufficient'],
  ['competing', 'damping/competing-answers.md', 'Four answers share one word'],
  ['hidden-shift', 'damping/hidden-shift.md', 'When a larger Schmidt rank pays less'],
  ['backward-prices', 'damping/backward-prices.md', 'What a backward walk forgets'],
  ['six-projections', 'damping/six-projections.md', 'Six projections on seven flags'],
  ['five-letter', 'damping/five-letter.md', 'Five flags with overlapping answers'],
  ['four-axis', 'damping/four-axis.md', 'Four flags and the order of measurement'],
  ['four-local', 'damping/four-local.md', 'The price on a local tree'],
  ['four-columns', 'damping/four-columns.md', 'One posterior and a hidden transcript'],
  ['split-limits', 'damping/split-limits.md', 'Why testing every split stops working'],
  ['line-prices', 'damping/line-prices.md', 'Four answers on a line of five letters'],
  ['dominant', 'damping/dominant.md', 'Any number of dominant answers'],
  ['signed-tail', 'damping/signed-tail.md', 'Four answers from 34 flags onward'],
  ['suffix-prices', 'damping/suffix-prices.md', 'Six pairs determine the next 27 prices'],
  ['first-information', 'damping/first-information.md', 'How much an answer must reveal'],
  ['orientation-cube', 'damping/orientation-cube.md', 'One cube of orientations'],
  ['rounded-masks', 'damping/rounded-masks.md', 'Rounding biased predictions'],
  ['dependent-block', 'damping/dependent-block.md', 'A block of dependent sites'],
  // Report size and matching marginals
  ['same-marginals', 'damping/same-marginals.md', 'The same small quantum states can give different yields'],
  ['matched-small', 'damping/matched-small.md', 'How to upper-bound every conversation on one input'],
  ['matched-long', 'damping/matched-long.md', 'Matching eleven percent of the blocks'],
  ['how-many', 'damping/how-many.md', 'How many answers can help?'],
  ['simplex', 'damping/simplex.md', 'Why a triple sets the answer count'],
  ['one-preparation', 'damping/one-preparation.md', 'One preparation for the whole report'],
  ['shortening', 'damping/shortening.md', 'Shortening a given measurement'],
  ['rms', 'damping/rms.md', 'A test using two moments'],
  ['report-cost', 'damping/report-cost.md', 'The cost of a usable report'],
  ['report-limits', 'damping/report-limits.md', 'Two limits that disagree'],
  ['rare-columns', 'damping/rare-columns.md', 'A gain at vanishing diameter'],
  ['additive-reports', 'damping/additive-reports.md', 'A bit with a different bias on every word'],
  ['additive-boxes', 'damping/additive-boxes.md', 'An entropy bound on the whole box'],
  ['additive-grid', 'damping/additive-grid.md', 'The remaining two-by-three box'],
  ['additive-ties', 'damping/additive-ties.md', 'Which reports can tie silence?'],
  // Weak measurements and overlapping signals
  ['gain', 'damping/gain.md', 'When three successes beat independent processing'],
  ['variation', 'damping/variation.md', 'The only positive quadratic direction'],
  ['binary', 'damping/binary.md', 'The full range of the signed test'],
  ['sharing', 'damping/sharing.md', 'Four triples on six survivors'],
  ['sums', 'damping/sums.md', 'One sum of overlapping triples'],
  ['growth', 'damping/growth.md', 'A gain on connected groups'],
  ['overlap', 'damping/overlap.md', 'Two tests per signal at any strength'],
  ['flat', 'damping/flat.md', 'What exact uniformity rules out'],
  ['radius', 'damping/radius.md', 'How weak is sufficiently weak?'],
  ['hiding', 'damping/hiding.md', 'Delaying the cost of preparation'],
  ['weak-simulation', 'damping/weak-simulation.md', 'Simulating the weak three-block measurement'],
  ['response', 'damping/response.md', 'When a little information costs entanglement'],
  ['finite-response', 'damping/finite-response.md', 'How large is the weak neighborhood?'],
  ['weak-length', 'damping/weak-length.md', 'Why three is the optimal length'],
  ['latin', 'damping/latin.md', 'A Latin square for the sharp weak gain'],
  ['three-marks', 'damping/three-marks.md', 'Three sharp contrasts on the five names'],
  ['sixteen', 'damping/sixteen.md', 'Why the hidden settings cost entanglement'],
  ['marked-gain', 'damping/marked-gain.md', 'When every site name matters'],
  ['auxiliary-mass', 'damping/auxiliary-mass.md', 'How much mass must leave the main cut?'],
  ['marked-pairs', 'damping/marked-pairs.md', 'When rare marked pairs remove the gain'],
  ['weak-lines', 'damping/weak-lines.md', 'Reoptimizing the replies on two full intervals'],
  ['merged-labels', 'damping/merged-labels.md', 'A strict cost for tying two labels'],
  ['weak-timing', 'damping/weak-timing.md', 'The optimal weak replies at one percent'],
  ['witnesses', 'damping/witnesses.md', 'What Alice gains by waiting'],
  // Hidden decisions and new survivors
  ['coding', 'damping/coding.md', 'How a public bin preserves entanglement'],
  ['levels', 'damping/levels.md', 'The cost of a hidden decision'],
  ['decisions', 'damping/decisions.md', 'When Alice chooses in order'],
  ['separate', 'damping/separate.md', 'One bit and three independent flags'],
  ['posterior', 'damping/posterior.md', 'A bound for joint decisions'],
  ['mixture', 'damping/mixture.md', 'The price of a common loss law'],
  ['fresh', 'damping/fresh.md', 'Arbitrary reports on uniform pairs'],
  ['answer', 'damping/answer.md', 'One bit known at the losses'],
  ['common', 'damping/common.md', 'The optimum at vanishing information cost'],
  ['resampling', 'damping/resampling.md', 'Drawing another possible survivor'],
  ['cycles', 'damping/cycles.md', 'Testing a word of cycle bits'],
  ['transpose', 'damping/transpose.md', 'A bound before measuring'],
  ['missing', 'damping/missing.md', 'A comparison on the missing edge'],
  ['bias', 'damping/bias.md', 'How strongly must the report favor one endpoint?'],
  ['changing', 'damping/changing.md', 'When the preparation changes'],
  ['obstacles', 'damping/limits.md', 'Why the strongest estimates can fail'],
  ['conversation', 'damping/ordered-rate.md', 'The yield of the whole conversation'],
  // All five names and sharp reports
  ['exception', 'damping/sign.md', 'One indispensable reply out of 3,375'],
  ['unique', 'damping/unique.md', 'Proof of support and uniqueness'],
  ['sharp', 'damping/sharp.md', 'When Alice nearly knows the orientations'],
  ['labels', 'damping/labels.md', 'Why one binary label cannot suffice'],
  ['products', 'damping/products.md', 'Comparing products without revealing them'],
  ['triangle', 'damping/triangle.md', 'A preparation that defeats every first report'],
  ['five-names', 'damping/five-names.md', 'Five names and a single cut'],
  ['sample', 'damping/sample.md', 'How the first message pays for a random prefix'],
  ['redraw', 'damping/redraw.md', 'Pricing another possible history'],
  ['new-edges', 'damping/new-edges.md', 'Dependence and changes of support'],
  ['site-gap', 'damping/site-gap.md', 'A positive gap on unknown input graphs'],
  ['side-odds', 'damping/side-odds.md', 'Predicting a side without the current pair'],
  ['power-mean', 'damping/power-mean.md', 'The continuous scalar estimate'],
  ['combined', 'damping/combined.md', 'Waiting helps until the input is free'],
  ['single-cut', 'damping/single-cut.md', 'One cut is forced at the optimum'],
  ['hidden-sign', 'damping/hidden-sign.md', 'Reading the component tests'],
  // Balanced preparations and all ten edges
  ['balanced', 'damping/balanced.md', 'All balanced five-site designs'],
  ['pentagons', 'damping/pentagons.md', 'Twelve cycles and ten other vertices'],
  ['companion', 'damping/companion.md', 'Charging the new companion'],
  ['joint-cost', 'damping/joint-cost.md', 'Predicting on both ends of a pair'],
  ['split-forecast', 'damping/split-forecast.md', 'Paying for a split prediction'],
  ['ball-test', 'damping/ball-test.md', 'Checking the whole positive cone'],
  ['local-costs', 'damping/local-costs.md', 'Verifying each directed price'],
  ['light', 'damping/light.md', 'The estimate near a missing edge'],
  ['ten-edges', 'damping/ten-edges.md', 'Every pair can occur'],
  ['selection', 'damping/selection.md', 'Two forecasts on a random selection'],
  ['other-side', 'damping/other-side.md', 'The same loss on two possible histories'],
  ['ten-check', 'damping/ten-check.md', 'How to check every likelihood'],
  ['projection', 'damping/projection.md', 'Projecting a survivor onto a fresh pair'],
  ['variable', 'damping/variable.md', 'What changes when the pairs are dependent?'],
  ['join', 'damping/join.md', 'Joining two bounds on one report'],
  // Two rare successes
  ['decoding-guide', 'damping/decoding.md', 'High loss and decoding'],
  ['paired', 'damping/pool.md', 'Two rare successes, one joint test'],
  ['information', 'damping/information.md', 'How much information is left?'],
  ['soft', 'damping/soft.md', 'One receiver message'],
  ['stream', 'damping/stream.md', 'Groups chosen by feedback'],
  ['palette', 'damping/palette.md', 'The cost of an ambiguous color'],
  ['continuation', 'damping/continuation.md', 'After nine or more colors'],
  ['halves', 'damping/halves.md', 'A second measurement on the same pair'],
  ['ordered', 'damping/ordered.md', 'Any number of local decisions'],
  ['steering', 'damping/steering.md', 'How a long part can hide a shortfall'],
  ['filling', 'damping/filling.md', 'What the filling rule costs'],
  ['unequal', 'damping/unequal.md', 'Unequal weights in every round'],
  ['hits', 'damping/hits.md', 'A random subset at each loss'],
  ['stationary', 'damping/stationary.md', 'An alternative certificate'],
  ['forests', 'damping/forests.md', 'When two groupings have no cycle'],
  ['phase', 'damping/phase.md', 'What changes with coherent effects?'],
  ['merge', 'damping/merge.md', 'A coherent list and its order tests'],
  ['cancellation', 'damping/cancellation.md', 'The price of canceling a merge'],
  // Rank and coherent decoding
  ['first', 'damping/first.md', 'The cost of measuring first'],
  ['curvature', 'damping/curvature.md', 'Another way to pay for rank seven'],
  ['strong', 'damping/strong.md', 'Exponential decay with public histories'],
  ['stopping', 'damping/stopping.md', 'A test at a stopping point'],
  ['classes', 'damping/classes.md', 'How many rectangles can a decoder keep separate?'],
  ['groups', 'damping/groups.md', 'The four-class boundary'],
  ['exchange', 'damping/exchange.md', 'Both signs of a coherent correction'],
  ['basis', 'damping/basis.md', 'Changing basis at a lost site'],
  ['acyclic', 'damping/acyclic.md', 'Balanced modes on acyclic groups'],
  ['line', 'damping/line.md', 'The integer estimate, including the first interval'],
  ['pairs', 'damping/pairs.md', 'Arbitrary two-site blocks'],
  ['rival', 'damping/rival.md', 'A signed swap and its diagonal control'],
  // Three survivors and one return message
  ['guesses', 'damping/guesses.md', 'Three survivors and a guess'],
  ['triple', 'damping/triple.md', 'An ordered bound on three successes'],
  ['table', 'damping/table.md', 'A four by sixteen entropy certificate'],
  ['senders', 'damping/senders.md', 'Choosing the hashing sender'],
  ['coherent', 'damping/coherent.md', 'Why one correction cannot work'],
  ['double', 'damping/double.md', 'The effect of a double occupation'],
  ['affine', 'damping/affine.md', 'A parity protocol at every length'],
  ['crossing', 'damping/crossing.md', 'An obstruction from the first support alone'],
  ['length', 'damping/length.md', 'One receiver intervention at every length'],
  ['rotation', 'damping/rotation.md', 'Measurements without a common eigenbasis'],
  ['continuous', 'damping/continuous.md', 'A test for arbitrary receiver effects'],
  ['prefix', 'damping/prefix.md', 'A sharp measurement and a return to Bob'],
  // After a public bit
  ['comparison', 'damping/comparison.md', 'A bound using the lost sites'],
  ['tight', 'damping/tight.md', 'An exact diagonal rate'],
  ['ppt', 'damping/ppt.md', 'A higher rate with PPT operations'],
  ['signs', 'damping/signs.md', 'Why impossible inputs matter'],
  ['preserving', 'damping/preserving.md', 'A global non-entangling decoder'],
  ['direction', 'damping/direction.md', 'Why the direction of communication matters'],
  ['local', 'damping/local.md', 'A local decoder with a useful negative sign'],
  ['rows', 'damping/rows.md', 'A limitation of sharp row divisions'],
  ['ranks', 'damping/ranks.md', 'The optimal overlap with orthogonal columns'],
  ['seven', 'damping/seven.md', 'A separation on every finite bank'],
  ['coherence', 'damping/coherence.md', 'Which columns can merge?'],
  ['sharpness', 'damping/sharpness.md', 'Sharp rates with controlled overlap'],
  ['weighted', 'damping/weighted.md', 'A communication cost before compression'],
  ['readout', 'damping/readout.md', 'The price of learning where losses occurred'],
  ['linear', 'damping/linear.md', 'Linear checks and a weight enumerator'],
  ['nonlinear', 'damping/nonlinear.md', 'One-way messages on the orientations'],
  ['adaptive', 'damping/adaptive.md', 'A gain from adapting the checks'],
  ['packing', 'damping/packing.md', 'Product codes for coherent alternatives'],
  // Qubit instruments
  ['instruments', 'instruments/README.md', 'The simulation question'],
  ['shared-choice', 'instruments/shared-choice.md', 'A qubit instrument and a missing shared choice'],
  ['sharp-bounds', 'instruments/sharp-bounds.md', 'How far can the rank test be from simulation?'],
  ['equality', 'instruments/equality.md', 'The equality cases'],
  ['white-noise', 'instruments/white-noise.md', 'A tetrahedron under white noise'],
  ['pauli', 'instruments/pauli.md', 'Why the unsharp Pauli thresholds survive'],
  // Reproduction and research record
  ['questions', 'README.md', 'Project overview'],
  ['results', 'results.md', 'Results on feedback and distillation'],
  ['challenges', 'questions.md', 'Questions for readers'],
  ['checks', 'checks/README.md', 'Reproduction'],
  ['references', 'REFERENCES.md', 'Prior work'],
  ['contributions', 'AI-ASSISTANCE.md', 'Human and AI contributions'],
  ['provenance', 'PROVENANCE.md', 'Evidence and corrections'],
  ['chapters', 'contents.md', 'All chapters by subject'],
];
// Each topic starts at its first chapter. Keep both reading paths in this order.
const topics = [
  ['intro', 'Begin here', 'See why input choice matters before following the general proof.'],
  ['guide', 'Channel capacity and joint simulation', 'The five-step proof, the cost of the conversion and checks of the whole output.'],
  ['preprint', 'Papers and citations', 'Choose a paper, find its source and identify the exact edition.'],
  ['damping', 'Damping rates and assisted operations', 'Separate fixed survival, the leading coefficient and stronger classes of operations.'],
  ['measured', 'Which first report to use', 'The physical rules, rate conversions and the role of the preparation.'],
  ['mixed-inputs', 'Mixtures of two crossing designs', 'Prepare two five-site flags and let Bob speak before Alice chooses her cuts.'],
  ['two-saved', 'Two blocks and noisy reports', 'Change the input, the allowed likelihoods or the number of answers.'],
  ['noisy-seven', 'Seven and eight saved blocks', 'Where a leading tie first remains open and what can rule it out.'],
  ['density', 'One bit and linear reports', 'A bit can beat optimized silence while still missing the three-rail slope.'],
  ['three-reports', 'Three and four answers', 'Limits on short alphabets, including long banks of flags.'],
  ['line-simplex', 'Proving the four-answer bound', 'Overlapping supports, order, and simultaneous prices at different lengths.'],
  ['same-marginals', 'Report size and matching marginals', 'Examples where small observations fail and more answers matter.'],
  ['gain', 'Weak measurements and overlapping signals', 'How much entanglement can survive learning a small amount?'],
  ['coding', 'Hidden decisions and new survivors', 'Predicting a reply, hiding a cost and drawing a second survivor at the same loss.'],
  ['exception', 'All five names and sharp reports', 'The geometry of site names and how it limits the separation of endpoints.'],
  ['balanced', 'Balanced preparations and all ten edges', 'Changing the distribution of occupied pairs at each position.'],
  ['decoding-guide', 'Two rare successes', 'High-loss decoding, a second measurement and interference between alternatives.'],
  ['first', 'Rank and coherent decoding', 'What the first measurement does to the remaining state.'],
  ['guesses', 'Three survivors and one return message', 'Who measures first, who sends and which histories stay coherent.'],
  ['comparison', 'After a public bit', 'Compare local and larger operation classes, including the finite-bank rank tests.'],
  ['instruments', 'Qubit instruments', 'Does simulation of each classical readout suffice to return a quantum state?'],
  ['questions', 'Reproduction and research record', 'Check a result, follow prior work and identify contributions or changes.'],
];
const ids = new Map(chapters.map(([id, file]) => [file, id]));
const contents = new Set(['top', 'contents']);
const destinations = new Set();
const programs = new Map();
const numbers = [];
const dampingNumbers = new Map(Object.entries({
  'three-choices': 1, 'extracting-a-bit': 1, 'optimizing-input': 2, 'two-noisy': 2, 'weak-inputs': 2, 'word-lists': 3, 'weak-simulation': 4,
  simplex: 3, 'one-preparation': 4, rms: 3, 'report-cost': 2, 'report-limits': 2,
  'four-columns': 2, 'biased-cycle': 3, 'long-flags': 1, permutations: 3, 'answer-rate': 1, 'three-answers': 4,
  'mask-prices': 3,
  'five-letter': 6, 'ten-edges': 5, 'variable': 3, 'join': 3, 'response': 3, 'marked-pairs': 3,
  'pentagons': 2, 'companion': 2, 'joint-cost': 2, 'split-forecast': 2,
  coding: 3, levels: 3, decisions: 3, posterior: 5, mixture: 4, fresh: 4,
  variation: 2, sums: 6, growth: 6, overlap: 4, flat: 3, hiding: 1,
  first: 8, curvature: 3, strong: 6, stopping: 2, classes: 2, groups: 3, basis: 1, acyclic: 4, line: 4, pairs: 3,
  rival: 3, triple: 3, table: 4, double: 6, affine: 1, crossing: 2, length: 6, rotation: 5, continuous: 2, prefix: 7,
  vacuum: 6, exponent: 6, strip: 1, finite: 2, information: 1, soft: 8,
  stream: 1, palette: 3, continuation: 3,
  steering: 1, filling: 9, unequal: 7, hits: 7, forests: 11, phase: 3, merge: 1,
  ordered: 6, comparison: 3, tight: 3, ppt: 4, signs: 1,
  direction: 1, interval: 2, rows: 1, ranks: 1, seven: 7, coherence: 2, sharpness: 1, weighted: 5, readout: 6, nonlinear: 2, packing: 3,
}).map(([name, count]) => ['damping/' + name + '.md', {count, seen: []}]));
const counts = { inline: 0, display: 0 };
const escape = md.utils.escapeHtml;

const slug = s => s.toLowerCase().replace(/[^\p{L}\p{N}_ -]/gu, '').replaceAll(' ', '-');

const topicFor = new Map();
function chapterIndex() {
  const lines = [
    '# All chapters by subject', '',
    '[Project overview](README.md) · [Plain-language introduction](start.md) · [Papers and citations](paper/README.md#papers-and-citations) · [Checks](checks/README.md) · [Questions](questions.md)', '',
    'Jump to a subject or search this page for a term. Each subject starts with a suggested entry point. The links open the individual chapters.', '',
  ];
  for (const [, name] of topics) lines.push('* [' + name + '](#' + slug(name) + ')');
  let topic = -1;
  for (const [id, file, name] of chapters) {
    if (id === topics[topic+1]?.[0]) {
      const [, title, intro] = topics[++topic];
      lines.push('', '## ' + title, '', intro, '');
    }
    if (topic < 0) throw Error('The first chapter must start a subject.');
    topicFor.set(id, topics[topic][1]);
    if (id !== 'chapters') lines.push('* [' + name + '](' + file + ')');
  }
  if (topic !== topics.length-1 || ids.size !== chapters.length || topicFor.size !== ids.size) {
    throw Error('Repeated chapter or missing subject.');
  }
  lines.push('', '[Back to the subjects](#all-chapters-by-subject)', '');
  return lines.join('\n');
}
const indexText = chapterIndex();
if (process.argv.length === 3 && process.argv[2] === '--index') {
  process.stdout.write(indexText);
  return;
}
if (process.argv.length !== 2) throw Error('Only --index is supported.');
if (fs.readFileSync(path.join(root, 'contents.md'), 'utf8') !== indexText) {
  throw Error('Regenerate contents.md first with node tools/reading.cjs --index');
}

function declare(id) {
  if (contents.has(id)) throw Error('Repeated id ' + id);
  contents.add(id);
  return id;
}

function convert(tex, display, env) {
  // These forms compile locally but lost notation or layout on GitHub.
  function reject(reason) {
    throw Error(env.file + '\n' + reason + '\n' + tex);
  }
  if (/\\operatorname\b/.test(tex)) reject('Use an upright operator with \\mathop and \\mathrm.');
  if (display && /<[A-Za-z]/.test(tex)) reject('Space the < relation.');
  if (display && /\\\\[ \t]*\r?\n\s*\\hline\b/.test(tex)) reject('Keep \\hline on the same line as the row break.');
  if (/\\tag\b/.test(tex)) reject('Use \\quad\\text{(n)} at the end of the display.');
  if (/\\(?:mathcal|mathsf|mathbb)\b/.test(tex)) reject('Use explicit mathematical Unicode letters.');
  // Keep the same number beside the formula in the offline layout.
  const tag = display && tex.match(/\\quad\\text\{\((\d+)\)\}\s*$/);
  if (tag && env.file.startsWith('proof/')) numbers.push(tag[1]);
  if (tag && env.file.startsWith('damping/')) dampingNumbers.get(env.file).seen.push(tag[1]);
  const raw = (tag ? tex.slice(0, tag.index) : tex).trim();
  let mml = env.mj.tex2mml(raw, { display });
  if (/<merror|data-mjx-error|<mlabeledtr|<annotation/.test(mml)) {
    throw Error(env.file + '\n' + raw + '\n' + mml);
  }
  mml = mml.replace(/ data-[\w-]+="[^"]*"/g, '').replace(/>\s*\n\s*</g, '><');
  counts[display ? 'display' : 'inline']++;
  if (!display) return '<span class="inline">' + mml + '</span>';
  const label = tag ? '<span class="tag">(' + escape(tag[1]) + ')</span>' : '';
  return '<div class="equation"><div class="scroll" tabindex="0">' + mml + '</div>' + label + '</div>\n';
}

md.inline.ruler.before('backticks', 'inline_math', (state, silent) => {
  if (!state.src.startsWith('$\x60', state.pos)) return false;
  const start = state.pos + 2;
  const end = state.src.indexOf('\x60$', start);
  if (end < 0 || end + 2 > state.posMax) return false;
  if (!silent) state.push('inline_math', 'math', 0).content = state.src.slice(start, end);
  state.pos = end + 2;
  return true;
});
md.renderer.rules.inline_math = (tokens, idx, opts, env) => convert(tokens[idx].content, false, env);
const indented = md.renderer.rules.code_block;
md.renderer.rules.code_block = (...args) => indented(...args).replace('<pre>', '<pre tabindex="0">');
const code = md.renderer.rules.fence;
md.renderer.rules.fence = (tokens, idx, opts, env, self) =>
  tokens[idx].info.trim() === 'math' ? convert(tokens[idx].content, true, env)
    : code(tokens, idx, opts, env, self).replace('<pre>', '<pre tabindex="0">');
md.renderer.rules.table_open = () => '<div class="scroll table" tabindex="0"><table>\n';
md.renderer.rules.table_close = () => '</table></div>\n';
// Retain old inbound fragments when a section moves into a subject guide.
// Recognize only an empty, literal name anchor. Other HTML stays escaped.
md.inline.ruler.before('text', 'legacy_name', (state, silent) => {
  if (state.src[state.pos] !== '<' || !['README.md', 'damping/README.md'].includes(state.env.file)) return false;
  const match = state.src.slice(state.pos, state.posMax).match(/^<a name="([a-z0-9-]+)"><\/a>/);
  if (!match) return false;
  if (!silent) state.push('legacy_name', '', 0).content = match[1];
  state.pos += match[0].length;
  return true;
});
md.renderer.rules.legacy_name = (tokens, idx, opts, env) =>
  '<span class="alias" id="' + declare(env.key + '-' + tokens[idx].content) + '"></span>';
md.renderer.rules.heading_open = (tokens, idx, opts, env) => {
  const text = tokens[idx+1].content;
  const id = declare(env.key + '-' + slug(text));
  const level = Math.min(6, 1 + Number(tokens[idx].tag[1]));
  return '<h' + level + ' id="' + escape(id) + '">';
};
md.renderer.rules.heading_close = (tokens, idx, opts, env) => {
  const level = Math.min(6, 1 + Number(tokens[idx].tag[1]));
  const up = level === 3 ? ' <a class="return" href="#' + env.key + '">Chapter ↑</a>' : '';
  return up + '</h' + level + '>\n';
};
md.renderer.rules.link_open = (tokens, idx, opts, env, self) => {
  const token = tokens[idx];
  // GitHub can merge math inside a link with the following expression.
  // Plain dollar delimiters stay in text, sometimes split by emphasis.
  let dollars = 0;
  for (let i = idx + 1; i < tokens.length && tokens[i].type !== 'link_close'; i++) {
    const part = tokens[i];
    if (part.type === 'text') dollars += (part.content.match(/\$/g) || []).length;
    if (part.type === 'inline_math' || dollars >= 2) {
      throw Error(env.file + '\nMove inline math outside the link label.');
    }
  }
  const href = token.attrGet('href');
  if (!href.startsWith('https://')) {
    const [rel, frag] = href.split('#');
    const file = rel ? path.posix.join(path.posix.dirname(env.file), rel) : env.file;
    if (path.posix.isAbsolute(file) || file.startsWith('../') ||
        (file !== 'reading.html' && !fs.statSync(path.join(root, file)).isFile())) throw Error('Missing ' + file);
    if (env.file === 'README.md' && href === 'reading.html') {
      token.attrSet('href', 'https://github.com/chris-hadad/two-way-quantum-communication/blob/main/reading.html');
    } else if (ids.has(file) || file === 'reading.html') {
      const id = file === 'reading.html' ? (frag || 'top') :
        ids.get(file) + (frag ? '-' + decodeURIComponent(frag) : '');
      destinations.add(id);
      token.attrSet('href', '#' + id);
    } else {
      // Keep the reading copy self-contained. The compressed cut data and
      // optional build inputs are listed separately from the program text.
      const listed = file.endsWith('.py') || file.endsWith('.cpp') || file.endsWith('.hpp') || file.endsWith('.h');
      const paper = file.match(/^paper\/([^/]+)\.(pdf|typ)$/);
      const location = paper ? 'paper-files-' + paper[1] : 'assets';
      if (paper) {
        const close = tokens.findIndex((part, i) => i > idx && part.type === 'link_close');
        if (close < 0) throw Error('No end to manuscript link in ' + env.file);
        tokens[close].meta = { separate: true };
      }
      const id = listed ? 'listing-' + slug(file.slice('checks/'.length).replaceAll('/', '-')) : location;
      if (listed) programs.set(file, id);
      token.attrSet('href', '#' + id);
      token.attrSet('title', 'Repository file ' + file);
      destinations.add(id);
    }
  }
  return self.renderToken(tokens, idx, opts);
};

md.renderer.rules.link_close = (tokens, idx) =>
  (tokens[idx].meta?.separate ? '<span class="separate"> (separate file)</span>' : '') + '</a>';

function render(mj) {
  const routes = [
    ['intro', 'First visit', 'A four-level example'],
    ['guide-the-proof-in-five-steps', 'Read the proof', 'Why the input can be fixed'],
    ['preprint-papers-and-citations', 'Papers and citations', 'Three articles and a companion'],
    ['damping', 'Amplitude damping', 'Rates and their limits'],
    ['first-tests', 'Saved blocks', 'What a first report can buy'],
    ['instruments', 'Qubit measurements', 'Reading an output or returning it'],
    ['checks', 'Reproduce a result', 'Quick checks and full runs'],
    ['challenges', 'Challenge a step', 'Open questions by subject'],
  ];
  const nav = routes.map(([id, title, text]) =>
    '<a href="#' + id + '"><strong>' + title + '</strong><span>' + text + '</span></a>').join('\n');
  const body = chapters.map(([key, file], i) => {
    declare(key);
    const raw = fs.readFileSync(path.join(root, file), 'utf8');
    const before = { ...counts };
    const html = md.render(raw, { mj, key, file });
    if (counts.inline - before.inline !== (raw.match(/\$\x60/g) || []).length ||
        counts.display - before.display !== (raw.match(/^\x60\x60\x60math$/gm) || []).length) {
      throw Error('Unparsed mathematics in ' + file);
    }
    const subject = topicFor.get(key);
    const route = 'chapters-' + slug(subject);
    const [previous, , prevTitle] = chapters[i-1] || [];
    const [next, , nextTitle] = chapters[i+1] || ['assets', '', 'Program listings and data'];
    const back = previous ? '<a href="#' + previous + '">← ' + escape(prevTitle) + '</a>' :
      '<a href="#top">← Beginning</a>';
    const ahead = '<a href="#' + next + '">' + escape(nextTitle) + ' →</a>';
    return '<article id="' + key + '"><header>' +
      '<a class="topic" href="#' + route + '">' + escape(subject) + '</a>' +
      '<a href="#contents">Contents ↑</a>' +
      '<a class="next" href="#' + next + '" aria-label="Next chapter, ' + escape(nextTitle) + '">Next ↓</a></header>\n' +
      html + '<footer>' + back + ahead + '</footer></article>';
  }).join('\n');
  // The shorter proofs import several additional routines, including
  // arithmetic modules that have no separate chapter link.
  for (const group of ['shorter', 'line_simplex', 'reversals', 'seven', 'reports', 'marginals', 'detectors', 'instruments', 'readouts', 'preparation', 'short-bank', 'ternary', 'eight-tests', 'feedback']) {
    const base = path.join(root, 'checks', group);
    for (const file of fs.readdirSync(base, {recursive:true})) {
      if (!/\.(py|cpp|hpp|h)$/.test(file)) continue;
      const rel = group + '/' + file.split(path.sep).join('/');
      programs.set('checks/' + rel, 'listing-' + slug(rel.replaceAll('/', '-')));
    }
  }
  const listings = [...programs.keys()].sort().map(file => {
    const key = declare(programs.get(file));
    const source = escape(fs.readFileSync(path.join(root, file), 'utf8'));
    return '<details id="' + key + '"><summary>' + escape(file) +
      '</summary><pre tabindex="0"><code>' + source + '</code></pre></details>';
  }).join('\n');
  declare('assets');
  declare('paper-files');
  const papers = [
    ['qubit-instruments', 'qubit-paper', 'Qubit instruments'],
    ['matching', 'matching-paper', 'Matching quantum marginals'],
    ['one-bit', 'preprint-one-nonlinear-bit', 'One nonlinear bit'],
    ['record', 'record', 'Extended proof record'],
  ].map(([stem, id, title]) => {
    const target = declare('paper-files-' + stem);
    return '<li id="' + target + '"><a href="#' + id + '">' + title + '</a><br>' +
      '<code>paper/' + stem + '.pdf</code> and <code>paper/' + stem + '.typ</code></li>';
  }).join('\n');
  const appendix = '<article id="assets"><header>Appendix <a href="#contents">Contents ↑</a></header>' +
    '<h2>Program listings and data</h2><p>Expand a filename to inspect the source used for this edition. ' +
    'For a runnable copy, keep the whole checkout.</p>' +
    '<h3 id="paper-files">Manuscript files</h3>' +
    '<p>The PDFs and editable sources are separate downloads. Open the <a href="https://github.com/chris-hadad/two-way-quantum-communication">project repository</a> ' +
    'at the revision that supplied this file. Use the following paths or the permanent records under ' +
    '<a href="#preprint-papers-and-citations">papers and citations</a>.</p><ul>' + papers + '</ul>' +
    '<h3>Data for the checks</h3><p>For the <a href="#checks-feedback">two- and eight-block checks</a> take the full ' +
    '<code>checks/feedback/</code> folder including <code>selectors.txt</code> and <code>parity.json</code>.</p><p>' +
    'This offline reader includes the supporting proofs and program listings. ' +
    'Run the files from a checkout of the repository. Take the full <code>checks/shorter/</code>, <code>checks/reversals/</code> and ' +
    '<code>checks/line_simplex/</code> folders, including their data files. ' +
    'For the first-measurement note take all seven files in <code>checks/detectors/</code>. ' +
    'For the <a href="#checks-the-qubit-draft">qubit draft</a> keep <code>checks/readouts/</code> and <code>checks/instruments/</code>. ' +
    'For the two input comparisons use <code>checks/preparation/</code> with <code>prices.txt</code> and <code>anchors.txt</code>. ' +
    'For the qubit and feedback notes use the complete <code>checks/instruments/</code>, <code>checks/short-bank/</code> ' +
    '(including <code>weights.json</code>), <code>checks/ternary/</code> and <code>checks/eight-tests/</code> folders. ' +
    'See the <a href="#checks-ternary">hardware and prerequisite checks</a> for the grid theorem. ' +
    'For the first-report note take all seven Python files in <code>checks/reports/</code>. ' +
    'For the matching paper take all three Python files in <code>checks/matching/</code>, ' +
    'and for the earlier note the four Python files in <code>checks/marginals/</code>. ' +
    'For the seven-block note use <code>checks/seven/verify.py</code> and all eight inputs in that folder, including <code>family.tree.xz</code>. ' +
    'The separate shared-means diagnostic uses <code>edge_means.json</code> and <code>physical_means.json</code>. ' +
    'The compressed policy ' +
    '<code>checks/cuts-252.txt.xz</code> is supplied separately there. ' +
    'The extended checks also use <code>cube.cpp</code>, <code>linear_prices.cpp</code>, ' +
    '<code>adaptive33.json</code>, <code>mixed_fees_23.json</code>, <code>fees22.json</code>, ' +
    '<code>fees23.json</code> and <code>fees24.json</code> under <code>checks/</code>. ' +
    'Take <code>checks/drift.json</code> for the backward comparison. ' +
    'For the longer comparisons also take <code>checks/split_prices.json</code> and <code>checks/information_scores.json</code>. ' +
    'The two probability tables <code>checks/triangle-data.txt</code> and ' +
    '<code>checks/triangle-second.txt</code> are also in the repository. ' +
    'For the missing edge download the four-class table <code>checks/late.txt.xz</code>, ' +
    '<code>checks/price-controls.txt</code> and the four earlier JSON files. The ten-edge comparison also needs ' +
    '<code>checks/ten-edges.txt.xz</code> and <code>checks/mark-inputs.json</code>. ' +
    'The balanced comparison uses <code>checks/balanced/one-light.txt.xz</code> and ' +
    '<code>checks/balanced/two-light.txt.xz</code>. The hashes are in ' +
    '<code>checks/replay.py</code> and <code>checks/balanced.py</code>. ' +
    'The build files in <code>tools/</code> ' +
    'are needed only to <a href="#checks-reading-copy">rebuild this note</a>.</p>' +
    listings + '</article>';
  for (const [id] of routes) destinations.add(id);
  for (const id of destinations) if (!contents.has(id)) throw Error('Broken section #' + id);
  if (numbers.join(',') !== Array.from({ length: 23 }, (_, i) => i + 1).join(',')) {
    throw Error('Main equation sequence ' + numbers);
  }
  for (const [file, {count, seen}] of dampingNumbers) {
    if (seen.join(',') !== Array.from({ length: count }, (_, i) => i+1).join(',')) {
      throw Error(file + ' equation sequence ' + seen);
    }
  }
  const css = fs.readFileSync(path.join(__dirname, 'reading.css'), 'utf8');
  const html = fs.readFileSync(path.join(__dirname, 'template.html'), 'utf8')
    .replace('/* STYLES */', () => css).replace('<!-- CONTENTS -->', () => nav)
    .replace('<!-- TEXT -->', () => body + appendix);
  console.error(chapters.length + ' sections, ' + counts.inline + ' inline expressions, ' +
    counts.display + ' display equations, ' + numbers.length + ' numbered in the main note.');
  process.stdout.write(html);
}

const extra = ['ams', 'newcommand', 'textmacros', 'mathtools', 'boldsymbol'];
require('mathjax').init({
  loader: { load: ['input/tex-base', ...extra.map(name => '[tex]/' + name), 'adaptors/liteDOM'] },
  tex: { packages: ['base', ...extra] }, startup: { typeset: false },
}).then(mj => {
  try { render(mj); } finally { mj.done(); }
}).catch(error => {
  console.error(error);
  process.exitCode = 1;
});
