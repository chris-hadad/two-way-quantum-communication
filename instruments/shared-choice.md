# Two classical labels, one quantum output and a shared choice

[Research home](../README.md) · [Qubit instruments](README.md) · [Checks](../checks/README.md#qubit-instruments)

[Read the standalone draft](../paper/qubit-instruments.pdf) ·
[What changes with nonorthogonal outputs?](../paper/qubit-instruments.md)

A device returns a bit and a qubit. The statistics of the bit
alone are easy to simulate with a projective measurement. Now
read the qubit in a fixed basis. The two bits together can
describe a measurement that **no projective simulation on the
input qubit can reproduce**.

This gives a counterexample to the sufficiency direction of
[Khandelwal and Tavakoli, Theorem 2](https://journals.aps.org/prl/pdf/10.1103/bhr5-g71p#page=3)
under the simulation model in their Eq. (1). Their necessary
conditions in Theorem 1 still apply. This is an internal,
AI-assisted analysis offered for scrutiny. We describe the
common choice needed in the converse and give a replacement
condition below.

* [How large can the gap be?](sharp-bounds.md) Four sharp guarantees
  and [all the equality cases](equality.md).
* [A numerical consequence](white-noise.md) for the tetrahedral
  example in the **preprint**. At visibility $`3/4`$ the rank
  test passes but simulation is impossible.
* [A case where the test works](pauli.md). A symmetry restores
  the common choice and gives a direct proof of the authors'
  three unsharp Pauli thresholds.
* [Check the arithmetic](../checks/README.md#qubit-instruments)
  · [Sources and scope](../REFERENCES.md#qubit-instruments)
  · [AI assistance](../AI-ASSISTANCE.md#qubit-instruments)

The question came up when studying a [weak receiver measurement](../damping/weak-simulation.md).
That comparison uses the definition of simulation directly.
Nothing in the distillation proofs needs qubit sufficiency.

## The simulation model

An instrument is a collection of completely positive maps $`T_a`$
whose sum preserves trace. An input state $`\rho`$ gives label
a with probability $`\mathop{\mathrm{tr}}\nolimits T_a(\rho)`$. The same map
gives the unnormalized quantum output at that label. We require
agreement as maps, also when there is an untouched reference.

In [the published model](https://journals.aps.org/prl/pdf/10.1103/bhr5-g71p#page=2)
a random setting selects a projective measurement **on the input
itself**. For each result the simulator can process the projected
state by an arbitrary quantum channel. The classical output
depends only on the setting and projective result, possibly
using randomness. It cannot read a further measurement inside
the channel. Allowing a larger space for the initial projective
measurement would change the problem.

On a qubit this gives exactly the convex hull of two operations.

1. Report one fixed label and apply any quantum channel.
2. Measure two complementary rank-one projectors. For each result
   choose a label and prepare a state.

Indeed, sample the classical remapping in advance. A projective
measurement is trivial or splits the qubit into two rays. Given
a rank-one result the normalized post-measurement state is fixed,
so any subsequent channel just specifies an output state. If both
results give one label, the dephasing and subsequent processing
together form an allowed channel of the first kind. These arguments
include zero projectors and repeated labels. Write P for this set.

## What the rank conditions allow

Use the trace-one maximally entangled state for the Choi
representation, output first and reference second. Write
$`\eta_a`$ for the Choi operator of $`T_a`$. The rank of an
outcome here is the rank of its input projector at a particular
setting. Group settings by the vector of these ranks. In
[Theorem 1](https://arxiv.org/html/2503.00956v2#S3) the operators
must be mixtures over rank vectors. On dividing each positive
piece by its setting probability, we have only two cases.

* A rank of two at one label gives a channel at that label.
* Two ranks of one at distinct labels give two **separable**
  Choi operators of trace $`1/2`$ each. Their reference marginals
  must sum to $`I/2`$.

All other operators in that piece vanish. Schmidt number at most
one means separability, and Schmidt number at most two is automatic
for a qubit reference. Thus the description uses the stated
conditions themselves, without weakening the separability test.
Call this larger set R. A projective simulation certainly lies in R.

In the second case each of the two Choi operators separately
admits a sum of products of output states and input rays. A
simulation needs the **same draw** on the two sides. On each
draw, the second input ray is the complement of the first. The
argument after [Eq. (16) of Supplement C](https://journals.aps.org/prl/supplemental/10.1103/bhr5-g71p/SuppMat.pdf#page=3)
passes from separate separability and the marginal conditions
to this joint representation. See also [Appendix C of v2](https://arxiv.org/html/2503.00956v2#A3.E27).
The next example rules out *any* simulation, including one
using a different rank decomposition.

## The two-bit test

Take the four unit vectors

```math
 n_i\in\{(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\}/\sqrt3 .
```

Here $`\sigma`$ is the vector of Pauli matrices. Put

```math
 P_i=(I+n_i\cdot\sigma)/2,\qquad
 E_i(v)=(I+v n_i\cdot\sigma)/4,\quad 0\le v\le1 .
```

The $`E_i`$ are positive and sum to I. Name the four vertices
by the bit pairs $`i=(a,b)`$ in the order displayed. Report a
and place b in the output qubit, in the computational basis.
Then

```math
 T_a^v(X)=\sum_b \mathop{\mathrm{tr}}\nolimits(E_{ab}(v)X)|b\rangle\langle b|,
 \qquad
 \eta_a^v=\frac12\sum_b |b\rangle\langle b|\otimes E_{ab}(v)^T .
```

Both Choi operators are separable and have trace one half.
The summed reference marginal is $`I/2`$. Assign the entire
weight to the vector $`(1,1)`$. **The rank test accepts every
v, even one.**

Now read b. For **any** simulable instrument, a binary reading
of its output, even one chosen according to its classical label,
gives a projectively simulable measurement of the joint result.
On a rank-one split the rest is classical randomization. On a
trivial measurement the simulator can preserve all quantum
information. But at that setting its classical label is fixed,
so reading one further bit induces just a binary measurement
on the input. Diagonalize one effect. The other is diagonal
in the same basis. A projective measurement in that basis
and classical randomization suffice.

For this example the converse also holds. A projective simulation
of the four effects implements the whole instrument. Resolve
its classical choices in advance, report the first bit and
prepare the second in the computational basis.

At one, each nonzero effect is proportional to a ray projector.
Every positive summand must stay on that ray. No two of the
tetrahedral rays are orthogonal. A projective split would
need two orthogonal rays and a constant assignment would
need the identity. This already disproves sufficiency.

## The exact threshold

The ordinary tetrahedral measurement has a
[known threshold](../REFERENCES.md#qubit-instruments).
Here is a direct check including the normalization. For
any four effects $`G_i`$ use

```math
        W(G)=\frac12\sum_i\mathop{\mathrm{tr}}\nolimits(P_i G_i).
```

Feed half of a maximally entangled pair through the measurement
and test $`P_i^T`$ on the reference after seeing i. W is the
success probability. Two complementary projectors along w
assigned to i and j score $`1/2+(n_i-n_j)\cdot w/4`$, even
if the two labels coincide. Consequently, with $`c=\sqrt{2/3}`$,

```math
 (1-c)/2\le W(G)\le(1+c)/2,\qquad
 W(E(v))=(1+v)/2 .
```

The bounds on G hold for every projective mixture. Conversely,
choose an unordered edge uniformly from the six, measure along
$`d_{ij}=(n_i-n_j)/(2c)`$ and return the corresponding endpoint.
The axes have unit norm and $`\sum_{j\ne i}d_{ij}=3c n_i`$.
The effect for i is exactly $`E_i(c)`$. Mixing with the
uniform result proves that **simulation is possible precisely
for $`v\le c`$**. This test reads out a four-outcome measurement
from a binary instrument. The [four-label instrument](white-noise.md)
is a different experiment.

## A replacement for the missing condition

Keep the deterministic-channel pieces. For each pair of labels
a and d replace separate separability by the following test.
Use their Choi contributions $`J_a,J_d`$ **including** the pair
weight q, each of trace $`q/2`$. Define
$`R_0(X)=\mathop{\mathrm{tr}}\nolimits(X)I-X`$ on the qubit reference.
Require a positive, fully separable operator on two copies of
the output and one reference. Its respective output-reference
marginals must be

```math
               J_a,\qquad (\mathrm{id}\otimes R_0)(J_d).
```

Retain all trace and marginal requirements. Fully separable
means a sum of positive products on all three factors. This
is an exact characterization for any finite output dimension
and any finite classical alphabet. It need not be an efficient
semidefinite test.

For necessity, each split contributes the product of its two
output states and the transpose of its first input projector,
weighted by half the probability of that setting. The second
ray is complementary. Conversely refine the reference factors
of a fully separable decomposition into unit rays, with both
output factors normalized to states. For a product of trace w
use probability $`2w`$ to measure the transposed reference
ray and its complement. Prepare the respective output states
and report the corresponding labels. These probabilities sum
to q. The reference operation exchanges complementary rays
and is its own inverse. It is used only to describe the
marginals. No physical spin reversal is required.
