# Why a complete linear report costs entanglement

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

Label the five sites by the five elements of the field
$`𝔽_5`$. Choose the bijection separately at each
position, before looking at the data. Bob returns the
**whole value** of $`T=MX`$ on the word X of surviving
names. In the [ordered experiment](counted.md), with
A the pairs, E the losses and R any joint separating
reply, we obtain in nats

```math
\boxed{\quad Y=H(X\mid E,T,R)
       \le n\ln(6)/2-.18\,\mathrm{rank}(M).\quad}
```

This includes correlated inputs, zero weights, redundant
rows and arbitrarily long reports. It costs **at least .18
nats per rank** against the best result when Bob stays
silent. A specific poorly chosen early reply may still be
worth improving. Measuring the complete syndrome and
then discarding part of its record still incurs this cost.
Bob can instead measure a function directly, or compute
the syndrome coherently, copy out the function and
uncompute the syndrome before measuring the function.
Every deterministic partition is a function of the
identity syndrome. [One such bit beats silence](threshold.md).

There are two effects to compare. A syndrome can shrink
the set of names compatible with the loss. Some rows may
stay intact, as in Section 6 of the [preprint](../paper/README.md).
The syndrome can also help Alice put the more likely survivor
on a larger side. We count
the remaining names and bound how much help she can get.
Both estimates use the same decomposition of the columns.

## Layers of columns

Put $`h=\ln(6)/2`$. Given A before the report, each pair
is oriented by an independent fair bit $`O_i`$. Alice knows
only A and T when she chooses R, so the reply changes
no orientation probabilities at fixed A and T. At a
specified loss and transcript, a survivor lies on the
side opposite the loss. Give it all names on that side,
even if other constraints forbid some. Every zero column
of M costs at most h in mean log support, since its
orientation is still fair and the two side sizes have
product at most six. Set those columns aside.

For the others build a chain of spans starting at zero.
Among the remaining columns choose a set maximizing size
divided by rank modulo the current span, breaking ties
by greater size. Enlarge the span by those columns. None
left over lies in the new span, since including it would
increase the ratio. This gives blocks $`B_j`$ of $`N_j`$
columns, rank increments $`r_j>0`$ and densities $`d_j=N_j/r_j`$.
The densities are nonincreasing. Otherwise two successive
blocks together would have beaten the first at its step.
Within a block, each subset U obeys
$`|U|\le d_j\,\mathrm{rank}(U)`$ in that quotient.
Use coordinates adapted to the chain. Write $`T_j`$ for
the $`r_j`$ output coordinates added at this step and $`W_j`$
for all names in later blocks. Given $`W_j`$, the equation
for $`T_j`$ constrains the current block alone, with fixed
offset. The ranks sum to the rank of M.

### Keeping several bases

In a block of rank r and density d, for each integer
$`1\le k\le d`$ we can draw a set K of $`kr`$ columns with
inclusion probability $`k/d`$ per site, satisfying
$`|K\cap U|\le k\,\mathrm{rank}(U)`$ for every U.
For $`k=1`$ this draws a basis. These are versions of
[matroid partition and uniform density](../REFERENCES.md#columns-and-public-decisions).

To see existence, consider vectors $`0\le z_i\le1`$
with $`z(U)\le k\,\mathrm{rank}(U)`$ and total $`kr`$.
The constant $`k/d`$ is feasible. The tight rank constraints
are closed under intersection and union by submodularity.
In a maximal chain from the empty to the full set each
successive difference has integer total. If it contains
a fractional entry it contains at least two. No tight
set separates them, since intersecting with the upper
chain member and taking the union with the lower would
extend the chain. A small transfer in either direction
is feasible. Thus every vertex is integral. Decompose
the constant point into vertices.

Such a K is a union of k disjoint bases. Here is the
exchange argument to guard against a greedy deletion
that strands parallel columns. Cover as many of K as
possible by disjoint independent sets of k colors.
For a column outside a given color, allow termination
if it is outside that span. Otherwise draw an arrow to
every column used with nonzero coefficient in its expansion
in that color. Start from all uncovered columns. A shortest
path to termination augments the coverage. Replace each
arrow's target by its source in the designated color
and add the last column to the terminating color. Within
each color the matrix on removed coordinates is triangular
with nonzero diagonal, since an arrow to a later removal
would shorten the path. Hence these replacements preserve
independence and span. If no termination is reachable, the
reachable columns D are spanned in each color by its members
in D. Any uncovered column would give
$`|D|>k\,\mathrm{rank}(D)`$, a contradiction.

## Counting compatible names

Use one block and suppress j. For side size m define
$`u=\cos(\pi/5)`$, $`v=\cos(2\pi/5)`$ and take the following
pairs in order from size one through four.

```math
(u_m,v_m)=(1,1),\quad(u,v),\quad(2u/3,2v/3),\quad(1/4,1/4).
```

Set

```math
c_m(d)=-\ln[(1+2u_m^d+2v_m^d)/5],\quad
 g_m(d)=\ln m-c_m(d)/d,\qquad a_m(d)=d g_m(d).
```

At fixed E, T, R and later names give each site an
independent uniform name on its known side. Its five
character averages have magnitudes $`1,u_m,u_m,v_m,v_m`$
in some order, by summing two roots of unity and using
complements. Character inversion bounds the probability
of the required block value above by the mean over
uniform frequencies of the product of the absolute
one-site factors. This product is the weighted geometric
mean over bases of the products on those bases raised
to d, by the inclusion probabilities. Apply Hölder.
On each basis the frequency evaluations are independent
and uniform. Multiplying by the total number of assignments
gives log support at most $`\sum_{i\in B_j}g_{m_i}(d)`$.
Read blocks in reverse order in the entropy chain and
ignore earlier equations. Alternatively, any basis is
determined given all other names, giving $`(N-r)\ln4`$.

## How much can the orientation bias help?

Let $`L_j`$ be the sum over the block of the expected
divergences of the individual bit posteriors at $`A,W_j,T`$
from a fair coin. We can include R there without change.
Define the entropy deficits

```math
D_j=\sum_{l\le j}r_l\ln 5-H(T_{\le j}\mid A,W_j),
 \qquad D_0=0.
```

These are nonnegative. For integer $`1\le k< d`$ we claim

```math
(1-k/d)L_j\le D_{j-1}-D_j+r_j\delta_k,
```

where

```math
\delta_k=\ln(1+2u^{2k}+2v^{2k})
 \quad\text{except that}\quad
 \delta_2=\ln 5-\frac32\ln 2.
```

Draw K independently of the experiment as above. Its k bases
are disjoint. Their choices may be dependent. Let U be its complement
in the block. Summed marginal divergences on U are at most
the joint one, whose mean is $`I(O_U;T\mid A,W_j)`$ by the
original fair product. The later outputs are fixed.
After revealing $`O_U`$, read $`T_j`$ first. In the entropy
of earlier outputs additionally reveal $`O_K`$. This gives
the earlier entropy in $`D_{j-1}`$ since the current block
is then known. It remains to show

```math
H(T_j\mid A,W_j,O_U)\ \ge\ r_j(\ln 5-\delta_k)
```

for each fixed K. This proves the claim after averaging
over the draw, since each site is omitted with probability
$`1-k/d`$.

Each retained fair bit contributes a column scaled by a
nonzero endpoint difference, up to translation. Parseval
gives the collision probability of their summed image
as the mean product of squared character magnitudes.
Use the same Hölder argument at density k with side
size two. The probability is at most
$`[(1+2u^{2k}+2v^{2k})/5]^{r_j}`$, which gives the entropy
bound by Jensen.

For $`k=2`$, use the second of the two disjoint bases
as coordinates. The output is $`Z+V`$ up to translation,
where $`H(Z)=r_j\ln 2`$ from the first basis and V is a vector
of independent fair bits independent of Z. In one coordinate
write $`p_i`$ for the probabilities of Z in cyclic order and
$`v_i=p_i+p_{i-1}`$. For one fresh bit the scalar identity is

```math
2H(Z+V)-2\ln 2-H(Z)=
 \sum_{i:p_i>0}p_i\ln\frac{p_i}{v_i v_{i+1}}\ge0,
 \qquad\sum_i v_i v_{i+1}=1-\sum_i p_i p_{i+2}.
```

Expand the entropies and apply log-sum. In the chain rule
for the vector sum, reveal both previous prefixes separately
and use this scalar estimate conditionally. This gives at
least $`r_j\ln 2+H(Z)/2`$ as required.

## The prices per rank

Choose the following coefficient C for each density.
At a shared endpoint use the same choice for equal densities.
Let $`d_*=51/14`$.

| Density | k | C |
| --- | ---: | ---: |
| 1 to 2 | use the basis count | 0 |
| 2 to $`d_*`$ | 1 | .63 |
| $`d_*`$ to 6 | 2 | 1.01 |
| 6 to 12 | 3 | 2 |
| 12 and above | $`\lfloor d/2\rfloor`$ | $`d/4`$ |

At positive price set $`t=C(d-k)`$. For bit probability p
and choice of side size m for the first endpoint, charge

```math
p\,a_m(d)+(1-p)a_{5-m}(d)-tD(p\Vert1/2).
```

Here the divergence is binary. Average over sites in the
block. The subtraction per rank is $`tL_j/N_j`$, so we can
pay it back by adding $`C\delta_k`$ per rank and
$`C(D_{j-1}-D_j)`$ per block. The latter terms sum to a
nonpositive number because the prices are nonincreasing.
This accounts also for earlier outputs that leak information
about later orientations.

The binary Gibbs inequality bounds the charged expression by

```math
F_m=t\ln[(e^{a_m/t}+e^{a_{5-m}/t})/2].
```

We need a bound $`dh-.18`$ including $`C\delta_k`$.
The [endpoint check](../checks/density.py) verifies both
choices of m up to complementation at 2, 6 and 12 for
each applicable finite interval. It compares exponentiated
quantities by integer powers on a 44-bit grid and a positive
series through degree 20 with geometric remainder.
At $`d_*`$ the ordinary calculation gives only .1786.
[The five-cycle calculation](line-price.md) supplies the
missing improvement using the actual translated bit.
It bounds the mean of the charged expression over outputs
of the syndrome. The pointwise Gibbs bound itself remains
unchanged. The two lower margins after this step are
0.181085 and 0.180878 nats per rank.
For fixed bit posteriors and choices of cut the charged
expression is convex in d, since each $`a_m`$ is a log of
a sum of exponentials of affine functions. Hold these
laws fixed when interpolating from the validated endpoints.

For $`d\le2`$ the pivot margin is at least $`2h-\ln4>.18`$.
For $`d\ge12`$ use $`t/d\ge d/8`$,

```math
C\delta_k\le(k+1)(.655^k+.096^k)<.74 .
```

Indeed $`u^2<.655`$, $`v^2<.096`$ and the last expression
decreases from $`k=6`$. The three values $`c_2,c_3,c_4`$
increase and exceed 1.38 at 12. We have
$`0\le g_3-g_2\le\ln(3/2)`$ by their formulas.
Using $`\ln\cosh x\le x^2/2`$ in the two Gibbs bounds,
their excess over $`dh`$, including $`C\delta_k`$, is at most

```math
-1.38+\ln^2(3/2)+.74,\qquad
 -12(h-\ln 2)-.69+\ln^2 4+.74
```

respectively for sizes two and one. Both are below $`-.18`$.
This covers all densities, completing the proof.

For example, a single nonzero linear checksum on any
number of flags loses at least .18 nats **in total**.
A rank fraction b gives at most $`y=(h-.18b)/\ln 2`$
ebits per flag, for leading slopes at most $`2y/5`$ and
$`\log_2(3)/8+y/4`$. Even rank zero misses three rails.
