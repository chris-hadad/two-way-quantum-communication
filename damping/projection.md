# The deviation left by a fresh pair

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

Here is the second proof for the [balanced segment](ten-edges.md).
It applies independently at each position in the
range $`.01573\le d\le.1`$, even under joint reports.

Orient the original pair word A to obtain the survivor
X and loss E, then make the ordered reports $`F=(S,R)`$.
Redraw W from the conditional survivor law at E,F.
Give W a **fresh** sequence of companions independently
from the physical channels $`K_{xy}=5p_{xy}/2`$. Call
the resulting unordered pair word V. This is a device
in the proof. The laboratories do not see E.
By exchange the identity (1) in the main comparison
is $`\Delta=I(A;S)+I(W;A,R\mid S)`$.
Since $`(W,S)`$ and $`(X,S)`$ have the same law, so do
$`(V,S)`$ and $`(A,S)`$. Data processing and the independent
unconditional coordinates of V give

```math
\Delta\ge I(V;A,F)\ge
 \sum_i𝔼 D_{\mathrm{KL}}(P_{V_i\mid A,F}\Vert p_i).
```

At one position put $`q=P(W_i\mid A,F)`$. Its contribution
to this sum before averaging is

```math
J_d(q)=\sum_{u< v} K_{uv}(q_u+q_v)
                    \ln[(5/2)(q_u+q_v)] .
```

Use zero for a vanishing term. The q on each original
edge must put the **same masses on its two sides** as
the original survivor. To compute them, give all other
pairs and S, and let $`f`$ be the resulting survivor law
at this position. The original likelihood has one value
per site after averaging all other orientations. At
edge xy the directed probabilities are $`K_{xy}f_x`$ and
$`K_{xy}f_y`$. Alice's likelihood cannot change that ratio.
Thus the masses of q on the sides of x and y are
$`f_x/(f_x+f_y)`$ and its complement.

## A correction with nonpositive mean

Write x for the old survivor, e for the loss and u
for a proposed new survivor on x's side D.
Let $`h_x=\mathbf1_{x\in H}`$ and $`m=|D\cap H|/|D|`$.
For coefficients a and nonnegative b depending only
on d, the side and the loss, put

```math
P(u)=a(h_u-h_x)-b(h_u-m)(h_x-m).
```

Conditionally on the full E,F, both survivors are iid.
The mean correction is therefore minus b times the
squared difference of the conditional high probability
from m. At given A,F, the side of u fixes which of the
two old sites was x. The expectation of the correction
is **linear** in q.

For every f, every assignment of one separating cut per
edge and every allowed distribution $`q^{xy}`$ per edge,
we verify

```math
\begin{aligned}
 &\sum_{x< y} K_{xy}(f_x+f_y)
 \left[J_d(q^{xy})+\sum_u q^{xy}_u P^{xy}(u)\right]\\
 &\hspace{12mm}+b_*(d)(f_0+f_1-.4)\ \ge\ g(d).
 \end{aligned}
```

The bias averages to zero because the original site law
is uniform. The correction can only lower the mean.
Thus each position contributes at least $`g(d)`$ in the
original information bound.

## Numerical lower bounds and exact tests

The [program](../checks/ten_dense.cpp) uses four knots.
At the first one, .01573, the table gives $`10^7 a`$
and an integer $`b_0`$ specifying
$`b=144\lfloor10^4 b_0/144\rfloor/10^{11}`$. The factor
144 clears all possible mixed-side squares.

| Survivor side | Loss type | $`10^7a`$ | $`b_0`$ |
|---|---|---:|---:|
| Complement of singleton H | H | 61774 | 0 |
| Complement of singleton L | L | −48052 | 145825 |
| Mixed pair | H | −93892 | 31078 |
| Mixed pair | L | 35774 | 25766 |
| Complement of mixed pair | H | 35285 | 0 |
| Complement of mixed pair | L | −48952 | 0 |
| Complement of LL | L | −84 | 0 |

Pure-type sides have zero price. The later knots .03, .06, .1 have $`b=0`$ and the a values listed below. Interpolate $`a,b`$ linearly between knots. The scalar tilt multiplies $`f_0+f_1-2/5`$. Its seven quadratic Bernstein coefficients, together with the **proved lower targets** for the same rows, are below.

| Row | Knot pair | $`10^7`$ times tilt | $`10^9`$ times target | Leaves | Max depth |
|---:|---|---:|---:|---:|---:|
| 0 | .01573, .01573 | −2286 | 780510 | 466658 | 50 |
| 1 | .01573, .03 | −2232 | 820000 | 291577 | 29 |
| 2 | .03, .03 | −2178 | 875000 | 308464 | 30 |
| 3 | .03, .06 | 13049 | 800000 | 252795 | 31 |
| 4 | .06, .06 | 28275 | 900000 | 297661 | 28 |
| 5 | .06, .1 | 14138 | 970000 | 273294 | 28 |
| 6 | .1, .1 | 0 | 1080000 | 325220 | 29 |

Here are the remaining values of $`10^7a`$,
listed in the row order of the **first** table.
At .1 they are all zero.

| Side and loss | At .03 | At .06 |
| --- | ---: | ---: |
| Singleton H complement, H | 79246 | 34416 |
| Singleton L complement, L | −54303 | 19098 |
| Mixed pair, H | −1654 | 15696 |
| Mixed pair, L | −1654 | 15696 |
| Mixed pair complement, H | −1765 | 15553 |
| Mixed pair complement, L | −1765 | 15553 |
| LL complement, L | 6992 | 23042 |

Within each interval interpolate the channel, a and b
linearly. Interpolate the tilt $`b_*`$ and the target g
using the three listed coefficients at the left, mixed
and right rows with weights $`(1-t)^2,2t(1-t),t^2`$ at
fractional distance t. For a mixed row, replace a product
of two channel factors or a channel factor times a
correction by the mean of its two cross products. For
example use $`(K_{xy}^i K_{uv}^j+K_{xy}^j K_{uv}^i)/2`$.
Compare before optimizing q, so both terms have the same
cut and same q on the current edge.

For any positive normalized z the divergence $`J_d(q)`$
is at least

```math
\sum_{u< v} K_{uv}(q_u+q_v)\ln[(5/2)(z_u+z_v)].
```

The difference is a relative entropy. Add the linear
correction and minimize the resulting five site
coefficients within each of the two sides separately.
Their required side masses cancel the denominator
$`f_x+f_y`$ in the weighted expression. This gives a
linear lower estimate in $`f_x,f_y`$ for each cut.
Minimize over all eight separating cuts at each edge.
For fixed proposals the resulting sum is concave in f.
This allows a vertex proof, even for random choices of
cuts and posteriors with zeros.

Homogenize the .4 and the right side by the total mass.
Sort f and scale its largest entry to $`2^{36}`$. There
are ten placements of the H labels in this order.
Each region has five vertices given by positive prefixes
at the maximum and zeros elsewhere. The differences
of successive entries, divided by the maximum, give
the convex weights. The code accepts a simplex only
after checking every vertex. It can otherwise bisect a
longest edge at an exact midpoint and verify both halves.
A resource cutoff or an inexact split fails the check.

All proposed z are checked as positive integer vectors
summing to $`2^{32}`$. Floating point chooses the proposals.
The log comparison uses $`2^{46}`$ units per nat and the
odd terms of twice atanh through degree 29, after binary
range reduction to $`[1,2]`$. The tail is below one unit
since $`18/(31\cdot 8\cdot3^{31})< 2^{-46}`$.
Use directed operations on the powers and signs.
The denominator for K is 120,000 with numerators at most
40,000. The absolute correction numerators in units
of $`10^{-11}`$ are at most $`2\cdot10^9`$ by enumeration
of all labels, orientations and cuts. Thus the mixed
products fit 64 bits. Pair-log magnitudes are bounded
by $`32\cdot2^{46}`$. The weighted log sums are below
$`8\cdot40000^2\cdot32\cdot2^{46}`$ in magnitude.
Use signed 128-bit intermediates there and on the
vertices. The final bound at .016 and beyond follows
from [the coefficient join](../checks/ten_join.py).
