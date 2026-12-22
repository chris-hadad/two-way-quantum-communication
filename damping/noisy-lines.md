# Charging a word on all seven lines

[Research home](../README.md) · [Amplitude damping](README.md) · [Seven and eight saved blocks](../contents.md#seven-and-eight-saved-blocks) · [Checks](../checks/README.md#any-finite-report-at-seven)

This is the proof of the [seven-block theorem](noisy-seven.md).
The two laboratories can choose the preparation and both
measurements together. The price of one first answer will
depend on what **all** the others can do at each name.

[The two competing profiles](#the-two-competing-profiles)
· [The local inequality](#the-local-inequality)
· [How the prices cancel](#matching-the-prices)
· [The continuous check](#verifying-the-local-inequality)
· [The last average](#the-last-average)
· [Programs](../checks/README.md#any-finite-report-at-seven)

## Which law enters each step

Use nats. At one preparation write $`n=7`$, $`N=5^n`$,
$`D=N/2^n`$. An occupied pair word A has probability p. Given
A, all orientations into survivors X and losses E are equally
likely. The weight of a history with first answer s and reply r is

```math
 2^{-n}p(A)b_s(X)q_s(r\mid A).
```

Both kernels are complete everywhere. Each r separates the
two ends of each pair. Its cut sides for X are determined by
E and r. After [the local announcements](counted.md#what-each-lab-can-do),
distinct possible X have distinct orthogonal labels at both
labs and the environment factors out. The normalized weights at
fixed E, s, r are the Schmidt probabilities. Thus the yield on
repetition is $`Y=H(X\mid E,S,R)`$. A zero-credit rejection
can be completed by legal separating cuts for this upper bound.

For each s form the **hypothetical** reply law and the corresponding
distribution Q on pairs,

```math
 \begin{aligned}
 \mu_s(r)&=\sum_A p(A)q_s(r\mid A),\\
 Q(A)&=p(A)q_s(r\mid A)/\mu_s(r).
 \end{aligned}
```

Use Q only at positive denominator. For **each** s the mixture
over replies returns p. There is no first likelihood in Q.
A choice of survivor side at each cut gives a box of survivor
words. The 128 boxes of r all use the same Q. Within a box one
end of each pair gives X and the other gives E. Write

```math
 \begin{gathered}
 b=b_s(x),\quad m_x^0=D Q_X(x),\quad t^0=\sum_x Q_X(x)b_s(x),\\
 P(A)=b_s(X)Q(A)/t^0 \quad (t^0>0).
 \end{gathered}
```

P is the actual law in the box. Its loss distribution can differ
from that of Q. The box occurs with weight $`\mu_s(r)t^0/128`$.
For a word charge use

```math
 \begin{aligned}
 \psi(m)&=1-m+m\ln m,\\
 \ell(b,t)&=b\ln(b/t)-b+t,\\
 c(m,b,t)&=b\psi(m)+m\ell(b,t).
 \end{aligned}
```

At zero mass keep b. At zero likelihood keep $`mt`$. At zero
box mean all products $`m_x^0 b`$ vanish and the cost is b.
Expanding $`\ln(m_x^0 b/t^0)=\ln(D P_X(x))`$ gives

```math
 \begin{aligned}
 &\sum_{x\ \mathrm{in\ box}} c(m_x^0,b,t^0)+Dt^0 I_P(X;E)\\
 &\qquad=\sum_{x\ \mathrm{in\ box}} b
          +Dt^0(\ln D-1-H_P(X\mid E)).
 \end{aligned}
```

Drop terms weighted by a zero box mean. Multiply by
$`\mu_s(r)/N`$ and sum over answers, replies and boxes.
Each reply partitions every word, even an unused word. By
completeness, the first term on the right sums to one and
the total actual weight is also one. We get

```math
 \Delta=\ln D-Y=\Psi+K+J,
```

where the three nonnegative terms come respectively from
$`b\psi`$, $`m^0\ell`$ and mutual information. The middle
one is the actual mean of $`D_{\rm KL}(P\Vert Q)`$.

## Lines and losses

Fix a direction i and all the other survivor names. This gives
a line of five words. For each first answer the heights b down
that line have sum $`B_s`$. Give the answer weight
$`\omega_s=B_s/5`$ and, for positive weight, put
$`\beta_x=b_s(x)/B_s`$. The weights sum to one. We use
one scale for the **entire** line,

```math
 \begin{gathered}
 u_x=N\Pr_p(X=x),\qquad v=\tfrac15\sum_{x\ \mathrm{on\ line}}u_x,\\
 z=\min(1.062,\max(.9711,v)).
 \end{gathered}
```

The two halves of the line sit in two different boxes.
Give a pair xy at i the mass $`m_{xy}`$ equal to $`D/z`$ times
its Q probability jointly with the fixed other survivor names.
Only crossing pairs occur. Their degrees are $`m_x=m_x^0/z`$.
Both halves have the same total mass h, the sum of the edge
masses. Put $`h_i^0=zh`$. At each answer, averaging over
its hypothetical reply gives

```math
 \mathrm E_{\mu_s}m_x=u_x/z,\qquad
 \mathrm E_{\mu_s}h=2.5v/z .
```

Indeed a pair word containing x realizes it on exactly one
orientation, and averaging Q returns the same p at every s.
Each half uses its own $`t=t^0/B_s`$.

Choose a least likely name j on the line for this answer.
Ties can follow any fixed order before choosing r. Write
$`a=Q(j\in A_i)`$. On the half opposite j this is the probability
under Q of losing j, **before** conditioning on the other survivor
names. At positive weight on x the actual conditional probability
is $`m_{xj}/m_x`$. Use the test

```math
 \begin{aligned}
 M_o&=\sum_{x\ \mathrm{opposite}\ j}m_x\beta_x,
 & d_o&=\sum_{x\ \mathrm{opposite}\ j}m_{xj}\beta_x,\\
 L_o&=M_o\,d_{\rm Bern}(d_o/M_o\Vert a).
 \end{aligned}
```

Here $`d_{\rm Bern}`$ is binary relative entropy. Set $`L_o=0`$
at zero $`M_o`$. At a null reference event the actual probability
is zero. To pay for the test use, in a positive box,

```math
 \begin{aligned}
 &\mathrm E_{P_X} D_{\rm KL}(P(E_i\mid X)\Vert Q_{E_i})\\
 &= I_P(X;E_i)+D_{\rm KL}(P_{E_i}\Vert Q_{E_i})\\
 &\le I_P(X;E)+D_{\rm KL}(P\Vert Q).
 \end{aligned}
```

At each x keep only the binary event just specified when x
is opposite j. Convexity on that half gives the displayed
test. Thus $`z\omega_s L_o`$, summed over s with reply weights
and averaged over uniform transverse words and directions,
costs at most $`K+J`$. We may use

```math
 k=.84,\qquad \delta=1-k,\qquad \lambda=.145 ,
```

retaining $`b\psi(m_x^0)+k m_x^0\ell(b,t^0)`$ per word and
adding $`\lambda`$ times the loss test. Indeed
$`k+\lambda\le1`$ and $`\lambda\le1`$.

## The local inequality

Here is the only step requiring a subdivision. The
[verification below](#verifying-the-local-inequality) works
on all sorted probability vectors of length five. Work at a
single positive column, reserving the same choice for every
reply and cut. Write

```math
 \begin{gathered}
 f=.005485,\quad c_* =.00313,\quad q_L=-.046,\quad q_H=.0225,\\
 .008\le \sigma_x\le .01142,\qquad U=\sum_x\beta_x\sigma_x .
 \end{gathered}
```

The entry selected by the subdivision is a **rule**. It fixes
its class, nominal slope $`s_i`$, incidence weight w and the
formula for its mass price p. This p and the coefficients
$`q_x`$ in the next table are unrelated to the preparation and
reply probabilities. The two classes are called P and Q only
in the price table and the computations. Neither is a choice
of physical state.

| Class | Nominal slope | Price p | Incidence weight | Coefficient at x |
| --- | ---: | --- | --- | --- |
| P | .01106 | $`-U`$ | 0 | Any $`q_x\in[q_L,q_H]`$ |
| P | .01023 | Fixed in $`[-.008,.011]`$ | 0 | Any $`q_x\in[q_L,q_H]`$ |
| Q | .01023 | Fixed in $`[.100\max\beta_x-.01142,.035]`$ | $`0\le w\le.064`$ | $`q_L`$ |

A positive w requires $`\beta_j\le.05`$. With
$`R_x=(q_H-q_x)/(q_H-q_L)`$, the correction is

```math
 D_s=
 \begin{cases}
 -c_*\sum_x\beta_x R_x &\text{in P},\\
 c_*(5\max_x\beta_x-1)&\text{in Q}.
 \end{cases}
```

Each half of the line gives a payment. On $`.5\le h\le10`$
the ordinary payment of a half is

```math
 \sum_{x\ \mathrm{in\ half}} [k c(m_x,\beta_x,t)+q_x m_x\beta_x].
```

For a singleton take the minimum over t, at $`t'=\beta_x`$.
A half of size at least two may instead have the following
payment. Outside that interval use this payment for both halves,

```math
 \sum_{x\ \mathrm{in\ half}}\beta_x
 \left[k+\frac{\delta-\bar\rho_i}{.9711}-.00194+\sigma_x h\right].
```

Here $`\bar\rho_i`$ is .9644 at the higher nominal slope and
.8920 at the lower one. We call this the marked payment. With
G the sum of the two applicable payments, the verified inequality is

```math
 \begin{aligned}
 &G-\sum_x q_x\beta_x+p(h-2.5)\\
 &\quad +w(.3835-a)+\lambda L_o\\
 &\qquad\ge f+(U-s_i)/2+D_s .
 \end{aligned}
```

For each sorted column one rule works over every legal cut,
all $`0\le h\le630`$, all degrees, edge masses, half parameters
and $`0\le a\le1`$, and every allowed choice of slopes and
coefficients. We only use a positive loss payment on two ordinary
halves. The rules can therefore be selected on **all** lines
before deciding any $`\sigma_x`$ or $`q_x`$.

## The two competing profiles

Why allow so many coefficients? Try the local inequality with
one common q and no correction $`D_s`$. Set the actual slopes to
the nominal slope. For a likelihood uniform on just two names,
put both names together and give each degree $`h/2`$. Use the
same conditional distribution on the other side from both
names, with probability a on j. Set t equal to the active height
on the first side and zero on the other. The loss test vanishes.
Even with $`a=1`$ the two-name example is possible. Every
fixed price gives at most .004 at $`h=2`$, since p is then at
least −.008. For the floating price $`p=-.01106`$, minimize
over h to get, with $`d=2`$,

```math
 V_d=k(1-e^{(-q-dp)/k})-q-2.5p .
```

This is below f at $`q\le .013`$ by the quadratic lower bound
on the exponential. At $`q=q_H`$ it exceeds .00552.

Now take four equal active names. Split them two and two,
letting j have zero degree and $`a=0`$. Or separate all four
from j and use $`a=1`$. Give each active name degree $`h/d`$
with d respectively two and four. Both arrangements still
allow zero loss test. Minimize h separately and weight the
latter comparison by .3835 and the former by .6165. This kills
w and leaves $`.6165 V_2+.3835 V_4`$. For $`.013\le q\le q_H`$
this average increases in p at nonpositive p and decreases in
q at nonnegative p, by differentiation. At $`q=.013`$ its
upper tangent in p at .023 is below .00252 throughout
$`[0,.035]`$. The minimizers $`h=d\exp((-q-dp)/k)`$ all lie
inside the ordinary interval. [Rational checks](../checks/seven/prices.py)
verify these comparisons.

This rules out the **uncorrected local argument** with a common
q in this range. It does not assert that a joint physical
protocol realizes these tests. It suggests letting the four-name
answer keep the low coefficient while adjusting the two-name
answer only where they overlap.

## Matching the prices

For each physical site name on the line let

```math
 t_x=\sum_{s\ \mathrm{in\ Q}} b_s(x),\qquad T=\max_x t_x,\qquad
 Y_Q=\sum_{s\ \mathrm{in\ Q}}\omega_s .
```

These occupancies are distinct from the half parameter t. On
the P columns use $`R_x=(T-t_x)/(1-t_x)`$ if $`t_x < 1`$ and
zero otherwise. Fill in q from the definition of R. Completeness
at x now gives

```math
 \sum_s b_s(x) q_x = q_H-(q_H-q_L)T=\bar q .
```

This is the same at **all five names**. P costs $`c_*(T-Y_Q)`$.
The Q correction pays for it, since

```math
 \sum_s\omega_s D_s =
 c_*\left(\sum_{s\ \mathrm{in\ Q}}\max_x b_s(x)-T\right)\ge0.
```

The inequality can be strict when distinct Q answers peak at
different names. This is where the entire answer list enters.
Its length has disappeared.

Define $`C=\bar q+2.5\sum_s\omega_s p_s`$, using the mass prices
in the table. On the low side, $`\sum_{\mathrm Q}\omega_s\max\beta_x
\ge T/5`$ gives

```math
 C\ge q_H-2.5(.01142)-.0685T+.05T\ge-.02455 .
```

On the high side, use $`Y_Q\le T`$ to get
$`C\le\max(q_H+2.5(.011),q_L+2.5(.035))=.05`$.
Thus $`.9711\le e^{C/k}\le1.062`$. The choice of scale could
be made in advance, even though the mass prices will depend
on the slopes through other lines.

### The cost of incidence

The loss test used a reference probability a from a hypothetical
reply. It could be low on many lines. To see how far this can
go, for each direction i and physical name j put

```math
 W_{ij}=\mathrm E_{\mathrm{lines\ in\ }i}
    \sum_s z\omega_s w\,\mathbf{1}_{\{j\ \mathrm{chosen}\}} .
```

Use the uniform mean over lines. With $`W_i=\sum_j W_{ij}`$,

```math
 W_i\le W=.064(1.062)=.067968,\qquad
 W_{ij}\le B_*=\frac{.8W}{.95}.
```

Indeed for fixed j, $`\sum_s\omega_s(1-\beta_j)=4/5`$ by
completeness. A charged column selecting j has
$`1-\beta_j\ge .95`$. This includes lines with zero prior
probability.

Write angle brackets for the uniform mean on all words. Put

```math
 \begin{aligned}
 \gamma(x)&=\frac2n\sum_i(W_{i,x_i}-W_i/5),\\
 A(x)&=\delta(e^{-\gamma(x)/\delta}-1)+\gamma(x).
 \end{aligned}
```

Here A with argument x is an adjustment, distinct from the
occupied pairs. For every nonnegative m we have

```math
 \delta\psi(m)+\gamma(x)(m-1)+A(x)\ge0
```

by minimization in m. To the retained word cost add
$`b[\gamma(x)(m_x^0-1)+A(x)]`$. Together with the incidence
charges $`z\omega_s w(.3835-a)`$ this addition costs at most
zero in the mean. Indeed the linear term averages to

```math
 \langle\gamma(u_x-1)\rangle=
 \frac1n\sum_{i,j} W_{ij}(2\Pr_p(X_i=j)-.4).
```

Averaging a over hypothetical replies at each s gives exactly
$`2\Pr_p(X_i=j)`$. It remains to show that
$`\langle A\rangle\le.0165\overline W`$, with
$`\overline W=\sum_i W_i/n`$.

The uniform word has independent letters for **any** preparation.
For one letter write $`Z=W_{i,j}`$ with j uniform. At any $`t\ge0`$,

```math
 \ln\mathrm E e^{-t(Z-\mathrm E Z)}\le .08 t^2 B_* W_i .
```

To prove it, fix the sum $`W_i`$ and maximize the exponential
mean over the five entries. By convexity use a vertex of their
capped simplex. It has at most two positive entries since
$`W < 2B_*`$. At zero tilt the variance is at most $`.16B_*W_i`$.
Below the cap use $`.16W_i^2`$, and above it use
$`B_*W_i/5-W_i^2/25`$.

Tilting by $`e^{-t Z}`$ leaves the probability of a positive
entry at most two fifths. The tilted variance has derivative
minus the third central moment. If m and v are the tilted
first and second moments and m is positive, Cauchy's inequality
gives $`v\ge 2m^2`$ and $`\mathrm E Z^3\ge v^2/m`$ under the
tilt. Thus the third central moment is at least
$`(v-m^2)(v-2m^2)/m\ge0`$. A zero mean is immediate. Integrate
the variance bound twice to get the logarithmic inequality.

Since $`\langle\gamma\rangle=0`$, independence and the chord
of the exponential from zero to W yield

```math
 \langle A\rangle\le
 \delta\left[\exp\left(\frac{.32 B_*\overline W}{n\delta^2}\right)-1\right]
 \le .016411\,\overline W .
```

### The same word on seven lines

On every line and for each first answer we already have a
nominal slope $`s_i`$. Give null columns either nominal slope
and no charges. At a word x use all n lines through x for
the same s to define

```math
 \begin{aligned}
 \sigma_x &= \frac1n\sum_i s_i-\frac nD\gamma(x),&
 \rho_i&=\frac Dn s_i,\\
 T_i(x)&=\{\sigma_x(h_i^0-m_x^0)-\rho_i+\gamma(x)\}
                          [b-18t^0]_+ .
 \end{aligned}
```

The range $`-.4W\le\gamma\le1.6W`$ gives
$`.008\le\sigma_x\le.01142`$. At a fixed reply all n directions
through x use **the same box mean** $`t^0`$. The half total
$`h_i^0`$ is the unscaled mass on the part of the line inside
that box. Remove x from each such part. What remains partitions
its distance-one neighbors inside the box. Therefore

```math
 \sum_i(h_i^0-m_x^0)\le D-m_x^0,\qquad
 \sum_i(\rho_i-\gamma)=D\sigma_x .
```

It follows that $`\sum_i T_i(x)\le0`$. We can add this signed
transfer in each direction. Only the last factor is clipped.
Dropping negative transfers would invalidate the argument.

## Justifying the two half payments

Reserve $`k b(1-z+m_x^0\ln z)`$ at each word for later. After
subtracting it, divide the retained word cost with the adjustment
and transfer by $`zB_s`$, then add $`q_x m\beta`$. Here
$`m=m_x,\ \beta=\beta_x`$. Expansion gives

```math
 \begin{aligned}
 G_x={}&k c(m,\beta,t)+q_xm\beta\\
   &+\frac{\beta}{z}[\delta\psi(zm)+\gamma(zm-1)+A(x)]\\
   &+\left[\sigma_x(h-m)-\frac{\rho_i-\gamma}{z}\right]
       [\beta-18t]_+ .
 \end{aligned}
```

This uses homogeneity of $`\ell`$ in its two arguments. A zero
column has no reserve or transfer and a nonnegative retained
cost so it can be omitted. Always $`h\le D/.9711 < 630`$.

Call a name marked if $`\beta>18t`$ on its half. At an unmarked
name the last line vanishes and the middle line is nonnegative.
This proves the ordinary payment on an unmarked half.

For a singleton with $`h=m\ge .5`$, the ordinary **minimum**
over t is still valid when marked. The potentially negative
transfer can be taken from the likelihood cost. Indeed, put
$`d=(\rho_i-\gamma)/z`$. Minimize
$`kh\ell(\beta,t)-d(\beta-18t)`$ over t. The result is

```math
 \beta[kh\ln(1+18d/(kh))-d]\ge0.
```

Use the lower d in the logarithm, the upper one outside, and
monotonicity of $`h\ln(1+c/h)`$ at positive c. See
[the scalar bounds](../checks/seven/scalar.py). This leaves
$`k\beta\psi(h)+q_xh\beta`$, the ordinary minimum at
$`t'=\beta`$. No other charge uses the minimizing argument.
The full ordinary cost at the physical t would be too large.
For example at $`m=z=1,\gamma=0,t=\beta/36>0`$ the deduction
is $`\rho_i\beta/2`$.

### A half with a mark and the two exterior intervals

The marked payment will cover any half with at least one
marked name. It also works on **both** halves for
$`h\le .5`$ or $`h\ge10`$, with or without a mark. Write its
coefficient as $`F_x`$ and use

```math
 \begin{aligned}
 F_x&=k+(\delta-\bar\rho_i)/.9711-.00194+\sigma_x h,\\
 d_x&=\sigma_x h-(\rho_i-\gamma)/z,\\
 d_0&=(.89198-1.6W)/1.062,\qquad L=18.
 \end{aligned}
```

We must show $`\sum_x G_x\ge\sum_x\beta_x F_x`$ on the half.
Pay $`-\sigma_xm\beta`$ for the last negative mass term. For
a mark keep $`d_x(\beta-Lt)`$ and otherwise use
$`d_x\beta-[d_x]_+Lt`$ as a lower bound for the remaining
transfer. Drop the nonnegative A and take the tangent

```math
 \delta\psi(zm)\ge\delta-\epsilon+\delta zm\ln(\epsilon/\delta),
 \qquad \epsilon=.00188 .
```

The constant terms pay $`\beta F_x`$, since the two constant
terms in $`\gamma`$ cancel, $`\rho_i\le\bar\rho_i`$ and
$`\epsilon/z\le .00194`$. To see what remains, expand

```math
 c(m,\beta,t)=\beta+mt+m\beta[\ln(m\beta/t)-2].
```

Minimize in the product $`m\beta`$ with t fixed. Apart from
the displayed deductions proportional to Lt this costs at
most $`U_1t`$ per name and leaves $`kmt`$, where

```math
 U_1=k\exp\left(1+\frac{.01142+.046+.4W+
                  \delta\ln(\delta/\epsilon)}{k}\right) < 6 .
```

Indeed the linear coefficient added to the logarithmic term
is at least $`-.01142-.046-.4W+\delta\ln(\epsilon/\delta)`$.
At zero t all positive products vanish in the physical law.

* For $`h\ge29`$ share $`kht`$ over four slots, padding with
  zeros. Since $`L(.01142)\le k/4`$, each share after the
  possible $`L[d_x]_+t`$ deduction is at least
  $`t\min(29k/4,Ld_0)\ge U_1t`$.
* Below 29 we have $`d_x < 0`$ and $`F_x < k`$. At an unmarked
  name use the ordinary bound and minimize in $`\beta`$ at
  fixed m after subtracting $`\beta F_x`$. This costs at most
  $`U_0t\exp(-(k-F_x)/(km))`$ and leaves $`kmt`$, where
  $`U_0=k\exp(1+.046/k)`$. Use zero at zero m. With l marks
  the available coefficient of t is at least
  $`kh+lL(d_0-.01142h)\ge lLd_0`$. For any positive l this
  suffices, since $`Ld_0>U_1+3U_0`$.
* With no mark and $`h\le .5`$, even $`k\psi(m)-.046m`$
  exceeds $`F_x`$. Check at $`m=h=.5`$.
* With no mark and $`10\le h\le29`$, use the positive lower
  bound $`c_0 < 1`$ for $`(k-F_x)/k`$ obtained with
  $`\bar\rho_i`$ replaced by $`.01023D/n`$ and
  $`\sigma_x h`$ by $`29(.01142)`$. The tangent to
  $`e^{-c_0/m}`$ at $`h/4`$ dominates the function for all
  nonnegative m. It has positive intercept, the function
  is concave above $`c_0/2`$ and convex below. After padding,
  the total cost is at most $`4U_0 t e^{-4c_0/h}\le kht`$.
  The ratio of the exponential to h decreases from h equal
  to ten.

This proves the reductions used in the local calculation. It
also explains why the marked estimate includes the coefficient
times mass. Charging it again separately would change the
inequality.

## Verifying the local inequality

This section describes how to check a finite certificate for
the continuum. The [commands and counts](../checks/README.md#any-finite-report-at-seven)
include both a verification using the stored partition and a
second route that generates it from scratch. Neither route
samples a grid of probability vectors.

The sorted simplex is the convex hull of the five probability
vectors uniform on their respective initial segments. Indeed
the weight of the length-i vector is $`i(\beta_i-\beta_{i+1})`$
with ranks starting at one and a sixth height of zero. A split
at the midpoint of an edge produces two closed simplices with
that union. The [partition](../checks/seven/family.tree.xz)
lists them in preorder. A line `s i j` uses zero-based vertex
indices and replaces i then j in its two children. A leaf
`p w P` specifies class P and `p w` specifies class Q, in
units of $`10^{-8}`$. The P code −1142000 means $`p=-U`$.
All price restrictions follow by affine tests at **every**
leaf vertex. They include the last height condition for w.

With j fixed at the last rank there are 15 nonempty choices
of which of the other four names lie opposite j. On each,
use the 19 closed half-unit intervals covering $`[.5,10]`$.
Try every allowed combination of ordinary and marked payments.
On the two exterior intervals both halves are marked. The
[exterior check](../checks/seven/exterior.py) then needs
only $`h=0,.5,10,630`$ and the extreme slopes. The coefficient
of $`\sigma_x`$ after moving the target to the left is the
same multiple of $`\beta_x`$ for every name. The adverse
incidence is one.

### Slopes, coefficients and the loss test

For the floating price, the terms $`p(h-2.5)-(U-s_i)/2`$
equal $`(2-h)U+s_i/2`$. Thus an ordinary name uses slope .008
up to two, and .01142 above. A marked payment adds
$`h\beta_x\sigma_x`$, leaving coefficient $`2\beta_x`$,
so the adverse slope stays .008. For a fixed price the
ordinary name uses .01142 and a marked one .008 throughout
the interior. On P the comparison is affine in each $`q_x`$
before bounding the payments, so it suffices to cover all
32 endpoint choices. A coarser bound valid for every choice
can settle some regions immediately.

On Q, with two ordinary halves, the loss test can be essential.
For instance, take the four equally high entries split two and
two at unit degree each, the remaining degree zero, both half
parameters one quarter and $`a=.5`$. At $`p=.0336,w=.062728`$
and maximum slopes, omitting the test misses the target. Here
$`M_o=.5,d_o=0`$. The first positive tilt below adds .034.

Write $`\beta_{\max,o}`$ for the largest height opposite j.
Testing binary divergence with value $`-v'/\lambda`$ on
the loss of j gives

```math
 \begin{aligned}
 \lambda L_o &\ge -v'd_o-\lambda M_o\ln(1-a+a e^{-v'/\lambda})\\
 &\ge -v'm_j\beta_{\max,o}+C'aM_o
 \end{aligned}
```

whenever $`0\le C'\le\lambda(1-e^{-v'/\lambda})`$. Use zero
or one of the following pairs $`(1000v',1000C')`$,

```math
 (420,136),\ (400,135),\ (210,110),\ (100,72),\ (50,42).
```

For one tilt require both a endpoints on the same region.
The comparison before bounding the payments is affine in a.
At zero tilt only $`a=1`$ matters. Always use zero tilt on
P and with either half marked.

### A continuous bound on each ordinary half

For a fixed coefficient choice and tilt use

```math
 A_x=1-(q_x+C'a\,\mathbf{1}_{\{x\ \mathrm{opposite}\ j\}})/k,
 \qquad u'_j=v'\beta_{\max,o}/k,\qquad u'_x=0\quad(x\ne j).
```

These are local constants for the exponential estimate. At zero
tilt set both tilt parameters to zero. Divide the ordinary
payment including the tilt by k and let $`B=\sum_x\beta_x`$
on the half. The result is

```math
 B+ht+\sum_x m_x\beta_x[\ln(m_x\beta_x/t)-1-A_x]
       -\sum_x m_x u'_x .
```

Keep the term $`-\sum q_x\beta_x`$ in the local inequality
separate. Call the amount subtracted from B the loss for this
estimate. It can be negative.

* For a singleton the largest loss is
  $`\beta_x h(A_x-\ln h)+hu'_x`$. Use a midpoint tangent
  to $`-h\ln h`$.
* For larger halves dropping the nonnegative likelihood
  divergence and minimizing in each mass gives the upper
  bound $`\sum_x\beta_x e^{A_x-1}+h\max u'_x`$.
* For a stronger bound take the least $`K\ge\max_x u'_x`$
  on the half such that

```math
 \sum_{x:\beta_x>0}\exp(A_x-(K-u'_x)/\beta_x)\le h .
```

Then the loss is at most $`hK`$. Indeed add $`K m_x`$ before
minimizing in each product $`m_x\beta_x`$. Its exponential
deduction is at most t times the corresponding summand.
The available ht covers them all. At zero height one still
has $`m_x(K-u'_x)\ge0`$. Zero t follows directly.

Bound the root by monotonicity. Use all lower heights and
shifts with the higher h for a lower bracket, and the reverse
for an upper bracket. Round the exponents $`A_x`$ upward
throughout this root calculation, which weakens the payment.
The upper bracket four works because the shifts are at most
.5, $`A_x < 1.06`$ and $`4e^{1.06-3.5} < .5`$. Multiplying
a uniform upper bracket by h is already a valid bound.

The following interpolation makes the test practical. At an
interior root put $`r_x=(K-u'_x)/\beta_x`$ for positive heights.
Use the brackets to enclose the ratios with lower endpoints
$`r_x^-`$. Use an unbounded upper end if a height may vanish.
Choose lines satisfying

```math
 r e^{A_x-r}\le c_x+b'_x r
```

on those ranges. A tangent at a point from zero to one works
globally, by concavity through two and decrease thereafter.
Above one we can also use a tangent before two if its value
at any upper endpoint beyond two still dominates the function.
This follows by convexity beyond two. A constant upper bound
works throughout any decreasing range. Use nonnegative slopes
at possible zero heights.

Multiply by the heights and use equality at the root. With
$`S'=\sum_x b'_x`$ this gives

```math
 (h-S')K\le
 \sum_x\{\beta_x c_x+
 u'_x[e^{A_x-r_x^-}-b'_x]_+\} .
```

Indeed $`K=\beta_x r_x+u'_x`$ in each positive summand and
an absent name allows $`b'_x(K-u'_x)\ge0`$. The right side
is nonnegative and affine on the simplex because the opposite
maximum is a fixed sorted rank. If an upper bound S on $`S'`$
is below the lower h endpoint, multiply by $`h/(h-S)`$.
For nonnegative S take its secant in h. For negative S take
its midpoint tangent. Include also the boundary-root loss
$`h\max u'_x`$ by a maximum at the corners.

These bounds interpolate separately in the simplex and h.
A comparison requires **one pair of bounds** passing at
all ten corners of the region. Different a endpoints may use
different pairs under the same tilt. If none suffices, split
the h interval or a simplex edge at the midpoint. Both children
must succeed using the same price rule. This gives continuity
coverage including absent names, zero degree on active names,
ties and both cut shapes.

### Two arithmetic routes

The [verifier](../checks/seven/verify.cpp) checks a proposed
partition using directed bounds on IEEE binary64 operations
with round-to-nearest, gradual underflow and contraction disabled.
Prices on the tree are checked with exact integers, with
denominator $`60\cdot 2^{80}`$ for the vertices. The
[arithmetic routines](../checks/seven/bounds.hpp) move elementary
results outward by a representable step. They start an
exponential table at $`e^{.97802}`$ with a positive series
through degree 19 and a remainder between one and two times
term 20. This also works for the positive arguments up to
two used for rescaling. A step or residual of size at most
$`1/1024`$ in a negative exponential uses the cubic series
with error bounded by $`2^{-44}`$. Past ratio 32 use zero
and the upper bound there. Library logarithms and exponentials
only propose values for bounds that the checker verifies or
replaces. Signed overflow trapping is required.

The [generator](../checks/seven/generate.cpp) searches for
a covering tree and proves the comparisons using scaled
integer arithmetic. It uses scale $`10^8`$ with directed
division and a table at $`10^{14}`$ for exponential steps
of $`10^{-4}`$. [Rational tests](../checks/seven/prices.py)
check the step and residual bounds. For P a useful shortcut
is to cover both exponents at a name by two tangents with
a common nonnegative slope. Take the smaller exponent first.
For the larger one move the point of tangency up to at most
one until its slope is no larger, then raise that slope to
the common one. This preserves an upper bound for every
nonnegative ratio. In the preceding interpolation the factor
$`h/(h-S)`$ is now shared. At each vertex and h endpoint use
the worse intercept and coefficient combination independently
at each name, including its part of the correction. This
bounds every pattern, including patterns that change which
endpoint is worse. The separate verifier can enumerate the
patterns directly. Both routes need a complete traversal.

| Coverage of the stored partition | Count |
| --- | ---: |
| Nodes, maximum depth | 31,701, 36 |
| P and Q leaves | 13,360 and 2,491 |
| Initial regions, 15 cuts and 19 h intervals per leaf | 4,517,535 |
| Additional h and simplex splits in the verifier | 199,984 and 157,448 |
| Accepted interior regions | 4,874,967 |
| P by a common bound and by endpoint patterns | 3,194,461 and 922,436 |
| Q at zero tilt | 688,573 |
| Q at each positive tilt, in the listed order | 59,944, 1,303, 7,395, 677, 178 |
| Exterior endpoint tests | 126,808 |

The least directed margin in a successful interior pair
comparison exceeded $`8.43\cdot10^{-10}`$. The rational
exterior margin exceeded .00031746559. These are local
numerical margins. The deficit in the theorem uses a separate
averaging step.

## The last average

At each s average the local inequality over the hypothetical
replies. Sum with weights $`z\omega_s`$ and restore the reserved
word costs. The mean of $`m_x`$ is $`u_x/z`$ at **every** s.
Hence the common q coefficient gives $`(v-z)\bar q`$, and
the h price gives $`2.5(v-z)\sum_s\omega_s p_s`$. The sum of
the corrections is nonnegative. Put

```math
 L_*=f+\frac12\sum_s\omega_s(U-s_i).
```

The total word cost with the adjustment, transfer, incidence
and loss test, in the original units, is therefore at least

```math
 \begin{aligned}
 &k(1-z+v\ln z)+zL_*+(z-v)C\\
 &\quad=k(1-z+z\ln z)+zL_*+(v-z)(k\ln z-C)\\
 &\quad\ge k(1-e^{-L_*/k}).
 \end{aligned}
```

The last product in the middle line is nonnegative since z
clips v to an interval containing $`e^{C/k}`$, including when
v is zero. Minimize the rest over positive z. By construction
the average available to pay this bound is at most $`\Delta`$.

We must allow for the curvature of the last expression.
Take a uniform word x, draw s with probabilities $`b_s(x)`$
and pick a uniform direction independently. Conditional on
a line the mean of $`(\sigma_x-s_i)/2`$ is exactly
$`L_*-f`$. Averaging directions first at fixed x and
s gives $`-n\gamma(x)/(2D)`$. Thus $`\mathrm EL_*=f`$
and

```math
 \begin{aligned}
 4\mathrm E(L_*-f)^2
 &\le\mathrm E(\sigma_x-s_i)^2\\
 &\le \frac{(.01106-.01023)^2}{4}+\frac{n}{D^2}\,.64W^2 .
 \end{aligned}
```

The two contributions are the conditional variance of the
nominal slope and the mean square of the conditional mean.
For the latter use independent uniform coordinates and
$`\mathrm{Var}(Z)\le .16W^2`$. The cross term vanishes.
Since $`L_*>0`$, the second derivative of
$`k(1-e^{-L_*/k})`$ is bounded below by $`-1/k`$.
Take its tangent at f less the quadratic loss. We obtain

```math
 \begin{aligned}
 \Delta &\ge k(1-e^{-f/k})
 -\frac{1}{8k}\left[\frac{(.01106-.01023)^2}{4}
                    +\frac{n}{D^2}\,.64W^2\right]\\
 &>.005467097146
 >\frac76\ln(15625/15552).
 \end{aligned}
```

[Check the constants](../checks/seven/scalar.py) or return to
[the rate comparison](noisy-seven.md#back-to-channel-uses).
