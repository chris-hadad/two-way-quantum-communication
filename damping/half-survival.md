# Half survival and the cost of learning a count

[Amplitude damping](README.md) · [The 252-site code](parity.md) · [180-site check](../checks/README.md#the-180-site-comparison) · [252-use check](../checks/README.md#damping-at-half-survival) · [Other work](../REFERENCES.md#recent-half-survival-results)

Which positions can the labs afford to distinguish? If the receiver announces exactly how many excitations survived in a region, the announcement can destroy some of the entanglement. Sometimes it suffices to learn **on which side a loss occurred**. Several recent protocols exploit this difference.

## Compare like with like

The rates here are for ordinary two-way quantum communication at survival probability one half, without an extra input restriction. All rates are in qubits per physical use on repetition. The strict lower bounds use downward rounding. The approximate 480-site rate is quoted at the precision in the preprint. The [upper comparison](complementary.md) is about 0.321928. None of the protocols settles capacity.

| Block | Rate and evidence |
| --- | --- |
| 132 sites | Zhang and Cui give **over 0.3049031682** using a [specified policy](https://github.com/DelicateNorman/pc-90327/blob/74797320bf36d8e339a2a60f4683a76db141e62b/submission/proof.md) with exact counts. |
| 180 sites | We reproduce Pirandola's example below. Exact counts give **over 0.3047746573**. One coherent option gives **over 0.3055605727**. |
| 252 sites | This repository's [integer certificate](parity.md#checking-the-number) gives **over 0.3063014185**. The [older code](partitions.md#a-finite-rate-certificate) gives over 0.3050207852. |
| 480 sites | [Pirandola v3, Appendix J.5, equation (220)](https://arxiv.org/html/2611.29650v3#A10.SS5) reports **about 0.307** with 184 excitations. This is higher than our 252-site figure. We have not verified the selected policy. |

The papers choose different block sizes, excitation counts and allowed actions. To measure the gain from preserving coherence, hold the other rules fixed. For the 480-site comparison, Pirandola keeps each path up to its first coherent decision and reoptimizes from there with exact counts, hashing and discard. The reported difference is about 0.0018 per use. It compares those two protocols. We have not reproduced that replacement calculation.

## Ten sites inside a longer block

Here is our reconstruction of [Pirandola's equation (218)](https://arxiv.org/html/2611.29650v3#A10.SS5). Use four occupied sites among ten, with exactly one loss. Alice holds the occupied set, Bob holds the remaining three sites, and the environment records the loss. There are 840 equally weighted triples in the purification.

Alice picks five sites U, leaving the number j of occupied sites in U coherent. For j equal to 0, 2 or 4 give the alternatives weights 1, 40 and 1 divided by 42. At a fixed occupied set the filter for U has a single positive diagonal entry

```math
 \sqrt{\frac{\alpha_j}{\binom{4}{j}\binom{6}{5-j}}}
```

with $`\alpha_j`$ the corresponding weight, zero for other counts. Summing the squared entries over U gives one. Bob's parity in U identifies the side with the loss. He announces just that side.

Conditional on either side, its original occupancy w is two with probability 20/21 and four with probability 1/21. Within those five sites Alice now selects a two-site subset H with exactly $`w/2`$ occupied sites. Use the same filter rule, coherently controlled by w. There are six eligible subsets for each occupied string at either w. Bob can compute w reversibly as one plus his surviving count on the damaged side. He can therefore announce whether the loss is in H without revealing w. Counting survivors in H alone would be ambiguous. The loss is in H with probability one half for both w values.

Each public transcript has probability $`1/(252\cdot10\cdot4)`$. Either pair of the three original labels determines the third, so the marginal states are diagonal. At w two, Alice has $`10\cdot2\cdot3=60`$ possibilities. At w four she has $`1\cdot1\cdot3=3`$. Together the 63 labels have equal weight. The loss is uniform on two or three sites, with the same distribution for either w at fixed transcript. For each loss the alternatives on the two labs still interfere.

[Hashing](https://arxiv.org/abs/quant-ph/0306078) toward Alice using the whole state at each public transcript gives, on average,

```math
 \log_2 63-\tfrac12(\log_2 2+\log_2 3)=\log_2(21\sqrt{3/2}).
```

Fixing j at two gives only $`\log_2(60/\sqrt6)`$. The improvement of $`\log_2(21/20)`$ is **per such conditional block**. The related [twelve-site construction](README.md#an-example-with-twelve-sites) uses different counts.

## Reproducing the 180-site comparison

Use Pirandola's notation $`(d,e,c)`$ for the numbers of empty, surviving and lost sites, after complementing Alice's label. Let $`n=d+e+c`$. We independently maximize two finite menus. Both allow discard, [the better hashing direction](https://arxiv.org/html/2611.29650v3#A10.SS3) and recursive exact-count splits. The second also allows the ten-site yield at $`(6,3,1)`$ and $`(3,6,1)`$. At zero losses the state is pure. When either party has zero labels in the partition, discard suffices.

For hashing use the positive part of

```math
 \log_2 \frac{\max\{\binom nd,\binom ne\}}{\binom nc}.
```

For a split take either order $`(a,b)=(d,e)`$ or $`(e,d)`$. The first party chooses a proper nonempty subset by the [exact-count filter](partitions.md#choosing-a-split-without-measuring-a-position), including j of its own labels and v of the other $`t=b+c`$ sites. The second reports its count y in that subset. Conditional on y, the two children are uniform partition states of sizes $`(j,y,v-y)`$ and $`(a-j,b-y,c-v+y)`$. The coefficient depends only on the counts, so their amplitudes factor. Each child can choose its own next speaker.

Write $`V`$ for the best menu yield at a triple. The expected yield $`G_{b,c}(v,j)`$ of the selected child has boundary $`G_{b,c}(t,j)=V(j,b,c)`$. For $`v < t`$ omit one uniformly random site among the t before choosing v. This gives

```math
 G_{b,c}(v,j)=\frac{bG_{b-1,c}(v,j)+cG_{b,c-1}(v,j)}{t}.
```

Omit zero-weight terms. Add $`G_{b,c}(t-v,a-j)`$ for the other child by linearity, even though their counts are correlated. The [calculation](../checks/feedback/counts.py) uses both orders, including any case where one strictly wins. Exchanging children allows half the splits to be skipped. The full child remains zero until the current optimum is set, so the two improper endpoints only offer discard.

With 72 initial excitations, the per-use rate is

```math
 \frac{\sum_{k=0}^{72}\binom{72}{k}V(108,k,72-k)}
 {180\cdot 2^{72}} .
```

Repeat independent blocks and group by public transcript. For each of the finitely many positive frequencies take slightly fewer than the expected number of copies. Discard any surplus and return a product state on shortage. Its probability vanishes. Hash the hidden alternatives jointly at a rate below the mean. This gives vanishing unconditional infidelity and uses average input population 2/5.

## Rounding and checks

The program uses integer units of $`2^{-48}`$ bits. It finds the floor of each scaled base-two logarithm of an integer by repeated squaring, enclosing both endpoints and checking every extracted bit. For the difference of logs subtract one extra unit when losses are present. A terminal loses at most two units. At each split, downward rounding in the two child means costs at most $`(t-v)+v=t`$ additional units. A tree has at most n leaves and $`n-1`$ internal splits, and maximizing preserves a uniform one-sided error. The cost per use is at most $`181/2^{48}`$. The array sums fit signed 64-bit integers because $`180^2 2^{48}<2^{63}`$. The outer sum uses arbitrary-precision integers.

| Menu | Enclosing interval in bits per use |
| --- | --- |
| Exact counts | [0.304774657353, 0.304774657355] |
| With the ten-site option | [0.305560572793, 0.305560572795] |
| Difference | [0.000785915439, 0.000785915441] |

Run [the separate NumPy check](../checks/README.md#the-180-site-comparison) to reconstruct both menus, including all 73 survivor counts and 910 small comparisons against a direct sum with rational hypergeometric probabilities. The rounded values reproduce the stated example. The policies were chosen independently. These checks imply no first-order improvement at high loss.
