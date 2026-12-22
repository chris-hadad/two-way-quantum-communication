# One bit with three possible probabilities

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#ternary)

Bob has one surviving name from each of two saved blocks. He
could send a red signal with certainty when the two names agree,
never send red when the first precedes the second, and send red
with probability 70% in the remaining cases. Blue is the only
other signal. Can Alice exploit this distinction to save more
entanglement than if Bob had stayed silent?

**No, for any arrangement of the three probabilities.**
In the [ordered five-site experiment](first-tests.md) take any
$`t\in[0,1]`$. Assign each of the 25 possible pairs of survivors
a red probability $`p_x\in\{0,t,1\}`$. Then the yield in nats
satisfies

```math
                   Y=H(X\mid E,S,R)\le\ln 6 .
```

[Run the checks](../checks/README.md#ternary) ·
[Proof between tested values](ternary-intervals.md) ·
[Proof at a tested value](ternary-forecasts.md) ·
[Endpoint ties](ternary-endpoints.md) ·
[Enumeration and arithmetic](ternary-checks.md)

The same t applies to **every** intermediate entry. The conclusion
includes any pattern of 24 deterministic cells and one arbitrary
cell. The best yield over the family equals the
[silent benchmark](first-tests.md#two-benchmarks) of log₂ 6 ebits
per pair on repetition. This leaves open general bit tables,
including three freely chosen probabilities strictly between zero
and one. The result concerns a specific order of measurements,
with no claim about unrestricted distillation.

## The hidden corner

Use the [five-site encoding of Abdelhadi, Jochym-O'Connor, Siddhu
and Smolin](first-tests.md#which-measurement-is-being-tested).
After saving two blocks, let A specify two occupied names on
each axis. Let $`C(A)`$ be its four corners. Alice may prepare
any **one joint distribution**
$`\pi`$ on these 100 rectangles. Given A the survivor X is a
uniform corner, and the loss E is its diagonal opposite.
Neither laboratory observes the loss.

Bob implements the two outcomes S directly, with likelihoods
$`b_0(x)=p_x`$ and $`b_1(x)=1-p_x`$. Alice replies with a pair
of cuts R separating the occupied names on both axes. On each
axis she can isolate a name or split two from three. There are
eight choices per axis at A, since she can place each of the
three unoccupied names on either side. She may use **any joint
law** $`q_s(r\mid A)`$ on the 64 choices. She must use the same
law for all four corners at given A and s.

Take one positive diagonal square root per actual outcome. For
each corner $`x\in C(A)`$ and loss $`e_A(x)`$ the history has mass

```math
               \tfrac14\pi(A)b_s(x)q_s(r\mid A).
```

At fixed loss and messages, normalizing these masses gives the
squared Schmidt coefficients in the
[yield calculation](first-tests.md#which-measurement-is-being-tested).
Recording which of two deterministic tables produced a random
answer could split a row of coefficients. The proof keeps the
actual two outcomes throughout.

## Where the calculation is needed

Call a grid **neutral** when some pair of balanced cuts (two
names against three on each axis) makes it constant on each of
the four quadrants. Uniform independent pairs crossing those
cuts, followed by those same cuts on both replies, give uniform
survivors in the quadrant opposite each loss. The report preserves
this uniform law. The four quadrant sizes are 4, 6, 6 and 9,
with equal probabilities before the report. Averaging their
logs gives $`\ln6`$.

Use the labels 0, 1 and 2 for the functions $`0,t,1`$. Up to
[the symmetries of the full interval](ternary-checks.md) there
are 16,233,870 label grids.

* The 4,520 grids using at most two labels follow from the
  [binary property bound](two-noisy.md). Each label specifies
  a distribution on red and blue.
* Another 11 grids use all three labels but are neutral as
  label grids. The [quadrant comparison](quadrant-table.md)
  gives the upper bound, and the preparation above attains it.
* On the remaining 16,229,339 grids the proof must follow the
  [moving probability](ternary-intervals.md) across the entire
  unit interval. Even a grid in this group can become neutral
  when t reaches an endpoint.

This computer-assisted proof was developed in Codex under Chris
Hadad's direction. See the [contribution record](../AI-ASSISTANCE.md).
