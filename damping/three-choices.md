# Three answers still win when the preparation can change

[Research home](../README.md) · [Amplitude damping](README.md) · [Mixtures of two crossing designs](../contents.md#mixtures-of-two-crossing-designs) · [Checks](../checks/README.md#changing-the-preparation)

Can a bit catch up with the [three answers on a biased cycle](biased-cycle.md)
if Alice changes the input to suit the bit? It closes part of the gap.
Even with all six omission probabilities free to move under two
inequalities, **three answers beat every bit**. The bit may assign
a different probability to each of Bob's 25 inputs. Alice can change
which sites she uses and how she replies.

All entries are **ebits per two saved blocks**. Logs are base two.
The table bounds the optimum with a small extra component allowed.

| Bob's first report | Lower bound | Upper bound |
| --- | ---: | ---: |
| Silence | 2.06290729 | 2.06290760 |
| At most two answers | 2.21406445 | 2.216189 |
| Three answers | 2.21747003 | 2.21747035 |
| Any finite number | 2.21747003 | 2.21747035 |

Without the extra component, three answers attain the exact optimum
over every finite alphabet. With it, a [trial on all 100 input words](three-trial.md)
still beats the binary ceiling, even after the labs erase the report.
The [binary proof](bit-price.md) leaves the best bit's exact value open.

The restrictions on the preparation matter. [Unrestricted silence](first-tests.md#two-benchmarks)
already gives $`\log 6=2.58496\ldots`$ on two blocks by choosing
uniform crossings of fixed balanced cuts. The comparison here concerns
one family of inputs in the [specified measurement order](counted.md).

## What Alice can change

On each saved five-site block the state including the loss register is

```math
 \frac1{\sqrt{20}}\sum_{x\ne e}
 |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

Use two blocks. Alice's [public permutation filter](counted.md#what-each-lab-can-do)
sets the joint law of her two unordered pairs A. Given A, the four
orientations have equal squared amplitudes. Call the
surviving sites X and the other sites E. Bob reports S from X. Alice
replies with a pair R of cuts separating the endpoints, using A and S.
One joint reply distribution must work for all four orientations.
Use one positive diagonal square root per actual result, including
in the preparation. Each lab completes its probabilities on every input.

Bob can announce his sides of the cuts, which are fixed at given E,R.
Alice can then recover and announce E without measuring the survivor
inside that row. Distinct survivors give distinct paired basis labels.
By [concentration and the overlap bound](counted.md#what-repetition-costs)
the yield on repetition is $`H(X\mid E,S,R)`$. All outcomes count.

Number the three colors by $`\{0\},\{1,2\},\{3,4\}`$ in this order.
This puts the singleton first by relabeling the earlier cycle. Write

```math
 (a_0^+,a_1^+,a_2^+)=(12,20,01)
```

and let $`a_i^-`$ be the reversed word. Choose the two **omitted**
colors as $`a_i^+,a_i^-`$ with respective probabilities $`r_i,t_i`$.
The six nonnegative probabilities sum to one and satisfy

```math
 p=\sum_i r_i\ge 2/3,\qquad m=r_0+t_0\ge 1/3 .
```

At each position occupy the two remaining colors. For each color
and position a table L specifies one site of that color. Its entries
can be arbitrarily correlated. Its law is independent of the omissions
and orientations. This defines the main law. Allow any further law
on the 100 pair words at mixture weight $`0\le\delta\le10^{-8}`$.
Sum over tables and components before taking the preparation root.
Neither is read out.

## Paying for the names

First use the main law alone. Let U,V be the survivor and loss colors,
and put $`J=(S,R)`$. The [name identity](permutations.md#why-splitting-a-color-into-individual-names-cannot-help)
takes the form

```math
 \begin{aligned}
 H(X\mid E,J)={}&H(X\mid U,E)\\
 &+H(U\mid V,L,J)\\
 &-I(L;J\mid E).
 \end{aligned}
```

Indeed X,E determine A, so adding L to X leaves $`I(X;J\mid E)`$
unchanged. Expand the augmented information starting with L.
Given L, sites and colors are equivalent on the support, and before
measurement $`H(U\mid E)=H(U\mid V,L)=H(U\mid V)`$ by independence.

At index zero the expected number of survivors in a two-site color
is one. At the other indices it is $`3/2`$. Thus the first entropy is
at most $`3/2-m/2\le4/3`$. At fixed L, a cut restricts to an isolation
of one of the three representatives. Forget all other distinctions
for an upper bound. This covers cuts that split colors and all 64
legal cut pairs at each A. Independent uniform names with rules
depending only on colors attain the name allowance at $`m=1/3`$
and make the information penalty zero.

If B bounds the main yield, the enlarged family has upper bound

```math
 (1-\delta)B+4\delta+h_2(\delta).
```

Indeed adjoining the component label costs at most its binary entropy.
The inherited instruments are legal on each component, and given E
there are at most 16 survivors. Use the right endpoint for the bounds
here. Public randomization averages the actual yields.

## Silence and early replies

Use the [silent forecast](extracting-a-bit.md#a-biased-cycle-with-all-sites-restored).
At fixed cut and loss, predict the omission among words differing from
both in each position. Give every compatible word weight one, except
that a reverse cut gives weight two to its reversal. Normalize. This
also predicts the survivor. For each omission and cut the product of the
four reciprocal forecasts is at most 6 for a forward omission and 12
for a reverse one. The [24 checks](../checks/preparation/choices.py)
include diagonal cuts. Cross entropy bounds the color yield by

```math
 \tfrac14[p\log 6+(1-p)\log 12].
```

This is largest at $`p=2/3`$. Set every $`r_i=2/9,\ t_i=1/9`$.
Split each forward omission equally between its two compatible forward
cuts. At a reverse omission use its reversal. Each used cut receives
equal masses from its three omissions, so every forecast is exact.
Adding uniform names gives the main optimum $`2.06290729184695\ldots`$.
If Alice commits to her cuts early, dropping S from the conditional
entropy recovers a silent upper bound even with Bob's test compulsory.

## Pricing all finite alphabets

Fix one answer. Denote its likelihoods on $`ii,a_i^\sigma`$ by
$`d_i,u_i^\sigma`$. At omission $`a_i^\sigma`$ use the following
probabilities for Alice's isolated colors, with i,j,k distinct.

| Probability | Isolated colors |
| --- | --- |
| $`z_i^\sigma`$ | $`ii`$ |
| $`v_i^\sigma`$ | $`a_i^{-\sigma}`$ |
| $`w_{ij}^\sigma`$ | $`a_k^\sigma`$ |
| $`w_{ik}^\sigma`$ | $`a_j^\sigma`$ |

These four words also list the possible survivors. The loss is the
remaining color at each position. Suppress the orientation factor
$`1/4`$. At loss $`a_k^\sigma`$, predict whether the survivor is
$`kk`$ with probability $`P_k^\sigma`$ whenever both kinds occur.
Use the same forecasts across answers. Cross entropy charges
$`D=-\log P`$ for a diagonal survivor and $`B=-\log(1-P)`$
otherwise, with the same indices.

* Survivor $`ii`$ needs this prediction only away from cut $`ii`$.
  Survivor $`a_j^\sigma`$ at omission $`a_i^\sigma`$ can meet
  $`kk`$ only on cuts $`a_i^{-\sigma},a_k^\sigma`$.
* The two off-diagonal survivors at that loss can meet only at cut
  $`a_k^\sigma`$. At a diagonal loss $`ii`$ the only ambiguity
  occurs at cut $`ii`$. These intersections exhaust the [color rows](../checks/preparation/choices.py).

For the remaining two-way ambiguities put
$`F(x,y)=(x+y)h_2(x/(x+y))`$, with $`F(0,0)=0`$. Use

```math
 F(fb,ga)\le2\sqrt{fgab}\le fa+gb .
```

For the first step, $`\sqrt{1-z^2}-h_2((1+z)/2)`$ vanishes at
zero and one. Its derivative starts at zero and its second derivative
has the sign of $`\sqrt{1-z^2}-\ln 2`$, proving nonnegativity.
The second step is arithmetic and geometric means.

On the forward off-diagonal pair use
$`f=r_iw_{ij}^+,g=r_jw_{ji}^+`$ and $`a=u_i^+,b=u_j^+`$.
Use the t weights on the reverse pair. At diagonal loss $`ii`$ take
$`f=r_i z_i^+,g=t_i z_i^-,a=u_i^+,b=u_i^-`$.

Collecting these charges gives the omission weight times the following
sum. Suppress sign $`\sigma`$ on likelihoods and replies.

```math
 \begin{aligned}
 &d_iD_i^{-\sigma}(1-z_i)+u_i(1-v_i)\\
 &\quad+\sum_{j\ne i}u_j B_k^\sigma(v_i+w_{ij}).
 \end{aligned}
```

Replace each parenthesized factor by one. Sum over answers using
completeness on each input. Four times the color yield is at most

```math
 1+\sum_i(r_i W_i+t_i V_i), \quad\text{(1)}
```

```math
 \begin{aligned}
 W_i&=D_i^-+\sum_{k\ne i}B_k^+,\\
 V_i&=D_i^++\sum_{k\ne i}B_k^- .
 \end{aligned}
```

Choose $`P_i^+=1/5,\ P_i^-=1/2`$. The coefficients are independent
of i with $`W_i<V_i`$, so the largest price is at $`p=2/3`$.

## Attaining the price

Use the same weights and names as for optimal silence. On different
survivor colors Bob reports either with probability one half.
On equal colors he reports that color with probability one half and
each other color with probability one quarter. At omission
$`a_i^\sigma`$ and answer s Alice isolates whole colors

```math
 R_s=
 \begin{cases}
 a_i^{-\sigma} & i=s,\\
 a_s^\sigma & i\ne s .
 \end{cases}
```

For answer s, on each sign $`u_s=0`$ and both other likelihoods
are one half. The reply uses $`v_s=1`$ and $`w_{ij}=1`$ for i,j
different from s and each other. The two off-diagonal masses agree
when paired. Against a diagonal survivor their combined odds are
$`2p_\sigma/p_{-\sigma}`$, with $`p_+=2/3,p_-=1/3`$, also when
only one off-diagonal entry occurs since then the diagonal likelihood
halves. All used predictions are exact and no positive charge is lost.
Thus the exact main optimum with names is

```math
 \frac43+\frac14\left(1+\frac53 h_2(1/5)+\frac43\right).
```

[The price a bit must lose](bit-price.md) ·
[All sites, timing and erasure](three-trial.md)
