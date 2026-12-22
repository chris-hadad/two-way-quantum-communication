# Why testing every split stops working at five flags

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

At four saved flags, [splitting off each position in turn](four-axis.md)
and combining the four estimates puts the mean entanglement
below the three-rail target for **every finite answer alphabet**.
At five we can also try two positions against three. What if we
use every split at once and optimize over every separately
concave function of the two incidence fractions?

**Theorem.** For every $`n\ge5`$, there is a complete instrument
of diagonal product operators with separating cuts whose mean
pure-state entropy on the uniform input, in nats, satisfies

```math
 Y>n\left(\frac56\ln3+0.000018\right).
```

The same instrument passes the comparison between the root and
the sum over outcomes for **every** crossed price defined below.
It satisfies every bilinear identity on the input labels. Hence any
fixed sum of these prices that pays for all decoded tables must
give a root bound strictly above the leading target.

The distinction is between two requirements on a list of products.
The effects can sum to the identity. To implement them by local
measurements in order, each lab also has to account for all the
other outcomes of its operation at the moment it acts. The theorem
proves the first requirement and a collection of necessary tests
for the second. An ordered implementation remains unproved.

In particular the construction establishes no gain for the
[protocol with four actual answers](four-answers.md). In that
order Bob reports one of at most four values and Alice replies
with separating cuts. The [short-bank bounds](reversals.md)
and the [other length results](competing-answers.md) exclude a
leading tie at every length. The exclusion holds with every
finite first alphabet through six flags and [at seven](noisy-seven.md).

## The input and the unit of payment

A [saved flag](counted.md) has two sites occupied out of five.
Bob received one excitation. Alice kept the coherent pair label.
Write x for the surviving site and e for the lost one. Including
the inaccessible loss register, one flag is

```math
 \frac1{\sqrt{20}}\sum_{x\ne e}
 |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

Use n copies. Alice has a word a of pairs, Bob a word x of sites.
Write $`a\sim x`$ if every pair contains the corresponding site.
There are $`50^n`$ pairs of local labels, of which $`20^n`$ are
incident. For a product outcome let $`\alpha_a,\beta_x`$ be the
two lists of squared column norms, initially all ones. Its hit
mass and probability are

```math
 p=\sum_{a\sim x}\alpha_a\beta_x,
 \qquad \Pr(\text{outcome})=\frac{p}{20^n}.
```

In particular, p can vanish with both lists nonzero.

A cut at each position separates the two sites of Alice's pair.
Bob reads the side containing his survivor. Alice reads the
opposite endpoint, recovering the loss. Neither lab measures E.
With these records fixed, write $`a(e,x)`$ for the word of pairs
formed from e and x. The possible survivor names on each side
number at most four. On this box, incidence of $`a(e,x)`$ with
another survivor word y on any set of positions means precisely
that x and y agree there.

Put $`z_x=\alpha_{a(e,x)}`$ and $`t_x=\beta_x`$ on the decoded
box. The two local basis labels are distinct for distinct
survivors. The squared Schmidt coefficients are $`z_xt_x/p`$,
where now $`p=\sum_x z_xt_x`$. The required payment in nats
before dividing by $`20^n`$ is

```math
 pH\left((z_xt_x/p)_x\right)
```

when p is positive, and zero when p vanishes. The price must
cover the payment on every such table of nonnegative real
weights, including nonnegative payment on null paths. Rejected
paths also require a price of at least zero. The comparison
with three rails in the [two rate conversions](counted.md#two-normalizations)
uses the target $`(5/6)\ln3`$ nats per flag.

## Which prices can be combined?

Partition all positions into I and its complement J. For an
Alice row i on I and a Bob column j on J define

```math
\begin{aligned}
 A&=\sum_{a_I=i}\alpha_a,
 & Q&=\sum_{\substack{a_I=i\\a_J\sim j}}\alpha_a,\\
 B&=\sum_{x_J=j}\beta_x,
 & V&=\sum_{\substack{x_J=j\\i\sim x_I}}\beta_x .
\end{aligned}
```

Q tests Alice's remaining coordinates against Bob's column.
V tests Bob's remaining coordinates against Alice's row. The
price at this crossing is

```math
 AB\,\Phi(Q/A,V/B),
```

taken as zero if $`AB=0`$. The function $`\Phi`$ can be any
finite real separately concave function on the closed unit
square. It may differ from crossing to crossing and from split
to split. Either lab can supply the rows.

Why is this a useful price for an ordered measurement? When
Alice acts, the child values $`A_s,Q_s`$ sum to A and Q,
respectively. Bob's B and V stay fixed. For positive A and B,

```math
 \frac QA=\sum_{s:A_s>0}\frac{A_s}{A}\frac{Q_s}{A_s}.
```

Jensen's inequality in the first argument makes the sum of
child prices at most the parent price. Bob's turn uses the
second argument. A zero marginal stays zero on all children.
Thus each price pays for the sum of its final values in any
tree that divides one list at a time.

Allow finite sums of these prices and integrable mixtures with
nonnegative weights. Also allow arbitrary real bilinear terms

```math
 \sum_{a,x}c_{ax}\alpha_a\beta_x .
```

They obey equality at each division. Only the combined price
P needs to cover the terminal payments. For the instrument
below, with outcomes indexed by $`\ell`$, we will prove

```math
 \frac{P(\text{root})}{20^n}
 \ge \frac{\sum_\ell P(\ell)}{20^n}
 \ge Y .
```

The first inequality is the test of the instrument. The
second uses the terminal guarantee. This explains why high
entropy on even one complete list can defeat every upper
bound of this form.

Write $`D_k=(5/2)^k`$. At the uniform root with $`k=|I|`$,
each site has incidence fraction $`2/5`$. Thus the two ratios
are $`1/D_{n-k}`$ and $`1/D_k`$, in that order. With a common
function on the split, sum over all crossings and divide by
$`20^n`$. The root value is

```math
 D_n\Phi(1/D_{n-k},1/D_k).
```

Indeed $`\sum_{i,j}AB=50^n`$ at the root. We will first
establish the comparison in this normalization for each common
function. Symmetry of the instrument will give it at each
individual crossing.

## A complete list of products

Choose a set S of m distinct words on the names 0, 1, 2, 3.
At every position isolate site 4 by the cut. Use Alice's
projector onto the pair words $`a(e,x)`$ with $`e=(4,\ldots,4)`$
and $`x\in S`$, and Bob's projector onto S. Among the $`m^2`$ pairs of
labels kept by these projectors, exactly m are incident. They
have the same loss and equal amplitudes. This gives a flat
Schmidt spectrum of rank m, worth $`\ln m`$ nats.

To assign total probability w to this shape, give the product
of the two projectors a **squared** multiplier $`20^n w/m`$
before distributing the weight over relabelings. This makes
the total hit mass $`20^n w`$. We also use null products.
Keep a single pair word built from the all-zero
word and the same loss. On Bob's side keep one word with h
zeroes and $`n-h`$ ones, $`h < n`$. Give this product squared
multiplier $`20^n u`$. Here u is a coefficient. Its contribution
to the physical probability is exactly zero.

Permute the n positions and, at each position independently,
apply the same permutation of the five names to both labs and
to the cut. Include every group element as a separate outcome,
dividing the squared multiplier by the group size even when
labels repeat. These are the operators in the list. Trying a
randomly chosen pair of local projectors would also produce
other outcomes.

### Why completeness includes incompatible labels

For a specified set of k positions, sum the diagonal weights
over inputs incident on those positions, allowing anything
elsewhere. Divide by $`20^n`$. For the identity, this gives

```math
 \frac{20^k 50^{n-k}}{20^n}=D_{n-k}.
```

For $`x\in S`$, write $`r_x(I)`$ for the number of words in
S agreeing with x on I. A positive shape contributes w times
the mean of $`r_x(I)`$ over uniform x in S and uniform I of
size k. A null shape contributes $`u\binom hk/\binom nk`$.
The [exact check](../checks/split_prices.py) verifies the sum
against $`D_{n-k}`$ for every k from zero to n. In particular,

```math
 \sum w=1,\qquad \sum wm+\sum u=D_n .
```

Inclusion and exclusion now give the correct total on each
**exact** set of incident positions. At one position a permutation
of the five names can carry any incident label pair to any
other incident pair. The same holds among nonincident pairs.
Independent site permutations therefore make the total weight
constant on each exact pattern. Every diagonal entry is one.
This proves completeness and preserves every bilinear price,
including coefficients that distinguish individual inputs.

For a fixed split, the row and column labels live on disjoint
positions. The same permutations act transitively on their
crossings. For any given function the root and the sum over
outcomes are each constant per crossing. Dividing the comparison
for a common function by the number of crossings proves it at
each one. We can then choose different functions independently.

## How a finite check covers every separately concave function

Use the change of variables

```math
 \Psi(r,c)=rc\Phi(1/r,1/c),\qquad r,c\ge1 .
```

The root price becomes $`\Psi(D_{n-k},D_k)`$. A zero index
is a special symbol. Its prefactor is one and the argument
of the original function is zero.

```math
\begin{aligned}
 \Psi(0,c)&=c\Phi(0,1/c),\\
 \Psi(r,0)&=r\Phi(1/r,0),\\
 \Psi(0,0)&=\Phi(0,0).
\end{aligned}
```

### Occupied cells and missing cells

Lay out S as a table with rows on I and columns on J. At
$`x\in S`$ let $`r_x,c_x`$ be the sizes of its row and column.
At this crossing the two fractions are $`1/r_x,1/c_x`$.
In fact, once we require agreement on the other positions,
only x remains in each list. At an empty intersection with
both marginals positive, both fractions vanish.

The total product of marginal sizes over all crossings is
$`m^2`$. Hence, writing $`L_I`$ for the price of the unscaled
projectors on this split, we obtain

```math
\begin{aligned}
 M_I&=m^2-\sum_{x\in S}r_xc_x,\\
 L_I&=\sum_{x\in S}\Psi(r_x,c_x)
        +M_I\Psi(0,0).
\end{aligned}
```

For example, three occupied corners of a two-by-two table
give degree pairs $`(2,2),(2,1),(1,2)`$. They use eight
of the nine units of marginal product. The empty corner still
carries one unit. The normalized contribution of the whole
shape is $`(w/m)`$ times the average of $`L_I`$ over k-sets I.

A null product has a single crossing of positive marginal
weight. Let H be its h agreement positions. Its two fractions
are the indicators for $`J\subseteq H`$ and $`I\subseteq H`$,
respectively. The normalized contribution is u times the
average of $`\Psi`$ at that pair of zero or one indices.
For $`|I\cap H|=t`$ there are $`\binom ht\binom{n-h}{k-t}`$
choices of I. The arguments are then one precisely when
$`h-t=n-k`$ and $`t=k`$, respectively.

### The secant inequalities

Fix the second index c, allowing also the special index zero,
and write $`f(x)=\Psi(x,c)`$. On $`x\ge1`$ this function is
concave. Indeed, for $`x=\sum_i p_i x_i`$ with probability
weights $`p_i`$, the reciprocal $`1/x`$ is the average of
$`1/x_i`$ with weights $`p_i x_i/x`$. Apply concavity of
$`\Phi`$ and multiply through by x. The second axis works
the same way.

For $`1\le a < b < d`$ it follows that

```math
 \frac{f(b)-f(a)}{b-a}
 -\frac{f(d)-f(b)}{d-b}\ge0 .
```

The certificate also allows $`d=0`$. In that case the required
inequality is

```math
 \frac{f(b)-f(a)}{b-a}-f(0)\ge0 .
```

Indeed $`1/b`$ is the mixture of $`1/a`$ and zero with weights
$`a/b`$ and $`1-a/b`$. Concavity in the original variable
gives $`f(b)\ge f(a)+(b-a)f(0)`$. Thus the special zero
index supplies a lower bound on a slope. The proof needs
no continuity at zero.

### The coefficient identity

For $`0 < k < n`$, interpolate the root at the four neighboring
integer points. In either coordinate write the argument as
$`s+\theta`$, with s an integer and $`0 < \theta < 1`$.
Use the integers s and $`s+1`$ at weights $`1-\theta,\theta`$.
Two applications of concavity make this average a lower bound
on the root value. Subtract the normalized contributions of
all positive and null products from that average.

Treat each symbol $`\Psi(r,c)`$ as a separate unknown. The
remainder is **exactly a nonnegative sum of the two secant
inequalities** on the two axes. The data give the multipliers.
The verifier subtracts those weighted expressions and checks
that every rational coefficient vanishes. It never needs to
sample $`\Phi`$.

Complementing a split transposes the table and swaps the
arguments. Exchanging the labs likewise gives a comparison
for the complementary split with the transposed function.
The transposed function is allowed even when the original
function is asymmetric. This reduces the calculation to
$`1\le k\le\lfloor n/2\rfloor`$.

An empty row axis calls for an ordinary Jensen inequality.
Put $`D=D_n`$. The two mass identities give the weights and
their mean in

```math
\begin{aligned}
 D\Phi(1/D,1)
 &\ge \sum wm\,\Phi(1/m,1)\\
 &\quad+\sum u\,\Phi(0,1).
\end{aligned}
```

Indeed after division by D the weights sum to one and the
first arguments average to $`1/D`$. The empty column axis
follows by transposition. These cases will matter even for
a split with both sides nonempty on a longer collection.

## The five finite checks

Run `python3 -BS checks/split_prices.py` from the repository
root. The [program](../checks/split_prices.py) reads the
[certificate](../checks/split_prices.json) beside it. Each
record gives a length and three lists.

* In `leaves` each support is followed by the numerator and
  denominator of w. At five flags write each integer in five
  base-four digits, including leading zeroes. For example,
  the second support takes the first 96 words in lexicographic
  order from the box of side lengths $`3,3,3,2,2`$.
* In `null` the agreement count h is followed by the numerator
  and denominator of u.
* In `slopes` each row gives k, the varying axis (zero for the
  first), the fixed index, $`a,b,d`$, and the numerator and
  denominator of the multiplier.

At lengths six through nine a support is a product of components
$`[b,q]`$. A component of length one allows all q names starting
at zero. For $`b>1`$ the b digits sum to zero modulo q. If
t positions are free and the rest come from an occupied word,
the number of completions in this longer component is

```math
 q^{\max(0,t-1)} .
```

With at least one position free the last digit is determined.
With none free the word already satisfies the constraint.
Multiply over components to get the row and column sizes.
The binomial counts for the choices of positions give their
multiplicities. This works for composite q as well.

For each shape the mean receives $`w\ln m`$ nats. The program
encloses the logs by reducing each integer to a power of two
times $`v\in[1,2]`$. For $`z=(v-1)/(v+1)`$ it uses

```math
\begin{aligned}
 \ln v&=2\sum_{j=0}^{16}\frac{z^{2j+1}}{2j+1}+R,\\
 0&\le R\le\frac{2z^{35}}{35(1-z^2)} .
\end{aligned}
```

The positive tail is bounded by a geometric series. Use lower
bounds for the mean and an upper bound for the target. The
final two columns below are rounded down in nats per collection.
The program prints them in units of $`10^{-12}`$.

| Flags | Positive | Null | Slopes | Mean | Excess over target |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 10 | 1 | 555 | 4.577643670885 | 0.000092468101 |
| 6 | 9 | 1 | 254 | 5.493245876697 | 0.000184433356 |
| 7 | 10 | 1 | 443 | 6.411226907139 | 0.002655223242 |
| 8 | 11 | 1 | 771 | 7.329227430980 | 0.005145506526 |
| 9 | 13 | 2 | 1,292 | 8.245048335615 | 0.005456170605 |

The checker also rejects a changed support, an error of one
in a slope numerator and a changed null agreement count.

## Why a split across several blocks still passes

Take two instruments on disjoint sets of flags and keep both
outcome labels. Their product is complete. The entropy of a
positive outcome adds, its probability multiplies and an
outcome with a null factor has probability zero. Hence the
mean entropies add.

A split can mix positions from both blocks. Intersect I and J
with each block, allowing empty intersections. Within one block
of length n put a mass

```math
 \frac{AB}{20^n D_n}
```

at the ratio pair $`(Q/A,V/B)`$ for each crossing of each
outcome with $`AB>0`$, including the squared multiplier in
the lists. This is a **probability law on ratios** since
completeness gives total marginal product $`50^n`$. It includes
the null products. The comparison just proved says that the
average of every separately concave function under this law
is at most its value at the root pair.

On a product outcome each of A, B, Q and V factors. Thus the
combined law is obtained by independent draws from the two
block laws and multiplication of the respective coordinates.
Hold the second draw $`(u,v)`$ fixed. The function

```math
 (x,y)\longmapsto\Phi(ux,vy)
```

is separately concave. Apply the first block's comparison
and then the second block's. Multiplying the two root pairs
coordinatewise gives exactly the root pair for the full
split. Independent permutations of the five names at each
position still act transitively on crossings, so the result
again holds for individual crossing prices.

Every length at least five is a sum of lengths from five
through nine. Each row of the table has excess strictly
above $`0.000018`$ nats per flag. This proves the theorem.

## What the comparison leaves open

Even a nonlinear combination of several price totals obeys
the same comparison if it is coordinatewise nondecreasing,
concave and positively homogeneous on a convex cone containing
the relevant vectors and their sums. Concavity and homogeneity
give superadditivity. Apply it to the leaf vectors, then use
monotonicity to pass to the root. As before, the combined
price must cover the required payment at each leaf.

The comparison tests a list of final outcomes against the
uniform root. A proof can use more information by testing an
intermediate node, by charging a first likelihood together
with its alternative answers, or by proving that fewer tables
need to be covered. Prices using more than the two crossed
fractions also lie outside the theorem. These distinctions
leave room for the [bounds on actual answers](four-answers.md)
even at lengths where every split here passes. The product
construction settles neither the ordered yield nor the
unrestricted two-way channel rate.
