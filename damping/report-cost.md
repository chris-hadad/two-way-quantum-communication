# The cost of a report that Alice can use

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#how-many-answers)

A short list can save communication. It can also change the
quantum operation. Here is a way to shorten the list while
preserving the intended empirical decisions and at least the
original yield. The same construction attains the smallest
exponential spread of the likelihoods in **every** uniform
$`L^q`$ norm, including when that spread vanishes.

## Task and result

Start with any one finite experiment on n flags in
[the measured order](counted.md). Use natural
logarithms. Prepare the pair law $`P_A`$, orient fairly to
produce X and E and specify a finite first rule $`P_{U|X}`$
and a separating reply $`P_{R|A,U}`$. Neither the input nor
these kernels need factor across the n positions. Let J be
uniform over all $`5^n`$ survivor words and put

```math
D=D_{\rm KL}(P_X\Vert J),\qquad
 \beta=I(X;U\mid A)=I(X;U)-I(A;U),\qquad
 Y=H(X\mid E,R,U).
```

Take N independent copies of the prepared input. Bob sends
one actual message H with alphabet $`ℋ`$ from $`X^N`$. Alice computes $`\widehat U^N`$
from $`A^N,H`$ and uses the prescribed product reply at those
values. Let $`ℛ`$ be the prescribed one-group reply alphabet.
All entries, including errors, use legal cuts. The
requirement is that the joint empirical frequencies of
$`(A,X,\widehat U)`$ converge in probability to $`P_{AXU}`$.
The actual entropy per original group must also have lower
limit at least Y. This is a design for a new first measurement.
The entire fine record need never exist. There is no demand
that N independent random fine answers be reproduced, or that
the two quantum operations agree in trace norm.

For a complete first likelihood $`b_h(x^N)`$ write
$`p_h=𝔼_{J^N}b_h,\ f_h=b_h/p_h`$, dropping only
identically zero answers. Define

```math
W_q=\max_{h,h'}\Vert f_h-f_{h'}\Vert_{q,J^N},\qquad
 L_q=\sum_h\Vert b_h\Vert_{q,J^N}.
```

Use $`1\le q\le\infty`$ and the maximum at infinity. For $`q>1`$, the familiar
[Sibson information](https://arxiv.org/abs/2405.08352v3)
under the reference input is $`q\ln L_q/(q-1)`$, with the
usual limit $`\ln L_\infty`$. Here $`L_\infty`$ is the
sum of the largest first probabilities across answers. At
$`q=1`$ simply use $`L_1=1`$.

**Theorem.** If $`\beta>0`$, the following simultaneous
limits can be attained. Each right side separately lower-bounds
the corresponding lower limit for any codes meeting the frequency
requirement, even without the yield requirement.

```math
\begin{aligned}
 N^{-1}\ln|ℋ| &\longrightarrow \beta,\\
 N^{-1}\ln W_q &\longrightarrow r_q=(1-1/q)\beta-D/q,\\
 N^{-1}\ln L_q &\longrightarrow [r_q]_+ .
\end{aligned} \quad\text{(1)}
```

Use $`1/\infty=0`$. Thus RMS diameter squared has exponent
$`\beta-D`$. If $`\beta=0`$, one constant first outcome suffices,
$`W_q=0`$ and $`L_q=1`$. The code uses no shared random seed.
The positive-root instruments act on the full local bases.

The first rate uses classical coding with decoder side information.
See [Wyner and Ziv](https://doi.org/10.1109/TIT.1976.1055508)
and [Cuff, Permuter and Cover](https://arxiv.org/abs/0909.2408v2)
on empirical coordination. We give the proof because the same
code must handle the measurement on unused words, the conditional
Schmidt entropy and the diameters. This differs also from the
[measurement simulation task](https://arxiv.org/abs/1206.4121v2)
and from [coding the already prescribed fine source](coding.md).
No priority claim is made.

## Why a rare outcome cannot evade the lower bound

We give a separate [rate comparison](report-limits.md)
that removes the requirement on frequencies by optimizing across
finite experiments. The proof here fixes one target throughout.

First suppose $`\beta>0`$. Use a deterministic decoder or
condition on its independent randomness. For fixed $`a^N`$ and
message h it proposes a specific word $`u^N`$. Accept if
$`(a^N,x^N,u^N)`$ is close to the target frequencies. Conditional
on $`a^N`$, the probability of acceptance under the original
$`P_{X|A}^N`$ is at most

```math
e^{-N(\beta-o(1))}. \quad\text{(2)}
```

For clarity about zeros, work with empirical distributions whose
distance to the target in total variation is at most $`\delta_N`$
tending to zero sufficiently slowly for success probability to tend
to one. At any joint type T on actual support the number of possible
$`x^N`$ given $`a^N,u^N`$ is at most $`e^{NH_T(X|A,U)}`$
by the multinomial bound. Each word has conditional probability
at most $`e^{-NH_T(X|A)}`$ by nonnegative divergence. The
polynomial number of types and continuity of conditional information
give (2). This even permits a small proportion of triples that
never occur in the target. Summing the bound over h proves the
alphabet converse.

Also require $`w(x^N)=P_X^N(x^N)/J^N(x^N)\le e^{N(D+o(1))}`$
on acceptance. This has asymptotically full probability by the
law of large numbers on physical support. Let $`T_h(a,x)`$
denote the resulting probability of acceptance at h. In this
paragraph a and x denote whole words. On the reference experiment
take X from $`J^N`$, A from the true conditional law at X
(arbitrary completion at zeros) and h independently with law p.
Then $`w f_h`$ is the exact physical density. Write $`q'`$ for
the conjugate exponent. At each fixed h,

```math
\Vert w T_h\Vert_{q'}\le
  \exp N\left(D/q-\beta/q'+o(1)\right)
```

by (2), $`0\le T_h\le1`$ and the bound on w. For $`q'=\infty`$
use the maximum directly. Since $`\sum_h p_h f_h=1`$
pointwise, every $`\Vert f_h-1\Vert_q\le W_q`$. Physical acceptance
tends to one and acceptance under the physical input with the
independent report p tends to zero. Subtracting them and applying
Hölder gives

```math
1-o(1)\le\sum_h p_h\,𝔼[wT_h(f_h-1)]
             \le e^{-N(r_q-o(1))}W_q .
```

Using the original success probability with $`b_h`$ instead
gives the same lower bound with $`L_q`$. Also $`L_q\ge1`$
by the triangle inequality. The subtraction in the first test is
what retains the negative exponent.

## A fixed table with short rows

Write $`I_x=I(X;U),\ I_a=I(A;U)`$. First take $`I_a>0`$.
Choose a small $`\epsilon>0`$ with $`4\epsilon < I_a`$.
Generate a rectangular table of independent words from $`P_U^N`$.
Use $`M=\lceil e^{N(\beta+6\epsilon)}\rceil`$ rows of
$`L=\lceil e^{N(I_a-4\epsilon)}\rceil`$ words. For each X word
take the first table entry jointly typical with it. Send only
the row. At $`A^N`$ look for the unique entry of that row jointly
typical with the pairs. Use a fixed entry of that row on ambiguity
or failure. If $`I_a=0`$ use $`L=1`$ and
$`M=\lceil e^{N(I_x+2\epsilon)}\rceil`$.

For the construction use sufficiently narrow fixed frequency
tolerances, ruling out symbols of zero target mass. Use a narrower
test on X alone than on the pair $`X,U`$, and a looser one on
the full triple and on $`A,U`$. The positive support is finite.
All normalized log likelihood ratios on the accepted marginal
types differ from their means by less than $`\epsilon/4`$.
For typical X also require $`w\ge e^{N(D-\epsilon)}`$.

* At typical x the chance of a match for one random entry is
  at least $`\frac12 e^{-N(I_x+\epsilon/4)}`$ for all large N.
  Under the conditional product $`P_{U|X}^N`$ the test succeeds
  with probability at least one half by concentration of the
  counts. Change back using the likelihood ratio. Failure of the
  entire table tends to zero. Given X and the chosen match, the
  true pairs are still independently drawn from $`P_{A|X}`$.
  This proves full triple typicality with probability tending to
  one.
* A collision can be counted before choosing the first match.
  At fixed pairs and survivors, for two specified distinct
  entries in one row, the probability that the first matches X
  and the second matches A is at most
  $`e^{-N(I_x+I_a-\epsilon/2)}`$. Use the opposite likelihood
  ratio bound on each entry. There are at most $`ML(L-1)`$
  ordered tests. Their total tends to zero. At $`L=1`$ there
  is no collision.

Consequently there are fixed tables with all the required error
probabilities tending to zero. On words failing the X test or
without a match make the report uniform on the rows. In addition
mix a fraction $`1/N`$ of the uniform likelihood into **every**
column at every word. This is one root of the resulting probability.
These changes have vanishing probability of affecting the
intended decision. Take tolerances and then $`\epsilon`$ to zero
on a sufficiently slow diagonal. All count estimates above follow
also by Chebyshev with variance at most $`N/4`$ per count.

## Why every row has small spread

Let $`T`$ be the set of words with a selected entry and $`T_h`$
its part selecting row h. For fixed u the chance under $`P_X^N`$
of a word jointly typical with u is at most
$`e^{-N(I_x-\epsilon/4)}`$, by comparison to $`P_{X|U}^N`$.
Hence

```math
J^N(T)\le e^{-N(D-\epsilon)},\qquad
 J^N(T_h)\le e^{-N(D-\epsilon)}L e^{-N(I_x-\epsilon/4)} .
```

This uses all the table entries in the row, even ones that
would lose a tie. It holds for every table. On T the first
likelihood differs from $`1/M`$ by
$`(1-1/N)(\mathbf{1}_{T_h}-1/M)`$ and outside T it is uniform.
Thus $`p_h\ge1/(NM)`$ and

```math
\Vert f_h-1\Vert_1
 \le 2NM\big[J^N(T_h)+J^N(T)/M\big]\le e^{-ND+o(N)},\qquad
 \Vert f_h\Vert_\infty\le NM .
```

The $`o(N)`$ here and below includes the vanishing tolerance
terms after diagonalization. Interpolate these estimates for
$`f_h-f_j`$. This single table gives the upper exponents in
(1) for all q, using also $`L_q\le1+W_q`$. In particular there
is no large unseen remainder carried by a rare row.

## Why the quantum yield survives

For the fixed table, let C be the encoder's selected entry
index, with arbitrary table fallback. It is used only for the
entropy bound. By the preceding argument the joint empirical
law including the decoded word, the selected word, E and the
actual reply converges to the intended one, with selected and
decoded words equal with probability tending to one. E follows
from A and X. The reply has conditionally independent entries
at the decoder. In particular

```math
N^{-1}H(R^N\mid X^N,E^N,H)\longrightarrow H(R\mid A,U).
```

Indeed the decoder is deterministic given A and H. The conditional
entropy of the reply is the sum of its local entropies at the
decoded symbols. Their empirical average converges in mean.

Adding C only to the conditioning, the physical yield $`Y_N`$
satisfies

```math
\begin{aligned}
 Y_N&=H(X^N\mid E^N,R^N,H)\\
 &\ge N H(X,E)+H(R^N\mid X^N,E^N,H)
       -H(C,H)-H(E^N,R^N\mid C,H).
\end{aligned}
```

The last term is at most $`N H(E,R\mid U)+o(N)`$. Bound it
coordinatewise given the corresponding entry letter, then use
concavity and convergence of the mean empirical law. Moreover
$`H(C,H)\le\ln(ML)+o(N)`$ since the row is determined by C
except with vanishing probability. Use the entropy of the error
indicator plus its probability times $`\ln M`$. Thus

```math
\liminf Y_N/N\ge H(X,E)+H(R\mid A,U)-I_x-H(E,R\mid U)=Y .
```

The last equality uses the two conditional independences in
the original order. Omitting C altogether in the same proof
also gives the lower bound

```math
H(X,E)+H(R\mid A,U)-\beta-H(E,R)
       =Y+I(A;U)-I(E,R;U).
```

There is no assertion of optimal yield under the frequency
test alone. The actual measurement consists of the row and
the specified cuts. Decoding and all temporary data can be
computed and uncomputed coherently. Neither the selected entry
nor the test-success indicator is a free observed label.

## Zero cost and resource accounting

If $`\beta=0`$, conditional on A the target U and X are
independent. Alice can locally average the reply over
$`P_{U|A}`$ and take one root per cut with no first report.
For a deterministic empirical decoder, use instead a covering
table with $`\lceil e^{N(I_a+2\epsilon)}\rceil`$ entries from
$`P_U^N`$ and select the first match to A alone. The covering
and conditional-count argument now runs with A first. Since
$`I_a=I_x`$, the same entropy estimate applies with constant H
and C the decoder's entry. No probability of a hidden fine
measurement is required.

Each bank uses precisely $`nN`$ saved flags on the original
product preparation, including failures. Public preparation
costs at most $`\lceil nN\log_2 120\rceil`$ bits. Send
$`\lceil\log_2 M\rceil`$ bits for the row,
$`\lceil N\log_2|ℛ|\rceil`$ for the reply,
$`nN`$ side bits and $`\lceil nN\log_2 5\rceil`$ bits for the
losses, in addition to counts and concentration. Every incurred
error uses valid cuts without discard. At fixed loss, row and
reply, the Schmidt weights are the normalized actual histories
and the rank is at most $`4^{nN}`$. Apply
[the concentration and overlap account](counted.md)
to many independent banks at fixed N, with positive slack
for count shortages and distillation and rank one on abort.
Then remove the slacks, take the code limit and compare the
leading slopes. This argument gives no efficient implementation
or general-purpose compression of a quantum state.
