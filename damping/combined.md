# Waiting helps until the input is free

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Can Bob preserve more entanglement by combining two
observations of the same survivors? Here is a test on
three [saved five-site blocks](counted.md). On each
of three preparations it pays to wait if the measurement
is compulsory. But given the freedom to choose the input,
**the best compulsory early and late scores coincide
exactly**. The optimum uses a correlated input and one
cut chosen in advance. We can even put a price on any
departure from that cut.

## The two observations

Use sites 0 through 4. Give 0 and 1 positive signs.
Use two lists of marks

```math
\begin{aligned}
f&=(1,1,-1,-1,0), \\
g&=(1,1,-1,0,-1).
\end{aligned}
```

For a survivor word x put $`U=\prod_i f(x_i)`$ and
$`V=\prod_i g(x_i)`$. Bob sends one sign s with probability

```math
b_s(x)=\frac{2+s(U+V)}4 .
```

Apply just the square root of that probability at each
word. Both observations use all three survivors. On the
125 possible words the numerators for plus take values
0 through 4 with frequencies 13, 38, 24, 36 and 14.
With one coordinate varied and the others used as
settings, the rows are distinguished by the pair of marks
on that coordinate. Indeed settings 00, 03 and 04 test
the sum and each mark separately. This requires four
classes at **each** site. It cannot be a stochastic
processing of a fixed binary label per site or of one
sign product. There are [hidden simulations](hidden-sign.md),
but disclosing which tests were used carries a cost.

Alice announces a tuple of three straddling cuts.
Write $`p_a`$ for a prepared edge-triple probability and
$`K_s(r\mid a)`$ for Alice's choice. With the order of
[the experiment](counted.md), the history mass is

```math
p_a[2+s(U+V)]K_s(r\mid a)/32 .
```

For compulsory early choice use a single K independent of s,
keeping this same Bob test on all inputs. For omission
use no Bob sign. At fixed losses, cuts and sign, the
survivors and the edge triple specify each other.
Thus the score in bits per triple is $`H(A\mid E,S,R)`$.

## Three fixed inputs

Each input is a product across the three positions.
The masses in this list are **per individual edge**.

* **Missing.** Use $`0,2/15,1/15`$ respectively on 01,
  each edge from 01 to 234, and each edge inside 234.
* **Full.** Use $`.01,.13,.07`$ on these same three types.
* **Dense.** Use .15 on 02, 03, 12, 13 and .1 on
  04, 14, 24, 34. All other edges have weight zero.

All three have uniform survivor sites. Here and below
an optimum over replies includes every joint randomized
choice, asymmetric or otherwise. The displayed numbers
are rounded to nine decimal places.

| Input | Compulsory early, late and omission |
| --- | --- |
| Missing | 3.662433418, 3.672591562, 3.877443751 |
| Full | 3.648918794, 3.658540623, 3.877443751 |
| Dense | 3.664553789, 3.669212293, 3.856425892 |
| Any joint prior | 3.796580753, 3.796580753, 3.877443751 |

The [fixed-input certificates](../checks/sign_bounds.py)
bound the optima in the first three rows within
$`10^{-13}`$ before rounding. A [second computation](../checks/combined_checks.py)
uses larger explicit policy tables and independent
predictions. On its late policies, reversing the sign
before looking up Alice's reply earns 3.638001, 3.624469
and 3.650649 respectively. Every reversal loses even to
early commitment. Replacing the sign by a fair coin
makes the late policies miss omission.

For the first two omission optima choose a two-site part
c with probability $`.4-3p(c)`$ where p is the single-site
pair law. These weights are nonnegative, sum to one and
give inclusion probability .4 at each site. An edge ij
crosses with probability $`6p(ij)`$. Use a uniform crossing
edge conditional on the cut. Bayes reversal gives a legal
preparation-specific reply. The two sides give ranks two
and three with equal probability.

For the dense input choose 01 or 23 equiprobably. For
either cut give each crossing edge between 01 and 23
probability .15 and each crossing edge touching 4
probability .2. This gives the right marginal law and
the two endpoint labels are independent given their
sides. These omission constructions attain the table.
The [price proof](single-cut.md) explains why every
alternative is included.

## What the histories say

Here are diagnostics on the [explicit late policies](../checks/sign_histories.py),
with bits per triple except in the two probability rows.
These are rational near-optimal choices. They need not
be the exact maximizing kernels. The [three data files](../checks/README.md#overlapping-signs)
give positive integer weights for each used action.
Normalize in each actual pair-and-sign column and take
one root per cut. On unsupported inputs isolate the lesser
endpoint in every pair. No additional label is revealed.
The free input below uses the [rational proxy](../checks/one-cut.json)
in the proof of uniqueness.

| Test | Missing, full, dense and free |
| --- | --- |
| Site divergence plus $`I(A;S)`$ | .001900, .002476, .001799, .090452 |
| $`H(X\mid E,S)`$ | 5.046246, 5.223357, 4.653671, 3.796581 |
| $`H(X\mid A,S)`$ | 2.674176, 2.674753, 2.674076, 2.609802 |
| Zero smaller orientation probability | .058000, .057661, .060000, .081598 |
| Smaller than .16 | .068222, .068475, .067750, .081598 |
| $`I(X;R\mid S)`$ | .088842, .087325, .110014, 0 |
| $`I(A;D\mid S,R)`$ | .191877, .204987, .181365, .078335 |
| $`I(X;E\mid S,R,D)`$ | .010574, .012456, .003394, .000417 |
| Mean log rank | 3.777896, 3.772046, 3.764446, 3.819343 |
| Actual entropy | 3.672592, 3.658541, 3.669212, 3.796581 |

The first three first-message costs all fit under the
three-rail allowance of .003378… bits per triple.
The three diagnostics below the probability rows, added
to that initial cost, reproduce the [total deficit](five-names.md#two-possible-histories-of-one-experiment).
For the two tail tests, give the analyst $`(A,S)`$ and all
earlier survivors before testing the current orientation.
Use the true probability of each history. The pair law
and sign channel are permutation invariant, so the same
figures hold in all six orders. On changing to the
[coarser odds test](side-odds.md) the mean exceptional
fractions exceed .20 on each of the four rational
witnesses. The floor tests alone do not settle them.

The direct calculation visits respectively 143,864,
1,173,936, 24,273 and 2,944 positive late histories.
They produce 11,473, 95,098, 1,973 and 223 pure-label
rows. It uses all ranks, retaining each positive term
even in the full case where a policy integer can be one.
A common $`2^{-116}`$ grid bounds the unnormalized weights
before division by the known denominator. The check
uses a lower numerator and upper row total for the
minimum Schmidt probability on each row. The printed
entropy identities are numerical cross-checks. The
strict comparisons use the separate directed enclosures.

## Two costs of approximating an affine report

For the [affine test](syndromes.md) take the complete
H versus L word as a hypothetical syndrome. Its rank on
mixed pairs is the number of mixed pairs. The first cost
is its residual entropy given $`(E,S,R)`$. The second uses
the divergence K from uniform on the corresponding
orientation fiber. On the four rational witnesses the
values in bits are

| Input | Residual, K and mean rank |
| --- | --- |
| Missing | .635736, .028514, 2.40 |
| Full | .750108, .029823, 2.34 |
| Dense | .587517, .024661, 2.40 |
| Free | 0, 0, 3 |

Compute K as three minus mean rank minus the orientation
entropy given pairs, sign and syndrome. The zero costs on
the last row follow because each pair crosses H and
the loss identifies the survivor's color. This gives
another ceiling there, $`\log_2(6)/2`$ per position.

Could another **fixed binary labeling** and sign-dependent
matrix have excluded the first three examples cheaply?
For any such labeling Z, K in nats is at least
$`I(X;S\mid A,Z)`$. Condition the fiber divergence first on
all colors. The remaining reference conditional law is the
original fair one given the pairs and colors, so the
conditional part gives this information. Keep just the
information about one survivor given the other two also.
On a monochromatic pair with possible positive-sign
probabilities p and q this is at least $`(p-q)^2/2`$ in
nats by comparing both to their mean. Enumeration of the
15 partitions gives lower bounds $`23/6000`$, $`161/40000`$
and $`3/800`$ respectively. Constants only coarsen the
observation. At least one fifth of each single-axis
pair mass is monochromatic for any such coloring.
Thus the number of nonpivots has expectation at least
.6. Even the sharper correction
$`\ln(3)\sqrt{2(.6)(.00375)}`$ exceeds the available
$`3(c-\ln(6)/2)`$ in nats. This tests the power of the
affine estimate. It does not claim that K itself is a
physical loss.
