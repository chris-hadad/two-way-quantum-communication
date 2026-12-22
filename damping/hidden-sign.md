# What happens if Bob reads the two products?

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

The [single public sign](combined.md) can be generated
classically in several ways. Their likelihoods agree
after averaging. To retain the sign's quantum yield it
matters when the averaging happens. These are the
scores in bits per triple. The first row uses the
coarse sign with a later reply. The other three rows
are ceilings **even after redesigning the reply**.

| Test | Missing, full and dense |
| --- | --- |
| Coarse | 3.672592, 3.658541, 3.669212 |
| Read both | 2.846093, 2.975016, 2.603947 |
| Read the sum | 3.410831, 3.539149, 3.046034 |
| Reveal selector and sign | 3.538955, 3.524874, 3.535125 |

The coarse entries are rounded to nearest. The ceilings
are rounded up. The [direct checks](../checks/combined_fine.py)
bound both deterministic refinements by the conditional
entropy of X given E and the refined value before Alice's
choice. Any deterministic statistic from which the sign
probabilities can be generated must determine their sum
statistic $`U+V`$, since different sums have different
probabilities.

For the selector choose f or g fairly. Use its product
sign, drawing a fair sign on zero. The first kernel is
a single root only **within** each announced setting
and sign. [Reoptimizing on both settings](../checks/sign_bounds.py)
gives the last row. Even choosing either setting
publicly and using **any fixed probability of plus on
zero** leaves the score below 3.6583 on each of these
inputs. This is lower than the smallest coarse optimum.
To check the interval split the tie probability into
four intervals of length $`1/4`$. At each midpoint obtain
positive forecasts on the entire allowed support,
separately at each cut and sign. Keep those forecasts
fixed at both ends of the interval. At each input the
weighted log costs are affine in the tie parameter.
Maximizing over the cuts and summing the results is
convex, so the larger endpoint bound suffices. Both sign
probabilities use the same parameter at each evaluation.

For comparison at **unchanged** reply probabilities
use the [explicit policies](../checks/README.md#overlapping-signs).
When additionally reading the two products first and
then drawing the sign conditionally, the resulting
yields are 2.079654, 2.029958 and 2.139842. Revealing
the selector while using the same late policies gives
3.510774, 3.495965 and 3.525182. Keeping these
implementations separate avoids attributing a gain
from changing the reply to a change of measurement.

## Twelve hidden settings are necessary and sufficient

Consider input-independent mixtures of settings, each
using **one fixed binary labeling of each of the three
sites of the word** and any stochastic sign channel on
the three bits. Here one site of the word stands for
one of the five-valued survivors. A simple simulation
chooses f or g fairly, replaces its neutral letter by
an independent fair sign in each position and reports
the parity product. The classification below covers
every such fixed-label simulation of the kernel.

On the cube of letters 0, 1 and 2 the required sign is
certain. Each setting with positive probability must
give that sign. In each position 0 and 1 must be
together opposite 2, and all eight possible bit words
occur already on that cube. After naming the cell
containing 0 positive, the only possible response is
parity on the whole domain. A setting is now just the
two subsets $`(M,N)`$ of axes on which 3,4 respectively
receive a positive sign.

Put 3 on a nonempty subset I of positions and 0 elsewhere.
The required mean sign is $`(-1)^{|I|}/2`$. These moments
fix the entire law of M by expanding the products of
the three sign indicators. It is the half mixture of an
empty set and a uniformly random subset. Similarly for N.
For distinct i,j put 3 at i and 4 at j. Their product
has mean zero, and the two individual means are both
$`-1/2`$. Hence the probability that $`i\in M`$ and
$`j\in N`$ is zero. The two subsets can both be nonempty
only as the same singleton.

In units of $`1/16`$, choose three numbers $`x_i\in[0,1]`$.
Assign the simultaneous singleton i weight $`x_i`$ and its
two separate versions weight $`1-x_i`$ each. Each of the
four larger subsets alone in either position has weight
one. Both empty together get $`2+\sum x_i`$. This accounts
for the required marginals and all possible settings.
The [integer check](../checks/hidden_settings.py)
verifies the full sign probabilities on all 125 inputs
at all eight corners, so affine dependence gives the
whole box. Counting positive weights gives at least
$`1+8+3=12`$ settings. Taking all $`x_i=1`$ attains 12.

## If the setting is disclosed

There are eight setting types up to coordinate permutations
among the possible positive weights. At one cut orientation,
write $`d_i`$ for the number of sites on the survivor side
and $`z_i`$ for the sum of their signs. For reported parity s
the number of possible words in that box is

```math
\frac{\prod_i d_i+s\prod_i z_i}{2}.
```

Charge its log to each actual word, an upper bound on
conditional entropy. Enumerate every cut at a fixed pair
word, maximizing the orientation-weighted charge for each
parity separately. Each pair type uses the union of all
available size and sign-sum choices. Grouping by endpoint
signs can only increase these upper prices. Average over
the original input and take the worst of all eight types.
The same [calculation](../checks/hidden_settings.py)
gives at most 3.538860 bits on Missing and Dense and
3.514206 on Full. A mixture of these public choices
cannot exceed those ceilings. This comparison does not
classify algorithms choosing future labelings in response
to earlier observations.

The use of a single coherent sign output retains more
than any of these public refinements on the stated
inputs. Erasing a classical label after the measurement
cannot restore the cross terms between its outcomes.
The best absolute local rate still comes from elsewhere.
