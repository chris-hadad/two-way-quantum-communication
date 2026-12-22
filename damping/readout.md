# The cost of identifying the loss pattern

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

A natural way to use the five-hit states is to learn which
pairs have a surviving singleton. Both labs can obtain a bit
of this pattern by comparing parities. They can also do that
coherently with help from easier pairs. How much entanglement
can survive if they first learn the whole pattern?

On the [uniform split input after XOR](tight.md), the
following are **upper bounds** on the net rate in ebits
per measured pair. Include the whole four-hit bank, and
allow arbitrary collective PPT processing after the report.

| How the public report is obtained | Upper bound |
| --- | ---: |
| From the two orientation strings, including joint processing and paid assistance | $`2.715524`$ |
| With one singleton coordinate per five-hit pair withheld from the joint test described below | $`2.760242`$ |
| [No readout requirement](ppt.md) | $`2.820309`$ |

The strict target $`16\log_2(3)/9`$ is about $`2.817711`$.
The first two bounds also apply with some uncertainty about
the pattern. No restriction on the signs or phases of the
final target effect is imposed. These are statements about the
report the decoder can make **while distilling**. A decoder
that never tries to identify the pattern could do better.

## Inputs and observable

At fixed survival $`v`$ a triple has one survivor with
probability $`3v(1-v)^2`$. The product Kraus amplitude is
$`\sqrt v(1-v)`$ times the input amplitude. Two distinct
lost sets are incoherent. After pairing, splitting each axis
and announcing the bit, interchange halves on the second
axis on an odd bit. Each matching survivor quadrant is now
a four-by-four square. The actual survivor pair has the same
orientation on both axes. Alice can announce the four- or
five-hit class without disturbing the state, since both her
occupied grid and the loss determine it. Their probabilities
are $`4/9,5/9`$.

Consider $`n`$ five-hit inputs for now. On one, Alice's label
consists of a quadrant $`x`$, an occupied two-by-two rectangle
$`P`$ there, and a singleton $`z=(i,j)`$ in the opposite quadrant.
Bob has a quadrant $`y`$ and a cell $`(r,s)`$ there. There are
$`L=1152`$ Alice words, each with five hits among 32 cells.
Let $`d=x\mathbin{\oplus} y`$ in the squared history law.

* For $`d=0`$ the survivor was one of the four rectangle cells.
  The two lost sites on each axis lie in different halves.
  Each such loss allows **both** orientations coherently.
  Write $`\rho_M`$ for the normalized mixture over these losses.
* For $`d=1`$ the singleton survived. The loss records the two
  majority pairs. Conditional on them the remaining state is
  maximally entangled on the sixteen cells. Write $`\rho_D`$ for
  the normalized mixture over these losses.

Thus $`d`$ has probabilities $`4/5,1/5`$ and is constant at a
fixed loss. For a word $`d`$ use $`\rho_d`$ for the tensor product
of the indicated normalized components and $`p_d`$ for its
probability. These are indices of a decomposition. They are
**not** free input flags. The only other input allowed here
is an independent state $`\tau`$, with price
$`c=\|\tau^\Gamma\|_1`$. We give a sharper way of pricing the
four-hit supply below. Transpose Bob throughout.

A decoder returns a classical index $`t`$ and systems tested
against a rank-$`K`$ maximally entangled state. Define $`G_t`$
as the input effect of the index and $`B_t`$ as the input
effect of that index and the target projection. Thus
$`\sum_t G_t=I`$, $`0\le B_t\le G_t`$, and

```math
-G_t^\Gamma\le K B_t^\Gamma\le G_t^\Gamma .
\quad\text{(1)}
```

For an instrument with completely PPT-preserving branches
this follows by applying its conjugated adjoint to the swap,
whose spectrum lies in $`[-1,1]`$. In particular $`G_t^\Gamma`$
is positive. Equation (1) includes all local instruments,
messages, failure and any further PPT processing with a
trace-preserving sum on that branch. Only the effect for
**issuing the report** is restricted below. Any finer
outcomes afterward can be merged. Classical lists
$`\mathrm{ℒ}_t`$ have at most $`l`$ entries. The quantity bounded
is the joint mass

```math
F_{\rm list}=\sum_t\sum_{d\in\mathrm{ℒ}_t}
                 p_d\mathop{\mathrm{Tr}}\nolimits [(\rho_d\otimes\tau) B_t].
```

An overlap tending to one and a report with success bounded
away from zero imply joint mass bounded away from zero by
the union bound. In particular the result does not require
an error-free instrument or uniform control over rare inputs.

## Two prices on the same space

Use the [phase comparisons](ppt.md#the-upper-estimate).
Write $`U`$ for ones on equal indicator differences of Alice's
word and Bob's cell and zero elsewhere. Let $`V`$ retain the
three majority profiles, where $`x=y`$, on both sides.
A difference on a physical hit is its loss. For any difference,
the total multiplicities in the halves distinguish the majority
and singleton profiles, so $`V`$ is a direct summand of $`U`$.
Explicitly a majority removal leaves counts $`(1,1)`$ on each
axis, while a singleton removal leaves $`(2,0)`$ or $`(0,2)`$.
The same integer counts hold for a formal removal outside
the word. We have

```math
S_M=V/(4L)\ge\rho_M,\qquad S_D=(U-V)/L\ge\rho_D .
```

The other summands price the impossible rows. This is why an
operation must be defined there.

Set $`A=|V^\Gamma|`$ and $`B=|(U-V)^\Gamma|`$. Their structure
can be read directly after swapping Bob indices. On $`x=y`$,
$`A`$ is all ones within each equal-sum block in this sector,
of total trace $`16L`$, and $`B=0`$. On $`x\ne y`$, fix Alice's
orientation and rectangle. Only her singleton and Bob's cell
are left. For a single coordinate, write $`J`$ for ones within
each block of equal **unordered pair** of the two sites.
It is a scalar one for a repeat and a two-by-two all-ones
matrix for distinct sites. Let $`J_0`$ remove the repeats.
Here and below the tensor product on these two coordinates
groups corresponding sites at opposite labs. On this sector

```math
A=J_0\otimes J_0,\qquad B=J\otimes J .
\quad\text{(2)}
```

In fact $`V^\Gamma`$ couples opposite orientations on a doubly
distinct sum by the four-by-four matrix of ones. Its absolute
value places the same array within each orientation.
The remainder of $`U^\Gamma`$ keeps just the within-orientation
arrays, including repeats. The total traces of $`A,B`$ are
$`25L,16L`$. Neither array has remaining orientation couplings.
The raw signed difference must be transposed **before** the
absolute value is taken.

Tracing out either side of one site pair gives

```math
\mathop{\mathrm{Tr}}\nolimits _1 J=4 I,\qquad
                 \mathop{\mathrm{Tr}}\nolimits _1 J_0=3 I
\quad\text{(3)}
```

and likewise on the other side. Distinct-site swaps disappear
in this trace. This loss of a factor $`3/4`$ per withheld
coordinate is the charge that survives across the whole bank.

## The exact restriction

For each orientation word on both sides, compress $`G_t^\Gamma`$
to its corresponding diagonal block in those orientation
registers. All other registers, including ancillary systems,
retain their full matrix entries. On each mismatched pair
$`x_i\ne y_i`$, require that this block act as the identity
on one member of each withheld coordinate pair, tensored with
an arbitrary operator on the rest. One may withhold a site
of Alice's singleton or the corresponding site of Bob's cell.
The requirement is simultaneous over the bank. The choice
of which member and which axis to withhold may depend on
the report and orientations. For the **one-coordinate**
bound an instrument leaving all of
Alice's singleton columns untouched until it reports the
pattern is one example. For the **two-coordinate** bound
withhold both axes. This includes arbitrary coherent operations
on the two orientation strings alone, even if the strings
are then erased. It also includes processing all of Bob's
labels when Alice withholds both singleton sites. No condition
is imposed on the matched blocks. More generally it suffices
to have the trace inequalities below.

For any string $`d`$, dominate $`\rho_d`$ by the product of $`S_M,S_D`$.
Then (1), applied in an eigenbasis of the transposed comparator
tensored with $`\tau^\Gamma`$, gives

```math
K\mathop{\mathrm{Tr}}\nolimits [(\rho_d\otimes\tau)B_t]
 \le\mathop{\mathrm{Tr}}\nolimits \left[
   \left(\bigotimes_i |S_{d_i}^\Gamma|\otimes|\tau^\Gamma|\right)
                   G_t^\Gamma\right] .
\quad\text{(4)}
```

Partial trace now permits a **common** price for either
possibility in each position. Define the following positive
arrays $`Q`$ on the full single input, in both cases using $`A`$
on $`x=y`$.

| Withheld axes | $`Q`$ on $`x\ne y`$ | $`b`$ | $`w=\mathop{\mathrm{Tr}}\nolimits Q/L`$ |
| --- | --- | ---: | ---: |
| Both | $`J_0\otimes J_0`$ | $`9/16`$ | 25 |
| First only | $`(3/4)J\otimes J`$ | $`3/4`$ | 28 |

Interchange coordinates for the other choice of axis. For
the first row, after (3) the unmatched block of $`Q`$ equals
$`bB`$ and also equals $`A`$. For the second row it equals
$`bB`$ and dominates $`A`$ after tracing the first coordinate
because $`J\ge J_0`$. On matched blocks both inequalities hold
before tracing. Thus in (4) we may replace $`|S_M^\Gamma|`$
by $`Q/(4L)`$ and $`|S_D^\Gamma|`$ by $`Q/(bL)`$. Indeed on any
orientation block we can first take the specified partial
traces, then use positive order on each factor. The ancilla
and a joint effect on the remaining registers do not affect
the comparison. The replacement does not assert either
operator ordering without the partial traces.

Put $`R_M=w/4,\ R_D=w/b`$ and $`R_d=\prod_i R_{d_i}`$.
The law

```math
q_t=\mathop{\mathrm{Tr}}\nolimits
 \left[\left((Q/(wL))^{\otimes n}\otimes|\tau^\Gamma|/c\right)
                         G_t^\Gamma\right]
```

is normalized by completeness. With $`Q`$ fixed on the full
space this is immediate. In fact both choices in the table
are symmetric in the axes. Equation (4) implies
$`K\mathop{\mathrm{Tr}}\nolimits [(\rho_d\otimes\tau)B_t]\le cR_d q_t`$.
This law is a mathematical comparison. There is no assumption
that physically coherent reporting has classical transcript
probabilities. The same inequality with any normalized $`q_t`$
and an extra factor $`2^u`$ gives the bound below with $`l`$
replaced by $`2^u l`$. One can thus charge a measured excess
in the traces themselves.

## Lists and rates

For every $`z>0`$ the complete finite assertion is

```math
F_{\rm list}
        \le \Pr_{p}\{ p_d R_d>z\}+\frac{c\,l\, z}{K}.
\quad\text{(5)}
```

Pay for the exceptional strings by their true probabilities
using $`\sum_t B_t\le I`$. On all other strings use the last
comparison, with at most $`l`$ terms per report. This handles
a list that depends on the report, clipping and variable
success. Taking $`\log_2`$ per five-hit pair, define

```math
J_*=\tfrac45\log_2(4R_M/5)+\tfrac15\log_2(R_D/5).
```

The values with two and one axes withheld are respectively

```math
\frac{4\log_2 5+\log_2(80/9)}5=2.48794309\ldots,\qquad
 \frac{4\log_2(28/5)+\log_2(112/15)}5=2.56843432\ldots .
```

For fixed excess rate over $`J_*+\log_2(c l)/n`$, the joint
mass decays exponentially by taking $`\log_2 z/n`$ between
$`J_*`$ and the excess-adjusted target and using concentration
of the independent bounded log scores. For a list of size
at most $`2^{n\delta}`$ add $`\delta`$ to the threshold, including
$`\delta=o(1)`$ for recovery up to a sublinear number of wrong
bits. At a competitive rate a successful list requires
$`\delta`$ at least $`0.18393`$ or $`0.10344`$ respectively.
Those figures use the full four-hit contribution below.

Given $`a`$ public four-hit outcomes their actual state is
dominated by $`8^a`$ times the tensor product of the separable
phase comparisons on those outcomes. Use that replacement on
the left of (4) before transposing. Its transposed trace norm
cost is just $`8^a`$. This includes any joint expenditure of
these inputs. With the procedure's five-hit count $`n`$, set
$`c=8^a`$ in (5). Therefore the per-pair bound is

```math
\frac{12+5(J_*+\delta)}9 .
\quad\text{(6)}
```

Indeed the public class fractions concentrate at $`4/9,5/9`$.
On an atypical bank use overlap at most one. If supplying
a rank-$`b'`$ maximally entangled seed separately, multiply
$`c`$ by $`b'`$ and debit $`\log_2 b'`$ once. Higher survivor counts
contribute at most order $`v^2`$ per physical call, even as
ancillas, by their bounded local dimensions and independent
count law. A single unused one-count block has bounded cost
and vacuum is separable. The per-use coefficient from (6)
is $`3/16`$ times the per-pair value, after the bank limit.
A variable-yield procedure that reliably reaches more
can lower larger ranks to the fixed target and abort on
shortage. A claim about a bare mean on rare events would
require a separate conversion or tail estimate.

## Why the hypothesis matters

Consider a readout that reveals the orientations, then asks
whether Alice's two singleton coordinates equal Bob's cell
on the mismatched sector. Both labs can measure their labels
and compare. This is a perfectly legal but destructive report.
On the projector onto equality, (2) gives zero trace against
$`A`$ and positive trace against $`B`$. In particular the
two-coordinate replacement fails. For equality of the first
coordinates and a difference in the second, $`A`$ again
vanishes. To see the failure of the one-axis replacement in
the other direction, use both differences. There $`A`$ and
$`B`$ have the **same** diagonal and replacing $`A`$ by
$`3B/4`$ underpays. Learning more detailed labels can invalidate
the common price without producing any useful rate. There
is no upper bound here on all decoders that learn the type
using unrestricted access to both site labels.
