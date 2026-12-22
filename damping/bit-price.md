# Why every bit loses some of the price

[Research home](../README.md) · [Amplitude damping](README.md) · [Mixtures of two crossing designs](../contents.md#mixtures-of-two-crossing-designs) · [Checks](../checks/README.md#changing-the-preparation)

A bit has a useful constraint. If the three forward likelihoods on
one answer are in decreasing order, they are in increasing order on
the other. The largest entry of each list makes it costly to use
one of the four cuts. We can price that cost even when Alice changes
all six omission weights.

Use the [notation and row prices](three-choices.md#pricing-all-finite-alphabets)
for the main law. All logs are base two. This argument bounds
**all binary outputs**, with no restriction on how many different
biases Bob uses. It does not assume the bit is a merger of the
three-answer rule.

## A deduction at one index

Set $`\lambda=143004/163169`$ and

```math
 A_*=1-\log(1+\lambda),\quad
 B_*=\log(1+1/\lambda)-1 .
```

We have $`0<A_*<.1`$ and $`B_*>A_*`$. Provided every
$`B_k^+\ge b_0=.29`$, we can deduct

```math
 \min_i T_i,\qquad T_i=A_*r_i-B_*t_i
```

from (1) **before dividing by four**. The forecasts may depend
on the minimizing index. If the minimum is nonpositive, (1)
already suffices. Otherwise every $`r_i>0`$.

On the first answer sort the forward likelihoods as
$`a=u_i\ge b=u_j\ge c=u_k`$ and put $`e=1-a`$.
On the other answer the sorted list is $`1-c,1-b,e`$.
Pad a constant report with a zero answer if needed.

### What the first answer leaves unused

Suppress the forward sign. The unused charges at omission l include

```math
 r_l\left[u_l v_l+
 b_0\sum_{m\ne l}u_m(1-v_l-w_{lm})\right].
```

The bracket is at least $`b_0c`$. On v it pays $`u_l`$, on either
w it retains one term of the sum, and on z it retains both.
Keep this estimate at j,k. For i we can save more on the two pairs
of off-diagonal survivors involving i.

For $`m\ne i`$, take $`f=r_i w_{im},\ g=r_m w_{mi}`$ and
$`x=u_m/a`$. Predict the two masses in proportions
$`1-2^{-x},2^{-x}`$. Cross entropy gives

```math
 \begin{aligned}
 F(fu_m,ga)&\le af\,G(x)+u_mg,\\
 G(x)&=-x\log(1-2^{-x})\\
 &\le .58+.68x .
 \end{aligned}
```

Use continuity at zero. If a vanishes, both masses vanish.
For the last line the second derivative has the sign of
$`x\ln 2-2(1-2^{-x})`$, negative by the chord on the unit interval.
At $`x=9/20`$ the tangent has intercept $`x^2/(2^x-1)<.58`$
and slope $`-\log(1-2^{-x})-x/(2^x-1)<.68`$.
The [arithmetic check](../checks/preparation/choices.py) bounds both.

Compared with $`af+u_mg`$ this saves at least $`fR`$, where
$`R=.42a-.68b`$. At i the v choice saves a, at least R. The z
choice keeps at least $`b_0b`$. Thus for $`z=z_i^+`$ the savings
so far at i are at least $`r_i[(1-z)R+b_0bz]`$.

### What the diagonal row contributes

At loss and cut $`ii`$, put $`h=t_i z_i^-/r_i`$ and $`d=u_i^-`$.
Per unit $`r_i`$ the difference between the swapped allowance
and the entropy is

```math
 \begin{aligned}
 az+hd-F(zd,ha)
 &\ge a[A_*z-B_*t_i/r_i]_+\\
 &\quad-.09e .
 \end{aligned}
```

Here the brackets mean positive part. If they vanish or a is zero,
use nonnegativity. Otherwise $`h<z`$. At $`d=a`$ predict z,h in
proportions $`1,\lambda`$, giving a difference at least
$`a(A_*z-B_*h)`$. The difference is convex in d and its derivative
there is $`h-z\log(1+h/z)`$, between $`-.09`$ and zero. Indeed
$`y\le\log(1+y)\le y+.09`$ on $`[0,1]`$ by the chord and
the tangent at .44. Since $`d-a\le e`$, this proves the estimate.

Put $`\alpha=T_i/r_i\in(0,.1)`$. The combined expression

```math
 (1-z)R+b_0bz+a[A_*z-B_*t_i/r_i]_+
```

is at least $`\min(R,\alpha a)`$. At zero and one this follows
directly. At the only bend $`z_0=1-\alpha/A_*`$ consider b.

* If $`R\le\alpha a`$, then $`b\ge(.42-\alpha)a/.68`$, so
  $`b_0b\ge\alpha a`$.
* Otherwise interpolate linearly in b between zero and this threshold.
  At zero use $`.42(1-z_0)\ge\alpha`$.

All original differences are nonnegative. Combining the two unused
charges at j,k with the estimate at i therefore gives at least

```math
 \begin{aligned}
 &b_0(r_j+r_k)c-.09r_i e\\
 &\quad+\max(0,\min(r_iR,T_i a)).
 \end{aligned}
```

Only forward unused charges, two forward pair comparisons and one
diagonal row have been used on this answer.

### Adding the complementary answer

Apply the same bound with indices k,j,i and heights $`1-c,1-b,e`$.
The coefficients of e and c outside the maxima now are

```math
 b_0(r_j+r_i)-.09r_i,\quad
 b_0(r_j+r_k)-.09r_k .
```

These exceed $`T_i,T_k`$ respectively. Thus if either minimum takes
its T term we can supply the missing fraction of that T. Otherwise
put $`r_*=\min_l r_l`$. The two maxima give at least $`r_*`$ times
the sum of the two R values, even if one R is negative. The total
divided by $`r_*`$ is at least

```math
 (2b_0-.09)(c+e)+.42(2-c-e)-.68\ge .16 .
```

This exceeds $`\min_l T_l/r_*`$ by using an index with weight
$`r_*`$. The deduction follows, including ties and zero likelihoods.

## Choosing the forecasts

At an index minimizing T take reference weights
$`r=.163169,\ t=.143004`$. At each other index take
$`(2/3-r)/2,\ (1/3-t)/2`$. For a reference pair u,v set

```math
 P_i^+=\frac{v}{2/3-u+v},\qquad
 P_i^-=\frac{u}{1/3-v+u}.
```

Only the forecasts use those weights. At the chosen index subtract
$`A_*`$ from W and add $`B_*`$ to V. The [check](../checks/preparation/choices.py)
verifies the required $`B_k^+`$ floor. All adjusted W are below
1.619128, all V are below 4.356001 and both V values exceed both W
values. Using the larger coefficient in each group and $`p=2/3`$
gives a main upper bound below 2.216188 with names. Allowing the
extra component gives **less than 2.216189 ebits per two blocks**.

For comparison, the [fixed two-to-one cycle](biased-cycle.md) gives
a best bit near 2.21066. The [site check](../checks/preparation/trial.py)
contains a feasible bit earning over **2.21406445978**. Its function
`binary()` lists exact rational weights. On survivor colors 02 and
20 the first answer is certain, on 00 and 22 it has two distinct
biases, and elsewhere it has probability zero. For each answer
the corresponding dictionary lists the omission prior times each
cut probability. Divide by the prior to recover the reply kernel
before applying Bob's likelihood. Use independent uniform names.
This is a lower bound on the best bit.

[Three choices](three-choices.md) · [The physical trial](three-trial.md)
