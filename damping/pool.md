# What two rare successes can give us

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

At high loss, most eight-site probes give no entanglement at
all. Bob can save the successful blocks and process them in
pairs. The challenge is to keep enough uncertainty from the
environment after the labs tell one another what they saw.

The [original Kraus expansion](sector.md#the-original-histories-and-the-upper-test)
gives probability $`p_q=\binom{k}{q}v^q(1-v)^{k-q}`$ per block.
Call a block with one survivor a success. Given one survivor
in each member of a pool, the uniform histories
are $`(S,x,S\setminus x)`$ with one cell of the occupied Cartesian
grid at Bob. An occupied grid is the Cartesian product of the two sets of
occupied sites. Its cells label the possible pairs of survivors.
The environment keeps all losses. Histories with equal losses
remain coherent at this step. All logarithms
in this note use base two.

## Threshold and matched strategy

Let $`Y`$ be the attainable yield per pool of $`t`$ one-survivor blocks.
For the matched comparison, use independent balanced partitions
on every other count strictly
between vacuum and full survival. At vacuum the state is separable.
At $`q=k`$ it has Schmidt rank $`\binom nk`$ with a flat spectrum.
The [partition measurement](partitions.md#choosing-a-split-without-measuring-a-position)
chooses all ordered parts of balanced sizes $`d_i`$ and projects
onto transversals with a common squared scale
$`\prod_i(d_i-1)!/[k!(n-k)!]`$. Each original $`S`$ occurs equally
often. Bob reports only which parts have a survivor. The surviving
positions are uniform and coherent in their parts. Lost positions
remain entangled with the environment and can be discarded.
A transversal contains exactly one occupation in each part.
The average at count $`q`$ under this rule is $`qL(n/k)`$, where $`L`$
linearly interpolates $`\log_2`$ at positive integers.

For $`k=2,3`$ the full matched rates on our test inputs are

```math
 \begin{aligned}
 R_{5,2}(v)&=[2v(1-v)Y/t+v^2\log_2 10]/5,\\
 R_{8,3}(v)&=[3v(1-v)^2Y/t+2v^2(1-v)\log_2 18
                           +v^3\log_2 56]/8 .
 \end{aligned}
```

The independent comparator takes $`Y=tL(n/k)`$. These are achieved
rates with the indicated lower yields, or upper comparisons on
substituting upper bounds for $`Y`$. For fixed $`0< v< 1`$ and fixed
$`t`$, among $`B`$ blocks pair or group the successes by public order.
The number of pools is $`\lfloor N_1/t\rfloor`$ with
$`N_1\sim\mathrm{Bin}(B,p_1)`$. At most $`t-1`$ successes are unused.
For a reliable fixed rate reserve slightly fewer than the typical
numbers of each count, and similarly for each positive-probability
transcript. On shortage output a product state. The probability
of shortage tends to zero. Distill on repeated transcripts with
[reverse hashing](https://arxiv.org/pdf/quant-ph/0306078),
interchanging the parties in Theorem 10. A fixed finite set of
errors is controlled by the sum of the errors. Take $`B`$ large
before reducing the slack, then take $`v`$ small. Pairing before
counting would pay for two simultaneous rare events. The sequential
pooling here has a linear term $`kY/(nt)`$, so the strict threshold
is $`t(n/k)\log_2(3)/3`$.

| $`(n,k,t)`$ | Histories | Independent | Strictly exceed | Joint size calculation | Difference from target |
| --- | ---: | ---: | ---: | ---: | ---: |
| $`(8,3,2)`$ | 28,224 | 2.779950001 | 2.817711112 | 2.828759931 | 0.011048818 |
| $`(5,2,2)`$ | 400 | 2.584962501 | 2.641604168 | 2.640560606 | −0.001043562 |
| $`(5,2,3)`$ | 8,000 | 3.877443751 | 3.962406252 | 3.965083973 | 0.002677722 |

The last three columns show rounded values. The size calculation is $`L((n/k)^t)`$. It asks what two adjacent
integer ranks would give with that mean. It is only a sizing
comparison here. The next construction verifies a way to realize
the first row under a stronger operational rule.

## What can go wrong with a complete list?

In the first row, more than $`16\log_2(3)/9`$ bits would change
the leading comparison. A tempting construction really does
give $`L(64/9)`$, if all [separable operations](sector.md) are
free. The [one-message restriction](soft.md) identifies one
difficulty with realizing it in separated laboratories.
The [many-round comparison](unequal.md) excludes a leading
gain even with unequal diagonal receiver effects in the
specified procedure.

Fix two lost sites on each axis. Regard a survivor word as an
edge of a bipartite graph on the remaining sites. Use Alice's
projector onto the occupied tuples formed by adding each edge
to the fixed losses, and Bob's projector onto the edges. Within
each product projector only matching edges can be physical.
They all have the same loss. For $`m`$ edges that gives a maximally
entangled state of rank $`m`$. Apply the permutation normalization
in [the sector construction](sector.md#a-separable-protocol-with-less-than-one-ebit-of-loss)
with $`Z=28224`$, averaging the two axis orders equally and using
the following total probabilities on physical histories.

| Probability | Graph | Edges | Sum of squared degrees on both axes |
| --- | --- | ---: | ---: |
| $`5/9`$ | Three by three with two edges in the same row removed | 7 | 36 |
| $`3/9`$ | Two by four with one edge removed | 7 | 38 |
| $`1/9`$ | All of two by four | 8 | 48 |

On the two projectors' full Cartesian product, count pairs
matching on a given axis, allowing either status on the other.
Divide by the number $`m`$ of physical pairs. For the two axes
these ratios are the sums of squared degrees on each side
divided by $`m`$. Averaging the table including the swap gives
$`8/3`$ on each. The mean full ratio is the mean size $`64/9`$.
The physical ratio is one. Subtracting gives the required count
on each of the four incidence patterns. The permutations make
each diagonal entry in each pattern equal. The effects sum to
the identity on all 200,704 pairs of local labels, as checked
in [the sector script](../checks/sectors.py).

The average is $`(8\log_2 7+3)/9`$ bits. This passes the threshold
since $`7^8\cdot 8>3^{16}`$. It gives no instruction for deciding
locally which of the paired projections to attempt. The
[small Bell-pair example](finite.md) shows why this issue matters.

For the five-site row with three successes, see the
[15- and 16-word construction](triple.md#the-complete-list),
the [local upper bound](triple.md) and the [actual cost
of a guess](guesses.md). They all use the same eight
hit choices per occupied input.

## Hiding a choice of two partitions

Label sites 0 through 7. Use the parts $`012,345,67`$ and a
second choice swapping 2 and 6. On the two blocks simultaneously
use the original parts ($`z=0`$) or the switched parts ($`z=1`$).
Let $`f_z(S)`$ indicate that both occupied sets are transversals
for choice $`z`$. On Alice's joint basis take the amplitude
$`\sqrt{f_0(S)+f_1(S)}`$. The two terms are added as probabilities
**before** taking the amplitude, including on overlaps. Alice
does not retain or discard a private measurement of $`z`$.
Use every independent relabeling of the eight sites in each
block, announce the pair of permutations, and divide each
amplitude by

```math
              \sqrt{2\cdot18^2(3!\,5!)^2}.
```

There are $`18^2`$ pairs for each choice. Each ordered pair of
triples is sent to each other by $`(3!5!)^2`$ permutations, proving
completeness. Relabel the rest accordingly. The baseline uses
$`f_0`$ alone and omits the factor two in the squared normalization.

For a cell $`x`$ write $`c_z(x)`$ for its ordered pair of group
numbers under choice $`z`$. Use the following responses.

* **Fixed** reports $`c_0`$. **Parity** replaces $`(0,0),(2,2)`$
  by one outcome and $`(0,2),(2,0)`$ by another.
* **Soft** uses squared multipliers
  $`[\mathbf 1_{c=c_0(x)}+\mathbf 1_{c=c_1(x)}]/2`$,
  with the positive square root on each cell. The common outcome
  does not label which summand was used. Implement a local isometry
  appending a superposition of the outcomes controlled on $`x`$,
  measure only the appended outcome and retain $`x`$.
* **Reply** starts from soft. Alice now reports $`z`$ by squared
  multipliers $`f_z(S)/(f_0(S)+f_1(S))`$. On a zero denominator
  she can always report zero. **Restore** also has Bob read
  $`c_z(x)`$ after that announcement. It cannot undo the first
  soft message. All other zero-support local decisions can be
  completed deterministically.

The probabilities of the local outcomes sum to one for every $`S`$ and every $`x`$, even on
inconsistent pairs. Local label computations are reversible with
the surviving local index as control. Uncompute all workspace
before discarding it. The loss record is inaccessible. There is no quantum message,
paid syndrome or initial shared entanglement.

At a full transcript the squared history weights are the product
of the indicated multipliers times the initial history probability.
Normalize them by their sum. Any two labels determine the third.
Consequently the credited signed rate is $`H(S)-H(E)`$ at these
posterior weights, with negative values replaced by zero. The
[checker](../checks/pool.py) uses the common integer denominator
$`2\cdot9\sum_S(f_0(S)+f_1(S))`$ after averaging over equivalent
Alice relabelings. For reply the denominator in the conditional
law cancels. Repeated numerators are counted with their full
multiplicity. The check also verifies the off-support response sums
and a four-site adverse case. With two occupied sites and one
survivor, Bob tests a triple. Alice keeps only one occupation
inside that triple after a hit. Only three of twelve histories
give a maximally entangled qutrit, for a mean of $`\log_2(3)/4`$.
The six hits with both occupations inside have zero reverse
information. On a miss the survivor is fixed.

| Response | Local transcripts per relabeling | Mass at zero credit | $`Y`$ | Leading coefficient | Full rate at one half |
| --- | ---: | ---: | ---: | ---: | ---: |
| Independent | 9 | 0 | 2.779950001 | 0.521240625 | 0.286205155 |
| Fixed | 9 | 0 | 1.933389556 | 0.362510542 | 0.266363895 |
| Parity | 7 | 0 | 1.962146436 | 0.367902457 | 0.267037884 |
| Soft | 9 | 0 | 2.007408012 | 0.376389002 | 0.268098702 |
| Reply | 18 | 0 | 1.692256307 | 0.317298058 | 0.260712334 |
| Restore | 50 | $`55/648`$ | 2.304661653 | 0.432124060 | 0.275065584 |

Even before Bob acts, the [information bound](information.md)
limits this particular switched pair to 2.795999481 bits under
arbitrary further distillation. With only two possible short
parts in each block the same method rules out a leading win
for every pool size. The [palette](palette.md) and
[continuation](continuation.md) bounds allow arbitrary initial
grid priors.

Run `python3 -BS checks/pool.py` to reproduce the table and signs. For the
log bounds, range-reduce by powers of two and expand
$`2\mathop{\mathrm{atanh}}\nolimits(z)`$ through degree 49 for $`0\le z\le1/3`$.
Bound the remaining terms by $`2z^{51}/[51(1-z^2)]`$, use rational
endpoints and round out. Floats only format the output.
