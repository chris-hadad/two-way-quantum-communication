# Extracting a useful bit from any number of answers

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#short-bank)

Fix **one preparation** on any number n of [saved blocks](first-tests.md).
Suppose an experiment earns g nats more than the best strategy
on this preparation with Bob's first measurement omitted. If
$`g>0`$, then a bit can already earn a strictly positive gain
over the same benchmark. In fact its first outcome can be made
arbitrarily rare **on every survivor word**. This uses one
original answer at a reduced scale and one coherent residual.

An improvement on **optimized** silence requires more. A bit
can recover part of a gain on the specified preparation while
losing the whole gain over the best preparation. In particular,
a proof about bits on the best silent preparations answers the
arbitrary-alphabet question on those preparations only.

## A quantitative reduction

Keep the [same fair orientations](first-tests.md#which-measurement-is-being-tested), first likelihoods $`b_s(x)`$
and response kernels $`q_s(r\mid A)`$. Use one positive root
per actual outcome throughout. Denote by $`Y(b,q)`$ the entropy
contribution of one column, including its mass. It is homogeneous
in b. Choose **any** legal silent reply q, with yield
$`J=Y(1,q)`$, and put

```math
 g=\sum_sY(b_s,q_s)-J,\qquad c_s=\max_x b_s(x),\qquad
 K=\sum_s c_s\le\min(5^n,|S|).
```

Drop zero columns. Completeness gives $`K\ge1`$. If $`K=1`$
every column is constant, and choosing among silent replies
independently of X cannot beat the best silent policy.

For any $`0< t<1`$, make one candidate per s. Use likelihoods
$`t f_s,\ 1-t f_s`$, where $`f_s=b_s/c_s`$, and replies
$`q_s,q`$, respectively. The **best** candidate has gain over J
at least

```math
 \frac{tg-\rho(t)+K\rho(t/K)}K,\qquad
                  \rho(t)=t+(1-t)\ln(1-t).                     \quad\text{(1)}
```

In particular this is positive for every sufficiently small t
when $`g>0`$. The finite list always contains a single s with
positive derivative at zero, so one may even fix the identity
of the rare answer before taking t to zero.

To prove (1), work under the silent history law of q. Write W
for the loss and actual reply and $`P_W`$ for the distribution
of X there. At every occupied row put
$`\bar f_s=𝔼[f_s(X)\mid W]`$. Define the linear charge

```math
 C_q(f)=𝔼[f(X)(-\ln P_W(X))].
```

Ignore zero joint entries before taking logs. Expanding the
entropy of that row after multiplying its cells by $`1-t f_s`$
gives exactly

```math
 Y(1-t f_s,q)=J-t C_q(f_s)
  -𝔼[\rho(t f_s(X))-\rho(t\bar f_s)] .
```

The subtracted term is nonnegative by convexity. After weighting
by $`c_s`$ and summing it is at most $`\rho(t)-K\rho(t/K)`$.
Use the chord through 0 and t in the first term and Jensen
with weights $`c_s/K`$ in the second. Both the pointwise and
the conditional sums of $`c_s f_s`$ are one. The weighted sum
of the linear charges is J, and the weighted sum on the rare
branches is $`t(J+g)`$. Divide by K. This selection is made
before the experiment. No component of the residual has been
measured. A silent optimizer exists by compactness, and the
same argument permits mixed replies or zero-probability rows.

For $`g>0,\ K>1`$ the maximizing t on the right side is

```math
 t=\frac{1-e^{-g}}{1-e^{-g}/K},\qquad
 \text{guaranteed gain}=
 \frac{g+(K-1)\ln((K-1)/(K-e^{-g}))}{K}.
```

Differentiate (1), whose numerator has decreasing derivative
$`g+\ln(1-t)-\ln(1-t/K)`$. A simpler comparison uses
$`t=1-e^{-g}`$ and drops the positive last term in (1), giving
$`(g-1+e^{-g})/K`$.

## How close must the preparation be?

Write $`D=n\ln6/2-J`$ for the loss of optimized silence on this
preparation. A result ruling out a bit above the **free-input**
silent optimum implies $`g-1+e^{-g}\le K D`$ for any gain
$`g>0`$ on the same input. In particular if $`D=0`$ then **one
bit suffices to witness any violation**, however many first
answers were originally used. This includes any mixture of
uniform crossings of balanced cut tuples. In the reverse
direction a bit is itself a finite alphabet. The argument
preserves an upper bound on the number of distinct input
distributions since it only scales an original column and
forms its complement.

On such a mixture the [four-line price](two-noisy.md#opposite-biases-are-enough)
for two blocks is the average silent charge $`C_q`$ using
conditional mixture weights at each pair word. Thus the
inequality $`Y(b,q')\le C_q(b)`$ for every column and reply is
**equivalent** to the no-gain assertion there. In general the
same equivalence holds with any optimal q and its own charge
for the comparison with J. Necessity uses the derivative at
zero for a violating column. Sufficiency sums the charges by
completeness. These are prices at a fixed preparation. A charge found for one preparation may fail on another.

A finite list of positive-gain protocols does not change
which direction matters. At any fixed table and replies, the
entropy is concave in the preparation. Publicly randomizing
settings produces the average of their actual yields. If that
beats the best silent rate then at least one setting does so.

## A biased cycle with all sites restored

Use the [earlier six omissions](biased-cycle.md)
with doublets 01 and 23 and singleton 4. Omit two different
colors, each forward word 01, 12, 20 of probability $`2/9`$
and each reverse of probability $`1/9`$. Draw the occupied names
uniformly within colors, independently. The full site yield
equals the color yield plus $`4/3`$ bits at optimum by the
[independent name table](permutations.md#why-splitting-a-color-into-individual-names-cannot-help).
Here is a direct calculation of the silent optimum.

At the color level name a cut by its isolated color on each
axis. For each reply r, put weight one on every omission
compatible with it except that when r is reverse, put weight
two on its reversal. At an observed loss predict the omission
proportionally to these weights among those compatible with
the loss too. This predicts the survivor since the loss and
omission determine it. For every forward omission the product
of the four reciprocal forecasts is at most 6. For each reverse
omission it is at most 12. These are all 24 legal comparisons
in [the check](../checks/short-bank/columns.py). They use a common reply on all
four orientations. On a forward omission choose equally
between the two compatible forward replies. On a reverse
omission use its reversal. Each forward reply receives equal
prior mass from the three compatible omissions so that the
forecasts are exact there. The site optimum in bits is

```math
 \frac43+\frac16\log_2 6+\frac1{12}\log_2 12
         =2.06290729184695\ldots .
```

The [three-answer strategy](biased-cycle.md#the-two-measurements)
reaches 2.21747003953640 bits with $`K=3/2`$.
At $`t=1/4`$, the bound (1) guarantees over .00976 **nats** and all
three extractions give over .01636 nats, or a total exceeding
2.08651 bits. At $`t=10^{-12}`$ the gain exceeds
$`7.14\cdot10^{-14}`$ nats. The [best redesigned bit](biased-cycle.md#why-no-bit-does-better-on-the-central-interval)
still earns about 2.21066 bits and every one of these choices
loses to $`\log_2 6`$ with a free input.

[Check the calculation](../checks/README.md#short-bank) ·
[Why 25 answers suffice at two blocks](column-scales.md) ·
[A bit with an optimized input](moving-support.md)
