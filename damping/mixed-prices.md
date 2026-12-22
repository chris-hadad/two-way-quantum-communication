# Choosing prices for a whole answer

[Damping](README.md) · [Mixed inputs](mixed-inputs.md)
· [Checks](../checks/README.md#feedback) · [Row proof](mixed-rows.md)

A single fixed price for each word and survivor
[fails in this geometry](row-certificate.md#why-the-support-matters).
We can use the fact that Bob has **one** likelihood b for a given
answer. Its values select a price table that works across all the
words, even when the replies at the two shared color words differ.

## Eight representative tables

Group sites by their membership in the two small sides. Use colors
numbered from 0 in the following order.

| Position | Color 0 | Color 1 | Color 2 | Color 3 |
| --- | --- | --- | --- | --- |
| First | 01 | 23 | 4 | |
| Second | 0 | 1 | 2 | 34 |

A survivor color word i represents $`m_i`$ site words, the product of
the color sizes. The same notation applies to a loss color word l.
Each occupied edge joins distinct colors. A color word a of two edges
has multiplicity $`m_a=m_i m_l`$, independent of orientation.

Choose one site per color per position uniformly and independently,
giving eight tables T. Evaluate the physical law, likelihood and
replies on these representatives. Write $`T_i,T_a`$ for the site
words. Use masses $`p_a=m_a\pi(T_a)`$ and likelihoods $`L_i=b(T_i)`$.
Keep the actual reply label and restrict its cuts to the chosen names.
A used reply still separates the represented edges. Up to exchanging
sides, there are three first cuts and seven second cuts. This permits
physical cuts that split colors.

Write $`Y_{T,b}`$ for the sum of the resulting color row entropies,
including their masses. The [representative inequality](two-crossings.md#four-representative-tables)
gives

```math
 Y_b\le 𝔼_T Y_{T,b}
          +\tfrac14\sum_A\pi(A)\sum_{x\in A}
                            b(x)\ln m_{\mathrm{col}(x)}.
```

Indeed each cell appears on a fraction $`1/m_a`$ of the tables at
$`m_a`$ times the site mass. Apply Jensen's inequality for
$`z\ln z`$ to each row sum conditional on matching the loss sites.
The extra $`\ln m_l`$ in the cell term cancels that in the row term.
Equality requires the row sums at a fixed physical loss, answer and
reply to agree across all matching tables. No laboratory chooses T.

## The 14 words

The preparing cuts now have sides 0/01 and 1/02. A slash separates
positions. For a word the two digits at each position specify the
edge. Write $`I_k`$ also for the set of words crossing preparing
pair k. The [price data](../checks/feedback/selectors.txt) use this order.

| Shared | Only in $`I_0`$ | Only in $`I_1`$ |
| --- | --- | --- |
| H 01/03 | A 01/02 | U 01/01 |
| J 01/12 | B 01/13 | V 01/23 |
| | C 02/03 | W 12/03 |
| | D 02/12 | X 12/12 |
| | E 02/02 | Y 12/01 |
| | F 02/13 | Z 12/23 |

Read down columns, left to right. Here
$`36p_a=m_a\sum_{k:a\in I_k}t_k`$. In particular H and J have
masses $`8/36`$ and $`4/36`$ before orientation, regardless of t.

For a reply r assign a positive price $`Q^r_{a,j}`$ for each
compatible word a and each of the 12 survivor colors j. At a fixed
loss let D be the opposite box in that reply. Write $`a_i`$ for the
word formed by i and the loss, $`u_i=p_{a_i}q(r\mid T_{a_i})/4`$
and $`z_i=u_i L_i`$, using zero mass for absent words. The
[row proof](mixed-rows.md) bounds the entropy of z by

```math
                \sum_{i:u_i>0} u_i\sum_{j\in D} Q^r_{a_i,j} L_j.
```

For fixed a and r the four opposite boxes partition all 12 survivor
colors. Thus that word costs $`p_a q(r\mid T_a)Q^r_a\cdot L/4`$
over all orientations. This uses the same q throughout.

## When a price is exact

Write $`P=P^{16}`$ for the reference among the 17 tables of prices.
Call a table exact at k when every preparing row of k satisfies,
with $`M=\sum_{i\in D}m_i`$,

```math
 \sum_{j\in D}P_{a_i,j}=\ln(M/m_i),\qquad
 m_iP_{a_i,j}=m_jP_{a_j,i}.
```

These identities hold for P at both k. Consequently
$`\sum_{i\in D}m_i P_{a_i,j}=m_j\ln(M/m_j)`$.
Multiplying by $`m_l`$ and summing losses gives exactly the
silent cost for that component after taking out the site name cost.
In particular the allowance for $`Y_{T,b}`$ is

```math
                   \tfrac14\sum_a p_a P_a\cdot L .
```

P alone fails the row test. For reply 0/3 at loss 13 use unit
pre-likelihood masses and unit likelihoods on the three cells H
with survivor 00, B with 01 and V with 02, zero elsewhere. The sum
of the nine prices falls short of $`3\ln3`$ by more than 0.3039.

## Using the other 16 tables

For $`0\le j<16`$, put $`s=j\bmod 2`$. Each $`P^j`$ passes the
row test on every reply and is exact at $`1-s`$. Define

```math
            d_j=\sum_{a\in I_s}m_a(P^j_a-P_a).
```

Let $`\sigma`$ exchange first colors 0 and 1 and second colors
1 and 2 simultaneously. It swaps the two components and preserves
multiplicities. For $`\tau`$ the identity or $`\sigma`$, set
$`P^{j,\tau}_{a,i}=P^j_{\tau a,\tau i}`$ and
$`d_j^\tau(i)=d_j(\tau i)`$. Use $`\tau`$ also on component
indices. The reflected reference has the same summed cost on
each component as P by exactness.

If **any** $`d_j^\tau\cdot L\le0`$, use that $`P^{j,\tau}`$ for
every reply. Sum the reply probabilities on each word. The excess
over the allowance is $`t_{\tau(s)} d_j^\tau\cdot L/144\le0`$.

Otherwise all 32 tests are positive. Use P except at the eight
replies isolating first color $`f=0,1`$ and second color
$`k=0,1,2,3`$. At such a reply put $`\tau=\sigma^f`$ and use

```math
               Q^r_a=P_a-u\,d_{2g}^\tau-v\,d_{2g+1}^\tau.
```

Here g is the relabeled second color when that color is 0, 1 or 2.
For color 3 use g equal to 3, 4, 5, 6 or 7 according as $`\tau a`$
is H, B, C, F or V. The positive multipliers u,v depend on r and a.
Every adjusted word satisfies $`Q^r_a\cdot L\le P_a\cdot L`$.
Sum q on each word to obtain the allowance again. This proves
the [one-answer inequality](mixed-inputs.md#a-bound-for-each-first-answer)
once the [row tests](mixed-rows.md) are checked.
