# Why three signals are exceptional

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

For the optimization over lengths and input preparations, see [the uniform estimate](weak-length.md). The [new balanced-design result](response.md) covers more than the uniform ten-pair input considered here.

The [construction](gain.md) began as a test of an upper bound.
Here is the calculation that explains why it works. Among all
weak perturbations of the uniform crossing experiment on a given
cut, only interactions on **three large sides** can contribute
a positive quadratic term to the comparison below. This holds
at every finite length. A single favorable branch still has to
be completed to an actual protocol.

## An accounting identity

Use nats and put $`h=(\ln6)/2`$, $`\alpha=\ln(3/2)`$,
$`\beta=\ln(8/9)`$. Fix a tuple of balanced cuts, each of size two against three. Under the
reference law choose a uniform endpoint on each side of every
axis and a fair coin $`T_i`$ to select the survivor side there,
all independently. Write $`A`$ for the occupied pairs, $`X`$ for the
selected sites, $`E`$ for the remaining sites and $`d_i`$ for the
size of the selected side. Given $`E`$, the possible survivors
form a box of size $`\prod_i d_i`$. Either $`E`$ or $`X`$ determines
the entire orientation $`T`$.

A branch multiplies the reference weights by
$`w=a(A)b(X)`$. Use homogeneous entropy, multiplying the
conditional entropy on a normalized branch by its mass.
Let $`P_i`$ average only $`X_i`$ uniformly within its selected side.
Compare that entropy with

```math
𝔼\left[a\left(n\beta b+\alpha\sum_i d_i P_i b\right)\right].
```

Why this expression? With the occupied word and all other
orientations fixed, averaging $`d_i P_i b`$ over the two choices
on axis $`i`$ gives half the sum of $`b`$ over **all five sites**.
So the orientation average inside parentheses is the same for
all eligible cuts, even for a joint likelihood $`b`$. The
replacement sites include impossible hits.

To sum over an experiment on the original uniform words,
multiply the reference expression for each branch by
$`(6/10)^n`$. Absorb the preliminary Alice effect and the
probability for a cut into $`a`$. Sum Alice's cut probabilities
at each word given the reports. Then sum Bob's likelihoods,
including the replacement hits, and finally the preliminary
outcomes. The total is $`n(\beta+5\alpha/2)=nh`$. Zero-mass
branches retain their replacement terms. We may complete
discards by arbitrary eligible cuts for an upper test.

Write $`G=\sum_i d_i(I-P_i)`$ and $`w_E=𝔼[w|E]`$.
Since $`\ln d_i=\beta+\alpha d_i`$, the excess of homogeneous
entropy over the comparison is exactly

```math
\alpha 𝔼[a G b]-𝔼[w\ln w-w_E\ln w_E].
```

The last term being subtracted measures nonuniformity inside
the boxes. Take $`a=1+t f`$ and $`b=1+t g`$ with arbitrary real
functions on the two laboratories' respective labels. These
letters denote perturbations and need not be the site marks
in the example. The constant and linear terms in the excess
vanish. Using the second derivative of $`x\ln x`$ at one gives
the coefficient of $`t^2`$,

```math
Q(f,g)=\alpha 𝔼[fGg]-
 \tfrac12 𝔼[\mathrm{Var}(f+g|E)]. \quad\text{(1)}
```

The same coefficient holds with additional second-order terms
in the two multipliers. These are probability weights, so the
Kraus amplitudes use their square roots.

## Diagonalizing the comparison

Take an orthonormal basis of real functions on each side for
the uniform law, with one constant and the other vectors
centered. Expand $`f`$ in the product basis on all $`2n`$ endpoints.
For $`g`$, fix the orientation first, then expand on the $`n`$
selected sides.

Choose a nonempty set $`K`$ of $`k`$ axes, one designated side on
each, and a centered basis vector on each designated side.
Write $`F`$ for their product evaluated on $`A`$. Let $`L`$ be the
event that the coins select all the designated sides. Collect
the terms on this support

```math
f_K=cF,\qquad g_K=F\,\mathbf 1_L\,u(T_{K^c}).
```

Terms in $`f`$ using both endpoints on some axis cannot couple
to $`g`$ and always lose half their squared norm. A constant in
$`f`$ and arbitrary functions of $`T`$ in $`g`$ are neutral.
The other groups are mutually orthogonal in (1). Conditional
on $`T`$ all endpoints are independent and uniform. Projection
onto $`E`$ keeps precisely the terms supported on the unselected
sides. The operator $`G`$ multiplies the indicated term of $`g`$
by $`D`$, the sum of the $`k`$ designated side sizes.

Let $`m,v`$ be the mean and variance of $`u`$ on the remaining
coins. The expected conditional variance of $`F`$ given $`E`$ is
$`1-2^{-k}`$. The indicated $`g`$ term has zero conditional mean
given $`E`$. Its covariance with $`cF`$ is $`2^{-k}cm`$.
Consequently the contribution to $`2^{k+1}Q`$ is

```math
-(2^k-1)c^2+2(\alpha D-1)c m-m^2-v.
```

The best $`c`$ is $`(\alpha D-1)m/(2^k-1)`$. For a positive
contribution it is necessary that

```math
(\alpha D-1)^2>2^k-1. \quad\text{(2)}
```

For $`k=1,2,3,4`$ test the endpoints $`2k,3k`$ by convexity,
and for $`k=3`$ also test 8. The only win is **$`k=3`$ and $`D=9`$**.
For $`k\ge4`$ the maximum square grows on increasing $`k`$ by a
factor at most $`(1+1/(k-1))^2\le16/9`$ while the right side
more than doubles. The narrow positive factor is
$`(9\alpha-1)^2/7-1=0.00259804\ldots`$. The variance $`v`$
can still consume it.

This explains the coefficient near $`(9\alpha-1)/7`$ in the
main table and the other table's sum over endpoint contrasts.
On the other cut the mean of the two side means of the mark
function is $`1/12`$. Its centered terms on the two sides are
the two other entries in that table. The expansion treats
one branch at a time. In the protocol the other table has
small but positive mass. Its cost matters for the finite
[sign check](gain.md#checking-the-difference).
That table has mass of order $`t`$ and after removing this
scale its weights are $`1-tH`$. Its normalized excess is of
order at most $`t^2`$, so its contribution can be cubic.
The local calculation places no bound on strong filters
away from the reference law.

See the [flat-law extension](flat.md) for correlated
preparations and the [explicit range](radius.md) for
arbitrary weak likelihoods with uniform survivors.

## What happens without the preliminary filter?

There is a genuine difference even when Bob's test is very weak.
On the fresh input fix **one** Bob report and normalize its
likelihood relative to the uniform survivor law as $`1+t g(X)`$,
with mean-zero $`g`$ of variance one under that law. At any fixed
$`n`$, for all sufficiently small positive $`t`$, the best conditional
yield is at most $`nh-0.14t^2`$ nats. The neighborhood may shrink
with $`n`$. This includes optimizing every joint crossing choice.
Here is a proof of this restriction.

For this single posterior the bills sum to $`nh`$ even **before**
averaging over Bob reports. In the uniform word law, the sum
over replacements uses a uniform site independent of the
other survivors, so its mean is $`5/2`$ per axis. For an unbalanced
cut use the same bill with the actual crossing fraction in place
of $`(6/10)^n`$. The actual mean log size at zero falls
short by at least $`\alpha/2`$. This is uniform over normalized
weights within that cut. By compactness at fixed length, these
cuts still have negative excess at small $`t`$. Rejections may
again be completed.

At zero, equality requires constant weights on each used balanced
cut. Indeed for every fixed loss the other endpoints are uniform
on the full opposite box, or the whole row has zero mass. Taking
first all small endpoints as losses and then all large endpoints
forces constancy. The matrix of crossing indicators, with ten
edges and ten small sides, is invertible. For a vector of cut
coefficients in its kernel let $`r_i`$ sum the coefficients of
cuts containing site $`i`$. Then the coefficient on $`ij`$ equals
$`(r_i+r_j)/2`$. Summing over $`j`$ gives $`r_i=-\sum_j r_j`$,
hence every coefficient vanishes. The tensor power is invertible
too. Thus the only optimal kernel at zero is the uniform choice
among the $`6^n`$ compatible balanced cuts on each word. In the joint
law every balanced cut tuple has mass $`10^{-n}`$ there. Optimizers
for small $`t`$ converge to this one by compactness, uniformly over
the unit sphere of $`g`$.

To bound a balanced branch from above, maximize over the multiplier
$`a`$ with unit mean in its reference law. Near zero the maximizing
$`a`$ must tend to one, again by uniqueness on this branch. For
mean-zero $`a-1`$, the loss at $`t=0`$ to second order is at least
$`\|a-1\|_2^2/4`$ by the endpoint decomposition. Thus at a maximum
$`\|a-1\|_2=O_n(t)`$. Indeed the joint Taylor bound is a negative
quadratic in that norm plus $`O_n(t\|a-1\|_2+t^2)`$ and a smaller
remainder, while $`a=1`$ has loss $`O_n(t^2)`$. All norms are on
fixed finite spaces with positive base weights. Apply (1) and
its optimized value. When summing, the mass of the original
Alice multiplier under the unperturbed law tends to $`10^{-n}`$
per balanced tuple. The possible unbalanced excess is nonpositive.

It remains to average the optimized upper coefficient over uniform
cuts. Split $`g`$ in a tensor basis of the constant and four
orthonormal centered site contrasts. For a unit centered one-site
contrast $`u`$ and a crossed pair with endpoints $`\ell`$ large
and $`j`$ small, write $`\bar u_L,\bar u_S`$ for its side means.
The three terms

```math
(\bar u_L+\bar u_S)/2,\qquad
 (u(\ell)-\bar u_L)/2,\qquad (u(j)-\bar u_S)/2
```

are orthogonal in the random cut and endpoints. Their squared
norms are $`1/96,5/24,5/32`$. The mean squared side mean is
$`13/48`$. These are bilinear identities, with the same factors
times the inner product for any two contrasts. They follow by
summing over ten cuts, or by sampling two or three sites without
replacement. Consequently different tensor basis elements have
zero cross terms in the averaged quadratic form.

For a product of $`k`$ centered contrasts, the loss at $`f=0`$,
multiplied by two, is $`1-(13/48)^k`$. To see the refund from
optimizing $`f`$, average $`g`$ over orientation at fixed word and
expand in the three terms above on each active axis. Choose
$`b`$ endpoint terms and $`k-b`$ constant terms. Let $`r`$ of
the endpoint terms use large sides and $`b-r`$ use small ones.
Each endpoint term includes a factor $`1/2`$ from its orientation
probability. Completing the square as above refunds its squared
norm times

```math
\frac{(\alpha(3r+2(b-r))-1)^2}{1-2^{-b}}
```

for $`b>0`$. The constant term alone gives no refund. The multiplier
is at most $`(1.22b-1)^2/(1-2^{-b})`$, increasing in $`b`$.
Thus the total refund is below 0.43, since

```math
(3/8)^k\frac{(1.22k-1)^2}{1-2^{-k}}<0.43 .
```

Check $`k=1,2,3`$ directly. From $`k=3`$ onward the ratio is at
most $`(3/8)(1+1.22/(3\cdot1.22-1))^2<1`$. Here $`3/8`$
is the sum of the three squared norms. Even the weakest
remaining loss is at least $`(1-13/48-0.43)/2>0.14`$ before
the uniform smaller-order remainder. This proves the claim.

The [finite checks](../checks/moments.py) use
four spanning centered contrasts, all ordered pairs of them
and every balanced cut. For a normalized product of three centered site contrasts
the upper coefficient is about $`-0.35785`$ nats. Weak reports with a tailored preparation
and weak reports on the untouched flags can have opposite
effects.
