# What survives the two measurements?

[Research home](../README.md) · [Amplitude damping](README.md) · [Which first report to use](../contents.md#which-first-report-to-use) · [Checks](../checks/README.md)

Alice sends two excitations across five sites. Bob keeps the
blocks in which just one survives. On many such blocks, how
much can Bob tell Alice about the survivors while leaving
enough entanglement to improve the rate?

The test is unusually close. With free two-way classical
communication, a single excitation on [three rails](https://arxiv.org/html/2410.22295v2#S2.SS2)
gives $`\log_2(3)/3`$ ebits per transmitted qubit per unit of
small survival probability. In both constructions below,
a strict improvement requires more than **1.32080208… ebits
per saved block**. The information upper bound of
$`\log_2(5/2)=1.32192809\ldots`$ leaves little room.
[At most four first answers](four-answers.md) fall short at every
length, and through [seven saved flags](noisy-seven.md) every
finite first report falls short. Whether a bank of eight or more
flags with at least five first answers can tie in this measurement
order remains open.

[The five-name result](five-names.md) uses this same
order with a different preparation. [The new rate checks](counted.md)
cover a fully overlapping test and the uniform gap on
the specified nine-edge law.

## The experiment

With survival probability v, the Kraus operators on a qubit are
$`\mathop{\mathrm{diag}}\nolimits (1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$.
In a coherent superposition of the ten two-site occupations
with equal amplitudes, Alice keeps orthogonal labels of the
occupations and sends the five qubits. The count probabilities
are $`(1-v)^2,2v(1-v),v^2`$ in ascending order. Bob measures only
the count. A one-count history has amplitude
$`\sqrt{v(1-v)/10}`$ before normalization. Its normalized
purification, with E the inaccessible loss register, is

```math
\frac1{\sqrt{20}}\sum_{x\ne e}
 |\{x,e\}\rangle_A|x\rangle_B|e\rangle_E .
```

Pool n one-count flags in arrival order. At each actual
preparation outcome let A denote Alice's word of unordered
pairs with law p. Every p is available. Use every tuple g
of site permutations and a positive diagonal operator with
squared entry $`10^n p(g^{-1}a)/120^n`$. Exactly 12 permutations
send an individual pair to any specified pair. Thus every
column sums to one and each report has probability $`120^{-n}`$.
Relabel in the announced coordinates, merely changing the
index in the sum on E. Given A the surviving sites X choose
one endpoint of each pair independently and fairly. The
opposite endpoints form E.

Bob sends S from X with a finite stochastic kernel b. Alice
replies from $`(A,S)`$ with a finite kernel q. Her record R specifies
a cut at each position, a bipartition of the five sites with
the occupied endpoints on opposite sides. The physical joint
mass conditional on preparation is

```math
p(a)2^{-n} b(s\mid x)q(r\mid a,s),\qquad e=a\setminus x .
```

Each actual outcome uses one positive square root. Reversible
local diagonal phases can be undone. Adding probabilities
before the root and reading a finer outcome before erasing
its classical record are different operations. There is no
record of an unmeasured random variable. Both kernels are
complete on all columns, hence also on all $`50^n`$ lab inputs
including impossible ones. Complete null choices with valid
cuts. A rejection earning zero can be continued with any
valid cuts for an upper bound. Keep every branch at its
actual weight.

Let D be the loss side word. With R, either X or E determines D.
Bob can reveal the survivor sides without distinguishing
survivors at fixed E. Alice can then read the opposite
endpoints of her own pairs. They equal E without access
to the environment. At each $`e,s,r`$ the possible x label
distinct basis states at both labs. Their probabilities
normalized on that row are the Schmidt probabilities. In
nats the exact yield left for joint local distillation on
repetitions is

```math
Y=H(X\mid E,S,R).
```

[Pure-state concentration](https://arxiv.org/abs/quant-ph/9511030)
gives achievability. Giving the same pure labels in the
converse and using the rank test below gives the upper bound.
A nonseparating reply or an earlier coherent change of basis
is outside this score.

## Two comparisons on the same histories

Use natural logarithms unless rates in bits are specified.
Set $`F=(S,R)`$ and

```math
\begin{aligned}
B&=\tfrac12\ln6,\quad C=\ln(5/2), \\
c_*&=\tfrac56\ln3,\quad \Delta=nC-Y .
\end{aligned}
```

Cuts chosen before Bob can use at most $`nB`$. Drop his
message in the entropy. At a fixed pair and cut the
orientations are fair and the two available side sizes have
product at most six. A fixed two-versus-three cut with
independent uniform crossing pairs attains the bound on
omission. The [weak signed test](gain.md) beat that
absolute baseline by about $`1.59\cdot10^{-14}`$ ebits per flag.
The leading comparison needs about 0.02832 additional ebits
per flag.

To measure the deficit, draw W independently of X from the
**same conditional row** given $`(E,F)`$. Denote the resulting
law of $`(A,W,F)`$ by P. Compare it with the probability law

```math
Q(a,w,s,r)=p(a)5^{-n}b(s\mid w)q(r\mid a,s).
```

In Q the uniform word is initially independent of the pair
word. On P the cut sends W to the same sides as X, so $`(A,W,F)`$
recover $`(X,E)`$. The log likelihood ratio equals

```math
nC+\ln P(W\mid E,F)+\ln\frac{b(S\mid X)}{b(S\mid W)} .
```

The last term has mean zero since X and W have the same
joint law with F. Every positive atom has positive reference
weight. Thus for any positive function Z of $`(A,W,F)`$,

```math
\Delta=D(P\Vert Q)\ge
 𝔼_P\ln Z-\ln𝔼_Q Z .
```

The inequality follows by taking divergence against Q tilted
by Z and normalizing. The [site labels](labels.md) and
[products](products.md) use tests of reference mean at most
one. They can exploit equal-probability constraints on a
whole set of possible orientations. There is no additional
physical measurement.

For the specific message order let $`T=H(X\mid A,S)`$ and
$`J=I(W;A,R\mid S)`$. Since E is recovered in the above
calculation, $`H(W\mid A,F)=T+Y`$. The first report uses only
X. Consequently

```math
\begin{aligned}
Y+T&=H(X\mid S)-J, \\
\Delta&=n\ln5-H(X)+I(A;S)+J, \\
J&=I(X;R\mid S)+I(A;D\mid F) \\
&\quad+I(X;E\mid D,F).
\end{aligned}
```

For the last line expand $`H(X\mid F)`$ by D and use
$`H(D\mid A,F)=T`$. The [sharp-report estimate](sharp.md)
uses a fresh orientation of A to spend this budget once.
The [triangle proof](triangle.md) keeps the first equation
and uses the fact that Bob must use the same likelihood on
two different pairs when he sees the same survivor.
The divergence and the three-line formula evaluate the same
deficit. Never add their lower bounds.

## Rates and resources

Write $`y=Y/(n\ln2)`$ in ebits per flag. Count vacuum branches
at zero and two survivors at the full rank ten. The direct
five-site rate per channel use is

```math
R_5(v)=[2v(1-v)y+v^2\log_2 10]/5 .
```

For the [eight-site split](ordered-rate.md#two-rates-per-channel-use)
use three equal coherently labeled excitations on eight
sites. At one count Alice designates a three-site part
containing one excitation. Each input has
$`3\binom52=30`$ choices with squared entries $`1/30`$.
Bob projects onto that part or its complement. The unused
occupations factor out. With probabilities $`1/3,2/3`$ the
labs respectively obtain a maximally entangled qutrit or
the five-site flag above. Use qutrits separately, credit
no other count in this construction, and obtain

```math
R_8(v)=\frac{3v(1-v)^2}{8}
 \left(\frac{\log_2 3}{3}+\frac{2y}{3}\right).
```

The slopes are $`2y/5`$ and $`\log_2(3)/8+y/4`$. Both improve
on three rails only above $`c_*/\ln2`$. Here are upper bounds
rounded outward. Each row has its own hypotheses.

| Restriction | Ebits per flag, direct and split slopes |
| --- | --- |
| One site singled out, four alike | 1.311988, .524796, .526118 |
| Two sites alike, three alike | 1.315537, .526215, .527005 |
| Two sites individually distinguished, three alike | 1.319583, .527834, .528017 |
| Joint report of disjoint signed products, each of length at least three | 1.320792, .528317, .528319 |
| Triangle preparation at zero dependence cost, arbitrary site report | 1.320730, .528292, .528303 |

For example the [denser sign reply](sign.md) achieves about
1.210711 ebits per flag. At $`v=1/2`$ its direct rate exceeds
0.2871 per use versus 0.2642 rounded up for three rails.
The rank-ten term matters there. This comparison concerns
the leading coefficient at high loss. Neither that fixed
survival example nor the earlier half-survival codes
establish an optimum. At zero or unit survival use the
actual count probabilities.

For any fixed interior v use complete groups after collection.
Discard fewer than one group of leftovers. Back off the
frequency of each needed count by $`\epsilon`$ in N independent
parent blocks. The shortage probability per category is at
most $`\exp(-2N\epsilon^2)`$. At fixed finite group size sort
the resulting independent pure labels and project the Schmidt
strings onto their types. Conditional on type the spectrum
is flat and log rank per copy converges in probability to
the entropy. Take the large-bank limit at fixed slack first,
then remove slack and vary the group size before comparing
slopes.

For the two rational sign replies every positive **Schmidt
probability conditional on the realized pure label** exceeds
$`1/256`$. A label itself can be much rarer. In 100,000
collected triples take targets
of 350,000 and 370,000 Bell pairs respectively on the dense
and sparse inputs. With k the target, the expected mass
of Schmidt probabilities greater than $`2^{-k-1}`$ is below
$`e^{-54}`$ and $`e^{-40}`$ respectively. Apply the bounded-sum
inequality to independent surprises in $`[0,8]`$ bits including
the random pure labels. At a realized label word abort if
the excluded mass exceeds half. Otherwise project it out and
abort on that outcome. Failure probability is at most twice
the expected mass. On success every normalized weight is
at most $`2^{-k}`$, sufficient for exact conversion by
[majorization](https://arxiv.org/abs/quant-ph/9811053).
With a product fallback the trace norm error is at most
four times the indicated exponential plus twice the collection
failure probability. These are sufficient sizes.

For a converse, dephase the Schmidt basis of each conditional
pure state. The resulting separable comparison has mean
relative entropy cost Y. With actual output probabilities
$`p_j`$, ranks $`K_j`$ and target overlaps $`f_j`$, data processing
on the public outputs and the target projection gives

```math
\sum_j p_j[f_j\ln K_j-h(f_j)]\le Y
```

in nats for the entire bank, where h is binary entropy. A
separable state has overlap at most $`1/K_j`$ by Cauchy on
product vectors. If means of $`1-f_j`$ vanish, uniformly
linear log ranks suffice. Otherwise require sublinear
$`\sum p_j(1-f_j)\ln K_j`$. Aborts have rank one. The bound
holds at each finite length and averages over actual
preparations with their actual numbers of flags. Large
nominal ranks on rare failures earn no automatic credit.

All protocols use free classical communication and local
work, no preshared entanglement, side quantum link, shared
secret or access to the losses. A triple can use 21 bits
for the preparation, one for the sign, twelve for the
cuts, three for the sides and seven for the opposite sites
before concentration. Also account for count records and,
on eight sites, the part and projection. Verification uses
[the history check](../checks/sharp_histories.py) and [directed arithmetic](../checks/sharp_rates.py).
