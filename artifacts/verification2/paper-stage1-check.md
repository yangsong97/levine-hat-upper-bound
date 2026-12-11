# Verifier 2: check of the paper, stage 1

Front matter, Sections 1 to 3, Appendix A, the entries "Main text" and "Appendix A" of the list of reformulations, and Section 9 as far as it speaks of my reports.

Verifier 2, 18 November 2026, 22:14 UTC. Version 1.

**Read** (sha256 recomputed on my copy):

- `paper/hat-game-bound.pdf` 702c7fe123cd90e4e723d1f80ae7a818e73a76a49be11650f3b2d106e7a1d01c (106 pages; "Draft of 18 November 2026, stage 1"). Page numbers below are pages of this file.
- `paper/paper-src.zip` 00cb974d5c238dc38d5b78ee307d9ad4987b15129721fbc7eb52a9c123f48798: `main.tex`, `preamble.tex`, `s1-intro.tex`, `s2-definitions.tex`, `s3-descent.tex`, `aA-descent.tex` (461 lines, read completely), `s9-status.tex`; line numbers below are lines of these files.
- `paper/reformulations.md` 38bfaf7fc95b1dec230b40b92a225f90e143366bb7b4d20f63461313d1aa853c (the same file as in the source archive).
- `paper/source-errata.md` in its state of 21:55 UTC, 2cba9a4034a1054ce2f3c0ecb49bfa9d18ee320e73060ca73e6ea6d3d8dfca63 (32 entries).
- The internal sources named in the provenance paragraphs of Appendix A, in the versions of the folder (hashes in Section 6), and my own reports.

**Labels:** **verified as a proof** (I read every step of the proof printed in the paper and found it correct; where I had derived the statement myself before, the report is named), **computed** (exact rationals, my program `aA_numbers.py`), **compared** (two texts compared by me), **not checked**.

## 0. Verdict

1. **Appendix A (pages 25 to 38): verified as proofs, all 17 numbered items; every number recomputed. No error and no gap in a statement or a proof.** One remark (A.6) and two provenance paragraphs need corrections of fact (findings 2, 3, 4).
2. **Sections 2 and 3: the definitions and statements agree with Appendix A and with the sources they name**; all counts recomputed. No finding on the mathematics.
3. **Front matter and Section 1: three sentences say more, or something else, than the paper proves** (findings 1, 5, 6). None is used in a proof.
4. **Reformulations, "Main text" and "Appendix A": every entry describes its place correctly, and no entry changes a statement.** One entry (Theorem 6.3 and Section 7) can only be judged with a later stage. The paper and the list disagree on one hash (finding 4).
5. **Section 9 on my reports: accurate**, with the updates of findings 2, 7, 8 and the precision of finding 9.
6. **The three version gaps that concern Appendix A are closed by my own comparison** (Section 6): the texts my reports read and the present texts are word for word the same in the parts used.

Nothing found here touches the bound or a statement of the chain.

## 1. Appendix A, item by item

All of `aA-descent.tex` was read against the sources. "Earlier" names my report in which I derived the statement before; for those the present check is a second reading of a proof I know, in the paper's wording.

| item | statement | verdict | earlier | note |
|---|---|---|---|---|
| A.1, A.2, A.3 | hint instance; general hint lemma; the delicate points | verified as a proof | `overview-audit.md`, Section 5, item 1 | The source `reductions/hint-framework.md` has today the md5 that my audit read (bc081a07…). Remark A.3 (vi) rightly drops the sentence on randomised strategies, which has no proof in the source; Definition 2.1 speaks of deterministic strategies. |
| A.4 | hint lemma for the affine instance: $V_2\le\max_PH_d(P)$ | verified as a proof | the same item ("Affine instance: … $\Phi_I(P)=H_d(P)$") | balance: every label covers half of the points. Provenance: finding 4. |
| A.5 (a) to (d) | pair-free reduction; node form with both hypotheses | verified as a proof | `S0-hypothesis-check.md`; `overview-audit.md`, Sections 3(b), 5 item 2 | (a): the four states of the two new bits average to at least $h_z+\frac12$. (d) is true exactly as stated here, with the hypothesis "for every direction both labels placed or both unplaced"; without it the statement is false (finding 2). |
| A.6 | remark on (d) | right, but out of date | | finding 2 |
| A.7 (a) to (e) | a restriction computed at level $d$ | **verified as a proof (first report on this lemma; it is new in the paper)** | none | (a) $\tau$ is well defined, linear, injective, between spaces of $2^{d-1}$ elements; (b) different blocks have different non-empty traces, so the trace of the kept set has the law of the kept set of the restriction; (c) to (e) follow. No transport occurs in the later proofs, as announced. |
| A.8 (L2), A.9 (L5) | hyperplane average, with the term $\beta_d\,\omega_d$ | verified as a proof | `overview-audit.md`, Section 5, item 3 | the case of a constant function is treated. |
| A.10 (a) to (d) | Lemma O: $G_d$ as maps of functions; invariance of $H_d$, $\omega_d$, $K_d$, pair-freeness; transports | verified as a proof | `omega-check.md`, Section 2 | $g(l)=(-1)^s\,l\circ\varphi$, $\varphi(x)=L^{\mathsf T}x+u$: recomputed from $g(a,b)=(La,b+u\cdot a+s)$. |
| A.11 (F3), A.12, A.13, A.14 | views of subspaces; inheritance $\omega_d(P)\ge\omega_{d-1}(P\vert_T)$; Theorem 2; Corollary 3 | verified as a proof | `overview-audit.md`, Sections 3(a), 5 item 4 | `reductions/d6-feasibility.md` has today the md5 that my audit read (ed8856a3…). The induction of A.14 uses A.13 at levels $\ge3$ only. |
| A.15, A.16 | Lemma 1 of `d6-light.md`; remark | verified as a proof | `d6-light-check.md`, Sections 1, 2 | numbers below; version: Section 6. |
| A.17 | Lemma L7 | verified as a proof | `corollary-S9-check.md`, Section 4 | numbers below; version: Section 6. |

**Numbers (computed, `aA_numbers.log`).** $13440\beta_j$ for $j=4,\dots,10$: $32,\frac{224}{31},\frac{160}{93},\frac{160}{381},\frac{224}{2159},\frac{32}{1241},\frac{160}{24893}$. $\frac{141}{62}-\frac{160}{93}=\frac{103}{186}$, $\frac{103}{186}-\frac{160}{381}=\frac{3161}{23622}$. $13440(\beta_7+\dots+\beta_{10})=\frac{89630848}{161231961}\ge\frac{103}{186}$ ($16{,}606{,}891{,}983\le16{,}671{,}337{,}728$). $13440(\beta_8+\beta_9+\beta_{10})=\frac{7307296}{53743987}\ge\frac{3161}{23622}$ ($169{,}884{,}742{,}907\le172{,}612{,}946{,}112$). $\Gamma_6=\frac{832}3$, $\Gamma_{10}=\frac{1532050112}{5201031}\ge\frac{589}2>\Gamma_9=\frac{139183072}{472821}$, and the inequality with $\Gamma_{10}$ is the one with $\frac{89630848}{161231961}$ after the three operations named in the proof of A.15. The four rounded decimals of A.15 and A.17 are right.

## 2. Sections 2 and 3

- **Definition 2.2 to 2.7** (labels, $H_d$, restrictions, oscillation, $K_d$, $G_d$): the formula $H_d=\frac14+\frac1{2n}\,\mathbb E_U\max_xg^U$ follows from $\mathbf 1[a\cdot x+b=1]=\frac12(1-(-1)^b(-1)^{a\cdot x})$ and $\mathbb E|U|=\frac n2$ (derived again). $n=30,62,126,254$. $13440\beta_6=\frac{160}{93}$, $13440\beta_7=\frac{160}{381}$ and the two relations between $\kappa_5,\kappa_6,\kappa_7$: computed. The index $2(a-1)+b$ and "covers" ($a\cdot x+b=1$) are those of the block strings and of my checkers.
- **Definition 2.8** (planes, classes): 140, 1,240, 10,416 planes at levels 4, 5, 6 ($\frac{(2^d-1)(2^d-2)}6\cdot2^{d-2}$); 48 and 15, 24 and 7, 12 and 3 class and sub-directions; six classes of $2^{d-2}$ labels: computed.
- **Definition 2.9** (tops): a plane has 8 tops: of the 15 partitions of six classes into three pairs, $15-3\cdot3+3\cdot1-1=8$ contain no pair of one type. The definition is that of `reductions/d6-shallow-addenda.md`, Section 4 ("exactly three blocks, each consisting of two classes that are not complementary"), and "2-blind with a top" is the definition of `reductions/corollary-S9.md`, Section 1: compared.
- **Definitions 2.10 to 2.12** (nodes, completions, free labels, $(G_N,\theta)$, $(G^L_N,\theta)$): the statements are those of `corollary-S9.md`, Section 1: compared. A completion is defined as in my checkers (two placed labels in one block of $P$ iff in one block of $N$).
- **Section 3.** The relaxation paragraph describes the proof of A.4 correctly. The three displays (1), (2), (3) are A.15 (b), A.17 (a), A.17 (b); (3) is derived correctly from A.4 and A.14 with $c=\kappa_7/13440$, and the pair-free maximum on the right is justified (a maximiser of $H_{10}$ may be taken pair-free, and restrictions of pair-free partitions are pair-free). "How a bound descends": the counting is right ($\sum_TK_5>63\tau$, the largest term is at most $M$, so the second largest exceeds $\frac{63\tau-M}{62}$, which is $\ge f'$ iff $\tau\ge\frac{M+62f'}{63}$).
- Display (1) is stated for pair-free $P$, as its source; Section 1.3 says "$K_d(P)$ is at most the average of $K_{d-1}$" without the restriction. Both are true: the two results behind (1) hold for every partition, as Remark A.16 says. No change is needed.
- **Not checked at this stage:** Lemma I and Definition "Names" of Appendix H, to which Definitions 2.4 and 2.9 refer for the invariance of top-blindness and of the kinds.

## 3. Front matter and Section 1

- Abstract and Theorem 1.1: $\frac{1785064249}{5079674880}=0.35141309\ldots<0.3514131$; $\frac{81}{224}<0.361608$; $\frac{57}{160}=0.35625$; $\frac{17}{48}<0.354167$: computed. $\frac{M_6+126f_6}{127}=\frac{1785064249}{377952}$ and $\frac{599302}{127}$ is smaller: computed. Thirteen claims: `s7-claims.tex` has 13 labels.
- Section 1.3: "1,028,383 recorded orbits, each of which is of one of four explicit kinds" and "352,761,625 leaves" are the numbers of my `recorded-sets-check.md` ($\bar Q$ 20,163, D 1,008,205, E 13, F 2 above $\frac{585615}{124}$). "15 pairs of these five names": $\binom52+5$.
- The bibliography and the statements about the literature ([BFG+], Theorem 1, Theorem 2, Conjecture 2, Sections 3.1, 3.2, 3.4, 6; Lemmas 2 and 3 of [Y]) agree with `literature/summary.md`, version 4, and `literature/credit-and-review.md` where those documents state them: compared. **I have not read the publications**; the statements "Theorem 1" and "Theorem 2" of [BFG+] I did not find in the two documents.
- Findings 1, 5, 6.

## 4. The list of reformulations

**Main text.**

| entry | verdict |
|---|---|
| Definitions 2.8, 2.9 | right: one definition for $d\ge4$; the two descriptions of a top give the same 8 partitions (Section 2). |
| Definition 2.4 ("transport") | right: a name for the identification; the statement is A.7 (a). |
| Definition 2.11 (free labels) | right; in `corollary-S9.md` the free labels are named with the class nodes of Theorem D and the ED nodes; the paper adds the FD nodes of Theorem F, which is the use of `corollary-S9-F.md`. |
| Section 4, Remark 4.1 | the remark says "has not been checked and is not used" (`s4-level5.tex`, line 45). Its content is not checked by me either. |
| Theorem 6.3 and Section 7 | **not checked at this stage**: whether "no claim says more than the row it comes from" can be judged only with Section 7. |

**Appendix A.**

| mark | verdict |
|---|---|
| R A.1 | right. The renamed letters and the regrouped points D1 to D5, D7, D8 change nothing; the added paragraph on $\Phi_I(P)$ and the sentences on measurability are correct. |
| R A.2 | right; the list names version 4 of `literature/summary.md`, the paper version 3 (finding 4). |
| R A.3 | right; this is the hypothesis of part (d), and my verdict on it is `S0-hypothesis-check.md`. |
| R A.4 | right: A.7 is a new lemma; verified here (Section 1). |
| R A.5 | right; part (a) and the invariance of $H_d$, $K_d$ and pair-freeness are proven in the paper. |
| R A.6 | right; the fraction $\frac{89630848}{161231961}$ and its equivalence with $\frac{589}2\le\Gamma_{10}$: computed. |
| (no mark) A.8, A.9, A.12, A.14 | right. |

**Corrections before the first publication.** Row 1 (display (1) for pair-free $P$) and row 2 (Definition 2.4 cites Lemma O for $H$, $\omega$, $K$ and pair-freeness only) describe the present text. Row 3 (832 optimal leaves; 250,880 optimal partitions in 11 orbits) concerns Sections 7 and 9; the numbers are not from my reports.

## 5. Findings

Numbered; each with the page of the PDF and the line of the source. **(E)** an error of fact or of reference; **(W)** wording that says more or less than what is proven; **(U)** to be updated.

1. **(W) "Every proof and every computation has been checked by a second agent"** (page 1; `main.tex`, line 10), and **"Every theorem, lemma and proposition of the appendices was written by one agent and re-derived by another, with a report; the provenance paragraphs name both"** (page 18; `s9-status.tex`, line 11). Both say more than the paper supports: Section 9.3 says that the written proof of the method behind $\max H_4=\frac{57}{160}$ had no second report; Lemma A.7 is by entry R A.4 not a statement of the sources and had no report before this one; the same will hold for other statements that are new in the paper. Erratum 16 says that the paper does not take this stronger sentence of the overview; these two places do. Suggested: say that every statement has a provenance paragraph that names the report and the sense in which it verifies, and that Section 9 lists what had no second reader.
2. **(U) Remark A.6** (page 30; `aA-descent.tex`, line 147: "[GAP 1] … needs a separate argument") and **Section 9.4, first paragraph** (page 21; `s9-status.tex`, line 54: "we do not know whether the statement holds"; "A check of this point by Verifier 2 … was under way"). The check is done (`verification2/S0-hypothesis-check.md`, sha256 da3dfb30eef1d97012ac32c67efae245a225e6f804f6cd204a240038a8faa0b6): **the node form is false for a node with a half-placed direction**; nodes of levels 4, 5 and 6 are given there with exact values (level 6: a completion with a pair at 4460, every pair-free completion at most $\frac{71255}{16}$). So no "separate argument" can exist for such nodes; a part of the paper that needs a bound on all completions of such a node must prove it otherwise. The sentence "a program of the author … finds the property at each of the nodes" is confirmed by my own count (0 half-placed directions and 0 placed pairs at the nodes of R3, R4, R3′, R4′; same report, Sections 4.1 and 5).
3. **(E) Provenance of Lemma A.5** (page 30; `aA-descent.tex`, line 151): Lemma S0 is verified in **Section 1** ("Item A: the proofs") of `verification2/structure-theorem-check.md`, not in Section 2 (the hypotheses of Corollary S3). The sha256 is right. For part (d) with its hypothesis the report is `S0-hypothesis-check.md`.
4. **(E) Provenance of Theorem A.4** (page 29; `aA-descent.tex`, line 113): `literature/summary.md` is cited as "version 3, 2026-11-18" with sha256 5e0460ea…25e6. The file in the folder is version 4, 1b31cf4e6f1bfc477f2bf09ca776a4c17631ee9e2cd3adad706357a9d6f35993, and entry R A.2 of the list of reformulations names version 4. Sections 3.2 and 4 have these numbers in version 4.
5. **(W) Section 1.3, "Level 6"** (page 4; `s1-intro.tex`, line 42): "a certificate … bounds $H_6$ on all its completions". A certificate tree bounds $H_6$ on the **pair-free** completions of its root (for a node with free labels: on those in which no free label lies in its home block). This is the wording of erratum 27, in the paper's own introduction. In the same paragraph (page 5) "$K_6\le M_6$ always" should be "for every pair-free partition of level 6".
6. **(W) Section 1.3, last paragraph** (page 5; `s1-intro.tex`, line 46): "the certificates at level 6 have 11,439,961 leaves in the main family". The number is the count of the leaves closed by a weight certificate in **all 1,306 trees** of Claim C12 together (six families of roots); these trees have 683 further leaves closed by rule (P) and 217,660 inner nodes (`ladder-trees-check.md`). "The main family" is not defined in the paper.
7. **(U) Section 9.3** (page 19; `s9-status.tex`, line 30): "carries eight caveats". Row 46 has eleven since 18 November: (ix) no agent other than its author has read the source of a tree checker; (x) the hypothesis of Lemma S0; (xi) the designs agent's checker `treecheck2p` is exact only in a range. With (xi), the sentence of Section 9.1 "were read by two separately written checkers" (page 19; line 14) needs the addition that one of the two carries the exactness (`treechk6`; `verification2/checker-W-range.md`, Proposition W) and the other confirms inside a range. Erratum 32 says that the paper quotes the caveats in their present form; this stage does not yet.
8. **(U) Section 9.4, second paragraph** (page 21; `s9-status.tex`, line 56), and the provenance paragraphs of A.15 and A.17 (page 37; `aA-descent.tex`, lines 427, 458). (a) "present version 7" of `d6-light.md`: the file is version 8 by its own change note (erratum 7, confirmed below). (b) For the three cases of Appendix A the sentence "the head of the later version says …" can be replaced by a comparison: Section 6. (c) The list of cases is not complete; the others (the notes behind Theorems D, E, F and R, rule (L), the note on level 7) are outside Appendix A and go into my table of versions.
9. **(W) Section 9.1, "The records"** (page 19; `s9-status.tex`, line 13): "computed by three separately written sets of programs, which agree on every line". For the kinds this is true through two comparisons with the structure agent's column (mine: `runK-row-addenda.md`, Section 1, all 1,107,063 lines; the reductions agent's: row 46), and caveat (vii) on the same page says rightly that the reductions agent's file and mine were not compared with each other. For the exact values I can confirm two computations, the columns of the record and mine, equal on every line (`recorded-sets-check.md`); I know of no third.
10. **(W) Section 9.2, item 2** (page 19; `s9-status.tex`, line 22): "it matters only in that a second generator was used as producer for a sample of 25 roots" does not say what is meant (that no second generator produced the other roots). The number 25 is right (22 + 3; `ladder-trees-check.md`, Section 2).

The other sentences of Section 9 about my reports were compared with the reports and are accurate: caveat (i) on rule G13 (`g13-check.md`: proof verified; the lines of the rule byte-identical in versions 4 to 7.3; own test at 136 nodes with 2 or 3 free vectors; the structure agent's test at real entry nodes described in its Section 4); caveat (ii) (76 manifests, three orbit files byte-identical: `recorded-sets-check.md`); caveat (iv); caveat (v) and the last item of Section 9.3 (`overview-audit.md`: the two inputs not examined, except that the cited reports exist); the parenthesis of caveat (vii); caveat (viii) (my merge byte-identical to the record; 352,761,625 leaves); Section 9.5, item 2 (exhaustive search in $G_6$ for Theorems PP and UV: `universal-nodes-check.md`).

## 6. Versions: what my reports read, and the present texts (the part that concerns Appendix A)

**Compared by me** (`verdiff_A.py`, `verdiff_README.py` and their logs; words, white space aside):

| statement of the paper | my report read | present file | result |
|---|---|---|---|
| A.15 (Lemma 1 of `d6-light.md`, Section 1) | version 4, 32,900 bytes, md5 96060add90e1d02d826aa6477dc448da | 83,830 bytes, sha256 7226b223…2406 (head line "Version 7", by its change note version 8) | **Section 1: 220 words, identical.** Before Section 1 three places differ: the version number, the list of changes, and one added row of the table of contents. |
| A.17 (Lemma L7; `corollary-S9.md`, Section 4) | version 1, 30,253 bytes, sha256 c15084108d078d54… | version 2, 32,907 bytes, sha256 9be1baf6…7dd9 | **Section 4: 310 words, identical** (Lemma L7 with its proof: 108 words). |
| A.5 (a) to (c), A.8, A.9 (L1, L2, L5 of `solvers/README.md`) | the version of 49,638 bytes, md5 f779fc9e… | 127,401 bytes, sha256 412e642e…5462 | **the paragraphs L1, L2, L5 with their proofs (111, 91 and 41 words): identical** (`verdiff_README.log`). |
| A.5 (d) (Lemma S0, addenda Section 4.3) | text version 2 | text version 10, sha256 caefa4d4…a9d6 | statement and proof byte-identical in versions 2, 3, 4, 5, 6, 10 (`S0-hypothesis-check.md`). |
| A.1 to A.3; A.11 to A.14 | `hint-framework.md` md5 bc081a07…; `d6-feasibility.md` md5 ed8856a3… | the same md5 today | unchanged files. |
| A.10 (Lemma O, addenda Section 4.13) | text version 9, with a diff-read of version 10 (`omega-check.md`, Section 8a) | text version 10 | covered by that report. |

So for every statement of Appendix A the text I verified is the present text.

## 7. Errata of the list, as far as they concern this stage or my reports

- **No. 1** (node form of Lemma S0): confirmed; in its present wording ("false as worded for a node with a half-placed direction") it is what I found.
- **No. 5** (`proof-overview.md` cites `level7-inputs.md` as version 6): confirmed; the file in the folder is version 9, sha256 3ebb9bf7…3ead.
- **No. 7** (`d6-light.md` is version 8): confirmed; the file has the md5 275bbeca… that my `shallow-addenda-check.md` read as version 8, with a line diff against version 7.
- **No. 9** (section numbers of [BFG+] in `literature/summary.md`): the paper uses the numbers of version 4. Not compared with the publication by me.
- **No. 12** (`level7-w2.md`, Proposition AV (a): the class depends on the sign $s$): confirmed; `level7-w2-check.md` has the class of $(s,t_0,t_1,\chi)$ throughout.
- **No. 13** (four reports of mine cite `d6-light-check.md` for the rules (F), (D)): **confirmed, the pointer in my reports is wrong.** Theorem 5 (rule (D)) is verified in `shallow-search-check.md` (item 5 of its table, Section 4; on version 6 of `d6-light.md`, carried to versions 7 and 8 by line diffs); rule (F) in `shallow-addenda-check.md` (Proposition A1) and `universal-nodes-check.md`, Section 3.1. No verdict changes. The reports stay as they are.
- **No. 22** (`overview-audit.md`, Section 9, item 3, "No second engine runs in list mode"): confirmed as out of date; it was right on 12 November.
- **No. 26** (`proof-overview.md`, line 155): found by me; confirmed by its author.
- **No. 27** (`designs/ladder-runner-packet.md`, lines 111, 126, 128, 188): confirmed, with the attribution the list now has: the three quoted lines are printed by my driver (`ladder_check.py`, line 109; the same words in `batch_check.py`, line 92). The inexact wording is mine.
- **No. 28** (omissions of wording in two reports of mine): confirmed, as its author.
- Nos. 16 and 32 say what the paper does; this stage does not yet do it (findings 1 and 7).

## 8. Not checked

- Sections 4 to 12 and the other appendices, except the sentences of Section 9 about my reports and Remark 4.1 as a text.
- The publications [BFG+], [Y] and the others; the bibliography was compared with the literature agent's documents only.
- Lemma I and Definition "Names" (Appendix H), on which Definitions 2.4 and 2.9 rely for the invariance of top-blindness and the kinds.
- The file `aA-checks.py` of the source archive was not run; the numbers are from my own script.
- The typesetting was read through the extracted text of the PDF and the sources; I did not compare every formula of the PDF with its source by eye.

## 9. Files

`verification2/paper-stage1-check.zip`: `aA_numbers.py`, `aA_numbers.log` (the numbers of Sections 1 to 3); `verdiff_A.py`, `verdiff_README.py` and their logs (Section 6) with the three old texts they read (`old/d6-light-v4.md`, `old/corollary-S9-v1.md`, `old/solvers-README-49638.md`; documents of their authors, as data); `findpages.py` (the page numbers).
