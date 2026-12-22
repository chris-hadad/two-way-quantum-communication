# A shorter proof from 25 flags onward

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

To finish the [three-answer proof](three-reports.md), keep just five
sets of coefficients from [the long-length proof](three-answers.md).
There is no need to optimize two prices together or to find a common
geometric mixture on the boundaries of a rectangle. We use the
same physical forecast and scalar comparisons, now followed by
a direct enclosure of the contrast and one quadratic test.

Use this table with $`J\le3.0007`$. Each row uses the weights $`h_j`$
at prefix length m in [the table of scores](../checks/three_answers.py), in billionths
starting at zero. Run [the direct check](../checks/long_flags.py) with assertions enabled from the repository root.

```sh
python3 -BS checks/long_flags.py
```

Each K below is larger than the cap used in the earlier proof.
See Appendix H of the [record](../paper/record.pdf) for the full table.

| Lengths | m | c | $`\lambda`$ | K | $`\alpha`$ | Accepted rectangles |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 25–29 | 24 | .12211980 | .94287444 | .0339 | .370 | 24,099 |
| 30–41 | 30 | .11439730 | .94912878 | .0290 | .465 | 1,872 |
| 42–69 | 42 | .09899780 | .95599470 | .0170 | .610 | 8,236 |
| 70–164 | 70 | .21313700 | .90541047 | .0440 | .710 | 426 |
| 165–234 | 165 | .38747230 | .82940847 | .0500 | .790 | 203 |

## What we pay for on a list of pairs

Use the [prefix prediction on the actual loss](three-answers.md#predicting-on-the-actual-loss-row).
Before weighting by $`b_s`$, choose a reply with law
$`\sum_a p(a)q_s(r\mid a)`$ and condition on it. At each prefix use
the opposite-side endpoint marginal to predict the next survivor.
Its product T is a normalized forecast at each fixed loss, with
arbitrary normalized completions on null prefixes. On the actual
branch $`Z=-\ln T-n\ln(5/2)`$ has $`\mathrm{𝔼} e^Z\le1`$.
Indeed at fixed survivor word, dividing transition probabilities
by their summed mass for that survivor gives a possibly deficient
loss forecast. Sum back over replies and the completed likelihoods.
Hence

```math
 \Delta\ge-\mathrm{𝔼} Z\ge \mathrm{𝔼}[-Z+\lambda(e^Z-1)] .
```

The [real scalar conditions](three-answers.md#checking-the-scalar-and-length-ranges)
are $`L(z)=\sum_jh_j\cos(jz/2)\ge0`$ and
$`-z+\lambda(e^z-1)+e^{z/2}L(z)\ge c`$ on the whole real line,
with all $`h_j\ge0`$. The checker redoes both tests, including
polynomial identity, Bernstein signs, interval chord errors
and both tails, on the same constants.

Bound the expectation of the nonnegative reward by paying
$`\max_x b_s(x)`$ on each possible answer. Given a whole sequence
of pairs, average over all fair orientations before taking
frequency moduli. With $`v,w`$ the reciprocal endpoint marginals at
a realized pair, the expected factor at frequency j has modulus
$`M H_j(z)`$ with

```math
 M=(\sqrt v+\sqrt w)/\sqrt{10},\qquad
 z=|\ln(v/w)|/2,\qquad
 H_j(z)=|1+\exp((1+\mathrm i j)z)|/(1+e^z).
```

Under the pre-report law, each mean reciprocal counts the number
of supported names on its side. Consequently each conditional mean
of M is at most $`\rho=(\sqrt3+\sqrt2)/\sqrt{10}<.99494`$.
Use $`H_j\le1`$ on the last $`n-m`$ pairs, eliminating them backwards.
The same frequency is used in all factors on each of the first m
pairs, where both reciprocals are at least one.

Put the larger reciprocal first, regardless of which side it comes
from. For $`d=1,6`$ use

```math
 W_d=\tfrac12+(v+d w)/(6+4d), \qquad v\ge w .
```

Indeed this ordering minimizes each expression. Using the original
order, with the first reciprocal on the side with more names,
the means in the numerator sum to at most
$`\max(3+2d,4+d)=3+2d`$ with the indicated weights. Each product
of m copies of one fixed price therefore has mean at most one.

Write $`t=e^z`$, $`a_d=(t^2+d)/(3+2d)`$. A uniform lower bound
$`P_d`$ for $`W_d/M`$ satisfies

```math
 P_d(t)^2=\frac{10}{(1+t)^2}
     \begin{cases}
       a_d,&a_d\le1,\\
       (1+a_d)^2/4,&a_d\ge1.
     \end{cases}
```

This is the minimum at $`w=\max(1,1/a_d)`$. The checker proves

```math
 \sum_j h_j\prod_{i=1}^m H_j(z_i)
 \le K\left(\alpha\prod_i P_1(t_i)
       +(1-\alpha)\prod_i P_6(t_i)\right). \quad\text{(1)}
```

Multiply by the product of the M factors and take expectations
to get $`\Delta\ge c-JK\rho^{n-m}`$.

## Just two contrasts, with no fit

On any given finite list divide (1) by the product of the first
prices and fix the mean of $`\ln(P_6/P_1)`$. The right side is
constant. The left side is convex in the empirical weights as
a sum of exponentials of linear functions. All factors are
positive at finite contrast. A vertex of the nonnegative weight
polytope with those two equalities, including total mass, has at
most two positive coordinates. Check pairs with arbitrary **real**
multiplicities summing to m.

Use closed intervals in $`0\le z\le2`$ and a tail. Bound each
$`H_j`$ from above and each price from below independently on
each interval. For the latter, differentiation shows $`P_1`$ is
increasing for $`t\ge1`$ and $`P_6`$ decreases then increases with
minimum at $`\sqrt{22}-1`$, of value $`\sqrt{10}(\sqrt{22}-1)/15`$.
Use the endpoint or the minimum on the enlarged interval for
$`t`$. From 2 onward use its left endpoint and $`H_j\le1`$.
On a finite interval $`[l,r]`$ use

```math
 H_j(z)^2=1-\frac{2t}{(1+t)^2}(1-\cos(jz)).
```

Use the prefactor at the upper t bound and for the cosine at
most one and at most the larger endpoint upper bound plus
$`j^2(r-l)^2/8`$. The latter follows from the second derivative.
Raise the resulting bounds to the mth power for the two ends of
the multiplicity range.

Consider two such multiplicities with upper left sides $`u,v`$
and lower terms $`a,b`$ and $`c',d'`$ of the right side in (1).
Use common units and require $`a+b\ge u,\ c'+d'\ge v`$.
Between them the numerator is bounded above by geometric
interpolation by Hölder. Each term on the right has geometric
lower bounds. For fraction x between the two multiplicities
it suffices that

```math
 \frac{ac'}{(1-x)c'u+xav}+\frac{bd'}{(1-x)d'u+xbv}\ge1
```

by the harmonic-geometric mean inequality on the ratios.
Clear denominators and write the resulting quadratic as
$`A(1-x)^2+B x(1-x)+C x^2`$. The endpoint tests imply $`A,C\ge0`$.
Check $`B\ge0`$ or $`B^2\le4AC`$. On failure bisect multiplicity,
forming geometric means componentwise by integer square root.
A failure at an endpoint or after 12 subdivisions asks for a
smaller contrast rectangle. Reaching the contrast grid limit
without success aborts. Test the finite square, the finite
interval paired with the tail and both tails. Transposing a
rectangle only reverses the multiplicity.

Grid points are dyadic multiples of $`2^{-20}`$. The checker uses
the existing Taylor enclosures for exponential and cosine at
the two endpoints, rounding out to $`2^{-80}`$ for t, the prices,
angular factors and their powers. All square roots use directed
integer bounds. The weighted sums are then integer comparisons
in units of $`10^{-12}2^{-80}`$. With $`J=3.0007`$ the minimum
endpoint margin over $`.000781 n`$ is above $`.000078`$ nats,
including the .99494 replacement. Concavity covers each full
length interval. From 235 use Jensen on $`e^{Z/2}`$ with the same
maximum-likelihood bound and $`H_0=1`$. It suffices that
$`J(.99494/(1-.000781/2))^{235}<1`$.

## Two failure checks

Endpoint ratios alone could pass with $`u=v=100`$,
$`(a,b)=(400,1)`$ and $`(c',d')=(1,400)`$, yet geometric
interpolation at the midpoint would pay just 40. The checker
rejects this bridge. Dropping the constraint $`w\ge1`$ would
replace both pieces of $`P_d^2`$ by the first. At $`m=24`$ let
four contrasts tend to infinity and take the other twenty
zero. The left side tends to .124509654. The weakened right
side tends to
$`.0339[.37(4)+.63(2/3)^2(7/6)^{10}]<.095`$.
Even the looser new K would fail. This is a failure of a
relaxation, with no physical protocol inferred.
