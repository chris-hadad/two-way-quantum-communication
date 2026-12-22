# How much of the rate can a complete diagonal list keep?

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

After the [balanced XOR measurement](halves.md) the best
asymptotic mean positive reverse hashing yield per pair under
complete diagonal product Kraus lists is **exactly**

```math
\frac{4\log_2 8+4\log_2(28/5)+\log_2(112/15)}{9}
                  =2.76024129279\ldots .
 \quad\text{(1)}
```

Here Alice used the full uniform set of triples meeting both
halves on each axis. This is a claim about many pairs and the
specified procedure. Every list is a separable operation (SEP).
There is no proof that the two labs can order its factors by
local decisions. We make no optimality claim under unrestricted
SEP. The [upper bound](comparison.md) allows even a general first
Alice filter, arbitrary Alice operations, and a Bob condition only
on the final credited refinements. It permits correlations between
pairs and clipping after the joint operation. The lower bound
below uses only diagonal product projections, with a pure
maximally entangled state of known rank available on every
physical outcome. Its mean log rank approaches (1).

## Public flags and hidden losses

Each bit value is equivalent by local relabeling. Write $`S=(A,B)`$
for two triples and $`x`$ for a compatible survivor cell. Given
the bit, the four- or five-hit class is determined both by $`S`$
and by the loss label $`e=S\setminus x`$. Four hits means exactly
one doubleton in $`e`$ meets both halves of its axis. Otherwise
there are five hits. Consequently the state of the two labs is
already a mixture over the classes and Alice can report the class
without loss. The probabilities are $`4/9`$ and $`5/9`$. Each class
has 1,152 occupied grids. On four hits Alice may tell Bob the
majority halves. These are determined by the loss and the bit
here. She chooses separating pairs and Bob reports the surviving
parts as in [the pure response](halves.md). The rank is always
eight on this class, with one survivor in a pair and one in an
entire half.

On five hits a grid consists of a two-by-two rectangle in the
majority quadrant and a singleton in the opposite quadrant.
After a half interchange if needed, Bob's alphabet is the union
of the low-low and high-high quadrants. The state is

```math
\begin{aligned}
 \rho_5&=\frac1{5L}\sum_e |w_e\rangle\langle w_e|,\\
 |w_e\rangle&=\sum_{x:\,e\cup x\ \mathrm{valid}} |e\cup x,x\rangle,\\
 L&=1152 .
\end{aligned}
```

The two loss types on this state have probabilities $`4/5`$ and
$`1/5`$. They are **not** public flags.

* $`M`$ has a mixed doubleton on each axis. There are $`16^2`$ such
  losses. Each has 18 alternatives, two squares of three by
  three avoiding the lost positions. The survivor was one of
  the four rectangle cells.
* $`D`$ has a doubleton in one half on each axis with matching half
  bits. There are $`2\binom{4}{2}^2`$ such losses. Each has 16
  alternatives in the opposite quadrant. The survivor was
  the singleton.

Neither laboratory is given a local type flag. Our protocol specifies one complete list. Its indices
include the type and the fixed losses used to define each
projector. Supplying either as a free outcome in advance would
change the task.

## A code on the actual alternatives

For $`n`$ five-hit states consider a string $`t\in\{M,D\}^n`$. Set

```math
\begin{gathered}
 p_M=4/5,\qquad p_D=1/5,\\
 r_M=28/5,\qquad r_D=112/15,\\
 p_t=\prod_i p_{t_i},\qquad r_t=\prod_i r_{t_i}.
\end{gathered}
```

Here $`p_t`$ is the desired **total output mass** of a family of
operators. Fix losses of type $`t`$, and take a code $`C`$ of $`m`$
distinct strings of alternatives avoiding these losses.
Project Alice onto $`\{e\cup x:x\in C\}`$ and Bob onto $`C`$.
The only compatible pairs within this product have identical
code indices, because given $`e`$ the other positions on each
axis of $`e\cup x`$ are all forbidden for every alternative
in the code. The surviving terms have the same loss and equal
amplitude. With known outcome this gives exactly $`\log_2 m`$
bits of reverse information. There are also $`m(m-1)`$ impossible
local pairs accepted, and they have to be paid for.

Classify any local pair $`(S,y)`$ by six profiles, counting whether
$`y`$ is in the majority or opposite quadrant and how many of its
coordinates occupy sites of $`S`$. Counts per $`S`$ in this order are

```math
\begin{array}{c|ccc|ccc}
     & M_2&M_1&M_0&D_2&D_1&D_0\\ \hline
 N_j &4&8&4&1&6&9
 \end{array}.
```

The subscripts count occupied coordinates. The labels $`M,D`$ for
a profile name the quadrant, agreeing with the loss type on
physical hits. Allow independent permutations within each half,
a simultaneous interchange of both halves and an axis exchange.
These act transitively on each profile. Use independent copies of
this group on the $`n`$ inputs, denoted together by $`G`$.

For type $`t`$ use any distribution $`\lambda_t`$ on codes of a
common size $`m_t`$. Write $`Z=(5L)^n`$ and

```math
B_j(C)=\frac1{m_t}\#\{(x,y)\in C^2:
              (e\cup x,y)\text{ has profile string }j\}.
```

Use the separate product projector for every type, code and
$`g\in G`$, relabeled by $`g`$ and multiplied by
$`\sqrt{Z p_t\lambda_t(C)/(m_t |G|)}`$. Its physical probability
is $`p_t\lambda_t(C)/|G|`$. The criterion for not exceeding the
identity on any basis pair is

```math
\sum_t p_t\mathrm{𝔼}_{\lambda_t} B_j(C)
             \le \prod_{i=1}^n (N_{j_i}/5).                  \quad\text{(2)}
```

Indeed the left side times $`Z`$ sums all squared coefficients
on that orbit, and the right side times $`Z`$ is the number of
its input pairs. Transitivity makes the diagonal constant there.
Every completely physical profile has equality by the code-index
property and the probabilities $`p_t`$. Complete remaining deficits
with single-basis product projectors, which have zero physical
weight. No local random trial of a projector has been substituted
for this instrument.

## Sampling the codes

At a coordinate of type $`M`$, take a two-by-two square of free
sites in one quadrant with probability $`3/7`$, or such a square
in **both** quadrants with probability $`4/7`$. At type $`D`$ take
one row times four columns with probability $`1/14`$, and two
rows times four columns otherwise. Use any fixed choices of the
stated shapes, since the final list includes all relabelings.
Draw two independent uniform alternatives in a shape, with
replacement. Their mean profile probabilities $`P_{u,j}`$ for
type $`u`$ are

| Profile | Type $`M`$ | Type $`D`$ |
| --- | ---: | ---: |
| $`M_2`$ | $`5/28`$ | 0 |
| $`M_1`$ | $`10/28`$ | 0 |
| $`M_0`$ | $`5/28`$ | 0 |
| $`D_2`$ | 0 | $`15/112`$ |
| $`D_1`$ | 0 | $`58/112`$ |
| $`D_0`$ | $`8/28`$ | $`39/112`$ |

For instance different quadrants in a mixed-loss shape give
$`D_0`$, since both opposite singleton positions are in the loss.
Within the same two-by-two square, equality, sharing one site,
and sharing none have probabilities $`1/4,1/2,1/4`$. The probability of the unique
compatible profile of each type is $`1/r_u`$. Direct substitution
gives the six inequalities

```math
\sum_u p_u r_u P_{u,j}\le N_j/5 .
 \quad\text{(3)}
```

There is slack only at $`D_1`$.

At fixed $`t`$ take the product of the independent shapes. If its
size is $`d`$, then $`\mathrm{𝔼}(1/d)=1/r_t`$. Choose
$`m_t=1+\lfloor r_t/2\rfloor`$ and reweight the product-shape
law by $`(1-1/d)\mathbf{1}_{d\ge m_t}`$, normalizing by $`W_t`$.
This is the [distinct-subset argument](sector.md#select-distinct-words-without-overspending-any-profile).
For $`n\ge1`$ the required $`m_t`$ is at least two. On $`d< m_t`$,
$`1-1/d\le(m_t-2)/d`$, so $`W_t\ge1-(m_t-1)/r_t\ge1/2`$.
Draw a uniform subset of $`m_t`$ distinct words in the chosen
shape. For a profile string with at least one impossible
position its ordered pairs are distinct. The two-word law on
the product shape conditioned on distinctness therefore divides
its probability by $`1-1/d`$. This cancels the reweighting,
giving

```math
\mathrm{𝔼}_{\lambda_t} B_j(C)
 \le \frac{m_t-1}{W_t}\prod_i P_{t_i,j_i}
 \le r_t \prod_i P_{t_i,j_i}.
```

Sum with the $`p_t`$ weights and use (3) coordinatewise to obtain
(2). This works at once for all the exponentially many profiles.

The mean log rank on $`n`$ five-hit inputs is at least
$`n[(4/5)\log_2 r_M+(1/5)\log_2 r_D]-1`$. For a fixed target
with vanishing error, the mass of types with atypically low
log rank tends to zero by the law of large numbers, applied to
the **output** distribution. Convert larger ranks locally.
The case of zero five-hit inputs requires no code. Combine with
the public four-hit outcomes, each of rank eight, to prove (1).
Pairing costs and other survivor counts are as in
[the full comparison](halves.md). The coefficient is below
three rails even in this enlarged diagonal procedure.

[Check the sampling and loads](../checks/blocks.py) ·
[A higher rate under PPT operations](ppt.md)
