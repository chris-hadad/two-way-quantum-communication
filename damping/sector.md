# How much coordination does the sector bound allow?

[Research home](../README.md) · [Amplitude damping](README.md) · [Damping rates and assisted operations](../contents.md#damping-rates-and-assisted-operations) · [Checks](../checks/README.md)

See also [the comparison with Pirandola v2](complementary.md). The revised preprint proves the same simple rank guarantee on a single sector. Swapping laboratories and complementing both labels relates the two counting rules.

Take a qubit amplitude-damping channel with survival $`v`$. Alice and
Bob may ordinarily perform local operations and exchange unlimited
classical messages (LOCC). As a comparison, permit any **separable
operation** (SEP), a channel with product Kraus operators whose
effects sum to the identity. There is no requirement in SEP that
the parties can choose these factors by a sequence of local
decisions. A third comparison permits channels which stay completely
positive on conjugating input and output by Bob's partial transpose
(PPT operations). LOCC is contained in SEP, which is contained in
PPT operations by conjugating Bob's Kraus matrices entrywise.
There is no initial shared entanglement. Each experiment has
finite registers and finitely many rounds, with no uniform size
bound. The rate uses vanishing error, unless zero error is
specified. A strong converse bounds the overlap even when the
goal is too ambitious for reliable transmission.

**Result.** For any finite product of count sectors let

```math
 R=\prod_i \frac{\binom{n_i}{q_i}}{\binom{k_i}{q_i}},
 \qquad 0\le q_i\le k_i\le n_i .
```

The $`i`$th sector has $`k_i`$ initial excitations on $`n_i`$ sites and
$`q_i`$ survivors. The following are statements about the normalized
conditional states. Overlap means the expectation of the rank-one
projector on a maximally entangled target of Schmidt rank $`K`$.

1. SEP can extract a perfect maximally entangled state of rank
   $`m=1+\lfloor R/2\rfloor`$ with certainty. The loss from $`\log_2 R`$
   is less than one ebit **for the whole product**. Any smaller
   integer rank is available as well.
2. The optimum PPT overlap is exactly $`\min(1,R/K)`$ for every $`K`$.
   The SEP overlap lies between half that value and that value.
3. Thus, for a fixed product repeated independently, SEP and PPT
   distillable entanglement both equal $`\log_2 R`$, even with zero
   error. The unrestricted LOCC rate is a separate question.
   The [eight-site example](pool.md#what-can-go-wrong-with-a-complete-list) gives
   about 2.82876 bits in expected log rank, improving on the two
   bits from the guaranteed rank $`m=4`$ on that pair. It remains
   below $`\log_2(64/9)\approx2.83008`$.

The relative entropy of entanglement is the infimum of the quantum
relative entropy to a separable state. The value $`\log_2 R`$ and the sector construction
are due to [Pirandola, (22) and Appendix C](https://arxiv.org/html/2611.29650v1#A3).
We use a direct operator comparison and give protocols under the
two enlarged operation sets. See [the channel and exponent](exponent.md)
for the unconditional consequence. All formulas below use binary logs.

## The original histories and the upper test

Alice keeps an orthonormal copy of each occupied set $`S`$ and
sends the uniform coherent sum of the weight-$`k`$ words. The local
Kraus operators are $`\mathop{\mathrm{diag}}\nolimits(1,\sqrt v)`$ and
$`\sqrt{1-v}|0\rangle\langle1|`$. For each $`X\subseteq S`$ the
surviving string is $`X`$, the inaccessible record is $`e=S\setminus X`$
and the multiplier is $`v^{|X|/2}(1-v)^{(k-|X|)/2}`$. Distinct loss
sets are orthogonal. Bob reports only $`q=|X|`$, whose probability
is $`\binom{k}{q}v^q(1-v)^{k-q}`$. Given the report, all compatible
histories have the same amplitude. We may define each normalized
sector abstractly even when its count has zero probability.

Use tuples of labels for products, with all set operations
coordinatewise. Write

```math
 Z=\prod_i \binom{n_i}{k_i}\binom{k_i}{q_i},\qquad
 |w_e\rangle=\sum_{X:X\cap e=\varnothing}|e\cup X,X\rangle,
 \qquad \tau=Z^{-1}\sum_e |w_e\rangle\langle w_e| .
```

The cardinalities of $`e,X`$ in each factor are $`k-q,q`$.
In particular $`Z`$ counts histories, and $`ZR`$ counts unrestricted
local basis pairs $`(S,Y)`$.

There is a separable density matrix $`\sigma`$ with $`\tau\le R\sigma`$.
Take the product of the two uniform local vectors on **all** labels
and give each site an independent random phase, with opposite signs
on the two labs. Three equally spaced phases suffice. The resulting
mixture splits by the integer vector $`\mathbf 1_S-\mathbf 1_Y`$.
On the nonnegative differences the block sum is precisely $`\tau/R`$,
including all coherences within each $`e`$. All other blocks are
positive. This is the phase comparison of Pirandola in the present
notation. A PPT density matrix has overlap at most $`1/K`$ because
the target projector has partial transpose equal to swap divided by
$`K`$. Apply any PPT operation to the comparison to obtain the upper
test. No asymptotic continuity assumption is needed.

## A separable protocol with less than one ebit of loss

The main difficulty is completing the operation on inputs which
never occur. For each profile $`j=(j_i)`$, count the pairs with
$`j_i=|Y_i\setminus S_i|`$. Its size divided by $`Z`$ is $`R p_j`$, where

```math
 p_j=\prod_i
 \frac{\binom{k_i}{q_i-j_i}\binom{n_i-k_i}{j_i}}
      {\binom{n_i}{q_i}}.
```

In particular $`p_0=1/R`$. Independent site permutations in each
sector act transitively on each nonempty profile.

Fix loss sets $`e`$ and any code $`C`$ of $`m`$ distinct survivor tuples
disjoint from them. Take the product projector with Alice basis
$`\{e\cup X:X\in C\}`$ and Bob basis $`C`$. On the physical support,
compatibility forces the two code indices to agree. There are
exactly $`m`$ histories left, all with the **same** $`e`$. Conditioned
on this leaf, local relabeling gives the target of rank $`m`$ without
reading a code index or querying the environment. The projector
also accepts $`m(m-1)`$ impossible pairs. Define

```math
 B_j(C)=m^{-1}\#\{(X,Y)\in C^2: |Y_i\setminus X_i|=j_i
                                      \text{ for all }i\}.
```

It suffices to find a distribution $`\lambda`$ on such codes with
$`\mathrm{𝔼}_\lambda B_j\le R p_j`$ for every $`j`$. Indeed take every
code and every relabeling $`g`$ in the permutation group $`G`$ as
separate leaves. Multiply the permuted product projector by
$`\sqrt{Z\lambda(C)/(m|G|)}`$. The sum of effects is diagonal and
constant on each profile, of total mass $`Z\mathrm{𝔼} B_j`$ there.
It is the identity on physical pairs since $`B_0=1`$. Complete any
remaining diagonal deficit with scaled projectors onto single
local basis pairs. These last outcomes have zero physical probability.
Every other leaf has probability $`\lambda(C)/|G|`$. The lab
relabelings and disposal of the leaf label can be folded into
product Kraus operators. The weights describe the **outcomes** of
a single SEP operation. Drawing a random leaf in advance and
testing it locally would incur failures.

### Build a random set of alternatives

For one sector put $`c=k-q`$, $`h=n-k`$. Outside the prescribed losses
there are $`h+q`$ sites. Fix $`q-a`$ of them in every survivor set,
and allow the other $`a`$ sites to vary freely among the remaining
$`h+a`$. The number of alternatives is $`D_a=\binom{h+a}{a}`$.
Use the auxiliary law

```math
 \pi_a=\frac{\binom{c+q-a-1}{q-a}D_a}{\binom n q},
 \qquad 0\le a\le q .
```

For $`c=0`$ use just $`a=q`$. In a row indexed by any one alternative,
the number at distance $`j`$ is $`N_j(a)=\binom a j\binom h j`$.
Two independent uniform choices in this set, with replacement,
therefore satisfy

```math
 \mathrm{𝔼}_\pi[N_j(a)/D_a]=p_j .
```

Indeed $`\sum_a\binom{c+q-a-1}{q-a}\binom a j=\binom k{q-j}`$,
by extracting the coefficient of $`z^q`$ in
$`(1-z)^{-c}z^j(1-z)^{-j-1}`$. Summing over $`j`$ proves normalization.
The formula holds directly at $`c=0`$. For products take the independent
laws and multiply the $`D_a`$ and the counts $`N_j(a)`$ to give $`D,N_j`$.
This proves the same identity for the full profiles, in particular
$`\mathrm{𝔼}_\pi(1/D)=1/R`$.

### Select distinct words without overspending any profile

Rank one is trivial. For $`m\ge2`$ keep only $`D\ge m`$, reweight the
auxiliary law by $`1-1/D`$ there, then normalize by

```math
 W=\mathrm{𝔼}_\pi[(1-1/D)\mathbf 1_{\{D\ge m\}}].
```

From this set draw an $`m`$-subset uniformly without replacement.
On every profile $`j\ne0`$ the mean $`B_j`$ conditional on the
ambient set is $`(m-1)N_j/(D-1)`$. Hence

```math
 \mathrm{𝔼}_\lambda B_j
 =\frac{m-1}{W}\mathrm{𝔼}_\pi[(N_j/D)\mathbf 1_{\{D\ge m\}}]
 \le \frac{m-1}{W}p_j .
```

The discarded part of $`1-1/D`$ is at most $`(m-2)/D`$ pointwise
when $`D< m`$. Thus

```math
 W\ge 1-\frac{m-1}{R},\qquad m-1\le R/2\ \Longrightarrow\
 W>0,\quad m-1\le R W .
```

This proves the required simultaneous inequalities, with no union
bound over profiles. It also proves the result at the general
sufficient threshold $`m-1\le RW`$ when $`W`$ is evaluated exactly.

For a target of rank $`K\le m`$ one can also convert locally by
measuring a uniform covering by $`K`$-subsets on one half and
communicating the subset, with no loss. For $`K>m`$ embed the
rank-$`m`$ state isometrically, giving overlap $`m/K`$. This proves
the factor-two comparison in all cases. On $`t`$ identical copies
of a fixed product the factor is even dispensable asymptotically.
If $`D`$ is nonconstant for one such product, let
$`b=\sqrt R\,\mathrm{𝔼}_\pi D^{-1/2}< 1`$ by strict Cauchy–Schwarz.
The probability under the product law of total size less than
$`R^t`$ is at most $`b^t`$ by Markov's inequality. Thus
$`W\ge1-R^{-t}-b^t`$ at any integer rank at most $`R^t`$.
Rank $`\lfloor R^t(1-b^t)\rfloor`$ is attainable when positive.
For constant $`D=R`$ take the full set at each draw using the original auxiliary law. The mean profile counts are then exactly $`R p_j`$. This is a relative
rank statement, stronger than convergence of the rate.

## Exact PPT overlap

Here is a different construction giving the exact one-shot answer
for PPT operations. Use the [Rains test, Theorem 3.1](https://arxiv.org/pdf/quant-ph/0008047).
In one sector use a real symmetric matrix $`F`$ with no support
outside the compatible pairs and no entries between different
losses. Within loss $`e`$ set

```math
 F_{(e\cup X,X),(e\cup Y,Y)}
    =\frac{1}{R\binom{c+j}j},\qquad j=|Y\setminus X|.
```

Each block has row sum one since
$`\binom qj/\binom{c+j}j=\binom k{q-j}/\binom kq`$.
Consequently $`F`$ fixes every $`w_e`$ and has norm at most one.
It is positive semidefinite. For $`c>0`$, use
$`1/\binom{c+j}j=c\int_0^1(1-z)^{c-1}z^j\,dz`$. The matrix
with entries $`z^j`$ is a principal submatrix of the tensor power
of the two-by-two matrix with unit diagonal and off-diagonal
$`\sqrt z`$, since the Hamming distance is $`2j`$. For $`c=0`$ the
block is constant.

In the partial transpose, a row $`(S,Y)`$ at profile $`j`$ has
$`\binom{c+j}j`$ nonzero entries. The original $`X\subseteq S`$
must include $`S\cap Y`$ and needs $`j`$ more sites from $`S\setminus Y`$.
Their matrix entries are all $`1/(R\binom{c+j}j)`$. Thus $`F^\Gamma`$
is nonnegative **entrywise**, symmetric and has constant row sum
$`1/R`$, including the incompatible rows. Its operator norm is $`1/R`$.
Use the tensor product of these tests for any product of sectors.

Now $`T=\min(1,R/K)F`$ satisfies $`0\le T\le I`$ and
$`\|T^\Gamma\|_\infty\le1/K`$. For $`K>1`$ the channel prepares the
target projector on a yes result and the normalized orthogonal
complement on no. Conjugating by partial transpose splits the
output into the symmetric and antisymmetric subspaces, with input
functionals represented respectively by
$`(I+K T^\Gamma)/(K(K+1))`$ and $`(I-K T^\Gamma)/(K(K-1))`$.
Both are positive, so the conjugated map is completely positive.
The overlap is the stated value. For $`K=1`$ prepare a product state.
No claim that this test is a local measurement is involved.

## Try the comparison

Run [the sector checks](../checks/sectors.py). They include a
failed uniform draw. For two copies of $`T(3,2,1)`$, fixing the losses
gives two possible survivors per block. Take a uniformly random
pair of distinct words from these four, with the same permutation
normalization as in the proof. With probability $`1/3`$ the two
words differ in both coordinates. The available budget relative
to the physical count is $`(3/2-1)^2=1/4`$. This would make the
effect on each doubly incompatible input $`4/3`$ times the identity.
Testing only transmitted words cannot detect this failure.
