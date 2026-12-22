# When coherent mergers cannot improve on independent processing

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

Suppose Alice groups the first two successes in a bank of
three while Bob groups the last two. The two groups
overlap. Does it help to let Bob merge sites coherently
within a success? For a large family of terminal effects,
independent balanced partitions are already optimal.

**Theorem.** Use any finite bank of independent
[one-survivor successes](basis.md) with public counts
and no shared entanglement supplied. Score a path of
probability $`p`$ by

```math
 p[S(A)-S(AB)]_+,\qquad [z]_+=\max(0,z),
```

with the entropies of its normalized output in nats. One
may discard paths. The exact maximum of the sum of these
scores is attained by independent balanced partitioning
under the three conditions below.

The conditions concern the **accumulated** operators at
the end of each credited path, refined to a single product
Kraus operator across the labs. A complete separable
instrument is allowed, including any finite protocol
of local operations with classical communication.

1. On each original success choose disjoint pairs of
   sites and any remaining singletons. Use a balanced
   orthonormal basis on each pair, with arbitrary
   phases. Bob's terminal effect is diagonal in the
   resulting product of mode bases. It may have zeros
   and arbitrary relative weights.
2. Bob's table of weights factors over some partition
   of the signals into groups. In the corresponding
   [transformed word basis](basis.md), the squared
   norms of Alice's output columns factor over a
   possibly different partition. The columns themselves
   need not be orthogonal or factor at all.
3. Draw an edge per signal from its Alice group to
   its Bob group. This bipartite multigraph has no
   cycle. Parallel edges already make a cycle of length
   two. All choices, **including bases**, may vary
   from one refined path to the next.

In particular Alice may use the whole bank jointly
when Bob's final effect is a product over individual
successes of arbitrary balanced two-site blocks and
singletons. Every two-site positive matrix with equal
diagonal entries qualifies, including exact erasure
of the distinction between the two sites. The
relative phase and amount of overlap are unrestricted.
Conversely Bob can have arbitrary correlated weights
in his product of mode bases if Alice's transformed
table factors over individual successes. Earlier
quantum processing at both labs can be fully joint.
The conditions apply only on the credited refinements.

In the three-signal example, include each unpaired signal
as a group by itself. The graph is a path on four vertices.
If the labs both group the same two successes, the parallel
edges form a cycle. There is a [separate estimate](#how-cycles-can-enter)
for the cost of such edges.

This extends [the diagonal forest result](forests.md).
The two new issues are the **different loss rule**
when a double occupation is hit and the **original
input** against which one must charge a branch whose
basis was chosen at the very end. Ordering an operation
in a convenient basis at every step is unnecessary.

## The exact score

On signal $`i`$ let $`n_i`$ be the number of
sites and $`k_i`$ the number originally occupied, with
$`1\le k_i\le n_i`$. For $`r_i=n_i/k_i`$ put

```math
 m_i=\lfloor r_i\rfloor,\quad a_i=\ln(1+1/m_i),
 \qquad b_i=\ln\,m_i-m_i a_i,\qquad L_i=a_i r_i+b_i .
```

The answer is $`\sum_i L_i`$. Each $`L_i`$ interpolates the
logarithm linearly between the two consecutive integers
beginning at $`m_i`$. In particular two
eight-site, weight-three successes give
$`2\log_2(18)/3=2.77995000\ldots`$ bits against the
[three-rail threshold](pool.md#threshold-and-matched-strategy)
of $`16\log_2(3)/9=2.81771111\ldots`$ bits.
This is an exact result about the stated score.
A general receiver need not admit these bases or
groupings. The score need not equal the full distillation
rate. For single-success factors with unequal diagonal
entries inside a two-site block, see [the operator
bound](pairs.md).

## One fixed input for all choices of basis

Write $`T_i,X_i,E_i`$ for the transformed word, hit
and loss. For now drop the index $`i`$. An active
history has $`x\in T`$. Define

```math
      l(T,x)=1-\frac{|T\cap D(x)|}{|D(x)|},
```

where $`D(x)`$ is the one-site or two-site basis block.
If just one mode of a pair is occupied then $`l=1/2`$
for **either** choice of survivor in that pair. A test of
$`x\notin T`$ in the new coordinates would instead give
zero or one. We need the original mismatch weight.

To verify this, replace just this signal in the
original bank by the positive operator

```math
         \omega=\frac{1}{k\binom nk}
              \sum_{|S|=k}\sum_{j\notin S}|S,j\rangle\langle S,j|. \quad\text{(1)}
```

It has trace $`r-1`$. Take the diagonal matrix element
on the receiver mode $`x`$. The remaining operator
on Alice is diagonal in original words, proportional
to $`1-|S\cap D(x)|/|D(x)|`$, by the equal moduli
inside the block. It is a scalar on every space
of fixed occupation counts in the blocks. Hence it
is diagonal with the **same function** on transformed
words regardless of phases. On every other signal
the diagonal receiver label and its loss fix the
word. Consequently contracting the product of (1)
and the true other inputs with the full terminal
effect gives precisely the sum of the **product** of the
terminal weights times $`l(T,x)`$ at this edge, with all other
edges required to hit and the original common
normalization on every edge. In particular this
identity does not discard any allowed interference
on the rest of the bank.

Write $`p_t`$ for a leaf's probability and $`w_{it}`$
for its probability weight on this replacement
at $`i`$. Both are nonnegative on every leaf, even
ones outside the hypotheses. Full effect completeness
gives

```math
               \sum_t p_t=1,\qquad \sum_t w_{it}=r_i-1. \quad\text{(2)}
```

The same fixed $`\omega_i`$ works on every leaf. This
permits choosing different bases and groupings after
seeing the messages. An input chosen separately for each
path would lose the completeness argument in (2).

## From the line to the whole bank

Fix a credited path of positive probability with effect $`A^*A\otimes B^*B`$. In its chosen bases let $`\alpha(\mathbf T)`$,
$`\beta(\mathbf X)`$ be the squared column norms.
On compatible inputs the normalized hit law has
weights proportional to $`\alpha\beta`$. Its
normalizing sum divided by $`\prod_i k_i\binom{n_i}{k_i}`$
is the actual $`p_t`$. To get $`w_{it}`$ in the same
normalization, replace just the requirement $`X_i\in T_i`$
by the weight $`l(T_i,X_i)`$, allowing **all** pairs
$`T_i,X_i`$. In both calculations the tables include
every original coordinate, also those that the protocol
may have put aside.

The [character average](basis.md#the-phase-comparison-including-invalid-inputs)
bounds the signed credit by $`H(\mathbf T)-H(\mathbf E)`$.
Choose any edge order and let $`U_i=(E_{< i},T_{>i})`$.
Switching one letter at a time gives

```math
       H(\mathbf T)-H(\mathbf E)
          =\sum_i[H(T_i\mid U_i)-H(E_i\mid U_i)] . \quad\text{(3)}
```

Fix a value of $`U_i`$ and retain the other incidences.
Before imposing the current incidence take the product
of the tables and sum out all but $`T_i,X_i`$. On an
earlier edge either endpoint label determines the
other at fixed loss. This includes the case of a
double occupation. A later edge fixes its word
and leaves just a local survivor variable at Bob.
Thus in this relaxed law, the two endpoints of
edge $`i`$ are independent whenever they are not
already connected by earlier edges. Indeed all
sums then separate by connected component. With
acyclic groupings this holds at every edge, even
with zeros. In particular there is no requirement
that the two endpoint variables after conditioning on a hit be independent.

On such an edge write the relaxed table as $`A_T\pi_x`$
with $`\pi`$ normalized. For positive matched mass this
is exactly the scalar setting of [the integer estimate](line.md).
Indeed, for $`\bar\pi`$ obtained by averaging within each
basis block,

```math
 \sum_x\pi_x l(T,x)=1-\sum_{x\in T}\bar\pi_x .
```

Write $`P`$ for the matched mass at this context and $`R`$
for the sum of $`A_T\pi_x l(T,x)`$ over the relaxed table.
Equation (2) of that estimate and its entropy argument give

```math
 P[H(T_i\mid U_i=u)-H(E_i\mid U_i=u)]
 \le(a_i+b_i)P+a_i R .
```

A context with $`P=0`$ has no entropy term and can add only
nonnegative allowance on the right. Summing contexts and
restoring normalization gives $`(a_i+b_i)p_t+a_iw_{it}`$.
Since $`a_i+b_i\ge0`$, one may clip the **whole** path
score after summing (3). Individual conditional differences
can be negative. Summing over credited leaves, (2) gives

```math
 \sum_{t\ \mathrm{credited}}p_t [S(A)_t-S(AB)_t]_+
 \le \sum_i[(a_i+b_i)+a_i(r_i-1)]=\sum_i L_i .
```

Forgetting a public or private Kraus flag cannot increase
the mean, since $`[-S(B\mid A)]_+`$ is convex by strong
subadditivity. A hypothesis just on a coarse sum of
terminal effects would not justify the proof.

## Attaining the bound

For equality, use independent
[balanced partitions](pool.md#threshold-and-matched-strategy).
Alice's measurement projects coherently onto words
meeting each part in one site. For each ordered
partition use the same squared scale, the reciprocal
of the number of such partitions consistent with a
fixed word. For part sizes $`d_j`$ that number is
$`k!(n-k)!/\prod_j(d_j-1)!`$. Bob reports the part
of the survivor, keeping the position coherent.
Each part occurs with probability
$`1/k`$, and its position factors out as a maximally
entangled state of rank $`d_j`$. Parts have sizes
$`m`$ or $`m+1`$, giving exactly $`L`$. This is an
ordered protocol with only singleton bases and
groups at both labs. For many successes one
can subsequently concentrate the product ranks.
The [conversion to an integer number of Bell pairs](forests.md#realization-and-resource-accounting)
costs less than one bit on the entire product.

## How cycles can enter

There is a quantitative extension. Continue to
require a product of the chosen mode bases, with
arbitrary within-group correlations of the weights.
On each path order the edges of a spanning forest first.
They satisfy exactly the argument above. For a remaining
edge the additional cost is at most

```math
       D_i=\ln(n_i-k_i+1)-(a_i+b_i)
```

nats per occurrence, weighted by
the actual path probability. Indeed at a fixed
loss there are at most $`n_i-k_i+1`$ possible hits.
The two conditional entropies differ by
$`H(X_i\mid E_i,U_i)-H(X_i\mid T_i,U_i)`$.
Use just the first entropy and drop the nonnegative
mismatch payment for this crude estimate. In the
nontrivial case $`n_i>k_i`$ the displayed constant
is nonnegative since $`a_i+b_i\le L_i\le\ln\,r_i`$
and $`r_i\le n_i-k_i+1`$. At $`n_i=k_i`$ it is zero.
Thus one can add $`\sum_t p_t\sum_{i\notin F_t}D_i`$
to the forest bound, with $`F_t`$ the chosen forest and
$`t`$ ranging over credited paths. The number of such
extra edges is the cycle rank, counting parallel edges.

For a smaller bound, in the relaxed law at a
context let $`\delta`$ denote the largest total
variation distance between the distributions
$`\pi_T`$ of the current mode given different
positive-mass rows. For that context replace
$`D_i`$ by its minimum with

```math
             \ln(1+K_i\delta),\qquad
 K_i= (n_i-k_i+1)\,(16+16/a_i)\,e^{-b_i}. \quad\text{(4)}
```

Average under the actual hit contexts. This
jointly measures strength and the frequency of
the cycles. Here is one derivation with loose
constants. Use the same entropy comparison as
in (2) of [the line proof](line.md#from-entropy-to-one-sum-at-each-loss),
with each
row using its own $`\pi_T`$. Use one present row
as the reference distribution $`\pi`$. Choose the
first-segment modification, if needed, from that
reference and use the **same designated mode**
in every row. It is enough to treat $`\delta< 1/4`$,
since otherwise (4) exceeds the crude bound.

Drop the edge subscript and fix a candidate hit $`j`$.
For each term in that proof write $`x=\pi_T(j)`$,
$`q=\pi_T(T)`$ and $`h`$ for its block average on
$`T`$. Before the first-segment correction the
summand is

```math
            f(x,q,h)=\frac{x}{q}e^{-a(1+q-h)/q}.
```

On the segment from the reference to this row, $`0\le x\le q\le1`$
and $`1+q-h\ge1/2`$. The three arguments each
change by at most $`\delta`$ since each is the mean
of a function taking values in $`[0,1]`$. Put $`w=a(1-h)/q`$.
The absolute partial derivatives sum to at most

```math
         [1+|w-1|+a]e^{-a-w}/q\le (4+4/a).
```

For example $`1/q\le2(a+w)/a`$ and
$`z(2+z)e^{-z}\le2`$ for $`z\ge0`$.
The bound extends by continuity at $`q=0`$.
The modification multiplies a term by a constant
at most one, or on the designated hit by
$`\exp(.3a(q/x-1))`$. In the latter case
$`x\ge.85-\delta>.6`$ throughout the segment,
so this multiplier is at most two and the sum
of its two absolute partial derivatives is at
most two. The weighted mean charge in every
row still agrees with its exact charge. These
bounds give a Lipschitz constant $`16+16/a`$ for
each summand since $`0\le f\le1`$.
At each fixed loss at most $`n-k+1`$ terms change,
so the log-sum upper bound increases by at most
(4), including missing rows by adding the
nonnegative reference terms. This proves the
claimed correction.

If conditional interactions satisfy the
[weak-interaction hypothesis](forests.md#certifying-small-influence-around-a-long-cycle)
on the relaxed sites, the same coupling proof
gives $`\delta\le \eta^g`$ for a remaining cycle
of girth at least $`g`$ with sum of influences
at most $`\eta< 1`$. The earlier-edge substitutions
are still bijections. This application needs
the stated Cartesian support and positivity
assumptions there. A deterministic constraint can
break them. The crude bound always remains.

At eight sites with three excitations the necessary
improvement is
$`(8/9)\ln3-\ln(18)/3=0.01308700\ldots`$ nats per
success and $`D_i=\ln(9/2)`$. Even very strong
interactions require probability-weighted cycle rank per success
greater than $`0.008701`$ for an advantage over
three rails. A cycle is a necessary escape from
the forest result within these bases. The
[separable example](pool.md#what-can-go-wrong-with-a-complete-list)
on two parallel edges can actually exceed the
target. Ordered implementation is a different
question.

## Rates and resources

At fixed survival $`0< v< 1`$ the success frequency per
$`n`$-site block is $`k v(1-v)^{k-1}`$. For equal
parameters the exact optimum under the hypotheses
gives the first-order coefficient $`L/(r\ln2)`$ per
channel use from this count. This is at most
$`\log_2 3/3`$. Indeed it is the weighted mean
of $`\log_2 m/m`$ and $`\log_2(m+1)/(m+1)`$ with
weights proportional to the number of sites
in parts of the respective sizes. Three maximizes
this integer ratio. The upper bound applies on
every finite bank. For attainment first take many
blocks with a fixed positive survival and reserve
slightly less than the typical frequencies. Charge
all failures, return a product on shortage and
then remove slack. Only then reduce survival, for
fixed finite $`n,k`$. Other counts processed
separately as in [the physical pair](exchange.md)
add no linear term for $`k=3,n=8`$. The general
statement concerns the specified one-count
resource with no additional subsidy. It gives
no upper bound on unrestricted distillation.

## Testing the original input

Run `python3 -B checks/acyclic.py` on one numerical thread.
The [check](../checks/acyclic.py) compares the complex basis
change with the original histories, including zero modes,
and computes 352 spectral comparisons. It reproduces the
[first-segment failure and repair](line.md#the-first-segment-needs-a-different-allocation)
and the [controlled sign counts](basis.md#a-sign-chosen-by-the-other-survivor).

The bank example has parameters $`(4,2),(3,2),(3,2)`$.
There are eight paths. Alice acts jointly on the first two
signals and Bob on the last two. The total allowance is
$`2\ln\,2`$ nats. Replacing (1) by a miss in the transformed
alphabet gives a path error above $`10^{-4}`$ even though
the total weights agree in this example. Two parallel edges
give a conditional diameter above .99999. The matrix tests
use absolute tolerance $`3\cdot10^{-10}`$ and a spectral
support cutoff of $`10^{-12}`$. Numerical entropy sums omit
weights at or below $`10^{-14}`$. These finite checks
complement the proof for arbitrary bank sizes.
