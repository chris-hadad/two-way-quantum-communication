# A limit at every strength for overlapping products of marks

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

One joint diagonal measurement can contain all the triples on the
same signals. Their useful biases cannot simply be added. The
following bound holds for **every** positive measurement of the
form below, at arbitrary finite group size. This includes
likelihoods with zeros, opposite signs, interactions spanning every
division into groups and arbitrarily many different messages.

On each announced preparation of $`n`$ one-count flags, choose for
each Bob message $`s`$ a pair of marked sites on **each** axis. Write
$`f_{si}`$ for a permutation of $`(1,-1,0,0,0)`$ there. His conditional
probability given the survivor string is

```math
\begin{aligned}
 b_s(x)&=w_s(1+g_s(x)),\\
 g_s(x)&=\sum_{|J|=3}a_{sJ}\prod_{i\in J}f_{si}(x_i).
\end{aligned}
```

The coefficients may be any reals giving nonnegative probabilities
summing to one on every string. Marks may change with $`s`$ and with
the preparation. Within an outcome, all triples using an axis
share its marks. Use the [physical order](sharing.md) with any word
prior and stochastic crossing replies and allow arbitrary collective
distillation of the resulting flags. With nats throughout the proof,
put $`h=(\ln 6)/2`$, $`L=\ln(5/2)`$ and $`\alpha=\ln(3/2)`$.

**Theorem.** The yield $`Y`$ per group satisfies

```math
Y\le\min\{nL-0.00130n,\ nh+\alpha\}.
```

The first bound gives **less than 1.32006 ebits per success**,
below the $`5\log_2(3)/6=1.320802\ldots`$ required for an ordinary
leading gain. The second allows **at most a constant** total
gain over independent crossing, even if every triple contributes.
Thus for one such report on the growing bank the per-success
optimum tends to $`h/\ln 2`$ bits. For products of independently
specified reports on disjoint groups, add the separate bounds.
This last limit does not exclude a positive per-success gain
on repeating a fixed small group.

## Two tests on the same prior

Condition on the actual preparation. Let $`A`$ denote the occupied
word, $`X`$ its survivors and $`E`$ the other endpoints. Given $`A`$, $`X`$
is selected by independent fair coins, one per axis. Alice uses
$`A`$ and Bob's report $`S`$ to choose the crossing cuts $`R`$. Complete
discards with any such cuts for the upper estimate. The exact
continuation is $`Y=H(X|E,S,R)`$. The [initial information test](information.md)
gives $`Y\le I(A;X)=nL-D`$, with
$`D=D(P_X\Vert U)`$ for $`U`$ uniform on all $`5^n`$ strings.

There is also a direct proof for this application. Put $`W=(S,R)`$.
The survivor sides $`T`$ are determined both by $`(X,W)`$
and by $`(E,W)`$. Hence $`I(X;E|W)\ge H(T|W)`$.
Also $`H(T|W)\ge H(T|A,W)=H(X|A,W)`$.
It follows that

```math
\begin{aligned}
 Y&\le I(A;X|W)\\
  &=nL-D-I(A;S)-I(X;R|S).
\end{aligned}
```

The equality uses the message order. Thus if $`D\ge0.00130n`$
we already have the first bound. This costs the full initial
law, once. The second test will price the rank directly in the
remaining case. Its cost is not subtracted from the first.

Fix a nonzero report and omit its subscript. Under $`U`$, $`g`$ has
mean zero. Thus $`w_s`$ are probabilities summing to one, though
the physical report law may differ. On the entire sign cube the
multilinear cubic $`G(u)=\sum_J a_J\prod_{i\in J}u_i`$ has absolute
value at most one. All corners occur, and reversing every sign
negates $`G`$. Interpolation extends the bound to the whole real cube
$`[-1,1]^n`$. In particular $`\sum_J a_J^2\le1`$ by orthogonality on
the corners.

For a fixed $`A`$ write the two possible marks as $`z_i\pm d_i`$.
Let $`Z_i`$ be independent fair signs selecting them. Then

```math
\begin{aligned}
 m&=𝔼[g(X)|A]=G(z),\\
 c_i&=𝔼[Z_i g(X)|A]=d_i\partial_i G(z).
\end{aligned}
```

We have $`|z_i|\le1/2`$, $`|d_i|\le1`$, $`|m|\le1/8`$ and $`|c_i|\le1/4`$.
Indeed the derivatives on the cube are half differences bounded by
one, and are homogeneous quadratics. On this word and report the
posterior bias of each sign has magnitude $`|c_i|/(1+m)\le2/7`$.
Choosing the cuts adds no information about the orientation given
the word and report.

For bias $`b`$ in this range, even assigning the likelier endpoint to the
larger part, the best expected log size is $`h+\alpha b/2`$. A
singleton cut offers only $`(1+b)\ln2`$, strictly smaller. The
conditional entropy within the final box is at most its log size.
After multiplying by the true report masses $`w_s(1+m_s)`$,

```math
Y\le nh+\frac{\alpha}{2}\sum_s w_s 𝔼_A\sum_i |c_{si}|. \quad\text{(1)}
```

For any sign vector $`v`$, the odd part in $`t`$ of $`G(z+t d v)`$,
with componentwise products, is
$`t\sum_i v_i c_i+t^3G(dv)`$. At $`t=1`$ both this odd part
and $`G(dv)`$ have magnitude at most one. Choosing the signs of
the coefficients proves $`\sum_i|c_i|\le2`$ and the second bound.

## How much of the variance can bias individual choices?

Here is the sharper estimate needed on small and intermediate
groups. On each $`A`$ we will bound

```math
\sum_i c_i^2\le C_n 𝔼[g(X)^2|A]. \quad\text{(2)}
```

A coordinate can have zero, one or two marks among its endpoints.
Those with zero make any incident term vanish. In this section let $`m`$ now count the coordinates
with one mark. Choose signs so the factor is $`\pm(1+Z_i)/2`$.
On the others with two it is $`Z_i`$ up to sign. Split the cubic by
the exact subset of double-mark coordinates used. These pieces
are orthogonal on the orientation cube. Only pieces using zero
or one double can have a term of degree one in these signs,
the terms counted on the left.

With one specified double the remaining expression has the form
$`\sum_{i < j} u_{ij}(1+Z_i)(1+Z_j)`$ on $`m`$ singles. Only its
constant $`B=\sum u_{ij}`$ contributes to (2)'s left side after
multiplication by the double. The denominator includes also the
squares of the $`m`$ degrees (summing to $`2B`$) and the edge coefficients.
For $`2\le m\le n-1`$, Cauchy bounds the ratio by

```math
\left(1+\frac4m+\binom{m}{2}^{-1}\right)^{-1}. \quad\text{(3)}
```

With no double, write the coefficients of
$`\prod_{i\in J}(1+Z_i)`$ as $`u_J`$, $`|J|=3`$. Let
$`b_i=\sum_{J\ni i}u_J`$, $`e_{ij}=\sum_{J\supset\{i,j\}}u_J`$
and $`B=\sum_Ju_J`$. The desired ratio is

```math
\frac{\|b\|^2}{B^2+\|b\|^2+\|e\|^2+\|u\|^2}.
```

Split $`u`$ into its constant and centered parts. These parts stay
orthogonal separately in every displayed norm by regularity.
For $`3\le m\le n`$ the constant part has ratio

```math
\left(1+\frac m9+\frac{2}{m-1}
   +\frac1{3\binom{m-1}{2}}\right)^{-1}. \quad\text{(4)}
```

For the centered part the incidence matrix from triples to
vertices has row Gram matrix with diagonal $`\binom{m-1}2`$ and
off-diagonal $`m-2`$. Its squared norm on centered vectors is
$`\binom{m-2}2`$. Likewise the edge-to-vertex matrix, sending $`e`$
to $`2b`$, has squared norm $`m-2`$ on centered vectors. Hence for $`4\le m\le n`$ the ratio is at most

```math
\left(1+\frac4{m-2}+\binom{m-2}{2}^{-1}\right)^{-1}. \quad\text{(5)}
```

At three there is no centered part. The maximum of (3)–(5)
is a valid $`C_n`$. One may always use one instead.

## The budget on all survivor strings

Under $`U`$ the different triples are orthogonal, and
$`𝔼_U g^2=(2/5)^3\sum_Ja_J^2\le8/125`$.
For $`0\le V\le1`$ with this same upper bound on its U-mean,
tilt $`U`$ by $`\exp(\alpha V)`$. Relative entropy is nonnegative,
and convexity gives $`\exp(\alpha V)\le 1+V/2`$. Consequently, whenever $`D\le0.00130n`$,

```math
𝔼_X V\le B_n=\frac{0.00130n+\ln(129/125)}{\alpha}. \quad\text{(6)}
```

Use $`V=g^2`$ and apply Cauchy in (1)–(2). Per signal the extra
rank allowance in nats is at most
$`\alpha\sqrt{C_n B_n/n}/2`$. This is below $`L-0.00130-h`$
for $`5\le n\le14`$ by [the rational check](../checks/sums.py).
From 14 on use $`C_n=1`$ and the decreasing $`B_n/n`$.
At five, the closest case, $`C_5=9/19`$ and the resulting
upper value in bits is less than 1.320041.

At three and four the triple signs can be set arbitrarily on the
corners. At four the product of all four desired signs times each
desired sign gives the respective omitted-coordinate sign.
Thus $`\sum |a_J|\le1`$. The three single-sign coefficients of a
monomial are each bounded by its conditional mean absolute value.
Its absolute value on $`X`$ is the indicator of three marks, again
with U-mean $`8/125`$. Use (6) to bound the expected sum in (1)
by $`3B_n`$. This suffices at both lengths. Below three there is
no term. The theorem follows.

## Grouping, and one limitation

For a product of report channels on fixed disjoint groups, condition
on one group's word. The other reports and words are independent
of its orientations and own report. Thus the marginal choice of its
cuts given that word and its report is a legal local kernel. The
full conditional entropy is at most the sum with each group's
own losses, cuts and report. Apply the theorem to the marginal
priors. Public randomization among groupings before the report
cannot exceed the same bound. A shared control that actually
influences the next likelihood through an overlapping quantum
register requires its own calculation.

A product of two overlapping signed likelihoods generally includes
a fourth-order or higher term as well as the triples. Even if the
individual measurements are weak, a full transcript need not be
in this family. Nor is a signed sum with different marks on the
same coordinate in different triples covered. The bound is for
the operational crossing comparison. It is not an upper bound
on arbitrary local distillation of the initial mixed states.
