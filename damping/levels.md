# Why a hidden decision still pays the integer price

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

Use nats. The following holds on an entire group. It also applies
to a group cut out of a larger experiment when the stated Markov
conditions hold. In particular it gives a sharp one-flag obstruction
even for biased orientations after the visible announcement. For the [coded experiment](coding.md), the visible label is V and the latent variable is the fine choice U. The [ordered decision theorem](decisions.md) uses the same result with a different pair of proof variables.

Let A have **any** law on k pairs, X a fair choice from each
pair independently given A, E the opposite word. Let V be any
channel from X, so $`V-X-A`$. Let U be an additional variable and
R any tuple of cuts crossing those pairs. We require
$`X-(A, V, U)-R`$. U need not itself be obtainable in either lab.
The report V and the decision R may be arbitrarily correlated.
Then

```math
\begin{aligned}
&H(X|E,R,V)-I(U;X,R|A,V)\\
&\qquad\le L((5/2)^k),
\end{aligned} \quad\text{(1)}
```

where L interpolates the natural logarithm linearly on successive
positive integers. All alphabets are finite. The information
subtraction is essential. A joint public protocol with no such
subtraction must be reduced to (1) before using this bound.

## Common information must pay for changing the decision

For **any** finite Markov chain $`X-U-R`$, let $`p`$ be the law of X
and let $`\theta_r(i)`$ be the probability of r at $`X=i`$. Write
$`B_{rt}=\{i:\theta_r(i)\ge t\}`$ and $`g(z)=-z\ln z`$ with $`g(0)=0`$.
Then

```math
\begin{aligned}
&I(U;X,R)\\
&\qquad\ge\sum_r\int_0^1 g(p(B_{rt}))\,dt .
\end{aligned} \quad\text{(2)}
```

For binary X this is the entropy of X times the total variation
distance between the two reply laws. It is sharp, for example
on deterministic functions. This is a lower bound on Wyner's
common information, the infimum of the left side over such
factorizations of a given joint law.

The integral itself appears in [Li and El Gamal, Proposition 1](https://arxiv.org/pdf/1701.02827#page=9)
in a lower bound for excess functional information after subtraction
of mutual information. Here we need a bound on a different cost,
for every conditional-product factorization. We give the proof
including the concavity used for approximate factorizations.

To prove it, subtract the right side from $`H(X, R)`$ and call the
difference G. On product laws G is exactly the joint entropy.
We prove G is concave on the entire simplex. Then Jensen on
the mixture of products indexed by U gives (2).

Work by columns r on positive tables and write $`z_i=p_i\theta_r(i)`$
for the column entries. For a permutation of the rows define
$`s_i`$ as the total p-mass preceding i in that order. Then

```math
\begin{aligned}
&\int_0^1 g(p(B_{rt}))\,dt\\
&\quad=\max_{\text{orders}}\sum_i\theta_r(i)
 [g(s_i+p_i)-g(s_i)].
\end{aligned}
```

Sorting by decreasing $`\theta_r`$ achieves equality by the level
sets. Swapping an adjacent inverted pair can only increase the sum
by concavity of g. Indeed the increment for adding either label
is larger when the other has yet to be added, with the difference
of the increments the same for the two labels.

The column contribution to G is therefore the minimum over orders
of

```math
\sum_i\int_0^1 z_i\left[1+\ln\frac{s_i+u p_i}{z_i}\right]du .
```

This follows by integrating $`g'`$ on each interval. For each $`u>0`$
the integrand is concave in the joint table by the perspective
of the log, since both $`z_i`$ and $`s_i+u p_i`$ are linear.
The log singularity at zero is integrable. A pointwise minimum
preserves concavity. At a zero entry use the continuous extension
of the integral. For example $`s_i+u p_i\ge u z_i`$, giving the
integral lower bound zero, and the upper bound $`z_i(1-\ln z_i)`$
tends to zero. An absent row can be placed anywhere in the sort.
This proves the assertion including ties and support zeros.

## A predictor that works on every subset

Put $`m=\lfloor(5/2)^k\rfloor`$, $`\alpha=\ln(1+1/m)`$,
$`\beta=\ln m-m\alpha`$, and

```math
\begin{aligned}
C(s)&=\beta+\alpha/s,\quad F(y)=\exp(-C(y)),\\
a&=\frac{\alpha}{1+\alpha},\quad K=F(a)/\alpha.
\end{aligned}
```

Use the following minimum predictor masses, with zero at zero.

```math
\phi(y)=
 \begin{cases}
 F(y)&y\ge a,\\
 K y/(1-y)&0\le y< a.
 \end{cases}
```

Two properties make the argument work.

**Normalization.** On any finite probability vector y, the sum of
the $`\phi(y_i)`$ is at most one. First this holds for F alone.
At a maximum on a face, unequal positive entries $`u< v`$ would have
equal derivatives, giving $`\alpha(1/u-1/v)=2\ln(v/u)`$.
Then $`F''(u)+F''(v)>0`$ since
$`(t^2+1)\ln t>t^2-1`$ for $`t=v/u>1`$ by differentiation.
This contradicts maximality along the exchange direction.
At uniform positive support size j, $`j\exp(-\beta-j\alpha)`$
is maximized at m and $`m+1`$ by successive ratios, with value one.
For a single flag this is the scalar bound in [the original crossing comparison](gain.md#how-strong-is-the-independent-comparison).

Now $`\phi`$ is convex below a and concave above it, since
$`a\ge\alpha/2`$. Moving mass between two entries strictly
between zero and a leaves at most one such entry at a maximum.
Average the remaining positive entries in $`[a,1]`$. If there
is one small entry $`t/(1+t)`$, the resulting sum for j other
entries is

```math
\begin{aligned}
&j\exp[-\beta-j\alpha(1+t)]+Kt,\\
&0\le t\le\alpha .
\end{aligned}
```

This formula as a function of t is convex. At zero and at
$`\alpha`$ it is the sum for F alone, because the special entry
is then zero or a. For this upper estimate the other entries
at the endpoints can use F even if smaller than a. Both endpoints
therefore work. A lone positive entry cannot be small.

**Subsets.** Define $`c(z)=-\ln\phi(1/z)`$ for $`z\ge1`$.
It equals $`\beta+\alpha z`$ up to $`1+1/\alpha`$, then
$`\ln(z-1)-\ln K`$. The branches join with equal derivatives.
It is increasing and concave. For $`0< s,t\le1`$,

```math
c\left(1+\frac{1-s}{st}\right)\le C(s)-\ln t . \quad\text{(3)}
```

Indeed add $`\ln t`$ to the left and differentiate in $`\ln t`$.
The derivative is $`1-(z-1)c'(z)\ge0`$. At $`t=1`$ use that c
lies below its linear tangent. This explains the choice of the
cutoff and why a predictor for the complete set by itself could
be insufficient.

## Apply the predictor to the original words

Fix V at a nonzero v. Write $`b_x=P(v|x)`$, $`W=\sum_x b_x`$
over **all** $`5^k`$ inputs. Complete the kernel arbitrarily on
unused inputs. Given the cuts r and losses e the survivor lies
in the product D of the sides opposite e. Predict it in D with
masses at least
$`\phi(b_x/\sum_{y\in D}b_y)`$, assigning any leftover mass.
Discard unused zero boxes only in the entropy calculation.
This predictor uses v, e and r, without A or U.

For a fixed occupied word also condition on v, and index its
positive orientations by i. Put $`s=\sum_i b_i/W`$. Their
conditional law is $`p_i=b_i/(Ws)`$. For **each** admissible
reply r, all these orientations lie in different boxes of its
partition. Let $`w_i`$ be the b-mass of the corresponding box
divided by W. Thus $`w_i\ge sp_i`$ and $`\sum_i w_i\le1`$.
The log charge for i is at most $`c(w_i/(sp_i))`$. For any
subset B of these orientations with mass $`t=p(B)>0`$,

```math
\begin{aligned}
&\sum_{i\in B}p_i c(w_i/(sp_i))\\
&\quad\le t\,c\left(\frac{1-s(1-t)}{st}\right)\\
&\quad\le t C(s)+g(t).
\end{aligned}
```

The first inequality uses Jensen and the mass needed by the
omitted boxes. An empty subset costs zero. Integrate on the
actual level sets $`B_{rt}`$ of the reply law conditional on
this word and v, and sum over r. The $`C(s)`$ term is counted
once. By (2) the other terms cost at most $`I(U;X, R|A=a,V=v)`$.
This controls the expected log charge even though different
orientations may induce different cuts. Cross entropy bounds
the desired conditional entropy when averaged over words.

Finally on each initial word the probability of v is $`Ws/2^k`$.
The mean of the constant term is $`\beta`$ and the mean of
$`\alpha/s`$ is at most $`\alpha\,5^k/2^k`$, since each column
of the stochastic channel sums to one. Zero-probability reports
on the word can only reduce the second term. This proves (1).
There is no assumed independent link between different possible
orientations in the physical instrument.

For one flag the bound is $`\ln6/2`$, attained with no informative
report and uniform balanced crossings. For two it is
$`(3\ln6+\ln7)/4`$, strictly below $`5\ln3/3`$ for the two flags.
At three it is $`(3\ln15+20\ln2)/8`$, which is above the
required threshold. The issue at three is a limit of this
upper test. Equality at larger group sizes is not asserted.

[Check the level sets and predictors](../checks/levels.py) · [Reproduction guide](../checks/README.md#how-much-to-decode)
