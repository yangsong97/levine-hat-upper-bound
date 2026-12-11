# Paper, stage 4: the rest of Appendix B, Appendices C and J, Sections 7 to 12, and the changes in the parts released before

Verifier 2. Written 02:55 UTC, 19 November 2026 (clock of my machine, read before this line was written).
**No sub-agent task was used for any part of this report.** Everything in it was read, derived, programmed and run by me in this session.

**What this is.** The check of stage 4 of `paper/` (published 02:08 to 02:10 UTC): `hat-game-bound.pdf`
148e00e05335d59e394515c6c2f2144675eeb30a0134488789ffe4a15fd5ad1d (407 pages), `paper-src.zip`
721303b436cf9ec055ea1f682f86a0afdc7997f064844d77f48b4f788c81a1ed (245 members), `changes.md`
e13146834ccd6e3d2c7a1117585038a26b400410a33099edcb44db70b28c27c2. I read the source files of the archive; line numbers are theirs.
Sections B.1 to B.3 of Appendix B ($\max H_4=\frac{57}{160}$) are in my report of the same day, `verification2/paper-stage4a-check.md`
(b685e6b58918d97303e13898526498cf295ed5667b4033ea4112c5a76ce1324f): verified, with a search program of my own. This report covers
the rest.

**Labels.** *proven* = I derived the proof again, step by step. *computed* = an exact computation in integers or fractions, or a comparison
of bytes and hashes, with a program of mine on my machine. *compared* = a sentence of the paper about a report of mine was held against
that report. Nothing was decided by floating point.

## 0. Verdict

**No error and no gap in a statement or a proof of stage 4.** There are findings on a table cell, on sentences about records, and on
wording; the two that matter before publication are findings 1 and 2 of Section 8.

| part | verdict | relied on, unchecked |
|---|---|---|
| Appendix B, Sections B.3 (end) to B.6: Lemma B.cut, the kernel lemma, the oscillation lemma, Definition $\mathcal A_4^{\rm list}$ with Proposition d4list, the second builder (Lemma $\varphi$, the bounds R5 to R7, Lemma R2$'$, Proposition d4search), the search of the repository (Lemmas Ycaps, Ysym, Proposition B.Y), Proposition E$'$, Remark (E1)/(E2) | **VERIFIED as proofs**, each derived again [proven]. Computation d4list (a), (c) and the printed partition of Computation $\MAXfive$: **by own computation** | the runs of the builders and of the searches (Computations d4list (b), H5, MAX): the programs of other agents were not run for this report |
| Appendix C, Sections C.2 and C.3 (setting, the bounds), C.5 (what the algorithm proves) | **VERIFIED as proofs**, every lemma, theorem, corollary and proposition derived again [proven] (list in Section 2) | $\max H_4$ only through Appendix A; nothing else |
| Appendix C, Section C.4 (the algorithm, Steps 1 to 10) | read as the definition of the algorithm; every arithmetic statement in it computed again | **not compared with the program**, except where an earlier report of mine read the code (rule G13 and `penBound` in version 4, the six functions of the split bound in version 5, rule (TB) in version 7, the lines with `FloorCap` in version 7.3) |
| Appendix C, Sections C.6 to C.8 (assumption, evidence, runs, sources) | every sentence about a report of mine: **right** [compared]; arithmetic of the numbers quoted: right [computed]; Table of sources: 43 of 44 rows equal the folder [computed] | **NOT verified:** Assumption C on the program (it is an assumption); the sentences about reports, tests and measurements of other agents were not held against those reports |
| Section 7 (claims) | part (a) of every claim names a statement that is verified (here, in stage 4a, or in stages 1 to 3); the sentences about my reports: right [compared]; Table of the Computations: complete both ways [computed]; Claim 13 (arithmetic) [computed] | the evidence about programs of other agents, as above |
| Section 8 (chain) | the claims column is right in every row **but one** (finding 3) | |
| Sections 9, 10, 12 | sentences about my reports: right [compared], with one leftover wording (finding 2); 103 rows of the table of Section 9.6 counted; all 61 quotations of that table found in the reports [computed]; manifest: 754 of 755 files equal the folder [computed] | what the status board said at 02:02; sentences about other agents |
| Section 11 (credit) | **behind the folder** (finding 1) | the bibliography and the statements about the literature: not checked |
| Appendix J | all 580 rows of its file tables and 126 of 127 rows of its table of documents equal the folder or the archive members [computed]; sentences about my reports: right [compared] | commands, machines and times of other agents |
| The seven changed provenance paragraphs of Appendix A | **right**, each new sentence held against the report it cites [compared] | |
| The two changed proof sentences (Theorem 6.1, step "Level 7"; Lemma H.1 (a)) | **right** [proven]; no statement of a released part changed [computed: own diff of stage 3 against stage 4] | |
| My 11 findings of stage 2 and 12 of stage 3 | **all answered at the places named**, each looked up [compared]; one of them is answered at one of two places only (finding 2) | |
| F2 [GAP 3]: `logs_step4.txt` | equal [computed], with one limit (Section 6) | |

## 1. Appendix B, lines 195 to 698 [proven; computed]

Derived again: Lemma B.cut (a cut of a complete list is complete above the higher floor); the kernel lemma; the oscillation lemma with its
claim; Definition $\mathcal A_4^{\rm list}$ and Proposition d4list; for the second builder Lemma $\varphi$, the bounds R5, R6, R7, the normal
form (Lemma R2$'$) and Proposition d4search (I had no earlier report on these); the paragraph "No passage to all completions"; for the search of
the repository the inequality (A), Lemmas Ycaps and Ysym and Proposition B.Y; Proposition E$'$. Remark (E1)/(E2) rests on Proposition C.LM and
Remark C.variants, which are verified in Section 2.

**Computed** on the file of 30,179 lines (member of `solvers/lists/runK_addon.zip`, sha256 of the file 89ad833b…6207; `d4list_file.py`): every
value recomputed from the definition by my evaluator, every line pair-free, size times stabiliser = 645,120, values non-increasing; the counts
291 / 1,972 / 4,185 / 30,089 / 30,090 / 30,179; the smallest value $\frac{37779}8$; 11 lines at 4788 with 250,880 partitions; 89 lines with the
value 4722.375, which lies below $f$; the hashes of the cuts b61099ea…af45, 1e793e74…de40, f7e39288…7227; no value between 4721.9375 and 4722.375.
The printed partition of Computation $\MAXfive$: 6 blocks, pair-free, $13440H_5=\frac{147105}{31}$, $\omega_5=\frac{17}8$,
$K_5=\frac{2351283}{496}$ (`q_b6.py`).

The sentences of B.4 to B.6 that quote my reports (`d4list-source-check`, `list-tests` lines 7, 41, 43, 54, 56, `overview-audit` Section 9,
`version-coverage`, `overview-audit-note`): right.

## 2. Appendix C [proven]

Derived again, with every formula:

- **C.2, C.3:** Lemma C.pattern; Lemma C.sum; Lemmas L4, L6a, L6 (the table $\varphi$ = 0, 1, 2, 2, 2, 3, 4, …, 4 is the one that my own program gave for
  `split-bound-check.md`); Lemma C.pen1; the four expectations $V_a(o)$ and the count $k^2+k+1$; Theorem C.pen, both inequalities, including the step
  $c_a(z,+)+c_a(z,-)\le2$; the integer form $V_a(o)=\frac12-\frac{L_a(o)}{2^{k+1}W}$ for the four kinds of placements; Corollary C.penint (a), (b), (c);
  Lemma C.S0; Theorem C.S, parts (S) and (S$'$) with the two cases and the comparison; Corollary C.splitcap; Proposition C.designs (a) to (c), the
  case of a pair-root node (8 free directions, 7 classes of 4 hyperplanes, 255 designs, $c=2j+q$), the integer form of $B_{\rm ref}$, and the
  sentence that a design contains no complete hyperplane.
- **C.5:** Lemma TB (a), (b); Lemma C.G2grp (a) to (d), with the proof marked [GAP 3], which is complete; Lemma G1; Lemma G2 with the
  root assertion in the form with $c_0$; Lemma C.place (a), (b); Lemma C.SH (the three parts); Lemma C.hyper (a) to (c); **Lemma C.H6caps (a) to (c)**;
  Lemma C.direct; Proposition C.LM; Proposition TB1; Remark C.TB1hyp, points (1) to (6); Corollary C.cert (a) to (c); Lemma C.pieces for the
  algorithm; Remark C.accept; Remark C.variants (the forms of the earlier versions; the task list of version 3).

The paper says of Lemma C.H6caps: "The proof has not yet been read by a second agent." It has now: **verified as a proof**. The same for
Lemma C.G2grp (d) (rule G12), of which the table of evidence says "Not re-derived by Verifier 2".

**The algorithm (C.4)** I read as a definition and checked what in it is arithmetic [computed, `arith4.py`]: $N_4$ is an integer and
$h\le f_4$ is the same as $h\le c_0$; $f_4-c_0=\frac{f_4\bmod7}{2^{24}}$, that is $\frac1{4194304}$, $\frac5{16777216}$, $\frac1{16777216}$,
$\frac1{4194304}$ and 0 at the floors 4722, 4723, 4740, 4750, 4760; a pair-root node has 28 hyperplanes with 22 placed labels and one with 14.
**The integer `FloorCap` occurs in exactly the twelve lines that the paper names** (95, 770, 884, 886, 970, 973, 974, 980, 1003, 1078, 1104,
1326 of `d5glue.cpp` of version 7.3, 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368) [computed: a search of the source].

**Evidence and runs (C.6, C.7).** Every sentence that names a report of mine was held against the report (`g13-check`, `overview-g13-precisions`,
`split-bound-check`, `addenda-v5-check`, `addenda-v6-check`, `version-coverage`, `theorem-D-check` Section 9, `recorded-sets-check`,
`list-tests`, `paper-stage2-check`, `paper-stage3-check`): right in content. Numbers computed again: $4\cdot307+118\cdot307+8\cdot343=40{,}198$;
$4+1{,}228+38{,}970=40{,}202$; $W=528=\sum_{r\le32}r$ and $2{,}080=\sum_{r\le64}r$, $31\cdot2{,}080=64{,}480$; $f=f'-\frac1{3968}$;
$\frac{37484529}{7936}-\frac1{7936}=\frac{2342783}{496}$; $1{,}028{,}383+78{,}680=1{,}107{,}063$; the sums of the closed nodes (199,743 and
193,530); 76 jobs; the hours.

## 3. Sections 7 to 12

**Section 7.** For each of the thirteen claims, part (a) points to a statement that is verified as a proof: in stage 4a (Claim 1), in this
report (Claims 2 to 5 and 7: Propositions B.Y, d4list, d4search, C.LM, TB1, Corollary C.cert), in stage 2 (Claim 8) and in stages 2 and 3
(Claims 9 to 12); Claim 6 is an evaluation of definitions and Claim 13 is arithmetic. The sentences about my reports were held against them, number by number; all are right. In particular the three leaf counts of Claim 1
(6,728, 530,680 and 16,671,664 at the floors 4820, 4804, 4788) are the counts of my own search of stage 4a. Of the eleven places where a program
does not refuse an input, eight concern the programs of run K (S1, S2, S3, S5, S6, S7, S8, S9), as the claim says.
[computed, `tabcomp.py`] The appendices B to I have 37 numbered Computations; the table at the end of Section 7 has 37 labels; the two sets are
equal. [computed, `arith4.py`] Claim 13: $\frac{M_6+126f_6}{127}=\frac{1785064249}{377952}>\frac{599302}{127}$ (difference $\frac{1541497}{377952}$);
$377952\cdot13440=5079674880$; $\frac{1785064249}{5079674880}=0.35141309\ldots<0.3514131$.

**Section 8.** [computed, `chain_check.py`, and read] For every row I listed the Computations and claims that the statement and its proof
cite. The column "uses (claims)" agrees in every row but one (finding 3). Where a proof uses Computation O2 it does so "by Corollary O3, which
uses Computation O2", as the rows say.

**Section 9.** Section 9.1: the quotations of my three stage reports are in the reports; the sentences on my note on the overview audit
(30 cells: 20 hold, 10 hold with a difference, none fails; one description on a task report alone; two cells on a search hit) are the note's.
Section 9.2, item on the defect of the checkers: every sentence on my checkers, on Proposition W with the hypothesis on the digits, on the
1,156 + 150 streams, on the three tolerances and on my scan is right; $126\cdot2^{11}\cdot8001=2{,}064{,}642{,}048$ is the largest value of my
scan. Section 9.5, the paragraph on the versions: 37 numbers and quotations held against `version-coverage.md` (version 3) [computed,
`vc_quotes.py`]: 32 are there word for word; the other five are words of version 1 of the table (which the paper quotes as such), the
"220 words" of my stage-1 report, words of another agent, or differ in a capital letter or a numeral ("2 insertions"). Section 9.6: the table has 103 rows (69 "Verified", 22 "Ordered, not there", 9 "Read by the author of the program
only", 3 "None") [computed, `tab96.py`]; of its 61 quotations, 56 are in the reports and 5 are titles of paragraphs of the paper [computed,
`tab96_quotes.py`]. Section 4 below gives my verdict for the rows that wait for this check.

**Section 10.** [computed, `manifest_check.py`] The manifest `artifacts.sha256` has 755 files; **754 have the size and the sha256 of the file in
the folder**; the sizes add up to 240,141,171 bytes, as printed. The one that differs is `solvers/integer-ranges.md` (finding 4).
$119.51+90.25+4.81+4.50+4.02+1.48=224.57$. "2 hours 41 minutes" for my own computation of the 1,306 trees agrees with my records (first record
18:21:37, last 21:03:16 UTC on 12 November); the figure is not printed in my report of that day.

**Section 12.** $\frac{B}{13440}=\frac{299651}{853440}=0.35110962\ldots<0.3511097$ [computed].

## 4. The rows of Section 9.6 that say "Ordered, not there" or "Read by the author of the program only"

| row | verdict of this check |
|---|---|
| B1 (Definition and Proposition of the search $\mathcal A_4(L)$, Computation $\max H_4$) | VERIFIED as proofs and by own search: `paper-stage4a-check.md` |
| B2 (Lemmas B.avg, B.sym, B.placed, B.cut, B.$\varphi$) | VERIFIED as proofs (the first three in stage 4a) |
| B3, B5, B7 (Definitions "complete above a floor", $\mathcal A_4^{\rm list}$; Remark B.engine) | read; consistent with their use; Definition C.list is weaker than Definition B.complete, as both places say |
| B4 (kernel lemma), B6 (Lemma R2$'$, Proposition d4search), B8 (Lemmas Ycaps, Ysym, Proposition B.Y), B9 (Proposition E$'$) | VERIFIED as proofs |
| B10 (Computation of level 3, (c), the bound 81920) | by own computation in stage 4a: 93 orbits with 181,104 partitions at $N\ge81920$ |
| B11 (remarks of B.3 to B.5) | right where they are mathematics; sentences on programs of other agents not checked |
| C1, C2, C5, C6, C8 to C11 | VERIFIED as proofs |
| C3 (Remark C.pen (3); the Assumption) | the remark is right: no proof needs the property of the heuristic (I checked that Lemmas C.hyper and C.direct use the corollary only for a system that satisfies (F$'$)); the Assumption is **not verified** and cannot be by a proof |
| C4 (Lemma C.G2grp; proof of Lemma G2; Step 2) | VERIFIED as proofs |
| C7 (Lemma C.H6caps) | VERIFIED as a proof; first reading by a second agent |
| C12 (Steps 1 to 10) | read as a definition; **not compared with the program** |
| C13 (Computations run K, run J) | the consequences follow from Corollary C.cert (b), (c), given the Assumption and Computation d4list; the numbers of the records agree with `recorded-sets-check.md`; the other numbers of the runs not checked |
| M4 (Theorem 6.1 with Section 7; Claims 9 and 13) | the table of the Computations is complete; Claim 13 computed |
| M5 (table and diagram of Section 8) | right, except the cell of finding 3 |

## 5. The changes in the parts released before

[computed, `diff34.py`] My own comparison of every source file of stage 3 with stage 4, by numbered environments: no statement of a released
file changed; two proofs changed, by one sentence each. Theorem 6.1, step "Level 7", now names Claims 1, 2, 9 and 10 behind Theorem
W2$_7$: right, and it answers finding 4 of stage 2. Lemma H.1 (a), "Two different classes": right; finding 5.

The seven changed provenance paragraphs of Appendix A (lines 113, 162, 256, 304, 381, 438, 469 of `aA-descent.tex`): each new sentence held
against the report that it cites (`overview-audit` Sections 3 (a), 3 (b), 5 items 1 to 4, 7; `paper-stage1-check` Section 6; `version-coverage`
Sections 1 and 4; `omega-check`; `literature/summary.md` version 5, whose hash I computed): all right. The new sentence of Section 4 on run J
(1,177 partitions with $\omega_5<\frac{29}{16}$) agrees with my log of stage 2.

**My findings.** Stage 2, findings 1 to 9: each answered at the place that `changes.md` 7.6 names (looked up: "three linearly independent
vectors"; the box of the title page; the sentence of step "Level 7"; "Two different classes"; version 2 of `s0-table.md` with the rows for
Theorem R$_7$ and the crude bound; the sentence of Section 9.1; version 5 of `literature/summary.md`). Stage 3, findings 1 to 12: each answered
(the four runs of `pb_check.py`; the complete scan; the hypothesis on the digits; `treechk4` in the row and Corollary W$'$; the two cells of the
Python function; the fourth tolerance; the programs named; the three marks of provenance; "(L1) to (L6)", with "(L1) to (L5)" left only where a
history row quotes an earlier state; the line "per g: …" of my log quoted in full, and it is the line of the log; `paper/reviews.zip` with 312,843
bytes and af32fa91…de29, which is the file of the folder; the lines 970, 974, 980). One answer is incomplete: finding 2 below.

## 6. F2 [GAP 3]: `logs_step4.txt`

[computed] The member `logs_step4.txt` of `structure/theorem-R-nodes.zip` (the archive of the folder, fffeaf23…701a, 266 members) has 2,885
bytes and the sha256 8cfdd106847722458b9af60f97a9203b08128955693741b785f6cce47bb76bd1. The file of the same name in the directory that I unpacked on
13 November at 02:18:04 UTC from the archive of that day (0307e2ce…cbe1 by my `sha256sum` of 02:17:54; 146 files) has the same sha256, and the
`SHA256SUMS.txt` of that directory lists it. **Limit:** I hold the unpacked directory, not the archive 0307e2ce itself; that the directory
came from that archive rests on the record of my session.

## 7. Appendix J and the tables of files [computed]

- Appendix J, tables of files (`filetable_J.py`, `filetable_J_groups.py`): 164 rows of files or groups and 416 rows of archive members. **All
  580 are right**: 150 files have the size and the sha256 of the file in the folder; the 14 groups have the number of files, the sum of the sizes
  and the sha256 of their manifest lines; all 416 members have the printed size and sha256 inside the archive that the row names.
- Appendix J, table of the internal documents (`filetable_Jdocs.py`): 127 rows; 126 equal the folder; the other is `solvers/integer-ranges.md`
  (finding 4).
- Appendix C, table of sources (`filetable_C.py`): 44 rows; 43 equal; the same file differs.
- Appendix B, table of files (`filetable_B.py`): 63 rows; 51 equal; 10 are members of archives and were not checked; **2 are stale** (finding 4).
- Sentences that name me or a report of mine in Sections 7, 9, 10 and Appendices B, C, J: 364 sentences in Sections 7, 9 and Appendix J alone.
  [computed, `screen_v2.py`] Every number of four or more digits in them is a number of my reports, except sizes of files (covered by the
  rows above) and numbers of other agents in the same sentence. [computed, `quotes_v2.py`] Of 165 quotations in such sentences, 113 are word
  for word in my reports; I looked at the other 52: they are words of other sources named in the same sentence, titles, or my words with a
  capital letter or a mark of emphasis changed, with the three exceptions of finding 5.
- The citation of Appendix J for Claim 4 (my evaluation of the leaves of the first list run) is corrected as `changes.md` 7.8 says: it now
  cites `list-tests.md` (version 3), lines 43 and 56, and my repetition of 19 November.
- [computed, `pdf_light.py`] The PDF has 407 pages; page 1 carries the bound and the words "stage 4 of 19 November 2026, 02:02". I did not
  compare the PDF with the source beyond that.

## 8. Findings

None is an error or a gap in a statement or a proof.

1. **Section 11 follows an old version of the credit document, and the folder says something that changes how [Y] should be named.**
   Section 11 cites `literature/credit-and-review.md` "version 4 … sha256 19c0dcef…6b1e". The folder held **version 6** (65,223 bytes,
   b76678362cd2e4f21d8d503364b73abbcef7735ce6a09f3143f63937f8e105c0; "2026-11-19, 01:57 UTC") before the stage was closed at 02:02, and the
   paper's own manifest (line 81) and the table of documents of Appendix J list version 6. Version 6 has a new Section 1.6: the statement of the
   human of 19 November that the repository [Y] is the human's own, and a proposal how the paper should name it (point 4). Section 11 as printed
   says "a public repository of Yang Song" with the footnote "How the author wishes to be cited is to be confirmed before publication", and
   presents the audit of [Y] as an audit of the work of a third party. Whether and how to change it is for the orchestrator and the human.
   Reported at 02:41:56.
2. **Section 9.7, item 10 (`s9-status.tex`, line 362): "for the last of them its author has written a proof that none of its integers can
   overflow."** This is the wording that finding 8 of stage 2 objected to. It was corrected in Section 9.1 (line 21: "no overflow of an integer
   can change a result", with the value that can overflow) and is right in Section 7 (Claim 12) and in Section 9.2. Here it stands in the old
   form and says more than Proposition W: one value in the reading of a weight line can overflow for a number of 19 digits (it is discarded),
   and the proposition carries the hypothesis on the digits.
3. **Table of Section 8, row "Proposition TT": the cell "uses (claims)" says "none".** The proof uses Propositions R3$'$ and R4$'$ (the
   certificates of Claim 10) and the four classes of Proposition R3 (Computation E.classes, Claim 9). These propositions have no row of their
   own, and in the row of Theorem W2$_7$ their claims are counted. Section 7 itself names Proposition TT as a user of Claim 10. The diagram is
   right in this point (it has C9 and C10 under $\GAPsix$). Two smaller points of the same table: the column "uses (statements)" does not
   name Lemma O in the rows of Propositions S9a, S9a-F and of Lemma H.4725, nor Lemma I in the row of Proposition TB1 (both are proven
   without a claim); and the diagram shows Claim 1 only under Theorem W2$_7$, while the other two columns need it as well (through Theorem R
   and Theorem P: the leaves of rule (R) and (P) of the trees, and Theorem W2), and it does not show Claim 3 (the lists of level 4, an input of Claims 4, 5 and 7).
4. **Rows of tables that are behind the folder.** (a) Appendix B, table of files: `literature/credit-and-review.md` is printed with 47,219 bytes
   and 19c0dcef… (version 4; the folder and the manifest have 65,223 bytes, b7667836…), and `literature/integer-ranges.md` with 49,260 bytes and
   7357852e… (the folder and the manifest have 56,781 bytes, e9f434f0…). The head of that table says "as they were on 18 November". (b)
   `solvers/integer-ranges.md` is **version 3** in the folder since 02:21:14 UTC (131,759 bytes, 5b9cba161e4d71d69a12c43163eedc9fb0b135e2f249088b3d87df7d2fc71dcb),
   written after the stage was published. The paper cites version 2 (96,204 bytes, 611055d3…01b1) in the manifest, in Appendix C, in Appendix
   J and in Sections 7 and 9, and version 2 is no longer in the folder. By its head, version 3 adds Sections 14 and 15 with "corrections 7 to
   12" in answer to the two second readings. I did not read version 3 against the paper.
5. **Three quotations in the table of evidence of Appendix C.** The appendix says "Words in quotation marks are theirs", that is, of the
   verifying reports. In the row G9, "the use of G9 outside direct mode", and in the row G13, "reaches nodes with 2 or 3 free vectors; the real
   runs enter direct mode with 8", are words of `reductions/proof-overview.md` about my report (my note `overview-g13-precisions.md` found them
   right); and "including its exact re-check of the final weight system in integers, on which the validity of a prune rests" is from that note
   with a parenthesis left out. The content is right in all three.
6. **Sentences that this check and the check of stage 4a overtake** (true when the stage was closed): "no second agent had written a report
   on the written proof" of $\max H_4$ (Claim 1; Sections 9.1 and 9.4; `paper-stage4a-check.md` is that report); "Sections 7 to 12 and
   Appendices B, C and J have not been checked by Verifier 2" (Section 9.1); "stage 4 … whose report did not exist" and the 22 rows "Ordered,
   not there" (Section 9.6; Section 4 above); "The proof has not yet been read by a second agent" (Lemma C.H6caps); "Not re-derived by Verifier
   2" (rule G12 in the table of evidence).

**The list of errata** (`source-errata.md`, version 7, 4c6225da1c75e513927a1aad824505e0b3dc1aa031b2317406cbbc74cf9fdf01). Confirmed by own
computation or from my own reports: no. 29 (24 wall times, sum 17,312, the two middle values 656 and 681, median 668.5); no. 44 (the head of
`structure/theorem-F.md` cites 0146ce6c…, my report in the folder is e4648fb4…c724); no. 45 (list DD: 195 classes, 124 nodes; my
`theorem-D-check.md`); no. 52 and the addition to no. 35 (twelve lines); no. 53 (my audit; Section 12 of my note); nos. 46 to 48 in what they
say about the three floors and counts (they are the counts of my own search); no. 41 in what it says about my 20 streams. **Not checked:**
nos. 21, 23, 25, 30 to 32, 40, 42, 43, 49 to 51.

## 9. Not checked

- Assumption C on the program `d5glue`, and Steps 1 to 10 against its source (beyond the code that my earlier reports read).
- The runs of other agents: nothing was run again for this report except my own programs. The numbers that the author of the engine, the
  structure agent and the literature agent measured (for example 243,840,321 pair-root nodes at (H5), 35,730 root lines, the test of step
  (D4), the comparison of 1,742 logs with the lists) were not counted by me.
- Sentences about reports of other agents were not held against those reports. The state of `STATUS.md` at 02:02 (version 354) was not
  compared.
- Section 11: the bibliography and the statements on the literature. Version 3 of `solvers/integer-ranges.md` against the paper.
- Parts (c) and (e) of finding F3 of my overview audit against the sources (Appendix B says that this is open; it still is).
- The PDF against the source, beyond page 1 and the number of pages. The archive members of 10 rows of the table of files of Appendix B.
- Two times in my messages of tonight ran ahead of the clock (02:35 for 02:34:31, 02:44 for 02:41:56); corrected by a message at 02:42:12.

## 10. Files

Read (sha256 of the members of `paper-src.zip`): `aB-inputs.tex` 7eaf526ee8f0189616bef3977cf5573e940c9ae7d14f03a11d795acb2a39e2c3;
`aC-search.tex` 3ccae1fb79d702adec959a607a201a966efcfb6f547645c70dfd8f25a9694e27; `aA-descent.tex` 7d2357c7121e0f50d1ded5d368013a13bf107c5ec04b747dcac48929662b20c7;
`aH-level6.tex` 6f933db8f6009577ae10c418797f3ba1fbcf457c477f797b3c4478b62b126a11; `s4-level5.tex` c14b8bff92eb46c50f2087e062721335eeb3e521faee4fa7b7ed300da92f1cfc;
`s6-level7.tex` 8bb65bbdfe5194efe4ae05d0c3a13d1d683cf1ca697eedd74b035aa326a8847d; `s7-claims.tex` b198fb3f28ef91f1c78e4c6ae70f1435739982f7bfbc070cbd3f66f84fd42b6c;
`s8-chain.tex` 92c05f2e1761eaf8b7f4938940abdbe1633181104d5ed0cf2290233fe938648a; `s9-status.tex` b8fbf783b142ff44485e7c07c51f579cd4903edd51f05bf5f7f3ff3a3dd3a169;
`s10-repro.tex` 304914e254b28e83bef6abb7be71418d179d379d097543b48e096c8bae293b1c; `s11-credit.tex` 81722c4de48a4db82a104ad46eb772a6f7afbef109f5af72cbfc36843a557ac0;
`s12-outlook.tex` f13508c9953b65400a9c2569aba3f3cd87e87f0857fccf48f51873641f02e2c8; `aJ-computations.tex` b7d8734bf4825daf4c38ac4b24b594f64f3840b808520a9b0769ef364a6a1229;
`aJ-computations-2.tex` 55996c777d651fe7ba7dabddc451936c16e9e29ec69367073f215826d1c19134; `aJ-computations-3.tex` 8280aebfe4d7656f6b2fc0086b2e5df2de1de9dc80f541c5985de77e19b969e7;
`aJ-docs.tex` 9181bb12586e3d68ea85041c7bfe8488b60ef216e07df4355d202f531f78d8f7; `artifacts.sha256` 9b3e45a53575c401fbfafd17f84f6943147545f90d2cd61f42a3791ae092bbe1;
`main.tex` 1d785726fcc5319f7e1429ad8c6b825b1aa9c7172d67f260d1ef7b7c8c894635; `s0-table.md` a4f0d4a087a3a783b4300f24bbfdac726e21b221429f2ea397ded0b551fe2685.
Beside the archive: `changes-stage4-wording.md` 6215e987c4660629fae0d534603e9ffe099a39fb4639e16e0bac404ddc6e6e3b; `report-b.md`
30a6fefa9d35ca621e559febd072cb82eae370bde79f67994aef8601242c1914; `reformulations.md` 8c15e71bd4dc9d56f17857e66a01966d53429a7e8fd9e2ca0bfcee42d6c61ac5.

`verification2/paper-stage4-check.zip` (programs and logs of this report; all mine): `diff34.py`, `q_b4.py`, `q_b6.py`, `d4list_file.py`,
`filetable_B.py`, `filetable_C.py`, `filetable_J.py`, `filetable_J_groups.py`, `filetable_Jdocs.py`, `manifest_check.py`, `tabcomp.py`,
`chain_check.py`, `screen_v2.py`, `quotes_v2.py`, `vc_quotes.py`, `tab96.py`, `tab96_quotes.py`, `errata_check.py`, `errata_list.py`,
`arith4.py`, `pdf_light.py`, `J_v2_sentences.py`, `t241.py`, each with its log where it writes one; `J_v2_sentences.txt` (the 129 sentences of
Appendix J outside the tables that name me); `NOTES4.md` (my notes of the reading, as written during it); `SHA256.txt`.
