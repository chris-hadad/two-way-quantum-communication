# How to upper-bound every conversation on one input

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#matching-quantum-states)

At eight flags the [two matching preparations](same-marginals.md)
can be specified by two lists of binary words. Use all even-parity
words on high. On low use just six words, written as integers
from 0 to 255,

```math
                     0,\ 252,\ 227,\ 155,\ 86,\ 45.
```

In both cases we also put a small amplitude on the entire
cube. The main difficulty is bounding the low yield with no
restriction on how Bob groups survivor words into answers.

[The example](#six-words-at-eight) · [All lengths from 36](matched-long.md)
· [The numerical checks](../checks/README.md#matching-quantum-states)

## Matching positive amplitudes

Let L be a nonempty code in the n-bit cube. Write
$`p=|L|/2^n`$ and use unit vectors $`|L\rangle`$ and
$`|+\rangle`$ uniform on the code and the cube respectively.
For $`0<\eta<1/2`$ take the single vector

```math
 \begin{aligned}
 u &= a|L\rangle+c|+\rangle, & a&=\sqrt{1-\eta},\\
 c &=\sqrt{\eta+(1-\eta)p}-a\sqrt p , & \beta&=c^2 .
 \end{aligned}
```

Its norm is one since $`c^2+2ac\sqrt p=\eta`$. All entries
are positive. The logical word in squared amplitudes has law

```math
           (1-\beta)U_L+\beta U_{\rm cube},\qquad 0<\beta<\eta .
```

Indeed the interference is uniform on the code. The two
preparations use the same $`\eta`$ but generally **different**
values of $`\beta`$.

Require the code to project uniformly onto every set of up to
t positions and have minimum distance greater than t. On j such
positions the code vector has reduced matrix $`I/2^j`$.
Two distinct codewords cannot agree outside those positions.
This is the [irredundant array construction](../REFERENCES.md#entanglement-and-reduced-states).
Each entry of the partial trace of $`|L\rangle\langle+|`$ is
$`\sqrt p/2^j`$, because each fixed projection has
$`|L|/2^j`$ completions. Adding the cross terms gives exactly
the [required matrix](same-marginals.md#how-one-bit-becomes-a-physical-block).

## An identity that pays for the loss

Use the [ordered experiment](same-marginals.md#which-optimum-is-being-compared)
on N flags, which may include several collections. Let
$`F=(S,R)`$ be the two messages. Given E and F draw W independently
from the same law as X there. Write A for the original pair word
and B for the pairs of W with E. Use P for the resulting law of
$`X,B,S,R`$. Compare with

```math
 Q(x,b,s,r)=5^{-N}b_s(x)\pi(b)q_s(r\mid b) .
```

Here $`b_s(x)`$ is the first likelihood on the original word,
$`\pi`$ the preparation law on pairs, and q the reply.
Completeness makes Q a probability law. From x, b and r recover
w as the endpoints of b on the sides of x, and e as the opposite
ones. This works under Q even if x is outside b.

On every positive P atom, writing a for the pairs of x with e,

```math
 \frac{P}{Q}=
 (5/2)^N\frac{\pi(a)q_s(r\mid a)}{\pi(b)q_s(r\mid b)}
                   P(w\mid e,s,r).
```

The denominator is positive since W comes from that same row.
The logarithms of the pair and reply factors cancel in the mean
by exchange of the two draws. With $`C=\ln(5/2)`$ this gives

```math
           NC-Y=D_{\rm KL}(P\Vert Q),\qquad Y=H(X\mid E,F).
```

In particular, after dropping the messages the reference is a
uniform word X independent of a pair word B of law $`\pi`$.
We can test their compatibility even if the messages couple
every position. No laboratory draws W.

## A weighted compatibility test

First take the low law **uniform on its logical code** before
adding the positive component. For a fixed observation x, b
let v be the bit word of b. At each coordinate try either
endpoint of the pair as the putative loss, excluding the
observed x there. Record how the bit of the new edge differs
from the bit of the pair. Under the reference, for every fixed
pair there are five equally likely observations.

| Observation | Possible bit changes | Count |
| --- | --- | ---: |
| Endpoint of the pair | Only 0 | 2 |
| Third name forcing a change | Only 1 | 1 |
| Either of the other names | 0 or 1 | 2 |

For example, for the pair 0 and 1, the name 3 forces a change.
Translating, reflecting and multiplying the names by two modulo
five covers every pair. Multiplication by two exchanges the
colors and preserves changes. Under Q the rows of this test
at different positions are independent conditional on b.

For each candidate codeword z compatible at every tested
position, write d for its Hamming distance from v and j for
the number of positions forcing a change. Give the candidate
weight $`2^{j-d/2}`$. Let f be the maximum weight, zero if no
candidate exists.

Under P the word of A is always a candidate. At a change,
the original survivor, second survivor and loss are three
different names. The two edges at the loss have different
colors. The edge between the survivors has exactly one of
those colors. Thus one direction forces a change and the
other permits either value. On exchanging X and W the true
weight becomes its reciprocal, since j becomes $`d-j`$.
The true mean log weight is zero. The maximum has nonnegative
mean log weight.

Comparing P with the normalized measure proportional to f times
Q now gives

```math
                NC-Y\ge -\ln \mathrm E_Q f .
```

The zeros of f are P-null. One can use unit weights throughout,
or multiply tests on disjoint groups when each true projected
word is a candidate. The log cancellation only needs a swap
of the **whole** word. Under Q the expectations factor for
independent groups of pairs and independent uniform survivors.

For a binary linear code the changes from v run through the
code itself. Bounding the maximum by the sum gives

```math
 \mathrm E_Q f\ \le\ S(L)=
 \sum_{u\in L} (4/5)^{n-|u|}(\sqrt{.32})^{|u|}.
```

Here $`|u|`$ is the number of ones. A zero allows four names
out of five. A one costs $`\sqrt2/5+2/(5\sqrt2)`$ with the
weights above. The [longer construction](matched-long.md)
uses this estimate. The short examples keep the maximum.

## Restoring all positive entries and allowing joint messages

Let A₀ denote a lower bound on the code deficit for one
collection from the last test. For analysis of the squared
law alone adjoin an independent branch bit per collection,
selecting the cube with probability $`\beta`$. This represents
the distribution computed from the **one** amplitude vector.
There is no reading or erasure of these bits.

For r independent collections let J be the entire vector of
bits. Given J, the same kernels remain complete on all words.
Run the identity on all $`N=rn`$ flags and multiply f over the
code collections, using one on the rest. The reference still
factors on the tested variables after summing both joint
messages. Each code collection therefore pays at least A₀.
Going from $`H(X\mid E,F,J)`$ back to the actual yield costs
at most $`H(J)=rh(\beta)`$, where h is binary entropy in nats.
Consequently, for positive A₀,

```math
       NC-Y_{\rm low}\ge
       r\big[(1-\eta)A_0-h(\eta)\big].
```

If the high input's logical entropy costs at most B₀ nats
relative to the cube, [silence](same-marginals.md#a-silent-lower-bound)
wins by at least the following number of nats per flag,

```math
 \frac{(1-\eta)A_0-h(\eta)-B_0}{n}
                    -\tfrac12\ln(25/24).
```

This proves the comparison against every joint kernel on
all r copies at once. The same proof adds the corresponding
bank bounds over independent collections of different sizes.

## Six words at eight

Use the two lists at the top of this page with $`\eta=.001`$.
The high code has index two and costs at most $`B_0=\ln 2`$
by concavity of entropy. On low every column is balanced and
every pair of words has distance at least four. Thus t is one.
On any five or more positions all six projections are distinct
and $`\ln 6>8\ln(5/4)`$. On two to four positions even a pair
of columns has entropy above $`4\ln(5/4)`$ since its four counts
are 2, 2, 1 and 1 in some order. One position is uniform. This
proves the initial entropy test for every subset by concavity.
Even parity has uniform projections on every proper subset and
passes on the whole word too.

For each of the six values v, use all $`3^8`$ patterns in the
table. A pattern with j forced changes represents $`2^{8-j}`$
choices of x. Of the compatible candidates take one of smallest
distance d. Multiply its weight by 16 to clear all denominators.
The [two integer sums](../checks/marginals/words.py) give

```math
     \mathrm E_Q f=
       \frac{9183232+1878016\sqrt 2}{16\cdot6\cdot5^8}
       < .315711 .
```

Use $`A_0=-\ln\mathrm E_Q f`$. Even charging .008 for the
branch entropy gives a gap above **.0359 nats per flag**.

## Nine through thirty-five

Keep even parity high, t equal to one and $`\eta=.001`$.
For ten positions multiply the six-word code by a repeated
independent bit on the last two positions. At all other
lengths here repeat $`k=\lceil n/3\rceil`$ independent bits
in groups of two or three, with $`3k-n`$ pairs. Each group
met by a subset pays a bit of initial entropy on at most
three positions, and $`\ln 2>3\ln(5/4)`$.

Use the preceding weighted maximum on the six-word factor
when present. For a repetition group of size j use the
unweighted test. It allows no changes or changes everywhere.
The probability of success under Q is

```math
              (4/5)^j+(3/5)^j-(2/5)^j ,
```

subtracting the overlap of entirely free choices. Take A₀
to be minus the logarithm of the product of the factors.
[Checking the finite list](../checks/marginals/bounds.py)
gives more than .0359 nats per flag throughout.
[Continue to the two longer ranges](matched-long.md).
