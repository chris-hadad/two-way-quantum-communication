# Why changing just the strength of the merge fails

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

The [previous chapter](merge.md) used a family of paired operators and checked a square of thresholds. Here a second calculation gives a different mixture and rules out an entire class of local repairs. The inequalities at $`k=6.8`$ leave room for a strict gain. A finite product instrument below earns **2.8188510763579 to 2.8188510763580 bits per successful pair** and meets the two inequalities with equality. Its leading advantage over the three-use benchmark is between 0.0002137432433 and 0.0002137432434 bits per use per unit of $`v`$.

**This instrument fails a necessary LOCC test.** Changing the parameter to $`k=5.8`$ rules out the specified refined instrument. A separate bound below covers mixtures of all matching projectors of any size, the merged construction with its stated pairwise cancellations at *any* weight, and arbitrary zero-yield product outcomes. The bound concerns this family. It leaves open other product maps, different cancellation strategies and other ways to process the state.

## Input and rate normalization

Write $`e`$ for a two-element lost set in one block. The one-survivor event has probability $`p=3v(1-v)^2`$, since the three excitations give three choices of survivor. Conditional on success the input to the measurement is the uniform mixture of the 28 unit vectors

```math
6^{-1/2}\sum_{x\notin e}|e\cup\{x\}\rangle_A |x\rangle_B.
```

Indeed, a fixed pattern of the loss Kraus operators has amplitude $`(1-v)\sqrt v/\sqrt{56}`$ on each of these six terms. In a pair there are $`28^2`$ patterns and 36 terms per pattern. Set $`D=28^2\cdot36=168^2`$. Before any instrument scaling, a pure output with unnormalized Schmidt amplitudes $`a_i`$ from one pattern has mass $`n/D`$ where $`n=\sum_i |a_i|^2`$. Its mass times positive reverse coherent information is

```math
D^{-1}\left(n\,\log_2 n - \sum_i |a_i|^2\,\log_2 |a_i|^2\right),
```

with the value zero for zero mass. Each nonzero refined output below has $`S(AB)=0`$.

Collect successes from a long stream of eight-use blocks and pair them. The number of pairs per use tends to $`p/16`$. The single-excitation benchmark gives $`v\,\log_2(3)/3`$ per use, so the pair target at leading order is $`L_*=(16/9)\,\log_2(3)`$. This normalization uses pairing after announcement. No lost-set information is given to either party.

## An explicit product list

Take a fixed pattern $`(e_1,e_2)`$, use the six rails outside each lost set as indices 0 through 5, and write

```math
x=(i,j),\qquad S(x)=(e_1\cup\{i\},e_2\cup\{j\}).
```

The prototype prescribes columns for $`S(x)`$ on Alice and $`x`$ on Bob. All other columns vanish. If an actual surviving term belongs to this support, each Bob index must be the only element of its Alice triple outside the corresponding prescribed lost set. Thus its actual lost pattern equals the prescribed one and its cells match. The construction includes every pattern as a possible measurement label.

The first three prototypes project onto the following cell sets on both sides, retaining a distinct orthonormal output label per cell.

* $`A`$ uses a $`4\times2`$ rectangle with the last corner deleted.
* $`B`$ uses a $`3\times3`$ rectangle with the last two cells of the last column deleted.
* $`C`$ uses a full $`4\times2`$ rectangle.

They have $`m=7,7,8`$ respectively, each with mass $`m/D`$ and reward $`m\,\log_2 m/D`$.

The fourth prototype $`H(t)`$ is a **group of distinct refined outcomes**. Use $`t=4/5`$ for the gain and let $`u=t/6`$. The main map uses two rows. In the first three columns it maps each cell to a separate label with unit amplitude on each side. On the six remaining cells, denoted by $`J`$, both sides use one common seventh label. The amplitudes on cell $`x\in J`$ are $`\sqrt{u}\,z_x`$ and $`\sqrt{u}\,\overline{z_x}`$, respectively. Use independent uniform cube roots of unity for the six phases, with a separate measurement outcome for each phase choice.

For **each unordered pair** $`\{x,y\}\subset J`$, add a product map supported just there. Both cells go to a single common label, with the same phased amplitudes as above except for an extra minus sign on Alice's $`y`$ column. Use the same uniform phase average for each map. The main map has amplitudes $`(1,1,1,1,1,1,t)`$. Every one of the 15 added maps has amplitude $`u-u=0`$ on the actual input. The main map alone therefore accounts for all the group's mass and reward, which before instrument scaling are

```math
n(t)/D=(6+t^2)/D,\qquad
 R(t)/D=\big[(6+t^2)\,\log_2(6+t^2)-t^2\,\log_2(t^2)\big]/D.
```

The zero outputs still contribute to completeness and to the proposed inequalities.

### Operator completeness

Write a product basis index as $`(x,y)`$ for $`(S(x),y)`$ inside a prototype. Averaging a Gram entry between $`(x,y)`$ and $`(x',y')`$ kills it unless its character $`\overline z_x z_{x'} z_y \overline z_{y'}`$ is trivial on the low cells. High cells already have diagonal Gram matrices. Exponents on low cells have absolute value at most two, so the cube-root average leaves just diagonal entries and entries between $`(x,x)`$ and $`(y,y)`$ for distinct low cells. Each such off-diagonal entry is $`+u^2`$ from the main map and $`-u^2`$ from precisely its one pair map. This gives exact diagonality on the full input. Real signs alone in the average would also preserve swapped entries.

On the full input write $`N,P,Z`$ for sums of diagonal effect entries having respectively two, one, or zero incidences $`x_i\in S_i`$. Within a prototype this is the number of matching coordinates between its two cells. On the identity these sums are $`D(1,10/3,25/9)`$, since a single block has 168 incidences and 280 nonincidences. For a matching projector with row and column degrees $`r_i,c_j`$,

```math
N=m,\quad P=\sum_i r_i^2+\sum_j c_j^2-2m,\quad Z=m(m-1)-P.
```

For the group $`H(t)`$, the main map has total diagonal mass $`(6+t)^2`$ and matched diagonal mass $`6+t^2/6`$. The 15 pair maps add $`60u^2`$ to the total and $`30u^2`$ to the matched mass. Of the 15 pairs, nine share one coordinate. Summing yields

```math
(N,P,Z)=\big(6+t^2,\ 18+6t+t^2,\ 12+6t+2t^2/3\big).
```

For each product outcome, use the local squared column norms as unnormalized masses $`\alpha,\beta`$. For each first-axis triple $`T`$ and second-axis rail $`j`$ let $`U=\alpha(S_1=T)`$, $`Q=\alpha(S_1=T,j\in S_2)`$, $`C=\beta(x_2=j)`$, and $`V=\beta(x_1\in T,x_2=j)`$. With $`[s]_+=\max(0,s)`$, the test is

```math
G_k=\sum_{T,j}\big((U-kQ)(C-kV)-[kQ-U]_+[kV-C]_+\big).
```

The sum of the first products is $`(N+P+Z)-k(2N+P)+k^2N`$. On a matching projector with $`k\ge6`$ the subtracted part is $`\sum_{ij\text{ occupied}}(k-r_i)(k-c_j)`$, so

```math
G_6=G_{6.8}=m^2-\sum_{ij\text{ occupied}}r_i c_j.
```

The same formula holds at 5.8 if the maximum degree is at most five. For $`H(t)`$ the relevant nonzero row totals are $`3+t/2`$, the column totals are 2 or $`2u`$, and both individual cell entries are 1 or $`u`$. For $`k>2`$ the full group's value is

```math
G_k=-6(k-2)[3+t/2-k]_+ -(k-2)t[3-(k-3)t/6]_+ +t^2/3.
```

The last term comes from the six disjoint-coordinate pairs, each contributing $`2u^2`$. The other nine pair maps contribute zero. Transposition exchanges the two arguments of the symmetric summand on the relevant rows and columns, preserving the displayed values in either orientation.

| Group | $`N`$ | $`P`$ | $`Z`$ | $`G_{6.8}`$ | $`G_{5.8}`$ |
|---|---:|---:|---:|---:|---:|
| A | 7 | 24 | 18 | 3 | 3 |
| B | 7 | 22 | 20 | 4 | 4 |
| C | 8 | 32 | 24 | 0 | 0 |
| H(4/5) | 166/25 | 586/25 | 1292/75 | −17552/1875 | −14572/1875 |

Use the positive weights

```math
(w_A,w_B,w_C,w_H)=\frac{(123648,925280,109289,435000)}{11105208}.
```

For each group include both orientations equally and all independent rail permutations on the two axes, applying the same permutation to both parties on a given axis. Multiply each raw effect by $`D w_i/[2(8!)^2]`$ and also by $`3^{-6}`$ for each phased outcome in $`H`$. Simply multiply one local Kraus factor by the square root of this scale. The scale multiplies mass, reward, diagonal totals and $`G_k`$ linearly. The weights are group coefficients, so the full weight of $`H`$ applies to *each* of its 16 phase averages.

The weighted table sums exactly to

```math
(1,10/3,25/9,0,86420/1388151).
```

Permutations act transitively on a single incidence type, and equal orientations split $`P`$ in half. Consequently each diagonal input entry gets exactly one, and the off-diagonals already cancel. The complete product list has zero summed $`G_{6.8}`$ in each orientation. Its credited pair reward is

```math
L=7(w_A+w_B)\,\log_2 7+24w_C+w_H R(4/5).
```

The lower bound on $`L`$ even gives $`(1-1/5000)^2L>L_*`$. Hence the formal separable score beats the benchmark for every $`0< v\le 1/5000`$.

## A second necessary test

For any $`k\ge8/3`$, the identity has $`(U,Q,C,V)=(56,21,8,3)`$ for each $`T,j`$, so $`G_k=0`$. For fixed $`b`$, the function

```math
f(a,b)=ab-[-a]_+[-b]_+
```

is linear in $`a`$ when $`b\ge0`$ and equals $`\min(0,ab)`$ when $`b< 0`$. It is concave and positively homogeneous in each argument separately. Local branching splits just one argument additively, because the children sum to the local parent effect. Thus the sum of children never exceeds the parent, proving the necessary LOCC inequality for every such $`k`$. This proof works directly on the original local spaces through cumulative local Kraus operators. If a specified single-Kraus outcome is refined further, positivity and rank one of its Choi operator force proportional suboutcomes, preserving the sum. For almost-surely terminating trees, apply the inequality at finite depth and use the bound $`|G_k|\le (1+k)^2\mathop{\mathrm{Tr}}\nolimits(M)`$ on an effect $`M`$ to discard the vanishing residual trace.

In particular the constructed list has $`D^{-1}\sum G_{5.8}=86420/1388151>0`$. It cannot be implemented as that refined local instrument. This conclusion concerns a measurement on the full input space and does not assert a state-specific impossibility.

## A uniform bound for the enlarged family

At $`k=29/5`$ put

```math
a=1.57919,\quad b=0.19609,\quad c=0.01205,\qquad
 F=aN+b(P+Z)+c(P+2G_k).
```

These terminating decimals are exact. For every group considered below the unnormalized reward (physical pair reward times $`D`$) is at most $`F`$. Therefore for any complete LOCC list composed of them the pair score is at most

```math
a+55b/9+10c/3=633979/225000=2.8176844444\ldots < L_*.
```

This bounds the specified clipped reverse coherent information. Here the term “matching projector” means a projector on the same cell set in both local labelings at a fixed loss, with no restriction on the shape.

**Arbitrary zero-yield product outcomes.** Splitting the nonnegative diagonal weights down to single basis entries separately on each side gives $`G_k\ge Z-(k-1)P`$ by the same separate superadditivity. Thus $`F\ge aN+[b-(2k-3)c]P+(b+2c)Z\ge0`$. No restriction to diagonal Kraus operators is needed here.

**All matching projectors.** Let $`R_4`$ count filled rectangles of four cells. For a disjoint-coordinate unordered pair of cells, count how many of its two crossed corners are present. The sum $`G_6=m^2-\sum r_i c_j`$ counts missing crossed corners over these pairs. Comparing with $`m(m-1)-P`$, which counts both orders of each disjoint pair, gives

```math
P+2G_6=m(m-1)-4R_4+2\#\{\text{disjoint pairs with neither crossed corner}\}.
```

Also $`G_6\ge0`$. Going from 6 to 5.8 decreases $`G`$ only on an edge with one endpoint of degree six and the other of degree $`d\le5`$, by $`(6-k)(k-d)`$. Each such edge contributes at least 5 to $`P`$, exceeding $`2(6-k)(k-1)`$, so $`P+2G_k\ge0`$ throughout.

For $`m=6,7,8,9`$, sorting row degrees $`r_1\ge r_2\ge\cdots`$ bounds the rectangle count by $`\sum_i(i-1)\binom{r_i}{2}`$. The respective partition maxima are $`3,3,6,9`$. If there is a degree-six row or column, it is unique and every rectangle needs two of the remaining $`m-6`$ cells, giving $`R_4\le\binom{m-6}{2}`$. The decrement in $`2G`$ in that case is $`2(6-k)(6k-m)`$. Together these bounds give $`P+2G_k\ge18,30,32,36`$ respectively. Substitution verifies $`am+bm(m-1)+c(P+2G_k)\ge m\,\log_2 m`$ for all 36 sizes, using zero as the lower bound outside these four. The exact verifier checks the partitions and each log comparison.

**The merged group at any weight.** For $`H(t)`$ with the same 15 pair cancellations and $`t\ge0`$, let $`\Delta(t)=F(t)-R(t)`$. On $`0\le t\le28/5`$ the displayed group formulas give $`F=A+Bt+Ct^2`$, with

```math
A=6a+30b+18c,\quad B=12b+c(6-6(k-2)),\quad
 C=a+5b/3+c(5/3+(k-3)(k-2)/3).
```

For positive $`t`$,

```math
R'=2t\,\log_2(1+6/t^2),\qquad
 R''=2\,\log_2(1+6/t^2)-24/((6+t^2)\,\ln\,2),\quad
 R'''=24(t^2-6)/(t(6+t^2)^2\,\ln\,2).
```

Thus $`\Delta''`$ increases up to $`\sqrt6`$ and stays positive afterwards within this interval, since $`\ln(1+x)\le x`$ gives $`R''\le0`$ for $`t\ge\sqrt6`$. The verifier certifies

```math
\Delta(0)>0,\quad \Delta'(0+)=B>0,\quad
 \Delta(0.83)>0.006,\quad -0.025< \Delta'(0.83)< 0,
 \quad \Delta''(0.83)>2,\quad \Delta'(0.85)>0.
```

So the minimum can occur only at zero or in $`[0.83,0.85]`$, where the tangent bound gives $`\Delta>0.006-0.02\cdot0.025>0`$. For $`t\ge28/5`$, the two negative positive-part terms in $`G_k`$ each have derivative bounded below by $`-3(k-2)`$ wherever differentiable. Hence $`F'\ge2at-12c(k-2)>17`$, while $`R'\le12/(t\,\ln\,2)< 4`$. Continuity at the breakpoints finishes the proof.

This last family bound keeps the 15 pair maps at their specified relative scales. A different way to cancel the main map's coherences would require its own analysis.

## Reproduction

Run [the verification](../checks/cancellation.py) with
$`D=28\,224`$ as above. It checks both orientations, the
surviving Gram entries, integer partitions of the relevant
sizes and the logarithmic and derivative inequalities.
The signs use rational intervals with the odd series for
$`2\mathop{\mathrm{atanh}}\nolimits`$ through degree 47 and
a geometric tail after removing powers of two. No output
of a floating optimizer enters the proof.
