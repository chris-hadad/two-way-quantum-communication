# How many survivors of the same word can point in one direction?

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

Use [the measured pair](tight.md) and a complete separable
decoder on $`n`$ pairs. Bob can coherently merge exponentially many
survivor strings. There is still a bound if few of those strings
are alternatives for any **one occupied word**. The comparison
also applies to nonorthogonal vectors with no exact coincidences.

For a refined branch $`j`$ write $`a_S=A_j|S\rangle`$,
$`c_x=\overline{B_j|x\rangle}`$ on the entire bank. Normalize each
nonzero vector separately, writing a hat, and leave a zero vector
zero. Let $`H(S)`$ be the survivor strings compatible with $`S`$.
Define

```math
\chi_{j,S}=\left\|\sum_{x\in H(S)}
              |\hat c_x\rangle\langle\hat c_x|\right\|_\infty .
```

This is the largest eigenvalue of the normalized Bob Gram matrix
restricted to $`H(S)`$. For example, if every column maps to a
multiple of one basis vector, $`\chi_{j,S}`$ is the greatest
number of nonzero columns in that set assigned to the same
basis vector. Ignore $`S`$ with $`a_S=0`$ and branches with
zero target overlap. A sufficient condition ruling out a rate
above $`C`$ is $`\max_{j,S}\chi_{j,S}=2^{o(n)}`$, where

```math
C=\frac{4\log_2 8+4\log_2(28/5)+\log_2(112/15)}9
   =2.76024129279\ldots.
```

The [matching diagonal lists](sharpness.md) give the exact
rate and strong-converse exponent under this uniform condition.
The upper bound holds after arbitrary interaction and local basis changes
under the condition on the **composite** maps. In fact a weighted
mean suffices. The first [test](#negative-entries-with-a-useful-output)
has $`\chi_{j,S}\le1`$ on contributing rows and makes a genuine
negative contribution in [the sign test](signs.md). The
[second](#a-joint-measurement-at-a-competitive-output-size)
allows arbitrary Alice maps with a large coherent Bob measurement
at a dimension between the physical target and the PPT threshold.

## A weighted condition on every separable decoder

Condition on the public class string $`g\in\{4,5\}^n`$.
Restrict a decoder to that input even if it never reads the flag.
The bit is a relabeling. There are $`L^n`$ equally likely words,
$`L=1152`$, each with $`h_g=\prod_i g_i`$ hits in $`32^n`$
cells. A loss type string $`t`$ refines the 5 positions into
$`M,D`$ according to the original weights $`4/5,1/5`$.
Neither symbol is supplied to the decoder. Let $`f_t`$ be its
conditional overlap on the normalized component with a fixed
rank-$`K`$ target. Define $`Z_t`$ as the product of $`8,28/5,112/15`$
for $`4,M,D`$, respectively.

Use the nonnegative [two-quadrant table](comparison.md#the-two-quadrants),
written $`W_g(S,y)`$ for the product table on the bank.
At four hits the table is one everywhere. At five hits it is
one throughout the majority quadrant. In the opposite quadrant
use three on the singleton, zero on cells differing from it in
exactly one coordinate, one elsewhere. Each row sums to
$`\omega_g`$, the product of 32 and 28 for four and five hits.
This table only prices diagonal inputs. It differs from the
operator $`W`$ in the [sign comparison](signs.md#a-comparator-which-is-indefinite-before-transpose).

For the strongest form put

```math
d_{j,S}=\sum_{x\in H(S)}
       |\langle\hat c_x,\hat a_S\rangle|^2\le\chi_{j,S}.
```

Write $`d=0`$ on any branches **known** to have zero overlap
on the source. Give each $`(g,S,y,j)`$ mass

```math
\frac{\Pr(g) W_g(S,y)}{L^n\omega_g}
               \|a_S\|^2\|c_y\|^2 .
\quad\text{(1)}
```

This is a probability measure because
$`\sum_j\|a_S\|^2\|c_y\|^2=1`$ including impossible inputs
and every failure. It is a mathematical price. The physical
transcript law can differ. Let $`\bar d`$ be the mean under
(1). For any $`z>0`$, the total overlap $`F`$ satisfies

```math
K\,\mathrm{𝔼}_t(f_t/Z_t)\le\bar d,\qquad
  F\le\Pr\{Z_t>z\}+\frac{z\,\bar d}{K}.
\quad\text{(2)}
```

The expectations over $`t`$ use $`(4,4,1)/9`$ independently.

To prove this, set $`b_y=\|c_y\|^2`$ and
$`v_{S,x}=|\langle\hat c_x,a_S\rangle|^2`$. At a fixed loss
$`e`$, let $`S_x=e\cup x`$ for every valid $`x\in I_e`$.
On that index set $`W_g(S_x,y)`$ is symmetric, entrywise
nonnegative, and dominates $`c_t\mathbf1\mathbf1^\top`$ in
positive semidefinite order with $`c_t=(3/4)^{\#D}`$.
Indeed four hits and mixed losses give an all-ones matrix.
For a mixed loss, a choice in the opposite quadrant avoids
both singleton coordinates of the first word. Same-half losses
give $`3I+(J_4-I)\otimes(J_4-I)`$ with eigenvalues $`12,0,4`$
on constants, single and double contrasts. These comparisons
tensor. Therefore for a branch,

```math
\begin{aligned}
 c_t\left|\sum_{x\in I_e}\langle c_x,a_{S_x}\rangle\right|^2
 &\le c_t\left(\sum_{x\in I_e}\sqrt{v_{S_x,x} b_x}\right)^2\\
 &\le \sum_{x,y\in I_e} W_g(S_x,y)
             \sqrt{v_{S_x,x} b_y\,v_{S_y,y} b_x}\\
 &\le \sum_{x\in I_e}\sum_y W_g(S_x,y)v_{S_x,x} b_y .
\end{aligned}
```

The last line pairs the two orders by the arithmetic and
geometric mean inequality. Sum over losses and branches at fixed
$`g`$, omitting any zero-overlap branches from both sides.
The left side becomes
$`L^n h_g K\mathrm{𝔼}_{t|g}(c_t f_t)`$ by the unnormalized
history formula. Each physical $`(S,x)`$ occurs at exactly one
loss, so the right side becomes $`L^n\omega_g`$ times the
conditional mean of $`d`$. Now $`Z_t=\omega_g/(h_g c_t)`$.
Average over $`g`$, then split at $`z`$ using $`0\le f_t\le1`$.

In particular, if $`\log_2 K/n\to r`$ and the overlap stays
bounded away from zero, (2) and the law of large numbers imply

```math
\liminf_n n^{-1}\log_2\bar d\ \ge\ r-C .
```

Use $`z=2^{n(C+\epsilon)}`$ and then let $`\epsilon\downarrow0`$.
Strictly beating $`16\log_2(3)/9`$ requires a cost exponent
above $`0.0574698`$ bits per measured pair. An analogous
statement on a bank of five-hit inputs uses their own conditional
law. Independent four-hit subsidies may instead be included
in the full $`g`$ calculation. The normalized column test must
then hold on the joint decoder. It need not survive substitution
of an unrelated resource. At one five-hit input, perfect rank six
would require $`\bar d\ge57/56`$ from (2). There is no general
upper bound of one on this mean.

## Negative entries with a useful output

The following LOCC control has rank four on every five-hit
outcome. Alice announces the orientation $`h`$ and Bob measures
the survivor quadrant. In the matching case the remaining
losses are mixed. On each axis Alice chooses uniformly one of
the two partitions into pairs separating the two occupied
majority sites. Bob reports the pair containing the survivor
on each axis. At fixed loss the unused occupied sites are
fixed, and each of the four choices in the two reported pairs
survives with equal amplitude. Alice separates these other
positions locally. The output has rank four. Bob's refined maps
have orthogonal nonzero columns. Alice's orientation report
has spent the coherence between the two orientations.

In the opposite case the singleton is the survivor. Alice can
measure and retain her majority rectangle $`P`$ as a private
label. Conditional on $`P`$, the singleton and Bob already share
rank sixteen. Index cells by $`(i,j)\in\{0,1\}^2\times\{0,1\}^2`$.
Use the real Hadamard $`H_{ij}=(-1)^{i\cdot j}`$. Bob's four
maps, labeled by $`q\in\{0,1\}^2`$, are

```math
B_q|i,j\rangle=\tfrac12 H_{ij}H_{qj}|i\rangle .
```

They sum to a complete measurement by Hadamard orthogonality.
He announces $`q`$. Alice uses the identical contraction on
her singleton and includes its orthogonal complementary
projection. Since $`B_q B_q^\top=I_4`$, the common success
output matrix from rank sixteen is $`I_4/4`$, of squared norm
$`1/4`$. Her complement has zero physical probability.
On that complement they prepare a product orthogonal to the
target. All steps act on full local registers and include
impossible inputs. On each active Alice word the only possible
Bob column of this quadrant is the singleton. Its restricted
Gram norm is one, while the full normalized Gram norm is four.

For the **whole** rank-four target effect $`F_4`$ on five hits,
consider the impossible part of
[the signed operator](signs.md#a-comparator-which-is-indefinite-before-transpose).
The matching-quadrant protocol has zero target amplitude
on impossible inputs because the compared survivors must
coincide in each of the reported pairs. In the opposite quadrant,
only a mismatch of columns $`j\ne k`$ at the same row $`i`$
can contribute. At fixed $`P,j,k`$, the target amplitude is
$`H_{ij}H_{ik}H_{qj}H_{qk}/8`$. Summing the outer products
over $`q`$ gives a matrix $`ss^\top/16`$ on the four rows
with $`s_i=H_{ij}H_{ik}`$ and $`\sum_i s_i=0`$.
Against $`J_4-I`$ this contributes $`-1/4`$.
There are twelve ordered mismatches for each of 72 rectangles,
so

```math
\mathop{\mathrm{Tr}}\nolimits (W_{\rm out}F_4)=-216=-3L/16 .
```

The physical part contributes $`4L+3L/4`$, using perfect mixed
overlap and the singleton target effect $`J_{16}/16`$ on
physical cells. Thus on $`n`$ repeated five-hit inputs with
target $`4^n`$, the negative contribution scaled by target
rank for the comparator $`(W/(28L))^{\otimes n}`$ equals
$`(19/28)^n-(73/112)^n`$. It vanishes despite the signed
violation. The restricted norm remains one by tensoring.

Keeping rank eight on four hits, this control yields
$`(4\cdot3+5\cdot2)/9=22/9`$ bits per measured pair.
[Public pooling](halves.md#transcript-and-rate)
gives leading coefficient $`3Y/16=11/24`$. It spends two
available bits on each same-half outcome to provide the
coherent control. It is below the ordinary pure response.

## A joint measurement at a competitive output size

Take $`n=11m`$, $`K=2^{31m}`$ and $`D=2^{24m}`$, so
$`KD=32^n`$. Randomly biject all survivor strings to pairs
$`(k,l)\in[K]\times[D]`$. For any thirty specified distinct
cells, the probability that all share the same $`k`$ is at most
$`K^{-29}`$ by sampling without replacement. There are at most
$`2304^n`$ occupied words over both public classes at a fixed
bit string, each with at most $`5^n`$ hits. Since

```math
2304^{11}5^{330}<2^{31\cdot29},
```

the union bound is less than one. Fix a bijection with at most
29 hits of each word in any one bin. This argument is existential
and makes no efficiency claim.

Bob relabels, applies a Walsh transform to $`l`$, then measures
only that register and reports $`q`$. His maps take each cell
to $`D^{-1/2}(-1)^{q\cdot l}|k\rangle`$. They are complete
on the whole alphabet. On the original uniform measured input
Bob's marginal is diagonal, so each $`q`$ has probability $`1/D`$.
The normalized Gram norm over all cells is $`D`$ on **every**
outcome, but on any one occupied word it is at most 29. For
arbitrary Alice maps and keeping Bob's register as the output,
even optimizing the entire response by Alice, (2) forces
overlap tending to zero at this target. The bound also allows
further operations preserving the stated composite norm condition.
The exponent $`31/11`$ is strictly above the physical target
and below the PPT threshold. This example tests a coherent
compression at that output size. It offers no rate from the
dimension alone.

As a contrary test, on five hits Bob can instead measure the entire
32-dimensional Walsh basis and both labs can prepare
$`|0,0\rangle`$. Retain the outcome and refine the discarded Alice
register in the word basis. Then $`d=5`$ on every contributing
word while the actual overlap is just $`1/K`$.

The [local replay](../checks/coherence.py) checks the table, the signed
control and the union-bound arithmetic for the existence of
the compression. Inequality (2) gives a necessary cost for a
win. Arbitrary separable channels can have large normalized
Gram norms even on a single word. Neither this comparison nor
the [rank-seven separation](seven.md) determines the unrestricted
asymptotic rate.
