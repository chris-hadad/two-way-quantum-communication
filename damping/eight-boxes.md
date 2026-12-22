# One pair law for every orientation

[Research home](../README.md) · [Amplitude damping](README.md) · [Seven and eight saved blocks](../contents.md#seven-and-eight-saved-blocks) · [Checks](../checks/README.md#eight-tests)

For the [two-position signal test](eight-signal.md#why-two-letter-scores-suffice)
we need a quadratic function F of the sides with $`C\ge uF`$
in every box, uniform mean at least .009472 and uniform standard
deviation at most .04372. A bound using box size alone nearly
suffices. Here is the obstruction and how the shared pair law
resolves it.

Use the [box notation](eight-signal.md#from-a-physical-reply-to-a-box).
Suppose j cuts have a singleton side. Let x count the selected
one-name sides and y the selected two-name sides. Then

```math
 m=4^{j-x}2^y3^{8-j-y},\qquad q=D/m,\qquad D=5^8/256.
```

For $`j=6`$ put masses .24, .16, .12, .48 on $`(x,y)`$ equal
to $`(0,0),(0,2),(2,0),(2,1)`$, respectively. Spread each
uniformly over the corresponding patterns and each pattern
uniformly over its words. All five nonconstant moments through
degree two in x,y match uniform words. By symmetry within each
type of cut this matches the mean of **every** quadratic in
the side indicators. Yet all used boxes have $`m>D`$, where
the rank and divergence bound $`g(q)`$ is zero. No quadratic
below that bound everywhere can have positive uniform mean.
This is a test of the proof, with no claim of physical attainment.

## The polynomials

Use the table below in units of $`10^{-5}`$. The indicator h
marks whether one distinguished singleton cut is among the x
selected small sides. It appears only for six and seven
singletons. We specify its distribution below.

| j | 1 | x | y | $`\binom{x}{2}`$ | xy | $`\binom{y}{2}`$ | h | $`h(x-1)`$ | hy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | −740 | 0 | 0 | 740 | 0 | 0 | 0 |
| 1 | 0 | −3000 | 0 | 0 | 3000 | 0 | 0 | 0 | 0 |
| 2 | 0 | −1440 | 0 | 3600 | 1440 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 7900 | 0 | 0 | 0 | 0 | 0 |
| 4 | −1140 | −2280 | 1140 | 7180 | 1140 | −1140 | 0 | 0 | 0 |
| 5 | 0 | −2160 | 0 | 4320 | 1440 | −720 | 0 | 0 | 0 |
| 6 | 0 | −2030 | 0 | 4593 | 2030 | −2030 | 1840 | −5350 | −1840 |
| 7 | 0 | −1810 | 0 | 3620 | 1810 | 0 | 1810 | −1810 | −6150 |
| 8 | 0 | −1480 | 0 | 2960 | 0 | 0 | 0 | 0 | 0 |

For $`j=6,7`$, let V record the endpoints on the four-name
sides of the j singleton cuts under Q. It has one law for
all 256 boxes, since Alice uses a common reply through all
orientations. Put $`z_l=\sqrt{Q_V(l)}`$, $`\rho=\sum_l z_l/2^j`$
and $`H=1-\rho^2`$, the squared norm outside the constant
direction. Set $`H_6=.42,\ H_7=.70`$. For $`H\le H_j`$
replace the corresponding table row by

```math
 F=c_j\left(1-x+\binom{x}{2}\right),
 \qquad c_6=.0237,\qquad c_7=.022 .
```

The [rational check](../checks/eight-tests/signal.py) enumerates
all 256 patterns for each of these eleven polynomials. With
weight $`m/5^8`$ it verifies the mean and variance bounds.
The choice of distinguished axis does not change these moments.
A mixture with fixed weights preserves the mean bound and the
standard deviation bound by the triangle inequality. For all
table rows except six and seven, $`F\le g(q)`$ everywhere.
The following arguments treat the remaining cases.

## Small deviation from the constant direction

When $`H\le H_j`$, $`g(q)`$ covers the replacement polynomial
for $`x\ge1`$. At $`x=0`$ W contains all of V. Put

```math
 a_w=1/(D Q_W(w)),\qquad \phi(a)=ae^{1-a},\qquad K=\mathrm E_Q\phi(a_W)
```

on positive cells. For positive v, $`v\mathrm E_P a_W\le u`$.
Also $`H_P(W\mid E)\le H_P(W)`$, and $`P/Q=b_s(W)/v`$
is a function of W. Expanding gives

```math
 C/v\ge D_{\mathrm{KL}}(P\Vert Q)
             +\mathrm E_P[a_W-1-\ln a_W]\ge-\ln K
```

by comparison with Q tilted by $`\phi(a_W)`$. Averaging
$`C\ge-v\ln K`$ with $`C\ge d(v,u)`$ and minimizing in v
gives $`C\ge u(1-K)/2`$. The case $`v=0`$ is immediate.

For each l take $`t=2^j z_l`$, $`k=4^j/D`$.
Every W projecting to l has $`a_W\ge k/t^2`$. Under the uniform
law on all $`4^j`$ values l, the first two moments of t are
$`\rho,1`$. Since $`\phi`$ decreases above one,

```math
 1-K\ge\mathrm E_{\mathrm{unif}}
       [t^2(1-\phi(\max(1,k/t^2)))] .
```

Use the limiting zero contribution at $`t=0`$.

**Six singletons.** The integrand is at least
$`-.3t^2+.5t-.05`$. Above $`13/8`$ this quadratic is
nonpositive. Below $`13/8`$, $`k/t^2>1`$, so the Taylor lower
bound of degree two for $`e^{k/t^2-1}`$ gives an integrand
at least $`t^2(k-t^2)^2/(k^2+t^4)`$. The checker clears the
denominator and verifies positive Bernstein coefficients of
degree six on the thirteen intervals of width $`1/8`$.
At $`t=(i+s)/8`$ the coefficient at index b for $`s^h`$
is $`\binom{b}{h}/\binom{6}{h}`$.

Thus $`1-K\ge\rho/2-.35>.03075`$ since
$`\rho\ge\sqrt{.58}`$. For $`v\ge .78u`$ use
$`C\ge v(1-K)`$. Otherwise use $`C\ge d(v,u)`$ with the
least cost at the boundary $`v=.78u`$. Both give
$`C\ge .0237u`$.

**Seven singletons.** For $`a\ge1`$,

```math
 1-\phi(a)\ge ((a-1)/(a+1))^2\ge(1-1/\sqrt a)^2 .
```

The first step uses $`e^{(a-1)/2}\ge(a+1)/2`$.
Consequently, by Jensen for the squared positive part,

```math
 1-K\ge\mathrm E_{\mathrm{unif}}(t-t^2/\sqrt k)_+^2
 \ge(\rho-1/\sqrt k)_+^2
 \ge(\sqrt{.30}-625/2048)^2 .
```

Thus $`C\ge u(1-K)/2\ge .022u`$. The factor $`t^2`$
inside the positive part is essential. Fix the balanced pair
and give V uniform mass on $`71^2=5041`$ values.
Then $`\rho=71/128`$, $`H<.70`$ and
$`1-K=1-\phi(5041/D)<.671`$. Replacing $`t^2/\sqrt k`$
by $`1/\sqrt k`$ before Jensen would give more than .69.

## Large deviation and one distinguished position

For $`H>H_j`$ expand z in a product orthonormal basis with
first vector constant on each axis. Assign the squared coefficient
of each nonconstant term to one of its nonconstant axes.
The assigned masses sum to H. Choose the distinguished position
with probabilities proportional to these masses, using **one
distribution for all boxes**. F is the average of the table
polynomials over that choice. This is a proof device only.

Let I be the set of x singleton cuts taking their small sides.
Write $`\Pi_I`$ for averaging over V coordinates outside I.
Every term assigned outside I is removed, so

```math
 \xi_I=1-\|\Pi_I z\|^2\ge H_j(1-\mathrm E h).
```

The rank bound covers each table polynomial separately except
at three triples. For those triples we use two divergences at
the **same** posterior P. At positive v take
$`R_*=U_{\mathrm{box}}\otimes P_E`$. The pair word corresponds
bijectively to W,E in the chosen opposite sides. We have

```math
\begin{aligned}
 C&=u-v+v\ln q+vD_{\mathrm{KL}}(P\Vert R_*),\\
 C&\ge d(v,u)+vD_{\mathrm{KL}}(P\Vert Q).
\end{aligned}
```

Under $`R_*`$ the V coordinates outside I are independent uniform
and independent of those in I, which belong to E. Projecting to
V increases the affinity $`\sum\sqrt{Q R_*}`$ or leaves it
unchanged by Cauchy. The projected square root of $`R_*`$ lies
in the range of $`\Pi_I`$, so the affinity is at most
$`\sqrt{1-\xi_I}`$. Comparing P with the normalized geometric
mean gives

```math
 D_{\mathrm{KL}}(P\Vert Q)+D_{\mathrm{KL}}(P\Vert R_*)\ge-\ln(1-\xi_I).
```

Weight the second charge inequality by $`\alpha>1/2`$ and
the first by $`1-\alpha`$. Retain $`1-\alpha`$ times the
divergence sum. With $`r=(1-\alpha)/\alpha`$, minimizing in
$`v/u`$ gives

```math
 C/u\ge 1-\alpha e^{r(1-\ln q)}(1-\xi_I)^r .
```

At $`v=0,\ u>0`$ the left side is one. At $`u=0`$ the required
charge vanishes. The right side is increasing and convex in
$`\xi_I`$. Take its tangent at t with the following parameters.

| $`(j,x,y)`$ | $`\alpha`$ | t |
| --- | ---: | ---: |
| (6,2,0) | .95 | .37 |
| (6,2,1) | .897 | .103 |
| (7,2,1) | .94 | .30 |

For each value $`h=0,1`$ the corresponding polynomial lies
below the tangent evaluated at $`H_j(1-h)`$.
Averaging gives the claimed bound on F since the tangent is
affine with positive slope. This completes the
[signal test](eight-signal.md).

The [calculation](../checks/eight-tests/signal.py) checks these
comparisons before averaging, using the odd log series through
degree 43 with the absolute geometric tail. For the tangent
exponentials it uses the Taylor sum through degree 12 with
twice the first omitted term on $`[0,1]`$. All 2,816 pattern
checks use rational arithmetic. See [reproduction](../checks/README.md#eight-tests).
