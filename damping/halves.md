# What the second measurement can recover

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

In the [paired experiment](pool.md), Bob has saved two successful
blocks. Each has one survivor from three occupied sites out of
eight. Can he learn something about the **pair**, let Alice
respond and then make a better second measurement? Here is a
complete local protocol. Its failure points to a sharper question.

1. Alice divides each block into two halves of four. She projects
   onto words meeting both halves on each axis, using all pairs
   of site permutations as outcomes with the normalization below.
   She announces the relabelings.
2. Bob asks only whether the two sites are in matching halves.
   Compute the exclusive OR (XOR) of the two half bits in a single
   auxiliary bit and read it. Zero means a match. Keep the original
   signals. Measuring each half bit first would lose coherence.
3. Alice chooses a partition for each block, uniformly among the
   allowed choices for her occupied sites. At zero she uses a
   **mixed** partition with one low triple, one high triple and
   a pair across halves, with exactly one of her sites in each
   part. At one she uses **pure** parts. Keep the half containing
   one occupied site whole, and split the other into two pairs
   separating the other two occupied sites. Order the pairs by
   their least sites. The choices are independent given her word
   and the first bit. She announces the partitions.
4. Bob returns to the signals. He projects onto the two part
   indices of the surviving sites and tells Alice those indices.

This experiment reaches about 2.446 ebits per pair. Even allowing
a much larger family of [decoders after the first bit](signs.md)
reveals a restriction on which effects could beat three rails.
The local [many-round comparison](ordered.md) permits other first
messages. Logs in this chapter are binary.

## Follow the nine histories

At survival $`0< v< 1`$ a block of eight gives $`q`$ survivors with
probability $`\binom3q v^q(1-v)^{3-q}`$. Indeed the Kraus amplitude
of any survivor set $`X\subseteq S`$ is
$`v^{q/2}(1-v)^{(3-q)/2}`$ times the input amplitude. The loss
label $`S\setminus X`$ is orthogonal to distinct such labels.
Conditioned on a pair of public one-survivor counts the state is

```math
\frac1{168}\sum_{S=(A,B)}\sum_{x\in A\times B}
       |S\rangle_A |x\rangle_B |S\setminus x\rangle_E .
```

Here $`A,B`$ inside $`S`$ are triples. The subscripts denote the
laboratories and the inaccessible environment. Set differences
are componentwise. There are $`56^2\cdot 9=28\,224`$ equal
histories. Keep all coherences with the same loss. Any two
labels specify the third, so diagonal filters give the classical
marginals of their squared amplitudes as the marginal spectra.

## What Bob knows at each point

There are 48 triples on each axis meeting both halves. Each
initial Alice permutation pair has projector scale
$`1/(48\cdot 3!\,5!)`$. This follows by counting the permutations
sending a given triple to each of the 48 possible triples, twice
independently. In announced coordinates every retained word is
uniform and $`X`$ is uniform on it. The marginal on all 64 cells
is uniform. Call the two halves low and high.

At Bob's first bit $`m`$, a word has $`h=5`$ hits when the two
majority halves have XOR $`m`$, and $`h=4`$ otherwise. The bit is
fair, but the posterior probability of a word is now
$`2h/(9\cdot48^2)`$. Its survivor pair is uniform on **just those
$`h`$ hits**. For instance the pair of triples $`014,014`$ with
$`m=0`$ admits $`(0,0)`$ with probability $`1/5`$ and $`(0,4)`$ with
probability zero. Each entry below gives the first bit for the
indicated sites. Read the row as the first survivor and the
column as the second.

| Sites | 0 | 1 | 4 |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 4 | 1 | 1 | 0 |

The five zeros form a square of four cells and one isolated cell.
The four ones form two pairs. Bob knows the bit. The full grid
belongs only to the calculation. In the classical distribution
of squared amplitudes, the first bit leaves

```math
I(S;X\mid m)=5-\frac{4\log 4+5\log 5}{9}
             =2.821151058\ldots
```

on either outcome. This exceeds the target $`16\log 3/9`$.
[This information](information.md) bounds what remains available
under arbitrary joint LOCC or PPT processing. Replacing each
$`\log(32/h)`$ by its integer interpolation $`L(32/h)`$ still gives
$`(12+3\log 6+2\log 7)/9>16\log3/9`$. A ratio of sizes alone
does not supply a local protocol.

Write $`J`$ for Alice's reply. A mixed partition uses two triples
and one pair across the halves. Given her three sites, she can
choose either of the two majority sites and any of the three
unused minority sites for the pair. Thus there are six choices
per axis, out of sixteen partitions. The pure rule gives two
choices out of six partitions on an axis. All outcomes are
implemented with positive diagonal square roots, communicating
only the actual indices. On unretained words default to one fixed
reply. Each projector on Bob's side belongs to a partition of
**every** cell. Thus every local rule is complete, including on the
$`56^2\cdot64-28\,224`$ impossible local pairs. All computations
can be made coherently controlled by the retained labels, with
temporary work uncomputed.

Given the bit and the reply, the posterior on words is proportional
to $`h`$ on transversals. For a surviving cell $`x`$ of the correct bit
the probability is proportional to the product of the four **unused**
part sizes. There is one choice per unused part. Bob then announces
the pair of parts containing $`x`$. Let $`d`$ count the cells in their
product with bit $`m`$. Conditional on all three messages, each
possible loss permits precisely these same $`d`$ cells with equal
amplitude. Alice's label now specifies $`x`$ locally, so she can
separate the unused positions into another register. The two labs
share a rank-$`d`$ maximally entangled state independent of that
register and the environment. Zero-hit outcomes never occur.
No seed, paid syndrome, feedback of a hidden index or observed
loss was used.

## Transcript and rate

| Response at a fixed bit | Conditional ranks and probabilities | Mean bits |
| --- | --- | ---: |
| Mixed on zero | $`9,3,2`$ with probabilities $`4/9,4/9,1/9`$ | $`(12\log3+1)/9`$ |
| Pure on either | $`4,8,16`$ with probabilities $`4/9,4/9,1/9`$ | $`8/3`$ |

For example, two mixed pairs together leave a coherent pair of
cells. A mixed pair together with a pure triple leaves just
one of the pair's two positions. In the pure rule both part indices
already specify the first bit. The first bit and reply remove
information even if Bob's last measurement costs none.

The [direct calculation](../checks/halves.py) counts the 1,792 nonempty
transcripts for the mixed reply on zero and 162 for the pure reply
on one per initial relabeling. It checks the alternative on zero
too. At each bit Alice's next information cost is
$`5-H(X\mid m,J)`$, averaged over replies at that bit. On mixed
zero that is about 0.050125 bits. Bob's next message costs another
0.546632. With pure parts the costs are about 0.154484 and zero.
These are losses of conditional mutual information from the
classical label calculation. Classical communication itself is free.
After Bob's second report that mutual information equals the actual
reverse yield, since every remaining word identifies the cell and
the loss is independent of it.

The mixed experiment gives $`Y=(25+12\log3)/18`$ bits per pair.
Using pure parts on both outcomes gives $`8/3`$. Both fall below
the independent balanced yield $`2\log(18)/3`$, itself short of
three rails. Raising to powers gives
$`2^{25}3^{12}< 2^{48}< 18^{12}< 3^{32}`$.

At every fixed survival, first take many independent blocks.
The count of pairs divided by the number of blocks converges to
$`3v(1-v)^2/2`$ by public pooling. There is at most one unused success.
Use independent balanced transversals for two survivors, contributing
$`2\log(18)/3`$ bits on those outcomes. For three keep the whole
state of rank 56. Discard vacuum. The [full comparison](pool.md)
is therefore

```math
R(v)=\frac{3v(1-v)^2Y/2+2v^2(1-v)\log18+v^3\log56}{8}.
```

Reserve slightly fewer than the typical numbers of each outcome,
fail to a product output on shortage and let the slack go to zero
after the block limit. The number of transcript classes is fixed.
Concentration and, where needed, [one-way hashing with the parties
interchanged](https://arxiv.org/pdf/quant-ph/0306078) give the
indicated achievable rates. Only then reduce $`v`$. The coefficients
$`3Y/16`$ are respectively about 0.458537, 0.500000 and 0.521241,
all below the three-rail coefficient 0.528321 (rounded). The
independent strategy wins the matched comparison at every interior
survival. None of these small codes improves the
[separate half-survival record](parity.md).

[Next, remove the choice of the first bit](ordered.md) ·
[Exact rates on this measured state](tight.md) ·
[Reproduce the experiment](../checks/README.md#feedback-and-decoding)
