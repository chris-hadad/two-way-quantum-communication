# The five-cycle and a larger part of the balanced polytope

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

## Result

Use the [five-site experiment](counted.md) at every positive
length. The initial unordered pairs are independent. Each axis may have
its own labeling and law $`p`$. Require every site to have incident mass
$`2/5`$, with $`0\le p_{ij}\le 2/15`$. Bob's first report may be any finite
joint stochastic kernel of the entire survivor word. Given the pair word
and the report, Alice's stochastic reply may be joint and must specify a
separating cut on each axis. Keep one positive square root per actual
outcome. No preparation component, extra measurement or finer outcome
is added to either laboratory.

Let $`t\ge u`$ be the two largest values of $`(1-15p_{ij})_+`$ on this axis.
Write $`C=\ln(5/2)`$ and $`Y=H(X\mid E,S,R)`$ in nats. The following
deficits add on arbitrary mixtures of the two **types of positions**.

| Law at a position | Lower bound for the deficit in nats |
| --- | ---: |
| $`t+u/4\le 7/10`$ | .000782 |
| $`t=0`$ | .000800 |

More precisely $`nC-Y>\sum_i d_i`$ for the chosen row bounds $`d_i`$.
Every law with $`p_{ij}\ge2/75`$ on every edge qualifies for the first
row. So does every law with only one edge below $`1/15`$ provided that
edge has mass at least $`.02`$. The second row is exactly the convex
hull of the twelve five-cycles with masses $`1/15`$ on the cycle and
$`2/15`$ on its complement. The threshold for a leading improvement
over three rails is $`C-(5/6)\ln 3=.000780491317\ldots`$ nats.
Here are outward upper bounds when the indicated row applies throughout.

| Law | Ebits per flag | Direct slope | Split slope |
| --- | ---: | ---: | ---: |
| First row | 1.32079991 | .52831997 | .52832029 |
| Second row | 1.32077394 | .52830958 | .52831380 |

The slopes are $`2y/5`$ and $`\log_2(3)/8+y/4`$ for $`y=Y/(n\ln 2)`$,
with the same count probabilities, rank credits and treatment of
repetition as in the experiment. The bounds hold at each finite
length and are uniform in length, report alphabets and eligible
priors. Public randomization among eligible products is allowed by
conditioning. An unrevealed dependence between axes, another order
of operations, a more general terminal instrument or an optimum at
fixed survival would require a further argument.

## A geometric decomposition

Put $`K_{ij}=5p_{ij}/2`$ for $`i\ne j`$ and $`K_{ii}=0`$. This is the
conditional probability of an unordered edge $`ij`$ given survivor $`i`$.
Let $`W_{ij}=2-6K_{ij}`$ off the diagonal, with zero diagonal. Its
nonnegative symmetric edge weights have degree two. Denote by $`A_e`$
the vector with weight two on edge $`e`$ and weight one on the opposite
triangle. A cycle $`P`$ is its ordinary zero-one edge vector. In this
section these symbols are in $`W`$ coordinates.

A vector of degree two with all entries in $`[0,1]`$ is a convex
combination of cycles. At an extreme point, consider the graph of
strictly fractional edges. Every participating vertex has at least two
such edges because its fractional degree is integral. In a connected
component with more edges than vertices the degree equations have a
nonzero null vector, giving a feasible two-sided perturbation. Thus
any fractional components are cycles. Even cycles admit alternating
perturbations. An odd cycle would have all entries $`1/2`$ and give
odd total fractional degree on that component. The total across all
components is even since it is ten minus twice the number of unit
edges. Two odd cycles cannot fit on five sites. Every integral
degree-two simple graph on five sites is a five-cycle.

Edges above one are disjoint and there are at most two. With one
such edge $`e=01`$ put $`t=W_{01}-1`$. For the three remaining sites
$`a,b,c`$, the degree equations give
$`W_{ab}=t+W_{0c}+W_{1c}`$. Every edge from 0 or 1 to that triple
has mass at most $`1-t`$. Subtract $`tA_e`$. If $`t< 1`$, dividing the
remainder by $`1-t`$ gives a degree-two vector in $`[0,1]`$ with $`e`$
fixed at one. Every constituent cycle contains $`e`$. If $`t=1`$ the
input equals $`A_e`$.

For two such edges write $`e=01`$, $`f=34`$ with weights $`1+t,1+u`$,
respectively. The four cross edges from $`e`$ to $`f`$ sum to $`1-t-u`$,
using the degree of site 2. In particular $`t+u\le1`$. An edge from
an endpoint of $`e`$ to site 2 lies in $`[u,1-t]`$, and one from $`f`$
to site 2 lies in $`[t,1-u]`$. Subtracting $`tA_e+uA_f`$ therefore
leaves a vector in $`[0,1-t-u]`$ with both $`e,f`$ at the upper bound.
Normalizing the positive remainder produces a mixture of cycles
containing both edges. A zero remainder needs no normalization.

Consequently every law, including the unproved part, has a representation

```math
W=t A_e+u A_f+(1-t-u)\sum_P \lambda_P P.
```

If $`u=0`$ there is no second-edge condition on the cycles. If $`t=0`$
all cycles are available. There are no other vertices of the balanced
polytope. The $`A_e`$ are uniquely determined by weight two on $`e`$.
On a five-cycle support the degree equations uniquely force weight
one, so every cycle is extreme too.

## Information paid for the fresh pair

The following repeats the needed part of
[the fresh pair argument](projection.md)
to specify the conditioning. Let $`A,X,E`$ denote original pairs,
survivors and losses, $`F=(S,R)`$ the transcript, and $`D`$ the word of
survivor sides. Given $`E,F`$, draw a conditionally independent copy
$`X'`$ of $`X`$. The side word is unchanged because it is fixed by $`E,F`$.
Given $`A,F,D`$ one can recover $`X,E`$. Orientation independence of the
reply gives $`H(D\mid A,F)=H(X\mid A,S)`$. Therefore

```math
H(X'\mid A,F)=H(X\mid A,S)+Y.
```

Indeed $`X',F`$ determine $`D`$ and, once $`A,F,D`$ are fixed, the
conditional entropy of $`X'`$ averages to $`Y`$. Using $`H(X)=n\ln 5`$,
$`H(X\mid A)=n\ln 2`$ and $`S-X-A`$,

```math
n C-Y= I(A;S)+ I(X';A,R\mid S).
```

Draw $`V`$ by applying the product of the true reverse channels $`K`$
to $`X'`$ with fresh randomness. Then $`(V,S)`$ has the law of $`(A,S)`$.
Data processing and independence of the unconditional $`V_i`$ give

```math
n C-Y\ \ge I(V;A,F)\ \ge\sum_i I(V_i;A,F).
```

This resampling takes place in the proof only.

Fix $`i`$ and condition first on $`S,A_{-i}`$. Let $`l`$ be the resulting
posterior of $`X_i`$. Initial independence leaves the same channel $`K`$
from $`X_i`$ to $`A_i`$. For the old edge $`g=xy`$, its mass is
$`K_{xy}(l_x+l_y)`$ and the probability of orientation $`x`$ is
$`l_x/(l_x+l_y)`$. Omit zero-mass edges. Conditioning further on
$`A_i=g`$ and the entire reply leaves this orientation probability
unchanged. For the realized cut $`m`$ define $`q_z=P(X'_i=z\mid A,F)`$.
Its mass on the side of $`x`$ equals that orientation probability.
There are eight separating cuts per edge up to complement. Both
orientations use the same cut.

For a candidate $`z`$ let $`r(z)`$ be the old endpoint on its side and
$`e(z)`$ the opposite endpoint. The latter is the actual lost site in
that event. For any fixed potential $`f(m,e,z)`$ use the price

```math
V_{g,m}(z)=f(m,e(z),z)-f(m,e(z),r(z)).
```

Its mean is zero since the old and new survivors have identical
laws given the full loss and transcript. A site tilt $`b\cdot(l-U_5)`$
also averages to zero, with $`U_5`$ uniform. The potential and tilt
may depend on the prior and axis. They are fixed before the
observation, and their cancellation is in the final average.

The fresh-pair divergence at a chosen edge and cut is

```math
J_K(q)=\sum_{a< b}K_{ab}(q_a+q_b)
         \ln\big((5/2)(q_a+q_b)\big).
```

The verifier proves for every $`l`$, every choice of one cut and
a side-compatible $`q^g`$ on each edge,

```math
\sum_{g=xy} K_{xy}(l_x+l_y)
  \left[J_K(q^g)+\sum_z q^g_z V_{g,m_g}(z)\right]
  +b\cdot(l-U_5)>d.
 \quad\text{(1)}
```

The $`l`$ is common across all edges. Since (1) holds for every
selection it also holds after averaging arbitrary conditional choices
of replies at each old edge. Removing the corrections in expectation
gives the stated bound.

## Why 48 mixed rows suffice

The origin requires all twelve cycles. At a cycle the only nonzero
price is on a four-site survivor side. There it is
$`.0054[K_{r(z),e(z)}-K_{z,e(z)}]`$. The four unordered pair orbits
under simultaneous relabeling are distinguished by sharing 5, 0, 3
or 2 cycle edges. Only the last orbit uses a tilt,
$`.0001(1/5-l_j)`$ where $`j`$ is the unique site on neither shared
edge. This alone yields the stronger bound for every cycle mixture.

To reach the other laws use the following knots in $`(t,u)`$.

| Index | $`t`$ | $`u`$ |
| ---: | ---: | ---: |
| 0 | 0 | 0 |
| 1 | .35 | 0 |
| 2 | .60 | 0 |
| 3 | .60 | .40 |
| 4 | .50 | .50 |
| 5 | .25 | .25 |
| 6 | .70 | 0 |

For just one light edge use intervals 01, 12 and 26 with all six
cycles through 01 in the site labels. For two light edges use the
four cycles through both 01 and 34. The polygon
$`0\le u\le t`$, $`t+u\le1`$, $`t+u/4\le.7`$ has the five triangles
015, 145, 134, 123, 263. The last two digits of a triangle denote
knot indices just as the first digit does. The axes in this argument
are the fixed unobserved decomposition parameters, never a revealed
choice of cycle.

Let $`\alpha_a`$ be the coordinates on the relevant interval or
triangle. Write $`K_{aP}`$ for the kernel of the law at knot $`a`$
on base cycle $`P`$, and $`V_{aP}`$ for its price. Interpolate both
with weights $`\alpha_a\lambda_P`$. This recovers the exact channel
and a valid potential difference. For fixed $`l,m_g,q^g`$ each
nonlinear term in (1) has two factors, the outer channel and
either the inner channel or the price. Thus the mixed coefficient
for knots $`a,b`$ and cycles $`P,Q`$, writing $`T`$ for that second
factor, uses

```math
\frac14(K_{aP} T_{bQ}+K_{bQ} T_{aP}
          +K_{bP} T_{aQ}+K_{aQ} T_{bP}).
 \quad\text{(2)}
```

The products are componentwise in the indicated old edge and
fresh edge or site. The weights of the unordered knot pair are
$`\alpha_a^2`$ or $`2\alpha_a\alpha_b`$, and similarly for cycles.
Their products are nonnegative and sum to one. Interpolate the
row tilts with the same product weights. All rows are checked
**before** any minimization over common likelihoods, cuts or
redraw laws. No interchange of incompatible optimizers is needed.

Knots 3 and 4 have no cycle dependence in either channel or price.
When a row contains one of them, (2) is the average of the two
same-cycle rows. Thus only one representative is needed there.
For other rows one simultaneously relabels both cycles preserving
the designated edges. The orbit check in [rows.py](../checks/balanced/rows.py)
enumerates all ordered pairs under the full group at 0, the
stabilizer of 01 on the intervals and the subgroup fixing 01
and 34 separately for the remaining pairs. A tilt can be
relabelled together with its row. In total there are four rows
at the origin, 24 more on the intervals, twelve other two-cycle
rows and eight rows touching a cycle-independent endpoint.

[prices.py](../checks/balanced/prices.py) gives the nonzero entries in $`10^{-9}`$
nats. Use the smaller side's site bit mask, actual loss $`e`$
and candidate survivor $`z`$, in that order. For the base cycle
01234 replace this triple by its lexicographic minimum over
the automorphisms of the knot kernel. To the tabulated potential
add $`-.0054K_{ez}`$ when the loss is the singleton of the cut.
All other inputs have zero extra potential. Relabel for each
cycle. The row tilts use knot indices and the representative
number within the list in `rows.py`. The potentials were found
by numerical searches for low posterior profiles followed by
linear inequalities in the charges at fixed cut choices and
redraw laws. Only the final integer values enter the proof.

## Continuous verification

The checker reads integer coefficients generated from (2), with
denominators $`4\cdot600^2`$ and $`4\cdot600\cdot10^9`$ respectively.
For any positive probability proposal $`z`$, the log sum inequality
gives

```math
J_K(q)\ge\sum_{i< j}K_{ij}(q_i+q_j)
                \ln\big((5/2)(z_i+z_j)\big).
```

The difference is a relative entropy. The same bound holds after
mixing with the nonnegative outer edge factors. Adding prices
leaves five linear coefficients. Minimize these within the two
sides separately. After multiplication by $`l_x+l_y`$ this gives
a linear function of $`l_x,l_y`$. Take the minimum of the eight
functions for the eight cuts. With proposals frozen over a
likelihood simplex this is concave, so strict positivity after
adding all edges, tilt and negative target follows from the five
vertices.

[proof.cpp](../checks/balanced/proof.cpp) enumerates all 120 likelihood orders modulo
permutations verified to preserve the entire mixed coefficient
arrays and tilt. Sorted probabilities are mixtures of the five
uniform nonempty prefixes. The weight on prefix $`j`$ is
$`j(l_j-l_{j+1})`$ in decreasing order, appending zero. Bisect an
unresolved simplex at the exact midpoint of a longest edge and
replace either endpoint in turn. The two children cover the
parent by comparison of the two barycentric weights. An inexact
midpoint, depth limit or node limit fails the run. The proposal
index grid of 1024 steps is used only for speed. Approximate
Newton iterations adjust the three within-side degrees of
freedom. The only facts used about each result are its checked
positive entries and exact sum $`2^{32}`$ in proposal units.

The logarithms and signed rounding follow the
[earlier directed check](ten-check.md#directed-calculations).
After powers of two reduce an argument to $`r\in[1,2]`$, put
$`v=(r-1)/(r+1)`$. Truncating $`2\sum_{j \text{ odd}}v^j/j`$
through $`j=29`$ costs at most $`18/(31\cdot8\cdot3^{31})< 2^{-46}`$.
Signed floors, and ceilings plus a tail unit for subtractions
of $`\ln 2`$, direct all bounds outward. The same series checks
the threshold. Logs have magnitude below $`32`$ nats. The code
uses signed 128-bit products for the scaled logs, prices and
linear terms before rounding down to $`2^{32}`$ units per nat.
Each resulting coefficient has checked magnitude at most
$`C_0=2^{32}`$. Each likelihood vertex sums to $`M=60\cdot2^{22}`$.
The total absolute bound on a vertex accumulation is $`5C_0 M`$
since each site occurs in four edges plus the linear term.
Squared lengths are at most $`5M^2`$. Both fit in signed 64 bits.
The proposal index numerator is below $`6M\cdot1024`$.

## Contrary cases

The unpriced test fails even at a single cycle. In lexicographic
edge order use smaller sides 12, 2, 3, 4, 2, 3, 4, 34, 04, 04
and posterior $`(404,325,102,90,79)/1000`$. Use the mandated two
side masses on each edge but draw uniformly within each side.
The projected cost is below .000755306 nats. The four-site price
adds exactly .000164025 to this profile.

That local table is not a realization of the redraw. For example
take a real two-outcome report with first probability $`l_x`$ at
survivor $`x`$, and the displayed cuts on both columns. It realizes
the specified posterior with probability $`1/5`$. At fixed loss
$`e`$ and cut $`m`$, the true redraw weights are proportional to
$`l_z K_{ze}\mathbf1\{m_{ze}=m\}`$ on that column. With the
complement's posterior on the other column the same formula
applies. The two projected costs exceed .222004 and .270123 nats,
respectively, and the mean price is **zero separately** on each.

A direct mixed coefficient between knots 0 and 4 with the displayed
endpoint prices and no tilt also fails. Use posterior
$`(313,104,88,420,75)/1000`$ and smaller sides 1, 2, 01, 4, 23, 1,
34, 2, 34, 4 with uniform redraws within sides. That coefficient
is below .000691322 nats. Inserting knot 5 repairs this direction.
Failure of a mixed coefficient alone does not give a counterexample
to the physical comparison or even to positivity on its segment.

The [change of companion](companion.md) enlarges this polygon.
Both proofs test the full five-name posterior simplex.

## How much of the polytope this covers

The fraction in flat five-dimensional volume is exactly
**99.7732%**. This describes geometry only. It gives no probability
of success for a protocol, and the fraction for a bank of independently
sampled priors would depend on the prior-sampling law and length.

Fix $`e=01`$ without initially requiring it to be light. Write
$`r=2-W_e\in[0,2]`$. The three weights from 0 to the opposite
triangle are $`rX_i`$, those from 1 are $`rZ_i`$ for two ordinary
probability triples $`X,Z`$. On the triangle,
$`W_{ab}=1-r+r(X_c+Z_c)`$ for $`a,b,c`$ distinct. Choosing $`r`$ and
the first two unnormalized weights in each triple gives affine
coordinates, so the slice density is proportional to $`r^4`$
times the fraction of independent flat simplex points satisfying
the remaining inequalities. For $`r\le1`$ all qualify. For $`r>1`$
we need $`X_c+Z_c\ge z=1-1/r`$ for each $`c`$, with $`0\le z\le1/2`$.
The density of one coordinate is $`2(1-x)`$. Integrating over
$`x+y< z`$ gives $`2z^2-4z^3/3+z^4/6`$ for a specified violation.
Two specified violations have probability $`z^4`$ by integrating
the joint constant density 4 over a product of triangles.
Three cannot occur. Hence the normalizing integral is

```math
\int_0^1 r^4\,dr + \int_1^2 r^4(1-6z^2+4z^3+5z^4/2)\,dr=5/2.
```

Outside the certified region the largest excess $`t`$ is greater
than $`.6`$ because $`u\le1-t`$. Its edge is unique. If that edge
is $`e`$, all slices $`0< r<.3`$ are outside. For $`.3< r<.4`$ the
remaining condition is $`\max_i(X_i+Z_i)>5-1.2/r`$. The threshold
$`h=5-1.2/r`$ lies between one and two. For one coordinate the
tail is $`(2-h)^4/6`$ by integrating the two densities, and the
three events are disjoint. Therefore the omitted fraction is

```math
\frac{10}{5/2}\left[
 \int_0^{.3}r^4\,dr+\frac12\int_{.3}^{.4}(1.2-3r)^4\,dr
 \right]=.002268.
```

[Reproduce the 48 rows](../checks/README.md#balanced-designs). The [control calculations](../checks/balanced/controls.py) include the contrary cases above.
