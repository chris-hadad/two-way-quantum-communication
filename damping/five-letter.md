# Five flags with overlapping answers

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

The [first general comparison at five](line-simplex.md) gives a
deficit above .00391497 nats for every finite first report.
The argument here gives a **larger deficit than that first
bound** under the following additional test of the likelihoods. The [later proof
using the loss](reversals.md#a-letter-that-can-be-lost) improves the
unrestricted deficit at five to more than .00515 nats.

Fix the answer s, a position i and the other four letters of the
survivor word x. This gives a **line** of five probabilities
$`b_s(x)=\Pr(S=s\mid X=x)`$. If all are zero, the line passes.
Otherwise take the arithmetic mean of just the **positive**
entries. Each positive entry must be within **5% of that mean**,
including the endpoints. Zeros can occur anywhere. Test every
line of every answer, even on words the preparation never produces.

**Theorem.** Under this condition the deficit in nats per group
of five satisfies

```math
 \Delta=5\ln(5/2)-H(X\mid E,S,R)>.0039646 .
```

A tie with three rails in either of the
[two leading rate comparisons](experiment.md#rates-and-resources)
would require $`\Delta\le5[\ln(5/2)-(5/6)\ln3]<.003903`$.

Use the [ordered experiment](experiment.md#the-experiment).
At each announced preparation allow any joint law on the word A
of five unordered pairs. Given A, independent fair coins select
the survivors X. The other endpoints form the loss E. Bob answers
from X. Alice's finite stochastic reply R uses only A and S and
gives a separating cut at every position. Both cut shapes and joint
kernels are allowed. Each kernel is complete on every input. Use
one positive square root per actual outcome and count every branch.
Complete null inputs with valid cuts. A rejected outcome can be
continued with any such cuts for the upper bound.
The loss and reply fix the survivor sides. Bob can report the sides
and Alice can then read the opposite sites, leaving pure rows with
the actual Schmidt weights. The conditional entropy in the theorem
is the repeatable yield in this order. The general channel question
remains open.

## A noisy example

Use letters modulo five. Give weight 21 to each word in
$`\{0,1,2\}^5`$ and 19 to each in $`\{2,3,4\}^5`$, with the
one common word given weight 20 in total. All other weights
are zero. Divide by 9,700 to obtain a probability distribution F.
Take $`b_s(x)=F(x-s)`$ for all 3,125 possible answers s.

There are 485 possible answers at each x, and their probabilities
sum to one by translation. On a nonzero line the positive weights
are either three equal numbers or a permutation of
$`(21,21,20,19,19)`$. The latter uses the full tolerance.
The support of a column cannot be a product across any nontrivial
split of the five positions. Before translation it contains the
all-zero and all-four words and excludes each mixture of those
two across the split.

## The same site on many lines

Why should overlapping answers cost anything? Consider an
answer supported on four letters of a line. A reply can split
them two and two, or isolate the missing letter. The probability
of isolating a particular letter **before applying the answer
likelihood** must work on every line in that direction. We will
use that probability to choose a single site, then check how often
the actual pair contains it.

Write O for the survivor side word. Given R, either E or X
determines O. Given A and R, the side word and X determine each
other. Since the reply is independent of X given A and S,

```math
 H(X\mid E,S,R)\le H(X\mid S,R)-H(O\mid S,R)
 \le H(X\mid S)-H(X\mid A,S).
```

Using $`A-X-S`$ and the fair coins gives
$`\Delta\ge D_{\rm KL}(P_X\Vert U)+I(A;S)`$, with U uniform
on words. Reorient the pairs by fresh fair coins after S,
obtaining Z. Then $`P_Z=P_X`$ and $`I(Z;S)\le I(A;S)`$.
Thus $`\Delta`$ bounds the mean divergence of $`P_{Z|S}`$
from U and hence the sum of the five marginal divergences
averaged over S.

For each i,s choose a site j and a price
$`0\le L_{is}\le L_*=.042`$. Write
$`P_{is}=\Pr(j\in A_i\mid S=s)`$ on actual answers.
The fresh letter equals j with probability $`P_{is}/2`$.
Testing its divergence with score $`-.2`$ there and zero elsewhere
gives at least $`-.1P_{is}-\ln((4+e^{-.2})/5)\ge .1(.369-P_{is})`$.
Use nonnegativity as well. For uniform i and actual S,

```math
 𝔼_{i,S} L_{iS}(.369-P_{iS})\le .084\Delta . \quad\text{(1)}
```

## The line costs

Use the [common masses on a line](dominant.md#the-same-mass-on-the-two-sides).
Put $`N=5^5`$ and $`D=N/32`$. For fixed s let $`\mu_s`$
be the reply distribution obtained using the original pair law
and Alice's kernel at s, before applying $`b_s`$. For each reply
of positive weight let Q be the corresponding conditional pair
law. Choosing survivor sides turns Q into a law of X,E in that
orientation. In its box of survivor words put

```math
 m_x=DQ_X(x),\qquad b=b_s(x),\qquad t=𝔼_Q b_s(X).
```

Use $`\psi(m)=1-m+m\ln m`$, $`\ell(b,t)=b\ln(b/t)-b+t`$ and
$`c(m,b,t)=b\psi(m)+m\ell(b,t)`$. Drop the second term at
zero mass. If t vanishes then b vanishes wherever m is positive.
The actual box mass is $`\mu_s(R)t/32`$. Expanding c on each box
and summing gives

```math
 N^{-1}\sum_{s,x}𝔼_{\mu_s} c(m_x,b,t)
 =\Delta-I(X;E\mid O,S,R)\le\Delta .
```

On a line the cut divides the five letters into two halves.
Project $`DQ`$ onto the crossing pairs at i, keeping only pair
words containing the other four fixed letters. Each letter's
incident mass is $`m_x`$. Each half therefore sums to the same
h. Let $`u_x=N\Pr(X=x)`$ in the original preparation and u be
its line mean. Each compatible pair word gives x in exactly one
orientation, so for each s separately,

```math
 𝔼_{\mu_s}m_x=u_x,\qquad 𝔼_{\mu_s}h=2.5u. \quad\text{(2)}
```

For a line through x in direction i denote h by $`h_i`$.
Some of these totals can be large. To control them redistribute
the word cost using

```math
 H_0=19.54,\quad \rho=.87,\quad V=4.8,\qquad
 T_{xi}=\big[(h_i-m_x)/H_0-1\big]\,
       {\bf1}_{m_x\le2}\,[\rho b-Vt]_+ .
```

The five box lines meet only at x. Thus
$`\sum_i(h_i-m_x)\le D-m_x\le5H_0`$. The last two factors of T
are the same for all five directions. Adding $`\gamma T_{xi}`$
to c with $`\gamma=.75`$ cannot increase the directional mean.

Take one scale $`.92\le z\le1.10`$ for a whole line, to be
chosen below. Divide its vertex and edge masses by z, writing
$`m'_x,m'_{xy}`$ for the results and $`s'=h/z`$ for the new
half total. For each answer with positive line sum $`b_+`$ use
$`\beta_x=b_s(x)/b_+`$ and $`t'=t/b_+`$ on each half. Put

```math
 \begin{aligned}
 g&=\sum_{x\ {\rm on\ line}}\left[c(m'_x,\beta_x,t')+
                    T_{xi}/(z b_+)\right],\\
 M&=\sum_x m'_x\beta_x,\qquad
 d_j=\sum_{y\ne j}m'_{jy}(\beta_j+\beta_y).
 \end{aligned}
```

With weights $`z b_+/5`$ summed over answers and averaged over
uniform lines and replies under $`\mu_s`$, M counts actual
probability and $`d_j`$ counts actual pair incidence at j.
Indeed the divisors cancel, leaving the original pair law times
the two kernels divided by 32.

Write $`a_x=u_x/z`$, $`\bar a=u/z`$,
$`D_a=\sum_x\psi(a_x)/5`$ and $`\theta=1-\gamma`$.
On this line the mean of $`c+\gamma T`$ over the five letters,
summed over answers with their own reply averages, is at least

```math
 1-z+u\ln z+
 z\sum_s(b_+/5)\left[\gamma𝔼_{\mu_s}g+\theta D_a\right]. \quad\text{(3)}
```

Expand $`\psi(m)=z\psi(m/z)+1-z+m\ln z`$. On the $`\theta`$
share use Jensen with (2) and completeness of the answers.
A zero line sum drops just a nonnegative mass times t.

## Choosing the prices

For each i,s let $`\pi`$ be the greatest probability under
$`\mu_s`$ of isolating a single site at i. Choose a maximizing
site j. Use either row at a shared boundary.

| Range of $`\pi`$ | L | Cases | Lower bound in (4) |
|---|---:|---:|---:|
| 0 to .095 | 0 | 132 | .00441468 |
| .095 to .104 | .002 | 266 | .00433858 |
| .104 to .126 | .009 | 266 | .00452465 |
| .126 to .160 | .022 | 266 | .00510760 |
| .160 to 1 | .042 | 266 | .00430696 |

Call a positive letter active. When L is zero, use an inactive
j on each line where one exists. Its probability of isolation
is bounded by the same upper endpoint and (1) uses no charge
there. Otherwise keep the same j on every line. The table `BANDS` in the
[verifier](../checks/five_letter.py) supplies three coefficients
$`p,w,r`$ from the row, the active count n and whether j is
active. Here n counts letters on the line. The coefficients
have $`w\ge0`$, with $`w=0`$ and $`r\ge0`$ whenever L is zero.

Let I indicate that this reply isolates j. Use the upper
endpoint $`\pi_*`$ of the range if $`r\ge0`$ and the lower
otherwise. Thus $`𝔼_{\mu_s} r(I-\pi_*)\le0`$.
Put $`q=-.015`$, $`\sigma=\theta\ln[(4+e^{5w/\theta})/5]`$.
The local claim for every cut and set of edge masses is

```math
 \gamma g+L(.369 M-d_j)+q(M-1)+p(s'-2.5)
 +w m'_j-\sigma+r(I-\pi_*)\ge f,\qquad f=.0043069. \quad\text{(4)}
```

Here is how the claim closes the proof. The divergence bound
on the five normalized masses gives
$`\theta D_a\ge w a_j-\sigma\bar a`$. Indeed use the score
$`5w/\theta`$ at j and retain $`\psi(\bar a)\ge0`$. The
inequality also holds at zero mean. Let C be the average of
$`q+2.5p+\sigma`$ with weights $`b_+/5`$ across the answers.
Average (4) using (2) and insert it in (3), adding the physical
charge $`L(.369 M-d_j)`$ with weights $`z b_+/5`$. The mean of
$`s'`$ is $`2.5u/z`$ for every answer. The weighted sum of
the reply means of M is u, by (2) and completeness. The result
is at least

```math
 1-z+u\ln z+zf+(z-u)C.
```

Take $`z=e^C`$. The verifier checks the scale range even for
each individual exponent. The last display becomes
$`1-z+zf+z\ln z\ge1-e^{-f}`$. Averaging all lines and using (1)
now gives $`1.084\Delta\ge1-e^{-.0043069}`$, as required.

## Verifying one line

We give the reductions for (4). They leave only a one-variable
minimum in each of the cases counted above. The two halves have
a common mass total and can have different parameters $`t'`$.
A half with no active letters can drop its nonnegative cost.

### A floor for large totals and small box means

If $`h\ge H_0`$, use a floor on both halves. Below $`H_0`$
use it on a half if any letter there has
$`m_x\le2`$ and $`\rho\beta_x>Vt'`$. Call the other halves
ordinary. For a half with a floor, the bound after paying its
M and incidence contributions is at least

```math
 \gamma\left(\sum_{\rm half}\beta_x\right)
                  (1-\rho/.92+\rho s'/H_0). \quad\text{(5)}
```

We allow a deduction of $`2L_*-q`$ per unit of $`m'_x\beta_x`$.
Usually each endpoint pays only for its own likelihood.
One case needs care. If j is active on a floor and the other
half is ordinary, the floor pays for **both endpoints** of
every edge from j. On each such edge the opposite likelihood is
at most $`1.05/.95`$ times that at j. The total deduction at j
per unit is therefore at most
$`-q+L(1-.369+1.05/.95)\le 2L_*-q`$.
This leaves $`w m'_j`$ available.

To prove the floor, take one positive entry B of $`\beta`$,
write $`m=m_x`$, $`m'=m/z`$ and put
$`\eta=(2L_*-q)/\gamma+\rho/H_0`$, $`U_0=e^{1+\eta}`$.
The last summand of $`\eta`$ pays for the subtraction involving
$`m/H_0`$ in T. Minimizing in $`m'`$ gives

```math
 c(m',B,t')-\eta m'B\ge B+m't'-U_0t'.
```

A zero letter contributes $`m't'`$. Below $`H_0`$ the remaining
coefficient $`(h/H_0-1)/z`$ of the positive part is negative,
so dropping the indicator gives a lower bound. The mark on at
least one letter implies $`Vt'\le\rho B_{\max}`$ and hence
$`\min(\rho B,Vt')\ge Vt'(.95/1.05)`$ on each positive letter.
With K active letters on this half the residual coefficient of
$`t'`$ per active letter is at least

```math
 s'/K-U_0+(1/z-s'/H_0)V(.95/1.05)\ge0 .
```

Check the two endpoints $`h=0,H_0`$ using $`z\le1.10`$ and
$`K\le4`$. This gives (5). A marked singleton here has
$`s'\le 2/.92`$.

Above or at $`H_0`$, divide the total $`s't'`$ equally among
the active letters. For $`m\le2`$ use
$`[\rho B-Vt']_+\ge \rho B-Vt'`$. The remaining coefficient
$`s'/K-U_0-(h/H_0-1)V/z`$ is nonnegative since $`4V\le H_0`$
and the endpoint at $`H_0`$ suffices. At $`m>2`$, minimize
directly in $`t'`$ after dividing its linear term. This gives
at least $`B[1+m'(\ln(s'/K)-1-\eta)]`$. It suffices that

```math
 2[\ln(h/(4\cdot1.10))-1-\eta]\ge \rho(h/H_0-1).
```

The verifier checks $`H_0,D`$ and concavity covers the interval.
Finally, if F active letters use a floor, their total likelihood
is at least $`[F-.05\min(F,n-F)]/n`$ by bounding both their
own entries and the complementary ones. Use this in (5).

### Ordinary halves and the four corners

Call the half containing j the first. Let its size be d and
the active counts on the two halves be k and l, with
$`k+l=n`$. Let y and v be the fractions of each half's mass
on its active letters. Each ranges over $`[0,1]`$, fixed at
one on a fully active half and zero on an empty one.

For an ordinary half, minimize its c sum over $`t'`$ at the
mass-weighted mean likelihood. The second term then gives
a Jensen gap for $`B\ln B`$. Clipping the likelihoods at
$`.95/n`$ can only reduce that gap. As the cap increases,
the derivative between knots is the mass above the cap
times the log ratio of cap to clipped mean. The first term
$`B\psi(m')`$ is monotone too.

Write $`A=.95\gamma`$, $`a_0=q+.369L`$,
$`u_0=a_0-.05|a_0|`$ and $`\lambda=1.05L`$.
On the first ordinary half let P be the distribution of mass
among its active letters. The clipped c contribution times
$`\gamma`$, plus its $`a_0 M`$ term, is bounded below by

```math
 \frac{Ak}{n}+\frac{s'y}{n}
       [A(\ln s'-1-H(P))+u_0].
```

Use the continuous limit at zero mass. The other half uses l,v.
To include $`w m'_j-Ld_j`$, make these adjustments.

* For an active j on an ordinary half the adverse incidence is
  at most $`\lambda(1+{\bf1}_{l>0})m'_j/n`$ in magnitude.
  Include $`w m'_j`$ and minimize over P by the Gibbs formula.
  This replaces $`H(P)`$ by
  $`\ln[k-1+\exp((\lambda(1+{\bf1}_{l>0})-nw)/A)]`$.
  An active j on a floor has already paid for the opposite
  incidence. Drop any unneeded nonnegative mass price.
  All other ordinary entropies use the log of the active count.
* For absent j with $`d=1`$ keep $`w s'`$. Subtract
  $`\lambda s'v/n`$ if the other half is ordinary.
  For absent j with $`d>1`$ and two ordinary halves, use the
  lower bound
  $`(s'/n)\min(0,nw-\lambda)\min(1-y,v)`$.
  Indeed the edge mass from j to active letters is at most
  $`\min(m'_j,s'v)`$ and $`m'_j\le s'(1-y)`$.
  If the first half uses a floor, replace the last minimum
  by v. If the second uses a floor, it pays for that incident
  mass and no further subtraction is needed.

At fixed $`s'`$ the bound is affine on the two triangles divided
by $`y+v=1`$. Their vertices are the four corners. The same
reduction works with a fraction fixed, or just one ordinary
half. The verifier also uses a sharper estimate at some corners,
as follows.

### Retaining the actual likelihood

Before clipping, fix the mass distribution P on the active
letters of an ordinary half. Write $`T=\sum_i P_i\beta_i`$
and $`V_i=P_i\beta_i/T`$ there. With linear charges
$`a_i m'_i\beta_i`$ and positive-letter likelihood sum B,
minimizing over $`t'`$ gives

```math
 \gamma B+s'yT
   [\gamma(\ln s'-1-H(V))+\textstyle\sum_i V_i a_i].
```

This is already affine in y. Thus we may take corners first,
keeping P fixed, and use different bounds at different corners.
The expression is at least $`\gamma B-s'yP_*`$ if

```math
 \sum_{i\ {\rm active\ here}}
    \exp(1-a_i/\gamma-P_*/(\gamma\beta_i))\le s'. \quad\text{(6)}
```

Apply log-sum with $`\sum V_i/\beta_i=1/T`$.
The improvements use only ordinary halves, absent j and
corners with fraction one on every half having active letters.

* For four active letters use the split two and two, or all
  four opposite the singleton j. For two active letters in
  the highest price range use any unsplit placement. Let t
  be the common positive count on a half that has active
  letters. Work on $`3/4\le s'/t\le7/5`$ in the four-letter
  cases and $`4/5\le s'/t\le5/4`$ in the two-letter cases.
* When j shares a half with active letters, its mass is zero
  at this corner. Take $`a_i=a_0`$. Opposite the singleton j
  the incidence is exactly M, so take $`a_i=a_0-L`$ and keep
  $`ws'`$. The one remaining placement is treated below.

For a common charge a, take
$`b_0=1-\ln(s'/t)-a/\gamma`$ and $`P_*=\gamma B b_0/t`$.
After dividing the exponentials in (6) by $`s'/t`$ they become
$`\exp(b_0(1-1/x))`$ at $`x=t\beta_i/B`$. Their mean is at
most one by concavity. Indeed $`0< b_0<2(.95/1.05)\le2x`$
and the x values have mean one. The B values sum to one
over these halves.

For two letters opposite a nonsingleton containing j,
$`w=L/2`$. Each edge mass from an active letter to j is at
most that letter's incident mass. Hence

```math
 w m'_j-Ld_j\ge\sum_{i\ {\rm active}}m'_i\min(0,w-L\beta_i).
```

This linear bound works at every fraction. Use
$`a_i=a_0+\min(0,w/\beta_i-L)`$, $`t=2`$, and define
$`b_0`$ with $`a=a_0`$. Take $`P_*=\gamma(b_0+c_*)/2`$
with $`c_*=.00045`$. The likelihoods are $`(1\pm x)/2`$
for $`0\le x\le.05`$. Thus (6) asks that the mean of the
exponentials of

```math
 A_1=\frac{(b_0+.056)x-c_*}{1+x},\qquad
 A_2=\frac{-b_0x-c_*}{1-x}
```

be at most one. The log mean is bounded by
$`(A_1+A_2)/2+(A_1-A_2)^2/8`$ since
$`\ln\cosh y\le y^2/2`$. Multiplying by $`1-x^2`$ and
expanding bounds the result above by $`.028x-Cx^2-c_*`$, where

```math
 C=b_0+.028-\frac{(2b_0+.056+2c_*)^2}{8(1-.05^2)}.
```

This concave function exceeds .464 at both endpoints of
$`.77\le b_0\le1.23`$, which contains the required range.
Since $`.028^2<4(.464)c_*`$, the quadratic is negative.

## Reproducing the comparison

Run the [standalone verifier](../checks/five_letter.py) from
the repository root with

```
python3 -BS checks/five_letter.py
```

Each row tests all possible half sizes and active counts, using
zero and one for the ordinary fractions and a separate choice
for a floor. The upper limit on $`s'`$ is $`D/.92`$ when every
active letter uses a floor. Otherwise it is $`H_0/.92`$, reduced
to $`2/.92`$ if a singleton uses a floor. The sharper central
intervals use (6), with the clipping calculation on both
exteriors. Each expression is affine or has the form

```math
 c+g s'+s'[a(\ln s'-1)-\zeta],\qquad a>0 .
```

Use the unrestricted minimum at $`\exp((\zeta-g)/a)`$, or an
endpoint if the derivative certifies it. The program uses exact
fractions. It bounds exponentials of arguments of magnitude below
eight by the degree-60 Taylor sum plus $`10^{-24}`$ and logarithms
by the odd series through degree 53 in $`(x-1)/(x+1)`$ after binary
reduction to $`[1,2]`$. The geometric tail bounds are checked.
Both upper estimates round up to units of $`10^{-18}`$.
An allowance of $`10^{-17}`$ covers the reverse bounds, including
the composition in $`\sigma`$ since that log has argument at
least one. The 1,196 cases give the table above and verify the
strict numerical comparison with three rails.
