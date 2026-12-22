# Unequal weights and the order of the messages

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

**Theorem.** Pool the original one-count successes from
three excitations on eight sites into pairs. No intermediate
measurement, partition or first speaker is prescribed. Allow
any finite number of local operations with classical feedback
in either direction, including repeated returns to the pair.
On a credited refined path require that Bob's **accumulated
effect** on the original 64 cells be diagonal. Its entries
can be arbitrary nonnegative numbers. Alice's operations and
all intermediate local bases are unrestricted. Use the positive
part of the final reverse coherent information on each path.
Then the mean score per pair satisfies, in nats,

```math
Y\le\,\ln\,8-\frac{5707}{45000}
                      < \frac{16}{9}\,\ln\,3 . \quad\text{(1)}
```

This is below **2.817035 ebits**. Beating three rails by
this procedure would require more than 2.817711. The result
also holds per opened pair in the bank model below. It does
not settle the best rate even within this class. Independent
balanced partitions give $`2\,\log_2(18)/3=2.779950\ldots`$.
The [complete product list](pool.md#what-can-go-wrong-with-a-complete-list)
without local order reaches $`2.828759\ldots`$ on one pair.
General quantum distillation remains open.

The proof has two ideas beyond [the flat case](ordered.md).
To price a word with several possible hits, randomly keep
a subset of candidates for each loss, then **add
over all losses** before comparing prices. To handle the
continuum of weights that remains, consider first contact
with a putative violation. Deleting one cell at contact forces
every positive cell to carry more than a fifteenth of the
mass. A quadratic bound now proves the continuous inequality
with a short integer computation.

A [later proof](triple.md) uses a four-by-sixteen table
for three five-site successes. Its [choice of hashing
sender](senders.md#interchanging-the-two-labels) also
applies to the present pair with the corresponding
terminal condition.

## Labels and two experiments

The channel acts with independent Kraus operators
$`\mathop{\mathrm{diag}}\nolimits(1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$.
Alice prepares each eight-site word with three occupied sites
with equal amplitude, retaining a distinct orthonormal label.
Bob announces the count. On a pair with one survivor per
block the purification is

```math
\frac1{168}\sum_S\sum_{x\in S}
    |S\rangle_A |x\rangle_B |S\setminus x\rangle_E .
```

Here $`S`$ consists of two triples. The cell $`x=(i,j)`$ hits
when $`i\in S_1`$ and $`j\in S_2`$. Subtraction is on each axis.
The 28,224 histories include coherences at equal losses.
In particular the loss is never announced.

At a prefix write $`\alpha_S,\beta_y`$ for the squared
column norms of the local operators on these original
bases. Start both lists at one. Work also on **all**
200,704 independent pairs of labels, with weights
$`\alpha_S\beta_y`$. At any report the acting lab's list is
split into nonnegative lists summing to it entrywise, while
the other stays fixed. This follows by full Kraus
completeness. It holds also for intermediate measurements
that mix basis vectors. Refine private Kraus choices in the
proof without letting the other lab act on them.

Let $`I_1,I_2`$ indicate the two incidences of $`S,y`$.
Set $`p=\sum\alpha_S\beta_y I_1 I_2`$ and
$`F=\sum\alpha_S\beta_y(I_1+I_2)`$. On a credited path
Bob's nonzero columns are orthogonal, so the path
probability is $`p/28224`$. Write $`X`$ for the survivor,
$`E=S\setminus X`$ for the loss under the weights
$`\alpha_S\beta_x/p`$ on hits. The reverse information
on this path is bounded above by

```math
H(S)-H(E)=H(X\mid E)-H(X\mid S). \quad\text{(2)}
```

Indeed the quantum quantity equals $`S(B|E)`$ on the
purification. Restore Bob's orthogonal labels by a local
isometry. Average products of independent site signs at
Bob and the loss in the proof. This cannot decrease
conditional entropy by concavity and local unitary
invariance. The joint sign on a history labels $`S`$, so
the result is a mixture of orthogonal pure blocks indexed
by $`S`$ with diagonal loss marginal. This proves the bound
also for nonorthogonal Alice columns. The equality uses
the bijections of labels at fixed $`X`$. Convexity of clipped
negative conditional entropy covers any coarsening whose
credited refinements meet the hypothesis. Use zero when
$`p=0`$. Uncredited paths need no assumption about Bob or
about the equality of physical and comparison probabilities.

## A price that depends on order

Take the following exact constants.

```math
(a,b,c,L,k)=(0.133,\ \ln\,8-1.1414,\ 0.0129,\ 0.0189,\ 6.8).
```

For a triple $`T`$ and site $`j`$, use the following masses,
without normalizing.

```math
U=\alpha(S_1=T),\quad Q=\alpha(S_1=T,j\in S_2),\qquad
 C=\beta(X_2=j),\quad V=\beta(X_1\in T,X_2=j).
```

Set $`f=U-k Q,\ d=C-k V`$ and
$`G_1=\sum_{T,j}\{fd-(-f)_+(-d)_+\}`$. Use $`G_2`$ for
the exchanged axes. The price is

```math
P=a\|\alpha\|_1\|\beta\|_1+b p+c F+\frac{L}{2}(G_1+G_2). \quad\text{(3)}
```

It is concave and homogeneous separately in each list.
Thus it is superadditive in each. The sum of the prices
at the children of a node cannot exceed its price. This
is where the proof uses ordered messages, including the
outcomes with no physical mass. At uniform input both
$`G`$ terms vanish. With an arbitrary starting Alice prior
and uniform Bob they are nonpositive, since $`d\le0`$.
The initial price divided by initial hit mass is at most
$`a(64/9)+b+c(16/3)=\ln\,8-5707/45000`$ in either case.

We prove $`P\ge p[H(S)-H(E)]_+`$ at every leaf. On a single
pair of point masses the prices per unit product for zero,
one and two incidences are, respectively,

```math
a+L,\qquad a+c-L(k-1),\qquad a+b+2c .
```

All are strictly positive. Separate superadditivity makes
this enough for zero-credit leaves. It also allows removing
terms at zero matched weight when proving the inequality
below.

## Removing multiple hits

Use [the arbitrary-weight reduction](hits.md).
Here is its role. At a loss $`e`$, for each free cell $`x`$
outside both lost sets let $`S_x=e\cup x`$ and
$`s_S=\sum_{y\in S}\beta_y`$. Keep $`x`$ independently with
probability $`\beta_x/s_{S_x}`$, zero at zero denominator.
Give a kept cell the new matched weights
$`\alpha_{S_x},s_{S_x}`$. A graph has only equal-cell hits.
The expected entropy times mass in these random graphs,
summed over $`e`$, covers the signed quantity in (2) times
$`p`$ by convexity of $`u\,\ln\,u`$. The difference from the
ordinary loss entropy includes exactly the charge for
choosing among the hits of one word.

The sum of expected prices does not exceed (3). Matched
products are preserved, mismatched products do not increase,
and the ordered tests' **subtracted** positive-part products
do not decrease after summation. The last step needs the
disjoint alternative row and column at each crossing.
See [equations (5)–(7) of the reduction](hits.md#paying-for-the-random-graphs).
Both mismatch coefficients above are positive, as required
there. A stronger comparison at just one loss is
[false](hits.md#a-stronger-comparison-fails). No loss-conditioned decision
is available to the labs.

It remains to prove (3) dominates the entropy times mass
on any one common-loss graph on six rows and six columns,
with arbitrary weights $`z_{ij}`$ at Alice's matching words
and $`t_{ij}`$ at Bob's cells. Now $`p=\sum z_u t_u`$ and
the target is

```math
J=p\,\ln\,p-\sum_u z_u t_u\,\ln(z_u t_u), \quad\text{(4)}
```

where $`u`$ indexes cells and $`0\,\ln\,0=0`$.

## First contact and deletion

Suppose the bound fails. Add $`\epsilon\sum_{u\ne v}z_u t_v`$
to $`P`$ on these graphs and increase $`\epsilon`$ to the
least nonnegative value that makes all inequalities true.
Such a value exists. For $`p>0`$, Jensen gives
$`J/p\le2\,\ln\sum_u\sqrt{z_u t_u/p}`$. The arithmetic-geometric
mean inequality and $`\ln\,w\le w-1`$ give $`J\le\sum_{u\ne v}z_u t_v`$.
For compactness normalize each list to have sum one. The minimum
of the modified price minus (4) is continuous in $`\epsilon`$
and equals zero at first contact. At zero matched mass the
point-mass floor is strictly positive, so contact has $`p>0`$.
Remove any singly supported cells. Strict positivity and
separate superadditivity preclude such a removal at contact.
Rescale to $`p=1`$ and write $`q_u=z_u t_u`$ on the common support.

Fix a support cell with mass $`q`$ and scale **both** of its
weights by $`s\ge0`$. The modified price as a function of $`s`$
minus $`D q s^2`$ is concave, where

```math
D=a+b+2c+L(k-1)^2 .
```

Indeed the bilinear part of the price has exactly the
indicated quadratic coefficient. In the first orientation
the subtracted terms are products
$`(k z_{ij}-z_{i+})_+(k t_{ij}-t_{+j})_+`$.
At the selected cell both factors are nonnegative convex
nondecreasing functions of $`s`$, hence their product is
convex. At every other crossing at most one factor varies.
The exchanged orientation works identically. The added
off-diagonal term is affine along this variation.

The concave function has an upper tangent at $`s=1`$
with slope $`J'(1)-2Dq`$. This follows by comparing its
two one-sided derivatives to those of the smooth lower
function $`J(s)-D q s^2`$ touching there. At $`s=0`$ its
value is at least $`J(0)`$. Thus

```math
-2q\,\ln\,q=J'(1)\le J(1)-J(0)+Dq
                 =-q\,\ln\,q-(1-q)\,\ln(1-q)+Dq .
```

For $`0< q< 1`$ this gives $`-\ln\,q\le D+1-q/2`$ by the
logarithm series. Since $`\ln\,15+1/30>1+D`$ and
$`-\ln\,q+q/2`$ decreases on $`(0,1]`$, every positive
mass exceeds $`1/15`$. This includes the singleton case.
Consequently **at most 14 cells** occur at contact.
No discretization of the local weights has been used.

## A lower quadratic form on the surviving cells

Drop the nonnegative extra price $`\epsilon`$. Write
$`x_u=\sqrt{q_u}`$. In each orientation mark a crossing
when at least one of $`f,d`$ is nonnegative, using the
definitions in (3). With both negative the contribution
to $`G`$ is zero. Otherwise it is $`fd`$. Every missing
cell gets two marks. Put $`h_u\in\{0,1,2\}`$ for the number
of marks on a present cell. At a present $`u=(i,j)`$ write
$`R_u,C_u`$ for the sums of $`x`$ over **other** cells in
its row and column, and $`T_u=R_u+C_u`$.
Let $`\nu=0.009135`$ and take

```math
\begin{array}{c|rr}
 h & d_h & w_h \\ \hline
 0&0&0\\
 1&0.29956&0.03199\\
 2&0.63579&0.05643
\end{array}
```

Define a symmetric matrix on present cells, with $`u=(i,j)`$
and $`v=(s,t)`$,

```math
K_{uv}=a+c(\mathbf{1}_{i=s}+\mathbf{1}_{j=t})+
 \frac{L}{2}(\mathbf{1}_{(i,t)\ \mathrm{missing}}+\mathbf{1}_{(s,j)\ \mathrm{missing}}).
```

Then

```math
P-bp\ \ge\ x^\top Kx+\sum_u
      [d_{h_u}x_u^2-2w_{h_u}x_u T_u+\nu h_u R_u C_u]. \quad\text{(5)}
```

Here are the entry comparisons. With marks fixed, write
$`P-bp=\sum M_{uv}z_u t_v`$. The two oriented tests add
$`L/2`$ times the first mark at $`(i,t)`$ plus $`L/2`$ times
the second at $`(s,j)`$, multiplied by
$`(1-k\mathbf{1}_{i=s})(1-k\mathbf{1}_{j=t})`$.
All entries are nonnegative. Replace the coefficients
of each pair of opposite terms by their geometric
mean, acting on $`x_u x_v`$, by arithmetic-geometric mean.

* With two distinct rows and columns, the directed
  coefficients are $`a+Li'/2,a+Lj'/2`$ with $`0\le i',j'\le2`$
  and sum of counts equal to the marks on both crossed
  corners. For each corner with zero, one or two marks
  the geometric mean pays at least the corresponding
  increment $`0,\nu/2,L/2`$ over the common base $`a`$,
  **adding** the two increments. Check the sixteen flag
  patterns by squaring. The missing corners give the last
  part of $`K`$. On present corners use $`L/2\ge\nu`$
  for two marks, giving $`\nu h_u R_u C_u`$.
* For a shared row or column put $`A=a+c`$, $`B=L(k-1)`$.
  Each directed coefficient is $`A`$ minus $`B/2`$ per relevant
  mark. When the endpoint counts are $`h,g`$, the two numbers
  of deductions sum to $`h+g`$. Each endpoint contributes at
  most one per direction. Except for $`h=g=1`$, the geometric
  mean is at least $`A-w_h-w_g`$ by the elementary comparisons
  in the checker.
* On one row, color the singly marked cells by which of
  the two tests marks them. For a pair of equal colors
  the coefficient is $`A-B/2`$. Opposite colors give at
  least $`\sqrt{A(A-B)}\ge A-B/2-\delta`$ with
  $`\delta=0.018336`$. If the two color sums of $`x`$ are
  $`u,v`$, the total deduction $`2\delta uv`$ is at most
  $`\delta(u+v)^2/2`$. Thus we may deduct $`\delta/2`$ on
  all off-diagonal singly marked pairs and $`\delta/2`$
  on each such diagonal in this row. Repeat for columns.
  Now $`A-B/2-\delta/2\ge A-2w_1`$. The original diagonal
  is $`a+2c+h L(k-1)^2/2`$, enough to pay $`d_h`$ above
  $`a+2c`$ after both deductions. This proves (5).

## Exact certificate for every weight

Let $`m`$ be the support size and $`y=\sqrt m\, x`$.
For $`u>0`$ the ratio

```math
\frac{2u^2\,\ln\,u-u^2+1}{(u-1)^2}
```

increases, with limit two at one. Its derivative has
the sign of $`(u^2-1-2u\,\ln\,u)/(u-1)^3`$, nonnegative
by differentiating the numerator. Take $`\rho`$ a rational
lower bound at $`\sqrt{m/15}`$. Then $`y_u>\sqrt{m/15}`$
and $`\sum y_u^2=m`$ give

```math
m H(q)\le m\,\ln\,m-\rho\sum_u(y_u-1)^2 . \quad\text{(6)}
```

Let $`N`$ be the matrix of the full right side of (5).
It suffices to check positive semidefiniteness of

```math
\begin{pmatrix}
 N+(\rho+\theta_m)I &-\rho\mathbf{1}\\
 -\rho\mathbf{1}^\top &m\rho
 \end{pmatrix}, \quad\text{(7)}
```

where $`\theta_m\le b-\ln\,m`$. Apply the form
to $`(y,1)`$ and use (6). This proves nonnegativity at
the hypothetical contact even without the extra term.
Since at least two cells are needed for a violation,
the extra term is strictly positive, a contradiction.

Run the [certificate](../checks/unequal.py) from the repository
root with `python3 -BS checks/unequal.py`. The checker only uses integers
and rational numbers. It first replaces each bracket in
(5) by

```math
-0.009(T_u-2.4 x_u)^2 .
```

This lower bound follows by dropping the nonnegative
last term and completing a square, since
$`w_h^2\le0.009(d_h-4.8w_h)`$ for $`h=1,2`$. If the
resulting test fails, restore one bracket in all three
possible ways and repeat. This permits even inconsistent
assignments of the marks. Order cells by decreasing
number of neighbors. A positive test covers every
unresolved assignment at that node.

Append columns of nonincreasing degrees on every possible
subset of rows. Sorting the rows forgets only a relabeling.
Adjacent swaps generate all permutations of equal-degree
columns. Independently count these orbits by the fixed-point
formula. A row cycle of length $`i`$ and a column cycle of
length $`j`$ contribute $`\gcd(i,j)`$ cell cycles of length
$`\mathop{\mathrm{lcm}}\nolimits(i,j)`$. Count selections of entire cycles
by total size, and average over both permutations. The
counts agree for each $`m`$. Transposition permits omitting
the orientation with lexicographically smaller sorted row
degrees than column degrees. Both sides of ties remain.

For logarithms remove powers of two, use the odd series
for $`2\mathop{\mathrm{atanh}}\nolimits`$ through degree 43 and a geometric
tail at argument at most $`1/3`$. Round $`\sqrt{m/15}`$ down
in millionths before (6). Round $`\rho`$ and
$`\ln(8/m)-1.1414`$ down in units of $`1/2000000`$, keeping
the latter exact at eight. In those units every entry
of (7) is integral. Fraction-free elimination checks all
leading principal minors. The run covers 36,887 orbits,
19,991 after the transpose screen and 20,831 successful
matrix tests. The assignment counts are checked separately.

## Equality for the price

There is one singular case up to the screened permutations
and transpose. It is the two-by-four rectangle with no marks
on its eight edges. The leading block is positive definite
and the full row sums vanish. Its kernel consists of constant
vectors. Thus $`q`$ must be uniform. On this rectangle the
opposite coefficients agree, so equality of the arithmetic
and geometric means forces $`z_u/t_u`$ constant. Conversely,
two constant positive arrays on this common rectangle give
equality since $`8a+6c+b=\ln\,8`$. The argument at first contact
also applies directly at equality with $`\epsilon=0`$.
This proves sharpness of $`b`$ for the **fixed** remaining
coefficients. A [second derivation](stationary.md) uses a different
finite estimate to establish the same sharp endpoint.

This equality does not make (1) a sharp protocol bound.
At equality and positive mass in the multiple-hit reduction,
the sum of expected graph masses equals $`p`$ and every
nonempty product of lists in the random graphs must attain
the price. A graph of zero matched mass can attain it only
with zero total product. The surviving graphs have ratio
of total product to hit mass eight. Since the two mismatch
coefficients are strictly positive, no mismatched product
can be lost in the reduction at equality. Thus every such
original leaf also has ratio eight. The root ratio $`64/9`$
is smaller. In fact there is a uniform strict gap for the
pair. Normalize each list to sum one. The continuous price
minus clipped entropy charge has a positive minimum on the
compact set $`p\ge 0.13`$, since every zero has $`p=1/8`$.
The mean $`p=9/64`$ forces positive probability bounded
away from zero on this set. We do not use this nonnumeric
improvement in the reported bound.

## Revisits and the rate

The bound also holds per opened pair in the
[stream model](ordered.md#choosing-and-revisiting-several-groups).
A finite bank starts with independent successes. Alice can
act jointly. Bob can choose pairs of untouched successes
by public information and revisit any opened pair, keeping
the quantum registers of different pairs separate. Use
only classical coordination between them, no regrouping.
Require diagonal accumulated effects per opened pair on
each credited refined path. An unused signal can be
discarded. A processed pair set aside on an otherwise
credited path still has to meet the refined condition.

At each opening treat all systems except this pair's Bob
and loss registers as the first lab in the proof. The
other systems, including all coherence on them, are in
the Alice columns for that pair. Bob's cell is initially
uniform given its occupied grid, whose prior can be
arbitrary. Each later action splits one list as in (3),
since only Bob's actions on this pair affect its receiver
columns. The root bound holds with that arbitrary prior.
At a final pure path, conditional entropy on the entire
receiver given all losses is at most the sum of
$`S(B_g|E_g)`$ by the chain rule and strong subadditivity.
Resolve untouched discarded receiver registers to basis
labels, giving zero for those outputs. Take positive
parts and sum the conditional bounds over openings.
This charges even a variable number of pairs at (1)
times their expected count. There is no assertion about
a coherent receiver coupling different pairs.

With $`Y_2`$ the yield in bits per pair, the matched
[other counts and pooling rule](pool.md) give

```math
R(v)=\frac{3v(1-v)^2Y_2/2+2v^2(1-v)\,\log_2 18+v^3\,\log_2 56}{8}.
```

At every fixed $`0< v< 1`$ the public one-count frequency tends
to $`3v(1-v)^2`$ and at most one success is left over by full
pairing. For a fixed finite protocol, reserve slightly fewer
than typical numbers of each credited transcript, use reverse
hashing on each group and output a product on shortage.
Let the bank grow, then remove slack. The upper comparison
charges the actual mean even for the stream, with no fixed
transcript frequency assumption. Only now take survival small.
The score's per-call leading coefficient is bounded by
$`3(\ln\,8-5707/45000)/(16\,\ln\,2)< 0.528194`$, below three rails.
For the scope beyond diagonal effects, see the [two
interference terms](phase.md) and [the coherent list](merge.md).
Neither the separate half-survival record nor the optimized
probe argument enters this calculation.
