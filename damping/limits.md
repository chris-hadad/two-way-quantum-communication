# Where the estimates stop

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

The [orientation bound](bias.md) uses something the
[complete product list](triple.md#the-complete-list)
does not supply. Conditional on past survivors and future
pairs, the actual order gives a single-site report, then a
reply whose kernel cannot depend on the current orientation.
Normalizing only over compatible histories or granting a
different prior for each report would lose this property.

On unfiltered triples the complete product operations earn
$`(3\log_2 15+20)/8`$ bits per triple. On six flags this is
more than $`5\log_2 3`$, since $`15^3 2^{20}>3^{20}`$.
The checks of all eight and all 64 mismatch sets concern
completeness on the entire Cartesian input. They provide
no ordered implementation. A proposed ordinary upper bound
using only this same completeness and product credit would
have a counterexample.

## A large correction at low yield

The single-position step adds the future pairs in the proof.
Its total correction c can be large even when the last two
information costs L, G vanish. Use the [missing-edge law](missing.md)
independently in all n positions. Bob reports X with sites 0,1
merged into one symbol, together with the parity of the actual
bits at those positions. Alice uses H versus L at mixed pairs
and a fixed separating rule for each LL pair. The side word
is known given both reports. The remaining twin bits are
independent of E given the merged string and the cuts, also
after imposing the parity. Thus $`L=G=0`$.

If k survivors are twins there are $`(k-1)_+`$ free bits. Given
the reports and **both** earlier survivors and later pairs,
every current bit is known by the parity. This holds in
every order. It follows that

```math
c=Y=[2n/5-1+(3/5)^n]\ln2 .
```

This uses the actual binomial count. Merely merging sites
with identical companion distributions would drop the role
of these bits in the experiment.

### Even charging the whole deficit can fail

Take independent uniform pairs across a fixed cut of sizes
two and three. Use the same fixed reply. Bob sends the side
word and two sums of the surviving labels, one modulo two
on the smaller side and the other modulo three on the larger
side, with labels numbered from zero. An empty sum is zero.
Given the sides, the survivor and loss labels are independent.
A nonempty sum is uniform. Again the earlier survivors and
later pairs determine the current survivor by subtraction.
In every order,

```math
\begin{aligned}
 c=Y &= nB-(1-2^{-n})\ln6,\\
 \Delta &=n(C-B)+(1-2^{-n})\ln6 .
 \end{aligned}
```

The ratio tends to $`B/(C-B)=43.892\ldots`$ whereas relying on
$`Y\le nB+c-G`$ and a universal bound on $`c-G`$ by a multiple of
$`\Delta`$ would require a factor at most
$`\frac{5\ln(3)/6-B}{C-5\ln(3)/6}=25.15147\ldots`$.
Here G vanishes. The obstruction is to that proof.
The achieved rate stays below B.

Strict positivity by itself cannot repair the argument.
Replace Bob's outcome by a uniform draw from his entire
alphabet with probability $`10^{-4}`$, keeping the cut fixed.
For each conditional entropy the difference from the
mixture of the two branch values is between zero and the
binary entropy of the branch coin. The later-pair correction
is a sum of differences of conditional entropies. Thus, at
$`n=128`$, writing $`\epsilon=10^{-4}`$ and $`Y_0`$ for the
unperturbed yield,

```math
\frac{c_\epsilon}{\Delta_\epsilon}
 \ge\frac{(1-\epsilon)Y_0-nh(\epsilon)}
          {nC-(1-\epsilon)Y_0}>25.53 .
```

G is still zero because conditioning on the side and the
reported sums, including erroneous ones, leaves the opposite
labels independent. [Direct checks](../checks/checksum.py)
and [rational margin](../checks/conditional_rates.py) verify the small
examples and scale calculation.

In the unperturbed example all the mixed-coordinate entropies
that were bounded by B actually vanish. A proof retaining that
slack could have a different conclusion. An even sharper
warning about the prefix is given by a single parity of the
orientation bits of independent pairs across this same fixed
cut. Both bits of a two-position word remain individually
fair given the pairs and the report. The second is determined
given the first too. Checking just the marginals would let
this pass any posterior floor.

## One check on three mixed pairs

Use the binary coloring with sites 1 and 2 marked, loss word
000 and survivor sides consisting of sites 1 through 4 twice
and sites 1 and 2 once. Condition on odd parity of the marked
survivors. If every changed color were charged as a selected
column, the eight all-marked choices would cost one in total.
The eight choices with only the last site marked add $`16/81`$.
There is no normalized prediction with those minimum masses.
Selecting an actual basis in the [rank calculation](syndromes.md)
instead gives $`52/81`$ in total. A second adverse case
with a singleton color also tests why a free side of size four
needs an adjusted weight.

A nonlinear level set can defeat the **counting step**.
On three half-probability coordinates allow exactly two changes.
If both of those are selected at each of the three solutions,
the proposed upper weights sum to $`3\cdot 2^2/2^3>1`$.
One cannot infer the affine rank argument from the number
of locally forced coordinates alone. This failure does not
establish an excessive yield for that predicate.

## Changing the input

Here is a stress test of the [changing-source theorem](changing.md).
It has a latent label of positive rate, extensive dependence
before conditioning, and a first message that essentially tells
Alice every orientation while costing vanishing information
per flag given the losses.

Take $`M=\lfloor\exp(0.002 n)\rfloor`$ binary words of length n
and a uniform hidden index J. At each bit use the small side
01 for zero and 23 for one. Independently given J use a uniform
crossing pair with probability $`1-\epsilon`$ and the internal
small-side pair otherwise, $`\epsilon=1/(n+1)`$. Only the
marginal p on A is prepared. Each component has a light edge
completing an odd cycle. Its endpoint probabilities are
$`(1+\epsilon)/4`$ on each of the two sites and
$`(1-\epsilon)/6`$ elsewhere.

Either endpoint word can decode J with exponentially small
mean error for some deterministic choices of the code.
For different bits the affinity of their endpoint laws tends
to $`4/\sqrt{24}+1/6< 1`$. For a competing word at Hamming
distance d the chance of beating or tying the true likelihood
is at most the d-th power of the affinity, by the square root
likelihood ratio. At random independent uniform codewords
the expected union bound is
$`(M-1)((1+\text{affinity})/2)^n`$, exponentially small.
By Markov we can simultaneously have exponentially small
error and each column between one third and two thirds ones,
the latter by Chebyshev and a union bound. Fix such a code
and a deterministic tie rule. In the proof $`H(J\mid E)=o(1)`$,
by the error indicator and the bound $`\ln M`$ on error.

Here $`\xi=0`$ given J. Yet an edge meeting site 4, an event
of probability $`(1-\epsilon)/3`$, tells the bit. Unconditionally
the total correlation of the pairs is at least
$`n(1-\epsilon)h(1/3)/3-\ln M`$, linear in n. Bob estimates J
from X and reports which side each survivor belongs to in
the estimated codeword. Apply **one** square root per reported
word, with no separate record of his estimate. At the true
codeword each crossing gives one fair orientation bit given
the pair. The decoder errors change the conditional entropy
by at most the entropy of the error indicator plus the error
probability times $`n\ln2`$. Thus $`I(X;S\mid A)\ge n\ln2-o(n)`$.
Given E it suffices to know J and the defect bits to predict
the true sides, so $`H(S\mid E)=o(n)`$ including errors.

Alice can sample J given A in her earlier kernel and use
the indicated cuts except at defects, with any valid fallback.
Merge the kernel before taking its square root. By conditioning
on the sampled index and defects in the proof she earns
at least $`n(1-\epsilon)B`$. The same choice after the report
loses at most $`H(S\mid E)=o(n)`$ more. This approaches B
even with the extensive orientation information. No code
of the indicated asymptotic size was generated. See
[the finite checks](../checks/changing.py) for smaller
examples with nonzero dependence charges.

## What remains unresolved

The [later calculation](sharp.md) pays for the correction
when little uncertainty about the orientations remains.
[Binary site labels](labels.md) are excluded at any bias.
For a [different preparation](triangle.md) even a report
on all five site names cannot improve the leading rate.

[A further bound](five-names.md) now excludes
a leading gain on independent copies of the missing-edge
input for every joint report on the five original names.
The [four-answer theorem](four-answers.md) applies at every
length. The [bounds through six](reversals.md) and [the proof at
seven](noisy-seven.md) allow any joint preparation and any finite
first alphabet in the same measurement order. A leading tie
requires at least eight flags and at least five first answers.
Whether any finite protocol in this order reaches the target
remains open.

The [three-flag decision](majority.md) also shows why simply
forgetting the reply timing on a varying source is not a valid
replacement. None of the calculations prices an arbitrary
operation mixing survivor sites before the cut, or proves
an upper bound on general local two-way distillation after
a nonseparating outcome.
