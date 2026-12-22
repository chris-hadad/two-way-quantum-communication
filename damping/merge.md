# A coherent list that defeats a range of order tests

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

**An obstruction to extending the proof.** On the
[original pair](unequal.md) there is a complete list of
product Kraus operators with all of the following properties.

* The actual mean positive reverse information is
  $`2.817740188\ldots`$ bits per pair, **above** three rails.
  The calculation includes all destructive interference,
  all zero-probability outcomes and the entire operator sum.
* All the [crossed order inequalities](unequal.md#a-price-that-depends-on-order)
  with **independently chosen thresholds from 6 to 20**
  hold in both orientations. This includes the price used to
  prove the diagonal theorem and both thresholds of the
  earlier flat proof. Every occupied grid with a nonzero
  Alice column has just one possible Bob hit on these
  branches. Thus the normalized Gram norm within any such
  grid is one.
* Thresholds 5 and 25, each used on both sides, reject
  the same list. In particular the listed instrument is
  **not an ordered local protocol**. Its rate cannot be
  credited to the channel under ordinary feedback.

This says more than finding a difficult isolated branch.
No consequence of just the full effect sum, the product
form, the within-grid orthogonality and the indicated
interval of linear order tests on the squared column norms
can exclude such a score. It does not rule out a different
constraint on the actual local decision tree.

## A prototype with cancellations

Work on the free array of cells for fixed losses $`67,67`$.
The specified operators vanish elsewhere. At each cell
$`x`$ in the array Alice's input is the occupied word
$`S_x=e\cup x`$ and Bob's input is $`x`$. Their only joint
hits are matched cells. There is no access to the loss in
any specification of a local factor.

Choose a two-by-six rectangle. Call the first three columns
heavy and the remaining three light. In both laboratories
map the six heavy labels to six distinct orthonormal
vectors. Map each of the six light labels to the same
seventh orthonormal vector with amplitude $`\sqrt{t/6}`$.
This one product branch has total matched **physical**
mass $`p=6+t^2`$ in the original units, since the light
amplitudes add coherently. The squared Schmidt values
before normalization are six ones and $`t^2`$.

For each of the 15 unordered pairs of light labels add
one product operator acting only on those two matched
indices in each lab. In each lab map the two labels to
the same vector with amplitude $`\sqrt{t/6}`$, reversing
one of the two signs at Bob. These outcomes have zero
physical mass. They have positive diagonal entries in
the full effect sum.

For every operator use all assignments of independent
cube roots of unity to the six light labels, with conjugate
phases on Bob's side. Average their effects, keeping the
outcome indices. No change occurs on any matched history.
The only off-diagonal entries that can survive are between
two matched light pairs. Indeed the phases at an input
$`(S_x,y)`$ encode the signed difference of the two light
indices. Equality modulo three is exact equality for
differences of two unit vectors here. Heavy labels are
orthogonal to the other outputs. Each surviving nontrivial
entry $`(t/6)^2`$ is canceled by the negative operator on
that pair. This verifies the full matrix, including
entries between impossible inputs.

For each unscaled prototype sum the diagonal product weights
and both single incidences over its operators, then divide
by its physical mass. The results for this collection are

```math
R(t)=\frac{36+12t+8t^2/3}{6+t^2},\qquad
       D(t)=\frac{30+6t+3t^2}{6+t^2}. \quad\text{(1)}
```

For instance the total product before cancellation costs
$`(6+t)^2`$. The 15 extra effects add $`60(t/6)^2`$. For
the two single incidences the corresponding initial sum
is $`2(3+t/2)^2+12+t^2/3`$. Nine light pairs share one
coordinate and six share neither, adding
$`(9\cdot6+6\cdot4)(t/6)^2`$. The diagonal double-incidence
mass after the additions is exactly $`p`$. The entropy in nats is

```math
H_t=\ln(6+t^2)-\frac{t^2}{6+t^2}\,\ln\,t^2 .
```

## Full completion and yield

Use three ordinary shapes as well. On each take the
matching projectors on the words and cells, with unit
column norms. The cells have the following row lengths,
starting at the same column in every row. Use both
orientations fairly. The probabilities are **physical**
probabilities of whole orbits. Here $`t=5/6`$.

| Shape | Total product per hit | Single incidences per hit |
| --- | ---: | ---: |
| $`3,3,1`$ | 7 | $`36/7`$ |
| $`4,3`$ | 7 | $`38/7`$ |
| $`4,4`$ | 8 | 6 |
| Merged rectangle and cancellations | $`5168/723`$ | $`1335/241`$ |

In table order the four physical probabilities are

```math
\frac{1}{347040}(201977,21495,23794,99774).
```

At every orientation take all pairs of independent rail
permutations. For prototype mass $`p`$ and desired orbit
probability $`w`$, the squared scale on each relabeling
and orientation is $`28224 w/[2(8!)^2 p]`$ in addition to
any phase average. Include every operator of a prototype
at this same scale. The two columns of costs average to
$`64/9`$ and $`16/3`$. Thus the four exact incidence patterns
have masses $`1,5/3,5/3,25/9`$ relative to the original
history count. The action is transitive on each pattern.
The diagonal is identity everywhere and the off-diagonal
entries have already canceled. No choice of shape in
advance by the physical labs is implied.

Weight the logarithms of the three ordinary sizes and
$`H_t`$ by the displayed probabilities. The result exceeds $`(16/9)\,\ln\,3`$
by **more than 0.000020 nats**. The corresponding
leading coefficient in the enlarged model is about
$`0.52832629`$ bits per channel use per unit survival,
by [public pooling](unequal.md#revisits-and-the-rate).

## The interval of thresholds and the failure outside it

In one orientation use factors $`U-k Q,C-l V`$ with
the notation of the weighted proof. Sum the crossed
charges of all outcomes and divide by 28,224. The other
orientation has the same value by construction.
On $`6\le k,l\le20`$ the resulting expression is
affine separately in each variable. In the ordinary
shapes all nonzero conditional incidences are at least
$`1/4`$. A light cell of the positive coherent operator
has row fraction $`5/123`$ and column fraction $`1/2`$.
A heavy cell has fractions $`12/41`$ and $`1/2`$. In each
negative operator the fractions on the support are at
least $`1/2`$. The signs in the positive parts are therefore
fixed throughout the box, including the zero entries.

| $`(k,l)`$ | Total charge |
| --- | ---: |
| $`(6,6)`$ | $`-1837/2429280`$ |
| $`(6,20)`$ or $`(20,6)`$ | $`-617951/1214640`$ |
| $`(20,20)`$ | $`-103267/2429280`$ |
| $`(6.8,6.8)`$ | $`-27029/485856`$ |
| $`(5,5)`$ | $`186533/2429280`$ |
| $`(25,25)`$ | $`896543/2429280`$ |

Negativity at all four corners proves the statement.
Every ordered tree must have a nonpositive total for each
choice with both thresholds at least $`8/3`$, by separate
concavity and the root values. The last two rows exclude
the indicated flagged measurement, including any refinement
realizing the same single-Kraus outcomes. Each refinement
of a rank-one Choi matrix is proportional to it and the
charges scale with that same factor. A different measurement
on the original state remains possible.

## Checks and earlier controls

Run [the checker](../checks/merge.py) with
`python3 -BS checks/merge.py`. The checker takes
the phase average by its exact character condition, checks
all matrix elements on the local supports, compares all
four incidence masses, recomputes the entropies by rational
log intervals and checks both orientations. It also includes
a first trial with $`t=4/5`$
and probabilities $`(727,89,97,332)/1245`$. That trial gives
$`2.818600683\ldots`$ bits and passes 6.8 but fails at six.

At threshold 6.8 two complete diagonal lists have positive
charges $`29/63`$ and $`32/81`$. The first is the [seven and eight construction](pool.md#what-can-go-wrong-with-a-complete-list).
For the second, take a two-by-three rectangle, a three-by-three
square missing the first two diagonal entries, and a two-by-four
rectangle in physical proportions $`22,28,31`$ out of 81.
Averaging their lengths and their squared degree sums divided
by length gives $`64/9`$ and $`16/3`$ respectively. The same
orientation and relabeling proof gives completeness. For
the [cyclic test](ordered.md#recheck-and-adverse-weights)
the conditional charges are $`3/4`$ on acceptance and
$`-48/35`$ on rejection, with auxiliary probabilities $`4/25`$
and $`21/25`$. The physical frequencies remain $`1/4,3/4`$.
The [six-cell failure](ordered.md#recheck-and-adverse-weights)
of the flat proof passes the new price. A further test
uses a line of six cells with three weights $`1/6+u`$ and
three weights $`1/6-u`$ at Alice, with the order reversed
for Bob. The checker uses $`u=0.04,0.049`$ in both
orientations. No numerical optimizer is required.

An [independent calculation](cancellation.md)
with the $`4/5`$ prototype recovers the same pair cancellations
and gives another exact mixture. Its stronger converse is
particularly useful here. With the two axes at threshold
$`5.8`$, any complete ordered list built out of ordinary
common-loss matching projectors of any size, the merged
collections just specified at any $`t\ge0`$ with **all**
their prescribed pair cancellations, and arbitrary zero-yield
product outcomes has mean score at most $`633979/225000`$
bits. This leaves other cancellation schemes open.
