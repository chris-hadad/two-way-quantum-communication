# When an endpoint can tie

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#ternary)

[The bit table](ternary.md) · [Coarse intervals](ternary-intervals.md)
· [Forecasts](ternary-forecasts.md)

A grid can lose one of its distinctions at a deterministic
endpoint. For example, place a single moving cell inside a
two-by-two square of zeros, with ones everywhere outside the
square. At zero that square is a whole quadrant and the grid
can tie. At any interior probability the exceptional cell
prevents a neutral split. Demanding a positive credit on every
moving corner at zero would reject the tying strategy.

## A finer partition

[The verifier](../checks/ternary/fallback.cpp) first tries
separate weights at any interior knot still lacking its full
credit. It then uses the [tangent table](ternary-intervals.md)
where both endpoints have their full credits. Otherwise it
covers the entire interval afresh.

Use numerator coordinates $`a < b`$ with denominator $`B=65536`$.
When $`0 < a < b < B`$, put $`d=b-a`$. A sufficient credit at
**each** endpoint, per moving corner, in units of $`1/(LB)`$
with $`L=2^{35}`$, is

```math
       \left\lceil\frac{Ld^2}{8a}\right\rceil+
       \left\lceil\frac{Ld^2}{8(B-b)}\right\rceil .
```

Indeed $`\phi''(u)=1/u`$ for $`\phi(u)=u\ln u`$ at positive u.
On an interval of width w where this is at most K the chord
excess at relative position z is at most
$`Kw^2 z(1-z)/2\le Kw^2/8`$, by subtracting a quadratic.
Apply this once to each of the two changing likelihoods. This
bounds the binary entropy excess over its chord, which
[controls the yield](ternary-intervals.md#a-convex-function-of-the-probability).

Reuse a credit only when it is at least the required amount.
Otherwise test that endpoint directly with the new charge. If
a trial fails, bisect and require success on both halves. An
uncovered interval of numerator width one fails the verification.

For an outer interval needing this procedure, insert points at
distances $`1,2,4,\ldots,256`$ times $`1/8192`$ from its
deterministic endpoint. The last is exactly $`1/32`$. The positive
interval rule now handles everything except the first step.

## The first step away from a deterministic table

Write $`\delta=1/8192`$. Move distance $`z\delta`$ from the
endpoint with $`0\le z\le1`$, reflecting the argument at the
right end. At each moving corner one report rises from zero and
the other falls from one.

At a **non-neutral** completion the zero-end chord excess is
$`\delta z\ln(1/z)\le\delta/e < 3\delta/8`$, with the continuous
value at zero. The other report costs at most
$`\delta^2/[8(1-\delta)]`$. Charge the sum at both ends, rounding
each term up on the $`LB`$ scale. This costs less than the
[deterministic gap](ternary-forecasts.md#the-deterministic-gap)
at the completion. The near knot must pay the same charge.

At a **neutral** completion allocate the two costs differently.

* For the rising report use $`z\ln(1/z)\le1-z`$. A charge
  $`\delta`$ at the deterministic end alone suffices. For a given
  reply and moving corner look at the quadrant opposite its
  loss. If the report has zero likelihood throughout the
  quadrant at the endpoint, every mass in that row scales by z.
  Its entropy contribution is linear by homogeneity, even with
  several moving cells. Omit the charge in this case.
* For the falling report use $`z(1-z)\le z`$ in the curvature
  bound. Charge $`\delta^2/[2(1-\delta)]`$ at the near knot alone.
  The integer forecast there tests this charge rounded upward.

To see the weighting explicitly, a mass $`c b`$ in a row has
$`c=\pi(A)q_s(r\mid A)/4`$, fixed throughout the interval.
The chord excess of $`\phi(c b)`$ is c times that of $`\phi(b)`$.
The convex row-sum term can only help. Thus each charge carries
this same c, and the rising charge may depend on the actual reply.

## Paying only when the quadrant is mixed

At a neutral completion use unit weights and fix a rectangle.
For each report s and legal r form the integer

```math
 P_s(r)=\prod_{\substack{x\in C(A)\\b_s(x)=1}}
           \left|\{y\in Q(e_A(x),r): b_s(y)=1\}\right|.
```

An empty product is one. Its log is exactly the unaveraged
forecast cost for this report. Flag r for s if some moving corner
has $`b_s(x)=0`$ but its quadrant contains a cell with
$`b_s(y)=1`$. For every rectangle the integer check verifies

```math
\begin{aligned}
  \max_r P_0(r)\max_r P_1(r)&\le 1296=6^4,\\
  \max_{r\text{ flagged for }s}P_s(r)\max_r P_{1-s}(r)&<1296
                     \quad(s=0,1).
\end{aligned}
```

Use zero for an empty flagged maximum. If either chosen reply
requires a charge, the product is at most 1295. The slack before
dividing by four is at least

```math
               \ln(1296/1295)>1/1296>4\delta .
```

This pays for every moving corner, since each has only one
rising report. Without a flagged reply the weak inequality
suffices. Averaging over any pair of reply choices with the
specified marginals gives the required bound for stochastic
replies.

The [enumeration](ternary-checks.md) includes 21,975 such
endpoint checks. The finer partition and the tangent intervals
together leave no uncovered values of t.
