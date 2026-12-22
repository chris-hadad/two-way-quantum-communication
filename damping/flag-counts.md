# Counting active orientations at four, five and six flags

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

With four balanced cuts, **six** orientations can earn a refund on the
same reply. Their combined refund can come within half a percent of
the bound we need. Counting the boxes large enough to qualify leaves
eleven candidates. What prevents the other five from adding to the bill?

The constraint throughout these three lengths is that every orientation
of one reply uses the **same law on pairs**. At four flags this limits
how two survivor sets can intersect. At five we need to compare as many
as ten sets at once. At six a probability for a single endpoint can
restrict a whole family of boxes.

[Four flags](#four-flags) · [Five flags](#five-flags) · [Six flags](#six-flags)

[Main reduction](three-reports.md) · [Three flags](three-words.md) ·
[Seven through twenty-four](opposite-chains.md)

## What to check first

Use Appendix D of the [record](../paper/record.pdf)
([Typst source](../paper/record.typ)). Fix a possible first answer
and one separating reply. Before weighting by that answer's likelihood,
let $`Q`$ be the conditional law of the occupied pairs. Each choice
of survivor sides is an orientation. Its box contains every word on
those sides. Call the larger side high and the smaller side low.
A balanced cut has side sizes two and three, a singleton cut one and four.

Let $`d=2^n`$, $`D=(5/2)^n`$ and $`\Delta=\ln D-H(X\mid E,S,R)`$.
The [scalar bound](three-reports.md) gives a nonnegative refund
$`𝓡_i`$ for each orientation. Call it active if this refund is
positive. Use one choice of fee $`f`$ and parameter $`\lambda`$
for **all** reply shapes at that length. Appendix D gives

```math
 \sum_i 𝓡_i\le M
 \quad\Longrightarrow\quad
 \Delta\ge f-\frac{JM}{d},
 \qquad J=\sum_s\max_x b_s(x).
```

The sum bound must hold at every hypothetical reply. The maximum
uses all survivor words, even unused ones. The first likelihoods
can be stochastic. Their largest values enter only when summing
the refunds.

| Flags | Fee | $`\lambda`$ | $`M`$ | Deficit at $`J=3`$ | Deficit at $`J=3.0007`$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | .013 | .987 | .0526592 | .0031264 | .00312409616 |
| 5 | .0162 | .9838 | .131072 | .003912 | .0039091328 |
| 6 | .024 | .95 | .4048 | .005025 | .0050205725 |

The last two columns are lower bounds in nats per collection. Each
exceeds $`.000781n`$, excluding a tie with the triple-rail slope.
At four and five flags the programs also use $`R_i=D𝓡_i`$.
The corresponding limits on $`\sum_i R_i`$ are 2.057 and 12.8.

In each program start at `prices()`. The shared
[geometry routines](../checks/flag_geometry.py) limit the size of
the survivor set $`C_i`$ of an active cell and the squared distance
from $`\sqrt Q`$ to vectors uniform on $`C_i`$ at each loss. Two
such approximations must point in nearly the same direction. The
angle test compares this requirement with the overlap allowed by
the two sets. When a side changes, group the words by their names on
the changed coordinates. The lists of group sizes are the fiber
counts in the programs.

## Four flags

**How close can six cells come?** Take a uniform crossing pair at
each of four balanced cuts, independently, and a constant positive
answer likelihood. In a box of volume $`V`$ the survivor is uniform
and independent of the loss. The affinity in Appendix D is one, so

```math
 R_i=D\left[\ln(V/D)+1-.987\,V/D\right]_+ .
```

Only the six boxes with two low sides earn a refund. Each has volume
36 and together they give $`2.04769\ldots`$ against 2.057.
In [four_flags.py](../checks/four_flags.py), `examples()` checks this
case and a correlated example with four active 40-word sets.

**Why extra cells are difficult.** Appendix E.4 restricts active set
sizes to 34 through 46. Four cells cost at most $`4(.509)`$.
To see how a fifth can fail, consider two singleton cuts and assume
the all-high cell is absent. Five active cells would then use every
remaining candidate. Two each lower one singleton, two each lower
one balanced axis, and one lowers both balanced axes.

Compare either cell lowering one balanced axis to both cells
lowering a singleton. Each comparison bounds how much squared norm
the normalized survivor indicator loses on averaging over the common
axes. These averages commute, so adding the two losses bounds the
loss on their union. The union has volume 48. Filling whole fibers
first gives a lower bound on that loss. In Appendix E.5 the two
estimates conflict at every size except 44. Even that exception is
affordable. Both cells lowering one balanced axis must have size 44,
so the total is at most $`2(.2840)+.509+2(.3413)=1.7596`$.

Follow `lists()` into `averaging()` for the two union tests and
`switches()` for restrictions from a change on one axis.
`low_edges()` checks the 14 surviving list pairs with 18 common
survivors, including a comparison to another 36-word box.
`one_singleton()` splits the all-high refund between two neighbors.
Appendix E.6 combines the cases and E.7 gives the arithmetic.

## Five flags

**Why the counts must be integers.** In [five_flags.py](../checks/five_flags.py),
`balanced_switches()` compares a high set of size $`m`$ with its
low neighbor of size $`\ell`$. Let $`r`$ be the least of the three
high counts. One consequence is that $`m-4r\le64`$ forces $`m\ge94`$.
At $`(m,\ell,r)=(92,85,7)`$, splitting the other 85 high words
and the 85 low words evenly into halves would pass the angle test.
With integral counts the maximum sum of squared pairwise minima
is 7239, too small. Appendix F.2 explains why only the breakpoints
of a piecewise convex function need checking.

Active sizes are 83 through 118. Eight cells cost at most
$`8(1.595)=12.76`$. For larger families, `singleton_switches()`
limits how many words can lie off one high name. `one_singleton()`
uses a rare high name to exclude active boxes of volume 96.
`all_balanced()` tests the commuting averages and the count of
marked vertices in Appendix F.3. The remaining case has nine or
ten active boxes, each with sides $`2,2,3,3,3`$.

**Why size 98 loses to size 108.** The nearest integer to $`D`$ is
98, but no product of subsets of these five sides has that size.
Appendix F.4 uses the [two-copy product test of Harrow and Montanaro](https://arxiv.org/abs/1001.0017v6).
Its failure probability on a normalized indicator is one minus
the mean purity over subsets of the axes.

Our recurrence bounds this failure using just the slice sizes.
`slice_cost()` takes the stronger of two losses for each pair of
slices, one from their unequal sizes and one inherited from the
smaller boxes. `product_losses()` minimizes over all size lists for
a fixed split, then takes the best bound over possible split axes.
The failure is above .048 at 98 and zero at 108.

In `middle()` the parity count six controls how many of the ten
orientations can escape a given nontrivial swap constraint. With
the resulting penalty, the maximum occurs at 108 for both family
sizes. Here the code returns to **normalized** refunds. The two
upper bounds .114062 and .126735 are both below .131072.

## Six flags

**When two neighbors cost only one unit.** In Appendix F.5 a
balanced axis is strong if each of its three high names belongs
to the pair with probability at least .14 under $`Q`$. An edge
changes one axis. If it is strong or its low box has volume 216,
the two refunds sum to at most $`p=.025296`$. When both conditions
hold, we may count the low refund twice for that same price.

In [six_flags.py](../checks/six_flags.py), `adjacent()` tests
these alternatives on sizes 204 through 319. Two details matter.

- Volume 216 gives a common volume of 108. A set with at most
  216 members in a larger box gives no such restriction.
- With high counts $`(102,102,102)`$ and low counts $`(102,102)`$,
  the factor $`1-\sqrt{2r/\ell}`$ vanishes. The code compares
  losses directly. The size bounds alone cover this case.

For six strong axes, Appendix F.6 gives a short way to check the
total. Active cells have three through six high sides. Between
successive levels there are 60, 30 and 6 edges. Give each edge
weight $`1/6`$. Every three-high cell occurs three times with
coefficient two because its volume is 216. Every other cell occurs
six times. The total cost is $`(60+30+6)/6=16`$ units.

`weak_highs()` bounds the levels when some high names have smaller
probability. With singleton cuts, `singleton_switches()` limits
the number of words outside a dominant name, and `concentration()`
rules out refunds when too much mass lies in a small set.
Appendix F.7 counts these shapes using the slightly larger unit
.0253, giving $`M=16(.0253)=.4048`$. The fee and parameter stay
fixed. In particular the shift $`f+\lambda-1=-.026`$ remains in
the refund throughout. Appendix F.8 records the rounding conventions.
