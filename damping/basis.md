# What a balanced basis changes about a lost excitation

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

Suppose two sites are occupied and only one excitation survives. In the site basis
the loss label is the **other** site. Change to the sum and
difference modes on the two sites and the loss now carries the
**same** mode as the survivor. This distinction matters even
when the experiment gives each site the same probability.

We derive the rule for any number of disjoint pairs, keeping the
environment throughout. It gives a short information bound for
[a sign measurement](#a-sign-chosen-by-the-other-survivor)
and an entropy comparison for [many successes](acyclic.md).
All logarithms are natural unless a base is shown.

## A local calculation with the environment retained

Take [the uniform input](pool.md) on $`n`$ sites with $`k`$ excitations, $`1\le k\le n`$,
with the word labels held coherently by Alice. Let
$`0< v< 1`$ be the survival probability. The qubit
Kraus operators are $`\mathop{\mathrm{diag}}\nolimits(1,\sqrt v)`$
and $`\sqrt{1-v}|0\rangle\langle1|`$. Each history
with one survivor has common amplitude
$`\sqrt v(1-v)^{(k-1)/2}/\sqrt{\binom n k}`$.
The count has probability $`k v(1-v)^{k-1}`$. Conditional on
Bob counting one, the state including the environment is

```math
 \frac1{\sqrt{N}}\sum_{|S|=k}\sum_{i\in S}
         |S\rangle_A|i\rangle_B|S\setminus\{i\}\rangle_E,
 \qquad N=k\binom nk .
```

Partition the sites into singletons and disjoint pairs.
On a pair use a unitary with all entries of modulus
$`1/\sqrt2`$. Call this a balanced basis.
Multiplying rows and columns by phases reduces its matrix
to the real Hadamard matrix. Output phases leave a diagonal
test unchanged. For input phases $`z_i`$ on the survivor,
use $`\prod_{j\in e} z_j`$ on the loss label $`e`$ and
$`\prod_{j\in S}\bar z_j`$ on Alice's word. Their product
with $`z_i`$ is one whenever $`e=S\setminus\{i\}`$.
This covers complex balanced bases.

On each two-site group transform the singly
occupied space by Hadamard at all three registers.
Vacuum and double occupancy are unchanged. This
description is local in Alice's and Bob's laboratories.
Changing basis at the environment is just a calculation
of the same partial trace. A single occupied site in
the group is copied to the one register that gets
it, so the two transformed indices still agree. If
a double occupation loses one excitation, the old
two-term sum is mapped to
$`|+\rangle_B|+\rangle_E-|-\rangle_B|-\rangle_E`$.
Remove the minus by multiplying each singly occupied
minus mode by $`i`$ at Alice and by $`-i`$ at Bob and
the loss register. These phases cancel on the single-occupation
terms too. This calculation also covers an untouched
double loss when the survivor belongs to a different
group. Thus the amplitudes are **still uniform and
positive** in these coordinates.

Index a transformed word $`T`$ by a set of $`k`$ modes.
A double occupation contains both signs in its pair.
In a singleton group or when only one mode of a
pair is occupied, a hit removes that mode. In a
doubly occupied group, it leaves the same mode as
the hit. Unhit groups are unchanged. Denote the
result by $`e(T,x)`$. At loss $`e`$ each empty group
can supply any one of its modes. Each singly occupied
pair can supply only the mode already there. Full
groups cannot supply a hit. The number of choices
is the sum of the vacancies in the groups, $`n-k+1`$.
Each choice determines a unique $`T`$. At fixed
$`T`$ different hits give different losses. In particular
the joint state in mode coordinates is

```math
 \frac1{\sqrt N}\sum_{|T|=k}\sum_{x\in T}
 |T\rangle_A |x\rangle_B |e(T,x)\rangle_E .
```

## The phase comparison, including invalid inputs

Write $`\lambda`$ for the following group label.
For each pair encode the vacuum by $`(0,0)`$, the
two signs by $`(1,0),(1,1)`$, and a double by $`(2,0)`$.
Use addition modulo 2 on the second component and
ordinary subtraction on the first, implemented
modulo 4 for the finite phase average. For a singleton
use just the count modulo four. Then

```math
               \lambda(T)-\lambda(x)=\lambda(e)
```

exactly on compatible inputs, with $`x`$ encoded as a one-mode word. On an empty group
a spurious hit gives count $`-1`$. Choosing the
wrong sign in a single occupation instead gives
$`(0,1)`$, also impossible. No invalid difference
can equal a true loss. Use independent characters
of these finite groups. Twirling the product of
the two uniform local vectors with opposite phases
has the correct coherent blocks at each loss.
The only other blocks are positive. It is not
necessary for invalid pairs to have distinct
characters from one another.

Two applications use this symmetry.

**A diagonal report before distillation.** Take a pair of
transformed words $`T=(T_1,T_2)`$ with arbitrary prior
probabilities on orthogonal labels. Let $`X=(X_1,X_2)`$
be the hits. For two triples there are nine equally likely
hit pairs given $`T`$. A report $`Z`$ diagonal on these mode
labels gives an upper bound $`I(T;X\mid Z)`$ on the rate
of subsequent joint distillation, even with PPT assistance.
Use the actual conditional probabilities, including any
weights of the instrument on $`X`$. The nonzero receiver
columns on the refined outcome must be orthogonal.

To see this, repeat the [local type argument](information.md#proof-with-local-types)
using the characters above in the phase average. At fixed
types the compatible amplitudes are equal. Distinct true
losses now have distinct characters, separate from all
invalid differences. The same separable comparison therefore
works on every pair of type classes. Its cost after averaging
over types and public flags is at most the stated mutual
information per copy. For arbitrary Alice columns the
[local simulation](information.md#coherent-inputs-and-the-first-alice-outcome)
still applies. Use their squared norms for the prior and
multiply the normalized columns by characters of $`T`$ in
Alice's auxiliary measurement. Bob cancels the character
of $`X`$. Only a phase depending on the loss remains. As in
[the grouping proof](groups.md#a-comparison-whose-data-come-from-the-original-input), this does not permit a
simultaneous substitution for arbitrary columns at both labs.

**An entropy bound at the end of a path.** Let $`B,E`$
denote the receiver and loss registers on a normalized
refined path, with Bob's accumulated effect diagonal in
the chosen modes. Restore orthogonal labels for his
nonzero columns by a local isometry. Write $`T,X,e`$ for
the classical variables with weights proportional to the
product of both squared column norms on compatible histories.
This gives the actual mass since each $`X,e`$ fixes $`T`$.
For an entire bank use strings of these variables. Then

```math
 S(A)-S(AB)=S(B\mid E)\le H(T)-H(e). \quad\text{(1)}
```

The equality uses purity with the losses retained. For
the inequality, average the state on $`BE`$ over the
**same** character on both registers. A history acquires
the character of $`T`$. Conditional entropy cannot decrease
under this average by concavity and invariance under local
unitaries. At each $`T`$ the remaining block on $`BE`$ is pure,
even if Alice's columns overlap. Different blocks are
orthogonal because $`X,e`$ fix $`T`$. Tracing out Bob gives
a diagonal loss state, proving (1). The average is a
calculation in the proof. Neither lab has access to $`E`$.

This is the reduction used in [the integer bound](line.md)
and its [extension to a bank](acyclic.md). Those bounds
allow the basis to vary between terminal paths.

## What this resolves before Alice acts

Take two original eight-site successes with three
excitations each and **no informative Alice operation yet**.
Bob may project onto **any nontrivial partition** of the 64 cells
in the described product of mode bases, including
one very small part. Even arbitrary subsequent
joint PPT distillation cannot beat [the three-rail
threshold](pool.md#threshold-and-matched-strategy). The
[general first-measurement proof](first.md) covers arbitrary
sharp projections. The simpler calculation here also
resolves the sign example below.

Combine reports to a nonempty event of
fraction $`0< q\le1/2`$ and its complement. This
coarser measurement can be followed by the original
one. With the uniform prior, $`X`$ is uniform on
64 cells and $`Z`$ is a function of $`X`$, so the bound is

```math
         \ln(64/9)-I(T;Z)
```

in nats. For $`q\le5/64`$, after the event the
occupied pair lies in a set of prior mass at most
$`9q`$ by a union bound. Indeed each cell is occupied
with probability $`(3/8)^2`$ and there are $`64q`$ such cells. Thus $`I(T;Z)\ge-q\ln(9q)`$,
above .0275 by concavity and the two endpoints
$`1/64,5/64`$. Here the event contributes $`q`$ times a
relative entropy to the prior, at least $`-q\ln(9q)`$
by the restriction of support.

For $`q\ge6/64`$, write $`w_T=\Pr(Z=1\mid T)`$.
For a single uniformly random triple the averaging
map on rail functions preserves constants and
multiplies squared norm on centered functions by
$`5/21`$, from the one-site inclusion $`3/8`$ and
two-site inclusion $`3/28`$. In particular the squared norm of the
conditional mean of a centered cell function is at least
$`(5/21)^2`$ times its squared norm by the two-factor
decomposition into constants and centered functions. Apply
this to the event indicator minus $`q`$. We get

```math
 I(T;Z)\ge 2\mathop{\mathrm{Var}}\nolimits(w_T)
       \ge 2(5/21)^2 q(1-q)>.00963 .
```

The first inequality is Pinsker's inequality.
Both lower bounds exceed $`\ln(64/9)-(16/9)\ln\,3`$.
The argument sums for fresh pairs before arbitrary
joint processing. It also covers a protocol whose
credited leaves allow the same initial projection
to be inserted as in [the terminal criterion](groups.md#several-pairs-and-the-test-without-an-actual-first-bit).

### A sign chosen by the other survivor

Take the two effects $`(I\pm X\otimes Z)/2`$.
Here $`X`$ now denotes the permutation exchanging
four disjoint site pairs, and
$`Z`$ has four plus and four minus entries in the
original basis. The effects have rank 32, are
nonproduct and both have flat diagonal and flat
marginals up to scale. Each is implemented by
merging the two sites at each first address,
retaining that address and the second survivor.
The coefficient of the second member in each pair
is the reported sign times the sign of that survivor.
The two output maps use amplitude $`1/\sqrt2`$.
Together they are complete on all 64 cells. They
give a fair coin on **every original cell**.
The diagonals alone reveal no information.
The merged partners differ on only the first axis.

In the new basis each sign selects half of the
survivor grid. For example, the positive half consists
of the cells with matching signs. Both halves have the
same counts.

| Hits in the selected half | 0 | 3 | 4 | 5 | 6 | 9 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Word pairs | 32 | 384 | 1,152 | 1,152 | 384 | 32 |

To reproduce the counts, if the two triples contain
$`i,j`$ plus modes there are $`ij+(3-i)(3-j)`$ matching
hits. Weight each $`i`$ by $`\binom4i\binom4{3-i}`$ and
similarly for $`j`$. Given the sign the 32 cells are
uniform. Given a word pair with $`h>0`$ hits in the selected
half, those hits are uniform, and the posterior weight
of the pair is $`h/14112`$. Thus the information ceiling
in bits, writing $`n_h`$ for the counts, is

```math
 5-\frac{\sum_{h>0} n_h h\log_2 h}{14112}
        =2.78310128759\ldots .
```

This is just above the independent value of
$`2\log_2(18)/3`$ bits. When Alice filters first,
the [signed swap comparison](rival.md) tests a different input. Treating
the two alternatives of a double occupation as if
each survived this projection with unit amplitude
would overweight them. For a fixed second survivor,
the sign measurement keeps one of the two orthogonal
mode terms in the local double-occupation calculation.

## Where the change of basis stops

* If Alice acts first, the **unconditioned**
  bounds for the nine rectangles in
  [the first calculation](classes.md)
  apply also to the new mode partition. This
  includes all groupings with at least six
  classes and all but four with five. The
  [component refinement](groups.md#components-and-the-certificate)
  used the ordinary removal rule for the count
  triples. It continues to hold when paired
  modes stay in the same part. A pair straddling
  two parts can change which label is removed.
  We do not transfer the full four-class
  classification across such a pair.
* At a fixed transformed loss, one word can have several
  hits among the candidate modes. For a
  pair of signs and a third singleton $`j`$, take
  the loss $`+`$. The $`+`$ survivor comes from the
  double occupation and $`j`$ comes from $`\{+,j\}`$.
  The latter has **both** hits in the candidate
  set. This prevents directly borrowing the
  [arbitrary diagonal weight proof](unequal.md).
* An unbalanced real rotation through angle
  $`\alpha`$ applied identically at both outputs
  of the local calculation transforms the double
  coefficient matrix by orthogonal congruence
  from the swap into a matrix with entries of
  magnitudes $`|\sin(2\alpha)|,|\cos(2\alpha)|`$.
  For generic $`\alpha`$ each row has two nonzero
  entries. No permutation or rephasing restores
  this particular single-loss rule. The
  [joint corner rotation](exchange.md) also
  couples the two axes and is not a product
  basis change. No unrestricted receiver result
  follows from the representation.

Run [the physical check](../checks/acyclic.py) to test the
complex changes of basis against the original qubit histories,
the separation of invalid inputs and the counts for both signs.
It also tests the distinction between the original and
transformed mismatches used in the [bank proof](acyclic.md).
