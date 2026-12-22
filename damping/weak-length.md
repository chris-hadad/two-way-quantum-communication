# Three is the optimal length for a single weak report

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

Here one bounds the **maximum** deviation on every survivor
word. Under a [uniform RMS diameter bound](how-many.md), the
optimal alphabet at second order instead grows with the length
and the [order of limits](report-limits.md#a-hard-subexponential-cap)
matters.

Use the [ordered five-site protocol](counted.md).
Let $`B=\ln6/2`$ and

```math
\Gamma=\frac{(9\ln(3/2)-1)^2}{7}-1=.0025980456\ldots .
```

Alice may choose **any** prior on the whole pair word, including
correlations and zeros. Bob makes a single report on the full
survivor word, with probabilities

```math
\begin{gathered}
 b_s(x)=r_s(1+g_s(x)),\\
 \sum_s r_s=1,\quad r_s>0,\\
 \sum_s r_s g_s(x)=0,\quad |g_s(x)|\le t.
 \end{gathered}
```

These positive reference weights can be the actual outcome
probabilities. They can also just specify the comparison with
a constant channel. The same answer holds if we require the
actual probabilities. At null inputs complete the columns by
the reference probabilities if necessary. Alice uses the whole
pair word and outcome to make any joint separating reply.

As $`t`$ tends to zero through positive values,

```math
\boxed{\displaystyle
 \sup_{n\ge1,\ p,\ b,\ {\mathrm{reply}}}\frac{Y}{n}
 =B+\frac{\Gamma}{54}t^2+O(t^3) .}
```

All units are nats. For all sufficiently small positive t,
**only $`n=3`$** can give this supremum. In fact each other
length gives at most $`B+\Gamma t^2/62+O(t^3)`$ with an
absolute uniform remainder. The [construction](latin.md)
works with equiprobable binary outcomes. This is a local
result at omission with a single bound on the whole likelihood.
It supplies no numerical cutoff for when three becomes optimal.
A vector of repeated signs, each separately this weak, need
not satisfy the bound on its joint likelihood.

The two issues are different. We must compare the quadratic
coefficients at *all* lengths. We must also rule out a growing
length that invalidates the expansion. We give the two arguments
separately. The [rational and stress checks](../checks/length_test.py)
include the finite spectrum, the conditional divergence
comparison under strongly tilted inputs, and the binomial
counts through 256. The proof below treats all lengths.

## Why four or more lose at second order

Use the [fixed-cut spectrum](response.md#the-two-spectra) for
a direction of magnitude at most one. First take a tuple of
two-versus-three cuts. Under the uniform crossing law let S
be the **set of large-side positions** on the survivor word
on this page. It is a set of independent fair choices.
Conditionally on S, decompose the function into orthogonal
products of constants and centered functions on the indicated
sides. For each triple $`J\subset S`$, denote its component with
centered factors on exactly J by $`v_J(S)`$. It is a function
just of the letters on J. Its norm uses their uniform product
law. By orthogonality
$`\sum_{J\subset S,\ |J|=3}\|v_J(S)\|^2\le1`$.

Write $`𝔼_J`$ for conditioning on $`J\subset S`$. For each
triple the part of $`v_J`$ constant in the other side bits has
eigenvalue $`\Gamma`$ for twice the quadratic coefficient. Every
remaining part has a side sign and a contrast, hence eigenvalue
$`-1`$. The other components are nonpositive. This gives

```math
2Q_c\le\frac18\sum_{|J|=3}
 \big[(1+\Gamma)\|𝔼_J v_J\|^2-𝔼_J\|v_J\|^2\big].
```

Choose k, and put $`p_*=\Pr(|S|\ge k)`$,
$`q_*=\Pr(|S|\ge k\mid J\subset S)`$ and
$`w=\Gamma/((1+\Gamma)q_*-\Gamma)`$.
The denominator will be positive. Conditionally on the
triple, the reciprocal of $`1+w\mathbf1_{\{|S|\ge k\}}`$
has mean $`1/(1+\Gamma)`$. Weighted Cauchy thus bounds the
bracket by $`w𝔼_J[\mathbf1_{\{|S|\ge k\}}\|v_J\|^2]`$.
On summing and using the pointwise norm bound we obtain
$`2Q_c\le w p_*`$.

For $`n=4,5`$ take $`k=n`$. Then $`q_*\ge1/4`$ and
$`n q_*/p_*\ge32`$. At $`n\ge6`$ take
$`k=\lceil n/2\rceil+3`$. The binomial tail
$`\Pr({\mathrm{Bin}}(n-3,1/2)\ge\lceil n/2\rceil)`$ is at least
$`1/16`$. Indeed this holds at six and seven, and adding two
positions cannot decrease it. Writing the old threshold as j,
the increment is one quarter the probability at $`j-1`$ minus
one quarter that at j. Also, counting the triples on the event,

```math
\begin{gathered}
 \frac{n q_*}{p_*}
 \ge\frac{8k(k-1)(k-2)}{(n-1)(n-2)}
 \\
 \ge n+15+\frac{87n+18}{(n-1)(n-2)}>33 .
 \end{gathered}
```

The last inequality uses $`n+87/n>18`$. Since $`\Gamma<.003`$,
we have $`32(1-3\Gamma)>31`$ and $`33(1-15\Gamma)>31`$.
Thus $`2Q_c/n\le\Gamma/31`$ at all lengths at least four.
Lengths one and two have no positive component. At three
the [cube argument](latin.md) gives $`\Gamma/27`$ for the
maximum of $`2Q_c/n`$.

## Keeping the error uniform before dividing by length

We prove the stronger statement that for **one normalized
column** $`1+g`$, after subtracting the linear price, the
optimal excess on a cut is at most $`Q_c(g)+O(t^3)`$ with an
absolute constant. Use the uniform crossing law $`\mu`$ of
that tuple, initially allowing even singleton parts. The
input and output measures in all norms below are the
corresponding marginals of this law. Denote the loss word
by E and conditional expectation given it by a bar.

For survivor side size d use $`b+a d`$ with
$`a=\ln(3/2), b=\ln(8/9)`$. It equals $`\ln d`$ at 2 and 3 and
strictly exceeds it at 1 and 4. Let $`\ell`$ sum these affine
costs. Given the unordered pairs, their fair orientation mean
is always $`n B`$. Replacing log box size by $`\ell`$ gives error
in the upper direction. We can still subtract a slack of
$`(1-t)a/2`$ per singleton axis, by averaging the two
nonnegative differences at d equal to 1 and 4.

An arbitrary unit allocation of pairs on that cut has
density f relative to $`\mu`$ on pair words. Define

```math
\begin{gathered}
 𝒥(u)=𝔼[u\ln u-\bar u\ln\bar u],\\
 G(A)=𝔼[g(X)\ell\mid A]-L_1(A),
 \end{gathered}
```

where $`L_1`$ is the [cut-independent price](response.md#forecasts-at-a-single-cut-tuple).
Terms at zero are by continuity. Given the loss the base
survivor is uniform in its box. Hence the actual yield on
this allocation, with the common $`nB+L_1`$ subtracted in
the allocation average, is bounded by

```math
\langle f,G\rangle_\mu-𝒥(f(1+g))
```

minus the indicated singleton slack. There is no
normalization by a sign probability at a particular cut.

### A moment bound for the linear score

On one axis let U average the two endpoint values of a
function. If the endpoints are $`y,z`$ on sides of sizes
$`d,e`$, let

```math
D h=\frac a2[d(h(y)-\bar h_d)+e(h(z)-\bar h_e)],
```

where the two bars here mean uniform means on those
sides. Thus $`𝔼 D h=0`$. By expanding the affine
cost, G is the derivative at zero of
$`\bigotimes_i(U_i+\zeta D_i)g`$.

We claim the one-axis operator is a contraction in complex
$`L^p`$ for integers $`p\ge2`$ when $`|\zeta|\le1/(20000p)`$.
Normalize $`\|h\|_\infty=1`$ and let u be the diameter of the
five values in the complex plane. The Jensen gap
$`𝔼|h|^p-𝔼|Uh|^p`$ is at least
$`\min(1,p u^2)/1536`$. To see this, if some
$`|h|^{p/2}< 1/2`$, some crossing edge has a difference of
at least $`1/4`$ in these powers, since the crossing graph
has diameter two. Convexity of the power $`p/2`$ and then
the square give a gap of at least $`1/64`$ there. Otherwise
all $`|h|^p\ge1/4`$. Some crossing distance is at least $`u/2`$.
Writing m for the mean squared modulus on that edge,
the gap is at least

```math
\begin{gathered}
 m^{p/2}-(m-u^2/16)^{p/2}
 \\
 \ge(1-e^{-p u^2/32})/4\\
 \ge\min(1,p u^2)/256 .
 \end{gathered}
```

Divide by at most six edges.

We have $`|Dh|\le2u`$. On the disk of radius
$`1+4/(20000p)`$ the gradient and Hessian norms of the
pth power of the modulus are at most $`2p,2p^2`$.
Thus the change costs at most $`4u/20000`$ when $`u\ge1/p`$,
where $`\min(1,p u^2)\ge u/2`$. For smaller u subtract
the gradient at any fixed letter before averaging,
using the zero mean of Dh. The distance to that
letter throughout the step is at most $`2u`$.
The change is at most $`8p u^2/20000`$. Both fit the gap.

Apply the contraction one coordinate at a time with
the other arguments fixed. The complex polynomial in
$`\zeta`$ is consequently bounded in the product
$`L^p`$ norm by t on this disk of parameters. The
integral formula for its derivative gives

```math
\|G\|_p\le 20000p\,t .
```

In particular $`𝔼 e^{20|G|}`$ is bounded by an
absolute constant for all sufficiently small t. Expand
the exponential and use $`p!\ge(p/e)^p`$. Both the moment
estimate and the exponential bound are independent of n.

### Truncation and conditional log loss

Take P as in [the price derivation](response.md), now
allowing either side size. Its norm on centered functions
in $`L^2`$ is at most $`1/2`$ because every nonconstant product
has at least one nonconstant endpoint factor. Let

```math
v=G+𝔼[\bar g-g\mid A],\qquad k=(I-P)^{-1}v .
```

Then $`\|k\|_8=O(t)`$ uniformly. Indeed v is centered, with
$`L^2`$ and $`L^{16}`$ norms $`O(t)`$. For $`P^j v`$ interpolate
these norms with exponents $`1/7,6/7`$, using conditional
averaging for the latter and $`2^{-j}`$ decay for the
former. Sum the resulting geometric bound.

Clip k to $`[-1/4,1/4]`$ and subtract the mean, obtaining d
on pair words. Thus $`\|d\|_\infty\le1/2`$,
$`\|d\|_8=O(t)`$ and $`\|d-k\|_4=O(t^2)`$ by
$`|k-\mathop{\mathrm{clip}}\nolimits (k)|\le4|k|^2`$. Put
$`y=(1+d)(1+g)`$ and $`w_*=\mu(1+d)`$. Take $`t\le1/4`$.
Predict the survivor proportionally to y. After removing
the affine terms, its price on a pair word is

```math
\psi=G+𝔼[(1+g)\ln(\bar y/y)\mid A].
```

The residual after its linear part has $`L^4`$ norm $`O(t^2)`$.
Indeed $`3/8\le y\le15/8`$,
$`\|y-1\|_8=O(t)`$ and $`\ln y-(y-1)`$ is bounded by an
absolute constant times $`(y-1)^2`$. This works for $`\bar y`$
as well. The linear part is $`(I-P)(k-d)`$, also $`O(t^2)`$
in $`L^4`$. In addition $`|\psi|\le|G|+3`$.

For any allocation w, the log-loss excess of this predictor
is at least $`\frac1{10}D(w\Vert w_*)`$ by
[the entropy comparison](response.md#a-finite-bound-with-arbitrary-replies).
It applies unchanged to singleton parts since the loss
still selects one independent fair endpoint on each axis.
The direct lower factor is $`(3/8)/(2\cdot3/2)=1/8`$.
Exponential tilting then bounds the optimized expression by

```math
\begin{gathered}
 \frac1{10}\ln𝔼_{w_*}e^{10\psi}
 \\
 \le𝔼_{w_*}\psi+5𝔼_{w_*}\psi^2 e^{10|\psi|}
 \\
 =𝔼_{w_*}\psi+O(t^4).
 \end{gathered}
```

Use Cauchy with the fourth moment and the exponential bound.

Finally

```math
\begin{gathered}
 𝔼_{w_*}\psi=\langle d,G\rangle_\mu-𝒥(y)
 \\
 =\langle d,G\rangle_\mu-\frac12𝔼\mathop{\mathrm{Var}}\nolimits (g+d\mid E)
       +O(t^3).
 \end{gathered}
```

The scalar entropy remainder on $`[3/8,15/8]`$ is bounded by
a constant times $`|y-1|^3`$, and $`\|gd\|_2=O(t^2)`$.
Completing the square gives (1) of [the response calculation](response.md)
minus $`\langle d-k,(I-P)(d-k)\rangle_\mu/2`$, up to the
uniform cubic remainder. This proves the desired bound.
Singleton tuples cost fixed slack on top of an $`O(t^2)`$
bound, so they cannot improve the upper comparison at
sufficiently small t.

Average with the allocation masses on each column, then
the reference weights $`r_s`$. The linear term cancels
pointwise on the common prepared pair law. Every bound
above is uniform in the number of columns and in that
law. The separation $`\Gamma/54-\Gamma/62>0`$ now applies
even if the length is chosen after seeing t. The
[three-axis lower construction](latin.md) completes
the assertion.
