# Pair correlations invisible to the survivors

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

Choose a cycle through all five sites at each position.
For every pair record a bit saying whether it is an edge
of that cycle. Let B be the resulting word, and $`B'`$ the
same word for the [resampled pairs](resampling.md). The
cycles can vary by position and public preparation. Fix
them before the orientations and the two messages.

Here are two ways to test the prior. The first uses the
entropy of the **entire** bit word. The second uses specific
parity constraints, and can work even when that entropy is
high. Both work on arbitrary preparations, including highly
correlated ones, and arbitrary joint reports in the stated
order. Both also apply to the broader product-list score
defined in the resampling argument.

## More than half a bit is necessary

Use nats until converting the rate. Write Z for the following
three-valued word. At each original edge, record whether W
hits the edge, is its midpoint in cyclic coordinates modulo
five, or is another letter. Under the reference with W
uniform and independent of A, this gives independent letters
with law $`v=(2/5,1/5,2/5)`$. Let D be the bitwise difference
of B and $`B'`$, using addition modulo two.

| Z at one position | No change | Change |
| --- | ---: | ---: |
| Hit | m | 0 |
| Midpoint | 0 | f |
| Other | $`1-m-2f`$ | f |

This is the actual joint law at that position, for some
m and f. A hit forces $`W_i=X_i`$ because the new letter is
different from the loss. On three distinct letters, one is
the midpoint of the other two. The color changes precisely
when that midpoint is W or X. Those cases exchange when
the two draws are swapped. They have equal probability
even in a correlated bank.

For $`0\le t\le1`$ we have

```math
\Delta+tH(B)\ge
 \sum_i \big[D(P_{Z_i}\Vert v)+t I(Z_i;D_i)\big].
```

Here the D with distribution arguments denotes divergence.
Indeed $`\Delta`$ pays at least the divergence of A, Z
from the true A law times the product reference on Z.
Also $`H(B)=H(B')\ge I(Z;D\mid A)`$, since A and D determine
$`B'`$ and A and $`B'`$ determine D. Adding the two charges
leaves the negative entropies
$`-(1-t)H(Z\mid A)-tH(Z\mid A,D)`$ beside the cross entropy.
Apply conditional subadditivity and remove conditioning
except for the current difference bit. No repeated charge
for conditioning on all other letters is needed.

Here is a short certificate on this four-cell table.
Let P be a trial table positive on the four possible cells.
Write q and z for its Z and D marginals. For cell $`j,d`$ use
the price

```math
L_{jd}=(1-t)\ln(q_j/v_j)
        +t\ln(P_{jd}/(v_j z_d)).
```

The actual expectation of L is a lower bound on the
corresponding summand, by nonnegative marginal and
conditional divergences. Use $`t=1/13`$ and the trial values

```math
\begin{aligned}
m&=0.39748760515,\\
f&=0.18643100482.
\end{aligned}
```

The expectation is at least the minimum of the hit price,
the other unchanged price, and the mean of the two changed
prices. The [exact log bounds](../checks/prices.py) give

```math
\begin{aligned}
&Y/n \ge 5\ln(3)/6\\
&\quad\Longrightarrow\quad H(B)/(n\ln2)>0.54033 .
\end{aligned}
```

In particular at 0.54 bits or less the yield is below
1.320779 bits per flag. The entropy here can be conditioned
on the actual initial public outcome when averaging over
preparations. There is no readout of B in the argument.

## A full-support stress test

Take even n large. Choose a fixed binary linear code of
dimension $`n/2`$ with no nonzero dual word of weight at
most $`n/12`$. Draw a uniform codeword and independently flip
each bit with probability 1/1000, giving B. Given B choose
each occupied edge uniformly within its prescribed color,
independently over positions. Only the resulting **marginal
law on pairs** is prepared. There is no physical codeword
record. The complete permutation filter works on this law.

Such codes exist. For a uniform subspace of the prescribed
dimension, each nonzero vector belongs to its dual with
probability less than $`2^{-n/2}`$. A union bound over the
vectors of weight at most $`n/12`$ tends to zero since their
number is at most $`2^{n h_2(1/12)}`$ with $`h_2(1/12)< 1/2`$.
The count follows by summing the corresponding binomial
probabilities at success probability $`1/12`$. The lack of
a short dual word means every projection on that many
coordinates is onto, by taking a nonzero linear functional
annihilating a proper image.

Thus every pair word has positive mass, and every subset
of at most $`n/12`$ pairs is exactly uniform and independent.
The entire X word is uniform since both colors have degree
two at every site. The same holds for E. Yet

```math
\begin{aligned}
\tfrac12 n\le H(B)/\ln2\\
{}\le n\big[\tfrac12+h_2(1/1000)\big]\\
{}< 0.512n .
\end{aligned}
```

The lower bound follows by conditioning on the flip pattern.
Even $`H(X\mid E)=n\ln2+H(B)`$ leaves at least 1.5 bits per
flag. The cycle test nevertheless puts the rate below
**1.3186**. It detects an obstruction that can be absent
from every small marginal and every test for support holes.
This is a sequence of finite preparation laws, with no
efficient large-code construction assumed.

## Fixed and imperfect parities

On a group of k positions suppose B obeys one prescribed
parity. At fixed A try a uniform W. On a hit only the
original color is possible for the new edge. A midpoint
forces a flip. On either remaining letter, choosing the
retained endpoint permits either color, in the absence of
other constraints. The probability that all k changes
are forced and an odd number are flips is

```math
p_k=\frac{3^k-1}{2\cdot5^k}.
```

Indeed the even-minus-odd signed count is $`(2-1)^k`$
and the total forced count is $`(2+1)^k`$. Such a word
is impossible for the actual second draw. It costs at
least $`-\ln(1-p_k)`$ in the conditional divergence from
the uniform law.

More generally suppose the parity is wrong with probability
$`\epsilon`$. Even on the original words with correct parity,
a forced flip would imply a wrong resampled parity. That
has total probability $`\epsilon`$. On the initially correct
words the conditional event probability is therefore at most
$`\epsilon/(1-\epsilon)`$. The reference probability stays
$`p_k`$ at **every** original word. Whenever this ratio is below
$`p_k`$, the divergence pays at least

```math
(1-\epsilon)\,
 D_{\mathrm{Ber}}\big(\epsilon/(1-\epsilon)\Vert p_k\big)
```

by testing the event under that conditioning. Use zero
otherwise. No distribution on the wrong parity class has
been prescribed.

These charges add over disjoint groups. More generally
give them nonnegative weights totaling at most one on
each position. Expand $`D(P_{W\mid A}\Vert U)`$ in a fixed
coordinate order, averaging over A. The divergence on a
subset uses only earlier positions in that subset, so each
term is at most its full-prefix counterpart. This proves
the weighted sum rule even when checks overlap. Never count
the same check twice with weight one.

| Constraint covering the bank | Yield below, bits per flag |
| --- | ---: |
| One parity on each triple | 1.269119 |
| Each triple correct with probability at least 0.95 | 1.3142 |
| One parity on each five positions | 1.310534 |
| One parity on each eight positions | 1.320408 |

For example, allow all triples in one very long string to
obey or violate their checks together. No independence
between the triples is needed here. One may mix a weight
0.95 on the uniform correct-parity triple law with weight
0.05 on the opposite law, even independently at each triple
to give full support. At length three the exact support
comparison alone would miss this perturbed law.

The hard-parity charge per position decreases with k.
Its comparison with the physical threshold reverses at
**nine**, as verified by [the integer checks](../checks/prices.py).
This limits this calculation. It supplies no protocol at nine.
The [uniform-pair estimate](fresh.md) can apply again
to very long parities with a sufficiently small dependence
cost. The entropy and parity tests use the same divergence.
Use the stronger bound, without adding them.
