# A grid with one word missing

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

Can a reply that preserves a flat grid of sixteen survivor words
also produce a copy with one word missing? On the
[biased cycle](biased-cycle.md) the answer is yes. The harder
part is keeping the advantage over a bit when **every orientation**
of the changed pairs is charged. The modified protocol earns
**3.50924434 ebits** per collected triple on repetition. The best
bit on the same preparation earns **3.50314261**. All logarithms
here are base two.

[The construction](#the-construction) ·
[Timing and mergers](#timing-and-mergers) ·
[Silence](#silence) ·
[Deterministic answers](#deterministic-answers) ·
[Erased labels](#erased-labels) ·
[Costs](#costs) · [Reproduction](#reproduction)

## The construction

Use $`p=2/3`$ on the first two flags and the independent third
pair across $`01\mid234`$. Here digits denote **site names**.
Start with the optimal three-answer rule. At answer 0, the cuts
isolating $`23,4,01`$ respectively and the lost word $`143`$
leave a flat grid

```math
 G=\{2,3\}\times\{0,1,2,3\}\times\{0,1\}.
```

The optimum already has flat rows of rank 15. Those use five
choices for the first two positions and three for the last.
To delete a word from this particular grid, make two changes.

1. On survivor $`444`$ alone, Bob replaces his three probabilities
   $`(100,100,200)/400`$ by $`(100,101,199)/400`$.
2. Form a list of fifteen pair words by pairing $`042`$ coordinate
   by coordinate with every $`x\in G`$ except $`200`$. On answer
   0 and a listed pair word, Alice isolates $`0,4,01`$ with
   probability $`1/50`$. Otherwise she keeps the original cuts.

For instance $`201`$ puts $`(02,04,12)`$ on Alice's list.
She uses the changed reply law on that word for **all eight**
orientations at answer 0. She never tests the actual loss. Use one
square root per announced outcome and complete unused inputs by
isolating the lesser endpoint of each pair.

At loss $`042`$ the new reply leaves exactly $`G\setminus\{200\}`$
with equal weights. The original grid at loss $`143`$ stays intact.
To check both statements directly, a supported word of cyclic
weight $`j=2,1`$ and name multiplicity N on its first two positions
has mass $`(8j/N)/432`$. Multiply by $`1/8`$ for orientation and
by the answer and reply probabilities, using denominators 400 and
10,000. Group survivors by answer, actual cuts and actual loss.
The common denominator is **13,824,000,000**.

| Rank on the new reply | 1 | 2 | 3 | 4 | 7 | 8 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Numerator | 960,000 | 880,000 | 200,000 | 720,000 | 720,000 | 800,000 | 600,000 |

Only 600,000 of the 4,880,000 units on this reply give the intended
deletion. Its probability on the whole triple is $`1/23040`$.
Summing the actual conditional entropies gives the following account.

| Answer | Probability numerator | Contribution in ebits |
| --- | ---: | ---: |
| 0 | 4,608,000,000 | 1.224832692617 |
| 1 | 4,608,480,000 | 1.225644158333 |
| 2 | 4,607,520,000 | 1.058767487711 |

The original optimum has 4,320 positive histories on 420 pure
labels. The modification has 4,410 on 452. Here are all their rank
masses in units of $`1/345600`$. The flat columns are subsets of the
respective totals. Unequal weights earn their own entropy.

| Rank | Original | Original flat | Modified | Modified flat |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 24 | 24 |
| 2 | 0 | 0 | 22 | 22 |
| 3 | 0 | 0 | 5 | 0 |
| 4 | 28,800 | 28,800 | 28,802 | 27,200 |
| 6 | 50,400 | 28,800 | 50,377 | 24,000 |
| 7 | 0 | 0 | 18 | 7 |
| 8 | 14,400 | 14,400 | 14,420 | 14,408 |
| 9 | 21,600 | 0 | 21,605 | 0 |
| 10 | 21,600 | 12,000 | 21,600 | 12,000 |
| 12 | 36,000 | 14,400 | 36,000 | 14,400 |
| 15 | 21,600 | 12,000 | 21,603 | 15 |
| 16 | 21,600 | 9,600 | 21,585 | 8,800 |
| 18 | 21,600 | 0 | 21,600 | 0 |
| 20 | 43,200 | 0 | 43,177 | 0 |
| 24 | 21,600 | 9,600 | 21,585 | 7,200 |
| 30 | 43,200 | 0 | 43,177 | 0 |

**Full support.** Mix the modified preparation, first likelihood and
reply kernel separately with uniform alternatives of weight
$`\epsilon=10^{-5}`$. Use all 1,000 pair words, three answers and
$`8^3`$ legal replies at each pair word. Implement the resulting
kernels without keeping a mixture indicator. By concavity of conditional
entropy in each mixture the new yield is at least
$`(1-\epsilon)^3Y_{\mathrm{modified}}>3.50913906`$.
For any bit, conditioning on the prior mixture indicator and then
restoring it costs at most $`h_2(\epsilon)`$. Each loss excludes a
name at each position, so the other component earns at most six bits.
Thus the new binary optimum is at most

```math
 (1-\epsilon)Y_2+6\epsilon+h_2(\epsilon)<3.50334811 ,
```

where $`Y_2`$ includes the third flag on the original input. More
than .0057 ebit survives. The exact deletion uses the sparse rule.

## Timing and mergers

Return to the **unmodified** input and likelihoods. Alongside the
noisy three-answer rule use the sharp test below, indexed by the
first two survivor **colors**.

```math
 \begin{pmatrix}
 0&1&0\\
 1&2&2\\
 0&2&2
 \end{pmatrix}
```

In each row the first measurement is compulsory. **Early** means
Alice optimizes one reply law common to all answers. **Late** means
she reoptimizes separately at each visible answer. Retaining i
distinguishes i from the other two labels. A **merger** adds their
likelihoods before taking one square root. **Erasure** measures
the fine labels and discards the distinction inside the group before
Alice learns the visible answer.

| Bob's rule | Early | Late |
| --- | ---: | ---: |
| Silence | 3.35538854 | 3.35538854 |
| Sharp | 3.08496250 | 3.31453646 |
| Sharp merger retaining 0 | 3.15690946 | 3.38648342 |
| Sharp merger retaining 1 | 3.30995876 | 3.38648342 |
| Sharp merger retaining 2 | 3.09486062 | 3.38648342 |
| Sharp erasure retaining 0 | 3.08496250 | 3.23801181 |
| Sharp erasure retaining 1 | 3.08496250 | 3.16148715 |
| Sharp erasure retaining 2 | 3.08496250 | 3.23801181 |
| Sharp erasure of all labels | 3.08496250 | 3.08496250 |
| Noisy | 3.22017552 | 3.50995129 |
| Noisy merger retaining any one | 3.30307910 | 3.40721208 |
| Noisy erasure retaining any one | 3.14003222 | 3.27759191 |
| Noisy erasure of all labels | 3.05453393 | 3.05453393 |
| Fixed [optimal late bit](biased-cycle.md#the-two-measurements) | 3.21523905 | 3.50314261 |

These are bounded optima rounded to eight places. The sharp test
gains from waiting but loses even to silence. Each of its coherent
mergers attains the deterministic optimum. Every merger of the
noisy test loses to the redesigned bit. With a free early test,
silence is optimal since dropping the report from the conditional
entropy leaves Alice's cut law unchanged.

The modified measurement depends on actual names and the third
survivor. For it the early optimum is at most silence, and the late
optimum lies between the achieved value and the unrestricted
3.50995129 rounded above. Any coherent binary merger obeys the bit
bound. It can also simulate a read-and-erase version by applying
the conditional fine measurement locally and discarding its result.

## Silence

Here is the exact early benchmark. Use the color notation and
homogeneous entropy h of [the row calculation](biased-cycle.md#the-optimum-with-any-number-of-answers).
Set

```math
 g(x)=h(x,1-x)+1-x+h(2x,1-x).
```

At $`p=2/3`$ the best silent color yield is $`g(1/3)/4`$.
To verify this, first average Alice's rule over permutations of
the three indices in the row formulas, keeping both signs fixed.
Concavity permits this since the likelihoods are all one.
Now each sign has a common v, a common z and two equal w choices.
Move the z mass equally to the two w choices. The internal pairs
stay balanced so their gain equals the moved mass, at least the
diagonal-cut payment lost. The other terms can only increase.

For sign $`\sigma`$ put $`u=p_\sigma v^\sigma`$ and
$`w=p_{-\sigma}(1-v^{-\sigma})/2`$. Let $`t_\sigma=u+2w`$
and $`x_\sigma=u/t_\sigma`$, ignoring zero totals. The row formulas
give $`4F=\sum_\sigma t_\sigma g(x_\sigma)`$, with
$`t_++t_-=1`$ and $`p=t_+x_++t_-(1-x_-)`$.

Let $`x_0`$ be the root of $`(1-x)^2(1+x)=8x^3`$ in
$`(1/3,1/2)`$. The derivative
$`g'(x)=\log((1-x)^2(1+x)/(8x^3))`$ decreases through zero there.
On $`[0,1/2]`$ we have $`g(x)\ge g(1-x)`$. Their difference is
concave there since its derivative
$`\log((1+x)(2-x)/(64x(1-x)))`$ decreases, and the endpoint
values are one and zero. Thus the concave majorant
$`g(\min(x,1-x,x_0))`$ bounds the mixture by $`g(1/3)`$.
Take $`v^-=1,\ v^+=0`$ for equality.

## Deterministic answers

Fix a name table and the third orientation as in
[the reduction](biased-cycle.md#what-the-names-and-the-third-flag-add).
A deterministic report partitions the nine survivor color words.
For **any alphabet** at two to one its best late color yield is

```math
 \frac{5\log 5+15\log 3-8}{36}.
```

The [integer check](../checks/cycle_controls.py) excludes all but
twelve partitions. For each of the 511 nonempty parts use a positive
rational reply policy and group histories by loss and cut. For each
conditional mass $`m/T`$ charge $`y/128`$ bits, checking by integers

```math
 2^y m^{128}\ge T^{128}.
```

Every possible entry has a price since the policy is positive.
Cross entropy therefore bounds any reply by its mean price.
Sum prices with the actual orientation weights and maximize over
the four replies at each omission. To rank partitions of a subset,
try each first part containing its least word and append the thirteen
largest upper bounds for the complement. A lower-ranked suffix
already has thirteen replacements at least as good. The thirteenth
bound on the full set is below $`3/4`$, while the claimed value
exceeds it by $`5^5 3^{15}>2^{35}`$.

**The twelve ties.** Pick i. Put the two reversed words
$`a_i^\pm`$ and any m of the diagonals $`jj,kk`$ in the first
part, the rest in the second. Here $`i,j,k`$ are distinct.
Suppress $`1/12`$ as before, use $`a=p_\sigma,\ b=p_{-\sigma}`$
and set $`H=h(a,b)`$.

* In the first part only cut $`ii`$ gives diagonal ambiguity,
  worth at most H. For $`l\ne i`$, let n be the index other than
  i and l. The total for cut $`a_l^{-\sigma}`$ is
  $`m h(a v_l^\sigma,b w_{ni}^{-\sigma})`$ from the row formulas.
  Predict $`a:b`$. Each of the two indices away from i has only one
  unit to allocate per sign, giving at most $`2mH`$ in all.
  Both bounds are attained with $`z_i=v_k=w_{ji}=1`$ on both signs.
* In the second part use $`r_i`$, giving
  $`\sum_\sigma h(a,b,b)+2(2-m)H`$. To bound all alternatives,
  use the exact predictors on its rows. Let $`\delta_l`$ indicate
  that $`ll`$ belongs to this part for $`l\ne i`$. The resulting
  charges per unit mass of the two types of omission are

```math
 \alpha_i^\sigma=\log((a+2b)/a)+(2-m)\log(1/a),
```



```math
 \alpha_l^\sigma=\log((2a+b)/a)+\delta_l\log(1/a).
```

An alternative cut $`a_l^{-\sigma}`$ in this second part contributes
only $`(1+\delta_l)h(a v_l^\sigma,b w_{in}^{-\sigma})`$.
Prediction with $`a:b`$ fits the charges $`\alpha_l^\sigma`$
and $`\alpha_i^{-\sigma}`$ since $`\delta_l\le 2-m`$ and both
numerators inside the first logs are at least one. The same charges
cover every diagonal cut by predicting the sign weights.
This proves optimality even with stochastic replies. Adding the two
parts gives $`\sum_\sigma h(a,b,b)+5H`$, as claimed after division
by 12. The classification concerns partitions on a fixed slice.

## Erased labels

On visible group j put $`B_j(x)=\sum_{s\in j}b_s(x)`$ and ignore
zero columns. After fine readout and erasure, the inaccessible copy
of the label has conditional unit vector

```math
 \psi_x=(\sqrt{b_s(x)/B_j(x)}:s\in j).
```

A coherent merger uses one constant ray. After the usual
[side and loss readout](counted.md#what-each-lab-can-do), let
$`u_x`$ be the conditional weights on one row. The joint state of
the labs is maximally correlated. Each marginal has entropy $`H(u)`$,
and the joint entropy is that of

```math
 \rho=\sum_x u_x|\psi_x\rangle\langle\psi_x| .
```

Thus the exact row yield on repetition is $`H(u)-S(\rho)`$.
[One-way hashing](https://arxiv.org/pdf/quant-ph/0306078#page=7)
attains it. Comparison with the separable diagonal state gives the
same relative entropy, so the [overlap bound](counted.md#what-repetition-costs)
applies even to joint processing. For sharp tests the rays are
identical or orthogonal. The orthogonal sectors can be priced
separately, always with one common reply for the visible group.

For these color tests the name identity still holds with the visible
transcript augmented by the latent quantum register. Their joint
channel depends only on survivor and loss, so the same conditional
independence and chain rule apply. Strong subadditivity permits
dropping extra cut distinctions and pricing the third survivor first.
Lifting the color replies attains both bounds.

### Checking the numerical optima

At a strictly positive reply proposal every attainable row has
its full feasible support. Differentiate the homogeneous conditional
entropy in a mass at x. In bits the derivative is

```math
 -\log u_x+\langle\psi_x|\log\rho|\psi_x\rangle .
```

By homogeneity its weighted sum gives the achieved yield. By
concavity its tangent bounds every reply. Sum these derivatives
with the orientation and likelihood weights. For early choice sum
over visible answers **before** taking the largest of the four
coefficients at each omission. For late choice maximize separately.

Here are details for checking the logarithm. Group identical rays
first. Put $`d_{ij}=1-|\langle\psi_i|\psi_j\rangle|^2`$,
$`v_i=\sum_j u_j d_{ij}`$, $`t=\sum_{i<j}u_i u_j d_{ij}`$.
In dimension two the eigenvalues are
$`H=(1+\sqrt{1-4t})/2`$ and $`l=t/H`$. The projection weight
on the lower eigenspace is $`(v_i-l)/(H-l)`$ by taking the
expectation of the density. For a gap below $`10^{-21}`$ both logs
are within $`10^{-19}`$ of minus one.

In dimension three use $`d=u_1u_2u_3\det(\langle\psi_i|\psi_j\rangle)`$.
For a root z of $`f(z)=z^3-z^2+tz-d`$ its projection weight is

```math
 \frac{z^2-v_i z+d/u_i}{f'(z)}.
```

This follows by varying one unnormalized mass in the characteristic
polynomial, including the trace coefficient of $`-z^2`$. Weight the log
of each eigenvalue by its projection to obtain the log expectation.

The verifier rounds each proposed reply row to positive integers
summing to $`10^{36}`$ and recomputes both bounds at 220 decimal
digits. Before spectral division the inputs are ratios of integers
below $`10^{44}`$ or square roots from columns bounded by four.
The bounded sums and products for coefficients and polynomial
values have absolute error below $`10^{-190}`$, even allowing
$`10^{12}`$ operations on quantities below $`10^6`$. Thus the
quadratic square-root error is below $`10^{-94}`$. Outside the
small-gap case the lower eigenvalue exceeds $`10^{-36}`$ and
the gap exceeds or equals $`10^{-21}`$.

For cubics the checker verifies opposite signs by margins above
$`10^{-150}`$ on disjoint brackets of radius $`10^{-104}`$.
Roots and absolute derivatives exceed $`10^{-36}`$ at the centers.
Even dividing twice by the derivative in the projection error
leaves error below $`10^{-29}`$. A $`10^{-14}`$ ebit allowance on
each endpoint covers the accumulated errors, including the small-gap
case. The script requires the entire widened interval to round to the
printed value. Optimality of the bit and three-answer constructions
uses the [analytic argument](biased-cycle.md).

## Costs

For triple yield Y set $`y=Y/3`$. The [two conversions](counted.md#two-normalizations)
at survival v give

```math
 R_5(v)=[2v(1-v)y+v^2\log 10]/5 ,
```



```math
 R_8(v)=3v(1-v)^2(\log(3)/3+2y/3)/8 .
```

| Rule | Ebits per flag | Direct slope | Split slope |
| --- | ---: | ---: | ---: |
| Original optimum | 1.169983763 | .467993505 | .490616253 |
| Grid and deletion | 1.169748113 | .467899245 | .490557341 |
| Best bit | 1.167714203 | .467085681 | .490048863 |
| Best deterministic | 1.128827806 | .451531122 | .480327264 |
| Silence | 1.118462847 | .447385139 | .477736024 |

The direct rate keeps rank ten on two survivors. The split keeps
the separate qutrit and flag contributions on one survivor only.
Even the original optimum here lies below the early value
$`\log(6)/2`$ per flag with preparation free, and below the
$`5\log(3)/6`$ needed to tie three rails to first order.

On three flags, 21 public bits suffice for the permutation, two for
the first answer, twelve for cuts, three for sides and seven for the
recovered losses. Counts and concentration records are additional.
The split can specify the designated triple in six bits and its
projection in one. No secret seed, shared entanglement or access to
the environment is supplied. At fixed interior survival collect from
N independent parents with frequency slack $`d>0`$. Shortage costs
at most $`\exp(-2Nd^2)`$ per required category. At most two flags
are left ungrouped. Take growing banks before removing slacks and
comparing slopes. Use actual counts at the endpoints.

For the two grid protocols the least positive conditional Schmidt
probabilities are $`1/60`$ and $`49/2995`$. Thus surprises are below
six bits. On $`n=2\cdot10^{10}`$ collected triples take
$`k=3.509n`$ Bell pairs. The bounded-sum exponent is at least

```math
 2n(3.50924433-3.509-1/n)^2/36>64 .
```

So the expected mass above $`2^{-k-1}`$ is below $`e^{-64}`$.
Abort when this mass exceeds one half or when the excluded outcome
occurs. Otherwise the normalized maximum is at most $`2^{-k}`$,
enough for exact conversion by majorization. A product fallback
costs trace norm error at most $`4e^{-64}`$ plus twice the supply
failure probability. This finite estimate concerns the two pure
protocols only.

## Reproduction

Run from the repository root with Python 3.10 or later.

~~~sh
python3 -BS checks/cycle_controls.py
python3 -BS checks/cycle_rows.py
~~~

[The first script](../checks/cycle_controls.py) checks the analytic
constants, deterministic exclusion and all early and late bounds.
[The second](../checks/cycle_rows.py) rebuilds named histories,
including both sides of symmetry, the twelve deterministic ties
and the modified reply. Its control profiles describe the positive
rational proposals. Exact maximizing replies can have fewer rows.

[Back to the cyclic optimum](biased-cycle.md)
