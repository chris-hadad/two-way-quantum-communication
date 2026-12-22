# No deterministic report beats silence on two blocks

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#first-measurements)

Write the 25 pairs of possible survivor names in a five-by-five
grid. Color each cell by the answer Bob will give. He measures
only the color. Alice knows two occupied rows and two occupied
columns. Her problem is to choose cuts separating the rows and
columns without knowing which corner of that rectangle survived.

**For every coloring, every joint preparation and every
stochastic joint reply,**

```math
             H(X\mid E,S,R)\le\ln 6 .
```

The [silent choice](first-tests.md#two-benchmarks) attains this
bound, about 2.585 ebits per two saved blocks on repetition.
This is a computer-assisted proof in the [specified order](first-tests.md).
The cuts giving a large count of favorable corners need not work
well on the rest of the grid.

## A grid that defeats the first count

Distinguish the top two rows and the leftmost two columns.

~~~text
00000
11111
00000
00001
11111
~~~

Alice can choose one cut pair for color 0 and another for color 1.
At each corner count the cells of its color in its quadrant of
the chosen cuts. The quadrant is the product of the two sides
opposite the lost names. The count is an upper bound on the
conditional rank.

The top corners can have counts 6 and 8. Use rows 0, 2, 3
together and columns 0, 2 together, numbering from zero.
The lower corners can have counts 6 and 5 in some order.
For example put rows 1, 3, 4 together and columns 0, 2, 3
together. Each choice separates the distinguished pairs. The
product can therefore reach 1,440, above $`6^4=1{,}296`$.

Averaging the logs of the four counts cannot prove the result
on this rectangle. To exploit the many possible survivors in
one quadrant, however, other occupied rectangles need enough
probability too. We can account for them with 100 weights.

## A common forecast

Let a denote a pair word, with corners $`C(a)`$. Write $`e_a(x)`$
for the opposite corner and $`A(y,e)`$ for the rectangle of two
cells differing in both coordinates. Choose a positive weight
$`w(a)`$ on every rectangle. Given loss e and reports s,r, use

```math
\begin{aligned}
 D(e,s,r)&=\{y:f(y)=s,\ r\text{ separates }y\text{ from }e
                                  \text{ on both axes}\},\\
 Z_w(e,s,r)&=\sum_{y\in D(e,s,r)}w(A(y,e)).
\end{aligned}
```

Here f is the coloring. On a nonempty row predict y with
probability $`w(A(y,e))/Z_w(e,s,r)`$. This assigns positive
weight on the entire physical support. By nonnegative relative
entropy, the true conditional entropy is at most the mean negative
logarithm of this prediction.

For each rectangle define

```math
\begin{aligned}
 P_a(w)&=\prod_{s\in f(C(a))}
 \ \max_{r\ \mathrm{crossing}\ a}
       \prod_{\substack{x\in C(a)\\ f(x)=s}} Z_w(e_a(x),s,r),\\
 T_a(w)&=P_a(w)^{1/4}/6 .
\end{aligned}
```

The orientations are equally likely at a. The corners with
the same color use **one common stochastic law** for r. The
average of the sum of their log terms is bounded by the largest
such sum. This explains the maximum outside the inner product.
Taking separate maxima at the four corners would even give
$`16^4`$ for a constant color and unit weights.

After averaging over a we obtain

```math
 Y\le\sum_a\pi(a)\left[\tfrac14\ln P_a(w)-\ln w(a)\right].
```

So one vector with $`T_a(w)\le w(a)`$ for every a suffices.
This is a [monotone homogeneous comparison](../REFERENCES.md#first-measurements).
Only its elementary inequality above is needed.

## Which colorings need a calculation?

Choose a maximizing cut pair for each color on the rectangle.
The four survivor sets are disjoint. Different colors cannot
share a cell. Two corners of the same color use different
quadrants of the **same** cuts. If their total count over all
four sets is at most 24, the geometric mean is at most six.

Let $`u_a`$ count the union obtained by allowing each corner
every cell of its color differing from its opposite corner in
both coordinates. The four survivor sets lie in this union.
It remains to treat $`u_a=25`$. For four corners of one color
we can multiply the full quadrant sizes. Their product is
$`[i(5-i)j(5-j)]^2\le6^4`$ where i and j are the two side
sizes. Otherwise all colors in the grid must appear on the
rectangle. Every cell in either distinguished row must have
one of that row's two corner colors. The opposite corners exclude
it from the other row's sets. The analogous restriction holds
on the two distinguished columns.

## Three rounds of integer weights

Start with $`w_0(a)=576`$ for every a. Use

```math
\begin{aligned}
 w_1(a)&=24\min(24,u_a),\\
 w_{j+1}(a)&=\min(w_j(a),\lceil T_a(w_j)\rceil),\quad j=1,2 .
\end{aligned}
```

The map T is nondecreasing in all entries. The weights stay
positive and never increase. At any strict decrease the new
weight covers at least T evaluated on the preceding vector.
For the first step this follows by bounding the four counts'
geometric mean by $`u_a/4`$. Use the last strict decrease to
see that any coordinate ending below 576 satisfies the desired
inequality at the end.

If a coordinate keeps its initial weight, success at **any**
round suffices by monotonicity. In particular the easy cases
above pass at round zero. Each remaining case can be checked
with a single distinguished rectangle, always computing weights
by the same rule on all 100 rectangles. The qualifying vector
for the entire coloring is $`w_3`$.

## Exhaustion on the grid

Permute the distinguished rows and columns to the top left.
Interchange them within their pairs, transpose and rename colors.
The six nonconstant corner patterns below remain. Sort the
first two cells of the other three rows as a list of three
ordered pairs. Independently sort the corresponding three
columns. Neither operation affects the other strip. If there
are d allowed pairs, there are $`\binom{d+2}{3}`$ such lists.
Fill the remaining nine cells in every way with the available
colors. At four distinct corners this gives
$`20\cdot20\cdot4^9`$ cases. Duplicate representatives do no harm.

The entries show the first round that passes on the distinguished
rectangle. Corner colors are in row order.

| Corners | Cases | Initial | First | Second | Third |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0123 | 104,857,600 | 56,082,076 | 48,775,412 | 112 | 0 |
| 0012 | 1,574,640 | 669,620 | 902,436 | 2,584 | 0 |
| 0120 | 7,873,200 | 7,866,812 | 6,292 | 96 | 0 |
| 0011 | 10,240 | 1,636 | 1,280 | 7,270 | 54 |
| 0110 | 204,800 | 204,800 | 0 | 0 | 0 |
| 0001 | 8,192 | 7,629 | 130 | 355 | 78 |

The [integer check](../checks/detectors/rectangles.cpp) verifies
all 114,528,672 cases. Each rectangle allows eight cuts per axis
by assigning the three free names to either side. A color at
one corner can use the full eligible set by isolating the two
lost names. For repeated colors take all 64 joint choices.
The rounded update uses integer comparisons with $`(6t)^4`$.
Each sum is at most $`16\cdot576`$ so even the crude product
fits in 64 unsigned bits.

At the opening grid, the products on the distinguished rectangle
in the four rounds, starting at weight 576, are

~~~text
158508452413440
157187548643328
149093174568960
140792655790080
~~~

Only the last is below $`(6\cdot576)^4=142657607172096`$.
The check also verifies all 100 inequalities directly for that
coloring. [Run the checks](../checks/README.md#first-measurements).

## What extends

On disjoint pairs of blocks with separate deterministic tests
and all their answers retained, these bounds add even with a
joint preparation and a single joint reply. Drop the other
losses, cuts and answers in each pair's marginal entropy upper
bound. Given its occupied pairs and color, its orientation is
independent of all other pairs and their coins. Averaging over
those variables therefore gives a legal local reply. This is
the [same grouping argument](timing.md#growth) used for a
compulsory test.

The disjointness proof needs one actual color per cell. Drawing
a random deterministic rule and also reporting which one was
drawn can reduce the remaining entropy. For overlapping likelihoods see the
[proof for a noisy binary property](two-noisy.md).
