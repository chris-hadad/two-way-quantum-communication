# Matching eleven percent of the blocks

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#matching-quantum-states)

How can one input look so much like the other and still leave
nearly the full silent yield? On the low side we use a code
with few words. On high we use a function of **just a few
output bits**. Its value is uniform even after fixing any
small set of input bits. Changing those fixed bits makes its
old and new values independent. That second property gives the
right off-diagonal entries.

This completes the [rate comparison](same-marginals.md) from
36 flags onward. The [short examples](matched-small.md)
use the same test on a second survivor at the actual loss.
The choices here are existence results. They require no
assumption that a large code can be found efficiently.

## Parameters

All logarithms are natural. For each row use the indicated
integer dimension k on low and number m of output bits on
high. The target t is the number of complete positions
retained, in addition to Bob's other registers.

| Length | t | k | m | Common amplitude parameter |
| --- | --- | --- | ---: | ---: |
| $`n\ge36`$ | $`\lfloor n/18\rfloor`$ | $`\lceil n/3\rceil`$ | 3 | .126 |
| $`n\ge500`$ | $`\lfloor .11n\rfloor`$ | $`\lceil n/2\rceil-3`$ | 4 | .063 |

Write $`\eta`$ for the last column. Put
$`V=\sum_{j=1}^t\binom nj`$ and $`\mu=.4+\sqrt{.08}`$.

## High input from a field product

Take $`2a`$ a nearest even integer to $`(n-m)/2`$, so
$`a\ge m`$. Choose $`2a+m`$ independent binary linear forms
on n bits. Their values on a word z give two a-bit words U
and W and an m-bit word T. We need two properties.

1. Given any j input bits with $`j\le t`$, the whole output
   on a uniform completion is uniform. Equivalently the
   span of the forms has no nonzero word of weight at most t.
   A rank loss on the remaining columns would give exactly
   such a word.
2. Each nonzero change supported on at most t bits moves U
   or W. This excludes such changes from the common kernel
of the first $`2a`$ forms.

A uniformly random independent list fails with probability
at most

```math
              V(2^{2a+m-n}+2^{-2a}).
```

Indeed the span and the indicated kernel are uniform subspaces
of dimensions $`2a+m`$ and $`n-2a`$. A fixed nonzero vector
belongs to a uniform d-dimensional subspace with probability
$`(2^d-1)/(2^n-1)\le2^{d-n}`$. We check the sum is below one
[below](#uniform-bounds-and-rounding).

Identify a-bit words with the field of order $`2^a`$ in a
binary basis. For a surjective binary linear projection P to
m bits use

```math
                       G(z)=P(UW)+T .
```

Fix any j positions as above and any two distinct assignments
there. Use the same uniform completion. The resulting changes
$`u,w,s`$ to U, W and T are fixed, with u or w nonzero. The
difference of the two outputs is

```math
                  P(uW+wU+uw)+s .
```

It is uniform since multiplication by a nonzero field element
is a bijection. And the original output is uniform even at
fixed U and W, by the independent T. Thus the two outputs
are independent uniform. This step would fail in general with
ordinary multiplication modulo a power of two.

Let $`p=2^{-m}`$. Use logical amplitudes

```math
 u_z=2^{-n/2}
 \left(\sqrt{\eta}+\sqrt{1-\eta}\,
       \frac{\mathbf1_{\{G(z)=0\}}-p}{\sqrt{p(1-p)}}\right).
```

The centered factor has zero mean and unit variance under
uniform completion. Both values of the parentheses are positive
since $`\eta>p`$. Summing squared amplitudes with j bits fixed
gives $`2^{-j}`$. For two different assignments, sum the
products on the common completions. Independence gives
$`\eta 2^{-j}`$. This is exactly the
[common density matrix](same-marginals.md#how-one-bit-becomes-a-physical-block).

The actual squared law is uniform within each fiber of G, of
size $`2^{n-m}`$. Hence $`H(Z)\ge(n-m)\ln 2`$, costing at
most $`B_0=m\ln 2`$ in the silent lower bound. On any subset I,
the uniform small projections and the entropy chain rule give

```math
 H(Z_I)\ge\max\{\min(t,|I|),\,|I|-m\}\ln 2
       \ge |I|\frac{t}{t+m}\ln 2.
```

The last coefficient exceeds $`\ln(5/4)`$ even at
$`t=2,m=3`$ in the first row. In the second row t is at
least 55.

## Low input from three bases

Make a binary generator matrix by concatenating three
independently chosen uniform ordered bases of k-bit columns,
truncating after n columns. In both rows $`2k\le n\le3k`$.
Call its row space L. The first basis gives dimension k.
Any subset I of columns has rank at least $`|I|/3`$, by
retaining its largest part in one basis. A uniform codeword
projected onto I therefore has entropy at least
$`(|I|/3)\ln 2>|I|\ln(5/4)`$. This remains true for the
[single positive vector](matched-small.md#matching-positive-amplitudes)
by concavity on the squared law.

Write $`c=1.001`$. For a fixed nonzero input to the generator,
each full block of output is uniform on the nonzero words.
Even after truncation the point probabilities are at most
$`(1-2^{-k})^{-3}2^{-n}< c2^{-n}`$. For the dual condition,
a fixed nonzero choice of columns has zero sum with probability
at most $`1/(2^k-1)`$. Hold all bases but one with a nonempty
selection fixed. The remaining sum is uniform nonzero.
By union bounds, the probability that both code and dual
have distance greater than t is at least

```math
               P_* = 1-cV(2^{-k}+2^{k-n}).
```

Dual distance ensures the required uniform projections by
the same rank test used for high. Primal distance rules out
the unwanted cross entries.

For the [weighted sum](matched-small.md#a-weighted-compatibility-test)
we have

```math
 \mathrm E S(L)\le (4/5)^n+c2^k\mu^n .
```

The zero word gives the first term. For each other input use
the point bound and sum the weights over the whole cube.
Conditioning on the two distance tests increases this upper
bound by at most a factor $`1/P_*`$. Thus some **fixed**
code works against every conversation with

```math
 A_0=\ln P_*-\ln\big((4/5)^n+c2^k\mu^n\big).
```

We choose it before any conversation. The high and low codes
need no special relation to each other. The matching of states
uses the common parameter and the partial traces.

## Uniform bounds and rounding

Here are details of the numerical inequalities. The
[rational calculation](../checks/marginals/bounds.py)
also checks the endpoints. Let $`q=1/18,.11`$, respectively,
and $`\lambda=1/3,1/2`$. In each case
$`h(q)<\lambda\ln 2`$ for binary entropy h. From the
first length $`n_0`$ in each row,

```math
 \begin{aligned}
 V &\le
 \frac{1-q}{1-2q}
 \max_j\Pr\{\mathrm{Bin}(n_0,q)=j\}\,e^{nh(q)}\\
   &< v\,2^{\lambda n},\qquad v=.296,\ .065
 \quad\text{respectively}.
 \end{aligned}
```

The downward binomial ratios from t are at most
$`q/(1-q)`$. A particular word of weight t has probability
at least $`e^{-nh(q)}`$. Adding independent Bernoulli variables
cannot increase the largest atom. The modes used at 36 and
500 are 2 and 55. These facts give the first inequality and
the two finite evaluations give the second.

Rounding $`2a`$ costs at most one in either direction. The
high failure bound is at most
$`(5/2)2^{m/2}V2^{-n/2}`$, since the two rounding factors
are reciprocal. It is below one in both rows. For the low
estimate set $`g=-\ln\mu-\lambda\ln 2`$. In the first row
$`g>.15044`$, in the second $`g>.03491`$.

* At 36 through 39 evaluate V and A₀ directly. Each gap is
  above .0305 nats per flag.
* From 40 in the first row, $`2k-n\le-12`$, so
  $`P_*>.70`$. After multiplying the numerator inside the
  code bound by $`e^{ng}`$, the zero word contributes less
  than .055, and the other term is at most $`c2^{2/3}`$.
  Dividing by $`P_*`$ gives less than 2.4.
* In the second row $`d=n/2-k`$ is 3 or 5/2. In both cases
  $`P_*2^d\ge 2^d-.065c(2^{2d}+1)>3.50`$.
  After multiplication by $`e^{ng}`$ the zero term is below
  $`10^{-6}`$ and the other term is $`c2^{-d}`$.
  Dividing by $`P_*`$ gives less than .287.

Thus for the two tails take $`A_0\ge ng-\ln K`$ with
$`K=2.4,.287`$ respectively. The [gap per flag](matched-small.md#restoring-all-positive-entries-and-allowing-joint-messages)
is at least

```math
 (1-\eta)g-\tfrac12\ln(25/24)
 -\frac{(1-\eta)\ln K+h(\eta)+m\ln2}{n}.
```

The numerator of the last term is positive in each case.
Use $`h(.126)<.379`$ and $`h(.063)<.236`$. Evaluating at
40 and 500 gives strict lower bounds of **.0304** and
**.0086**. The [stated claims](same-marginals.md#the-comparison)
leave a little slack.

## How far can the silent input go?

The cost per flag can tend to zero while a fixed separation
survives. For either matched fraction above keep k as before,
let $`m=\lfloor\sqrt n\rfloor`$ and $`\eta=2^{1-m}`$ for
sufficiently large n. The volume estimate with
$`h(q)<\lambda\ln 2`$ implies exponential decay of the two
failure bounds even with this extra output length. The field
still has at least m bits. The low sum costs at least
$`ng-O(1)`$ in deficit since $`g<\ln(5/4)`$.
Thus the high silent yield per flag approaches its optimum b.
The lower limits of the gaps exceed **.1300** and **.0145**
nats per flag respectively. We do not know the largest fraction
one can match at a prescribed gap.
