# A coherent failure of the single-cut price

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

The price $`P`$ in [the ordered proof](triple.md#one-cut-of-three-signals)
fails on a physical path with a single possible receiver hit per
active word. A complete product list shows that **even adding a fixed
bilinear function of the two effects, zero at the root, cannot repair
the clipped leaf bound**. Its mean in nats satisfies

```math
2.746125 < 2.74619800 < Y < 2.74619801 < \tfrac{5}{2}\ln 3 .
```

Both crossed sums vanish on this list for the stated cut. Either
other cut excludes it. The complete list has no implementation here
by local operations and classical communication. The physical examples
below have very small means. This result addresses the form of the
proof and leaves the rate question open.

## A local measurement

Fix the unused site 4 on each signal. On the free cells
$`x\in\{0,1,2,3\}^3`$ the corresponding Alice words $`S_x`$ have
coordinate pairs $`\{4,x_i\}`$. Keep only selected $`S_x`$ on Alice and
the corresponding $`x`$ on Bob. Among retained labels the only true
histories are matched cells, all with loss $`(4,4,4)`$. The projectors
use only local labels. No actual loss is observed. Use the first
signal as row axis and lexicographically ordered pairs as columns.
Here $`p`$ is 8,000 times actual probability, $`q`$ is the diagonal
hit mass, and $`I=S(A)-S(AB)`$ uses nats on the normalized output.

Use the four rows and the first $`4g`$ columns for $`g=1,2,4`$. Partition
these $`16g`$ cells into sixteen groups of size $`g`$. In both labs map
the label with position $`j=0,\ldots,g-1`$ in group $`r`$ to
$`|r\rangle`$ times $`\exp(2\pi i u j/g)/\sqrt g`$ on outcome
$`u=0,\ldots,g-1`$. Conjugate the phases on Bob. Each group Fourier
basis is complete. On a match of outcomes the sixteen amplitudes
are all one. On a mismatch all vanish. In every outcome pair the
squared column norms on both sides are $`1/g`$.

| $`g`$ | $`p`$ on a match | $`q`$ | $`P`$ | $`p[I]_+`$ on a match |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 16 | 16 | 44.5128 | $`16\ln\,16`$ |
| 2 | 16 | 8 | 30.3268 | $`16\ln\,16`$ |
| 4 | 16 | 4 | 23.1738 | $`16\ln\,16`$ |

Thus groups of two suffice to violate the price. The $`g=1`$
control passes. To complete the local
protocol, do Alice's support test first, then Bob's on success.
On either failure measure the rejecting party's original label,
with zero clipped credit. Alice failure has mass $`8000-8(16g)`$
and Bob failure $`7(16g)`$. The entire mean is $`16g\ln\,16/8000`$,
at most $`0.022181`$ nats. An adverse path need not make a good
protocol.

## Conflicting corrections on individual paths

Use two rows and all sixteen columns. The first seven columns are
heavy, the last nine light. In each laboratory keep the fourteen
heavy labels orthonormal. Map the light labels in each row to one
new orthogonal vector for that row, each with amplitude $`\sqrt{t/9}`$,
$`0 < t\le1`$. Distinct rows have distinct outputs. Call this the
positive branch. Its nonzero squared Schmidt coefficients before
normalization are fourteen ones and two $`t^2`$. Hence

```math
p=14+2t^2,\qquad q=14+2t^2/9,\qquad
 I=\ln\,p-(2t^2/p)\ln\,t^2 .
```

For each unordered pair of light labels in **one row**, take a
separate negative branch, zero elsewhere. Collapse both retained
labels in each laboratory with the same amplitude as before, with
one sign reversed on Bob. Each of the 72 branches has $`p=0`$ and
$`q=2(t/9)^2`$. Each local factor is a contraction. The positive
effect has eigenvalues 1 on heavy labels and $`t`$ on the uniform
light direction of each row, zero elsewhere. The negative effects
have one eigenvalue $`2t/9`$ and zeros.

Each branch alone can be realized in a complete local protocol.
Apply Alice's factor and on success Bob's. For a factor $`K`$ use
rank-one rejection Kraus operators from the spectral decomposition
of $`1-K^\dagger K`$. For Alice column weights $`z`$ the rejection
masses are $`8000-8\sum z`$ and $`8\sum z-p`$. Rank one on either
party gives nonpositive reverse information. Thus the full means
are $`pI/8000`$ on choosing the positive experiment and zero on
choosing any negative experiment.

At $`t=1`$ the positive price is $`153871/3750`$. To bound
$`p[I]_+`$ by $`P+\gamma(p-q)`$ one needs

```math
\gamma\ \ge\ \frac{16\ln\,16-153871/3750}{16-128/9} > 1.87264849 .
```

Clipping assigns zero at zero mass. On a negative pair the bound
therefore needs $`\gamma\le P/q=1.84865`$. Merely ignoring the
negative outcomes would lose the cancellation of the correction
under completeness.

## An operator sum on every input

The following construction adapts the [pair cancellations](merge.md)
to the eight incidence patterns of this triple. Use $`t=93/100`$.
Combine the positive branch and all 72 negative branches at equal
scale. Average each of their effects over the following finite
phase choices, retaining the outcome indices.

Number the eighteen light labels by distinct nonzero residues
$`u`$ modulo 19 and give every heavy label residue zero. For
$`a_0,b_0`$ independently uniform modulo 19, multiply Alice's
column by
$`\exp(2\pi i(a_0u+b_0u^2)/19)`$ and Bob's by its conjugate.
Every matched history is unchanged. The character of a product
input with residues $`u,v`$ specifies $`(u-v,u^2-v^2)`$. For $`u\ne v`$
this determines both labels' residues by division and addition.
Heavy labels have orthogonal outputs, so no ambiguity among them
can yield an off-diagonal entry. At $`u=v`$ the only off-diagonal
entries that survive are between two matched light labels within
the same row. Each has value $`(t/9)^2`$ on the positive effect and
the opposite value on its negative pair. This proves diagonality
on the entire product space, including the impossible histories.

For an ordinary shape with row lengths $`(r_1,\ldots,r_l)`$ keep
the first $`r_i`$ columns in row $`i`$ by matching projectors. A shape
of size $`m`$ has $`p=m`$ and $`I=\ln\,m`$. Use three column orders.
Order A is lexicographic, B sorts by the larger coordinate with
lexicographic ties, and C starts with
$`(3,0),(1,2),(0,0),(0,2),(3,2),(2,2)`$. Only those six positions
are used in C.

| Shape | Order | Orbit probability times 311270016 |
| --- | --- | ---: |
| 8, 8 | A | 47295060 |
| 1, 7, 7 | A | 10983465 |
| 3, 6, 6 | C | 52898790 |
| 4, 6, 6 | B | 85644960 |
| 5, 5, 5 | A | 4570424 |
| 5, 5, 5 | B | 57968977 |
| Coherent collection | A | 51908340 |

Use the independent permutations of all five sites on each signal
and both orders of signals two and three. For orbit probability
$`w`$ and total physical mass $`p`$ before averaging, the squared
scale on each relabeling is $`8000w/[2(5!)^3p]`$. Include the
phase average on the coherent collection as well. These scales
can be applied to a local factor. They do not describe a
probability of selecting a shape before the experiment.

To reproduce the counts, for each component sum $`z_x z_y`$ over
all pairs of cells, where $`z`$ is the common squared column norm
on the two sides before scaling. Mark exactly the signals on which
$`x`$ and $`y`$ agree. Sum also over the 72 negative components for
the coherent collection. After scaling and averaging, any
particular pattern with $`s`$ matches has mass
$`20^s30^{3-s}`$. There are twenty single-signal word and site pairs
with a hit and thirty without. Site permutations act transitively
on each pattern, so **every diagonal entry is one**. Together
with phase cancellation this proves Kraus completeness on all
125,000 product inputs.

## What completeness cannot repair

The two orientations of the chosen crossing agree on each
prototype since the two weight tables are identical. With the
orbit probabilities above, the crossed sum per 8,000 is zero.
The total price per 8,000 is consequently $`21969/8000`$. Weighting
the ordinary logarithms and the coherent entropy by the last
column gives the strict interval for $`Y`$ above. The negative
outcomes contribute zero entropy times mass.

Suppose a fixed bilinear form $`B`$ on the two input effects
obeyed $`B(1,1)=0`$ and
$`p[I]_+\le P+B(K_A^\dagger K_A,K_B^\dagger K_B)`$ universally.
Each product outcome is possible individually in a local
protocol. A bilinear form acts linearly on the tensor product
of effects. Its sum on this complete list is therefore zero,
contradicting the strict excess. This also excludes any proposed
additive correction with nonpositive sum on **all** complete
product lists. It leaves corrections that use more of the local
tree open.

For example, changing only $`k`$ to 80 gives crossed sum
$`6579595/12969584 > 0`$ per 8,000. At the original thresholds
changing the singled-out signal to either other one gives
$`696962489/778175040 > 0`$. All these sums must be nonpositive
on a local tree by separate concavity and their uniform root
values. A refinement implementing a specified single-Kraus
outcome has proportional Kraus operators by rank one of its
Choi matrix, so cannot alter these tests. This obstruction
concerns the specified instrument and does not bound a different
protocol on the same state.

Run `python3 -BS checks/coherent.py` from the repository root. The
[checker](../checks/coherent.py) evaluates the Fourier sums by integer pairs,
uses exact characters for the phase average, counts all incidence
patterns, solves the seven linear equations by rational elimination,
and checks each strict inequality by a logarithm series with
geometric remainder. A preliminary mixture using only the two
coarse axes failed to establish the other incidence counts. Only
the displayed full list is used here.
