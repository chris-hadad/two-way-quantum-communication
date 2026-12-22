// One-file paper. No imports, external fonts or network resources.
// Use Python package typst 0.15.2 (embedded engine 0.15.1), bundled fonts,
// ignore_system_fonts=True and timestamp=1797897600. See the build guide.
#let title-text = "Projective simulation of qubit instruments and the limits of classical readout"
#let author-name = "Chris Hadad"
#let site = "https://github.com/chris-hadad/two-way-quantum-communication"
#let revision = "ddaeed79ba9f257948db8df6618b7ce417faeaae"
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
  "quantum instruments", "projective simulation", "qubit measurements",
  "joint measurability", "noise robustness", "quantum information"))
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

#let tr = math.op("tr")
#let Id = math.op("id")

#align(center)[
  #text(size: 18.5pt, weight: "bold")[Projective simulation of qubit instruments\
    and the limits of classical readout]
  #v(7pt)
  #text(size: 13pt)[#set super(baseline: -3.1pt)
    #author-name#footnote[OpenAI Codex developed the mathematics, software and manuscript under Chris Hadad's direction. The checks are internal and AI-assisted. See #link(<disclosure>)[Contributions and review].]]
  #v(3pt)
  #text(weight: "bold", fill: blue)[Draft 2] #h(.55em) 22 December 2026
]

#block(inset: (x: 1.5em), above: 9pt, below: 11pt)[
  #set text(size: 10.2pt)
  #set par(first-line-indent: 0pt)
  *Abstract.* A qubit instrument returns a classical label and a quantum state. Can one simulate both by a random projective measurement on the input, followed by a channel and classical processing of the result? An instrument that stores a second bit in its output passes the rank conditions of Khandelwal and Tavakoli, yet admits no such simulation. We give an exact replacement using a shared ensemble of complementary rays. The largest possible diamond norm error of the rank test is $1-sqrt(2/3)$. We characterize equality for this and three visibility bounds. For pure encodings of the second bit we determine two sharp trace-distance thresholds. For binary readouts the value is about 0.724745. Allowing all finite readouts lowers it to about 0.712216. The latter threshold has a computer-assisted proof. For sufficiently close distinct states, even one classical record suffices for every readout, although no simulator can return the required qubit. As the states approach coincidence, the maximum visibility under input depolarization tends to a value between 0.8370243 and 0.8370244. At coincidence it is one. We also compute distinct thresholds for a four-label example under specified white noise and recover the authors' three unsharp Pauli thresholds.
] <abstract>

= One bit now, one bit later <opening>

A detector announces a bit and leaves behind a qubit. Read the qubit in a fixed basis to get a second bit. What can the two bits together tell us about the detector?

For a real vector $n$ write $sigma_n=n dot sigma$ using the three Pauli matrices. At $|n|=1$ the projector $P_n=(I+sigma_n)\/2$ has rank one. Take perpendicular unit vectors $e,u_+,u_-$ along the $z,x,y$ axes. With two signs $a,b in {plus.minus 1}$, put
$
 h=1\/sqrt(3), quad c=sqrt(2\/3), quad n_(a b)=a h e+b c u_a, quad E_(a b)=P_(n_(a b))\/2 .
$ <tetra>
The four directions have pairwise inner product $-1\/3$. They sum to zero, so the four effects $E_(a b)$ sum to $I$. This is the tetrahedral measurement. Return $a$ and write $b$ in an orthonormal basis of the output qubit. On an input matrix $H$ the operation at label $a$ is
$
 T_a (H)=sum_b tr(E_(a b) H) #ket($b$)#bra($b$).
$ <flag>
Its classical effect is just $(I+a h sigma_e)\/2$. We could generate that bit by measuring along $e$ and sometimes flipping the result. Matching what the device leaves behind is harder.

Consider the simulation model of Khandelwal and Tavakoli~#c(1), Eq. (1). A random setting selects a projective measurement on the input qubit. Given the setting and the projective result we may apply an arbitrary quantum channel to the projected state and choose the classical label. Sample the classical relabeling for every possible result in advance. A nontrivial projective measurement now has two complementary rays. At each ray the normalized state is fixed. A further binary test, even one chosen using the label, only randomizes the name of that ray.

There is another possibility. A setting can use the identity projector and pass the #emph[entire] input to the channel. Its label is then fixed. A binary test after that channel pulls back to a binary measurement on the input. Its two effects are diagonal in one basis since they sum to the identity. Measuring in that basis and randomizing the answer suffices.

Thus in either case the two bits would have a simulation by a random projective measurement on the input with classical relabeling. Reading the output of #er(<flag>) gives exactly #er(<tetra>). Every nonzero positive summand of a rank-one effect has the same support as the effect. Every nontrivial setting with positive weight must therefore place both complementary rays on the list. No two listed rays are orthogonal. The identity alone cannot contribute to any of these rank-one effects either.

Yet #er(<flag>) passes the rank conditions. With the normalized Choi convention, output first, its two matrices are
$
 eta_a=frac(1,2) sum_b #ket($b$)#bra($b$) ⊗ E_(a b)^T .
$ <examplechoi>
Each is separable with trace $1\/2$, and the two reference marginals sum to $I\/2$. These are all the conditions for the single rank vector $(1,1)$. This disproves the sufficiency direction of Theorem 2 in~#c(1) under that paper's Eq. (1). The necessary direction, Theorem 1, stands.

== What the example leaves open <map>

The argument used a binary output test as a witness. One might try #emph[every] such test, allowing a different simulator each time. Section~#sec(<readouts>) gives the exact reach of that strategy for two nonorthogonal output states. For sufficiently close states even the collection of all finite readouts can miss the obstruction. Section~#sec(<cone>) treats the quantum output directly and proves the discontinuity in the abstract. For the exact finite-readout threshold the #link(<exact>)[appendix] completes the shorter argument in Section~#sec(<readouts>).

There is a sense in which a binary test #emph[is] complete. Among instruments passing the rank conditions, the ones with the largest possible error are exactly those from which a binary output test can recover a tetrahedral measurement after relabeling. Sections~#sec(<bounds>) and~#sec(<equality>) prove this for four measures of error. Sections~#sec(<white>) and~#sec(<pauli>) examine a four-label example where the rank test fails and a family of Pauli instruments where it succeeds.

The tetrahedron in #er(<tetra>) is standard, as is its threshold for simulation under input depolarization~#c(3,4,5). Our earlier note~#c(6) gave the two-bit example, a replacement condition, sharp bounds with equality cases and the two noise applications. Here we give a self-contained development and investigate what happens when the second bit can no longer be read perfectly. This also leads to a short conic test for a family of full instruments. We take no position on priority or on other applications of the proposed criterion.

= What one random choice has to supply <criterion>

An instrument is a finite list of completely positive maps $T_a$ from qubit matrices to matrices on a common finite-dimensional output, with trace-preserving sum. Equality is equality of maps, including on an input entangled with an untouched reference. For $Phi=(#ket($00$)+#ket($11$))\/sqrt(2)$ write $eta_a=(T_a ⊗ Id)(Phi Phi^dagger)$. Then $T_a (H)=2 tr_"ref" [(I ⊗ H^T) eta_a]$ and $sum_a tr_"out" eta_a=I\/2$. The transpose uses the displayed reference basis. A positive matrix with that channel marginal is the Choi matrix of a channel, as is seen by reshaping a vector decomposition into Kraus operators with a factor $sqrt(2)$.

Write $cal(P)$ for the simulable instruments. In formulas,
$
 T_a (H)=sum_(lambda,j) q_lambda p(a bar.v j,lambda)
 Lambda_(lambda j) (Q_(lambda j) H Q_(lambda j)).
$ <model>
Here $q$ is a probability law, the $Q_(lambda j)$ form a projective measurement for each $lambda$, $p$ is a stochastic rule and the $Lambda_(lambda j)$ are channels. A label cannot depend on a further result hidden in a channel. Permitting that would allow #emph[any] instrument by taking the identity projector and reading an internal outcome. We also exclude enlarging the input before the projective measurement.

As in Section~#sec(<opening>), $cal(P)$ is the convex hull of fixed-label channels and splits. A split measures $P_n,I-P_n$ and prepares any two states, one at each result, with distinct labels. Repeated labels give a fixed-label channel. Zero projectors can be dropped. Conversely the stated generators are available in #er(<model>). They form a compact set. In output dimension $D$ with $m$ labels, at most $4 m D^2 -3$ settings suffice by eliminating affine dependences in the space of Choi blocks with four real marginal constraints. In particular the hull is compact and allowing a continuous random setting does not enlarge it.

Let $cal(R)$ impose the rank conditions of~#c(1), Eq. (3). Each positive-weight piece, normalized by its weight, is one of the following.

+ A single label of rank two with a channel. The Schmidt-number bound two is automatic with a qubit reference.
+ Two distinct labels of rank one. The two Choi blocks are separable, have trace $1\/2$ each and have summed reference marginal $I\/2$. The Schmidt-number bound one is exactly separability, meaning a sum of positive products.

All other blocks of that piece vanish. Every split belongs to the second class, so $cal(P) subset.eq cal(R)$. The sufficiency argument after Eq. (16) of Supplement C in~#c(1), also Appendix C of~#c(2), treats the separate product decompositions as sufficient for a joint realization. At a given setting the two reference rays have to be complementary. Their separate averages need not admit that pairing.

#theorem(1, [Shared choice], [
  An instrument belongs to $cal(P)$ if and only if it admits a decomposition into fixed-label channels and the following pair contributions. For each unordered pair of distinct labels $a,j$ choose either order. Write $J_a,J_j$ for their Choi contributions #emph[including] the pair weight $q$, of trace $q\/2$ each. There must be one fully separable positive operator on two output copies and the reference whose respective output-reference marginals are
  $
    J_a, quad (Id ⊗ Theta)(J_j), quad Theta(H)=tr(H)I-H .
  $ <shared>
  The weights of all pieces must sum to one.
])

#emph[Proof.] A split contributes the product of the two prepared states and the transpose of its first ray, with weight half its setting probability. The map $Theta$ interchanges the two reference rays. Conversely decompose the extension into products on all three factors and refine the reference factors into rays. Normalize all factors to states. For a term of trace $w$ measure the transposed reference ray and its complement with setting probability $2w$, and supply the prescribed output states. These probabilities sum to $q$. Since $Theta$ is an involution, this gives both required contributions. Skip zero terms. No physical spin reversal is needed. #endproof

In #er(<shared>) the reference marginal common to the two blocks on the list has trace $q\/2$. Applying $Theta$ again to the second marginal shows that $tr_"out" (J_a+J_j)=q I\/2$ automatically. To swap the order, interchange the output factors and apply $Theta$ to the reference in every product term. Full separability is preserved. The involution here uses dimension two.

The test permits a new decomposition, including arbitrary fixed-label channels. Failure to pair the terms of one proposed decomposition alone would prove little. The example rules out every decomposition. With just one label, or with one-dimensional output, the two sets agree. In the latter case a two-label piece is simply a binary measurement, simulable in its eigenbasis. A one-dimensional input would allow arbitrary classical choices and preparations. Thus the input, output and label sizes of #er(<flag>) are minimal. Full separability in #er(<shared>) is an exact criterion, with no claim of an efficient general algorithm.

= What can be learned by measuring the output? <readouts>

Instead of the two basis states in #er(<flag>), use the pure states
$
 rho_b = frac(1,2)(I+g Z+b d X), quad
 0<=d<=1, quad g=sqrt(1-d^2).
$ <outputs>
Here $X,Y,Z$ are the output Pauli matrices. Write $T^d$ for the resulting instrument. The parameter $d=norm(rho_+ - rho_-)_1\/2$ is the trace distance of the two states. At $d=1$ we recover #er(<flag>) in the $X$ basis. They do not commute when $0<d<1$.

A #emph[readout] is a finite positive operator-valued measure (POVM) on the output, chosen separately at each label. We ask whether the joint input POVM of the label and the reading is a convex mixture of projective measurements with classical relabeling. Unless stated otherwise the mixture can depend on the requested readout. In particular the simulator need never hand back a qubit.

#theorem(2, [Classical readout], [
  The instrument $T^d$ belongs to $cal(R)$ for every $d$. It belongs to $cal(P)$ exactly at $d=0$.
  + For $d<=1\/2$ there is #emph[one] random projective measurement, with a fixed rule for the label, that works for all finite readouts by varying only the classical response to its record.
  + For $d<=1\/sqrt(2)$ every finite readout can be simulated, even requiring the two rays at each setting to carry opposite labels. That restriction makes the bound sharp.
  + Every binary readout can be simulated if and only if
    $d<=D=1\/c-1\/2=0.7247448713 dots.c$.
  + The largest distance at which every finite readout is simulable lies in $[0.712212811,0.712216033)$. A binary test at one label and three outcomes at the other suffice for the upper bound. Theorem 6 gives the exact value.
])

These bounds compare classical records. With more than two outcomes, even a simulable instrument can lead to a joint POVM beyond the reach of random projective measurements. Take the identity channel at a fixed label and use #er(<tetra>) as the readout. The implication in Section~#sec(<opening>) specifically uses two outcomes.

== Why the quantum state matters <obstruction>

The rank test still passes by #er(<examplechoi>) with $rho_b$ in place of the basis state. At $d=0$ simulate the label and prepare the constant output. For $d>0$ the two output vectors are linearly independent. So are the two reference vectors at each label. The span of their two paired products contains only those two product rays. Indeed invertible local changes of basis take this span to that of $#ket($00$),#ket($11$)$, where a diagonal coefficient matrix has rank one only on the two axes.

Every positive Choi summand must lie in that support. A split would therefore need complementary rays on the tetrahedral list, which has none. Fixed-label channels alone give only scalar label effects, whereas here they are $F_a=(I+a h sigma_e)\/2$. This proves the instrument assertion.

For contrast take $d=1\/2$. The two states have Bloch vectors $(plus.minus 1\/2,0,sqrt(3)\/2)$. We will simulate any later test with a record that reveals $b$ on half the trials and records an erasure on the rest. This is the classical comparison of Matsumoto~#c(12), with the additional requirement that the record itself be produced by projective measurements on the input.

More generally, fix a readout. At each label the two conditional reading laws given $b$ have total variation at most $d$. This follows by testing the positive and negative parts of $rho_+ - rho_-$. Select a common subdistribution of mass $1-d$ under their pointwise minimum. It therefore suffices to simulate the six effects
$
 d E_(a b) quad "and" quad (1-d) F_a ,
$ <erase>
where the latter retain only $a$. At weight $d\/2$ per fine name, measure its ray and assign the other ray to the opposite coarse label. This spends $d F_a$ on each coarse effect since the two rays at the opposite label sum to $2 F_(-a)$ and $I-F_(-a)=F_a$. For $d<=1\/2$ the remaining $(1-2d) F_a$ are available by the ordinary binary measurement. Sample the normalized common part on a coarse result and the normalized residual on a fine result, ignoring events of zero weight. The response may depend on the whole readout. There is no requirement that the responses for different tests come from any one list of output states.

== A score test for both labels <compatibility>

We now let the simulator depend on the requested readout. To prove a threshold we have to control every such request, including biased tests chosen differently at the two labels.

First, three outcomes per label suffice for the question about all finite readouts. Replace the reading effects by their real parts in the basis of #er(<outputs>). This preserves positivity, normalization and both reading laws. Real symmetric qubit matrices form a space of dimension three. Given more than three nonzero effects, a real linear dependence permits rescaling them in either direction, keeping the sum fixed, up to the first zero in each direction. Both endpoints are POVMs, and their mixture recovers the real effects. Iterate and combine independently at the two labels.

Give each name $i$, including the label, a center $V_i$ in three real dimensions and a real number $r_i$. Score its input effect $p I+sigma_x$ by $V_i dot x-r_i p$. The maximum total score on projective measurements with classical relabeling is
$
 frac(1,2) max_(i,j) (|V_i-V_j|-r_i-r_j) .
$ <supportformula>
Indeed choose two names and optimize the measurement axis. Include $i=j$ for a constant assignment. If we require opposite labels, just take the maximum over such pairs. A joint input POVM fails simulation exactly when some score is positive on it with
$
                         |V_i-V_j|<=r_i+r_j
$ <balls>
on every allowed pair. This is finite-dimensional separation from a compact convex hull. Subtracting the maximum from a score only adds the same constant to every $r_i$, since $sum_i p_i=1$. For the unrestricted test the $r_i$ are thus nonnegative radii of pairwise intersecting balls. For opposite labels alone an individual $r_i$ may be negative.

Within each label $a$ suppress the name index and write
$
 t=a e dot V, quad s=r-h t, quad w=t-h r, quad v=c u_a dot V .
$ <coordinates>
Use primes at the other label. The following estimate reduces the score of an arbitrary output measurement to two variances.

#lemma(1, [Active centers], [
  At distance $d>0$, twice the score from a single label is at most
  $
                d x-overline(s), quad x^2=op("Var")(v)-op("Var")(s)>=0 .
  $ <active>
  Here $x$ denotes the nonnegative square root. The bars and variances use a probability distribution on at most three of its names. At each selected name, with $delta=s-overline(s)$,
  $
    (v-overline(v))^2=delta^2+2(x\/d)delta+x^2, quad d x+delta>=0 .
  $ <activepoint>
])

#emph[Proof.] Write a reading effect as $q(I+sigma_l)$ in output coordinates, $|l|<=1$. Its probability on $rho_b$ is $q(1+g l_z+b d l_x)$. The joint input effect therefore equals
$
 frac(q,2)[(1+g l_z)(I+a h sigma_e)+c d l_x sigma_(u_a)] .
$ <jointread>
The doubled score at this name is $q(-s+C dot (l_x,l_z))$, with $C=(d v,-g s)$. Since the weights $q$ sum to one and the weighted directions sum to zero, we may subtract the same vector from all $C_i$. Twice the score from the label is at most
$
                  lambda=min_Z max_i (|C_i-Z|-s_i).
$ <auxcenters>
A minimizer exists by coercivity. It lies in the convex hull of the active centers. Otherwise moving toward the nearest point of that hull decreases every active distance while the rest have slack. Write $Z$ as the mean of at most three active centers by eliminating affine dependences in the plane. For these weights,
$
 (lambda+overline(s))^2=op("Var")(C)-op("Var")(s)
                         =d^2 [op("Var")(v)-op("Var")(s)].
$
Indeed square $|C_i-Z|=lambda+s_i$ and average. The mean distance is nonnegative. Substitute $lambda+overline(s)=d x$ back into the individual equations to obtain #er(<activepoint>). #endproof

== What the pairwise inequalities force <opposite>

Use #emph[any] probabilities on the names at the two labels for which the variance differences in #er(<active>) are nonnegative. Write their square roots as $X_1,X_2$ and put $R=EE s+EE s'$. Here $EE$ denotes expectation using the indicated probabilities. Let $Pi$ project onto the plane perpendicular to e.

For opposite labels, the height difference of the two centers is, up to sign, $t+t'$. Using $1-h^2=c^2$ and #er(<balls>) gives
$
 s+s'>=0, quad
 (s+s')^2>=(w+w')^2+c^2 |Pi(V-V')|^2 .
$ <cross>
Average independently on the two sides. Use $c^2 op("Var")(Pi V)>=op("Var")(v)$, and likewise at the other label, with vector variances defined by squared Euclidean distance. It follows that
$
 R>=0, quad X_1^2+X_2^2+(EE w+EE w')^2<=R^2 .
$ <crossbound>

We can now prove the opposite-label claim. Even allow a different pure-state pair at each label with distances $d_1,d_2$. Each can be put in the form #er(<outputs>) by a choice of output basis. Use the probabilities of Lemma 1 independently, so twice the total score is at most
$
 d_1 X_1+d_2 X_2-R<=0 quad "if" quad d_1^2+d_2^2<=1 .
$
Zero distances follow by a limit inside the quarter disk and compactness. Conversely, read $X$ at each label in its own output frame. At sign $j in {plus.minus 1}$ on label $a$ take $V=a t e+j d_a u_a$, writing $d_a$ for that label's distance, and use a common $r=sqrt(4t^2+d_1^2+d_2^2)\/2$. The cross inequalities hold. Writing $b=sqrt(d_1^2+d_2^2)$, the total score is $h t+c b^2\/2-r$. At $t=h b\/(2c)$ this equals $c b(b-1)\/2$, positive for $b>1$. This proves sharpness. The opposite-label calculation works more generally for any $0<=h<1$ with $c=sqrt(1-h^2)$ in #er(<tetra>).

There is also a formulation in terms of joint measurability~#c(7,8,15). Reverse the negative label's list of joint input effects using $Theta$. Both lists now sum to $F_+$. Conjugate each by $F_+^(-1\/2)$ to obtain two POVMs. An opposite-label simulation is equivalent to a joint POVM with those two marginals. Each split contributes one common term to the aligned lists. Conversely undo the conjugation on a joint array and decompose each entry into weighted rays. For each term $p P$ measure $P,I-P$ with probability p and use the cell's two indices at the two labels. The probabilities sum to $tr F_+=1$.

Now allow arbitrary labels, returning to the original tetrahedron. Inequalities within one label yield a further constraint. For two of its names,
$
 (v_i-v_j)^2-(s_i-s_j)^2
 <=4c^2 r_i r_j-(w_i-w_j)^2 .
$
Indeed square #er(<balls>), subtract the squared height difference, multiply by $c^2$ and use #er(<coordinates>). With weights $b_i$ on at most $n$ names this gives
$
 X_1^2<=4c^2 sum_(i<j) b_i b_j r_i r_j
       <=2c^2 (1-1\/n)(EE r)^2 .
$
Thus $c^2 EE r>=L_n X_1$ with $L_2=c$ and $L_3=1\/sqrt(2)$ for at most two and three names respectively. Since $s+h w=c^2 r$, #er(<crossbound>) implies
$
 L_n X_1+L_(n') X_2<=R+h sqrt(R^2-X_1^2-X_2^2).
$ <geometrytest>
Use $n$ and $n'$ as upper bounds on the two support sizes. In #er(<crossbound>) and #er(<geometrytest>) we may replace $R$ by any larger number.

== The exact binary threshold <binary>

For two binary readings #er(<geometrytest>) gives
$
                     R>=D(X_1+X_2), quad D=1\/c-1\/2.
$ <binarybound>
Indeed $X_1^2+X_2^2>=(X_1+X_2)^2\/2$ and $c=D+h sqrt(D^2-1\/2)$. With the probabilities of Lemma 1, twice the total score is at most $d(X_1+X_2)-R$. Thus $d<=D$ suffices. To see necessity read $X$ at both labels. For sign $j$ on label $a$ take $V=a e\/sqrt(2)+j u_a$ and $r=1$. The distance between any two distinct centers is two. The total score $h\/sqrt(2)+c d-1$ is positive above $D$.

We also need the case of two names against three. Put $l=(c+1\/sqrt(2))\/2$, $b=(c-1\/sqrt(2))\/2$ and
$
 d_0=0.712212811 .
$
Move $b(X_1-X_2)$ in #er(<geometrytest>) to the right. By Cauchy,
$
 l(X_1+X_2)<=R+sqrt(h^2+2b^2)sqrt(R^2-(X_1+X_2)^2\/2).
$ <twothree>
In particular $R>d_0 (X_1+X_2)$ for $X_1+X_2>0$, since
$l>d_0+sqrt(h^2+2b^2)sqrt(d_0^2-1\/2)$.
The last strict comparison has margin over $1.9 dot 10^(-9)$. The difficulty left is that both distributions of Lemma 1 could use three names.

== Three names at both labels <shifts>

We prove sufficiency for all finite readouts at $d=d_0$. Suppose a score separates. On the two active distributions let $x<=y$ be the two square roots of the variance differences and $S=overline(s)+overline(s')$. By Lemma 1 and #er(<crossbound>), $0<=S<d(x+y)$. Rescale the scores to make $d(x+y)=1$. Set
$
 m=1\/(2d), quad k=1-2m^2, quad K=1-x^2-y^2 in [0,k].
$ <normal>
Then $x<=m<=y$. Call the sides A and B in that order. We will vary the weights on each side, keeping its mean of $v$ fixed. These weights are just a way to test the score.

On side A, decompose the active distribution into a mixture of distributions on at most two of its names with the same mean $overline(v)$. This follows by linear dependence with fixed mass and first moment. The shifts of the mean of $s$ average to zero. Select a nonpositive and a nonnegative shift, $-p_A,q_A$, from this decomposition, allowing zero. Likewise select $-p_B,q_B$ on the other side. Include the original distributions as options with shift zero.

For any such change with shift $xi$ on side A the new variance difference is
$
                    X(xi)^2=x^2+2 x xi\/d+xi^2.
$ <shiftval>
Here and below we use nonnegative square roots. Indeed average #er(<activepoint>) with the changed weights and subtract the new variance of s. The right side is nonnegative. At each selected point we have $d x+delta>=g |delta|$ by #er(<activepoint>), so $delta>=-(1-g)x\/d$, the larger root of that quadratic. The same argument gives $Y(eta)$ for shift $eta$ on B. This reasoning includes interpolations between the selected choices.

Apply #er(<crossbound>) with $R=1+xi+eta$, larger than the actual $S+xi+eta$. In particular
$
 0<=K+2(1-x\/d)xi+2(1-y\/d)eta+2 xi eta .
$ <shiftbound>
We show that the selected shifts obey
$
          p_A<0.05, quad q_B>0.20, quad p_B>0.13, quad q_A<0.13 .
$ <fourshifts>
The point of these estimates is that #emph[either] of the two choices with at most two names on A can then be balanced by a mixture on B.

*The larger side.* Use $q=q_B$ against the unchanged A distribution. For any $a<=y$ with $a>0$ define
$
 F_a (q) &= c sqrt(a^2+2a q\/d+q^2)+(2m-a)\/sqrt(2) \
 &quad -1-q-h sqrt(k+2max(0,1-a\/d)q).
$ <endpoint>
By #er(<geometrytest>) with the binary coefficient $c$ on side B, $F_a (q)<=0$. Indeed the first line increases in $a$ since the square root has derivative at least one and $c>1\/sqrt(2)$. We enlarged the last radicand using $K<=k$ and $a<=y$.

At $a=m$, both endpoint values on $[0,0.20]$ exceed 0.0006. Throughout the interval the second derivative is at most
$
 -frac(c m^2 (1\/d^2-1),(m^2+0.4m\/d+0.04)^(3\/2))+h sqrt(k)<0
$
by differentiation and $1-m\/d=k$. Hence $q_B>0.20$. If $y>=m+0.025$, #er(<shiftbound>) forces $q_B<0.35$ since $k+0.7(1-(m+0.025)\/d)<0$. But $F_(m+0.025)$ is concave and exceeds 0.003 at both endpoints of $[0,0.35]$. Thus $m-0.025<x<=m<=y<m+0.025$, in particular $x>0.677$ and $y>0.702$.

*The other shifts.* Substituting $-p_A,q_B$ in #er(<shiftbound>) now gives
$
 p_A<=frac(k(1+2q_B),2(k+q_B))<0.05 .
$
For the two negative shifts define the loss from linearization
$
 H(t,p)&=t-p\/d-sqrt(t^2-2t p\/d+p^2) \
 &=frac((1\/d^2-1)p^2,t-p\/d+sqrt(t^2-2t p\/d+p^2)).
$ <loss>
For $t>=0.677$, $|p|<=0.13$ the denominator is positive and smallest at $t=0.677$, $p=0.13$. Thus $H(t,p)<=1.1p^2$. If $p_B<=0.13$ the combined loss is at most
$
 H(0.677,0.05)+H(0.702,0.13)<0.019<0.82(1\/d-1\/D).
$
Then $X(-p_A)+Y(-p_B)>(1-p_A-p_B)\/D$, contradicting #er(<binarybound>). Hence $p_B>0.13$. Finally let $z=0.025\/d$. Apply #er(<shiftbound>) to $q_A,-p_B$ and use $1-y\/d>k-z$, $1-x\/d<k+z$. This gives
$
 q_A<=frac(k-2(k-z)p_B,2(p_B-k-z))<0.13
$
since the fraction decreases for $p_B>=0.13$. This proves #er(<fourshifts>). Each numerical comparison here follows, for example, by bracketing square roots between consecutive multiples of $10^(-15)$.

*Balancing.* For each $xi=-p_A,q_A$ mix the two B distributions to shift their mean by $-xi$. This still uses at most three names on B. Apply #er(<geometrytest>) with $R=1$,
$
 c X(xi)+Y(-xi)\/sqrt(2)<=1+h sqrt(K+2(y-x)xi\/d-2xi^2).
$
Average the two choices of $xi$ with weights giving mean zero. Write $M=EE xi^2$. By #er(<loss>) the left side averages at least $c x+y\/sqrt(2)-2M$. By concavity the right side averages at most
$
           1+h sqrt(K-2M)<=1+h sqrt(K)-4M
$
since $h>4sqrt(k)$. If $K=0$ we necessarily have $M=0$. We have recovered #er(<geometrytest>) at $x,y,R=1$ with the binary and ternary coefficients. Now #er(<twothree>) forces $1>d_0 (x+y)=1$, a contradiction.

== Five joint outcomes near the threshold <ternary>

Use $m$ now for a shape parameter. At the positive label read $X$. At the negative label use the three effects $q_i (I+sigma_(v_i))$ with
$
 v_(plus.minus)=(plus.minus sqrt(1-m^2),0,-m), quad
 q_(plus.minus)=1\/[2(1+m)], quad v_0=(0,0,1), quad q_0=m\/(1+m)
$ <trine>
for $0<m<1$. They are positive and sum to $I$. Here $a$ will denote a positive parameter in place of a label. Let
$
 q=frac(a,1+a+sqrt(6a)), quad t_1=sqrt(2a q+q^2), quad t_2=sqrt(2q+q^2).
$
Here $t_1+t_2=sqrt(2a)$, as can be checked by squaring
$t_(1,2)=(a minus.plus (1-a)q)\/sqrt(2a)$.
Take centers and radii in #er(<balls>) in the order of the two positive-label outcomes, then the two signs and zero at the negative label,
$
 (t_1 e plus.minus a u_+,a), quad (-t_2 e plus.minus u_-,1), quad (0,q) .
$ <trinescore>
All ten distances equal the respective sums of radii. Substitution in #er(<jointread>) gives the total score multiplied by $2(1+m)$,
$
 A+c d sqrt(1-m^2)+m B, quad A=(c d-1)a+h sqrt(2a)-1, \
 B=A+(1+g)(1-h t_2-q).
$ <ternscore>
At $a=0.331459$, $m=0.493545$, $d=0.712216033$ this exceeds $2 dot 10^(-10)$ by square root bounds to fifteen decimal places. A simple illustration takes $a=1\/3$ and $m=1\/2$, the ordinary trine at the negative label. Six times the total score then equals $(sqrt(2)+c)d+(2-sqrt(2))g-2$, positive already at $d=0.71225$.

The set of distances where every finite readout is simulable is closed by compactness for each fixed request. It is an initial interval. Indeed a pair of pure states at a smaller distance is obtained by a channel from the original pair. Choose phases for real nonnegative overlaps and append environment vectors to the desired pair with overlap equal to the old overlap divided by the strictly positive new one. The Gram matrices now agree, so an isometry followed by discarding the environment suffices. Pull back the requested tests. Thus the upper endpoint lies in $[0.712212811,0.712216033)$. This proves the interval asserted in Theorem 2. #endproof

= A jump in the noise needed for simulation <cone>

The two output states in #er(<outputs>) can be nearly identical. A slight change of the output would then make the instrument simulable. What if we can change only the input? Write
$
 D_v (H)=v H+(1-v) tr(H) I\/2, quad
 V(d)=max {v in [0,1] : T^d compose D_v in cal(P)} .
$ <vis>
Composition with a channel on the output preserves simulation. The pure-state conversion in Section~#sec(<ternary>) therefore makes $V$ nonincreasing in $d$.

#theorem(3, [Input visibility], [
  The value at zero is $V(0)=1$. For every $d>0$ an exact second-order cone test determines $V(d)$, and
  $
    0.8370243 < lim_(d arrow.b 0) V(d) < 0.8370244 .
  $ <jump>
  Here the limit is from positive distances. At $d=1$ the value is $c$.
])

In particular every $0<d<=1\/2$ gives an instrument for which one classical simulation suffices in the sense of #er(<erase>), yet depolarizing the input by 16% is still insufficient for simulation of the instrument. For example at $d=1\/100$ the simulator still needs more than 16% input noise, though the labeled channel is within $0.01001$ of the one at zero in full diamond norm. Replacing each output by the limiting state changes the full labeled channel by at most $sqrt(2-2g)$ in diamond norm. Indeed retain the fine outcome first. The difference of the two preparation channels has norm at most the largest trace norm difference of a pair of preparations, by summing over the classical blocks, with an arbitrary reference. For a general operator first pinch to these blocks, a contraction as an average of diagonal unitary conjugations. This bound is $sqrt(2-2g)$ by the Bloch formula. Forgetting the fine name can only contract the norm.

== An exact test on two Choi blocks <conetest>

Use the right-handed input frame $(u_a,w_a,a e)$ at label $a$, with $w_a=(a e) times u_a$. Thus $w_+=u_-$ and $w_-=u_+$. Denote its Pauli matrices by $X_a,Y_a,Z_a$. In each conjugate reference frame consider instruments of the form
$
 8 eta_a =& I ⊗ I+A Z ⊗ I + L I ⊗ Z_a^T + M Z ⊗ Z_a^T \
             &+N X ⊗ X_a^T+ O Y ⊗ Y_a^T ,
$ <frame>
with common real coefficients across labels. The transpose matters. In these coordinates the four diagonal entries $p$ of $8 eta_a$ and the two real entries between complementary basis vectors, in $00,01,10,11$ order, are
$
 p=(1+A+L+M,1+A-L-M,1-A+L-M,1-A-L+M),
$
$
 j+k=(N+O,N-O).
$ <corners>
The plus sign in the first corner uses $Y^T=-Y$ in the standard frame. The pairs $j,k$ will record the contributions of channels and splits respectively. We give a criterion for this entire form, including nonzero $O$.

#lemma(2, [Channel and split], [
  Simulation is equivalent to a decomposition $p=f+s$ into two nonnegative vectors and a decomposition #er(<corners>) into two real pairs satisfying
  $
   f_1+f_3=f_2+f_4, quad j_1^2<=f_1 f_4, quad j_2^2<=f_2 f_3, \
   k_1^2+k_2^2 <= min(s_1 s_4,s_2 s_3).
  $ <soc>
])

#emph[Proof.] Average the two matrices $8 eta_a$ in their respective frames. This averaging gives the displayed common matrix. A fixed-label channel contributes four times its normalized Choi matrix to the average before weighting. Its reference marginal is scalar. Keeping its diagonals and the real parts of the two corners gives the first line of #er(<soc>) by positivity of the two principal blocks.

For a split write the positive label's input ray direction as $z e+t u_+ + r u_-$, where $t^2+r^2=1-z^2$. Give the two outcomes arbitrary output Bloch vectors $(x_a,y_a,z_a)$, and put $u=(z_+ + z_-)\/2$. Both local input heights are $z$. The averaged diagonal is the product table $(1 plus.minus u)(1 plus.minus z)$ with the two signs independent. Its two transverse correlations are
$
 N=(t x_+ - r x_-)\/2, quad O=(r y_+ - t y_-)\/2.
$
Their contribution to the squared corner norm is $2(N^2+O^2)<=(1-z^2)(1-u^2)$ by Cauchy, since the sum of the squared transverse output lengths is at most $2(1-u^2)$. The right side equals either product of opposite diagonal entries. Each inequality $norm(k)^2<=s_i s_j$ with nonnegative factors is preserved under addition by the triangle and Cauchy inequalities. This proves necessity even for settings with no symmetry.

Conversely the matrix with diagonal $f$ and corners $j$, zero elsewhere, is positive by its two blocks and has scalar reference marginal. Use one channel per label, of setting probability $(sum_i f_i)\/8$ each, normalizing the matrix to trace one. Omit zero terms throughout.

For the split portion, shrink the entries of each opposite diagonal pair proportionally until its product equals $norm(k)^2$. Use the zero subtable if $k=0$. The resulting nonnegative table has determinant zero and is a product. The remaining individual cells are products too, with zero corners. Divide each product table and its assigned corners by its weight, the sum of its four entries divided by four. It remains to realize a table $(1 plus.minus u)(1 plus.minus z)$ with correlations $N,O$ obeying $2(N^2+O^2)<=(1-z^2)(1-u^2)$.

Put $l=sqrt((1-z^2)\/2)$ and choose independent uniform signs $i,j'$. Use the plus ray in direction $z e+l(i u_+ + j' u_-)$ and the complementary ray. The respective output vectors are
$
 (i N\/l,j' O\/l,u), quad (-j' N\/l,-i O\/l,u).
$
At $l=0$ take both transverse coordinates zero. These are valid vectors, and sign averaging cancels the unwanted components at each label separately. This realizes the original pair of matrices. All setting probabilities sum to one. #endproof

== The limit from distinct states <limit>

For $T^d compose D_v$ the coefficients in #er(<frame>) are $(g,h v,g h v,c d v,0)$. For $d>0$ divide the top two diagonal entries by $1+g$, the bottom two by $1-g$, and the corners by $d$. This rescales both sides of every product inequality equally. Write $(a,b,p,q)$ for the rescaled channel diagonal and use $j$ now for its rescaled corners. Put $x=1+h v$, $y=1-h v$, $m=c v$. The test is
$
 0<=(a,b,p,q)<=(x,y,x,y), quad (1+g)(a-b)+(1-g)(p-q)=0, \
 j_1^2<=a q, quad j_2^2<=b p, \
 (m-j_1)^2+(m-j_2)^2<=min((x-a)(y-q),(y-b)(x-p)).
$ <scaled>
All vector comparisons are entrywise. A product bound $norm(w)^2<=u t$ with $u,t>=0$ is the cone inequality $norm((2w,u-t))<=u+t$. Thus maximizing $v$ in #er(<scaled>) is a small convex program. Counting the four diagonals, two corners and $v$ gives seven real variables. Every smaller visibility follows by mixing with the completely depolarized input.

At $g=1$ the #emph[rescaled] program imposes $a=b$. Denote its optimum by $v_*$, retaining $0<=v<=1$. The variables are bounded, so a convergent subsequence as $d$ tends to zero from above gives the upper bound $v_*$ on the limit. Mix an optimizer at $g=1$ with any positive fraction less than one of the point $v=0$, all four channel diagonals $1\/2$, $j=0$. All inequalities now have slack. For $g$ close to one replace $b$ by $a+(1-g)(p-q)\/(1+g)$. This restores the equality while preserving feasibility. Let the mixing fraction tend to zero. The limit is therefore $v_*$. At $d=0$ the rescaling is singular. The constant preparation gives $V(0)=1$ directly.

Here are short certificates of #er(<jump>). Decimals in tests are rational. At $v=0.8370243$ take $a=b=0.34683661$, $p=0.72166180$, $q=0.40287708$, $j_1=sqrt(a q)$ and $j_2=sqrt(b p)$. Both last product bounds have slack greater than $5 dot 10^(-8)$. We can increase $v$ slightly keeping these choices fixed.

For the other direction use
$
 (L,R) &= (0.860717084,0.509083589), \
 (s,t,u,w) &= (0.080019274,1.581964666,0.352926854,0.798613435).
$
They satisfy $L^2+R^2<1$, $sqrt(s w)+sqrt(t u)>1$ and $s+t>L^2\/w+R^2\/u$. Thus
$
 2m(L+R)<=(s+u)x+(t+w)y .
$ <upper>
Indeed $2(L j_1+R j_2)<=(L^2\/w+R^2\/u)a+w q+u p$. Twice the weighted sum of the remaining corners is at most twice their norm and hence at most $s(x-a)+w(y-q)+t(y-b)+u(x-p)$ by #er(<scaled>) and the arithmetic-geometric mean inequality. Add and use $a=b$. At $v=0.8370244$ the left side of #er(<upper>) exceeds the right by over $1.8 dot 10^(-7)$ and the difference increases in $v$. Square root bounds to twelve decimal places suffice throughout. The proof of $V(1)=c$ is in Section~#sec(<witness>). #endproof

= The sharp cost of trusting the rank test <bounds>

Return to arbitrary finite output dimension and finitely many labels. There are four natural ways to ask how far a rank-admissible instrument can be from a simulation. We compare the complete labeled channels
$
 Phi_T (H)=sum_a (#ket($a$)#bra($a$)) ⊗ T_a (H).
$
The diamond norm is the supremum of the trace norm amplification after adjoining an arbitrary finite-dimensional identity channel. We use the full norm. For instance, the output difference of two states with perfectly distinguishable labels has norm two. In each visibility comparison we maximize over $v in [0,1]$. Added noise may be chosen to #emph[help] simulation and may depend on the target.

#theorem(4, [Four sharp guarantees], [
  Every $T in cal(R)$ satisfies Table~#link(<guarantees>)[1]. Each bound is sharp for every choice of dimensions with at least two labels and at least two output dimensions. The equality cases of any one bound agree with those of all four. They are exactly the members of $cal(R)$ admitting a binary projective readout, chosen using the label, whose joint result can be relabeled to give a tetrahedral POVM. Its four vertices may have any one common orientation on the input Bloch sphere.
])

#figure(
 table(columns: (1fr, auto), align: (left,center),
   barline, table.header([Quantity for a given $T in cal(R)$], [Guarantee]), fine,
   [Largest $v$ with $T compose D_v in cal(P)$], [at least $c$],
   [Largest $v$ with $v T+(1-v)U in cal(P)$ for some instrument $U$], [at least $(1+c)\/2$],
   [The preceding visibility with $U in cal(P)$ required], [at least $2c\/(1+c)$],
   table.cell(inset: (x: 6pt, top: 3.4pt, bottom: 7pt))[Minimum $norm(Phi_T-Phi_S)_diamond$ over $S in cal(P)$], [at most $1-c$], barline),
 caption: [All noise and comparison instruments use the same input, output and labels as the target. Here $c=sqrt(2\/3)$. Under the half-norm distance convention divide the last entry by two.],
) <guarantees>

== The measurement geometry <geometry>

For an ordinary qubit POVM $E_i=p_i I+sigma_(x_i)$, positivity and completeness say $|x_i|<=p_i$, $sum_i p_i=1$, $sum_i x_i=0$. The qubit measurement result of Hirsch and coauthors~#c(3) gives projective simulation on replacing every $x_i$ by $c x_i$. We include a proof to track equality. See also~#c(4,5,9) for measurement simulation and~#c(10) on robustness in higher dimensions.

For later use write the projective score #er(<supportformula>) with scalar coefficient $t_i$ and center $g_i$. The maximum of $sum_i (t_i p_i+g_i dot x_i)$ is
$
 H=frac(1,2) max_(i,j) (t_i+t_j+|g_i-g_j|).
$ <score>
Assign a pair of rays to $i,j$ and optimize the axis, including the constant assignment $i=j$. Thus the balls of centers $g_i$ and radii $r_i=H-t_i$ meet pairwise. In three real dimensions they have a common point after expanding the radii by $1\/c$. This is a case of Grünbaum's expansion theorem~#c(11).

Here is the short geometric argument. A zero-radius center already works. Otherwise minimize $lambda=max_i |g_i-z|\/r_i$ over $z$. As in the proof of Lemma 1, write the minimizing $z$ as a convex combination of active centers with weights $alpha_i$, using at most four by affine dependence. Put $M=sum_i alpha_i r_i^2$, $m=sum_i alpha_i r_i$. Then
$
 lambda^2 M &= sum_(i<j) alpha_i alpha_j |g_i-g_j|^2 \
 &<= sum_(i<j) alpha_i alpha_j (r_i+r_j)^2
 = M+m^2 - 2 sum_i alpha_i^2 r_i^2 <= M+m^2\/2 <= 3M\/2 .
$ <ball>
The penultimate step uses Cauchy on at most four terms. Hence $lambda<=1\/c$. The shrunken POVM scores at most $sum_i (t_i+c |g_i-z|)p_i<=H$, since subtracting $z$ costs zero. Every linear score has this form. Separation from the compact convex hull proves the assertion.

For a constructive version seek antisymmetric real three-vectors $f_(i j)$ with $sum_j f_(i j)=c x_i$ and $sum_j |f_(i j)|<=p_i$. Grouping any such simulation by its two result names proves feasibility. Conversely spend weight $2|f_(i j)|$ on the split along its direction for each nonzero pair $i<j$, and the remaining $p_i-sum_j |f_(i j)|$ on constant assignment to $i$. This provides settings once the refined effects are known.

== Lifting the guarantee to the two outputs <lifting>

In each normalized two-label piece of $cal(R)$, refine its two separable Choi matrices into products of states with their weights. A term $w rho ⊗ tau$ measures effect $2w tau^T$ and prepares $rho$ at its assigned label. The effects sum to $I$ by the marginal condition. Replace their Bloch vectors $x_i$ by $t x_i$ for $-1<=t<=1$ and keep the assignments and output states. Leave all fixed-label channels unchanged. Denote the resulting mixture by $T[t]$. The two endpoints in $T[plus.minus c]$ are simulable by the measurement result, applied also to the antipodal effects. Any random assignment to a refined name can be sampled before measuring. A negative parameter in this construction does not require a reversal channel.

For $T compose D_c$ the two-label pieces coincide with those in $T[c]$. The fixed-label channels have been composed with $D_c$ and remain allowed. For the two other visibilities use
$
 T[c]=frac(1+c,2)T+frac(1-c,2)T[-1]
     =frac(2c,1+c)T+frac(1-c,1+c)T[-c].
$ <mix>
Two channels have diamond norm distance at most two. Each channel is a trace-norm contraction even with a reference, by isometric dilation and operator-norm duality for the partial trace. The first mixture therefore gives diamond norm error at most $1-c$.

== One test attaining all four bounds <witness>

For a measurement $G_i$ with four names feed in half of the normalized maximally entangled state. On getting $i$ test $P_(n_i)^T$ on the reference, with $n_i$ the corresponding vertex of #er(<tetra>). The success probability is
$
 W(G)=frac(1,2) sum_i tr(P_(n_i) G_i).
$
A split along $w$ with names $i,j$ scores $1\/2+(n_i-n_j) dot w\/4$. Thus $(1-c)\/2<=W<=(1+c)\/2$ for projective mixtures. The tetrahedron scores one, or $(1+v)\/2$ with input visibility $v$. At $c$ one may choose an unordered edge uniformly among the six and measure along
$
 d_(i j)=(n_i-n_j)\/(2c), quad sum_(j!=i) d_(i j)=3c n_i .
$ <edge>
Return the corresponding endpoint for each sign. This gives effects $(I+c sigma_(n_i))\/4$ directly~#c(4,5).

Suppose a binary readout decodes a tetrahedral POVM from $T$. Choose the input axes and vertex names in the witness accordingly. It turns every simulator into a projective mixture by Section~#sec(<opening>). Thus input visibility is at most $c$. With arbitrary added noise the decoded score is at least $v$. With simulable noise it is at least $v+(1-v)(1-c)\/2$. Both must be at most $(1+c)\/2$, giving the matching bounds. Finally the probability gap of at least $(1-c)\/2$ forces trace norm difference at least $1-c$ on the tested states, by the positive and negative parts of their trace-zero difference. This proves all four equalities, even for a binary POVM and stochastic decoding. Equation~#er(<flag>) provides the example, and embedding the flags or adding unused labels preserves the test. At $d=1$ the outputs in #er(<outputs>) are orthogonal, completing Theorem 3.

= Why maximal error forces a readable tetrahedron <equality>

The remaining implication in Theorem 4 goes from an error bound attained at equality to a decoder. The main issues are whether different terms can use different tetrahedra, and whether one label can hide nonorthogonal outputs of the kind in Section~#sec(<readouts>).

== Reduce to equality in input visibility <reduce>

Write $T=q M+(1-q) C$ by collecting all two-label pieces into $M$ and fixed-label channels into $C$, normalizing the two groups when present. If $q=0$, $T$ is simulable. If $0<q<1$, the distance bound improves to $q(1-c)$. For either noise model take the guarantee $u$ for $M$. Use its noise for $T$ with visibility
$
 v=(1-q+q\/u)^(-1)>u.
$
Indeed the simulator uses weights $v(1-q)$ on $C$ and $v q\/u$ on the simulator for $M$. Hence equality in any of the last three rows requires $q=1$.

In that case, if $T compose D_v$ is simulable for $v>c$, the antipodal construction of Section~#sec(<lifting>) gives this simulator by mixing $T$ with $T[-1]$ at signal weight $(1+v)\/2$, or with $T[-c]$ at signal weight $(v+c)\/(1+c)$. The distance bound improves to $1-v$ as well. This proves the reduction.

== A single supporting score <support>

Suppose the largest input visibility is $c$. Discard null labels and restrict each output space to $K_a$, the support of $T_a (I)$. This suffices on the entire input noise line because positive summands cannot cancel outside that support. The point $T compose D_0$ is interior to the simulable set relative to the affine space of Hermitian Choi blocks on these supports with total reference marginal $I\/2$. Indeed write any map in this affine space as
$
 L_a (H)=A_a tr(H)+ sum_(i=1)^3 B_(a i) tr(sigma_i H),
$
where $sigma_i$ are the three Pauli matrices. Near the stated point, $A_a plus.minus 3 B_(a i)$ are positive on $K_a$ since $A_a$ starts positive definite there and $B_(a i)$ starts at zero. Choose a Pauli axis uniformly and, on the observed sign, use those subnormalized states. Their traces sum to one over labels. This simulates $L$ exactly.

At $T compose D_c$ take a nonconstant supporting linear score $W$, with maximum $H$ on this restricted simulable set. Such a score exists by separation at a boundary point in the affine space, and
$
 W(T compose D_0)<H=W(T compose D_c).
$ <strict>
Represent the score by Hermitian matrices $W_a$, evaluated as $sum_a tr(W_a eta_a)$. For a label and unit output vector $i=(a,psi_i)$ write the output matrix element, an operator on the reference, as
$
 #bra($psi_i$) W_a #ket($psi_i$) = (H-r_i) I+sigma_(g_i)^T .
$ <scores>
Constant preparations imply $r_i>=0$. Assigning two opposite input rays to any two choices of label and vector, including choices in the same label, gives $|g_i-g_j|<=r_i+r_j$.

If any radius vanishes then taking its center as $z$ gives $|g_j-z|<=r_j$ for every choice. Every two-label piece then scores at most $H$ even at full visibility, by refining it as in Section~#sec(<lifting>). So does every fixed-label channel. This contradicts #er(<strict>) by affinity. Thus all radii are positive. Every positive-weight piece has to attain $H$ at $c$. A fixed-label channel cannot do so, since it is simulable at one and its replacement channel at zero scores strictly less than $H$. Only two-label pieces remain.

== The geometry fixes all directions at once <rigidity>

Refine all pieces into finitely many products of pure output states and pure reference rays. For a term of weight $p_i$ within a normalized piece, write its reference projector as $P_(m_i)^T$. Thus $sum_i p_i m_i=0$ in that piece. Apply #er(<ball>) to the whole list of used output choices. It gives a #emph[single] $z$ with $|g_i-z|<=r_i\/c$. Saturation at $c$ requires
$
 g_i=z+r_i m_i\/c
$
at every positive term, since $c(g_i-z) dot m_i<=r_i$ term by term. The minimal expansion in #er(<ball>) is therefore $1\/c$.

Equality in #er(<ball>) requires four active centers with equal weights, equal radii $r$ and every pair distance $2r$. Their directions form a regular tetrahedron $n_1,dots.c,n_4$. For any additional term put $s=r_i\/r$. Squaring its distance bound against each of those four gives
$
 m_i dot n_j >= (s+1\/s-4)\/6 >= -1\/3.
$
These are the facet inequalities of the tetrahedron, with barycentric coordinates $(1+3 m_i dot n_j)\/4$. The only unit vectors in its convex hull are the vertices. Comparing to another vertex now forces $s=1$. Zero vector sum in each piece fixes the four total weights at $1\/4$ each.

== Why the output vectors must be orthogonal <orthogonal>

Subtract the common reference functional $I_(K_a) ⊗ [(H-r) I+sigma_z^T]$ at each label and multiply by $c\/r$. The resulting score has maximum $c$ on the restricted simulations and its matrix element #er(<scores>) at every used output is $sigma_(n_i)^T$, indexing by its vertex. Use $W$ again for this normalized score. Its value at the target is one. The bound by $c$ is only for simulations.

At any one label $a$ there is a real vector $b$ with
$
 I_(K_a) ⊗ (c I+sigma_b^T)-W_a >= 0.
$ <channeldual>
Indeed maximize the score over positive matrices of prescribed reference marginal $Q$. This finite function of $Q>=0$ is concave and homogeneous. A supporting affine majorant at $Q=I\/2$ exists by separation at an interior marginal and has zero constant term by homogeneity. The majorant applies at boundary marginals too by mixing with the interior point. It is $tr(B Q)$ for some Hermitian $B$ with $tr(B)\/2<=c$, since every fixed-label channel is allowed. Increase the scalar part to $c$ and test on all rank-one matrices to obtain #er(<channeldual>).

For every vertex $i$ used at this label, #er(<channeldual>) gives $|b-n_i|<=c$. For two distinct vertices $i,j$ this forces $b=(n_i+n_j)\/2$, excluding any third. Take used vectors $u,w$ at those two vertices. For every $k!=i$, contracting $W_a$ against reference ray $P_(d_(i k))^T$ gives a matrix with top eigenvalue $c$ and eigenvector $u$. Indeed $n_i dot d_(i k)=c$, and a larger value would beat the maximum by assigning the opposite ray to a used vector at $k$. The same argument applies at $j$.

Write $#bra($w$) W_a #ket($u$)=m_0 I+sigma_m^T$ with possibly complex coefficients. At each of the three directions $d_(i k)$ the eigenvector equation gives $m_0+m dot d_(i k)=c chevron.l w bar.v u chevron.r$. The equation at $-d_(i j)$ follows from the eigenvector $w$ and Hermiticity. Adding the two opposite equations determines the scalar term. Since the three edges from $i$ span three-space, the equations force $m=0$ and $m_0=c chevron.l w bar.v u chevron.r$.

The positive matrix in #er(<channeldual>) has zero expectation on $u ⊗ xi$ for a unit $xi$ in the range of $P_(d_(i j))^T$. Hence it annihilates that vector. Taking the $w$ row gives
$
 chevron.l w bar.v u chevron.r sigma_b^T xi=0 .
$
But $|b|=h>0$, so the overlap is zero. The freedom to apply an arbitrary channel at an identity projector is essential in #er(<channeldual>).

Each active label thus uses at most two mutually orthogonal output subspaces for distinct vertices, and each two-label piece uses all four vertices. A binary projective readout distinguishes the two subspaces at each label, assigning unused space arbitrarily. With the label this recovers the same tetrahedron in every piece, as required. In the two-label, qubit-output case the subspaces are rays, giving exactly the grouped tetrahedron up to input axes, label-dependent output bases and names. #endproof

= A four-label test of the noise convention <white>

The example at the end of Section IV.1 in the #emph[preprint]~#c(2) reports all four tetrahedron vertices, with Kraus matrices $P_i\/sqrt(2)$, where $P_i=P_(n_i)$. There is no grouping into a bit. We take white noise to mean an independent uniform label and a maximally mixed output. At visibility $v$ the instrument is
$
 L_i^v (H)=frac(v,2) tr(P_i H) P_i+frac(1-v,8) tr(H) I .
$ <luders>
The normalized Choi noise is $I_4\/16$ at each label. Uniform label probabilities alone would leave the output channel undetermined.

#theorem(5, [Four labels], [
  For #er(<luders>) the physical and rank thresholds are respectively
  $
    v_(cal(P))=frac(1,3-2c)=0.731525 dots.c, quad
    v_(cal(R))=1-frac(1,3+sqrt(2))=0.773459 dots.c .
  $ <thresholds>
  In particular $v=3\/4$ separates the two sets.
])

The value near 0.773 in the preprint agrees with the second threshold for this map. We do not infer any further noise convention from that number. For comparison, depolarizing the input of the noiseless instrument leaves the state at each label equal to $P_i$. Both visibility thresholds in that case equal $c$. The label POVM must be projectively simulable even for the rank test, since each of its pieces has at most two effects. Conversely a simulation of the label POVM followed by preparation of $P_i$ suffices.

#emph[Proof.] Read the output by $P_i,I-P_i$. As the outputs are diagonal in that basis, preparing the indicated state recovers the maps. Thus membership in $cal(P)$ is equivalent to projective simulation of the eight effects
$
 G_(i+)=(A I+v sigma_(n_i))\/4, quad G_(i-)=B I\/4, quad
 A=(1+v)\/2, quad B=(1-v)\/2.
$ <eight>
For arbitrary plus effects $p_i I+sigma_(x_i)$ put $a=sum_i p_i$, $r=sum_i n_i dot x_i$. A projective split with both signs plus has $a=1$, $r<=c$. With one plus it has $a=1\/2$, $r<=1\/2$. With neither it has $a=r=0$. Hence
$
 r<=(2c-1)a+1-c, quad "so" quad v<=c v+(1-v)\/2.
$
At equality use #er(<edge>) with two plus results at weight $v$. At weight $1-v$ choose $i$ uniformly, measure along $n_i$ and give $i+$ on the positive ray. On the other ray give an independently uniform $j-$. The plus effect at $i$ is $v(I+c sigma_(n_i))\/4+(1-v)(I+sigma_(n_i))\/8$. The minus effects are $(1-v)I\/8$. This realizes #er(<eight>). Mix with the zero-visibility instrument for the rest of the interval.

For $cal(R)$ read out both signs in every piece, including its weight. For an ordered incidence $i,j$ of two distinct labels use the orthonormal vectors
$
 d_(i j)=(n_i-n_j)\/(2c), quad l_(i j)=(n_i+n_j)\/(2h),
 quad n_i=c d_(i j)+h l_(i j).
$
For a fixed-label channel choose any other label as partner and use that same partner for both signs. Resolve each subeffect's Bloch vector into its two components along $d_(i j),l_(i j)$ at its own label $i$. Sum these pairs over all pieces and labels separately for each sign. The sums have the form $(x,s),(y,-s)$ because $l_(i j)=l_(j i)$ and each piece has zero total Bloch vector. Positivity and the triangle inequality give lengths at most $A,B$. Projecting onto the corresponding $n_i$ gives
$
 c x+h s=v, quad c y-h s=0, quad
 |s|<=c B, quad v<=c sqrt(A^2-s^2)+h s .
$
For $v>=1\/2$ we have $c B<h A$, so the last right side is increasing up to $c B$. Subtract $h c B$ from $v$ and square the resulting inequality between nonnegative quantities. With $v=1-2B$ this gives $(1-2B)[h^2-2(1+h c)B]<=0$, exactly the desired upper bound.

At equality set $r=sqrt(A^2-c^2 B^2)$. For each ordered pair give $i$ the two effects
$
 frac(A I+sigma_(r d_(i j)+c B l_(i j)),12), quad
 frac(B I+sigma_(h B d_(i j)-c B l_(i j)),12).
$ <rankeffects>
Both are positive. The two incidences of one unordered pair together sum to $I\/6$, each label taking trace $1\/6$. Preparing the two output states at each label therefore gives a rank-admissible piece of weight $1\/6$. Use $sum_(j!=i) l_(i j)=3h n_i$, #er(<edge>) and $c r+h c B=v$ to recover #er(<eight>) on summing the three partners. Again convexity covers all smaller values. At $v=3\/4$ the necessary physical inequality fails since $c<5\/6$, while the rank test passes. #endproof

= Why the unsharp Pauli thresholds survive <pauli>

Khandelwal and Tavakoli~#c(1,2) give three critical visibilities for the unsharp Pauli instrument. We recover all three without assuming general qubit sufficiency. Two auxiliary entries of the white-noise construction need a sign change. Section~#sec(<signs>) gives the correction and shows why the threshold is unaffected. We use the noise #emph[matrices] in Eqs. (20)–(22) of Supplement D in~#c(1). In particular the first represents dephasing with a random label. Preparing a basis state determined solely by the random label would be a different map.

== Symmetry and a common witness <symmetry>

Write $tilde(J)=(Y ⊗ Y) overline(J) (Y ⊗ Y)$ for simultaneous spin reversal on qubit output and reference. The bar is entrywise conjugation. On a single Hermitian qubit matrix this reversal is $Theta$. The simultaneous operation preserves positivity, trace and separability.

If $eta_-=tilde(eta)_+$, membership in $cal(P)$ and in $cal(R)$ are both equivalent to
$
 eta_+=C+S, quad C>=0, quad tr_"out" C=(tr C)I\/2,
 quad S " positive and separable".
$ <decompose>
Indeed the rank test gives such a decomposition by collecting the two kinds of piece at plus. Conversely use fixed labels with matrices $C,tilde(C)$. Resolve $S$ into terms $w rho ⊗ P^T$ with $P$ a ray. For each use weight $2w$ on the complementary split with outputs $rho, Y overline(rho) Y$. This realizes $S$ and $tilde(S)$ with one common choice. The two Choi traces are each one half, so all weights sum to one.

Set $0<=gamma<=1$, $s=sqrt(1-gamma^2)$ and $Q=gamma+s$. The two Kraus matrices are
$
 K_+=op("diag")(sqrt(1+gamma),sqrt(1-gamma))\/sqrt(2), quad K_-=X K_+ X.
$ <kraus>
The plus Choi block is supported on $00,11$, with matrix
$
 frac(1,4) mat(1+gamma,s;s,1-gamma) .
$
The minus block is the spin reversal. A pair of this form with real coordinates $(gamma,s)$ anywhere in the unit disk describes a valid instrument. The diamond-shaped region $|gamma|+|s|<=1$ is simulable. Its four vertices use the sharp measurement with either labeling, or a fair label and the identity or $Z$ channel.

Score the plus block by $mat(1,1;1,-1)$ on $00,11$, zero elsewhere, and the minus block by the spin reversal of this matrix. Sum the two expectations. The target scores $Q$. Every instrument scores in $[-sqrt(2),sqrt(2)]$ by the eigenvalues. The rank set scores in $[-1,1]$. Indeed on a normalized product state with corner probabilities $a,b$ the absolute score is at most $|a-b|+2sqrt(a b)<=1$, since the two other probabilities sum to at least $2sqrt(a b)$. On a normalized channel $a,b<=1\/2$, so the same expression is at most $2max(a,b)<=1$. Take convex combinations.

For signal weight $v$, this witness and the diamond of simulable points give the thresholds
$
 v_"deph"=1\/Q, quad v_"any"=frac(1+sqrt(2),Q+sqrt(2)), quad
 v_"sim"=frac(2,1+Q).
$ <paulithree>
Dephasing with independent fair label uses the origin. For optimally helpful arbitrary noise take $(-1\/sqrt(2),-1\/sqrt(2))$, and if the noise must itself be simulable take $(-gamma\/Q,-s\/Q)$. The scores give the upper bounds directly, including for noise without symmetry. Each indicated mixture reaches the positive edge of the diamond since $Q-1<=min(gamma,s)$. The first two values reproduce Eqs. (23) and (26) of Supplement D, using $(Q-1)^2=2(1-gamma)(1-s)$. The third is an additional comparison.

== White noise by two lengths <pauliwhite>

Mix in the normalized Choi noise $I_4\/8$ at each of the two labels. Both endpoints $gamma=0,1$ allow $v=1$. Fix $0<gamma<1$ and $v>0$ and put $r=(1-v)\/(4v)$. In units $2\/v$ times the normalized plus Choi matrix the diagonal is
$
 ((1+gamma)\/2+r,r,r,(1-gamma)\/2+r)
$
and the $00,11$ coherence is $s\/2$. The pair is still spin-related. In #er(<decompose>) we may use real matrices with no other coherences. Average with the complex conjugate and over the three simultaneous rotations $U ⊗ overline(U)$, $U=op("diag")(1,zeta)$ for $zeta^3=1$. The target and all constraints are preserved.

For a positive block of this form with diagonal $a,b,c',f$ and coherence $u$, separability requires $u^2<=b c'$ by transposing one factor. It suffices too. For $u!=0$ reduce the two pairs of opposite diagonals to have both products $u^2$, using $u^2<=a f$ from positivity. The reduced table is a product. Take the square roots of its entries as amplitudes of a product vector, with a local sign if needed. The three rotations above retain exactly the desired coherence. Restore the leftover diagonal. At zero coherence separability is immediate.

Use $b,c'$ for the two middle diagonals of the scaled $S$, and set $z=c'-b$. The channel marginal forces the difference of the two outer diagonals of the scaled $C$ to be $z$, leaving $gamma-z$ for $S$. A positive two-by-two matrix of diagonal difference $x$ and real coherence $y\/2$ needs trace at least $sqrt(x^2+y^2)$ and any larger trace suffices. Thus the exact feasibility test is
$
 sqrt((gamma-z)^2+4u^2)+sqrt(z^2+(s-2u)^2) <= 1+2r,
 quad u^2<=b c', quad 0<=b,c'<=r .
$ <lengths>
Split any surplus trace equally between the two outer diagonals of one piece. Replacing $u,z$ by their absolute values can only help, exchanging $b,c'$ when needed. For $0<=z<=r$ the largest $u$ is $sqrt(r(r-z))$.

The least feasible $r_*$ exists and is positive since at $r=0$ the left side equals $Q>1$. It is strictly less than $min(gamma,s\/2)$. At $r=gamma$ take $(z,u)=(gamma,0)$ and at $r=s\/2$ take $(0,s\/2)$. Both give left side one with strict slack. Scaling all of $b,c',u$ down with $r$ preserves the other constraints, so any strict slack persists for a small decrease of $r$.

At $r_*$, for fixed $z$, the sum of lengths is convex in $u$ and decreases up to $u=(s\/2)(1-z\/gamma)$, where the two vectors are parallel and their lengths sum to one. Reaching this point would give strict slack. The minimum over the permitted $u$ therefore uses the largest one. Write $z=r(1-y^2)$, $c'=r$, $b=r y^2$, $u=r y$ and put
$
 A=(gamma-z)^2+4r^2 y^2, quad B=z^2+(s-2r y)^2.
$ <radicands>
The threshold is $v=1\/(1+4r_*)$, with $r_*$ the first positive $r$ for which
$
 min_(0<=y<=1) (sqrt(A)+sqrt(B))=1+2r .
$ <minimum>
Every equality in #er(<minimum>) is feasible by #er(<lengths>). At the threshold the minimum is interior. The derivative at zero is negative, and at one it is $2r[(gamma+2r)\/sqrt(gamma^2+4r^2)-1]>0$.

== The polynomial and the auxiliary signs <signs>

For completeness we identify the physical root of Eq. (29) in Supplement D, Eq. (D13) of~#c(2). Denote its polynomial by $P(gamma,v)$. The following specification also lets a reader reconstruct it without an external file. Write $R=v\/(1-v)$ and $w=gamma\/(1-gamma)$. In $(1+R)^8 P(gamma,R\/(1+R))$ the coefficient of $R^i$ is $p_i (w)\/(1+w)^i$. The coefficients of $p_i$ in ascending order, omitting trailing zeros, are given in Table~#link(<poly>)[2].

#figure(
 table(columns: (auto, 1fr), align: (center,left),
   barline, table.header([$i$], [Coefficients]), fine,
   [$0$], [$1$],
   [$1$], [$17,32$],
   [$2$], [$144,472,384$],
   [$3$], [$640,2272,3024,2048$],
   [$4$], [$1536,6464,12224,12928,4096$],
   [$5$], [$1024,7680,29120,43392,15360$],
   [$6$], [$0,2048,30208,71168,33792,-8192$],
   [$7$], [$0,0,11264,24576,-9216,-26624$],
   [$8$], [$0,0,0,-16384,-65536,-65536$], barline),
 caption: [The white-noise polynomial of Khandelwal and Tavakoli after the two changes of variable. These signs distinguish the visibility root from roots outside the physical interval.],
) <poly>

Set $G(y)=(1+2r)^4-2(1+2r)^2 (A+B)+(A-B)^2$. This is a quartic. It factors into $(1+2r)^2-(sqrt(A)+sqrt(B))^2$ and the analogous difference with the minus sign between roots. The interior minimum gives a repeated root of $G$ at the threshold. Its discriminant satisfies
$
 op("disc")_y G = -frac((1+gamma)(1-v)^9 (1+v)^4 (1+3v)^2,2^14 v^23) P(gamma,v).
$ <disc>
One can check the expansion as follows. For descending quartic coefficients $a,b,c',d,e$ put $I=12a e-3b d+(c')^2$ and
$
 J=72a c' e+9b c' d-27a d^2-27b^2 e-2(c')^3 .
$
Use the quartic identity $27 op("disc") G=4I^3-J^2$, or expand the resultant with its derivative. For $(4v)^4 G$ all coefficients have degree at most four in $v$ and total degree at most four in $gamma,s$. The discriminant is even in $s$ by $y mapsto -y$. Substituting $s^2=1-gamma^2$ therefore leaves a polynomial of degree at most 24 in each of $gamma,v$. On multiplying #er(<disc>) by $(4v)^24$ both sides agree at the $25 times 25$ points $gamma=(1-k^2)\/(1+k^2)$, $k=0,dots.c,24$, and $v=1,dots.c,25$, using $s=2k\/(1+k^2)$. This proves the identity by interpolation. These are algebraic test points, with no requirement that each describe a physical experiment.

In Table~#link(<poly>)[2] at $w>0$ the rows with $i<=5$ are positive and row $i=8$ is negative. Row $i=6$ is positive for $w<=1$ by combining its last two terms. Row $i=7$ is nonpositive for $w>=1$ since its two negative coefficients balance the two positive ones at one and have higher powers. Thus the coefficient sequence in $R$ has just one sign change. Dividing by the power of $R$ at the last positive term gives a strictly decreasing function on $R>0$. Since $P(gamma,0)=1$ and $P(gamma,1)=-16384 gamma^3 (1-gamma)(1-gamma^2)^2$, there is precisely one root in the visibility interval for interior sharpness. At $gamma=4\/5$ it lies between $0.70213448$ and $0.70213449$. There is another root between 3 and 4. Only the physical root is relevant.

*Recovering the simulator.* In the notation of Supplement D, at a minimizer in #er(<minimum>) take $y_2=(1-v)y^2\/8$ and $y_3=(1-v)\/8$. Equation (30) there reduces to $4v(sqrt(A)+sqrt(B))=2(1+v)$, and its Eq. (32) gives $xi=4v sqrt(B)>0$. The displayed $y_1,y_4$ in Eq. (31), also Eq. (D15) of~#c(2), have sum $(1+v)\/4+xi\/8$. This already exceeds the available outer diagonal sum $(1+v)\/4$ of the normalized plus block. Instead use
$
 y_1=frac(-xi+8y_2+4gamma v+3v+1,16), quad
 y_4=frac(-xi-8y_2-4gamma v+v+3,16).
$ <correct>
Indeed the channel piece has outer sum $xi\/8$ and difference $z_2=(1-v)\/8-y_2$ by #er(<lengths>). Subtract these from the target sum and difference $gamma v\/2$ to get #er(<correct>). The sign in $z_1=(xi-8y_2-v+1)\/16$ stays positive. At the minimum both outer blocks have determinant zero. Their nonnegative coherences come from $u=r y$ and $s\/2-u>0$. Together with #er(<decompose>) these blocks give an actual simulator at the authors' critical visibility.

= Discussion <discussion>

The two bits in Section~#sec(<opening>) give the simplest obstruction. If the instrument is as far as possible from simulation within the rank conditions, a related test must work. Yet at distance parameter $d=1\/2$ in Section~#sec(<readouts>) even a single classical record suffices for every later readout, while #er(<jump>) rules out returning the correct qubit at input visibility $0.84$. The freedom to choose a classical response separately for each test makes these statements consistent.

There is a precedent in comparison of statistical experiments~#c(12,13). Matsumoto~#c(12) compares an erasure experiment with a pair of nonorthogonal pure states. The erasure experiment can suffice for classical decisions without allowing a positive trace-preserving map to the states. That statistical distinction explains why #er(<erase>) can work. Ruling out conversion of that one record would still leave other possible records and arbitrary fixed-label channels. The support argument excludes every simulator of the instrument. The readout thresholds quantify how measurements can miss this obstruction.

The question about a common choice also affects uses of the rank test beyond a single example. For instance Strömberg~#c(14) states the qubit criterion and uses the associated program. A bound derived from necessity can still hold. A feasible decomposition needs a further argument for physical realization, such as #er(<shared>) or the symmetry in #er(<decompose>). We have not examined every application.

There are two distinct thresholds even when the simulator may depend on the requested test. In the interval between them, all binary tests admit simulations, but a joint test with five names can fail. The #link(<exact>)[appendix] proves that five suffice at every distance strictly above the threshold. A different question is how far one #emph[fixed] classical record can go for every request. The construction in Section~#sec(<obstruction>) gives a lower bound of one half.

Beyond the family #er(<frame>), when can the shared extension be decided by a small conic program? The rank conditions provide a useful outer bound. All four sharp guarantees in Table~#link(<guarantees>)[1] are relative to that bound. Finding the worst case over unrestricted instruments is a separate problem.

#pagebreak(weak: true)
= Appendix. The sharp distance for all finite readouts <exact>

The elementary argument of Section~#sec(<readouts>) leaves a gap of less than $3.3 dot 10^(-6)$. Here we close it. A binary reading at one label and three outcomes at the other give the first obstruction. The converse allows three active names at #emph[both] labels and has to account for the small loss in reducing one side to two names.

#theorem(6, [Five joint outcomes suffice], [
  The set of distances at which #emph[all] finite readouts of the instrument $T^d$ are simulable is $[0,d_*]$, where
  $
    0.71221603269588173045 < d_* < 0.71221603269588173046.
  $ <digits>
  The algebraic specification in Section~#sec(<polynomial>) uses one root of a degree-18 polynomial. At $d_*$ the example #er(<trine>)–#er(<ternscore>) with the parameters below has score zero. Above $d_*$ there is a strict violation with at most five joint outcomes.
])

We give the finite arithmetic details in Section~#sec(<arithmetic>). All decimal bounds in this appendix are rational. The proof works with the score geometry of Section~#sec(<readouts>), independently of the conic program for full instruments.

*Plan of the proof.* We first locate a five-outcome test on the boundary. For a hypothetical violation there, fix the smaller of the two variance parameters and put the other side's three active points on a circle. The conditional two-name inequalities then give a weighted bound on the heights of those points. We compare the circle with a distribution at just two horizontal coordinates, the configuration of the five-outcome test. One choice of the weight makes the comparison stationary there. A tilted sum of the three pair inequalities controls deviations from that configuration.

== Locating a boundary test <calibrate>

In Section~#sec(<ternary>) take the parameter $a$ and the distance $d$ in
$
 I_a&=[0.3314590173,0.3314590175], \
 I_d&=[0.7122160326958,0.7122160326960].
$ <boxes>
Keep $q,t_1,t_2$ as in that construction. For this appendix put
$
 A=a-h t_1, quad B=1-h t_2, quad M=A+B-c d a, quad N=(1+g)(B-q)-M.
$ <MN>
These letters are local to the appendix. Equation~#er(<ternscore>) becomes $-M+c d sqrt(1-m^2)+m N$. Here $M>N>0$. Its maximum over $m$ has the sign of
$
                 Q(a,d)=c^2 d^2+N^2-M^2.
$ <Qzero>
For each $a in I_a$ there is a unique $d(a) in I_d$ with $Q=0$. Indeed $Q_d>1.09$ on the rectangle, and $Q$ is negative on its lower distance face and positive on its upper one. The resulting function is continuous. On the zero curve the maximizing shape parameter is $m=N\/M$.

Take a point of this curve, still to be chosen. In the proof of Lemma 1 the positive label has two equally weighted names. At the negative label let $p$ be the total weight of its two signed names, split equally. These are weights of #emph[active centers], distinct from the reading probabilities. Set
$
 p=frac(M-B+q,g(B-q)), quad S_*=A+q+p(B-q), quad p_2=frac(2q,1+2q).
$ <weights>
Both $p$ and $p_2$ are in $(0,1)$. To see the origin of $p$, the first label has auxiliary center $(0,-g A)$ and value $c d a-A$ in #er(<auxcenters>). At the second label take value $lambda=A-c d a$ and center $(0,-g q-lambda-q)$. Its distances to the central and signed names are $lambda+q>0$ and $sqrt(c^2 d^2+N^2)=M=lambda+B$. It is their mean with signed mass p since $g p(B-q)=lambda+q$. These active points furnish the center and distance identities used below. The two bounds on the label scores sum to zero, as does the attained score.

Normalize the five centers and radii by dividing by $S_*$. The resulting parameters of #er(<active>) are
$
             x_*=c a\/S_*, quad y_*=1\/d-x_*, quad u_*=y_*\/d .
$
Moving the signed mass to $p_2$ keeps the transverse mean fixed and equalizes the three weighted radii. Denote the shift in the mean of $s$ by $eta_0$. Define $v_*$ here as a coordinate moment, unrelated to the visibility in Section~#sec(<limit>),
$
 eta_0=frac((p_2-p)(B-q),S_*), quad rho_* = frac(u_*+eta_0,g u_*),
 quad v_* = frac(1-p_2,rho_*+p_2).
$ <matchingmoment>

The scalar comparison in Section~#sec(<twonodes>) defines two explicit functions $F,G$ of $(x,v)$ with parameters $d,eta_0$. Choose a point on the curve for which
$
 t=-F_v\/G_v, quad F_x+t G_x=0
$ <tilt>
at $(x_*,v_*)$, differentiating at fixed $d,eta_0$. For existence use the formulas #er(<chartpars>), #er(<twoidentities>) and #er(<twocalc>) below. No hypothetical violation enters them. On the rectangle $G_v< -0.33$ at the indicated arguments. The expression $F_x-F_v G_x\/G_v$ exceeds $6 dot 10^(-9)$ on the left scale face and is below $-6 dot 10^(-9)$ on the right. Continuity gives a choice $a_*$ in the interior. At this choice
$
 0.691683092<x_*<0.691683095, quad -0.006119<eta_0< -0.006118, \
 0.4999989<v_*<0.49999892, quad -0.000178<t< -0.000177 .
$ <calibrationbounds>
We claim $d_*=d(a_*)$. Just above this distance the optimized test at $a_*$ has strictly positive score by #er(<Qzero>). Pulling that test back along a channel as in Section~#sec(<ternary>) gives a violation at every larger distance. It remains to prove sufficiency at this choice of $d$. It then follows that every choice satisfying #er(<tilt>) gives the same sharp distance.

== Two changes of the active weights <twoshifts>

Suppose a score is strictly positive at that distance. Use the normalized variables $x<=y$, $d(x+y)=1$, $S<1$ of Section~#sec(<shifts>). Call the two sides A and B as there, regardless of the original label order. Bounds #er(<fourshifts>) still hold, with $q_A<0.123$. To check them throughout $I_d$, repeat the argument through #er(<fourshifts>) with the lower bound 0.0006 on the two values of $F_m$ replaced by 0.00058. This step uses only the binary bound #er(<binarybound>).

On each side take the endpoints of the set of probability vectors on its active names preserving the transverse mean. This set is a point or a segment. Indeed the transverse quantity in #er(<active>) is nonconstant since $x,y>0$, and there are at most three names. Decompose the original weights as a mixture of the two endpoints. In particular on A, use their actual mixing probabilities for the shift $xi in {-p_A,q_A}$, retaining the endpoint identity even for equal shifts. Then $EE xi=0$ and #emph[all] original means are recovered. Put $M_2=EE xi^2$. On B we may mix to realize either $-xi$ or $eta_0-xi$ since both lie strictly between $-0.13$ and $0.20$.

On B write $V_i$ now for the #emph[scalar] transverse coordinate $v_i$ of #er(<coordinates>) minus its active mean, and $D_i=s_i-overline(s)_B$. Put $u=y\/d$ and $b=g u$. By #er(<activepoint>),
$
          V_i^2=(u+D_i)^2-b^2, quad u+D_i>=b.
$ <hyperbola>
Use the following functions of x, at fixed $d,eta_0$ and $y=1\/d-x$,
$
 T^2&=(u+eta_0)^2-b^2, quad K=(1+eta_0)^2-x^2-T^2, \
 rho&=(u+eta_0)\/b, quad j=T^2\/b, quad P=2(u-1)j, quad R=1+eta_0-c x .
$ <chartpars>
We use $T>0$. The new $K$ replaces the earlier unshifted value.

First use $-xi$ on B. The balancing step of Section~#sec(<shifts>) gives
$
                c x+y\/sqrt(2)<=1+h sqrt(1-x^2-y^2).
$ <narrow>
The right side minus the left is concave in x. It exceeds $0.000022$ at $x_*$ and is negative at offsets $-0.0032,0.0015$ from $x_*$. Thus x lies strictly between those two points.

Next use $eta_0-xi$ on B. The roots in #er(<geometrytest>) are $X(xi)$ and $sqrt(T^2-2(u+eta_0)xi+xi^2)$. Rationalizing as in #er(<loss>), their combined weighted loss from linearization is at most $2M_2$ in expectation. Here $x>0.688$, $T>0.701$, both $1\/d$ and $(u+eta_0)\/T$ lie in $(1,1.42)$ and $|xi|<=0.13$. The right side averages at most $1+eta_0+h sqrt(K-2M_2)$ by Jensen. Hence
$
 epsilon=1+eta_0+h sqrt(K)-c x-T\/sqrt(2)>=(h\/sqrt(K)-2)M_2 .
$ <epsilon>
In this first interval $0.012<K<0.016$, and $epsilon$ decreases. At the left endpoint it is below $0.000119$, and at offset $0.000085$ it is negative. We obtain
$
 -0.0032<x-x_*<0.000085, quad 0<=epsilon<0.000119, quad M_2<=epsilon\/2.7 .
$ <initialrange>
The last inequality uses the following sharper bounds on this shorter interval,
$
 0.0139<K<0.0142, quad 0.704<j<0.710, quad 1.415<rho<1.417, \
 0<P<0.0068, quad |T rho\/sqrt(2)-j|<0.0009, quad T^2<0.51.
$ <localbounds>

== From the hyperbola to a circle <angular>

Use weights $lambda_i$ on B with shift $eta_0$ and centered transverse mean zero. Make the change of variables
$
 L_i=1+rho Z_i, quad D_i=eta_0-j Z_i\/L_i, quad V_i=T X_i\/L_i, \
 n_i=(Z_i,X_i), quad lambda_i=alpha_i L_i .
$ <circle>
These equations determine the new coordinates. Indeed $L_i=T^2\/[(u+eta_0)(u+D_i)-b^2]>0$ by #er(<hyperbola>). Now $u+D_i=(u+eta_0+b Z_i)\/L_i$, so $|n_i|=1$. The two mean conditions on $D_i,V_i$ give $sum_i alpha_i n_i=0$, and then $sum_i alpha_i=1$. Write
$
 z_i=Z_i+op("i") X_i, quad v=EE_alpha Z^2, quad m=EE_alpha Z X, \
 a_0=v-1\/2+op("i") m, quad J=|a_0|.
$ <angularmoments>
Here $op("i")^2=-1$ and m now denotes a mixed moment. Use exactly three names, padding with copies of an active name at zero weight if necessary.

Let $W_i=w_i+overline(w)_A$ and $H_i=L_i c^2 r_i$ for the original B radii. Put
$
 U=EE_alpha H, quad B_0=sum_i (alpha_i H_i-U\/3)^2.
$
For distinct names the same-label bound preceding #er(<geometrytest>) becomes
$
 6H_i H_j>=2T^2 (1-n_i dot n_j)+L_i L_j (W_i-W_j)^2 .
$ <within>
Indeed multiply by $L_i L_j$ and use #er(<hyperbola>) and #er(<circle>) to simplify the difference $(V_i-V_j)^2-(D_i-D_j)^2$. Summing with weights $alpha_i alpha_j$ over $i<j$ gives
$
                  2U^2>=T^2+op("Var")_lambda W+3 B_0 .
$ <withinmean>
Here $sum_i alpha_i n_i=0$. Also $EE_lambda W^2<=K$ by averaging #er(<cross>) and keeping the B variance of w. The original A weights give $c^2 EE_A r>=c EE X(xi)>=c x-0.90M_2$ by the binary restriction and #er(<loss>). From $s+h w=c^2r$ and $S<1$,
$
 T\/sqrt(2)<=U<=T\/sqrt(2)+1.34epsilon
                      -frac(h,2sqrt(K))op("Var")_lambda W .
$
For the upper bound use $EE_lambda W<=sqrt(K-op("Var")_lambda W)$ and the tangent at variance zero, then #er(<epsilon>). Multiply the bound on $U-T\/sqrt(2)$ by $2(U+T\/sqrt(2))$ and use #er(<withinmean>). Since $0.701<T<sqrt(0.51)$ and #er(<localbounds>) holds, we obtain
$
 3B_0+5op("Var")_lambda W<=2.8epsilon, quad |rho U-j|<0.0012 .
$ <firstpayment>

In particular the three angular probabilities are close to equal. Indeed
$
 H_i=U+(rho U-j)Z_i+h L_i (W_i-EE_lambda W).
$
Multiply by $alpha_i$ and subtract $U\/3$. Using $U>0.495$ and bounding $sqrt(B_0)+h sqrt(op("Var")_lambda W)$ by Cauchy in #er(<firstpayment>) gives
$
 r_f:=norm(alpha-bold(1)\/3)_2 <= (1.15sqrt(epsilon)+0.0012)\/0.495 .
$ <rbound>
In particular all three weights are positive, so no padding remains. The determinant of $EE_alpha n n^T$ gives
$
             1\/4-J^2=frac(product_i (1-2alpha_i),4product_i alpha_i).
$ <heron>
In detail, adjoin the constant 1 to each vector. The moment determinant remains unchanged and equals $product_i alpha_i$ times the squared determinant of the three columns $(1,n_i)$. The absolute column determinant equals twice the area of the triangle with edges $alpha_i n_i$ divided by $product_i alpha_i$. Use Heron's formula with perimeter one. For $f_i=alpha_i-1\/3$ expansion gives
$4J^2 product_i alpha_i=r_f^2\/2+9product_i f_i$.
Use $|product_i f_i|<=(r_f^2\/3)^(3\/2)$ and $product_i alpha_i=1\/27-r_f^2\/6+product_i f_i$. This yields
$
            J<=2.1r_f<=J_0:=2.1(1.15sqrt(epsilon)+0.0012)\/0.495<0.061 .
$ <jbound>

== Accounting for the change of weights <conditional>

We next strengthen the cross bound by keeping the dependence of the heights on Z. For $gamma=1-l Z$, $0<=l<=0.33$, set $overline(gamma)=EE_lambda gamma=1-l rho v$. We claim that #emph[after] adding $0.90 M_2\/h$ to every $W_i$,
$
 EE_lambda gamma W^2 <= K overline(gamma)-l P v+frac(T^2 l^2 m^2,overline(gamma)).
$ <cap>
At the same time replace the heights $H_i$ by
$
                  H_i=R L_i-j Z_i+h L_i W_i .
$ <newH>
This strictly increases them. The increment is $L_i (1-S+c^2 EE_A r-c x+0.90M_2)>0$. Thus #er(<within>) is now strict. Use the new values in $U$ and $B_0$ starting in the next subsection.

To prove #er(<cap>), start with the original $W_i$. At the A endpoint of shift $xi$ write $b_xi$ for the change in the mean of w. Let $theta_xi$ be its mean score coordinate along the transverse B axis, including the factor c and measured from B's original transverse mean. Averaging #er(<cross>) on this A endpoint, we have
$
 (W_i+b_xi)^2+theta_xi^2
 &<= K+P Z_i\/L_i+2T theta_xi X_i\/L_i \
 &quad+2xi(1+eta_0-x\/d-j Z_i\/L_i).
$ <cornerpayment>
For this calculation retain the variance on the transverse A axis and the squared mean difference on the transverse B axis, which is perpendicular to it. Bound the mean sum of s by $1+xi+D_i$, keeping the nonnegative sign in #er(<cross>). Thus $(W_i+b_xi)^2<=(1+xi+D_i)^2-X(xi)^2-(V_i-theta_xi)^2$. Expand using #er(<hyperbola>).

Set $mu=EE_lambda (gamma Z)\/overline(gamma)$. We have $0<=mu<=1$, since $rho v-l(v+rho EE_alpha Z^3)>0$. Multiply #er(<cornerpayment>) by the positive expression $gamma[1+1.5xi(Z-mu)]$ and average independently over $lambda$ and the two endpoints. Put
$
 C_0=EE_alpha gamma(Z-mu)Z, quad
 D_0=EE_lambda gamma(Z-mu)W, quad
 F_0=EE_alpha gamma(Z-mu)X .
$
Since $EE xi=EE b_xi=0$, $EE_lambda gamma(Z-mu)=0$ and $EE_alpha gamma X=-l m$, the resulting upper bound on $EE_lambda gamma W^2$ is $K overline(gamma)-l P v$ plus
$
 -3j C_0 M_2-overline(gamma) EE(b_xi^2+theta_xi^2)
 -3D_0 EE(xi b_xi)-2T l m EE theta_xi+3T F_0 EE(xi theta_xi).
$
Completing the two squares bounds this addition by
$
 frac(T^2 l^2 m^2,overline(gamma))
   + M_2 lr([-3j C_0+frac(2.25,overline(gamma))(D_0^2+T^2 F_0^2)]) .
$
Now $C_0>=(1-l)v$ by expansion. Center W inside $D_0$ to get
$|D_0|<=2.66sqrt(op("Var")_lambda W)<0.022$.
Also $|F_0|<=1.33|m|+l sqrt(v)\/2<0.206$ using $|Z X|<=1\/2$. Since $overline(gamma)>0.737$, $v>0.439$ and $T^2<0.51$, the bracket is below $-0.50$. The common change in W increases the left side by at most $0.45M_2$, using $EE_lambda gamma|W|<=sqrt(1.33K)$ and $M_2<=epsilon\/2.7$. This proves #er(<cap>).

== Restricting the two parameters <restriction>

For every $l$ in #er(<cap>), Cauchy gives
$
 (EE_lambda W)^2 <=
 lr((K overline(gamma)-l P v+frac(T^2 l^2 m^2,overline(gamma))))
 frac(1+l[(1+rho)v-1],(1-l)(1+l v)).
$ <cauchycap>
For the last factor we bounded $EE_alpha (1+rho Z)\/(1-l Z)$ by its value for a law supported on $1,-v$ with mean zero. This law has the same second moment v. The quadratic interpolating the function at 1 and at $-v$ with matching derivative at $-v$ is an upper bound, by the nonnegative third derivative and the factor $(Z-1)(Z+v)^2$ in the interpolation error.

Put $a=0.67$ locally, $l=a P\/K<=0.33$, $V=0.5-J_0$. The right side of #er(<cauchycap>) is at most $K-C P^2\/K$, where
$
 C=a V-a^2 V(1+rho)(1-rho V)
     -frac(a^2 T^2 J_0^2,K[1-l rho(1-V)]).
$ <coarse>
Indeed write $N_l=1+l[(1+rho)v-1]$ and $D_l=(1-l)(1+l v)$. Subtract the right side of #er(<cauchycap>) from K. After factoring out $P^2\/K$ the result is
$
 frac(N_l [a v-a^2 T^2 m^2\/(K overline(gamma))]-a^2 v(1+rho)(1-rho v),D_l).
$
Here $N_l>=1$, the bracket is positive, $0<D_l<=1$ and $v(1-rho v)$ decreases on the range $V<=v<=1-V$. Bound the numerator below by C. For
$-0.0032<=x-x_*<= -0.0004$ the interval test in Section~#sec(<arithmetic>) gives
$h C P^2\/(2K^(3\/2))>epsilon$.
Thus $U=R+h EE_lambda W<T\/sqrt(2)$ by the tangent bound on the square root. This contradicts #er(<withinmean>), which remains valid with the new values. Since $epsilon<0.000024$ at offset $-0.0004$ and decreases, #er(<jbound>) leaves us with
$
          -0.0004<x-x_*<0.000085, quad J<0.030, quad 0.47<v<0.53 .
$ <rectangle>

== The comparison on two nodes <twonodes>

We now use the reference law on $Z=1,-v$ with weights $v\/(1+v),1\/(1+v)$. Write a subscript $hash$ for this law. Reweight by $L=1+rho Z$ to get its counterpart for $lambda$. Put
$
 W_hash (Z)=sqrt(K+P Z\/L), quad H_hash (Z)=R L-j Z+h L W_hash (Z).
$
Write $U_hash=EE_(alpha,hash) H_hash$, $U_1=EE_(alpha,hash) Z H_hash\/v$ and $W_0=EE_(lambda,hash) W_hash$. Thus $U_hash+U_1 Z$ interpolates the two heights. For actual means write $U_Z=EE_alpha Z H$, $overline(W)=EE_lambda W$, $W_Z=EE_lambda Z W$ and $overline(Z)=EE_lambda Z=rho v$. Define
$
 cal(F)&=2U^2-T^2-op("Var")_lambda W, \
 cal(G)&=2U U_Z+frac(2,3)U^2 (1-2v)
         -EE_lambda [(Z+overline(Z))(W-overline(W))^2].
$ <twofunctional>
The scalar functions $F,G$ of #er(<tilt>) are these expressions evaluated on the reference law. Put $Psi=F+t G$. To compute them write $W_+=W_hash (1)$ and $W_-=W_hash (-v)$,
$
 l&=P\/(W_+ + W_-), quad V=frac(v l^2,(1+rho)(1-rho v)), quad W_0=sqrt(K-V), \
 U_hash&=R+h W_0, quad U_1=rho U_hash-j+h l, quad W_(Z 0)=rho v W_0+v l .
$ <twoidentities>
Here $V$ is the reference variance of W under $lambda$ and $W_(Z 0)$ is the corresponding mean of $Z W$. The formulas follow by taking the difference of the two square roots and using $EE_(lambda,hash) W_hash^2=K$. Direct substitution gives
$
 F=2U_hash^2-T^2-V, quad
 G=2U_hash v U_1+frac(2,3)U_hash^2 (1-2v)-(1-v)V .
$ <twocalc>

*At the chosen parameters.* At $x_*,v_*$ the five tangent balls give exactly these data. The normalized zero transverse name on B has $D_i=-p(B-q)\/S_*=-(1-g)u_*$, using #er(<weights>). Thus its angular point is $Z=1$. The signed names have equal weights and opposite transverse coordinates. Moving the total signed weight to $p_2$ gives shift $eta_0$. The central angular probability is then $(1-p_2)\/(1+rho_*)=v_*\/(1+v_*)$. Centering gives $Z=-v_*$ at both remaining names.

Here the cross bounds are equalities. Before dividing by $S_*$ the sums of w on opposite sides are $t_1-h(a_*+q)$ and $t_1+t_2-h(a_*+1)$, both positive. Their normalized values therefore give precisely $W_+,W_-$. The three products $alpha_i H_i=lambda_i c^2 r_i$ are equal by #er(<weights>), and #er(<within>) is an equality on every pair. The constant and linear terms of the tilted sum in Section~#sec(<harmonics>) now give $F=G=0$ at this point. By #er(<tilt>) both first derivatives of $Psi$ vanish there.

Throughout #er(<rectangle>) the finite checks give
$
             Psi_(x x)< -200, quad
             Psi_(v v)+frac(Psi_(x v)^2,-Psi_(x x)-200)<0.036 .
$
By completing a square and applying Taylor's formula along the segment from the chosen point,
$
                 Psi<=-100(x-x_*)^2+0.018(v-v_*)^2 .
$ <psiupper>

== The tilted sum over pairs <harmonics>

Use the complex numbers from #er(<angularmoments>). Put
$
 s=sum_i z_i, quad omega=z_1 z_2 z_3, quad J_*=|a_0-(v_*-1\/2)|, \
 Delta=EE_alpha (1-Z)(Z+v)^2>=0 .
$
The symbol $s$ now denotes a complex sum. The three points satisfy the monic cubic with coefficients $1,-s,omega overline(s),-omega$. Divide the cubic by its argument and average, using $EE_alpha z=0$ and $1\/z=overline(z)$, to get the first identity below. Average the cubic itself for the second, then use its coefficients for the third,
$
 s=-2omega overline(a_0), quad EE_alpha z^3=omega(1-4J^2), quad
 sum_i z_i^2=s^2+4a_0 .
$ <harmonic>
In particular $EE_alpha Z^3=op("Re")(EE_alpha z^3)\/4$, and
$
 Delta=(1\/4-J^2)(1-op("Re")omega)+m^2, quad
 |omega-1|<=2.84sqrt(Delta), quad 0<=Delta<=1\/2 .
$ <delta>

Sum the strict inequalities #er(<within>) over $i<j$ with the positive weights $alpha_i alpha_j [1+t(Z_i+Z_j)]$. The part with $1-n_i dot n_j$ still gives $T^2$, since the tilt has zero mean and $EE_alpha n=0$. For $P_i=alpha_i H_i$ use
$
 sum_i Z_i P_i^2=frac(2U,3)U_Z-frac(U^2,9)op("Re")s
                         +sum_i Z_i (P_i-U\/3)^2.
$
The terms with $(W_i-W_j)^2$ give the variance and the last term of $cal(G)$ in #er(<twofunctional>). Expansion gives
$
 0<cal(F)+t cal(G)-2.99B_0+frac(2,3)t U^2 (op("Re")s-1+2v),
$ <tiltedpair>
since $-3+6|t|< -2.99$. This also verifies the identity used at calibration. Before the strict increase in #er(<newH>), at the reference configuration all pair bounds are equalities, $B_0=0$ and $omega=1$. The constant and linear coefficients vanish separately.

By #er(<cap>) at $l=0$, $|overline(W)|<=sqrt(K)$ and $0<U<0.505$. The absolute value of the last term in #er(<tiltedpair>) is at most
$
                0.00018 J_* sqrt(Delta)+4 dot 10^(-10) Delta .
$ <residual>
Indeed use $s=-2omega overline(a_0)$, splitting off the real number $v_*-1\/2$. For this latter term use $1-op("Re")omega<=4.02Delta$ and $|v_*-1\/2|<1.1 dot 10^(-6)$.

== An affine weight for the cross inequalities <affineweight>

We compare #er(<tiltedpair>) with #er(<psiupper>). At the same $(x,v)$ use the two-node quantities of #er(<twoidentities>) to set
$
 f&=1+t(1-2v)\/3, quad E=t(h U_hash+W_0), \
 C&=2f h U_hash+t h v U_1+W_0+t W_(Z 0).
$
Let $D(Z)=D_0+D_1 Z$ interpolate $(C+E Z)\/W_hash (Z)$ at $1,-v$. Here D is local to this calculation. Put
$
 gamma&=D-1-t(Z+overline(Z))=gamma_0+gamma_1 Z, \
 W_c (Z)&=(C+E Z)\/D(Z), quad A_1=E D_0-C D_1 .
$ <affinedef>
On #er(<rectangle>) for $-0.71<=Z<=1$ the checks give
$
 gamma_0>0, quad 0< -gamma_1\/gamma_0<0.33, quad 5.5<D(Z)<7.5, quad
 frac(T^2 gamma_1^2,gamma_0+gamma_1 overline(Z))<0.024 .
$ <affinebounds>
This covers the actual Z since $1+rho Z>0$. We can apply #er(<cap>) after rescaling.

For a function $k$ write $[k]=EE_alpha k-EE_(alpha,hash) k$. The following two errors have different origins,
$
       cal(E)=-[L(C+E Z)^2\/D], quad A_2^2=EE_lambda (W-W_c)^2 .
$
Using quadratic interpolation at 1 and twice at $-v$ as in Section~#sec(<restriction>) gives
$
 cal(E)=EE_alpha kappa(Z)(1-Z)(Z+v)^2, quad
 kappa(Z)=frac((rho D_0-D_1) A_1^2,D(1)D(-v)^2 D(Z)).
$ <hermite>
For example multiply the interpolation error by $D(Z)$, factor out $(Z-1)(Z+v)^2$ and evaluate the remaining constant at the zero of D. Quadratics have equal means. The same calculation with numerators $L(C+E Z)$ and $Z L(C+E Z)$ gives
$
 |[L W_c]|=|D_1\/A_1|cal(E)<=2cal(E), quad
 |[Z L W_c]|=|D_0\/A_1|cal(E)<=255cal(E).
$
The checks give $D_1<0$, $A_1>0$ and $5 dot 10^(-6)<kappa<0.00085$. In particular $0<=cal(E)<=0.000425$.

Expand #er(<twofunctional>) in the means $overline(W),W_Z$ about $W_0,W_(Z 0)$. Write $r_1,r_2$ for their deviations. Indeed $U=R+h overline(W)$ and $U_Z=(R rho-j)v+h W_Z$. For $cal(F)+t cal(G)$ the linear part in these means is $2C r_1+2E r_2$, and the quadratic part is
$
      (1+2f h^2)r_1^2+2t(1+h^2)r_1 r_2 <=1.68r_1^2+0.00025r_2^2 .
$
Since $|r_1|<=A_2+2cal(E)$ and $|r_2|<=A_2+255cal(E)$, the quadratic part is at most $2.1A_2^2+60cal(E)^2$. Both numerical inequalities follow by positive two-by-two determinants.

The remaining dependence on W is $-EE_lambda [(1+t(Z+overline(Z)))W^2]$. Replace the coefficient by D and bound the added term $EE_lambda gamma W^2$ using #er(<cap>). Its cost is at most
$
                  K EE_lambda gamma+gamma_1 P v+0.024m^2 .
$
The first two terms are exact for the comparison law. Now combine the linear part with the term involving $-D W^2$ by completing the square at $W_c$. Subtracting the comparison value leaves $-EE_lambda D(W-W_c)^2-cal(E)$. With #er(<affinebounds>) and $60cal(E)<0.05$ this gives
$
             cal(F)+t cal(G)<=Psi+0.024m^2-3A_2^2-0.95cal(E).
$
Finally $0.00018 J_* sqrt(Delta)<=0.006J_*^2+1.35 dot 10^(-6) Delta$. Use #er(<psiupper>), #er(<tiltedpair>), #er(<residual>) and $cal(E)>=5 dot 10^(-6) Delta$ to conclude
$
 0<0.030J_*^2-100(x-x_*)^2-2.99B_0-3A_2^2-0.60cal(E).
$ <exclusion>

== Controlling the angular covariance <absorb>

To contradict #er(<exclusion>) we show that a change in the angular moment would cost too much. Set $H_c=R L-j Z+h L W_c$. Its linear interpolant at $1,-v$ is $U_hash+U_1 Z$. The absolute interpolation error equals
$
       frac(h |(rho D_0-D_1) A_1|,D(1)D(-v)D(Z))(1-Z)|Z+v|.
$
The square of the prefactor divided by $kappa(Z)$ is $h^2 (rho D_0-D_1)\/[D(1)D(Z)]<0.21$. By Cauchy and $EE_alpha (1-Z)=1$ we have at the three points
$
 H_i=U_hash+U_1 Z_i+e_i, quad EE_alpha |e_i|<=0.58 A_2+0.46sqrt(cal(E)).
$
Here we used $EE_alpha L|W-W_c|<=A_2$. In $sum_i (P_i-U\/3)z_i^2$ substitute this affine approximation and the identities #er(<harmonic>). Since $|sum_i z_i^2|<0.124$ and $EE_alpha Z z^2=EE_alpha z^3\/2$,
$
 abs(frac(U_hash,3)(2a_0-s^2)+frac(U_1,2)omega(1-4J^2))
 <=1.74sqrt(B_0)+0.61 A_2+0.49sqrt(cal(E)).
$ <momenterror>
Indeed the original sum has magnitude at most $sqrt(3B_0)$, and the errors enter with multiplier at most $1+0.124\/3$. At calibration the left side vanishes, since $omega=1$, the three $P_i$ are equal and the interpolant is exact there.

We have $0.495<U_hash<0.501$. Its two first derivatives have modulus below 2. Those of $U_1$ in $x,v$ have moduli below $6,0.002$ respectively. At calibration $|U_1|<10^(-6)$ and $|a_0|<1.1 dot 10^(-6)$. Subtracting the calibration identity from #er(<momenterror>) gives
$
 0.30 J_*<=1.74sqrt(B_0)+0.61 A_2+0.50sqrt(cal(E))+3.2|x-x_*|.
$ <momentbound>
For detail, the term from $2a_0$ at fixed $U_hash$ is at least $0.330J_*$ in magnitude. The difference in $s^2$ is at most
$
 4(0.030+1.1 dot 10^(-6))J_*+8(1.1 dot 10^(-6))^2 |omega-1| .
$
The change in $U_hash$ multiplies the calibration value of $(2a_0-s^2)\/3$, of modulus below $10^(-6)$. The product involving $U_1$ changes by at most
$
           3|x-x_*|+0.001J_*+10^(-6)(|omega-1|+0.13J_*).
$
Use $|omega-1|<=2.84sqrt(cal(E)\/(5 dot 10^(-6)))$ from #er(<delta>) and #er(<hermite>). This yields #er(<momentbound>). Finally
$
 frac(0.030,0.30^2)lr((frac(1.74^2,2.99)+frac(0.61^2,3)+frac(0.50^2,0.60)+frac(3.2^2,100))) < 1 .
$
Cauchy now contradicts #er(<exclusion>). This proves sufficiency at the selected point.

== A polynomial for the threshold <polynomial>

We can now eliminate the auxiliary parameters in #er(<tilt>). With $z=sqrt(6a)$ use the polynomials
$
 N&=6+4z-z^2, quad D=6+6z+z^2, quad R=z^2 N D, \
 P&=(6-2z+z^2)N D-3N^2-2D^2, quad Q=2D^2-3N^2 .
$
These polynomial names are local to this section. Write $[f,k]=f k'-k f'$ and put
$
 E=[R,Q], quad H=[P,Q], quad G=[P,R], quad
 Phi(z)=frac(3H^2+2G^2-2E^2,4z^2).
$ <endpointpoly>
Then $Phi$ is an integer polynomial of degree 18, with a unique root $z_*$ in $(1.41023,1.41024)$. The answer is $d_*=H(z_*)\/[c E(z_*)]$.

Indeed $B-q=N\/D$ and $6M=6-2z+z^2-c d z^2$, using #er(<MN>) for B and M. Multiplying the expression #er(<Qzero>) by $3D^2\/(1+g)$ gives $c d R-P-g Q$. This vanishes at the calibrated scale and distance. With d fixed at that distance it is nonpositive for all nearby scales, by the sufficiency just proved. A positive value would give a strict violation using the interior optimizer $m=N_"score"\/sqrt(c^2 d^2+N_"score"^2)$, with $N_"score"$ the N of #er(<MN>). Hence the derivative in z vanishes too. Solve these two linear equations to obtain $c d=H\/E$ and $g=G\/E$. Equation #er(<endpointpoly>) follows from $3(c d)^2+2g^2=2$.

The scale interval in #er(<boxes>) puts $z$ inside the indicated interval. On it $E< -9917$ and $Phi'>92814607$, while $Phi$ at the left and right endpoints is below $-179$ and above $749$ respectively. One can verify these bounds by expanding in ascending powers and bounding each signed monomial separately on the interval, evaluating endpoints exactly. Bisect 110 times by the sign of $Phi$ and apply the same monomial bounds to H and E on the final interval. Both are negative there. Squaring positive quantities gives #er(<digits>) and $0.33145901739797714672<a_*<0.33145901739797714673$. We do not require uniqueness of the optimal readout. #endproof

== Reproducing the interval inequalities <arithmetic>

The finite part of the argument consists of the signs and derivative bounds stated above. Here are details for repeating it. Use closed intervals with endpoints in units of $10^(-36)$. Read decimals exactly. Form sums and differences at opposite or matching endpoints as appropriate. For products take the least and greatest of four corner products and round outwards. Invert endpoints in reverse order for reciprocals on intervals avoiding zero. For squares use zero as lower bound at a sign change. For a nonnegative endpoint with scaled integer n bound its scaled square root by integer square root of $10^36 n$, adding one to the upper bound unless exact.

Carry each value with both first partials and the three second partials. Start a variable with the corresponding unit derivative and zero Hessian. Use the sum and product rules. For $r=1\/f$ and $q=sqrt(f)$ use
$
 r_i&=-f_i r^2, quad r_(i j)=-r(f_(i j)r+f_i r_j+f_j r_i), \
 q_i&=f_i\/(2q), quad q_(i j)=(f_(i j)-2q_i q_j)\/(2q).
$
Use interval operations on these formulas. Each subdivision below uses equal steps, rounding shared division points down to the grid and retaining both endpoints. The parameters lie in the full indicated intervals even when we seek a derivative at just one of them.

+ *Calibration.* Use #er(<MN>)–#er(<Qzero>) on #er(<boxes>). At each distance face evaluate at the scale midpoint and add the enclosure of $Q_a$ on the full rectangle times the possible displacement. Check the two signs in #er(<tilt>) on the scale faces with d ranging over $I_d$. For #er(<calibrationbounds>) and $G_v< -0.33$ split $I_a$ into 16 intervals. Use #er(<weights>) and $v_*=(1-p_2)\/(rho_*+p_2)$ before enclosing the partials at the chosen arguments. For each parameter carry forward the full interval from the smallest lower endpoint to the largest upper endpoint over the 16 slices. The rounded bounds in #er(<calibrationbounds>) are too loose for some later signs. This matters especially for $eta_0$. The derivatives in #er(<tilt>) and #er(<psiupper>) hold $d,eta_0,t$ fixed where applicable.
+ *First restriction.* Redo the shift tests with $d in I_d$. In #er(<narrow>) test the three offsets individually. For the subsequent interval and derivatives use
  $
   T^2&=y^2+eta_0 (2u+eta_0), quad rho=(1+eta_0\/u)\/g, \
   K&=1-1\/(2d^2)-2(x-1\/(2d))^2+2eta_0 (1-u), \
   epsilon_x&=h(y-x+eta_0\/d)\/sqrt(K)-c+(y+eta_0\/d)\/(sqrt(2)T).
  $
  Use $T rho\/sqrt(2)-j=T(rho\/sqrt(2)-sqrt(rho^2-1))$. For #er(<localbounds>) first add the full $x_*$ interval to the offset range in #er(<initialrange>), then split the resulting x interval into 64 parts.
+ *Exclusion by #er(<coarse>).* Use 64 intervals for the offset $x-x_*$ from $-0.0032$ to $-0.0004$. Bound $epsilon$ and hence $J_0$ above at the left endpoint of each. Use that upper value in $V=0.5-J_0$ and throughout #er(<coarse>), since increasing $J_0$ lowers the bound. The smallest lower bound on $h C P^2\/(2K^(3\/2))-epsilon$ exceeds $2.9 dot 10^(-6)$.
+ *Local comparison.* Use a four by four grid in $x,v$ from #er(<rectangle>), again adding the full $x_*$ interval to the closed offset range before subdividing. Evaluate #er(<twoidentities>) and #er(<twocalc>), then the affine coefficients of #er(<affinedef>). For a stable difference write $l=P\/(W_++W_-)$, $D_-=D(-v)$ and use
  $
    D_1=frac(E W_--(C-E v)l\/[(1+rho)(1-rho v)],W_+ W_-), quad D_0=D_-+v D_1 .
  $
  For $D_1\/A_1$ use $1\/(E D_0\/D_1-C)$. For the squared interpolation prefactor divided by $kappa$ use the canceled expression above #er(<momenterror>). Keep $-0.71<=Z<=1$ in each cell. For example the upper bounds for $Psi_(x x)$ and $Psi_(v v)+Psi_(x v)^2\/(-Psi_(x x)-200)$ are below $-499$ and $0.023$ respectively.

These small grids verify inequalities on entire intervals. The reduction from arbitrary reading effects to the inequalities is analytic.

#heading(numbering: none)[Reproducing the calculations] <check>

Both checks use only the standard library with CPython 3.12 or later and assertions enabled. From the version of the #link(site)[project repository] containing this paper run
#align(center)[#raw("python3 -IBS checks/instruments/verify.py") \
  #raw("python3 -IBS checks/readouts/verify.py")]

The first group from~#c(6) checks the geometry, both endpoints in #er(<thresholds>), two separators and the Pauli polynomial in Table~#link(<poly>)[2]. The second checks the constants in #er(<twothree>) and Section~#sec(<shifts>), both five-outcome scores in Section~#sec(<ternary>), the conic construction and both certificates for #er(<jump>), the discriminant #er(<disc>) and the sign repair #er(<correct>). It also checks the full interval covers in Section~#sec(<arithmetic>) and isolates the root in #er(<endpointpoly>). Square root enclosures use integer square roots on a rational grid. The general statements require the proofs.

#heading(numbering: none)[Contributions and review] <disclosure>

Chris Hadad directed the project, commissioned this manuscript and set the verification and disclosure requirements. OpenAI Codex, primarily GPT-6.3 Astra, developed the arguments, calculations and software, examined the literature, and wrote and typeset the manuscript. Separate AI contexts reconstructed results and checked the proofs. Two implementations use different interval grids and derivative formulas for the appendix. They share training and some assumptions, so they can share errors. No human verification of the mathematics, outside peer review, experimental demonstration or proof-assistant certification is claimed.

#heading(numbering: none)[References] <references>
#set text(size: 10.1pt, hyphenate: false)
#set par(leading: .49em, first-line-indent: 0pt, justify: false)
#let refitem(i, by, title, url, detail) = block(breakable: false, above: 5.5pt, below: 5.5pt)[
  #grid(columns: (1.95em, 1fr), column-gutter: .7em, align: (right, left),
    [\[#i\]], [#by, #link(url)[#title], #detail])
]
#let arx(id) = "https://arxiv.org/abs/" + id
#let pdf(id, page) = "https://arxiv.org/pdf/" + id + "#page=" + str(page)
#refitem(1, [S. Khandelwal and A. Tavakoli],
  [Simulating Quantum Instruments with Projective Measurements and Quantum Postprocessing],
  "https://journals.aps.org/prl/pdf/10.1103/bhr5-g71p",
  [_Phys. Rev. Lett._ *135*, 040202 (2025), doi:10.1103/bhr5-g71p. See Eq. (1), Theorems 1 and 2, and #link("https://journals.aps.org/prl/supplemental/10.1103/bhr5-g71p/SuppMat.pdf#page=3")[Supplement C] and #link("https://journals.aps.org/prl/supplemental/10.1103/bhr5-g71p/SuppMat.pdf#page=4")[Supplement D].]) <r1>
#refitem(2, [S. Khandelwal and A. Tavakoli],
  [Simulating quantum instruments with projective measurements and quantum post-processing],
  arx("2503.00956v2"), [arXiv:2503.00956v2 (2025). See #link(pdf("2503.00956v2",3))[p. 3], #link(pdf("2503.00956v2",10))[Appendix C] and #link(pdf("2503.00956v2",12))[Eqs. (D13)–(D16)].]) <r2>
#refitem(3, [F. Hirsch, M. T. Quintino, T. Vértesi, M. Navascués and N. Brunner],
  [Better local hidden variable models for two-qubit Werner states and an upper bound on the Grothendieck constant $K_G (3)$],
  pdf("1609.06114v4",6), [_Quantum_ *1*, 3 (2017), Lemma 2 and Appendix D.]) <r3>
#refitem(4, [M. Oszmaniec, L. Guerini, P. Wittek and A. Acín],
  [Simulating positive-operator-valued measures with projective measurements],
  pdf("1609.06139v2",3), [_Phys. Rev. Lett._ *119*, 190501 (2017).]) <r4>
#refitem(5, [S. Rout, P. Horodecki and S. S. Bhattacharya],
  [Robust certification of non-projective qubit measurements without inputs],
  pdf("2611.33559v1",13), [arXiv:2611.33559v1 (2026), Appendix A.2.]) <r5>
#refitem(6, [C. Hadad],
  [Two classical labels, one quantum output and a shared choice],
  archive+"instruments/shared-choice.md", [research note with #link(archive+"instruments/sharp-bounds.md")[sharp bounds], #link(archive+"instruments/equality.md")[equality cases], #link(archive+"instruments/white-noise.md")[four-label example], #link(archive+"instruments/pauli.md")[Pauli results] and #link(site+"/tree/"+revision+"/checks/instruments")[checks], 21 December 2026. Git revision #raw(revision).]) <r6>
#refitem(7, [S. Yu, N. Liu, L. Li and C. H. Oh],
  [Joint measurement of two unsharp observables of a qubit],
  pdf("0805.1538v2",1), [arXiv:0805.1538v2 (2008), Theorem 1.]) <r7>
#refitem(8, [O. Gühne, E. Haapasalo, T. Kraft, J.-P. Pellonpää and R. Uola],
  [Incompatible measurements in quantum information science],
  arx("2112.06784v3"), [_Rev. Mod. Phys._ *95*, 011003 (2023), Sec. III.A.]) <r8>
#refitem(9, [L. Guerini, J. Bavaresco, M. Terra Cunha and A. Acín],
  [Operational framework for quantum measurement simulability],
  pdf("1705.06343v2",18), [_J. Math. Phys._ *58*, 092102 (2017), Theorem 1 on the antipodal measurement.]) <r9>
#refitem(10, [G. Cobucci, R. Brinster, S. Khandelwal, H. Kampermann, D. Bruß, N. Wyderka and A. Tavakoli],
  [Maximally non-projective measurements are not always symmetric informationally complete],
  arx("2508.03652v2"), [_Phys. Rev. Lett._ *136*, 060201 (2026).]) <r10>
#refitem(11, [B. Grünbaum],
  [On some covering and intersection properties in Minkowski spaces],
  "https://faculty.washington.edu/moishe/branko/BG13.Covering.intersection.Minkow.pdf#page=7",
  [_Pacific J. Math._ *9*, 487–494 (1959), Theorem 3.]) <r11>
#refitem(12, [K. Matsumoto],
  [An example of a quantum statistical model which cannot be mapped to a less informative one by any trace preserving positive map],
  pdf("1409.5658v1",3), [arXiv:1409.5658v1 (2014), p. 3.]) <r12>
#refitem(13, [A. Jenčová], [Comparison of quantum binary experiments],
  arx("1110.4792v2"), [arXiv:1110.4792v2 (2012).]) <r13>
#refitem(14, [J. Strömberg],
  [Characterizing the projective simulability of quantum measurements and instruments],
  "https://lup.lub.lu.se/student-papers/search/publication/9229631",
  [Lund University (2026), Theorem 2, Eq. (4.6) and Appendix L after Eq. (401).]) <r14>
#refitem(15, [J. Kiukas, D. McNulty and J.-P. Pellonpää],
  [Amount of quantum coherence needed for measurement incompatibility],
  pdf("2011.07239v3",2), [_Phys. Rev. A_ *105*, 012205 (2022), Propositions 1 and 2.]) <r15>
