# Why an announced signed swap loses to independent processing

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

A count of compatible inputs gives an upper bound of about
2.821151 ebits per pair, above the 2.817711 needed to match
three rails. Yet **even joint PPT distillation after this
particular exchange of messages falls below independent
local processing**. On each fresh pair of one-survivor
eight-site blocks, Alice first announces a filter and Bob
then reports a parity. Their reliable rate $`Y`$ in ebits
per pair satisfies

```math
\begin{aligned}
 Y&\le\log_2(20/3)=2.736965594\ldots\\
  & < \tfrac23\log_2 18=2.779950000\ldots .
\end{aligned}
\quad\text{(1)}
```

The last value is [attainable locally](pool.md#threshold-and-matched-strategy)
by treating the two successes separately. The proof of (1)
removes 24 impossible inputs from a comparison while preserving
positivity under partial transpose (PPT). A [second proof](#how-physical-misses-reduce-the-forecast)
keeps the original site coordinates and gives the weaker
upper bound 2.776624. It explains what the count misses.

**The stronger bound already holds after Alice's particular
filter**, before Bob reports anything. The second proof uses
his parity measurement as well. The [Bob-first sign measurement](basis.md#a-sign-chosen-by-the-other-survivor)
has a different input. Neither proof gives the exact rate
of the filtered states, an upper bound for arbitrary first
measurements or a converse for the full channel.

## The physical signals and public reports

Use the uniform superposition of the 56 triples of occupied
sites among eight, with their labels kept coherently by Alice.
At survival $`0< v<1`$ the qubit Kraus operators
$`\mathop{\mathrm{diag}}\nolimits(1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$
give each one-survivor history amplitude $`\sqrt v(1-v)/\sqrt{56}`$.
The probability of this public count is $`3v(1-v)^2`$. Conditional
on it, the state with its hidden loss register is

```math
\frac1{\sqrt{168}}\sum_{|e|=2}\sum_{i\notin e}
 |e\cup\{i\}\rangle_A|i\rangle_B|e\rangle_E .
```

Take two independent such successes, one per axis. The labs
begin with no shared entanglement. On the first axis let $`X`$
exchange the sites in each of four disjoint pairs with a
real sign $`\epsilon=\pm1`$ per pair. The eigenmode of sign
$`s=\pm1`$ on a pair $`(a,b)`$ is
$`(|a\rangle+s\epsilon|b\rangle)/\sqrt2`$.
On the second axis let $`Z`$ be diagonal with four signs of each
kind. On Alice's side use the same modes on singly occupied
pairs and keep a double intact, counting it as both signs.
Let $`R,D`$ project onto the triples containing both signs on
the respective axes. Each has rank 48.

For each of the 105 matchings, 16 lists of exchange signs
and 70 choices of the four positive sites of $`Z`$, use weight
$`w=1/(105\cdot16\cdot70)`$. Alice's Kraus operator for this
index is $`\sqrt w(7/6)(R\otimes D)`$. She announces the index.
Bob measures

```math
H_m=(I+m X\otimes Z)/2,\qquad m=\pm1,
```

reports $`m`$ and keeps the entire projected state. The two
projectors sum to identity on all 64 inputs.

To check Alice's completeness, 60 of the 70 diagonal choices
admit a given triple. Averaging the exchange signs kills
each off-diagonal entry of $`R`$ since it must switch at least
one single occupation to its mate. A fixed triple contains an
internal matched pair with probability $`3/7`$, in which case
it always passes. Otherwise the three single occupations pass
with probability $`6/8`$. Both averages are thus $`(6/7)I`$.
Independence and the factor $`7/6`$ in the Kraus operator give
completeness. Alice's marginal on each original block is
$`I/56`$, so each announcement has probability $`w`$.

Permute sites on all three registers to relate matchings and
diagonal splits. Flipping the phase of one site on every
register that contains it changes one matching sign and
preserves every physical amplitude. Thus all settings reduce
to a fixed matching with positive exchanges and one diagonal
split. Changes of basis at the environment only evaluate a
partial trace. The labs receive no loss labels.

## Which sign remains after a collision?

On a matched pair transform all three singleton spaces by
the real basis above. A single occupation copies the same
mode to Bob or the loss register with coefficient one. For
a double with one survivor, the local tensor on Bob and the
loss is

```math
|a,b\rangle+|b,a\rangle
 =\epsilon\big(|+,+\rangle-|-,-\rangle\big).
```

Thus a hit of sign $`s`$ leaves the **same sign** in the loss
and has coefficient $`s\epsilon`$. After reducing to positive
exchanges, multiply each minus singleton by $`-\mathrm i`$
at Alice and by $`\mathrm i`$ at Bob and the loss register.
The copying terms are unchanged and both collision amplitudes
become positive. These phases preserve the projectors. See the
[balanced basis calculation](basis.md#a-local-calculation-with-the-environment-retained).

Encode the letters for vacuum, plus, minus and double as
elements of $`ℤ\times ℤ_2`$ on each pair,

```math
0\mapsto(0,0),\quad {+}\mapsto(1,0),\quad
 {-}\mapsto(1,1),\quad d\mapsto(2,0).
```

Use the direct product over the four pairs. On the diagonal
axis use ordinary integer occupancy vectors on the eight sites.
On either axis let $`a`$ be an accepted triple, $`b`$ a survivor
mode and $`e`$ a two-loss word in these coordinates. The physical
amplitude, in common units, is exactly the indicator of
$`a-b=e`$. Removing a hit from a double leaves the same
singleton sign. A hit on a singleton requires a matching sign
and an empty pair cannot supply a hit.

Write $`K`$ for the unnormalized reduced operator on an axis
after Alice's restriction. In rows $`r=(a,b)`$ and columns
$`r'=(a',b')`$ it has entries

```math
K_{r,r'}=\mathbf1\{a-b=a'-b'\text{ is a two-loss word}\}.
```

Each of the 48 accepted triples has three compatible survivors.
Thus the normalized state is $`K/144`$, with 72 compatible
rows of each survivor sign. Given Alice's announcement the
joint state is the product of these two restrictions. Either
parity has conditional probability $`1/2`$. Every full public
transcript has probability $`w/2`$ conditional on the two successes.

## Removing 24 impossible rows

On each axis first take

```math
C_{r,r'}=\mathbf1\{a-b=a'-b'\},\qquad
 (C^\Gamma)_{r,r'}=\mathbf1\{a+b=a'+b'\},
```

where $`\Gamma`$ transposes Bob. Both are direct sums of
all-ones blocks. The physical $`K`$ consists of entire blocks
of $`C`$, giving $`C\succeq K`$. Each axis has $`48\cdot8=384`$
rows. Keeping all rows would give the insufficient bound
$`2\log_2(8/3)`$.

On the matched axis consider a triple of three singletons.
In the pair $`j`$ carrying the minority sign, take Bob's mode
with the majority sign. There are $`4\cdot3\cdot2=24`$ such
rows from the choice of empty pair, minority pair and sign.

* The difference in pair $`j`$ is $`(0,1)`$, impossible for a
  two-loss word. A row with this difference must put its
  survivor in pair $`j`$, since Alice alone cannot have that
  coordinate.
* The sum there is $`(2,1)`$, also impossible for Alice alone.
  Any row with the same sum must again put the survivor there.
* In either partition the other two singleton signs are fixed
  and equal. Alice's restriction forces the opposite sign in
  pair $`j`$, fixing Bob's sign as well.

Each such row is therefore a singleton block in **both**
partitions. Subtract its diagonal projector from $`C_X`$, for
all 24 rows, to get $`Q_X`$. Leave $`Q_Z=C_Z`$ unchanged. The
subtracted projectors are invariant under partial transpose.
Thus $`Q_X\succeq K_X`$ and $`Q_X^\Gamma\succeq0`$, with the
same inequalities on the diagonal axis. The comparison
traces are 360 and 384, each split equally between signs.

Already at this point $`Q_X\otimes Q_Z\succeq K_X\otimes K_Z`$
and the left side is PPT. Dividing each by its own trace
gives a normalized PPT comparison with domination factor
$`360\cdot384/144^2=20/3`$. Thus (1) applies even if the
labs proceed directly to joint PPT processing after Alice's
announcement.

We can also check the bound separately on each parity.
Apply Bob's full parity projection, extended by identity
at Alice. Set

```math
\begin{aligned}
 M_m&=H_m(K_X\otimes K_Z)H_m,\\
 N_m&=H_m(Q_X\otimes Q_Z)H_m .
\end{aligned}
```

Tensor order and compression give $`N_m\succeq M_m`$. The
projection is local to Bob, so $`N_m^\Gamma\succeq0`$.
All cross terms within the chosen parity are retained.
The traces are $`144^2/2=10368`$ and $`360\cdot384/2=69120`$.
For each public transcript the normalized states satisfy

```math
\rho_m=\frac{M_m}{10368}\preceq\frac{20}3\,\sigma_m,
 \qquad \sigma_m=\frac{N_m}{69120},\qquad \sigma_m^\Gamma\succeq0.
\quad\text{(2)}
```

### Why the comparison applies to a whole bank

Use the same law of public flags on the comparison. Classical
copies of these records preserve PPT and the order inequality.
For $`k`$ independent measured pairs the factor becomes $`(20/3)^k`$,
even conditional on their flags. Let a joint instrument take
PPT inputs on every recorded branch to subnormalized PPT outputs,
with total trace at most the input trace. This includes
[completely PPT-preserving processing](sector.md) and hence
local operations and classical communication (LOCC).

For branch $`j`$ write $`p_j`$ for the true probability and $`F_j`$
for overlap with a maximally entangled target of rank $`D_j`$
on the normalized output. On a PPT state this overlap is
at most $`1/D_j`$, since the partial transpose of the target projector is
the swap divided by $`D_j`$. Apply positivity to (2) or its
pre-parity version, multiply each bound by $`D_j`$ and sum
the comparison traces. This gives

```math
\sum_j p_j F_j D_j\le (20/3)^k.
```

In particular a fixed target of rank $`D`$ has overlap at most
$`(20/3)^k/D`$. This proves (1) with exponential decay at every
fixed excess. A postselected outcome still carries its actual
probability.
The comparison with independent processing follows from
$`(20/3)^3<18^2`$.

## The forecast and a diagonal control

Replace the matched axis by another balanced diagonal split
with its corresponding Alice filter. This control and the
signed experiment have the **same** word and survivor
histograms after the bit. They differ in the loss register.

Any two of word, survivor and loss determine the third, so
each single-register spectrum comes from counts. A mixed-sign
loss on either axis allows three hits of each sign. A same-sign
loss on the matched axis allows two of each, including two
hits producing doubles. On a diagonal axis a same-sign loss
allows four of the opposite sign only. Before Bob acts either
choice has one-axis loss counts $`16\times6,\ 12\times4`$ out
of 144, and Alice and Bob have uniform marginals of ranks
48 and 8. After either parity report, each table entry means
multiplicity times count, with each eigenvalue equal to its
count divided by 10,368.

| Register | Signed swap | Both axes diagonal |
| --- | --- | --- |
| Alice | $`1152\times4,\ 1152\times5`$ | same |
| Bob | $`32\times324`$ | same |
| Loss | $`144\times8,\ 384\times12,\ 256\times18`$ | $`72\times16,\ 384\times12,\ 256\times18`$ |

For example the 12 same-sign losses on each axis combine to
give 144 loss pairs, each with eight hits under a signed swap.
In the diagonal control only half pass a given parity and each
has sixteen hits. The loss types are never announced.

After the bit there are 32 uniform survivor cells, with four
or five compatible cells per word pair. Their conditional
entropy given the word pair uses weights $`4/9,5/9`$, since
the word pairs with five hits are more likely. Subtracting
it from the five bits of survivor entropy gives the
[information bound](basis.md#the-phase-comparison-including-invalid-inputs)
in bits

```math
5-\frac{4\log_2 4+5\log_2 5}{9}=2.821151058\ldots .
```

This ceiling exceeds the three-rail threshold in both
experiments. Its two histograms cannot distinguish them.

For comparison, the signed reverse and forward coherent
information in bits are $`S(A)-S(E)`$ and $`S(B)-S(E)`$,
since the joint state including the loss register is pure
on each transcript.

| Stage | Reverse | Forward |
| --- | ---: | ---: |
| After Alice, either experiment | 1.610025000 | −3.559900002 |
| After Bob, signed swap | 1.601101059 | −4.559900002 |
| After Bob, diagonal control | 1.712212170 | −4.448788891 |

## How physical misses reduce the forecast

A second way to see the shortfall uses the original
site basis. For one axis write

```math
\begin{aligned}
 V|e\rangle&=\sum_{i\notin e}|e\cup\{i\},i\rangle,\qquad P=VV^*/6,\\
 Q&=\sum_{t,i\notin t}|t,i\rangle\langle t,i|,\qquad L=P+Q/6 .
\end{aligned}
```

Here $`t`$ ranges over physical triples. The miss projector $`Q`$
is defined in these coordinates and is distinct from $`Q_X,Q_Z`$.
The true state is $`P/28`$. The operator $`6L`$ is separable by
the [independent opposite site phase average](first.md#the-two-states-on-the-actual-pair).
Let $`F`$ be the product of Alice's $`R\otimes D`$ and Bob's
$`H_m`$ on their respective labs, omitting Alice's scalar.
Put

```math
H=P\otimes P,\quad A=FHF,\quad
 B=F(L\otimes L-H)F,\quad r=64/9 .
```

The normalized conditional true and comparison states are
$`A/288`$ and $`(A+B)/(288r)`$. The first trace follows from
10,368 histories divided by 36. For the comparison,
$`\mathop{\mathrm{Tr}}\nolimits_B L=(8/6)I`$ and
$`\mathop{\mathrm{Tr}}\nolimits_B[(I\otimes Z)L]=0`$. Thus its Alice marginal
after the parity test is uniform on the product of the two
accepted supports, with unnormalized trace
$`48^2(8/6)^2/2=288r`$.

Apply [marginal subtraction](first.md#a-local-marginal-can-be-subtracted)
to the separable comparison. The joint divergence is $`\ln r`$
less the logarithmic overlap term below. The Alice divergence
is that of her histogram from uniform on $`48^2`$ words.
Subtracting it gives the upper bound in nats

```math
\underbrace{\ln32-\frac{4\ln4+5\ln5}{9}}_{\text{information bound}}
 -\frac{\mathop{\mathrm{Tr}}\nolimits A[\ln(A+B)-\ln A]}{288}.
\quad\text{(3)}
```

This applies to joint processing of the whole flagged ensemble
by the [repeated target argument](first.md#why-this-bounds-a-rate).
The second term uses the **original** miss projector. A phase
comparison in the transformed modes that separates all valid
and invalid inputs would erase this term.

On axis two the full $`F`$ is diagonal in the occupied and
surviving labels. Every term containing $`Q`$ on that axis stays
in a separate block. On the remaining inputs the second-axis
loss $`f`$ indexes orthogonal blocks preserved by both operators.
This is a decomposition of a trace, with no access to $`f`$.
Write $`P_f=V|f\rangle\langle f|V^*/6`$. In block $`f`$,

```math
A_f=F(P\otimes P_f)F,\qquad B_f=F(Q\otimes P_f)F/6.
```

With $`U=I`$ or $`X`$ let $`R_U=R\otimes U`$ on axis one.
Contraction of $`F`$ against the normalized second loss vector
gives $`K_f=R_I/2`$ for a mixed loss and
$`K_f=(R_I+m s R_X)/3`$ for a same-sign loss, where $`s`$ is
the common sign of the four allowed second-axis hits. This follows
from the three-plus-three or four-plus-zero counts. With
$`\|\cdot\|_F`$ the ordinary Frobenius norm we get

```math
\mathop{\mathrm{Tr}}\nolimits A_f B_f=\|Q K_f P\|_F^2/6,\qquad
 \|B_f\|\le\|K_f\|/6 .
```

The first identity follows by contracting $`F^2=F`$ on both
sides. For the second, $`6B_f`$ and $`QK_f Q`$ have the same
nonzero spectrum since they are Gram products in opposite
orders, using the normalized vector $`V|f\rangle/\sqrt6`$ on
the second axis.

On the original inputs we have

```math
\|Q R_I P\|_F^2=2,\qquad \|Q R_X P\|_F^2=14,\qquad
 \langle Q R_I P,Q R_X P\rangle_F=0 .
```

To see this, use the 28 columns of $`V/\sqrt6`$. On a triple
in three distinct blocks $`R`$ has diagonal $`3/4`$ and connects
exactly the three two-site flips with magnitudes $`1/4`$, by
subtracting the all-plus and all-minus modes. In $`R_I`$ a miss
requires flipping the hit, of squared weight $`2/16`$. In $`R_X`$
it requires leaving the hit unchanged, of squared weight
$`10/16`$. There are 96 such histories. On the remaining 72
histories $`R`$ is identity. Only the 24 hits outside a double
give a miss under $`X`$. At fixed loss the Bob outputs within
either calculation are distinct. Between calculations the
same output would require switching the hit to its mate,
which changes the parity of the number of flips, precluding
a common triple. This proves all three formulas.

| Second loss | Blocks | $`\Vert A_f\Vert`$ | Upper bound on $`\Vert B_f\Vert`$ | Sum of $`\mathop{\mathrm{Tr}}\nolimits A_f B_f`$ |
| --- | ---: | ---: | ---: | ---: |
| Mixed | 16 | $`1/2`$ | $`1/12`$ | $`4/3`$ |
| Same | 12 | $`1/3`$ | $`1/9`$ | $`32/9`$ |

The $`A_f`$ norms are the largest history counts at fixed $`f`$
divided by 36. Write $`a=\|A_f\|`$ for the operator norm on
either row, so $`B_f\preceq(a/3)I`$. As in the
[resolvent estimate](first.md#cost-of-overlap), the contribution
of this block to the trace in (3) is at least

```math
\mathop{\mathrm{Tr}}\nolimits(A_fB_f)
 \int_0^\infty \frac{s\,ds}{(s+a/3)(s+a)^2}
 =\frac{3(2-\ln3)}{4a}\mathop{\mathrm{Tr}}\nolimits(A_fB_f)
 \ge\frac{2}{3a}\mathop{\mathrm{Tr}}\nolimits(A_fB_f).
```

Indeed for $`Z_s=A_f+sI`$ the difference
$`Z_s^{-1}-(Z_s+B_f)^{-1}`$ dominates
$`[s/(s+a/3)]Z_s^{-1}B_f Z_s^{-1}`$ by the resolvent identity,
and $`A_f Z_s^{-2}\succeq A_f/(s+a)^2`$. Integrate on $`s>0`$,
taking the trace on the support. Use $`\ln3<10/9`$.

Thus the extra deduction in (3) is at least
$`(16/9+64/9)/288=5/162`$ nats. The resulting upper bound
is 2.776623433… ebits per pair. For strict comparison with
$`2\ln(18)/3`$ in nats, use

```math
\frac{2^{31}}{5^5 3^{12}}
 < 1+5/18+(5/18)^2/2<\exp(5/18).
```

With both axes diagonal the overlap trace is **zero** because
$`F`$ preserves physical membership. The [exact PPT rate of the control](ppt.md)
is $`2.820308853\ldots`$ ebits per pair. This uses the larger class of
PPT operations.

## Return to channel uses

At fixed $`0< v<1`$ let $`n_k`$ count the eight-site blocks with
$`k`$ survivors among $`n`$ independent probes. The probability
for one block is $`\binom3k v^k(1-v)^{3-k}`$. Form
$`\lfloor n_1/2\rfloor`$ pairs in public order. As the bank
grows, the number of such pairs per physical channel use
concentrates at $`3v(1-v)^2/16`$. Counting **only** the prescribed
paired outputs, (1) therefore gives the per-use upper bound

```math
\frac{3v(1-v)^2}{16}\log_2(20/3).
```

If the other counts are retained for joint processing,
the zero count is separable, an unpaired success costs
at most three bits per bank and counts two and three cost
at most $`\log_2 28,\log_2 56`$ bits each by Bob's dimension.
Indeed dephasing these extra receiver spaces gives separable
comparisons dominating the actual states divided by their
dimensions. With these factors included in the target test,
a pair ceiling $`Y`$ in ebits gives a per-use upper bound of

```math
\frac{3v(1-v)^2Y/2+3v^2(1-v)\log_2 28+v^3\log_2 56}{8}.
```

Take the bank limit before sending $`v`$ to zero. The coefficient
from (1) is at most $`(3/16)\log_2(20/3)=0.5131810489\ldots`$.
The weaker bound from (3) alone gives at most 0.520617.
Three rails earns $`\log_2(3)/3=0.5283208335\ldots`$, since a
single excitation across three sites gives a maximally
entangled state of rank three on survival. Equivalently
the required pair threshold is $`16\log_2(3)/9`$. The strict
comparison with (1) follows from $`20^9<3^{25}`$.

## Two ways to check the calculation

Run these commands from the repository root.

```sh
python3 -B checks/parity_trace.py
python3 -B checks/rival.py
```

The [integer check](../checks/parity_trace.py) uses the Python
standard library. It sums the full instrument averages over all
settings. At a fixed matching it reconstructs the amplitudes
from physical site triples, summing cancelling terms **before**
testing phases. It checks the two-loss blocks, every nonzero
partial transpose entry, the count of 24 rows, both parity
traces and the integer rate comparison. Only the displayed
logarithmic coefficients use floating point.

The [NumPy check](../checks/rival.py) reconstructs the qubit
amplitudes at $`v=0.37`$, tests the signed changes of basis,
checks completeness and counts both outcomes in each
experiment. Its absolute tolerance for numerical identities
is $`10^{-10}`$. Integer Gram products and rational arithmetic
check the two overlap sums and the zero control. For the
overlap one must sum the projected amplitudes coherently
over the second axis **before** squaring, including its
normalized loss projection. Squaring the two sign contributions
separately would change the answer.
