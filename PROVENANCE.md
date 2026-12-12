# Contributions, evidence and revisions

**First edition · 12 December 2026.** These results were developed
under the direction of Chris Hadad, with extensive AI-originated
mathematics and code. Read the [AI account](AI-ASSISTANCE.md)
for the division of labor and the limits of the internal checks.
The [references](REFERENCES.md) identify earlier work and the
versions used in the comparisons.

## Contribution map

**[One optimized probe](proof/README.md).** Codex proposed the reduction during a comparison of research questions. The first route used a limit of nearby states, correlated padding and coherent routing. Chris selected this result for a deeper audit. Separate AI readers examined the operator and routing arguments. The subsequent proof campaign gave a finite bound and made the [limit route](proof/limit.md) effective. The two routes share the physical alignment and the passage from a fixed experiment to a rate.

**[The clock](proof/finite.md) and [fixed experiment](proof/conversion.md).** A Codex investigation replaced an absolute spectral threshold by comparisons of log singular values. It counted the distributed rotations, routing registers, reference error, steering failures and the extra Bell stock. A fresh Astra researcher received the original laboratory problem and the exact conversion question, without the proposed proof or scripts. Its argument instead used a bounded relative likelihood, count shifts, a resolvent correction and a different rotation protocol. [The ordered correction](proof/reconstruction.md#why-the-order-in-a-polar-decomposition-matters) was checked on the physical matrices.

**[The qutrit test](proof/experiment.md) and [four rotations](proof/tangent.md).** Codex constructed the noncommuting, degenerate example, searched orders of small rotations and wrote the dense calculation, walk and integer enclosure. The original channel matrices check signs and conventions. The all-size bound needs both the finite integer calculation and an analytic tail. The short circuit addresses one family at fixed accuracy.

**[The initial stock](proof/cost.md).** Codex refined the separate reconstruction's angle-doubling method into a bound on the maximum initial supply and posed two additional mixed-state examples. Prior small-angle work is credited in [the references](REFERENCES.md#implementing-and-pricing-the-conversion). A fresh researcher given the two examples, resource model and questions recovered the square-root order independently. Error is measured on the full state, including aborts.

**[The limiting coefficient](proof/coefficient.md).** Codex subsequently sharpened the cost for those two families at vanishing error by translating a binomial weight coherently and testing the high-label tail. Another fresh derivation reached the same coefficient without seeing the proposed value or proof. Both rely on the specified sampled input and the ordered Schmidt probabilities.

**[Count cuts](damping/partitions.md).** Codex developed the compatible-occupation measurement, cut recursion, integer policy and upper bound on that recursion. The rate verifier checks every reached action from the original probability law. The upper proof uses a separate shifted hypergeometric sum. The rate does not depend on the capacity reduction.

**[Coherent parity](damping/parity.md).** An Astra investigator found a way to announce which group suffered a loss without reading the original occupation. The construction includes a guess whose failure still leaves an entangled state. A fresh Astra context received the physical rules without predicted rates. It counted the surviving sender labels directly, reconstructed the contributions of both guess outcomes and supplied an independent small integer comparison. The full policy was checked separately, once by counting lost sites and again by counting surviving sites.

**[High loss](damping/vacuum.md).** The main Codex investigation kept the vacuum in the measurement and derived a uniform restriction on receiver effects and reverse hashing. A separate Astra context received the channel, admissible class and the coefficient to test. It derived the same coefficient. The proof here combines its trial distribution for appreciable vacuum weight with the first calculation for small weights. Both arguments use the same completeness condition and entropy reduction.

## Corrections and rejected claims

All entries below are dated 12 December 2026 and were addressed
in preparing the first public revision.

* **Marginal versus purified error.** A reader found a lost square
  root in the early routing budget. To allow full output error
  $`\delta`$, use marginal tolerance $`\delta^2/4`$ or smaller.
  [Chapter 2](proof/conversion.md#route-an-ideal-query-with-all-its-correlations)
  uses the corrected allocation. The limiting rate is unchanged.
* **An absolute cutoff failed.** At three sites, one selected
  signal changes by about 0.028, yet the whole state changes by
  about 0.074 in full trace norm. At a tolerance of 0.05 these
  give opposite verdicts. [The rejection](proof/experiment.md#a-small-rejection-with-no-floating-point-premise)
  has an analytic proof as well as a matrix calculation.
* **Imaginary sign.** An internal domain reader identified a
  reversed Pauli $`Y`$ sign in a diagnostic. With $`Y_{12}=-i`$,
  $`\langle X\rangle+i\langle Y\rangle=2\mathop{\mathrm{tr}}\nolimits\rho_{21}`$.
  We corrected the observable and checked it directly on a
  one-site matrix with nonzero imaginary expectation. The trace
  norms, integer enclosure and rate calculations were unaffected.
  A separate duplicate-input test led to explicit checks of all
  three induced directions in [the program](checks/physical.py).
* **Computational claims.** A preliminary optimization could pair
  an updated trial allocation with the preceding score at a sweep
  limit. We corrected the pairing and checked the stopping case.
  The included lower bounds use fixed or explicitly evaluated
  actions and downward-rounded certificates. We claim no
  optimization guarantee from a floating-point search.
* **An unavailable message.** A search initially combined two
  procedures as though the correct speaker could be chosen by
  an unreported quantum label. Choosing who speaks would reveal
  that label. We rejected the apparent rate above 0.307. The
  included parity construction fixes every speaker by the
  public transcript. A later review also corrected a count of
  visits to terminal states in an exploratory estimate. The
  integer certificate computes the entire tree directly and
  never used that estimate.
* **First-edition review.** The reading copy now asks specifically
  about adapting channel inputs. Feedback remains available during
  distillation. We also corrected a rounded slope label, removed
  checks of a separate unpublished estimate, added an assertion
  that the three-site cutoff passes the observable and fails the
  state comparison, and fixed line endings for reproducible hashes.

## Rendering correction

**12 December 2026.** The [first public revision](https://github.com/chris-hadad/two-way-quantum-communication/commit/31374b4c64097435e72a1875c3fb8b6874cb4149)
passed the offline build. On GitHub, the renderer rejected
operator notation in 42 expressions and misread a summation
limit in one display. It also stacked equation numbers vertically
and sometimes placed individual terms in a column. In Chrome,
some mathematical alphabets looked identical to ordinary letters.
For instance, the channel and block length could both look like
an italic N. The original
[reading copy](https://raw.githubusercontent.com/chris-hadad/two-way-quantum-communication/31374b4c64097435e72a1875c3fb8b6874cb4149/reading.html)
displayed the equations correctly when saved and opened locally.

This revision uses explicit upright operators, spaces the
inequality in the summation limit and places equation numbers
in ordinary text within the math. It uses explicit mathematical
letters, including 𝒩 for the channel. The reading-copy builder
checks for the source patterns that caused these problems.
The mathematical statements, scientific programs, input data
and numerical results are unchanged.

## Citing and correcting a revision

Identify this work as *Two-way quantum communication from one
optimized probe*, research repository directed by Chris Hadad,
12 December 2026 edition. Include the repository name
`chris-hadad/two-way-quantum-communication`, the full commit ID and
the chapter, equation or program being cited. Obtain the ID with
`git rev-parse HEAD` in the checkout, or use GitHub's permanent
link to that revision. The [AI account](AI-ASSISTANCE.md) is
part of the citation context.

Substantive updates should describe the changed claim, the
affected evidence and a way to reproduce the difference, preserving
the earlier revision. To report a discrepancy, open an issue with
the revision, precise passage and counterexample or failing command.
Identify whether the discrepancy concerns the mathematical model,
a proof step, an implementation or the display of an equation.
Remove private information before sharing logs.
