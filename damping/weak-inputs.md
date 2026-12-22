# Two positions near a constant likelihood

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#first-measurements)

In the [five-site experiment](first-tests.md) on two saved
blocks, suppose each likelihood column b is identically zero
or satisfies

```math
\max b\le(17/15)\min b.
```

Then every joint preparation and stochastic separating response
gives $`Y\le\ln6`$ nats. The strength and probability may differ
between answers. This is also the step in
[the noisy predicate proof](two-noisy.md#the-whole-interval-next-to-zero)
that handles arbitrarily small biases. For a rare answer with
a large bias, even a very weak change to a second answer can
matter. We will keep some of the second answer's entropy cost
to pay for the first. We use the [line comparison](variation.md)
on every orientation.

## A single column and reply

Let $`\alpha=\ln(3/2),\ \beta=\ln(8/9)`$. Fix one answer
and cut tuple. Scale a positive b by its midrange so
$`b=1+g,\ |g|\le\delta=1/16`$. All charges and scores are
homogeneous in b. On each axis take independent uniform
endpoints on each side of the cut, then a fair orientation.
Write a for the four endpoints and t for the pair of orientation
bits, giving four possibilities.
At fixed t write x for the survivors, e for the opposite endpoints,
$`d_i`$ for the size of survivor side i and $`P_i`$ for uniform
resampling of that survivor. The notation $`\bar f`$ averages x
holding e and t fixed, while $`o(f)`$ averages t at fixed a.
Use $`\mathrm E`$ for reference averages. The actual pre-likelihood
mass $`\pi(a)q_s(r\mid a)`$ for this reply, after normalizing,
is a density D(a) against the reference law on a. Ignore zero
pre-likelihood mass.

Charge this branch

```math
\mathrm E D\left[2\beta b+\alpha\sum_i d_i P_i b\right].
```

The orientation average of the bracket at every a is independent
of the cut, since on either axis $`d_iP_i b`$ averages to half
the sum over all five names. Restore the two stripped scales,
sum replies at each a,s and then sum answers using completeness
on every survivor word. The total charge is
$`2\beta+5\alpha=\ln6`$.

For any unbalanced cut use the uniform forecast in each box.
The contribution of $`\ln d_i-\beta-\alpha d_i`$ is nonpositive
at all sizes, with mean $`-\alpha/2`$ on an unbalanced axis
before b. The error
$`\alpha\sum_i d_i(I-P_i)g`$ averages to at most
$`6\alpha\delta`$ at each a, since each summand before $`\alpha`$
is at most $`2(d_i-1)\delta`$. Thus the score minus the charge is
at most $`\alpha(6\delta-(1-\delta)/2)<0`$.

From now on both cuts are balanced, with sizes 2 and 3. Set
$`G=\sum_i d_i(I-P_i)`$, $`h=g-\bar g`$, $`H=o(\alpha Gg-h)`$
and

```math
K(f)=\mathrm E f\ln(f/\bar f).
```

Use zero contribution on null rows. The branch excess equals
$`\mathrm E D\alpha Gg-K(Db)`$, since
$`\ln d_i=\beta+\alpha d_i`$.

## Separating two sources of divergence

With $`c=1/[2(1+\delta)]`$ and
$`\lambda=1-\delta-\delta^2/(1+\delta)`$, we have

```math
K(Db)\ \ge\ \lambda K(D)+\mathrm E D h+c\mathrm E D h^2 .
 \quad\text{(1)}
```

Indeed split the log into $`\ln(D/\bar D)`$ and
$`\ln(b/\bar b_D)`$, where $`\bar b_D=\overline{Db}/\bar D`$
on a positive row. In the first term use
$`D\ln(D/\bar D)-D+\bar D\ge0`$ with $`b\ge1-\delta`$.
The contribution from $`b(D-\bar D)`$ averages to
$`\mathrm E D h`$. The second term is a Jensen gap for
$`y\ln y`$ whose second derivative is at least $`2c`$.
It gives $`c\mathrm E D h^2-c\mathrm E\bar D(\bar b_D-\bar b)^2`$.
By the total variation bound on expectations for a function
of range $`2\delta`$ and Pinsker's inequality, the last
expectation without c is at most $`2\delta^2 K(D)`$.

Use a reserve $`\rho=.08`$ of the coefficient $`\lambda`$, writing
$`\tau=\lambda-\rho`$. For the reserve,
$`K(D)\ge\mathrm E D\ln D/2`$. In fact two opposite orientations
retain complementary endpoint sets as e. The sum of their two
marginal divergences from uniform is at most the full divergence
by nonnegative mutual information.

## The test in the remaining entropy

Construct $`u(a,t)`$ with $`\bar u=0`$, $`o(u)=H`$. In each
orientation box split g into its mean, its two centered one-axis
marginals and the doubly centered interaction. To form a pair
function k(a), use the following components.

* For each of the four endpoints of side size i, take the mean
  of its two centered marginal functions from the two boxes
  selecting that endpoint. Multiply by $`\alpha i-1`$.
* For each of the four pairs of endpoints on different axes
  with side sizes i,j, take the interaction from their box
  and multiply by $`(\alpha(i+j)-1)/3`$.

Sum these eight terms and set $`u=k-\bar k`$. A given one-axis
term is kept half the time and an interaction three quarters
of the time. This verifies $`o(u)=H`$ term by term. Orthogonality
of the endpoint components and Jensen's inequality on the two
averaged marginals give

```math
\mathrm E u^2\le
 \max_{i,j\in\{2,3\}}\left\{(\alpha i-1)^2,
                   (\alpha(i+j)-1)^2/3\right\}\mathrm E h^2
              \le .685\,\mathrm E h^2 .
```

The factors compare retention $`1/2,3/4`$ with the original
box frequencies $`1/2,1/4`$ and include the squared factor
$`1/9`$ on interactions.

We also need

```math
|u|\le2.35\delta,\quad o(\overline{u^2})\le .94\delta^2,
 \qquad o(h^2)\le2.742\delta^2. \quad\text{(2)}
```

For $`i,j\in\{2,3\}`$, let $`a_i=2(1-1/i)`$,
$`l_2=.190,l_3=.217`$ and
$`m_{22}=.208,m_{23}=m_{32}=.343,m_{33}=.478`$.
The l and m values bound the absolute multipliers in k from above.
At fixed losses and survivor sizes i,j the term in u depending
on just the first survivor has root mean square at most
$`B_{ij}\delta`$ and maximum absolute value at most
$`a_i B_{ij}\delta`$, where
$`B_{ij}=l_i+a_{5-j}m_{i,5-j}`$.
This includes the interaction with the *lost* second endpoint.
Centering in that lost variable costs at most $`a_{5-j}`$ in
maximum norm. Centering the surviving variable is an orthogonal
projection in root mean square and costs at most $`a_i`$ in
maximum norm. Use $`B_{ji}`$ for the second survivor.
The remaining doubly centered term has root mean square at most
$`m_{ij}\delta`$ and maximum at most $`a_i a_j m_{ij}\delta`$.
Thus take the maximum of
$`a_i B_{ij}+a_j B_{ji}+a_i a_j m_{ij}`$, and for the second
bound take the four-box average of
$`B_{ij}^2+B_{ji}^2+m_{ij}^2`$ by orthogonality at each e.
The last bound averages $`4(1-1/(ij))^2`$.

## Close the estimate

Conditional relative entropy against the tilt by $`u/\tau`$
gives

```math
\tau K(D)\ge\mathrm E D H-L\mathrm E D\,o(\overline{u^2}),
 \qquad L=.622.
```

Indeed $`\tau\ln\overline{\exp(u/\tau)}`$ is at most
$`\overline{u^2}/[2(\tau-2.35\delta/3)]`$ by the exponential
series, $`n!\ge2\cdot3^{n-2}`$ for $`n\ge2`$, and $`\bar u=0`$.

Set $`A=L o(\overline{u^2})`$, $`B=c o(h^2)`$. By (1) the
excess is at most

```math
\mathrm E D(A-B)-(\rho/2)\mathrm E D\ln D
       \le(\rho/2)\ln\mathrm E\exp(2(A-B)/\rho).
```

Put $`v=2A/\rho,\ w=2B/\rho`$. By (2), $`0\le v\le.058`$,
$`0\le w\le.127`$. Then

```math
e^{v-w}-1\le (e^v-1)+(e^{-w}-1)
 \le v\left(1+\frac{.058}{2(1-.058/3)}\right)-w(1-.127/2).
```

Its mean is nonpositive since

```math
.622\cdot.685\left(1+\frac{.058}{2(1-.058/3)}\right)
      < .439 < .440 < c(1-.127/2).
```

This proves the bound. The [rational controls](../checks/detectors/corners.py)
check all numerical inequalities separately. No lower bound
on a positive answer probability or on an occupied-word mass
enters the estimate.

## Keeping some of the cost

For the [origin interval](two-noisy.md#the-whole-interval-next-to-zero)
we need a stronger form. If the scaled column is between
$`1-1/23`$ and $`1+1/23`$, the excess on a balanced reply,
per unit of pre-likelihood mass, is at most
$`-D_{\rm KL}(P\Vert U_r)/23`$. Here P is the normalized law
of the pair word on this reply before inserting the first
likelihood, $`U_r`$ uniform on the 36 crossings. On a reply
with a singleton cut the excess is below $`-.625(2/23)`$.

Indeed put $`\delta=1/23`$. In (1) retain the extra term
$`(2/23)K(D)`$, at least $`D_{\rm KL}(P\Vert U_r)/23`$ by
the complementary loss argument. Use
$`\rho=.054,\ \tau=\lambda-\rho-2/23,\ L=.642`$
in the remainder. All the norm bounds above still hold.
Now $`v\le.043,\ w\le.093`$, and

```math
.642\cdot .685\left(1+\frac{.043}{2(1-.043/3)}\right)
 <.450<.456 < c(1-.093/2).
```

This gives the balanced estimate. For the other replies
use $`\alpha[6\delta-(1-\delta)/2]<-.625(2/23)`$.
[Check the constants](../checks/detectors/corners.py).
