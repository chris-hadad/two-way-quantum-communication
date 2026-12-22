# From a cut to a channel rate

[Research home](../README.md) · [Amplitude damping](README.md) · [Which first report to use](../contents.md#which-first-report-to-use) · [Checks](../checks/README.md)

The question is about the **coefficient of survival** in
entanglement per channel use. The [three-rail encoding](https://arxiv.org/html/2410.22295v2#S2.SS2)
delivers $`v\log_2(3)/3`$ ebits per qubit channel use at
survival probability v. The receiver can distinguish the
vacuum from a transmitted qutrit without measuring its
logical label. In the two constructions below we would
need **more than 1.32080208… ebits** per saved five-site
block to improve this coefficient. The unrestricted
two-way channel rate is open.

## What each lab can do

Use qubit Kraus operators
$`\mathop{\mathrm{diag}}\nolimits (1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$.
Alice retains an orthogonal label of each term in the
equal coherent sum of the ten two-excitation occupations
across five sites. Bob measures only the count. In ascending
order the probabilities are $`(1-v)^2,2v(1-v),v^2`$.
An oriented one-count history has amplitude
$`\sqrt{v(1-v)/10}`$ before normalization. Including the
inaccessible loss register, the normalized state is

```math
\frac{1}{\sqrt{20}}\sum_{x\ne e}
 |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

Save n one-count flags. In each announced preparation Alice
has a word A of unordered pairs. She can prepare any joint
law p on it. For each tuple g of site permutations take a
public diagonal operator of squared entry
$`10^n p(g^{-1}a)/120^n`$. Exactly 12 permutations send a
given pair to a specified pair at one position. Thus the
sums of squared entries are one on every column. Each
outcome has probability $`120^{-n}`$. Use the announced
coordinates to relabel the two laboratories. Relabeling E
is only a change in the summation index.

Given A, X selects one site in each pair by independent
fair coins. E is the word of other sites. Bob reports S
from the entire X. Alice replies R from $`(A,S)`$, specifying
a bipartition on every position separating the two occupied
sites. Both kernels may be joint and stochastic, with
finite outputs of arbitrary size. Apply one positive
square root per actual outcome. The squared amplitude is

```math
p(a)2^{-n} b(s\mid x)q(r\mid a,s).
```

These are coherent filters. There is no measurement of a
finer random choice implicit in either kernel. Reading it
and erasing its classical record can lose entanglement.
Known local diagonal phases are reversible. All columns
sum to one separately, so the effects sum to the identity
also on the incompatible inputs among the $`50^n`$ local
label pairs. On a null input use valid separating cuts.
A rejected outcome with zero credit can be continued
with any separating choice for an upper bound.

The exact yield remaining for local distillation on
repetition is $`Y=H(X\mid E,S,R)`$ in matching logarithmic
units. Bob can read and send his cut sides. These were
already determined on each E component. Alice can then
extract and announce the opposite sites of her pairs,
which equal E. No laboratory measures the environment.
At each fixed $`E,S,R`$ distinct survivors now have distinct
basis labels at both ends. The conditional probabilities
are exactly the Schmidt probabilities. Sorting the pure
labels and applying [concentration](https://arxiv.org/abs/quant-ph/9511030)
gives the rate. The converse below also allows collective
processing on repetitions. An ambiguous reply or a
coherent change of basis before this order would need
its own comparison.

For cuts chosen before the first report, remove the
report in the entropy upper bound. The two sides of
each occupied pair are equally likely and the product
of their sizes is at most six. Thus the upper bound is
$`\log_2(6)/2`$ per flag. Omission attains it on a uniform
crossing preparation. A [tuned weak measurement](gain.md)
beats it by about $`1.59\cdot10^{-14}`$ ebits per flag.
A [retuned weak product](weak-lines.md) gives a slightly
larger verified gain. The [full segment bound](ten-edges.md)
addresses arbitrary reports on specified product inputs. The [overlapping test](combined.md)
has real gains against a compulsory earlier choice.

## Two normalizations

Write $`y=Y/(n\ln2)`$ if Y is in nats. The vacuum earns
zero. The two-count branch has rank ten and is maximally
entangled. Counting it separately gives

```math
R_5(v)=[2v(1-v)y+v^2\log_2 10]/5 .
```

For the split, use three equal coherently labeled
excitations across eight sites. At one count Alice
designates three sites containing exactly one excitation,
with squared entry $`1/30`$ for each of the $`3\binom52`$
choices on every occupation. Bob projects into that part
or its complement. The unused labels factor out. With
probabilities $`1/3,2/3`$ the labs obtain a perfect qutrit
or the five-site flag respectively. Use the qutrits
separately and take no credit for other counts here.

```math
R_8(v)=\frac{3v(1-v)^2}{8}
 \left(\frac{\log_2 3}{3}+\frac{2y}{3}\right).
```

The slopes $`2y/5`$ and $`\log_2(3)/8+y/4`$ both beat the
reference only above $`y=5\log_2(3)/6`$. The following are
outward upper bounds. The first row covers all first
reports for its law. The other rows require the specific
first test on independent triples, with joint replies.

| Input and rule | Ebits per flag, direct and split slopes |
| --- | --- |
| [Missing edge](five-names.md), all lengths | 1.320699, .528280, .528295 |
| [Overlapping](combined.md), missing | 1.224198, .489679, .504170 |
| Overlapping, full | 1.219514, .487806, .502999 |
| Overlapping, dense | 1.223071, .489229, .503889 |
| Overlapping, free preparation | 1.265527, .506211, .514503 |

For example, with the optimal free preparation the
direct rate at $`v=1/2`$ is about .292649 per use including
rank ten. This exceeds .264161 rounded up for three rails.
Ignoring rank ten reverses the comparison at this survival
probability. This is a check of units. None of these
slope bounds settles an optimum at finite survival.

## What repetition costs

Use only local operations and free classical communication.
There is no shared entanglement, hidden oracle, quantum side
link or secret seed. In addition to the count records, one
triple can use 21 bits for the preparation, one for the
sign, twelve for the three cuts, three for the sides and
seven for the recovered losses before concentration.
A general report with m possible values requires at most
$`\lceil\log_2 m\rceil`$ bits. The split also requires the
part and projection result. A hidden computation of a
likelihood does not grant either lab its refining labels.

For a fixed interior v use N independent parent blocks.
Back off the required frequencies by $`\delta`$ and discard
fewer than one group of leftover flags. Each required
category has shortage probability at most
$`\exp(-2N\delta^2)`$. At fixed finite group size the pure
labels are independent on repetitions. Projection onto
Schmidt types produces exact flat spectra of multinomial
rank. The log rank per repetition converges in probability
to Y. Use growing banks before removing the slack, then
vary group size before taking the high-loss limit.
At $`v=0,1`$ use the actual counts.

For a concrete estimate take 300,000 **collected triples**
and target 1,065,000 Bell pairs. On each of the three
fixed-input late witnesses and the six-weight rational
free-input witness, every positive Schmidt probability
**conditional on its pure label** exceeds $`2^{-12}`$.
Some labels themselves are much rarer. The [direct check](../checks/sign_histories.py)
bounds the minimum on every row. Drawing a Schmidt index
in the proof gives independent surprises in $`[0,12]`$ bits
including the random labels. Their mean per triple exceeds
3.65854. By the bounded-sum inequality the expected mass
of probabilities above $`2^{-1065001}`$ is below $`e^{-49}`$
with [this slack](../checks/site_rates.py). Abort if the excluded mass
is more than half. Otherwise project it out and abort on
the excluded outcome. The conditional failure probability
is at most twice that mass in either case. On success every
normalized probability is at most $`2^{-1065000}`$, enough
for exact conversion by [majorization](https://arxiv.org/abs/quant-ph/9811053).
A product fallback gives trace norm error at most
$`4e^{-49}`$ plus twice the collection failure probability.
These are sufficient counts, with no practical precision
claim.

Conversely dephase each conditional pure state in its
Schmidt basis to obtain a separable comparator. Include
the pure labels on both sides before processing. The
mean relative entropy in nats is Y. On public outputs
with probabilities $`p_j`$, target ranks $`k_j`$ and overlaps
$`f_j`$, the target projections therefore give

```math
\sum_j p_j[f_j\ln k_j-h(f_j)]\le Y .
```

Indeed any separable comparison passes a given projection
with probability at most $`1/k_j`$ by Cauchy on product
states. Data processing gives this inequality even when
the comparator has different probabilities for the public
outputs. Use the entire bank and rank one on abort. In a
sequence with vanishing mean infidelity, a uniform linear
bound on log rank suffices. More generally require
$`\sum_j p_j(1-f_j)\ln k_j=o(n)`$ when normalizing by n.
For instance a failed branch of probability $`1/n`$
advertising $`2^{n^2}`$ would add n to the mean log rank
in bits even though its probability vanishes. The overlap
test gives that fictitious gain no credit.

The comparisons hold at each finite size, averaged over
the actual preparation outcomes and numbers of flags
to which their hypotheses apply. No independence across
survival categories beyond that used in the stated
constructions is needed for the entropy converse.
