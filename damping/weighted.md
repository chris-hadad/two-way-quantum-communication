# A communication cost even when later operations are free

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

On the [uniform measured pairs](tight.md) a protocol
approaching the three-rail target has to communicate in
**both** directions after the initial reports. There is
also a quantitative constraint on when Alice must speak.
Measure quantum memory by the binary logarithm of the
dimension Bob retains, including coherent local memory.
Count extra transmitted bits from Alice to Bob after
the split, XOR and four- or five-hit report.

On $`n`$ measured pairs, consider any point in each transcript
where Bob has retained at most $`dn`$ qubits and Alice has
sent at most $`cn`$ bits up to that point. Bob may send
unlimited classical information. From there grant any
joint completely PPT-preserving continuation. The overlap
mass through these paths tends to zero exponentially at
any fixed rate $`r`$ satisfying

```math
2r > 3.23121 + 5d/6 + c .
```

One can replace $`5d/6+c`$ by a direct bound on the sum
of the two costs per pair on each path.

* At $`d=31/11`$, with Bob acting first, the ceiling is
  below **2.790** ebits per pair. To approach
  $`16\log_2(3)/9`$ at that memory size requires **more
  than 0.055 bits per pair from Alice** by the cut.
* At the final target itself take $`d=r`$. For any reliable
  local protocol at or above that benchmark the probability
  of sending at most **0.056 bits per pair** from Alice
  tends to zero. The same lower rate holds for expected
  communication, by taking a slightly larger threshold
  in the strict inequality. This is a necessary condition.
  The count does not imply that paying this many bits suffices.

The proof keeps the spectrum of a coherent compression. It also accounts for any earlier measurements by Alice.

## Retained dimension and both local filters

Fix a public string $`g`$ with $`a`$ four-hit and $`b`$ five-hit
positions. Write $`-`$ for four hits and $`+`$ for five.
Their probabilities are $`4/9,5/9`$. In the corrected parity
coordinates Bob has one orientation bit and two within-half
sites $`i,j`$ from zero to three. His local dimension is 32.
Each Alice alphabet has size 1152. With $`f`$ one of the two
flags, every survivor cell $`x`$ is compatible with
$`m_-=144`$ or $`m_+=180`$ Alice words. On one axis the survivor
has twelve possible split losses and six same-half losses.
The two kinds agree across axes on five hits and differ on
four. Thus the channel to the inaccessible labels is

```math
\begin{aligned}
 V_f|x\rangle&=\frac{1}{\sqrt{m_f}}
       \sum_{S:\ x\in S}|S\rangle|S\setminus x\rangle,\\
 \mathrm{ℰ}_f(Y)&=\mathop{\mathrm{Tr}}\nolimits _A V_f Y V_f^\dagger .
 \end{aligned}
```

The joint Alice and loss labels determine $`x`$, so $`V_f`$
is isometric. This is the purification obtained by applying
$`V_f`$ to one half of a maximally entangled state of rank 32.
Use products $`V_g,\mathrm{ℰ}_g`$ on the bank.

At the chosen cut let $`A_j\otimes B_j`$ be the composite
product map for path $`j`$. Alice can retain all her unobserved
work in a purification. Resolve any environment discarded by
Bob into Kraus indices. This does not increase his retained
dimension. For nonzero paths define

```math
\begin{aligned}
   t_j&=\mathop{\mathrm{Tr}}\nolimits (B_j^\dagger B_j)/32^n,\\
   \rho_j&=(B_j^\dagger B_j)^\top/
                         \mathop{\mathrm{Tr}}\nolimits (B_j^\dagger B_j),\\
   R_j&=(\mathop{\mathrm{Tr}}\nolimits \sqrt{\rho_j})^2
                               \le\mathop{\mathrm{rank}}\nolimits  B_j .
 \end{aligned}
```

Here $`t_j`$ counts **only** the Bob factor on the original
marginal. Before applying Alice's factor let $`\sigma`$ be
the normalized post-Bob state on the two labs and $`H`$
its Bob marginal. Use transposition on Alice for this
estimate. The trace norm is the same on transposing the
other side. With $`P=A_j^\dagger A_j`$ we have

```math
\begin{aligned}
  &\left\|\big[(A_j\otimes I)\sigma(A_j^\dagger\otimes I)
                                    \big]^\Gamma\right\|_1^2\\
  &\quad \le\mathop{\mathrm{Tr}}\nolimits (P^2)\,
                  \|\mathrm{ℰ}_g(\sqrt{\rho_j})\|_2^2 .
 \end{aligned}
\quad\text{(1)}
```

In fact apply Schatten Hölder with exponents $`4,2,4`$ to the
sandwich. The outer factors are $`\overline{A_j}\otimes H^{1/4}`$
and its adjoint. Each has fourth power of its fourth norm
equal to $`\mathop{\mathrm{Tr}}\nolimits (P^2)`$. The middle factor is
$`\sigma^\Gamma`$ sandwiched by $`I\otimes H^{-1/4}`$,
using inverses on the support. Its squared Hilbert-Schmidt
norm ignores the transpose. In a purification this weighting
replaces Schmidt amplitudes $`\sqrt{p_i}`$ across Bob versus
Alice and the environment by $`p_i^{1/4}`$. The corresponding
reference matrix is $`\sqrt{\rho_j}`$. The lab and environment
reductions have the same unnormalized purity. This proves
(1) without assuming a flat spectrum.

## The one-pair complementary Gram form

Use $`J(Y)=Y`$ and $`T(Y)=I_4\mathop{\mathrm{Tr}}\nolimits Y`$ on a single four-site
matrix. A juxtaposition such as $`JT`$ means a tensor product on the two
sites. In this calculation $`S`$ labels a split loss and $`D`$ a
same-half loss on one axis. The indices $`t,s`$ are the common
survivor half on the ket and bra. Blocks $`X_{ts}`$ are matrices
on the 16 site labels. We compute
the Gram operator of $`m_f\mathrm{ℰ}_f`$ in the Hilbert–Schmidt inner
product. Its only nonzero block couplings are as follows.

| Row and column block indices | $`+`$ | $`-`$ |
|---|---|---|
| $`(t,t),(t,t)`$ | $`16JJ+32(JT+TJ)+100TT`$ | $`24(JT+TJ)+96TT`$ |
| $`(t,t),(1-t,1-t)`$ | $`81TT`$ | $`0`$ |
| $`(t,1-t),(t,1-t)`$ | $`18JJ`$ | $`18JJ`$ |

To see this, tracing Alice equates her labelled triples on the bra and ket.
For the same half, only $`D,D`$ or $`S,S`$ can match on an axis. The
first gives a six-dimensional identity times the trace. The second gives
an identity on the idle four labels and a map on the active four labels
sending a diagonal unit $`E_{ii}`$ to $`I-E_{ii}`$ and $`E_{ij}`$
to $`E_{ji}`$ for $`i\ne j`$. Their Grams are $`6T`$ and $`4(J+2T)`$.
Between opposite diagonal blocks only $`S,S`$ has shared loss support,
with interchanged idle and active coordinates and cross Gram $`9T`$.
For opposite halves on the bra and ket only $`D,S`$ or $`S,D`$ matches.
Each matrix unit gives three different loss matrix units, disjoint across
the input indices, hence Gram $`3J`$ per axis. The two possible patterns
are orthogonal and contribute $`2\cdot3^2 JJ`$. Their reversed orientations
have disjoint support. These counts give the table including coherence
between the two loss types.

## Tensor bound on the site coordinates

Use local scalar names $`a,b,c,r`$ just in this estimate.
For a positive semidefinite Hilbert–Schmidt operator
$`M=jJJ+k(JT+TJ)+lTT`$ from the table define the three numbers

```math
a=l+k/2+j/16,\qquad b=k/4+j/16,\qquad c=j/16.
```

The diagonal rows have $`(a,b,c)=(117,9,1)`$ and $`(108,6,0)`$.
The other rows have $`(81,0,0)`$ or zero and
$`(18/16,18/16,18/16)`$. Set

```math
r=6/5,\quad \alpha=1/6,\qquad
 C(M)=16^\alpha(a^r+6b^r+9c^r)^{1/r}.
```

For every tensor product of these site operators, and **every** site
matrix $`Y`$, including off-diagonal blocks, the following inequality holds.

```math
\langle Y,(\bigotimes_i M_i)Y\rangle
 \le \prod_i C(M_i) \ \|Y\|_1^{2(1-\alpha)}\|Y\|_2^{2\alpha}.
\quad\text{(2)}
```

Here is the proof. Expand in tensor products $`P`$ of orthogonal unitary
Pauli matrices on the four-dimensional sites (each site can be treated as
two qubits), using coefficients $`y_P=\mathop{\mathrm{Tr}}\nolimits (P^*Y)`$.
On each pair of sites the Hilbert–Schmidt eigenvalues of $`M`$ divided
by $`16`$ are $`a,b,c`$ according as zero, one or two sites carry a
nonidentity factor. Thus the left side is
$`\sum_P w_P |y_P|^2`$, with product weights. Scalar Hölder gives the bound

```math
\left(\sum_P w_P^r |y_P|^2\right)^{1/r}
 (16^n\|Y\|_2^2)^\alpha.
```

To bound the powered sum, its single-pair weights correspond to the operator

```math
16c^r JJ + 4(b^r-c^r)(JT+TJ)+(a^r-2b^r+c^r)TT.
```

All coefficients are nonnegative by the listed values. After tensor
expansion each term is a coefficient times the squared Hilbert–Schmidt
norm of a partial trace of $`Y`$, bounded by $`\|Y\|_1^2`$. This uses
trace-norm contraction of partial trace, also for non-Hermitian matrices
by duality. The coefficients sum to $`a^r+6b^r+9c^r`$ per pair, proving
(2). In particular the numbers 6 and 9 come from the sum of coefficients
in this partial-trace expansion.

## Restoring the common half, including all correlations

Let $`K_f`$ denote $`C(M)`$ on the diagonal row, $`L_f`$ its value on
the middle row and $`O_f`$ its value on the last row. Thus
$`L_+=81\cdot16^{1/6}, L_-=0, O_+=O_-=18`$.
For a positive input $`X`$ on all half bits and sites put

```math
z_t=\|X_{tt}\|_1^{1-\alpha}\|X_{tt}\|_2^\alpha,
 \qquad t\in\{0,1\}^n.
```

Writing $`X_{ts}=F_tF_s^*`$ by factoring $`X`$ gives
$`\|X_{ts}\|_q\le\sqrt{\|X_{tt}\|_q\|X_{ss}\|_q}`$ for $`q=1,2`$
by Schatten Hölder.

For each term of the tensor Gram table let $`D`$ be the positions using
the last row and $`E`$ those using the middle row. These sets are disjoint.
Denote bit flips on a set by superscripts. The coupled blocks are
$`X_{t,t^D}`$ and $`X_{t^E,t^{D\cup E}}`$.
Apply Cauchy–Schwarz for the corresponding positive semidefinite site
operator and then (2). Besides the product of the selected constants,
the resulting factor is at most

```math
\sqrt{z_t z_{t^D}z_{t^E}z_{t^{D\cup E}}}
 \le \tfrac12(z_t z_{t^{D\cup E}} + z_{t^D} z_{t^E}).
```

Summing over $`t`$ equates the two terms on the right. Summing over all
choices of the disjoint sets therefore yields

```math
\left(\prod_i m_{f_i}^2\right)\|\mathrm{ℰ}_g(X)\|_2^2
 \le z^T\left[\bigotimes_i
 \begin{pmatrix}K_{f_i}&L_{f_i}+O_{f_i}\\ L_{f_i}+O_{f_i}&K_{f_i}\end{pmatrix}
 \right]z .
\quad\text{(3)}
```

This estimate leaves the code free to correlate the half bits and all
site coordinates across the entire bank.

Take $`p=12/11`$, so $`1/p=1-\alpha/2`$.
For $`\theta_f=(L_f+O_f)/K_f`$ the bounds below give $`\theta_f<1`$.
For nonnegative $`u,v`$,

```math
u^2+v^2+2\theta_f uv\le h_f (u^p+v^p)^{2/p},\qquad
 h_f=1+\frac{2\theta_f}{12}
     \left(\frac{2\theta_f}{p(2^{11/6}-2)}\right)^{11}.
```

Indeed set the larger argument to one and the smaller to $`x\in[0,1]`$.
Concavity of $`(1+y)^{11/6}-1-y^{11/6}`$ on this interval gives
$`(1+x^p)^{2/p}\ge 1+x^2+(2^{11/6}-2)x^p`$.
Maximizing $`2\theta_f x-(2^{11/6}-2)x^p`$ gives the stated surplus
over one. The inequality tensorizes by induction. Split the vector in
two at the first bit, bound the cross term in the remaining positive
semidefinite product form by Cauchy–Schwarz, and apply the scalar inequality
to the square roots of the two remaining quadratic forms.

Consequently (3) is bounded by $`(\prod_i K_{f_i}h_{f_i})\|z\|_p^2`$.
Ordinary Hölder and the diagonal block bound for the Hilbert–Schmidt
norm give

```math
\|z\|_p\le
 (\sum_t\|X_{tt}\|_1)^{1-\alpha}
 (\sum_t\|X_{tt}\|_2^2)^{\alpha/2}
 \le \|X\|_1^{1-\alpha}\|X\|_2^\alpha.
```

For $`X=\sqrt{\rho_j}`$ the squared norm on the right is
at most $`R_j^{5/6}`$. With
$`G_f=1152 K_f h_f/m_f^2`$ this proves

```math
\|\mathrm{ℰ}_g(\sqrt{\rho_j})\|_2^2
           \le 1152^{-n} G_-^a G_+^b R_j^{5/6}.
\quad\text{(4)}
```

## Charging the whole tree

Let $`F_j`$ count the contribution to the rank-$`K`$ overlap
from a path, including its probability. Multiplying (1)
by $`t_j^2`$, taking square roots and using (4), we obtain

```math
K F_j\le t_j
   \sqrt{G_-^a G_+^b R_j^{5/6}\mathop{\mathrm{Tr}}\nolimits (P_j^2)/1152^n},
 \qquad P_j=A_j^\dagger A_j .
```

Indeed the trace norm after partial transpose cannot increase
through a completely PPT-preserving continuation. The transposed
target is the swap divided by $`K`$. This step includes failure.
For any sublist, $`\sum_j t_j\mathop{\mathrm{Tr}}\nolimits  P_j\le1152^n`$
by completeness on the entire product input. Thus

```math
K\sum_j F_j\le
 \sqrt{G_-^a G_+^b
  \sum_j t_j R_j^{5/6}
             \frac{\mathop{\mathrm{Tr}}\nolimits (P_j^2)}{\mathop{\mathrm{Tr}}\nolimits P_j}} .
\quad\text{(5)}
```

Terms with zero denominator contribute zero. This version
also applies to arbitrary complete separable lists.

For ordinary local operations, $`P_j\le I`$. Let $`\ell_j`$
be the number of transmitted binary digits from Alice on the
path, with speaker and length choices known from the history
or charged as messages. Replacing Alice's answers by fair
guesses, Bob's instruments sum to a trace-nonincreasing
map on any sublist. In particular
$`\sum_j2^{-\ell_j}t_j\le1`$. This follows by summing the
successive conditional Kraus effects in reverse order.
Private Alice outcomes were purified, so each path in
the sum uses only actual messages and Bob's own outcomes.
The cut can occur at different times on different paths.
As usual a path crossing a cut is counted only once.
It follows that (5) is bounded above by

```math
\sqrt{G_-^a G_+^b\max_j\{2^{\ell_j}R_j^{5/6}\}} .
```

For a final cut let Bob already output his target register,
including any classical corrections and the trace over his
unused systems. Thus $`\mathop{\mathrm{rank}}\nolimits B_j\le K`$, even
if the retained Alice system is much larger. This is why
the communication bound at the output is independent of
any assumption on earlier memory. A discarded local
environment cannot be reintroduced into Bob's later
quantum processing.

The [integer checks](../checks/weighted.py) give upper
bounds $`(232.003,0.632,1.004)`$ on $`(K_+,\theta_+,h_+)`$,
and $`(197.766,0.092,1.000001)`$ for the minus flag. With
these numbers

```math
(5\log_2 G_++4\log_2 G_-)/9 < 3.23121 .
```

Use typical public frequencies, with overlap one as the
upper bound on the exponentially rare exceptions. This proves
the asserted rate inequality. If the full protocol has
overlap approaching one, the probability on a sublist
exceeds its overlap mass by at most the total infidelity.
Consequently a sublist whose overlap tends to zero has
vanishing probability in such a protocol.

The result concerns post-measurement memory and communication,
not an assumed price per classical bit in the capacity
definition. For an attainable bank rate $`Y`$ the corresponding
first-order contribution is $`3Y/16`$ as in
[the pooling law](halves.md#transcript-and-rate).
The bound applies with count-zero blocks discarded and other
counts processed separately. Granting the rare extra blocks
at the end costs their bounded logarithmic dimensions, of
order $`v^2`$ per physical use. This bound gives no rate guarantee from the number of messages alone.
