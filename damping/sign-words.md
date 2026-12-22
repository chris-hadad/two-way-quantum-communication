# A shorter deterministic bit from sign words

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

Bob tests many signed sums and announces **whether any one reaches
a threshold**. He keeps the scores, the winning indices and even
the number of hits out of the transcript. Alice prepares one
joint law before the test and waits for the bit to choose her
cuts. In the [ordered experiment](counted.md) this beats the
best early choice, including silence, on fewer than a million
saved flags.

Write $`B=\ln(6)/2`$ and use nats for the entropy Y of a bank of
n flags. The table gives strict bounds on the yes probability and
on $`(Y-nB)/(n\ln 2)`$, the gain in ebits per flag. Both answers
are included.

| Sign words | Flags | Yes probability between | Extra ebits per flag between |
| --- | ---: | --- | --- |
| Cubic | 999,424 | $`4.0256\cdot10^{-14}`$ and $`4.1076\cdot10^{-14}`$ | $`1.47\cdot10^{-21}`$ and $`3.57\cdot10^{-18}`$ |
| Walsh | 16,777,216 | .000019725 and .000020382 | $`1.11\cdot10^{-12}`$ and $`5.51\cdot10^{-11}`$ |

Cubic shortens the [earlier deterministic bank](threshold.md)
by a factor above 93,650. Walsh has a guaranteed gain per flag
above that bank's **upper** bound. The [stochastic bit](bank-bit.md)
still has a larger guaranteed gain. These are examples, with no
claim of minimum length or maximum yield. Neither new rule
improves the leading coefficient of three rails.

The reason to try many tests is that a rare hit can strongly
favor just one component of Alice's mixture. On those hits the
mixture discounts the density of that component by almost the
size of the list. The proof measures this saving and pays for
every other hit. Reading out the component would change the
experiment.

## One preparation and two answers

Group $`n=2m`$ consecutive one-count flags in twos. In each
flag Alice holds an unordered pair, Bob one site of it and
the environment the opposite endpoint. The initial state is
the equal coherent sum of the 20 possible orientations.
On a group write A for the two occupied pairs, X for the
surviving sites and E for the opposite endpoints. Use the
[two-flag laws](bank-bit.md#the-reference-laws) with marks 0
and 1 and neutral sites 2, 3 and 4.

```math
\begin{aligned}
 f&=(1,-1,0,0,0),& t&=w/(16-7w),\\
 U&=f(X_1)f(X_2),&
 V&=\prod_{i=1}^2\sum_{x\in A_i} f(x).
\end{aligned}
```

Name each cut by its two-site side. For $`s=0,\pm1`$ define
$`B_s`$ as follows. With probability $`1-w`$ choose two independent
uniform cuts from the pairs of neutral sites 2, 3 and 4.
Otherwise each cut contains one mark and one neutral site.
Give the 36 such tuples conditional masses $`(1+s\chi)/36`$,
where $`\chi`$ is the product of the two small-side marks.
Given the cuts draw independent uniform crossing pairs, six
choices apiece, with independent fair orientations.

On A and X the density of $`B_s`$ relative to $`B_0`$ is
$`1+stV`$. In the second case, on an axis with one occupied
mark, two of the three crossing cuts put that mark on the small
side. With zero or two marks the mean small-side mark is zero.
For $`V\ne0`$ the second case supplies the fraction
$`(w/4)/[(1-w)4/9+w/4]`$ of the base mass. Multiplying by
$`1/9`$ gives t. Every pair word has positive mass. The
density identity does **not** include the cuts.

For K words $`c\in\{-1,1\}^m`$ use the references

```math
\begin{aligned}
 R&=B_0^m,& P_c&=\bigotimes_{j=1}^m B_{c_j},& P&=\frac{1}{K}\sum_c P_c,\\
 && L_c&=\prod_j(1+t c_j V_j),& L&=\frac{1}{K}\sum_c L_c.
\end{aligned}
```

Thus $`L_c,L`$ are the two densities against R on the oriented
pairs. Let $`H_c=\{\sum_j c_j U_j\ge T\}`$ and
$`H=\bigcup_c H_c`$. The dots below are binary inner products.

* **Cubic.** Use $`m=488\cdot1024`$, $`K=1021^4`$, $`w=497/2000`$
  and $`T=2742`$. Take all polynomials of degree at most three
  over the field of 1021 elements, including zero. For
  $`0\le i<488`$, $`0\le b<1024`$ use
  $`c_{(i,b)}=(-1)^{p(i)\cdot b}`$, taking the least nonnegative
  residue on ten bits.
* **Walsh.** Use $`m=2^{23}`$, $`K=2^{21}`$, $`w=519/10000`$
  and $`T=7050`$. Word i has entries $`(-1)^{i\cdot j}`$ for
  $`0\le i< K`$ and $`0\le j< m`$ on 23 bits.

The ordinary inner product of distinct words lies in $`[0,D]`$
with $`D=3072`$ for Cubic and $`D=0`$ for Walsh. Distinct
characters cancel by flipping a bit where the indices differ.
For Cubic only coinciding evaluations contribute, each giving
1024, and a nonzero difference has at most three roots.

Alice prepares the pair marginal $`p_A`$ of P once. For each
announced tuple of permutations g use the [diagonal filter](counted.md#what-each-lab-can-do)
of squared entry $`10^n p_A(g^{-1}a)/120^n`$. The $`12^n`$
permutations per match give complete columns and every g has
mass $`120^{-n}`$. Relabel in the announced coordinates.
Bob projects onto H and its complement, reporting only the
bit S. **All equalities count as hits.** Alice reports cuts C
drawn by the kernel $`R(C\mid A)`$ on yes or $`P(C\mid A)`$ on
no. Both separate each pair and have complete columns even on
unused inputs. For kernel Q the history mass is

```math
 p_A(a)2^{-n}\mathbf1_{\{S=\mathbf1_H(X)\}} Q(C\mid A).
```

Take one positive square root per actual output. Sum over the
components inside each likelihood and uncompute all work records.
No sign word, individual score or tie is measured. Only Bob's
first report is specified to be deterministic and binary.

Bob announces the survivor sides, already fixed by C and E.
Alice can now announce the other endpoints E without access to
the environment. For fixed E, C and S distinct survivors have
distinct basis labels at both labs. Write W for the box of
survivor words on the sides opposite the losses. On yes the
rank is exactly the size of $`W\cap H`$, with Schmidt weights
proportional to L evaluated at the pairs formed from X and E.
On no, C must admit at least one word agreeing with the small-side mark
product on **every** group of split cuts. Then the rank is the
size of $`W\setminus H`$, with uniform weights. In both statements
every cut tuple must have the stated group forms. Incompatible
tuples and empty intersections have zero mass. These counts
follow since both references have uniform survivors on W given
C and E. Log rank alone would overcredit a nonuniform yes row.

Omit Bob and use the no kernel at the **same preparation**.
The resulting law is P and the mean log box is $`nB`$ by fair
orientations given the pairs and cuts. This attains the global
early ceiling. For any prior and any cuts chosen before the
report, opposite sizes multiply to at most six and further
conditioning cannot increase entropy. Reversing the two responses
in our test negates the mean log-box change exactly, since each
fixed kernel has mean $`nB`$ before selection. The positive yield
gain proved below forces a positive box change, so reversal loses
even with full credit for each box.

## What a hit earns

[Conditional pure-state concentration](counted.md#what-repetition-costs)
gives $`Y=H(X\mid E,C,S)`$. For calculation alone draw the index c
uniformly and use $`P_c`$. Call it the true word. Put
$`u_j=c_jU_j`$, $`v_j=c_jV_j`$. Exchanging the two marks on
one axis of a negative group shows that the aligned observations
are independent with the common $`B_+`$ law of U and V. Given
c, the u's determine all hits.

Let $`a_u=\Pr_{B_+}(U=u)`$ and let $`\ell`$ be the log box
size for one group. Define

```math
\begin{aligned}
 a_u g(u)&=𝔼_{B_0}[\mathbf1_{U=u}(1+tV)\ell]
                 -𝔼_{B_+}[\mathbf1_{U=u}\ell],\\
 h(u)&=𝔼_{B_+}[\ln(1+tV)\mid U=u]-g(u),\qquad
 G_c=\sum_j g(u_j).
\end{aligned}
```

Here g measures the conditional gain in mean log size from
changing the cuts. The constant $`2\ln 2`$ cancels in each
difference, leaving $`\ln(3/2)`$ times the change in the number
of large survivor sides. Use $`𝔼_c`$ for expectation
under $`P_c`$, an overbar for the uniform average over c, and
$`p_*=\Pr(H)`$. With binary entropy in nats,

```math
 \overline{𝔼_c[\mathbf1_H(G_c-\ln L)]}-h_2(p_*)
 \ \le\ Y-nB\ \le\ \overline{𝔼_c[\mathbf1_H G_c]} .
```

Indeed the right side is the change in mean log box. The gap
between this and the gain is the mean conditional divergence
from uniform survivors. Compare yes to R and no to P. Each
conditional divergence averaged over rows is bounded above by
the corresponding full divergence by the chain rule. The
unnormalized actual branches are $`\mathbf1_H L R`$ and
$`\mathbf1_{H^c}P`$. The two divergences weighted by branch
mass therefore sum to $`𝔼_P[\mathbf1_H\ln L]+h_2(p_*)`$.

Put $`A_u=\Pr(\sum_{j=1}^{m-1}u_j\ge T-u)`$. Then
$`p=\Pr_c(H_c)=\sum_u a_u A_u`$ is independent of c.
Let q bound the sum of $`\Pr_c(H_d)`$ over $`d\ne c`$, and
also the sum with the roles reversed. Thus $`p\le p_*\le p+q`$.
On the true hit, replacing L by $`L_c/K`$ would give credit

```math
 C_0=p\ln K-m\sum_u a_u A_u h(u).
```

The overstatement is at most $`C_1=p\ln(1+q/p)`$. Indeed
Jensen on $`H_c`$ gives

```math
 𝔼_c[\mathbf1_{H_c}\ln(KL/L_c)]
 \le p\ln\!\left(\frac{\sum_d\Pr_d(H_c)}{p}\right).
```

This uses the density ratio on oriented pairs. Ties enter the
sum with their full multiplicity. For the bit itself charge
$`C_3=(p+q)(1-\ln(p+q))`$, increasing up to one and bounding
$`h_2(p_*)`$. It remains to pay for yes when the true word misses.

## When only other words hit

For a competitor $`d\ne c`$ and a word e, let
$`M_{\alpha,\eta}^{e}`$ bound

```math
 (K-1)𝔼_c[\mathbf1_{H_d}\exp(\alpha G_c)L_e^\eta]
```

uniformly in the indicated roles. Use superscripts c, d and o
for the true, tested and any other word, respectively. At
$`\eta=0`$ omit the superscript. Take $`q=M_{0,0}`$, which also
bounds the reversed sum since the estimate is uniform in the
ordered pair.

Write $`F_c=H\setminus H_c`$. With $`\theta=.15`$ put

```math
\begin{aligned}
 D_*&=K^{-\theta}(M_{-\theta,\theta}^c+M_{-\theta,\theta}^d)
       + M_{-\theta,0}^{1-\theta}(M_{-\theta,1}^{o})^\theta,\\
 R_*&=\max(\exp(1),D_*/q),\qquad C_2=q\ln(R_*)/\theta.
\end{aligned}
```

Then $`𝔼_c[\mathbf1_{F_c}(\ln L-G_c)]\le C_2`$.
To see why, first bound the expectation on this event of
$`Z=\exp(\theta(\ln L-G_c))`$ by a sum over competing hits.
On each, split the mixture into its c term, its d term and
all other terms together. Subadditivity of the power
$`\theta`$ separates these three. For the last part use
Hölder under the measure
$`d\mu=\mathbf1_{H_d}\exp(-\theta G_c)\,dP_c`$. With
$`W'=\sum_{e\ne c,d}L_e/K`$ this gives

```math
 \int (W')^\theta\,d\mu
 \le \left(\int d\mu\right)^{1-\theta}
       \left(\int W'\,d\mu\right)^\theta .
```

The coefficients of $`W'`$ sum to $`(K-2)/K\le1`$. Thus the
integral on the right involving $`W'`$ is bounded by
$`M_{-\theta,1}^o/(K-1)`$. Summing the three terms over
competitors gives $`D_*`$. Finally

```math
 \ln Z\le \ln R_*-1+Z/R_* .
```

The constant is nonnegative, $`\Pr_c(F_c)\le q`$ and
$`D_*/R_*\le q`$, as required. This method sums a positive
quantity over the union even when the log cost changes sign.
For an upper bound use $`x\le e^{\gamma x}/(\gamma\exp(1))`$
at $`\gamma=.13`$ on the same event. Altogether

```math
 C_0-C_1-C_2-C_3\le Y-nB
 \le m\sum_u a_u A_u g(u)+\frac{M_{\gamma,0}}{\gamma\exp(1)}.
```

## Computing the tails and moments

**True hit.** Set $`N=m-1`$, $`(a,b,c')=(a_1,a_0,a_{-1})`$
and $`z_k=[x^k]\, (ax+b+c'/x)^N`$. Differentiation and reflection
give, for $`k>0`$,

```math
 z_{k-1}=\frac{kbz_k+(N+k+1)c'z_{k+1}}{(N-k+1)a},
 \qquad z_{-k}=(c'/a)^k z_k.
```

Use cap J of 6,700 for Cubic or 24,000 for Walsh. Start with
$`(z_J,z_{J+1})=(1,0)`$ and separately $`(0,1)`$. Run down
to zero, reflect and normalize each on $`[-J,J]`$. The true
law restricted there and normalized is a convex combination
of the two results, since its actual boundary entries are
nonnegative. For $`r=J/[N(a+c')]`$ the omitted mass is at most

```math
 \epsilon=\sum_{\pm}e^{-rJ}
                 \left(\sum_u a_u e^{\pm ru}\right)^N <10^{-97}.
```

Apply the two exponential tail bounds to the original walk.
Multiply each lower endpoint for $`A_u`$ by $`1-\epsilon`$
and add $`\epsilon`$ to the upper endpoint. The cap has no
role in the physical test.

**Other hits.** Put $`\beta=T/[m(a_1+a_{-1})]`$. At each
position let $`s=c_jd_j`$ and $`r=c_je_j`$. On the common
aligned law weight the joint masses of u and v by

```math
 \exp(\alpha g(u)+\beta su)(1+trv)^\eta .
```

Sum to get $`Z_{sr}`$ and normalize to a ternary step law.
For inner products $`x=c\cdot d`$, $`y=c\cdot e`$ and
$`z=d\cdot e`$ over the reals, the number of positions of
each type is $`(m+sx+ry+srz)/4`$. Hence

```math
 \Lambda=\sum_{s,r=\pm1}\frac{m+sx+ry+srz}{4}\ln Z_{sr}
```

is affine. For three distinct words maximize on the corners
of $`[0,D]^3`$. For $`e=c`$ use $`(x,m,x)`$ and for $`e=d`$
use $`(x,x,m)`$ with $`x=0,D`$. Enlarging the overlap region
here does not assert that every corner occurs.

If $`A_*`$ bounds every atom of the normalized tilted sum of
$`su`$, each score $`k\ge T`$ contributes at most
$`A_*\exp(\Lambda-\beta k)`$ on undoing the tilt. Thus take

```math
 M_{\alpha,\eta}^{e}
 = (K-1) A_*\frac{\exp(\max\Lambda-\beta T)}{1-e^{-\beta}} .
```

For a normalized step with masses $`a,b,c'`$ at $`1,0,-1`$,
the squared characteristic modulus at $`\omega`$ is
$`1-4b(a+c')\sin^2(\omega/2)-4ac'\sin^2\omega`$. Put
$`\rho=599/600`$. For $`|\omega|\le .1`$ use
$`\sin|\omega|\ge\rho|\omega|`$ and the half-angle analogue.
Elsewhere up to $`\pi`$ use $`\sin(|\omega|/2)\ge\rho/20`$. Applying
$`1-x\le e^{-x}`$ to the squared modulus, multiplying the
moduli and using Fourier inversion gives

```math
 A_*=\frac{1}{\rho\sqrt{6.28m\min[b(a+c')+4ac']}}
     +\exp[-2m\min[b(a+c')]\,(\rho/20)^2].
```

Both minima run over all four sign types for this moment.
The first term extends the central Gaussian integral to the
line and uses $`2\pi>6.28`$. The second bounds the remaining
normalized integral by its maximum. No independence between
different tested sums is needed.

## Reproduction and controls

From the repository root run `python3 -BS checks/sign_words.py`.
The [checker](../checks/sign_words.py) uses the standard library
and requires assertions. The following are outward bounds in
nats except for q, which bounds the expected number of other hits.

| Quantity | Cubic | Walsh |
| --- | ---: | ---: |
| q upper | $`8.187884\cdot10^{-16}`$ | $`6.559233\cdot10^{-7}`$ |
| True credit $`C_0`$ lower | $`1.319220\cdot10^{-12}`$ | .0002648498 |
| Confusion $`C_1`$ upper | $`8.105729\cdot10^{-16}`$ | $`6.452537\cdot10^{-7}`$ |
| False hits $`C_2`$ upper | $`9.047312\cdot10^{-15}`$ | .000008068157 |
| Bit $`C_3`$ upper | $`1.307170\cdot10^{-12}`$ | .0002405220 |

The enumeration uses rational weights on all 100 pair words,
four orientations and the compatible choices among 45 cut
tuples. It checks both signs, the density and zero mean of g.
The remaining calculation uses 55 significant decimal digits.
Arithmetic rounds outward, including both signs of products.
Correctly rounded logs, exponentials and square roots are
enclosed by their immediate neighbors. The positive recurrence
runs once downward and once upward in rounding direction for
each boundary before interval division.

Small exact convolutions test all three tail shifts with
unequal, reversed and symmetric steps. A four-group test sums
the joint marks directly, including ties on true hits and
simultaneous false hits when the true word misses. A negative
control uses just one group, both opposite words and threshold
one. Then $`P=R`$ and the bit only costs entropy. For cuts
$`(\{2,3\},\{2,3\})`$ and losses $`(2,2)`$ the nine uniform
survivors split four to five. The program checks both positive
masses, proving a strict loss in that example.

## Information, resources and rates

The bit carries $`I(X;S\mid A)\le C_3<.00025`$ nats about the
orientations given all pairs. Hence
$`H(X\mid A,S)\ge n\ln2-.00025`$. Given pairs and bit, the subsequent
cuts do not change that orientation law. In any order the KL
chain rule relative to fair orientations sums the conditional
divergences given earlier survivors to this information.
Relabeling orientations by cut sides and coarsening can only
reduce the sum. By Pinsker the expected fraction of positions
with minority probability below $`u<1/2`$ is at most
$`.00025/[2n(.5-u)^2]`$. For the [two tests](bank-bit.md#what-a-refinement-costs)
at .16 and .38 this is below $`1.1\cdot10^{-9}`$ and
$`8.7\cdot10^{-9}`$ respectively.

Besides counts and concentration, use at most
$`\lceil n\log_2 120\rceil`$ preparation bits, one test bit,
$`\lceil n\log_2 10\rceil`$ cut bits, n side bits and
$`\lceil n\log_2 5\rceil`$ recovered-loss bits. No seed,
shared ebits or extra quantum channel are required.
For Walsh, sum U within classes of equal low 21 index bits,
then take a Walsh transform. That costs
$`m-K+K\log_2 K=50\,331\,648`$ additions or subtractions.
For Cubic take 488 transforms of length 1024, then sum 488
entries for each of $`1021^4`$ polynomials. These costs are
for evaluating scores alone, before comparisons, uncomputation
and the coherent likelihood filters. Shorter banks can require
far more local work.

Every rank is at most $`3^n`$. The ratio of largest to smallest
positive Schmidt weight is at most $`[(1+t)/(1-t)]^m`$.
Since $`9(1+t)<16(1-t)`$, all conditional surprises are in
$`[0,2n]`$ bits. Take k independent collected banks and target
$`L_*=\lfloor kn(B/\ln2+\delta)\rfloor`$ Bell pairs.

| Rule | k | Extra rate $`\delta`$ | Slack $`s`$ |
| --- | ---: | ---: | ---: |
| Cubic | $`10^{47}`$ | $`10^{-21}`$ | $`4\cdot10^{-22}`$ |
| Walsh | $`10^{30}`$ | $`10^{-12}`$ | $`10^{-13}`$ |

The expected total surprise exceeds $`L_*+1`$ by at least
$`kns`$. Hoeffding, including the random pure labels, puts
the expected mass of entries above $`2^{-L_*-1}`$ below
$`e^{-ks^2/2}< e^{-1000}`$. Abort if more than half the
conditional mass would be excluded. Otherwise project out
those entries and abort on that outcome. On success the
largest normalized weight is at most $`2^{-L_*}`$, enough
for exact conversion by majorization. The abort probability
is at most twice the expected excluded mass. A product fallback
gives full trace norm error at most $`4e^{-1000}`$ plus twice
the supply failure probability. Use rank one on abort in the
[overlap bound](counted.md#what-repetition-costs).

For survival v, put $`y=Y/(n\ln2)`$. The
[direct and split constructions](counted.md#two-normalizations)
give the following rates per use.

```math
 \frac{2v(1-v)y+v^2\log_2 10}{5},\qquad
 \frac{3v(1-v)^2}{8}
 \left(\frac{\log_2 3}{3}+\frac{2y}{3}\right).
```

Vacuum earns zero. The direct two-count branch has rank ten.
The split credits only one count, with a qutrit or a saved
flag in proportions one to two, and requires the public part
and projection records. At fixed interior survival back off
each required category frequency by $`\epsilon>0`$ on N
independent parents. Each shortage costs at most
$`e^{-2N\epsilon^2}`$ in probability. Discard fewer than n
residual flags in forming complete banks. Grow the number of
banks at fixed n before sending the backoffs to zero, then
take survival to zero. The slopes $`2y/5`$ and
$`\log_2(3)/8+y/4`$ are below .516992501 and .521240626,
both short of $`\log_2(3)/3`$. Repetition earns the stated
gain over early cuts with **one bit per fixed bank**.
