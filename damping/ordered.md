# Any number of returns, with a condition only on Bob's last effect

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

For arbitrary diagonal final weights see [the subsequent theorem](unequal.md).
The flat case below still gives a smaller numerical upper bound.

Use nats unless stated otherwise. Take the [original pair](halves.md)
without specifying the first measurement. Allow finite protocols
of local operations and classical communication in either order,
including arbitrarily many returns to these two signals. Alice's
operations, intermediate filters and all local output isometries
are unrestricted. Resolve the final paths to individual Kraus
operators. On each credited path require Bob's **accumulated**
effect on the original 64 cells to be a nonnegative scalar
multiple of the projector onto a subset. The subsets may overlap
and the scalars need not match. We call these effects flat.
Equal acceptance probabilities alone are insufficient. A
rank-one projection onto an equal superposition of two cells
has equal diagonal entries there, but it mixes the cells.
No condition is imposed on discarded paths.

**Result.** The expected positive reverse coherent information
of the final paths satisfies

```math
Y\le\frac{7027}{3600}
                   <\frac{16}{9}\ln3 .                         \quad\text{(1)}
```

This is below 2.816061 bits per pair. The [independent partitions](pool.md#threshold-and-matched-strategy)
give 2.779950 bits rounded. The optimal value under this condition
remains open. Equation (1) rules out a gain over three rails to
first order under the stated procedure, since the coefficient
is $`3Y/(16\ln2)`$. Here the bank supplies the pairs in public order
and hashing may use many outputs with the same transcript. This
theorem is on one pair's processing. It does not constrain a
receiver acting jointly across many different pairs.

The condition holds, for example, for any adaptive sequence of
cell partitions on this pair, interleaved with arbitrary Alice
operations. A first bit of any form is possible. It also holds
for some sequences of nonuniform filters when their product
is flat. A separate [comparison](comparison.md) allows arbitrary
diagonal weights and long banks after a specific first bit.
An unrestricted distillation rate is a different question.

## Why the order of operations matters

A complete list of product projections can give more than the
target. To rule out a gain from local decisions we need a
quantity that respects **which laboratory acts next**. We
will count every local input, including a receiver cell that
could never have survived its paired occupied grid. The two
laboratories control different conditional distributions
on these inputs. A separately concave function of the two
can only decrease on average at each step. See the
[related classical principle](../REFERENCES.md#feedback-and-decoding).

Start in the proof with independent uniform local labels, Alice's
grid $`S=(S_1,S_2)`$ of triples and Bob's pair $`x=(i,j)`$. Include
the inputs that fail either incidence. At a prefix the two
normalized laws $`\alpha,\beta`$ are still independent. Indeed
on basis inputs their likelihoods are the diagonal entries of
the two accumulated positive effects. At each step only the law
of the acting party is updated, and the weighted mean of the
updated law equals the previous law. This needs full local
completeness, even on cells outside the occupied grid. It holds
also for quantum choices using nonorthogonal intermediate states.
All weights in this paragraph are for the auxiliary experiment.

Write $`p`$ for the probability of both incidences and $`F`$ for the
sum of their separate probabilities under these product laws.
For each triple $`T`$ and site $`j`$ set

```math
\begin{aligned}
 U&=\Pr_\alpha(S_1=T),&
 Q&=\Pr_\alpha(S_1=T,\ j\in S_2),\\
 C&=\Pr_\beta(X_2=j),&
 V&=\Pr_\beta(X_1\in T,\ X_2=j),\\
 f&=U-8Q,& d&=C-6V .
 \end{aligned}
```

Define

```math
G=\sum_{T,j}\{df-(-d)_+(-f)_+\}.                      \quad\text{(2)}
```

This function is concave and positively homogeneous separately
in each party's weights. At the root $`G=0`$, since both entries
are nonpositive. Consequently the mean at the leaves is at most
zero. In contrast $`p,F`$ are bilinear so their means are exactly
$`9/64,\,3/4`$. This is the only use of an ordering condition.
A complete list of product operators alone need not obey (2)'s
mean inequality. The [mixture with seven-edge terms](pool.md#what-can-go-wrong-with-a-complete-list)
is an example. The final check below gives its positive mean.

On a credited path the actual probability is its auxiliary
probability times $`p/(9/64)`$. The receiver columns are orthogonal
by the effect condition, and distinct losses are orthogonal
in the environment. After including Alice's actual column norms,
the signed classical bound from [site signs](comparison.md#reduction-to-positive-weights)
applies on the conditional incidence law. Write $`h`$ for the
positive part of $`H(X\mid E)-H(X\mid S)`$ on that law on credited
leaves, and zero otherwise. Take $`ph=0`$ at $`p=0`$.
Uncredited nondiagonal branches have no asserted physical
probability formula here. We use their auxiliary weights.
Convexity of the clipped negative conditional entropy covers
coarsenings when the credited refinements meet the hypothesis.

It suffices to prove at every leaf

```math
\begin{gathered}
 ph\le a+b p+t F+\lambda G,\\
 (a,b,t,\lambda)=(0.136,0.9315,0.010,0.020).
\end{gathered}                   \quad\text{(3)}
```

Then multiply the mean by $`64/9`$ to obtain (1). All constants
are exact decimals. For unnormalized local laws replace $`a`$
by $`a\|\alpha\|_1\|\beta\|_1`$ and use the corresponding bilinear
masses in $`p,F`$. Denote the price excluding $`bp`$ by $`P`$.

On a pair of point masses, $`G`$ is one when neither incidence
holds, $`-5`$ for just the first and $`-7`$ for just the second.
When both hold it vanishes. Hence $`P\ge0`$ at point masses
and equals $`a+2t=0.156`$ when both incidences hold. Since $`P`$
is superadditive separately in each law, the point-mass lower
bound is valid after summation. This settles all zero-credit
leaves, including leaves with no incidence. We keep this bound
only where necessary in the rest of the proof.

## Split at a loss without giving it to a laboratory

By homogeneity on a credited flat leaf take $`\beta`$ to be
one on the accepted set and zero elsewhere. Put
$`s_S=\sum_{x\in S}\beta_x`$, using $`x\in S`$ for both incidences.
Split Alice's weights over the $`s_S`$ possible choices equally
and group the pieces according to $`e=S\setminus x`$. Set aside
any $`S`$ with $`s_S=0`$ at nonnegative price. At a fixed $`e`$ write
$`z_x=\alpha_{e\cup x}/s_{e\cup x}`$ on the possible choices,
$`h_x=s_{e\cup x}`$, $`Z=\sum_x z_x h_x`$ and $`q_x=z_x h_x/Z`$.
The contribution to the signed entropy difference times $`p`$ is

```math
Z\,[H(q)-\sum_x q_x\ln h_x].                 \quad\text{(4)}
```

This is simply the entropy conditioned on the loss minus the
expected negative log probability of the survivor given its grid.
The latter uses all hits on the original grid, even those that
do not share this loss. We can sum (4) exactly, while separate
superadditivity allows lower bounds on the price of each piece.

Let $`C_e`$ be Bob's accepted cells disjoint from the two loss
sets. It is a bipartite graph on six free rows and six free
columns, possibly with isolated vertices. Include accepted cells
even at $`z_x=0`$. Put $`m=|C_e|`$. A component of positive mass
has $`1\le m\le36`$. For each $`x\in C_e`$, exactly one cell of $`C_e`$
is a hit on $`e\cup x`$, namely $`x`$ itself. Split Bob's weights
into this graph and its complement in the accepted set. The
latter part alone pays at least

```math
0.156\sum_x z_x(h_x-1)
```

by the point-mass argument. This is how multiple hits, including
those in the discarded rows and columns of the physical grid,
enter the price.

## Price of one row

Write $`c_j`$ for the degree of column $`j`$ in $`C_e`$. In a
nonempty row $`i`$, let $`I`$ be its set of columns and $`r=|I|`$.
The only Alice triple on the first axis for this row is
$`T=e_1\cup i`$. Its total weight is $`U=\sum_{j\in I}z_{ij}`$.
On columns outside $`I`$ and outside $`e_2`$ one has $`d=c_j`$ and
$`f=U`$. On $`e_2`$ one has $`d=0`$. On $`j\in I`$,
$`d=c_j-6\le0`$ and $`f=U-8z_{ij}`$. In particular (2) on a
present edge equals $`-(6-c_j)(U-8z_{ij})_+`$.
Let $`J\subseteq I`$ be the set with $`U>8z_{ij}`$. Define
$`\ell_j=(6-c_j)\mathbf{1}_{j\in J}`$. Expanding the row's
contribution to $`P`$ gives exactly $`\sum_{j\in I} z_{ij} A_{ij}`$,
where

```math
A_{ij}=a m + t(r+c_j)
         +\lambda\left(m-\sum_{v\in I}c_v
                        -\sum_{v\in I}\ell_v+8\ell_j\right).
 \quad\text{(5)}
```

The first two terms use $`m`$ available Bob inputs, of which
$`r`$ and $`c_j`$ give the two single incidences. The same price
works when the row has no Alice mass. The proof below permits
every choice of $`J`$, including some that no actual row realizes.

Subtracting the price from (4), dividing by $`Z`$ and applying
the log-sum inequality against $`q`$ proves (3) if, on every graph,

```math
\sum_{x\in C_e}\frac1{h_x}
     \exp\left(-\frac{A_x+0.156(h_x-1)}{h_x}\right)
                  \le \exp(b).
 \quad\text{(6)}
```

We check this even when each $`h_x`$ can be any real at least one.
The supremum of a summand with $`A_x=u`$ is

```math
g(u)=
 \begin{cases}
 e^{-u},&u\le1.156,\\
 e^{-1.156}/(u-0.156),&u>1.156 .
 \end{cases}
```

Differentiate in $`1/h_x`$ to obtain the two cases. No choice
optimized here is provided to either party.

## Finite certificate

Run [the checker](../checks/ordered.py) with Python and assertions on.
All 5,540 direct row tests and all 31 full degree profiles pass.
Here is the complete search and arithmetic specification.

* For $`m`$ other than seven and eight, list every row size $`r=1`$
  through six, and every sorted tuple of $`r`$ degrees in $`1,\ldots,6`$.
  The sum of those degrees is at most $`m`$ and the $`6-r`$ other
  columns each contribute at most six. For every $`m`$ in that
  interval and every $`J`$ evaluate (5). The row sum of $`g`$ is at
  most $`r e^b/m`$. Sum over rows.
* For seven and eight this last local inequality can fail. List
  all sorted positive column-degree tuples with sum $`m`$, length
  and maximum at most six. There are 13 and 18 respectively.
  Start with these residual degrees and six rows left. Choose any
  nonempty subset of columns with positive residual degree as
  the next row. Subtract one there and drop one row, rejecting
  any residual larger than the number of rows left. Stop at
  zero, so unused rows are allowed. Maximize the sum of the row
  bounds, using **original** degrees in (5) and allowing all $`J`$
  on each row. This recursion covers every graph up to row order
  and column naming. Every total is below $`e^b`$.
* Use units of $`10^{-3}`$ in (5) and Taylor terms through degree
  16 to lower bound each exponential of a nonnegative argument.
  Round each resulting upper bound on $`g`$ up in units of $`10^{-9}`$.
  Round the lower bound on $`e^b`$ down in the same units. The
  largest left bound is 2,538,165,416 units at degrees $`(4,4)`$
  with eight cells. The right bound is 2,538,313,794 units.
  Positive terms of the logarithm series for $`2\mathop{\mathrm{atanh}}\nolimits`$
  certify the strict final comparisons.

This proves (1). It is a finite certificate for an inequality
on the terminal laws of **every** permitted tree, without any
truncation of the number of messages. A solution for general
receiver weights would need to control more than the degrees
of the accepted set.

## Choosing and revisiting several groups

Take a finite bank of these successes, initially independently
prepared. Allow arbitrary joint Alice operations. Bob may choose
the next pair from previously untouched successes using public
information and may return at will to any previously opened pair.
His operations on different pairs must have separate quantum
registers and use only classical information between them.
Require that on each credited refined transcript each pair's
accumulated effect is flat. For simplicity put every success
in a pair or discard any unused ones by a completed local
measurement. Credit the positive reverse information on the
**whole** transcript output. The bound (1) applies per pair
on average, also for variable numbers of opened pairs, with
zero credit for the unused signals.

Here and for the next paragraph discarded signals can be
refined to fixed original survivor labels if untouched. A
discarded **whole path** can simply be priced at zero. A
previously measured pair set aside on an otherwise positive
path is still subject to the final refined-effect requirement.
No previously used signal is regrouped.

For the proof first run a classical experiment starting with
the physical uniform incident labels. Use the ratios of each
laboratory's successive squared column norms for its transitions,
with arbitrary completion at zero. These are honest transition
probabilities even for non-diagonal intermediate operators. On
a credited final path they give the actual probability and the
classical upper bound by the sign argument applied jointly.
On an uncredited path keep only their auxiliary interpretation.
Given all occupied grids and a transcript, the conditional loss
law is a product of local transitions from each grid to its losses
because the terminal Bob weight factors by the pairs selected on
that path. Relative entropy contraction from the grid law and the
product of its marginals to the corresponding loss laws therefore
gives

```math
H(S)-H(E)\le\sum_G[H(S_G)-H(E_G)].
```

Take the positive part on the left and the sum of positive parts
on the right. A fixed untouched survivor contributes zero to its
difference. Omitting such a measurement when the signal is
discarded can only reduce the average clipped score, by convexity.

At the public decision to open $`G`$, its survivor cell is still
uniform on the grid given that grid. The grid may have any prior.
All other labels have a conditional law given this grid and the
public prefix independent of the cell in $`G`$. In the classical
proof Alice can sample those other labels privately under this
law and simulate every transition outside Bob's interventions
on $`G`$. Thus the marginal experiment on $`G`$ is an ordered
two-party tree, including every revisit, with terminal Bob
weights as stipulated. Integrate the private sample out to retain
the actual public transcripts. For a nonuniform starting grid
prior (2) at the root is at most zero since $`C-6V< 0`$ for uniform
Bob cells, and the averages of $`p,F`$ are unchanged. This proves
(1) conditionally at every opening. Summing in expectation proves
the assertion. This strengthens the [one-intervention stream
bound](stream.md) in a different direction from allowing
arbitrary receiver weights.

## Which nonuniformity can change the comparison?

On one pair now permit arbitrary terminal diagonal weights
$`b_x`$ at Bob on a credited path. The classical upper estimate
still applies. Introduce a proof label $`J`$ by refining those
weights into positive multiples of flat indicators. One choice
uses their distinct positive values $`0< d_1<\cdots< d_l`$, with
$`d_0=0`$. Its $`j`$th subeffect is
$`(d_j-d_{j-1})\mathbf{1}_{b_x\ge d_j}`$, summing to $`b_x`$.
Bob could implement this extra step because his nonzero columns
are orthogonal. The refinement changes the information available.

In the classical law at this path the original signed score
minus the mean refined signed score equals

```math
I(S;J)-I(E;J)=I(X;J\mid E)-I(X;J\mid S).
```

Use the bijections of labels at fixed $`X`$ and the conditional
independence of $`J`$ given $`X`$. Thus any excess over (1) is at
most the actual probability weighted mean of the positive part
of the displayed difference on credited paths. One may also use
just $`I(X;J\mid E)`$ for an upper bound. This handles clipping by
applying the bound only where the original classical estimate
is positive and allowing the refined terms to be clipped above
their signed values.

In particular if $`b_x`$ is constant on the positive histories
at each fixed loss of the path, the extra information is zero,
even when the constants differ for disjoint losses. More generally
the level refinement has a realization by drawing uniformly in
$`[0,b_x]`$ and reporting just the interval index. For each $`e`$
compare that draw with the uniform distribution on $`[0,b^*_e]`$
where $`b^*_e`$ is the largest $`b_x`$ among positive histories at
that loss. Data processing and averaging relative entropy give

```math
I(X;J\mid E)\le\mathrm{𝔼}\ln(b^*_E/b_X).
```

A leading win requires more than $`(16/9)\ln3-7027/3600 =0.00114406\ldots`$ nats of mean excess on this test. A common
ratio bound of 1.001 within every such loss is insufficient,
since $`\ln(1.001)< 0.001`$. The [subsequent proof](unequal.md) rules out a leading win
even when this necessary condition is met.

## Recheck and adverse weights

[The second implementation](../checks/contrary.py) uses the six named
columns of a 36-bit adjacency matrix. For each sorted full
degree tuple it enumerates every subset of rows in each column.
The 234,312 matrices of size seven and 766,392 of size eight
satisfy the price. It uses a decimal evaluation as a regression,
with the rational program above providing the proof. It also
checks the asymmetric thresholds in (2) on the old complete
product list and the cyclic control. The former has
$`(64/9)\mathrm{𝔼} G=29/63>0`$, which violates the order requirement.
For a second check take two five-site, two-excitation sectors.
Alice projects onto the four pairs of identical words $`\{i,4\}`$
with $`0\le i< 4`$ in both blocks, using the same relabeling
normalization principle as in [the experiment](halves.md).
Bob accepts only $`(i,i)`$ for $`0\le i< 4`$. At acceptance both
losses are site 4, giving two bits, but acceptance has
probability $`1/4`$. At rejection the losses determine $`i`$ and
the cell. The mean is only half a bit. Under the auxiliary
independent laws the accepted branch has $`G=3/4`$ and its complementary
outcome $`G=-8/7`$ with auxiliary masses $`4/25,21/25`$.
Using the accepted branch by itself would be invalid.

Here is a failure of (3) with unrestricted weights. In zero-based
coordinates fix both losses to $`67`$ and the six candidate cells
$`(i,0)`$ with $`0\le i< 6`$. Alice's normalized auxiliary weights on
their corresponding grids are $`2/9`$ on the first three and $`1/9`$
on the last three. Bob uses $`1/12`$ on the first three cells and
$`1/4`$ on the rest. All other weights are zero. Local square roots
of these weights with complementary failure effects realize
this as a branch. Only the matched cells survive, and they have
a common loss. Direct counting gives

```math
\begin{gathered}
 p=5/36,\quad F=41/36,\quad G=-7/3,\\
 a+b p+t F+\lambda G=16567/72000 .
\end{gathered}
```

The six physical probabilities are $`2/15`$ three times and $`1/5`$
three times. Their entropy times $`p`$ is larger than the proposed
price by more than 0.01596 nats. This example breaks **that
pointwise inequality**. It does not beat either physical
benchmark and it does not disprove other averaged prices.

The example motivates [a different price](unequal.md#a-price-that-depends-on-order)
and a [separate argument for multiple hits](hits.md). These
cover every ratio of positive weights under the final
diagonal condition.
