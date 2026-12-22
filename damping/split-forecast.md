# Why a sphere can certify all posteriors

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

The likelihood that Bob uses on a given survivor is common
to all its possible partners. A useful way to exploit this is to
introduce **another** random index chosen from the survivor
alone at the current history. It can refine the mathematical
forecasts. We must pay for all the information it supplies them.

The resulting test is particularly short. For each row of the
[joint prediction](joint-cost.md), keep the five-number price v.
Let $`𝒱`$ consist of the verified prices at this position,
including every relabeling justified by that proof. A sufficient
test for the adjusted late floor to hold is

```math
\boxed{\quad
  \max_{v\in𝒱}\sum_x w_x e^{-v_x/2}
       \ \ge\ \sqrt{\sum_x w_x^2}
       \qquad\text{for every }w\ge0 .
 \quad}                                                     \quad\text{(1)}
```

Thus one can check a Euclidean ball in five dimensions.
It suffices to pass this test even if we cannot select a single v at each posterior
satisfying $`q\cdot v\le H(q)`$. Indeed any such v supplies
(1) at $`w=\sqrt q`$ by Jensen, but different rows can now
contribute to the prediction for the same q. The numerical proof uses the split criterion.

## A split, before choosing the row

Keep the actual variables and the notation of the
[joint proof](light.md#information-accounting).
Take a fixed late position, put $`U=X_i`$,
$`Z=(S,X_{< i})`$, $`F=(S,R)`$ and let D denote the common
side word of X and the redraw W. Use any stochastic function
of $`Z,U`$ to draw M, independently of all else given these
variables. Write $`I=I(U;M\mid Z)`$. Draw M *after* forming the
actual histories. No player measures it and no extra variable
is added to the real rate.

Take $`J_i=H(U\mid Z)-T'_i-Y'_i`$, with
$`T'_i=H(D_i\mid B,R,Z)`$ and $`Y'_i=H(U\mid B,R,Z,D_i)`$.
Before introducing M into either predictor, pay for
$`1-\lambda`$ of $`T'_i`$ by replacing it with
$`T_i=H(U\mid A,Z)\ge T'_i`$. This use of coarsening and
exchange holds in mean. Keep the original exchange term
with its original side forecast at $`F,D_{< i}`$, which has
the same observation on both draws.

Retain the full $`H(U\mid Z)`$. Split every remaining forecast
by M. The additional budget has these four parts.

1. Splitting $`T_i`$ costs $`(1-\lambda)I(U;M\mid A,Z)`$.
2. The change in $`\lambda T'_i+Y'_i`$ costs
   $`I(U;M\mid B,R,Z)-(1-\lambda)I(D_i;M\mid B,R,Z)`$.
   Use the chain rule since the observed cut and U determine
   $`D_i`$. The term is at most I.
3. The change in the yield term costs
   $`\epsilon I(U;M\mid E,R,Z)\le\epsilon I`$.
   Revealing W to bound this entropy causes no further
   problem. Given $`E,F`$ the redraw was independent of X,
   and M uses just the survivor and its past.
4. The side price uses a divergence to the original forecast
   given $`F,D_{< i}`$. Keep that predictor fixed. Refining
   only the priced conditional law from $`A,F,D_{< i}`$ to
   $`A,F,D_{< i},M`$ raises the bill by
   $`\eta I(U;M\mid A,Z)`$. The full pairs and previous
   sides recover $`X_{< i}`$, and Alice's kernel adds no
   orientation information there. The divergence of the
   new pair given X and S is unchanged by M.

Each positive information term is bounded using
$`I(U;M\mid Z,H)\le I`$ for any additional original observation H.
It follows by independence given $`U,Z`$. The total price is at
most $`d I`$ for $`d=2-\lambda+\epsilon+\eta=1.8384`$, hence
also for $`d=2`$. This allows **different** shifts, t and k
in every component. Picking an exchange parameter a or a
different centered vector h after learning M would require
another argument.

At the fine history $`Z,A_{>i}`$, multiply the law f by the
chosen M likelihood and renormalize. At each directed edge
the factor depends on the survivor and the same Z. There
is still one f over the whole graph, with the same distribution
of cuts under reversal. Apply the joint forecast and its
orientation inequality using the chosen row. Let $`q=P(U\mid Z)`$,
$`p_j=P(M=j\mid Z)`$ and $`q_j=P(U\mid Z,M=j)`$.
For each Z it suffices to find a split and rows such that

```math
H(q)\ge\sum_j p_j\left[q_j\cdot v_j+
                                      dD(q_j\Vert q)\right].   \quad\text{(2)}
```

Only the post-split forecast bound is local here. In particular
neither exchange nor the orientation comparison has been
applied pointwise to a prefix.

## The exact geometric reformulation

Write $`u_{jx}=P(M=j\mid U=x,Z)`$. For an arbitrary reference
prior r on the rows, the mutual-information charge in (2),
before multiplication by d, is at most
$`\sum_x q_x D(u_{\cdot x}\Vert r)`$, with equality for $`r=p`$.
Minimize in u first at fixed r. The Gibbs optimizer is
proportional to $`r_j e^{-v_{j,x}/d}`$. Then minimize over r.
Consequently (2) means that for some r

```math
H(q)+d\sum_x q_x\ln s_x\ge0,\qquad
 s=\sum_j r_j \exp(-v_j/d).
```

Finite alphabets allow any completion on null sites.
For $`d=2`$ the convex hull of the positive vectors in this
sum, closed downward by adding the nonpositive orthant,
contains the nonnegative part of the unit ball if and only
if (1) holds. For a failed containment a separating linear
functional must have all coordinates nonnegative by downward
closure. Its supremum on the ball is its Euclidean norm.
Containment supplies $`s_x\ge\sqrt{q_x}`$, proving sufficiency.
Conversely if (1) fails at unit w, use $`q_x=w_x^2`$.
The log expression divided by two is
$`\sum_{q_x>0}q_x\ln(s_x/w_x)\le \ln(w\cdot s)< 0`$ for every r.
This proves equivalence to (2) with the specified universal
charge. It is not a necessary condition for the physical
rate comparison.

[The geometric checker](ball-test.md) certifies (1)
on the whole nonnegative cone using the five prices
from each verified row. The index M in this proof is
only for the analyst. Physically revealing a label
and then keeping its best branch would be a different
experiment.
