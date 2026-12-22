# Testing every possible row

[Damping](README.md) · [Mixed inputs](mixed-inputs.md)
· [Prices](mixed-prices.md) · [Checks](../checks/README.md#feedback)
· [Weight changes](mixed-weights.md)

Fix a loss and a reply. Use the [prices for this reply](mixed-prices.md#the-14-words).
On the positive support of $`z_i=u_i L_i`$, with total Z, it suffices
to prove

```math
 \sum_i z_i\ln(Z/z_i)\le y^\top B y,\qquad
 y_i=\sqrt{z_i},\qquad B_{ij}=\sqrt{Q^r_{a_i,j}Q^r_{a_j,i}} .
```

Indeed, pairing $`u_i Q^r_{a_i,j}L_j`$ with its reverse pays the
two off-diagonal terms by the arithmetic-geometric mean inequality.
The diagonal terms agree. All unused charges are nonnegative.
A singleton has zero entropy and positive price.

## Where a minimum can lie

As in the [63-word row test](row-certificate.md#reducing-to-a-convex-set),
put

```math
 \begin{aligned}
 F(y)&=y^\top B y+\sum_i y_i^2(\ln y_i^2-1),\\
 g(y)&=By+(y_i\ln y_i^2)_i,\\
 J(y)&=B+\mathrm{diag}(2+\ln y_i^2).
 \end{aligned}
```

Take continuous values for F at zeros. For a nonnegative unit
vector w the minimum of $`F(\sqrt t\,w)`$ over $`t\ge0`$ is
$`-\exp(H(w^2)-w^\top B w)`$, with w squared entrywise.
Thus we need $`F\ge-1`$. Growth at infinity gives a minimum and
a small nonzero vector gives a negative value. Restrict to the
positive coordinates of a minimizer y. On this support $`g(y)=0`$
and $`J(y)\succeq0`$, by the gradient and Hessian tests. Since B
is positive entrywise, $`y_i\le1`$. The region with positive
coordinates at most one and $`J\succeq0`$ is convex by concavity
of log on the diagonal. F is convex there.

On each full preparing row where the price is
[exact](mixed-prices.md#when-a-price-is-exact), set
$`d_i=\sqrt{m_i/M}`$. The two identities give $`g(d)=0`$ and
$`F(d)=-1`$ symbolically. We check $`J(d)\succ0`$, which gives
strict convexity on an initial segment toward any other point in
the region. Hence d is the only possible minimizer on this support.
This test also applies if the same cells occur inside a larger row.

## Two strict tests

For any other nonsingleton support choose a rational d in the
region with $`J(d)\succ0`$. Write $`g=g(d)`$. The diagonal of
$`J(y)`$ gives $`y_i\ge\exp(-1-B_{ii}/2)`$. Take positive lower
bounds $`l_i`$ for these exponentials. The tangent gives

```math
 1+F(y)\ge 1+F(d)
      -2\sum_i\max\{g_i(d_i-l_i),g_i(d_i-1)\}.
```

If all $`g_i>0`$, we can use more of the Hessian at y. For any
signs $`s_i`$, test it on the vector $`s_i\sqrt{g_i l_i}`$.
Since $`J_{ii}(y)\le2\ln(y_i/l_i)\le2(y_i/l_i-1)`$, we have

```math
 2\sum_i g_i(y_i-l_i)
 \ge -2\sum_{i< j}s_i s_j B_{ij}\sqrt{g_i l_i g_j l_j}.
```

Add the best such right side to the first test. The sum has at
most ten terms and there are at most 32 sign choices. This extra
test resolves eight matrices in the mixture calculation.

We include every possible support of a minimizer, including proper
faces. Once the lower bound is proved, any entropy equality, rescaled
along its ray, must itself minimize F. Thus only full exact rows
can tie and their positive cells must be proportional to $`m_i`$.

## Reproducing the calculation

From the repository root with CPython 3.12 or later run

```sh
python3 -IBS checks/feedback/mixed.py
```

The [program](../checks/feedback/mixed.py) checks the
[integer data](../checks/feedback/selectors.txt) before use. Divide
all integers by $`10^{14}`$. Lines 1 through 238 give price tables
0 through 16 in blocks of 14 lines in [word order](mixed-prices.md#the-14-words).
Each line gives 12 triples in survivor order 00 through 23,
varying the second color fastest. Each triple multiplies
$`\ln2,\ln3,1`$ in order. The last eight lines give the multipliers
u,v for the replies f,k in the same order with f restricted to 0,1.
Use one pair per compatible word, skipping the others **before**
any relabeling.

The program checks exactness coefficient by coefficient, using
integer powers of 2 and 3 to verify each row sum. For each of
the 21 replies, take all compatible words and their four orientations,
group by loss and test each subset of two or more cells. Within a
price table keep each list of (word, survivor) cells once, counting
the adjusted replies separately. This gives 216 exact and 4,260
strict tests. Of these, 552 contain three cells with first edge 01.
Caching equal matrices with the same exact-weight test leaves 4,454
checks. The least strict tangent margin exceeds 0.000047. This is a
margin in a sufficient test, with no uniform gap in physical yield.

## Precision

Damped Newton steps in floating point only suggest d. All checks use
rational arithmetic. With scale $`10^{28}`$, reduce each log argument
to $`[1,2]`$ by at most 24 powers of two. For reduced x floor each
term of $`2\sum_{j=1,3,\ldots,79}u^j/j`$ at this scale, where
$`u=(x-1)/(x+1)\le1/3`$. Flooring loses less than 40 units
and the geometric tail less than one. The total absolute error
per log is below $`1.1\cdot10^{-25}`$. Integer square roots lose
less than $`10^{-28}`$.

The sum of absolute coefficients per original price is below 40.
Each excess uses 36 weighted words and each correction uses two
multipliers below one. Even including the [perturbation bounds](mixed-weights.md),
which use 60 weighted words with factors at most $`1/200`$,
the error per price stays below $`10^{-20}`$. The resulting prices
used in the tests lie between 0.00009 and 3.01. Thus each geometric
mean has error below $`10^{-17}`$ and the operator error in J
is below $`10^{-15}`$ in dimension at most five.

Put $`\epsilon=10^{-10}`$. Subtract $`\epsilon I`$ before testing
positive definiteness by exact Schur complements. For $`l_i`$ use

```math
       \left(1-\frac{1+(B_{ii}+\epsilon)/2}{4096}\right)^{4096},
```

rounding down at denominator $`10^{10}`$ initially and after every
squaring. This is positive and below the required exponential by
$`1-u\le e^{-u}`$. Use $`g=(J(d)-2I)d`$ and
$`F(d)=(g-d)\cdot d`$. Each gradient error is below $`10^{-15}`$.
Use the computed rational gradient as weights also in the sign test,
where each lies between 0.01 and 1. Changing the tangent slope costs
at most twice the sum of gradient errors since all coordinates lie
in $`[0,1]`$. Together with the error in F and at most 20 ordered
off-diagonal terms using square roots below one, this fits the
additional $`\epsilon`$ subtracted from the tangent bound.
