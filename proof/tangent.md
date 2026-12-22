# A four-rotation certificate at every block length

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md)

**Result on the [test channel](originals.md).** After alignment, four
controlled collective rotations suffice for full trace error under
0.0155 before synthesis, for **every** $`N\ge1`$. Including both basis
changes and synthesis one can keep the full error below 0.016 with
$`O(\sqrt N\log^2(N+2))`$ ebits. For example at and beyond $`2^{67}`$
sites the conservative bill below is at most $`N/20`$. The bound is
specific to this family and fixed error. This circuit alone does not
give arbitrarily small error. See [the general proof](finite.md)
and [the limiting argument](limit.md) for that quantifier.

The idea is to match the two row and column purifications to first
order, then check **all** the unmatched orders. The small generators
come from the tangent matrices. The search tested both orders of
the two planes, split rotations, omissions and permutations. The simple
order below worked well enough to certify. This is a construction
on this test family, with no claim of optimal gate count.

## The actual operations

Put $`s=\mathop{\mathrm{diag}}\nolimits(2,1,1)/\sqrt6`$, $`s_i(t)=\sqrt{D_0+tG_i}`$
and solve $`s z_i+z_i s=G_i`$. Here the $`G_i`$ are the **transposed**
environment derivatives from the [physical computation](experiment.md).
In label order 1, 2, 3 take the real orthonormal basis

```math
 \begin{gathered}
 p=(\sqrt2,\sqrt2,1)/\sqrt5, \\
 u=(1,-1,0)/\sqrt2, \\
 v=(1,1,-2\sqrt2)/\sqrt{10}.
 \end{gathered}
```

The entries of $`p`$ here are amplitudes. For $`w=v,u`$ in that order,
put $`a=|w\rangle\langle p|`$ and
$`C_w=\sum_i p_i w_i z_i s^{-1}`$ with these amplitude entries.
The order of the two pairs $`(L,B)`$ in each plane is

```math
 \begin{gathered}
 \left(a+a^\dagger,\frac{C_w-C_w^\dagger}{2i}\right), \\
 \left(-i(a-a^\dagger),\frac{C_w+C_w^\dagger}{2}\right).
 \end{gathered}
```

For each pair apply

```math
 \begin{gathered}
 \sum_{\lambda=-1,0,1}\Pi_\lambda(L)\otimes
                   (e^{it\lambda B})^{\otimes N},
 \\
 t=N^{-1/2}.
 \end{gathered} \quad\text{(20)}
```

The label is at Alice. The site action is extended through $`V_0`$ as
in [the alignment](finite.md#alignment-in-the-laboratories). Each
$`B`$ is centered against $`s^2`$ since $`\mathop{\mathrm{tr}}\nolimits s z_i=0`$.
Differentiating in the two generators gives in the $`w`$ direction
the desired $`C_w s=\sum_i p_i w_i z_i`$. This explains the
anti-Hermitian part of $`C_w`$ and the order of $`s^{-1}`$. Centering
the full product by an arbitrary scalar phase would spoil the
comparison between labels.

After undoing the sampled basis and forgetting the sample, attach
$`p`$ locally, apply the four gates with product $`U`$ and restore
the basis controlled on the new label. To bound its error let
$`S`$ be the coefficient matrix of the aligned source with blocks
$`S_{ji}=p_j p_i s_i(t)^{\otimes N}`$. Then $`S^\dagger`$ purifies
the aligned target. The comparison is between $`X=US`$ and
$`X^\dagger=S^\dagger U^\dagger`$, so only the first action needs
implementation. The entire pure vector discrepancy squared is

```math
 \begin{gathered}
 E_N=\|X-X^\dagger\|_2^2\\
 =2-2\mathop{\mathrm{Re}}\nolimits\mathop{\mathrm{tr}}\nolimits X^2 .
 \end{gathered} \quad\text{(21)}
```

The resulting trace error is at most $`2\sqrt{E_N}`$. No test against
a nonphysical environment is being used to *reject* a conversion.

## A finite sum covering all sizes

Expand (20) along the successive spectral choices. Let $`a_k`$ be
the product of the four label projectors applied to $`p`$, and
$`U_k(t)`$ the corresponding ordered product on **one site**. There
are 20 paths. The first two gates each choose a sign. In the new
plane either both choose signs or both are zero, since the two
zero spaces within a plane agree. Use
$`\Pi_\pm=(L^2\pm L)/2`$ and $`\Pi_0=I-L^2`$.
For $`k,l`$ paths and $`i,j`$ original labels, define

```math
 \begin{gathered}
 c_{ki,lj}=a_k[j]a_l[i]p_i p_j, \\
 F_{ki,lj}(t)=\mathop{\mathrm{tr}}\nolimits[U_k(t)s_i(t)U_l(t)s_j(t)] .
 \end{gathered}
```

Multiplying the two blocks of $`X`$ gives
$`\mathop{\mathrm{tr}}\nolimits X^2=\sum c_{ki,lj} F_{ki,lj}(t)^N`$.
There is **no conjugation** in this product. Every $`F`$ has constant
one and linear term zero by centering. The sum of $`|c|`$ is at most
20 since $`\sum_k\|a_k\|^2=1`$ and $`\|p\|=1`$.
Compute the analytic series $`P_F(t)=\exp(\log(F(t))/t^2)`$ about
zero. At $`t=1/\sqrt N`$ it gives exactly $`F(t)^N`$.

For an absolute tail bound take the sum of coefficient norms weighted
by $`R^k`$, $`R=3/2`$, using operator norm for unitary factors and
Hilbert–Schmidt norm for square roots. This norm of a series is
submultiplicative when the underlying norms are. The trace of two
Hilbert–Schmidt factors is bounded by the product of their norms.

* The four site generator norms are at most $`0.010,0.051,0.022,0.146`$
  respectively. The checker bounds the fourth power by its
  Hilbert–Schmidt norm. Use $`g=0.23`$ for their sum. Each unitary
  path has majorant $`e^{g x}`$.
* $`\|z_i\|_2\le0.093`$. If $`s_i(t)=s+\sum_{k\ge1} S_{ik}t^k`$,
  then for $`k\ge2`$ solve
  $`s S_{ik}+S_{ik}s=-\sum_{j=1}^{k-1}S_{ij}S_{i,k-j}`$.
  The inverse norm is at most $`1/0.816`$ from $`2/\sqrt6`$.
  Use the nonnegative series $`b(x)=0.093x+b(x)^2/0.816`$
  with zero constant. At $`R`$ its partial sums are bounded by
  0.179, a supersolution. This follows also by iterating from zero.
  The convergent Hermitian root equals the positive root for real
  $`0\le t\le1`$ since $`0.179<1/\sqrt6`$.
* For $`F-1`$ retain orders two and above in
  $`(1+b(x))^2 e^{2g x}`$. Since $`e^{0.69}<2`$, the weighted sum is
  below $`2(1.179)^2-1-3(0.093+0.23)`$, which equals $`0.811082<0.82`$.
  The log series consequently converges absolutely. The weighted
  norm of $`P_F`$ is at most
  $`(1-0.82)^{-1/R^2}<3`$ after dividing by $`t^2`$ and exponentiating.
  Thus beyond degree 48, for **every** $`t\in[0,1]`$, the uncertainty
  in (21) from all 3,600 terms is bounded by
  $`2\cdot20\cdot3(2/3)^{49}<3\cdot10^{-7}`$.

The [integer checker](../checks/enclose.py) encloses the coefficients of (21)
through degree 48. It constructs the roots and ordered exponentials
through degree 50, then uses $`F'=F(\log F)'`$ and
$`P_F'=P_F(\log F/t^2)'`$. For the constant term of $`P_F`$ it verifies
$`|[t^2]\log F|<1/5`$ and uses the degree-20 exponential polynomial.
Its tail is below $`2(1/5)^{21}/21!<2^{-50}`$.
The summed absolute coefficient upper bound is exactly
$`65434889818/1125899906842624<0.000059`$ in the recorded run.
Add the tail to get $`E_N<0.000060`$. The constant coefficient of
(21) is strictly between 0.000020 and 0.000021, a check against
mistaking the assigned comparison for an exact asymptotic match.

## Arithmetic and cost

From the repository root, `python3 -B checks/replay.py` runs both
programs with the [one-thread settings](../checks/README.md).
The first uses integer centers in units $`1/Q`$, $`Q=2^{50}`$, and a
uniform integer radius per array. Radicals start from an integer
square root and radius one. Multiplication of two real centers uses
$`\lfloor xy/Q\rfloor`$ via signed high and unsigned low 25-bit limbs.
This formula also handles negative entries by floor division.
Complex products add four units to the rounded-up propagated radius
$`(m_1 e_2+e_1 m_2+e_1 e_2)/Q`$, where $`m_i`$ bounds the center's
taxicab norm in integer units and $`e_i`$ is the radius. Division by
an integer adds two units after rounding the radius up. Addition,
permutation, conjugation and sign changes are exact on centers.

Each center has taxicab norm at most $`64Q`$ before an operation.
High limbs have modulus at most $`2^{31}`$, so high products fit at
$`2^{62}`$ and the two cross products plus carry fit below $`2^{58}`$.
A complex product has total absolute integer output at most
$`(64Q)^2/Q+4=2^{62}+4`$, including rounding. Addition costs at
most $`128Q`$. Thus the signed 64-bit intermediates and radius checks
are safe. All radii and final totals use Python integers. The
literals converted from real or complex arrays are small Gaussian
integers and are checked as such. The checker uses no numerical
eigensolver, transcendental evaluation or floating matrix products.

For $`N<256`$ one may teleport Bob's entire block to Alice and back,
using $`2\lceil N\log_2 3\rceil`$ ebits. At these sizes the alignment
exists too. In fact $`Y_i=F_i V_0s`$ with the invertible positive
filter $`F_i=(\sqrt{3\zeta_i})^{\mathrm{𝖳}}\otimes I_B`$. Thus
$`V_0^\dagger V_i=V_0^\dagger F_i V_0s s_i^{-1}`$ is invertible
and the polar completion is
well-defined. Equivalently just complete both isometries to bases
when using the central implementation.

For $`N\ge256`$ use (1) with $`d=7/96`$, $`a=0.089`$ and $`y=0.27`$.
The last two bounds follow by direct Frobenius norms of $`G_i`$
and $`\|H_i\|_2/\sqrt{1/3}`$. Then $`b<4`$. Take $`\kappa=16`$,
$`G=6`$, $`B_*=65`$ in (12). The full error added is at most
$`12G B_* N^{-11/2}<10^{-8}`$. The deterministic bill is bounded
by $`121680\sqrt N\log_2^2(N+2)`$, below $`N/20`$ from $`2^{67}`$
by (14). At any size one may take the cheaper of this implementation
when applicable and central teleportation. No entanglement is
recovered or borrowed in these bounds.

[The direct replay](../checks/short.py) forms all four gates from the physical
derivatives without the 20-path expansion and checks (21) in the
actual embedding. The full errors for one through four sites were
0.004417305, 0.004833123, 0.004929439 and 0.004940317. Omitting the
last rotation gave errors over 0.14. These numerical checks share
the alignment and gate choice with the certificate. Their role is
to expose indexing, sign or normalization mistakes.
