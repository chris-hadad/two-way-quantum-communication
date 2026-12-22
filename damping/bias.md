# How strongly must the first report favor an endpoint?

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

A joint report may depend on the entire bank and have arbitrarily many
outcomes. Still, if changing one survivor changes the likelihood of any
outcome by a factor of at most **5.25**, it cannot beat three rails to
first order. This holds for every preparation and joint separating reply.
The likelihood test is just one consequence of a stronger result on the
**actual conditional probabilities**. Even some reports with zeros pass.

[Another floor test](side-odds.md) can apply even when
Alice knows every orientation. Its conditioning includes
the actual reply and hides the current pair.

## The test

Use nats. In the [five-site experiment](ordered-rate.md), after the public
preparation, draw any word A of n unordered pairs from the announced law.
Orient each independently and fairly to give X to Bob and E to the
environment. Bob sends S from X and Alice sends R from A, S. Each cut
in R straddles its pair. These are the actual records at this point.
Set

```math
\begin{aligned}
B&=\tfrac12\ln6,\quad C=\ln(5/2), \\
Y&=H(X\mid E,S,R), \\
\Delta&=nC-Y .
\end{aligned}
```

Fix an order of coordinates and $`0< m\le 1/2`$. At coordinate i, give the
analyst **all** A, S and the preceding $`X_{< i}`$. Check the probabilities
of the two orientations of the current pair. Let $`\pi`$ be the mean over
coordinates of the probability that the smaller is below m. Use the
ordinary law, including rare reports. With h binary entropy in nats,

```math
\begin{aligned}
(4+m)Y/n &\le 4C+mB+e_m(\pi), \\
e_m(p)&=m[2h(p/2)+p\ln4] \\
&\qquad+2h(mp).
\end{aligned}
```

Some consequences, using [outward bounds](../checks/conditional_rates.py), are as follows.
The threshold in bits is $`5\log_2(3)/6=1.32080208393\ldots`$.

| Floor m | Exceptions at most | Ebits per flag below |
| ---: | ---: | ---: |
| 0.16 | 0 | 1.320796 |
| 0.16 | 0.000002 | 1.320801 |
| 0.25 | 0.0002 | 1.3208 |
| 0.30 | 0.00025 | 1.320689 |
| 4/21 | 0 | 1.320590 |

With no exceptions the sufficient floor is
$`\frac{4(C-5\ln(3)/6)}{5\ln(3)/6-B}=0.15903641\ldots`$.
Only one fixed order need pass. Consequently a leading win must fail
the test in **every** such order. The bound also averages over public
preparations, using a common m, weighting by actual numbers of flags,
and using concavity of the error term. An order can be chosen for
each known preparation before the report.

For an edge $`\{v,w\}`$ at i and prefix z, put

```math
g(v)=2^{-(n-i)}
   \sum_{x_{>i}\in\prod_{j>i}A_j} b(s\mid z,v,x_{>i}).
```

The two probabilities are proportional to $`g(v),g(w)`$. A zero sum
is an unreachable conditioning event. The ratio does not involve
the earlier pairs or Alice's choice. This gives the 5.25 test since
$`(1-0.16)/0.16=21/4`$. The likelihood inequality is in both directions,
with simultaneous zeros allowed. It suffices on possible endpoint
changes. It persists under nonnegative combinations of likelihood functions and
under new reports formed by classical processing of the outcomes.
In particular, factors for overlapping tests can be used when the
product of their per-coordinate likelihood bounds meets the test.
The bound applies to a single square root of the final likelihood.
It does not require an actual reading of any hidden labels.

The [three-outcome experiment](missing.md) on a graph with a missing
edge passes with $`m=4/21`$. In contrast, one parity of many fair
orientation bits may leave every individual orientation fair until
the last is reached. The prefix matters.

## Where the order enters

Let $`F=(S,R)`$, and let $`D_i`$ name the side containing **E** at position
i. Using the opposite convention just complements the side bits.
Either X or E determines D with F. Given A, F, the side string and the
orientation string determine each other. Write

```math
L=I(A;D\mid F),\qquad G=I(X;E\mid F,D).
```

Expanding the entropy of X using D gives

```math
\begin{aligned}
\Delta&=n\ln5-H(X)+I(A;S) \\
&\quad+I(X;R\mid S)+L+G.
\end{aligned}
```

Indeed $`H(D\mid A,F)=H(X\mid A,S)`$ by the reply order, and
$`I(X;S)=I(A;S)+I(X;S\mid A)`$ by the first report.
This is the **same deficit** as the [second-draw comparison](ordered-rate.md#one-budget).
In particular $`L+G\le\Delta`$. We will use L twice with its
coefficient displayed.

Condition just on $`U_i=(X_{< i},A_{>i})`$. Given this, even with
correlated pairs, the current position really has a single-coordinate
experiment. Its pair law can be arbitrary. Its orientation is fair
before S. The new first likelihood is g on all five sites, a
normalized channel over s. Given the current pair and $`U_i`$, hidden
earlier pairs are independent of the current and future orientations
before S. Averaging Alice's reply over those hidden pairs gives a
kernel from the current pair and S. We can keep **all** of R and
ignore impossible inputs by completing their columns. These steps
would not be justified on replacing the ordered conversation by an
arbitrary list of product effects.

### Price on one position

We show $`H(X_i\mid D_i,F,U_i)\le B`$. At fixed $`U_i`$, write p for
the current prior. At $`s,r`$, normalize $`p(a)q(r\mid a,s)`$ on
straddling pairs, writing w for its total before normalization.
For one side let $`\mu`$ be the distribution of the endpoint in it
under these normalized weights. The actual survivor distribution
on that side is $`t_x=\mu_x g(x)/z`$, $`z=\sum_x\mu_x g(x)`$.
Its branch weight is $`wz/2`$. Skip zero branches.

For a finite probability vector t let $`M(t)=(\sum_x\sqrt{t_x})^2`$.
We need

```math
H(t)\le \ln 2 +\ln(3/2)[M(t)-2].
```

For completeness put $`\beta=\ln(3/2)`$. Maximize $`H-\beta M`$
on the simplex. At a maximum, on its positive face,
$`-\ln t_x-1-\beta\sum_y\sqrt{t_y}/\sqrt{t_x}`$ is constant.
Holding the sum fixed, this function first increases and then
decreases. If there are two values the smaller cannot occur
twice, since exchanging mass between two equal smaller entries
would give positive second derivative. With k equal larger
entries and one smaller write the ratios as $`1,\ldots,1,r^2`$
for $`0< r< 1`$. The objective's derivative has the sign of

```math
\frac{-2r\ln r}{(k+r)(1-r)}-\beta .
```

The fraction increases strictly. Its derivative has the sign of
$`-(k+r^2)\ln r-(k+r)(1-r)`$, positive by
$`-\ln r\ge 2(1-r)/(1+r)`$. Hence there is no interior maximum
of this form. Among uniform positive supports of size k,
$`\ln k-\beta k`$ is largest at 2 and 3.

Cauchy gives $`zM(t)\le\sum_{x\text{ on side}} g(x)`$. Sum over
both sides, then r at fixed s, then s. The w values sum to one
over r at each s and the likelihoods sum to one over s at every
site. Thus the mean of M is at most $`5/2`$, giving B. Only the
**average** is priced. Conditioning away an inconvenient report
would change the result.

## The cost of using later pairs

It remains to justify how much the added information $`A_{>i}`$
could have lowered the local entropies. Write

```math
\begin{aligned}
 c&=\sum_i I(X_i;A_{>i}\mid F,X_{< i})\\
  &=\sum_i I(A_i;X_{< i}\mid F,A_{>i}).
 \end{aligned}
```

Both sides expand into the same sum over pairs of indices. Since
$`D_{< i}`$ follows from $`X_{< i},F`$,

```math
\begin{aligned}
Y&=H(X\mid F)-H(D\mid F)-G \\
&\le \sum_i H(X_i\mid D_i,F,U_i)+c-G .
\end{aligned}
```

Here $`H(D_i\mid F,D_{< i})\ge H(D_i\mid F,U_i)`$.
The difficult direction is bounding c from above. Write
$`Z=X_{< i}`$, $`F_i=(F,A_{>i},D_{< i})`$. At coordinate i put

```math
\begin{aligned}
 a_i&=I(A_i;D_{< i}\mid F,A_{>i}),\\
 b_i&=I(A_i;D_{\le i}\mid F,A_{>i}),\\
 c_i&=I(E_i;Z,X_i\mid F_i,D_i),\\
 d_i&=I(A_i;D_i\mid F_i,Z).
 \end{aligned}
```

Then

```math
\begin{aligned}
c&=\sum_i [a_i+I(A_i;Z\mid F_i)], \\
\sum_i d_i&\le L, \\
\sum_i(c_i+b_i)&\le G+L .
\end{aligned}
```

The d bound uses the forward chain for D, since $`Z,A_{>i}`$
follow from $`A,F,D_{< i}`$. For the other, add $`D_{>i}`$ to the
information argument of $`c_i`$ and expose it first. This first term
is at most $`I(A_i;D_{>i}\mid F,A_{>i},D_{\le i})`$. The remaining
term has all D in its conditioning. The later pairs are now
equivalent to the later X and E together. Move the later X
to the information argument to bound it by
$`I(E_i;X\mid F,D,E_{>i})`$. The two reverse chains give the
claim. In particular we have not conditioned on every other
coordinate and summed the costs of doing so.

### Seeing each endpoint as a loss

Here is a scalar comparison. For distributions P, Q, T and
$`1\ge t\ge m>0`$, if $`tQ\ge mP`$ entrywise then

```math
\tfrac m2 D(P\Vert T)\le
 t[D(Q\Vert T)+D(Q\Vert P)] .
```

Use the scalar divergence $`x\ln(x/y)-x+y`$. Divide by t times
the P mass on each positive cell, set $`y=Q/P`$, $`w=T/P`$ and
$`a=m/(2t)`$. The difference of the two sides, right minus left, is

```math
\begin{aligned}
&2y\ln y-(y-a)\ln w \\
&\quad-2y+(1-a)w+1+a .
\end{aligned}
```

Minimizing over w gives $`w=(y-a)/(1-a)`$. The minimized
function and its derivative vanish at one and its second
derivative $`(y-2a)/(y(y-a))`$ is nonnegative throughout $`y\ge2a`$.
Cells with P zero follow directly, as do infinite right sides.

For now suppose the floor holds. At fixed $`F_i`$ let $`V_0,V_1`$
be the endpoints indexed by their cut sides. For each $`l=0,1`$,
condition also on $`Z,V_{1-l}`$. Use the following distributions
in the comparison.

* P is the law of $`V_l`$ in this conditioning and t the probability
  of $`D_i=l`$.
* Q is the law of $`V_l`$ additionally given $`D_i=l`$.
* T is the law of $`E_i`$ given **only** $`F_i,D_i=l`$.

The ratio formula for g, unchanged on dropping the earlier pairs,
gives $`tQ\ge mP`$. Average and sum over l. On the left the sum
of the divergences is at least
$`\sum_l I(V_l;Z,V_{1-l}\mid F_i)`$, in turn at least
$`I(A_i;Z\mid F_i)`$ by the chain rule. On the right the first
terms give $`c_i`$. The second give at most $`d_i`$, by first taking
the divergence of the whole pair conditional on $`F_i,Z,D_i=l`$
from its law given $`F_i,Z`$ and dropping the marginal divergence
of the other endpoint. Thus

```math
(m/2)I(A_i;Z\mid F_i)\le c_i+d_i .
```

Using $`a_i\le b_i`$ gives $`c\le(2G+4L)/m\le 4\Delta/m`$.
The zero-exception result follows.

### Rare sharp decisions

At each i let $`J_l`$ indicate that the conditional probability of
$`D_i=l`$ given $`F_i,Z,A_i`$ is below m. Put $`p_l=\Pr(J_l=1)`$ and
$`p=p_0+p_1`$. The events are disjoint. Apply the scalar comparison
on $`J_l=0`$, keeping the same T. Omitting the bad part costs at
most $`h(p_l)+p_l\ln4`$ in $`I(V_l;Z,V_{1-l}\mid F_i)`$.
Indeed adjoining the indicator costs its entropy and the endpoint
has at most four values at fixed cut side. The second divergences
still cost at most $`d_i`$, by splitting the pair divergence on the
indicator first. For the first divergences, restore the omitted
nonnegative terms. The sum is now
$`I(E_i;Z,X_i,J_{D_i}\mid F_i,D_i)`$, at most $`c_i+h(mp)`$,
because the probability of the **observed** side being exceptional
is at most mp. This distinction matters for a forbidden orientation.
Concavity on both labels and then on positions gives the displayed
error term.

[Check the floors](../checks/endpoint_floor.py) ·
[What happens without a floor](limits.md) ·
[Compare both slopes](ordered-rate.md#two-rates-per-channel-use)
