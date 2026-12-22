# A signal on one or two positions

[Research home](../README.md) · [Amplitude damping](README.md) · [Seven and eight saved blocks](../contents.md#seven-and-eight-saved-blocks) · [Checks](../checks/README.md#eight-tests)

A first report that leaves many [effective survivor words](eight-tests.md)
can still fail by revealing too little about **individual letters
and pairs of letters**. The following test takes only Bob's
likelihood table as input. If it fails, changing Alice's
preparation or reply cannot restore the three-rail slope.

Feed Bob a uniform test word on eight positions. An observer
sees the report and chooses a score for the word. Each score
is a sum of functions involving at most two positions each.
It must have mean zero and root mean square at most one on
fresh uniform words. **The best mean score must exceed .07383**
for a tie in the [ordered experiment](first-tests.md).
The observer can choose a different score for every answer.

## Calculating the score

Use $`N=5^8,\ M=256`$, and let U be the uniform word law.
Write the uniform answer probabilities and word posteriors as

```math
 \lambda_s=N^{-1}\sum_w b_s(w),\qquad
 \nu_s(w)=b_s(w)/(N\lambda_s).
```

Omit all-zero columns. These probabilities can differ from
the physical probabilities, even in which answers occur.
Let $`L_s`$ be the norm of the orthogonal projection of
$`N\nu_s-1`$ onto the score space in $`L^2(U)`$.
By Cauchy and the normalized projection, the optimum mean
score is $`L=\sum_s\lambda_s L_s`$.
For the marginal densities $`f_i=5\nu_{s,i}`$ and
$`f_{ij}=25\nu_{s,ij}`$, compute

```math
 L_s^2=\sum_i\mathrm E_U(f_i-1)^2+
       \sum_{i < j}\mathrm E_U(f_{ij}-f_i-f_j+1)^2 .
```

Each interaction integrates to zero in either variable. Thus
all terms are orthogonal, and the residual after subtracting
these components has zero conditional mean on every pair.

For the [actual deficit](eight-tests.md#one-experiment-and-two-extra-draws)
in nats per bank we prove

```math
 \Delta\ge\sum_s\lambda_s[.009472-.04372 L_s]_+
             \ge [.009472-.04372 L]_+ .
```

Here $`[t]_+=\max(t,0)`$. The last expression exceeds .006244
at $`L=.07383`$. A stochastic remapping of the probabilities
cannot increase L, since each new centered density is a conditional
average of the old ones and the projected norm is convex. Always
sum likelihoods **before taking square roots**. Reading a finer
outcome and then erasing it is a different measurement.

The stronger sum can decrease under remapping. Give a common
report with probability .8 and otherwise identify the first
letter. The norms are 0 and 2 respectively, giving the sum
.0075776. Redistribute the common answer uniformly among the
five letter answers. Each norm becomes .4, the stronger sum
vanishes and L stays .4.

## An example with positive likelihoods

Take the eight columns $`v_i=(1,a,b)`$ over the field of
five elements in lexicographic order for $`0\le a,b\le2`$,
omitting $`(1,1)`$. Put $`T(w)=\sum_i w_i v_i`$. Use
250 labels $`(t,\sigma)`$, where t ranges over the 125 triples
and $`\sigma`$ is a sign, with probabilities

```math
\begin{aligned}
 b_{t,\sigma}(w)&=(.99\,\mathbf{1}_{T(w)=t}+.01/125)
                        (1+\sigma g(w_1,w_2))/2,\\
 g(a,b)&=\begin{cases}.14 & a=b,\\-.035 & a\ne b.\end{cases}
\end{aligned}
```

The probabilities are positive and sum to one at each w.
Every nonzero linear functional vanishes on at most three
columns, [checked for all 124 choices](../checks/eight-tests/signal.py).
Thus any four remaining columns span the triple space. T stays
uniform with any four letters fixed. For any pair of positions,
fix those letters and the first two. Averaging the first factor
gives $`1/125`$. Since g has zero row and column means, each
answer has weight $`1/250`$. Only the first pair has a nonuniform
pair marginal, with density $`1+\sigma g`$.

Each $`L_s=.07`$, even though a single cell differs from
uniform by 14 percent. Thus $`\Delta\ge.0064116`$ under every
preparation and reply. The full density can vary strongly here.
Independence of T and the first two letters gives
$`\mathrm E_U(N\nu_s)^2=(1+124(.99)^2)(1+.07^2)>122`$.

## From a physical reply to a box

For fixed s give reply r the weight
$`\mu_s(r)=\sum_a\pi(a)q_s(r\mid a)`$ **before** applying Bob's
likelihood. At positive weight let
$`Q(a)=\pi(a)q_s(r\mid a)/\mu_s(r)`$. This one law applies
through all 256 orientations of the pair word.

An orientation here specifies the side of each cut containing
the survivor. The chosen sides form a box of words. Under Q
write W for the selected corner and E for the opposite corner.
W in this argument is local to the box. Put $`D=N/M`$, and let

```math
 u=D^{-1}\sum_{w\text{ in box}} b_s(w),\qquad
 v=\mathrm E_Q b_s(W),\qquad P=Q b_s(W)/v
```

where P is used only at positive v. Assign to this box

```math
 C=u-v+v(\ln D-H_P(W\mid E)).
```

Take $`C=u`$ at $`v=0`$. The boxes partition all words, with
u summing to $`M\lambda_s`$. The v terms sum to M after
averaging over r with $`\mu_s`$ and summing over s, by the
common preparation and complete likelihoods. Given the reply,
E identifies the opposite survivor sides, so the weighted
conditional entropy is exactly the physical one. Hence

```math
 \Delta=\sum_{s,r}\frac{\mu_s(r)}M\sum_{\mathrm{boxes}}C,
 \qquad \frac{u}{M\lambda_s}=\nu_s(\mathrm{box}).
```

For box size m take $`q=D/m`$. Rank gives
$`C\ge u-v+v\ln q`$. Forecast W at each E proportionally
to $`b_s`$ on the box. Cross entropy gives

```math
\begin{aligned}
 C&\ge\mathrm E_Q d(b_s(W),u)=d(v,u)+vD_{\mathrm{KL}}(P\Vert Q),\\
 d(v,u)&=u-v+v\ln(v/u).
\end{aligned}
```

Use $`d(0,u)=u`$, with $`u=0`$ forcing $`v=0`$.
For $`1 < q < e`$ the rank bound decreases up to $`v/u=q`$
and the divergence bound increases thereafter. Thus

```math
 C\ge u\,g(q),\qquad
 g(q)=\begin{cases}
 0 & q\le1,\\
 1-q+q\ln q & 1 < q < e,\\
 1 & q\ge e.
 \end{cases}
```

## Why two-letter scores suffice

For each s,r the [box proof](eight-boxes.md) gives a polynomial
F in the side indicators of degree at most two, or a mixture
of such polynomials, with

```math
 C\ge uF,\qquad \mathrm E_U F\ge.009472,\qquad
 \mathrm{Var}_U F\le.04372^2 .
```

The same polynomial or mixture works on every box of that
reply. Divide the sum of the charges by $`M\lambda_s`$.
The resulting lower bound is

```math
 \mathrm E_{\nu_s}F
 =\mathrm E_U F+\langle N\nu_s-1,F-\mathrm E_U F\rangle_U
 \ge .009472-.04372 L_s .
```

Each charge is also nonnegative. Take the positive part,
average with $`\mu_s`$ and then with $`\lambda_s`$. This
proves the claimed bound, including when the choice of F
depends on the physical reply and Q.
