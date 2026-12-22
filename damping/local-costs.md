# Certifying a joint forecast and its prices

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

[The price verifier](../checks/balanced/costs.hpp) checks (1) and (2) of
[the joint prediction](joint-cost.md) for all supplied rows.
[The driver](../checks/balanced/costs.cpp) is called by [the complete check](../checks/README.md#balanced-designs).
The compatibility of that list with the [geometric proof](ball-test.md)
is checked by [a separate wrapper](../checks/balanced/covers.py).

## Input and output

For in-process calls include `costs.hpp`. The public interface uses arrays
of `costs::I` (signed 64-bit integers). Construct a
`const costs::Verifier verifier(params, K, ell, h)` once per header.
Call `auto r = verifier.check(fields)` with each `costs::Fields` row.
The verifier stores copies of the header data. The call uses no shared
writable state. Accept only `r.ok`. Invalid inputs can throw.

The driver expects one header and at least one row. Give decimal integers
with optional leading minus signs separated by ASCII whitespace on each
line, at most 16383 bytes before the required newline, and at most 100
million rows. The 21 header entries are as follows.

| Field | Count | Units | Conditions |
| --- | --- | --- | --- |
| `costs::Params` | 5 | millionths | In order $`0<\epsilon\le 1`$, $`0<\lambda< 1`$, $`0<\gamma\le 1`$, $`0\le\eta\le 1`$, $`a=0`$ or $`0< a<\eta\ln 2`$ |
| `costs::Kernel` | 10 | $`1/1200000`$ | Lexicographic edges $`i< j`$ on sites 0 through 4, nonnegative with row sums one |
| `ell` | 1 | billionths | $`[-10,10]`$ |
| `costs::H` | 5 | billionths | Each in $`[-10,10]`$, sum zero |

The strict test on positive a uses a lower bound on $`\ln 2`$.
The 219 row entries all have units $`10^{-10}`$.

| Field | Count | Conditions |
| --- | --- | --- |
| v | 5 | Each in $`[-100,100]`$ |
| c | 160 | Each in $`[-80,80]`$. For each edge $`i< j`$ in order, traverse masks $`1\le r\le 15`$ with different bits i and j, in increasing order. Give survivor i first and survivor j second on each mask. |
| z | 50 | Each in $`[-20,20]`$. For each survivor site in order, traverse all ten second edges in order. |
| t | 1 | $`[0,a)`$ for positive a, otherwise zero |
| k | 3 | On 23, 24, 34 in order, each in $`[0,a]`$ |

The driver prints `OK index nodes steps surplus` on success. The last three
values are `r.nodes`, `r.steps`, `r.surplus`. The surplus is a lower bound
on the remaining budget over sites and leaves in units of $`10^{-12}`$. The
driver prints `NO index` and stops with exit 1 on an unproved row. Use
`--screen` to continue after NO, still with final exit 1 if any failed.
Malformed input stops with exit 2. Require exit 0 and match
`SUMMARY rows failures nodes steps` to the independently expected row count.
A lost suffix of complete lines is invisible to the parser.

On failure `r.reason` explains the stopping condition. For a failed pricing
proposal, `r.excess` estimates the excess in (2) at `r.f` with weights
renormalized to sum one. The stored f has maximum one. The ten
`r.representative` entries encode $`3r+m`$ for increment index m and mask r of the maximizing
assignment in that branch. Index 0 uses the common k on LL or zero on
other edges. Index 1 puts a on the smaller LL site and $`a-\eta\ln 2`$ on
the larger, and index 2 reverses these. No estimate is provided on a node
limit or an exponential outside the supported range. These diagnostics do
not establish a converse.

## From the row to outward bounds

Internal integer scale is $`Q=2^{54}`$. The following quantities are
described in real units. For $`s>0`$ define

```math
F_s(y)=m+s\ln\sum_i\exp((y_i-m)/s),\qquad m=\max_i y_i.
```

This function increases in each coordinate. At the supplied upper inputs
use their exact maximum, upper bounds on the decaying exponentials, and
an upper bound on the resulting logarithm. This gives an upper value of
$`F_s`$ even when the largest term changes under rounding.

For each second edge b and each of its eight separating masks r, evaluate
$`F_{1+\epsilon}`$ on the upper values of $`-(c_{xe(D),r}+z_{x,b})`$ in each
side D. The endpoint $`e(D)`$ is the unique endpoint of b outside D.
Evaluate $`F_\lambda`$ on the resulting two numbers. The maximum of these
eight upper values is the chosen shift $`s_b`$. The unrounded expression
for each mask was $`\lambda`$ times the logarithm of its left side in (1).
Adding $`s_b`$ to all five z on b subtracts $`s_b`$ from this expression, so
every mask satisfies (1). The procedure includes zero-mass edges.

For (2) use the actual $`p_b=K_b/(5/2)`$, with denominator 3000000.
On a second LL edge use t for a high site and the least applicable
$`k_{xe}`$ over endpoints different from the current low site. Else use
zero. Denote this deduction by $`d_{x,b}`$. The exponential charge at x is
an upper value of

```math
\gamma N_x=\sum_b \gamma p_b
     \exp((z_{x,b}+s_b-d_{x,b})/\gamma).
```

Use the upper shifted argument including the selected $`s_b`$. At nonzero t
avoid cancellation by writing $`R(u)=(1-\exp(-u))/u`$ and using

```math
B_t=\eta[\ln a-\ln(a-t)+\ln R(a/\eta)-\ln R((a-t)/\eta)].
```

Use upper log values on additions, lower on subtractions, with the ratio
rounded in the same directions. At zero t set $`B_t=0`$. Form a **lower**
budget by rounding $`v_x-\ell-h_x+\gamma`$ and
$`\epsilon(5/6)\ln 3`$ down and subtracting upper values of $`\gamma N_x`$
and, at low sites only, $`B_t\sum_{e< 2}K_{xe}`$.

## All assignments and all site laws

Compare the [earlier orientation test](ten-check.md#why-acceptance-suffices).
Upper costs $`C_{u,i}`$ on edge $`ij`$ are c plus the paired increment for
choice u, with both terms rounded up. Use the lower log bound in
$`a-\eta\ln 2`$. The same cut r is used in both orientations. With
exchange the root contains $`8^7\cdot 24^3`$ simultaneous assignments, including
all three pairs of increments on every LL mask. Without exchange use
eight masks per edge and no increments.

Each node groups a nonempty interval of choices on each edge. For an
edge let $`M_i=\max_u C_{u,i}`$ over the current interval and
$`\omega=1-\lambda`$. Compute integers
$`A_{u,i}\ge Q\exp((C_{u,i}-M_i)/\omega)`$, likewise for j. For proposed
integers $`1\le y_i,y_j\le Q`$ check

```math
A_{u,i}y_i+A_{u,j}y_j\le Q^2
```

for **every** choice in the interval. Thus the two exponentials of costs
minus prices divided by $`\omega`$ in the exponents sum to at most one, for
prices $`L_i=M_i-\omega\ln(y_i/Q)`$ and likewise for j. Rounding each price
up preserves this. Nonnegativity of relative entropy against the
normalized pair implies

```math
t C_{u,i}+(1-t)C_{u,j}+\omega h(t)
 \le tL_i+(1-t)L_j,\qquad 0\le t\le1,
```

where h here is binary entropy. Take $`t=f_i/(f_i+f_j)`$ and multiply by
$`K_{ij}(f_i+f_j)`$, interpreting null terms continuously. For each site the
sum of rounded prices weighted by exact K must fit its lower budget.
This proves (2) throughout a certified node.

**Zero-weight control.** On a missing original edge the weight
in (2) is zero. In the enlarged proof a proposal from the
floating search could fail to meet an unused half-plane.
The proposal there is now $`y_i=y_j=Q/4`$, independent of the
search state. Both normalized coefficients are at most Q.
The integer test still checks every half-plane and the
common shifts of (1) are unchanged. The guard against an
infeasible proposal on a zero-weight edge is still active.

A split divides one interval into two nonempty parts with the same union.
Both children must pass. Induction proves coverage. Floating proposals
use a hull of coefficient pairs and damped Newton iterations in log f.
At a binding vertex the split is chosen near the midpoint between the two
active values of $`C_{u,i}-C_{u,j}`$ to keep similar choices together.
Neither the hull nor the split heuristic discards a choice. Only exact
integer checks can certify leaves. A 48-step limit per node, a million-node
limit per row or a positive estimated excess can prevent certification.

## Directed arithmetic and ranges

For $`0\le x< 1`$ the tail of $`2\mathop{\mathrm{atanh}}\nolimits  x`$ from odd power m
is at most $`2x^m/(m(1-x^2))`$. To tabulate $`\ln(1+j/256)`$ use
$`x=j/(512+j)\le1/3`$. The tail from $`m=33`$ is below $`1/Q`$.
To bound $`\ln(n/Q)`$ for $`1\le n\le5Q`$, factor out a binary exponent and
round the mantissa in $`[1,2)`$ down to this grid. The remaining ratio has
atanh argument at most $`1/513`$, so the tail from $`m=7`$ is below $`1/Q`$.
Use directed integer products and quotients, adding one tick on the
upper side for each tail. The binary exponent multiplies the table
enclosure for $`\ln 2`$, reversing its endpoints for negative powers.

Let L and H bound $`Q\ln 2`$ from below and above. For $`v\ge0`$ use $`1/Q`$
as an upper bound on $`\exp(-v)`$ if $`Qv\ge54H`$. Otherwise write
$`\lfloor Qv\rfloor=kH+r`$, $`0\le r< H`$. Then
$`\exp(-v)\le 2^{-k}\exp(-r/Q)`$. Use the degree-16 Taylor upper polynomial
at $`r/Q`$. In nested evaluation $`s\gets1-(r/Q)s/j`$ from $`j=16`$ to 1,
starting at one, round the subtracted term up at even j and down at
odd j. Each subtraction reverses the bound. Round the final binary
division up. For $`\exp(v)`$ with $`v>0`$ and positive kernel mass, require
$`Qv\le60L`$. Set $`j=\lceil\lceil Qv\rceil/L\rceil`$. An upper bound is
$`2^j\exp(-(jL-\lceil Qv\rceil)/Q)`$, evaluated by the preceding method.
A zero kernel mass has zero charge without this exponent restriction.

The function $`R(u)=\int_0^1\exp(-us)\,ds`$ decreases for $`u\ge0`$.
Use the rounded-down argument for its upper bound and rounded-up for
its lower bound. The alternating series $`1-u/2!+u^2/3!-\cdots`$ gives
upper degree 16 and lower degree 15. Evaluate the same recurrence ending
at $`j=2`$, starting at 17 for the upper polynomial and 16 for the lower,
reversing direction at each subtraction. All polynomial iterates stay
in $`[0,1]`$.

The shifted inner inputs have magnitudes at most 100 before the log sums.
The two log sums add less than 4 in total. Their internal differences
are below 205 and the shifted exponential arguments before division by
$`\gamma`$ have magnitudes below 125. The penalty is below 24 since
$`R`$ decreases and $`a/(a-t)\le10^{10}`$ for positive a. The verifier refuses
a site charge above 240. Thus the absolute budgets are below 385, directed
cost magnitudes below 81 and price magnitudes below 119, including rounding.
The sums of two cost contrasts are below 324 in magnitude. These quantities
times Q and the largest table product $`256Q`$ fit signed 64 bits.

The largest positive exponential before weighting is at most $`2^{60}Q`$.
Before multiplying by a kernel and gamma numerator, check against the
remaining charge using division. The accumulator never exceeds
$`240Q\cdot 10^6\cdot3000000< 2^{104}`$. Coefficient products and hull areas
are bounded by $`2Q^2`$. The scaled surplus numerator is below
$`504Q\cdot1200000\cdot10^{12}< 2^{124}`$. These computations and parameter
products use signed 128 bits. All right shifts are on nonnegative integers.
Signed ceilings use division toward zero on negative numerators. Node and
step totals stay below $`2^{53}`$ under the row cap.

## Bounded checks

[test_costs.py](../checks/balanced/test_costs.py) and [bounds_test.cpp](../checks/balanced/bounds_test.cpp)
exercise 46 malformed streams, in-memory extreme integers, all ten
half-plane checks including a zero edge, all site budgets, a successful
split, and a pair of rows bracketing an analytic uniform-site threshold.
The 80-digit decimal controls cover 1334 logs, 1172 decays, 949 weighted
exponential charges, 332 values of $`B_t`$, and independent direct formulas
for all shifts, budgets and 1440 directed prices on six rows. Largest
observed budget rounding loss on these controls was $`8.914\times10^{-10}`$
nats, at $`\gamma=10^{-6}`$. This is a sample, without a uniform precision
claim.
