# When the surviving names are almost uniform

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

**A four-answer protocol that reaches the leading three-rail
target would have to leave a large, uneven box of possibilities.**
This earlier necessary condition holds in the [ordered five-site
experiment](counted.md), with any joint law on the occupied
pairs. It holds for noisy answers, joint replies and either
shape of separating cut. The [general length
theorem](reversals.md) now excludes a four-answer tie at all six
lengths from seven through twelve. The estimate here separately
quantifies the role of uneven survivor probabilities.

## A test on the actual outcomes

Fix one public preparation. For a given first answer put Alice's
reply rule on the original pair law **before** using the
probability of that answer. Normalize at the given reply.
This gives a hypothetical law Q of the occupied pairs.
For each choice of which sides survive, let q be the law
of the survivor word under Q with that orientation.

Count the supported names on the selected side at each
position. Let m be the product of those counts. Some words
in this product can still have probability zero. Put

```math
 D=(5/2)^n,\qquad
 \rho=\frac1m\left(\sum_x\sqrt{q(x)}\right)^2 .
```

Here $`\rho`$ is the squared overlap with uniform on that
product of names. Call a cell exceptional if **both**
$`m>D`$ and $`\rho<.95`$. A cell consists of the preparation,
first answer, reply and orientation.

Now use the **actual** protocol to weight the exceptional
cells. Include the probabilities of the preparation, both
messages and which sites survived. If the total is at most
**1.5 percent**, neither [channel conversion](counted.md)
can tie the leading high-loss coefficient of three rails.
The length-specific allowances can be larger.

| Saved flags | Allowed exceptional probability | Deficit before the allowance | Penalty per unit probability |
| ---: | ---: | ---: | ---: |
| 7 | 1.5% | .006537161 | .068620419 |
| 8 | 11.4% | .008654187 | .021000000 |
| 9 | 2.0% | .008357547 | .064198783 |
| 10 | 5.9% | .009187812 | .023000000 |
| 11 | 5.6% | .011470267 | .051122346 |
| 12 | 4.2% | .010551890 | .027600000 |

Subtract the last column times the actual exceptional
probability from the third. The result bounds
$`\Delta=n\ln(5/2)-H(X\mid E,S,R)`$ in nats from below.
At seven, for example, the result at 1.5 percent is greater
than .0055078. The exclusion needs only .005467.

Why distinguish these laws? On one selected side let the
three probabilities be .90, .05 and .05. An answer with
likelihoods $`1/18,1,1`$ makes the posterior uniform. Testing
the posterior would erase the very unevenness we need to
count. The cell's **weight** does use those likelihoods.
It is reduced by a factor of .15 on this side.

## Why a large box costs something

At any fixed answer and reply, the original orientations
are fair under Q. In one box let t be the mean first-answer
likelihood b under q. Its actual weight conditional on the
preparation is the pre-report reply weight times
$`t/2^n`$. Keep the loss conditional on the survivor. That
conditional law is unchanged when the likelihood is applied.

For each box the proof bounds a sum over its survivor words.
The same positive filter must account for every occurrence
of a word. The bound is particularly strong when the product
of supported names is small. In large products the sum of
square roots gives a second bound. It also counts zeros
inside the product. The [record, Appendix Q](../paper/record.pdf)
gives the two scalar inequalities and accounts for the maximum
penalty even if the second bound fails.

The counting has two forms. At even lengths the four candidates
share the same fair choices of endpoints. At odd lengths a
second calculation gives equal weight to **all** length-n
words over five names. It uses the same payment on a word
wherever that word occurs. Some candidate boxes necessarily
overlap. At seven, a full two-against-three configuration has
35 boxes with four high choices. Each contains 648 words.
The proof counts intersections of the 22,680-word sets for
different configurations. Four such lists cannot each claim
their full size. At nine we use a fixed weighted
average of the two valid estimates on the same tuples.
The underlying instrument is unchanged.

## Check the six rows

Run this from the root of the same revision with the Python
standard library and assertions enabled.

```sh
python3 -BS checks/large_boxes.py
```

[The program](../checks/large_boxes.py) checks the arithmetic
for every support size, including both sides of equal size,
the counts of intersecting boxes and the six final bounds.
Append a length to isolate a row. A partial run does not
verify the whole comparison. To challenge the proof, try a
reply that leaves no weight on some survivor words, or one
where the posterior on every occupied word looks uniform
only after Bob's measurement.

For larger exceptional probabilities these particular estimates
may be too weak to decide the leading comparison. The exact yield
still requires an entropy evaluation. The optimum with an arbitrary
sequence of local operations and classical messages remains open.
