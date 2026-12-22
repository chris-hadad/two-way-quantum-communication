# How much of the input must change when a reply can wait?

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#short-bank)

**For one specified bit on two saved flags, the best late reply
gains between .014295801913 and .014295801914 nats over the best
early one.** Both optimizations can change the preparation.
Every optimal late preparation puts between .270309 and .270311
of its first-pair probability outside the crossing of 01 against 234.
For the second pair that fraction is below $`10^{-11}`$.
If both pairs have to cross the original cut, using that cut on
both axes already keeps all the entropy conditional on the bit
and the losses. Waiting alone could give no improvement.

This concerns the [ordered physical experiment](first-tests.md).
Label sites 0 to 4, put $`C=\{0,1\}`$, $`L=\{2,3,4\}`$.
At Bob's survivor word $`i,j`$ the probability of bit 1 is

```math
 b_1(i,j)=\mathbf1_{j\in L}(0,3/4,1,1,1)_i,\qquad b_0=1-b_1 .
```

Keep the bit compulsory in both timings, in the same announced
coordinates. For the early comparison Alice must choose her cuts
independently of the bit given her pair word. The [calculation](optimizing-input.md)
bounds both optima globally, including the change in input.
It allows ties and inputs outside the support of the numerical fit.

| Quantity | Lower, nats per two | Upper |
| --- | ---: | ---: |
| Best compulsory early | 1.69737434758452 | 1.69737434758453 |
| Best late | 1.71167014949791 | 1.71167014949796 |
| Optimized silence | 1.79175946922805 | 1.79175946922806 |

The timing gain still leaves the result below silence. Choose uniform crossings of
a fixed balanced cut independently on each axis. Even at the
late optimum the conversion yields less than 1.235 ebits per
saved flag. Direct and split survival slopes are below .494
and .507 respectively, both short of $`\log_2(3)/3`$.
The rank-ten term in the direct rate at fixed survival is separate.

## Explicit lower protocols

At the second position take an independent uniform crossing edge
of C and always reply with C. Complete an unused noncrossing edge
by isolating its smaller name. At the first position write $`a`$
for the pair there. Use the following group probabilities in
billionths and sample uniformly within each group in the
preparation law. The displayed sampling rules describe squared
entries summed before taking a single positive root per outcome.

| First pair type | 01 | $`0L`$ | $`1L`$ | $`LL`$ |
| --- | ---: | ---: | ---: | ---: |
| Early | 0 | 468218116 | 531781884 | 0 |
| Late | 28346353 | 349752567 | 379937431 | 241963649 |

For early reply C on every crossing pair, and use the same
singleton completion on both answers elsewhere. For late with
bit 1, if $`0\in a`$, isolate 0. Otherwise choose uniformly
among the four two-name sides excluding 0 and separating a.

For late with bit 0 use the following distribution, naming the
cut by its smaller side. In each case choose uniformly among
options receiving a combined probability.

* For 01 choose $`0k`$ with k in L.
* For $`0j`$, j in L, assign .349225005 to C, .079917996
  to $`0k`$ and the rest to $`jk`$, with $`k\in L\setminus\{j\}`$.
* For $`1j`$, j in L, give .364238158 to C, .040363751 to
  $`0j`$ and the rest to $`jk`$ for $`k\in L\setminus\{j\}`$.
* For $`ij`$ inside L, with remaining name k, assign .119965491
  to $`0i,0j`$ and the rest to $`ik,jk`$.

These are normalized even on unreachable inputs. In each setting
Alice's public permutation filter prepares a **single** law $`\pi`$
on the 100 words A. Its squared entries are
$`100\pi(g^{-1}A)/120^2`$, summing to one since 12 permutations
send any edge to any specified edge on each axis. The four
orientations $`x,e`$ per A are fair before the messages. With
Alice's reply kernel q the history weight is
$`\pi(A)b_s(x)q_s(r\mid A)/4`$. At the early timing q is the
same for every s. Bob's side disclosure and Alice's recovery of
the opposite sites yield the true conditional Schmidt
probabilities at $`e,s,r`$. The two lower evaluations use
162 and 1,014 positive histories respectively on 31 and 203
such rows. The [concentration and weighted rank account](first-tests.md#which-measurement-is-being-tested)
applies, with up to 14, 1, 8, 2 and 5 bits for permutation,
first report, cuts, sides and opposite names per bank. There is
no additional disclosure of how the probabilities were chosen.

[Check both optima and every maximizing input](optimizing-input.md) ·
[Run the calculations](../checks/README.md#short-bank) ·
[The bound for any placement of the middle value](ternary.md)
