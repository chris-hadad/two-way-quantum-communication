# The cost of two possible replies

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

Here is the finite step of [the one-bit theorem](one-bit.md).
For $`3\le n\le25`$ we prove
$`\Delta=n\ln(5/2)-Y>n/1250`$. This includes a noisy
likelihood and every joint preparation. No search on a grid of
probabilities is needed. Run [the integer verifier](../checks/one_bit.py)
to check the finite inequalities. The side word is the list of
all survivor sides of the announced cuts.

## Pricing a pair of possible replies

With $`D=(5/2)^n`$, $`d=2^n`$, take the **hypothetical** marginal
$`\mu_s(r)=\sum_a p(a)q_s(r\mid a)`$ for each answer s separately.
Couple these two probability laws, for example independently.
There is no requirement that both replies can be used together at one
pair word. Give each realized pair $`(r_0,r_1)`$ the cost

```math
1+\frac1d\sum_{s,\text{side words}}t(\ln D-1-H(u)).
 \quad\text{(1)}
```

Here at a given s,r the original pair word has weights proportional to
$`p(a)q_s(r\mid a)`$. Its fair orientations have each survivor side
word with probability $`1/d`$, since the reply separates every occupied
pair. Write h for the resulting conditional law of the survivor word
in its box, $`t=\sum_x h(x)b_s(x)`$ and $`u(x)=h(x)b_s(x)/t`$ if $`t>0`$.
The actual mass of the cell is $`\mu_s(r)t/d`$. Use zero contribution at
$`t=0`$ and skip null replies. Since the loss word and the reply recover
the survivor sides, the mean of (1) is at most $`n\ln(5/2)-Y`$.

For each reply pair choose an arbitrary **positive** price w on all
survivor words W. In each box group the words at constant prices
$`w_j`$, and put $`\alpha_j=|B_j|/D`$, $`\theta_j=\sum_{B_j}h`$.
A lower bound on (1) is

```math
1-𝔼_{W\ {\rm uniform}}w(W)
 -\frac1d\sum_{s,\text{side words}}
 \left[\ln \sum_j F(\theta_j,\alpha_j,w_j)\right]_+,
 \quad\text{(2)}
```

where $`F(p,\alpha,w)=p/w`$ through $`p=w\alpha`$ and
$`\alpha\exp(1-w\alpha/p)`$ thereafter.

To see why, apply log-sum inside each box. Add $`\sum_x w(x)b_s(x)/D`$
on the box to $`t(\ln D-1-H(u))`$. Discard nonnegative additions on
$`h(x)=0`$. On the positive support the result is at least
$`t\sum_x u(x)\ln(u(x)/v(x))`$ with
$`v(x)=D^{-1}\exp(1-w(x)/(D h(x)))`$.
This is at least $`-[\ln\sum_x v(x)]_+`$ by log sum and $`0\le t\le1`$.
The zero-mass cell satisfies the same bound. The envelope
$`F(h(x),1/D,w(x))`$ dominates v, using $`e^{1-y}\le1/y`$ at
$`y=w(x)/(D h(x))`$. It is concave in the first argument, since the
linear piece matches the exponential at the join with equal derivative,
and the second derivative above has the sign of $`w\alpha-2p`$.
Jensen and homogeneity in the first two arguments give the grouped F.
The two box partitions use the **same** likelihood columns, which sum
to one at every W. Thus the additions divided by d have sum exactly
$`𝔼 w(W)`$, proving (2). Nothing is measured in this comparison.

## A price using only box sizes

For side box size $`V`$ let $`\lambda=V/D`$. Give that box a level
$`0\le t_B< 1`$ (different from the likelihood mass t). Use
$`w(W)=1-\min(t_{B_0(W)},t_{B_1(W)})`$ where $`B_s(W)`$ is the box
of the s-th reply containing W. In an individual box decrease w to
$`1-t_B`$ when upper bounding the subtraction in (2), using monotonicity
in w and the single-group bound. For $`\lambda< 1`$ the box is free
whenever

```math
t_B \le \min(1,1-(1+\ln\lambda)/\lambda).
```

Indeed then $`F(1,\lambda,1-t_B)=\lambda e^{1-(1-t_B)\lambda}\le1`$.
For $`\lambda\ge1`$ charge at most $`-\ln(1-t_B)`$ by $`F\le p/w`$.
Thus a simultaneous selection of low-volume boxes and sufficiently
many high-volume boxes for *both* answers can force a payment. The
high boxes can help because their cost uses fair orientation mass,
while the refund in (2) counts uniform words.

Divide $`[0,1]`$ into $`G=65536`$ equal layers, leaving the last unused.
In each layer select sets of boxes in each reply. A small box may be
selected in any layers up to its free bound. A large box may be
selected anywhere. Take $`t_B`$ equal to the number of its selections
divided by G. No nesting is needed. At any W the smaller of its two
levels is at least the number of simultaneous selections divided by
G. The large-box cost is at most the sum of $`1/(G-j)`$ over selected
layers j numbered from one. This follows by integrating $`1/(1-t)`$
up to $`t_B`$, using right endpoints, and moving the chosen layers
down to the very first ones to minimize that upper sum.

If simultaneous selections cover m uniform words, with c large boxes
selected in total across the two replies, layer j therefore earns

```math
\frac{m}{5^n G}-\frac{c}{2^n(G-j)} .
```

On a range of layers with a common choice, use only the initial
nonnegative segment, or skip the range. The program stops at
$`\lfloor G-Gc5^n/(2^n m)\rfloor`$ when $`m>0`$, clipped to the range.
Each reciprocal is rounded up at scale $`10^{18}`$, followed by the
option of skipping. All accumulated integer scores divide by
$`10^n G\cdot10^{18}`$. Negative m in the marginal test simply earns
zero. For $`1/\lambda>3`$ every used layer is free by $`e< 3`$. Through
three the logarithm of the reciprocal uses
$`2\sum_{k=1,3,\ldots,59} z^k/k`$ at $`z=(1-\lambda)/(1+\lambda)`$,
rounding each term down at scale $`10^{24}`$. The tail plus rounding
is below $`10^{-16}`$ since $`0\le z\le1/2`$. The same bounds compare
$`\ln(5/2)-5\ln(3)/6`$ to the target.

## Exhausting the pairs of masks

Use these axis digits, indexing the two small-side sizes and the
intersection size. Each small side is uniquely defined.

| Digit | First | Second | Intersection |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 |
| 2 | 1 | 2 | 0 |
| 3 | 1 | 2 | 1 |
| 4 | 2 | 1 | 0 |
| 5 | 2 | 1 | 1 |
| 6 | 2 | 2 | 0 |
| 7 | 2 | 2 | 1 |
| 8 | 2 | 2 | 2 |

1. First let $`i\le j`$ be the two counts of axes with singleton sides,
   exchanging the replies if necessary. On either reply select all
   free boxes where eligible and large ones through layer
   $`\lfloor G(1-1/\lambda)\rfloor`$. The binomial multiplicities
   in `volume` count orientations by the two small-side counts at singleton
   and balanced positions. Lower bound m by the two marked volumes
   added, minus $`5^n`$. A strict pass covers every overlap for these i,j.
2. For surviving i,j enumerate every number k of axes with two singleton
   cuts, from $`\max(0,i+j-n)`$ to i. Use all sorted strings from each
   of the four digit blocks 01, 23, 45, 678, of lengths
   $`k,i-k,j-k,n-i-j+k`$. Sorting is legitimate because each bound is over
   **all** h and likelihoods. For each axis $`(a,b,c)`$ the counts of
   uniform letters in neither, first only, second only, both small sets
   are $`5-a-b+c,a-c,b-c,c`$. Multiply these counts across axes, grouping
   by the two box sizes. For each interval of fixed free selection,
   try every upper tail of the large sizes on each reply including
   the empty tail. A rectangular prefix sum counts simultaneous
   selections by excluding the two unmarked middle intervals.
3. Twelve cases use additional marks given by integer bit masks in
   `EXTRA`. Group equal axis digits. In lexicographic order list every
   vector of small-side counts in these groups, last group fastest.
   Use the same integer for each reply. Its bit at the zero-based
   index selects a large box in that class. Small boxes still use the
   free rule. The two masks have the same shape here. The joint
   polynomial for the two small counts in a group of m identical axes
   is $`[5-a-b+c+(a-c)x+(b-c)y+cxy]^m`$. Multiply the groups and count
   paid orientations by binomial coefficients. Divide each free-selection
   interval into sixteen nearly equal subintervals, choosing the best
   indicated mask or the empty one on each. These integers were
   suggested by maximizing the common selected volume less linear
   costs on a bipartite graph. The proof checks their actual volumes
   and does not require optimality.
4. The remaining two balanced patterns use the next bound. The 35
   other exceptions counted in the seventh column have one axis of type
   0 or 4 and three to five flags in total. Apply
   the singleton argument below individually to these
   patterns. Its common endpoint marginal across side words is
   justified by the same input law conditional on each hypothetical
   reply. This extra condition matters because some cases survive
   even the search over finer word prices with independently variable
   box priors.

The interchange of answers, position permutations and the five-site
relabellings are just changes of summation variables. The test permits
an arbitrary choice of which occupied endpoints cross the two cuts,
including incompatible hypothetical replies. No use is made of the
outcome-specific distribution of actual pair words as a free input.

## Two balanced cases that need more than a size

For 6667 and 6668 record $`(x,y,d,e)`$ on a uniform word, where x and y
are the two small-side counts on the first three axes and d,e are the
last small (0) or large (1) statuses. Exchanging the replies replaces
this by $`(y,x,e,d)`$. Use the lexicographically earlier tuple as a
price index, skipping impossible tuples. The arrays `SCORES` give w
in thousandths in increasing index order.

For last intersection h, the count of letters for d,e is
$`L_{00}=h`$, $`L_{01}=L_{10}=2-h`$, $`L_{11}=1+h`$.
Thus the number of words with the four given counts equals
$`\binom3x\binom{3-x}y2^{x+y}L_{de}`$. In one first-reply box at
fixed x,d divide this by $`\binom3x`$ for the group sizes, by symmetry
of the first three coordinates. Order the groups by y then e, skipping
empty groups. Each has a known $`\alpha_j`$, price and an unknown
pre-report mass $`\theta_j`$. The arrays `POINTS` give a tangent
argument p in ten-thousandths in each group, with rows ordered by
x then d. On the linear part the upper line has intercept zero
and slope $`1/w`$. On the exponential part, setting $`z=1-w\alpha/p`$,
these are $`\alpha e^z z`$ and $`\alpha e^z(1-z)/p`$.
Use the degree-fourteen Taylor sum plus $`3/15!`$ on $`0\le z\le1`$.
Both coefficients are nonnegative. The sum over j is at most the sum
of the intercepts plus the largest slope, since the actual masses
sum to one. Subtract its positive excess over one in (2), using
$`\ln v\le v-1`$ and equal contributions by exchange of replies.
The bounds per flag exceed .002275 and .002983 respectively.

The single-name argument below suggested allowing a price on
the entire word. A numerical search supplied the rounded tables
above. The exact checks allow some of the actual masses to vanish.

## An isolated name

Suppose $`n=3,4,5`$. At one position the first cut isolates a name x. The other cut either isolates a *different* name y or has sizes two and three with x on its three-side. All other positions use balanced cuts, with no restriction on their overlaps. In the first case distinguish x and y and in the second distinguish just x. Give a distinguished name at this position price $`w=7/8`$ and every other letter price one. Each distinguished name gives a refund $`(1-w)/5`$.

For each name the adjustment occurs once on its singleton and once on the opposite answer's side of size $`b=4`$ or 3. These groups of boxes are disjoint, even with two distinguished names. Untouched sides have no cost. If i other coordinates show a large survivor side, put

```math
a_i=2^{n-1-i}3^i/D,\qquad m_i=\binom{n-1}{i}.
```

The total subtraction in (2) per distinguished name is at most

```math
2^{-n}\sum_i m_i\left(
 [F(1,a_i,w)-1]_+
 +[F(p,a_i,w)+F(1-p,(b-1)a_i,1)-1]_+
 \right). \quad\text{(3)}
```

For a distinguished name z at the exceptional position,
p is the mass of pairs containing z under the hypothetical
pair law of the opposite reply. This is the probability of
seeing z **conditional on the side of size b**. Before
specifying that side the probability is $`p/2`$. It is
essential that p is the same for every i and every choice
of the other sides. At fixed pairs each orientation is
equiprobable, irrespective of correlations. Group all
other names on that side together. This proves (3) even
at $`p=0,1`$.

For each i the second bracket before the positive part is concave in p. Indeed F is linear up to $`w\alpha`$, has matching first derivatives there and has second derivative of sign $`w\alpha-2p`$ above it. It increases weakly with $`\alpha`$. Thus the active indices form a tail. For each possible tail, sum the tangent lines at the corresponding trial p in [the checker](../checks/one_bit.py), then maximize that affine function at zero and one. Include the empty tail. The tangent at p on the exponential part evaluated at y has nonnegative multiplier $`1+(y-p)w\alpha/p^2`$. An upper exponential bound therefore suffices. Use degree 12 and twice the first omitted term on the unit interval. The following are lower bounds on the paired deficit **per flag** in billionths of a nat, using the two distinguished names at size four.

| n | Other side size 3 | Other side size 4 |
| --- | ---: | ---: |
| 3 | 1,722,779 | 2,808,044 |
| 4 | 957,066 | 1,896,483 |
| 5 | 863,834 | 1,466,380 |

All exceed 800,000. The required gap is below 781,000 in the same units.

## Reading the certificate

Appendices B and C of the [revised paper](../paper/README.md)
include the enumeration, all twelve lists of extra selections,
the two price arrays with their points, and the six rows of
trial points for the isolated sites. In [the checker](../checks/one_bit.py)
run the default entry.
The eight columns at lengths 3 through 25 are the length,
the number of pairs of counts of singleton cuts, the number
settled using just those counts, the number of joint patterns
then inspected, the number using the additional selections,
the number using whole-word prices, the number requiring the
single-name step, and the least lower bound reached per flag
in billionths of a nat. The three shortest lengths use
9, 12 and 14 single-name cases respectively. At four flags
two patterns need the whole-word step. The other lengths
need neither refinement. Stopping after a proof can give a
smaller reported margin than summing every remaining layer.

All numerical comparisons use integers or rational numbers,
including both directions of the bounds on logarithms and exponentials. The same log
enclosure is used on the longer range. For an argument below
one use the negative of the lower log of its reciprocal.
At the shortest lengths and for the variance check the log
arguments lie between one and three after reduction.
The program also checks the rate and [slope conversions](one-bit.md#physical-limits).
It verifies inequalities about the specified probability law.
Neither a physical implementation on a device nor a formal proof
of the reduction follows from running it.
