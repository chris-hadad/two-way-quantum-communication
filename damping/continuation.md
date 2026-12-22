# What if the labs distill everything together?

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

Consider the original pair of $`(8,3,1)`$ successes. Allow an
arbitrary local instrument by Alice and public announcement.
For each announcement Bob chooses **any partition** of the 64
survivor pairs into at least nine nonempty classes. He projects
onto a class, preserves coherence inside it and reports the class.
Then allow arbitrary joint quantum distillation of the outputs,
even across all repetitions and different announcements.

**The rate is at most 2.81765 ebits per pair**, strictly below
the required $`16\log_2(3)/9`$. This holds even with PPT assistance
**after** the specified messages, including arbitrary local bases
and adaptive continuations. It is an upper bound on the use of
these conditional resources without other supplied entanglement.
For the original pooling comparison the per-call leading
coefficient is at most $`3\cdot 2.81765/16=0.528309375`$.
Other counts are handled as in [the original test](pool.md).
The margin is small, about $`0.00001146`$ per call in the coefficient.
At eight or fewer classes the [hashing argument](palette.md)
still applies to its own restricted terminal procedure. A single
class with unrestricted continuation would include the open problem.

## Two bounds on the same continuation

Use the notation of [the palette proof](palette.md).
After Alice's announcement work with the orthogonally labeled
input by [the sign argument](information.md#coherent-inputs-and-the-first-alice-outcome).
The occupied grid $`S`$ has any prior, the cell $`x`$ is uniform
on $`S`$, its color $`C`$ has size $`d_C`$, and $`h_C=|S\cap C|`$.
Let $`e=S\setminus x`$ and $`G(x,y)=e\cup y`$. When averaging over
the actual histories, the two bounds in [the information proof](information.md)
give the following upper estimates.

```math
 \begin{aligned}
 I(S;X\mid C)
     &\le \mathrm{𝔼}\log_2(d_C/h_C),\\
 H(X\mid E,C)
     &\le \mathrm{𝔼}\log_2
       \frac{\sum_{y\in C:\ y\cap e=\varnothing}W(G(x,y))}{W(S)} .
 \end{aligned} \quad\text{(1)}
```

The first uses $`H(X\mid C)\le\mathrm{𝔼}\log_2 d_C`$ and the exact
conditional entropy given $`S,C`$. The second uses the same reference
law as the palette proof. These are bounds on the averages, so
one may use a **common** convex combination for the entire palette,
then bound it grid by grid. There is no grid-dependent decision
in the protocol or choice of which inequality to apply.

With the first estimate alone the product of the nine factors
on any grid is $`\prod_{h_C>0}(d_C/h_C)^{h_C}`$. If any color is
missing, arithmetic–geometric mean gives at most $`7^9`$ since
the sum of factors is at most 63. Thus more than nine colors
is settled. At exactly nine let $`P=\prod_C d_C`$. A grid seeing
all colors has product $`P`$. Except for six sorted profiles, all
these products are below $`2^{9\cdot2.81765}`$. Use just the first
estimate on every grid for each such palette.

## Six near-balanced profiles

Use weight $`g`$ on the second estimate, $`1-g`$ on the first.
Call a grid good if it sees all nine colors. Use $`W=1`$ on
good grids and $`W=w`$ elsewhere. Here are the integers used in
[the exact check](../checks/palette.py), along with the minimum Cartesian
displacement $`b`$ derived in the palette proof.

| Sorted sizes | $`b`$ | $`100w`$ | $`100g`$ |
| --- | ---: | ---: | ---: |
| 6 6 6 7 7 8 8 8 8 | 4 | 56 | 16 |
| 6 6 7 7 7 7 7 8 9 | 5 | 58 | 15 |
| 6 6 7 7 7 7 8 8 8 | 5 | 63 | 19 |
| 6 7 7 7 7 7 7 7 9 | 6 | 61 | 16 |
| 6 7 7 7 7 7 7 8 8 | 6 | 59 | 17 |
| 7 7 7 7 7 7 7 7 8 | 7 | 59 | 19 |

At a bad grid the product in the combined log estimate is at
most

```math
          P w^{-9g}\frac{d_+}{4^{1-g}d_-} , \quad\text{(2)}
```

since $`h^h\ge 4^{h-1}`$ for $`h\ge1`$. Each duplicate incurs
a factor at most $`d_+/(4^{1-g}d_-)< 1`$. There is at least one.

At a good grid name each color by the row and column of its unique
cell in the grid. For any of the 64 cells $`y`$ let $`x=(i,j)`$
be its named target. Call it missing if it intersects $`e=S\setminus x`$
on either axis. A missing cell contributes zero. A nonmissing cell
contributes either one or $`w`$ in the numerator of the second
bound in (1). We count unavoidable losses from the ideal product
$`P`$. Call the number missing $`t`$, and put

```math
 u=1-1/d_+,\qquad z=1-(1-w)/d_+,\qquad
 l=\text{sum of the three smallest sizes}-16 .
```

The combined product is at most

```math
      P\begin{cases}
            (z^b)^g & t=0,\\
            (u z^{b-1})^g & t=1,\\
            (u^2 z^{\max(0,l-2)})^g & t=2,\\
            (u^3)^g & t\ge3 .
        \end{cases} \quad\text{(3)}
```

Indeed each missing cell costs a factor at most $`u`$ in the
second product, each discounted cell at most $`z`$, since
$`1-\sum a_i\le\prod(1-a_i)`$ for nonnegative fractions of
total at most one. This gives the last case immediately.

### Why displacements are necessary

Consider an outside row $`a`$. Read its three colors on the base
columns. For a cell $`y`$ in that row to contribute **one** at
$`(i,j)`$, the two colors on the other columns must be distinct
and both must lie in the union of row $`i`$ and column $`j`$ in the
base palette. All colors outside that union survive in the new
grid. If at most one of the three entries misses its own column,
this requirement permits **at most one possible target row** $`i`$.
The check enumerates all $`9^3`$ ordered color triples and all
nine targets. It tests only this necessary condition. Assign the
row to that $`i`$, or arbitrarily when none is possible. A base
row is assigned to itself. The column argument is identical.

If at most one cell is missing, both axes admit these assignments
throughout. Every cell of weight one therefore goes to its assigned
Cartesian class. At least $`b`$ of the cells must be missing or
discounted by the size comparison, proving the first two cases.
When two cells are missing, at least one axis still has an assignment
throughout. To prevent assignment on both would require at least
two errors on outside rows at base columns and two others on
outside columns at base rows. On the assigned axis one of the
three groups has at most two positions. Its three colors together
get at most 16 unit contributions out of at least $`16+l`$ cells,
so at least $`l`$ cells are missing or discounted. This proves (3).

For each profile the [integer check](../checks/palette.py) bounds (2)
and (3) by raising the product comparisons to common powers.
The largest of these bounds after taking one ninth of the log
is about 2.817544. The largest plain profile left out of the
table gives about 2.817634. No floating-point decision is used.
This bound does not require exact decoding on any grid. It also
does not address a receiver whose effects overlap across all
these classes or whose choice is only made after more exchanges.
