# A three-outcome test on the missing edge

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

Can the two sites with identical companion distributions
be merged without changing the answer? The [checksum
test](limits.md#a-large-correction-at-low-yield) shows what
such a step can miss. Here we keep all five site names. Alice can improve by waiting **if the measurement is
required**. Skipping the measurement altogether is better. We can
also exclude a leading win by every joint response to much more
general reports of bounded strength on these inputs.

The [all-length comparison](five-names.md) also excludes a
leading win on this preparation for **all** first reports,
including sharp measurements that use the individual names.

## Actual columns

Use three [five-site flags](ordered-rate.md), each independently prepared.
Call two sites H and three L. No HH pair occurs. Each HL pair has
mass $`2/15`$ and each LL pair $`1/15`$. Both endpoints are uniform on
all five sites. For each designation of H use the positive root
of the listed mass on each pair. At any fixed original pair the
six mixed and three LL designations give a total of one. Each
of the ten choices has probability $`1/10`$.

Bob sends the number of H survivors **modulo three** through
a noisy channel. For each of the three possible outcomes s its
likelihood is $`17/25`$ if the residue is s, and $`4/25`$ otherwise.
Use a single positive diagonal root per reported outcome. Even
the exact residue is not first recorded. All three maps have
rank 125, with distinct likelihood columns for each residue.
This is outside the family of stochastic reports of one Boolean
predicate. The likelihood at each outcome couples the three
positions. For instance with the third site L, selecting L and H
in each of the first two positions gives the successive
anti-diagonals $`17,4,4`$ at zero, in units of $`1/25`$.

Each response comprises three straddling cuts. Choose j of the
t mixed pairs to use H as the two-site part, uniformly among
those subsets. Everywhere else use a two-L part straddling the
pair. Each such position has exactly two choices, taken uniformly
and independently. Below are the probabilities of j, starting
at zero, in thousandths. At $`t=0`$ always choose zero.

| Report | Mixed pairs | Numerators in order |
| ---: | ---: | --- |
| 0 | 1 | 208, 792 |
| 0 | 2 | 71, 417, 512 |
| 0 | 3 | 45, 302, 589, 64 |
| 1 | 1 | 1000, 0 |
| 1 | 2 | 554, 0, 446 |
| 1 | 3 | 120, 0, 423, 457 |
| 2 | 1 | 1000, 0 |
| 2 | 2 | 1000, 0, 0 |
| 2 | 3 | 308, 0, 0, 692 |

Thus a compatible cut tuple has probability
$`q_s(j\mid t)/[\binom tj 2^{3-j}]`$ for this table q.
For words containing HH, isolate the smaller numbered
site on each pair. The column sums hold even at report
and input combinations that never occur. Use the square
root of the indicated probability of the actual reply.
At a fixed loss word e and record s, r the row weights for
x in that row, before normalization, are

```math
\frac{2^t b_s(x)}{30^3}\,
 \frac{q_s(j\mid t)}{\binom tj 2^{3-j}},
```

where $`b_s`$ includes the denominator 25. The occupied
pairs follow from x and e. Never average the orientation
multiplicities before applying the response.

## Comparing the choices

| Decision | Ebits per triple, rounded |
| --- | ---: |
| Best earlier cuts, omit measurement | 3.877443751082 |
| Best earlier cuts, measurement compulsory | 3.718375633251 |
| Later rule above | 3.740558360914 |
| Best later cuts, measurement compulsory | 3.740558444 |
| Use the next row cyclically | 3.698781805400 |
| Use the preceding row cyclically | 3.676660757463 |
| Interchange only rows 1 and 2 | 3.723678721467 |

Both rotations lose even to the certified earlier witness.
Interchanging just two rows need not. The later improvement
over the compulsory earlier optimum exceeds **0.0221827276630**
bits per triple. Even optimizing the reply to this report
cannot catch up with omission. The later optimum is
rounded to nine decimal places. Nothing here optimizes
over different receiver channels.

When omitting the test, on an HL pair choose H with probability
one half and each eligible two-L part with probability one quarter.
On LL split equally between its two choices. For any fixed
two-L cut each of the six crossed pairs contributes $`1/30`$.
For H each contributes $`1/15`$. Hence the survivor is uniform
on the side opposite the loss. This attains the universal
earlier bound $`\log_2(6)/2`$ per flag by averaging the two fair
orientations of each pair.

### Certifying the compulsory optimum

Use any strictly positive weights $`W_r(a)`$ on **every**
supported pair triple crossing a given r. At loss e and
record s, r predict x proportionally to $`W_r(a)b_s(x)`$,
where $`a_i=\{x_i,e_i\}`$. Write this normalized forecast
as $`Q_{e,s,r}(x)`$. At fixed a the best earlier choice
costs at most the largest among the charges

```math
\frac18\sum_{x\in a}\sum_s b_s(x)
 \log_2\frac{1}{Q_{a\setminus x,s,r}(x)}
```

over eligible r. This follows from cross entropy and the
requirement to use the **same** cut probabilities for all s.
Only after this maximum average over a. The converse allows
asymmetric, randomized choices on all three positions together.

For r using only H and two-L cuts, use $`2^t`$ times the
probability of r under the feasible earlier table in
[the verifier](../checks/modular_early.py), named
EARLY and given in units of $`10^{-22}`$. For every other
tuple use a product of three factors. Put 3 on an LL
pair when the smaller cut part has one H and one L,
and 2 otherwise. These are forecast weights only.
The five possible smaller-part types are H alone, L alone,
HH, HL and LL. Permuting positions and permuting sites
inside H and L preserves the formulas. The verifier takes
the 35 multisets of cut types and checks **all 3,984**
compatible labelled word inequalities on the representatives.
No symmetry is required of a competing kernel. At t mixed
pairs the maximum charges round to 3.47213234, 3.52667832,
3.55933921 and 3.87744375 in order. Each has weight
$`\binom3t4^t/125`$. The unrounded upper price and feasible
earlier score differ by less than $`10^{-20}`$ bits.
The [separate full calculation](../checks/modular_control.py)
checks 331,776 positive earlier histories and 222,912 later
ones without reducing by relabeling.

### Optimizing the later reply

We also obtained strict bounds of 3.7405584439 and 3.7405584443
bits per triple on the best later score. Allow the forecast
weights to depend on s. At each original word take the largest
charge over cuts **separately for each report** and only then
sum. This prices all joint replies to the given measurement.
The [calculation for both timings](../checks/modular_price.py) uses color
counts. Each axis has a fixed smaller-side composition and
endpoints of specified colors in its two sides. The three sites
outside that pair may have any compatible placement.

On each representative cut tuple the verifier enumerates
all choices of endpoint colors on both sides with at least
one available label, excluding HH. Across the 35 representatives
these give 222 cases. A row key contains the report, the survivor
sides and the actual loss **colors**. For a fixed labelled loss
with this key there are as many survivors of each indicated
color tuple as the product of the corresponding counts in the
survivor sides. Thus, when predicting a particular survivor,
multiply the weights by these counts only in the normalizer.
Within the menu, t and j fix the charge by relabeling. This
also lets the program evaluate a feasible later rule with
probability rows in billionths, directly from the actual
conditional probabilities. Zero entries contribute no mass.

For the upper comparisons the program first proposes positive
weights by multiplicative updates. On each tuple it raises the
weights where the predicted log loss is high relative to a
trial price. The fit and its stopping criterion carry no proof.
It rounds to positive integers, recomputes every normalizer
and every charge and compares the resulting **actual maxima**
with the claimed bounds. To enclose base-two logarithms it
extracts the integer part and repeatedly squares the normalized
ratio, dividing by two after crossing two. Lower and upper
calculations round down and up respectively on a grid with
192 fractional bits. After 80 steps the remaining normalized
logarithm is in the interval from zero to one. These bounds
also verify the earlier optimum to within a trillionth of a
bit. The floating proposal may differ on another machine.
Only a passing integer check certifies the displayed interval.

The [independent verifier](../checks/modular_late.py)
uses fixed integer tables and all 11,952 labelled inequalities.
The 35 families split by report. On an H and two-L family
used by the witness, take its prior times reply probabilities
as the weights. On each unused family take the positive
entry of BASE at the report and t, using the fifth column
instead of the fourth for one H cut and two two-L cuts at
$`t=3`$. Multiply by one factor per position. For a small
side containing one H and one L use the first or second
entry in FACTORS for that report when respectively the
small or large occupied endpoint is H. For a singleton L
part with an occupied H opposite it use the third. All
remaining factors are 10,000. The maximum conditional
charge at every unused family lies more than 0.00038 bits
below the corresponding minimum on the used families.
The feasible table and the global upper price differ by
less than $`10^{-20}`$ bits per triple. The improvement over
the displayed thousandths is only about $`8.31\cdot10^{-8}`$
bits per triple.

Independent repetitions of this report attain additive
scores. Even joint earlier choices induce valid earlier
marginals by independence of the triples, so conditional
subadditivity bounds the best earlier score by the sum
of the individual bounds. The same reasoning gives
additivity for later replies. For a more general channel the
[posterior estimate](bias.md) applies at every size.
Here changing one letter alters any outcome
likelihood by a factor of at most $`17/4`$, giving the floor
$`4/21`$. The test even applies if these probabilities are
postprocessed jointly and **only the resulting likelihood**
is used, or if the initial pair law is changed and coupled.
The compulsory comparison in the table needs the actual
channel and prior. It does not transfer to those variants.
