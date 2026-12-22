# What overlapping groups can do

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

After a count of one, put many successes in a bank.
Alice and Bob can group them differently. On each
credited refined path require the final Bob effect
to be diagonal on the bank of survivor labels. Suppose
the squared column norms at each lab factor across
its groups, with arbitrary weights inside each group.
The partitions can depend on the transcript. Draw
one vertex per group at each lab and one edge for each
success, linking the groups that use it. No order on
the groups is imposed. This condition concerns terminal
weights. Earlier operations may be joint.

For instance Alice may group the first two successes
and Bob the last two in a bank of three. Include each
singleton group. This gives a path on four vertices.
If both couple the same two signals, those edges form
a cycle of length two. The [pair bound](unequal.md)
can still help with those cases.

## Result

Take $`M`$ counted successes, $`1\le k\le n`$, and use natural logarithms through the proof. A public path pays its probability times the positive part of $`S(A)-S(AB)`$. All path effects below refer to the original $`M`$ label coordinates, including on incompatible input pairs. Assume the stated conditions on the credited fine paths. The upper bounds allow dropping arbitrary paths.

Write

```math
r=n/k,\quad m=\lfloor r\rfloor,\quad a=\ln(1+1/m),\qquad
 b=\ln\,m-ma,\qquad L(r)=ar+b.
```

Thus $`L(r)`$ interpolates $`\ln\,m,\ln(m+1)`$ linearly. Set

```math
d=n-k+1,\quad D=\ln\,d-(a+b),\qquad K=\frac{4(d-1)}{a\,\exp(2+b)} .
```

Here $`D\ge0`$ since $`a+b\le L(r)\le\,\ln\,r\le\,\ln\,d`$. Also $`a+b\ge0`$ by summing the increments of $`\ln\,j`$ up to $`j=m`$.

**Forests.** If every credited incidence multigraph is a forest, the exact optimal expected clipped credit is $`M L(r)`$. The optimal protocol uses independent balanced transversals and produces actual maximally entangled states.

**Cycles.** For path $`t`$, let $`s_t=|E|-|V|+\#\mathrm{components}`$ count independent cycles in its incidence multigraph. Parallel edges count separately. With $`p_t`$ its probability, the expected credit per success is at most

```math
\min\left\{\ln\,r,\quad L(r)+\frac{1}{M}\sum_t p_t s_t D\right\}. \quad\text{(1)}
```

The sum can run over just the credited paths. A sharper version replaces $`s_t D`$ by

```math
h_t D+(s_t-h_t)\min\{D,\ln(1+K\eta_t^{g_t})\}. \quad\text{(2)}
```

Here one can set aside $`h_t`$ of the edges outside a spanning forest, retaining a graph of girth at least $`g_t`$. The remaining cycle terms must pass a specified weak-interaction test with coefficient $`\eta_t< 1`$ given below. The graph, order, spanning forest, exceptional edges and constants may all depend on the path. One can also sum the individual penalties from (9) below. For bounded average cycle rank per bank the correction in (1) is $`O(1/M)`$. For uniformly weak interactions and girth tending to infinity the correction in (2) tends to zero even if the rank is proportional to $`M`$ and $`h_t=o(M)`$ uniformly.

**Eight sites.** For $`n=8,k=3`$ the exact forest rate in bits per success is $`\log_2(18)/3\approx 1.38997500048`$. The unrestricted bound within the diagonal-effect class is $`\log_2(8/3)`$. The constants in (1) and (2) in nats are $`D=\ln(9/2)`$ and $`K\approx 7.51000225`$ to the displayed precision. To exceed the leading per-use coefficient $`\log_2(3)/3`$ achieved by the three-site single-occupancy scheme, the eight-site bank must gain more than $`8\,\ln(3)/9-\ln(18)/3\approx 0.01308700396`$ nats per success. It therefore needs probability-weighted cycle rank per success above $`0.00870`$. With no exceptional edges and common mixing and girth bounds it also needs $`\eta^g>0.00175`$. These are necessary conditions. A general cyclic advantage remains undecided by the argument.

## Input, branches and coherent reduction

For one block, let $`X`$ be a $`k`$-subset, $`Y\in X`$ its surviving site, and $`Z=X\setminus\{Y\}`$ the loss set. There are $`N=\binom nk`$ labels and $`Nk`$ compatible pairs. The channel's isometry sends an occupied site to a coherent superposition of transmission with amplitude $`\sqrt v`$ and loss with amplitude $`\sqrt{1-v}`$, with orthogonal environment records. Counting exactly one transmission succeeds with probability $`q_1=k v(1-v)^{k-1}`$. The normalized joint pure state on that event is

```math
(Nk)^{-1/2}\sum_{|x|=k}\sum_{y\in x}|x\rangle_A |y\rangle_B |x\setminus\{y\}\rangle_E ,
```

where the sum means all $`k`$-subsets $`x`$ and all $`y\in x`$. The environment is unavailable. For a bank take the tensor power and use boldface for strings. Write $`C_i`$ for $`y_i\in x_i`$ and $`C=\cap_i C_i`$.

A fine path of a finite LOCC tree has a product Kraus operator $`A_t\otimes B_t`$. Private local auxiliary systems can be included in its input and output definitions. Put
$`\alpha(\mathbf x)=\|A_t|\mathbf x\rangle\|^2`$,
$`\beta(\mathbf y)=\|B_t|\mathbf y\rangle\|^2`$ and $`w_t=\alpha\beta`$.
Completeness gives $`\sum_t w_t(\mathbf x,\mathbf y)\le1`$ on **every** pair when the sum is restricted to credited leaves. This includes pairs failing some or all compatibility checks. All later calculations use that same original basis. An entangled ancillary input would compromise this product-operator argument.

On a credited fine path the Bob columns are mutually orthogonal by the diagonal effect assumption. Normalize the nonzero columns to $`|b_{\mathbf y}\rangle`$, and the Alice columns to $`|u_{\mathbf x}\rangle`$, which can overlap arbitrarily. For $`W_t=\sum_C w_t>0`$, put $`P=w_t1_C/W_t`$. Tracing the environment and Bob forces equal $`\mathbf y,\mathbf z`$ and hence equal $`\mathbf x`$ in the norm. This gives
$`p_t=W_t/(Nk)^M`$ and normalized amplitudes $`\sqrt{P(\mathbf x,\mathbf y)}`$ multiplying the three output labels. The same calculation gives
$`\rho_A=\sum_{\mathbf x}P_{\mathbf X}(\mathbf x)|u_{\mathbf x}\rangle\langle u_{\mathbf x}|`$.

For clarity, the entropy comparison does **not** dephase Eve by assumption. Form the positive matrix

```math
G_{\mathbf x,\mathbf x'}=\sqrt{P_{\mathbf X}(\mathbf x)P_{\mathbf X}(\mathbf x')}
 \langle u_{\mathbf x'}|u_{\mathbf x}\rangle .
```

It is a transposed Gram matrix and has entropy $`S(A)`$. On its supported label space the map

```math
|\mathbf x\rangle\longmapsto
 \sum_{\mathbf y}\sqrt{P(\mathbf y\mid\mathbf x)}
 |\mathbf x\setminus\mathbf y\rangle|\mathbf y\rangle
```

is isometric since each pair of output labels identifies the input. Trace the last register to get a channel $`𝓔`$. Then $`𝓔(G)=\rho_E`$ and $`𝓔(\mathop{\mathrm{diag}}\nolimits G)=\mathop{\mathrm{diag}}\nolimits P_{\mathbf Z}`$, the dephasing of $`\rho_E`$. Relative entropy data processing, followed by purity, gives

```math
H(\mathbf X)-S(A)\ge H(\mathbf Z)-S(E),\qquad
 S(A)-S(AB)\le H(\mathbf X)-H(\mathbf Z). \quad\text{(3)}
```

Equality holds for orthogonal Alice columns. A coarse public score is at most the corresponding average fine score by concavity of quantum conditional entropy and convexity of the positive part. This use of refinement requires the hypotheses on the fine paths contributing to that average. Diagonality of a sum of effects by itself would not justify diagonality of its summands.

There is an immediate bound without the graph hypothesis. Normalize $`w_t`$ on all pairs to a product law $`Q`$ of the two strings. The distribution $`P`$ is $`Q`$ conditioned on $`C`$, so

```math
H(\mathbf X)-H(\mathbf Z)
 =I(\mathbf X;\mathbf Y)-I(\mathbf Z;\mathbf Y)
 \le I(\mathbf X;\mathbf Y)
 \le D_{\mathrm{KL}}(P\|Q)=\ln \frac{\sum w_t}{W_t}.
```

The identity uses the bijection of $`(\mathbf X,\mathbf Y)`$ with $`(\mathbf Z,\mathbf Y)`$ on $`C`$. This bound is nonnegative. The probability-weighted sum of the ratios is at most $`r^M`$ by completeness. In applying Jensen one can add the unused probability at ratio one. Indeed $`\sum_t p_t(\sum w_t/W_t-1)\le r^M-1`$ by counting only incompatible pairs. This proves the first term of (1), even for discarded paths.

## An integer-sensitive inequality

The following elementary bound supplies the missing rounding information in $`\ln\,r`$. For $`s\ge0,t_j\ge0`$ with $`s+\sum_jt_j=1`$, put $`f(x)=x^{-1}e^{-a/x}`$ for $`x>0`$, extended by $`f(0)=0`$. Then

```math
\sum_j t_j f(s+t_j)\le e^b. \quad\text{(4)}
```

First take $`s=0`$. On the compact probability simplex maximize $`\sum_j e^{-a/t_j}`$ with zero terms at zero. At a maximum on its positive support all derivatives agree. If two positive coordinates $`x< y`$ occur, equality of derivatives gives $`a=2xy\,\ln(y/x)/(y-x)`$. Along the direction increasing one and decreasing the other the second derivative has the sign of

```math
(a-2x)/x^2+(a-2y)/y^2 .
```

It is positive by $`\ln\,R>(R^2-1)/(R^2+1)=\tanh(\ln\,R)`$ for $`R=y/x>1`$. Thus all positive coordinates are equal. The values at uniform support size $`j`$ are $`j e^{-aj}`$. Successive log increments $`\ln(1+1/j)-a`$ show the largest possible value is bounded by $`m e^{-am}=e^b`$ with a tie at $`m+1`$.

For $`s< 1`$ fix $`u_j=t_j/(1-s)`$, write $`x_j=s+(1-s)u_j`$, and let $`F(s)=(1-s)\sum_j u_j f(x_j)`$. The derivative identity

```math
\frac{F(s)}{1-s}+\frac{a^2}{4} F'(s)
 =\frac{1}{a}\sum_j u_j h(a/x_j),\qquad
 h(z)=z e^{-z}\left[1+\frac{a}{4}z(z-1-a)\right] \quad\text{(5)}
```

follows by direct differentiation, dropping zero $`u_j`$.

For a short uniform estimate put $`\mu=a/4`$, $`u=z-1`$. Here $`0< a\le\,\ln\,2< 1`$. Expanding,

```math
e^z h'(z)=\mu(1-a)+(3\mu-1)u+\mu(1+a)u^2-\mu u^3.
```

This is nonnegative for $`-1\le u\le0`$. For $`u\ge0`$ it is at most $`(1-a)(\mu-u)`$ since $`(1+a)u-u^2\le(1+a)^2/4\le1`$. Integrating the upper bound on the positive part of the derivative above $`z=1`$ gives

```math
\sup_{z\ge0} h(z)\le e^{-1}(1-a^2/4+\mu^2/2)
 = e^{-1}(1-7a^2/32)< a e^b.
```

For the last comparison, $`am=a/(e^a-1)\in[1-a/2,1]`$ by $`\tanh(a/2)\le a/2`$. Thus $`ae^b=am e^{-am}\ge e^{-1}(1-a/2)e^{a/2}\ge e^{-1}(1-a^2/8-a^3/16)`$, using the quadratic lower bound on the exponential. Equation (5) forces $`F'(s)< 0`$ whenever $`F(s)\ge e^b`$. The case $`s=0`$ already proved, continuity, and $`F(1)=0`$ prove (4).

## A relaxed edge and its perturbation

Let $`Q`$ now be an arbitrary probability law on an original single pair $`(x,y)`$ **before** imposing $`y\in x`$. Write $`\pi_x(y)=Q(y\mid x)`$ for positive rows, $`\tau_x=\pi_x(x)=\sum_{y\in x}\pi_x(y)`$, $`t=Q(y\in x)>0`$ and $`P=Q(\cdot\mid y\in x)`$. Define the diameter

```math
\delta=\max_{x,x':Q_X(x)Q_X(x')>0}\|\pi_x-\pi_{x'}\|_{\mathrm{TV}}.
```

Then

```math
H_P(X)-H_P(Z)\le a/t+b+\min\{D,\ln(1+K\delta)\}. \quad\text{(6)}
```

In particular the extra term is zero under a product law $`Q`$. This statement permits zero rows, zero columns and positive rows with no compatible column.

To prove it, $`H_P(X)-H_P(Z)=H_P(Y\mid Z)-H_P(Y\mid X)`$. On compatible outcomes $`P(y\mid x)=\pi_x(y)/\tau_x`$, and $`\mathrm{𝔼}_P[1/\tau_X]\le1/t`$. Subtract $`a\mathrm{𝔼}_P[1/\tau_X]`$ from the entropy difference. Conditional on $`Z=z`$, the entropy variational inequality $`H(q)+\sum q_i\,\ln\,v_i\le\,\ln\sum v_i`$ bounds the resulting integrand by

```math
\ln \sum_{y\notin z}\pi_{z\cup\{y\}}(y)f\big(\pi_{z\cup\{y\}}(z\cup\{y\})\big). \quad\text{(7)}
```

Here a missing row can be replaced by any present row. If all rows equal $`\pi`$, use (4) with $`s=\pi(z)`$, $`t_y=\pi(y)`$.

For the general case each summand, as a function of a single row, is Lipschitz in total variation with constant $`4/(e^2a)`$, where $`e=\exp(1)`$. Indeed for $`p=\pi(y)`$ and $`w=\pi(z)+p`$, the function $`p f(w)`$ has partial derivatives $`0,p f'(w), f(w)+p f'(w)`$ on sites outside $`z\cup\{y\}`$, in $`z`$, and at $`y`$ respectively. If $`f'(w)\le0`$, the range of these numbers is $`f(w)`$ because $`f(w)+w f'(w)\ge0`$. Otherwise their range is at most $`f(w)+w f'(w)=a e^{-a/w}/w^2`$. Their respective maxima are $`1/(ea)`$ and $`4/(e^2a)`$. Integrate along the probability segment, using the zero total mass of the signed increment. The extension through $`w=0`$ is continuous with zero derivatives there.

Use one actual row in (7) as the reference and compare at most $`d-1`$ other summands with it. Their total error is at most $`4(d-1)\delta/(e^2 a)`$. Taking logs yields the second penalty in (6). The crude alternative comes from $`H_P(Y\mid Z)\le\,\ln\,d`$ and $`a/t+b\ge a+b`$. This proves (6).

## The telescope, edge deletion and clipping

For any chosen order of the original $`M`$ edges, within one path set $`U_i=(\mathbf Z_{< i},\mathbf X_{>i})`$. Replacing one coordinate at a time gives the exact identity

```math
H(\mathbf X)-H(\mathbf Z)=
 \sum_i[H(X_i\mid U_i)-H(Z_i\mid U_i)]. \quad\text{(8)}
```

For edge $`i`$ keep all $`C_j`$ with $`j\ne i`$, and fix $`U_i=u`$. Use $`w_t`$ on this set, with **no** $`C_i`$ imposed, and marginalize to $`(x_i,y_i)`$. Let $`R_{i,u}`$ be its unnormalized mass and $`W_{i,u}`$ the mass after imposing $`C_i`$. For $`W_{i,u}>0`$, normalizing the relaxed measure gives exactly a $`Q`$ to which (6) applies with $`t`$ there equal to $`W_{i,u}/R_{i,u}`$. Use $`\delta_{i,u}`$ for the resulting conditional diameter. Let $`R_i=\sum_u R_{i,u}`$ and $`c_i=R_i/W_t`$. Empty physical contexts contribute no entropy and can only increase the charged mass $`R_i`$. Thus

```math
H(\mathbf X)-H(\mathbf Z)\le
 \sum_i\left[a c_i+b+\sum_{u:W_{i,u}>0}\frac{W_{i,u}}{W_t}
 \min\{D,\ln(1+K\delta_{i,u})\}\right]. \quad\text{(9)}
```

Each $`c_i\ge1`$, so the right side is nonnegative. This is where one may clip the whole path score. Individual terms of (8) need not be positive.

Under the partition assumptions $`w_t`$ factors into one function of the incident $`x`$'s at each Alice vertex and one function of incident $`y`$'s at each Bob vertex. In the relaxed measure for (8), a past edge carries the shared variable $`y_j\notin z_j`$ with $`x_j=z_j\cup\{y_j\}`$. A future edge carries only $`y_j\in x_j`$ on the Bob side, since its $`x_j`$ is fixed. The current edge has separate variables $`x_i`$ and $`y_i`$ at its two endpoints. This describes the full conditioned measure, even with zeros. The two endpoints are independent whenever the earlier edges contain no path between them. In that case $`\delta_{i,u}=0`$. In particular place all edges of a spanning forest first, in any order. Every one of those terms is exact in this sense. At most $`s_t`$ other edges incur a penalty, each at most $`D`$.

The order may depend on the path because $`R_i`$ after summing contexts is exactly the mass with all checks except $`C_i`$, irrespective of order. For each **original** coordinate $`i`$, summing over credited paths gives

```math
\sum_t p_t(c_i-1)
 =\frac1{(Nk)^M}\sum_t\sum_{\cap_{j\ne i} C_j\,\cap\,C_i^c} w_t
 \le \frac{n-k}{k}=r-1. \quad\text{(10)}
```

The sum counts incompatible pairs only at $`i`$. Using $`a c_i+b=(a+b)+a(c_i-1)`$ avoids any sign issue from $`b`$ or discarded probabilities. Equations (3), (9), (10) prove (1) and the forest upper bound. This proof uses neither factorization of the transcript distribution nor any hypothesis on intermediate effects.

## Certifying small influence around a long cycle

For each positive physical context use the variable description after (9). Its sites are the two separate endpoint variables $`x_i,y_i`$, one shared variable for each past edge and one Bob-only variable for each future edge. Join two sites when a local factor contains both. For the following sufficient test assume a product support after restriction to nonempty site alphabets, with a positive density there. Write $`C_{jl}`$ for the largest total variation change in the conditional law at site $`j`$ given all the others when only site $`l`$ changes. It vanishes for non-neighbors. The weak-interaction condition used in (2) is

```math
\max_{j\ne x_i}\sum_{l\ne j} C_{jl}\le\eta_t< 1 \quad\text{(11)}
```

for every tested edge and context. One may instead use a directly established diameter bound in (9), including for hard constraints.

Here is an elementary proof of the decay implication. Pin $`x_i`$ at two values and couple the other sites by selecting a common uniformly random site and resampling by a maximal coupling of its conditional laws. The finite coupled process has a stationary distribution. Its two marginals are the desired pinned laws by positivity and irreducibility of the separate update chains. For the stationary mismatch probabilities $`d_j`$, set $`d_{x_i}=1`$ as an upper bound. Stationarity and the triangle inequality along single-coordinate changes give $`d_j\le\sum_l C_{jl}d_l`$ for other sites. Starting with all bounds one, induction gives $`d_j\le\eta_t^q`$ at sites whose graph distance from $`x_i`$ is at least $`q`$. A connection from the Alice endpoint to the Bob endpoint traverses at least $`g_t-1`$ earlier incidence edges, hence at least $`g_t`$ site adjacencies. A future edge cannot connect two local factors. Thus $`\delta_{i,u}\le\eta_t^{g_t}`$. Put the chosen exceptional edges last so they cannot shorten these distances. This proves (2).

One sufficient check on the original local factors avoids enumerating contexts. Require each vertex factor to be positive on a Cartesian support and zero outside it. For distinct incident positions $`j,l`$, hold all other arguments fixed and take the maximum absolute log cross ratio

```math
\Delta_{jl}=\max\left|\ln\frac{F(p,q)F(p',q')}{F(p',q)F(p,q')}\right|
```

over its allowed entries and the held arguments. Charge $`\tanh(\Delta_{jl}/4)`$ to position $`j`$ for neighbor $`l`$ at that vertex. If for each edge the sum of charges to that position at both ends is at most $`\eta_t< 1`$, (11) holds. Restrictions and relabeling to the shared variable only restrict the comparisons. For a conditional update, log ratios from several incident factors add, and $`\tanh`$ on nonnegative arguments is subadditive. To see the single comparison bound, suppose the two normalized probabilities have likelihood ratio in $`[L,U]`$ with $`L\le1\le U`$. Its mean is one, so total variation is at most $`(U-1)(1-L)/(U-L)`$ by the secant bound for the positive part. Maximizing at fixed $`U/L\le e^\Delta`$ gives $`\tanh(\Delta/4)`$, with identical distributions handled by continuity. This check permits arbitrary unary biases. It is sufficient only, since (11) itself can be strictly sharper.

The [balanced-mode extension](acyclic.md) permits a
change of basis and explains which mismatch calculation
survives. A [different comparison](triple.md) treats
a particular bank with three parallel edges and ordered
messages, with no small-correlation assumption.

## Realization and resource accounting

Choose ordered partitions of the $`n`$ sites into $`k`$ bins, with $`n-km`$ bins of size $`m+1`$ and the rest size $`m`$, using a fixed size order. For each partition $`P`$, Alice's operator is the diagonal projector onto labels meeting each bin exactly once, divided by $`\sqrt J`$ where $`J`$ is the number of such partitions compatible with any one label. Permuting the sites acts transitively on labels, so $`J`$ is positive and constant. These Kraus operators sum in squared effect to identity. This measurement keeps the entire compatible superposition. Alice publicly reports $`P`$, and Bob publicly measures just the bin $`j`$ containing his survivor. Both lists of squared column norms factor over singleton bank blocks.

For a fixed partition, each compatible label has precisely one possible survivor in each bin. Consequently $`j`$ has probability $`1/k`$, including for unequal sizes. Alice coherently separates her label into the ordered tuple of bin occupants. Given $`P,j`$, the occupant of bin $`j`$ and Bob's site are in a maximally entangled state of dimension $`|P_j|`$, in tensor product with the other occupants and environment. This follows directly by summing independently over each bin in the pure state. The other occupants carry exactly the loss labels, with no need to access Eve or announce them. Thus the credit and actual entanglement both average $`k^{-1}\sum_j\,\ln|P_j|=L(r)`$ per counted success. Every branch allowed in this construction has a diagonal Bob effect. Revealing the full Bob site or classically sampling a partition after a destructive read of the Alice label would spoil the conclusion.

At fixed $`0< v< 1`$, start with $`B`$ independent channel blocks, use only the counted successes and discard the rest. Their count is binomial with mean $`Bq_1`$. The public success flags yield conditionally independent bank copies. In the large-bank limit the realized log dimensions add and concentrate. The tensor product itself earns the full score. If integral ebits are required, for total entangled dimension $`d'`$ set $`q=2^{\lfloor\,\log_2 d'\rfloor}`$. Alice uses all projectors onto $`q`$-subsets of the common Schmidt basis, each divided by $`\sqrt{\binom{d'-1}{q-1}}`$. Their squared effects sum to identity. She announces the subset and both sides relabel, producing exactly $`\log_2 q`$ ebits on every outcome with a loss of less than one ebit per bank. This finite construction can require very many outcomes, but no prior entanglement. Bob can relabel unitarily. His original effects still factor over singleton blocks, so even a single joint Alice group yields a forest.

The forest rate per original channel use in bits, with all other count branches discarded, therefore equals

```math
\frac{k}{n}v(1-v)^{k-1}\frac{L(n/k)}{\ln\,2}.
```

This expression applies to the one-count contribution with other outcomes discarded. In the main instance it is $`v(1-v)^2\,\log_2(18)/8`$, with leading coefficient $`0.52124062518`$ as $`v`$ decreases after the large-bank limit. The unrestricted diagonal-effect upper coefficient is $`(3/8)\,\log_2(8/3)\approx 0.53063906223`$. More generally $`L(r)/r`$ is a weighted mean of $`\ln\,m/m`$ and $`\ln(m+1)/(m+1)`$, with weights proportional to the two total bin sizes. Among positive integers $`\ln\,j/j`$ is maximal at $`3`$ by differentiation and comparison with $`2`$. Thus the best forest leading coefficient across fixed choices of $`n,k`$ is $`\log_2(3)/3`$. For $`k=1`$ the sole survivor is the whole label and the formula recovers $`\log_2 n`$ bits per success. For $`k=n`$ the label is fixed and the bound is zero.

These are bounds for the specified credit on this pooled input. They do not upper-bound arbitrary two-way channel capacity, extra processing using other count sectors as an entangled resource, or protocols whose qualifying fine effects are diagonal only in a changed bank basis.

## A path and a parallel-edge check

Run [the grouping check](../checks/forests.py). It tests
a three-edge chain in every order, including negative
conditional terms inside a positive total. In a different
test take matching site labels from 2 to 7 on both axes
at fixed losses 0 and 1 on each. Require the two added
sites to agree at Alice, and both survivor sites to agree
at Bob. Either incidence alone forces the other. With
unit weights the conditional entropy score is $`\ln\,6`$,
yet imposing either one of the two checks gives exactly
the same mass as imposing both. Applying the forest
bound to that single leaf without its hypothesis would
give $`2\,\ln(4/3)`$. This is a failure of a proposed
inequality on the parallel edges. The conditional
example gives no improved overall protocol.
