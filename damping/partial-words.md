# Predicting an answer on some words

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

At seven saved flags there are 78,125 possible survivor
words. Suppose the first two letters already predict Bob's
answer whenever the word begins with 00, 01, 10 or 11. He
can do anything on the other 65,625 words. Even with a noisy
report, a joint preparation and as many answer labels as he
likes, this rule leaves too little entanglement to match the
three-rail leading coefficient in the [ordered experiment](counted.md).

**An error on every two-dimensional face can be allowed.**
The hypothesis is measured with equal weights on the 12,500
designated words. The actual input need not be uniform or
even give those words positive mass.

## The test

Choose any two positions and any four distinct ordered pairs
of letters there. Assign one answer to each pair. These four
answers can coincide. Average the probability of disagreeing
with the assigned answer over all words in this part of the
alphabet, uniformly. At any length from seven through twelve,
an error at most **5.6 percent** rules out a leading tie.

Here are the lower bounds on the deficit in millionths of a
nat for the whole bank. The last column rounds the necessary
deficit for exclusion upward.

| Saved flags | No errors | At most 5.6 percent | Cutoff |
| ---: | ---: | ---: | ---: |
| 7 | 15,644 | 5,566 | 5,467 |
| 8 | 18,614 | 7,296 | 6,248 |
| 9 | 21,532 | 8,491 | 7,029 |
| 10 | 24,399 | 9,948 | 7,810 |
| 11 | 27,217 | 10,970 | 8,591 |
| 12 | 29,985 | 12,233 | 9,372 |

## Why the uniform test applies to arbitrary preparations

Before applying a first-answer likelihood, draw Alice's
hypothetical reply to that answer. Each pair still has a
fair orientation. Every one of the positions beyond the two
fixed letters is free. For a fixed reply, the possible words
form boxes indexed by the side chosen at each free position.
The boxes have equal mass at this stage. Their volumes can
differ greatly.

Take a box of size B and the one obtained by reversing
every free side, of size C. Give the first a score equal
to half the logarithm of the ratio C/B. Give the other the
negative score. The mean score is zero. The uniform words
weight a box by its size. Under those weights the sum of
the exponentials on this pair of boxes is twice the
geometric mean of the two sizes. The difference from their
sum is a price the physical protocol must pay.

Errors can remove some of the favorable score. Clip it
at plus or minus the log of 1.4. The key is that every
candidate reply, averaged with its own probabilities before
applying Bob's likelihood, must return **the same original
survivor law**. This allows a compensation on error words
whose cost can be bounded uniformly. [Appendix P](../paper/record.pdf)
derives the inequality including the error term. All first
likelihoods must be defined on the full alphabet, including
words absent under the actual preparation.

## A sharp report with holes

Using names numbered from zero, label the four beginnings
00, 01, 10 and 11 by 0, 1, 2 and 3. Increase the answer by
one modulo four if the five remaining names satisfy

```math
 \sum_{i=0}^4 y_i=\sum_{i=0}^4 i y_i=0 \pmod 5.
```

On other beginnings, let the two answer bits be the parities
of the number of 3s at odd and even positions, counting
positions from one. This gives a complete deterministic
report on seven positions.

Fix any three of the five remaining letters. The coefficient
columns of the other two are independent modulo five, so
one of the 25 completions changes the answer. In particular
there is no full two-dimensional face on which the stated
rule works without error. The error is 4 percent. The bound
still gives a deficit above .007333 nats.

Run [the integer check](../checks/partial_words.py) from
the repository root.

```sh
python3 -BS checks/partial_words.py
```

It checks the table with both shapes of cut and counts the
500 changed words. The [general four-answer proof](reversals.md)
excludes a tie at seven through twelve for all joint preparations
and first reports with at most four answers. The separate test
here applies to every finite alphabet when the specified local
prediction is accurate enough. At seven, the [later
proof](noisy-seven.md) excludes a tie for every finite first
report.
