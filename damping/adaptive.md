# Choosing the second set of checks after feedback

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

The [one-way bound](nonlinear.md) has a sharp limitation.
Keep the requirement that the public transcript reconstruct
the disagreement pattern. Let the labs first compare short
local parities, then choose checks according to what they
heard. With complete separable operations allowed
**after** the checks they can now reach
**$`2.6780298`$ bits per measured pair**, above $`8/3`$.
This gives a strict advantage for adaptive readout over
simultaneous messages in this particular problem. It does
not give the separated labs that rate with ordinary local
decoding. Both procedures are below the [list ceiling](readout.md).

## A second code on retained groups

Use $`X,Y,D`$ for the [five-hit strings](linear.md#what-the-labs-actually-do).
Fix a positive integer $`t`$. Group consecutive positions in
$`t`$-tuples, using the ordinary response on a bounded remainder.
Each party announces its own $`t-1`$ differences with its
first bit by a local projection. The two reports agree if
and only if $`D`$ is constant on the group. On disagreement
reveal every orientation in that group and use the pure
response. On agreement retain the group with all internal
labels. The fraction of groups retained tends to

```math
a_t=\frac{4^t+1}{5^t} .
```

On each retained group the probability that all hits are
singletons, conditional on the reports, is $`q=1/(4^t+1)`$.
Otherwise all hits are mixed. The individual first orientation
bits are fair. They differ with probability $`q`$. This is
the conditioning that would be lost by assigning fresh
independent flips of probability $`1/5`$ after feedback.

If $`N`$ groups were retained, both labs now project onto
the **same** binary linear syndrome of their $`N`$ first bits,
with $`s=\lceil N(h_2(q)+\epsilon)\rceil`$ checks. The matrix
is chosen for $`N`$, before seeing the remaining differences.
Reliable decoding exists by random binary rows. Keep typical
difference words of total probability tending to one and
number at most $`2^{N(h_2(q)+\epsilon/2)}`$. Another such
word collides with the true word with probability $`2^{-s}`$.
The union bound and averaging give a fixed matrix for each
$`N`$ with error tending to zero. These comparisons are public.
The labs now have a guess for every disagreement. Only local
binary additions, ancillas, readouts and classical messages
were used, with no prior entanglement. Parity projections
are defined on every label. Shortage, small $`N`$ and wrong
guesses can be charged in full.

## Why the checks leave a gain

Condition for analysis on the actual errors. On each
error-free retained group an orientation change must flip
all $`t`$ positions. On a group of singletons the loss fixes
the orientations. Thus for $`m`$ error-free groups, the
remaining code on the $`m`$ group bits is the kernel $`C`$
of the check matrix restricted to their columns. Its
codimension is at most $`s`$. The [exact conditional formula](linear.md#exact-conditional-overlap)
applies with each free coordinate repeated $`t`$ times.
The multiplicative increase over the ranks from simply
revealing both orientations is

```math
W_C(z),\qquad z=(9/16)^t .
```

This is achieved by one joint PPT test on the conditional
state. Given the guessed error word, Alice can report the
orientations on the supposed singleton positions, which
on a correct guess were already fixed by their loss.
The two orientation cosets on the remaining positions are
known from the reports. Perform the corresponding complete
test, including local projection onto the expected subspaces
and failure elsewhere. On a correct guess no added cost
arises from reading the inferred labels. On any wrong guess
count zero overlap. This argument uses the actual mixture,
without an oracle for the error word.

The elementary binary weight identity gives

```math
W_C(z)=2^{-\mathop{\mathrm{codim}}\nolimits  C}(1+z)^m
           \sum_{u\in C^\perp}\left(\frac{1-z}{1+z}\right)^{|u|}
            \ \ge\ 2^{-s}(1+z)^m .
```

To verify, expand the indicator of $`C`$ as the average of
the signs $`(-1)^{u\cdot x}`$ over its dual, then sum over
each bit of $`x`$. The displayed powers are nonnegative.
The zero word also gives $`W_C(z)\ge1`$.

Since $`m/N\to1-q`$, the gain per original five-hit pair
over $`12/5`$ bits is at least

```math
\Delta_t=\frac{a_t}{t}
 \left[(1-q)\log_2(1+(9/16)^t)-h_2(q)\right]_+ .
```

In this argument choose a slightly smaller fixed log rank
on typical banks, convert any surplus downward and output
a product on shortage. Let the bank grow, then let the
syndrome and output slacks vanish. The conditional test
gives unit overlap when the chosen rank is below its
threshold. The code is chosen by existence, with no
efficiency claim.

At $`t=1`$ the bracket before clipping is negative. At two
it is positive. At three the sign is equivalent to

```math
[64(1+(9/16)^3)]^{64}>65^{65}.
```

This gives $`\Delta_3=0.02045370\ldots`$ bits per five-hit
pair. Adding four hits at three bits each, the whole
rate is at least $`8/3+5\Delta_3/9=2.678029835\ldots`$,
with small-survival coefficient $`3/16`$ times this rate.
The block limit comes first. The improvement is over the
specified readout criterion. A different [local protocol](local.md)
that does not require this readout already does better on
the measured input.

## Optimality within the two-stage experiment

The [complete product construction](packing.md#mixed-losses-on-any-orientation-code)
now gives the same lower rate even for SEP. A loss of at
most one bit on the whole retained bank vanishes. Here
is a matching converse even for PPT processing. It uses the [linear-code inequality](linear.md#the-coding-inequality) with an erasure probability chosen for the remaining groups.

After the first reports let $`H`$ be **any** fixed matrix for
the retained $`N`$ groups, possibly chosen using those reports
and public coins. Define $`L(u)`$ to be the expected binary
rank of the submatrix of $`H`$ on columns selected independently
with probability $`u`$. Then $`L`$ is increasing and
$`N`$-Lipschitz by coupling with common uniform random
numbers. Put $`c=(1-q)\log_2(1+z)`$. Write $`e`$ for the
retained group error word, and $`C`$ for the kernel
restricted to its zero positions as above. We have
$`\mathrm{𝔼}\log_2 W_C(z)\le Nc-L(c),\qquad H(He)\le L(h_2(q)).`$
For the first inequality apply the coordinate rounding
of [the weight polynomial](linear.md#the-coding-inequality)
conditional on the zero positions. Averaging the selection
of those positions gives independent column inclusion with
probability $`c`$. Dimension of a shortened kernel is size
minus rank. For the second, send a uniform word of
$`\ker H`$ through flips of probability $`q`$. Its residual
entropy is $`H(e\mid He)=Nh_2(q)-H(He)`$. On erasure
with probability $`h_2(q)`$ it is $`Nh_2(q)-L(h_2(q))`$.
The latter is smaller or equal by the same binary
information comparison as before.

It follows that
$`\mathrm{𝔼}\log_2 W_C(z) \le N[c-h_2(q)]_+ + H(e\mid He).`$
The last entropy is negligible per input if the two
syndromes recover the retained differences reliably.
Average over the first reports and the matrix, given
which the error bits still have the stated independent
law. The first syndrome carries no extra information
about $`e`$. With the actual differences supplied in the
upper bound, each type has overlap at most
$`\min(1,2^B W_C(z)/K)`$ where $`B`$ is the log rank from
revealing both orientations on **all** positions. This
uses the product comparison on the rejected groups and
the exact conditional test on the retained ones.
If the mean overlap tends to one then
$`B+\log_2 W_C(z)\ge\log_2 K-1`$ with probability tending
to one. Taking expectations proves that the gain cannot
exceed $`\Delta_t`$. This argument needs no assumed
concentration of the weight polynomial.

The best fixed group size is three. Indeed with $`s=4^t`$
the gain is the positive log of
$`[s(1+z)]^s/(s+1)^{s+1}`$ divided by $`t5^t`$.
For $`t\ge4`$ the bound
$`(4/5)^t\log_2(1+(9/16)^t)/t`$ decreases and is already
below $`1/50`$. The [exact finite signs](../checks/packing.py)
put three above two and above $`1/50`$.
This conclusion is for the specified experiment, with
complete orientation disclosure on the other groups and
one subsequent fixed linear check matrix on the retained
ones. It does not rule out more adaptive decisions.

## What an ordinary local repair can retain

After correctly learning the disagreement word, the
mixed positions have their orientation bits at **both**
labs. Each mixed position has two axes. On each axis
Alice announces an ordered split into two pairs for each
half, uniformly subject to splitting her occupied majority
pair. Bob reports the part containing his survivor. For
one fixed orientation the hidden active loss has the other
part. The passive singleton is also lost. Alice can infer
both losses after this report and can tell Bob whether
their parts coincide. When they do, either orientation
works equally well with the same losses. When they do not,
the report and the losses fix the orientation. Alice may
then reveal it. The common within-part survivor index
gives a pure qubit pair in either case. These operations
use only her occupied labels, Bob's survivor and their
messages. A wrong initial guess is again charged in full.

In the independent uniform label law the passive singleton
has a fair part independent of the active loss part. More
explicitly, for either orientation and any fixed admitted
division the lost active site is uniform among four sites,
the survivor uniform among the two in the opposite part,
and the passive lost site independent uniform. Both
orientations have the same amplitudes on a common loss
when the parts coincide. Thus each axis preserves the
orientation with probability $`1/2`$, independently even
conditional on a prescribed orientation string. Conditional
on the known losses and messages these erasures leave
uniform amplitudes on precisely the surviving affine
subspace. On success Alice can coherently separate her
loss labels from the identified within-part indices and
the orientation. No joint readout of a loss is needed.

Consequently a retained error-free group keeps its free
orientation with probability $`4^{-t}`$. Conditioned on
the erased bits revealed by Alice, the number of surviving
bits minus the rank of the check matrix on them gives the
additional pure Bell yield. For the random dense check
matrices used above this normalized extra yield tends to
zero. Indeed $`(1-q)4^{-t}=q< h_2(q)`$. With high probability
there are fewer surviving bits than checks by a linear
margin. Conditional on their positions a union bound
over nonzero vectors gives full column rank except with
exponentially small probability. Before the syndrome
measurement the latent labels and the auxiliary independent
splits are independent of the matrix. The argument can be
made on the experiment with the true word supplied and
the same subsequent split choices, then count the probability
of a wrong guess. Both the decoding and rank conclusions
hold for a common sequence of deterministic matrices by
averaging. Sparse or differently chosen checks need a
separate argument.

The ordinary repair therefore misses the assisted gain for
a specific reason. The test on an orientation change has
relative weight $`9/16`$ under the PPT comparison. The local
split retains the two-axis coherence only a quarter of the
time. Neither number is an upper bound on what every local
method can do with the remaining signals.
