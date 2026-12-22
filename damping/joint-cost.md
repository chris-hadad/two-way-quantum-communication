# Prediction on both ends of a new pair

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

Use the [light-edge calculation](light.md). Here is the
late part, after the marked positions. The two estimates
must use the same transcript on the same physical law.
At a position, call 0 and 1 high (H) and 2, 3, 4 low (L).
The letters refer only to a fixed labeling of the two
ends of the least edge and its complement. A row gives
five site prices v, directed costs for every separating
cut and orientation, tilts on redrawn pairs, and four
numbers to use when charging side information. Write
p for the unordered pair law at this position.

Here $`\lambda=.27`$, $`\gamma=.25`$, $`\eta=\alpha=.105`$, $`a=.014`$,
$`\tau=1+\epsilon`$. At Z choose a row. For each redrawn pair b and
separating mask m let

```math
L_D=\sum_{x\in D}\exp(-(c_{x e(D),m}+z_{x,b})/\tau),
```

where D is a side and $`e(D)`$ the end of b on the other side. From
the raw z add to all five tilts of b the common shift
$`\max_m\lambda\ln\sum_D L_D^{\tau/\lambda}`$. This shift can be
negative. It scales the two powered sums on each mask by the same
factor and makes their sum at most one. With the corrected z
the constraint on every mask is

```math
\sum_D\left(\sum_{x\in D}e^{-(c_{x e(D),m}+z_{x,b})/\tau}\right)^{\tau/\lambda}
 \le1. \quad\text{(1)}
```

Use the corrected values below. The verifier uses an upper
bound for the shift. The exact shift can also be used since it gives
weakly smaller divergence charges.

Use $`L_D^{\tau/\lambda}`$ as a subprobability of the side at $`T'_i`$.
Normalize the summands inside D to predict x at $`Y'_i`$. This prediction
also works at $`Y_i`$ by adding W there. Indeed W is conditionally
independent of X given E,F even after fixing an X prefix, and E,F,W
supply the redrawn pair and current side. With mean log losses P on
the side and V on the name, the combined loss is
$`\lambda P+\tau V=𝔼(c_{xe,m}+z_{x,B_i})`$. Consequently

```math
J_i+\epsilon(c_*-Y_i)
 \ge H_i+\epsilon c_*-(1-\lambda)T_i-𝔼(c_{xe,m}+z_{x,B_i}).
```

The nonnegative difference is
$`(1-\lambda)(T_i-T'_i)+\lambda(P-T'_i)+(V-Y'_i)+\epsilon(V-Y_i)`$.
No equality is assumed at an individual survivor prefix.

### Removing the second draw

Use $`t\in[0,a)`$ and $`k_{23},k_{24},k_{34}\in[0,a]`$ from the row. For b
outside LL put $`d_{x,b}=0`$. On LL use t for high x and
$`\min_{e\in b,\ e\ne x}k_{xe}`$ for low x. Write

```math
N_x=\sum_b p_b \exp((z_{x,b}-d_{x,b})/\gamma).
```

At X,S the current x and row are fixed. For $`P_B=P_{B_i\mid X,S}`$
and $`\widetilde p_b=p_b\exp((z_{x,b}-d_{x,b})/\gamma)/N_x`$,
subtract $`𝔼_{P_B}(z_{x,b}-d_{x,b})-\gamma(N_x-1)`$
from $`\gamma D_{\mathrm{KL}}(P_B\Vert p)`$. The difference is exactly

```math
\gamma D_{\mathrm{KL}}(P_B\Vert\widetilde p)
   +\gamma(N_x-1-\ln N_x)\ge0.
```

The support condition holds because B has marginal p, so even a
zero-mass edge has no positive-probability offending context.

For the side payment condition on A,F and previous sides. This fixes
the original prefix and thus the row. Let s be the larger side
probability given **only F and previous sides**. Write
$`\phi=[a+\eta\ln s]_+`$. The exchange adjustment
$`\phi({\mathbf{1}}_{B_i\in LL}-{\mathbf{1}}_{A_i\in LL})`$ has mean zero because
these conditioning variables are shared on redraw. This cancellation
is before restricting to any particular survivor prefix. The original
conditional side divergence to that predictor has mean $`L_i`$.
After the tilt cancellation the residual charge is $`d_{x,B_i}`$ minus
the exchange adjustment and minus $`\eta`$ times this side divergence.

* With HH the loss is high, so the residual is at most zero.
* With HL let u be the probability of H surviving. Only that direction
  can redraw LL. The pre-divergence cost is at most $`u(t-\phi)_+`$.
  Write $`d_0=e^{-a/\eta}>1/2`$ and let k denote binary divergence here.
  For $`u\le d_0`$ use $`ut`$. Otherwise aligning the predicted majority
  with H minimizes the divergence. On $`s\le d_0`$ the best s is $`d_0`$.
  On $`s\ge d_0`$ the positive alternative is
  $`u(t-a)+\eta[h_2(u)+(1-u)\ln(1-s)]`$, decreasing in s.
  Thus the cost is bounded by the larger of zero and
  $`ut-\eta k(\max(u,d_0),d_0)`$. The latter function is concave and its
  tangent at $`d_0e^{t/\eta}`$ is $`(1-u)B_t`$, where
  $`B_t=\eta\ln[(1-e^{-a/\eta})/(1-e^{(t-a)/\eta})]\ge0`$.
  Charge $`B_t`$ when L survives on HL.
* With LL the redrawn LL case costs at most $`k_{xe}`$ in **either**
  orientation because b contains the actual loss. The other case
  costs $`\phi`$. For the larger actual orientation probability r,
  $`\ln s-k(r,s)`$ is maximized at $`(1+r)/2`$. The resulting penalty
  $`2h_2((1+r)/2)-h_2(r)`$ has derivative $`\ln(r/(1+r))`$, hence is
  convex with tangent $`(1-r)\ln 2`$ at one. The cost is at most
  $`\max\{k_{xe},a-\eta(1-r)\ln 2\}`$. This is the maximum over paired
  increments $`(k_{xe},k_{xe}),(a,a-\eta\ln 2),(a-\eta\ln 2,a)`$
  against the two orientation probabilities.

The argument includes deterministic sides by continuity on support.
The conditioning for s is coarser than for the actual orientation.
A positive-probability direction therefore never has zero predicted
probability.

### The remaining tests and mixing

For a centered h and floor $`\ell`$ put

```math
\beta_x=v_x-\gamma(N_x-1)-\ell-h_x+\epsilon c_*
   -{\mathbf{1}}_{x\ge2} B_t\sum_{y< 2}K_{xy}.
```

For each possible fine f prove

```math
(1-\lambda)T_K(f)+
 \sum_{x< y}K_{xy}\max_{m,u}
   [f_x(c_{xy,m}+u_{xy})+f_y(c_{yx,m}+u_{yx})]\ \le\ \beta\cdot f . \quad\text{(2)}
```

Here u ranges over the three paired increments on LL and zero elsewhere.
By the common reversal kernel and $`𝔼(f\mid Z)=q`$, the estimates
in mean give

```math
J_i+\epsilon(c_*-Y_i)+\eta L_i+\gamma D_i^B
 \ \ge\ 𝔼[\ell+h\cdot q+H(q)-v\cdot q].
```

The choice of row can vary with Z. Here
$`v\cdot q`$ and $`H(q)`$ occur inside an expectation.
The information comparisons need only hold in the mean. A cover by rows satisfying
$`v\cdot q\le H(q)`$ leaves $`\ell`$ after averaging, since the **same**
centered h works for all rows on the axis and the unconditional site is
uniform. In particular, if the cover is certified by vertices of cells,
use one row per cell or an independent argument covering its interior.

For each common row, the last fine inequality is affine in K, h and
$`\ell`$ before any rounding of prices. The tilt shifts depend only on
the row and fixed parameters. The term $`N_x-1`$ is affine in the pair
law, the side surcharge linear in K, and the maximum on each edge is
multiplied by a common nonnegative K entry. Thus one can use different
trees and different auxiliary upper bounds at the two ends. Interpolate
h and the certified floor with the kernel or take a common lower floor.

## The price tables

The two cases are [the regions A and B](light.md).
For A, use the [5,969 rows](../checks/balanced/one-light.txt.xz) at exchange
price .014 and late floor $`(830-1620x)10^{-6}`$.
For B, use the [12,017 rows](../checks/balanced/two-light.txt.xz) with the same
exchange price and a constant late floor .000800. One row
is checked at **all endpoints of its case**, with a single
set of costs and tilts. Use the [conditional split](split-forecast.md)
to cover the simplex of q. This is the version proved by
the numerical certificate. It does not require one row alone
to have $`v\cdot q\le H(q)`$ at every q.

Use 0 and 1 for a least edge. In K units put $`s=5x/2`$.
With low sites $`i\in\{2,3,4\}`$ write

```math
K_{0i}=1/3-b_i,\qquad K_{1i}=1/3-c_i,\qquad
 K_{ij}=1/6+s-b_k-c_k,\quad \{i,j,k\}=\{2,3,4\}.
```

The row sums give the last formula and
$`\sum b_i=\sum c_i=s`$ with nonnegative entries.

**Case A.** Use the missing-edge point at $`s=0`$ and
the nine placements at $`s=1/24`$, putting all of b on j
and all of c on k, independently. These span all the
required inputs. At positive s choose independent j and
k with probabilities $`b_j/s,c_k/s`$ and put total weight
$`24s`$ on those nine points. At the missing edge the
centered h vector is $`(.0018,.0018,-.0012,-.0012,-.0012)`$.
At a placement give each high site .001026. Give low site i
$`-.000556-.000192(\mathbf1_{i=j}+\mathbf1_{i=k})`$.
Interpolate h and $`\ell`$ with the same weights as K. These
choices depend on the axis law alone. The list of triples
$`(K,h,\ell)`$ is closed under independent high and low
permutations, allowing all twelve actions in the ball test.

**Case B.** Here $`y\le1/15`$. The second least edge can be
taken disjoint from 01. Indeed an incident edge has mass
at least $`2/15-x`$, and $`x\le1/42`$ follows already from
$`7x\le1/6`$. Name the second least edge 34. The inequality
$`6x+y\le1/6`$ is
$`b_2+c_2\ge7s-1/4`$, forcing $`s\le1/20`$ since the left
side is at most $`2s`$. Put $`\theta=120s-5\in[0,1]`$.
Subtract $`\theta/20=6s-1/4`$ from both $`b_2,c_2`$.
Both remain nonnegative since neither original entry
exceeds s. Each residual triple has mass
$`(1-\theta)/24`$. The sum of the residual entries at 2
is at least this mass.

Consequently put weight $`\theta`$ on the common placement
$`j=k=2`$ at $`s=1/20`$. If $`\theta< 1`$, normalize the remaining
b,c to probability vectors. Couple them on the five
placements at $`s=1/24`$ with $`j=2`$ or $`k=2`$. Assign every
tail mass of one vector to 2 in the other. The remaining
mass at $`(2,2)`$ is nonnegative by the preceding sum.
This proves the six-endpoint claim, including degeneracies.
The common h is $`(.00105,.00105,-.0011,-.0005,-.0005)`$.
Use just the four permutations generated by $`(01),(34)`$.
Site 2 cannot move.

[The verifier](../checks/balanced/covers.py) constructs the 10 and 6 headers and checks the symmetries. [The calculation on each row](local-costs.md) uses integer bounds throughout acceptance.
