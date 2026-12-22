# Equality forces a global mixture

[Damping](README.md) · [Mixed inputs](mixed-inputs.md)
· [Checks](../checks/README.md#feedback) · [Allowed weights](mixed-weights.md)

Among laws passing [at least one weight test per table](mixed-weights.md#two-sufficient-tests),
the only ones attaining
$`\ln6`$ are the original mixtures. With both mixing weights positive,
every attaining first likelihood is constant and Alice must use the
posterior split. We keep all actual reply labels in this proof.

## On a representative table

All inequalities used on the way to the total bound have nonnegative
slack. Equality forces each one to be tight. At a table with one
coefficient zero, the errors already vanish and the law there is a
multiple of a single crossing, possibly zero. Otherwise both coefficients
are positive and so are all 14 word masses, by either error bound.

On this latter table take an answer with L positive somewhere.
At the given survivor color there is a word exclusive to **each**
crossing that contains it. Also each preparing row contains an
exclusive word. These facts follow by listing the [14 words](mixed-prices.md#the-14-words)
and are checked by the [program](../checks/feedback/mixed.py).

No auxiliary price table can give equality. Its only possible ties
are whole preparing rows of one crossing, by the [support test](mixed-rows.md#two-strict-tests).
At a positive survivor, the exclusive word of the other crossing
must have some positive reply and hence a strict row. So we must
use the reference with corrections. Every corrected reply is strict
on a nonempty row.

On a tight nonempty row the positive support is a whole preparing
box at that loss, with $`u_iL_i`$ proportional to $`m_i`$. Equality
in the arithmetic-geometric mean step requires

```math
              u_i P_{a_i,j}L_j=u_j P_{a_j,i}L_i .
```

Using $`m_i P_{a_i,j}=m_j P_{a_j,i}`$ forces $`L_i^2=L_j^2`$,
so L is constant there. At any positive survivor, use its incident
exclusive word of each crossing and any positive reply at that word.
Its row can tie only on the corresponding preparing box. Thus L
has the same positive value on both boxes through that survivor.
These boxes connect all 12 survivors. On the second axis all sides
from different preparations intersect. On the first axis only the
two different singleton sides miss each other. Hence L is positive
and constant on the entire table.

At an exclusive word with positive reply all four orientations
are now active. The four full preparing boxes lie inside the four
corresponding reply boxes. Both families partition the survivors,
so they coincide. The reply projects to that preparing cut pair.
A reply used at a shared word also occurs on an exclusive word in
its tight row, giving the same conclusion.

For a fixed such label the whole crossing occurs. Indeed, with
the loss fixed, all choices of the opposite endpoints occur.
Varying one endpoint within its side at a time connects the crossing.
Since $`m_{a_i}=m_i m_l`$, proportionality in each row makes
$`\pi(T_a)q(r\mid T_a)`$ constant along these moves. Sum over replies
for this answer. On every table we now have exact coefficients
$`\alpha_T,\beta_T\ge0`$ with

```math
           36\pi(T_a)=\alpha_T 1_{a\in I_0}+\beta_T 1_{a\in I_1}.
```

## Returning to the physical names

Let A and B stand for the first representatives in 01 and 23.
Word E shows that $`\alpha_T=36\pi((A,4),(0,2))`$ depends only
on A. Word Y gives $`\beta_T=36\pi((B,4),(0,1))`$, depending
only on B. Every table contains the loss (4,0). Summing its
[matching row totals](mixed-prices.md#eight-representative-tables)
over both reports gives

```math
                      6(\alpha_T+\beta_T)/144
```

since each crossing has six physical survivors opposite this loss.
Equality requires the same sum on all eight tables. Varying A and
B independently forces both coefficients to be global. Normalization
makes their sum one.

In an interior mixture every table contains survivor (4,0), so
each first likelihood is constant on all 25 names, allowing also
a zero answer. In fact the argument through constancy on each
table already works for a single tight answer at an interior mixture.

Fix a positive answer and a used reply label. On some table that label
occurs on a whole crossing, in particular at loss (4,0). Therefore
it occurs at that loss on every table, by equality of row totals
for this label. Of the 225 physical cut pairs only the original two
project to preparing pairs everywhere. The fixed second sites 0, 1
and 2 distinguish the two choices, and the fixed first site 4
determines each first cut from its restrictions. The program checks
all projections. Equality at (4,0) now forces the same value of
$`\pi(T_a)q(r\mid T_a)`$ across tables for that label. Summing
labels for each cut and using exclusive words gives exactly the
[posterior split](mixed-inputs.md#a-bound-for-each-first-answer).
Any refinement of a cut has the same label distribution across
its crossing for that answer. Conversely these choices attain equality.

At a pure endpoint $`H(X\mid E)=\ln6`$ directly. Here the precise
condition is conditional independence of X and the two reports given
E. This allows first likelihoods varying between boxes. Null events
place no further equality conditions.

## A third crossing changes the problem

The two nearest additional balanced pairs each add four physical
words, as the [enumeration](../checks/feedback/mixed.py) shows.
One has small sides 01/34, giving color cuts 0/3 and the extra
color word 02/23. Compare this preparation with 1/02 at color loss
10. For 0/3 only H with survivor 03 occurs. For 1/02 the row is

| Word | H | U | W | Y |
| --- | --- | --- | --- | --- |
| Survivor | 03 | 01 | 23 | 21 |
| Multiplicity | 4 | 2 | 2 | 1 |

A fixed nonnegative price paying every row at arbitrary masses and
likelihoods and exact on both preparations would need
$`P_{H,03}=0`$ from the singleton. In the second row, equality at
$`u_i=m_i,L_i=1`$ forces both
$`\sum_j P_{a_i,j}=\ln(9/m_i)`$ and
$`\sum_j m_j P_{a_j,i}=m_i\ln(9/m_i)`$ by differentiation in
the two positive inputs. Zeroing both inputs at 03 removes
$`8\ln(9/4)`$ from the price, with no overlap since the diagonal
vanishes. Entropy drops only by $`4\ln(9/4)+5\ln(9/5)`$.
The shortfall is $`\ln(5^5/(9\cdot4^4))>0`$.

The correction here leaves preparing replies unchanged and relies
on a common exact reference on them. This example defeats that
step. The [disjoint case](disjoint-charges.md) uses allocations that
move with the response. Whether feedback helps for general mixtures
of three preparations remains open.
