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
  #text(size: 10.5pt)[19 December 2026 #h(.75em) (revised preprint, version 6.0)]
]
#v(4pt)
#block(inset: (x: 1.8em), width: 100%)[
  #set text(size: 10.1pt)
  #set par(leading: .52em, justify: true)
  #align(center)[*Abstract*]
  We study five-site blocks in which one of two excitations survives amplitude damping. The receiver measures the word of surviving sites with one diagonal instrument. The sender then announces cuts separating the sites in each occupied pair. Choosing the cuts first gives at most $n B$ nats on $n$ blocks, with $B=frac(1,2)ln 6$. Measuring a complete linear syndrome of rank $r$ over $bb(F)_5$ leaves at most $n B-0.18r$ nats for any joint preparation. One deterministic nonlinear bit yields more than $n B+1.08 dot 10^(-13)$ nats at $n=93 thin 600 thin 000 thin 000$. We give finite certificates. On four blocks a fourth answer can improve the optimum on a fixed input by exactly $1/8$ ebit. We exclude a tie with the leading high-loss coefficient of triple rail in both channel constructions for at most four stochastic first answers at every length. Through six blocks the exclusion allows any finite first alphabet. Both bounds hold for arbitrary joint preparations. At four blocks a complete unordered list of diagonal product operators with separating cuts exceeds the target. We have no implementation of that list by local operations and classical communication.

]

= Introduction <intro>

A classical message can help the other laboratory choose a measurement. Producing that message can also destroy the entanglement one hopes to keep. In particular, measuring a complete label and then announcing one bit of it can leave less entanglement than measuring that bit directly. We ask whether this distinction persists after optimizing the input and the response to the message.

Consider three equally weighted Schmidt terms with survivor labels $0,1,2$. Testing only whether the label is $2$ preserves a two-dimensional maximally entangled state with probability two thirds, for a mean of $frac(2,3) ln 2$ nats. Reading the entire label leaves a product state in every branch. Erasing part of that record afterward cannot restore the coherence. Such a row occurs in our experiment for the uniform distribution on the pairs $\{0,4\},\{1,4\},\{2,4\}$ and loss $4$. This example compares two measurements on one row. The question about the optimal rate requires accounting for every loss and every answer.

Our setting comes from the weight-two encoding of Abdelhadi, Jochym-O'Connor, Siddhu and Smolin~#c(1). The count of surviving excitations is measured first. From each block with one survivor, the sender, Alice, retains a coherent label of the occupied pair. The receiver, Bob, holds one endpoint, and an inaccessible environment holds the other. Bob reports a function, possibly stochastic, of the full word of survivors. Alice then specifies a bipartition at each position, separating the endpoints of her pair. The same reply rule has to apply to both orientations of a pair when the report is fixed.

== Main results

Let $B=frac(1,2) ln 6$. Alice can attain $B$ nats per saved block by using a fixed cut of sizes two and three and preparing uniform crossing pairs. This is also the optimum over all joint preparations if she chooses the cuts before Bob reports. We compare this #emph[global] optimum with the higher target of three rails. In the ordered protocols Alice may wait for Bob's report and may use a joint stochastic reply.

+ *Complete linear reports.* For any fixed numbering of the five sites at each position, announcing all the outputs of a linear map over $bb(F)_5$ costs at least $0.18$ nats per unit of rank relative to the early optimum (Theorem 1). A syndrome can reduce the set of compatible survivors and also tell Alice which endpoint is more likely to survive. We bound both effects on the same columns of the map.
+ *A deterministic bit.* One nonlinear two-outcome projection beats the early optimum (Theorem 2). The input correlates the pairs within each of thirteen groups. Bob tests a single condition on the group sums, without observing the sums individually. The proof includes the complementary outcome, whose probability exceeds $1-1.014 dot 10^(-12)$. The certified gain is a lower bound for the entire collection of blocks. The scale makes this an existence result.
+ *All binary reports.* For every length and every joint pair law the yield per block is strictly below $ln(5/2)-1/1250$ nats (Theorem 3). Even a noisy measurement with two outcomes therefore falls short of the high-loss target defined in Section~#sec(<rates>). The proof relies on the two likelihoods adding to one on the same survivor words, including words outside the support of the chosen input.
+ *Three answers.* Every stochastic report with at most three values also falls strictly short of the triple-rail target (Theorem 4). This requires the different assignments of survivor and loss to be compatible with a common law on pairs. On a fixed input a third answer can still have value, as the example in Section~#sec(<biased>) illustrates.
+ *Four answers and six flags.* On four flags the ordered class falls short even though a complete diagonal product instrument with separating cuts can beat the target (Theorem 5). A fourth answer can strictly improve the optimum on a fixed input (Proposition 3). Even with the preparation free, four answers fall short at every length. A leading tie requires at least seven flags and at least five answers (Theorem 6).

The first two results separate an actual syndrome measurement from a coherent computation of a function of that syndrome. Indeed, the identity map is linear and any binary decision is a function of its output. The comparison concerns which result is measured. It imposes no restriction on the intermediate arithmetic of a reversible implementation.

== Relation to earlier work

Abdelhadi et al.~#c(1) study channel reshaping by encoding into sectors of fixed excitation number. Their three-site, weight-one protocol gives the benchmark used here. Pirandola~#c(2) reduces the ordinary two-way capacity of the amplitude-damping channel to a distillation problem for identically prepared two-qubit probes. He obtains the capacity under separable operations and under operations that completely preserve positivity of the partial transpose. Singh and Wilde~#c(21) give an optimized-probe formula for finite-dimensional memoryless channels. Pirandola, Barber, Banchi and Spedalieri~#c(26) treat bosonic channels under an energy constraint. The probe reduction still leaves a distillation problem on arbitrarily many outputs. Our bounds concern a particular order of local operations and classical communication (LOCC) after a count measurement. We do not determine the unrestricted two-way capacity.

Weight projections and conditional processing already occur in the purification protocol of Czechlewski et al.~#c(3). Li et al.~#c(4) give a two-qutrit example in which projection onto two labels preserves a Bell component. They separate LOCC from local stabilizer operations with classical communication. Liu, Yu and Qiao~#c(27) show how much two-way distillable entanglement can be lost on discarding one classical bit. Our comparison of a fine measurement with a coherent merger also changes the state before discarding any record. Theorem 1 below restricts a single report in a different experiment. It permits joint stochastic cuts and unrestricted terminal LOCC. In particular it gives no converse for all stabilizer distillation protocols~#c(5).

The distinction between separable operations and LOCC~#c(6,25) matters already for three saved blocks. A complete separable instrument can clear the high-loss target (Section~#sec(<lengths>)). An earlier bound in this project excludes a tie at that length for every finite report alphabet in our order (Section~#sec(<discussion>)).

Our four-flag proof bounds a quantity on two lists of local weights by a function concave in each list separately. Related envelope arguments occur in interactive coding and communication complexity~#c(22,23). Our terminal requirement is to pay the weighted row entropy on a matched table. This requires control even of mismatches at which the physical probability is zero. The four-answer example uses the classical ternary tetracode~#c(24). The optimization concerns the information read from it and the response that it makes possible.

The first four sections give the physical model and the results on linear reports and one bit. Section~#sec(<limit>) treats the high-loss target. For Theorem 4, @four-route maps the lengths to Appendices D–H. For Theorems 5 and 6 the guide below gives entry points by length. The #link(<availability>)[reproducibility statement] identifies the executable checks.

#let pg(loc) = context link(loc, str(counter(page).at(loc).first()))
#block(breakable:false,above:12pt,below:0pt)[
  #text(weight:"bold",size:12pt)[Reading guide]
  #v(3pt)
  #set text(size:10pt)
  #set par(leading:.48em,first-line-indent:0pt,justify:false)
  The main arguments come first. The right column points to the detailed comparisons and finite certificates. Select any page number to go there.
  #v(3pt)
  #table(
    columns:(1fr,auto,auto),align:(left,right,right),inset:(x:5pt,y:4pt),
    rule,table.header([Question],[Argument],[Details]),mid,
    [What is measured and what may be distilled?], [#pg(<model>)], [#pg(<rates>)],
    [How does reporting a linear syndrome cost entanglement?], [#pg(<linear>)],[#pg(<junction>)],
    [Why can one nonlinear bit help?], [#pg(<construction>)],[#pg(<appendix-a>)],
    [How far is any bit from the leading target?], [#pg(<limit>)],[#pg(<appendix-b>), #pg(<appendix-c>)],
    [What rules out three answers at every length?],[#pg(<three>)],[#pg(<app-d>)–#pg(<app-h>)],
    mid,
    [Can an arbitrary report win on four flags?],[#pg(<new-four>)],[#pg(<app-i>)],
    [Why do five and six flags each rule out any finite report?],[#pg(<new-lengths>)],[#pg(<app-m>), #pg(<app-r>)],
    [What rules out four answers at seven flags?],[#pg(<new-lengths>)],[#pg(<app-r>)],
    [Why do the odd and even lengths need different proofs?],[#pg(<new-lengths>)],[#pg(<app-s>)–#pg(<app-v>)],
    [How do four answers compete from thirteen flags on?],[#pg(<new-lengths>)],[#pg(<app-k>), #pg(<app-n>), #pg(<app-o>)],
    [What if two letters nearly predict the answer?],[#pg(<new-lengths>)],[#pg(<app-p>)],
    [What can we learn from the size of a survivor set?],[#pg(<new-lengths>)],[#pg(<app-q>)],
    [When does revisiting a coordinate save messages?],[#pg(<new-code>)],[#pg(<app-l>)],
    mid,
    [Which comparisons hold on a single fixed input?],[#pg(<others>)],[#pg(<biased>), #pg(<new-code>)],
    [What can be checked, and what remains open?],[#pg(<discussion>)],[#pg(<availability>)],
    rule
  )
  #v(5pt)
  *Two benchmarks.* With the preparation free, silence gives $B=frac(1,2)ln 6$ nats per saved flag. To beat triple rail to first order requires more than $frac(5,6)ln 3$ nats. The difference is about $0.01963$ nats per flag. A strict gain against silence can leave nearly this entire difference.
]

#pagebreak(weak: true)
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

= How many answers can reach the high-loss target? <limit>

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

== A necessary mass outside two labels

For $3<=n<=25$, fix any two labels of a larger report. Let $e(x)$ be the total likelihood of every omitted label at $x$ and $epsilon=bb(E)_"unif" e$. Couple all hypothetical reply marginals independently for the sum in Eq.~#er(<cost>). For the two chosen labels use the same price $w$ as before, and for every other label use unit prices. A unit-priced box has zero subtraction since $F(p,a,1)<=p$. In Eq.~#er(<prices>) the term subtracted for the price itself becomes
$ bb(E)_"unif" [w+(1-w)e] <= bb(E)_"unif" w+epsilon . $
The inequality uses only $w>0$, so prices above one are allowed. It follows that $Delta>n/1250-epsilon$. As $ln(5/2)-c<0.000781$, a tie with triple rail requires $epsilon>0.000019 n$ for #emph[every] choice of two labels. This is a condition on uniform input words. It need not equal the observed frequency of a third outcome in any particular experiment.

== Three stochastic answers <three>

The two-label argument allows an apparent escape. Bob could use a third outcome on enough words that neither of the other two can cover its contribution. A different obstruction comes from the loss. Given one reply, each assignment of survivors and losses must use the same law on the occupied pairs before the answer likelihood is applied.

#th(4, [Three answers])[
In the experiment of Section~#sec(<model>), let $S$ have at most three values. For every positive integer $n$, every joint preparation and all stochastic kernels in the stated order,
$ H(X thin bar.v thin E,S,R) < n(ln(5/2)-0.000781). $ <three-bound>
]

Thus $y<1.32080136$ ebits per flag. Even a tie needs more than $1.32080208$. In Eqs.~#er(<direct>) and~#er(<split>) the slopes are below $0.52832055$ and $0.52832066$, respectively. The separation from the triple-rail slope is uniform, including when the length and input change with survival. It persists under public mixing with the flags weighted by their actual counts. Theorem 3 gives a larger gap when the alphabet is binary.

There is a little flexibility in the alphabet restriction. Define
$ J=sum_s max_(x in \{0,1,2,3,4\}^n)b_s (x). $ <label-maximum>
Its logarithm is the maximal leakage of the first classical channel at full support~#c(16). The maximum here is over the whole alphabet, whereas Eq.~#er(<effective>) took it over one pair word at a time. Always $cal(M)<=J<=abs(cal(S))$ for answer alphabet $cal(S)$. When $n>=4$, the proof needs only $J<=3.0007$. At three flags we give an independent geometric proof. It allows three fixed labels plus omitted likelihoods totaling at most $0.0114$ on every set of three distinct survivor words. A uniform six-label answer has $J=1$ but fails this last test.

_Proof._ Keep $D=(5/2)^n$ and $Delta=ln D-Y$. For $n=1,2$ Section~#sec(<lengths>) already works for every finite alphabet. For the remaining lengths, @four-route lists lower bounds on $Delta$ and the proofs of their component inequalities. We outline the three arguments.

#figure(
 table(columns:(auto,auto,1fr),align:left,inset:(x:5pt,y:3.6pt),
  rule, table.header([Flags], [Deficit of the whole collection], [Main constraint]), mid,
  [3], [$0.002352$ for three answers], [#link(<app-e>)[Three uncovered words] across the replies.],
  [4], [$0.013-J dot (2.057 slash 625)$], [#link(<app-e>)[Projections] on common coordinates.],
  [5], [$0.0162-J dot (12.8 slash 3125)$], [#link(<app-f>)[Changes of side] and a two-copy test.],
  [6], [$0.024-J dot (0.4048 slash 64)$], [#link(<app-f>)[Rare endpoints] across several boxes.],
  [7–24], [$0.0375(1-J mu_n)$], [#link(<app-g>)[Two opposite orders] and @g-table.],
  [25–234], [$c_0-J K rho^(n-m)$], [#link(<app-h>)[Five cosine bounds] in @h-prices.],
  [235 and up], [$-2ln(J rho^n)$], [#link(<app-h>)[The zero frequency] alone.], rule),
 caption:[Proof of Theorem 4. Entries in the middle column are lower bounds in nats. Here $rho=(sqrt(3)+sqrt(2))/sqrt(10)$. Appendix E also treats the omission condition at three flags.],
) <four-route>

*Three flags.* In the space of pair words take the square root of the law in Eq.~#er(<prelaw>). For a box to contribute almost all of its nominal entropy, this vector must be close to one that is uniform on a set of survivor words and independent of the loss. Approximation for one orientation constrains every other orientation. #link(<app-d>)[Appendix D] gives the projection estimates. #link(<app-e>)[Appendix E] shows that for each reply all but a restricted set of words can be charged at a stated price three words at a time. Any three such sets miss three words in common. On those words the three likelihoods sum to one.

*Four through twenty-four flags.* Give every orientation an initial charge and allow a refund if its survivor set is sufficiently large and sufficiently close to uniform independently of the loss. The sum of the refunds over a single reply is now small enough. Equation~#er(<d-master>) combines these bounds. At the longer lengths, two orientations constrain the cost of moving to a third. Counting orientations in opposite orders makes those constraints simultaneous.

*Long collections.* Predict the survivor using the actual loss one coordinate at a time. The normalization across different possible losses yields an exponential moment. It limits the mass near the values of the log score that would allow a leading tie. #link(<app-h>)[Appendix H] proves the needed bounds by keeping the same frequency in each whole product.

The bounds just stated give $Delta>0.000781n$ throughout. For example the four-flag row at $J=3.0007$ gives $0.00312409616$, compared with $0.003124$. To check the target without rounding logarithms, set $x=6(0.000781)$. Then $(5/2)^6/3^5<1+x+x^2/2<e^x$. This proves Eq.~#er(<three-bound>) and its strict comparison with Eq.~#er(<slopes>). #endproof

== Four saved flags <new-four>

The number of saved flags and the number of answers play different roles. At four flags even allowing Bob an arbitrarily large first alphabet cannot buy a leading tie. A comparison on the very same Hilbert spaces shows where the order of operations enters.

#th(5, [Four flags, unrestricted first alphabet])[
For four saved flags in Section~#sec(<model>), every joint preparation and all stochastic kernels with finite alphabets in the specified order satisfy
$ Y <= 3.66203 < frac(10,3) ln 3 . $ <new-four-bound>
On four original uniform flags, replace the ordered preparation and reports by a complete list of diagonal product operators with separating cuts as in Eq.~#er(<i-complete>). The maximum mean entropy after the same two local readouts is
$ frac(15 ln 39+ln 40,16) > frac(10,3)ln 3 . $
]

_Proof._ On the ordered side the last readouts convert incidence into equality. At a fixed loss, index the sender's pair by its endpoint other than the loss. Bob's endpoint can then match the pair only at that index. A zero entry on one side may still have positive weight on the other. We retain both lists. #link(<app-i>)[Appendix I] constructs a function of the lists whose sum cannot increase when one laboratory splits its list among the outcomes of a local operation. We call such a function a price. At the leaves its value covers the matched mass times the row entropy.

There are four ways to make a table with one position for rows and the other three for columns. For one such table the proposed price can be negative on an incompatible input. The four together pay for those inputs and allow one comparison for all real weights. At the root the bound holds with the full list of 625 survivor words, independently of the chosen pair law. This gives Eq.~#er(<new-four-bound>).

On the other side the same Cauchy–Schwarz budget underlying Eq.~#er(<boxbudget>) still holds for the loss rows, by completeness on #emph[all] input pairs. Thus the interpolation of consecutive logarithms at $625/16$ is an upper bound. The five templates in @i-orbits attain it, including completeness on all the mismatches. An unordered product measurement need not admit the same first step as a local protocol. #endproof

In particular a large flat row is inconclusive. A branch of rank 40 by itself clears the target. Even the precise mixture of ranks 39 and 40 in Theorem 5 is insufficient evidence for an ordered implementation.

== Four answers at every length <new-lengths>

#th(6, [Four answers and six flags])[
In the experiment of Section~#sec(<model>), allow any joint preparation, at most four stochastic first answers and arbitrary joint stochastic replies. At every length $n>=1$,
$ Delta=n ln(5/2)-H(X thin bar.v thin E,S,R)>0.000781 n . $ <new-gap>
Through six flags the same inequality holds with any finite first alphabet. In particular at five flags
$ Delta >= frac(1-e^(-0.004245),1.082)>0.00391497 . $ <new-five>
At six the deficit exceeds $0.005302707$. In place of the four-answer restriction it suffices to have $J<=4$ at $n=8,10,12$, or $J<=4.0001$ at $n=29$ and $n>=31$.
]

#block(breakable:false, above: 9pt, below: 10pt)[
  #set text(size: 10pt)
  #set par(first-line-indent:0pt)
  #align(center)[
    #table(columns:(auto,auto,auto,auto,auto), align:(left,center,center,center,center),
      inset:(x:7pt,y:3pt),
      rule,
      table.header([Saved flags], [1–6], [7], [8, 10, 12], [9, 11]), mid,
      [Exclusion], [Any finite alphabet], [Four labels], [$J<=4$], [Four labels],
      [Details], [See below], [#link(<app-r>)[R]], [#link(<app-s>)[S], #link(<app-t>)[T]], [#link(<app-s>)[S], #link(<app-u>)[U], #link(<app-v>)[V]], rule)
  ]
  From thirteen on, see #link(<app-o>)[O] for 13, #link(<app-n>)[N] for 14–21 and #link(<app-k>)[K] for 22 onward. Each excludes four labels.
]

_Proof._ Section~#sec(<lengths>) covers one and two flags. The earlier three-flag result, applied in Section~#sec(<discussion>), gives $Y<=21969/8000$ with any finite first alphabet. At four use Theorem 5. The strict comparison in Eq.~#er(<new-gap>) follows in all four cases by the logarithm bounds of Appendix B.

*Five flags with any finite number of answers.* Fix an answer and the survivor letters in all but one position. The remaining five likelihoods form a line. A choice of two values constant on the two sides of a cut can be cheap even with substantial variation over the whole line. The probability that a given letter is isolated at this position, before applying the answer likelihood, must agree across #emph[all] the lines. We use this probability and charge for making that letter too rare in the occupied pairs. #link(<app-m>)[Appendix M] proves Eq.~#er(<new-five>) on the full ordered simplex of the five likelihoods after normalization. At each subdivision one set of prices must work over a continuum of possible lines and every placement of the cut.

*Six flags and a second bound at five.* For each answer, take a letter minimizing its likelihood on a line. That letter can also occur as a loss. How well the other survivors predict the event can be tested against the actual mutual information at a reply. The letter we test may change from line to line. We charge the price of making such letters rare against the #emph[same] marginal of the pair law. #link(<app-r>)[Appendix R] proves Eq.~#er(<r-six>) and strengthens Eq.~#er(<new-five>) to $Delta>0.00515$.

*An alternative for four answers.* With the alphabet restricted, a small deficit requires high likelihood on many words. Cap each likelihood at $1/2$ in the #emph[cost] of an orientation. The amount removed can be priced against a uniform word, even when the physical preparation is highly nonuniform. For instance, at five flags the upper bound on the mean refund for one answer in @four-route is $0.004096$. If there are four labels, their uniform total excess $T$ above the cap must satisfy
$ Delta>=0.0162(1-T)-2 dot 0.004096 . $
A tie would require $T>0.253$. The measurement used to define $Y$ has not changed.

Each reply puts the same pre-report mass on both halves of a line. The four likelihoods sum to one at every letter. If one answer wins four letters with probability above one half, let each other answer select a largest likelihood among those four. At least one letter remains unselected. Giving it a different price limits the compensation the fifth can receive. At six flags we also split the cost of a rare word across all six directions. #link(<app-j>)[Appendix J] treats zero likelihoods, ties and a separate allowance for extra labels.

*From 22 flags onward.* On fixing one possible answer and reply, project the square root of the pair law onto the uniform direction on every surviving register. These projections commute. If a component fails the test, at most one neighboring pattern can pass it. Two offending registers already preclude any such neighbor. This limits how rapidly a favorable distribution can change as we move between the possible survivor words.

Choose a possible reply to each of the four answers. All four candidates see the same word, so Bob has just one unit of likelihood to spend. At 30 flags a calculation paying each candidate separately can miss the strict loss. At 22 we also keep one bit fixed while varying the rest.

#link(<app-k>)[Appendix K] gives the projection comparison and the estimates from 27 onward. The shorter cases use the #link(<k-short>)[distances among four centers], #link(<k-23>)[interpolation over a whole interval] and the #link(<k-22>)[fixed-bit calculation].

*From 14 to 21 flags.* Keep three bits out of an order on 21 positions. Moving down one of the other 18 positions and reversing one marked bit can both increase a projection. The positive increases have a common upper bound. Price a marked move by a function of the neighbor's projection and subtract the same amount where the move ends. The price totals are unchanged, but the source now pays for that increase. #link(<app-n>)[Appendix N] gives the estimates and counts for both cut shapes.

*Thirteen flags.* Of two refunds on the same word we need pay only the larger. Subtract a signed price on a product of two projections and check a bound on the whole square of possible values. #link(<app-o>)[Appendix O] treats all cut shapes along a common order.

*Seven flags.* Four columns of likelihoods on the same five letters are constrained even if each column would be inexpensive on its own. Their sums across answers must be one. There is a further difficulty at seven. When charging for a line, its other four points can now be too heavy for the available budget. We keep the resulting excess only in boxes where it can occur and bound the cost there by counting reversals of the pairs. #link(<r-clipping>)[Appendix R] gives Eq.~#er(<r-seven>).

*Eight through twelve.* Fix one possible reply to one answer. The probabilities before applying this answer's likelihood give a unit vector of square roots on the two ends of every pair. At any orientation, take the vector of square roots of the probabilities of the losses #emph[after] the report. A large gain requires a large projection onto that direction. The direction can change at each orientation. The input vector cannot.

Swap any subset of ends between two copies of the input vector. These tests commute. The probability of a negative sign on the surviving registers controls the projection error. When many orientations evade the test, we either obtain a good product approximation or can group two exceptional positions. #link(<app-s>)[Appendix S] proves this alternative. Even on a product, the number of nearly equiprobable letters on one end of a pair may be smaller than its dimension. We charge for the error in assigning a #emph[single] size to that end at every orientation. At eight, ten and twelve flags this suffices, as #link(<app-t>)[Appendix T] shows.

At nine and eleven, bounding each reply separately can fail even on a uniform product. The opening example of #link(<app-u>)[Appendix U] exhibits the obstruction. We assign the largest charges to specific words. If many replies use identical cuts, the one initial distribution on the pairs must support them all. Across answers, a word can pay for only one of the competing claims in full. #link(<app-v>)[Appendix V] combines these restrictions and proves Eq.~#er(<v-results>). This completes Eq.~#er(<new-gap>). #endproof

*Complementary tests.* At lengths 7 through 12 the earlier comparison in @four-route already suffices for $J<=3.023$. #link(<app-p>)[Appendix P] covers any finite alphabet if two letters predict the answer on four specified pairs of values with at most 5.6 percent uniform mean error there. #link(<app-q>)[Appendix Q] gives a separate quantitative estimate for four answers in terms of the mass on large boxes with uneven survivor probabilities.

These bounds, including those with no cardinality restriction through six, give $y<1.320801351$ ebits per flag and slopes below $0.528320541$ and $0.528320651$. The estimates remain strict under time sharing of covered lengths when the weights count flags used.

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

One may ask whether randomness in the two measurements can be eliminated by coding over repeated collections. Here the alphabet can grow with the number of copies. In this subsection $J$ and $K$ denote mutual informations.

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

== What a third answer can buy on the same input <biased>

Theorem 4 does not say that two and three answers perform equally well. The difference can be seen on just two flags and can be much smaller than one would infer by merging two outcomes. We give the full optimality proof and the physical histories in the companion chapters `damping/biased-cycle.md` and `damping/grid-rows.md`.

Partition the five sites into three colors $0,1,2$ with name sets $\{0,1\},\{2,3\},\{4\}$. Use a two-letter word to say which color is omitted at each position. Occupy the other two colors at each position, with independent uniform names within colors. Write
$ (a_0^+,a_1^+,a_2^+)=(12,20,01) $
and let $a_i^-$ denote the reversal. Choose the omitted word $a_i^+$ with probability $p/3$ and $a_i^-$ with probability $(1-p)/3$. The preparation uses the resulting pair law in Eq.~#er(<prep>).

On distinct survivor colors Bob gives either of them with equal probability. On two identical colors he reports that color with probability $1/2$ and each other color with probability $1/4$. At answer $s$ and omission $a_i^sigma$, Alice isolates the colors
$ r_s (a_i^sigma)=cases(a_i^(-sigma) & quad i=s, a_s^sigma & quad i!=s), $
one in each cut. Use the same completion as in Section~#sec(<model>), for instance isolating the lesser occupied site on every unused input. For answer 0 the omissions $12,02,10$ all give reply $21$. At loss colors $21$ the survivor colors are then $00,10,02$. All three trigger answer 0 with probability $1/2$. At $p=2/3$ their conditional probabilities are $1/2,1/4,1/4$, leaving one and a half bits of color uncertainty in this row.

For $3/10<=p<=7/10$ the excess of this three-answer rule over the optimal binary rule, in ebits per pair of flags, is
$ frac(1-h_2 (p),12), $ <biasgap>
where $h_2$ is binary entropy in bits. Both laboratories can redesign their measurements in the binary comparison. At $p=1/2$ a bit attains the optimum even with the first alphabet unrestricted. At $p=2/3$ the respective optima are $2.21066136$ and $2.21747004$ ebits, rounded. The gain is $0.00680868 dots$ ebit. It persists on adding an independent third flag uniform across a fixed balanced cut. That flag adds $frac(1,2)log_2 6$ to each yield. To see the upper bound, put its survivor first in the entropy chain rule, conditioning on just its loss for that term. Then both third endpoints are fixed for the remaining two-flag problem. Separate lifted rules attain the sum.

On this triple the optimal bit earns $3.50314261$ ebits. Any coherent binary merger of the displayed three-answer rule earns just $3.40721208$ even after reoptimizing Alice's reply. Measuring the three outcomes and erasing the distinction within the merged pair leaves $3.27759191$ with the corresponding optimized response. The last comparison requires a mixed-state calculation because an inaccessible record of the finer outcome remains. All three numbers are rounded. Even the unrestricted optimum on this preparation, $3.50995129$ ebits, falls below the $frac(3,2)log_2 6$ achievable by silence with the preparation free.

== A fourth answer and the value of revisiting a position <new-code>

Theorem 5 leaves room for a fourth answer to help on a fixed input. Here the improvement is exactly one eighth of a bit, with an additional constraint on how the receiver may obtain it.

Choose one of the nine words $(p,q,p+q,p-q)$ over $bb(F)_3$ uniformly. At each position, treat the corresponding symbol as an omitted color and occupy the two other colors. Within each choose a site uniformly, independently across colors and positions. The consecutive color sizes are $(3,1,1),(3,1,1),(2,2,1),(1,2,2)$. This specifies a joint distribution on 368 pair words for the preparation of Section~#sec(<model>). Reading which word was chosen would change the experiment.

#result[Proposition 3][On this input the best yield with at most $m>=1$ first answers, in ebits per four flags, is
$ C+frac(min(m,4),8), quad C=frac(4+2log_2 3,3) . $ <new-code-score>
The best early choice with the report free, and omission, give $C+1/8$. At four answers the optimal report is unique on the support up to renaming. It can be obtained by successive tests of overlapping triples.]

To see what the fourth answer says, write each survivor by its color. This word differs from one codeword in a single position. For example $0,1,1,2$ is a codeword. The survivor colors $0,1,0,2$ point to the third position. The answer specifies the position alone. It lets Alice choose a reply preserving the ambiguity between two possible occupations at a loss. This use of the error position is different from reporting a complete syndrome in Theorem 1.

Now let each successive query depend on the recorded prefix and a group of at most three coordinates, with the full transcript exposed. If the groups must be disjoint, computing that same four-valued function loses at least $3/8$ bit. A different disjoint protocol attains the original optimum, but this needs at least twelve transcripts and at least
$ 5/2+frac(5,8)log_2 3=3.49060156295 dots $
bits of unconditioned transcript entropy. Both minima are attained together. Returning to previously queried coordinates needs only four transcripts of entropy two. These statements concern the exposed outcomes before any compression using side information. #link(<app-l>)[Appendix L] proves Proposition 3 and these sharp transcript bounds, including stochastic queries.

The four-answer optimum here is $2.889975 dots$ ebits for the four flags. With preparation free even silence attains $2log_2 6=5.169925 dots$ ebits. The fourth answer therefore separates the measurements on this input without establishing a rate advantage over the freely chosen early strategy.

= Discussion <discussion>

The advantage of the nonlinear bit survives optimization of the competing preparation. A linear syndrome may leave a particular loss row intact. For example, take $n=2$, $M=(1,0)$, small sides $\{0\}$ and $\{0,1\}$, and uniform crossing pairs. At loss $(4,4)$ both possible survivors $(0,0)$ and $(0,1)$ have syndrome zero. Theorem 1 concerns the mean yield. Even after allowing a new reply at each syndrome, the value of predicting orientations cannot compensate for the overall loss relative to early choice.

The nonlinear construction exploits correlations from a common latent sign on a rare event. Bob's first report after preparation reveals only the binary decision. No individual group sum or score is recorded. The protocol also communicates the preparation outcome, cuts, survivor sides and recovered losses.

Alice can benefit from hearing a report on a fixed input, yet the yield can still lie below what she could achieve in silence on a different preparation. The deterministic bit of Theorem 2 beats even that second benchmark. Theorems 3–6 leave a uniform gap to the higher target of matching the triple-rail coefficient in the stated ranges.

*Three flags with any finite alphabet.* Our earlier #repo-file("damping/triple.md")[ordered triple bound] limits the mean positive reverse coherent information to $21969/8000=2.746125$ nats when Bob’s accumulated effect on each credited path is diagonal in the original survivor basis. Apply it after the two local readouts in Proposition 1, before concentration. Bob’s likelihood times the side projector remains diagonal through the preparation permutation. Each row is pure, so its reverse information equals its Schmidt entropy. Their mean is $Y$ for any joint preparation. This gives $Y<frac(5,2)ln 3$ independently of Appendix E. The separate table calculation is `checks/table.py` in the supplement.

*How many answers could suffice?* A necessary condition for a leading tie in either construction is at least five first answers and at least seven flags. Neither number is known to suffice. The two requirements have different origins. At six flags we can put a price on a single column of likelihoods whatever the number of other columns. At seven our proof uses the full set of four columns. At eight the bound holds for arbitrarily many columns with $J<=4$, whereas at nine we count intersections of sets from four labels. The methods need not give nested conditions as the bank grows.

At four flags the table price has to cover all products of real weights at the last readout. At every length from five on, a complete unordered product list can exceed the target while passing the root comparisons for a family of separately concave functions of two crossed incidence fractions. See `damping/split-limits.md`. Theorem 6 uses joint restrictions on the actual answers and replies. The supplement gives earlier independent tests for selected endpoints with product laws (`damping/rounded-masks.md`) and for likelihoods nearly equal on their positive entries along each line (`damping/five-letter.md`).

The minimum length for a deterministic gain over the early optimum is also open. Coherent changes of basis, nonseparating replies and extra rounds before distillation pose separate questions. Ordinary two-way capacity remains open.

#heading(numbering: none)[Computational methods and availability] <availability>

The finite inequalities for Theorems 1–6 use integers and rationals with one-sided bounds on transcendental functions. Searches suggested parameters. The proofs use only checked inequalities with the displayed choices. Finite decimals are rational. There are no experimental data.

In the matching #link(project)[project repository] use Python 3.12 or later with LZMA and assertions enabled, and #box[`clang++`] with #box[C++17] and signed 128-bit integers. Builds use temporary directories.

#align(center)[#raw("python3 -BS checks/replay.py --paper")]

The SHA-256 digest of `checks/replay.py` is

#align(center)[#raw("eee679c554bf8299e9bdeebecce07ad146d48e21e2ce54aa63a9fb878307c754")]

The driver checks 485 SHA-256 digests before running 60 checks offline. Look for #emph[All 60 paper and companion checks passed.] For $n=7,dots,24$ compare the counts and upper bounds with @g-table. Compare the older five-prefix calculation with @h-prices. In Appendix K the tests with the smallest recorded margins require complete lists of integer prices. Each price needs only to satisfy the stated comparisons. There is no need to reproduce the search.

Some companion calculations use other arithmetic. Sign words use 55-digit intervals with outward rounding. The fixed-map entropy example uses tolerance $10^(-12)$ in floating point, with rational enclosures for repetition. Section~#sec(<biased>) uses an analytic comparison for Eq.~#er(<biasgap>). For the timing examples the supplement brackets each maximum by an attainable value and a supporting plane. It gives the spectral error allowances for reading and erasing a label.

#figure(
 table(columns: (1fr,3.8fr), align: left, inset:(x:5pt,y:4pt),
  rule, table.header([Result], [Calculation in the supplement's `checks` directory]), mid,
  [Theorem 1], [#file("density") handles endpoints and tails. #file("line_price") checks $4^5$ lists at each of two junction coefficients.],
  [Theorem 2], [#file("threshold") checks the signed laws, moments, 181 bins, gain and concentration. The option #raw("--groups") prints the data for Table 3.],
  [Theorem 3], [#file("one_bit") checks the three length ranges. Appendices B and C give the counting rules, precision and witnesses.],
  [Theorem 4], [`flag_geometry.py` supplies the scalar and projection tests. `three_flags.py`, `four_flags.py`, `five_flags.py` and `six_flags.py` check Appendices E and F. `opposite_chains.py` checks Appendix G. `long_flags.py` checks Appendix H, importing the scores and scalar tests of `three_answers.py`. The latter also runs its earlier bounds, with additional controls in `three_controls.py`.],
  [Section~#sec(<others>)], [#file("sign_words") and #file("quartic") check the shorter protocols. #file("bank_steps") and #file("bank_cycle") treat the tabulated likelihood. #file("fixed_maps") checks an information identity and bounds on repetition. `cycle_controls.py` and `cycle_rows.py` test the biased example.], rule),
 caption:[Proof and program guide. Linked programs also appear in the original supplement~#c(19). For the separate three-flag gain example run #file("gain").],
) <programs>

*Theorems 5 and 6.* Use `four_axis.py` and `four_orbits.py` for the real-array bound and the complete product list. Theorem 6 uses `table.py` for the earlier triple bound and `five.py` and `six_ordered.py` for Appendix J. `five_flags.py` concerns Theorem 4. Appendix K specifies the commands and inputs from 22 onward. Use `real_lines.py` for Appendix M and `four_answers.py` for Appendices N and O, with their complete input directories. Each of these commands checks several calculations. Use `partial_words.py` for Appendix P and `large_boxes.py` for Appendix Q. The programs `answer_lengths.py` and `projection_rates.py` check the earlier and revised range calculations. We retain the earlier signed bounds and their controls as a second check on longer lengths.

*Six flags and the lengths 7 through 12.* The command `python3 -IBS checks/reversals.py` runs the Appendices R–V checks alone. Append a length to include just its comparison and shared ingredients. At nine and eleven this includes the price sums over the four answers. The programs use the files under `checks/reversals` and the scalar comparisons in `checks/projections.py`. At twelve use the worse of the two bounds in @t-bounds. For the distinctions between lengths, see `damping/reversals.md`.

For Proposition 3 use `tetracode.py` for the 5,888 orientations, mergers and deletions, and `transcripts.py` for the exposed construction. The mixed controls use integer masses and 80-digit decimal logarithms and roots. Appendix L proves the sharp bounds. Checks of the three companion chapters cited at the end of Section~#sec(<discussion>) are in the wider supplement, outside the 60 above.

#pagebreak(weak: true)
#heading(numbering: none)[Author contributions and AI use disclosure] <disclosure>

*Human contribution.* Chris Hadad selected amplitude damping as the physical problem, directed the research program, set the standards for verification and disclosure, commissioned the paper, authorized its initial posting and requested continuing revision as the results developed.

*Use of generative AI.* OpenAI Codex, primarily GPT-6.3 Astra, developed the mathematical arguments and measurement protocols, selected and tested parameters, wrote the verification programs, investigated prior literature, and drafted and typeset the manuscript and its revisions. This includes the linear bound, nonlinear construction, binary and three-answer bounds, cyclic example, four-axis comparison, tetracode construction, bounds on four answers and finite-alphabet bounds through six. GPT-6.2 Sol also helped prepare verification software for the wider project. The files `AI-ASSISTANCE.md` and `PROVENANCE.md` in the accompanying distribution give a contribution record by result.

*Verification and its limits.* Separate AI sessions derived alternative bounds, reconstructed calculations and examined proposed proofs. Some started with the physical question. Others had the construction, proof strategy or witnesses. For the three-answer result these checks included different calculations of the small geometric cases, optimization on opposite chains, and the long-length bounds. For version 3.0 they included separate checks of the real-weight inequality, the shifted line costs, the 33-position adaptive certificate and the stochastic optimum for the tetracode input. These checks exposed a faulty interval traversal in the first implementation of the 33-position test. The corrected checker tests the missed segment in both directions. For version 4.0 the checks included alternative derivations of the scalar inequalities, traversals of the orientation cube and counts of direct cases. For version 5.0 the five-letter reconstruction used the proposed splits and prices with separate outward arithmetic. The four-answer checks included a different enumeration of the balanced configurations and independent calculations for both cut shapes. A discrepancy at 20 flags exposed a case missed when a preliminary estimate at isolated points was used to select fees. The proof checks the full interval and uses a replacement there. Two approaches to the support counts in Appendix Q share the shift of the word price. For version 6.0 the checks included separate line, swap, interval and word calculations. Some shared numerical prices or partitions. A review found a missing square in a preliminary weighted norm identity. The proof in Appendix U uses a separate overlap estimate. Sessions of the same model family can share errors. No independent human verification, external peer review, proof-assistant certification or experimental implementation is claimed.

*Revision history.* #link(project+"/blob/73acd922e02f06f5fc28b7f3cd1a0bc5ba7834f5/paper/one-bit.pdf")[Version 1.1] expanded the proofs, tables, attribution and literature discussion in the #repo-file("paper/one-bit.pdf")[first version]. #link(project+"/blob/f00eb1f5b02486b068da210e3059b5fc6a1296b7/paper/one-bit.pdf")[Version 2.0] added Theorem 4, Appendices D–H and the biased example. Its new lengths for three answers were 4 through 20. Section~#sec(<discussion>) explains the overlap at three. The first three theorem bounds are unchanged. The long-length comparison in `damping/three-answers.md` and @h-prices use the same cosine coefficients for the listed prefix lengths. The latter uses a separate test with two simple prices. #link(project+"/blob/734e1951a11ec65861400a1bfca82bfb5b523a2b/paper/one-bit.pdf")[Version 3.0] added Theorems 5 and 6, Proposition 3 and Appendices I–L. Theorem 4 and the earlier results stand unchanged. Version 3.0 first treated lengths 4–6 and 33–41 for four answers here. #link(project+"/blob/b4073adfc236dbccdfdfd86ab8276f2664b20cb1/paper/one-bit.pdf")[Version 4.0] extended Theorem 6 to lengths 22–32 and replaced Appendix K. #link(project+"/blob/62a7f1a3aae93536379ad2a3725d6e19d17d2c40/paper/one-bit.pdf")[Version 5.0] added the finite-alphabet result at five and excluded four answers at 13–21. Appendices M through O contain these proofs. Appendices P and Q test predictable answers and uneven survivor probabilities. Version 6.0 settles the four-answer question at the six intervening lengths and the finite-alphabet question at six flags. The new proofs are in Appendices R–V. Theorems 1–5 and Proposition 3 are unchanged.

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

= What the different orientations have in common <app-d>

Here and in Appendices E–G we retain the loss word in the entropy. This is important even on a single box. A distribution uniform on 16 survivors looks favorable in the support bound of Section~#sec(<lengths>). If their loss laws distinguish them, the distillable yield in that box can be much smaller. We quantify this effect by placing the square roots of the probabilities for #emph[every] box in one Euclidean space.

== One cost per orientation

Use $D=(5/2)^n$, $d=2^n$, $Delta=ln D-Y$ and $J$ as in Theorem 4. For each possible answer $s$ draw a hypothetical reply $r$ from $mu_s$ in Section~#sec(<hypothetical>). Conditional on this reply let $Q=pi_(s,r)$ in Eq.~#er(<prelaw>). Ignore zero-probability replies. Orientations $i$ specify a survivor side at every position. Each has probability $1/d$ in this experiment and all give the same conditional pair law $Q$. Call the larger side high, the smaller low. A balanced cut has sizes two and three, a singleton cut one and four.

For orientation $i$ let $cal(B)_i$ be its survivor box. In these coordinates a crossing pair word is equivalent to $(x,e)$, where $x$ lies in the box and $e$ on the opposite sides. Define
$ t_i=bb(E)_Q b_s (X), quad P_i (x,e)=frac(Q(x,e)b_s (x),t_i) quad (t_i>0), $
$ G_i=frac(1,D)sum_(x in cal(B)_i)b_s (x)+t_i [ln D-1-H_(P_i) (X thin bar.v thin E)]. $ <d-cost>
Zero-weight terms vanish. The actual probability of this cell is $mu_s (r)t_i/d$. As the reply and loss determine the orientation,
$ Delta=frac(1,d)bb(E)sum_s sum_i G_i . $ <d-exact>
Indeed the first terms in Eq.~#er(<d-cost>) sum to $d$ for every draw by the box partitions and $sum_s b_s (x)=1$. The $t_i$ sum to $d$ in expectation. We may draw replies for different answers independently. Each entropy in Eq.~#er(<d-cost>) conditions only on its own records.

We first give a lower bound on $G_i$ in terms of $Q$ and one marginal of $P_i$. Write $W_i$ for the loss law under $P_i$ and within this orientation put
$ r_x=D Q_X (x), quad nu_x (e)=Q(e thin bar.v thin x), quad
  w_x=sum_e sqrt(nu_x (e) W_i (e)). $ <d-affinity>
Use any normalized conditional on a null row and any loss law for $W_i$ if $t_i=0$. Thus $0<=w_x<=1$. The likelihood changes the weights of the survivors but leaves their conditional loss laws unchanged whenever used.

For $lambda>0$ and $f>=0$ put
$ K_i=frac(1,D)sum_(x in cal(B)_i) w_x^2 exp(1-frac(lambda,r_x)),
  quad cal(R)_i=[ln K_i+f+lambda-1]_+ . $ <d-refund>
A summand is zero at $r_x=0$. The refund $cal(R)_i$ is zero at $K_i=0$. Call the cell active if the refund is positive. Then
$ G_i>=frac(1-lambda,D)sum_(x in cal(B)_i)b_s (x)+t_i (f+lambda-1-cal(R)_i). $ <d-bound>
To verify this at $t_i>0$, subtract the box term on the right and divide by $t_i$. Drop the nonnegative remaining contributions at $r_x=0$. For $p=(P_i)_X$, the result is bounded below by
$ sum_(x\:p(x)>0) p(x) [frac(lambda,r_x)-1+ln(D p(x))+ D_"KL" (nu_x ∥ W_i)]. $
Here we used $p(x)=frac(r_x b_s (x),D t_i)$ and expanded the mutual information of survivor and loss. Jensen's inequality gives $D_"KL" (nu_x ∥ W_i)>=-ln w_x^2$ by averaging $sqrt(W_i/nu_x)$ over $nu_x$. The log-sum inequality now gives the lower bound $-ln K_i$, proving Eq.~#er(<d-bound>). At zero $t_i$ the inequality is immediate.

Since $u e^(1-u)<=1$ for $u>=0$, applying it to $u=lambda/r_x$ gives $K_i<=1/lambda$. In particular $G_i>=0$ by taking $lambda=1$ and $f=0$. In general
$ cal(R)_i<= P:=f+lambda-1-ln lambda . $
An upper bound on the total refund for any #emph[single] hypothetical reply now suffices. For the same $f,lambda$ across all its uses,
$ sum_i cal(R)_i<=M quad "at every reply" quad
  ==> quad Delta>=f-frac(J M,d). $ <d-master>
This follows by summing Eq.~#er(<d-bound>) in Eq.~#er(<d-exact>) and using $t_i<=max_x b_s (x)$ in the refund term. We keep the actual $t_i$ in the other term.

== Approximation by a uniform survivor set

Fix a cell, omitting its index when convenient. Let
$ C_i=\{x in cal(B)_i: sqrt(r_x)w_x>=1/2\}, quad
 m_i=abs(C_i), quad A_i=m_i/D . $ <d-set>
On the space of all crossing pair words write $v=sqrt(Q)$ and, for $m_i>0$, let $Pi_i$ be orthogonal projection onto the subspace of functions
$ frac(bb(1)_(C_i) (x),sqrt(m_i)) g(e) $
for arbitrary $g$. This is a projection on the #emph[pair] space specified using orientation $i$. Its loss
$ eta_i=1-norm(Pi_i v)^2 $
measures how far the common unit vector is from being uniform in the survivor variable on $C_i$ at every loss. A small loss also requires little mass outside $C_i$.

The following scalar test gives the constants in the next three appendices. Take $A=m_i/D>0$, $alpha=lambda A$, $y=sqrt(A r_x)$ and $z=y w_x$. For some $B>=0$ and $0<p<=sqrt(A)/2$, check
$ (z/y)^2 e^(alpha(1-y^(-2))) <=
  1+alpha(y^2-1)-B(y^2+1-2z)
  quad (p<=z<=y), $ <d-tangent>
$ A e^(1-alpha) (alpha-B)>=frac(1,e lambda_"out"^2) . $ <d-out>
Here $lambda_"out"=lambda$ unless we explicitly change the exponential in Eq.~#er(<d-refund>) off $C_i$. Under these conditions
$ K_i<=A e^(1-alpha) (1-B eta_i). $ <d-projection>
Indeed Eq.~#er(<d-tangent>) applies on $C_i$ after division of a summand by $e^(1-alpha)$. Off $C_i$ we have $w_x^2<=1/(4r_x)$. Dividing the summand by $y^2$ gives at most $1/(A e lambda_"out"^2)$ by maximizing $u^2 e^(-u)$ at two. Thus after the same division by $e^(1-alpha)$ its contribution is at most $(alpha-B)y^2$.

In the sum $sum_x y^2=m_i$. The coefficient of $-B$ after the division, summed over all words in the box, is
$ sum_x y^2 + m_i-2sum_(x in C_i)z
   = m_i norm(v-frac(bb(1)_(C_i),sqrt(m_i))sqrt(W_i))^2
   >= m_i eta_i . $
The inequality compares a particular vector in the subspace with the best approximation. This proves Eq.~#er(<d-projection>). With the original $lambda$ on the entire box, taking logarithms gives on every active cell
$ cal(R)_i <= U(A)-B eta_i, quad U(A)=f+ln A+lambda(1-A). $ <d-active>
To exclude sizes outside an interval use $B=0$ and substitute a fixed $A$ at the near endpoint of the excluded range in the scalar test. This adds $(m_i-A D)(1-alpha)$ before multiplication by $e^(1-alpha)/D$. It is nonpositive when $m_i<=A D$ and $alpha<=1$, or $m_i>=A D$ and $alpha>=1$. We call this clamping. It also handles $m_i=0$.

== Testing a real domain by endpoint and root comparisons

It remains to verify Eq.~#er(<d-tangent>) on an unbounded domain. Its right side minus its left side is concave in $z$. It suffices to test $z=y$ and $z=p$. Take $p<=1$ and $C=alpha-B>0$, and write $T=1-alpha-B(1-2p)$. At the common endpoint $y=p$, check
$ C p^2+T>e^(alpha(1-p^(-2))). $
For $z=y$ the right side $C y^2+2B y+1-alpha-B$ is then positive and increasing. The log of its ratio to the left side has derivative with sign given by $y-1$ times
$ C y^3+alpha y^2+alpha(1-alpha+B)y+alpha(1-alpha-B). $
Check that the cubic has positive derivative at $p$ and is positive at one. Its derivative increases, so any extra stationary point is a maximum. The endpoint test and equality at one suffice.

For $z=p$ put $u=y^2$. Test $u(C u+T)>=p^2 e^(alpha(1-1/u))$. The derivative of the log ratio has the sign of
$ 2 C u^2+(T-alpha C)u-alpha T. $
Only the larger root, when distinct and in range, can add a minimum. Bound the polynomial side of the test at the lower endpoint of a root enclosure intersected with $u>=p^2$, and the exponential at the upper. Both sides are increasing there. This is the scalar test in `flag_geometry.py`. The domain of the physical probabilities has not been discretized.

== Overlap between two orientations

If two orthogonal projections have squared cross norm $norm(Pi_i Pi_j)^2<=Z$, their losses satisfy
$ g eta_i+h eta_j >= L(g,h,Z)
  :=frac(g+h-sqrt((g-h)^2+4g h Z),2) quad (g,h>=0). $ <d-gram>
Concatenate orthonormal column bases of the two ranges scaled by $sqrt(g)$ and $sqrt(h)$. Their Gram matrix has diagonal blocks $g I,h I$ and off-diagonal block of norm at most $sqrt(g h Z)$. Its largest eigenvalue is bounded by that of the two-by-two matrix with diagonal $g,h$ and off-diagonal $sqrt(g h Z)$. Subtract from $g+h$.

For our projections the column indexed by a loss word is the normalized indicator of $C_i$ on that loss. To see how the columns overlap, use four coordinates for a pair word. Write $y,z$ for the common survivor and loss on the unchanged axes and $a,b$ for the two opposing survivor tuples on the changed axes. Then the two survivor words are $(y,a)$ and $(y,b)$, and the two loss words are $(z,b)$ and $(z,a)$, up to order. If $A_a,B_b$ are the corresponding fibers of the two sets of sizes $m,ell$, their cross Gram matrix consists of identical blocks, one per $z$, with entries $abs(A_a ∩ B_b)/sqrt(m ell)$. Its squared norm is bounded by the squared Frobenius norm of #emph[one] block. In particular
$ norm(Pi_i Pi_j)^2 <= frac(sum_(a,b) abs(A_a ∩ B_b)^2,m ell)
  <= frac(sum_(a,b) min(abs(A_a),abs(B_b))^2,m ell). $ <d-fibers>
Another bound applies when all unit vectors in each range have fixed squared masses $p,q$ on an event. By Cauchy–Schwarz on the event and its complement the cross norm is then at most $sqrt(p q)+sqrt((1-p)(1-q))$. On a survivor event of a range these masses are just fractions of the corresponding set. In all these comparisons the projections act on the same $v$, even when the two actual posterior loss laws differ.

= Three and four flags <app-e>

For three flags we prove $Delta>=0.002352$ when Bob has at most three answers. The point is to find three survivor words on which all three answers can be charged at once. For four flags we obtain a uniform bound on the sum of refunds at #emph[one] hypothetical reply. The key to both estimates is that the same pair law $Q$ applies to every orientation. If two projection losses are small, the two corresponding survivor sets must fit together on the axes where the survivors stay put.

We use the notation and projection estimates of Appendix D. At a fixed answer and reply, write $cal(B)_i$ for the box of orientation $i$. The sets $C_i$ selected by $sqrt(r_x) w_x>=1/2$ are subsets of these disjoint boxes. They need not be the supports of the likelihoods.

== A price on three words

Take $n=3$, $D=125/8$, $rho=0.098$ and $kappa=0.1032$. Define
$ F_i=D-sum_(x in cal(B)_i) w_x^2
  exp(1-frac(1-rho bb(1)_(x in.not C_i),r_x)). $ <e-cost>
As in Appendix D, use a zero summand at $r_x=0$. For every set $Z$ of survivor words,
$ D G_i >= rho sum_(x in Z ∩ cal(B)_i)b_s (x)
        +t_i (F_i-kappa abs(C_i ∩ Z)). $ <e-word>

To see this, put a price $gamma_x=rho$ on words outside $C_i$ or in $Z$, and zero on the others. In this cell abbreviate $t_i$ to $t$, $b_s (x)$ to $b_x$, and write $I_x=D_"KL" (Q(E thin bar.v thin x) ∥ W_i)$ for relative entropy. For $t>0$ the difference $D G_i-sum_x gamma_x b_x$ equals $D t$ plus the sum of
$ b_x (1-gamma_x+r_x [ln(frac(r_x b_x,t))+I_x-2]). $
Indeed $P_i (X=x)=frac(r_x b_x,D t)$ and the conditional loss law at $x$ is unchanged by the likelihood. We used $sum_x r_x b_x=D t$.

Minimizing each summand separately over $b_x/t>=0$ gives a lower bound $-t exp(1-(1-gamma_x)/r_x-I_x)$ for $r_x>0$. By Jensen, $exp(-I_x)<=w_x^2$. An infinite divergence is possible only at zero weighted mass. A word with $r_x=0$ contributes a nonnegative amount. For $t=0$, Eq.~#er(<e-word>) follows directly from the definition of $G_i$. Within $C_i$ the price increase costs at most $t kappa$ per word, since
$ sup_(u>0) e^(1-u) (e^(rho u)-1)
          = e rho (1-rho)^((1-rho)/rho) < kappa . $
Dropping the additional prices outside $Z$ proves Eq.~#er(<e-word>).

For each reply we will find a set $H$ such that #emph[any] three distinct words $Z$ outside $H$ satisfy
$ sum_i t_i F_i >= kappa sum_i t_i abs(C_i ∩ Z). $ <e-omit>
The geometric restriction on $H$ will leave at least three common choices of words across the three replies.

== Which orientations fit together?

The first test gives $F_i>=0.31$ outside $13<=m_i<=18$. Inside this range it gives
$ F_i >= a_m+h_m eta_i, quad m=m_i . $ <e-three-projection>

#figure(
 table(columns: 9, align: right, inset:(x:5pt,y:3pt),
  rule, table.header([$m$],[12],[13],[14],[15],[16],[17],[18],[19]), mid,
  [$1000a_m$],[490],[246],[90],[12],[4],[57],[163],[316],
  [$10h_m$],[0],[57],[68],[79],[89],[92],[85],[0], rule),
 caption:[Coefficients for three flags. The end columns bound all smaller and larger sizes, respectively.],
) <e-three-table>

Apply the scalar test of Appendix D. Clamp $m$ to the range of @e-three-table, set $A=m/D$, and use
$ lambda=1, quad lambda_"out"=1-rho, quad
   B=frac(h_m e^(A-1),m). $
The sum subtracted in Eq.~#er(<e-cost>) is at most $m e^(1-A)-h_m eta_i$. At the two ends drop the term in $eta_i$ and use $(abs(C_i)-m)(1-A)<=0$. The intercepts satisfy $D-m e^(1-A)>=a_m$.

Consider any group of cells with #emph[unweighted] sum of $F_i$ strictly below $0.31$. Every selected set has size 13 through 18, since each $F_i$ is nonnegative. We show that the union fits in one of the following three kinds of $H$, apart from one exceptional pair.

+ A cube takes four names on each axis.
+ A layer consists of all words matching a given word on exactly one axis.
+ In two boxes with one common side and opposite choices on the other two axes, take at most 18 words per box. Both changing cuts must be balanced.

*Fiber tests.* For two cells let $k$ be the product of common survivor side sizes and $b,d'$ the two products on the changed axes. If the set sizes are $m,l$, list their nonempty fiber sizes on the common axes in nonincreasing order as $x_p,y_q$. Thus the lists sum to $m,l$, have lengths at most $b,d'$ and parts at most $k$. By Appendix D we only need to keep lists satisfying
$ a_m+a_l+L(h_m,h_l,Z_*) < 0.31, quad
  Z_* = frac(sum_(p,q) min(x_p,y_q)^2,m l). $ <e-pair>

When one balanced axis changes, put the high member first. For $k=8,9,12$, enumeration leaves precisely the following ordered pairs of lists.
$ mat((8,8), (8,8);
      (7,7), (7,7);
      (8,7), (8,8);
      (8,8), (8,7);
      (8,7), (8,7);
      (8,8,1), (8,8)) $ <e-fibers>
All cross intersections must attain their maximum possible sizes. Indeed a failure reduces the numerator in $Z_*$ by at least $min_(p,q) (2min(x_p,y_q)-1)$. In the first two rows there must be at least two failures if there is one, since three equalities around the two-by-two array imply the fourth. With these reductions Eq.~#er(<e-pair>) fails in every row. Largest fibers from opposite lists therefore agree, and each other fiber lies in that common set. In particular, the survivor sets have the same projection on the unchanged axes.

For $k=16$ a balanced change also allows the lists $(j),(j)$ for $j=14,15,16$, and $(15),(15,1)$ or $(15),(16)$ in either order. For a singleton change at $k=16$, with the high member first, the only possibilities are $(j),(j)$ for the same three values, $(15,1),(15)$, $(15),(16)$ and $(16),(15)$.

The last row of Eq.~#er(<e-fibers>), also possible at $k=16$, is the exceptional pair. Its sets have sizes 17 and 16. The third high name occurs just once in the larger set. Here $Z_*=129/136$, giving $F_i+F_j>=0.29$.

*No singleton cuts.* Only the all-high box and the three boxes with one low side have sufficient volume. Suppose the all-high box occurs with two others. By the $k=9$ comparison, restricting to two names on each changed axis costs at most one word per axis, and a deletion is needed only at size 17. At least 13 words would remain in volume $2 dot 2 dot 3=12$.

The three one-low boxes cannot all occur either. Each pair has $(k,b,d')=(3,6,6)$. In the nine ordered list pairs surviving Eq.~#er(<e-pair>), at least one member has size 15 and every member of size 15 has five full fibers of length three. In a triple, take such a member. Its two comparisons show closure under arbitrary replacements on either high axis. Its size must then be divisible by nine. This rules out triples. Two one-low boxes give the third kind of $H$. An adjacent pair fits in a cube unless exceptional.

*One singleton cut.* Its high side is compulsory. The other two cuts give a two-by-two array. Opposite corners give the third kind of $H$. Adjacent pairs have $k=8$ or 12.

In a triple a size-17 member must have a size-16 neighbor by Eq.~#er(<e-fibers>). Its other partner has size 15 or 16 by the same lists and the diagonal tests at $(4,9,4)$ and $(4,6,6)$, allowing exchange of the lists. Split $h_17$ in half. Against the first neighbor, $L(h_17/2,h_16,129/136)>=0.15$. Against the other partner the same test with half the weight and its corresponding size and overlap gives at least $0.11$ in all surviving lists. Adding the intercepts gives at least $0.15+0.11+0.057+2(0.004)>0.31$. Thus no triple contains a size-17 member.

Among three or four corners, each balanced axis changes along some adjacent pair. Its high side uses at most two names in that pair. Any other cell on the same high side is adjacent by a change on the other axis. Equality of the projections keeps the same high names. Thus four names per axis suffice.

*Two singleton cuts.* Both high sides are compulsory. The possible pair has $k=16$ and changes the balanced side. Apart from the exceptional pair, the two lists together have at most four entries. Hence a cube suffices.

*Three singleton cuts.* The three one-low boxes lie in one layer. The only other candidate is all-high. When paired with a one-low box, its set has at least 14 words on one particular name on the changed axis. Two such restrictions on distinct axes have intersection of size at most four, impossible in a set of at most 18 words. With just one partner, the union fits in a cube. A single cell always fits in a cube. This completes the classification, including that an exceptional pair can occur only by itself.

== Arbitrary weights and a common choice of words

Order the cells by nonincreasing $t_i$ and take the longest initial segment with sum of $F_i$ strictly below $0.31$. Let $tau$ be the next weight, or zero if there is none. The terms with weights $min(t_i,tau)$ pay at least $0.31 tau$, since the segment including the next cell costs at least $0.31$ and all $F_i$ are nonnegative. This covers the truncated weights of any three words in Eq.~#er(<e-omit>) since $3kappa<0.31$ and the cells are disjoint. The remaining weights $(t_i-tau)_+$ are confined to the initial segment. If it fits in one of our three kinds of $H$, that choice pays Eq.~#er(<e-omit>) in full.

For the exceptional pair let $u,v'$ be the remaining weights at sizes 16 and 17 respectively. One cube retains the 16 and loses only the rare word in the 17. Another retains the 17 by omitting a name on the two-name side instead. Choose the smaller of the ensuing bounds. It suffices that
$ 0.29 min(u,v')+0.057(v'-u)_++0.004(u-v')_+
       >= kappa min(v',3u). $ <e-exception>
The pair bound applies to the common weight $min(u,v')$, and the individual bounds pay the excess on either side. Both sides are linear between the rays $(v',u)=(0,1),(1,1),(3,1),(1,0)$, where direct substitution proves the inequality. This choice of $H$ works simultaneously for all three-word sets outside it.

*Three sets miss three words.* A cube or layer has a center, the word of the three omitted names or the three reference names, respectively. For triples of cubes and layers the minimum missed counts are $6,3,5,26$ in order of increasing number of layers. Fix the first center by relabeling and check the $125^2$ ordered pairs of other centers. Two layers meet in at least 17 words. Thus two layers and one set of the third kind cover at most $96-17+36=115$ words. Three sets of the third kind cover at most 108.

For a set of the third kind call the common coordinate its axis. There is an empty slice perpendicular to this axis. On any parallel slice the set lies in two opposite rectangles on balanced cuts. These cover at most 13 entries, with at most three per row or column. On a slice in another direction it lies in a rectangle of dimensions at most four by three, in some order.

With one set of the third kind and at least one cube, take the slice perpendicular to its axis on which that cube is absent. With two sets of the third kind, take an empty slice of the first. In either case there remain a set of the third kind and a cube or layer in a five-by-five slice. The cube or layer gives an empty set, eight entries or a four-by-four square. The first two cases leave at least $25-8-13=4$ entries uncovered. The square misses a full row and column, nine entries. The opposite rectangles cover at most six of these by the row and column bounds. A four-by-three rectangle also covers at most $4+3-1=6$, counting the crossing once if it meets both. At least three words remain.

*Summing over reports.* Select three answer symbols, padding with unused symbols if needed. Draw their hypothetical replies independently. For each choose $H$ as above, and then take any three common missed words $Z$. Write $e(x)$ for the sum of likelihoods of all other answers at $x$. Summing Eq.~#er(<e-word>) and using Eq.~#er(<e-omit>) for each reply gives
$ D sum_(s,i) G_(s i) >= rho sum_(x in Z) (1-e(x)). $ <e-sum>
The sum on the left includes all answers, since the extra answers have nonnegative costs by Appendix D. The chosen words may depend on the three hypothetical draws. Only their inequalities have been combined. Each entropy uses its own reply.

Taking expectations and dividing by $8D=125$ gives $Delta>=frac(3rho,125)=0.002352$ with at most three answers. More generally, if $sum_(x in Z)e(x)<=0.0114$ for #emph[every] set of three distinct words, we still obtain
$ Delta>=frac(0.098(3-0.0114),125)=0.0023430624>3(0.000781). $

== Four flags and the angle between two projections

Now fix just one hypothetical reply and take $D=625/16$, $f=0.013$, $lambda=0.987$. We will prove
$ sum_i cal(R)_i <= frac(2.057,D)=0.0526592 . $ <e-four-goal>
For the numerical comparisons use $R_i=D cal(R)_i$. An active cell has $34<=m_i<=46$ and satisfies
$ R_i<=U_m-h_m eta_i, quad m=m_i . $ <e-four-proj>
Here @e-four-table uses $U_m>=D U(m/D)$, with $U$ as in Appendix D. For the scalar test use $B=h_m/D$ and clamp at 33 and 47 with $B=0$. Both clamped values have $U(m/D)<0$.

#figure(
 table(columns: 7, align: right, inset:(x:6pt,y:2.6pt),
  rule, table.header([$m$],[$10^4 U_m$],[$100h_m$],[],[$m$],[$10^4 U_m$],[$100h_m$]), mid,
  [34],[826],[1879],[],[41],[4865],[2425],
  [35],[2279],[1984],[],[42],[4408],[2383],
  [36],[3413],[2086],[],[43],[3730],[2336],
  [37],[4246],[2188],[],[44],[2840],[2284],
  [38],[4793],[2289],[],[45],[1749],[2224],
  [39],[5070],[2389],[],[46],[464],[2153],
  [40],[5090],[2463],[],[],[],[], rule),
 caption:[Four-flag bounds in Eq.~#er(<e-four-proj>), in the indicated units.],
) <e-four-table>

Write $p=0.509$ and $q=0.3413$. Each refund $R_i$ is at most $p$, and at most $q$ in a box of volume 36. In particular, with at most four active cells we already have Eq.~#er(<e-four-goal>).

Let two active sets have sizes $m,l$, and put $d_m=U_m/h_m$. The normalized projections of $v$ make angles strictly less than $arcsin sqrt(d_m)$ and $arcsin sqrt(d_l)$ with $v$. The sum of these bounds is less than a right angle. Hence any squared overlap bound $Z$ of Appendix D must satisfy
$ sqrt(Z)>sqrt((1-d_m)(1-d_l))-sqrt(d_m d_l). $ <e-angle>
For weights $s,t>=0$ we also have
$ s R_i+t R_j <= s U_m+t U_l - L(s h_m,t h_l,Z). $ <e-weighted>

Use the same fiber lists as in Eq.~#er(<e-pair>), now retaining zeros, and take $Z=Z_*$. For a change of one balanced axis let $r$ be the smallest of the three high counts. This is the number of words lost on restricting that coordinate of the high set to two names. For a singleton change let $r$ count all words outside the most frequent high name. Take the high member first, of size $m$. The counts in @e-lists are the numbers of list pairs passing Eq.~#er(<e-angle>).

#figure(
 table(columns: 4, align: (right,center,right,left),
  rule, table.header([$k$],[$(b,d')$],[Pairs],[Restriction]), mid,
  [18],[$(3,2)$],[14],[$r<=3$],
  [24],[$(3,2)$],[261],[$m-2r>32$],
  [27],[$(3,2)$],[261],[$m-3r>24$],
  [36],[$(3,2)$],[292],[See Eq.~#er(<e-five-test>)],
  [48],[$(3,2)$],[508],[$r<=4$],
  [36, 48, 64],[$(4,1)$],[18, 150, 150],[$r<=3$], rule),
 caption:[Fiber restrictions for a single change on four flags. The last row lists three separate counts.],
) <e-lists>

At $k=18$ the high member $i$ and low member $j$ satisfy $R_i+t R_j<=(1+t)q$ for $t=1,1/2$ by Eq.~#er(<e-weighted>). Also no other active 36-word box can use that high side. Indeed its fraction of the rare name would be at least $(l-24)/l$ for a set of size $l$. Use the squared binary affinity bound of Appendix D with fractions $r/m$ and $(l-24)/l$. The latter is the larger, and increasing it would only lower the bound. For each of the 14 rows and $l=34,35,36$, this contradicts Eq.~#er(<e-angle>).

Each list entry is the size of a fiber on the common axes. Thus deleting the least frequent name of a high balanced side loses exactly $r$ words, including the case when that name is already absent. We can apply several such restrictions to the same cell and add the upper bounds for the numbers deleted.

In a violation with exactly five active cells, each pair would have sum greater than $2.057-3p=0.530$. For a balanced change at $k=24$ or $36$, applying Eq.~#er(<e-weighted>) with unit weights then leaves only lists with
$ r<=e(m), quad e(m)=bb(1)_(m in \{39,41,43\}). $ <e-five-test>

== Averaging over common coordinates

Two comparisons from the same cell can constrain its size more than either comparison alone. On the survivor box of the first member let $T_K$ average over the common axes $K$ and put $u=bb(1)_(C_i)/sqrt(m)$. Its squared loss is determined by the first fiber list.
$ 1-norm(T_K u)^2=frac(k m-sum_a x_a^2,k m). $ <e-avg>
These projections act on the entire product box, with counting measure. Two of them commute and their product averages over the union. The loss of squared norm on the union is at most the sum of the two losses, since $(I-T_K)(I-T_(K'))$ is positive semidefinite.

Suppose the union includes axes of product volume $V$. Averaging on just those axes loses at least
$ 1-frac(a V^2+r^2,V m), quad m=a V+r, quad 0<=r<V . $ <e-union>
Indeed, filling as many fibers as possible to size $V$ maximizes the sum of squared counts. The union loses at least this much.

For each choice of $(k,b,d')$ in @e-averages, take the largest numerator of Eq.~#er(<e-avg>) among all list pairs passing Eq.~#er(<e-angle>). Record zero also if none pass. The entries are in order of size $m=34,dots,46$.
#figure(
 table(columns: 3, align: (center,right,left),
   rule, table.header([$(k,b,d')$],[$V$],[Upper numerators]), mid,
   [$(9,9,4)$],[27],[0, 8, 16, 22, 16, 24, 26, 26, 24, 16, 22, 16, 8],
   [$(12,8,3)$],[48],[0, 11, 22, 31, 22, 33, 32, 35, 0, 0, 44, 0, 0], rule),
 caption:[Loss numerators for the two comparisons with a 36-word box.],
) <e-averages>
Twice the tabulated numerator divided by $k m$ is strictly less than Eq.~#er(<e-union>), except at $m=44$ in the second row. This rules out two such comparisons whenever the stated volume lies in the union, subject to that one exception.

== Completing the four-flag comparison

Denote the all-high box by $H$, the box with only axis $i$ low by $L_i$ and that with just $i,j$ low by $M_(i j)$. Count only boxes of volume at least 34.

*No singleton cuts.* The candidates are $H$, four $L_i$ and six $M_(i j)$, each of the latter of volume 36. If $H$ is active it cannot have three active $L_i$ neighbors. Restricting the corresponding axes to two names leaves volume 24, but $m-3r>24$ for each comparison at $k=27$. Nor can $H$ coexist with two distinct active $M_(i j)$. Each comparison has $(k,b,d')=(9,9,4)$, and the union of the two different pairs of common axes contains three high axes, of volume 27. Apply the first row of @e-averages. Thus an active $H$ gives at most four cells.

Without $H$, mark vertex $i$ when $L_i$ is active and draw edge $i j$ when $M_(i j)$ is active. An edge alone earns at most $q$. If an edge touches a marked vertex $i$, all edges contain its other endpoint $j$ by the $k=18$ marginal test. If no edge touches a mark, there are at most four cells when there is a mark, and otherwise the sum is at most $6q$.

An edge with two marked endpoints is the only edge. Pair each endpoint with half the edge, using the $k=18$ bound twice. Even with two other marks the sum is at most $3q+2p$. In the remaining case all edges share an unmarked center. Five or more cells require two marks and three edges, or three marks and at least two edges. Pair each edge touching a mark with that mark. The sum is at most $max(6q,4q+p)$. All these bounds are below 2.057.

*One singleton cut.* Its high side is compulsory. On the three balanced axes the candidates are $H$, three $L_i$ and three $M_(i j)$. An active $L_i$ cannot have two active neighbors $M_(i j),M_(i k)$. At common volume 24, two restrictions would leave more than 32 words in volume $4 dot 2^3=32$.

With all three $M$ cells active no $L$ is active. With two, their common index has no active $L$. Consequently at least five cells require exactly five, including $H$. In a violation use Eq.~#er(<e-five-test>). Three active $L$ cells would leave at least $m-3e(m)>32$ words of $H$ in volume 32.

The remaining arrangement is $H,L_i,L_k,M_(i j),M_(j k)$ with distinct $i,j,k$. The two changes from $H$ show that every name on $j$ occurs at least $m-32-2e(m)$ times in its set. Indeed, omitting one such name as well would leave volume 32. Each of $L_i,L_k$, of size $l$, has some name on $j$ occurring at most $e(l)$ times by its comparison to the corresponding $M$. Use that name separately for each comparison with $H$. Take the squared binary affinity of the two fractions
$ frac(e(l),l), quad frac(m-32-2e(m),m). $
These bound the smaller fraction above and the larger below. For all $13^2$ size pairs, Eq.~#er(<e-weighted>) gives $frac(1,2) R_H+R_L<=0.505$ for either neighbor. The sum is at most $2(0.505)+2p<2.057$.

*Two singleton cuts.* Besides $H$ there are three boxes with both singleton sides high and at least one balanced cut low. Write $B,C$ for those with one balanced cut low. Two more candidates $S,T$, of volume 36, each lower just one singleton.

If $H$ occurs with both $S,T$, two restrictions to a most frequent name leave at least $34-6$ words in volume nine. If $H$ occurs with just one of $S,T$, five cells require both $B,C$. Restrict $H$ on that singleton axis to one name and on the two balanced axes to two names each. The balanced comparisons at $k=48$ lose at most four words apiece. Thus at least $34-3-8$ words would remain in volume 16.

Without $H$, five active cells require $B,C,S,T$ and the box low on both balanced axes. Compare $B$ to $S$ and $T$. Each comparison has $(k,b,d')=(12,8,3)$. The union of the common axes contains both high singleton axes and the same high balanced axis, of volume 48 together. The second row of @e-averages forces size 44 for $B$, and likewise for $C$. The sum is at most $2U_44+p+2q<2.057$.

*Three or four singleton cuts.* Only $H$ and the four one-low boxes are possible. If all are active, compare $H$ to two singleton changes at $k=48$ or $64$. At least $34-6$ words would remain in volume at most 16. This completes Eq.~#er(<e-four-goal>). #endproof

== Exact arithmetic

`three_flags.py` and `four_flags.py` check the finite comparisons above. To enumerate a list, choose its next part from zero through the smaller of the remaining sum and the preceding part, starting with upper bound $k$. Recurse with one fewer slot, keeping only exact sums. The first program omits trailing zeros. To test $L(g,h,Z)>=r$, check $g+h-2r>=0$ and square the comparison. For Eq.~#er(<e-angle>) square first, isolate the remaining square root and check the sign before squaring again. Binary affinity uses an upper enclosure on its square-root term.

The programs use rational arithmetic and bracket square roots on a grid of width $10^(-12)$ by integer square roots. Positive exponentials use the Taylor sum through degree 46 with a geometric tail from the next term, and negative arguments use reciprocals. For logarithms reduce by reciprocation to $1<=x<=3$ and sum $2 sum_(j=0)^44 z^(2j+1)/(2j+1)$, $z=(x-1)/(x+1)$, adding at most $frac(2 z^91,91(1-z^2))$ for the tail. For the three-flag tangent round $B$ up on the same grid, and in both tests round $sqrt(A)/2$ down. At a possible interior minimum in the scalar test of Appendix D use the lower root endpoint on the increasing polynomial and the upper endpoint on the exponential.

= Five and six flags <app-f>

Fix one possible answer and one hypothetical reply. All orientations use the same pair law $Q$. In particular, the probability under $Q$ of a given endpoint at one position is the same for #emph[every] choice of sides elsewhere. We show how two active neighbors can force one such probability to be small. This will restrict both the number of other active cells and their refunds.

In the notation of Appendix D we prove $sum_i cal(R)_i<=M$, where
$ (f,lambda,M)=cases(
 (0.0162,0.9838,12.8 slash D) & quad n=5,
 (0.024,0.95,16 dot 0.0253) & quad n=6.
) $ <f-targets>
Each row uses one choice of $f,lambda$ for all shapes of reply. Thus $Delta >= f-J M/d$. For at most three answers the lower bounds are $0.003912$ and $0.005025$ nats per collection, respectively.

== Comparing two active orientations

Write $m=|C_i|$, $u_m=U(m/D)$ and use the scalar test of Appendix D to obtain
$ cal(R)_i <= u_m-B_m eta_i, quad eta_i=1-norm(Pi_i v)^2 < d_m:=u_m/B_m $ <f-local>
on an active cell, where $v=sqrt(Q)$. The coefficients below are positive. For two active cells $i,j$ of sizes $m,ell$, any upper bound $Z$ on $norm(Pi_i Pi_j)^2$ must satisfy
$ sqrt(Z)>sqrt((1-d_m)(1-d_ell))-sqrt(d_m d_ell). $ <f-angle>
Indeed, normalize the two projections of $v$ and decompose each into its component along $v$ and its orthogonal component. The inner product is bounded below by the product of the first lengths minus the product of the second. We will also use the weighted bound $g eta_i+h eta_j>=L(g,h,Z)$ of Appendix D.

*An event on the changed coordinate.* Suppose that $i$ and $j$ differ only on one axis, high in $i$ and low in $j$. Consider an event $A$ that the pair contains one of a specified set of high names. Let $r$ words of $C_i$ have their high name in this set and let the low side have size $b$. Then
$ eta_i+eta_j >= [1-sqrt(frac(b r,ell))]_+ Q(A). $ <f-rare>
To see this, replace $Pi_i$ by projection onto all vectors supported on $C_i$ in the survivor coordinates. This enlarges the range. The new projection commutes with restriction to $A$, as does $Pi_j$, since the high name is a loss in $j$. On $A$ at most $r$ shared survivor words can occur in the support. Each column of the low projection basis therefore has at most $b r$ of its $ell$ entries in that support. The columns have disjoint supports. Apply the two-projection bound with unit weights to the restriction of $v$ to $A$, of squared norm $Q(A)$. The two losses on the restricted vector sum to at most $eta_i+eta_j$.

Conversely, if the normalized projection on a cell gives an event squared mass at least $p$ and $Q$ gives it mass at most $q<=p$, then
$ eta_i >= (sqrt(p(1-q))-sqrt(q(1-p)))^2. $ <f-event>
Indeed, Cauchy–Schwarz on the event and its complement bounds the inner product $norm(Pi_i v)$ by $sqrt(p q)+sqrt((1-p)(1-q))$. This upper bound decreases as the two masses move farther apart. We may also exchange the two vectors. For a survivor event the projected mass is the fraction of words in $C_i$ satisfying it, because $Pi_i v$ is constant in $x$ on $C_i$ at each fixed loss.

== Five flags. The cost of changing one side

Here use $R_i=D cal(R)_i$ and $p_5=1.595$. With $D=3125/32$, active sizes range from 83 through 118. The program `five_flags.py` checks
$ R_i <= U_m-h_m eta_i, quad U_m<=p_5, quad d_m=U_m/h_m<0.027, $ <f-five>
where $U_m$ is $D u_m$ rounded up to units of $10^(-4)$ and $B_m=h_m/D$ in the scalar test. We use this rounded ratio in Eq.~#er(<f-angle>). Our target in the new units is $sum_i R_i<=12.8$, equivalent to $sum_i cal(R)_i<=0.131072$.

#figure(
  table(columns: 10, align: right,
    rule, table.header([First $m$], [0], [1], [2], [3], [4], [5], [6], [7], [8]), mid,
    [83], [4448], [4553], [4658], [4763], [4867], [4970], [5073], [5175], [5277],
    [92], [5379], [5480], [5580], [5681], [5780], [5880], [5979], [6078], [6176],
    [101], [6142], [6105], [6065], [6025], [5983], [5939], [5893], [5846], [5796],
    [110], [5743], [5688], [5629], [5567], [5501], [5429], [5349], [5259], [5102], rule),
  caption: [Values of $100 h_m$ by row start plus column index. The two tail tests use 82 and 119 with coefficient zero.],
) <f-coefficients>

For a change on a balanced axis, split $C_i$ into fibers by the high name, with counts $a>=b>=r>=0$, $a+b+r=m$. Write $y,ell-y$ for the two low counts in $C_j$. The fiber bound of Appendix D gives
$ Z=frac(F(y)+F(ell-y),m ell), quad F(y)=min(a,y)^2+min(b,y)^2+min(r,y)^2 . $
For fixed $m,ell,r$, enumerate the integral splits of $m$. For each split maximize the numerator at $y=0,r,b,a$ in range. Indeed it is convex between consecutive breakpoints and symmetric about $ell/2$. Retain the largest bound for that triple. On all triples passing Eq.~#er(<f-angle>) we obtain
$ r<=14, quad r<=0.14m, quad m-2r>72, quad m-4r>48, $
$ m-4r<=64 ==> m>=94, quad R_i+R_j<=2p_5-0.22r. $ <f-switch>
The last test checks $L(h_m,h_ell,Z)>=U_m+U_ell-2p_5+0.22r$. Integrality matters. For $(m,ell,r)=(92,85,7)$ allowing $a=b=y=42.5$ would pass the angle test and violate the implication. The integral maximum of the numerator is 7239 and fails the angle test.

By Eq.~#er(<f-rare>), the high name of multiplicity $r$ has probability under $Q$ less than $0.14$, since $0.054<(1-sqrt(28/83)) dot 0.14$. Hence no active box of volume 96 can use this high side. Otherwise every high name has fraction at least $(m-64)/m$ in that set. For $83<=m<=96$ the right side of Eq.~#er(<f-event>) with this fraction and $q=0.14$ exceeds $d_m$.

For a singleton change, let $a$ be the largest of the four high counts. If $a<=m/2$, the squared overlap is at most $m/(2ell)$, whereas Eq.~#er(<f-angle>) requires more than $0.946^2$. For $a>m/2$ use
$ Z=frac(min(a,ell)^2+(m-a)^2,m ell). $ <f-single>
Testing the integral values of $m,ell,a$ leaves $m-a<=11$.

== Counting the five-flag orientations

Only boxes of volume at least 83 can be active. For zero through five singleton cuts this allows $16,15,10,13,10,6$ boxes, respectively. Eight active cells suffice for the desired bound since $8p_5<12.8$. Suppose there are $k>=9$. Denote the all-high cell by $H$. In counting replies with singleton cuts, call a cell ordinary if it uses the high side of every singleton cut.

*All cuts balanced.* Besides $H$ the candidates are $L_a$ with just axis $a$ low, and $M_(a b)$ with just $a,b$ low. If $H$ is active, it has at most three active $L_a$ neighbors. Otherwise delete from its set the words using the least frequent high name on each of four changes. More than 48 words would remain by the four bounds $m-4r>48$, in volume $2^4 dot 3=48$.

Also, if $H$ is active, no two active $M$ cells have disjoint low pairs. To prove this compare $H$ to $M_(a b)$, of volume 108. Let $x_j$ be the fiber sizes of $C_H$ indexed by its names on $a,b$, with sum $m$. Average the normalized indicator of $C_H$ over the other three axes. Its squared norm after averaging is $sum_j x_j^2/(27m)$. The opposite list has length four, so the squared overlap is at most $4 sum_j x_j^2/(m ell)$. For all $83<=m<=118$ and $83<=ell<=108$, Eq.~#er(<f-angle>) rules out
$ Z=frac(108,2ell)(1+m/243). $
Thus averaging loses less than $(1-m/243)/2$ of the squared norm. Two disjoint low pairs would give two such averages whose product averages over all five axes, losing $1-m/243$. This is impossible. Coordinate averages are commuting orthogonal projections, so the loss of their product is at most the sum of the losses.

A family of intersecting pairs on five vertices has size at most four, since either they share a vertex or they form a triangle. Hence an active $H$ gives at most $1+3+4=8$ cells. Without $H$, mark $a$ for each active $L_a$ and put an edge $a b$ for each active $M_(a b)$. A marked vertex has degree at most one. Two changes from $L_a$ would retain more than 72 words in volume $2^3 dot 3^2=72$. With $1<=t<=4$ marks the total is at most $2t+binom(5-t,2)<=8$, and with five marks there are at most two edges. This leaves only nine or ten active $M$ cells. We treat them below.

*One singleton.* Its high side is compulsory. The active cells lie in a four-dimensional cube of balanced choices. In each direction some edge has both ends active, since there are only eight disjoint edges in that direction. Thus the volume-96 boxes are excluded by the rare-name argument. The only possibilities are $H$, four cells with one balanced axis low and six with two low.

Among the first five cells, count those active with every neighbor obtained by lowering a high balanced axis also active. At least $5-2(11-k)=2k-17$ qualify, since one missing cell spoils at most two tests. At each qualifying cell the sum of the least counts $r$ on these changes is at least $m-64$, by restricting each high axis to two names. Some $r>=(m-64)/4$, so Eq.~#er(<f-switch>) forces $m>=94$. The sum is therefore at least 30. Add the edge bounds on $(p_5-R_i)+(p_5-R_j)$. Each edge is used once and no vertex occurs more than four times. Consequently
$ sum_i R_i <= k p_5-frac(0.22,4) dot 30(2k-17)<12.8 quad (9<=k<=11). $

*Two singletons.* Eight cells have both singleton cuts high. The two additional candidates each lower one singleton from $H$. With $H$ active, both changes would leave at least $83-22$ words inside volume 27. With only one change, all eight ordinary cells must be active. Restrict $H$ on that singleton to its most frequent name and on the three balanced coordinates to two names each. At least $m-11-3(0.14m)>32$ words would remain in volume 32.

Without $H$, all nine other cells must occur. Take a cell with one balanced axis low and both singleton cuts high. It has two active changes lowering the other balanced axes. Deleting their rare names costs at most $0.28m$ words. Compare this cell to one of the two additional candidates. Its fibers on the common axes have sizes $x_j=u_j+v_j$, retaining $u_j<=4 dot 2^2=16$ and deleting $v_j$. The other list has length three and sum $ell$. Since $min(x_j,y)^2<=x_j u_j+y v_j$, the squared overlap is at most $48/ell+0.28<0.946^2$, again impossible.

*Three or more singletons.* With three there are four ordinary cells. A cell with one low singleton can have at most one balanced low. For each singleton at most two of its three additional cells can be active. Otherwise lowering either balanced axis from the cell high on both would confine more than 72 words to volume $4^2 dot 2^2=64$. An active ordinary cell permits at most one singleton change, since two would retain at least $83-22$ words in volume at most 36. With at most two ordinary cells this gives at most $2+3 dot 2=8$ cells. With three ordinary cells at least two of the three eligible patterns admit at most one extra cell apiece, giving at most $3+2+3=8$. With four, the bound is seven.

With four singletons each of the two balanced patterns permits at most four cells. An active ordinary cell again permits at most one change since $83-22>48$. With five singletons the volume count suffices.

== The ten boxes with two low sides

Return to five balanced cuts with $k=9$ or $10$ active $M$ cells. No Cartesian product in a box of sides $2,2,3,3,3$ has size 98, the nearest integer to $D$. The two-copy product test of Harrow and Montanaro~#c(20) quantifies the cost of deviations from product form when many projections must approximate the same $v$.

For this calculation return to $cal(R)_i$ and apply Eq.~#er(<f-local>) with the common coefficient $B=0.44$, verified on the same size range. For a real unit tensor $F$ on the survivor box let $rho_K^F$ be its reduced density matrix on coordinates $K$, and put
$ p_F (K)="tr"((rho_K^F)^2), quad beta(F)=1-bb(E)_K p_F (K), $
with $K$ a uniform subset of the coordinates. Write $F_i$ for the normalized indicator of $C_i$ and $K_(i j)$ for the axes on which two orientations agree. In the cross Gram matrix from Appendix D, one block is the product of the two flattenings of $F_i,F_j$ contracted on $K=K_(i j)$. Its squared Frobenius norm is $"tr"(rho_K^(F_i) rho_K^(F_j))$. By Cauchy–Schwarz and the arithmetic-geometric mean inequality,
$ norm(Pi_i Pi_j) <= (p_(F_i) (K)p_(F_j) (K))^(1/4)
  <= 1-frac(2-p_(F_i) (K)-p_(F_j) (K),4). $

Let $y_i=Pi_i v$, $u_*=max_(83<=m<=108) u_m$ and $epsilon=frac(u_*,B)$. All sums in the next display are over active cells. Since $norm(y_i)norm(y_j)>=1-epsilon$, the squared distance between them is at least $2(1-epsilon)(1-norm(Pi_i Pi_j))$. Comparing $v$ with their mean gives
$ sum_i eta_i >= frac(1,k) sum_(i<j) norm(y_i-y_j)^2
  >= frac(1-epsilon,2k) sum_(i,j) (1-p_(F_i) (K_(i j))). $ <f-variance>

On two copies of $F$, the swap of the axes in $K$ has expectation $p_F (K)$. Indeed, writing the tensor entries as $F_(a b)$ with $a$ on $K$, the expectation is $sum_(a,a',b,b') F_(a b)F_(a' b')F_(a' b)F_(a b')$, the trace of the squared reduction. The individual swaps commute. Weight their simultaneous eigenspaces by the squared norms of the components of $F ⊗ F$, and let $T$ be the set of axes with eigenvalue $-1$. The full swap fixes $F ⊗ F$, so $|T|$ is even. We have
$ 1-p_F (K)=2 Pr(|K ∩ T| " odd"), quad beta(F)=Pr(T!=emptyset), $
by averaging over $K$ for the second identity. For fixed $i$ and nonempty even $T$, at most six of the ten choices of $j$ have $|K_(i j) ∩ T|$ even. Indeed the low pair of $j$ meets $T$ in odd size in six cases for $|T|=2$ and four cases for $|T|=4$. The low pair of $i$ can only interchange the two parities.

It follows that the inner sum in Eq.~#er(<f-variance>) is at least $2(k-6) beta(F_i)$. If $beta_m$ bounds $beta(F)$ below for every normalized indicator of size $m$ in the box, then
$ sum_i cal(R)_i <= max_(83<=m<=108) \{k u_m-(B-u_*)(k-6) beta_m\}. $ <f-product>

*Recursion on sizes.* Split the set along one axis into nonempty slices of sizes $a_j$ with normalized indicators $G_j$. Averaging purity over subsets of the remaining axes gives the same mean as before, since a pure state has equal purities on complementary sets. Tracing out the split axis first gives
$ 1-beta(F)=sum_(i,j) frac(a_i a_j,m^2) bb(E)_K "tr"(rho_K^(G_i) rho_K^(G_j)). $
The mean trace is at most $1-(beta(G_i)+beta(G_j))/2$ by Cauchy–Schwarz. It is also the expectation on $G_i ⊗ G_j$ of the mean of the subset swaps. This mean is the projection onto the simultaneous $+1$ space, contained in the $+1$ space of the full swap. The full swap has expectation $|⟨G_i,G_j⟩|^2$. Thus the trace average is at most
$ frac(1+|⟨G_i,G_j⟩|^2,2)
 <= frac(1+min(a_i,a_j)/max(a_i,a_j),2). $
For this split a lower bound on $beta(F)$ is
$ sum_(i,j) frac(a_i a_j,2m^2)
    max(1-frac(min(a_i,a_j),max(a_i,a_j)), beta_(a_i)+beta_(a_j)), $
where the smaller bounds are for the remaining box. Start at zero on one axis. For each possible split axis minimize this sum over nonincreasing lists of positive integers summing to $m$, with length at most the size of the axis and entries at most the remaining volume. Take the largest of the axis bounds.

On the box with sides $2,2,3,3,3$, the recursion with downward rounding to units of $10^(-10)$ gives upper bounds $0.114062$ and $0.126735$ in Eq.~#er(<f-product>) for $k=9,10$. Both are below $12.8/D=0.131072$. This completes the five-flag case.

== Six flags. Neighboring refunds

Use normalized refunds throughout the rest of the proof. Here $D=15625/64$. For $f=0.024$ and $lambda=0.95$ the shift inside the positive part in Appendix D is $-0.026$. The program `six_flags.py` checks that active sizes lie between 204 and 319, using 203 and 320 for the tails. In Eq.~#er(<f-local>) use
$ 10^4 B_m=min(6000, 40m-4260, 12950-25m, 26920-70m). $
Put $p_6=0.025296$. The size bounds give $u_m<=p_6$, and $u_m<=0.44p_6$ for $m<=216$.

Call a balanced axis strong if each high name has probability at least $0.14$ under $Q$ of belonging to the pair. Call the other balanced axes weak. Consider neighbors $i,j$ differing on one balanced axis, with $i$ high. The following bounds hold regardless of the other cuts.
$ cal(R)_i+cal(R)_j &<= p_6 &&"if the axis is strong or the low box has volume 216," \
  cal(R)_i+2cal(R)_j &<= p_6 &&"if both conditions hold." $ <f-neighbors>

For the verification suppose both cells are active. Let the high counts be $a>=b>=r$ and the two cell sizes $m,ell$. A squared overlap bound is
$ Z=min(1,frac((m-r)ell+2r^2,m ell),frac(2(a^2+b^2+r^2),m ell)). $
The first fraction uses $min(x,y)^2<=x y$ on the two large rows of the fiber comparison, and $r^2$ on the small one. The second uses the square of the high count throughout. Maximize the sum of squares by taking $a=m-2r$, $b=m-r-a$. When the low #emph[box] has volume 216, the common sides have volume 108. In this case take $a=min(108,m-2r)$, $b=m-r-a$, omitting $b>108$.

Write $g=B_m$, $h=B_ell$ and take $q=0.14$ for a strong axis and zero otherwise. The weighted loss is bounded below by both
$ frac(g h,g+h)(1-Z), quad min(g,h)q [1-sqrt(frac(2r,ell))]_+. $
The first follows by rationalizing $L(g,h,Z)$ and the second by Eq.~#er(<f-rare>). The high name of multiplicity $r$ has probability at least $q$, even if a different name minimizes its probability under $Q$.

For every $204<=m,ell<=319$ and $0<=r<=floor(m/3)$ the larger of the two bounds covers $u_m+u_ell-p_6$ when $q=0.14$. In the volume-216 test impose also $ell<=216$ and the common capacity 108. The bounds then cover the same excess for $q=0$, and cover $u_m+u_ell-p_6/2$ for $q=0.14$. Compare directly, without dividing by the second bound. At $(m,ell,r)=(306,204,102)$ both bounds vanish, and the size terms suffice. Thus when both conditions hold the two active refunds sum to at most $p_6/2$. The single-cell estimates give Eq.~#er(<f-neighbors>) also for inactive endpoints.

== Six balanced cuts

Measure refunds in units of $p_6$. Active cells have at least three high axes. Denote the levels with three through six high axes by $T,M,L,H$, respectively. In a cell with $s$ high axes, of which $w$ are weak, remove a least probable high name under $Q$ on each of these $w$ axes. This removes mass at most $0.14w$ and leaves volume $V=2^(6-s+w)3^(s-w)$. In the normalized projection the removed mass is at least $[1-V/m]_+$. Use Eq.~#er(<f-event>) when this lower bound exceeds $0.14w$, and zero loss otherwise. Substituting in Eq.~#er(<f-local>) for $204<=m<=min(319,2^(6-s)3^s)$ gives the following bounds.

#figure(
  table(columns: 6, align: center,
    rule, table.header([Level], [$w=0$], [$w=1$], [$w=2$], [$w=3$], [$w=4$]), mid,
    [$T$], [0.44], [0], [0], [0], [—],
    [$M$], [1], [1], [0.60], [0.30], [0.25], rule),
  caption: [Upper bounds per cell in units of $p_6$. At the two higher levels use one unit.],
) <f-levels>

We sum the neighboring inequalities with nonnegative weights. A strong $T$–$M$ edge pays for twice the $T$ refund and once the $M$ refund, since the $T$ box has volume 216. Every other strong edge, and every weak $T$–$M$ edge, pays once at each end. Each inequality costs one unit before weighting. Complete any coefficient below one with the individual cell bound.

*At most three strong axes.* With $h=0,1,2,3$ strong axes the $M$ bounds sum to at most $3.75,4.25,6.25,9.3$, using multiplicities $binom(6-h,w)binom(h,4-w)$. Only $h=3$ permits a positive $T$ refund, at most $0.44$ in total. The top two levels cost seven, reduced to six if one strong edge joins $H$ to $L$. Every total is below 16.

*Four strong axes.* Hold the two weak choices fixed. With neither weak axis high, use weight $1/2$ on the four $T$–$M$ edges, at cost two. With one weak axis high, use the four $M$–$L$ edges at weight one for each of the two choices, at total cost eight. With both weak axes high, use weight $1/4$ on the twelve $M$–$L$ and four $L$–$H$ edges. This leaves half of each of six $M$ coefficients, so the last cost is $4+3(0.60)=5.8$. The total is $15.8$.

*Five strong axes.* Use weight $1/5$ on the 30 edges from the ten $T$ cells with the weak axis low to $M$, and on all 25 strong $M$–$L$ and five strong $L$–$H$ edges. Each of these $T$ cells has two strong edges and one weak edge. Counting incidences gives coefficient one at every possibly active vertex except the ten $M$ cells with the weak axis high. Each of those has just one used edge down and two up, giving $3/5$. The total cost is $60/5+10(2/5)=16$.

*Six strong axes.* Use weight $1/6$ on all $60+30+6$ edges between the four levels. The three edges from each $T$ count twice there, and every other cell has six incident edges. The cost is 16.

== Six flags with singleton cuts

Keep the same fee and shift, and allow the slightly larger unit $p_*=0.0253$. We continue to use Eq.~#er(<f-neighbors>) on balanced axes. For the remaining tests apply Eq.~#er(<f-local>) with
$ B_m=frac(min(m-110,150,420-m),D). $
The scalar check gives $d_m<0.044$ and $D u_m<=6.176<D p_*$. Through $m=216$ the refund is below half a unit. It remains to bound the total by 16 units, or $sum_i cal(R)_i<=0.4048$.

*Changing a singleton cut.* For active neighbors let $a$ be the largest high count and $r=m-a$. If $a<=m/2$, the squared overlap is at most $319/(2 dot 204)<0.912^2$, contradicting Eq.~#er(<f-angle>). For $m/2<a<=m$ use Eq.~#er(<f-single>) and the individual angle bounds. Over all size pairs the surviving counts satisfy
$ r<=54, quad m-2r>144. $ <f-two>
Use Eq.~#er(<f-rare>) on all high names except the one of largest count. Since $0.088<(1-sqrt(54/204)) dot 0.19$, this name has probability under $Q$ greater than $0.81$. Every active cell high on this axis must now have volume greater than 384. In a smaller or equal box the name occurs in at most 96 words. Equation~#er(<f-event>) with $p=0.81$, $q=96/204$ would force loss greater than $0.044$.

*Concentration on a small set.* Suppose a cell's survivor marginal under $Q$ places all but mass $u$ on at most $V$ words and $gamma=lambda V/(D(1-u))<1$. Dropping the squared affinities gives
$ e^(f+lambda-1) K_i <= frac(u e^(f+lambda-1),lambda)
    +frac(V,D)e^(f+lambda-gamma). $ <f-concentration>
For the outside words use $e^(-lambda/r)<=r/(e lambda)$. On the remaining $V$ words, padding with zeros, use the tangent to $e^(-lambda/r)$ at their mean $r=D(1-u)/V$. This mean exceeds $lambda$, so the tangent has positive intercept. It dominates the concave part above $lambda/2$ and hence also the convex part below, by checking the two endpoints. The bound increases in $u$ since $gamma^2 e^(-gamma)<1/e$. At $(V,u)=(128,0.28),(162,0.14),(64,0.56)$ the right side is below $0.983,0.988,0.969$, respectively. In each case the refund vanishes.

*Counting by the number of singleton cuts.* With one through six such cuts the counts of boxes of volume at least 204 are $27,26,20,20,12,22$. We show that each shape earns at most 16 units.

With one singleton, its high side permits at most three balanced lows. Its low side requires every balanced axis high. If a balanced axis is strong, group the singleton-high cells by the choices on the other four balanced axes. At most $1+4+6+4=15$ groups occur, each costing at most one unit by Eq.~#er(<f-neighbors>). The singleton-low cell adds at most one. If all balanced axes are weak, a singleton-high cell with three balanced lows loses at most $0.28$ in mass on removing one rare name on each of the two high balanced axes. This leaves volume 128. In the singleton-low cell remove one rare name on a single axis to leave volume 162. Equation~#er(<f-concentration>) excludes both types. Only $1+5+10=16$ cells remain.

With two singletons there are 16 ordinary cells. Each singleton can be lowered with at most one balanced axis low. If two active neighbors differ on a singleton cut, the volume restriction above 384 on its high side leaves at most $1+4+6=11$ ordinary cells. No cell lowering the other singleton can occur, since its volume is at most 324. At most five further cells lower the switched singleton.

Otherwise group by the four balanced choices. Within each group an ordinary cell cannot be active together with a cell lowering a singleton. With one balanced low, each of the latter two cells has volume 216, so together they cost at most one unit. With two or more balanced lows only an ordinary cell is possible. The only group that could need an extra unit has all balanced axes high and an active cell lowering a singleton. This forces a strong balanced axis. Otherwise removing four rare names would leave volume 64 and lose mass at most $0.56$, contrary to Eq.~#er(<f-concentration>). Pair two ordinary cells differing on the strong axis, with two of the other three balanced axes low. Their groups have no further cells. Equation~#er(<f-neighbors>) saves the required unit.

With three or four singletons, at most one can be low. In a fixed balanced pattern with the ordinary cell active, two singleton changes would retain more than 144 words by Eq.~#er(<f-two>), inside volume at most $4 dot 3^3$ or $4^2 dot 3^2$, respectively. With three singletons the four patterns having at least two balanced lows admit only the ordinary cell. Each other pattern has at most three active cells, giving $4+4 dot 3=16$. With four singletons there are four patterns with at most four active cells each. Five singletons need only the volume count.

With six singletons at most two can be low. Mark a vertex for each active cell with just that coordinate low and an edge for each active low pair. Every marked vertex has degree at most one. Otherwise two restrictions by Eq.~#er(<f-two>) would retain more than 144 words in volume $4^3=64$. With $t$ marks, at most $t$ edges meet a mark. Including the all-high cell gives at most $1+2t+binom(6-t,2)<=16$ cells. This finishes Eq.~#er(<f-targets>).

== Arithmetic

The calculations in `five_flags.py` and `six_flags.py` use the scalar tests of Appendix D in `flag_geometry.py`. All finite decimal thresholds are rational. At six flags the balanced-axis comparisons can use $u_m$ rounded up to units of $10^(-9)$. For the singleton comparisons round $D u_m$ up to units of $10^(-4)$.

For explicit enclosures, on $0<=x<=5$ the degree-46 Taylor sum for $e^x$ is a lower bound. Add the first omitted term divided by $1-x/48$ for the upper bound. For $1<=x<=3$ put $z=(x-1)/(x+1)$. Sum $2 z^j/j$ over odd $j$ through 89 to bound $ln x$ below, and add $2 z^91/(91(1-z^2))$ for an upper bound. Use reciprocals or change signs for the other arguments. Square roots may be enclosed by integer square roots on a grid of width $10^(-12)$. In squared comparisons first check the signs. The integer enumerations concern cardinalities of subsets and fibers. No grid is imposed on a physical probability. #endproof

#pagebreak(weak: true)
= Opposite chains for seven through twenty-four flags <app-g>

Fix an answer and a hypothetical reply as in Appendix D. Write $Q$ for the pair law before the report. An orientation specifies which side of each cut contains the survivor. Recall that the larger side is called high. With
$ lambda=1, quad f=P=0.0375, quad x_i=frac(cal(R)_i,P)=[1+frac(ln K_i,P)]_+, $
we have $0<=x_i<=1$. We bound the mean $d^(-1)sum_i x_i$ for each such reply. The table at the end gives $Delta>0.000781n$ for $7<=n<=24$ using the sum of the maximal likelihoods as in Appendix D.

The main constraint comes from changing several survivor sides at once. Two large refunds can require $Q$ to concentrate on a few tuples of high endpoints at the changed positions. A third orientation may have too little room to concentrate on those tuples. We order the positions in two opposite ways so that the same two orientations constrain every later term in both orders.

== Bounds on a single orientation

Call an orientation active if $x_i>0$. Use the survivor set $C_i$, its size $m_i$, $A_i=m_i/D$ and the projection loss $eta_i$ of Appendix D. Write $V_i$ for the volume of its whole box divided by $D$. By the scalar estimate of that appendix, on every active orientation
$ 0.75<A_i<1.30, quad P x_i<=U(A_i)-B_i eta_i, quad U(A)=P+1+ln A-A. $ <g-scalar>
In particular $A_i<=V_i$, so $V_i<=0.75$ excludes activity. For $V_i<1$ we can use $[U(V_i)/P]_+$ as an upper bound on $x_i$.

Here are the coefficients used in Eq.~#er(<g-scalar>). On the knots $0.75,0.76,dots,1.30$ take the following integers in order.
#align(center)[
  `367 379 390 401 412 423 434 445 456 466 477 488 498 509` \
  `519 530 540 550 561 571 581 591 601 612 622 631 628 624` \
  `620 616 611 607 602 597 592 587 581 575 569 562 554 546` \
  `536 518 501 483 466 448 430 411 393 374 355 336 317 298`
]
Interpolate linearly, rounding down at the thousandths. On each closed interval of width $0.001$ set $1000 B_i$ to the smaller endpoint value minus one. Test the scalar inequality at both ends with the same lower bound on $sqrt(A)/2$ from the left end. For fixed $y,z$ in that test, the exponential side is convex in $A$ and the other side affine. The outside test interpolates by log concavity of $A(A-B_i)e^(2-A)$. Use the clamped tests with coefficient zero at $0.75$ and $1.30$.

On each interval bound $U$ at the point nearest one. Round the upper bound up to the next multiple of $10^(-9)$ and cap it at $P$. All 550 intervals have positive upper bounds, so we retain them all.

== Comparing orientations on the same pair law

Suppose two active orientations $i,j$ agree off a set $I$ of $k$ balanced cuts. On $I$, orientation $i$ uses the high sides and $j$ the low sides. For each tuple $y$ of high endpoints on $I$ let $Q_y$ be its probability under $Q$. Let $c_y$ be its multiplicity in $C_i$. With $g=B_i,h=B_j$ we claim
$ g eta_i+h eta_j >= sum_y Q_y L(g,h,Z_y), quad Z_y=min(1,2^k c_y/m_j), $ <g-local>
where $L(g,h,Z)=(g+h-sqrt((g-h)^2+4g h Z))/2$ is the two-projection bound of Appendix D.

Replace $Pi_i$ by the larger coordinate projection onto the support $X in C_i$ in orientation $i$. This can only decrease its loss. Both this projection and $Pi_j$ preserve the subspaces with fixed $y$, since $y$ forms part of the loss word in orientation $j$. In one such subspace each normalized loss column of $Pi_j$ has at most $2^k c_y$ of its $m_j$ entries in the other support. There are $c_y$ choices of the common survivors and at most $2^k$ choices on the changed positions. Distinct columns have disjoint supports. The squared cross norm is therefore at most $Z_y$. Apply the projection bound on each such subspace with its squared mass $Q_y$ and sum.

*One change.* For a balanced cut let $q$ be the least of the three endpoint probabilities on the high side under $Q$. At $k=1$ replace each mass in Eq.~#er(<g-local>) by the lower bound $q$. Since $L$ is convex and decreasing in $Z$, Jensen gives a loss of at least $3 q L(g,h,min(1,frac(2 A_i,3 A_j)))$. This gives
$ x_i+x_j<=1 quad "if" q>=0.20, quad x_i+x_j<=1.09 quad "if" q>=0.16. $ <g-edge>
Indeed, for each pair of retained intervals take the excess of the two upper $U$ values over $P$ or $1.09 P$, respectively. Divide any positive excess by three times the stated threshold to get $t$. Check $2t<=g+h$ and $t(g+h-t)<=g h (1-frac(2 A_i,3 A_j))$ at the largest ratio $A_i/A_j$. There are 237,465 and 216,067 such comparisons. An inactive endpoint needs only the individual bound on its partner.

*A third orientation.* Suppose $l$ is active and uses the high sides on all of $I$. No agreement elsewhere is required. Put $a=frac(g h,g+h)$. Rationalizing $L$ in Eq.~#er(<g-local>) shows that the right side is at least $a v^* W v$, where $v=sqrt(Q)$ and the diagonal operator $W$ multiplies the subspace of tuple $y$ by $1-Z_y$.

Every unit vector in the range of $Pi_l$ has squared mass at most $V_l/(3^k A_l)$ on each such subspace. Indeed its survivor is uniform on $C_l$, and only $D V_l/3^k$ words in the whole box have this tuple. Since $sum_y Z_y<=2^k m_i/m_j$, its expectation of $1-W$ is at most
$ Z=min(1,v_0 A_i/(A_j A_l)), quad v_0=V_l (2/3)^k . $
Apply the isometry $u mapsto (sqrt(W) u,sqrt(1-W) u)$. The quadratic form of $W$ gives the loss to the second summand. On the transported range of $Pi_l$, projection onto that summand has squared norm at most $Z$. Hence
$ P (x_i+x_j+x_l) <= U(A_i)+U(A_j)+U(A_l)-L(a,B_l,Z). $ <g-three>
If $l=i$, the refund and projection loss of that orientation each enter twice.

*A step function.* For $r=0,dots,11$ the following integers are thresholds on $10^6 v_0$, in increasing order.
#align(center)[
  `341310  374752  405007  435372  466544  498445` \
  `531177  564729  599587  640247  691262  765642`
]
Let $T(v_0)=r/4$ at the first index whose threshold is at least $10^6 v_0$, and 3 if none applies. For the three #emph[active] orientations of Eq.~#er(<g-three>) we have $x_i+x_j+x_l<=T(v_0)$.

To reproduce the thresholds, group the retained intervals in increasing order, ten at a time. Take the largest upper $U$ and smallest $B$ in each group. For each ordered triple of groups and each $r$, let $e$ be the excess of the sum of upper $U$ values over $frac(r P,4)$. For $e>0$ check $2e<=a+B_l$. Solving $L(a,B_l,Z)>=e$ then gives the sufficient condition
$ v_0 <= frac(A_j A_l,A_i) (1-frac(e(a+B_l-e),a B_l)) . $
Use the lower endpoints $A_j,A_l$ and the upper $A_i$ on the right, with the smaller projection coefficients. Take the minimum over the triples requiring a test and round down in millionths.

#pagebreak(weak: true)
== Counting marked sites

Call a balanced cut strong if $q>=0.20$ and weak otherwise. In an orientation with $b$ weak high sides, mark a least probable site on each of them. Let $N(x)$ count the marks in the survivor word. Then $bb(E)_Q N(X)<=0.20b$, regardless of correlations. In a box of volume $D V$ the number of words with $N(x)=j$ is $D V binom(b,j)2^(b-j)/3^b$. This binomial count applies to words, with no distributional assumption about $N(X)$.

Put $phi(z)=z e^(1-z)$. On dropping $w_x^2<=1$ in $K_i$, we obtain
$ K_i<=sum_(x\:Q_X (x)>0) Q_X (x) phi(1/r_x). $
For $0<=u<=1$ the tangent $u^2 e^(1-u)+(1-u)e^(1-u)z$ dominates $phi$ throughout $z>=0$. The function is concave through two and decreasing thereafter. For $c,d' >=0$ let $s_j$ bound the slope of such a tangent from above, choosing one with intercept at most $c+d' j$. This gives
$ K_i <= c+0.20b d' + frac(V,3^b) sum_(j=0)^b binom(b,j)2^(b-j)s_j. $ <g-rare>
Including null words in the last sum only increases the bound.

Try nonnegative multiples of $1/20$ for $c,d'$ with $c+d'<=1$. If $c+d' j>=1$, use the constant one with $s_j=0$. Otherwise bisect on the $10^(-8)$ grid for $u$, keeping a lower point whose upper intercept passes. Round the resulting upper slope up to the same grid. Round the constant and the coefficient of $V$ in Eq.~#er(<g-rare>) upward separately on this grid. Use the smallest resulting bound $z$, capped at one. If $z<=1-P$ use zero for $x_i$. Otherwise use
$ [1-frac(1,P)sum_(j=1)^4 frac((1-z)^j,j)]_+ $
rounded up on the same grid, since the omitted terms of $ln z$ are nonpositive. Denote this cap by $C(V,b)$.

== The two orders

Suppose the reply has $j$ singleton cuts, $h$ strong balanced cuts and $w=n-j-h$ weak balanced cuts. Fix an orientation on the singleton and weak cuts, with $a$ singleton highs and $b$ weak highs. Pair this pattern with its complement. In a uniformly random order of the $h$ strong cuts take the following two chains at levels $s=0,dots,h$.

+ Use the fixed pattern and take the high side on the #emph[first] $s$ strong cuts.
+ Use the complementary pattern and take the high side on the #emph[last] $s$ strong cuts.

For the two chains write $x_s,x'_s$ for the refunds divided by $P$. Their respective volumes divided by $D$ are
$ V_s=frac(4^a 3^(b+s) 2^(n-j-b-s),D), quad
  V'_s=frac(4^(j-a)3^(w-b+s)2^(h+b-s),D). $ <g-volume>
Each level is uniform among $binom(h,s)$ choices. Weighting by this number recovers the sum over the level in expectation. Thus it suffices to bound the weighted sum for every order. The pair law $Q$ remains fixed.

Take individual caps $C(V_s,b)$ and $C(V'_s,w-b)$, also applying the volume bounds following Eq.~#er(<g-scalar>). Round these caps up to twentieths. Each adjacent pair along a chain has sum at most one by Eq.~#er(<g-edge>).

First suppose each chain has a positive term. Let $a_0,b_0$ be the respective first positive levels. Their volumes satisfy
$ V_(a_0)V'_(b_0) = 0.64^j 0.96^(n-j) (3/2)^(a_0+b_0-h). $
If $a_0+b_0<h$ this product is at most $0.96^7 dot frac(2,3)<0.75^2$, impossible by Eq.~#er(<g-scalar>). Thus every strong cut added after level $a_0$ of the first chain is already high at level $b_0$ of the second. The same holds with the chains exchanged.

Put $z=x_(a_0)+x'_(b_0)$. The three-orientation comparison now bounds #emph[every] later level on the first chain by
$ x_(a_0+k)<= [T(V'_(b_0)(2/3)^k)-z]_+ , quad 1<=k<=h-a_0. $ <g-later>
Use the two first positive levels and the later level when it is active. The positive part accommodates a zero later term. Exchange the two chains for the other bound.

For example, let $n=h=9$ and $a_0=b_0=5$. At level 7 of the first chain, the changed positions 6 and 7 are high on the other chain at level 5. Here $V'_5(2/3)^2=0.452984832$, giving $T=1$. Thus the two first positive terms together can already exhaust the allowance at level 7.

Enumerate the possible first positive levels. Cover $z$ by successive intervals of width $1/4$ starting at zero, stopping once the sum of the two caps is reached or exceeded. Use the left endpoint in Eq.~#er(<g-later>) and its counterpart. Retain the right endpoint as an upper bound on the sum of the two first positive terms. Drop all levels before the respective first positive levels.

*Optimization on a path.* Join the two remaining chains at their first vertices by an edge with this last sum bound. Each other edge has bound one. Each vertex has the smaller of its applicable caps. After multiplication by 20 all caps and bounds are integers. An integer optimum exists. Indeed for a single $u$ uniform in $[0,1]$, round the scaled values $y$ on alternate vertices to $floor(y+u)$ and $floor(y+1-u)$, respectively. This preserves their means. The edge bounds hold almost surely. On an edge the two shifted values sum to the old sum plus one. Their floors can violate an integer bound only at equality in the original constraint with both shifted values integral. Thus some integer vector does at least as well. Only the relaxed path must be preserved by this rounding.

On each half start from the far end. For a vertex of weight $p=binom(h,s)$ and cap $c$ the optimum given an additional upper limit $t$ there is
$ max_(0<=i<=min(c,t)) (p i+H(20-i)) $
over integers, where $H$ is the function already computed for its successor. Use zero beyond the end. Maximize the sum of the two answers over all splits of the joining edge's bound into two limits in $0,dots,20$. Also test each chain alone, allowing the other to be identically zero. Take the largest value over these cases, the first levels and the intervals for $z$.

For $h>0$ sum the results over $0<=a<=j$, $0<=b<=w$ with factors $binom(j,a)binom(w,b)$. Divide by $20 dot 2^(n+1)$ for the mean refund in units of $P$. Each pattern enters twice, once on each chain, even when the counts agree. For $h=0$ sum $C(V_0,b)$ with these multiplicities and divide by $2^n$, without the rounding to twentieths. We sharpen this last rule for six shapes.

#pagebreak(weak: true)
== Six direct bounds

We first give an omission estimate. Suppose all but mass at most $a$ of the survivor law under $Q$ lies in at most $D V$ words. If $V>=1-a$ use $B(V,a)=1$. Otherwise
$ x_i<=B(V,a):=[1+frac(1,P)ln(a+V e^(1-V/(1-a)))]_+ . $ <g-omit>
Indeed if the omitted mass is $b<=a$, it adds at most $b$ to $K_i$ since $phi<=1$. On the retained words sum the tangent of $phi$ at $V/(1-b)$ with weights $Q_X$. This adds at most $V e^(1-V/(1-b))$. The sum increases with $b$ since $u^2 e^(1-u)<=1$ for $0<=u<=1$. Write $B(V)=B(V,0)$.

*One singleton cut.* For $n=7,8,9$ and $j=1$, first suppose a balanced cut has $q>=0.16$. Pair orientations along it. If the high member has volume $D V$, bound the pair by $min(1.09,B(V)+B(2V/3))$ by Eq.~#er(<g-edge>). Otherwise each balanced cut has a high site of mass below $0.16$. In a cell with $b$ balanced highs omit one such site on each of any $t$ of them. The omitted mass is at most $0.16t$ by the union bound. Use the minimum over integers $0<=t<=b$ of $B(V(2/3)^t,0.16t)$. When $t=7$ or $8$ use the first branch, with bound one.

*Switching a singleton cut.* For $(n,j)=(7,4),(7,6),(8,4)$, distinguish one singleton cut and pair the orientations along it. Let $theta$ be the largest $Q$ probability of a particular site on its high side. Suppose first that $theta<=2/3$. We claim that the sum of the two refunds in units of $P$ is at most one.

Consider an active pair $i,j'$ with $i$ high. The proof of Eq.~#er(<g-local>) still applies. Now $y$ ranges over four high endpoints, and the low side has just one site, so $Z_y=min(1,c_y/m_(j'))$. Consequently
$ sum_y Q_y Z_y <= frac(theta m_i,m_(j')) <= frac(2 A_i,3 A_(j')). $
Jensen's inequality with the actual masses $Q_y$ gives a loss at least
$ L(B_i,B_(j'),min(1,frac(2 A_i,3 A_(j')))). $
This suffices by the first test in Eq.~#er(<g-edge>), which needed only $3 dot 0.20$ times this lower bound. If either cell is inactive the claim follows from the individual cap.

Use $min(1,B(V)+B(V/4))$ for such a pair with high volume $D V$. When $theta>2/3$, retain the most probable high site. This restricts the high member to a quarter of its box while omitting mass at most $1/3$. The pair then contributes at most $B(V/4,1/3)+B(V/4)$.

For each direct calculation, count high singleton and balanced sides among the remaining positions. For $j'$ singleton cuts and $k'$ balanced cuts this gives multiplicities $binom(j',a)binom(k',b)$ and remaining volumes $4^a 3^b 2^(k'-b)$. In a paired sum restore the distinguished high factor to get $D V$. The following bounds on the sums precede division by $2^n$. Use the larger entry for each shape.

#align(center)[#table(columns: 4, align: right,
 rule, table.header([$n$], [$j$], [Paired at the stated threshold], [Other case]), mid,
 [7], [1], [35.998699], [36.167801],
 [8], [1], [68.521220], [63.923487],
 [9], [1], [137.473471], [134.991441],
 [7], [4], [30.834297], [19.144181],
 [7], [6], [28.114321], [22.057161],
 [8], [4], [62.989237], [45.299554], rule)]

== Arithmetic and totals

The checks in `checks/opposite_chains.py` use the scalar helpers in `checks/flag_geometry.py`. For the projection comparisons enclose square roots on a $10^(-12)$ grid. Use the exponential series through degree 46 on $[0,5]$ with a geometric tail of ratio $x/48$ starting at term 47, and reciprocals for negative arguments. For $x>=1$ put $t=(x-1)/(x+1)$. Sum $2t^j/j$ over the odd powers through 89 and bound the remainder by $frac(2t^91,91(1-t^2))$. Use reciprocals below one.

For Eq.~#er(<g-rare>) and the direct sums use exponential upper bounds on $[0,1]$ through degrees 18 and 28, respectively, adding twice the next term. For Eq.~#er(<g-omit>) take the bound one if the upper argument $x$ of the logarithm is at least one. Otherwise use twice the first five terms of the series for $"atanh"((x-1)/(x+1))$ as an upper bound on $ln x$. Increase interior bounds to the next multiple of $10^(-7)$.

#figure(
 table(columns: 9, align: right,
  rule, table.header([$n$], [$(j,h)$], [Mean], [$n$], [$(j,h)$], [Mean], [$n$], [$(j,h)$], [Mean]), mid,
  [7], [(1, 0)], [282561], [13], [(0, 13)], [209473], [19], [(0, 19)], [176198],
  [8], [(3, 0)], [272576], [14], [(1, 0)], [218962], [20], [(1, 19)], [183656],
  [9], [(1, 0)], [268503], [15], [(0, 15)], [203473], [21], [(1, 20)], [169050],
  [10], [(1, 0)], [250948], [16], [(1, 15)], [197007], [22], [(1, 21)], [175056],
  [11], [(2, 0)], [246957], [17], [(0, 17)], [190951], [23], [(1, 22)], [167048],
  [12], [(1, 0)], [233649], [18], [(1, 17)], [191006], [24], [(1, 23)], [165296], rule),
 caption:[Upper bounds on $d^(-1)sum_i x_i$, rounded up in millionths. The indicated singleton and strong balanced counts maximize the bound among all $frac((n+1)(n+2),2)$ choices.],
) <g-table>

Let $mu_n$ be the indicated mean bound, the tabulated integer times $10^(-6)$. Appendix D gives
$ Delta>=P(1-J mu_n)>0.000781n quad (J<=3.0007). $
The last comparison uses the rounded bounds in the table. #endproof

#pagebreak(weak: true)
= Prediction from the loss for 25 or more flags <app-h>

The proof uses five cosine polynomials and two affine functions of the sorted reciprocals of endpoint inclusion probabilities. It takes advantage of the order of the measurements twice. A prediction at a given loss can be tested at a fixed survivor instead. And after bounding each report likelihood by its maximum, we can average the independent orientation coins before taking absolute values. The resulting expressions contract with the length of the collection.

== A prediction with two normalizations

Fix $s,r$ in the hypothetical experiment of Eq.~#er(<prelaw>) and call the conditional pair law $Q$. At a pair prefix $a_(< i)$ let $u_i (j)$ be the conditional probability that the next pair contains name $j$. The sum on each side of the next cut is one. At a fixed loss word, predict the first survivor on the opposite side by this marginal. The survivor and loss identify the pair, so the prediction can be continued. Thus
$ T=product_(i=1)^n u_i (x_i) $
is a normalized forecast of $X$ given $E,s,r$. Continue arbitrarily with normalized predictions on null prefixes. On the actual law $T>0$ almost surely. Cross entropy gives $Y<=bb(E)[-ln T]$.

Now hold the survivor word fixed. For each prefix, divide the conditional pair probabilities on the edges containing $x_i$ by $u_i (x_i)$. This leaves a normalized distribution of the next lost name, or no continuation when the denominator is zero. Thus the sum of $Q(a)/T$ on compatible supported pair words is at most one. In Eq.~#er(<weights>), multiply by $1/T$ and sum on those pairs. This gives at most $2^(-n)b_s (x)mu_s (r)$. Summing over $r,s,x$ gives $bb(E)(1/T)<=D$, using the same likelihood at every hidden pair with that survivor.

Write $Z=-ln T-ln D$. For $lambda>0$ we have
$ bb(E)e^Z<=1, quad Delta>=-bb(E)Z>=bb(E)[-Z+lambda(e^Z-1)]. $ <h-moments>
For each row of @h-prices take a cosine polynomial $L$ with nonnegative weights $h_j$ satisfying
$ L(x)=sum_(j=0)^22 h_j cos(j x/2)>=0, quad
  -x+lambda(e^x-1)+e^(x/2)L(x)>=c_0 $ <h-scalar>
on the entire real line. We give the coefficients and the checks below. It remains to bound $bb(E)[e^(Z/2)L(Z)]$. The first inequality in Eq.~#er(<h-scalar>) lets us replace every likelihood $b_s (x)$ in this expectation by its maximum over the full survivor alphabet. The sum of these maxima is $J$. For each answer we are now back to the hypothetical reply law for that answer, with fair orientations independent given the pair word.

== Keeping one frequency throughout

At a realized pair let $v>=w$ be the reciprocals of the two endpoint inclusion probabilities, in decreasing numerical order. Put
$ M=frac(sqrt(v)+sqrt(w),sqrt(10)), quad z=frac(1,2)ln(v/w),
 quad H_j (z)=frac(abs(1+e^((1+"i" j)z)),1+e^z), $
where $"i"^2=-1$. Given the whole pair word, average the complex exponential $e^((1+"i" j)Z/2)$ over the orientations. The modulus is the product of $M H_j (z)$ over the positions. Indeed a single fair choice gives the modulus of the sum of the two complex powers $v^((1+"i"j)/2), w^((1+"i"j)/2)$ divided by $sqrt(10)$. The normalizing phase has modulus one. Bound the real part by the modulus for each frequency, using $h_j>=0$.

Before sorting, the conditional mean of a reciprocal on each side is the number of its supported names. By concavity, at any prefix
$ bb(E)[M thin bar.v thin A_(<i)]<=rho:=frac(sqrt(3)+sqrt(2),sqrt(10))<0.99494. $
Use $H_j<=1$ on the last $n-m$ positions and average these factors out backwards. This costs $rho^(n-m)$. On the first $m$ positions all factors in a term still have the same $j$.

Use two prices, indexed by $b=1,6$,
$ W_b=frac(1,2)+frac(v+b w,6+4b). $
Each has conditional mean at most one. Indeed sorting can only decrease $v+b w$ compared with placing the larger side first. In that order the conditional mean of the numerator is at most $max(3+2b,4+b)=3+2b$. By successive conditioning the product of $m$ copies of the same price has expectation at most one.

Let $t=e^z$ and $a_b=(t^2+b)/(3+2b)$. Minimizing $W_b/M$ at fixed $t$ gives $w=max(1,1/a_b)$. Write the minimum as $P_b (t)$. Then
$ P_b (t)^2=frac(10,(1+t)^2)cases(
 a_b & quad a_b<=1,
 (1+a_b)^2/4 & quad a_b>=1.
) $ <h-price>
The finite inequality to verify on #emph[every] list $z_1,dots,z_m>=0$, with $t_i=e^(z_i)$, is
$ sum_j h_j product_(i=1)^m H_j (z_i)
  <= K (alpha product_(i=1)^m P_1 (t_i)
       +(1-alpha)product_(i=1)^m P_6 (t_i)). $ <h-list>
Multiply by the product of the $M$ factors. Each product on the right is now at most the corresponding product of prices. Taking expectations proves
$ Delta>=c_0-J K rho^(n-m). $ <h-main>

#figure(
 table(columns: 7, align: right,
 rule, table.header([Lengths $n$], [$m$], [$c_0$], [$lambda$], [$K$], [$alpha$], [Rectangles]), mid,
 [25–29],[24],[0.12211980],[0.94287444],[0.0339],[0.370],[24,099],
 [30–41],[30],[0.11439730],[0.94912878],[0.0290],[0.465],[1,872],
 [42–69],[42],[0.09899780],[0.95599470],[0.0170],[0.610],[8,236],
 [70–164],[70],[0.21313700],[0.90541047],[0.0440],[0.710],[426],
 [165–234],[165],[0.38747230],[0.82940847],[0.0500],[0.790],[203], rule),
 caption:[Parameters for Eqs.~#er(<h-scalar>) and~#er(<h-list>). The last column counts accepted rectangles after subdivision, identifying transposes.],
) <h-prices>

The restriction $w>=1$ in Eq.~#er(<h-price>) matters. If we kept the first branch everywhere, at $m=24$ we could take four contrasts tending to infinity and the other twenty zero. The left side of Eq.~#er(<h-list>) would tend to $0.124509654$, and the right side to $0.0339[4(0.37)+0.63(2/3)^2 (7/6)^10]<0.095$. This tests the proposed inequality on lists. Such a list need not realize an optimal physical experiment.

== A direct check with two distinct contrasts

Divide Eq.~#er(<h-list>) by the product of the first prices. On any given finite list consider varying its empirical weights, keeping the mean of $ln(P_6/P_1)$ fixed. The right side is constant. The left side is a sum of exponentials of linear functions of the weights, hence convex. Here all $H_j$ are positive at finite $z$, including zero. An extreme point has at most two positive coordinates, by the two equalities including total weight. It suffices to check any two contrasts with #emph[real] multiplicities summing to $m$.

Take closed intervals in $[0,2]$ and one tail. On each interval take lower bounds for $P_b$ and upper bounds for $H_j$. From Eq.~#er(<h-price>), $P_1$ increases, and $P_6$ decreases then increases with minimum $sqrt(10)(sqrt(22)-1)/15$ at $t=sqrt(22)-1$. Thus a price minimum on the enlarged interval for $t$ uses an endpoint or this minimum. On the tail $z>=2$ use $t=e^2$ for both prices and $H_j<=1$. On a finite interval $[l,r]$ use
$ H_j (z)^2=1-frac(2t,(1+t)^2)(1-cos(j z)). $
Use the prefactor at the upper bound on $t$ and bound the cosine by the larger endpoint upper bound plus $j^2 (r-l)^2/8$, capped at one. The second derivative bound justifies this chord error.

For these two intervals start with all $m$ copies of one contrast, or all of the other. At any two multiplicities let $u,v$ bound the respective left sides above. Let $a,b$ and $c,d'$ bound the two summands on the right below, in the same units. Require $a+b>=u$ and $c+d'>=v$. At fraction $s$ between the multiplicities, each summand on the right has a geometric lower bound from its endpoints. The left side is bounded above by $u^(1-s)v^s$ by Hölder's inequality. Thus it suffices to check
$ frac(a c,(1-s)c u+s a v)+frac(b d',(1-s)d' u+s b v)>=1 quad (0<=s<=1). $ <h-harmonic>
These are the harmonic lower bounds on the geometric interpolants of the two ratios. Clear denominators and write the difference as $A(1-s)^2+B s(1-s)+C s^2$. The endpoints give $A,C>=0$. Check $B>=0$ or $B^2<=4A C$. The endpoint tests alone can fail to cover the interior. For $u=v=100$ with $(a,b)=(400,1)$ and $(c,d')=(1,400)$ the two geometric interpolants sum to only 40 halfway across.

On failure of Eq.~#er(<h-harmonic>) bisect the multiplicity interval and bound each product at the midpoint by the geometric mean of its endpoint bounds, with directed rounding. An unsuccessful endpoint or a failure after twelve bisections requires a smaller contrast rectangle. Start with the finite square, the finite interval paired with the tail, and the two tails together. Bisect the longer finite interval, or both intervals on a diagonal square. Exchanging the two axes only reverses the multiplicities. Reaching the grid limit without success aborts the proof.

== Checking the length intervals

With $J<=3.0007$ and $rho$ replaced by 0.99494, the bound in Eq.~#er(<h-main>) exceeds $0.000781n$ by more than $0.000078$ nats at both endpoints of each range in @h-prices. Concavity gives the result throughout. Finally, the zero frequency alone gives $bb(E)e^(Z/2)<=J rho^n$. Jensen's inequality and Eq.~#er(<h-moments>) yield $Delta>=-2ln(J rho^n)$. Since
$ 3.0007 (frac(0.99494,1-0.000781/2))^235 < 1, $
the same strict conclusion holds for every $n>=235$.

#pagebreak(weak: true)
== Coefficients and reproducible arithmetic

#figure(
 table(columns: 6, align: right, inset:(x:6pt,y:2.2pt),
  rule, table.header([$j$], [$m=24$], [30], [42], [70], [165]), mid,
  [0], [15793609], [10971962], [5722492], [17809162], [43913959],
  [1], [0], [5653513], [10369348], [33850010], [84816182],
  [2], [27016006], [19538871], [10936337], [32835239], [76998102],
  [3], [5284514], [7725239], [9837782], [29725535], [66508402],
  [4], [16776581], [14588346], [9858044], [26983840], [54533329],
  [5], [11609675], [9761903], [8763318], [23116932], [41645513],
  [6], [6910862], [9248834], [8430417], [19128915], [29001588],
  [7], [14347222], [10720364], [7321992], [15200904], [18049934],
  [8], [1416817], [4661539], [6824462], [11252999], [9596664],
  [9], [12044284], [10306020], [5714096], [8492553], [3872376],
  [10], [292723], [1473629], [5195204], [5337623], [875370],
  [11], [7210909], [8512368], [4115051], [3794946], [0],
  [12], [806956], [0], [3685475], [1702691], [0],
  [13], [2999975], [5656036], [2668087], [1062184], [0],
  [14], [921387], [0], [2408617], [0], [92391],
  [15], [667327], [2578420], [1479390], [0], [556762],
  [16], [410807], [505839], [1422118], [0], [1069626],
  [17], [0], [522321], [622948], [0], [1111354],
  [18], [0], [452163], [719799], [0], [695522],
  [19], [0], [0], [142211], [0], [252507],
  [20], [0], [0], [252357], [140599], [41867],
  [21], [0], [0], [0], [145667], [0],
  [22], [0], [0], [0], [202665], [0],
  rule),
 caption:[The integers $10^9 h_j$ in Eq.~#er(<h-scalar>), read down each column.],
) <h-coeff>

Here are the scalar checks for @h-coeff. Convert $L(x)$ to a polynomial in $u=cos(x/2)$ by $T_0=1,T_1=u,T_(j+1)=2u T_j-T_(j-1)$. Check the identity against the binomial expansion of the real part of $(u+"i" sqrt(1-u^2))^j$ summed with the weights at 33 distinct rational points. The degree is at most 22. On $[-1,1]$ convert to the Bernstein basis, bisecting dyadically until all coefficients on each subinterval are nonnegative.

For the second inequality of Eq.~#er(<h-scalar>) multiply the difference by $e^(-x/2)$ on $[-3,3]$. The function
$ L(x)+lambda e^(x/2)-(lambda+c_0+x)e^(-x/2) $
has second derivative bounded above by $(sum_j h_j j^2+5(lambda+7))/4$, using $e^(3/2)<5$. Require both endpoint values on each subinterval to cover this bound times squared width divided by eight. Bisect on failure. On each outer ray check the scalar expression without the nonnegative reward by its endpoint and derivative sign.

The program `long_flags.py` imports the coefficients, scalar verification and elementary enclosures of `three_answers.py`. Enclose exponentials for arguments of magnitude at most three by Taylor sums through degree 32, adding one final term of the same size for the positive remainder. Use reciprocals at negative arguments. For cosine use the corresponding alternating bounds through degree 32 and the recurrence for multiples. These calculations round out at scale $2^(max(60,m+32))$. The contrast grid has spacing $2^(-20)$. Round outward to multiples of $2^(-80)$ for $t$, the prices, the angular factors and their products at the tested multiplicities. Use integer square roots for the bisections. The weighted comparisons in Eq.~#er(<h-harmonic>) use units of $10^(-12)2^(-80)$.

This completes Theorem 4. #endproof

#pagebreak(weak: true)
= Four flags and four axes <app-i>

We prove Theorem 5. The ordered bound uses a price that can only decrease in sum when either laboratory divides its list of weights. We average four ways of arranging the same words in a table. The average pays for mismatches, controls the effect of unequal weights and lets us use subadditivity on an auxiliary uniform law. At the end we give a complete product instrument whose yield exceeds the bound.

== A price on the two lists

Condition on the announced preparation in Section~#sec(<model>). Start with lists $alpha=p$ on pair words and $beta=1$ on survivor words. At a report multiply $beta$ by its likelihood. At a reply multiply $alpha$ by its conditional likelihood. Continue by reading the sides and then the opposite endpoints as in Proposition 1. Each step divides one list into lists summing to it entrywise, leaving the other fixed.

Choose one coordinate for rows and the other three for columns. Write a pair word as $(T,U)$ and a survivor word as $(i,j)$. The two incidences are $i in T$ and $j in U$, the latter required coordinatewise. Sum $alpha(T,U)beta(i,j)$ over both incidences to get the matched mass $pi$, and with only the row or only the column condition to get $pi_R,pi_C$, respectively. For each $T,j$ put
$ A=sum_U alpha(T,U), quad Q=sum_(U\: j in U) alpha(T,U), quad
  C=sum_i beta(i,j), quad V=sum_(i in T) beta(i,j). $
Use the following local constants, with every decimal exact,
$ k=36, quad h=11/2, quad K=k-1, quad H_0=h-1, quad L=0.00291, \
 (a,b,c,d)=(0.0233081875,2.59067639453125,0.0327957,0.00504885). $
Set $f=A-k Q$, $g=C-h V$ and $G_0=sum_(T,j)(f g-[-f]_+[-g]_+)$. For $G_1$ exchange rows with columns and $k$ with $h$. Define $P$ as the average over the four choices of row coordinate of
$ a norm(alpha)_1 norm(beta)_1+b pi+c pi_C+d pi_R+frac(L,2)(G_0+G_1). $ <i-price>
The subtracted product is convex in each list separately. Thus $P$ is separately concave and homogeneous of degree one, hence superadditive in each list. At the root $pi=16$, $pi_C=40$, $pi_R=250$ and the second factors are $5-2h$ and $125-8k$, both negative. Both sums are nonpositive. Consequently
$ P/16<=frac(625,16)a+b+frac(5,2)c+frac(125,8)d=3.66203<frac(10,3)ln 3. $ <i-root>
On unit point masses with $j<4$ incidences the average is
$ a+d j/4+c bold(1)_(j=3)/4+L(1-h j/4-k bold(1)_(j=3)/4)>0. $
At a match it is $D_*=a+b+c+d$. This proves positivity whenever both lists are nonzero, including paths of zero probability.

At a leaf with loss $e$, label Alice's list by the other sites $u$ of her pairs $e union u$, writing it as $z_u$. Bob's list $t_u$ lies on the same box of sides opposite to $e$. Keep entries present in only one list. Incidence now means equality on the indicated coordinates. Each axis has at most four labels. For a choice of row coordinate, $G_0$ uses
$ f=z_(i+)-k z_(i j), quad g=t_(+j)-h t_(i j), $ <i-cross>
where $+$ signifies summation. For $G_1$ interchange the lists in Eq.~#er(<i-cross>) without transposing. By Eq.~#er(<weights>) the leaf probability is $pi/16$. Thus it suffices to prove for every such pair of nonnegative real tables
$ P(z,t)>=pi H(q), quad pi=sum_u z_u t_u, quad q_u=frac(z_u t_u,pi), $ <i-claim>
with zero right side at $pi=0$. Indeed the sum of the leaf prices is at most the root price, and Proposition 1 identifies the mean entropy with $Y$.

== Contact and deletion

Suppose Eq.~#er(<i-claim>) fails. Add $epsilon sum_(u!=v) z_u t_v$ to $P$, choosing the least $epsilon>=0$ that makes the bound true everywhere. Such a coefficient exists since Jensen, Cauchy–Schwarz and $ln a<=a-1$ give
$ pi H(q)<=2 pi ln sum_u sqrt(q_u)<=norm(z)_1 norm(t)_1-pi. $
Normalize both lists to unit sum. By compactness and continuity, including at $pi=0$, the least coefficient is positive and gives equality somewhere. Positivity forces $pi>0$ there. A one-sided entry could be dropped at strictly positive savings by superadditivity. Rescale to $pi=1$ on the common support of size $m$. Since $P>=D_* pi$ and $D_*>ln 14$, we have $m>=15$.

Multiply both entries at one cell of mass $q$ by $s>=0$. Subtract $D_0 q s^2$, where $D_0=D_*+L K H_0$, from the augmented price. This removes the quadratic in its bilinear part. At this cell the two positive parts in each subtraction are nonnegative, convex and nondecreasing in $s$, so their product is convex. Elsewhere at most one factor varies. The resulting concave function touches the entropy times mass, less the same quadratic, from above at one. The tangent of the latter there is therefore an upper bound at zero. This gives
$ -2q ln q<=-q ln q-(1-q)ln(1-q)+D_0 q. $
Hence $-ln q<D_0+1<ln 61$ and $m<=60$.

*Fixing the signs.* For each axis and each of the two orientations in Eq.~#er(<i-cross>), mark a crossing if $f>=0$ or $g>=0$. A marked term equals $f g$, an unmarked term zero. Missing cells are marked in both orientations. Freeze the marks at contact. This gives a bilinear form $sum_(u,v) B_(u v) z_u t_v$ for the original price there. It is a local upper bound, since an unmarked term stays zero nearby and a marked term is always at most the full product. With $B'$ including the added coefficient, differentiation on the support gives
$ -q_u ln q_u=sum_v B'_(u v) z_u t_v=sum_v B'_(v u) z_v t_u . $ <i-deriv>
Indeed the derivative of mass times entropy in a cell mass is minus the log of its probability.

For a cell with $N$ marks among the eight, $B_(u u)=D_*+frac(N L K H_0,8)$. For $u!=v$ take, in each split, the corner in $u$'s row and $v$'s column, then the opposite corner in $v$'s row and $u$'s column. In $B_(u v)$ count orientation zero at the first and orientation one at the second. Reverse these for $B_(v u)$. By expansion each counted mark adds
$ frac(L,8)(1-h bold(1)_"same row")(1-k bold(1)_"same column"). $ <i-marks>
This holds also when the corners are the endpoints. Call cells differing on just one axis neighbors. They share three rows and one column across the four splits. Giving them every negative mark gives the positive point bound at three incidences. Other distinct cells share at most two rows and no column, so both coefficients are at least $A_f=a+(d-L H_0)/2>0$.

== Bounding the largest entry

Put $x_u=sqrt(m q_u)$, $X=max_u x_u>=1$, $T=sum_u x_u$ and let $ell$ be $sqrt(m/61)$ rounded down to five decimal places. From $(X-x_u)(x_u-ell)>=0$ we get
$ T>=m frac(1+ell X,ell+X). $
Fix a maximizing cell $u$ with $N$ marks. Against a distinct non-neighbor both directed coefficients are at least
$ F_N=a+d/2-frac(L H_0,8)(2+min(N,2)). $
In each shared row the other endpoint can supply one negative mark per direction. The chosen endpoint supplies at most $min(N,2)$ in each direction over those rows. Using two shared rows is conservative since $d<L H_0/2$.

Let $p_(l,o)$ indicate a mark at $u$ on axis $l$ in orientation $o$. For a neighbor on axis $i$, give the other endpoint every negative mark. Equation~#er(<i-marks>) gives the two lower bounds, for $o=0,1$,
$ N_(i,o)=a+frac(3d+c,4)-frac(L,8)(K+3 H_0+K p_(i,o)+H_0 sum_(l!=i) p_(l,1-o)). $
These lie in $(0,A_f)$. For each $N$ minimize $3 sum_i sqrt(N_(i,0) N_(i,1))$ over the eight-bit patterns of weight $N$, rounding each square root down to eight decimal places. Call the result $W_N$.

Average the two equalities in Eq.~#er(<i-deriv>) and use the arithmetic–geometric mean inequality, dropping the added coefficient. After division by $q_u$ each other cell contributes at least $sqrt(B_(u v) B_(v u)) x_v/X$. Start at $F_N$ for the coefficient and charge each possible reduction for a neighbor at $x_v/X=1$. There are at most three neighbors per axis. Hence
$ ln(m/X^2)-D_*>=frac(N L K H_0,8)+F_N (frac(m(1+ell X),X(ell+X))-13)+W_N. $ <i-max>
The difference left minus right decreases strictly for $X>=1$. Indeed $w=(1+ell X)/(X(ell+X))<=1$ satisfies
$ -X w'/w=1+frac(X(1-ell^2),(X+ell)(1+ell X))<=frac(2,1+ell), $
and the check below gives $m F_N<1+ell$. At sizes 15 through 20 all nine tests fail already at one. At each larger size choose $U$ where all fail, so $X<U$. Let $T_0$ bound $T$ below by using $U$ in place of $X$ and rounding down. We will have $T_0>16U$.

== The cost of unequal weights

Rescale reciprocally so that
$ z_u=frac(x_u e^(y_u),sqrt(m)), quad t_u=frac(x_u e^(-y_u),sqrt(m)), quad sum_u x_u y_u=0. $
In $m P$ keep the marks fixed at their actual values. At $y=0$ one split contributes, before averaging,
$ x^"T" M x+sum_u frac(n_u L,2)(k x_u-R_u)(h x_u-C_u), $ <i-equal>
where $R_u,C_u$ are the row and column sums of $x$ and $n_u$ counts the marks in this split alone. Sums over $u$ now run on the support. The symmetric matrix $M$ has entries $a$, plus $b$ on the diagonal, $c$ for a column coincidence, $d$ for a row coincidence and $L/2$ per missing opposite corner. Indeed a missing crossing is marked twice and contributes the product of the row and column sums times $L$.

Take the tangent at $y=0$ in this frozen expression for the price. In the average, a directed term has coefficient $B_(u v) x_u x_v$ multiplying $exp(y_u-y_v)$. Reserve $A_f$ from each direction of each unordered non-neighbor pair, using $2 cosh w-2>=w^2$ on the reserved part and the exponential tangent on the nonnegative remainder. This gives an additional lower bound
$ A_f sum_u x_u y_u^2 (T-sum_"axes" C_u). $
Indeed the sum of $x_u x_v (y_u-y_v)^2$ over all unordered pairs is $T sum_u x_u y_u^2$. Each neighbor pair belongs to one column on one axis. Within a column the sum is $C sum x_u y_u^2-(sum x_u y_u)^2$. Thus we can use the average over splits of $sum_u Y_j x_u y_u^2$, where $j$ now denotes the column degree at $u$ and
$ Y_j=A_f (T_0-4j U)>0. $ <i-y>

The linear term in a split comes only from singly marked cells. Denote the row and column means of $y$ with weights proportional to $x$ by $overline(y)_R,overline(y)_C$. Writing $x=x_u$, $R=R_u$ and $C=C_u$, the first orientation gives by differentiation
$ frac(L,2)[R(h x-C)(y_u-overline(y)_R)-C(k x-R)(y_u-overline(y)_C)]. $ <i-linear>
The second gives its negative.

*Dividing the quadratic term.* Divide $Y_j$ according to @i-parameters. Assign $A_j$ to the row, with $A_1>A_2>A_3>A_4>0$. Keep $Y_j-A_j$ for the column. On a row of degree $r$ reduce the assignment to $alpha_j=min(A_j,D_r)$ where
$ D_r=min(A_1,A_4 max(1,4(r-16)/9)). $
Subtracting a column mean contracts the weighted sum of squares there. On a row, let $mu$ be the normalized $x$ weights. We use
$ sum mu alpha_j (y-overline(y)_R)^2<=I_r sum mu alpha_j y^2, quad
  I_r>= (sum mu alpha_j)(sum mu/alpha_j). $
In fact conjugating the centering map by the square roots of the weights $mu alpha_j$ gives $I-u v^"T"$ with $u_i=sqrt(mu_i alpha_(j_i))$, $v_i=sqrt(mu_i/alpha_(j_i))$ and $u^"T" v=1$. On their span take the first basis direction along $u$. The norm there is at most $norm(u) norm(v)$, and the map is the identity on the orthogonal complement.

With $p=D_r/A_4$, take
$ I_r=min(frac((1+p)^2,4p), 1+frac((m-r)U,r ell) max_(2<=j<=4) frac(D_r/alpha_j+alpha_j/D_r-2,j-1)). $ <i-inflate>
The first bound follows by averaging $(D_r-alpha_j)(alpha_j-A_4)/alpha_j>=0$ and using the arithmetic–geometric mean inequality. For the second, write the product of means as $(1-u)(1+v)$ with $u=1-bb(E)_mu [alpha_j slash D_r]$, $v=bb(E)_mu [D_r slash alpha_j]-1$, both nonnegative. Bound it by $1+v-u$. Degree one contributes zero to $v-u$, each weight is at most $U/(r ell)$, and the row sum of $j-1$ counts at most $m-r$ outside cells.

We may therefore use $x alpha_j/I_r$ and $x(Y_j-A_j)$ on the two squared centered differences in Eq.~#er(<i-linear>). Completing squares costs at most
$ E_(r j)=frac(L^2,16x)(frac(I_r R^2(h x-C)^2,alpha_j)+frac(C^2(k x-R)^2,Y_j-A_j)) $ <i-charge>
per singly marked cell. Omit the first term at $r=1$ and the second at $j=1$, where the corresponding centered differences vanish.

== A polynomial on three intervals

Write $V=sum_u (x_u-1)^2$, $g(x)=(2x^2 ln x-x^2+1)/(x-1)^2$, extended continuously at one. Take $rho<=g(ell)$ and $gamma=2/(3U)$. Since $sum x_u^2=m$,
$ m ln m-m H(q)>=rho V+sum_u gamma(x_u-ell)(x_u-1)^2. $ <i-entropy>
Indeed Taylor's integral remainder gives $g'(x)=4 integral_0^1 t(1-t)/(1+t(x-1)) dif t>=gamma$ throughout $[ell,U]$.

Let $s=R/r$ and $w=C/j$ be the ordinary row and column means of $x$. Write $D(s,x)=(s-x)^2+(s-1)^2$. Summing $D(s,x)$ over the support gives $V$ by orthogonal projection. The same holds for $D(w,x)$. Also $sum_"row" s(s-x)=0$. Use $sigma,tau$ from @i-parameters and set $theta_r=frac(1,5)max(0,min(38/25,(r-28)/9))$. For each $r,j$ find $e_(r j)>=0$ so that for $n=0,1,2$ marks in this split
$ &gamma(x-ell)(x-1)^2+sigma D(s,x)+tau D(w,x)+theta_r s(s-x) \
 &quad +frac(n L,2)(k x-r s)(h x-j w)-bold(1)_(n=1) E_(r j)>=-e_(r j). $ <i-local>
Take $x,s,w in [ell,U]$ with $s=x$ at $r=1$ and $w=x$ at $j=1$. By Cauchy–Schwarz on the row we may also impose $s<=sqrt((m-(m-r)ell^2)/r)$, rounding the bound up. These boxes include all possible real entries at contact.

#figure(
 table(columns: 5, align: right,
  rule, table.header([$m$], [$1000 lambda$], [$1000 sigma$], [$1000 tau$], [Row shares $100 A_j slash Y_j$, $j=1,dots,4$]), mid,
  [21–40], [380], [80], [180], [95, 61, 40, 23],
  [41–44], [210], [100], [220], [99, 75, 60, 40],
  [45–48], [250], [60], [130], [96, 63, 42, 28],
  [49–53], [200], [30], [90], [96, 63, 42, 28],
  [54–60], [90], [20], [15], [96, 63, 42, 28], rule),
 caption:[Constants for the weighted centering, cell inequality and remaining quadratic bound.],
) <i-parameters>

*Checking a box.* Multiply the left side of Eq.~#er(<i-local>) by $x$. The resulting polynomial has degrees at most $(4,2,2)$ in $(x,s,w)$. Recover its tensor Bernstein coefficients by rational interpolation at five, three and three equispaced points, respectively, including the ends. Use the same degrees for $x$, whose coefficients are all positive. The ratio of the polynomials is a weighted average of the corresponding coefficient ratios, since the basis functions are nonnegative and sum to one.

In units of $10^(-6)$ maintain the greatest adverse corner value seen, rounded up, starting at zero. A box is finished when the numerator coefficients are nonnegative or all coefficient ratios are at least minus the current charge including four extra units. Otherwise bisect the axis with greatest absolute second difference of successive numerator coefficients along a line. Use repeated adjacent averaging for the two half-interval Bernstein arrays. Return the final charge including the four units, taking the largest over the three mark counts. At $n=theta_r=0$ zero suffices directly. Set $e_(r j)=0$ also for impossible $r+j>m+1$.

== Six overlap quadratics

It remains to control $M$ and the charges using only the four row degrees. For one split put $v=x-bold(1)$ and take $t_0>=ln m$. Combining Eqs.~#er(<i-equal>), #er(<i-charge>), #er(<i-entropy>) and~#er(<i-local>) shows that $m(P-H(q))$ is at least the average over splits of
$ x^"T" M x-t_0 m+(rho-sigma-tau)V-sum_u e_(r j). $ <i-combine>
The missing-corner part of $M$ has entries in $[0,L]$. Its quadratic form on $v$ is at least $-(L m/2)V$. Indeed only opposite signs can lower the form. Bound the two absolute sums by Cauchy–Schwarz and use that the geometric mean of the sign class sizes is at most $m/2$. The all-pair, column and row matrices are positive semidefinite, so $v^"T" M v>=(b-L m/2)V$.

For a centering constant $eta$ set $delta=(M-(t_0+eta)I)bold(1)$. Check that the parameter in @i-parameters satisfies
$ 0<lambda<=rho+b-t_0-eta-L m/2-sigma-tau. $ <i-room>
Since $sum x_u^2=m$, the first three terms of Eq.~#er(<i-combine>) are then at least
$ m eta+sum_u (delta_u+2delta_u v_u+lambda v_u^2)
  >=m eta+sum_u (delta_u-delta_u^2/lambda). $ <i-square>

Sort the degrees $r_1<=dots<=r_4$, using zero for unused rows. Let $o_(i l)$ count columns meeting both rows $i,l$. In a uniformly chosen cell of a nonempty row $i$, let $I_l$ indicate whether its column meets row $l!=i$, and put $p_l=o_(i l)/r_i$. Write
$ w_l=c-L r_l/2, quad f_(i l)=c-L(r_i+r_l)/2, quad
 B_i=(a+L)m+b+c-t_0+(d-L)r_i. $
For a cell in this row the counts of missing opposite corners against all cells, on the two sides, are $m-r_i-sum_(l!=i)o_(i l)$ and $m-r_i-sum_(l!=i) r_l I_l$. Thus
$ delta_u=B_i-eta+sum_(l!=i) (w_l I_l-L r_i p_l/2). $
Its row mean is $B_i-eta+sum_(l!=i) f_(i l) p_l$ and its variance is at most $3 sum_(l!=i) w_l^2 p_l (1-p_l)$ by Cauchy–Schwarz.

Take $o^*_(i l)=min(r_i,r_l)$ for $f_(i l)<0$, zero otherwise. Use
$ beta_i=B_i+sum_(l!=i) f_(i l) o^*_(i l)/r_i, quad eta=frac(1,m) sum_i r_i beta_i, $
skipping empty rows. Expand the squared row mean about $beta_i-eta$. Bound the squared difference by $3 sum_(l!=i) f_(i l)^2 (o_(i l)-o^*_(i l))^2/r_i^2$. After multiplication by $lambda$, Eq.~#er(<i-square>) is therefore bounded below by
$ m eta lambda-sum_i r_i (beta_i-eta)^2 $
plus a quadratic for each unordered pair of nonempty rows. With $r=r_i$, $s=r_l$, $f=f_(i l)$, $z=o_(i l)$ and $z_*=o^*_(i l)$ this quadratic is
$ &2 f(lambda+2eta-beta_i-beta_l)(z-z_*)-3 f^2(1/r+1/s)(z-z_*)^2 \
 &quad -3 w_l^2 z(1-z/r)-3 w_i^2 z(1-z/s). $ <i-pair>

To subtract the charges in Eq.~#er(<i-combine>) in these units, put $e_i=max_(1<=j<=3) e_(r_i,j)$ and deduct $lambda sum_i r_i e_i$. Each degree-four column meets both rows 1 and 2. Hence also deduct $lambda z sum_i [e_(r_i,4)-e_i]_+$ in the quadratic for this pair. If either row is empty there are no such columns. Minimize these quadratics independently on $[0,min(r,s)]$ by endpoints and any interior minimum. Divide the resulting total by $m lambda$ to get a lower bound per unit mass in the average.

== Averaging and exact arithmetic

Choose a cell uniformly on the common support, independently of its actual probability. Its coordinate entropy for this split is $ln m-(sum_i r_i ln r_i)/m$. By subadditivity the four coordinate entropies sum to at least $ln m$. Thus we can add
$ xi_m (frac(1,m)sum_i r_i ln r_i-frac(3,4) ln m) $ <i-bonus>
to each lower bound. The average addition is nonpositive for $xi_m>=0$, with zero terms for empty rows. Use $xi_m=0$ through 41 and, starting at 42, use successive entries
$ 10^4 xi_m= &46,127,206,283,355,431,507,582,656,732, \
 &806,878,949,1056,1135,1222,1306,1389,1470. $

The program `four_axis.py` uses rational arithmetic. For $1<=u<=2$, set $z=(u-1)/(u+1)$ and enclose $ln u$ by twice the odd series through $z^33/33$ with remainder between zero and $2 z^35/(35(1-z^2))$. Reduce by powers of two and reciprocation. Round logs outward, $T_0$ down and $rho$ down from the lower evaluation of $g(ell)$, all in units of $10^(-10)$. Use the upper log for $t_0$ and lower logs on the positive terms of Eq.~#er(<i-bonus>). For Eq.~#er(<i-max>) use $t_0-2 ln X$ with a lower log of $X$, bisecting the grid of spacing $10^(-5)$ from one to two until adjacent points remain, keeping the excluded upper point for $U$. Use integer square roots, rounding the row mean upper bound up on the same grid and capping it at $U$. In Eq.~#er(<i-charge>) round $L^2 I_r/(16 alpha_j)$ and $L^2/(16(Y_j-A_j))$ up in units of $10^(-12)$ when used. Upward rounding may take the next grid point even at equality.

The check excludes 15 through 20 and enumerates every sorted nonnegative quadruple of sum $m$ for $21<=m<=60$. All 31,124 profiles satisfy Eq.~#er(<i-room>). Every adjusted lower bound exceeds $0.000089$, with the minimum at $(0,13,13,14)$. This contradicts contact, since even the original price strictly exceeds the entropy there. The margin applies only to possible contacts. The bound on the physical mean is Eq.~#er(<i-root>).

== A limitation of one split

Consider using just one row coordinate and a price of the form $sum_(T,j) A C Phi(Q/A,V/C)$, with zero terms when $A C=0$ and $Phi$ separately concave on the unit square. Require the price to cover every table in Eq.~#er(<i-claim>), including null ones. This test also permits adding the exchanged orientation with its own function. On the following inputs the two fractions reverse and the total weights at corresponding fractions agree, so we can absorb it into $Phi$ by swapping arguments.

Write $J(r,s)=Phi(1/r,1/s)$ with $1/infinity=0$, and set $B=125/8$, $D=5/2$. At the uniform root the price per match is $B D J(B,D)$. At a leaf let both lists be indicators of the same union of rectangles, each using $r_l$ columns and $s_l$ rows. Different rectangles share neither rows nor columns. With $m_l=r_l s_l$, $m=sum_l m_l$, the price per match must satisfy
$ sum_l (frac(m_l^2,m)J(r_l,s_l)+frac(m_l (m-m_l),m)J(infinity,infinity))>=ln m. $
Indeed a crossing in a rectangle has weight $m_l$ and fractions $1/r_l,1/s_l$. Crossings between rectangles give the second term. Distinct unit cells sharing a column give $J(1,infinity)>=0$.

By separate concavity the root price per match is at least the weighted mean of the six prices per match in @i-tests plus $frac(7,80)J(1,infinity)$.

#figure(
 table(columns: 4, align: (left,right,left,right), inset:(x:10pt,y:3pt),
  rule, table.header([Rectangles], [Weight], [Rectangles], [Weight]), mid,
  [$(43,1)$], [7/160], [$(19,2),(1,1)$], [117/5920],
  [$(19,2)$], [119/592], [$(13,3)$], [1553/2960],
  [$(13,2),(13,1)$], [621/2960], [$(10,4)$], [3/2960], rule),
 caption:[Six tests for one split. Each rectangle is specified by (columns, rows). Each support fits four rows and 64 columns.],
) <i-tests>

To verify this, split the coefficient of $J(B,D)$ between second arguments 3 and 2, always preserving the mean of the reciprocal of the varying argument. At $(B,3)$ split the first argument between 43 and 13. At $(43,3)$ split the second between $infinity$ and 1, then at $(43,infinity)$ the first between $infinity$ and 1. At $(B,2)$ split coefficient $2275/148$ between first arguments 19 and 13 and the remaining $75/296$ between 19 and 10. At $(13,2)$ split coefficient $1053/296$ between second arguments 3 and 1. At $(10,2)$ split the second between 4 and 1, then at $(10,1)$ the first between 13 and 1. Collecting terms gives the stated coefficients. The program `four_axis.py` checks the identities and bounds the weighted mean of $ln m$ strictly above $3.662637565326>(10/3)ln 3$. This limits the indicated class of prices. The mixture is a test of table inequalities.

== The complete unordered product instrument <i-products>

Now replace the two ordered kernels by a finite list of diagonal product operators, one per announced outcome $l$, with squared entries $alpha_l (A) beta_l (y)$. For each $l$ require its cuts to separate every $A$ with $alpha_l (A)>0$. Impose
$ sum_l alpha_l (A) beta_l (y)=1 quad "for every" A,y, $ <i-complete>
including incompatible inputs. The argument of Proposition 1 still gives the mean pure-row entropy after reading the sides and the opposite sites.

For fixed $l$ and loss $e$, let $U$ be the box opposite $e$. Write $z_x=p(e union x)alpha_l (e union x)$ and $t_x=beta_l (x)$ on $U$. The row probability is $pi/16$ with $pi=sum_x z_x t_x$. Its contribution to the mean of the quantity $K(q)$ in Eq.~#er(<cell>), for $q_x=frac(z_x t_x,pi)$ at $pi>0$, satisfies
$ frac(1,16)(sum_(x in U) sqrt(z_x t_x))^2 <= frac(1,16)sum_(x,y in U) z_x t_y. $
This includes zero rows. Fix $l,A$ with $alpha_l (A)>0$ and any $y$. There is exactly one orientation $x$ of $A$ whose side box contains $y$, since each pair is separated. It determines $e$. Thus summing the right side and applying Eq.~#er(<i-complete>) gives $5^4/16=39+1/16$. By Eq.~#er(<envelope>) with $lambda=ln(40/39)$ the mean entropy is at most
$ frac(15 ln 39+ln 40,16). $ <i-optimum>

For attainment start with the uniform physical input. Write $B(a,b,c,d)$ for a box of those lengths starting at zero on each axis, $B^+ (a,b,c,d)$ for one ending at 3 on each axis, and $F_m$ for the first $m$ words in lexicographic order, last coordinate changing fastest. Put $C_0=B(1,3,3,3)$. Use @i-orbits.

#figure(
 table(columns: 4, align: (right,left,right,right), inset:(x:6pt,y:3pt),
  rule, table.header([$1600p_C$], [Template $C$], [$m$], [Pair counts at distances 1–4]), mid,
  [48], [$F_39 (B(2,3,2,4))$], [39], [122, 271, 258, 90],
  [1412], [$F_39 (B(2,3,3,3))$], [39], [117, 264, 264, 96],
  [33], [$C_0 union B^+ (1,1,3,4)$], [39], [111, 216, 225, 189],
  [7], [$C_0 union B^+ (3,1,1,4)$], [39], [111, 198, 189, 243],
  [100], [$F_40 (B(2,3,3,3))$], [40], [120, 276, 280, 104], rule),
 caption:[Five templates of survivor words. Counts are for unordered pairs of distinct words at each Hamming distance. The probability $p_C$ includes the entire orbit.],
) <i-orbits>

Alice projects onto the pair words $(\{4 #sym.comma x_j\})_(j=1)^4$ for $x in C$, and Bob onto $C$. The cuts isolate 4. Use every simultaneous relabeling of the two laboratories by independent site permutations in each coordinate and a permutation of the four coordinates. For this group $G$ include one outcome per template and group element, multiplying the product projector by
$ sqrt(frac(20^4 p_C,m abs(G))). $
Each unscaled product retains exactly $m$ of the $20^4$ equiprobable histories. These have one common loss word and a uniform Schmidt law of rank $m$.

To check completeness, count inputs $(A,y)$ by the number $d$ of coordinates at which $y$ misses the pair. The group is transitive at each $d$. The full counts are $binom(4,d)20^(4-d)30^d$ since one coordinate gives 20 hits and 30 misses. In the original product a miss occurs exactly when the two template letters differ. The counts are therefore $m$ at zero and twice the entries of the last column of @i-orbits otherwise. Relabeling preserves these counts. Multiply these vectors by $frac(20^4 p_C,m)$ and sum. The result, checked also in `four_orbits.py`, is
$ (160000,960000,2160000,2160000,810000), $
exactly the full counts. All effects are diagonal, proving Eq.~#er(<i-complete>). The ranks 39 and 40 occur with probabilities $15/16$ and $1/16$, attaining Eq.~#er(<i-optimum>). This exceeds the target since $(39^15 dot 40)^3>3^160$. Equation~#er(<i-root>) precludes this performance in the order of Section~#sec(<model>). #endproof

#pagebreak(weak: true)
= Four stochastic answers on five and six flags <app-j>

We prove the five- and six-flag cases of Theorem 6 for every joint preparation and stochastic separating reply in Section~#sec(<model>). Fix four answer labels, padding with zeros if necessary. Put $N=5^n$, $D=N/2^n$ and $Delta=ln D-Y$. Use the completed likelihoods on all $N$ words and set
$ d_s (x)=[b_s (x)-1/2]_+, quad T=frac(1,N)sum_x sum_(s=1)^4 d_s (x), quad
  epsilon=frac(1,N)sum_x (1-sum_(s=1)^4 b_s (x)). $ <j-excess>
These are uniform averages. In particular $0<=T<=1/2$, since at most one answer can exceed half at a word. We will show
$ n=5 quad &==> quad Delta>0.0039685-0.02428 epsilon, \
  n=6, quad epsilon=0 quad &==> quad Delta>=frac(142009807,30300000000)+frac(376051,60600000000) T . $ <j-results>
At five flags even $epsilon<=1/400$ gives $Delta>0.0039078$. At six the constant exceeds $0.00468679$. Both estimates therefore give $Delta>0.000781n$ under the indicated restrictions.

With four labels a small deficit forces some likelihood to exceed half on many words. To bound the cost of this concentration, vary one letter of the survivor word. All answers see the same five letters. Even the position of the least likely letter for each answer will matter. The argument below compares real likelihoods along these lines, keeping the original common pair law across the orientations of each reply.

== What survives clipping <j-clip>

Draw the reply to each possible $s$ with its own law $mu_s$ from Section~#sec(<hypothetical>). Keep the notation $Q=pi_(s,r)$ of Eq.~#er(<prelaw>). In a box of orientation $i$ put $m_x=D Q_X (x)$, $b=b_s (x)$, $t=t_i=bb(E)_Q b$, and $P_i=frac(b Q,t)$ at positive $t$. In this appendix $d$ without indices denotes the excess $[b-1/2]_+$. For the cost $G_i$ of Eq.~#er(<d-cost>) write
$ psi(m)=1-m+m ln m, quad ell(b,t)=b ln(b/t)-b+t, quad
  c(m,b,t)=b psi(m)+m ell(b,t). $ <j-cost>
Put $c_x=c(m_x,b,t)$. Use $0 ln 0=0$, $ell(0,t)=t$, and omit the term multiplied by $m_x$ at zero mass. If $t=0$, every positive-mass word has $b=0$. Expanding the entropy gives
$ D G_i (b)=sum_(x in cal(B)_i)c_x+D t I_(P_i) (X;E), quad
  G:=⟨c_x⟩<=Delta, $ <j-exact>
where zero cells carry zero weighted information. Here $⟨w⟩=N^(-1) sum_(s,r) mu_s (r) sum_x w(s,r,x)$ uses each word's unique box at that reply. Indeed Eq.~#er(<d-exact>) sums the actual cell entropies with probabilities $mu_s (r)t/2^n$.

For $b^"c"=min(b,1/2)$,
$ D G_i (b)>=D G_i (b^"c")+sum_(x in cal(B)_i)d psi(m_x). $ <j-clipped>
To prove this, the sum of $m_x ell(b,t)$ divided by $D$ is $bb(E)_Q [b ln b]-t ln t$. With the likelihood capped at $a$, its derivative between knots of the cap is $Pr_Q (b>a) ln(frac(a,bb(E)_Q min(b,a)))>=0$ at positive mean. Use continuity at the endpoints. Also
$ t I_(P_i) (X;E)=inf_W sum_x Q_X (x)b_s (x) D_"KL" (Q_(E thin bar.v thin x) ∥ W), $
where $W$ ranges over loss laws and zero-weight terms are omitted. At positive $t$ the minimizing law is the loss marginal under $P_i$. The right side is nondecreasing in each likelihood. This proves Eq.~#er(<j-clipped>). Clipping here compares costs without changing the measurement.

Apply Eq.~#er(<d-bound>) to the four capped likelihoods, each with its own new loss marginal. The refund bounds in #link(<app-f>)[Appendix F], Eq.~#er(<f-targets>), hold at #emph[each] reply. No normalization across answers enters those bounds. With capped $t<=1/2$, the total refund deduction is at most $frac(2M,2^n)$. Each omitted answer has nonnegative cost. At five flags $f=0.0162$, $lambda=1-f$ and $M/32=12.8/3125$. Summing the box terms gives
$ Delta>=0.0162(1-T-epsilon)-2 dot 0.004096 . $ <j-five-clip>
At six flags keep all answers. Here $f=0.024$, $lambda=0.95$ and $M=0.4048$. In the box term the uniform capped mass is $1-T$. The coefficient $f+lambda-1=-0.026$ multiplies the actual capped mass $1-⟨m_x d⟩$ since $⟨m_x b⟩=1$. Hence
$ Delta &>=0.05(1-T)-0.026(1-⟨m_x d⟩)-2 dot 0.4048/64+⟨d psi(m_x)⟩ \
       &>=0.01135-0.024336 T+P_*, quad
  P_*=⟨d zeta psi(m_x/zeta)⟩, quad zeta=e^(-0.026). $ <j-six-clip>
Indeed $psi(m)+0.026m=zeta psi(m/zeta)+1-zeta$ and $zeta-0.95<0.024336$. We will use the remaining term $P_*$ in the line estimates.

== The mass on the two sides of a line <j-line>

Fix a direction $j$ and all other survivor letters. At each reply the five words of the resulting line $cal(L)$ fall into two boxes. The parts on the two sides of the cut have the same sum $H_j$ of $m_x$ on #emph[each] part. Either sum equals $D$ times the probability under $Q$ of the other survivor letters on their specified sides. We call either part a half, allowing unequal cardinalities. The parameter $t$ is constant on a half.

Let $u_x=N Pr(X=x)$ before the report and $u=frac(1,5)sum_(x in cal(L))u_x$. For each $s$ separately we have
$ bb(E)_(mu_s) m_x=u_x, quad bb(E)_(mu_s) H_j=frac(5,2)u. $ <j-mass>
Each pair word containing $x$ produces it in exactly one orientation. Now sum $mu_s (r) Q$ over replies to recover the preparation $p$. The second identity follows by adding both halves.

Allow a cost $C_(x,j)$ obtained by adding a term to $c_x$. Use a single $z>0$ on the line, independent of answer and reply. Write $m'=m_x/z$, $h=H_j/z$ and
$ C'_(x,j)=c(m',b,t)+frac(C_(x,j)-c_x,z). $
Since $psi(m_x)=z psi(m')+1-z+m_x ln z$, Eq.~#er(<j-mass>) and completeness over #emph[all] answers give
$ frac(1,5)sum_s bb(E)_(mu_s) sum_(x in cal(L)) C_(x,j)
 =1-z+u ln z+frac(z,5)sum_s bb(E)_(mu_s) sum_(x in cal(L)) C'_(x,j). $ <j-rescale>
The scale at six flags will be chosen without reference to $u$. This is useful even on very rare lines.

*The ordinary estimate on a half.* For total likelihood $B>0$ on the half, write $v_i=b/B$ at each of its letters $i$. The sum of $c(m',b,t)$ is bounded below by $B g_0 (v,h)$, with $g_0=1$ for $h=0$ or $h>=e |op("supp") v|$. Otherwise the positive root $K$ and cost are
$ sum_(v_i>0) exp(1-K/v_i)=h, quad
  g_0=1-h K=sum_(v_i>0) v_i (1-r_i e^(1-r_i)), quad r_i=K/v_i . $ <j-root>
For $b>0$, expand $c(m',b,t)=b+m't+m'b[ln(frac(m'b,t))-2]$. For any $k>=0$, adding $k m'$ to the last term bounds it below by $-t exp(1-k/b)$, by minimizing over $m'$. Take $k=B K$, or zero above the root range. The terms $m't$ sum to $h t$. At $b=0$ retain $m't$ alone. At $h=0$ the sum equals $B$ directly. A half of zero total likelihood has lower bound zero. The estimate is nonnegative since $r e^(1-r)<=1$.

== Five flags. The cost of a large line mass <j-five-tail>

Here take $C_(x,j)=c_x+(2/37)b[H_j-17]_+$. Inside one box put $W_x=frac(1,5)sum_(j=1)^5[H_j-17]_+$ on the lines through $x$, and $tau=16.14$. We claim
$ sum_x W_x b<=tau sum_x c_x, quad
  frac(1,5)sum_j ⟨C_(x,j)⟩<=(1+frac(2tau,37))G. $ <j-five-budget>
The five box lines meet only at $x$. At $m=m_x<=17$, if any line exceeds 17, its excess equals its mass away from $x$ minus $17-m$. Summing only over such lines gives $5 W_x<=D-m-(17-m)=D-17$, so $W_x<=tau$. Always $W_x<=D-17$.

At positive $m,t$ the minimum of $tau c(m,b,t)-W_x b$ over $b>=0$ is
$ tau t [m-exp(1-frac(1-W_x/tau,m))]. $
At $m=0$ the original difference is nonnegative, and $t=0$ is immediate. For $m>=4$ the bracket is at least $m-4$. The exponential is at most $e$ up to $m=17$ and at most $exp(1+frac(D-17-tau,17tau))<4$ above. For $0<m<4$ the bracket is concave in $W_x$, nonnegative at zero and at least $-3$ at $tau$. It is therefore at least $-frac(3 W_x,tau)$. A box line with $H_j>17$ has at most four entries, at most three below four, and $sum [m-4]_+>=H_j-16$. In each direction the negative terms consume at most $9/tau$ of the available positive terms. Average over directions to obtain Eq.~#er(<j-five-budget>).

If $u>=17/21$ use $z=u$. The normalized total $h$ has mean $5/2$ for each answer, and $[H_j-17]_+/z>=[h-21]_+$. Thus the ordinary estimates on the two halves, plus a fee $frac(2[h-21]_+,37)$ per unit of likelihood, are available in Eq.~#er(<j-rescale>). We treat smaller $u$ directly below.

== Six flags. Sharing a word cost between directions <j-six-transfer>

At six flags use $eta=0.515$, $rho=0.895$, $kappa=0.43$, $L=42.4$, $nu=4.5$ and $V=10$. For each word of a fixed box put
$ R_x=bb(1)_(m_x<=2) [rho b+kappa d-V t]_+, quad
  C_(x,j)=c_x+eta d zeta psi(m_x/zeta)+(H_j/L-1) R_x. $ <j-reserve>
The same $R_x$ is used in all six directions. The box lines through $x$ meet only at $x$, so $sum_j H_j<=D+5m_x<=6L$ wherever $R_x>0$. In particular
$ frac(1,6) sum_j ⟨C_(x,j)⟩<=G+eta P_* . $ <j-six-budget>

Call a letter #emph[won] by $s$ if $b_s>1/2$ there. A line without a win is #emph[quiet]. In Eq.~#er(<j-rescale>) allow any $z_0<=z<=1.12$, where $z_0=0.9535$ on a quiet line and $0.945$ otherwise. Define the linear charge
$ W(b,d,h)=(1-rho/z_0)b+(rho b+kappa d)h/L . $ <j-linear>
For each half the sum of $C'_(x,j)$ is bounded below as follows. For $h<18$ use the smaller of the ordinary estimate from Eq.~#er(<j-root>) and $sum W$ on the half. For $18<=h<=D/z_0$ use $sum W$ alone. The choices on opposite halves may differ.

*Before the adjustment by $R_x$.* We first prove
$ c(m',b,t)+frac(eta d zeta,z)psi(z m'/zeta)
  >=m't+b+frac(kappa d,z)-nu t . $ <j-before>
This is immediate at $b=0$. For $b>0$ put $y=eta d/b<=eta/2$. Subtract $m't$ from the left, divide by $b$ and minimize over $m'>=0$. The expression being minimized and its minimum are
$ 1+frac(y zeta,z)+m'[(1+y)ln m'+ln(b/t)+y ln(z/zeta)-2-y], \
  1+frac(y zeta,z)-(1+y)(frac(e t,b))^(1/(1+y))(frac(zeta,z))^(y/(1+y)). $
At $t=0$ only $m'=0$ occurs for positive $b$, giving the same minimum. Add $nu t/b$ and minimize in $t/b$. At $y=0$ use $nu>e$. For $y>0$ the result is $1+(y zeta/z)[1-(e/nu)^(1/y)]$. This proves Eq.~#er(<j-before>) since
$ kappa<=eta zeta [1-(e/nu)^(400/103)], quad 400/103=2/eta . $ <j-kappa>

*One positive reserve suffices for the whole half.* Suppose $h<18$. Then $H_j=z h<L$. At $R_x>0$, adding $(H_j/L-1)R_x/z$ in Eq.~#er(<j-before>) leaves at least
$ m't+W(b,d,h)+alpha t, quad alpha=V(1/1.12-h/L)-nu>0. $ <j-surplus>
Here $1-rho/z>=1-rho/z_0$. At all other words we retain the ordinary cost. Thus with no positive reserve we have the ordinary estimate on the whole half.

Otherwise let $U$ index the positive likelihoods without a reserve, at most three. The terms proportional to $t$ supply at least $(h+alpha)t$ in the minimization used in Eq.~#er(<j-root>). Choose $k>=0$ by $sum_(x in U)exp(1-k/b)=h+alpha$, taking zero if $h+alpha>=e |U|$. After paying $W$ at positive reserves, the remaining lower bound is $sum_(x in U)b-h k$, since the masses $m'$ on $U$ sum to at most $h$. For $5<=h<18$, $h+alpha$ increases and already exceeds $3e$ at five. Then $k=0$ and $W<=b$. For $0<=h<=5$,
$ k(h+alpha)<=sum_(x in U)b, quad
  frac(alpha,h+alpha)>=1-frac(rho,z_0)+frac((rho+kappa/2)h,L). $
The first bound follows by $r e^(1-r)<=1$. In the second the left side decreases and the right side increases, so test five. As $d<=b/2$, we again obtain $sum W$ on the whole half.

*Large totals.* For $h>=18$ redistribute the $m't$ terms by giving $h t/4$ to each letter. There are at most four letters. If $H_j<=L$, Eq.~#er(<j-before>) now has $h/4-nu>=0$ as coefficient of $t$. At $R_x>0$ the term in $-V t$ inside the reserve can only help. At $R_x=0$ use $b+kappa d/z>=W$.

For $L<H_j<=D$ and $m_x<=2$ use $R_x>=rho b+kappa d-V t$. The new coefficient of $t$ is
$ h/4-nu-(H_j/L-1)V/z>=0 $
by $4V<=L$ and $4z nu<=L$. For $m_x>2$ drop the nonnegative extra divergence. After the redistribution, minimizing the ordinary expression separately in $t$ gives at least $b[1+m'(ln(h/4)-1)]$. Since $m'>2/z$, it suffices that
$ 2[ln(frac(H_j,4 dot 1.12))-1]>=(rho+kappa/2)frac(H_j,L)-rho. $ <j-big>
The difference is concave in $H_j$ and positive at both $L$ and $D$. This proves the alternatives over the full range.

== Prices on sorted likelihoods <j-prices>

Put $B_s=sum_(x in cal(L))b_s (x)$. For $B_s>0$ write $beta$ for the five likelihoods divided by $B_s$ and arranged in descending order. Each zero column contributes a nonnegative amount. Give it zero intercept and slope in any weighted sum below. In this section divide the estimates on the two halves combined by $B_s$. Thus an ordinary half contributes its mass under $beta$ times $g_0$. Denote the combined lower estimate by $F(h)$, suppressing its dependence on the cut and the choices of estimates. Put $h_*=5/2$.

*Five flags.* Use two ordinary halves, leaving the fee separate. For every one of the thirteen rows $q$ of @j-forms at this length,
$ bb(E)[F(h)+frac(2,37)[h-21]_+]>=frac(q dot beta,4000)
   quad "if" quad bb(E)h=h_* . $ <j-five-local>
The sorted likelihoods stay fixed. The cut and the masses can vary with $h$.

*Six flags.* Allow the alternatives of Eq.~#er(<j-linear>) on each half. The rows here have a type. On a quiet line use type 2. Elsewhere use type 0 except for a possible distinguished answer of type 1, winning at most one letter. Put $delta=B_s^(-1) sum_(x in cal(L)) d_s (x)$ for that answer, and zero for all other uses. We need only
$ 0<=delta<=min(beta_1/2,beta_1-beta_2), $ <j-delta>
since the largest likelihood is at most one and its runner-up at most half when there is one win. For each applicable row there is a single slope $lambda_s$ such that
$ F(h)>=A_s+lambda_s (h-h_*), quad
  A_s=frac(q dot beta,200000)+0.01259 delta, quad 0<=h<=D/z_0 . $ <j-six-local>
The slope may depend on the row and likelihoods. It works for all cuts, masses, choices on the halves and allowed scales. Require $-0.045<=lambda_s<=s_0+0.01010 delta$, with $s_0=0.019$ on quiet lines and $0.02136$ otherwise.

#figure(
  table(columns: 11, align: right, inset: (x: 4.5pt, y: 1.6pt),
    rule, table.header(
      table.cell(colspan: 5, align: center)[Five flags],
      [Type], table.cell(colspan: 5, align: center)[Six flags]), mid,
    [−1], [−3], [−5], [−7], [228], [0], [790], [3683], [1823], [−347], [−2517],
    [29], [58], [86], [−13], [176], [0], [877], [1499], [2167], [−214], [5037],
    [77], [97], [138], [−25], [280], [0], [2020], [3494], [2940], [−420], [1260],
    [88], [136], [118], [−32], [20], [0], [2942], [3680], [1909], [−416], [−2517],
    [139], [132], [144], [−35], [72], [0], [3173], [3776], [4405], [−558], [3778],
    [139], [151], [122], [−43], [124], [0], [3256], [3673], [1902], [−423], [1],
    [185], [146], [117], [−49], [20], [0], [4405], [3750], [3080], [−526], [2519],
    [189], [114], [39], [−37], [−240], [0], [5289], [3648], [1752], [−620], [−2517],
    [207], [137], [58], [−39], [−136], [0], [5411], [3683], [1513], [−657], [−2517],
    [221], [136], [44], [−48], [−32], [0], [5934], [3607], [1794], [−654], [7555],
    [235], [130], [24], [−82], [−188], [1], [−2372], [2917], [1276], [−620], [−2517],
    [258], [111], [27], [−57], [−84], [1], [−1896], [−3537], [1752], [−145], [−2517],
    [293], [90], [15], [−60], [−136], [1], [5289], [3393], [1496], [−876], [−2517],
    [], [], [], [], [], [0], [943], [703], [463], [−54], [6296],
    [], [], [], [], [], [1], [6350], [3315], [1740], [−1018], [−3776],
    [], [], [], [], [], [0], [6350], [3592], [2017], [−741], [−3776],
    [], [], [], [], [], [2], [1688], [3376], [5064], [−428], [1260],
    rule),
  caption: [Two independent lists. Each group of five entries gives the prefix sums of $q$ in descending likelihood order. Use the five-flag list in Eq.~#er(<j-five-local>) and the six-flag list in Eq.~#er(<j-six-local>). The programs call the lists `FORMS`, with the last six-flag row in `QUIET`.],
) <j-forms>

== A quadratic lower bound for an ordinary half <j-tangent>

To prove Eqs.~#er(<j-five-local>) and #er(<j-six-local>) we first pass from the implicit root in Eq.~#er(<j-root>) to quadratic forms on $x=sqrt(beta)$, with square roots taken entrywise. This step also quantifies the cost of unequal likelihoods within a half.

*One variable.* Put $T_0=13/4$. For each hundredth $xi$ from $0.45$ to $1.55$ let $a=e^(1-xi)$, $Z=T_0/xi$ and take
$ 0<=w<=min(xi,frac(xi+(1-xi)Z-Z exp(xi-T_0),(sqrt(Z)-1)^2)), quad
  w<2xi(2-xi). $ <j-w>
For $0<=r<=T_0$ we use
$ 1-r e^(1-r)>=1-xi^2 a+(xi-1)a r+xi a w (1-sqrt(r/xi))^2. $ <j-tangent-bound>
Indeed with $y=sqrt(r/xi)$ this asks that
$ J(y)=xi+(1-xi)y^2-w(1-y)^2>=y^2 exp(xi(1-y^2)). $
The quadratic is positive on $(0,sqrt(Z)]$ by its endpoint values and either concavity or monotonicity. For $y>0$ the derivative of the log ratio has sign given by $y-1$ times
$ xi(1-xi-w)y^3+xi(1-xi+w)y^2+xi y+xi-w . $
The cubic is positive at one and has at most one positive root by the signs of its coefficients. Any additional stationary point is a maximum. Equality holds at one and Eq.~#er(<j-w>) gives the upper endpoint. Use continuity at zero.

*From the root to a mask.* In a half with a positive root take the set $J$ of positive entries where $r_i<=T_0$, called the mask. Write $k=|J|$. Off $J$ use the constant $E_0=1-T_0 e^(1-T_0)$ in Eq.~#er(<j-root>). On $J$ sum Eq.~#er(<j-tangent-bound>) with weights $v_i$. The linear term uses $sum_J v_i r_i=k K=k(1-g_0)/h$. The squared term uses
$ sum_J v_i (1-sqrt(r_i/xi))^2=sum_J (sqrt(v_i)-sqrt(K/xi))^2
  >=sum_J v_i-frac(1,k)(sum_J sqrt(v_i))^2 $
for $k>0$. Move the $g_0$ term to the left. With positive denominator put
$ P=frac(xi a,1+k(xi-1)a/h), quad
  A=1-xi P, quad O=1-(xi-w)P, quad U=1-frac(T_0,xi)e^(xi-T_0) P . $ <j-coeff>
The resulting quadratic bound has coefficient $A$ on the unit constant direction on $J$, $O$ on the orthogonal complement inside $J$, and $U$ off $J$. Multiplying by the mass of the half under $beta$ turns $sqrt(v)$ into the corresponding part of $x$.

Cap the direction coefficient for $k=1$ at $E_0$ and the omitted coefficient at that value when needed. An empty mask can then be represented by any singleton on the half, since its cost is at least $E_0$ per unit mass. The internal complement of a singleton is empty, so set its coefficient to one. The same bounds cover zero-mass halves and the unit estimate of Eq.~#er(<j-root>) since every coefficient used is at most one.

*Two ordinary halves.* Suppose the disjoint masks $J,J'$ have sizes $k,ell>=1$, $k+ell<=5$. Denote their direction coefficients by $A,B$. Use the smaller of the two internal coefficients as $R$. If there are omitted letters, take $W$ to be the minimum of the two omitted coefficients and $E_0$. Reduce $A,B$ to at most $W$. Also reduce $R$ as needed to have
$ (k-1)R<=k W-A, quad (ell-1)R<=ell W-B . $
Finally lower $W,A,B$ to at most $R$, using $W=R$ when there are no omissions. This gives the lower bound
$ R norm(x_(J union J'))^2+W norm(x_"rest")^2
  -frac(R-A,k)(sum_J x_i)^2-frac(R-B,ell)(sum_(J') x_i)^2 . $ <j-two>
Whenever there is an omitted letter, every included diagonal coefficient is at most $W$. All cross terms on a mask are nonpositive. Swapping a larger omitted entry into a mask in place of a smaller entry thus cannot increase Eq.~#er(<j-two>). Use the largest $k+ell$ entries. On these, the sum of the two subtracted squares with their nonnegative coefficients is convex in the first mask's sum for fixed total. A maximum occurs at one of the extreme sums. Thus the masks can be taken consecutive, in either order. This leaves ten ordered size pairs. The minimization is over a larger class than the given physical cut.

*One ordinary half.* At six flags, for $0<=h<=7$ lower the linear estimate to $w_0+0.02110h$ per unit mass, where $w_0=0.061$ on quiet lines and $0.0529$ otherwise. Indeed $w_0<=1-rho/z_0$ and $rho/L>=0.02110$. If just one half is ordinary, use its $A,O$ and take $W$ to be the smaller of its omitted coefficient and this linear bound. The form is
$ W norm(x)^2+(O-W)sum_J x_i^2-frac(O-A,k)(sum_J x_i)^2 . $ <j-one>
Here $A<=O$. For $O<=W$ choose the $k$ largest entries. Otherwise replace the last term by the minimum over $t>=0$ of $(O-A)(k t^2-2t sum_J x_i)$. For fixed $t$, select the $k$ smallest values of the same convex quadratic on the sorted entries. There is a consecutive choice, including at ties. Minimizing also over $t$ proves the assertion. This adds fourteen possibilities. If both halves are linear the form is simply $(w_0+0.02110h)norm(x)^2$, for 25 possibilities altogether.

== Checking the inequalities on the continuous domain <j-continuous>

*Interval bounds.* On each closed interval of $h$ choose a tangent for each mask size. In Eq.~#er(<j-w>) use the largest permitted $w$ subject to the outward rounding below and check the strict test there. Round $a$, $xi-w$ and $(T_0/xi) e^(xi-T_0)$ up to units of $10^(-15)$. For $P$ in Eq.~#er(<j-coeff>) use the upper $a$. The expression increases in $a$ and is largest at the lower endpoint in $h$ for $xi<=1$, at the upper endpoint otherwise. Require positive denominators throughout, using the continuous limit at zero for $xi>1$ and the direct unit bound there. Round $A,O,U,E_0$ and all further lower bounds on coefficients down to units of $10^(-8)$. Keep nonnegative coefficients with $A<=min(O,U)$ before combining masks.

Use the tangent maximizing the rounded $A$ before singleton caps. There is one exception. At six flags on intervals contained in $[1.75,2.25]$, for the size-three mask paired with a size-two mask, maximize $40A+3min(0.95,O)$. This retains a stronger estimate on the orthogonal complement. For ties take the lexicographically greatest triple of direction, internal and omitted coefficients, with the singleton conventions of the programs. For a linear form use the lower endpoint of $h$.

*Two totals at a time.* At five flags decompose the law of $h$ into a point at $h_*$ and two-point laws straddling $h_*$. This is possible by matching weighted shortfalls below the mean with equal weighted excesses above it. For $h>=11>4e$ the ordinary estimate gives one in total. For a target $a_*=frac(q dot beta,4000)>=0$ and $h>21$,
$ frac(1+2(h-21)/37-a_*,h-h_*)>=frac(1-a_*,21-h_*). $
Negative targets already hold. Thus high totals through 21 suffice, using just one scalar form on $[11,21]$.

At six flags we want #emph[one] slope in Eq.~#er(<j-six-local>). At $h<h_*$ this gives a lower bound on the slope and at $h>h_*$ an upper bound. Each lower bound must be at most every upper bound. This is exactly the same two-point comparison at mean $h_*$, now against $A_s$. Also test $h=h_*$ directly, and compare the bounds with the two slope limits. On a low interval ending at $y<=h_*$, add $s_0 (h_*-y)$ to the lower form and require it to cover
$ frac(q dot beta,200000)+[0.01259-0.01010(h_*-y)]_+ delta . $ <j-edge>
On a high interval beginning at $X>=h_*$ add $0.045(X-h_*)$ and require $A_s$. These sufficient tests use the smallest shortfall or excess. All lower bounds are then at most all upper bounds, so the supremum of the lower bounds, including the lower slope limit, is feasible.

For a low interval $[x_0,y]$ and high interval $[X,Y]$, test all ordered forms independently on each interval. With those forms fixed use the two extreme pairs of weights on low and high,
$ (X-h_*, h_*-x_0), quad (Y-h_*, h_*-y). $ <j-ratios>
Ignore a pair of zero total. The comparisons are affine in normalized weights, so these tests cover every pair of actual totals in the rectangle, including single-mean cases at the boundary.

*The rest of the six-flag range.* The mean of each prefix in @j-forms at six flags is at most 6350. By summation by parts and $delta<=1/2$, $A_s<=0.03805$. For $7<=h<=11$ each half per unit mass covers
$ 0.03805+(s_0+sigma/2)(h-h_*), quad
  sigma=cases(0 & "on quiet lines", 0.01010 & "otherwise"). $
Check in quarters, using the minimum coefficient for each ordinary mask and the linear lower bound at the left endpoint against the target at the right endpoint. For $11<=h<18$ the ordinary unit estimate covers Eq.~#er(<j-linear>), which alone applies above. Hence throughout $[11,D/z_0]$ use
$ w_0+frac(rho h,L)>=0.03805+s_0 (h-h_*), quad kappa/L>=0.01010 . $
For the first inequality test both endpoints. The second pays the extra slope because the linear comparison keeps $kappa h delta/L$ for a distinguished answer. Thus every allowed slope works above seven, and we need the rectangle and slope tests only through seven.

*Exact matrix comparisons.* Write descending $x$ as a nonnegative combination of the five prefix indicators with coefficients $x_i-x_(i+1)$, $x_6=0$. In this basis a diagonal form with entries $q$ has matrix entry at $(i,j)$ equal to prefix sum $min(i,j)$ of $q$. Include the indicated units when subtracting the target. At type 1, to pay a nonnegative coefficient times $delta$, any convex combination of the two upper bounds in Eq.~#er(<j-delta>) suffices. Their prefix vectors are $(1/2,1/2,1/2,1/2,1/2)$ and $(1,0,0,0,0)$. For the weight on the second vector try $8,0,4,6,2,7,5,3,1$ eighths in that order, independently at each endpoint. Each successful choice certifies the same true target.

Multiply by $12 dot 10^8$ and clear the weight denominators. Scalar comparisons can use the least eigenvalue against $293/4000$ at five flags or $7610/200000$ at six, by the mean prefix bounds. For the matrix test we need nonnegativity on the nonnegative cone. Entrywise nonnegative matrices pass. Delete any row and corresponding column with all entries in that row nonnegative. At a positive diagonal $a_(k k)$ recursively test the matrix on the other indices with entries
$ a_(k k) a_(i j)-a_(i k) a_(k j). $
This suffices by minimizing over the deleted variable on the entire real line. One may first lower positive off-diagonal entries in its row and column to zero. In dimension two with a negative cross term use the determinant test. In higher dimensions try the row with the fewest positive entries first. If it has positive cross terms and the test fails, try deleting the positive cross terms at each possible pivot in turn. These tests need only be sufficient.

Start in quarters, apart from $[11,21]$ at five flags. If no test succeeds, bisect the longer side of a rectangle, taking the low side on a tie, or bisect the interval for a slope test. All tests succeed by width $1/16384$. For $0<=a<=4$ enclose $e^a$ by its degree-42 Taylor polynomial and that polynomial plus $a^43/(43!(1-a/44))$. Take reciprocals at negative arguments. In Eq.~#er(<j-w>) use $(1+floor(sqrt(ceil(10^30 Z))))10^(-15)$ for an upper bound on $sqrt(Z)$ before squaring the difference. In Eq.~#er(<j-kappa>) compare positive integer powers 400 and 103 after enclosing $e$ and $zeta$. For Eq.~#er(<j-big>) exponentiate at the endpoints. These verifications prove both local estimates without a mesh on the physical likelihoods.

== A common price on the five letters <j-shared>

We now combine the four selected answers. Write $T_cal(L)$ and $epsilon_cal(L)$ for Eq.~#er(<j-excess>) averaged on the five words of the line. Count wins only for the four selected answers. The sets of letters won by different answers are disjoint. Sorting their positive sizes gives one of the eighteen partitions in @j-common, including the empty one. By relabeling, the groups may occupy consecutive letters in the indicated order, followed by the letters without a winner.

Use units of $1/4000$ at five flags and $1/200000$ at six. Let $p'$ be a permutation of a candidate vector in @j-common. It assigns prices to the letters in their #emph[original] order, common to all four answers. At five flags add a bonus 104 to each answer's own wins. At six flags add 2518 to each ordinary win, with no bonus for a distinguished answer. That answer uses the extra term of Eq.~#er(<j-six-local>).

#figure(
  table(columns: 11, align: right, inset: (x: 3.4pt, y: 1.6pt),
    rule, table.header([Wins],
      table.cell(colspan: 5, align: center)[Five flags],
      table.cell(colspan: 5, align: center)[Six flags]), mid,
    [$emptyset$], [−163], [45], [46], [46], [46], [−5492], [1688], [1688], [1688], [1688],
    [$(1)$], [−152], [4], [4], [4], [108], [−5033], [629], [629], [629], [3147],
    [$(1,1)$], [−143], [−40], [−40], [69], [70], [−3637], [−697], [−697], [1886], [1887],
    [$(2)$], [−172], [−29], [−29], [−28], [174], [−3706], [−632], [−632], [−631], [4343],
    [$(1,1,1)$], [−122], [−84], [23], [23], [24], [−2528], [−1837], [616], [616], [616],
    [$(2,1)$], [−93], [−92], [−92], [24], [117], [−2292], [−1978], [−1978], [669], [3062],
    [$(3)$], [−118], [−75], [−75], [−74], [206], [−2515], [−1796], [−1796], [−1795], [5385],
    [$(1,1,1,1)$], [−163], [−7], [−6], [−6], [−6], [−5285], [377], [377], [377], [378],
    [$(2,1,1)$], [−150], [−52], [−51], [−16], [81], [−3360], [−1044], [−554], [−498], [1680],
    [], [−152], [−56], [−20], [−16], [56], [], [], [], [], [],
    [$(2,2)$], [−143], [−143], [−42], [70], [70], [−3218], [−3218], [−1110], [1885], [1885],
    [$(3,1)$], [−147], [−84], [−84], [−27], [154], [−2372], [−1897], [−1896], [−1641], [5289],
    [$(4)$], [−106], [−106], [−106], [−105], [235], table.cell(colspan: 5, align: center)[See text],
    [$(2,1,1,1)$], [−154], [−68], [−49], [−33], [64], [−3641], [−1217], [−955], [−837], [1615],
    [$(2,2,1)$], [−123], [−88], [−67], [3], [35], [−2325], [−2101], [−1771], [424], [738],
    [$(3,1,1)$], [−97], [−97], [−79], [−70], [103], [−2170], [−2170], [−1860], [−1728], [2893],
    [$(3,2)$], [−184], [−92], [−92], [16], [112], [−4509], [−2131], [−2130], [655], [3080],
    [$(4,1)$], [−203], [−76], [−75], [−75], [189], table.cell(colspan: 5, align: center)[See text],
    [$(5)$], [−116], [−116], [−116], [−116], [224], [−2743], [−2742], [−2742], [−2742], [5934],
    rule),
  caption: [Candidate prices on the five letters before permutation and bonuses, in the same units as @j-forms. Here each row gives the individual prices. The second row for $(2,1,1)$ gives another five-flag choice. The programs call the lists `PRICES`.],
) <j-common>

*The finite order test.* At five flags use every partition in the table. At six flags first exclude $(4)$ and $(4,1)$. Use type 2 on the empty partition. On $(3,1)$ distinguish the answer with one win and use type 1 there. All remaining six-flag uses here have type 0.

For each answer designate a least likelihood index, outside its own wins unless all five are won. At five flags in $(3,1)$ and $(4,1)$, and at six flags in $(3,1)$, also designate the runner-up for the answer with a single win, outside that win and distinct from the least index. Break ties consistently, allowing arbitrary consistent orders for zero columns.

For every such designation some #emph[single] permutation of one candidate works for all four answers, as verified by the following finite rule. Put each priced row, including bonuses, in descending likelihood order as favorably as the designations permit. Put the won letters first in decreasing price, then the designated runner-up if any, then the other free letters in decreasing price. Hold the designated least letter out until last, keeping any bonus on it. This maximizes the scalar product with the sorted likelihoods by rearrangement. Require all five prefix sums of this row to be bounded by the corresponding sums of one applicable row in @j-forms. By summation by parts this suffices for every descending $beta$. Intersect the successful permutation sets for the four answers. Every intersection is nonempty, over 5,823 designations at five flags and 5,398 at six.

*Four wins for one answer at six flags.* For $(4)$ or $(4,1)$ put the letters won by $A$ first. Let $B$ be the winner of the last letter or, if there is none, any of the three other answers. Distinguish $B$, with $delta=0$ if it has no win. For each of the three answers other than $A$ choose a largest likelihood #emph[among the first four letters]. Assign $a$ to the letter chosen by $B$, $d'$ to a letter chosen by none of the three, $b',c'$ to the other two, and $e'$ to the fifth, where
$ (a,b',c',d',e')=(-3035,-2758,-2758,-1575,6350). $
With $g=2518$, upper bounds on the scalar products in descending likelihood order are given by these three rows.
$ A quad &(d'+g,b'+g,c'+g,a+g,e'), \
  B quad &(e',a,d',b',c'), \
  "either other answer" quad &(e',b',d',c',a). $ <j-special>
Indeed $A$ has its wins first. In each of the other rows moving the largest price $e'$ to the front can only increase the scalar product. Among the four prices left, $B$ uses $a$ first. Either other answer uses at most $b'=c'$ first, since neither chose the letter priced $d'$. If it uses $a$ first, moving $b'$ forward only increases the bound. The three prefix comparisons in @j-forms hold for types 0, 1 and 0 respectively. This handles the fifth letter regardless of where its likelihood actually ranks.

*Summing the prices.* Multiply the local estimates by $B_s/5$ and sum. At five flags $sum p'=20-52m$ for $m$ wins, and $max p'<=235$. By completeness the common prices therefore contribute at least $(20-52m)/(5 dot 4000)-(235/4000)epsilon_cal(L)$. The bonuses contribute $0.026(T_cal(L)+m/10)$. Thus the combined lower bound in Eq.~#er(<j-five-local>) is at least
$ A_5=0.001+0.026 T_cal(L)-0.05875 epsilon_cal(L) . $ <j-five-price>
At six flags $sum p'=5 dot 252-1259m$ where $m$ counts only ordinary wins, also in Eq.~#er(<j-special>). The term proportional to $m$ again cancels. Including $0.01259 delta$ with its weight for a distinguished answer, we obtain
$ frac(1,5)sum_s B_s A_s>=A_6=0.00126+0.01259 T_cal(L) . $ <j-six-price>

== Returning to the original scale <j-return>

*Five flags.* At $u>=17/21$ take $z=u$ as above. Include the omitted answers in Eq.~#er(<j-rescale>) and drop only their nonnegative scaled costs. Because the combined normalized estimate is also nonnegative, the left side is at least
$ psi(u)+u[A_5]_+>=1-e^(-[A_5]_+)>=0.993 [A_5]_+ . $
The first inequality minimizes over $u$, and the second uses $A_5<=0.014$ and $1-e^(-x)>=x-x^2/2$ for $x>=0$. For $0<u<17/21$ take the same scale and use just $psi(u)>=psi(17/21)>0.014$. For the last check, with $v=(21-17)/(21+17)$, bound $ln(21/17)$ above by $2(v+v^3/3+v^5/5+v^7/(7(1-v^2)))$. At zero $u$ all the $m_x$ vanish almost surely and the line costs at least one.

Average over the directions and all lines in each direction. By Eqs.~#er(<j-exact>) and #er(<j-five-budget>),
$ (1+frac(2tau,37))Delta>=0.993(0.001+0.026 T-0.05875 epsilon). $
Eliminating $T$ with Eq.~#er(<j-five-clip>) gives
$ Delta>=frac(343540597,86566750000)-frac(336290373,13850680000) epsilon . $
This implies the first bound in Eq.~#er(<j-results>).

*Six flags.* Take $gamma=frac(1,5)sum_s B_s lambda_s$ on each line. The weights sum to one, so $gamma>=-0.045$. On a quiet line $gamma<=0.019$. Otherwise $gamma<=0.02136+0.01010/10$ because at most one distinguished letter contributes and its excess is at most half. Thus $z=e^(-h_* gamma)$ lies in the allowed interval $[z_0,1.12]$ in both cases. The slopes were valid throughout this interval. By Eqs.~#er(<j-mass>), #er(<j-rescale>), #er(<j-six-local>) and #er(<j-six-price>), the line costs at least
$ 1-z+u ln z+z A_6+h_* gamma(u-z)
  =1-z(1+h_* gamma-A_6)>=1-e^(-A_6). $
The cancellation holds even at $u=0$. Since $A_6<=0.00126+0.01259/2$, averaging as before and applying Eq.~#er(<j-six-budget>) gives
$ G+0.515 P_*>=frac(398489,400000)(0.00126+0.01259 T). $
Use $G<=Delta$ and Eq.~#er(<j-six-clip>) to eliminate $P_*$. This gives the second bound in Eq.~#er(<j-results>), including the positive coefficient of $T$.

*Reproduction.* Run `python3 -IBS five.py` and `python3 -IBS six_ordered.py` with both files in the same directory. The second uses the tangent table and matrix test from the first. The five-flag calculation visits 70,080 rectangles including subdivisions and performs 541,755 matrix tests. The six-flag calculation checks 1,894 slope intervals and 258,874 rectangles with 251,745 matrix tests, including the alternatives for Eq.~#er(<j-delta>). Both use rational and integer arithmetic with assertions enabled. #endproof

#pagebreak(weak: true)
= Four answers on the same orientations <app-k>

We prove $Delta=n ln(5/2)-Y>0.000781n$ for four answers at every $n>=22$. First we treat $n>=27$. At $n=29,31$ and all $n>=32$ we allow any finite alphabet with $J<=4.0001$ in Eq.~#er(<label-maximum>). There are two constraints. For each answer and reply, all survivor choices use one pair law. Across the answers, only one can be taken on any given toss of the orientation coins. At 27, 28 and 30 flags, and at every length from 22 through 26, we will use both.

== Two ways to average the refunds

Keep $D=(5/2)^n$ and fix the public preparation. For answer $s$ and hypothetical reply $r$ with $mu_s (r)>0$, let $Q=pi_(s,r)$ in Eq.~#er(<prelaw>). Each pattern $i$ of survivor sides has probability $2^(-n)$ before applying $b_s$, with the same $Q$. Write $cal(B)_i$ for its box and identify a pair word with $(x,e)$ by this pattern. Put $t_i=bb(E)_Q b_s (X)$ and $P_i (x,e)=frac(Q(x,e)b_s (x),t_i)$ for $t_i>0$. Use the affinity $w_x$ of Eq.~#er(<d-affinity>) between $Q(E thin bar.v thin x)$ and the #emph[actual] loss marginal of $P_i$. Use arbitrary normalized laws on null rows or cells.

For $f>=0, lambda>0$ take $N=D/lambda$, $A_i=abs(cal(B)_i)/N$, $y_x=sqrt(N Q_X (x))$ and
$ F(y)=exp(1-y^(-2)) quad (y>0), quad F(0)=0, quad
  K_i^*=frac(1,N)sum_(x in cal(B)_i) w_x^2 F(y_x). $ <k-affinity>
Thus $K_i^*=lambda K_i$ in Eq.~#er(<d-refund>). With $h=f+lambda-1-ln lambda$ the same refund is $cal(R)_i=[h+ln K_i^*]_+$, taken as zero at $K_i^*=0$. Restore the reply indices as $cal(R)_(s,r) (i)$. Equations~#er(<d-exact>) and~#er(<d-bound>) give
$ Delta>=f-sum_s sum_r mu_s (r) 2^(-n) sum_i t_i cal(R)_(s,r) (i). $ <k-actual>
In particular, an upper bound $M$ on the fair #emph[mean] of the refunds at every reply gives $Delta>=f-J M$ by $t_i<=max_x b_s (x)$.

Alternatively, expand $t_i$ using $mu_s (r)Q(a)=p(a)q_s (r thin bar.v thin a)$. Draw $a$ from $p$, and at this $a$ draw one candidate reply $r_s$ from each $q_s$, independently for example. Order each pair's endpoints in any fixed way and use the #emph[same] fair coin vector $o$ for every answer. It produces a single word $x$ and a pattern $i_s (o)$ for each candidate. Each map $o mapsto i_s (o)$ flips a fixed subset of the bits, coding survival on the larger side as high. Hence
$ Delta>=f-bb(E)sum_s b_s (x) cal(R)_(s,r_s) (i_s (o))
        >=f-bb(E)max_s cal(R)_(s,r_s) (i_s (o)). $ <k-common>
The last step uses $sum_s b_s (x)=1$. The refunds were fixed before drawing $a$. Only the averaging in Eq.~#er(<k-actual>) has changed. Each entropy still conditions on its own announced records and the loss. We may pad the list to four with zero likelihoods and legal replies.

== How far can a projection move? <k-projections>

Write each crossing pair as a high and a low endpoint. On these $2n$ registers take the unit vector $v=sqrt(Q)$. Project each survivor register of pattern $i$ onto its uniform unit vector, leaving the others alone. Let $xi_i$ be the squared norm after projection. Decompose every register into its uniform direction and the orthogonal complement. The products give orthogonal components whose squared masses sum to one. A component passes at $i$ exactly when all its survivor directions are uniform. If it fails, at most one single flip can remove every offending survivor. Summing the masses that can be recovered gives
$ sum_(j tilde i) (xi_j-xi_i)_+ <= 1-xi_i , $ <k-drift>
where $j tilde i$ denotes a single flip. Indeed each positive increase is at most the mass newly passing. Arbitrary correlations among the pairs are allowed.

To relate this to the refund, abbreviate $A=A_i$ and $xi=xi_i$. In the loss coordinates,
$ frac(1,N)sum_x y_x w_x <= sqrt(A xi)
  =frac(1,N)norm(sum_x y_x sqrt(Q(E thin bar.v thin x)))_2 <= frac(1,N)sum_x y_x . $
The first inequality tests the norm against the square root of the posterior loss law. Suppose $u,d>=0$ and $c$ is real. Then
$ F(y)<=u y^2+c y+d quad (y>=0) quad ==> quad
  K_i^*<=u+c sqrt(A xi)+d A . $ <k-plane>
For $c>=0$ multiply the scalar inequality by $w_x^2$ and use $w_x^2<=w_x<=1$. For $c<0$ first drop $w_x^2$ from Eq.~#er(<k-affinity>) and use the other bound on the norm. Both use $sum_x y_x^2=N$. In particular $F(y)<=y^2$ gives $K_i^*<=1$. Maximizing $frac(F(y),y)$ at $sqrt(2)$ gives $K_i^*<=sqrt(frac(e A,2))$. Thus when $h<=0.19$ the refund vanishes for $A<=1/2$, since $e^1.38<4$.

We use two families in Eq.~#er(<k-plane>).

*Nonnegative slopes.* At $1<=b<=sqrt(2)$ put $a=1/b^2$. The tangent to $frac(F(y),y)$ at $b$ gives
$ u=a(2a-1)F(b), quad c=2(1-a)frac(F(b),b), quad d=0 . $
The second derivative has the sign of $y^4-5y^2+2$, negative from one to $sqrt(2)$. Thereafter the function decreases and the tangent has nonnegative slope. Below one use $F(y)<=y^2$ and $u+c>=1$.

*Negative slopes.* At $3/4<=b<1$ set $s=b(1-b^2)$ and choose $u>=frac(F(b),b^6)$. For $0<epsilon<b-s$ take $F(s+epsilon)<=delta<=u epsilon^2$. Then
$ F(y)<=u(y-s)^2+delta . $
Monotonicity suffices up to $s+epsilon$. Beyond it the derivative of $sqrt(F(y))/(y-s)$ has the sign of $y-y^3-s$. The only possible interior maximum is at $b$, and the left endpoint and $b$ both give at most $sqrt(u)$. The constant remainder matters even very close to zero. At $y=s$ the square vanishes while $F(s)>0$, exceeding $0.0001$ for $b=3/4$.

== Following a random order of the cuts <k-chain>

Suppose $m$ cuts have side sizes one and four, called singleton cuts. The other $r=n-m$ are balanced, of sizes two and three. Fix the singleton pattern with $j$ high. Flip the $r$ balanced choices from low to high in a uniform random order. At step $k$ the high set is uniform among all sets of size $k$ and the scale is
$ A= lambda (4/5)^r (2/5)^m 4^j (3/2)^k . $ <k-scale>
For any reward on the patterns, its sum on these $r$ bits equals the expected sum along the chain with weights $binom(r,k)$. Conditional on a particular current set, its predecessor is uniform among the $k$ ways to delete a member. Given that predecessor the earlier order is uniform up to it.

We also use chains on all $n$ positions, with a fixed set of marked sites. At step $k$ record the number $j$ of high marked sites. With singleton sites marked the scale is Eq.~#er(<k-scale>) with exponent $k-j$ on $3/2$. For an entirely balanced reply we can mark any positions and use $A=lambda(4/5)^n (3/2)^k$. In either case the level weight is $binom(n,k)$. The random order already averages over $j$.

Here is the recursion for either chain, of length $L$. The reward is the refund, or $[cal(R)_i-w]_+$ with a specified cutoff $w>=0$ depending on the counts. Divide $[0,1]$ into $G$ equal bins for $xi$, numbered from zero, assigning one to the last bin. For each count and bin store an upper bound on the conditional expected weighted sum through that step, valid at #emph[every] current set having those data. At step zero use just the bin's reward bound. At later steps add $binom(L,k)$ times the current reward bound to the following estimate for the previous sum.

In current bin $i$ let $z_ell$ be the bin of predecessor $ell$. By Eq.~#er(<k-drift>),
$ sum_(ell=1)^k (z_ell-i-1)_+ <= G-i . $ <k-budget>
Indeed, each summand is at most $G$ times the positive increase in the squared projection on moving to that predecessor. There are $a=k-j$ deletions of an unmarked site and $b=j$ deletions of a marked site, leading to counts $j$ and $j-1$. For the chain with singleton pattern fixed use one class of size $k$.

For each class replace the earlier scores by their cumulative maxima. We may raise every predecessor index to at least $p=min(i+1,G-1)$ at zero cost in Eq.~#er(<k-budget>). Take the least concave majorants $U,V$ of the two resulting arrays on the suffix $[p,G-1]$, with linear interpolation. They are nondecreasing. Jensen's inequality within each class bounds the earlier mean by
$ max_(x,y) frac(a U(p+x)+b V(p+y),k),
  quad 0<=x,y<=G-1-p, quad a x+b y<=G-i . $ <k-transition>
Omit absent terms. For one class evaluate at $min(G-1,p+(G-i)/k)$. For two, spend the budget on the largest remaining slope first. A segment of width $ell$ on $U$ costs $a ell$ and earns $a$ times its rise in the numerator. Slopes decrease on each graph, so exchanging any inverted allocation can only improve the value. Use a fraction of the last segment if needed. To form either graph delete a middle point whenever its left slope is at most its right slope.

Take the largest final score. For chains with the singleton bits fixed, sum these bounds over $j$ with multiplicities $binom(m,j)$. In all cases divide the resulting sum by $2^n$ for the fair mean. The score bounds are uniform over the underlying pair law, including laws with zeros.

== Bounding the reward on a whole bin <k-rounding>

The finite calculations use integers and rationals. Round upper bounds on exponentials, coefficients, rewards and interpolated scores up to multiples of $10^(-12)$. For $exp(x)$ raise $x$ to at least $-36$, divide by 64, take the Taylor polynomial through degree 13 plus twice the absolute first omitted term, then raise to power 64. The reduced argument has modulus at most one. For $z=1-lambda$ use
$ h<=f+sum_(l=2)^q frac(z^l,l)+frac(z^(q+1),(q+1)(1-z)), $
with $q=9$ in the separate estimates and $q=11$ in the common maximum.

For nonnegative slopes take $b=256/l$ with $182<=l<=256$. For negative slopes take $b=l/256$ with $192<=l<256$ and $epsilon=0.01,0.015,0.03$ according as $b>=0.82$, $0.8<=b<0.82$ or $b<0.8$. Replace $F(b)$ by its upper bound in both families and set $delta$ to the upper bound on $F(s+epsilon)$, checking the required inequalities with these choices. In the second family expand the square with this choice of $u$ #emph[before] rounding $u,c,d$ upward separately. This preserves the bound even for a negative linear term.

For each bin use the minimum of the 139 bounds in Eq.~#er(<k-plane>). Evaluate $sqrt(A xi)$ at the upper endpoint for $c>=0$, at the lower for $c<0$. In units of $10^(-12)$ take the integer square root after scaling the radicand by $10^24$ and flooring, adding one for the upper endpoint. The minimum can be found by keeping the lower envelope for each sign, sorting by decreasing slope and retaining the lowest intercept on ties. Delete the middle of three lines if its intersection with the third comes no later than its intersection with the first. Cap the resulting upper bound $K$ at one. Use
$ ln K <= -sum_(l=1)^4 frac((1-K)^l,l) $
for $K>0$, rounding the subtracted terms down. Subtract the specified cutoff and take the positive part after adding the upper bound on $h$. In Eq.~#er(<k-transition>) round any fractional rise in the numerator up and round up again after division by $k$.

== Separate means at 29, 31 and all larger lengths <k-separate>

In @k-means, `projections.py` bounds the mean refund $M$ at every shape $0<=m<=n$. Put $C_n=(f-0.000781n)/4$. First try $h$ on $A>1/2$ and zero elsewhere. If the resulting mean reaches $C_n$, use the chain with singleton pattern fixed, trying $G=64,256,1024,4096$ in order until the bound is below $C_n$. At both lengths the largest bound occurs at $m=0$. Use $Delta>=f-J M$.

#figure(
 table(columns:6,align:right,inset:(x:7pt,y:3pt),
  rule,table.header([$n$],[$lambda$],[$f$],[$G$ at maximum],[$M$ at most],[$Delta$ at least for $J<=4.0001$]),mid,
  [29],[0.959],[0.0889],[4096],[0.016510771],[0.0228552649229],
  [31],[0.965],[0.0924],[1024],[0.016807414],[0.0251686632586],rule),
 caption:[Estimates for a single reply. Each deficit exceeds $0.000781n$ in nats.],
) <k-means>

*From 32 through 149.* Keep $lambda=0.95$. Use $f=0.098$ through 49, then $f=0.18$. In all these calculations $h<=0.19$. Use the same test against $C_n$ with $G=32,64,128,256$. In the chain calculation we can charge a fixed $j$ at the crude bound if its contribution, including $binom(m,j)$ and division by $2^n$, is below $C_n/(10^4 max(m,1))$. Otherwise run through $1/2<A<=32$, taking the largest score at the last such step. Add $h$ for every $A>32$ with full binomial multiplicities. An empty run contributes only that last charge.

Of 10,797 shapes, 1,091 require the chain. In `drift_tail.py` the smallest certified lower bound on $f-4 M-0.000781n$ exceeds $0.000008642$, at $n=64,m=0$. Since $M<C_n<=0.18/4$, allowing $J<=4.0001$ costs at most $0.0000045$ more.

*From 150 through 299.* Use $lambda=1$, $f=1/2$. For $A<=1$ the tangent to $g(t)=exp(1-1/t)$ at $t=1/A$ dominates $g$ on $t>=0$ with $g(0)=0$. Indeed $g''$ has the sign of $1-2t$. The tangent dominates on the concave part and has nonnegative intercept $(1-A)e^(1-A)$, so convexity on $[0,1/2]$ suffices there. Average over $t=y_x^2$ of mean $1/A$ in the box, obtaining $K_i^*<=A e^(1-A)$. Elsewhere use $K_i^*<=1$. For $z=max(0,-ln A)$ this gives
$ cal(R)_i <= [1/2-(e^(-z)-1+z)]_+ <= [1/2-z^2/3]_+ . $ <k-quadratic>
For $0<z<=5/4$, dividing the parenthesis by $z^2$ gives $integral_0^1 (1-t)e^(-t z) dif t$, decreasing and above $1/3$ at $5/4$ by $e^(-5/4)>13/48$. Thereafter the first positive part vanishes.

For $m<56$ substitute the upper bound
$ 10^6 ln A <= 405466 k-223143 r-916290 m+1386295 j $
in the last expression of Eq.~#er(<k-quadratic>). Sum over all $j,k$ with weights $2^(-n)binom(m,j)binom(r,k)$. For $ln x$ put $q=(x-1)/(x+1)$. Use $2(q+q^3/3+dots+q^l/l)$ through degree $l=99$ with absolute error at most $frac(2 abs(q)^(l+2),(l+2)(1-q^2))$. The smallest certified lower bound on $1/2-4 M-0.000781 n$ exceeds $0.010409833$, at $n=150$. The extra cost is at most $0.0001/2$.

For $m>=56$ use $cal(R)_i<=sqrt(A)$, since the refund is at most $1/2$ and vanishes below $A=1/4$. Its fair mean is bounded by that of $sqrt(A)$, namely
$ rho_3^r rho_4^m, quad rho_3=frac(sqrt(3)+sqrt(2),sqrt(10))<0.99494,
  quad rho_4=frac(3,sqrt(10))<0.949 . $ <k-radicals>
Thus $Delta>=1/2-4.0001(0.949)^56>0.2867>300 dot 0.000781$.

*From 300 onward.* The reply and loss specify the box, so $Y<=bb(E)ln abs(cal(B)_i)$ in the actual law. Replacing likelihoods by their maxima in $bb(E)sqrt(A)$ restores the fair means of Eq.~#er(<k-radicals>). Jensen's inequality gives
$ Delta>=-bb(E)ln A>=-2 ln bb(E)sqrt(A)>=-2ln(J rho_3^n). $
The rational comparison $4.0001(0.99494/(1-0.000781/2))^300<0.982$ improves with length. Since $1-0.000781/2<e^(-0.000781/2)$, the required strict bound follows.

== Why four separate means can fail <k-counterweight>

At 30 flags consider a single hypothetical reply, entirely balanced, with independent uniform crossing pairs and constant positive likelihood. At $k$ high positions write $v_k=(4/5)^30 (3/2)^k$, so $A=lambda v_k$. Here $xi_i=1$, $w_x=1$ and $K_i^*=A e^(1-A)$. The refund is
$ R_k=[f+ln v_k-lambda(v_k-1)]_+ . $
Put $c_k=4 binom(30,k)2^(-30)$. On $k=15,16,17,18$ set $p_16=c_16$, $p_17=c_17$ and determine $p_15,p_18$ by $sum_k p_k=sum_k p_k v_k=1$. Direct substitution gives $0<p_k<=c_k$ and $-sum_k p_k ln v_k<0.022597985$. Thus for #emph[every] $f,lambda$,
$ 4 M >= sum_(k=15)^18 p_k R_k >= f+sum_(k=15)^18 p_k ln v_k . $
Consequently $f-4 M$ cannot even reach $30(ln(5/2)-frac(5,6)ln 3)$. This change of weights tests a proposed bound. It need not arise from four likelihoods summing to one.

The common pair law also matters in @k-means. At 31 flags with all cuts balanced, take uniform survivors on the entire box for $k=17$, on $floor(N)$ words for $k=18$, with independent losses and constant positive likelihood. On support size $a$ the refund is $[f+lambda-a/N+ln(a/D)]_+$. These two levels alone contribute more than $0.020203070$ to the fair mean. The squared projection is $frac(a,abs(cal(B)_i))$. This choice would let each pattern at 18 recover its entire positive projection loss at #emph[all] 18 lower neighbors, contradicting Eq.~#er(<k-drift>). Both tests are in `drift_controls.py` with the log series through degree 61.

== The common maximum at 27, 28 and 30 <k-competing>

Fix $a$ and the tuple of four candidates in Eq.~#er(<k-common>). It suffices to bound the mean maximum on their common cube strictly below $4 C_n$. Call a candidate balanced if all its cuts are balanced. Its center is the coin word selecting the low endpoint everywhere. Thus the number $k$ of high positions is the Hamming distance to the center. Centers can coincide.

#figure(
 table(columns:7,align:right,inset:(x:6pt,y:3pt),
  rule,table.header([$n$],[$lambda$],[$f$],[$C_n$],[Balanced],[Other],[$G$ for balanced]),mid,
  [27],[0.960],[0.085],[0.01597825],[0.016216806],[0.015652121],[4096],
  [28],[0.964],[0.097],[0.018783],[0.019613556],[0.017737913],[2048],
  [30],[0.960],[0.107],[0.0208925],[0.021355099],[0.020249697],[2048],rule),
 caption:[Separate upper bounds on mean refunds in `competing.py`. One balanced and one other candidate together cost less than $2 C_n$ in every row.],
) <k-candidates>

The balanced column uses the unmarked chain at the indicated grid size. For each $m>=1$ try the crude bound and then $G=64,256,1024,4096$ until the mean is below $C_n$ minus $0.000250,0.000840,0.000490$, respectively by length. Use fixed singleton patterns except when $n=28$ and $m=1,2$. In these two cases mark the singleton positions in the chain on all sites. The “Other” column takes the maximum over all such shapes with $m>=1$. Thus @k-candidates settles the case of at most two balanced candidates by simple addition.

*A shared pair of layers at 27.* For each balanced candidate subtract $0.012$ on the union of the two spheres of radii in $T=\{15,16\}$ about its center. Use the chain on the positive part of the remainder. Adding back $0.012$ times the fair fraction of these two layers still gives a mean at most $0.016216806$. In the maximum we need add it back only once on the union over the candidates.

Join centers of distance at most 18. There are at most two components, since three pair distances sum to at most $2n$. Add the sets along a spanning forest, parents first. For each edge of length $d$ the new set overlaps its parent's set in
$ sum_(u=0)^d sum_(v=0)^(27-d) binom(d,u) binom(27-d,v)
  bb(1)\{u+v in T, d-u+v in T\} $
points, counting separately the sites of disagreement and agreement. The minimum over $0<=d<=18$ is 5,834,400. Thus each edge saves more than $0.000521636$ in the mean. For $b=3,4$ balanced candidates subtract $(b-2)$ such savings from the sum in @k-candidates to get strictly below $4 C_n$.

== Two competing centers at 28 and 30 <k-pairs>

For two balanced candidates at distance $d$ let $k,k'$ be the respective distances from the coin word. For a nonnegative symmetric cutoff $w=w_d (k,k')$,
$ max(R_1,R_2)<=w+[R_1-w]_+ + [R_2-w]_+ , $ <k-cutoff>
where $R_1,R_2$ are their refunds. At each end bound the mean of its positive part plus half the mean of $w$ by $B_d$. Each end retains its own law $Q$.

In the chain starting from the first center mark the $d$ disagreements. At level $k$ with $j$ marked highs, $k'=k+d-2j$. Use this cutoff in the reward added to Eq.~#er(<k-transition>), retaining the weight $binom(n,k)$. For the mean of $w$ itself use the exact multiplicities $binom(d,j)binom(n-d,k-j)$ divided by $2^n$. The other end uses the same calculation by symmetry.

Take the following cutoffs in thousandths, with omitted entries zero and reflected entries equal. At 30 use 40 at $(16,17)$ and 30 at $(17,18)$. At $(17,17)$ use $40,50,60,65$ for $d$ in $0$–$4$, $5$–$10$, $11$–$16$, $17$–$20$, respectively. At 28 use @k-cutoffs.

#figure(
 table(columns:4,align:(right,left,right,left),inset:(x:9pt,y:2.1pt),
  rule,table.header([Even $d$],[Even entries],[Odd $d$],[Odd entries]),mid,
  [0],[40, 0, 40, 0, 40, 50],[1],[70, 30, 50],
  [2],[40, 0, 50, 10, 50, 40],[3],[60, 30, 50],
  [4],[50, 10, 50, 20, 50, 50],[5],[50, 20, 30],
  [6],[60, 20, 50, 20, 50, 50],[7],[50, 30, 30],
  [8],[60, 20, 50, 30, 50, 40],[9],[50, 30, 30],
  [10],[30, 10, 50, 30, 20, 10],[11],[50, 30, 30],
  [12],[50, 50, 60, 30, 50, 50],[13],[50, 30, 30],
  [14],[40, 50, 60, 40, 40, 50],[15],[40, 60, 10],
  [16],[30, 50, 60, 30, 40, 30],[17],[40, 60, 10],
  [18],[20, 40, 60, 40, 30, 20],[19],[40, 60, 10],rule),
 caption:[Cutoffs $1000 w_d$ at 28 flags. The even columns list $(15,15)$, $(15,17)$, $(16,16)$, $(16,18)$, $(17,17)$ and $(18,18)$ in order. The odd columns list $(15,16)$, $(16,17)$ and $(17,18)$.],
) <k-cutoffs>

Join two balanced centers at distance at most 19 for 28 flags or 20 for 30 flags. Over these distances the largest $B_d$ is at most $0.018736284$ or $0.020749760$, respectively, both below $C_n$. Every three centers contain an edge by the bound $2n$ on the sum of distances. With three balanced candidates use one edge and the two single bounds in @k-candidates. With four, two disjoint edges suffice when available.

*A triangle and an isolated point.* This is the only remaining graph. Indeed, pairwise intersecting edges either share a vertex or form a triangle. A shared vertex would leave three independent vertices. Each triangle vertex is within 8 or 9, respectively, of the antipode of the isolated center. Thus triangle distances are at most 16 or 18.

Take half the sum of the three right sides of Eq.~#er(<k-cutoff>). Two edges contain a vertex of maximum refund, and the third pays at least its own cutoff. We can therefore subtract half the least of the three cutoffs pointwise. Use this saving at 28 only. With triangle distances $a,b,c$ for pairs $12,13,23$ and isolated candidate cost bounded by $M_0$ from the balanced column, the total cost is at most
$ M_0+B_a+B_b+B_c-frac(1,2)bb(E) min(w_a,w_b,w_c) $ <k-triangle>
at 28, and at most the same sum without the subtraction at 30.

For the mean in Eq.~#er(<k-triangle>) let $s=(a+b+c)/2$. The three centers all agree on $n-s$ sites. On $s-c,s-b,s-a$ sites respectively the first, second or third differs alone. If the coin word has distances $x,y,z$ to the centers and differs on $i$ common sites, it differs from the two agreeing centers on $(y+z-c)/2-i$ sites of the first type. Thus the multiplicity of $(x,y,z)$ is
$ sum_(i=0)^(n-s) binom(n-s,i)
  binom(s-c,(y+z-c)/2-i) binom(s-b,(x+z-b)/2-i) binom(s-a,(x+y-a)/2-i) . $
Invalid lower arguments give zero. Multiply by the least cutoff at $(x,y),(x,z),(y,z)$, sum over $x,y,z in \{15,16,17,18\}$ and divide by $2^n$. Every other triple contributes zero.

Enumerating sorted nonnegative triangle distances within the stated bounds, with even perimeter and the triangle inequality, gives 285 and 385 triples respectively. The least margins below $4 C_n$ exceed $0.000448497$ and $0.000141990$ nats. This completes the common maximum estimate.

*Reproduction.* Run `python3 -BS` followed in turn by each of `projections.py`, `drift_controls.py`, `drift_tail.py` and `competing.py` in the same directory with assertions enabled. The second checks 430 bins against all 139 scalar bounds and 4,374 single-class transitions against all feasible individual indices and interpolating pairs. It also recovers the squared component masses by inclusion and exclusion for four small pair laws with both cut sizes. One attains equality in Eq.~#er(<k-drift>) with positive increase $2/3$. #endproof

== Four answers at 24 through 26 flags <k-short>

We now prove $Delta>0.000781n$ for $n=24,25,26$ with at most four answers. At these lengths we can use all six distances between the four centers. At 24 flags we also need to know how many coordinates have all four centers in agreement. The six distances alone can leave this count undetermined.

*Choosing a constant for the four answers.* Fix $lambda$ at the value in @k-short-prices throughout each length. We will allow $f$ to depend on the pair word and the tuple of candidate replies in Eq.~#er(<k-common>). To see why, go back to the log-sum step proving Eq.~#er(<d-bound>). Before taking positive parts it gives
$ G_i>=frac(1-lambda,D)sum_(x in cal(B)_i)b_s (x)
         +t_i (ln lambda-ln K_i^*) . $ <k-unclipped>
Use Eq.~#er(<k-affinity>) also on null cells, with the same null conventions. A zero weight contributes zero, and $K_i^*>0$ at positive weight. On summing, the first term gives $1-lambda$ by completeness on the full word alphabet. Expand the second as in Eq.~#er(<k-common>). Writing $K_s^*$ for the value at the candidate and pattern selected by the common coins, we have
$ Delta>=bb(E)sum_s b_s (x)[1-lambda+ln lambda-ln K_s^*] . $
The bracket is at least $f-[f+lambda-1-ln lambda+ln K_s^*]_+$. Since $sum_s b_s (x)=1$, after fixing the tuple and pair word we may use #emph[one] $f$ for the whole maximum, before drawing the coins. Thus on each tuple it suffices to bound the fair mean of the maximum strictly below $4 C_n$, where $C_n=(f-0.000781n)/4$. The coefficient $1-lambda$ in the uniform word charges stays fixed across tuples.

#figure(
 table(columns:6,align:right,inset:(x:8pt,y:3pt),
  rule,table.header([$n$],[$lambda$],[$f$],[$C_n$],[$S-C_n$],[$C_n-T$]),mid,
  [25],[0.960],[0.080],[0.01511875],[0.00056],[0.00114],
  [26],[0.968],[0.089],[0.01717350],[0.00111],[0.00153],
  [24],[0.968],[0.080],[0.01531400],[0.00130],[0.00154],rule),
 caption:[Upper bounds $S$ and $T$ on the mean refund for a balanced candidate and for one with any singleton cut, respectively. The alternative $f=0.090$ at 24 flags is used only for two disjoint pairs together.],
) <k-short-prices>

== Comparing different singleton choices <k-transfer>

At a fixed hypothetical reply, write $I(i)$ for the balanced positions high in pattern $i$. Let $i-d$ reverse a high choice to low and put
$ tau_i=sum_(d in I(i))(xi_(i-d)-xi_i)_+, quad g(t)=min(t,3/5). $
If $I(i) subset.eq I(ell)$, #emph[whatever the singleton choices], then
$ tau_i<=1-xi_ell . $ <k-inclusion>
Indeed in the decomposition proving Eq.~#er(<k-drift>), a component that fails at $i$ and passes at $i-d$ must be perpendicular to the uniform direction on the high endpoint at $d$. The recovered components are disjoint for different $d$. They all still fail at $ell$, proving the claim. The inclusion is essential. Restricting just one balanced high endpoint to one name and keeping all other registers independently uniform gives an increase of $2/3$ on reversing it, while the pattern with this endpoint low has zero projection loss.

Consequently we can deduct $g(tau_i)$ at one pattern and add $g(1-xi_ell)$ at another, with equal weights, whenever the patterns are coupled with this inclusion. These adjustments apply to the #emph[weighted sums] along the #link(<k-chain>)[random chains]. The refund at $t$ balanced highs and $j$ singleton highs uses Eq.~#er(<k-scale>) with exponent $t$ on $3/2$.

*One singleton.* Use the same uniform ordering of $r=n-1$ balanced positions for both choices on the singleton. Each chain weights the refund at step $t$ by $binom(r,t)$. On the singleton-high chain deduct $2^r a_t g(tau_i)$ at the three steps in @k-transfer-data. On the singleton-low chain add
$ 2^r g(1-xi_ell) sum_t a_t gamma_t $
at step $K$. The first $t$ highs are contained in the first $K$, so Eq.~#er(<k-inclusion>) suffices even with $gamma_t=1$. At 25 and 26 we allow the extra factors $gamma_t=(r-t)/(r-K)>=1$. Add the two final bounds and divide by $2^n$.

#figure(
 table(columns:5,align:right,inset:(x:8pt,y:3pt),
  rule,table.header([$n$],[Steps $t$],[$10^6 a_t$ in order],[$K$],[$gamma_t$]),mid,
  [25],[13, 14, 15],[2500, 1000, 1700],[17],[$(r-t)/(r-17)$],
  [26],[13, 14, 15],[0, 3700, 2700],[17],[$(r-t)/(r-17)$],
  [24],[12, 13, 14],[2000, 4000, 2700],[16],[1],rule),
 caption:[Moving a charge between the two chains at one singleton. All other $a_t$ vanish.],
) <k-transfer-data>

*Two singletons at 24.* Order all $n$ positions together. At rank $k=t+j$, the probability of counts $(t,j)$ is
$ p(t,j)=frac(binom(n-2,t)binom(2,j),binom(n,t+j)). $
Within these counts the two high sets are independently uniform. Keep the weight $binom(n,k)$ on the refund. At each of $(11,2),(12,2),(13,2)$ deduct $2^n dot 0.0005 g(tau_i)/p(t,j)$. At $(14,1)$ add $2^n dot 0.0015 g(1-xi_ell)/p(14,1)$. Indeed for each source take a uniform 14-element balanced superset and independently retain one singleton high uniformly. This gives the target distribution. The factors $1/p$ cancel the probabilities of visiting the indicated counts, and Eq.~#er(<k-inclusion>) covers all three deductions. Even the two counts at rank 15 can be coupled this way. Only their marginal laws enter the sums.

*Computing a deduction.* Suppose $t$ of the $k$ predecessors reverse a balanced choice, and $q=k-t$ reverse a singleton. Here $q=0$ on a chain restricted to the balanced sites. In current bin $z$ take $p=min(z+1,G-1)$ and the two concave majorants $U,V$ from Eq.~#er(<k-transition>). For class mean offsets $x,y$ above $p$ we have $t x+q y<=G-z$ and $frac(t x,G)<=tau_i$ by the same bin comparison as in Eq.~#er(<k-budget>). Therefore with a deduction $c g(tau_i)$ we may use the maximum of
$ frac(t U(p+x)+q V(p+y),k)-c min(frac(t x,G),3/5) $ <k-deduction>
on that budget with $0<=x,y<=G-1-p$. Omit absent terms. Take the larger of the ordinary continuation minus $frac(3c,5)$ and the maximum with linear deduction $frac(c t x,G)$. After multiplying by $k$ the latter reduces the $U$ slopes by $frac(c k,G)$ per unit of budget, leaving the $V$ slopes unchanged. Spend on the largest remaining positive slope first. Add the weighted refund afterwards. For an addition use $g((G-z)/G)$ in bin $z$.

Use the #link(<k-rounding>)[bin bounds] with the degree-eleven bound on $h$. Round deduction coefficients and flat deductions down, additions up. Round each allocated gain up, and in the two-class case round up again after division by $k$. In the one-class case take gains directly in units of the mean continuation. Use $G=2048$ for zero and one singleton. At two, three and four or more singletons use $G=1024,128,64$ respectively at 25 and 26, and $512,256,64$ at 24. From two singletons onward use the chain on all positions with singleton positions marked. Only the specified counts receive adjustments.

#figure(
 table(columns:4,align:right,inset:(x:9pt,y:3pt),
  rule,table.header([$n$],[$m=0$],[$m=1$],[$m>=2$]),mid,
  [25],[15,662,713],[13,963,282],[13,405,916],
  [26],[18,264,980],[15,630,581],[15,471,468],
  [24],[16,605,486],[13,744,823],[13,598,875],rule),
 caption:[Mean refund upper bounds in billionths of a nat from `mixed_cuts.py` and `transfer.py`. The last column maximizes over the indicated shapes, including $m=n$.],
) <k-short-means>

These bounds imply @k-short-prices. With at most two balanced candidates the cost is at most $2(S+T)<4 C_n$. For comparison, omitting the transfers at 24 on the same grids gives savings from $C_n$ of only $0.000359575$ and $0.001129609$ at one and two singletons, rounded down.

== Comparing three or four centers directly <k-direct>

We need upper bounds on the mean maximum for a set of balanced candidates. Regard the candidates as labeled vertices, allowing repeated centers. Call a triple of vertices a face. Write $P_d$ for the bound on a pair at distance $d$, #emph[including both ends], obtained from Eq.~#er(<k-cutoff>). For a face with distances $a,b,c$ on edges $12,13,23$, let $L$ be the mean of the least of its three edge cutoffs. The count after Eq.~#er(<k-triangle>) gives $L$ using the ranks with nonzero entries. Two bounds for this face are
$ S+min(P_a,P_b,P_c), quad frac(P_a+P_b+P_c-L,2). $ <k-face>
The second counts the winning vertex twice and removes half a cutoff paid by the unused edge.

We can also bound the maximum on a face or on all four vertices in one calculation. For $l=3,4$ let $k_i$ be the distance of the coin vector to center $i$. Choose a single symmetric table $v$ of nonnegative payments on rank pairs and put
$ W=max_(i<j) v(k_i,k_j), quad
  max_(1<=i<=l) R_i <= W+sum_(i=1)^l [R_i-W]_+ . $ <k-many>
Here $R_i$ denotes the refund at vertex $i$. We pay $W$ once on the common cube. The different terms in the sum can use different joint pair laws.

Take the vertex whose residual we are bounding as origin, complementing coordinates to make its center zero. Group positions by the string $b$ of $l-1$ bits describing which of the other centers disagree with the origin. Let $z_b$ be the group size and $u_b$ the number high at the origin within the group. Its rank is $k=sum_b u_b$. In the rank of another center this group contributes $u_b$ for a zero bit and $z_b-u_b$ for a one. Thus the whole rank list, hence $W$, is available at each vector $u$. Compute the mean of $W$ with weights $2^(-n) product_b binom(z_b,u_b)$. Check that this charge agrees for every choice of origin.

For the residual use the uniform order on all $n$ positions with level weight $binom(n,k)$. At each $u$ the possible predecessors $u-e_b$ have probabilities $u_b/k$ for $k>0$. With $U_b$ the corresponding suffix majorants of the cumulative maxima and $p=min(beta+1,G-1)$ in current bin $beta$, the generalization of Eq.~#er(<k-transition>) is
$ max frac(1,k)sum_b u_b U_b (p+x_b), quad
  0<=x_b<=G-1-p, quad sum_b u_b x_b <= G-beta . $ <k-shared-budget>
Omit empty classes and use zero continuation at $k=0$. Equation~#er(<k-budget>) gives a #emph[single] budget for all classes. Conditional on the actual high set there are $u_b$ possible deletions in each class and the earlier order is uniform at each predecessor. Jensen within each class and the same ordering of slopes prove the formula. The width of a segment in budget units is multiplied by $u_b$. Identical score arrays can be combined by adding their multiplicities, and constant tails earn nothing further. Add the weighted bin bound on $[R_i-W]_+$, take cumulative maxima and continue. As before, divide the largest last score by $2^n$.

For three centers the four types have sizes $n-s,s-c,s-b,s-a$ for agreement and for each vertex differing alone, where $s=(a+b+c)/2$. At the first vertex, with these counts indexed by $0,1,2,3$, the other two ranks are $k+a-2(u_1+u_2)$ and $k+b-2(u_1+u_3)$. The corresponding eight counts for four centers will be needed at 24 flags.

== All six distances at 25 and 26 <k-six-distances>

All cutoff tables below give thousandths of a nat on unordered rank pairs with repetition, listed in lexicographic order. Reflect the entries and use zero outside the stated ranks. At distance $d$ a pair calculation keeps only entries whose rank sum has the parity of $d$. In Eq.~#er(<k-many>) keep all ten entries on the specified four ranks.

For 25 and 26 take the 53 rows `CUTS[n][d]` of `quartet.py`, for $0<=d<=n$, on ranks 13 through 16 and 14 through 17 respectively. Use $G=2048$ except at 26 with $9<=d<=25$, where $G=8192$. Evaluate $P_d$ by the #link(<k-pairs>)[two-center calculation]. At 26 also apply Eq.~#er(<k-many>) on the seven faces in @k-direct-faces. Use $G=512$ and the ten entries
$ (20,35,50,0,50,54,30,36,22,20) $
from `three_centers.py` on ranks 14 through 17.

#figure(
 table(columns:4,align:right,inset:(x:8pt,y:2pt),
  rule,table.header([Distances],[Saving],[Distances],[Saving]),mid,
  [14, 14, 18],[1,243,824],[16, 17, 19],[797,691],
  [14, 14, 20],[722,158],[16, 18, 18],[736,278],
  [14, 16, 22],[59,972],[17, 17, 18],[895,811],
  [16, 16, 20],[508,259],[],[],rule),
 caption:[Lower bounds on $3 C_n$ less the direct upper bound for a face at 26 flags, in billionths of a nat.],
) <k-direct-faces>

For each face keep the least of Eq.~#er(<k-face>) and any direct bound. With three balanced candidates use the face bound plus $T$. With four, let $F_i$ bound the face omitting vertex $i$ and let $P_(i j)$ denote the pair bound at the distance of $i,j$. Take the best of
$ min_(i,j,k,l) (P_(i j)+P_(k l)), quad S+min_i F_i, quad frac(1,3)sum_i F_i , $ <k-covers>
where the first minimum is over the three disjoint pairings. For the last bound three faces contain a winning vertex at every coin word. The choice among these #emph[mean] bounds is made for the tuple before the coins are drawn.

Try every sorted triple of distances on $12,13,23$ satisfying the triangle inequalities with even perimeter at most $2n$. Every permutation of those edges comes from a vertex relabeling. Extend by all distances on $14,24,34$ for which the other faces pass the same tests. All distances are integers from zero through $n$. This includes every possible configuration, since at a given position three centers contribute zero or two to their perimeter. The comparison may include infeasible extensions as well.

#figure(
 table(columns:6,align:right,inset:(x:6pt,y:3pt),
  rule,table.header([$n$],[Faces],[Extensions],[Two pairs],[Face and single],[Four faces]),mid,
  [25],[640],[426,456],[73,339],[80,724],[272,393],
  [26],[710],[526,960],[140,146],[72,325],[314,489],rule),
 caption:[Counts in `quartet.py`. The last three columns count the best bounds in Eq.~#er(<k-covers>), taking the first on ties.],
) <k-extensions>

In @k-extensions use units of $10^(-12)$ for sums over the cube, rounding divisions up before normalization. At 25 and 26 the smallest margins below $4 C_n$, rounded down in billionths of a nat, are 761,484 and 545,601 with at least one nonbalanced candidate, and 27,282 and 9,832 with all four balanced. In the latter case the largest upper bounds occur at $(15,17,18,18,17,15)$ and $(12,12,16,22,16,18)$ in the order $12,13,23,14,24,34$.

== When the six distances leave a choice at 24 <k-twentyfour>

For $l$ vertices call $l C_n$ minus an upper bound on their mean maximum the saving. A negative saving on one pair can still be useful if the opposite pair saves enough. Use $lambda=0.968$ and, initially, $f=0.080$. The exact tables in `fees24.json` all use ranks 13 through 16. The following rules specify how to check them.

*Pairs.* Each of the 25 rows in `pairs80` gives the distance, grid size $G$ (2048 or 8192), a lower bound on the saving #emph[per end] in millionths and then the pair cutoffs in thousandths with the parity convention above. Verify twice this saving against $2 C_n-P_d$. The 12 rows in `pairs90` instead take $f=0.090$ and $C_n=0.017814$. They can be used only when both edges of a disjoint pairing have entries there. This gives an alternative estimate for the #emph[entire tuple] by Eq.~#er(<k-unclipped>).

*Faces.* Use Eq.~#er(<k-face>) on all 575 sorted faces at $f=0.080$. For 350 of them also use Eq.~#er(<k-many>). Each row of `triangles` gives the three sorted distances, $G$ (512 or 1536), a zero-based index into the nine tables in `profiles` and a lower bound on the #emph[whole face] saving in millionths. Each profile supplies the ten entries of $v$ in thousandths. With three balanced candidates add $T$ to the face bound. Including the cases with fewer balanced candidates, the margin below $4 C_n$ is at least $0.000090$.

*Relabeling.* For four balanced candidates group opposite edges into columns
$ mat(12,13,23;34,24,14), quad
  mat(a,b,c;d,e,f') . $ <k-opposite>
The second array gives their distances. Enumerate all three columns of distances, sorting the two entries of each and then the columns lexicographically, allowing equality. Vertex permutations induce every column permutation, since even the permutations fixing vertex one act in all six ways. Double transpositions then reverse any two columns. For instance $(12)(34)$ reverses the last two. Thus after sorting we must also try the reversal of the third column alone, unless some column has equal entries and can absorb an extra reversal.

As before, each face must satisfy the triangle inequalities and have even perimeter at most 48. This gives 79,819 distance arrays. Check Eq.~#er(<k-covers>) at $f=0.080$ and the available whole pairings at $f=0.090$. Use the verified lower savings from the tables. Round savings down in billionths of a nat, including the mean least cutoff before halving in Eq.~#er(<k-face>) and the result of each division. These comparisons suffice on 79,242 arrays, with smallest positive margin at least 213 billionths.

*The remaining coordinates.* With vertex one at the origin, let $A,B,C$ be the sets of disagreements of vertices two, three and four with it. In the notation of Eq.~#er(<k-opposite>), their sizes are $a,b,f'$ and
$ abs(A ∩ B)=frac(a+b-c,2), quad abs(A ∩ C)=frac(a+f'-e,2), quad abs(B ∩ C)=frac(b+f'-d,2) . $
Try every integer size of $A ∩ B ∩ C$ from zero to the smallest pairwise intersection. Subtraction now gives the eight counts of the regions of these sets. Keep exactly the nonnegative solutions. The resulting 639 count vectors must match the rows of `arrays` exactly, without duplicates. The first eight entries list the counts in binary order 000 through 111 with membership in $A$ as leading bit. The last is the zero-based profile index.

For each vector apply Eq.~#er(<k-many>) to all four vertices, with $f=0.080$ and $G=256$. To change origins, start with bits $(0,b_2,b_3,b_4)$ and subtract the new origin bit modulo two from all others. For reuse take the lexicographically least count vector over permutations of the three remaining vertices. Every residual uses the same profile. The smallest direct saving is at least $0.000252493$ at $(0,4,0,14,0,3,3,0)$. This completes the three lengths.

== Arithmetic for the joint estimates <k-short-checks>

At 24 the direct calculations for three and four vertices use `coincidence.py` and `cube.cpp`. Round bin bounds from multiples of $10^(-12)$ up to multiples of $10^(-8)$ before the recursion. Cutoffs are exact in both units. Use Eq.~#er(<k-shared-budget>), rounding a fractional rise up before rounding the division by $k$ up. Compute the common charge at all ranks, even where a particular vertex has zero refund.

For the compiled calculation $n<=24$, $G<=4096$ and refund and cutoff entries in integer units are at most $2 dot 10^7$. A continuation never exceeds the largest previous score. Indeed only the last segment can have fractional gain and the sum before division is bounded by the integer weighted sum of class maxima. Rounding up preserves this bound. Thus every score is at most $M=2^24 dot 2 dot 10^7$ by summing the level weights. Slope cross products and partial gain numerators are at most $4096 M$ and weighted sums at most $24 M$, within signed 64-bit arithmetic. The product of the factors $z_b+1$ is at most $4^8$. Indeed, after padding to eight with ones their sum is at most 32, so apply the arithmetic–geometric mean inequality. The product times $G$ is checked against 32 million.

*Reproduction.* With all files together, run `python3 -BS` followed by each of `mixed_cuts.py`, `transfer.py`, `quartet.py` and `twentyfour.py`, using the full calculations with assertions enabled. The last uses `clang++` with C++17. The accompanying `mixed_checks.py` and `transfer_checks.py` test Eq.~#er(<k-deduction>) by direct interpolation and check the transfer weights. The tests in `center_checks.py` include 2,600 comparisons of Eq.~#er(<k-shared-budget>) with enumeration of the possible supporting slopes. Run `small_cubes.py` the same way to compare the distance enumeration with 6,944 four-center choices through five bits and 318 compiled results with exact Python calculations. #endproof

== Four answers at 23 flags <k-23>

We prove $Delta>0.000781 dot 23$ with at most four answers. The common maximum in Eq.~#er(<k-common>) still applies. Fix $lambda=0.945$ throughout. As in Eq.~#er(<k-unclipped>), we may choose one $f$ for the entire tuple after fixing the pairs and candidate replies but before drawing the orientation coins. Write $C_f=(f-0.000781 dot 23)/4$. We start with $f=0.073$, giving $C_f=0.01375925$.

*At least one candidate with a singleton cut.* Use the 139 planes and #link(<k-rounding>)[bin bounds], including the four terms for the logarithm and the degree-eleven bound $h<=0.074570351489$. In the #link(<k-transfer>)[transfer calculation] at one singleton use rates $2900,2300,1700$ in millionths at steps 12, 13, 14, paying at 16 with $gamma_t=1$. At two singletons keep the transfers from $(11,2),(12,2),(13,2)$ to $(14,1)$, including the inverse probabilities and the deduction on balanced reversals alone. With more singletons mark them all in the chain on all positions.

#figure(
 table(columns:5,align:right,inset:(x:7pt,y:3pt),
  rule,table.header([Singletons],[0],[1],[2],[3 through 23]),mid,
  [Grid $G$],[4096],[4096],[512],[256, then 64],
  [Mean at most],[0.014600383],[0.012482110],[0.012105825],[0.011985190],rule),
 caption:[Upper bounds on the fair mean refund of one candidate in `mixed_23.py`. Use 256 bins at three singleton cuts and 64 at all higher counts.],
) <k-23-mixed>

Measure excess above $C_f$ in millionths of a nat per vertex. By @k-23-mixed the excess is below 842 for a balanced candidate and below $-1277$ for any other. With at most two balanced candidates the total excess is below $2(842-1277)$. With three, sort their distances $a<=b<=c$. For the #link(<k-pairs>)[pair bound] at distance $d$ write $e_d$ for the excess #emph[per end], so the cost is at most $2 C_f+2 dot 10^(-6)e_d$.

Use the 21 rows of `mixed_fees_23.json`. Each gives $d$, $G$ and cutoffs in thousandths on ranks 12 through 15 with the #link(<k-six-distances>)[parity convention]. Use $G=1024$ through distance 9, 2048 at 10 through 12 and 4096 at 13 through 20. Enumerate all 514 sorted triples of nonnegative integers with $a+b>=c$ and even sum at most 46. In 497 cases $a<=12$ and $e_a<211$. This edge and the third vertex cost less than $2(211)+842=1264$ in excess. In the other 17 cases $c<=20$. Take half the sum of the three edge bounds. The largest $e_a+e_b+e_c$ occurs at $(13,14,19)$ and is below 1257. Adding the fourth candidate gives a margin greater than $0.000013$ nats in every mixed case.

== Interpolating the refund for balanced cuts <k-23-scalar>

For four balanced candidates we keep the position #emph[within] each projection bin. At rank $k$ put $A=lambda(4/5)^23 (3/2)^k$, $q=A xi$ and abbreviate $K_i^*$ in Eq.~#er(<k-affinity>) to $K$. We construct upper bounds on the refund by linear interpolation at $xi=i/G$, $0<=i<=G$. Each interval needs a bound valid all the way across it.

*Through $q=1$.* With $1/2<=p<=1$ use $b=1/sqrt(p)$ in the nonnegative-slope family of Eq.~#er(<k-plane>). By $2sqrt(p q)<=p+q$,
$ K<=e^(1-p)[p(2p-1)+2(1-p)sqrt(p q)]<=e^(1-p)[p^2+(1-p)q] . $
The log tangent at $p e^(1-p)$ gives
$ h+ln K<=h+ln p+frac(1-p,p)q . $ <k-23-plus>
On intervals with $q<=1/2$ this gives zero refund at $p=1/2$, since $h<=0.19$ and $ln 2>0.69$. On the remaining intervals with right end at most one, try Eq.~#er(<k-23-plus>) with $p$ equal to each endpoint and the midpoint in $q$, clamped to $[1/2,1]$.

*From $q=1$.* Use the #link(<k-projections>)[shifted squares] at $b=i/4096$, $3072<=i<4096$. Take $1000 epsilon=15,6,3,1$, changing value at $i=3202,3280,3374$ respectively. Check $s+epsilon<b$ and $F(s+epsilon)<=delta<=u epsilon^2$ as before. Each resulting bound $u+c sqrt(q)+d A$ has $c<0$, so is convex in $q$. For each interval with left end at least one, select a minimizing plane at each endpoint and the midpoint. For #emph[each selected plane] let $L$ join its two upper endpoint values. Convexity gives $K<=L$ throughout. With $m$ the mean of the two values rounded down and clamped to $[1/2,1]$, use
$ h+ln K<=h+ln m+frac(L-m,m) . $ <k-23-minus>

For each line take the positive parts at both ends. Their chord dominates the positive part of the line by convexity. Among rounded pairs no higher than the rounded cap $h$ at either end choose the least sum, breaking ties lexicographically. Use constant $h$ if needed, including on intervals straddling one. At every shared knot take the larger of the two required heights.

*Rounding.* In `affine_refunds.py` use units $10^(-12)$ internally. For $h$ bound $-ln lambda$ above by
$ 2 sum_(j=0)^15 frac(t^(2j+1),2j+1)+frac(2 t^33,33(1-t^2)), quad t=frac(1-lambda,1+lambda) . $
For $ln x$ in Eqs.~#er(<k-23-plus>) and~#er(<k-23-minus>) subtract twice the odd series in $(1-x)/(1+x)$ through degree 25, rounding the ratio, square, successive powers and subtracted terms down. Use the earlier exponential bounds and round $h$ and the expanded coefficients up. Round $sqrt(q)$ down by integer square root for negative slopes, selecting by the lower envelope as before, with the smaller slope at ties. Round the selected plane values up at the endpoints. Round the nonnegative heights and cap up to multiples of $10^(-10)$, then the stored knots up to multiples of $10^(-8)$ for the chain.

Using both ends of one line matters even on a physical cell. At $k=13$, $f=0.073$ take uniform survivors on a fraction $xi$ of the box, independent of the loss, with constant positive likelihood. Then $K=q e^(1-q)$. The fractions $12/16,13/16,14/16$ all give integral support sizes. The outer refunds are below $0.054829$ and $0.073274$ while the middle exceeds $0.067018$. A chord between the separate outer estimates misses by more than $0.002966$. The comparisons in `affine_checks.py` use the degree-23 Taylor polynomial as a lower bound for the exponential by the sign of its remainder.

== One price throughout each interval <k-23-price>

We need a second interpolation, this time for the mean of the preceding scores in the random order. Retain the #link(<k-direct>)[coordinate types] for three or four centers. At a fixed high set of size $k>0$, let $m_j$ count predecessors of type $j$, so $sum_j m_j=k$. By induction let $V_j$ be nondecreasing piecewise linear upper bounds on their earlier conditional scores, with knots $0,1,dots,G$ in the coordinate $x=G xi$. Conditional on the high set, each deletion has probability $1/k$ and the order up to that predecessor is uniform.

If $x_a$ are the actual predecessor coordinates, Eq.~#er(<k-drift>) gives $sum_a (x_a-x)_+<=G-x$. At any price $p>=0$ per unit of increase define
$ H_j (x,p)=max_(x<=t<=G) [V_j (t)-p(t-x)], quad
  B(x,p)=frac(p(G-x)+sum_j m_j H_j (x,p),k) . $ <k-23-dual>
Each earlier score of type $j$ is bounded by $H_j (x,p)+p(x_a-x)_+$, using monotonicity below $x$. Thus $B(x,p)$ bounds the mean. For $i-1<=x<=i$, the maximum defining $H_j$ need only test $t=x$ and the knots $i,dots,G$. All these values are affine in $x$ at fixed $p$. Hence $B$ is convex on the interval and the chord between its endpoint values is valid.

Optimizing the endpoints separately can fail. In `chord_tests.py` take $G=k=3$ and one type with knot values $(0,0,1,1)$. At $x=1$ the price $p=1$ gives $2/3$, attained by moving two predecessors to 2. At $x=2$ the optimum is one. At $x=3/2$ all three predecessors can reach 2 since the total increase is $3/2=G-x$. The mean can reach one under this constraint, above the chord value $5/6$.

*Choosing the price.* At the right knot $i<G$ start each type at $i$ on the upper concave hull of its knots from $i$ through $G$. Visit segments in decreasing order of positive slope, charging $m_j$ times their width against $G-i$. Use the slope of the first segment that would exhaust or exceed this budget, including exact exhaustion. Use zero if positive slopes run out first. For $i=G$ use the largest last rise $V_j (G)-V_j (G-1)$.

To evaluate $H_j (i,p)$ take the knot reached on each hull before the exhausting segment, or after all positive segments if $p=0$. The slopes already traversed are at least $p$ and the remaining ones at most $p$, so these knots maximize the priced value. At the left end use
$ H_j (i-1,p)=max(V_j (i-1),H_j (i,p)-p) . $
Take the ceiling of each endpoint of $B$ in integer units, retaining the larger value where intervals meet. Keep even an endpoint bound above the maximum earlier score.

At a state $u$ of the coordinate counts let $W(u)$ be a common nonnegative payment. The inequality in Eq.~#er(<k-many>) holds for any such function. Add $binom(23,k)$ times the positive part of the current refund bound minus $W(u)$ at each knot. Taking positive parts preserves an upper chord by convexity, and replacing the resulting row by cumulative maxima can only raise its interpolant. This proves the induction, starting with zero continuation at rank zero. Take the last value at the final rank for each vertex. Add the common payment with the full binomial multiplicities once and divide the total in integer units by $10^8 dot 2^23$.

In `linear_prices.cpp` identical predecessor rows can share a multiplicity and each final plateau can be stored from its first knot. Entries for refunds and payments are at most $10^8/5$. Each score is checked on storage against $M=2^23 dot 10^8/5$. Price numerators are at most $M$, denominators at most $G<=1024$. After clearing the price denominator, each endpoint numerator in Eq.~#er(<k-23-dual>) is at most $1024(23+1)M$. This leaves room for upward division and for the next weighted refund in signed 64-bit arithmetic.

== Covering the four balanced candidates at 23 <k-23-cases>

Use the tables in `fees23.json`. Measure savings from $l C_f$ for $l$ vertices, rounded down in billionths of a nat. Each of the twelve entries in `profiles` gives the ten payments of Eq.~#er(<k-many>) in thousandths on unordered pairs from ranks 12 through 15, with repetition, in lexicographic order. Reflect the entries and use zero elsewhere. Profile indices start at zero.

*Faces.* Use $f=0.073$ and $G=160$. Each row in `faces` gives three sorted distances, a profile index and a lower saving for the whole face. Check all 514 faces. The omitted single costs at most 845,000 in excess in these units by @k-23-mixed. If the four face savings are $b_j$, the last two comparisons of Eq.~#er(<k-covers>) give the lower saving
$ max(max_j b_j-845000, floor(frac(1,3)sum_j b_j)) . $
Use the enumeration by #link(<k-opposite>)[opposite edges] with distances through 23 and perimeter at most 46 on each face. Keep this estimate only when it strictly exceeds 5,000. It covers 57,846 of 63,624 distance arrays, with least retained saving 5,115.

*Four vertices.* For every remaining array enumerate the triple intersection sizes as at #link(<k-twentyfour>)[24 flags], retaining all nonnegative eight-count vectors in the same binary order. There are 7,031 distinct vectors. Use $f=0.073$, $G=48$ and profile zero for 6,445 of them. The 448 rows in `overrides` give the eight counts, a replacement grid and profile index, keeping $f=0.073$. The 138 rows in `direct` give the eight counts, $1000 f$, $G$ and an explicit list of payments in units of $10^(-8)$. Check that these two lists name distinct vectors in the remaining set and apply the default to its complement.

The explicit list has one entry for every $0<=u_b<=z_b$, with $u_0$ varying fastest, then $u_1$ and so on. When changing the origin, permute the types as before and replace $u_b$ by $z_b-u_b$ wherever the new origin bit is one. Carry the #emph[same] payment to the transformed state. For profiles it suffices to recompute from the ranks. Check equality of the total common charge at all four origins and count every residual even on repeated centers.

#figure(
 table(columns:8,align:right,inset:(x:6pt,y:2.4pt),
  rule,table.header([$f$],[$G$],[Vectors],[Saving],[$f$],[$G$],[Vectors],[Saving]),mid,
  [0.073],[48],[6445],[6329],[0.073],[160],[5],[30637],
  [0.073],[56],[22],[10256],[0.094],[64],[133],[84682],
  [0.073],[72],[136],[5375],[0.094],[160],[2],[242952],
  [0.073],[80],[38],[5056],[0.094],[256],[1],[61601],
  [0.073],[96],[46],[5607],[0.094],[384],[1],[89625],
  [0.073],[128],[201],[20647],[0.126],[128],[1],[415806],rule),
 caption:[Direct four-vertex comparisons at 23 flags. Each saving is the smallest in its group, rounded down in billionths of a nat. One $f$ applies to the whole tuple.],
) <k-23-savings>

All direct savings in @k-23-savings exceed 5,000. At $(0,2,2,16,0,3,0,0)$ with profile 2 and grid 80, the cost numerator is $46164139903470$ over $10^8 dot 2^23$, leaving $4241946130$ in the numerator. Thus even the smallest margin is at least $0.000005056$ nats. Together with the mixed cases this gives the required strict bound.

*Reproduction.* Run `python3 -BS` followed by each of `mixed_23.py`, `mixed_23_checks.py`, `affine_checks.py`, `twentythree.py` and `chord_tests.py` with assertions enabled. The last two use `clang++` with C++17. Omit options to `twentythree.py` for the full check. #endproof

== Four answers at 22 flags <k-22>

We prove $Delta>0.000781 dot 22$ with at most four answers. Keep $lambda=0.965$ throughout. In Eq.~#er(<k-unclipped>) take one $f$ for a whole tuple before drawing the coins, and put $C_f=(f-0.000781 dot 22)/4$. Unless specified otherwise use $f=0.077$, giving $C_f=0.0149545$. We sharpen two steps of the comparison. We average the transfer over subsets, and for two configurations we hold one orientation bit fixed while ordering the other positions.

*Averaging over subsets.* Recall $tau_i$ from Eq.~#er(<k-inclusion>), the sum of positive increases in $xi$ on reversing one of the balanced high choices at $i$. Fix a target pattern $ell$ with 15 balanced highs. For the source pattern $i$ take a uniform $t$-subset of these as its balanced highs. Its singleton choices may differ. For $8<=t<=15$, $a=t/15$ and $c>=0$,
$ bb(E)[tau_i thin bar.v thin ell]<=a(1-xi_ell), quad
  bb(E)[min(tau_i,a c) thin bar.v thin ell]<=a min(1-xi_ell,c) . $ <k-22-subset>
Indeed, consider one orthogonal component in the proof of Eq.~#er(<k-inclusion>). Suppose $r$ of the 15 high registers are perpendicular to the uniform direction in this component. When $r=0$ no balanced reversal at the source can recover it. Otherwise the component fails at the target, and recovery at the source requires selecting exactly one of the $r$ registers. The probability is
$ frac(r binom(15-r,t-1),binom(15,t))<=frac(t,15) . $
At $r=1$ there is equality. The ratio of successive positive numerators is $frac((r+1)(16-r-t),r(15-r))<=1$ for $t>=8$. Each component counts at most once. Sum over the squared masses and apply Jensen for the second inequality.

For each source rate $v_t$ deduct $v_t min(tau_i,a c)$ at the source and add $v_t a min(1-xi_ell,c)$ at the target, using the following normalizations. A uniform target followed by a uniform subset has the requisite uniform source law.

+ With one singleton, take it high at $t=11,12,13$ with $10^6 v_t=2600,4300,3000$, respectively, and low at the target. Use $c=3/5$ and multiply both adjustments by $2^21$ on the two chains of 21 balanced cuts.
+ With two singletons, take both high at $t=10,11,12$ with $10^6 v_t=1000,1500,600$, and one uniformly chosen singleton high at the target. Use $c=4/5$ on the chain of all 22 positions. Multiply each adjustment at $t$ balanced and $j$ singleton highs by $2^22 binom(22,t+j)/(binom(20,t)binom(2,j))$, including at the target $(15,1)$.

Use Eq.~#er(<k-deduction>) with cap $a c$ and charge only the balanced reversals. Round source coefficients and flat deductions down and target additions up. With three or more singletons mark all of them in the full chain without transfers. Use the #link(<k-rounding>)[139 planes and four-term logarithm] with the degree-eleven upper bound $0.077627177644$ on $h$.

#figure(
 table(columns:5,align:right,inset:(x:7pt,y:3pt),
  rule,table.header([Singletons],[0],[1],[2],[3 through 22]),mid,
  [Grid $G$],[8192],[8192],[512],[256, then 64],
  [Mean at most],[0.016496251],[0.013388981],[0.012762481],[0.013100311],rule),
 caption:[Single-candidate bounds in `mixed_22.py`. Use 256 bins at three singleton cuts and 64 above three.],
) <k-22-mixed>

Thus a balanced candidate costs below $C_f+0.001542$ and every other candidate below $C_f-0.001565$. With at most two balanced candidates the margin below $4 C_f$ exceeds $0.000046$ nats.

== Applying the face bounds at 22 <k-22-faces>

Use the #link(<k-23-scalar>)[interpolated refunds] and Eq.~#er(<k-23-dual>) with the same rounding as at 23. The schedule in `fees22.json` uses the #link(<k-23-cases>)[same profile convention] on ranks 12 through 15. Savings are rounded down in billionths of a nat. For each of the 458 sorted faces, `faces` gives its three distances, a profile index and the required saving from $3 C_f$ at $G=96$.

*Three balanced candidates.* For 449 faces the saving exceeds $-1540000$, so adding a nonbalanced candidate suffices. On eight more faces the rows in `three` give the distances followed by explicit payments on count vectors. Apply Eq.~#er(<k-many>) with these payments and $G=256$. For sorted distances $a,b,c$ on $12,13,23$ put $s=(a+b+c)/2$. Use group sizes $(22-s,s-b,s-a,s-c)$, with disagreement bits of values one and two for vertices two and three. As at 23 the payments are in units of $10^(-8)$, with the first count varying fastest. Transport them under changes of origin. The least saving on these eight faces is $-1504238$, again sufficient. This leaves $(1,21,22)$.

*Four balanced candidates.* Use the original $G=96$ face savings $b_j$ and the relaxed single excess 1,600,000. Keep
$ max(max_j b_j-1600000, floor(frac(1,3)sum_j b_j)) $
when it exceeds 10,000. Of the 50,284 arrays in the #link(<k-opposite>)[opposite-edge enumeration], 45,855 pass with minimum retained saving 10,040. Enumerating all possible triple intersections for the rest gives 5,154 distinct eight-count vectors. Reserve $(0,0,0,21,0,1,0,0)$.

For 4,567 vectors use profile 6 at $G=48$. The 571 rows in `overrides` specify the counts, grid and profile. The 15 rows in `four` specify the counts and explicit payments, using $f=0.097$ and $G=96$ for each entire tuple. Check distinctness and coverage as at 23. All 5,153 direct savings exceed 5,000. The smallest, 5,692, occurs at $(0,1,0,19,0,2,0,0)$ with profile 7 and grid 72.

== Why hold a bit fixed? <k-22-order>

In a backward traversal from all high, the mean at a given high set can combine histories that removed an exceptional bit at different times. A bound retaining only the expected increase at each step can lose a constraint across these histories. For an actual projection field let $mu_t$ be its mean on uniform $t$-subsets of the other 21 positions with the exceptional bit low. Retaining just the $t$ ordinary predecessors in Eq.~#er(<k-drift>) and dropping the positive parts gives
$ t(mu_(t-1)-mu_t)<=1-mu_t . $
For example, in a uniform deletion order start a numerical score at $1/2$ and raise it permanently to one if the exceptional bit is deleted second. At $k$ high positions, $k$ times the conditional expected positive increase never exceeds one minus the current score. The only possible increase has probability $1/21$ at the second step when the first deletion was ordinary. Yet conditional on the exceptional bit being low, the means at ordinary ranks 21 and 20 are $1/2$ and $3/4$. They violate the displayed inequality. Holding the bit fixed enforces a separate chain for each value.

*The reserved quartet.* Up to coordinate flips and relabeling, the four centers are zero, the exceptional bit alone, the remaining 21 bits and all bits. Take $f=0.150$. If $t$ ordinary bits are high at the first center, the four ordinary ranks are $t$ or $21-t$. Use the symmetric cutoff $W_t$ given in millionths, indexed by $min(t,21-t)$ starting at zero,
$ (0,0,0,0,0,0,4,71084,100477,116719,50070) . $
At each center hold its exceptional high bit $j$ fixed. Use the bin calculation of @k-22-mixed at $G=4096$ with $h$ recomputed for this $f$. At ordinary rank $k$ use full rank $k+j$ for the refund and weight $binom(21,k)$ for the residual after subtracting $W_k$ and clipping. If $M_j$ bounds the conditional mean residual, the mean maximum is at most
$ 2^(-21)sum_(k=0)^21 binom(21,k) W_k + 2(M_0+M_1) . $
The charge is paid once and each of four candidates averages its two conditional estimates. The margin below $4 C_f$ exceeds $0.000969$ nats.

== The face at distances one, 21 and 22 <k-22-last>

Return to $f=0.077$. Take the first balanced center as zero. The second differs only at the exceptional position and the third differs exactly on the other 21. With $t$ ordinary highs and exceptional bit $j$ at the first center the ranks are $t+j$, $t+1-j$ and $21-t+j$. Apply Eq.~#er(<k-many>) to all four candidates with $W_j (t)$ in @k-22-cuts. Keep the #link(<k-23-scalar>)[scalar knots] in units of $10^(-10)$ throughout Eq.~#er(<k-23-dual>).

#figure(
 table(columns:7,align:right,inset:(x:7pt,y:2.5pt),
  rule,table.header([$t$],[8],[9],[12],[13],[14],[15]),mid,
  [$j=0$],[0],[20272],[43720],[37470],[54088],[295],
  [$j=1$],[1190],[19073],[43722],[843],[49007],[40],rule),
 caption:[Common payment in millionths of a nat. Omitted entries are zero.],
) <k-22-cuts>

Fix one bit $b$ of each candidate in turn and order the remaining 21 sites uniformly. At rank $k$ subtract the payment and clip at zero before multiplying by $binom(21,k)$. Sum over $b=0,1$ and divide by $2^22$. For the three balanced candidates fix their respective exceptional bits and use $G=512$. At full rank $k+b$ their payments are $W_b (k)$, $W_(1-b) (k)$ and $W_b (21-k)$ respectively. Pay $W$ once with weights $2^(-22)binom(21,t)$ for each $j,t$. Together with the three residuals this costs at most $3 C_f+0.001612135$. With two or more singletons the fourth candidate costs below $C_f-0.00185$ by @k-22-mixed.

*One singleton on the fourth candidate.* Fix its singleton bit $b$. Use $G=160$ and $A=lambda (4/5)^21 (3/2)^k (2/5)4^b$. To recover $W_j (t)$ mark the $d$ ordinary balanced sites where this candidate's high direction differs from the first center. Let $u,v$ count its ordinary balanced highs on unmarked and marked sites, respectively.

+ If the singleton is exceptional, $t=u+d-v$ and $j$ is $b$ or its complement. Both choices at each $0<=d<=21$ give 44 cases.
+ Otherwise there are 20 ordinary balanced sites and the exceptional site is its own class. Write $e$ for its high bit at the fourth candidate. Then $t=u+d-v+b'$ and $j=e'$, where the primes independently preserve or complement their bits. The four choices at each $0<=d<=20$ give 84 cases.

Use these classes for the predecessors. Averaging over all high sets at each rank preserves Eq.~#er(<k-22-subset>) for any residual reward. At $k=11,12,13$ set $P_k=2^21 v_k$ with the one-singleton rates above. For $b=1$ deduct $P_k min(tau_i,k/25)$ at these ranks. For $b=0$ add $(sum_(k=11)^13 frac(k P_k,15)) min(1-xi,3/5)$ at rank 15. The change of slope is a knot since five divides $G$.

*The deduction with several predecessor classes.* All $k$ predecessors reverse a balanced choice, including the exceptional site when present. Thus $sum_a (x_a-x)_+=G tau_i$ at $x=G xi$. For the linear deduction $P_k tau_i$ put $gamma=frac(k P_k,G)$. At any $p>=gamma$ the continuation after deduction is at most
$ frac((p-gamma)(G-x)+sum_j m_j H_j (x,p),k) . $
Indeed, subtracting the linear term leaves price $p-gamma$ on the actual sum of increases, at most $G-x$. Use the larger of $gamma$ and the price chosen at the right knot in Eq.~#er(<k-23-dual>) throughout each interval. If raised to $gamma$, evaluate the suffix maxima directly. Otherwise subtract $frac(P_k (G-x),G)$ from the ordinary endpoint bound. For the flat alternative subtract $frac(k P_k,25)$ from the ordinary bound. Use the larger estimate at each endpoint. Both alternatives are convex on the interval, so the chord covers their maximum. Round additions and bounds up and deductions down.

Over all 128 placements the fourth residual saves at least $0.001651526$ from $C_f$, covering the excess of the other three with more than $0.000039$ nats to spare. This proves the 22-flag bound.

*Reproduction.* Run `python3 -BS` followed by each of `mixed_22.py`, `mixed_22_checks.py`, `twentytwo.py` and `one_bit_slice.py` with assertions enabled. Run `twentytwo.py` without options. It builds `linear_prices.cpp` with `clang++`, C++17 and `-DCHECK_22`. The integer bounds for 23 flags still suffice. #endproof

#pagebreak(weak: true)
= Four answers from the ternary tetracode <app-l>

We prove Proposition 3. Bob can tell Alice which of four directions to use when choosing her cuts by testing overlapping triples. With disjoint queries, attaining the optimum requires a different report. We use $H_2$, $h_2$ and $I_2$ for entropy, binary entropy and mutual information in bits. All yields here are $frac(Y,ln 2)$ per four flags.

== The two alternatives at each loss <l-input>

Number the positions $0,1,2,3$. In each position divide sites $0,1,2,3,4$ in order into three consecutive colors with sizes
$ (3,1,1), quad (3,1,1), quad (2,2,1), quad (1,2,2), $
respectively. Identify the colors with $bb(F)_3$. Choose the word $a$ of omitted colors uniformly from the ternary tetracode~#c(24)
$ D=\{(p,q,p+q,p-q) : p,q in bb(F)_3\}. $ <l-code>
Occupy the two remaining colors at each position, with independent uniform site names inside them. In lexicographic order of $(p,q)$ the products of the occupied class sizes are $8,12,24,12,144,36,24,36,72$, giving 368 possible pair words. Use this joint law in Eq.~#er(<prep>). These choices specify amplitudes and are never read out.

Write $U,V$ for the color words of $X,E$. Given $a$, the 16 orientations are equiprobable and $a+U+V=0$. Any two coordinates specify a codeword uniquely. Each coordinate vanishes on two nonzero codewords. These four pairs are disjoint and exhaust the eight nonzero codewords. Thus two distinct codewords agree in exactly one coordinate. Fixing coordinate $j$ at a given color defines a three-point line in direction $j$.

The nine disjoint balls of radius one cover all $9(1+8)=81$ words. Thus every word outside $D$ has a unique expression $b+delta e_j$, with center $b in D$, unit vector $e_j$ and $delta=plus.minus 1$. Write $J$ for its error position $j$. The only codewords differing from it everywhere are the other two on the line through $b$ in direction $j$. A codeword itself has no such partner in $D$.

Consequently $U$ and $V$ are each uniform on the 72 words outside $D$. At loss $V=c-delta e_j$ let $a,b$ be the other two points of this line through $c$. Since $a+b+c=0$, the two possible pairs of omission and survivor are
$ (a,b+delta e_j), quad (b,a+delta e_j), $ <l-alternatives>
each of unconditional mass $1/144$ at this loss. In particular $J(U)=J(V)$. Only Bob has the survivor, and neither laboratory receives the loss.

== Allowing every cut of the sites <l-colors>

Introduce a table $L$ of independent uniform names, one per position and color, independent of the colors and orientations. Write $L(u)$ for the corresponding site word. Setting $X=L(U)$ and $E=L(V)$ reproduces the joint law since the two words use disjoint entries. For the complete public records $F=(S,R)$ of the two measurements,
$ H_2 (X thin bar.v thin E,F)
  =C+H_2 (U thin bar.v thin V,F,L)-I_2 (L;F thin bar.v thin E), quad
  C=frac(4+2 log_2 3,3). $ <l-table>
Indeed $H_2 (X thin bar.v thin E)=H_2 (U thin bar.v thin V)+C$. The loss names give no further information about $U$ given $V$. Each survivor color is marginally uniform, so its mean log class size is one third of the sum of the three log sizes. The records depend on $U,L,E$ only through $X,E$. Expand $I_2 (X;F thin bar.v thin E)=I_2 (U,L;F thin bar.v thin E)$ by taking $L$ first and use that $E,L$ together determine $V,L$ and conversely.

Fix the table. At each position any legal cut restricts to a partition of the three representatives isolating one occupied color. The word of isolated colors differs everywhere from $a$, so it is compatible with exactly two omissions $a,b$. Pool all replies giving the same unordered edge $\{a,b\}$. This can only raise the conditional color entropy. Conversely a common cut for either endpoint of the edge isolates $c=-a-b$ off their agreeing position $j$ and $a_j+1$ there. Use entire colors for these cuts. Such replies and color reports attain the color calculation plus $C$, since $F$ then depends only on $U,V$ and the information cost in Eq.~#er(<l-table>) vanishes. Complete all unused inputs by a fixed answer and legal cuts as in Section~#sec(<model>).

== Two bounds on the color entropy <l-prices>

Fix an answer $s$ and write $q_(a b)$ for the probability at omission $a$ of replying with edge $\{a,b\}$. Its row sum over $b!=a$ is one. For an edge with agreeing position $j$ and a sign $delta$, put $w_a=b_s (L(a+delta e_j))$ and likewise for $b$. At the loss in Eq.~#er(<l-alternatives>) only this edge can preserve both alternatives. Its contribution after pooling, multiplied by 144, is
$ G(w_b q_(a b),w_a q_(b a)), quad
  G(x,y)=(x+y)h_2 (x/(x+y)), quad G(0,0)=0. $ <l-edge>
Sum over all unordered edges and both signs. Since $G(x,y)<=x+y$ and $w_a,w_b<=1$, the nine row sums give at most $2 dot 9/144=1/8$ bit per answer.

For the second bound we exchange the two likelihoods on the right of the inequality
$ G(w_b q_(a b),w_a q_(b a))
  <=2sqrt(w_b q_(a b) w_a q_(b a))
  <=w_a q_(a b)+w_b q_(b a). $ <l-swap>
For $z>1$ the derivative of $G(z,1)/sqrt(z)$ has the sign of
$(z-1)ln(1+1/z)-ln z<0$, since $(z-1)/z<=ln z$. This proves the first inequality by homogeneity and symmetry, with strictness for unequal positive arguments. The second is arithmetic–geometric mean. Now at each $a,j,delta$ the sum of $q_(a b)$ over neighbors in direction $j$ is at most one. Summing $w_a$ over answers gives one. Hence each direction contributes at most $2 dot 9/144=1/8$ bit over all answers combined.

Select $min(m,4)$ directions and report $J(U)$ if selected, using any selected answer otherwise. At answer $j$ choose either neighbor of $a$ in direction $j$ with probability $1/2$ and use the common cut for that edge. At each selected direction all nine edges and both signs give $G(1/2,1/2)=1$. Thus the exact optimum with at most $m>=1$ answers is
$ C+frac(min(m,4),8). $ <l-opt>
With compulsory early choice, dropping the report after fixing the cuts gives the one-answer upper bound. A constant likelihood attains it when the likelihood is free. Omitting Bob's measurement gives the same $C+1/8$.

== Equality and the unique four answers <l-equality>

At yield $C+1/2$ every table must attain the half-bit bound. Indeed the pooling gain and the information cost in Eq.~#er(<l-table>) are nonnegative. Two consequences hold for every answer, even with a larger alphabet.

+ *One direction per center.* If $w_a>0$, the whole reply row at $a$ must go to neighbors in direction $j$. Thus this answer cannot occur at words with the same center and different error positions.
+ *A matching partner.* If also $q_(a b)>0$, both inequalities in Eq.~#er(<l-swap>) must be equalities. Their rightmost side is positive. Hence $w_b q_(a b)=w_a q_(b a)>0$ and $w_a q_(a b)=w_b q_(b a)$. In particular $w_b=w_a$ and $q_(b a)=q_(a b)$. The answer occurs equally often on the two words in Eq.~#er(<l-alternatives>).

Each answer covers at most 18 of 72 words, so $H_2 (S)>=H_2 (S thin bar.v thin L)>=2$. With four answers each center needs a distinct label per direction, deterministic on both signs. On a three-point line each label for its direction needs a partner, forcing a single label. Lines of different directions intersect and need different labels. Hence each direction has its own label throughout.

Changing one table entry preserves 12 site words in each direction, forcing the labels to agree. Such changes connect all tables, proving uniqueness up to one permutation on the site support.

Deleting position $j$ and testing membership in the projection of $D$ succeeds exactly when $J(U)=j$ on this support. Test $j=0,1,2$ successively, stopping at the first success and assigning 3 after three failures. The overlapping triples give just four exposed paths, of entropy two bits.

== Disjoint queries that compute the direction <l-direction>

At each node Bob queries one, two or three unused positions. The recorded prefix selects the group. Its outcome likelihoods use only that prefix and those symbols. The answer exposes the whole transcript. Fix the table and any independent public lottery. Each leaf likelihood factors between the first group $B$ and its complement. Thus its support is a rectangle before intersection with the 72 possible words.

Suppose the transcript determines $J$. The words in Eq.~#er(<l-alternatives>) differ at all three positions other than $j$. If the split divides these three, a rectangle containing both also contains one word with just one of those three symbols replaced by its counterpart. This word still lies outside $D$ by minimum distance three. Its error position has changed, since deleting $j$ would otherwise give two projected codewords at distance one. Hence the two alternatives cannot share a leaf.

Only a split isolating $j$ can earn anything in direction $j$. The first split is fixed before seeing the input, so the direction bound gives at most $C+1/8$. Reveal $U_0$ and compute $J$ from that prefix and the last triple. Use the uniform neighbor rule in direction zero. The two alternatives agree at zero when $J=0$, attaining the bound. The loss is exactly $3/8$ bit.

== Disjoint queries at the unrestricted optimum <l-trees>

Now allow any exposed transcript attaining $C+1/2$. Two first inputs sharing a prefix admit a common continuation given identical remaining symbols. Such completions cannot have the same center and different directions.

Take any pair of matching words $a+delta e_j,b+delta e_j$ in a leaf. For $k!=j$, replace both symbols at $k$ by the third color. The resulting words have a common center and different directions. Indeed let $d_i$ be the columns of the parity check matrix
$ M=mat(-1,-1,1,0; -1,1,0,1). $
Each $d_i$ spans a different line through the origin in $bb(F)_3^2$. A word with error position $i$ has syndrome on that line. The new syndromes are $delta d_j plus.minus eta d_k$ with $eta!=0$, since the two changes are opposite. They are nonparallel and point in the two remaining directions. The corrected words therefore still agree at $j,k$, so they are the same codeword.

If $B$ has three positions, take $k$ outside $B$ and choose a matched pair with $j!=k$. Such a pair exists by completeness and matching. The replacement preserves the two first inputs and gives a common remaining symbol, a contradiction. If $B$ has two positions, take $j$ outside $B$. The matched first inputs differ in both positions. Choose one symbol from each at different positions and complete this mixed pair to a codeword. Its remaining symbols complete the two original first inputs to errors at different positions of this codeword, again impossible.

Thus $B=\{k\}$. For any positive first outcome let $P$ be its support on the three colors. Extend one of its symbols to a word with $j!=k$ and take a positive leaf. Matching requires a second color in $P$. A third would allow the replacement above in this same leaf, since subsequent queries never return to $k$. Hence $P$ is a pair. At $j!=k$ the matching center is now unique, with the same symbol at $j$ and the other member of $P$ at $k$. This pairing is an involution. In every leaf below the first outcome, the two likelihoods agree, including simultaneous zeros. Summing leaves shows that the first likelihood is constant on $P$.

The column sums force the total first likelihood assigned to each pair to be $1/2$ at either member. Thus $P$ is uniform over three pairs. Given a particular first outcome, the 48 possible words with $U_k in P$ are uniform. Only six have center outside $P$ at $k$, since they must have error position $k$. Each leaf covers at most 12 others, two signs at each of six centers. Consequently any $r$ leaves carry conditional mass at most $(6+12r)/48$. At least four leaves are needed per first outcome, and their conditional probabilities are majorized by $(3/8,1/4,1/4,1/8)$. By concavity of entropy and the chain rule,
$ |"supp"(S)|>=12, quad
 H_2 (S)>=log_2 3+H_2 (3/8,1/4,1/4,1/8)=3.49060156295 dots . $ <l-min>
Conditioning on the table and public lottery can only reduce support and entropy. The bounds concern the record itself, before any compression with side information.

== Attaining both minima <l-attain>

First report a uniform color $t!=U_0$. On the remaining triple $w=(U_1,U_2,U_3)$ use a star and the three codewords $c$ with $c_0=t$ as labels. Call $w$ a puncture if it extends to a codeword $d$, necessarily unique. On a puncture send the star, except that if $d_0=t$ send one fixed codeword label for this $t$. On a nonpuncture send the unique label $c$ disagreeing with $w$ throughout the triple. Indeed the forbidden values of $c_1$ are $w_1,w_2-t,t-w_3$. Their sum vanishes exactly on punctures. Off the punctures exactly two are distinct.

On a star or when $a_0=t$, Alice uses the uniform neighbor rule in direction zero. In all other cases she takes the edge from $a$ to $b=-a-c$ with certainty. For $J=0$ the two alternatives have identical first symbol and both punctures extend to first color $a_0$. They share the transcript for either $t$ and give the usual contribution $1/8$ from this direction. For $J!=0$ take $c$ from the loss in Eq.~#er(<l-alternatives>). Both alternatives differ from $c$ everywhere. Each gives $t=c_0$ with probability $1/2$, then sends $c$ and leads to the common edge. Each of the three remaining directions therefore gives $1/8$ as well.

Given $t$, each label $c$ admits eight triples disagreeing with it, including the two punctures from the other codewords with first color $t$. The six nonpunctures each allow two first colors. The three punctures with extension color $t$ add six words to one label. Each other puncture allows one first color and gives the star. The counts $18,12,12,6$ attain both bounds in Eq.~#er(<l-min>). This proves Proposition 3. #endproof

*Full support.* Mix the preparation, direction likelihood and uniform neighbor reply separately at weight $epsilon=10^(-4)$ with uniform laws on all pair words, four answers and legal cuts, respectively. Use one square root per outcome. Conditional entropy is concave in each mixture, giving at least $(1-epsilon)^3(C+1/2)$. For any ternary strategy on this input, conditioning on the prior mixture label costs at most $h_2 (epsilon)$. Each loss permits at most $4^4$ survivors, giving the upper bound $(1-epsilon)(C+3/8)+8epsilon+h_2 (epsilon)$. The gap exceeds $1/10$ bit by $C<3$ and $h_2 (epsilon)<=2sqrt(epsilon)$. The companion #box[`damping/error-controls.md`] also treats deletion of one survivor from a flat row of rank 40. The program `tetracode.py` checks the site calculations.

#pagebreak(weak:true)
= Five flags with any finite first alphabet <app-m>

At five flags we prove, with no bound on the finite number of answers,
$ 1.082 Delta >= 1-e^(-0.004245) > 1.082 dot 0.00391497 . $ <m-result>
Here $D=(5/2)^5$, $N=5^5$ and $Delta=ln D-Y$. Use the ordered experiment of Section~#sec(<model>). To see the difficulty, fix four letters of a survivor word. Two distinct positive likelihoods on the resulting line can fit the two sides of a cut perfectly. A comparison that chooses the best cut for each line can lose all the benefit of using one report. We will use the probability of isolating a particular letter. At each answer and direction, that probability is the same for all the lines, before weighting by the likelihood.

== The price of omitting a letter

Let $U$ be uniform on the $N$ words. The orientation word is determined by either the survivor or the loss given the reply, and identifies the survivor given the pairs and reply. Hence
$ Y<=H(X thin bar.v thin S)-H(X thin bar.v thin A,S), quad
   Delta>=D_"KL" (P_X ∥ U)+I(A;S). $ <m-fresh>
Indeed, remove the orientation entropy from $H(X thin bar.v thin S,R)$ and condition that subtracted entropy further on $A$. Use conditional independence of the reply and survivor given $A,S$, and then $H(X thin bar.v thin A)=5 ln 2$ and the Markov chain $A-X-S$.

After the answer, choose a fresh independent fair orientation of the same pairs. Its survivor marginal is still $P_X$. By data processing the mean divergence of its law given $S$ from $U$ is at most $Delta$. This divergence bounds the sum of the five individual divergences from uniform. For direction $i$ and answer $s$, select a name $j$ and set $P_(i s)=Pr(j in A_i thin bar.v thin S=s)$. In that direction the new survivor equals $j$ with probability $P_(i s)/2$. Testing the one-letter divergence with $-0.2$ on $j$ and zero elsewhere gives
$ -0.1 P_(i s)-ln((4+e^(-0.2))/5)>=0.1(0.369-P_(i s)). $
We may replace the right side by its positive part. For $i$ uniform and $0<=L_(i s)<=0.041$,
$ bb(E)_(i,S) L_(i S) (0.369-P_(i S))<=0.082 Delta. $ <m-incidence>
The answer in this expectation has its actual probability. Terms at null answers vanish.

== A charge shared by five directions

Use the hypothetical reply weights $mu_s$ and laws $Q$ of Eq.~#er(<prelaw>), writing $m_x^0=D Q_X (x)$ within the box containing $x$, $b=b_s (x)$ and $t^0=bb(E)_Q b$ for that box. Use $c$ of Eq.~#er(<j-cost>) with $c(0,b,0)=b$. The equality in Eq.~#er(<j-exact>) is valid for every finite alphabet, so $⟨c(m_x^0,b,t^0)⟩<=Delta$. On a line in direction $i$ let $h_i^0$ be the common total of $m_x^0$ on either half. It is the mass of edges crossing the cut, in the same units. These edges are obtained by retaining both endpoints at $i$ and fixing the other four survivor letters in $Q$. In particular Eq.~#er(<j-mass>) applies separately at every answer.

Set
$ H=19.54, quad rho=0.87, quad V=H/4, quad gamma=0.75, quad theta=0.25 . $
At a fixed word in a box the five lines inside the box meet only there. Hence $sum_i (h_i^0-m_x^0)<=D-m_x^0<5 H$. We may add to the cost in direction $i$ the signed quantity
$ gamma T_i=gamma ((h_i^0-m_x^0)/H-1)[rho b-V t^0]_+ . $
Its average over the five directions is nonpositive because the bracket uses the same $t^0$ throughout.

== The comparison on a whole line <m-line>

At each $i,s$ take the largest probability $pi$ under $mu_s$ of isolating a single specified letter at $i$. Use the following closed bands, either choice allowed on a boundary.
#align(center)[
#table(columns:(auto,auto,auto,auto,auto),align:center,
  rule, table.header([Band], [0], [1], [2], [3]), mid,
  [Range of $1000 pi$], [0–90], [90–117], [117–150], [150–1000],
  [$1000 L$], [0], [8], [22], [41], rule)
]
For bands 1 to 3 fix $j$ attaining the maximum. In band 0 take any least-likely letter of the line under this answer. Its isolation probability is in the indicated band and $L=0$, so no line-dependent letter is needed in Eq.~#er(<m-incidence>).

For a line and answer put $b_+=sum b$ along the line. Omit an answer on this line if $b_+=0$, since its cost is nonnegative and its actual incidence is zero there. For a scale $0.92<=z<=1.04$ common to the line, set
$ beta_x=b/b_+, quad t=t^0/b_+, quad m_x=m_x^0/z, quad h=h_i^0/z . $
Write $m_(x y)$ for scaled edge masses with these vertex sums. With $t$ constant on each half and sums over the five letters define
$ g&=sum_x (c(m_x,beta_x,t)+((h-m_x)/H-1/z)[rho beta_x-V t]_+), \
 M&=sum_x m_x beta_x, quad d_j=sum_(y!=j) m_(j y) (beta_j+beta_y) . $
Both endpoints of an edge contribute to the incidence $d_j$. More precisely, average over replies with $mu_s$, multiply by $z b_+/5$, sum over answers and average over uniform lines. This gives unit mass from $M$ and the actual probability of the indicated incidence from $d_j$ where a price is charged.

Put $q=-0.015$ and $f=0.004245$. For each descending likelihood vector $beta$, band and allowed rank of $j$, we will certify prices $p,w,r$ with $w>=0$. These are auxiliary numbers. Write $sigma=theta ln((4+e^(5w/theta))/5)$ and $I$ for the indicator that the cut isolates $j$. Let $pi_*$ be the upper band endpoint for $r>=0$, the lower otherwise. The requirements are
$ 0.92 <= exp(q+2.5p+sigma) <= 1.04, $ <m-range>
$ gamma g + L(0.369 M-d_j)+q(M-1)+p(h-2.5)
   +w m_j-sigma+r(I-pi_*) >= f . $ <m-dual>
The same prices must cover all proper cuts, all $0<=h<=D/0.92$, every compatible edge law, both nonnegative half parameters and the entire range of $z$.

*Why this suffices.* Recall $u_x=N Pr(X=x)$ and $u=sum_x u_x/5$ on the line. Write $a_x=u_x/z$, $overline(a)=u/z$ and $D_a=sum_x psi(a_x)/5$. Average over answers on the line with weights $b_+/5$, denoted by a bar over the expression. Use $bb(E)_mu$ for the inner average with the corresponding $mu_s$. The mean line cost including the direction charge is at least
$ 1-z+u ln z + z overline((gamma bb(E)_mu g+theta D_a)). $
This follows by expanding $psi(m_x^0)=z psi(m_x)+1-z+m_x^0 ln z$, using Jensen on the $theta$ fraction of $psi$ and applying Eq.~#er(<j-mass>) and completeness at every word. For each answer use $theta D_a>=w a_j-sigma overline(a)$ by normalizing the $a_x$ and dropping $theta psi(overline(a))>=0$. The bound holds also at $overline(a)=0$.

Now $bb(E)_mu r(I-pi_*)<=0$ and $overline(bb(E)_mu M)=overline(a)$. Add the actual incidence charge and use Eq.~#er(<m-dual>). The line lower bound becomes
$ 1-z+u ln z+z f+(z-u)C, quad C=overline(q+2.5p+sigma) . $
Choose $z=e^C$, admissible by Eq.~#er(<m-range>). The bound is now $1-z+z f+z ln z>=1-e^(-f)$. Average over lines and directions and apply Eq.~#er(<m-incidence>) to obtain Eq.~#er(<m-result>).

== Reducing the incidence to two half costs

Set $ell=L/gamma$, $nu=(q+0.369 L)/gamma$ and $W=w/gamma$. Index names within a half by $i$. To lower bound the variable part $g+nu M-ell d_j+W m_j$, use on each half the cost
$ sum_i (c(m_i,beta_i,t)+((h-m_i)/H-1/z)[rho beta_i-V t]_+
        +(1-a_i)m_i beta_i+chi_i m_i) . $ <m-half>
Here $a_i$ are new coefficients and all unassigned shifts $chi_i$ vanish.

+ If the cut isolates $j$, use $a_i=1-nu+ell$ everywhere since $d_j=M$. Keep $W h$ separately.
+ Otherwise take $a_j=1-nu+ell$, $a_i=1-nu$ on the rest of its side and $chi_j=W-u_*$ for a choice $u_*>=0$. On the opposite half at positive entries take $a_i=1-nu+[ell-frac(u_*,beta_i)]_+$. Indeed $ell sum_y m_(j y) beta_y <= u_* m_j+sum_y m_y [ell beta_y-u_*]_+$, with $y$ opposite. We try $u_*=W$, bounding the opposite $a_i$ from above by using each maximum $beta_i$ over the simplex. Alternatively take $u_*$ equal to 0, one half or one times $ell max_y beta_y$. For multiplier $v$ this permits the upper replacement $1-nu+(1-v)ell$.
+ One may always use just $d_j<=M$, dropping $W m_j$ when $j$ is not isolated.

Upper replacements for $a_i$ decrease the cost. One choice covers a whole simplex and interval for the given cut. Always $a_i<=A_0=1.056$. Entries with $beta_i=0$ may carry mass. Before the redistribution and shift terms, a summand is
$ beta_i+m_i t+m_i beta_i (ln(m_i beta_i/t)-1-a_i), $
with the continuous convention at missing mass and the direct convention at $t=0$.

== Tail estimates and marks

Put $F(h)=1-rho/0.92+rho h/H$ and $U_0=3.006>exp(A_0+rho/H)$. For the moment omit shifts. Add back at least $h min(0,chi_j)$ on the side of $j$. Let $B=sum_i beta_i$ on the half.

*Large totals.* If $z h>=H$, expand the coefficient of the positive part as $h/H-1/z-m_i/H$. In the first two terms use $rho beta_i-V t$ in place of the positive part. In the negative last term use $rho beta_i$. The available constant is at least $F(h)beta_i$. On a half of size $d$ the remaining linear allowance in $t$ is
$ t[h-d V(h/H-1/z)] >= d U_0 t, $
since $d<=4$ and $V/1.04>U_0$. This covers the deduction from minimizing $m_i beta_i (ln(m_i beta_i/t)-1-a_i-rho/H)$ over nonnegative $beta_i$. At zero $t$ use the direct convention. Thus the cost is at least $F(h)B$.

*Marks.* Below $z h=H$ call a name marked if $rho beta_i>V t$. With $k>=1$ marks use the preceding expansion on the marks alone. We claim a lower bound $B(F(h)-epsilon)$ with $epsilon=0.008$ for $3<h<6$, zero otherwise. After reserving that bound and minimizing over the letters as above, it suffices that
$ sum_"marked" exp(A_0+rho/H-epsilon/m_i)
 +sum_"other" exp(A_0-(1-F(h)+epsilon)/m_i)
 <= h+frac(k,4)(H/1.04-h). $ <m-mark>
At zero mass the deduction can be zero. For $h>=13$ the left side is at most $4 U_0$ and the right side exceeds it. On the rest check 1,300 intervals of width $0.01$. At upper endpoint $y$ put $b=1-F(y)+epsilon$, $l=4-k$, using the interior allowance for the interval and the stronger adjacent comparison at 3 and 6. For $l>0$ the tangent $c+t_* m$ to $exp(A_0-b/m)$ at $m_0=max(b,y/l)$ is an upper bound. Indeed the curve is concave above $b/2$, convex below, and the tangent intercept is nonnegative. For $l=0$ set $c=t_*=0$. Each marked term is at most
$ U_0-2 sqrt(U_0 t_* epsilon)+t_* epsilon+t_* m_i $
by $e^(-x)<=1/(1+x)$ and the arithmetic-geometric mean inequality. Add the bounds and check both endpoints in Eq.~#er(<m-mark>). The minimum surplus exceeds $0.046$.

*Small and large totals without marks.* Outside $[0.5,10]$, still with $z h<H$, the bound $B F(h)$ holds without marks. For $h<=0.5$ use $exp(A_0-(1-F(h))/m_i)<=m_i$ by monotonicity of the ratio up to $0.5$. For $h>=10$ take the tangent at $h/4$. The sum is at most $4 exp(A_0-4(1-F(h))/h)<=h$, since its ratio to $h$ decreases there. We can therefore use $d_j<=M$ and the two tail estimates outside the central range, testing the resulting affine inequalities at $0,0.5,10,107$ since $D/0.92<107$.

*Singletons.* On $[0.5,10]$ a singleton half with $m_i=h$ has cost at least $beta_i [1+h(ln h-a_i)]$ before shifts. Without marks this follows on minimizing in $t$. On a mark, the redistribution subtracts $(rho beta_i-V t)/z$. The surplus after minimization is at least
$ beta_i [h ln(1+V/(1.04h))-rho/0.92]>=0 $
by monotonicity and the endpoint $0.5$.

== Keeping the actual likelihoods on an unmarked half

Suppose $0.5<=h<=10$. Define $K$ to be the least number at least $max(0,max_i (-chi_i))$ such that
$ sum_(beta_i>0) exp(a_i-(K+chi_i)/beta_i)<=h . $ <m-root>
The cost in Eq.~#er(<m-half>) is at least $B-h K$. Add $K m_i$ per letter and minimize in each $m_i>=0$ before using the reserved $h t$. At $beta_i>0$ the deduction is at most $t exp(a_i-(K+chi_i)/beta_i)$. At zero the coefficient $K+chi_i$ is nonnegative. This proof also works when the inequality is strict at the initial $K$, or the entire half is absent.

The following procedure gives an affine bound in the simplex coordinates for each fixed $h$ and in $h$ for each fixed point in the simplex. Shifts are affine since the order of the letters is fixed. Interpolate rounded vertex shifts from below. Use upper constants $a_i$ on the domain. Bound $K$ in Eq.~#er(<m-root>) by monotonicity, using coordinatewise bounds on $beta_i$ and the appropriate endpoints for $h$ and $chi_j$, including the lower limit for $K$. The initial upper bracket 4 suffices since $4 exp(1.056-3.9)<0.5$ and $chi_i>=-0.1$.

For equality in Eq.~#er(<m-root>) put $r_i=(K+chi_i)/beta_i$ on positive entries. Over its enclosed range use
$ r e^(a_i-r)<= A_i+B_i r . $ <m-support>
A tangent at $0.5<=x<=1.48$ uses $A_i=x^2 e^(a_i-x)$ and $B_i=(1-x)e^(a_i-x)$. It works up to 2 by concavity and beyond by convexity if checked at the far endpoint. At $x<=1$ it is global by monotonicity to the right of one. If the lower endpoint exceeds $1.7$, the value there is also a constant upper bound. Use nonnegative $B_i$ when an entry can vanish.

Write $B_*=sum_i B_i$. Multiply Eq.~#er(<m-support>) by $beta_i$ and sum. On the side of $j$ subtract $chi_j exp(a_j-r_j)$ using zero exponential at an absent $j$. Then
$ (h-B_*) K<=A_*, quad
 A_*=sum_i A_i beta_i+chi_j (B_j-exp(a_j-r_j)), $
omitting the shift term on the other half. At each vertex bound the last term from above using the worse of the two exponential endpoints for the domain. The maximum of the two linear functions of the shift is convex, so vertex interpolation is an upper bound. If $B_*$ lies below the entire $h$ interval, bound $h K$ by $A_* h/(h-B_*)$. At each vertex use a secant for $A_* B_*>=0$ and a tangent otherwise. Interpolate these bounds. Include the initial $K$ case by taking the maximum also with 0 and $-h chi_j$ at the vertices and interval endpoints. This covers the whole domain by separate affinity.

Two simpler choices are $h$ times the bracketed upper bound on $K$, or directly the following lower bound on the half cost obtained by dropping the likelihood divergence and minimizing in the masses,
$ sum_i beta_i (1-e^(a_i-1))+h min(0,chi_j) . $
Use #emph[one] choice for the entire domain of that half. At each vertex and interval endpoint take the worse cost over marked and ordinary cases. For a singleton use a tangent to its convex expression. Adding the two half bounds and the remaining prices now requires only the ten vertex and endpoint checks in Eq.~#er(<m-dual>).

*An improvement for a shifted term.* In the highest band, for $j$ third or fourth in descending order and $beta_j>=0.08$ throughout the simplex, apply the tangent test instead to $r=K/beta_j$. We have
$ K exp(a_j-(K+chi_j)/beta_j)
  <= exp(a_j-x-chi_j/beta_j)(x^2 beta_j+(1-x)K). $
The part independent of $K$ is convex in $(beta_j,chi_j)$ by the perspective of the exponential, so interpolate from the vertices. The ratio $chi_j/beta_j$ lies between the vertex ratios. Take the maximum coefficient of $K$ at the vertices, respecting its sign. Use these two bounds for the contribution of $j$ to $A_*,B_*$ respectively, keeping the initial case. This avoids varying independently two occurrences of the same likelihood.

#pagebreak(weak:true)
== Cover and arithmetic <m-cover>

Sort $beta$ in descending order with ties broken consistently. The probability vectors uniform on nonempty prefixes span this simplex, with weights $i(beta_i-beta_(i+1))$ and $beta_6=0$. If the price search cannot certify a whole simplex, bisect a longest edge and keep #emph[both] children. The denominator $60 dot 2^45$ permits exact subdivision through depth 45. The check fails on an unresolved leaf.

Use `python3 -BS checks/real_lines.py`. Group 04 uses band 0 and the last letter. In each other band test all five ranks, numbered from zero. In `line_simplex/orient.cpp` the last three fields of each price row are $p,w,r$ in millionths. The first two affect search order only. Require $w>=0$, Eq.~#er(<m-range>) and both tails. Check all 15 proper cuts with $j$ on the first side, starting with 19 intervals of width $0.5$ in $h$ from $0.5$ to 10. An interval may be bisected with both endpoints retained. Every accepted subinterval uses both halves of the same cut. Previous failures may change the order of testing, never the required comparisons.

The check uses integer enclosures in units of $10^(-8)$ and a finer exponential table. For $U=10^14$ and $delta=10^(-4)$, lower integers for $U e^(plus.minus delta)$ are $U+10^10+500000+16$ and $U-10^10+500000-17$ respectively. The next integers are upper bounds by the cubic Taylor polynomial and a geometric tail. Multiply from zero with directed rounding. Handle a residual $0<=y<delta$ by $1+y<=e^y<=1+y+10^(-8)$. Below exponent $-24$ use zero and the upper bound at $-24$. Enclose logarithms by bisection, moving endpoints only on the required exponential test. For Eq.~#er(<m-root>) use 21 bisections in groups 14 and 20 and 11 elsewhere. The tangent search can choose any trial point. The inequality is checked over the certified interval. Main products use signed 64- or 128-bit integers with overflow trapping enabled.

Across the 16 groups there are 165,966 simplices including 82,991 accepted leaves. The deepest subdivision is 43. Each leaf covers its faces, including zero likelihoods and equal heights. The program checks the lengths and digests of all 16 generated trees. No saved tree is needed. #endproof

#pagebreak(weak:true)
= Changing the order while keeping the same projections <app-n>

Here we prove the four-answer assertion of Theorem 6 for $14<=n<=21$. At 21, even if two orders agree on the mean projection at #emph[every] pair of counts in blocks of 18 and 3 positions, they can still give different distributions there. For example, the values 0 and 1 in equal proportions and the constant $1/2$ agree in mean. They disagree on the mean of $[x-1/2]_+$. In the actual experiment, before selecting an answer, we have a much stronger constraint. One field of projections must be used in all orders. We will transfer functions of the projection between neighboring sets, crediting and debiting the very same value.

== What can change between tuples <n-unclipped>

Recall the affinity in Eq.~#er(<k-affinity>) and put
$ d_s (o)=1-lambda+ln lambda-ln K^*_(s,r_s) (i_s (o)). $
Use $+infinity$ at zero affinity and zero for terms with zero weight. The untruncated log-sum bound preceding Eq.~#er(<k-actual>) gives
$ Delta>=bb(E)sum_s b_s (X)d_s (o)>=bb(E)min_s d_s (o). $ <n-price>
Indeed the terms proportional to the uniform word probabilities sum to $1-lambda$, since the complete boxes partition all words, including unused ones. The terms with the actual answer weights have total weight one. Draw all four replies at the same pair word and expand those weights as in Eq.~#er(<k-common>). No other candidate enters the actual conditional entropy.

Keep $lambda$ fixed for a length. At a given pair word and tuple of candidate replies use a common $f$ and write $R_s=[f-d_s]_+$, suppressing $o$. Then
$ min_s d_s=f-max_s R_s+[min_s d_s-f]_+ . $ <n-correction>
One may choose $f$ separately for different tuples #emph[after] Eq.~#er(<n-price>). Neither the common multiplier nor any physical observation is changed. It suffices to certify a mean greater than $0.000781 n$ over the fair orientations of each tuple.

Write $C=(f-0.000781n)/4$. For a group of $l$ candidates, its saving is $l C$ minus an upper bound on the fair mean maximum refund in that group. We may sum savings on disjoint groups covering the four candidates by nonnegativity of the refunds. Within a group we may charge a nonnegative $W(o)$ once and pay $[R_s (o)-W(o)]_+$ at each member, as in Eq.~#er(<k-many>). A single choice of $W$ must serve every member, even when their bounds use different orders. A negative saving for one candidate is admissible if the total with the last credit in Eq.~#er(<n-correction>) is strictly positive.

For volume ratio $V=abs(cal(B))/D$ put $A=lambda V$. If $A<=1$, then $K^*<=A e^(1-A)$. Drop the affinities in Eq.~#er(<k-affinity>) and use Jensen on the squared amplitudes. The concave majorant of $exp(1-1/z)$ used here equals $z$ up to one and $exp(1-1/z)$ thereafter, with matching first derivatives. Its argument has mean $1/A$. Thus we may add the mean minimum of four credits,
$ L_s = cases(
 [lambda (V-1)-ln V-f]_+ & "if " lambda V<=1,
 0 & "otherwise".
) $ <n-small>
We may decrease these credits, for example by imposing a common cap. We take the minimum on the #emph[same] orientation.

== A function on each directed edge <n-movement>

At each candidate retain the field $xi_I$ from #link(<k-projections>)[Appendix K], with $I$ the set of high positions in its own coordinates. Each downward edge deletes a single high bit. For now mark an arbitrary collection of positions and leave $r$ others ordinary. Give a marked downward edge from $I$ to $J$ a nondecreasing function $V_(I,J)$. To the local refund cost at $I$ add $V_(I,J) (xi_J)$, and subtract that same amount at $J$. The total change over the cube is zero. Here $V_(I,J)$ denotes a function, distinct from the volume ratio in Eq.~#er(<n-small>).

For computation group positions into types of sizes $z_h$ by the candidates' signs and cut sizes. Use their high counts $v_h$ at this candidate. Each count vector occurs $P(v)=product_h binom(z_h,v_h)$ times. We choose equal functions on edges with the same counts and type. Incoming and outgoing multiplicities agree because
$ P(v)v_h=P(v-e_h)(z_h-v_h+1). $
The cancellation holds before any count grouping. In particular we do not assume that the projections themselves are equal at equal counts.

Hold the marked bits fixed. Traverse the ordinary positions in uniform random order. Let $t$ of them be high now, $a=max(1,t)$ and $B=binom(r,t)$. Multiply local costs at this step by $B$. The earlier conditional sum is bounded by a nondecreasing piecewise linear curve for each possible ordinary predecessor. The current high set has $t$ such predecessors, each equally likely, and the earlier order is uniform given the predecessor. Use $X=G xi_I$, with knots $0,dots,G$. Form one list of functions $F_l$ on that scale,
+ one copy of the earlier conditional curve per ordinary high,
+ one copy of $a B V_(I,J) (Y/G)$ per marked high, as a function of $Y$.

The list can contain repeated curves. If $t=0$ there is no earlier curve. For any $p>=0$ bound the continuation and the added terms by
$ frac(p(G-X)+sum_l max_(X<=Y<=G) (F_l (Y)-p(Y-X)),a) . $ <n-step>
Indeed all upward changes of the projection on these downward edges together cost at most $G-X$ by Eq.~#er(<k-drift>). A smaller neighbor argument may be raised to $X$ on each nondecreasing curve. The divisor $a$ averages the ordinary predecessor and cancels the extra factor on the marked terms. Use zero for an empty list.

Use one $p$ on a #emph[whole] unit interval. Its maximum terms need only the moving value $Y=X$ and the fixed later knots. They are convex in $X$ on this interval. Evaluate at both endpoints and interpolate, using the larger requirement at any shared knot. Use the suffix hull rule of #link(<k-23-price>)[Appendix K] at the right endpoint. Consume positive slopes in decreasing order, charging width times multiplicity. Use the slope of the segment that would reach the budget, or zero if none remains. At $G$ one can take the largest nonnegative last slope.

To Eq.~#er(<n-step>) add
$ B ([U_I (X)-W]_+-sum_(H arrow.r I) V_(H,I) (X/G)), $
where the sum is over incoming marked edges and $U_I$ is the #link(<k-23-scalar>)[continuous scalar refund bound] at the scale in Eq.~#er(<k-scale>). The scalar proof only uses $A$, so covers either shape. Take cumulative maxima after the addition, allowing negative scores. This only raises the interpolant and supplies the monotonicity for the next step. At the last ordinary rank use the largest knot value. Sum over marked patterns with their multiplicities and normalize by $2^n$. This bounds the required mean even if a different candidate marks a different set.

== Powers and repairs <n-powers>

Each field $xi$ is a probability mixture of indicators of subcubes, possibly empty. In the orthogonal decomposition of #link(<k-projections>)[Appendix K], a component can require a high bit or a low bit or neither, or forbid both. Intersecting $p$ independent draws shows that $xi^p$ is another such mixture for each positive integer $p$. These draws introduce no experiment.

For two classes of sizes $u,v$ and high counts $i,j$ choose real $theta_(i j)$ and nonnegative $beta_(i j)$. At each pattern subtract the following from the cost before the final maximization, writing $x=xi_I$,
$ theta_(i j)x^p + beta_(i j) sum_(J prec I) [xi_J^p-x^p]_+ . $ <n-charges>
The sum is over all downward edges. Pay once for the sum of the charges on the cube by taking the largest of zero and the following values. Use $a+b<=u$ and $c+d<=v$, counting mandatory highs and lows within each class.
$ sum_(i=a)^(u-b) sum_(j=c)^(v-d) binom(u-a-b,i-a)binom(v-c-d,j-c)
 (theta_(i j)+ b beta_(i+1,j)+d beta_(i,j+1)) . $ <n-cap>
Omit terms with zero multiplier. On an indicator, each passing pattern contributes its own signed price. Changing exactly one mandatory low into a high gives a failing pattern repaired by that deletion. There are $b$ and $d$ ways in the two classes. This proves the formula on indicators, and convexity of the positive part gives the upper bound on mixtures. If a class consists of singleton cuts, no component can require high there since the low register has dimension one. One may omit those restrictions from the maximum. A single class indexed by total rank is allowed.

The classes for Eq.~#er(<n-cap>) may differ from the ordinary and marked positions of the traversal. If the coefficient arrays distinguish cut sizes we use the actual total high counts on balanced and singleton cuts. If they distinguish a block of marked coordinates we retain those two counts. Use one cap per power per candidate. With just the signed term one may bound the remaining cost separately at each pattern or along a chain.

*Paying the full increment.* Let $k$ be the total high count, $x=X/G$ and $y=Y/G$. Use the coefficients at the current counts. In the list for Eq.~#er(<n-step>) deduct $a B sum_p beta_p y^p$ from each curve. At the current argument add
$ B sum_p (k beta_p-theta_p)x^p . $
This is the deduction in Eq.~#er(<n-charges>) restricted to $y>=x$. Raising a smaller argument to $x$ was valid #emph[before] this change, with no positive increment on that move. The modified curves can decrease. Maximize over the whole suffix of these curves, retaining both ends with one price. The convexity argument for Eq.~#er(<n-step>) still applies. This time take cumulative maxima only after the step and all local additions.

*Using a derivative instead.* For $l<=X<=l+1$ and $y>=x$ we may lower bound the powered increase by $p(l/G)^(p-1) (y-x)$, using 1 as the slope for $p=1$. For a sum of such deductions write $b$ for $a B/G$ times their total slope including the weights $beta_p$, rounded down. Use a price $q>=b$ in each inner maximum of Eq.~#er(<n-step>) and $(q-b)(G-X)$ in its numerator in place of $p(G-X)$. Only the excess coefficient over $b$ needs the offset budget. Raise the suffix price to $b$ if necessary and recompute all maximizing knots at that price. One can use this for the first power while treating the higher powers by their full increments.

To upper bound a positive coefficient times $x^p$ take its chord. For a negative coefficient use the midpoint tangent. In a deduction take the smaller of the incident lower ordinates at a shared knot. All rounding of a payment is upward, of an additional credit downward. The resulting functions bound the required terms throughout their intervals.

== Signed transfers on all directions <n-hinge>

A second option, used at 14, retains the full random order. On #emph[every] downward edge of type $h$ use $q_(v,h) (y)=a_(v,h) [y-tau/8]_+$, with a signed slope and $tau in {0,dots,7}$. At grid 96 sample the hinge in billionths, truncating each ordinate toward zero, and use the linear interpolant. The same incoming and outgoing values cancel as before. This option uses no power prices. Put $k=sum_h v_h$ and $B=binom(n,k)$. For $k>0$ take the earlier curve at this predecessor and #emph[add] $k B q_(v,h) (Y/G)$ to it. Take cumulative maxima of the sum before raising smaller arguments to $X$. This step matters for a negative slope. Apply Eq.~#er(<n-step>) with $a=k$, taking $v_h$ copies. Add
$ B ([U_I (X)-W]_+-sum_h (z_h-v_h)q_(v+e_h,h) (X/G)). $
The factor $k$ in the earlier step pays for the uniform choice among predecessors. Take cumulative maxima again, without a zero floor. At $k=0$ use zero continuation.

For an example take the five types with (code, size) equal to $(3,1),(4,1),(5,1),(6,10),(21,1)$ using the mixed code below. Keep the grid 96 and the same $W$. Replacing every slope by zero gives a certified margin rounded down to $-0.001923811$ nats. Using the signed transfers gives $+0.000005637$. The first number describes a failed estimate. The second rules out a leading tie for this geometry.

== Balanced cuts throughout <n-bal>

With four balanced candidates reverse coordinates to make the first origin zero. Write
$ h=b_2+2b_3+4b_4, $
where the bits mark disagreement with the first candidate. Use every filling of every distance array as in #link(<k-twentyfour>)[Appendix K]. In particular a fixed distance matrix can admit several values of the intersection of all three disagreement sets. Only permute the four labels and the positions or reverse a common orientation bit. All count tables have their first coordinate varying fastest. To change origin complement the high count in a class exactly when its bit says so.

At the first $f$ in @n-bal-table, use one full order at grid 1,024 with no $W$, four copies of that refund bound, and the credit in Eq.~#er(<n-small>). For balanced candidates $V=(4/5)^n (3/2)^k$ and the least credit is at the largest rank. To count its distribution exactly leave a largest class of size $r$ until last. If its first center has $t$ highs, each center adds either $t$ or $r-t$. Let $a,b$ be the largest accumulated counts in the two sets of centers. For an absent second set ignore its constraint. The largest final rank is at most $K$ just when $r+b-K<=t<=K-a$, with $0<=t<=r$. Sum binomial coefficients on this interval, then difference consecutive cumulative counts. Round each credit down to $10^(-8)$ using the odd logarithm series after range reduction to $[1,2]$. Through degree 43 its remaining error is at most $2 u^45/(45(1-u^2))$ for $u=(x-1)/(x+1)$.

#figure(
 table(columns: (auto,auto,auto,auto,auto,auto,auto,auto,auto), align: right, inset:(x:3.6pt,y:3pt),
 rule, table.header([$n$],[$lambda$],[$f$],[Total],[First],[Ranks],[Full fee],[Edges],[Pairs]),mid,
 [14],[.975],[.031],[6,341],[3,920],[1,744],[365],[304],[8],
 [15],[.960],[.023],[9,064],[5,789],[2,930],[205],[132],[8],
 [16],[.970],[.034],[12,743],[9,539],[2,848],[277],[71],[8],
 [17],[.970],[.025],[17,643],[12,569],[4,806],[187],[72],[9],
 [18],[.960],[.037],[24,093],[20,431],[3,599],[46],[9],[8],
 [19],[.960],[.027],[32,479],[25,511],[6,774],[145],[39],[10],
 [20],[.960],[.040],[43,270],[39,416],[3,801],[44],[1],[8],
 [21],[.960],[.032],[57,019],[47,951],[8,963],[79],[15],[11],rule),
 caption:[Balanced coordinate configurations by decisive comparison. Each row starts with the length, multiplier and first clipping threshold. Keep the same $lambda$ in every column and in the mixed calculation. Ranks includes all overrides.],
) <n-bal-table>

For a first saving no greater than $0.000005$, switch the tuple to $f=0.15$. Use the following four tests on the remaining configurations.

+ *Ranks.* Use Eq.~#er(<k-many>) with $W$ indexed by the four sorted ranks, after clamping each rank to seven consecutive values. The table has $binom(10,4)=210$ entries in lexicographic order. Do not clamp the rank used by the walk itself. The default grids in increasing length order are $96,72,72,72,42,42,42,32$. An override can change the table or grid.
+ *Full fee.* Use the entire count vector to select $W$. Take grid 160. For these and the rank tables, use all coordinates in the random order. At each origin require equality of the summed fees.
+ *Edges.* Order a largest class only, breaking ties by first index. Mark the others and use #link(<n-movement>)[the edge calculation], with the full increment if powered prices are supplied. Use grid 128 at 20 and 21, otherwise 156. At 14 through 17 use 256 for prices with powers or more than 16 coarse intervals. The one powered 46-interval row at 14, with sizes $(0,0,0,12,0,1,1,0)$, uses 1,024. When a bit flip permutes all four roles and preserves the fee, the same upper bound can be used on the exchanged roles. Both properties are checked. No equality of their physical laws is needed.
+ *Pairs.* The four centers come from reversing either, both or neither of two complementary blocks of sizes $r,d$. For ordinary and marked high counts $t,j$, $W$ depends on $min(t,r-t),min(j,d-j)$. Take four copies of the ordinary traversal with marked transfers, since changing either entire block preserves this $W$. Treat powers by Eq.~#er(<n-cap>), using the derivative rule at 16 through 21. At 14 and 15 use full increments for powers above one. The grid is 512 except at 14 where it is 1,024, and at $(n,d)=(16,1)$ where it is 2,048. We check all $0<=d<=floor(n/2)$ and only need the indicated subset in the table.

An example in the last group uses 18 ordinary positions and three marked positions. On verification grid 512 keep the same $W$ throughout. Holding the marked positions fixed with no transfers gives $0.011648977204$ nats as a lower bound, and ordering all positions together gives $0.014457034940$. Adding marked transfers to the first order gives $0.016621992329$, enough to clear $0.000781 dot 21=0.016401$. The difference is a restriction on the common field, with no change to either laboratory's measurements.

== When a candidate has singleton cuts <n-mixed>

Denote an entirely balanced candidate by $B$ and a candidate with $m$ singleton cuts by $M_m$. Below, a string of these symbols describes the four roles in one tuple, with no identification of their pre-report laws. Here and in the programs the number of high bits can be split into $t$ on the balanced and $j$ on the singleton positions. The scale is Eq.~#er(<k-scale>) with $k=t$. The full rank is $t+j$. At each origin reverse precisely the bits prescribed by its type, including those for which the other shape was used.

The single-candidate bounds in @n-singles give lower bounds on savings, in millionths of a nat per tuple, rounded down. Negative entries are permitted. They use respectively full orders at zero price, powers with the cap in Eq.~#er(<n-cap>), marked transfers with powers or the subset rule below. All are tests #emph[before] choosing an answer.

#figure(
 table(columns: (auto,auto,auto,auto,auto,auto,auto,auto), align: right, inset:(x:4pt,y:3pt),
 rule, table.header([$n$],[$f$],[$B$],[$M_1$],[$M_2$],[$M_3$],[$M_4$],[$M_(>=5)$]), mid,
 [14],[.048],[$-1730$],[585],[1749],[2960],[3365],[3158],
 [15],[.048],[$-1520$],[590],[1960],[2785],[3430],[3430],
 [16],[.055],[$-1770$],[760],[2250],[3150],[3150],[3150],
 [17],[.055],[$-1620$],[840],[2360],[3200],[3200],[3200],
 [18],[.055],[$-1510$],[650],[1920],[2740],[2740],[2740],
 [19],[.055],[$-1210$],[665],[2000],[2440],[2440],[2440],
 [20],[.070],[$-1706$],[1125],[2743],[3695],[4573],[3012],
 [21],[.061],[$-1016$],[976],[1590],[1304],[1487],[1953],rule),
 caption:[Savings for one candidate. The first price $f$ is common to all the estimates combined within a tuple. More precise comparisons on some groups are given in the text.],
) <n-singles>

These bounds cover every tuple with at most one $B$. With two $B$ they leave at most $B B M_1 M_1$ and $B B M_1 M_2$, the latter unnecessary at 20 and 21. With three $B$ we first compare the three together. A pair of balanced centers at distance $d$ has classes $(n-d,d)$. For three sorted distances $a,b,c$ on pairs 12, 13, 23 and $s=(a+b+c)/2$ use
$ (n-s,s-b,s-a,s-c). $ <n-three>
These are the four sizes in the order of disagreement bits for centers two and three of weights one and two. Require nonnegative sizes and integral $s$. Reversing bits to the first origin proves necessity and assigning these columns proves sufficiency.

For two $B$ with a third candidate $M_1$, use five sizes. At the singleton position let $a,b$ be the reversal bits of candidates two and three from the first. Among ordinary positions where the two $B$ agree and differ, let $u,v$ count reversals of the third from the first. Write $k=d-a$. The signature and sizes are
$ (d,a,b,u,v), quad (n-1-k-u,u,k-v,v,1). $ <n-five>
Exchange of the two balanced candidates replaces $(v,b)$ by $(k-v,b xor a)$, where $xor$ denotes addition modulo two. Take the smaller ordered pair, admitting either on a tie. All counts retain the complete original positions and signs by type.

== The two longer mixed comparisons

At $n=20,21$ we use the #link(<k-22-subset>)[subset deduction] of Appendix K. At a source with all $m$ singleton bits high and $t$ other highs, let $b$ be the sum of positive increases of the projection towards balanced predecessors. Couple to a target with $K$ balanced highs and $m-1$ singleton highs. Choose the subset of $t$ from the $K$ uniformly. Each contributing component fails at the target. If it has $u$ forbidden highs among the $K$, the chance of picking exactly one is
$ u binom(K-u,t-1)/binom(K,t)<=t/K $
for $2t>=K+1$, by comparing successive values of $u$. Thus, conditional on the target, $bb(E)min(b,c t/K)<=(t/K)min(1-xi_"target",c)$. Other required bits can only reduce the chance. Both source and target have the required uniform marginals, including uniform choice of the omitted singleton.

Use the following rates in millionths for successive values of $t$. At 21 use $(m,K,c)=(1,14,0.6)$ at $t=11,12$ with $(1630,1225)$ and $(2,13,0.8)$ at $t=9,dots,12$ with $(400,1100,1450,50)$. At 20 use $(1,14,0.6)$ at $t=10,dots,12$ with $(1450,2000,1000)$ on the last-candidate comparison. At a source multiply the rate by $2^n binom(n,t+m)/binom(n-m,t)$ in the unnormalized order. Deduct that amount times $min(b,c t/K)$. Take the larger of two upper bounds, charging the sum of positive increments on the corresponding predecessors in one and deducting the constant in the other. In the first increase the individual predecessor slopes in the inner maximum of Eq.~#er(<n-step>) by the deduction times $(t+m)/G$, rounded down. At the target add the indicated sum of rates times $t/K$, scaled by $2^n binom(n,K+m-1)/(binom(n-m,K)m)$ and multiplied by $min(1-xi_"target",c)$. The corner is a knot on the grids used.

*Two balanced candidates at 21.* At distance at most 18 use a common fee $0.015$ if both ranks are between 11 and 13 and at least one is 12, zero otherwise. The pair saving is at least $-0.001761143$. Add the two $M_1$ savings. At larger distance choose either $M_1$. On its 20 balanced positions the two $B$ differ in at least 18, so their distances to this $M_1$ sum to at most 22. Pair it with the $B$ at distance $d<=11$ on those positions. Write $b$ for their disagreement on its singleton. Charge only on singleton high, with $10<=t<=12$ other highs at $M_1$ and $11<=k<=13$ highs at $B$. If $d+b$ is even use $0.015$ only at $(t,k)=(11,12)$. Otherwise use $0.010$ in that region except $0.018$ at $(d,b,t)=(0,1,11)$. On grid 240 these 24 pair comparisons save at least $0.000073902$. The two remaining singles suffice.

*Two balanced candidates at 20.* At $d<=16$ the pair fees save at least $-0.002192089$. Otherwise enumerate Eq.~#er(<n-five>). Of 294 signatures, 286 have triple savings at least $-0.001073677$ on grid 160. If both mixed candidates have one of the other eight signatures, keep the same balanced order and try both representations of the second signature. The singleton positions may coincide, in which case the balanced signs there must agree. If distinct, give the other mixed role both possible signs at each exceptional site and debit each reversal from its required count. In either remaining group of size $l$ let the two required reversal counts be $p,q$. Include all intersection sizes from $max(0,p+q-l)$ through $min(p,q)$. This gives the four sizes $l-p-q+h,p-h,q-h,h$ for each intersection $h$. There are 104 arrangements. They pass with $f=0.14$, grid 80 and one explicit fee per vector of counts.

*Three balanced candidates.* At 21 check all 406 triangles in Eq.~#er(<n-three>) with their fees at grid 144. The worst saving exceeds $-0.001935$. For a fourth candidate with 2, 3 or 4 singleton cuts, signed powers with grids 480, 120 and 120 give savings at least $0.002057760$, $0.002786904$ and $0.003655791$. With five or more use @n-singles. At 20 there are 358 triangles, saving at least $-0.002556253$, covered by any $M_(>=2)$.

For $M_1$ a single price together with the triangle suffices except on 47 triangles at 21 and 18 at 20. Choose its singleton in a nonempty class of Eq.~#er(<n-three>), give it either sign, and choose all reversal counts in each remaining class. Split each class into its two counts and append the singleton. This gives 46,018 placements at 21 and 10,320 at 20. Using the triangle's fee at the fourth role too, on grid 50 with the indicated subset deduction, leaves 3,254 and 1,831 placements respectively. For these use $f=0.14$ for all four together, without deductions. At 21 and 20 respectively, 725 and 720 use explicit fees at grid 80. The other 2,529 and 1,111 use fees based on ranks and the singleton bit on grid 40. The positive savings in this paragraph include the rounding allowance on each nominal triangle saving. The verifier regenerates the placement sets and checks the keys of the exceptions.

== The shorter mixed comparisons <n-count>

For 14 through 19 the first comparison uses @n-singles, the pair of balanced candidates or one of the triples in Eqs.~#er(<n-three>) and~#er(<n-five>), with the remaining candidates charged individually. Use the grids and tables in `shorter` under `checks`. For a nominal triangle or pair saving $s$ in millionths, the tests require either that floor or at least $s-0.5$ in the same units. Use at most one such rounded entry in a sum. All accepted sums have room for this allowance.

The balanced triangle counts from 14 to 19 are 147, 174, 204, 237, 274 and 314. The worst savings in millionths, including any required rounding allowance, are bounded below by $-2844,-3408,-3075,-3103,-2731,-2421$. At 14 and 15 three improved triangles at each length enter these worst-case bounds. At 15 use the improvements for $M_(>=4)$. Thus the fourth candidate has at most two singleton cuts still to consider, except at 15 where three remain possible.

With two $B$, try adding both single bounds to the pair price. The comparison with an $M_1$ third role covers all required keys of Eq.~#er(<n-five>). At 18 it supplies a further bound for 70 keys with $d=17,18$ and $M_2$ last. At 19 the pair with the singles suffices as the preliminary estimate. At 16, 17 and 15 there are 1,176, 1,472 and 1,394 mixed triple prices respectively. At 14 use 1,074 keys with 173 further marked comparisons. These last replacements cut the number of $B B M_1 M_2$ configurations left for direct treatment from 134,365 to 25,092.

*Common volume credit.* If these savings are insufficient, use the minimum of the four credits of Eq.~#er(<n-small>) on the same word, capping each credit at $0.2$ and rounding down to units of $10^(-8)$. The minimum may be added even when we used separate candidate groups. For each of the sizes $z_i$ from Eq.~#er(<n-three>) or~#er(<n-five>), choose $0<=e_i<=z_i$ singleton positions at the fourth candidate with $sum_i e_i=m$. Split into sizes $z-e,e$. On these classes try every reversal count from center one, including on every singleton class. For $B B M_1 M_1$ use both possible triples where indicated. Exchange the two mixed labels by computing their signatures from the split counts. Keep the lesser signature where this symmetry is used, retaining ties or removing exact duplicate keys.

For clarity, let $L(x)$ be the least of the first three credits and $U(x)$ the fourth without reversals. For a reversal word $y$ compute
$ sum_x min(L(x),U(x xor y)). $ <n-walsh>
For each distinct positive value $h$ of $L$ with preceding value $h'$ or zero, convolve $bold(1)_(L>=h)$ with $[min(h,U)-h']_+$. The result summed over heights is Eq.~#er(<n-walsh>) by telescoping. In a class of size $l$, replace the Walsh transform by the matrix with entry at row $i$ and column $j$ equal to the coefficient of $X^j$ in $(1-X)^i (1+X)^(l-i)$. This follows by summing a character of weight $i$ over all words of weight $j$. Apply over each class, multiply results entrywise and invert by applying each matrix again and dividing by $2^l$. The divisions are exact by binary character orthogonality. Only the counts and the volume credits are grouped. The projection field at individual words is still arbitrary.

#figure(
 table(columns:(auto,auto,auto,auto,auto,auto),align:right,inset:(x:5pt,y:3pt),
 rule,table.header([$n$],[$B B B M_1$],[$B B B M_2$],[$B B B M_3$],[$B B M_1 M_1$],[$B B M_1 M_2$]),mid,
 [14],[23,751],[22,606],[0],[61,168],[25,092],
 [15],[18,352],[6,285],[2,194],[41,830],[25,297],
 [16],[19,707],[2,220],[0],[52,379],[2,032],
 [17],[15,184],[3,084],[0],[27,665],[0],
 [18],[8,074],[79],[0],[54,509],[164],
 [19],[10,273],[796],[0],[32,283],[0],rule),
 caption:[Mixed placements requiring the direct comparison with $f=0.16$. Counts are after the reductions at each length. Zero means the preceding bounds already suffice.],
) <n-direct>

*All four together.* Use the mixed column code
$ h=b_2+2b_3+4b_4+8s_3+16s_4 , $ <n-code>
with $s_i$ the indicator of a singleton cut. The first two candidates are balanced. Omit empty classes and order by code. At each cell use either a shared rank fee or a listed replacement. A typical key is the sorted list of the two or three balanced ranks followed by the sorted mixed ranks $32j+t$. Explicit fees can use all the high counts. At every change of origin keep the same $W$ on each original orientation.

The direct tests use the full order, an order holding selected classes fixed, or the preceding price modifications. With fixed classes include their high and low factors in the scale $A$, traverse just the free positions and sum with the binomial multiplicities of the fixed counts. Each candidate may use its own held classes. On the marked comparisons order a first largest class and retain all other directions in the cancellation. For instance, at 16 in a tuple with three balanced candidates, retaining the fee while dropping powers and edge transfers gives a margin $-0.001797679$. With just the transfers one gets $-0.002253491$ and with just powers $-0.001341620$. Keeping both gives $+0.000909462$. This is checked in `midmixed/controls.py`.

At 14, in column order of @n-direct omitting its zero column, the numbers using signed hinges are 1,653, 1,080, 3,542 and 532. A further 210, 25, 311 and 18 use marked comparisons. At 15 the $B B M_1 M_1$ placements comprise 36,262 shared rank prices, 4,787 explicit prices and 781 marked comparisons with powers. Using the same power coefficients on a different placement is permissible. The subcube cap is paid again and every new function is checked at that placement. No savings are carried over from the example used to find the coefficients.

== Reproducing the coverage <n-replay>

Run `python3 -BS checks/four_answers.py`. The program checks the compressed inputs before expanding them in a fresh directory. To repeat a length append its number. The `--controls` option checks small, adverse and damaged inputs separately. Both the complementary pairs and the remaining balanced cases are needed, as are the mixed cases at the same $lambda$.

The program `shorter/axes.py` and the tables beginning `axes` check @n-bal-table, with `shared/evidence.py` for the complementary pairs. For mixed cases use `mixed` at 20 and 21, `shortmixed` at 18 and 19, `midmixed` at 16 and 17, and `mixed15` and `mixed14` at their indicated lengths. The programs rebuild the sets of keys from the cut descriptions. An exception changes the comparison applied to a key, never its membership in the covering. Every case remaining after a preliminary estimate must pass. The smallest permitted savings for the four-way calculation in @n-direct are at least four millionths of a nat. The two longer mixed calculations require more than 17 millionths at 21 and more than 20 millionths at 20.

All finite choices, including grids, fees and edge samples, are in the authenticated inputs and programs. The grids bound #emph[continuous] functions. A coarse edge table specifies a candidate function. Interpolate at the verification knots with the indicated integer rounding and use the resulting function identically at both occurrences of the edge. An upper bound on a refund or a continuation must cover each entire interval. We use integer arithmetic with signed 128-bit intermediates where needed in the compiled programs and unbounded integers for power and scalar bounds. We check positive savings after outward rounding. This finishes Eq.~#er(<new-gap>) on the indicated lengths. #endproof

#pagebreak(weak:true)
= Keeping two candidates together at thirteen flags <app-o>

The comparison at thirteen uses a joint bound on two refunds at the same word. For example, suppose two candidates agree on the larger side of the occupied pair at twelve positions and disagree at one. The projections at that last position can differ, as can the laws on the twelve common positions. If we bound each candidate's refund separately we may pay twice for a chance to use the very same word. We can keep the larger refund instead, even in a calculation following the projections along a random order.

Throughout this appendix $n=13$, $lambda=0.960$ and the target for the fair mean in Eq.~#er(<n-price>) is $0.010153$ nats. We first describe the inequalities, then give the finite covering. Each candidate uses one law $Q$ throughout. The last four sections cover every tuple involving a singleton cut.

== The joint payment <o-pairs>

Divide the candidates into two pairs. Use $P_i=max(R_a,R_b)$ in pair $i$ with members $a,b$. For any nonnegative fees $w_1,w_2$ on the common word,
$ max(P_1,P_2)<=max(w_1,w_2)+[P_1-w_1]_++[P_2-w_2]_+ . $ <o-max>
Pay the first term by direct counting. In most applications $w_1=w_2$. Keeping two fees can also be useful. Replacing their maximum by their mean could underpay even if the first term alone covers both refunds.

Suppose that the two members of a pair have the same high bits on $r$ ordinary positions. Hold the other $d=13-r$ bits fixed. They may agree on some of these marked bits and disagree on others. In the first member's coordinates write $t$ for the ordinary high count, $j$ for its marked high count and $x$ for its projection. The second member has the same $t$, possibly a different marked count, and its own projection $y$ on the #emph[same] word. Keep the roles in a fixed order.

For each member use Eq.~#er(<n-charges>) with possibly different coefficients $e$ for ordinary predecessors and $m$ for marked predecessors. In Eq.~#er(<n-cap>) these multiply $b$ and $d$ respectively in the two repair terms, using the indices shown there. In particular a correction with a single power uses the current coefficient $t e+j m-theta$ for this member. The two counts for the other member are taken in its own coordinates.

For a fixed ordered pair we may also subtract
$ alpha_(t j) x^p y^q , quad p,q in {1,2,dots}, $ <o-product>
paying one copy of Eq.~#er(<n-cap>) for $alpha$ with both increments zero. Indeed the second field has a decomposition into subcube indicators in the first member's coordinates too. A reversal of fixed axes takes a subcube to a subcube. Intersect $p$ independent indicator draws for the first field and $q$ for the second. The mean of the intersection indicator at the common word is $x^p y^q$. The coefficient can have either sign. No independence of the two physical answers is required. If a second product is listed in the reverse order, price that one separately.

== Following a pair through an order <o-traverse>

A uniform random order of the ordinary coordinates gives both members the same ordinary predecessor. Use $B=binom(r,t)$. Inductively bound the accumulated conditional cost by a sum of two one-variable curves, initially zero. Compute each member's continuation with Eq.~#er(<n-step>), including its incoming marked debits and its power terms as in #link(<n-powers>)[Appendix N]. In particular the denominator is $max(1,t)$ for each member and the powers use their full increments. Omit the local refund for now. Linearity of conditional expectation permits adding the two bounds even when the maximizing predecessors differ.

Add $B[max(U_a (G x),U_b (G y))-w_i]_+$ once. Subtract $B$ times each product of Eq.~#er(<o-product>). For a positive coefficient use the product of two nonnegative #emph[lower] power estimates. For a negative coefficient use the product of two upper ones. On an interval $[i/G,(i+1)/G]$ a nonnegative lower interpolant for $x^p$, $p>1$, uses the tangent at
$ frac(min(2i+1,floor(frac(2 i p,p-1))),2G). $
The floor is taken before division by $2G$. The resulting tangent is nonnegative at the left endpoint. Round down at the endpoints in units of $10^(-11)$ and keep the lesser ordinate at shared knots. Use chords rounded up for upper estimates and the corresponding directed divisions for $p=1$.

The sum on each grid rectangle is bounded above by bilinear interpolation of the resulting corner bounds. This follows from the one-variable continuation bounds, separate convexity of the maximum and bilinearity of each product of interpolants. Round the costs up. For these pair traversals work in units of $10^(-10)$, using the upward scalar bounds of #link(<k-23-scalar>)[Appendix K]. The programs for unequal pairs first round those bounds up to $10^(-8)$ and multiply the integers by 100.

Write $P_(i j)$ for the resulting table on knots $0,dots,G$. At $t=r$ take its maximum. Otherwise choose a trial vector $z$ and a nonempty set $J$ of second knots. Form
$ L_i=max_(j in J) (P_(i j)-z_j), quad H_j=max_(0<=i<=G) (P_(i j)-L_i). $ <o-split>
For #emph[every] pair of knots $P_(i j)<=L_i+H_j$, even for $j$ outside $J$. Take cumulative maxima of $L$ and $H$ separately, retaining negative values. Their linear interpolants give the required sum of two nondecreasing curves for the next step. This construction uses $J$ only to propose $L$. The inequality is enforced on the entire square. Sum the terminal costs over the marked words. Add the caps and the cost of the first term in Eq.~#er(<o-max>), and normalize by $2^13$.

In the supplied schedules use the stored grid knots rounded to the nearest verification knots, ties upward, for $J$. The trial $z$ uses the second continuation including local corrections, plus $B$ times a supplied seed curve, with cumulative maxima. The seed has no validity condition to meet. A poor seed only weakens the bound. Sampled prices and seeds in billionths are interpolated onto the verification knots with downward rounding. The two appearances of a transferred edge price always use the same rounded function.

== Two directions in a single order <o-signed>

A second extension keeps the full order on thirteen bits. Use a signed function $q_(v,h)^-$ on each downward move of type $h$ and $q_(v,h)^+$ on each upward one, with $v$ the count vector. As in Appendix N, add each at its destination's projection and subtract the identical value at the destination. The incoming debit at the current argument is
$ sum_h ((z_h-v_h) q_(v+e_h,h)^- (x)+v_h q_(v-e_h,h)^+ (x)). $
Omit terms with zero multiplier. For $k=sum_h v_h$, $B=binom(13,k)$ and $a=max(1,k)$ the list in Eq.~#er(<n-step>) now contains
+ $v_h$ copies of the earlier score at $v-e_h$ plus $a B q_(v,h)^- (y)$,
+ $z_h-v_h$ copies of $a B q_(v,h)^+ (y)$.

Only downward moves carry an earlier score. Keep the divisor $a$. Take cumulative maxima #emph[after] adding the signed prices to these curves. This gives nondecreasing bounds before applying the power deductions. A smaller neighbor argument can then be raised to the current argument at no cost in powered increments.

For one power at rank $k$ allow repair prices $b_k^-$ on downward moves and $b_k^+$ on upward moves, both nonnegative. With $l$ mandatory lows and $h$ mandatory highs, the cap is the largest of zero and the following sums over $l+h<=13$,
$ sum_(u=0)^(13-l-h) binom(13-l-h,u)
 (theta_(u+h)+l b_(u+h+1)^-+h b_(u+h-1)^+) . $ <o-cap>
A pass at rank $u+h$ has $l$ downward repairs from the next rank and $h$ upward repairs from the preceding one. This proves the bound as for Eq.~#er(<n-cap>). The local correction is $B(k b_k^-+(13-k)b_k^+-theta_k)x^p$. Subtract $a B b_k^± y^p$ from the appropriate neighboring curve #emph[after] taking the cumulative maximum. Use the suffix estimate on the resulting functions. They can decrease. We also use this argument with only downward moves and Eq.~#er(<n-cap>) separating the two cut sizes.

For signed curves on an equally spaced coarse grid of $K$ intervals, at verification knot $X$ write $X K=u G+v$ with $0<=v<G$. Use the integer ordinate $q_u+"trunc"((q_(u+1)-q_u)v/G)$, truncating toward zero, and the exact last ordinate at $G$. Use linear interpolation between these new ordinates. In particular when $q$ is a single signed hinge the verification uses this rounded function. Cancellation holds for the function actually used.

== The balanced configurations <o-balanced>

The eight column counts in #link(<n-bal>)[Appendix N] have 4,356 orbits after relabeling. There are 3,582 distance orbits. The difference is necessary. For example, replacing one each of four different minority columns by one each of three different two-pair splits and a constant column preserves all six distances. Recovering all label images gives $binom(20,7)=77520$ weak compositions. Each filling represents its multinomial number of words and the total after fixing the first center is $8^13$.

#figure(
 table(columns:(auto,auto,auto),align:(left,right,right),inset:(x:6pt,y:3pt),
 rule,table.header([Calculation],[New orbits],[Excess in $10^(-9)$ nats]),mid,
 [Low-rank credit],[2,384],[17,153],
 [Shared rank table],[1,390],[5,409],
 [Individual fees],[277],[5,142],
 [Marked edges],[251],[15,175],
 [Two complementary blocks],[7],[2,657],
 [Three splits],[12],[31,403],
 [Signed edge functions],[25],[6,520],
 [Pairs with unequal geometry],[10],[27,516],mid,
 [Total],[4,356],[2,657],rule),
 caption:[Balanced cuts at thirteen flags. The last column gives a lower bound on the least excess over $0.010153$ in each group, rounded down. An overlap is counted only once.],
) <o-orbits>

The first four rows use the corresponding comparisons in Appendix N. Use $f=.022$ at grid 1,024 in the first row. At $f=.15$ use grids 80 and 160 for the next two rows. In the fourth row use grid 156 on 213 records and 204 on 38. The order of the column counts is the code order $0,dots,7$. The column types fix the candidate-coordinate reversals, with the first count varying fastest in the price arrays.

*Two complementary blocks.* Use words obtained by reversing either, both or neither of the blocks, with $d=0,dots,6$ and $r=13-d$. Use $f=.15$. Pair the two candidates agreeing on the ordinary high set. Within a pair the other marked count is $h=d-j$. Use a fee depending on $min(t,r-t),min(j,h)$. The two pairs then use the same fee. Their common terminal multiplicity at $j<=h$ is $2 binom(d,j)(1+bold(1)_(j!=h))$. Use grids 384, 400, 252, 432, 200, 320, 200 in increasing $d$.

The paired tables here and for three splits encode two directions of Eq.~#er(<o-product>) compactly. Order the marked counts as $j<=h$. For $p=q$ require equality of the coefficients at $j,h$ and pay the product cap once per pair. For $p<q$ subtract both $alpha_(t j)x^p y^q$ and $alpha_(t h)x^q y^p$. Pay the cap once for each ordered product in each pair. This is verified by holding label identities fixed first, pricing the exponent $p$ in its own label's coordinates, then reordering the two values for the calculation. At a tie choose one order and keep it throughout the ordinary traversal.

*Three splits.* The nonzero types are 3, 5 and 6 of sizes $r,a,b$ in decreasing order. The four sets of high counts on a word are
$ (t,u,v), (r-t,a-u,v), (r-t,u,b-v), (t,a-u,b-v). $
Pair the first with the last and the middle two together. In Eq.~#er(<o-max>) the two fees can use different counts, $W(t,J(u+v))$ and $W(r-t,J(u+b-v))$, where $J(j)=min(j,a+b-j)$. Use the larger fee once with the product of the three binomial multiplicities. In particular $t$ is no longer reduced to the smaller ordinary count.

On $(8,4,1)$ and $(6,6,1)$ keep both marked counts in the fee and edge functions. Use the least of the four displayed triples in lexicographic order for the fee lookup. Order $(u,v)$ and $(a-u,b-v)$ by sum and then lexicographically. The terminal multiplicity for this representative is $2 binom(a,u) binom(b,v)$ times two unless the vectors coincide. Keep the products indexed by ordinary and total marked counts as before. All these comparisons use $f=.15$. Of the fourteen partitions into three positive sizes, $(5,4,4)$ and $(5,5,3)$ are already covered. The new calculation includes every partition except the former, so its thirteen tests give twelve new cases.

*Remaining 35.* Use $f=.16$. On 25 orbits apply #link(<o-signed>)[the signed comparison] with grids through 2,048. The smallest additional saving is $53416515/(8192 dot 10^9)$ at $(0,1,0,8,0,4,0,0)$. On the last ten use the joint traversal of #link(<o-traverse>)[the two-variable calculation], grid 136. Take the largest class of type 3, 5 or 6 and pair the labels of each sign there, in increasing order, zero sign first. Keep a common fee for the full count vector and do not reorder the partners by marked count. Each product is listed in the coordinates of its first member and uses just one cap. For example the types $(1,3,5,6)$ with respective counts $(1,10,1,1)$ give the lower bound $208496984361/20480000000000$ nats.

== Two ways to compare different prices <o-local>

For the remaining configurations at least one candidate has a singleton cut. Keep the notation $B,M_m$ of #link(<n-mixed>)[Appendix N]. Number the four candidates $0,1,2,3$ for interpreting the data. At a position use bits of weights 1, 2 and 4 for disagreement with candidate zero, and weights 32, 64, 8 and 16 respectively for the four singleton indicators. To change origin, reverse the bit at each position where the new origin disagrees with the old one. A relabeling carries each shape indicator with its candidate.

We use two elementary comparisons. The first is an extension of Eq.~#er(<o-max>). If separate estimates use fees $w_i>=0$ for the candidates, we can recover
$ bb(E)(sum_i w_i-max_i w_i) $ <o-overlap>
from their total payment. Indeed a single maximum of the fees suffices on the common word. One can also keep the credit in Eq.~#er(<n-correction>). A candidate that already pays a fee on a given set can make that fee available on the same set at the other candidates.

In the second comparison assign a threshold $h_i$ to each candidate's own counts of balanced and singleton highs. Then
$ min_i d_i >= min_i h_i - sum_i [h_i-d_i]_+ . $ <o-height>
Apply $d_i>=h_i-[h_i-d_i]_+$ at a minimizing label. For $0<=h_i<=.18$ the last term uses the refund at $f=.18$ with fee $.18-h_i$ subtracted before clipping at zero. We must also lower bound the common minimum of the thresholds, on the actual orientation. The programs compute its mean by direct counting or Eq.~#er(<n-walsh>). The multiplier has not changed.

*First stage.* Take $f=.045$ and use one quarter of $f-.010153$ for each candidate, as in Eq.~#er(<n-correction>). Here are lower bounds on the individual savings, in billionths of a nat.

#figure(
 table(columns:(auto,auto,auto,auto,auto,auto,auto,auto),align:right,inset:(x:3.2pt,y:3pt),
 rule, table.header([$m$],[0],[1],[2],[3],[4],[5],[6]),mid,
 [Saving],[$-1763686$],[124006],[1197487],[2370878],[2386254],[2711785],[3293155],mid,
 [$m$],[7],[8],[9],[10],[11],[12],[13],mid,
 [Saving],[3319579],[3596824],[3897508],[3403715],[4137672],[3814772],[4712393],rule),
 caption:[Savings at thirteen flags. The index $m=0$ denotes a balanced candidate.],
) <o-singles>

Use the full order on grid 1,024 at $B$ and grid 48 from $m=10$. At $m=4,dots,9$ use signed powers on grid 512. At $m=1,2,3$ order the $13-m$ balanced positions and use edge functions on the singleton positions, with powers and grids 1,024, 1,024 and 384 respectively. The powers in these calculations use Eq.~#er(<n-cap>) with no mandatory highs on the singleton class. In particular every tuple of four mixed candidates passes by addition.

== One balanced candidate <o-one>

By @o-singles only $B M_1 M_1 M_m$ with $m=1,2$ need further work. For instance $-1763686+124006+2 dot 1197487>0$. The first two mixed candidates have either a common singleton site or two distinct sites. In the latter case take those sites in order. List both disagreement bits at each special site. On the remaining positions use the four counts given by those bits. Exchange the two mixed labels to remove repeats. This leaves 3,955 triples. Try all ways to add $m$ singleton positions to the fourth candidate and every reversal count in the split groups as in Appendix N.

At $B$ a fee of $.012$ exactly on rank eight gives the same guaranteed individual saving as in @o-singles, with the fee included. To give another candidate this fee for free, let $d,b$ be its numbers of disagreements with $B$ on balanced and singleton positions. If its high counts are $t$ on balanced positions and $u,v$ on agreeing and disagreeing singleton positions, count $y$ of the balanced highs on the $d$ disagreements. The rank at $B$ is $t+d-2y+u+b-v$. A uniform order on the balanced positions has predecessor groups of sizes $t-y,y$. At grid 224 use these two groups, with the original vertical functions on the singleton positions. Keep the same individual powers. Weight the terminal results by $binom(m-b,u) binom(b,v)$, using the singleton count of the candidate in place of $m$.

There is a second option at a mixed candidate. With all its singleton choices high, place a price on an interval of ordinary ranks. For $M_1$ use $.005,.008,.010,.013,.016$ on rank seven, or $.005$ on ranks seven and eight. For $M_2$ use $.005$ or $.010$ on 5 through 8, 6 and 7, 6 through 8, or 6 through 9. Include zero as an option. Pay for the overlaps by Eq.~#er(<o-overlap>) with the actual joint counts. For three priced mixed candidates off the rank-eight set at $B$, first recover the lesser of the first two prices on their intersection. Then recover the lesser of the last price and the larger of those two on each word. On the rank-eight set the combinations used at this stage have prices at most $.012$, so recover them there in full. The preliminary test using just the first two mixed prices allows the larger entries and pays the actual maximum on each word.

#figure(
 table(columns:(auto,auto,auto,auto,auto,auto),align:right,inset:(x:4pt,y:3pt),
 rule, table.header([$m$],[Placements],[After volume],[Two priced],[All priced, input],[Direct]),mid,
 [1],[8,525,200],[373,866],[373,866],[122,564],[61,975],
 [2],[28,977,668],[41,064],[13,444],[13,444],[853],rule),
 caption:[One balanced reply. Counts before the final exchanges can include duplicates.],
) <o-one-table>

The volume comparison retains the minimum in Eq.~#er(<n-small>). At $m=2$ the preliminary rank test uses just rank seven at the two $M_1$ candidates. At $m=1$ omit that test and reduce the complete four-role keys by all six permutations of the mixed labels before using all three prices. At $m=2$ retain the remaining equivalent spellings. Requiring a canonical #emph[triple] to be canonical as a full tuple could discard a needed case. A preliminary comparison needs a net saving of at least $10000$ billionths. Direct tests at $f=.16$ cover every remaining key.

At $m=2$ there are 477 individual fees on grid 96 and 376 comparisons ordering a largest class with marked transfers on the rest. At $m=1$ use powers with a full order at grids 48, 96 and 192, then an alternative fee at 192. Use each role's ordinary and singleton high counts $t,j$ to form the digit $t+32j$. Sort the last three digits and keep $B$ first. The fee is indexed by this base-128 integer with the first digit most significant. Use units of $.00005$ and a default of $.060$. The 1,509 marked replacements include three using a separate assignment of the powers. For these use the coefficients anew, with their full subcube costs. For every other key require one of the rank comparisons to succeed.

== Two balanced candidates <o-two>

Write the other two as $M_b,M_m$ with $1<=b<=m$. There are 91 choices of $(b,m)$. By @o-singles only eight require another test. If $b=1,m=10$, for instance, the sum is already positive by 349 billionths. For the first three candidates let $d$ be the balanced distance and $a$ the number of disagreements between the balanced candidates on the $b$ exceptional sites of the third. Write $k=d-a$. In type order $0,2,1,3,8,10,9,11$, use all nonnegative counts of the form
$ (13-b-k-u,u,k-v,v,b-a-i,i,a-j,j). $
These distinguish agreement of the two balanced candidates and reversal at the third, separately on the ordinary and singleton sites. Exchanging the two balanced labels replaces $(v,j)$ by $(k-v,a-j)$. Keep the lesser, including equality. This gives 959 and 1,904 triple types at $b=1,2$.

Use 14 pair fees on the two balanced candidates and 959 triple fees at $b=1$, all with grid 160. Add the individual savings for the other roles. For the volume credit, split each class to place the $m$ fourth-candidate singleton sites and choose all reversal counts including on the new singleton classes. The number of placements before exchanges is the coefficient of $x^m$ in the product of $sum_(i=0)^z (z-i+1)(i+1)x^i$ over the class sizes $z$. At $b=m$ we may choose the earlier of the two mixed signatures as third, keeping ties, and try the comparison on either triple. Compute the credit in Eq.~#er(<n-small>) by the grouped transform, capped at .2 and rounded down to $10^(-8)$, using zero for $V>=1$.

#figure(
 table(columns:(auto,auto,auto,auto),align:right,inset:(x:7pt,y:3pt),
 rule,table.header([$(b,m)$],[Placements tested],[After first comparison],[After Eq.~#er(<o-height>)]),mid,
 [(1, 1)],[1,267,200],[87,792],[26,521],
 [(1, 2)],[3,329,114],[165,091],[14,022],
 [(1, 3)],[2,207,362],[58,741],[375],
 [(1, 4)],[3,283,694],[69,928],[221],
 [(1, 5)],[1,724,366],[53,407],[45],
 [(1, 6)],[67,840],[5,711],[0],
 [(1, 7)],[60,416],[5,232],[0],
 [(2, 2)],[13,558,872],[35,898],[186],mid,
 [Total],[25,498,864],[481,800],[41,370],rule),
 caption:[Adding a fourth candidate to two balanced candidates and a mixed one. The two middle columns count representations before all ties are removed.],
) <o-two-table>

Use Eq.~#er(<o-height>) on grid 512. For each term order all its balanced positions with transfers on the singleton axes. The threshold arrays, powers and edge prices are in billionths. For the common minimum round thresholds down to millionths before using Eq.~#er(<n-walsh>). Require a strictly positive saving over $.010153$ after the residuals. The last column of @o-two-table uses complete sorted lists of nonempty types and counts as keys. All these placements are tested with $f=.16$.

There are 31,357 shared rank prices on grid 72, then 3,474 individual fees, 6,473 signed hinge calculations, 64 marked comparisons and two joint pair calculations. The common rank prices again use digits $t+32j$, now sorted within each group of equal singleton counts and priced in units of $10^(-8)$ with default $.060$. At each role the full-order calculations use powers at the role's own ranks. For the signed correction of #link(<o-signed>)[this appendix] enter a coefficient for each positive group count at ranks at least four. A coefficient $a$ with unit $u$ gives sample values $a u[j-tau]_+/8$ at $j=0,dots,8$, in billionths. Keep the incoming terms even at rank three. The marked comparison orders a first largest class with all others fixed, using those edges and the listed powers. This class may itself contain singleton cuts.

For the two joint cases, type 6 is ordinary, so pair labels 0 and 1, then 2 and 3. Type 29 marks both mixed candidates. If its high bit at label zero is $s$ their singleton high bits are $s,1-s$. The following are rounded down in nats per tuple, using Eq.~#er(<o-split>) with the two roles of each pair in fixed order.

#figure(
 table(columns:(auto,auto,auto,auto),align:(left,left,right,right),inset:(x:5pt,y:3pt),
 rule,table.header([Types (size)],[Marked high counts in label order],[$G$],[Lower price]),mid,
 [6 (12), 29 (1)],[$s,1-s,s,1-s$],[384],[.010180502624],
 [1 (1), 3 (1), 6 (10), 29 (1)],[$a+b+s,3-a-b-s,$ #linebreak() $a+1-b+s,a+b+1-s$],[136],[.010193740894],rule),
 caption:[Two candidates with singleton cuts. Here $a,b$ are the high bits at label zero on types 1 and 3.],
) <o-extra>

On the first case the same prices at grid 224 gave only .010129454700 rounded down. All terms at the finer grid are computed again.

== Three balanced candidates <o-three>

Try $f=.040,.045,.055$ on the 123 triangles of Eq.~#er(<n-three>), with a price for the fourth candidate where available. Use grid 184 on the triangles. When $f$ differs from $.045$, the individual savings in millionths at $m=1,2,3$ are $(-12,781,1927)$ at $.040$ and $(166,1666,3174)$ at $.055$, with grids 640, 384 and 384. Include every split of the four groups by the last candidate's singleton sites and every reversal count. A nominal triangle saving $L$ in millionths is verified to at least $L-.5$ in those units. Round the added volume credit and the single savings down to millionths. The preliminary sum with $L$ must reach 10.

Reduce the remaining keys under permutations of the three balanced candidates. For $m=1,dots,13$ the counts are
$ (19355,22278,10950,13222,9450,5610,5311,4630,526,2889,114,198,0). $
This gives 94,533 keys. At $m=2,dots,8$ apply Eq.~#er(<o-height>) with grid 256 on the individual costs and binomial multiplicities for the common minimum. Require a saving of at least .000007. There remain 58,212 keys, again tested at $f=.16$.

Use rank fees on 47,637 keys, individual fees on 6,870, signed hinges on 3,131 and further prices on 574. Rank fees use the three sorted balanced ranks, then $j,t$ at the last candidate, as five base-16 digits. Take grids 48 through five singleton sites and 38 above, units of $10^(-8)$ and the same default $.060$. The individual and signed tests use grid 96, fee units of $.0001$ and, where indicated, signed hinges $.001 a[y-5/8]_+$ sampled in billionths and truncated toward zero. For instance the code $-1$ gives $-10416$ billionths at $61/96$. As before, every directed price uses the identical interpolant at its two incidences.

Of the 574, use marked transfers and powers on 572. After exchanging balanced labels, the last two have twelve positions of type 6 and one position of type 21 or 20. On type 21 use the joint pair comparison at grid 136 and obtain a lower bound .010238610172. On type 20 keep the marked choice fixed through the ordinary order. With powers and marked edge prices the margins at 1,024, 2,048 and 4,096 intervals are respectively $-3716,1892,3777$ billionths, rounded down. Only a positive comparison is used.

== How to check this length <o-replay>

Run `python3 -BS checks/four_answers.py 13`. The program checks the bytes of the tables before expanding them or using their coefficients. All tests are in `checks/shorter`. The program `shorter.py` handles the first four rows of @o-orbits. For the remaining 54 cases `coverage13.py` applies `shortblocks`, `three_blocks`, `hinge13` and `paired_orders.py`. It joins by all eight counts and checks the stated overlap. The compressed files contain the input prices. No optimizer is needed.

For mixed placements `mixed13cover` checks the individual prices for all mixed counts and the one-balanced case. The folders `two_balanced13` and `three_balanced13` check their own full sets of keys. Each check reconstructs the sets remaining after the earlier inequalities and requires the replacements to cover the outstanding keys. The repeated uses of an earlier power array recompute its charges at the new placement. Every comparison includes all fair orientations. No choice of rank, cut, projection or answer label is granted in the physical experiment by this calculation.

Thus at thirteen flags the fair mean of the minimum exceeds $0.010153$ at every tuple. Equation~#er(<n-price>) proves Eq.~#er(<new-gap>) at this length. #endproof

#pagebreak(weak:true)
= Predictable answers on part of the word space <app-p>

Here is a short sufficient test for a larger first alphabet. Suppose we can predict Bob's answer from two letters #emph[on four specified pairs of values]. We do not need to predict it on the other 21. More precisely take $7<=n<=12$, fix any two positions and choose four different ordered pairs of names at those positions. On each of the four sets of words prescribe one answer. The four answers need not be distinct. If the mean probability of error under the #emph[uniform] distribution on this union is at most $.056$, then $Delta>.000781 n$. This applies to any finite number of answers. The original input can give these words any probabilities, including zero.

== The likelihood at all occurrences

Call each set $C$ a cylinder. Write $k=n-2$, $N=5^n$, $U(x)=1/N$ and use $mu_s (r),Q_(s r)$ from Eq.~#er(<prelaw>). For fixed $s,r$, write $m_(s r) (x)=D Q_(s r) (X_o=x)$ in the box of $x$, where $X_o$ uses the indicated sides. Drop null replies. For every $s$ we have
$ sum_r mu_s (r)m_(s r) (x)=N P_X (x)=u(x). $ <p-common>
Indeed a pair word incident to $x$ gives it in precisely one orientation. Let $P$ be the actual law of $(X,S,R)$ and $L(x,s,r)=U(x)b_s (x) mu_s (r)$. These laws satisfy $P=m L$. Retain only the first divergence in the box cost of Eq.~#er(<j-cost>). The linear terms cancel by completeness, giving
$ Delta>=D_"KL" (P ∥ L)>=bb(E)_P T-ln bb(E)_L e^T $ <p-div>
for any finite test $T$. The second inequality follows by tilting $L$ and using nonnegative divergence.

At the prescribed answer $s_C$ fix a reply. Partition each $C$ into boxes according to the $k$ remaining side choices. For #emph[every] one of these boxes the sum of $m_(s_C r)$ equals $D$ times the same probability of the two fixed letters under their prescribed orientation. Only the free positions were summed out. In particular every opposite pair of boxes has equal total, even at a reply of zero actual probability.

Let $B$ be the size of one free box and $B'$ that of its reversal. For $1<=h<=e$ write $A=ln h$ and use
$ g_r (x)=min(A,max(-A,1/2 ln(B'/B))), quad epsilon(x)=1-b_(s_C) (x). $
On each $C$ use $T=A epsilon(x)+bold(1)_(s=s_C)g_r (x)$, and use zero elsewhere. Then $bb(E)_P T>=0$. Indeed the sum of $m g_r$ cancels on each opposite pair before multiplying by the first likelihood. Omitting a fraction $epsilon(x)$ of that likelihood costs at most $A epsilon(x)u(x)/N$ after averaging the replies. This is exactly the mean contribution of the first term at that word by Eq.~#er(<p-common>). No new label is read.

== A bounded test for errors

Put $w=sum_r mu_(s_C) (r) e^(g_r (x))$. At each word of $C$ the contribution to the exponential mean, in units of $1/N$, obeys
$ h^epsilon ((1-epsilon)w+epsilon)<=w+(h-1/h)epsilon . $
In the difference between the left side and $w$, the coefficient of $w$ is nonpositive since $ln h<=1$. Substitute $w=1/h$ and use the chord between zero and one for the resulting convex function of $epsilon$.

For each reply, the sum of $e^(g_r)$ on a complementary pair of free boxes equals $min_(1/h<=z<=h) (B z+B'/z)$. This minimum is concave as a function of the two volumes. Replacing side sizes $(4,1)$ on any free axis by $(3,2)$ mixes the original volume vector and its reversal on that bit in proportions $2/3,1/3$. The reversal permutes the complementary pairs, so their total minimum can only increase. Thus the uniform mean of $w$ in a cylinder is at most
$ a_k (h)=5^(-k) sum_(j=0)^k binom(k,j) 2^j 3^(k-j)
 min(h,max(1/h,(2/3)^(k/2-j))) . $
Equation~#er(<p-div>) gives, at mean error $epsilon_0$ over the union,
$ Delta>=-ln(21/25+4/25(a_k (h)+(h-1/h)epsilon_0)). $ <p-robust>

For zero error, the test on each cylinder can instead be $1/2 ln(B'/B)$ at the prescribed answer, without clipping. There is no omitted mass to compensate. The orientation sum of the exponentials, divided by $5^k$, is then at most $(24/25)^(k/2)$, by the product of the two side sizes at each position.

#figure(
 table(columns:(auto,auto,auto,auto,auto,auto,auto),align:right,inset:(x:4pt,y:3pt),
 rule,table.header([Flags],[7],[8],[9],[10],[11],[12]),mid,
 [Exact],[15644],[18614],[21532],[24399],[27217],[29985],
 [Error at most .056],[5566],[7296],[8491],[9948],[10970],[12233],rule),
 caption:[Lower bounds in millionths of a nat. The second row uses Eq.~#er(<p-robust>) with $h=7/5$. The threshold to beat in each column is $781 n$.],
) <p-table>

For a sharp example with holes take seven positions. On $x_1,x_2 in {0,1}$ prescribe $2x_1+x_2$. Increase the answer by one modulo four precisely when the other letters $y_0,dots,y_4$ satisfy $sum_i y_i=sum_i i y_i=0$ modulo five. Outside these four cylinders give twice the parity of the number of 3s on odd positions plus the corresponding parity on even positions. Any two distinct columns of the equations are independent modulo five. Thus every two-dimensional free face in a designated cylinder has exactly one changed word. At the resulting $.04$ error, Eq.~#er(<p-robust>) gives $Delta>.007333$.

The check `checks/partial_words.py` evaluates @p-table and all 78,125 input words of this example. It encloses square roots by integer comparison in units of $10^(-15)$, and bounds $-ln(1-x)$ by the positive series through degree 17 with tail at most $x^18/(18(1-x))$. #endproof

#pagebreak(weak:true)
= Large boxes with uneven survivor probabilities <app-q>

*A separate estimate for four answers.* Before using Appendices R–V we can quantify what a leading tie would demand of the survivor distribution. At any length $7<=n<=12$, a protocol in Section~#sec(<model>) with at most four first answers reaching the leading target must have more than 1.5 percent of its actual probability on the exceptional cells defined below. This test concerns the state at a reply, and allows even the winning answer to change on every survivor word.

== Two distributions on the same cells

Put $D=(5/2)^n$. At each announced preparation keep the notation of Appendix K. A cell specifies an answer $s$, a reply $r$ of positive hypothetical weight $mu_s (r)$, and a survivor-side pattern $i$. Under the law $Q=pi_(s,r)$ in Eq.~#er(<prelaw>), keep exactly the supported names in each of the two sides at every site. Each side has a nonempty support. The resulting product $C$ of survivor supports has size $m$ and lies inside the full box $cal(B)_i$. The survivor law $q=Q_X$ may still have zeros inside $C$.

Define the squared overlap with uniform on $C$ and the exceptional event by
$ rho=frac(1,m) (sum_(x in C) sqrt(q(x)))^2 , quad
  cal(E) = { m>D " and " rho<.95 } . $ <q-exception>
The law q uses the chosen sides #emph[before] the likelihood $b_s$. Let $epsilon$ be the probability of $cal(E)$ under the #emph[actual] experiment. Weight each cell by $2^(-n) mu_s (r) t_i$ with $t_i=sum_x q(x)b_s (x)$ and include the preparation probabilities. For example, a three-name law $(.90,.05,.05)$ has $rho<.95$ by itself. Likelihoods $(1/18,1,1)$ give a uniform posterior, with mean likelihood $.15$. Using this posterior for the overlap could change the test.

In @q-values we give bounds $Delta>=L-P epsilon$. In each row even the displayed allowance leaves $Delta>.000781 n$. The estimate here uses this condition. Appendices R–V remove it.

#figure(
 table(columns:(auto,auto,auto,auto,auto,auto),align:right,inset:(x:5pt,y:3pt),
   rule,table.header([$n$],[Peak $f$],[Shift $beta$],[$L$ at least],[$P$ at most],[Allowance]),mid,
   [7],[.0665],[.0215],[.006537161],[.068620419],[.015],
   [8],[.021],[0],[.008654187],[.021000000],[.114],
   [9],[.064],[.05],[.008357547],[.064198783],[.020],
   [10],[.023],[0],[.009187812],[.023000000],[.059],
   [11],[.051],[.04],[.011470267],[.051122346],[.056],
   [12],[.0276],[0],[.010551890],[.027600000],[.042],rule),
 caption:[Large-box comparison in nats per bank. At nine the listed parameters are for the word estimate. Both bounds incorporate the second estimate.],
) <q-values>

== A uniform price in a cell

Abbreviate $b=b_s$ and $t=t_i$. In the deficit take the contribution
$ G=frac(1,D) sum_(x in cal(B)_i) b(x) + t(ln D-1-H_(P_i)(X thin bar.v thin E)), $ <q-cost>
with the second term zero at $t=0$. Averaging $G$ with $2^(-n) mu_s (r)$ and summing over answers gives $Delta$ by the two normalizations in Appendix K. For each $lambda>0$, the log-sum inequality there gives
$ G >= frac(1-lambda,D) sum_(x in C) b(x)+frac(1,D) sum_(x in cal(B)_i without C) b(x)
       + t (ln lambda-ln K_i^*) . $ <q-price>
Here $K_i^*$ is from Eq.~#er(<k-affinity>) at that multiplier. Unsupported names contribute their full first term. The t term is omitted at zero and $K_i^*>0$ for $t>0$. No inequality depends on knowing the other candidates at the same pair word when choosing the multiplier.

*Even lengths.* Put $lambda=1$. Seek a price $0<=d_m<=f$ with $K_i^*<=exp(-d_m)$ outside $cal(E)$. The payment is at least $t d_m$. On an exceptional cell we can still use $K_i^*<=1$, so the largest loss in that payment is $t f$.

*Odd lengths.* For a price $d_m<=f$ put $lambda=1+beta-d_m$ and require $K_i^*<=lambda exp(-beta)$ outside $cal(E)$. In Eq.~#er(<q-price>) we have $t beta$ and a price $d_m-beta$ on $C$. Use $f-beta$ outside $C$. The shift cancels on summing, since both the unweighted word term and the physical t term have total one. A negative $d_m$ can be needed. On exceptional cells the price reduction is at most
$ t (beta-ln(1+beta-f)) <= t (beta+frac(f-beta,1+beta-f)) . $ <q-penalty>
The first bound follows again from $K_i^*<=1$. The coefficient on the right is positive for the choices here.

== Certifying a price

The check `large_boxes.py` uses integer prices in millionths, starting with a valid lower choice $-ceil(10^6 beta^2)$ and an excluded upper index $10^6 f + 1$. Bisect using the floor of the midpoint, raising the lower index to a successful trial or reducing the upper one to an unsuccessful trial, until adjacent. Recheck the lower value directly. Monotonicity or optimality of this search is unnecessary.

Write $V=m/D$ and $A=lambda V$. Use $K_i^*<=1$ whenever this suffices. At $V<=1$ use $K_i^*<=A exp(1-A)$ if $A<=1$. Indeed $F(sqrt(z))$ from Eq.~#er(<k-affinity>) has a concave majorant equal to z through one and to $exp(1-1/z)$ above one. Drop the affinities and take the mean over the m names with squared argument of mean $1/A$. The even test then needs $-ln V+V-1>=d_m$ and the odd test $-ln V+lambda V-1>=beta$. Use the lower odd series for $-ln V$ through degree 23 at $(1-V)/(1+V)$.

At $V>1$ and $rho>=.95$, drop the affinities before applying the shifted square from Appendix K. For $b_0=.810,.811,dots,.999$, take $s=b_0 (1-b_0^2)$, $u>=F(b_0)/b_0^6$ and $e_0>=F(s+.01)$ with $s+.01<b_0$ and $e_0<=.0001u$. Since $F(y)<=u(y-s)^2+e_0$, one has
$ K_i^*<= u (1-2s sqrt(.95 A)+A s^2)+A e_0 . $ <q-square>
Here the sum of square roots in Eq.~#er(<q-exception>) is for the survivor #emph[marginal]. All zeros in the product count in the constant term. Try any of these squares. Use upper bounds on $exp(-v)$ for $v>=0$ by reciprocals of the positive series through degree 31. Round u and $e_0$ up and the square root down at scale $10^15$. Where a lower bound on $exp(-z)$ is needed, use $1-z+z^2/2-z^3/6$ for $z>=0$.

== Counting both cut shapes and missing names

Draw the four hypothetical replies on a common pair word as in Appendix K. This gives each reply its own marginal $mu_s$ and keeps the actual likelihood at the same survivor across the four choices. Complete any unused labels. We count the nominal prices first, leaving the above penalties to the end.

At even lengths expand t in the payments to average over the fair orientations at each tuple. Bound the convex combination by the smallest price. Each candidate gives a score $f-d_m$. The resulting lower bound is f less the mean maximum score. Bound the maximum by the sum. A signature is a multiset of the two support sizes per site, each an unordered pair of positive integers summing to at most five. There are six types, hence $binom(n+5,5)$ signatures. Multiply the two-way choices of size, counting equal sides twice. The largest score sums in millionths over $2^n$ orientations are $790132,3535920,17457264$ at $n=8,10,12$. Subtract four copies after division by $10^6 dot 2^n$.

At odd lengths sum the word payments after cancellation of $beta$. In a given tuple use a #emph[uniform word] among all $5^n$. The box price of each candidate at this word is determined by its cuts and supports. The same $b_s (x)$ gives a convex combination of these prices at every occurrence. Again use $f$ less the mean maximum score. A supported product of size m gives m copies of $f-d_m$, with zero score outside the supports. The word calculation uses the same distribution of tuples as the orientation calculation though the word is not sampled by orienting its particular pair word.

Sort signatures by decreasing score sum, breaking ties lexicographically downward on their sorted types. Keep the first $11,6,6$ at $n=7,9,11$ respectively. Assign every other signature the next score sum as an upper bound and use no intersection savings involving it. Count every multiset of four such categories including repetitions. Try all orders. At each addition subtract the largest guaranteed sum of pointwise lesser scores against one earlier member. Indeed the previous maximum is at least that member's score.

To find the guaranteed saving for two retained signatures, enumerate every matching of their axes up to common permutation. At one axis give each supported name its own side size, with zero for an unsupported name. Permute the second list in every way and retain the distinct multisets of positive pairs. For repeated joint types take multisets of these choices. Multiply the two sizes separately over positions, keeping multiplicities, and sum the lesser scores. Use the minimum over all arrangements. This gives respectively 26,626, 25,175 and 24,210 placements across all retained pairs. The numbers of four-category multisets are 1,365, 210 and 210.

== Two corrections for full signatures

A full signature uses sizes two and three at every position. At seven each word with four high choices lies in a box of size $3^4 dot 2^3=648$ and has score $f-d_648$. The $binom(7,4)=35$ such boxes contain 22,680 words in all. For three full signatures let P be the sum of the three pair intersections of these 22,680-word sets and T their triple intersection. Then $P-T>=15648$ and $4P-3T>=63464$. To check this, at one site choose three triples of names. There are fifteen possible multisets of membership bits. Count all 116,280 multisets of seven such sites. Multiply the polynomials whose five terms per site are the three membership indicators as exponents, counting repeated terms. Read the coefficients at rank four on two or on all three axes. Each coefficient fits in 17 bits since $5^7<2^17$.

The first inequality saves at least $15648(f-d_648)$ on three full signatures by inclusion-exclusion. Add a fourth with its pair discount as above. With four full signatures average over which triple goes first. In adding the fourth, save at least the mean of its three pair intersections times the score. Each pair occurs twice inside triples and twice incident to the omitted member. Thus the saving is at least the average of $(4P/3-T)(f-d_648)$ over triples, hence at least $63464(f-d_648)/3$. Any further scores on other ranks can still be counted at their full sums.

At nine the word calculation gives nominal lower bounds $.007736465$ on four full signatures and $.009090$ on the rest. Use also the even method with $f=.062$, $lambda=1$ and the corresponding prices at nine. It gives a nonnegative nominal bound on every tuple. On a full signature every rank except five pays .062. There are $binom(9,5)=126$ rank-five orientations per candidate. Centers differing at an even number i of positions have at least $binom(i,i/2)binom(9-i,5-i/2)>=60$ common such words. Order the centers by parity. At least two additions have an earlier center of the same parity. Thus at least $512-4 dot 126+120=128$ orientations pay .062, giving at least .0155 on the full quartet.

Use weight $23/25$ on the word estimate and $2/25$ on this orientation estimate at nine, for every tuple. Combine the two nominal bounds #emph[before] taking the worse of the two categories, and allow the larger penalty. No protocol chooses a different sampling law or observes the analysis tuple. These calculations give @q-values and the claimed strict deficit. #endproof

#pagebreak(weak:true)
= What a missing letter tells us about the loss <app-r>

Suppose an answer is very unlikely on one letter of a line. The same letter can still occur as a loss on the opposite side of the cut. We can test how well the other survivors predict that event. This lets us choose a different letter on every line, even for the same answer and direction.

We prove the following bounds for Theorem 6 in the experiment of Section~#sec(<model>). Put $N=5^n$, $D=(5/2)^n$ and $Delta=ln D-Y$. For any finite first alphabet,
$ n=6 quad ==> quad Delta>=frac(1-e^(-0.0062),1+frac(1.05 dot 0.0634,6 dot 0.067))>0.005302707 . $ <r-six>
For at most four first answers, padding with zero labels,
$ n=7 quad ==> quad 1.39 Delta>1.39 dot 0.005467+0.000006 . $ <r-seven>
We allow joint preparations and stochastic kernels throughout. In particular both cut shapes can occur in a single reply.

== Testing the loss on one side <r-loss>

Draw a hypothetical reply with law $mu_s$ and use $Q$ of Eq.~#er(<prelaw>) for every orientation. In each box put $b=b_s (x)$, $m_x^0=D Q_X (x)$, $t^0=bb(E)_Q b$ and $P=frac(b Q,t^0)$ when $t^0>0$. Use the costs and zero conventions of Eqs.~#er(<j-cost>) and #er(<j-exact>). Thus $⟨dot⟩$ sums over answers, averaging replies with $mu_s$ and words uniformly. Write
$ Delta=Psi+Lambda+I_*, quad
 Psi=⟨b psi(m_x^0)⟩, quad Lambda=⟨m_x^0 ell(b,t^0)⟩ , $
where $I_*$ is the actual mean of $I_P (X;E)$, with box probabilities $mu_s (r)t^0/2^n$. At each positive box and direction $k$,
$ bb(E)_(P_X) D_"KL" (P_(E_k thin bar.v thin X) ∥ Q_(E_k))
 &= I_P (X;E_k)+D_"KL" (P_(E_k) ∥ Q_(E_k)) \
 &<= I_P (X;E)+D_"KL" (P ∥ Q) . $ <r-test>
The last divergence times $D t^0$ equals the box sum of $m_x^0 ell(b,t^0)$. Thus the test costs at most $Lambda+I_*$ in actual mean, also after averaging over directions.

Fix the other survivor letters to form a line $cal(L)$ in direction $k$. At answer $s$ take a least likely letter $j$, breaking ties by a fixed order. Put $a=Q(j in A_k)$. On the half opposite $j$, the loss $E_k$ equals $j$ with probability $a$ under the #emph[whole box] law $Q$, before conditioning on the other survivors. Apply data processing in Eq.~#er(<r-test>) at each word separately, testing this event on that half. Use nonnegativity on the other half.

As in #link(<m-line>)[Appendix M], let $h_k^0$ be the common sum of $m_x^0$ on either half. Choose one scale $z>0$ per line. For $b_+=sum_(x in cal(L)) b>0$ set
$ m_x=m_x^0/z, quad h=h_k^0/z, quad beta_x=b/b_+, quad t=t^0/b_+ . $
The last parameter is constant on each half. Use crossing edge masses $m_(x y)$, given by $D/z$ times the $Q$ probabilities of that pair and the fixed other survivor letters in their specified orientation. They have vertex sums $m_x$. Write $O$ for the half opposite $j$ and define
$ M=sum_(x in cal(L)) m_x beta_x, quad M_-=sum_(x in O) m_x beta_x, quad d_-=sum_(x in O) m_(j x) beta_x, $
$ B=M_- D_"Bern" (d_-/M_- ∥ a) . $ <r-bernoulli>
Use Bernoulli relative entropy, infinite at a positive event with null reference. Set $B=0$ when $M_-=0$. Only the likelihood at the #emph[opposite] endpoint counts in $d_-$. The actual weights on $O$ are proportional to $m_x beta_x$ and the total weight losing $j$ in those units is $d_-$. Convexity therefore groups the tests into Eq.~#er(<r-bernoulli>). No event null under $Q$ can have positive actual weight.

Write a bar for the average over answers with weights $b_+/5$, including the inner reply average under $mu_s$. Zero columns have zero weight. Let $bb(E)_cal(L)$ average uniformly over directions and their lines. Restoring the word weights in Eq.~#er(<r-test>) gives
$ bb(E)_cal(L) z overline(B)<=Lambda+I_* . $ <r-loss-price>

== Paying for the line comparison <r-line>

Set $sigma=rho/H$, $V=H/4$ and add to the word cost in direction $k$ the signed quantity
$ tau_k=((h_k^0-m_x^0)/H-1)[rho b-V t^0]_+, quad
 L_x=[frac(1,n)sum_k tau_k]_+ . $ <r-transfer>
Use the following constants. The scale ranges from $z_0$ to $z_1$ and $h$ from zero to $h_1>=D/z_0$. The coefficient $gamma$ prices the loss test. We use $alpha$ below for the prior marginal.
#align(center)[
#table(columns:9, align:center, inset:(x:5pt,y:3pt),
 rule, table.header([$n$],[$rho$],[$H$],[$gamma$],[$alpha$],[$w_1$],[$z_0$],[$z_1$],[$h_1$]), mid,
 [6],[.828],[40.7],[.144],[.067],[.0634],[.913],[1.05],[268],
 [7],[.844],[$200/3$],[.13],[.0672],[.055],[$e^(q-2.5 sigma)$],[1.11],[660],rule)
]
At six take $q=-0.04$ and $F_s=0.0062$. At seven #link(<r-columns>)[the four columns] determine a common $q in \{0,-0.012,-0.035\}$ and a target $F_s$ for each answer. Thus $z_0>=0.935$ at seven. Put
$ g=sum_(x in cal(L)) (c(m_x,beta_x,t)+((h-m_x)/H-1/z)[rho beta_x-V t]_+) . $
For each sorted column we certify prices $p_*,w$ independent of the reply with
$ 0<=w<=w_1, quad z_0<=e^(q+2.5p_*)<=z_1, $
$ g+gamma B+q(M-1)+p_* (h-2.5)+w(0.379-a)>=F_s . $ <r-local>
We #link(<r-verify>)[verify this] for every cut, all edge masses with the stated total, all $t>=0$ on either half, every allowed scale and $0<=a<=1$. At $t=0$ a term with $m_x beta_x>0$ costs infinity.

Take $C=overline(q+2.5p_*)$ and $z=e^C$. Let $u$ be the mean of $N Pr(X=x)$ on the line before the report. By Eq.~#er(<j-mass>) the reply mean of $h$ at each answer is $2.5u/z$, and $overline(M)=u/z$ by completeness. Use Eq.~#er(<j-rescale>) on $c+tau_k$, dropping only nonnegative scaled costs at zero columns where $tau_k=0$. Adding $z overline(gamma B+w(0.379-a))$ to the original line mean of $c+tau_k$ gives at least
$ 1-z+u ln z+z overline(F_s)+(z-u)C>=1-e^(-overline(F_s)) . $ <r-scale>
Indeed $ln z=C$ cancels $u$ even on a null line, and we may minimize the remaining expression over positive $z$.

For the prior survivor marginal at $k$ let $D_k$ denote its divergence from uniform. The reply mean of $a$ is $Pr_p (j in A_k)$, twice the prior survivor probability at $j$. Testing with $-2alpha$ on $j$ gives
$ D_k>=-alpha Pr_p (j in A_k)-ln((4+e^(-2alpha))/5)
 >= alpha (0.379-Pr_p (j in A_k)) . $
This holds for every $j$ at once. The incidence payment is therefore at most $z_1 w_1 D_k/alpha$ per line, using $D_k>=0$ if it is negative. Subadditivity and Jensen give
$ sum_k D_k<=D_"KL" (P_X^0 ∥ "uniform")=frac(1,N)sum_x psi(N P_X^0 (x))<=Psi, $
where $P_X^0$ is the prior law. The last step averages first over replies by Eq.~#er(<j-mass>) and then uses $sum_s b_s (x)=1$. Combining this with Eq.~#er(<r-loss-price>) uses separate parts of the deficit. We get
$ bb(E)_cal(L) (1-e^(-overline(F_s)))<=
 (1+max(gamma,frac(z_1 w_1,n alpha)))Delta+⟨L_x⟩ . $ <r-mean>

At six the lines through $x$ in a box meet only there, so $sum_k (h_k^0-m_x^0)<=D-m_x^0<6H$. The bracket in Eq.~#er(<r-transfer>) is common to all six directions, giving $L_x=0$. The second coefficient in the maximum is larger. This proves Eq.~#er(<r-six>). In fact $D<n H$ and $D/z_0<268$ throughout $1<=n<=6$, so the same calculation applies with $n$ in place of six in the denominator, giving $Delta>0.00515$ at five.


== When a transfer is positive at seven <r-clipping>

Here $sigma=0.01266$ and the maximum in Eq.~#er(<r-mean>) is $0.13$. Within a box let $delta_x$ denote the probability under $Q_X$ of distance exactly one from $x$. The disjoint lines give
$ L_x=[frac(sigma D delta_x,7)-rho]_+ [b-(V/rho)t^0]_+ . $
The first factor is at most $eta=0.26$ and is positive only when $delta_x>3/4$. In particular, if any $L_x$ is positive, more than three quarters of the box probability lies on at most $7 dot 3=21$ words.

Set $f=0.0375$ and $lambda=1$ in #link(<app-d>)[Appendix D]. In every box use the refund $cal(R)_i$ of Eq.~#er(<d-refund>) for $b^"c"=min(b,1/2)$, using its own loss marginal. We prove #link(<r-refund>)[below] that at each reply
$ frac(1,128)sum_i cal(R)_i<=0.282561 f . $ <r-refund-mean>
With $d_s (x)=[b_s (x)-1/2]_+$ as in Eq.~#er(<j-excess>), the original cost satisfies
$ D G_i (b)>=D f t^0-frac(D,2) cal(R)_i
 -(e^f-1)sum_x d_s (x)+frac(1,eta)sum_x L_x . $ <r-box>
All sums here are within the box. If $L_x=0$ throughout, apply Eq.~#er(<j-clipped>) followed by Eq.~#er(<d-bound>) at the capped mean $bb(E)_Q b^"c"<=1/2$. Use $psi(m)-f m>=1-e^f$ on the excess.

If some $L_x>0$, we prove the stronger $D G_i (b)>=D f t^0+sum_x L_x/eta$ directly. This holds at $t^0=0$ since each word costs $b$. Otherwise abbreviate $m=m_x^0$ and $t=t^0$. From
$ c(m,b,t)-f m b=b+m t+m b [ln(frac(m b,t))-2-f] $
subtract $[b-(V/rho)t]_+$. Where this is positive, minimizing in $m b$ leaves at least $m t$ since $V/rho>e^(1+f)$. Elsewhere minimization in $b$ leaves at least $m t-t exp(1+f-1/m)$ with zero deduction at zero mass. On the set of at most 21 words use $e^(1+f)$ per exponential. Off it use $exp(1-1/m)<=m$. The sum of the coefficients deducted from $D t$ is at most $21 e^(1+f)+D e^f/4<D$. This proves the stronger bound. We can therefore use the clipped refunds on #emph[all] orientations in Eq.~#er(<r-box>), including those where the deduction was unnecessary.

Write $T_cal(L)=frac(1,5)sum_s sum_(x in cal(L)) d_s (x)$ for the sum over the four answers and the five words, so $T=bb(E)_cal(L) T_cal(L)$. Both lie in $[0,1/2]$. Each answer costs at most $0.282561 f/2$ in refunds. Summing Eq.~#er(<r-box>) yields
$ Delta>=0.016307-0.038212 T+⟨L_x⟩/eta . $ <r-clip>
The four columns will give
$ overline(F_s)>=0.003400+0.009936 T_cal(L) . $ <r-aggregate>
Substitute in Eq.~#er(<r-mean>) and add $eta$ times Eq.~#er(<r-clip>). We obtain
$ 1.39 Delta>=bb(E)_cal(L) [1-e^(-0.003400-0.009936 T_cal(L))
 +0.26(0.016307-0.038212 T_cal(L))] . $
The function of $T_cal(L)$ is concave. Both endpoints exceed $1.39 dot 0.005467+0.000006$, as required in Eq.~#er(<r-seven>).

== Choosing prices for four columns <r-columns>

Order the five heights in each column decreasingly. Let $u_i$ be uniform on the first $i$ letters, so $beta=sum_(i=1)^5 i(beta_i-beta_(i+1))u_i$ with $beta_6=0$. Split the edge between $u_2$ and $u_4$ at $v=(u_2+2u_4)/3=frac(1,6)(2,2,1,1,0)$. On each of the two resulting simplices interpolate $F_s$ affinely. The table gives $q$ and the six values of $F_s$ in millionths.
#align(center)[
#table(columns:8, align:right, inset:(x:5pt,y:3pt),
 rule, table.header([Row],[$q$],[$u_1$],[$u_2$],[$u_3$],[$u_4$],[$u_5$],[$v$]), mid,
 [0],[0],[18700],[5860],[10500],[3500],[9000],[5870],
 [1],[$-12000$],[18500],[5480],[10500],[4600],[9000],[5460],
 [2],[$-12000$],[24100],[5280],[10500],[4600],[9000],[5460],
 [3],[$-35000$],[8900],[4400],[6900],[6080],[6700],[4400],
 [4],[$-35000$],[17750],[10800],[10800],[10800],[10800],[10800],rule)
]
A column wins a letter when its likelihood exceeds half. List the positive win counts in decreasing order. Use row 0 except in the following cases.

+ For $(4)$ or $(3,1)$ use row 1.
+ For $(4,1)$ consider the column with one win. If $beta_1<=2 beta_2$ there, use row 2 for that column and row 1 elsewhere. Otherwise use row 4 for it and row 3 elsewhere.

To prove Eq.~#er(<r-aggregate>), fix the orders, simplices, counts $r_s$ and rows. Multiplying by $b_+$ makes each interpolated target linear on its cone. Keep $5 T_cal(L)$ linear by summing $b-1/2$ on exactly the first $r_s$ entries of each column. Now drop the win and ratio conditions, only for this combined test. In the nonnegative ray coordinates the five row sums of one define a bounded polytope. At a vertex the positive rays are independent, since a dependence permits perturbation in both signs. This excludes using the same ray twice, even in different columns.

The rays up to scale are the 31 nonzero vectors in $\{0,2\}^5$ and 30 permutations of $(2,2,1,1,0)$. The program `revcolumns.cpp` solves the five equations on all 6,508,883 subsets of one to five rays by fraction-free elimination, checking the 138,428 positive independent solutions by substitution. Assign the rays to at most four labels in order of first appearance. In each label the nonempty level sets must be nested, and ordinary rays of sizes two and four cannot occur together. These conditions retain every required assignment. Test the 77,391 assignments with every vector of four nonnegative win counts totaling at most five, using both alternatives at $(4,1)$. Ties give the same prefix sums. All 10,679,958 tests pass, with minimum slack at least $0.0000056$ in Eq.~#er(<r-aggregate>).


== Verifying the comparison on the full line <r-verify>

We give the details for Eq.~#er(<r-local>). Include $q M$ in the half costs of Eq.~#er(<m-half>), initially with $a_i=A=1-q<=1.04$ and no shifts. Put
$ W(h)=1-rho/z_0+sigma h, quad U=2.92>exp(A+sigma) . $
A half of likelihood mass $b_0=sum beta_x$ costs at least $b_0 W(h)$ if any letter is marked, meaning $rho beta_x>V t$, or if $h<=0.5$ or $h>=10$. Here and below use the direct zero conventions at $t=0$.

*Checking the scalar bound.* Expand as in #link(<app-m>)[Appendix M]. If $z h>=H$, the coefficient of $t$ on $d$ letters is
$ h-d V(h/H-1/z)>=d V/z_1>d U . $
For $z h<H$ expand only on the $l>=1$ marks. As in Eq.~#er(<m-mark>) with zero allowance, a mark needs at most $U$, any other letter at most $exp(A-(1-W(h))/m_x)$ with zero deduction at zero mass. The coefficient available is at least
$ h+frac(l,4)(H/z_1-h) . $
At seven this is at least $V/z_1>4U$. At six it exceeds $4U$ for $l>=2$ or $h>=3$. Otherwise $l=1$ and $h<3$. The required total is at most $U+3 e^(A-1)/(1-W(3))<V/z_1$ by $y e^(-y)<=1/e$.

With no marks and $z h<H$ use the same ordinary exponential on every letter. For $h<=0.5$ the ratio to $m_x$ increases up to $0.5$ and is at most one there by
$ 1-W(0.5)>0.5, quad 2 exp(1-q-2(1-W(0.5)))<=1 . $
At seven this uses $1-W(0.5)=rho e^(-q+2.5 sigma)-sigma/2$ with the #emph[same] $q$ as in the exponent. At $h>=10$ use the tangent at $h/4$ from Appendix M. The ratio $4 exp(A-4(1-W(h))/h)/h$ decreases from at most one since $4 rho/z_0<10$. The two scalar halves thus require only the affine tail tests at $0,0.5,10,h_1$ with $a=1$ and $B>=0$.

For $0.5<=h<=10$ use the ordinary singleton bound $beta_x [1+h(ln h-A)]$ even on a mark. The surplus test of Appendix M is $h ln(1+V/(z_1 h))>=rho/z_0$ and suffices at $0.5$. If a nonsingleton has a mark, test its scalar bound against the ordinary bound on the other half, and test both scalar bounds together. In these cases again drop $B$ and take $a=1$.

*Two ordinary halves.* We may still drop $B$ and take $a=1$, or choose a pair $(kappa,c_*)$ with
$ 1000(kappa,c_*) in cases(lr(\{(400,135),(210,110),(100,72),(50,42)\}) & quad n=6,
 lr(\{(400,124),(210,104),(100,69),(50,41)\}) & quad n=7) . $
Testing Eq.~#er(<r-bernoulli>) at $-kappa/gamma$ on the event bounds $gamma B$ below by $-kappa d_- - gamma M_- ln(1-a(1-e^(-kappa/gamma)))$. Thus
$ gamma B >= c_* a M_- - kappa d_- >= c_* a M_- - kappa m_j max_(x in O) beta_x , $ <r-tilt>
since $c_*<=gamma (1-e^(-kappa/gamma))$ and $-ln(1-y)>=y$. The last bound uses the edge sum at $j$. On $O$ change $a_i$ to $A-c_* a$. On the side of $j$ keep $A$ and add the shift $chi_j m_j$ with $chi_j=-kappa max_(x in O) beta_x$, affine in the sorted coordinates. For fixed masses and heights the substituted comparison is affine in $a$. Both endpoints $0,1$ must pass with the #emph[same] tilt. This applies even if a particular edge law could occur at only one value of $a$.

Use Eqs.~#er(<m-root>) and #er(<m-support>) on each unmarked nonsingleton with these coefficients, retaining masses on zero heights. The initial upper root bound 4 is valid since $chi_j>=-0.5$ and $4 e^(1.04-3.5)<0.5$. Use 16 bisections. For the support test use the tangent range $[0.5,1.48]$ and the constant alternative above $1.7$, capping the lower ratio at 26 there. Interpolate the rounded shifts from below. As in Appendix M, one method per half must cover all five vertices and both endpoints in $h$, including the case where the root is at its lower limit. A singleton uses its tangent with the new coefficient and any shift. The interpolation is affine in each variable separately. We can therefore add the two half estimates and the other prices at those ten corners.

*Coverage.* At six start with the whole ordered simplex. At seven use both simplices of #link(<r-columns>)[the fee table] for rows 0 and 3. For rows 1, 2 and 4 cut each simplex by $beta_1=2 beta_2$. Split the four edges from $u_1$ at the plane successively, retaining $u_1$ for the next split. The four children without $u_1$ have $beta_1<=2 beta_2$. Use the larger of the row 1 and row 2 targets at each vertex there, valid throughout by convexity of their maximum. On the last child test row 1 and separately row 4.

The calls to `add_price` in `revsix.cpp` and `revseven.cpp` give the trial prices $p_*,w$ in units of $10^(-8)$. Every accepted pair must pass the scale and tail tests, all 15 cuts with $j$ on the first side, and all 19 initial intervals of width $0.5$ from $0.5$ to 10. A split of an interval or of a longest simplex edge requires both closed children. The check in `line.h` uses the directed exponential and logarithm bounds of #link(<m-cover>)[Appendix M] with signed overflow trapping. The simplex denominators are $60 dot 2^45$ and $120 dot 2^45$, respectively. At six the traversal accepts 13,502 leaves. At seven rows 0, 1 together with 2, 3 and 4 give respectively 53,799, 65,228, 28,894 and 533 leaves.


== The refund for one reply at seven <r-refund>

We prove Eq.~#er(<r-refund-mean>) with $lambda=1$, $f=0.0375$, for a single law $Q$ and arbitrary loss comparisons $W_i$ in Eq.~#er(<d-affinity>). Each refund is at most $f$. Use $A_i=abs(C_i)/D$ and the projection loss $eta_i$ of #link(<app-d>)[Appendix D]. We need comparisons between neighbors and one type of triple.

*Scalar coefficients.* Take the 550 closed bands $[k,k+1]/1000$ from $k=750$ through 1299. On each, `refund.py` supplies a positive $g$ for the coefficient $B$ in Eqs.~#er(<d-tangent>) and #er(<d-out>). We specify the tests, so the choice of $g$ requires no optimization. Write $a=k/1000$, $p=floor(10^6 sqrt(a)/2)/10^6$ and let $E(x)$ be the exponential series through degree 17 plus four times the degree 18 term. This bounds $e^x$ above for $x<=1.30$ by Taylor's remainder. For $k<1000$ take $10^9g=floor(10^9(a-E(a-2)/a))-1$. Otherwise linearly interpolate the integer list `knots` at index $(k-999)/10$ starting at index zero, subtract 12 and divide by $10^4$.

Test $A(A-g)>=E(A-2)$ at both band endpoints for Eq.~#er(<d-out>), using log concavity of $A(A-g)e^(2-A)$ between them. The slack in Eq.~#er(<d-tangent>) is separately concave in $A,z$, so take the same endpoints and $z=p,y$. Put $u=1/y$, multiply by $u^2$ and replace $exp(A(1-u^2))$ by its upper polynomial. With $E=E(A(1-u^2))$, require
$ (A-g)+(1-A-g+2g p)u^2-p^2 u^4 E &>=0, \
  (A-g)+2g u+(1-A-g)u^2-u^2 E &>=0 . $
Divide the second polynomial exactly by $(1-u)^2$. Scale $[0,1/p]$ to the unit interval. For a polynomial of degree $d$ with scaled power coefficients $a_j$ check nonnegativity of all Bernstein coefficients $sum_(j<=i) a_j binom(i,j)/binom(d,j)$, subdividing at midpoints to depth at most four and keeping both children if necessary.

By clamping as in Appendix D, $U(A)=f+1+ln A-A<0$ at both outer endpoints excludes active cells beyond them. On an active cell Eq.~#er(<d-active>) gives
$ cal(R)_i<=U(A_i)-g eta_i . $
Round $U$ up to units of $10^(-9)$ at the band point nearest one, capped by $f$. Use the odd log series in $v=(A-1)/(A+1)$ through degree 23 with upper remainder $2 abs(v)^25/(25(1-v^2))$.

*One changed position.* Let $i$ be high and $j$ low on a balanced axis, agreeing elsewhere. For high name $y$ put $Q_y=Q(y " is in the pair")$ and let $x_y$ count words of $C_i$ with this name. Apply the restriction argument of Eq.~#er(<f-rare>) separately on each name with the weights $g,h$ of the two bands. With $L$ from Eq.~#er(<d-gram>),
$ g eta_i+h eta_j>=sum_y Q_y L(g,h,Z_y), quad Z_y=min(1,frac(2 x_y,abs(C_j))) . $ <r-edge>
The enlarged support projection and the low projection preserve the blocks indexed by $y$. For a singleton switch replace 2 by 1.

If all three high probabilities are at least $q_0$, convexity and decrease in $Z$ give the lower bound
$ b L(g,h,min(1,frac(2 A_i,3 A_j))), quad b=3q_0 . $
On a singleton axis where $max_y Q_y<=2/3$ we obtain the same bound with $b=1$, since $sum_y Q_y Z_y<=2 A_i/(3 A_j)$. This gives the following caps on $cal(R)_i+cal(R)_j$,
$ f quad (q_0=0.20), quad 1.09 f quad (q_0=0.16), quad f quad ("singleton test") . $
Indeed if both cells are active, take the excess of the two upper $U$ values over the proposed cap. For positive excess divide by $b$ to get $t$ and test
$ t<=min(g,h), quad (g-t)(h-t)>=g h frac(2 A_i,3 A_j) $
using the upper endpoint for $A_i$ and the lower for $A_j$. This checks every ordered pair of bands. An inactive cell leaves at most $f$.

*Two changes and a third orientation.* Suppose all cuts are balanced. Identify a cell with its set of high axes. Take $abs(i)=6$, $j subset i$ of size four, and $k$ of size four containing $i without j$. The three refunds sum to at most $2f$. It suffices to check three active cells.

In Eq.~#er(<r-edge>) now use the tuple $y$ on the two changed axes and $Z_y=min(1,4 x_y/abs(C_j))$ since there are four low tuples. Let $B$ multiply each such block by $1-Z_y$. Rationalizing $L$ gives
$ g eta_i+h eta_j>=t ⟨sqrt(Q),B sqrt(Q)⟩, quad t=frac(g h,g+h) . $
In the range of $Pi_k$ every unit vector has squared mass at most $648/(9 D A_k)$ at each $y$, since both axes are high and its box has $3^4 dot 2^3=648$ words. As $sum_y Z_y<=4 A_i/A_j$, its expectation of $I-B$ is at most $nu A_i/(A_j A_k)$ where $nu=4 dot 648/(9D)=36864/78125$.

Embed the pair space isometrically by $u mapsto (sqrt(B)u,sqrt(I-B)u)$. The quadratic form in $B$ is squared distance to the second summand. The squared cross norm between that summand and the transported range of $Pi_k$ is at most $nu A_i/(A_j A_k)$. Apply Eq.~#er(<d-gram>) with weights $t$ and the third coefficient $b$. Group ten consecutive bands at a time, taking the least coefficient and largest upper $U$ in each group. For positive excess $e$ of the three upper values over $2f$, test
$ e<=min(t,b), quad (t-e)(b-e) A_j A_k>=t b nu A_i . $
Use the lower endpoints on the left and upper on the right. Of $55^3$ triples, 93,470 require this test.


== Counting the orientations at seven <r-count>

Now measure refunds in units of $f$. By Eq.~#er(<f-concentration>), if omitting mass at most $a$ leaves at most $D V$ words and $V<1-a$, then
$ K_i<=a+V exp(1-V/(1-a)) . $
Otherwise use $K_i<=1$. For any such upper bound $z<=1$, bound the refund in peak units by $[1-sum_(j=1)^15 (1-z)^j/(j f)]_+$, from the log series. Use the polynomial $E$ above to round exponentials upward.

*At least one singleton cut.* With one to three singleton axes, if some balanced axis has every high probability at least $0.16$, pair all cells on it. Use the lesser of 1.09 and the sum of the two volume bounds. Otherwise on every balanced high side fix one name of probability below $0.16$. In a given cell remove that name at $t$ high balanced positions. This multiplies the volume by $(2/3)^t$ and omits mass at most $0.16 t$. Minimize the resulting bound over all such $t$, including zero.

With four to seven singleton axes fix one. If its largest high probability is at most $2/3$, pair on that axis with cap one and also use the volume bounds. Otherwise keep just the most probable name on its high side, dividing its volume by four at a loss of at most $1/3$ in probability. Use the original low volume. In each case sum over counts of high positions among the remaining axes of each type, with binomial multiplicities.

*All balanced.* Call a position strong if each high probability is at least $0.20$. Choose one rare high name at every other position. For a cell of volume $D V$ with $w$ weak high axes let $d$ count the chosen names present there. Then $bb(E)_Q d<=0.2 w$, while exactly the fraction $binom(w,d) 2^(w-d)/3^w$ of words have count $d$.

Take $xi,zeta$ nonnegative multiples of $1/20$ with $xi+zeta<=1$. For each count choose an upper line for $phi(u)=u e^(1-u)$ on $u>=0$, of intercept at most $xi+zeta d$ and slope $b_d$. For $xi+zeta d>=1$ use the constant one. Otherwise take the tangent at $0<=a<=1$ with $a^2 e^(1-a)<=xi+zeta d$. It is global by concavity through two and decrease thereafter. Starting at zero, try adding $2^(-j)$ for $j=1,dots,40$, keeping each increase only if the intercept passes with $E(1-a)$ in place of the exponential. Round $(1-a)E(1-a)$ up to units of $10^(-12)$ for the slope. Apply at $u=1/r_x$ with weights $Q_X (x)$ in Eq.~#er(<d-refund>), dropping the affinities and allowing the nonnegative slope payment even at null words. This gives
$ K_i<=xi+0.2w zeta+frac(V,3^w)sum_(d=0)^w binom(w,d)2^(w-d)b_d . $
Take the best resulting cap together with the volume bound, rounding up to units of $10^(-9)$. Cells with fewer than four high axes have $V<0.75$ and zero refund.

Average under all permutations preserving the strong and weak classes. One variable now denotes the mean refund in peak units at each pair of total high and weak high counts. Enumerate the actual subsets of high positions. Impose their individual caps, the sum bound one on each strong edge and the sum bound two on the triples above, counting repeated classes with multiplicity. The rational tableau in `refund.py` provides weights for these inequalities. It checks that each weight is nonnegative and that the resulting coefficient of each class covers its exact multiplicity. Summing the weighted right sides and dividing by 128 gives the following upper means rounded up to millionths.
#align(center)[
#set text(size:9.8pt)
#table(columns:9, align:(left,center,center,center,center,center,center,center,center), inset:(x:3pt,y:3pt),
 rule, table.header([Count],[0],[1],[2],[3],[4],[5],[6],[7]), mid,
 [Singleton axes],[—],[282561],[261287],[237540],[240893],[201068],[219644],[171875],
 [Strong axes],[221923],[230447],[246284],[264347],[276523],[281250],[281250],[281250],rule)
]
The second row of bounds applies when all cuts are balanced. This proves Eq.~#er(<r-refund-mean>).

*Reproduction.* Run #box[`python3 -IBS checks/reversals.py 6`] and #box[`python3 -IBS checks/reversals.py 7`] from the repository root. In `checks/reversals/short` the two seven-flag comparisons use the same `fees.h`. For the scalar checks `verify.py` uses the exponential series through degree 44 with absolute remainder at most $frac(4^45,45! (1-4/46))$ on $[-4,4]$. Use assertions and require complete traversals. #endproof


#pagebreak(weak:true)
= Two copies and the cost of reversing pairs <app-s>

How much can one reply gain from the choice of which endpoints survive? For each of the $2^n$ choices, dependence between survivors and losses can reduce the gain. A single distribution of signs describes the purities of #emph[all] these splits. A large probability on just one sign pattern creates a difficulty. It can charge exactly half the orientations, leaving the other half untouched. When little probability remains on other nonconstant signs, the uncharged half has a simpler product approximation, with two positions acting as one.

== The common input and the actual loss <s-input>

Use the ordered experiment of Section~#sec(<model>) at one public preparation $p$, with arbitrary joint pairs, complete stochastic first likelihoods $b_s$ and joint stochastic separating replies $q_s$. Each actual outcome uses one positive square root. Fix an answer $s$ and a hypothetical reply $r$ of positive weight in Eq.~#er(<prelaw>). Write $Q=pi_(s,r)$, so
$ mu_s (r) Q(a)=p(a) q_s (r thin bar.v thin a). $
In particular $sum_r mu_s (r)pi_(s,r) (a)=p(a)$ at #emph[each] answer, including an unused answer. Name the two endpoint registers of every crossing pair by the sides of its cut, low and high in increasing order of size. The sides have sizes $(1,4)$ or $(2,3)$, called singleton and balanced cuts respectively. Under $Q$ the square roots of the probabilities form one nonnegative unit vector $psi$ on the $2n$ registers.

Let $i$ be the set of positions at which the high side survives. Before applying $b_s$, every $i$ has probability $2^(-n)$ and the pair law remains $Q$. Arrange $psi$ as a matrix $M$ with survivor rows $x$ and loss columns $e$ for this choice. Write $cal(B)_i$ for the full box of survivor words and $B_i=abs(cal(B)_i)$. Set
$ D=(5/2)^n, quad p_x=sum_e M_(x e)^2, quad t_i=sum_x p_x b_s (x), quad
  P_i (x,e)=frac(M_(x e)^2 b_s (x),t_i) $
with $P_i$ used only at positive $t_i$. This posterior gives the unit vector $z_e=sqrt(sum_x P_i (x,e))$. Define
$ g=M z, quad J=1-norm(g)^2, quad phi(v)=v exp(1-v). $
The loss vector $z$ may change at every orientation. Here $J_0$ denotes the sum of the likelihood maxima in Eq.~#er(<label-maximum>), reserving $J$ for this local projection error.

The cost in Eq.~#er(<d-cost>) is
$ G_i=frac(1,D)sum_(x in cal(B)_i)b_s (x)+t_i [ln D-1-H_(P_i) (X thin bar.v thin E)], $
with the full sum even at $t_i=0$, when the second term vanishes. For arbitrary positive $lambda$ and $lambda_x$ we have
$ K=sum_(p_x>0) g_x^2 frac(lambda,lambda_x) phi(frac(lambda_x,D p_x)),
  quad G_i+frac(1,D)sum_(x in cal(B)_i) (lambda_x-1)b_s (x)
   >= t_i (ln lambda-ln K). $ <s-refund>
Indeed $g_x/sqrt(p_x)$ is the affinity in Eq.~#er(<d-affinity>). At a used row the likelihood leaves the conditional loss unchanged. Its divergence from the posterior loss is at least $-2 ln(g_x/sqrt(p_x))$ by Jensen's inequality. Expand the conditional entropy as survivor entropy less mutual information. With $u_x=frac(p_x b_s (x),t_i)$ the left side divided by $t_i$ is at least
$ sum_(u_x>0) u_x [ln(D u_x)-1+frac(lambda_x,D p_x)-2 ln frac(g_x,sqrt(p_x))]. $
Log-sum gives Eq.~#er(<s-refund>). At $t_i=0$ keep the nonnegative word sum and set the right side to zero.

At fee $H$, put $cal(R)_i=[H-ln lambda+ln K]_+$, zero if $t_i=0$ or $K=0$. Equation~#er(<s-refund>) bounds the excess of $H t_i$ over its left side by $t_i cal(R)_i$. Use unit multipliers unless otherwise stated, so $cal(R)_i=[H+ln K]_+$ and $H t_i-G_i<=t_i cal(R)_i$. The reply and loss identify the orientation. Summing as in Eq.~#er(<d-exact>) gives
$ Delta>= H-2^(-n)sum_(s,r) mu_s (r)sum_i t_i cal(R)_i
  >=H-2^(-n)sum_s (max_x b_s (x))sum_r mu_s (r) sum_i cal(R)_i . $ <s-total>
The actual weights $2^(-n)mu_s (r)t_i$ sum to one since summing over the replies restores $p$ at every answer and the fair orientations at a fixed pair word give the same survivor law for every compatible cut. The word terms sum to one by the box partition and completeness on the same words. We retain the extra word terms of Eq.~#er(<s-refund>) when using different multipliers.

For constant $lambda_x=lambda$, $K$ is $K_i^*$ of Eq.~#er(<k-affinity>). We have $K<=1-J$, so a positive unit refund requires $J<H$. For the #emph[true] volume put $v=min(1,lambda B_i/D)$. Then
$ K<=phi(v)(1-v J), quad -ln K>=v-1-ln v+v J. $ <s-volume>
At $v<1$ the tangent to $phi$ at $v$ majorizes it globally by concavity up to one and monotonic decrease thereafter. Sum it with weights $g_x^2$, using $sum_(p_x>0) g_x^2 lambda/(D p_x)<=v$ by Cauchy–Schwarz. At one use $phi<=1$.

== The signed parities of the swaps <s-signs>

Resolve the commuting endpoint swaps on $psi ⊗ psi$ into their two signs and use squared projection norms as probabilities. The set $F$ of negative endpoints has even size since the full swap fixes the two copies. For any set $T$ of registers, the expectation of their joint swap is the purity $tau_T$ of the reduction on $T$. Indeed if the matrix across this split is $N$, contraction gives $tr((N N^⊤)^2)$. Hence
$ e_T:=Pr(abs(F inter T) " odd")=(1-tau_T)/2 . $
The copies and all these projections serve only in the proof.

Let $U$ be the positions having exactly one negative endpoint, and let $a$ be the parity of the number of negative low endpoints. Write $p_(U,a)$ for the probability of this #emph[grouped] event. The mask $U$ has even size. Define
$ P=sum_(U!=emptyset,a)p_(U,a), quad L=max_(U!=emptyset,a)p_(U,a), quad
 M_i=sum_(U,a)p_(U,a) bb(1){a+abs(U inter i) " odd"} . $ <s-masses>
The number $M_i$ is the charge for split $i$, with $M$ still its matrix. Each reversal in $U$ toggles the sign, so the purity on the survivor registers is $1-2M_i$. We call the signed parity $(U,a)$ active at $i$ when its indicator is one. In particular $M_i=M_(overline(i))$. If $A_I$ contains both registers at the positions in $I$, the probability of failing at least one whole-position symmetry test is $P=1-2^(-n)sum_(I subset.eq [n])tau_(A_I)$ by averaging the subset swaps. Also
$ K<=1-J<=norm(M)_"op"^2<=sqrt(1-2M_i), quad
  J>=M_i, quad -ln K>=-frac(1,2)ln(1-2M_i). $ <s-purity>
Here the purity is the sum of the fourth powers of the singular values.

== The large swap probabilities <s-large>

At a single positive hypothetical reply, either threshold in @s-bounds suffices for the last column. The sum is over the #emph[whole] orientation cube, before division by $2^n$. We first handle probabilities spread over two or more signed parities. For concentrated probabilities we identify two positions to merge and bound both halves of the cube. The proof below uses the exact calculation in `checks/reversals.py` with argument `signs`.

#figure(
 table(columns:7,align:right,inset:(x:4.6pt,y:3pt),
  rule, table.header([$n$],[$H$],[$P>=$],[$L>=$],[Dispersed],[Merged],[$sum_i cal(R)_i$ at most]),mid,
  [8],[.016],[.0286],[.015752],[.6208],[.586848],[.6208],
  [9],[.035],[.0535],[.0315],[2.965327608],[2.968315465],[2.968315465],
  [10],[.022],[.038],[.021540],[3.584],[3.520896],[3.584],
  [11],[.036],[.039],[.0245],[13.211688369],[13.135932180],[13.211688369],
  [12],[.026],[.0448],[.02534],[17.0248],[15.590064],[17.0248],rule),
 caption:[Upper sums of the refunds at unit multipliers. The merged column includes the cost on the active half of the leading parity.],
) <s-bounds>

== A product on whole positions <s-product>

We use the two-copy product test of Harrow and Montanaro~#c(20). For the product overlap bound see Soleimanifar and Wright~#c(28), Theorem 8, and Beckey, Granha Jeronimo and Wu~#c(29), Theorem 1.1. Here is a derivation of the implication needed, valid for any grouping of the registers. If the probability $P'$ of any negative group swap is less than $1/4$, a product over the groups has squared overlap
$ gamma >= (1+sqrt(1-4P'))/2 . $ <s-overlap>
A group can include both ends of a position. Dependence inside it is unrestricted.

Separate the first group by Schmidt decomposition. Let $l_j$ be the squared coefficients, $l_1=lambda$ largest, and $P'_j$ the corresponding failure on the normalized remaining vector of term $j$. Equal indices in the two copies contribute $l_j^2(1-P'_j)$ to the probability of passing. For $j<k$ the two orders together retain squared mass $l_j l_k$ after the first symmetry test, by orthogonality of the remaining vectors. The other tests can only lower this mass. Different unordered pairs of first indices remain orthogonal. Thus
$ P'>=frac(1-sum_j l_j^2,2)+lambda^2 P'_1
 >=max{lambda(1-lambda),(1-lambda)/2}+lambda^2 P'_1 . $
Continue along the largest terms. With $x$ the product of the squared coefficients $lambda$ so far, induction gives $P'>=x(1-x)+x^2 P'_"rest"$ since $x(1-x)+x^2 lambda(1-lambda)>=x lambda(1-x lambda)$. A step from $x>=1/2$ to $x lambda<=1/2$ would give $P'>=x(1-x)+x^2 (1-1/(2x))/2>=1/4$. The final $x$ is a product overlap squared, proving Eq.~#er(<s-overlap>). Absolute values allow nonnegative factors throughout the optimization for $psi$.

*Why a dominant mask has only two positions.* Suppose $P-L<r<=.022$ and $L>r$ for some residual bound $r$. If a maximizing $U$ has at least four positions, choose three of them and consider the three pairs $I$ among those three. The leading event contributes zero to $e_(A_I)$, and every other nonconstant event contributes to at most two of them. Their sum is less than $2r$. Take the two smallest charges in order, for $I,I'$ meeting at $j$. Across either whole-position cut the largest squared Schmidt coefficient $1-epsilon_I$ is at least the purity and hence greater than $.9$. The purity is at most $(1-epsilon_I)^2+epsilon_I^2$, giving $epsilon_I<=(10/9)e_(A_I)$.

The two top Schmidt products are within sine distances $sqrt(epsilon_I)$ and $sqrt(epsilon_(I'))$ of $psi$. This is a metric on rays by the Frobenius distance of their projections divided by $sqrt(2)$. Their squared overlap is therefore at least $1-2(epsilon_I+epsilon_(I'))$. The largest squared Schmidt coefficient of the first product across the second cut is at least this overlap. It is the product of two reduced top eigenvalues, one for $j$ in the first factor on $I$. By Schmidt decomposition the original reduction at $j$ contains this factor's reduction with weight $1-epsilon_I$. Its top eigenvalue is at least
$ 1-3epsilon_I-2epsilon_(I') > 1-frac(100,27)r , $
since the weighted sum of the two smallest charges with weights three and two is at most five thirds of the sum of all three. Thus $L<=e_(A_(\{j\}))<=[1-(1-frac(100r,27))^2]/2$, giving $P<.101$.

Write $psi=sqrt(gamma)u+sqrt(1-gamma)v$ using Eq.~#er(<s-overlap>) on separate positions with $v$ unit and orthogonal to the product $u$. Project onto the exact negative whole-position set $U$. The product term $u⊗u$ vanishes. On $u⊗v$ just imposing antisymmetry on $U$ retains squared norm at most $2^(-abs(U))$. Contracting at each such position against its first-copy factor leaves half the projection off that factor on the other copy. The same holds in reverse order. On $v⊗v$ one specified negative sign already has probability at most $1/2$. The triangle inequality and $gamma(1-gamma)<=P$ give
$ L<= (frac(1,2)sqrt(gamma(1-gamma))+(1-gamma)/sqrt(2))^2
 <=P (frac(1,2)+sqrt(frac(1-gamma,2gamma)))^2. $
First $gamma>.885$, so $L<.60 P$ and $P<.055$. Then $gamma>.94$, so $L<P/2$. This contradicts $P-L<r<L$, excluding every mask of size at least four.

== Reduction to two signed parities <s-dispersed>

Write $p_*$ and $ell$ for the thresholds on $P,L$ in @s-bounds. On even lengths put $h_0=H$, on odd lengths $h_0=ell$. At twelve with $j$ singleton cuts we can reduce $10^4 p_*$ to entry $j$, starting at zero, of
$ (448,428,431,372,390,233,268,152,143,86,70,0,156). $
First take $p_*>h_0$ and put $r=p_*-h_0$, now denoting a residual probability. Thus $0<r<ell$ and $r<=.022$. On even lengths a #emph[fixed] weight at least $ell$ kills the refund wherever active by Eq.~#er(<s-purity>), since $sum_(k=1)^9 (2ell)^k/(2k)>=H$. On odd lengths we keep the remaining refund.

We use upper bounds which decrease with $M_i$ and are convex in all the sign probabilities together. Suppose $P>=p_*$ and $P-L>=r$. Drop the constant sector, cap each nonconstant weight at $h_0$ and decrease to total $h_0+r$. There is enough after capping, since two caps suffice or the mass outside the only capped entry suffices. At a vertex there are weights $h_0,r$ on two distinct signed parities. Two strictly interior entries could be varied oppositely in both directions. Convexity bounds the sum by its largest vertex value.

If $L>=ell$ and $P-L>=r$, keep this leading event fixed. On even lengths delete its active half by the fixed-weight estimate. On odd lengths retain charge $h_0$ there. Reduce the remaining nonconstant weights to total $r$ and use convexity to put it all on one other signed parity. Both arguments now use the same count. At twelve when $p_*<=H$, the total threshold alone permits reduction to a single weight $p_*$ by convexity. A fixed $L>=ell$ gives a deletion at least as strong on its half. At $p_*=0$ just use the volume bound.

In the remaining case $P-L<r$, the hypothesis implies $L>=ell$ since $P>=p_*$ would give $L>h_0$. By #link(<s-product>)[the mask argument] the leading mask has two positions. At ten use a further two-parity count with this fixed mask when $P-L>=.0126$, except if its sign is zero and it contains #emph[all] singleton positions with at least one such position. Thus the residual in the merger at ten is below $.0126$ outside this exception, and below $.016$ inside it.

== Counting the even lengths <s-even>

With $j$ singleton cuts, $u$ singleton highs and $k$ balanced highs the true volume is $B_i=4^u 3^k 2^(n-j-k)$. Put $v=min(1,B_i/D)$ and $d=sum_(l=2)^m (1-v)^l/l$, using $m=20$ at eight and ten, $30$ at twelve. By Eqs.~#er(<s-volume>) and~#er(<s-purity>) use
$ [H-d-v M_i]_+ quad "if " d>=(1-v)H, quad [H-M_i]_+ quad "otherwise". $
Both selected bounds vanish at $M_i>=H$. This choice depends on volume alone, preserving convexity through the reduction. Apply the rounding below only after reducing to the vertices. Taking the lesser value separately at every proposed weight could destroy convexity.

In millionths round the intercept up and clip below at zero, giving $f_i$. For the second charge $r$ round its deduction down, capping at $f_i$ to get $g_i$. With parity indicators $I_1,I_2$ sum $(1-I_1)(f_i-I_2 g_i)$. In the one-event case omit the first factor and use $p_*$ for the deduction. These are upper sums even at the clipping boundary.

For completeness expand each indicator as $(1-(-1)^a (-1)^abs(U inter i))/2$. The summed terms are character sums of $f,g$ at the empty mask, the two masks and their symmetric difference. For a type of $t$ positions with $b$ high and $a$ in a mask, the factor in the character sum is
$ sum_l (-1)^l binom(a,l) binom(t-a,b-l). $
Multiply across the two cut shapes. Enumerate all nonempty even masks by the two counts, retaining both signs. For counts $a,b$ in two masks on a type of size $t$, symmetric difference sizes run by twos from $abs(a-b)$ to $min(a+b,2t-a-b)$. Equal masks require opposite signs. This gives the three even dispersed entries of @s-bounds, with $.6208$ at eight also checked by direct count. At ten the extra count at $.0126$ gives $3.573706$.

== Keeping the projection at nine and eleven <s-odd>

At these fees the charge on the first parity can be smaller than $H$. Use the projections $xi_i$ of #link(<k-projections>)[Appendix K] jointly with the parity indicators. Write $v_0$ for uniform unit amplitude on the box and put
$ A=B_i/D, quad xi=norm(M^⊤ v_0)^2, quad eta=abs(⟨v_0,g⟩)^2, quad
   y_x=sqrt(D p_x), quad w_x=g_x/sqrt(p_x) $
with zero ratio on a null row. Projecting off $z$ gives $0<=xi-eta<=J$ by the Frobenius bound, and $D^(-1)sum_x y_x w_x=sqrt(A eta)$. We have $K=D^(-1)sum_x F(y_x)w_x^2$ with $F$ of Eq.~#er(<k-affinity>).

For each plane $F(y)<=u y^2+c y+d$ of Eq.~#er(<k-plane>), round the #link(<k-rounding>)[139 triples] up from trillionths to billionths. If $c>=0$ retain $u J$ in that calculation, since $D^(-1) sum_x y_x^2 w_x^2=1-J$. For $c<0$ the coefficients obey $c^2<=4u d$, so
$ F(y) w^2+frac(3,4)u y^2 (1-w^2)<=u y^2+c y w+d. $
Indeed after substituting the plane the difference is $(1-w^2)[u y^2/4+d+frac(c y w,1+w)]>=0$ for $0<=w<=1$. In a bin for $xi$ with lower end $x>H$, at positive refund,
$ sqrt(A eta)>=sqrt(A xi)-frac(sqrt(A) J,sqrt(x)+sqrt(x-H)). $
We may always revert to Eq.~#er(<k-plane>) with no $J$ term. Hence $ln K<=K-1$ and $J>=M_i$ give the upper refund $[V-W M_i]_+$, where
$ V=H-1+u+c sqrt(A xi)+d A, quad
 W=cases(u & c>=0,
 [frac(3u,4)+frac(c sqrt(A),sqrt(x)+sqrt(x-H))]_+ & c<0 thin "and" thin x>H,
 0 & "otherwise"). $
At $A<=.72$ use zero since $(1-A)^2/2>H$.

Round $d A$ and $c sqrt(A xi)$ up separately to billionths using the bin endpoint maximizing the term. Use integer square roots rounded down in billionths, adding one unit for upper roots. In the correction for $W$ round the ratio multiplying $c$ up. Round $frac(3u,4)$ and the signed correction down separately. After the vertex reduction subtract the floor of the product of $W$ with the charge. Choose a #emph[single] plane per bin minimizing $V-.021W$ before varying either sign probability, breaking ties by lower $V$ then lower $W$.

Follow the random order of #link(<k-chain>)[Appendix K] on all $n$ bits. Use eight types by cut shape and membership in the two masks. Their high counts specify both indicator bits given the signs, as well as the volume. The projection is still allowed to vary among sets with the same counts. Bin it in $m$ equal intervals on $[0,1]$ indexed from zero, including one in the last. At a given set of $k$ highs use $binom(n,k)$ times the bin reward. The expected sum of these weighted rewards along the order bounds the full cube sum.

For each count vector and bin $i$ bound the expected weighted sum through the current set, uniformly over such sets. Each predecessor has conditional probability $1/k$. Its bin $z_l$ is subject to the shared inequality $sum_l [z_l-i-1]_+<=m-i$ of Eq.~#er(<k-budget>). Use the cumulative maxima of each predecessor type's scores, then the upper concave hull on the suffix from $min(i+1,m-1)$. Start all predecessors there and spend the budget in descending order of hull slopes. A segment for a type with multiplicity $a$ costs $a$ times its width and pays $a$ times its rise. Jensen within a type and exchange of slopes across types give this upper bound, allowing a fractional last segment. Round the fractional rise and then the average up to billionths. Add the current reward and take cumulative maxima again. At $k=0$ use only the reward. Maximize at the final rank over all type counts and allowed signs.

Use $m=128$ with at most one singleton, $512$ at nine and $256$ at eleven with two singletons, and $64$ with more. This gives the two odd dispersed entries of @s-bounds. For later use also bound just the active half of a fixed two-position mask. Use a single charge $h_0$ there, zero #emph[reward] on the other half, $m=256$ throughout, and choose the plane by $V-h_0 W$. Keep a separate upper sum for each sign and number of singleton cuts in the mask.

== Which half can be merged? <s-merge>

Let $(U,a)$ be the fixed leading parity with $abs(U)=2$. Merge these positions as a group for the product test. A negative whole-position set becomes empty after merging exactly when it was empty or equal to $U$. The failure probability is therefore
$ G=P-p_(U,0)-p_(U,1)<=P-L<r . $
On the #emph[inactive] half the two positions have just two opposite survivor patterns. Group the two registers of one pattern as a single end and the other two as its opposite. This gives one fixed split of the four registers throughout that half. We now have $n-1$ axes with $n-2$ ordinary positions and one merged position. Allow arbitrary coupling within a merged end. Its dimensions up to reversal are
$ (1,16), quad (4,4), quad (2,12), quad (3,8), quad (4,9), quad (6,6). $ <s-caps>
The successive pairs of entries correspond to two, one and zero singleton cuts in $U$, with sign zero first in each pair. In the exceptional case at ten the dimensions are $(1,16)$ or $(2,12)$ and all other positions are balanced. When the one-name end survives, $B_i<=3^8$ and Eq.~#er(<s-volume>) gives zero refund.

On the #emph[active] half the even lengths already have zero refund. At nine and eleven use the single-mask projection sum just obtained and a second bound. There are $N=2^(n-2)$ complementary pairs of orientations in this half. At most one orientation per pair can refund. Indeed maximizing the smaller of $4^u 3^k 2^(n-j-k)$ and $4^(j-u) 3^(n-j-k) 2^k$ over $0<=j<=n$, $0<=u<=j$, $0<=k<=n-j$ gives $2592$ or $15552$, both below $.72D$. Every signed parity is constant on a complementary pair. For
$ w=H-sum_(k=1)^9 frac((2h_0)^k,2k) $
each pair refunds at most $[w-m_i]_+$, where $m_i$ is the active weight among masks other than $U$ and the empty mask. This follows from Eq.~#er(<s-purity>) since the derivative of $-frac(1,2)ln(1-2x)$ is at least one. Reduce these weights of total $G$ to total $min(G,w)$, making the bracket nonnegative. Each remaining parity fires on half the pairs, since distinct nonzero binary characters give independent bits. The active sum is at most
$ N(w-frac(1,2)min(G,w)). $ <s-active>

For the inactive calculation take a closest product $chi$ on the $n-1$ groups. Equation~#er(<s-overlap>) gives squared overlap at least $1-nu$ using @s-errors, since $G<nu(1-nu)$. At odd lengths use the first entry below the cutoff and the second at or above it. Insert zero or that cutoff as a lower bound for $G$ in Eq.~#er(<s-active>). The last column will specify a common choice of scalar inequality.

#figure(
 table(columns:5,align:(left,right,right,right,right),inset:(x:8pt,y:3pt),
  rule,table.header([Flags and case],[$G$ below],[Cutoff],[$nu$],[Weight]),mid,
  [8],[.0126],[—],[.0128],[—],
  [10, ordinary],[.0126],[—],[.0128],[—],
  [10, exceptional],[.016],[—],[.0163],[—],
  [12],[.0188],[—],[.0192],[9],
  [9],[.022],[.004],[.005, .0226],[12, 14],
  [11],[.0145],[.0089],[.009, .015],[16, 12],rule),
 caption:[Product errors after merging. At ten the first bound includes the extra two-parity count.],
) <s-errors>

== A common real size for an arbitrary end <s-real>

For any probability vector $p$ on $m$ names, including zeros, set
$ F_p (t)=sum_(p_j>0) p_j phi(t/p_j). $
There is #emph[one] real $k in [1,m]$ such that
$ F_p (t)<=max{c,phi(k t)} quad (t>0) $ <s-real-bound>
for $c=.79$, hence also for $.91$. The common size will apply to a merged end with up to sixteen names, independently of every choice of the ordinary survivors.

Choose a maximizing $t_*$, positive and at most one since the function vanishes at zero and decreases past one. If the maximum is at most $.79$ we are done. Under weights $p_j$ on the positive support write $v=frac(t_*,p_j)$. Stationarity gives $bb(E)(v-1)phi(v)=0$. For $a=t/t_*$, a value $F_p (t)>.79$ requires $.2<a<5$ by $phi(w)+phi(5w)<1.58$. For larger ratios one can move one or both arguments toward one until their ratio is five.

Use the following scalar bounds for $v>=0$,
$ .85 phi(a v)+(.15-.38(v-1))phi(v)<=.79 quad (.2<=a<=.4), $
$ phi(a v)+.70(v-1)phi(v)<=.79 quad (1.9<=a<=5). $
The first mean dominates $F_p (t)$ by maximality and stationarity. The second equals it. In the remaining interval $b=1-a$ lies in $[-.9,.6]$. There we have
$ phi(a v)<=phi(a)[1+b(v-1)phi(v)]. $
After division by $phi(a)$ the difference of the two sides is convex in $b$, so test both endpoints. For $u=v-1$ with $abs(u)<=1/16$, the inequality is $(1+u)(exp(b u)-b u)<=exp(u)$. Taylor's formula bounds the left by $1+u+(17/16)(.81)(16/15)u^2/2$ and the right from below by $1+u+(1-1/48)u^2/2$.

For the remaining scalar checks bisect in $v$ through $30$, bounding $phi$ by its endpoint values and its peak at one. For the two ranges of $a$ enclose $a v$ using the full range at once. In the ratio check $0<=w<=1$ suffices by monotonicity. The bounds pass on 666 terminal intervals. For $v>=30$ use $phi(a v)<=phi(6)<.05$, $(v-1)phi(v)<.01$ decreasing and $phi(a)>.5$ on $[.4,1.9]$. Here and below for these scalar checks we enclose $exp(1-j/32768)$ through argument $j/32768=45$. Use positive Taylor sums through degrees 24 and 6 for $e$ and $exp(1/32768)$ with twice the next term for each tail. Invert the second interval and multiply outwards in units of $10^(-16)$. For $phi$ move the argument to the grid toward one for upper bounds and away for lower bounds, using the value at 45 and zero respectively beyond the grid.

Averaging proves Eq.~#er(<s-real-bound>) at $k=1/t_*$. If $k>m$, substitute $m$. For $m t>=1$ this increases the bound. For $m t<1$ apply the global tangent at $m t$, since the weighted mean of $t/p_j$ is at most $m t$.

== A common integer at the higher floor <s-ordinary>

For eight and ten we need an affine comparison on every #emph[ordinary] end. If $p$ has at most four entries there are an integer $k$ between one and its dimension and a $theta in [0,1]$ such that
$ F_p (t)<=.91+theta(phi(k t)-.91) quad (t>0). $ <s-affine>
Sort the entries decreasingly and pad with zeros to four. Choose the largest $k$ with $k p_k>=.34$, which exists by the fourth harmonic sum. For $x_j=k p_j$ call the first $k$ entries high. These are at least $.34$ and the lows are at most $frac(.34k,k+1)$. Put $v=k t$.

First take highs at least $.45$ and lows at most $.23$. Then $x_j<=3$. For one entry write $x=x_j$ and set $h=1$, $m=(8/5)(x-1)^2/x$ on highs and $h=0$, $m=4x$ on lows. Use
$ x phi(v/x)<=[v x+(1-v)h]phi(v)+m(.91-phi(v)), $ <s-regular>
with zero on a null entry. For highs put $y=1-1/x$. Taylor expansion about $v$ reduces the check to
$ v^2 integral_0^1 (1-t)phi''(v(1-t y)) dif t <= frac(8,5)(.91-phi(v)),
 quad -11/9<=y<=2/3 . $
Through $v=27$ bisect rectangles in $v,y$, bounding $phi''(z)=(z-2)exp(1-z)$ toward its peak at three on each of 256 equal integration intervals with exact weights. Past 27 use $frac(v^2,2) phi''(v/3)$, decreasing there and sufficient already at 27. For lows divide by $x$ and check $(4-v)phi(v)+phi(v/x)<=4 dot .91$. Bisect through four using one for the last term or $phi(frac(v,.23))$ when $v>.23$. Past four the first term is nonpositive. Summing Eq.~#er(<s-regular>) and dividing by $k$ gives slope $1-frac(sum m,k)$ since $sum x=sum h=k$. Take its positive part. This suffices whenever $phi(v)>=.91$, in particular throughout $[.63,1.49]$.

For the remaining regular scales where truncation might matter it suffices to bound $F_p$ by $.91$ if $phi(v)<.91$. For the exceptional vectors use the fixed slopes in @s-exceptions on all scales. Keep the original bounds on every unspecified entry. At $k=1$ the lows sum to at most $.51$ so there is no exception. At $k=2$ each low is at most $frac(.68,3)$. At four the sum precludes three other highs below $.65$ when one is at most $.45$.

#figure(
 table(columns:(auto,1fr,auto),align:(right,left,right),inset:(x:6pt,y:3pt),
  rule,table.header([$k$],[Additional restrictions on $x_j$],[$theta$]),mid,
  [2],[One high in $[.34,.45]$],[.15],
  [3],[One high in $[.34,.45]$],[.30],
  [3],[One low in $[.23,.255]$],[.50],
  [4],[One high in $[.34,.45]$, $r$ others in $[.34,.65]$, the rest at least $.65$],[.55, .31, .09],rule),
 caption:[Extra bounds for Eq.~#er(<s-affine>). The three slopes at four correspond to $r=0,1,2$.],
) <s-exceptions>

Within each box at $sum x_j=k$, a maximizer of $sum x_j phi(v/x_j)$ has all free entries equal. Indeed two different interior entries with equal derivatives would have $u=v/x_i<2<w=v/x_j$ with logarithmic mean two, since $u^2 exp(-u)=w^2 exp(-w)$. Hence $u+w>4$. The second derivative under transfer between them has the sign of $u(u-2)+w(w-2)>0$, impossible at a maximum. Enumerate each entry as lower, upper or free, filling all free entries equally. For each candidate bisect the scale interval, bounding the left side from above and the right from below by monotonicity toward one. This checks 40 exceptional cases on $[0,30]$ and 16 regular nonuniform cases at slope zero on $[0,.63]$ and $[1.49,30]$. A uniform regular candidate has $F_p (t)=phi(v)$. Past 30 use $F_p (t)<=phi(10)<.45 dot .91$. This proves Eq.~#er(<s-affine>).

== From one end to the full product <s-scales>

In every group factor of $chi$ take a top unit Schmidt product on its two ends. Their product $W$ over the ends is fixed on the inactive half. Use nonnegative factors by absolute values. At a split write $W=u⊗w$ in survivor and loss order. Apply the size lemmas to the squares of its local factors. Let $m$ be the product of the selected ordinary integers and the real size of the selected merged end. We need bounds for
$ F_u (s)=sum_(u_x>0) u_x^2 phi(frac(s,D u_x^2)), $
using $s$ now for a positive scale. At eight and ten apply Eq.~#er(<s-affine>) successively, conditioning on the other factors, then Eq.~#er(<s-real-bound>) at $.91$ on the merged end. The slopes are nonnegative and their product is at most one, giving $F_u (s)<=max{.91,phi(s m/D)}$. The order matters because only the last step uses a maximum.

At nine, eleven and twelve use the #link(<t-ordinary>)[ordinary comparison of Appendix T] at $.79$ with exponent $rho=2.475$. Each ordinary factor has an integer $k$, real size $l$ and slope at most $exp(-rho abs(ln(l/k)))$. Iterate the affine bounds, ending with Eq.~#er(<s-real-bound>) at $.79$. By the triangle inequality their product is at most $exp(-rho abs(ln(product_j (l_j/k_j))))$. Hence
$ F_u (s)<=cal(W)(s m/D), quad
  cal(W)(t)=.79+sup_(z>0)[phi(z)-.79]_+ min(t/z,z/t)^rho . $ <s-window>
For $t<=1$ take $z=max(t,z_-)$ and for $t>=1$ take $z=min(t,z_+)$, where
$ (rho-1+z_-)phi(z_-)=.79rho, quad (rho+1-z_+)phi(z_+)=.79rho . $
Indeed the only possible improvement over $z=t$ is toward one. Differentiate $(phi(z)-.79)z^(-rho)$ below one and $(phi(z)-.79)z^rho$ above it. The first equation has increasing left side up to one, the second decreasing past one while its first factor stays positive. The roots lie in $[.6475,.6476]$ and $[1.3946,1.3947]$. For $phi$ use the root endpoint nearer one. For the ratio use the endpoint giving the larger value, capped at one. Compute the power $99/40$ upwards to $10^(-10)$ by integer powers and a fortieth root. Both bounds on $F_u$ increase toward one in their argument, so use the point nearest one on an interval of $s m/D$.

== Errors of the product approximation <s-geometry>

Expand $psi$ orthogonally according to the set of ends perpendicular to their factors of $W$, using the factor direction elsewhere. We call such a perpendicular choice a contrast. The squared masses are common to all splits under consideration. A set is admissible if it contains at most one end per axis. Let $x$ be the mass on singletons and $y$ the mass on larger admissible sets. Put $delta_0=1-abs(⟨chi,W⟩)^2$. Then
$ x<=delta_0 (nu-y). $ <s-singleton>
In one axis the space with exactly one contrast is orthogonal to its original group factor by Schmidt decomposition. The sectors using any such space have total mass at most $nu$. Those using at least two include $y$. In a sector using exactly one such space, at axis $j$, contraction against the original factors at every other axis vanishes. Indeed optimizing the factor at $j$ alone aligns it with the partial contraction. Projecting the other axes onto their factors of $W$ therefore retains at most the fraction
$ 1-product_(l!=j) abs(⟨chi_l,W_l⟩)^2<=delta_0 $
by Cauchy–Schwarz after projecting off the forbidden direction. These projections extract exactly the singletons. The remaining mass in these sectors has a full axis in contrast and is mixed on every split.

Write $a,b,c,h$ for the squared masses on the empty set, loss only, survivor only and mixed respectively. We have $a+b+c+h=1$ and $b+c<=nu$. Assume a refund is positive somewhere on the inactive half, since otherwise this half contributes zero. At such a split projecting $psi$ onto the loss direction $z$ and normalizing gives a split product at sine distance $sqrt(J)<sqrt(H)$. The largest squared Schmidt coefficient of $chi$ across that split is $1-delta_0$ by multiplicativity. The ray triangle inequality twice gives
$ delta_0<=d_*=(sqrt(H)+sqrt(nu))^2, quad a>=1-(sqrt(H)+2sqrt(nu))^2. $
The four blocks of $M$ at directions $u,w$ have Frobenius norms $sqrt(a),sqrt(b),sqrt(c),sqrt(h)$ in row order. By the #link(<t-block>)[block norm comparison] their two-by-two matrix dominates the operator norm. Its squared singular values sum to one and their product is $(sqrt(a h)-sqrt(b c))^2$. Consequently
$ J>=(sqrt(a h)-sqrt(b c))^2, quad h<=frac((sqrt(H)+nu/2)^2,a) quad "at positive refund". $ <s-det>
A positive lower bound $a_0$ can thus be updated to $1-nu-(sqrt(H)+nu/2)^2/a_0$. The improvement of $a$ holds at #emph[every] split on this half.

== Pricing the perturbation <s-price>

For a row $(d,C,beta,alpha,s,q)$ the #link(<t-scalar>)[pointwise inequality of Appendix T] gives
$ 1-K>= d-q F_u (s)+beta J-C norm(g-u)^2 . $ <s-price-eq>
At nine and eleven use the 309 rows of the ten-position calculation in their listed order, followed by $J$ alone, meaning $d=C=q=0$, $beta=1$. At the three even lengths we use @s-rows and $J$ alone. In @s-rows set $beta=.7$ and #emph[add] $.91 q$ to the listed $d_0$ to get $d$ in Eq.~#er(<s-price-eq>). Thus the scale term in the upper refund is $q(F_u (s)-.91)$, with its sign retained at twelve.

#figure(
 table(columns:6,align:right,inset:(x:8pt,y:2.6pt),
  rule, table.header([Key],[$C$],[$alpha$],[$s$],[$q$],[$d_0$]),mid,
  [0],[1500000],[−24055],[980000],[457205],[38600],
  [1024],[1000000],[−56312],[900000],[367616],[28700],
  [1152],[1200000],[−110773],[830000],[431803],[26800],
  [1296],[800000],[−104375],[760000],[339480],[14380],
  [1728],[600000],[79945],[1320000],[216776],[7280],
  [1944],[1000000],[74777],[1180000],[325275],[21220],
  [2048],[1500000],[66181],[1110000],[429367],[32800],
  [6912],[1500000],[−109844],[865000],[482642],[33900],
  [7776],[1200000],[−133084],[795000],[440379],[22420],
  [11664],[1200000],[108078],[1215000],[360624],[19980],
  [12288],[1200000],[70981],[1145000],[372156],[26360],rule),
 caption:[Scalar coefficients in millionths for the even merged counts. The keys identify rows.],
) <s-rows>

The check of these eleven rows uses direct minimization. For $r,y>=0$ and $0<=z<=y$ verify
$ (1-beta+alpha)y^2+(beta+C-phi(r))z^2-2C z+C-alpha+q phi(s r y^2)>=d . $
On rectangles in $[0,8] times [0,16]$ for $(y,r)$ bound $phi(r)$ up and $phi(s r y^2)$ down as in #link(<s-real>)[the real-size estimate], rounding the former up again to millionths. Minimize the remaining polynomial by taking $y=max(z,y_"low")$ and checking the vertex and ends of each quadratic piece in $z$. Bisect undecided rectangles, giving 213,749 terminal rectangles. For $y>=8$ discard the last term and minimize freely in $z$ with $phi(r)<=1$. For $r>=16$ discard it and use $phi(r)<=phi(16)$. Substitution $r=1/(D p_x)$, $y=sqrt(p_x)/u_x$, $z=g_x/u_x$ and summation with weights $u_x^2$ give Eq.~#er(<s-price-eq>). At $p_x=0$ use $C-alpha>=d$ and at $u_x=0$ the two quadratic coefficients are nonnegative.

== Eight and ten after merging <s-eight>

Use @s-geometry-even. The bounds above give $delta_0<d_1$, $a>=a_0$ and then $a>=a_1$ by one update. With $h_*=(sqrt(H)+nu/2)^2/a_0$, Eq.~#er(<s-det>) and Young's inequality give
$ h<=h_*, quad J>=.88 a h-frac(22,3)b c>=eta h-R $
at a positive refund, using $b c<=nu^2/4$.

#figure(
 table(columns:10,align:right,inset:(x:4.7pt,y:3pt),
  rule,table.header([$n$],[$nu$],[$d_1$],[$a_0$],[$a_1$],[$eta$],[$A$],[$T$],[$e$],[$R$]),mid,
  [8],[.0128],[.06],[.87],[.963],[.846],[1.19],[.385],[.000273],[.000301],
  [10],[.0128],[.08],[.83],[.950],[.836],[1.24],[.385],[.000390],[.000301],
  [10],[.0163],[.08],[.83],[.950],[.836],[1.27],[.388],[.000495],[.000488],rule),
 caption:[Error allowances at eight and ten. The last row applies only to the exceptional case.],
) <s-geometry-even>

The loss vector $M^⊤ u$ has squared norm $a+b$, with squared norm $b$ off $w$ and at most $J$ off $z$. Thus the squared sine between $w,z$ is at most $frac(d_*,a_1)$. The squared norm $p_⊥$ of $g$ off $u$ is at most $(sqrt(c)+sqrt(h frac(d_*,a_1)))^2<=A c+t_* h$ with $t_*=frac(A d_*,(A-1)a_1)$. Set $l=J+p_⊥<=H+A nu+t_* h_*<.06$. The parallel squared error is $(1-sqrt(1-l))^2<=.27l^2$ by nonnegativity. Expanding the square with $h^2<=h_* h$ gives
$ norm(g-u)^2<=A c+T h+e, quad
 T>=t_* [1+.27(2(H+A nu)+t_* h_*)], quad e>=.27(H+A nu)^2. $
These constants can be checked by taking upper square roots to trillionths.

For each interval of $40m/D$ take a single row according to @s-knots. Use the bound on $F_u$ at the point of the interval nearest the peak after scaling. For a scalar row the resulting raw upper refund is
$ H-d_0+(beta R+C e)+q [phi(s m/D)-.91]_++C A c-(beta eta-C T)h . $
For $J$ alone it is $H+R-eta h$. The coefficient charged on $h$ is nonnegative. Drop inadmissible masses, all mixed, and use the positive part. By Eq.~#er(<s-singleton>) maximize the convex sum over $x/d_1+y<=nu$. The vertices have no mark, one marked end with mass $nu d_1$, or an admissible set of at least two marked ends with mass $nu$. Retain just two ends of any larger set. A pure set remains pure, and a mixed set can only improve its refund. For the count round each parenthesized error, scale correction and final mass adjustment upward separately to millionths before clipping below at zero.

#figure(
 table(columns:4,align:(right,left,left,left),inset:(x:7pt,y:2.6pt),
  rule,table.header([Key],[Eight],[Ten],[Ten, exceptional]),mid,
  [0],[0, 59, 60, 61, 62],[0, 59, 60, 61, 62],[60, 61, 62],
  [1024],[25, 27],[25, 27, 28],[0, 27, 28, 67],
  [1152],[28, 30],[29, 30, 31],[29, 30],
  [1296],[31, 32, 33],[32, 33, 34],[31, 32],
  [$J$],[34],[35],[33],
  [1728],[—],[45, 46],[—],
  [1944],[48, 49, 50, 51],[47, 48, 49, 50, 51],[49, 50, 51],
  [12288],[52, 53],[52, 53],[52, 53],rule),
 caption:[Lower knots for $40m/D$. Sort each column and use the indicated row up to the next knot, extending the last interval to infinity.],
) <s-knots>

== The weighted estimate at nine, eleven and twelve <s-weighted>

At twelve, $d_*<.1$ and $a>=.8$. Update twice using Eq.~#er(<s-det>) to get $.90$ and then $a_* = .94$ as lower bounds for $a$. At the odd lengths $d_*<1/2$ and one update from $1-(sqrt(H)+2sqrt(nu))^2$ gives $.90$. Use
$ a_* =1-nu-frac((overline(sqrt(H))+nu/2)^2,.90) $
there, taking upper roots by flooring in billionths and adding one unit.

Put $e=.025$ at twelve and $.028$ at nine and eleven. At positive refund $l=J+p_⊥<=H+1-a_*$ since $p_⊥<=c+h$. Thus $(1-sqrt(1-l))^2<=e l$, as is checked at the upper endpoint using $l/(1+sqrt(1-l))^2<=e$. Put
$ T=beta-e C, quad Gamma=(1+e)C, quad
 omega=frac(T(T+Gamma),T+(1-a_*)Gamma), quad X=(1-delta)a_* omega-Gamma. $
Take $T>0$, $0<delta<1$ and $X>=0$. As in the #link(<t-block>)[weighted block estimate], multiply the rows of the norm matrix by $sqrt(T),sqrt(T+Gamma)$. Its squared norm bounds $T norm(g)^2+Gamma p_⊥$. Its smaller squared singular value is at least the determinant squared divided by the sum $T+Gamma(c+h)$ of the two squared singular values. Young's inequality now gives
$ beta J-C norm(g-u)^2 >=T J-Gamma p_⊥
  >= X h-Gamma c-omega(1/delta-1)b c . $ <s-weight>
For a given row define
$ A=H-d+q cal(W)(s m/D), quad Z=omega(1/delta-1)nu^2/4. $
Use Eq.~#er(<s-price-eq>) and $ln K<=K-1$.

*At twelve* let $h'$ be just the admissible mixed mass. Use $h>=h'$ and $4b c<=nu(b+c)<=nu(nu-h')$ in Eq.~#er(<s-weight>). The resulting affine upper bound has the following four values, in order for a surviving pair, a lost pair or no mark, a mixed pair, and a surviving singleton,
$ A+(Z+Gamma nu, quad Z, quad -X nu, quad Z+Gamma nu/10). $
Here and below add the scalar to every entry. A lost singleton takes the loss entry. Indeed Eq.~#er(<s-singleton>) gives $10x+y<=nu$, so these are precisely the vertex evaluations after retaining two members of each larger admissible set. Maximize after clipping below at zero, as at eight and ten.

*At nine and eleven* transfer every singleton to pairs. In the sectors used to extract $x$ in Eq.~#er(<s-singleton>) the remaining always mixed mass is at least $x$, since $delta_0<1/2$. For each singleton of mass $v$ use $v$ of that reserve and put $v$ on each of the two pairs joining the singleton to either end of a second axis. In every split one pair is mixed and the other takes the singleton's role. Also replace every larger admissible set by two of its ends. These assignments use total mass $2x+y<=nu$ and do not depend on the split. The assigned loss, survivor and mixed masses $b',c',h'$ satisfy $b'>=b$, $c'>=c$, $h'<=h$. Now $4 b c<=nu(b'+c')$. Hence the entries for survivor, loss, mixed and unused mass are
$ A+(Z+Gamma nu, quad Z, quad -X nu, quad 0). $
Their weights are $c'/nu,b'/nu,h'/nu$ and the remaining fraction. Clipping the weighted sum below at zero is bounded by the weighted sum of clipped entries. The weights come from a common assignment on the whole half, so it suffices to check no mark and each single pair of marks on distinct axes.

*Choosing a row.* For $m/D$ use intervals $[i/l,(i+1)/l)$ up to three and one tail from three, with $l=80$ at twelve and $320$ on the odd lengths. On each interval bound $cal(W)$ as in Eq.~#er(<s-window>). Use one inequality before varying the marked ends. In the following tests let $S,L',M',U'$ denote the four clipped upper entries in their displayed order.

+ At twelve use every row in @s-rows and $J$ alone. Try $delta=.04,.08,.12,.18,.25,.50$ keeping $X>=0$. Round the four raw entries up to millionths and clip. Minimize $9S+L'+2M'$, breaking ties by increasing key ($-1$ for $J$), then smaller $delta$.
+ At nine and eleven try the listed 309 rows and $J$ alone with $1000delta$ in $25,50,80,100,140,180,230,300,400,500,600,700$, keeping $X>=0$. Round each raw entry before the window term up to billionths. Round the window up, multiply by $q$ and round up again before adding and clipping. With weight $w$ from @s-errors minimize $w S+10L'+8M'+4U'$, taking the first row then smaller $delta$ on ties.

== Counting one real size throughout <s-sweep>

The ordinary integer pairs up to reversal are $(1,1),(1,2),(1,3),(1,4),(2,2),(2,3)$ since both integers fit their physical ends. Omit $(1,4)$ in the exceptional case at ten. Enumerate all multisets of unmarked ordinary axes. Form the histogram of products of the selected sizes by multiplying successively by each end and adding multiplicities, even at equal sizes. Include every ordering of sizes on each marked ordinary axis, placing the marked end first. For a mark on the merged axis also keep both orders of its dimensions from Eq.~#er(<s-caps>). For example if one mark is merged and the other ordinary, the ordinary choices give survivor and mixed while the merged mark survives, mixed and loss when it is lost. Each such count covers $2^(n-1)$ orientations on the inactive half.

For a fixed merged end choose #emph[one] real size $k$ across the entire histogram, allowing it to range from zero through the end's dimension. Let $p$ now denote an outside integer size product, so $m=k p$ and $p$ divides $12^(n-2)$. Use $l=40$ in @s-knots or the interval denominator above. In units $l k 12^(n-2)/D$ the price changes only at integers $i 12^(n-2)/p$. Start at zero, process all changes at each integer together, and retain the maximum sum through the dimension limit. This includes all boundary points. Add the two end maxima for the same layout and marks, using zero on the deleted one-name end at ten. The counts at eight, ten, exceptional ten and twelve take respectively 15,414, 51,744, 16,470 and 136,851 sweeps. They give @s-even-sums.

#figure(
 table(columns:6,align:right,inset:(x:6pt,y:3pt),
  rule,table.header([Case],[None],[Merged],[Ordinary],[One of each],[Two ordinary]),mid,
  [8],[571030],[585670],[585670],[586848],[568608],
  [10],[2497712],[2538228],[2510802],[3520896],[3461596],
  [10, exceptional],[2592320],[2698368],[2671856],[3507480],[3316356],
  [12],[15193416],[15590064],[15590064],[12950832],[13248508],rule),
 caption:[Upper sums in millionths by location of the marks. The merged and ordinary columns each count one mark at the smaller singleton mass.],
) <s-even-sums>

At nine and eleven the count takes 23,892 and 71,302 sweeps respectively per table of 961 intervals, including repeated histograms. For each merged dimension pair add the smaller of the active projection sum and Eq.~#er(<s-active>) to the inactive sum. The two bounds from Eq.~#er(<s-active>), rounded up to billionths in order of increasing $G$, are $315392209,157696105$ at nine and $5570248593,3291848593$ at eleven in those units. Maximize over the two ranges of $G$ #emph[after] adding the halves.

#figure(
 table(columns:3,align:right,inset:(x:12pt,y:3pt),
  rule,table.header([Merged dimensions],[Nine],[Eleven]),mid,
  [$(1,16)$],[2.968315465],[10.417814719],
  [$(4,4)$],[2.266224525],[11.065828524],
  [$(2,12)$],[2.630882697],[10.896832831],
  [$(3,8)$],[2.500566232],[11.225798716],
  [$(4,9)$],[2.763644679],[12.418464609],
  [$(6,6)$],[2.957807377],[13.135932180],rule),
 caption:[Upper sums in nats on the whole cube, keeping the sign of the leading parity when combining the halves.],
) <s-odd-sums>

Taking the largest entries of @s-even-sums and @s-odd-sums gives the merged column in @s-bounds. The exact checks are reproduced by `python3 -IBS checks/reversals.py signs`. All estimates use the original likelihood and the actual posterior loss in each orientation. #endproof


#pagebreak(weak:true)
= The even lengths and the cost of a change in size <app-t>

At eight, ten and twelve flags one hypothetical reply can be treated on its own. With $J_0<=4$, the last inequality of Eq.~#er(<s-total>) gives
$ Delta>= H-2^(2-n) max_(s,r) sum_i cal(R)_i . $ <t-goal>
Here and below the maximum is over positive hypothetical replies. We use the same fees as @s-bounds. At twelve we must use the larger of the two bounds on the sum, even though the more detailed calculation in this appendix gives the smaller number.

#figure(
  table(columns:6, align:right, inset:(x:5.4pt,y:3pt),
   rule, table.header([Flags], [Fee], [Appendix S], [This appendix], [Bound used], [$Delta$ at least]),mid,
   [8],[.016],[.6208],[.624],[.624],[.00625],
   [10],[.022],[3.584],[3.628],[3.628],[.007828125],
   [12],[.026],[17.0248],[17.020],[17.0248],[.00937421875],rule),
  caption:[All charges are in nats. Each entry in the third and fourth columns bounds a sum over the entire cube, on its own set of replies. The deficit is per bank.],
) <t-bounds>

There are two reasons why the remaining proof cannot simply use box sizes. The law on the survivors in a box can have holes. Even on a product of independent ends, the probabilities on an end can be unequal. We will compare each end with one integer size and pay explicitly for the deviation from that size. A second estimate will retain where the actual state differs from the product. In particular a single pair of ends cannot always account for the entire error. Neither comparison changes the state or the announced information.

== A scalar inequality at the actual loss <t-scalar>

Use the notation of #link(<s-input>)[Appendix S]. Let $u$ be any nonnegative unit vector on the survivor rows, with zeros allowed. For a scalar row $(d,C,beta,alpha,s,q)$ we verify, on $r,y>=0$ and $0<=z<=y$,
$ (1-beta+alpha)y^2+(beta+C-phi(r))z^2-2C z+C-alpha+q phi(s r y^2)>=d . $ <t-scalar-plane>
Here $r,z$ are real scalars. Substitute $r=1/(D p_x)$, $y=sqrt(p_x)/u_x$, $z=g_x/u_x$, multiply by $u_x^2$ and sum. The $alpha$ terms cancel, giving
$ 1-K >= d-q F_u (s)+beta J-C norm(g-u)^2, quad
  F_u (s)=sum_(u_x>0)u_x^2 phi(frac(s,D u_x^2)) . $ <t-inequality>
At $p_x=0$ use $C-alpha>=d$ and discard the nonnegative $q$ term. At $u_x=0$ the two quadratic coefficients are nonnegative. These conventions also work if each row has its own positive multiplier in $r$ and that same multiplier in the argument defining $F_u$. The left side then uses $sum_x g_x^2 phi(r)$ in place of $K$, before any additional weighting in Eq.~#er(<s-refund>).

*Checking the unbounded domain.* The scalar rows of this appendix and the next are in millionths in the order above. In `checks/reversals/eight/scalars.cpp` put $A=1-beta+alpha>0$ and require $beta+C>1$. On a rectangle in $(y,r)$ use an upper bound for $phi(r)$ and a lower bound for $phi(s r y^2)$. With these values fixed the minimizing $y$ is $max(y_"low",z)$. Check each of the two convex quadratics on the resulting $z$ intervals at the vertex or at the nearer endpoint. If inconclusive, bisect and require both new rectangles. For $r>=24$ drop the $q$ term and bound $phi(r)$ by $phi(24)$. On the remaining domain increase the upper $y$ endpoint through $8,16,32,64$ until the tail follows by dropping the $q$ term, using the limiting value one as an upper bound on $phi(r)$ and minimizing freely over $z$.

Use monotonicity on either side of one. To enclose $phi$ on a grid of spacing $2^(-17)$ through 24, bound $e$ by its Taylor sum through degree 23 with twice the next term for the tail. Multiply outwards by bounds of degrees three and two on $exp(-2^(-17))$, in units of $10^(-17)$. Multiply by the argument and round outwards to millionths. Use zero for the lower bound past the grid. The two coordinates use a dyadic grid of step $2^(-26)$. The signed 128-bit products use at most $2 dot 10^6 dot 24 dot 64^2 dot 2^78$ for the argument numerator. For the quadratic calculations, the scaled constant before attaching the dyadic denominator has magnitude at most $6 dot 10^12$, the slopes are at most $5 dot 10^6$, and the intermediate with the squared lower endpoint and the additional slope factor is below $2^126$. Use signed overflow traps, and require full closure before the work and depth limits.

== A single scale on one end <t-ordinary>

Take a law $p$ on $d<=4$ names and $F_p$ of #link(<s-real>)[Appendix S]. In this lemma $d$ denotes a dimension. There exist an integer $1<=k<=d$, a real $1<=l<=d$ and a slope $0<=theta<=1$ such that for #emph[all] $t>0$
$ F_p (t)<=f+theta(phi(l t)-f), quad
 theta<=exp(-rho abs(ln(l/k))), quad f=.79 . $ <t-dilate>
For $l>k$ take $rho=3.04,2.62,2.475$ at $k=1,2,3$ respectively. For $l<k$ take $rho=4.14,2.92,2.60$ at $k=2,3,4$. Either sign includes equality with the slope bound one. The real center matters. For $p=(.8,.2)$ the score exceeds $.80$ at both $t=.4$ and $t=.95$. The first value rules out center one alone at this floor and the second rules out center two alone.

*Construction.* We use the following version of Eq.~#er(<s-regular>) for $0<=x<=4$ and $v>0$, defining the left side to be zero at $x=0$.
$ x phi(v/x) <= [v x+(1-v) h(x)]phi(v)+m(x)(f-phi(v)) . $ <t-basic>
In the two lists below entries are in thousandths. Use the formula to the right at a shared endpoint. Each comparison holds on the closed piece.
#align(center)[
  #set text(size:10pt)
  #table(columns:(auto,1fr), align:left, inset:(x:6pt,y:2.8pt),
   rule, [Low boundaries], [0, 100, 200, 240, 260, 270, 280],
   [Low $a$], [4560, 4100, 3700, 3500, 3450, 3356],mid,
   [Middle boundaries], [280, 284, 290, 305, 330, 420, 650, 950],
   [Middle $a$], [1773, 1793, 1840, 1920, 2020, 2100, 1870],
   [Middle $b$], [880, 880, 880, 880, 800, 650, 300],rule)
]
For a low entry use $h=1.5x$, $m=a x$. On the middle pieces use $h=1-b(1-x)^2$, $m=a(1-x)^2$. From $.95$ use $h=1$, $m=1.9(1-x)^2/x$.

Here $h(0)=0$, $h(x)>x$ on $(0,1)$ and $h<=1$. It is right continuous with no downward jump. Hence $sum_j h(l p_j)-l$ has a zero in $[1,d]$, for instance the supremum of the set where it is nonnegative. Set $x_j=l p_j$, $v=l t$ and $k=abs(\{j:x_j>=.28\})$. At least one $x_j>=1$. Summing Eq.~#er(<t-basic>) and dividing by $l$ cancels the linear term since $sum x_j=sum h(x_j)=l$. Use $theta=[1-sum_j m(x_j)/l]_+$.

Only $phi(v)<f$ can cause difficulty with the positive part. In this case let $w$ solve $phi(w)=f$ on the same side of one. Then
$ x phi(v/x)<=f[w x+(1-w) h(x)]. $
For $v<w<1$ with $x>=w$, or $v>w>1$ with $x<=w$, use Eq.~#er(<t-basic>) at $w$ and monotonicity. In the first case with $x<w$, we have $w<.461$ and $h>=1.5x$ up to this point, by the two endpoint tests on each concave piece. Use $f(w+1.5(1-w))>=1$. In the second case with $x>w$ we have $w>1.8$, $h=1$ and $f(w+(1-w)/x)>1$. Summing gives $F_p<=f$ as needed.

*The slope.* Each low entry adds $z=h$ to $l-k$ and each middle entry subtracts $z=1-h$. On these pieces write $E=h-x>=0$. The total excess $T$ of the entries above one is the sum of $h-x$ below one. If at most $N$ entries are above one, their m total is at least $1.9 T^2/(N+T)$ by Cauchy–Schwarz. Allocate $1.9 E^2/(N+E)$ to each selected entry, using monotonicity of $T/(N+T)$. For upward displacement select lows and take $N=k$. For downward displacement select middle entries and take $N=k-1$.

For each selected entry the following inequalities suffice.
$ m+frac(1.9 E^2,N+E) >= cases(
 (k+z)(1-(k/(k+z))^rho) & "up",
 (k-z)(1-(1-z/k)^rho) & "down".) $ <t-shift>
Both right sides are concave and vanish at zero. The first increases everywhere. The second increases through $.5$, since $(1+rho)(1-0.5/k)^rho>1$ by log concavity in $rho$ and the endpoints 2 and 5. All middle $z$ are at most $.5$. Their sum in the selected direction is at least $d_*=abs(l-k)$. If one of them exceeds $d_*$, monotonicity suffices. Otherwise use concavity from zero to $d_*$ separately on each entry and sum. We obtain Eq.~#er(<t-dilate>).

Divide Eq.~#er(<t-shift>) by $z$ on low pieces and by $(1-x)^2$ on middle pieces. In the former the ratio of the left side to $z$ increases with $x$, while that of the right decreases. In the latter put $q=1-x$. The extra term is $1.9(1-b q)^2/(k-1+q(1-b q))$, increasing with $x$. Use its lower endpoint and the opposite endpoint for the upper bound on the ratio on the right, by concavity. These comparisons require only integer powers after clearing denominators in $rho$.

*Verification of Eq.~#er(<t-basic>).* For small entries divide by $x$ and test
$ phi(v/x)+(a-1.5+.5v)phi(v)<=a f . $
Bound the first term by one or, above the upper endpoint $x_1$ of the x interval, by $phi(v/x_1)$. Bisect $v$ through 16. In the middle write $G$ for the left side of Eq.~#er(<t-basic>) minus its right side. On each rectangle check the four corners with allowance $2 (Delta x)^2+5 (Delta v)^2$ for the interior. Indeed $G_(x x)>=-16$ and $G_(v v)>=-40$ by differentiation, using
$ G_(x x)=(v/x)^2 frac(phi''(v/x),x)+2(a+b(1-v))phi(v)-2a f , $
$ t^2 phi''(t)>=-1, quad t phi(t)<=2, quad abs(t phi''(t))<=2,
 quad abs(phi'(t))<=3, quad abs(m-h)<=1.3, quad abs(h-x)<=1 . $
In one variable the excess over a chord of length $d$ is at most $C d^2/8$ if the second derivative is at least $-C$. Apply this in succession. Beyond 16, $m>=(1/400)$ on middle pieces and $(6+v)phi(v)<(.76-phi(v))/400$ by monotonicity and the check at 16. For the low pieces the first term is also at most $phi(v)$ there.

On $[.95,4]$ use the integral remainder of #link(<s-ordinary>)[Appendix S] with coefficient 1.9, $y in [-1/19,3/4]$, floor $.76$ and 256 integration intervals. Past 40 use $0.5 v^2 phi''(v/4)$. The file `signs/dilation.py` uses the exponential construction of #link(<s-real>)[Appendix S] on a grid of step $1/8192$ through 60, interpolating $phi$ with error at most $6/(8 dot 8192^2)$. In the upper bound of the low test an argument above 59 may be reduced to 59. The low, middle and integral calculations accept 370, 7,940 and 387 pieces, respectively. This completes the scale proof.

== How much error can sit on two ends? <t-marks>

Assume both swap probabilities are below the thresholds in @s-bounds. We need only replies with a positive unit refund somewhere. Repeat #link(<s-geometry>)[the product construction] on the #emph[original] positions, without a merger. In @t-params, $nu(1-nu)$ exceeds the P cutoff. The product on positions thus has squared error at most $nu$ by Eq.~#er(<s-overlap>). Take its local Schmidt products to form $W$. Use $x$ for singleton mass, $y$ for other nonempty admissible mass and $a,b,c,h$ for the four squared block norms of $M$. The lower bound for $a$ follows by the indicated number of updates after Eq.~#er(<s-det>), with
$ x/d_1+y<=nu, quad a>=a_0, quad delta_0<d_1 . $
#figure(
 table(columns:7,align:right,inset:(x:7pt,y:3pt),
   rule,table.header([Flags],[$nu$],[$d_1$],[$a_0$],[Updates],[Cap $f$],[Parallel $epsilon$]),mid,
   [8],[.0295],[.09],[.949],[2],[.58],[.019],
   [10],[.0396],[.121],[.929],[2],[.61],[.026],
   [12],[.0471],[.144],[.915],[3],[.60],[.021 or .020],rule),
 caption:[Parameters for the smaller swap probabilities. Here $f$ caps a pair's assigned mass in units of $nu$.],
) <t-params>

Fix two named ends $j,k$ on distinct positions. Write $m_T$ for the mass with contrasts on exactly $T$. Project both copies onto all the remaining factors of $W$. At each named end require one contrast across the two copies, and antisymmetrize. The projections commute with the swaps, and the result belongs to one nonconstant signed group. With the product directions numbered 0, the coefficients in the two antisymmetric bases are
$ psi_(0 0) psi_(i l)-psi_(i 0) psi_(0 l), quad i,l>0 . $
The two orders of each term cancel the factor $1/2$ from the normalized bases. By the reverse triangle inequality, at $m=m_(\{j,k\})$,
$ sqrt(a m)<=sqrt(L)+sqrt(m_(\{j\})m_(\{k\}))<=sqrt(L)+x/2 . $ <t-cap>
Substitution at eight and ten gives $m<=f nu$. At twelve use $x<=d_1 (nu-m)$ since this very pair occurs in $y$. At $m=.60nu$ the left side is already strictly larger than the resulting upper bound, and increases as that bound decreases. Using just $x<=.144nu$ would allow more than $.61nu$.

Keep the exact admissible pairs. Split any larger admissible set among its constituent pairs. In the first test we can ignore the cap and take any such pair. When using the cap, fill to capacity as needed. Two different saturated pairs would exceed the entire budget. Every pure set retains its role at each split, and changing a mixed term to either pure role can only increase the upper estimate below. Only ends with true dimension greater than one admit contrasts. In particular a side rounded to one can still admit a contrast.

At ten and twelve, every case left by the first test has at least seven balanced positions. To remove a singleton of mass $s$ on end $j$, take another $s$ from the mass in the same one-position sector of Eq.~#er(<s-singleton>) with a double contrast elsewhere. This is always mixed. It is available since the total of the singletons in that sector is at most a fraction $d_1<1/2$ of the sector. The sectors for different positions are disjoint. Put mass $s$ on each of two pairs joining $j$ to the two ends of another balanced position. At every orientation one takes the old pure role and the other is mixed. A pair unable to receive $s<=d_1 nu$ already exceeds $(f-d_1)nu$. At most two pairs do so since $3(f-d_1)>1$, leaving an available position. We now have a single assignment of total mass $2x+y<=nu$ to pairs throughout the cube.

In this last calculation set $y_*=2x+y$. Otherwise retain the singletons and set $y_*=x+y$. Let $o=1-a-y_*$ be the unassigned mass. With $b',c',h'$ the assigned loss-only, survivor-only and mixed masses at any split,
$ b'+c'+h'=y_*, quad b'>=b, quad c'>=c, quad h>=h'+o . $ <t-order>
The last inequality holds because all mass set aside is mixed. For any upper bound $N$ on $y_*$,
$ 4b c<=(b'+c')^2<=(N-h')^2<=N(N-h'). $

== The weighted block comparison <t-block>

At a split write $W=u⊗w$ and $p_⊥=norm(g-⟨u,g⟩u)^2<=c+h$. We need only positive refunds. Put $r=J+p_⊥$. Then
$ norm(g-u)^2=p_⊥+(1-sqrt(1-r))^2, quad r<=H+1-a_0 $
by nonnegativity and $J<H$. At eight and ten the last square is at most $epsilon r$ by $r/(2-r)^2<=epsilon$ throughout this range. At twelve, $r<=.111$ and also $r<=H+nu+o=.0731+o$, so
$ (1-sqrt(1-r))^2<=r^2/(1.94)^2<=.020 r+.030 o . $
Use $r<=.0731+o$ in one factor and $r<=.111$ in the term with $o$. The ordinary twelve-flag comparison uses $.021 r+.035 o$. Write $eta$ for the coefficient of $o$, zero at eight and ten.

At a scalar row put $T=beta-epsilon C>0$, $Gamma=(1+epsilon)C$. The last two terms in Eq.~#er(<t-inequality>) are at least $T J-Gamma p_⊥-eta C o$. To bound the first two together consider
$ D_0 = mat(sqrt(T a),sqrt(T b); sqrt((T+Gamma)c),sqrt((T+Gamma)h)). $
For each block of M its operator norm is at most its Frobenius norm. Apply the triangle inequality separately in the two orthogonal output spaces, to the components of $z$ along $w$ and off $w$. This bounds $T norm(g)^2+Gamma p_⊥$ by the larger squared singular value of $D_0$. The same argument with $T=1,Gamma=0$ proves the unweighted estimate used in Appendix S.

The squared singular values have sum $T+Gamma(c+h)$ and product $T(T+Gamma)(sqrt(a h)-sqrt(b c))^2$. Given an upper bound $k$ on the larger one, put $omega=frac(T(T+Gamma),k)$. Bounding the smaller one below by the product divided by $k$ gives
$ T J-Gamma p_⊥>=omega(sqrt(a h)-sqrt(b c))^2-Gamma(c+h). $ <t-gram>
At eight and ten use $k=T+Gamma(1-a_0)$. Choose $0<delta<1$ with $X=(1-delta)a_0 omega-Gamma>=0$. Young's inequality on the cross term and Eq.~#er(<t-order>) give
$ beta J-C norm(g-u)^2 >= X h'-Gamma c'-omega(1/delta-1)b c . $ <t-paid>

== Retaining the discarded mass at twelve <t-twelve>

Here the trace alone costs too much. Let $N<=nu$ be the upper bound on $y_*$ used by the table. Use the following two choices.
#align(center)[
 #table(columns:6,align:right,inset:(x:8pt,y:3pt),
 rule,table.header([Table],[$epsilon$],[$eta$],[$N_*$],[$A_0$],[$B_0$]),mid,
 [Ordinary],[.021],[.035],[$nu$],[.8679],[.952],
 [Sharper],[.020],[.030],[$N$],[.915],[$1-N$],rule)
]

Take $k=T+Gamma N_*$. Require $2k>=T+.085Gamma$ and $(.915-N_*)omega>=Gamma$. For $Gamma=0$ use the trace. Otherwise the characteristic polynomial for the squared singular values at $k$, divided by $k$, is
$ Gamma(N_*-c-h)+omega(sqrt(a h)-sqrt(b c))^2
 &>= Gamma(N_*-c)-frac(Gamma omega b c,.915omega-Gamma) \
 &>=0 . $
Minimize in $sqrt(h)$ at fixed $a>=.915$ for the first inequality. For the second, $b+c<=N_*$ and $.915omega-Gamma>=N_* omega$. As $k$ is at least half the trace this puts $k$ at or above the larger root. Thus Eq.~#er(<t-gram>) applies.

Require $(1-delta) A_0 omega-Gamma>=eta C$. After Young's inequality use $h>=h'+o$ in the #emph[entire] term $[(1-delta)a omega-Gamma]h$. Replacing $h$ separately in $-Gamma h$ could give the wrong sign. Now
$ a(h'+o)=(1-y_*)h'+(a-h')o>=B_0 h'+A_0 o . $
Ordinarily $a-h'>=.915-nu$. In the sharper comparison $a-h'=1-y_*-o-h'>=1-nu-h>.915$, by Eq.~#er(<s-det>). This pays $eta C o$ and proves Eq.~#er(<t-paid>) with $X=(1-delta)B_0 omega-Gamma>=0$.

== The three roles and their common bound <t-three>

Put $A=H-d+q F_u (s)$ and $Z=omega(1/delta-1)N^2/4$. With weights $c'/N, 1-(c'+h')/N,h'/N$ on survivor, loss and mixed respectively, the following three values bound $H+K-1$ by affine interpolation.
$ S=A+Z+Gamma N, quad L'=A+Z, quad X'=A-X N . $ <t-plane>
This follows from Eqs.~#er(<t-inequality>) and~#er(<t-paid>) with $4b c<=N(N-h')$. We have $S>=L'>=X'$. The symbol $L'$ is a price, distinct from the signed swap probability $L$. Any unused fraction gets the loss role. In the sharper twelve-flag tables replace each value $V$ by $H+1.012(V-H)+.000072$ for scalar rows only. Indeed
$ ln K<=-(1-K)-(1-K)^2/2<=-1.012(1-K)+0.012^2/2 . $
In the ordinary calculation use $ln K<=K-1$. We can also use the direct $J$ and true volume bounds of Eq.~#er(<s-volume>) on $-ln K$, with $C=q=0$ and $(d,beta)=(0,1)$ or $(v-1-ln v,v)$ respectively. Use no logarithm correction on these rows.

At any fixed orientation the estimate uses one convex combination of affine bounds #emph[before] taking the positive part. This gives a convex upper bound on the refund as a function of the common mass assignment. It also covers a zero refund, including on every null cell. Minimizing separately at the vertices and interpolating those minima would have no such justification.

*First test.* Take $N=nu$. Use the budget $x/d_1+y<=nu$ and add a neutral coordinate for any slack. A singleton uses the interpolated price $d_1 S+(1-d_1)L'$ on the survivor side and $L'$ on the other. The vertices are neutral, a singleton, or a full pair. The upper estimates allow this replacement of all terms involving more than two ends because a mixed role is the least expensive.

*Second test at eight.* Cap each pair at fraction $.58$ of the normalized budget. At a vertex there is a single neutral or singleton choice, or one pair at $.58$ and a distinct pair, singleton or neutral at $.42$. Two unsaturated positive coordinates could exchange weight and two saturated pairs would exceed one. Use the actual roles on all 256 orientations.

*Second test at ten and twelve.* After redistributing the singletons put $Y=frac(y_*,nu)$. For a whole-range table take $N=nu$, cap each pair at fraction $f$ from @t-params, and retain a neutral remainder. Check neutral, one pair at $f$ with neutral remainder, and ordered distinct pairs with fractions $f,1-f$. For a table on $Y in [l,b]$ wholly on one side of $f$, take $N=b nu$. At fixed Y the vertices have $min(Y,f)$ on one pair and $(Y-f)_+$ on the second. For the corresponding two roles $P,Q$ in Eq.~#er(<t-plane>) use
$ frac(min(Y,f)P+(Y-f)_+ Q+(b-Y)L',b) . $ <t-vertices>
Use the larger value at the two endpoints of the interval. The expression is affine there. This includes zero even if a second pair is needed only for indexing. In all three tests the two marks may share a position or a named end.

== One assignment of sizes throughout the cube <t-intervals>

For each end apply Eq.~#er(<t-dilate>) to the squared amplitudes of its factor of $W$. Fix all the choices at once. A position has a four-digit code $a b c d$, giving its true side sizes $a,b$ in increasing order and their corresponding integers $c,d$. With $1<=c<=a$ and $1<=d<=b$, there are ten codes. For example $2322$ still has two distinct orientations. Call a sorted multiset of codes a layout.

At a split set $m$ equal to the product of the chosen survivor integers. Write $p_+,p_-$ for the sums of the positive changes $ln(l/k)$ and the magnitudes of the negative changes on the survivor side, and $xi=p_+-p_-$. Conditional on the other names the comparison is affine with nonnegative slope, at the same floor for every end. Iterate as in Eq.~#er(<s-window>) to get
$ F_u (s)<=.79+exp(-rho_+ p_+-rho_- p_-)
 [phi(s m e^xi/D)-.79]_+ . $ <t-window>
Use $rho_+=2.475,rho_-=2.60$, allowing increases to 2.62 in the absence of 1413 and 2.92 in the absence of 1414 respectively. Use the stronger exponents only on a collection of layouts where they apply throughout. This inequality permits movement of the product of sizes. Even on a single fixed orientation, paying only for the net movement can be too generous when the changes have opposite signs.

#figure(
 table(columns:6,align:right,inset:(x:6pt,y:3pt),
  rule, table.header([Flags],[Omit $B_i<=$],[Cap $B_i$],[$m$ range],[First keys],[Scalar rows]),mid,
  [8],[1152],[1536],[$[768,3456]$],[24],[172],
  [10],[6912],[10368],[$[4096,23328]$],[44],[309],
  [12],[46656],[62208],[$[24576,147456]$],[49],[328],rule),
 caption:[Keys for the finite comparison. Larger and smaller integer products are moved to the nearest endpoint of the listed range.],
) <t-ranges>

The omission in @t-ranges follows from Eq.~#er(<s-volume>) at unit multiplier. Each upper cap on $B_i$ is above $D$, and the volume charge there is just $J$. Each listed interval $[l,r]$ satisfies $s l<D<s r$ for #emph[every] scalar scale. Below it replace $m$ by $l$ and $xi$ by $max(0,xi+ln(m/l))$. Above it replace $m$ by $r$ and $xi$ by $min(0,xi+ln(m/r))$. The new argument of $phi$ either stays the same or moves toward one without crossing it. The net shift keeps its sign or becomes zero and needs no greater attenuation. This is one replacement for the entire mixture of rows. At the two endpoints of the listed range use the net shift alone. Check the first keys by multiplying all possible size pairs $(d,k)$ with $1<=k<=d<=4$ one at a time, then performing the omissions and replacements.

At ten and twelve some layouts distinguish individual ends whose upward change reaches .04. Only ends with $k$ strictly below the true side size are eligible. If the current orientation selects $a$ eligible and $b$ distinguished ends, then $p_+>=.04 b$. At $b=0$ we have $xi<=.04a$. In both cases
$ rho_+ p_++rho_- p_- >=rho_"sign" abs(xi)
 +(rho_++rho_-)max(0,.04 b-max(0,xi)), $ <t-change>
where the first coefficient uses the direction of $xi$. This follows by cancelling $min(p_+,p_-)$ before using the net change. Use the same set of distinguished ends for every orientation. Enumerate every eligible bit pattern. At twelve sort the two-bit codes #emph[together] within runs of equal axes. Simultaneously permuting the marks preserves the sum. At unclassified layouts drop the extra term and allow the full shift range.

*Reproducing the bounds.* The data files named `rates`, `prices` and `angles` followed by the length are in `checks/reversals` under `eight`, `ten` and `twelve`. The last set of intervals at twelve is compressed losslessly. Each price row is keyed by the two sizes and, where applicable, the two shift counts. It contains nonnegative upper costs in billionths. The first tables contain the three roles of Eq.~#er(<t-plane>). In the later ones use the nine ordered roles of Eq.~#er(<t-vertices>) at ten and twelve. At eight also allow the second role to be a surviving singleton and include the single surviving singleton by itself.

For each key the interval file covers positive and negative shifts separately. The right endpoints for $abs(xi)$ have unit $2^(-16)$ at eight and $1/(25 dot 2^16)$ at ten and twelve. Closed intervals cover through four on each unbounded side with a repeated endpoint for the tail. In Eq.~#er(<t-window>) the tail costs at most $.79002$ since $.21 exp(-4 dot 2.475)<.00002$. When $b=0$ in Eq.~#er(<t-change>) the positive side ends at $.04a$, including a single point for $a=0$. Use the maximum of $phi$ on its argument interval by monotonicity toward one. Minimize the exponent cost over the interval, including the positive bend at $.04b$. To enclose exponentials on $[-256,4]$ divide by 512, use a degree 30 Horner evaluation with outward rounding in units of $2^(-96)$ and one extra unit for the tail, then square outwards nine times. Twice the first omitted term at absolute argument $1/2$ is below one unit.

A recipe lists the zero-based scalar index, $100delta$, the value 50 specifying the symmetric product bound on $b c$, and the positive weight in billionths. The indices $-1,-2$ denote $J$ alone and the volume estimate. In the latter replace $v-1-ln v$ by $sum_(j=2)^60 (1-v)^j/j$. Each recipe must have total weight one. Check a single mixture at #emph[all] required roles on its interval, with the same real shift used in every constituent. When the assigned fraction is subdivided, require the entire closed unit interval, with a breakpoint at the pair cap. The whole-range convention has a separate vertex check. At twelve only the 29 designated groups apply the sharper estimates.

== What the enumeration covers <t-count>

The driver checks exact agreement between first-test omissions and second-test inputs. Keep overlapping pairs. The largest second sum at ten uses one 2322 and nine 2323 positions, the second end of the first distinguished and $Y in [.90,1]$. The pairs share an end at this maximum and also at twelve.

#figure(
  table(columns:(1fr,auto,auto,auto),align:(left,right,right,right),inset:(x:7pt,y:3.2pt),
    rule,table.header([Calculation],[Eight],[Ten],[Twelve]),mid,
    [Scalar leaves],[31,041,796],[62,989,853],[64,290,336],
    [Size and shift keys],[108],[1,250],[5,346],
    [Shift intervals],[3,358],[30,364],[192,371],
    [Weighted terms],[5,437],[48,268],[367,665],mid,
    [Layouts],[24,310],[92,378],[293,930],
    [Second test],[46],[113],[561],
    [First bound on passes],[.623060187],[3.625883548],[17.019703016],
    [Largest second sum],[.622516540],[3.626997273],[17.013274762],rule),
  caption:[Counts over complete domains. The first bound can include the sum of the largest price at each orientation without fixing marks, when even that upper estimate suffices.],
) <t-results>

Assign each mark its role by membership in the selected sides. Sum the entries over the cube in integers. At twelve the first pass groups equal axes. Among $binom(r,h)$ choices with $h$ high, a specified end is selected with frequency $s/r$, where $s=h$ or $r-h$ according to its side. Multiply frequencies across runs. For distinct positions in one run use $frac(s_1 (s_2-I),r(r-1))$, where $I$ indicates equal sides. Treat nonselection likewise. Check divisibility after multiplying by the full multiplicity.

At twelve 532 of the 561 layouts need no displacement bits. The other 29 have 130 canonical patterns or 1,526 assignments with the splits by $Y$. For each pair, retain the positions already used and the first two unused positions per run of equal codes and bits. The others are equivalent by permutation. All sums satisfy @t-bounds, proving the even cases by Eq.~#er(<t-goal>) even for $J_0<=4$ with more labels. #endproof


#pagebreak(weak:true)
= Four answers at nine and eleven flags <app-u>

Why do we need several replies together? Take uniform independent crossing pairs on balanced cuts and use those cuts at every answer. Use two parities of the surviving sides, one on positions 1 and 2, the other on 3 and 4. Report this pair of bits with probability $1-3/65536$, each other pair with probability $1/65536$. Thus $J_0=4(1-3/65536)$. All four answers occur in every orientation. The loss already determines the sides, so the yield is $frac(n ln 6,2)$.

With $j$ high survivors put $v_j=frac(3^j 2^(n-j),D)$. At $lambda_x=lambda>0$, Eq.~#er(<s-refund>) gives $K=phi(lambda v_j)$ exactly. With fee $h+ln lambda$, replacing every $t_i$ by its answer maximum on the refund side bounds $Delta$ below by
$ h+1-lambda+ln lambda-sum_j c_j [h+ln phi(lambda v_j)]_+, quad c_j=J_0 2^(-n)binom(n,j). $
For any $0<=w_j<=c_j$ with $sum w_j=sum w_j v_j=1$, this estimate is at most $-sum w_j ln v_j$. Use $w_j$ in the deduction and drop the positive part. Both free parameters then cancel. At nine solve the two equations on $j=4,5$. At eleven take $w_6=c_6$ and solve for $w_5,w_7$. The resulting ceilings are below $.00390$ and $.00828$ respectively, insufficient even for the exact product. Here $sum_s t_i=1$ at every orientation. This need not hold at fixed orientation with different cuts.

== What a single reply has to pay <u-contract>

Use the notation of #link(<app-s>)[Appendix S] and its physical hypotheses. Here we require four or fewer first answers, allowing an arbitrary joint input and any joint stochastic reply, including both cut shapes. To conclude it will suffice to show, for every hypothetical reply of positive weight, that
$ sum_i (H t_i-G_i)<=R+frac(1,D) sum_x b_s (x) f(x) $ <u-target>
for one of the following choices, or a convex combination of them. The same mixture must be used throughout the reply. We call $R$ the residual. It is distinct from the per-orientation refund $cal(R)_i$.
#align(center)[
 #table(columns:6,align:right,inset:(x:10pt,y:3pt),
  rule,table.header([Flags],[Fee $H$],[$C$],[$R_B$],[$Z_A$],[$Z_B$]),mid,
  [9],[.035],[3.269],[.058641],[.03562],[.03562],
  [11],[.036],[13.400],[6.983769],[.03666],[.020],rule)
]

Choice C uses residual $C$ and $f=0$, with no restriction on cuts. For the other two choices use true balanced cuts at every position. Let $k=(n+1)/2$, counting highs in the entire survivor word.
- For A use $R_A=0$ and charge $Z_A$ on words with exactly $k$ highs.
- For B use $R_B$ and charge $Z_B$ on words with exactly $k$ highs #emph[outside] one chosen position, allowing four names there by omitting one specified high name.
- In both choices use $f=-c$ at exactly $k-1$ true highs and $f=-c'$ at fewer, with $(c,c')=(.04548,.46)$ at nine and $(.06675,.50)$ at eleven. Use zero on all other words.

The charges on the positive and negative regions are disjoint. For a credit $c$ use $lambda_x=lambda=1-c$ in Eqs.~#er(<s-refund>) and~#er(<s-volume>). With $v=B_i/D$ the inequality $(1-c)v-1-ln v>=H$ gives $H t_i-G_i+c B_i^*<=0$, where $B_i^*=D^(-1)sum_(x in cal(B)_i)b_s (x)$. This holds at $v=2592/D,15552/D$ respectively, and with $c'$ at $1728/D,10368/D$ and below. These are inequalities on whole boxes, even when the likelihood vanishes. For a positive fraction $tau$ of A or B, the remaining ordinary contribution to the residual is $(1-tau)C$. We may omit any part of a positive charge when proving an upper bound. With a nonnegative price on a box, a positive contribution after payment requires a positive #emph[unit] refund, so $J<H$.

On each reply satisfying either of the two thresholds in @s-bounds, the sum of unit refunds is at most $2.968315465$ or $13.211688369$ respectively. These fit C at the corresponding length. Use C as well when every unit refund is zero. It remains to treat
$ n=9 quad &P<.0535, quad L<.0315, \
  n=11 quad &P<.039, quad L<.0245, $
with a positive unit refund somewhere. We will use the whole-reply bound of Eq.~#er(<u-target>) to prove the physical assertion in #link(<app-v>)[Appendix V].

== The product with no singleton terms <u-stationary>

Here take a closest unit product $W$ on the $2n$ #emph[individual] endpoint registers. Put $a=abs(⟨W,psi⟩)^2$, $e=1-a$. Use nonnegative factors by taking absolute values. Every singleton contrast of $psi$ about $W$ vanishes. Indeed the contraction on all other factors is parallel to the remaining maximizing factor. This argument uses optimality over real unit factors and includes zero coordinates.

We first show $e<.112$. Use Eq.~#er(<s-overlap>) over whole positions with $nu=.057$, since $nu(1-nu)>.0535$. Form a candidate product as in #link(<s-geometry>)[Appendix S] by taking the top Schmidt products of those factors. Its squared overlap $a_*$ satisfies $a_*>.55$ at a positive unit refund, by $1-(2sqrt(nu)+sqrt(H))^2>.55$. Its pure masses sum to at most $nu$. The determinant bound in Eq.~#er(<s-det>) therefore gives
$ a_* (.943-a_*) <= (sqrt(H)+nu/2)^2<=(.190+0.057/2)^2 . $
The left side exceeds the last value throughout $[.55,.888]$ by concavity and both endpoints. Thus $a>=a_*>.888$.

Now use the exact contrast masses about $W$. Redistribute each nonempty admissible set uniformly over all its constituent pairs. Each inadmissible set is always mixed. Distribute it uniformly over #emph[all] pairs of ends at distinct positions, even allowing fictitious marks on one-name sides. At each split let $b',c',h'$ be the assigned masses on losses only, survivors only and both. They sum to $e$. The distribution is common to all splits.

Group each pair with the one obtained by reversing #emph[both] of its marked ends at the same positions. These two pairs correspond to the same signed parity. The assigned mass of any group satisfies
$ m_"group"<=e/6+frac(5L,6a). $ <u-cap>
Indeed let $s_2,s_3$ be the mass on admissible sets of size two and three containing a pair from the group. In two copies require exactly one contrast at each of the indicated ends across the copies, and no other contrasts. Since singleton terms vanish, only the two orders of the full set and the vacuum occur. Each even sign choice has mass $2 a m_T/2^(abs(T)-1)$ on this sector, by the normalized symmetric and antisymmetric combinations. Use negative signs just at the two chosen ends. The sectors are orthogonal and commute with every endpoint swap. Thus $a(s_2+s_3/2)<=L$. Redistribution sends $s_2+s_3/3$ to the group. Every remaining admissible set gives at most a sixth of its mass, and an inadmissible set gives the fraction $1/(n(n-1))$. This proves Eq.~#er(<u-cap>).

For $e in [l,h]$ use cap $f_*e$ per group, with
$ f_*=max{1/2,min{1,1/6+frac(5 L_"cut",6 l(1-l))}}, $ <u-fraction>
using $f_*=1$ at $l=0$. Here $L_"cut"$ is the strict upper threshold from @s-bounds. At fixed $e$ the vertices put $f_* e$ and $(1-f_*)e$ on a pair in each of two distinct groups. A split within a group, or two unsaturated occupied groups, would allow a two-sided variation. We include the case of zero second weight and permit any ordered indices of distinct groups when $e=0$.

== Paying for mixed terms without a loss on a marked pair <u-cubic>

Write $W=u⊗w$ in the split and put $p_⊥=norm(g-⟨u,g⟩u)^2$. For $r>=1$ and $0<k_b<=1$, $k_c>0$ set
$ Z=1+k_b, quad C_*=r+k_c, quad
  v=min{frac(C_*,3), min_(i,j>=2","i+j<=n)frac(i(i-1)C_*+j(j-1)Z,(i+j)(i+j-1))}. $
If $3e r<=1$ and
$ e r t (Z+t)(C_*-v)<=(a k_b+t)(k_c+t)(v+t) quad "for all" t>=0, $ <u-cubic-test>
then
$ J-(r-1)p_⊥>=h'-(r-1+k_c)c'-k_b b' . $ <u-norm>

To prove it, suppose $e>0$, the zero case being immediate. Resolve both sides of $M$ into zero, one and at least two contrasts. The blocks joining zero and one vanish. With $0<=t<=a/e$ use the array
$ mat(1-t e/a, "–", Z+t; "–", t, Z/3+t; C_*+t, v+t, v+t). $ <u-array>
The sum of block squared Frobenius norms weighted by these entries is at most $a+Z b'+C_* c'$. The $t$ terms cancel. On a mixed admissible set with $i$ survivor contrasts and $j$ loss contrasts the redistribution gives coefficient
$ frac(i(i-1)C_*+j(j-1)Z,(i+j)(i+j-1)). $
It is zero for $i=j=1$, at least $Z/3$ when $i=1,j>=2$, and at least $v$ when $i>=2,j>=1$. An inadmissible set gives $(Z+C_*)/4$, at least $Z/3$ since $Z<=3C_*$ and at least $v$ since $v<=(Z+C_*)/6$.

Let the loss vector $z$ have squared column masses $1-x-y,x,y$. Choose $t$ so
$ x+frac(k_b+t/a,Z+t)y=frac(e t,a). $ <u-t>
The difference changes weakly from nonnegative to nonpositive over the allowed interval. In each block row use the triangle inequality and then Cauchy–Schwarz with the weights in Eq.~#er(<u-array>). The sum of column masses divided by their coefficients must be at most $1,1/r,1/r$ in the successive rows, omitting absent blocks. This suffices to bound $norm(g)^2+(r-1)p_⊥$ by $a+Z b'+C_* c'$.

The first comparison is Eq.~#er(<u-t>). For zero first coefficient, $x+y=1$ and the remaining term suffices. At $t=0$ we have $x=y=0$, so omit the zero-weight block. For $t>0$, Eq.~#er(<u-t>) gives
$ x+y<=Y_*:=frac(e t (Z+t),a k_b+t), $
because the coefficient of $y$ in that equation is at most one. In the second row the linear expression is largest at one of the two intercepts of the segment, enlarging it if necessary past $x+y=1$. The tests reduce to $e r<=a$ and $r Y_*<=Z/3+t$. Both follow from $3 e r<=1$. In the last row it suffices to use $x+y<=Y_*$, giving $r Y_* (C_*-v)<=(k_c+t)(v+t)$. This is Eq.~#er(<u-cubic-test>) and proves Eq.~#er(<u-norm>).

Check the cubic at the upper endpoint of each error interval. Both sides then change favorably at smaller errors. After subtraction it is $t^3+A t^2+B t+C$ with $A,C>0$ in the data. If $B<0$, test the minimum by
$ 2A^3-9A B+27C>=2(A^2-3B)^(3/2), $
checking the sign before squaring. This follows by substituting the positive root of the derivative.

== An interval with no table of sizes <u-large>

For $.064<=e<=.112$ take $r=1,k_b=k_c=.060$ in Eq.~#er(<u-norm>). The cubic check passes even at .112. Write $T(p)=[H+.060e-1.060e p]_+$ at mixed fraction $p$. For a vertex with two marked pairs, each mixed indicator is a fair bit unchanged on reversing all survivors. The two indicators are independent or complementary, since the signed groups differ.

In each pair of opposite orientations the smaller true box cannot refund. With all balanced cuts its high count is at most $(n-1)/2$. A singleton cut makes the product of the two volumes at most $4 dot 6^(n-1)$. Thus the smaller volume is at most 2,592 or 15,552, respectively, and Eq.~#er(<s-volume>) applies. Use $T$ on the larger member fixed in advance. Its sum is convex in the assignment and the two possible vertex bounds are
$ 2^(n-3)[T(0)+T(f_*)+T(1-f_*)+T(1)], quad
  2^(n-2)[T(f_*)+T(1-f_*)] . $
Use Eq.~#er(<u-fraction>) at $l=.064$. Both expressions are convex in $e$ and fit C at the endpoints. The first gives $132273/40625$ and $41344/3125$ at .064, respectively, and the second is smaller. At .112 the first gives $8344/3125$ and $34176/3125$ and the second vanishes.

== The same integer in two comparisons <u-sizes>

We need two bounds like Eq.~#er(<t-dilate>) #emph[at the same integer]. Choose the integer once on each squared factor of $W$. At either floor there is a single real size $l$ and a single slope $theta$ for all arguments. These two parameters may differ between floors. For a side with $d<=4$ names, the following choices of $rho$ work.
#align(center)[
 #table(columns:6,align:right,inset:(x:6pt,y:3pt),
   rule,table.header([Floor],[$l>k=1$],[$l>k>=2$],[$l<k=2$],[$l<k=3$],[$l<k=4$]),mid,
   [.79],[3.04],[2.475],[3.20],[2.92],[2.60],
   [.72],[0],[0],[3],[2.18],[1.90],rule)
]
For sorted probabilities $p_1<=dots<=p_d$ on three names the choices also satisfy
$ k=2 quad &==> quad p_1<=.15625, quad p_2>=.104167, quad F_p (t)<=1-.704p_1, \
  k=3 quad &==> quad p_1>=.104167. $ <u-dropped>
The $k=3$ downward rate at $.72$ can be increased to three on three-name sides except for factors inside
$ .12<=p_1<=.145, quad .37<=p_2,p_3<=.51 . $ <u-exceptions>

*Regular vectors.* Take the last $k$ entries as high when $.64<=k p_j<=1.37$ there, the lows satisfy $k p_j<=.16$ and the total low probability is at most .15. Use Eq.~#er(<t-basic>) with $x=l p_j$, $v=l t$. For high entries put $w=(1-x)^2/x$, $h=1-.30w$, $m=a w$. With successive endpoints $.575,.65,.78,.95,1.25,1.66$ use $a=.97,1.12,1.26,1.43,1.59$ in order. On low entries through .20 take $h=1.15x$, $m=3x$, except at floor .79 and $k=1$ where $m=3.5x$.

These bounds on x hold throughout $max(1,.90 k)<=l<=min(d,1.21 k)$. At the lower endpoint each high gives $h>=.90$ when $k>1$. At $k=1,l=1$ the high gives $h>=x$. At the upper endpoint either $l=d=k$ and $h<=1$, or $sum h<=k+1.15 l dot .15<=l$. Thus $sum h=l$ somewhere by continuity. On each high piece $m<=.42$ by the endpoint maxima of $w$. So $sum m/l<1$ by $0.42/0.90+3 dot .15$ or $.42+3.5 dot .15$. Use $theta=1-sum m/l$. On upward motion the lows pay at least $rho(l-k)$ and on downward motion the highs pay at least $3.2(k-l)$. Use $1-z^rho<=rho(1-z)$ on $[0,1]$ for $rho>=1$. A downward shift cannot occur at $k=1$. The .72 comparison gives $1-theta>=3p_1$ at $d=3,k=2$, sufficient for Eq.~#er(<u-dropped>).

Here are details for checking Eq.~#er(<t-basic>) on this region. For highs it suffices to use the lower floor. With $z=1-1/x$, divide the error by $w$ and check
$ R(v,z)+(a+.30(1-v))phi(v)-.72 a<=0, \
 R(v,z)=v^2 integral_0^1 (1-t)phi''(v(1-t z)) dif t . $
Use the continuous value at $x=1$. For $X$ the larger of one and the upper x endpoint, $R_(z z)>=-5X^4$ by $-4v^4 frac(exp(1-v/X),12)$. In $R_(v v)$ the integrand is $(1-t)(s^3-8s^2+14s-4)exp(1-s)$ at $s=v(1-t z)$, giving a lower bound $-(32/e+4e)/2> -12$ on that integral, with $e$ here Euler's number. For the full error use lower bounds $-28,-5X^4$ in the two coordinates $v,z$. Above $v=24$ use the decreasing bounds $v^2 frac(phi(v/X),2)$ on R and $(a+.30)phi(v)$ on the positive term.

For lows divide by $x$ and bound $phi(v/x)$ by one through $.20$ and by $phi(5v)$ above. Write $a=m/x$. The remaining expression is $(a-1.15+.15v)phi(v)-f a$. Use lower curvature bounds $-18$ and $-168$ respectively on the sum, and use one for the first term with the decreasing bound on the rest above six. For all interpolations use the chord allowance in #link(<t-ordinary>)[Appendix T]. The checks of the regular region cover 1,099 terminal cells.

*All remaining vectors.* Use `scales/check.py` in `checks/reversals` and the three files `prof2.txt` through `prof4.txt`. Start at the full cube in each dimension, in units of a millionth. Tighten the bounds using the order, the sum, and the fact that an entry is at most the remaining mass after preceding lower bounds divided by the number of entries left. Round that upper endpoint up and iterate to stability. Skip empty cells and regular cells, bounding the low total by both the sum of low uppers and one minus the sum of high lowers. A dot bisects the longest side at the lower integer midpoint, taking the last side on ties, with the midpoint included in both halves. Visit the lower half first. Other lines give the unscaled $k$ and two pairs $(l,theta)$ in millionths, floor .79 first. Verify the slope bounds by integer powers and require the stated three-name conditions, including Eq.~#er(<u-exceptions>) for each exception to rate three.

After tightening, drop the order and retain individual bounds and the sum. As in #link(<s-ordinary>)[Appendix S] it suffices to maximize on vectors with all free coordinates equal. Compare each resulting profile with both affine bounds at once and, for $d=3,k=2$, the additional upper bound with the #emph[largest] omitted probability in the cell. The inequality $-1<=v^2 phi''(v)<=2$ gives a chord allowance $3(b-a)^2/(8a^2)$ on a scale interval $[a,b]$ for the error against each bound. It applies separately to each vector, even if the maximizers at the endpoints differ. Outside $[2^(-17),12]$ use $12t$ on the left and $phi(12)$ on the right, since the tabulated slopes are at most .9997. Among 4,989 boxes with tabulated profiles, 140 give $d=3,k=2$ and 469 give $d=k=3$. The latter all satisfy the lower bound of Eq.~#er(<u-dropped>).

For the enclosures, `scales/bounds.py` uses units of $2^(-94)$. Enclose $exp(1-v)$ using integer steps and multiples of $1/256$ by positive series through degree 32 with twice the last term divided by 33 for the tail, inversion and outward products. The remaining negative argument has magnitude below $1/256$. Truncate its magnitude down to the grid of $2^(-94)$, use the alternating series through degree nine, flooring each new magnitude, and allow 20 units on either side. The truncated argument costs at most one unit, the tail at most one and each of the eight subsequent terms less than two units by the recurrence. From 64 use 32 units as an upper bound for the exponential and 2,048 for $phi$, by monotonicity and $2^94(3/8)^63<32$.

== Why several exceptional factors can be easier <u-groups>

For a product of selected factors, draw a name independently from each squared factor and put $X=product_j k_j p_(j,x_j)$. At $y=s m/D$, with $m=product_j k_j$, we have $F_u (s)=bb(E)phi(y/X)$. When no selected four-name side uses integer three or four,
$ F_u (s)<=.72+0.732/y^3 . $ <u-three>
The requirement of a common integer is significant. At $p=frac((7,25,25),57)$, $t=.27$ rules out $k<=2$ at the upper floor and upward rate 2.475. At $t=.60$, integer three then rules out even rate 2.5 downward at the lower floor. These two scalar tests in `scales/check.py` use the stationary points of Eq.~#er(<s-window>) with the corresponding directional rates and floors.

For a product of $j$ exceptional ternary factors of Eq.~#er(<u-exceptions>) let $F_j (y)=bb(E)phi(y/X)$, with $k=3$ and $F_0=phi$. We verify
$ F_j (y)<=.72+0.732/y^3 quad (0<=j<4), quad
  F_4 (y)<=.72+.343[phi(.70y)-.72]. $ <u-four>
Partition the exceptional sides into quadruples and a remainder. Each quadruple acts as one factor of relative scale .70 and slope $.343=.70^3$. On the other nonexceptional factors used in Eq.~#er(<u-three>) the .72 slope is at most $(l/k)^3$, even for upward movement. Apply all these affine comparisons first, conditional on the remainder. At net relative scale A the product slope is at most $A^3$. The remaining excess above .72 costs at most $0.732/(A y)^3$ by Eq.~#er(<u-four>). This proves Eq.~#er(<u-three>).

To check Eq.~#er(<u-four>), take $1/16<=y<=32$ with 256 equal intervals per octave. Below this range use $F_j<=3y$ by $bb(E)(1/X)=1$. Above it $X<=1.53^j$ gives $F_j<=phi(32/1.53^j)<.1$. To add a factor, evaluate
$ sum_i p_i F_(j-1) (y/(3p_i)) $
on the probability grid of step $1/200$ in Eq.~#er(<u-exceptions>), retaining the sum. Rounding the coordinates to neighboring grid points can be coupled to preserve the sum and their means. Indeed every vertex of the corresponding small cell cut by the sum constraint has at most one free coordinate and that one is also on the grid. For each fixed preceding product the separate second derivatives in $p_i$ are at least $-1/p_i$ by $v^2 phi''(v)>=-1$. The variance bound for rounding thus costs at most
$ frac(frac(1,0.12)+frac(2,0.37),8 dot 200^2). $
Use the preceding upper table independently at each of the three arguments. Interpolate on $[a,b]$ with allowance $(b-a)^2/(8a^2)$. At $j=1$ use $phi$ directly. In testing the full errors in Eq.~#er(<u-four>) the lower curvature bounds are $-a^(-2)-8.784a^(-5)$ for $j<4$ and $-2/a^2$ for four. The first tests may start at one. The remaining certified margins, rounded down in millionths for $j=0,1,2,3,4$, are 20,594, 97, 5,974, 19,380 and 10,408.

== The costs on $0<=e<=.064$ <u-small>

Use the real scalar comparison of Eq.~#er(<t-scalar-plane>) at exactly the six coefficients in each input row. Write $u$ for the survivor factor of $W$. At a positive target the upper charge before taking a positive part will have the form
$ A-beta J+C_0 norm(g-u)^2 . $ <u-plane>
After taking a positive part we can use $t_i<=1$. At unit multiplier take $A=H-d+q F_u (s)$ and $C_0=C$ of that row by Eq.~#er(<t-inequality>). We can also use $J$ alone, or the volume estimate, as at the even lengths.

In the full 2323 layout option A charges the complete boxes of rounded size 3,888 or 23,328 respectively. With one 2322 and the other positions 2323, option B charges the words of the same rounded sizes using just the two largest probabilities on the selected end of the 2322. Both orientations of this axis contribute. The three-name side can therefore receive a positive charge on two names and zero on a third. For a fraction $tau$ of a signed option set $z_0=tau Z_A$ or $tau Z_B$ and $lambda=1+z_0$ in Eq.~#er(<s-refund>). Take $lambda_x=lambda$ on the charged words and one elsewhere in the current box.

For full payment throughout the box use $A=H-ln lambda$, $beta=1$, $C_0=0$, optionally dropping $J$. For the volume alternative subtract $v-1-ln v$ from A and take $beta=v$ at $v=min(1,lambda B_i/D)$. If a name of probability $alpha_*$ in the squared factor of $W$ is dropped, use the variable substitution in #link(<t-scalar>)[Appendix T]. By Eq.~#er(<u-dropped>) at the full multiplier, the product score at the shifted scale is at most $1-.704alpha_*$. Changing to the smaller multiplier on omitted rows increases this bound by at most $2z_0 alpha_*$ since $abs(v phi'(v))<=2$. The extra factor $lambda/lambda_x$ in Eq.~#er(<s-refund>) costs at most
$ z_0 sum_("omitted") g_x^2 <= z_0 (sqrt(alpha_*)+norm(g-u))^2 . $
With $V=q(.704-2z_0)>z_0$, completing the square against $-V alpha_*$ gives Eq.~#er(<u-plane>) with
$ A=H-ln lambda-d+q, quad C_0=C+frac(V z_0,V-z_0) . $
All three uses of a charged box retain the actual conditional loss. The omitted probability in the comparison factor need not agree with the real probability there.

On an error interval $[l,h]$ take $j=H+h$. Since $p_⊥<=e$ by contraction and $J<H$, set
$ delta>=frac(j,(1+sqrt(1-j))^2), quad
   T=beta-delta C_0>0, quad Gamma=(1+delta)C_0, quad r=1+Gamma/T . $
As in #link(<t-block>)[Appendix T], $norm(g-u)^2<=(1+delta)p_⊥+delta J$. Require Eq.~#er(<u-cubic-test>) at $h$. The upper estimate Eq.~#er(<u-plane>) therefore has intercept A and increments per unit of assigned mass on survivor, loss and mixed roles respectively of
$ Gamma+T k_c, quad T k_b, quad -T . $ <u-increments>
When simply dropping J in the full payment bound use three zero increments. All roles of an orientation must allow the same convex combination of planes. A positive part of that combination is convex in the assignment, so the vertices after Eq.~#er(<u-fraction>) suffice. For a pair of roles take $f_*$ times the first increment plus $1-f_*$ times the second. This is a constant coefficient of $e$ on the interval. Check both endpoints, including the case of a zero raw value.

*Enclosing the product score.* For the upper floor use Eq.~#er(<t-window>) with upward exponent 2.475 and downward exponent 2.60, permitting 2.92 in the absence of 1414. Let $[l_0,b_0]$ contain the sum of positive shifts, with infinite upper bound allowed. Remove $l_0$ from those shifts first. Drop the cost of any remaining cancelling shifts. At $y=s m/D$ we obtain
$ F_u (s)<=.79+exp(-2.475 l_0) sup_(xi<=b_0-l_0)
  e^(-rho_"sign" abs(xi)) [phi(y exp(l_0+xi))-.79]_+ . $
With no classification take $l_0=0,b_0=infinity$. On selected layouts use the set of shifts reaching .09, keeping one bit per named end as in Eq.~#er(<t-change>). Take $l_0$ equal to .09 times the number selected from this set. If that count is zero, bound $b_0$ by .09 times the eligible count. Otherwise use infinity. In the explicit 2322 case the total upward shift is at most $ln(3/2)<.5$ when that high end survives and zero otherwise.

For the lower floor, the product slope is at most $w^1.90$ for a net factor $w$, including $w>=1$. We may use
$ F_u (s)<=min(1,.72+y^(-1.90)max_(x>0)x^1.90 (phi(x)-.72)), $
or Eq.~#er(<u-three>) in the absence of 1413 and 1414. Take the better of the two floor estimates. For a specified floor $f$ and power $b$ the derivative of $x^b (phi(x)-f)$ has the sign of $(1+b-x)phi(x)-b f$. Use the stationary point toward one as in Eq.~#er(<s-window>), clipping to the allowed argument interval and taking favorable endpoints separately for the power and the peak. The unrestricted maximum at the lower floor also applies below its maximizing argument.

For one 2322 on its high side we can keep its probability vector $p$ explicitly. Every other end is full and its shift is nonpositive. Thus
$ F_u (s)<=.79+max_(0<=w<=1) w^2.92 [sum_(p_i>0) p_i phi(frac(w y,2 p_i))-.79]_+ . $
Intersect each tabulated box with the order bounds on $p_1,p_2$, enclose $p_3$ by sum and order, then keep just the coordinate bounds and the sum. At fixed $w$ use the same equal-free-entry test as in #link(<u-sizes>)[the two-floor calculation]. For each extremal vector the second derivative in $w$ before clipping is at least $-16$. After factoring out $w^(r-2)$ at $r=2.92$, lower bounds for the three terms are $-.79r(r-1)$, $-2r(4/e)$ and $-1$ by $abs(x phi'(x))<=4/e$ and $x^2 phi''(x)>=-1$, using Euler's number. Take 128 equal intervals with chord allowance $2/128^2$, including the limit zero. This procedure bounds the maximum even if different vectors win at the two endpoints.

== Comparing neighboring orientations at nine <u-edge>

Here sharing the error masses still leaves some difficult layouts. We will also use an inequality on the #emph[original] refunds, pairing two orientations differing only at a position coded 2323. Denote its three-name register by Y and its factor in $W$ by $y$. By Eq.~#er(<u-dropped>) every $y_i^2>=.104167$. Write low and high for the choices of survivor side at this position, keeping the other choices arbitrary. We claim
$ cal(R)_"low"+cal(R)_"high"<=.035=H . $ <u-neighbors>
There is nothing to prove if either refund is zero. Assume both positive.

*The loss at the low end.* Put $Phi_"diag"=op("diag")(phi(1/(D p_x)))$ on the low survivor rows, zero on null rows. Maximize the quadratic form $M^⊤ Phi_"diag" M$ on unit loss vectors. Its value $k$ is at least the actual low K and hence above .965. At a nonnegative maximizing $z$, put $g=M z$, $u_*=Phi_"diag" g$ and $J=1-norm(g)^2$. Then
$ M^⊤ u_*=k z, quad norm(u_*)^2<=k, quad norm(g-u_*)^2<=1-J-k $
by $0<=Phi_"diag"<=I$. The maximization changes no physical outcome.

With $a=1-e,b,c,h$ the four squared block norms before redistribution, perpendicular components off the two factors of W satisfy
$ J>=(sqrt(a h)-sqrt(b c))^2, quad
   norm(z_⊥)^2 <= frac(b+h,0.965), \
   norm((u_*)_⊥)<=sqrt(c)+sqrt(h)norm(z_⊥)+sqrt(H-J). $ <u-eigen>
The first follows from Eq.~#er(<s-det>), the second by using the perpendicular columns in $M^⊤ u_*=k z$, the third by using the perpendicular rows in $M z$. Let $r$ be the marginal of $z^2$ on Y. Project $z$ on the other loss factors of W. Its coefficient along $y$ is $sqrt(1-norm(z_⊥)^2)$ by nonnegativity. The perpendicular part on Y has norm at most $sqrt(h) frac(norm((u_*)_⊥),0.965)$, since the singleton contrast at Y has zero coefficient on the base survivor row. Thus
$ sqrt(r_i)>=sqrt(.104167(1-norm(z_⊥)^2))-frac(sqrt(.895833 h),.965) norm((u_*)_⊥) . $
The subtracted factor uses the norm of coordinate $i$ projected off $y$.

For a direct check use the grid of width .0005 in $c,h$, retaining all lower endpoints $c_0,h_0$ with sum at most .064. Use $a>=.936$, $b<=.064-c_0-h_0$ and $b+h<=.064-c_0$. Bound J below using the squared positive part of the difference in Eq.~#er(<u-eigen>), with lower $h$ and upper $c$. Skip only cells forcing $J>H$. Otherwise take upper endpoints for positive terms in the last bound of Eq.~#er(<u-eigen>) and the subtracted factor above. Rounding square roots outwards in billionths in `scales/edge.py` excludes 1,098 of 8,385 cells and gives $r_i>=.069629494$ on the rest. Use $p=.0692$.

*One scale at both ends.* Fix any word of the remaining survivors of positive probability $p_*$ before the likelihood. It has the #emph[same] probability at the two ends. For $t=1/(D p_*)$ and conditional laws $q_2,q_3$ of the two endpoints, the contributions to $k,K_"high"$ divided by $p_*$ are at most $F_(q_2) (t)$ and $F_(q_3) (t)$ by row Cauchy–Schwarz. The low contribution is also at most $⟨sqrt(r),sqrt(q_3)⟩^2$. Indeed drop $Phi_"diag"<=I$, split the contraction against $z$ by the name in Y and sum the bounds $sqrt(p_* (q_3)_i) sqrt(r_i)$ on the norms before squaring.

These two normalized contributions sum to at most $2-H$. First $F_(q_2) (t)<=phi(min(2t,1))$ by the volume tangent. At $t<=.35$ use $phi(.7)<1-H$. For $t>.35$ put $x=min_i (q_3)_i$.
- At $x<=.041$ the high deficit from one on that coordinate is at least $.99x$ by $phi(350 slash 41)<.01$, including zero by continuity. The low deficit is at least $(sqrt(p(1-x))-sqrt((1-p)x))^2$ by the affinity bound and Cauchy–Schwarz on the other two entries. Their sum is a quadratic form on $(sqrt(x),sqrt(1-x))$. Subtracting $H I$ leaves a positive first diagonal and determinant $.99p-H(1.99-H)=.000083>0$.
- On $[.041,.175]$ use the high deficit $x(1-phi(frac(0.35,x)))$. This function is concave there since the second derivative of $x phi(t/x)$ has the sign of $t-2x$. Both endpoints give more than H. For $.175<x<t/2$ use $.175(1-phi(2))>H$.
- At $x>=t/2$ the summands are in the concave range of $x phi(t/x)$. Jensen gives $F_(q_3) (t)<=phi(3t)$. For $t>=.5$ use $phi(1.5)<1-H$. On $[.35,.5]$ bound $phi(2t)+phi(3t)$ by its tangent at .4. Its endpoint values are below $2-H$.

These scalar upper checks use the Taylor sum through degree eleven for $exp(v-1)$ as a lower denominator for $phi(v)$ by the even-order remainder. Averaging over the common word gives $k+K_"high"<=2-H$. Apply $ln x<=x-1$ to the original two scores to prove Eq.~#er(<u-neighbors>).

*Sharing many such comparisons.* Use nonnegative weights $theta_(i j)$ on unordered neighboring pairs at these positions. With $N(i)$ the neighbors require $w_i=sum_(j in N(i))theta_(i j)<=1$. Each pair uses the original two refunds, even if the maximizing vector of a low end is different in another test. Hence
$ sum_i cal(R)_i<= sum_i [w_i H/2+(1-w_i)cal(R)_i] . $ <u-matching>
In the proof we use this only on uncharged layouts. The first term is fixed. Apply the positive part of the common affine bound just to the remaining fraction.

== Checking all sizes and overlapping marks <u-count>

The two files `odd/cert9.json.xz` and `odd/cert11.json.xz` contain the schedules. Treat the exact coefficients as candidate inequalities. Their verification needs no optimizer or assumption about how they were found.

First omit true volumes below 2,916 and 18,000 respectively. The largest omitted volumes are 2,592 and 17,496. Cap larger true volumes at 5,832 and 34,992, above D. This preserves the charged-box distinction. Use the rounded product in $[1536,8748]$ or $[9216,55296]$ respectively by moving values outside to the nearer end, as in #link(<t-intervals>)[Appendix T]. Drop all shift counts and the explicit probability test at both extremes. For each scalar row the argument at the lower clamp is below one and at the upper clamp above one. The .72 upper bounds used here equal one after capping on the lower tail and decrease on the upper tail.

The assignments cover the closed error intervals with endpoints, in millionths,
$ 0, 9000, 16000, 21000, 25000, 29000, 33000, 37000, 43000, 50000, 57000, 64000 . $
At every layout and every interval, first allow the full mass on one pair, using three columns as in Appendix T. If that upper estimate exceeds C, use the cap in Eq.~#er(<u-fraction>) and the nine ordered roles. Carry exactly the remaining layout and interval combinations to the finer tables. There check every closed subdivision in $e$ and every applicable mask and probability box. For a 2322 treated explicitly, cover the rectangle $[0,.1563] times [.1040,.5000]$ in the two smaller probabilities. The endpoints in the data are in ten-thousandths. This covers the entire range in Eq.~#er(<u-dropped>). Verify each chosen whole-reply share in thousandths, including zero. The residual at share $tau$ of B is $(1-tau)C+tau R_B$ and similarly for A. Use no adjacency correction on these layouts.

For Eq.~#er(<u-matching>) group positions with equal four-digit code and equal two-bit shift code. Add the number of high survivors in each run to the key. The last run consists of $d$ full 2323 positions. At $k$ highs there, the tabulated edge weight $u_k$ is for #emph[each] of the $d-k$ upward edges, all other counts fixed. Require $u_d=0$, zero at a missing neighbor, and $0<=(d-k)u_k+k u_(k-1)<=1$. Thus the same edge gets the same weight at both ends. The 218 pieces using this comparison have 5,268 rows, with 1,349 positive outgoing weights. The greatest incident weight is one.

*Arithmetic.* A recipe is a convex combination in billionths. Each item gives the scalar index, payment type, $k_b,k_c$ in billionths and weight. Negative indices $-1,-2,-3$ use $J$, volume or the full payment dropping $J$, respectively. For the other entries use Eq.~#er(<t-scalar-plane>). Take the square root in the denominator of $delta$ rounded down in billionths and $delta$ rounded up in ten-millionths. For volume use the degree 60 lower sum as before. For $ln(1+z_0)$ use the alternating sum through degree ten. Bisect the zeros in the scale comparison 36 times, enclosing exponentials by the same Horner calculation as at the even lengths. For the upper bound on $phi$ above 80 use the value at 80. Round bases of positive powers upwards in trillionths, clear the denominator of the exponent and enclose the positive root by integer comparisons. Directly check each nonnegative price in billionths against its entire recipe at both endpoints, including the charge $w_i H/2$ of Eq.~#er(<u-matching>) where applicable.

#figure(
 table(columns:(1fr,auto,auto),align:(left,right,right),inset:(x:9pt,y:3pt),
  rule,table.header([Calculation],[Nine],[Eleven]),mid,
  [Scalar rows],[166],[139],
  [Scalar leaves],[43,347,598],[40,366,972],
  [Price rows],[14,674],[3,436],
  [Entries tested],[127,182],[25,182],mid,
  [Layouts],[48,620],[167,960],
  [First test, largest passing bound],[3.268910714],[13.399699479],
  [Second test, layout and interval pairs],[41,430],[82,093],
  [Second test, largest passing bound],[3.267547208],[13.386341964],
  [Finer layout and interval pairs],[669],[70],
  [Finer pieces],[799],[130],
  [Ordered representatives on finer pieces],[691,715],[49,506],rule),
 caption:[Domain checks on the remaining replies at the two odd lengths. The full-charge A pieces can have residual and cost both zero.],
) <u-sums>

*Finite sums.* Each run of $r$ identical axes with $h$ highs has multiplicity $binom(r,h)$. The first sum can use two selection indicators $U,V$. For roles with prices $s,l,x$ the charge is
$ l+(x-l)(U+V)+(s+l-2x)U V . $
Use the first and second moments of the high counts as in #link(<t-count>)[the twelve-flag enumeration].

For ordered pairs of marks, expand the nine entries using the two indicators of pure survival and pure loss for each mark, and write the mixed indicator as one minus their sum. This gives a constant, four single corrections and four intersections. For each resulting field F transform each run dimension in succession by
$ G(k)=sum_(h=k)^r binom(r-k,h-k)F(h) . $
This sums over extensions of k specified highs. Use inclusion and exclusion for specified lows. Conflicting requirements on a site have zero weight. These are counts of extensions, without normalization by the size of any orbit.

Enumerate the first pair up to permutations of equal axes with the same shift bits. Split each run by use of the lower end, the upper end or neither in this pair. Take the second pair up to permutations within the refined groups. Selecting equal roles at two occurrences of a run allows $binom(r,2)$ choices and opposite roles $r(r-1)$. For different runs multiply their lengths. Require the two ends of #emph[each] mark to occupy distinct positions. Exclude only a repeated pair and its simultaneous complement across marks. The multiplicities must recover $p(p-2)$ ordered choices at $p=2n(n-1)$. Products of sizes fit below $4^11+1$. Each correction has magnitude at most $4 dot 10^9$ in integer units. Each transformed sum uses at most 2,048 orientations, with at most 16 terms for a low-side expansion. The first and second moments use a factor at most $11^2$. The counts fit signed 64-bit arithmetic.

The results in @u-sums verify Eq.~#er(<u-target>) at every reply. The smallest slack on a B piece is .000391727 at nine and .054263886 at eleven. The largest summed price on the 218 pieces using edges is 3.265151065. In particular the matching does not require a strict improvement on each edge. For both lengths we still need to add the prices on the same survivor words across all four answers.


#pagebreak(weak:true)
= How often can the same cuts be used? <app-v>

We finish Theorem 6 at nine and eleven flags. If the replies at one answer use the same balanced cuts too often, a fresh survivor favors their smaller sides too strongly. This limits the mass we need to price on each vector of cuts. Across answers each word has just one unit of likelihood to spend, even when it occurs in many of these prices.

== From a reply to a price on words <v-total>

Fix the announced preparation and pad to four answers. Use $D=(5/2)^n$, $d=2^n$ and the costs of Eq.~#er(<d-cost>). At each answer $s$ and hypothetical reply $r$ of positive mass, #link(<app-u>)[Appendix U] bounds $sum_i (H t_i-G_i)$ by a price $L_(s r)$, using the payments of #link(<app-s>)[Appendix S]. Here $H$ without arguments is the fee. The #link(<u-contract>)[signed prices] have the form
$ R+frac(1,D)sum_x b_s (x) f(x). $ <v-price>
We also allow a convex combination for the #emph[whole reply], with the same fractions at every word. The actual cell probabilities $mu_s (r)t_i/d$ sum to one, so Eq.~#er(<d-exact>) gives
$ Delta>=H-T/d, quad T=sum_s sum_r mu_s (r)L_(s r). $ <v-bound>
In particular the weights in $T$ are those #emph[before] applying the answer likelihood.

For C use residual $R=C$ and $f=0$. For A and B the true cuts are balanced throughout. Write $k=(n+1)/2$ and $h$ for the number of high sides of $x$. Let $F$ be the set on which $f$ takes its positive value $Z$. For A require $h=k$. For B require $k$ highs outside one specified position and allow four names there, omitting one high name. For both use $f=-c$ at $h=k-1$, $f=-c'$ at $h<k-1$ and zero elsewhere outside $F$. Here $R_A=0$ and the remaining entries are
#align(center)[
  #table(columns:8,align:right,inset:(x:7pt,y:3pt),
    rule,table.header([$n$],[$H$],[$C$],[$R_B$],[$Z_A$],[$Z_B$],[$c$],[$c'$]),mid,
    [9],[.035],[3.269],[.058641],[.03562],[.03562],[.04548],[.46],
    [11],[.036],[13.400],[6.983769],[.03666],[.020],[.06675],[.50],rule)
]
The credits use the #emph[true] count $h$, even on words containing the omitted name. For $v=frac(3^h 2^(n-h),D)$ at $h<k$ we have $(1-c)v-1-ln v>H$, using $c'$ for $h<k-1$ as in Appendix U.

At eleven the count below also allows an optional M with the balanced cuts, set and credits of A, $Z_M=.020$ and $R_M=6.252496$. The proof in Appendix U needs only A, B and C.

== Restrictions from the survivor law <v-prior>

Let $U$ be uniform on all words, $P_X$ the survivor law before the report, $O$ the actual survivor sides and $W=(S,R)$ the two records. The argument of Eq.~#er(<m-fresh>) gives the identity
$ Delta &= D_"KL" (P_X ∥ U)+I(X;E thin bar.v thin W,O) \
  &quad +I(A;S)+I(X;R thin bar.v thin S)+I(A;O thin bar.v thin W). $ <v-identity>
Indeed either word with $W$ determines $O$. Subtracting the first two terms leaves $I(X;W,O)-n ln 2$. Expand $I(X;W,O)=I(X;S)+I(X;R thin bar.v thin S)+H(O thin bar.v thin W)$. Given $A,W$, the survivor and its sides determine one another. The reply uses only $A,S$, so
$ H(O thin bar.v thin A,W)=H(X thin bar.v thin A,S)=n ln 2-I(X;S thin bar.v thin A). $
Now $I(X;S)=I(A;S)+I(X;S thin bar.v thin A)$ by the order of the report. Thus it suffices to treat $D_"KL" (P_X ∥ U)<=.000781n$.

At one answer split $mu_s (r)$ by the fractions used to price the reply, retaining $Q=pi_(s,r)$ in every part. Orient the pairs afresh with fair coins. Mixing all parts gives $P_X$ since $sum_r mu_s (r)pi_(s,r)=p$.

Fix $m$ positions and $u$ distinct vectors of balanced cuts there. Every pair crosses its cut, so on a part using a given vector the high sides on these positions are independently fair. The probabilities of $j$ highs for this vector under $U$ and on the matching part are respectively
$ p_j=binom(m,j) frac(3^j 2^(m-j),5^m), quad q_j=binom(m,j) 2^(-m) quad (0<=j<=m). $

For $a,z>0$ put $M_j=max(1,frac(a q_j,u z p_j))$. Let $V(x)$ be the largest $ln M_j$ evaluated at the $u$ counts. If the parts using these vectors have combined mass at least $a$, then
$ D_"KL" (P_X ∥ U) &>= bb(E)_(P_X) V-ln bb(E)_U e^V \
 &>= a sum_j q_j ln M_j-ln(1+u sum_j p_j (M_j-1)). $ <v-test>
Tilt $U$ by $e^V$ for the first inequality. For the second, $V>=0$ dominates every matching test, and $e^V-1$ is at most the sum of the $u$ nonnegative excesses.

#figure(
  table(columns:6,align:right,inset:(x:8pt,y:3pt),
    rule,table.header([$n$],[$m$],[$u$],[$a$],[$z$],[Lower bound in Eq.~#er(<v-test>)]),mid,
    [9],[9],[1],[.488],[.973],[.007037917431],
    [9],[9],[2],[.837],[.974],[.007033140383],
    [9],[8],[1],[.516],[.974],[.007038471559],mid,
    [11],[11],[1],[.455],[.972],[.008615356851],
    [11],[11],[2],[.768],[.970],[.008613974316],
    [11],[10],[1],[.478],[.971],[.008625544326],rule),
  caption:[Each bound exceeds $.000781n$, so the mass on these vectors at any answer is below $a$.],
) <v-caps>

The divergence condition matters. Fix one balanced cut per position and take independent uniform crossing pairs. At every answer those cuts can have reply mass one on the support. Each survivor is uniform within either side, with equal probabilities for the sides. Thus $D_"KL" (P_X ∥ U)=n ln(5/(2sqrt(6)))>.000781n$ already.

== Reducing each answer to a short list <v-lists>

Write the three bounds $a$ in @v-caps at a given length as $alpha,alpha+beta,ell$, and put $gamma=1-alpha-beta$. Keep the actual likelihoods fixed. Replace every price at most $C$ by $C$. For each remaining distinct vector of all $n$ cuts keep the largest of its prices for all its mass. This includes the choice of which name to omit in B. Order these vectors by decreasing price, breaking ties arbitrarily.

+ With at least three vectors put weights $alpha,beta,gamma$ on the best three. These are $(.488,.349,.163)$ or $(.455,.313,.232)$. The new cumulative masses dominate the old ones at every rank by the first two bounds. Multiply by successive price differences down to $C$ and sum.
+ With two vectors differing in at least two positions use $alpha,beta$ and fill the balance with C by the same argument.
+ With one vector or two differing only once put $ell$ on the best and use C elsewhere. All these parts agree on $n-1$ positions. With no vector use C alone.

Thus an answer has a list of length zero through three with total weight $sigma_s=0,ell,alpha+beta,1$ respectively. Normalize each nonempty list to weights $w_j$ summing to one. Write $overline(R)_s,overline(f)_s$ for its weighted residual and function, using zeros for an empty list. Put
$ g_s=sum_j w_j Z_j abs(F_j), quad I_y=\{s:y<sigma_s\} quad (0<=y<1). $
Use the #emph[entire normalized list] on the initial interval of length $sigma_s$, and C elsewhere. This reproduces the assigned weights. For any group $I$ of participating answers the likelihoods sum to at most one at each word. We seek a saving $B(I)$ such that
$ sum_(s in I) sum_x b_s (x) overline(f)_s (x)<=sum_x max(0,max_(s in I) overline(f)_s (x))<=sum_(s in I) g_s-B(I). $ <v-saving>
Take the largest saving below, including zero and sums over partitions into disjoint groups. For the empty group take zero. Integrating over $y$ gives
$ T<=sum_s ((1-sigma_s) C+sigma_s overline(R)_s)
    +frac(1,D) (sum_s sigma_s g_s-integral_0^1 B(I_y) dif y). $ <v-charge>

== Intersections across answers <v-union>

First discard the credits. On a second unit interval lay out each normalized list in order on consecutive intervals of lengths $w_j$. At a common point take the indicated entry of each list. Pay the largest increment covering each word, hence $Z_B$ on the union of all positive sets and $Z_A-Z_B$ extra on the union of A sets. Average the saving over this interval by convexity of the maximum.

Put $v=3^k 2^(n-k)$. The sizes are $binom(n,k)v$ for A or M and $2binom(n-1,k)v$ for B. For two sets the saving in words is their intersection. For three let $P$ be the sum of the three pair intersections and $J$ the triple intersection, in words. The saving is $P-J$. For four sets use half the sum of $P-2J$ over the four triples. Each pair then occurs with coefficient one, and inclusion and exclusion gives the additional nonnegative fourfold intersection.

#figure(
  table(columns:6,align:(right,left,right,right,right,right),inset:(x:7pt,y:3pt),
    rule,table.header([$n$],[Count],[0],[1],[2],[3]),mid,
    [9],[Pair],[90,720],[95,040],[68,040],[],
    [],[$P-J$],[303,288],[270,336],[254,448],[230,144],
    [],[$P-2J$],[257,796],[234,360],[222,621],[187,920],mid,
    [11],[Pair],[1,959,552],[1,972,080],[1,469,664],[],
    [],[$P-J$],[6,066,816],[5,600,688],[5,177,904],[4,772,800],
    [],[$P-2J$],[5,576,256],[4,933,068],[4,654,818],[4,136,832],rule),
  caption:[Lower bounds by number of B sets. Equal sets are allowed. M has the shape of A.],
) <v-intersections>

For example, take A, A, M, B at eleven. One triple has no B and three have one B. The saving on the first $.020$ is at least $(5576256+3 dot 4933068)/2=10 thin 187 thin 730$ words. The extra $.01666$ on the two A sets saves another $1 thin 959 thin 552$ words at that price.

To obtain @v-intersections, at an ordinary position write each set as a row of two zeros and three ones. In a B row ignoring that position use four zeros and one exclusion. Fix the first row, permute the other two and sort the five columns, keeping each distinct multiset. For each pair of rows and for the triple, form a polynomial with one monomial per letter allowed by the rows in question. Its exponents are the entries of that column on those rows. Multiply over positions and read the coefficient with every exponent $k$. Exponents above $k$ may be discarded here.

Up to reordering the rows the ignored positions have seven patterns. With zero or one B there is one pattern each. Two omissions can coincide or be separate. Three can all coincide, just two coincide, or all be separate. The excluded names at a common position can agree or differ. Multiply these special positions separately, matching their exponents $j=0,dots,3$ to $k-j$ in the ordinary product. For ordinary positions it suffices to enumerate multisets of the five-column arrays. This gives 51,166,430 and 387,115,500 placements respectively.

== Keeping the credits within one answer <v-signed>

For a list of three with at most one B we directly bound the sum
$ sum_x [sum_j w_j f_j (x)]_+ $ <v-direct>
by its maximum over distinct true cut vectors and all permitted omissions. Subtract this bound from $g_s$. Alternatively use any list of two or three, alone or against another answer. For three entries take equal pairs omitting $j$ with probability $1-2w_j$. The probabilities are nonnegative, sum to one and recover each weight $w_j$. Average also over any opposing list.

Take the pair weights $a_1,a_2$, equal or from a normalized two-entry list. At a word let $P,N$ be their weighted positive charge and credit magnitude. For competing positive charge $Q$, zero if absent, the saving is at least
$ P+Q-max(0,P-N,Q)=min(P,N+Q). $ <v-point>
For $j=1,2$ write $j'$ for the other entry and set $u_j=min(a_j Z_j,a_(j') c)$. Let $Z_*$ be the competing increment or zero. Choose $0<=v_j<=u_j$ with $v_1+v_2<=Z_*$. On $F_j$ deduct
+ $u_j$ where $h_(j')<k$,
+ $v_j$ where $h_(j')>=k$ and the competitor charges.

For each direction these regions are disjoint, so the total respects $P$. The first deductions use the opposite credits. The second together cost at most $Q$. This proves the other limit in Eq.~#er(<v-point>). The count restriction in the second deduction matters. With equal weights, one charge $Z$, an opposite credit larger than $Z$ and a competitor charging $Z$, the full saving is only $Z/2$.

Classify a pair of true cut vectors by the numbers of positions replacing one and two low names respectively. At a position replacing $t$ names the joint polynomial of high counts is
$ (2-t)+t(X+Y)+(3-t)X Y. $
For A or M in the first direction sum product coefficients with first exponent $k$ and second below $k$ for the first deduction. For the second minimize, at this geometry, the intersection with the competitor restricted to second count at least $k$.

For a first set B remove its ignored position from the polynomial. At first exponent $k$ and second below $k-1$, all four permitted letters preserve a low second count. At second exponent $k-1$ at least two do so if $t=0$ at the removed position, and at least one otherwise. Minimize this lower count $L$ over the removed position. If $I$ is the pair bound in @v-intersections against the competitor, the two deductions in this direction save at least
$ u_j L+v_j [I-L]_+ . $
Indeed if the first deduction applies on $L'>=L$ words, it removes at most $L'$ of the intersection with the competitor. This gives the displayed estimate at $L'$ and the expression is nondecreasing since $u_j>=v_j$. For either shape, allocate the available $Z_*$ first to the larger count multiplying $v_j$, up to its cap, then to the other. Minimize the sum of both directions over the geometries. Require at least two changed positions for a list of length two and at least one for a pair from a list of three. For a group of two answers try both choices of which supplies the pair.

== Counting the signed sums and checking the result <v-check>

Keep three rows of #emph[true] high bits. In Eq.~#er(<v-direct>) move any B to third with its weight. For the minimum put the competitor third. Only the true count matters in the second row of this test. For B in row three move its ignored position last, marking the excluded high name.

Fixing the first row and sorting the five columns as above gives 15 ordinary types and 34 with a marked name. In the product of the high-count polynomials combine exponents above $k$ into one class. At the last position use the preceding third count and exclusion flag for the positive B test and the full third count for its credits. For the minimum require first count $k$, second at least $k$ and membership in the third positive set. The competitor may repeat either cut vector. For the direct sum check that each pair of rows differs somewhere.

If any count cannot reach $k-1$, the intersection is empty there and even the smallest weight gives enough credit to cancel all charges, since $gamma c'>(1-gamma) Z_A$. Only $4^3$ coefficients matter before the last position, with counts $k-2,k-1,k$ or higher. Skip a direct sum if its gross positive charge cannot beat the largest value found. A full row has three positive completions at $k-1$ and two at $k$, and B has four at $k$. All other counts give zero.

At nine and eleven the $binom(n+14,14)$ ordinary multisets number 817,190 and 4,457,400. With a marked last position $34binom(n+13,14)$ gives 10,872,180 and 66,682,704. This yields two minima per geometry (55 and 78 geometries including equality) and direct maxima for 4 and 20 ordered lists. Including the empty list C gives 15 and 40 list types in Eq.~#er(<v-charge>). Count all 3,060 and 123,410 multisets of four, allowing repetitions.

Run #box[`python3 -IBS checks/reversals.py words`]. In `checks/reversals/words` the programs `intersections.cpp` and `layers.cpp` perform the two counts. The program `verify.py` checks the prior and credits and combines the lists. Reduce logarithms to $1<=x<=2$ by reciprocals and powers of two. For $y=(x-1)/(x+1)$ use the odd series for $ln x$ through degree 55 with tail at most $2y^57/(57(1-y^2))$. The counts and mixture sums use integers with exact denominators. Each coefficient is at most $5^11$. With prices in $10^(-5)$ and weights in $10^(-3)$ the direct sums are bounded by $5^11 dot 50000 dot 1000$, within signed 64 bits.

At nine the largest bound occurs for C, C, ABA, BAA. The first nonempty list gives equally weighted pairs AB or BA with combined weight $.698$ and AA with weight $.302$. The second supplies a competing A with weight $.512$ and B with weight $.488$. Using both directions in Eq.~#er(<v-point>) gives a saving of at least
$ (.698,.302) mat(3308.3856,3981.6036;3231.4464,5026.6944)
    vec(.512,.488)=3779.04063888. $
Subtract this from the gross $33276.78873792$, divide by $D$ and add the residual $2C+.837 R_B$. Counting the lists separately by Eq.~#er(<v-direct>) would save only $3758.1721632$.

At eleven the largest bound occurs for C, C, A, BBB. Here the A list is present for a fraction $.478$ and the B list throughout. The residual is $2.522 C+R_B$. The word charge before division by $D$ is at most
$ .478 dot .03666 dot 10 thin 777 thin 536+.020 dot 9 thin 797 thin 760
   -.478 dot .020 dot 1 thin 972 thin 080. $
The last term uses the pair intersection on the common interval. Thus
$ n=9 quad &==> quad T<=14.319740194675<14.321152, \
  n=11 quad &==> quad T<=56.128129974835<56.133632. $ <v-results>
The right endpoints are $d(H-.000781n)$. Equations~#er(<v-bound>) and~#er(<v-identity>) now give $Delta>.000781n$ for every preparation at both lengths. The argument uses four answer labels and keeps the physical records unchanged throughout. #endproof



#pagebreak(weak: true)
#heading(numbering: none)[References] <references>
#set text(size: 10.1pt, hyphenate: false)
#set par(leading: .44em, first-line-indent: 0pt, justify: false)
#let refitem(i, by, title, url, detail) = block(breakable:false, above:2.6pt, below:2.6pt)[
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
  project + "/tree/" + version, [GitHub, first version (16 December 2026), revision #raw(version).]) <r19>
#refitem(20, [A. W. Harrow and A. Montanaro],
  [Testing product states, quantum Merlin-Arthur games and tensor optimisation],
  pdf("1001.0017v6",3), [arXiv:1001.0017v6 (2012), Theorem 1 and Section 2.]) <r20>

#refitem(21, [V. Singh and M. M. Wilde],
  [Two-way assisted quantum and secret-key capacities from bipartite state distillation],
  "https://arxiv.org/html/2612.25102v1#S3", [arXiv:2612.25102v1 (2026), Theorem 3.1.]) <r21>
#refitem(22, [N. Ma and P. Ishwar],
  [The infinite-message limit of two-terminal interactive source coding],
  pdf("0908.3512v4",10), [arXiv:0908.3512v4 (2012), Theorem 1.]) <r22>
#refitem(23, [Y. Filmus, H. Hatami, Y. Li and S. You],
  [Information complexity of the AND function in the two-party, and multiparty settings],
  arx("1703.07833v1"), [arXiv:1703.07833v1 (2017), Sec. 3.1.]) <r23>
#refitem(24, [Error Correction Zoo],
  [Tetracode],
  "https://errorcorrectionzoo.org/c/tetracode", [generator matrix in Eq. (1), accessed 17 December 2026.]) <r24>
#refitem(25, [C. H. Bennett, D. P. DiVincenzo, C. A. Fuchs, T. Mor, E. Rains, P. W. Shor, J. A. Smolin and W. K. Wootters],
  [Quantum nonlocality without entanglement],
  arx("quant-ph/9804053v4"), [arXiv:quant-ph/9804053v4 (1998).]) <r25>
#refitem(26, [S. Pirandola, M. Barber, L. Banchi and G. Spedalieri],
  [Two-way quantum and secret-key capacities of bosonic channels],
  arx("2612.27191v1"), [arXiv:2612.27191v1 (2026), Sec. II and Appendix C.]) <r26>
#refitem(27, [A.-X. Liu, X.-H. Yu and C.-F. Qiao],
  [Locking two-way distillable entanglement and the secret key rate with one classical bit],
  arx("2612.26590v1"), [arXiv:2612.26590v1 (2026), Theorem 1.]) <r27>

#refitem(28, [M. Soleimanifar and J. Wright],
  [Testing matrix product states],
  arx("2201.01824v1"), [arXiv:2201.01824v1 (2022), Theorem 8 and Section 2.2.]) <r28>
#refitem(29, [J. Beckey, F. Granha Jeronimo and P. Wu],
  [An optimal analysis of the product test],
  arx("2607.21477v1"), [arXiv:2607.21477v1 (2026), Theorem 1.1.]) <r29>
