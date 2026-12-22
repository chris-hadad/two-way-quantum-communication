# A sharp division of the survivor rows already spends too much

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

Use the uniform split preparation and XOR on each pair. Alice
can report four or five hits without disturbance. Allow an
arbitrary joint Alice instrument across the bank. On each
five-hit factor suppose Bob now reports a nonconstant binary
function of the surviving row in its quadrant by a sharp
projection. The two quadrants can use different functions,
including one constant. They can also use different axes as
the row. The functions may depend on Alice's announcement.
Use any subsequent joint PPT processing, including the four-hit
factors. Then the asymptotic rate per original pair is

* below **2.795 bits** for all these divisions,
* below **2.737 bits** if each quadrant is divided two and two.

The [protocol](local.md) uses the second case. The result
applies before choosing its column operations. It does not
apply to a soft measurement, a coherent change of Bob's basis
before the division, or a bit depending jointly on row and
column within a quadrant.

## Public information in the bit

Write the five occupied cells as a rectangle with two rows and
columns in quadrant $`q`$ and a singleton in the opposite quadrant.
Each of the two quadrants uses disjoint sites on both axes.
The quadrant labels follow Bob's XOR report. Within a quadrant
one may interchange the axes simultaneously in the occupied,
survivor and loss descriptions. The mixed losses have one row
and column in each quadrant, and the other losses have both
rows and columns of one quadrant, so this is a consistent
permutation of the loss labels.

Condition on Alice's message with squared column norms as
weights on occupied strings $`S`$. We can use orthogonal labels
for an upper bound. Indeed [the local sign construction](information.md#coherent-inputs-and-the-first-alice-outcome)
simulates arbitrary Alice output vectors with these norms.
The correction on Bob is diagonal, so it can follow his
projection. Refine any extra Alice Kraus index and give it
to the labs. Conditional on $`S`$ and the prior announcements
each surviving cell is uniform among the physical hits,
independently across the bank. After the row messages the
same statement holds with the retained hits.

Alice can now report the number of occupied rows tagged zero.
The losses and the surviving tag give this number too. When
all three rows have the same tag at most 28 cells lie in the
reported region and five are occupied. The information bound
below costs at most $`\log_2(28/5)`$ bits per such input. In the
other cases exchange the tags if needed so exactly one occupied
row has tag zero. Call its quadrant $`t`$. Let $`r_i`$ be the number
of rows tagged zero in quadrant $`i`$ and $`d_i=4-r_i`$.

| Occupancy | Number of zero hits | Number of one hits |
|---|---:|---:|
| A. The pair is split in $`t`$ and the singleton has tag one | 2 | 3 |
| B. The singleton is in $`t`$ and the pair has tag one | 1 | 4 |

After **zero**, the loss distinguishes A from B, since the
former is mixed and the latter is not. On B Alice can also
report $`t`$ because the losses identify the opposite quadrant.
On A keep both orientations coherent. After **one**, $`t`$ is
given by the losses, so Alice can report it. Keep A and B
coherent there. All these flags are functions of $`S`$ and
public messages, with no measurement of the losses.

## What a zero on A can carry

Put

```math
G=\begin{pmatrix}
 2r_0 & 3\sqrt{r_0r_1}/2\\
 3\sqrt{r_0r_1}/2 &2r_1
 \end{pmatrix},
 \qquad \lambda=r_0+r_1+
       \sqrt{(r_0-r_1)^2+9r_0r_1/4}.
```

Zero on A will cost at most $`\log_2\lambda`$ bits even when
correlated with other factors. Here is the operator giving
this price.

First take occupations uniform conditional on the orientation.
The two passive tag-one rows are classical uniform labels on
Alice's side, copied into the environment and independent of
the orientation. In quadrant $`q`$ the surviving row is a
maximally entangled state of rank $`r_q`$. The remaining column
letters are Alice's pair in $`q`$ and singleton opposite, and
Bob's column in $`q`$. There are 24 Alice letters and 48
histories per orientation. Use a comparison $`U`$ of ones on
equal column differences, zero elsewhere, **only** on the local
pairs with Bob in the pair's quadrant. A difference is the
occupied indicator vector minus the surviving indicator.
This is positive. Its compatible blocks are exactly the
equal-loss histories, with no coupling to the other blocks.

Take the $`q,q'`$ block $`U_{qq'}/48`$ tensored with
$`|\Phi_{r_q}\rangle\langle\Phi_{r_{q'}}|`$ for the row,
including the orientation labels. Omit zero sizes. Call this
block $`V_{qq'}`$. The resulting full matrix is positive by
the controlled row embedding of $`U/48`$. Its compatible
compression gives the physical density blocks for amplitudes
one on each orientation, with diagonal blocks of trace one.
The passive row labels can be attached locally.

After partial transpose on Bob, the diagonal column block
acts by ones on equal sums in the same quadrant. There are
48 repeated-site scalars and 48 other rows in triples of
ones. Its trace norm before division by 48 is 96. The
off-diagonal block maps between choices with two sites in
each quadrant. Each side has $`24\cdot3=72`$ rows, paired into
submatrices of two by two ones. Its trace norm is 72.
The row part contributes $`\sqrt{r_qr_{q'}}`$, as its
transpose is a rectangular swap with that many units of
trace norm. Thus

```math
\|V_{qq'}^\Gamma\|_1=G_{qq'}.
```

## Joint comparison, including correlations introduced by Alice

Fix one whole public branch of a finite bank. Let $`R`$ index
its zero-on-A factors, $`C`$ all the other factors, and $`Q`$
the orientation string on $`R`$. Write $`s,x`$ for the *whole*
occupied and survivor letters on $`C`$. The bound for this branch is

```math
\sum_{i\in R}\log_2\lambda_i+I(s;x).
\quad\text{(1)}
```

In particular the other factors do not have to be independent
of $`Q`$. We give the details because pricing the two resources
separately without a joint comparison can fail.

We may use uniform occupations on $`R`$ conditional on $`(Q,s)`$
with the actual marginal on $`(Q,s)`$. To simulate the requested
conditional distribution, take the product permutation group
of the rows within each tag and quadrant and of all columns
within each quadrant. This acts transitively on the $`N_Q`$
occupied strings at fixed $`Q`$. Alice's diagonal amplitude for
outcome $`g`$ on string $`w`$ of those occupations is

```math
\sqrt{N_Q P(gw\mid Q,s)/|\mathrm{𝒢}|}.
```

Summing over $`g`$ is complete at each $`(w,Q,s)`$. Relabel by $`g`$
on both sides. The same relabeling of the inaccessible losses
does not change the reduced state. This restores all the desired
weights coherently, since the number of hits on $`R`$ is constant.

For the upper bound take $`l`$ independent copies of this fixed
branch. Pinch on the two empirical types of $`s^l,x^l`$ *only*.
There are polynomially many outcomes for the fixed alphabets.
Use $`D,E`$ for these two type classes and $`m`$ for the number
of compatible pairs in $`D\times E`$. As in [the local types
argument](information.md#proof-with-local-types), the
conditional distribution is uniform on those pairs. In fact
the probabilities factor into weights on $`s`$ and the indicator
of compatibility, times a normalization depending on $`s`$.
The conditional amplitudes on $`R`$ still have factors
$`\sqrt{P(Q^l\mid s^l)}`$, since $`x^l`$ has no further dependence
on the orientations given $`s^l`$.

Take the product of $`V`$ over the $`R`$ factors of all copies.
Tensor with uniform local superpositions on $`D`$ and $`E`$.
Multiply on Alice's side by the diagonal
$`\sqrt{P(Q^l\mid s^l)}`$ on each ket and bra, then twirl
the $`C`$ letters by independent opposite site phases. The
result is positive and dominates the conditional state times
$`m/(|D||E|)`$. Indeed on the compatible differences the
amplitudes and coherences agree with just that scale. Impossible
differences have a negative site and form separate positive
blocks.

To see the trace norm after partial transpose, work before
the local phase average, which cannot increase it. The left
and right Alice vectors on $`D`$ in the $`u,v`$ orientation block
have respective norms $`\sqrt{\pi_u},\sqrt{\pi_v}`$, where
$`\pi_u=|D|^{-1}\sum_{s^l\in D}P(u\mid s^l)`$. The uniform
Bob vector has norm one. The triangle inequality therefore
bounds the norm by

```math
(\sqrt\pi)^T\left(\bigotimes_{i\in R}G_i\right)^{\otimes l}
        \sqrt\pi \ \le\ \left(\prod_{i\in R}\lambda_i\right)^l.
```

This argument also handles $`R`$ or $`C`$ empty. Divide by this
last bound to give a positive comparator with transposed trace
norm at most one. Its relative entropy cost is at most
$`l\sum\log_2\lambda_i+\log_2(|D||E|/m)`$. The last logarithm
is the classical mutual information on the conditioned type
classes by permutation symmetry. Its mean is at most
$`l I(s;x)`$ by the chain rule. Recombine the comparisons with
the actual type probabilities. Their block form means the
additional cost on undoing the pinching is at most the
logarithm of the number of outcomes, hence $`o(l)`$.

For clarity, relative entropy to such a comparator bounds
distillation even though its trace may be below one. Apply
the candidate PPT decoder independently on the $`l`$ copies.
The comparator's trace norm after transpose cannot increase.
On any $`j`$ specified outputs its probability of passing all
target tests is at most $`K^{-j}`$ by the swap bound at rank
$`K`$. Thus if $`Z`$ is the number passed, its unnormalized
expectation of $`K^Z`$ is at most $`2^l`$ by expansion.
Relative entropy data processing and the classical log-sum
inequality give input cost at least $`l(F\log_2 K-1)`$ for
overlap $`F`$. This proves (1) as an upper price on
$`F\log_2 K-1`$ for every fixed finite branch. Average over
the public record before taking the growing-bank limit.

## Charging the other outcomes

For $`C`$, entropy subadditivity and the independent uniform
hits conditional on $`s`$ bound $`I(s;x)`$ by the sum of the
single-factor prices $`H(X_i)-H(X_i\mid S_i)`$. Four hits
cost at most $`5-2=3`$ bits. After zero on B there are
$`4r_t`$ singleton choices. After one, set $`a=r_t,b=r_{1-t}`$,
$`d=4-a,e=4-b`$. Use a cross-entropy reference of mass $`1-z`$
uniform on the $`4d`$ positions in $`t`$ and mass $`z`$ uniform on
the $`4e`$ opposite positions. On A, two hits are in $`t`$ and
one opposite. On B, four are opposite. Subtract $`\log_2 3`$
or $`\log_2 4`$ per one hit, respectively.

Average over the five initially equiprobable hits conditional
on an occupation, keeping the zero price on A independent
of its orientation. The **sum** of the five prices is at
most the logarithm of the applicable entry

```math
L_A=\frac{64\lambda^2 d^2e}{27(1-z)^2 z},
 \qquad L_B=\frac{4a e^4}{z^4}.
```

Here $`a\ge1`$. The A case requires $`d,e\ge1`$, B requires
$`e\ge2`$. When $`d=0`$ take $`z=1`$ on B. Otherwise use these
fixed reference probabilities by row sizes

| $`a`$ against $`b`$ | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 1 | $`2/3`$ | $`12/25`$ | $`1/3`$ | $`1/3`$ |
| 2 | $`31/45`$ | $`11/20`$ | $`26/69`$ | $`1/3`$ |
| 3 | $`77/100`$ | $`2/3`$ | $`1/2`$ | $`1/3`$ |

The [integer checks](../checks/rows.py) give $`L<2^{13.155}`$ throughout,
including $`(28/5)^5`$ for all rows of one tag. For balanced
divisions use $`L<2^{12.633}`$, including $`(16/5)^5`$.
The four-hit and five-hit weights are $`4/9,5/9`$ on the
original input, preserved on average through Alice's messages.
Thus the bounds are $`(12+\log_2 L)/9`$ as asserted.
No hidden type needs to be a laboratory message.
