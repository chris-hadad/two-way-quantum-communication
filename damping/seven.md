# A finite separation for every number of copies

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

Use the [uniform measured pair](tight.md) with both
public flags. Let $`F_{\rm SEP}(n,K)`$ be the best overlap
on $`n`$ pairs with one maximally entangled target of rank
$`K`$, counting failures. The operation can be **any**
trace-preserving list of product Kraus operators. The
two local factors may each act jointly across every
input at their own laboratory. In particular this includes
all ordinary local protocols and their limits. Define
$`F_{\rm PPT}`$ with completely PPT-preserving channels.
Then

```math
\begin{aligned}
  \frac{55+\sqrt7}{63}
       &\le F_{\rm SEP}(1,7)
           <\frac{20}{21}-\frac{1}{108864},\\
 F_{\rm PPT}(1,7)&=\frac{20}{21},\\
 F_{\rm SEP}(n,K)&< F_{\rm PPT}(n,K)
                       \quad(7^n\le K<16^n).
 \end{aligned}
\quad\text{(1)}
```

The two values coincide for $`K\ge16^n`$ and for $`K\le5^n`$.
In the first line the lower bound is the
[orthogonal-column optimum](ranks.md). The unrestricted
rank-six question remains open.

This is a **finite** comparison. The last strict inequality
uses an event of probability $`(5/9)^n`$. It says nothing
about the size of the separation on typical strings in
the limit. For example, $`7^n`$ has rate $`\log_2 7`$ below
three rails and below the PPT capacity. A gap at each
$`n`$ is compatible with both overlaps tending to one.

## The two equalities required of a complete decoder

Condition on five hits, of mass $`5/9`$. Set $`L=1152`$
and use the even XOR representative. Alice holds an
orientation $`h`$, a rectangle $`P`$ specified by two
unordered pairs of sites on side $`h`$, and a singleton
cell $`z`$ on the opposite side. Bob holds a quadrant
and a cell. Use $`i\sim j`$ for cells differing on both
axes, and $`P(i,j)`$ for their rectangle when $`i\sim j`$.
For $`z\in P`$ denote its opposite corner by $`P-z`$.

Write $`H`$ for the unnormalized physical density on this
flag. Its mixed part is the sum of 256 outer products of

```math
\begin{aligned}
  w_{ab}={}&\sum_{i\sim a}|0,P(a,i),b\rangle|0,i\rangle\\
            &+\sum_{j\sim b}|1,P(b,j),a\rangle|1,j\rangle ,
 \end{aligned}
```

one per mixed loss. The two orientations have to be
added before taking the outer product. Its singleton part
is the sum of 72 outer products of

```math
v_{hP}=\sum_z |h,P,z\rangle|1-h,z\rangle .
```

Their respective traces are $`4L,L`$. Let $`U`$ be ones
on equal-difference blocks on the whole five-hit alphabet,
as in [the phase comparison](ppt.md#the-upper-estimate).
Then $`U\ge H`$, $`U^\Gamma\ge0`$ and $`\mathop{\mathrm{Tr}}\nolimits U=32L`$.
In fact $`U^\Gamma`$ is ones on each equal-sum block.
All entries are in the real site basis, with transpose
on Bob.

For a channel write $`X=K\Lambda^*(\Phi_K)`$, where
$`\Phi_K`$ is the normalized target projector. We have
$`0\le X\le K I`$ and $`-I\le X^\Gamma\le I`$. On the
all-five string, for $`K\ge7^n`$ the exact PPT value is
$`(32/5)^n/K`$. The preceding comparison gives the upper
bound. The two [PPT tests](ppt.md#two-positive-tests-for-the-lower-estimate)
sum to a positive operator of norm seven, transposed
norm one and score $`32L`$ on $`H`$. Its tensor power
gives the required $`X`$.

Write the product maps as $`A_j\otimes B_j`$ and
$`V_j=A_j\otimes\overline{B_j}`$. Let $`J`$ interchange the
two output vectors. Then

```math
\sum_j V_j^\dagger V_j=I,\qquad
 X^\Gamma=\sum_j V_j^\dagger J V_j .
```

This uses transpose of the **entire** completeness equation.
In particular an operator that kills every physical input
still enters the first identity. Compactness supplies a
finite maximizing list for every fixed input and output
dimension. The normalized separable Choi operators form
the convex hull of a compact set and the trace-preserving
condition is closed. Every such operator has a finite convex
decomposition. If equality held, both nonnegative terms
in

```math
\begin{aligned}
   (32L)^n-\mathop{\mathrm{Tr}}\nolimits (X H^{\otimes n})
    ={}&\mathop{\mathrm{Tr}}\nolimits [(I-X^\Gamma)(U^\Gamma)^{\otimes n}]\\
       &+\mathop{\mathrm{Tr}}\nolimits [X(U^{\otimes n}-H^{\otimes n})]
 \end{aligned}
```

would vanish. Positivity, separately on every branch, implies

1. $`V_j`$ maps the range of $`(U^\Gamma)^{\otimes n}`$ into
   symmetric tensors.
2. The functional $`\langle\Omega_K|(A_j\otimes B_j)`$,
   with $`\Omega_K=\sum_i|i,i\rangle`$, vanishes on the
   range of $`U^{\otimes n}-H^{\otimes n}`$.

Here and below no operator is divided by the probability
of its branch.

## Why equality requires at least sixteen to the power n

Fix a branch. Fix Alice's string of majority orientations
and rectangles. Write $`m=2n`$ and use $`x`$ for her $`m`$
singleton indices. Denote her output columns by $`a_x`$.
Index Bob's sectors by subsets $`D`$ of the copies. On $`D`$
his quadrant agrees with Alice's majority, elsewhere it
is opposite. Use $`q_D(y)`$ for the columns of $`\overline B`$
in that sector and $`q_y=q_\varnothing(y)`$. In substrings
a set of copies represents both axes of each copy.

On the all-singleton sector constraint 2 gives

```math
\sum_z \langle q_{(v,z)},a_{(u,z)}\rangle=0
\quad\text{(2)}
```

for every nonempty set of mismatched axes and every choice
$`u_i\ne v_i`$ on them, with $`z`$ common on all remaining
axes. Indeed, at fixed majority rectangles the equal
differences on a singleton axis group all matches into one
block and each ordered mismatch into a singleton. Every
such block containing a mismatch belongs to the excess
$`U^{\otimes n}-H^{\otimes n}`$. Constraint 1 gives
$`a_x\wedge q_x=0`$, writing $`a\wedge b=a\otimes b-b\otimes a`$.
When $`x,y`$ differ in one index, the same constraint on a
two-element sum block gives

```math
a_x\wedge q_y+a_y\wedge q_x=0.
\quad\text{(3)}
```

Two mismatches in one copy are more delicate. The sum
block there contains both orientations.

### Decoupling the two orientations

Introduce four formal variables $`z_{i,t}`$ at each site
$`i`$ and let $`a(z)=\sum_x a_x\prod_i z_{i,x_i}`$. Similarly
form vector polynomials for Bob. Use fixed indices instead
of variables on any chosen subset. If the Alice slice or
the whole Bob map is zero, the required vanishing statements
are immediate. Otherwise choose **any inclusion-maximal**
$`D`$ with a nonzero Bob sector. Fix $`u_D`$ such that
$`q_D(u_D,z_{\bar D})`$ is nonzero, minimizing the number
of sites outside the specified Alice majority pairs on $`D`$.

We claim that for every $`x_D`$,

```math
a(x_D,z_{\bar D})\wedge q_D(u_D,z_{\bar D})=0 .
\quad\text{(4)}
```

On $`D`$ fix Alice's singletons. At an incident site the
equal-sum block is a singleton. At a nonincident site
it is the three-term sum over the three choices of Bob
site in the union of his site and Alice's edge, with
Alice holding the other two. Every new choice in this
sum puts a Bob site back into the original edge. Any
term using a new choice vanishes by minimality. This
works independently on the two axes.

On the other copies use on each axis the formal vector
$`\sum_{r,s}z_{i,r}z_{i,s}|r,s\rangle`$ on Alice's
singleton and Bob's site. The matching terms and the
symmetrized mismatches are equal-sum vectors except when
both axes of one copy mismatch. Complete each such summand
by the opposite-orientation square with the same scalar
coefficient. Now the vector is in the range of the
equal-sum matrix, and each added term uses a Bob sector
strictly containing $`D`$. These vanish by maximality.
Constraint 1 on the product gives exactly (4).

Factor the greatest common polynomial divisor of the
nonzero entries of $`a(z)`$, writing

```math
a(z)=p(z_L)c(z_J),\qquad L\sqcup J=[m] .
```

In this subsection $`L`$ denotes a set of axes. The entries
of $`c`$ have no common nonconstant factor. The split of
variables follows since each nonzero entry has degree one
homogeneously in each group of four variables. Minimal
and maximal group degrees add under multiplication, so
each group belongs to only one factor. In a polynomial
ring over the complex numbers any polynomial vector
proportional to $`c`$ over the fraction field is a polynomial
multiple of it. A nonconstant denominator in lowest terms
would divide every entry.

Sum (4) with the missing monomials. The nonzero polynomial
$`q_D(u_D,z_{\bar D})`$ must be a multiple of $`c`$. It has
no variables from $`D`$, so $`J`$ avoids those axes. Apply
this to **every** maximal sector. If $`M`$ is the union
of nonzero Bob sectors, all its axes belong to $`L`$.

Fix $`x_M`$. Put matched kets there and use the same formal
vectors on the complement. The correcting terms outside
$`M`$ vanish as before. Thus

```math
a(x_M,z_{\bar M})\wedge q_\varnothing(x_M,z_{\bar M})=0 .
```

If Alice's polynomial on that slice is nonzero, then

```math
q_\varnothing(x_M,z_{\bar M})
                   =d_{x_M}(z_{L\setminus M})c(z_J).
\quad\text{(5)}
```

This includes the zero multiple. The same conclusion holds
on a neighboring slice differing at just one site, even
if Alice's polynomial there vanishes. In that case use
one symmetrized mismatch at the differing site and matched
kets elsewhere on $`M`$. The term with the zero Alice
polynomial drops out and the other forces (5) on the
neighbor. This argument also allows $`M`$ empty.
### Eliminate exceptional columns

In coefficient form $`a_{(l,j)}=p_l c_j`$ with $`l,j`$ on
$`L,J`$ respectively. Set $`w_l=\sum_j\langle q_{(l,j)},c_j\rangle`$.
For mismatches contained in $`L`$, (2) gives
$`\sum_z p_{(u,z)}w_{(v,z)}=0`$ for every nonempty
mismatch pattern. If $`w\ne0`$, the supports of $`p,w`$
must both be the **same single string**. Indeed take
$`l,l'`$ of maximal distance with $`p_l w_{l'}\ne0`$.
If they differ, fix exactly those differing entries.
Every other nonzero term in the sum would give an index
of $`p`$ at still greater distance from $`l'`$. A single
nonzero term cannot sum to zero.

Where (5) holds, $`q_{(l,j)}=d_l c_j`$ and
$`w_l=\bar d_l\sum_j\|c_j\|^2`$. This applies on the support
of $`p`$ and one site from it. If $`w=0`$, every Bob column
on or one site from a nonzero Alice column vanishes.
If $`w\ne0`$, on the support of Alice's columns we have
$`q_x=\lambda a_x`$ for a common nonzero scalar $`\lambda`$,
and every neighbor outside that support has $`q_y=0`$.
This also covers a missing $`c_j`$ at the same $`l`$.

Put $`t_x=\langle q_x,a_x\rangle`$ on each branch.
In both alternatives

```math
\left\|\sum_x a_x q_x^\dagger\right\|_2^2
                      \ge\sum_x |t_x|^2 .
```

The norm is Hilbert-Schmidt. In the nonzero case the
difference is $`|\lambda|^2\sum_{x\ne y}|\langle a_y,a_x\rangle|^2`$.
Both sides sum over branches to $`4^m`$ by completeness.
For the left use the full all-singleton vector on this
slice. For the right use matched basis inputs and
$`a_x\wedge q_x=0`$. Thus all nonzero Alice columns in
the nonzero case are orthogonal. In particular
$`\langle q_y,a_x\rangle=0`$ for all ordered neighbors.

For any neighbors $`x,y`$ the image
$`a_x\otimes q_y+a_y\otimes q_x`$ is symmetric by (3).
Summing its squared norm over branches gives two by
transposed completeness. Equating this to its swap
expectation and using the neighbor orthogonality gives

```math
2=2\mathop{\mathrm{Re}}\nolimits
                          \sum_{\rm branches}t_x\overline{t_y}.
```

Both vectors of $`t`$ values over the branches have norm
one. They are identical along every edge of the connected
Hamming graph. Some branch must therefore have $`t_x\ne0`$
for **every** $`x`$. It needs $`4^m=16^n`$ orthogonal output
vectors. This proves strictness on the all-five component
for $`7^n\le K<16^n`$.

The public class strings are nondisturbing local flags.
The best overlaps in both classes are the weighted sums
of their conditional optima. Each channel restricts to
each flag, and one can compose the flag measurement with
its conditional channels. Thus the strict gap on one
positive-probability flag proves (1) on the original
measured pairs. At $`K\ge16^n`$ the [ordinary pure
response](halves.md) outputs ranks 8, 4 and 16
with probabilities $`4/9,4/9,1/9`$ per pair. Embed all
outputs, obtaining $`(64/9)^n/K`$, the PPT upper bound by
the phase comparison. Up to $`5^n`$ use the [rank-five
list](sharpness.md#exponent-fluctuations-and-perfect-ranks)
and local reduction.

## A numerical gap at seven

Here is a quantitative proof from the same physical
rectangles, avoiding estimates on polynomial factors.
Use one pair and rank seven. Return $`L`$ to its value
1152. At a fixed product operator and fixed orientation
and rectangle $`P`$, let $`X`$ be the seven-by-sixteen array
of Alice columns $`a_z`$, $`Y`$ the array of conjugated
Bob columns in the singleton quadrant, and $`Y'`$ the one
in the majority quadrant. Write $`X'_Q`$ for the Alice
array in the opposite orientation at rectangle $`Q`$.
For any rectangle $`Q`$ let $`L_Q`$ be the symmetric matrix
interchanging its opposite corners and zero elsewhere.
Define the three local deficits

```math
\begin{aligned}
 C&=XY^\dagger,\qquad \alpha=\mathop{\mathrm{Tr}}\nolimits C/7,\qquad
 d=\|C-\alpha I\|_2^2,\\
 h&=\sum_{u\in P,z}
   \left(\|a_z\|^2\|Y'_u\|^2-|\langle Y'_u,a_z\rangle|^2\right),\\
 r&=\sum_Q\|X L_Q Y^\top-Y' L_P(X'_Q)^\top\|_2^2 .
 \end{aligned}
```

In $`h`$, $`Y'_u`$ denotes a column. Set $`G=7\cdot9L(20/21-F)`$
for the overlap $`F`$ on the full pair. Then

```math
G\ge\sum (7d+h+r/2)
\quad\text{(6)}
```

over all product operators and all 72 Alice slices.
Indeed the singleton part can contribute at most seven
per unit trace and its deficit is $`7\sum d`$. The mixed
part has price $`25L`$ by the [majority comparison](ppt.md#the-upper-estimate).
Its deficit includes $`h`$ on the one-element physical
sum blocks. The two orientations in each doubly mismatched
sum block contribute the squared distance of the two
four-term sums after output swap. In matrix form this is
the summand of $`r`$, counted twice across the slices.
The remaining terms are nonnegative. This is the
sum-block calculation
with the same rectangle indices. Four hits cost at most
seven here. The resulting total price is
$`(7+25+28)L=60L`$, attained by PPT at rank seven.

For any rank-seven projections $`P_1,P_2`$ on dimension
sixteen,

```math
\sum_Q\mathop{\mathrm{Tr}}\nolimits (P_1 L_Q P_2 L_Q)
                                                   \ge63/4 .
\quad\text{(7)}
```

On one axis write $`S_e`$ for the two-site exchange on
an edge, zero off the edge. The map
$`Z\mapsto\sum_e S_e Z S_e/3`$ fixes identity, multiplies
traceless diagonals by $`-1/3`$ and transposes off-diagonal
matrices divided by three. Its tensor square has norm
at most $`1/3`$ in Hilbert-Schmidt space off the constants.
Center each projection by subtracting $`(7/16)I`$ and apply
Cauchy-Schwarz. This gives
$`9\cdot49/16-3(7-49/16)=63/4`$.

Put $`u=(|\alpha|-\sqrt d)_+`$,
$`N=\|X\|_2\|Y\|_2`$ and
$`M=\|Y\|_2(\sum_Q\|X'_Q\|_2^2)^{1/2}`$.
When $`u>0`$, $`C`$ has smallest singular value at least
$`u`$. For the seven singular values $`s_i,t_i`$ of $`X,Y`$
we have

```math
\sum_i s_i^{-2}\le\|Y\|_2^2/u^2,\qquad
        \sum_i t_i^{-2}\le\|X\|_2^2/u^2 .
```

For example $`X^\dagger(XX^\dagger)^{-1}C`$ is the
projection of $`Y^\dagger`$ onto the row space of $`X`$.
Use the right singular vectors $`p_i,z_j`$ and put
$`w_{ij}=\sum_Q |p_i^\dagger L_Q\overline{z_j}|^2`$.
These weights sum to at least $`63/4`$ by (7) and are at
most four since the matrices $`L_Q/2`$ are orthonormal.
Cauchy-Schwarz gives

```math
\left(\sum_Q\|XL_QY^\top\|_2^2\right)^{1/2}
   =\left(\sum_{ij}w_{ij}s_i^2 t_j^2\right)^{1/2}
   \ge\frac{63u^2}{8N}.
```

Projecting $`X`$ away from any line leaves sum of squared
singular values at least $`36u^2/\|Y\|_2^2`$ by the
reciprocal estimate on six of them. Apply to each
nonzero $`Y'_u`$ in the definition of $`h`$ (here the
subscript is a site). Hence
$`\|Y' L_P\|_2\le\sqrt h\,\|Y\|_2/(6u)`$.
The triangle inequality across the rectangles now gives

```math
\frac{63}8u^3\le N(u\sqrt r+M\sqrt h/6)
        \le N\sqrt{u^2+M^2/72}\sqrt{r+2h}.
```

The last estimate also holds when $`u=0`$.

Write $`T=\sum u^2`$ and $`D=\sum d`$. Completeness on
the entire alphabet gives
$`\sum N^2=72\cdot16^2=18432`$,
$`\sum M^2=36\cdot18432=663552`$ and
$`7\sum|\alpha|^2+D=L`$. For the first two identities
use every ordered pair of local columns. The last uses
the 72 physical singleton vectors. Raise the preceding
bound to power $`2/3`$, apply Hölder over all branches
and slices, and use (6) to get

```math
\begin{aligned}
  (63/8)^2 T^3&\le18432(T+663552/72)\,2G,\\
  (\sqrt{(L-D)/7}-\sqrt D)_+^2&\le T\le L/7 .
 \end{aligned}
```

If $`G\le2/3`$ then $`D<1/10`$, so $`T>(12.82-0.32)^2>156`$.
But
$`18432(L/7+663552/72)(4/3)<156^3(63/8)^2`$,
a contradiction. Thus the first line of (1) holds.
The [rectangle checks](../checks/rectangles.py) verify the swap identity and the full charge in the original labels. The [rank checks](../checks/ranks.py) include the numerical contradiction. The tensor and
stability arguments require the proofs.
