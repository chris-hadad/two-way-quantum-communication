# How long do three rails remain optimal after a count?

[Research home](../README.md) · [Amplitude damping](README.md) · [Damping rates and assisted operations](../contents.md#damping-rates-and-assisted-operations) · [Checks](../checks/README.md)

**From zero through half survival, just four uniform count codes
give the entire optimum when the labs choose one direction of
distillation after the count.** Let $`n`$ denote block length,
$`k`$ the excitation count and $`v`$ survival. The successive
maximizers $`(n,k)`$ are

| Survival interval | Optimal block |
| --- | --- |
| $`0< v\le v_1`$ | Three sites, one excitation |
| $`v_1\le v\le v_2`$ | Six sites, two excitations |
| $`v_2\le v\le v_3`$ | Ten sites, three excitations |
| $`v_3\le v\le 1/2`$ | Thirteen sites, four excitations |

The switch points are approximately $`0.416511861623`$,
$`0.467324761760`$ and $`0.478191135698`$. Adjacent listed
codes tie at the switch. The first boundary is exactly

```math
v_1=\frac{2\ln(6/5)}{\ln(12/5)} .
```

The remaining two are specified by adjacent rate polynomials
below. No other $`(n,k)`$ ties for positive survival in this
interval. At zero every code earns zero. Above $`v_1`$ even
the six-site code by itself continues to beat the three-site
code.

At half survival the exact optimum here is

```math
\frac{1}{13\cdot16}\sum_{q=1}^4 \binom4q
      \log_2\frac{715}{\binom{13}{4-q}}
        =0.274391028567956\ldots .
```

The [two-way code](parity.md) exceeds $`0.3063014185`$
ebits per use. It beats the **whole** family here by more
than $`0.03191`$ per physical use. That stronger construction
uses subsequent messages in both directions. Neither result
settles the channel capacity.

## Scope and proof plan

Prepare the uniform coherent superposition of all $`k`$-subsets
of $`n`$ sites with orthonormal labels retained at Alice,
use the independently damped channel, then let Bob project
on the total survivor count $`q`$ and announce it. In each
public group allow arbitrarily long collective one-way
distillation in either direction, chosen for that group.
Take the sum of the yields, counting failures. There is no
preshared entanglement. There are no further exchanges in
both directions on a group or loans between groups using
opposite directions. A common direction can be used
collectively across groups. The bound allows all integer
$`n\ge1`$, $`0\le k\le n`$, even if block sizes vary with
survival. Costs are per **original use**. Time sharing
alone cannot improve a maximum.

By [the partition-state argument](direction.md#every-count-on-a-uniform-input),
in natural units the yield of an outcome and the optimal
rate per call in this family are respectively

```math
\begin{aligned}
      d_{n,k}(q)&=\left[\ln\frac{\max\{\binom n k,\binom n q\}}
                                            {\binom n{k-q}}\right]_+,\\
      R_{n,k}(v)&=\frac1n\sum_{q=0}^k
              \binom kq v^q(1-v)^{k-q}d_{n,k}(q).
 \end{aligned}
\quad\text{(1)}
```

Divide by $`\ln2`$ for ebits. This uses the true count
probabilities. A choice of smaller outputs or selection
of favorable events must keep the same denominator.
For a fixed code, repeating over long streams and taking
slack below typical yields attains the average. For the
upper bound one can condition on the entire public count
record and use the finite coherent information argument.
The upper bound is uniform even for a sequence of integer
block sizes. For example a fixed rank target of overlap
$`F`$ has coherent information at least $`(2F-1)\log_2 K-1`$
after twirling, and the branch bounds add before dividing
by the total number of calls. For disjoint directions the
protocols distill in separate groups. An additional joint
interactive distillation of residual systems is excluded.

We use analytic tail bounds and the small integer
[certificate](../checks/interval.py). The continuous comparison
alone would get the first crossing wrong.

## Convexity in survival

The sequence $`d(q)`$ is convex in $`q`$. The reverse term
$`\ln\binom nk-\ln\binom n{k-q}`$ is convex by log
concavity of the binomial row. The forward term before
clipping is
$`\ln\binom n q-\ln\binom n{k-q}`$. For $`n>k`$ it is positive
exactly at $`q>k/2`$. Its first difference from $`q`$ to $`q+1`$ is

```math
\ln\left(1+\frac{(n-k)(n+1)}
                                    {(q+1)(k-q)}\right) .
```

This increases for $`q\ge(k-1)/2`$. When $`k`$ is odd the
difference crossing the middle is halved by clipping,
by antisymmetry. For $`n=k`$ the forward term is zero.
Thus the clipped forward term is convex. Taking a maximum
preserves convexity, for instance on the piecewise linear
interpolants and then on the integers.

Differentiating the binomial average twice gives the
binomial average of the second differences with $`k-2`$
trials, times $`k(k-1)/n`$. For $`k=0,1`$ the rate is affine.
Hence $`R_{n,k}`$ is convex and, since $`R(0)=0`$, its
ratio to $`v`$ is nondecreasing for $`v>0`$.

## Removing large blocks

Let $`h(p)=-p\ln p-(1-p)\ln(1-p)`$ with $`0\ln0=0`$, and
write $`c=1-v`$ and $`p=k/n`$. The loss count $`L=k-q`$ has
law $`\mathrm{Bin}(k,c)`$. The entropy error satisfies

```math
h(cp)-\mathrm{𝔼} h(L/n)
          \le \frac{v}{n(1-cp)} .
```

Indeed the left side is the mean Bernoulli relative entropy
to $`cp`$. Use $`\ln x\le x-1`$ to bound each divergence by
$`(L/n-cp)^2/[cp(1-cp)]`$, then insert the variance. We
only need this for $`0< cp<1`$.

**More than half occupied.** Test at $`v=1/2`$. The yield is
at most $`n\ln 2-\ln\binom n L`$ in every outcome, including
clipped ones. The mode of a binomial with parameter $`L/n`$
has probability at least $`1/(n+1)`$ at $`L`$, giving
$`\ln\binom n L\ge n h(L/n)-\ln(n+1)`$. Since $`cp`$ is between
$`1/4`$ and $`1/2`$,

```math
R_{n,k}(1/2)\le \ln2-h(1/4)+\frac{1+\ln(n+1)}n
                               <\frac{\ln3}{6}\quad(n\ge128).
```

The remainder decreases. The certificate checks the endpoint
and the dense cases $`n<128`$ individually with (1). By
convexity they are all below three rails up to half survival.

**At most half occupied.** Only the reverse term is needed
and it is nonnegative. The correction
$`b_j=n h(j/n)-\ln\binom n j`$ increases for $`j\le n/2`$.
Indeed $`\exp(-b_j)`$ is the
binomial mass at its own mean. The ratio of successive
masses is $`(1+1/j)^j/(1+1/(n-j-1))^{n-j-1}`$,
at most one by monotonicity of $`(1+1/x)^x`$,
with the zero endpoint by continuity. Since $`L\le k`$,

```math
R_{n,k}(v)\le h(p)-h(cp)+\frac{v}{n(1-cp)} .
```

The difference of entropies is concave in $`p`$, with
second derivative $`-v/[p(1-p)(1-cp)]`$. For $`5/12\le v\le1/2`$
the final term is at most $`2/(3n)`$. For $`n\ge400`$ at a
rational endpoint choose $`p_0`$ with nonpositive derivative
by integer powers. The tangent has its maximum over
nonnegative $`p`$ at zero. Thus a common upper bound there is

```math
\ln\frac{1-cp_0}{1-p_0}+\frac2{1200}.
```

This argument applies at each required endpoint separately.
It makes no assumption about an integer optimizer near a
maximizer of the continuous expression.

## Checking all remaining integers

Use the thirteen points $`j/144`$ for $`60\le j\le72`$. At each,
upper-bound all codes except the four candidates. The
previous section covers large sizes. For $`2k\le n<400`$
the numerator of $`R`$ is

```math
\sum_{i=1}^k \Pr(q\ge i)
                  [\ln(n-k+i)-\ln(k-i+1)] .
\quad\text{(2)}
```

This is the descending factorial identity with the order
of summation exchanged. For $`k\le4`$ check all allowed
lengths except the proposed winners. For each larger $`k`$
the numerator is increasing and concave in $`n`$, even when
using the rounded upper logarithms specified below.
If $`f(n)`$ is concave the sign of
$`f(n+1)/(n+1)-f(n)/n`$ is the sign of
$`n[f(n+1)-f(n)]-f(n)`$, a nonincreasing expression.
The maximizing integer is therefore found by comparisons
at consecutive integers in a binary search. Include both
endpoints. The empty code gives zero separately.

At $`5/12`$ even the largest noncandidate bound is strictly
below $`v\ln(3)/3`$. This excludes all such codes at every
smaller positive survival. On each of the remaining twelve
intervals take a candidate with largest certified lower
rate at the midpoint. Compare **its tangent** there against
the upper bounds at both endpoints. All comparisons are
strict, with margin above $`0.00015`$ nats per call.
Every noncandidate is below its chord by convexity, and
the candidate lies above the same tangent throughout.
Thus the continuum is covered without inferring a sign
between two isolated evaluations.

For the four candidate polynomials, (1) divided by $`v`$
has respective degrees zero through three. Each successive
difference of these scaled rates has a negative constant
term and all its nonzero higher coefficients are positive.
The three unique positive roots in order are exactly the
switches in the table. The program certifies the signs and
isolates the roots in disjoint rational intervals by 55
bisections. For the first,
$`6R_{6,2}(v)/v=2\ln(5/2)+v\ln(12/5)`$.
This proves the displayed first crossing and the subsequent
strict improvement over three rails.

The logarithm routine scales by $`2^{80}`$, removes powers of
two and uses odd powers through 59 of $`z=(x-1)/(x+1)`$
for $`1\le x\le2`$. The positive remainder in
$`2\sum z^j/j`$ is at most $`2z^{61}/[61(1-z^2)]`$. Including
rounding, two integer units suffice per reduced logarithm.
For each rounded upper value $`U_i`$ at an integer argument
the program checks $`2U_i\ge U_{i-1}+U_{i+1}`$ for
$`2\le i<400`$. This verifies decreasing first differences
after rounding. Nonnegative weighted sums of the shifted
sequences in (2) retain concavity.
Every probability, tangent, coefficient interval and sign
uses exact rational or integer arithmetic. Floating point
only displays already isolated values.
