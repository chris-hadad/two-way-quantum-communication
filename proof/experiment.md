# When a single observable misses an error

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md)

For the [qutrit experiment](originals.md) compare an absolute cutoff
of $`1/8`$ against an error tolerance of $`1/20`$ on the whole state. A
single observable would let the cutoff pass at three sites. The full
trace norm rules it out. The lower bounds below are analytic.

## Admission and sensitivity

Every $`H_i`$ has norm at most $`3/16`$ by absolute row sums, so every
input is at least $`(7/48)I`$ already for $`N=1`$. The three Kraus
operators are $`\mathop{\mathrm{diag}}\nolimits(1,1/\sqrt2,1/\sqrt2)`$ and
$`|0\rangle\langle j|/\sqrt2`$, $`j=1,2`$. They are independent and
the environment is minimal. The physical complementary map equals
the channel by swap symmetry. In the coefficient convention take
its **transpose**. Write $`D_i=D_0+tG_i`$. Direct substitution gives

```math
 \begin{gathered}
 D_0=\mathop{\mathrm{diag}}\nolimits(2/3,1/6,1/6), \\
 16G_1=
 \begin{pmatrix}
 0&1/\sqrt2&0\\1/\sqrt2&1/2&-i/2\\0&i/2&-1/2
 \end{pmatrix},
  \\
 G_2=-G_1 .
 \end{gathered}
```

The bottom block is nonscalar and the top coupling nonzero.
$`[D_1,D_2]=-2t[D_0,G_1]\ne0`$ for every finite $`N`$.
The third direction has bottom off-diagonals $`1/32`$ real and a
pure imaginary top coupling to the other level. Its compression
and that of $`G_1`$ do not commute even inside the tie. All weights
are positive. We may take $`d=7/96`$ by applying the complement
to $`(7/48)I`$. The three values of
$`\mathop{\mathrm{tr}}\nolimits G_i^2 D_0^{-1}`$ are $`39/1024,39/1024,27/1024`$.

Let $`X,Y`$ be the real and imaginary Pauli quadratures on labels
1 and 2, zero otherwise, tensored with the identity on all pairs.
With $`Y_{12}=-i`$ in the label Pauli matrix, the pair of expectations
is $`\langle X\rangle+i\langle Y\rangle=2\mathop{\mathrm{tr}}\nolimits\rho_{21}`$,
the conjugate of the 1,2 block signal. For the ideal state the complex signal is real and equals

```math
 \begin{gathered}
 2\sqrt{p_1p_2}\mathop{\mathrm{tr}}\nolimits[(Y_1Y_2^\dagger)^{\otimes N}]
 \\
 =\tfrac45\left(\tfrac13\mathop{\mathrm{tr}}\nolimits
             \sqrt{I-9H_1^2/N}\right)^N
 \\
 \ge\tfrac45(1-9/(128N))^N\ge119/160 .
 \end{gathered}
```

The channel isometry cancels under the trace. The two inputs commute
because their deviations are opposite about a scalar, even though
the induced environment matrices do not. Use $`\sqrt{1-z}\ge1-z`$,
$`\mathop{\mathrm{tr}}\nolimits H_1^2=6/256`$ and Bernoulli's inequality.
The real signal is positive, the imaginary one zero. Complete
label dephasing gives both zero. The certified contrast exceeds
$`1/20`$ with zero numerical uncertainty. Direct values at one through
three sites are about 0.771089, 0.771747 and 0.771957. Any proposed
physical implementation has to pass on the entire normalized state.

## How to read the finite circuits

The exact dense polar is a reference. Teleporting the entire Bob block
to Alice and back would implement that reference for at most
$`2\lceil N\log_2 3\rceil`$ ebits, a linear **upper** bound. On the
same states cut singular values of $`A`$ below $`1/8`$ and always replace
a failure with label 3. For example every direction is lost at all
large enough sizes since
$`\|A\|\le(\max_i\|D_i\|)^{N/2}\le(1-2d)^{N/2}`$.
The actual output then has zero witness, a certified physical
rejection. The same conclusion holds for the uncut polar with
its output label dephased. This says nothing against a relative test.

For the [finite walk](finite.md) project **after** uncomputation onto
returned uniform clock, initialized work and nonzero signal labels.
On success restore the controlled basis. On failure output label 3
and a product of local states orthogonal to the label-3 range.
At each site Bob takes $`|1\rangle`$ and Alice any unit vector
orthogonal to the transpose of row 1 of $`\sqrt{\zeta_3}`$.
Only environment column zero could have nonzero overlap, and that
choice kills it. This branch costs no ebits. The operation preserves
trace and the ideal target. In the compressed calculation add the
entire failed mass to the trace norm of the success-block difference.
Never normalize by the probability of success.

### A small rejection with no floating-point premise

At $`N=3`$ write $`M=A^\dagger A`$ in (2) and let $`P`$ project onto
levels 1 and 2 of the environment copy. Compress to $`P^{\otimes3}`$.
All three compressed one-site norms are bounded by
$`1/6+1/(16\sqrt6)<1/4`$. Thus at least eight eigenvalues of $`M`$
lie strictly below $`1/64`$ by the min-max principle. Put
$`X=D_0^{-1/2}G_1D_0^{-1/2}`$. Directly
$`\mathop{\mathrm{tr}}\nolimits X^2=45/256`$. The average of the first two
whitened products is $`I+\frac13\sum_{j<k}X_jX_k`$.
The sum is at least $`-\|X\|^2I`$, since its three arguments are
commuting and the minimum of $`xy+xz+yz`$ on the scalar cube is
attained at a vertex. Dropping just the third positive product gives

```math
 \lambda_{\min}(M)\ge \frac45(1-15/256)\frac1{216}.
```

The deleted mass is at least eight times this value. The successful
state omits exactly that spectral part of the target, and failure
puts the same mass in an orthogonal output. Full error therefore
exceeds $`0.0557>1/20`$. The numerical error is 0.074012157.
The real signal difference is only about 0.02837, so *passing that
one witness* would miss a real violation. The complete dephasing
contrast remains sensitive at the earlier analytic threshold.

## Testing the walk, including a repair

[The physical check](../checks/physical.py) reconstructs the Kraus branches
and the coefficient matrices separately. It checks that the polar
basis maps are unitary and restore every physical column. The
block isometry $`\bigoplus_i V_i^{\otimes N}`$ preserves trace norm,
so on its range we can subtract the complete canonical densities.
For the observable, use the cross matrix
$`(V_2^\dagger V_1)^{\otimes N}`$ to trace the 1,2 block.
At one and two sites the script also forms the uncompressed
reference-output density.

[The walk check](../checks/walk.py) implements the physically ordered product
(11). For a small comparison it runs the entire phase register,
walk, sign, inverse and final work projection, once on exact
frequencies and once on rounded shifts. It compares the result
with a separate compression of the same circuit. Two reductions make
that calculation small.

* In (9) the new signal compression has blocks given by (4) with
  the filters on the **local clock**, bracketing the Fourier
  multiplier (11). The multiplier's position kernel is circulant.
  Only entries with both times in the same bin survive. All bins
  have identical diagonal blocks. Uniform initial and final clock
  therefore reduce the calculation to one bin, including division
  by its number of mesh points.
* On a walk eigenphase $`\phi`$ the returned phase-register amplitude
  is $`\sum_j s_j|\sum_{k<T}e^{ik(\phi-2\pi j/T)}|^2/T^2`$,
  with $`s_j`$ the chosen sign. On the signal subspace average over
  the two conjugate phases. This gives the cosine polynomial with
  coefficients $`2(1-l/T)\mathop{\mathrm{Re}}\nolimits(\widehat s_l)/T`$
  for $`l>0`$ using the unnormalized discrete Fourier transform.
  Express $`\cos(l\phi)`$ by Chebyshev polynomials in $`\cos\phi`$.
  Only odd terms connect input to output. Apply that odd polynomial
  to the singular values of the off-diagonal block. The final
  success map $`K`$ includes returning every auxiliary register.
  Full failure mass is still charged.

The diagnostic parameters are $`W=4`$, $`J=4`$ mesh subdivisions per
unit, circumference 16 and $`T=8192`$ phase values. These small
parameters were selected for numerical inspection. They do not
satisfy the very conservative large-block threshold. Aligning a
grid point with the edge leaves a zero filter on a fraction $`1/16`$
of the initial clock. Raising $`T`$ alone does not cure that loss.
Using the midpoints helps. Widths 4, 6, 8, 10, 12 and 14 and
subdivisions from 2 to 5 were explored on subsets of the sizes.
At width 4 even the midpoint, $`J=4,T=262144`$ gave about 0.090
error at three sites.

For the actual repair, include a local bit so the good amplitude is
$`K/2`$, then apply one amplitude-amplification step using the distinct
initial and good projectors on Alice's registers. If $`U`$ is the
padded walk, its block $`QUP`$ is $`K/2`$. The same multiplication as
in (12) gives

```math
 \begin{gathered}
 Q[-U(I-2P)U^\dagger(I-2Q)U]P \\
 =3K/2-KK^\dagger K/2
 \end{gathered}
```

 on those
subspaces. Test success only at the end and always give the stated
failure output otherwise. This uses three complete walk circuits,
including an inverse. The analytic all-large-$`N`$ proof uses the
original circuit and does not need this repair.

| Sites | Dense full error | Dephased | Grid edge | Midpoint | Repaired | Failure mass, repaired | Reversed factors, repaired |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | $`<10^{-13}`$ | 1.280840 | 0.284829 | 0.081120 | 0.025226 | 0.001947 | 0.078070 |
| 2 | $`<10^{-13}`$ | 1.281008 | 0.288925 | 0.090673 | 0.022778 | 0.002223 | 0.067124 |
| 3 | $`<10^{-13}`$ | 1.281062 | 0.292472 | 0.102780 | 0.023547 | 0.002616 | 0.065767 |

Both quadratures are computed. On the one-site repair the physical
Pauli $`Y`$ expectation is $`-0.000280546`$ by direct matrix multiplication.
Reversing the factors of (11)
again appears acceptable to the selected witness at this tolerance.
The whole-output discrepancy discriminates. These are double-precision
evaluations of specified operations. Only the separate integer and
analytic bounds give certificates.
Agreement checks use absolute tolerance $`2\cdot10^{-11}`$.
The rigorous conclusions are the analytic sensitivity and cutoff
rejection, [the dimension-independent estimates](finite.md) at
their stated thresholds and the [separate short circuit](tangent.md)
on this family.

### Identical resource convention

At the three sizes, the largest one-site principal log norms multiplied
by $`N`$ were respectively 0.11558224, 0.15897572, 0.19287949 for
alignment and 2.10418498, 2.77206961, 3.29516795 for the relative
products. Instead of assuming exact eigenangle computations we scale
each site by $`22/7>\pi`$, giving coefficient norm $`\alpha=22N/7`$,
$`s=\lceil44N/7\rceil`$. In (12) use $`G=2+12(T-1)`$ for the repaired
circuit. The deterministic Taylor allowances are 247,700,880,
736,025,472 and 1,255,017,792 ebits. With
$`\tau=2/(2^{k+1}(k+1)!)`$ bounding the Taylor tail, the added full
error is at most $`2Gs\sqrt{15\tau}`$, under $`7.3\cdot10^{-7}`$
in all three cases. The simulation computes the intended products
and adds that allowance. It does not physically run teleportation.

At these tiny sizes central teleportation of Bob's input block and
returning the output costs just 4, 8 and 10 ebits respectively, for
**any** of the three circuits. Use that if implementing them there.
The large Taylor prices are feasible upper bounds in the resource
model only. They cannot be used to estimate necessary entanglement.
For the short circuit the same two alignments and four other products
are counted once. [The improved stock bound](cost.md) gives a
square-root price at fixed accuracy, with no omitted overflow branch.
