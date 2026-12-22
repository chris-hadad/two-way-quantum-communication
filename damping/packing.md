# When a complete product list can reach the transpose bound

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

The hidden type is a real cost. Once the disagreement word
is resolved, a complete list of product Kraus operators can
reach the same asymptotic rate as PPT processing for the
[linear projections](linear.md) and for the [adaptive parity
experiment](adaptive.md). The same method gives the exact
SEP and PPT rates for the state left in the [last two sectors
of the local decoder](local.md#a-two-sector-operation).

For clarity, a separable operation (SEP) here is a
trace-preserving sum of product Kraus maps. The indices of
that sum need not be available by any sequence of local
decisions. We count all product inputs, even pairs of
labels that can never occur. Every rank in the construction
is obtained with a complete list. No successful trial is
renormalized after the fact.

## A sampling rule

Consider a source with $`Z`$ equally likely physical basis pairs.
It is a mixture over hidden labels. Each physical pair
determines **one** hidden label, so the supports of the
different vectors are disjoint in this basis. For a fixed
hidden label its alternatives form a normalized vector
with equal positive amplitudes. They form a matching because
a local label on either side determines the alternative
at that fixed hidden label. We use sets of alternatives
where every crossing between **different** alternatives
is impossible in the whole source. Suppose a group of
local relabelings preserves the state and is transitive
on physical pairs.

Choose a random nonempty finite set $`S`$ of these alternatives
at a common hidden label, with all relabelings included.
Sample two independent uniform elements $`i,j`$ from $`S`$.
Let $`P(a,b)`$ be the probability to obtain Alice's label
from $`i`$ and Bob's from $`j`$. Suppose for a real $`R\ge1`$
that

```math
R P(a,b)\le 1/Z
```

with equality on every physical pair. Then there is a
complete separable operation producing a maximally entangled
state of rank at least $`R/2`$ on **every physical outcome**.

Indeed with $`d=|S|`$ the physical probability is
$`\mathrm{𝔼}(1/d)=1/R`$. Use rank one if $`R<2`$. Otherwise
put $`m=1+\lfloor R/2\rfloor`$. Reweight the law of sets by
$`(1-1/d)\mathbf1_{d\ge m}`$ and normalize by its mean $`W`$.
Since on $`d< m`$ one has $`1-1/d\le(m-2)/d`$,

```math
W\ge1-(m-1)/R\ge1/2 .
```

Take a uniform $`m`$-subset of the reweighted set. For each
outcome of this draw with probability $`\lambda`$ include
the product of the two local projectors on the selected
labels, with squared scale $`Z\lambda/m`$. Relabel each
side to the common indices. Only the $`m`$ matching pairs
are physical, all at the same hidden label. This gives
the claimed rank and actual outcome probability $`\lambda`$.

Every physical pair has total diagonal effect one by
transitivity and the total of $`m`$ such pairs per projector.
For an impossible pair the two draws are distinct.
The probability under sampling without replacement divides
the original probability by $`1-1/d`$ on eligible sets.
This cancels the reweighting, so the total diagonal cost
is at most $`Z(m-1)P(a,b)/W\le1`$. Complete all remaining
deficits with individual basis product projections followed
by a fixed product output. Those terms have zero source
probability. This is the [distinct sampling method](tight.md#sampling-the-codes)
with a distribution chosen for the orientations.

**Why disjointness matters.** As a failure test take the
uniform mixture of the four vectors
$`3^{-1/2}\sum_{i\ne h}|i,i\rangle`$ for $`h=1,2,3,4`$.
Using their four triples as sets would satisfy the sampling
price with $`Z=4,R=3`$. The draw probabilities are $`1/12`$
on the diagonal and $`1/18`$ off it. But the vectors span
all four product diagonal kets since $`J_4-I_4`$ is invertible.
Every product operator mapping their span into a fixed
entangled line would have to kill every such ket, violating
completeness. Each diagonal pair belongs to three different
components. The physical examples below avoid this defect.

## A joint law for two orientation strings

For a nonempty set $`A`$ of binary strings of length $`m`$
let $`K_{xy}=z^{|x+y|}`$ with $`0\le z\le1`$. Suppose the
row sums over $`A`$ have common value $`W_A`$. This holds
on any translate of a binary linear code, and on any
fixed Hamming weight. One can choose a random nonempty
subset $`D`$ of $`A`$ so that two independent uniform draws
from it have joint probabilities

```math
\frac{K_{xy}}{|A|W_A}.
\quad\text{(1)}
```

In one coordinate use the identity

```math
\begin{pmatrix}1&z\\z&1\end{pmatrix}
   = zJ_2+(1-z)I_2 .
```

Expand the product and the singletons in each identity.
Restriction to $`A`$ gives a sum of terms
$`c_D\mathbf1_D\mathbf1_D^\top`$ with nonnegative coefficients.
Choose $`D`$ with probability $`c_D|D|^2/(|A|W_A)`$.
The probabilities sum to one by summing the entries.
The group actions used below preserve this law or can
be averaged into it.

## Mixed losses on any orientation code

Take $`m`$ mixed five-hit positions with allowed common
orientations in an affine set $`A`$. The uniforms and the
hidden labels are those of [the fixed-word calculation](linear.md#exact-conditional-overlap).
Use (1) with $`z=9/16`$. For each position fix a uniform
mixed loss. In either quadrant the nine alternatives
avoid its two lost sites on that side. The occupied and
surviving labels jointly recover the unique loss by set
difference. For each orientation
in $`D`$ take all products of two-by-two squares in those
three-by-three boards. Use independent uniform choices
of the two rows and two columns per position and quadrant.
For all orientations using the same quadrant at a position,
use the **same square**. The resulting set has size
$`4^m |D|`$. Each off-diagonal crossing is impossible because
a cell at another alternative of the same loss differs
on a site where the word has only its own survivor and
the two sites forbidden by that loss.

For one coordinate at fixed Alice orientation, there are
576 Alice labels and four hits each. The local relabelings
are transitive on each of the following profiles at fixed
ordered orientations. The counts and the conditional
probability of the crossed profile in a two-draw experiment
are

| Relation | Count per Alice label | Probability |
| --- | ---: | ---: |
| Same quadrant, both sites hit | 4 | $`1/4`$ |
| Same quadrant, one site hit | 8 | $`1/2`$ |
| Same quadrant, neither hit | 4 | $`1/4`$ |
| Opposite quadrant, both sites missed | 9 | $`1`$ |

The probabilities in the first three rows are conditional
on equal orientations, the last on opposite orientations.
The first three count coincidences in the shared square.
For the last row the opposite singleton belongs to the
fixed loss on both axes. In a pair of orientation strings
at distance $`j`$ it follows that the probability of each
represented local product input is

```math
\frac{(9/16)^j}{|A|W_A}
             \frac1{(576\cdot16)^{m-j}(576\cdot9)^j}.
```

The desired price is exact with $`Z=|A|(576\cdot4)^m`$
and $`R=4^m W_A`$. Within-half site permutations and
simultaneous half interchanges at positions of a code
difference are transitive on physical pairs. Apply the
sampling rule, obtaining the PPT factor within **one bit
over the entire bank**. Independent singleton inputs of
known locations give their full factor sixteen and may
be tensored in. This result conditions on the word in
the comparison. If the reports provide a guess, implement
the complete operation selected by the guess and charge
every error, as for the original PPT protocol.

## A hidden bit held at one end or the other

For $`W(d,p)`$ of [the local calculation](local.md#a-two-sector-operation),
use Bob's bit flip to write the second-sector label as
$`j`$ instead of $`1-j`$. At $`n`$ copies project on $`k`$
second-sector positions **by total only**. The mean
frequency tends to $`p`$. The two labs have the same
sector string $`x`$ coherently. By controlled reordering
they factor out a rank-$`d^{n-k}`$ pair. The remaining
hidden string $`u`$ is uniform over $`2^n`$ choices. Alice
holds its entries on zeroes of $`x`$ and Bob the entries
on ones. The normalized mixture is over the vectors

```math
|A|^{-1/2}\sum_{x\in A}
              |x,u_{x^c}\rangle_A |x,u_x\rangle_B ,
       \qquad A=\{x:|x|=k\}.
```

The subscript on $`u`$ indexes positions. Every physical
pair determines its $`u`$. A crossing between different
words has different orientations on the two sides and
is impossible.

Use (1) with $`z=1/\sqrt2`$ and a uniform hidden string.
The set for the sampling rule consists just of the
alternatives in $`D`$ at this hidden string. For $`x,y`$
at distance $`2j`$, Alice's label at $`x`$ and Bob's at $`y`$
specify $`n-j`$ different bits of $`u`$, with $`j`$ positions
specified twice. Inconsistent assignments cost zero.
Each consistent crossing has probability

```math
\frac{2^{-j}}{|A|W_A}\,2^{-(n-j)}
                    =\frac{1}{|A|2^n W_A}.
```

The missing $`j`$ bits are essential in this count. Arbitrary
position permutations and common bit flips of the hidden
labels at individual sites are local relabelings and act
transitively. This gives $`Z=|A|2^n`$ and $`R=W_A`$.
Including the factored ranks, the SEP construction achieves
at least half of

```math
R_k=d^{n-k}\sum_{j=0}^{\min(k,n-k)}
              \binom{k}{j}\binom{n-k}{j}2^{-j}.
\quad\text{(2)}
```

For the upper bound at this type use the transpose norm
of the **actual** normalized state. On equal sector bits
the residual single-site block has norm one. On unequal
bits the cross term is a partial transpose of the two
coherent alternatives averaged over $`u_i`$. It maps the
empty pair of bit labels to
$`(|0,0\rangle+|1,1\rangle)/2`$ or vice versa, hence has
trace norm $`1/\sqrt2`$. In the full matrix, transposition
interchanges Bob's two sector strings. Different ordered
pairs of sector strings have orthogonal domains and
orthogonal ranges. Summing their block norms gives
exactly (2), with the factored dimension included.

This also gives an upper bound **before** the projection.
The positive input is bounded by $`n+1`$ times its pinching
by Alice's type projectors, by Cauchy-Schwarz. First
restrict to typical types in the purification, changing
any overlap by $`o(1)`$, then pay the polynomial factor.
Atypical types must not be charged that factor without
first checking the tail. The swap bound and the SEP
construction now give identical asymptotic rates,

```math
\begin{aligned}
 C(d,p)={}&(1-p)\log_2 d\\
 &+\max_{0\le t\le\min(p,1-p)}
    \left[p h_2(t/p)+(1-p)h_2(t/(1-p))-t\right].
 \end{aligned}
\quad\text{(3)}
```

Use the continuous convention at the endpoints. The largest
term in (2) controls the exponential rate by the binomial
type bounds, with polynomially many terms. In the interior
the maximizer solves $`(p-t)(1-p-t)=2t^2`$. Products of a
fixed finite number of such public classes use one
typical projection and one sampling loss per class.

In the canonical local procedure with $`p=1/5`$ at the
column choice, the whole rate through that prefix is bounded
above and attained under SEP by replacing the residual
two-sector step with (3). It is

```math
[19+2(1+(8+5 C(2,1/5))/9)]/9
                      =2.7001818687\ldots .
```

At row weight $`1/36`$ the corresponding value is
$`2.6652736383\ldots`$. Use the original probabilities of
each unresolved branch, with one additional Bell pair
only on the column branch. The code accounts for the different probabilities of the branches before the last measurement. The local two-sector rule gives slightly less. The
same prefix cannot itself produce an asymptotic separation
between SEP and PPT. Whether ordinary local operations
can order the masks or attain their rate remains open.
