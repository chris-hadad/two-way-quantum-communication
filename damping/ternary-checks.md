# Counting and checking the grids

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#ternary)

[The bit table](ternary.md) · [Run the checks](../checks/README.md#ternary)

The calculation starts from the 25 cell positions. It generates
the grids and cut pairs on each full run. There is no downloaded
list of favorable cases or precomputed set of weights.

## Exactly one representative

Permute the five rows and five columns independently and allow
transposition. Exchanging labels 0 and 2 preserves the whole
interval because exchanging reports also replaces $`t`$ by
$`1-t`$. Thus we may choose representatives once for the
whole family. We still test **both** halves of the interval.

[The enumerator](../checks/ternary/sweep.cpp) reads each row as
a base-three integer and builds sorted five-row tuples. Require
the least tuple under every column permutation followed by
sorting. A prefix already beaten by such an operation can be
discarded. Adding the remaining transformed rows can only make
the transformed prefix smaller or leave it unchanged.

To test minimality against a candidate tuple, look at the least
ordering of each row under column permutations. Reject if any
beats the candidate's first row. Otherwise only permutations
sending some row to that first row can improve the tuple. Test them all. On a
complete tuple also compare with the transpose, label exchange
and their combination, each allowing all column permutations
and row sorting. This retains the unique least tuple in each
orbit.

An [independent count](../checks/ternary/controls.py) averages
fixed grids over the 57,600 group elements. Count middle cells
by the exponent of x. A position cycle of length j contributes
$`x^j+2`$, except that an odd cycle with label exchange contributes
only $`x^j`$. Indeed the two extreme labels would have to alternate
around such a cycle. Multiply over cycles and average. Both
calculations check all 26 counts, with total 16,233,870.

The enumerator removes grids using at most two labels. It also
builds every union of quadrants for each of the 100 balanced
cut pairs. A completion at zero is neutral exactly when the
support of label 2 belongs to this list. At one use the support
of label 0, since the list is closed under complements. If
either qualifies, test constancy of the three labels themselves
on every balanced partition. A neutral label grid would have
both completions neutral. Removing 4,520 grids with at most two
labels and 11 further neutral grids leaves 16,229,339.

## What reaches the second calculation

A row cut is specified by its smaller side, of size one or two.
The $`15^2=225`$ cut pairs include all 64 legal choices per
rectangle. The [separate-weight code](../checks/ternary/fallback.cpp)
constructs them afresh. For every loss it checks that compatible
rectangles give exactly the opposite quadrant, with no duplicate
survivor.

Each of the first nine passes lists the representatives still
requiring a proof at its [knot](ternary-intervals.md). The tenth
lists those with at least one neutral completion. These passes
apply only to the 16,229,339 remaining representatives.

| Stage | Knot × 32 | Grids listed |
| ---: | ---: | ---: |
| 0 | 1 | 19,363 |
| 1 | 4 | 8,618 |
| 2 | 8 | 4,182 |
| 3 | 12 | 1,450 |
| 4 | 16 | 656 |
| 5 | 20 | 472 |
| 6 | 24 | 647 |
| 7 | 28 | 1,261 |
| 8 | 31 | 4,853 |
| 9 | Endpoints | 21,950 |

[The driver](../checks/ternary/verify.py) checks each complete
output against its SHA-256, then forms the sorted union. Each
25-digit word has a ten-bit mask indicating exactly which lists
contained it. The second calculation checks all 28,436 distinct
words, recomputes both endpoint classifications and verifies
the endpoint bit. There are 21,975 neutral completions. Every
listed word must pass the [full interval test](ternary-endpoints.md).
For a representative in the tested set absent from this full
union, all nine interior credits and both deterministic credits
apply, so all ten tangent intervals work.

Absence from a single list certifies its credit only for a
representative in the tested set and the exact full interior
pass at the required knot. If reaching the representative
exchanged the extreme labels, look up the reflected knot
$`1-t`$. A sample or a search for the original, possibly
noncanonical, grid cannot certify a credit.

## Arithmetic

For $`1\le v\le2`$ put $`y=(v-1)/(v+1)\le1/3`$. Both calculations
use

```math
 0\le\ln v-2\sum_{j=1,3,\ldots,31}\frac{y^j}{j}
       \le\frac{2y^{33}}{33(1-y^2)} .
```

The tail costs less than one unit even at scale $`2^{40}`$.
Floor the scaled first power and each update by the square of y.
Even when y itself is rounded down, a power error below two
units remains below two. The preceding error contributes at most
$`2/9`$, the two rounded factors at most $`2/3`$ and the final
floor less than one. Flooring each division by j before doubling
therefore loses less than $`2\cdot16\cdot3+1=97`$ units including
the tail. We allow 100 per series.

**Common weights.** For the
[monotone test](ternary-forecasts.md#a-common-vector-of-100-weights)
normalize each positive integer by its leading power of two.
The largest input is $`16\cdot32\cdot192=98304`$. At scale
$`2^{40}`$, adding 2,000 units covers the residual series and
at most 16 copies of the series for $`\ln2`$. Use signed 128-bit
intermediates for the power updates and scaled costs.

With likelihood numerator $`n=32b_s(x)>0`$, weight numerators
k over W and quadrant sum $`V=\sum_y n_s(y)k(A(y,e))`$, the
individual contribution to twice G is

```math
                   \frac{2n}{32}\ln\frac{V}{Wn}.
```

Here $`n_s(y)=32b_s(y)`$. Use $`W=1`$ at unit weights and
$`W=192`$ thereafter. Round costs and the charge $`2m_Ag`$
upward at scales $`Q=2048`$ and $`65536`$ respectively. Round
the thresholds $`8\ln(6k/192)`$ down. For credit numerator h
over 10,000 and $`1\le m\le4`$, the rational checks verify

```math
 \frac{\lceil2mQh/10000\rceil}{2mQ}
    \ge \frac{\lceil LBh/10000\rceil}{LB},
 \qquad LB=2^{51}.
```

This justifies reusing the rounded credit in the second
calculation. When $`m=0`$ there is no charge.

At unit weights, encode a cell by 1, 17 or 289. Each quadrant
has at most 16 entries, so its sum gives the three counts
without carries in base 17. Look up the four costs for the
positive report and label combinations. A fifth choice supplies
zero for a missing likelihood. The four packed costs are each
below $`2^{14}`$, so four corners can be summed in 16-bit lanes.
Eight column cuts run side by side for each row cut. Opposite
sides use complementary masks in the same lane. A
[scalar diagnostic](../checks/ternary/scalar.cpp) reconstructs
every quadrant and unit cost on 60 test grids per interior
knot, totaling 6,912,000 comparisons of a report and cut.
Its additional floating-point check of the final weights is
diagnostic only.

**Separate weights.** With $`L=2^{35}`$ tabulate lower bounds
on $`L\ln(j/2^{14})`$ for $`2^{14}\le j\le2^{15}`$ by the
same series. Every quadrant sum is at most
$`16\cdot65536\cdot2^{37}=2^{57}`$. For any positive integer x
up to that limit set

```math
 e=\lfloor\log_2 x\rfloor,\qquad
 u=\lfloor x2^{30-e}\rfloor,\qquad
 j=\lfloor u/2^{16}\rfloor,\qquad a=j2^{16}.
```

After e copies of the log of two and the table value at j,
the remaining log is $`\ln(1+z)`$ with
$`(u-a)/a\le z < (u-a+1)/a\le2^{-14}`$. Use the lower correction
$`\lfloor L(u-a)/a\rfloor-64`$ since $`Lz^2/2\le64`$. Its loss
is at most $`1+64+L/a\le97`$. Adding 10,000 units to the lower
result covers this and all 58 possible series errors. The
power update uses the exact squared numerator and denominator
of y. Its largest product is bounded by
$`(L/3)2^{28}<2^{63}`$. Signed overflow traps are enabled.

## Replaying the calculation

Use the [full command](../checks/README.md#ternary) on
little-endian ARM64 with NEON, a C++20 Clang compiler supporting
signed 128-bit arithmetic and an executable temporary directory.
The driver compiles the C++ programs locally. The `--sample`
option keeps every 200th accepted three-row prefix. It checks
48,745 grids with a union of 74, while still doing the full
deterministic gap calculation. It cannot establish coverage.
After an interruption rerun the full command from the start.
Require zero unresolved cases and the final full-run success
line. The [binary property](two-noisy.md) and
[quadrant](quadrant-table.md) comparisons have their own proofs.
