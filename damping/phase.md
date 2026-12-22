# Two interference terms beyond diagonal effects

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

## Result

A diagonal final effect lets us work with probabilities on
the original pairs. The natural question is what remains
true when a lab sends distinct basis inputs to nonorthogonal
outputs. For comparison, replace each output column of
each local operator by its norm times the corresponding
original orthogonal label. This gives a legal diagonal tree
by taking the ratios of child and parent squared norms at
each measurement, with arbitrary completions at zeros.

Orthogonality of Bob's active columns separately on each occupied word and vanishing real interference at shared losses suffice for the norm-replaced upper bound, path by path. Alice's columns can overlap. Bob's columns can even coincide at cells that never occur together. The loss marginal of the actual state need not be diagonal.

The following additive bound uses two types of local overlaps. It also gives a uniform continuity estimate without a lower bound on any positive weight. Two complete instruments below show that dropping either hypothesis in general can give strictly more credit than norm replacement on the same leaves. This comparison concerns a fixed strategy and its replacement. It makes no assertion about the optimum over other strategies.

All logs in the derivation are natural. Divide mass-weighted entropies by $`\ln\,2`$ for bits.

## State and masses

One eight-site word has count-one probability $`3v(1-v)^2`$. Every surviving incidence has the same amplitude before normalization, since two of the three excitations are lost. Conditional on two such successes, the joint pure state before the path maps is

```math
N^{-1/2}\sum_{S,x\in S}|S\rangle|x\rangle|e(S,x)\rangle,\qquad
 N=(3\binom83)^2=28224.
```

Here $`S=(S_1,S_2)`$ is a pair of triples, $`x\in S`$ means $`x\in S_1\times S_2`$, and $`e(S,x)`$ removes the corresponding survivor in each coordinate. Write $`S=e+x`$ for the inverse operation. At endpoints with zero success probability there is no unconditional contribution.

On one path let $`a_S,b_x`$ be the output columns and $`\alpha_S,\beta_x`$ their squared norms. Put

```math
w_{Sx}=\alpha_S\beta_x/N,\quad
 p_S=\sum_{x\in S}w_{Sx},\quad q_e=\sum_x w_{e+x,x},\quad
 M=\sum_S p_S=\sum_e q_e .
```

Drop zero incidences. All subsequent sums use legal positive incidences only. Write $`u_S=a_S/\sqrt{\alpha_S}`$, $`v_x=b_x/\sqrt{\beta_x}`$. For **ordered** distinct $`x,y`$ at loss $`e`$, put $`S=e+x,\ T=e+y`$ and

```math
c_{exy}=N^{-1}\mathop{\mathrm{Re}}\nolimits\!\left(\langle a_S|a_T\rangle
                   \langle b_x|b_y\rangle\right),\qquad
 t_e=q_e+\sum_{x\ne y} c_{exy},\qquad t=\sum_e t_e .
```

Indeed $`t_e=N^{-1}\|\sum_x a_{e+x}\otimes b_x\|^2`$. The actual path mass is $`t`$, which can differ from $`M`$.

With $`f(s)=s\,\ln\,s,\ f(0)=0`$, the signed replacement credit in nats is

```math
B=\sum_e f(q_e)-\sum_S f(p_S)
   = M\,[H(p/M)-H(q/M)] .
```

Orthogonal replacement gives the two indicated diagonal marginals because each of $`(S,x),(x,e),(S,e)`$ determines an incidence. Define the actual signed credit $`J=t[S(A)-S(AB)]`$ using the normalized output. Use zero credit when the corresponding mass is zero. The two positive credits in bits are $`[J]_+/\ln\,2`$ and $`[B]_+/\ln\,2`$.

## A bound using the two kinds of overlap

Define a matrix on loss labels by

```math
\sigma=\sum_S\sum_{x,y\in S}
   \sqrt{w_{Sx}w_{Sy}}\,\langle v_y|v_x\rangle
   |e(S,x)\rangle\langle e(S,y)|.
```

Its diagonal is $`q`$. It uses the **transpose** of each local hit Gram in this convention. Choose any diagonal cover $`\mathop{\mathrm{diag}}\nolimits(d)\succeq\sigma`$. Two choices are

```math
d_e=\sum_{x} w_{e+x,x}\,\lambda_{\max}(G_{e+x}),\qquad
 d_e=q_e+\sum_{e'\ne e}|\sigma_{ee'}|,
 \qquad G_S=(\langle v_x|v_y\rangle)_{x,y\in S}.
```

For the first, apply the eigenvalue bound on each summand indexed by $`S`$. For the second, use diagonal dominance. One can use whichever gives the smaller total charge. The coordinatewise minimum need not be a cover.

Write $`D(a,b)=(f(a)-f(b))/(a-b)`$, with $`D(a,a)=1+\ln\,a`$. Then

```math
\boxed{\quad J\ \le\ B+L+C,\qquad
 L=\sum_e t_e\,\ln(d_e/q_e),\quad
 C=\sum_{e,x\ne y} c_{exy}
       \big[\ln\,q_e-D(p_{e+x},p_{e+y})\big].\quad} \quad\text{(1)}
```

In particular, charge $`[B+L+C]_+/\ln\,2`$ on that leaf, or more conservatively $`([B]_++L+[C]_+)/\ln\,2`$. Take positive parts before summing. If every hit Gram is identity then $`\sigma=\mathop{\mathrm{diag}}\nolimits q`$ and $`L=0`$ is available. If the specified real terms vanish then $`C=0`$ and $`t_e=q_e`$. Even the weaker conditions that $`\sigma`$ be diagonal and $`C\le 0`$ suffice for the signed bound. Cancellations of individual defects are allowed.

### Proof

Put

```math
z_S=\sum_{x\in S}\sqrt{w_{Sx}}\,v_x\otimes |e(S,x)\rangle,\quad
 Z=[z_S]_S,\quad R_{ST}=\langle u_T|u_S\rangle .
```

The output purification is $`\sum_S u_S\otimes z_S`$. Thus

```math
\rho=ZRZ^\dagger,\quad Q=ZZ^\dagger,\quad r=\mathop{\mathrm{Tr}}\nolimits_B\rho,
 \quad \sigma=\mathop{\mathrm{Tr}}\nolimits_B Q,\quad K=Z^\dagger Z,\quad
 P=\mathop{\mathrm{diag}}\nolimits p .
```

Here $`\rho`$ acts on $`BE`$, $`r`$ on $`E`$, and $`R`$ is a positive transposed Gram with unit diagonal. The diagonal of $`K`$ is $`p`$. We have $`\rho\preceq\|R\|Q`$, hence also $`r\preceq\|R\|\sigma`$. Purity and cancellation of the two $`t\,\ln\,t`$ terms give $`J=\mathop{\mathrm{Tr}}\nolimits f(r)-\mathop{\mathrm{Tr}}\nolimits f(\rho)`$.

Relative entropy contraction under tracing out $`B`$, followed by operator monotonicity of log, gives

```math
J\le \mathop{\mathrm{Tr}}\nolimits r\,\ln\sigma-\mathop{\mathrm{Tr}}\nolimits\rho\,\ln\,Q
   \le \sum_e t_e\,\ln\,d_e-\mathop{\mathrm{Tr}}\nolimits R f(K). \quad\text{(2)}
```

This works for unequal traces. The identity $`Z^\dagger(\ln\,Q) Z=f(K)`$ follows from the singular value decomposition on the support. The cover controls just the reference loss state. Dephasing the actual loss state without paying for it would give the wrong direction.

The second step is a tangent inequality at the strictly positive diagonal $`P`$. Let $`H=K-P`$. Then

```math
f(K)\succeq f(P)+\big[D(p_S,p_T)H_{ST}\big]_{ST}.
```

For a direct verification integrate $`s/(1+h)-1+h/(s+h)`$ over $`0< h< \infty`$ to get $`f(s)`$. The derivative at $`P`$ of the resulting matrix expression has precisely the displayed divided differences. The remainder equals

```math
\int_0^\infty h(P+hI)^{-1}H(K+hI)^{-1}H(P+hI)^{-1}\,dh\succeq0 .
```

This remains finite for singular $`K`$. Trace the inequality against $`R\succeq0`$. The diagonal contributes $`\sum_S f(p_S)`$. The off-diagonal product is $`R_{TS}K_{ST}`$, whose real part sums $`\langle u_S|u_T\rangle\langle v_x|v_y\rangle\sqrt{w_{Sx}w_{Ty}}`$ in real part over common losses. Its orientation is essential for complex vectors. Consequently

```math
\mathop{\mathrm{Tr}}\nolimits R f(K)\ \ge\ \sum_S f(p_S)
     +\sum_{e,x\ne y} c_{exy} D(p_{e+x},p_{e+y}).
```

Insert this into (2) and expand $`t_e=q_e+\sum c_{exy}`$ in the term with $`\ln\,q_e`$. This proves (1). For $`M=0`$ the state and all charges vanish. For $`t=0< M`$ the same proof applies with zero actual states.

For completeness, the trace inequality in (2) has a short proof. For positive definite inputs use the positive operator $`\Delta(X)=QX\rho^{-1}`$ on Hilbert-Schmidt space and the isometry $`V(X)=(I_B\otimes Xr^{-1/2})\rho^{1/2}`$. Direct multiplication gives $`V^\dagger\Delta V(X)=\sigma Xr^{-1}`$ and $`V(r^{1/2})=\rho^{1/2}`$. The Schur complement gives
$`(V^\dagger\Delta V+hI)^{-1}\preceq V^\dagger(\Delta+hI)^{-1}V`$. Integrating the resolvent formula for $`-\ln`$ and testing on $`r^{1/2}`$ gives the first inequality, since the left and right multiplication operators commute. The same resolvent formula gives monotonicity of log. One can add $`\delta I`$ to each full input and pass to zero using the support inclusions above. No state is required to have trace one.

## Uniform additive price with no minimum weight

Let

```math
\eta=\sum_S\sum_{x\ne y\in S}\sqrt{w_{Sx}w_{Sy}}\,
                       |\langle v_x|v_y\rangle|,\qquad
 \epsilon=\sum_{e,x\ne y}|c_{exy}|,\qquad
 \kappa=\frac{36\cdot35}{\exp(1)}+\frac{9\cdot35\exp(1)}2 .
```

The following coarser bound is continuous at zero with zero-charge conventions for vanishing prefactors.

```math
\boxed{\quad [J]_+\le [B]_+
    +\min\{t\,\ln\,9,\ t\,\ln(1+36\eta/t)\}
    +\epsilon\,\ln(\kappa M/\epsilon).\quad} \quad\text{(3)}
```

Each word has at most nine hits and each loss at most 36 extensions. Thus $`t_e\le36q_e,\ \eta\le8M,\ \epsilon\le35M`$ by Cauchy-Schwarz. For the row-sum cover, $`\sum_e(d_e-q_e)\le\eta`$. Jensen with weights $`t_e/t`$ proves the second alternative for $`L`$. The eigenvalue cover gives the first. The row bound remains valid if each local row is charged in absolute value before summing over words, as in the numerical checks.

For $`u=|c_{exy}|>0,\ a=p_{e+x},\ b=p_{e+y}`$ we have $`u\le\sqrt{ab}`$ and $`2u\le q_e`$. Integrating $`1+\ln(sa+(1-s)b)`$ from zero to one and using log concavity gives

```math
1+\ln\,u\le D(a,b)\le 1+\ln((a+b)/2).
```

It follows that

```math
|\ln\,q_e-D(a,b)|
 \le \ln\!\left(\frac{q_e/\exp(1)+\exp(1)(a+b)/4}{u}\right).
```

In summing over ordered pairs the $`q_e`$'s occur at most $`36\cdot35`$ times per loss. Each $`p_S`$ occurs at most $`9\cdot35`$ times in each endpoint position. Applying Jensen with weights $`u/\epsilon`$ proves the last term of (3), even for the sum of the absolute contributions to $`C`$.

For a complete instrument $`\sum t=\sum M=1`$. The latter follows from completeness on each input basis pair $`(S,x)`$. Orthogonal replacement also gives a complete diagonal instrument with the same branch weights on these inputs. In a local tree, child-to-parent squared norm ratios implement the diagonal refinements, with arbitrary completion on zero parent columns. If $`\eta_*,\epsilon_*`$ are sums over leaves, Jensen gives a total excess in bits of at most

```math
\frac{\min\{\ln\,9,\ln(1+36\eta_*)\}+
              \epsilon_*\ln(\kappa/\epsilon_*)}{\ln\,2}.
```

This last expression is only a uniform bound. The signed pathwise formula can be much sharper.

## What a gain would require

Apply (1) with the [ordered weighted price](unequal.md).
Use the nonnegative part of $`L+C`$ at each credited
path as an extra payment. It can be capped at $`t\,\ln\,36`$.
Indeed, measuring the loss in the proof only increases
$`S(B|E)`$, and each conditional pure output has at most
36 product terms. Drop the charge on uncredited paths.
For a strict leading gain, the sum of these payments
per pair must exceed

```math
(16/9)\,\ln\,3-\ln\,8+5707/45000 > 0.000469
```

nats. In particular the two zero-charge conditions at
the start of this chapter must fail on more than
0.00013 of the physical probability, since
$`0.00013\,\ln\,36< 0.000469`$. The [coherent product list](merge.md)
has orthogonal hits on each word and uses the other
type of interference.

This bound applies also with the [bank restrictions](unequal.md#revisits-and-the-rate).
Include all other systems in the first laboratory for
each pair calculation. Its columns then carry the full
prefix probability, including interference on other
pairs. Use the positive part separately for each pair
in the upper bound, sum the charges over openings and
divide by the expected number opened, if positive.

## Two complete counterexamples to eliminating one hypothesis

### Vanishing real terms alone

Alice measures the first triple in its label basis and retains the second. Bob measures his first survivor in the eight-point Fourier basis and retains the second. These independent measurements are complete. Every path has orthogonal surviving Alice labels, so $`c=0`$, and mass $`1/(56\cdot8)`$. In the first block Alice's label is fixed and the loss is a pure superposition of three alternatives. The untouched second block has signed credit $`\log_2(56/28)=1`$ bit. Orthogonal norm replacement instead gives a uniform first-block loss on three alternatives and signed credit $`1-\log_2 3< 0`$. The totals after clipping are **one bit versus zero**. Local hit Grams have largest eigenvalue three, and the eigenvalue cover in (1) attains equality on the signed credit.

### Identity hit Grams alone

Use site numbers zero through seven. Let $`X=\{2,3,4\}^2,\ Y=\{5,6,7\}^2`$. Take nine words $`S_{ij}=(\{0,1,i\},\{0,1,j\})`$ indexed by $`X`$ and one further word $`W=(\{5,6,7\},\{5,6,7\})`$. Denote this set of ten words by $`U`$. On the nine-dimensional coordinates choose any unit vector $`z`$ of constant modulus $`1/3`$, and $`P_1=zz^\dagger,\ P_8=I-P_1`$.

Alice's operators on $`U`$ are $`A_k=P_k\oplus\sqrt{k/9}`$ for $`k=1,8`$, vanishing elsewhere. She also has the complementary projection outside $`U`$. On that complementary outcome Bob measures the cell $`x`$ in the input basis. Otherwise Bob acts on $`X\oplus Y`$ by $`B_l=\overline{P_l}\oplus\sqrt{l/9}\,I_9`$ for $`l=1,8`$, with separate singleton input measurements outside $`X\cup Y`$. Each local set is complete by the two complementary projections and $`1/9+8/9=1`$. The flag from Alice matters to ensure the hit condition even on discarded leaves.

A fixed Bob cell gives zero credit by either rule, since $`e`$ and $`S`$ determine each other there. On the four remaining leaves each $`S_{ij}`$ has just its own hit and $`W`$ has nine orthogonal hits. Every hit Gram is identity. In replacement all 18 incidences have the same weight $`kl/(81N)`$. The two marginals have the same multiset of weights, nine singles and one ninefold weight. Thus $`B=0`$ on all four leaves.

In the actual state the nine $`S_{ij}`$ share one loss. Their joint amplitude matrix before the common $`1/\sqrt N`$ factor is $`P_k(\overline{P_l})^T=P_kP_l`$. This sector vanishes for unequal ranks and otherwise contributes $`k\,\log_2 k/N`$ signed bits. The $`W`$ sector contributes $`-kl\,\log_2 9/(9N)`$. The sectors are orthogonal on both Alice and loss, so their mixing entropies cancel. Only $`k=l=8`$ survives clipping. The excess over zero is exactly

```math
\frac{8\,\log_2 8-(64/9)\,\log_2 9}{28224}
 =0.0000516691858296\ldots\ \text{bits per success pair},
```

strictly positive because $`8^9>9^8`$. This failure uses real interference at a shared loss even though each occupied word separately has orthogonal hits.

## Verification and limits

[The program](../checks/interference.py) reconstructs the output tensor in original coordinates from each pair of triples and both survivor indices. It calculates Alice and loss spectra directly, then checks (1) and (3) from the local Grams separately. Use `python3 -B checks/interference.py` with NumPy. The counterexamples have exact proofs above. Numerical stress cases check the implementation and complex orientations.

In the exact complex test, the first triple ranges over the seven-site triples containing at most one of sites 0, 1, 2. The second ranges over five-site triples. Bob's normalized Gram is identity except on cells $`(i,0)`$ for the three distinguished sites. The oriented cycle has overlaps $`0.25\exp(i\theta)`$ for $`\theta=0.17,0.31,0.57`$. Its product has nonzero imaginary part, invariant under rephasing. For corresponding words with the same remaining first pair and the same second triple, Alice has overlaps $`0.27i\exp(-i\theta)`$. Reverse entries are conjugated. These positive Grams are strictly diagonally dominant and scaled by $`1/2`$ to give local contractions. Thus shared products have vanishing real parts exactly. The loss marginal nonetheless has off-diagonal Frobenius norm about $`0.00033345`$, and the positive actual and replacement credits are about $`0.00530841`$ and $`0.00587504`$ bits on that path. This is a check of the case where global Bob orthogonality and loss dephasing would both be unjustified.

The perturbed case changes phases and a hit overlap, and scales one column on each side by $`10^{-70}`$ and $`10^{-60}`$. Further checks cover a branch cancelling exactly to zero despite $`M>0`$, an empty active support and 16 seeded complex rank-deficient paths. The numerical checks use floating point and include no optimization over instruments.
