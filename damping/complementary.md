# Two approaches to damping probes and sector extraction

[Research home](../README.md) · [Amplitude damping](README.md) · [Damping rates and assisted operations](../contents.md#damping-rates-and-assisted-operations) · [Checks](../checks/README.md)

For [v3, including the circuit formula and half-survival update](../REFERENCES.md#recent-half-survival-results), see the [protocol comparison](half-survival.md). The discussion below uses v2.

The [13 December revision](https://arxiv.org/abs/2611.29650v2)
of Stefano Pirandola's preprint on amplitude damping
adds results closely related to this repository.
Read [Section VI](https://arxiv.org/html/2611.29650v2#S6)
and [Appendix I](https://arxiv.org/html/2611.29650v2#A9)
alongside the [general channel argument](../proof/conversion.md)
and [count-sector construction](sector.md). The original
[sector simulation and upper curve](https://arxiv.org/html/2611.29650v1)
are due to Pirandola. We use survival probability v,
equal to one minus the damping probability in the paper.

## What the probe argument needs

For ordinary qubit damping, equation (46) of v2 reduces
the quantum communication rate to a maximum over two-qubit
probes with one excited-state population. The result
includes an average input constraint. Under ordinary
local operations with classical communication, joint
distillation of the resulting probe outputs remains
to be optimized. With no population constraint this
matches the [damping consequence](README.md#why-a-quantum-high-loss-coefficient-exists)
of the general claim studied here.

The proofs ask for different error controls. In
Appendix I.2–I.4 the paper considers many replicas of a
fixed protocol. At each step the same phase affects
the data and an auxiliary group of coherent qubits.
The receiver can use those extra outputs to estimate
that phase. Control of pairs of runs is enough to
bound the variance in later rounds. Strong subadditivity
then lower-bounds joint coherent information by the
sum over the individual outputs. The rate argument
does not require approximating the entire joint output
by an independent product.

Our [conversion](../proof/conversion.md) considers fixed
protocols for general finite-dimensional memoryless
channels under the stated assumptions. It approximates
the joint state, including a reference, and accounts for
a vanishing rate of additional Bell pairs. The two proofs
can therefore be examined separately. The damping argument
does not verify the general claim.

## Two counting rules are dual

Equations (48)–(50) of v2 also give exact rates for
separable and completely PPT-preserving operations, with
a population constraint. Their unconstrained value agrees
with [the rate here](exponent.md). For a single count sector
the integer rank in (163) agrees with
[our construction](sector.md). The two sampling laws
look different. Here is a direct way to translate them.

Use the paper's counts of sites s, occupied sites m and
survivors k. Put $`\ell=m-k`$, $`h=s-m`$ and
$`R=\binom{s}{k}/\binom m k`$. Choose the order of
$`(b,c)=(k,h)`$ or $`(h,k)`$. Randomly order b white and
$`\ell`$ black tokens and let Z count whites before the
first black, using all b when there is no black token.
Put

```math
P=\binom{c+Z}{Z},\qquad N_j=\binom c j\binom Z j .
```

Counting a specified set of j whites gives
$`𝔼\binom Z j=\binom b j/\binom{\ell+j}j`$.
Thus the mean profile counts and mean size R agree
in the two orders.

* With $`b=h,c=k`$, Appendix I.6 takes the k-subsets
  of $`k+Z`$ sites available outside the loss set.
* With $`b=k,c=h`$, the [fixed-core version](sector.md#build-a-random-set-of-alternatives)
  holds $`k-Z`$ survivor sites fixed and allows any Z
  among the remaining $`h+Z`$ sites. Its initial law on
  Z is the stopping law weighted by $`P/R`$.
  Indeed for positive $`\ell`$ the stopping probability
  at z is $`\binom{k+\ell-z-1}{k-z}/\binom{k+\ell}k`$.
  Reweighting by $`1-1/P`$ now has the same effect as
  weighting the stopping law by $`P-1`$.

Swap the laboratories and complement both labels.
The basis pair $`(S,T)`$ becomes $`(T^c,S^c)`$, preserving
the defect $`T\setminus S`$ and loss $`S\setminus T`$.
The new occupied and surviving sizes are $`s-k,h`$.
This exchanges k and h, turning one sampling construction
into the other on the dual sector.

For rank $`K\ge2`$ retain $`P\ge K`$. Sampling without
replacement and weighting the retained collections
by $`P-1`$ cancels the denominator of the expected
off-diagonal counts. Both constructions therefore
work when

```math
𝔼[(P-1)\mathbf1_{\{P\ge K\}}]\ge K-1.
```

The largest K satisfying this test can differ between
the two constructions on the same input. For
$`(s,m,k)=(6,5,4)`$ the fixed-core and complementary
tests give 2 and 3, respectively. At $`(7,5,4)`$ they
give 6 and 5. The [exact comparison](../checks/complementary.py)
checks all basis pairs through seven sites and both
counts on 3,275 sectors through 25 sites. These are
sufficient ranks, without an optimality claim. In particular
these pairs of numbers compare the scalar test above.
Failing that test alone does not show that any individual
off-support class exceeds its budget. Appendix I.6 gives
the individual counts in equation (168).

The budget applies to the entire product Kraus list,
including basis labels outside the physical support.
A separable operation need not have a sequence of local
decisions that implements it. Neither argument settles
the high-loss rate with ordinary local operations.
See [the dated source record](../REFERENCES.md#december-revision-on-amplitude-damping)
for the overlap and its limits.
