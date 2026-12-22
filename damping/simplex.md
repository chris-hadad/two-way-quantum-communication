# How three-site contrasts determine the best alphabet

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#how-many-answers)

At eight saved flags there are 390,625 possible survivor words.
For each first answer divide its likelihood by its uniform mean
over those words. The **diameter** is the largest RMS difference
between two of these normalized likelihoods, using all the words
with equal weight. A rare label gets the same distance test as
a frequent one. A bound on this distance is a restriction on
the permitted measurements. Only the first measurement is constrained in this way.

Let $`F_{n,m}(t)`$ be the best yield in nats in the
[ordered experiment](counted.md) at diameter at most
t and at most m answers. Optimize **all** first likelihoods in
this class, the whole preparation and both shapes of separating
reply. For $`n\ge3`$ write

```math
d=8\binom n3,\qquad k=\min(m,d+1),\qquad
 \Gamma=(9\ln(3/2)-1)^2/7-1 .
```

Take a uniformly random set S of positions containing a specified
triple J. Put $`\omega(S)=(6/5)^{|S|}(4/5)^{n-|S|}`$. Define
$`\alpha_n>0`$ by

```math
(1+\Gamma)𝔼\frac1{1+\alpha_n\omega}=1. \quad\text{(1)}
```

The left side is continuous strictly decreasing from $`1+\Gamma`$
to zero. Only $`n-2`$ different weights are needed.

**Theorem.** For $`C_n=8\cdot7^n`$ and $`0 < t C_n\le1/200`$,

```math
\left| F_{n,m}(t)-\frac n2\ln6
         -\frac{\alpha_n}{4}(1-1/k)t^2 \right|
       \le 50 C_n^3 t^3 . \quad\text{(2)}
```

The constants work for any finite list, including one depending
on t. With one outcome or zero width the gain is exactly zero.
At lengths one and two the quadratic coefficient is zero.
At one the [single-site proof](gain.md#how-strong-is-the-independent-comparison)
already gives the silent optimum at every strength. At two the
[interpolation bound](one-bit.md#lengths-1-and-2-and-a-support-budget-at-all-lengths)
excludes a leading tie at every strength but by itself allows
a gain over silence.

Consequently **every step from one to 449 answers improves the
fully reoptimized yield** at eight for sufficiently small positive
diameter bound. The [finite check](../checks/reports/simplex.py) permits
$`0 < t\le10^{-34}`$ simultaneously for all those strict comparisons.
This tiny sufficient interval is a proof margin. It conveys no
practical range of optimality. At and beyond 449 the *quadratic
coefficient* stops growing. Higher orders could distinguish larger
lists. At eight the quadratic coefficient in ebits per bank is about
.00027128844 at two and .00054136846 at 449. Gains are multiplied
by $`t^2`$. Neither comes near the gap from silence to three rails.

The stopping numbers at three through eight flags are
9, 33, 81, 161, 281 and 449. Thus no fixed alphabet suffices
for this optimization at every length and all positive diameter
bounds. The result concerns a neighborhood of an uninformative
first measurement in a particular metric. It implies no such
separation at unrestricted strength.

## Why the remaining positions matter

Use the [common-cut formula](one-preparation.md) and its notation.
The letter u denotes the uniform distribution on survivor words.
Fix a balanced tuple c. Under its uniform crossing law the
set of **large-side survivors** is a fair subset. Under u,
each position joins it with probability $`3/5`$, so the density
of u relative to the cut law is $`\omega`$. Conditional on
the side set the sites are uniform and independent on their
respective sides in both laws.

For each side set, decompose a direction g into products of
constants and centered functions on the indicated sides.
Group them by their set of centered positions and by which
sides those contrasts occupy. The groups are orthogonal for
**both** measures. They also separate in the quadratic form
$`Q_c`$. On the other coordinates expand a group's dependence
on sides into products of fair signs. By [the spectrum](one-preparation.md#what-the-form-measures)
only triples J of large contrasts can help. Each such group
has, for $`S\supset J`$, a vector $`v(S)`$ in a space of
dimension $`2^3=8`$, using the uniform RMS norm on the three
large sides. Its contributions to $`2Q_c`$ and to
$`\Vert g\Vert_u^2`$ are respectively

```math
\tfrac18 \left((1+\Gamma)\Vert 𝔼 v\Vert^2
                              -𝔼\Vert v\Vert^2\right),
 \qquad \tfrac18 𝔼\,\omega\Vert v\Vert^2 ,
```

with the expectations in (1). The part independent of the
other side bits gets eigenvalue $`\Gamma`$. Every remaining
term contains both a sign and a contrast, with eigenvalue −1.

By weighted Cauchy and (1) the ratio of the two contributions
is at most $`\alpha_n`$. Equality holds exactly for

```math
v(S)=\frac{z_J}{1+\alpha_n\omega(S)}
```

with any one fixed vector $`z_J`$. This is an eigenspace in
the uniform RMS norm, by polarization of the sharp quadratic
inequality. The orthogonal complement within the group has
no positive direction. Indeed the quadratic form is
nonpositive on the kernel of $`v\mapsto𝔼 v`$, a
subspace of codimension eight. An additional positive
orthogonal eigenvector would give a positive space of
dimension nine. With $`\Pi_c`$ the u-orthogonal projection
onto the sum of the equality spaces, this proves

```math
2 Q_c(g)\le\alpha_n\Vert \Pi_c g\Vert_u^2 . \quad\text{(3)}
```

That sum has dimension d. All its elements have uniform mean
zero. When $`n>3`$, simply using a triple and ignoring the
other flags misses the optimum in this norm.

In fact the root strictly increases with n. Adding one position
multiplies $`\omega`$ by an independent fair choice of $`4/5,6/5`$.
Use strict convexity of $`x\mapsto1/(1+\alpha x)`$.
Moreover $`\ln\alpha_n/n\to\tfrac12 \ln(25/24)`$. The log
weight divided by n tends in probability to the negative of
this number by the law of large numbers. Test (1) with
exponential rates just below and above it. The bounded
reciprocal then has expectation tending to one and zero
respectively. This is a statement about coefficients after
taking the small-width limit at fixed length.

## A simplex of answers

For fixed c consider the centered random vector
$`Z=\Pi_c g_i`$ with probabilities $`p_i`$. It has diameter
at most one and lies in dimension at most $`k-1`$.
The variance bound for a set of given diameter is classical.
See [Lim and McCann](https://arxiv.org/abs/2001.11851v1).
Here is a short proof for the finite distributions we need.
For an independent copy $`Z'`$ let $`v=𝔼\Vert Z\Vert^2`$
and let C be the covariance. When $`k>1`$,

```math
2v=𝔼\Vert Z-Z'\Vert^2\ \ge\ 𝔼\Vert Z-Z'\Vert^4
 =2𝔼\Vert Z\Vert^4+2v^2+4\mathop{\mathrm{tr}}\nolimits (C^2)
 \ \ge\ 4v^2(1+1/(k-1)).
```

Thus $`v\le(1-1/k)/2`$, also true at one. Equality for positive
v requires that distinct support points are distance one apart
and all norms are equal. They form a regular simplex. Their
masses after grouping equal points must all be equal, since
the expected squared distance from any support point to Z
equals $`2v`$. At $`m=k`$ unequal reference probabilities
strictly reduce the optimum coefficient.

Now use (3) for the **same c at every i**, then
[formula (1)](one-preparation.md). This proves the upper bound.
For the reverse, take any balanced c and isometrically embed
the centered vertices

```math
g_i=(e_i-\mathbf{1}/k)/\sqrt2,\qquad p_i=1/k
```

in its d-dimensional equality space. Here $`e_i`$ are the
standard basis vectors in $`k`$ dimensions and their centered
versions span only $`k-1`$. The functions have mean zero,
the pointwise weighted sum vanishes, and the normalized
likelihoods have diameter t for $`k>1`$. Nonnegativity follows
from the finite bound on $`\Vert g_i\Vert_\infty`$. Use (4) of the
[common preparation](one-preparation.md#a-common-preparation-that-reaches-the-price).
Every ingredient is explicit. For example, on each large
three-set in ascending order take the contrasts
$`\sqrt{3/2}(1,-1,0)`$ and $`(1,1,-2)/\sqrt2`$.
Multiply the three-site products by the factor in the
equality condition on $`S\supset J`$, set them to zero
elsewhere and normalize in u. An isometry sends the successive
orthonormal vectors $`(\sum_{i=1}^j e_i-j e_{j+1})/\sqrt{j(j+1)}`$
to any $`k-1`$ such functions. This proves (2).

The [branch calculation](../checks/reports/physical.py) gives
a useful sign check. On eight flags with three answers, the
constructed gain divided by $`t^2`$, in bits, is about .00036171789
at $`t=10^{-12}`$. At $`t=10^{-4}`$ the same prescription
**loses** to silence. This numerical example evaluates a particular
table. The theorem's strict comparison with all shorter choices
uses its own, much smaller interval.

## Exact support at arbitrary strength

There is a different and much larger finite cap. Keep a physical
prior and the reply given each first answer. Rescale complete
columns by nonnegative numbers, requiring the $`5^n`$ row sums
to stay one. The yield is linear in those numbers because each
retained posterior is unchanged. The feasible set is bounded
after removing identically zero columns. At an optimal extreme
point at most $`5^n`$ columns remain, by linear dependence.
Recompute p after scaling. Each normalized likelihood is
unchanged where retained, so diameter cannot increase. This
does not show that 449 answers suffice at positive width.
