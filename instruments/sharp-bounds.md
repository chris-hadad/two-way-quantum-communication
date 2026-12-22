# How far the qubit rank test can be from simulation

[Research home](../README.md) · [Qubit instruments](README.md) · [Checks](../checks/README.md#qubit-instruments)

Suppose an instrument T passes the [rank-vector conditions](shared-choice.md#what-the-rank-conditions-allow).
How close is it to an instrument we can actually simulate?
The answer depends on what noise is allowed. Write
$`c=\sqrt{2/3}`$ and let P denote the simulable set in
[the input-qubit model](shared-choice.md#the-simulation-model).

| Test | Guarantee for every T passing the rank conditions |
| --- | ---: |
| Depolarize the input, retaining a fraction v of its Bloch vector | $`v=c`$ suffices |
| Mix with some other instrument, retaining fraction v of T | $`v=(1+c)/2`$ suffices |
| Require the added instrument itself to be simulable | $`v=2c/(1+c)`$ suffices |
| Approximate the whole output channel by one in P | Diamond norm error at most $`1-c`$ |

These constants are **sharp** for every finite output dimension
and every finite number of labels, both at least two. The
[two-label example](shared-choice.md#the-two-bit-test) at full
strength attains all four. Add zero labels or embed the two
output states if needed. A single label allows any channel.
For one-dimensional output a two-label piece of the rank
decomposition is just a binary measurement, also simulable.

We [characterize all instruments attaining these bounds](equality.md).
The question concerns the error of this specific necessary
test. It does not optimize over all qubit instruments.

## From effects to maps

In a normalized two-label piece of the rank decomposition,
refine both separable Choi matrices into finite sums of
product states. Using the qubit Choi convention, a term of
trace w and reference state $`\tau`$ is a preparation with
input effect $`2w\tau^T`$. The refined effects form a single
measurement, since the sum of the two reference marginals
is $`I/2`$. Write them as

```math
 E_i=p_i I+x_i\cdot\sigma,\qquad
 \sum_i p_i=1,\quad\sum_i x_i=0,\quad\|x_i\|\le p_i .
```

The instrument measures these effects and, at i, prepares
a specified output state with a specified classical label.
Each of the two labels gets total effect of trace one.
The fine measurement need not be projective.

For $`-1\le t\le1`$, replace $`x_i`$ by $`t x_i`$ and keep
the same outputs. This preserves positivity and completeness.
Do this for every two-label piece. **Leave the deterministic
channels alone.** Call the resulting instrument $`T[t]`$.
It is affine in t and $`T[1]=T`$.

The [qubit measurement theorem of Hirsch and coauthors](https://arxiv.org/pdf/1609.06114v4#page=6)
gives projective simulation of the refined effects at c.
The threshold at equality follows also by compactness.
Below is a direct finite proof, useful for the equality cases.
Apply the theorem also to the antipodal effects at minus one.
Thus $`T[c],T[-c]\in P`$. After simulating a fine outcome
one simply prepares its specified state and reports its label.
Classical remapping coins can be sampled at the start.
No physical reversal of a qubit has been assumed.

## Four consequences

Input depolarization means composition with
$`D_v(X)=vX+(1-v)\mathop{\mathrm{tr}}\nolimits(X)I/2`$.
For $`T\circ D_c`$ the two-label pieces are exactly as in
$`T[c]`$, and the deterministic channels have simply been composed with $`D_c`$.
They remain permitted channels.

For the other noise conventions use the two identities

```math
 \begin{aligned}
 T[c]&=\tfrac{1+c}{2}T+\tfrac{1-c}{2}T[-1],\\
 T[c]&=\tfrac{2c}{1+c}T+\tfrac{1-c}{1+c}T[-c].
 \end{aligned}
```

The noise depends on T. The second noise choice is itself in P.
In the convention of adding s units of noise per unit of signal,
$`s=(1-v)/v`$.

Keep the classical label as an orthogonal register and the
quantum output alongside it. The channel is

```math
      \Phi_T(X)=\sum_a \bigl(|a\rangle\langle a|\bigr)\otimes T_a(X).
```

Two channels have diamond norm distance at most two. This
follows by dilating each to an isometry and tracing out a
subsystem, also after adjoining an identity channel. The partial
trace contracts the trace norm by duality with the operator norm.
The first mixture therefore gives error at most $`1-c`$
from T to $`T[c]`$. With a factor of one half in the definition
of distance the bound is $`(1-c)/2`$.

For sharpness use [the test on an entangled pair](shared-choice.md#the-exact-threshold).
The grouped tetrahedron scores one. With input visibility v
it scores $`(1+v)/2`$, whereas every simulator scores at most
$`(1+c)/2`$. If a fraction v is mixed with other noise, the
score is at least v. If the added instrument is in P it is at
least $`v+(1-v)(1-c)/2`$. These inequalities give the three
matching upper bounds on the greatest attainable visibility.
Finally the gap in success probability of at least $`(1-c)/2`$
forces trace norm distance at least $`1-c`$ on the tested
output states, proving the distance claim.

## Expanding balls

We give the geometric proof of the ordinary measurement step.
The [Euclidean expansion constant](https://faculty.washington.edu/moishe/branko/BG13.Covering.intersection.Minkow.pdf)
is classical. In dimension three it says that finitely many
pairwise intersecting balls have a common point after their
radii are multiplied by $`1/c`$.

For centers $`g_i`$ and positive radii $`r_i`$, minimize the
largest ratio $`\|g_i-z\|/r_i`$ over z. Write $`\lambda`$
for the minimum. It exists since the maximum grows at infinity.
The convex hull of the centers attaining the maximum contains z.
Otherwise moving toward the closest point of that hull reduces
all the active distances and the rest have slack. By eliminating
affine dependences take a convex combination
$`z=\sum_i\alpha_i g_i`$ of at most four such centers.
With $`M=\sum_i\alpha_i r_i^2,\ m=\sum_i\alpha_i r_i`$,

```math
 \begin{aligned}
 \lambda^2 M
 &=\sum_{i< j}\alpha_i\alpha_j\|g_i-g_j\|^2\\
 &\le\sum_{i< j}\alpha_i\alpha_j(r_i+r_j)^2\\
 &=M+m^2-2\sum_i\alpha_i^2r_i^2\\
 &\le M+m^2/2\le3M/2.
 \end{aligned}
```

The penultimate step is Cauchy on at most four terms.
If some radius is zero, its center already lies in every ball.

Now take any real linear score
$`\sum_i(t_i p_i+g_i\cdot x_i)`$ on qubit measurements.
Its maximum over projective mixtures is

```math
             H=\tfrac12\max_{i,j}(t_i+t_j+\|g_i-g_j\|).
```

Indeed, maximize first on a split with deterministic labels,
including $`i=j`$. Thus the balls with radii $`r_i=H-t_i`$
meet pairwise. Taking the expanded intersection point z above,

```math
 \sum_i(t_i p_i+c g_i\cdot x_i)
 \le\sum_i(t_i+c\|g_i-z\|)p_i\le H
```

by $`\sum_i x_i=0`$. The projective mixtures form a compact
convex set, so separation proves membership. A finite mixture
suffices by eliminating affine dependences.

To recover settings from the effects one can seek vectors
$`f_{ij}=-f_{ji}`$ such that $`\sum_j f_{ij}=c x_i`$ and
$`\sum_j\|f_{ij}\|\le p_i`$. They exist by grouping the split
terms of any such mixture and using the triangle inequality.
For each nonzero pair with $`i< j`$, spend probability
$`2\|f_{ij}\|`$ on the measurement along its unit direction,
with labels i,j. Use the remaining $`p_i-\sum_j\|f_{ij}\|`$
on the constant result i. This is a small conic feasibility
problem **given the refined effects**. Finding an appropriate
separable decomposition in the first place is separate.
