# Two surviving excitations distinguish the operation classes

[Research home](../README.md) · [Amplitude damping](README.md) · [Damping rates and assisted operations](../contents.md#damping-rates-and-assisted-operations) · [Checks](../checks/README.md)

Take a $`(3,2,1)`$ block and a $`(4,3,1)`$ block, independently
prepared and counted as in [the sector construction](sector.md).
They need not succeed in the same trial. On this conditional
input a separable operation can give **one perfect Bell pair**.
Even allowing arbitrary local changes of basis, local ancillas,
two-way messages and unbounded finite depth, the overlap attainable
by LOCC with that pair is at most

```math
                         1-\frac{1}{220500}.
```

Continuity gives the same inequality for limits of such protocols. It is
a deliberately conservative upper bound on a single target.
This is a mixed-state example in the tradition of
[Chitambar and Duan](https://arxiv.org/abs/0811.3739).
Here the state comes from the very same survival measurement.
The [contribution record](../PROVENANCE.md#results-on-amplitude-damping)
describes two internal derivations of the error floor. The
[short check](../checks/finite.py) constructs the product
operators and tests every input column.

## The Bell pair under SEP

Complement Alice's string so that in each block each lab holds a
single position and the two must differ. At $`n`$ sites all $`n(n-1)`$
ordered pairs are equally weighted. Conditional on the unordered
pair, the two assignments are coherent with equal positive
amplitudes. Distinct unordered pairs have orthogonal environmental
records. The unconditional state on the labs is their mixture.
Each party's dimension for our paired example is $`d=12`$, and
there are $`Z=72`$ compatible basis pairs out of 144.

Use a code of two survivor words outside fixed losses as in
[the product projector construction](sector.md#a-separable-protocol-with-less-than-one-ebit-of-loss).
Choose the coordinates where they differ to have distribution

```math
 \Pr(\{1\})=1/2,\qquad
 \Pr(\{2\})=1/3,\qquad
 \Pr(\{1,2\})=1/6.
```

Each coordinate has two free positions. For example take the
first word to use both first positions and switch on the indicated
coordinates for the second. Use every independent site permutation
with the prescribed projector scale $`\sqrt{Z\lambda/(2|G|)}`$.
There are two compatible and two crossed pairs per code.
The crossed pairs violate precisely the chosen coordinates.
The three sets of incompatible pairs have sizes $`36,24,12`$, so the above weights make
the effect sum one on **every** pair. The output is exactly a
Bell pair on each leaf. For a direct construction, write an Alice
basis index as $`ia`$ with $`i`$ in the first block and $`a`$ in the
second. Use these 108 leaves, mapping the two listed local inputs
in order to zero and one, with zero on all other inputs. Multiply
the product Kraus operator by the square root of the weight.

| Indices | Alice | Bob | Weight |
| --- | --- | --- | ---: |
| $`i< j`$, ordered $`a\ne b`$ | $`ia,ja`$ | $`jb,ib`$ | $`1/2`$ |
| $`a< b`$, ordered $`i\ne j`$ | $`ia,ib`$ | $`jb,ja`$ | $`1/3`$ |
| Unordered cells $`x,y`$ differing in both coordinates, fixed order | $`x,y`$ | $`y,x`$ | $`1/6`$ |

On a compatible pair there is one hit of each kind. Inputs
agreeing only on the first axis have two hits of the first kind,
inputs agreeing only on the second have three of the second,
and identical cells have six of the last. Each nonzero physical
output has the same two surviving amplitudes and one loss record.

The labs have no advance knowledge of a loss label or of a successful code choice.

## A quantitative obstruction to local execution

The proof covers any finite product of $`T(n_i,n_i-q_i,q_i)`$
with $`0< 2q_i< n_i`$. Complement Alice so that both local bases are
tuples of $`q_i`$-subsets, and compatibility is disjointness.
Write

```math
 d=\prod_i\binom{n_i}{q_i},\qquad
 \gamma=\prod_i\frac{\binom{n_i-q_i}{q_i}}{\binom{n_i}{q_i}},
 \qquad K=1/\gamma .
```

Assume $`K`$ is integral. Then $`K< d`$. Let $`\rho`$ be the physical
state. We prove the following upper bound on unconditional overlap
with the target $`\Phi_K`$ under LOCC.

```math
              1-\frac{12}{1225(2\gamma+\gamma^2)d^3}. \quad\text{(1)}
```

It applies in particular to every fixed tensor power of the small
pair with target rank $`2^m`$ on $`m`$ copies. The gap depends on $`m`$.
It gives no strict separation of asymptotic rates.

Let $`J`$ be the zero-one disjointness matrix and $`J_0=J-\gamma \mathbf 1\mathbf 1^\top`$. The kernel of $`J_0`$ consists of
constants, and its other singular values are at least one.
Indeed, in one factor the matrix takes the indicator that a
$`q`$-subset contains $`C`$, $`|C|=j\le q`$, to
$`\binom{n-q-j}{q-j}`$ times the indicator of avoiding $`C`$.
By inclusion-exclusion, on the degree-$`j`$ quotient of the spans
of containment indicators it acts by
$`(-1)^j\binom{n-q-j}{q-j}`$. These are nonzero integers, and
the indicators through degree $`q`$ span the space. The matrix is
symmetric. Taking tensor products and subtracting the action on
the constants proves the claim.

Let $`u`$ have entries of modulus $`1/\sqrt d`$ given by multiplying
independent uniform site phases on each subset in its tuple.
The same phases are used in both labs. Let $`z=u\otimes u`$ and
split $`z=z_0+z_1`$ by compatibility and its complement. Averaging
by site multiplicity gives

```math
 \sigma=\mathrm{𝔼} zz^\dagger=\gamma\rho+\Delta,\qquad
 \mathrm{𝔼} z_0 z_0^\dagger=\gamma\rho,\qquad
 \mathrm{𝔼} z_1 z_1^\dagger=\Delta.
```

There are no cross terms after averaging. A repeated site has
multiplicity two, whereas all compatible pairs have only zeros
and ones. The phase change relative to [the sector proof](sector.md)
comes from complementing Alice and reversing all phases.

At a transcript prefix let $`G=A\otimes B`$ be its accumulated effect
on the original input spaces. Refine the local operations to individual
Kraus outcomes, including any final discards. Let $`H`$ be the effect
for reaching this prefix and passing the target projection after
all its continuations. Thus $`0\le H\le G`$, and $`W=\gamma G-H`$
is nonnegative on every product vector. Indeed, a product input
has separable output on this event before the test. Normalize
$`A,B`$ to trace $`d`$, scaling $`G,H`$ together, and give the prefix
weight equal to the original $`\mathop{\mathrm{Tr}}\nolimits G/d^2`$.
Omit zero effects. Define

```math
 g_1=\mathop{\mathrm{Tr}}\nolimits\rho(G-H),\qquad
 g_2=\gamma^{-1}\mathop{\mathrm{Tr}}\nolimits\Delta H,\qquad
 g_3=\gamma^{-1}\mathop{\mathrm{Tr}}\nolimits\sigma W,\qquad
 g=g_1+g_2+g_3.
```

All three terms are nonnegative. Across any complete cut of
the protocol tree the weights sum to one and the weighted mean
of $`g`$ equals $`2(1-F)`$, where $`F`$ is the final overlap. This
follows by summing the effects before normalization and using
$`\sigma=\gamma\rho+\Delta`$. No expression conditions on passing
the test.

### At the first substantial local measurement

Cut at the first time either normalized local effect has Frobenius
distance at least $`a=2/5`$ from $`I`$. Every nonzero path crosses
since the local terminal ranks are at most $`K< d`$ after refinement.
At the crossing only one party has changed its effect. By symmetry
write $`\|B-I\|_F=t\ge a`$ and $`\|A-I\|_F\le a`$. Then
$`A\ge(1-a)I`$ and $`L=\|G\|_\infty\le(1+a)(1+t)`$.
Let $`P_u=I\otimes\langle u|`$ and
$`V=P_u G(z_0-\gamma z)`$. The following two estimates compare
the same vector and give

```math
 \begin{aligned}
 \mathrm{𝔼}\|V\|^2
 &\le L(2\gamma+\gamma^2)g,\\
 \mathrm{𝔼}\|V\|^2
 &\ge (1-a)^2\frac{2t^2}{3d^3}.
 \end{aligned} \quad\text{(2)}
```

For the first, expand
$`V=P_u[(G-H)z_0-Hz_1-Wz]`$.
The first two summands have mean square norms at most
$`L\gamma g_1,L\gamma g_2`$ since $`0\le H,G-H\le G`$.
For the last one the compression $`P_u W P_u^\dagger`$ lies
between zero and $`\gamma L I`$ by the product-vector inequality.
Applied to $`u`$ this gives mean square at most
$`\gamma^2 L g_3`$. Use the triangle inequality in mean square
and Cauchy–Schwarz.

For the second estimate use the coefficient matrix of $`z_0-\gamma z`$
in the two local bases to obtain

```math
 V=A\,\mathop{\mathrm{diag}}\nolimits(u) J_0\,\mathop{\mathrm{diag}}\nolimits(u) B^\top\bar u .
```

The two diagonal matrices each scale norms by $`1/\sqrt d`$.
The null direction discarded by $`J_0`$ corresponds to $`\bar u`$
before the right diagonal. Therefore

```math
 \|V\|^2\ge\frac{(1-a)^2}{d^2}
   \left(\langle u|B^2|u\rangle-\langle u|B|u\rangle^2\right).
```

The variance is unchanged on replacing $`B`$ by $`D=B-I`$.
The first term with $`D`$ averages to $`t^2/d`$. In
$`\langle u|D|u\rangle`$ the zero frequency vanishes by trace zero.
A nonzero frequency fixes a removed and an added site in at
least one coordinate. Its multiplicity among ordered index pairs
is at most
$`d\,q_i(n_i-q_i)/(n_i(n_i-1))\le d/3`$.
Group equal frequencies, use Cauchy–Schwarz in each group and
orthogonality across groups. The mean square is at most $`t^2/(3d)`$,
proving (2).

Finally $`t^2/(1+t)`$ increases in $`t\ge0`$. Use (2) at each prefix,
average over the cut and divide by two. The factor
$`(a(1-a)/(1+a))^2=36/1225`$ gives (1). The proof uses finite
local spaces with arbitrary dimensions and finite-round trees
with finite or countable refined outcomes. It extends to limits
on the fixed input and target. It does not assume a bound on the
number of rounds uniform over protocols.

## What the example costs

With $`B`$ blocks of each kind, use $`7B`$ channel calls.
At every fixed interior $`v`$, the numbers of one-survivor outcomes
per $`B`$ converge to $`2v(1-v)`$ and $`3v(1-v)^2`$.
The smaller count sets the number of pairs. If discarding everything
else, the SEP contribution per call is
$`\min(2v(1-v),3v(1-v)^2)/7`$. Its slope is $`2/7`$.
This is a witness for the cost of a coordination assumption, not a
competitive transmission code. The LOCC inequality compares the
fixed conditional conversion. It does not upper bound other
ways of using the inputs, other counts or joint distillation at
a slightly smaller target rate.
