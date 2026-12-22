# Certifying a yield at one probability

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#ternary)

[The bit table](ternary.md) · [Why the credits suffice](ternary-intervals.md)

An upper bound has to allow all preparations and all replies.
A prediction of the survivor can do this with one inequality for
each of the 100 occupied rectangles.

## Predicting the hidden corner

For each report s and cut pair r choose positive weights
$`w_{sr}(A)`$ on the rectangles crossing r. Given a loss e,
the possible survivors lie in the opposite quadrant $`Q(e,r)`$.
For $`y\in Q(e,r)`$, let $`A(y,e)`$ be the rectangle with opposite
corners y and e. Use the prediction

```math
\begin{aligned}
 Z_{sr}(e)&=\sum_{y\in Q(e,r)}b_s(y)w_{sr}(A(y,e)),\\
 P(y\mid e,s,r)&=\frac{b_s(y)w_{sr}(A(y,e))}{Z_{sr}(e)}.
\end{aligned}
```

A zero normalizer means the row has no mass. Otherwise this
prediction is positive wherever the true law is positive. By
nonnegative relative entropy, the expected negative log
prediction bounds the conditional entropy from above. Omit
zero-likelihood terms and write

```math
\begin{aligned}
 F_s(A,r)&=\sum_{x\in C(A)} b_s(x)
       \ln\frac{Z_{sr}(e_A(x))}{b_s(x)w_{sr}(A)},\\
 Y&\le\tfrac14\sum_A\pi(A)\sum_s\max_{r\text{ crossing }A}F_s(A,r).
\end{aligned}
```

Before maximization, one reply probability $`q_s(r\mid A)`$
multiplies the **entire corner sum**. Maximizing separately at
each corner would give Alice information she lacks. Both reports
use the same $`\pi`$. Thus the desired credit g follows from

```math
          \sum_s\max_r F_s(A,r)+m_Ag\le4\ln6
                  \quad\text{for every } A.
```

## A common vector of 100 weights

The [first calculation](../checks/ternary/sweep.cpp) takes
$`w_{sr}(A)=w(A)`$. Omit the factor $`w(A)`$ in the denominator
of F to get G, keeping the weights inside Z. Since the likelihoods
sum to one at each corner, the test becomes $`T_A(w)\le w(A)`$
where

```math
 T_A(w)=\exp\left(\tfrac14\left[\sum_s\max_r G_s(A,r)+m_Ag\right]
                        -\ln6\right).
```

T is nondecreasing in each weight. Start at one and only decrease
a weight when its new value is at least T on the **previous**
vector. This can be done simultaneously at many rectangles. A
weight that ends below one passes by considering its last decrease.
A weight that stays at one passes if its test succeeds at any
round. This explains why the calculation can focus on relatively
few rectangles after the first decrease.

Use the grid of weights $`k/192`$, with $`1\le k\le192`$. Test
twice the combined cost, charge included, against
$`8\ln(6k/192)`$. Choose the least
passing k when that lowers the weight. In the first round compute
all costs at unit weights, then retest the outstanding rectangles.
Allow up to four more rounds of decreases and retests. Failure
on one rectangle sends the entire grid onward.

Two shortcuts use the fact that every G can only decrease.

* At a retest of a weight still at one, skip a reply if its unit
  cost plus the **maximum** unit cost on the other report and
  the charge already pass. Every pair involving that reply is
  then covered. It suffices to maximize over the remaining choices
  on each report. If either list is empty, all pairs are covered.
* For the second decrease let H be the largest upper unit cost
  on one report, in the [coarse integer units](ternary-checks.md#arithmetic).
  Recompute replies with unit costs above $`H-320`$. Include
  $`H-320`$ itself in that report's maximum as a bound on all
  skipped replies. Later decreases recompute all choices.

## Giving each reply its own weights

[The second calculation](../checks/ternary/fallback.cpp) uses
the full freedom of $`w_{sr}(A)`$. It starts at one and tries up
to 16 multiplicative updates, normalizing within each s,r. At a
rectangle let $`M_s=\max_r F_s(A,r)`$,
$`u_s=\sum_{x\in C(A)} b_s(x)`$ and
$`d=(M_0+M_1+m_Ag)/4-\ln6`$. For $`u_s>0`$ the update factor is

```math
                    \exp\big((F_s(A,r)-M_s)/u_s+d\big).
```

For zero mass use factor one. These floating-point calculations
only propose weights. Every success requires a fresh integer test. Scale
the proposed weights by $`2^{37}`$, truncate and enforce a minimum
of one. With $`B=65536`$ use integer likelihoods $`n_s(x)=Bb_s(x)`$
and sums $`Z'`$ formed with those integers and the integer weights.
In the test for each A, use the following cost for report s and
reply r, with log scale $`L=2^{35}`$.

```math
 \sum_{x:\,x\in C(A),\ n_s(x)>0}
 n_s(x)\left[
    \mathrm{high}(Z'_{sr}(e_A(x)))-
    \mathrm{low}(n_s(x)w_{sr}(A))\right].
```

For input x, high and low [enclose](ternary-checks.md#arithmetic)
$`L\ln x`$. Sum the two maxima, add
$`m_A\lceil LBg\rceil`$ and compare with
$`4B\,\mathrm{low}(6)`$. This verifies the charged inequality
directly. If a credit cannot be certified we still need
[another proof of the adjacent intervals](ternary-endpoints.md).

## The deterministic gap

At a deterministic completion identify a table by the mask of its
ones, with bit $`5i+j`$ for row i and column j numbered from zero.
Exchanging reports lets us use at most twelve ones. Enumerate sorted
multisets of five binary rows. Keep the least integer under column
permutations followed by row sorting, testing the transpose as well.
These operations preserve preparation and reply freedom. This gives
1,507 classes, also the [independent count](ternary-checks.md)
with no middle cells.

Among the 100 balanced cut pairs, test all four quadrants of each
for constancy. Exactly six representatives are neutral, with masks
0, 99, 231, 1023, 7399 and 3248028. For **all other 1,501 masks**
the separate-weight integer test succeeds with $`m_A=4`$ at every
rectangle and $`g=1/100`$. Thus the entire probability mass pays
the charge, giving

```math
                          Y\le\ln6-1/100 .
```

This part of the calculation uses no information about which
cells moved to reach that completion. Even the upward-rounded
credit per moving corner is covered.
