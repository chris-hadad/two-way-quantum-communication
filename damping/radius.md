# An explicit neighborhood for uniform survivors

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

We can give a numerical meaning to “sufficiently weak” in the [flat-law test](flat.md).
With the same notation, for each used report set
$`g=g_s`$, $`e=\|g\|_\infty`$ and $`t^2=𝔼_U g^2`$ for $`U`$
uniform on the entire survivor word. For any $`n`$ and any
preparation having exactly this survivor law, suppose
$`e\le 10^{-10}1000^{-n}`$ on every report. Then

```math
Y\le nh-0.018\sum_s w_s 𝔼_U g_s^2 .
```

The coefficient is independent of $`n`$. The sufficient radius
is deliberately very small. It establishes neither the true
radius nor a common radius for growing $`n`$.

## A short test on the four spaces

An independent derivation found a useful identity for the
energies in the four spaces. Here we use it to obtain the
bound through a test of samples of size three and four.

At first suppose the cut mixture consists of balanced cuts
with uniform crossing laws giving $`X`$ exactly uniform in
aggregate. Expand $`g`$ at each cut as in [the four spaces](flat.md#why-the-mixture-of-cuts-matters).
Let $`e_{k,h',j}`$ be the mean squared norm contributed by
products with $`k`$ large contrasts, $`h'`$ small contrasts and $`j`$
orientation signs. Their sum is $`t^2`$. Let $`G(z)`$ sum the
uniform product expansion's squared norms multiplied by
$`z^{\mathrm{degree}}`$, with degree the number of nonconstant
coordinates. For formal variables $`A`$ and $`B`$ set
$`C=(8A+18B-1)/25`$. Then

```math
\sum_{k,h',j}e_{k,h',j} A^k B^{h'} C^j=G((A+B)/2).
```

Indeed at one site the matrix of this quadratic form in
ordinary coordinates gives multipliers $`1,A,B,C`$ on
constants, $`L`$, $`S`$ and $`O`$, with the $`1/6,1/4`$ site weights.
Its off-diagonal entries for two large, two small and
opposite sites respectively are

```math
\frac{1+C-2A}{36},\quad \frac{1+C-2B}{16},\quad \frac{1-C}{24} .
```

The first two add to twice the third. Every entry, including
the diagonal, is affine in the site membership indicators.
Those indicators are affine in the survivor probabilities.
Uniformity of the entire word therefore makes the mean of
the tensor product the product of the means, by expanding
entries. No independence of the cuts is presumed. The mean
matrix is permutation invariant, with row sum $`1/5`$ and
trace $`(1+2A+2B)/5`$. Relative to the uniform inner product
it gives the claimed multiplier on contrasts.

Substitute $`A=(1+25u)/26`$, $`B=(1+25v)/26`$. Then
$`C=(4u+9v)/13`$. Think of retaining each contrast with
probability $`25/26`$, labeling large ones red and small ones
blue. Retain every orientation sign and label it red with
probability $`4/13`$, blue otherwise. Make all draws
independently within each term. The identity says that in
the mixture with weights $`e_{k,h',j}`$ the red count given
the total retained size $`r`$ is fair binomial.

Use a test $`H`$ that is zero except for $`r=3,4`$. At either of
those sizes it is the indicator of a monochromatic sample
minus $`2^{1-r}`$. Its mixture mean is zero. Write $`a`$ for
the **cost** multiplier in minus twice the optimized
quadratic excess. By the [orthogonal expansion](flat.md#why-the-mixture-of-cuts-matters),

```math
a+0.22\,𝔼[H|k,h',j]\ge
 \begin{cases}
 0.14 & k+h'>0,\\
 0 & k+h'=0 .
 \end{cases}
```

For signs alone, monochromatic samples are at least as likely
as with fair colors. With a contrast and a sign, $`a`$ is one.
With a small contrast and no sign, $`a`$ exceeds 0.20. Always
$`H\ge-1/4`$. With only large contrasts $`H`$ is nonnegative.
At three large contrasts its mean is $`(25/26)^3(3/4)`$,
paying even the negative cost above $`-0.0026`$. At four,
retaining all gives at least $`(25/26)^4(7/8)`$ in expectation.
At all other positive pure large counts the cost exceeds 0.16.

The retained size is zero on mass $`G(1/26)\le t^2/26`$
since $`g`$ has mean zero. Use another centered test, zero
at size zero and one minus twice the red fraction otherwise.
It has expectation $`5/13`$ on nonempty sign-only terms and
is at least minus one elsewhere. Thus the total energy $`W`$ on
terms containing contrasts is at least $`(5/18)(25/26)t^2`$.
The mean optimized quadratic excess is at most

```math
-0.07(125/468)t^2 < -0.01869 t^2
```

for nonconstant $`g`$. The [scalar checks](../checks/radius.py) use
rational endpoints. No finite list of directions is presumed.

## From an expansion to an actual report

It suffices to prove the result on each normalized likelihood
$`1+g`$ separately. For the pre-likelihood mass $`\pi_C`$ of a
cut tuple, write $`a`$ for its normalized word density relative
to independent uniform crossings on $`C`$. This $`a`$ is unrelated
to the cost multiplier above. All expectations within this
paragraph use those uniform crossings and fair orientations.
Put $`P=𝔼[\cdot|E]`$, $`w=a(1+g)`$ and
$`D_C^2=𝔼(\sqrt a-1)^2`$. Use the same centered branch
excess $`R`$ as in [the quadratic calculation](variation.md).
Its average is the exact gain over $`nh`$. On unbalanced cuts
$`R\le-\ln(3/2)/2+4ne\le-0.2`$ by bounding the entropy by
the mean log size and perturbing the reference charge.
For balanced cuts

```math
\begin{aligned}
 R={}&\alpha 𝔼(a-1)\sum_i d_i(I-P_i)g\\
    &-𝔼 w\ln(w/Pw) ,
\end{aligned}
```

where $`P_i`$ resamples a survivor on its side of size $`d_i`$.
The absolute first term is at most $`6neD_C`$ by Cauchy.
Relative entropy dominates the squared distance of square
roots for measures of equal mass. Thus the second term's
cost is at least

```math
\begin{aligned}
 \|(I-P)\sqrt w\|^2&\ge\tfrac12\|(I-P)\sqrt a\|^2-e^2\\
 &\ge D_C^2/8-e^2 .
\end{aligned}
```

The first step uses $`\|\sqrt w-\sqrt a\|\le e`$. For the
last step use the endpoint projection gap of one half on
centered functions of the pair word and
$`\mathop{\mathrm{Var}}\nolimits (\sqrt a)\ge D_C^2/2`$.
Consequently $`R\le145n^2 e^2-D_C^2/16`$.

Denote by $`Q_C(g)`$ the optimized quadratic excess for this
direction, including its scale. It is at least $`-e^2/2`$
by using zero response. When $`D_C>64ne`$ the preceding
bound is already smaller. Otherwise, since there are $`6^n`$
equiprobable crossing words, $`u=a-1`$ satisfies

```math
\|u\|_\infty\le L=192n\,6^{n/2}e < 1/10.
```

Here $`\|\sqrt a-1\|_\infty\le6^{n/2}D_C`$, so the other
factor $`\sqrt a+1`$ is below three. We have $`w\le1+2L`$.
The curvature of $`x\ln x`$ therefore gives

```math
\begin{aligned}
 &𝔼 w\ln(w/Pw)\\
 &\ \ge \frac{\|(I-P)w\|^2}{2(1+2L)}\\
 &\ \ge \tfrac12\|(I-P)(u+g)\|^2-6L^3 .
\end{aligned}
```

Indeed $`w=1+u+g+ug`$, with $`\|u+g\|\le2L`$ and
$`\|ug\|\le L^2`$. Thus for every balanced cut
$`R\le Q_C(g)+6L^3`$.

## Correcting the reference mixture

We still need a flat mixture for the first calculation.
Suppose the claimed bound fails on a nonconstant report.
The coarse bound on $`R`$ then gives, with $`f`$ the total
unbalanced mass,

```math
\sum_{\mathrm{balanced}}\pi_C D_C^2/16+0.2 f\le146 n^2 e^2 .
```

Replace the unbalanced part by the same mass of uniformly
chosen balanced cuts. For every balanced cut replace its
word density by one. In total the reference survivor law
differs from $`U`$ in $`\ell^1`$ by at most
$`2f+2\sum_{\mathrm{balanced}}\pi_C D_C\le100ne`$ by Cauchy.
The total original excess is bounded by the new average
of $`Q_C(g)`$ plus $`6L^3`$, since the replacements for
unbalanced cuts cost at most $`e^2/2`$.

At each coordinate a unit point mass at a site can be written
as ten times the mean survivor law of balanced cuts with that
site small, minus nine times the mean with it large. The
probability at the site is $`10/4-9/6=1`$, and symmetry gives
zero elsewhere. This signed right inverse has entries bounded
by $`5/2`$ in magnitude. Tensor it to correct the difference
to $`U`$ by signed cut masses of sum zero, each bounded by
$`100ne(5/2)^n`$. Add also mass $`b=100ne\,25^n`$ of uniformly
chosen balanced cuts. The **additions** are now nonnegative
with sum $`b`$. After dividing by $`1+b`$ this is a flat reference
mixture. Since $`Q_C(g)\ge-e^2/2`$, the original gain is
at most

```math
-0.01869 t^2+b e^2/2+6L^3 .
```

Use $`e^2\le5^n t^2`$ and the assumed radius. The last two
terms together are below $`0.00032t^2`$ for all $`n`$. It suffices
to check one, since $`n^3(75/1000)^n`$ and $`n(125/1000)^n`$
are decreasing from there. This proves the result.

The explicit radius is a sufficient condition. The proof
uses the full law twice, in centering the actual score and
in controlling the reference mixture. A small average
one-site discrepancy cannot replace those steps.
