# patch-Q3: the citations of `verification2/overview-audit.md` in the paper

Sub-agent of the reductions agent, 19 November 2026. Patch: `/home/factory-user/work/hats/audit/patch-Q3.py` (23 replacements, applied to a copy of `/tmp/paper-base3`). Documents read completely for this: `verification2/overview-audit.md` (29,429 bytes, sha256 abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30) and `verification2/overview-audit-note.md` (7,552 bytes, sha256 70134a9b609e4f60a52cd771b7e43520b57c235246a3f91da85a7d9f0ed9fa21), with the files of `verification2/overview-audit-note.zip` (24,960 bytes, sha256 1aa86683ece0f4121fc24b44ac1f6afc12affbb10f00d5626bf3dc4867903c18). All sha256 values in this file were computed by me with `sha256sum` on the copies in the shared folder. Line numbers of the audit are those of the file with that sha256.

## 1. RESULT OF THE CHECK OF THE ELEVEN PLACES

### Findings that the main agent must pass on at once

The note of Verifier 2 says that Section 3 (c) of the audit, cited at the two sentences of Appendix B (stage-3 lines 426 and 557), is the one place with content of the reading kind. I confirm these two. I found five further things that the note does not name. The first is not of the reading kind; it is a citation of the audit for something that the audit does not contain.

1. **Appendix J, stage-3 line 213 of `aJ-computations.tex` (template `checks/aJ-tpl-1.tex`, BASE line 203): the audit does not contain what the paper takes from it.** The sentence is in the subsection on Claim `C:MAX` (the list run at the floor 4740): "Verifier 2 re-evaluated every leaf of the first list run with its own program (`verification2/overview-audit.md`, Section 9)." Section 9 of the audit (line 137) prints an evaluation of the leaves of another run: "Computed by me (exact) on the published run `solvers/runs/d5_tau47397_10_f4736_1_g589_2_list_run1_runner11.zip`", that is the list run at the floor 47397/10 with the level-4 list of the floor 4736, and the same line ends: "Not checked: the floor-4740 run (not published when I wrote this), whether any run is complete, and the engine's code beyond the parts named." The computation is of the kind "computed (exact)" and is printed, but for a run that is not the run of the claim. The source for the run at the floor 4740 is `verification2/list-tests.md`, version 3 (list 3 and the last remark of its section "The lists"), which Appendix B already cites for the same statement. Corrected in the template (replacement 14).
2. **Appendix B, stage-3 line 191 (BASE lines 184 and 192): what the paper takes from the audit is neither a derivation nor a computation.** It is the statement that the audit did not examine the two inputs $\max H_4=\frac{57}{160}$ and $\max H_5\le\frac{17}{48}$. The paper quotes "not examined, except that the cited reports exist". These words are in a cell of the column "Cited proof: exists, and proves the statement as used?" of the table of Section 2 of the audit (line 31, row "Sec. 3 table"), not in Section 6, which the provenance paragraph named. The first half is a statement of what Verifier 2 did not do. The half sentence "except that the cited reports exist" is of the reading kind, in exactly the cells that the note names as not matched. The paper takes no verification from it. Wording made exact (replacements 6 and 7). The same words are in `s9-status.tex`, line 67 (for the main agent).
3. **Appendix A, stage-3 line 113: finding F1 of the audit, cited there next to Section 5, item 1, contains sentences of the reading kind.** What the sentence of the paper takes from the audit is the derivation, which is printed in Section 5, item 1 (line 85). But F1 (line 53) also says "`hint-framework.md` itself never states the affine specialisation, and its Theorem 1 had no second reader" and "What exists: `hint-framework.md` Sec. 6, where the reductions agent checks the literature agent's proof". These restate the cells of row A of the table of Section 2 (line 20). Two neighbouring sentences of the same provenance paragraph state the same two facts in the paper's name, with the source cited directly ("That file does not state the case of the affine instance."; "Before that, the reductions agent had checked the proof of the literature agent (Section 6 of `reductions/hint-framework.md`)."), and `aA-notes.md` (entry R2) and `checks/reformulations-base.md` (entry R A.2) named finding F1 as the source of the first. The report of the first task of Verifier 2 (`subtask_A-D_report.txt` in the zip of the note, item A1.4) has this very content ("The affine instance is not named ... 'Affine' appears only at line 94 ... and line 116"), so this is a case where a sentence of the audit may rest on a quote of a task report. I read both facts in `reductions/hint-framework.md` myself (the word "affine" occurs in lines 94 and 116 only; Sections 1 to 4, lines 15 to 82, state a general instance; Section 6, line 108, is the verdict "Correct" on `literature/summary.md` Sec. 3.2). Both sentences of the paper are true and cite their source; the tex needs no correction for them. The notes and the list of reformulations now cite the file itself (replacements 16 and 22), and the provenance paragraph says that F1 only refers to the derivation (replacement 1).
4. **Appendix A, stage-3 lines 162 and 256: one number is a version record, not a derivation.** "The audit named above read `solvers/README.md` in a version of 49,638 bytes" is from Section 7 of the audit (line 109), its list of the versions read. It is a record of the audit about its own input. The log of the note (`oa_note.log`) shows a command of Verifier 2 itself at 04:41:40 UTC with the description "Hash audited files and check lists", and by item 2 of the note the tasks ran only `find`, `wc`, `ls` and `grep`; so the md5 values of that list cannot come from a task report. The same number is in the two later reports of Verifier 2 that the sentence cites. Wording made exact (replacement 3).
5. **`aB-notes.md`, line 52 (a file next to the paper, not one of the eleven places): reading-kind content of the audit, with a wrong section number.** The note of the writer of Appendix B quotes "No second agent has checked: ..." from "Section 3 (row E.1 and item (b))" of the audit. The row E.1 is in the table of Section 2 (line 24, third column) and item (b) is finding F3 (b) in Section 4 (line 59). Both are of the reading kind. The paper does not follow that sentence (its mark GAP 1 says that it is out of date). Pointer corrected and the kind stated (replacements 18 and 19).

### Table

Verdict words: "printed" means a derivation or a computation whose argument or numbers are on the page of the audit. Stage-3 line numbers are those of the task and of `cited.log` in the zip of the note.

| No. | Place (file; stage-3 line; BASE line; statement) | What the paper takes from the audit | Audit: section and lines | Verdict | Changed by the patch |
|---|---|---|---|---|---|
| 1 | `aA-descent.tex`; 113; 113; provenance of `thm:A:hintgeneral`, `thm:hint` | that Verifier 2 derived Theorem 1 of `hint-framework.md` and its specialisation to the affine instance again, no gap | Section 5, item 1 (line 85); finding F1 (line 53) | mixed: the derivation is printed; F1, cited next to it, also has two sentences of the READING KIND, which the paragraph states in its own name with the source cited (finding 3 above) | replacement 1 (wording); 16, 17, 22 (notes, reformulations) |
| 2 | `aA-descent.tex`; 162; 162; provenance of `lem:pairfree` | the argument of part (c); L1 and (c) derived again; the size of the README version that the audit read | Section 3 (b) (line 39); Section 5, item 2 (line 86); Section 7 (line 109) | derivation printed; plus one version record of Section 7 (not a derivation, not a reading of another document; finding 4 above) | replacements 2 and 3 (wording) |
| 3 | `aA-descent.tex`; 256; 256; provenance of `lem:A:restr`, `lem:A:L2`, `lem:L5` | L2 and L5 derived again | Section 5, item 3 (line 87) | derivation printed | none |
| 4 | `aA-descent.tex`; 381; 381; provenance of `lem:A:F3`, `thm:inherit`, `thm:descent`, `cor:descent` | (F3), Theorems 1, 2, Corollary 3 derived again | Section 5, item 4 (line 88); Section 3 (a) (line 37) | derivation printed (Section 5, item 4); Section 3 (a), named next to it, is a computation, printed, of other content | replacement 4 (wording) |
| 5 | `aA-descent.tex`; 438; 438; provenance of `lem:count6` | the integer form of $\frac{589}2\le\Gamma_{10}$ | Section 3 (a) (line 37) | computation printed (recomputed by me, equal) | replacement 5 (wording) |
| 6 | `aB-inputs.tex`; 191; 192 (with the item of line 184); provenance of `comp:H4` | that the audit did not examine the inputs $\max H_4$ and $\max H_5\le\frac{17}{48}$ | Section 2, table, row "Sec. 3 table" (line 31); Section 6 (line 103) | NOT a derivation or computation: a statement of "not checked"; its half sentence "except that the cited reports exist" is of the READING KIND (finding 2 above) | replacements 6 and 7 |
| 7 | `aB-inputs.tex`; 426; 432; provenance of `comp:d4list` | nothing that is attributed; the audit is listed among the reports (what the claim of a builder is; which arguments and checks exist) | Section 3 (c), first item (line 47); finding F3 (lines 57 to 62) | READING KIND (as the note says) | replacements 8 and 9: marked, sources cited directly with lines, awaiting Verifier 2's reading at stage 4 |
| 8 | `aB-inputs.tex`; 557; 564; provenance of `comp:H5`, part (A) | the count of 291 root lines with the mark of the root assertion (quoted in the text, BASE line 555); the equality of the source hash; the options | Section 3 (c), third item (line 49) | mixed: the count is a computation, printed (counted again by me: 291 of 291); the sentence on the source hashes and the options is of the READING KIND (as the note says) | replacements 10 and 11: marked, hash equality computed for the appendix, awaiting Verifier 2's reading at stage 4 |
| 9 | `aB-inputs.tex`; 609; 618; provenance of `prop:B:Eprime`, `comp:MAX` | Corollary E$'$ re-derived ("correct as stated [proven, given its hypotheses]; no gap"); that $M$ is attained by partitions that Verifier 2 evaluated (text, BASE line 600); item 3 of Section 9 cited as out of date (text, BASE line 612, mark GAP 3) | Section 9 (lines 129, 137, 135) | derivation printed; computation printed; one sentence on the state of the project (item 3), which the paper cites only to say that it is out of date. Section 9 was written at 05:40 UTC, after the tasks | replacement 12 (wording: the audit re-derived the corollary of version 4 of the overview) |
| 10 | `aB-inputs.tex`; 667; 679; table of files | a row of the table (size, sha256) | none | listing only | replacement 13: row of the note added |
| 11 | `aC-search.tex`; 262; 262; provenance of `lem:C:pen1`, `thm:C:pen` | Lemma 1 and Theorem 1 of `structure/pruning-bounds.md` re-derived | Section 5, item 6 (line 90); table of Section 2, row E.3, fourth column (line 27) | derivation printed | none |
| 12 | Appendix J: `aJ-computations.tex` 213; `checks/aJ-tpl-1.tex` 203; paragraph "Second runs and checkers" of the subsection on Claim `C:MAX` | that Verifier 2 evaluated every leaf of the first list run (floor 4740) again | Section 9 (line 137) | a computation, printed, but of ANOTHER RUN (floor 47397/10); the audit says of the floor-4740 run "Not checked" (finding 1 above) | replacement 14: source corrected to `verification2/list-tests.md`, and what Section 9 has is stated |

Places of the reading kind: (i) `aB-inputs.tex`, stage-3 line 426 (BASE 432), Section 3 (c), first item, and finding F3 of the audit; (ii) `aB-inputs.tex`, stage-3 line 557 (BASE 564), the sentence of Section 3 (c), third item, on the source hashes and the options. These are the two that the note names. Not named by the note: (iii) `aB-inputs.tex`, stage-3 line 191 (BASE 184 and 192): the half sentence "except that the cited reports exist", a cell of the table of Section 2, inside a statement of what the audit did not check; (iv) `aA-descent.tex`, line 113, through finding F1 (two sentences of the reading kind inside F1; the paper states both with the source cited directly; `aA-notes.md` R2 and R A.2 of the list of reformulations named F1 as the source of one of them); (v) `aB-notes.md`, line 52 (row E.1 of the table of Section 2 and finding F3 (b), quoted for a sentence that the paper does not follow). In addition, one citation that is wrong and not of the reading kind: Appendix J, stage-3 line 213 (the audit's computation is of another run).

### Details for each place

Words of the audit that decide the kind (line 5): "**Re-derived**: I wrote the argument out myself from the statement, in this audit or in my two earlier reports. **Read**: I read the cited text and checked that it says what the overview says it does. **Computed (exact)**: by my own code in exact rational or integer arithmetic. Anything else is marked as not checked."

**Place 1 (`aA-descent.tex`, line 113).** Paper: "Verified: `verification2/overview-audit.md`, Section 5, item 1, and finding F1 of its Section 4, sha256 ...: Verifier 2 derived Theorem 1 and its specialisation to the affine instance again and reports no gap. Before that, the reductions agent had checked the proof of the literature agent (Section 6 of `reductions/hint-framework.md`)." Earlier in the paragraph: "That file does not state the case of the affine instance." Audit, line 85: "1. **Hint lemma, general form** (`hint-framework.md` Theorem 1; not previously checked by a second agent). Given $J=j$ the bits $X_i=M_{R_i,j}$ are i.i.d. with mean $\sum_r\rho_rM_{rj}=\frac12$, so $X\sim\lambda$ independently of $J$ ... Affine instance: rows uniform on $\mathbb F_2^d$, columns uniform on the $n$ labels, balance because $a\ne0$; $\Phi_I(P)=H_d(P)$ and the set of partitions is finite. Proven, no gap." (the argument is on the page). Audit, line 53 (F1): "What exists: `hint-framework.md` Sec. 6, where the reductions agent checks the literature agent's proof of the uniform matrix-hint lemma (`summary.md` Sec. 3.2) ... `hint-framework.md` itself never states the affine specialisation, and its Theorem 1 had no second reader. I re-derived both (Section 5, item 1)." Verdict: the derivation is printed; the other sentences of F1 are of the reading kind. Checked by me in the source: see finding 3.

**Place 2 (`aA-descent.tex`, line 162).** Paper: "The argument for (c) is that of Section 3(b) of `verification2/overview-audit.md`. Verified: L1 in `structure/verification-solvers.md`, Section 1 (row L1) and Section 3, by the structure agent, sha256 ...; L1 and (c) by Verifier 2 in `verification2/overview-audit.md`, Sections 3(b) and 5, item 2, sha256 ...". And: "The audit named above read `solvers/README.md` in a version of 49,638 bytes; by a comparison of Verifier 2 the paragraphs L1, L2 and L5 with their proofs are identical in the present file (`verification2/paper-stage1-check.md`, Section 6; the table of versions, Section 4)." Audit, line 39: "**(b) Pair-freeness. Discharged [proven, immediate].** An element of $G_d$ maps the two labels of a direction to the two labels of one direction ..., so a block contains a pair after the map iff it did before. The blocks of $P|_T$ are subsets of blocks of $P$, so $P|_T$ is pair-free if $P$ is." Line 86: "2. **L1.** A pair in a block with bit $z$ adds $z$ to every row. After the move it adds ..., and $\mathbb E\max\ge\max\mathbb E$ gives at least $\mu_z+\frac12$ for each $z$ ...". Line 109: "`solvers/README.md` 49,638 bytes (`f779fc9e…`)". Verdict: derivations printed; the byte count is a version record. The pointer to the structure agent's report is cited by the paper directly; I looked it up: `structure/verification-solvers.md`, line 14 ("| L1 pair-free | correct | Jensen in the two new signs. ...") and line 58 (Section 3, "L1 and nodes"). The number 49,638 is also in `verification2/paper-stage1-check.md`, line 115 (Section 6), and `verification2/version-coverage.md`, version 3, line 94 (Section 4).

**Place 3 (`aA-descent.tex`, line 256).** Paper: "Verified: `literature/verification-structure.md`, Section 1, by the literature agent, sha256 ...; L2 and L5 derived again by Verifier 2 in `verification2/overview-audit.md`, Section 5, item 3, sha256 .... For the version of `solvers/README.md` that the audit read, and its comparison with the present file, see the provenance of Lemma `lem:pairfree`." Audit, line 87: "3. **L2, L5.** $g_T(x)=\frac12(\hat f(x)+\hat f(x+t))$ for $T=t^\perp$; $\sum_Tg_T=(2^{d-1}-1)\hat f$; ... Summing: ..., which is L5 after the unit conversion ($\hat f$ constant is trivial)." Verdict: derivation printed. No change. Pointer looked up: `literature/verification-structure.md`, Section 1 from line 36, verdict "correct" in line 19, the constant case in line 51.

**Place 4 (`aA-descent.tex`, line 381).** Paper: "Verified: `structure/verification-reductions.md`, Part 2, by the structure agent, sha256 ...; derived again by Verifier 2 in `verification2/overview-audit.md`, Sections 3(a) and 5, item 4, sha256 .... Verifier 2 states in `verification2/omega-check.md`, Section 1, that the file with the sha256 given here is the one of its audit." Audit, line 88: "4. **(F3), Theorems 1 and 2, Corollaries 3 and 4** of `d6-feasibility.md`: $g_{W\cap T}$ is an average of two translates of $g_W$, so $\mathrm{osc}_W\ge\mathrm{osc}_{W\cap T}$; the trace of the keep pattern on $T$ has the law of the keep pattern of $P|_T$; hence $\omega_d(P)\ge\omega_{d-1}(P|_T)$. Theorem 2 is L5 plus Theorem 1 for each $T$. Corollary 3 by induction from $D$ down to $e$ along restrictions of a pair-free maximiser. ..." Line 37 (Section 3 (a)): "**(a) $\frac{589}2\le\Gamma_{10}$. Discharged [computed (exact)].**" Verdict: derivation printed in Section 5, item 4. Section 3 (a) is not a derivation of these statements; the paper said "derived again ... Sections 3(a) and 5, item 4". Pointers looked up: `structure/verification-reductions.md`, Part 2 from line 49, rows (F3), Thm 1, Thm 2, Cor 3 in lines 69 to 74; `verification2/omega-check.md`, line 33 (Section 1): "`reductions/d6-feasibility.md` (Section 1 and Theorem 1; 32,744 bytes, unchanged since my overview audit) | 0fbe0ac2...".

**Place 5 (`aA-descent.tex`, line 438).** Paper: "The integer form of $\frac{589}2\le\Gamma_{10}$ is in `verification2/overview-audit.md`, Section 3(a)." Audit, line 37: "$\Gamma_{10}=\frac{1532050112}{5201031}=294.5666$. Cross-multiplied: $589\cdot5201031=3{,}063{,}407{,}259<3{,}064{,}100{,}224=2\cdot1532050112$. Also $\frac{589}2>\Gamma_9$, so $D\ge10$ is needed". Verdict: computation printed. Recomputed by me with exact fractions: $\Gamma_6=\frac{832}3$, $\Gamma_7=\frac{110624}{381}$, $\Gamma_8=\frac{1901440}{6477}$, $\Gamma_9=\frac{139183072}{472821}$, $\Gamma_{10}=\frac{1532050112}{5201031}$; the two products are 3063407259 and 3064100224; $\frac{589}2>\Gamma_9$.

**Place 6 (`aB-inputs.tex`, BASE lines 184 and 192).** Paper, line 192: "Reports: `structure/verification-solvers.md`, Sections 1 and 4; `verification2/d4list-source-check.md`, Sections 2, 3 and 5.3; `verification2/overview-audit.md` (sha256 abdb089f...ce30), Section 6." Paper, line 184: "Verifier 2's audit of the chain says of this input and of Computation `comp:H5`: ``not examined, except that the cited reports exist''. Its verdicts on the theorems that use them are given the two values." (The summary of the section on `comp:H5`, BASE line 559, says the same without the quotation.) Audit, line 31: "| Sec. 3 table | Rows $\frac{83}{224}$, $\frac{81}{224}$, $\frac{57}{160}$, $\frac{17}{48}$: not examined, except that the cited reports exist. | | Row $\frac{9557}{26880}$ recomputed. | F6 for the row "$\tau<4760$" |". Line 103 (Section 6, "Not confirmed, not checked"): "The rows $\frac{83}{224}$, $\frac{81}{224}$, $\frac{57}{160}$ and $\frac{17}{48}$ of the overview's Section 3 and `literature/audit-17-48.md`." Verdict: see finding 2.

**Place 7 (`aB-inputs.tex`, BASE line 432).** Paper: "Reports: `verification2/d4list-source-check.md`, version 3 (Verifier 2), ...; `structure/verification-solvers.md`, Sections 1, 3 and 4 (structure agent); `verification2/overview-audit.md`, Section 3 (c) and finding F3; ...". No sentence of the section attributes a fact to the audit. Audit, line 47: "The builder's claim, "up to $G_4$, every pair-free partition with $13440H_4>f$ (strict)", is exactly (ii), and (i) follows for $\tau\ge f$." Lines 57 to 62 (F3): "(a) ... that section contains the claim and the justification of each rule, not an assembled proof. The assembly is the row "Completeness of `d4search`: correct given R1–R7" in `verification-solvers.md` Sec. 1. ... (b) No second agent has checked: ... (c) "Agree file against file": documented for the floors 4750 and 4740 ... (d) ... the listed solvers' run at $\tau=4760$ used the floor-4750 list ... (e) A fourth list is now in use ...". Verdict: READING KIND, all of it (statements of what other documents say and which checks exist). The section of the paper states the corresponding facts from the documents themselves; I read them there on 19 November 2026: `solvers/README.md`, line 48 ("Claim of a full run with floor f: the output contains, up to G_4, every PAIR-FREE partition P with 13440 H_4(P) > f (strict), each with its exact value."); `literature/d4-lists.md`, lines 7 and 8 (the set $\mathcal L_F$ of all partitions above the floor), lines 143 to 145 (the theorem), line 395 ("The lists contain every partition above the floor, pair-free or not."); `structure/verification-solvers.md`, line 30 ("| Completeness of `d4search` | correct given R1–R7 | ..."), line 61 ("What I did not check in this first pass: the $d=3$ table program beyond its stated results; `d4canon.cpp`, `d3orbits.cpp`; the shard bookkeeping scripts."), line 65 ("Checked: Sections 2 and 3 of the file as published on 2026-11-12 (proofs only; I did not read `d4list.cpp`)."). For item (d) of F3: the meta file of the run archive has the command line with `data/d4_f4750_orbits.txt 4760 1 4750 1` (read by me), which agrees with what the paper says of run (A).

**Place 8 (`aB-inputs.tex`, BASE line 564, with the text of line 555).** Paper, line 564: "(A): run `solvers/runs/d5_tau4760_f4750_g224.zip` (sha256 8e13a83b...16c3; source of the engine sha256 17125d94...0921, list sha256 f7e39288...7227, by the file of the run) and its repetition ...; engine `solvers/solvers-code-v3.zip` (sha256 7de8aea2...46fa); `structure/verification-solvers.md`, Section 5; `verification2/overview-audit.md`, Section 3 (c)." Paper, line 555: "Verifier 2 saw in the archive of the run 291 root lines, all with the mark that the assertion of the root was passed: ``computed, by counting log lines; I did not rerun the runs''." and, of the structure agent's verdict, "the options of this run". Audit, line 49: "Seen in the archives of $\tau=4760$ ($\Gamma=224$, v3), $\tau=4750$ and $\tau=4743$ (v4): 291, 1,972 and 3,913 root lines, all with `F1=ok` [computed, by counting log lines; I did not rerun the runs]. The source hashes in these archives equal the hashes of the sources checked in `verification-solvers.md` Sections 5 and 6; the options are `pen=32 directf=8` with `gamma=589/2` (or 224), the options of the verdicts." Verdict: mixed. The count is a computation with its result printed. The second sentence is a comparison of what files and a report say (READING KIND). Both checked by me from the sources on 19 November 2026 (all three archives, although the paper uses the first only): source hash in the meta files 17125d94c0281682457b0be71f1e38699e33c102f8fd3505e18ed555cf810921 (run at 4760) and 374bc5c72ded553f95cae4c7277e83e31de3917e2acc88c998eeb110ffff2a9e (runs at 4750 and 4743); `sha256sum` of `src/d5glue.cpp` in `solvers/solvers-code-v3.zip` and in `solvers/solvers-code-v4.zip` gives these two values; `structure/verification-solvers.md` names them in line 80 (Section 5) and line 135 (Section 6). Root lines with `F1=ok`: 291 of 291, 1,972 of 1,972, 3,913 of 3,913 (and the same in the second copy of each run). Options in the meta files: `pen=32 directf=8` (4760; `gamma=224/1` in the log head), `pen=32 directf=8 gamma=589/2` (4750, 4743). One difference of wording that the audit itself notes in its finding F7: the verdict line of Section 5 of the structure agent's report (line 82) writes `pen=R`; its head (line 3) and Section 6 (line 137) write `pen=32`.

**Place 9 (`aB-inputs.tex`, BASE line 618, with the text of lines 600 and 612).** Paper, line 618: "Corollary E$'$: `reductions/proof-overview.md`, link E; re-derived in `verification2/overview-audit.md`, Section 9, and by the structure agent in `structure/verification-solvers.md`, Section 7 (``Consequence'')." Line 600: "Verifier 2 re-derived Proposition `prop:B:Eprime`: ``correct as stated [proven, given its hypotheses]; no gap''. It adds that $M$ is attained by partitions that it evaluated itself, so that the lower bound for the maximum does not depend on any run." Audit, line 129: "**Verdict: Corollary E′ is correct as stated [proven, given its hypotheses]; no gap.** Re-derived: $K_5$ is $G_5$-invariant; a pair-free $Q$ with $K_5(Q)>f$ is equivalent to a recorded leaf, so $K_5(Q)\le M$; a pair-free $Q$ with $K_5(Q)\le f$ has $K_5(Q)<M$; a recorded leaf attains $M$." Line 137: "**Computed by me (exact)** ... $M$ is attained by partitions I evaluated myself; the lower bound $\max K_5\ge M$ is therefore independent of any run." Line 127: the audit checked version 4 of the overview (30,625 bytes). Verdict: derivation printed, computation printed. The audit re-derived the corollary in the form of the overview (for a list run); the proposition of the paper is its reformulation B.10; the four steps are the same.

**Place 10 (file table of `aB-inputs.tex`).** A row with the size and the sha256 of the audit; both equal my values. The row of the note is added after it.

**Place 11 (`aC-search.tex`, line 262).** Paper: "Second-agent checks: Verifier 2 re-derived Lemma 1 and Theorem 1 (`verification2/overview-audit.md`, Section 5, item 6) and, in its report on rule G13, ...". Audit, line 90: "6. **Penalty bound** (`pruning-bounds.md` Lemma 1 and Theorem 1). At fixed $x$, with $A^-$ the active directions whose sign disagrees with $\chi_a(x)$: the value is $P^*_z-\mathrm{gap}_z(x)+|A|-2|A^-|$ and $\sum_Ac_a(z,s_a)\le\mathrm{gap}_z(x)+2|A^-|$ by (F), $c\ge0$ and $c\le2$. Expectation placement by placement; ..." Verdict: derivation printed. No change. For information: `structure/pruning-bounds.md` has today the md5 a978dbd5f2f1cf4f683d8a089a4dc5c0, and Section 7 of the audit names `a978dbd5…` for the version that it read.

**Place 12 (Appendix J).** See finding 1. `verification2/list-tests.md`, version 3 (sha256 20bffc53943c90c2476cef40b511930a245ad0efea23028d0cf6d5620756d582): line 29 (list 3 is `d5list_tau4740_1_f4740_run1_runner3`, floor 4740), line 43 ("leaves of the run: distinct partitions; not equivalent to a list line; list lines hit by no leaf": "95,541; **0**; 0" for list 3), line 56 ("The leaves of the runs were also re-evaluated one by one against the engine's values (reported to the orchestrator earlier: 0 value mismatches, all pair-free, largest $K_5=\frac{2351283}{496}$ in every run, including the threshold run at $\tau=\frac{2351283}{496}$)."). The remark of line 56 does not say which runs it covers and prints no table; the new sentence quotes it and says that it is a remark.

**The further occurrences in BASE** (search for `overview-audit` in all files, and for "audit of the overview", "audit of the chain", "audit of the project's overview" in the `.tex` files):

- `aA-notes.md`, lines 23 (table row), 37 (R2: finding F1 named as the source of a reading-kind sentence; corrected), 38 (R3: "The argument of (c) ... is that of `overview-audit.md`, Section 3(b)": derivation printed), 50 (list "Versions": the version record of Section 7, with md5 values; I computed the md5 of the five present files again and they are the values of Section 7), 70 (the same check).
- `aB-notes.md`, lines 34 (B.10: "re-derived in `verification2/overview-audit.md` Sec. 9": derivation printed), 52 (finding 5 above), 65 (GAP 3: a literal quotation of Section 9, item 3, line 135, cited as out of date), 168 (table row).
- `checks/reformulations-base.md`, line 43 (R A.2: Section 5, item 1, and finding F1; corrected as `aA-notes.md` R2).
- `checks/source-errata.src.md` and `source-errata.md`, no. 22 (line 32): Section 9, item 3, "One engine. No second engine runs in list mode.", listed as out of date. The quotation is literal (line 135). Not edited.
- `aJ-docs.tex`, line 59 and `checks/paper_sources.txt`, line 54: table rows.
- `aG-notes.md`, line 39; `reviews/aC-review.md`, line 224; `outline.md`, lines 41, 42, 162; `reformulations.md`, line 43; `artifacts.sha256`, line 683; `s9-status.tex`, lines 67, 98, 142; `s7-claims.tex`, lines 16 and 21: see part 3.
- `s11-credit.tex`: no occurrence (the word "audited" in its line 8 is about the outside repository).
## 2. The replacements of the patch, in order

### 1. `aA-descent.tex`: provenance paragraph of Theorems thm:A:hintgeneral and thm:hint (BASE line 113, stage-3 line 113)

Old:

````
Verified: \file{verification2/overview-audit.md}, Section 5, item 1, and finding F1 of its Section 4, sha256
````

New:

````
Verified: \file{verification2/overview-audit.md}, Section 5, item 1, a derivation that is printed there (finding F1 of its Section 4 refers to it), sha256
````

Source of the new facts: Audit, Section 5, item 1 (line 85, the argument, ending "Proven, no gap."); finding F1 (line 53: "I re-derived both (Section 5, item 1)"). Read by me on 19 November 2026.

### 2. `aA-descent.tex`: provenance paragraph of Lemma lem:pairfree (BASE line 162, stage-3 line 162), sentence "Verified: ..."

Old:

````
L1 and (c) by Verifier 2 in \file{verification2/overview-audit.md}, Sections 3(b) and 5, item 2,
````

New:

````
L1 and (c) derived again by Verifier 2 in \file{verification2/overview-audit.md}, Sections 3(b) and 5, item 2, where the arguments are printed,
````

Source of the new facts: Audit, Section 3 (b) (line 39, "Discharged [proven, immediate]" with the argument) and Section 5, item 2 (line 86).

### 3. `aA-descent.tex`: the same paragraph (BASE line 162), sentence on the version of solvers/README.md

Old:

````
The audit named above read \file{solvers/README.md} in a version of 49,638 bytes;
````

New:

````
By the list of versions in its Section 7, the audit named above read \file{solvers/README.md} in a version of 49,638 bytes;
````

Source of the new facts: Audit, Section 7 (line 109: "`solvers/README.md` 49,638 bytes (`f779fc9e...`)"). The same number is in `verification2/paper-stage1-check.md`, Section 6 (line 115), and `verification2/version-coverage.md`, version 3, Section 4 (line 94), which the sentence already cites.

### 4. `aA-descent.tex`: provenance paragraph of Lemma lem:A:F3, Theorems thm:inherit, thm:descent, Corollary cor:descent (BASE line 381, stage-3 line 381)

Old:

````
derived again by Verifier 2 in \file{verification2/overview-audit.md}, Sections 3(a) and 5, item 4,
````

New:

````
derived again by Verifier 2 in \file{verification2/overview-audit.md}, Section 5, item 4, where the argument is printed (its Section 3(a) is an exact computation of the constants $\Gamma_6$ to $\Gamma_{10}$, not a derivation of these statements),
````

Source of the new facts: Audit, Section 5, item 4 (line 88: (F3), Theorems 1 and 2, Corollaries 3 and 4 with the argument); Section 3 (a) (line 37: "Discharged [computed (exact)]", the values of Gamma_6 to Gamma_10).

### 5. `aA-descent.tex`: provenance paragraph of Lemma lem:count6 (BASE line 438, stage-3 line 438), last sentence

Old:

````
The integer form of $\frac{589}2\le\Gamma_{10}$ is in \file{verification2/overview-audit.md}, Section 3(a).
````

New:

````
The integer form of $\frac{589}2\le\Gamma_{10}$ is computed in \file{verification2/overview-audit.md}, Section 3(a), where the two products are printed.
````

Source of the new facts: Audit, Section 3 (a), line 37: "589*5201031 = 3,063,407,259 < 3,064,100,224 = 2*1532050112". Recomputed by me on 19 November 2026 with exact fractions: Gamma_10 = 1532050112/5201031 and the two products are as printed.

### 6. `aB-inputs.tex`: Section on Computation comp:H4, list "Not covered", last item (BASE line 184; belongs to the provenance of stage-3 line 191)

Old:

````
says of this input and of Computation~\ref{comp:H5}: ``not examined, except that the cited reports exist''. Its verdicts on the theorems that use them are given the two values.
````

New:

````
did not examine this input or Computation~\ref{comp:H5}: the table of its Section 2 says ``not examined, except that the cited reports exist'', and its Section 6 lists both among the things that it did not check. Its verdicts on the theorems that use them are given the two values. This paper takes no verification of the two inputs from that audit; the reports on them are cited in this appendix directly.
````

Source of the new facts: Audit, Section 2, table, row "Sec. 3 table" (line 31: "Rows 83/224, 81/224, 57/160, 17/48: not examined, except that the cited reports exist."); Section 6 (line 103: "The rows 83/224, 81/224, 57/160 and 17/48 of the overview's Section 3 and `literature/audit-17-48.md`.", under the heading "Not confirmed, not checked").

### 7. `aB-inputs.tex`: provenance paragraph of Computation comp:H4 (BASE line 192, stage-3 line 191)

Old:

````
\file{verification2/overview-audit.md} (sha256 \sha{abdb089f\ldots ce30}), Section 6.
````

New:

````
\file{verification2/overview-audit.md} (sha256 \sha{abdb089f\ldots ce30}), Section 2 (the table, row ``Sec. 3 table'', with the words quoted above) and Section 6 (what it did not check).
````

Source of the new facts: As the entry before. The quotation of the paper is in the table of Section 2 (line 31), not in Section 6.

### 8. `aB-inputs.tex`: provenance paragraph of Computation comp:d4list (BASE line 432, stage-3 line 426), list "Reports"

Old:

````
\file{verification2/overview-audit.md}, Section 3 (c) and finding F3;
````

New:

````
\file{verification2/overview-audit.md}, Section 3 (c), first item, and finding F3 (of the kind ``read''; see the end of this paragraph);
````

Source of the new facts: Audit, Section 3 (c), first item (line 47), and finding F3 (lines 57 to 62).

### 9. `aB-inputs.tex`: the same paragraph (BASE line 432), new sentences after its last sentence

Old:

````
which the files have and which no proof of this paper uses.
````

New:

````
which the files have and which no proof of this paper uses. On the audit of Verifier 2 named among the reports: its Section 3 (c), first item, says what the claim of a list builder is, and its finding F3 says where the completeness arguments of the two builders are written, which parts no second agent has checked, and which lists were compared and used. These are statements of what other documents say, of the kind that the audit calls ``read''. By the note of Verifier 2 of 19 November 2026 (\file{verification2/overview-audit-note.md}, sha256 \sha{70134a9b\ldots fa21}, items 4 and 5) this part of the audit was not matched against Verifier 2's own readings, and Verifier 2 will read it against the sources when it checks this appendix. This section cites the audit for no fact. Read for this appendix on 19 November 2026 in the documents themselves: the claim of the second builder is the sentence that begins ``Claim of a full run with floor f'' in \file{solvers/README.md}, Section 3 (line 48); the claim of the first builder is the theorem of \file{literature/d4-lists.md}, Section 3 (lines 143 to 145), for the set of all partitions above the floor that its Section 1 defines (lines 7 and 8), and its Section 5 (line 395) says that its lists contain the partitions with a pair; the statements of the structure agent that this section quotes are in \file{structure/verification-solvers.md}, Section 1 (line 30, the row on the completeness of \texttt{d4search}), Section 3 (line 61, what it did not check) and Section 4 (line 65, ``proofs only'').
````

Source of the new facts: Note of Verifier 2: `verification2/overview-audit-note.md`, sha256 70134a9b609e4f60a52cd771b7e43520b57c235246a3f91da85a7d9f0ed9fa21 (computed by me), items 4 and 5. Lines read by me on 19 November 2026: `solvers/README.md` (sha256 412e642e...5462) line 48; `literature/d4-lists.md` (sha256 022c6ce0...cdc2) lines 7 to 11, 143 to 145, 395; `structure/verification-solvers.md` (sha256 6452b4df...5f36) lines 30, 61, 65. The three quotations of that report in the section ("correct given"; the list of what it did not check; "proofs only; I did not read `d4list.cpp`") are literal in these lines.

### 10. `aB-inputs.tex`: provenance paragraph of Computation comp:H5 (BASE line 564, stage-3 line 557), part (A)

Old:

````
\file{verification2/overview-audit.md}, Section 3 (c). (C):
````

New:

````
\file{verification2/overview-audit.md}, Section 3 (c), third item (the count of the root lines is computed there; its sentence on the source hash and the options is of the kind ``read''; see the end of this paragraph), and, for the statement that the audit did not examine this input, its Section 6. (C):
````

Source of the new facts: Audit, Section 3 (c), third item (line 49); Section 6 (line 103).

### 11. `aB-inputs.tex`: the same paragraph (BASE line 564), new sentences after its last sentence

Old:

````
with the three inputs of its Section 5.1 as the hypotheses (I1), (I2), (I3).
````

New:

````
with the three inputs of its Section 5.1 as the hypotheses (I1), (I2), (I3). On the audit of Verifier 2 named under (A): the count of 291 root lines is a computation whose result is printed in its Section 3 (c). The same item says that the source hash in the archive of the run equals the hash of the source that the structure agent checked, and that the options of the run are those of the verdict. That sentence is of the kind that the audit calls ``read''. By the note of Verifier 2 of 19 November 2026 (\file{verification2/overview-audit-note.md}, items 4 and 5) it was not matched against Verifier 2's own readings, and Verifier 2 will read it against the sources when it checks this appendix. Computed for this appendix on 19 November 2026, with \texttt{sha256sum} and by reading the files: the file \file{shard_0.meta} in the archive of the run has the line \texttt{source\_sha256=} with the value \sha{17125d94\ldots0921}; the file \file{src/d5glue.cpp} in \file{solvers/solvers-code-v3.zip} has this sha256; and \file{structure/verification-solvers.md}, Section 5 (line 80), names this value for the source of version 3 that it checked. The command line in \file{shard_0.meta} has the options \texttt{pen=32 directf=8}, and the first line of \file{shard_0.log} has \texttt{gamma=224/1}; the head of the structure agent's report (line 3) states its verdict on version 3 for these options, and the verdict line of its Section 5 (line 82) writes \texttt{pen=R} in the place of \texttt{pen=32}. Counted for this appendix on the same day: \file{shard_0.log} has 291 lines that begin with \texttt{root}, with the indices 0 to 290, and each of them has \texttt{F1=ok}.
````

Source of the new facts: Computed by me on 19 November 2026. Archive `solvers/runs/d5_tau4760_f4750_g224.zip`, sha256 8e13a83b27e6f2328ff3a8fc7b544d9bf1079ab24ded0c91400493cc3d6016c3; its member `d5_tau4760_1_f4750_1/shard_0.meta` has `source_sha256=17125d94c0281682457b0be71f1e38699e33c102f8fd3505e18ed555cf810921`, `list_sha256=f7e39288054d1e5809979ad219ec603e344f6bcd87a438b57d7a39b541c97227`, `command=./bin/d5glue data/d4_f4750_orbits.txt 4760 1 4750 1 out5/d5_tau4760_1_f4750_1/shard_0 shard=0/1 pen=32 directf=8`. `sha256sum` of `solvers-code-v3/src/d5glue.cpp` in `solvers/solvers-code-v3.zip` (zip sha256 7de8aea2c79ae10cf21e83a86895b13ce404eb7a75ed0d0a9db6456c9d8946fa): 17125d94c0281682457b0be71f1e38699e33c102f8fd3505e18ed555cf810921. `structure/verification-solvers.md` line 80: "(`src/d5glue.cpp`, sha256 `17125d94c0281682457b0be71f1e38699e33c102f8fd3505e18ed555cf810921`, 851 lines)"; line 3: "v3 passed for the options `pen=32 directf=8` with `gamma=224` and `gamma=589/2`"; line 82: "Verdict: passed for the options `pen=R`, `directf=8`, with `gamma=224` and with `gamma=589/2`." First line of `shard_0.log`: "d5glue tau=4760/1 floor=4750/1 list=data/d4_f4750_orbits.txt orbits=1972 roots=291 shard=0/1 gamma=224/1 pen=32 ...". Count: `grep -c '^root '` gives 291, all 291 contain ` F1=ok `, indices 0 to 290. Note of Verifier 2 as above.

### 12. `aB-inputs.tex`: provenance paragraph of Proposition prop:B:Eprime and Computation comp:MAX (BASE line 618, stage-3 line 609)

Old:

````
re-derived in \file{verification2/overview-audit.md}, Section 9, and by the structure agent
````

New:

````
re-derived in \file{verification2/overview-audit.md}, Section 9 (for the corollary as version 4 of the overview states it; the argument is printed there), and by the structure agent
````

Source of the new facts: Audit, Section 9, lines 127 and 129: "Checked on 2026-11-12, 05:40 UTC: `reductions/proof-overview.md` version 4 (30,625 bytes ...)"; "Verdict: Corollary E' is correct as stated [proven, given its hypotheses]; no gap. Re-derived: ...".

### 13. `aB-inputs.tex`: table of files of Section sec:B:files (BASE line 679, stage-3 line 667)

Old:

````
\path{verification2/overview-audit.md} & 29{,}429 & \texttt{abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30}\\
````

New:

````
\path{verification2/overview-audit.md} & 29{,}429 & \texttt{abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30}\\
\path{verification2/overview-audit-note.md} (19 November 2026) & 7{,}552 & \texttt{70134a9b609e4f60a52cd771b7e43520b57c235246a3f91da85a7d9f0ed9fa21}\\
````

Source of the new facts: `sha256sum` and `wc -c` on the copy in the shared folder, 19 November 2026: 7,552 bytes, sha256 70134a9b609e4f60a52cd771b7e43520b57c235246a3f91da85a7d9f0ed9fa21.

### 14. `checks/aJ-tpl-1.tex`: paragraph "Second runs and checkers" of the subsection on Claim C:MAX (BASE line 203; aJ-computations.tex stage-3 line 213)

Old:

````
Verifier 2 re-evaluated every leaf of the first list run with its own program (\path{verification2/overview-audit.md}, Section 9).
````

New:

````
Verifier 2 evaluated the leaves of the first list run again with its own programs (\path{verification2/list-tests.md}, version 3, section ``The lists'': the 95{,}541 different leaves of that run are each equivalent to a line of its orbit list, and by the last remark of the section the leaves of the runs ``were also re-evaluated one by one against the engine's values'', with ``0 value mismatches''). The evaluation of leaves that is printed in \path{verification2/overview-audit.md}, Section 9, is of another list run, the one at the floor $\frac{47397}{10}$ with the level-4 list of the floor 4736 (141{,}914 leaf lines, 0 mismatches); of the run at the floor 4740 that section says that it was not checked there, because the run was not yet published.
````

Source of the new facts: `verification2/list-tests.md`, version 3 (sha256 20bffc53943c90c2476cef40b511930a245ad0efea23028d0cf6d5620756d582, computed by me), section "The lists": table, column "list 3" (floor 4740, zip `d5list_tau4740_1_f4740_run1_runner3`), row "leaves of the run: distinct partitions; not equivalent to a list line; list lines hit by no leaf": "95,541; 0; 0" (line 43); last remark (line 56): "The leaves of the runs were also re-evaluated one by one against the engine's values (reported to the orchestrator earlier: 0 value mismatches, all pair-free, largest K_5 = 2351283/496 in every run, including the threshold run ...)". Audit, Section 9, line 137: "Computed by me (exact) on the published run `solvers/runs/d5_tau47397_10_f4736_1_g589_2_list_run1_runner11.zip`: the command line is `data/d4_lit_f4736_pairfree.txt 47397 10 4736 1 ... listmode`; ... 141,914 leaf lines in 16 files ...; my evaluator gives the engine's 13440H_5, omega_5 on every leaf (0 mismatches) ... Not checked: the floor-4740 run (not published when I wrote this)".

### 15. `aA-notes.md`: table of the sources read (line 23)

Old:

````
| `verification2/overview-audit.md` | 29,429 | `abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30` |
````

New:

````
| `verification2/overview-audit.md` | 29,429 | `abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30` |
| `verification2/overview-audit-note.md` (added on 2026-11-19; cited in R2 and in list (f)) | 7,552 | `70134a9b609e4f60a52cd771b7e43520b57c235246a3f91da85a7d9f0ed9fa21` |
````

Source of the new facts: `sha256sum`, `wc -c`, 19 November 2026.

### 16. `aA-notes.md`: list (a), entry R2 (line 37)

Old:

````
`hint-framework.md` does not state the affine case (finding F1 of `verification2/overview-audit.md`).
````

New:

````
`hint-framework.md` does not state the affine case. This was read in the file itself on 19 November 2026: its Theorem 1 (Section 3) and its Section 4 are stated for a general instance, and the word "affine" occurs in two lines only, 94 and 116, which are remarks of its Sections 5 and 6. Finding F1 of `verification2/overview-audit.md` says the same; that sentence of F1 is of the kind "read" (it restates the cells of row A of the table of Section 2 of the audit), and by Verifier 2's note of 19 November 2026 (`verification2/overview-audit-note.md`, item 4) such cells were not matched against Verifier 2's own readings. This entry does not rest on F1.
````

Source of the new facts: `reductions/hint-framework.md` (sha256 aecce110...ce1e): `grep -n -i affine` gives the lines 94 and 116 and no other; Sections 1 to 4 (lines 15 to 81) read by me. Audit, line 53 (F1) and line 20 (row A of the table). Note, item 4.

### 17. `aA-notes.md`: end of the file: new list (f)

Old:

````
6. md5 of the present source files against the values quoted in `verification2/overview-audit.md`, Section 7 (list (b), "Versions").
````

New:

````
6. md5 of the present source files against the values quoted in `verification2/overview-audit.md`, Section 7 (list (b), "Versions").

## (f) Changes of 19 November 2026: the citations of `verification2/overview-audit.md`

Occasion: the note of Verifier 2 on its audit (`verification2/overview-audit-note.md`, 19 November 2026). The five provenance paragraphs of the appendix that cite the audit were compared with the audit by a sub-agent of the author of the paper. No statement and no proof of the appendix was changed.

What each paragraph takes from the audit, and where the audit prints it:

- `thm:A:hintgeneral`, `thm:hint`: the derivation of Theorem 1 of `hint-framework.md` and of its specialisation to the affine instance. Audit, Section 5, item 1 (the argument is printed). Finding F1, which the paragraph also names, refers to that item and contains in addition two sentences of the kind "read" (that `hint-framework.md` does not state the affine case; that its Section 6 is a check of the proof of the literature agent). The paragraph states both with the source cited directly; both were read in `hint-framework.md` on 19 November 2026 (lines 94, 116 and 108).
- `lem:pairfree`: L1 and part (c). Audit, Section 3 (b) and Section 5, item 2 (the arguments are printed). The number 49,638 of bytes of the version of `solvers/README.md` that the audit read is from the list of versions in its Section 7; it is a record of the audit, not a derivation, and the comparison of that version with the present file is in the two later reports of Verifier 2 that the paragraph cites.
- `lem:A:L2`, `lem:L5`: Audit, Section 5, item 3 (the argument is printed). Paragraph unchanged.
- `lem:A:F3`, `thm:inherit`, `thm:descent`, `cor:descent`: Audit, Section 5, item 4 (the argument is printed). Section 3 (a) of the audit, which the paragraph named next to it, is an exact computation of $\Gamma_6$ to $\Gamma_{10}$.
- `lem:count6`: the two products of the integer form of $\frac{589}2\le\Gamma_{10}$. Audit, Section 3 (a) (printed). Computed again on 19 November 2026 with exact fractions: $\Gamma_{10}=\frac{1532050112}{5201031}$, $589\cdot5201031=3{,}063{,}407{,}259$, $2\cdot1532050112=3{,}064{,}100{,}224$.

Changed wording (provenance paragraphs only):

1. `thm:hint`: "Section 5, item 1, and finding F1 of its Section 4" is now "Section 5, item 1, a derivation that is printed there (finding F1 of its Section 4 refers to it)".
2. `lem:pairfree`: "L1 and (c) by Verifier 2 in ..., Sections 3(b) and 5, item 2," is now "L1 and (c) derived again by Verifier 2 in ..., Sections 3(b) and 5, item 2, where the arguments are printed,".
3. `lem:pairfree`: "The audit named above read ..." is now "By the list of versions in its Section 7, the audit named above read ...".
4. `cor:descent`: "Sections 3(a) and 5, item 4," is now "Section 5, item 4, where the argument is printed (its Section 3(a) is an exact computation of the constants $\Gamma_6$ to $\Gamma_{10}$, not a derivation of these statements),".
5. `lem:count6`: "is in ..., Section 3(a)." is now "is computed in ..., Section 3(a), where the two products are printed."

The reports of other agents that the five paragraphs cite were looked up on the same day at the cited places: `structure/verification-solvers.md`, Section 1 (line 14, row L1) and Section 3 (line 58); `literature/verification-structure.md`, Section 1 (from line 36; the case of a constant function at line 51); `structure/verification-reductions.md`, Part 2 (lines 49 to 74; (F3), Theorem 1, Theorem 2, Corollary 3 in its table "Step by step"); `verification2/omega-check.md`, Section 1 (line 33). The md5 values of item (ii) of the list "Versions" in (b) were computed again: the four files, and `structure/pruning-bounds.md` (`a978dbd5...`), have today the md5 values that Section 7 of the audit names.
````

Source of the new facts: All lines named were read by me on 19 November 2026; md5 values computed with `md5sum` on the copies in the shared folder: `reductions/hint-framework.md` bc081a078925a011fc9c50e6c56c96c5, `reductions/d6-feasibility.md` ed8856a3e92f31040912309dd38dbe5d, `structure/verification-reductions.md` c2fa28902a0924042150030300b770ed, `literature/verification-structure.md` f8232d36eb225dbe62013b2211d68422, `structure/pruning-bounds.md` a978dbd5f2f1cf4f683d8a089a4dc5c0; the audit, Section 7 (line 109), names `bc081a07...`, `ed8856a3...`, `c2fa2890...`, `f8232d36...`, `a978dbd5...`.

### 18. `aB-notes.md`: list (b), GAP 1, first item (line 52): pointer into the audit

Old:

````
The same in `verification2/overview-audit.md`, Section 3 (row E.1 and item (b)):
````

New:

````
The same in `verification2/overview-audit.md`, Section 2 (the table, row E.1, third column) and Section 4 (finding F3, item (b)):
````

Source of the new facts: Audit, line 24 (row "E.1 the d=4 lists" of the table of Section 2) and line 59 (finding F3, item (b), in Section 4). Section 3 of the audit has no row E.1.

### 19. `aB-notes.md`: the same item (line 52): the kind of what is quoted

Old:

````
(its Sec. 4: 'proofs only')."
- `verification2/d4list-source-check.md`, version 3 (later):
````

New:

````
(its Sec. 4: 'proofs only')." (Added on 19 November 2026: this part of the audit is of the kind "read", a cell of the column "written second-agent report at the cited place" and a finding that restates it. By Verifier 2's note of 19 November 2026, `verification2/overview-audit-note.md`, item 4, such cells were not matched against Verifier 2's own readings. The paper does not follow the sentence. What the structure agent did not check is quoted in the paper from `structure/verification-solvers.md` itself: Section 3, line 61, and Section 4, line 65, read again on 19 November 2026.)
- `verification2/d4list-source-check.md`, version 3 (later):
````

Source of the new facts: Audit, lines 5, 18, 24, 59; note, item 4; `structure/verification-solvers.md`, lines 61 and 65.

### 20. `aB-notes.md`: table of files in list (d) (line 168)

Old:

````
| `verification2/overview-audit.md` | 29,429 | `abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30` |
````

New:

````
| `verification2/overview-audit.md` | 29,429 | `abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30` |
| `verification2/overview-audit-note.md` (19 November 2026) | 7,552 | `70134a9b609e4f60a52cd771b7e43520b57c235246a3f91da85a7d9f0ed9fa21` |
````

Source of the new facts: `sha256sum`, `wc -c`, 19 November 2026.

### 21. `aB-notes.md`: list (e), after its last paragraph (line 200): record of the checks of 19 November 2026

Old:

````
the reader's programs in `reviews/aB/` were not rerun by me (I read their logs).
````

New:

````
the reader's programs in `reviews/aB/` were not rerun by me (I read their logs).

Checks of 19 November 2026 for the citations of `verification2/overview-audit.md` (occasion: Verifier 2's note `verification2/overview-audit-note.md`; made by a sub-agent of the author of the paper; no further agent has verified them).

1. What the appendix takes from the audit. Section 6 and the table of Section 2 (row "Sec. 3 table"): that the audit did not examine the inputs $\max H_4$ and $\max H_5\le\frac{17}{48}$ (a statement of what was not checked; the half sentence "except that the cited reports exist" is of the kind "read", and the paper takes nothing from it). Section 3 (c), first item, and finding F3: of the kind "read"; the appendix cites them for no fact. Section 3 (c), third item: the count of 291 root lines (a computation, printed) and the sentence on the source hash and the options (of the kind "read"). Section 9: the derivation of Corollary E$'$ (printed) and the computation that $M$ is attained (printed); its item 3 is cited as out of date (GAP 3).
2. The three run archives that Section 3 (c) of the audit names, unpacked and read. `solvers/runs/d5_tau4760_f4750_g224.zip` (sha256 `8e13a83b27e6f2328ff3a8fc7b544d9bf1079ab24ded0c91400493cc3d6016c3`): `shard_0.meta` has `source_sha256=17125d94c0281682457b0be71f1e38699e33c102f8fd3505e18ed555cf810921`, `list_sha256=f7e39288054d1e5809979ad219ec603e344f6bcd87a438b57d7a39b541c97227` and the command line `./bin/d5glue data/d4_f4750_orbits.txt 4760 1 4750 1 out5/d5_tau4760_1_f4750_1/shard_0 shard=0/1 pen=32 directf=8`; the first line of `shard_0.log` has `gamma=224/1`; the log has 291 lines that begin with `root`, indices 0 to 290, each with `F1=ok`. `solvers/runs/d5_tau4750_1_f4750_1_g589_2_v4.zip` (sha256 `66424c44caea6c3ab9ededbdc325d711dcfac15696b3acbd155ceb9bdc4d641e`): `source_sha256=374bc5c72ded553f95cae4c7277e83e31de3917e2acc88c998eeb110ffff2a9e`, options `pen=32 directf=8 gamma=589/2`, 1,972 root lines, each with `F1=ok`. `solvers/runs/d5_tau4743_1_f4740_1_g589_2_v4_runner4.zip` (sha256 `b51a7c652e4233c4698a367cc560ad50b162f96f41721da804e19a5bb9a341bf`): the same `source_sha256` in all 8 meta files, `list_sha256=1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40`, options `pen=32 directf=8 gamma=589/2`, 3,913 root lines in the 8 logs, each with `F1=ok`. The second copies of the three runs (`..._rerun_runner1.zip`, `..._v4_runner2.zip`, `..._v4_designs.zip`) have the same source hashes and the same counts.
3. `sha256sum` on the members of the packages: `src/d5glue.cpp` in `solvers/solvers-code-v3.zip` is `17125d94c0281682457b0be71f1e38699e33c102f8fd3505e18ed555cf810921` (851 lines); in `solvers/solvers-code-v4.zip` (sha256 `3f824d638e7348af5381f06e966624e7c50d3a73498068bcf890b30cf3f594c2`) it is `374bc5c72ded553f95cae4c7277e83e31de3917e2acc88c998eeb110ffff2a9e` (929 lines). `data/d4_f4750_orbits.txt` in both packages is `f7e39288054d1e5809979ad219ec603e344f6bcd87a438b57d7a39b541c97227`; `data/d4_f4740_orbits.txt` in the package of version 4 is `1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40`.
4. `structure/verification-solvers.md` names the first source hash in Section 5 (line 80) and the second in Section 6 (line 135). So the equality that the audit states holds for the three archives. Options: the head of that report (line 3) and the verdict of Section 6 (line 137) write `pen=32 directf=8`; the verdict line of Section 5 (line 82) writes `pen=R`, `directf=8`.
5. The claims of the builders, read at the source: `solvers/README.md`, Section 3, line 48; `literature/d4-lists.md`, Section 1 (lines 7 to 11), Section 3 (lines 143 to 145), Section 5 (line 395); `structure/verification-solvers.md`, lines 30, 61, 65.
6. The date of the audit: its head line says "as published 2026-11-12 04:23 UTC", and its Sections 8 and 9 are dated 2026-11-12. No paragraph of the appendix gave another date.

Not done: no run was repeated; the programs were not compiled; the session records of Verifier 2 behind its note were not seen.
````

Source of the new facts: Computed and read by me on 19 November 2026 (commands: `unzip`, `sha256sum`, `grep -c '^root '`, `grep -c ' F1=ok '`, `awk` on the root indices; files under `solvers/runs/` and `solvers/` of the shared folder).

### 22. `checks/reformulations-base.md`: entry R A.2 (line 43)

Old:

````
Section 5, item 1, and finding F1 | `hint-framework.md` does not state the affine case.
````

New:

````
Section 5, item 1 (the derivation is printed there; finding F1 refers to it) | `hint-framework.md` does not state the affine case (read in the file on 19 November 2026: its Theorem 1 is stated for a general instance, and the word "affine" occurs in two lines only, 94 and 116, in remarks of its Sections 5 and 6; finding F1 of the audit says the same in a sentence of the kind "read", on which this entry does not rest).
````

Source of the new facts: As for entry R2 of `aA-notes.md`.

### 23. `checks/paper_sources.txt`: row after the row of verification2/overview-audit.md (line 54)

Old:

````
abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30 29429 verification2/overview-audit.md
````

New:

````
abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30 29429 verification2/overview-audit.md
0000000000000000000000000000000000000000000000000000000000000000 0 verification2/overview-audit-note.md
````

Source of the new facts: Row ordered by the task; the generator of Appendix J fills the zeros.

## 3. For the main agent

Files that I may not edit, with what should be done.

1. **`s9-status.tex`, line 98** (paragraph "What stays open after the table"): "Four documents that its audit of the overview read on 11 November: ...". The date is wrong: 12 November. The audit says in its head (line 3) "as published 2026-11-12 04:23 UTC. The cited documents were read in the versions present at 04:41 UTC", and version 3 of `verification2/version-coverage.md` (sha256 d4ea89d61c88ab4593f4ad5074c79910935f23cb47526f5947ca9e3ed3426518) says in its list of changes (line 8) "`overview-audit.md` was written on 12 November, not on 11 November" and in line 94 "`overview-audit` (12 November; *version 3:* versions 1 and 2 said 11 November)". This is the only place in BASE where a date of the audit is given as 11 November (searched: "11 November", "2026-11-11", "11 Nov" in all `.tex` files, in `checks/aJ-tpl-*.tex`, in `aA-notes.md`, `aB-notes.md`, `checks/reformulations-base.md` and `outline.md`; the other hits are dates of other documents).
2. **`s9-status.tex`, line 67** (caveat (v)): "For both values: the audit of the project's overview by Verifier 2 says of these two inputs that it did not examine them, except that the cited reports exist." Same content as finding 2 of part 1: a statement of what the audit did not check (table of Section 2, line 31; Section 6, line 103), with a half sentence of the reading kind. Nothing is rested on it. If the sentence is touched, either drop "except that the cited reports exist" or say that these words are of the table of Section 2 of the audit. `verification2/paper-stage1-check.md`, line 105, has compared this caveat with the audit and calls it accurate.
3. **`s9-status.tex`, line 142, and `s7-claims.tex`, lines 16 and 21**: "the audit of the overview by Verifier 2 did not examine this input" (three times, in these or similar words). Statements of "not checked" (Section 6 of the audit, line 103). Nothing to do.
4. **Section 9, the one sentence on the two tasks** (to be written by the main agent). Facts for it, all from the note: two read-only tasks, started at 2026-11-12 04:33:26 UTC, model `claude-fable-5.2`, effort medium, asked for literal quotations only; the verdicts of the kind "Read" of the audit (the cells of two columns of the table of its Section 2 and the last paragraph of its Section 5) were not matched against Verifier 2's own readings; Sections 8 and 9 were written later; the items "Re-derived" and "Computed (exact)" print their arguments or numbers. If Section 9 lists where the paper touches the unmatched part, the list is the line "Places of the reading kind" of part 1. The wrong citation of Appendix J (finding 1) should be reported with it, because the note of Verifier 2 (item 5) describes that line as "my re-evaluation of the leaves of a list run, Section 9" and does not say that it is another run than the one of the claim.
5. **`checks/source-errata.src.md`, no. 22** (and the generated `source-errata.md`, line 32): not edited. The entry is right as it stands. Section 9 of the audit was written at 05:40 UTC, after the tasks, so the note does not touch it.
6. **`checks/reformulations-base.md` is changed by the patch (entry R A.2).** `reformulations.md` must be generated again. For information: the published `reformulations.md`, line 43, still says "`literature/summary.md` (version 4, 1b31cf4e…5993)" where the base says version 5.
7. **`aJ-computations.tex` and `aJ-docs.tex` are generated.** After the patch `python3 checks/gen_aJ.py && python3 checks/gen_aJ_docs.py` gives: the new sentence in the paragraph "Second runs and checkers" (line 236 of the generated file); one more row in `aJ-docs.tex` (the note, 7,552 bytes, with its sha256 filled in by the generator); and one more line in `artifacts.sha256`, namely `verification2/list-tests.md`, because the new sentence of Appendix J names that file (731 lines in place of 730; the hash of the manifest that Appendix J prints changes with it). The text of `checks/gen_aJ_docs.py` says that the hashes of the table were taken on 18 November 2026; the note is of 19 November. In BASE the stored `aJ-computations.tex` (197,859 bytes) is older than its templates: the generators give 288,740 bytes on an unpatched copy of BASE and 289,365 bytes on the patched copy.
8. **`outline.md`, lines 41, 42 and 162.** Lines 41 and 42 name the audit among the verifying reports of parts A and B (for B: "`verification2/overview-audit.md` Section 9", which is right for Corollary E$'$). Line 162 is the table row. If the outline is kept current, the row of the note can be added after it: `verification2/overview-audit-note.md`, 7,552 bytes, sha256 70134a9b609e4f60a52cd771b7e43520b57c235246a3f91da85a7d9f0ed9fa21.
9. **`aG-notes.md`, line 39**: "(item 5 and Section 4; version 6 checked in full, carried over to 7; `overview-audit.md` Section 9 and `overview-v17-reading.md` name it)". The sentence of the audit that names `verification2/shallow-search-check.md` is the last line of its Section 8 (line 123), not Section 9. It is a pointer of Verifier 2 to its own report, written at 05:10 UTC. Suggested: "Section 8".
10. **`reviews/aC-review.md`, line 224**: names the audit among the documents that the reviewer read "by search for single passages only". History; nothing to do.
11. **`aB-inputs.tex`, lines 590 and 599** (not changed; they do not cite the audit): "Verifier 2 evaluated every reported leaf of run (1) with its own program, from the definitions." and "By its report the leaves of the runs ``were also re-evaluated one by one against the engine's values''". Their source is `verification2/list-tests.md` (the provenance paragraph says so), and there the evaluation of the leaves of the run at the floor 4740 is a remark (line 56, "reported to the orchestrator earlier"), without a table; the test that is tabulated for that run is the equivalence of its 95,541 different leaves with the lines of the list (line 43). This is the same evidence as in the corrected sentence of Appendix J.
12. **`aB-notes.md`, line 9**, says "one table of 56 files and archive members". The table of `aB-inputs.tex` has 59 rows in BASE and 60 with the patch; the table of the notes has 56 rows in BASE and 57 with the patch. Not changed by me (the count was already different).
13. **`aA-descent.tex`, lines 162 and 438**, cite `verification2/version-coverage.md` as "version 1, sha256 6d96e084...d96c". The folder holds version 3 (sha256 d4ea89d6...6518). Of the statements that the two paragraphs take from it I looked up two in version 3: Section 1, line 34 ("Lemma S0 with its proof identical"), and Section 4, line 94 (the README of 49,638 bytes, "The statements L1, L2, L5 of the README with their proofs are identical in the present file"). The sentence on the 220 words of Section 1 of `d6-light.md` I did not look up in version 3. Not changed by me, because it is not a citation of the audit.
14. **Task (c), the two hashes and the word "md5".** Search for "489c1efd", "503daf3a" and "md5" in all files of BASE (recursive). The two hashes occur in one place only, `aJ-notes.md`, line 89: "... "text version 9 (204,729 bytes)" 503daf3a528b021c0212e15d97de492da78df2519e2c87ee9584d1324addc69b; `verification2/universal-nodes-check.md`: version 6 (md5 87690dc1...be18) and version 7 (sha256 489c1efd...4609)". Neither is called md5 there; nothing to correct. The other places with "md5" are about other hashes: `aA-notes.md`, lines 50 and 70 (the md5 values of Section 7 of the audit; the five that can be recomputed are right, see part 1); `aE-notes.md`, line 48; `aE-twotop.tex`, line 145 ("The verifying reports name versions 1 to 5 of the source by md5"); `aG-notes.md`, line 38; `aJ-notes.md`, line 92. I did not check these four against the reports that they quote. No file that I may edit has a wrong "md5".
15. **Appendix A is a released part.** The patch changes four of its seven provenance paragraphs (those of `thm:hint`, `lem:pairfree`, `cor:descent`, `lem:count6`; replacements 1 to 5) and nothing else: the 30 environments of the kinds theorem, lemma, proposition, corollary, definition, remark and proof are identical before and after, and so is all text outside the provenance paragraphs (tested by a script, and by `checks/extract_statements.py` on both files). `aA-notes.md` has a new list (f) with the five changes.

What I could not verify:

- That Verifier 2 will read the two sentences of Appendix B at stage 4: this is its own statement in the note (item 5, "I will read these two sentences against their sources when Appendix B is checked (stage 4)").
- Which copy of the run at $\tau=4743$ the audit used (there are two archives, `..._v4_runner4.zip` and `..._v4_designs.zip`); both have the same source hash and the same 3,913 root lines.
- The text of the version of `solvers/README.md` of 49,638 bytes (not in the folder); for the identity of L1, L2 and L5 the paper relies on the two later reports of Verifier 2.
- The session records behind the note (the note's zip has their summary and the two task reports, which I read).

## 4. What I did not check

- No run was repeated and no program was compiled. The counts of root lines are counts of lines of the stored logs.
- The computations of Section 9 of the audit (the 141,914 leaf lines, the 58 orbits) were not recomputed.
- The derivations of Section 5 of the audit were read, not checked as mathematics; the task was the kind of the content, not its correctness. Only the numbers of Section 3 (a) were recomputed.
- I did not read Appendices B and C completely. For sentences that state, without naming the audit, a fact that only the audit has, I searched Appendix B around the three provenance paragraphs and found none; I did not search the other parts of the paper for such sentences.
- The stage-3 line numbers are those given in the task and in `cited.log` of the note's zip; I did not open the stage-3 archive.
- `checks/stmt_diff.py` is not in BASE and was not run; the comparison of statements was made as described in part 3, item 15.
- The pointers to reports of other agents were looked up at the cited places (the row or the heading exists and says what the paper says); the reports were not read as a whole.

## 5. Test

Fresh copy of `/tmp/paper-base3`; `python3 patch-Q3.py <copy>`: no assertion error, 23 replacements in 7 files (`aA-descent.tex` 5, `aB-inputs.tex` 8, `checks/aJ-tpl-1.tex` 1, `aA-notes.md` 3, `aB-notes.md` 4, `checks/reformulations-base.md` 1, `checks/paper_sources.txt` 1; `aC-search.tex` 0). In the copy: `python3 checks/gen_aJ.py && python3 checks/gen_aJ_docs.py` (exit 0; 116 rows); `/home/factory-user/tex/tectonic --keep-logs main.tex` (exit 0); `main.log`: 0 lines with "Overfull", 0 lines with "undefined".
