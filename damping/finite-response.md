# Error and attainability in the response formula

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

The [balanced response bound](response.md) uses the following
finite norm estimates on three flags. This chapter also
checks when the local optimizing allocations are really
available and why a rare word matters for the norm in
the statement.

## Matrix bounds

Fix a balanced cut tuple with crossing law $`\mu`$. Use $`k,L_1,L_2`$
from the general calculation at direction $`g`$. The following
bounds are certified by [the norm calculation](../checks/weak_radius.py) with rational endpoints
for $`a`$ established in [the logarithm check](../checks/weak_checks.py).

| Quantity | Direct | With blocks |
|---|---:|---:|
| $`\Vert g\Vert_{2,\mu}/r`$ | 1.4 | 1.4 |
| $`\Vert k\Vert_\infty/t`$ | 4 | 3.55 |
| $`\Vert k\Vert_{2,\mu}/r`$ | 1.6 | .85 |
| $`\Vert L_2\Vert_\infty/r^2`$ | 35 | 15.2 |

The first bound uses the maximum survivor density $`(5/4)^3`$.
For the next two, $`k`$ is the sum over nonempty endpoint patterns
of tensor products of the three maps $`W_0,W_2,W_3`$, multiplied
by $`(a\sum d_i-1)/(1-2^{-m})`$ for $`m`$ nonzero endpoints. Evaluate
one row by taking the cut $`01`$ and endpoints $`0,2`$ on each axis.
All rows are relabelings. Its absolute row sum is convex in $`a`$
and is below $`3.542`$ at the two enclosing endpoints. For the
second moment, the three one-axis maps have mutually orthogonal
input subspaces, namely the span of the density of the survivor
law and the two centered part subspaces. Their outputs belong
to mutually orthogonal subspaces as well. The squared operator
norms are $`25/24,5/8,5/12`$ by direct averaging. Consequently the
squared norm for the sum is the maximum single-pattern product
including its squared multiplier, less than $`.719`$.

For $`L_2`$, write the five local quadratic forms as $`H,L,V_0,V_2,V_3`$
for squared loss prediction, survivor second moment and squared
outputs of the three endpoint maps. If $`s,l`$ are column vectors
of the two uniform side laws and $`z=(s+l)/2`$, the matrices are

```math
\begin{gathered}
 H=(ss^\top+ll^\top)/2,\\
 L=\mathop{\mathrm{diag}}\nolimits z,\quad V_0=zz^\top,
 \\
 V_2=(\mathop{\mathrm{diag}}\nolimits s-ss^\top)/4,\\
 V_3=(\mathop{\mathrm{diag}}\nolimits l-ll^\top)/4.
 \end{gathered}
```

The quadratic form for $`2Q_c`$ is $`H^{\otimes3}-L^{\otimes3}`$
plus the endpoint tensor sum with multiplier
$`(a\sum d_i-1)^2/(1-2^{-m})`$, using the appropriate cut on each
axis. Apply the row of $`T^{-1}`$ for word $`01`$ to each local matrix
before tensoring. This gives the word price at $`(01,01,01)`$.
All other words follow by relabeling. Multiply by $`125/2`$ to
use uniform RMS on survivors and the coefficient $`Q`$.

The squared Frobenius norm is below $`1200.011`$ by tensor Gram
products with interval bounds on the multipliers. For improvement,
the five transformed local matrices are invariant under permutations
within $`01`$ and $`234`$. Each preserves the space of functions constant
on each part and acts scalarly on the two orthogonal within-part
contrast spaces. Tensor these three choices. The largest block has
dimension eight. Its bound and those for every other block are
obtained by summing interval upper bounds on squared entries in
an orthonormal basis. One contrast suffices on $`234`$ by scalar
action. The largest squared block Frobenius bound is below $`228.17`$.

## Residual at the tilted crossing allocation

Let $`w_*=\mu(1+k)`$ on words. Set $`h=g+k`$, $`z=h+gk`$ on orientations.
The conditional forecast from $`w_*`$ is proportional to $`1+z`$ in each
box. Its price minus $`3B+L_1+L_2`$ is $`\psi`$. Write
$`L(x)=\ln(1+x)-x`$. Linear cancellation gives

```math
\begin{gathered}
 \psi=𝔼[g(\bar z-z)+\overline{gk}-gk+
        \\
 (1+g)\{L(\bar z)-L(z)\}\mid A]-L_2.
 \end{gathered}
```

Use the two columns of parameters below, each independently.

| Quantity | Direct | With blocks |
|---|---:|---:|
| Allowed $`t`$ | .001 | .004 |
| $`S`$ bounding $`\Vert z\Vert_\infty/t`$ | 5.01 | 4.57 |
| $`Z`$ bounding $`\Vert z\Vert_{2,\mu}/r`$ | 3.002 | 2.254 |
| $`H`$ bounding $`\Vert h\Vert_{2,\mu}/r`$ | 3 | 2.25 |
| $`A`$ bounding $`\Vert \psi\Vert_\infty/t^2`$ | 80 | 43 |
| $`F`$ bounding $`\Vert \psi\Vert_{2,\mu}/(tr)`$ | 60 | 29 |
| $`M`$ bounding $`𝔼_{w_*}\psi/(tr^2)`$ | 84 | 26.5 |
| Entropy factor $`\lambda`$ | .49 | .48 |
| Exponential cost $`N`$ | 3800 | 891 |

Denote the bounds for $`\|k\|_\infty/t,\|k\|_{2,\mu}/r, \|L_2\|_\infty/r^2`$ by $`K,J,D`$. Put $`\ell=S/(2(1-St))`$.
The logarithm remainders are both nonpositive and
$`|L(x)|\le\ell t|x|`$ on this interval. For the sup norm their
difference costs only one maximum. For RMS use the triangle
inequality on them, and use that subtracting a conditional mean
contracts RMS for the other differences. Sufficient bounds are

```math
\begin{gathered}
 A\ge 2S+2K+(1+t)\ell S+D,\\
 F\ge Z+J+2(1+t)\ell Z+D.
 \end{gathered}
```

Let $`𝒥(z)`$ be the mean of
$`(1+z)\ln(1+z)-(1+\bar z)\ln(1+\bar z)`$. Integrating the original
price under $`w_*`$ gives

```math
𝔼_{w_*}\psi
 =\frac12𝔼_\mu\mathop{\mathrm{Var}}\nolimits (h\mid E)
   -𝒥(z)-𝔼_\mu[kL_2].
```

Indeed $`𝔼_\mu[k(g\ln W-L_1)]`$ equals
$`𝔼_\mu[kv+k(g-\bar g)]`$ and $`𝔼_\mu L_2=Q_c`$.
Subtracting $`Q_c`$ gives the displayed variance. Curvature of
$`x\ln x`$ bounds $`𝒥`$ below by the conditional variance
of $`z`$ averaged and divided by $`2(1+St)`$. Expand that variance
at $`h`$ and use $`\|gk\|_{2,\mu}\le Jtr`$ on the cross term.
Since $`r\le t`$, it suffices to have
$`M\ge SH^2/2+HJ+JD`$.

## Why arbitrary replies cannot remove the loss

For any normalized word allocation $`w`$ on this cut let $`u=w/w_*`$.
The excess of forecast cost over true conditional entropy is

```math
\inf_{q(E)>0}𝔼_\mu[(1+z)
       \{u\ln(u/q(E))-u+q(E)\}].
```

This follows by minimizing separately over each box. The nonnegative
integrand inside braces permits replacing $`1+z`$ by $`1-St`$. With
unit weight the infimum is the conditional entropy functional of
$`u`$ given the loss, at least half its unconditional entropy functional
$`\mathop{\mathrm{Ent}}\nolimits _\mu(u)=𝔼_\mu u\ln(u/𝔼_\mu u)`$.
Indeed a loss retains one independent uniform endpoint per axis,
with the retained index pattern known and chosen independently.
For the probability law proportional to $`\mu u`$, the relative
entropy of a retained marginal against its product reference is at
most the sum of the full chain-rule terms for the retained indices.
Conditioning each term on all previous coordinates can only increase
it, by convexity. Each index is retained with probability one half.
Subtract the resulting bound from the full entropy functional.

Another application of the infimum formula with constant $`q`$
gives $`\mathop{\mathrm{Ent}}\nolimits _\mu(u)\ge D(w\|w_*)/(1+Kt)`$.
Thus the excess is at least $`\lambda D(w\|w_*)`$ whenever
$`\lambda\le(1-St)/(2(1+Kt))`$. The residual after optimizing $`w`$
is at most

```math
\begin{gathered}
 \lambda\ln𝔼_{w_*}e^{\psi/\lambda}
 \\
 \le 𝔼_{w_*}\psi+
 \frac{(1+Kt)F^2 t^2r^2}{2\lambda(1-At^2/\lambda)}
 \\
 \le (Mt+Nt^2)r^2.
 \end{gathered}
```

Here the scalar exponential remainder is bounded by its power
series and $`\ln(1+x)\le x`$. For singleton tuples the uniform-box
forecast suffices since $`12t+Dt^2<\ln(3/2)/2`$. Sum the normalized
allocation inequalities with their original masses and then the
Bob outcomes. The linear terms cancel. The common quadratic
price contributes at most $`-.132r^2`$ per outcome, giving both
claims. The [norm checker](../checks/weak_radius.py) verifies these bounds.

## Analytic optimizers

For clarity, these are ordinary derivatives of the optimal value.
Replace $`tk+t^2j`$ by free centered functions $`u_c`$ and ask that
all orientation prices equal a common word function $`L`$, using
the average price in the early order. At $`t=0,u=0,L=nB`$ the
derivative of the equations in $`(u,L)`$ is
$`-(I-P)u_c-L|_c`$. This square map is invertible. Averaging each
row determines $`L`$ through $`T`$, then each centered $`u_c`$ is
uniquely determined. The real analytic implicit function theorem
therefore supplies exact common prices and tilted laws. The
singleton slack and the perturbed mass solve persist locally.
Equality of the physical forecast makes the optimum analytic.
The symmetric optimal value is even, so the remainder there
starts at degree four. The positive-mass witness radius need
not be uniform as the masses approach the boundary.

## Adverse extensions and physical checks

**Without balanced inclusion.** On three axes take the same
design assigning probability $`1-10^{-5}`$ to the cut $`01`$ and
mixing in a uniform component of weight $`10^{-5}`$. Use
$`g=(0,0,1,-1,0)^{\otimes3}`$ with site numbering beginning at zero.
This direction is centered also under the prepared survivor law.
At the tuple of three cuts $`01`$ only the all-large residual
survives. Its coefficient is
$`((9a-1)^2/7-1)/54>0`$. Other tuples have $`Q_c\ge-1/2`$ since
$`|g|\le1`$. The positive mixture therefore gives $`Q>.000033`$ by
a union bound. The tilted physical witness applies unchanged.
Uniform inclusion was essential to the negative conclusion.

**Without fixing length.** Even the uniform positive design has
no dimension-free quadratic loss constant on any fixed $`L^2`$
neighborhood for general reports. Let $`W`$ be a single survivor
word, $`p_0=5^{-n}`$ its probability and $`r=p_0^{1/4}`$. Announce
one surely on $`W`$ and with probability $`(r-p_0)/(1-p_0)`$ otherwise.
For $`h=(1_W-p_0)/(1-p_0)`$ the two deviations are $`(1-r)h/r`$
and $`-h`$. Both $`L^2`$ norms tend to zero. Their weighted squared
norm is $`D=(1-r)p_0/[r(1-p_0)]`$. Keep the original cut allocation
independent of the report. The loss is

```math
I(X;S\mid E,R)\le I(X;S)
 \le p_0\ln(1/r)+p_0D=o(D).
```

The first inequality uses conditional independence given $`X`$.
The second bounds the divergence on the complement of $`W`$ by
its chi-square divergence. This rules out a uniform cubic error
in those norms as well. It leaves open a common sup-norm radius
and does not demonstrate a gain at small $`L^2`$ distance.

**Checks.** See [the separate calculation](../checks/weak_checks.py). The vertex and adverse sign bounds
use exact rationals. For the physical checks the script uses 48-digit
decimal arithmetic, two distinct positive balanced designs, and
all orientations at one and two flags, including a direction mixing
degrees one and two. At $`t=10^{-6}`$ it solves the tilted allocations
with the linear $`k`$ alone and checks both marginal conservation and
positivity. Direct entropy differences divided by $`t^2`$ agree to
better than $`10^{-8}`$ with the independently assembled quadratic
forms. The one-flag early and late values are approximately
$`-.575694444444`$ and $`-.551021595172`$. For two flags they are
$`-2.215624035494`$ and $`-1.884350132163`$. Those directions were
left unnormalized. Numerical agreement is a consistency check.
