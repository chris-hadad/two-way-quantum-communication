# An obstruction from Alice's support alone

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

On three [five-site successes](guesses.md#two-ways-to-obtain-the-signal),
let Alice report anything with the following property. On each
axis two **disjoint** occupied pairs are excluded by the report.
They need only be excluded by every word with positive weight
there. They may depend on the report. Equivalently label the five
sites by three groups of sizes 2, 2, 1 using the excluded pairs
as the two large groups. Every surviving word meets two distinct
groups on each axis. Call this crossing.

Allow any complete list of product Kraus maps after this report.
On every credited refined outcome Bob's accumulated effect must
be diagonal on the **original 125 cells**. It can distinguish
all sites, be correlated across all three axes and have arbitrary
soft weights. Alice's maps are unrestricted. Other outcomes can be
discarded. For the mean positive reverse coherent information,
in bits per triple,

```math
Y\le \frac{21944136}{8000000\ln 2} < 3.957338 < \tfrac{5}{2}\log_2 3 .
```

This includes any finite number of local returns with the stated
terminal effects. It does not require decoding the hit. The bound
also applies to the stronger, unordered operation class, in which
the [construction below](#a-large-contrary-control) attains
3.9492098767 bits. That exceeds the independent local value of
3.877443751. A local gain inside this interval remains open.
The [affine result](affine.md) uses a different
kind of report to get the exact independent value.

## A payment for all original inputs

Use nats in the proof. After one first report let $`p_S`$ be the
normalized squared column weights on the original occupied words.
On a credited outcome write $`a_S`$ for these weights times the
subsequent Alice squared norm ratios, and $`b_x`$ for the squared
Bob column norms. On every pair of local inputs, even when the
site tuple $`y`$ is incompatible with $`S`$, completeness gives

```math
\sum_{\text{credited outcomes}} a_S b_y \le p_S .
```

Take diagonal matrix elements on the actual Alice column and Bob
site label. No orthogonality on Alice's side is required.
The unnormalized history weights are $`a_S b_x/8`$ on $`x\in S`$.
As in [the conditional-entropy argument](soft.md#the-classical-experiment-giving-an-upper-bound),
the signed credit is at most $`H(S)-H(E)=H(X|E)-H(X|S)`$ at
the normalized weights. In brief, retain orthogonal Bob labels
by isometry, use the purification and express reverse information
as $`S(B|E)`$. Averaging simultaneous independent site signs on
$`B,E`$ can only increase this conditional entropy. It dephases
different words and leaves pure orthogonal blocks at each word,
with loss marginal diagonal. These signs are only for the bound.

We exhibit a nonnegative price $`P(S,y)`$ on every crossing word
and every physical cell. Its row sum is at most $`21944136/10^6`$.
On a single leaf suppress the common factor $`1/8`$. We will
bound its mass times the signed credit by
$`\sum_{S,y}P(S,y)a_S b_y`$. Nonnegativity covers clipping, and
the claimed mean follows by completeness.

Let $`s`$ be the tuple of omitted groups of $`S`$ and $`j`$ the tuple
of groups of $`y`$. Put $`d_j=\prod_i |j_i|`$, using group sizes
2, 2, 1. The coarse price $`L(s,j)`$ in [crossing.py](../checks/crossing.py) is
specified for 35 sorted triples of local types. The types are
numbered in the following order.

| Omitted group | Survivor group | Type |
|---|---|---:|
| large | other large | 0 |
| large | same large | 1 |
| large | singleton | 2 |
| singleton | large | 3 |
| singleton | singleton | 4 |

Use the integer table in lexicographic order, add 100 if all
three types are in $`\{0,2,3\}`$ and divide by $`10^6`$. For
$`y\in S`$ set $`P(S,y)=L(s,j)`$. If some $`j_i=s_i`$, set
$`P(S,y)=L(s,j)/d_j`$. In all other cases set $`P=0`$.
Indeed a compatible coarse cell has exactly one physical hit in
$`S`$. The row sum is $`\sum_j L(s,j)`$, including impossible cells.
The checker verifies the lifting on the 64,000 local pairs of
the 512 crossing words, including their 4,096 physical histories.

## Ambiguous hits

Write
$`\pi_{Sx}=b_x/\sum_{z\in S} b_z`$ for the hit law given $`S`$.
Ignore empty rows. Charge compatible pairs in full to their
unique history. Allocate each incompatible charge proportionally
to $`\pi_{Sx}`$ over the hits in its row. We may drop allocations
where the charged cell cannot occur at the hit's loss.

Fix a **physical** loss $`e`$. Each of its eight coarse alternatives
$`i`$ uses one of the two groups other than the loss group on every
axis. All physical sites $`x`$ in this coarse cell are allowed as
formal alternatives, using zero weights as needed. Let
$`S_x=e\cup x`$, $`s_i`$ its omitted groups, $`q_x=a_{S_x}b_x`$
and $`\pi_x=\pi_{S_x x}`$. Normalize all $`q_x`$ at this loss to
sum to one, dividing the allocated prices by the same mass.
The credit to bound here is

```math
\sum_x q_x\ln(\pi_x/q_x).
```

The compatible payments already give
$`\sum_i Q_i L(s_i,i)`$, where $`Q_i=\sum_{x\in i}q_x`$.
For two distinct coarse alternatives $`i,j`$ and $`x\in i,y\in j`$,
the physical input $`(S_x,y)`$ is incompatible even in coarse
groups on at least one coordinate. Pair its allocated payment
with the reverse payment and apply AM–GM. Their sum is at least

```math
2\sqrt{L(s_i,j)L(s_j,i)}
             \sqrt{q_x\pi_x/d_i}\sqrt{q_y\pi_y/d_j}.
```

Define $`v_i=\sum_{x\in i}\sqrt{q_x\pi_x/d_i}`$. Then
$`v_i^2\le Q_i`$. Jensen's inequality applied to the logarithm
of $`\sqrt{\pi_x/q_x}`$ at weights $`q_x/Q_i`$ gives

```math
\sum_{x\in i}q_x\ln(\pi_x/q_x)
          \le Q_i\ln(d_i v_i^2/Q_i^2).
```

This single estimate handles both ambiguous hits on a word and
arbitrary weights **within** the groups. It permits lifting the
coarse proof to the original inputs. For $`i\ne j`$ take $`G_{ij}`$
to be the geometric mean above rounded **down** to a multiple
of $`10^{-6}`$, and $`G_{ii}=L(s_i,i)`$.

## Eliminating the ambiguity variables

It suffices to prove the following bound with $`Q_i\ge v_i^2`$
and $`v_i\ge0`$, now without the normalization constraint.

```math
\sum_i Q_i[1+\ln(d_i v_i^2/Q_i^2)-G_{ii}]
              -\sum_{i\ne j}G_{ij}v_i v_j\le1.
\quad\text{(1)}
```

Use zero at $`Q_i=v_i=0`$. The added sum of $`Q_i`$ is one in
the application. At each fixed $`v_i`$, the maximizing $`Q_i`$ is
$`\max(v_i^2,c_i v_i)`$ where
$`c_i=\sqrt{d_i\exp(-1-G_{ii})}`$. On $`0\le v_i\le c_i`$ its
diagonal contribution is exactly $`2c_i v_i`$. The remaining
terms depend affinely on that coordinate. Pushing each such
coordinate to an endpoint cannot decrease (1), so it suffices
to set $`Q_i=v_i^2`$ for all $`i`$. We have reduced the problem to

```math
F(v)=\sum_i v_i^2[1+\ln(d_i/v_i^2)]-v^\top Gv\le1.
\quad\text{(2)}
```

## A finite integer proof of the continuous bound

A global maximum exists by decay at infinity. On its positive
support stationarity gives

```math
v_i[\ln(d_i/v_i^2)-G_{ii}]=\sum_{j\ne i}G_{ij}v_j=:r_i .
```

Hence $`F(v)=\sum_i v_i^2`$. Deleting coordinate $`i`$ would
decrease the value by $`v_i^2-v_i r_i`$, so $`r_i\le v_i`$.
Consequently

```math
0\le \ln(d_i/v_i^2)-G_{ii}\le 1 .
```

The left side of the stationarity equation decreases in $`v_i`$
on this interval, even on the slightly larger interval where
the bracket is below two. The restriction from deletion is
important to the size of the check.

Run `python3 -BS checks/crossing.py`. There are four types of loss
under axis permutations and large-group swaps, and 255 nonempty
supports in each. For each positive component start just below
the lower endpoint and at upper endpoint 1, checking both
brackets. The grid spacing is $`10^{-6}`$. Given current boxes,
compute the two endpoint sums bounding $`r_i`$. Drop a box only
if they are incompatible with stationarity. Otherwise bisect
on the grid to sharpen the interval for $`v_i`$, always rounding
out. A support passes once the sum of squared upper endpoints
is at most one or the support has been excluded. The script
requires all 1,020 supports to pass within 16 sweeps each.

For the logarithms the checker uses a lower integer in units
of $`10^{-6}`$ and adds two units for the upper bound. Reduce
the argument by powers of two to $`u\in[1,2)`$, with exponent
at most 64. The digit bound for $`\ln 2`$ is checked by summing
$`2\mathop{\mathrm{atanh}}\nolimits(1/3)`$ through degree 39 with a geometric
tail. For $`\ln\,u`$ take $`z=(u-1)/(u+1)`$ and sum
$`2\mathop{\mathrm{atanh}}\nolimits(z)`$ through degree 31. Before the final
integer division, the omitted tail is at most
$`2(1/3)^{33}/[33(1-1/9)]`$. The fixed-point scale is $`10^{15}`$.
Rounding $`z`$ down costs less than one fixed-point unit. In the
recurrence multiplying by $`z^2`$ the error in each successive
power increases by at most three units, using $`0\le z\le1`$.
Each of 16 term divisions loses at most one further unit.
Even $`2\cdot16\cdot 50+64`$ such units plus the tail are
smaller than $`10^{-6}`$. No floating-point decision or
optimization result enters the upper bound.

## A large contrary control

The [integer fixture](../checks/alternatives.py) gives a complete **separable**
operation after a physical crossing report. This tests how much
is lost in the proof and why an argument giving the independent
rate from this support alone would need more structure.

Let $`k`$ count singleton omissions in $`s`$. Assign total probabilities
$`(93,436,628,320)/1477`$ to $`k=0,1,2,3`$ and distribute each
uniformly over its $`\binom3k 2^{3-k}`$ tuples, giving $`p(s)`$.
Within each $`s`$ use uniform physical words. This prior is
realizable by Alice. For each independent permutation triple
$`g`$ of five sites, use the relabeled prior $`p_g(S)`$ as squared
column weights times $`1000/(5!)^3`$. Transitivity gives completeness.
Announce $`g`$ and relabel the subsequent operations accordingly.

This first measurement is a useful adverse case for estimates
based on the initial marginal alone. With uniform physical sites
within groups, the coarse survivor mass $`r_i`$ is the sum of
$`p(s)/8`$ over compatible $`s`$. Its divergence from the uniform
site law is at most $`\sum_i r_i(125r_i/d_i-1) < 0.000026`$ nats,
by $`\ln\,u\le u-1`$ and the exact check. Replacing the prior by
$`p(s)=3^k/125`$ even gives $`r_i=d_i/125`$ exactly. In both cases
the initial mutual information $`3\ln(5/2)`$ minus this divergence
lies above the target. The crossing obstruction uses information
that is absent from this initial cost.

The 28 triples in the array `SHAPES` specify the number of
singleton loss groups, a mask and an integer mass. Use this many
initial singleton loss groups followed by group 0 elsewhere.
In the lexicographically ordered list of eight allowed group
tuples take those whose mask bit is set, starting at bit zero.
Call the resulting code $`C`$ and its physical rank
$`D=\sum_{i\in C}d_i`$. Divide the mass by 11816 to get $`\lambda`$.
Use each of the 48 relabelings by axis permutations and large-group
swaps as a separate outcome.

Bob projects onto all sites in the indicated code. Alice uses
the omitted tuples $`s_i`$ determined by the loss groups and
$`i\in C`$, with squared multipliers

```math
\frac{8\lambda d_i}{48 D p(s_i)} .
```

On a physical hit only the matching group $`i`$ survives.
Each fixed loss then gives equal amplitudes on all $`D`$ site
tuples. Alice can infer the active group from $`s_i`$ and separate
the passive labels locally. The active factor is a maximally
entangled state of rank $`D`$ and the probability is $`\lambda/48`$.
No actual loss report is needed.

Before completion the summed effects on the 729 coarse input
pairs are one on 693, $`305/314`$ on 24 and $`189/218`$ on 12.
The last two sets are impossible inputs. Add each deficit with
a scaled projector onto that coarse pair. Off the crossing
subspace one can act separately by a local projection. This
proves completeness on all original inputs. The mean log rank
is between 3.9492 and 3.9493 bits by rational checks in
`python3 -BS checks/alternatives.py`. Drawing a code publicly and then
attempting the two projections would have additional failures.
The construction makes no assertion of local attainability.

## Scope

The exclusions must be fixed after the first Alice report.
Selecting them separately at the end would invalidate the
common row bill. A first report permitting one of those two
pairs, a general non-diagonal terminal Bob effect or a different
distillation score can evade this proof. It does not rule out
the [unrestricted complete triple list](triple.md#the-complete-list).
With the [ordinary physical accounting](pool.md#threshold-and-matched-strategy)
the new upper bound gives coefficient below $`2(3.957338)/15`$
for the indicated treatment of one-count triples and the
matched treatment of other counts.
