# Covering all four likelihoods

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#short-bank)

[Four-quadrant theorem](quadrant-table.md) ·
[Run the checks](../checks/README.md#short-bank)

The [C++ checker](../checks/short-bank/quadrants.cpp) starts
with four faces of the unit cube in four dimensions. Each
face fixes one entry of b to one. This covers every nonzero
column after rescaling. For each of the [three modes](quadrant-prices.md)
it checks 15, 10 and 20 cut type pairs for class sizes
$`(2,2),(1,1),(1,2)`$ respectively. At equal sizes we can transpose the
table and exchange axes because every price and domain is
preserved. At mixed sizes the cut pair is ordered.

## Why a small table suffices

Record the classes on both endpoints of each axis, smaller cut
side first. Keep every assignment with positive class counts
on those sides. There are at most 16 such assignments, called
terms. Each has four orientations.

A forecast row records the two survivor sides and the two
loss classes. Fix an actual loss in this row. A term compatible
with the loss has as many possible survivors as the product
of the corresponding class counts on the survivor sides.
Give every such survivor the proposed weight for the term
and orientation. Normalize in the row using those multiplicities.
Thus all histories at a given loss use one distribution. The
price inequality is checked separately on each term, so the
preparation need have no symmetry.

The [Python check](../checks/short-bank/quadrants.py) goes back
to the original names. For each size pair it checks 25,600
labeled combinations of word, reply and orientation, including
the row multiplicities and the two coefficients of the line
price. It also checks the signed coefficients on all 100 words.

## Two ways to accept a box

First try the analytic cases for
[domains, aligned cuts and nearly constant columns](quadrant-prices.md#the-first-three-cases),
[small entries](quadrant-small.md) and
[singleton colors](quadrant-singleton.md). On other boxes the
checker tries two tests.

**Linear test.** A single forecast can work on the entire box.
With it fixed, subtract four times the adjusted price from the
sum of the four corner costs. The difference is linear in the
entries of b. Maximize each term by choosing its endpoint
according to the sign of its coefficient. Accept only if the
maximum is nonpositive on every crossing rectangle.

**Vertex test.** Hold the weights $`w_A`$ fixed and interpolate
the homogeneous entropy from the vertices. Allow different
forecasts at different vertices. At every vertex add to the
left side of the four-corner test the following charge for
**each occurrence** of an entry in $`[l,l+h]`$, even when its
value at that vertex is zero.

```math
       p(l,h)=\begin{cases}
           h^2/(8l)& l>0,\\
           3h/8& l=0.
       \end{cases}
```

Indeed each loss row contributes $`z\ln z`$ of the row sum
minus the sum of this function on the cells. The convex row
term lies below the interpolant. For each cell factor out
$`w_A/4`$, since the scaling adds only a linear term. The chord
gap at z on a positive interval is at most
$`(z-l)(l+h-z)/(2l)\le h^2/(8l)`$ since the second derivative
is at most $`1/l`$. On an interval starting at zero, maximize
$`z\ln(h/z)`$ to get $`h/\exp(1)\le 3h/8`$.
Use the product of the four interval interpolation weights.
The adjusted price interpolates exactly. Hence the vertex
inequalities imply the required entropy bound throughout.

If neither test succeeds, bisect a longest free edge and cover
both halves. An uncovered box stops the run with failure.

## Integer acceptance

Floating point proposes forecasts. To accept one, give each
entry an integer weight from 1 to $`2^{50}+1`$ and recompute
the row sum with multiplicities. Both weights and sums fit
below $`L=2^{56}`$ since a box has at most 16 names.

To bound $`L\ln(z/L)`$, double z to $`L\le z'\le2L`$. For the
scaled logarithm at $`z'`$ use

```math
  2L\sum_{k=1,3,\ldots,35}\frac{t^k}{k},\qquad
     t=\frac{z'-L}{z'+L}\le\frac13 .
```

Round t, its square, successive odd powers and each quotient
downward on the L grid. The initial t loses less than one
unit, the square less than two. Each new power loses at most
one ninth of the previous error plus three units, hence less
than five. With division and summation the loss is below
$`2\cdot18\cdot6`$ units. The omitted tail is below one unit
by the bound $`9L/(4\cdot37\cdot3^{37})`$. Adding 256 units
therefore bounds the value above. Reverse the rounding on
subtracted multiples of $`\ln2`$.

Bound the log costs and chord charges above, and the prices
below. For example, use $`\beta=\ln2-2\alpha`$ with a lower
bound on $`\ln2`$ and an upper bound on $`\alpha`$. Subtract
one grid unit after signed division for the adjustment.
The series products are at most $`L^2`$. With likelihood grid
denominator $`2^{18}`$, the largest chord numerator is at most
$`2^{36}L+2^{21}`$. The signed 128-bit calculations use
overflow traps.

Python uses rational arithmetic. For logs it takes the same
odd series through degree 63, with tail below $`10^{-30}`$
before restoring powers of two. For exponentials with
$`|x|\le1/4`$ it sums through degree 12 and bounds the remaining
absolute terms geometrically at ratio $`1/56`$ starting at
degree 13. This checks the constants and all 542 exponential
moments in the near-constant case.

## A complete run

Here are the terminal box counts in one run. Proposal rounding
can change the subdivision. This run closed 56,795 boxes,
including 11,080 by the linear test and 38,420 by the vertex
test. Coverage requires successful completion on every face.

| Sizes | Mode | Linear | Vertex | Max depth | Cases 1 through 8 in order |
| --- | ---: | ---: | ---: | ---: | --- |
| 2, 2 | 0 | 959 | 3252 | 21 | 281, 20, 28, 0, 0, 100, 0, 0 |
| 2, 2 | 1 | 890 | 3255 | 24 | 433, 20, 48, 0, 6, 64, 0, 0 |
| 2, 2 | 2 | 1361 | 4714 | 24 | 918, 297, 51, 102, 6, 61, 0, 0 |
| 1, 1 | 0 | 951 | 5481 | 18 | 247, 0, 118, 0, 0, 0, 6, 0 |
| 1, 1 | 1 | 895 | 3413 | 21 | 770, 0, 64, 0, 0, 0, 6, 0 |
| 1, 1 | 2 | 784 | 4358 | 24 | 2036, 0, 127, 0, 0, 0, 8, 0 |
| 1, 2 | 0 | 1009 | 5086 | 18 | 266, 16, 88, 0, 0, 0, 4, 3 |
| 1, 2 | 1 | 2128 | 4556 | 21 | 396, 16, 35, 0, 0, 88, 4, 3 |
| 1, 2 | 2 | 2103 | 4305 | 21 | 414, 16, 34, 0, 0, 88, 4, 3 |

## The original histories

For a separate test use five likelihood columns in quadrant
order 00, 01, 10, 11, all divided by 28.

```math
 (12,0,0,2),\ (1,8,9,1),\ (6,4,4,3),\
 (4,5,5,4),\ (5,11,10,18).
```

At equal sizes the difference numerators are 14, −15, 1, −2
and 2. Give word i weight $`1+(i\bmod 7)`$ in lexicographic
order from zero. At answer s, also from zero, put half the reply
mass uniformly on all legal choices and half on choice
$`(17i+11s+2)\bmod64`$. Order cuts by smaller side size and
then lexicographically before forming the ordered pairs
and restricting to legal choices. On each axis use the first
d or e names as class 0.

The check reconstructs all positive histories and groups by
loss, answer and cut pair. The yields below are diagnostics
rounded to 12 places. Transposing the four quadrant entries
of every answer while holding the preparation and reply fixed
tests the two different off-diagonal probabilities.

| Class sizes | Positive histories | Yield in nats |
| --- | ---: | ---: |
| 2, 2 | 115712 | 0.818109153292 |
| 2, 2 transposed | 115712 | 0.818281089128 |
| 1, 1 | 119808 | 0.851355011054 |
| 1, 2 | 116736 | 0.835066962781 |

The same code checks exact uniformity on the balanced equality
example. On the [red and blue example](quadrant-table.md#why-the-answers-must-be-considered-together)
it checks both strict inequalities on red's excess by rational
log bounds. The red excess is about 0.0200836 nats and the total
yield about 1.015799 nats.
