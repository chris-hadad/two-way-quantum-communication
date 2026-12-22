# Choosing the hashing sender on each path

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

The [triple comparison](triple.md) has a symmetry even though
the two spaces have very different dimensions. On a
credited individual Kraus path use either of these rules.

* For hashing from Bob to Alice require Bob's accumulated
  effect diagonal on the 125 survivor words. Score the
  positive part of $`S(A)-S(AB)`$.
* For hashing from Alice to Bob require Alice's accumulated
  effect diagonal on the 1,000 occupied words. Score the
  positive part of $`S(B)-S(AB)`$.

When both apply, take the larger. Reject anywhere. The
mean on any complete ordered protocol on one triple is still
at most **2.746125 nats**. The choice can depend on the
full transcript. The other laboratory's operation and
all earlier bases can be arbitrary. The allowed choice is
important. Diagonality at the receiving lab alone does
not establish the corresponding signed bound by this proof.

## Interchanging the two labels

At a fixed signal the bipartite incidence graph has
unordered pairs on the left and sites on the right.
An edge labeled $`e`$ joins $`\{i,e\}`$ to $`i\ne e`$.
The edges of one label form an **induced matching**.
They have distinct endpoints and there are no other
edges between their two sets of endpoints. The same
holds for product labels. Given the full loss triple,
this matching is indexed by a four-by-sixteen table
after cutting the first signal from the other two.
The property is unchanged on interchanging the
laboratories.

For the second direction restore Alice's orthogonal
labels. At fixed occupied word and loss the survivor
is unique, so the same diagonal products give the
physical path mass. The signed information is $`S(A|E)`$.
Multiply the occupied words and losses by independent
site signs, using the **same** sign on both registers
at a given site. Their product is the sign of the
survivor string. After averaging, the joint state has
pure orthogonal blocks by survivor and the loss marginal
is diagonal. The latter fact uses that two distinct losses
at fixed survivor correspond to distinct occupied words.
Concavity gives the upper estimate

```math
H(X)-H(E)=H(S\mid E)-H(S\mid X).
```

In the first direction the same calculation retains
the occupied-word blocks instead.

It remains to check the **same** price. In the
[proof with all hits](triple.md#keeping-every-hit)
regard the first local input as $`X`$ and the second
as $`S`$. The first crossing sums now run over a
survivor in the first coordinate and an occupation
in the other two. Their factors are precisely those
of the old second crossing with the factors reversed.
This uses the simultaneous exchange of thresholds
there. The other crossing swaps in the opposite way.
The full price, including both incidence sums,
is unchanged. No change of cut after a message is
needed.

Explicitly put $`r_x=\sum_{S:x\in S}\alpha_S`$. At a
fixed loss $`e`$ keep the matching cell $`(x,S_x)`$ with
probability $`\alpha_{S_x}/r_x`$ and give it the two
weights $`\beta_x,r_x`$. The entropy calculation now
subtracts $`H(S|X)`$. In the bilinear estimate a matched
product occurs once. For an incompatible $`(x,S)`$ the
available losses come from the distinct choices
$`S'\ni x`$ and the fractions $`\alpha_{S'}/r_x`$
sum to at most one. Within either axis the induced
matching makes an incidence equivalent to equality
of the two free indices, so the coefficient is the
original one on all available losses.

For the positive parts, fix first-axis survivor $`i`$
and column occupation $`U`$. Focal pairs are $`(x,S)`$
with $`x=(i,j), j\in U`$, $`S=(T,U),i\in T`$. The mean
of the retained table's **other second weights**
in the focal column is at most the sum $`D`$ of
$`\alpha_{T',U}`$ over $`T'`$ missing $`i`$. Only such
words can be free on different rows. The focal
$`r_x`$ is at least $`V=\sum_{T\ni i}\alpha_{T,U}`$.
Apply Jensen as before with weights
$`\alpha_{T,U}/V`$. Any contribution to the **other
first weights** on the row specifies a survivor
$`x'=(i,j')`$ missing $`U`$ and an occupation $`S'\ni x'`$.
This determines the loss, hence the focal pair
if available. The fractions $`\alpha_{S'}/r_{x'}`$
sum to at most one for a given $`x'`$. This is exactly
the subtraction estimate, with the other orientation
following by exchanging axes. It does not require
the number of possible words and the number of
possible survivors to agree. Applying the table
bound and summing over the tree proves the assertion.

This argument also extends the [earlier ordered
eight-site pair bound](unequal.md) to the
corresponding adaptive choice of sender. A fixed
two-site loss there gives the induced matching
$`\{e\cup i,i\}`$ on six alternatives, and the two
thresholds in that price agree. The change adds no
eligibility for an arbitrary signed basis.

## What can be pooled

For separate disjoint triples with arbitrary classical
interleaving and no quantum operation crossing triples
at either lab, even the directional choices may vary by
triple on a path. For fixed triples use the sum of
the normalized prices $`P_g/8000`$ times the product of
actual path probabilities on the other triples. At a
split on triple $`g`$ the corresponding summand is
superadditive, and the others sum exactly by physical
completeness there. Individual prefix probabilities
may differ from the classical comparison ones. The
final state on each refinement is a product, so the
sum pays also for either direction on the entire bank
when its constituent directions qualify. Fresh triples
can equivalently be drawn from queues in arrival order.
This argument does not allow a joint Alice operation
across triples for the mixed-direction conclusion. The
[reverse-only result](triple.md#banks-and-where-the-condition-matters)
has a stronger bank version.

## When a score bound also limits further distillation

On each qualifying positive-probability retained outcome
let $`U`$ be the sender label ($`X`$ in reverse and $`S`$ in
forward) and $`W`$ the other. Use the normalized law
on hits. At a fixed loss, Bob and Alice have a pure
vector. Its squared Schmidt coefficients have entropy
at most the Shannon entropy of $`U`$ at this loss.
Indeed the sender columns are orthogonal, so dephasing
the sender marginal in that basis gives precisely
the indicated probabilities. Revealing the decomposition
in the converse costs no physical assumption. The
Schmidt-diagonal separable comparison on each component,
mixed with its true probability, costs at most $`H(U|E)`$
in relative entropy by joint convexity.

Since $`H(U|E)=H(W)-H(E)+H(U|W)`$, (3) of the
[triple proof](triple.md#one-cut-of-three-signals) pays
this upper bound with an **additional allowance**
$`p H(U|W)`$ on that branch in the same unnormalized
units. Thus at any such stopping frontier the PPT
continuation rate on independently processed triples
with public flags is at most $`2.746125`$ plus the
actual weighted mean of this ambiguity in nats.
Use the [flagged target test](groups.md#several-pairs-and-the-test-without-an-actual-first-bit).
Unqualified paths must actually be discarded with
no residual resource used. If the receiving label
determines the sending label on every retained
support, the ambiguity is zero. The direction of
the support condition can vary by report. This
applies, for example, after the [last agreement
check](guesses.md#the-rate-left-at-the-reply).
Reaching three rails with such a continuation
requires more than .00040572 nats of mean residual
ambiguity. This transfer does not justify replacing
an arbitrary positive hash upper estimate by a
distillation upper bound.

## Controls on phases and on a complete list

In [the replay](../checks/incidence.py), which runs with
`python3 -BS checks/incidence.py`, take Alice's first support to
be $`\{03,04,12\}^3`$ minus $`(12,12,12)`$, using digits for
occupied sites. Use all independent site permutations
as outcomes, with squared scale $`1000/(26(5!)^3)`$
on the permuted support. This is complete by transitivity.
Use the announced coordinates. Bob's first effect is

```math
G=\tfrac13\left(2P+i|333\rangle\langle444|
                      -i|444\rangle\langle333|\right),
```

where $`P`$ selects triples without site 0. The complementary
effect is $`I-G`$. The two exceptional eigenvalues of $`G`$
are 1 and $`1/3`$. Each effect is positive and the complex
terms cancel on **every** input. Use the positive square
roots locally. The unnormalized loss spectrum is the
weighted histogram because no allowed word contains
both exceptional survivors. Each exceptional survivor
occurs in just one word. In units of one third the two
equal diagonal entries in the receiver histogram are
therefore replaced by their common value plus and minus
one. This follows by diagonalizing the Gram matrix of
the filtered receiver columns scaled by the square
roots of their multiplicities.

| Bob report | Probability | Forward bits | With off-diagonals removed |
| --- | ---: | ---: | ---: |
| $`G`$ | $`7/39`$ | 1.707546 | 1.714286 |
| $`I-G`$ | $`32/39`$ | −0.378906 | −0.375000 |

After clipping the actual mean is .306483 bits per
triple rounded. The positive forward branch beats the
.428572 reverse comparison from diagonal replacements.
The experiment is an interference and direction check.

The same replay measures the two crossed sums on the
[15- and 16-word list](triple.md#the-complete-list).
Both equal $`49/40`$ in physical normalization, whereas
both start at zero and cannot increase in mean along
a local tree. Its mean price rises to $`11009/4000`$
nats, enough to pay for the gain. The distinct exact
mismatch counts are 8,000, 12,000, 18,000 and 27,000
according to Hamming weight, with multiplicities
1, 3, 3, 1. Every coordinate in a given class is
equivalent under the independent site permutations.
If the labs instead choose a code of size $`m`$ with
the stipulated lottery and attempt its two projectors,
only $`m/8000`$ succeeds. Averaging gives $`1/512`$.
This is before processing any failures. Discarding
them gives only $`(45\log_2 15+320)/64000`$ bits.

For a cyclic control on two signals plus an untouched
third, use Alice words $`(\{4,i\},\{4,i\})`$ for $`0\le i < 4`$
on the first two. All independent site permutations with
the common inverse-multiplicity weight complete this
support test. Bob accepts survivor cells $`(i,i)`$ for
$`0\le i < 4`$. This gives two bits on probability $`1/4`$.
On failure the loss determines $`i`$ and the surviving
positions, so the first pair gives zero. Keep the cut
between the first signal and the other two. The
matched branch alone contributes $`15/8`$ to each test.
Its complement contributes $`-15`$ and $`-57/4`$.
The complete order satisfies both inequalities.
Dropping the complement would reverse this verdict.

[The second physical check](../checks/orientations.py)
reconstructs the two possible hashing directions from
the channel. It compares the actual and sign-averaged
entropies on nonorthogonal complex columns and checks
both ways to sample the graph, including a four-level
tree with 81 possible terminal histories. Run
`python3 -B checks/orientations.py` with NumPy.
