# Which information cost can stand in for actual messages?

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#how-many-answers)

Use the notation and operational restrictions of the
[coding theorem](report-cost.md). We can replace a cap on the
asymptotic number of bits in the first message by a cap on
orientation information in the underlying finite experiments.
This is an exact **regularized** characterization. The block
length still ranges over all positive integers.

## Rates with a change of input law

For each n and each physical target take the point

```math
\frac1n\big(\beta,D,Y\big),\qquad
 \beta=I(X;U\mid A),\quad D=D_{\rm KL}(P_X\Vert J),\quad
 Y=H(X\mid E,R,U).
```

Use nats here. For a code of length n measure the first
communication by $`n^{-1}\ln|ℋ|`$, and the spread
by $`n^{-1}\ln\max(1,W_q)`$ or $`n^{-1}\ln L_q`$ with
$`1 < q\le\infty`$. For any collection of these costs use
nonnegative asymptotic upper caps and a guarantee on the
lower limit of yield per flag. Take upper limits for the costs. The exact region is the closure of
the union over these finite targets of the inequalities

```math
\begin{aligned}
  \text{first communication cap}&\ \ge \beta/n,\\
  \text{either spread cap at q}&\ \ge
       [(1-1/q)\beta-D/q]_+/n,\\
  \text{requested yield}&\ \le Y/n .
 \end{aligned} \quad\text{(1)}
```

The caps need only apply to the selected costs. In particular
the sum of maxima and alphabet size give the **same** rate
restriction in this regularized comparison. At a fixed length
a sum of maxima much smaller than the alphabet is possible.

To prove necessity take the actual report H as U. Then
$`\beta\le I(X;H)\le\ln|ℋ|`$ by the reporting order.
For each actually positive outcome h let $`r_h=P(H=h)`$,
$`\pi_h=P_{X|h}`$. Jensen on the positive posterior gives

```math
𝔼_{\pi_h}\ln b_h\le
      \ln \Vert b_h\Vert_{q,J}+D_{\rm KL}(\pi_h\Vert J)/q .
```

Average, subtract the mean of $`\ln r_h`$, and use
$`\sum r_h D_{\rm KL}(\pi_h\Vert J)=D+I(X;H)`$.
Log-sum, also including the unused labels, yields

```math
(1-1/q) I(X;H)-D/q\le\ln L_q\le\ln(1+W_q).
```

At infinity use the maximum directly. The right-hand log
differs from $`\ln\max(1,W_q)`$ by at most $`\ln2`$ per
bank. Sufficiency is [the simultaneous code](report-cost.md).
For any convergent sequence of finite profiles one can choose
a sufficiently long code for each, paying vanishing slack.
The exponents of the diameter upper estimates interpolate
uniformly in $`1/q`$. For pointwise caps in infinitely many
norms take a convergent subsequence of the three bounded
profile parameters. This gives uniform convergence of their
required cost functions.

At each length the yield is defined by repetition of the
fixed bank. If whole codes are concatenated, raw norm sums
multiply and the diameter for m copies is at most
$`2(1+W_q)^m`$ by bounding the norm of each normalized
product column. Thus the nonnegative caps in (1) survive
long products with vanishing normalized slack as the
constituent length grows. To interpolate to every large
length one may repeat a chosen good code and fill less
than one copy with silent crossings, changing the chosen
code sufficiently slowly that each remainder fraction tends
to zero. A negative *signed* exponent for one code does
not automatically survive arbitrary products.

At a cap on **alphabet size alone** the first map can even be
deterministic. Use the original decision table on matches and a
fixed fallback elsewhere, without uniform noise. This leaves
both the empirical and entropy arguments intact. No diameter
assertion accompanies this change. For a fixed deterministic
first map the [earlier deterministic reduction](fixed-maps.md)
can replace the second rule on independent repetitions with
vanishing yield cost. In its table argument no random table
for Bob is needed. Thus the first alphabet rate is preserved
as well. This does not preserve an arbitrary prescribed reply
kernel or guarantee determinism at any specific short length.

## A hard subexponential cap

There is a useful stronger implication for RMS diameter. For any
positive sequence $`t_n`$ with $`\ln t_n=o(n)`$, the optimum
per flag at $`W_2\le t_n`$ has a limit. It equals

```math
\sup_{\text{finite targets with }\beta < D}\frac Yn . \quad\text{(2)}
```

Indeed the coding theorem gives all the right-hand targets
with strictly negative exponent when $`\beta>0`$, and with
zero diameter at $`\beta=0`$. For a fixed target use the table
for $`\lfloor n/n_0\rfloor`$ copies of its length $`n_0`$
input, extending it on any remainder by silent flags. No
growing product of a single short table is needed. Conversely
the finite comparison gives $`\beta-D\le2\ln(1+t_n)=o(n)`$.
Append enough silent uniform crossings to make this difference
strictly negative. Each adds zero orientation information and
a positive fixed D, since its two-site side gets probability
one half instead of two fifths. The number needed is $`o(n)`$.
The yield changes by $`o(1)`$ per flag. This proves (2), also
for constant positive diameter caps.

The [gated construction](rare-columns.md)
shows that (2) exceeds silence by at least
$`1.5936626\cdot10^{-14}`$ ebits per flag. On the other hand
[the moment test](rms.md) gives a gap from
$`\ln(5/2)`$ of at least .0033786 nats. Hence the limits in
length and width **do not commute**. At each fixed length the
small-width limit per flag is silence by the
[uniform finite expansion](one-preparation.md). With length
first, every fixed positive bound has the same limit (2).
The finite code is repeated for concentration before varying
its length. Both limiting yields are below the leading channel target.

## What happens exactly at zero exponent?

Use the [empirical requirement](report-cost.md#task-and-result)
again, with a particular finite target and positive orientation
information. At $`1 < q < \infty`$ with $`(q-1)\beta=D`$ the
diameter can go to zero. Replace the auxiliary kernel by
$`(1-\lambda)P_{U|X}+\lambda P_U`$. Keep the reply table,
completed by legal cuts off the old support. This preserves
the auxiliary marginal. Convexity of mutual information in a
channel at a fixed input, applied separately at each A, bounds
the new orientation information by $`(1-\lambda)\beta`$.
It stays positive for small $`\lambda>0`$ by continuity.
The new exponent is strictly negative. Apply the code to these
targets, taking $`\lambda`$ to zero slowly enough to drive
the diameter to zero. Continuity of the target entropy and
the triangle inequality on empirical distributions finish
the argument.

Here is a reason to insist on the exact error requirement.
A stronger demand would forbid **even one** occurrence of a
target-zero cell with probability tending to one. Under that
demand diameter can **diverge** at the same zero exponent.

Take one flag and the pairs 01 and 02 with probabilities
$`1-v,v`$. Use bits in this example. Choose $`0 < v < 1/2`$ so
that binary entropy $`h_2(v)=2(\log_2 5-2)`$. Such v exists
by continuity and strict increase on that interval. Take
$`U=X`$ and any fixed separating rule. Then $`\beta=1`$
bit, and $`H(X)=1+h_2(v)/2`$ so $`D=1`$ bit. The critical
norm is RMS. If forbidden cells are absent, Alice has decoded
**the whole** X word.

For fixed pairs and message this guess succeeds on only one
of the $`2^N`$ possible orientations. Thus with an independent
message drawn from the uniform-input weights it succeeds with
probability at most $`2^{-N}`$. Under the actual experiment
$`f_H=b_H/p_H`$ must be at least $`2^{N-N^{1/4}}`$ with
probability tending to one. Indeed on the success event below
that threshold the change of measure gives probability at
most $`2^{-N^{1/4}}`$.

The log density of the true survivor law relative to uniform
has nonzero variance. For any fixed $`c>0`$, the central limit
theorem gives probability bounded away from zero that its sum
is below $`N-c\sqrt N`$. On a set of physical probability at
least some fixed $`\rho>0`$, both this bound and the lower
bound on $`f_H`$ hold for all large N. With $`w=P_X^N/J^N`$,

```math
W_2^2 \ge \sum_h p_h\,𝔼_{J^N}(f_h-1)^2
 \ge \rho\,2^{c\sqrt N-N^{1/4}}/4 .
```

The second inequality uses the physical expectation of
$`(f_H-1)^2/(w f_H)`$ on just that set. Hence even though
the exponential rate is zero, the stronger requirement forces
growth. [The numerical control](../checks/reports/compression.py)
checks the lower tail at three finite lengths. The limiting
claim uses the argument above.

## Changing the reference distribution

For the coding result only, replace J by **any** fixed fully
supported law on survivor words and use its product across
the N copies. The frequency test in the converse uses just
the law of large numbers for the log density. For the forward
direction define the X test by empirical frequencies and
absence of forbidden symbols alone. It automatically gives
$`N^{-1}\ln(P_X^N/J^N)=D+o(1)`$ on accepted words for every
fixed J on this finite alphabet. The code itself is independent
of J. The estimates hold pointwise in this choice, with no
uniform error claimed as a reference mass approaches zero.
The fair box counts in the [finite moment proof](rms.md)
use specifically the uniform reference.
