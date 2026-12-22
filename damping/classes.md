# How many rectangles must a coherent decoder connect?

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

Two [one-survivor blocks](pool.md#threshold-and-matched-strategy)
give Bob a pair of positions, one in each block. Think of them
as a cell in an eight-by-eight grid. After Alice's first
announcement, divide each axis into three parts of sizes
$`3,3,2`$. Bob can group the nine rectangles into classes,
project onto a class and announce it while keeping every
superposition within that class intact.

How much can this leave for distillation? We allow an arbitrary
first instrument at Alice. The partitions and grouping can depend
on her announcement. After Bob's projection we allow joint
processing of many pairs, even by [completely PPT-preserving
operations](sector.md). The laboratories have no preshared
entanglement and no access to the losses.

* With **seven or more** nonempty classes, independent balanced
  processing is optimal. It earns $`Y_0=(2/3)\log_2 18`$ ebits per
  pair by local operations and classical communication (LOCC).
  Even a coherent redistribution of dimensions $`9+4`$ into
  $`7+6`$ within the union of two rectangles cannot help if the
  other seven rectangles stay separate.
* With **six** classes the upper bound is
  $`\log_2(675/2)/3=2.7995812306\ldots`$ ebits per pair. The
  corresponding high-loss coefficient is at most $`0.524921481`$.
  The [six-class construction](groups.md#the-split-that-survives)
  attains the rate with separable operations (SEP).
* With **five** classes the comparison here gives less than
  $`\log_2 7`$ for 6,947 of the 6,951 groupings. For the remaining
  four, its maximum is about $`2.81868540549`$, above the
  three-rail threshold $`(16/9)\log_2 3`$. This number measures
  the looseness of the bound. The [refinement using the
  losses](groups.md#why-the-five-class-exception-disappears)
  excludes all four.

All logarithms below use base two. The calculations classify
the first information bound even for fewer classes. For the
operational conclusions at four classes see [the full
classification](groups.md).

## A projection need not actually have been made

Fix the grouping after Alice speaks. Consider a local protocol
that returns a state on each branch. Refine the outcomes so
that each local map on a branch has a single Kraus operator,
and call the branches counted toward the yield *credited*.
If Bob's accumulated operator on every credited branch vanishes
outside a single class, he can project onto classes first and
run the protocol ignoring the result. Each credited output and
its probability stay the same. The class may differ across
branches. This argument allows later interactions and overlapping
effects within a class. One way to find such a grouping is to
connect rectangles that meet the same credited Bob support and
take connected components.

More generally, at one such branch write the unnormalized
purification as $`\sum_{e,z}v_{ez}|e\rangle`$. Here $`e`$ is the
original loss and $`v_{ez}`$ is the contribution from input cells
in class $`z`$. It suffices that at each $`e`$ at most one of the
vectors $`v_{ez}`$ be nonzero. Tracing the loss then deletes all
cross terms between classes even without the inserted projection.
This allows the contributing class to depend on the loss.

A weaker hypothesis gives a bound with an extra term when
the score is positive reverse coherent information. Suppose
Bob's accumulated **effect** on a credited branch is block
diagonal across classes. Its output vectors from different
classes are orthogonal on Bob's side. Inserting the projection
and keeping its flag $`Z`$ preserves the branch probability.
Averaging over the flag gives the original marginals of Alice
and the environment. For the normalized branch the original
signed score $`S(A)-S(E)`$ therefore exceeds the average signed
score after projection by the signed difference

```math
 I(Z;A)-I(Z;E).
```

Here the mutual informations use the projected ensemble with its
actual probabilities. For a score clipped at zero, add at most
the positive part of this difference times the branch probability
to the projected bound. Indeed clipping each projected score can
only increase its average. Since $`I(Z;A)\le H(Z)`$, one may also
charge $`H(Z\mid E)`$ or its upper bound after measuring the
environment in the original loss basis. This estimate requires
the stated orthogonality on Bob's side.

## The bound and its sharpness as a comparison

Let $`S`$ denote the pair of occupied triples, $`X`$ the surviving
cell and $`Z`$ its class. Condition throughout on one Alice report.
The [site-sign simulation](information.md#coherent-inputs-and-the-first-alice-outcome)
lets us keep orthogonal labels for the triples even when the
actual Alice filter maps them to overlapping vectors. The prior
on $`S`$ can be arbitrary. Given $`S`$, the nine cells of its
occupied grid are equiprobable. The [local-type
comparison](information.md#proof-with-local-types) bounds the
distillation rate averaged over the projection by
$`I(S;X\mid Z)`$. Its proof uses regularized relative entropy
to separable states and includes the PPT continuation.

Number rectangles from 0 to 8 in row order. Let $`d_i`$ be the
area of rectangle $`i`$ and $`h_i`$ the number of occupied cells
there, called hits. If the triples have part counts $`a,b`$, then
$`h_{3j+k}=a_j b_k`$ for $`j,k\in\{0,1,2\}`$. Each count vector
sums to three and has entries bounded by $`(3,3,2)`$. There are
nine choices on each axis and 81 patterns in all.

Choose a positive vector $`q`$ of nine weights. In class $`z`$
write $`q_z=\sum_{i\in z}q_i`$ and $`g_z=\sum_{i\in z}h_i`$.
Predict each cell of rectangle $`i\in z`$ with probability
$`q_i/(d_iq_z)`$. The mean negative log of this prediction
bounds $`H(X\mid Z)`$ from above. Given $`S,z`$ the entropy is
exactly $`\log g_z`$ on a visited class. Subtract and average
over the nine hits to obtain

```math
\begin{aligned}
 I(S;X\mid Z) &\le \tfrac19\max_h \log P(h,q),\\
 P(h,q) &= \frac{\prod_z\prod_{i\in z}(d_i q_z/q_i)^{h_i}}
                    {\prod_z g_z^{g_z}} .
\end{aligned}
\quad\text{(1)}
```

Use $`0^0=1`$. The bound before taking the maximum is the
prior average of $`(\log P)/9`$. For any law on counts choose
uniform words at those counts. Site symmetry gives equal
probabilities within a rectangle. Thus $`q=\mathrm{𝔼}h`$
predicts the true conditional cell law and the average gives
exactly the information comparison. Omit zero-probability
rectangles in this identity. These priors are physical. A
diagonal Alice filter with squared entries proportional to the
word probabilities can be completed by its independent site
permutations on both axes. Each word visits every image equally
often, so a common normalization makes the effect sum identity.
Alice reports the permutation and Bob relabels his sites.

For uniform words with one occupation per part on each axis,
$`h=\mathbf 1`$, the comparison equals $`Y_0`$ for every grouping.
Bob can refine to individual rectangles to attain that rate.
The comparison is concave in the prior because
$`H(X\mid Z)`$ is concave and $`H(X\mid S,Z)`$ is linear.
Differentiating at the balanced prior toward pattern $`h`$
gives $`(\log P(h,\mathbf 1))/9-Y_0`$. All cell probabilities
are positive at the starting point, and the derivative of the
first entropy uses the balanced conditional predictions.
Consequently the all-ones predictor decides exactly when the
maximum comparison equals $`Y_0`$.

| Classes | Groupings | Maximum equals the balanced rate | Maximum above three rails |
| ---: | ---: | ---: | ---: |
| 9 | 1 | 1 | 0 |
| 8 | 36 | 36 | 0 |
| 7 | 462 | 462 | 0 |
| 6 | 2,646 | 2,270 | 0 |
| 5 | 6,951 | 2,623 | 4 |
| 4 | 7,770 | 448 | 48 |
| 3 | 3,025 | 14 | 362 |
| 2 | 255 | 0 | 217 |
| 1 | 1 | 0 | 1 |

The last two columns count groupings according to their
**information comparison**. For each grouping with at least six
classes, one can choose $`q=a\otimes b`$ with both factors
drawn from $`(5,5,5),(6,5,4),(5,6,4)`$ so that $`8P\le675^3`$
on every pattern. For equality at six, take the classes
$`\{0\},\{1\},\{2\},\{3,7\},\{4,8\},\{5,6\}`$. Keep the second
axis balanced. Use $`(1,1,1)`$ on the first with probability
$`4/5`$ and $`(1,2,0)`$ otherwise. Each class has the same
number of hits in both cases. In (1), at the mean hit vector
both patterns give $`P=(675/2)^3`$.

The four exceptions at five classes are equivalent under
interchanging the two long parts on either axis. A representative is

```math
 \{0\},\quad \{1,2\},\quad \{3,6\},\quad \{4,8\},\quad \{5,7\}.
\quad\text{(2)}
```

Start balanced. With probability $`t`$ change the first axis
alone to $`(1,2,0)`$, with the same probability change the second
alone, and otherwise keep both balanced. The class totals again
stay fixed. Use the mean hit table

```math
 q=\begin{pmatrix}
 1&1+t&1-t\\
 1+t&1+2t&1\\
 1-t&1&1-2t
 \end{pmatrix},
 \qquad t=\frac{105-\sqrt{8137}}{76}.
```

For either change the ratio of its product in (1) to the
balanced product is

```math
 \frac{27(1-t)(1-2t)}{8(1+t)(1+2t)}=1
```

by $`19-105t+38t^2=0`$. The two opposite changes to
$`(1,0,2)`$ give reciprocal ratios. The remaining 76 ratios
are strictly smaller by the interval checks below. The maximum
in (1) therefore equals the average for this prior. The exact
maximum of the comparison is

```math
 Y_0-\tfrac19\log\big((1-t^2)^2(1-4t^2)\big).
```

Even the simpler prior with $`t=1/5`$ gives a comparison above
the target. The stronger [component test](groups.md#components-and-the-certificate)
retains additional information that this comparison discards.

### Scaling and verification

Alice may start with a joint operation on any finite bank.
Bob projects each pair once, choosing which fresh pair to use
next, its partitions and its grouping from Alice's announcement
and the previous class reports. Given all words and a complete
class transcript, the survivors are independent uniform draws
from the indicated hits on each pair. Apply the product of
the predictors for that transcript. Conditional on all words
and the previous reports, the next pair still has nine
equiprobable hits before its projection. Averaging its charge
therefore gives (1), so the bounds add even for correlated
words and joint PPT continuation. The same insertion argument
applies if just one class transcript contributes per original
loss at each credited refined output. The projection rule
must be fixed before the subsequent interactions.

Run [the integer checks](../checks/classes.py) with
`python3 -B checks/classes.py` from the repository root.
The program enumerates the 21,147 set partitions, testing
one representative per orbit under axis exchange and the two
long-part swaps. It counts each orbit with its full size.
For (2) the rational bracket $`0.1946668 < t < 0.1946669`$
suffices for all ratios outside the five ties.

For other cases a floating-point iteration can suggest a
positive integer predictor or an integer prior. Every upper
test uses integer products on all 81 patterns, comparing with
$`7^9`$ at five classes or $`3^{16}`$ below five. Each asserted
excess uses a lower bound on the actual prior average. To
enclose natural logarithms the program reduces by powers of
two and sums the first 23 terms of
$`2\mathop{\mathrm{atanh}}\nolimits x`$ with
$`0\le x\le1/3`$. Before rounding, the tail is below
$`10^{-20}`$. The integer bounds include the rounding of every
term. Acceptance depends on these checks independently of the
floating-point proposals.
