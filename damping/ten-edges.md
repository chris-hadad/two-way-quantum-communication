# A uniform strict loss on the balanced segment

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

## Statement

Prepare independent five-site flags. Designate two sites H and
three L. Give **each unordered pair** one of these masses.

| Pair | Count | Probability |
| --- | ---: | ---: |
| HH | 1 | $`d`$ |
| HL | 6 | $`(.4-d)/3`$ |
| LL | 3 | $`(.2+d)/3`$ |

At every positive length and every fixed $`0\le d\le.1`$, let Bob
make **any** finite stochastic report on the whole survivor word.
Given this report Alice can make **any** joint stochastic reply on
her entire pair word, specifying a separating cut on each axis.
Use the actual probabilities as squared entries of diagonal local
operators, one square root per outcome. The
[physics and rate argument](counted.md) applies with the
new preparations. The remaining yield per flag on repetition is

```math
\frac{Y}{n\ln 2}< 1.320800\quad\text{ebits}.
```

At $`d=.01`$ this is less than **1.32075438**. A leading win over
three rails needs more than $`5\log_2(3)/6=1.32080208\ldots`$.
The two constructions have the following outward upper bounds
on the coefficient of survival in ebits per channel use.

| Input | Direct | Split |
| --- | ---: | ---: |
| Whole segment at fixed d | .528320 | .52832031 |
| One percent | .52830176 | .52830891 |
| Uniform ten pairs | .528148 | .52821281 |

The three-rail code gives .5283208335… on the same scale. The comparison
is uniform in the length and the message alphabets. It concerns
a specified order of operations. An unrestricted capacity claim,
an optimum at fixed survival or even optimality of omission
within this family would require more.

The same uniform bounds in the first row hold with **different**
parameters and site names at every position in $`[0,.016]`$, and
separately with all parameters in $`[.016,.1]`$. The second proof
also covers $`[.01573,.1]`$ with a smaller uniform margin when
used down to its own left endpoint. A bank spanning both outer
ranges has an [additional comparison](variable.md). The
uniform fixed-d conclusion never needs to add bounds proved
for different portions of the same message.

To verify the two ranges, run the [complete ten-edge
check](../checks/README.md#all-ten-edges) in addition to
the Python replay. Both the numerical certificates and
the information inequalities below are needed.

[The general capped design proof](balanced.md) covers
every fixed law with the stated degrees and pair cap,
including this segment. It gives a smaller uniform margin
over its larger domain.

## Why two arguments

Take nats and put $`C=\ln(5/2)`$, $`c=5\ln(3)/6`$,
$`\kappa=C-c=.000780491317\ldots`$. With pair, survivor and
loss words $`A,X,E`$, let $`F=(S,R)`$ be the transcript, in that
order, and D the survivor sides. Write $`Y=H(X\mid E,F)`$.
Draw W independently from the conditional distribution of X
at this **same** $`E,F`$. Write $`B_i=\{W_i,E_i\}`$. The sides are
unchanged. Given the redrawn pairs, transcript and sides one
recovers both the loss and the new survivor. By exchange and the
order of the reports

```math
\begin{gathered}
 H(X\mid B,F)\\
 =H(D\mid B,F)+H(X\mid E,W,F)
             \\
 =H(X\mid A,S)+Y.
 \end{gathered}
```

As X is uniform and the orientations are independently fair
given A, this gives

```math
\Delta=nC-Y=I(A;S)+I(X;B,R\mid S).
 \quad\text{(1)}
```

Both arguments need a deficit strictly greater than $`n\kappa`$.
They both keep the actual five-name first likelihood even on the
rarest pair. Their ways of using the second history are different.

* At larger HH weights, pass one survivor through the
  physical pair channel again. Its conditional law given
  the other history retains a detectable deviation from
  the original pair law. The [projection proof](projection.md)
  uses a second moment at the actual loss.
* Near zero, estimate what the report must already have
  disclosed on a random selection of positions. Then
  bound every remaining position by two predictions on the
  same cut. One correction cancels on exchanging histories.
  The [integer calculation](ten-check.md) tests all fine
  likelihoods and covers the entire space of coarser
  survivor probabilities.

## First prediction and orientation on the other draw

Here are the shared information identities for the
[early](selection.md) and [late](other-side.md) estimates.

Fix an independent
order, let $`Z_i=(S,X_{< i})`$, and write

```math
\begin{aligned}
 H_i&=H(X_i\mid Z_i),\\ T_i&=H(X_i\mid A,Z_i),\\
 Y_i&=H(X_i\mid E,F,X_{< i}),\\ J_i&=I(X_i;B,R\mid Z_i),\\
 T'_i&=H(D_i\mid B,F,X_{< i}),\\
 Y'_i&=H(X_i\mid B,F,X_{< i},D_i).
\end{aligned}
```

Then $`J_i=H_i-T'_i-Y'_i`$. Exchanging histories after keeping
only the earlier **sides** gives

```math
\begin{aligned}
 T'_i&\le H(D_i\mid B,F,D_{< i})\\
     &=H(D_i\mid A,F,D_{< i})=T_i.
 \end{aligned}
```

Indeed the earlier sides and original pairs recover the
earlier survivors. The reply adds no information about a
survivor once the original pairs and first report are known.
The other
conditioning for $`Y'_i`$ already gives the present loss from
the redrawn pair and side. The same forecast from $`Z_i`$, cut
and loss has mean log loss $`P_i`$ at least both $`Y'_i`$ and
$`Y_i`$. Consequently

```math
\begin{gathered}
 J_i+\epsilon(c-Y_i)\\
 \ \ge\
 H_i+\epsilon c-(1-\lambda)T_i\\
 -\lambda T'_i-(1+\epsilon)P_i .
 \end{gathered} \quad\text{(2)}
```

The slack is the sum of
$`(1-\lambda)(T_i-T'_i)`$, $`P_i-Y'_i`$ and
$`\epsilon(P_i-Y_i)`$. Use $`\lambda=0`$ for an early position
and $`\lambda=.10`$ for a late one, fixed before seeing the data. The comparison
of the orientation entropies can [reverse at an individual
survivor prefix](other-side.md#why-the-order-must-be-fixed).
All forecasts on the right can still be chosen from the
information actually available to their predictors.

Let $`L_i=I(D_i;A\mid F,D_{< i})`$ and
$`U_i=H_i-T_i-H(X_i\mid F,X_{< i},D_i)`$. Splitting at the
current side gives
$`U_i=I(X_i;R\mid Z_i)+I(D_i;A\mid F,X_{< i})`$.
Since $`A,F,D_{< i}`$ recover $`X_{< i}`$, the last term is
at most $`L_i`$. By exchange and data processing,
$`\sum_i L_i=I(D;B\mid F)\le I(X;B\mid F)`$. Thus

```math
I(A;S)+\sum_{\mathrm{early}}U_i+\sum_{\mathrm{late}} L_i\le\Delta .
 \quad\text{(3)}
```

Also the sum on any subset of
$`𝔼 D_{\mathrm{KL}}(P_{B_i\mid X,S}\Vert p_i)`$ is at most
$`I(B;X,S)\le\Delta`$ by the unconditional product law of B
and (1). Here $`p_i`$ is the original pair law.

## Contributions of the two parts

Take $`\epsilon=.0036`$, $`\eta=\alpha=.17`$, $`\gamma=.10`$.
Choose an independent random order and select position i
independently with probability $`\rho_i`$. Bring selected
positions to the front, preserving relative order in each
part. This is only the order of an entropy calculation.

The [early proof](selection.md)
bounds

```math
\begin{gathered}
 (1+\alpha)I(A;S)+
 \\
 𝔼\sum_{\mathrm{early}}[J_i+\epsilon(c-Y_i)+\alpha U_i]
 \\
 \ \ge\ \sum_i \rho_i(1+\alpha)e_i .
 \end{gathered} \quad\text{(4)}
```

It uses the forecast in (2) at $`\lambda=0`$, plus a
second forecast that sees the side without the loss. The
same placement must price both orientations. Replacing
an observed pair by an erasure that sometimes reveals
the survivor charges the first message once. A convex
compensation term pays for the supports where a plain
erasure comparison is too costly. The [early program](../checks/ten_prefix.cpp)
checks both tests. Use the first four forecast bands,
stopping at the .016 knot in band four.

For a late position, add to the left side of (2) the side
payment $`\eta L_i`$ and the new-edge divergence times
$`\gamma`$. Add a zero-mean exchange correction

```math
[a+\eta\ln s]_+
 ({\mathbf{1}}_{B_i\in LL}-{\mathbf{1}}_{A_i\in LL}),
 \qquad a=.024 ,
```

where s is the larger side probability given $`F,D_{< i}`$.
That information is identical on both draws. The mean is
taken **before** any restriction to particular survivor
prefixes. For $`T'_i`$ use subprobability forecasts on the
redrawn pair with a height for each loss and cut, normalized
by an upper bound on the sum of its two heights. The
exponential tilt of the new pair cancels this denominator.
The [scalar comparisons](other-side.md) bound the extra
charges on HL and LL. Equation (2) already supplies the
orientation substitution. Charging that substitution again
would weaken the result.

At given $`Z_i`$ use $`q=P(X_i\mid Z_i)`$. Also give the
analyst the later pairs and write f for the refined
survivor law. On an edge xe, the two directed weights are
$`f_x K_{xe}, f_e K_{xe}`$ with $`K_{xe}=5p_{xe}/2`$.
A single likelihood averaged over the later orientations
works at **all** incident edges. The earlier unobserved pairs
and the stochastic reply contribute a common factor on
reversal. The same cut must serve both orientations. The
fine prices apply to every such f and $`𝔼(f\mid Z_i)=q`$.
The [integer certificate](ten-check.md) proves a lower bound
on the resulting expression of

```math
\ell+b_i(q(H)-.4),\qquad \ell=.000712,
```

with b linear from .004800 at zero to .004450 at .016.
This uses the two endpoint checks before interpolation
and the full posterior simplex. The linear term vanishes
in expectation. No probability is discarded.

Adding (4) and the late comparisons using (1)–(3) gives

```math
\begin{gathered}
 M\Delta+\epsilon(nc-Y)\\
 \ge
 \sum_i[\ell+\rho_i((1+\alpha)e_i-\ell)],\\
 M=1.27 .
 \end{gathered} \quad\text{(5)}
```

The [scalar join](../checks/ten_join.py) subtracts $`M\kappa`$ per
position and divides by $`M+\epsilon`$. Both factors in
the product on the right of (5) are positive affine
functions between successive early knots. The log of
the product is concave, so its minimum occurs at a knot.
The smallest guaranteed gap below c exceeds .00000145522
nats per flag. At one percent $`\rho=.15835`$ and $`e=.002343`$
give more than .00003306946 nats, or .000047709 bits.

## The other end of the interval

From (1), sample fresh pairs V independently given X
with the same channel $`K`$ on each axis. Then
$`I(V;S)=I(A;S)`$, so

```math
\Delta\ge I(V;B,F)\ge\sum_i I(V_i;B,F).
```

By exchange, this is the same projection as drawing from
W and retaining the original A,F. At fixed A,F, the
redrawn W must be on the original side. A correction
depending on the loss and side has nonpositive mean
because the two survivors are iid conditional on the loss
word and transcript. The [second range](projection.md) gives the full argument
and its verified lower bounds.

The three Bernstein coefficients on $`[.01573,.03]`$ are
$`.000780510,.000820,.000875`$. This quadratic increases,
and at .016 its excess over $`\kappa`$ exceeds .0000015186.
On the next two intervals every coefficient is at least
.000800. At .1 the lower bound is .001080. These estimates
establish the remaining range and the table above.
No equality of contribution per position is assumed.
