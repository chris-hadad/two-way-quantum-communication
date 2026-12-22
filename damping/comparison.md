# A comparison at every loss, with no bound on the number of messages

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

**Main case.** On the original pair of eight-site successes let
Alice make any first local operation and tell Bob how to divide
each axis into two halves of four. Bob announces the XOR of his
two half bits by projection. Allow any further interaction with
classical messages, joint operations on each side, and any number
of returns to these signals. On each retained refined path the
**final Bob effect** must be diagonal in the survivor cells,
including the first projection. Alice is unrestricted. At the
end credit the positive part of reverse coherent information.
The mean yield satisfies

```math
\begin{aligned}
 Y&\le\frac{12+\log_2[(4/3)(28/5)^5]}9\\
  &=2.76024129279\ldots\quad\text{ebits per pair}.
\end{aligned}
 \quad\text{(1)}
```

This is below the independent $`2\log_2(18)/3`$, hence below
$`16\log_2(3)/9`$. No condition that the occupied sets meet
both halves is needed. The proof even allows complete product
Kraus lists after the projection, without local ordering.
It also covers arbitrary joint diagonal processing of long
banks of these projected pairs. The target procedure matters.
We have not upper bounded every subsequent distillation protocol.

The [physical calculation](halves.md) gives the initial states
and the cost of pairing. The idea of the following proof is to
count replacements for a surviving cell that would give **the same
loss**. A table that charges local inputs differently can capture
this information even when the two labs never learn the loss.

## A test on the original local basis

Use nats in the proof. Condition on the first Alice announcement.
Let $`S`$ be the occupied labels with any prior $`a_S`$. Initially
the $`D`$ survivor choices given $`S`$ have equal amplitude magnitude.
A first Bob message $`m`$ restricts the cells to $`C_m`$. Write
$`H_m(S)`$ for the cells there physically possible at $`S`$, and
$`h_m(S)`$ for their count. The loss $`e=S\setminus x`$ is fixed by
$`S,x`$, and given $`e,x`$ the word is $`S_x=e\cup x`$. Bob's first
measurement holds on to $`x`$. The choices of $`C_m`$ partition his
whole basis.

For each $`m`$ give a nonnegative table $`W(S,y)`$ including
**impossible** local pairs, and a real positive number $`c_e`$
for each loss. Suppress $`m`$ in these symbols. On the cells
$`I_e=\{x\in C_m:x\in H_m(S_x),\ S_x\text{ valid for }e\}`$
require that the matrix

```math
W(S_x,y),\qquad x,y\in I_e,
```

dominates entrywise a symmetric nonnegative matrix $`K_e`$ such
that $`K_e-c_e\mathbf{1}\mathbf{1}^\top`$ is positive semidefinite.
Here validity requires disjointness from $`e`$ and the right
occupation numbers. Use only relevant words if the prior has
restricted support. Put $`w_m(S)=\sum_{y\in C_m} W(S,y)`$.

**Claim.** The credited yield in nats is at most

```math
\frac1D\sum_S a_S\sum_m\left[
 h_m(S)\ln\frac{w_m(S)}{h_m(S)}
 -\sum_{x\in H_m(S)}\ln c_{S\setminus x}\right] .
 \quad\text{(2)}
```

Empty terms vanish. All auxiliary labels in the calculation remain
unavailable to the protocol. We account for discards below.

### Reduction to positive weights

Fix one first message. On a refined local path write
$`u(S)`$ for Alice's squared norm ratio on her initial column
indexed by $`S`$, and $`b(x)`$ for Bob's effect on cell $`x`$.
Use each effect on the original local inputs. The complete list
satisfies $`\sum_{\mathrm{paths}}u(S)b(y)=1`$ for **every** $`S`$ and $`y\in C_m`$
with $`a_S>0`$. This follows by evaluating the full Kraus sum on
a product vector using Alice's normalized column and Bob's basis
vector. There is no requirement that Alice or Bob act one axis
at a time. Her columns need not be orthogonal. A branch with
zero credit may use any Bob effect by replacing that branch with
its individual diagonal entries in this accounting.
The accounting does not require the actual probability formula
on such a discarded path.

For a positive refined path the classical squared weights are
$`a_S u(S)b(x)`$ on the physical edges, with a common factor
$`1/D`$ in the path probability. Bob's output columns of positive
norm are orthogonal and may be identified with cell labels by an
isometry. In the pure path including the losses the signed yield
is $`S(B\mid E)`$. Average joint site signs acting locally on $`B`$
and $`E`$. The sign of a history is the product over its occupied
sites, so terms between different $`S`$ vanish. Conditional entropy
is concave and invariant under these local unitaries. This can only
increase the upper estimate. Within each $`S`$ is one pure block
and distinct $`S`$ give orthogonal blocks. The loss marginal is
diagonal. Consequently the signed upper bound after normalization is

```math
H(S)-H(E)=H(X\mid E)-H(X\mid S).
```

For coarse outputs refine to individual Kraus paths by convexity of
the positive part of negative quantum conditional entropy. Use this
step with the final diagonal condition on the retained **refinements**.
The sign average acts in the proof alone.

### The inequality

Write $`a'_S=a_S u(S)`$ and $`s_S=\sum_{x\in H_m(S)}b(x)`$.
For each occupied word with at least one hit in this message
set $`d_S=h_m(S)/w_m(S)`$. The diagonal tests ensure $`w_m(S)>0`$.
Use $`d_S=0`$ for empty rows.
For a fixed loss put $`z_x=a'_{S_x}b(x)`$, $`Z_e=\sum_x z_x`$,
and $`q_x=z_x/Z_e`$. Its contribution to the signed classical
score before division by $`D`$ is $`Z_e r_e`$ where

```math
r_e=H(q)+\sum_x q_x\ln\frac{b(x)}{s_{S_x}} .
```

Use terms of positive mass only. The loss contributions sum
to the full signed upper bound with its weight. There is no
postselection on $`e`$.

Split Alice's $`a'_S`$ over physical hits $`x`$ in the proportions
$`b(x)/s_S`$ when $`s_S>0`$. The piece on loss $`e`$ at $`S_x`$ is
$`l_x=z_x/s_{S_x}`$. For $`s_S=0`$ leave the cost unused.
Use $`v_x=d_{S_x}l_x`$ and $`r'_e=r_e+\sum_x q_x\ln d_{S_x}`$.
By Jensen's inequality for the logarithm,

```math
Z_e\exp(r'_e)
    \le \left(\sum_x \sqrt{v_x b(x)}\right)^2 .
```

Indeed half the exponent is the $`q`$-mean of the logarithm
of $`\sqrt{d_{S_x}b(x)/(s_{S_x}q_x)}`$. Multiplying the bound by
$`c_e`$ and using the matrix assumption gives

```math
\begin{aligned}
 &c_e Z_e\exp(r'_e)\\
 &\le \sum_{x,y\in I_e}K_e(x,y)\sqrt{v_x b(x)v_y b(y)}\\
 &\le \sum_{x\in I_e}\sum_{y\in C_m} v_x b(y)W(S_x,y).
\end{aligned}
 \quad\text{(3)}
```

The second inequality pairs the two orders of a product by
arithmetic and geometric means, then adds nonnegative terms.

For clarity about clipping, on any path credited zero, we may
split the factors further into singleton $`S`$ and $`x`$ outcomes on
the **whole local basis**. Each physical history then has signed
score zero. This replacement preserves completeness and can be
made directly on the nonnegative weights. It also covers arbitrary
discarded Bob effects by taking their diagonal entries first.
Thus it suffices to sum the signed contributions just described.
If the classical upper estimate is negative, treat the path as
discarded in the same way.

Sum (3) over all losses and paths for this first message.
The right side is at most $`\sum_S a_S d_S w_m(S)= \sum_S a_S h_m(S)`$ by full completeness. The latter is precisely
the total $`Z_e`$ mass. Jensen on the left therefore says that
the weighted mean of $`r'_e+\ln c_e`$ is nonpositive. The payments
$`\ln d_S`$ and $`\ln c_e`$ average with the **original** edge
probabilities, again by completeness. Subtract them and divide
by $`D`$ to get (2). Scaling the pieces by $`d_S`$ inside the square
roots was necessary. Applying Jensen separately to each $`S`$
after summing over losses would have had the wrong direction.

## The two quadrants

Use $`D=9`$. Each XOR keeps two $`4\times4`$ quadrants. Start $`W`$
at one everywhere in each class. If both triples meet both halves,
the bit matching the relation of their majority halves has five
hits. Four are a rectangle in one quadrant. One, say $`z`$, is in
the other quadrant. For that row and message only, change the
entries of $`W`$ **in the quadrant of $`z`$** as follows.

| Cell $`y`$ | $`W(S,y)`$ |
| --- | ---: |
| Equal to $`z`$ | 3 |
| Same row or column as $`z`$ but different | 0 |
| Different in both positions | 1 |

Those six zeros matter even though the cells are impossible in
this occupied grid. The row sum becomes $`16+9+3=28`$.
All unchanged row sums are 32.

At fixed $`e,m`$, for which losses do these changes occur in
the comparison matrix?

* If both loss sets meet both halves, an occupied word obtained
  by adding $`x`$ has its four-hit rectangle in the quadrant of $`x`$.
  A $`y`$ in the opposite quadrant must avoid both sites of $`z`$
  to be compatible with this **same loss**. Consequently every
  entry tested is one.
* If both loss sets are in single halves and those halves have
  XOR $`m`$, adding a compatible cell from the opposite quadrant
  gives a five-hit word with singleton that very cell. The sixteen
  rows and columns belonging to such choices have matrix
  $`K=3I+(J_4-I)\otimes(J_4-I)`$,
  with $`J_n`$ the all-ones matrix. Its eigenvalues are 12 on
  constants, zero on contrasts of only one coordinate, and four
  on the remaining contrasts. In particular $`K\ge (3/4)J_{16}`$
  in positive semidefinite order. Additional choices in the loss
  quadrant give words with both triples unsplit. All entries touching
  those choices equal one. Use the comparison matrix $`(3/4)J`$
  on the full set plus $`K-(3/4)J_{16}`$ on the sixteen positions.
  It meets both requirements with $`c_e=3/4`$.
* No other loss type can involve a changed entry. A five-hit
  word loses either both majority pairs or one position in
  each half on each axis. Use $`c_e=1`$ outside the preceding
  special case.

By (2) the following are upper bounds on **nine times** the
score contributed by a given occupied word, in bits.

| Triples meeting both halves | Hit counts | Nine times the bound |
| ---: | --- | --- |
| 2 | 5 and 4 | $`5\log_2(28/5)+\log_2(4/3)+4\log_2 8`$ |
| 1 | 6 and 3 | $`6\log_2(32/6)+3\log_2(32/3)`$ |
| 0 | 9 and 0 | $`9\log_2(32/9)+9\log_2(4/3)`$ |

With one split triple, a loss lying in just one half on that
axis means the survivor there is in the other half. The two loss
halves then have the wrong XOR for the discount, as required.
The first row is largest. Raising two to that power gives
$`8^4(28/5)^5(4/3)< 18^6< 3^{16}`$. This proves (1) and both
strict comparisons. Using the [full rate](halves.md) gives a
leading coefficient at most $`3Y_*/16< 0.517546`$ with $`Y_*`$
the right-hand side of (1). For comparison the bit by itself
can leave 2.82115 bits of mutual information. It is the geometry
of possible **replacements with a common loss** that makes
a quantitative difference.

## Long products, stricter tests and limits

Take any finite number of original pairs. After an arbitrary
joint operation by Alice announcing all the half choices,
Bob projects on the list of XORs, with no intervening operations.
Apply (2) to the whole string. Use products of $`W`$ and $`c`$, and
tensor the positive comparison matrices on the possible cells at
each fixed loss. The required inequalities tensor because all
entries are nonnegative and tensor product preserves positive
order between positive operators. A restricted prior uses a
principal submatrix. Both the hit count and the row sum multiply.
In (2) the logarithms therefore add after averaging the original
uniform cells given the occupied tuple. Bound each summand by (1).
This covers arbitrary correlations in Alice's prior, collective
subsequent processing under the same final condition, and clipping
after adding the entire score. The bound is uniform in bank size.
No product constraint on Bob's final diagonal is needed.

For a different test one cannot simply remove the diagonal
condition. A matrix comparison here is on the **survivor choices
at a fixed loss**. It need not supply a PPT reference operator
on the two laboratories. Also, without the first projection
the problem has [complete product lists](pool.md#what-can-go-wrong-with-a-complete-list)
above the target already on one pair. The stronger question
without that bit needs an ordering constraint or a different
physical input. Neither this obstruction nor any observed
improvement or shortfall at a fixed survival determines the
unrestricted channel capacity.

[Check the matrices](../checks/comparison.py) ·
[Attaining the upper bound with complete product lists](tight.md)
