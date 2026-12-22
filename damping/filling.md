# What steering toward a longer part can buy

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

**Sharp result.** In the [eight-site experiment](steering.md),
allow an arbitrary adaptive prefix of local filters on the
original pair before the following announcement. Alice assigns
the three occupied sites on each axis to different parts of
sizes $`2,3,3`$. She fills the remaining slots uniformly and
reports the two partitions, preserving the occupied labels.
The assignments can depend arbitrarily on her **whole** word
and every earlier report. Even with unrestricted joint
distillation afterward, the best yield is

```math
\frac{2}{3}\,\log_2 18
                   =2.77995000096\ldots
```

ebits per pair. The [weighted trials](steering.md) with
$`h=1`$ use uniform filling. The two repairs with $`h< 1`$
bias the unused site and require the [relaxed bound
(8)](#how-far-must-a-repair-go).
The result also holds when only the probability of putting
each unused site into *some* long part is fixed. Below we
give the precise condition, a quantitative cost of escaping
it and the bank extension.

On the prefix Alice uses diagonal filters in the original
basis up to isometries, with arbitrary unequal weights.
**Bob can use arbitrary quantum operations.** There is no
requirement that he read the part numbers or even retain the
original site basis. For the matching lower bound he does
read them by projection. The proof also works with a complete
list of product operators as prefix, under the same column
and filling hypotheses. It uses a restriction on a *later*
Alice instrument. It gives no verdict on arbitrary local
decisions before and instead of that instrument.

## The more general statement

Take $`t`$ one-survivor blocks. For block $`i`$ let $`n_i`$ be the
number of sites, $`k_i`$ the number occupied, $`r_i=\lfloor n_i/k_i\rfloor`$
and $`\ell_i=n_i-r_i k_i`$. Use balanced parts, $`\ell_i`$ of
size $`r_i+1`$ and the others of size $`r_i`$. Call the former
long. Assume

```math
\sum_{i:\ell_i>0}1/r_i\le1. \quad\text{(1)}
```

On each prefix path and each original word $`S`$, let
$`\pi(P\mid S)`$ be Alice's squared response weights on ordered
partitions $`P`$. They sum to one and only allow transversals,
one occupied site in each part. A positive square root per
announced partition suffices. There is no private record of
the assignment or filling in the construction. Additional
Kraus paths may be resolved in the proof. For each $`y\notin S_i`$
require the marginal

```math
\Pr_\pi\{y\text{ in a long part on axis }i\mid S\}
                   =\frac{r_i\ell_i}{n_i-k_i}. \quad\text{(2)}
```

Ignore axes with no unused site. One can even prescribe
different marginals for different $`S,i,y`$, provided they
do not change across prefix paths. The assignments can be
correlated across axes and the filling need not be independent.
We will also quantify a relaxation of (2).

Use nats in the proof. With $`c_i=\ln(1+1/r_i)`$ the optimum
under (1) and (2) is

```math
\sum_i\left(\ln\,r_i+\frac{\ell_i}{k_i}c_i\right). \quad\text{(3)}
```

For the variant with other prescribed marginals we assert
the upper bound. Independent uniform partitions with complete
local projectors on Bob's side attain (3) under (2), by
[the balanced construction](pool.md#threshold-and-matched-strategy).
The exponent or rank of an individual pure output need
not equal its entropy.

## A cost for a nonuniform array

For any probability vector $`p`$ set $`W(p)=(\sum_j\sqrt{p_j})^2`$.
For an integer $`r\ge1`$ and $`c=\ln(1+1/r)`$,

```math
H(p)\le\,\ln\,r+c[W(p)-r]. \quad\text{(4)}
```

This follows also from [Sakai and Iwata, equation (64)
and Theorem 5](https://arxiv.org/pdf/1602.04577#page=15)
at order one half. Their norm is $`W`$. Here we include
a short proof. Put $`v_j=\sqrt{p_j}/\sum\sqrt{p}`$. Then
$`\sum p_j/v_j=W(p)`$, with zeros omitted. By log-sum,
$`H(p)-cW(p)\le\,\ln\sum_j\exp(-c/v_j)`$. The maximum of this
sum on a simplex occurs at equal positive entries, allowing
zeros. Indeed at a maximum the positive entries have equal
derivatives. If two differ, with reciprocals $`z< w`$, equality
of derivatives gives $`c=2\,\ln(w/z)/(w-z)`$. For
$`f(v)=\exp(-c/v)`$ the sum of the two ratios $`f''/f'`$ is
$`c(z^2+w^2)-2(z+w)>0`$ by $`u>\tanh u`$ for $`u=\ln(w/z)>0`$.
The derivatives are equal and positive, contradicting a
maximum along the transfer between these two entries.
Of the integer values $`m e^{-cm}`$ the largest are at $`r`$
and $`r+1`$ by consecutive ratios. This proves (4). Compare
[the one-coordinate estimate](forests.md#an-integer-sensitive-inequality).

Let $`q`$ be any array of probabilities on one part from each
axis. For a long axis put

```math
R_i=\sum_{x_{-i}}\left(\sum_{x_i}\sqrt{q_x}\right)^2 .
```

Bound the entropy once by the log of the box size and once
for each long axis by taking that axis last in the chain
rule, using (4) conditionally, with log sizes on all other
axes. Give that last bound weight $`1/r_i`$ and the remainder
to the box bound. Condition (1) makes this a convex combination.
Since $`\ln(r_i+1)=\ln\,r_i+c_i`$, the result is

```math
H(q)\le\sum_i\,\ln\,r_i+
                   \sum_{i\ \mathrm{long}}\frac{c_i}{r_i}(R_i-1). \quad\text{(5)}
```

Here long refers to the **selected** part. For example on
a three-by-three square the two conditional estimates have
weight one half each. Equality holds on both the uniform
square and the uniform six-cycle. Dropping the integrality
in (4) loses the sharp result.

## Applying the cost using impossible inputs

As in [the original pool](pool.md), the history has labels $`(S,x,e)`$ with $`x_i\in S_i`$
and $`e_i=S_i\setminus\{x_i\}`$. The history count is
$`Z=\prod_i[\binom{n_i}{k_i}k_i]`$. Initially every squared amplitude is
$`1/Z`$. Write $`a(S),b(x)`$ for the squared column norms on
a refined prefix. Completeness means

```math
\sum_{\mathrm{prefix}}a(S)b(y)=1 \quad\text{(6)}
```

on **every** pair of local labels, including impossible ones.
A stopped path can be completed by a dummy partition with
uniform filling and zero credit. Resolve discards at the
point where the stated Alice column condition still holds.

At given prefix, $`P`$ and loss $`e`$, the survivor lies in
the one part per axis that avoids the losses. For each $`x`$
in this box let $`S_x=e\cup x`$ componentwise and put
$`z_x=a(S_x)\pi(P\mid S_x)`$. Alice's labels are orthogonal
and the mass is $`\sum z_x b(x)/Z`$. At positive mass,
$`q`$ in (5) is proportional to $`z_x b(x)`$. Its entropy
bounds the entanglement of the pure vector at that loss,
since Bob's reduced state is a mixture of pure columns
with these probabilities, even if the columns overlap.
The loss is conditioned on only in the proof.

This ensemble also bounds any joint completely PPT-preserving
continuation, including ordinary local distillation. For
each pure vector the separable mixture in its Schmidt basis
costs its entropy in relative entropy. Average these comparisons
by joint convexity, matching all flags. Relative entropy
cannot increase through the continuation. A separable
comparator becomes PPT, hence passes a rank-$`K`$ maximally
entangled target test with probability at most $`1/K`$ by
the transposed swap. At overlap $`F`$ this costs at least
$`F\,\ln\,K-\ln\,2`$. The argument applies to products and joint
banks, with vanishing error for a fixed rate. For the mean
positive reverse information itself use convexity and the
same pure ensemble. No supply of entanglement is assumed.

Multiply $`R_i-1`$ by the unnormalized mass before division
by $`Z`$. It is the sum over ordered pairs of distinct cells
$`x,y`$ differing only on axis $`i`$ of
$`\sqrt{z_x b(x)z_y b(y)}`$. Pair both orders and use the
arithmetic-geometric mean inequality to upper bound this
sum by

```math
\sum_{x,y}z_x b(y). \quad\text{(7)}
```

Each crossed term has $`y_i\notin(S_x)_i`$. Conversely
fix $`S`$, $`y_{-i}\in S_{-i}`$ and $`y_i\notin S_i`$. For
any transversal $`P`$ with $`y_i`$ in a long part, $`x_i`$ must
be the **unique** representative of $`S_i`$ in that part.
This specifies $`x`$, the whole loss and exactly one term
of (7), including when the other cell has zero amplitude.
Thus the coefficient of $`a(S)b(y)`$ after summing over
$`P`$ is precisely (2). Equation (6) now pays for **all**
these terms. There are $`(n_i-k_i)/k_i`$ such pairs per
original history on axis $`i`$. Multiply by (2) and
$`c_i/r_i`$ to get $`\ell_i c_i/k_i`$, proving (3).
The fixed nonuniform version uses the same count after
summing over $`y_i`$, since the long parts hold $`r_i\ell_i`$
unused sites on every transversal.

## How far must a repair go?

At a fixed crossed input on axis $`i`$, average its actual
long-part probability over prefixes with weights $`a(S)b(y)`$.
Average again uniformly over all those crossed inputs. Call
the answer $`L_i`$. Without any filling assumption the upper
bound becomes

```math
\sum_i\,\ln\,r_i+
           \sum_i\frac{c_i}{r_i}\frac{n_i-k_i}{k_i}L_i. \quad\text{(8)}
```

This holds even if the choices are strongly correlated
and depth dependent. On the two eight-site blocks the
baseline has $`L_1=L_2=4/5`$. A leading win requires

```math
\frac{L_1+L_2}{2}>
     \frac{3}{5\,\ln(3/2)}\left(\frac{16}{9}\,\ln\,3-2\,\ln\,2\right). \quad\text{(9)}
```

The right side is $`0.8387318278\ldots`$. The average uses *impossible* inputs. The actual frequency
of long outcomes on the physical signals can differ. Whether
steering the unused sites can meet that condition while
preserving the needed entropy is a separate question.

## Banks and a limit of the argument

Take a bank of disjoint groups each satisfying (1). Alice
may process the entire bank jointly before the final
transversal report. It suffices that on every prefix the
original column weights on **one** side factor across
groups. For example Bob may repeatedly return to any
previously opened pair, with only classical information
between his pairs. Here allow arbitrary joint Alice
assignments and enforce (2) on every original word of
the bank. When Bob's weight factors, condition in (5)
on $`e,P`$ and the whole prefix, bound joint entropy by
the sum of group entropies, and use (7) in each marginal.
Indeed the marginal weights on a group are proportional to

```math
b_G(x_G)\sum_{x_{-G}} z_{x_G,x_{-G}} b_{-G}(x_{-G}).
```

The crossed sum in the group then expands into exactly
(7) with the outside labels unchanged. If instead $`z`$
factors, interchange the two factors in this calculation.
That alternative requires factorization **including**
Alice's last report. Use a fixed grouping, or choose
the groups from the prefix subject to the same hypotheses
and a common bound on each axis. The count in (7) is
unchanged. Arbitrary subsequent collective distillation
remains covered.

For wholly joint weights we cannot simply add conditional
estimates on more axes. On $`t`$ long parts of size $`r+1`$,
take $`q`$ uniform where the sum of the coordinates modulo
$`r+1`$ is nonzero. Then $`H(q)=(t-1)\,\ln(r+1)+\ln\,r`$ and
each $`R_i=r`$. Equation (5) fails by $`(t/r-1)\,\ln(1+1/r)`$
when $`t>r`$. This is a feasible single branch with fixed
loss by local projections and completion, **not** an
improvement on the whole tree. For $`t=3,r=2`$ it excludes
that direct extension of the proof. For instance take fixed
losses and three specified long parts, disjoint from the
losses. Alice can filter onto the words obtained by adding
the allowed triples of survivors and Bob can retain those
cells. A uniform transversal announcement can then give
the specified parts, putting the two losses into the other
parts on each axis. All chosen words have the same nonzero
weight on that announcement.
