# Three words that all three replies miss

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

In the [five-site experiment](counted.md), Bob may give any of
three answers on a word of three survivors. Alice may choose her
separating cuts after hearing the answer. Both choices can be
stochastic, and the initial pairs can be correlated. Put $`D=125/8`$. In nats we get

```math
 \Delta=\ln D-H(X\mid E,S,R)\ \ge\ .002352 .
```

A tie with the triple-rail slope would require
$`\Delta\le 3(\ln(5/2)-5\ln(3)/6)<.002342`$.

This is an alternative proof for three answers. An
[earlier, stronger estimate](three-reports.md#why-three-flags-were-already-covered)
on three flags needs no limit on the finite alphabet. The point
here is to test how the geometric argument handles overlapping
likelihoods on a short bank.

For example, take all words on five names that contain no 0,
all that contain no 1, and all that contain exactly one 0.
The first two sets are four-by-four-by-four cubes. The third is
a layer. Together they miss exactly `001`, `010` and `100`.
We will obtain a set for each reply and show that even the most
favorable arrangement misses at least this many words. Each of the
three chosen words contributes $`.098/125`$ to the deficit. Two words
would give only .001568.

[Common estimates](three-reports.md) · [Four to six flags](flag-counts.md)
· [Record](../paper/record.pdf) · [Source](../paper/record.typ)
· [Exact checks](../checks/three_flags.py)

## Why the same words matter

For each answer $`s`$ draw a hypothetical reply under
$`p(a)q_s(r\mid a)`$, before applying Bob's likelihood.
Conditioned on that reply, the same pair law Q holds for all
eight orientations. Each specifies the survivor side on
each axis. Call the larger side high and the smaller low.
Write $`B_i`$ for the resulting box of possible
survivor words. At fixed answer and reply let

```math
 t_i=\sum_x Q_X(x)b_s(x),\qquad P_i=b_s(X)Q/t_i\quad(t_i>0).
```

```math
 G_i=\frac{1}{D}\sum_{x\in B_i} b_s(x)
    +t_i[\ln D-1-H_{P_i}(X\mid E)] .
```

Drop zero-weight terms. By the [common estimates](three-reports.md)
each cost is nonnegative and $`\Delta`$ is the mean of the
sum of all costs over answers and orientations, divided by eight.

We seek a set H for each reply such that **every three-word set Z
outside H** satisfies

```math
             D\sum_i G_i\ \ge\ .098\sum_{x\in Z} b_s(x).
```

Pad with unused answers if needed. Draw the replies independently.
Once their sets are known, take the same three missed words
for all three answers. At each such
word the likelihoods sum to one, even on unused inputs. Taking
the mean and dividing by $`8D=125`$ gives the claimed bound.
Only the inequalities are combined. Each entropy uses its own
reply and the actual loss.

The argument also works with three fixed symbols from a larger
alphabet. Let $`e(x)`$ sum the omitted likelihoods at x. If
$`\sum_{x\in Z}e(x)\le .0114`$ for every three distinct words,
the omitted answers have nonnegative costs, so

```math
        \Delta\ge .098(3-.0114)/125=.0023430624>3(.000781).
```

## Pricing three words at one reply

Put $`\rho=.098`$ and $`\kappa=.1032`$. In a cell let
$`r_x=DQ_X(x)`$ and let $`w_x`$ be the affinity of
$`Q(E\mid x)`$ with the loss marginal of $`P_i`$. At zero weight
choose any loss marginal.
Use the survivor set $`C_i=\{x\in B_i:\sqrt{r_x}w_x\ge1/2\}`$. Define

```math
 F_i=D-\sum_{x\in B_i} w_x^2
       \exp\left(1-\frac{1-\rho\,1_{\{x\notin C_i\}}}{r_x}\right).
```

Use zero summands at $`r_x=0`$. For any Z,

```math
 D G_i\ge \rho\sum_{x\in B_i\cap Z}b_s(x)
                +t_i(F_i-\kappa |C_i\cap Z|).
```

Indeed give each word outside $`C_i`$ or in Z price
$`\gamma_x=\rho`$, and all others price zero. In the common
log-sum calculation replace $`\lambda`$ by $`1-\gamma_x`$ at x.
For positive weight this gives
$`D G_i-\sum_x\gamma_x b_s(x)\ge-Dt_i\ln K`$, where
$`D K=\sum_x w_x^2\exp(1-(1-\gamma_x)/r_x)`$.
Use $`-\ln K\ge1-K`$. Relative to the sum defining
$`F_i`$, each extra price inside $`C_i`$ increases the
exponential by at most

```math
 \sup_{u>0}e^{1-u}(e^{\rho u}-1)
       =e\rho(1-\rho)^{(1-\rho)/\rho}<.1032 .
```

Drop the extra prices outside Z. At zero weight the inequality
follows from the first term of the cost. Thus for any three
words outside H we need only show

```math
 \sum_i t_i F_i\ge \kappa\sum_i t_i|C_i\cap Z|.
```

## Which orientations can have small total cost?

Consider any group of cells whose **unweighted** sum of
$`F_i`$ is below .31. We show that the union of their survivor
sets fits one of three shapes, apart from one exceptional pair.

* A **cube** omits one name on each axis.
* A **layer** matches a fixed word on exactly one axis.
* Take at most 18 words from each of **two boxes** sharing one
  side and differing on both other axes. Both changing cuts
  have sizes two and three.

Here are the finite tests behind this claim. Write $`m=|C_i|`$.
The [scalar estimate](three-reports.md) gives $`F_i\ge a_m+h_m\eta_i`$, where
$`\eta_i`$ is the squared projection loss of
$`\sqrt Q`$ onto functions uniform on $`C_i`$ at each loss.

| Size m | 1000 times a | 10 times h |
| ---: | ---: | ---: |
| 12 | 490 | 0 |
| 13 | 246 | 57 |
| 14 | 90 | 68 |
| 15 | 12 | 79 |
| 16 | 4 | 89 |
| 17 | 57 | 92 |
| 18 | 163 | 85 |
| 19 | 316 | 0 |

Use the nearest end row outside this range. In the scalar
test take $`A=m/D`$ after clamping, $`\lambda=1`$ inside
the set, $`1-\rho`$ outside, and $`B=h_m e^{A-1}/m`$.
The intercept is $`D-me^{1-A}\ge a_m`$.
Thus each selected set has size 13 through 18.

For two cells write $`k,b,d`$ for the volume on their common
axes and the two volumes on their changed axes. Fix the changed
names in each set and count its possible common names. These
fiber sizes give lists $`x_p,y_q`$ with sums $`m,l`$.
Enumerate nonincreasing positive parts up to k with at most b
and d entries respectively. By the projection comparison keep
only pairs with

```math
 Z_*=\frac{\sum_{p,q}\min(x_p,y_q)^2}{ml},\qquad
 a_m+a_l+L(h_m,h_l,Z_*)<.31 .
```

For one balanced change with $`k=8,9,12`$, the high and low
lists can each be (8,8) or (8,7) in any combination. The only
other pairs are (7,7) against (7,7) and (8,8,1) against (8,8).
All cross intersections must attain their maximum sizes. A
failure lowers the numerator by at least
$`\min_{p,q}(2\min(x_p,y_q)-1)`$. Double this when all four
fibers are equally large, since three equalities force the fourth.
In every case the decreased bound fails the test. Thus the
largest fibers on opposite lists coincide and contain all others.
The sets project onto the same words on the unchanged axes.

At $`k=16`$ the additional balanced pairs together use at
most four names on the changed axis. The **exceptional pair**
(8,8,1) against (8,8) has sizes 17 and 16, with one rare word
in the 17. Here $`Z_*=129/136`$ gives combined cost at least .29.

**No singleton cuts.** Only all-high and the three one-low
boxes have sufficient volume. All-high with two neighbors would
leave at least 13 words in volume 12 after restricting each
changed axis to two names. A deletion is needed only at size 17.
For two one-low boxes the test at (3,6,6) forces a size-15
member, and any such member has five full fibers of size three.
In a triple this set would be closed under arbitrary replacements
on either high axis, forcing size divisible by nine. Thus only
pairs or single cells remain. Two one-low boxes give the
two-box shape. Adjacent cells fit a cube unless exceptional.

**One singleton cut.** Its four-name side is compulsory.
The remaining choices form a square. Opposite corners give the
two-box shape. A size-17 member of a triple has an adjacent
size-16 partner. Split $`h_{17}`$ in half.
The first comparison gives at least .15 of projection loss
with these weights. The other gives at least .11 by the same
list test at (8,3,2), (12,3,2), (4,9,4) or (4,6,6).
The other partner has size 15 or 16. Including intercepts gives at least $`.15+.11+.057+2(.004)>.31`$.
In three or four corners each balanced axis changes along
some edge. Its high side therefore uses at most two names.
Equality of common projections propagates these names to the
other high corner, if present. A cube suffices.

**Two or three singleton cuts.** With two, only the balanced
axis can change. With three, all one-low boxes fit a layer.
The (16,4,1) test puts at least 14 words of an adjacent
all-high set on one name of the changed axis, using at most
two high names. Two such 14-word subsets on distinct axes
would meet in at most four words, impossible within 18.
Hence a lone all-high cell or one with a partner fits a cube.
The exceptional pair can occur only by itself.

## Restoring the weights

Sort the cells by nonincreasing $`t_i`$. Take the longest prefix
with total $`F_i`$ below .31 and let $`\tau`$ be the next weight,
or zero if none. The truncated weights $`\min(t_i,\tau)`$
give weighted cost at least $`.31\tau`$, using the prefix
together with the next cell. The corresponding penalty for
three words is at most $`3\kappa\tau<.31\tau`$ if $`\tau>0`$,
since the boxes are disjoint. The remaining weights are confined
to the prefix. When its sets fit in H, these weights incur no
penalty outside H.

In the exception let u and v be the remaining weights at sizes
16 and 17. One cube loses just the rare word in the 17. Another
loses words only in the 16. Choose the smaller worst penalty.
The available cost suffices because

```math
 .29\min(u,v)+.057(v-u)_{+}+.004(u-v)_{+}
       \ge\kappa\min(v,3u).
```

Apply the pair bound to the common weight and the individual
bounds to the excess. Both sides are linear between the rays
$`(v,u)=(0,1),(1,1),(3,1),(1,0)`$, where substitution suffices.
Thus the choice of H works for any three outside words.

## Why three words always remain

The center of a cube lists its omitted names. The center of a
layer is the word it matches at one position. Fix the first
center by relabeling and test the $`125^2`$ other center pairs.
The minimum missed counts are 6, 3, 5 and 26 with zero through
three layers respectively.
Two layers intersect in at least 17 words. Thus two layers
and a two-box set cover at most $`96-17+36=115`$ words.
Three two-box sets cover at most 108.

With one two-box set and at least one cube, take a slice
perpendicular to the common axis of the boxes where the cube
is absent. With two such sets take a slice where the first
is absent. Either way we have one two-box set and a cube or
layer on a five-by-five board.

The cube or layer contributes nothing, eight entries, or a
four-by-four square. The other set lies in two opposite
rectangles of balanced cuts, or in a four-by-three rectangle
in either order. At most 13 entries are covered, leaving
at least four even against eight. The square misses an entire
row and column, nine entries. The opposite rectangles cover
at most three per row and three per column. A four-by-three
rectangle also covers at most six of the nine, counting the
crossing once. This leaves the required three words.

Run `python3 -BS checks/three_flags.py` from the repository root.
The [checker](../checks/three_flags.py) verifies the scalar
constants, fiber comparisons and center counts. Appendices D
and E of the [record](../paper/record.pdf) give the full
arithmetic and projection proofs.
