# An all-length test using the actual likelihoods

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#how-many-answers)

Let J be uniform on all $`5^n`$ possible survivor words of the
[ordered experiment](counted.md). For any finite
stochastic first report, measure

```math
L_2=\sum_s\sqrt{𝔼_J b_s^2},\qquad
 p_s=𝔼_J b_s,\qquad
 W_2=\max_{s,j}\Vert b_s/p_s-b_j/p_j\Vert_{2,J}.
```

Delete only identically zero answers. No preparation is presumed
in either quantity. Proportional subdivisions preserve both.

**For every length from eight on, a leading tie requires**

```math
L_2^2>1.647966,\qquad
 W_2\sqrt{1-\sum_s p_s^2}>1.13839 .
```

In fact if either strict requirement above fails,
$`Y/n < \ln(5/2)-.000781`$ nats for every joint pair law
and separating reply, with both cut shapes and all the
actual announcements. These implications hold independently
of how many rare outcomes appear. If at least one requirement fails at each public
preparation, the same bound holds for their mixture. The converse implication is not claimed.

The sum of RMS norms can be much smaller than the sum of
maxima. It weights a high likelihood on a small set quite
differently. At eight one can have hundreds of thousands
of distinct likelihoods and a sum of maxima well above four
while passing the exclusion below. For example take all
$`N=390625`$ words as output labels and
$`b_s(x)=(1-\theta)/N+\theta\mathbf{1}_{\{x=s\}}`$ with
$`\theta=1/1000`$. The sum of maxima is $`1+(N-1)\theta>391`$.
Here $`L_2^2=1+(N-1)\theta^2 < 1.391`$. The same answer holds
after arbitrary processing of this report followed by one
coherent root per new outcome, since the triangle inequality
prevents $`L_2`$ from increasing. This is a restriction on
the first experiment. The unrestricted eight-flag case
remains open.

## One random box with all its loss rows

Put $`C=\ln(5/2),\ D=e^{nC},\ \delta=.000781`$.
Fix a public input distribution on A. At *each* first answer s
use this same input and Alice's kernel $`q_s(r\mid A)`$ to
sample A and the hypothetical reply r before applying the
first likelihood. Let $`\mu_s(r)`$ be that reply probability.
At a reply of positive weight orient the pair word into any one
of its boxes by selecting the survivor side at each position.
All $`2^n`$ patterns use the same pair law conditional on s,r
in this hypothetical experiment. Write h for the survivor
distribution in the box, $`t=\sum_x h_x b_s(x)`$ and
$`z=\text{box size}/D`$.

For the comparison law choose s with **any** positive weights
$`a_s`$ summing to one. Choose r as just described, then select
sides by fair independent coins. Use $`𝔼_0`$ for this
law and put $`T=t/a_s`$. Actual boxes have density T,
so $`𝔼_0 T=1`$. Inside one with $`t>0`$, the survivor
law is $`u_x=h_x b_s(x)/t`$ and the conditional losses at x
retain their true hypothetical distribution there. Let v
be the within-box conditional entropy of X given E, minus
$`\ln D`$. Then $`v\le\ln z`$ and
$`𝔼_0 T v=Y-nC`$, since E and r already determine
the sides. On a null box take $`v=\ln z`$ for convenience.

For any $`q\ge1`$ and a positive box,

```math
\ln\sum_{x\ \mathrm{in\ box}} b_s(x)^q
 \ \ge\ H(u)+q\sum_x u_x\ln b_s(x)
 = H(u)+q\ln t+qD_{\rm KL}(u\Vert h)
 \ \ge\ \ln D+v+q\ln t .
```

This is log-sum on actual support. Multiplying out before
summing includes $`t=0`$ with zero on the lower side. Each
reply partitions the full word alphabet. Therefore

```math
\boxed{\quad
 𝔼_0 T^q e^v\le\sum_s a_s^{1-q}𝔼_J b_s^q .
 \quad} \quad\text{(1)}
```

For $`q=1`$ the budget is one. For $`q=2`$ choose $`a_s`$
proportional to the RMS norm of the column. This gives
$`L_2^2`$ on the right. Choosing p instead gives

```math
L_2^2\le \sum_s 𝔼_J b_s^2/p_s
 =1+\tfrac12 \sum_{s,j}p_sp_j\Vert b_s/p_s-b_j/p_j\Vert_{2,J}^2
 \le1+\tfrac12 (1-\sum_s p_s^2) W_2^2 . \quad\text{(2)}
```

The first inequality is Cauchy. In (1) use the **same**
comparison weights for both powers. There is no conditioning
on a recorded finer measurement.

## A scalar bound without the posterior variables

Assume $`Y/n\ge C-\delta`$. Pick $`H,b,\tau>0`$ with
$`\lambda=b-H/2\ge0`$. Define

```math
A=H+\lambda-b\ln\tau,\qquad a=\lambda/\tau,\qquad
 f(x)=\frac{[H+b\ln(x/\tau)-\lambda(x/\tau-1)]_+^2}{4x}.
```

For fixed v, completing a square gives

```math
T(A+bv-a e^v)-T^2 e^v\le f(e^v).
```

This also holds when the coefficient of T is negative. On
the positive branch the derivative of f has the sign of
$`\lambda(1-x/\tau)-b\ln(x/\tau)`$. Thus $`f(e^v)`$
is bounded by $`f(\min(z,\tau))`$. Use both powers of
(1) to conclude

```math
L_2^2\ge A-b n\delta-a-𝔼_0 f(\min(z,\tau)). \quad\text{(3)}
```

This leaves only the fair side counts. A reply containing j
singleton cuts, with k four-site choices and i three-site
choices, gives $`z=4^k3^i2^{n-j-i}/D`$ with probability
$`2^{-n}\binom jk\binom{n-j}i`$. Take the largest mean in
(3) over all $`0\le j\le n`$, including replies the preparation
never uses.

[The integer check](../checks/reports/boxes.py) covers every length from 8
through 128. Use $`H=3.9,b=51.7,\tau=1.078`$ at eight. The
worst j there is zero and the lower bound exceeds 1.647966.
Seven further rows give at least 1.693044. The check covers
12,082,455 count classes. Rounded logarithms use the positive
odd series for $`2\mathop{\mathrm{atanh}}\nolimits ((x-1)/(x+1))`$ through
degree 89 with a geometric tail. The scale is $`10^{18}`$.
Round A downward, the clipped numerator and squared penalty
upward. The clipping threshold uses exact rational comparison.
Binomial weights, constants and the final lower comparison
use integers or fractions. The proof uses no optimization output.

The same computation gives a slightly sharper **necessary**
condition using the actual tie. Use
$`\delta=.000780492>\ln(5/2)-5\ln(3)/6`$ at eight.
Then $`L_2^2>1.64817669`$. Above eight the earlier bounds
already suffice for the same conclusion, including the tail
below. Thus at every length from eight onward a leading tie
requires $`W_2\sqrt{1-\sum p_s^2}>1.13857`$.

## An analytic tail and an all-length rate test

Let $`L_q=\sum_s\Vert b_s\Vert_{q,J}`$ for $`1 < q < \infty`$.
Take $`a_s`$ proportional to these norms. For $`0\le\theta\le1`$
put $`k=(1+(q-1)\theta)/q`$. Jensen under the actual law
and Hölder under the comparison law give

```math
e^{-kn\delta}\le𝔼_0 T e^{kv}
 \le L_q\left(𝔼_0 z^\theta\right)^{1-1/q}.
```

The argument works at any length with $`\delta=C-Y/n`$
as well. At fixed reply the fair side product and concavity
give

```math
𝔼_0 z^\theta\le
       \left(\frac{(4/5)^\theta+(6/5)^\theta}{2}\right)^n .
```

The more unequal singleton cut can only lower this moment.
At $`q=2,\theta=1/2`$, the logarithm of the bracket is at most
$`\ln6/4-C/2+\ln^2(3/2)/32`$, since
$`\ln\cosh x\le x^2/2`$ by differentiation. Thus
$`\ln L_2^2>.0038964 n`$ at the proposed threshold,
enough from 129 on. This finishes the proof.

For comparison, a subexponential $`L_2`$ needs
$`C-Y/n\ge.0033786-o(1)`$ by the same calculation.
There is room for a [gain over silence](rare-columns.md)
even at exponentially small diameter. The [coding theorem](report-cost.md)
explains how that can happen without contradicting the bound.
