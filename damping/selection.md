# What a random selection charges to the first message

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

## Two forecasts and erasure

Use the [two information identities](ten-edges.md) and early parameters from that comparison. Write Z for the first report and earlier survivors. Each shape below lists the number of high and low names on that side.
For the early calculation normalize by $`1+\alpha`$. The directional
cost for a site x with companion y is

```math
-\frac{2509\ln h_{y,B_*}(x)+425\ln j_{B_*}(x)}{2925}
```

on survivor side $`B_*`$. The constant offset is
$`\epsilon c/(1+\alpha)=\ln(3)/390`$. The first predictor may
use the loss. The second must be constant across all possible
losses outside $`B_*`$. Both are uniform on sides of one type.
For mixed sides assign weight one per L site and the given
relative weight per H site. First-predictor entries in order
are the H-loss shapes $`(1,1),(1,2),(1,3)`$ then the L-loss shapes
$`(1,1),(1,2),(2,1),(2,2)`$. Entries eight and nine specify the
second predictor for $`(1,1),(1,2)`$. All remaining mixed shapes
force the type of loss, so the second predictor reuses the first.

Let q be the law at Z and f the law given also the later pairs.
Then the two weights on an edge xy are $`K_{xy}f_x,K_{xy}f_y`$
with $`K_{xy}=5p_{xy}/2`$. Indeed the current first likelihood is
averaged over the common later orientations. At a given current
pair the hidden earlier pairs have identical law in both directions
because their survivors are fixed. Alice's common cut kernel
preserves the conditional odds. Let $`T_d(f)`$ be the weighted binary
entropy on these edges, $`M_d(f)`$ the sum of the edgewise maxima
of the two weighted forecast costs over the common cut. Set
$`D(v)=\sum v_x\ln(5v_x)`$,
$`A_d(v)=\sum_{x< y}K_{xy}(v_x+v_y)\ln(5(v_x+v_y)/2)`$.
For a nonnegative convex function Q the tests are

```math
\begin{aligned}
 &\ln 5+\ln(3)/390-T_d(f)-M_d(f)\\ &\ge e+b(f(H)-.4)+Q(f),\\
 &A_d(v)-\rho D(v)+\rho Q(v)\ge0.
 \end{aligned}
```

Here is the link to the information bound. Use equation
(2) at $`\lambda=0`$ and add $`\alpha U_i`$. After division
by $`1+\alpha`$, the entropy terms are $`H_i-T_i`$.
The forecaster h bounds the two survivor entropies in
(2), while j bounds $`H(X_i\mid F,X_{< i},D_i)`$.
The respective coefficients before division are
$`1+\epsilon`$ and $`\alpha`$. Thus the normalized expression
is bounded below by the mean of

```math
\ln 5+\ln(3)/390-T_d(f)-M_d(f)-D(q).
```

Here $`H_i=\ln 5-𝔼 D(q)`$ and $`T_i=𝔼 T_d(f)`$.
The first test leaves a possible cost of $`D(q)-Q(f)`$,
which is why the second test is needed.

Independently mark axes with their specified probabilities $`\rho`$.
In a preliminary order replace pair observations one by one by
the current survivor if marked and an erasure otherwise. Keep the
marks known. In expectation the increment of information with S
is $`\rho D(v)-A_d(v)`$ for the survivor posterior v given S, already
marked earlier survivors and all later pairs. This uses independence
before S of the current letter from all other displayed letters.
The second test pays the increment by $`Q(v)`$ charged on marked
indices only, since the current mark is independent. Put the
marked indices first, keeping the order inside each part. At
a marked index f also sees the skipped earlier pairs, so v is
its conditional mean and Jensen suffices. At the end the
information is the sum of mean $`D(q)`$ on marked indices.
Hence $`I(A;S)`$ pays the sum of mean $`D(q)-Q(f)`$ there. The centered
bias averages to zero separately on each axis. The first test
therefore pays $`(1+\alpha)\rho e`$ per axis using the early
terms and $`(1+\alpha)I(A;S)`$.

## Checking the orientation prices

The [C++ verifier](../checks/ten_prefix.cpp) upper-rounds the combined
directional loss before comparing placements. This tests a
majorant, so equality or a change in optimal assignment from
rounding cannot lower the bound. Enumerate eight placements per
edge. Within groups sort f decreasingly. For same-type edges use
symmetry to put the greater cost at the more probable site.
Discard costs dominated in both directions. The remaining choices
have increasing first and decreasing second cost. Thus a maximizing
index is nondecreasing in the mass ratio with consistent tie
breaking. This gives two ordered rows of mixed choices, the first
dominating the second, and the low extreme-edge choice dominating
both other low choices. At zero entries take limits. All assignments
consistent with these conditions are checked.

For each slope and assignment the code uses floating proposals
for positive binary probabilities and certifies their linear
cross-entropies with denominator $`2^{20}`$. The largest of five
linear coefficients gives a bound for all f. The permitted
intercept of each line $`a-u f(H)-v\min_H f-z\min_L f`$ is rounded
down, and the zero slope must allow at least zero before its
intercept is set to zero. The maximum of the lines is Q.

The crucial carry between knots is a **cumulative minimum**
for each intercept, reset at each band. This only lowers the
required orientation bound. Check the erasure inequality afresh
at each knot with the resulting Q. Thus $`Q_1\le Q_0`$ on the
whole simplex for successive knots, while $`\rho_1\ge\rho_0`$.
For interpolation weight t use $`Q_t=(1-t)Q_0+tQ_1`$ as functions,
alongside affine interpolation of the other parameters.
The first inequality interpolates because the same nonnegative
K factor multiplies each possible placement per edge. In the
second the value above the chord equals
$`t(1-t)(\rho_1-\rho_0)(Q_0-Q_1)\ge0`$.
Either adjacent band can be used at a shared endpoint.

## Proof of the erasure tests

For the second test fix the global minimum m, its group and the total H mass.
Use **only** slopes with $`z=0`$ if a high name attains m, or $`v=0`$
if a low name does. Those expressions are constant under the
within-group variations in this test. Designate one minimum site
and keep it fixed.

At a maximum of $`D-A_d/\rho`$ any two entries above m in one group
must coincide. Vary them as $`a\pm t`$. For $`0< t< a-m`$ the derivative
divided by $`\ln((a+t)/(a-t))`$ is

```math
1-\frac1\rho\sum_{j\ \mathrm{outside\ the\ two}}
 K_{ij}\frac{\mathop{\mathrm{atanh}}\nolimits (t/(a+v_j))}
               {\mathop{\mathrm{atanh}}\nolimits (t/a)}.
```

The two rows have common weights outside the pair. Each ratio
decreases with t when $`v_j>0`$. In the positive series for the
denominator the ratio is a weighted mean of
$`(a/(a+v_j))^{2k+1}`$, shifting weight toward larger k as t grows.
If all contributing outside entries vanish, the displayed value
is negative since $`1-K_{ii'}>\rho`$. Otherwise its strict increase
precludes a positive interior maximum at unequal entries. Boundary
entries at m are allowed.

Thus it suffices to take a high entries and b low entries above
the floor, equal within their respective groups, with the other
entries at m. If H contains the minimum use $`(a,b)=(1,1),(1,2),(1,3)`$.
If L contains it use $`(1,1),(1,2),(2,1),(2,2)`$. A group entirely at
the floor occurs on a boundary. For each choice all possible vectors
form the triangle joining the uniform vector to the uniform law on
the a active highs and the uniform law on the b active lows.
The program checks both families separately even where
they share faces.

On each subtriangle upper-bound D by its chord and lower-bound
$`A_d`$ by the tangent at the centroid w. This tangent at x is

```math
\sum_{i< j}K_{ij}(x_i+x_j)\ln(5(w_i+w_j)/2).
```

The constant derivatives cancel because the total pair mass is
one. A pair absent throughout the triangle contributes zero.
One common affine charge must cover all three vertices against
these bounds. Otherwise bisect an edge and retry on both children.

Near uniformity there is also a Hessian check. For zero-sum y,
$`\sum_{i< j}K_{ij}(y_i+y_j)^2=y^\top(I+K)y`$. On the H contrast,
the two L contrasts and the between-group contrast the eigenvalues
of K are respectively $`-5d/2`$, $`-5(.2+d)/6`$ and
$`25d/6-2/3`$. The last is least on this segment. If every
coordinate lies in $`[l,u]`$ with $`l>0`$, the second derivative of
D is at most $`\|y\|^2/l`$ and that of $`A_d`$ is at least
$`(2+25d)\|y\|^2/(12u)`$. When $`(2+25d)l\ge12\rho u`$, integrate
from the uniform point, which has zero value and directional
derivative for both divergences. The maximum of the charges
includes zero, so this suffices.

## Replaying the constants

The [five bands](../checks/ten_join.py) give nine forecast
weights per family in units of $`10^{-8}`$, slopes in
thousandths and knots $`(d,\rho,e,b)`$ in millionths.
Families 2, 5, 8 and 13 provide the small-edge result,
ending at the .016 knot. A fifth, uniform forecast
and the later knots test the early estimate farther
along the segment. They do not assume a matching
late estimate there. At the one-percent knot,
$`\rho=.15835`$, $`e=.002343`$ and $`b=.005394`$.

The two logarithmic prices in the first display have
coefficients $`1.0036/1.17`$ and $`.17/1.17`$.
The [verifier](../checks/ten_prefix.cpp) uses the
same denominators for all the masks. It works at scale
$`10^{16}`$. Reduce positive log ratios by powers of two
and reciprocation into $`[1,2]`$, then use the first
20 odd terms of twice atanh at $`(r-1)/(r+1)`$. That
argument is at most $`1/3`$. The squared multiplier loses
less than two units to downward rounding, so each updated
power loses at most three by geometric contraction.
Division by an odd number and doubling cost at most
eight units per term in total. The geometric tail is
below one unit. Use 161 units for the upper endpoint
and switch bounds when subtracting. Dyadic splits use
integer barycentric coordinates at scale $`60\cdot2^{42}`$.
The unscaled directional log costs are below 3. Slope
magnitudes are at most 4.5 in the first four bands
and 5 in the fifth. The largest combined slope is
5.025. Including the bias, each combined subtraction
has magnitude below 10.
The normalized magnitudes and the zero intercept test
fit 64 bits. Products with the dyadic scale or the
integer kernel numerators use signed 128-bit intermediates.
A failed arithmetic or subdivision check rejects the run.

The complete calculation at all 18 knot records covers
4,870,810 assignment and slope combinations. The original
run used 8,637 terminal triangles. A different choice of
floating suggestions may change traversal counts. The
inequalities, both endpoints and all assignments are
the acceptance conditions.
