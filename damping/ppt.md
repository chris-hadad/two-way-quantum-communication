# The same first bit permits a larger PPT rate

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

Take the [same uniform preparation and public bit](tight.md).
Allow operations that remain completely positive on conjugating
by partial transpose on Bob's side, called PPT operations.
After the bit the exact asymptotic rate and strong converse
threshold under these operations are

```math
\begin{aligned}
 C_{\mathrm{bit}}
 &=\frac{4\log_2 8+4\log_2(25/4)+\log_2 7}{9}\\
 &=2.82030885346\ldots\quad\text{ebits per pair}.
\end{aligned}
 \quad\text{(1)}
```

This is **above** the $`16\log_2(3)/9`$ target, while even
[complete diagonal product filtering and reverse hashing](tight.md)
is strictly below it. This distinction is asymptotic. It is
between two specified operation classes on the same measured
input. It does not separate unrestricted SEP or LOCC from PPT.
In particular the optimizing operation below has no demonstrated
implementation using local operations and messages. The
[original sector result](sector.md) already permits a larger
PPT rate without the first bit.

## Finite statement

Use overlap with the rank-$`K`$ maximally entangled state and count
every failure. Let $`R`$ be the following auxiliary random variable.

| Part of the input | Probability | $`R`$ |
| --- | ---: | ---: |
| Four hits | $`4/9`$ | 8 |
| Five hits with mixed losses $`M`$ | $`4/9`$ | $`25/4`$ |
| Five hits with same-half losses $`D`$ | $`1/9`$ | 7 |

The last two labels are **not** announced. For $`n`$ independent
pairs let $`Z_n=\prod_{i=1}^n R_i`$ for independent copies of the
displayed law. The maximum PPT overlap satisfies

```math
\mathrm{𝔼}\min(1,Z_n/K)\le F_n(K)
 \le\inf_{0\le s\le1} K^{-s}(\mathrm{𝔼} R^s)^n .             \quad\text{(2)}
```

Thus the upper bound is attained for $`K\le (25/4)^n`$ and
$`K\ge8^n`$. For $`n^{-1}\log_2 K\to r`$ the exact exponential
decay rate is

```math
\lim_n -\frac1n\log_2 F_n(K)=
       \max_{0\le s\le1}\{s r-\log_2\mathrm{𝔼} R^s\}.            \quad\text{(3)}
```

The mean of $`\log_2 R`$ is (1). The proof uses the one-shot
[PPT overlap test of Rains, Theorem 3.1](https://arxiv.org/pdf/quant-ph/0008047)
and a pair of positive operators, one supported in part on
impossible inputs. The latter feature enables cancellation after
transposition. See also [Lami, v2, Theorem 1 and the absolute-value
variant](https://arxiv.org/pdf/2610.12454v2) for general measurement
formulas for asymptotic PPT distillation.

## The two hidden parts

Use [the actual Kraus states](tight.md#public-flags-and-hidden-losses).
The two bit values differ only by a relabeling. The four-hit and
five-hit outcomes are locally distinguishable by Alice without
disturbance. For four hits use the exact rank-eight protocol.
The uniform product of the two local vectors with opposite site
phases, averaged over the phases, gives a separable state dominating
the four-hit state divided by eight. In fact there are 32 cells
per occupied grid and four physical choices. Only equal differences
of the indicator strings retain coherence. This is the
[phase comparison](sector.md#the-original-histories-and-the-upper-test)
on the restricted alphabets.

For five hits let $`L=1152`$. Label an arbitrary local pair $`(S,y)`$
by the six profiles of [the code calculation](tight.md#a-code-on-the-actual-alternatives).
The four-by-four quadrant containing the majority rectangle is
the $`M`$ side of that grid, the other is the $`D`$ side. The subscript
counts the coordinates of $`y`$ belonging to $`S`$. Only subscript
two is physical. In the full space of $`32L`$ basis pairs define
the difference and sum strings

```math
\delta=\mathbf{1}_S-\mathbf{1}_y,\qquad
       \xi=\mathbf{1}_S+\mathbf{1}_y .
```

Use indicator vectors of both axes, concatenated, with ordinary
integer addition. Equal differences label blocks of the matrices
below. Under partial transpose $`\Gamma`$ their entries move
within blocks of equal sums. Indeed the two Bob indices interchange.

The state is $`(4/5)\rho_M+(1/5)\rho_D`$, where each $`\rho_u`$ is
the normalized sum of $`|w_e\rangle\langle w_e|`$ over its losses.
The normalizing traces are $`4L,L`$, respectively. It is important
to work on the joint alphabet, including the impossible pairs.
A proof using $`M,D`$ as available measurement results would give
a different task.

## Two positive tests for the lower estimate

Define $`T_M,T_D`$ block by block. All entries not specified are zero.
Distance counts how many of the two survivor sites differ.
Write $`J_d`$ for the matrix of ones of order $`d`$.

1. On a physical $`M`$ loss the alternatives form two three-by-three
   squares. $`T_M`$ has entries $`1,1/2,1/4`$ at distances $`0,1,2`$
   within each square and $`1/4`$ between squares.
2. On a physical $`D`$ loss the alternatives form a four-by-four
   square. $`T_D`$ has entries $`1,5/8,1/4`$ at distances $`0,1,2`$.
3. On each **impossible** $`D_1`$ difference block, use $`3/8`$
   on the diagonal and $`-1/8`$ elsewhere for $`T_D`$. The negative
   coordinate fixes one site outside the occupied set. The other
   coordinate permits four singleton choices. Each block therefore
   has size four.

The two operators have orthogonal supports. On a square of side
$`d`$ an array with entries $`(a,b,c)`$ by distance has eigenvalues

```math
\begin{gathered}
 a+2(d-1)b+(d-1)^2c,\\
 a+(d-2)b-(d-1)c,\qquad a-2b+c .
\end{gathered}
```

These act on constants, contrasts of one coordinate and contrasts
of both. Two identical squares coupled by a constant entry $`f`$
replace the first eigenvalue by the two values obtained by adding
and subtracting $`d^2 f`$. On the impossible block the matrix is
$`I/2-J_4/8`$. Hence both tests are positive. Their norms are
$`25/4`$ and 7, attained on every physical vector of the corresponding
type. Each kills the other physical type.

### What transposition changes

For clarity the following table gives all simultaneous spectra,
without multiplicities. A row of the table describes an equal-sum
block. Its profile is the same for every member. For example on
an $`M_1`$ input the repeated site is fixed on one axis and the
other axis has three majority choices. On $`D_0`$ both half counts
are two on each axis, with no repetition. Either quadrant provides
a two-by-two square of choices for $`y`$.

| Profile | Block size | $`(T_M^\Gamma,T_D^\Gamma)`$ eigenvalue pairs |
| --- | ---: | --- |
| $`M_2`$ | 1 | $`(1,0)`$ |
| $`M_1`$ | 3 | $`(1,0),(-1/2,0)`$ |
| $`M_0`$ | 9 | $`(1,0),(-1/2,0),(1/4,0)`$ |
| $`D_2`$ | 1 | $`(0,1)`$ |
| $`D_1`$ | 2 | $`(0,1),(0,-1/4)`$ |
| $`D_0`$ | 8 | $`(1,0),(-1,0),(0,-1/4),(0,1/2)`$ |

To verify the table, on $`M_1`$ use off-diagonal $`1/2`$ and diagonal
zero. On $`M_0`$ only distance two contributes, with $`1/4`$.
On $`D_1`$ the diagonal is $`3/8`$ and the off-diagonal $`5/8`$.
On $`D_0`$, $`T_M^\Gamma`$ has entry $`1/4`$ **between** the squares
and vanishes within them. $`T_D^\Gamma`$ has no coupling between
squares and uses $`(0,-1/8,1/4)`$ within each one. In particular
the latter has zero eigenvalue on constants where the former
uses its entire budget. Dropping the impossible-input block
would give $`1/4`$ on these constants. The norm restriction on
the sum would fail.

It follows that the partial transposes commute and

```math
|T_M^\Gamma|+|T_D^\Gamma|\le I .                 \quad\text{(4)}
```

### How to avoid reading the loss type

Consider first $`n`$ five-hit states. For each string $`t`$ of
$`M,D`$ set $`T_t=\bigotimes_i T_{t_i}`$ and
$`r_t=(25/4)^{n_M}7^{n_D}`$. Use the **one** test

```math
B=\sum_t \min(1/K,1/r_t) T_t.
```

Orthogonal supports before partial transpose imply $`0\le B\le I`$.
Equation (4) and tensoring imply $`\|B^\Gamma\|_\infty\le 1/K`$.
Thus a PPT channel can use $`B`$ as the acceptance effect, returning
the target on acceptance and the normalized orthogonal complement
otherwise. For $`K>1`$ its conjugate by partial transpose has input
functionals $`(I\pm K B^\Gamma)/(K(K\pm1))`$ on the symmetric
and antisymmetric output subspaces, both positive. For $`K=1`$
prepare a product state. The test has overlap $`\min(1,r_t/K)`$
on the corresponding component, without measuring $`t`$ first.
If there are also $`l`$ publicly identified four-hit factors,
convert them to rank $`8^l`$ and tensor every $`T_t`$ with $`8^l`$
times its maximally entangled projector. This multiplies $`r_t`$
by $`8^l`$ and the new factor after transposition is swap, with
absolute value identity. This proves the lower bound in (2).

## The upper estimate

Let $`U`$ be the matrix of ones on equal-difference blocks,
zero elsewhere. Let $`V`$ be its restriction to basis pairs in
the three $`M`$ profiles, padded with zeros. Both are positive,
and $`U/(32L)`$ is the separable phase comparison. On the physical
support $`V`$ is $`4L\rho_M`$ while $`U`$ is $`4L\rho_M+L\rho_D`$.
These are direct summands. In particular $`V`$ retains coherences
**between** the two orientations at a mixed loss.

After partial transpose $`V^\Gamma`$ is the all-ones matrix
on every $`M`$ sum block and zero on $`D_2,D_1`$. On $`D_0`$ its
only entries are ones between the two squares. The eigenvalues
there are $`4,-4`$ and zeros. Consequently

```math
\|V^\Gamma\|_1=(4+8+4+9)L=25L,\qquad
           \|U^\Gamma\|_1=32L .
```

Thus for $`a\ge b\ge0`$ the positive operator
$`[bU+(a-b)V]/L`$ dominates $`4a\rho_M+b\rho_D`$ and has
partial-transpose trace norm at most $`25a+7b`$.

Use the publicly flagged direct sum of the four- and five-hit
states. With $`p_i,R_i`$ from the finite statement, fix $`0\le s\le1`$
and put $`q_i=p_i R_i^s/\sum_j p_j R_j^s`$. There exists a positive
operator $`\sigma`$ with

```math
\|\sigma^\Gamma\|_1\le1,\qquad
       \sigma\ \ge\ \sum_i (q_i/R_i)\rho_i .
```

Use $`q_4`$ times the four-hit comparator with the appropriate flag,
and $`a=q_M/25,\ b=q_D/7`$ in the other block. The required condition
$`a\ge b`$ is precisely $`(28/25)^{1-s}\ge1`$. Distinct local flags
keep the contributions disjoint. The original bit is an independent
public relabeling and may be restored freely.

For any candidate PPT channel, pull back the target projection to
a test. Its partial transpose has norm at most $`1/K`$ by unital
complete positivity of the adjoint of the conjugated channel.
If $`f_t\in[0,1]`$ is its overlap on the product of normalized
components of string $`t`$, comparison with $`\sigma^{\otimes n}`$
gives $`\sum_t q_t f_t/Z_n(t)\le1/K`$ using product weights.
Write $`A=\mathrm{𝔼} R^s`$. For $`0< s< 1`$ use Hölder to get

```math
\begin{aligned}
 \mathrm{𝔼}_p f_t
 &= \mathrm{𝔼}_p[(Z_n^{s-1} f_t)^s
                     (Z_n^s f_t)^{1-s}] \\
 &\le (A^n/K)^s(A^n)^{1-s}=A^n/K^s .
 \end{aligned}
```

Continuity includes both endpoints, proving (2).

## Rate and exponent

Below the mean of $`\log_2 R`$, the lower bound tends to one.
Above the mean the upper bound decays exponentially by its
derivative at zero. To see sharpness of (3) choose a maximizing
$`s`$ there and use empirical counts within a bounded rounding
error of $`n q_i`$ in the lower bound. Their probability under
$`p`$ is $`2^{-nD_2(q\Vert p)+o(n)}`$ by the multinomial formula.
On this event the loss in the minimum contributes exponent
$`[r-\sum q_i\log_2 R_i]_+`$. The sum of these exponents equals
the stated maximum since
$`D_2(q\Vert p)=s\sum q_i\log_2 R_i-\log_2 A`$ and the maximizer
has zero derivative in the interior, nonpositive derivative
at zero or nonnegative derivative at one. This proves (3)
without a regularization assumption.

The powers $`8^4(25/4)^4\,7>3^{16}`$ give the strict sign.
The [physical pooling rate](halves.md) has coefficient
$`3C_{\mathrm{bit}}/16=0.5288079100\ldots`$. Achieving this rate
requires PPT assistance in the construction. It is below
$`3\log_2(64/9)/16`$, the PPT coefficient from processing the
original pair without the measurement. No general LOCC advantage
or separation of capacities follows.

[Check the operators](../checks/blocks.py) ·
[What a faster decoder needs on impossible inputs](signs.md)
