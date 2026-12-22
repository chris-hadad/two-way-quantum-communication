# A fully noisy bit with quartic odds

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

Bob can help Alice choose cuts even when **both answers are possible on
every input**. He sends one bit for a whole bank of saved [five-site
flags](experiment.md#the-experiment). Alice waits for the answer and
then decides how to separate the two sites of each occupied pair.

| Saved flags in the bank | Extra ebits per saved flag above the early ceiling |
| ---: | ---: |
| 700,000 | $`>1.19374\cdot10^{-12}`$ |
| 2,800,000 | $`>2.66238\cdot10^{-11}`$ |

Choosing cuts before the report has ceiling $`\log_2(6)/2`$ ebits per
saved flag, even allowing a different preparation and omitting Bob's
report entirely. The second guarantee exceeds the
[displayed gain of the four-million-flag calculation](bank-cycle.md#replay-and-implications)
by over 9%. These are comparisons of **lower bounds**. The intervals for
the actual yields overlap. Both new designs fall short of the leading
rate of three rails at high loss.

The [earlier report](bank-bit.md#the-actual-experiment) had a single
residue at which the rare outcome was impossible. Here its odds are
a positive quartic in the centered residue of a sum of marks.
We also change how we value the reply to a rare outcome. On cuts that separate the two marked
sites, the survivor's side has a nonzero average mark. Keeping this
average lets the comparison use information about the whole pair.

## The two experiments

Use the following exact parameters. Logs in the proof are natural.

| Quantity | 700,000 flags | 2,800,000 flags |
| --- | ---: | ---: |
| Groups $`m`$ of two flags | 350,000 | 1,400,000 |
| Shift denominator $`d`$ | 610 | 960 |
| Pair modulus $`M`$ | 8192 | 16384 |
| Pair cutoff $`R`$ | 2500 | 5000 |
| Survivor scale $`b`$ | 200 | 400 |
| Odds coefficients $`(a_0,a_2,a_4)`$ | (7567, 1384, 81) | (33238, 9698, 976) |
| Reference probability $`\beta`$ | .009260 | .045200 |
| Row scales $`z_0,z_c`$ | 196, 195 | 393, 391 |
| Rare quadratic $`A_0`$ | .046240 | .067150 |
| Common quadratic $`A_c`$ | −.000441 | −.003380 |
| Common linear $`D_c`$ | −.000519 | −.005060 |

Set $`n=2m`$, $`J=M/2`$ and $`B_*=\ln(6)/2`$. In group $`i`$ and position
$`j`$, Alice has the unordered pair $`A_{ij}=\{X_{ij},E_{ij}\}`$, Bob has
the survivor $`X_{ij}`$ and the inaccessible loss is $`E_{ij}`$. Given the
pairs, orientations are initially independent and fair. Mark the five
sites by $`f=(1,-1,0,0,0)`$. Put

```math
V_i=\prod_{j=1}^2\sum_{x\in A_{ij}} f(x),\qquad
U_i=\prod_{j=1}^2 f(X_{ij}).
```

Alice uses the centered residue $`y`$ of $`\sum_i V_i`$ modulo $`M`$.
Bob uses the centered residue $`u`$ of $`\sum_i U_i`$ modulo $`J`$.
Either choice at a tied endpoint gives the same rule. Bob's rare
outcome has probability

```math
H(u)=\frac{P_4(u)}{10^6+P_4(u)},\qquad
P_4(u)=a_0+a_2(u/b)^2+a_4(u/b)^4.
```

The other probability is $`1-H(u)`$. For every residue in both experiments
$`1/150< H(u)<19/20`$, including the antipode. Neither sum is announced.

### How Alice chooses cuts

Specify a cut by its smaller side of two sites. For each
$`s=0,+1,-1`$, define a law $`B_s`$ on one group. Set $`w=16/(d+7)`$,
$`t=1/d`$ and $`B=B_0`$.

1. Each of the nine tuples of two neutral cuts has probability
   $`(1-w)/9`$. Both small sides consist of unmarked sites.
2. Each of the 36 split tuples has probability $`w(1+s\chi)/36`$.
   Both small sides contain one marked and one neutral site, and
   $`\chi`$ is the product of their two marks.
3. Given the cuts, choose a uniform crossing pair (one endpoint on each
   side) and orient it fairly, independently on the two axes.

Every pair word has positive probability. A pair with just one marked
site admits three split cuts, two with its mark on the small side.
With zero or two marked sites the average small-side mark is zero.
Thus the split bias is $`V_i/9`$. On $`V_i\ne0`$ the fraction of the
unsigned mass due to split cuts is $`(w/4)/[(1-w)4/9+w/4]`$.
Multiplying by $`1/9`$ gives $`t`$. Consequently

```math
B_s(A_i)=B(A_i)(1+stV_i),\qquad
q_s(C\mid A)=\prod_i B_s(C_i\mid A_i),
```

where $`C_i`$ denotes the two cuts. Alice uses these conditional
probabilities after preparing **one** pair law $`p`$ before Bob speaks.

* On rare she reports cuts with probability $`q_0(C\mid A)`$. Set
  $`s=0`$ and $`r_{0y}=1`$.
* On common she reports a sign $`s=\pm1`$ and cuts with joint probability
  $`r_{sy}q_s(C\mid A)`$. This is Alice's sign. Bob sends only
  his one bit.

### Computing the preparation and sign probabilities

Let $`F_{ij}`$ be the side opposite the loss in its cut. The Cartesian
product of these sides gives a box of possible survivors of size
$`W_C=\prod_{ij}|F_{ij}|`$. Define

```math
L=\ln W_C-nB_*,\qquad \ell_s=\sum_i\ln(1+stV_i).
```

For the rare outcome use the conditional mean of $`V_i`$ under $`B`$
given cuts and losses,

```math
Z_{0i}=\prod_{j=1}^2\left(f(E_{ij})+
             \frac{\sum_{x\in F_{ij}} f(x)}{|F_{ij}|}\right).
```

Indeed the reference survivors are independent and uniform on their
sides. On common use $`Z_{ci}=Z_{0i}`$ on neutral tuples and zero on
split tuples. On a neutral tuple each side has zero total mark, so
$`Z_{0i}`$ is simply the product of the two lost marks. Write
$`T_h=\sum_i Z_{hi}/z_h`$ for $`h=0,c`$. The row weights use

```math
v_0=A_0T_0^2,\qquad v_s=A_cT_c^2+sD_cT_c\quad(s=\pm1),\qquad
\lambda_s=\ln𝔼_{B_s^m} e^{v_s}.
```

These quantities enter a calculation over all possible histories.
No operation requires knowing the losses in advance.

For the next expectations draw the pairs from **the same** $`B^m`$
for every sign and orient fairly. Write $`a_y`$ for the probability of
the residue and $`𝔼_y`$ for expectation given it, using $`q_s`$
for cuts in a term indexed by $`s`$. Put $`b_0=H`$ and
$`b_{+1}=b_{-1}=1-H`$. With $`D_{\mathrm{Ber}}`$ the relative entropy
of Bernoulli laws, set

```math
\begin{aligned}
 k_y&=𝔼_y H,\qquad d_y=𝔼_y D_{\mathrm{Ber}}(H\Vert\beta),\\
 c_{sy}&=𝔼_y[b_s(L+\ell_s+v_s-\lambda_s)],\\
 j_{sy}&=c_{sy}/(1-k_y),\qquad
 r_{sy}=\frac{e^{j_{sy}}}{e^{j_{+y}}+e^{j_{-y}}}\quad(s=\pm1),\\
 g_y&=c_{0y}-d_y+(1-k_y)\ln\left(\frac{e^{j_{+y}}+e^{j_{-y}}}{2}\right),\\
 N&=\sum_{|y|\le R}a_y e^{g_y},\qquad
 p(A)=B^m(A)\mathbf{1}_{\{|y|\le R\}}e^{g_y}/N .
\end{aligned}
```

The cutoff defines the input. No collected bank is rejected for its
residue. Use fair common signs off the retained set. Starting with
uniform pairs, Alice can announce a tuple $`\sigma`$ of site permutations
with squared diagonal entry $`10^n p(\sigma^{-1}A)/120^n`$. Exactly
$`12^n`$ tuples take any one pair word to another. Thus all columns sum
to one and every outcome has probability $`120^{-n}`$. Relabel in the
announced coordinates, which merely reindexes the loss sum. The two
subsequent kernels are complete on every local input. Take one positive
square root per actual outcome, retaining coherence across all terms
of a probability. In particular no finer label from the reference
construction is recorded.

## Why waiting wins

Given the preparation announcement, the actual cell probability is
$`P(X,E,C,s)=p(A)2^{-n}b_s(X)r_{sy}q_s(C\mid A)`$. In the row
$`W=(E,C,s)`$ Bob's survivor sides are already fixed. He can announce
them and Alice can read and announce the opposite endpoints of her
pairs. These are the losses. Within each resulting pure row distinct
survivors have distinct labels in both labs. The cell probabilities
normalized on the row are the Schmidt probabilities.

Thus $`Y=H_P(X\mid W)`$ nats per bank is the exact asymptotic yield for
this continuation. Concentrate the pure states on repetition. For the
converse dephase each row in its Schmidt basis. The separable comparison
has mean relative entropy $`Y`$, so the [overlap bound](counted.md#what-repetition-costs)
applies even to joint distillation. Use rank one on abort. For variable
ranks require vanishing mean infidelity and a sublinear expectation of
infidelity times log rank, the latter automatic for uniformly linear log
ranks.

Give each row the probability $`Q(W)=\pi_s e^{v_s-\lambda_s} B_s^m(E,C)`$
where $`\pi_0=\beta`$ and $`\pi_{\pm1}=(1-\beta)/2`$. The normalizers
make this a probability law. Under the reference the survivor is
uniform on the full box given the row. At every positive actual cell,

```math
\ln\frac{Q(W)}{P(X,W)}
 =nB_*+L+\ln N-g_y+\ell_s+v_s-\lambda_s+
                  \ln\frac{\pi_s}{b_s r_{sy}} .
```

At fixed $`y`$ the last term averages to
$`-d_y-(1-k_y)D(r_y\Vert\mathrm{fair})`$. Here $`r_y`$ is the two-sign
law. Substituting $`\ln r_{sy}=j_{sy}-\ln(e^{j_{+y}}+e^{j_{-y}})`$
shows that adding $`c_{0y}+\sum_{s=\pm1}r_{sy}c_{sy}`$ gives exactly
$`g_y`$. Its cancellation leaves $`nB_*+\ln N`$. Replacing the numerator
by $`P_W(W)`$ adds the row divergence to the average. Grouping rows by
Bob's bit gives the lower bound, and the log size of each box gives
the upper bound. With $`p_0=P(s=0)`$,

```math
G:=\ln N+D_{\mathrm{Ber}}(p_0\Vert\beta)
 \ \le\ Y-nB_*=\ln N+D(P_W\Vert Q)
 \ \le\ 𝔼_P L .
```

Any separating cuts chosen **before** the report have ceiling $`nB_*`$.
At a fixed pair and cut, the two orientations are fair and the product
of the side sizes is at most six. Requiring the report after this
choice can only reduce the conditional entropy. A fixed two-versus-three
cut and independent uniform crossing pairs attain the omission ceiling.

### Checks on the same input

Keep $`p`$ fixed. If Bob stays silent, Alice can always use the common
sign and cut rule. In the row comparison use the two $`B_s^m`$ with
fair signs and omit the factor $`e^{v_s-\lambda_s}`$. Now $`L`$ has mean
zero by fair orientation. The gain is at least

```math
O=\ln N+𝔼_p\left[
 \sum_{s=\pm1}r_{sy}\ell_s-g_y-D(r_y\Vert\mathrm{fair})\right].
```

If Bob must send his bit after these cuts are chosen, the reduction
equals $`I(X;\mathrm{bit}\mid E,C,s)`$, where $`s`$ now denotes just
the early sign. His bit depends on $`X`$ alone. The reduction is thus at
most $`I(X;\mathrm{bit})`$. Averaging the divergence to the reference
bit gives $`D_*:=𝔼_p d_y=I(X;\mathrm{bit})+D_{\mathrm{Ber}}(p_0\Vert\beta)`$,
so $`O-D_*`$ is an attainable early lower bound. A negative lower bound
leaves open whether an optimal early choice on this input incurs a loss.

The [integer calculation](quartic-check.md) gives these strict bounds
in nats per bank, except for the probability.

| Quantity | 700,000 flags | 2,800,000 flags |
| --- | ---: | ---: |
| $`p_0`$ | (.00925724, .00925725) | (.04519377, .04519378) |
| $`\ln N`$ | (.0000005787951, .0000005787952) | (.0000516714563, .0000516714564) |
| $`G`$ | > .0000005792089 | > .0000516719055 |
| $`𝔼_P L`$ | (.00087846697, .00087846698) | (.01027304511, .01027304512) |
| $`D_*`$ | (.00034873361, .00034873362) | (.00401277940, .00401277941) |
| $`O`$ | > −.000003824055 | > −.000241972281 |
| $`O-D_*`$ | > −.000352557674 | > −.004254751682 |

Two changes isolate the effect of the replies.

* **Dilute the rare outcome.** Keep both reply rules and replace
  $`H`$ by $`\rho H`$. The joint law is affine in $`\rho`$ and conditional
  entropy is concave. At zero we have exactly the omission rule.
  Consequently the gain is at least $`\rho G+(1-\rho)O`$. Throughout
  $`.9\le\rho\le1`$ this exceeds .0000001388825 and .0000223074868
  nats per bank respectively.
* **Swap the two replies.** Keep Bob's original probabilities and move
  the sign choice with the common rule. The mean box excess becomes
  exactly $`-𝔼_P L`$. Indeed adding the original and swapped
  experiments weights each reply by one at every survivor, restoring
  its zero mean over orientations. Even perfect use of the swapped boxes
  loses at least $`𝔼_P L+O-D_*`$ to the compulsory early rule,
  over .00052590 and .00601829 nats respectively.

## What an extra record costs

In a positive row the reference gives every cell in the box positive
mass. Both report probabilities and the selected sign weight are positive.
Thus only the pair cutoff can remove cells. The rank is the sum of the
coefficients at $`|y|\le R`$ in

```math
\prod_i\left(\sum_{(x_1,x_2)\in F_{i1}\times F_{i2}}
 z^{\prod_{j=1}^2(f(E_{ij})+f(x_j))}\right)
 \pmod{z^M-1}.
```

The entropy calculation keeps the nonuniform weights on this support.
Consider a neutral tuple where both survivors are on the larger sides.
Each such side contains both marks and one neutral site, with its loss
neutral. Among the nine choices, both $`U_i`$ and $`V_i`$ have multiplicities
$`2,5,2`$ at $`-1,0,1`$. Fix all other survivors. Revealing either sum
or its residue leaves at most five choices, and even its unsigned cyclic
distance leaves at most seven.

Under $`B_s^m`$ the probability of no such tuple is
$`[1-(1-w)/4]^m`$. Relative to this reference the actual cell mass for
each sign is bounded by $`e^4(1-t)^{-m}`$, using the checked bounds
$`|g_y|<4`$ and $`N>1`$. Summing all three signs gives an exception
probability below $`3e^4(4/5)^m<10^{-1000}`$, since
$`[1-(1-w)/4]/(1-t)<4/5`$. On the other rows subtract
at least $`\ln(9/7)`$ from the log box bound. Thus even the partial
disclosure loses more than .239 nats per bank to the **same-input**
omission rule in each experiment. This keeps the reply rules fixed.

## Rates at fixed survival

Write $`y_*=Y/(n\ln2)`$ in ebits per saved flag. Dividing the entropy
bounds by $`n\ln2`$ gives

| Saved flags | Lower bound on $`y_*`$ | Upper bound on $`y_*`$ |
| ---: | ---: | ---: |
| 700,000 | 1.2924812503617718 | 1.292481252172 |
| 2,800,000 | 1.2924812503872019 | 1.292481255654 |

With survival probability $`v`$, the [direct and split rates](counted.md#two-normalizations)
per transmitted qubit are

```math
R_5(v)=\frac{2v(1-v)y_*+v^2\log_2 10}{5},\qquad
R_8(v)=\frac{3v(1-v)^2}{8}
       \left(\frac{\log_2 3}{3}+\frac{2y_*}{3}\right).
```

Direct use credits zero for vacuum and the full rank ten for two
survivors. The split credits only one survivor, giving a qutrit with
probability $`1/3`$ and the five-site flag with probability $`2/3`$.
For instance at $`v=1/2`$ the direct rate exceeds .2953 versus
$`\log_2(3)/6<.2642`$ on three rails. The rank-ten term matters there.
At high loss the slopes are $`2y_*/5<.516992503`$ and
$`\log_2(3)/8+y_*/4<.521240627`$. To beat $`\log_2(3)/3`$ either way
requires $`y_*>5\log_2(3)/6>1.3208`$. These exclusions concern the two
specified designs.

## Resources and finite error

One public encoding uses $`7n`$ bits for permutations, one for Bob's
report, one possible sign, $`6m`$ for cut tuples, $`n`$ for sides and
$`3n`$ for recovered sites. This is at most $`14n+2`$ bits before
counts, split notices and concentration. The instruments assume ideal
local operations and free public classical communication. They use
no shared ebits, private seed, quantum side link or access to the losses.

The check gives $`r_{\pm y}>10^{-7}`$ on the retained residues.
By the uniform reference within each row and the cell ratio above,
any two positive weights in that row differ by a factor at most

```math
e^8\cdot150\cdot10^7\left(\frac{1+t}{1-t}\right)^m .
```

Multiplied by the rank bound $`3^n`$ this is below $`2^{2n}`$. Thus a
Schmidt index drawn conditional on the public row has surprise in
$`[0,2n]`$ bits. Collect $`T=10^{29}`$ independent banks and aim for

```math
K=\left\lfloor Tn\left(\frac{\log_2 6}{2}+\delta\right)\right\rfloor
```

Bell pairs, with $`\delta=10^{-12}`$ or $`2.5\cdot10^{-11}`$
respectively. Including the random rows, the mean surprise per bank
exceeds $`(K+1)/T`$ by more than $`1.9\cdot10^{-13}n`$ bits. Hoeffding's
inequality gives expected mass below $`e^{-1000}`$ for entries heavier
than $`2^{-K-1}`$, since $`T(1.9\cdot10^{-13})^2/2>1000`$. Abort if this
mass exceeds half for the observed labels. Otherwise project it out
and abort on the removed outcome. Failure probability is at most twice
the expected mass. On success the maximum weight is at most $`2^{-K}`$,
sufficient for exact conversion by [majorization](experiment.md#rates-and-resources).
Product fallback costs trace norm at most $`4e^{-1000}`$.

At fixed $`0< v<1`$ set $`F=Tn`$, $`\epsilon=10^{-13}`$ and use
$`\lceil F(1+\epsilon)/p_{\mathrm{saved}}\rceil`$ independent parents.
The saved probability is $`2v(1-v)`$ directly and $`2v(1-v)^2`$ after
the split. The binomial lower tail gives shortage probability at most
$`\exp(-F\epsilon^2/4)< e^{-1000}`$, adding at most $`2e^{-1000}`$ in trace
norm. Even granting early processing **all** supplied saved flags, its
overlap $`f`$ with this fixed target using these flags alone satisfies

```math
 fK\ln2\le [F(1+\epsilon)+1]B_*+\ln2 .
```

Indeed this is the overlap bound averaged over the parent counts.
Using $`B_*<.9`$ and $`.69<\ln2<1`$ gives
$`1-f\ge(.69\delta-.9\epsilon-3/F)/.91>6\cdot10^{-13}`$.

These counts are sufficient sizes. For asymptotic rates hold bank size
and interior survival fixed, grow the supply at positive frequency and
entropy slack, then remove the slacks. Take the high-loss limit last.
At the endpoints use actual counts.
