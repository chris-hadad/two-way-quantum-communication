# Four flags and the price of choosing an order

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

A uniform row of 39 possible survivors already earns enough to
beat three rails on four saved flags. In fact
$`39^3=59319>59049=3^{10}`$. Can both labs preserve rows
that good often enough?

With Bob reporting first and Alice choosing separating cuts in
reply, **no finite number of answers suffices**. With a complete
list of diagonal product operators and the same separating cuts,
the optimum lies above the target. In nats per collection of four,

```math
 Y_{\mathrm{ordered}}\le 3.66203
 < \frac{10}{3}\ln 3
 < \frac{15\ln39+\ln40}{16}
 = \max Y_{\mathrm{list}} .
```

Both comparisons include every outcome at its original weight.
The ordered bound allows arbitrary correlations in the input
and arbitrary stochastic rules. The complete list attains its
optimum on the original uniform input. This distinction matters
for the [two high-loss conversions](counted.md#two-normalizations).
It leaves ordinary two-way capacity open.

[Four answers at other lengths](four-answers.md) ·
[Theorem 5 and Appendix I](../paper/record.pdf) ·
[Editable proof](../paper/record.typ)

## What a local decision divides

In a [saved flag](counted.md#what-each-lab-can-do) Alice holds a
pair of occupied sites out of five. Bob holds the survivor. The
other site was lost. In the announced coordinates take any joint
law p on four pairs. Each word of pairs has 16 equally likely
orientations given that word. Write X for the survivors and E
for the losses.

Start with two lists of squared weights. Alice has $`\alpha=p`$
and Bob has $`\beta=1`$ on all 625 words. Call a pair word and
a survivor word a match if each survivor belongs to its pair.
The matched mass $`\pi`$ is the sum of $`\alpha\beta`$ over
matches, initially 16.

* Bob's report S divides his list by multiplying it by the
  likelihood of each answer. The resulting lists sum to the
  original one at every word, including words that never occur.
* At fixed S, Alice's reply R divides her list. Her rule has the
  same value at all orientations of a given pair word. At each
  position its cut separates the two endpoints.
* Bob reads just the sides containing his survivors. Alice reads
  just the opposite endpoints. At fixed E and R the sides were
  already determined. Alice recovers E without measuring the
  environment.

Each actual outcome uses one nonnegative square root. Nothing
in these steps reads a finer outcome and then erases it.

At a fixed loss e, each surviving word u lies in the box of sides
opposite e. Label Alice's pair word $`e\cup u`$ by u. Her final
list z and Bob's final list t are now indexed by the same box,
with at most four names per axis. On any subset of axes the test
for membership in the pair becomes **equality of the two labels**
on those axes. Keep entries even if only one list has them.

```math
 \pi=\sum_u z_u t_u,\qquad
 \Pr(\text{leaf})=\frac{\pi}{16},\qquad
 q_u=\frac{z_u t_u}{\pi}\quad(\pi>0).
```

The Schmidt probabilities are q. Their mean entropy is exactly
$`Y=H(X\mid E,S,R)`$ on repetition, by Proposition 1 of the
[record](../paper/record.pdf). At zero matched mass the payment
is zero. Rejections can be completed with legal cuts for an
upper bound.

## Four ways to arrange the same words

We want a price P whose sum can only decrease when one list is
divided. At a leaf it must cover $`\pi H(q)`$. Then the root
price divided by 16 bounds Y. A complete list of products can
lack such a sequence of local divisions.

Choose one position for the row and keep the other three
together as the column. Write a pair word as $`(T,U)`$ and a
survivor word as $`(i,j)`$. At a crossing of T and j use

```math
\begin{aligned}
 A&=\sum_U\alpha(T,U), & Q&=\sum_{U:\,j\in U}\alpha(T,U),\\
 C&=\sum_i\beta(i,j), & V&=\sum_{i\in T}\beta(i,j).
\end{aligned}
```

Here $`j\in U`$ requires all three incidences. Put $`k=36`$,
$`h=11/2`$, $`f=A-kQ`$ and $`g=C-hV`$. Sum over crossings to get

```math
 G_0=\sum_{T,j}\left(fg-[-f]_+[-g]_+\right),
 \qquad [v]_+=\max(v,0).
```

Keep the full product except when both factors are negative,
when the summand is zero. This removes a positive contribution
when both incidence fractions are large. It keeps negative
contributions when just one fraction is large. For $`G_1`$
exchange the axes and the thresholds. With $`\pi_R,\pi_C`$
the masses requiring only row or only column incidence, use

```math
\begin{aligned}
 P_{\mathrm{split}}&=
 a\|\alpha\|_1\|\beta\|_1+b\pi+c\pi_C+d\pi_R
             +\frac L2(G_0+G_1),\\
 a&=.0233081875,\qquad b=2.59067639453125,\\
 c&=.0327957,\qquad d=.00504885,\qquad L=.00291 .
\end{aligned}
```

Take P to be the average over all four choices of row position.
With one list held fixed each subtracted product of positive
parts is convex in the other. Thus P is concave and homogeneous
in each list separately. This gives the required direction under
division, for example $`P(z_1+z_2,t)\ge P(z_1,t)+P(z_2,t)`$.

At the root the second factors are $`5-2h`$ and $`125-8k`$,
both negative. The crossed sums are nonpositive for **every p**.
There are 40 column hits and 250 row hits per pair word. Hence

```math
 \frac{P}{16}\le
 \frac{625}{16}a+b+\frac52c+\frac{125}{8}d=3.66203.
```

## A test with zero probability

Put one unit of Alice's list on the pair 04 at all four positions
and one unit of Bob's list on 1000. Only the first site misses.
These lists cannot give a physical match, so their price must
cover zero.

If the first position is the row, the column hits and the price
is $`a+c-35L=-.0457461125`$. Each other choice hits on the
row alone, giving $`a+d-4.5L=.0152620375`$. The average is

```math
 \frac{-.0457461125+3(.0152620375)}4=.00001 .
```

There is little room to spare. For at most two hits the column
always misses and each split gives either the positive row-only
value or $`a+L`$. A full match costs $`D_*=a+b+c+d`$.
Dividing into point masses proves positivity when both lists
are nonzero, even with no match. If either list vanishes so does P.

Could better thresholds make **one split** suffice? Consider
any price summing $`AC\,\Phi(Q/A,V/C)`$, with zero at $`AC=0`$
and $`\Phi`$ concave in each argument separately. Allow also
the exchanged orientation. On the tests below its fractions
reverse and the corresponding total weights agree, so it can
be included in the same function.

At a uniform root the price per match is
$`(625/16)\Phi(8/125,2/5)`$. On a leaf with both lists equal
to the indicator of a rectangle of r columns and s rows,
the price per match is $`rs\,\Phi(1/r,1/s)`$. It must cover
$`\ln(rs)`$. For a union of rectangles with no shared row or
column, include also the crossings between rectangles, where
both fractions vanish. The null test above, with the first
position as row, requires $`\Phi(1,0)\ge0`$.

The first step of the obstruction writes
$`2/5=(3/5)(1/3)+(2/5)(1/2)`$. Concavity bounds the root
price below by the corresponding combination at those two
fractions. Continue varying just one argument at a time.
After nine steps the coefficients give a weighted mean of
six rectangle tests plus $`(7/80)\Phi(1,0)`$. Their required
payments alone exceed **3.662637565326** nats per match.
See Appendix I.8 and `jensen` in
[the exact calculation](../checks/four_axis.py).
These are tests of a proposed inequality. They impose no
physical way to choose the six supports.

## How the bound covers arbitrary real weights

At a leaf the two factors at cell $`(i,j)`$ are
$`z_{i+}-kz_{ij}`$ and $`t_{+j}-ht_{ij}`$, with + denoting
summation. Exchange z and t for the other orientation.
The entropy only sees the products $`z_u t_u`$. Moving weight
between z and t while keeping every product fixed can still
change the price.

### How many cells can matter?

Suppose the price fails somewhere. Add the least nonnegative
multiple of $`\sum_{u\ne v}z_ut_v`$ that makes the bound true
everywhere. The multiple one suffices by

```math
 \pi H(q)\le 2\pi\ln\sum_u\sqrt{q_u}
          \le \|z\|_1\|t\|_1-\pi .
```

On unit-sum lists compactness gives equality somewhere at the
least multiple. Call this a contact. The price is strictly
positive at zero matched mass, and deleting an entry present
on only one side would strictly reduce the price without
changing the payment. Thus at contact the lists have common
support. Rescale to $`\pi=1`$. Its size m is at least 15 since
the diagonal alone pays $`D_*>\ln14`$.

Multiply both weights at one cell of mass q by a common factor s.
In the augmented price the bilinear part contributes a quadratic
$`D_0 q s^2`$, where $`D_0=D_*+L(k-1)(h-1)`$. Removing it leaves
a concave function of s. At the chosen cell the two positive
parts in the subtraction are convex, nonnegative and increasing
where positive. At other cells at most one factor varies.
The derivative of the payment less the same quadratic at one
therefore gives an upper tangent. Testing at zero, which deletes
the cell, gives

```math
 -2q\ln q\le -q\ln q-(1-q)\ln(1-q)+D_0 q .
```

Consequently $`-\ln q < D_0+1 < \ln61`$. Every mass exceeds
$`1/61`$ and at most 60 cells remain.

Mark a crossing when it uses the full product, including ties.
Freeze those marks at contact. An unmarked crossing remains
zero nearby and a marked crossing is always bounded above by
the full product. The resulting bilinear form touches the
payment from above after the added multiple is included.
Write its augmented coefficients as $`B'_{uv}`$. Differentiating
in each list separately gives

```math
 -q_u\ln q_u
   =\sum_v B'_{uv}z_ut_v
   =\sum_v B'_{vu}z_vt_u .
```

Put $`x_u=\sqrt{m q_u}`$, $`T=\sum_u x_u`$ and $`X=\max_u x_u`$.
Average the two expressions at a largest cell u and divide
by $`q_u`$. By the arithmetic–geometric mean inequality each
other cell v contributes at least
$`\sqrt{B'_{uv}B'_{vu}}\,x_v/X`$. At most twelve other cells
differ from u in just one position. For these neighbors the
eight marks at the largest cell determine lower bounds for
both directions, giving only 256 patterns. All other cells
share at most two rows across the four splits and no column.

This gives a decreasing test in X for each mark count.
Appendix I.3 derives the test. The functions `nearest` and
`limits` exclude sizes 15 through 20 even at $`X=1`$. For
each remaining size they give bounds

```math
 \ell\le x_u < U,\qquad T\ge T_0>16U .
```

Here $`\ell`$ is $`\sqrt{m/61}`$ rounded down to five decimal
places. For instance, summing $`(X-x_u)(x_u-\ell)\ge0`$ gives
$`T\ge m(1+\ell X)/(\ell+X)`$. The grid only rounds bounds
on the interval. It never restricts the probabilities.

### Where the two lists can differ

Write $`z_u=x_u e^{y_u}/\sqrt m`$ and
$`t_u=x_u e^{-y_u}/\sqrt m`$. Reciprocal rescaling lets us
take $`\sum_u x_u y_u=0`$. Return to the **original** price
with marks frozen at contact. In m times this price the term
in direction u to v contains $`x_u x_v e^{y_u-y_v}`$. All
coefficients are positive. Away from neighbors both directions
have coefficient at least $`A_f=a+(d-L(h-1))/2>0`$.

Expand to first order at $`y=0`$. Reserve that common part
on each non-neighbor pair and use $`2\cosh w-2\ge w^2`$.
The rest pays its tangent. The sum of
$`x_u x_v(y_u-y_v)^2`$ on all unordered pairs is
$`T\sum_u x_u y_u^2`$. To remove neighbors, subtract the
corresponding sums within columns on each axis. A column of
degree j has total x weight at most $`jU`$. Each neighbor
pair belongs to exactly one such column. After averaging we
can therefore keep, per cell in a split,

```math
 A_f(T_0-4jU)x_u y_u^2 .
```

This is positive for every degree through four whenever
$`y_u\ne0`$. It pays for precisely the terms that can have a
linear dependence on y. With zero or two marks at a crossing,
the linear terms vanish by exchange symmetry. At a single mark,
write R and C for the row and column sums of x and use bars for
the x-weighted means of y. Up to sign the linear term is

```math
 \frac L2\left[
 R(hx_u-C)(y_u-\bar y_R)-C(kx_u-R)(y_u-\bar y_C)
 \right].
```

Divide the reserved quadratic between rows and columns.
Column centering contracts the weighted sum of squares. On
a row the assigned share can vary from cell to cell. Appendix
I.4 bounds the increase under centering by the product of the
weighted means of the assignment and its reciprocal. Completing
the two squares leaves a cost depending only on $`x_u,R,C`$
and the row and column degrees. Omit the corresponding term
on a line of degree one, where the deviation vanishes.

### From cell costs to six quadratics

At $`y=0`$ missing crossings are marked twice. They contribute
L times the product of their row and column sums. Put these
terms and the four basic bilinear terms in a matrix M. At a
present cell with n marks in a split the remaining term is

```math
 \frac{nL}{2}(kx_u-R)(hx_u-C).
```

The entropy supplies a second source of control. Put
$`V=\sum_u(x_u-1)^2`$. The difference $`m\ln m-mH(q)`$ is the
sum of $`2x_u^2\ln x_u-x_u^2+1`$. Dividing this last function
by $`(x_u-1)^2`$ gives an increasing function with limit two
at one and derivative at least $`2/(3U)`$ on the interval.
Take $`\rho`$ to be a lower bound on this ratio at $`\ell`$.
Then the entropy difference covers $`\rho V`$ plus a cubic
remainder $`2(x_u-\ell)(x_u-1)^2/(3U)`$ per cell.

For row degree r set $`s=R/r`$. The sum of
$`(x_u-s)^2+(s-1)^2`$ is V. The same identity holds for
column means. Spend $`\sigma V`$ on rows and $`\tau V`$ on
columns. Combine these local terms with the cubic remainder,
the marked term and the deduction for a single mark. Add
$`\theta_r s(s-x_u)`$ to improve the pointwise bound at no
net cost, since it sums to zero on a row. Multiplication by
$`x_u>0`$ gives a polynomial of degrees at most $`(4,2,2)`$
in the entry and its two means. Use the same interval for
all three, with a singleton mean equal to the entry. For
the row mean also use $`r s^2\le m-(m-r)\ell^2`$ by
Cauchy–Schwarz.

The function `charge` interpolates the polynomial exactly in
the Bernstein basis. The basis functions are nonnegative. If
adding a proposed charge times $`x_u`$ makes all coefficients
nonnegative, the charge works on the entire box. Bisect a
box when needed. Include the four millionths of allowance
in the returned bound. Maximizing over zero, one and two
marks gives a cost $`e_{rj}`$. A cell with $`r+j>m+1`$ cannot
occur. The resulting lower bound for $`m(P-H(q))`$ is the
**average** of

```math
 x^{\mathrm T}Mx-m t_0+(\rho-\sigma-\tau)V
                   -\sum_u e_{rj},\qquad t_0\ge\ln m .
```

To see why the computation can finish, expand the quadratic
about the all-ones vector. Its missing-corner entries lie
between zero and L. Only opposite signs of $`x_u-1`$ can hurt,
costing at most $`LmV/2`$ by Cauchy–Schwarz. The row and column
matrices are positive semidefinite. Center by a scalar
$`\eta`$ and use $`\sum_u x_u^2=m`$. The remaining quadratic
coefficient is at least

```math
 \rho+b-t_0-\eta-Lm/2-\sigma-\tau\ge\lambda>0.
```

The program checks this inequality for each profile. Complete
one square per cell. With $`\delta_u`$ the row sum of M at u
minus $`t_0+\eta`$, the bound becomes

```math
 m\eta+\sum_u\left(\delta_u-\frac{\delta_u^2}{\lambda}
                         -e_{rj}\right).
```

In a fixed table row the other three rows can each be present
or absent in a column. Their individual frequencies are the
pairwise row overlaps divided by the row degree. Bound the
square of a sum of three deviations by three times the sum
of squares. This removes every unknown joint frequency.
Appendix I.6 obtains one quadratic for each of the six pairs
of rows. Minimize each independently from zero to the smaller
degree, skipping empty rows. Charge every row at its worst
cost for column degrees one through three. Any extra cost at
degree four can be put on the overlap of the first two rows,
since every full column meets both. When either is empty
there is no such column.

Finally choose a cell uniformly on the support, regardless
of q. The four coordinate entropies sum to at least $`\ln m`$.
Hence the average over splits of

```math
 \frac1m\sum_i r_i\ln r_i-\frac34\ln m
```

is nonpositive, with empty rows contributing zero. Add a fixed
nonnegative multiple for this m to each bound after division
by m. This helps the most concentrated row profiles and leaves
the average a valid lower bound.

## Checking the closest case

The [four-axis program](../checks/four_axis.py) tests **31,124**
sorted degree profiles at sizes 21 through 60. The smallest
adjusted bound occurs at $`m=40`$ with degrees $`(0,13,13,14)`$.
Here is a check on the scale and signs of the calculation.

The interval endpoints are .80977 and 1.23342. The upper log
is 3.6888794542. The multiplier on the auxiliary entropy is
zero and $`\lambda=.38`$. Each cell charge in the nonempty
rows is .000004. There are just three overlap quadratics.
All three have their minimum on the allowed interval at
overlap 13. The pair of equal degrees costs zero there.
Each 13–14 pair costs less than .000035312 after division
by $`m\lambda`$ in the scaled calculation in `worst`.
The centering constant is .00016540283125 and the deduction
for the squared deviations of the row means at the reference
overlaps is less than .000001554. Thus the lower bound exceeds

```math
 .00016540283125-.000001554-2(.000035312)-.000004
   > .000089 .
```

The actual checked value starts .0000892263. Even the
unaugmented price strictly beats the payment at any possible
contact, a contradiction. This margin excludes contact. The
physical upper bound remains the root value 3.66203.

## How a complete list reaches ranks 39 and 40

Return to four uniform flags. Allow one diagonal product
operator per announced outcome l with squared entries
$`\alpha_l(A)\beta_l(y)`$. Its cuts must separate every
pair word A with $`\alpha_l(A)>0`$. Require only the joint
completeness condition

```math
 \sum_l\alpha_l(A)\beta_l(y)=1
       \qquad\text{for all }A,y .
```

The incompatible inputs in this equation give a sharp bound.
Keep the normalization from the ordered proof by including
the pair probability $`10^{-4}`$ in z. At fixed l and loss e,
write U for the opposite box. The row's contribution to the
mean of $`K(q)=(\sum_u\sqrt{q_u})^2`$ satisfies

```math
 \frac1{16}\left(\sum_{u\in U}\sqrt{z_u t_u}\right)^2
 \le \frac1{16}\sum_{u,y\in U}z_u t_y .
```

For fixed l, a supported A and **any** y, choose in each pair
the endpoint on y's side. This is the unique orientation u
whose box contains y. It determines the loss. Summing the right
side now uses completeness exactly once per input pair, giving
$`625/16=39+1/16`$. Null rows are included in this calculation.

The [scalar bound](one-bit.md#lengths-1-and-2-and-a-support-budget-at-all-lengths)
maximizes $`H(q)-\lambda K(q)`$ at a uniform law on its support.
Take $`\lambda=\ln(40/39)`$. The maximizing ranks are 39 and
40, so interpolation gives the stated upper bound. Equality
requires those two ranks with probabilities 15/16 and 1/16.

### Why five templates work

For a set C of m words on the letters 0 through 3, project Bob
onto C and Alice onto the corresponding pair words formed by
adjoining 4 at each position. The cuts isolate 4. Of the
$`20^4`$ equally likely histories, exactly m survive, all at
loss 4444. The row is flat.

Include every simultaneous relabeling by independent permutations
of the five sites and a permutation of the four positions. For
group G use one outcome per template and group element, multiplying
the projector by $`\sqrt{20^4p_C/(m|G|)}`$. The total probability
for that template is $`p_C`$. These coefficients specify one
complete instrument. Announcing a template first and trying a
local projection would require accounting for its other outcomes.

Count mismatches d between a pair word and a survivor word.
The group is transitive at each d. The full counts, divided by
$`20^4`$, are $`\binom4d(3/2)^d`$, since a position has 20
hits and 30 misses. Within one product the mismatch count is
the Hamming distance between two template words. Thus the
probability-weighted mean of the **ordered** distance counts
divided by m must equal those five values.

For example, the first 39 words of a box of lengths 2, 3, 3, 3
in lexicographic order have 117 unordered pairs at distance
one and 264 at distance two. The first test works,
$`2(117)/39=6`$. The second fails, $`2(264)/39>27/2`$.
Appendix I.9 gives the five templates with weights
$`(48,1412,33,7,100)/1600`$. Only the last has rank 40. The
[orbit check](../checks/four_orbits.py) recovers all five
counts before division,

```math
 (160000,960000,2160000,2160000,810000).
```

Their sum is $`50^4`$. By transitivity every diagonal entry
of the total effect is one. The resulting mean exceeds the
target since $`(39^{15}40)^3>3^{160}`$.

### Could balanced cuts attain this optimum?

Equality in the upper bound saturates all the row comparisons.
Expand the square on the left of the Cauchy inequality. For
each ordered pair u,y, its summand before normalization is at
most $`(z_u t_y+z_y t_u)/2`$. Every slack is nonnegative.
Equality forces equality even after grouping by distance.
On a flat row, each group therefore contributes its ordered
distance count divided by rank, weighted by row probability.
The same count on the right still works by distance. Given
A and y, a disagreement between u and y is exactly a miss
between A and y, since the other endpoint lies on the opposite
side. Thus the target means at distances one and two are
6 and 27/2.

If every cut had sides two and three, every support would fit
in a four-dimensional ternary cube. Slice such a set along one
axis, with sizes $`i\ge j\ge k`$. Between slices at most
$`j+2k`$ unordered pairs have distance one, by intersection.
Add the three lower-dimensional maxima and maximize over slice
sizes, starting at zero in dimension zero. The resulting upper
bounds are 117 and 120 at sizes 39 and 40. Both give the required
six after doubling and dividing by rank. Thus **every positive
row must attain its bound**.

Equality requires nested slices on each axis. Relabel the letters
in decreasing order of slice size on each axis. This preserves
nesting on the other axes. Each slice must also attain its own
bound. The functions `opt` and `down` enumerate all nested
triples recursively at the maximizing sizes. The 108 and 252
resulting sets have respectively 264 and 276 unordered pairs
at distance two. This forces an excess of

```math
 \frac{15}{16}\frac{528}{39}+\frac1{16}\frac{552}{40}
             -\frac{27}{2}=\frac{57}{1040}.
```

So balanced cuts alone miss the exact list optimum. This
calculation leaves open how close they can come to it.

## Reproducing the calculations

From the repository root, with assertions enabled, run

```sh
python3 -IBS checks/four_axis.py
python3 -IBS checks/four_orbits.py
```

The first checks the one-split obstruction, root price,
continuous cell bounds and degree profiles. The second builds
the five supports, checks the diagonal counts and tests the
balanced restriction. Both use the Python standard library.

For a different use of the same price see the
[bound with a choice of hashing sender](four-local.md).
The [limitation from five flags onward](split-limits.md)
explains why combining all splits in the indicated class
eventually ceases to settle the ordered question. The
[proofs using loss probabilities and reversals](reversals.md)
at five through twelve flags use further restrictions from the
actual answer and reply laws.
