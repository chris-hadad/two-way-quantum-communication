# Four answers from a single error position

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

Bob can tell Alice where to look without telling her what he saw.
On the four [saved flags](counted.md) below, his survivor word in
colors differs from a codeword at just one position. Reporting that
position lets Alice keep two possible occupations together. Reporting
the nearest codeword too would distinguish them.

The fourth answer earns **one eighth of an ebit** over the best
three-answer protocol on the same input. Bob can get the answer
by three yes-or-no tests of overlapping triples. What if each
query uses **at most three of the four positions**, with no
position used twice? Exposing the intermediate results then
makes a difference even when the final answer is exactly right.

| How Bob measures | Ebits per four flags | Exposed transcripts | Entropy in bits |
| --- | ---: | ---: | ---: |
| Report the position by overlapping tests | 2.88997500 | 4 | 2 |
| Read the first color and then report the position | 2.51497500 | 12 | 3.58496250 |
| Use a different report on disjoint groups | 2.88997500 | 12 | 3.49060156 |

Values are rounded. The last row attains **both** minimum transcript
size and minimum entropy for disjoint groups of size one to
three at the optimum. A single query on all four positions
could report the error position directly. The entropy counts the
record itself before any compression with side information. The
comparison concerns Bob's report, with Alice free to choose her
response. With the preparation free, even silence can give
$`2\log_2 6=5.169925\ldots`$ ebits per four flags.

[The example](#two-survivors-at-one-loss) ·
[The optimum](#one-eighth-per-answer) ·
[Disjoint queries](#when-a-position-can-be-queried-only-once) ·
[The twelve transcripts](#a-protocol-with-twelve-transcripts) ·
[Deleting a word from a flat row](error-controls.md#from-forty-to-thirty-nine)

## Two survivors at one loss

Number the positions 0 through 3. The following sets partition the
five site names at each position.

| Position | Color 0 | Color 1 | Color 2 |
| --- | --- | --- | --- |
| 0 and 1 | 0, 1, 2 | 3 | 4 |
| 2 | 0, 1 | 2, 3 | 4 |
| 3 | 0 | 1, 2 | 3, 4 |

Use arithmetic modulo three. Choose the word a of omitted colors
uniformly from the nine words of the ternary tetracode, cited in
[Appendix L of the record](../paper/record.pdf).

```math
 D=\{(p,q,p+q,p-q):p,q\in\{0,1,2\}\}.
```

Occupy each of the other two colors with an independent uniform
name in its class. The products of the occupied class sizes in
order of $`(p,q)`$ are 8, 12, 24, 12, 144, 36, 24, 36 and 72.
This gives 368 possible pair words A. Use their marginal law
in the [permutation preparation](counted.md#what-each-lab-can-do).
No one reads out the omission or the names. For an omission
with N name assignments, every oriented pair word has squared
amplitude $`1/(144N)`$.

Write U and V for the colors of the survivor X and the loss E.
Each omission has 16 fair orientations, with $`a+U+V=0`$.
For example, loss **3343 in sites** has colors 1122. There
are exactly two alternatives.

| Omission | Survivor colors | Nearest codeword to the survivor | Possible site words for X |
| --- | --- | --- | ---: |
| 0000 | 2211 | 2210 | 4 |
| 2210 | 0001 | 0000 | 36 |

Both survivors point to position 3. Both omissions allow the
same cuts, isolating colors 1121. Each digit says which entire
class is on one side of that cut. If the common reply is used
equally often on the two alternatives, each gets half the row.
Then four individual words have probability $`1/8`$ each and
36 have probability $`1/72`$ each. Counting the rank as though
all forty were equally likely would overstate the yield.
[Changing just the reply](error-controls.md#from-forty-to-thirty-nine)
can make them exactly equal.

## Why the position works

Any two symbols of a codeword determine it. Each coordinate
vanishes on two nonzero codewords. These four pairs exhaust the
eight nonzero words, so any distinct codewords agree at exactly
one position. The three points of D with a given value at j
form a line in direction j.

The nine disjoint balls of radius one contain all
$`9(1+8)=81`$ color words. Every word outside D is uniquely
$`b+\delta e_j`$ for a center $`b\in D`$, sign $`\delta=\pm1`$
and unit vector $`e_j`$. Write J for this error position j.
The only codewords disagreeing with the word everywhere are the
other two on the line through b in direction j. No codeword
disagrees everywhere with another codeword.

Thus U and V are each uniform on the 72 words outside D.
At $`V=c-\delta e_j`$, let a and b be the other two points on
the line. Since $`a+b+c=0`$, the possibilities for omission and
survivor are

```math
 (a,b+\delta e_j),\qquad (b,a+\delta e_j).
```

Each has mass $`1/144`$ before conditioning on this V. The
position J is the same on both sides. The laboratories have
no access to the environment.

Alice's useful choice at omission a is an **edge** from a to b.
For the common reply isolate $`c=-a-b`$ away from their agreeing
coordinate j and $`a_j+1`$ there. Both omissions give the same
cuts. Bob reports J. Given j, Alice chooses uniformly between
the two neighbors of a on that line. At each loss the shared
edge keeps one full bit of color ambiguity with probability
one half. The other replies identify the survivor colors.

## Keeping the site names

Could splitting the classes in a cut do better? Use a table L
of independent uniform names, one per position and color.
Set $`X=L(U)`$, $`E=L(V)`$. The two words use disjoint entries,
so this reproduces the physical law. All entropies here are
in bits. For Bob's answer S and Alice's full reply R set
$`F=(S,R)`$. The [yield on repetition](counted.md) satisfies

```math
 H(X\mid E,F)
 = C+H(U\mid V,F,L)-I(L;F\mid E),
 \qquad C=\frac{4+2\log_2 3}{3}.
```

Indeed the mean log class sizes of the four uniform survivor
colors sum to C. Loss names add no information about U given
V. Now expand $`I(X;F\mid E)=I(U,L;F\mid E)`$ by taking L first.
The records depend on $`U,L,E`$ only through $`X,E`$, which
determine the pair word.

Fix L. Any separating cut restricted to the three representative
sites isolates one occupied color. The word of isolated colors
differs everywhere from the omission a. It therefore specifies
exactly two possible omissions, the endpoints of one edge.
Pooling replies with the same edge can only increase conditional
entropy. Conversely the common cuts above realize each edge
using entire classes. For color protocols the information
penalty vanishes. This proves that the color optimum plus C
is exact even allowing arbitrary stochastic site measurements
in the [specified order](counted.md#what-each-lab-can-do).

## One eighth per answer

With at most m first answers, the optimum on this preparation is

```math
 \boxed{\ C+\frac{\min(m,4)}8\ }\quad(m\ge1).
```

At a fixed table and answer let $`q_{ab}`$ be the probability
of choosing edge $`\{a,b\}`$ at omission a. The reply law must be
the same for all orientations of this pair word. It sums to one
over neighbors b in all directions together. Fix an edge and sign as
above. Write $`w_a`$ for the answer likelihood at
$`a+\delta e_j`$ and similarly for b. The omission a has
survivor centered at **b**, explaining the crossed weights in
the only ambiguous row at that loss. In units of $`1/144`$ bit
its contribution is

```math
 G(w_b q_{ab},w_a q_{ba}),\qquad
 G(x,y)=(x+y)h_2(x/(x+y)),\quad G(0,0)=0.
```

Here $`h_2`$ is binary entropy. Sum over unordered edges and
both signs. Since $`G(x,y)\le x+y`$ and each likelihood is at
most one, the nine reply rows give at most $`2\cdot9/144=1/8`$
bit per answer.

A second bound exchanges the likelihoods.

```math
 G(w_b q_{ab},w_a q_{ba})
 \le 2\sqrt{w_b q_{ab}w_a q_{ba}}
 \le w_a q_{ab}+w_b q_{ba}.
```

For $`z>1`$ the derivative of $`G(z,1)/\sqrt z`$ has the sign
of $`(z-1)\ln(1+1/z)-\ln z<0`$. Symmetry and homogeneity prove
the first inequality. The second is the arithmetic and geometric
mean inequality. At fixed a, j and sign, the reply weight on
neighbors in direction j is at most one. Now sum the likelihoods
over answers. This gives at most $`1/8`$ bit **per direction**
over all answers together.

Choose $`\min(m,4)`$ different directions. Report J when it
is selected and one of the selected directions otherwise.
Use the uniform neighbor rule in the reported direction.
Each selected direction gives exactly $`1/8`$ bit, proving
the formula. If Alice must commit early, dropping S gives the
one-answer upper bound. A constant likelihood attains it.
Omitting Bob's measurement gives the same $`C+1/8`$.

## Why the four labels are forced

At $`C+1/2`$ every table attains the second bound. All its
nonnegative slacks vanish, with two useful consequences.

* If an answer has positive likelihood at $`a+\delta e_j`$,
  the whole reply row at a must target direction j. An answer
  cannot contain two directions at the same center.
* A positive $`q_{ab}`$ there forces $`w_a=w_b>0`$ and
  $`q_{ab}=q_{ba}`$. Indeed equality requires both
  $`w_b q_{ab}=w_a q_{ba}`$ and $`w_a q_{ab}=w_b q_{ba}`$.
  Thus each such word has a matching partner of equal likelihood.

Each answer covers at most 18 of 72 words, so the entropy is at
least two bits even conditional on L. With four answers every
center needs one distinct label per direction, deterministic on
both signs. On a three-point line a label used for that direction
needs a partner. Hence the line has one label. Lines of different
directions intersect, requiring different labels. Four labels
therefore name the four directions globally. Changing one table
entry preserves 12 site words per direction. The label permutation
agrees across the change and hence on the entire site support.

A test of whether the other three symbols extend to a codeword
succeeds exactly when the deleted position is J. Test positions
0, 1 and 2 in turn, stopping on success and using 3 after three
failures. The triples overlap. The four exposed paths are
equiprobable and give exactly the optimal measurement.

## When a position can be queried only once

At each step let the recorded prefix select one, two or three
unused positions. A stochastic query can use only those symbols
and the prefix. Alice sees the whole transcript. Condition on
the table and any independent public lottery. Each transcript
likelihood factors across the first group and its complement.
Its support before excluding codewords is a rectangle.

**Computing J costs three eighths of a bit.** The two survivors
at a loss agree only at j. If the first split divides the three
other positions, a rectangle containing both also contains a
word formed by changing just one of those three symbols. It
remains outside D by minimum distance three. Its direction
changes, since deleting j would otherwise give two projected
codewords at distance one. A transcript determining J cannot
contain both alternatives. Only a first split isolating j can
earn anything in that direction. The split is fixed in advance,
so at most one direction contributes. Revealing the first color
and computing J from it and the last triple attains $`C+1/8`$
by always targeting direction zero. The first color is uniform
even given J, giving twelve equally likely paths.

**Attaining the full yield forces a singleton first.** Allow
any transcript. Two first inputs sharing a prefix have a common
continuation on identical remaining symbols. At equality their
completions cannot have a common center and different directions.

Take a matched pair in direction j. At any $`k\ne j`$ replace
both symbols by the third color. The modified words have exactly
the forbidden property. To see it, use the two residues

```math
 (u_2-u_0-u_1,\ u_3-u_0+u_1).
```

The images of the four unit vectors span the four distinct lines
through zero. The old residues were equal and nonzero on line j.
The two changes add opposite nonzero vectors on line k. The new
residues point in the remaining two directions. Correcting those
positions leaves agreement at j and k, forcing the same codeword.

If three positions are queried first, use this replacement at
the unqueried k on a matched pair with $`j\ne k`$. The first
inputs stay fixed and have identical remaining input. If two
are queried first, choose j outside the group. The matched first
inputs differ in both places. Take one symbol from each at
different places and extend that mixed pair to a codeword.
Its other symbols complete the original first inputs to different
single errors at this codeword. Both cases contradict equality.

**The first outcome leaves two colors possible.** Let k be
the first position. Extend a symbol allowed by the outcome to
a word in a direction other than k. Matching requires another
first color. Allowing all three would permit the third-color
replacement within this same transcript. Thus each first
outcome has a pair P of possible colors. For $`j\ne k`$ the
partner is unique, since its center agrees at j and takes the
other color in P at k. The two likelihoods agree in every leaf
under this prefix, including simultaneous zeros. Summing leaves
gives equal first likelihoods on both members.

The three column sums now force each pair to carry total
likelihood $`1/2`$ on either member. The pair is uniform among
three choices. Given any first outcome, the 48 allowed words
are equiprobable. Only six have a center outside P at k.
A leaf covers at most 12 others, two signs for each of six
centers. Any r leaves therefore carry at most $`(6+12r)/48`$
of the conditional mass. At least four leaves are needed per
first outcome. Their probabilities are majorized by
$`(3/8,1/4,1/4,1/8)`$. Thus at least twelve transcripts are
needed and

```math
 H(S)\ge\log_2 3+H(3/8,1/4,1/4,1/8)
 =\frac52+\frac58\log_2 3=3.49060156295\ldots .
```

Conditioning on the name table and public lottery could only
reduce the entropy and the support size.

## A protocol with twelve transcripts

First report a uniform color $`t\ne U_0`$. The remaining triple
$`w=(U_1,U_2,U_3)`$ gets one of four labels, a star or a
codeword c with $`c_0=t`$.

1. If w extends to a codeword d, send the star. There is one
   exception. If $`d_0=t`$, send a fixed codeword label for t.
2. Otherwise send the unique label c disagreeing everywhere
   with w on the triple. The forbidden values of $`c_1`$ are
   $`w_1,w_2-t,t-w_3`$. Their sum vanishes exactly in the first
   case. Here exactly two are distinct.

On a star or when $`a_0=t`$ Alice targets direction zero
uniformly. Otherwise she chooses the edge to $`b=-a-c`$ with
certainty. At $`J=0`$ the alternatives share the first symbol
and both triples extend to first color $`a_0`$. For either t
the direction-zero rule applies. At $`J\ne0`$ take c from
the loss $`c-\delta e_j`$. Both alternatives give $`t=c_0`$
with probability one half each, then send c and take the same
edge. All four directions earn their full eighth.

Given t, each codeword label has eight triples disagreeing with
it. Two extend to codewords, leaving six with two possible first
colors each. The exception in step 1 adds six words to one label
and leaves six for the star. This realizes the counts 18, 12, 12
and 6. Omitting the exception also attains the full yield, with
twelve equiprobable paths.

## Reproduction

From the supplement root run

```sh
python3 -BS checks/tetracode.py
python3 -BS checks/transcripts.py
```

The [site calculation](../checks/tetracode.py) tests the 5,888
oriented pair words, the overlapping queries and the split
obstruction. The [transcript calculation](../checks/transcripts.py)
also enumerates rectangles passing necessary matching tests.
It checks both disjoint protocols on 19,136 positive histories
and 2,940 loss rows apiece. The analytical lower bound above
does not require the enumeration.

[Four answers](four-answers.md) · [Timing, erasure and deletion](error-controls.md)
· [Three answers](three-reports.md) · [Appendix L](../paper/record.pdf)
