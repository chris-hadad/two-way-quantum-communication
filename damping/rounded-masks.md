# How to round a biased prediction

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

A cut side may carry three names with probabilities .50, .45
and .05. Counting all three ignores the bias. Dropping the
last name would erase a possible outcome. We can instead keep
all three probabilities in the entropy calculation and use
**two** in the [count of orientations](orientation-cube.md).
The rounding rule below explains why the same integer can be
used whatever happens at the other sites.

For **7–34 flags and at most four actual first answers** this
gives a necessary feature of any protocol that ties three rails.
Under at least one possible reply, selecting one endpoint of
each pair by its cut side must give **dependent names** for
some choice of sides. The [general proof at seven through
twelve flags](reversals.md) covers arbitrarily dependent names
under the same order of measurements with four answers.
The rounding test here gives a separate bound under the independence
condition. There is a [stronger result at twenty lengths](dependent-block.md)
allowing a whole block of names to be dependent.

## Which distribution to test

In the [ordered experiment](counted.md#what-each-lab-can-do),
fix a public preparation with joint law p on n pairs A. Given A
orient the pairs independently and fairly. Bob gives the first
answer S from the survivors X, with likelihoods $`b_s(x)`$
summing to one even at unused words. Alice gives one joint
reply R from A and S, separating each pair by either cut shape.
Her probabilities $`q_s(r\mid A)`$ stay the same under every
reversal. Complete both kernels on unused inputs, use one
positive square root per actual outcome and count every branch.

For each s, consider the reply law **before applying Bob's
likelihood**. At a reply of positive mass take

```math
 \mu_s(r)=\sum_a p(a)q_s(r\mid a),\qquad
 Q(a)=\frac{p(a)q_s(r\mid a)}{\mu_s(r)}.
```

Select one side of every cut and read the endpoint on that
side from each pair. Suppose the n names are independent under
Q for every one of these $`2^n`$ selections, for every s and
every such r. The probabilities of individual names may have
any bias, including zeros. Independent pairs under Q suffice,
with arbitrary coupling inside each pair. The condition only
requires independence among the selected endpoints.

Then, with the actual opposite endpoints E and entropy in nats,

```math
 \boxed{\Delta=n\ln(5/2)-H(X\mid E,S,R)>.000810n.}
```

A [leading tie](counted.md#two-normalizations) would require
$`\Delta/n < .000781`$. The conclusion holds for arbitrary
joint first measurements satisfying the stated likelihood rules.
For example, it applies whenever the prior and each fixed-answer
reply kernel factor across sites, even if Bob's decision uses
the entire survivor word.

## Keep the entropy correction on each loss row

Fix s and r. The loss and cuts determine the box of possible
survivors opposite the loss. On that box use a normalized
forecast $`T_E(x)`$. For a given x require

```math
 \sum_{a\ni x,\ Q(a)>0}\frac{Q(a)}{T_E(x)}\le1 .
```

Here $`a\ni x`$ means that a contains every indicated survivor,
and in each summand E is the corresponding opposite word.
All denominators in the sum must be positive. One available
forecast is the Q marginal of X in this orientation. For a fixed x
the sum of compatible pair probabilities is exactly that marginal.
An empty sum costs zero.

Put $`D=(5/2)^n`$ and $`v=1/(D T_E(X))`$. The displayed condition
gives $`\mathrm{𝔼}v\le1`$ on the actual law. Indeed, multiply by
$`\mu_s(r)b_s(x)/(2^nD)`$, sum over replies, and then sum over s
and x using $`2^nD=5^n`$. With $`P_E`$ the true survivor distribution
given E, s and r, write $`L=\mathrm{𝔼} D_{\mathrm{KL}}(P_E\Vert T_E)`$.
Conditional cross entropy gives, for any $`\lambda>0`$,

```math
 \begin{aligned}
 D_\lambda(v)&=\lambda(v-1)-\ln v,\\
 \Delta&=-\mathrm{𝔼}\ln v+L
          \ \ge\ \mathrm{𝔼}D_\lambda(v)+L.
 \end{aligned}
```

Use the table `PRICES` in [the rounding check](../checks/rounding.py).
It gives $`\lambda`$ in thousandths and f in ten-thousandths.
Introduce the function $`\phi`$ and the floor $`c_n`$ by

```math
 \phi(t)=t e^{1-t},\qquad
 c_n=\lambda e^{1-f-\lambda}>c=.935 .
```

For each whole pair word and candidate reply, choose a
[mask](orientation-cube.md#the-common-cube) of positive
integers. At each position the two sizes sum to at most five.
Only the bit there selects which of the two to use. Let V be
the product of the selected integers divided by D. The new
integers need not equal the actual support sizes. The reward is

```math
 W(V)=[f-D_\lambda(V)]_+
       =\ln\frac{\max(c_n,\phi(\lambda V))}{c_n}.
```

The ratio that matters on the loss row is

```math
 B_E=\sum_{x:T_E(x)>0} T_E(x)\,
       \frac{\phi(\lambda/(D T_E(x)))}
            {\max(c_n,\phi(\lambda V(x,E)))} .
```

Use valid masks on unused paths as well. The fraction is
$`\exp(f-D_\lambda(v)-W(V))`$. By log-sum, the true conditional
mean of its logarithm is at most the divergence from $`T_E`$
plus $`\ln B_E`$. Substitution gives

```math
             \Delta\ge f-\mathrm{𝔼}W(V)-\mathrm{𝔼}\ln B_E .
```

The [common cube count](orientation-cube.md#how-much-four-masks-can-cover)
with the [adjusted prices below](#the-count-with-the-rounding-prices)
gives $`\mathrm{𝔼}W(V) < f-.000810n`$. It draws the candidate
replies given A, uses the maximum of the four rewards on each
coin vector, and averages. Only the true reply conditions the
entropy. It remains to prove $`B_E\le1`$ on the actual rows.

## One integer for every scale

For a single side, sort its probabilities in decreasing order
$`p_1,\ldots,p_4`$, padding with zeros. Use

```math
 k=\max\{i:i p_i\ge .36\},\qquad x_i=k p_i .
```

There is such an i because $`.36\sum_{i=1}^4 1/i=.75 < 1`$.
For the first k names,
$`.36\le x_i\le k-.36(k-1) < 3`$. For the others,
$`0\le x_i\le.36 k/(k+1)\le.27`$ when present.
Thus k fits the side. With $`m=8/5`$ take

```math
 a=\left[1-
 \frac{m\sum_{i\le k}(x_i-1)^2/x_i+4\sum_{i>k}x_i}{k}\right]_+ .
```

The following inequality holds for **every** $`t>0`$,
with zero probabilities omitted.

```math
         \sum_i p_i\phi(t/p_i)
                 \le a\phi(kt)+(1-a)c .
```

For the example .50, .45, .05 the three products
$`i p_i`$ are .50, .90, .15. The rule gives $`k=2`$.
The .05 still enters both the left side and the slope a.

To prove the inequality put $`z=kt`$. For $`.36\le x\le3`$
the [scalar check](#checking-the-continuous-inequalities) gives

```math
 \begin{aligned}
 x\phi(z/x)\le{}&\phi(z)(1+z(x-1))\\
                 &+m(x-1)^2(c-\phi(z))/x .
 \end{aligned}
```

For $`0 < x\le.27`$ it gives

```math
       x\phi(z/x)\le z x\phi(z)+4x(c-\phi(z)).
```

Sum the appropriate bounds and divide by k, using
$`\sum_i x_i=k`$. This gives the result with the slope before
taking its positive part. When that slope is negative and
$`\phi(z)\ge c`$, replacing it by zero only raises the bound.
When $`\phi(z) < c`$ a separate extremum calculation below
gives the required bound c.

For a product forecast $`T=\prod_j p^{(j)}`$ apply the affine
inequality at one site with the other names fixed, then repeat.
Each step uses a nonnegative slope. With $`K=\prod_j k_j`$
and $`a_0=\prod_j a_j`$ we obtain

```math
 \begin{aligned}
 \sum_{x:T(x)>0} T(x)\phi(t/T(x))
   &\le a_0\phi(tK)+(1-a_0)c\\
   &\le\max(c_n,\phi(tK)).
 \end{aligned}
```

In the product case use the Q marginal. A single side has the
same endpoint distribution under every selection using that
side. Both rounded sizes at a site therefore fit into a single
mask. Within a loss row $`V=K/D`$ is constant. Taking
$`t=\lambda/D`$ proves $`B_E\le1`$ and the result.

## Depending on earlier pairs

An adaptive beginning is possible. Choose the next site or stop
using s, r and previously recovered pairs, without using their
orientations. Until the stop require uniform endpoint marginals
on their own supports conditional on this prefix under Q.
Predict on the side opposite the current loss. At the stop
apply the product hypothesis to the remaining endpoints
conditional on the recovered prefix, and use their Q marginal
on the selected sides. The sites and distributions remaining
may depend on the prefix.

For fixed x, division at each prefix normalizes the compatible
next pairs by their total probability, or terminates a branch
with zero probability. At the stop the remaining compatible sum
is at most one by the marginal argument. This proves the required
forecast inequality. At a fixed A the stopping prefix is determined
before the coins. Use the actual support sizes there and the
rounded integers after the stop.

On a fixed loss row condition the forecast on each stopping
prefix. Its probability is $`1/K_0`$ for the product $`K_0`$
of its sizes. Now apply the product inequality at
$`t=\lambda K_0/D`$. If a prediction first gives an impossible
pair prefix during this uniform beginning, continue with fixed
single endpoints and sizes one on both sides. The same ratio
bound holds there. Averaging gives $`B_E\le1`$.

There is also a sequential version after the stop. Fix a site
order for this stop. Predict the next endpoint using its Q
marginal given the previously recovered pairs, on the side
opposite the loss. At each remaining site and side require a
common integer k fitting that side and a common slope
$`0\le a\le1`$ in the affine inequality across these pair prefixes.
Permuting a later site's probabilities by the earlier pairs
is one example. Sum from the last step backwards. The same
coefficients apply at every node of a given level on the
fixed loss row. Where a later conditional is undefined, copy
an allowed distribution with these coefficients. This gives
the same product inequality even though the endpoint names
can be dependent.

## A count for dependent predictions

A different test allows dependence without common slopes.
Suppose the product K of the mask sizes is constant over each
fixed loss row, including every word of positive forecast
probability. Let $`p_i`$ now be those forecast probabilities.
Set $`q=\lambda/D`$, $`z=qK`$ and count

```math
 U=\#\{i:p_i>.43q\},\qquad
 N=\#\{i:p_i\ge .25q\}.
```

For $`z < 1`$ it suffices that $`U\le K`$. For $`z>1`$
it suffices that $`N\ge K`$. At equality there is no restriction.
With full cut sizes, **only boxes with $`\lambda K>D`$ need
a test**. There it suffices for every word to have forecast
probability at least $`\lambda/(4D)`$.

More generally set

```math
 \eta=\begin{cases}
 .33[U/K-1]_+,&z < 1,\\
 0,&z=1,\\
 .415[1-N/K]_+,&z>1 .
 \end{cases}
```

Then $`B_E\le1+\eta`$ and

```math
       \Delta>.000810n-\mathrm{𝔼}\ln(1+\eta).
```

Thus $`\mathrm{𝔼}\eta\le.000029n`$ still leaves a deficit
above $`.000781n`$. With full cut sizes, reaching the latter
threshold or lower requires

```math
 \mathrm{𝔼}\big[\mathbf{1}_{\lambda K>D}(1-N/K)\big]>.0000698n .
```

Under the marginal forecast this counts the fraction of words
below $`\lambda/(4D)`$ in the selected box when it is large, and
zero otherwise. For the adaptive beginning use $`qK_0`$ instead
of q, K for the remaining size product and the conditional
forecast after the stop. Average the charges over stopping
prefixes under the forecast at the given loss, s and r before
taking the logarithm.

## Two lines for the count

Let $`h_-,h_+`$ be the roots of $`\phi(h)=c`$. They lie
between .67 and 1.415 on opposite sides of one. Replace z by
the closest point h in $`[h_-,h_+]`$, so that
$`\phi(h)=\max(c,\phi(z))`$. In units $`x=Kp_i`$ use two lines

```math
 A_h(x)=\phi(h)(1+h(x-1)),\qquad S_h(x)=\phi(h)h x .
```

The first is tangent to $`x\phi(h/x)`$ at one. By differentiation
that function is convex up to $`h/2`$ and concave thereafter,
with value zero at zero.

For $`z\le1`$, the line A bounds $`x\phi(z/x)`$ from above
everywhere. For $`z=h`$ use the tangent on the concave part,
then convexity to the origin, where A is nonnegative. For
$`z < h`$ the expression decreases as z moves down from h when
$`x\ge h`$. At $`x\le h`$ it is at most x, which A dominates
since $`A_h(h)\ge h`$ and $`h\phi(h)\le1`$. On names with
$`p_i\le.43q`$ even S suffices, since
$`\phi(z/x)\le\phi(100/43) < .67c < h\phi(h)`$.

For $`z\ge1`$ the line S suffices everywhere since
$`h\phi(h)\ge1`$ by monotonicity up to two. On names with
$`p_i\ge .25q`$, we have $`x\ge z/4\ge h/4`$ and A suffices.
At $`x=h/4`$ the comparison for $`x\phi(h/x)`$ is

```math
                 e^{h-4}\le(1-h/2)^2.
```

It holds even at 1.415. Convexity up to $`h/2`$ and concavity
thereafter finish the comparison for $`x\ge h/4`$. Increasing z
above h decreases the expression for $`x\le h`$. For $`x\ge h`$
use $`A_h(h)\ge h`$ and slope at least one.

The sum of S over all names is $`Kh\phi(h)`$. Replace S by A
on U names in the first case and N names in the second. Each
change is $`(1-h)\phi(h)`$. Divide by K and by
$`\max(c_n,\phi(z))\ge\phi(h)`$ to obtain the claimed ratio bound.

## Two limits of integer rounding

**The prices matter.** With probabilities $`(.3,.3,.3,.1)`$
and the [support prices](../checks/cube_masks.py) at 30 flags,
$`\lambda=.97`$ and $`f=.164`$, every k fails at some scale.

```math
 \sum_i p_i\phi(t/p_i)>
       \max(\lambda e^{1-f-\lambda},\phi(kt))+.0016 .
```

Use $`t=.18`$ for k from one through three and $`t=.4`$
for four. The adjusted prices let the rounding use a higher
floor.

**One row can defeat every mask.** Even with the rounding
prices at each length 7–34, a positive row can force
$`B_E>1`$ for every forecast satisfying the compatible sum
condition and every mask. Use cuts of sizes three and two.
Choose uniformly from any $`m=\lfloor1/q+1/2\rfloor`$ distinct
words of endpoints on the larger sides. Take independent
uniform endpoints on the smaller sides. This specifies a
pair law. Use these cuts for all supported inputs and every
answer, with valid completions elsewhere. Give each of the
four answers probability one quarter on every word.

In the box with all survivors on larger sides, let P be the
uniform law on the m words and L the independent loss law.
The compatible sum condition implies
$`P(x)\mathrm{𝔼}_L(1/T_E(x))\le1`$ on the support. Jensen gives
$`\mathrm{𝔼}_L T_E(x)\ge P(x)`$. Normalization forces equality
throughout. Strict convexity then forces $`T_E=P`$ on every
such loss row. Consequently even a mask depending on the
whole pair word must satisfy

```math
 \ln B_E\ge\ln\phi(qm)-
 \ln\max\left(c_n,\max_{i+j+k\le n}\phi(q4^i2^j3^k)\right).
```

The [direct check](../checks/rounded_counts.py) gives a strictly
positive lower bound in all 28 cases. At 13 flags, m is 152,832,
the bracketing products are 147,456 and 157,464, and the log gap
exceeds .000450123. This even exceeds $`.000029n`$. But that
box has probability $`2^{-13}`$. The example has fixed cuts and
hence the [ordinary fixed-cut bound](counted.md#what-each-lab-can-do).
The obstruction applies to a test imposed on every row. It leaves
room to average across rows.

## Checking the continuous inequalities

From the `checks` directory run

```sh
python3 -BS rounding.py
python3 -BS rounded_counts.py
```

For the first k names in the [affine inequality](#one-integer-for-every-scale),
put $`y=1-1/x`$ in $`[-16/9,2/3]`$. After division by x the
difference of the two sides, upper bound minus lower, is

```math
 \phi(z)(1+(z-1)y-(1-y)e^{zy})+m y^2(c-\phi(z)).
```

Taylor's integral remainder in y for $`(1-y)e^{zy}`$ shows it
suffices, with $`h(v)=(v-2)e^{1-v}`$, to check

```math
 m\phi(z)+z^2\int_0^1(1-u)h(z(1-u y))\,du\le mc.
```

At $`z\ge27`$ use $`h(z/3)`$ in the integral since h decreases
from three onward. Both $`\phi(z)`$ and $`z^2 h(z/3)`$ decrease
there. Else subdivide the z and y ranges adaptively. On each
of 128 equal u intervals take an upper bound on h using its
peak at three and the exact integral of $`1-u`$. Choose the
endpoint of $`z^2`$ according to the sign of the resulting
sum. All 184 final rectangles pass.

For the other names divide by x. Bound $`\phi(z/x)`$ by one
through $`z=.27`$ and by $`\phi(z/.27)`$ thereafter. The
comparison $`(4-z)\phi(z)+\phi(z/x)\le4c`$ on $`[0,4]`$
takes 21 intervals. Beyond four the first term is nonpositive
and $`4c>1`$.

To finish the negative-slope case, it remains to bound the
one-site mean by c when $`\phi(z) < c`$. This is outside
$`[.68,1.41]`$ by the endpoint values. At fixed z and k
maximize $`\sum_i x_i\phi(z/x_i)`$ with sum k, the first k
entries at least .36, the others between zero and
$`.36 k/(k+1)`$. At a maximum all entries free of their bounds
are equal. Indeed the derivative at a positive x is
$`v^2 e^{1-v}`$ for $`v=z/x`$. Two distinct free values would
give $`u < 2 < v`$ with equal derivatives, so
$`(v-u)/\ln(v/u)=2`$. The logarithmic mean is strictly below
the arithmetic mean, by integrating the weighted geometric
means on $`[0,1]`$. Thus $`u+v>4`$ and
$`u(u-2)+v(v-2)>0`$. The second derivative along a transfer
between those entries equals this quantity times the common
derivative divided by z, contradicting maximality.

Enumerate all choices of bound values and fill the free entries
equally. With k entries one and the rest zero the mean is
$`\phi(z)`$. The other 16 distinct possibilities take 49 intervals
on $`[0,.68]`$ and $`[1.41,3]`$. Beyond three all terms decrease.

The [rounding program](../checks/rounding.py) encloses
$`\exp(1-j/4096)`$ for $`0\le j/4096\le81`$ by directed
products in units of $`10^{-16}`$. Use Taylor through degrees
24 and 6 at the initial value and reciprocal step respectively,
with twice the next term for error. Round arguments toward the
maxima of $`\phi`$ and h and use the sign of the prefactor.
Any unresolved subdivision fails the check.

The [count program](../checks/rounded_counts.py) uses exponential
series through degree 30 with twice the next absolute term for
the tangent constants and side example. For the row obstruction
it enumerates all admissible products and uses monotonicity on
either side of $`1/q`$. It checks the odd log series through
degree 19 in $`(x-1)/(x+1)`$ with a geometric tail after verifying
absolute argument below .1.

## The count with the rounding prices

The program uses the [cube calculation](../checks/cube_masks.py)
with its own price table. Check $`c_n>.935`$ using Taylor through
degree 20 for $`\exp(f+\lambda-1)`$ with error at most $`2/21!`$.
The [seven and nine calculations](orientation-cube.md#seven-and-nine-flags)
are unchanged. The ordinary comparison now uses the budget
$`2^n(f-.000810 n)`$. There are 574,221 scale tests and a
separate case at 30.

At 30 call a full mask A. A mask B with 29 full sites and one
$`(2,2)`$ exceeds the ordinary individual cap. All other partial
masks fit the cap, including direct checks of $`(3,1),(2,1),(1,1)`$
in place of $`(2,2)`$. Using B's total for every partial mask
suffices except with exactly two A masks. If there are two A
masks and no B, the ordinary calculation suffices.

With two A masks and a B, choose a bit arbitrarily for the B
center at its omitted site. Some pair of the three centers
has distance at most 20. Their three distances sum to at most
60. Only counts 16 and 17 of threes earn positive reward.
For AA take $`m=30`$ common positions and for AB take $`m=29`$.
On the common positions the chosen pair has distance $`d\le20`$.
Put $`I=\{16,17\}`$. The two positive sets intersect in

```math
 \sum_{i=0}^d\sum_{j=0}^{m-d}\sum_{e=0}^{30-m}
 \binom di\binom{m-d}j
 \mathbf{1}\{i+j+e\in I,\ d-i+j\in I\}
```

points. Here e counts a three on the omitted bit of the full
mask, when present. The smallest possible count is 51,798,864.
Subtract this many copies of the smaller positive reward from
twice A's raw total plus twice B's. The result fits the
strict budget.

[Four answers](four-answers.md) · [The orientation cube](orientation-cube.md)
· [A block of dependent sites](dependent-block.md)
