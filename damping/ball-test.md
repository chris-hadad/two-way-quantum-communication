# A directed test for the positive Euclidean ball

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

[ball.cpp](../checks/balanced/ball.cpp) checks the geometric condition in
[the mixture proposal](split-forecast.md) for $`d=2`$.
For all $`w\ge0`$, including the boundary, the required inequality is

```math
\max_{v,\pi}\sum_i w_i\exp(-v_{\pi(i)}/2)\ \ge\ \|w\|_2 .
```

The caller must verify the final price list and justify every permutation
in the selected mode for the underlying problem. This test alone makes
no claim about the probabilistic mixture argument or the physical rates.

| Mode | Independent permutation groups |
| --- | --- |
| `A` | 01 and 234 |
| `B` | 01 and 34, with site 2 fixed |
| `U` | All five sites together |

## Replay

Use the [complete check](../checks/README.md#balanced-designs).
[The wrapper](../checks/balanced/covers.py) reads the same rows that pass
the local proof, extracting the first five fields and
prefixing the count. The two lists use A and B. The
fully symmetric mode is used in controls.

With no path the checker reads standard input. Give an ASCII count from
1 to 1,000,000 and then exactly that many lines of five signed decimal
integers in site order. The units are $`10^{-10}`$ and $`|v_i|\le100`$.
Use spaces or tabs between fields. Each line must end in LF or CRLF.
No trailing data are allowed.

Require exit zero, the intended count, mode and data, and the exact
final line `COVERED d=2 mode B (conditional on prices and symmetries)`
with the selected mode in place of `B`. The optional `--point` accepts
five nonnegative integer weights with positive sum at most $`2^{56}`$.
Success there ends in `POINT ONLY`. Exit 2 with `UNCOVERED` identifies
a rigorously omitted ray after a fresh scan over **all** rows.
Exit 1 with `UNRESOLVED` includes invalid input, an uncertain point,
and exhaustion of any search limit. Set `--limit N` to lower the
default cap of 500,000,000 cells. Progress goes to standard error every
$`2^{20}`$ visits. An interrupted run gives no whole-cover certificate.

## Why the check suffices

Sort the weights decreasingly inside each group and each row of prices
increasingly inside the same groups. This pairs the largest exponentials
with the largest weights, maximizing the dot product by rearrangement.
Ties cause no restriction. The resulting cone has five generators, the
indicators of each nonempty initial segment of one group at a time.
Indeed, successive differences of the sorted weights, appending a zero
per group, are the nonnegative generator coefficients.

For each row put $`b=\min(0,\min_i v_i)`$, $`D=\exp(b/2)`$ and
$`A_i=\exp((b-v_i)/2)`$. Then $`D>0`$ and all six entries are at most one.
The sign of $`A\cdot w-D\|w\|_2`$ is the sign of the original row margin.
The checker accepts a cell only when one row or a **common** weighted
average of rows has nonnegative scaled margin at each of its five rays.
All mixture weights are nonnegative integers with positive sum. The
triangle inequality extends the result to every nonnegative combination
of those rays. At each point at least one original row must therefore
have nonnegative margin. Different rows can work at different points.

If a cell needs splitting, replace either of two rays by the same
positive integer combination of the two, reduced by their gcd. After
normalization to coordinate sum one this is an interior point of the edge.
Both children are required. The checker also requires that total visits
equal twice the accepted leaves minus one. The depth cap is 180.

A five-constraint primal linear program
suggests weights. The splitter ranks squared distances of approximately
unit rays, favoring pairs with large dual weights. A spherical cap around
$`A/\|A\|_2`$ and apparent dominance by other rows screen candidates.
Floating decisions can lose a proof. Only the directed comparisons in
`works` can accept a leaf.

## Integer enclosures

Take $`M=10^{10}`$ and $`Q=2^{61}`$. The only needed exponential is
$`\exp(-t/(2M))`$ for $`0\le t\le200M`$. Double the denominator at most
seven times to get $`x\in[0,1]`$. Starting at one, apply
$`h\gets1-xh/j`$ for $`j=20,19,\ldots,1`$, reversing bounds at every
subtraction and rounding outward at scale $`Q`$. This evaluates the
degree-20 Taylor polynomial. The omitted alternating tail reduces the
value by at most $`1/21!< 1/Q`$. Subtract one unit from the lower bound
and clip at zero. Square outward once for each denominator doubling.
At $`t=0`$ both bounds are exactly one.

Use the lower endpoints for $`A`$ and the upper endpoint for $`D`$.
In each mixture divide by the sum of the integer weights, rounding
the five left coefficients down and the right coefficient up. An
integer ray of sum $`T`$ in $`[1,2^{56}]`$ is multiplied by
$`\lfloor2^{56}/T\rfloor`$ to improve precision. For this expanded ray
$`r`$, form $`n=\sum r_i^2`$ exactly. A floating guess and an integer
Newton step, or binary search, give $`z`$ subject to the mandatory test
$`z^2\le n<(z+1)^2`$. Compare the integer dot product against the upper
right coefficient times $`z+\mathbf1_{z^2< n}`$.

In a point diagnostic the checker recenters each row using the minimum
over **positive-weight** sites and zero, since other coefficients do
not contribute. The printed interval encloses the maximum of these
scaled margins divided by $`\sum_i w_i`$. It uses both directed sides,
including the lower norm for rejection. The row number, starting at 1,
attains the largest computed upper endpoint. Only a strictly negative
upper endpoint certifies a hole.

Every exponential denominator times $`j`$ is below $`2^{46}`$. The largest
Horner product is at most $`200MQ`$, and outward square numerators are
below $`Q^2+Q`$. At most five weights of size at most $`10^{13}`$ give
numerators bounded by $`5\cdot10^{13}Q`$. For $`L=2^{56}`$ the norm square
is at most $`L^2`$, and each directed dot product or norm product is at
most $`LQ`$. These and the bracket comparisons fit signed 128 bits.
Before splitting, at most one of the two ray sums grows by powers of
two, always from below two thirds of the other sum. Thus both balanced
sums are at most $`4L/3`$, and their tripled values and unreduced addition
fit signed 64 bits. Every child must pass the ray limit again.

## Controls

[fixtures.py](../checks/balanced/fixtures.py) checks malformed, changed and incomplete
data, unauthorized permutations, a necessary mixture, an interior edge
hole, a cell limit and a point too close for a definite answer.
It compares 48 point intervals with 90-digit arithmetic enumerating all
12, 4 or 120 permutations.

For an analytic threshold, give each site a turn at price zero, with
all other prices $`c`$. On a ray with the $`k`$ largest entries equal to one
and all others zero, the best score is $`1+(k-1)\exp(-c/2)`$ against
$`\sqrt k`$. This list is fully permutation invariant. The same maximizing
row works on all five prefixes in the fully sorted cone. The tightest
condition for $`k>1`$ occurs at $`k=2`$, so the adjacent input integers
17627471740 and 17627471741 must pass and fail respectively.
