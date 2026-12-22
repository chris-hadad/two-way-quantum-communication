# Six projections on seven flags

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

A single name at one site can matter across many choices of
survivors. Here four answers have physically realizable
projection values on **all 128 orientations**. Bounding each
refund separately from its own box size and projection leaves
too little deficit to rule out a leading tie. Yet six values
per answer force one particular name to have probability
above .80. Following that name across orientations more than
doubles the required deficit on this tuple.

## The comparison

Use seven flags in the [ordered experiment](experiment.md).
At a public preparation the pair word $`a`$ has law $`p`$. Fair
independent coins select survivors $`X`$ and opposite losses $`E`$.
Bob sends one of four answers with likelihood $`b_s(X)`$.
Alice chooses separating cuts by $`q_s(r\mid a)`$. Both
measurements are diagonal, with one positive square root per
actual outcome and complete kernels on all inputs.

At each answer and reply of positive mass normalize
$`p(a)q_s(r\mid a)`$ over pair words to get $`Q`$. Use this
**same law** for all survivor patterns of
that reply, before weighting by $`b_s`$. A pattern $`I`$ specifies
the positions surviving on the larger, or high, side of the cuts.
Write $`B`$ for the survivor box. Use the [common maximum](competing-answers.md)
with $`D=(5/2)^7`$, $`\lambda>0`$, $`N=D/\lambda`$ and $`f\ge0`$.

```math
\begin{aligned}
 F(y)&=e^{1-1/y^2}\quad(y>0),\qquad F(0)=0,\\
 K_I^*&=N^{-1}\sum_{x\in B} w_x^2 F(\sqrt{NQ_X(x)}),\\
 ℛ_I&=[f+\lambda-1-\ln\lambda+\ln K_I^*]_+ .
\end{aligned}
```

Here $`w_x`$ is the affinity of $`Q(E\mid x)`$ with the loss law
under normalized $`Qb_s`$. Use arbitrary normalized conditionals
on null events and zero refund at $`K_I^*=0`$. At a fixed $`a`$
draw one candidate reply for each answer with the prescribed
reply marginals. On the same coin word $`o`$ for all four, let
$`I_s(o)`$ denote each candidate's pattern. Put

```math
 L=f-𝔼_o\max_sℛ_{s,r_s}(I_s(o)).
```

Averaging $`L`$ over $`a`$ and these tuples lower-bounds
$`\Delta=\ln D-H(X\mid E,S,R)`$ since $`\sum_s b_s(X)=1`$.
The candidates enter only this analysis. A [leading tie](counted.md#two-normalizations) needs
$`\Delta\le\delta=7(\ln(5/2)-(5/6)\ln3)`$, between .005463439221
and .005463439222 nats.

## One tuple that really occurs

Split the seven positions into triples U, V and a special
position. For the pair $`\{0,1\}`$ repeated seven times, write
$`o=(u,z,t)`$ for the chosen endpoints. The four high indicators
are

```math
 (u,z,t),\quad(\bar u,z,t),\quad
 (\bar u,\bar z,1-t),\quad(u,\bar z,1-t).
```

Use the indicated high endpoint together with 2 and 3 as
the high side, leaving two names on the low side. Reversing
one pair flips that bit in all four patterns. Mark U for
answers one and three, V for two and four. Let $`k`$ count
all high survivors, $`d`$ the marked highs, and $`w`$ indicate
survival on the special high side.

Use independent uniform high and low endpoints as reference,
so every crossing pair has probability $`1/6`$ at a position.
Let $`\xi_I`$ be the squared norm after averaging the square
root of the density of $`Q`$ over the survivor registers.
These are mathematical projections. Neither lab measures them.
On each marked high register and the special high register
take $`g=(2,-1,-1)`$, assigning 2 to the indicated high endpoint.
For each candidate use the law $`Q_s`$ whose square root and
projection values are

```math
 \psi=\frac{10+g_1+g_2+g_3+\sqrt{28}\,g_*}{\sqrt{162}},
 \qquad \xi_I=1-(d+28w)/81 .
```

Indeed the numerator is at least $`7-\sqrt{28}>0`$. Its four
varying terms are centered, orthogonal and have variances
2, 2, 2 and 56. Thus $`\|\psi\|_2=1`$, and averaging removes
exactly the corresponding survivor terms.

Extend each law by zero off its crossing words. Prepare
$`p=\sum_s Q_s/4`$ using the permutation measurement in the
experiment. Its squared entries are $`10^7p(\pi^{-1}a)/120^7`$,
summing to one since $`12^7`$ permutations link any two words.
On $`p(a)>0`$ give the indicated reply probability $`Q_s(a)/(4p(a))`$
at answer $`s`$. Use cuts isolating the lesser endpoint for the
remainder and on null inputs. The indicated replies have
pre-report mass $`1/4`$ each and recover the four laws.
At the repeated pair word independent draws give all four
together with positive probability. Only the actual reply
is announced.

## Where separate bounds fail

On $`X\in\{0,1\}^7`$ let Bob select the answer minimizing
$`|v-1|`$ for $`v=|B|\xi_I/D`$. Report uniformly elsewhere.
This is a fixed lookup on $`X`$. The [enumeration](../checks/six_projections.py)
gives unique winners, also minimizing $`v-1-\ln v`$. The
selected sizes $`m=|B|\xi_I`$ are all integers.

| $`(k,d,w)`$ | $`m`$ | Count | $`(k,d,w)`$ | $`m`$ | Count |
| --- | ---: | ---: | --- | ---: | ---: |
| (3,0,0) | 432 | 4 | (4,0,1) | 424 | 4 |
| (4,1,0) | 640 | 12 | (5,1,1) | 624 | 12 |
| (4,2,0) | 632 | 36 | (5,2,1) | 612 | 36 |
| (4,3,0) | 624 | 12 | (5,3,1) | 600 | 12 |

In **just one selected box**, take uniform survivors on $`m`$
words including the selected word, with independent uniform
losses. This gives the same $`\xi_I=m/|B|`$, positive report
probability and $`w_x=1`$ on support. Thus any upper bound on
$`K_I^*`$ valid from $`(|B|/N,\xi_I)`$ alone must allow
$`\lambda v e^{1-\lambda v}`$. The refund is then at least
$`f+\ln v-\lambda(v-1)`$ even after clipping. The table gives

```math
 𝔼 v=78064/78125,\qquad
 .004633565671<-𝔼\ln v<.004633565672 .
```

Hence for any fixed $`\lambda,f`$ the resulting lower bound on
$`L`$ is at most $`\lambda(𝔼 v-1)-𝔼\ln v<.004634`$.
Every constraint on the full projection profile still allows
the displayed physical example. The next calculation shows
that the separate replacements cannot come from a single law
per candidate. They give no physical gain.

## Six values force one likely name

Keep the four patterns, allowing any crossing laws, including
laws with zeros. At each candidate use five groups $`G`$, the
three marked singletons, the special singleton and the triple
of remaining positions. Require only the following six values,
each within $`1/4000`$ of its target. In each column the named
positions are exactly those surviving high.

| Each marked singleton | Special singleton | Remaining triple | All seven |
| ---: | ---: | ---: | ---: |
| $`80/81`$ | $`53/81`$ | $`1`$ | $`50/81`$ |

Decompose the nonnegative square root $`\psi`$ on the uniform
reference into constants and centered functions in each register.
A component centered on high registers $`H`$ and low registers
$`J`$ contributes its squared norm to $`\xi_I`$ precisely when
$`H\cap I=\varnothing`$ and $`J\subseteq I`$. Form

```math
 T=4-\sum_G \xi_G+\xi_{\rm all}.
```

For $`J`$ empty the coefficient of this component's mass in $`T`$
is $`(b-1)_+`$, where $`b`$ counts groups met by $`H`$.
For nonempty $`J`$ at most one group passes, so the coefficient
is at least 3, and at least 4 when $`H`$ is empty. Since the
target gives zero, $`0\le T\le6/4000=.0015`$.

Write $`c=𝔼\psi`$ and $`h_j`$ for the centered term on
a single marked or special high register, of norm $`\sigma_j`$.
The all-high projection retains the constant and terms using
only low registers. Every term removed by the singleton
projection at $`j`$, except $`h_j`$, costs at least its squared
norm in $`T`$. Hence

```math
 \xi_{\rm all}-T/4\le c^2\le\xi_{\rm all},\qquad
 \sigma_j^2\ge1-\xi_{\{j\}}-T .
```

At the exact targets these lower bounds already sum to one.
With the stated errors, $`.785< c<.786`$, each regular
$`\sigma_j/\sqrt2>.07275`$, and $`\sigma_*^2\ge28/81-.00175`$.
Average out all but the four indicated high registers.
The result $`c+h_1+h_2+h_3+h_*+e`$ is nonnegative. The
remainder $`e`$ uses at least two groups in each term, so
$`\|e\|_2^2\le T`$.

Pin the special register to its minimum $`-t_0`$ in $`h_*`$.
Independently weight each regular register by the density
$`1-h_j/(\sqrt2\sigma_j)`$ relative to uniform. This is
nonnegative since a centered triple has maximum at most
$`\sqrt2`$ times its standard deviation by Cauchy on the
other two entries. The new mean of $`h_j`$ is $`-\sigma_j/\sqrt2`$.
The product density has squared norm $`3(3/2)^3`$. Removing
the constant and four singleton terms leaves squared norm
$`3(3/2)^3-1-2-3/2=45/8`$. By Cauchy and nonnegativity,

```math
 t_0\le c-\sum_{j=1}^3\sigma_j/\sqrt2+\sqrt{45T/8}
 <.786-3(.07275)+.0919<.66 .
```

If $`M=\max h_*\le.7645`$, the three centered entries lie
in $`[-a,b]`$ for $`a=.66`$, $`b=.7645`$. Moving mass to the
endpoints maximizes their mean square at $`(-a,a-b,b)`$.
This gives $`2(a^2+b^2-ab)/3<28/81-.00175`$, impossible.
Fix a maximizing name. Averaging $`\psi`$ over the other
registers and applying Jensen bounds its probability under $`Q`$.

```math
 p_*\ge(c+M)^2/3>(.785+.7645)^2/3>.80 .
```

## Following the name across reversals

This **pre-report marginal** is common to every pattern
with the special high register surviving. Take $`\lambda=1`$
and $`f=.05`$. For a subset of $`rD`$ box words of probability
$`p_0\ge r>0`$ under $`Q_X`$, drop the affinity weights and use
Jensen. The function $`F(\sqrt u)`$ has a concave majorant
equal to $`u`$ up to 1 and $`e^{1-1/u}`$ above 1. The linear
bound follows from $`\ln z\le z-1`$, the derivatives agree
at 1, and the exponential has negative second derivative
above 1. Applying the linear bound on the complement gives

```math
 K_I^*\le1-p_0+r e^{1-r/p_0}.
```

The bound increases with $`r`$ and decreases with $`p_0`$
by differentiation. In both cases below it is less than
$`.95< e^{-.05}`$, giving zero refund.

* For $`w=0`$ and $`k\le3`$ use the whole box, with $`r\le432/D`$
  and $`p_0=1`$.
* For $`w=1`$ and $`k\le5`$ use the third carrying the chosen
  name, with $`r\le3^5 2^2/(3D)`$ and $`p_0=p_*>.80`$.

These cases cover every answer simultaneously on 36 coin
words. Indeed put $`a=\max(|u|,3-|u|)`$ using Hamming weights,
and $`b=|z|`$ for $`t=0`$, $`b=3-|z|`$ otherwise. The largest
$`k`$ among answers with $`w=0,1`$ is respectively $`a+b,4+a-b`$.
The conditions reduce to $`a=2,b=1`$, giving $`6\cdot3\cdot2`$
choices. Elsewhere $`K_I^*\le1`$, so

```math
 L\ge(36/128)(.05)=.0140625>\delta .
```

The same conclusion holds with the four patterns and just
the indicated marginal mass bound for each answer. All other
tuples contribute at least zero at these parameters. A leading
tie therefore needs qualifying tuples to have probability
**below .389** under every coupling of the replies at each
pair word, averaged over pair words and preparations.
This is a test on particular tuples. The [earlier seven-flag
proof](reversals.md) establishes the general four-answer
exclusion in the same measurement order. The [later
proof](noisy-seven.md) covers every finite first alphabet.

Run `python3 -BS checks/six_projections.py` with assertions
enabled. The rational checks include every orientation and
all $`2^{14}`$ choices of centered registers. Logarithms use
the odd series in $`(x-1)/(x+1)`$ through degree 99 with a
geometric tail. Exponentials on $`[0,1]`$ use degree 13 plus
twice the first omitted term.
