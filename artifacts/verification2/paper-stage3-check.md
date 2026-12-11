# Verifier 2: check of the paper, stage 3

Appendices F1, F2 and G; the section of Appendix G on the checker programs against my own reports; the Python function behind the two certificates of the classes (iii), (iv); version 6 of the errata list; version 2 of `paper/s0-table.md`; the lists of reformulations of F1, F2, G.

Verifier 2, 19 November 2026, 00:23 UTC. Version 1.

**Read** (sha256 recomputed on my copy; compared again with the shared folder at 00:15 UTC on 19 November: all equal):

- `paper/hat-game-bound.pdf` 21bda38900f7c5275d982f93d2d8798eb0f9973a1508e443a30095179b0e8ed6 (293 pages; state paragraph "stage 3", 22:34 UTC). Page numbers and statement numbers below are those of **this** file.
- `paper/paper-src.zip` 4e91917b6d8fe489b200e4ee1300e377d25d4c94f05add88200b1b01bfc50def. Read completely, every line: `aG-trees.tex` (3aa202d310ae507041be473fc101d3717594c1cf8fd9bf6eae52d0b575e7ada7, 613 lines), `aF1-pairs-QD.tex` (73a3e302fdb138d5d0fa2936ccd22a3f5cc111ae7f3612ff843ff87fc133ca2e, 663), `aF2-pairs-EF.tex` (ced5bd0e0096b978651434931ce9ae0356dec65f47773a49effa2fc3180ec65e, 674). Read for the changes against stage 2: `main.tex` (c63e24b7a7adf7f31ddcb38ab0fa7c30131f9f469b7d7920998908c5e4724f6a), `s9-status.tex` (a59f08b37769813e24b8a577ddbc096f4b5dd17321884ffab5b3b31bf173a731; not released; read for the item on the checkers and for the table of places without a report).
- `paper/changes.md` 1d0f938a262aa4e95af89d8191df9d90e4c301df0e70e07dca5dd85aa96f0e17; `paper/reformulations.md` 250493f8f3ff9af295c91bf49fb6467be38b0cd3e651f0e2e1cab4a1c21cb281 (the lists of F1, F2, G); `paper/source-errata.md` a9b4e2b19cd468dfce152bf69b2b906a69f4390050a18368d1bc7fa9c994eb42 (version 6); `paper/s0-table.md` f3e75daaed7799706d4f69c31acbd5ab4219597480fa98e08e41e8bf90c44ef7 (version 2); `paper/outline.md` 7f3a3cac658c3191762d7b029bcc41b49c60f83f6f308ca9bb3eb7939b572df3 (looked up, not judged).
- My own reports that the three appendices quote, in the versions of the folder, and the data files named in Sections 2 and 4.
- Looked at after the reading, because it corrects a sentence of Appendix G: `paper/checks/checker-W-defect-py.zip` cbc5b3be9de940cb98c73818e0b14318a12e94d1872cb1638b8e9b94dc47e8b8 (version 2 of 23:35 UTC, later than the PDF). The other files of `paper/checks/` were not read.

**How the PDF was compared with the source.** I read the three appendices in the `.tex` files. Against the PDF I compared [computed]: the list of numbered statements with their pages; every integer of four or more digits of the three source files (64, 56 and 81 different integers: none is missing in the text of the pages 150 to 223); every block string printed in typewriter type (38 in F1, 6 in F2: all found). I did not compare the PDF with the source word by word.

**Labels.** **verified as a proof**: I read every step of the proof printed in the paper and found it correct. **computed**: exact integers or rationals, by a program of mine written from the printed definition, run on 18 or 19 November for this check unless an earlier log is named. **compared**: two texts or files compared by me. **re-run**: a program of another agent run by me as an object under test. **not checked**: said so. Nothing below rests on floating point; where a log prints a decimal number, it is printed next to the fraction for the reader and enters no comparison.

## 0. Verdict

| part | verdict | relied on, not checked here |
|---|---|---|
| Appendix G (pages 196 to 223): G.1 to G.26, with Theorem 5 (G.3), Theorem P (G.14) and the rules (D), (F), (R), (P), (S) | **VERIFIED as proofs**, every statement; every number computed again | $\max H_4=\frac{57}{160}$ (behind the rules (R) and (P); not checked by me in any report); Theorem R of Appendix E (verified in stage 2) |
| Definitions G.19, G.20 and Proposition G.21 (certificate tree; accepted at $\theta$; what an accepted tree proves), Remarks G.22, G.23, G.25, G.26, Proposition G.24 | **first reading; VERIFIED as proofs.** No error and no gap | as the row above. Assumption G.27 is an assumption about programs and machines; the paper says that it is not proven, and I do not verify it |
| the section on the checker programs (items (L1) to (L6), Table "programs that read certificate numbers", table of sources) | every sentence that names me as its source is **accurate** (compared with my reports); the arithmetic computed again; all 33 rows of the table of sources have the bytes and sha256 of the folder. **One sentence of (L1) is wrong** (a sentence about a program of the reductions agent; found by its author after the PDF; finding 1). **Several cells are out of date** against my report `checker-W-range-scan.md`, which is later than the PDF (findings 2 to 7) | the statements about programs of other agents that I have not read (`tree_check_p`, `tree_check_fast`, `pb_check.py`, the designs agent's earlier checkers) |
| Appendix F1 (pages 150 to 172), F1.1 to F1.31 | **VERIFIED as proofs**, including the new arguments of Lemma F1.24. Tables F1 and D, the eight systems, the symmetries, the children: **by my own computation**. Computation F1.25 (ii) in its stated form: **not computed** (only its consequence), as the paper says | Lemma 0 rests on Computation F1.5 (computed again); the per-$g$ counts and the class counts are from my logs of 12 November, not run again |
| Appendix F2 (pages 172 to 196), F2.1 to F2.30 | **VERIFIED as proofs**, including the new Lemma F2.6 and the new Definition F2.15 with Lemma F2.16. Block tables, values, twin lists, the 43 placements, the node files, Tables ED and FD, the roots: **by my own computation** | Lemma I(b) of Appendix H (verified in stage 2); the list counts 16/384/208/3,880, the twelve F lists and the class sizes are from my logs of 12 November, not run again; the 32 orbits of Remark F2.11 not recomputed |
| the Python function of the table of programs ("a Python function of V2") | **read**: integers and fractions of unlimited size only, no fixed-width type. The same two certificates **read by `treechk6`** on 19 November: accepted, same numbers; controls refused (Section 4) | — |
| errata list, version 6 | No. 34, 35, 38, 39: accurate. No. 40: the two properties of the programs **confirmed by reading**; its column of consequences not checked. No. 41: two figures compared, the rest not checked. One list of lines in no. 35 is incomplete (finding 12) | — |
| `paper/s0-table.md`, version 2 | my two findings of stage 2 are **taken up correctly** | — |
| reformulation lists F1, F2, G | every entry describes its place correctly; **no mark makes the paper state something that it does not prove** | — |

**No error and no gap in a statement or a proof of Appendices F1, F2 and G.** Findings: twelve, all on sentences about programs, on cells that later reports have overtaken, and on provenance (Section 7).

## 1. Appendix G (item 1)

### 1.1 The statements and proofs

Verified as proofs: Lemma G.1 (completions); Theorem 5 (G.3), all five cases, with Definition G.2 and Remark G.4; the six checks of rule (D) (G.5), where the last comparison is the integer comparison that the theorem needs; Lemma G.7 (rule (F) is complete; the proof does not use (N1), as the paper says); Proposition G.9 (rule (R) inside a tree) and the checks of G.10; Lemma G.12 (the structure of a top), parts (a), (b), (c), and its table of the numbers $k$; Theorem P (G.14), steps (a) to (h): the sign convention is that of Section 2, and the bound $|L|\le8$ is used in step (d) only; the derivation of Computation G.15 from the theorem; Proposition G.16 (P-leaf), (i) to (iii); Definition G.17 (rule (P)) with the two items after it (each of the three names stands on at least 24 placed class labels; the verdicts B and E); Lemma G.18 (rule (S)).

Computed (`g_own.py`, exact): the 48 valid home strings; 8 tops per plane; for 300 random planes and all 48 home strings, 1,382,400 class labels: the numbers $k$ of the table of Lemma G.12 without a deviation ($k^{\rm out}=1$, $\{k^{(j)}\}=\{2,4\}$); $4440+800\cdot\frac{57}{160}=4725$; the values $\frac{14175-20K}3$ for $K=0,1,2,4$ (4725, $\frac{14155}3$, $\frac{14135}3$, $\frac{14095}3$); the two forms of $B_{\rm R}$ equal; the five thresholds $\theta_T,\theta_Q,\theta_D,\theta_E,\theta_F$ lie in $[\frac{14155}3,4725)$.

### 1.2 First reading: Definitions G.19, G.20, Proposition G.21 and what follows

These are the definitions of a certificate tree and of "accepted at $\theta$" and the proposition "what an accepted tree proves". No report of mine had read a written definition of this kind; my earlier verdict (`theorem-P-C1-check.md`, the row "tree statement of Section 4") was on the statement of the source.

- **Definition G.19** fixes for each vertex one rule with its data, the number of children of a vertex of rule (F) ($k^2+k+1$, the nodes of Definition G.6) and the one child $g(\nu)$ of a vertex of rule (S). **Definition G.20** makes acceptance a property of the leaves alone. Both are complete for the proof that uses them: the proof of G.21 uses of a vertex exactly what the definition gives. [verified]
- **Proposition G.21**, proof by induction from the leaves: at a leaf of rule (D), (R) or a bounded leaf of rule (P) there is no pair-free completion above $\theta$ (Theorem 5 with (N1), which check 1 of rule (D) tests; Proposition G.9; Proposition G.16 (i)); at an exempt leaf the two items after Definition G.17 give the home blocks; a vertex of rule (F) passes a pair-free completion to exactly one child (Lemma G.7); a vertex of rule (S) passes $g_0(P)$, and the map of the statement is the product $g_1g_0$ in this order. (b) follows from (c), and (a) from (c) with Proposition G.16 (iii) and the invariance of the set of 2-blind partitions with a top (Lemma G.18). **Verified as a proof.** The statement is about pair-free completions only, and the proposition says so in its text.
- **Remark G.22**: right; (2) names the two hypotheses of the passage to all completions. (3) says that the paper makes this passage only in Appendix E, at four places; this agrees with what I read in Appendices E, H and I in stage 2 and in F1, F2, G now (I found no other place; Sections 7 and 8 are not read yet).
- **Remark G.23** (the rules at a node with a half placed direction): each row is right. The sentence "if the root satisfies (N1), the node of every vertex satisfies (N1)" is proven by its two reasons. The remark gives a reader's count (32 of 350 test nodes) as computed and not used. I did not reproduce that count. An illustration of my own of the same fact [computed, `f1_zero.py`]: at level 2, with the label (3,1) unplaced and the five other labels placed, 11 of the 52 nodes have the number of Definition G.2 (with $W=1$ and no weights, computed from the placed labels) below the largest value of a completion; for the node with the blocks $\{(1,0),(2,0)\}$, $\{(1,1),(2,1),(3,0)\}$ the two numbers are 4480 and 4760. So rule (D) is indeed false without (N1).
- **Proposition G.24** (monotone in the threshold; not used): verified as a proof, for trees with leaves of rule (P) as well. An exempt leaf at $\theta$ is bounded at $\theta'\ge4725$ and exempt at $\theta\le\theta'<4725$.
- **Remarks G.25, G.26**: right. G.26 says correctly that "every child has each direction placed or unplaced as a whole" is a computed fact about the lists and not a consequence of rule (L); I computed it again (Section 2).

### 1.3 The section on the checker programs against my reports

Compared sentence by sentence with `checker-W-range.md` (7fd28362e9de2234da7f227a1eb587b847e265c9edc34950aa312cbd4f274033) and the reports that it names. **Accurate**: the three limits of `treechk2` to `treechk6`; the statement of Proposition W in the words of that report; the bound $378\cdot2^{16}\cdot2\cdot10^9$; the 63 runs; the three tolerances; "not established by a hash"; 1,156 + 150 roots; the five numbers that both checkers report; the test of `treechk` with $W=18{,}300{,}341{,}342{,}965{,}826$; 528 and at most 10 blocks; the controls named for `treechk2` to `treechk6`; the own run, the second producer and the ten controls of `ladder-trees-check.md`; the lines 75, 171 and 321 of `treechk6.cpp`.

Arithmetic computed again (`g_own.py`): the example of (L1) ($N=5\cdot2^{61}$ is taken as $-3\cdot2^{61}$; bound 3040; exact value $\frac{11680}3$); $378\cdot2^{16}\cdot2\cdot10^9=49{,}545{,}216{,}000{,}000{,}000<4.96\cdot10^{16}$; $126\cdot2^{16}\cdot2\cdot10^9<1.66\cdot10^{16}$; $69{,}810{,}262{,}081=\lfloor(2^{63}-1)/(126\cdot2^{20})\rfloor$; $1{,}116{,}964{,}193{,}296=\lfloor(2^{63}-1)/(126\cdot2^{16})\rfloor$ (Section 9); $126\cdot2^{13}\cdot2\cdot10^9<2^{51}$; $126\cdot2^{12}\cdot8256=4{,}260{,}888{,}576$; $1008\cdot18{,}300{,}341{,}342{,}965{,}826=2^{64}+992$; the two products of the last comparison are below $2^{127}$; $217{,}660+683+11{,}439{,}961=11{,}658{,}304$.

Table of sources (33 rows): bytes and sha256 of every row equal the file of the shared folder [computed, `tabG_sources.py`].

**One wrong sentence, and what is out of date.** The PDF was closed at 22:34 UTC; my report `checker-W-range-scan.md` (7e49fd086cb30527f06b6667480b14059fecbb24823d6b1be01a43876ea93a4d) and the author's own correction are later. The cells are listed in Section 7, findings 1 to 7. None of them changes a statement or a proof of the appendix.

## 2. Appendices F1 and F2 (item 2)

### 2.1 Appendix F1

Verified as proofs: Lemmas F1.1 and F1.2 (a) to (d); the definition of the $\bar Q$ test and its invariance; Lemma 0, given Computation F1.5; the necessary conditions for pairs and triples; Theorems PP (F1.13) and UV (F1.14), Steps A to D, and the corollary; kind D (F1.17) with its invariance and its reference form; the necessary conditions of kind D; **Lemma F1.24** with the arguments that are new in the paper (the place marked GAP 2 is closed by a proof: the symmetries of the pattern by the invariance lemma and Lemma 0, and the conditions (1), (2), (H) for the image of a case); Theorem D (F1.26), Steps 1 to 5, with the exchange by $\sigma^*$ in Step 4; rule (L) (F1.29), with the case of two free labels; the remarks.

Computed for this check (`f1_zero.py`, `f1_tables.py`, `files_check.py`):
- Computation F1.5: of the 1,666,560 systems that the program runs through, exactly 8 have the pattern $\pi_0$; they are the eight printed, with the same mixture labels and the same pairs of allowed sets. Of the 2,688 maps, 8 are symmetries of the pattern, which gives the 22 class maps; 6 of the 48 maps of the reference plane fix the top $t_0$.
- Table F1, rows P0 to P13 and U0 to U4: each row is a consistent pair or triple by the printed conditions; the node built from the row is the printed string; directions and blocks as printed; no half placed direction and no block with both labels of a direction. The printed strings are my roots PAIR00 to PAIR13 and UV00 to UV04 and the lines of the structure agent's two node files, in the same order.
- Table D: the three node files (33 + 21 + 124 lines) are my list of the 178 class nodes in the same order; the counts (placed labels, blocks) of every row are right; 65 nodes have one half placed direction (33 + 21 + 11) and 113 have two; no block has both labels of a direction.
- Computation F1.30: 82, 69 and 862 children, with the distributions (2: 17, 3: 16), (3: 15, 4: 6), (2: 6, 3: 5, 5: 59, 10: 54) and the formulas $k-1$ and $(k-2)(k-1)+k$ without a deviation; among the 1,013 children none has a half placed direction or a block with both labels; the designs agent's files of children equal my children as sets.
- The three counts of partial injections (209, 73, 34): right.

From my logs of 12 November, not run again: the 1,528 pairs and 128 triples with their counts by type and by $g$; the three lists of kind D with 60,672, 4,608 and 2,345,472 cases, the counts for each $g$, the numbers of cases left out by (H) (16,896, 1,536, 1,377,792), the numbers of different nodes and of classes.

The file list of F1 (49 entries): bytes, lines and sha256 right for all [computed]. 47 files are in the shared folder at the named place; the two reader programs are in `paper/reviews.zip` (af32fa916a12d2feecd971b157408f106770764f52c8e4d45618e0468ec1de29) with the stated hashes.

Quotations of my reports in the provenance paragraphs of F1: all found, all accurate (among them 164 + 148 + 246 + 2,488 = 3,046 and 935 = 900 + 35).

### 2.2 Appendix F2

Verified as proofs: Lemma F2.1 (a) to (d) (the 64 maps); twins; kind E (F2.3); Lemma E0 (a), (b); **Lemma F2.6** (a), (b), (c), new in the paper; the second form (F2.7) and the remark on both forms; the invariance (F2.9); E0 (c); **Definition F2.15 and Lemma F2.16** (patterns on a hyperplane and their images), new statements, right given the lemmas that they cite; Theorem E (F2.17), Steps 1 to 6; Theorem F (F2.23), Steps 1 to 7, with the definition of the exchange map by three properties, the Claim and the paragraph on the 96 nodes; the three corollaries (F2.18, F2.24, F2.30).

Computed for this check (`f2_own.py`, `f2_nodes.py`, `files_check2.py`):
- The block tables of $Q_4^*$, $F_1$, $F_2$ are the printed block strings; the block sizes are as printed; all three are pair-free. $13440\,H_4(Q_4^*)=4774$. Of the 645,120 elements of $G_4$, 4 map $Q_4^*$ to itself, none of them with $s=1$. $F_1$ and $F_2$: $13440\,H_5=\frac{586425}{124}$, $\omega_5=\frac{331}{128}$, $K_5=\frac{37484529}{7936}$.
- The numbers of unbroken twins for all hyperplanes of $F_1$ and $F_2$ as printed; 25 exactly for $d\in\{3,9,10\}$.
- The table of the 43 placements (13, 2, 2, 8, 10, 8, with the six values) as printed.
- Node files: 80, 100, 96 and 18 lines; every one of the 80 nodes places the 60 labels of $N_E$; 12 nodes of the mode EE also place the two constant labels. The printed strings of the classes ET, $F_1$T, $F_2$T are the lines of the files. The tables (placed labels, blocks) of Computations F2.21 and F2.27 are right in every row. Tables ED and FD: each node is the T node with the free label unplaced; home block, block of the partner and the one half placed direction as printed.
- Corollary F2.30: the 104 and 168 roots built from the tables are my roots of the two families in my list of the 1,306 roots; none has a half placed direction or a block with both labels.

From my logs of 12 November, not run again: the lists (16, 384, 208, 3,880 cases; the twelve lists of Theorem F) with the counts for each $g$; the classes (1, 6, 13, 60 and 1, 6, 12, 1, 21, 18) with their sizes; the exchange maps; the stabiliser of order 48.

The file table of F2 (57 rows): bytes and sha256 right for all [computed]. Quotations of my reports: all found, all accurate.

### 2.3 Gaps of provenance that these appendices name and that a note of mine answers

`verification2/version-coverage.md` (6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c): F1, the versions of `structure/universal-nodes-D.md` (my report read versions 1 and 2; the definition of kind D, Theorem D and its proof stand in sections that are identical in version 3; the changed places are in the author's checks and in the open questions); F1, rule (L) (my report proves rule (L) itself; the first version of the designs agent's note is not held); F2, the archives whose hashes differ from those of my reports (the data members are identical). A corrected version 2 of that note is due, at the orchestrator's order; its two corrections concern one row on Corollary S7 and one row on three source files of the literature agent, not these rows.

## 3. The scan of the 1,306 streams (item 3)

Published separately on 18 November: `verification2/checker-W-range-scan.md` (hash above). It is not repeated here; findings 2 to 6 say where Appendix G should take it up.

## 4. The Python function (item 4)

The row "a Python function of V2" of the table of programs asks two things: whether the function has integers of unlimited size, examined by someone, and whether a checker without the defect has read the same certificates.

1. **The function** is `check_entry` of `db_check.py` (sha256 dc00ab0678efafa41a344b62d06e01b90d8e14b3539d82ea84eee0d7df6aecaf, 106 lines), called by `r3_nodes.py` (b9ac5ee2694c7873280902fb94625baedc276376caf5a49789d4e8cfff56304d, lines 137 and 200 to 202); both are members of `verification2/structure-theorem-check-code.zip` (d1fe0a88cf2eea11df7e2f9182f342e8f0fbafbf192d48b88293dc59e24b1e1a). **Read again, every line**: the file imports `sys` and `fractions.Fraction` and nothing else; it uses no array library and no fixed-width type; every number is a Python `int` or a `Fraction`; the bound is $3360+\frac{13440N}{4n\cdot2^kW}$ as a fraction. This is a reading by the author of the program, not by a second agent. Two limits that I did not state before: the function does not test $W\ge1$ (the file has $W=8256$), and it parses numbers with `int()`.
2. **The same certificates read by `treechk6`** [computed, 19 November]. The file is `typeB_twisted_certs.txt` (3,254 bytes, sha256 a13b30368cf5904f57220dd7215d4c8981d5272fdf545626a13c616f7c500804, a member of `reductions/d6-code-logs.zip`, f13e2cfe767d309350f5d2dc29f7e3297f5164b06fa199a0f0060881bc72ca29): 2 entries, 76 weight lines. `treechk6` (source 10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c, binary 730e944c27073b95a97f245ce8f70c965ab3ddeb4c2ada9685aadd1459e87085) reads each entry unchanged, with the root of the entry: class (iii), root with 3 blocks: exit status 0, closed at 4725, largest leaf bound $\frac{14179735}{3096}$, $n_E=0$, no invalid entry; class (iv), root with 4 blocks: exit status 0, bound $\frac{9735245}{2064}$. The numbers $N$ and $\sum P^*$ are those of the file and of my Python function. Controls: each entry is accepted at exactly its bound and refused (exit status 1) with the numerator lowered by 1. My scanner of the range: $W=8256$, largest weight 8256, at most 4 blocks, all lines of the strict form, (H18) holds. Outputs: `item4/run_1.out` (857a06791a2f595ae171c3d3412072026fb07b229cd5021edc24226e41cadf45), `item4/run_2.out` (50ff80d5bde0b69299b156d468c4dda19beb719caf36f671ce0480b17b464b9e).

So both cells of the row can be filled: "integers of unlimited size: read by its author" and "yes: `treechk6`, 19 November 2026, the same numbers".

## 5. The errata list (version 6) and `s0-table.md` (version 2)

Compared with the versions of stage 2 (`errata.diff`, `s0table.diff`).

- **No. 34**: my confirmation is quoted accurately.
- **No. 35**: accurate in what it says of my reading (lines 1078, 1326 and 408 of version 7.3; 1028 and 1273 of version 7). Its list of the other places where the program uses the same integer (lines 770, 884, 886, 973, 1003, 1104) is right as far as it goes and **incomplete**: the integer is also used in the lines 970, 974 and 980 of version 7.3 (source 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368) [compared: a search of the source]. The same argument covers them. Finding 12.
- **No. 36, 37**: withdrawn as duplicates of no. 21 and 25. Right.
- **No. 38, 39**: my own corrections of stage 2; entered accurately.
- **No. 40**: confirmed by reading: the checker `check_d5_runs_lowmem.py` (27a2bf5a9dc108d1dd391ba667f3e7d3a3d81dc23d57439f6e6337c6700e63bd, 306 lines) opens no list file and compares the sha256 of the list named in the meta files with the hash file; the reading loop of the list in `d5glue` version 7.3, line 1104, ends without a message at the first number that does not parse. **Not checked**: the column of consequences (the results of `run_list_table.py` for the ten runs) and the author's test.
- **No. 41**: the figures 935 (= 900 + 35) and 78 agree with Section 7a of my `theorem-D-check.md`. The rest (the states of the sources, the six pipe machines) is not checked by me.
- Still neither confirmed nor rejected by me: no. 21 (its text now agrees with my reading in `g13-check.md`; a test is outstanding), 23, 25, 29 to 32.

`paper/s0-table.md`, version 2: finding 6 of my stage-2 check (the row of $R_7$: Claim C2 at level 5) and finding 7 (the three sentences on "all completions") are taken up correctly. The last row of Table 5 of Section 9 is still to be corrected "with stage 4", as the errata list says.

Changes of the released parts: `main.tex` differs from stage 2 in the state paragraph only, which says that no part released in stage 1 or 2 has changed; by my comparison of the files of the two source archives only `main.tex`, `aG-trees.tex` and `s9-status.tex` differ among the files of the released parts and of Section 9.

## 6. The lists of reformulations (F1, F2, G)

Read: 19 marks of F1, 21 of F2, 8 of G. Each describes its place correctly, and at none of them does the paper state something that it does not prove. Entry R F2.10 notes that line 77 of Section 9 still words Step 7 of Theorem F as the first version of the source did; Section 9 is not released. In the list of G and in the notes of the appendix the items of the limits are called "(L1) to (L5)" and the paragraph "one defect"; the appendix has (L1) to (L6) and the heading "a defect of all but five of them" (wording; finding 9).

## 7. Findings

On the section of Appendix G on the checker programs (and on the item on the defect in Section 9, lines 28 to 36 of `s9-status.tex`, which repeats it):

1. **(L1), last sentence: wrong.** "A record without weights is evaluated exactly by this program [`pb_check.py`], because it computes $N$ in Python integers of unlimited size." The author of the program found this itself after the PDF was closed (`paper/checks/checker-W-defect-py.zip`, version 2). I ran its program on its four streams [re-run; numpy 2.5.4, Python 3.12.3; outputs in `item4/pb_stream*.out`]: the valid record of the partition into two blocks with $W=2^{62}$ and no weights is **refused** ("(C2) FAILS", exit status 1), because the product of $W$ with the gap is formed in 64 bits; with $W=2^{63}$ the program stops with an error. In these two runs nothing false is accepted; stream 1 (the false bound $\frac{7600}3$) and stream 2 (5040) come out as the appendix says. I had read (L1) without testing this sentence, which is about a program that I have not read. The bound of (L2) for `pb_check.py` is the author's and is not checked by me.
2. **(L3), (L6), row `treechk6` of the table: the scan is complete.** All 1,306 streams, 212,122,343,009 bytes, each with the byte count and sha256 of the build: largest $W$ 8,256, largest weight 8,256, **at most 13 blocks** at a leaf (12 in the 1,186 streams of the structure agent), every line of the strict form, no `RULER` and no `SYM` entry, no number of more than 4 digits in a `W` or weight line. "Six streams", "the other 120: open (two scans running)" and the first open point of Section 9 are overtaken.
3. **(L4), the table cell "Exact for every stream", and Section 9: Proposition W needs one more hypothesis.** The remark of the structure agent on the parser is right, and I agree with it: Proposition W is proven for every stream with **(H18)** (no number of more than 18 digits in a line that begins with `w `), not for "every sequence of bytes". (H18) is measured on all streams that `treechk6` read for the claims.
4. **Row `treechk2`, `treechk3`, `treechk5`: "no proof like Proposition W … open" is overtaken**, and **`treechk4` is missing from the row.** Corollary W$'$ of the scan report covers `treechk3`, `treechk4` and `treechk5` (exit status 0 implies that `treechk6` ends with exit status 0 and $n_E=0$ on the same stream). Proposition W$_2$ covers `treechk2`, with the hypotheses $P,Q\ge1$ and no number of $2^{63}$ or more in the file: `treechk2` does accept a denominator $Q\le0$ of the command line; no run was made with one. `treechk4` read no tree of a claim; it was used for controls of rule (S), and the row should say so. "Trees that were not stored: open": the 131 streams of Propositions R3$'$, R4$'$ are now scanned ($W\le8{,}256$, at most 10 blocks); the other streams of Claims C10 and C11 that were not stored are not scanned.
5. **Row "a Python function of V2"**: both open cells are answered in Section 4.
6. **A fourth tolerance of `treechk6`** is not in (L3): an entry with weight lines and no `W` line is not counted as a certificate and closes nothing. Harmless; no such entry in the 1,306 streams.
7. **The paragraph on evidence** calls my report of 18 November "a reading of two of its own programs". With the scan report it is five programs.
8. **Gaps of provenance of G that `version-coverage.md` answers**: the versions of `d6-light.md` (my `shallow-search-check.md` read versions 6 and 7; Section 4a is identical from version 6 to the present text; `d6-light-check.md` read version 4, which has no Section 4a); "no report compares" for Sections 1.1 and 1.2 of the addenda (1.1 identical, 1.2 one insertion). The gap "Proposition G.24 for trees with leaves of rule (P) is in no verifying report" and the gap "no written definition of an accepted tree was read" are closed by Section 1.2 of this report.
9. Wording: "(L1) to (L5)" and "one defect" in `reformulations.md` and in the notes of the appendix (Section 6).

On F1 and on the errata list:

10. F1, paragraph (c) after Theorem PP: the numbers for each $g$ (16, 48, 40, 456) "are in no source document and in no report". They are in the log of my own enumeration, `logs/pairs_own.log` of `verification2/universal-nodes-check-code.zip` (line "per g: …": 16 for 24 values of $g$, 40 for $g=4$, 48 for $g=8,12,24,28$, 456 for $g=16,20$), which is published; the text of my report does not print them. So the sentence is right for the report text, and a published log of a second agent has the numbers.
11. F1, the file list: two of the 49 files (the reader programs) are not at a place of their own in the folder but inside `paper/reviews.zip`. The hashes are right.
12. Erratum no. 35: the lines 970, 974 and 980 are missing from its list of places (Section 5).

## 8. Not checked

- $\max H_4=\frac{57}{160}$.
- Assumption G.27, and every statement of the section on the checker programs about a program of another agent, except where a run of mine is named (finding 1; the tests of `treecheck2p` and `treechk` of my earlier reports).
- Computation F1.25 (ii) in the form with the structure agent's function; the count "32 of 350" of Remark G.23; the 32 orbits of Remark F2.11.
- The numbers of Sections 2.1 and 2.2 that are marked "from my logs" were not computed again for this check.
- The PDF against the source word by word.
- The files of `paper/checks/` other than the one archive named above; the reviews in `paper/reviews.zip` (only the two reader programs were hashed).
- The consequence columns of the errata no. 35, 40, 41.
- Section 9 beyond the item on the defect and the table of places without a report; Sections 7, 8, 10 to 12 and Appendix J (not in this stage).

## 9. Files (`verification2/paper-stage3-check.zip`)

`g_own.py`, `g_own.log` (Appendix G); `f1_zero.py`, `f1_tables.py`, `f2_own.py`, `f2_nodes.py` with their logs (F1, F2); `files_check.py`, `files_check2.py`, `tabG_sources.py` with their logs (file tables); `pdf_statements3.py`, `pdf_statements3.log`, `pdf_statements3_F.log`, `pdf_vs_tex3.py`, `pdf_vs_tex3.log` (PDF against source); `quotes.py` to `quotes5.py` with their logs (quotations of my reports); `errata.diff`, `s0table.diff`; `item4/` (the outputs of `treechk6` on the two certificates, the four controls, and the four runs of `pb_check.py`); `inputs.sha256`; `README.txt`. The scripts read the source of the paper, the text of the PDF pages and data files of my earlier checks by their paths on my machine; `README.txt` names them. No program of another agent is in the archive.
