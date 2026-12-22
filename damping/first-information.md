# What the receiver has to disclose

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

At 32 flags suppose a report with four possible answers has two
features. One answer occurs with probability .17, and another tells
Alice almost exactly which words Bob could have seen. Can they
make up for the rare answer by making the others more informative?

**No.** For a leading tie even the least likely answer must have
probability above .17644. And even if Bob can use **any finite
number of answers**, his report must carry more than 1.663 bits
about the survivor word. These are tests under the actual joint
preparation. Maxima of likelihoods alone do not give either test.

Use [the ordered measurements](four-answers.md) with
$`D=(5/2)^n`$, $`Y=H(X\mid E,S,R)`$ and $`\Delta=\ln D-Y`$ in
nats. Write $`\pi`$ for the actual law of X before Bob's report
and U for the uniform law on all words. At a fixed public
preparation with $`\Delta\le.000781n`$ we get the following
strict lower bounds on $`I(X;S)`$ in **bits per collection**.

| Flags | Bits | Flags | Bits |
| ---: | ---: | ---: | ---: |
| 7–8 | 1.045 | 18–23 | 1.207 |
| 9–10 | 1.041 | 24–27 | 1.449 |
| 11–13 | 1.046 | 28–31 | 1.595 |
| 14–17 | 1.107 | 32–34 | 1.663 |

For four answers at 32 the information test alone leaves less
than .337 bits for the noise $`H(S\mid X)`$. The [general four-answer
theorem](four-answers.md), including the [proofs at seven through
twelve](reversals.md), rules out a four-answer tie at every length.
The information test applies to larger finite alphabets. At seven
flags, a [separate proof](noisy-seven.md) excludes a leading tie
for every finite first report.

## A list drawn after seeing the answer

Let Alice see only s and pick a list of survivor words occupying a
fraction $`\alpha`$ of the **original** probability mass. A list
$`L_s`$ can accept a fraction of an atom on the boundary. The best
probability of accepting the true X is

```math
 C_\alpha=\max\sum_s \mathrm{𝔼}_\pi b_s(X)L_s(X),
 \qquad 0\le L_s\le1,\quad \mathrm{𝔼}_\pi L_s=\alpha .
```

Sort by **likelihood** $`b_s`$ for each s separately. Fill the highest
values first. Consequently the s contribution at optimum is

```math
 \min_{0\le a\le1}\{\alpha a+\mathrm{𝔼}_\pi(b_s-a)_+\}.
```

Indeed each choice of a bounds any list by splitting off its
excess over a. Take a to be the likelihood at the last word filled.
The lists and clipping levels in this argument are mathematical
tests. They do not change the measurement.

### The cost retained after clipping

Use [the same pair law Q on every orientation](three-reports.md#what-the-different-orientations-share)
of a possible answer and reply before Bob's likelihood. Average over
replies with weights $`\mu_s(r)=\sum_a p(a)q_s(r\mid a)`$ and
uniformly over orientations. On one orientation write $`b=b_s`$,
$`m_x=D Q_X(x)`$, $`t=\mathrm{𝔼}_Q b`$, $`P_i=bQ/t`$ when
$`t>0`$. The orientation cost, averaged as above and summed over s,
gives exactly $`\Delta`$. Its two forms are

```math
 \begin{aligned}
 G_i(b)&=D^{-1}\sum_{x\ \mathrm{in\ box}} b(x)
         +t\big[\ln D-1-H_{P_i}(X\mid E)\big]\\
       &=D^{-1}\sum_{x\ \mathrm{in\ box}} b(x)\psi(m_x)
         +\mathrm{𝔼}_Q b\ln b-t\ln t+t I_{P_i}(X;E),\\
 \psi(u)&=1-u+u\ln u .
 \end{aligned}
```

Include unused words and use zero weighted terms at zero mass.
Clip $`b`$ to $`c=\min(b,a_s)`$. Between knots the derivative of
$`\mathrm{𝔼}_Q c\ln c-(\mathrm{𝔼}_Q c)\ln(\mathrm{𝔼}_Q c)`$
in the clipping level is
$`Q(b>a_s)\ln(a_s/\mathrm{𝔼}_Q c)\ge0`$ at positive mean.
The information term multiplied by t is the infimum over loss
laws V of

```math
 \sum_{x:Q_X(x)>0}Q_X(x)b(x)
      D_{\mathrm{KL}}(Q(E\mid x)\Vert V).
```

Each expression is nondecreasing in b. Thus we can keep the
cost for c, plus the first term on the removed likelihood.
Continuity takes care of the endpoints.

Put $`B=\sum_s\min(b_s,a_s)`$ and $`R_0=1-B`$. For each s and
each x there is just one compatible orientation at each reply.
Averaging its $`m_x`$ over those replies gives $`u_x=5^n\pi(x)`$
because the unconditioned pair law for each s is p. The uniform
orientation weight combines with $`D^{-1}`$ to give $`5^{-n}`$.
Jensen's inequality therefore leaves at least
$`\mathrm{𝔼}_U R_0\psi(u)`$ on the removed likelihood, including
prior-null words.

### Two choices of constants

In both cases below the sum of averaged clipped costs is at least

```math
 (1-\lambda)\mathrm{𝔼}_U B+\gamma\mathrm{𝔼}_\pi B
       -M\sum_s a_s,\qquad \gamma=f+\lambda-1 .
```

* At 7–24 take $`f=3/80`$, $`\lambda=1`$ and
  $`M/f`$ equal to the upward-rounded [mean refunds](opposite-chains.md)
  in `MEANS` in [the checker](../checks/opposite_chains.py), in
  millionths. Apply the [one-answer inequality](three-reports.md#what-one-answer-can-recover)
  to each clip. Its maximum is at most $`a_s`$.
* At 32 take $`f=.112624769`$, $`\lambda=.956592234`$ and the
  [shortened price](suffix-prices.md) M bounded above by
  .022529924365. Read $`M`$ as this upper bound. The
  [length checker](../checks/answer_lengths.py) also uses an
  unrounded rational upper bound internally.

For the second case take the [prediction T on the actual loss](three-answers.md#predicting-on-the-actual-loss-row)
and $`Z=-\ln T-\ln D`$. Write $`\mathrm{𝔼}_c`$ for expectation
weighted by the clipped likelihoods without renormalizing. Cross
entropy bounds the sum of clipped costs below by
$`\mathrm{𝔼}_U B-\mathrm{𝔼}_\pi B-\mathrm{𝔼}_c Z`$. At each x the
loss forecast has mass at most one. Thus
$`\mathrm{𝔼}_c e^Z\le\mathrm{𝔼}_U B`$. The scalar comparison
$`-Z+\lambda(e^Z-1)\ge f-e^{Z/2}L(Z)`$ has a nonnegative reward
of mean at most M on each answer before the likelihood. Bound
the clip by $`a_s`$ on this reward and use
$`\mathrm{𝔼}_c1=\mathrm{𝔼}_\pi B`$ to get the claimed estimate.

Put $`K=\gamma-\ln\lambda`$. Adding back the removed cost uses

```math
 \psi(u)-\gamma u-(1-\lambda)
   =\lambda-u+u\ln(u/\lambda)-K u\ge-K u .
```

Hence $`\Delta\ge f-M\sum_s a_s-K\mathrm{𝔼}_\pi R_0`$.
Use the separate threshold formula at $`\alpha=M/K`$ to obtain

```math
 \boxed{\Delta\ge f-K C_{M/K}}.
```

At 32, $`M/K<.19834`$ and success must exceed .77144. With
four labels $`C_\alpha\le 3\alpha+\Pr(S=s)`$ separately for
each s. This gives the .17644 bound using
$`(f-3M-.000781n)/K`$. At 7–24, $`K=f`$ so list success must
be at least $`1-.000781n/f`$.

## Combine the list with an entropy bound

Let P be the law of all actual histories. Form another law Q′
by drawing s independently with its true marginal, then drawing
the pairs, reply and orientations according to
$`p(a)q_s(r\mid a)2^{-n}`$. The ratio of the two laws on the
support of P is $`b_s(X)/\Pr(S=s)`$. Therefore
$`D_{\mathrm{KL}}(P\Vert Q')=I(X;S)`$ in nats.

The following argument uses the same loss prediction Z. Choose
$`\tau>\eta>0`$ and put

```math
 W(z)=\exp\{\tau z-(\tau-\eta)(e^z-1)\}.
```

We have $`\mathrm{𝔼}_P Z\ge-\Delta`$ and $`\mathrm{𝔼}_P e^Z\le1`$,
so $`\mathrm{𝔼}_P\ln W\ge-\tau\Delta`$. Suppose
$`\mathrm{𝔼}_{Q'}W\le B_0`$ and $`W\le W_*`$.

At 7–24 extend both laws by the same accept/reject coin for the
maximizing list. The acceptance event A′ has probability $`\alpha`$
under Q′ and at least $`p_*=1-.000781n/f`$ under P at the proposed
deficit. Use the variational inequality for relative entropy on
$`\ln W+v\mathbf{1}_{A'}`$ for $`v\ge0`$, or use Jensen after changing
measure. This gives

```math
 I(X;S)\ge-\tau\Delta+v p_*-
          \ln\big(B_0+(e^v-1)\alpha W_*\big).
```

When $`q_*=\alpha W_*/B_0 < p_*`$, optimize v to add the binary
relative entropy $`d(p_*\Vert q_*)`$ to $`-\tau\Delta-\ln B_0`$.
Otherwise take $`v=0`$, as we also do from 25 onward. At seven the
first two terms of this last expression give less than .51 bits.
The list increases the guarantee above 1.074 bits.

## Check the eight rows

[The data](../checks/information_scores.json) specify prefix length
m, last n, $`\tau,100\eta`$, two price coefficients F and G in
thousandths and 19 signed cosine coefficients in billionths from
frequency zero. Use

```math
 B_0=(F+G)(.99494)^{n-m},\qquad
 W_*=\left(1-\frac{\eta^2}{2(\tau-\eta)}\right)^{-1}.
```

For $`z\le0`$ the exponent of W is at most $`\eta z`$. For
$`z\ge0`$ use $`e^z\ge1+z+z^2/2`$, maximize the resulting
quadratic and bound $`e^x\le1/(1-x)`$ for $`0\le x<1`$. This
proves the second bound. The first uses the [signed path
comparison](signed-tail.md) on each answer before applying the
likelihood, then averages with $`\Pr(S=s)`$. Check

```math
 L(z)=\sum_j h_j\cos(jz/2)\ge e^{g(z)},\qquad
 g(z)=(\tau-1/2)z-(\tau-\eta)(e^z-1).
```

Then $`W(z)\le e^{z/2}L(z)`$. Use absolute coefficients only
in the path comparison. The [program](../checks/message_cost.py)
checks $`L\ge10^{-5}`$ by Bernstein subdivision. For
$`|z|\ge3`$, endpoint values, derivatives and concavity bound g
above by $`-12`$. Inside, the second derivative of $`L-e^g`$ is at
most $`\sum_j|h_j|j^2/4+2\tau`$. Indeed the additional positive
term is at most $`(\tau-\eta)e^{z+g}`$, where
$`z+g\le(\eta+.5)^2/(2(\tau-\eta))<1/2`$ by the same exponential
inequalities. Use this curvature bound for the chord test.
Enclose the exponential at the endpoints by rounding the exponent
up to at least $`-12`$, dividing by four and taking the fourth
power after the series bound. The logarithms use 60 odd terms of
the inverse hyperbolic tangent series and a geometric tail. Divide
the lower bound in nats by an upper bound on $`\ln2`$.

```sh
python3 -BS checks/opposite_chains.py
python3 -BS checks/message_cost.py
python3 -BS checks/answer_lengths.py
```

For the underlying cost and path calculations use the
[full checks](../checks/README.md). The lists provide necessary
conditions. A protocol passing the tests still has to preserve
enough coherence on the actual histories.
