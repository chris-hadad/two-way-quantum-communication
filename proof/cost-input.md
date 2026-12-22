# Two questions about entanglement cost

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md)

[The fixed-accuracy solution](cost.md) · [The vanishing-error solution](coefficient.md)

All dimensions are finite, operations in each lab and two-way classical
communication are free. Count the maximum number of initial shared
Bell pairs over all branches. No catalysts or other nonlocal resources.
Use the full trace norm on the normalized output with all failures.

**Implementation question.** For fixed integer $`G`$ consider $`G`$ layers of
controlled products interleaved with arbitrary local gates. Each layer
is $`\sum_\ell|\ell\rangle\langle\ell|\otimes V_{\ell,N}^{\otimes N}`$
with a possibly growing control alphabet at Alice. Each site is split
between Alice and Bob. Bob's part has fixed dimension $`d_B`$.
The site unitaries have Hermitian generators $`V_{\ell,N}= \exp(i H_{\ell,N}/\sqrt N)`$ with $`\|H_{\ell,N}\|\le C`$ uniformly.
Can one implement the entire circuit on arbitrary referenced inputs
with vanishing error and $`O(\sqrt N)`$ ebits? Give an effective bound
including the stock on every branch.

**State question.** The channel sends the qubit $`D`$ to Bob and loses the
qutrit $`F`$ to an inaccessible environment. Its isometry sends
$`|d,f\rangle`$ to $`|d\rangle_B|f\rangle_E`$.
Use the qubit and qutrit densities
$`\tau_D=\mathop{\mathrm{diag}}\nolimits(3/4,1/4)`$ and
$`\tau_F=\mathop{\mathrm{diag}}\nolimits(2/3,1/6,1/6)`$. Set $`Z=\mathop{\mathrm{diag}}\nolimits(4,-4)`$,
$`t=1/\sqrt N`$, $`N\ge1024`$ and

```math
 \begin{gathered}
 H_1=\tfrac1{16}\begin{pmatrix}0&1&0\\1&1&i\\0&-i&-1\end{pmatrix},
  \\
 H_3=\tfrac1{16}\begin{pmatrix}0&0&i\\0&0&1\\-i&1&0\end{pmatrix}.
 \end{gathered}
```

Study the following two families. Use each independently.

1. Use $`(\tau_D\pm t Z)\otimes\tau_F`$ with probability $`31/64`$
   each and $`\tau_D\otimes(\tau_F+t H_j)`$ for $`j=1,3`$ with
   probability $`1/64`$ each.
2. Use $`(\tau_D+t Z)\otimes\tau_F+(t/2)\tau_D\otimes H_1`$ and
   $`(\tau_D-t Z)\otimes\tau_F+(t/2)\tau_D\otimes H_3`$ with
   probability $`1/2`$ each.

For any of the listed densities $`\zeta_i`$, Alice holds the purifying
copy $`A'`$ of $`DF`$. Define
$`\psi_i=\sum_{a,x}(\sqrt{\zeta_i})_{xa}|a\rangle_{A'}|x\rangle_{BE}`$
in the stated computational basis. The source is one public classical
draw $`i`$ with $`(\mathop{\mathrm{Tr}}\nolimits_E|\psi_i\rangle\langle\psi_i|)^{\otimes N}`$.
The target is the reduction to Alice's new label, $`A'^N`$ and Bob's
$`B^N`$ of $`\sum_i\sqrt{p_i}|i\rangle\psi_i^{\otimes N}`$. The old
index can be discarded. At full error $`1/20`$, can any LOCC
implementation have $`o(\sqrt N)`$ initial extra Bell pairs? Check
degeneracy and noncommutation on the induced environment matrices.
This is a question about converting an already supplied public draw.
