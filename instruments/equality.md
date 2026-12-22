# Recognizing every instrument with the largest gap

[Research home](../README.md) · [Qubit instruments](README.md) · [Checks](../checks/README.md#qubit-instruments)

[The sharp bounds](sharp-bounds.md) all have the **same equality
cases**. One can recognize them by the classical label and a
single binary test of the output. The proof has to allow a
simulator to keep the full input under a trivial projective
measurement and then use an arbitrary channel. That freedom
will force orthogonality of output states.

Use [the two sets](shared-choice.md#what-the-rank-conditions-allow)
P and R. Let $`T\in R`$ have qubit input, finite-dimensional
output and finitely many classical labels. Put $`c=\sqrt{2/3}`$,
and let $`D_t`$ depolarize the input with visibility t.

The following are equivalent.

1. The greatest $`v\in[0,1]`$ for which $`T\circ D_v\in P`$ is c.
2. The distance from T to P in the full diamond norm is $`1-c`$.
3. The greatest $`v`$ with $`vT+(1-v)N\in P`$ for some instrument N
   is $`(1+c)/2`$.
4. The greatest such $`v`$ when also requiring $`N\in P`$ is
   $`2c/(1+c)`$.
5. After seeing the label one can make a **binary projective readout**
   on the output, then map label and result to four names, obtaining
   exactly a tetrahedral qubit measurement on the input.

One may allow a binary POVM and random relabeling in 5. The proof
gives a projective choice and deterministic relabeling. This is a
characterization within R. A decoder by itself does not put an
arbitrary instrument in R. A test with three possible readings for
one label would need a different argument.

In particular for two labels and a qubit output, equality forces
exactly the [grouped tetrahedron](shared-choice.md#the-two-bit-test),
up to choices of axes, naming and output bases which can depend on
the label. With only one output dimension or one classical label
the two sets agree. For each choice of dimensions allowing at least
two labels and at least two output dimensions, zero-padding the
example suffices for sharpness.

## Why the input comparison is decisive

Write T as $`qM+(1-q)C`$ using any rank-vector decomposition.
The deterministic-label channels are grouped into C. The
two-label pieces are grouped into M. A piece of the latter kind
is a measure-and-prepare map with a refined qubit POVM, whose
effects at each of the two labels have total trace one. This follows
by resolving its two separable Choi matrices and using their summed
input marginal. Normalize the piece to unit weight before reading
these traces. Omit zero terms.

If $`q=0`$, T belongs to P. Otherwise take u to be either noise
guarantee in 3 or 4 for M. If $`uM+(1-u)N\in P`$, use the same N
for T with

```math
      v=(1-q+q/u)^{-1}.
```

The resulting simulator uses weights $`v(1-q)`$ and $`vq/u`$
on C and the simulator for M. This improves the guaranteed
visibility strictly when $`q<1`$. The diamond distance is at most
$`q(1-c)`$ by convexity. Thus equality in 2, 3 or 4 requires
$`q=1`$.

In this case if $`T\circ D_v\in P`$ for $`v>c`$, mix T with
the antipodal measure-and-prepare map, replacing each refined
$`pI+x\cdot\sigma`$ by $`pI-x\cdot\sigma`$. Using weight
$`(1+v)/2`$ on T gives the simulator just assumed. Its diamond
distance from T is at most $`1-v`$. The antipodal map with its
Bloch vectors shrunk by c already belongs to P by the
[qubit POVM bound](sharp-bounds.md#expanding-balls).
Using that noise instead gives visibility $`(v+c)/(1+c)`$.
All three guarantees improve. This proves that each of 2, 3 and
4 implies 1. No spin reversal on a transmitted qubit is used.

Conversely 5 implies all four equalities by testing the decoded
tetrahedral effect on half a maximally entangled pair as in
[the witness](shared-choice.md#the-exact-threshold).
For an identity measurement the label is fixed conditional on the
initial randomness. Its binary readout after an arbitrary channel
induces a binary POVM, diagonalizable on the input. For a split
measurement the two conditional quantum outputs are prepared
states. Thus every simulated instrument still gives a projectively
simulable POVM after decoding. For arbitrary noise the decoded
success probability is nonnegative. For simulable noise it is at
least $`(1-c)/2`$. It remains to prove 1 implies 5.

## A supporting score with strict slope

For each positive label a restrict the output to
$`K_a=\mathop{\mathrm{supp}}\nolimits T_a(I)`$. This contains the output
support for every input by positivity. Delete null labels. It
suffices to use the compact convex hull of projective simulations
with these output spaces. The four-dimensional real vector space
of Hermitian input matrices has basis $`I,\sigma_1,\sigma_2,\sigma_3`$.
Write a Hermiticity-preserving instrument candidate as

```math
 L_a(X)=A_a\mathop{\mathrm{tr}}\nolimits X+\sum_{k=1}^3
                    B_{ak}\mathop{\mathrm{tr}}\nolimits(\sigma_k X).
```

Use the affine space with each coefficient supported on $`K_a`$,
$`\sum_a\mathop{\mathrm{tr}}\nolimits A_a=1`$ and
$`\sum_a\mathop{\mathrm{tr}}\nolimits B_{ak}=0`$.
At $`T\circ D_0`$ every $`A_a`$ is strictly positive on its
support and each $`B_{ak}=0`$. In a neighborhood all
$`A_a\pm3 B_{ak}`$ are positive. Choose a Pauli axis uniformly,
measure, and on its sign use those subnormalized states indexed
by a. The traces specify classical probabilities and the
normalized states can be prepared using the sign and randomness
sampled before the PVM. This realizes exactly L. Thus the point
at parameter zero is interior in the stated affine space.

By 1 the point $`T\circ D_c`$ is on the boundary. Take a
nonconstant supporting score F, maximum H, with
$`F(T\circ D_c)=H>F(T\circ D_0)`$. Such a score follows, for
example, by separating successive points on the segment above c
from the compact convex set and taking a limit of unit normals
within the affine space. Extend the score linearly to maps, using
the total trace normalization to absorb any constant term.
Here a deterministic channel into any one $`K_a`$ is still an
allowed generator.

## Why only four rays occur

For a label a and unit output vector u in $`K_a`$ write $`i=(a,u)`$.
The score for measuring an effect $`p(I+m\cdot\sigma)`$ and
preparing u at that label is

```math
 p f_i(m),\qquad f_i(m)=H-r_i+g_i\cdot m .
```

The deterministic preparation gives $`r_i\ge0`$. Assigning two
complementary projectors to any two choices gives
$`\lVert g_i-g_j\rVert\le r_i+r_j`$. We may use the same label
twice. Refine the two-label pieces into finitely many terms
with unit u and unit m, writing their weights within a piece
as $`p_i`$, counted with multiplicities. Thus
$`\sum_i p_i=1`$, $`\sum_i p_i m_i=0`$. All positive-weight
pieces saturate H at c.

There is no choice with $`r_i=0`$. If one existed, take z to
be its $`g_i`$. Then $`\lVert g_j-z\rVert\le r_j`$ everywhere.
At c each two-label piece scores at most
$`H-(1-c)\sum p_j r_j`$. Saturation forces all its terms to
have $`r_j=0`$, giving H also at zero. Each deterministic
component saturating at c already scores H at zero, since its
compositions at zero and one are both allowed. That would
contradict strict slope. Conversely any deterministic component
in T would saturate at zero, giving a convex combination of
constant preparations of score H, which requires a zero radius.
Hence $`q=1`$.

Apply [the ball calculation](sharp-bounds.md#expanding-balls)
to the finite list of output choices used in the refinement.
For the minimal expansion factor $`\lambda`$ there is a point z
with $`\lVert g_i-z\rVert\le\lambda r_i`$ and
$`\lambda\le1/c`$. For context, the expansion constant is
[Grünbaum's Theorem 3](https://faculty.washington.edu/moishe/branko/BG13.Covering.intersection.Minkow.pdf).
Equality of the scores at c forces $`\lambda=1/c`$ and
$`g_i=z+r_i m_i/c`$ for **every** term, since all their
weights and radii are positive.

In the ball proof the inequalities

```math
 \lambda^2\sum_i\alpha_i r_i^2
 \le \sum_i\alpha_i r_i^2 +(\sum_i\alpha_i r_i)^2
          -2\sum_i\alpha_i^2r_i^2
 \le \tfrac32\sum_i\alpha_i r_i^2
```

use a convex combination of at most four active centers.
Equality requires four positive weights, equal radii r, equal
weights and every pair distance $`2r`$. The four directions
are the vertices $`n_j`$ of a regular tetrahedron. An additional
used term with $`s=r_i/r`$ has

```math
             m_i\cdot n_j\ \ge\ (s+1/s-4)/6\ \ge\ -1/3
                 \qquad\text{for every vertex }j.
```

Indeed square the pairwise distance bound above. These four
inequalities put $`m_i`$ in the tetrahedron, with barycentric
coordinates $`(1+3m_i\cdot n_j)/4`$. A unit vector in that
convex hull is a vertex. Comparing to another vertex forces
$`s=1`$. Zero vector sum now gives total weight $`1/4`$
on each vertex in each normalized piece. In particular this
tetrahedron is common to the whole decomposition.

## A label must keep different rays distinguishable

Center the score by subtracting a linear function of the input
effect. On $`p(I+m\cdot\sigma)`$ subtract $`p(H+z\cdot m)`$.
For any complete instrument the effects sum to I, so the total
subtraction is H. Hence the centered score is nonpositive
on **projective simulations** with the stated output supports.
It is zero at $`T\circ D_c`$ and strictly positive at T itself
by the strict slope above.
For a fixed label a represent the centered output score by a
Hermitian matrix $`G_a(m)`$ affine in m. For any output vector
u used at vertex i of this label,

```math
 \langle u|G_a(m)|u\rangle=r(n_i\cdot m/c-1).
```

Let $`d_{ij}=(n_i-n_j)/(2c)`$. At $`m=d_{ij}`$, assigning
the two projectors to this choice and any used choice at j
earns zero on both sides. Holding the other side fixed and
varying the first output state shows $`G_a(d_{ij})\le0`$.
Thus $`G_a(d_{ij})u=0`$. For fixed i these three directions
are affinely independent in their plane $`n_i\cdot m=c`$,
so $`G_a(m)u=0`$ on that whole plane.

Suppose w is used at the same label at a different vertex k.
Then $`\langle w|G_a(m)|u\rangle=0`$ on each of two different
planes, using Hermiticity on the second. An affine function
vanishing there vanishes identically. We now use a freedom of
the simulator not captured by preparations alone.

Use unnormalized Choi matrices J on output times input and let
the centered functional for this label be $`\mathop{\mathrm{tr}}\nolimits(B J)`$.
In particular contracting B against $`I+m\cdot\sigma^T`$ in
the input recovers $`G_a(m)`$, where the transpose is taken
on the Pauli matrices. The preceding identity gives the zero
input matrix $`\langle w|B|u\rangle=0`$. On all channels into $`K_a`$ with
$`\mathop{\mathrm{tr}}\nolimits_{\rm out}J=I`$ the maximum score is zero,
attained by the two preparations u,w on the complementary rays
along $`d_{ik}`$. There is a Hermitian input matrix Z with

```math
       I_{K_a}\otimes Z-B\ \ge0,\qquad \mathop{\mathrm{tr}}\nolimits Z=0 .
```

Indeed maximize the functional over positive J of marginal Q.
The resulting finite function of Q is concave and homogeneous
on the positive cone. A supporting affine majorant at the
interior point $`Q=I`$ has zero intercept by homogeneity and
extends to the boundary by concavity. Applying it to every
rank-one J gives the displayed inequality.

The positive difference annihilates the support of the attaining
Choi matrix. This includes $`u\otimes\overline{d_+}`$ and
$`w\otimes\overline{d_-}`$, with $`d_\pm`$ the two input
eigenvectors of $`d_{ik}\cdot\sigma`$. Taking the output
matrix elements with w and u respectively gives

```math
 \langle w|u\rangle Z\overline{d_+}=0,\qquad
 \langle u|w\rangle Z\overline{d_-}=0 .
```

If the overlap were nonzero then $`Z=0`$, forcing $`B\le0`$,
contrary to the strictly positive centered score at $`m=n_i`$.
Thus distinct vertices within a label have orthogonal output
supports. This step uses the identity PVM followed by a general
channel.

Finally, three vertices at a single label are impossible. For
the omitted vertex l take the three unit directions

```math
       m_i=(n_i+n_l/3)/\sqrt{8/9}\qquad(i\ne l).
```

They sum to zero. The effects $`(I+m_i\cdot\sigma)/3`$
followed by preparation of the respective outputs define one
trace-preserving channel with that fixed label. Its centered
score is $`r(\sqrt{8/9}/c-1)>0`$, a contradiction. This
three-outcome measurement is internal to the arbitrary channel.
It does not decide the classical label.

Each positive label therefore needs at most two orthogonal
subspaces. A binary projective readout, with unused space
assigned arbitrarily, decodes the tetrahedron. In fact each
two-label piece uses two vertices per label because its
tetrahedron uses all four. With just two labels and a qubit
output the subspaces are rays and the two vertex sets are
complementary. This proves the assertion.

The [numerical checks](../checks/instruments/flags.py) cover
the tetrahedral directions, the three-vertex construction and
the two noise thresholds. The separation argument here is
analytic. It applies to instruments passing the rank test.
The [noiseless four-label example](white-noise.md) is outside
that set.
