# Check of the limiting argument and a second effective route

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md)

This route uses a limit of the same local perturbations. We need
strong approximation on two specified vectors. A unitary matching
arbitrary inputs would be a much stronger statement. The argument
below handles the adjoint and makes the route effective **without
computing an infinite-dimensional polar factor**. Existence in the limit guarantees a successful finite
search. A computable bound on its matrix elements controls all
subsequent block sizes. The [finite construction](finite.md) avoids
this search and has a separate explicit schedule.

## Both vectors, including the repeated block

Work after the same physical alignment as in (2). Put $`s=\sqrt{D_0}`$
and $`D_i(t)=D_0+tG_i`$ with $`t=N^{-1/2}`$, the affine case of every
query used here. Set $`s_i(t)=\sqrt{D_i(t)}`$ and solve
$`s z_i+z_i s=G_i`$. Each $`z_i`$ is Hermitian and
$`\mathop{\mathrm{tr}}\nolimits s z_i=0`$. Use row and column coefficient matrices

```math
 \begin{gathered}
 S_N^{\rm row}=\sum_i\sqrt{p_i}|0\rangle\langle i|\otimes s_i(t)^{\otimes N},
  \\
 T_N^{\rm col}=(S_N^{\rm row})^\dagger .
 \end{gathered}
```

Both labels have a spare zero. The left marginal of the row is the
aligned mixture with label zero, the column gives the required
coherent target. A right unitary on the latter only selects a
purification.

Use the complex matrix space $`\mathrm{ℋ}=s^\perp`$ in Hilbert–Schmidt
inner product. For $`z\in\mathrm{ℋ}`$ let
$`e_N(z)=((s+t z)/\sqrt{1+t^2\|z\|_2^2})^{\otimes N}`$ as a vector.
For $`v,w\in\mathrm{ℋ}`$ its Gram tends to
$`\exp(\langle v,w\rangle-\|v\|_2^2/2-\|w\|_2^2/2)`$.
In a real Hermitian basis on the equal-eigenvalue blocks and paired
matrix units elsewhere, realize the limiting vectors on
$`L^2(\mathrm{ℝ}^{r^2-1})`$ as

```math
 \begin{gathered}
 e(z)(x)=\pi^{-(r^2-1)/4}\\
 {}\times\exp\big(-|x|^2/2+\sqrt2\,z\cdot x\\
 {}-z\cdot z/2-\|z\|_2^2/2\big).
 \end{gathered}
```

Dots are bilinear. Integrating gives that Gram and taking purely
imaginary $`z`$ shows totality by Fourier uniqueness. A centered
Hermitian one-site generator $`H`$ on the vector space, with
$`\langle s,Hs\rangle=0`$, yields the limit displacement
$`v=iHs`$ under $`(e^{itH})^{\otimes N}`$. The phase is
$`e^{-i\mathop{\mathrm{Im}}\nolimits\langle v,z\rangle}`$ on $`e(z)`$.
Indeed the scalar along $`s`$ in the rotated one-site vector is
$`1-t^2[(\|z\|_2^2+\|v\|_2^2)/2+\langle v,z\rangle]+O(t^3)`$
and the first-order orthogonal term is $`t(z+v)`$. Taking overlap
with the normalized comparison at $`z+v`$ cancels the real term at
order two and raises the imaginary term to the stated phase.
This agrees with

```math
 \begin{gathered}
 W(q+ip)f(x) \\
 =\exp(i\sqrt2 p\cdot x-i p\cdot q)f(x-\sqrt2 q).
 \end{gathered}
```

Products of a fixed number of these unitaries and finite controls
therefore have the same limiting matrix elements on the two
vectors, **also between different circuits**.

The two sides generate displacements $`iAs`$ and $`isB`$, for Hermitian
$`A,B`$ centered against $`s^2`$. Physical action on the column index
uses $`B^{\mathrm{𝖳}}`$. The adjoint on the coefficient space induces
the antiunitary $`J e(z)=e(z^\dagger)`$, with exchange and conjugation
on the labels. The limiting column equals $`J`$ applied to the row.

* For each equal block of size $`m_j`$ take **all** its Hermitian
  coordinates, then remove one real direction $`s`$ globally.
  This gives $`\sum m_j^2-1`$ real coordinates. On these coordinates
  either side gives every imaginary displacement. Indeed a commuting
  Hermitian direction $`X\perp s`$ gives $`A=Xs^{-1}`$ with the required
  centering. Thus both actions are multiplication by all characters,
  generating the same multiplication algebra. Here $`J`$ is ordinary
  complex conjugation at the **same point**.
* For each pair $`s_a>s_b`$ the coordinates $`(ab,ba)`$ of the two
  actions together are
  $`(c z-d'\bar w,c w-d'\bar z)`$ with
  $`(c,d')=(s_a,s_b)/\sqrt{s_a^2-s_b^2}`$. Here
  $`z=iB_{ab}\sqrt{s_a^2-s_b^2}`$ and
  $`w=i\overline{A_{ab}}\sqrt{s_a^2-s_b^2}`$.
  The real position transformation has matrix
  $`\left(\begin{smallmatrix}c&-d'\\-d'&c\end{smallmatrix}\right)`$
  of determinant one. The momentum transformation is its inverse
  transpose. Substitution in the displayed Weyl operators implements
  this change by a real change of variables on functions. It commutes
  with conjugation and coordinate swap, which realize $`J`$ on this
  pair. Undoing it gives a full oscillator on each side. No physical
  gate performs that coordinate change.

On the [matched qutrit](originals.md) this gives four shared
coordinates and two oscillator pairs, accounting for all eight
complex directions. Dropping the traceless directions inside the tie
would discard part of $`G_1`$ and $`G_3`$. In the all-equal case only
the multiplication coordinates and labels remain. For $`r=1`$ use
a scalar space.

## Why the two actions are available

Translations and modulations on each oscillator factor have scalar
commutant. An operator commuting with the modulations is multiplication,
and invariance under translations makes the multiplier constant.
By the double commutant theorem these generate the full bounded
operator algebra. Including the label matrices and the common
multipliers generates all essentially bounded measurable fields
on that side. For example, truncate on increasing finite basis
projections and approximate each measurable entry strongly by
simple functions. Use corresponding real bases on the two sides.
A vector now has a square-integrable field of Hilbert–Schmidt
coefficient matrices $`X(x)`$, and $`J`$ sends it to $`X(x)^\dagger`$.
There is no transport of the shared coordinate.

For the limiting row write $`X=U|X|`$ fiberwise. Measurability follows
from the strong limit of $`X(|X|+\alpha I)^{-1}`$ as $`\alpha\downarrow0`$.
Act by $`U^\dagger`$ on the left of the row. Act by $`U^{\mathrm{𝖳}}`$
on the right register of the column, giving right **multiplication**
by $`U`$. Both give $`|X|`$. The respective contractions preserve norm
on those vectors, including singular fibers. For a contraction $`D`$
the block unitary

```math
 \begin{pmatrix}D&\sqrt{I-DD^\dagger}\\
                 \sqrt{I-D^\dagger D}&-D^\dagger\end{pmatrix}
```

keeps the added bit at zero on the relevant vector, by norm
preservation. Thus ordinary strong approximation on each of the two
specified vectors suffices. The right operation lives only in the
comparison.

Each such unitary is the exponential of a bounded self-adjoint
operator times $`i`$ by Borel spectral calculus. By
[Kaplansky density](https://math.berkeley.edu/~vfr/MATH20909/VonNeumann2009.pdf#page=32)
approximate its generator strongly with uniformly bounded self-adjoint
elements of the generated unital $`C^*`$-algebra. On bounded sets
polynomial approximation gives strong convergence of the exponentials.
Approximate each generator there in norm by finite Hermitian sums
of Weyl operators with finite matrix coefficients. Products of Weyl
operators reduce to a single one times a phase. Finite matrix
coefficients are linear combinations of unitaries (split into real
and imaginary Hermitian parts, rescale and use a unitary and its
adjoint). Taking Hermitian parts and the bounded Lie product formula
reduces to implementing exponentials of $`(V+V^\dagger)/2`$ with
$`V`$ a finite gate times a displacement.

Conjugating a spare Pauli $`X`$ by controlled $`V`$ gives the Hermitian
off-diagonal matrix with entries $`V,V^\dagger`$. Average with the
construction for $`V^\dagger`$ by a second Lie product approximation.
The average is $`X\otimes(V+V^\dagger)/2`$. Initialize in the positive
$`X`$ eigenstate and include the returned bit in the norm comparison.
For any strict error target there are thus finite controlled circuits,
chosen before $`N`$, achieving it. None of these arguments gives a
useful dimension estimate by itself.

## Make the limit a terminating search

Here is an extra step beyond the qualitative argument. It applies
when the finite coefficients and supports are given effectively,
as in [the conversion](conversion.md). No effective version of
Kaplansky density is required.

First remove the tangent approximation error. With $`d,a`$ from (1),
put $`\Delta=s_i(t)-s`$. Then
$`\|\Delta\|_2\le ta/(2\sqrt d)`$ and
$`s(\Delta-tz_i)+(\Delta-tz_i)s=-\Delta^2`$. Each normalized tangent
therefore differs from $`s_i(t)`$ by at most $`B t^2`$ in Hilbert–Schmidt
norm for

```math
 B=\frac{a^2}{8d^{3/2}}+\frac12\max_i\|z_i\|_2^2 .
```

The one-site inner product is real by Hermiticity. Since
$`1-c^N\le N(1-c)`$ for $`-1\le c\le1`$, the vector error on either
labelled power is at most $`B/\sqrt N`$, with no factor for the
number of labels by orthogonality.

For any pair of finite circuit paths the one-site cross amplitude is

```math
 F(t)=
 \frac{(\langle s|+t\langle z_i|)
       \prod_\nu e^{it H_\nu}(|s\rangle+t|z_j\rangle)}
 {\sqrt{1+t^2\|z_i\|_2^2}\sqrt{1+t^2\|z_j\|_2^2}} .
```

Include adjoints with reversed order and negative generators. Use
the analytic expression above, keeping $`t`$ unconjugated in the bra
for complex continuation. $`F(0)=1`$, $`F'(0)=0`$ by centering.
The coefficient $`b_2=[t^2]F(t)`$ is finite matrix arithmetic
and $`\mathop{\mathrm{Re}}\nolimits b_2\le0`$ since $`|F(t)|\le1`$ for real $`t`$.

Take $`l>0`$ no larger than
$`1/[2(1+\|z_i\|_2+\|z_j\|_2+\sum_\nu\|H_\nu\|)]`$.
On the disk of radius $`l`$ the numerator norm is at most
$`(3/2)^2 e^{1/2}`$ and the modulus of the denominator at least
$`3/4`$. Use the bound 6. Cauchy's inequalities give
$`|b_2|\le6/l^2`$ and for $`t\le l/2`$ positive the higher-order
tail is at most $`12t^3/l^3`$. The exponential $`e^{b_2t^2}`$ has
tail after the linear term in $`b_2t^2`$ at most
$`|b_2|^2 t^4/2`$ by the integral remainder in the left half-plane.
Telescoping the $`N`$th powers of the two contractions now gives

```math
 \begin{gathered}
 |F(1/\sqrt N)^N-e^{b_2}|
 \\
 \le (12/l^3+18/l^4)/\sqrt N, \\
 N\ge4/l^2 .
 \end{gathered} \quad\text{(19)}
```

Enumerate pairs of finite controlled circuits with common finite
workspace conventions. Choose dense computable label gates,
and Hermitian rational site generators minus their exact means
against $`s^2`$. Include finite ancillas and bypasses. Matrix
coefficients of fixed circuits are continuous in these choices,
by the explicit limiting Gram and phases. Compute the cross
overlap by summing $`e^{b_2}`$ times its finite path coefficients.
Dovetail interval refinements. Accept only when the **strict**
upper bound on the limiting squared distance
$`2-2\mathop{\mathrm{Re}}\nolimits\langle L S,R T\rangle`$ is below
$`(\delta/16)^2`$. Density above guarantees a pair strictly inside.
A candidate exactly on the boundary cannot stall dovetailing.

Take the minimum $`l`$ on those paths and an upper bound $`A_*`$ on
the sum of absolute scalar path coefficients including the initial
label amplitudes. Require $`2A_*(12/l^3+18/l^4)/\sqrt N\le (\delta/16)^2`$, $`N\ge4/l^2`$ and $`2B/\sqrt N\le\delta/8`$.
The physical vector distance is then less than $`\delta/4`$ before
distributed synthesis. On the left only, count every controlled
product, plus both alignments. Use (12)–(14) with that count
and $`\kappa`$ at least the largest generator norm, one and $`4b`$
from alignment. This adds at most $`\delta/16`$ vector error and
respects the same ebit fraction. Full trace error is less than
$`\delta`$ after discarding the right and work, with slack for local
gates. Only the fixed pair of circuits found by the search is
lifted, uniformly for all sufficiently large $`N`$.

This second algorithm needs computable input entries. Its termination
uses the qualitative field argument. Conversely the direct clock
proof does not rely on this density or enumeration. Both use physical
alignment, the distributed product implementation and the routing
and rate deductions. A common mistake in those steps could invalidate
both.
