# Noisy reports of a binary property on two blocks

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#first-measurements)

Bob can ask whether the names agree. If they do, he may send
a red signal 80 percent of the time and blue otherwise. If
they differ, the probabilities could be 30 percent red, 40
percent blue and 30 percent green. He implements the three
outcomes directly. Alice may exploit each signal differently.
This kind of measurement cannot beat optimized silence.

[Sharp reports](two-saved.md) · [The small-bias proof](weak-inputs.md)
· [A case where one signal seems to win](#an-actual-channel-where-the-two-signs-matter)
· [Run the checks](../checks/README.md#first-measurements)

For the [ordered five-site experiment](first-tests.md) on
two saved flags, suppose Bob's first probability table has **at most
two distinct rows**. In other words, for some binary predicate $`f`$
of the two survivors and two arbitrary distributions $`P_0,P_1`$
on the same finite alphabet,

```math
b(s\mid x)=P_{f(x)}(s).
```

Then

```math
H(X\mid E,S,R)\le\ln 6.
```

Both positions can matter jointly. The result allows asymmetric
errors, exact zeros and arbitrarily rare outcomes. The preparation
can be any one common law on the 100 pair words. Every reply may be
any joint stochastic choice of separating cuts, including singleton
cuts on either axis. Use the actual table with one positive root per
outcome, without observing a hidden value of $`f`$.

Optimized silence attains $`\ln6`$. In fact if fixed balanced cuts
make $`f`$ constant on each of their four quadrants, taking uniform
independent crossings and replying with those cuts attains $`\ln6`$
for **every** choice of $`P_0,P_1`$. The survivor is uniform on its
quadrant given the loss and the report does not disturb this row.

The challenge is to pay for a large change in one column
with an arbitrarily weak opposite bias in another. The conclusion
concerns the number of distinct input rows. Even a binary **output**
with three or more distinct input rows is outside this result.
See also the [three-level theorem](ternary.md) for arbitrary
placements of zero, one and one common intermediate probability.

## Opposite biases are enough

For each label with $`P_0(s)+P_1(s)>0`$ put

```math
c_s=\frac{P_0(s)+P_1(s)}2,\qquad
 z_s=\frac{P_1(s)-P_0(s)}{P_1(s)+P_0(s)}.
```

The constraints are $`\sum_s c_s=1,\ \sum_s c_s z_s=0`$. For
$`i=0,1`$ and $`0 < t\le1`$ use the scaled column

```math
B_i(t,x)=1+t\sigma_i(x),\qquad
      \sigma_i(x)=2\mathbf{1}_{f(x)=i}-1 .
```

The actual column is $`c_s B_i(|z_s|)`$, taking $`i=1`$ for a
positive bias. A zero bias gives a constant column.

Write $`Y_b`$ for the contribution of a single column b, including
its mass, with that label's actual reply law. This is a homogeneous
conditional entropy. The [line price](weak-inputs.md#a-single-column-and-reply)
at the pair word $`A=(A_1,A_2)`$ is

```math
\begin{aligned}
 k_A(b)&=\sum_{x\in A_1\times A_2} b(x),\\
 m_A(b)&=\sum_{j\in A_1}\sum_y b(j,y)+\sum_{j\in A_2}\sum_y b(y,j),\\
 L_A(b)&=\big(2\beta k_A(b)+\alpha m_A(b)\big)/4,\qquad
 \alpha=\ln(3/2),\quad\beta=\ln(8/9).
 \end{aligned}
```

The sums over y use all five names. The price is linear and sums
over reports to $`\ln6`$ at **every** A by completeness. For a fixed
prior $`\pi`$ define

```math
D_i(t)=\big(Y_{B_i(t)}-\mathrm E_\pi L_A(B_i(t))\big)/t.
```

The key comparison, allowing a different reply for each argument,
is

```math
D_0(t)+D_1(u)\le0
                     \quad(0 < t,u\le1). \quad\text{(1)}
```

Indeed pair the positive and negative masses $`c_s|z_s|`$ by any
transport with those marginals. Multiply (1) by each transported
mass and sum. This gives the desired total excess bound by
homogeneity. Constant columns pay their price by the ordinary
log-size bound. Only proportional copies of the **same** actual
column with the same reply law enter this accounting. Splitting a
column into indicators of the two values of $`f`$ would generally
change the entropy.

## How to certify a pair of strengths

Call the four orientations of A its corners x, with opposite losses
$`e_A(x)`$. Write $`A(y,e)`$ for the two coordinatewise pairs.
A reply r selects a quadrant $`Q(e,r)`$ opposite e. For one
sign, strength and reply choose positive weights $`w_r(A)`$ on
its crossing words, forecasting the survivor y at e proportionally
to $`B_i(t,y)w_r(A(y,e))`$ in $`Q(e,r)`$. Write $`Z_r(e)`$ for the
sum. Omit terms of zero likelihood. On that reply use the cost

```math
C_A(t,r)=\frac14\sum_{x\in A} B_i(t,x)
       \ln\frac{Z_r(e_A(x))}{B_i(t,x) w_r(A)} .
```

By conditional relative entropy, the actual branch contribution is
bounded by summing $`C_A`$ against $`\pi(A)q(r\mid A)`$. This uses
one common reply probability across all four corners even at a
strength where some corners have zero mass.

Allow a nonnegative interpolation charge $`p_A(t,r)`$ in the cost
and define

```math
H_i(t,A)=\max_{r\ {\rm crossing}\ A}
  \frac{C_A(t,r)+p_A(t,r)-L_A(B_i(t))}{t}. \quad\text{(2)}
```

We will also have a separate estimate $`H_i(*,A)`$ valid for the
whole interval next to zero. At a tested pair of knots the condition
is $`H_0(t,A)+H_1(u,A)\le0`$ for every A. This bounds the sum of
the two normalized excesses including the charges. In detail,

```math
D_i(t)+\frac1t\sum_{A,r}\pi(A)q(r\mid A)p_A(t,r)
     \le \sum_A\pi(A)H_i(t,A).
```

Both signs use the same $`\pi`$ in this inequality.
Weights can be chosen separately for each tested
pair. To reduce the calculation, on a rectangle of knots we seek
weights that work simultaneously by taking the maximum of (2) over
each list before adding. If this stronger test fails we subdivide.
No sign decision relies on why a trial failed.

### The whole interval next to zero

Use the [ordinary branch reserve](weak-inputs.md#keeping-some-of-the-cost)
with $`\kappa=2/23`$. For $`0 < t\le1/46`$, $`B_i(t)`$ lies within
$`1/23`$ of one. Fix a reply r with positive pre-likelihood mass
$`m=\sum_A\pi(A)q(r\mid A)`$ and normalized crossing law
$`P(A)=\pi(A)q(r\mid A)/m`$. For a balanced r, with uniform crossing
law $`U_r`$ on 36 words, the excess per unit m is at most
$`-D_{\rm KL}(P\Vert U_r)/23`$. Thus the excess divided by $`mt`$
is at most $`-2D_{\rm KL}(P\Vert U_r)`$. For **any** positive
weights on the crossings take

```math
h_r(A)=2\ln\frac{\sum_{A'}w_r(A')}{36 w_r(A)}.
```

Then $`\mathrm E_P h_r\ge-2D_{\rm KL}(P\Vert U_r)`$ by nonnegative
divergence from the normalized weights. For an unbalanced r the
same branch estimate gives excess below $`-.625\kappa`$ per unit
mass, so $`h_r(A)=-12/5`$ suffices after division by t.
Taking $`H_i(*,A)=\max_r h_r(A)`$ and averaging the actual kernels
bounds $`D_i(t)`$ throughout this interval. The weights can depend
on the other sign's strength. No inverse of a small outcome
probability enters the checker.

### Interpolation at positive strengths

Fix the prior and both kernels throughout an interval $`[a,b]`$
and put $`t=(1-\theta)a+\theta b`$. In a loss row homogeneous
entropy equals $`\phi(\text{row sum})-\sum_x\phi(\text{cell})`$
for $`\phi(z)=z\ln z,\ \phi(0)=0`$. The first term is convex.
In the other terms the chord gap is the gap for $`1\pm t`$ times
the pre-likelihood coefficient $`\pi(A)q(r\mid A)/4`$. On a
monochromatic quadrant the whole row entropy is linear in t by
homogeneity, so the charge can be zero there.

With $`d=b-a`$, the following allowances for the two signs of
$`\sigma_i(x)`$ suffice at **each** endpoint

```math
p_+=\frac{d^2}{8(1+a)},\qquad
 p_-=\begin{cases}d^2/[8(1-b)]&b<1,\\3d/8&b=1.\end{cases}
```

Use the second derivative bound on each positive interval. At the
zero end of a minus likelihood use
$`d(1-\theta)\ln(1/(1-\theta))\le d/e<3d/8`$.
Take the larger adjacent allowance per sign at every knot, and
average the four corner allowances to obtain $`p_A`$.
There is a special last-interval allocation below.

The line price is affine in t. After dividing by t the endpoint
coefficients become $`(1-\theta)a/t,\theta b/t`$, still nonnegative
and summing to one. Thus $`D_i(t)`$ is bounded by this convex
combination of its **charged** endpoint excesses for the fixed
physical strategy. Taking the product of those coefficients for
the two signs proves (1) throughout each rectangle from its knot
pairs. The weights used to verify the four pairs can differ. The
argument only interpolates the actual entropies and charges.

### Exact ties

A neutral cut pair is balanced with every quadrant monochromatic.
For such a reply, use a uniform forecast on each quadrant with
zero interpolation charge, or $`h_r=0`$ at the origin. The cost
equals the line price, since $`\ln d=\beta+\alpha d`$ on side
sizes two and three, and averaging each orientation of a coordinate
replaces its side sum by half the full line sum. Call a word an
anchor if it crosses at least one neutral cut pair. On anchors we
therefore require the other replies of each sign to have nonpositive
charged excess individually. On all other words the two signs may
compensate each other.

For masks admitting neutral cuts the last interval has $`d=1/4096`$.
Charge $`d^2/[2(1+a)]`$ for plus corners only at the left knot and
$`d`$ for minus corners only at the right knot. Indeed the positive
curvature gap is bounded by the first number times $`1-\theta`$,
and $`(1-\theta)\ln(1/(1-\theta))\le\theta`$. Monochromatic
quadrants can still use zero.

For the rectangular masks 99, 231 and 7399 the sign favoring the
ones uses unit weights at strength one. At an anchor, the cost
is half the log of the product of the numbers of ones in the
reply quadrants of the corners marked one. A neutral reply gives
the reference product, hence the line price. The integer test
`fixed_endpoint` verifies that all these products are at most the
reference, bounded by 1296. If a minus corner has a mixed quadrant,
the product is strictly smaller. The cost slack then exceeds
$`1/(2\cdot1296)>1/4096`$, paying all minus corners. In every
other tie the minus charge vanishes by monochromaticity. This
comparison is used only on anchors. The same unit weights on the
other words enter the ordinary integer test with the full charge.

## What the calculation covers

[binary.cpp](../checks/detectors/binary.cpp) uses the following enumeration.
Bit $`5i+j`$ indicates $`f(i,j)=1`$. Exchange the two classes to
leave at most twelve ones, exchanging their output distributions
as well. Enumerate sorted multisets of five rows, retaining the
least integer after all column permutations followed by sorting
and also testing the transpose. The symmetries preserve every
constraint. There are 1,507 classes. The constant representative
0 and the one-site representative 1023 follow from the
[one-site bound](gain.md#how-strong-is-the-independent-comparison)
by taking a product with the constant-column forecast on the
other axis. Averaging each orientation first gives the line price
on that axis. This permits a joint preparation and joint reply.

For each of the 1,505 remaining masks use denominator 4096 and
the following list. The star denotes the entire interval up to
$`1/46`$. It overlaps the first positive knot.

~~~text
* 88 108 132 162 200 248 256 312 380 460 552 656 776 920
1100 1320 1584 1900 2280 2688 3072 3380 3620 3800 3920
4000 4048 4072 4096
~~~

For the four remaining masks with neutral cuts (99, 231, 7399
and 3248028) insert 4084, 4090, 4093, 4094 and 4095 before 4096.
The verifier builds all 225 cut pairs, checks the 64 choices per
word and verifies every loss row against its opposite quadrant.

* Up to $`256/4096`$ the independent line bound holds by the
  [near-silent estimate](weak-inputs.md). From there to
  $`656/4096`$ each sign separately passes the charged line price.
  This proves (1) whenever both strengths are in that whole range
  starting at zero.
* The other rectangles pair the first thirteen entries through
  656 with the entries starting at 656 in each order, and the
  latter entries with themselves. In the first two cases handle
  the star separately. Recursive bisection of a list partitions
  the assigned Cartesian product. Every accepted rectangle passes
  the simultaneous maximum test. Counting the shared boundary
  gives $`1501\cdot18(26+18)+4\cdot23(26+23)=1{,}193{,}300`$
  signed knot pairs.

In particular, the single-column computation also has an independent
consequence. A finite first table can have a **different binary
predicate for each column** if the smaller value of each nonzero
column is at least $`215/297`$ times the larger. This ratio is
$`(4096-656)/(4096+656)`$. Sum the single-column line comparisons
using completeness. In the origin strip the stronger branch estimate
is only needed in comparisons against a large opposing bias.

## Arithmetic and verification

All trial weights are generated in floating point. For each
rectangle the iteration calculates the two lists of largest
normalized excesses, splits their difference equally between the
two targets, and raises weights where a forecast exceeds its target.
On anchors and in the single-column check it targets zero on each
side. For a star it also tries an immediate tilt by the opposite
cost. This step was useful on masks 3238 and 3303, where the basic
iteration stalled. The trial method has no role in deciding whether
a certificate is valid.

`certificate` rounds the proposed weights to integers between one
and $`2^{40}`$, then recomputes every row and cost. For knot numerator
k it uses entries $`4096\pm k`$. Log sums in the forecast take upper
bounds and numerator factors take lower bounds. The line price uses
lower bounds on both $`\ln 8-\ln 9`$ and $`\ln 3-\ln 2`$ since its
multipliers are nonnegative. It sums the four **distinct** lines
of the word and checks that counting them across all four corners
would double this sum. The cost numerator is scaled by
$`4\cdot4096`$. Dividing by $`4k`$ rounds toward positive infinity
for either sign, so the result bounds (2) from above. The symbol for the origin interval uses
the same outward logs directly in the ratio of weights. On neutral
replies the exact comparison replaces rounded logs.

For $`2^{14}\le j\le2^{15}`$ compute lower bounds on
$`L\ln(j/2^{14})`$ using twice the odd series for the inverse
hyperbolic tangent at $`y=(j-2^{14})/(j+2^{14})\le1/3`$.
Truncate at degree 31, flooring the initial scaled power,
each multiplication by $`y^2`$ and each division by the odd
index. The power error stays below two units by geometric
summation.

For $`1\le x\le2^{57}`$ put $`e=\lfloor\log_2 x\rfloor`$,
$`u=\lfloor x2^{30-e}\rfloor,\ j=\lfloor u/2^{16}\rfloor`$
and $`a=j2^{16}`$. After the binary shifts and table value,
the remaining log is $`\ln(1+z)`$ with
$`(u-a)/a\le z<(u-a+1)/a\le2^{-14}`$.
The residual correction uses
$`\lfloor L(u-a)/a\rfloor-512`$.

The table uses scale $`L=2^{38}`$ and a 128-bit product for the power
update. At table points the odd series through degree 31
loses less than 100 units, including a tail below one unit. For
integer inputs through $`2^{57}`$ the normalized residual is at
most $`2^{-14}`$. The lower approximation subtracts 512 units for
the quadratic error. Adding 10,000 units covers all losses since
$`58\cdot100+1+512+L/2^{30}<10000`$. The largest possible box sum
is $`16\cdot8192\cdot2^{40}=2^{57}`$. All remaining operations fit
signed 64-bit arithmetic, with overflow traps enabled. For example
the cost sums before division use at most four entries of size 8192
multiplying logs bounded in magnitude by $`40L`$, plus the line
price and four charges. An uncovered pair makes the run fail. A failed
trial of weights is inconclusive. The program uses bounded retries.
All accepted tests require the same integer inequalities.

### An actual channel where the two signs matter

Let $`C`$ be the off-diagonal of the upper-left three-by-three
square (mask 3238). Take the two large endpoints uniformly on C,
and the two small endpoints independently uniform on 34. Use 34
as the small side of both cuts on all three replies. At a surviving
word outside and inside C respectively, take

```math
P_0=(0,1/2,1/2),\qquad P_1=(33/128,63/128,1/4).
```

The signed biases are $`1,-1/127,-1/3`$. On the scaled first
column $`2\mathbf 1_C`$, the line price is $`\ln2`$ on every
occupied word, while the entropy contribution is $`\tfrac12\ln6`$.
Thus requiring every single strong column to pass its own line
price fails even after optimizing predictions. With the full
instrument only one quarter of the survivor mass has Schmidt
rank six. The rest has rank four and all lists are uniform. This
gives $`(\ln6+3\ln4)/4<\ln6`$.

[corners.py](../checks/detectors/corners.py) checks those facts with fractions on the
original histories, including the proportional split of the positive
bias. It also rebuilds the three special endpoint comparisons with
explicit sets. Each mask has 36 anchors and the three largest
reference products are 4, 6 and 9.

A bit using 0, 1/2 and 1 needs three input rows. The
[three-level theorem](ternary.md) covers every such arrangement,
even if the middle probability changes to any one common value.
The general question remains open for three strictly interior
probabilities, for instance 1/10, 1/2 and 9/10 in arbitrary
positions. The [three-block gain](gain.md#a-weak-test-of-three-survivors)
uses three different probabilities on a larger system.
