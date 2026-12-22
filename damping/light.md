# How two predictions cover the light edges

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

This is the second argument for [balanced designs](balanced.md).
Use nats, $`c_*=(5/6)\ln 3`$ and $`Y=H(X\mid E,S,R)`$.
With $`x\le y`$ the two least edge probabilities, use it
at every position in either of the following regions.

| Region | Price $`\ell`$ | Lower on $`c_*-Y/n`$ if all axes are in this region | Upper in ebits per flag |
| --- | --- | ---: | ---: |
| A, $`0\le x\le1/60`$ | $`10^{-6}(830-1620x)`$ | .000000691961077061 | 1.320801085645482454 |
| B, $`x\ge1/60`$, $`6x+y\le1/6`$ | .000800 | .000005077637944545 | 1.320794758451214794 |

For the union use the weaker first row. Its direct and split survival
slopes are at most .528320434258192982 and .528320584001515137.
This is the [joint prediction calculation](joint-cost.md)
with $`\alpha=\eta=.105`$, $`\gamma=.25`$, $`\epsilon=.0034`$,
$`\lambda=.27`$, $`a=.014`$.

## Why two placements suffice for the early price

Set $`K=5p/2`$, label a least edge 01 and call 0 and 1 high. The other
sites are low. With $`s=5x/2`$ write $`K_{0j}=1/3-b_j`$,
$`K_{1j}=1/3-c_j`$ on the three low sites. Both nonnegative triples
sum to s. Unit row sums force
$`K_{jk}=1/6+s-b_l-c_l`$ on the low edge opposite low site l.

In particular the other masses are at least $`1/15-x`$, so B implies
$`x\le.020`$. For $`x\le.025`$ the entire product of the two simplexes
is feasible. The mixed entries lie in $`[1/3-s,1/3]`$ and the low
entries in $`[1/6-s,1/6+s]`$, both within $`[s,1/3]`$. For $`s>0`$ put
probabilities $`b_i c_j/s^2`$ on concentrating each triple at one site,
i and j respectively. Up to relabeling the placements are $`(2,2)`$ and
$`(2,3)`$. At zero both coincide. This decomposition is used in inequalities
for the actual kernel. It gives neither lab a new observation.

We mark a random set of positions for the proof. The
first message pays for predictions on that set through
an erasure inequality. On each remaining position we forecast the
survivor and its side using both ends of another pair.
**Early and late refer to an entropy calculation here.**
Bob still reports first, with Alice then choosing the cuts.
Only the unmarked calculation uses the [split of a
posterior](split-forecast.md).

## Information accounting

Use $`c_*=(5/6)\ln 3`$, $`C=\ln(5/2)`$, $`Y=H(X\mid E,S,R)`$ and
$`\Delta=nC-Y`$. The pair, survivor and loss words are $`A,X,E`$. Bob's
report S uses X. Alice's R uses A,S, and gives a separating cut on each
axis. Write $`F=(S,R)`$ and let D be the survivor sides. At fixed E,F draw
W independently with the conditional law of X and set $`B_i=\{E_i,W_i\}`$.
W has the same sides and $`(B,F,D)`$ has the law of $`(A,F,D)`$. Given B,F,D
we can recover E,W. Given A,F,D we can recover X. Therefore

```math
H(X\mid B,F)=H(D\mid A,F)+H(X\mid E,W,F)=H(X\mid A,S)+Y .
```

X is uniform and $`I(X;S)=I(A;S)+n\ln 2-H(X\mid A,S)`$ by the order.
For an order of the indices chosen independently of the experiment put
$`Z=(S,X_{< i})`$, $`J_i=I(X_i;B,R\mid Z)`$, $`a_0=I(A;S)`$. The identity above
gives $`\Delta=a_0+\sum J_i`$. Define

```math
\begin{array}{lll}
 H_i=H(X_i\mid Z), &T_i=H(X_i\mid A,Z), &Y_i=H(X_i\mid E,R,Z),\\
 T'_i=H(D_i\mid B,R,Z), &Y'_i=H(X_i\mid B,R,Z,D_i),&
 V_i=H(X_i\mid R,Z,D_i).
\end{array}
```

Splitting the survivor at its side gives $`J_i=H_i-T'_i-Y'_i`$.
Keeping only previous sides in the first conditioning and using exchange
gives $`T'_i\le H(D_i\mid A,F,D_{< i})=T_i`$. This comparison is in mean.
Also $`Y'_i\le V_i`$. Hence $`J_i\ge U_i=H_i-T_i-V_i`$.
Let $`L_i=I(D_i;A\mid F,D_{< i})`$. Splitting at the same side and using
that A,F and previous sides recover the previous X gives

```math
U_i=I(X_i;R\mid Z)+L_i-I(D_i;X_{< i}\mid F,D_{< i}).
```

Exchange gives $`\sum L_i=I(D;B\mid F)\le I(X;B\mid F)`$. The product law of
B gives a second budget, since $`I(B;S)=a_0`$. Thus for any fixed partition
into early and late indices,

```math
\begin{aligned}
 a_0+\sum_{\mathrm{early}}U_i+\sum_{\mathrm{late}}L_i &\le\Delta,\\
 \sum_{\mathrm{late}} D_i^B &\le I(B;X,S)\le\Delta,\qquad
 D_i^B=𝔼 D_{\mathrm{KL}}(P_{B_i\mid X,S}\Vert p_i).
\end{aligned}
```

### The fine likelihood

Let q denote the survivor law at Z and f its refinement by all the later
pairs. At the latter observation the directed probabilities for an edge
xy are exactly $`K_{xy}f_x,K_{xy}f_y`$. In fact the first likelihood at x
is averaged over the independent later orientation coins, with no
dependence on the present companion or earlier pairs. For fixed earlier
survivors the earlier pairs have the same conditional distribution in
both orientations. With the current pair fixed, the **joint** conditional
kernel of earlier pairs and R is common on reversal. This remains a
factorization of the two masses if one is zero. Consequently the
orientation given A,F and earlier sides has probabilities proportional
to $`f_x,f_y`$. An adversarial cut can be maximized edge by edge, using one
choice for the two directions. The f used at all incident edges must be
the same. Write

```math
T_K(f)=\sum_{x< y}K_{xy}(f_x+f_y)
 h_2\!\left(\frac{f_x}{f_x+f_y}\right)
```

with $`h_2`$ binary entropy in nats. Its mean is $`T_i`$. Omit a zero pair.
All formulas use $`0\ln0=0`$ and omit null conditioning events.

## Forecasts on the marked positions

The [data](../checks/balanced/bands.py) specify six intervals. The horizontal
coordinate in each record is $`15\,000\,000 x`$. The next
two entries are marking probability and early credit, in
millionths. The two centered site corrections b, one for
each placement, also use millionths. The slopes for the
compensation below use thousandths.

Use the survivor forecast for both $`Y'_i`$ and $`Y_i`$.
The first observation includes the current loss via
the pair and survivor side. The second already has
all losses. The other forecast needs only the current
cut side and applies to $`V_i`$. Each entropy is at most
the corresponding expected negative log probability.

Use a forecast $`h_{y,B_*}`$ on the side $`B_*`$ opposite the loss y
and a forecast $`j_{B_*}`$ on that side working for all such losses.
The costs after normalization by 1.17 are

```math
c_{xy}(B_*)=-\frac{2509\ln h_{y,B_*}(x)+425\ln j_{B_*}(x)}{2925}.
```

For a mixed side give weight one per L site and $`w`$ per H site,
then divide by the sum. For a pure side predict uniformly. In
[bands.py](../checks/balanced/bands.py) divide the nine weights by $`10^8`$. With H loss
the first three apply to the H,L counts $`(1,1),(1,2),(1,3)`$.
With L loss use the next four for $`(1,1),(1,2),(2,1),(2,2)`$.
For j use the last two for $`(1,1),(1,2)`$ regardless of loss,
and reuse the h weight whenever the side already fixes the loss type.
All predictions are positive and normalized.

Define $`T_K(f)`$ by summing the edge binary entropies at
$`f_x/(f_x+f_y)`$ with weights $`K_{xy}(f_x+f_y)`$, omitting zero terms.
Its mean is $`T_i`$. Let $`M_K(f)`$ be the sum over unordered edges
of $`K_{xy}`$ times the maximum of
$`f_x c_{xy}(B_*)+f_y c_{yx}(B_*^c)`$ over the eight common placements
of the spare names.

Let $`T_K(f)`$ denote the resulting orientation entropy, and $`M_K(f)`$
the expected normalized forecast cost maximized over one common mask per
edge. Set $`D(v)=\sum v_j\ln(5v_j)`$ and
$`A_K(v)=\sum_{j< k}K_{jk}(v_j+v_k)\ln(5(v_j+v_k)/2)`$.
Omit zero terms. With centered site correction b from the band
(distinct from the deficit triple above), the two tests are

```math
\ln 5+\ln(3)/390-T_K(f)-M_K(f)\ge e+b\cdot f+Q(f),
 \qquad A_K(v)\ge\rho[D(v)-Q(v)].
```

The [early verifier](../checks/balanced/all.cpp) checks both tests.

The first test uses [the integer hull and log-sum rule](../checks/balanced/solver.hpp),
with upper-rounded forecast costs and orientation coefficient one.
For $`Q`$ use the maximum of zero and lines
$`h-u(f_0+f_1)-w\min(f_0,f_1)`$, with $`w\ge0`$. Seek fresh intercepts by
bisection, then certify them separately. For a line with $`w>0`$ check
both labels j of the minimum. The site budget at i is

```math
\ln 5+\ln(3)/390-e-b_i-h+u{\mathbf{1}}_{i< 2}+w{\mathbf{1}}_{i=j}.
```

All signs are retained through downward rounding. No charge is taken
on absent edges. In particular the log-sum inequality needs no
conditional estimate on the missing high pair at $`x=0`$.

The erasure check covers all 120 order simplices by exact midpoint
splits on grid $`60\cdot 2^{41}`$ as in [the erasure argument](selection.md#proof-of-the-erasure-tests). It uses either
a tangent below $`A_K`$ and chord above D with one affine support at all
vertices, or curvature on segments to uniform. For the latter, bound
$`I+K`$ below by $`\mu I`$ on zero-sum vectors. The program finds positive
leading principal minors of $`I+K-\mu I`$ in the basis $`e_j-e_4`$, with
$`1200000\mu`$ integral. On a cell with smallest and largest coordinates
l and h, $`\mu l\ge 2\rho h`$ then suffices by the Hessians. Determinants
are bounded by $`24(4\cdot1200000)^4`$, within the signed 128-bit range.
At zero a barycenter pair sum of zero means that pair vanishes on the
whole cell. The cell tangent skips every such pair and every zero
kernel entry.

Within a band and placement, increase $`\rho`$ and cap each new intercept
by its predecessor. Interpolate Q as functions. In the first inequality
every maximized cost has the same nonnegative edge multiplier for all
choices, hence the inequality is affine. In the second the excess over
the endpoint chord at fraction t is
$`t(1-t)(\rho_1-\rho_0)(Q_0-Q_1)\ge0`$. At fixed x combine both placements
and label permutations with the kernel weights, combining b and Q too.
The rate, credit and forecasts depend only on the band and x, with
forecasts invariant under the within-group relabelings. Both inequalities
survive this mixing. At shared endpoints use either complete band.

## Payment for arbitrary axis changes

Independently mark each index with probability $`\rho_i`$. In preliminary
order replace each observed pair by its survivor if marked and an
erasure otherwise. Let v be the current name posterior given S, earlier
marked survivors and later pairs. Before seeing S the other visible
observations are independent of this axis. The posterior on a pair jk
is $`K_{jk}(v_j+v_k)`$, absolutely continuous with respect to its actual
prior $`2K_{jk}/5`$. Thus information with S changes in mean by
$`\rho_i D(v)-A_K(v)`$, paid by $`Q(v)`$ on marked positions. In marked-first
order, preserving both internal orders, the refined f also sees
the skipped earlier pairs. Conditional Jensen pays with $`Q(f)`$.
The final information is the sum of mean $`D(q)`$ over marked indices.
This telescopes from $`I(A;S)`$ regardless of the different marking rates.

Use $`J_i=I(X_i;B,R\mid Z)`$ for the conditional redraw B at the same
loss and transcript, $`U_i=H(X_i\mid Z)-H(X_i\mid A,Z)-H(X_i\mid R,Z,D_i)`$
for survivor side $`D_i`$, and $`Y_i=H(X_i\mid E,R,Z)`$.
By the [information accounting](#information-accounting),
the first test and telescope bound

```math
1.17I(A;S)+𝔼\sum_{\mathrm{marked}}
 [J_i+.0036(c_*-Y_i)+.17U_i]\ge\sum_i1.17\rho_i e_i .
```

Indeed the first forecast contributes $`1.0036/1.17=2509/2925`$,
the second $`.17/1.17=425/2925`$, and the constant
$`.0036c_*/1.17=\ln(3)/390`$. Use $`H_i=\ln 5-𝔼 D(q)`$,
$`T'_i\le T_i`$ and the bound on the sum of $`D(q)-Q(f)`$.
All centered b terms vanish on each marked axis in mean. Multiply by
$`17/18`$ and add $`(J_i-U_i)/18\ge0`$ on each marked position. With
$`C=\ln(5/2)`$, $`\Delta=nC-Y`$, the two common information budgets for
the [late method](joint-cost.md) now give, using
[the paid prediction split](split-forecast.md)

```math
1.355\Delta+.0034(nc_*-Y)
 \ge \sum_i [\ell_i+\rho_i(1.105e_i-\ell_i)] .
```

No pointwise cancellation at a particular survivor prefix is used.
An absent pair also has zero redraw probability almost surely.

## Scalar and adverse checks

[margins.py](../checks/balanced/margins.py) bounds logs by rational atanh series with
geometric tails. The required late floor for this estimate must exceed
$`[1.355(C-c_*)-1.105\rho e]/(1-\rho)`$. Each bracket in the sum is
concave between knots because $`\rho`$ increases and $`1.105e-\ell`$
decreases, both affinely. The same holds after a constant shift of
the floor, or with a constant floor throughout a region. Checking all
endpoints, including both bands at each join, therefore gives these
outward bounds.

| Region | Largest threshold at most | Least room in late floor at least |
| --- | ---: | ---: |
| A | .000816117723049387 | .000001115017707093 |
| B | .000791704240217182 | .000008295759782818 |

In A the first extremum is at the right of band three, the second at
the right of band four. The scalar join subtracts $`1.355(C-c_*)`$ per
axis and divides by $`1.3584`$. At .00999 the threshold exceeds .00081267628,
so .000812 throughout A would be insufficient for these credits.

[early_tests.py](../checks/balanced/early_tests.py) verifies by directed logs that reversing the
sign of b at zero fails the first test on $`(9,9,14,14,14)/60`$ by at
least .0006678 even without compensation. At zero the erasure test
without Q fails on $`(0,0,1,1,1)/3`$ by more than .03147 in
$`\rho D-A_K`$. The verifier rejects a reversed bias and an uncentered one.
For a two-axis control, combine a missing edge with a relabeled .018
kernel mixing the two placements in proportions two thirds and one
third. Use a coupled first likelihood and stochastic joint reply. Both
orders and all four marking patterns are checked on 1,336 histories.
The masses, companion law and reversal factors use exact rationals.
Information and Jensen diagnostics use tolerance $`10^{-10}`$, the
latter with an illustrative convex support. The largest gain from
refinement was .05735039 nats in mean D and .03243686 in the support.

## Checking every cut

In [the integer solver](../checks/balanced/solver.hpp) use orientation
coefficient $`g=1`$. Each candidate for a particular
cut gives a pair of costs. We need the inequality for
every cut on every original edge and the same f across
all edges.

Let $`Q_0=2^{52}`$ be the integer scale, distinct from the early
compensation function. Each original edge gives 8 upper-rounded
points $`(c,d)`$, one per mask. The program
retains an upper hull, verifying by integer cross products that every
point is dominated by a retained point or chord. At a node each edge has
an interval of retained choices. Split one interval into disjoint
children, requiring both, or pass the following gate.

For one interval let $`X,Y`$ be the largest first and second components
in actual cost units. For each retained point the program uses integers
$`A,B`$ with $`A/Q_0\ge\exp((c-X)/g)`$ and
$`B/Q_0\ge\exp((d-Y)/g)`$, checked by upper bounds on the inverse logs.
For proposed positive integers $`u,v\le Q_0`$ require
$`Au+Bv\le Q_0^2`$ on **every** such point. Thus for
$`s=X+g\ln(Q_0/u)`$ and $`t=Y+g\ln(Q_0/v)`$ one has

```math
\exp((c-s)/g)+\exp((d-t)/g)\le1.
```

By the log-sum inequality $`g h_2(z)+zc+(1-z)d\le zs+(1-z)t`$
for every $`0\le z\le1`$. Multiply by $`K_{xy}(f_x+f_y)`$ and sum.
The gate checks at each site that its rounded-down budget exceeds
the sum of incident upper-rounded slopes times K by at least
$`10^{-11}`$ nats. Since f has total mass one this gives that slack
on every f and every combination in the node. Floating Newton steps
and exponential guesses are proposals only. An unresolved branch
fails the row, without asserting that the original inequality is false.

In brief, normalize to a power of two times a mantissa in $`[1,2)`$.
The table for steps of $`2^{-16}`$ uses 18 odd terms of twice atanh
with outward arithmetic at $`2^{58}`$ and tail below one unit there.
The small residual is handled by the quadratic $`z-z^2/2`$, with the
two flooring units and a cubic remainder of at most six $`Q_0`$ units.
The logarithm routine in the [early solver](../checks/balanced/solver.hpp)
requires positive integers at most $`Q_0`$. Each cell
coordinate is on the grid $`N=60\cdot2^{41}`$, so even
five times the sum of two coordinates across the five
vertices is at most $`25N< Q_0`$. A zero term is skipped.
The forecast arguments are bounded by $`10^9< Q_0`$
and proposed integer weights are checked in $`[1,Q_0]`$.

The [band data](../checks/balanced/bands.py) reach 4500
in thousandths. The [checker](../checks/balanced/all.cpp)
enforces a limit of 5000 on each absolute slope.
Since two coordinates sum to at most N and their minimum
is at most $`N/2`$, the support cost numerator is bounded
in magnitude by $`7500NQ_0< 2^{112}`$. The denominator
$`1000N`$ fits signed 64 bits. The site gates use signed
128-bit products. The hull cross products are bounded
by $`2(40Q_0)^2`$ and the log table products by $`2^{117}`$.

The [numeric check](../checks/README.md#balanced-designs)
rebuilds the forecast tables, verifies the orientations and
erasure bound, and checks the two scalar joins.
