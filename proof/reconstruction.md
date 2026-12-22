# Three ways a proof can go wrong

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md)

The [capacity proof](README.md) needs a good input, a faithful
reference and an affordable operation on the two laboratories.
Here are ways to check each requirement. The first two examples
are also in [the physical controls](../checks/controls.py).

## Why optimizing matters

Consider the subspace example of [Das, Bäuml and Horodecki,
Proposition S15(a)](https://arxiv.org/html/2612.02372v1#S9.SS3).
A four-level input has a noiseless qubit on levels 0 and 1.
Levels 2 and 3 go to an orthogonal erasure flag 4. Use Kraus
operators

```math
 |0\rangle\langle0|+|1\rangle\langle1|,\qquad
 |4\rangle\langle2|,\qquad |4\rangle\langle3|.
```

The two separate lost branches remove the coherence between
levels 2 and 3. Sending half of a four-dimensional maximally
entangled pair gives the **normalized Choi state**, the result
of probing the whole input space with equal weights. With
probability one half Bob can identify an intact Bell pair.
Otherwise the output is separable. One half ebit is exact.
The state can also be prepared from random flags and Bell
pairs only for the successes, allowing sublinear slack in a
long run for the binomial fluctuation.

Give the input density entries $`(1/2,1/2,0,0)`$ instead. One Bell
pair arrives every time. One ebit is an upper bound even with
feedback. Alice can measure good versus erased locally, teleport
one qubit in the good case and ask Bob to prepare the flag
otherwise. This simulates the channel including its action on
a reference.

On a four-dimensional erasure channel with transmission
probability $`1/4`$, success is independent of the input and gives
up to two ebits. Its Choi rate and its capacity are both one half.
The two examples have the same Choi distillation rate and different
capacities. Any attempt to remove the optimization must account
for this pair.

## Why checking the receiver alone fails

Use Pauli matrices $`I,X,Y,Z`$ with weights $`(.45,.25,.25,.05)`$ and
give Bob the four-dimensional output of the **complement** of
that Pauli channel. Its Kraus entries are
$`(K_j)_{\alpha a}=\sqrt{p_\alpha}(\sigma_\alpha)_{ja}`$.
Use the purification of $`\tau=\mathop{\mathrm{diag}}\nolimits(.87,.13)`$
in its given basis. If Alice dephases her input in that basis
before transmission, each individual marginal remains unchanged.
The joint trace norm of the discrepancy is about 0.672607.
A receiver-only test would miss the lost reference coherence.

The small routing diagnostic uses one input, two correlated
padding systems and all six permutations. With $`a=.87,b=.13`$ and
centered coordinate variance $`b/72`$, the covariance is

```math
 \begin{gathered}
 C=\frac{b}{72}\bigg[
 \frac{\sqrt{ab}}2(X\otimes X+Y\otimes Y)\\
 {}+ab Z\otimes Z\bigg].
 \end{gathered}
```

Use $`\tau^{\otimes2}+C`$ for the padding and
$`\tau^{\otimes3}+(2/3)^2\sum_{i<j}C_{ij}\otimes\tau_{\rm rest}`$
for the program marginal, placing each factor at its indicated
sites. [The direct check](../checks/controls.py) traces out unused
ports before applying the channel. [A second implementation](../checks/check_routing.py)
uses quadrature and transmits every port. The joint routing error
is about 0.513804 in both calculations, within a loose small-block
bound of 0.821486. Routing the ideal vector to the wrong port gives
about 0.836074. Both implementations assume the same alignment.
These numbers are controls for the mechanism, well outside the
regime of a practical high-fidelity simulator.

A different mistake would be to project onto one specific Bell
outcome and quote the conditional fidelity. That branch is exact,
with probability $`1/4`$. Comparing with certain success and keeping
an orthogonal failure flag gives full trace error $`3/2`$.

## Why the order in a polar decomposition matters

The [clock argument](finite.md) and the [limit argument](limit.md)
handle the same central step differently. A separate internal
derivation also gave a useful finite test without either clock
shifts or a limiting oscillator. Here is the part that can be
checked directly on the qutrits.

In the notation of (2), write $`T=D_0^{\otimes N}`$,
$`R=A T^{-1/2}`$ and $`B=R^\dagger R`$. Work on the common support.
Taking the polar factor of $`R`$ alone can be wrong, since $`B`$
and $`T`$ may not commute. To recover the polar factor of $`A`$,
multiply $`R`$ on the right by

```math
 \sqrt T(\sqrt T B\sqrt T)^{-1/2}.
```

For $`b>\|B\|`$ put $`C=I-B/b`$. Use the inverse square-root integral,
factoring $`\sqrt T`$ from both sides of the resolvent. The correction
equals

```math
 \frac{2}{\pi\sqrt b}\int_0^\infty
         (I-C+s^2T^{-1})^{-1}T^{-1/2}\,ds.
```

With $`D_s=(I+s^2T^{-1})^{-1}`$ the inverse is the convergent
sum $`\sum_{k\ge0}(D_s C)^k D_s`$. On the column with $`T`$-eigenvalue
$`w`$, substitute $`s=\sqrt w\tan\theta`$. The rightmost
$`D_sT^{-1/2}`$ cancels the Jacobian on that column. Each remaining
factor $`D_s C`$ has norm at most $`\|C\|<1`$. This explains both the
order of the factors and the angular quadrature in
[the cross-check](../checks/crosscheck.py).

At one and two sites, the identity term plus 24 corrections and
128 midpoints per column agree
with the dense correction to less than $`2.1\times10^{-15}`$ in
Hilbert–Schmidt norm on the tested build. Omitting the correction
changes the full output by about 0.004427 and 0.005123. These
disprove a proposed exact identity numerically, yet both would
pass a tolerance of 0.05. The calculation checks an algebraic step.
It supplies no distributed implementation for large blocks.

The separate derivation's implementation used small-angle gates,
random signs and angle doubling. A later refinement led to the
[explicit stock bound](cost.md#initial-stock-and-normalized-error).
The reconstructions share the physical convention for inaccessible
registers and the need to control an entire ideal reference.
The [contribution record](../PROVENANCE.md) explains their
independence and limits.
