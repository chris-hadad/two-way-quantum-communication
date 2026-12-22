# A sharp high-loss bound without measuring the survivor count

[Research home](../README.md) · [Amplitude damping](README.md) · [Damping rates and assisted operations](../contents.md#damping-rates-and-assisted-operations) · [Checks](../checks/README.md)

A measurement can keep a coherent superposition of the vacuum and
one survivor. Its success probability on the vacuum can even be
chosen to shrink with the survival probability. We give a uniform
bound that includes this case.

Let $`v`$ be the survival probability. At each use the channel has Kraus operators $`\mathop{\mathrm{diag}}\nolimits(1,\sqrt v)`$
and $`\sqrt{1-v}|0\rangle\langle1|`$. No prior shared entanglement.
Permit any joint input across a finite number $`N`$ of calls, with a
reference retained by Alice. Bob receives all outputs. Use arbitrary
finite local operations with public classical interaction, keeping
the whole normalized output across the laboratories on each
transcript. Refine to individual product Kraus paths. On each path
Bob's cumulative effect $`B_t^\dagger B_t`$ is diagonal in the
physical bit strings. It is a tensor product over a common partition
of the sites into blocks. The partition is fixed across transcripts,
including the failures. Alice's operation is unrestricted. Score the mean
positive reverse coherent information in ebits, i.e. the positive
part of $`S(A)-S(AB)`$ on each transcript, including all failure
probabilities. This is the hashing rate from repeating the experiment.
No compulsory measurement of survivor number or individual occupations.

**Theorem.** Let $`m`$ be the allowed maximum block size. The
supremum of the score per physical use, divided by $`v`$, tends to
$`\log_2(3)/3`$ as $`v\downarrow0`$ when $`m\ge3`$ and
$`mv\to0`$. Take the supremum over $`N`$, all such partitions,
inputs and filters at each $`v`$. The unrestricted two-way
capacity remains open.

Use nats until the last step. Set $`\alpha=\ln(3)/3`$ and
$`G(z)=(1+z)\ln(1+z)-z\ln z`$, with $`0\ln0=0`$. For a partition with
block lengths $`n`$, the score in nats is at most

```math
 \sum_{\text{blocks}}\left[
       \frac{\alpha n v}{1-v}+(nv)^2+G((nv)^2)\right].                \quad\text{(1)}
```

In particular the error divided by $`Nv`$ vanishes uniformly under
the stated hypothesis. Indeed $`G(z)/\sqrt z\to0`$. A three-site block
with a uniform single excitation entangled with Alice, Bob reading
only vacuum versus survival, gives $`v\ln3`$. Thus the leading constant
is sharp whenever the permitted size is at least three.

## Reduction on the actual channel

Purify any input at Alice, writing it as
$`\sum_s|\psi_s\rangle|s\rangle`$ over subsets of the $`N`$ sites.
The channel isometry on $`s`$ has terms

```math
 \begin{gathered}
 v^{|x|/2}(1-v)^{(|s|-|x|)/2}|x\rangle_B|s\setminus x\rangle_E
 \\
 (x\subseteq s).
 \end{gathered}
```

The environment is inaccessible. With a refined path $`t`$ the local
operators are $`A_t,B_t`$ and $`B_t^\dagger B_t`$ has diagonal $`b_t(x)`$.
Bob's output vectors for different $`x`$ are orthogonal. A local
isometry restores their string labels. Define
$`u_t(s)=\|A_t\psi_s\|^2`$, $`p_s=\|\psi_s\|^2`$. Instrument completeness
on the entire local input spaces gives

```math
                    \sum_t u_t(s)b_t(x)=p_s                           \quad\text{(2)}
```

even for $`x\not\subseteq s`$. Refining a classical mixture gives an
upper bound by convexity of negative conditional entropy and its
positive part. Keeping an input purification at Alice can only
increase this upper bound by strong subadditivity. Discarded local environments can be accounted for
by refining to individual Kraus paths on the *stated* outputs.

On a path with nonzero probability, reverse coherent information is
$`S(B|E)`$ because the joint state including $`E`$ is pure. For an
upper bound dephase $`BE`$ between different $`s=x\cup E`$. This is a
mixture of tensor products of phase flips on the two registers,
so concavity and unitary invariance of conditional entropy apply.
Use an independent fair sign at each site, applying the same sign
to the occupied states of Bob and the environment there. The sets
are disjoint, so each amplitude acquires the product of signs on
the union.
It produces pure conditional vectors for each $`s`$, mutually
orthogonal, and a diagonal $`E`$ marginal. Hence the upper bound is
the classical entropy difference

```math
 \begin{gathered}
 H(S)-H(E), \\
 w_t(s,x)\\
 =u_t(s)b_t(x)v^{|x|}(1-v)^{|s|-|x|}
 \end{gathered} \quad\text{(3)}
```

on compatible pairs, normalized by the path mass. Equality holds
in the dephasing step for orthogonal retained labels and diagonal
Alice filters. This is a proof operation only.

The difference in (3) is at most the sum of the individual block
differences. Given $`S`$, the $`E`$ blocks are independent with the
transition law on each block depending only on its local $`S`$, by
the factorization of $`b_t`$. Relative entropy contraction against
the product of marginals says that total correlation cannot increase
from $`S`$ to $`E`$. The positive part is therefore bounded by the sum
of the positive parts. For any one block of length $`n`$, sum out all
other $`s,x`$ in (3). The resulting weights still have the form (3)
with a new $`u_t(s)`$ incorporating the other block factors, and the
local $`b_t(x)`$. Equation (2) still holds with the original marginal
$`p_s`$, since it holds before summing for every choice of other
strings and their channel probabilities sum to one. Use local
notation below.

## The rare tail

Split by $`Z`$, zero for $`|X|\le1`$ and $`|X|`$ otherwise. On each
transcript the entropy difference is at most the mean conditional
difference plus $`H(Z)`$ on that transcript, by the entropy chain rule.
Take positive parts inside this upper bound. After averaging over
transcripts the entropy charge is at most the unconditional $`H(Z)`$.
The unconditional number $`q`$ of survivors given $`k=|S|`$ is binomial
$`(k,v)`$ by (2), so
$`\mathrm{𝔼} Z\le\mathrm{𝔼}[q(q-1)]\le(nv)^2`$. The geometric distribution
maximizes entropy among nonnegative integer laws with given mean,
by nonnegativity of relative entropy. This proves the $`G`$ term.

For each $`q\ge2`$, condition also on $`k`$, which both $`S`$ and $`E`$
determine given $`q`$. On a transcript normalize Bob's weights on
$`q`$-sets to sum to one, absorbing the scale at Alice. Put
$`s_*(s)=\sum_{x\subseteq s}b_t(x)`$ on those sets. The conditional
difference is $`H(X|E)-H(X|S)`$ and is at most the conditional
expectation of $`\ln(1/s_*(S))`$. Indeed the remaining term is the
mean of $`\ln(b_t(X)/\Pr(X|E))`$, nonpositive by relative entropy.
This upper bound is nonnegative, so it covers discards too.
The conditional expectation of $`1/s_*(S)`$ over transcripts and
input words at these $`k,q`$ is at most
$`\binom nq/\binom kq`$. To see this, cancel $`s_*`$ in the weighted
sum, extend to zero-mass terms by an inequality, and apply (2)
summed over *all* $`q`$-sets. Zero Bob effects may be skipped.
Jensen therefore bounds the yield by
$`\ln[\binom nq/\binom kq]\le q\ln(en/k)`$. Its unconditional
contribution given $`k\ge2`$ is at most
$`k(k-1)v^2\ln(en/k)\le(nv)^2`$. This proves the second term of (1).
Counting rare events as $`n`$ ebits each would give a much weaker
size range.

## A weighted removal inequality

On $`Z=0`$ write $`B=\sum_i b_t(\{i\})`$. If $`B=0`$ this part has
zero yield. Otherwise, absorb $`Bv/(1-v)`$ and $`(1-v)^{|s|}`$ into
the input weight $`p(s)=u_t(s)(1-v)^{|s|}Bv/(1-v)`$, put
$`b_i=b_t(\{i\})/B`$ and $`c=b_t(\varnothing)(1-v)/(Bv)`$.
For each $`s`$ put $`g_s=\sum_{i\in s}b_i`$. Its outgoing weights to
the lost word are

| Destination | Mass |
| --- | --- |
| $`s`$ | $`p(s)c`$ |
| $`s-i`$, for $`i\in s`$ | $`p(s)b_i`$ |

For *all* $`b_i\ge0`$, $`\sum b_i=1`$, $`c\ge0`$ and laws of nonnegative
weights $`p(s)`$, the entropy of the outgoing row totals minus that
of the incoming column totals is at most

```math
                              \alpha\sum_s p(s).                       \quad\text{(4)}
```

Entropy on unnormalized masses means $`-\sum x\ln x`$.
The equal total masses ensure cancellation of normalization terms.
Once proved, (4) also bounds the positive part. Summing its right
side over $`t`$ gives at most $`\alpha n v/(1-v)`$ by (2), as required.

**Proof of (4).** Assign nonnegative reverse probabilities $`r_{s|e}`$
to the possible sources of each column $`e`$, with column sums at
most one. By the chain rule the difference is $`H(S|E)-H(E|S)`$
times total mass. Upper bound the first term by cross-entropy with
$`r`$. It suffices that for each row, writing $`g=g_s`$,

```math
 \begin{gathered}
 c\ln\frac{c}{(c+g)r_{s|s}}
 \\
 +\sum_{i\in s} b_i\ln\frac{b_i}{(c+g)r_{s|s-i}}\le\alpha .
 \end{gathered} \quad\text{(5)}
```

Omit terms with zero numerator, including a whole empty row.
We give two choices. A failed attempt to treat the vacuum and
every survivor alike appears in [the last section](#numerical-margins-and-a-negative-control).
Here $`c`$ is the rescaled vacuum weight.

### When the vacuum weight is appreciable

For $`c\ge0.013`$, compute the reverse conditional distribution with
input weights $`Q(s)=\alpha^{|s|}`$ in place of the actual $`p(s)`$.
It sums to one on each column. In (5), for a nonempty transition
from $`s`$ removing $`i`$, the denominator inside the resulting log
ratio contains the sum of the possible additions to $`s-i`$.
Their total $`1-g_s+b_i`$ is at most one. For the unchanged
transition the corresponding total is $`1-g_s`$. In particular the two reverse probabilities are

```math
 \begin{gathered}
 r_{s|s}=\frac{c}{c+\alpha(1-g_s)}, \\
 r_{s|s-i}=\frac{\alpha b_i}{c+\alpha(1-g_s+b_i)} .
 \end{gathered}
```

Thus with $`g=g_s`$ the row charge is bounded by

```math
 \begin{gathered}
 c\ln\frac{c+\alpha(1-g)}{c+g}
 +g\ln\frac{c+\alpha}{c+g}-g\ln\alpha
 \\
 \le\alpha-g(1+\ln\alpha)-\frac{\alpha g c}{c+g}\le\alpha.
 \end{gathered}
```

The first inequality is $`\ln x\le x-1`$. For the last one,
$`\alpha(0.013)/(1.013)>-1-\ln\alpha`$.

### Small or zero vacuum weight

For $`0\le c\le0.013`$, use

```math
 \begin{gathered}
 r_{s|s}=c+g_s/2, \\
 r_{s|s-i}=(1-c)b_i F(g_s), \\
 F(z)=
 \begin{cases}
  1/2,&z<1/10,\\
  e^{-\alpha/z}/z,&z\ge1/10 .
 \end{cases}
 \end{gathered}
```

At $`g<0.1`$
the cost is at most $`0.013\ln(1/0.013)+0.1\ln(20/0.987)<0.358`$.
Otherwise subtract $`\alpha`$ from the row charge and divide by $`c`$
for $`c>0`$. The remainder is bounded by

```math
 \ln\frac{c}{(c+g)(c+g/2)}-\frac{g}{c+g}+\frac{g}{1-c}.
```

On $`0.1\le g\le0.2`$ this is at most
$`0.603-0.1/0.113+0.2/0.987<0`$ since the log argument increases
with $`c`$ until $`c=g/\sqrt2`$. For $`g\ge0.2`$ use
$`\ln(0.65)-0.2/0.213+1/0.987<0`$. Zero vacuum follows directly.

It remains to prove that the proposed probabilities fit in each
column. Put $`h=g_e`$ and let $`x_i`$ be the remaining weights $`b_i`$
outside $`e`$, summing to $`1-h`$. It suffices to prove

```math
              \sum_i x_i F(h+x_i)\le1-0.6h.                            \quad\text{(6)}
```

Indeed $`c+h/2+(1-c)(1-0.6h)\le1`$. The maximum of $`F`$ is at
most $`1/(e\alpha)<1.005`$. This proves (6) for $`h\ge0.02`$.
Otherwise call a weight large if $`h+x_i\ge1/4`$. Small weights have
$`F(h+x_i)\le4e^{-4\alpha}<0.925`$. If their sum is at least
$`0.1`$, the bound follows from $`1.005(1-h)-0.08(0.1)`$.

There are at most four large weights. On their interval
$`xF(h+x)`$ is concave. With $`z=h+x`$, its second derivative has
the sign of

```math
       \alpha(\alpha-2z)-h(\alpha^2/z-4\alpha+2z).
```

It is negative since $`\alpha<0.367`$, $`z\ge1/4`$ and
$`4\alpha h\le0.08\alpha`$. Thus equalize the large weights,
retaining the sum $`t<0.1`$ of the small ones. With one or two
large weights the common argument is at least $`0.45`$, so its
$`F`$ is less than $`0.99`$. With four it is at most $`0.265`$,
so its $`F`$ is less than $`0.96`$. These bounds give (6).
With three, the common argument $`z=(1+2h-t)/3`$ lies in
$`[0.3,0.347]`$. Here $`F'(z)\ge0`$ and $`F(z)>0.98`$, so the upper
bound $`(1-h-t)F(z)+0.925t`$ is largest at $`t=0`$. On
$`[1/3,0.347]`$, $`F'`$ is decreasing and
$`F'(1/3)=3(\ln3-1)<0.3`$. Thus $`F((1+2h)/3)\le1+0.2h`$.
This proves (6), including equality at three equal positive
weights and $`h=0`$, and completes the proof of (1).

## How it can fail to apply

The estimate keeps even a vacuum attenuated to order $`v`$ in
probability, where a fixed-filter Taylor expansion is unreliable.
Within one block it allows any diagonal posterior over *all* strings.
A single correlated Bob effect on order $`1/v`$ sites can have several
survivors with nonnegligible probability. The tail estimate then
costs order one per block. A coherently rotated, overlapping mode
effect need not give the classical transition in (3) at all. Neither
case is excluded by the theorem.

## Numerical margins and a negative control

[The checks](../checks/vacuum.py) enclose the numerical margins
above with rational arithmetic, splitting the logarithms at powers
of two and using positive series with geometric tail bounds. They
also sample the row and incoming-column inequalities and reconstruct
four physical qubit outputs with a complex reference, two receiver
blocks and a message from Alice. These finite tests can catch
implementation errors. The proof supplies the uniform bounds.

A tempting alternative in (5) is to charge every outgoing term
the same penalty $`\alpha/(c+g_s)`$ inside the logarithm and assign
reverse probabilities proportional to transition probabilities
times the exponential of minus that penalty. The proposed incoming
sum for the empty column, one nonzero site with weight one and
$`c=10`$, is $`e^{-\alpha/10}+e^{-\alpha/11}/11>1.05`$.
These reverse probabilities fail. The two choices above avoid
this defect.
