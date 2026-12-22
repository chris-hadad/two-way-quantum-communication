# How many first answers does a leading gain need?

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

Bob can use [a third answer](permutations.md) to gain a quarter
of an ebit on three saved flags, compared with the best binary
report on that input. Could he use it on a longer bank to
reach the three-rail rate, if he and Alice also optimized the
preparation?

**No at any length.** The [three-answer proof](three-reports.md)
includes the short cases, with a [simpler calculation from 25](long-flags.md).
This chapter gives the earlier frequency bound from 21 onward
and the extensions to **larger alphabets**.

At one public preparation in the [five-site experiment](counted.md),
write $`b_s(x)`$ for the probability of first answer $`s`$ on survivor word $`x`$. Define

```math
 J=\sum_s\max_{x\in[5]^n} b_s(x).
```

Use every word, including unused ones. This sum is at most the
size of the first alphabet. Splitting a report in fixed proportions
leaves it unchanged. Its log is [maximal leakage](https://arxiv.org/pdf/1807.07878v1#page=7)
for the first channel with a full-support input. The maximum
on an individual pair word can be smaller.

| A limit on J | Lengths where even a tie is impossible |
| ---: | ---: |
| 3 | 21 and above |
| 4 | 42 and above |
| 5 | 89 and above |
| 6 | 128 and above |
| 7 | 165 and above |

Any joint law on the pairs is allowed. Bob's report may be
stochastic and Alice's separating reply may be a joint stochastic
choice, with either cut size at each position. One square root
per announced outcome preserves the remaining coherence. The
reply can depend on all the pairs and on the report. It must
have the same law under every reversal of the pairs for that
answer. We retain the actual lost word in the entropy.

**What is still open.** The first row bounds J, even with
more than three labels. The [geometric proof](three-reports.md)
covers $`J\le3.0007`$ from four flags onward. At one and two
flags [integer interpolation](one-bit.md#lengths-1-and-2-and-a-support-budget-at-all-lengths)
works for any finite alphabet. The earlier version of this page
missed the [ordered bound at three](three-reports.md#why-three-flags-were-already-covered),
also valid for any finite alphabet. Thus $`J\le3.0007`$ rules
out a tie at every length. The earlier comparisons gave the
sufficient bound $`J\le3.0017`$ at all lengths. The [current
alphabet and J table](four-answers.md#which-lengths-are-covered)
gives larger thresholds. The [short-length proofs](reversals.md)
complete the four-answer result at every length and exclude a
leading tie for any finite alphabet through six flags. The [later
proof](noisy-seven.md) extends that exclusion to seven.
A leading tie now requires at least five actual first answers
and at least eight flags. Neither number is known to suffice.
None of the thresholds on J is claimed sharp. Different measurement
orders and the ordinary two-way capacity require separate arguments.

## Predicting on the actual loss row

Work in nats. For the pair word $`A`$, survivor $`X`$, loss $`E`$,
report $`S`$ and reply $`R`$ let

```math
 Y=H(X\mid E,S,R),\qquad C=\ln(5/2),\qquad
 \Delta=nC-Y,\qquad \delta=C-5\ln(3)/6 .
```

The [two rate conversions](counted.md#two-normalizations)
both require $`\Delta\le n\delta`$ for a tie or win to first order.
We prove $`\Delta>.000781n>n\delta`$ under the displayed conditions.

For each candidate answer $`s`$ take the probability experiment
$`p(a)q_s(r\mid a)`$ before applying Bob's likelihood. Both
kernels are complete, including when an answer is unused at
a pair word. Given a reply of positive probability, keep the
conditional pair law $`Q`$. Given the pair prefix $`a_{<i}`$ under
$`Q`$, let $`u_i(x)`$ be the probability that the next pair includes
site $`x`$. These probabilities sum to one on each side of the
cut. At fixed loss the successive probabilities on the sides
opposite the losses give a normalized forecast of the survivor,

```math
 T=\prod_i u_i(x_i).
```

The next prefix follows from the survivor and loss labels. Use
any normalized continuation after a null prefix. Cross entropy
therefore gives $`Y\le\mathrm{𝔼}[-\ln T]`$ on the actual law.

Now fix a survivor word. Divide the conditional probability of
each compatible pair word by its forecast $`T`$. At each prefix,
the transitions containing the prescribed survivor have total
mass $`u_i(x_i)`$. Division by that mass either normalizes the
continuation or, at zero, leaves no path. Hence the sum of
$`Q(a)/T`$ over the compatible positive pair words is at most
one. Multiply by $`2^{-n}b_s(x)`$ and average over replies under
the pre-report law. Summing over all $`s,x`$ gives
$`\mathrm{𝔼}[1/T]\le(5/2)^n`$ since $`\sum_s b_s(x)=1`$.
Both inequalities use the same physical distribution. In
particular the first likelihood cannot depend on a hidden
pair or on a future reply.

Put $`Z=-\ln T-n C`$. For every $`\lambda>0`$,

```math
 \Delta\ge-\mathrm{𝔼} Z\ge
 \mathrm{𝔼}[-Z+\lambda(e^Z-1)] . \quad\text{(1)}
```

The small [law checks](../checks/three_controls.py) include full and sparse
correlated preparations, an answer that goes entirely unused, and
a forbidden dependence on the hidden pair that breaks the second
inequality's moment premise.

## One frequency for the whole bank

Next, reward values of Z near the region where
the scalar cost in (1) is small. It matters that the reward
is nonnegative, including far from that region. For each
row of [the certificate](../checks/three_answers.py) we exhibit
$`c,\lambda>0`$ and nonnegative coefficients $`h_j`$ with

```math
 L(x)=\sum_{j=0}^d h_j\cos(jx/2)\ge0,\qquad
 -x+\lambda(e^x-1)+e^{x/2}L(x)\ge c
 \quad (x\in\mathrm{ℝ}). \quad\text{(2)}
```

The highest index d is at most 22. Positivity of the **sum**
allows us to replace each likelihood in the expected reward
by its global maximum. For each $`s,r`$ this leaves the same
law $`Q`$ and independent fair orientations. Now use the
nonnegativity of the **coefficients**.

At a realized pair and prefix, write $`v,w`$ for the reciprocals
of the two endpoint probabilities, with $`v`$ on the larger side.
They are independent of the fair orientation given the pair
word. For one frequency j, average over the orientations first
and take the modulus. With $`\mathrm i^2=-1`$ the resulting
factor at a site is

```math
 M_j=\frac{|v^{(1+\mathrm i j)/2}+w^{(1+\mathrm i j)/2}|}{\sqrt{10}}
     =M_0 H_j(z),\qquad
 z=\tfrac12|\ln(v/w)|,
```

```math
 M_0=\frac{\sqrt v+\sqrt w}{\sqrt{10}},\qquad
 H_j(z)=\frac{|1+e^{(1+\mathrm i j)z}|}{1+e^z}.
```

Every site in a product sees the **same** j. The factor
$`1/\sqrt{10}`$ includes the normalization by $`5/2`$ and the
fair choice. The remaining phase due to that normalization
has modulus one. At each prefix the conditional expected
reciprocal on each side counts the supported labels. Thus

```math
 \mathrm{𝔼}[M_0\mid A_{< i},s,r]\le
 \rho=\frac{\sqrt3+\sqrt2}{\sqrt{10}}<.99494
```

under the pre-report experiment, by concavity and the side
sizes $`3,2`$ or $`4,1`$. For $`n\ge m`$, bound the final $`n-m`$
factors by $`M_0`$ and average them out backwards at this cost.
The powers on the first m sites will be kept together.

## Two bounds paid on each pair

A price here means a positive function of the two reciprocal
probabilities and cut size, of conditional mean at most one
at every prefix. Products of a fixed price then have expectation
at most one. We use two prices $`W_1,W_2`$ with a fixed mixture
weight $`\alpha`$ on the first. On a $`3,2`$ cut each has form

```math
 W=1+b(v-3)+wD(1/w).
```

The function D is piecewise linear on the twentieths of the
unit interval with $`D(1/2)=0`$, $`D(1-p)=-D(p)`$ and $`D(1)\le0`$.
On a $`4,1`$ cut the price is $`W=1+e(v-4)`$ with $`w=1`$. The slopes
$`b,e`$ are positive. With both labels supported on the small
two-label side the correction has conditional expectation
$`D(p)+D(1-p)=0`$. With just one, the correction is nonpositive.
Thus both prices have the required means, including when a
larger side has missing labels.

For $`m\ge24`$, use parameters $`a=1,6`$ for the respective prices
and set $`b=e=1/(6+4a)`$ and $`D(p)=ab(1-2p)`$. At $`m=21,22`$ the
linear formula is replaced by the following two rows. Each row
gives $`10^8`$ times $`b,D(.55),D(.60),\ldots,D(1),e`$.

    10012901  -705400  -2068067  -2940888  -3965430  -5154305
       -6102517  -6975062  -7904488  -8913295  -9898993  11860101
     2785523  -2262147  -4077479  -6211294  -7963629  -8737208
       -9483381  -10291444  -11074631  -11880252  -12646127  8889943

On each linear piece of either two-label formula the price is
$`A+B w+bv`$ with positive coefficients. The checker verifies
these signs and the corresponding conditions on singleton cuts.

Put $`P_l=W_l/M_0`$ for $`l=1,2`$. The finite calculation proves
the following inequality for **every** list of m allowed pairs
of reciprocal probabilities and cut sizes.

```math
 \sum_j h_j\prod_{i=1}^m H_j(z_i)
 \le K\left(\alpha\prod_{i=1}^m P_{1,i}
          +(1-\alpha)\prod_{i=1}^m P_{2,i}\right). \quad\text{(3)}
```

Multiply by the product of the zero-frequency factors and use
both price expectations. Averaging the cut laws and charging
the global maxima gives the reusable bound

```math
 \boxed{\Delta\ge c-J K\rho^{n-m}\qquad(n\ge m).} \quad\text{(4)}
```

No forecasts from different hypothetical replies were given
to a physical decoder. Each occurrence of a price product has
the same fixed function throughout that product.

## Why checking lists reduces to two entries

First fix the actual finite list of entries, keeping **both**
reciprocals as well as the cut shape in each entry. Divide
(3) by the first price product and hold the empirical mean of
$`\ln(P_2/P_1)`$ fixed. The right side is then constant. The left
side is a sum of exponentials of linear functions of the
empirical weights, hence convex. Each $`H_j`$ is positive at
finite z, including at zero. The weight polytope has just two
linear constraints counting total mass. Its vertices have
support on at most two entries. It suffices to check two
entries with **real** multiplicities summing to m.

Now apply the weighted arithmetic-geometric mean inequality
to the two products. For any $`0\le r\le1`$ the right side
of (3) is at least

```math
 K C_r\prod_i P_{1,i}^rP_{2,i}^{1-r},\qquad
 C_r=(\alpha/r)^r((1-\alpha)/(1-r))^{1-r}.
```

Use the continuous endpoint conventions. We may select r
separately in each part of the calculation because these are
all lower bounds on the same fixed right side. We minimize
the geometric combination at the **same scale w** in each
entry. Minimizing the two prices separately discards this
constraint. The checker uses $`r=j/32`$ for $`0\le j\le32`$.

## The real intervals

For each of the two entries use a contrast interval
$`z\in[l,u]`$ in $`[0,3]`$ or the tail. Write
$`t=\sqrt{v/w}=e^{\pm z}`$. Both assignments are necessary.
When $`t=e^{-z}`$ relax $`w\ge e^{2z}`$ to $`w\ge e^{2l}`$
throughout the interval. Otherwise $`w\ge1`$. Also impose the
reciprocal knot interval for each linear piece. A singleton
cut only needs $`w=1,t=e^z`$.

At fixed t on a piece, the two unnormalized prices are
$`A+B w`$ and $`C'+D'w`$ with positive coefficients. Before
clamping w to its piece, the derivative of the log normalized
combination has the sign of

```math
 B D' w^2+(2r-1)(B C'-A D')w-A C'.
```

Use its unique positive root, clamped to the allowed interval.
The same stationary calculation is harmless on a one-point
interval. The implementation rounds the coefficients down
first, bounds the positive root to a grid unit by integer
square root, and rounds the common denominator up. A
weighted geometric mean with dyadic r needs only successive
multiplications and square roots.

For fixed w and piece, $`\ln P_l`$ has second derivative at
most one with respect to z. Indeed the numerator contributes
$`\ln(A+B w+bwe^{\pm2z})`$ with curvature at most one, and
the term $`-\ln(1+e^{\pm z})`$ is concave. Hence multiplying
the endpoint price bounds by $`1-(u-l)^2/8`$ gives lower
bounds under geometric interpolation. The relaxed domains
include the same w at both endpoints. This is why the
minimization can precede interpolation.

For the frequency factors use

```math
 H_j^2=1-\frac{2e^z}{(1+e^z)^2}(1-\cos(jz)).
```

A lower bound $`B_0`$ follows from the smaller endpoint cosine
minus $`j^2(u-l)^2/8`$, clamped below at $`-1`$, and the prefactor
at l. For positive $`B_0`$,

```math
  (\ln H_j)''\ge -\frac{1+j^2}{4B_0}-\frac14 .
```

Differentiate the log modulus twice and bound the complex
term by $`(1+j^2)e^z/|1+e^{(1+\mathrm i j)z}|^2`$. Inflate both
endpoint bounds by the exponential of the curvature allowance
times $`(u-l)^2/8`$, bounding $`e^s\le1/(1-s)`$ for $`0\le s<1`$.
This yields upper bounds under geometric interpolation. For
an interval too wide for that test one may use a common
upper bound from the larger endpoint cosine plus the chord
allowance and the prefactor at u, or just one.

At $`z\ge3`$ use $`H_j\le1`$. For $`t=e^z\ge20`$ each normalized
price increases at fixed w, since $`(20^2+40)b>A+B`$ on
every piece $`A+B w+bv`$. This also works on the singleton
cuts with $`B=0`$ and e in place of b. In the reverse order
write $`w=e^{2z}v`$.
Then $`v\ge1`$, $`w>400`$ and the first piece applies.
At fixed v each normalized price increases with $`e^z`$ by
the same derivative test with b and B exchanged. Its
minimum over $`v\ge1`$ is at one since $`400 B+b>A`$. The
checker can therefore use the endpoint at 3 in both orders.

On a two-contrast rectangle, fix multiplicities and a common
r. Hölder gives an upper bound for the sum in (3) by geometric
interpolation of its four inflated corner values. The price
products have geometric lower bounds. A weight working at
all four corners thus covers the rectangle at those
multiplicities. The same argument applies between any two
multiplicities having a common successful r. Start with
0 and m and bisect when needed. Each accepted segment uses
at least one common weight at **both** ends. Each failed
rectangle must be subdivided or the check fails. In
particular the grid cap does not leave unchecked slivers.

## Checking the scalar and length ranges

Express $`L(x)`$ as a polynomial of $`u=\cos(x/2)`$ using
$`T_0=1,T_1=u,T_{j+1}=2u T_j-T_{j-1}`$. Test the polynomial
against the real part of $`(u+\mathrm i\sqrt{1-u^2})^j`$ summed
with the same coefficients at 33 distinct rational points.
The degree is at most 22. On $`[-1,1]`$ positivity follows
by conversion to Bernstein form and dyadic subdivision with
nonnegative coefficients. This step is essential. Positive
coefficients on the frequencies alone would not suffice.

To check the second inequality in (2), multiply the difference
by $`e^{-x/2}`$ on $`[-3,3]`$. The resulting function is

```math
 L(x)+\lambda e^{x/2}-(\lambda+c+x)e^{-x/2}.
```

Its second derivative is at most
$`(\sum_j h_j j^2+5(\lambda+7))/4`$ using $`e^{3/2}<5`$ and
$`c,\lambda>0`$. Check successive endpoints with that curvature
bound times squared width divided by eight as chord error.
Outside this interval the linear and exponential terms
suffice by their values and derivatives at the two ends.
All exponential and cosine evaluations enclose the Taylor
series at absolute argument at most three, using reciprocal
bounds for negative exponential arguments and the cosine
recurrence for higher harmonics. The positive exponential
remainder after order 32 is below the final term. For the
cosine the alternating terms decrease beyond the first few
and the last retained term bounds the remainder.

Each line of [the program](../checks/three_answers.py) in the table
of rows gives m, last length, a limit on J, then
$`c,\lambda,K,\alpha`$ in units of $`10^{-8}`$ and all $`h_j`$
in units of $`10^{-9}`$ starting at zero frequency. The
complete intervals are

| Limit on J | Ranges checked with (4) |
| ---: | --- |
| 3 | 21, 22–23, 24–32, 30–42 |
| 4 | 42, 43, 44–45, 46–49, 50–57, 57–76, 70–90 |
| 5 | 89, 90–96, 95–128 |
| 6 | 128–149, 145–165 |
| 7 | 165–338, 215–440 |

Run `python3 -BS checks/three_answers.py` from the repository
root. The [reproduction instructions](../checks/README.md#three-answers-and-larger-reports)
also include the negative controls.

On each interval check $`c-J K(.99494)^{n-m}-.000781n`$
at both endpoints. This is a concave function of n. Every
endpoint has more than $`10^{-6}`$ nats of slack. The
zero-frequency argument alone gives
$`\mathrm{𝔼} e^{Z/2}\le J\rho^n`$. By Jensen,
$`\Delta\ge-2\ln(J\rho^n)`$. The test
$`7(.99494/(1-.000781/2))^{440}<1`$ thus suffices from 440
onward. More generally a leading tie at any n requires
$`J\ge\exp[-n(\ln\rho+\delta/2)]`$, as well as every
applicable bound (4).

At 20 flags a genuine list of contrasts in the relaxation
defeats the 21-flag parameters. Repeating $`z=3/64,w=39/20`$
on the $`3,2`$ cut with $`v=w e^{2z}`$ gives a ratio above
.0332139 in (3), against a cap of .03143. This defeats a
particular certificate. It does not supply a physical prior,
a choice of reports or a winning decoder.

The [two-list obstruction](twenty.md)
shows why the [proof at 20](opposite-chains.md) uses a different method. At length 20
keep the two price functions of the 21-flag row and the half
exponential tilt. For **every** mixture of the two price products
and **every** finite nonnegative measure on frequencies with
nonnegative cosine transform, the deficit certificate of this
form cannot exceed .014261 nats. It needs more than .0156.
This includes a continuous Gaussian measure and every finite frequency
choice in this formulation. It leaves other prices, other tilts
and other uses of the actual physical probabilities open.
