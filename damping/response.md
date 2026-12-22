# When a little information costs entanglement

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

The [earlier calculation](variation.md) located the
positive quadratic component at a single cut and treated
the uniform ten-pair input at fixed length. Here we extend
the calculation over product designs, optimize the cut
distribution with exact margins, and separately
[control changing length](weak-length.md).

At the uninformative report the two-versus-three cuts achieve
$`B=\ln(6)/2`$ nats per flag on every product input in the
[balanced segment](ten-edges.md). In fact there is a strict
local maximum there. More surprisingly, **freeing the input
changes the sign of the best quadratic response**. On three
flags the best directions are described by Latin squares.

Use the [same two messages](counted.md), without any
restriction on the joint separating reply. All results here
are for the conditional yield Y in nats. For clarity we use
the word *balanced* for two different conditions. A balanced
cut means a partition of sizes two and three. A balanced
design is a distribution on the ten two-site parts with each
site included with probability $`2/5`$.

## The results

Choose a balanced design independently at each axis and
then a uniform crossing pair given the cut. Alice prepares
the resulting **pair law**, without disclosing any latent cut.
The designs can differ. This includes the entire segment,
since the weight of part c there is $`.4-3p_c`$ for pair
probability $`p_c`$. The crossing law gives each pair its
intended mass and makes every survivor uniform.

Let $`r_s`$ be the probability of a first outcome and
$`g_s(x)=P(s\mid x)/r_s-1`$ for each positive outcome.
Write $`t_s=\|g_s\|_\infty`$ and $`r(g_s)^2=5^{-n}\sum_x g_s(x)^2`$.
Allow an arbitrary finite number of outcomes.

* At each fixed n, if every $`t_s\le 1/(100\cdot20^n)`$, then
  $`Y\le n B-.048\sum_s r_s r(g_s)^2`$. This strict loss
  applies to every informative channel in the stated range.
* At n equal to three, the substantially wider neighborhood
  $`t_s\le.004`$ gives
  $`Y\le3B-\sum_s r_s(.132-26.5t_s-891t_s^2)r(g_s)^2`$.
  The loss coefficient exceeds .011 everywhere in that range.
* The sharp limiting coefficient of the loss, uniformly over
  the designs and lengths in the **quadratic comparison**,
  is $`\frac5{36}[1-(3\ln(3/2)-1)^2]=.1323851477\ldots`$.
  For a compulsory symmetric sign with nonzero centered
  direction and positive design weights, waiting helps
  strictly to second order. Both timings lose to omission.
* With **arbitrary preparation** on a triple, use sign
  probabilities $`(1\pm t g(x))/2`$ with $`|g|\le1`$. Put
  $`\Gamma=(9\ln(3/2)-1)^2/7-1`$. The supremum over directions,
  priors and replies is
  $`3B+\Gamma t^2/18+o(t^2)`$, with
  $`\Gamma/18=.00014433586\ldots`$. The same coefficient holds
  for arbitrary finite reports with $`t_s\le t`$ and for
  equiprobable signs. There is an explicit
  [five-name construction](latin.md). The preferred preparation
  must change when approaching the sharp coefficient.

There is no uniform-in-n radius claim here. In particular, an
[exceptional word](finite-response.md#adverse-extensions-and-physical-checks)
disproves a length-independent loss constant on a fixed
root-mean-square neighborhood. It does not disprove such a
neighborhood in maximum norm.

## Forecasts at a single cut tuple

Use $`\mu_c`$ for the uniform law on the $`6^n`$ pair words crossing
a tuple c of balanced cuts, extended by fair orientations.
Let a bar denote conditioning on the loss E under this law.
Write $`W`$ for the size of the survivor box at that loss, and
$`a=\ln(3/2),\,b=\ln(8/9)`$ so $`\ln W=\sum_i(b+a d_i)`$
for survivor side sizes $`d_i`$. Let P send a function of
the pair word A to its conditional mean given E, then take
the orientation mean given A. In each coordinate P resamples
one of the two endpoints uniformly, each choice equally likely.
It is self-adjoint, with eigenvalues $`1,1/2,0`$ on constants,
centered single-endpoint terms and centered interactions.
The word operator is the tensor product.

Take one normalized column $`1+g`$. Predictor prices will be
averaged over the actual pre-sign pair weights. Relative to
that normalization a price per pair word is the **fair**
orientation mean of $`1+g`$ times the negative log prediction.
Use the word price

```math
\begin{gathered}
 L_1(A)=nb\,𝔼[g\mid A]
   \\
 +\frac a2\sum_i\sum_{x_i=0}^4
               𝔼[g(x_i,X_{-i})\mid A_{-i}].
 \end{gathered}
```

Only orientations are averaged here. The formula does not
depend on c. At any balanced c its mean equals
$`𝔼_{\mu_c}[g\ln W]`$. Indeed the uniform mean on a
survivor side cancels the size of that side. The first prices
cancel on summing outcomes since $`\sum_s r_s g_s(x)=0`$.

Set

```math
v=𝔼[g(\ln W-1)+\bar g\mid A]-L_1,\qquad
 k=(I-P)^{-1}v
```

on the mean-zero subspace. Predict inside a box proportionally
to $`(1+g(x))(1+k(A))`$. The linear term in the price is
$`L_1+v-(I-P)k=L_1`$. Writing $`h=g+k`$, the quadratic term is

```math
D_c(A)=𝔼[
 g(\bar h-h)+\overline{gk}-\bar h^2/2+(g^2+k^2)/2\mid A].
```

Its mean is

```math
Q_c(g)=\frac12\{𝔼[k(I-P)k]-
                         𝔼\mathop{\mathrm{Var}}\nolimits (g\mid E)\}.
 \quad\text{(1)}
```

The mixed terms cancel in the mean.

Let T take a word function to its means on crossing sets.
The one-axis matrix has entry $`1/6`$ on crossing incidences,
zero elsewhere. Its inverse has value 1 if the two sets
intersect, including equality, and $`-2`$ for disjoint sets.
This follows by multiplying the two ten-by-ten matrices.
Tensor the matrices over the word. Set $`L_2=T^{-1}Q`$.
Adding $`j=(I-P)^{-1}(D_c-L_2)`$ to $`1+k`$ in the predictor
makes the quadratic price common across all cuts. For
the asymptotic calculation all the quantities are in fixed
dimension. The remainder is uniformly cubic in $`\|g\|_\infty`$,
by the ordinary Taylor expansion of the logarithms near one.
A tuple containing a singleton has uniform box price at
most $`nB-a/2`$ at zero, so uniform box forecasts work for all
sufficiently small perturbations even there.

For an upper bound at free preparation one may instead
replace $`L_2`$ by the constant $`Q_c(g)`$ within each cut.
Subtract the common $`L_1`$ and take the largest of these
constants. This avoids any sign issue for the inverse of
an arbitrary preparation. The error after weighting the
actual outcomes remains uniformly cubic.

When the design weights are positive, the perturbed rows
$`\mu_c(1+k+j)`$ are positive probabilities summing to one
on their own supports. The matrix of these rows is a
small perturbation of the invertible T. Solve for the
mixture weights giving the original prior at each sign.
They stay positive in a neighborhood of zero. Dividing
each joint allocation by that **same** prior gives a
physical reply whose forecast is exact. For a symmetric
sign with the reply required early, average the two prices
first and take $`k=0`$. The quadratic term now lacks the
first, nonnegative summand in (1). The original mixture
itself realizes this coefficient. The
[local equations](finite-response.md#analytic-optimizers)
also give analytic optimal values when all masses are
positive. The neighborhood for the positive inverse
need not include a particular fitted signal.

## The two spectra

On a single axis let s and l be the means of a function f
on the small and large sides. If the two endpoints are
$`y,z`$ respectively, define

```math
\begin{gathered}
 W_0 f=(s+l)/2,\\
 W_2 f=(f(y)-s)/2,\\
 W_3 f=(f(z)-l)/2 .
 \end{gathered}
```

Their sum averages over the orientation. At a tensor pattern
$`d\in\{0,2,3\}^n`$, $`m=\#\{i:d_i>0\}`$ and $`D=\sum_i d_i`$,
the nonconstant contribution to v is
$`(a D-1)(\bigotimes_i W_{d_i})g`$. This follows by expanding
the orientation mean. For $`g\ln W-L_1`$ each active endpoint
contributes its side size times a. The orientation mean of
$`\bar g`$ removes all but the constant pattern. Different
patterns are orthogonal and P acts on each by $`2^{-m}`$.

At **one fixed tuple**, split the survivor space on each
axis orthogonally into constants, the sign of the side, and
the two within-side contrast spaces. The latter consist
of functions supported on the indicated side with sum zero
there. The loss determines the side but gives no information
within a side. Formula (1) therefore gives the following
eigenvalues for $`2Q_c`$ in the survivor norm under $`\mu_c`$.

| Tensor | Eigenvalue |
| --- | ---: |
| Function only of sides | 0 |
| Contains both a side sign and a contrast | $`-1`$ |
| m contrasts with no side sign | $`(aD-1)^2/(2^m-1)-1`$ |

In the last line each endpoint map on its contrast divides
the squared norm by two. The last line is positive **only**
for three large-side contrasts, with value $`\Gamma`$.
For $`m=4`$ the largest numerator is below 15 and subsequent
ratios are below two. At smaller m check both extremes
of D and the last two values at $`m=3`$.

For the **balanced average**, use the uniform survivor norm.
On a unit centered f let $`u=𝔼_c(W_0 f)^2`$. Since
$`W_0 f=\sum_{x\in c} f(x)/12`$ and the small-side inclusion
probabilities equal .4, the three averaged squared norms are

```math
V_0=u,\qquad V_2=1/4-9u,\qquad V_3=1/4-4u .
```

The squared norm of the loss prediction averages to $`26u`$.
Thus $`0\le u\le1/36`$. These forms polarize and have no cross
terms with constants on averaging. Diagonalize the first
on each centered site space. For a unit tensor with m
nonconstant factors and eigenvalues $`u_i`$, independence gives

```math
\begin{gathered}
 2Q=\prod_i(26u_i)-1+
 \\
 \sum_{d\in\{0,2,3\}^m\setminus\{0\}}
 \frac{(a\sum_i d_i-1)^2}{1-2^{-\#\{i:d_i>0\}}}
 \prod_i V_{d_i}(u_i).
 \end{gathered} \quad\text{(2)}
```

This time m counts the nonconstant input factors. Every
other factor is a constant. The sum in (2) is strictly
positive from the all-large term. This proves the strict
timing advantage to second order when the two optimizers
are attainable. Yet the full expression is negative.
By multiaffinity maximize at endpoints. The
[rational checks](../checks/weak_response.py) give the stated maximum
at degree one, $`u=1/36`$. Degrees two through seven give
$`Q<-.18`$. For $`m\ge8`$ use $`\sum_d V_d\le1/2`$ on each
axis to obtain

```math
Q\le ((13/18)^m-1)/2+(3ma-1)^2 2^{-m}<-.165.
```

Both positive terms decrease. For sharpness put mass .4
on one small part and .2 on each pair in its complementary
triangle. Take a centered contrast constant within each
of those two parts, and approach the design by positive
balanced mixtures. This attains the stated limiting
coefficient. A [separate calculation](../checks/weak_checks.py)
includes mixed-degree physical tests.

## A finite bound with arbitrary replies

Here is a direct bound on the remainder with a larger
neighborhood than a series estimate of the flattened price
would give. Use $`t=\|g\|_\infty`$, $`r=r(g)`$ and put
$`w_*=\mu_c(1+k)`$, $`z=g+k+gk`$. Use the predictor from
$`w_*`$, without j. Write $`\psi`$ for its price minus
$`nB+L_1+L_2`$ on the crossing words. For an arbitrary unit
allocation w on this cut, the cross-entropy error is at
least

```math
\frac{1-\|z\|_\infty}{2(1+\|k\|_\infty)}
        D(w\Vert w_*).
 \quad\text{(3)}
```

Indeed, let $`f=w/w_*`$. The error is the sum over loss boxes
of the entropy functional of f with weights
$`\mu_c(1+z)`$ on the oriented cells. The functional on any
such box is the infimum over $`q>0`$ of the weighted sum
of $`f\ln(f/q)-f+q`$, so comparisons of weights pass to
the infimum. For base weights the conditional functional
is at least half the full one. Normalize the tilted pair
law to check this. Given a side pattern, the losses
select one of each pair of endpoint variables. The average
entropy of these subwords is at least half the joint
entropy by the chain rule, since each variable is selected
half the time. The uniform reference entropies give equality
in that averaging step. Thus divergence after the loss
channel is at most half the original divergence. Comparing
the full functional back to $`w_*`$ proves (3), including
zero entries.

Under the base law, linear cancellation gives exactly

```math
\begin{gathered}
 \psi=𝔼[g(\bar z-z)+\overline{gk}-gk+
    \\
 (1+g)(L(\bar z)-L(z))\mid A]-L_2,\\
 L(u)=\ln(1+u)-u.
 \end{gathered}
```

Moreover

```math
𝔼_{w_*}\psi=
 \frac12𝔼_\mu\mathop{\mathrm{Var}}\nolimits (g+k\mid E)-
 𝒥(z)-𝔼_\mu[k L_2],
```

where $`𝒥(z)`$ is the conditional entropy functional
of $`1+z`$ over the boxes. This follows by integrating the
price and using (1). Bound $`𝒥(z)`$ below by half
the mean conditional variance of z divided by
$`1+\|z\|_\infty`$, by the second derivative of $`x\ln x`$.

For reproducibility take bounds

```math
\begin{aligned}
 \|g\|_{2,\mu}&\le A r,& \|k\|_{2,\mu}&\le J r,\\
 \|k\|_\infty&\le K t,& \|L_2\|_\infty&\le D r^2.
 \end{aligned}
```

Here A and D are scalar bounds only. Write
$`S=1+(1+t)K,\ Z=A+(1+t)J`$. Then with $`St< 1`$ and
$`\ell=S/(2(1-St))`$, valid bounds on the sup norm, RMS
and mean of the residual are

```math
\begin{aligned}
 \|\psi\|_\infty/t^2 &\le 2S+2K+(1+t)\ell S+D,\\
 \|\psi\|_{2,\mu}/(tr)&\le Z+J+2(1+t)\ell Z+D,\\
 𝔼_{w_*}\psi/(t r^2)&\le
 S(A+J)^2/2+(A+J)J+JD .
\end{aligned}
```

Use $`r\le t`$, $`-\ell t|u|\le L(u)\le0`$ for $`|u|\le St`$,
and contraction of RMS on subtracting a conditional mean.
The last line uses $`\|gk\|_{2,\mu}\le Jtr`$ for the cross term.
If (3) supplies coefficient $`\lambda`$, exponential tilting
bounds the excess over the common price by

```math
\lambda\ln𝔼_{w_*}\exp(\psi/\lambda)
 \le 𝔼_{w_*}\psi+
 \frac{(1+Kt)e^{\|\psi\|_\infty/\lambda}}{2\lambda}
                    \|\psi\|_{2,\mu}^2 .
```

For $`t\le .01/20^n`$ take
$`A=(9/8)^n,\ J=1.1 A,\ K=3^n,\ D=17^n`$.
The survivor density ratio is at most $`(5/4)^n`$.
The fixed-cut spectrum gives
$`\|k\|_{2,\mu}\le1.1\|g\|_{2,\mu}`$ by dividing the
positive summand of each eigenvalue by $`1-2^{-m}`$.
For the sup norm use the $`6^n`$ equiprobable words.
The absolute eigenvalues of $`2Q_c`$ are at most one and
$`\|T^{-1}\|_\infty=13^n`$, giving D.
Now $`S\le2\cdot3^n`$, $`Z\le2.11 A`$, $`St\le.003`$.
The three displayed right sides are at most
$`6\cdot17^n,6\cdot17^n,8\cdot20^n`$ respectively.
We can take $`\lambda=.48`$. The exponential term costs
at most $`38\cdot17^{2n}t^2 r^2`$. Thus the total
coefficient lost to remainder is at most .0838.
The singleton slack survives since $`4nt+D t^2< a/2`$.

For triples the [separate norm verification](finite-response.md)
gives $`A=1.4,\ J=.85,\ K=3.55,\ D=15.2`$ and allows
$`t\le.004`$. It uses a block decomposition under the
permutations fixing an edge and checks all the small
matrices with rational bounds. In the last estimates use
$`S\le4.57,\ Z\le2.254`$, giving the three bounds 43, 29
and 26.5 and exponential coefficient 891. The
[numerical part](../checks/weak_radius.py) uses
the same exact log interval as the degree checks.
Summing with weights $`r_s`$ and using (2) proves both
finite comparisons.
