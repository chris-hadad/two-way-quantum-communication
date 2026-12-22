# When one answer usually wins

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

The [first unrestricted finite-alphabet comparison](line-simplex.md)
covered all of these cases at five flags. The [missing-letter
proof](reversals.md#a-letter-that-can-be-lost) improves that general
bound and extends the unrestricted result to six flags. The
thresholds below give a separate test on how often one answer dominates.

A deterministic report can partition the survivor words any way
Bob likes. On five or six flags, **no such report reaches the
three-rail slope**, regardless of the number of labels. The
conclusion persists under some noise. A different answer can
be most likely at every word.

Use the [same physical experiment](four-answers.md#count-everything-the-two-laboratories-learn)
with any finite first alphabet. In the table call a word
exceptional when $`\max_s b_s(x)<p`$. A **line** consists of all
five words that agree outside one position. It is bad if it
contains an exceptional word. Count all words, even those of
probability zero.

The deficit column gives a lower bound in nats per collection
when every line is good. The last two columns give alternative
allowances for exceptional words or bad lines.

| Flags | p | Deficit | Words | Lines |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 2/3 | .003994339839 | 14 | 71 |
| 5 | .95 | .007701587975 | 308 | 1,541 |
| 6 | .95 | .004821863776 | 90 | 540 |

Multiply the third column by the fraction of good lines for
a general bound. Each of the last two columns suffices by itself
to exclude a leading tie. For instance, this test alone would
require a tie on six flags to have at least 91 words on which no
single answer gets even 95 percent of the probability. In that
row the floor at 90 exceptions is
$`.004821863776(1-90/3125)/6`$ per flag. This exceeds .000780499,
just enough for the leading comparison. The [general six-flag
bound](reversals.md#a-letter-that-can-be-lost) gives a deficit above
.005302707 nats per collection, including when more words are
exceptional. The [earlier four-answer proof](line-prices.md)
also rules out arbitrary noise with at most four labels.
The argument here has no restriction on label count.

The reason is visible on a single line. Assign each of its five
words to its most likely answer. If four are assigned to the same
answer they can all be cheap. The remaining word must still go
somewhere. We will average over every partition of five, including
five words assigned to five different answers.

## The same mass on the two sides

Fix a public preparation. Write $`D=(5/2)^n`$ and
$`\Delta=\ln D-H(X\mid E,S,R)`$. For each s draw a reply r before
applying the likelihood, with weight $`\mu_s(r)=\sum_a p_a q_s(r\mid a)`$
and pair law $`Q(a)=p_a q_s(r\mid a)/\mu_s(r)`$ when that weight
is positive. On the [box of survivors for one orientation](three-reports.md#what-the-different-orientations-share)
put

```math
 m_x=DQ_X(x),\quad b=b_s(x),\quad t=\mathrm{𝔼}_Q b_s(X),\quad
 P=b_s(X)Q/t\quad(t>0).
```

Use $`\psi(m)=1-m+m\ln m`$, $`\ell(b,t)=b\ln(b/t)-b+t`$ and
$`c_x=b\psi(m_x)+m_x\ell(b,t)`$. Drop the second term at zero
mass. At zero t, b vanishes wherever m is positive. Expanding,

```math
 \sum_x c_x+Dt I_P(X;E)=\sum_x b_s(x)+Dt[\ln D-1-H_P(X\mid E)] .
```

The sums are on the whole box. At zero t the sum of likelihoods
remains. The loss and reply determine the orientation, and its
actual mass with this answer and reply is $`\mu_s(r)t/2^n`$.
Adding over boxes, using all likelihoods and replies, gives

```math
 G=5^{-n}\sum_{s,r,x}\mu_s(r)c_x\le\Delta .
```

On a line, each half sums to the **same h** in units of
$`m_x`$. The halves use the same law of pairs and reverse one
orientation. Write $`u_x=5^n\Pr(X=x)`$ before the report and
let u be its mean on the line. For each answer separately the
mean of $`m_x`$ over replies is $`u_x`$, because each pair word
compatible with x gives x in exactly one orientation. Thus the
mean of h is $`5u/2`$. For positive u replace m by $`m'=m/u`$
and h by $`h'=h/u`$, keeping b and t fixed. Summing over the
line and all answers gives the exact identity

```math
 \frac15\sum_{s,r}\mu_s(r)\sum_{x\text{ on line}}c_x
 =\psi(u)+\frac u5\sum_{s,r}\mu_s(r)\sum_{x\text{ on line}}c'_x .
```

Here $`c'_x`$ uses the scaled mass. At zero u the left side is one.

## How much does one color cost?

On a good line color each word by its unique most likely answer.
Fix one answer. Suppose k words in a half of the line have that
color, with $`k>0`$. Let $`d=h'/k`$ and $`e=1-p`$. The scaled
cost for the entire half is at least $`kL(d)`$, where

```math
 \begin{aligned}
 t_r&=e+(p-e)r,\\
 J(r)&=rp\ln p+(1-r)e\ln e-t_r\ln t_r,\\
 L(d)&=\min_{0\le r\le1}\big\{p\psi(dr)+dJ(r)\big\}.
 \end{aligned}
```

Here r is a fraction of mass. Take the actual fraction on the
colored words. Jensen on their first cost term gives the part
in $`\psi`$. For the other term, take the means of b on the two
groups with weights $`m'_x`$, then minimize over the common t.
The Jensen gap for $`b\ln b`$ increases with the larger mean and
decreases with the smaller one. These means are at least p and
at most e respectively, giving the term in J. Use continuity for
an empty group. For $`h'=0`$ the cost is at least kp directly.
A half without that color need pay nothing in this estimate.

At positive d the objective has second derivative in r equal to
$`d[p/r-(p-e)^2/t_r]>0`$. The first derivative divided by d is
$`p\ln(dr)+J'(r)`$. Its zero moves left as d increases. The
minimum stays at 1 up to $`d_*=\exp(-J'(1)/p)>1`$, then moves
into the interior. Until then $`L=p\psi`$. Afterward
$`L'=J-rJ'=\ell(e,t_r)>0`$ decreases. In particular L increases
for $`d>1`$.

## Just six evaluations

For a slope a write $`B(a)=p[1-\exp(a/p)]`$. The line
$`B(a)+ad`$ supports $`p\psi(d)`$ from below. For nonpositive
a it stays below L by monotonicity after the transition. For a
positive slope it suffices to check the desired upper endpoint
of d, by concavity on the part past the transition. To evaluate
L from below, use a tangent in r for any $`0<r\le1`$ and take
the lesser of its two endpoint values,

```math
 L(d)\ge p+d\min\left\{e[\ln(e/t_r)-r],
     \ p[\ln(drp/t_r)-1]+(1-r)e\right\}.
```

Use the following parameters. The last three rows give r at
each of the three evaluation points.

| Parameter | $`p=2/3`$ | $`p=.95`$ |
| --- | ---: | ---: |
| M | 5.31 | 17 |
| c | .022 | .05 |
| $`b_1`$ | .0224 | .0514 |
| $`b_2`$ | .0456 | .1055 |
| $`b_3`$ | .0462 | .102 |
| s | .0165 | .036 |
| C | .00652 | .0147 |
| a | .06 | .25 |
| r at M | .1678 | .00924 |
| r at $`M/2`$ | .3624 | .0219 |
| r at $`11/6`$ | .562 | 1 |

Temporarily call the scaled total h, and use s as the positive
constant in this table. If there are $`k=1,2`$ words of a color
in the entire line and they lie together, the mean per word is
at least $`c\min(h,M)-b_k`$. Indeed $`B(kc)\ge-b_k`$ and
$`L(M/k)>cM-b_k`$. Beyond M use monotonicity. A split pair can
use the one-word estimate on both sides since $`b_1\le b_2`$.
Three together get $`b_3-sh`$ per word by $`B(-3s)\ge b_3`$.

Three other cases require attention.

* For a group of five split 1 and 4, add the one-word estimate
  to four times the supporting line of slope $`-c`$ at $`d=h/4`$.
  The terms in h cancel up to M and $`4B(-c)-b_1>5C`$.
* For five split 2 and 3, twice the two-word estimate and three
  times the line of slope $`-2c`$ at $`d=h/3`$ give
  $`3B(-2c)-2b_2>5C`$. Both estimates for a group of five extend
  past M by monotonicity of the individual L terms.
* For three split 1 and 2, set $`H=11/6`$. We have
  $`L(H)>\max(B(a)+aH,3b_3-3sH)`$. Up to H take slope a on
  the singleton and $`-a-3s`$ on the pair. The constant
  $`B(a)+2B(-a-3s)>3b_3`$ pays the target $`3(b_3-sh)`$.
  Above H the singleton alone pays by monotonicity.

A group of four may pay zero. For groups of one or two, add a
fee of $`c(h-M)_+`$ per assigned word to remove the cap.
All bounds are now affine, so average at $`h=2.5`$ separately
for each answer. In each of the seven integer partitions of
five, the resulting mean per word is at least C. At $`p=2/3`$
the partition 4 and 1 gives exactly
$`(2.5c-b_1)/5=.00652`$. Coloring was only for the calculation.
No physical labels have been merged.

## Pay the fee from the original costs

Return to unscaled h. Use $`(u_0,L_0,\tau)`$ equal to
$`(.885,4.69,19)`$, $`(.8,13.6,17)`$, $`(.8,13.6,38.5)`$ in
the order of the first table. Since $`L_0\le Mu_0`$, the
original fee $`c(h-L_0)_+`$ covers u times the scaled fee for
$`u\ge u_0`$. Thus a good line including the fee costs at least
$`\psi(u)+uC\ge1-\exp(-C)`$ per word there. Below $`u_0`$,
$`\psi(u)\ge\psi(u_0)>C`$ suffices.

In a fixed box let $`W_x`$ sum $`(h_i-L_0)_+`$ over charged
directions at x and divide by n. Each box line has at most two
charged words, both with $`b\ge p`$. The j contributing lines
through x have total mass at most $`D+(j-1)m_x`$ when $`j>0`$.
Therefore $`W_x\le(D-L_0)/n\le\tau`$ for $`m_x\le L_0`$.
Always $`W_x\le D-L_0`$.

At $`m=m_x>0`$ and $`t>0`$, minimize $`\tau c_x-W_x b`$ over
$`b\ge0`$. Its minimum is

```math
 \tau t\left[m-\exp\left(1-\frac{1-W_x/\tau}{m}\right)\right].
```

At zero m or t the original difference is nonnegative. Bound
the bracket below by $`P(m)-(11/4)W_x/\tau`$ with
$`P(m)=m-\exp(1-1/m)`$, $`P(0)=0`$. For $`m\le L_0`$ use the
exponential chord from zero to one in $`W_x/\tau`$ and
$`\exp(1)<11/4`$. Otherwise the derivative of the exponential
in this variable is at most
$`\exp(1+((D-L_0)/\tau-1)/L_0)/L_0 < 11/4`$.

Now $`P\ge0`$ and $`P''\ge0`$ for $`m\ge1/2`$. The tangent
at 1.36 for the first case and at two for the others has
slope at least $`11/(2\tau)`$ and is positive at $`L_0/4>1`$.
Hence $`P(m)\ge11(m-L_0/4)_+/(2\tau)`$. Each box line has at
most four words. Summing P along it pays for up to two charged
words. Average directions and use the same t throughout the
box to obtain $`\sum W_x b\le\tau\sum c_x`$. The actual fee is
at most $`c\sum W_x b/p`$. Dropping the nonnegative costs on
bad lines gives the bound for fraction f of good lines,

```math
 \Delta\ge G\ge\frac{f(1-\exp(-C))}{1+c\tau/p}.
```

Each exceptional word spoils at most n lines out of $`n5^{n-1}`$.
The [checker](../checks/dominant.py) compares the result with
$`n[\ln(5/2)-(5/6)\ln3]`$. It verifies both the allowed counts
and the first count beyond each guarantee. This is a limit of
the estimate. It gives no winning protocol.

```sh
python3 -BS checks/dominant.py
```

The calculation uses rational numbers. Reduce logarithms to
$`1\le x\le2`$ and take the odd series through power 35 at
$`(x-1)/(x+1)`$ with a geometric remainder. For exponentials
on $`[0,3]`$ use degree 36 and a geometric tail. For negative
arguments invert the bounds.
