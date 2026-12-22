# Fixing both decisions costs a vanishing rate

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

In [the ordered experiment](counted.md), restricting
Bob's joint survivor report and Alice's joint separating reply
to **deterministic functions** preserves the best yield per
flag after taking the supremum over block lengths. This holds
for independent repetitions of *each particular prepared
block*, without any change to that block's distribution.
There is no free seed. Both final instruments are partitions
of the local basis. Alice's earlier preparation and the later
distillation remain as in the original experiment.

Together with [the rank result](density.md) and
[the stochastic construction](bank-bit.md) this rules out
restricting deterministic Bob to the complete output of
a linear map over five elements, even with arbitrary
correlations in the preparation and stochastic replies.
Both deterministic maps can beat the absolute omission
ceiling. [An explicit binary partition](threshold.md) is
a separate result. It gives just one yes-or-no answer from
Bob and permits a stochastic reply. The distinction concerns **announced partitions**. In particular a computer implementing a partition
may perform any intermediate arithmetic coherently.

## A finite statement

Use nats. With $`(A,X,E)`$ the pairs, survivors and losses and
$`(S,R)`$ the actual messages, write

```math
Y=H(X\mid E,S,R),\quad J=I(X;S),\quad K=I(A;R\mid S).
```

Assume the original block has n flags and finite report
alphabets. At every positive integer k, some fixed decisions
on $`k`$ independent blocks have total yield at least

```math
kY-d(kJ)-d(kK),\qquad
 d(t)=1+\ln 2+\ln(1+\ln 2+t).
```

The finite proof of this choice of d is [below](#a-finite-representation-bound).

The classical input is the strong functional representation
lemma. [Li and El Gamal, Theorem 1 and equation (2)](https://arxiv.org/pdf/1701.02827v4#page=2)
also suffice, using $`d(t)=\ln(1+t/\ln 2)+4\ln 2`$ instead.
[Li, Theorem 8](https://arxiv.org/pdf/2611.13397v1#page=7)
gives the stronger alternative
$`d(t)=\ln(4+t/\ln 2)+.24\ln 2`$. These are conversions from
bits. The elementary proof is sufficient for all the stated
examples. We make no claim to a new simulation bound.

### Why this applies to coherent measurements

On the classical probability law of the labels, abbreviate
the repeated source by $`Z=(\mathbf X,\mathbf E)`$, which
also specifies $`\mathbf A`$. Write $`F=(\mathbf S,\mathbf R)`$.
Represent Bob's product kernel by a deterministic function
of $`\mathbf X`$ and an independent random table U such that

```math
H(\mathbf S\mid U)\le kJ+d(kJ).
```

At each possible $`\mathbf s`$ do the same for Alice's channel
from $`\mathbf A`$ using its **conditional** input law there.
Choose this whole family of tables V independently of Z and U.
It then obeys

```math
H(\mathbf R\mid\mathbf S,V)\le kK+d(kK)
```

by concavity of d. At any unsupported input select only legal
separating replies. Null public words can have arbitrary legal
rules. With finite alphabets, replace a random seed by its
entire induced table. It has finite support and its value
contains all the seed information relevant to the output
distribution since the input is independent of that seed.

The marginal $`(Z,F)`$ is exactly the repeated law and
$`I(Z;F)=k(J+K)`$ by the order of the two actions. At fixed
tables F is a function of Z. Thus

```math
\begin{aligned}
 I(\mathbf X;U,V\mid\mathbf E,F)
 &\le I(Z;U,V\mid F)\\
 &=H(F\mid U,V)-I(Z;F)\\
 &\le d(kJ)+d(kK).
\end{aligned}
```

The first line keeps the loss in the conditioning and
uses the chain rule with $`\mathbf E`$ first. The equality
uses $`I(Z;U,V)=0`$. Conditioning on the tables now gives
an **average** of conditional entropies, one for each fixed
pair of deterministic strategies. Fix a pair attaining at
least that average.

The table simulation is a device for proving existence on
the probability law. Measuring fine labels and then forgetting
the tables could destroy the coherent yield. Instead directly
implement each fixed partition with one diagonal projector
per actual outcome. Compute and uncompute local work bits
without a record of which basis element contributed. At fixed
loss and report, the remaining amplitudes are the original
prepared amplitudes restricted to that row, normalized there.
The same public sides and loss recovery give exactly the
Schmidt entropy used above. We simulate no other property
of the random instrument.

The outputs can use the original word alphabets, needing
$`\lceil k\log_2|𝒮|\rceil`$ and
$`\lceil k\log_2|ℛ|\rceil`$ bits respectively as
fixed-length upper bounds. There is no public seed or initial
entanglement. A table may require enormous circuits. There
is no equality assertion at fixed n, prescribed output budget
or fixed survival probability for the optimum physical channel.

## Size of a separation

For [the binary construction](bank-bit.md), $`n=4\,000\,000`$,
$`J<.0041`$, $`K\le n\ln 10`$ and $`Y>n\ln6/2+.00006771`$.
The bound on K includes the extra sign. At each two-flag
group there are nine neutral cut tuples and at most 36
split tuples. Even counting two signs, there are at most
$`2\cdot45^{n/2}\le10^n`$ replies. The bound on J uses the
mean conditional divergence of the bit. The divergence
of its marginal contributes separately to the gain.

At $`k=10^6`$ the elementary bound retains a gain above
**26 nats** over omission in the entire bank. At $`k=10^8`$
it retains over 99 percent of that stated lower gain per flag.
The [record](../paper/record.md), Proposition 2, instead
uses the Li and El Gamal penalty. Its guarantee at a million
repetitions is over 22 nats on the same input.
[The small check](../checks/fixed_maps.py) includes the two literature
bounds and an example with correlated pairs, zeros in the
first kernel, unused replies and both stages coupled through
the report. It tests the actual loss-conditioned identity
and the penalty for revealing the tables.

The asymptotic comparison first fixes n, takes k large
enough for the desired rate, and then uses repeated banks
for concentration. All ranks are at most $`4^{nk}`$ on a
bank, so the [error argument](bank-bit.md#resources-and-error)
also permits a diagonal choice with vanishing rate slack.
The leading direct and split coefficients are increasing
affine functions of the yield per flag and therefore
preserve the regularized equality. Determinism leaves
the three-rail question open outside our exclusions.

## A finite representation bound

Here is a self-contained exponential race proof of the strong functional
representation bound needed here. For a finite input D and a finite
channel $`c(y|u)`$ write m for the output marginal and $`J=I(D;Y')`$,
where $`Y'`$ denotes this channel's output. Choose independent unit
exponentials $`W_y`$ independent of D. For input u choose the label
minimizing $`W_y/c(y|u)`$, omitting zero entries. Use fixed tie breaking.
The minimum T has unit exponential law and the winner has law $`c(\cdot|u)`$,
independently of T conditional on u. Indeed the joint density for t and
winner y is $`c(y|u)e^{-t}`$. Conditional on u, y and t, every other
$`W_z`$ has law $`tc(z|u)`$ plus a fresh unit exponential, by conditioning an
exponential to exceed its threshold.

Rank the supported output labels by increasing $`W_z/m(z)`$ using W alone.
For positive-probability inputs the winner is supported. Let L be its
one-based rank. Conditional on u, y and t the chance a rival z precedes it
is bounded by $`t c(y|u)m(z)/m(y)`$, since the exponential distribution
function at a positive argument is bounded by that argument. Summing,
then averaging over T, gives
$`𝔼[L|u,y]\le1+c(y|u)/m(y)`$. Consequently

```math
M=𝔼\ln L\le 𝔼\ln(1+c(Y'|D)/m(Y'))
 \le J+\ln 2.
```

For the second inequality split off the log likelihood ratio and apply
Jensen to the remaining term, using
$`𝔼[m(Y')/c(Y'|D)]\le1`$ on the joint support. Comparing the rank
law to weights proportional to $`j^{-1-1/M}`$ on the positive integers
gives $`H(L)\le M+1+\ln(1+M)`$ for $`M>0`$, since the normalizer is at most
$`1+M`$ by integration. At $`M=0`$ the rank is one. Hence
$`H(Y'|W)=H(L|W)\le J+d(J)`$. No random seed is needed in the final
protocol. One can also replace W in this inequality by its induced
finite table of input to output maps, since the input is independent
of W and the table determines the function. Every entry on every
input, including a marginal-null input, uses a supported channel choice
for that column.
