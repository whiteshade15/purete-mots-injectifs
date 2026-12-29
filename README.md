# Purity of complexes of pattern-avoiding injective words: an infinite family of patterns with non-pure complexes, and a purity criterion

Cyrus White (whiteshade15), with AI assistance (Claude). 28 December 2026. Not peer reviewed.

See also: [`ensembles-motifs-s3/`](ensembles-motifs-s3/README.md), the classification for sets of patterns of length 3 (EHH Question 12.4).

## Setting

For a pattern σ ∈ S_k, Elizalde, Hanlon and Hersh (arXiv:2610.07303, "EHH") study the complex I_n^σ of
σ-avoiding injective words over [n]. Their Question 12.1(1) asks for which σ the complex is pure of
dimension n−1 for all n. Elizalde (arXiv:2612.40442) reformulates this: *inserting j* into π ∈ S_m means
adding 1 to the entries ≥ j and placing j in one of the m+1 gaps. σ has the **extendable avoiders
property** ("σ is extendable") if for every σ-avoiding π ∈ S_m and every j ∈ [m+1] some insertion of j
avoids σ. I_n^σ is pure for all n iff σ is extendable. A pair (π, j) with π σ-avoiding and all insertions
containing σ is called a *witness* (σ is then non-extendable). If σ does not start with its largest entry,
a witness of length m gives one of every length m′ ≥ m (put a new largest letter first: it cannot be used
by an occurrence, and the insertion in front of it still contains the insertion in front of π), so I_n^σ
is not pure for every n > m.

Known before this note:
- EHH Cor. 6.4 and Prop. 6.5: σ is extendable if it starts or ends with its smallest or largest entry, or
  if it has no consecutive ascent (entries i, i+1 in adjacent positions) or no consecutive descent
  (i+1, i in adjacent positions).
- Elizalde: every σ of length ≤ 5 is extendable; σ = 325614 is not (witness of length 14); no pattern of
  length 6 has a witness of length < 14.

Extendability is preserved by reversal and by complementation. Up to these symmetries, exactly 17
patterns of length 6 are not covered by the two EHH criteria (`lemma.py`):

    213465 213564 213645 214563 215634 216345 216453 231654 312654
    215643 216534 236154 236514 256143 265134 356214 325614

## Results

**Theorem 1 (gluing criterion).** Let σ ∈ S_k. Suppose that for every consecutive descent D and every
consecutive ascent U of σ there is a cut 1 ≤ c < k such that σ is a direct sum α ⊕ β or a skew sum
α ⊖ β with |α| = c, and D and U lie on different sides of the cut. Then σ is extendable.

This contains EHH Prop. 6.5 (no D or no U) and Elizalde's two length-5 cases 21453 = 21 ⊕ 231 and
21534 = 21 ⊕ 312. It proves that the first 9 of the 17 patterns above are extendable. It covers 51 of
the 159 classes of length 7 left open by EHH, and 315 of 1544 of length 8.

**Theorem 2 (inflation).** Let σ be non-extendable with witness (π, j), and suppose σ has exactly one
consecutive ascent (a, a+1). For r ≥ 2 let σ↑r be obtained from σ by replacing this ascent with an
increasing run of r adjacent entries with consecutive values. Then σ↑r is non-extendable: a witness is
obtained from π by replacing every letter with an increasing block of r−1 adjacent letters with
consecutive values, the new letter having its value between the blocks of j−1 and j. That is, the
witness has length m(r−1) and new letter (j−1)(r−1)+1. The block size r−1 matters: the proof needs
blocks shorter than the run (to avoid σ↑r) and long enough to rebuild the run from one block and one letter.
The same holds with "descent" and decreasing runs/blocks (apply the theorem to the complement).

**Corollary 3.** For all q, r ≥ 2 the pattern

    σ(q, r) = (q+1) q … 2  (q+3) (q+4) … (q+r+2)  1  (q+2)        (length q + r + 2)

is non-extendable, with a witness of length 14 (q−1)(r−1). Here σ(2,2) = 325614 is Elizalde's pattern,
σ(2,3) = 3256714, σ(3,2) = 4326715. Hence for every k ≥ 6 there are k−5 non-extendable patterns σ(q, r)
of length k, and I_n^{σ(q,r)} is not pure for n > 14 (q−1)(r−1).

**Computation 4 (length 6).** For each of the 7 remaining classes
215643, 216534, 236154, 236514, 256143, 265134, 356214 there is no witness of length ≤ 15
(length 14 by `pur.py`, length 15 by `full.py`, a second encoding; both use the solver CaDiCaL), and
none of length 16 for 215643 and 216534 (`full.py`). See `sat_results.txt` for exactly what was
completed. An independent exhaustive program of the reviewer confirms this only up to length 10.
Two of them are settled by Theorem 5 below.

**Theorem 5 (computer-assisted).** The patterns 236154 and 356214 are extendable. More precisely, for
these σ, for every σ-avoiding π of length m ≥ 1 and every j, inserting j immediately to the left or right of one of its
value-neighbours avoids σ.

So, for length 6: 11 of the 17 classes are extendable (9 by Theorem 1, 2 by Theorem 5), one (325614) is
not, and 5 are undecided: 215643, 216534, 236514, 256143, 265134. For these five the method of Theorem 5
fails (blocking configurations with 11 or 12 letters exist, also when the two end gaps are added to the four
neighbour gaps), so a proof would need other insertions.

## Proofs

Throughout, π avoids σ, j ∈ [m+1], and letters of π are named by their value after the relabelling
(entries ≥ j increased by 1), so the new letter j differs from all letters of π.

**Observation (EHH, proof of Prop. 6.5).** Let x be a letter of π with no letter of π having value
strictly between x and j (a *value-neighbour* of j). If j is inserted immediately to the left or right of
x and the result contains σ, then every occurrence of σ uses both j and x (otherwise replace j by x and
get an occurrence in π). As j and x are adjacent in position and no letter lies between them in value,
they play a consecutive ascent or a consecutive descent of σ.

*Proof of Theorem 1.* A value-neighbour x exists if m ≥ 1 (the case m = 0 is clear). Suppose both
insertions next to x contain σ. Say j > x (the case j < x is identical with left and right exchanged).
Inserting j to the left of x gives an occurrence O′ in which (j, x) plays a consecutive descent D;
inserting j to the right gives an occurrence O″ in which (x, j) plays a consecutive ascent U.
Removing j: in π, O′∖{j} is an occurrence of σ with the two entries of D merged into one, x being the
merged entry, and every other entry lies, relative to x, in the same quadrant (NE, NW, SE, SW) as the
corresponding entry of σ relative to D. Likewise for O″∖{j} and U.
By hypothesis σ = α ⊕ β or α ⊖ β with D and U in different parts. Assume σ = α ⊕ β with D in α and U in
β; the other three cases are symmetric. In σ every entry of α is SW of both entries of U, and every
entry of β is NE of both entries of D. Let A be the letters of O″ playing the entries of α (it does not
contain x or j, since those play U ⊂ β) and B the letters of O′ playing the entries of β. Then all
letters of A are SW of x in π and all letters of B are NE of x in π. Hence every letter of A is to the
left of and smaller than every letter of B; A is an occurrence of α and B an occurrence of β.
So A ∪ B is an occurrence of α ⊕ β = σ in π, a contradiction. ∎

*Proof of Theorem 2.* Let s = r − 1, let π⁺ be π with every letter v replaced by a block
v₁ < v₂ < … < v_s of adjacent letters with consecutive values (so π⁺ ∈ S_{ms}), and let j⁺ be the new
letter, whose value lies between the blocks as j lies between the letters of π. Write σ⁺ = σ↑r and R for
its run. For r = 2 there is nothing to prove; let r ≥ 3.

(i) *π⁺ avoids σ⁺.* Take an occurrence of σ⁺ in π⁺. The entries of the occurrence lying in one block
are increasing and form an interval of the occurrence both in position and in value, so they play
entries of σ⁺ that are adjacent in position with consecutive increasing values: a chain of consecutive
ascents of σ⁺. Since (a, a+1) is the only consecutive ascent of σ, all consecutive ascents of σ⁺ are
inside R. So each block contains at most one entry of the occurrence, except that it may contain several
entries of R, and at most s = r − 1 of them. Keeping one letter in each block gives an occurrence in π
of σ↑r′, where r′ ≥ 2 is the number of blocks meeting R (r′ ≥ r/s > 1). But σ↑r′ contains σ
(delete r′ − 2 entries of the run), so π contains σ, a contradiction.

(ii) *Lifting.* Let w be π with j inserted somewhere and O an occurrence of σ in w. The two entries of
the ascent (a, a+1) are played by letters e₁, e₂ of w. If one of them, say e, is a letter of π whose
whole block lies on one side of j⁺ in the corresponding insertion into π⁺, then replacing e by its
block (s letters) and every other letter of π in O by one letter of its block gives an occurrence of
σ⁺ (the block of e together with the other one of e₁, e₂ forms an increasing run of s + 1 = r adjacent-in-pattern
entries with consecutive pattern values, and all other relative positions and values are unchanged).

(iii) *Gaps between two blocks, or at the ends.* Such a gap of π⁺ corresponds to a gap of π. Inserting
j there gives an occurrence O of σ; at most one of e₁, e₂ is j, the other is a letter of π whose block
is on one side of j⁺. By (ii) the insertion of j⁺ contains σ⁺.

(iv) *Gaps inside the block of a letter u.* Let O_L and O_R be occurrences of σ in π with j inserted
immediately to the left, resp. right, of u. For O_L represent u (if used) by the last letter u_s of its
block, which is to the right of j⁺; for O_R by the first letter u₁. All other blocks lie on the same
side of j⁺ as their letters lie with respect to j in either insertion. By (ii), O_L lifts to an
occurrence of σ⁺ unless {e₁, e₂} = {j, u}, i.e. (j, u) plays (a, a+1), which forces j < u; and O_R
lifts unless (u, j) plays (a, a+1), which forces u < j. Both cannot happen. ∎

*Proof of Theorem 5.* Call (π, j) *blocked* if π has at least one letter, avoids σ, and each of the (at most four) insertions of j
immediately left or right of a value-neighbour of j contains σ. Suppose a blocked pair exists. By the
Observation, each such insertion has an occurrence using j, the neighbour x, and 4 other letters.
Let ρ be π restricted to the neighbours and these at most 16 letters (at most 18 letters). Then ρ avoids
σ, the neighbours of j are the same, and since j is adjacent to x the same occurrences appear after
inserting j next to x in ρ: (ρ, j) is blocked. Padding: if j has a neighbour above it, add a new largest
letter in front of ρ; otherwise add a new smallest letter in front. Since σ starts neither with 6 nor
with 1 the new letter is in no occurrence of σ, the neighbours of j are unchanged, and the pair stays
blocked. So a blocked pair with exactly 18 letters exists, for some number t ∈ {0, …, 18} of letters
below j. `python3 strat.py SIGMA 18` encodes the existence of such a pair as a SAT instance for each t
(variables: relative positions of the 18 values); for σ = 236154 and σ = 356214 all 19 instances are
unsatisfiable (`strat18.out`, about 4 minutes each pattern, solver CaDiCaL). A separate reviewer
reproduced all 38 results with his own encoding and the solvers Glucose4 and MapleChrono, and found no
blocked pair by exhaustive search up to 11 letters. ∎

*Proof of Corollary 3.* 325614 has the single consecutive ascent 56, so σ(2, r) = 325614↑r is
non-extendable by Theorem 2 with a witness of length 14(r−1). Its only consecutive descent is 32
(the run is increasing, and r+4 is followed by 1, and 1 by 4), so the descent version of Theorem 2
applies and gives σ(q, r) with a witness of length 14(r−1)(q−1). ∎

## Programs (Python 3; `pur.py`, `full.py`, `strat.py` need `python-sat`)

- `python3 lemma.py 8` lists the classes left by EHH and those covered by Theorem 1
  (expected: 2/2 for length 5, 9/17 for length 6, 51/159 for length 7, 315/1544 for length 8).
- `python3 family.py 3 3` builds the witnesses of Corollary 3 for q, r ≤ 3 and checks them by direct
  search (expected last line `ALL OK`; about 3 s).
- `python3 pur.py 325614 14` finds a witness (about 2 min); `python3 pur.py SIGMA m` prints `UNSAT`
  if σ has no witness of length exactly m. A witness of length m gives one of length m+1 (put a new
  largest letter first when σ does not start with its largest entry), so `UNSAT` at m excludes all lengths ≤ m.
- `python3 full.py SIGMA m` does the same with a different encoding, one run per value of j (faster).
- `strat.py SIGMA m` searches for blocked pairs with m letters (Theorem 5); output for m = 18 in
  `strat18.out`.
- `sat_results.txt`: the runs completed for Computation 4.

## Caveats

- Theorem 1 and Theorem 2 are proved by hand above; the programs only check examples (`family.py`
  as shipped: q, r ≤ 3; a separate reviewer's program checked the witnesses up to q + r = 7 and Theorem 1
  exhaustively up to length 10 for the covered patterns of length 5 and 6).
- Computation 4 is the weakest part: SAT results without proof certificates, one solver.
- The 5 undecided classes of length 6 are neither proved extendable nor refuted.
- Theorem 5 depends on SAT unsatisfiability results (no proof certificate kept).
- EHH and Elizalde's note were read (EHH: Sections 6 and 12 in full). No follow-up paper was found on
  arXiv (search "injective words", 28 Dec 2026); this is not a proof of novelty. Elizalde's note is
  four days old.
