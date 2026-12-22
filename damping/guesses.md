# A return to the same three signals

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

A branch on which Alice guesses every missing position
correctly can carry **5.099940 bits**. The mean including
her wrong guesses is only **2.092246 bits**. The good
branch is genuinely coupled across all three signals
at both laboratories. Even the best way to make this
kind of guess, with arbitrary distillation afterward,
cannot reach 3 bits in any of the four versions below.
Independent processing gives 3.877444 bits rounded.
These numbers are per triple. Rates use base-two logs.
The numerical entropy calculation uses natural logs
internally and converts to bits.

## Two ways to obtain the signal

Use independent qubit amplitude damping, with survival
$`v`$ and Kraus operators $`\mathrm{diag}(1,\sqrt v)`$ and
$`\sqrt{1-v}|0\rangle\langle1|`$. Alice prepares the
uniform coherent sum of the ten pairs of occupied
positions among five and retains orthonormal word
labels. Bob receives the sites, measures only their
total excitation count, and announces it. Each
one-survivor history has amplitude
$`\sqrt{v(1-v)/10}`$ before conditioning. The success
probability is $`2v(1-v)`$. The normalized conditional
state with inaccessible losses retained is

```math
\frac1{\sqrt{20}}\sum_{x\ne e}
                  |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

This is also exactly the residual state in the
[three-plus-five split](groups.md#the-split-that-survives).
In that experiment Bob has already counted one
survivor from three excitations among eight. Alice
uses all 56 choices of a three-site part, with squared
weight $`1/30`$ on each word meeting the part once
and zero otherwise. Each word qualifies 30 times.
At each choice 30 words survive, giving 90 histories.
Bob reports only which side contains his survivor.
The 30 histories on the three-site side factor as
a maximally entangled qutrit times a passive pair
label shared with the loss. The 60 on the five-site
side are the 20 terms above times a passive label
with three choices. The tensors separate by local
relabeling. There is no granted loss measurement.

## The actual reports

Group successive one-count outputs in threes by
public arrival order. There are 8,000 histories
$`(S,x,e)`$, with $`x\in S`$ and $`e=S\setminus x`$
coordinatewise. Each has probability $`1/8000`$ in
the squared-amplitude law. Labels at the labs span
1,000 words and 125 survivor strings. Use diagonal
Kraus operators with the **square roots** of the
following probabilities, with no other phases.
Label all sites by residues 0 through 4.

1. In two versions Alice first reports $`t`$, the
   sum of her six labels modulo five. Translate the
   first coordinate of all positions by $`-3t`$.
   The new occupied sum is zero. The other two
   versions skip this step.
2. Bob either reports the full sum of his three
   survivor positions modulo five or gives its sign.
   The plus sign has likelihood 1 on residues 1 and 2,
   0 on 3 and 4 and $`1/2`$ at 0. Minus is complementary.
   Denote the actual message likelihood by $`b(x)`$.
   Conditional on the word at this point, survivors
   have probabilities $`b(x)/\sum_{y\in S}b(y)`$.
   With the initial report the sign is fair on
   **each word** because the involution exchanging
   survivor and loss negates the sum.
3. Alice announces a guess $`d`$ of the loss string.
   On word $`S`$ give $`d=S\setminus y`$ the probability
   $`b(y)/\sum_{z\in S}b(z)`$ for each $`y\in S`$.
   This reply uses only her labels and the message.
   At zero denominator put the word on a distinct
   rejection outcome. These columns are needed even
   though that report and word cannot occur together.
4. Bob returns to the same signals and reports the
   subset on which $`x_i=d_i`$. Keep every subset.

At every step a speaker's weights sum to one per
local input. Multiplying the weights so far and
normalizing on the original hits gives the posterior
at any prefix. Keeping the actual columns coherent
matters. In the physical purification two labels
determine the third, so the single-register spectra
are exactly the three posterior histograms on a
refined path. The signed reverse credit is $`H(S)-H(E)`$.

### Where the favorable branch went

| Reports | Total bits | Correct guess | Other guesses |
| --- | ---: | ---: | ---: |
| Sum, sign | 1.281445 | .835674 | .445771 |
| Sum, full | 2.122650 | 2.122650 | 0 |
| Sign only | 2.092246 | 1.129913 | .962333 |
| Full only | 2.122650 | 2.122650 | 0 |

In this order there are 5,500, 2,250, 1,900 and 2,250
positive-probability leaves. The probabilities of a correct
guess are $`29/128`$, $`19/32`$, $`3224201/14414400`$ and
$`19/32`$. The last two columns give contributions to the
total, including the probability of the respective cases.

There are no negative final credits. The zero fractions
in this order are $`63/128`$, $`13/32`$, $`493541/4118400`$
and $`13/32`$. A wrong guess on one coordinate in the
third experiment contributes .662684 bits to its mean.
Two wrong guesses contribute .299649. The full-sum
versions have the same final statistics because Bob's
sum and the guessed complement together already determine
the occupied sum on the reported support.

With no initial Alice message take plus, $`d=(0,0,3)`$
and no agreement. Its probability is $`3417/3640000`$.
At each lab reshape the accumulated squared column
norms with one signal as row and the other two as
column. On the first and second cuts Alice has a
minor with entries $`(180180,0,0,120120)`$ in common
integer units. On the last she has
$`(180180,0,288288,180180)`$. Bob's corresponding
minors in units of $`1/2`$ are $`(2,0,0,1)`$ twice and
$`(2,0,2,2)`$. All have nonzero determinant. The
[replay](../checks/guesses.py) prints their input indices.
The mass passing all six dependence tests is exactly
the correct-guess probability for each of the four rules.
A real matching on two signals with an independent
third fails on the third cut on both sides. The
[acyclic argument](acyclic.md) cannot be used to
exclude this three-signal interaction.

## The rate left at the reply

On each prefix with diagonal filters the smaller of
$`I(S;X)`$ and $`H(X|E)`$ bounds the continuation even
under completely PPT-preserving operations. Use
[the local-type and pure-state bounds](information.md).
On the first row, the mean $`I(S;X)`$ starts at
3.965784, falls to 3.965068 with Alice's sum, stays
there at Bob's sign, then falls to 2.773994 at the
reply and 2.206919 after the last subset. The
apparently cheap first step already reduces $`H(X|E)`$
to **3.678788**. After the reply $`H(X|E)`$ is
1.281445 although the mean signed reverse credit
there is −.906055. With no initial sum and only a
sign the mutual information sequence from Bob
onward is 3.934042, 3.097109, 2.510425.
For each message the drop is its conditional
information about the other laboratory's label.
The final reverse credit subtracts $`I(X;E)`$ on
the actual output. The checker also minimizes the
two available continuation bounds over stopping
rules by backward recursion. It never adds a
persistent marginal difference twice.

**The final subset achieves the full remaining
distillation rate.** Given $`S,d`$ it determines
$`x`$. Given $`E,d`$ it is already determined, since
$`x_i=d_i`$ exactly when $`e_i\ne d_i`$. Thus it
removes every $`H(X|S)`$ ambiguity while leaving the
mean $`H(X|E)`$ unchanged. After this report the
signed credit equals $`H(X|E)`$ on each branch,
attainable by reverse hashing. Even just after
Alice's reply the pure-state upper bound gives
the same number, including any joint continuation.
This holds for every diagonal reply distribution
on $`d\in S`$, not just the four numerical trials.

### Why choosing a better guess cannot suffice

For a given true loss $`e`$, prefix and reply $`d`$,
count all $`x'`$ different from $`e`$ on each coordinate
for which $`b(x') > 0`$ and $`d\in e\cup x'`$, respecting
the initial sum if present. Call the count $`N(e,d)`$.
This is an upper bound on the Schmidt rank in the
pure component at this loss. It ignores any extra
zeros of the reply. Given a word and Bob's message,
the true hit is distributed proportionally to $`b(x)`$.
The expected log count is linear in the distribution
of $`d`$ given the word and report. Maximize over the
eight guesses only after averaging over the unknown
hits on that word.
Explicitly a bound on the rate is

```math
\frac{1}{8000}\sum_S\sum_{\mathrm{Bob\ reports}}
          \max_{d\in S}\sum_{x\in S:b(x) > 0}
                   b(x)\log_2\,N(S\setminus x,d).
```

The maximum goes outside the sum over $`x`$. Since
$`2b(x)`$ is integral, compare the product of the
maximal integer powers to $`2^{48000}`$ to test three
bits. All four comparisons are strict.

| First Alice sum | Bob | Any guess upper | If given the right guess for free, same count estimate |
| --- | --- | ---: | ---: |
| Yes | Sign | 1.770967 | 3.678788 |
| Yes | Full | 2.252213 | 3.678788 |
| No | Sign | 2.972783 | 5.263152 |
| No | Full | 2.252213 | 3.678788 |

The last column is a diagnostic. It does not price
a legal procedure. The [different parity test](affine.md)
changes the message and final partitions. The
[noncommuting measurement](prefix.md#checks-in-the-original-coordinates)
also changes the physical effects. Neither beats
independent processing.

Run `python3 -BS checks/guesses.py`. This tests every jump
mask at three rational survival values, both split
factors on every choice of the three sites, the full
125,000 pairs for each ordered experiment and every
positive posterior by integer masses. The diagonal
operators have zero off-diagonal entries on the full
input. The full-residue choice has 250 word and
message pairs requiring the extra rejection, with
aggregate mass 6,250 on independent input labels of
weight one. The displayed entropies use 48-digit
decimal arithmetic. Each mass numerator is at most
$`8000\cdot 2\,\mathrm{lcm}(1,\ldots,16) < 2^{34}`$.
There are fewer than $`10^7`$ elementary entropy terms
per version, with natural logs of mass numerators
below 24 and term magnitudes below $`10^{12}`$
before summing. Correctly rounded decimal logs and
the triangle inequality give error below $`10^{-25}`$
bit on the calculated entropies before display rounding.
The test of the three-bit upper bound uses only integers.
For the decimal estimates in the last table the program
takes the top 80 bits of each product and accounts for
the shift. The truncation costs at most
$`2^{-79}/(16000\ln 2) < 1.5\cdot10^{-28}`$ bit.

## Physical rate and error

At fixed $`0 < v < 1`$ take a bank of $`N`$ five-site blocks.
If $`Y`$ is the number of bits per triple, the direct
matched rate in bits per channel use is

```math
R_5(v)=\frac{2v(1-v)Y/3+v^2\log_2 10}{5}.
```

Count zero is separable and two survivors give
a pure flat rank-ten state. Group one-counts
by public order, leaving at most two. Thus the
linear coefficient is $`2Y/15`$. The independent
partition measurement on each signal chooses a
size-two part crossed by the word, with six
equally weighted choices per word. Bob reports
the side of his survivor. The extracted ranks
are 2 and 3 with equal probability, giving
$`Y=3\log_2 6/2`$. To improve the linear coefficient
over three rails as $`v`$ tends to zero requires
**strictly** $`Y > 5\log_2 3/2`$. At equality the direct
rate still beats three rails at any fixed positive
survival because $`(\log_2 10)/5 > (\log_2 3)/3`$ in
the quadratic correction.

If instead the eight-site split is used, keep
the qutrits separately. On each parent one-count
the mean is $`Z=(\log_2 3)/3+2Y/9`$ bits. With
balanced processing at two survivors the rate is

```math
R_8(v)=\frac{3v(1-v)^2 Z+2v^2(1-v)\log_2 18+v^3\log_2 56}{8}.
```

The same strict threshold applies to the coefficient
of $`v`$ at zero. The [ordered ceiling](triple.md) on
$`Y`$ translates to slopes below .528243
and .528273, respectively. The two preparations
do not become interchangeable at finite survival.
Joint use of the qutrits as entanglement assistance
requires separate accounting.

For a fixed finite experiment reserve slightly
less than the typical numbers of each count
and each retained transcript. Since the samples
are independent across groups, the probability
of a shortage tends to zero, bounded for a
frequency deficit $`\delta`$ by $`e^{-2m\delta^2}`$
for $`m`$ independent trials for each event. Use
a product state on shortage. Hash positive
outputs in the indicated direction separately
with slack, by [Devetak and Winter, Theorem 10](https://arxiv.org/pdf/quant-ph/0306078#page=7).
The sum of errors over finitely many groups
and twice the shortage probability bound trace
norm error. A pure product of reported ranks
can be concentrated with less than one bit of
rounding loss on the whole product by a [local pure-state conversion](https://arxiv.org/pdf/quant-ph/9811053#page=1). There is no initial
entanglement, extra quantum link, or unreported
source of classical information. Classical
communication is free. Take large banks first
and then remove slack at each survival before
sending $`v`$ to zero.

For upper comparisons based on relative entropy,
pay for the log of each reported target rank
weighted by its probability and actual target
overlap, up to one bit per whole bank, by the
[repeated target test](groups.md#several-pairs-and-the-test-without-an-actual-first-bit).
This controls variable outputs and fails safely
on padded erroneous branches. A mean bound on
a hashing score alone is a bound on that
achievable functional. It does not exclude a
different asymptotic distillation rate.
