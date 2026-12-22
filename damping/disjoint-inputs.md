# Two uniform crossings with disjoint small sides

[Damping](README.md) · [Checks](../checks/README.md#feedback) · [The experiment](first-tests.md) · [The charges](disjoint-charges.md)
· [The row tests](disjoint-rows.md)

At each of two positions, split the five sites into 01 and 234.
A second way to split them is 23 and 014. Take all 36 pairs of
edges crossing the first choice at both positions, and all 36
crossing the second at both positions. The two lists share 16
words. Alice can prepare a mixture of the two uniform lists,
with any weight from zero to one. Can Bob's information about
the surviving sites help Alice choose her reply?

**Result.** The best yield is $`\ln6`$ nats per two saved blocks,
attained with Bob silent. This holds for any two balanced cut pairs
whose small sides are disjoint at each position, by relabeling.
It also holds when the two cut pairs [agree at one position](#one-cut-in-common),
with any two balanced cuts at the other.

Bob may make any finite joint stochastic first report. At each
word Alice may use any distribution over the 64 replies separating
both occupied edges, including cuts with a singleton and cuts that
split the original small sides. The restriction is on **how the
words are weighted**. The example has 56 possible words and one
mixing weight. The [63-word result](two-crossings.md) allows free
probabilities in a different geometry, where the small sides
intersect at one site in each position.

## What one answer costs

Write $`c_0,c_1`$ for the preparing cut pairs, $`U_k`$ for the
uniform law on the crossings of $`c_k`$, and

```math
        \pi(A)=t_0 U_0(A)+t_1 U_1(A),\qquad (t_0,t_1)=(t,1-t).
```

For each word A there are four equally likely orientations. One
endpoint of each edge survives, giving x, and the opposite two
sites form the loss e. Fix one first answer with likelihood b
on the 25 possible x.
Its reply law q may depend on the answer and A and must be the
same for all four orientations. The mass at x,e and reply r is

```math
                  \tfrac14\pi(A)b(x)q(r\mid A).
```

Use [one positive square root per actual outcome](first-tests.md#which-measurement-is-being-tested).
Complete both kernels legally on unused inputs. At fixed e,r sum
the masses $`z_x`$ to get Z. The contribution to the yield is
$`\sum_{x:z_x>0}z_x\ln(Z/z_x)`$, zero on an empty row. Write
$`Y_b`$ for the sum over rows, including the mass of this answer.
The [repetition and error conventions](counted.md#what-repetition-costs)
apply throughout.

The silent reply at a positive word chooses $`c_k`$ with probability

```math
                       \frac{t_k U_k(A)}{\pi(A)} .
```

Combine identical labels. This is a posterior computed from A.
No one learns a hidden preparation index. Given this reply and
the loss, the survivor word is uniform in the box opposite the loss.
Let $`d_{k,p}(j)`$ be the size of the side containing j at position
p in $`c_k`$. The [silent surprise](extracting-a-bit.md#a-quantitative-reduction)
weighted by b is therefore

```math
 C_*(b)=\sum_{k=0}^1 t_k\,𝔼_{U_k}
   \left[b(X)\ln\big(d_{k,1}(X_1)d_{k,2}(X_2)\big)\right],
```

with fair orientations in the expectation. We will prove
**$`Y_b\le C_*(b)`$ for every nonnegative b and every legal q.**
All terms are homogeneous in b. Completeness of the first report
sums the costs to $`C_*(1)=\ln6`$, since the four box sizes are
4, 6, 6 and 9 with equal probabilities.

Equivalently this is the mean [four-line price](two-noisy.md#opposite-biases-are-enough).
Put $`\alpha=\ln(3/2)`$ and $`\beta_0=\ln(8/9)`$. For sizes two
and three, $`\ln d=\beta_0+\alpha d`$. On a uniform crossing,
averaging $`d\,b`$ over the surviving site on one side gives
the sum of b along that side with the other coordinate fixed.
Averaging the two sides gives half the full line sum. Doing this
at both positions gives the four lines through the occupied pairs.

## One cut in common

Suppose the second cut is common. Use the chain rule at each
actual loss and reply. The second survivor j lies opposite the
second loss in the common cut. Its entropy costs at most the log
of that side size per unit of mass. This uses exactly the
second-position allowance in $`C_*(b)`$ as an upper bound.

Now predict the first survivor given j. Use the first cut of the
**actual reply**. On its side D opposite the first loss, the
[one-site estimate](gain.md#how-strong-is-the-independent-comparison)
supplies a distribution Q satisfying

```math
 b(i,j)\ln(1/Q_i)
 \le\beta_0 b(i,j)+\alpha\sum_{h\in D} b(h,j).
```

At zero likelihood take the left side as zero. This common prediction
on the row bounds its entropy by cross entropy. For first edge
uv, average the two first orientations before multiplying by
the common reply probability. The sum terms cover both sides,
giving the bound

```math
 \tfrac12\left[\beta_0(b(u,j)+b(v,j))
                     +\alpha\sum_{h=0}^4 b(h,j)\right].
```

The cut has disappeared. Sum q at each word. On each uniform
crossing this average gives precisely the first-position cost
by the line identity above. This proves the claim, also with
the roles of the two positions reversed.

## Sixteen representative tables

For disjoint small sides use three colors at each position.
Give color 0 to the two sites in the first small side, 1 to the
two sites in the second and 2 to the remaining site. Write $`n_i`$
for a color size and $`m_u=n_{u_1}n_{u_2}`$ for the number of physical
survivor words of color u. Every occupied edge joins different
colors.

Choose one representative per color and position, independently
and uniformly. There are 16 tables T. Evaluate b on these names,
writing $`T_u`$ for the representative of u. Evaluate q on the
represented pair words. Restrict its cuts to these names and
merge equal restrictions. At each position this leaves a cut
isolating one color, still separating the endpoints. No physical
step selects a table or merges a measurement.

Use the [representative inequality](two-crossings.md#four-representative-tables)
with these three colors. Its proof uses only distinct colors on
each edge. In particular, a cell with survivor color u and loss
color v occurs at a fraction $`1/(m_um_v)`$ of the tables, with
its mass multiplied by $`m_um_v`$. In the comparison of row terms
by Jensen's inequality the factor $`m_v`$ cancels the corresponding
part of the cell term. Merging replies can only increase the color
entropy. Thus, writing $`Y_{T,b}`$ for the color yield,

```math
  Y_b\le 𝔼_T Y_{T,b}
          +𝔼_\pi\left[b(X)\ln m_{\mathrm{col}(X)}\right].
```

Here the color law is independent of T, because $`\pi`$ is constant
within each color word. Subtract the displayed name cost from
$`C_*(b)`$. It suffices at **each** table to pay the color yield
with the same formula for $`C_*`$, replacing each side size by
its ratio to the survivor color size. For the first crossing the
three resulting log costs in color order are
$`0,\ln(3/2),\ln3`$. For the second interchange colors 0 and 1.

## The shared word

At a fixed table name the nine likelihoods by their positions,
using color order 0, 1, 2 along both axes.

```math
           \begin{pmatrix}a&b&c\\d&e&f\\g&h&i\end{pmatrix}.
```

From here b in a cell means just the entry at 01. Each color
word consists of two unordered edges. In units of $`1/36`$ the
masses **per orientation**, before the likelihood and reply, are

| Word | Edges | Mass |
| --- | --- | ---: |
| H | 01 and 01 | 4 |
| P | 02 and 01 | $`2t`$ |
| Q | 01 and 02 | $`2t`$ |
| R | 02 and 02 | $`t`$ |
| U | 12 and 01 | $`2(1-t)`$ |
| V | 01 and 12 | $`2(1-t)`$ |
| W | 12 and 12 | $`1-t`$ |

For example H represents 16 physical words, each with mass
$`1/36`$ before choosing an orientation. It is the only color
word common to the two crossings.

Name a reply by the two colors it isolates. A token such as
Hd means the cell from H with surviving colors 10. Each group in
the table is one row at a common loss. Singletons cost zero.

| Reply | Rows with at least two candidates |
| --- | --- |
| 00 | He Ph Qf Ri / Hd Pg / Hb Qc / Qd Rg / Pb Rc |
| 01 | He Ph / Hd Pg Vf / Ha Vc |
| 02 | Qf Ri / Qd Ve Rg / Qa Vb |
| 22 | Ra We |

Transposition and simultaneous exchange of 0 and 1 on both axes
supply the remaining replies, relabeling all words and cells.
The [calculation](../checks/feedback/disjoint.py) reconstructs
all nine lists. For instance at reply 01 and loss 01 the possible
survivors are 10, 20 and 12, giving Hd, Pg and Vf. This row draws
on both crossings. Splitting it according to a covering crossing
can lower its entropy and lose the upper bound.

The [next chapter](disjoint-charges.md) gives linear charges on
the nine likelihoods that add up to the silent cost. They depend
on the actual reply probabilities at H. We can apportion the
**charges** on a shared reply while keeping its entire mass in
the [row inequalities](disjoint-rows.md). This is what lets the
same argument handle both nearly silent replies and large changes.
