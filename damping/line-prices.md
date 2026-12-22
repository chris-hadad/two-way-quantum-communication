# Four answers on a line of five letters

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

Freeze all but one of Bob's surviving sites. Each of his four
possible answers now has a list of five likelihoods. In each list
point to a least likely letter, breaking ties arbitrarily. **Some
letter received no pointer.** Even if every list has zeros, this
observation gives a positive contribution to the deficit. With a
fifth list the contribution can vanish.

This is one step in ruling out a leading tie with three rails at
**five and six saved flags**. It uses an actual bound on the number
of answers. At these same lengths [testing every split](split-limits.md)
allows a complete list of product operations above the target. The
order of the two measurements supplies more information.

[Four-answer results](four-answers.md) · [Three-answer argument](three-reports.md)
· [Appendix J and its tables](../paper/record.pdf) · [Source](../paper/record.typ)

A [separate proof](dominant.md) covers any finite number of
answers when one dominates at enough words. The [later argument
using the actual loss](reversals.md#a-letter-that-can-be-lost)
gives deficits above .00515 nats at five and .005302707 at six
for arbitrary stochastic reports with any finite alphabet.

## The two bounds

Use the [five-site flags](counted.md#what-each-lab-can-do).
Alice has an arbitrary joint preparation of occupied pairs.
Given the pairs, independent fair orientations specify the survivor
word X and the opposite word E. Bob reports S from X. Alice gives
one joint reply R from the pairs and S, separating every pair by a
cut. Either cut size is allowed. Each actual outcome uses one
nonnegative square root. All outcomes keep their probabilities.

Put $`D=(5/2)^n`$ and measure the deficit in nats per collection,
$`\Delta=\ln D-H(X\mid E,S,R)`$. For the
[two rate comparisons](counted.md#two-normalizations), a leading
tie needs $`\Delta/n\le\ln(5/2)-(5/6)\ln3 < .000781`$.

Choose four answers, padding with zeros. Their likelihoods are
$`b_s(x)`$ for every word x, including unused words. Call an
answer a winner at x if $`b_s(x)>1/2`$. There can be at most one.
Define the excess T and the omitted mass $`\epsilon`$ by

```math
 d_s(x)=[b_s(x)-1/2]_+,\qquad
 T=5^{-n}\sum_x\sum_{s=1}^4 d_s(x),\qquad
 \epsilon=5^{-n}\sum_x\left(1-\sum_{s=1}^4 b_s(x)\right).
```

Both averages use **uniform words**. In particular $`0\le T\le1/2`$.
The two conclusions of Appendix J are

```math
\begin{aligned}
 n=5\qquad &\Longrightarrow\quad\Delta>.0039685-.02428\epsilon,\\
 n=6,\ \epsilon=0\qquad
 &\Longrightarrow\quad\Delta\ge\frac{142009807}{30300000000}
             +\frac{376051}{60600000000}\,T .
\end{aligned}
```

At five flags even $`\epsilon\le1/400`$ gives $`\Delta>.0039078`$.
At six the constant exceeds .00468679. Compare .003905 and .004686,
respectively. Here is how a calculation on five letters can resolve
such small differences.

## Why clip the likelihoods?

The [earlier refund bound](flag-counts.md#what-to-check-first)
subtracts a multiple of $`J=\sum_s\max_x b_s(x)`$ from a fixed fee.
Inserting four in that estimate gives $`.0162-4(.004096)=-.000184`$
at five flags and $`.024-4(.4048/64)=-.0013`$ at six. Four answers
can each have a large maximum at a different word. How often must
they have a large likelihood?

Fix a possible answer s. Draw the reply r with its
[law before the report](three-reports.md#what-the-different-orientations-share)
$`\mu_s(r)=\sum_a p(a)q_s(r\mid a)`$. At positive weight the pair
law $`Q=pq_s/\mu_s(r)`$ is common to all orientations of this reply.
One orientation specifies a box of survivor words. Within it put
$`m_x=DQ_X(x)`$, $`b=b_s(x)`$ and $`t=\sum_x Q_X(x)b_s(x)`$.
The unnormalized cost of a word is

```math
 \psi(m)=1-m+m\ln m,\qquad
 c_x=b\psi(m_x)+m_x[b\ln(b/t)-b+t].
```

Use $`0\ln0=0`$ and drop terms weighted by zero mass. For positive
t the cost $`D G_i`$ of this box in the three-answer argument is
$`\sum_x c_x+D t I(X;E)`$, with the information evaluated under
$`bQ/t`$. Give the information term weight zero at zero t.
Write $`\langle w\rangle`$ for the sum over answers, each averaged
over its own reply law and uniform words. Each word uses its box
at that reply. Thus $`G=\langle c_x\rangle\le\Delta`$.

Cap the likelihoods at half. The **whole box** satisfies

```math
 D G_i(b)\ge D G_i(\min(b,1/2))+\sum_{x\in B_i}d_s(x)\psi(m_x),
```

where $`B_i`$ denotes the box. To see why the cap matters,
consider the part
$`\sum_x Q_X(x)b_s(x)\ln(b_s(x)/t)`$. It decreases or stays fixed
when the highest values are clipped together. On two equally
probable words, changing likelihoods from (1,1) to (0,1) would
instead raise it from zero to $`(\ln2)/2`$. Appendix J.1 proves the
clipping inequality, including the information term. Bob still
performs his original measurement.

Apply the refund bound **per reply** to the clipped likelihoods,
each now at most half. The result at five flags is

```math
 \Delta\ge .0162(1-T-\epsilon)-2(.004096).
```

At six flags keep all answers and put $`\zeta=e^{-.026}`$.
One part of the capped bound uses the uniform mass $`1-T`$.
The part with coefficient $`-.026`$ uses the actual mass
$`1-\langle m_x d_s(x)\rangle`$. Combining the two with the
retained cost gives

```math
 \Delta\ge .01135-.024336 T+P_*,
 \qquad P_*=\langle d_s(x)\zeta\psi(m_x/\zeta)\rangle .
```

Thus $`\Delta\le .004686`$ would force $`T\ge833/3042`$ even
before using the size of $`P_*`$.

**Check the two measures.** In the
[stochastic example](../checks/line_controls.py) at five flags,
the four likelihoods are permutations of (11,3,2,0) divided by
16, except when the first letter is 3. Then they are permutations
of (7,4,3,2) divided by 16. The excess is therefore 3/16 or zero.
Uniform words give $`T=(4/5)(3/16)=3/20`$. The preparation on
108 pair words gives $`\Pr(X_1=3)=1/6`$, making the actual excess
$`(5/6)(3/16)=5/32`$. The program also sums the true entropy over
254 positive cells among 256 answer, reply and orientation choices.
The deficit is about 2.79834, the capped contribution 2.29377
and the retained contribution .36884. The example checks the
accounting far from equality.

## One price for the same letter in all four lists

On a line L of five words, one reply divides the letters between
two boxes. The sum of $`m_x`$ on **each** side equals the same
number H. Summing out the changing endpoint gives D times the
probability under Q of the other survivor letters, whichever side
was chosen. Put $`u_x=5^n\Pr(X=x)`$ before the report and let u
be the mean of these five densities. Every pair word containing x
produces it in exactly one orientation. Thus for each s separately
the reply averages of $`m_x`$ and H are $`u_x`$ and $`5u/2`$.

For each answer divide its list by its sum $`B_s`$ on the line,
then sort in descending order to obtain $`\beta`$. Drop zero lists
from the weighted sum. Appendix J.5 gives lower bounds on the
scaled cost in the form of prices $`q\cdot\beta`$ in stated units,
with an adjustment for H explained below. The first table in
Appendix J lists **prefix sums** of q. If each prefix of a proposed
row costs at most the corresponding prefix of q, its scalar product
with any descending list is also at most $`q\cdot\beta`$. Multiply
the prefix inequalities by $`\beta_i-\beta_{i+1}`$ and sum, ending
with $`\beta_6=0`$.

**Try a quiet line**, where none of the four answers wins a letter.
Return to the four least likelihood pointers. At five flags put
price $`-163`$ on a letter nobody pointed to. Give the other letters
prices 45, 46, 46, 46 in any order. Use the same assignment for
every answer, in units of $`1/4000`$.

A least letter, placed last, costs either 45 or 46. To maximize
the payment in descending likelihood order, put the other four
prices in descending order. The two possible prefix lists are

```math
 (46,92,138,-25,20),\qquad (46,92,137,-26,20).
```

Both fit under $`(77,97,138,-25,280)`$ in the first table.
Multiply by $`B_s/5`$ and sum over answers. With all four labels
accounted for, the likelihoods at each letter sum to one. The
common price contributes $`20/(5\cdot4000)=.001`$. At six flags
the same trick with one price $`-5492`$ and four prices 1688 gives
the prefix list $`(1688,3376,5064,-428,1260)`$ exactly. This is
the `QUIET` row, with intercept $`1260/(5\cdot200000)=.00126`$.

**Why four lists matter.** Give each of five answers likelihood
1/4 on all letters except its own, where it has zero. For each
answer put unit mass on each used letter. With probability 3/4,
divide those four between the sides two apiece and put zero mass
on the omitted letter. With probability 1/4, put all four on one
side and mass four on the omitted singleton. H has mean 5/2 and
every letter has mean mass one. On each side take t equal to
the common likelihood at positive mass. Every word costs zero.
This defeats a positive constant for five lists in the local
test. It gives no joint protocol on the whole collection.

**When some letters have winners**, group them according to who
won. There are eighteen partitions including the empty one.
The second table in Appendix J gives prices to permute for each
partition. Give a five-flag winner a bonus 104 on each letter it
wins. With m wins the common prices sum to $`20-52m`$. The bonus
on the first half of each winning likelihood cancels $`52m`$
exactly. The rest contributes $`.026 T`$ on averaging. Each omitted
unit of likelihood can cost at most $`235/4000=.05875`$.

At six flags the bonus is 2518 in units of $`1/200000`$.
Occasionally one answer uses its excess directly. For example,
suppose A wins four letters. Let B win the fifth, or choose B
among the others if nobody wins it. Have each of the three
answers other than A point to a largest likelihood among the
first four letters. Some letter again has no pointer. Appendix J.8
assigns it a distinct price and uses B's excess separately.
This handles all the possible ranks of the fifth letter.

For $`T_L,\epsilon_L`$ defined by averaging on the line, the
combined lower prices are therefore

```math
 A_5=.001+.026 T_L-.05875\epsilon_L,\qquad
 A_6=.00126+.01259 T_L .
```

## Returning from one line to the physical probabilities

The average of u over lines is one, so H averages to 5/2 over
lines and replies. On a particular line H can be as large as D.
Rescale $`m_x`$ to $`m_x/z`$ and H to $`h=H/z`$ with a single
positive z for the line. Keep t fixed. The identity

```math
 \psi(m)=z\psi(m/z)+1-z+m\ln z
```

puts $`1-z+u\ln z`$ back into the average over letters after
summing all answers. Any extra charges carried along with
$`c_x`$ are divided by z in the scaled calculation.

**Five flags.** Take $`z=u`$ at positive u, so h has mean 5/2.
The first table requires a fee $`2[h-21]_+/37`$ per unit likelihood.
For $`u\ge17/21`$ it suffices to charge $`2b[H-17]_+/37`$ at the
original scale. The five lines inside one box through x meet only
there. Appendix J.3 uses this fact to bound the mean fee by
$`(2\cdot16.14/37)G`$ across directions. For smaller positive u,
$`\psi(u)>.014`$ already covers the largest possible price.
A zero-density line costs one.

On returning to the original scale the bound is at least
$`1-e^{-[A_5]_+}\ge.993[A_5]_+`$, by minimizing
$`\psi(u)+u[A_5]_+`$ over u. Averaging gives

```math
 (1+2\cdot16.14/37)\Delta
 \ge .993(.001+.026T-.05875\epsilon).
```

Eliminate T with the five-flag clipping bound.

**Six flags.** Use the retained charge and redistribute the
cost over the six directions. At x put $`d=d_s(x)`$ and define

```math
 C_x=c_x+.515 d\zeta\psi(m_x/\zeta),\qquad
 R_x=\mathbf{1}_{m_x\le2}[.895 b+.43d-10t]_+ .
```

Use $`C_x+(H_j/42.4-1)R_x`$ in direction j, where $`H_j`$ is
the common mass on a side of that line. At positive reserve
the six masses sum to at most $`D+5m_x\le D+10 < 6(42.4)`$.
Thus averaging across directions spends at most $`G+.515P_*`$.

**Try an extreme line.** Use the known pair 01 at all six sites
and always cut 0 from the rest on this input. Give one answer
likelihood one at 211111, 1/32 at 111111 and zero elsewhere.
Give a second answer the remainder. Complete the replies on
unused inputs by any separating cuts. In the box with all
survivors opposite 0, the entire mass D lies at 111111. At
211111 the mass is zero but $`t=1/32`$, so

```math
 R_x=.895+.43/2-10/32=.7975,\qquad
 (H_1,\ldots,H_6)=(D,0,0,0,0,0).
```

The first direction receives more than the original cost and
the other five each give up .7975. Here $`D=244.140625`$.
The first line will have $`h>200`$ even at the largest allowed
scale. Its contribution has to be covered.

Appendix J.4 proves two alternatives for a whole side. Let
$`z_0=.9535`$ on a quiet line and .945 otherwise. Allow any
$`z_0\le z\le1.12`$. The ordinary estimate uses the scaled
word costs from Appendix J.2 with the same t on the whole
side. The other estimate sums the linear charges

```math
 (1-.895/z_0)b+(.895b+.43d)h/42.4 .
```

At $`h<18`$ take the smaller of the two estimates. One positive
reserve suffices to pay the linear charge on the entire side.
If no reserve is positive, the ordinary estimate is available.
At $`h\ge18`$ the linear charge holds alone. The proof
redistributes $`ht`$ among at most four letters, then checks the
largest totals by concavity.

The six-flag rows give slopes as well as intercepts. Each
answer gets a lower bound affine in $`h-5/2`$ that works
throughout the scale interval. Let $`\gamma`$ be the average
slope with weights $`B_s/5`$. It is at least $`-.045`$ and
at most .019 on quiet lines or .02237 otherwise. Thus
$`z=e^{-5\gamma/2}`$ is an allowed choice.
Since the mean of h for every answer is $`5u/(2z)`$, the lower
bound at the original scale becomes

```math
 1-z+u\ln z+z A_6+\frac52\gamma(u-z)\ge1-e^{-A_6}.
```

The u terms cancel, even for a line absent from the physical
prior. Using $`T_L\le1/2`$ and averaging now gives

```math
 G+.515P_*\ge\frac{398489}{400000}(.00126+.01259 T).
```

Combine this with $`G\le\Delta`$ and the six-flag clipping bound.
After eliminating $`P_*`$ the coefficient of T is still positive,
about .00000621. This gives the stated six-flag result.

## How to check the tables

Start with the order tests, `marked_orders()` in
[five.py](../checks/five.py) and `markers()` in
[six_ordered.py](../checks/six_ordered.py). For each combination
of designated indices these intersect the successful permutations
for the four answers. They check 5,823 and 5,398 designations,
respectively, with the two exceptional six-flag partitions
checked directly.

For the validity of each row see Appendix J.5–J.7 of the
[record](../paper/record.pdf). The tangent calculation gives
quadratic lower bounds in the square roots of sorted likelihoods.
Each descending vector is a nonnegative sum of indicators of
initial segments. This turns the 13 and 17 price rows into small
matrix comparisons. The interval subdivision is over possible
side totals. It leaves the likelihoods continuous. At six flags
also check that one slope works at all totals for a fixed list.

Run the following from the repository root.

```sh
python3 -IBS checks/five.py
python3 -IBS checks/six_ordered.py
python3 -IBS checks/line_controls.py
```

The first two programs use rational and integer bounds.
[The controls](../checks/line_controls.py) use rational
probabilities and numerical entropy checks for illustration.
These programs check the earlier five- and six-flag bounds.
The [missing-letter and reversal arguments](reversals.md)
complete the four-answer proof at seven through twelve.
The line prices here rely on the specified order and the four lists.
A bound on the sum of their maxima alone would leave the fifth-list
example in play.
