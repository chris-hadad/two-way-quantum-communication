# A bit with a different bias on every word

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#short-bank)

Bob has two survivors, each with a name from 0 through 4. He
sends one bit. On names i and j the probability of the first
answer is

```math
p(i,j)=\frac{i+5j}{24}.
```

All 25 probabilities differ. Even if Alice designs the input
and tailors her joint reply to this bit, **the yield is strictly
below the best yield with Bob silent**. An example on eight
saved blocks uses 390,625 distinct probabilities and also
falls strictly short. Treat the
names as the base-five digits of a whole word x and set

```math
p(x)=\frac{\sum_{i=1}^8 5^{i-1}x_i}{5^8-1}.
```

Both examples use one sum for the first answer and the same
sum with each digit replaced by its complement to four for the
second. This gives a way to bound reports well beyond the
[two distinct input rows](two-noisy.md) of a noisy binary property.
The argument works at every length, including lengths where
[other reports beat silence](gain.md#a-weak-test-of-three-survivors).

## The condition on each answer

Use the [ordered five-site experiment](first-tests.md). On n
saved blocks, Alice prepares any one joint law $`\pi`$ on words
a of unordered pairs. Each of the $`2^n`$ orientations gives
survivors x and opposite losses e with the same probability given a.
Bob reports s. Alice replies with cuts r separating each pair.
She may use any joint probabilities $`q_s(r\mid a)`$ on these
cuts, including cuts isolating one name. She has to use the
same rule for every orientation of a. Each history has weight

```math
2^{-n}\pi(a)b_s(x)q_s(r\mid a).
```

For each answer s separately, partition the positions into groups.
Let its likelihood $`b_s`$ be a product with **one factor per
group** I of the form

```math
\left(\prod_{i\in I}\mathbf{1}_{x_i\in C_i}\right)
                     \sum_{i\in I}u_i(x_i),\qquad u_i\ge0.
```

Each $`C_i`$ is any set of names. The partition, sets and functions
may all change with s. Include zero columns if desired. The finite
table must sum to one at **every** x, and the replies must be
complete even on inputs of zero probability. One can continue an
aborted history with legal cuts for an upper bound.

On two blocks each column can thus be a product of arbitrary
nonnegative functions or a sum restricted to a rectangle. Even
if some summands are signed, a nonnegative sum on a nonempty
rectangle has the displayed form. Subtract the minimum of each
function there, then add the sum of those minima back to one
function. The minima occur simultaneously, so their sum is
nonnegative.

Use one positive diagonal square root per actual outcome in
each lab. Bob can then reveal the survivor sides and Alice
the opposite names, as in the [yield calculation](first-tests.md#which-measurement-is-being-tested).
Under the condition above the yield on repetition satisfies

```math
 Y=H(X\mid E,S,R)\le\frac n2\ln6 .
```

This is the [optimized silent yield](first-tests.md#two-benchmarks).
Per block the bound in ebits is $`\tfrac12\log_2 6`$, below the
$`\tfrac56\log_2 3`$ needed to match the leading three-rail rate
in the two constructions there, since $`6^3<3^5`$.

Call a tuple of cuts **neutral** if each cut splits two names
from three and every likelihood is constant on each of the
$`2^n`$ boxes formed by choosing one side per cut. The constants
may vary between boxes and may vanish. With a free preparation,
a tie is possible exactly when there is a neutral tuple. Neither
base-five example can be constant even on one such box.

The [box estimate](additive-boxes.md) proves the bound with
one [two-by-three calculation](additive-grid.md).
The [equality proof](additive-ties.md) also tells which fixed
preparations allow a tie.

## Why the square root matters

The operation for s multiplies each amplitude by
$`\sqrt{b_s(x)}`$. In the first example the contributions to
the numerator at $`(0,1)`$ are 0 and 5. At $`(1,0)`$ they are 1
and 0. In the joint state of Alice and Bob at a common loss,
the single root multiplies the off-diagonal entry between
these histories by $`\sqrt5/24`$ before normalization.
Measuring which summand contributed
sets the same entry to zero. Forgetting the extra record leaves
it zero.

Here is a comparison on actual histories. Denote cuts by their
smaller sides $`G=\{0,1\}`$, $`J=\{2,3\}`$ and $`Z=\{4\}`$.
A pair crosses a cut if it has one name on each side.

* Prepare an equal mixture of the uniform laws on the 36 pair
  words crossing $`(G,G)`$ and the 36 crossing $`(J,J)`$.
  These are weights for one coherent preparation. No label
  identifies a term of the mixture.
* Of these two tuples, keep those crossing the actual pair
  word. If both are available, favor the first after the first
  answer and the second after the second answer. If only one is
  available, favor that one.
* Give three quarters of the reply probability to the available
  tuples, in proportions two to one for the favorite when both
  qualify. For the last quarter try replacing the first cut of
  the favorite by Z. If that fails to separate the pair, keep
  the favorite. When neither tuple is available use any legal
  reply.

The two words above can both occur at loss $`(2,2)`$ with reply
$`(G,G)`$. The replies change with the bit on 16 occupied pair
words. Holding the reply rule fixed, the yields are

| Bob's measurement | Ebits per two saved blocks |
| --- | ---: |
| One root per bit value | Between 2.335 and 2.336 |
| Also report the summand, for either bit value | Between 2.237 and 2.238 |

For a tie, use just uniform crossings of $`(G,G)`$, reply with
that tuple and take
$`p(i,j)=(\mathbf{1}_{i\in G}+2\mathbf{1}_{j\in G})/3`$.
The likelihoods include whole boxes of zeros. Every positive
row given the loss and reports is uniform on 4, 6 or 9 cells,
and the yield is exactly $`\ln6`$ nats.

## Checking the numbers

The [integer checks](../checks/README.md#short-bank) append an
unused third label to each bit. They form all 225 cut pairs and
inspect the 64 legal choices per pair word. Including 100 words,
four orientations and three labels gives 76,800 locations per
example. In the first example a singleton reply occurs at 181
positive locations.

Scale the history weights to integers of total N. Group by the
entire loss and transcript, including the summand when reported.
For row totals m and positive cell weights h,

```math
\exp(NY)=\frac{\prod_{\mathrm{rows}}m^m}
                   {\prod_{\mathrm{cells}}h^h}.
```

The first example uses $`N=27{,}648`$ and the tie uses
$`N=1{,}728`$. Bounding each integer in the ratio by adjacent
powers of two gives the quoted intervals after dividing the
binary logarithm by N. The tie is an exact comparison with
$`6^N`$. These checks concern the specified measurements and
reply order. They leave the general stochastic problem open.
