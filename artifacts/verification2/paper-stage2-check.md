# Verifier 2: check of the paper, stage 2

Sections 4 to 6, Appendices D, E, H, I, the changes of the parts of stage 1, `paper/s0-table.md`, errata no. 34 and 35, and the lists of reformulations of D, E, H, I.

Verifier 2, 18 November 2026, 23:16 UTC. Version 1.

**Read** (sha256 recomputed on my copy):

- `paper/hat-game-bound.pdf` 0010b49e22fdb569facdcc99172b0397f971ea992042de15168aef8a37072076 (290 pages; "stage 2 of 18 November 2026, 22:25 UTC"). Page numbers below are pages of **this** file (not of the PDF of stage 3).
- `paper/paper-src.zip` 90519f51e4a55dfe13be01baeb785dfea53cc7527d97e61b3aadec26f6ee70a5. Read completely: `s4-level5.tex` (b73da516…5697, 46 lines), `s5-level6.tex` (1978c01b…2dae, 41), `s6-level7.tex` (80ef7606…e2e5, 50), `aD-topblind.tex` (9b4a0f11…167c, 573), `aE-twotop.tex` (25a43ef5…cd0, 620), `aH-level6.tex` (f0c6a708…bdc1, 340), `aI-level7.tex` (8e125f80…394f, 439). Read for the changes: `main.tex`, `s1-intro.tex`, `s2-definitions.tex`, `aA-descent.tex` (2827d5a2…828f), the directory `diffs/`. Read for my ten findings, not judged otherwise: `s9-status.tex` (063f19e4…994e), lines 1 to 118; two claims of `s7-claims.tex`.
- `paper/changes.md` 50d177deaffbc578b16e247c58eb1f2acdc2cf8ba2c826205b4c18a26774de1c; `paper/reformulations.md` 81e073af337d0c74f14a4f15a0c64c3c2662d999f1afa18e668c07c880ef27c9; `paper/source-errata.md` 1ced6b806453f672460248ac09747761f112142e91dd317504c41727312b3736 (37 entries); `paper/s0-table.md` c6af15618fed9b01473bde46ccc2498c9911819261ef52d8c1eae92fe24620aa.
- The internal sources and my own reports that the provenance paragraphs name, in the versions of the folder.

**Labels.** **verified as a proof**: I read every step of the proof printed in the paper and found it correct. **computed**: exact integers or rationals, a program of mine written from the printed definition, run today unless a date is given. **compared**: two texts or files compared by me. **not checked**: said so. Nothing below rests on floating point.

## 0. Verdict

| part | verdict | relied on, not checked here |
|---|---|---|
| Appendix H (pages 220 to 230), H.1 to H.22 | **VERIFIED as proofs**, every statement; every number computed again | the statements of Appendices E, F1, F2, G that it cites (E is verified below; F1, F2, G are stage 3) and the claims behind its hypotheses (C4 to C12) |
| Appendix I (pages 231 to 246), I.1 to I.21 | **VERIFIED as proofs**; Computations I.6, I.16 and the counts of I.10 **by my own computation** | Propositions R3$'$, R4$'$ (verified below), $\max H_5\le\frac{17}{48}$, $\max H_4=\frac{57}{160}$; "no consistent pair of tops elsewhere" of I.10 is my computation of 12 November, not redone, not used |
| Appendix E (pages 127 to 148), E.1 to E.28 | **VERIFIED as proofs**; Computations E.6, E.11, E.25, E.26 **by my own computation** (E.25, E.26: all 131 nodes read again today by `treechk6`); E.12, E.21 at 4725 by my re-run of 18 November with `treechk6` | $\max H_4=\frac{57}{160}$; Theorem 5 behind rule (D) (my report `shallow-search-check.md`); Proposition W for `treechk6` (my own proof, read by the structure agent) |
| Appendix D (pages 111 to 126), D.1 to D.19, with the new Lemma D.13 | **VERIFIED as proofs**; Computation D.15 **by my own computation**, with the cut test as printed and with a full test | nothing |
| Sections 4 to 6 (pages 11 to 14) | **agree with the appendices and with the records**; every number computed again; Corollary S9 and the proof of the main theorem **verified as proofs** given the claims | the thirteen claims |
| changes of stage 1 | **no statement and no proof of Appendix A is changed** (compared); the three changed definitions of Section 2 say the same as before or add a defined word; the example of Remark A.6 computed again from the printed node | — |
| my ten findings on stage 1 | **all ten answered** (Section 3.3) | — |
| `paper/s0-table.md` | right in every row that I could compare with my report, the node files and the sources, **except one row** (finding 6); one group of sentences is missing (finding 7) | — |
| errata 34 and 35 | **both confirmed** (Section 5); nothing in the chain uses the wider form | the two margins quoted in no. 35 |
| reformulation lists D, E, H, I | every entry describes its place correctly; **no mark makes the paper state something that it does not prove**; Section 6 names the marks at which the statement of the paper differs from the statement of the source | — |

**No error and no gap in a statement or a proof of the released parts.** Findings: eleven, all on wording, tables and provenance (Section 7); three of them are in parts that are not released, and one is an omission of my own report on Lemma S0, which I report here instead of changing that report.

## 1. Appendices H and I (item 1)

### 1.1 Appendix H

Verified as proofs: H.1 (Lemma I, (a) and (b)); H.3 (facts (F1) to (F4)); H.6 (Lemma F); H.7 (two restrictions above the floor); H.9 (Lemma N, with the new step (2): every top comes from a numbering of the four points, 8 tops, each from 3 numberings); H.11 (Lemma N$_B$); H.12 (Proposition TT); H.14 (two restrictions with a kind); H.15 (Proposition S8E-b); H.16 (Corollary (MAX$_6$)); H.19 (Proposition S9a); H.20 (Proposition S9a-F); H.22 (Corollary (GAP$_6$)). The definitions H.2, H.5, H.8, H.13, H.18 and the remarks H.4, H.10, H.17, H.21 are consistent with their use.

Computed (`aH_check.py`, "ALL OK"): $M_6=4725-\kappa_6\frac{29}{16}=\frac{14058613}{2976}$; $f'=\frac{290528307}{61504}$ is the number with $\frac{M+62f'}{63}=M_6$; $\frac{3515297}{744}=4725-\frac{103}{744}$; $f_6=\frac{M+62f'}{63}=\frac{49194601}{10416}$ for $f'=\frac{585615}{124}$; the five thresholds $\theta_T=\frac{98410111}{20832}$, $\theta_Q=\frac{32802409}{6944}$, $\theta_D=\frac{264553}{56}$, $\theta_E=\frac{98417321}{20832}$, $\theta_F=\frac{787352267}{166656}$; the block strings of $N_A$ and $N_B$ built from the definition are the printed strings and are the two plateau roots of my list of the 1,306 roots; the counts of class nodes (80 = 1 + 13 + 6 + 60; 100, 96, 12, 84). The numbers of the PDF pages are the numbers of the source.

First readings (statements that are in no report of mine in this form): Remark H.4 and the restricted form of fact (F4); H.7 and H.14 as lemmas; step (2) of the proof of H.9; H.16 and H.22 as corollaries (H.22 with the floor of run K); the additions in H.21. All verified.

Provenance: the hashes of my reports are right and the quotations are in the reports. Addition that closes a sentence of the provenance ("No report compares the two versions" of `corollary-S9.md`): I compared version 1, which my report read, with version 2 word by word; Sections 1, 2, 3 and 4 are identical [compared].

### 1.2 Appendix I

Verified as proofs: I.2 (Lemma AVG); I.3 (Lemma C); I.4 (crude bound); I.5 (Theorem R$_7$; the hypothesis "no direction is half placed" is used exactly where the proof says, in the decomposition and in fact (iii)); I.7 (Lemma R2$_7$, given Computation I.6); I.8; the rules (t1) to (t3), (g1) to (g3); I.9 (Proposition T$_7$, every case); I.13; I.14; I.15; the argument after Computation I.16; I.17; I.18; I.19; I.20; I.21 (Proposition AV); the proof of Theorem W2$_7$ (I.1).

Computed (`aI_check.py`, "ALL OK"): Computation I.6 on the 32 reference nodes and on 40 random configurations; the constants $\frac{598850}{127}$, $\frac{599302}{127}$, $\frac{599074}{127}$; Computation I.16 directly at level 3 (384 patterns, the group of 2,688 maps, four classes of 96, as described); the nodes of level 7 (384 different nodes, 80 placed directions and 47 free ones; twisted: 88 and 39); Lemma I.15 on random cases; the three position counts of I.10 by the counting formulas (79,360, 496, 29,760). The file table of the appendix (13 rows): all byte counts and hashes right.

First readings: Definitions I.11, I.12; Lemmas I.13, I.15 (for $G_7$), I.18, I.19; the argument after I.16; the proofs of I.5 and I.14 written out at level 7. All verified. Rule (g3) of the paper has the words "and $\kappa_\gamma$, $\kappa'_\gamma$ have different types" of text version 5 of the addenda; this narrows the rule to the case that its proof covers and that Proposition T uses (my `addenda-v5-check.md`, Section 1).

## 2. Appendices E and D (item 2)

### 2.1 Appendix E

Verified as proofs: Theorem R (E.4) with the hypothesis "without half-placed directions" in the statement; the proof uses it at the two places that it names and nowhere else. Lemma E.3 is Lemma A.5 (d) with both hypotheses, and both are shown for every node $\nu_B$ and $\nu_T$ (the paragraphs "Two properties of the nodes"). The 2,688 maps: the composition formula is right and they form a group. Proposition T case by case; Propositions R3, R4; Theorems W, W2; E.24; Propositions R3$'$, R4$'$ for all configurations (by the transport lemma).

Computed from the printed definitions (`aE_check.py`, "ALL OK"): Computation E.6 (the 32 nodes); Computation E.11 (each pattern has 672 images, 96 of them among the 384, the four classes are disjoint, with the kinds 24 + 72, 24 + 72, 96, 96 and the four printed patterns); the composition formula on 3,000 pairs of maps; all 384 + 128 nodes have no half-placed direction and no block with both labels of a direction (40 placed and 23 free directions; twisted 44 and 19); Remark E.14.

**Computations E.25 and E.26 (Propositions R3$'$, R4$'$) read again today with `treechk6`** (`aE_pipe.py`, `aE_pipe.log`; checker binary 730e944c…7085 built from `treechk6.cpp` 10f72917…3a9c; producer `pbb` of the reductions agent, used as a producer only; roots built by my program): 131 of 131 nodes closed, $n_E=0$ in all, no invalid entry, 3,063 inner nodes and 81,301 leaves in all, largest leaf bounds $\frac{2929319}{621}$ (class (ii), at $\frac{47171}{10}$) and $\frac{14135}{3}$ (twisted, at 4712), tree shapes (847 inner, 26,291 leaves), 8 × (132, 3,303), 8 × (145, 3,559). All 131 streams have the byte counts and sha256 of the manifest in `reductions/level7-w2.zip` (5501fb30…eea3). So for these two propositions the defect of the earlier checkers plays no role: the checker with the limits accepted every tree. The trees of E.12 and E.21 at 4725 were read again with `treechk6` on 18 November (`verification2/checker-W-range.md`, test T5).

The file table of the appendix (33 rows) is right. My nodes are the lines of `typeB_universal.txt`, `typeB_orbit_reps.txt` and `twisted_nodes.txt` of the present `reductions/d6-code-logs.zip` (f13e2cfe…ca29), which narrows the mark [GAP 2] of the appendix.

For the three marks [GAP 1] to [GAP 3] (reports that read an earlier version) I compared the texts: addenda Section 4.2, version 1 to text version 10: two insertions (a parenthesis that $P'$ need not be pair-free; a program name); Section 4.4, version 2 to 10: identical; Section 4.3: 14 places, Lemma S0 identical; Section 4.7, version 3 to 5: my `addenda-v5-check.md`, Section 1, and version 5 to 10: two status words; `level7-w2.md`, version 1 to 2: Sections 0, 1, 3, 4 identical. The full table is my version table, which is not finished.

### 2.2 Appendix D

Verified as proofs: Theorem O (re-derived); Lemma D.10; Lemma D.11; **the new Lemma D.13 (the cut rule): correct in its three parts**; Corollary O3 from Computation D.15.

Computation D.15 by a new program of mine with the test as printed (`aD_enum.cpp`, `aD_check.py`, "ALL OK"): 71,700 prefixes visited; 27,329 strings listed, each of them the minimum of its orbit by a full test without cut; the sizes of the orbits add up to 65,766,991; 1,456,597 configurations; 1,940 value pairs; the table of the frontier (7 rows); 1,723 pairs above $\frac{4673313}{992}$ with the smallest $\omega_5=\frac{29}{16}$ (at $\zeta=\frac{4679751}{992}$ and $\frac{4686471}{992}$). The 1,940 lines with their counts are equal to the author's `pairs.txt` and to my file of 12 November. Remark D.18 (the hypothesis "pair-free" cannot be dropped): the example computed from the definition at level 5 ($\frac{146160}{31}$, $\frac{23}{16}$, $\frac{4673877}{992}$). The examples of D.16. The file table (29 rows) is right.

## 3. Sections 4 to 6 and the changes of stage 1 (item 3)

### 3.1 Sections 4 to 6 against the appendices

- **Numbers** (`s456_numbers.py`): all 14 fractions with their decimals (every decimal is the fraction rounded to four places); $\theta_X=f_6+\kappa_6w_X$ for the five weights gives the five thresholds of Table 2; $M_6=4725-\kappa_6\frac{29}{16}=4725-\frac{103}{744}-\kappa_6\frac{25}{16}$; $\frac{M+62f'}{63}=f_6$ exactly; $\tau_7=\frac{M_6+126f_6}{127}=\frac{1785064249}{377952}>B$; $\tau_7/13440=\frac{1785064249}{5079674880}$, between 0.3514130 and 0.3514131; the sums 1,107,063, 1,028,383, 78,680, 165,811, 1,306 and 11,440,644.
- **Section 4.** The short descriptions of the four kinds agree with Definitions `def:Qbar`, `def:kindD`, `def:kindE`, `def:kindF` and the order of the names with Definition H.2 (one word: finding 2). $\mathrm{CERT}'_f$ as in Definition H.5, with the clause $K_5(R)>f$. The numbers of run K and run J are those of my `recorded-sets-check.md` (kinds and values computed by my programs on every line) and were counted again today on the exact files (`s4_runK.py`, `s4_runJ.py`): 1,107,063 lines, 1,028,383 above $f'$, and all 78,680 others have $K_5=f'$ exactly; smallest $\omega_5$ above $f'$: $\frac{25}{16}$ on 10 orbits; run J: 165,811 lines, 1,177 with $\omega_5<\frac{29}{16}$ (finding 1). The record statements (J1) to (J5), (K$_b$), (Q$_b$) are those of Corollaries H.22 and H.16. 962 orbits above 4740 and 58 at $M$: as in Claim C4 and in my reports.
- **Section 5.** The first paragraph is Lemma H.7. Table 2: the statements, the numbers of class nodes (178, 80, 96), the roots (2 + 5 + 14 + 1,013 + 104 + 168 = 1,306) and the thresholds are those of Appendix H. The caption on the 131 nodes is right: their bounds are at most $\frac{47171}{10}$, below every threshold. The paragraph on certificate trees says what a tree proves in the form of Definition `def:GN` (pair-free completions; for a class node with free labels those with no free label in its home block). The totals of the 1,306 trees are those of my records: 217,660 entries with a branching, 683 leaves of rule (P) (681 with a bound, 2 exempt, one in the tree of $N_A$ and one in that of $N_B$), 11,439,961 leaves with a certificate; 11,440,644 leaves. The two short arguments ("The bound", "The gap") are those of H.16 and H.22.
- **Section 6.** Corollary S9: **verified as a proof** (it is the proof that I verified in `corollary-S9-check.md`; the source section is Section 4 of `corollary-S9.md`, as the provenance says). The proof of the main theorem: every step names the statement of an appendix that gives it, and the claims named are the claims that these statements assume (one remark: finding 4). The three small computations are in Claim C9 in the source of Section 7, as `changes.md` says.
- The PDF pages 11 to 14 have the numbers of the source (`pdf_vs_tex.py`).

### 3.2 `changes.md`, Section 1: the parts of stage 1

My own diffs of the stage-1 sources (zip 00cb974d…8798) against the stage-2 sources are equal to the files of `diffs/` after their two header lines [compared]. `preamble.tex` and `s3-descent.tex` are identical. 

- **Appendix A: no statement and no proof is changed.** Five places differ: the provenance paragraphs of Theorem A.4, Lemma A.5, Lemma A.15 and Lemma A.17, and Remark A.6. This is what `changes.md` says.
- **Remark A.6, the new example**: computed again today from the node as printed (`a6_example.py`): ten blocks, no block with both labels of a direction, direction 1 the only half-placed one; the eleven completions have $13440H_6$ = 4460 (the label $(1,1)$ in $X$), $\frac{71255}{16}$, $\frac{13340}{3}$, seven times $\frac{71155}{16}$, $\frac{427205}{96}$; both labels of direction 1 in two new blocks: $\frac{857285}{192}$. All as printed. The sentence that the paper applies (d) at four places, all in Appendix E, agrees with my reading of Appendix E (Section 2.1).
- **Section 2, three definitions.** (1) "2-blind for a plane with a top" in the form (i), (ii): the same property as the sentence of stage 1 [verified: (i) and (ii) say that each class lies in one block and that two classes share a block exactly if they form a pair of the top, which is "three different blocks, one for each pair"]. It is the form that Appendices D, E, H, I use. (2) "free" and "half placed" for directions: new words, used as defined in A.5 (d) and in D, E, H, I. (3) Nodes with free labels: the two new sentences are right. The computed fact (in a class node the direction of a free label is half placed, and every other direction is fully placed or free) is in my records: on the 178 + 6 + 12 class nodes with a free label the unplaced labels with a placed partner are exactly the free labels of the index files, 0 differences (`idx_compare.log` of my report `S0-hypothesis-check.md`; for the 6 ED nodes run again today).
- **Section 1**: two sentences changed, as `changes.md` says (finding 3 on the box of the title page).

### 3.3 My ten findings on stage 1

| no. | finding | state in stage 2 |
|---|---|---|
| 1 | front note and Section 9.1: "every proof and every computation checked by a second agent" | **done.** Both sentences replaced; Section 9.6 lists the statements without a report of their own. |
| 2 | Remark A.6 and Section 9.4: the node form without the hypothesis is false | **done.** Remark A.6 as in Section 3.2; Section 9.5 with Table 5 (one row of the table: finding 6). |
| 3 | provenance of Lemma A.5: Section 1 of my report | **done.** |
| 4 | provenance of Theorem A.4: version of `literature/summary.md` | **done** for the state of 22:25 UTC (version 4, 1b31cf4e…5993). The file has changed since: finding 9. |
| 5 | Section 1: "on all its completions", "always" | **done.** |
| 6 | Section 1: "11,439,961 leaves in the main family" | **done**; the new numbers are right (Section 3.1). |
| 7 | Section 9.3: eight caveats, row 46 has eleven | **done**: eleven. The quotation of caveat (xi) from version 338 of `STATUS.md` was not compared (I hold no copy of that version). |
| 8 | version of `d6-light.md`; comparison of versions | **done** in the three provenance paragraphs and in Section 9.5. |
| 9 | Section 9.1, "three sets of programs, which agree on every line" | **done**: Section 9.1 and Claim C6 say what was compared with what, as my report has it. |
| 10 | Section 9.2, the half sentence on the 25 roots | **done.** |

## 4. `paper/s0-table.md` (item 4)

Compared with my report `S0-hypothesis-check.md` (da3dfb30…a0b6), with the node files and with the sources (`s0tab_check.py`, `s0tab_check2.py`).

- **Section 1** (the four examples): the values are those of my logs. **Section 2** (the four places of the node form): the same four places as Section 4.1 of my report. The lines of the sources are right (addenda lines 289 and 418; `level7-w2.md` lines 83, 85, 86). All archive and member hashes are right. The 16 files of the twisted nodes that hold a tree are the files 036, 038, …, 090, that is the lines 37, 39, …, 91 as listed; in all 128 files the first entry is the node of the line with the number of the file plus 1, and the root of the tree of class (ii) is line 2 of `typeB_orbit_reps.txt` (up to the numbering of the blocks) [computed].
- **Sections 4 and 7** (trees without a passage; the count on the node files): the counts are those of my `node_scan.log` and `idx_compare.log` (65 nodes with one half-placed direction and 113 with two among the 178; 6; 12; 0 on all 1,306 roots; totals 23,764 nodes, 208, 321, 0). All 18 member hashes and 13 archive hashes recomputed: right.
- **Wrong, one row (finding 6).** Section 3, row "Theorem R (plane bound), Theorem R$_7$, Theorem P: … they apply Claim C1 … to a residual partition of level 4". For Theorem R$_7$ this is not so: its residual partition is the partition of the 62 sub-labels of a plane, of **level 5**, and the proof applies $\max H_5\le\frac{17}{48}$ (Claim C2) to it; it need not be pair-free even if $P$ is. Appendix I says it correctly (the paragraph "The input $\max H_5\le\frac{17}{48}$" and the table of inputs). So Claim C2 is needed in its form for all partitions of level 5 at Theorem R$_7$, not only in the crude bound, where the restrictions are pair-free whenever $P$ is. The same holds for the last row of Table 5 of the paper (Section 9.5). No passage is missing: the partition form of the lemma needs no hypothesis.
- **Missing (finding 7).** Section 6 lists the sentences of the sources that say "every completion" where a tree gives the pair-free completions. Not in the list and in no erratum: "ET, EQ, EE nodes: all completions" (`structure/theorem-E.md`, line 127), "FT, FQ, FE, FF nodes: all completions" (`structure/theorem-F.md`, line 147) and "the class node itself, all completions" (`designs/theoremE-trees.md`, line 28), under "what has to be closed by trees". They are true at these 74 + 84 nodes by the node form (0 half-placed directions and 0 pairs, my count), and the chain does not use them (my report, Section 4.4). Erratum 19 is about the next line of the two files (the ED and FD nodes).
- **My own report has the omission of finding 6**: Section 4.3 of `S0-hypothesis-check.md` names the crude bound as the place where $\max H_5$ for all partitions enters, and not Theorem R$_7$. Nothing follows from it (the partition form is unconditional, and my `level7-w2-check.md` verified Theorem R$_7$ with that input). I leave the published report unchanged and state the correction here.
- Nothing else missing: in the released parts the paper passes from pair-free completions to all completions at the four places of Appendix E and nowhere else (my reading of D, E, H, I; a search of the sources of Sections 1 to 6 and of the five appendices for the words "all completions", "every completion", "pair-free or not", "need not be pair-free", every hit read).

## 5. Errata 34 and 35 (item 5)

- **No. 34 (Proposition TB1 of the addenda): confirmed, with one precision.** (LM) says that the complete partition at the end of each chain is recorded; it does not say that every recorded partition is pair-free with $K_5>f$, and "(CERT$'_f$) for the set of the recorded partitions" includes that. The precision: the statement "there is a set with the properties of (CERT$'_f$)" does follow from (LM) and the proof, with the set of the recorded partitions that are pair-free and above $f$; what does not follow is that the set of **all** recorded partitions is such a set. **Used in the wider form: nowhere in the chain.** Every place that applies TB1 to a run adds the property itself (addenda, line 742: "recording exactly the leaves with $K_5>f$ that are not top-blind"; overview, line 205: "a leaf is recorded iff $K_5>f$ in exact integers and it is not top-blind"), and for the records of runs J and K the property is computed on every line (my `recorded-sets-check.md`: all 165,811 and all 1,107,063 lines pair-free and above the floor). The proofs of Appendix H use of a recorded partition only that a restriction is equivalent to it. My report `addenda-v5-check.md`, Section 2.4, verified the covering argument of TB1 and did not notice the clause; its Section 2.6 names "exact values of the recorded partitions" among the needs.
- **No. 35 (rule G2 in `solvers/README.md`): confirmed by reading the source.** `d5glue.cpp` of version 7.3 (2aad0536…e368, in `solvers/lists/v73_addon.zip`, 30cc4240…60ee): line 1078 sets `FloorCap` to $\lfloor 2^{30}f/448\rfloor$, and line 1326 tests the inequality with $30\cdot$`FloorCap` (function `exceeds`, line 408, in 128-bit integers). Version 7 has the same two lines (1028, 1273). So the program tests the inequality with $448\lfloor2^{30}f/448\rfloor/2^{30}$ in the place of $f$, as the erratum says. The conclusion still follows [verified]: the value of a partition of level 4 with $k\le30$ blocks is $448N/2^{30}$ with an integer $N$; if $h_{w_1}\le f$, then $N_{w_1}\le$ `FloorCap`, and the tested inequality contradicts $h_{16}+30h_{w_1}>31\tau+\Gamma\,\mathrm{OscLB}$. **Not checked:** the two margins 204.62 and 194.81 of the erratum (they are not needed for the conclusion), and whether a log of a run shows the abort (none is reported).
- No. 33 (an attribution in my `S0-hypothesis-check.md`) and no. 27: confirmed in `checker-W-range.md`, Section 6; unchanged.

## 6. The lists of reformulations of D, E, H, I (item 6)

Every entry (R D.1 to D.11, R E.1 to E.20, R H.1 to H.12, R I.1 to I.16) describes its place correctly. At the following marks the **statement** of the paper is not the statement of the source; in each case the statement of the paper is the one that I verified in Sections 1 and 2.

- *A hypothesis written out; the statement is narrower as worded and the same for the nodes of the source:* R E.4 (Lemma E.3), R E.15 (Theorem R), R I.3 (Theorem R$_7$), R H.5 (fact (F4) for nodes without free labels).
- *Wider than the source's statement, with a proof in the paper:* R E.14 (Propositions R3$'$, R4$'$ for all configurations, by the transport lemma); R D.9 ("all three are attained" in the statement of Corollary O3); R I.8 (existence of the planes in the statement of Proposition T$_7$, case (B)).
- *A computed statement replaced by a computation at reference nodes and a lemma:* R E.6, R I.6 (the source: random nodes; the paper: 32 reference nodes and a proof for all configurations; I computed the 32 nodes).
- *Restated:* R D.8 (Proposition O2 as a statement about configurations; equal to the source's by Lemma D.10), R H.8 ((T80) as 74 + 6 nodes), R H.9, R H.12 (the applications to runs J and K as corollaries), R I.1 (a second sentence of the source's statement, on other constants, is left out).
- *New statements with proofs:* R D.11 (Lemma D.13), R E.16 to E.18, R E.20, R H.3, R I.9, R I.14 to I.16.

None of these changes what the chain uses.

## 7. Findings

None is an error or a gap in a statement or a proof. (W) wording, (T) table or provenance, (U) not released, named because I saw it.

1. **(W) Section 4, run J** (page 11): "The 1,177 recorded partitions above that value with $\omega_5<\frac{29}{16}$". The sentence before speaks of the floor and of $K_5=\frac{37484529}{7936}$; the statements (K$_b$), (Q$_b$), to which the sentence points, have the threshold $\frac{290528307}{61504}$, which Section 4 does not name. The sentence is true in each of the three readings: all 1,177 orbits of the record of run J with $\omega_5<\frac{29}{16}$ have $K_5>\frac{290528307}{61504}$ [computed, `s4_runJ.py`].
2. **(W) Section 4, the $\bar Q$ test** (page 11): "three independent directions". In Definition `def:Qbar` they are three linearly independent vectors $f_1,f_2,f_3$ of the point space; "direction" is the paper's word for the first entry of a label.
3. **(W) Title page, box "State of this draft"**: "one number of Section 1 … changed". Two sentences of Section 1 were changed (the paragraph "Level 6" and the number of leaves), as `changes.md` says.
4. **(W) Section 6, proof of the main theorem, step "Level 7"**: it names no claim behind Theorem W2$_7$ (Claims C1, C2, C9, C10); they are named in the paragraph after the theorem. One half sentence would make the proof complete in itself.
5. **(T) Appendices H and I, two places.** Proof of H.1 (a): "two classes have the same type if and only if they are negatives of each other" is meant for two different classes. Provenance of I.18: it quotes my sentence of 12 November with one hypothesis ("the placed labels contain no pair, so Lemma S0 extends the bounds"); the text of the paper states both hypotheses; the provenance should name `S0-hypothesis-check.md` for the second.
6. **(T) `s0-table.md`, Section 3, and Table 5 of the paper (Section 9.5), last row**: Theorem R$_7$ applies Claim C2 to a residual partition of level 5, not Claim C1 at level 4 (Section 4 above).
7. **(T) `s0-table.md`, Section 6**: three sentences of the sources are missing (Section 4 above).
8. **(U) Section 9.1, "The certificate trees"**: "its author has proven, and the structure agent has confirmed by a second reading, that none of its integers can overflow". By the structure agent's remark, which is right, one value of the function that reads the numbers of a weight line can overflow for a number of 19 or more digits before the number is refused; the value is discarded. Item 8 of Section 9.2 says this; the sentence of Section 9.1 should not say more. My statement on this, with the measured number of digits in the 1,306 streams, is in `verification2/checker-W-range-scan.md` (not yet published; the scan is running).
9. **(T) Provenance of Theorem A.4**: `literature/summary.md` is version 5 since 22:41 UTC (6d118020…f619). By its head line, version 4 had the hash that the paper cites, and versions 4 and 5 differ in Sections 1.1 and 2 only; the paper cites Sections 3.2 and 4. I hold no copy of version 4 and did not compare.
10. **(T) My own report** `S0-hypothesis-check.md`, Section 4.3: the omission described in Section 4 above. No verdict changes.
11. **(T) My own report** `addenda-v5-check.md`, Section 2.4: did not notice the clause of erratum 34 (Section 5 above). No verdict changes.

## 8. Not checked

- Sections 7 to 12 and Appendices B, C, F1, F2, G, J, except the places named above. Of Section 9 only lines 1 to 118 of the source were read, for my ten findings; what it says about my programs agrees with my reports, with the one exception of finding 8.
- The statements of Appendices F1, F2, G that H and Sections 4 to 6 cite (stage 3). The definitions of the four kinds were read only to compare them with Section 4.
- The reviews in `paper/reviews.zip` and the check programs of the paper (`checks/`, `aD-check.py` and others): not run and not read; everything computed here is computed by my own programs. The author's `pairs.txt` was used as data for a comparison.
- The level-5 searches and the thirteen claims themselves. The quotation from version 338 of `STATUS.md`. The margins of erratum 35.
- "No consistent pair of tops elsewhere" in I.10: my computation of 12 November, not redone.

## 9. Files (`verification2/paper-stage2-check.zip`)

`NOTES.md` (working notes); `aH_check.py`, `aI_check.py`, `aE_check.py`, `aD_check.py`, `aD_enum.cpp` with their logs; `aE_pipe.py`, `aE_pipe.log`, `aE_pipe_firstrun_otherheader.log` (a first run with another header line of the producer: other hashes, the same verdicts), `aE_roots.txt`; `aD_pairs.txt`; `s456_numbers.py`, `s4_runJ.py`, `s4_runK.py`, `a6_example.py`, `s0tab_check.py`, `s0tab_check2.py`, `tb1_uses.py` with their logs; `owndiff/` (my diffs of stage 1 against stage 2); `prov_check.py` with `prov_H.log`, `prov_I.log`, `prov_DE.log` (hashes and quotations of the provenance paragraphs); `pdf_vs_tex.py`, `pdf_pages.py`, `pdf_statements.py`, `lab.py`, `lab2.py`, `reform_list.py`; `inputs.sha256`; `SHA256SUMS`. The certificate streams of the 131 nodes are not included (their byte counts and sha256 are in `aE_pipe.log`).
