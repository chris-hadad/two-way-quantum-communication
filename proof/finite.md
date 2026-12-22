# Coherence at finite block length

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md)

**Finite conversion lemma.** A random block of nearby
channel outputs can be turned into the coherently labelled program by
two separated labs. The construction below gives a computable threshold.
At fixed accuracy its Bell-pair bill is at most a constant times
$`\sqrt N\log^2(N+2)`$. The constant can be enormous. All local registers
and gates may depend on the block length. The environment remains inaccessible. A separate
[implementation](cost.md) improves the fixed-accuracy cost to square-root order.

The difficulty with a direct polar decomposition is the spread of the
singular values. A fixed absolute threshold can throw away the whole
state. We compare spectra in intervals of **log singular value**. This
looks like a costly collective measurement. We first describe that
unavailable operation as a comparison, including the loss at the edges.
A finite clock then lets us remove the common part of the two operations
*before* implementing either one. The remaining controlled products are
weak even when the log matrices do not commute. This argument uses
finite matrices throughout. [The other route](limit.md) checks the
limiting algebra separately.

## Setting and constants

Write a physical unit vector as a matrix $`Y_i`$ with rows on
$`L=A'B`$ and columns on the inaccessible environment. Its left density
is $`Y_iY_i^\dagger`$. Alice holds $`A'`$ and the label, Bob holds $`B`$.
Let $`Y_0`$ denote a common central matrix. Put

```math
 \begin{gathered}
 D_i=Y_i^\dagger Y_i,\quad s_i=\sqrt{D_i}, \\
 Y_i=V_i s_i,\quad S_i=s_i^{\otimes N}, \\
 L_i=\log S_i .
 \end{gathered}
```

The logs in spectral estimates are natural. $`D_i`$ is the transpose
of the physical environment density. Assume a fixed finite list with
probabilities $`p_i>0`$ summing to one. Include the following bounds
for all $`N\ge N_*`$ on the common column space of dimension $`r`$.
The symbols $`\|\cdot\|`$, $`\|\cdot\|_2`$ and $`\|\cdot\|_1`$ denote
operator, Hilbert–Schmidt and full trace norm.

```math
 \begin{gathered}
 D_0,D_i\succeq d I, \\
 \sqrt N\,\|Y_i-Y_0\|_2\le y, \\
 \sqrt N\,\|D_i-D_0\|_2\le a, \\
 N\,\mathop{\mathrm{tr}}\nolimits[(D_i-D_0)^2 D_0^{-1}]\le c .
 \end{gathered} \quad\text{(1)}
```

One can always use $`a=2y`$ and $`c=a^2/d`$. There is no lower bound
on unequal spectral gaps. Zero probabilities are deleted.

Given a public sample $`i`$ and $`(Y_iY_i^\dagger)^{\otimes N}`$, seek
the normalized state with physical label blocks
$`\sqrt{p_i p_j}(Y_iY_j^\dagger)^{\otimes N}`$. We do not keep the
sample or promise correlations with its historical record.
The [application](conversion.md) uses a fresh program independent of
the query and its reference.

## Alignment in the laboratories

Set $`b=y/\sqrt d+a/(2d^{3/2})`$. The isometries satisfy
$`\|V_i-V_0\|\le b/\sqrt N`$. Indeed the Sylvester equation for the
square-root difference has inverse norm at most $`1/(2\sqrt d)`$,
by integrating $`e^{-t s_i}(\cdot)e^{-t s_0}`$ on $`t\ge0`$.
Taking the difference of inverses costs at most another $`1/d`$.
Use $`V_i=Y_i s_i^{-1}`$ and $`\|Y_0\|\le1`$.

If $`2b/\sqrt N\le1/2`$, the matrix

```math
 K_i=V_i V_0^\dagger+(I-V_i V_i^\dagger)(I-V_0 V_0^\dagger)
```

is within $`2b/\sqrt N`$ of the identity. On the two input subspaces
bound the two differences by $`\|V_i-V_0\|`$, using
$`V_i^\dagger(I-V_0 V_0^\dagger)=(V_i^\dagger-V_0^\dagger)(I-V_0 V_0^\dagger)`$.
The unitary polar factor $`U_i`$ sends $`V_0`$ to $`V_i`$ since $`K_i`$
is isometric on that subspace and maps the complement orthogonally.
Every singular value of $`K_i`$ is within $`2b/\sqrt N`$ of one, so
$`\|U_i-I\|\le4b/\sqrt N`$.

Apply the adjoint product with the public label and forget the sample.
Work in the **notation** of the fixed site embedding $`V_0`$, never
extracting its code space. The remaining input and desired output are

```math
 \begin{gathered}
 M=A^\dagger A=\sum_i p_i S_i^2,\qquad AA^\dagger, \\
 A=\sum_i\sqrt{p_i}|i\rangle\otimes S_i .
 \end{gathered} \quad\text{(2)}
```

The output must finally receive $`U_i^{\otimes N}`$ coherently controlled
on its new label. These two products are charged below. Every one-site
unitary $`G`$ written in the embedding is physically extended as
$`V_0GV_0^\dagger+I-V_0V_0^\dagger`$. Its distance to identity is
unchanged. No nonlocal basis preparation is implicit.

For the intermediate step use $`|A|=\sqrt M`$ as a mathematical
purification of the source and $`A`$ as one of the target, with the same
right space. Each has Hilbert–Schmidt norm one. A left isometry
bringing the first within vector distance $`v`$ of the second, including
clean auxiliaries, suffices for output error $`2v`$. The right space
will not be used in a circuit.

## The distribution that controls the loss

Choose a left eigenvector of $`L_i`$ with eigenvalue $`x`$ and a right
eigenvector of $`L_0`$ with eigenvalue $`z`$. Give this pair and label $`i`$
mass $`p_i e^{2x}|\langle x,i|z,0\rangle|^2`$, summing over all
multiplicities. This is precisely squared entry mass of $`A`$ in two
different bases. Summing exponentials gives

```math
 \begin{gathered}
 \mathrm{𝔼} e^{2(x-z)}
 \\
 =\sum_i p_i(\mathop{\mathrm{tr}}\nolimits[D_i^2D_0^{-1}])^N\le e^c, \\
 \mathrm{𝔼} e^{-2(x-z)}=1 .
 \end{gathered} \quad\text{(3)}
```

For the first identity sum the products of spectral projectors, then
use $`\mathop{\mathrm{tr}}\nolimits[D_i^2D_0^{-1}]=1+ \mathop{\mathrm{tr}}\nolimits[(D_i-D_0)^2D_0^{-1}]`$ by cyclicity and equal traces.
In the second identity the squared amplitude cancels. Thus
$`\mathrm{𝔼}|x-z|\le \frac12\log(e^c+1)\le C=(c+1)/2`$.
No joint eigenbasis, commuting likelihoods or small support cutoff is
assumed.

## A comparison with a clock

Fix integer width $`W\ge4`$ and mesh $`h=1/J`$ for a positive integer $`J`$.
Use a cyclic clock of circumference $`R`$ an integer multiple of $`W`$
greater than $`N|\log d|/2+2W+2`$, with $`R/h`$ sites. Write $`\tilde x`$
for a nearest mesh point to $`x`$ and likewise for $`z`$. This rounding
is used only for analysis. Add the same clock position $`u`$ to every
rounded log, modulo $`R`$. Use bins $`((j-1)W,jW]`$ modulo $`R`$.
For a nonempty bin there is a unique lifted upper edge $`v_j`$ after
subtracting $`u`$, common to all contributing spectra in that bin.
Indeed their entire unshifted range has length less than $`R-W`$.
Then $`w=\tilde x-v_j\in(-W,0]`$.

Use functions on $`[-W,0]`$

```math
 \begin{gathered}
 f(w)=\sin\!\left(\tfrac{\pi}{2}\min\{1,-w,w+W\}\right),
  \\
 g(w)=e^w f(w).
 \end{gathered}
```

For each $`u,j`$ let $`F_{0j}`$ multiply eigenvectors of $`L_0`$ in that
bin by $`f(\tilde z-v_j)`$, zero elsewhere. Let $`G_{ij}`$ do the same
for $`L_i`$ using $`g(\tilde x-v_j)`$. For this fixed $`u`$ set

```math
 \begin{gathered}
 Z_j=\sum_i\sqrt{p_i}|i\rangle\otimes G_{ij}F_{0j}, \\
 Z=\sum_j Z_j,\quad A_u=\sum_j e^{v_j}Z_j .
 \end{gathered} \quad\text{(4)}
```

All have orthogonal bin domains and orthogonal bin ranges across $`j`$.
$`Z`$ is a contraction, by the separate contractions on each side and
$`\sum p_i=1`$. It has exactly the same partial polar isometry as $`A_u`$.
The order $`G_{ij}F_{0j}`$ matters.

For a uniform mesh point $`u`$, two rounded log values fall in different
bins with probability at most $`|\tilde x-\tilde z|/W`$ by counting
crossed edges, also when this exceeds one. The two end strips where
$`f<1`$ cost at most $`2/W`$ per value. Outside these exceptions $`A_u`$
has the same entry as $`A`$ up to a factor $`e^{\tilde x-x}`$. More
generally the ratio is this factor times a number in $`[0,1]`$ which is
one off the exceptions. Since $`|e^{\tilde x-x}-1|\le h`$, the triangle
inequality in root mean square gives

```math
 \begin{gathered}
 \left(\mathrm{𝔼}_u\|A_u-A\|_2^2\right)^{1/2}
       \\
 \le h+\sqrt{(C+5)/W}=:D_* .
 \end{gathered} \quad\text{(5)}
```

The worst small singular values will be charged through the **right**
bin ranks $`r_j`$ for $`L_0`$. They satisfy

```math
 \sum_j e^{2v_j} r_j\le e^{2W+h}\mathop{\mathrm{tr}}\nolimits S_0^2=e^{2W+h},
 \quad\text{(6)}
```

since $`v_j\le z+h/2+W`$ on that bin. This replaces a potentially
exponential dimension loss by a price depending only on accuracy
and the relative moment.

## A unitary with the polar action on the weighted input

The next description is pointwise in the clock position $`u`$.
Use a signal space with label $`0`$ for the input and labels $`i`$ for
the outputs. The local auxiliary register starts at $`\perp`$ and has
one additional symbol per bin. A second, dilation bit starts at zero.
Let $`P`$ project onto this initialized pair of auxiliaries, leaving
clock, signal labels and sites free.

Define a controlled real rotation $`C_u`$ from $`\perp`$ towards the
bin symbol for the selected spectrum. For label zero its sine is
$`f`$ on the rounded $`L_0`$ coordinate. For label $`i`$ its sine is $`g`$
on the rounded $`L_i`$ coordinate. Take the nonnegative cosine, use
the identity on all other directions, and leave the dilation bit
alone. Write $`|p\rangle=\sum_i\sqrt{p_i}|i\rangle`$ and put

```math
 \begin{gathered}
 J_0=(|p\rangle\langle0|+|0\rangle\langle p|)
          \otimes \sum_j |j\rangle\langle j|_{\rm bin}, \\
 \mathrm{𝒥}=
 \begin{pmatrix}J_0&\sqrt{I-J_0^2}\\
                 \sqrt{I-J_0^2}&-J_0\end{pmatrix}.
 \end{gathered}
```

The sum excludes $`\perp`$. This Hermitian unitary is local to Alice.
In the comparison circuit $`D=C_u^\dagger\mathrm{𝒥} C_u`$ is an
involution and its compression to $`P`$ is

```math
 H=PDP|_P=\begin{pmatrix}0&Z^\dagger\\ Z&0\end{pmatrix}.
 \quad\text{(7)}
```

Indeed a common bin must be written and read, giving exactly the
ordered products in (4).

Use the walk $`Q=(2P-I)D`$. For a unit eigenvector $`v`$ of $`H`$ of
eigenvalue $`\lambda`$, the span of $`v,Dv`$ is invariant. In the basis
$`v,(Dv-\lambda v)/\sqrt{1-\lambda^2}`$ the eigenvalues of $`Q`$
are $`e^{\pm i\arccos\lambda}`$. For $`\lambda=\pm1`$ the line itself
suffices. Orthogonal eigenvectors give orthogonal walk spaces. Thus
the sign of the real part of the walk eigenvalue acts as
$`\mathop{\mathrm{sign}}\nolimits H`$ on nonzero eigenvalues in $`P`$.
By singular value decomposition this sends the right singular
vectors of $`Z`$ to their left partners. In particular it sends
$`|0\rangle|A_u|`$ to $`A_u`$ with auxiliaries reset. No value at zero
is needed on this vector.

There is an elementary finite implementation. Use a uniform register
of length $`T`$ a power of two, apply controlled $`Q^k`$, $`0\le k<T`$,
and inverse Fourier transform. Impose the sign of
$`\cos(2\pi j/T)`$ on outcome $`j`$ coherently, choosing either sign at
zero. Undo phase estimation. This takes $`2(T-1)`$ controlled walks
or inverses, counting single uses. On an exact phase $`\phi`$ with
$`|\cos\phi|=|\lambda|>0`$, a wrong-sign grid point has chord distance
at least $`|\lambda|`$. The geometric sum at that point, divided by
$`T`$, has modulus at most $`2/(T|\lambda|)`$. Summing the squared
moduli and undoing gives vector error at most
$`4/(\sqrt T|\lambda|)`$, including any unreturned work.

On a singular direction with value $`\sigma>0`$ in bin $`j`$, the input
weight of $`|A_u|`$ in vector norm is $`e^{v_j}\sigma`$. The two signs
have $`|\lambda|=\sigma`$. Distinct right singular columns are
orthogonal in the purifying space. Squaring and using (6) gives
a bound $`4e^{W+h/2}/\sqrt T`$ for the vector error on $`|A_u|`$.
Arbitrarily small singular values have been paid for without
attempting a uniform sign test near zero.

Finally,
$`\||A|-|A_u|\|_2\le\sqrt2\|A-A_u\|_2`$. To see it, apply the
scalar Lipschitz inequality for absolute value to Hermitian matrices
in their two eigenbases, with weights given by squared overlaps.
Apply this Hilbert–Schmidt inequality to the off-diagonal Hermitian
dilations of the two rectangular matrices, and retain one diagonal
block of their absolute values. Run the clock in a **uniform pure
superposition**. By (5) and the triangle inequality the comparison
circuit on $`|A|`$ is within

```math
 (1+\sqrt2)D_*+4 e^{W+h/2}/\sqrt T
 \quad\text{(8)}
```

of the original $`A`$ with the same uniform clock and all work reset.
This bound includes the whole clock, including failure of the final projection.

## The absolute rotations cancel

Here is how the labs avoid implementing $`C_u`$ directly. Let $`C_{\rm loc}`$
use just the clock coordinate as the binned argument, with $`f`$ or $`g`$
chosen by the signal label. It is a local gate at Alice. For label
$`\ell=0,i`$ define $`\widetilde V`$ to shift the clock by the rounded
eigenvalue of $`L_\ell`$. The entire comparison rotation is
$`\widetilde V^\dagger C_{\rm loc}\widetilde V`$. The comparison
walk is therefore the conjugate by $`\widetilde V`$ of

```math
 (2P-I) C_{\rm loc}^\dagger
       (\widetilde V\mathrm{𝒥}\widetilde V^\dagger) C_{\rm loc}.
 \quad\text{(9)}
```

The projection $`P`$ commutes with the shifts. The outer conjugations
cancel through all controlled walk powers and the phase register
gates. Both the starting vector and the comparison target have
clock frequency zero. The outer shifts fix each exactly. It thus
suffices to implement (9) and its inverse, with their controls.

First replace rounded shifts inside (9) by exact spectral phases $`V`$.
In the clock Fourier basis use centered frequencies
$`\omega=2\pi k/R`$, $`|\omega|\le\pi/h`$, with sign convention that a
shift by $`x`$ multiplies frequency $`\omega`$ by $`e^{-i\omega x}`$.
For either shift or its inverse and any vector $`\xi`$,

```math
 \|(V-\widetilde V)\xi\|
 \le \tfrac{\pi}{4}\|(\mathrm{𝖲}_h-I)\xi\| ,
 \quad\text{(10)}
```

where $`\mathrm{𝖲}_h`$ is the cyclic one-site clock shift. In fact
the scalar discrepancy is bounded by $`|\omega|h/2`$ while
$`|e^{-i\omega h}-1|\ge2|\omega|h/\pi`$. The argument works for
all controls, including superposed signal labels, one shift at
a time. It requires no common eigenbasis between labels.

Initially the right side is zero. All operations except
$`C_{\rm loc}^{\pm1}`$ commute with $`\mathrm{𝖲}_h`$ when each walk
is written in (9) order, including the individual shifts.
The rotation angle for $`f`$ has Lipschitz constant $`\pi/2`$.
For $`g`$, $`g\le\pi/(2e)`$ by $`f(w)\le-\pi w/2`$ and
$`|g'|\le1+\pi/2`$ where differentiable, so $`\arcsin g`$ is
$`4`$-Lipschitz. Both rotations reach identity at every edge. Even
when the bin symbol changes, the triangle inequality through the
identity bounds the change by $`4h`$. This includes the cyclic seam.
Each use of the local rotation or its inverse increases the shift
difference norm by at most $`4h`$. There are fewer than $`4T`$ such
uses and fewer than $`4T`$ shifts. A unitary telescoping bound on the
comparison prefixes in (10) costs at most $`64T^2 h`$ in vector norm.

Crucially, the *exact* $`V`$ itself is never applied. In
$`V\mathrm{𝒥} V^\dagger`$ divide every label block on the right of
$`V`$ by the same unitary $`e^{-i\omega L_0}`$. This common operation
commutes with $`\mathrm{𝒥}`$. The resulting unitary is controlled by
frequency and label at Alice, and on those controls its action is

```math
 e^{-i\omega L_\ell}e^{i\omega L_0}
       =\big(e^{-i\omega\log s_\ell}e^{i\omega\log s_0}\big)^{\otimes N}.
 \quad\text{(11)}
```

Preserve the two factors as **one controlled product** in the physical implementation.
The one-site product differs from identity by at most
$`|\omega|a/(2d\sqrt N)`$. Indeed the resolvent integral for the
difference of logs gives $`\|\log D_\ell-\log D_0\| \le\|D_\ell-D_0\|\int_0^\infty(d+t)^{-2}dt`$.
The difference of unitary exponentials is bounded by the norm of
the difference of their Hermitian arguments by integration along
a unitary product. This proves (11)'s bound without combining
noncommuting exponents. The full clock can grow with $`N`$ while its
largest frequency remains fixed at fixed accuracy.

## Count every distributed product

For a finite, possibly growing control alphabet at Alice consider
$`\sum_\ell |\ell\rangle\langle\ell|\otimes F_\ell^{\otimes N}`$,
$`\|F_\ell-I\|\le\kappa/\sqrt N`$, on fixed-size sites split between
Alice and Bob. Include bypassed controls with $`F_\ell=I`$. Use the
same upper bound $`\kappa\ge1`$ for all products. The Hermitian logs
of the unitaries, in $`F_\ell=e^{iH_\ell}`$, can be chosen with norm
at most $`2\kappa/\sqrt N`$ by the chord inequality. A single site
term is the **whole controlled direct sum**
$`\sum_\ell|\ell\rangle\langle\ell|\otimes H_\ell`$. Its norm is the
maximum over control values. Summing those terms
over sites exponentiates to the requested product since distinct
site terms commute. Each term divided by $`2\kappa/\sqrt N`$ is a
Hermitian contraction $`K`$, the average of
$`K\pm i\sqrt{I-K^2}`$. Thus the chosen coefficient one-norm of this
linear combination of unitaries is $`\alpha=2\kappa\sqrt N`$.

Here are the [truncated Taylor](https://arxiv.org/abs/1412.4687)
details and constants for this use. Take

```math
 \begin{gathered}
 s=\lceil 2\alpha\rceil,\quad k=\lceil12\log_2(N+2)\rceil, \\
 q_N=2\lceil\log_2(N+1)\rceil+2\lceil\log_2\dim B\rceil .
 \end{gathered}
```

For a step of duration $`1/s`$, truncating at degree $`k`$ costs at most
$`e^{1/2}2^{-k}\le2(N+2)^{-12}`$ in operator norm by bounding the
tail, and the coefficient one-norm is at most $`e^{1/2}<2`$.
Put complex phases in the unitaries and pad with a cancelling pair to
sum exactly two. Preparing and unpreparing the selector at Alice
around the selected product gives a unitary $`W_s`$ with selector-zero
block $`B_s`$ within $`(N+2)^{-12}`$ of half the desired step $`U/2`$.
For $`P_s`$ projecting on that selector value and $`R_s=I-2P_s`$,
multiplication gives the zero block of
$`-W_s R_s W_s^\dagger R_s W_s`$ as $`3B_s-4B_s B_s^\dagger B_s`$.
It is within $`15(N+2)^{-12}`$ of $`U`$, by telescoping the cubic
on contractions. On a unit input with selector zero the squared
distance of the **entire** output from zero-selector ideal is at most
twice that block error, by taking the real overlap. The isometry
error, including leakage, is at most $`6(N+2)^{-6}`$ per step. This
bound tensors with the identity on any reference. Use fresh selectors.

In each of the at most $`k`$ calls in a selected product, Alice sends
a coherent copy of the requested site index (including a dummy value)
to Bob. Bob swaps the requested $`B`$ into a fixed buffer, sends it to
Alice, receives it back after the selected one-site action, reverses
the swap and returns the index. Alice erases the copy by reversing
the copying gate. For a dummy the buffer is unchanged. All control
work, including frequency, clock, signal, inverse choices, Taylor
selectors and selector reflections, stays at Alice. Teleport the four
register transmissions with their ordinary corrections. The identity
channel is realized coherently even with references, using $`q_N`$
ebits. Fill unused slots identically. No measurement of a site label,
leakage-dependent stop, or postselection occurs. Local arithmetic is
unrestricted and all memories are finite at fixed $`N`$.

For (11) and alignment take

```math
 \begin{gathered}
 \kappa\ge\max\{1,4b,2a/(dh)\}, \\
 B_*=1+4\kappa,\qquad
 G=2+4(T-1).
 \end{gathered}
```

Count alignment and its controlled restoration once each. Every walk
or inverse uses at most two controlled products, including any
bypass. Thus **all** additional initial Bell pairs and vector error
for these products are bounded respectively by

```math
 \begin{gathered}
 b_N=3Gskq_N\\
 \le
 39G B_*(4+2\lceil\log_2\dim B\rceil)\\
 {}\times\sqrt N\,\log_2^2(N+2),
  \\
 6G B_*\sqrt N\,(N+2)^{-6}.
 \end{gathered} \quad\text{(12)}
```

There is no extra reflection on the distributed data. The bin
reflections, phase comparison and Fourier transforms on both clocks
are local. The inaccessible right transformation used to choose a
purification in (2) has no physical implementation or charge.

## An effective threshold

For $`0<\delta,\lambda<1`$ require full error at most $`\delta`$ and
at most $`\lfloor\lambda N\rfloor`$ ebits. Equations (5), (8), (10)
and (12) give half the full error bounded by

```math
 \begin{gathered}
 3\sqrt{(C+5)/W}+8e^W/\sqrt T\\
 {}+
 (3+64T^2)h +6G B_* N^{-11/2}.
 \end{gathered} \quad\text{(13)}
```

Take integers rounded upwards using any certified upper bounds.
In order, choose

```math
 \begin{gathered}
 W\ge (48/\delta)^2(C+5), \\
 T\ge (128\cdot3^W/\delta)^2\ \text{a power of two}, \\
 J\ge16(3+64T^2)/\delta,\quad h=1/J .
 \end{gathered}
```

Then choose $`\kappa`$ as above. Let
$`K_*=39G B_*(4+2\lceil\log_2\dim B\rceil)`$.
Increase an integer $`q\ge6`$ until

```math
 \begin{gathered}
 2^q\ge\max\{N_*,16b^2\}, \\
 6G B_*2^{-11q/2}\le\delta/16, \\
 K_*(q+1)^2\,2^{-q/2}\le\lambda .
 \end{gathered} \quad\text{(14)}
```

For all $`N\ge2^q`$, $`\log_2(N+2)\le1+\log_2 N`$ and
$`(1+\log_2 N)^2/\sqrt N`$ is decreasing there. Equations (12)–(14)
give the integer bill and full error at most $`\delta/2`$, leaving
slack for local synthesis. This is a terminating recipe, with no
search over protocols, limit vectors or unknown rates. It is a
sufficient threshold. Practical block sizes are a separate question. For each fixed pair of tolerances the mesh, phase-estimation
length and coefficient bounds precede the choice of $`N`$. The clock
circumference can then grow linearly. Decreasing the tolerances only
at increasing common thresholds yields vanishing error and ebit
fraction together.
