# Four flags with a choice of hashing sender

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

A lab can wait until the last message to decide which way to hash.
The same bound applies to either choice, even if the labs return to
the four flags many times. The key is to give every prefix a price
that is independent of that eventual choice.

## The terminal bound

Take four independent [five-site one-count flags](counted.md).
One flag, including its inaccessible loss register, is

```math
\frac{1}{\sqrt{20}}\sum_{x\ne e}
    |\{x,e\}\rangle_A|x\rangle_B|e\rangle_E .
```

Alice holds occupied pairs and Bob holds surviving sites. Allow
a finite tree of local operations and classical messages with no
supplied entanglement. Resolve the paths to individual Kraus
operators in the proof, keeping private outcomes private in the
protocol. On a credited path choose a hashing sender T and a
receiver W. Require the **sender's accumulated effect** $`M_T^\dagger M_T`$
to be diagonal in that lab's original word basis. The diagonal
entries may be unequal. The receiver's columns can overlap, and
both labs can change bases at intermediate steps. Discarded paths
earn zero and need no effect condition.

Use natural logarithms and write $`[z]_+=\max(z,0)`$. For path
probabilities $`w_\ell`$ and normalized terminal states, the bound is

```math
\sum_{\ell\ \mathrm{credited}}w_\ell
  [S(W)_\ell-S(TW)_\ell]_+
  \ \le\ 3.66203\ <\ \frac{10}{3}\ln 3 .
```

The unit is nats **per four input flags**, including rejections.
For a credited coarser report require the condition on every
refinement in the chosen direction. The bound follows there by
convexity of the positive part of negative conditional entropy.
The [four-axis inequality](four-axis.md) supplies the continuous
table estimate in the proof. [Appendix I](../paper/record.pdf)
places the bound in the channel comparison.

## What the direction changes

Write $`u`$ for a receiver input word and $`v`$ for a sender input
word. Incidence $`u\sim v`$ means that on every axis the site
belongs to the pair. Let $`\alpha_u,\beta_v`$ be the squared norms of
the respective accumulated columns. Put

```math
 p=\sum_{u\sim v}\alpha_u\beta_v,\qquad N=20^4=160000 .
```

On a qualifying path an isometry restores the nonzero sender columns
to their original orthogonal labels times their norms. The sender
and loss words determine the receiver word, so the path probability
is $`p/N`$. At $`p>0`$ let $`U,V_{\mathrm{s}},E`$ be the receiver, sender
and loss labels under the law $`\alpha_u\beta_v/p`$ on incidences.
Give zero mass paths zero credit. On discarded paths we will use
the column norms without identifying $`p/N`$ with their probability.

By purity the signed information is $`S(T\mid E)`$. In this
calculation, draw independent fair signs for every site on each
axis. Apply the signs to both T and E, multiplying the two site
signs on a pair label. The product on an incidence is precisely the
sign of $`u`$. If T holds a pair, the repeated lost-site sign cancels.
If T holds a site, its sign times the lost-site sign gives the pair.

Averaging cannot decrease conditional entropy, by concavity and
local unitary invariance. Distinct receiver words have different
sign characters and disjoint supports in the sender-loss basis.
Within one word the receiver vector is common, so averaging leaves
one pure block per word. Its loss marginal is diagonal since at
fixed $`u`$ different losses have different sender labels. Hence

```math
\begin{aligned}
 S(T\mid E)&\le H(U)-H(E)\\
            &=H(V_{\mathrm{s}}\mid E)-H(V_{\mathrm{s}}\mid U).
\end{aligned}
```

The identity uses the bijection between receiver and loss at fixed
sender. The second term matters. At the uniform input the first
alone is $`4\ln 4`$, already too large.

### Why a diagonal receiver alone is insufficient

Take Bob as sender. Project three flags onto Alice's pair 01 and
Bob's site 0. On the fourth let Alice have a diagonal filter with
squared entries $`(1,1,2)/2`$ on pairs 01, 02, 12. Bob sends sites
0, 1, 2 to $`(|0\rangle,|1\rangle,|1\rangle)/\sqrt{2}`$. All
remaining columns vanish. Each filter is a contraction and admits
a complementary rejection.

In units of one eighth the reduced Alice and loss matrices are

```math
\begin{pmatrix}2&1&0\\1&2&0\\0&0&4\end{pmatrix},
\qquad
\begin{pmatrix}2&0&0\\0&3&2\\0&2&3\end{pmatrix}.
```

Their spectra give $`H((1,3,4)/8)-H((2,1,5)/8)`$, about
$`+0.074059`$ nats. Using their diagonals gives about $`-0.042475`$.
Thus this change of hypothesis breaks the signed comparison.
See also the [interference analysis](phase.md) for a different
input size.

## A price fixed before the messages

At **every** prefix use all $`50^4`$ input pairs, including
incompatible ones. For an axis set D write $`p_D`$ for the sum
of $`\alpha_u\beta_v`$ imposing incidence only on D. Thus
$`p_\varnothing=\|\alpha\|_1\|\beta\|_1`$ and $`p_{[4]}=p`$.
Use a row set R and its complementary column set C. At a receiver
row i and a sender column j write

```math
\begin{aligned}
 A&=\sum_{u_R=i}\alpha_u,&
 Q&=\sum_{u_R=i,\ u_C\sim j}\alpha_u,\\
 B&=\sum_{v_C=j}\beta_v,&
 V&=\sum_{v_C=j,\ v_R\sim i}\beta_v .
\end{aligned}
```

For thresholds k and h form the crossed sum

```math
\begin{aligned}
 f&=A-kQ,\qquad g=B-hV,\\
 J(R,C;k,h)&=\sum_{i,j}\big[fg-(-f)_+(-g)_+\big].
\end{aligned}
```

Let the bar denote the uniform average over the four singleton
choices of R. With exact decimal constants use

```math
\begin{aligned}
 k&=36,\quad h=11/2,\quad L=.00291,\\
 a&=.0233081875,\quad b=2.59067639453125,\\
 c&=.0327957,\quad d=.00504885,\\
 P_{R,C}&=a p_\varnothing+b p+c p_C+d p_R\\
 &\quad+\tfrac L2[J(R,C;k,h)+J(C,R;h,k)],\\
 P&=\overline{P_{R,C}} .
\end{aligned}
```

Exchanging the labs interchanges the two crossed sums. The
thresholds exchange with the axes. Thus either lab can be used
first at a prefix where the future sender is unknown.

Each sum of $`fg`$ expands to
$`p_\varnothing-kp_C-hp_R+khp`$. On a pair that hits r axes, the
coefficient of the averaged bilinear part and the full price
on that pair alone with unit weights are as follows.

| Hits | Bilinear coefficient | Price on one pair |
| --- | --- | --- |
| 0 | .0262181875 | .0262181875 |
| 1 | .02347915 | .02347915 |
| 2 | .0207401125 | .0207401125 |
| 3 | .00001 | .00001 |
| 4 | 3.11015413203125 | 2.65182913203125 |

Indeed the row hits with frequency $`r/4`$, and the entire column
hits with frequencies $`0,0,0,1/4,1`$. Only full incidence on a
unit pair subtracts $`L(k-1)(h-1)`$. With three hits, one choice
of row gives $`a+c-35L=-.0457461125`$. The other three each give
$`a+d-4.5L=.0152620375`$. Averaging makes the price positive by
just $`.00001`$.

Each subtracted term is convex in either list with the other fixed.
Thus P is separately concave and homogeneous, hence separately
superadditive. Splitting both lists into point masses proves
$`P\ge0`$ everywhere. At each local operation Kraus completeness
splits the acting lab's list entrywise and leaves the other fixed.
Consequently the sum of terminal prices is at most the root price,
including all rejections. This step uses the [order of local
operations](ordered.md). Completeness of a list of product
operations alone supplies no such sequence of splits.

At the uniform root, incidence on each axis has fraction $`2/5`$
from either side. Both factors in the crossed sums are negative
because $`36(2/5)^3>1`$ and $`(11/2)(2/5)>1`$, so the sums vanish.
With just one list uniform, one factor stays nonpositive in each
crossing, and each crossed sum is nonpositive. In either case
$`p_D=p(5/2)^{4-|D|}`$ by counting incidences in the uniform list.
Hence

```math
 P\le p\left[(5/2)^4a+b+(5/2)c+(5/2)^3d\right]
    =3.66203\,p .
```

The root has $`p=N`$. We have yet to show that the terminal
price pays the clipped entropy times p.

## One random table for all four cuts

Fix a loss word e. The $`4^4`$ survivor words avoiding e in each
coordinate match the occupied words obtained by adding e. On
this matching, opposite endpoints are incident on any given axis
exactly when their survivor indices there agree. This holds in
either direction. A pair of endpoints taken from different cells
can agree on some of the axes.

Put $`s_u=\sum_{v\sim u}\beta_v`$, summing over **all** losses.
For each positive incidence $`(u,v)`$ at e independently retain its
cell with probability $`\beta_v/s_u`$. At a retained cell place
$`z=\alpha_u,\ t=s_u`$. Use zeros everywhere else, including
when the denominator vanishes. Make one draw per loss and use it
for every cut. This [random subset construction](hits.md) gives
neither lab access to e.

Write $`m=\alpha_u\beta_v`$ and $`m'=zt`$ cellwise, with totals
$`p_e,p'`$. Let $`\mathrm{𝔼}_e`$ average over the draw at e. Then
$`\mathrm{𝔼}_e m'=m`$. Convexity of $`x\ln x`$ on the total gives

```math
\begin{aligned}
 \mathrm{𝔼}_e[p'H(m'/p')]
 &\ge p_e H(m/p_e)\\
 &\quad+\sum_{(u,v)\ \mathrm{at}\ e}m\ln(\beta_v/s_u).
\end{aligned}
```

Indeed the cell term $`m'\ln m'`$ has expectation
$`m\ln(\alpha_u s_u)`$ on positive entries. Take null contributions
as zero. Summing the right side over e gives
$`p[H(V_{\mathrm{s}}\mid E)-H(V_{\mathrm{s}}\mid U)]`$. The left side is also
nonnegative, so it pays the positive part once per physical leaf.

On a retained table the first crossed sum uses row totals of z,
column totals of t and their respective entries at the crossing.
The second uses t and z in reverse order on the same array.
Thus the [real table inequality](four-axis.md) bounds $`p'H(m'/p')`$
by this table's P. We now show that the sum of expected table
prices over losses is at most the physical P.

## Paying for mismatches and subtractions

**Bilinear terms.** For a fixed physical pair $`(u,v)`$ the hit
pattern is the same wherever the pair occurs. A full hit occurs
once, in the same cell, and has expected product $`\alpha_u\beta_v`$.
A miss can occur at several losses. It uses two different cells
$`(u,v')`$ and $`(u',v)`$ at the same loss. Independence gives
expected product at most $`\alpha_u(\beta_{v'}/s_u)\beta_v`$.
Each $`v'`$ determines the loss and hence $`u'`$ if present. Summing
over $`v'`$ costs at most $`\alpha_u\beta_v`$. All **averaged**
bilinear coefficients in the table above are positive, so the
expected bilinear payment fits.

**Subtractions.** Here the inequality must run in the other
direction. Fix one physical crossing $`(i,j)`$ in either orientation,
using its corresponding thresholds k and h. Put
$`K=k-1,\ H_0=h-1,\ D=B-V`$. We seek at least
$`(kQ-A)_+(hV-B)_+`$ in total expected subtractions for this
crossing. If $`V=0`$ this is immediate.

For $`V>0`$, pair every positive u counted in Q with every positive
v counted in V. Each such pair is a hit, and $`s_u\ge V`$. At this
crossing the hits have distinct losses. Given the loss, i recovers
$`v_R`$ and j recovers $`u_C`$.

Condition on retaining this hit. Let $`O_{uv}`$ be the expected
sum of the other z entries on its row. The other t entries in
its column have expected sum at most D. Their sender labels miss
i and each has mean at most its original weight. The two sums use
disjoint cells and are independent. Jensen on each positive part
bounds the unconditional contribution below by

```math
\begin{aligned}
 &\frac{\beta_v}{s_u}(K\alpha_u-O_{uv})_+(H_0s_u-D)_+\\
 &\qquad\ge
 \frac{\beta_v}{V}(K\alpha_u-O_{uv})_+(H_0V-D)_+ .
\end{aligned}
```

The second line uses monotonicity of $`(H_0-D/s)_+`$ for $`s>0`$.
Each term of $`O_{uv}`$ is $`\alpha_w\beta_y/s_w`$ from an incidence
$`(w,y)`$ at this loss with $`w_R=i`$ and $`w_C\not\sim j`$. A miss
on just **one** column coordinate suffices. This incidence determines
the loss and hence the original hit at the fixed crossing. It is
counted at most once. The fractions over all y incident to w sum
to at most one. Therefore

```math
 \sum_{u,v}(\beta_v/V)O_{uv}\le\sum_{u,v}O_{uv}\le A-Q .
```

For each u the weights $`\beta_v/V`$ sum to one. Summing the lower
bounds gives at least

```math
 (KQ-(A-Q))_+(H_0V-D)_+=(kQ-A)_+(hV-B)_+ .
```

For this orientation each retained cell belongs to a unique
physical crossing. We can add these inequalities without counting
any subtraction twice. Thus, writing $`P'_e`$ for the random table
price, the comparisons give

```math
\begin{aligned}
 p[S(W)-S(TW)]_+
 &\le \sum_e \mathrm{𝔼}_e[p'H(m'/p')]\\
 &\le \sum_e \mathrm{𝔼}_e P'_e\le P .
\end{aligned}
```

Summing over leaves and dividing by N proves the terminal theorem.

## Banks and later operations

**Separate groups.** For independent groups of four kept quantumly
separate at both labs, allow classical interleaving, revisits and
different qualifying directions. The mean sum of clipped scores
is at most 3.66203 nats times the expected number of groups opened,
including rejected ones. At a refined prefix sum $`P_g/N`$ for each
open group g multiplied by the product of the **physical** prefix
probabilities of all other groups. At a local split the active
term cannot increase in sum, and the others sum exactly. Opening
a fresh independent group adds at most 3.66203 times the actual
probability of the opening. The refined outputs are products.

**A joint receiver.** Fix a common direction. The receiver can
act jointly if the sender selects groups of untouched flags by
public information and keeps their quantum registers separate
throughout, using only classical control between groups and no
regrouping. On a credited refined path require diagonal effects
for every opened group, including any set aside. The same bound
applies to the clipped score of the entire output.

At an opening absorb everything except this group's sender and
loss systems into the receiver vectors, as in the [bank
argument](unequal.md#revisits-and-the-rate). Conditional on each
receiver input label, the untouched sender has uniform incidence
weights. The root bound with one uniform list therefore applies.
Each later operation splits either this sender's list or the
enlarged other side's list. On a pure final path the chain rule and strong
subadditivity give

```math
 S(T_1\cdots T_m\mid E_1\cdots E_m)
 \le \sum_g S(T_g\mid E_g).
```

Untouched discarded sender labels can be resolved in their input
basis for this upper estimate, at zero score. Take positive parts
and sum the bounds conditional on the actual openings. Factorization
of the sender's terminal effect alone would leave the prefix
argument unproved.

**Collective continuation.** Suppose independent groups have
reached public stopping outcomes satisfying the sender condition
on retained refinements. Discard unqualified branches completely.
For subsequent joint local operations and classical communication,
or operations preserving positive partial transpose on each report,
add the mean ambiguity
$`\sum_\ell w_\ell H_\ell(V_{\mathrm{s}}\mid U)`$ on retained paths
to the 3.66203 nats per input group.

Indeed at fixed loss the conditional pure component has Schmidt
entropy at most the sender label entropy there, by dephasing that
lab. Mix its Schmidt-diagonal separable comparators with the same
loss probabilities. Joint convexity bounds the relative entropy
of the path output against this comparator by

```math
 H(V_{\mathrm{s}}\mid E)\le P/p+H(V_{\mathrm{s}}\mid U).
```

Use the true path weights, forget any private refinements and
take product comparators on independent repetitions. For output
reports of probabilities $`q_j`$, target ranks $`m_j`$ and overlaps
$`f_j`$ with the corresponding maximally entangled states, the
resulting total comparison bounds

```math
 \sum_j q_j[f_j\ln m_j-h_2(f_j)]
```

from above, with binary entropy in nats and rank one on abort.
A state with positive partial transpose passes each target
projection with probability at most $`1/m_j`$, since the partially transposed
projection is the swap divided by $`m_j`$ on the target subspace.
Apply data processing to the report and projection, dropping
the nonnegative relative entropy of the report laws. To bound
mean log rank at scale n require
$`\sum_j q_j(1-f_j)\ln m_j=o(n)`$. The binary entropy costs at most
$`\ln 2`$ for the entire output report. A terminal hashing estimate
alone does not remove the ambiguity charge.

## The separating experiment

In the [ordered five-site experiment](counted.md), allow any
announced joint preparation, any finite first report S by Bob
and any joint stochastic separating reply R by Alice. Use one
positive square root per actual outcome. Append Bob's cut sides
and Alice's opposite endpoints. Bob's accumulated effect is
diagonal after pulling back the announced permutations. Alice's
pair word and the transcript now determine Bob's word, so the
ambiguity vanishes.

At fixed loss and cuts the sides are determined. Alice's readout
is the loss itself. Thus the appended pure states have average
Schmidt entropy $`Y=H(X\mid E,S,R)`$, where X is Bob's survivor
word. Even before the appended readouts the same pure components
give a separable comparison of cost Y on repetitions. In this
experiment $`Y\le3.66203`$ nats per group includes collective
continuation.

The gap to the leading tie exceeds .000010962227 nats per four
flags. With $`y=3.66203/(4\ln 2)<1.320798131`$ ebits per flag, the
[two channel conversions](counted.md#two-normalizations) give
leading coefficients at most

```math
 \frac{2y}{5}<.528319253,\qquad
 \frac{\log_2 3}{8}+\frac y4<.528319846 .
```

Both are below $`\log_2(3)/3`$ in ebits per channel use per unit
survival. The split conversion counts only its one-count branch.
The comparisons apply within the stated constructions and leave
unrestricted two-way capacity open.

## Checks

Run `python3 -BS checks/four_lift.py` from the repository root with
Python 3.10 or later. The [transfer checker](../checks/four_lift.py)
enumerates all 6,250,000 input pairs. A weighted example on 144 hits
at 75 losses has a mismatch that can be used twice before random
retention. The check sums all positive-probability subsets at each
loss, 812 in total when Alice receives and 204 when Bob receives.
It compares the 235 nonzero physical subtractions individually in
each direction and tests the effect of exchanging thresholds.

Prices and retention comparisons use rational arithmetic. The
entropy diagnostics on these subsets use floating point. Integer
powers certify the two signs in the receiver example, and rational
logarithm bounds certify the rate comparisons. The general
real-table estimate has its own [certificate](../checks/four_axis.py).
