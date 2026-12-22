# What partitioning can and cannot do

[Research home](../README.md) · [Amplitude damping](README.md) · [Damping rates and assisted operations](../contents.md#damping-rates-and-assisted-operations) · [Checks](../checks/README.md#damping-at-half-survival)

Use the qubit channel with **survival** $`v`$ and loss probability
$`1-v`$. All logarithms in the rate formulas are in bits. The channel
isometry sends $`|0\rangle`$ to $`|0,0\rangle`$ and $`|1\rangle`$ to
$`\sqrt v|1,0\rangle+\sqrt{1-v}|0,1\rangle`$, with Bob's output
first and the inaccessible environment second. There is no prior
shared entanglement.

## The state after a count

Alice entangles a retained label $`S`$ uniformly with the
weight-$`k`$ binary word on $`n`$ transmitted qubits. Bob announces
only his number $`q`$ of survivors. It has probability
$`\binom kq v^q(1-v)^{k-q}`$. The normalized joint vector including
the environment is

```math
 \frac{1}{\sqrt{\binom nk\binom kq}}
 \sum_{\substack{|S|=k,\ X\subseteq S\\ |X|=q}}
 |S\rangle_A|X\rangle_B|S\setminus X\rangle_E.
```

We call the state of the two labs $`T(n,k,q)`$. In this sector,
all histories have equal amplitude. They interfere when their
lost positions agree and no local or public record distinguishes
the alternatives. The environment can remember $`E=S\setminus X`$.
The parties do not learn it.

The three individual marginals are uniform within their weight
spaces. Thus for $`c=k-q`$ losses, hashing in either direction or
discard gives

```math
 V_{\rm end}(n,k,q)=
 \log_2\frac{\max\{\binom nk,\binom nq,\binom nc\}}{\binom nc}.
```

This is the best of these terminal choices. More general
distillation remains open. For $`c=0`$ it gives the full pure-state
yield $`\log_2\binom nk`$. For $`q=0`$ it gives zero.

## Choosing a split without measuring a position

For a size-$`d`$ group containing exactly $`i`$ of Alice's occupied
sites, use one diagonal operator per possible group $`D`$. On a
compatible word its amplitude is

```math
 \left[\binom ki\binom{n-k}{d-i}\right]^{-1/2}.
```

On incompatible words the amplitude vanishes. Each word has
exactly the indicated number of possible groups, so the operators
are complete on the occupied sector. Announce $`D`$. Bob counts
$`j`$ survivors inside it and announces the count. Conditional
on this result the two subgroups factor as separate sectors.
The possible choices of occupied sites in them factor, as do
the choices of survivors and the corresponding environment records.
A binary action therefore has value

```math
 \sum_j\frac{\binom ij\binom{k-i}{q-j}}{\binom kq}
 \left[V(d,i,j)+V(n-d,k-i,q-j)\right].
```

Take all feasible $`j`$. Exchanging the roles of the two parties
and complementing their bit strings replaces $`(n,k,q)`$ by
$`(n,n-q,n-k)`$. This is a relabeling of the same state with
the same lost set. Either orientation may be used at each node.
A finite tree of such choices can be repeated many times. Process
identical terminal sectors together and allow a vanishing slack
in their frequencies. The denominator always counts all physical
calls, including the zeros.

More generally Alice can select ordered disjoint groups of sizes
$`n_a`$ with fixed occupations $`k_a`$ summing to $`k`$. Each word has
$`k!(n-k)!/\prod_a[k_a!(n_a-k_a)!]`$ compatible ordered partitions.
Use their common inverse square-root amplitude and let Bob read
all group counts. For $`k`$ groups with one occupation apiece, each
live group gives the log of its size. The others factor between
Alice and the environment. Each group survives with probability
$`q/k`$. For $`q=1`$, making the sizes as equal as possible gives
$`L(n/k)`$ where $`L`$ linearly interpolates $`\log_2 j`$ between
positive integers.

## Three rails and six uses

One excitation on three sites produces a maximally entangled
qutrit pair on survival and a separable vacuum branch otherwise.
This is the [three-rail code of Abdelhadi et al.](https://arxiv.org/html/2410.22295v2#S2.SS2).
For two excitations on six sites, Bob can distinguish zero,
one and two survivors. With both surviving keep all
$`\binom62=15`$ dimensions. With one surviving, choose two groups
of three with one occupation each. Twelve of the twenty ordered
splits are compatible with each word. Bob announces the surviving
group, preserving its three possible positions. The rates per use are

```math
 \begin{gathered}
 R_3=\frac{v\log_2 3}{3}, \\
 R_6=\frac{v^2\log_2 15+2v(1-v)\log_2 3}{6}
     \\
 = R_3+\frac{v^2}{6}\log_2(5/3).
 \end{gathered}
```

At half survival these are 0.264160416787 and 0.294867316544.
Their leading coefficients at high loss are identical.
[Run the small examples](../checks/README.md).

For any $`n\ge3`$, replace $`3,3`$ by $`\lfloor n/2\rfloor,\lceil n/2\rceil`$
in the one-survivor branch. The conditional value
$`\frac12\log_2(\lfloor n/2\rfloor\lceil n/2\rceil)`$ strictly
exceeds the weight-two reverse hashing value
$`\log_2((n-1)/2)`$ in [§2.4](https://arxiv.org/html/2410.22295v2#S2.SS4).
At even $`n`$ it reaches the sector upper bound
$`\log_2(n/2)`$ in [Pirandola, Eq. (22)](https://arxiv.org/html/2611.29650v1).

## A finite rate certificate

The [cut table](../checks/cuts-252.txt.xz) starts from 97
occupations in 252 uses. With $`v=1/2`$ the initial weight of
$`q`$ survivors is $`\binom{97}q/2^{97}`$. Each listed action uses
the binary rule above. Unlisted states use the terminal choice.
A row gives $`n,k,q`$, an orientation sign, the left occupation $`i`$
and the number of unoccupied positions there. The last two entries
refer to the chosen orientation. The verifier checks every row
is reached. All children have smaller sizes.

[The verifier](../checks/certify.py) rounds down in units of
$`2^{-48}`$ bits. To bound a logarithm of a rational ratio at least
one, remove the leading power of two exactly. Truncate the
normalized mantissa to 160 fractional bits. Square and truncate,
halving when it reaches two and appending the corresponding
binary digit to the log. At each step the accumulated digits plus
the remaining scaled logarithm are a lower bound, by monotonicity.
Discarding the nonnegative remainder preserves the bound. Every
weighted child average is rounded down. This gives a numerator of
3428304169443958808377134244704878386586298092 over
$`252\cdot 2^{145}`$, hence more than 0.3050207852 ebits per use.
The code checks all 21,411 rules and visits 35,826 states. The
empty table fails the same target. The search that selected this
table used floating point. Its optimizer and pruning decisions
are unnecessary to reproduce or prove the rate of this particular
policy.

## Why bigger count cuts cannot improve the leading coefficient

The following upper bound covers any finite tree of the stated
fixed-occupation cuts, with any number of subgroups, exchanges,
adaptive decisions based on the counts and randomization. Add
the separate yields of the leaves, using either hash, loss-free
concentration or discard. It leaves open coherent operations
across counts and unrestricted joint distillation.

Write $`a=n-k`$, $`b=q`$ and $`c=k-q`$. The yield in bits is at most

```math
                b L\left(1+\frac{a}{c+1}\right).
```

The exchanged bound holds as well. For the first terminal hash,
$`\binom n a/\binom n c=\prod_{i=1}^b(a+i)/(c+i)`$.
If $`a\le c`$ the ratio is at most one. Otherwise every factor is
at most $`(a+1)/(c+1)\le1+\lfloor a/(c+1)\rfloor`$ by integrality.
For $`b\le a`$, the second ratio using $`\binom n b`$ is no larger
since $`a+b\le n`$. For $`b>a`$, exchanging the argument gives
$`aL(1+b/(c+1))`$, at most the stated value by concavity of $`L`$
and $`L(1)=0`$. Zero cases follow directly.

In the original orientation fix group counts $`a_i,b_i+c_i`$.
The $`b`$ survivors are uniform among the $`b+c`$ occupations.
For each group

```math
 \mathrm{𝔼}\frac{b_i}{c_i+1}\le\frac{b}{c+1}.
```

In the hypergeometric sum use
$`j\binom mj/(m-j+1)=\binom m{j-1}`$ for $`m=b_i+c_i`$.
The shifted numerator is at most $`\binom{b+c}{b-1}`$.
Multiply by $`a_i`$ and sum to get
$`\mathrm{𝔼}\sum_i a_i b_i/(c_i+1)\le ab/(c+1)`$.
In the exchanged orientation interchange $`a,b`$ throughout this
last calculation, giving the same inequality. The sum of the
$`b_i`$ is always $`b`$. Jensen's inequality weighted by $`b_i`$ now
bounds the sum of the child estimates by the parent's estimate.
Induct up the tree.

For $`k>0`$ binomial weighting gives
$`\mathrm{𝔼}[b/(c+1)]=v(1-v^k)/(1-v)`$ by the same shift.
Another weighted Jensen inequality, with $`x=k/n`$, bounds the
per-use rate at $`0<v<1`$ by

```math
 xv L\left(1+\frac{1-x}{x(1-v)}\right).
```

Optimizing over $`x`$ gives at most
$`\max_{j\ge1} v\log_2 j/[v+(1-v)j]`$. The ratio is
linear-fractional between consecutive integers. At high loss the
largest leading coefficient is $`\log_2(3)/3`$. This also follows
uniformly by using $`v+(1-v)j\ge(1-v)j`$ and maximizing
$`\log_2 j/j`$ over integers. The three-rail code attains it.
[Small integer checks](../checks/ceiling.py) cover both orientations,
the binomial shift and a deliberately wrong denominator.
