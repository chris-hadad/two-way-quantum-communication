# What can Bob learn without giving up too much entanglement?

[Research home](../README.md) · [Amplitude damping](README.md) · [Which first report to use](../contents.md#which-first-report-to-use) · [Checks](../checks/README.md#first-measurements)

Bob sees one surviving excitation in each of several blocks.
He can tell Alice something about their positions before she
chooses how to process her share of the state. Can the answer
help enough to pay for measuring it?

There are two benchmarks. In both comparisons Alice can change
the preparation to suit Bob's proposed measurement.

| Saved blocks | Question | Result in this order |
| ---: | --- | --- |
| 2 | Can a deterministic report beat optimized silence? | [No, even with any number of answers.](two-saved.md) The optimum over such reports is log₂ 6 ebits per two blocks. |
| 2 | What if only a yes or no property affects the reporting probabilities? | [Any finite noisy readout of it](two-noisy.md) still cannot beat silence, including when the two error rates differ. |
| 2 | What if Bob flips a coin on part of the table? | [A bit with one common bias on those cells](ternary.md) cannot beat silence when all other cells are deterministic. A [general channel on four quadrants](quadrant-table.md) also falls short or ties. |
| 2 | What if both the input law and the entire first measurement can vary? | [On a particular 63-word support](two-crossings.md) no finite report beats optimized silence. On [another input region](three-choices.md), three answers outperform every bit, with both options below unrestricted silence. |
| 8 | Can a first report keep the leading rate of three rails within reach? | A tie requires [over 2,330 effective words left](eight-tests.md) and a [detectable signal on one or two positions](eight-signal.md). See also the [list](word-lists.md) and [noise](detector-noise.md) tests. |

**Which inputs are still open?** Mix two of the 100 uniform balanced crossing designs. The [full two-component comparison](mixed-inputs.md) settles every such pair at two blocks, including the [disjoint case](disjoint-inputs.md). It leaves general mixtures and arbitrary weights on the 100 words open. At eight, [new restrictions on hidden correlations](hidden-parity.md) rule out a tie on further families. [Reproduce both](../checks/README.md#feedback).

The two-block statement is stronger than an upper bound by the
three-rail rate. The eight-block question is open for a general
measurement. The [checks](../checks/README.md#first-measurements)
include a five-by-five grid on which a natural proof fails.

The [compulsory bit](moving-support.md) illustrates what Alice
can gain by waiting at two blocks. At a fixed preparation, a
[rare binary signal](extracting-a-bit.md) can already detect
whether any first report helps. At every length an
[additive class](additive-reports.md) obeys the silent ceiling.

## Which measurement is being tested?

Use the [weight-two encoding of Abdelhadi, Jochym-O'Connor,
Siddhu and Smolin](https://arxiv.org/html/2410.22295v2#S2.SS4),
Eq. (7), on five sites. Save a block when exactly one of two
excitations survives amplitude damping. Write x for the survivor
and e for the loss. The normalized state including the environment is

```math
\frac{1}{\sqrt{20}}\sum_{x\ne e}
 |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

For n saved blocks, Alice can use a [permutation filter](counted.md#what-each-lab-can-do)
to give the word A of occupied pairs any joint law $`\pi`$ in
announced coordinates. In squared amplitudes the pairs then
have independent fair orientations given A. The ordered words
of survivors and losses are X and E. No one reads the environment.

* Bob's answer s has likelihood $`b_s(x)`$ on word x. The finite
  list sums to one at **every** x, even an unused one.
* Alice replies with r, one cut per block separating the occupied
  sites. She can isolate a name or separate two names from three.
  Her joint probabilities $`q_s(r\mid a)`$ sum to one on every
  input. A single such law must work through all $`2^n`$ orientations.
* Use one positive diagonal square root for each actual outcome.
  Multiple ways of computing a probability are summed before
  taking the root. A hidden choice is never separately announced.
  Continue rejected histories with arbitrary legal cuts for an
  upper bound.

A history with $`x\in a`$ (one endpoint per pair), e opposite x,
and reports s,r has probability

```math
  2^{-n}\pi(a)b_s(x)q_s(r\mid a).
```

At fixed e and r the sides containing the survivors are already
known mathematically. Bob can announce them without splitting that
component. Alice can then recover the other endpoints and announce
them. Each possible x now gives different local labels for both
parties. The conditional probabilities are exactly the squared
Schmidt coefficients.

Thus the yield after these measurements, on repetition, is
$`Y=H(X\mid E,S,R)`$ in nats per bank. One ebit is $`\ln 2`$ nats.
Use the [collection, error and concentration conventions](counted.md#what-repetition-costs).
They allow collective distillation afterward and count all outcomes,
including failures. There is no shared entanglement to start with.
The conclusions average over the actual preparation branches.

## Two benchmarks

If Alice commits to her cuts before hearing the answer, drop S
in the entropy upper bound. Each of the two sides of a cut occurs
equally often before Bob's measurement, and their sizes multiply
to at most six. Uniform independent pairs crossing fixed balanced
cuts attain the resulting $`n\ln(6)/2`$ with Bob silent. At
[three blocks](gain.md#a-weak-test-of-three-survivors) a weak
measurement can do strictly better. Merely beating the best
earlier reply to a [compulsory test](timing.md) is a different
task. For the same three-block example, [simulating the weak
instrument](weak-simulation.md) asks for the correct quantum
state after the measurement as well as the bit probabilities.

In the [two channel constructions](counted.md#two-normalizations)
the coefficients of survival are $`2y/5`$ and
$`\log_2(3)/8+y/4`$, with $`y=Y/(n\ln 2)`$. Thus a tie with
[three rails](https://arxiv.org/html/2410.22295v2#S2.SS2)
requires $`Y/n\ge5\ln(3)/6`$. In deficit units,

```math
 \Delta=n\ln(5/2)-Y
 \ \le\ \frac n6\ln\frac{15625}{15552}.
```

That leaves less than .006244 nats for **all eight blocks
together**. Any finite report already falls short [through seven](noisy-seven.md).
These are limits on one order of measurements. The ordinary
two-way capacity of the damping channel remains open.

## A second survivor at the same loss

Draw W independently of X from its conditional distribution at
the actual E,S,R. Form B from the pairs $`\{W_i,E_i\}`$. This
draw is only in the proof. The joint law of B,W,S,R equals
that of A,X,S,R. Given B,S,R, the sides of X recover W and E.
Given these variables the entropy of X is the original row entropy.
Consequently

```math
 H(X\mid B,S,R)=H(X\mid A,S)+Y.
```

Here the reply leaves the orientation probabilities unchanged at
fixed A,S. With $`D_X`$ the relative entropy of the survivor law
from uniform, we get

```math
 \Delta=D_X+I(A;S)+I(X;B,R\mid S).
```

Indeed $`H(X\mid A)=n\ln2`$ and $`I(X;S)=I(A;S)+I(X;S\mid A)`$
because the first report depends on X alone. This is the same
[redraw](resampling.md) used in earlier comparisons. Redrawing
at the same reports but a new loss would break the recovery of W.
The [list argument](word-lists.md) keeps B. The
[noise argument](detector-noise.md) can already use
$`D_X+I(X;R\mid S)`$. Adding the two lower bounds would charge
some information twice.
