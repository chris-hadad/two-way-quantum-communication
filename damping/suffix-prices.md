# How the first six pairs pay for the last 27

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

Two constant lists expose the difficulty at 33 flags. We have
a budget of .021712176 for a sum of two price products.
On one list the first product must get less than 58 percent.
On another it must get more than 63 percent. Each list is
constant, so even its first entry distinguishes it from the other.

This suggests giving the proof a choice after seeing a few entries.
We first bound the cost of **every continuation** of a prefix.
Only then do we average over prefixes. Six positions suffice, provided
we also use the probabilities of the one or two supported names
on the smaller side of a cut. In the physical experiment neither laboratory makes an
extra measurement or receives a prefix.

Here is the resulting bound at $`n=33`$ in nats.

```math
 \Delta=33\ln(5/2)-H(X\mid E,S,R)
       \ge .112624769-.021712176J,\qquad
 J=\sum_s\max_x b_s(x).
```

At $`J=4`$ the excess over $`33(.000781)`$ is .000003065.
Even at $`J=4.0001`$ it is .0000008937824. Thus four answers
cannot tie the leading rate of three rails. See the
[four-answer overview](four-answers.md) and Appendix K of
[version 3.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/734e1951a11ec65861400a1bfca82bfb5b523a2b/paper/one-bit.pdf).

## Which law gives the price its meaning?

Use the [ordered experiment](counted.md#what-each-lab-can-do)
with an arbitrary joint law p of unordered pairs A. Conditional
on A the orientations are independent and fair, with survivor X
and loss E. Bob's likelihoods $`b_s(X)`$ for the finite report S
sum to one on every word, including unused words. Alice makes
one joint reply R from A and S, unchanged under reversals at
fixed A and S. Allow both shapes of separating cut, complete all
unused inputs, keep all probabilities and take one positive square
root per actual outcome.

For each possible answer s, draw a reply r with probability
$`\mu_s(r)=\sum_a p(a)q_s(r\mid a)`$, before applying Bob's
likelihood. Given that reply at positive mass use

```math
                  Q(a)=p(a)q_s(r\mid a)/\mu_s(r).
```

The [loss forecast](long-flags.md) and the
[signed score](signed-tail.md#the-score-before-taking-absolute-values)
apply with $`c=.112624769`$, $`\lambda=.956592234`$ and
$`k_j=2j`$ for $`0\le j\le36`$. The integer arrays A and B in the
[coefficient and witness file](../checks/adaptive33.json) give
the coefficients $`a_j=A_j/10^9`$ and $`b_j=B_j/10^9`$ for the
cosines and sines. On each of the 32 active indices take

```math
 h_j=(\lfloor\sqrt{A_j^2+B_j^2}\rfloor+1)/10^9 .
```

The [checker](../checks/adaptive33.py) verifies positivity
on the entire circle by the tangent half-angle substitution
and the scalar inequality by chord bounds and the two tails.
This permits the likelihood replacement. It remains to bound
a mean under Q separately at every such reply.

At each position sort the reciprocal endpoint probabilities
given the preceding pairs as $`v\ge w\ge1`$. Write
$`t=e^z=\sqrt{v/w}`$, $`M=(1+t)\sqrt{w/10}`$ and

```math
             H_{2j}(z)^2=1-\frac{2t}{(1+t)^2}(1-\cos(2jz)).
```

After averaging orientations the required bound is

```math
 \mathrm{𝔼}_Q\left[\sum_j h_j\prod_{i=1}^{33}M_iH_{2j}(z_i)\right]
       \le F+G,\qquad F=.012269854,\quad G=.009442322 .
```

The sum of reply probabilities is one at each s. Summing the
report maxima then gives the claimed $`c-J(F+G)`$.

## A correction paid by the other name

Before sorting, call the reciprocal on the larger side $`a`$ and
the one on the smaller side $`u`$. Use two nonnegative prices,

```math
 W_1=\frac12+\frac{a+u}{10},
 \qquad
 W_7=\frac12+\frac{a+7u}{34}
       +\frac4{25}(5/4-u)_+-\frac1{25}(u-5)_+ .
```

The last two terms change how much the second price can pay
on a given pair. Suppose the two smaller-side names occur with
probabilities .9 and .1. On the common name $`u=10/9`$ and the
change is $`1/45`$. On the rare name $`u=10`$ and the change is
$`-1/5`$. These two amounts have mean zero.

For any two positive probabilities p and $`1-p`$ this same
cancellation follows from

```math
             4((5/4)p-1)_+=(1-5(1-p))_+
```

and the identity with the probabilities interchanged. The
conditional mean of each reciprocal counts the supported names
on its side. Thus the two prices have
conditional means at most one with two supported names on the
smaller side. With just one, $`u=1`$ and the extra $`1/25`$ fits
even with four names opposite it, since
$`1/2+(4+7)/34+1/25 < 1`$.

For fixed $`a+u`$ the second price increases with u because
$`6/34>4/25`$. Taking $`u=w`$ gives a lower bound. Now divide
by M. For $`w>5`$ the second ratio is proportional at fixed t to

```math
        \frac{.7+((t^2+7)/34-.04)w}{\sqrt w}.
```

It increases there since $`5(8/34-.04)>.7`$. The first ratio
also increases there. Thus we may cap w at five **after dividing**.
Put $`w_*=\min(w,5)`$, $`M_*=(1+t)\sqrt{w_*/10}`$. The two
normalized lower prices are

```math
 P_1=\frac{1+(t^2+1)w_*/5}{2M_*},
 \quad P_7=\frac{1+(t^2+7)w_*/17+.32(5/4-w_*)_+}{2M_*}.
```

In particular $`M P_d\le W_d`$ for the **original** M. Each
product of successive copies of one W has conditional mean at
most one given any preceding pairs. We will use that fact twice.

## Choosing a mixture without seeing the continuation

For any list I write $`H_{2j}[I]`$ and $`P_d[I]`$ for the
corresponding products. List entries are $`(z,w)`$ with
$`z\ge0,w\ge1`$. Given a nonnegative vector x, let $`U(x)`$
be the least $`f+g`$ over nonnegative f and g satisfying

```math
           \sum_j x_j H_{2j}[B]\le f P_1[B]+g P_7[B]
```

for **every** list B of length 27. The prices are bounded away
from zero, so a finite payment exists. The constraints are
closed and we can minimize on a bounded sublevel set. Increasing
any coordinate of x can only increase the minimum or leave it
unchanged. Scaling or adding feasible payments shows that U is
positively homogeneous and subadditive, hence convex.

For every six-entry list I the second comparison is

```math
       U\big((h_j H_{2j}[I])_j\big)\le F P_1[I]+G P_7[I].
```

Fix the first six actual pairs. Their angular products are
now known, so choose a minimizing f and g for the displayed
vector. Multiply the inequality on B by the last 27 factors M
and average under Q conditional on the first six pairs. Each
term on the right costs at most its coefficient. This step
works because f and g are fixed **before** averaging any of
the remaining pairs.

The cost is now at most $`U((h_j H_{2j}[I])_j)`$. Apply the
six-entry comparison, restore the first six factors M and
average over the prefix. The resulting bound is $`F+G`$.
No independence among pairs under Q was used.

## How to check infinitely many continuations

Use the [endpoint reduction](signed-tail.md#why-the-finite-checks-cover-every-list)
at both stages. Keep the same w in both prices when replacing
one contrast by weighted endpoints. The correction in the
numerator is constant in z for fixed w. The second log
derivative bound for the price still holds, and
$`t^2+2t>33`$ suffices for increasing prices beyond $`z=2`$.
After division by the first price product and fixing the
weighted sum of log price ratios, the new left side at six
is U applied to coordinatewise convex functions. This is
convex by monotonicity and convexity of U. Hence two entries
still suffice, with real multiplicities totaling six or 27.

Use the [common-scale comparison](signed-tail.md#at-34-both-prices-see-the-same-pair)
with exponents $`r=i/128`$ for $`0\le i\le128`$. Minimize once
on each of the bands $`[1,5/4]`$ and $`[5/4,5]`$, taking the
smaller bound. In the lower band the second numerator is
$`1.4(1+\beta w)`$ with
$`\beta=((t^2+7)/17-.32)/1.4`$. Use this coefficient in the
same quadratic root test, retaining the factor 1.4.

If one exponent works at both ends of a multiplicity segment,
divide each angular coordinate by that geometric lower bound.
The ratios interpolate geometrically and are bounded above by
their arithmetic interpolants. Monotonicity and convexity of U
give the comparison on the segment. The common exponent here
bounds the **prefix** price. The suffix mixtures proving the two
endpoint bounds on U may differ.

The [witness file](../checks/adaptive33.json) makes this practical.

* Each of the 468 rows of `profiles` gives an integer t and a
  vector v. Test the 27-entry comparison for $`x=v/10^9`$ with
  $`f=t/2^{17},\ g=1-f`$. Each success proves $`U(x)\le1`$.
  The separate subdivisions cover 1,664,133 endpoint pairs in
  total. An untried exponent can be given lower bound zero.
* At a prefix endpoint or midpoint let p be the largest computed
  lower bound on the prefix price over the exponents. A stored
  positive combination of the accepted vectors must dominate
  the angular vector divided by p, coordinate by coordinate.
  Divide the stored combination weights by $`10^9`$. If the
  resulting coefficients sum to s, the cost is at most $`p s`$
  by subadditivity and homogeneity. Keep every exponent
  whose lower bound pays that amount.
* Check all 109 prefix endpoints and 5,886 distinct pairs.
  Where the two ends share no passing exponent, test the midpoint
  by outward square roots and recurse. Exactly 5,341 midpoint
  witnesses are used. Reordering endpoints must also reorder
  their sets of passing exponents. The sixth suffix profile
  includes a test that requires finer subdivision in both orders.

For example, the first entry of `endpoints` uses just row 31 of
`profiles`, counting from zero, with coefficient .997776771.
This row has $`f=58866/131072`$ and first coordinate .429394986
after scaling. At the left end of the first grid interval
$`[0,1/256]`$, the prefix exponent $`57/128`$ gives a lower
payment above .02778022014. For the zero frequency all angular
factors are one, so the first coordinate test reduces to

```math
 .011902167 < .02778022014(.997776771)(.429394986).
```

The difference is less than $`4\cdot10^{-11}`$. The integer
check uses the full precision of the payment and tests all 32
coordinates with this same coefficient.

## Applying the choice to 27 through 32 flags

The prefix comparison covers every list. Begin it with
$`33-n`$ copies of $`(0,w)`$, keeping all 27 suffix positions
for actual pairs. For example, at 27 take six copies with
$`w=2.28`$. All angular products in the prefix equal one. Thus
a single choice of f and g for the suffix suffices with cost
at most

```math
 F P_1(0,2.28)^6+G P_7(0,2.28)^6
      \le .027780656112 .
```

This gives $`\Delta>27(.000781)`$ at $`J=3.295`$ with more than
.000000507 nats to spare. The inserted entries contribute only
to this price bound. At 28 through 32 the choice can use the
first $`n-27`$ actual pairs. See the
[shortened comparisons](signed-tail.md#shortening-without-adding-flags)
for every scale and bound on J.

## Three ways the argument can fail

The [controls](../checks/adaptive_controls.py) distinguish two
failures on lists from a limitation on a physical input.

**A single fixed split.** For the two lists at the start, take
33 copies of $`(11796,133694)/65536`$ or 33 copies of
$`(16056,125829)/65536`$ as $`(z,w)`$. Both use scales in the
band with zero correction. The first requires a share below
.58 for the first price, the second above .63. To check this,
compare the angular sum with the mixed price at those shares.
On the first list the first price is smaller, so increasing
its share only hurts. On the second list it is larger. This
rules out one fixed mixture at this score and total budget.

**Removing the correction.** Keep the adaptive choice and the
same prefix coefficients. Divide all four pairs below by 65,536.
Use three copies each of $`(344,154930)`$ and $`(51430,66471)`$
in the prefix. Give $`(333,155225)`$ suffix weight $`20+155/512`$
and $`(51418,66108)`$ the rest of the weight to 27. The angular
sum exceeds 1.0002 times the prefix budget times the larger suffix
product. Even assigning the whole budget to that product would
fail this **real-multiplicity** comparison. Only the relaxation
uses fractional counts.

**Reusing the cosine coefficients at 32.** On the actual uniform
independent law crossing a three-by-two cut at each site we have
$`v=3,w=2`$. Keep the even part $`A(x)=\sum_j a_j\cos(jx)`$ of
the score at 33, allowing a nonnegative rescaling s and any sine
terms. Any uniform upper bound based on the absolute harmonic
sum costs at least $`sV_n`$ on this input, where

```math
 V_n=\sum_j |a_j|
 \left(\frac{5+2\sqrt6\cos(j\ln(3/2))}{10}\right)^{n/2}.
```

Average the scalar inequalities at x and $`-x`$ in proportions
$`1:e^x`$. Both the exponential moment term and all sines cancel.
Even with a new multiplier and scalar constant this gives

```math
 c'\le x\tanh(x/2)+\frac{2s A(x)}{e^{x/2}+e^{-x/2}} .
```

At $`x=2^{-12}\lfloor2^{12}\sqrt{.00154n}\rfloor`$ the checker
finds $`2A(x)/(e^{x/2}+e^{-x/2}) < 4V_n`$ for every length
1–32. Thus $`c'-4sV_n < x^2/2\le.000770n`$. This obstruction
concerns this even part and charging an absolute sum four times.
The [shortened comparison](signed-tail.md#shortening-without-adding-flags)
still works for $`J\le3.889`$ at 32. The [shared orientation comparison](competing-answers.md) covers
four answers from 22. The [shorter proof](shared-edges.md)
extends that range down to 13. The [proofs at seven through
twelve](reversals.md) complete the four-answer comparison.

Run from the repository root with assertions enabled. Keep
`adaptive33.json` beside the [proof program](../checks/adaptive33.py).
The [last check](../checks/answer_lengths.py) uses the proved
constants for the earlier comparisons across lengths.

```sh
python3 -BS checks/adaptive33.py
python3 -BS checks/adaptive_controls.py
python3 -BS checks/answer_lengths.py
```
