# A price for the other positions

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Use the [five-name experiment and notation](five-names.md).
This argument applies on **every** position outside the
independent random prefix. Even if its best numerical
parameters happen to be zero, the comparison between the
two histories must still be applied on that position.

## Why an extra restriction is needed

Consider the formal argument charging only $`H(q)+M-T_i-Y_i`$.
If a visible context predicts H with certainty, the high
name can retain $`\ln2`$ nats and the orientation can be
certain. That local cost can vanish. A different
context could appear to make up the lost yield.
But if the first context uses a cut isolating H,
the new edge has to be mixed. Its divergence from
the reference is at least $`\ln(5/4)`$ because the
reference mixed probability is only $`4/5`$.

Even this argument breaks if we just assume the cut isolates
H. Both twins could share their side with another site,
allowing the new survivor to be L. The remedy is to look
at **where the new LL edges can go**. If the side was nearly
certain on the shared record, they must be accounted for on
nearly certain records in the original experiment too.

## Charging the redraw

Use constants $`a=.0315`$, $`\lambda=.2`$, $`\gamma=.085`$.
Write $`B,B'`$ for the original and new class edge at i.
Set $`s=\max(d,1-d)`$ with d computed from $`F,D_{< i}`$.
Let $`[B]`$ mean one on LL and zero otherwise, and put

```math
\phi(s)=\max(0,a+\lambda\ln s).
```

The mean of $`\phi(s)([B]-[B'])`$ is exactly zero. It uses
the **same** side prefix on both draws. In general the mean
would change on restricting to particular survivor prefixes.

In contrast the following test of the new pair can use
the current X and the whole observation Z. Sort the low
classes by decreasing conditional probability in q with
fixed tie breaking. Choose $`z,b,c'\in[0,a]`$ from q. Use a
charge $`\delta`$ on the new class edges in the table and
zero on all mixed edges. The associated gain is
$`G_u=-\gamma\ln𝔼_p e^{-\delta/\gamma}`$. For compactness
write $`e_y=\exp(-y/\gamma)`$ and $`g(w)=-\gamma\ln((12+w)/15)`$.

| Survivor | Charges on 12, 13 and 23 |
| --- | --- |
| H | $`z,z,z`$ |
| 1 | $`b,c',\min(b,c')`$ |
| 2 | $`b,\min(b,c'),c'`$ |
| 3 | $`c',c',c'`$ |

The gains for H and class 3 are respectively
$`g(3e_z)`$ and $`g(3e_{c'})`$. For both 1 and 2 the gain is
$`g(e_b+e_{c'}+e_{\min(b,c')})`$.

At fixed $`(X,S)`$ tilt p proportionally to $`e^{-\delta/\gamma}`$.
Divergence from this normalized law is nonnegative, so

```math
-\gamma D_{\mathrm{KL}}(P_{B'\mid X,S}\Vert p)
 \le 𝔼[\delta(B')\mid X,S]-G_u .
```

The gain means $`q\cdot G`$ at Z. We need to bound the
remaining extra charge
$`\delta(B')+\phi(s)([B]-[B'])`$
minus $`\lambda`$ times the divergence of the fine side
probability from d. We average over both orientations
at a fixed edge, taking a worst case over the new pair.
The cut on reversal is common, and the coarse probability
d is fixed when the transcript and earlier sides are fixed.

## Two scalar bounds

On a mixed edge let t be the probability of H surviving.
When L survives, the loss is H and the redrawn edge cannot
be LL. With H surviving the extra charge is at most
$`(z-\phi(s))_+`$. Put $`d_0=e^{-a/\lambda}>1/2`$ and
$`k(t,d)=D_{\mathrm{KL}}({\mathrm{Ber}}(t)\Vert{\mathrm{Ber}}(d))`$.
Including the binary entropy, the charge is at most

```math
h(t)+\max\{0,\ tz-\lambda k(\max(t,d_0),d_0)\}.
```

For $`t\le d_0`$ simply use $`t z`$ as the addition. Otherwise
the best alignment of sides uses s for the H posterior.
On $`s\le d_0`$ the divergence is smallest at $`d_0`$.
On $`s\ge d_0`$ the positive alternative has value
$`t(z-a)+\lambda[h(t)+(1-t)\ln(1-s)]`$, also maximized at
the boundary. This proof does not project a minority H
probability onto the majority interval. Doing so can
underprice the branch.

On LL take $`k_0=b`$ at 12 and $`k_0=c'`$ at 13 or 23.
When the new edge is LL it contains the original loss.
Thus the allowed $`\delta`$ is at most $`k_0`$ in **either**
orientation. Otherwise the extra charge is $`\phi(s)`$.
Writing $`t_*=\max(t,1-t)`$, the bound is

```math
\begin{aligned}
 h(t)+\max\{k_0,\ a-\lambda J_0(t_*)\},\\
 J_0(r)=2h((1+r)/2)-h(r).
 \end{aligned}
```

Indeed $`\ln s-k(t_*,s)`$ is maximized at $`s=(1+t_*)/2`$,
giving $`-J_0(t_*)`$. All formulas include zero probabilities
by limits. The letter J with subscript zero is a scalar
function, distinct from the information J in the experiment.

## A checkable finite inequality

Write $`\tau=1.0036`$ and $`b_*=.0085`$.
At a leaf of the subdivision, fix the three tilts, the
forecasts $`h_{v,B}`$ for the two or three available classes
and four numbers $`\beta_u`$. Use probability one for a sole
available class.

1. On every edge uv with $`u< v`$, assign each of the other
   two classes independently to u or v. Denote the resulting
   classes on u's side by $`B_{uv}`$ and the complement by
   $`B_{vu}`$. Consider **all** $`4^6`$ assignments m.
2. For each m choose two log costs $`x_{uv},x_{vu}`$
   per edge, allowed to depend on m. For every $`0\le t\le1`$
   their weighted mean $`t x_{uv}+(1-t)x_{vu}`$ must
   dominate the relevant scalar bound. Each u must satisfy

```math
\sum_{v\ne u} K_{uv}
 [x_{uv}-\tau\ln h_{v,B_{uv}}(u)]\le\beta_u .
```

3. Check at each of the four cell vertices q that

```math
\begin{aligned}
&H(q)-\epsilon q_0\ln2+\epsilon c \\
&+q\cdot(G-\beta)-b_*(q_0-2/5) \\
&\quad\ge .000895 .
\end{aligned}
```

This last expression is concave in q at fixed prices and
forecasts. Thus the entire cell passes. For any f choose
the placement giving the largest expected prediction cost
on **each edge jointly for its two orientations**. The
[split-name argument](five-names.md#predicting-the-survivor-on-a-cut)
pays at most that cost. Apply step 2 to the resulting m.
The bound is $`f\cdot\beta`$, so averaging at Z gives
$`q\cdot\beta`$. Restore the name cost $`\epsilon M`$
using $`M\le q_0\ln2`$. Step 3 proves

```math
\begin{aligned}
 \sum_{\mathrm{late}}𝔼 D_i^*
 \le{}&(1-\rho)n(\epsilon c-.000895)\\
      &+\lambda L+\gamma\Delta .
 \end{aligned}
```

Here the expectation includes the order and random prefix.
In particular the original charge with $`\phi`$ vanished
only after averaging. The test prices do not add outcomes
to the instrument.

## Certifying a scalar price

For any $`0< r< 1`$ let $`N(r)=(-\ln r,-\ln(1-r))`$.
The line given by these two endpoint values majorizes
binary entropy. To majorize the maximum of two concave
functions use the componentwise larger costs from their
respective tangents. The two contact points can differ.

* On HL use $`N(r)`$ and also the tangent at another
  point w to the second alternative. For $`w\le d_0`$ this
  is $`N(w)+(z,0)`$. For $`w\ge d_0`$ it is

```math
N(w)+\left(z-\lambda\ln(w/d_0),
       -\lambda\ln\frac{1-w}{1-d_0}\right).
```

  It is always safe to use the second alternative's
  simpler upper bound $`h(t)+tz`$ alone.
* On LL put the cheaper price first and consider only
  $`t\ge1/2`$ by symmetry. Use $`N(r)+(k_0,k_0)`$ and the
  tangent at $`w\ge1/2`$ to $`h+a-\lambda J_0`$. Write
  $`v=\ln((1+w)/2)`$. The latter has prices

```math
\begin{aligned}
x&=-\ln w+a+\lambda(2v-\ln w), \\
y&=-\ln(1-w)+a+\lambda(v-\ln2).
\end{aligned}
```

  This function is concave since $`J_0''(w)=1/[w(1+w)]`$.
  Raising the second price if necessary keeps it no
  cheaper than the first. Reversing the order of t can
  then only increase the charge. Using $`h(t)+a`$ also
  suffices on every such edge.

The [integer verifier](../checks/four_classes.cpp) uses
floating point only to propose dyadic contact points. It
certifies the log costs separately and checks the four
inequalities on every assignment. Insufficient proposals
are failures of verification. They cannot establish a
counterexample. See the [arithmetic and tests](redraw.md#arithmetic-of-the-placement-checks).
The check of a list of prices alone omits the vertices
and the coverage test. Only a complete tree can certify
the claimed local bound.

## Tree format

Start at the simplex of q with the three L probabilities
in decreasing order. Its vertices, in order, are
$`(1,0,0,0)`$, $`(0,1,0,0)`$, $`(0,1/2,1/2,0)`$ and
$`(0,1/3,1/3,1/3)`$. The remaining orders follow by symmetry.
One integer in a row indicates an edge, numbered from zero
in order 01, 02, 03, 12, 13, 23. Halve that edge.
In the first subtree replace its higher-index vertex by
the midpoint. In the second replace its lower-index vertex.
The two closed children cover the parent.

At a terminal row read integers divided by $`10^{12}`$.
The first seven give $`z,b,c'`$ and the four $`\beta`$ entries.
For each excluded loss color in increasing order list the
two-element subsets of the other three colors in lexicographic
order and then the triple. Give each forecast in increasing
order within its subset. There are 43 entries per leaf.
The independent test of table shape, sums, all vertices
and prices is part of the mathematical proof.

## Arithmetic of the placement checks

The [C++ verifier](../checks/four_classes.cpp) represents
the cell coordinates with common denominator $`6\cdot2^{55}`$.
All midpoint operations are exact at the permitted depth.
The log bounds have scale $`F=2^{54}`$. Integer products
and divisions round outward. For $`1\le x\le2`$ take
$`u=(x-1)/(x+1)`$ and use the odd series for twice the
inverse hyperbolic tangent of u through degree 35.
The tail is at most $`2(1/3)^{37}/(37(1-1/9))< 1/F`$.
Reduce other arguments by powers of two. The alternating
series through degrees 14 and 15 gives upper and lower
bounds on $`\exp(-x)`$ up to $`x=.0315/.085`$. Horner
evaluation switches upper and lower bounds on each
subtraction. Upper exponentials give lower gains.

For frequent dyadic log arguments, split the mantissa
into the lower grid point of a grid of spacing $`1/2048`$
on $`[1,2]`$ times $`1+v`$. Here $`0\le v< 1/2048`$.
Multiplying the remainder by the downward-rounded
reciprocal, then rounding down again, understates
$`Fv`$ by less than two. Use the degree four and three
alternating polynomials at the lower and upper arguments
to bound $`\ln(1+v)`$. Grid logs use the preceding odd
series. The least positive table probability is bounded
below by $`10^{-12}`$. The dyadic tangent arguments and
their complements are at least $`2^{-54}`$. Thus the
rounded forecast costs are below $`28F`$ and the two
prices below $`46F`$ each. Each residual in the four row
tests scaled by $`6F`$ stays between $`-444F`$ and $`480F`$,
within signed 64-bit range. Vertex sums use signed
128-bit arithmetic and stay below $`2^{120}`$ in
absolute value.

The program searches for suitable price pairs by
updating four positive weights according to their
current slacks and selecting nearby tangents.
The table need store only the subset forecasts, charges
and four upper bounds. A cache can reuse an already
checked pair of prices on the same type of edge within
a leaf. Each assignment still has to pass all four
integer tests. The [test instructions](../checks/README.md#four-class-certificate)
include a failing price table and an independent
decimal traversal.
