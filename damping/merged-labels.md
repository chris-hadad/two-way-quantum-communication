# A strict loss on merging site names

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

Keep Alice's entire preparation and reply from the
[five-site test](marked-gain.md). How much can Bob
recover if he allows any binary channel but loses even
one of the five distinctions? These bounds optimize
that restricted first channel. Changing both parties'
rules leads to a [different comparison](weak-lines.md).
The [integer calculation](../checks/weak_ties.py)
uses only the Python standard library.

## Comparison in bits

Each entry is a gain per triple of one-counts, rounded here. The baseline is [the earlier two-mark example](gain.md). Both binary
rows have $`\eta=\xi=0`$ and $`\tau=t`$. Here and below the word binary in
the row names denotes these particular tunings. All the experiments use
a binary first Bob message.

| Experiment | Above $`\frac32\log_2 6`$ | Above baseline |
| --- | ---: | ---: |
| Earlier two marks | $`4.78098168888564\cdot10^{-14}`$ | $`0`$ |
| Binary, uncorrected | $`4.78098605731892\cdot10^{-14}`$ | $`4.36843328570175\cdot10^{-20}`$ |
| Binary, corrected | $`4.78098800486852\cdot10^{-14}`$ | $`6.31598288699770\cdot10^{-20}`$ |
| Five names, uncorrected | $`4.78098509329866\cdot10^{-14}`$ | $`3.40441302477868\cdot10^{-20}`$ |
| Five names, corrected | $`4.78098704017215\cdot10^{-14}`$ | $`5.35128650989506\cdot10^{-20}`$ |

Now keep the preparation and **every** Alice reply probability of the
given five-name experiment. A tie means two site values have identical
likelihoods on one axis for all 25 settings of the other axes. The last
two rows permit any grouping on each axis, chosen separately. The costs
compare the displayed five-name witness with the best binary likelihood
in the stated class. The checker encloses each cost to 20 decimal places
in the mantissa.

| Restriction on Bob | Uncorrected cost | Corrected cost |
| --- | ---: | ---: |
| Any tie anywhere | $`5.13423762433614\cdot10^{-25}`$ | $`5.13423762909359\cdot10^{-25}`$ |
| At most four names on each axis | $`1.54027128730084\cdot10^{-24}`$ | $`1.54027128872808\cdot10^{-24}`$ |
| At most three names on each axis | $`4.31275960444236\cdot10^{-23}`$ | $`4.31275960843862\cdot10^{-23}`$ |

Replacing Bob's score by $`tU`$ with the five-name Alice reply costs
$`5.05852037955662\cdot10^{-23}`$ and $`4.38240459259392\cdot10^{-23}`$
bits respectively. Changing her reply to the corresponding
binary row as well earns $`9.64020260923074\cdot10^{-21}`$ and
$`9.64696377102641\cdot10^{-21}`$ above the five-name rows. The prior
stays identical within each comparison. There is no claim of a
five-name advantage after joint redesign.

## Reconstructing the physical cells

A two-site occupation has amplitudes $`1/\sqrt{10}`$ on Alice's ten
coherent pair labels. In the one-count branch each ordered survivor
and loss has amplitude $`\sqrt{v(1-v)/10}`$ before division by
$`\sqrt{2v(1-v)}`$. Thus a triple has a uniform word of three unordered
pairs and eight orientations per word in its squared amplitudes. Neither
party measures those labels. Zero-counts give nothing. Two-counts give
maximally entangled states of rank ten.

For clarity, the parameters we evaluated are
$`f=(1,-1,0,0,0)`$, $`n=(0,0,1,2,-3)`$, $`t=454758/10^{10}`$,
$`k=378128/10^6`$, and $`\eta=10^{-11}`$ for the five-name rows.
Let $`\rho=3/10000`$ for the corrected rows and zero otherwise.
With $`U=\prod_i f(x_i)`$ and
$`Z=\sum_i n(x_i)\prod_{r\ne i}f(x_r)`$, Bob uses
$`a_x=\tau U+\xi Z`$. The two five-name choices of $`10^{29}(\tau,\xi)`$
are

| Choice | First integer | Second integer |
| --- | ---: | ---: |
| Corrected | 4547580510346296454907596 | 759170852437784893 |
| Uncorrected | 4547581670012854131191578 | 759170852041891107 |

A cut puts $`j_i`$ on its small side and $`\ell_i`$ on its large side.
Set $`V=\prod_i(f(j_i)+f(\ell_i))`$. The main cuts have two neutral
sites on each small side. Their raw weights are

```math
\begin{gathered}
 1+s(tk V+5\eta D),\\
 D=\sum_{i:\ell_i\ge2}(n(\ell_i)-n(j_i))\prod_{r\ne i}f(\ell_r).
 \end{gathered}
```

The auxiliary cuts have one mark on each small side, of signs $`\sigma_i`$
with $`\prod_i\sigma_i=-s`$. Use the earlier construction’s $`H`$ and the same $`V`$ after replacing
$`f`$ by $`\sigma_i f`$ on axis $`i`$. Write the results as $`H',V'`$.
Their raw weights are $`1-tH'+t\rho(V'-1/216)`$. On the auxiliary
cut with small side 04 everywhere, $`z`$ is the raw-weighted mean of
$`V'`$ over the 216 words. Put $`m=8tk/27`$, $`w=z/(m+z)`$.
Multiply the main and auxiliary weights by $`w/(27\cdot216)`$ and
$`(1-w)/(108\cdot216)`$ respectively to get $`M_s(A,r)`$ for word $`A`$
and cut $`r`$, with zero off the crossing words.

For the earlier two marks use $`t=\tau=91/2000000`$, $`k=121/320`$,
$`\eta=\xi=\rho=0`$. This expands the earlier construction’s permutation descriptions into
distinct cuts. Each main cut has $`864/27`$ equal copies at either sign.
Each auxiliary cut has $`864/108`$ equal copies at its sign. The mark swap
sign product is $`s`$ in the main weight and $`-s`$ in the auxiliary
weight. Thus the comparison is against the earlier construction’s actual witness.

The checker builds each cut directly, indexes all 216 crossing words
and all eight orientations, and tests both priors on all 1,000 words.
In particular $`p(A)=\sum_r M_s(A,r)>10^{-6}`$ is independent of $`s`$.
The $`D`$ term cancels in the prior because it can contribute only with
one pair of neutral endpoints and one marked endpoint on each other
axis. Swapping the two neutral endpoints between small and large sides
is a sign-reversing bijection. The checker also compares the resulting
priors before and after deleting $`\eta`$.

Alice can therefore choose a public permutation tuple $`h`$ with
probability $`1000p(h^{-1}A)/120^3`$. Group transitivity gives total one
and each outcome prepares the desired prior in the announced coordinates.
Bob reports $`s`$ with likelihood $`(1+s a_x)/2`$ and Alice reports $`r`$
with probability $`M_s(A,r)/p(A)`$. The program checks normalization even
on the whole Cartesian product of the two local label spaces. Use one
diagonal square root per real outcome, preserving coherence among all
labels that give that outcome.

In a box $`j=(s,r,e)`$ of fixed report, cut and loss, the absolute cells
and their sum are

```math
c_{jx}=\frac{M_s(x\cup e,r)}{16}(1+s a_x),\qquad C_j=\sum_x c_{jx}.
```

The checker sums 466,560 positive cells to exactly one. Bob can announce
the three sides of his survivors. Each is already determined at fixed
loss and cut. Alice can then read just the opposite endpoints, revealing
the loss word while leaving a pure state with probabilities $`c_{jx}/C_j`$.
The Schmidt ranks are the box sizes $`J=8,12,18,27`$, and the checker
finds $`32c_{jx}>C_j`$ everywhere. The achievable entropy in nats is

```math
L(a)=\sum_{jx} c_{jx}\ln(C_j/c_{jx}).
```

For a matching ceiling, one can give the parties the loss word for free
after the diagonal reports. Tracing that extra classical data reproduces
the original mixture. Each resulting component is pure. On any bank,
dephase each conditional pure state in its Schmidt basis to get a
separable comparison state. Relative entropy in bits to this comparison
equals the mean sum of the Schmidt entropies. Data processing through
any PPT-preserving continuation followed by tests for the target
maximally entangled states of ranks $`K_i`$ gives

```math
\begin{gathered}
 \sum_i P_i F_i\log_2 K_i -1 \\
 \ \le\ \text{mean sum of Schmidt entropies}.
 \end{gathered}
```

Indeed in output branch $`i`$ the conditional overlap of the comparison
is at most $`1/K_i`$ by partial transposition. The classical branch
divergence is nonnegative and each binary test costs at most one bit
of binary entropy. Here $`P_i`$ and $`F_i`$ are the actual probabilities
and conditional overlaps. This argument needs no positivity assumption
on the alternative likelihood. Zero-probability cells contribute zero.

## How the error bounds are obtained

The derivative in nats with respect to the signed score is

```math
g_x=\sum_j \frac{s M_s(x\cup e,r)}{16}\ln(C_j/c_{jx}).
```

The checker forms integer weights and computes each log as
$`\ln J+\ln(C_j/(Jc_{jx}))`$. For a ratio $`y`$ use the odd series
$`2\sum_{d=1,3,\ldots} u^d/d`$ at $`u=(y-1)/(y+1)`$. The residual
ratio satisfies $`|u|\le10^{-3}`$ by direct integer test. With 12 terms
for this ratio and 150 terms for $`\ln 2,\ln 3`$, each tail is below
one unit of $`10^{-70}`$ by comparison with a geometric series. Each
term is rounded down with less than one unit error. This gives 466
units per cell log and hence 466 for the mean and for the entire
gradient in $`\ell^1`$, since $`\sum_{jx}M_s(x\cup e,r)/16=1`$.
Grouping gradient coordinates by addition cannot enlarge this error.
The independent baseline costs at most another 453 units. Division by
$`\ln 2>0.69`$ with its 151-unit uncertainty brings the total to less
than $`10^{-66}`$ bits for each reported excess.

## Unrestricted optimization inside a tie class

Let $`a`$ be any candidate in the optimization check and $`b`$ an arbitrary
competitor in $`[-1,1]^{125}`$ with the same required ties. Set
$`h=b-a`$, $`A_*=10^{-4}`$, and $`r_{jx}=(1+s b_x)/(1+s a_x)`$.
The candidates have $`|a_x|< A_*`$. The exact tangent deficit

```math
\begin{gathered}
 R=L(a)+g\cdot h-L(b)=
 \\
 \sum_j\left[\sum_x c_{jx}\phi(r_{jx})
       -C_j\phi\left(\sum_x c_{jx}r_{jx}/C_j\right)\right],
 \\
 \phi(r)=r\ln r,\quad\phi(0)=0
 \end{gathered}
```

is a sum of Jensen gaps. It dominates the sum of any disjoint pair
gaps in each box by first averaging within each selected pair.

Every main cell has $`c_{jx}>c_*=10^{-5}`$. Two words differing at one
position share at least 72 main boxes at each sign. At least nine
main cuts put their two differing names on the same side, and there
are at least eight common choices of losses per such cut. The checker
verifies this for all 750 edges. On $`[0,2/(1-A_*)]`$ the second
derivative of $`\phi`$ is at least $`(1-A_*)/2`$, with the endpoint
understood by continuity. A pair gap is therefore at least
$`c_*(1-A_*)(\Delta r)^2/8`$, using
$`c_x c_y/(c_x+c_y)\ge c_*/2`$.

Put $`u=h/(1-a^2)`$ pointwise. The ratios are $`1+s u-a u`$. Taking
one shared box for each sign yields for every such edge

```math
R\ge 10^{-6}\big[(\Delta u)^2+(\Delta(a u))^2\big].
```

The identity
$`\Delta h=(1+a_xa_y)\Delta u-(a_x+a_y)\Delta(a u)`$ and the graph
diameter three give $`\max h-\min h\le 4000\sqrt R`$.

Use four candidates for each five-name row. They are its own score, its
average over the 2,3 slices on the first axis, that average on every
axis, and the average over all three neutrals on every axis. The last
score equals $`\tau U`$. For each candidate the program adds the gradient
coordinates in each required equality class. The resulting vector $`G`$
satisfies $`\|G\|_1< 10^{-27}`$ and $`|\sum G|< 10^{-60}`$. Subtract the
minimum of $`h`$ in the dot product and use $`|h|\le2`$. Then

```math
\begin{gathered}
 L(b)-L(a)\le 4\cdot10^{-24}\sqrt R -R+2\cdot10^{-60}
 \\
 < 6\cdot10^{-48}\ln 2 .
 \end{gathered}
```

This includes free retuning of the mean likelihood. Each candidate
lies within $`6\cdot10^{-48}`$ bits of its class optimum. The printed
intervals include this allowance.

## Why these are the best groupings

Return to the unprojected five-name candidate. Suppose a rival ties
two slices anywhere. Take the four settings of the other two survivors
in which both are marked. In each such pair write $`d=|a_x-a_y|`$ and
$`b_x=b_y=B`$. Within that pair at sign $`s`$ one may use the sharper
curvature $`(1-A_*)/(1+s B)`$, since its ratios lie in the interval
from zero to $`(1+sB)/(1-A_*)`$. Also
$`|\Delta r|\ge (1+sB)d/(1+A_*)^2`$. Sum over the two signs to get a
pair contribution of at least

```math
\frac{c_*(1-A_*)}{2(1+A_*)^4}d^2
```

per shared cut and loss. When $`1+sB=0`$ that sign contributes zero
by continuity. Within a box the four selected pairs have disjoint
survivors. Each has at least 72 shared cuts and losses. Thus one can
multiply this bound by $`4\cdot72`$ using the minimum $`d`$.

Every pair except 2,3 has $`d>3\cdot10^{-11}`$. The resulting loss
after the $`2\cdot10^{-27}`$ nat tangent allowance exceeds
$`1.8\cdot10^{-24}`$ bits. Any tie involving a mark has
$`d>4\cdot10^{-5}`$ and costs more than $`3\cdot10^{-12}`$ bits.
These inequalities leave only 2,3 for the best single tie and for
the best four-name grouping on each axis. The axes are exchangeable.
A three-name grouping per axis avoiding mark ties must merge all
neutrals on every axis. This proves the three optimized comparisons.
