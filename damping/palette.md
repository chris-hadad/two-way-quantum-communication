# A receiver partition cannot reach the three-rail threshold

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

For the two $`(8,3,1)`$ sectors in [the pooling example](pool.md) let Alice
start with any joint diagonal filter and announce its outcome.
For each outcome Bob can use **any partition of his 64 survivor
pairs**, preserve coherence inside each part and announce its
color. He need not tell Alice enough to infer the survivor.
Alice can then apply any further diagonal instrument. Credit
positive reverse coherent information, including discards, on
the final transcripts. The mean yield is **less than 2.814 bits**
per pair, below the required $`16\log_2(3)/9>2.8177`$.
Local phases and label-preserving isometries are immaterial.

The [more general single-message argument](soft.md) handles
nonuniform, overlapping weights. We include this sharper calculation
because [the next proof](continuation.md) uses its geometry to
permit completely general further distillation when Bob has
at least nine colors.

## An upper bound evaluated on each occupied grid

Condition on Alice's first announcement. Let $`S`$ be her pair of
triples, also viewed as a nine-cell grid, with arbitrary prior
$`u(S)`$. Given $`S`$ the actual survivor $`x`$ is uniform in that grid.
Use the [physical histories](sector.md#the-original-histories-and-the-upper-test).
For any color class $`C`$, write $`h_C=|C\cap S|`$ and $`d_C=|C|`$.
For $`x\in S\cap C`$ write $`e=S\setminus x`$ for its two loss
sets and $`G(x,y)=e\cup y`$, with set operations coordinatewise.
For a positive function $`W`$ on all occupied grids, put

```math
 r_x(S)=\frac{\sum_{y\in C:\ y\cap e=\varnothing} W(G(x,y))}
                    {h_C W(S)} .
```

The normalized posterior of $`x`$ given $`S,C`$ stays uniform on
$`h_C`$ cells even after Alice's final filter since its multiplier
depends only on $`S`$ and the announced color. The signed yield
on each resulting leaf is $`H(X\mid E)-H(X\mid S)`$ with the
transcript understood. Upper bound the first entropy by cross
entropy against the law on $`y`$ proportional to $`W(e\cup y)`$
in the numerator. This law depends on $`e,C`$ only, not on which
of their histories was used. The resulting mean of $`\log_2 r_x(S)`$
upper bounds the signed yield. Apply it to the retained leaves
and credit zero on the rest. Since each retained fraction lies
in $`[0,1]`$ and Alice's responses are complete, the overall bound is

```math
              \sum_S u(S)\frac19\sum_{x\in S}
                           \log_2\max(1,r_x(S)). \quad\text{(1)}
```

In particular, it suffices to control the product of the nine
clipped factors for each grid separately. The same reference
function must work for all grids of this palette.

## The easy palettes

Start with $`W=1`$. In a class meeting the grid in $`h>0`$ cells,
only $`y=x`$ from those $`h`$ can contribute to the numerator at
$`x`$. Thus $`r_x\le (d_C-h+1)/h`$. Summing the clipped factors
over this class gives at most $`\max(h,d_C-h+1)\le d_C`$.
If the grid misses any nonempty class, the entire sum is
at most 63. Arithmetic–geometric mean bounds (1) by $`\log_2 7`$.
This applies to every grid with more than nine colors in the
palette.

With fewer than nine colors a grid has a collision. If $`h>1`$
and $`d_C>h`$ the same sum bound saves at least one unit. If
$`h=d_C>1`$ the class has only unit clipped factors. The product
is then at most $`(63/8)^8< 7^9`$, by keeping one of them fixed.
With nine colors, colliding grids miss at least one class.
For a grid with nine distinct colors use the product bound
$`\prod_C d_C`$. This completes the proof except for a palette of
nine positive sizes summing to 64 and having product above $`7^9`$.

## The remaining palettes

There are 22 sorted size profiles left. Each has minimum
$`d_-\ge5`$ and maximum $`d_+\le10`$. For each such profile
choose one $`w`$ in $`\{0.80,0.81,\ldots,1\}`$ by the two bounds
below. Take $`W=1`$ on grids with nine distinct colors, called
good grids, and $`W=w`$ on all others.

At a bad grid, $`r_x\le d_C/(w h_C)`$, which is at least one
as an upper bound. Compare the product with $`\prod_C d_C`$.
Each duplicate in the grid replaces a missing color and costs
at least a factor four in the denominator since
$`h^h\ge4^{h-1}`$ for integers $`h\ge1`$. The ratio for each such
replacement before the $`w`$ factor is therefore at most
$`d_+/(4d_-)< 1`$. There is at least one. The product is at most

```math
                    B=w^{-9}\frac{d_+}{4d_-}\prod_C d_C. \quad\text{(2)}
```

At a good grid, $`h_C=1`$ and $`y=x`$ gives $`r_x\ge1`$.
Each of the 64 cells $`y`$ can contribute only to the unique
$`x\in S`$ with its color. If any cell is incompatible with that
$`x`$'s loss, the sum is at most 63 and we are done. Otherwise
every cell in a base column has the color of a base cell of
that column. The analogous statement holds for base rows.

Assign each outside row to the majority base row of its three
colors on the base columns, using any choice if all three differ.
Assign outside columns by the analogous rule. A base row or column
assigns to itself. If $`y`$ contributes to $`x=(i,j)`$ with
$`G(x,y)`$ good, its row must be assigned to $`i`$. For an outside
row, the two columns of the base other than $`j`$ are retained.
In each, its color has to be that of the removed row $`i`$, since
all other base colors in that column remain in the new grid.
This forces the majority. The column claim follows in the same
way. Thus every cell contributing with weight one goes to its
assigned Cartesian class.

Let $`r_i,c_j`$ be the three assignment counts on the two axes.
They are positive integers summing to eight on each axis.
Compared with the nine actual color sizes, the Cartesian sizes
$`r_i c_j`$ must displace at least

```math
 b=\frac12\min_{r,c}\left\|
        \mathrm{sort}(d)-\mathrm{sort}((r_i c_j)_{ij})\right\|_1
```

cells. Sorting minimizes the sum of absolute deviations by
uncrossing ordered pairs. Each displaced cell contributes at
most $`w`$. By $`1-hz\le(1-z)^h`$ for integer $`h\ge0`$ and
$`0\le z\le1`$, the product on a good grid is at most

```math
                    A=\left(1-\frac{1-w}{d_+}\right)^b
                               \prod_C d_C. \quad\text{(3)}
```

The [short integer check](../checks/palette.py) enumerates all these
profiles and assignment counts. For every profile the minimum
of $`\max(A,B)`$ over the grid of $`w`$ is strictly below
$`2^{9\cdot 2.814}`$. Using that common $`w`$ in (1) proves the
claim. None of the assignment or comparison weights is physical
side information. Genuine random choices of a public partition
independent of the input given the preceding transcript are
covered by averaging.

The worst certified product from (2)–(3) is
$`85796988163770387/2048000000`$. Its ninth-root logarithm is
about $`2.81336`$. This is a bound, without any claim of
attainment. Its contribution to the per-use slope is less
than $`3\cdot2.814/16=0.527625`$. All other counts are treated
as in [the matched physical test](pool.md), giving zero
additional linear term.
