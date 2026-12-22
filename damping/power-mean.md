# Checking the scalar inequality on a whole interval

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Here are the details behind the [coarse side test](side-odds.md).
Write $`\rho=8/11`$, $`q=1/\rho`$, $`\theta=.075`$. To prove
the inequality on a band $`l\le\alpha\le h`$ use
$`b=12l`$ and $`c=(1-h)/3`$. These make the test harder
since the power mean is at most the arithmetic mean and
the right side increases with c.

Fix the mean m of u. We must upper-bound

```math
𝔼 u\ln u-m\ln m+
 b[(𝔼 u^\rho)^q-m]
```

by $`\theta f(m,c)`$. There is a maximizing law by compactness
of the convex hull of the moment curve. Means zero and
one are immediate. Linearize the positive convex power
at a maximum. Its tangent is a lower bound with equality
there, so that law also maximizes the linearized objective.
Up to affine terms the new integrand is
$`u\ln u+\lambda u^\rho`$ with $`\lambda>0`$.
Its second derivative changes sign at most once, from
negative to positive. A supporting line of the upper
concave envelope at an interior m can touch at most
once in the strictly concave part and never inside a
strictly convex part. Zero is excluded by the infinite
positive derivative there. A point of inflection cannot
be an extra interior contact since the derivative has
a strict minimum there. It suffices to treat laws on
v and 1 with $`0\le v\le m`$, including constants.

## A region with no cost

Define

```math
\begin{aligned}
A(v)&=v\ln v/(1-v), \\
B(v)&=(v^\rho-v)/(1-v), \\
M&=m+(1-m)B(v), \\
F(v,m)&=(1-m)A(v)-m\ln m \\
&\quad+b(M^q-m).
\end{aligned}
```

This F is the required left side for the two-point
law. Use continuous endpoint values. At $`m=v`$ or
$`m=1`$ it vanishes. The sign of the second derivative
in m is that of

```math
-1+bq(q-1)(1-B(v))^2 m M^{q-2}.
```

This increases since $`1< q< 2`$ and $`M\ge m(1-B)`$.
Thus F is concave and then convex in m, allowing
either interval to be empty.

For $`v\ge v_0`$ check the initial slope by

```math
\begin{aligned}
 (1-v)F_m(v,v)={}&-\ln v+(1+b-bq)v\\
 &+bqv^{1-\rho}-(1+b).
 \end{aligned}
```

This and its derivative vanish at one. Its second
derivative is $`(1-b(1-\rho)v^{1-\rho})/v^2`$, changing
from positive to negative. Hence the maximum is at
one of the two endpoints. The check at $`v_0`$ is negative.
This proves $`F\le0`$ for this range. For $`v\le v_0`$,
when both F and $`F_m`$ are negative at $`m=m_0`$, the
same argument in m proves $`F\le0`$ above $`m_0`$.

| Lower and upper $`\alpha`$ | $`v_0`$ | $`m_0`$ |
| --- | ---: | ---: |
| .38 to .385 | .120 | .175 |
| .385 to .4 | .110 | .175 |
| .4 to .45 | .080 | .150 |
| .45 to .62 | .050 | .100 |

## Covering the rest

In each remaining rectangle with $`v\le v_0,m\le m_0< c`$
use the chord above A and a tangent above B at the right
v endpoint. Indeed

```math
\begin{aligned}
 A''(v)&=\frac{1/v-v+2\ln v}{(1-v)^3}\ge0,\\
 B(v)&=1-\rho\int_0^1[v+(1-v)t]^{\rho-1}dt
 \end{aligned}
```

and B is increasing and concave. Use an upper tangent
at the m midpoint for $`-m\ln m-\theta f(m,c)`$.
After substitution the upper bound is convex in each
variable separately, so test just four corners.
Subdivide both coordinates if needed. Rectangles disjoint
from $`v< m`$ need no test. At $`m_0`$ also check the value
and slope using that A decreases and B increases.

[The verifier](../checks/side_moments.py) accepts
686 rectangles in the four bands. It uses integer powers
to enclose roots and the positive odd series for logarithms
after reduction to $`[1,2]`$, with the geometric tail.
It checks rational upper bounds on all the stated tests.
