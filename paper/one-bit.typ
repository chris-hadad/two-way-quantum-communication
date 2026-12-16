// Standalone source. No external fonts, packages, data files or scripts.
#let ink = rgb("#192932")
#let accent = rgb("#005c60")
#let muted = rgb("#455e66")
#let rule = rgb("#a5b9ba")
#let ket(a) = $bar.v #a #sym.chevron.r$
#let bra(a) = $#sym.chevron.l #a bar.v$
#let home = "https://github.com/chris-hadad/two-way-quantum-communication"
#let edition = home + "/blob/99bde6db229c920232fedcf9b4529bd874c485a5/"
#let paper-title = "One nonlinear bit versus complete linear reports in entanglement distillation"
#set document(title: paper-title, date: none, keywords: ("entanglement distillation", "amplitude damping", "syndromes", "feedback"))
#let ribbon(body) = text(size: 9pt, weight: "semibold", tracking: .65pt, fill: accent, body)
#let caption(body) = block(above: 6pt, below: 10pt, text(size: 9.7pt, fill: muted, body))
#let point(name, body) = block(above: 9pt, below: 9pt, inset: (left: 10pt), stroke: (left: 1.5pt + accent), breakable: false, [#text(fill: accent, weight: "bold", name) #body])
#let entry(num, body) = block(above: 4.5pt, below: 4.5pt, grid(columns: (2.5em, 1fr), [#text(fill: accent, weight: "bold")[#num]], body))
#let refnum(n) = text(fill: accent, link(label("bib-" + str(n)), [\[#n\]]))
#let checkfile(f) = link(edition + "checks/" + f + ".py", raw(f + ".py"))
#let chapter(f, body) = link(edition + "damping/" + f + ".md", body)
#set text(font: "Libertinus Serif", lang: "en", size: 11.45pt, fill: ink)
#set page(paper: "a4", margin: (x: 24mm, top: 24mm, bottom: 23mm),
  header-ascent: 8pt, footer-descent: 7pt,
  header: context if counter(page).get().first() > 1 [
    #set text(size: 9pt, fill: muted)
    #smallcaps[Two-way quantum communication] #h(1fr) One nonlinear bit versus complete linear reports
    #v(3pt)#line(length: 100%, stroke: .45pt + rule)
  ],
  footer: context [
    #line(length: 100%, stroke: .45pt + rule)
    #v(3pt)
    #text(size: 9pt, fill: muted)[Preprint 1.0 #h(.7em) 16 December 2026 #h(1fr) #counter(page).display("1 / 1", both: true)]
  ])
#set par(leading: .68em, spacing: .98em, justify: true)
#set math.equation(numbering: "(1)")
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 18.5pt, fill: accent)
#show heading.where(level: 1): set block(above: 13pt, below: 12pt)
#show heading.where(level: 2): set text(size: 13pt, fill: ink)
#show heading.where(level: 2): set block(above: 12pt, below: 7pt)
#show link: set text(fill: accent)
#show raw: set text(font: "DejaVu Sans Mono", size: .85em)
#show math.equation.where(block: true): set block(above: .82em, below: .82em)
#show math.equation: set text(font: "New Computer Modern Math")
#set table(inset: (x: 6pt, y: 5pt), stroke: (x: none, y: .4pt + rule))

#ribbon[QUANTUM INFORMATION  /  PREPRINT]
#v(7pt)
#block(width: 100%)[
  #set par(leading: .34em, justify: false)
  #text(size: 23.5pt, weight: "bold")[One nonlinear bit versus complete \ linear reports in entanglement distillation]
]
#v(2pt)
#text(10.5pt, fill: muted)[#link(home)[Two-way quantum communication project] #h(1fr) Research direction by Chris Hadad]
#v(4pt)
#line(length: 100%, stroke: 1pt + accent)
#v(2pt)

*Abstract.* A receiver holds a word of surviving excitations. The sender can use his report to choose which alternatives will remain coherent. Is it safe to measure a complete linear syndrome and discard the part one does not wish to reveal? We give a counterexample in an ordered distillation experiment on the one-survivor sector of a five-site amplitude-damping code. With $n$ saved blocks, the largest yield when the sender chooses first is $frac(n ln 6,2)$ nats. For any joint preparation, announcing a full linear map over $bb(F)_5$ of rank $r$ costs at least $0.18r$ nats against this global ceiling. Yet one explicit deterministic binary projection beats the ceiling. We prove the converse by pricing both the reduction of support and the bias that helps the sender. The construction uses correlated pairs and a threshold on thirteen sums. We also prove that even a stochastic bit at any bank length falls strictly short of the leading three-rail coefficient.

#v(4pt)
#point[Main comparison.][
  Take $B=frac(ln 6,2)$. Let $Y$ be the mean entanglement left for distillation, in nats, after both reports. The sender's reply may be stochastic in either experiment.
  #set par(justify: false)
  #grid(columns: (1.06fr,1fr), column-gutter: 12pt, row-gutter: 7pt,
    [*Every complete linear report*], [$Y <= n B - 0.18 "rank"(M)$],
    [Every fixed site numbering], [All lengths and all joint inputs],
    [*One specified nonlinear bit*], [$Y > n B + 1.08 dot 10^(-13)$],
    [A single joint measurement], [$n = 93 thin 600 thin 000 thin 000$ saved blocks])
]
The positive bound is for the *whole bank*. A different deterministic test already works at 999,424 flags. Both require ideal operations on very large banks. The ordinary two-way capacity of the channel remains open.

#v(10pt)
#ribbon[WHY THE DISTINCTION MATTERS]
#v(3pt)
For example, fix a loss for which the survivor labels 0, 1 and 2 are equally likely. The remaining pure state has three equal Schmidt coefficients. Compare two ways to learn whether the label is 2.

#block(inset: (x: 4pt, y: 4pt), width: 100%)[
  #set par(justify: false)
  #set text(size: 10.7pt)
  #table(columns: (1.28fr, 1fr, 1fr), align: (left, center, center),
    table.header([*Local measurement*], [*Coherent alternatives*], [*Mean yield, nats*]),
    [Ask only “is it 2?”], [$\{0,1\}, \{2\}$], [$(2/3) ln 2$],
    [Read the full label], [$\{0\},\{1\},\{2\}$], [$0$])
]
#caption[The first measurement preserves the relative phase of 0 and 1. Erasing a finer classical record cannot restore it. These are two readings of the same loss row. Beating a fully optimized silent protocol requires the many-block construction below.]

#v(1fr)
#caption[*Status and contributions.* Pending outside review and submission. Codex developed the mathematics, software and exposition under human research direction. Checks are internal. Sections 1–2 specify the experiment, 3–6 prove the rank bound, and 7–11 give the construction and its finite verification. Sections 12–14 compare other bits, repetition and the three-rail target. Appendix A gives the all-length certificate.]

#pagebreak()
= The ordered experiment <model>

Consider the weight-two parent of Abdelhadi, Jochym-O’Connor, Siddhu and Smolin #refnum(2). Alice retains an orthogonal label on each term in the uniform superposition of the ten two-excitation occupations on five sites. She sends those five qubits to Bob through independent amplitude-damping channels. At survival probability $v$ the Kraus operators are
$ K_0="diag"(1,sqrt(v)), quad K_1=sqrt(1-v) ket(0) bra(1). $
Bob measures the excitation count alone. In increasing order the probabilities are $(1-v)^2$, $2v(1-v)$ and $v^2$. With one survivor the normalized purification is
$ 1/sqrt(20) sum_(x != e) ket(\{x#sym.comma e\})_A ket(x)_B ket(e)_E . $
Here and below the pair in Alice's label is unordered. Bob holds the surviving site and the environment holds the lost site. The environment is inaccessible. We allow ideal local operations and free two-way classical communication (LOCC), with no initial shared entanglement.

== One preparation, two reports

Save $n$ such events, called flags. Write $A$ for a word of unordered pairs, $X$ for one endpoint in each pair and $E$ for the opposite word. Alice may prepare *any joint probability law* $p$ on pair words, including correlations and zeros. To see this, index her public outcomes by tuples $g$ of permutations of the five sites. On label $a$ use the diagonal entry
$ sqrt(frac(10^n p(g^(-1) a),120^n)). $
Twelve permutations map any one pair to any specified pair. The squared entries thus sum to one, and each outcome has probability $120^(-n)$. Both labs relabel in the announced coordinates. Relabeling the loss is just reindexing a sum. Conditioned on this preparation, each of the $2^n$ orientations at $a$ has squared amplitude $frac(p(a),2^n)$.

+ *Receiver report.* Bob applies a diagonal measurement with entry $sqrt(b_s (x))$ and announces $s$, where $sum_s b_s (x)=1$ for every word.
+ *Separating reply.* Alice applies a diagonal measurement with entry $sqrt(q_s (r thin bar.v thin a))$ and announces $r$. The reply specifies, at each position, a bipartition of the five names with the two occupied endpoints on opposite sides. Its conditional probabilities sum to one at every $a,s$. All cuts, including those isolating one name, are allowed.

Each reported outcome uses a single positive square root. Calculations of unreported quantities are uncomputed coherently. Reversible known local phases do not affect the yield. On unused inputs complete the kernels with any legal choices. In particular, the local operations are complete even on incompatible pairs of laboratory labels. The oriented history weights are
$ P(a,x,e,s,r)=p(a) 2^(-n) b_s (x) q_s (r thin bar.v thin a), quad a_i = \{x_i,e_i\}, quad x_i != e_i . $ <weights>

The same reply rule applies to every orientation of a given pair word at the same report. A classical readout of a finer label destroys coherence between its outcomes. Recovering a function of that readout later does not recover the lost phase.
#pagebreak()
= The yield and the two benchmarks <score>

Write $F=(S,R)$ for the transcript. Entropies are in nats unless a base is specified. On repetitions of the prepared bank the available asymptotic yield in nats per bank is exactly
$ Y=H(X thin bar.v thin E,F). $ <entropy>

*Attainment.* Bob projects onto the word of cut sides containing his survivors and announces it. The sides are already fixed for each loss component. Alice can now extract the opposite endpoints of her occupied pairs and read only that word, which equals $E$. The environment was never measured. At fixed $e,s,r$ each $x$ specifies a distinct basis label at both ends. Normalize the weights in @weights on that row to obtain its Schmidt probabilities. Concentrating the corresponding pure states gives @entropy #refnum(1).

*Converse.* Give both labs the loss label. Dephase each conditional pure state in its Schmidt basis to obtain a separable comparison with the same classical probabilities. The relative entropy of the true state with respect to this comparison is $Y$. This cost adds on independent repetitions. On a branch of target rank $k$, any separable state has overlap at most $1/k$ with the target maximally entangled state, by Cauchy–Schwarz on products. Data processing to the branch and the binary target test therefore gives
$ sum_j p_j [f_j ln k_j-h(f_j)] <= Y $
for one bank, with $p_j$ the true probabilities, $f_j$ the target overlaps and $h$ binary entropy. Different comparison probabilities only add a nonnegative divergence. Use rank one on abort. For growing banks, require vanishing mean infidelity and $sum_j p_j (1-f_j) ln k_j=o(n)$, automatic for uniformly linear log ranks and vanishing mean infidelity.

== If Alice chooses first
With a fixed reply kernel independent of $s$, dropping Bob's report can only increase the entropy. At a fixed cut and loss, the possible survivors lie in the product of the sides opposite the losses. Call this the *box*. With no report, orientations at fixed pairs and cuts remain fair. Each cut of sizes $d,5-d$ gives expected log size $frac(ln(d(5-d)),2) <= B$. Independent uniform crossing pairs on a fixed $2$ against $3$ cut attain $n B$. This ceiling is optimized over *all* preparations, even when the late protocol uses a different one.

== What three rails would require
Let $y=Y/(n ln 2)$ in ebits per flag. Crediting rank ten on two survivors gives $frac(2v(1-v)y+v^2 log_2 10,5)$ per use. Alternatively, for a uniform coherently labeled triple on eight sites, at one survivor Alice designates a triple containing one excitation, uniformly over the 30 possibilities. Bob's projection there yields a perfect qutrit with probability $1/3$, otherwise the five-site flag. The unused labels factor out. Crediting just that count gives $frac(3v(1-v)^2,8)(frac(log_2 3,3)+frac(2y,3))$. Both slopes exceed the three-rail coefficient #refnum(2) under exactly the same condition
$ min(frac(2y,5), frac(log_2 3,8)+y/4) > frac(log_2 3,3) quad arrow.l.r.double quad y> frac(5 log_2 3,6)=1.320802 dots . $ <slopes>
The early ceiling is $frac(B,ln 2)=1.292481 dots$ ebits per flag.
#pagebreak()
= What a complete syndrome reveals <layers>

Give the five sites a fixed bijection with $bb(F)_5$ at each position. The bijections may differ. We use $T=M X$ for Bob's entire announcement, with $M$ any matrix over this field. Adding a known translation changes nothing.

#point[Theorem 1.][For every joint pair law and every stochastic separating reply,
$ H(X thin bar.v thin E,T,R) <= n B - 0.18 "rank"(M). $ <rank>
The reference $n B$ is the global early ceiling. For a fixed, known pair the loss already determines the survivor. Silence and full disclosure both yield zero on that input.]

A complete syndrome limits the number of survivors compatible with each loss. Even if Bob sends only part of a value he has *measured in full*, we may give both labs its complete classical record in a converse. A coherent computation that reads just the desired function can escape the bound. Against that cost Bob can help Alice put the likelier endpoint on the larger side. We need to price these two effects on *the same columns*. A dense group of columns may have plenty of redundant names, yet their combined randomness can obscure each individual orientation.

== The column decomposition
Set aside zero columns. Given $A$, the other orientations are independent of the fair bit at such a column. Its expected log side size is at most $B$, even given $T$ and the reply. Among the remaining columns choose a subset maximizing cardinality divided by rank. Enlarge the span by this subset, then continue on the remaining columns in the quotient by that span. Break ties by larger cardinality. No remaining column lies in the new span, since adding it would increase the ratio.

Write $N_j,r_j,d_j=N_j/r_j$ for the size, rank increment and density of layer $j$. Densities decrease weakly, since a rise would make the union beat the previous choice. In its quotient each layer satisfies
$ |U| <= d_j "rank"(U) quad "for every subset of its columns" U . $ <uniform>
Use coordinates adapted to the nested spans. The $r_j$ new output coordinates $T_j$ come from the layer plus an offset fixed by the later names $W_j$. Earlier columns contribute nothing there. The sum of the rank increments is the rank of $M$.

== Retaining several bases
Within a layer of rank $r$ and density $d$, for each integer $1<= k<= d$ we need a random union of $k$ disjoint bases including each column with probability $k/d$. The partition and uniform-density facts are classical #refnum(3) #refnum(4). Here is the argument for this use.

Consider vectors $0<= z_i<=1$ with total $k r$ and $z(U)<=k "rank"(U)$ for every subset. The constant vector $k/d$ is feasible by @uniform. Tight sets are closed under intersection and union by rank submodularity. Take a maximal chain of tight sets from empty to full. Every successive difference has integer mass. If one contains a fractional entry it contains two. No tight set separates them, since intersecting it with the upper chain member and adjoining the lower member would refine the chain. A small transfer either way is possible. Thus every vertex is integral. Decompose the constant vector into vertices and apply Edmonds' partition criterion #refnum(3) to the selected set. Its $k r$ columns split into $k$ independent sets, each necessarily a basis. This argument avoids a pitfall of deleting bases greedily. For instance the four columns $e_1,e_1,e_2,e_1+e_2$ admit two disjoint bases. Removing the last two first leaves two parallel copies of $e_1$.
#pagebreak()
= Two bounds from the same bases <count>

== Counting names at a fixed loss
For a side of size $m$ let $u=cos(pi/5)$ and $v_0=cos(2pi/5)$. In order from size one through four set
$ ((u_m,v_m))_(m=1)^4 = ((1,1), (u,v_0), (2u/3, 2v_0/3), (1/4,1/4)). $
The five character averages of a uniform name on that side have absolute values $1,u_m,u_m,v_m,v_m$ in some order. Sum two fifth roots of unity and take complements to check the middle two cases. Define
$ c_m (d)=-ln frac(1+2u_m^d+2v_m^d,5), quad
  g_m (d)=ln m - frac(c_m (d),d), quad a_m (d)=d g_m (d). $ <chars>

At fixed loss, transcript and later names, count assignments in the current layer by drawing a name uniformly and independently from each available side. Character inversion bounds the probability of the specified layer output by the average over uniform frequencies $xi$ of $product_i f_i (xi)$, where $f_i$ is the absolute character average evaluated at the frequency paired with column $i$. Take a random basis $K$ from Section 3. Its inclusion probabilities give
$ bb(E)_xi product_i f_i (xi) = bb(E)_xi product_K (product_(i in K) f_i (xi)^d)^(Pr(K))
  <= product_K (bb(E)_xi product_(i in K) f_i (xi)^d)^(Pr(K)). $
Here $Pr(K)$ denotes the mass of a basis, and the products use positive masses only. The inequality is Hölder's. On a basis the frequency evaluations are independent uniform field elements. The expectation for column $i$ is $(1+2u_(m_i)^d+2v_(m_i)^d)/5$, and its inclusion probability is $1/d$. Multiply back the side sizes. The log count is at most $sum_i g_(m_i) (d)$. Read layers in reverse order in the entropy chain, dropping earlier equations. This is an upper bound even if some of the counted words have zero amplitude. A second bound, $(N-r) ln 4$, follows by solving for any basis after all other names in the layer are fixed.

== How much help can the syndrome give?
Let $O_i$ be the fair orientation bits given the pair word. In layer $j$ let $L_j$ be the sum of their individual expected divergences from fair after observing $A,W_j,T$. Giving the reply changes none of these posteriors. Define
$ D_j=sum_(l<=j) r_l ln 5-H(T_(<= j) thin bar.v thin A,W_j), quad D_0=0 . $
These nonnegative deficits measure how much less than the full field entropy the preceding outputs carry. For an integer $1<= k<d_j$ we will use
$ (1-k/d_j)L_j <= D_(j-1)-D_j+r_j delta_k, quad
 delta_k=cases(ln 5-frac(3,2) ln 2 & quad k=2,ln(1+2u^(2k)+2v_0^(2k)) & quad k!=2). $ <retained>
The difference of deficits allows an earlier output to convey information about a later bit. Dropping it separately in each layer would leave that possibility unpaid.
#pagebreak()
= The orientation charge <price>

*Proof of @retained.* Draw the union $K$ of $k$ bases independently in the layer. Let $U$ be its complement there. By conditional independence before the report, the sum over $i in U$ of $I(O_i;T thin bar.v thin A,W_j)$ is at most $I(O_U;T thin bar.v thin A,W_j)$ at fixed $K$. The outputs after layer $j$ are already known. In the subtracted conditional entropy read $T_j$ first. For the earlier outputs condition additionally on $O_K$, revealing the rest of the current layer. The resulting term is $H(T_(<j) thin bar.v thin A,W_(j-1))$. We need only show
$ H(T_j thin bar.v thin A,W_j,O_U) >= r_j (ln 5-delta_k) . $
Given the pairs, each retained bit scales its column by a nonzero endpoint difference, up to translation. The collision probability of their sum is the mean squared absolute Fourier transform by Parseval. Apply the basis argument of Section 4 with density $k$ on the retained columns and squared two-site factors. This gives at most $((1+2u^(2k)+2v_0^(2k))/5)^(r_j)$. Shannon entropy dominates negative log collision probability. Averaging the resulting inequality over $K$ includes each omitted site with probability $1-k/d_j$.

*The sharper two-basis step.* Use the second scaled basis as coordinates. The sum is $Z+V$ up to translation, where $H(Z)=r_j ln 2$ from the first basis and $V$ consists of independent fair bits independent of $Z$. In one cyclic coordinate write $p_i$ for the law of $Z$ and $w_i=p_i+p_(i-1)$. Expansion and log-sum give
$ 2 H(Z+V)-2ln 2-H(Z)
   =sum_(i\:p_i>0) p_i ln frac(p_i,w_i w_(i+1)) >= 0, $
since $sum_i w_i w_(i+1)=1-sum_i p_i p_(i+2)<=1$. In the chain rule for the vector sum, condition on both preceding input prefixes separately. Applying the scalar inequality leaves at least $r_j ln 2+frac(H(Z),2)$. This proves the special value of $delta_2$.

== One price for each density
Write $d=d_j$. Put $d_* = 51/14$. At shared endpoints make a consistent choice for equal densities.
#block(width: 100%, breakable: false)[
#set text(size: 10.6pt)
#table(columns: (1.14fr,1fr,1fr,1fr,1fr,1fr), align: center,
 table.header([*Density*], [$[1,2]$], [$[2,d_*]$], [$[d_*,6]$], [$[6,12]$], [$[12,infinity)$]),
 [Retain $k$], [Use pivots], [$1$], [$2$], [$3$], [$floor(d/2)$],
 [Price $C$], [$0$], [$0.63$], [$1.01$], [$2$], [$d/4$])
]
At positive price set $t=C(d-k)$. If the first endpoint has posterior probability $p$ and receives a side of size $m$, subtract $t D(p parallel 1/2)$ from $p a_m+(1-p)a_(5-m)$, with binary divergence. The site average is a charge *per rank*. The amount to restore per layer is $frac(t L_j,d_j)$, at most $C(D_(j-1)-D_j+r_j delta_k)$ by @retained. The difference terms sum to a nonpositive number since the prices are nonincreasing in layer order.
#pagebreak()
= Why five outputs matter <junction>

The binary Gibbs bound on the charged expression is
$ F_m=t ln frac(exp(a_m/t)+exp(a_(5-m)/t),2) . $ We need its site average, plus $C delta_k$, to be at most $d B-0.18$. For $d<=2$ the pivot bound leaves at least $2B-ln 4>0.18$. For the finite intervals it suffices to check endpoints. At *fixed* posterior and cut the charge is convex in $d$ because each $a_m$ is a log sum of exponentials of affine functions. At 2, 6 and 12 the applicable prices pass by rational power comparisons (#checkfile("density")). At $d_*$ the unconstrained calculation certifies only $0.1786$. We use the actual cyclic translations there.

Given the pairs and later names, the full syndrome on any active site adds one of two distinct vectors to independent noise. Absorb the first translate. The coset of the line generated by the difference gives no information about the bit. In cyclic coordinates on that line let $q_i$ be the noise law. Output $i$ has probability $w_i/2=(q_i+q_(i-1))/2$ with odds $q_i:q_(i-1)$. List the side size $m_i$ for the untranslated bit at each output. A randomized reply averages such lists. The cyclic constraint on the posterior odds is what the Gibbs bound ignored. Put
$ b_i = exp frac(a_(m_i)+a_(5-m_(i+1)),2t) . $
Reindex the two appearances of each $q_i$. The mean charged expression is bounded by
$ t sum_(i\:q_i>0) q_i ln frac(b_i sqrt(w_i w_(i+1)),2q_i)
 <= t ln (frac(1,2) sum_i b_i sqrt(w_i w_(i+1)))
 <= t ln frac(lambda_"max"(D),2), $ <cycle>
by Jensen and the Rayleigh quotient. Here $D$ is the symmetric adjacency matrix of the cycle with edge weights $b_i$, and $sum_i w_i=2$. Zero outputs need no posterior. For this line relaxation the bound is exact. Normalize a positive top eigenvector $z$ to squared norm two and take $q_i=frac(b_i z_i z_(i+1),lambda_"max")$. The eigenvector equation gives $w_i=z_i^2$.

#checkfile("line_price") rounds $exp(a_m/(2t))$ upward in units of $10^(-5)$ and checks positive leading principal minors of a scalar matrix minus the rounded adjacency for all $4^5$ lists. Positive weights make this rounding safe by the Rayleigh quotient. For $k=1,2$ the caps on $lambda_"max"$ are $9.005,9.063$. After restoring $C delta_k$ the margins below $d_* B$ exceed $0.181085$ and $0.180878$ respectively. For interpolation, hold the actual line law fixed at both endpoints. No simultaneous realization of the optimizing line laws is required.

*The tail.* For $d>=12$ use $t/d>=d/8$ and $C delta_k <= (k+1)(0.655^k+0.096^k)<0.74$, decreasing from $k=6$. The $c_m$ for $m>=2$ increase and exceed $1.38$ at 12. Also $0<=g_3-g_2<=ln(3/2)$ by @chars. From $ln cosh x<= x^2/2$, the excess over $d B$ including the refund is at most
$ -1.38+ln^2(3/2)+0.74, quad -12(B-ln 2)-0.69+ln^2(4)+0.74 $
for $m=2,1$ respectively. Both are below $-0.18$. Sum over ranks and restore the zero columns to obtain @rank.
#pagebreak()
= A binary decision that beats silence <protocol>

#point[Theorem 2.][There is a deterministic two-outcome measurement by Bob, with a stochastic reply by Alice, for which
$ n=93 thin 600 thin 000 thin 000, quad Y-n B > 1.08 dot 10^(-13) " nats". $ <gain>
The very same preparation attains $n B$ when Bob stays silent.]

We specify the distribution on pairs first. It is convenient to describe joint laws on pairs, cuts and orientations. Their marginals set the *preparation* and their conditional laws set *different replies*. Alice never measures which component of a mixture was used.

== Three local reference laws
Number the sites from 0 through 4 and assign marks $f=(1,-1,0,0,0)$. Name each cut by its two-site side. On three flags use the following distributions of cut triples.

- $C$ chooses each cut independently and uniformly among the three pairs of neutral sites.
- $C_+$ and $C_-$ choose uniformly among triples with one mark and one neutral on each small side, subject to the product of the three small-side marks being $+1$ or $-1$ respectively.

Given the cuts, choose a crossing pair uniformly among the six possibilities at each position, independently, then orient each by a fair coin. On a triple define
$ U=product_(i=1)^3 f(X_i), quad V=product_(i=1)^3 sum_(j in A_i) f(j), quad
  t=1/12000, quad w=64/12037. $
Use $B_0=(1-w)C+frac(w(C_+ + C_-),2)$ and $B_±=(1-w)C+w C_±$. On pair words alone the densities of $B_±$ relative to $B_0$ are $1±t V$. Indeed, for a pair with one mark and one neutral, three split cuts cross it. Two use that mark on the small side, one uses the other. If $V!=0$ the fraction of the baseline mass from split cuts is
$ frac(w/8,(1-w)(2/3)^3+w/8) = 27t. $
Multiply by $V/27$ for the signed change. If $V=0$ a site has no preference under a mark swap. Every pair can be crossed by a split cut, so the baseline has full pair support and both densities are positive. The density identity survives adjoining the fair orientations. It need not survive adjoining the cuts.

== Correlate the signs
Form a group of $m=2 thin 400 thin 000 thin 000$ triples. Take $P=(B_+^m+B_-^m)/2$, a mixture of two product laws. Its pair marginal has density
$ F=(F_+ + F_-)/2, quad F_± = product_(i=1)^m (1 ± t V_i) $ <mixture>
against the pair marginal of $B_0^m$. Here $F$ denotes a density throughout Sections 7–10. Use thirteen independent groups. Prepare the product of their $P$ pair marginals by the filter in Section 1. Mixing anew at every triple would erase the correlation that we exploit.

Why use a single sign for so many triples? An unusually large sum of survivor products favors one sign. On precisely those outcomes we can change how Alice distributes the cuts, keeping the preparation fixed. The log of a mixture of two product densities is then smaller than the log of the favored density by nearly $ln 2$. We must check whether the saving and the change in log box size together can pay for the announcement.
#pagebreak()
= Pay for both answers <decision>

Within each group let $S$ denote the unannounced sum. Compute $S=sum_(i=1)^m U_i$ and $j=floor((abs(S)+250)/500)$. Let $cal(C)$ be the set of thirteen-component score vectors with every $j<=180$ and total at least 676.

#point[The measurement.][Bob projects onto membership in $cal(C)$ versus its complement. No individual group score, sum or product is read. On *yes* Alice draws the cuts from the conditional law given the pairs in $B_0^m$, independently in each group. On *no* she uses the conditional law in $P$ instead. Each cut tuple is one outcome.]

These are complete instruments even on words that cannot trigger the given answer. At omission, use the no reply unconditionally. At fixed supported cuts each crossing word is then equally likely, since every mixture component draws its pairs uniformly given the cuts. Loss rows are uniform on the box. Fair orientations give exactly $n B$. Requiring Bob's measurement with those earlier cuts could only reduce the entropy.

== A lower bound with no cancellation of large totals
Write $L$ for the log box size in one group. In that group let $cal(A)_j$ be the event of score $j$, and let $bb(E)_0,bb(E)_+$ denote expectation under $B_0^m,B_+^m$. Swapping the marks on the first axis of every triple interchanges signs and negates $S$. The score and log size are unchanged. Hence $p_j=bb(E)_+ 1_(cal(A)_j)=bb(E)_0 [F 1_(cal(A)_j)]$. For a sign-invariant function $phi$ of the cuts and losses, put $N=bb(E)_0 exp(phi)$ and
$ W_j=bb(E)_0 [1_(cal(A)_j) F (L-ln F+phi-ln N)]-bb(E)_+ [1_(cal(A)_j) L]. $ <single>
Writing $p$ for the yes probability, we claim
$ p=sum_(bold(j) in cal(C)) product_(i=1)^13 p_(j_i), quad
  Y-n B >= 13 sum_(bold(j) in cal(C)) W_(j_1) product_(i=2)^13 p_(j_i) - h(p). $ <payment>

To prove this, express the conditional surprisal as log row mass minus log cell mass. Replacing the numerator by a reference row law lowers the mean by the divergence of the actual row law from that reference. Give yes mass $p$, with independent group rows from $B_0^m$ tilted by $frac(exp(phi),N)$. Give no mass $1-p$, with group rows drawn independently from $P$.

On a yes cell the density relative to the untilted reference cells is $product_i F_i$, one factor per group. On a no cell it is one relative to the omission cells. Subtract the full omission mean $n B$. The no log sizes cancel, leaving the subtraction in @single on the yes set and the *whole* binary entropy bill. Symmetry gives @payment. This calculation never assumes independence after conditioning on the answer.

#v(7pt)
#ribbon[WHICH GROUPS DRIVE THE GAIN?]
#v(3pt)
#[
#set text(size: 10.5pt)
#table(columns: (.96fr,1.13fr,1.06fr,1.62fr), align: (left,right,right,right),
  table.header([*Score $j$*], [*Before the bit*], [*Given yes*], [*Contribution per yes*]),
  [0–19], [56.385%], [3.899%], [$-1.335$ nats],
  [20–39], [33.870%], [20.019%], [$-0.998$ nats],
  [40–59], [8.842%], [40.284%], [$10.107$ nats],
  [60–79], [0.872%], [28.462%], [$14.986$ nats],
  [80–99], [0.030%], [6.788%], [$5.381$ nats],
  [100–180], [below 0.001%], [0.547%], [$0.583$ nats])
]
#caption[The percentages describe one group. The last column groups the lower-score calculation in @payment by $j_1$ and divides by $p$, including the factor thirteen and before the binary cost. Only retained bins are shown. These rounded diagnostics illustrate the mechanism. Section 10 checks the sign without relying on rounded numbers.]
#pagebreak()
= How to evaluate the group score <details>

A yes event is unlikely. To prove that its weighted contribution survives the cost of the bit, we need bounds on the selected cells, including the correlations induced by selection. This section gives those bounds without expanding the bank.

== The unobserved sign
For $lambda=F_+/(F_+ + F_-)$, expanding the log of the mixture gives
$ -F ln F = -frac(1,2) sum_(sigma in \{+ #sym.comma -\}) F_sigma ln F_sigma + F ln 2-F h(lambda). $
Use $h(u)<=2 ln 2 sqrt(u(1-u))$. To verify it put $u=(1+tanh x)/2$ for $x>=0$ by symmetry. Then $cosh(x) h(u)$ has derivative $sinh(x) ln(2 cosh x)-x cosh x<=0$. Indeed $x coth x-ln(2 cosh x)$ decreases to zero by $tanh x<=x$. Use continuity at the endpoints. Thus, within $cal(A)_j$, the contribution of $-F ln F$ in @single is at least
$ -bb(E)_0 [1_(cal(A)_j) F_+ ln F_+] + p_j ln 2
    - (ln 2) bb(E)_0 [1_(cal(A)_j) product_i (1-t^2 V_i^2/2)]. $ <overlap>
Here symmetry handles the first term, and $sqrt(1-r)<=1-r/2$ bounds the overlap of the two densities. Crediting all of $ln 2$ without the last term would overstate the gain.

== The row tilt
On a triple whose cuts are three neutral pairs put $Z_i=product_j f(E_(i j))$, the product on its three lost names. Otherwise set $Z_i=0$. This vanishes unless all three survivors are on small sides. When the product is nonzero it equals $V_i$. Put
$ z=(1-w)/27, quad y=frac(0.19 (sum_i Z_i)^2,m z), quad phi=y-frac(y^81,81!). $
The tilt changes the *reference row* only. Neither laboratory needs to know the lost names when choosing its measurement.

Let $P_80$ be the exponential series through degree 80. Integrating $1-(ln P_80)'=y^80/(80! P_80 (y))$ from zero gives $exp(phi)<=P_80 (y)$. Under $B_0$, $Z_i$ has mass $z/2$ at either sign. Bound the moment-generating series of their sum coefficientwise by $exp(ceil(m z)(cosh u-1))$, using $1+a$ bounded coefficientwise by $exp(a)$ for nonnegative coefficients and zero constant. This bounds $N$ above.

Under the $F_+$ tilt of $B_0^m$, condition on *all* the $U_i$. By definition $U_i Z_i=0$, including on split cuts. At zeros the $Z_i$ are independent with probabilities $frac(z(1±t),2a_0)$ at $±1$, where $a_0=Pr_+ (U=0)$ per triple. Thus
$ exp(ceil(frac(m z, a_0))(cosh u-1)+ceil(frac(m z t,a_0)) sinh u) $
bounds the series even with fewer than $m$ opportunities. To reproduce the moments of $exp(a(cosh u-1)+b sinh u)$, take $R_0=1$ and differentiate to obtain
$ R_j=sum_(i=1)^j binom(j-1,i-1) R_(j-i) c_i, quad
 c_i=cases(a & quad i " even", b & quad i " odd"). $
With the displayed ceilings the bound on $R_162$ makes the conditional mean of $frac(y^81,81!)$ less than $10^(-15)$. This error applies even to the unlikely selected bins.
#pagebreak()
= A finite certificate for the sign <arithmetic>

*The one-step laws.* Write $a_v=Pr_+ (U=v)$ for $v=-1,0,1$ on a triple and
$ P_l (s)=[x^s](a_(-1)/x+a_0+a_1 x)^l. $
For the last term of @overlap take the analogous weight under $B_0$ multiplied by $1-t^2 V^2/2$. This is a subprobability. With $L_1$ the triple log box size put
$ c_v=bb(E)_(B_0)[1_(U=v) (1+t V)(L_1-ln(1+t V))]
       -bb(E)_(B_+) [1_(U=v) L_1]. $
Neutral permutations and even numbers of mark swaps reduce cut triples to three representatives, one neutral and one of each split sign. They preserve the scores. The constant $3 ln 2$ in $L_1$ cancels at each $v$ by the pair-marginal identity. The rest is $ln(3/2)$ times the number of large survivor sides. At sum $s$, the two log sizes and the plus log likelihood in @single and @overlap contribute $m sum_v c_v P_(m-1) (s-v)$. The positive $y$ term contributes
$ 0.19 [P_(m-1) (s)+(m-1) z t^2 P_(m-2) (s)]. $
Expand the square. A nonzero $Z_i$ forces $U_i=0$, and under the tilted law the first two moments of $Z$ are $z t,z$. Only after grouping both tails in each bin do the symmetry arguments apply.

*Computing large powers.* For $p_j=[x^j](a/x+b+c x)^l$ the positive ratios follow by differentiation,
$ r_j=frac(p_j,p_(j-1))=frac((l-j+1)c,j b+(l+j+1)a r_(j+1)). $
At $j=190 thin 000$ bound below by zero and above by omitting the last denominator term. Recurse downwards with outward rounding. Repeat with $a,c$ exchanged. Normalize through $168 thin 000$ on each side. The check bounds the combined normalized tail by $10^(-46)$ via exponential moments at $1001/1000$ and its reciprocal, using $ln(1+u)>=u-u^2/2$ at $u=0.001$. Restore the subprobability mass by upward squaring. The last included score bin ends at $90 thin 249$. Larger magnitudes go to no.

*Combining groups.* For logarithms, reduce by powers of two and use the positive odd expansion of twice the inverse hyperbolic tangent with its geometric tail. Use the integer grid $10^(-52)$ and fold totals above 676 into that last index. Convolve twelve nonnegative probability tables. Add $6p_j$ to each $W_j$ to get a nonnegative lower table before combining it with the other twelve. Subtract $13 dot 6p$ with the upper probability. Finally use $-h(p)>=p ln p-p$ at that upper endpoint.

#point[Directed result.][#checkfile("threshold") verifies all 1,000 pair words, three cut orbits with 1,728 histories each, the moment bounds and 181 bins. It gives $101310939 < p dot 10^20 < 101310940$ and a lower gain of $10818141 dot 10^(-20)$ nats. Thus @gain follows. The computed lower score before paying for the bit is about $28.725$ nats per yes, against a charge just under $28.618$. The net lower margin is about $0.107$ nats per yes, weighted by a probability near $10^(-12)$.]
#pagebreak()
= What the strict inequality buys <finite>

The attained advantage is a statement about ideal local operations and repeated banks. It is worth checking that averaging, success probability and rank all describe the same protocol.

== Count the alternatives
Within a positive row the rank counts the survivor words in the opposite box satisfying the indicated decision. On no, the cuts of each group must admit at least one consistent sign in @mixture. An inconsistent tuple removes the entire row. On the remaining no rows the words have equal weights. On yes the probability weights are proportional to the product of the thirteen densities $F$. The rank is at most $3^n$, but replacing the entropy on yes by the log rank would be invalid.

In this decision $n$ is three times the number of triples. The ratio of any two positive probability weights in a row is at most $((1+t)/(1-t))^(n/3)$. As $27(1+t)<64(1-t)$, every positive conditional Schmidt probability exceeds $2^(-2n)$. Beyond the count records and concentration, the permutation announcement uses at most $ceil(n log_2 120)$ bits. Bob sends one bit. The cut tuple, sides and recovered losses use at most $ceil(n log_2 10)$, $n$ and $ceil(n log_2 5)$ bits respectively. There is no free seed, shared ebit or loss oracle.

== A finite target for this particular bit
For $k=10^52$ independent collected banks, target
$ L=floor(frac(k(n B+5 dot 10^(-14)), ln 2)) quad "Bell pairs". $ <target>
In the proof, draw a Schmidt index given each public label. Its surprise in bits lies in $[0,2n]$ with mean $Y/(ln 2)$. The expected sum exceeds $L+1$ by more than $8 dot 10^(-14) k$. By Hoeffding's inequality #refnum(5) the expected conditional mass of probabilities above $2^(-L-1)$ is at most
$ exp(-frac(2k(8 dot 10^(-14))^2,(2n)^2)) < exp(-1000). $
Abort if this mass exceeds one half on a label sequence. Otherwise project away the large entries and abort on the discarded part. Failure costs at most twice the excluded mass. On success, renormalization leaves each entry at most $2^(-L)$, sufficient for exact conversion by majorization #refnum(6). A product fallback gives full trace-norm error at most $4 exp(-1000)$. On the same collected flags the early ceiling and the overlap test give $f L ln 2 <= k n B + ln 2$. Hence $1-f>5 dot 10^(-25)$, since $B<1$ and $L ln 2>k(n B+5 dot 10^(-14))-ln 2$.

At fixed $0<v<1$, reserve a positive frequency slack $delta$ in $N$ independent parents. Each required count has shortage probability at most $exp(-2 N delta^2)$. Add twice that probability per category to the trace-norm error. Discard incomplete banks. Increase the number of repetitions before removing the rate and frequency slacks, then take the high-loss limit. Neither endpoint supplies one-survivor flags from a two-excitation parent.

A fixed positive gain per bank persists under independent repetitions. The required precision is severe. Here a mean gain of order $10^(-13)$ nats must be resolved on a baseline above $8 dot 10^10$ nats. The score difference in @payment avoids subtracting two estimated extensive entropies at ordinary machine precision.
#pagebreak()
= How much can one bit do? <other>

The calculation above proves a strict gain. We can also change the length, the number of projections used in a local calculation and the stochasticity of the answer. None of the lengths here is claimed minimal. The accompanying proofs and checks specify these additional examples in full.

#block(breakable: false)[
#set text(10.6pt)
#table(columns: (1.4fr,1fr,1.4fr), align: (left,right,right),
  table.header([*Bob's instrument*], [*Saved flags*], [*Lower bound (ebits per flag)*]),
  [A bank of cubic sign words], [999,424], [$1.47 dot 10^(-21)$],
  [A bank of Walsh sign words], [16,777,216], [$1.11 dot 10^(-12)$],
  [Positive quartic odds], [700,000], [$1.19374 dot 10^(-12)$],
  [Positive quartic odds], [2,800,000], [$2.66238 dot 10^(-11)$],
  [Tabulated noisy likelihood], [4,000,000], [$2.44228 dot 10^(-11)$])
]
#caption[Every row includes the complementary answer. These are strict lower bounds against the global silent ceiling. The upper bounds on actual gains can overlap. The first two measurements are deterministic.]

*Shorter deterministic tests.* Replace the hidden sign per group by a whole hidden sign word drawn from a list in the probability calculation. With two flags per block form $U_j=f(X_(2j-1)) f(X_(2j))$. For a list of signs $c$ compute many projections $sum_j c_j U_j$ and ask only whether *any* reaches the threshold. Most importantly, Bob never reads which projection succeeded. The proof uses the discount in mixture density when a true component is singled out, then bounds false hits using character overlaps and tilted ternary sums. The cubic construction evaluates polynomials over $bb(F)_1021$ and uses $1021^4$ directions. Its smaller bank still requires an enormous measurement.

*Noisy tests.* An earlier construction uses a tabulated function of a cyclic sum and a preparation tilted by a related pair sum. One residue forbids the rare answer. In the two quartic examples the odds are a positive polynomial in the cyclic distance, so either answer remains possible everywhere. Alice uses one kernel on rare and a sign and cuts on common. Her sign is part of the reply. It is charged accordingly. The larger quartic guarantee exceeds the earlier *lower bound* per flag by over 9%.

*Two controls.* For Theorem 2 the change in mean log size occurs only on yes and is at most $n p ln(3/2)$. Thus the gain per flag is below $5.93 dot 10^(-13)$ ebits. The target from the four-million-flag trial would be impossible here. For any fixed pair of balanced response kernels, swapping their roles negates the change in mean log size. Indeed their two unconditional log sizes each average to $n B$. A rule yielding more than $n B$ therefore becomes a losing rule on reversal, even before charging entropy within the boxes.

*Revealing more.* In the four-million-flag example take a two-flag group with neutral small sides and both survivors on the large sides. There are nine reference-box entries before restrictions, with possibly unequal actual weights. Fix every other survivor coordinate. Reading either signed sum then leaves at most five entries, or seven if only its cyclic distance is revealed. With the stated replies the yield falls more than 0.239 nats per bank below the global silent ceiling. This comparison alone does not identify the best silent yield on the tilted input. The #chapter("bank-bit")[calculation of the exceptional mass] uses the actual report on every input. It leaves open redesigning the entire protocol for a different measurement.
#pagebreak()
= Deterministic decisions on repetition <fixed>

Theorem 2 fixes a binary partition at Bob and allows Alice to randomize. A different question is whether one can fix *both* decisions with no asymptotic rate loss, if the number of announced symbols is allowed to grow.

#point[Proposition.][Take any fixed prepared bank in Section 1, now with any finite report alphabet. Put $J=I(X;S)$ and $K=I(A;R thin bar.v thin S)$. On $k$ independent copies of this bank there are two deterministic decision rules with yield at least
$ k Y - d(k J) - d(k K), quad d(t)=ln(1+t/(ln 2))+4ln 2 . $ <det>
The statement concerns the two reports. The preparation and terminal distillation are unchanged.]

This uses the strong functional representation lemma of Li and El Gamal #refnum(7) in natural units. The sharper inequality of Li #refnum(8) allows $d(t)=ln(4+t/(ln 2))+0.24 ln 2$. The point here is how to apply the classical result without physically reading any hidden random tables.

*Proof.* Bold symbols describe the $k$ banks. Put $Z=(bold(X),bold(E))$, which determines $bold(A)$, and $F=(bold(S),bold(R))$. Represent Bob's repeated channel *on the label probabilities* as a deterministic function of $bold(X)$ and an independent random table $U$ with
$ H(bold(S) thin bar.v thin U)<= k J + d(k J). $
For each possible first answer word use Alice's conditional input law and represent her repeated channel the same way. Draw this family of tables $V$ independently of $Z,U$. By concavity of $d$,
$ H(bold(R) thin bar.v thin bold(S),V)<=k K+d(k K). $
For finite inputs a seed can be replaced by its table of values. Retain only legal outputs on each supported input and complete unused ones with valid cuts. The marginal law of $(Z,F)$ is the required product law and $I(Z;F)=k(J+K)$ by the order of messages. Since $F$ is determined given $Z,U,V$, independence gives
$ I(bold(X);U,V thin bar.v thin bold(E),F)
  <= I(Z;U,V thin bar.v thin F)
  = H(F thin bar.v thin U,V)-I(Z;F)
  <= d(k J)+d(k K). $
The first inequality expands the information with the losses first. The mean conditional yield over fixed tables is therefore at least @det. Choose a pair of tables at least as good as the mean. Implement each as a partition with one projector per actual outcome.

There is no common seed in the physical protocol. The two logarithmic costs vanish per repetition. This procedure can use *words* of outputs. In particular it does not round a stochastic bit to a deterministic bit at fixed length or fixed communication budget.

*An example of the distinction.* For the tabulated noisy bit, the #chapter("bank-bit")[mean conditional report divergence] in #raw("bank_steps.py") exceeds or equals $J$ and is below $0.0041$. It is the sum of $J$ and the divergence of the report marginal from its reference. The #chapter("bank-cycle")[cyclic calculation] retains the latter term to prove $Y-n B>0.00006771$ nats. Given the bit, there are at most $2 dot 10^n$ possible replies including a sign, so $K<=n ln 10+ln 2$. At $k=10^6$ the two deductions in @det together are less than 45 nats, leaving a gain of more than 22 nats over the silent ceiling on the whole repeated input. The length is four trillion flags. There is no efficiency claim for constructing or storing the tables.
#pagebreak()
= The limit of a single bit <limit>

The separation compares two ways of extracting information. It does not say how close either comes to the best known leading channel rate. Here is a constraint independent of the choice of input.

#point[Theorem 3.][For every positive $n$, every prepared law and every stochastic binary receiver measurement followed by a joint separating reply in Section 1,
$ Y < n (ln(5/2) - 1/1250). $ <bound>
In particular, the yield is below 1.32077394 ebits per flag. The two leading coefficients are below 0.52830958 and 0.52831380, respectively. Three rails gives more than 0.52832083. Even a tie in this experiment needs at least three possible first answers.]

The numerical bounds use the unrounded constants in @slopes. The statement holds conditionally on the public preparation, then in expectation with the actual numbers of saved flags. Repeating fixed banks with one bit per bank cannot close the gap.

== The obstruction
Optimizing the two answers in isolation would allow the receiver to favor a different set of survivor words for each answer without paying the change on its complement. One must preserve $b_0 (x)+b_1 (x)=1$ on *every* survivor word. A second constraint is subtler. At any proposed reply, the endpoint distribution on one side must be the same over the different orientations of the other pairs, before applying Bob's likelihood.

The proof in Appendix A uses these two requirements differently. For 3 through 25 flags it prices both partitions on the same uniform word. One cannot assume two potential replies are both revealed on the physical input. For larger banks it bounds the supply of large coherent supports, then uses a variance estimate. All calculations are finite inequalities on the whole domain. The table checks do not sample quantum states or optimize a finite list of proposed likelihoods.

== The scope of the negative result
The assumption about the order matters. A complete list of product operations on three flags can yield ranks 16 and 15 with probabilities $5/8$ and $3/8$. Its mean log rank beats the threshold since $15^3 dot 2^20 > 3^20$. The #chapter("triple")[explicit list] obeys completeness on all laboratory inputs, including incompatible ones. There is no supplied realization by the two ordered kernels in this paper. Separable operations and LOCC are different resources.

At fixed positive survival even the early ceiling can give a direct rate above three rails because of the rank-ten term. A bound on the leading coefficient cannot exclude that crossing. We make no converse claim for arbitrary coherent first measurements, nonseparating replies, more rounds of interaction or the unrestricted amplitude-damping channel.

The natural next question is whether three possible answers can evade both constraints at once. A third label of negligible probability on every word need not change the comparison. For $3<=n<=25$ let $epsilon$ be the mean likelihood outside any chosen pair of answers, over the uniform word on all $5^n$ inputs. Use unit prices separately on omitted answers in @prices, which costs no box subtraction. The selected pair's uniform saving decreases by at most $epsilon$, since all prices are positive. Thus $Delta>n/1250-epsilon$. A tie needs $epsilon>0.000019 n$.
#pagebreak()
#set heading(numbering: none)
= Appendix A. The all-length bound <appendix>

Write $D=(5/2)^n$, $d=2^n$ and $Delta=ln D-Y$. Use the same announced preparation $p$ for all first answers. The finite arithmetic in this appendix is implemented in #raw("checks/one_bit.py"). The quantities used to propose a price have no bearing on its validity once the inequalities are checked.

== A.1 The hypothetical cuts
For each $s$, draw Alice's reply using the kernel for that answer but *before* applying Bob's likelihood to the probabilities. It has law $mu_s (r)=sum_a p(a) q_s (r thin bar.v thin a)$ of total mass one, even for a never-used answer. Draw the fair orientations. At fixed $s,r$ of positive hypothetical mass, each side word has probability $1/d$. The box of names on these sides has some size $V$. Let $h_x$ be the conditional law of the survivor word there. Put
$ t=sum_x h_x b_s (x), quad u_x=frac(h_x b_s (x),t), quad K(u)=(sum_x sqrt(u_x))^2 . $
The actual mass is $frac(mu_s (r)t,d)$. Skip zero masses. Since the loss fixes the side word once the reply is given, $Y<=bb(E) H(u)$ under these actual weights. Cauchy gives $t K(u)<=sum_(x " in box") b_s (x)$. The boxes partition all words at each reply. Averaging at each $s$ and summing the likelihoods gives $bb(E) K(u)<=D$.

== A.2 When box sizes suffice
For $lambda>=0$,
$ H(u)-lambda K(u)<= max_(1<=k<=V, k " integer") (ln k-lambda k). $ <envelope>
To see this, vary just two masses of total $a>0$. Write $z=frac(2sqrt(u_i u_j),a)$, $v=sqrt(1-z^2)$. The changing part of the entropy has second derivative $frac(a("atanh"(v)-v),v^3)>0$ in $z$ on the interior. With $L$ the other square roots summed, $K=(L+sqrt(a(1+z)))^2$ is concave. No maximizing pair can consist of unequal positive entries. Take the uniform law on its support.

At lengths 1 and 2 choose $k=floor(D)$ and $lambda=ln(1+1/k)$, then drop the volume cap. Interpolating consecutive logarithms at $D$ gives upper bounds $B$ and $(3ln 6+ln 7)/4$ per bank, sufficient for @bound. At three flags that interpolation allows the complete separable list.

For long banks put $M=sum_a p(a)sum_s max_(x in N(a)) b_s (x)$, with $N(a)$ the orientations of $a$. This is at most two for a bit. We allow $M<=2.006$ from length 26. Set $L=431/500$, $T=509/500$, $z=min(V/D,1/L)$ and $f(V)=[T+ln z-L z]_+$, using the positive part. With $lambda=L/D$ in @envelope and positive real $k$ in place of integers,
$ Y<=L+ln D-T+bb(E) f(V). $ <quota>
#pagebreak()
#set heading(numbering: none)
= Appendix A. Counting large boxes

In the nonnegative last term of @quota replace the likelihood at each pair word by its maximum over orientations, then average over the fair orientations. For $j$ singleton cuts the number of size-three and size-four survivor sides is a pair of independent binomial counts. Thus
$ Delta >= T-L-M max_(0<=j<=n)
 frac(1,d) sum_(i=0)^(n-j) sum_(k=0)^j binom(n-j,i) binom(j,k)
 f(2^(n-j-i+2k)3^i). $
For $26<=n<=109$ the verifier checks every $j$ at the same constants. The minimum lower bound per flag exceeds $0.00080078$. If $V/D<1/2$ the reward vanishes. Otherwise round it up to a multiple of $10^(-12)$ using the odd log series described in A.5.

*Unbounded length.* Given $a$, let $p_s (a)$ be the mean likelihood over its orientations. In a comparison draw $s$ with these probabilities independently of orientation given $a$, using the original reply kernel. Both laws agree on $a,s,r$. The actual likelihood ratio $frac(b_s (X),p_s (A))$ has mean squared deviation from one
$ chi=sum_a p(a)sum_(s\:p_s (a)>0)frac("Var"_(X thin bar.v thin a) b_s (X),p_s (a))<= M-1, $
by bounding one of the two factors in the second moment by its maximum. At fixed $a,s,r$ the log volume in the comparison has mean $n B-j alpha$ and variance $n alpha^2+j(beta^2-alpha^2)$ for $alpha=frac(ln(3/2),2)$, $beta=ln 2$. Center conditionally and apply Cauchy with $J=bb(E) j$ to obtain
$ Y<=bb(E)_"actual" ln V <= n B-alpha J+sqrt(chi[n alpha^2+(beta^2-alpha^2)J]). $
Set $g=ln(5/2)-1/1250-B$. Reaching the ceiling in @bound would require $chi>= n(g/alpha)^2$, since $2alpha^3>(beta^2-alpha^2)g$. This exceeds 1.006 for $n>=110$.

== A.3 Two replies at lengths 3 through 25
Draw the two hypothetical replies independently from $mu_0$ and $mu_1$. Assign the pair the cost
$ 1+frac(1,d) sum_(s,"side words") t(ln D-1-H(u)). $ <cost>
Its mean is at most $Delta$. The actual cell masses sum to one *globally*. No such normalization is needed at a particular pair of replies. The unused reply is never generated on the actual input.

Price each word $x$ by $w(x)>0$, shared by the two replies but chosen afresh for each pair of replies. In a box, divide words into groups $B_j$ of constant price $w_j$. Write $a_j=abs(B_j)/D$, $p_j=sum_(x in B_j) h_x$. To lower bound @cost we need one scalar function,
$ F(p,a,w)=cases(p/w & quad p<=w a, a exp(1-frac(w a,p)) & quad p>w a). $ <function>
#pagebreak()
#set heading(numbering: none)
= Appendix A. Pricing both answers together

Add $sum_x frac(w(x)b_s (x),D)$ to the summand in @cost for the box. Omitting nonnegative additions where $h_x=0$, this is at least
$ t sum_(x\:u_x>0) u_x ln frac(u_x,v_x), quad v_x=D^(-1) exp(1-frac(w(x),D h_x)) $
with $v_x=0$ at zero $h_x$. The expression is at least $-[ln sum_x v_x]_+$ by log-sum and $t<=1$. A null cell also satisfies this lower bound. At $a=1/D$, @function dominates $v_x$ by $exp(1-y)<=1/y$. The function is concave in $p$, with matching first derivatives at the join and second derivative of sign $w a-2p$ above it. Jensen and homogeneity in $p,a$ give a grouped bound. The additions over both replies average to the uniform mean of $w$, since $b_0+b_1=1$ on every word. Thus @cost is at least
$ 1-bb(E)_"uniform" w - frac(1,d) sum_(s,"side words")
   [ln sum_j F(p_j,a_j,w_j)]_+ . $ <prices>

== A.4 Price by volume, then by actual intersections
Give each box a level $0<=t_B<1$. For a word in boxes $B_0,B_1$ set $w=1-min(t_(B_0),t_(B_1))$. To bound the subtraction in that box replace $w$ by its lower bound $1-t_B$ throughout. Write $lambda=V/D$. At $lambda<1$ there is no subtraction for
$ t_B <= min(1,1-frac(1+ln lambda,lambda)), $
since $F(1,lambda,1-t_B)<=1$. At $lambda>=1$ pay at most $-ln(1-t_B)$.

Use $G=65 thin 536$ layers. At each layer $j$ from 1 to $G-1$ mark either sort of box, using a small box only through its free level times $G$. Take $t_B$ to be its number of marks divided by $G$. The minimum of the two levels is at least the fraction of simultaneous marks. For a large box, integrate $1/(1-t)$ from zero to its level. Right endpoints give an upper bound, and choosing the first consecutive layers minimizes that upper sum. Thus if $m$ words are marked on both sides and $c'$ large boxes are marked in total, the layer earns at least
$ frac(m,5^n G) - frac(c',2^n (G-j)). $
No nesting of the choices is required. A layer may be skipped.

For each pair of singleton counts first mark every eligible small box and each large one through $floor(G(1-1/lambda))$. Use the sum of marked volumes less $5^n$ for a lower bound on the intersection. For unresolved pairs count intersections exactly. At one site the two smaller sides have sizes $a,b in \{1,2\}$ and intersection $h$. These nine types determine the four joint counts $5-a-b+h, a-h,b-h,h$.
#pagebreak()
#set heading(numbering: none)
= Appendix A. The remaining patterns

Interchange the two answers globally and permute positions. For singleton counts $i<=j$ enumerate every shared singleton count from $max(0,i+j-n)$ to $i$, and every multiset of possible intersections within each pair of side sizes. Multiply the four local counts across positions. For each interval of constant free selection, try each pair of upper tails of large box sizes, including empty tails. Retain only a nonnegative initial segment of layers for each trial. Twelve patterns use further selections on sixteen subintervals. The integers in #raw("EXTRA") select classes of large boxes by counts of small sides within each identical site type. Each selection is checked from the counts. No optimality of a choice is needed.

*Four flags.* Two patterns have disjoint small pairs at the first three sites, with intersection one or two at the last site. Price words by the two small-side counts on the first three sites and the two side indicators at the fourth. With counts $x,y$ the multiplicity is $binom(3,x) binom(3-x,y) 2^(x+y)$ times the last site's incidence count. For a single first-reply box divide by $binom(3,x)$. Symmetry handles the other reply. Use the positive prices #raw("SCORES") and upper tangents to @function at #raw("POINTS"). Sum intercepts and add the largest slope, since the pre-report group masses sum to one. Replacing $ln v$ by $v-1$ suffices.

*One shared name.* The remaining 35 patterns at lengths 3, 4 and 5 have just one exceptional site. One reply isolates a name. The other isolates a different name, or puts the isolated name on its three-side. All other cuts are balanced. Price each isolated name by $w=7/8$ and all others by one. Each saves $(1-w)/5$ in the uniform mean and affects a disjoint set of boxes. With $b=3$ or $4$ the size of its side in the other reply, put $a_i=frac(2^(n-1-i) 3^i,D)$. The subtraction per name in @prices is at most
$ frac(1,d) sum_(i=0)^(n-1) binom(n-1,i) ( [F(1,a_i,w)-1]_+
 + [F(p,a_i,w)+F(1-p,(b-1)a_i,1)-1]_+ ). $
Here $p$ is the probability of that endpoint under the hypothetical law given the second reply. It is the *same* across all orientations of the other pairs. The second bracket before truncation is concave in $p$ and increasing in $i$. For each possible active tail bound the sum by its tangent at #raw("ANCHORS") and check both endpoints of the affine function. The deficit exceeds $0.00086$ per flag on these cases.

== A.5 Exact arithmetic
Round each layer reciprocal up on a $10^(-18)$ grid. For $1<=x<=3$ use twice the odd series in $(x-1)/(x+1)$ through power 59 with individual powers divided by their index rounded down on a $10^(-24)$ grid. Rounding and the geometric tail cost less than $10^(-16)$. Both tangent coefficients are nonnegative multiples of $exp(z)$ for $0<=z<=1$. Use degree 14 plus $3/15!$, or degree 12 plus twice the next term. All paired costs exceed $n/1250$. This completes the proof.
#pagebreak()
#set heading(numbering: none)
= Evidence, context and limits

== Reproducing the calculation
Take the #link(home)[project repository] at the revision containing this PDF. Use the matching source and checks. With standard-library Python 3.10 or later, assertions enabled, run from the repository root

#block(inset: 9pt, fill: rgb("#eef4f3"), width: 100%)[#raw("python3 -BS checks/replay.py --paper")]

The command verifies nine program hashes and runs the scripts below offline. Bare program names are relative to #raw("checks/"). Chapter paths start at the repository root. The new results of Section 12 have separate proof chapters in the same revision. The run prints the score groups of Section 8. The PDF is typeset separately.

#set text(size: 10.4pt)
#table(columns: (1fr,2.15fr), align: (left,left),
 table.header([*Claim*], [*Proof and computational check*]),
 [Theorem 1, Sections 3–6], [#raw("density.py") checks the endpoint prices and tails. #raw("line_price.py") checks the 1,024 assignments at each of the two junction prices.],
 [Theorem 2, Sections 7–11], [#raw("threshold.py") checks the signs, coefficients, tails and finite target. The group table is diagnostic. Look for the lower bound 10818141 in units of $10^(-20)$ nats.],
 [Other bits, Section 12], [#raw("sign_words.py") and #raw("quartic.py") accompany #raw("damping/sign-words.md") and #raw("damping/quartic.md"). The latter also uses #raw("damping/quartic-check.md").],
 [Noisy reference and fixed tables], [#raw("bank_steps.py") certifies a slightly weaker bound. #raw("bank_cycle.py") retains the binary divergence needed for the displayed increment. #raw("fixed_maps.py") tests repetition.],
 [Theorem 3, Appendix A], [#raw("one_bit.py") checks slopes, all finite prices and the inequalities used on the unbounded tail. The full mapping of the integers is in #raw("damping/mask-prices.md").])
#set text(size: 11.25pt)
== Where this fits
The channel and triple-rail benchmark follow #refnum(2). Pirandola's revised treatment gives an identical-probe reduction for damping and exact rates with stronger assistance #refnum(9). We address a specific ordered LOCC experiment. The distinction between a complete product list and an LOCC protocol matters here #refnum(10).

Czechlewski and coauthors use weight projections, bisection and hashing #refnum(11). Li and coauthors give a two-qutrit example where projecting onto two labels keeps a Bell component, and prove a separation from local stabilizer operations with classical communication #refnum(12). Both works illustrate how a measurement can preserve coherence inside a reported outcome. Our converse concerns a complete linear *answer* with arbitrary later processing in the specified order. It does not bound all stabilizer distillation #refnum(13). For entropy of sums on cyclic groups see #refnum(14) #refnum(15).

#caption[*Contributions and status.* Chris Hadad directed the research and commissioned this account. Codex developed the arguments, protocols, computations and writing. Separate AI contexts reconstructed and challenged key claims. They can share assumptions and errors. No outside validation, proof-assistant verification, physical test or priority claim is implied. See the project’s #link(edition+"AI-ASSISTANCE.md")[earlier contribution record] and the matching edition’s updated account.]
#pagebreak()
#set heading(numbering: none)
= References
#set text(size: 10.8pt)
#set par(leading: .55em, spacing: 0pt, justify: false)
#let cite(i, by, title, url, detail) = {
  entry(i, [#by. #link(url, emph(title)). #detail])
}
#cite(1, "C. H. Bennett, H. J. Bernstein, S. Popescu and B. Schumacher", "Concentrating Partial Entanglement by Local Operations", "https://arxiv.org/abs/quant-ph/9511030", "arXiv:quant-ph/9511030 (1995).") <bib-1>
#v(5pt)
#cite(2, "D. Abdelhadi, T. Jochym-O’Connor, V. Siddhu and J. Smolin", "Adaptive channel reshaping for improved entanglement distillation", "https://arxiv.org/abs/2410.22295v2", "Phys. Rev. Research 8, 013018 (2026), Sections II.B–D. Preprint version 2, Sections 2.2–2.4.") <bib-2>
#v(5pt)
#cite(3, "J. Edmonds", "Minimum Partition of a Matroid Into Independent Subsets", "https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p67_A1b.pdf", "J. Res. Natl. Bur. Stand. 69B, 67–72 (1965), Theorem 1.") <bib-3>
#v(5pt)
#cite(4, "K. Devriendt and R. Mulas", "Uniform density in matroids, matrices and graphs", "https://arxiv.org/abs/2306.15267v3", "arXiv:2306.15267v3, Theorem 1.1 (2026).") <bib-4>
#v(5pt)
#cite(5, "W. Hoeffding", "Probability Inequalities for Sums of Bounded Random Variables", "https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf#page=5", "J. Amer. Statist. Assoc. 58, 13–30 (1963), Theorem 2.") <bib-5>
#v(5pt)
#cite(6, "M. A. Nielsen", "Conditions for a class of entanglement transformations", "https://arxiv.org/abs/quant-ph/9811053v2", "arXiv:quant-ph/9811053v2, Theorem 1 (1999).") <bib-6>
#v(5pt)
#cite(7, "C. T. Li and A. El Gamal", "Strong Functional Representation Lemma and Applications to Coding Theorems", "https://arxiv.org/pdf/1701.02827v4#page=2", "arXiv:1701.02827v4, Theorem 1 and equation (2) (2018).") <bib-7>
#v(5pt)
#cite(8, "C. T. Li", "The Optimal Constant for One-Shot Channel Simulation and Strong Functional Representation Lemma", "https://arxiv.org/pdf/2611.13397v1#page=7", "arXiv:2611.13397v1, Theorem 8 (2026).") <bib-8>
#v(5pt)
#cite(9, "S. Pirandola", "Improved two-way capacity upper bounds for amplitude-damping channels", "https://arxiv.org/html/2611.29650v2#S6", "arXiv:2611.29650v2, Section VI and Appendix I (2026).") <bib-9>
#v(5pt)
#cite(10, "E. Chitambar, D. Leung, L. Mančinska, M. Ozols and A. Winter", "Everything You Always Wanted to Know About LOCC (But Were Afraid to Ask)", "https://arxiv.org/abs/1210.4583v2", "arXiv:1210.4583v2 (2014).") <bib-10>
#v(5pt)
#cite(11, "M. Czechlewski, A. Grudka, S. Ishizaka and A. Wójcik", "Entanglement purification protocol for a mixture of a pure entangled state and a pure product state", "https://arxiv.org/abs/0811.4046v2", "Phys. Rev. A 80, 014303 (2009).") <bib-11>
#v(5pt)
#cite(12, "J. Li, W. Xie, J. Wu, H. Chen and X.-Y. Li", "Entanglement theory without magic", "https://arxiv.org/pdf/2608.18440v3#page=2", "arXiv:2608.18440v3, Theorem 1, equations (3)–(8) (2026).") <bib-12>
#v(5pt)
#cite(13, "R. Matsumoto", "Conversion of a general quantum stabilizer code to an entanglement distillation protocol", "https://arxiv.org/abs/quant-ph/0209091v4", "arXiv:quant-ph/0209091v4 (2003).") <bib-13>
#v(5pt)
#cite(14, "E. Abbe, J. Li and M. Madiman", "Entropies of weighted sums in cyclic groups and an application to polar codes", "https://arxiv.org/abs/1512.00135v4", "arXiv:1512.00135v4 (2016).") <bib-14>
#v(5pt)
#cite(15, "M. Madiman, L. Wang and J. O. Woo", "Entropy Inequalities for Sums in Prime Cyclic Groups", "https://arxiv.org/abs/1710.00812v4", "arXiv:1710.00812v4 (2020).") <bib-15>
#v(5pt)
#v(1fr)
#caption[*Project record.* #link(home)[Two-way quantum communication] · Version 1.0 · 16 December 2026. The matching source, numerical evidence and revision record accompany this manuscript. The program links on earlier pages point to the original public proofs and checks. Use the matching edition for the new companion results.]
