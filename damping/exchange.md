# A phase can help on average and still lose the experiment

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

In this local protocol both labs coherently exchange two
positions on **both** axes at once. With a small rotation
at Alice, reversing Bob's phase moves the mean from below
to above the score obtained by replacing the output columns
with orthogonal labels of the same norms. All nine outcomes
have positive reverse coherent information in both cases.

Neither phase beats independent processing. There is also
a reason to stop tuning the angles. The [grouping bound](classes.md)
limits the entire two-axis family to the independent rate,
even with arbitrary joint PPT distillation after the indicated
class projections.

## Full operations

Use [two original count-one successes](pool.md), with no
further measurement required. On each axis call the parts
$`A=012,B=345,C=67`$, writing their site labels together.
Alice's input basis consists of $`56^2=3,136`$ pairs of
occupied triples. On the subspace where each triple contains
exactly one of sites 2 and 6, let $`X`$ exchange 2 and 6
simultaneously on both axes. This is an involution. Alice
applies

```math
 \cos\theta\,I+i\sin\theta\,X
```

on that subspace and the identity elsewhere. She then projects
onto the 324 pairs of transversals, meaning triples with one
site in each part. She retains their coherent labels.

Call this selected map $`L`$. For a complete Alice instrument
use every independent site permutation and every independent
site sign on each axis before $`L`$. For such a signed
permutation $`U`$ use the Kraus operator

```math
 \sqrt{\frac{56^2}{324\,M}}\, L U,
 \qquad M=2^{16}(8!)^2 .
```

Distinct pairs of words have distinct sign characters. Summing
over signs therefore cancels every off-diagonal entry in the
effect sum. Permutations act transitively on the word pairs,
so the diagonal entries agree. The trace of $`L^\dagger L`$
is 324 by unitarity before the projection. Thus the effects
sum to the identity on all inputs. Alice's original marginal
is uniform, giving probability $`1/M`$ per outcome. She tells
Bob which signed permutation to apply to his survivors.
This leaves only a change of basis on the inaccessible losses.

Bob uses the corresponding simultaneous exchange at angle
$`\phi`$ on the four cells $`\{2,6\}^2`$, acting identically
elsewhere. He then projects onto one of the nine rectangles,
announcing just the rectangle and retaining the cell coherently.
Stacking all his outputs gives a unitary on all 64 cells.
Two mixed columns can have a nonzero imaginary inner product
on one outcome. The complementary contribution cancels it.
These local completeness checks cover all 200,704 pairs of
input labels, including the impossible ones. The messages
disclose neither the occupied triples nor the losses.

For the **corner** version, in both laboratories restrict the
exchange to the case in which the two special labels agree.
Bob then couples only $`(2,2)`$ and $`(6,6)`$. In a separate
**first-axis** comparison exchange the positions on that axis
alone. Alice's first triple must contain exactly one special
site, with no condition on the second triple. The same
effect-sum calculation applies in each version.

## The failed prediction

Given Alice's announcement, use 2,916 units of mass. There
are 324 unit-norm selected rows and nine hits per word.
Let $`q`$ be a rectangle's mass if each local terminal column
is replaced by its norm times the corresponding orthogonal
input label. For the actual mass $`p`$, add amplitudes with
the same output labels and the same loss before squaring.
In both two-axis versions the difference at $`AA`$ is

```math
 p-q=54\cos\theta\sin\theta\cos\phi\sin\phi .
```

For interference at this corner, both loss sets must avoid
both special sites. The $`AA`$ output can then come from
either diagonal input cell. There are two cases.

* For a transversal containing $`(2,2)`$, the two amplitudes
  are $`\cos\theta\cos\phi`$ and $`-\sin\theta\sin\phi`$.
  On each axis the other two positions are one of three
  sites in $`B`$ and the sole site in $`C`$ other than 6.
  This gives $`3^2=9`$ loss pairs.
* For a transversal containing $`(6,6)`$, the amplitudes are
  $`i\sin\theta\cos\phi`$ and $`i\cos\theta\sin\phi`$.
  The remaining positions on each axis are one of three
  sites in $`B`$ and one of two in $`A`$ other than 2.
  This gives $`6^2=36`$ loss pairs.

The two cross terms have opposite signs, giving
$`2(36-9)=54`$. At $`CC`$ the sign reverses. The other two
coupled rectangles in the full exchange have equal
multiplicities and zero net shift. Also, if a triple contains
both special sites Alice cannot exchange them in this map.
On input $`(236,237)`$, for example, Bob can mix $`(2,2)`$
while Alice leaves the word fixed. Reversing a phase on one
favorable subspace need not restore the other outputs.

Here are numerical means in bits per pair. For actual branch
probabilities $`p_t`$ and normalized marginals on Alice and
the environment, the credited score is

```math
 \sum_t p_t\,[S(A_t)-S(E_t)]_+ .
```

The branch state on both labs and the environment is pure,
so $`S(E_t)=S(A_tB_t)`$. The positive part lets the labs
discard unprofitable branches. The nominal column weights
the log rectangle sizes by the actual probabilities. The
orthogonal replacement uses its own probabilities and spectra.

| Exchange | Angles | Nominal | Replacement | Actual |
| --- | --- | ---: | ---: | ---: |
| Independent | $`0,0`$ | 2.779950 | 2.779950 | 2.779950 |
| Both axes | $`\pi/4,\pi/4`$ | 2.805226 | 2.379031 | 2.182932 |
| Both axes | $`\pi/4,-\pi/4`$ | 2.794394 | 2.379031 | 2.347388 |
| Corner | $`\pi/4,-\pi/4`$ | 2.794394 | 2.568089 | 2.550407 |
| First axis | $`\pi/4,-\pi/4`$ | 2.779950 | 2.483977 | 2.515790 |
| Corner, small Alice angle | Opposite | 2.791198 | 2.646996 | **2.648920** |
| Corner, small Alice angle | Same | 2.791848 | 2.646996 | **2.644964** |

For the last two rows use

```math
 (\cos\theta,\sin\theta)=(4095,128)/4097,\qquad
 (\cos\phi,\sin\phi)=(3,\pm4)/5.
```

With the negative sign, $`AA`$ and $`CC`$ earn about 2.334054
and 1.597886 bits, respectively, with probabilities about
$`352.053/2916`$ and $`296.034/2916`$. Their mass shifts
cancel. Changing the sign still reverses the advantage over
replacement **on the full mean**, while the replacement itself
stays fixed. These angles illustrate the effect and carry
no claim of optimality.

## Why further tuning cannot win

Number the rectangles in row order from 0 to 8. For the full
two-axis exchange each of Bob's outcome maps is supported
inside one of the seven classes

```math
 (08),\quad(26),\quad(1),\quad(3),\quad(4),\quad(5),\quad(7).
```

Here each parenthesis lists the indices in a class. For the
corner exchange it suffices to join 0 and 8, leaving eight
classes. Projecting onto these classes before the rotations
preserves every reported state and probability. By the
[seven-class bound](classes.md) even arbitrary joint PPT
processing within this rule gives at most $`2\log_2(18)/3`$
ebits per pair. For the first-axis comparison join the two
outer rows in each column. The resulting six-class bound
still falls short of three rails. More generally, even the
[exceptional five-class grouping](groups.md#why-the-five-class-exception-disappears)
that passes the first information test falls short once we
account for the occupation data fixed by the losses.

Run `python3 -B checks/exchange.py` from the repository root
with NumPy and one numerical thread. The [checker](../checks/exchange.py)
forms each output tensor from the original histories. It builds
both marginal matrices and verifies their decomposition into
blocks of size one or two before evaluating the eigenvalues.
It separately computes the replacement spectra, checks both
total masses, verifies positivity in all nine outcomes of the
two asymmetric examples and exercises a null path and a
negative score. Its numerical checks use absolute tolerance
$`10^{-9}`$. It drops amplitudes below $`10^{-14}`$, treats
off-diagonal magnitudes at most $`10^{-13}`$ as zero when
finding neighbors and keeps entropy terms for eigenvalues
above $`10^{-12}`$. The general rate ceilings have separate
integer proofs.

At fixed survival $`0 < v < 1`$, pair the public successes in
arrival order. Hash repeated positive outcomes from Bob to
Alice with slack for frequencies and rate. The number of
outcomes is finite, so the sum of errors can tend to zero.
On shortage return a product state. With the [matched
treatment of other counts](pool.md#threshold-and-matched-strategy)
a pair yield $`Y`$ gives the per-use rate

```math
 R(v)=\frac{3v(1-v)^2Y/2+2v^2(1-v)\log_2 18+v^3\log_2 56}{8}.
```

Take the large-bank limit before reducing survival. This
protocol starts without shared entanglement, uses only
classical messages between the labs and leaves distinct
losses in the environment. Each success is used at most once.
