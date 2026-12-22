# Why one input can be enough

[Short example](reconstruction.md#why-optimizing-matters) · [The proof in five steps](#the-proof-in-five-steps) · [Chapters and dependencies](#reading-order-and-dependencies) · [The joint state](joint-simulation.md) · [Challenges](../questions.md#channel-capacity)

Suppose Alice wants to send quantum information to Bob, and Bob can
tell her what went wrong after every use. It seems natural to adjust
the next input in light of his reply. The question is whether the
adjustment can increase the eventual supply of entangled pairs.

Why optimize the input at all? A maximally mixed input can be
suboptimal. For instance, a channel can transmit a qubit
perfectly inside a two-dimensional subspace and erase everything in
the other two dimensions. An input equally spread over all four
dimensions gives half an ebit per use. Concentrating on the good
subspace gives one. [The example and its credit](reconstruction.md#why-optimizing-matters)
explain why the input must be optimized.

For a finite-dimensional memoryless channel $`\mathrm{𝒩}`$, our
argument gives

```math
 Q_2(\mathrm{𝒩})=\sup_{\tau}
 E_D\!\left((\mathrm{id}\otimes\mathrm{𝒩})
          (|\phi_\tau\rangle\langle\phi_\tau|)\right).
```

Here $`\tau`$ is an input density operator, a positive matrix of trace
one. Alice prepares a pure state $`\phi_\tau`$ with that input marginal
and keeps its purifying half. Different purifications give the same
rate, since they differ on Alice's side only. The state inside
$`E_D`$ is what remains when she sends the input through the channel.

* An **ebit** is the entanglement of one maximally entangled qubit
  pair. $`Q_2`$ counts asymptotic ebits per use, with vanishing error,
  unrestricted local processing and free classical messages both ways.
  The capacity protocol begins without shared entanglement. Quantum
  transmission has the same rate by teleportation in one direction
  and sending halves of Bell pairs in the other.
* $`E_D`$ is two-way distillable entanglement, in ebits per copy of
  a state. The two labs may process arbitrarily many copies together.
  Even after the input choice is settled, evaluating it is hard.
* **LOCC** means local operations and classical communication. All
  registers and circuits in a fixed experiment are finite. The rate
  limit allows their sizes and number of rounds to grow. A protocol
  defined as a limit of finite operations at fixed block size can be
  approximated to arbitrary additional accuracy before taking the
  rate limit.
* Errors use the **full trace norm** $`\|X\|_1=\mathop{\mathrm{tr}}\nolimits \sqrt{X^\dagger X}`$ on normalized outputs, unless explicitly
  described as half that norm. A failure is part of the output.
  An environment is the inaccessible register in an isometric
  description of the channel. A reference keeps the correlations
  with other systems, including any earlier messages.

For ordinary qubit amplitude damping, [Pirandola’s revised preprint](../damping/complementary.md) gives a separate argument for the reduction to identical diagonal probes. It controls pairs of runs and uses coherent information. The general conversion here targets the entire specified joint state.

## A second proof and a sharper question

[Singh and Wilde, v1](https://arxiv.org/html/2612.25102v1#S3)
give the same optimized-probe identity and uniform continuity
bound. They also address secret key. Their simulation controls
individual marginals with an exact probe budget. This can work
even when the whole output remains far from its target.

The [joint error and entanglement bound](joint-simulation.md)
combines their replacement argument with the finite clock below.
At fixed accuracy on a specified experiment, the extra Bell
stock can be proportional to the square root of the number of
repetitions, with no extra probes. The qutrit test gives the
matching order and an exact finite cost. The proof in five
steps below is the original route to capacity. It allows
vanishing fractions of both extra resources.

## The proof in five steps

The easy inequality comes from sending copies of the chosen input
and distilling. For the converse, fix one adaptive experiment and
its actual initial state. Imagine running many independent copies
of that experiment in parallel.

1. **Hide the queries.** At a given call, Alice mixes the real inputs
   with extra systems, keeping the permutation coherent. Independent
   padding suppresses high-order correlations. A second, correlated
   set of padding systems suppresses the orders that survive.
   The argument controls the joint state of all input positions
   **and the reference**. [Routing and its error bounds](conversion.md#route-an-ideal-query-with-all-its-correlations)
2. **Build a state to route through.** Alice can make the different
   input ensembles she needs by measuring her halves of probes with
   a common input density. That density is the average over the
   ideal calls, including all transcripts. The result of the
   measurement is initially a classical sample. Routing needs a
   coherent label. [Steering and shortages](conversion.md#prepare-every-slot-from-a-single-source)
3. **Restore the label across two labs.** A polar decomposition
   identifies a joint transformation. It could have required a
   linear supply of extra entanglement. A clock comparing log
   singular values lets us cancel the large common rotations before
   implementing anything across the labs. This is the central step.
   [The cancellation](finite.md#the-absolute-rotations-cancel) and
   [the cost of the remaining operations](finite.md#count-every-distributed-product)
4. **Check the replacement in reverse order.** Replace the last
   call first in the proof. At each replacement the preceding calls
   are still ideal. Thus the probe was designed for exactly the
   marginal it encounters, with all its original correlations.
   The simulated suffix cannot amplify the error.
   [The full finite guarantee](conversion.md#one-threshold-and-the-last-to-first-argument)
5. **Remove the temporary entanglement.** Both the error and the
   extra ebits per use can vanish together. The proof covers zero
   distillability as well. Use the honest output of the finite
   experiment in this step. A small error on a single block could
   grow on repetition. [From the conversion to the rate](conversion.md#passage-to-the-rate)

The supremum follows without continuity of $`E_D`$. The stronger
**maximum** and the channel continuity estimate use
[Schmitt and Sutter, Theorem 1.2](https://arxiv.org/html/2610.35722v1).
All three claims are internal proof results. No single-copy formula
for $`E_D`$, universal channel simulation, computational efficiency
or private-capacity analogue is assumed or established here.

## Reading order and dependencies

Read the first two chapters for the complete main argument. The
numbers in parentheses refer to the displayed equations throughout
the sequence. Each chapter restarts its local notation.

| Chapter | Role |
| --- | --- |
| 1. [Coherence at finite block length](finite.md) | Equations (1)–(14) give the distributed operation, error bounds, auxiliary registers and a sufficient block length. |
| 2. [The fixed experiment](conversion.md) | Equations (15)–(18) use Chapter 1 to prove the conversion and the capacity result. |
| 3. [A limit argument](limit.md) | An alternative to the central operation in Chapter 1, including repeated eigenvalues and a search bound (19). It shares the alignment, communication and routing steps. |
| 4. [The qutrit inputs](originals.md) | The original example and its laboratory split. |
| 5. [When one signal misleads](experiment.md) | A failed cutoff, a finite walk and a direct check of the imaginary quadrature. |
| 6. [Four rotations](tangent.md) | Equations (20)–(21), an integer certificate and a separate analytic tail bound at fixed accuracy for Chapter 4. |
| 7. [The cost questions](cost-input.md) | Full definitions of the weak circuits and two families of supplied states. |
| 8. [Fixed accuracy](cost.md) | The improved implementation (22) works for Chapter 1. The lower examples apply only to the conversion of a supplied sample. |
| 9. [Vanishing error](coefficient.md) | Equation (23) and a converse give the exact leading coefficient on both examples. |

For the [joint guarantee](joint-simulation.md), read the routing
comparison in Chapter 2 with the clock in Chapter 1 and the
implementation in Chapter 8.

[Checks of the reasoning](reconstruction.md) · [Run the examples](../checks/README.md) · [Physical application](../damping/README.md) · [Questions for readers](../README.md#where-to-challenge-the-argument)
