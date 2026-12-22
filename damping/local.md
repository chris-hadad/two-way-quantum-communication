# Keeping two orientations through a local measurement

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

On [the uniform measured pair](halves.md), the canonical
decoder gives **2.697651543 bits** and, in a separate rank-six
test, **221/243** overlap. A weighted version gives **305/333**
overlap at lower mean yield. Both improve the former local
overlap of $`23/27`$. The canonical mean exceeds $`8/3`$ and remains
below the independent balanced strategy on the unmeasured pair.
A [broader bound](rows.md) shows that dividing the rows already
rules out three rails, even before fixing the column operations.

A successful phase-sensitive conversion can make the aggregate
on impossible pairs strictly negative. Another conversion
achieves the same overlap without that sign. We quantify the
negative term and its limitation at growing size below.

## Input and first messages

As in [the split experiment](halves.md), a uniform coherent weight-three word
on eight sites passes through independent damping with survival
$`v`$. Alice retains the occupied labels. Bob counts survivors and
pairs one-survivor outcomes by public arrival. Each pair has
$`56^2\cdot9`$ histories of equal amplitude. A history contains
two triples $`S`$, a cell $`X`$ of their product and the inaccessible
losses $`E=S\setminus X`$. Only histories with equal losses can
interfere. Use the uniform split on Alice's side and Bob's
announced XOR of the survivor half labels. The split has 48
triples on each axis, implemented by the independent relabeling
orbit with squared multiplier $`1/(48\cdot3!\,5!)`$ per axis.

Alice reports the hit count, which the losses also determine
given the bit. Four hits have probability $`4/9`$. Use [the
ordinary rank-eight response](tight.md#public-flags-and-hidden-losses)
there. Five hits have probability $`5/9`$. Label the surviving
quadrants by first half bit. In this class the majority positions
define a two-by-two rectangle in one quadrant and the minority
positions give a singleton opposite. The survivor is uniform
on these five cells given the occupied labels.

All divisions are ordered, with parts tagged zero and one.
Use increasing order inside each part. Alice uses **one
diagonal Kraus operator per announced division** with amplitudes
the positive square roots of the conditional probabilities.
Her private classification is computed from $`S`$ and uncomputed.
It is never measured unless a message says to report it.
Complete every rule on unsupported local labels by a fixed
outcome. Bob includes complementary cells in his projections,
assigning cells outside the current alphabet a fixed outcome.
Reject any extra local subspace during target conversion by
an agreed product output orthogonal to the target. No initial
entanglement or loss reader is available.

### Divide the rows

Use weight ratio $`x=0`$ for the canonical version and $`x=1/36`$
for the weighted example. On five hits Alice reports a division
of the four rows into two pairs in each quadrant. Use equal
probabilities within each row of this table.

| Admissibility given Alice's grid | Total weight | Choices |
|---|---:|---:|
| A. Split majority pair and tag-one singleton row | $`1/(1+x)`$ | 12 |
| B. Tag-one majority pair and tag-zero singleton row | $`x/(1+x)`$ | 3 |

Bob reports the survivor's row tag. The losses distinguish
A from B on tag zero only. On tag one the losses identify
the quadrant $`t`$ of the unique occupied tag-zero row, so
Alice may report $`t`$. The two orientations can still share
a loss there.

### Zero row tag

Alice reports A or B. In B she reports the singleton quadrant.
Its position is coherent over two rows and four columns, giving
rank eight. In A either of two rectangle hits has survived.
The row inside its pair factors as a rank-two entangled state.
Both labs know the surviving quadrant coherently on these
histories. They can each extract the index inside the row pair.
The two passive tag-one rows are recorded on Alice's side and
in the losses, independent of the extracted row and orientation.

Keep the two column orientations coherent. Alice reports a new
two-pair division in each quadrant, this time on the columns.
Exactly one occupied column must have tag zero. Use this law
with $`0\le p\le1`$, taking $`p=1/5`$ in the rational examples.

| Admissibility | Total weight | Choices |
|---|---:|---:|
| Pair split, opposite singleton tagged one | $`2(1-p)/(2-p)`$ | 12 |
| Both paired columns tagged one, opposite singleton tagged zero | $`p/(2-p)`$ | 3 |

Bob reports the survivor's column tag. Zero has probability
$`(1-p)/(2-p)`$. At fixed loss both quadrants now contribute
both columns of their zero part. Alice can infer the hit and
report the common remaining labels. There are four coherent
columns, giving rank eight with the row.

On column tag one, Alice reports the quadrant and position of
the unique occupied zero column. The split case now has one
possible hit per column grid, in the quadrant of that zero
column, with two choices of index $`i`$. The opposite singleton
is a lost tag-one column $`j`$ known to Alice. In the other case,
both tag-one columns in the opposite quadrant are occupied.
Its survivor must be $`1-j`$ and Alice does not individually
know $`j`$. The squared weight ratio per history in the second
case relative to the first is $`2p/(1-p)`$ by the table. This
yields the state $`W(2,p)`$ below tensored with the row qubit.
Alice can report both passive rows. No one reports $`j`$.

Why allow a pair that is not split?
If the majority columns are always split, a hit in the same
column part as the opposite singleton cannot switch quadrant
at fixed loss. The opposite pair would have two columns in
that same part. At $`p=0`$ the common projection always gives
one switching hit and one such adverse hit. Together with
the canonical row-one rule this gives $`8/9`$ overlap but still
only $`8/3`$ mean bits. Allowing an unsplit pair at $`p>0`$
supplies the opposite orientation on that adverse outcome.
The payment is the need to erase its surviving index in the
operation below.

### One row tag

In the canonical construction only A occurs. Alice reports
the majority quadrant and a uniform two-pair division splitting
its occupied columns. Bob reports his quadrant and, on a
rectangle hit, the column part. The two rectangle hits give
rank four each and the singleton gives rank eight.

In the weighted construction, after Alice reports $`t`$ she
announces a two-pair column division in $`t`$ and a distinguished
opposite column. Use uniform admissible choices. In A require
split majority columns in $`t`$ and a singleton outside the
distinguished column, giving $`4\cdot3=12`$ choices. In B
require the singleton in part one of $`t`$ and the opposite
majority pair to include the distinguished column, giving
$`3\cdot2=6`$ choices.

Bob tests the union of part zero in $`t`$ and the distinguished
column opposite. On **no** Alice reports A or B. Bob reports
his quadrant, and in B his row. The remaining A rectangle
hit gives rank four. The A singleton has two rows and three
columns for rank six. In B the two hits in the ordinary
column each leave a choice of three columns.

On **yes**, A has one rectangle hit of width four, choosing
one of two rows and two columns. B has two rectangle hits
in the distinguished column, one for each row. Alice reports
the common losses other than the tag-one row in the opposite
quadrant. She can infer these because in A the hit is unique
and in B only its row varies. Write $`j`$ for the unreported
lost row. It is Alice's opposite singleton row in A, while
Bob has row $`1-j`$ in B. The squared weight ratio per B and
A history is $`(x/3)(1/6)/[(1/12)(1/12)]=8x`$. This yields
$`W(4,2x/(1+2x))`$ without an additional qubit.

## A two-sector operation

The sectors are orthogonal at both labs. The state $`W(d,b)`$
is the equal mixture over $`j=0,1`$ of

```math
\sqrt{\frac{1-b}{d}}\sum_{i=0}^{d-1}
 |0,i,j\rangle_A |0,i\rangle_B
 +\sqrt b\,|1\rangle_A |1,1-j\rangle_B.
```

Bob reports $`h=0,1`$. His operator on sector zero is
$`I/\sqrt2`$. On sector one it maps $`|1,k\rangle`$ to
$`(-1)^{h(1-k)}|1\rangle/\sqrt2`$. These operators are
complete by the Hadamard identity. In sector zero Alice
projects her $`j`$ index onto the Hadamard vector with entries
$`(-1)^{hj}/\sqrt2`$ for yes, its orthogonal vector for no.
She accepts all of sector one on yes. The sector labels
are retained. On yes both terms acquire the same sign for
each $`j`$, leaving a common pure state with Schmidt probabilities

```math
\left(\frac{1-b}{d(1+b)}\text{ repeated }d,\quad
             \frac{2b}{1+b}\right).
```

This happens with probability $`(1+b)/2`$. On no the state
is uniform of rank $`d`$. At $`d=2,b=1/5`$ the two outcomes
have ranks three and two. With the row qubit reattached
these become six and four.

The same yield is possible by measuring the second sector's
index in the site basis, still acting as $`I/\sqrt2`$ on
sector zero, and testing the corresponding $`j`$ on Alice.
The public outcome's ambiguity between the sectors matters.
For instance dephasing the orientation of $`W(2,1/5)`$ leaves
$`4/5`$ mean bits compared with $`(3\log_2 3+2)/5`$ here.

There is an exact finite check. The partial transpose has
diagonal sectors of trace norms $`d(1-b)`$ and $`b`$. Its
cross term maps the $`d`$ orthogonal vectors
$`|1\rangle_A|0,i\rangle_B`$ to $`d`$ orthogonal sums over the
two $`j`$ values with singular value $`\sqrt{b(1-b)/(2d)}`$.
Including the adjoint gives

```math
N_d(b)=\|W(d,b)^\Gamma\|_1=d(1-b)+b+\sqrt{2db(1-b)}.
```

At rank $`K\ge d+1`$ the maximum target overlap is exactly
$`N_d(b)/K`$. The transpose norm gives the upper bound, and
embedding the pure outputs into matching target labels attains
it by the sums of their Schmidt amplitudes. An additional
entangled row qubit doubles the numerator and required rank.
Thus the rank-six statements below are optimal even under
PPT after the specified public resolutions preceding these
conversions.

## Finite overlap and mean yield

Convert ranks $`r>6`$ locally by Alice's uniform six-subset
measurements with squared multiplier $`1/\binom{r-1}5`$,
announcing the subset, and matching Bob's labels. Embed
smaller ranks in common target indices. All nonuniform
outputs at the rational settings have rank five before
embedding.

Given zero row tag and A, the rank-six overlap is

```math
f(p)=\frac{5-4p+2\sqrt{p(1-p)}}{6-3p}.
```

This includes unit overlap on tag-zero columns and
$`2N_2(p)/6`$ on tag one. At $`p=1/5`$ the ranks on this
branch are $`8,6,4`$ with probabilities $`4/9,3/9,2/9`$.
That gives $`25/27`$. Including all other outcomes yields

| Version | Rank-six overlap | Mean pure-state entropy in bits per pair |
|---|---:|---:|
| Canonical | $`221/243`$ | $`2.697651543`$ |
| Weighted, $`x=1/36`$ | $`305/333`$ | $`2.662605366`$ |

In the canonical version the unconditional ranks $`8,6,4`$
have probabilities $`(53,6,22)/81`$. Their mean log rank is
$`(209+6\log_2 3)/81`$, strictly above $`8/3`$. In the weighted
version ranks $`8,6,5,4,3`$ have probabilities
$`(181,60,20,70,2)/333`$. Rank five has Schmidt probabilities
$`(9,9,9,9,4)/40`$. The weighted gain trades some singleton
entropy for extra target overlap.

One may also tune the canonical decoder for mean yield.
Let $`w=2(1-p)/(2-p)`$ and $`v'=p/(2-p)`$ be the split and
unsplit column masses. The column entropy given A and zero
row tag is

```math
\tfrac32 w+(w/4+v')h_2\!\left(\frac{v'}{w/4+v'}\right),
```

where $`h_2`$ denotes binary entropy. The matched branch
has masses $`w/4,v'`$ and the other two outcomes have masses
$`w/2,w/4`$ of ranks four and two. Let $`\ell>1`$ be the unique
root of $`\ell^4-\ell^3=64`$. Cross entropy against probabilities
$`1-1/\ell,1/\ell`$ bounds the expression by $`\log_2\ell`$,
with equality at $`p=1/(2\ell-1)`$. The resulting pair yield is
$`(21+2\log_2\ell)/9=2.697688919\ldots`$. The rational example
above has the advantage of uniform Schmidt probabilities
on every outcome.

More generally the weighted rank-six overlap is

```math
\frac{4+7/3+[2 f(p)+(2/3)\sqrt x]/(1+x)}9 .
```

The joint test after row tag one has total yes mass $`1+2x`$
in units of one A hit. Its overlap contribution in those
units is $`(4+2x+4\sqrt x)/6`$. Add the two no outcomes on A,
the two no hits on B, and the zero-tag outcomes. At $`x=0`$
the canonical rule gives the same overlap. The largest value
in this family is

```math
\frac{4+7/3+f_*+\sqrt{f_*^2+1/9}}9
       =0.9161442061\ldots,\qquad f_*=(7+\sqrt{17})/12 .
```

Indeed setting $`u=\sqrt{p/(1-p)}`$ gives
$`f=(5+2u+u^2)/(6+3u^2)`$, maximized at
$`u=(\sqrt{17}-3)/2`$. The other quotient is maximized at
$`\sqrt x=\sqrt{9f_*^2+1}-3f_*`$. These are optimizations
of the specified family. The general LOCC optimum is open.

For the rate use pure-state concentration within the finite
public classes. With $`Y`$ the mean before converting to a
fixed target, [the physical count](halves.md#transcript-and-rate)
gives the unconditional per-call rate

```math
\frac{3v(1-v)^2Y/2+2v^2(1-v)\log_2 18+v^3\log_2 56}{8}.
```

At each fixed $`v`$ first pair by arrival over many blocks.
There is at most one unpaired success. Reserve below typical
counts, output a product state on shortage and take the
slack to zero. Two survivors use balanced transversals, three
give rank 56, vacuum is discarded. Only then take $`v`$ small.
The canonical slope $`3Y/16=0.505809664\ldots`$ falls short
of $`\log_2 3/3`$.

For $`p=1/5`$ after the canonical measurements through the last
column report and ordinary pure resolutions, even unrestricted
joint PPT can give at most

```math
\frac{19+2[1+(8+5\log_2(13/5))/9]}9=2.701050817\ldots .
```

Condition on all public classes, multiply the transpose norms
of the remaining states, and use overlap at most that product
divided by the requested rank. Atypical classes have vanishing
total probability. This is a bound for the stated prefix.

## Negative target entries on a successful conversion

For the subset conversions, the entire target effect $`B`$
is supported on compatible pairs. In ordinary branches Alice
reports the losses derived from her label and Bob's messages.
Bob rejects outside the resulting code. In $`W`$ the matched
target labels in sector zero require the same $`i`$ and the
same extracted row if present. Every $`j`$ there is compatible.
Sector one has both labels occupied so each $`k`$ is physical.
Distinct sectors never match. On no, Bob rejects outside
sector zero. Thus $`B=PBP`$ in [the earlier notation](signs.md),
despite the Hadamard phases.

There is another physical choice. On a resolved **singleton**
of rank eight the grid has two rows and four columns. For
each unordered column pair $`c,c'`$ in increasing order and
$`\epsilon=\pm1`$, let $`R`$ project onto the two vectors

```math
\frac{|0,c\rangle+\epsilon|1,c\rangle}{\sqrt2},
 \qquad
 \frac{|0,c'\rangle-\epsilon|1,c'\rangle}{\sqrt2}.
```

Put $`Q=I-R`$. Over these twelve choices the mean of $`Q`$ is
$`3I/4`$. Alice uses Kraus operators $`Q/3`$ and announces
which one occurred. Bob projects onto the matching real
subspace. Both use a common real basis and map to the target.
The complementary outcome prepares $`|0,1\rangle`$ by local
agreement. It never occurs on the actual rank-eight state.

On this code the pulled-back test is
$`\sum_Q|\mathop{\mathrm{vec}}\nolimits Q\rangle\langle\mathop{\mathrm{vec}}\nolimits Q|/54`$.
The only impossible coordinates in $`\mathop{\mathrm{vec}}\nolimits Q`$
are row mismatches. In each direction two columns have
opposite amplitudes of magnitude $`1/2`$. They lie in a common
$`D_1`$ difference block of [the signed comparator](signs.md#a-comparator-which-is-indefinite-before-transpose) $`W`$,
whose entries there are $`J-I`$. Thus each vector contributes
$`-1`$ on the impossible compression and the conversion
contributes $`-2/9`$ per code. This $`W`$ denotes the comparison matrix,
distinct from the state $`W(d,b)`$ above.

At $`s=0`$ the unit-trace comparator $`H`$ has five-hit part
$`(5/252)W/L`$, $`L=1152`$. For each XOR the total prior
multiplier of the canonical rank-eight singleton codes is
$`L/8`$, since they cover all $`L`$ singleton histories with
unit total probability. Hence

```math
\mathop{\mathrm{Tr}}\nolimits [(H-PHP)B]=-5/9072 .
```

In the weighted construction these codes account for the B
singletons only, giving $`-5x/[9072(1+x)]`$. This is a genuine
negative aggregate in a successful channel. The overlap gain
also exists with the first conversion, so it cannot by itself
be attributed to this cancellation.

## Why repeating the prefix cannot supply the required sign

Let $`\mathrm{𝒩}`$ retain the public outcomes down to the
resolved pure codes and $`W(d,b)`$ states **before** target
conversion or the Hadamard operation. In these branches
announce the common labels specified above. Include four hits.
For $`C=PHP`$ the following calculation gives

```math
\|\mathrm{𝒩}(C)^\Gamma\|_1 < 247/252.
```

Four hits contribute $`4/9`$, since the compatible phase
comparison there is $`(1/18)\rho_4`$ and each outcome has
rank eight. For five hits use units of $`5/252`$. The mixed
blocks are exactly the physical equal-loss matrices divided
by $`L`$, so their charges are their masses times the transpose
norms calculated above. On a resolved singleton code with
$`r`$ rows and $`c`$ columns, the compatible block is three
on the diagonal and one at distance two. This is maximally
correlated in the two code labels. Its transposed trace norm
is the sum of absolute entries, or $`3+(r-1)(c-1)`$ per
occupied letter. Thus charge six for the two-by-four code
and five for the two-by-three code.

The two A hits with row tag zero contribute

```math
T=\frac{16(1-p)+4N_2(p)}{2-p}
    =\frac{24+8u+4u^2}{2+u^2} < 13,
```

because $`2-8u+9u^2>0`$, with the endpoint by continuity.
The whole five-hit charge is $`T+14`$ in the canonical rule.
For the weighted rule it is

```math
\frac{T+13+14x+4\sqrt x}{1+x}.
```

Indeed the A no outcomes charge $`4+5`$, B zero and B no
charge $`6x+6x`$, and yes charges
$`(1+2x)N_4(2x/(1+2x))=4+2x+4\sqrt x`$. Both five-hit
charges are below 27 by $`1-4\sqrt x+13x>0`$, proving the
claim.

For $`n`$ independently applied prefixes let $`B_n`$ be the
rank-$`K`$ target effect including **arbitrary joint PPT**
continuation, and $`H_{\rm out}=H^{\otimes n}-C^{\otimes n}`$.
The transposed test norm is at most $`1/K`$ both on the full
input and on the post-prefix registers, by [the swap
argument](ppt.md#the-upper-estimate). As
$`\|H^\Gamma\|_1=1`$, we obtain

```math
-K\mathop{\mathrm{Tr}}\nolimits (H_{\rm out}B_n)
       \le 1+(247/252)^n .
```

This is incompatible with the [necessary exponential
growth](signs.md#rate-exponent-and-the-necessary-signed-contribution)
for a win. The proof allows a negative sign and bounds its
aggregate after the specified physical decisions.

## Reproduction

The [local check](../checks/local.py) enumerates the 28,224
original histories, both XORs, assignment and Fourier
choices, crossed inputs and the impossible part of the
complete rank-six effect. The [row check](../checks/rows.py)
verifies the size estimates for a wider family of divisions.
The [product codes](packing.md#a-hidden-bit-held-at-one-end-or-the-other)
also determine the asymptotic SEP and PPT optimum on the
specified residual states.
