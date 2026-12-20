// One-file paper. No imports, external fonts or network resources.
// The adjacent guide gives the exact build and the three-file numerical check.
#let title-text = "Matching quantum marginals and different yields in ordered entanglement distillation"
#let author-name = "Chris Hadad"
#let site = "https://github.com/chris-hadad/two-way-quantum-communication"
#let revision = "fce3de7f6733b2ef9b81e63da556cabcd11ea72e"
#let archive = site + "/blob/" + revision + "/"
#let ket(x) = $bar.v #x chevron.r$
#let bra(x) = $chevron.l #x bar.v$
#let blue = rgb("#153e63")
#let er(loc) = context link(loc, numbering("(1)", ..counter(math.equation).at(loc)))
#let sec(loc) = context link(loc, numbering("1.1", ..counter(heading).at(loc)))
#let c(..ids) = box([\[#(ids.pos().map(i => link(label("r" + str(i)),str(i))).join([, ]))\]])
#let band(body) = block(breakable: false, above: .72em, below: .72em, body)
#let theorem(n, name, body) = band[*Theorem #n* (#name). #body]
#let lemma(n, name, body) = band[*Lemma #n* (#name). #body]
#let endproof = [#h(1fr) $square.stroked$]
#let barline = table.hline(stroke: .55pt)
#let fine = table.hline(stroke: .35pt)
#set document(title: title-text, author: author-name, date: none, keywords: (
  "quantum marginals", "entanglement distillation", "amplitude damping",
  "orthogonal arrays", "weight enumerators", "quantum information"))
#set page(paper: "us-letter", margin: (x: 1.02in, top: .92in, bottom: 1.01in),
  numbering: "1", number-align: center, footer-descent: .4in)
#set text(font: "New Computer Modern", size: 11pt, lang: "en", hyphenate: true)
#set par(justify: true, leading: .6em, spacing: .6em, first-line-indent: 1.35em)
#set heading(numbering: "1.1", supplement: [Section])
#show heading.where(level: 1): set text(size: 14.2pt, weight: "bold")
#show heading.where(level: 1): set block(above: 14pt, below: 8pt)
#show heading.where(level: 2): set text(size: 12pt, weight: "bold")
#show heading.where(level: 2): set block(above: 11pt, below: 6pt)
#show link: set text(fill: blue)
#show raw: set text(font: "DejaVu Sans Mono", size: .83em)
#set math.equation(numbering: "(1)")
#show math.equation: set text(font: "New Computer Modern Math")
#show math.equation.where(block: true): set block(above: .72em, below: .72em)
#set footnote(numbering: "*")
#show footnote.entry: set text(size: 9pt)
#show footnote.entry: set par(leading: .47em)
#set table(stroke: none, inset: (x: 6pt, y: 3.4pt))
#show figure.caption: set text(size: 10pt)
#show figure.caption: set par(justify: true, first-line-indent: 0pt, leading: .54em)
#set figure(gap: 5pt)
#show figure.where(kind: table): set block(above: 11pt, below: 11pt)

#align(center)[
  #text(size: 18.5pt, weight: "bold")[Matching quantum marginals and different yields\
    in ordered entanglement distillation]
  #v(7pt)
  #text(size: 13pt)[#author-name#footnote[OpenAI Codex developed the mathematics, software and manuscript under Chris Hadad's direction. The checks are internal and AI-assisted. See #link(<disclosure>)[Contributions and review].]]
  #v(2pt)
  21 December 2026
]

#block(inset: (x: 1.5em), above: 9pt, below: 11pt)[
  #set text(size: 10.2pt)
  #set par(first-line-indent: 0pt)
  *Abstract.* How well can exact quantum marginals determine an entanglement distillation rate?
  We give two explicit eight-block inputs on which every one-block reduction agrees, even when the observer keeps the receiver's entire system.
  Each block has two occupied sites out of five and one survivor. The receiver can first report a property of all surviving sites. The sender then announces cuts separating the two occupied sites in each block. Both measurements use one positive diagonal operator per outcome.
  On one input the receiver can skip the first report and earn over 0.0359 more nats per block than any such dialogue on the other, even with joint messages across independent copies.
  Both inputs have strictly positive amplitudes. At 54 blocks we give explicit inputs matching any three complete blocks. At every length from 500, we prove existence with 11% of the blocks matched, rounded down, and a gap above 0.01 nats per block.
  The comparison concerns this order of measurements on fixed inputs. The unrestricted distillation rates remain unknown.
] <abstract>

= Six words at eight blocks <opening>

Consider the following two lists of binary words of length eight. The first list contains every even-parity word. The entire second list is
#align(center)[
  #set text(size: 10.7pt)
  `00000000` #h(.75em) `11111100` #h(.75em) `11100011` #h(.75em) `10011011` #h(.75em) `01010110` #h(.75em) `00101101`
]
Each column contains equally many zeros and ones. Removing any one column still leaves distinct rows. Thus the equal superposition of either list has the same one-qubit reductions. We add a positive amplitude to #emph[every] word. The off-diagonal entries of each one-qubit state then agree at 0.0005.

Each bit specifies a distance on a pentagon. Choose a pair of sites at that distance and let one excitation survive. Alice retains the pair, Bob receives the survivor, and the environment keeps the lost site. We take coherent sums over these choices. An observer given one complete block, including its environment, and Bob's other seven registers sees exactly the same state for either list. This holds for each choice of block.

Yet under the measurement order above the first list yields over 0.41 more ebits per copy of the eight blocks in the limit of many copies. The difference comes from how the possible partners at the lost sites fit #emph[together]. We bound the yield on the six-word list by counting the changes of distance compatible with a second draw of the survivors at exactly the same losses and public record.

== The result <statement>

We measure entanglement in nats, using natural logarithms unless a base is displayed. One ebit is $ln 2$ nats. A #emph[block] has five sites and one survivor. A #emph[collection] consists of $n$ blocks prepared together. The inputs we compare are fixed pure states of Alice, Bob and the environment, in the coordinates of a public preparation. Only Alice and Bob take part in the protocol.

Write $Y_(0) (u)$ for the yield on one collection of input $u$ with Bob silent at the first step and with the particular random cuts specified in Section~#sec(<silence>). Let $Y^*(u,r)$ be the supremum of the mean entropy left by the allowed dialogue on $r$ independent copies when both messages may be joint across all $r n$ blocks. Section~#sec(<model>) gives the operations and establishes the rate interpretation. The quantity we lower-bound is
$
  G(u,v) = frac(1,n) lr((Y_(0) (u) - sup_(r>=1) frac(Y^*(v,r),r))).
$ <gap>
On the high input $u$, a specified protocol must beat the whole allowed class on the low input $v$.

#theorem(1, [Matching reductions], [
  For each row of Table~#link(<guarantees>)[1] and each eligible length there exist two inputs with $G(u,v)>g_0$. All amplitudes on allowed histories are real and strictly positive. The density matrices agree on every set of at most $t$ complete blocks together with #emph[all] of Bob. More generally one may retain either Bob's register or the environment register independently at each omitted block. On every nonempty subset $I$ both classical laws of the initial histories satisfy $H(X_I thin bar.v thin E_I)>|I| ln(5\/2)$, where $X$ and $E$ are the survivor and loss words.
])

#figure(
  table(columns: (1.30fr, 1.5fr, .72fr, 1.06fr), align: (left, center, right, left),
    barline, table.header([Blocks $n$], [Complete blocks $t$], [Gap $g_0$], [Inputs]), fine,
    [$8$], [$1$], [$0.0359$], [Explicit],
    [$54$], [$3$], [$0.064$], [Explicit],
    [$n >= 8$], [$max(1,floor(n\/18))$], [$0.0359$], [Existence],
    [$n >= 500$], [$floor(0.11 n)$], [$0.0100$], [Existence], barline),
  caption: [Strict lower bounds in nats per block. The rows may use different inputs. Matching applies within each collection. On repetitions the observer may use the allowance in each copy, with no pooling of the allowances.],
) <guarantees>

At $n=500$ this gives 55 complete blocks and a difference of more than $5\/ln 2>7.21$ ebits per 500 blocks on repetition. In particular, any estimate based only on the specified marginals has worst-case error greater than $g_0\/2$ nats per block for the optimized ordered rate. Indeed the two estimates must coincide, and the optimized high rate is at least the one used in #er(<gap>).

== Scope and antecedents <context>

Abdelhadi, Jochym-O'Connor, Siddhu and Smolin~#c(1) studied weight-two encodings for amplitude damping. Our earlier preprints~#c(2,3) analyze first reports in the five-site experiment. A research note~#c(4) already gives a gap above 0.0359 for lengths 8 through 35, above 0.030 from 36 at matching order $floor(n\/18)$, and above 0.0085 from 500 in the 11% construction. Here we give the full argument, use a dual weight enumerator to improve the two long ranges, exhibit the pair at 54, and determine the reach of a counting bound at small positive matched fractions.

Brandão and Eisert~#c(5) allow copies to be correlated subject to identical reductions and characterize the associated set of undistillable states. They set rates aside. Here each collection is specified and repeated independently. Even the lower-yield input has positive yield under the silent protocol, since every allowed history has positive amplitude and both sides of each balanced cut have at least two names. Work on compatibility with separable states~#c(6) and inference from reduced states~#c(7) concerns other targets. Results on the entanglement cost of preparing states with prescribed marginals~#c(8,9) concern the other direction of conversion.

The code construction uses irredundant orthogonal arrays~#c(10,11,12,13). We also need nonzero matched coherences, a bound on the yield for every dialogue on one input, and a cheap protocol on the other. In particular the statements concern fixed preparations after a public filter. Arbitrary local operations and classical communication (LOCC) allow additional strategies. The comparison gives no separation of unrestricted distillable entanglement, no new channel capacity formula and no optimality statement for three-rail encoding.

= The experiment and its rate <model>

== The inputs <input>

Let $cal(A)$ be the set of ten unordered pairs of distinct elements of $ZZ_5$. At an announced preparation the state on $n$ blocks is
$
  #ket($Psi_pi$) =
    sum_(a in cal(A)^n) sqrt(frac(pi(a),2^n))
    sum_(x in a) #ket($a$)_A #ket($x$)_B #ket($e(a,x)$)_E .
$ <state>
Here $pi$ is a probability distribution, $x in a$ means $x_i in a_i$ for every $i$, and $e(a,x)$ is the word of opposite endpoints. Alice, Bob and the environment have the three indicated registers. We will also write $A,X,E$ for the classical labels in the #emph[squared] law of #er(<state>). Given the pair word, its orientations are independent fair bits. The labels need never be measured individually.

For an operational source let $tau$ be the survival probability. The qubit amplitude-damping channel has operators $op("diag")(1,sqrt(tau))$ and $sqrt(1-tau) #ket($0$)#bra($1$)$. Alice sends two excitations in a coherent uniform superposition over the ten pairs and keeps an orthogonal pair label. Bob measures just the number arriving. One arrival has probability $2tau(1-tau)$. Each oriented history has unnormalized squared amplitude $tau(1-tau)\/10$. Keeping these outcomes gives #er(<state>) with the uniform pair law.

Alice can shape that law for free in entanglement. For every tuple $sigma$ of site permutations use one positive diagonal operator with squared entry
$
  10^n pi(sigma^(-1) a) \/ 120^n
$
at $a$. Exactly twelve permutations at one position take a specified pair to any specified pair. Thus the squared entries sum to one at each input, and each announcement has probability $120^(-n)$. Relabel both laboratories by $sigma^(-1)$. Reindexing the loss in the purification gives #er(<state>) and requires no access to the environment. We compare the preparations in these common coordinates, separately for every public setting.

== The order of operations <order>

Fix the preparation and allow $N$ blocks in total, possibly from several independent collections. The joint pair law is again denoted by $pi$.

+ Bob reports $S$ from the entire survivor word, with likelihoods $b_(s) (x)$.
+ Alice reports $R$ with likelihoods $q_(s) (r thin bar.v thin a)$. Each reply specifies a bipartition of the five names at every position. Its two sides must separate the actual endpoints there. Both sizes $1+4$ and $2+3$ are allowed.
+ Bob announces the sides containing his survivors. Alice then announces the endpoints on the opposite sides. The parties may distill collectively by LOCC.

The kernels may be stochastic and have arbitrary finite alphabets. Use complete probability lists on all local words, including unused inputs, with one positive diagonal square root per actual outcome. These effects are complete even on incompatible pairs of local basis labels. In particular Alice uses one probability at all orientations of $a$ for the same $s$. Reading a finer outcome and forgetting it can destroy coherence. The physical weights at transcript $F=(S,R)$ are exactly
$
  2^(-N) pi(a)b_(s) (x)q_(s) (r thin bar.v thin a), quad x in a.
$ <history>

#lemma(1, [Yield after the reply], [
  For any pair of allowed kernels, the mean entropy remaining for distillation is $Y=H(X thin bar.v thin E,F)$. It is achievable per trial on independent repetitions and bounds the yield of subsequent collective processing in the limit of vanishing error.
])

#emph[Proof.] Fix the loss and the transcript. The survivor sides are already determined. Sending them preserves the entire pure component. Alice can now compute the opposite endpoints from her pairs. They equal the losses. This gives both parties a pure-state label without measuring the environment. At this label distinct surviving words give distinct basis vectors at both laboratories. The normalized weights from #er(<history>) are the Schmidt probabilities. Concentration by Schmidt types~#c(14) gives $Y$ on independent repetitions. Section~#sec(<error>) gives a direct finite estimate for high.

For the converse give both parties the pure labels. Dephasing each conditional pure state in its Schmidt basis gives a separable comparison with relative entropy $Y$ from the true flagged state. Process both through the same protocol, recording its output label $j$, then test the target maximally entangled state of rank $k_j$. On separable inputs its overlap is at most $1\/k_j$ by Cauchy–Schwarz on product vectors. Relative entropy data processing~#c(15), followed by dropping the nonnegative divergence of the label laws, gives
$
  sum_j p_j (f_j ln k_j - h(f_j)) <= Y,
  quad h(t)=-t ln t-(1-t)ln(1-t).
$ <converse>
Here $p_j$ and $f_j$ are actual probabilities and conditional overlaps. At abort assign rank one. Require vanishing mean infidelity and $sum_j p_(j) (1-f_j) ln k_j=o(N)$ as the number of blocks grows. The latter follows from the former for uniformly linear log ranks. Then #er(<converse>) bounds the mean log rank up to $o(N)$. For an upper bound, complete any earlier abort with valid cuts and allow the resulting nonnegative credit. #endproof

For an input of $n$ blocks the operational rate in this order is therefore $sup_(r>=1) Y^*(u,r)\/(r n)$. Each finite joint choice can itself be repeated. Conversely #er(<converse>) applies at every finite size, with no requirement that the two kernels factor across copies.


= Encoding a bit in five sites <logical>

Color an edge $a$ of the pentagon by $z(a)=0$ at cyclic distance one and $z(a)=1$ at distance two. Each color forms a five-cycle. Use the isometry
$
 V #ket($j$)=frac(1,sqrt(10))
  sum_(x!=e, z(\{x,e\})=j) #ket($\{x,e\}$)_A #ket($x$)_B #ket($e$)_E .
$ <lift>
We call the binary input to $V$ logical. For a strictly positive real unit vector $u$ on $n$ bits, the state $V^(⊗ n) u$ is #er(<state>) with $pi(a)=5^(-n) u_(z(a))^2$, where $z$ acts coordinatewise. Write $Z=z(A)$. Its law is $u_z^2$.

== What the observer sees <trace>

Tracing Alice and the environment maps the logical matrix unit $#ket($j$)#bra($k$)$ to $delta_(j k) I_5\/5$ on Bob. Indeed the edge and lost endpoint determine the bit and the survivor. Each surviving name occurs twice in each cycle. Interchanging survivor and loss gives the same formula. Consequently if $I$ lists the complete blocks retained, the joint state visible with Bob's other registers is
$
 V^(⊗ |I|) rho_I (V^(⊗ |I|))^dagger
  ⊗ (I_5\/5)^(⊗ (n-|I|)),
$ <observer>
in the indicated order, with $rho_I$ the logical reduction. One may switch either retained endpoint at any omitted block. All of Bob alone and all of the environment alone are separately maximally mixed. Matching $rho_I$ entry by entry suffices.

For the classical law, fixing $Z$ leaves $E$ uniform. At each fixed $E,Z$ there are two equiprobable survivors independently at each position. Conversely $X,E$ recover $Z$. Thus for every $I$,
$
 H(X_I thin bar.v thin E_I)=|I| ln 2+H(Z_I).
$ <initial>
The corresponding quantum conditional entropy before the measurements is $H(Z_I)$. Tracing Alice gives a mixture of orthogonal symmetric states $(#ket($x,e$)+#ket($e,x$))\/sqrt(2)$ on the endpoints at each edge, with the joint edge weights. Its entropy on $I$ is $|I|ln 5+H(Z_I)$, from which we subtract $|I|ln 5$ for the loss. In particular the extra $|I|ln 2$ in #er(<initial>) belongs to the classical histories.

== Matching the coherences <coherence>

Let $L$ be a nonempty binary code of length $n$. Denote by $#ket($L$)$ and $#ket($+$)$ the unit vectors uniform on the code and the whole cube. Set $p=|L|2^(-n)$ and choose $0<eta<1\/2$. Use the vector
$
 u(L,eta) = sqrt(1-eta) #ket($L$) + c #ket($+$),
 quad c=sqrt(eta+(1-eta)p)-sqrt((1-eta)p).
$ <positive>
It has positive entries and norm one since $c^2+2c sqrt((1-eta)p)=eta$. Its squared law is
$
 (1-beta) U_L+beta U, quad beta=c^2<eta,
$ <mixture>
where $U_L,U$ denote the uniform laws. The interference contributes only on the code and is constant there.

Suppose the code projects uniformly onto every set of at most $t$ positions, and its minimum distance is greater than $t$. On $j<=t$ positions the code vector reduces to $I_(2^j)\/2^j$. The diagonal follows from uniformity. Two distinct rows cannot agree on the complement, so no off-diagonal survives. This is the usual irredundant array argument~#c(10,11,12,13). In the partial trace of $#ket($L$)#bra($+$)$, every entry is $sqrt(p)\/2^j$ because each prescribed local row has $|L|\/2^j$ completions. The reduction of #er(<positive>) is therefore
$
 rho_j=(1-eta) frac(I_(2^j),2^j)+eta #ket($+$)_j #bra($+$)_j .
$ <common>
The subscript denotes the uniform vector on $j$ bits. Both input lists use the same $eta$, although their $beta$ values generally differ. Replacing the vector by an incoherent mixture with weights #er(<mixture>) would give the wrong off-diagonal entries.

== What silence earns <silence>

Set $b=frac(1,2)ln 6$, $C=ln(5\/2)$ and $D=C-b=frac(1,2)ln(25\/24)$. With Bob silent, choose uniformly among the six balanced cuts separating each edge, independently across positions. For fixed losses and cuts the allowed survivors form a box, the product of the sides opposite the losses. At uniform independent edges the posterior is uniform on this box. Under the actual input the cross entropy against this same forecast remains $n b$. Conditional on the edges and cuts, the sides of sizes two and three are equiprobable.

Only the input law changes between the two experiments. By the chain rule the mean divergence of the actual survivor posterior from the box forecast is at most the input divergence. Hence
$
 Y_(0) (u) >= n b - B, quad B=n ln 2-H(Z).
$ <silent>
No silent policy earns more than $n b$. Indeed each position's two side sizes have product at most six. The fair orientations bound the expected log box size even for joint choices of cuts.

= A bound at the actual loss <redraw>

== A second draw <second>

We need an upper bound uniform over both messages. Draw $W$ independently of $X$ with its posterior law at #emph[the same] $E,F$. Write $A'_i=\{W_i,E_i\}$ and let $P$ denote the resulting law. This second draw is a device for computing probabilities. Neither laboratory performs it.

#lemma(2, [Conditional draw], [
  With $U_X$ uniform on the $5^N$ words, define
  $Q(x,a',s,r)=5^(-N)b_(s) (x)pi(a')q_(s) (r thin bar.v thin a')$.
  Then
  $
   N C - Y = D_("KL") (P_(X,A',S,R) thin ∥ thin Q)
    >= D_("KL") (P_(X,A') thin ∥ thin U_X ⊗ pi).
  $ <identity>
  In particular the deficit from $N C$ is nonnegative.
])

#emph[Proof.] This is the conditional-draw identity used in the note~#c(4). Under either law, $x,a',r$ determine $w,e$. Take the endpoint of each new pair on the same side as $x_i$ for $w_i$ and the opposite endpoint for $e_i$. This works even when $x_i$ lies outside that pair. The original pair word is $a_i=\{x_i,e_i\}$. On positive $P$ atoms,
$
 frac(P(x,a',s,r),Q(x,a',s,r)) =
 (5\/2)^N frac(pi(a)q_(s) (r thin bar.v thin a),pi(a')q_(s) (r thin bar.v thin a')) P(w thin bar.v thin e,s,r).
$ <ratio>
The first likelihood in $Q$ is on $x$. It cancels the likelihood on the original word in #er(<history>). The denominator is positive because the second word came from this very row. The middle log ratio has mean zero by exchange of $X,W$. The last log has mean $-Y$. This proves the equality including when some probabilities vanish. Summing the complete kernels gives $Q_(X,A')=U_X ⊗ pi$. Dropping the messages proves the inequality. #endproof

Partition the blocks into disjoint groups $I$. Conditional entropy subadditivity gives
$
 N C-Y >= N ln 5 - H(X thin bar.v thin A')
 >= sum_I D_("KL") (P_(X_I,A'_I) thin ∥ thin U_(X_I) ⊗ pi_I).
$ <pieces>
Here $pi_I$ is the marginal of $pi$ on the group. The two draws can be dependent across all the groups. In particular, we may estimate just one group at a time #emph[after] making the joint draw. Redrawing separately before conditioning on all the messages would change the comparison.

== Which bit changes are possible? <switches>

First suppose the logical word on a tested group belongs to a code $L$ with certainty. On that group consider $x,a'$ and let $v=z(a')$. Try each endpoint of $a'_i$ as a possible loss distinct from $x_i$. Replacing the other endpoint by $x_i$ may change the edge color. Table~#link(<possibilities>)[2] exhausts the possibilities. Translations and multiplication by a unit modulo five take the example to any edge. Multiplication by two interchanges the colors but preserves a change.

#figure(
  table(columns: (1.45fr, 1.1fr, 1.1fr), align: (left, center, center),
    barline, table.header([Effect], [Names $x_i$], [Probability]), fine,
    [Only unchanged], [$0,1$], [$2\/5$],
    [Only changed], [$3$], [$1\/5$],
    [Both possible], [$2,4$], [$2\/5$], barline),
  caption: [The second pair is $\{0,1\}$. Probabilities are under the independent uniform word in #er(<pieces>).],
) <possibilities>

Let $j$ count the forced changes. Each codeword $z$ compatible with every observation is a candidate. If $d$ is its Hamming distance from $v$, give it weight $2^(j-d\/2)$. Write $f(x,a')$ for the largest candidate weight, taking zero if there are no candidates.

Under the true law the original color word is always a candidate. At a color change the two survivors and the loss are three different names. The edge between the survivors has exactly one of the two colors meeting at the loss. Thus exactly one of the two directions forces the change. At an unchanged position neither direction can force a change. Exchanging the draws sends $j$ to $d-j$ for the true word, and the true weight to its reciprocal. Its mean log is zero. The mean of $ln f$ is at least zero.

Compare the actual group marginal to the probability law proportional to $f$ times the group reference in #er(<pieces>). Nonnegativity of relative entropy gives a charge on that group of at least
$
 A_0=-ln bb(E)_(U_(X_I) ⊗ pi_I) f .
$ <deficit>
A unit weight for every candidate is also valid. Only a simultaneous exchange of the two whole survivor words was used. All charges for disjoint groups in #er(<pieces>) can be added.

== Positive amplitudes and arbitrary repetition <restoring>

For low use #er(<positive>). Adjoin a bit choosing code or cube in #er(<mixture>) to the #emph[probability calculation] for each independent collection. These bits are never read. Condition on the entire vector of bits #emph[before] drawing the second survivor. On every such branch the original kernels remain complete and the orientations fair before the first message.

Let $A_0>0$ now denote a lower bound for the sum of charges on one code collection, and let $B_0$ bound the cost $B$ on high. Cube collections can be left untested. For $r$ copies of low, #er(<pieces>) gives at least $r(1-beta)A_0$ in mean deficit after conditioning. Removing the conditioning increases the yield by at most $r h(beta)$. Inserting #er(<silent>) in #er(<gap>) therefore gives
$
 G(u,v) >= frac((1-eta)A_0-h(eta)-B_0,n)-D.
$ <master>
This uses $beta<eta<1\/2$ and has no dependence on the number of copies. The same accounting adds the respective bounds on independent collections of different lengths with one joint dialogue.

= Finite constructions <short>

== Finishing the example at eight <six>

Use #er(<positive>) on both lists from Section~#sec(<opening>) with $eta=0.001$. The common logical one-qubit matrix has diagonal entries $1\/2$ and off-diagonal entries $0.0005$. Even parity costs at most $B_0=ln 2$ by concavity. It has uniform proper projections and satisfies the strict entropy test #er(<initial>) also on all eight sites.

For the six words any two columns have cell counts $2,2,1,1$ in some order. Their joint entropy is greater than $4 ln(5\/4)$, hence sufficient on sets of size two to four. The minimum distance is four, so every projection onto at least five sites is injective and has entropy $ln 6>8 ln(5\/4)$. A single column is uniform. Mixing with the cube in #er(<mixture>) preserves these strict inequalities by concavity. The two global states differ. For instance the first two bits are both zero on two of the six words but on just one quarter of the even-parity words. After smoothing, the two probabilities still differ.

Here is a small calculation of the maximum in #er(<deficit>). At a fixed reference word (anchor) $v in L$ put $r(T)$ equal to the number of columns varying on a nonempty subset $T subset.eq L$. Apply inclusion and exclusion to the union of the events that a candidate has weight above a threshold, then integrate the threshold from zero to infinity. On an intersection this gives the smallest weight in $T$, with incompatible candidates assigned weight zero. Consequently
$
 bb(E)(f thin bar.v thin v)=(4\/5)^8
  sum_(emptyset != T subset.eq L) (-1)^(|T|-1)
   2^(-r(T)-max_(z in T) d(z,v)\/2).
$ <sixsum>
Here $d$ denotes Hamming distance. To see the factor, absorb $2^j$ into the probabilities in Table~#link(<possibilities>)[2]. Either constant bit choice receives total mass $4\/5$. A column varying on $T$ requires a free choice, of mass $2\/5$. The distance factor uses the largest distance on $T$.

The 63 terms after removing $(4\/5)^8$ sum to $(805+115 sqrt(2))\/512$ for four anchors and $79\/64+457 sqrt(2)\/1024$ for two. Averaging over the six anchors gives
$
 bb(E) f=frac(9183232+1878016 sqrt(2),16 dot 6 dot 5^8)<0.315711 .
$ <sixmean>
With $h(0.001)<0.008$ and $D<0.02042$, #er(<master>) yields
$
 G(u,v)>frac(-0.999 ln(0.315711)-0.008-ln 2,8)-0.02042>0.0359 .
$
Both inputs pass the same strict threshold on every subset despite the yield gap. The subset entropies themselves can differ.

== Shorter than 36 blocks <repetitions>

For lengths 9 through 35 retain even parity on high and the same $eta$ on both inputs. At ten, take the six-word code times a repeated independent bit on the last two sites, before applying #er(<positive>). At the other lengths, set $k=ceil(n\/3)$ and repeat $k$ independent bits in $3k-n$ pairs and $n-2k$ triples. These codes have distance at least two and uniform columns. A repeated bit adds $ln 2>3ln(5\/4)$ to the entropy of any subset meeting its group. Thus #er(<initial>) again passes on every subset.

Use unit weights on a repeated group of size $j$. A consistent choice is possible when either no changes or all changes are allowed. Subtracting the overlap, the reference probability is
$
 (4\/5)^j+(3\/5)^j-(2\/5)^j,
$
equal to 0.84 for pairs and 0.664 for triples. Add the negative log charges, using #er(<sixmean>) for the six-word factor at ten. At 9, 10, 11 and 13 the gaps exceed 0.038, 0.042, 0.043 and 0.046 respectively. Each of the other lengths follows from 9, 11 or 13 by appending triples. Each appended triple adds more than $3 dot 0.115$ to the lower bound on $n G(u,v)$ since $-0.999 ln(0.664)\/3-D>0.115$.

= Larger matching sets <long>

A binary code with high distance and uniform projections can make many small reductions agree. Using a sparse code on high, however, can consume the entire advantage in #er(<silent>). We use a different construction there. A function of only a few output bits controls all the amplitudes, and a change in a small set of input bits makes its two outputs independent on the same completions.

== High yield from a field product <high>

Use $ell$ active blocks, now viewed as logical bit positions. Choose binary linear forms producing two $a$-bit vectors $U,W$ and an $m$-bit vector $T$, with $a>=m$. The notation here is local to the construction. Require two properties.

+ On uniform completions of any fixed assignment of up to $t$ sites the three vectors are jointly uniform. This holds if the $2a+m$ rows are linearly independent and their span contains no nonzero word of weight at most $t$. Indeed the failure of full row rank after deleting those sites would give a combination supported there.
+ Every nonzero change on at most $t$ sites changes $U$ or $W$. Equivalently the common kernel of their $2a$ rows has no such word.

Identify $a$-bit vectors with the field of order $2^a$ in a binary basis. Let $P$ be a surjective binary linear map to $m$ bits and set
$
 J(z)=P(U W)+T, quad p=2^(-m).
$ <product>
For two distinct local assignments use the same uniform completion. The changes $u,w,t'$ to the three vectors are fixed. The output difference is
$
 P(u W + w U + u w)+t'.
$
At least one of $u,w$ is nonzero, so this difference is uniform by invertibility of field multiplication by a nonzero element. The original output is uniform even given $U,W$ because of $T$. It is independent of the difference. The two outputs are therefore independent and uniform.

For $eta>p$ take the following logical amplitudes with the same $eta$ as on low.
$
 u_z=2^(-ell\/2) lr((sqrt(eta)+sqrt(1-eta)
       frac(bold(1)_(J(z)=0)-p,sqrt(p(1-p))))).
$ <highvect>
Both possible values are strictly positive. Inside the parentheses the mean is $sqrt(eta)$ and the second moment is one on each set of completions. For two different assignments the cross moment is $eta$ by independence. These are precisely the sums in the partial trace, giving diagonal $2^(-j)$ and off-diagonal $eta 2^(-j)$ on $j<=t$ sites. This also proves normalization.

Every output has $2^(ell-m)$ preimages. Uniformity within each fiber gives $B_0=m ln 2$. On each set of $i>0$ sites, the small uniform projections and the chain rule imply
$
 H(Z_I) >= max(min(i,t),i-m)ln 2
 >= frac(i t,t+m) ln 2.
$ <highsub>
We use $t\/(t+m)>=2\/5$, so this exceeds $i ln(5\/4)$.

== Low yield from a weight enumerator <low>

Take $L$ to be a binary linear code of dimension $k$ with both its distance and that of its dual $L^perp$ greater than $t$. The dual consists of words orthogonal to all of $L$ under the binary dot product. The dual condition ensures uniform projections through $t$ sites. A dependent selection of at most $t$ generator columns would give a dual word of that weight. Thus #er(<positive>) gives exactly the same small reductions as #er(<highvect>).

At any reference word $v$ the candidate changes run through $L$. Bound the maximum by the sum of weights of compatible changes. Table~#link(<possibilities>)[2] gives a factor $alpha=4\/5$ at an unchanged bit and $gamma=(sqrt(2)+2\/sqrt(2))\/5=2sqrt(2)\/5$ at a changed bit. Thus
$
 bb(E) f <= S(L)=sum_(w in L) alpha^(ell-|w|) gamma^(|w|),
 quad A_0 >= -ln S(L)
$ <enumerate>
when $A_0$ denotes the actual charge in #er(<deficit>). Here $|w|$ is Hamming weight.

Set $mu=(alpha+gamma)\/2$ and $rho=(alpha-gamma)\/(alpha+gamma)$. The MacWilliams identity~#c(16) gives
$
 S(L)= 2^k mu^ell lr((1+ sum_(0!=v in L^perp) rho^(|v|))).
$ <dual>
Indeed expand the product of $mu(1+rho(-1)^(w_i))$ over positions and sum over $w in L$. A character indexed by $v$ cancels in pairs unless $v in L^perp$. The important feature is that the first term in #er(<dual>) is the same for every dimension-$k$ code. When we condition a random code on the two distance tests, we need a probability penalty only on the remaining sum.

== An explicit pair at 54 <example>

Take $ell=n=54$, $t=3$, $m=3$ and $eta=0.126$. For $R$ a subset of the residues modulo $d$, write $C_(d) (R)$ for the binary square matrix whose row $i$ has ones at $i+R$ modulo $d$, starting at zero. For low use the 18-by-54 generator
$
 [ I_(18) quad C_(18) (\{0,1,2,3,4\}) quad C_(18) (\{0,2,4,6,8\}) ] .
$ <matrixlow>
Each third is invertible. For the middle third a periodic bit string with every sum of five consecutive bits zero has period five by subtraction. Since five and 18 are coprime, the string is constant, hence zero. The last matrix is the square of the middle one over the binary field. Thus every $i$-column subset has rank at least $i\/3$ by its largest part in one basis. This gives the strict initial entropy comparison even after mixing with the cube. All 54 columns are distinct with odd weight, so no one, two or three sum to zero.

The following finite certificate determines the other distance and the weighted sum. Start both counters at zero. For each of the $2^18$ binary messages form its row combination in #er(<matrixlow>) and let $d$ be the weight. Add $2^(-ceil(d\/2))$ to the counter indexed by $d$ modulo two. The smallest nonzero weight is eight. The counters give
$
 S(L)=(4\/5)^54 frac(3774459681+2518522432 sqrt(2), 2^27) < 0.00032.
$ <weight54>

For high, start with the 27 outputs of
$
 [ I_(27) quad C_(27) (\{0,1,3\}) ]
$ <matrixhigh>
acting on the 54-bit column. Keep entries 24 through 26 as $T$. For $j=0,1,2$ add entry $24+j$ to entries $j,j+4,j+8$. Read the first and next twelve modified bits as $U,W$ in order. Use the polynomial basis modulo $x^12+x^6+x^4+x+1$ from degree zero upwards and project onto the first three bits. Trial division by the 126 monic binary polynomials of degrees one through six verifies irreducibility.

The triangular output change preserves the row span. Each original row has weight four and two distinct rows differ in at least four places. Every sum of rows has even weight, and the identity portion already counts the selected rows. Thus the span has minimum weight at least four. The 54 columns on the first 24 modified outputs are distinct and odd, as can be checked directly from #er(<matrixhigh>). This verifies both conditions in Section~#sec(<high>). Finally,
$
 G(u,v)>frac(-0.874ln(0.00032)-0.38-3ln 2,54)-0.02042>0.064 .
$
This gives an explicit pair independent of the existence proof below.


== Choosing the maps at every length <choice>

Table~#link(<params>)[3] lists all the parameters. Let $t=floor(q ell)$ and $V_t=sum_(j=1)^t binom(ell,j)$. The two rows require separate constructions.

#figure(
  table(columns: (auto, auto, auto, auto, auto, auto, auto),
    align: (left, center, center, center, center, center, right),
    barline, table.header([Range], [Active $ell$], [$q$], [$lambda$], [Low $k$], [High $m$], [$eta$]), fine,
    [$n>=36$], [$3floor(n\/3)$], [$1\/18$], [$1\/3$], [$ell\/3$], [$3$], [$0.126$],
    [$n>=500$], [$n$], [$0.11$], [$1\/2$], [$floor(ell\/2)-3$], [$4$], [$0.063$], barline),
  caption: [Parameters for the two long ranges. The exponent $lambda$ controls the number of small supports. Each $eta$ exceeds $2^(-m)$.],
) <params>

*Counting supports.* In the order of the table take $ell_0=36,500$ and $v_0=0.30,0.07$. We use
$
 V_t <= frac(1-q,1-2q) max_j Pr\{op("Bin")(ell_0,q)=j\}
     exp(ell h(q)) < v_0 2^(lambda ell).
$ <volume>
To see this, consecutive binomial coefficients going down from weight $t$ have ratio at most $q\/(1-q)$. Each word of weight $t$ has Bernoulli-$q$ probability at least $exp(-ell h(q))$. The largest binomial probability cannot increase on adding another independent trial, since convolution takes averages. At the two starting lengths the modes are 2 and 55. Substitution bounds the prefactors by the stated $v_0$, and $h(q)<lambda ln 2$ in both cases.

*High input.* Choose $2a$ a nearest even integer to $(ell-m)\/2$. Then $a>=m$. Pick a uniform ordered list of $2a+m$ linearly independent forms. Its span and the kernel of the first $2a$ forms are uniform subspaces of their respective dimensions, by invariance under changes of basis. A particular nonzero word belongs to a uniform $d$-space with probability $(2^d-1)\/(2^ell-1)<=2^(d-ell)$. The union bound for failing either condition of Section~#sec(<high>) is
$
 V_t (2^(2a+m-ell)+2^(-2a)) <= frac(5,2) 2^(m\/2) V_t 2^(-ell\/2) < 1.
$ <highfail>
The rounding factors are reciprocal numbers in $[1\/2,2]$, whose sum is at most $5\/2$. Equation~#er(<volume>) gives the last inequality. Hence a fixed choice works.

*Low input.* Concatenate three independent uniform ordered bases of binary $k$-columns and keep the first $ell$ columns. We have $2 k<=ell<=3 k$. The first basis gives dimension $k$ and the largest selected part in a basis gives rank at least $i\/3$ on any $i$ columns. This proves the subset test as at 54.

A fixed nonzero column selection sums to zero with probability at most $1\/(2^k-1)$. Expose a basis with a nonempty selection last. Its selected sum is uniform on the nonzero vectors. A fixed nonzero message gives independent uniform nonzero words on the three full bases. Even after truncation, the point probabilities are at most $(1-2^(-k))^(-3)2^(-ell)$. Take $c_0=1.01$, using $k>=12$. The probability of both distances exceeding $t$ is at least
$
 p_* = 1-c_0 V_t (2^(-k)+2^(k-ell)).
$ <good>
In the first row $p_*>1-1.01 dot 0.30(1+2^(-12))>0.69$. In the second, $ell\/2-k$ is 3 or $7\/2$, giving $p_*>1-1.01 dot 0.07(2^(7\/2)+1\/8)>0.19$.

In #er(<dual>) each nonconstant term has an indicator of dual membership. Its expectation conditioned on both distances can increase by at most a factor $1\/p_*$. Using $mu(1+rho)=alpha$, we find a single good code with
$
 S(L) <= 2^k mu^ell + frac(2^k,2^k-1) frac(alpha^ell-mu^ell,p_*)
      <= 2^k mu^ell + frac(c_0 alpha^ell,p_*).
$ <conditioned>
This choice precedes both messages. It works for every admissible strategy, at every repetition count.

*Rates.* Set $g=-ln mu-lambda ln 2$. In the two rows respectively $g>0.15,0.0349$. The decreasing quantity $(alpha exp(g))^ell$ is below 0.075 and 0.0001 at the starting lengths. Multiplying #er(<conditioned>) by $exp(ell g)$ therefore bounds the result by
$
  1+frac(1.01 dot 0.075,0.69)<1.11, quad
  frac(1,8)+frac(1.01 dot 0.0001,0.19)<0.13 .
$
Take $K=1.11,0.13$ and $h_0=0.38,0.24$ in the respective rows. Then $A_0>=ell g-ln K$ and $h(eta)<h_0$. Substitution in #er(<master>) gives an active gap per block greater than
$
  (1-eta)g-D-frac((1-eta)ln K+h_0+m ln 2,ell).
$ <rates>
The last numerator is positive in both rows, including the one with $K<1$. Evaluating at the two starting lengths gives lower bounds 0.03982 and 0.01007.

For the first row append $n-ell$ independent uniform plus vectors to #emph[both] logical inputs. Since 18 is divisible by three, $floor(ell\/18)=floor(n\/18)$. On subsets meeting the added sites the common logical reduction is the tensor product of #er(<common>) on the active sites and the corresponding pure plus factors. All subset entropy bounds persist. On each extra site high earns $b$ and we need only use the bound $C$ for low, by leaving the site untested in #er(<pieces>). Thus
$
 G(u,v)>frac(36,38)(0.03982+0.02042)-0.02042>0.0366 .
$
Indeed $ell\/n>=36\/38$ and $D<0.02042$. This covers the transition at lengths 36, 37, 38 and 39 without exceptions. The second row needs no padding. Together with Sections~#sec(<short>) and~#sec(<example>) this proves Theorem 1. #endproof

= A tradeoff for growing collections <trade>

The cost on high can tend to zero per block while the number of matched blocks grows proportionally. The following result also identifies a limitation of replacing the maximum by a sum on low.

#theorem(2, [Growing matched fraction], [
  Let $0<q<1\/2$, $h_(2) (q)=h(q)\/ln 2<=1\/2$, $a_0=log_(2) (5\/4)$ and $R=max(a_0,h_(2) (q))$. For all sufficiently large $n$ there are inputs matching $floor(q n)$ complete blocks as in Theorem 1 and passing the same subset entropy tests, with
  $
    Y_(0) (u_n)\/n -> b, quad
    liminf_(n->infinity) G(u_n,v_n) >= -ln mu - R ln 2-D.
  $ <curve>
])

The note~#c(4) gives limiting lower bounds above 0.1300 at $1\/18$ and 0.0145 at 0.11. In #er(<curve>), for $q=1\/18$ the right side exceeds 0.1379 nats per block. At $q=0.11$ it exceeds 0.01456. Even at $h_(2) (q)=1\/2$ it exceeds 0.0145. We give no upper limit on how many blocks one can match by other methods.

#emph[Proof.] Use $ell=n$ and $k=ceil(n R)$. In the argument for #er(<volume>), keep the largest binomial atom at length $n$ instead of bounding it by its value at the starting length. It is $O_(q) (n^(-1\/2))$ by Stirling's formula at a mode. Thus
$
 V_t=O_(q) (n^(-1\/2) 2^(n h_(2) (q))).
$
On high take $m=floor((log_2 n)\/2)$ and $eta=2^(1-m)$ for large $n$. Now #er(<highfail>) is $O_(q) (n^(-1\/4))$ even at the endpoint. The field has enough bits, $t\/(t+m)$ tends to one and $m ln 2=o(n)$ in #er(<silent>).

On low choose a $k$-by-$n$ matrix of independent fair bits. A nonzero message has uniform output, and a nonempty column sum is uniform. The probability of some nonzero message of output weight at most $t$ #emph[including zero], or some dependency on at most $t$ columns, is at most
$
 (V_t+1)2^(k-n) + V_t 2^(-k) = o(1).
$ <badrank>
On success the rank is $k$. Every set of $j<=t$ columns is independent, and every set of $j>=n-t$ columns has full rank by the first test. We have $k>a_0 n$ because $5^n$ cannot be a power of two.

For $t<j<n-t$ set $r=floor(a_0 j)$. The number of $r$-dimensional subspaces of binary $k$-space is at most $4 dot 2^(r(k-r))$. Divide the number of independent ordered lists by the number of bases of one subspace and use
$
 product_(i=1)^r (1-2^(-i)) >= frac(1,2) dot frac(3,4) lr((1-sum_(i>=3)2^(-i)))>1\/4 .
$
A given subspace contains the selected columns with probability $2^(-j(k-r))$. The chance that their rank is too small is at most $4 dot 2^(-(k-r)(j-r))$. Here
$
 (k-r)(j-r) >= a_(0) (1-a_0) j(n-j)>a_(0) (1-a_0)q^2 n^2 .
$
Even the union over all $2^n$ subsets has vanishing cost. The uniform code entropy on each nonempty subset of size $j$ exceeds $a_0 j$ bits. Mixing in the cube preserves the inequality.

Sum the weights in #er(<enumerate>) over messages, retaining multiplicities until the rank test. The expectation is $alpha^n+(2^k-1)mu^n$. Since the three tests pass with probability tending to one, some passing code achieves at most this expectation divided by that probability. The second term dominates since $alpha<2^(a_0)mu$. Thus $A_0>=n(-ln mu-R ln 2)-o(n)$. With $eta -> 0$, #er(<master>) proves #er(<curve>). #endproof

== A limit of the sum estimate <sharp>

At $h_(2) (q)<=a_0$ the right side of #er(<curve>) is sharp for the following proof strategy. Use #er(<positive>) on low with a uniform, possibly nonlinear code $L$ and $eta->0$. Require the initial subset tests. Use the silent bound #er(<silent>) on high, and on low replace the weighted maximum by a sum as in #er(<enumerate>). This limitation applies even if the log bound is taken separately at each anchor.

Indeed for $v in L$ put $S_v=sum_(z in L) alpha^(n-d(z,v)) gamma^(d(z,v))$. Let $T$ act on functions on the uniform binary cube by independently flipping each bit with probability $(1-sqrt(rho))\/2$. It preserves uniform measure and is self-adjoint. With $f=2^n bold(1)_L\/|L|$ and $M=|L|$, direct multiplication of the one-bit kernels gives
$
 T^2 f(v) = S_v \/ (M mu^n).
$
Every value of $T f$ is positive. By concavity of the log, with expectations under the uniform cube,
$
 bb(E)[f ln(T^2 f)] >= bb(E)[f T(ln(T f))]
 =bb(E)[(T f)ln(T f)] >=0 .
$ <sumlimit>
Consequently the mean of $-ln S_v$ over the code is at most $-ln(M mu^n)$. Taking the log after averaging the sums can only weaken that charge. To justify taking the log separately, condition the divergence in #er(<pieces>) on the new pair word. The tilt by the maximum gives the conditional mean log weight minus the log of its reference mean. Bound that reference mean by $S_v$, then average the log-weight term over the anchors to use exchange.

The initial whole-word test forces $H(Z)>n ln(5\/4)$. From #er(<mixture>) we also have $H(Z)<=ln M+h(beta)+beta n ln 2$. Hence $ln M>=n ln(5\/4)-o(n)$. Even setting the high cost to zero, the resulting certificate in #er(<master>) can give no larger limiting lower bound than $-ln mu-a_0 ln 2-D$. Theorem 2 reaches this value when $h_(2) (q)<=a_0$. Keeping the true maximum, adding other charges or changing the construction could improve the actual gap.


= Resources, finite error and channel rates <error>

== Concentrating the high inputs <concentrate>

The following estimate applies to the fixed parameters in Theorem 1. Take a list of independent high inputs with $N$ blocks altogether. It may contain collections of different sizes. At a fixed loss and transcript the Schmidt rank is the number of positive histories, at most $4^N$ in general. The comparison uses the entropy of these probabilities.

The high density on logical words relative to the uniform cube lies between $2^(-24)$ and $2^4$ per collection. For parity the smaller relative amplitude $c$ in #er(<positive>) is at least $eta\/2$ by rationalization. In #er(<highvect>) the smaller relative amplitude is
$
 sqrt(eta)-sqrt(frac((1-eta)p,1-p)) >= (eta-p)\/2 >= 1\/4000 .
$
Each high law is uniform on classes of cube probability at least $2^(-4)$, giving the other bound. The extra uniform sites have ratio one. Normalizing within the survivor box thus puts the posterior density relative to a uniform box between $2^(-28)$ and $2^28$ per collection.

Sample a Schmidt index for the probability calculation. Its surprise in bits, the negative binary logarithm of its conditional probability, is the sum of $N$ log side sizes and at most $N\/8$ corrections in $[-28,28]$. The side sizes are independent fair choices of two or three even conditional on all the edges and cuts. The corrections are independent across collections. The two sums can be dependent. Apply Hoeffding's inequality~#c(17) to each sum with slack $delta N\/2$. The first summands have range less than one and the others range at most 56. For mean surprise $M$ and $delta>0$ the lower tail at $M-delta N$ has probability at most $2 exp(-delta^2 N\/784)$.

Take $K=floor(M-delta N-1)>=0$. For each pure label mark the Schmidt probabilities greater than $2^(-K-1)$. Abort if the marked mass exceeds one half. Otherwise perform the two-outcome projection at Alice and abort on the marked part. In either case failure probability is at most twice the marked mass. On success each normalized probability is at most $2^(-K)$, so majorization~#c(18) gives exactly $K$ Bell pairs. With a product fallback the trace norm error is at most
$
 8 exp(-delta^2 N\/784)
$ <errorbound>
because the distance on a failed branch is at most two. Taking $delta->0$ with $delta^2 N->infinity$ suffices. The growing-$m$ choice in Theorem 2 uses the fixed-collection repetition limit of Lemma 1, independently of #er(<errorbound>).

== Accounting for the saved blocks <counts>

The protocol uses local operations and free classical messages. It requires neither a quantum side link nor initial shared entanglement. Allow $ceil(n log_2 120)$ bits for the preparation, $ceil(n log_2 10)$ for the balanced cuts, $n$ for Bob's sides and $ceil(n log_2 5)$ for the recovered losses. At eight these are 56, 27, 8 and 19 bits. For the general dialogue allow the ceiling of the binary logarithm of each alphabet size for the two messages instead of the balanced reply alone. Count announcements and the concentration protocol also use public messages. Two bits suffice for a count. In the split construction below add six bits for the designation and one for the membership test. The filters are ideal, and the existence proofs give no efficient procedure for finding their large matrices.

For survival $tau$ the probabilities of zero and two arrivals in Section~#sec(<input>) are $(1-tau)^2$ and $tau^2$. The former earns zero and the latter gives a maximally entangled state of rank ten. There is also an eight-site preparation~#c(2,3) with three uniformly and coherently labeled excitations. Upon one arrival, of probability $3tau(1-tau)^2$, Alice designates a triple containing exactly one occupied site. Give each of the $3 binom(5,2)=30$ eligible choices squared filter entry $1\/30$. Bob tests membership of the survivor in this triple. Conditional on the designation the occupied name in the triple and the pair in its complement are independently uniform. In the first case, of probability $1\/3$, the pair factors off, leaving a perfect qutrit pair. Otherwise the unused name factors off and a five-site block remains. Give other counts zero in this construction.

For yield $y$ in ebits per saved block the respective rates per channel use are
$
 R_(5) (tau) = frac(2tau(1-tau)y+tau^2 log_2 10,5),
 quad R_(8) (tau)= frac(tau(1-tau)^2(log_2 3+2y),8).
$ <slopes>
At fixed interior survival use $M'$ independent parent blocks. For each required category back off its frequency by $epsilon>0$ and round the count down, discarding surplus and incomplete collections. The two categories are the saved blocks and the separate maximally entangled pool. Take $epsilon$ below both positive category probabilities. The union bound for a shortage is $2exp(-2 M'epsilon^2)$. Add twice that probability to the trace norm bound on failure. Use the actual counts at the endpoints. Take the repetition limit and remove the slacks before the high-loss limit.

With all other branches kept equal, a gap $g_0$ in Table~#link(<guarantees>)[1] gives differences in the two leading coefficients exceeding $2g_0\/(5 ln 2)$ and $g_0\/(4 ln 2)$, respectively. These compare two fixed choices within each construction. They neither improve the leading three-rail coefficient $log_(2) (3)\/3$ nor settle the optimum at fixed survival. The assisted capacity results of Pirandola~#c(19) and the optimized-probe formula of Singh and Wilde~#c(20) concern different optimizations.

= Discussion <discussion>

The marginal data include the whole survivor system, and at the retained positions even an observer with the lost systems cannot see a difference. For the eight-block example the joint color event in Section~#sec(<six>) already distinguishes the density matrices on two complete positions. A different question is whether the labs themselves, with no access to the losses, can exploit more general operations before choosing the cuts. The proof of Lemma 2 uses the reply to reconstruct the same loss from either possible survivor. A coherent change of basis before that step need not preserve this property.

The example at 54 illustrates a second question. Can one give explicit families at a positive matched fraction and certify the weighted count directly from their structure? The subset rank test rules out concentrating too much dependence on a few coordinates. The character expansion in #er(<dual>) suggests looking for control of the low-weight part of the dual in addition to minimum distance.

#heading(numbering: none)[Reproducing the calculations] <check>

The finite steps are specified above. The #link(site)[project repository] supplies a three-file check. In the edition containing this paper, with CPython 3.12 or later and assertions enabled, run
#align(center)[#raw("python3 -IBS checks/matching/verify.py")]
The runner verifies its two inputs by SHA-256. Both use only the standard library. Allow a few seconds on a recent laptop.

#figure(
 table(columns: (auto, 1fr), align: left,
   barline, table.header([File], [What to check]), fine,
   [#raw("example.py")], [Section~#sec(<six>) and Section~#sec(<example>). All 378 intersections for the six words, the 54 columns in each construction, the field polynomial and the full weight enumerator over 262,144 messages.],
   [#raw("rates.py")], [The finite rates from eight, the 36–39 transition, uniform tails in #er(<rates>), values of #er(<curve>) and constants in the finite error estimate.], barline),
 caption: [The arithmetic checks complement the analytic argument. Neither program searches for the long codes or optimizes the measurement kernels.],
) <programs>

Decimals used as bounds are rational. The rate check reduces each log to powers of two and an argument $x in [1,2]$. For $z=(x-1)\/(x+1)$ sum $2sum_(j=0)^16 z^(2j+1)\/(2j+1)$ and bound the remainder by $9\/(4 dot 35 dot 3^35)$ since $z<=1\/3$. Square rational root bounds before use. The earlier #link(site+"/tree/"+revision+"/checks/marginals")[independent enumeration in the note] uses all $3^8$ compatibility patterns for each anchor in #er(<sixmean>).

#heading(numbering: none)[Contributions and review] <disclosure>

Chris Hadad selected the problem, directed the project, commissioned this paper and set the verification and disclosure requirements. OpenAI Codex, primarily GPT-6.3 Astra, developed the mathematical arguments, constructions and checks, examined the literature, and wrote and typeset the manuscript. Separate AI sessions reconstructed calculations and read the proofs. Some shared inputs or methods and can share errors. No human verification of the mathematics, external peer review, proof-assistant certification or laboratory implementation is claimed.


#heading(numbering: none)[References] <references>
#set text(size: 10.1pt, hyphenate: false)
#set par(leading: .49em, first-line-indent: 0pt, justify: false)
#let refitem(i, by, title, url, detail) = block(breakable: false, above: 5.5pt, below: 5.5pt)[
  #grid(columns: (1.95em, 1fr), column-gutter: .7em, align: (right, left),
    [\[#i\]], [#by, #link(url)[#title], #detail])
]
#let arx(id) = "https://arxiv.org/abs/" + id
#let pdf(id, page) = "https://arxiv.org/pdf/" + id + "#page=" + str(page)
#refitem(1, [D. Abdelhadi, T. Jochym-O'Connor, V. Siddhu and J. Smolin],
  [Adaptive channel reshaping for improved entanglement distillation],
  pdf("2410.22295v2",8), [#link("https://doi.org/10.1103/8kdf-37gp")[_Phys. Rev. Research_ *8*, 013018 (2026)]. See arXiv:2410.22295v2, Sec. 2.4.]) <r1>
#refitem(2, [C. Hadad],
  [One nonlinear bit versus complete linear reports in entanglement distillation],
  "https://zenodo.org/records/25457944", [Zenodo preprint (2026), #link("https://doi.org/10.5281/zenodo.25457944")[doi:10.5281/zenodo.25457944].]) <r2>
#refitem(3, [C. Hadad],
  [Extended proof record for five-site entanglement distillation],
  "https://zenodo.org/records/25458091", [Zenodo preprint (2026), #link("https://doi.org/10.5281/zenodo.25458091")[doi:10.5281/zenodo.25458091].]) <r3>
#refitem(4, [C. Hadad],
  [The same small quantum states can give different yields],
  archive+"damping/same-marginals.md", [research note with #link(archive+"damping/matched-small.md")[finite] and #link(archive+"damping/matched-long.md")[long] constructions, 20 December 2026. Git revision #raw(revision).]) <r4>
#refitem(5, [F. G. S. L. Brandão and J. Eisert],
  [Correlated entanglement distillation and the structure of the set of undistillable states],
  pdf("0709.3835v3",3), [arXiv:0709.3835v3 (2013), Theorem 1 and preceding discussion.]) <r5>
#refitem(6, [M. Navascués, F. Baccari and A. Acín],
  [Entanglement marginal problems],arx("2006.09064v5"), [arXiv:2006.09064v5 (2021).]) <r6>
#refitem(7, [M. Kandpal, Arvind and K. Dorai],
  [Neural networks learn to reconstruct multipartite entanglement from quantum marginals],
  arx("2609.04896v1"), [arXiv:2609.04896v1 (2026).]) <r7>
#refitem(8, [L. Lami, Y. Li, B. Regula, X. Wang and C. Zhu],
  [The cost of independence in quantum state preparation and channel simulation],
  pdf("2612.29274v1",4), [arXiv:2612.29274v1 (2026), Theorem 1. See also the concurrent results discussed in Sec. I.1.]) <r8>
#refitem(9, [N. Wyderka, R. Brinster, H. Kampermann, D. Bruß and T. V. Kondra],
  [Correlations do not decrease entanglement cost],
  arx("2612.27106v1"), [arXiv:2612.27106v1 (2026).]) <r9>
#refitem(10, [D. Goyeneche and K. Życzkowski],
  [Genuinely multipartite entangled states and orthogonal arrays],
  pdf("1404.3586v2",5), [arXiv:1404.3586v2 (2014), p. 5.]) <r10>
#refitem(11, [M. Rötteler and P. Wocjan],
  [Equivalence of decoupling schemes and orthogonal arrays],
  pdf("quant-ph/0409135v1",16), [arXiv:quant-ph/0409135v1 (2004), Theorem 10.]) <r11>
#refitem(12, [F. Shi, M.-S. Li, L. Chen and X. Zhang],
  [$k$-Uniform states and quantum information masking],arx("2009.12497v2"), [arXiv:2009.12497v2 (2020).]) <r12>
#refitem(13, [M. Bajalan and P. Boyvalenkov],
  [On irredundant orthogonal arrays],pdf("2506.03688v1",5),
  [#link("https://doi.org/10.1016/j.dam.2026.03.004")[_Discrete Appl. Math._ *387*, 199–208 (2026)]. See arXiv:2506.03688v1, Theorem 3.]) <r13>
#refitem(14, [C. H. Bennett, H. J. Bernstein, S. Popescu and B. Schumacher],
  [Concentrating partial entanglement by local operations], arx("quant-ph/9511030v1"),
  [#link("https://doi.org/10.1103/PhysRevA.53.2046")[_Phys. Rev. A_ *53*, 2046–2052 (1996)].]) <r14>
#refitem(15, [G. Lindblad], [Completely positive maps and entropy inequalities],
  "https://doi.org/10.1007/BF01609396", [_Commun. Math. Phys._ *40*, 147–151 (1975).]) <r15>
#refitem(16, [J. MacWilliams], [A theorem on the distribution of weights in a systematic code],
  "https://doi.org/10.1002/j.1538-7305.1963.tb04003.x", [_Bell Syst. Tech. J._ *42*, 79–94 (1963).]) <r16>
#refitem(17, [W. Hoeffding],
  [Probability inequalities for sums of bounded random variables],
  "https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf#page=5",
  [#link("https://doi.org/10.1080/01621459.1963.10500830")[_J. Amer. Statist. Assoc._ *58*, 13–30 (1963), Theorem 2].]) <r17>
#refitem(18, [M. A. Nielsen], [Conditions for a class of entanglement transformations],
  arx("quant-ph/9811053v2"), [#link("https://doi.org/10.1103/PhysRevLett.83.436")[_Phys. Rev. Lett._ *83*, 436–439 (1999)], Theorem 1.]) <r18>
#refitem(19, [S. Pirandola],
  [Improved two-way capacity upper bounds for amplitude-damping channels],
  "https://arxiv.org/html/2611.29650v2#S6", [arXiv:2611.29650v2 (2026), Sec. VI.]) <r19>
#refitem(20, [V. Singh and M. M. Wilde],
  [Two-way assisted quantum and secret-key capacities from bipartite state distillation],
  "https://arxiv.org/html/2612.25102v1#S3", [arXiv:2612.25102v1 (2026), Theorem 3.1.]) <r20>
