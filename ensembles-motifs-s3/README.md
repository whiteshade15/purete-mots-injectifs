# For which sets Σ of patterns of length 3 are all maximal Σ-avoiding injective words permutations?

Cyrus White (whiteshade15), with AI assistance (Claude). 28 December 2026. Not peer reviewed.

## Question

Elizalde, Hanlon and Hersh (arXiv:2610.07303, "EHH"), Question 12.4: for which collections Σ of patterns
are all maximal faces of the complex I_n^Σ of Σ-avoiding injective words over [n] permutations of [n]
(i.e. I_n^Σ is pure of dimension n−1)? This holds for all n iff Σ is **extendable** (the argument of
Elizalde, arXiv:2612.40442, Section 2, for one pattern; the direction used here is spelled out below): for every Σ-avoiding
permutation π of length m ≥ 0 and every j ∈ [m+1], the letter j can be inserted into π (entries ≥ j
are increased by 1) so that the result still avoids Σ. If (π, j) is a pair where no insertion works
(a *witness*, π of length m), then for every n ≥ m+1 the complex has a maximal face that is not a
permutation of [n]: write π on the alphabet {1, …, j−1} ∪ {n−m+j, …, n}; every missing letter has the
rank of j, so no letter can be added. Conversely if Σ is extendable every non-permutation face can be
enlarged. Warning: "all maximal faces are permutations" is stronger than "pure". For three of the
non-extendable sets below (S_3, {123,132,231,321} and its mirror {123,213,312,321}) there are only
finitely many avoiders and the complex is pure of a smaller dimension for large n (reviewer's check, n ≤ 7).

Known (EHH Prop. 6.7): Σ is extendable if no pattern of Σ has a consecutive ascent (i, i+1 adjacent), or
if none has a consecutive descent. EHH note that Σ = S_3 is not extendable.

## Result

**Theorem.** Let Σ be a nonempty subset of S_3. Then Σ is extendable if and only if, up to reversal and
complementation (applied to all patterns of Σ simultaneously), Σ is one of the following 11 sets:

    {123}  {132}  {123,231}  {132,213}  {123,231,312}                (covered by EHH Prop. 6.7 / Cor. 6.4)
    {123,132}  {132,231}  {132,312}  {123,132,231}  {132,213,231}  {132,213,231,312}      (new)

These 11 classes contain 31 of the 63 nonempty subsets of S_3. The other 32 subsets (12 classes) are
not extendable; a witness for each class:

    {123,321}: π=132, j=4      {123,132,213}: π=12, j=2      {123,132,312}: π=12, j=3
    {123,132,321}: π=213, j=1  {123,132,213,231}: π=12, j=1  {123,132,213,321}: π=12, j=2
    {123,132,231,312}: π=12, j=3   {123,132,231,321}: π=213, j=1   {123,132,312,321}: π=12, j=3
    {123,132,213,231,312}: π=12, j=1   {123,132,213,231,321}: π=12, j=1   S_3: π=12, j=1

(Example: for {123,132,213}, inserting 2 into 12 gives 213, 123 or 132, all forbidden.)

## Proofs for the six new extendable classes

Letters of π are named after relabelling, so j is a new value. If π is empty, just insert j. "Left arm" etc. refer to the shape below.

1. **{123,132}.** π avoids Σ iff every letter has at most one larger letter to its right. Rule: insert j
   immediately before the leftmost letter a₀ < j that has a larger letter to its right; if there is no
   such letter, at the end. Check: letters > j and letters to the right of j are unaffected. A letter
   a < j to the left of j had no larger letter to its right and now has one (j). For j itself: every
   letter c > j to the right of j is to the right of a₀ and larger than a₀, and a₀ has at most one such.
2. **{132,231}.** π avoids Σ iff no letter has a smaller letter on each side, iff π is decreasing down to
   its minimum and increasing afterwards. Rule: insert j immediately before the leftmost letter smaller
   than j; if j is the new minimum, immediately after the old minimum. The result has the same shape.
3. **{123,132,231}.** π avoids Σ iff it has the shape of case 2 with at most one letter after the minimum
   (an increasing triple needs two letters after the minimum). The rule of case 2 does not change the
   number of letters after the minimum, except when j is the new minimum, where the old minimum moves
   to the decreasing part.
4. **{132,312}.** π avoids Σ iff every letter is larger than all earlier letters or smaller than all
   earlier letters. Rule: insert j immediately before the first letter lying on the other side of j than
   π₁; if all letters are on the same side of j, at the end. Then j is larger (or smaller) than all
   earlier letters; a later letter z was larger (smaller) than all earlier letters, among which there is
   one on each side of j or z itself is the first letter on the other side, so z compares with j as it
   does with the earlier letters.
5. **{132,213,231}.** π avoids Σ iff π is empty or π = m, m−1, …, k+1, 1, 2, …, k for some k ≥ 1 (shape of
   case 2, and avoiding 213 forces every letter after the minimum to be smaller than every letter before
   it). Call 1, 2, …, k (minimum included) the increasing part. Rule: if j is smaller than all letters
   before the minimum, insert it in the increasing part in increasing order (immediately before the old
   minimum if j is the new minimum); otherwise insert it among the letters before the minimum in
   decreasing order. In both cases the result is again of the stated form.
6. **{132,213,231,312}.** π avoids Σ iff π is increasing or decreasing (case 5 with k = m or k = 1, since
   312 excludes the others). Insert j in sorted position.

The rules are checked by `rules.py` on all avoiders of length ≤ 10; a separate reviewer re-implemented
the characterisations (all permutations of length ≤ 9) and the rules (length ≤ 11) and re-derived the
whole classification for all 63 subsets with his own program.

## Programs (Python 3, no dependency)

- `python3 s3.py 8` enumerates, for one representative of each of the 23 classes, all Σ-avoiding
  permutations of length ≤ 8 and all j, and prints the first witness or `None` (output: `s3.out`).
- `python3 rules.py 10` checks the six insertion rules (output: `rules.out`, last line `ALL OK`).

## Caveats

- This is a small, complete case of Question 12.4, not an answer to it in general.
- Literature searched on 28 Dec 2026: arXiv, OpenAlex and Zenodo for "pattern-avoiding injective words";
  only the two papers above were found. This is not a proof of novelty.
