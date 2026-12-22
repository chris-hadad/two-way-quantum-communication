# One receiver intervention at any length

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

Consider $`n\ge1`$ independent five-site one-counts with
an arbitrary initial Alice instrument and announcement.
Allow one joint Bob instrument chosen from that report
and a final arbitrary Alice instrument, including
discarding outcomes. Bob's accumulated effects on
credited refined paths are diagonal in the **original**
site basis. Earlier local bases and Alice's columns
are unrestricted. The mean positive reverse information
is **strictly less than 1.319218 bits per success**, uniformly
below the three-rail threshold $`5\log_2(3)/6`$.
The conclusion allows a single joint measurement on an
arbitrarily long bank. It extends the [single-message
comparison through eight](stream.md).

More generally consider a finite tree on this bank
with the same terminal condition. For each interior
Alice message $`M`$ after Bob has acted, at prefix $`u`$ put

```math
B_u=I(E;M\mid u)-17I(X;M\mid u)
```

in nats, on the classical experiment defined below.
If the mean reaches the three-rail threshold, then

```math
\sum_u p_u B_u > .0129 n .
\quad\text{(1)}
```

The first Alice operation and her purely terminal replies
are excluded from this sum. Include any decision to
continue the conversation that reveals information.
One may coalesce adjacent operations of the same party.
The price concerns **asymmetry** of the information in
Alice's replies, including reports on failed paths.
In particular replies of sublinear total entropy do
not suffice. For non-diagonal intermediate effects the
classical experiment need not give the physical transcript
law there. Hence this last communication consequence is
in the comparison law unless actual probabilities agree.

The [quantum extension](rotation.md) treats effects with
different eigenbases, including ones that do not commute.

## The entropy inequality

Use nats. Write $`S`$ for all occupied labels, $`X`$ for
survivors and $`E`$ for losses, distinct from $`X`$ in each
position. Start uniformly on the $`20^n`$ histories and
multiply by the squared column norm ratios at each split,
using any complete kernel on zero columns. These are
conditional probabilities for a classical experiment
since one party splits its own weights. As in
[the triple proof](triple.md#mass-on-the-original-inputs),
the probabilities on credited paths agree with the
quantum ones and $`H(S)-H(E)`$ bounds the signed score.
At each node $`X,E`$ determine $`S`$ and any other two
labels determine the third. At the root
$`J=I(S;X)=n\ln(5/2)`$. The mean $`J`$ drops by the
information a message gives about the other party's
label, by the chain rule.

For any joint law of two distinct symbols $`U,V`$ from
five sites,

```math
H(U,V)\le A+17 I(U;V),\qquad A=\ln\,6+.007.
\quad\text{(2)}
```

Here is a direct certificate. With marginals $`p,q`$,
$`I(U;V)\ge-\ln(1-p\cdot q)\ge p\cdot q`$ by testing
the forbidden diagonal against the product law. By
log-sum it suffices to bound

```math
H(p)+H(q)-18p\cdot q\le H(q)+\ln\sum_i e^{-18q_i}\le A .
```

Let $`c`$ count entries of $`q`$ at least .15.
Use $`(d,a)=(2,.36)`$ if $`c\le2`$ and $`(3,.5)`$ otherwise.
For $`f(z)=-z\ln\,z+a e^{-18z}`$ put
$`m=f'(1/d)`$ and $`b=f(1/d)-m/d`$. Then

```math
f(z)-mz\le
 \begin{cases}
 a+.001 &0\le z\le .15,\\
 b &.15\le z\le1 .
 \end{cases}
```

Indeed up to .002 use $`e^{-18z}\le1-17.5z`$ and
$`m > -.31`$. The excess over $`a`$ is at most the maximum
of $`-z\ln\,z-5.99z`$, namely $`e^{-6.99} < .001`$.
The derivative of $`f(z)-mz`$ is negative at .002
and positive at .15. The second derivative has sign
of $`324az e^{-18z}-1`$ with at most two changes, from
negative to positive and back. Thus the maximum on
$`[.002,.15]`$ is at an endpoint. At .15 the value is
below $`a`$. Above .15 the maximum is at $`1/d`$, with
negative second derivative there. Finally
$`\ln\,y\le ay-1-\ln\,a`$ and the sign of $`b-a-.001`$ give

```math
\begin{aligned}
 H(q)+\ln\sum_i e^{-18q_i}
 &\le m+c b+(5-c)(a+.001)-1-\ln\,a\\
 &\le m+d b+(5-d)(a+.001)-1-\ln\,a < A.
\end{aligned}
```

Apply (2) to each coordinate conditioned on both pasts.
Joint entropies telescope and the sum of the conditional
mutual informations is at most $`I(X;E)`$ by the chain rule,
since conditioning each marginal on the other past cannot
increase its entropy. This works under any transcript law.
For the signed reverse score $`r=H(S)-H(E)`$ we have
$`r=J-I(X;E)`$ and $`r=H(X)-I(X;E)-H(X|S)`$.
Consequently at a retained leaf

```math
2r+H(E)-H(X)
   =H(X,E)-I(X;E)-2H(X|S)
   \le nA+16(J-r).
\quad\text{(3)}
```

At a discard use $`r=0`$. The same inequality holds since
$`H(E)-H(X)\le n\ln\,5`$. A terminal forward choice on
diagonal paths would also satisfy (3) by $`H(X)-H(E) \le n\ln\,5`$ and $`H(X)-H(E)=J-I(S;E)`$.
The steps that follow use **reverse** choices.

## Why the last reply costs at most a bit

In the classical experiment mark the retained leaves of
positive reverse score. Within each last Alice instrument
combine those replies into one and all other replies into
a discard. The mean retained signed credit cannot decrease.
Indeed, conditioned on retention, a further split $`Z`$ by
Alice decreases the mean by $`I(S;Z)-I(E;Z)\ge0`$ since
$`Z`$ is generated from $`S`$. This is an upper estimate on
the classical score. There is no physical dephasing or
change to Bob's Kraus map. A path ending with Bob can
use a deterministic final Alice decision.

Write $`Y`$ for the resulting mean credit in nats and $`p`$
for the discard probability in the comparison law. The
change in the average difference $`H(X)-H(E)`$ at a
message $`M`$ is $`I(E;M)-I(X;M)`$. This is nonpositive
for Bob and zero for initial Alice by the symmetry of
the two endpoints given $`S`$. The last binary decisions
together can increase it by at most $`h(p)`$, the binary
entropy in nats, by concavity. Retaining the change in
$`16J`$ at intermediate Alice messages and dropping only
nonpositive costs gives, from (3),

```math
18Y\le n[A+16\ln(5/2)]+h(p)+\sum_u p_u B_u .
\quad\text{(4)}
```

Flags private to one laboratory may be refined for this
proof. A terminal binary decision chosen at different
times is valid if the pre-decision histories partition
all paths. Do not treat an earlier message used in
Bob's later choices as a terminal reply.

The one bit alone could be too expensive. Here the
probability of actually having to discard is constrained.
At a retained leaf normalize the two weight lists on
**all** input pairs to a product distribution. Let $`d`$
be the probability of all incidences there. Conditional
on those incidences the joint relative entropy to that
product is $`\ln(1/d)`$, which pays for $`J`$ and two
nonnegative marginal terms. If $`w`$ is the physical
comparison probability of that leaf and $`q`$ its
probability starting from independent uniform local
labels, $`d=w/[q(5/2)^n]`$. Summing the retained
credits, $`r\le J`$, and using log-sum gives

```math
Y\le(1-p)\ln\frac{(5/2)^n}{1-p}
   \le n\ln(5/2)-p[n\ln(5/2)-1].
\quad\text{(5)}
```

Zero mass uses continuity. This proof also works with
any initial occupation prior by replacing the uniform
word law by that prior in both experiments.

For $`n\ge2`$ and a proposed mean of at least $`nT`$ the
right side of (5) forces

```math
p\le\frac{\ln(5/2)-T}{\ln(5/2)-1/2}.
```

For $`T=1.3201\ln\,2`$ this is below .00305. In (4),
$`18T-A-16\ln(5/2)-h(.00305)/2 > .00065`$.
For $`T=5\ln(3)/6`$ use .00188 in place of .00305
and the difference exceeds .0129. This proves the
first bound of 1.3201 bits and (1). At $`n=1`$ use
[the single-axis bound](line.md) at $`m=2`$
which gives $`\ln\,6/2`$ even with repeated messages.

## Keeping the unused budget

We can improve the finite-size result by separating
mutual information on successes and failures. Use (3) on
retained paths only. On discarded paths use
$`H(E)-H(X)\le n\ln 5`$ and nothing else. With
$`J_+`$ the probability-weighted sum of $`J`$ on retained
leaves, the right side for the joint average of
$`18r+H(E)-H(X)`$ is now
$`(1-p)nA+pn\ln\,5+16J_+`$. Write $`L=\ln(5/2)`$.
The log-sum proof of (5) actually gives
$`J_+\le nL-p(nL-1)`$. Thus

```math
18Y\le n(A+16L)+h(p)-p g_n
    +\sum_u p_u[I(E;M\mid u)-I(X;M\mid u)],
\quad\text{(6)}
```

where $`g_n=n(A-\ln\,5)+16(nL-1)`$. Here only the
interior Alice messages enter, with a different multiplier
than in (1). For all $`n\ge2`$, $`g_n\ge g_2 > 13.69`$.
The maximum over the entire discard interval of
$`h(p)-p g_n`$ is $`\ln(1+e^{-g_n}) < .00000114`$ by
the binary log-sum inequality. This proves the stated
1.319218 bound and gives a second necessary condition
at the three-rail threshold,

```math
\sum_u p_u[I(E;M\mid u)-I(X;M\mid u)] > .019772 n .
```

For example fewer than .0285 bits of mean interior
Alice message entropy per success cannot suffice.
The two conditions constrain the same replies and
must not be added.

At each fresh opening the prior can be arbitrary given
Alice's previous information. This gives the same
one-intervention bound on the sum over adaptively chosen
disjoint groups of **any** sizes when Bob acts once on
each, keeps them separate and uses only classical control
between groups. Put other systems into Alice's vectors
for the estimate on each group. Conditional entropy of
the joint output given all losses is at most the sum
of the corresponding conditional entropies, as in the
[bank proof](triple.md#banks-and-where-the-condition-matters).
No conclusion prices unrestricted distillation beyond
the specified score.

## Checks and limits

Run `python3 -BS checks/length.py`. The [checker](../checks/length.py)
bounds log series by a geometric tail after reducing
to $`[1,2]`$ and bounds the negative exponentials by
successive alternating sums through degree 99. The
terms decrease in magnitude on the tail. Only the
illustrative transcript entropies use floating point.
It verifies the two scalar tangencies, clipping thresholds
and both information gaps.

For a failure of the naive entropy ordering, Alice
chooses independent balanced transversal cuts. Bob
announces the sides on the first two coordinates, leaving
the third intact. Alice can now disclose the complementary
sites of the first two words. The average $`H(X)-H(E)`$
increases from zero to $`\log_2 6`$ bits without changing
the signed score. Revealing whether the third word is
one particular crossing reduces the signed score.
Revealing all three words on that event actually gives
$`-1`$ bit there, since the third survivor is still
ambiguous. The final keep bit in (4) avoids charging
all those labels or paying for a negative score.
The proof does not exclude replies which reveal enough
about losses and little about survivors. It never
assumes that either lab knows the losses.
