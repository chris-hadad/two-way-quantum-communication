# Two separated laboratories

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md)

[Test the cutoff](experiment.md) · [The short circuit](tangent.md)

All vector bases start at zero, except the three cases indexed by $`i=1,2,3`$.
Let $`A,A',B,E`$ be qutrits. Alice holds $`A'`$, Bob holds $`B`$ and neither
can access $`E`$. The channel is the partial trace over $`E`$ after

```math
 \begin{gathered}
 V|0\rangle=|00\rangle_{BE}, \\
 V|j\rangle=(|j0\rangle+|0j\rangle)_{BE}/\sqrt2\quad(j=1,2).
 \end{gathered}
```

Use the fixed input $`\tau=I/3`$, probabilities $`(2/5,2/5,1/5)`$ and
$`\zeta_i=\tau+tH_i`$, $`t=1/\sqrt N`$, where

```math
 \begin{gathered}
 H_1=\frac1{16}\begin{pmatrix}0&1&0\\1&1&i\\0&-i&-1\end{pmatrix},
  \\
 H_2=-H_1, \\
 H_3=\frac1{16}\begin{pmatrix}0&0&i\\0&0&1\\-i&1&0\end{pmatrix}.
 \end{gathered}
```

Here the $`i`$ inside matrices denotes the imaginary unit. With the positive
square root define

```math
 \begin{gathered}
 \psi_i=\sum_{a,x=0}^2(\sqrt{\zeta_i})_{xa}|a\rangle_{A'} V|x\rangle, \\
 \Omega_i=\mathop{\mathrm{Tr}}\nolimits_E|\psi_i\rangle\langle\psi_i|.
 \end{gathered}
```

The input is a **public classical** draw of $`i`$ with $`N`$ copies of
$`\Omega_i`$ split as above. The output sought is the density on Alice's
new label and all $`N`$ pairs obtained from

```math
 \sum_i\sqrt{p_i}|i\rangle_{\rm Alice}\psi_i^{\otimes N}
```

by tracing out all $`E`$. Equivalently one can purify the input mixture by
putting a copy of the public index in an inaccessible orthogonal register.
No preservation of the old index or of its correlations is requested.
Use local operations, unlimited two-way classical communication and a
counted supply of shared Bell pairs. Count the maximum initial supply,
including all failed branches. Use the full trace norm on normalized
outputs, without the factor $`1/2`$.

Can the error and the number of extra ebits per site both tend to zero?
Seek an effective threshold for every fixed accuracy. Consider also
arbitrary fixed finite-dimensional channels, $`\tau>0`$ on its support,
any fixed finite probability list and any fixed traceless Hermitian
directions there with eventually positive inputs. The resource is a state.
No output on inaccessible registers or uniform simulation of arbitrary
channel inputs is required.
