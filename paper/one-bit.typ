// One-file mathematical preprint. Build instructions accompany the public source.
// No project imports, network, system fonts or external bibliography are needed.
#let title-text = "One nonlinear bit versus complete linear reports in entanglement distillation"
#let writer = "Chris Hadad"
#let project = "https://github.com/chris-hadad/two-way-quantum-communication"
#let version = "ece89a9e13a7723e894751e055435576eceefa2d"
#let published = project + "/blob/" + version + "/"
#let repo-file(p, body) = link(published + p, body)
#let file(p) = repo-file("checks/" + p + ".py", raw(p + ".py"))
#let ket(a) = $bar.v #a #sym.chevron.r$
#let bra(a) = $#sym.chevron.l #a bar.v$
#let er(loc) = context link(loc, numbering("(1)", ..counter(math.equation).at(loc)))
#let sec(loc) = context link(loc, numbering("1.1", ..counter(heading).at(loc)))
#let c(..ids) = box([\[#(ids.pos().map(i => link(label("r" + str(i)),str(i))).join([, ]))\]])
#let blue = rgb("#16376a")
#let th(no, name, statement) = block(above: 8pt, below: 8pt, breakable: false)[
  *Theorem #no* (#name). #statement
]
#let result(name, body) = block(above: 7pt, below: 7pt, breakable: false)[*#name.* #body]
#let endproof = [#h(1fr) $square.stroked$]
#set document(title: title-text, author: writer, date: none, keywords: (
  "entanglement distillation", "amplitude damping", "quantum information", "syndromes", "feedback"))
#set page(paper: "us-letter", margin: (x: 1.02in, top: 0.92in, bottom: 1.01in),
   numbering: "1", number-align: center, footer-descent: 0.4in)
#set text(font: "New Computer Modern", lang: "en", size: 11pt, fill: black, hyphenate: true)
#set par(justify: true, leading: .59em, spacing: .59em, first-line-indent: 1.36em)
#set heading(numbering: "1.1", supplement: [Section])
#show heading.where(level: 1): set text(size: 14.2pt, weight: "bold")
#show heading.where(level: 1): set block(above: 14pt, below: 8pt)
#show heading.where(level: 2): set text(size: 12pt, weight: "bold")
#show heading.where(level: 2): set block(above: 11pt, below: 6pt)
#show heading.where(level: 3): set text(size: 11pt, weight: "bold")
#show heading.where(level: 3): set block(above: 9pt, below: 5pt)
#show link: set text(fill: blue)
#show raw: set text(font: "DejaVu Sans Mono", size: .84em)
#set math.equation(numbering: "(1)")
#show math.equation: set text(font: "New Computer Modern Math")
#show math.equation.where(block: true): set block(above: .82em, below: .82em)
#set footnote(numbering: "*")
#show footnote.entry: set text(size: 9pt)
#show footnote.entry: set par(leading: .48em)
#set table(stroke: none, inset: (x: 5pt, y: 3.4pt))
#show figure.caption: set text(size: 10pt)
#show figure.caption: set par(justify: true, first-line-indent: 0pt, leading: .52em)
#set figure(gap: 5pt)
#show figure.where(kind: table): set block(above: 12pt, below: 12pt)
#let rule = table.hline(stroke: .6pt)
#let mid = table.hline(stroke: .36pt)

#v(5pt)
#align(center)[
  #set par(leading: .45em, justify: false)
  #text(size: 18.5pt, weight: "medium")[One nonlinear bit versus complete linear reports \
    in entanglement distillation]
  #v(7pt)
  #text(size: 13pt)[#writer#footnote[Generative AI was used extensively. OpenAI Codex developed the mathematical arguments and protocols, wrote the verification code and drafted this paper under the author's direction. Separate AI sessions carried out the internal checks. No independent human verification is claimed. See #link(<disclosure>)[Author contributions and AI use disclosure] for the division of work and its limits.]]
  #v(4pt)
  #text(size: 10.5pt)[16 December 2026 #h(.75em) (revised preprint, version 1.1)]
]
#v(4pt)
#block(inset: (x: 1.8em), width: 100%)[
  #set text(size: 10.1pt)
  #set par(leading: .52em, justify: true)
  #align(center)[*Abstract*]
  We study entanglement distillation from five-site blocks in which one of two excitations survives amplitude damping. The sender holds a coherent label of the initial pair. The receiver makes one diagonal measurement of the survivor word, then the sender announces a cut separating each pair. Both measurements preserve coherence within each outcome. If the sender fixes the cuts first, the optimum on $n$ blocks is $n B$ nats, where $B=frac(1,2)ln 6$. For any joint law of the pairs, a complete linear syndrome of rank $r$ over $bb(F)_5$ leaves at most $n B-0.18r$ nats. A deterministic nonlinear bit yields more than $n B+1.08 dot 10^(-13)$ nats for $n=93 thin 600 thin 000 thin 000$. We certify the gain by finite inequalities with directed rounding. For every length, even stochastic binary reports leave less than $ln(5/2)-1/1250$ nats per block. This excludes an improvement over the leading high-loss coefficient of triple-rail encoding in both channel constructions studied here.
]

= Introduction <intro>

A classical message can help the other laboratory choose a measurement. Producing that message can also destroy the entanglement one hopes to keep. In particular, measuring a complete label and then announcing one bit of it can leave less entanglement than measuring that bit directly. We ask whether this distinction persists after optimizing the input and the response to the message.

Consider three equally weighted Schmidt terms with survivor labels $0,1,2$. Testing only whether the label is $2$ preserves a two-dimensional maximally entangled state with probability two thirds, for a mean of $frac(2,3) ln 2$ nats. Reading the entire label leaves a product state in every branch. Erasing part of that record afterward cannot restore the coherence. Such a row occurs in our experiment for the uniform distribution on the pairs $\{0,4\},\{1,4\},\{2,4\}$ and loss $4$. This example compares two measurements on one row. The question about the optimal rate requires accounting for every loss and both answers.

Our setting comes from the weight-two encoding of Abdelhadi, Jochym-O'Connor, Siddhu and Smolin~#c(1). The count of surviving excitations is measured first. From each block with one survivor, the sender, Alice, retains a coherent label of the occupied pair. The receiver, Bob, holds one endpoint, and an inaccessible environment holds the other. Bob reports a function, possibly stochastic, of the full word of survivors. Alice then specifies a bipartition at each position, separating the endpoints of her pair. The same reply rule has to apply to both orientations of a pair when the report is fixed.

== Main results

Let $B=frac(1,2) ln 6$. Alice can attain $B$ nats per saved block by using a fixed cut of sizes two and three and preparing uniform crossing pairs. This is also the optimum over all joint preparations if she chooses the cuts before Bob reports. We compare three classes of measurements against this #emph[global] optimum. In each class Alice may wait for Bob's report and may use a joint stochastic reply.

+ *Complete linear reports.* For any fixed numbering of the five sites at each position, announcing all the outputs of a linear map over $bb(F)_5$ costs at least $0.18$ nats per unit of rank relative to the early optimum (Theorem 1). A syndrome can reduce the set of compatible survivors and also tell Alice which endpoint is more likely to survive. We bound both effects on the same columns of the map.
+ *A deterministic bit.* One nonlinear two-outcome projection beats the early optimum (Theorem 2). The input correlates the pairs within each of thirteen groups. Bob tests a single condition on the group sums, without observing the sums individually. The proof includes the complementary outcome, whose probability exceeds $1-1.014 dot 10^(-12)$. The certified gain is a lower bound for the entire collection of blocks. The scale makes this an existence result.
+ *All binary reports.* For every length and every joint pair law the yield per block is strictly below $ln(5/2)-1/1250$ nats (Theorem 3). Even a noisy measurement with two outcomes therefore falls short of the high-loss target defined in Section~#sec(<rates>). The proof relies on the two likelihoods adding to one on the same survivor words, including words outside the support of the chosen input.

The first two results separate an actual syndrome measurement from a coherent computation of a function of that syndrome. Indeed, the identity map is linear and any binary decision is a function of its output. The comparison concerns which result is measured. It imposes no restriction on the intermediate arithmetic of a reversible implementation.

== Relation to earlier work

Abdelhadi et al.~#c(1) study channel reshaping by encoding into sectors of fixed excitation number. Their three-site, weight-one protocol gives the benchmark used here. Pirandola~#c(2) reduces the ordinary two-way capacity of the amplitude-damping channel to a distillation problem for identically prepared two-qubit probes. He obtains the capacity under separable operations and under operations that completely preserve positivity of the partial transpose. Our bounds concern a particular order of local operations and classical communication (LOCC) after a count measurement. We do not determine the unrestricted two-way capacity.

Weight projections and conditional processing already occur in the purification protocol of Czechlewski et al.~#c(3). Li et al.~#c(4) give a two-qutrit example in which projection onto two labels preserves a Bell component. They separate LOCC from local stabilizer operations with classical communication. Theorem 1 below restricts a single report in a different experiment. It permits joint stochastic cuts and unrestricted terminal LOCC. In particular it gives no converse for all stabilizer distillation protocols~#c(5).

The distinction between separable operations and LOCC~#c(6) is relevant even for three saved blocks. We use that example to test the hypotheses of Theorem 3. All three results use the same physical model. The longer arithmetic verifications for Theorems 2 and 3 are in Appendices A and B, with the numerical witnesses in Appendix C. The #link(<availability>)[reproducibility statement] identifies the executable calculations.

= Ordered distillation after a count measurement <model>

== State and instruments

Write $v$ for the survival probability of an excitation. A qubit amplitude-damping channel has Kraus operators
$ K_0="diag"(1,sqrt(v)), quad K_1=sqrt(1-v) ket(0) bra(1). $ <channel>
Alice sends five qubits through independent copies of this channel. She prepares the equal superposition of the ten weight-two occupations, retaining an orthogonal label of each occupied pair. Bob measures the total excitation number. The probabilities of counts zero, one and two are $(1-v)^2$, $2v(1-v)$ and $v^2$. Conditional on count one, the joint purification is
$ ket(psi)=frac(1,sqrt(20)) sum_(x != e) ket(\{x#sym.comma e\})_A ket(x)_B ket(e)_E . $ <state>
Here $x,e in \{0,1,2,3,4\}$ are the surviving and lost sites, respectively. The environment is inaccessible. We allow ideal local instruments, free two-way classical communication and no initially shared entanglement.

A #emph[flag] denotes one saved copy of Eq.~#er(<state>), including the two laboratories' quantum registers. Collect $n$ such flags in public order. Write $A=(A_1,dots,A_n)$ for the word of occupied pairs, $X$ for the survivor word and $E$ for the opposite word. These letters also label basis states. Treating squared amplitudes as probabilities below does not entail measuring the basis labels.

*Preparation.* We allow any joint law $p$ on the pair words. This freedom can be implemented without postselection. For a tuple $g$ of $n$ permutations of the five sites, Alice uses a diagonal Kraus operator with entry
$ sqrt(frac(10^n p(g^(-1) a),120^n)) $ <prep>
at $a$ and announces $g$. Twelve permutations take a given pair to a specified pair. Thus the squared entries sum to one for every $a$, and each $g$ occurs with probability $120^(-n)$. Relabel both laboratories by $g^(-1)$ and change the summation index on $E$. Given $A=a$, each of the $2^n$ orientations of the pairs is now equally likely. The resulting law covers correlated preparations and zeros in $p$.

*Measurements.* Bob first announces $S=s$ with one diagonal operator of entry $sqrt(b_s (x))$ on $x$. Alice replies with $R=r$ by a diagonal operator of entry $sqrt(q_s (r thin bar.v thin a))$ on $a$. The reply specifies one bipartition, called a cut, at each position. Its two sides must separate the occupied endpoints. They may have sizes one and four or two and three. A reply may include additional public labels. Both alphabets are finite and both kernels may act jointly across all positions. They obey
$ sum_s b_s (x)=1, quad sum_r q_s (r thin bar.v thin a)=1 $
for every $x$ and every $a,s$, respectively, even on unused inputs. Each outcome uses a single nonnegative square root. Known local phases may be undone. Any work registers used to compute a coarse decision are uncomputed coherently, so that they keep no record of a finer result.

At fixed public preparation, the joint probabilities on the compatible histories are
$ P(a,x,e,s,r)=p(a)2^(-n)b_s (x)q_s (r thin bar.v thin a), quad a_i=\{x_i,e_i\}, quad x_i!=e_i . $ <weights>
The separate normalizations give completeness even on incompatible pairs of laboratory labels. In particular, the reply rule cannot depend on the orientation after fixing $a,s$. A branch rejected with zero credit can be completed by a legal separating reply for purposes of an upper bound.

== Distillable entanglement of the flagged output

All logarithms are natural unless a base is indicated. Write $H$ for Shannon entropy in nats, $h$ for binary entropy and $D$ for relative entropy. The yield $Y$ of a fixed protocol is the asymptotic distillable entanglement per collection of $n$ flags, on independent repetitions with the public records available to both parties. In ebits this is $frac(Y, ln 2)$.

#result[Proposition 1][The yield left by the two measurements is exactly
$ Y=H(X thin bar.v thin E,S,R). $ <entropy>
Collective processing of the repetitions is allowed.]

_Proof._ At fixed $e,s,r$, every survivor belongs to the side of its cut opposite to $e_i$. Bob can project onto and announce this word of sides without disturbing the pure component indexed by $e$. Alice can now extract the opposite endpoints of her pairs and read only this word, which equals $e$. No access to the environment is needed. In this row, different $x$ give different basis labels at each end. Its Schmidt probabilities are the normalized weights in Eq.~#er(<weights>). Sorting the rows by their classical labels and applying pure-state concentration~#c(7) attains their mean entropy.

For the converse, give both laboratories a classical copy of the loss word. This extension can only increase the available yield. For each row, dephase the pure state in its Schmidt basis, retaining the row probabilities. The resulting comparison state is separable. The relative entropy from the true extended state to this state equals the mean row entropy $Y$, hence equals $k Y$ for the two product states on $k$ repetitions.

On terminal branch $j$, let $p_j$ be the true probability, $d_j$ the target Schmidt rank and $f_j$ the expectation of the maximally entangled target projector. The projector's expectation on a separable state is at most $1/d_j$ by Cauchy–Schwarz on product vectors. Apply data processing~#c(8) to the terminal operation, the branch label and the binary target test. The divergence between branch laws is nonnegative, and the binary divergence on each branch is at least $f_j ln d_j-h(f_j)$. Thus
$ sum_j p_j (f_j ln d_j-h(f_j)) <= k Y . $ <fidelity>
A failure may be assigned a rank-one target, or a fixed fallback state when the target is fixed. This gives the upper bound for fixed output size with vanishing error. For variable ranks it suffices that $sum_j p_j (1-f_j) ln d_j=o(k)$ for fixed $n$. This follows from vanishing mean infidelity and a uniform $O(k)$ bound on the log ranks. #endproof

The asymptotic upper bound also follows by applying Theorem 3.7 of Leditzky, Datta and Smith~#c(9) to the decomposition into pure rows, since every bipartite pure state is maximally correlated in its Schmidt bases. The direct argument gives the finite-overlap estimate in Eq.~#er(<fidelity>). Attainment here uses the separating cuts to recover the loss row locally.

== Early choice and the two rate comparisons <rates>

Suppose Alice chooses the cuts independently of the report given the pairs. Dropping $S$ in Eq.~#er(<entropy>) can only increase the entropy. Given the cuts and the loss, the survivor word lies in the Cartesian product of the opposite sides. We call such a product a #emph[box]. Before the report the orientations of each pair remain equiprobable given the pairs and the early cuts. At a cut of sizes $m,5-m$, the mean log side size is at most
$ frac(1,2) ln(m(5-m)) <= B, quad B=frac(1,2) ln 6 . $ <early>
The sum bounds the entropy by $n B$. A fixed cut of sizes two and three at each position with independent uniform crossing pairs gives uniform loss rows on their boxes and attains $n B$ when Bob stays silent. This benchmark includes optimization over $p$. On a particular input, for example a single known pair word, even silence can leave zero entanglement.

Let $y=frac(Y,n ln 2)$ denote ebits per saved flag. In the direct construction, count zero earns nothing and count two leaves a maximally entangled state of rank ten. The rate per channel use is
$ R_5 (v)=frac(2v(1-v)y+v^2 log_2 10,5). $ <direct>

A second conversion starts with three excitations on eight sites, again with uniform coherent labels. We credit only the count-one branch of probability $3v(1-v)^2$. There Alice designates a triple of sites containing exactly one of the three occupied sites. Use one positive diagonal filter for each designation, with squared entry $1/30$ on a compatible occupation and zero otherwise. There are $3 binom(5,2)=30$ choices at every input. Within this branch the designated site and the complementary pair of occupied sites have uniform product amplitudes. Bob projects onto the designated triple or its complement. In the former case the other pair factors out, leaving a perfect qutrit, and in the latter the designated lost label factors out, leaving Eq.~#er(<state>). These cases have probabilities $1/3$ and $2/3$, respectively. The rate credited is
$ R_8 (v)=frac(3v(1-v)^2,8) (frac(log_2 3,3) + frac(2y,3)). $ <split>

At fixed $0<v<1$ the laws of large numbers justify pooling the flagged outcomes. Take the asymptotic repetition limit before taking $v$ to zero. Triple-rail encoding transmits a qutrit on count one with rate $v frac(log_2 3,3)$~#c(1). The slopes of Eqs.~#er(<direct>) and~#er(<split>) are $frac(2y,5)$ and $frac(log_2 3,8)+frac(y,4)$. Each beats the triple-rail slope precisely when
$ y>frac(5 log_2 3,6)=1.32080208 dots , quad "equivalently" quad Y/n > c:=frac(5 ln 3,6). $ <slopes>
This is a statement about the leading coefficient. At fixed positive survival the rank-ten term in Eq.~#er(<direct>) can already reverse the comparison for an early strategy.

= Complete linear reports <linear>

Identify the five sites at each position with $bb(F)_5$ by an arbitrary fixed bijection. The bijections may differ across positions. In this section $S=T=M X$ is the entire syndrome of a matrix $M$ over $bb(F)_5$. Adding a known constant vector to this output does not affect the argument.

#th(1, [Linear reports])[
For every $n>=1$, every joint law $p$ of the occupied pairs, every such $M$ and every separating reply as in Section~#sec(<model>),
$ H(X thin bar.v thin E,T,R) <= n B - 0.18 thin "rank"(M) . $ <rank>
The loss is measured in nats relative to the optimum in Eq.~#er(<early>).
]

Theorem 1 also bounds protocols that physically measure the complete syndrome and send only part of it. Giving the full classical result to both laboratories can only increase their options. If the syndrome is instead computed coherently, used to evaluate a function and uncomputed before that function is measured, the theorem need not apply.

_Proof._ Imposing the syndrome can reduce the number of possible survivors in a box. At the same time the syndrome can bias each orientation and let Alice put the more probable endpoint on the larger side. We control these effects in the same decomposition of $M$. Section~#sec(<interpolate>) combines the bounds. The borderline density requires a separate calculation on a cycle of length five.

== Density decomposition and disjoint bases <layers>

Set aside the zero columns. Conditional on $A$, the orientation at each such column remains fair even given $T$ and $R$. Its expected log side size is at most $B$. In the entropy chain we bound these positions separately by the sum of their individual expected log side sizes. If all columns are zero the result follows.

Starting with the zero subspace, choose from the remaining columns a set maximizing cardinality divided by rank modulo the current subspace, breaking ties by larger cardinality. Enlarge the subspace by the span of the chosen set and repeat. All remaining columns have nonzero image in the new quotient, since adding a column in that span would have increased the ratio. Call the successive sets $I_j$, with cardinalities $N_j$, rank increments $r_j$ and densities $d_j=N_j/r_j$. The ranks add to $"rank"(M)$. A rise in density would make the union of two successive sets better than the first, so the densities are nonincreasing. In the quotient for layer $j$,
$ |U| <= d_j thin "rank"(U) quad (U subset.eq I_j). $ <uniform>

Use output coordinates adapted to the nested spans. Apply invertible row operations, then discard the identically zero rows. Write $T_j$ for the $r_j$ coordinates added at layer $j$ and $W_j$ for the survivor labels in strictly later layers. Let $W_0$ contain all nonzero-column labels. Thus $T_j$ depends on the current layer and a shift fixed by $W_j$, and all later outputs are fixed by $W_j$.

*Basis selection.* Fix one layer of rank $r$, size $N$ and density $d$. For any integer $1<= k<=d$ there is a distribution on unions of $k$ pairwise disjoint bases under which each column is included with probability $k/d$. We give the argument using the matroid partition theorem~#c(10). For $k=1$ this is the uniform density characterization of Devriendt and Mulas~#c(11).

For a vector $z in [0,1]^N$, write $z(U)=sum_(i in U)z_i$. Impose $z(I_j)=k r$ and $z(U)<=k thin "rank"(U)$ for all $U$. The constant vector $k/d$ is feasible by Eq.~#er(<uniform>). Tight sets are closed under union and intersection by rank submodularity. In a maximal chain of tight sets from the empty set to the whole layer, each successive difference has integral mass. If it contains a fractional coordinate, it contains two. No tight set separates them, since intersecting such a set with the upper chain member and adjoining the lower member would refine the chain. A sufficiently small transfer between the two coordinates in either direction is feasible. Hence every vertex is integral. Decompose the constant vector into vertices. Each selected set has size $k r$ and splits by Edmonds' criterion into $k$ independent sets, necessarily bases.

== How the syndrome restricts the support <support>

For a cut and a loss, let $m_i$ be the size of the side available to the survivor at position $i$. Put $u=cos(pi/5)$ and $v_0=cos(frac(2pi,5))$. For a uniform label on a side of size $m$, the absolute values of its five Fourier coefficients, in some order, are $1,u_m,u_m,v_m,v_m$, where
$ ((u_m,v_m))_(m=1)^4 = ((1,1), (u,v_0), (frac(2u,3), frac(2v_0,3)), (1/4,1/4)). $
Indeed, the average of two fifth roots has modulus $u$ or $v_0$ at a nontrivial frequency, and the sum on a complementary set is the negative of the original sum. Define
$ c_m (d)=-ln frac(1+2u_m^d+2v_m^d,5), quad
  g_m (d)=ln m - frac(c_m (d),d), quad a_m (d)=d g_m (d). $ <chars>

Condition on $E,T,R,W_j$. To count the assignments consistent with the current layer output, draw a label uniformly and independently from each available side. This is a counting device only. Write $f_i (xi)$ for the modulus of the single-site character average at the inner product of column $i$ with a uniform frequency $xi in bb(F)_5^r$. Fourier inversion and the triangle inequality bound the probability of the required sum by $bb(E)_xi product_i f_i (xi)$. Let $pi_K$ be the basis distribution above with $k=1$. The inclusion probabilities and Hölder's inequality give
$ bb(E)_xi product_i f_i (xi)
 = bb(E)_xi product_K (product_(i in K) f_i (xi)^d)^(pi_K)
 <= product_K (bb(E)_xi product_(i in K) f_i (xi)^d)^(pi_K). $ <holder>
Only bases of positive probability enter. On a basis the frequency evaluations are independent uniform field elements, so the expectation for each factor is $exp(-c_(m_i) (d))$. Multiplying by the product of the side sizes gives a log count at most $sum_i g_(m_i) (d)$. This is an upper bound even if some counted assignments have zero amplitude. Alternatively, specifying all the labels except those in one basis determines the rest, giving the bound $(N-r)ln 4$.

Write $Y_j=H(X_(I_j) thin bar.v thin E,T,R,W_j)$. Read layers in reverse order and use the zero-column estimate. The two support bounds give
$ Y <= N_0 B + sum_j Y_j, quad
  Y_j <= min((N_j-r_j)ln 4, frac(1,d_j) sum_(i in I_j) bb(E) a_(m_i) (d_j)), $ <supportbound>
where $N_0$ counts the zero columns.

== How much can an orientation be biased? <orientation>

Order the two sites of each pair once and for all. Let $O_i$ be the fair bit selecting the survivor given $A$. Define
$ L_j=sum_(i in I_j) I(O_i;T thin bar.v thin A,W_j), quad
  D_j=sum_(ell<=j)r_ell ln 5-H(T_(<=j) thin bar.v thin A,W_j), quad D_0=0 . $ <deficits>
The $D_j$ are nonnegative. Each summand of $L_j$ is the mean binary divergence of the orientation posterior from a fair coin. Further conditioning the posterior on $R$ does not change it, since the reply uses only $A,T$.

For any integer $1<= k < d_j$ we claim
$ (1-k/d_j)L_j <= D_(j-1)-D_j+r_j delta_k, quad
  delta_k=cases(ln 5-frac(3,2) ln 2 & quad k=2,ln(1+2u^(2k)+2v_0^(2k)) & quad k!=2). $ <retained>
Draw a set $K$ independently of the experiment from the distribution on #emph[unions of disjoint bases] in Section~#sec(<layers>). The $k$ bases within a draw need not be independent. Fix $K$ and put $U=I_j without K$. Conditional independence of the orientation bits before observing $T$ gives
$ sum_(i in U) I(O_i;T thin bar.v thin A,W_j) <= I(O_U;T thin bar.v thin A,W_j). $
Later outputs are fixed. In the conditional entropy subtracted on the right, read $T_j$ first and then reveal $O_K$ as well as $O_U$ when bounding the remaining entropy below. Since $W_(j-1)$ now specifies the whole current layer together with $W_j$, we have
$ H(T_(<=j) thin bar.v thin A,W_j,O_U) >= H(T_j thin bar.v thin A,W_j,O_U) + H(T_(<j) thin bar.v thin A,W_(j-1)). $
It therefore suffices to prove
$ H(T_j thin bar.v thin A,W_j,O_U) >= r_j (ln 5-delta_k) . $ <retainedentropy>
Averaging the resulting inequality over $K$ proves Eq.~#er(<retained>), since each site belongs to $U$ with probability $1-k/d_j$.

Given $A,W_j,O_U$, the sum on $K$ is a translate of a sum of independent fair bits times the retained columns, each scaled by a nonzero endpoint difference. Parseval's identity expresses its collision probability as the mean squared modulus of its Fourier transform. Apply Eq.~#er(<holder>) to squared two-site factors using a uniform choice among the $k$ disjoint retained bases. The collision probability is at most $((1+2u^(2k)+2v_0^(2k))/5)^(r_j)$. By Jensen's inequality the Shannon entropy is at least the negative log collision probability.

*Two bases.* We need a sharper bound when $k=2$. Use the second scaled basis as coordinates. The sum is then $Z+V$ up to translation, where $H(Z)=r_j ln 2$ from the first basis and $V$ consists of independent fair bits independent of $Z$. In one coordinate let $p_i$ be the cyclic law of the input $Z$, and put $w_i=p_i+p_(i-1)$, with indices modulo five. Direct expansion gives
$ 2H(Z+V)-2ln 2-H(Z) = sum_(i\:p_i>0) p_i ln frac(p_i,w_i w_(i+1)) >= 0 . $
The last step is log-sum, since $sum_i w_i w_(i+1)=1-sum_i p_i p_(i+2)<=1$. In the chain rule for the vector sum, condition on both input prefixes $Z_(<i), V_(<i)$ instead of just their sum, which can only lower the conditional entropy. Apply the scalar estimate conditionally and sum. The result is at least $r_j ln 2+H(Z)/2$, proving Eq.~#er(<retainedentropy>) for $k=2$. For related entropy inequalities on cyclic groups see Refs.~#c(12,13).

== Combining the estimates <interpolate>

For each density select a coefficient $C$ and an integer $k$ as in Table~#context link(<coefficients>,str(counter(figure.where(kind:table)).at(<coefficients>).first())). Make a consistent choice for all layers at a common endpoint. The resulting coefficients $C_j$ are nonincreasing in layer order.

#figure(
  table(inset: (x: 4pt, y: 5pt), columns: (1.18fr,1fr,1fr,1fr,1fr,1fr), align: center,
    rule, table.header([Density $d$], [$[1,2]$], [$[2,d_*]$], [$[d_*,6]$], [$[6,12]$], [$[12,infinity)$]),
    mid, [$k$], [pivots], [$1$], [$2$], [$3$], [$floor(d slash 2)$],
    [$C$], [$0$], [$0.63$], [$1.01$], [$2$], [$d slash 4$], rule),
  caption: [Coefficients for the layer bound. The junction is $d_*=51/14$. The first interval uses the support determined by a basis.],
) <coefficients>

For $1<=d<=2$, the first term in Eq.~#er(<supportbound>) gives the claim per rank because $d B-(d-1)ln 4 >= 2B-ln 4>0.18$. Otherwise set $t=C(d-k)>0$. At site $i$ let $p_i$ be the probability of the first endpoint given $A,W_j,T$, and let $m$ be the size of the side containing that endpoint in the actual reply. The opposite endpoint lies on the other side. Define
$ Q(d,p_i,m)=p_i a_m (d)+(1-p_i)a_(5-m) (d)-t D(p_i parallel 1/2), $ <charge>
where $D(p_i parallel 1/2)$ is binary relative entropy. Write $overline(Q)_j$ for the mean of this quantity over sites in $I_j$ and the joint law of $A,W_j,T,R$. From Eqs.~#er(<supportbound>) and~#er(<retained>),
$ Y_j <= r_j overline(Q)_j + frac(t L_j,d_j)
       <= r_j (overline(Q)_j + C_j delta_k) + C_j (D_(j-1)-D_j). $ <paymentrank>
It remains to bound the #emph[actual mean]
$ overline(Q)_j + C_j delta_k <= d_j B - 0.18 . $ <goalrank>

Without any constraint on $p$, the binary Gibbs inequality gives
$ Q(d,p,m) <= F_m (d):=t ln frac(exp(frac(a_m (d),t))+exp(frac(a_(5-m) (d),t)),2) . $ <gibbs>
For fixed $p,m,k,C$ the left side is convex in $d$ because each $a_m$ is a log sum of exponentials of affine functions. Thus, on each finite interval in Table~#context link(<coefficients>,str(counter(figure.where(kind:table)).at(<coefficients>).first())), it suffices to check the endpoints while holding the distribution of posteriors and cuts fixed. Interpolation concerns the formula in Eq.~#er(<charge>). It does not require realizing that distribution by matrices of different densities.

At 2, 6 and 12, with the adjacent finite-interval choices of $k,C$, Eq.~#er(<gibbs>) suffices. The calculation #file("density") checks
$ exp(0.18) (exp delta_k)^C (frac(exp(a_m/t)+exp(a_(5-m)/t),2))^t < 6^(d/2) $
for $m=1,2$, the other two sizes following by symmetry. The powers have rational exponents. They are bounded by integer power comparisons on a $2^(-44)$ grid, using the masses below, and $exp(0.18)$ by the Taylor sum through degree 20 plus twice its next term. At $d_*$ the unrestricted Gibbs calculation gives margins of only $0.17874 dots$ and $0.17861 dots$ for $m=1$. To prove Eq.~#er(<goalrank>) there we use an additional constraint on the law of $p_i$.

== The five-cycle at the junction <junction>

Set $d=d_*$ and suppress it in the arguments of $a_m$. Fix $A,W_j$ at an active site. The #emph[full] syndrome is the sum of a noise vector from the other orientations and one of two distinct translates, with equal probabilities. The noise is independent of the site's bit. Absorb the first translate into the noise. The coset modulo the line generated by the difference of the translates gives no information about this bit. Conditional on such a coset of positive probability, choose coordinates on the line so the difference is one. Write $q_l$ for the conditional noise law on $bb(F)_5$ and $w_l=q_l+q_(l-1)$. Output $l$ has probability $w_l/2$ and first-endpoint posterior $q_l/w_l$ if $w_l>0$.

For each possible output list the side size $m_l in \{1,2,3,4\}$ assigned to the first endpoint. A randomized response gives an average of such lists, since it cannot condition further on the orientation. Write
$ b_l=exp frac(a_(m_l)+a_(5-m_(l+1)),2t). $
Reindexing the two appearances of each $q_l$ in the mean of Eq.~#er(<charge>) gives
$ sum_(l\:w_l>0) frac(w_l,2) Q(d_*,q_l/w_l,m_l)
   &= t sum_(l\:q_l>0) q_l ln frac(b_l sqrt(w_l w_(l+1)),2q_l) \
   &<= t ln (frac(1,2)sum_l b_l sqrt(w_l w_(l+1)))
    <= t ln frac(lambda_"max" (D),2). $ <cycle>
Here $D$ is the symmetric adjacency matrix of a five-cycle with weights $b_l$ on edges $(l,l+1)$. The first inequality uses Jensen’s inequality, adding the remaining nonnegative terms when some $q_l=0$. The second uses the Rayleigh quotient at the vector with entries $sqrt(w_l)$, of squared norm two. Zero-probability outputs require no posterior. This bound is exact for the line relaxation. For a positive top eigenvector $z$ of squared norm two, set $q_l=frac(b_l z_l z_(l+1),lambda_"max")$. These entries sum to one, and the eigenvector equation gives $w_l=z_l^2$, attaining both inequalities. Attainment on different lines simultaneously is unnecessary.

*Finite verification.* At any of the endpoints put
$ U=2[((sqrt(5)+1)/2)^d+((sqrt(5)-1)/2)^d]. $
Equation~#er(<chars>) gives, in order of increasing $m$,
$ (exp(a_m))_(m=1)^4 = (1, (2^d+U)/5, (3^d+U)/5, (4^d+4)/5). $
The following integers bound $10^5 exp(a_m/(2t))$ from above at $d_*$, and $ell$ bounds the largest eigenvalue in Eq.~#er(<cycle>).
#figure(
  table(columns: (auto,auto,auto,auto,auto,auto,auto,auto), align: right,
    rule, table.header([$k$], [$C$], [$m=1$], [$m=2$], [$m=3$], [$m=4$], [$ell$], [Margin]),
    mid, [1], [0.63], [100000], [160930], [217620], [283160], [9.005], [0.181085],
    [2], [1.01], [100000], [161195], [218205], [284175], [9.063], [0.180878], rule),
  caption: [Bounds for the two uses of the five-cycle. The last column rounds $d_* B-t ln(ell/2)-C delta_k$ down to millionths of a nat per rank.],
) <linebounds>

The program #file("line_price") checks the four integers by rational powers using $sqrt(5)<2.236068$. In every one of $4^5$ lists at each coefficient, replace the two exponential factors of each $b_l$ by the corresponding upper bounds. Increasing positive edge weights cannot decrease the top eigenvalue, since one may take a nonnegative maximizing vector. For the rounded matrix $D'$ all five leading principal minors of $ell I-D'$ are positive. Multiplication by $10^10$ makes the matrix integral. The final determinant includes the wraparound edge and both directed cycles. Thus $lambda_"max" (D)<ell$. The logarithm bounds use the odd series for $2 "atanh"((x-1)/(x+1))$ through degree 199 with a geometric remainder. Both margins exceed $0.18$. This bounds the actual conditional mean and proves Eq.~#er(<goalrank>) on the finite intervals.

== The unbounded interval and summation

For $d>=12$, $C=d/4$ and $k=floor(d/2)$, so $t/d>=d/8$. Since $u^2<0.655$ and $v_0^2<0.096$,
$ C delta_k <=(k+1)(0.655^k+0.096^k)<0.74 . $
The bound decreases from $k=6$. For $m>=2$, $c_m$ is increasing and exceeds $1.38$ at 12. The mass formulas give $0<=g_3-g_2<=ln(3/2)$ and $0<=g_4-g_1<=ln 4$. Write $F_m$ in Eq.~#er(<gibbs>) as the mean of $a_m$ and $a_(5-m)$ plus $t ln cosh((a_m-a_(5-m))/(2t))$. From $ln cosh x<=x^2/2$, the excess over $d B$, including $C delta_k$, is at most
$ cases(
 -1.38+(ln(3/2))^2+0.74 & quad m in \{2#sym.comma 3\},
 -12(B-ln 2)-0.69+(ln 4)^2+0.74 & quad m in \{1#sym.comma 4\}.
) $
Both are below $-0.18$, as checked in #file("density"). This finishes Eq.~#er(<goalrank>).

Finally, for $J$ layers, the residual sum in Eq.~#er(<paymentrank>) is
$ sum_(j=1)^J C_j (D_(j-1)-D_j)
 = sum_(j=1)^(J-1) (C_(j+1)-C_j) D_j-C_J D_J <=0 . $
Adding the zero-column bound gives Eq.~#er(<rank>). #endproof

= A nonlinear binary projection <construction>

#th(2, [Strict gain over early choice])[
For $n=93 thin 600 thin 000 thin 000$ there exist a joint pair law, a deterministic two-outcome projection by Bob and a stochastic separating reply by Alice such that
$ Y-n B>1.08 dot 10^(-13) " nats". $ <gain>
On the same preparation Alice can attain $n B$ if Bob omits the projection.
]

_Proof._ We specify joint reference laws of cuts, pairs and orientations. One marginal determines Alice's preparation. Two different conditional laws determine her replies to the outcomes of Bob's projection. No party measures which component of a mixture is used.

== Correlated preparations on triples <triples>

Group the flags into triples. Give the five labels the marks $f=(1,-1,0,0,0)$ and call the last three labels neutral. Only in this construction, all cuts have sizes two and three. Identify each cut with its smaller side. Define three reference laws on a triple.

- Under $C_0$ each of the three small sides is an independent uniform pair of neutral sites.
- Under $C_sigma$, for $sigma in \{+1,-1\}$, each small side contains one marked and one neutral site. Draw the three cuts uniformly subject to the product of the three small-side marks being $sigma$.

Call the first type neutral and the second split. Conditional on the cuts, in each case choose a uniform crossing pair among the six possibilities at each position, independently, and then choose independent fair orientations. For a triple define
$ U=product_(i=1)^3 f(X_i), quad
  V=product_(i=1)^3 sum_(j in A_i) f(j), quad
  t=frac(1,12000), quad w=frac(64,12037). $ <marks>
Define
$ B_0=(1-w) C_0+frac(w,2)(C_+ + C_-), quad B_±=(1-w) C_0+w C_± . $ <laws>
On the pair words alone, the density of $B_±$ relative to $B_0$ is $1±t V$. To see this, suppose each occupied pair has one marked and one neutral endpoint. Of its three compatible split cuts, two put that mark on the small side and one puts the other mark there. Under the neutral law the fraction of compatible cuts at each position is $2/3$, and under the uniform mixture of split laws it is $1/2$. The fraction of the conditional baseline mass from the split component is therefore
$ frac(w/8,(1-w)(2/3)^3+w/8) = 27 t . $
On this component the mean of the small-side sign product given the pairs is $V/27$. This proves the density identity. If $V=0$, a mark swap at a position containing both or neither mark preserves the pair and cancels the preference. Every pair admits a split cut, so all pair words have positive mass. The density identity still holds on adjoining fair orientations. It generally fails on adjoining the cuts.

For a group of $m=2 thin 400 thin 000 thin 000$ triples use the joint law
$ P=frac(1,2)(B_+^(⊗ m)+B_-^(⊗ m)), quad P_0=B_0^(⊗ m). $ <groupmix>
Its pair marginal has density
$ F=frac(F_+ + F_-,2), quad F_±=product_(i=1)^m (1±t V_i) $ <mixture>
with respect to that of $P_0$. The same latent sign governs all triples in a group. If it were resampled independently for each triple, their joint law would simply be $P_0$. Use thirteen independent groups. The preparation in Eq.~#er(<prep>) uses the product of their $P$ pair marginals, so $n=39m$.

== The measurement and the two replies <measurement>

Within each group compute the sum $s=sum_(i=1)^m U_i$ and the integer score $j=floor((abs(s)+250)/500)$. Let $cal(C)$ be the set of score vectors $(j_1,dots,j_13)$ for which every entry is at most 180 and their sum is at least 676. Bob's binary projection tests membership in $cal(C)$. Neither the thirteen scores nor their component sums are measured individually.

On #emph[yes], Alice uses the conditional law of the cuts given her pairs in $P_0$ independently in each group. On #emph[no], she uses that conditional law in $P$. These kernels are defined on all inputs and are implemented by a single square root for each announced cut tuple. In particular, they do not require different preparations.

If Bob stays silent, Alice can use the no kernel unconditionally. At any supported cut tuple, every crossing pair word is then equally probable under the joint law. Conditional on the losses, the survivor is uniform on its box. Fair orientations give the mean log box size $n B$, so this achieves the global early optimum on the chosen input.

== Accounting for the complementary outcome <account>

Use $bb(E)_0$ for expectation under $P_0$ and $bb(E)_+$ for expectation under $B_+^(⊗ m)$. In one group let $L$ be the log box size and $cal(A)_j$ the event of score $j$. Swapping the two marks on the first position of every triple interchanges the signs and negates $s$, preserving the score and box size. Hence
$ p_j=bb(E)_+ bold(1)_(cal(A)_j)=bb(E)_0 [F bold(1)_(cal(A)_j)]. $
Let $phi$ be any function of the cuts and losses invariant under this swap, and $N=bb(E)_0 exp(phi)$. Put
$ W_j=bb(E)_0 [bold(1)_(cal(A)_j) F (L-ln F+phi-ln N)]
        - bb(E)_+ [bold(1)_(cal(A)_j) L]. $ <single>
With $p_"y"$ denoting the probability of yes, we claim
$ p_"y" &= sum_(bold(j) in cal(C)) product_(i=1)^13 p_(j_i), \
  Y-n B &>= 13 sum_(bold(j) in cal(C)) W_(j_1) product_(i=2)^13 p_(j_i)-h(p_"y"). $ <payment>

To prove the second line, write $Z=(E,S,R)$ for the row label and $P^star$ for the actual law on survivor and row. For any reference distribution $Q$ on rows that covers the actual support,
$ H(X thin bar.v thin Z) =
  bb(E)_(P^star) ln frac(Q(Z),P^star (X,Z)) + D(P_Z^star parallel Q). $ <rowidentity>
The reference need not be a possible measurement. Give #emph[yes] mass $p_"y"$ with independent group rows drawn from $P_0$ and tilted by $exp(phi)/N$, and give #emph[no] the remaining mass with independent group rows drawn from $P$.

On #emph[yes] the actual cell weight divided by the corresponding untilted $P_0$ product weight is $product_i F_i$. The row-to-cell ratio under the untilted law is the box size. Thus on yes the logarithm in Eq.~#er(<rowidentity>) is
$ ln p_"y" + sum_(i=1)^13 (L_i-ln F_i+phi_i-ln N). $
On #emph[no] the actual cell weight equals the omission weight on the retained cells. The logarithm is then $ln(1-p_"y")+sum_i L_i$. Subtracting the full omission mean $n B$ cancels the contribution on no. The remaining subtraction is the omission log size on the yes event. Group independence before selection, sign symmetry and the nonnegative divergence in Eq.~#er(<rowidentity>) now give Eq.~#er(<payment>), including the entire binary entropy. The groups need not be independent conditional on yes.

== Finite evaluation <gaincheck>

The mixture in Eq.~#er(<mixture>) can reduce the log density relative to a single contributing sign. This is an #emph[average] saving. For instance, if every occupied pair is $\{0,1\}$, all $V_i$ vanish and $F_+=F_-=F=1$. Orientations with $s=26 thin 000$ in each group give thirteen scores of 52 and pass the test, yet on these histories there is no saving from the sign mixture. Appendix A bounds the residual overlap instead of crediting $ln 2$ on every hit.

The reference tilt used there depends on the losses only in the proof. Four powers of three-term Laurent polynomials and a finite convolution over group scores give
$ 1.01310939 dot 10^(-12) < p_"y" < 1.01310940 dot 10^(-12), quad
   Y-n B >= 10818141 dot 10^(-20) " nats". $ <numerical>
The directed bounds in Eq.~#er(<numerical>) imply Eq.~#er(<gain>). #endproof

#figure(
 table(columns: (auto,auto,auto,auto), align: (left,right,right,right),
   rule, table.header([Score $j$], [Unconditional], [Given yes], [Score term (nats)]), mid,
   [0–19], [56.385%], [3.899%], [$-1.335$],
   [20–39], [33.870%], [20.019%], [$-0.998$],
   [40–59], [8.842%], [40.284%], [$10.107$],
   [60–79], [0.872%], [28.462%], [$14.986$],
   [80–99], [0.030%], [6.788%], [$5.381$],
   [100–180], [below 0.001%], [0.547%], [$0.583$], rule),
 caption:[One group's score distribution. The last column groups the first term in the lower bound in Eq.~#er(<payment>) by $j_1$, includes the factor thirteen and divides by $p_"y"$. These diagnostics use the lower grid values in Appendix A, rounded for display. Scores above 180 imply no and are omitted.],
) <diagnostics>

The score term totals about 28.725 nats per yes before the binary entropy cost of just under 28.618. A surplus of about 0.107 nats per yes is weighted by a probability near $10^(-12)$. The certificate resolves a lower margin of order $10^(-13)$ nats on a baseline above $8 dot 10^10$ nats. It does not estimate the exact gain to that precision.

== A finite separation on collected flags <finite>

There is a direct finite comparison between this bit and all early choices. Within a row of positive mass, the Schmidt rank counts the words in the opposite box satisfying the reported decision. On no, each group's cuts must be compatible with a single common sign in Eq.~#er(<groupmix>). Specifically, every triple must be neutral or split, and all split triples in that group must have the same small-side mark product. A group with no split triple admits either sign. If the condition fails the entire no row is absent. On the remaining no rows the words have equal weights. On yes the weights are proportional to the product of the thirteen pair densities $F$. The log rank need not equal their entropy.

In either case the rank is at most $3^n$. On one row the ratio of any two positive weights is at most $((1+t)/(1-t))^(n/3)$. Since $27(1+t)<64(1-t)$, every positive conditional Schmidt probability exceeds $2^(-2n)$. In addition to the count records and the subsequent concentration procedure, Alice's initial permutation outcome takes at most $ceil(n log_2 120)$ bits. Bob sends one bit. The cuts, sides and recovered losses use at most $ceil(n log_2 10)$, $n$ and $ceil(n log_2 5)$ bits, respectively. No shared randomness, preshared entanglement or loss oracle is needed.

Take $k=10^52$ independent collections, each of size $n$ as in Theorem 2. Target
$ L_* = floor(frac(k(n B+5 dot 10^(-14)),ln 2)) quad "Bell pairs". $ <target>
For the proof, sample a Schmidt index given each public row. Its surprisal in bits lies in $[0,2n]$ with mean $frac(Y,ln 2)$. By Eq.~#er(<numerical>) the sum of $k$ such independent variables has mean more than $8 dot 10^(-14) k$ above $L_*+1$. The expected conditional mass of entries greater than $2^(-L_*-1)$ is therefore at most
$ exp(-frac(2k(8 dot 10^(-14))^2,(2n)^2)) < exp(-1000) $ <concentration>
by Hoeffding's inequality~#c(14). This is a bound on the mass averaged over the public row sequence.

If the conditional mass exceeds one half, abort. Otherwise project away the large entries, aborting on the discarded outcome. In both cases the conditional failure probability is at most twice the excluded mass. On success each renormalized entry is at most $2^(-L_*)$, so majorization gives exact conversion to the target~#c(15). A fixed product output on failure gives full trace-norm error at most $4 exp(-1000)$.

For the same target on $k n$ collected flags, any early scheme, even with another joint preparation, has overlap $f$ satisfying $f L_* ln 2<=k n B+ln 2$ by Eqs.~#er(<fidelity>) and~#er(<early>). Hence $1-f>5 dot 10^(-25)$, using $B<1$, $L_* ln 2>k(n B+5 dot 10^(-14))-ln 2$ and $n=93 thin 600 thin 000 thin 000$. This comparison is conditional on having the required flags.

To account for collection from $N$ independent parent blocks, reserve each needed category at a frequency below its true probability by $delta>0$. By the same tail inequality each shortage probability is at most $exp(-2 N delta^2)$. Add twice this probability per required category to the trace-norm error, discarding incomplete collections. At fixed interior $v$ and fixed $n$, first increase the repetitions, then let rate and frequency slacks tend to zero, and only then compare high-loss slopes.

= A uniform limit on binary reports <limit>

The gain in Theorem 2 is measured against the best early choice. Improving the leading channel rates in Section~#sec(<rates>) requires crossing a second, higher threshold.

#th(3, [Binary reports])[
In the experiment of Section~#sec(<model>), let $S$ have at most two values. For every positive integer $n$, every joint pair law $p$, every stochastic kernel from $X$ to $S$ and every joint separating reply,
$ Y=H(X thin bar.v thin E,S,R)< n (ln(5/2)-1/1250) . $ <bound>
]

In ebits per flag this gives $y<1.32077394$, while a tie requires $y=1.32080208 dots$. The two slopes in Section~#sec(<rates>) are then below $0.52830958$ and $0.52831380$, respectively. Triple rail gives $frac(log_2 3,3)>0.52832083$. The gap survives averaging over publicly chosen preparations and lengths, weighting by the number of flags actually used. The result permits one bit per collection, with a new bit on each independent repetition. It does not bound arbitrary first measurements that mix the survivor basis, nonseparating replies or further rounds before the terminal distillation.

_Proof._ Write $D=(5/2)^n$, $d=2^n$ and $Delta=ln D-Y$ throughout this proof. We use an entropy bound based on box sizes for $n=1,2$ and $n>=26$. For $3<=n<=25$ we impose simultaneous constraints on the two answers. The key is that $b_0 (x)+b_1 (x)=1$ on every $x$.

== A law before the report <hypothetical>

For a fixed possible report $s$, apply Alice's reply kernel to the original pair law #emph[before] weighting the orientations by Bob's likelihood. The resulting hypothetical reply law is
$ mu_s (r)=sum_a p(a)q_s (r thin bar.v thin a). $
It has total mass one for every $s$, even for an unused answer. Fix $s,r$ with $mu_s (r)>0$. Each word of survivor sides has probability $1/d$ under this experiment, since every occupied pair crosses its cut and the orientations are independently fair. Given any such side word, the pair law remains
$ pi_(s,r) (a)=frac(p(a)q_s (r thin bar.v thin a),mu_s (r)). $ <prelaw>
The side word picks out one endpoint of each pair. Thus the pre-report distribution of an individual survivor, conditional on all the sides, depends only on its own side. This fact will be needed for the exceptional short cases.

The side word defines a box of volume $V$. Let $h_x$ denote the conditional probability of $X=x$ there under the hypothetical experiment. Define
$ t=sum_x h_x b_s (x), quad u_x=frac(h_x b_s (x),t), quad K(u)=(sum_x sqrt(u_x))^2 . $ <cell>
Under the actual law the cell has probability $mu_s (r)t/d$, and $u$ is the posterior for $t>0$. A zero cell contributes nothing. The loss and the reply determine the word of sides. Retaining that word but dropping the rest of the loss gives $Y<=bb(E)H(u)$ with these actual probabilities. Cauchy–Schwarz gives
$ t K(u) <= sum_(x " in box") b_s (x), quad bb(E)K(u) <= D . $ <boxbudget>
For the second inequality sum over the partition into boxes at each $s,r$, average with $mu_s$ for each $s$, then use the column sums of $b$ and $5^n/d=D$. This argument permits any finite report alphabet.

== The support bound at short and long lengths <lengths>

For any $lambda>=0$,
$ H(u)-lambda K(u) <= max_(1<=k<=V, k " integer") (ln k-lambda k). $ <envelope>
Indeed, fix all entries except two of total mass $a>0$ and write $z=frac(2sqrt(u_i u_j),a)$ and $v=sqrt(1-z^2)$. The varying part of the entropy has second derivative $frac(a("atanh"(v)-v),v^3)>0$ in $z$ on the interior. If $L$ is the sum of the remaining square roots, $K=(L+sqrt(a(1+z)))^2$ is concave in $z$. Thus no maximizer has two unequal positive entries. A uniform distribution on its support gives the right side.

At $n=1,2$, take $k=floor(D)$ and $lambda=ln(1+1/k)$ and drop the cap $V$ on the right of Eq.~#er(<envelope>). The maximum occurs at the two adjacent integers $k,k+1$. Equation~#er(<boxbudget>) therefore gives the linear interpolation of consecutive logarithms at $D$. The two upper bounds per collection are $B$ and $(3ln 6+ln 7)/4$, respectively, both sufficient for Eq.~#er(<bound>).

This interpolation alone fails at $n=3$. A complete #repo-file("damping/triple.md#the-complete-list")[list of product operations] on three flags gives ranks 16 and 15 with probabilities $5/8$ and $3/8$. Their mean rank is $125/8=D$, yet their mean log rank exceeds $3c$ since $15^3 dot 2^20>3^20$. This is a separable instrument. Completeness on all pairs of laboratory inputs alone does not supply the separate normalizations of the two ordered kernels.

For long collections let $cal(N)(a)$ be the $2^n$ survivor words obtained by orienting $a$. Define
$ cal(M)=sum_a p(a)sum_s max_(x in cal(N)(a)) b_s (x). $ <effective>
For a binary report $cal(M)<=2$. In fact we allow $cal(M)<=2.006$ for $n>=26$. To interpret this parameter, write $O$ for the orientation bits, independent of $A$, and $x_a (o)$ for the resulting word. The transition probabilities from $O$ to $(A,S)$ are $p(a)b_s (x_a (o))$. Taking the maximum over $o$ at every output shows that $ln cal(M)$ is the maximal leakage of this auxiliary classical channel~#c(16). This observation does not give Bob the pair labels.

*Lengths 26 through 109.* Put $L=431/500$, $T=509/500$, $z=min(V/D,1/L)$ and $f(V)=[T+ln z-L z]_+$, where $[x]_+=max(0,x)$. Take $lambda=L/D$ in Eq.~#er(<envelope>) and allow positive real support sizes. The maximum is attained at $D z$, so $Y<=L+ln D-T+bb(E)f(V)$.

In the nonnegative last term replace each $b_s (x)$ by its maximum over $cal(N)(a)$ at the given pair word. At fixed pairs, report and reply, the remaining average is over fair orientations. If $j$ cuts have a singleton side, the numbers on sides of size three and four are independent binomial variables with sizes $n-j$ and $j$ and parameter $1/2$. Maximizing over the shape of the cut tuple gives
$ Delta >= T-L-cal(M) max_(0<=j<=n)
 frac(1,d) sum_(i=0)^(n-j) sum_(k=0)^j binom(n-j,i) binom(j,k)
 f(2^(n-j-i+2k)3^i). $ <quota>
All 84 lengths are checked at these same constants. The least lower bound per flag exceeds $0.00080078$. If $V/D<1/2$ the reward vanishes, since the untruncated function is increasing up to $z=1/L$ and negative at $1/2$. Otherwise round the reward up to a multiple of $10^(-12)$ using the log enclosure in Appendix B.

*Lengths at least 110.* Put $p_s (a)=bb(E)[b_s (X) thin bar.v thin A=a]$. For comparison, choose $s$ with these probabilities independently of orientation given $a$, and keep $q_s$ unchanged. The comparison and actual laws have identical $(A,S,R)$ marginals. The density of the actual law relative to the comparison is $frac(b_s (X),p_s (A))$ on its support. Its mean squared deviation from one under the comparison is
$ chi=sum_a p(a)sum_(s\:p_s (a)>0)frac("Var"_(X thin bar.v thin a) b_s (X),p_s (a))<= cal(M)-1, $ <chisq>
using $b_s^2<=b_s max_(x in cal(N)(a)) b_s (x)$. A zero average gives zero maximum.

Let $alpha=frac(ln(3/2),2)$, $beta=ln 2$ and $J=bb(E)j$. At fixed $a,s,r$ the comparison mean and variance of $ln V$ are $n B-j alpha$ and $n alpha^2+j(beta^2-alpha^2)$. Center $ln V$ at this conditional mean and apply Cauchy–Schwarz to its product with the density minus one. This yields
$ Y<=bb(E)_"actual" ln V <= n B-alpha J+sqrt(chi[n alpha^2+(beta^2-alpha^2)J]). $ <variance>
With $g=ln(5/2)-1/1250-B>0$, reaching the bound in Eq.~#er(<bound>) would require
$ chi>=frac((n g+alpha J)^2,n alpha^2+(beta^2-alpha^2)J)>=n(g/alpha)^2 . $
The last inequality follows by expansion and $2alpha^3>(beta^2-alpha^2)g$. At $n>=110$ the right side exceeds 1.006, contradicting Eq.~#er(<chisq>).

== Two answers on the same survivor word <paired>

It remains to treat $3<=n<=25$. Draw two hypothetical replies independently from $mu_0$ and $mu_1$. Each reply retains its own conditional law in Eq.~#er(<prelaw>). There need not be a single pair word compatible with both replies. We use the two replies together only to evaluate a sum of bounds. Conditioning the physical entropy on a second, unannounced cut drawn from the actual pair word could reveal additional information.

Assign a pair of replies the cost
$ cal(L)=1+frac(1,d) sum_(s,"side words")t(ln D-1-H(u)), $ <cost>
using Eq.~#er(<cell>) on each box of each reply. Its mean is at most $Delta$, since the true cell masses sum to one and $Y<=bb(E)H(u)$. No normalization is asserted at an individual reply pair.

Choose a positive function $w(x)$ on all words, common to the two replies but allowed to depend on the pair of cut tuples. In each box divide the words into groups $B_j$ of constant value $w_j$. Set $a_j=abs(B_j)/D$ and $p_j=sum_(x in B_j) h_x$. For $p>=0$, $a,w>0$, put
$ F(p,a,w)=cases(p/w & quad p<=w a, a exp(1-frac(w a,p)) & quad p>w a). $ <function>
We claim
$ cal(L)>=1-bb(E)_"unif" w - frac(1,d) sum_(s,"side words")
    [ln sum_j F(p_j,a_j,w_j)]_+ , $ <prices>
where the uniform expectation is over all $5^n$ survivor words, independently of their actual probabilities.

For a single box add $sum_x frac(w(x)b_s (x),D)$ to the corresponding summand $t(ln D-1-H(u))$ in Eq.~#er(<cost>). After dropping nonnegative additions on $h_x=0$, the result is
$ t sum_(x\:u_x>0) u_x ln frac(u_x,v_x), quad v_x=frac(1,D) exp(1-frac(w(x),D h_x)) $
for $t>0$, with $v_x=0$ at zero $h_x$. By log-sum and $0<=t<=1$ this is at least $-[ln sum_x v_x]_+$. A null cell satisfies the same lower bound.

At $a=1/D$, $F(h_x,a,w(x))$ dominates $v_x$ by $exp(1-y)<=1/y$ for $y>0$. The two branches of $F$ match in value and first derivative at $p=w a$. Above this point the second derivative has the sign of $w a-2p$, so $F$ is concave in $p$. It is homogeneous of degree one in $(p,a)$. Jensen's inequality within each group therefore gives $sum_x v_x<=sum_j F(p_j,a_j,w_j)$. The total addition over both partitions, divided by $d$, is exactly $bb(E)_"unif" w$ by $b_0 (x)+b_1 (x)=1$ and $d D=5^n$. This proves Eq.~#er(<prices>).

Appendix B supplies a positive function for every pair of cut tuples. Its exhaustive bound on Eq.~#er(<prices>) is greater than $n/1250$. The two hardest balanced patterns need prices on joint word classes. In the remaining exceptional patterns we use the common endpoint marginal across side words, which follows from Eq.~#er(<prelaw>). Taking the mean over reply pairs proves Theorem 3. #endproof

== What a third outcome would have to contribute

For $3<=n<=25$, fix any two labels of a larger report. Let $e(x)$ be the total likelihood of every omitted label at $x$ and $epsilon=bb(E)_"unif" e$. Couple all hypothetical reply marginals independently for the sum in Eq.~#er(<cost>). For the two chosen labels use the same price $w$ as before, and for every other label use unit prices. A unit-priced box has zero subtraction since $F(p,a,1)<=p$. In Eq.~#er(<prices>) the term subtracted for the price itself becomes
$ bb(E)_"unif" [w+(1-w)e] <= bb(E)_"unif" w+epsilon . $
The inequality uses only $w>0$, so prices above one are allowed. It follows that $Delta>n/1250-epsilon$. As $ln(5/2)-c<0.000781$, a tie with triple rail requires $epsilon>0.000019 n$ for #emph[every] choice of two labels. This is a condition on uniform input words. It need not equal the observed frequency of a third outcome in any particular experiment.

= Other measurements and repetition <others>

== The size of the advantage

Theorem 2 establishes a strict gain by a #emph[deterministic] receiver decision. Strict improvement by a stochastic decision is possible even at length three. For example, in the #repo-file("damping/gain.md#checking-the-difference")[three-flag calculation] the gain over $frac(3 B,ln 2)$ lies between $4.78098 dot 10^(-14)$ and $4.78099 dot 10^(-14)$ ebits per triple. This earlier example uses a weak measurement with both outcomes possible. It does not give the projection in Theorem 2.

Table~#context link(<examples>,str(counter(figure.where(kind:table)).at(<examples>).first())) summarizes further constructions in the accompanying supplement. The proof chapters there specify all the input and reply probabilities. The last column gives a lower bound on $frac(Y-n B,n ln 2)$, the gain in ebits #emph[per flag]. All rows use one actual bit and include both outcomes.

#figure(
 table(columns: (auto,auto,auto), align: (left,right,right),
   rule, table.header([Receiver measurement], [Flags $n$], [Gain per flag (ebits)]), mid,
   [Cubic sign words], [999,424], [$1.47 dot 10^(-21)$],
   [Walsh sign words], [16,777,216], [$1.11 dot 10^(-12)$],
   [Positive quartic odds], [700,000], [$1.19374 dot 10^(-12)$],
   [Positive quartic odds], [2,800,000], [$2.66238 dot 10^(-11)$],
   [Tabulated likelihood], [4,000,000], [$2.44228 dot 10^(-11)$], rule),
 caption:[Additional one-bit protocols. The first two decisions are deterministic. Bounds on the true gains can overlap. The listed lengths are sufficient, with no claim of minimality.],
) <examples>

*Shorter projections.* Form $U_j=f(X_(2j-1))f(X_(2j))$ on successive pairs of flags, with $f$ as in Section~#sec(<triples>). For a list of sign words $c$, compute the sums $sum_j c_j U_j$ and report whether #emph[any] reaches a threshold. Bob never measures which sum passed. Alice's preparation uses the pair marginal of a mixture over these sign words. The #repo-file("damping/sign-words.md")[analysis] bounds both true and false hits using correlations of the sign words and tilted ternary sums. The cubic example uses $1021^4$ directions obtained by polynomial evaluation over $bb(F)_1021$, so its smaller block length still entails a very large measurement.

*Stochastic measurements.* The #repo-file("damping/bank-bit.md")[tabulated example] uses a function of a cyclic sum with a zero rare-outcome probability at one residue. In the two #repo-file("damping/quartic.md")[quartic examples] the odds are a positive polynomial in the cyclic distance, so both outcomes remain possible at every word. Alice uses an additional sign on the common outcome and includes it in her reply. The larger quartic example raises the certified lower bound of the tabulated example by more than 9%. This compares guarantees, without ordering the underlying yields.

*Two controls.* In Theorem 2 the change in mean log box size from omission occurs only on yes. Since the log size can change by at most $n ln(3/2)$, the gain per flag is bounded above by $p_"y" log_2 (3/2)<5.93 dot 10^(-13)$ ebits. Further, for any two fixed balanced reply kernels, interchanging their roles negates the mean log box excess over $n B$. The two assignments together weight each kernel by one on every orientation, and each unconditional mean is $n B$. A rule earning more than $n B$ therefore falls below it on interchange, even using the entire log box size as credit.

The #repo-file("damping/bank-bit.md#what-a-refinement-costs")[refinement test] for the four-million-flag example illustrates a different cost. With both small sides neutral in a two-flag group and both survivors on large sides, there are nine reference-box entries before restrictions. The counts for the three possible product marks are $2,5,2$. Fixing #emph[all other survivor coordinates], reading either laboratory's signed sum leaves at most five entries, or seven if only its cyclic distance is read. The companion proof bounds the exceptional probability and shows that with the stated replies the refined yield falls more than $0.239$ nats per collection below $n B$. This comparison leaves open both optimizing omission on that tilted input and redesigning the protocol for the finer measurement.

== Fixing both decision rules on repetitions <fixing>

One may ask whether randomness in the two measurements can be eliminated by coding over repeated collections. The relevant alphabet constraint differs from the one in Theorem 3.

#result[Proposition 2][Fix any experiment from Section~#sec(<model>) with finite report alphabets. Set $J=I(X;S)$ and $K=I(A;R thin bar.v thin S)$. On $k$ independent copies there are deterministic decisions by both parties with total yield at least
$ k Y - d(k J) - d(k K), quad d(t)=ln(1+frac(t,ln 2))+4ln 2 . $ <det>
The preparation is unchanged. The deterministic outputs can be words of length $k$.]

_Proof._ We use the strong functional representation lemma of Li and El Gamal~#c(17) on the classical law of the labels. For a finite channel of mutual information $t$ it gives a representation of the output as a deterministic function of the input and an independent random seed. The entropy of the output given the seed is at most $t+d(t)$ in nats. The sharper bound in Theorem 8 of Li~#c(18) also permits $d(t)=ln(4+frac(t,ln 2))+0.24 ln 2$.

Use bold symbols for $k$ repetitions. Write $Z=(bold(X),bold(E))$, which determines $bold(A)$, and $F=(bold(S),bold(R))$. Represent Bob's product kernel by a table $U$ independent of $Z$, giving $H(bold(S) thin bar.v thin U)<=k J+d(k J)$. For each possible first word use Alice's #emph[conditional] input distribution given that word. Represent her repeated kernel by another family of tables $V$ independent of $Z,U$. By concavity of $d$, averaging over first words gives
$ H(bold(R) thin bar.v thin bold(S),V)<=k K+d(k K). $
The seeds may be replaced by their finite tables of values. On supported inputs retain only legal outputs and complete unused columns by arbitrary separating choices.

The marginal law of $(Z,F)$ is the desired product law, and the order of decisions gives $I(Z;F)=k(J+K)$. Since $F$ is determined by $Z,U,V$ and $(U,V)$ is independent of $Z$,
$ I(bold(X);U,V thin bar.v thin bold(E),F)
   &<= I(Z;U,V thin bar.v thin F) \
   &= H(F thin bar.v thin U,V)-I(Z;F)
   <= d(k J)+d(k K). $ <tablesidentity>
Subtracting this loss from $k Y$ gives the mean conditional yield over the fixed tables. Choose a pair of tables at least as good as the mean. Implement each decision by one projector per output. No common seed is read or communicated in this protocol. #endproof

The two deductions in Eq.~#er(<det>) vanish per copy as $k$ grows. This does not convert an arbitrary stochastic bit into a deterministic #emph[single bit] at a fixed length. For example, in the tabulated trial $J<0.0041$ nats. The mean conditional report divergence equals $J$ plus the divergence of the marginal report from its reference. The latter contributes to the certified lower bound $Y-n B>0.00006771$ nats. Given the bit there are at most $2 dot 45^(n/2)$ replies including a sign, since each two-flag group uses nine neutral or at most 36 split cut tuples. Thus $K<=n ln 10$ here. At $k=10^6$ the two deductions together cost less than 45 nats, leaving more than 22 nats over the early ceiling on four trillion flags. This is an existence argument for fixed tables, without an efficiency guarantee.

= Discussion <discussion>

The advantage of the nonlinear bit survives optimization of the competing preparation. A linear syndrome may leave a particular loss row intact. For example, take $n=2$, $M=(1,0)$, small sides $\{0\}$ and $\{0,1\}$, and uniform crossing pairs. At loss $(4,4)$ both possible survivors $(0,0)$ and $(0,1)$ have syndrome zero. Theorem 1 concerns the mean yield. Even after allowing a new reply at each syndrome, the value of predicting orientations cannot compensate for the overall loss relative to early choice.

The nonlinear construction exploits correlations from a common latent sign on a rare event. Bob's first report after preparation reveals only the binary decision. No individual group sum or score is recorded. The protocol also communicates the preparation outcome, cuts, survivor sides and recovered losses.

The positive and negative results address different benchmarks. The first is the largest yield when Alice commits to her cuts before receiving information. The second is the slope required to improve triple rail. A positive result at the first benchmark can coexist with a uniform gap at the second. Theorem 3 leaves open whether three outcomes can cross the second threshold and how many flags are needed to beat the first with a deterministic decision. Another question is how much can be gained by using coherent measurements outside the order of Section~#sec(<model>). The results here do not establish an optimal two-way protocol for amplitude damping.

#pagebreak(weak: true)
#heading(numbering: none)[Computational methods and availability] <availability>

The finite inequalities for Theorems 1–3 use integers and rationals with explicit one-sided bounds on transcendental functions. Floating-point searches suggested parameters and witnesses. The proofs require only the inequalities at the specified values. No experimental data are used.

Two companion checks use different arithmetic. For the sign words, 55-digit decimal intervals are rounded outwards, stepping one representable value out on each side of rounded logarithms, exponentials and square roots. For fixed maps, the small example tests entropy identities in floating point with tolerance $10^(-12)$. Its repetition bounds use rational enclosures.

In the #link(project+"/tree/"+version)[versioned supplement]~#c(19), run the following from the root using Python 3.10 or later with assertions enabled. Only the standard library is needed.

#align(center)[#raw("python3 -BS checks/replay.py --paper")]

The driver checks nine SHA-256 digests, runs the programs offline and should end with #emph[All nine paper and companion checks passed.]

#figure(
 table(columns: (1fr,3.8fr), align: left,
  rule, table.header([Result], [Calculation in the supplement]), mid,
  [Theorem 1], [#file("density") handles interval endpoints and tails. #file("line_price") checks $4^5$ lists at each of two junction coefficients.],
  [Theorem 2], [#file("threshold") checks the signed laws, moments, 181 bins, gain and concentration. The option #raw("--groups") prints the data for Table 3.],
  [Theorem 3], [#file("one_bit") checks the three length ranges. Appendices B and C give the counting rules, numerical precision and witnesses.],
  [Section~#sec(<others>)], [#file("sign_words") and #file("quartic") check the additional constructions. #file("bank_steps") and #file("bank_cycle") treat the tabulated likelihood. #file("fixed_maps") checks the information identity on a small ensemble and the finite bounds for repetition.], rule),
 caption:[The nine calculations. For the separate three-flag example run #file("gain").],
) <programs>

#heading(numbering: none)[Author contributions and AI use disclosure] <disclosure>

*Human contribution.* Chris Hadad selected amplitude damping as the physical problem, directed the research program, set the standards for verification and disclosure, commissioned the paper and authorized its initial public posting.

*Use of generative AI.* OpenAI Codex, primarily GPT-6.3 Astra, developed the mathematical arguments and measurement protocols, selected and tested parameters, wrote the verification programs, investigated prior literature, and drafted and typeset the manuscript and this revision. This work included the linear-syndrome converse, the nonlinear construction and the all-length exclusion. GPT-6.2 Sol also helped prepare verification software for the wider project. The #repo-file("AI-ASSISTANCE.md")[AI use record] and #repo-file("PROVENANCE.md")[contribution history] describe the individual calculations.

*Verification and its limits.* Separate AI sessions derived alternative bounds, reconstructed numerical calculations and examined proposed proofs. Some started with the physical question. Others had the construction, proof strategy or numerical witnesses. They tested the finite inequalities and their connection to the physical protocol. Sessions of the same model family can share errors. No independent human verification, external peer review, proof-assistant certification or experimental implementation is claimed.

*Revision history.* Version 1.1 expands the proofs, tables, attribution and literature discussion in the #repo-file("paper/one-bit.pdf")[first version]. The three theorem bounds and verification programs are unchanged.

#pagebreak(weak: true)
#counter(heading).update(0)
#set heading(numbering: "A.1", supplement: [Appendix])

= Arithmetic for the nonlinear construction <appendix-a>

This appendix derives the bounds in Eq.~#er(<numerical>). We need the scores on the selected events, where estimates that hold only before selection can give the wrong sign.

== Overlap of the two signs <ambiguity>

Let $lambda=F_+/(F_+ + F_-)$ on a pair word. Expanding the log of the mixture gives
$ -F ln F=-frac(1,2) sum_(sigma in \{+ #sym.comma -\}) F_sigma ln F_sigma
       +F ln 2-F h(lambda). $
For $0<=u<=1$ one has $h(u)<=2 ln 2 sqrt(u(1-u))$. To prove it put $u=(1+tanh x)/2$ with $x>=0$ by symmetry. Then $cosh(x) h(u)$ has derivative $sinh(x) ln(2 cosh x)-x cosh x<=0$. Indeed, $x coth x-ln(2 cosh x)$ decreases to zero by $tanh x<=x$. Use continuity at the endpoints.

It follows that $F h(lambda)<=(ln 2)sqrt(F_+ F_-)$. By the swap symmetry within a bin, and $sqrt(1-r)<=1-r/2$, the contribution of $-F ln F$ to Eq.~#er(<single>) is bounded below by
$ -bb(E)_0 [bold(1)_(cal(A)_j) F_+ ln F_+] + p_j ln 2
    -(ln 2) bb(E)_0 [bold(1)_(cal(A)_j) product_i (1-t^2 V_i^2/2)]. $ <overlap>
The last term charges for the unresolved sign on the selected histories.

== A tilt of the reference rows <tilt>

For triple $i$ put $Z_i=product_(k=1)^3 f(E_(i k))$ on three neutral cuts and $Z_i=0$ otherwise. Each $E_(i k)$ is a lost site. A nonzero $Z_i$ forces all three survivors onto small sides and then $Z_i=V_i$. In particular $U_i Z_i=0$. Set
$ z=frac(1-w,27), quad gamma=frac(19,100), quad
  y=frac(gamma (sum_i Z_i)^2,m z), quad phi=y-frac(y^81,81!). $ <tiltformula>
This is a function of a reference row, invariant under the swap. It requires no measurement of the losses.

Write $P_80$ for the exponential series through degree 80. Integrating $1-(ln P_80)'=frac(y^80,80! P_80 (y))$ from zero gives $exp(phi)<=P_80 (y)$. Under $B_0$, $Z_i$ has mass $z/2$ at each sign since the three lost marks must all be nonzero. An upper bound for the moment-generating series of their sum under $P_0$, coefficient by coefficient, is $exp(ceil(m z)(cosh u-1))$. This follows from $1+a<=exp(a)$ coefficientwise for a series $a$ with nonnegative coefficients and zero constant.

Now use the density $F_+$ on $P_0$ and condition on the #emph[entire] vector of the $U_i$. Write $a_v$ for the one-triple probability of $U=v$ under this density, the same as under $B_+$ by the pair identity. At zeros of the vector the $Z_i$ are conditionally independent with probabilities $frac(z(1±t),2a_0)$ at $±1$. Elsewhere they vanish. The moment-generating series of their sum is therefore bounded coefficientwise by
$ exp(ceil(frac(m z,a_0))(cosh u-1)+ceil(frac(m z t,a_0)) sinh u). $
Both terms in the exponent have nonnegative coefficients. The bound holds even when there are fewer than $m$ opportunities to see a mark.

For $exp(A(cosh u-1)+B' sinh u)$ let $R_j$ denote its $j$th derivative at zero. Differentiation gives
$ R_0=1, quad R_j=sum_(i=1)^j binom(j-1,i-1)R_(j-i) c_i, quad
   c_i=cases(A & quad i " even", B' & quad i " odd"). $ <moments>
With the first pair of coefficients $(ceil(m z),0)$ this gives
$ N=bb(E)_0 exp(phi)<=N_* = sum_(k=0)^80 frac((gamma/(m z))^k R_(2k),k!) < 1.3 . $
With the second pair, $tau=frac((gamma/(m z))^81 R_162,81!) < 10^(-15)$ bounds the conditional mean of $frac(y^81,81!)$. This conditional control allows a deduction of $tau p_j$ in each bin even after selection.

== Reduction to four polynomial powers <powers>

Define the two coefficient arrays
$ A_l (s)&=[x^s](sum_(v=-1)^1 a_v x^v)^l, \
  M_l (s)&=[x^s](sum_(v=-1)^1 b_v x^v)^l, quad
  b_v=bb(E)_(B_0)[bold(1)_(U=v) (1-t^2 V^2/2)]. $ <coefarrays>
The second array has total mass at most one. With $L_1$ the log box size on one triple, put
$ d_v=bb(E)_(B_0)[bold(1)_(U=v) (1+t V)(L_1-ln(1+t V))]
        -bb(E)_(B_+) [bold(1)_(U=v) L_1]. $ <stepscore>
The constant $3 ln 2$ in $L_1$ cancels at every $v$ by the pair identity. The rest is the number of large survivor sides times $ln(3/2)$. Neutral permutations and even numbers of mark swaps preserve these quantities. Thus it suffices to use one neutral cut triple and one split triple of each sign, with their respective masses in Eq.~#er(<laws>). For each enumerate $6^3 dot 2^3=1728$ equally likely choices of pairs and orientations.

At each integer $s$ form
$ T(s)&=m sum_(v=-1)^1 d_v A_(m-1) (s-v)
         +(ln 2-ln N_*-tau) A_m (s) -(ln 2)M_m (s) \
    &quad +gamma [A_(m-1) (s)+(m-1)z t^2 A_(m-2) (s)]. $ <score>
Here the first term singles out one triple in each log sum. The last line expands the square in $y$. Under the density $F_+$ the first two moments of a single $Z_i$ are $z t,z$, and every nonzero factor forces $U_i=0$. This gives the diagonal and off-diagonal terms shown.

For $J_j=\{s:floor((abs(s)+250)/500)=j\}$ we obtain
$ p_j=sum_(s in J_j)A_m (s), quad W_j>=sum_(s in J_j) T(s). $ <groupbound>
The swap yielding Eq.~#er(<overlap>) and the use of $F_+$ in the tilt term require combining #emph[both] signs of the sum. Equation~#er(<groupbound>) is a statement about bins.

== Directed evaluation <rounded>

We give details of the finite calculation in #file("threshold"). Use exact rationals and outward bounds on the grid with denominator $Q=10^52$. Reduce positive logarithm arguments by reciprocation and powers of two to $1<=r<=2$. For $x=(r-1)/(r+1)$ use
$ 0<=ln r-2 sum_(k=0)^60 frac(x^(2k+1),2k+1)
     <=frac(2x^123,123(1-x^2)). $ <oddlog>
The bound sums a geometric series for the omitted powers. Reverse endpoints on negation. Round the $d_v$ down after summing and multiply by the upper probability endpoint when a lower coefficient is negative.

For $P_j=[x^j](a/x+b+c x)^l$, differentiation gives the positive-index ratios
$ r_j=frac(P_j,P_(j-1))=frac((l-j+1)c,j b+(l+j+1)a r_(j+1)). $
Start at $j=190 thin 000$ with lower bound zero and upper bound obtained by dropping the last denominator term. Recurse downwards with reversed endpoints in the denominator. Multiply the resulting intervals from the center outwards for $P_j/P_0$, also exchanging $a,c$ for the negative indices.

Normalize using all ratios through $C=168 thin 000$ on each side. To bound each missing tail under the normalized law, put $r=1001/1000$ and $g_±=(a r^(∓1)+b+c r^(±1))/(a+b+c)$. In the four powers the calculation checks
$ l(g_±-1)-C dot 0.0009995 < -112 . $
Indeed the log of each tail probability is at most $l ln g_±-C ln r$, and $ln r>=0.001-0.001^2/2$. The combined tail is less than $2(3/8)^112<10^(-46)$. Multiply lower normalized probabilities by $1-10^(-46)$. For the overlap only an upper bound is needed. Restore its mass $(a+b+c)^l$ by repeated squaring rounded up. The retained scores $0<=j<=180$ end at $abs(s)=90 thin 249$. Larger magnitudes give no in the measurement.

Sum the bounds for Eq.~#er(<groupbound>) using the $Q^2$ denominator for products. Convolve twelve copies of the nonnegative probability table, rounding outwards after each step and accumulating every index at least 676 at that final index. A thirteenth convolution bounds $p_"y"$ from below and above. Write $q$ for its upper endpoint. Add $6p_j$ to each $W_j$ using lower bounds. The resulting lower table is nonnegative in every bin, so it can be combined with the lower twelve-group table. Multiply by thirteen and subtract $13 dot 6q$. Finally,
$ -h(p_"y")>=p_"y" ln p_"y"-p_"y">=q ln q-q , $
since the last function is decreasing up to one. This gives the two probability endpoints and the lower gain in Eq.~#er(<numerical>).

= Finite bounds for binary reports <appendix-b>

For each pair of hypothetical replies and each $3<=n<=25$ we give a lower bound on $cal(L)$ in Eq.~#er(<cost>) exceeding $n/1250$. The families below successively treat the patterns left over from the previous bound. All the tests are inequalities for #emph[every] choice of the pre-report laws in Eq.~#er(<prelaw>). In particular, no discretization of an unknown probability distribution is used.

== Prices determined by box volumes <layers-b>

Assign each box $B$ a level $0<=t_B<1$, distinct from its cell probability factor $t$ in Eq.~#er(<cell>). If $B_s (x)$ denotes the box of reply $s$ containing $x$, use the common price
$ w(x)=1-min(t_(B_0 (x)),t_(B_1 (x))). $
To upper bound the logarithmic subtraction for a box, decrease all its prices to $1-t_B$ and combine the groups using concavity and homogeneity in Eq.~#er(<function>). With $lambda=V/D$ the resulting bound is $[ln F(1,lambda,1-t_B)]_+$. At $lambda<1$ it vanishes whenever
$ t_B<=min(1,1-frac(1+ln lambda,lambda)), $ <free>
by the exponential branch of $F$. For $lambda>=1$ charge at most $-ln(1-t_B)$, using $F(p,a,w)<=p/w$. Call these two kinds of boxes small and large.

Take $G=65 thin 536$. In each layer $j=1,dots,G-1$ select a set of boxes from each reply. A small box is eligible up to the integer part of $G$ times the right side of Eq.~#er(<free>). A large box may be selected in any layer. A box selected $k$ times receives level $k/G$. On a word the smaller level is at least the number of simultaneous selections divided by $G$. For a large box, integrating $1/(1-t)$ up to $k/G$ with right endpoints gives an upper bound on the charge of $sum_(j=1)^k 1/(G-j)$. Moving to the actual $k$ selected indices only increases this upper bound. Thus nesting is unnecessary.

If $m$ words are covered in both replies and $c$ large boxes are selected in total, layer $j$ contributes at least
$ frac(m,5^n G)-frac(c,2^n (G-j)). $ <layerprice>
For fixed selections on an interval $(a,b]$ and $m>0$, sum from $a+1$ through
$ min(b,floor(G-frac(G c 5^n,2^n m))). $
Round each $1/(G-j)$ up to a multiple of $10^(-18)$ and use zero if this sum is negative or empty. For $m<=0$ use zero. Skipping any such interval is feasible. All resulting sums are integer multiples of $1/(10^n G dot 10^18)$.

== Enumeration and counts <counts-b>

*Marginal counts.* By exchange take $0<=i<=j<=n$ singleton cuts in the respective replies. In the first reply the volume $4^(i-a) 2^b 3^(n-i-b)$ occurs with multiplicity $binom(i,a)binom(n-i,b)$ for $0<=a<=i$, $0<=b<=n-i$, adding multiplicities in case of equality. Use the same formula with $j$ in the second. Select all eligible small boxes. Select large ones through layer $floor(G(1-1/lambda))$. Split at all selection changes. In Eq.~#er(<layerprice>) use as $m$ the sum of both selected volumes minus $5^n$, a lower bound on the intersection. A strict pass settles all reply pairs with these counts.

*Joint counts.* For each remaining $(i,j)$ record at each position the two smaller side sizes $a,b$ and their intersection size $h$. The following digits specify all possibilities, up to relabeling of sites.
#figure(
 table(columns: 10, align: center, inset:(x:4pt,y:3pt),
  rule, table.header([Digit], [0],[1],[2],[3],[4],[5],[6],[7],[8]), mid,
  [$a$], [1],[1],[1],[1],[2],[2],[2],[2],[2],
  [$b$], [1],[1],[2],[2],[1],[1],[2],[2],[2],
  [$h$], [0],[1],[0],[1],[0],[1],[0],[1],[2], rule),
 caption:[Local intersection types for the two replies. Each digit describes one position.],
) <types>

For $max(0,i+j-n)<=k<=i$ singleton positions in common, enumerate all nondecreasing strings within the four successive digit blocks $01$, $23$, $45$, $678$ with lengths $k,i-k,j-k,n-i-j+k$. This uses only permutations of the positions. At each digit, membership in neither, just the first, just the second or both small sides has counts $5-a-b+h,a-h,b-h,h$. Multiply across positions, keeping both box volumes as indices. The resulting table counts all $5^n$ words.

Split the layers at changes of the eligible small boxes, selecting all of them. For each interval try every upper tail of the large volumes independently on each reply, including the empty tail. Sum the simultaneous word counts from the joint table and the paid multiplicities from the marginal counts. Use the largest interval bound from Eq.~#er(<layerprice>). Intervals above the last free layer can be skipped. The calculation may stop once its integer score is at least $1.02$ times the least integer strictly exceeding $n/1250$ in the stated units. Unused layers give zero.

*Additional selections.* For the twelve patterns in Appendix C, group equal digits in ascending order. For each run of length $r$ record the count $u in \{0,dots,r\}$ of small sides in a box. Index the vectors of these counts from zero in lexicographic order, last coordinate fastest. A box class has multiplicity $product binom(r,u)$ and volume $product a^u (5-a)^(r-u)$, since $a=b$ in these patterns. To count the joint words for vectors $(u)$ and $(v)$, multiply over runs the coefficients
$ [X^u Y^v](5-a-b+h+(a-h)X+(b-h)Y+h X Y)^r . $
For each interval $(a',b']$ of constant free selection use the sixteen subintervals with endpoints $a'+floor((b'-a')l/16)$ for $0<=l<=16$. In each subinterval, try zero and every listed integer mask. Bit $j$, counting from the least significant bit at zero, selects class $j$ if large. Use the same mask on both replies and retain all eligible small boxes. Take the largest bound for each subinterval and sum. The masks need only witness the claimed inequality.

== Prices on whole words for two four-flag patterns <four-b>

For $6667$ and $6668$ let $x,y$ count memberships in the two small sides over the first three positions. At the fourth, let $d',e'$ be zero on a small side and one on a large side. If the final intersection is $h$, the number of words of type $g=(x,y,d',e')$ is
$ M_g=binom(3,x)binom(3-x,y) 2^(x+y) L_(d' e'), quad
    L=mat(h,2-h;2-h,1+h). $ <countfour>
Omit zero counts. Index the prices by the lexicographically earlier of $g$ and $(y,x,e',d')$, in increasing order without repetitions. Divide the entries in Appendix C by $1000$. The uniform mean in Eq.~#er(<prices>) is $frac(1,625) sum_g M_g w_g$.

A specified first-reply box with $x,d'$ has groups indexed by $y,e'$ in increasing lexicographic order. Each group contains $frac(M_g,binom(3,x))$ words by symmetry of the first three positions, so its argument $a$ in $F$ is $frac(16 M_g,625 binom(3,x))$. Its mass is unknown. To bound $F$ from above as a function of that mass, take the tangent at $p$ from the row $(x,d')$ in Appendix C, dividing by $10 thin 000$. On the linear branch the intercept and slope are zero and $1/w$. On the other branch put $z=1-w a/p$. The intercept and slope are
$ a z exp z, quad frac(a(1-z)exp z,p). $ <tangent>
Both are nonnegative. Use the exponential series through degree fourteen plus $3/15!$ for $0<=z<=1$. An upper bound $f$ on the sum in a box is the sum of the intercepts plus the largest slope, since the unknown masses sum to one. Subtract $binom(3,x)[f-1]_+/8$ for each $(x,d')$, using $ln f<=f-1$ and exchange of replies. After division by four the two bounds on $cal(L)$ per flag exceed $0.002275$ and $0.002983$ nats, respectively.

== A marginal shared by several boxes <singleton-b>

The remaining 35 patterns have $3<=n<=5$ and consist of digit 0 or 4 followed by digits in $678$. At digit 0 the two cuts isolate different sites. Distinguish both sites, each of which belongs to the side of size $b=4$ in the opposite reply. At digit 4 distinguish only the isolated site, on the side of size $b=3$ in the opposite reply. Give words containing a distinguished site in this position price $w=7/8$ and all others price one. The gain in $1-bb(E)_"unif" w$ is $(1-w)/5$ per distinguished site.

Fix one such site $z$ in position $l$ and let $s$ denote the #emph[opposite] reply. Conditional on this reply in the hypothetical experiment and the side of size $b$, the probability that $X_l=z$ is
$ p_z=sum_(a\:z in a_l) pi_(s,r_s) (a). $ <markedsite>
Indeed, once the side is fixed each pair has just one endpoint there. Before fixing the side the survivor probability is $p_z/2$. Equation~#er(<prelaw>) makes $p_z$ the same for all choices of the #emph[other] sides, even for correlated pairs.

Let $a_i=frac(2^(n-1-i)3^i,D)$ and $m_i=binom(n-1,i)$ for $i=0,dots,n-1$. Group the other $b-1$ sites on the opposite side together. The subtraction in Eq.~#er(<prices>) for this distinguished site, including both the singleton and the opposite side, is at most
$ frac(1,d) sum_i m_i ([F(1,a_i,w)-1]_+
    +[F(p_z,a_i,w)+F(1-p_z,(b-1)a_i,1)-1]_+). $ <named>
This uses $ln f<=f-1$. At digit 0 the two sites affect disjoint boxes in each reply. In all untouched boxes the subtraction is zero.

The expression inside the second positive part is nondecreasing in $i$, since $F$ is nondecreasing in its second argument. Its positive indices form a tail. For each possible initial index $k$, sum over $i>=k$ the weighted tangent bounds to the two functions of $p_z$, using the listed point $p$ and its complement, respectively. The resulting affine function is largest at zero or one. Take the largest of these bounds over all tails, including zero for the empty tail. For the first term of Eq.~#er(<named>) the evaluation point is one. On the exponential branch the tangent at $p$ evaluated at $y$ has multiplier $1+(y-p)w a/p^2>=0$. Use the Taylor polynomial through degree twelve plus $2z^13/13!$ for $exp z$ on the unit interval, bounding the tail by a geometric series. These upper bounds remain valid at both endpoints of the mass interval.

== Precision and coverage <coverage>

For $1<=r<=3$ put $z=(r-1)/(r+1)$. Use the lower bound
$ ell(r)=frac(2,10^24) sum_(k=0)^29 floor(frac(10^24 z^(2k+1),2k+1)) . $
The error is at most $60 dot 10^(-24)+8/(3 dot 61 dot 2^61)<10^(-16)$ by $z<=1/2$. Write $u(r)=ell(r)+10^(-16)$. In Eq.~#er(<free>) use $ell(1/lambda)$ for $1/lambda<=3$, and all used layers for $1/lambda>3$ since $e<3$. For Eq.~#er(<quota>) take $u(r)$ at $r>=1$ and $-ell(1/r)$ below one. The same enclosures give the endpoint comparisons at $n=1,2$, the variance estimates and the rate conversions. In particular $frac(ell(3),3u(2))>0.52832083$.

#figure(
 table(columns: (auto,auto,auto,auto,auto,auto,auto,auto), align: right,
   inset:(x:4pt,y:3.5pt),
   rule, table.header([$n$], [Pairs], [Settled], [Patterns], [Masks], [Words], [Sites], [Minimum]), mid,
   [3–5],[46],[31],[295],[0],[2],[35],[803939],
   [6–11],[308],[289],[1495],[12],[0],[0],[800872],
   [12–25],[2912],[2895],[3446],[0],[0],[0],[808738], mid,
   [Total],[3266],[3215],[5236],[12],[2],[35],[800872], rule),
 caption:[Counts from #file("one_bit"). Pairs count the possible singleton counts $(i,j)$ and settled counts those handled by the marginal bound. Patterns count joint tests, including all three special treatments. The last column rounds the least proved deficit per flag down in units of $10^(-9)$ nats.],
) <cases-b>

The ordinary joint count suffices in $5187$ of $5236$ patterns tested. The other 49 use the three refinements above. The minimum in Eq.~#er(<quota>) for lengths 26 through 109 rounds down to $800781$ in the same units. All bounds exceed the required $800000$.

= Numerical witnesses for Appendix B <appendix-c>

The following tables give all the extra selections, prices and points used by #file("one_bit"). Only the local patterns matter. Leading zeros in a pattern denote positions of type 0 and must be retained. The integers in the second column below are independent choices of mask. A line break within a cell continues the list.

#figure(
  {
   set text(size:10pt)
   set par(leading:.49em,justify:false)
   table(columns:(auto,auto),align:(left,left),inset:(x:6pt,y:4.5pt),
   rule, table.header([Pattern],[Candidate masks in decimal]), mid,
   [666668], [4095  3971  3584  2048],
   [0666668], [16777215  16772695  16748119  16748035  16746496  16648192 \ 16646144],
   [0666677], [1073741823  1073703679  1073375999  1073375235  1073364993 \ 1073364992  1070612480  1070596096],
   [0666678], [1099511627775  1099510486367  1099487417695  1099487412235 \ 1099486986240  1099109498880  1099108974592],
   [0666688], [1073741823  1073703647  1073703503  1073375823  1073375311 \ 1073365065  1073364992  1070612480  1070596096],
   [0666777], [4294967295  4294892415  4293712767  4293707777  4293689344 \ 4274552832  4274520064],
   [0666778], [21847  283991  292831  292863  17070079],
   [6666678], [16771119  16678914  16678912  15204352],
   [6666688], [261431  261383  256006  256000  212992],
   [666666688], [16771135  16728071  16728064  16384000],
   [666666778], [4398027768575  4396846940171  4396846940160  4321273970688],
   [66666666788], [6  7  23  55  63  319  447  17104895  19202047  19791871],
   rule)
  },
  caption:[The twelve extra selections for the joint count. For each subinterval, compare the listed choices with the empty mask. A set bit can select only a large box. The masks need no rescaling.],
) <extra>

The remaining tables specify the prices on words and the points at which to take supporting lines. For a group with a given price these points can be chosen independently. They need not be a probability vector. Each tangent bounds the contribution for all possible values of the corresponding mass, including zero.

#figure(
 {
  set text(size:10pt)
  set par(leading:.5em,justify:false)
  table(columns:(auto,auto),align:left,inset:(x:6pt,y:4pt),
   rule, table.header([Pattern], [Prices multiplied by $1000$]), mid,
   [6667], [1005  998  782  1005  1005  782  902  997  1005  782  782 \ 1001  997  782  782  1176  1052  1052  747  1132  902  1052],
   [6668], [927  977  927  977  926  977  927  977  1274  1003  806  1007],
   rule)
 },
 caption:[Whole-word prices in the order specified below Eq.~#er(<countfour>). Exchange of the two replies gives 22 price classes for 6667 and 12 for 6668. Some prices exceed one.],
) <scores>

#figure(
 {
  set text(size:10pt)
  table(columns:(auto,auto,auto),align:(center,left,left),inset:(x:7pt,y:4pt),
   rule, table.header([$(x,d')$], [Pattern 6667], [Pattern 6668]), mid,
   [$(0,0)$], [234  257  0  0  3088  2303  2059  2059], [474  37  5693  3795],
   [$(0,1)$], [0  400  0  0  2105  2689  1602  3204], [370  2222  4444  2963],
   [$(1,0)$], [596  570  1776  2396  2255  2407], [1258  3861  4880],
   [$(1,1)$], [538  1067  1100  2581  2133  2581], [1545  6184  2270],
   [$(2,0)$], [1758  1627  3205  3410], [3433  6567],
   [$(2,1)$], [1152  2212  2011  4625], [3328  6672],
   [$(3,0)$], [5240  4760], [10000],
   [$(3,1)$], [3507  6493], [10000],
   rule)
 },
 caption:[Points multiplied by $10 thin 000$ for the two four-flag patterns. Within each row use increasing $(y,e')$, omitting groups of zero size. An entry of zero uses the linear branch in Eq.~#er(<function>).],
) <points>

#figure(
 table(columns:(auto,auto,auto),align:(center,left,left),inset:(x:8pt,y:4pt),
   rule, table.header([$n$], [Opposite side $b=3$], [Opposite side $b=4$]), mid,
   [3], [3735  4065  5716], [3507  4065  5716],
   [4], [3623  3720  4774  6860], [3248  3640  4774  6860],
   [5], [3653  3686  4079  5667  8232], [3256  3352  4079  5667  8232],
   rule),
 caption:[Points multiplied by $10 thin 000$ for the nonempty tails in Eq.~#er(<named>), from initial index $0$ to $n-1$. The empty tail has value zero.],
) <anchors>

#heading(numbering: none)[References] <references>
#set text(size: 10.3pt, hyphenate: false)
#set par(leading: .51em, first-line-indent: 0pt, justify: false)
#let refitem(i, by, title, url, detail) = block(breakable:false, above:5.4pt, below:5.4pt)[
  #grid(columns:(1.95em,1fr),column-gutter: .7em,align:(right,left),
    [\[#i\]], [#by, #link(url)[#title], #detail])
]
#let arx(id) = "https://arxiv.org/abs/" + id
#let pdf(id, page) = "https://arxiv.org/pdf/" + id + "#page=" + str(page)
#refitem(1, [D. Abdelhadi, T. Jochym-O’Connor, V. Siddhu and J. Smolin],
  [Adaptive channel reshaping for improved entanglement distillation],
  arx("2410.22295v2"), [_Phys. Rev. Research_ *8*, 013018 (2026). See arXiv:2410.22295v2, Secs. 2.2–2.4.]) <r1>
#refitem(2, [S. Pirandola],
  [Improved two-way capacity upper bounds for amplitude-damping channels],
  "https://arxiv.org/html/2611.29650v2#S6", [arXiv:2611.29650v2 (2026), Sec. VI and Appendix I.]) <r2>
#refitem(3, [M. Czechlewski, A. Grudka, S. Ishizaka and A. Wójcik],
  [Entanglement purification protocol for a mixture of a pure entangled state and a pure product state],
  arx("0811.4046v2"), [_Phys. Rev. A_ *80*, 014303 (2009).]) <r3>
#refitem(4, [J. Li, W. Xie, J. Wu, H. Chen and X.-Y. Li],
  [Entanglement theory without magic],
  pdf("2608.18440v3",2), [arXiv:2608.18440v3 (2026), Theorem 1 and Eqs. (3)–(8).]) <r4>
#refitem(5, [R. Matsumoto],
  [Conversion of a general quantum stabilizer code to an entanglement distillation protocol],
  arx("quant-ph/0209091v4"), [_J. Phys. A: Math. Gen._ *36*, 8113–8127 (2003).]) <r5>
#refitem(6, [E. Chitambar, D. Leung, L. Mančinska, M. Ozols and A. Winter],
  [Everything you always wanted to know about LOCC (but were afraid to ask)],
  arx("1210.4583v2"), [_Commun. Math. Phys._ *328*, 303–326 (2014).]) <r6>
#refitem(7, [C. H. Bennett, H. J. Bernstein, S. Popescu and B. Schumacher],
  [Concentrating partial entanglement by local operations],
  arx("quant-ph/9511030v1"), [_Phys. Rev. A_ *53*, 2046–2052 (1996).]) <r7>
#refitem(8, [G. Lindblad],
  [Completely positive maps and entropy inequalities],
  "https://link.springer.com/article/10.1007/BF01609396",
  [_Commun. Math. Phys._ *40*, 147–151 (1975).]) <r8>
#refitem(9, [F. Leditzky, N. Datta and G. Smith],
  [Useful states and entanglement distillation],
  pdf("1701.03081v4",21), [_IEEE Trans. Inf. Theory_ *64*, 4689–4708 (2018). See arXiv:1701.03081v4, Theorem 3.7.]) <r9>
#refitem(10, [J. Edmonds],
  [Minimum partition of a matroid into independent subsets],
  "https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p67_A1b.pdf",
  [_J. Res. Natl. Bur. Stand. B_ *69B*, 67–72 (1965), Theorem 1.]) <r10>
#refitem(11, [K. Devriendt and R. Mulas],
  [Uniform density in matroids, matrices and graphs],
  "https://ajc.maths.uq.edu.au/pdf/94/ajc_v94_p145.pdf",
  [_Australas. J. Combin._ *94*, 145–176 (2026). See #link(arx("2306.15267v3"))[arXiv:2306.15267v3], Theorem 1.1.]) <r11>
#refitem(12, [E. Abbe, J. Li and M. Madiman],
  [Entropies of weighted sums in cyclic groups and an application to polar codes],
  arx("1512.00135v4"), [_Entropy_ *19*, 235 (2017).]) <r12>
#refitem(13, [M. Madiman, L. Wang and J. O. Woo],
  [Entropy inequalities for sums in prime cyclic groups],
  arx("1710.00812v4"), [_SIAM J. Discrete Math._ *35*, 1628–1649 (2021).]) <r13>
#refitem(14, [W. Hoeffding],
  [Probability inequalities for sums of bounded random variables],
  "https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf#page=5",
  [_J. Amer. Statist. Assoc._ *58*, 13–30 (1963), Theorem 2.]) <r14>
#refitem(15, [M. A. Nielsen],
  [Conditions for a class of entanglement transformations],
  arx("quant-ph/9811053v2"), [_Phys. Rev. Lett._ *83*, 436–439 (1999), Theorem 1.]) <r15>
#refitem(16, [I. Issa, A. B. Wagner and S. Kamath],
  [An operational approach to information leakage],
  pdf("1807.07878v1",7), [_IEEE Trans. Inf. Theory_ *66*, 1625–1657 (2020). See arXiv:1807.07878v1, Theorem 1.]) <r16>
#refitem(17, [C. T. Li and A. El Gamal],
  [Strong functional representation lemma and applications to coding theorems],
  pdf("1701.02827v4",2), [_IEEE Trans. Inf. Theory_ *64*, 6967–6978 (2018). See arXiv:1701.02827v4, Theorem 1 and Eq. (2).]) <r17>
#refitem(18, [C. T. Li],
  [The optimal constant for one-shot channel simulation and strong functional representation lemma],
  pdf("2611.13397v1",7), [arXiv:2611.13397v1 (2026), Theorem 8.]) <r18>
#refitem(19, [Two-way quantum communication project],
  [Computational supplement to “One nonlinear bit versus complete linear reports in entanglement distillation”],
  project + "/tree/" + version, [GitHub (16 December 2026), revision #raw(version).]) <r19>
