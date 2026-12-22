# A double can leave the same sign

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

On a triple of five-site, two-excitation one-count successes, the
[ordered upper bound](triple.md) of **2.746125 nats** survives the
following change. Bob can use any coupled effect diagonal in one product
of balanced two-site mode bases, and Alice can use any coupled effect
diagonal in the original occupied words. Only the **accumulated input
effects on credited individual Kraus paths** matter. The bases can be
chosen after an initial Alice report. The weights in the two laboratories
can have zeros and arbitrary correlations among the three signals.
Neither speaker's return depth is bounded. More generally, only a
condition on the relative signs of two loss contributions is needed.

There is a second bound of **$`\ln(917/64)=2.662224\ldots`$ nats** which
allows unequal sign weights at both laboratories, even when the first
comparison fails. On one specified signal, at each loss triple, permit
at most two ordinary survivor alternatives **plus the rotated double**.
The other signals can have all alternatives. This bound even permits
different bases on every credited path of a complete separable
instrument. A further test uses the fraction of the local trace
excluded by the loss, without any restriction on the number of
alternatives.

Use positive reverse coherent information for the opening
case with Alice diagonal in original sites. More generally,
choose an eligible sender on each path as in (1) below,
with arbitrary rejection. No auxiliary entanglement is supplied. The
general fixed-mode question with arbitrary weights at both laboratories
and no further conditions remains open here.

## Physical labels

On one success the normalized purification is

```math
\frac1{\sqrt{20}}\sum_{S=\{i,j\},\,i < j}
      |S\rangle\big(|i,j\rangle+|j,i\rangle\big)
```

in order Alice, Bob, loss. In the original damping experiment the
probability of that count is $`2v(1-v)`$ at survival $`v`$. Use the tensor
cube conditioned on these counts, with common normalization
$`1/\sqrt{8000}`$. Choose disjoint pairs per signal and an orthonormal
basis with both site magnitudes $`1/\sqrt 2`$ on each pair. Leave the
singletons alone. Use the same mode columns $`U`$ on Bob and the loss,
and their conjugates on singly occupied pairs at Alice. Leave a
double occupation on Alice unchanged. This only changes coordinates.
For the two-site state $`|01\rangle+|10\rangle`$, the off-diagonal
coefficients vanish by unitarity and equal magnitudes. Each diagonal
coefficient is $`\overline{2U_{0i}U_{1i}}`$ of modulus one. A single
occupation goes to just one of Bob and the loss, where the conjugate
choice at Alice makes its transformed labels agree. See the
[local calculation](basis.md).

Thus a history still consists of a mode pair $`T`$ and a survivor
$`x\in T`$. Its loss $`e`$ is the other mode **except** for a rotated
double $`T`$, when $`e=x`$. For a specified sign $`e`$ of such a pair the
possible survivors are $`e`$ from the double and the three modes outside
its pair from $`\{e,x\}`$. For a singleton loss the four ordinary
alternatives remain. Any two labels determine the third. At loss 0
of the rotated pair 01 both survivors 0 and 2 are candidates, and
**both** hit 02.

Use capital $`T,X,E`$ for triples of these labels. For a refined path
write $`\alpha_T,\beta_x`$ for the squared column norms of its local
maps in these bases. Put

```math
p=\sum_{T,x\in T}\alpha_T\beta_x,
```

with incidences coordinatewise, and use the normalized law on these
hits when $`p > 0`$. If the sender's accumulated effect is diagonal in
its mode basis, the probability is $`p/8000`$ and the signed score is
at most

```math
H(W)-H(E),\qquad
   W=\begin{cases}T&\text{Bob sends (reverse)},\\
                   X&\text{Alice sends (forward)}.\end{cases}
\quad\text{(1)}
```

In particular the original-site Alice condition in the opening result
is for **reverse** credit. Forward credit requires Alice's effect
diagonal in the transformed words.

To check (1), restore the sender's orthogonal columns by isometry.
At fixed sender and loss the opposite label is unique, proving the
mass assertion. The signed score equals the conditional entropy of
the sender given the loss in the purification. For each pair encode
a mode by $`(1,0)`$ or $`(1,1)`$ in $`ℤ_4\timesℤ_2`$ and
a double by $`(2,0)`$. Use just the count for singletons and zeros
for empty groups. These codes distinguish words and satisfy
$`[T]=[X]+[E]`$, including the sign retained in a double. Average
characters on sender and loss with equal signs for reverse, opposite
signs for forward. This cannot decrease conditional entropy by
concavity and unitary invariance. The blocks indexed by $`W`$ are pure
and orthogonal. The loss marginal is diagonal because the sender
and $`W`$ fix the loss. This gives (1) even with arbitrary columns
at the receiving laboratory. Convexity of the clipped negative
conditional entropy allows coarsening when the credited refinements
qualify.

## Restoring ordinary losses

Let $`E^0`$ use ordinary removal on **all** pairs, keeping the very
same hit weights. The sufficient condition for the first result is

```math
H(E)\ge H(E^0).
\quad\text{(2)}
```

There is a local test. Restore ordinary removal one rotated pair
at a time. At the pair in question fix the current losses of the
other two signals. At signs $`+,-`$ let $`O_+,O_-`$ be the masses from
ordinary extensions and $`D_+,D_-`$ the masses from the double, charged
by surviving sign. The two current masses are $`O_++D_+,O_-+D_-`$.
Restoring ordinary removal interchanges just the two $`D`$ terms.
It preserves their combined mass. If

```math
(O_+-O_-)(D_+-D_-)\le 0,
\quad\text{(3)}
```

the absolute difference cannot decrease upon restoration. Hence
entropy cannot increase. Test (3) on each such slice in any one
order of restoration. Zero masses cause no difficulty. An exact
aggregate entropy comparison in (2) also suffices.

In particular on **each** rotated pair, **either** of these conditions
is enough, with the choice allowed to vary by pair and by path.

* Alice's $`\alpha`$ is unchanged under exchanging the signs on a
  single occupation of that pair, all other labels fixed. This
  equates the $`O`$ masses because the survivor there is outside
  the pair. Every Alice effect diagonal in the original occupied
  words has this property by the equal moduli of $`U`$.
* Bob's $`\beta`$ is unchanged under that sign swap. This equates the
  $`D`$ masses. In particular an original-site diagonal Bob effect
  has this property for the forward comparison.

These conditions work in any order. They only require squared norms,
so they include receiving maps with nonorthogonal columns. When
either holds on every pair, restoring the ordinary loss rule just
permutes the histogram. The proof does not replace the physical
loss by an accessible flag.

For clarity, the previously proved input used now is the
[ordered comparison](triple.md#one-cut-of-three-signals) and its
[exchange of sender](senders.md#interchanging-the-two-labels).
Its price on the lists $`\alpha,\beta`$ is

```math
P=.061\|\alpha\|_1\|\beta\|_1+1.68925p+.021p_C+.0082p_R
       +.0025(G_1+G_2).
```

Here $`R`$ is signal one, $`C`$ the other two, $`p_R,p_C`$ keep only
their respective incidences. At a crossing of row word $`T_R`$ and
column survivor $`j`$, let $`A,Q`$ be the total Alice weight there on
that row and the part also containing $`j`$ in its column. Let $`C',V`$
be Bob's total on that column and the part also hitting the row.
Sum $`fg-(-f)_+(-g)_+`$ with $`f=A-14.5Q,\ g=C'-6V`$ for $`G_1`$.
Exchange axes and thresholds for $`G_2`$. That theorem proves
$`P\ge p[H(W)-H(E^0)]_+`$ for either $`W`$ on **arbitrary lists**.
It is applied to the ordinary comparison throughout. Its single-loss
argument need never hold for the physical $`E`$.

Fix the mode bases for the entire tree, or choose them on the report
of an initial Alice instrument before Bob acts. At each subsequent
split the acting party's squared column norms divide entrywise by
completeness even if intermediate maps mix modes. The other list
stays fixed. Separate concavity and homogeneity thus bound the sum
of child prices by the parent's. The price is nonnegative even
on discarded paths. At uniform Bob, both $`G`$ sums are nonpositive
for any starting Alice weights, and the initial price divided by
hit mass is at most

```math
.061(125/8)+1.68925+.021(5/2)+.0082(25/4)=21969/8000.
```

On that first Alice report the hit mass is eight times her effect's
trace, independent of the chosen basis. Summing over reports proves
the first result under (2), with arbitrary return depth.
For general fixed-mode leaves an additional allowance is exactly
sufficient in the amount

```math
\sum_{\mathrm{credited}}\frac{p}{8000}[H(E^0)-H(E)]_+.
```

A mean reaching $`\frac52\ln 3`$ requires this quantity to exceed
.00040572 nats. This necessary condition is a bound on the possible
extra credit, not an assertion that the extra credit can be achieved.

## A second price for unequal signs

This argument instead permits choosing the mode bases separately on
each credited refinement of a **complete separable instrument**. No
order is needed. Fix one row signal across all leaves. At every
positive loss triple $`e`$ consider only histories of positive hit
mass inducing that loss. Count their distinct ordinary surviving
modes on the row, omitting the survivor from a rotated double on
that row. Assume this count is at most two. This is a condition
on the joint support at the loss, not a separate rank condition
on either lab. The two alternatives can change with the full loss.

Use $`Y`$ for the sender label and $`W`$ for the other label as in (1).
Let $`z_w`$ be the other weights, $`t_y`$ the sender weights,
$`B=\sum_y t_y`$ and $`s_w=\sum_{y\sim w}t_y`$, with $`\sim`$ requiring
all incidences. Let $`r_w`$ be the sum retaining just the row
incidence. Write

```math
D_w=\frac{16}{175}(.3 B+r_w),\qquad
  M=917/64 .
```

We claim on each such loss

```math
\sum_{y\text{ active at }e}
                       \frac{t_y}{D_{w(e,y)}}\le M.
\quad\text{(4)}
```

Only the coefficient of $`B`$ is multiplied by .3. To verify,
normalize $`B`$ to one and omit the common $`16/175`$ in denominators.

* In reverse let $`u`$ be the survivor marginal at the loss mode
  on the row. For a double the row sum is at least $`u`$ and this
  term contributes at most $`u/(.3+u)`$. For an ordinary survivor
  $`i`$ of marginal $`v_i`$ the row sum is $`u+v_i`$. Since
  $`\sum v_i\le1-u`$ over at most two such modes, concavity and
  monotonicity give

```math
\frac{u}{.3+u}+\frac{1-u}{.8+.5u}\le1.31 .
```

* In forward let $`v`$ be the sum of sender row marginals on
  the at most two ordinary candidate words. The corresponding
  survivor sees at least its own word's marginal. The survivor
  of the double sees that double **and all the ordinary candidates**.
  If the double has marginal $`u`$, its contribution is at most
  $`u/(.3+u+v)\le(1-v)/1.3`$. Thus the sum is at most

```math
\frac{v}{.3+v/2}+\frac{1-v}{1.3}\le1.31 .
```

Missing candidates contribute zero. After clearing denominators,
the two differences are upward quadratics with discriminants
$`-4991/4000000`$ and $`-4991/6760000`$ respectively. This gives (4)
since $`1.31(175/16)=917/64`$.

Given $`e`$, apply log-sum to the conditional sender distribution
$`q_y`$ on its active histories, writing $`w=w(e,y)`$. Since
$`\max_{s > 0}s^{-1}\exp(-D/s)=1/(\exp(1)D)`$ for $`D > 0`$,

```math
H(Y\mid e)+\sum_y q_y\big[\ln(t_y/s_w)-D_w/s_w\big]
  \le\ln\sum_y(t_y/s_w)\exp(-D_w/s_w)\le\ln\,M-1 .
```

Average over losses. The logarithm term averages to $`-H(Y|W)`$.
The difference $`H(Y|E)-H(Y|W)=H(W)-H(E)`$ follows from the
uniqueness of any third label. This argument keeps every hit
on each word, including collisions. Multiplying through gives

```math
p[H(W)-H(E)]_+
   \le p(\ln\,M-1)
      +\frac{16}{175}\big(.3\|\alpha\|_1\|\beta\|_1+p_R\big).
\quad\text{(5)}
```

All terms on the right are nonnegative, so clipping is covered.

The three payments in (5) have fixed physical inputs across leaves.
The first uses the actual probability. The second uses the identity
on both input spaces. For $`p_R`$ retain the true row input, tracing
its loss, and use the identity at both laboratories for the other
two signals. Multiply this operator by 20 to undo normalization.
The identity is unchanged in mode coordinates. At a fixed row sender
and loss the other row label is unique. Diagonality of the sender's
full effect therefore makes this contraction exactly $`p_R`$, also
when direction varies. All three operators are positive on rejected
leaves. By completeness the totals of the respective unnormalized
terms are bounded by $`8000,125000,50000`$. Since
$`\frac{16}{175}(.3\cdot125/8+25/4)=1`$, the claimed bound $`\ln\,M`$
follows. It is below $`\frac52\ln\,3`$ by $`M^2 < 3^5`$.

## A trace test without a row restriction

Use the same proof with $`D_w=B/(125/8)`$, with the bases and direction
again allowed to vary by credited leaf. Let $`\gamma_e`$ be the fraction
of sender trace on labels active at loss $`e`$. The right side of (4)
can now be $`(125/8)\gamma_e`$. Consequently on leaves credited with
strictly positive information, summing the signed comparison gives
the upper bound

```math
\ln(125/8)-(\ln(125/8)-1)p_{\rm discard}
    -\sum_{\mathrm{credited}}\frac p{8000}\sum_e
                      \Pr(E=e)\ln(1/\gamma_e).
\quad\text{(6)}
```

Here $`p_{\rm discard}`$ is actual discarded probability and the loss
law is conditional on that leaf. A loss with zero mass is omitted.
If each $`\gamma_e\le399/400`$, the resulting mean is at most
$`\ln((125/8)(399/400))=2.746369\ldots < \frac52\ln\,3`$.
For reverse credit a sufficient condition is a single signal with
**every** survivor marginal at least $`1/400`$ of Bob's trace, since
each row loss excludes one survivor mode. The signal can vary by
leaf. More generally, a mean reaching the target requires the two
deductions in (6) together to be below .002342 nats. The prices
(5), (6) and the ordered price give different tests. A choice of
the cheapest price on each leaf need not be payable at the root.

## A failed lift and physical tests

In the experiment rotate 01 and 23 on every
signal with complex phases. Fix the spectator words to 04 and their
survivors to 0. On the row allow only 01 and 02 and survivors 0
and 2, all with unit weight. The mass is three. At row loss 0 the
double candidate always survives the independent retention of the
[ordinary proof](triple.md#keeping-every-hit), and the 02 candidate
survives with probability $`1/2`$ and new weight two. At row loss 2
only 02 is available and is kept with probability $`1/2`$ and new
weight two. All crossed terms vanish. In the expected table sum
the product from 02 against 0 is now charged an extra half of
$`.061+.021`$. The true price is $`108407/20000`$, the proposed sum
$`109227/20000`$. This disproves the direct price comparison. The
actual signed reverse information here is zero.

Run `python3 -B checks/double.py` from the repository root with NumPy available.
The [checker](../checks/double.py) uses one numerical thread. It verifies the
two rational discriminants, threshold squares and price error,
constructs local complex lifts with double phases, and contracts
the accepting Kraus maps against the 8,000 original histories.
For each local accepting weight $`w`$ the complementary rejection
uses weight $`1-w`$ in the same basis. Alice acts first, Bob on her
acceptance. The three probabilities are checked including both
rejections. The following weights describe individual complete
tests, with all unspecified weights zero.

* Bob uses $`\{0,2,4\}^3`$ except 222. The weight is one half if
  exactly two modes are 4 and one otherwise.
* Site Alice uses $`\{01,02,03,12,13,04,14\}^3`$ except $`(04)^3`$,
  in original sites. Aligned Alice instead uses $`\{01,02,04\}^3`$
  except $`(02)^3`$ in modes. In both cases the weight is one half
  for exactly one 01 and one otherwise. Opposed Alice swaps 0 and
  1 in the aligned mode filter.

These lists couple all three signals at both labs. The displayed
scores are numerical reduced-state tests, in nats before clipping.
The last column concerns the entropy bound in (1).

| Alice | $`p`$ | Reverse | Forward | $`H(E^0)-H(E)`$ |
| --- | ---: | ---: | ---: | ---: |
| Site | 394.875 | .51038254 | −1.53874422 | 0 |
| Aligned | 87.75 | .13054861 | −.11704829 | 1.06334501 |
| Opposed | 17.75 | 1.22093433 | 1.22093433 | −1.94833028 |

For site Alice the signed upper estimate exceeds the true reverse
score by .00498922. For aligned Alice the ordinary substitution
even gives the wrong sign, and (5) applies despite that failure.
The experiments check the distinctions used in the proof. They
do not show an advantage over the three-rail benchmark.
