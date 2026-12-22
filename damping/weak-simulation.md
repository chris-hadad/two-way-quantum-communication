# Multiplicity changes the projective simulation of the weak test

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md#first-measurements)

Does a measurement with three distinct eigenvalues behave like
a three-level measurement? Even for one bit, the answer can
depend on what happens to the quantum state. Here we give
disjoint bounds on the noise needed to simulate one detector
and its three-level compression.

Consider just Bob's [three-block measurement](gain.md#a-weak-test-of-three-survivors).
On his $`5^3`$ labels it has one operator per result,

```math
K_\pm=\sqrt{(I\pm tF)/2},\quad t=91/2000000,\qquad
 F=\mathop{\mathrm{diag}}\nolimits(1,-1,0,0,0)^{\otimes3}.
```

Write the multiplicities of $`1,-1,0`$ as $`k,k,m`$. There are
four tensor entries of each nonzero sign and 117 zeros. The
three-level compression uses $`k=m=1`$. Require equality of
the resulting instruments on **all** inputs of their respective
dimensions, with the same input and output dimensions in each test.
We write the threshold as v with subscripts k and m.

Use [Khandelwal and Tavakoli, v2, Eq. (1)](https://arxiv.org/html/2503.00956v2#S2)
for projective simulation. Allow shared classical selection, a
projective measurement on the input and arbitrary outcome-dependent
quantum channels and classical remapping. Let v be the greatest
coefficient of the target instrument in a simulable mixture
with an arbitrary two-outcome noise instrument. This is their
[optimized noise convention](https://arxiv.org/html/2503.00956v2#S4.SS1).
We use the simulation definition directly. A [separate qubit
example](../instruments/shared-choice.md) shows why one must keep
the random measurement setting common to all its outputs.
The set of simulations
is compact by the finite ranks and outcomes,
compact parameter sets and the finite-dimensional convex hull.
Then

```math
v_{1,1}<.999981801,\qquad
 .99998558388102 < v_{4,117}<.99998558388108 .
```

The extra neutral directions can help a projective simulator.
This comparison concerns the full measurement. It gives no
conclusion about whether the perturbed instrument preserves
the tiny gain in distillation, an implementable channel rate or
ordinary channel capacity. Arbitrary noise in a mixture of quantum
maps differs from noise in a likelihood before taking the root.

For the outcome probabilities alone, measuring the diagonal
basis and drawing a bit works in either dimension. The test
below also checks the quantum state that comes out. It was
motivated by the [noise comparisons](../REFERENCES.md#first-measurements)
for unsharp measurements.
[Check the bounds](../checks/detectors/visibility.py).

## A witness for a projective simulation

Write $`|D\rangle`$ for unnormalized matrix vectorization. With
Choi matrices in this convention, a simulation with matrices
$`J_\pm`$ works at v exactly when

```math
J_s\succeq v |K_s\rangle\langle K_s|,\qquad s=\pm .
```

For $`v<1`$, divide the two positive differences by $`1-v`$ to
get the required noise. The sum is trace preserving by subtraction.
At one the positive differences must vanish.

For any two test matrices $`D_\pm`$ the functional
$`\sum_s\langle D_s|J_s|D_s\rangle`$ on a projective simulation
is bounded by

```math
\max_{P}\big(\|D_+P\|_1^2+\|D_-(I-P)\|_1^2\big). \quad\text{(1)}
```

Here the norms are sums of singular values. Indeed first choose
a deterministic remapping by absorbing its randomness into the
classical selection. Orthogonal outcomes with the same final label
can be grouped and then distinguished inside the conditional channel.
This is the binary version of [their Appendix A](https://arxiv.org/html/2503.00956v2#A1).
On a projection P the branch contributes
$`\sum_j|\mathop{\mathrm{tr}}\nolimits D^\dagger L_j P|^2`$ for channel Kraus
operators $`L_j`$. The Euclidean norm of these overlaps is the
maximum absolute overlap after taking a linear combination with
a unit coefficient vector. Any such combination is a contraction
by Cauchy and $`\sum L_j^\dagger L_j=I`$. Trace duality proves
(1). Convex mixtures preserve the bound.

For the qutrit use $`D_+=\mathop{\mathrm{diag}}\nolimits(3,1,1)/5`$, with
the two signal entries swapped for minus. On a rank r projection
the sum is at most the sum of the r largest singular values by
compression of $`D^\dagger D`$. For all four rank splits (1)
is thus at most one. With $`X=\sqrt{1+t},Y=\sqrt{1-t}`$ the
target functional is $`[(3X+Y+1)/5]^2`$, giving the upper bound.

## A simulation on the large space

Take $`k=4,m=117,R=k/m`$. For the plus branch pair the k positive
basis vectors e with a uniformly random ordered selection of k
distinct neutral vectors f. Use independent fair signs $`\epsilon`$
in those planes. Project onto the span of $`pe+q\epsilon f`$
for all k pairs, and take the complement for minus. Here
$`(p,q)`$ is a unit vector with nonnegative entries. On plus use
a conditional unitary carrying each of the projected directions
to $`ue+v'\epsilon f`$. On minus send $`qe-p\epsilon f`$ to
$`re-s\epsilon f`$ and keep unpaired directions fixed. Again
$`(u,v'),(r,s)`$ are nonnegative unit vectors. Each instruction
maps an orthonormal set to another and extends to a unitary.
Randomly swap the two signal spaces and outcome signs with
probability one half.

In the sector order positive, negative, neutral, the two mean
Kraus operators for the plus result, conditional on the last
coin, have diagonal block values

```math
A=(pu,0,Rqv'),\qquad B=(1,qr,1-R+Rps).
```

Averaging signs cancels off-diagonal terms. For minus interchange
the signal entries. The averaged outer products dominate the
outer products of the means. Suppose

```math
(X,Y,1)=w\mathbf{1}+l A+b B,\quad
 L=\sqrt{l^2+b^2},\quad D=w+L
```

with positive coefficients. Mix a fair coin returning the input
unchanged with the projection simulation in proportions $`w/D,L/D`$.
On each sign its Choi matrix dominates
$`(w|I\rangle\langle I|+L|A\rangle\langle A|+L|B\rangle\langle B|)/(2D)`$
in corresponding coordinates. Weighted Cauchy gives domination
of the target at $`v=D^{-2}`$, since
$`w^2/w+(l^2+b^2)/L=D`$.

Write each successive unit vector using the parameter x as
$`((1-x^2)/(1+x^2),2x/(1+x^2))`$. The choices $`1/3,0,0`$
already give $`D<1.000008<(3X+Y+1)/5`$. For the sharper
lower bound take

```math
.363954189867,\quad .011299336151,\quad .048645741469.
```

The parameters are exact decimals. Solve the three linear equations
for $`w,l,b`$. At both endpoints of the two root intervals all
three coefficients are positive. The maximum D is bounded above
by the largest upper bound at the four corners, by convexity.

## Upper bound over all projectors

Use diagonal witnesses with sector entries $`D_+=(a,b,c)/k`$
and $`D_-=(b,a,c)/k`$, where

```math
a=.472342766,\quad b=.15549442,\qquad
 c=R(1-a-b),\qquad 0 < c < b < a.
```

Each has trace one. We show the right side of (1) is at most
one. This gives the bound $`[aX+bY+1-a-b]^{-2}`$. By symmetry
and Euclidean duality it suffices to prove, for $`0\le z\le1`$,

```math
z\|D_+P\|_1+\|D_-(I-P)\|_1\le\sqrt{1+z^2}.
 \quad\text{(2)}
```

Here is a useful cost of deleting a subspace. For a positive
definite diagonal matrix D and an orthonormal basis $`u_j`$ of
the range of P, write $`D_{\perp j}=D(I-u_ju_j^\dagger)`$.
Then

```math
\|D\|_1-\|D(I-P)\|_1\ge
      \sum_j(\|D\|_1-\|D_{\perp j}\|_1). \quad\text{(3)}
```

In fact $`\int_0^\infty\ln(1+x^2/t^2)\,dt=\pi x`$ for $`x\ge0`$
by integration by parts. Apply this formula to the singular values.
In a basis starting with the chosen range, put
$`M=I+D^2/t^2`$. The ratio of its determinant to that of
the complementary principal block is the reciprocal determinant
of the range block of $`M^{-1}`$, by the Schur complement.
Hadamard's determinant inequality gives a lower bound on the
log ratio by $`-\sum_j\ln\langle u_j,M^{-1}u_j\rangle`$.
Each individual integral is the one-dimensional deletion
cost times $`\pi`$, proving (3).

Choose a basis of the range of P with at most k vectors having
a component on the positive signal space. This is possible by the
rank bound on its projection there. In the remaining kernel use
the same construction on the negative space, leaving at most k
more vectors. The rest are neutral. For a vector of the first
kind let x be its squared norm in the **two** signal spaces.
For the plus term use $`\|D_+P\|_1\le\sum_j\|D_+u_j\|`$ and
upper-bound both signal entries by $`a/k`$. For the minus term
use (3) and lower-bound both signal entries by $`b/k`$. This
only decreases the lower deletion cost since
$`-\ln\langle u_j,(I+D_-^2/t^2)^{-1}u_j\rangle`$ increases with
each diagonal entry. The reduced deletion cost times k is
$`b+c-\sqrt{b^2(1-x)+c^2 x}`$, by compressing to the direction
orthogonal to the removed vector in the two-dimensional plane.
The same formula is valid at x zero and one. For a vector of
the second kind use the actual signal entries b and a respectively.

Consequently the left side of (2) is bounded above by

```math
1+\max(0,\sup_x f_{ab}(z,x))+\max(0,\sup_x f_{ba}(z,x)),\qquad
 f_{ab}= z\sqrt{c^2+(a^2-c^2)x}
       +\sqrt{b^2-(b^2-c^2)x}-b-c .
```

All x range over $`[0,1]`$. Neutral directions contribute
$`(z-1)c/k\le0`$. To check the second supremum through $`z=.6`$,
use Cauchy with $`U=a^2-c^2,V=b^2-c^2`$,

```math
f_{ab}\le\sqrt{(z^2U+V)(c^2/U+b^2/V)}-b-c ,
 \quad\text{(4)}
```

exchanging a,b for the second. At .6 the second upper bound
is negative. For the first supremum complete the square in
$`G=\sqrt{b^2-(b^2-c^2)x}`$. This gives

```math
c^2+Ux+(1-b-c+G)^2
 \le c^2+U\big(b^2/V+(1-b-c)^2/(a^2-b^2)\big)<1 .
```

Cauchy with $`(z,1)`$ gives $`1+f_{ab}\le\sqrt{1+z^2}`$.

For $`.6\le z\le1`$, use (4) for both terms. The resulting
upper bound with positive parts is convex in z. It lies below
the affine tangent $`(1+.6z)/\sqrt{1+.6^2}`$ at both endpoints,
as checked by rational squares. This completes (2).

The [checker](../checks/detectors/visibility.py) uses adjacent rational square roots at denominator
$`10^{32}`$ with both integer endpoint tests. The rotation and
witness choices came from a small continuous optimization and
were rounded outward or retested as exact inputs. No numerical optimizer or assumption about the symmetry
of an optimal simulator enters the upper bound. See the
[reproduction instructions](../checks/README.md#first-measurements).
