# One bit about four million survivors

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

**An attainable gain.** In the [ordered experiment](counted.md)
there is a preparation and one binary report that leave more than

```math
\frac{\log_2 6}{2}+2.44228\cdot10^{-11}
```

ebits per saved flag for distillation. Every choice of separating
cuts before the report, including omission at any preparation, has
ceiling $`\log_2(6)/2=1.292481250360578\ldots`$. Thus **waiting beats
the best earlier choice**. The guaranteed gain per flag is over
1,500 times that of the [weak triple example](witnesses.md).
The rate still falls well short of the $`1.32080208393\ldots`$ needed
to improve the leading coefficient of three rails.

The idea is to weight a sum of Alice's pair marks differently
according to how much it would help if Bob later said yes. She
chooses one input before he speaks. Bob reports a noisy event
depending on the size of a sum of **his** marks. After a yes,
Alice uses one rule. After a no, she chooses between two other
rules by an exponential tilt. He never sends his sum. Even the
binary sign she may announce on no is distinct from his report.
The gain depends on retaining coherence within the resulting
classes. Reading either sum in full destroys it for these rules.

[Another binary measurement](threshold.md) works with triples.

Here groups have
two flags, the input is chosen by a variational calculation and
the entire report is one draw on the bank. The pairs enter
only in calculating marks. One stochastic kernel acts on the
whole word, coupling the different groups. This also
explains why the [weak length result](weak-length.md) does not
apply. The rare likelihood vanishes on some inputs and exceeds
.90 on others.

## The reference laws

Use nats except where specified. Take $`m=2,000,000`$ groups, $`n=2m`$
flags and $`B_*=\ln(6)/2`$. On one group of two unordered pairs A,
with survivors X and losses E, put

```math
f=(1,-1,0,0,0),\qquad
 U=\prod_{i=1}^2 f(X_i),\qquad V=\prod_{i=1}^2\sum_{a\in A_i} f(a).
```

Call 0 and 1 marks and 2, 3, 4 neutral. A cut is identified by
its two-site side. For $`s=0,+1,-1`$ let $`B_s`$ be the following
law on cuts, pair words and orientations in one group.
Write $`B=B_0`$ and

```math
t=1/1170,\qquad w=16/1177.
```

1. With probability $`1-w`$ choose two independent uniform cuts
   among the three neutral pairs. Call this the main case.
2. Otherwise choose a split tuple. Each cut has one mark and one
   neutral site. Give the 36 tuples weights proportional to
   $`1+s\chi`$, where $`\chi`$ is the product of the two small-side
   marks. Their conditional weights are $`(1+s\chi)/36`$.
3. Independently on the two axes choose a uniform crossing pair,
   then orient with a fair coin. The orientation never depends
   on the choice of cuts given the pairs.

Every pair word has positive probability under all three laws.
On an unordered pair with exactly one mark, among compatible
split cuts two put the mark on the small side and one puts it
on the larger side. With zero or two marks the split sign has
zero mean. Consequently only $`V\ne0`$ sees a difference.
The fraction of the weight there from split cuts is
$`(w/4)/[(1-w)4/9+w/4]`$. Multiplying by $`1/9`$ gives

```math
B_s(a)= B(a)(1+st V(a)).
```

The two programs independently check this on all 100 words.
Use $`q_s`$ for the product conditional law of the cuts from
$`B_s^m`$ given all pairs, and
$`\ell_s=\sum_j\ln(1+stV_j)`$. No random reference input
or cut tuple has to be measured.

## The actual experiment

Let y be the centered residue of $`\sum_j V_j`$ modulo 16384.
Bob's report uses the residue of $`\sum_j U_j`$ modulo 8192.
With $`u`$ its cyclic distance from zero, define $`H`$ by linear
interpolation through the [65 integer knots](../checks/bank_steps.py)
at $`0,64,\ldots,4096`$, divided by $`10^8`$. At **4096 alone**
replace the interpolated value by zero. Bob uses probabilities
$`H,1-H`$ on his word. We write $`b_0=H`$ and $`b_+=b_-=1-H`$.
Only the pair $`H,1-H`$ belongs to Bob. On rare, Alice uses $`q_0`$.
On common she reports a sign $`s=+1,-1`$ with probabilities
$`r_{sy}`$ defined below and uses $`q_s`$. Thus this branch
uses one joint likelihood $`r_{sy} q_s(C\mid A)`$ for sign
and cuts C. Put $`r_{0y}=1`$.

For any loss and cuts, let $`W_C`$ be the product of the sizes
of the n sides opposite the losses and put
$`L=\ln W_C-n B_*`$. At fixed pairs and cuts the orientation
mean of L before the report is zero. In each group let $`Z_j`$
be the product of f on the two lost sites in the main case,
zero otherwise. Put $`Z=\sum_j Z_j/468`$. These quantities are
row functions in the entropy comparison. Neither lab needs
an oracle for E. Define

```math
\begin{aligned}
 v_0 &=.06432 Z^2,&
 v_{\pm1}&=\mp .00513 Z-.00351 Z^2,\\
 M_s&= v_s-\ln 𝔼_{B_s^m}e^{v_s}.
\end{aligned}
```

In the following formulas draw **pairs from $`B^m`$** and
orient fairly. Write $`a_y`$ for the probability of residue y.
Take expectations conditional on y, using $`q_s`$ for a term
indexed by s. In particular the law on pairs in this expectation
is the same for all s. With $`p_*=.0485`$, define

```math
\begin{aligned}
 k_y&=𝔼_y H,&
 D_y&=𝔼_y D_{\mathrm{Ber}}(H\Vert p_*),\\
 c_{sy}&=𝔼_y[b_s(L+\ell_s+M_s)],&
 v_{sy}^*&=c_{sy}/(1-k_y)\quad(s=\pm1),\\
 r_{sy}&=\frac{\exp(v_{sy}^*)}{\exp(v_{+y}^*)+\exp(v_{-y}^*)}
    \quad(s=\pm1),\\
 g_y&=c_{0y}-D_y+(1-k_y)
       \ln\frac{\exp(v_{+y}^*)+\exp(v_{-y}^*)}{2},\\
 N&=\sum_{|y|\le5400} a_y e^{g_y}.
\end{aligned}
```

The denominator $`1-k_y`$ is positive. Alice prepares

```math
p(a)=B^m(a)\,\mathbf1_{\{|y|\le5400\}} e^{g_y}/N
```

before observing the report. The indicator specifies accepted
**residues** of a prior. There is no postselection of a physical
bank. On unused pair words take the two common signs
with equal probabilities and keep the indicated conditional
cut law for each sign, including sign zero on the rare
report. These rules define complete
probability columns on all local basis vectors. Their positive
square roots give a local instrument with no additional refinement.
Known local diagonal phases can be reversed. The [permutation
filter](counted.md#what-each-lab-can-do) realizes p on
every announced branch starting with the equal two-excitation
state. The conditional history mass in announced coordinates is

```math
p(a)2^{-n} b_s(X)r_{sy}q_s(C\mid A).
```

## Why the lower bound works

The reference weight for a loss, sign and cuts row is its
probability under $`B_s^m`$ times $`\pi_s e^{M_s}`$, with
$`\pi_0=p_*`$ and $`\pi_+=\pi_-=(1-p_*)/2`$. This defines a
probability law Q on rows. Use P for the actual row law.
Conditional on the row in the untilted reference, the
survivor word is uniform on the full box of size $`W_C`$.
The log of the reference row probability divided by the
actual **cell** probability is therefore

```math
\ln W_C+\ln N-g_y+\ell_s+M_s+
      \ln\frac{\pi_s}{b_s r_{sy}} .
```

Only positive actual cells are used. Under P replacing
the numerator by the actual row probability adds exactly
$`D(P\Vert Q)`$ to the mean. The resulting mean is the actual
Schmidt entropy $`Y=H(X\mid E,\text{transcript})`$.

At fixed y, the expected sum of the report and sign log
terms is $`-D_y-(1-k_y)D_{\mathrm{KL}}(r_y\Vert{\mathrm{fair}})`$.
The remaining terms, after subtracting $`n B_*+\ln N-g_y`$,
give $`c_{0y}+\sum_{s=\pm1}r_{sy}c_{sy}`$. The exponential
choice of $`r_y`$ exactly maximizes this sum minus the sign
cost. Including $`-D_y`$ gives $`g_y`$. Thus

```math
\boxed{Y-nB_*=\ln N+D(P\Vert Q)
             \ \ge\ \ln N+D_{\mathrm{Ber}}(p_{\mathrm{rare}}\Vert p_*).}
```

The last step keeps the actual rare/common report in the
comparison. The [second calculation](bank-cycle.md)
identified this additional positive term. The prior itself
maximizes the first lower bound among choices of density on
the allowed y values, for these conditional allocations and
reference prices. Indeed for a different distribution v on
these residues the corresponding value is
$`\sum_y v_y g_y-D(v\Vert a)=\ln N-D(v\Vert a e^g/N)`$.
No global optimality of the instrument is assumed.

## Numerical evidence

The [positive recurrence](bank-steps.md) and the independent
[cyclic calculation](bank-cycle.md#cyclic-calculation-and-arithmetic-checks)
give the following enclosures. The shorter endpoints below
allow rounding. The sharper lower-bound expression comes from
the independent integer calculation.

| Mean or sum | Value between |
| --- | --- |
| N | 1.00006771401557 and 1.00006771401558 |
| Rare probability | .04848377615595 and .04848377615596 |
| $`\ln N`$ in nats | .00006771172308 and .00006771172309 |
| Lower bound retaining the report, nats | .00006771457523 and .00006771457524 |
| Gain in mean log box, nats | .01025 and .01027 |
| Mean report divergence to .0485, nats | .00400 and .00401 |

The box gain is also an upper bound on the actual gain.
In particular the achieved y in **ebits per flag** satisfies

```math
1.2924812503850009 < y < 1.292481255.
```

Here y denotes the rate. The residue variable has been summed out.
For the same undisturbed preparation even the best early cuts
without a compulsory first report cannot exceed $`B_*`$ nats per
flag. Every cut has side-size product at most six and the two
orientations are equally likely before Bob's operation. A fixed
early decision followed by a compulsory report can only reduce
that conditional entropy. The bound includes every omitted cut,
zero-weight action, hidden random label and joint prior. At
arbitrary preparation the omission ceiling is attained by a
single balanced cut per axis and uniform crossing pairs.
Reversing the rare and common response kernels at the trial
prior reverses the box gain **exactly** by averaging the two
choices before Bob's report. That reversal loses over .01025
nats per bank even with perfect use of every box.

## What a refinement costs

A fixed row has exactly the rank obtained by multiplying these
two-variable polynomials over groups, reducing exponents modulo
16384 and 8192.

```math
\prod_j\sum_{X_j\ {\mathrm{in}\ the\ box}} z^{V_j}w^{U_j}.
```

Sum coefficients on the allowed y residues and, on rare only,
exclude the second residue 4096. Here $`A_j`$ is formed from
$`X_j,E_j`$. Every other cell has positive weight. This counts
all positive Schmidt entries without substituting log rank
for entropy. Even on a huge support the estimate used **all**
the nonuniform weights. A group without marks on either small
side, and both survivors on the large sides, gives nine reference
box entries before restrictions.
At fixed losses the counts for either V or U are 2, 5, 2
at $`-1,0,1`$.

If either sum is read out in addition to the original records
with the same replies, fixing all other survivor coordinates
therefore leaves at most five of the nine choices. Even the
unsigned cyclic distance leaves at most seven. The conclusion
also holds for a finer joint record such as the whole vector
of individual products. In the reference $`B_s^m`$ the chance of
no such group is $`[1-(1-w)/4]^m<.76^m`$. Relative to it the
actual cell weights with that sign are at most
$`e^3(1-t)^{-m}/N`$, since $`b_s r_{sy}\le1`$. After summing three
signs the probability of the exception is below $`10^{-20}`$.
Indeed $`-\ln(1-t)\le1/1169`$ and $`\ln(1/.76)>\ln(5/4)`$. On
the other rows subtract at least $`\ln(9/7)>.25`$ from the log
box bound. Even this partial disclosure loses over .239 nats
against the global omission ceiling per bank. That comparison
alone gives no matching silent strategy on this tilted input.
This calculation fixes the response
kernels. It does not constrain arbitrary redesigned replies to
a different first measurement.

The orientation information $`I(X;S\mid A)`$ for Bob's one bit
is bounded by $`I(X;S)`$ and hence by the mean report divergence
above. The sum of divergences from fair orientations given all
pairs, report and earlier survivors is exactly $`I(X;S\mid A)`$
in every order. Alice's reply does not change the orientation
at that conditioning. A side prediction given the reports,
later pairs and earlier sides averages these probabilities
after labeling them by the cut. Thus its sum is no larger.
Using $`.0041/[2n(.5-m_0)^2]`$, the fraction of minority
probabilities below $`m_0=.16`$ is less than $`5\cdot10^{-9}`$
at the fine observation. At $`.38`$ the coarse fraction is
less than $`3.6\cdot10^{-8}`$. The remaining ambiguity is at
least $`n\ln 2-.0041`$ nats. The [empty affine comparison](syndromes.md#how-much-mismatch-is-allowed)
costs less than .000064 nats per flag. An isolated zero in
a likelihood violates a pointwise floor while these actual
probability bounds still exclude a leading win.

## Resources and error

This is an ideal protocol, far from a laboratory prescription.
The [finite bank proof](bank-cycle.md#replay-and-implications)
counts 56,000,002 classical bits before collecting counts
and concentration. The experiment needs no shared ebits,
quantum side channel or private copy of a hidden variable.
Bob may reveal his cut sides, already fixed on each loss
component. Alice then identifies and announces the opposite
endpoints. These are the losses. Conditional pure-state
concentration attains Y on repetitions. Conversely the
separable comparison obtained by dephasing in those Schmidt
bases has relative entropy Y. The [overlap test](counted.md#what-repetition-costs)
pays $`\sum_j p_j[f_j\ln K_j-h_2(f_j)]`$ on output ranks
$`K_j`$ and target overlaps $`f_j`$. Use rank one on abort.
Require vanishing mean infidelity and vanishing rate of
infidelity times log rank, automatic for uniformly linear
log ranks. Large nominal ranks on failed leaves are not gains.

For an explicit sufficient repetition count every positive
conditional Schmidt probability is at least $`2^{-20m}`$.
Indeed in $`B_s`$ a positive oriented cell has mass at least
$`w/(36\cdot144)>2^{-19}`$. The prior density and change
of pair law contribute at least $`e^{-3}(1+t)^{-m}/N`$,
the sign probability at least $`e^{-30}/2`$ by the two
conditional prices and Bob's positive probabilities at
least $`1/32`$. Normalizing a row can only increase a cell
probability. For $`10^{28}`$ collected independent banks
target the floor of
$`10^{28} n(\log_2(6)/2+2\cdot10^{-11})`$ Bell pairs.
Applying Hoeffding to the sum of the Schmidt surprises
in bits, each in $`[0,20m]`$, gives expected mass below
$`e^{-1000}`$ above the probability cutoff $`2^{-1-\text{target}}`$.
The slack per bank exceeds $`4\cdot10^{-12}n`$. Abort if more
than half the conditional mass must be removed, otherwise
project out that mass and abort on it. Failure at fixed
labels is at most twice the mass removed or flagged.
On success every normalized entry is at most two to the
negative target power, so [majorization](https://arxiv.org/abs/quant-ph/9811053)
gives exact conversion. A product fallback costs trace norm
at most $`4e^{-1000}`$ in addition to twice the supply failure
probability.

At fixed $`0< v< 1`$ use many parent blocks and back off each
needed count frequency by a positive $`\delta`$. The shortage
probability per category is at most $`e^{-2N_{\mathrm{parent}}\delta^2}`$.
Discard fewer than n surplus flags in forming the last complete
bank. Grow the number of fixed banks, remove the slack, then
take the survival limit. With the [original branch accounting](counted.md#two-normalizations)
the two rates are $`[2v(1-v)y+v^2\log_2(10)]/5`$ and
$`3v(1-v)^2[\log_2(3)/3+2y/3]/8`$. Vacuum earns zero, rank ten
counts on the direct two-survivor event, and only the one-count
branch is credited in the split. The direct coefficient lies
between .516992500154 and .516992503, the split coefficient
between .521240625186 and .521240627. The order of the limits
is essential. Repeating this **fixed** word length gives an
extensive gain. Taking a single one-bit report on an unbounded
bank has vanishing gain per position by the empty affine test.
