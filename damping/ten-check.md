# A certificate over all likelihoods

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

For every coarse posterior q the proof needs predictions
that price **all** finer likelihoods f, including zeros.
Then the predictions must cover every q. Both tasks are
continuous. Run [the complete check](../checks/README.md#all-ten-edges)
with the [compressed table](../checks/ten-edges.txt.xz).
Checking the data file by itself does not certify the result.

## How to read the input

The [interval verifier](../checks/ten_angles.cpp) builds with C++17, optimization,
64-bit integers, signed 128-bit integers and the leading-zero
builtin. It reads the complete uncompressed proof on standard input.
Each line is a sequence of nonnegative decimal integers, with
a final newline required. The [strict field reader](../checks/ten_angles.cpp)
checks counts and ranges.

1. The first line has $`\epsilon,\lambda=\gamma,\eta,a`$ in
   millionths. The main parameters in order are
   3600, 100000, 170000, 24000.
2. Give a count followed by two triples $`(d,\ell,b)`$, all
   triple entries in millionths. Here d is the HH mass, $`\ell`$
   is the floor per late position and b multiplies the bias
   $`q(H)-.4`$. A point has two identical triples.
3. For each row give the [244 fields](#the-price-fields)
   at the left endpoint, then a second line with z in units
   of $`10^{-10}`$. For a nondegenerate interval append the five
   right endpoint budgets in those units to this second line.
   Every field except d and the five budgets is shared.
4. Require exit zero, exactly the intended parameters and
   count, the final COVERED line for the intended endpoints
   and no trailing data. A failed check is inconclusive about
   the proposed mathematical bound.

The eight cuts for each of ten edges and the three paired
increments on each of three LL edges give
$`8^{10}3^3=28,991,029,248`$ simultaneous choices per row and
endpoint before pruning. The price recursion never separates
the two directions of an edge. A successful box provides a
pair of prices on each edge that obeys **every** exponential
inequality in the box and all five site budgets. It can split
instead, checking both children. Thus on acceptance the
orientation entropy with coefficient $`1-\lambda`$ and the
prediction costs, including all LL increments, are paid by
$`\beta\cdot f`$ for every fine posterior f.

## Applying a row

For a redrawn pair $`u v`$, take the largest sum of the two
heights over all separating cuts,

```math
D_{uv}=\max_r (a_{u,r}+a_{v,r}).
```

All tilts vanish unless the redrawn pair is LL. On an LL
pair use z at both high names. At low x use the minimum of
$`k_{xe}`$ over endpoints $`e\ne x`$ in that pair. This set is
nonempty. Every low increment is zero or a, so the price at
the old pair bounds either possible tilt on staying in LL.
With the notation of [the estimates](other-side.md), compute

```math
N_x=\sum_{uv}p_{uv}D_{uv}\exp(-z_{x,uv}/\gamma).
```

The five entries used at an endpoint are upper bounds on

```math
\begin{gathered}
 v_x=\beta_x+\gamma(N_x-1)
 \\
 +{\mathbf{1}}_{x\in L}\frac{5(.4-d)}3 B_z
 \\
 +\ell+b({\mathbf{1}}_{x\in H}-.4)-\epsilon c .
 \end{gathered}
```

Using $`\ln N_x\le N_x-1`$ loses some sharpness and makes the
dependence on d affine. At each endpoint test the fine inequality
for **every f and every assignment**. For fixed f and assignment
the actual left side is linear in the companion weights. The
forecast probabilities and increments are unchanged. Interpolating
the right-hand budgets therefore works throughout the interval,
even if different prices prove each endpoint. A single common
permutation is chosen for both endpoints. No step conditions
the physical experiment on a label for the endpoint.

## Covering a four-dimensional simplex

Permute the two high names and three low names independently
so q is decreasing inside each group. This transports all
likelihood, height and forecast tests. The sorted set is the
convex hull of the five uniform distributions on nonempty
initial segments of **one** group at a time. Indeed positive
successive differences in a sorted probability vector,
multiplied by the length of the initial segment, give
nonnegative weights summing to one.

At each vertex u of a region round $`v\cdot u-H(u)`$ up for
each endpoint and take the larger value. A row with five
nonpositive results works on that region by entropy concavity.
The same holds if a common convex combination of rows has
five nonpositive results. At any particular q there is then
at least one row with $`v\cdot q\le H(q)`$ at the actual d.
No physical randomization is needed. The local logarithmic
test and its uniform exchange correction allow choosing
the best row given the observation.

If this fails, bisect an edge at its exact midpoint, keeping
both resulting simplices. The final algorithm ranks edges by
the sum of squared coordinate differences divided by the
corresponding sums, omitting zeros. Tangent screening can drop
any candidates. Dropping too many can cause rejection, and does
not make acceptance easier. The same applies to all caps on the
iteration count, candidate lists, depth, or node count. The
checker rejects any inexact split. It verifies that nodes equal
twice the number of single-row or mixed leaves minus one.

## Directed calculations

Write $`B=2^{45}`$ and $`P=6\cdot2^{56}`$. Probabilities in the
geometry are nonnegative integers divided by P. After exact
binary rescaling of a positive ratio to $`r\in[1,2]`$ the argument
$`u=(r-1)/(r+1)`$ lies in $`[0,1/3]`$. Sum twice the first
17 odd terms of the atanh series with downward rounding. The
tail starting at 35 is at most $`2u^{35}/(35(1-u^2))< 1/B`$.
The initial argument loses less than one unit of $`1/B`$, its
square less than two, and subsequent odd powers less than
two by the recurrence with multiplier at most $`1/9`$.
Thus the log error in units of $`1/B`$ is less than
$`2\sum_{j=1,3,\ldots,33}(1+2/j)+1< 100`$. Use the lower log of
two or that log plus 100 units according to the sign of the
power. Multiplying $`\ln(P/x)`$ from below by x and summing gives
a lower entropy. A zero coordinate contributes zero.

For $`0\le t\le1`$, evaluate the alternating degree-18 polynomial
for $`e^{-t}`$ in nested form with two bounds, each subtraction
reversing order. The polynomial is an upper bound and the omitted
tail costs less than $`1/19!< 1/B`$. This gives an upper N. For
$`B_z`$, use an upper exponential on the smaller exponent magnitude
and a lower exponential on the larger one, then the lower log of
the reciprocal ratio. A vanishing rounded denominator is rejected.
The bias uses signed ceilings. Mixture weights have denominator
65536 at every step, rounding the five current upper bounds up
again after each combination.

The geometry rejects costs with magnitude over $`110B`$.
Coordinates sum to P, so score numerators are bounded by
$`110BP< 2^{112}`$. Log rescaling doubles integers only up to $`2P`$,
and their sum stays below $`4P`$. Fixed-point normalizer products
use total weight $`3\cdot10^6`$, height at most $`4\cdot10^{10}`$,
and exponential at most B. Even the signed intermediate sums
and products in the geometry fit 128 bits. The formula for
the scalar bounds and the [separate price arithmetic](#integer-error-and-range-bounds)
do not rely on the machine's transcendental functions.

## The price fields

Each row has 244 fields in the following order.

1. Give d in millionths, from 0 to 100000.
2. Use units of $`10^{-10}`$ for the three increments on 23, 24, 34 in
   $`[0,a]`$ and the five budgets in $`[0,100]`$.
3. Give 160 positive raw weights at most $`10^{10}`$. Traverse pairs
   $`i< j`$ lexicographically on sites 0 through 4, then separating masks
   $`r=1,\dots,15`$ in increasing order. Bit x gives the side of site x.
   For each mask give survivor i with loss j, then survivor j with loss i.
   Each entry is normalized by the sum at its own loss and mask.
4. Give 75 heights in units of $`10^{-10}`$, strictly positive and at most
   2 in real units. Traverse masks first, then losses 0 through 4.

## Why acceptance suffices

Let $`Q=2^{47}`$ and $`\alpha=1-\lambda`$. For each edge the code includes
all eight separating masks. On each LL edge it uses all three increments
for each mask, paired in the order given in [the directed test](other-side.md). No comparison of
survivor likelihoods can change the opposite endpoint's paired increment.
There are $`8^7\,24^3=28\,991\,029\,248`$ assignments before grouping.

For direction x with loss e, form an upper bound on the cost as

```math
\begin{aligned}
 &(1+\epsilon)(\ln \mathrm{sum}-\ln \mathrm{raw})\\
 &\quad+\lambda(\ln 10^{10}-\ln\mathrm{heightRaw})
 \end{aligned}
```

plus the applicable increment.
Use the upper log for each positive term and the lower log for each
subtraction, including the subtraction in $`a-\eta\ln 2`$. Round up after
multiplication by the rational parameters. The budgets are rounded down.
All these bounds are integers in units $`1/Q`$.

On a nonempty interval of sorted choices, let $`C_{u,i}`$ denote the upper
cost in real units and $`M_i=\max_u C_{u,i}`$. Compute an integer
$`A_{u,i}\ge Q\exp((C_{u,i}-M_i)/\alpha)`$ for each endpoint. For
proposed integers $`1\le y_i,y_j\le Q`$, the checker requires
$`A_{u,i}y_i+A_{u,j}y_j\le Q^2`$ on **every** choice u in the interval.
Hence the two exponentials of actual costs minus prices, divided by
$`\alpha`$ in the exponents, sum to at most one for prices
$`L_i=M_i-\alpha\ln(y_i/Q)`$ and similarly for j. Increasing the prices by
outward rounding preserves this. Nonnegativity of relative entropy against
the normalized pair gives

```math
t c_{u,i}+(1-t)c_{u,j}+\alpha h(t)\le t L_i+(1-t)L_j
```

for every $`t\in[0,1]`$, including endpoint limits. Multiplication by
$`K_{ij}(f_i+f_j)`$ also covers the null case. At each site sum the
rounded prices with exact K numerators $`3d`$, $`400000-d`$, $`200000+d`$
for HH, HL, LL over 1200000 using the input integer d. Certify only
when all five sums fit their budgets.

The root box contains every choice. Every split is checked to divide one
interval into two disjoint nonempty intervals with its full union.
Recursive success requires both children. This proves coverage by
induction, even when the proposed split or hull is poor. A hull is used
only to propose a pair and a split. The complete coefficient table
survives hull reduction. A bounded, damped Newton step revises the five
trial weights. A numerical rejection, 48-step stopping rule or million-node
limit has no power to certify.

## Integer error and range bounds

For $`0\le x< 1`$ the tail of $`2\mathop{\mathrm{atanh}}\nolimits x`$ from odd power m is
at most $`2x^m/(m(1-x^2))`$. For the table $`\ln(1+j/256)`$ the argument is
$`j/(512+j)\le1/3`$, and the tail for $`m=33`$ is below $`1/Q`$. Factor an
integer $`n\in[1,Q]`$ into a power of two and a mantissa in $`[1,2)`$.
Round the mantissa down to the table grid. The remaining ratio has
atanh argument at most $`1/513`$, so the tail from $`m=5`$ is below $`2/Q`$.
All powers and sums use directed integer operations. The price logarithm
uses $`(47-\lfloor\log_2 n\rfloor)\ln 2`$ rounded up minus a mantissa
logarithm rounded down.

For a nonnegative exponent magnitude v, let H be the upper integer bound
on $`Q\ln 2`$. If $`Qv\ge47H`$, use $`1/Q`$ as an upper bound on $`\exp(-v)`$.
Otherwise write $`\lfloor Qv\rfloor=kH+r`$, where $`0\le k< 47`$ and
$`0\le r< H< Q`$. Then $`\exp(-v)\le2^{-k}\exp(-r/Q)`$.
The degree-16 Taylor polynomial bounds the latter exponential from above.
In its nested evaluation $`s\gets 1-(r/Q)s/j`$ for $`j=16,\dots,1`$ starting
at one, even j round the product and quotient up, odd j round them down.
Each subtraction reverses the bound. The last result and the final binary
division round upward. Every intermediate s lies in $`[0,1]`$.

The largest raw sum is $`4\cdot10^{10}< Q`$. Raw log magnitudes are below
25, cost magnitudes below 77 and price magnitudes below 111 including
rounding. These coarse bounds follow also from binary reduction with
$`\ln 2< 0.694`$ and at most 35 whole powers of two on raw inputs.
Even the largest table product $`256Q`$ fits signed 64 bits. Coefficient
products and signed hull areas have magnitude at most $`2Q^2`$.
Products of costs by parameter numerators use signed 128 bits.
Each K row sums to one, so even the scaled surplus numerator is below
$`212\,Q\cdot1200000\cdot10^{12}< 2^{116}`$. All negative ceilings use
signed division toward zero, and right shifts are on nonnegative values.
The input has 41,880 endpoint cases. The iteration and node limits keep their sums below $`2^{53}`$.

## How the forecasts were found

The trial variables were log weights for the forecasts,
heights, tilts and five budgets. At fixed placements use
the derivative of the orientation entropy on the directed
edge xy, proportional to $`\ln((f_x+f_y)/f_x)`$. Alternate
changes to the most expensive placements with improvements
to f. When a group of alternatives fails the exponential
test, use the expensive fine likelihood as another active
constraint. The endpoint fits share the probabilities
and the tilts. The rounded budgets are tested at both d
values on every assignment.

The region of one proposed cost vector v is
$`H(q)\ge v\cdot q`$. This is a relative entropy ball about
the normalized vector $`\exp(-v)`$ of radius
$`\ln\sum_x\exp(-v_x)`$. A numerical convex hull located
corners of the lower envelope that still needed forecasts.
A final search removed redundant proposals. The use of
a hull for discovery is separate from the integer proof.
The check uses the full input of 20,940 rows at both
endpoints. The following second verifier uses a different
treatment of the alternatives.

## A second check of the prices

An additional [integer program](../checks/ten_rows.cpp)
checks the five row budgets independently at scale $`2^{52}`$.
It drops an edge choice only after checking domination by
a retained point or by an upper-hull chord with integer
cross products. Nonnegative endpoint masses make such
domination sufficient. For each remaining group it uses
the same log-sum criterion. For a proposed exponential
upper numerator A on direction cost C relative to maximum
M, it checks

```math
9\,\overline{\ln(Q/A)}\le10(M-C)
```

in common units, where $`Q=2^{52}`$ on this pass.
The upper logarithm uses a table at spacing $`2^{-16}`$
on $`[1,2]`$, powers of two and the quadratic expansion of
the residual logarithm with a cubic error. Each proposal
must pass every remaining half-plane and all five site
budgets. Failure to prove one box requires further
splitting or a failed result. This check demands surplus
at least $`10^{-11}`$ nats. On the reference build it
checked 44,415,868 leaves, recovering from four rejected
floating proposals. The first verifier separately certifies
the prices and the full space of q.
