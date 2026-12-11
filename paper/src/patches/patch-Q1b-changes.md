# patch-Q1b: the reading of Appendices F1 and F2 by the author of their sources, and version 3 of Verifier 2's table of versions

Sub-agent Q1 of the reductions agent, 19 November 2026. Patch: `/home/factory-user/work/hats/audit/patch-Q1b.py` (95 calls of `rep`, in five groups). It is applied AFTER the whole of `/home/factory-user/work/hats/audit/patch-Q1.py` (sha256 6886de8695a5c8d7f7ac1aec800e800b38e14d04a718a547f8d7d16f900732d5), group V-versions included: every `old` string is the text as it stands after patch-Q1. Base: `/tmp/paper-base3`. The working copy itself was not edited, and nothing was written to the shared folder.

## DECISION ON comp:F1:Denum (v)

Statement (v) of Computation `comp:F1:Denum` is kept as the paper prints it ("In each mode no two consistent cases have the same node", without $g$), because it is true in that form: Verifier 2 computed it on 12 November 2026 (`verification2/theorem-D-check.md`, Section 3: 60,672, 4,608 and 2,345,472 distinct node strings), and the structure agent, the author of the source, has now computed it for the three modes (log `logs_f1_nodes_distinct.txt` in `structure/paper-appendices-reading.zip`: the fields "different pairs (g, node)" and "different nodes" both have the values 60672, 4608, 2345472) and proven it from the form with $g$ (the node of a consistent case determines $g$; its Section 3.3). The patch changes only parts (b) and (c) of the provenance of the computation: they now say that the programs of the source computed the form with $g$, who computed and who proved the form without $g$ and in which role (Verifier 2 as the second agent; the structure agent as the author of the source), and that the words "Computation F1.25 (ii) in its stated form: not computed" of Verifier 2's check of stage 3 concern another computation (F1.25 is `comp:F1:Dclass`, while `comp:F1:Denum` is F1.23), whereas for (v) that check took "the numbers of different nodes" from its logs of 12 November without a new run.

## Inputs, groups and test

Inputs read: `structure/paper-appendices-reading.md`, version 2 (68,935 bytes, sha256 1bc0b1ce8234c2087b667955eee4f3bfb46a14f3bfad1c0d2dab3ef3cf646eb4): the head, Sections 0, 3, 4 and 5 completely; its archive `structure/paper-appendices-reading.zip` (43,298 bytes, sha256 0185c20db50dba2fe828f9da0fc78fe5189ae151f2d0a6cf6cc2dd33a2aecf0c; 25 files): `README.txt`, the logs of Appendices F1 and F2, and the two programs `f1_nodes_distinct.py`, `f1_nodes_distinct_dd.py`. `verification2/version-coverage.md`, version 3 (33,451 bytes, sha256 d4ea89d61c88ab4593f4ad5074c79910935f23cb47526f5947ca9e3ed3426518): all 109 lines; the member lists of `verification2/version-coverage-v2-add.zip` (13,750 bytes, 5071a74b9c239cbe368eebf5e2ff739ff9eda4596d82a4de07722a8f2fc422bd) and `verification2/version-coverage-v3-add.zip` (49,123 bytes, 515e6461ce82ec8b9c6ab8acdd5ffe5a236ed0bcad4bf7274c570f2b7ea9f9bf). `STATUS-log-continued.md`, entry of 19 November 2026, 00:33 UTC (line 62), and `STATUS-log-3.md`, entry of 19 November 2026, 00:55 UTC (line 7). `verification2/paper-stage3-check.md` (7a70aafb...822c), head and Sections 0 and 2.1, for what it says on `comp:F1:Denum`.

Groups of the patch:

| group | replacements | files |
|---|---|---|
| A-aF1 | 22 | `aF1-pairs-QD.tex` |
| B-aF2 | 20 | `aF2-pairs-EF.tex` |
| C-s9 | 31 | `s9-status.tex` (13 in the text of Sections 9.1, 9.5 and 9.6; 18 rows of the table of Section 9.6) |
| D-versions | 11 | `aG-trees.tex` 5, `aG-notes.md` 2, `aH-level6.tex` 3, `aD-topblind.tex` 1 |
| F-notes | 11 | `aF1-notes.md` 6, `aF2-notes.md` 5 |

Test (fresh copy of `/tmp/paper-base3`; `python3 patch-Q1.py DIR`; `python3 patch-Q1b.py DIR`; `python3 checks/gen_aJ.py && python3 checks/gen_aJ_docs.py`; `python3 checks/labels.py`; `tectonic --keep-logs main.tex`): both patches without an assertion error; generators ok (116 rows); labels: 25 files, 497 labels, 3,889 references, 0 duplicate, 0 undefined; tectonic exit status 0; **377 pages, 0 lines with "Overfull", 0 with "undefined"**, 0 LaTeX warnings. For comparison, the same copy with patch-Q1 only, built at the same time: 367 pages. The patch adds about 51,650 characters; the ten pages are the two new paragraphs in the introductions of F1 and F2, the additions to 18 narrow cells of the table of Section 9.6, and the paragraph on the versions in Section 9. A dry run on a copy of the working copy as it stood at 01:22 UTC (which already contained patch-Q1): all 95 replacements apply. The PDF was not read page by page.

## 1. GAPS AND CONTRADICTIONS

No error and no gap in a proof was found by me; I did not check the mathematics. The following points are contradictions between the brief and the inputs, or between documents.

1. **F1 [GAP 4] and F2 [GAP 3] cannot be closed by version 3 of the table; the brief expected that they can.** I read the two marks to find the rows that they mean.
   - F1 [GAP 4] is the first version of `designs/kindD-tree-rules.md` (sha256 37d86c79...baba), in which Verifier 2 checked rule (L). Version 3 of the table still lists it as not held and not comparable: Section 0, item 3 ("the first versions of two notes on whose wording no verdict rests"), Section 1 (row of the note) and the last row of Section 4. It is not one of the four rows that version 3 settles. What the table does cover is the restatement of rule (L) with its proof in Section 4.12 of the addenda (the row of version 8, settled since version 2 of the table). The patch therefore says: **closed for rule (L) as a statement with a proof** (verified by Verifier 2 in three texts: its own words in `theorem-D-check.md`, Section 7; the present wording of Section 4.12 of the addenda; the form of Appendix F1 in stage 3), **not closed for the designs agent's note as a text** (first version not held; Section 7 of the present note not read as a text by Verifier 2). The limits of the table are stated in the sentence.
   - F2 [GAP 3] is the archive `structure/theorem-R-nodes.zip` (the note `verification2/theorem-F-v3-diff.md` names 0307e2ce...cbe1, the folder has fffeaf23...701a). It was never a "not comparable" version of a text. It stands in Section 3 of the table among the archives that changed, with the words "kind R; not in the chain of the paper" and without a comparison of members; the row is the same in versions 1, 2 and 3. The structure agent, the author of the archive, answers (its Section 4.5) that the folder copy is a later version (266 files, before 146), that the member `logs_step4.txt` has the quoted lines, and that it did not compare the member with the earlier archive, which it does not hold. So the patch says **narrowed, not closed**: nobody has compared the log in the two archives. No statement depends on it (the 768 triples are stated in the form of Verifier 2's enumeration). To close it, an agent that holds the archive 0307e2ce... would have to compare the member.
2. **Lines of Section 4.12.** The brief and the orchestrator's log (00:33 UTC) say "lines 759 to 838" of the present addenda; the table says "lines 759 to 837". I computed it: lines 759 to 837 with their line ends are 79 lines, 16,077 bytes, sha256 0562ecd387066ce07afd7defd2d5bcb38395460ecd2b5628bffa34560dc011fa, which is the hash of the recorded text; line 838 is the empty line before the head of Section 4.13. The patch writes "759 to 837", as the table. In the same way lines 648 to 751 are 104 lines, 23,588 bytes, sha256 7489711a7ff5c34427a2e65ec475268574c8d4e9b66324b95bc2240a676fb5dc, the hash of the recorded text of version 7.
3. **"Computation F1.25 (ii) in its stated form: not computed" is not about `comp:F1:Denum`.** By a count of the numbered statements of `aF1-pairs-QD.tex`, `comp:F1:Denum` is F1.23, `lem:F1:Dmaps` F1.24, `comp:F1:Dclass` F1.25 and `thm:D` F1.26 (the check itself names Lemma F1.24 and Theorem D (F1.26)). So the sentence of Verifier 2 is about item (ii) of `comp:F1:Dclass`, the exchange with the structure agent's map. On (v) of `comp:F1:Denum` the check says only that "the numbers of different nodes" are from its logs of 12 November and were not run again. The evidence paragraph now states both facts and says that the words "not computed" concern the other computation.
4. **The structure agent read the text of stage 3**, the same two source files as Verifier 2's check (sha256 73a3e302...ca2e and ced5bd0e...c65e; the members of `paper/paper-src.zip`, 4e91917b...0def, have these values). The present files differ from them in provenance paragraphs and in the lists of files (patch-Q1 says so in the introductions). Its counts "47 entries" and "57 rows" are of that text; the two patches add entries.
5. **The two errata that the structure agent proposes (its Section 4.6) are not in the errata file**, and by the brief I did not add them. The paper's text does not repeat either wrong wording: the hash 0146ce6c... occurs only in `aF2-notes.md`, in an observation that says rightly that it is the hash of the first version of the report; the sentence "A class node is the node of one case of each class" occurs only in `aF1-notes.md`, item 9, as a quotation of the source with the correction. Appendix F1 has the right form for the list DD (evidence of `comp:F1:Dclass`: "the 124 published nodes are one node of each of the 53 classes and of exactly one class of each pair"). Appendix F2 says "The class nodes are the nodes of one chosen case of each class" for the lists of Theorems E and F, where this is exact (80 nodes for 80 classes; the file of 100 nodes for the eleven lists).
6. **Corrections of version 3 of the table that the paper might have copied (item (iv) of the brief).** The strings 489c1efd and 503daf3a occur in no file of the paper directory, so no "md5" label of these two hashes had to be corrected. The wrong date of the audit of the overview ("11 November") occurred once, in `s9-status.tex` (paragraph "Reports that read an earlier version"); corrected to 12 November 2026. I found no other place that dates that audit to 11 November in `aA-descent.tex`, `aB-inputs.tex`, `aC-search.tex`, `aD-topblind.tex`, `aE-twotop.tex`, `aF1`, `aF2`, `aG`, `aH`, `aI`, `s7-claims.tex` or `checks/aJ-tpl-*.tex`.
7. **"Eight data archives have changed"** (point (4) of the paragraph of Section 9, from Section 0, item 4, of the table): Section 3 of the table has seven rows that name nine archives. I did not change the number; it is the table's own. The patch rewrites only the parenthesis of that point (the row of the archives of the second level-5 engine, corrected since version 2 of the table).
8. **The table of Section 9.6 says "Each row has one of four states".** The rows of Appendices F1 and F2 now have the state "Verified" and, after it, the statement of the author of the source. The patch adds two sentences to the paragraph "The third column" that say what such a statement is and that it does not change the state of the row. The head of the table (with its date) is not changed, as ordered.
9. **Generated files of BASE** are older than the generator output, as reported for patch-Q1. The generator reads the shared folder: after it has run, `aJ-docs.tex` lists `structure/paper-appendices-reading.md` with 68,935 bytes and `verification2/version-coverage.md` with 33,451 bytes (version 2 and version 3), which agrees with the patch.

## 2. The items of the brief

| item | what the patch does | not changed, and why |
|---|---|---|
| Input 1, item 1: `comp:F1:Denum` (v) | Statement kept. `aF1-pairs-QD.tex`: part (b) names the programs of the source (form with $g$) and the two programs of the author for the form without $g$; part (c) says who computed and proved the printed form, names the log with its fields and values, and sets the sentence of Verifier 2's check beside it. `aF1-notes.md`: answer to item 14. `s9-status.tex`: one sentence in "Proofs on paper". | The statement and the proof of Theorem D. |
| Input 1, item 2: the gaps and the paragraphs concerned | New paragraph "The reading of this appendix/part by the author of its sources" in the introductions of F1 and F2 (role, verdict, what was computed, what the reading does not cover, the state of every mark). F1: [GAP 1] (two places), [GAP 2], [GAP 4] (two places), [GAP 5] (two places); evidence of `comp:F1:zero`, `comp:F1:PP` (three places), `comp:F1:UV`, `comp:F1:tops`, `comp:F1:Dclass`, `comp:F1:children`; provenance of Theorem D. F2: [GAP 1], [GAP 2], [GAP 3]; Step 7 (provenance of Theorem F and evidence of `comp:F2:Fswap`); the descriptions of the programs (evidence of `comp:F2:Elists`, `comp:F2:Eclasses`, `comp:F2:Flists`); `comp:F2:Q4`, `comp:F2:F`, kind E, the patterns, the 43 placements, Theorem E, the classes of F, the roots. | F1 [GAP 3] stands inside Remark `rem:F1:ruleL` (a statement); its state is given in the new paragraph of the introduction and in the notes. The mark [GAP 2] inside the proof of Lemma `lem:F1:Dmaps` is not touched. |
| Input 1, item 3: Section 9 | "Proofs on paper": version 2 with its sha256, both roles, result and limits. "The third column": two sentences on the author's statement; the ordered reading exists; the entry of the report in the list (version 2, sha256, the roles for D, E, F1, F2). "Which text the reports read": the files read and the limits of the reading. Table of Section 9.6: the third column of the rows F1a to F1j and F2a to F2h (18 rows): "Ordered, not there: the structure agent's reading" is replaced by the role of the structure agent for that row (author of the source, author of the list, or second reader) with what it did. | The head of the table; the first five lines; the item on the defect in the tree checkers; the rows of Appendix G (they have no such sentence). |
| Input 1, item 4: errata and "does not cover" | No erratum row. The two wrong wordings are not in the paper's text (Section 1, item 5). "What this reading does not cover" (its Sections 3.6 and 4.7) stands in the two new paragraphs of the introductions and, one sentence each, in the evidence paragraphs concerned. | `checks/source-errata.src.md`: the main agent adds the rows (Section 4). |
| Input 1, item 5: tables of sources | `aF1-pairs-QD.tex`, Section `sec:F1:files`: the report (version 2), its archive and six logs. `aF2-pairs-EF.tex`, Table `tab:F2:files`: the report, its archive and three logs; the first sentence of the section names the rows of 19 November. | |
| Input 2, (i): Section 4.12 | `aF1-pairs-QD.tex` (provenance of Theorem D; provenance of rule (L)), `aG-trees.tex` (provenance of rule (R)), `aH-level6.tex` (provenance with Lemma `lem:H:4725`), `s9-status.tex` (item (b) of the new passage): the verdict is on the present wording; lines 759 to 837; 79 lines, 16,077 bytes; the orchestrator's check (`STATUS-log-continued.md`, 00:33 UTC); the limits. `aG-notes.md`: two items. | `aD-topblind.tex` and `s10-repro.tex` have no sentence on Section 4.12. |
| Input 2, (ii): the three other rows | `s9-status.tex`: items (a), (c), (d) with every figure of the table, the orchestrator's check of (a) and (c) (`STATUS-log-3.md`, 00:55 UTC), that it did not repeat (d), the limits, and what stays not comparable. `aH-level6.tex`: version 7, Section 4.11 (lines 648 to 751). `aD-topblind.tex`: version 9, Section 4.13 (60 of 62 lines). | The row of `d5-engine.md` concerns `aB-inputs.tex` and `s7-claims.tex`, which I must not edit: Section 4. |
| Input 2, (iii): the marks and the other sentences | F1 [GAP 4] and F2 [GAP 3]: Section 1, item 1. `aH-level6.tex`: "This gap is open" and "no report of the third stage was in the folder when this was written" are replaced. | `aA-descent.tex`, `aE-twotop.tex`, `aI-level7.tex`: report only (Section 4). |
| Input 2, (iv): corrections of the table itself | The date of the audit in `s9-status.tex`. | Section 1, item 6. |
| Input 2, (v): citations of version 1 | Version 3 with bytes and hash in: the list of files of F1 (one item in the place of the items of versions 1 and 2), Table `tab:F2:files`, Table `tab:G:sources` (row and caption; the row of version 2 is taken out), `aG-trees.tex` (provenance of rule (D)), `aH-level6.tex` (provenance of Lemma I), `aD-topblind.tex`, `s9-status.tex`. Each sentence was compared with version 3 first. | `aA-descent.tex` line 162, `aE-twotop.tex` line 145, `aI-level7.tex` line 18, `aB-inputs.tex` line 408 still cite version 1 with its hash; their sentences agree with version 3 (Section 4). |
| "awaited", "announced", "not yet in the folder" | `s9-status.tex`: "which announces the reading of Appendices F1 and F2 for its version 2" is replaced; `aH-level6.tex`: the sentence on the third stage. | Sentences of this kind about other reports (the designs agent's second pass, the solvers agent's logs, version 2 of an audit) are not about stage 3 or about this reading. |
| The lists of gaps in the notes | `aF1-notes.md`: the state of [GAP 1] to [GAP 5] and the answers of the author to items 6 to 9, 12, 14 and to list (c), items 7 and 8. `aF2-notes.md`: entry 10 of list (a) (Step 7 confirmed), the state of [GAP 1] to [GAP 3], one observation. | |

### The marks [GAP n] of Appendices F1, F2 and G after both patches

| mark | state | by what |
|---|---|---|
| F1 [GAP 1] (the verified versions 1 and 2 of `universal-nodes-D.md`; the folder has version 3) | narrowed, not closed | Verifier 2's table (Section 1): version 2 against version 3 word by word, Sections 1, 2, 3, 5, 6, 8, 9 identical. The author of the note states the same. The changed text of Section 4 is unread by a second agent. |
| F1 [GAP 2] (the argument for the mode QD in the proof of Lemma `lem:F1:Dmaps`) | closed | Verified as a proof by Verifier 2 (stage 3); confirmed by the author of the source, who computed it on all 4,608 cases. |
| F1 [GAP 3] (the sources word rule (L) differently) | unchanged | A note on wording. |
| F1 [GAP 4] (rule (L) checked in an earlier version of the designs agent's note) | closed for rule (L) as a statement with a proof; not closed for the note as a text | Section 1, item 1. |
| F1 [GAP 5] (wording of the definitions in the sources) | unchanged | A note on wording; the author of the documents finds the definitions equal. |
| F2 [GAP 1] (`theorem-E-logs.zip` is not the archive hashed in the report) | closed (before) | Verifier 2's comparison of the two archives; the author adds how they came to differ. |
| F2 [GAP 2] (the bracket of Step 4 of `theorem-E.md`) | closed (before) | The numbers are those of Verifier 2's enumeration; the count behind the author's answer is published now. |
| F2 [GAP 3] (`theorem-R-nodes.zip` is not the archive hashed in the note) | narrowed, not closed | Section 1, item 1. |
| G [GAP 1] (version 7 or 8 of `d6-light.md`) | closed (before) | Verifier 2's table, Section 1 (unchanged in version 3). |
| G [GAP 2] (later reports cite `d6-light-check.md` for Section 4a) | closed as a question of fact (patch-Q1) | Verifier 2's check of stage 3, finding 8. |
| G [GAP 3], G [GAP 4] (status lines; the use of a letter in the sources) | unchanged | Notes on the sources. |
| G [GAP 5], G [GAP 6] | closed (patch-Q1) | Verifier 2's check of stage 3, Section 1.2. |

## 3. Every replacement of the patch, in order
### 1. `aF1-pairs-QD.tex`: introduction of Appendix F1, end of the paragraph "The check of this appendix by a second agent": pointer, and a new paragraph "The reading of this appendix by the author of its sources"

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2 (68,935 bytes, sha256 1bc0b1ce8234c2087b667955eee4f3bfb46a14f3bfad1c0d2dab3ef3cf646eb4), head (what was read; roles), Section 0 (third, fifth items), Sections 3.1 to 3.6; verification2/paper-stage3-check.md, head (the same sha256 73a3e302... of aF1-pairs-QD.tex); verification2/version-coverage.md, version 3, Sections 1 and 4

Old:

```
[GAP 3] and [GAP 5], which note differences of wording between the sources, are unchanged.
```

New:

```
[GAP 3] and [GAP 5], which note differences of wording between the sources, are unchanged. The state of the five marks after the reading of the next paragraph and after version 3 of the table of versions of Verifier 2 is given at the end of that paragraph.

\paragraph{The reading of this appendix by the author of its sources.} The structure agent has read this appendix completely (\file{structure/paper-appendices-reading.md}, version 2 of 19 November 2026, Sections 0 and 3; its programs and logs are in \file{structure/paper-appendices-reading.zip}; hashes in Section~\ref{sec:F1:files}). Its role, in its own words: it is the author of the main sources of this appendix (\file{structure/lift-lemma.md}, \file{structure/universal-nodes-N2-N3.md}, \file{structure/universal-nodes-UV.md} and \file{structure/universal-nodes-D.md}) ``and of the programs that produced the lists of cases and the class nodes'', and it read the appendix ``as the author of the sources (is every statement the statement of the source?) and, for what the writer of the paper added or took from documents of other agents, as a second reader of the proofs''. Rule (L) is not from its documents, and it read Lemma~\ref{lem:ruleL} as a second reader. So this reading is not a check of the sources by a second agent; that check is the one of the paragraph before. It read the same source file as the check of Verifier 2 (the stage of 18 November 2026, 22:34 UTC; the two reports name the same sha256 of the file), and it was written without that check, which its author had not read. Its verdict: ``every statement is the statement of my sources, with the same hypotheses; nothing is lost, widened or changed; no error found.'' It derived again the lemmas that this appendix writes out or adds (Lemmas~\ref{lem:F1:action}, \ref{lem:F1:normal}, \ref{lem:F1:Qinv}, \ref{lem:F1:zero}, \ref{lem:F1:PPnec}, \ref{lem:F1:UVnec}, \ref{lem:F1:Dinv}, \ref{lem:F1:Dref}, \ref{lem:F1:Dnec}, \ref{lem:F1:Dmaps} and~\ref{lem:ruleL}, the last with the case of two labels) and the proofs of Theorems~\ref{thm:PP}, \ref{thm:UV} and~\ref{thm:D}. It names two places where this appendix says more than its source, ``both right'': the argument at [GAP 2] for the mode QD, and statement (v) of Computation~\ref{comp:F1:Denum}, which is printed without $g$ where its programs computed the form with $g$. For the second it gives a proof and a computation; the evidence paragraph of that computation has the details. Computed for the reading, with programs written from the text of this appendix, on the lists and node files of its own archives: the two tables of the 19 class nodes; the eight systems of Computation~\ref{comp:F1:zero}; the numbers of consistent pairs and triples for each $g$; the class maps on all consistent cases of the modes QD and DT and on a sample of the mode DD; and the bytes and hashes of the 47 entries of Section~\ref{sec:F1:files} that are in the shared folder. What the reading does not cover, by its Section 3.6: the sentences of the evidence and provenance paragraphs that say what a report of another agent contains (``read, not compared with the reports''); the classes of the mode DD under the 24 maps on the whole list, the exchange of Computation~\ref{comp:F1:Dclass} (ii) and the 1{,}013 children, which it did not compute again; and trees and certificates, which are not part of this appendix. It is also not a new enumeration of the lists of cases by a program written anew, because its author is the author of the producing programs (its Section 0). The marks after this reading and after version 3 of the table of versions of Verifier 2 (Section~\ref{sec:F1:files}): [GAP 1] stays narrowed to Section 4 of the source note, and the author of the note states the same differences between its versions 2 and 3 as the table; the argument at [GAP 2] is verified by Verifier 2 and confirmed by the author of the source, who also computed it on all 4{,}608 cases of the mode; [GAP 3] is unchanged; [GAP 4] is closed for rule (L) as a statement with a proof, and it stays as it is for the comparison of the two versions of the designs agent's note, whose first version the table still lists among the versions that Verifier 2 does not hold; [GAP 5] is unchanged, and the author of the documents concerned finds the definitions equal.
```

### 2. `aF1-pairs-QD.tex`: evidence (c) of Computation comp:F1:zero: the author's reading of rulecheck.cpp and its second implementation

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of comp:F1:zero) and Section 3.4, item 1 (part C); log logs_f1_tables.txt in structure/paper-appendices-reading.zip, last line ("C. systems with <f1,f3> = <4,16> and the pattern pi_0: 8 ; equal to the eight of Computation F1:zero: True ; all with the same mixture labels and the same unordered pairs of sets: True")

Old:

```
The reader obtained the same eight systems, and the statement of Lemma~\ref{lem:F1:zero} for every pattern of $\F^5$ and of every $E_g$.
```

New:

```
The reader obtained the same eight systems, and the statement of Lemma~\ref{lem:F1:zero} for every pattern of $\F^5$ and of every $E_g$. The structure agent, the author of \file{rulecheck.cpp}, read the program again for its reading of this appendix: it compares the mixture labels and the unordered pairs of label sets, which is the statement printed here. A second implementation of its own, written from the text above, gives the same eight systems, all with the same mixture labels and the same unordered pairs of allowed sets (\file{structure/paper-appendices-reading.md}, version 2, Sections 3.1 and 3.4, item 1; the line ``C.'' of its log \file{logs_f1_tables.txt} was read in the archive for this paper). This is a reading and a computation by the author of the program, not by a second agent.
```

### 3. `aF1-pairs-QD.tex`: provenance paragraph after Lemma lem:F1:zero, last sentence: the author of the sources on Definition def:Qbar and the two lemmas; mark [GAP 5]

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (rows of def:Qbar with lem:F1:Qinv, and of comp:F1:zero with lem:F1:zero)

Old:

```
The proof that is written out here was verified by Verifier 2 in its check of the third stage of this paper, given Computation~\ref{comp:F1:zero}, which it computed again (\file{verification2/paper-stage3-check.md}, Section 2.1).
```

New:

```
The proof that is written out here was verified by Verifier 2 in its check of the third stage of this paper, given Computation~\ref{comp:F1:zero}, which it computed again (\file{verification2/paper-stage3-check.md}, Section 2.1). The structure agent, the author of \file{structure/lift-lemma.md} and of \file{structure/paper-kinds.md}, read Definition~\ref{def:Qbar} and the two lemmas against these documents: the definition is ``Equal: (Q1), (Q2) with four different blocks are my (i), (ii), (iii)'', and both lemmas are correct, derived again (\file{structure/paper-appendices-reading.md}, version 2, Section 3.1). This is the statement of the author of the sources. The mark [GAP 5] is unchanged: it notes a difference of words, and the author finds none in the set that is defined.
```

### 4. `aF1-pairs-QD.tex`: evidence (c) of Computation comp:F1:PP: "in the text of no report"

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of comp:F1:PP, comp:F1:UV), which prints the numbers for each g

Old:

```
They are printed in no source document and in the text of no report. A published log of a second agent has them:
```

New:

```
They are printed in no source document and in the text of no report of a second agent. A published log of a second agent has them:
```

### 5. `aF1-pairs-QD.tex`: evidence (c) of Computation comp:F1:PP: the sentence that the 1,528 nodes are pairwise different

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of comp:F1:PP: "1,528 pairs and 128 triples, all with different nodes; the numbers for each g, which are in none of my documents, are right") and Section 3.4, item 4 (a); log logs_f1_group22.txt, line "PP lines 1528 (expected 1528) ; different nodes over all g: 1528 ; cases per g -> g: {16: [...], 40: [4], 48: [8, 12, 24, 28], 456: [16, 20]}"

Old:

```
The sentence that the 1{,}528 nodes are pairwise different is in no source document and in no report; it was counted for this appendix and by the reader in the same way.
```

New:

```
The sentence that the 1{,}528 nodes are pairwise different is in no source document and in no report of a second agent; it was counted for this appendix and by the reader in the same way. Since 19 November 2026 both facts are also in the report of the structure agent on its reading of this appendix. The author of the list counted the numbers for each $g$ again on its list (``the numbers for each $g$, which are in none of my documents, are right'') and found all 1{,}528 nodes different (\file{structure/paper-appendices-reading.md}, version 2, Sections 3.1 and 3.4, item 4; its log \file{logs_f1_group22.txt} has the line that begins ``PP lines 1528 (expected 1528) ; different nodes over all g: 1528'' and goes on with the numbers of cases for each $g$; read in the archive for this paper). This is a count by the author of the list on its own list.
```

### 6. `aF1-pairs-QD.tex`: evidence (c) of Computation comp:F1:PP, after its last sentence: the author's comparison of the 22 class maps and of the tables; the group generated by the 22 maps; what the reading does not cover

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row "The 22 class maps of the standard pattern": "Equal to the program"; row of the computations and tables), Section 3.4, items 1 (parts A, B) and 4 (b), Section 3.6; logs logs_f1_tables.txt ("B. rows that differ: 0") and logs_f1_group22.txt ("22 class maps of the standard pattern: 22 maps; order of the group they generate: 196608 ; full stabiliser of (T_32, pi_0): 196608")

Old:

```
The recomputations for this appendix and by the reader were made with knowledge of the expected numbers.
```

New:

```
The recomputations for this appendix and by the reader were made with knowledge of the expected numbers. The structure agent, the author of \file{pairs6.cpp} and \file{orbits6.py}, compared the paragraph on the 22 class maps with \file{orbits6.py} (``Equal to the program'') and built each of the 19 nodes of Table~\ref{tab:F1:classes} again from the printed data with the printed definitions: each is the string of Table~\ref{tab:F1:strings}, and no row differs. It also computed that the 22 class maps generate a group of 196{,}608 elements, which is the order of the group of all elements of $G_6$ that keep $T_{32}$ and the pattern $\pi_0$; in its words, ``No proof of the paper uses this'' (\file{structure/paper-appendices-reading.md}, version 2, Sections 3.1 and 3.4, items 1 and 4; logs \file{logs_f1_tables.txt} and \file{logs_f1_group22.txt}). These are comparisons and computations by the author of the programs and of the lists. The reading did not compare the sentences above on the reports of other agents with those reports (its Section 3.6).
```

### 7. `aF1-pairs-QD.tex`: evidence (c) of Computation comp:F1:UV, last sentence: the author's count

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of comp:F1:PP, comp:F1:UV); log logs_f1_group22.txt, line "UV lines 128 (expected 128) ; different nodes over all g: 128 ; cases per g -> g: {8: [8, 12, 24, 28], 48: [16, 20]}"

Old:

```
Limits as for Computation~\ref{comp:F1:PP}.
```

New:

```
The structure agent counted the 128 triples again on its list for its reading of this appendix: 8 for each $g\in\{8,12,24,28\}$, 48 for each $g\in\{16,20\}$, and all 128 nodes different (\file{structure/paper-appendices-reading.md}, version 2, Section 3.1; log \file{logs_f1_group22.txt}). This is a count by the author of the list. Limits as for Computation~\ref{comp:F1:PP}.
```

### 8. `aF1-pairs-QD.tex`: evidence (c) of Computation comp:F1:tops: the author's count

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of def:kindD to lem:F1:Dref: "6 of the 48 maps of the reference plane keep the reference top [computed]")

Old:

```
It is a check of 48 maps on three pairs of sets. Limit: no program was read by a second agent.
```

New:

```
It is a check of 48 maps on three pairs of sets. The structure agent, the author of \file{orbitsD.py}, states the number 6 once more as computed in its reading of this appendix (\file{structure/paper-appendices-reading.md}, version 2, Section 3.1). Limit: no program was read by a second agent.
```

### 9. `aF1-pairs-QD.tex`: provenance paragraph after Lemma lem:F1:Dref, last sentence: the author of the sources on Definition def:kindD and the two lemmas; mark [GAP 5]

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of def:kindD, lem:F1:Dinv, comp:F1:tops, lem:F1:Dref: "Equal ((D1), (D2)). The lemmas are correct [re-derived]")

Old:

```
(\file{verification2/paper-stage3-check.md}, Section 2.1: kind D ``with its invariance and its reference form'').
```

New:

```
(\file{verification2/paper-stage3-check.md}, Section 2.1: kind D ``with its invariance and its reference form''). The structure agent, the author of \file{structure/universal-nodes-D.md} and of \file{structure/paper-kinds.md}, finds Definition~\ref{def:kindD} equal to (D1), (D2) of its note and the two lemmas correct, derived again (\file{structure/paper-appendices-reading.md}, version 2, Section 3.1). This is the statement of the author of the source. The mark [GAP 5] is unchanged.
```

### 10. `aF1-pairs-QD.tex`: part (b) of the provenance of Computation comp:F1:Denum: which programs computed which form of statement (v) (DECISION ON comp:F1:Denum (v))

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.3 (first paragraph and the paragraph "[computed]"); the programs f1_nodes_distinct.py and f1_nodes_distinct_dd.py in structure/paper-appendices-reading.zip (read: the first reads dpat_DT.txt and dpat_QD.txt, the second the list of "dpat6 DD" and compares digests of 16 bytes); README.txt of that archive

Old:

```
The programs \file{orbitsD.py} and \file{orbitsD.cpp} of the structure agent compute (v) in a weaker form: no two consistent cases of a mode have the same pair of $g$ and node.
```

New:

```
The programs \file{orbitsD.py} and \file{orbitsD.cpp} of the structure agent compute (v) in a weaker form: no two consistent cases of a mode have the same pair of $g$ and node. The form that is printed in (v), without $g$, is not computed by these programs of the source. The author of the source computed it for the three modes for its reading of this appendix, with two programs: \file{f1_nodes_distinct.py} (modes DT and QD, on the two stored lists) and \file{f1_nodes_distinct_dd.py} (mode DD, on the list that \file{dpat6.cpp} produced again for this). They count the different node strings of a list over all $g$, with the block names removed; for the mode DD the strings are compared through digests of 128 bits, which can only make the count smaller.
```

### 11. `aF1-pairs-QD.tex`: evidence (c) of Computation comp:F1:Denum: statement (v), who computed and who proved the printed form, and what Verifier 2's check of stage 3 says (DECISION ON comp:F1:Denum (v))

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 0 (third item), Section 3.1 (row of comp:F1:Denum), Section 3.3; log logs_f1_nodes_distinct.txt in structure/paper-appendices-reading.zip (three lines "mode DT: cases 60672; different pairs (g, node) 60672; different nodes 60672; cases in which g is not the only non-zero vector orthogonal to the placed directions >= 32: 0; ...", the same for QD with 4608 and for DD with 2345472); verification2/paper-stage3-check.md, Section 0 (table: "Computation F1.25 (ii) in its stated form: not computed") and Section 2.1 ("From my logs of 12 November, not run again: ... the numbers of different nodes and of classes"); count of the numbered statements of aF1-pairs-QD.tex (comp:F1:Denum is number 23, lem:F1:Dmaps 24, comp:F1:Dclass 25, thm:D 26)

Old:

```
The source note has the weaker form with the pair of $g$ and node (\file{structure/universal-nodes-D.md}, Section~4).
```

New:

```
The source note has the weaker form with the pair of $g$ and node (\file{structure/universal-nodes-D.md}, Section~4). So the form printed in (v) was computed by Verifier 2 on 12 November 2026, and not by the programs of the source. In its check of the third stage of this paper Verifier 2 did not run this again: it names ``the numbers of different nodes'' among what it took from its logs of 12 November (\file{verification2/paper-stage3-check.md}, Section 2.1). The words ``not computed'' in the table of verdicts of that check do not concern this computation; they concern item (ii) of Computation~\ref{comp:F1:Dclass}. The structure agent, the author of the source note and of its programs, has since read this appendix. It says of (v) that it is ``printed in a stronger form than my source has, and it is true'', for two reasons, ``each sufficient'' (\file{structure/paper-appendices-reading.md}, version 2, Sections 3.1 and 3.3). The first is a proof that the node of a consistent case determines $g$: the node places a label of at least 9 of the 16 directions $a\ge32$ of $T_g$; these directions span the space of the vectors orthogonal to $g$; so $g$ is the only vector other than 0 that is orthogonal to all placed directions $a\ge32$. With this the form without $g$ follows from the form with $g$. The second is a computation with the two programs named in (b). Its log \file{logs_f1_nodes_distinct.txt} has one line for each mode, and in it the fields ``different pairs (g, node)'' and ``different nodes'' have the same value, the number of cases: 60672 for DT, 4608 for QD and 2345472 for DD. The same lines count 0 cases in which $g$ is not the only vector other than 0 that is orthogonal to the placed directions $a\ge32$, and at least 12 such directions in every case (the log was read in the archive of the reading for this paper). This proof and this computation are by the author of the source and not by a second agent. The second agent for (v) in the printed form is Verifier 2, with its computation of 12 November.
```

### 12. `aF1-pairs-QD.tex`: evidence (c) of Computation comp:F1:Denum, after its last sentence (mark [GAP 1]): the author's counts of (i) to (iii) and what it did not do

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 0 (fifth item), Section 3.1 (row of comp:F1:Denum), Section 3.5 ([GAP 1])

Old:

```
The mark is narrowed to Section 4 of the note, which holds these checks of the structure agent (see the provenance paragraph after Remark~\ref{rem:F1:D}).
```

New:

```
The mark is narrowed to Section 4 of the note, which holds these checks of the structure agent (see the provenance paragraph after Remark~\ref{rem:F1:D}). The author of the note states the same differences between its versions 2 and 3 as the table of versions of Verifier 2 (the same provenance paragraph). In its reading of this appendix the structure agent also counted (i) to (iii) again on its lists: the numbers of consistent cases, the numbers for each $g$ and the 16{,}896 cases with $\ell=\ell'$ are those stated. The numbers of cases that violate (H) are not printed by its programs, ``which leave these out without counting them; they are Verifier 2's'', and they agree with the totals of Section 5 of its note. It did not enumerate the lists with a program written anew (\file{structure/paper-appendices-reading.md}, version 2, Sections 0 and 3.1).
```

### 13. `aF1-pairs-QD.tex`: evidence (c) of Computation comp:F1:Dclass, before "Limits": the author's computation of the class maps on the lists, and what it did not compute

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of comp:F1:Dclass), Section 3.2 (the three items "[computed]"), Section 3.4 (item 2), Section 3.5 (item 12), Section 3.6; logs logs_f1_dmaps_QD.txt ("cases 4608; images 101376; images that are not a listed (g, node): 0; ... classes: 21 ; sizes: [(128, 6), (256, 15)]"), logs_f1_dmaps_DT.txt ("cases 60672; images 1456128; ... classes: 33 ; sizes: [(192, 8), (1344, 8), (2688, 16), (5376, 1)]"), logs_f1_dmaps_DD.txt ("cases examined 194400 (all 134400 with g >= 4, 60000 of the 2211072 with g <= 3; ...); images 4665600; images that are not a listed (g, node): 0")

Old:

```
Limits: for the mode DD the writer recomputed neither the classes nor the exchange. Verifier 2 did not read the programs of the structure agent.
```

New:

```
The structure agent, the author of the lists and of the programs of (b), computed the class maps once more for its reading of this appendix, with a program written from the description of the maps in this appendix (\file{f1_dmaps.py}; \file{structure/paper-appendices-reading.md}, version 2, Sections 3.2 and 3.4). Mode QD: the images of all 4{,}608 cases under the 22 maps, 101{,}376 images, are nodes of listed cases, with the image of the free label as free label and the image of the home block as home block; there are 21 classes, 6 of 128 cases and 15 of 256, and the 21 published nodes lie one in each class. Mode DT: the same for the 60{,}672 cases and the 24 maps, 1{,}456{,}128 images, with 33 classes, 8 of 192 cases, 8 of 1{,}344, 16 of 2{,}688 and one of 5{,}376. Mode DD, as a test that is not exhaustive (\file{f1_dmaps_dd.py}): 194{,}400 of the 2{,}345{,}472 cases, namely all 134{,}400 with $g\ge4$ and 60{,}000 with $g\le3$ chosen at random, give 4{,}665{,}600 images, each a listed case with the images of the free labels and of the home blocks. It compared part (b) above with its programs (``The description is that of the programs'') and Table~\ref{tab:F1:Dcounts} with its log. It did not compute the 195 classes of the mode DD or the exchange of item (ii) again (its Section 3.5, item 12, and its Section 3.6). All of this is by the author of the lists and of the programs, not by a second agent. Limits: for the mode DD the writer recomputed neither the classes nor the exchange. Verifier 2 did not read the programs of the structure agent.
```

### 14. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:D: the mark [GAP 2], answer of the author of the source

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of the paragraph "Class maps" and lem:F1:Dmaps) and Section 3.2

Old:

```
and the conditions (1), (2), (H) for the image of a case'' (\file{verification2/paper-stage3-check.md}, Section 2.1).
```

New:

```
and the conditions (1), (2), (H) for the image of a case'' (\file{verification2/paper-stage3-check.md}, Section 2.1). The structure agent, the author of the source, confirms that its Step 6 has no argument for this mode: ``My source gives no argument for the mode QD; the appendix does, and it is correct.'' Of the argument with Lemma~\ref{lem:F1:zero} it says: ``It is also the argument my sentence relied on'', and ``the source should have said so''. It computed the statement directly on all 4{,}608 cases of the mode QD (\file{structure/paper-appendices-reading.md}, version 2, Sections 3.1 and 3.2; the numbers are in the evidence of Computation~\ref{comp:F1:Dclass}). So the mark [GAP 2] is closed: the proof that is given here is verified by a second agent, Verifier 2, and it is confirmed by the author of the source.
```

### 15. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:D: Section 4.12 of the addenda, from version 2 to version 3 of the table of versions, with the limits and the orchestrator's check

Group: A-aF1. Source of the new facts: verification2/version-coverage.md, version 3 (33,451 bytes, sha256 d4ea89d61c88ab4593f4ad5074c79910935f23cb47526f5947ca9e3ed3426518), Section 1 (row of theorem-D-check, Section 6a) and Section 4 (the paragraph "Texts recorded in the transcript" and the row of version 8); STATUS-log-continued.md, entry of 19 November 2026, 00:33 UTC; my own check: lines 759 to 837 of reductions/d6-shallow-addenda.md (caefa4d4...a9d6) with their line ends are 79 lines, 16,077 bytes, sha256 0562ecd387066ce07afd7defd2d5bcb38395460ecd2b5628bffa34560dc011fa

Old:

```
Verifier 2 does not hold the file of version 8. Version 2 of its table of versions (19 November 2026) shows that the text which it read is the present text: Section 4.12 as it read it on 12 November 2026 is recorded in the transcript of its session (79 lines, 16{,}077 bytes), and it is equal, byte for byte, to Section 4.12 of the present version 10 (\file{verification2/version-coverage.md}, version 2, Sections 1 and 4). So this gap is closed, with the limit that the table states: the hash of version 8 cannot be computed again, because only this section is recorded and not the file. It does not concern the source of the theorem
```

New:

```
Verifier 2 does not hold the file of version 8 (sha256 \sha{299e3fc1\ldots 16e9} by its report). Its table of versions, in version 3 of 19 November 2026, shows that the text which it read is the present text: Section 4.12 as it read it on 12 November 2026 is recorded in the transcript of its session (79 lines, 16{,}077 bytes, sha256 \sha{0562ecd3\ldots 11fa}), and it is equal, byte for byte, to the lines 759 to 837 of the present version 10, which are Section 4.12 there. In the words of the table: ``So the verdict of Section 6a of \file{theorem-D-check.md} is a verdict on the present wording of Section 4.12'' (\file{verification2/version-coverage.md}, version 3, Sections 1 and 4). The orchestrator checked this with a script of its own, with the same result (\file{STATUS-log-continued.md}, entry of 19 November 2026, 00:33 UTC). So this gap is closed, with the limits that the table states: only the lines that were read are recorded; the file of version 8 is not held, so that its hash cannot be computed again; and that the text read belonged to the file with that hash rests on two records of the same path, 7 seconds apart, and on a message of Verifier 2 of the same hour. It does not concern the source of the theorem
```

### 16. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:D: Theorem thm:D read by the author of the source

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of thm:D: "Equal to the sharper form of my Section 2 ... The proof is correct [re-derived]. Step 4 writes out my bracket ...")

Old:

```
Not checked by Verifier 2: Sections 7 and 8 of the source note (not used here).
```

New:

```
Not checked by Verifier 2: Sections 7 and 8 of the source note (not used here). Read by the author of the source: the structure agent finds the theorem equal to the sharper form of Section 2 of its note and the proof correct, derived again; Step 4 here ``writes out my bracket'' on the exchanged case (\file{structure/paper-appendices-reading.md}, version 2, Section 3.1).
```

### 17. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:D: the mark [GAP 1], answer of the author of the source note

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.5 (item [GAP 1])

Old:

```
the table lists these places and gives no verdict on them.
```

New:

```
the table lists these places and gives no verdict on them. The structure agent, as the author of the note, states the same in its reading of this appendix: version 3 differs from version 2 in the version line, in Section 4 and in Section 7, and Sections 1, 2, 3, 5, 6, 8 and 9 are identical; ``Nothing of the changed sentences is used by a statement of the appendix'' (\file{structure/paper-appendices-reading.md}, version 2, Section 3.5). This is the statement of the author, and it does not close the mark: no second agent has read the changed text of Section 4. The mark stays narrowed.
```

### 18. `aF1-pairs-QD.tex`: evidence (c) of Computation comp:F1:children: the author of Table tab:F1:Dcounts on the numbers, and the sentence with the mark [GAP 4]

Group: A-aF1. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of def:F1:children, lem:ruleL, rem:F1:ruleL, comp:F1:children) and Section 3.6

Old:

```
Limit: Verifier 2 checked rule (L) in an earlier version of the designs agent's note than the one in the folder \textbf{[GAP 4]}; the two versions cannot be compared, and the provenance paragraph of Lemma~\ref{lem:ruleL} says what covers this.
```

New:

```
The structure agent found, in its reading of this appendix, that the numbers of children agree with Table~\ref{tab:F1:Dcounts} ($82=17\cdot2+16\cdot3$, $69=15\cdot3+6\cdot4$, $862=6\cdot2+5\cdot3+59\cdot5+54\cdot10$) and that the numbers 65 and 113 are also its own count; it did not build the 1{,}013 children again (\file{structure/paper-appendices-reading.md}, version 2, Sections 3.1 and 3.6). Limit: Verifier 2 checked rule (L) in an earlier version of the designs agent's note than the one in the folder \textbf{[GAP 4]}; the two versions cannot be compared. The provenance paragraph of Lemma~\ref{lem:ruleL} says for what the mark is closed and what stays as it is.
```

### 19. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:ruleL: the mark [GAP 4], first sentence on its state

Group: A-aF1. Source of the new facts: verification2/version-coverage.md, version 3, Section 0 (item 3), Section 1 (row of designs/kindD-tree-rules.md) and Section 4 (last row: "first versions of kindD-tree-rules.md and theoremE-trees.md ... no verdict rests on their wording")

Old:

```
The mark stays open: Verifier 2 does not hold the first version of the note
```

New:

```
The state of the mark after version 3 of the table of versions of Verifier 2, of 19 November 2026, is as follows. Verifier 2 does not hold the first version of the note
```

### 20. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:ruleL: the restatement of rule (L) in Section 4.12 of the addenda, from version 2 to version 3 of the table

Group: A-aF1. Source of the new facts: verification2/version-coverage.md, version 3, Section 1 (row of theorem-D-check, Section 6a) and Section 4 (row of version 8)

Old:

```
Version 2 of its table of versions closes this gap: the text of the section as it read it on 12 November 2026 is recorded, and it is equal, byte for byte, to Section 4.12 of the present version 10 (\file{verification2/version-coverage.md}, version 2, Sections 1 and 4; see the provenance paragraph after Remark~\ref{rem:F1:D}).
```

New:

```
Its table of versions closes this gap: the text of the section as it read it on 12 November 2026 is recorded, and it is equal, byte for byte, to Section 4.12 of the present version 10, so that its verdict on rule (L), as the addenda state and prove it, is a verdict on the present wording (\file{verification2/version-coverage.md}, version 3, Sections 1 and 4; the limits are stated in the provenance paragraph after Remark~\ref{rem:F1:D}).
```

### 21. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:ruleL: the mark [GAP 4], for what it is closed and what stays; the structure agent as a second reader of rule (L)

Group: A-aF1. Source of the new facts: verification2/version-coverage.md, version 3, Section 4 (last row) and Section 1 (row of designs/kindD-tree-rules.md: "the report names the present hash and says that Section 7 of the present text was not read as a text"); verification2/paper-stage3-check.md, Section 2.1; structure/paper-appendices-reading.md, version 2, head ("Not mine: rule (L) ..., which I read as a second reader", Section 3) and Section 3.1 (row of lem:ruleL: "Correct [re-derived]")

Old:

```
For rule (L) the table names as cover the check of this appendix in the third stage of the check of this paper. That check exists since 19 November 2026: Verifier 2 verified Lemma~\ref{lem:ruleL} as a proof in the form of this appendix, with the case of two free labels, and it computed the children of Computation~\ref{comp:F1:children} again, with the two formulas for their number (\file{verification2/paper-stage3-check.md}, Section 2.1). So the mark [GAP 4] is covered for this paper. That the first version of the designs agent's note cannot be compared with the present one stays as it is.
```

New:

```
Rule (L) is stated with its proof in this appendix as well, and Verifier 2 checked that text in the third stage of its check of this paper, on 19 November 2026: it verified Lemma~\ref{lem:ruleL} as a proof in the form of this appendix, with the case of two free labels, and it computed the children of Computation~\ref{comp:F1:children} again, with the two formulas for their number (\file{verification2/paper-stage3-check.md}, Section 2.1). The structure agent, for whom rule (L) is a statement of another agent, read Lemma~\ref{lem:ruleL} as a second reader and derived it again: ``Correct'', for one label, for two labels and for the count $(k-2)(k-1)+k$ (\file{structure/paper-appendices-reading.md}, version 2, Section 3.1). So the mark [GAP 4] is closed for what these reports cover: rule (L) as a statement with a proof is verified by Verifier 2 in three texts, namely in its own words in its report, in the present wording of Section 4.12 of the addenda, and in the form of this appendix. It is not closed for the designs agent's note as a text. Version 3 of the table still lists the first version of that note among the versions that Verifier 2 does not hold and cannot compare, with the remark that no verdict rests on its wording, and Section 7 of the present note was not read as a text by Verifier 2.
```

### 22. `aF1-pairs-QD.tex`: Section sec:F1:files, list of files: the table of versions in version 3 (in the place of the items of versions 1 and 2), the reading of the structure agent and its archive with six logs

Group: A-aF1. Source of the new facts: sha256sum and wc -c on the copies in the shared folder, 19 November 2026, 01:01 UTC (version-coverage.md 33,451 bytes; paper-appendices-reading.md 68,935 bytes; paper-appendices-reading.zip 43,298 bytes); the six logs hashed after unpacking the archive

Old:

```
\item \file{verification2/version-coverage.md} (version 1; 17{,}777 bytes):\\ \sha{6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c}
\item \file{verification2/version-coverage.md} (version 2 of 19 November 2026; 23{,}125 bytes):\\ \sha{6f1b5cdc8266e3e083788933d25e5797fb42bc83db21959ff63e68aaf82f0d3e}
```

New:

```
\item \file{verification2/version-coverage.md} (version 3 of 19 November 2026, 00:47 UTC; 33{,}451 bytes; the rows of the table that this appendix cites without naming a version are the same in the versions 1, 2 and 3):\\ \sha{d4ea89d61c88ab4593f4ad5074c79910935f23cb47526f5947ca9e3ed3426518}
\item \file{structure/paper-appendices-reading.md} (version 2 of 19 November 2026; 68{,}935 bytes):\\ \sha{1bc0b1ce8234c2087b667955eee4f3bfb46a14f3bfad1c0d2dab3ef3cf646eb4}
\item \file{structure/paper-appendices-reading.zip} (43{,}298 bytes):\\ \sha{0185c20db50dba2fe828f9da0fc78fe5189ae151f2d0a6cf6cc2dd33a2aecf0c}
\begin{itemize}[nosep,leftmargin=1.2em]
\item \file{logs_f1_nodes_distinct.txt} (830 bytes):\\ \sha{4f58f50628fe584de3fdcc98fc0bbc7ac318298a39ea3e481d0ba998b9dfd169}
\item \file{logs_f1_dmaps_QD.txt} (464 bytes):\\ \sha{70a3da48962c1ece5568ea64845cf17fc0ab9524d2f8e66aabdb6c16cab20c00}
\item \file{logs_f1_dmaps_DT.txt} (489 bytes):\\ \sha{ddfe816facf6006e4224b37f64decb40ce413941f82bef6079cceb9d6017c440}
\item \file{logs_f1_dmaps_DD.txt} (287 bytes):\\ \sha{c7ba12b5909ef08d43c2adb2e5af51cb2082eb7e658176b418f1adf06ccdf9cb}
\item \file{logs_f1_group22.txt} (744 bytes):\\ \sha{27d60d42bbd955c943ce56bb44da826aaba69f7bb8023460b4f42b27d52bbe89}
\item \file{logs_f1_tables.txt} (3{,}236 bytes):\\ \sha{5afb784913caa49e472e190a0ba935c650d1e6cb00ce718fc11cb891fa01934c}
\end{itemize}
```

### 23. `aF2-pairs-EF.tex`: introduction of Appendix F2, last sentence of the paragraph "The check of this part by a second agent", and a new paragraph "The reading of this part by the author of its sources"

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2 (sha256 1bc0b1ce8234c2087b667955eee4f3bfb46a14f3bfad1c0d2dab3ef3cf646eb4), head (what was read; roles), Section 0 (fourth and fifth items), Section 4 (head), Sections 4.1 to 4.5 and 4.7; verification2/paper-stage3-check.md, head (the same sha256 ced5bd0e... of aF2-pairs-EF.tex)

Old:

```
The marks of this part are unchanged by the check: [GAP 1] and [GAP 2] were closed before, and [GAP 3] stays open.
```

New:

```
The marks of this part are unchanged by the check: [GAP 1] and [GAP 2] were closed before, and [GAP 3] was open. Their present state is given at the end of the next paragraph.

\paragraph{The reading of this part by the author of its sources.} The structure agent has read this part completely (\file{structure/paper-appendices-reading.md}, version 2 of 19 November 2026, Sections 0 and 4; its programs and logs are in \file{structure/paper-appendices-reading.zip}; hashes in Table~\ref{tab:F2:files}). Its role, in its own words: it is the author of the main sources (here \file{structure/theorem-E.md} and \file{structure/theorem-F.md}) ``and of the programs that produced the lists of cases and the class nodes'', and it read this part ``as the author of the sources (is every statement the statement of the source?) and, for what the writer of the paper added or took from documents of other agents, as a second reader of the proofs''. Not from its documents, and read by it as a second reader, are the second form of the definition of kind E (Lemma~\ref{lem:F2:second}), Corollary~\ref{cor:F2:roots} and what the writer added. So this reading is not a check of the sources by a second agent; that check is the one of the paragraph before. It read the same source file as the check of Verifier 2 (the two reports name the same sha256 of the file), and it was written without that check. Its verdict is the one that it gives for Appendix~\ref{app:F1}: every statement is that of the two sources, with the same hypotheses, and no error was found. It finds Lemma~\ref{lem:F2:Epat}, which is new in this paper, and Definition~\ref{def:F2:pattern} with Lemma~\ref{lem:F2:img} correct, derived again. It confirms Step 7 of the proof of Theorem~\ref{thm:F} in the form of this part, step by step (its Section 4.2); the provenance paragraph of the theorem has the details. With one new program it computed again, from the published lists and node files, every number, table, block string, line range and hash of this part that can be read off these files: 186 checks, no difference (its Section 4.3; in its words, ``It is a check of the text against the published data, by the author of the data''). It compared the paragraphs ``How the lists are enumerated'', ``How the classes are computed'' and ``How it is computed'' with the sources of its programs: ``They say what the programs do'', and ``This is a comparison of a description with the code by the author of the code; it is not an independent check of the code'' (its Section 4.4). What the reading does not cover, by its Section 4.7: a new enumeration of the lists of cases or of their classes by a program written anew; the runs through $G_5$ (the order 48 of the stabilisers and the lists with a second member of kind F) and the programs \file{gcheck.py}, \file{echeck.py}, \file{fswap.py} and \file{freal.py}, which were not run again; the orbits of the 43 placements of Remark~\ref{rem:F2:E43} and the second paragraph of Remark~\ref{rem:F2:exch}; the sentences of the evidence and provenance paragraphs that say what a report of another agent contains (``read, not compared with the reports''); and trees and thresholds. The marks after this reading and after version 3 of the table of versions of Verifier 2: [GAP 1] and [GAP 2] are closed, each now also with an answer of the author of the source; [GAP 3] is narrowed and not closed, because nobody has compared the log in the present archive with the log in the archive that the note of Verifier 2 names. The provenance paragraphs of Theorems~\ref{thm:E} and~\ref{thm:F} say this in full.
```

### 24. `aF2-pairs-EF.tex`: provenance paragraph after Computation comp:F2:Q4: the author's new computation of the value 4774 and of the stabiliser

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (row of comp:F2:Q4) and Section 4.3 (paragraph "Further": f2_values.py); log logs_f2_values.txt ("13440 H_4(Q4*) = 4774 (text: 4774): True")

Old:

```
($\unit H_4(\Qs)=4774$; \file{verification2/paper-stage3-check.md}, Section 2.2).
```

New:

```
($\unit H_4(\Qs)=4774$; \file{verification2/paper-stage3-check.md}, Section 2.2). The structure agent, the author of the two programs, computed for its reading of this part: the value 4774 from the definition, with a new program (\file{f2_values.py}); the block sizes; and that exactly 4 of the 645{,}120 elements of $G_4$ map $\Qs$ to itself, none of them with the exchange (\file{dump_gensE.py} run again, with an output that is equal, byte for byte, to \file{gensE.txt}). This is a computation by the author of the source (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.1 and 4.3).
```

### 25. `aF2-pairs-EF.tex`: provenance paragraph of Section ssec:F2:kindE: the author of the source on the definition of kind E and the lemmas

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, head of Section 4 ("Not mine and read as a second reader: the second form of the definition of kind E ..."), Section 4.1 (rows of def:kindE and of lem:F2:E0 to lem:F2:E0c), Section 4.7 (third item)

Old:

```
Lemma~\ref{lem:F2:Epat} is named there as ``new in the paper'' (\file{verification2/paper-stage3-check.md}, Section 2.2).
```

New:

```
Lemma~\ref{lem:F2:Epat} is named there as ``new in the paper'' (\file{verification2/paper-stage3-check.md}, Section 2.2). The structure agent, the author of \file{structure/theorem-E.md}, read these statements for its reading of this part. The definition is equal to that of its source, ``only words differ''. Lemmas~\ref{lem:F2:E0}, \ref{lem:F2:Epat}, \ref{lem:F2:second}, \ref{lem:Einv} and~\ref{lem:F2:E0c} and Remark~\ref{rem:F2:exch} are correct, derived again; part (b) of Lemma~\ref{lem:F2:E0} and Lemma~\ref{lem:F2:Epat} ``say what my Steps 2 and 6 use without stating it''. The second form of the definition is from a document of the reductions agent, and for it the structure agent is a second reader. Its reading does not cover the second paragraph of Remark~\ref{rem:F2:exch}, on the 11 recorded partitions (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.1 and 4.7).
```

### 26. `aF2-pairs-EF.tex`: provenance paragraph after Remark rem:F2:E43: the author of the table

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (row of rem:F2:E43: "Equal ... Not computed again here") and Section 4.7 (third item)

Old:

```
it did not recompute the 32 orbits there (\file{verification2/paper-stage3-check.md}, Sections 2.2 and 8).
```

New:

```
it did not recompute the 32 orbits there (\file{verification2/paper-stage3-check.md}, Sections 2.2 and 8). The structure agent, the author of the table, found it equal to the table of its source in its reading of this part; it did not compute the table or the orbits again (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.1 and 4.7).
```

### 27. `aF2-pairs-EF.tex`: evidence of Computation comp:F2:F, before "Limits": the author's new computation from the definitions

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (row of def:kindF, comp:F2:F, rem:F2:Fdescr), Section 4.3 (paragraph "Further") and Section 4.7 (second item); log logs_f2_values.txt (two lines "F_1: 13440 H_5 = 586425/124, omega_5 = 331/128, K_5 = 37484529/7936 ... True" and the same for F_2)

Old:

```
Limits: the reports do not say that the source code of these programs was read by a second agent.
```

New:

```
The structure agent, from whom (i) to (iii) are, computed again for its reading of this part, from the definitions and with a new program: the block sizes, that both partitions are pair-free, the three values of (i) for $F_1$ and for $F_2$, and the two lists of the numbers of unbroken pairs, which differ. It did not repeat the run through $G_5$ for the order 48 (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.1 and 4.7; log \file{logs_f2_values.txt}). Limits: the reports do not say that the source code of these programs was read by a second agent.
```

### 28. `aF2-pairs-EF.tex`: provenance paragraph of Section ssec:F2:patterns (Definition def:F2:pattern, Lemma lem:F2:img): the author of the two sources

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (row of def:F2:pattern, lem:F2:img)

Old:

```
Verified by Verifier 2 in its check of the third stage of this paper: ``new statements, right given the lemmas that they cite'' (\file{verification2/paper-stage3-check.md}, Section 2.2).
```

New:

```
Verified by Verifier 2 in its check of the third stage of this paper: ``new statements, right given the lemmas that they cite'' (\file{verification2/paper-stage3-check.md}, Section 2.2). Read by the author of the two sources: ``Assembled from my steps; correct'', derived again; and the numbers of patterns of the five kinds, multiplied by 31, are the numbers of second patterns tested in the logs of its programs (\file{structure/paper-appendices-reading.md}, version 2, Section 4.1).
```

### 29. `aF2-pairs-EF.tex`: evidence (c) of Computation comp:F2:Elists, before "What this does not cover": the author's check of the text against the published lists, its count for Step 4, and its comparison of the description with epat6.cpp

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.3 (first paragraph, items 2 and 3, paragraph "Further"), Section 4.4 (item epat6.cpp and last sentence), Section 4.7 (first item); logs logs_f2_tables.txt ("TOTAL DIFF: 0") and logs_step4_E.txt ("mode ED: ... (pattern, sigma) with conditions 1, 2: 768; of them left out by Step 4 ...: 384 (free label inside T_32: 384); listed: 384, of them with the free label placed by the first pattern: 0"; "list of mode ED: byte for byte the published dpat_ED.txt")

Old:

```
What this does not cover: all enumerations are enumerations of patterns;
```

New:

```
The structure agent, the author of the lists, computed the statements of this computation again from the published lists for its reading of this part, with a new program that takes nothing from the logs of the producing programs: the numbers of cases, the $g$ that occur, the placed labels and blocks, and that in no list two cases have the same node. A run of \file{epat6.cpp} with counters added gives the statement on the 768 pairs for (D): 384 are left out by Step 4 and 384 are listed, and the lists of this run for a top-blind second member and for one of kind D are equal, byte for byte, to the published ones. It compared the paragraph ``How the lists are enumerated'' with \file{epat6.cpp}. This is a check of the text against the published data and a comparison of a description with the code, both by the author of the data and of the code; it is not a new enumeration (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.3, 4.4 and 4.7; logs \file{logs_f2_tables.txt} and \file{logs_step4_E.txt}). What this does not cover: all enumerations are enumerations of patterns;
```

### 30. `aF2-pairs-EF.tex`: evidence (c) of Computation comp:F2:Eclasses, before "Limits": the author's check against the published files

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.3 (item 4) and Section 4.4 (third item)

Old:

```
Limits: as for Computation~\ref{comp:F2:Elists}.
```

New:

```
The structure agent computed again from the published files, for its reading of this part: the numbers and the sizes of the classes; that the member files give these sizes; that the 80 lines are class nodes of their lists, each with the $g$ of its index line; the numbers of placed labels and blocks; and the six rows of Table~\ref{tab:F2:ED}. It compared the paragraph ``How the classes are computed'' with its programs (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.3, item 4, and 4.4). This is a check by the author of the data. Limits: as for Computation~\ref{comp:F2:Elists}.
```

### 31. `aF2-pairs-EF.tex`: provenance paragraph of Theorem thm:E: the theorem read by the author of the source; item 2 of Remark rem:F2:Estruct

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (row of thm:E), Section 4.3 (item 3), Section 4.5 (last item)

Old:

```
The theorem and its proof in the form of this part, Steps 1 to 6, were verified by Verifier 2 in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 2.2).
```

New:

```
The theorem and its proof in the form of this part, Steps 1 to 6, were verified by Verifier 2 in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 2.2). Read by the author of the source: the theorem is equal to that of its note; the proof is correct, derived again; and Step 5 ``adds, rightly, that the removed label is an unplaced label of the node of every listed case and that its partner is placed''. Item 2 of Remark~\ref{rem:F2:Estruct}, which only the structure agent had stated, was computed again from the lists with a new program, by the same agent (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.1, 4.3, item 3, and 4.5).
```

### 32. `aF2-pairs-EF.tex`: provenance paragraph of Theorem thm:E: the mark [GAP 1], answer of the author of the archive

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.5 (item [GAP 1]); verification2/version-coverage.md, version 3, Section 3 (row of structure/theorem-E-logs.zip, unchanged since version 1)

Old:

```
19 of its 20 members are identical to members of the present archive, the checksum file changed, and 2 members were added.
```

New:

```
19 of its 20 members are identical to members of the present archive, the checksum file changed, and 2 members were added. The structure agent, the author of the archive, says how the two came to differ: it replaced the archive when it published version 2 of \file{structure/theorem-E.md}, on 12 November 2026; the members \file{lift_restr_all.py}, \file{logs_lift_restr_all.txt} and \file{SHA256SUMS.txt} are of that time and all other members are earlier; and the archive built from its files has the sha256 of the copy in the folder (\file{structure/paper-appendices-reading.md}, version 2, Section 4.5). This is the statement of the author. The mark is closed, by the comparison of Verifier 2.
```

### 33. `aF2-pairs-EF.tex`: provenance paragraph of Theorem thm:E: the mark [GAP 2], the published count behind the answer of the author

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.3 (paragraph "Further") and Section 4.5 (item [GAP 2]); log logs_step4_E.txt in structure/paper-appendices-reading.zip

Old:

```
The author of the source has confirmed this reading (answer of 18 November 2026, recorded in \file{paper/source-errata.md}).
```

New:

```
The author of the source has confirmed this reading (answer of 18 November 2026, recorded in \file{paper/source-errata.md}). The count behind that answer is published since 19 November 2026: a run of \file{epat6.cpp} with six counters added gives 768 pairs with the two conditions, of which 384 are left out by Step 4 and 384 are listed, none of these with the removed label placed by the first pattern (\file{mk_step4_E.py} and \file{logs_step4_E.txt} in \file{structure/paper-appendices-reading.zip}; \file{structure/paper-appendices-reading.md}, version 2, Sections 4.3 and 4.5). The mark is closed, as before: the numbers of the computation are those of the enumeration of Verifier 2, and the author of the source confirms the reading.
```

### 34. `aF2-pairs-EF.tex`: evidence (c) of Computation comp:F2:Flists, before "Limits": the author's check of the text against the published lists

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.3 (item 5), Section 4.4 (item gpat6.cpp), Section 4.7 (first and second items)

Old:

```
Limits: the verifying report says of the author's programs that ``they were not read and not run.
```

New:

```
The structure agent computed all twelve rows of the table again from the published lists for its reading of this part, with the statement that in no list two cases have the same node, and it compared the paragraph ``How the lists are enumerated'' with \file{gpat6.cpp}. It did not repeat the runs through $G_5$ and did not run \file{gcheck.py} again (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.3, item 5, 4.4 and 4.7). This is a check of the text against the published data by the author of the data, not a new enumeration. Limits: the verifying report says of the author's programs that ``they were not read and not run.
```

### 35. `aF2-pairs-EF.tex`: evidence (c) of Computation comp:F2:Fclasses, before "Limits": the author's check against the published files

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.3 (item 7)

Old:

```
(lines, placed labels, blocks, the 62 labels of $T_{32}$, the removed lines). Limits: as for Computation~\ref{comp:F2:Flists}.
```

New:

```
(lines, placed labels, blocks, the 62 labels of $T_{32}$, the removed lines). The structure agent computed the classes with their sizes, the line ranges of the two node files and the twelve nodes of Table~\ref{tab:F2:FD} again from the published files, for its reading of this part (\file{structure/paper-appendices-reading.md}, version 2, Section 4.3, item 7); a check by the author of the data. Limits: as for Computation~\ref{comp:F2:Flists}.
```

### 36. `aF2-pairs-EF.tex`: evidence (c) of Computation comp:F2:Fswap, before "Limits": the author's reading of fswap.py and of the index fields

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.2 (last paragraph) and Section 4.3 (item 8)

Old:

```
and the classes marked \texttt{needed=no} are 3 and 4''. Limits: as for Computation~\ref{comp:F2:Flists}.
```

New:

```
and the classes marked \texttt{needed=no} are 3 and 4''. The structure agent, the author of \file{fswap.py}, read the program against this computation for its reading of this part: it builds a map with the three properties of Step 7 and stops if the image is not $F_b$ on $T_{32}$ or if a label of the image hyperplane is unplaced. It read the two fields of the index files again: for $F_1F_1$ and for $F_2F_2$ they give an involution of the 21 classes with 17 fixed classes and the pairs (1, 3) and (2, 4), and for $F_1F_2$ and $F_2F_1$ two bijections of the 18 classes that are inverse to each other. It did not run \file{fswap.py} again (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.2 and 4.3, item 8). Limits: as for Computation~\ref{comp:F2:Flists}.
```

### 37. `aF2-pairs-EF.tex`: provenance paragraph of Theorem thm:F: the theorem and Step 7 read by the author of the source (confirmation of Step 7, step by step)

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (rows of thm:F and of Step 7), Section 4.2 (items 1 to 4 and last paragraph), Section 4.5 (first item)

Old:

```
were verified by Verifier 2 in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 2.2). Hashes: Table~\ref{tab:F2:files}. \textbf{[GAP 3]}
```

New:

```
were verified by Verifier 2 in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 2.2). Read by the author of the source: the theorem is ``Equal in content'' to that of its note, and the last paragraph of the theorem and the corollary for the 96 nodes are correct, derived again. Step 7 is ``Rewritten; correct''. The source defines the exchange for the case of a partition and then uses an exchange map for the chosen case of a class, which is a case and not a partition. The structure agent confirms the definition of this part, by three properties that depend on the node only, step by step: the node of a case is $F_a$ on $T_{32}$ and $\mathfrak p$ on $T_g$; an exchange map exists; the image of the node under an exchange map is the node of a case of the list $F_bF_a$; and the claim follows. It read \file{fswap.py} against Computation~\ref{comp:F2:Fswap} and did not run it again (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.1, 4.2 and 4.5). This is a confirmation by the author of the source. The second agent for Step 7 in this form is Verifier 2. Hashes: Table~\ref{tab:F2:files}. \textbf{[GAP 3]}
```

### 38. `aF2-pairs-EF.tex`: provenance paragraph of Theorem thm:F: the mark [GAP 3], answer of the author of the archive; the mark is narrowed and not closed

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.5 (item [GAP 3]); verification2/version-coverage.md, version 3, Section 3 (row of structure/theorem-R-nodes.zip: "kind R; not in the chain of the paper"; unchanged since version 1)

Old:

```
The mark stays open: the table of versions of Verifier 2 names this archive among the archives that changed and gives no comparison of its members; it says of it: ``kind R; not in the chain of the paper'' (\file{verification2/version-coverage.md}, Section 3).
```

New:

```
The table of versions of Verifier 2 names this archive among the archives that changed and gives no comparison of its members; it says of it: ``kind R; not in the chain of the paper'' (\file{verification2/version-coverage.md}, version 3, Section 3; the row is the same since version 1). The structure agent, the author of the archive, answers in its reading of this part: the copy in the folder is a later version of the archive, with 266 files where the version that the note names had 146, put there with later versions of its Theorem R; its member \file{logs_step4.txt} (2{,}885 bytes, sha256 \sha{8cfdd106\ldots 6bd1}) has the lines on the 768 triples; and it did not compare the member with the earlier archive, which it does not hold (\file{structure/paper-appendices-reading.md}, version 2, Section 4.5). So the mark is narrowed and not closed: why the two archives differ is known, by the statement of their author, and nobody has compared the log in the two archives. No statement of this part depends on it.
```

### 39. `aF2-pairs-EF.tex`: provenance paragraph of Section ssec:F2:roots (Corollary cor:F2:roots), last sentence: the structure agent as a second reader

Group: B-aF2. Source of the new facts: structure/paper-appendices-reading.md, version 2, head of Section 4 ("Not mine and read as a second reader: ... the corollary on the roots"), Section 4.1 (row of cor:F2:roots), Section 4.3 (item 9)

Old:

```
and none of them has a half placed direction or a block with both labels of a direction (\file{verification2/paper-stage3-check.md}, Section 2.2).
```

New:

```
and none of them has a half placed direction or a block with both labels of a direction (\file{verification2/paper-stage3-check.md}, Section 2.2). The structure agent, for whom the corollary is not a statement of its own sources, read it as a second reader: correct, derived again from rule (L). It computed the data of the corollary from the node files: in each of the 18 nodes with a free label the partner of the free label is placed in a block other than the home block, and the direction of the free label is the only half placed direction; the nodes have 6 and 8 blocks; and $74+6\cdot5=104$, $84+12\cdot7=168$ (\file{structure/paper-appendices-reading.md}, version 2, Sections 4.1 and 4.3, item 9).
```

### 40. `aF2-pairs-EF.tex`: Section ssec:F2:files, first sentence: the dates of the new rows

Group: B-aF2. Source of the new facts: the rows of the next two replacements

Old:

```
(18 November 2026; the row of the check of the third stage by Verifier 2 is of 19 November 2026)
```

New:

```
(18 November 2026; the rows of the check of the third stage by Verifier 2, of version 3 of its table of versions, and of the reading by the structure agent with its archive are of 19 November 2026)
```

### 41. `aF2-pairs-EF.tex`: Table tab:F2:files: the row of the table of versions, from version 1 to version 3

Group: B-aF2. Source of the new facts: sha256sum and wc -c on verification2/version-coverage.md in the shared folder, 19 November 2026, 01:01 UTC; the two rows of the table that this part cites (Section 3: structure/theorem-E-logs.zip, structure/theorem-R-nodes.zip) compared with version 3: unchanged

Old:

```
\file{verification2/version-coverage.md} (version 1)&17,777&\sha{6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c}\\
```

New:

```
\file{verification2/version-coverage.md} (version 3)&33,451&\sha{d4ea89d61c88ab4593f4ad5074c79910935f23cb47526f5947ca9e3ed3426518}\\
```

### 42. `aF2-pairs-EF.tex`: Table tab:F2:files: new rows for the reading of the structure agent, its archive and three logs

Group: B-aF2. Source of the new facts: sha256sum and wc -c on the copies in the shared folder, 19 November 2026, 01:01 UTC; the three logs hashed after unpacking the archive

Old:

```
\file{verification2/paper-stage3-check.md} (version 1)&31,721&\sha{7a70aafb853c5ea69da43bf6ae8e5564ffc0bd1c24d1094e89d3861be87d822c}\\
```

New:

```
\file{verification2/paper-stage3-check.md} (version 1)&31,721&\sha{7a70aafb853c5ea69da43bf6ae8e5564ffc0bd1c24d1094e89d3861be87d822c}\\
\file{structure/paper-appendices-reading.md} (version 2)&68,935&\sha{1bc0b1ce8234c2087b667955eee4f3bfb46a14f3bfad1c0d2dab3ef3cf646eb4}\\
\file{structure/paper-appendices-reading.zip}&43,298&\sha{0185c20db50dba2fe828f9da0fc78fe5189ae151f2d0a6cf6cc2dd33a2aecf0c}\\
\quad\file{logs_f2_tables.txt}&17,431&\sha{43a4ac8ca374891df36fe6c6670d8fcfd36fafdb82813e9d7ddca314167682a4}\\
\quad\file{logs_f2_values.txt}&299&\sha{eaae65d0ea7e7066cda913ae667ea892522d0887838f0292ee28d9e7b3e1b6d5}\\
\quad\file{logs_step4_E.txt}&1,080&\sha{60f805e362353e97997b6101f914513fd98635126e324b6a9846353efb67d5fc}\\
```

### 43. `s9-status.tex`: Section 9.1, item "Proofs on paper": the structure agent's reading of Appendices D and E is now version 2 of its report

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2 (68,935 bytes, sha256 1bc0b1ce8234c2087b667955eee4f3bfb46a14f3bfad1c0d2dab3ef3cf646eb4), head ("Sections 1 and 2 (Appendices D and E) and the first two items of Section 0 are word for word those of version 1")

Old:

```
(\file{structure/paper-appendices-reading.md}, version 1, sha256 \sha{b77560b9\ldots 3bd5}): Appendix~\ref{app:D} as the author of its source
```

New:

```
(\file{structure/paper-appendices-reading.md}, now version 2 of 19 November 2026, sha256 \sha{1bc0b1ce\ldots 6eb4}; by its head its sections on these two appendices are word for word those of version 1, sha256 \sha{b77560b9\ldots 3bd5}): Appendix~\ref{app:D} as the author of its source
```

### 44. `s9-status.tex`: Section 9.1, item "Proofs on paper", before its last sentence: the reading of Appendices F1 and F2 by the author of their sources, with both roles

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, head (roles; what was read; "I have not read it"), Section 0 (items 3 to 5), Sections 3.2, 3.6, 4.2, 4.3, 4.7

Old:

```
The findings are worked into this version. Sections~\ref{sec:claims} to~\ref{sec:outlook} and Appendices~\ref{app:B}, \ref{app:C} and~\ref{app:J} have not been checked by Verifier 2.
```

New:

```
The findings are worked into this version. Appendices~\ref{app:F1} and~\ref{app:F2} have also been read by the structure agent (version 2 of its report named above, Sections 3 and 4). Its role there is not that of a second agent. It is the author of the main sources of the two appendices and of the programs that produced the lists of cases and the class nodes, and it read the appendices ``as the author of the sources (is every statement the statement of the source?) and, for what the writer of the paper added or took from documents of other agents, as a second reader of the proofs''. Its result: every statement is the statement of its sources, with the same hypotheses, and no error was found. The lemmas that the appendices write out or add were derived again. Two places that Verifier 2 had verified as proofs are confirmed by the author of the sources: the step for one of the three modes of Theorem~\ref{thm:D} that its source had left out, and Step 7 of the proof of Theorem~\ref{thm:F} in the form of this paper. One statement of a computation that is printed in a stronger form than its source has (Computation~\ref{comp:F1:Denum}, item (v)) is true in that form by a proof and a computation of the author; Verifier 2 had computed it in that form before. The tables and numbers of the two appendices were computed again from the published lists of the author. The limits of this reading, as it states them: it is not a new enumeration of the lists of cases by a program written anew; for one of the three modes of Theorem~\ref{thm:D} the class maps were tested on a sample; it does not compare the sentences on reports of other agents with those reports; it says nothing about trees; and it was written without the check of Verifier 2 named before. So for the sources of Appendices~\ref{app:F1} and~\ref{app:F2} the second agent is Verifier 2, and the structure agent adds the statement of the author that the paper says what the sources say. Sections~\ref{sec:claims} to~\ref{sec:outlook} and Appendices~\ref{app:B}, \ref{app:C} and~\ref{app:J} have not been checked by Verifier 2.
```

### 45. `s9-status.tex`: paragraph "Reports that read an earlier version": the table of versions, from version 1 to version 3

Group: C-s9. Source of the new facts: verification2/version-coverage.md, version 3 (33,451 bytes, sha256 d4ea89d61c88ab4593f4ad5074c79910935f23cb47526f5947ca9e3ed3426518), head (dates of the three versions) and Section 6 (the three archives); sha256sum on the three archives in the shared folder (04381ea2...c230, 5071a74b...22bd, 515e6461...f9bf)

Old:

```
\file{verification2/version-coverage.md} (version 1, 18 November 2026, 23:37 UTC; sha256 \sha{6d96e084\ldots d96c}), with its programs and its log of every place that differs in \file{verification2/version-coverage.zip} (sha256 \sha{04381ea2\ldots c230}).
```

New:

```
\file{verification2/version-coverage.md} (version 3 of 19 November 2026, 00:47 UTC; 33{,}451 bytes, sha256 \sha{d4ea89d6\ldots 6518}; version 1 was of 18 November 2026, 23:37 UTC, and version 2 of 19 November 2026, 00:30 UTC), with its programs and its log of every place that differs in \file{verification2/version-coverage.zip} (sha256 \sha{04381ea2\ldots c230}) and, for what the versions 2 and 3 added, in \file{verification2/version-coverage-v2-add.zip} (sha256 \sha{5071a74b\ldots 22bd}) and \file{verification2/version-coverage-v3-add.zip} (sha256 \sha{515e6461\ldots f9bf}).
```

### 46. `s9-status.tex`: paragraph "Reports that read an earlier version": what the table does where a version is not held

Group: C-s9. Source of the new facts: verification2/version-coverage.md, version 3, Section 0 (item 3) and Section 4 (paragraph "Texts recorded in the transcript")

Old:

```
where it does not hold the version read, it says so. The table is a statement of the agent that wrote the reports
```

New:

```
where it does not hold the version read, it says so, and for four such versions it compared the text that the report read, as the transcript of its session records it, with the present text (see below). The table is a statement of the agent that wrote the reports
```

### 47. `s9-status.tex`: paragraph "Reports that read an earlier version": point (3) of the result

Group: C-s9. Source of the new facts: verification2/version-coverage.md, version 3, Section 0 (item 3)

Old:

```
\emph{(3)} Some versions are not comparable; they are listed below.
```

New:

```
\emph{(3)} Some versions are not held as files. For four of them the text that the report read is recorded and was compared with the present text; the others are not comparable. Both groups are listed below.
```

### 48. `s9-status.tex`: paragraph "Reports that read an earlier version": point (4), the parenthesis on the archives of the second level-5 engine (the table is corrected since its version 2)

Group: C-s9. Source of the new facts: verification2/version-coverage.md, version 3, head ("Changes of version 2 against version 1", item 2) and Section 3 (row of the three archives of the literature agent); STATUS-log-continued.md, entry of 19 November 2026, 00:33 UTC ("Row of the kits: ...")

Old:

```
for two kits of the second level-5 engine it says that it cannot show that its copies are those of the day of the report. For these two the table says less than can be said: the two values that it gives as hashes of the archives read are, in the report, the sha256 of two source files, and the members \file{hsearch8.cpp}, \file{hsearch6.cpp} and \file{hsearch2.cpp} of the archives that are in the folder now have exactly the three values and the numbers of lines that the report names for the files it read. This was computed by a sub-agent of the author of this paper and by the orchestrator, not by Verifier 2, which has been asked for a corrected version of the table; the same request names the hash of version 8 of the internal note, which the table calls missing and which the report states.)
```

New:

```
for the archives of the second level-5 engine the report names no hash of an archive, and it names five source files with their hashes. Version 1 of the table had taken two of these values for hashes of archives; this was found by a sub-agent of the author of this paper and by the orchestrator. The table is corrected since its version 2: by a computation of Verifier 2 the five source files that the report read, \file{hsearch8.cpp}, \file{hsearch6.cpp}, \file{hsearch2.cpp}, \file{mklist2.cpp} and \file{mklist3.cpp}, are members of the archives that are in the folder now, with the hashes that the report names, and the first three with its numbers of lines. The same correction gave the table the hash of version 8 of the internal note, which version 1 had called missing and which the report states.)
```

### 49. `s9-status.tex`: paragraph "Reports that read an earlier version", part "What stays open after the table": the four versions that are not held, settled by version 3 of the table, with the limits and the orchestrator's checks

Group: C-s9. Source of the new facts: verification2/version-coverage.md, version 3, Section 0 (item 3), Section 1 (rows of universal-nodes-check, theorem-D-check, omega-check, d5-engine-base-check), Section 4 (paragraph "Texts recorded in the transcript" and the first four rows); STATUS-log-continued.md, entry of 19 November 2026, 00:33 UTC; STATUS-log-3.md, entry of 19 November 2026, 00:55 UTC

Old:

```
\emph{What stays open after the table.} Not comparable, because Verifier 2 does not hold the version that it read, are the following, each with what the table names as covering it. Version 7 of the internal note behind Appendices~\ref{app:E}, \ref{app:F1} and~\ref{app:H}, in which it read Corollary S6: this paper does not use that corollary as a text, and what it uses of it is written out in Appendices~\ref{app:F1} and~\ref{app:H}. Version 9 of the same note, in which it read the source of Lemma~\ref{lem:O} and of Remark~\ref{rem:D:use}: the report read the differences to the present version 10 itself. Version 5 of the document of the second level-5 engine: a comparison of version 4 with the present text is given for information, and that engine is the second engine behind Claims~\ref{C:H5} and~\ref{C:MAX}, not the engine of runs J and K. Four documents that its audit of the overview read on 11 November:
```

New:

```
\emph{Versions that Verifier 2 does not hold, and what the table shows for them.} Four versions that reports of Verifier 2 read are not held as files: the versions 7, 8 and 9 of the internal note behind Appendices~\ref{app:E}, \ref{app:F1} and~\ref{app:H}, and version 5 of the document of the second level-5 engine. Version 1 of the table listed the four as not comparable, and version 2 settled version 8. Version 3 settles all four in one way. The project keeps the transcript of the session of Verifier 2 (a file of 33{,}544{,}218 bytes with the sha256 \sha{d13c74ad\ldots 4033}, by the table), which holds its readings of 12 November 2026. For each of these readings the transcript records the hash of the file, the lines that were read, and the text that the reading returned, printed whole. The table compares this text with the present file. Its results are four. \emph{(a)} Version 7: the report read the part of the section with Corollary S6 that holds the corollary, its proof, its points (a) to (e) and its remarks (1) to (5). The reading that holds them has 104 lines, 23{,}588 bytes, and all of these lines are identical to the lines 648 to 751 of the present text. This paper does not use that corollary as a text, and what it uses of it is written out in Appendices~\ref{app:F1} and~\ref{app:H}. \emph{(b)} Version 8: the section with Corollary S7, statement (T178) and rule (L), 79 lines, 16{,}077 bytes, is equal, byte for byte, to the lines 759 to 837 of the present text, which are that section. In the words of the table: ``So the verdict of Section 6a of \file{theorem-D-check.md} is a verdict on the present wording of Section 4.12.'' \emph{(c)} Version 9: the section with the source of Lemma~\ref{lem:O} and of Remark~\ref{rem:D:use} was read whole, 62 lines. Of these, 60 are identical in the present text, and the differences are the status words of the head line and the four additions of version 10, which the report itself read and names. \emph{(d)} Version 5 of the document of the second level-5 engine: three readings hold every section that the report verified. Sections 2, 3, 4.2 and 4.3 are identical. Every change in Sections 4.1, 5.1, 5.2 and 5.3 is the answer of the author of the document to one of the three remarks of the report. One paragraph of Section 5.5 is new and was read for version 3 of the table; it describes programs, no step of a proof rests on it, and Verifier 2 did not compare it with the code. That engine is the second engine behind Claims~\ref{C:H5} and~\ref{C:MAX}, not the engine of runs J and K. The table sums up: ``there is no section of the addenda or of \file{d5-engine.md} that a verdict of mine covers and that I have not read in its present wording.'' The orchestrator repeated the comparisons (a), (b) and (c) with a script of its own and found the same; it did not repeat (d) (its log: \file{STATUS-log-continued.md}, entry of 19 November 2026, 00:33 UTC, for (b); \file{STATUS-log-3.md}, entry of 19 November 2026, 00:55 UTC, for (a) and (c)). The limits, as the table states them: only the lines that were read are recorded; the four files themselves are not held, so that no hash of an old version can be computed again; that the lines belonged to the file with the stated hash rests on two records of the same path that are 7 to 219 seconds apart; the note of the reading tool on the size of each text is larger than the recorded text by 6 to 102 bytes, a difference that the table cannot derive; and the other lines of the section with Corollary S6, its beginning, which an earlier report read in version 6, and a second checklist at its end, were not read then and are not part of the verdict on that corollary. \emph{What stays not comparable after the table.} Four documents that its audit of the overview read on 12 November 2026 (the versions 1 and 2 of the table said 11 November):
```

### 50. `s9-status.tex`: paragraph "Reports that read an earlier version": the passage "One gap in a text of the chain ..." (written for version 2 of the table) is replaced, its facts now stand in item (b) before

Group: C-s9. Source of the new facts: verification2/version-coverage.md, version 3, Section 4 (row of version 8)

Old:

```
\emph{One gap in a text of the chain was left by version 1 of the table, and version 2 closes it} (\file{verification2/version-coverage.md}, version 2 of 19 November 2026, 00:30 UTC; 23{,}125 bytes, sha256 \sha{6f1b5cdc\ldots 0d3e}). The section of the internal note with Corollary S7, statement (T178) and rule (L) was read by Verifier 2 in version 8 only, and it does not hold that file; version 1 said of the present version 10 that this section ``has not been read by me as a text''. By version 2 the text of the section as Verifier 2 read it on 12 November 2026 is recorded in the transcript of its session (79 lines, 16{,}077 bytes), and it is equal, byte for byte, to the section of the present version 10. The limit that the table states: the hash of version 8 cannot be computed again, because only this section is recorded and not the file. The content of that section in this paper is
```

New:

```
\emph{The section with Corollary S7 in this paper.} Version 1 of the table said of this section, in the present version 10, that it ``has not been read by me as a text''; by item (b) above that gap is closed, with the limits stated there. The content of that section in this paper is
```

### 51. `s9-status.tex`: Section 9.6, paragraph "The third column": a row can name the author of the source after another state

Group: C-s9. Source of the new facts: the rows of Appendices D, F1 and F2 of the table; structure/paper-appendices-reading.md, version 2, head (roles)

Old:

```
\emph{None, none ordered}. In addition each of Appendices
```

New:

```
\emph{None, none ordered}. Where a row says ``Read by the structure agent as the author of the source'', or names it as the author of a list or of a value, the author of the internal document behind the text has compared the text with that document. This is a statement of the author and not a check by a second agent; it stands after the state of the row and does not change it. In addition each of Appendices
```

### 52. `s9-status.tex`: Section 9.6, paragraph "The third column": the ordered reading of Appendices F1 and F2 exists

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, head (date 2026-11-19); file time of the document in the shared folder (19 November 2026, 00:29 UTC)

Old:

```
and a reading of Appendices~\ref{app:F1} and~\ref{app:F2} by the structure agent (its record of 18 November 2026).
```

New:

```
and a reading of Appendices~\ref{app:F1} and~\ref{app:F2} by the structure agent (its record of 18 November 2026). That reading exists since 19 November 2026; it is version 2 of the report on Appendices~\ref{app:D} and~\ref{app:E} that is named below.
```

### 53. `s9-status.tex`: Section 9.6, paragraph "The third column", list of the reports: the structure agent's reading in version 2, with its sha256 and both roles

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2 (68,935 bytes, sha256 1bc0b1ce8234c2087b667955eee4f3bfb46a14f3bfad1c0d2dab3ef3cf646eb4), head (roles)

Old:

```
the structure agent's reading of Appendices~\ref{app:D} and~\ref{app:E}, \file{structure/paper-appendices-reading.md}, version 1 (\sha{b77560b9\ldots 3bd5}), which read Appendix~\ref{app:D} as the author of its source and Appendix~\ref{app:E} as a second reader, and which announces the reading of Appendices~\ref{app:F1} and~\ref{app:F2} for its version 2;
```

New:

```
the structure agent's reading of Appendices~\ref{app:D}, \ref{app:E}, \ref{app:F1} and~\ref{app:F2}, \file{structure/paper-appendices-reading.md}, version 2 of 19 November 2026 (\sha{1bc0b1ce\ldots 6eb4}; 68{,}935 bytes; version 1, \sha{b77560b9\ldots 3bd5}, had Appendices~\ref{app:D} and~\ref{app:E} only, and its sections on them are unchanged), which read Appendix~\ref{app:D} as the author of its source, Appendix~\ref{app:E} as a second reader, and Appendices~\ref{app:F1} and~\ref{app:F2} as the author of their main sources and of the programs that produced the lists of cases and the class nodes and, for what the writer of the paper added or took from documents of other agents, as a second reader of the proofs;
```

### 54. `s9-status.tex`: Section 9.6, paragraph "Which text the reports read": the text that the structure agent's reading of Appendices F1 and F2 read

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, head (sha256 73a3e302... and ced5bd0e... of the two source files; "I have not read it"); verification2/paper-stage3-check.md, head (the same two values); sha256sum on the two files of paper/paper-src.zip

Old:

```
Verifier 2's check of stage 3 read the source files of stage 3, of 18 November 2026, 22:34 UTC.
```

New:

```
Verifier 2's check of stage 3 read the source files of stage 3, of 18 November 2026, 22:34 UTC. The structure agent's reading of Appendices~\ref{app:F1} and~\ref{app:F2} read the same two files (the two reports name the same sha256 values), and it was written without the check of Verifier 2, which its author had not read.
```

### 55. `s9-status.tex`: Section 9.6, paragraph "Which text the reports read", after its last sentence: the limits of the structure agent's reading of Appendices F1 and F2

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 0 (fifth item), Sections 3.2 (mode DD), 3.6, 4.4 (last sentence), 4.7

Old:

```
It does not verify Assumption~\ref{ass:G:checker}. And it did not compare the PDF with the source word by word.
```

New:

```
It does not verify Assumption~\ref{ass:G:checker}. And it did not compare the PDF with the source word by word. Where a row of Appendices~\ref{app:F1} and~\ref{app:F2} names the structure agent, the limits of its reading apply. It is a reading by the author of the sources and of the programs. It is not a new enumeration of the lists of cases. For the mode DD of Theorem~\ref{thm:D} it tested the class maps on a sample, and it did not compute the classes of that mode, the exchange or the 1{,}013 children again. It did not repeat the runs through $G_5$ of Appendix~\ref{app:F2}. Where it compared a description of a program with the program, the program is its own. And it did not compare the sentences on reports of other agents with those reports.
```

### 56. `s9-status.tex`: table of Section 9.6, row F1a, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (first row) and Section 4.1 (first row)

Old:

```
(Sections 2.1 and 2.2: verified as proofs). Ordered, not there: the structure agent's reading.\\
```

New:

```
(Sections 2.1 and 2.2: verified as proofs). Read by the structure agent as the author of the sources: \file{structure/paper-appendices-reading.md}, version 2 (``Written out; correct'', derived again; its sources use these facts in a sentence each).\\
```

### 57. `s9-status.tex`: table of Section 9.6, row F1b, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of comp:F1:zero, lem:F1:zero) and Section 3.4 (item 1, part C)

Old:

```
(Section 2.1: verified as a proof, given Computation~\ref{comp:F1:zero}, which it computed again). Ordered, not there: the structure agent's reading.\\
```

New:

```
(Section 2.1: verified as a proof, given Computation~\ref{comp:F1:zero}, which it computed again). Read by the structure agent as the author of the source: \file{structure/paper-appendices-reading.md}, version 2 (the proof derived again; the eight systems from a second implementation of its own).\\
```

### 58. `s9-status.tex`: table of Section 9.6, row F1c, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of def:kindD to lem:F1:Dref)

Old:

```
(Section 2.1: the reference form of kind D, verified as a proof). Ordered, not there: the structure agent's reading.\\
```

New:

```
(Section 2.1: the reference form of kind D, verified as a proof). Read by the structure agent as the author of the source: \file{structure/paper-appendices-reading.md}, version 2 (derived again; the count of 6 of the 48 maps stated as computed).\\
```

### 59. `s9-status.tex`: table of Section 9.6, row F1d, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (rows of lem:F1:Dmaps and of thm:D) and Section 3.2

Old:

```
Theorem~\ref{thm:D}, Steps 1 to 5, with the exchange in Step 4). Ordered, not there: the structure agent's reading.\\
```

New:

```
Theorem~\ref{thm:D}, Steps 1 to 5, with the exchange in Step 4). Read by the structure agent as the author of the source: \file{structure/paper-appendices-reading.md}, version 2, Sections 3.1 and 3.2 (``My source gives no argument for the mode QD; the appendix does, and it is correct''; computed by it on all 4{,}608 cases of that mode; Step 4 ``writes out my bracket''; the proof of the theorem derived again). The second agent for these arguments is Verifier 2; the author of the source confirms them.\\
```

### 60. `s9-status.tex`: table of Section 9.6, row F1e, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, head of Section 3 ("Not mine: rule (L) ..., which I read as a second reader") and Section 3.1 (row of def:F1:children, lem:ruleL)

Old:

```
the children and the two formulas for their number computed again, without a deviation). Ordered, not there: the structure agent's reading.\\
```

New:

```
the children and the two formulas for their number computed again, without a deviation). Read by the structure agent as a second reader, because rule (L) is not from its documents: \file{structure/paper-appendices-reading.md}, version 2 (``Correct'', derived again for one label, for two labels and for the count; it did not build the 1{,}013 children again).\\
```

### 61. `s9-status.tex`: table of Section 9.6, row F1f, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of thm:PP, thm:UV, cor:F1:PPUV, rem:F1:PPUV: "Equal")

Old:

```
it names no computation of its own for the map of item (3)). Ordered, not there: the structure agent's reading.\\
```

New:

```
it names no computation of its own for the map of item (3)). Read by the structure agent as the author of the source: \file{structure/paper-appendices-reading.md}, version 2 (the remark stands in the row of the two theorems, which it finds equal to its source; it names no computation for the remark).\\
```

### 62. `s9-status.tex`: table of Section 9.6, row F1g, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of def:F1:children, lem:ruleL, rem:F1:ruleL, comp:F1:children)

Old:

```
among what it verified). Ordered, not there: the structure agent's reading.\\
```

New:

```
among what it verified). Read by the structure agent as a second reader: \file{structure/paper-appendices-reading.md}, version 2 (the remark stands in the row of rule (L), which it finds correct; the converse is not named there).\\
```

### 63. `s9-status.tex`: table of Section 9.6, row F1h, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (rows of comp:F1:PP and of comp:F1:children), Section 3.4 (item 4 (a)), Section 3.5 (list (c), items 7 and 8), Section 3.6

Old:

```
it says nothing on the sentence that the 1{,}528 nodes are pairwise different). Ordered, not there: the structure agent's reading. For the number 65
```

New:

```
it says nothing on the sentence that the 1{,}528 nodes are pairwise different). Read by the structure agent, the author of the list, which counted on its own list: \file{structure/paper-appendices-reading.md}, version 2, Sections 3.1 and 3.4 (the numbers for each $g$ are right; all 1{,}528 nodes are different; the numbers 65 and 113 are also its count; the split $33+21+11$ is not named; the children were not built again). For the number 65
```

### 64. `s9-status.tex`: table of Section 9.6, row F1i, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (row of comp:F1:Dclass), Section 3.5 (item 12), Section 3.6

Old:

```
(no block of the 178 nodes has both labels of a direction). Ordered, not there: the structure agent's reading. For the last sentence
```

New:

```
(no block of the 178 nodes has both labels of a direction). Read by the structure agent, the one producer of item (ii): \file{structure/paper-appendices-reading.md}, version 2, Sections 3.1, 3.5 and 3.6 (the description of the computation is that of its programs, and the table of the counts equals its log; it did not compute the classes of the mode DD or the exchange again). For the last sentence
```

### 65. `s9-status.tex`: table of Section 9.6, row F1j, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (rows of def:Qbar with lem:F1:Qinv, of def:F1:PPconf and def:F1:UVconf, of def:kindD with lem:F1:Dinv, of def:F1:Dcase)

Old:

```
and it names the two invariance lemmas). Ordered, not there: the structure agent's reading.\\
```

New:

```
and it names the two invariance lemmas). Read by the structure agent as the author of the sources: \file{structure/paper-appendices-reading.md}, version 2 (the definitions are equal to the conditions of its sources; the lemmas derived again).\\
```

### 66. `s9-status.tex`: table of Section 9.6, row F2a, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, head of Section 4 and Section 4.1 (row of lem:F2:E0 to lem:F2:E0c)

Old:

```
and the second form, verified as proofs). Ordered, not there: the structure agent's reading.\\
```

New:

```
and the second form, verified as proofs). Read by the structure agent, as the author of the source of kind E and, for the second form, as a second reader: \file{structure/paper-appendices-reading.md}, version 2 (correct, derived again; the two statements that are new ``say what my Steps 2 and 6 use without stating it'').\\
```

### 67. `s9-status.tex`: table of Section 9.6, row F2b, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (rows of thm:E and of thm:F)

Old:

```
Steps 1 to 7, verified as proofs). Ordered, not there: the structure agent's reading.\\
```

New:

```
Steps 1 to 7, verified as proofs). Read by the structure agent as the author of the two sources: \file{structure/paper-appendices-reading.md}, version 2 (equal to the sources; the proofs derived again; the sentence on the names of the two hyperplanes correct, ``and this form is the one that is used'').\\
```

### 68. `s9-status.tex`: table of Section 9.6, row F2c, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (rows of thm:F and of Step 7), Section 4.2

Old:

```
and the corollary, verified as proofs). Ordered, not there: the structure agent's reading.\\
```

New:

```
and the corollary, verified as proofs). Read by the structure agent as the author of the source: \file{structure/paper-appendices-reading.md}, version 2, Section 4.2 (``Rewritten; correct'': the definition of the exchange map by three properties is confirmed step by step; the corollary for the 96 nodes is correct; its program for the exchange was read and not run again). The second agent for Step 7 in this form is Verifier 2; the author of the source confirms it.\\
```

### 69. `s9-status.tex`: table of Section 9.6, row F2d, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (row of def:F2:pattern, lem:F2:img)

Old:

```
(Section 2.2: ``new statements, right given the lemmas that they cite''). Ordered, not there: the structure agent's reading.\\
```

New:

```
(Section 2.2: ``new statements, right given the lemmas that they cite''). Read by the structure agent as the author of the two sources: \file{structure/paper-appendices-reading.md}, version 2 (``Assembled from my steps; correct'', derived again).\\
```

### 70. `s9-status.tex`: table of Section 9.6, row F2e, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (row of lem:F2:E0 to lem:F2:E0c, which names rem:F2:exch) and Section 4.7 (third item)

Old:

```
The fact of the second paragraph is not named in that report. Ordered, not there: the structure agent's reading.\\
```

New:

```
The fact of the second paragraph is not named in that report. Read by the structure agent as the author of the source: \file{structure/paper-appendices-reading.md}, version 2 (the remark is correct, derived again; the second paragraph is not covered by that reading).\\
```

### 71. `s9-status.tex`: table of Section 9.6, row F2f, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.1 (row of comp:F2:Q4) and Section 4.3 (paragraph "Further")

Old:

```
(Section 2.2: the value 4774 computed again). Ordered, not there: the structure agent's reading.\\
```

New:

```
(Section 2.2: the value 4774 computed again). Computed again by the structure agent, from whom the value is, from the definition and with a new program: \file{structure/paper-appendices-reading.md}, version 2, Sections 4.1 and 4.3.\\
```

### 72. `s9-status.tex`: table of Section 9.6, row F2g, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.3 (items 3 and 6) and Section 4.5 (last item)

Old:

```
with the free label unplaced). Ordered, not there: the structure agent's reading.\\
```

New:

```
with the free label unplaced). Read by the structure agent, from whom the first sentence of the item is: \file{structure/paper-appendices-reading.md}, version 2, Sections 4.3 and 4.5 (the items of the two remarks computed again from the lists with a new program, ``by the same agent'').\\
```

### 73. `s9-status.tex`: table of Section 9.6, row F2h, third column

Group: C-s9. Source of the new facts: structure/paper-appendices-reading.md, version 2, head of Section 4, Section 4.1 (row of cor:F2:roots), Section 4.3 (item 9)

Old:

```
its own roots of the two families in its list of the 1{,}306 roots). Ordered, not there: the structure agent's reading.\\
```

New:

```
its own roots of the two families in its list of the 1{,}306 roots). Read by the structure agent as a second reader: \file{structure/paper-appendices-reading.md}, version 2 (correct, derived again from rule (L); the data of the 18 nodes with a free label and the numbers 104 and 168 computed from the node files).\\
```

### 74. `aG-trees.tex`: provenance paragraph of Section sec:G:D, the sentence that closes [GAP 1]: citation of the table of versions, from version 1 to version 3

Group: D-versions. Source of the new facts: verification2/version-coverage.md, version 3 (sha256 d4ea89d61c88ab4593f4ad5074c79910935f23cb47526f5947ca9e3ed3426518), Section 1, rows of reductions/d6-light.md (shallow-search-check: "Version 6 to present: 4a.1 to 4a.6 ... identical"; "Version 7 to present: 2 places in the whole document (86 words: the change note)"; shallow-addenda-check: "7 and 8 ... present text"): the same as in version 1

Old:

```
(\file{verification2/version-coverage.md}, version 1, \sha{6d96e084}, Section 1): the present file is the text
```

New:

```
(\file{verification2/version-coverage.md}, version 3, \sha{d4ea89d6}, Section 1; these rows are the same since version 1): the present file is the text
```

### 75. `aG-trees.tex`: provenance paragraph of Section sec:G:R (rule (R)): Section 4.12 of the addenda, from version 2 to version 3 of the table of versions, with the limits and the orchestrator's check

Group: D-versions. Source of the new facts: verification2/version-coverage.md, version 3, Section 1 (row of theorem-D-check, Section 6a) and Section 4 (paragraph "Texts recorded in the transcript", row of version 8); STATUS-log-continued.md, entry of 19 November 2026, 00:33 UTC

Old:

```
Verifier 2 does not hold the file of version 8. Version 2 of its table of versions (19 November 2026) shows that the text which it read is the present text: Section 4.12 as it read it on 12 November 2026 is recorded in the transcript of its session (79 lines, 16{,}077 bytes), and it is equal, byte for byte, to Section 4.12 of the present version 10 (\file{verification2/version-coverage.md}, version 2, Sections 1 and 4). So this gap is closed, with the limit that the table states: the hash of version 8 cannot be computed again, because only this section is recorded and not the file. For rule (R)
```

New:

```
Verifier 2 does not hold the file of version 8. Its table of versions, in version 3 of 19 November 2026, shows that the text which it read is the present text: Section 4.12 as it read it on 12 November 2026 is recorded in the transcript of its session (79 lines, 16{,}077 bytes, sha256 \sha{0562ecd3}\dots\sha{11fa}), and it is equal, byte for byte, to the lines 759 to 837 of the present version 10, which are Section 4.12 there. In the words of the table: ``So the verdict of Section 6a of \file{theorem-D-check.md} is a verdict on the present wording of Section 4.12'' (\file{verification2/version-coverage.md}, version 3, Sections 1 and 4). The orchestrator checked this with a script of its own, with the same result (\file{STATUS-log-continued.md}, entry of 19 November 2026, 00:33 UTC). So this gap is closed, with the limits that the table states: only the lines that were read are recorded; the file of version 8 is not held, so that its hash cannot be computed again; and that the text read belonged to the file with that hash rests on two records of the same path, 7 seconds apart, and on a message of Verifier 2 of the same hour. For rule (R)
```

### 76. `aG-trees.tex`: Table tab:G:sources, caption: version 3 of the table of versions

Group: D-versions. Source of the new facts: the next two replacements

Old:

```
of version 2 of its table of versions, and of the archive with its Python function are of 19 November 2026.
```

New:

```
of version 3 of its table of versions, and of the archive with its Python function are of 19 November 2026.
```

### 77. `aG-trees.tex`: Table tab:G:sources: the row of the table of versions, from version 1 to version 3

Group: D-versions. Source of the new facts: sha256sum and wc -c on verification2/version-coverage.md in the shared folder, 19 November 2026, 01:01 UTC (33,451 bytes); the rows of the table that Appendix G cites (Section 1: d6-light.md, the addenda in version 1, corollary-S9.md; Sections 1 and 4: Section 4.12 of the addenda) compared with version 3

Old:

```
\path{verification2/version-coverage.md}&1&17{,}777&\texttt{6d96e0841eec3fc467429983084ef50e\allowbreak 25c04c1b764ef04308b0e02d1c6cd96c}\\
```

New:

```
\path{verification2/version-coverage.md}&3&33{,}451&\texttt{d4ea89d61c88ab4593f4ad5074c79910\allowbreak 935f23cb47526f5947ca9e3ed3426518}\\
```

### 78. `aG-trees.tex`: Table tab:G:sources: the row of version 2 of the table of versions is taken out (version 2 is no longer the file of the folder)

Group: D-versions. Source of the new facts: the replacement before

Old:

```
\path{verification2/version-coverage.md}&2&23{,}125&\texttt{6f1b5cdc8266e3e083788933d25e5797\allowbreak fb42bc83db21959ff63e68aaf82f0d3e}\\
\path{verification2/structure-theorem-check-code.zip}&&44{,}043&
```

New:

```
\path{verification2/structure-theorem-check-code.zip}&&44{,}043&
```

### 79. `aG-notes.md`: list (b), item "Versions that the verifying reports read", last sentence: the comparisons that exist now

Group: D-versions. Source of the new facts: verification2/version-coverage.md, version 3, Section 1 (rows of the addenda in version 1, of d6-light.md, of corollary-S9.md, of theorem-D-check) and Section 4 (row of version 8)

Old:

```
No report shows it by a comparison, except `S0-hypothesis-check.md`, item 3, for Lemma S0 alone.
```

New:

```
No report shows it by a comparison, except `S0-hypothesis-check.md`, item 3, for Lemma S0 alone. **State on 19 November 2026:** the table of versions of Verifier 2 shows it by comparisons (`verification2/version-coverage.md`, version 3, 33,451 bytes, sha256 d4ea89d61c88ab4593f4ad5074c79910935f23cb47526f5947ca9e3ed3426518). Addenda against version 1: Section 1.1 identical, Section 1.2 one place (the explicit $\tau_N$), Section 4.2 two insertions. `d6-light.md`: Sections 4a.1 to 4a.6 identical from version 6 to the present file. `corollary-S9.md`: Sections 1 to 4 identical in versions 1 and 2. Section 4.12 of the addenda: the text that `theorem-D-check.md`, Section 6a, read in version 8 is recorded in the transcript of Verifier 2's session (79 lines, 16,077 bytes) and is equal, byte for byte, to lines 759 to 837 of version 10; the orchestrator checked this with a script of its own (`STATUS-log-continued.md`, entry of 19 November 2026, 00:33 UTC). Limits of the last point: only the lines read are recorded; the file of version 8 is not held and its hash cannot be recomputed.
```

### 80. `aG-notes.md`: list (c), item 7: no longer the author's statement only

Group: D-versions. Source of the new facts: the replacement before

Old:

```
are unchanged in version 10: the author's statement only (see list (b)).
```

New:

```
are unchanged in version 10: the author's statement only (see list (b)). Since 19 November 2026 this is shown by comparisons of Verifier 2, with the limits named in list (b).
```

### 81. `aH-level6.tex`: provenance paragraph of Lemma lem:I: citation of the table of versions, from version 1 to version 3

Group: D-versions. Source of the new facts: verification2/version-coverage.md, version 3, Section 1, row of reductions/corollary-S9.md ("1, 2, 3, 4 (...): identical. 0: 6 places (decimals, "=" replaced by "<"). 5: 13 (the inserted "Remark (Verifier 2)"; decimals). 6: 4 (status)"): the same as in version 1

Old:

```
(\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Section 1) has the same result for these four sections
```

New:

```
(\file{verification2/version-coverage.md}, version 3, sha256 \sha{d4ea89d6\ldots 6518}, Section 1; this row is the same since version 1) has the same result for these four sections
```

### 82. `aH-level6.tex`: provenance paragraph with Lemma lem:H:4725 (reformulation [R H.4]): the versions 7 and 8 of the addenda are no longer "not comparable"; the sentence "This gap is open"

Group: D-versions. Source of the new facts: verification2/version-coverage.md, version 3, Section 0 (item 3), Section 1 (rows of universal-nodes-check and of theorem-D-check), Section 4 (paragraph "Texts recorded in the transcript", rows of the versions 7 and 8); STATUS-log-continued.md, entry of 19 November 2026, 00:33 UTC; STATUS-log-3.md, entry of 19 November 2026, 00:55 UTC

Old:

```
Verifier 2 does not hold the versions 7 and 8, and its table of versions lists both as not comparable (\file{verification2/version-coverage.md}, Sections 1 and 4). For Section 4.11 it compared version 6 with the present text: 82 places with 5{,}061 words differ, because the section was rewritten in version 7 around Corollary S6. Section 4.12 (Corollary S7, statement (T178), rule (L)) was new in version 8, and of it the table says: ``Section 4.12 of version 10 has not been read by me as a text.'' This gap is open; it is the one section of which the table says so. What the table names as covering the two cases: this paper does not use Corollaries S6 and S7 as texts, and what it uses of the two sections is written out in the paper.
```

New:

```
Verifier 2 does not hold the files of the versions 7 and 8. Its table of versions, in version 3 of 19 November 2026, compares instead the texts that the two reports read, which the transcript of its session of 12 November 2026 records as the readings returned them (\file{verification2/version-coverage.md}, version 3, sha256 \sha{d4ea89d6\ldots 6518}, Sections 1 and 4). Of Section 4.11 the report read, in version 7, the part with Corollary S6, its proof, its points (a) to (e) and its remarks (1) to (5): 104 lines, all identical to the lines 648 to 751 of the present text. (The section as a whole was rewritten in version 7 around that corollary; against version 6 the present text differs in 82 places with 5{,}061 words.) Section 4.12 (Corollary S7, statement (T178), rule (L)) was new in version 8. The text that the report read, 79 lines, is equal, byte for byte, to the lines 759 to 837 of the present text, which are that section; in the words of the table, the verdict of Section 6a of the report ``is a verdict on the present wording of Section 4.12''. The orchestrator repeated both comparisons with a script of its own (\file{STATUS-log-continued.md}, entry of 19 November 2026, 00:33 UTC, for Section 4.12; \file{STATUS-log-3.md}, entry of 19 November 2026, 00:55 UTC, for Section 4.11). So the gap that the earlier versions of the table left here is closed, with the limits that the table states: only the lines that were read are recorded; the files of the versions 7 and 8 are not held, so that their hashes cannot be computed again; and the other lines of Section 4.11, its beginning and a second checklist at its end, are not part of the verdict on Corollary S6. Apart from this, this paper does not use Corollaries S6 and S7 as texts, and what it uses of the two sections is written out in the paper.
```

### 83. `aH-level6.tex`: the same provenance paragraph: the sentence "no report of the third stage was in the folder when this was written"

Group: D-versions. Source of the new facts: verification2/paper-stage3-check.md (sha256 7a70aafb853c5ea69da43bf6ae8e5564ffc0bd1c24d1094e89d3861be87d822c), Sections 0 and 2.1

Old:

```
are in Appendix~\ref{app:F1}, for which the table names the third stage of that check; no report of the third stage was in the folder when this was written.
```

New:

```
are in Appendix~\ref{app:F1}, which Verifier 2 verified as proofs in the third stage of that check, on 19 November 2026 (\file{verification2/paper-stage3-check.md}, Section 2.1).
```

### 84. `aD-topblind.tex`: provenance paragraph of Remark rem:D:use: version 9 of the addenda is no longer "not comparable"

Group: D-versions. Source of the new facts: verification2/version-coverage.md, version 3, Section 1 (row of omega-check) and Section 4 (paragraph "Texts recorded in the transcript", row of version 9); STATUS-log-3.md, entry of 19 November 2026, 00:55 UTC

Old:

```
Verifier 2 does not hold version 9; its table of versions lists it as not comparable and names that Section 8a as what covers it (\file{verification2/version-coverage.md}, version 1, sha256 \sha{6d96e084\ldots d96c}, Sections 1 and 4).
```

New:

```
Verifier 2 does not hold the file of version 9. Its table of versions, in version 3 of 19 November 2026, compares the text of Section 4.13 that the report read in version 9, which the transcript of its session records whole (62 lines), with the present text: 60 of the 62 lines are identical, and the differences are the status words of the head line and the four additions of version 10 that Section 8a of the report names. By the table the sentence of the report that is quoted above ``is confirmed by this comparison'' (\file{verification2/version-coverage.md}, version 3, sha256 \sha{d4ea89d6\ldots 6518}, Sections 1 and 4). The orchestrator repeated the comparison with a script of its own (\file{STATUS-log-3.md}, entry of 19 November 2026, 00:55 UTC). The limits that the table states: only the lines that were read are recorded, and the file of version 9 is not held, so that its hash cannot be computed again.
```

### 85. `aF1-notes.md`: list (b), [GAP 1]: state after the table of versions (version 3) and after the reading of the author of the note

Group: F-notes. Source of the new facts: verification2/version-coverage.md, version 3, Section 1 (row of structure/universal-nodes-D.md) and Section 3; structure/paper-appendices-reading.md, version 2, Section 3.5

Old:

```
Verifier 2 did not read it. Its own enumeration of the three lists does not depend on it.
```

New:

```
Verifier 2 did not read it. Its own enumeration of the three lists does not depend on it.
  - **State on 19 November 2026: narrowed, not closed.** The table of versions of Verifier 2 (`verification2/version-coverage.md`, version 3, sha256 d4ea89d61c88ab4593f4ad5074c79910935f23cb47526f5947ca9e3ed3426518, Sections 1 and 3) compares version 2 of the note with version 3, word by word: Sections 1, 2, 3, 5, 6, 8, 9 identical; Section 4: 11 places; Section 7: 4 places; the six node files identical. The structure agent, as the author of the note, states the same differences and says "Nothing of the changed sentences is used by a statement of the appendix" (`structure/paper-appendices-reading.md`, version 2, sha256 1bc0b1ce8234c2087b667955eee4f3bfb46a14f3bfad1c0d2dab3ef3cf646eb4, Section 3.5). The author of a note is not a second reader of it: the changed text of Section 4 is still unread by a second agent. The text says so at the three places.
```

### 86. `aF1-notes.md`: list (b), [GAP 2]: state

Group: F-notes. Source of the new facts: verification2/paper-stage3-check.md, Section 2.1; structure/paper-appendices-reading.md, version 2, Sections 3.1 and 3.2

Old:

```
I also checked by program that the 22 maps take the 4,608 listed cases to listed cases and free labels to free labels (list (e), item 4).
```

New:

```
I also checked by program that the 22 maps take the 4,608 listed cases to listed cases and free labels to free labels (list (e), item 4). **State on 19 November 2026: closed.** Verifier 2 verified the proof of the text in its check of stage 3 (`verification2/paper-stage3-check.md`, Section 2.1: "the place marked GAP 2 is closed by a proof"). The structure agent, the author of the source, confirms it ("My source gives no argument for the mode QD; the appendix does, and it is correct"; "It is also the argument my sentence relied on"; "the source should have said so") and computed it on all 4,608 cases under the 22 maps, 101,376 images (`structure/paper-appendices-reading.md`, version 2, Sections 3.1 and 3.2). The second agent is Verifier 2; the author confirms.
```

### 87. `aF1-notes.md`: list (b), [GAP 3]: state

Group: F-notes. Source of the new facts: verification2/paper-stage3-check.md, Section 2.1 (rule (L) and the remarks verified); structure/paper-appendices-reading.md, version 2, Section 3.1 (row of lem:ruleL, rem:F1:ruleL)

Old:

```
and the converse is stated in the remark with its one-line reason. No proof uses more than the lemma.
```

New:

```
and the converse is stated in the remark with its one-line reason. No proof uses more than the lemma.
  - **State on 19 November 2026: unchanged.** The mark notes a difference of wording between four sources. Lemma `lem:ruleL` and the remark are verified by Verifier 2 in stage 3 and were read by the structure agent as a second reader ("Correct"); neither report changes the wording of a source.
```

### 88. `aF1-notes.md`: list (b), [GAP 4]: state

Group: F-notes. Source of the new facts: verification2/version-coverage.md, version 3, Section 1 (row of designs/kindD-tree-rules.md), Section 4 (rows of version 8 and of the first versions of two notes); verification2/paper-stage3-check.md, Section 2.1; structure/paper-appendices-reading.md, version 2, Section 3.1

Old:

```
so what was verified can be read from the report. The proof of Lemma `lem:ruleL` in the text is complete by itself.
```

New:

```
so what was verified can be read from the report. The proof of Lemma `lem:ruleL` in the text is complete by itself. **State on 19 November 2026: closed for rule (L) as a statement with a proof; not closed for the designs agent's note as a text.** Verified by Verifier 2 in three texts: in its own words in `theorem-D-check.md`, Section 7; in the present wording of Section 4.12 of the addenda (the text that its Section 6a read in version 8 is recorded and is equal, byte for byte, to lines 759 to 837 of version 10: `verification2/version-coverage.md`, version 3, Sections 1 and 4; limits: only the lines read are recorded, the file of version 8 is not held, its hash cannot be recomputed); and in the form of the appendix (`verification2/paper-stage3-check.md`, Section 2.1). The structure agent read the lemma as a second reader ("Correct"; rule (L) is not from its documents). What stays: version 3 of the table still lists the first version of `designs/kindD-tree-rules.md` (37d86c79...baba) as not held ("no verdict rests on their wording"), and Section 7 of the present note was not read as a text by Verifier 2.
```

### 89. `aF1-notes.md`: list (b), [GAP 5]: state

Group: F-notes. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 3.1 (rows of def:Qbar and of def:kindD)

Old:

```
Differences of wording between `structure/paper-kinds.md` (used for the definitions, as instructed) and the other sources. No difference in the sets defined.
```

New:

```
Differences of wording between `structure/paper-kinds.md` (used for the definitions, as instructed) and the other sources. No difference in the sets defined. **State on 19 November 2026: unchanged.** The structure agent, the author of `lift-lemma.md`, `universal-nodes-D.md` and `paper-kinds.md`, finds the definitions of the text equal to its own ("Equal: (Q1), (Q2) with four different blocks are my (i), (ii), (iii)"; "Equal ((D1), (D2))": `structure/paper-appendices-reading.md`, version 2, Section 3.1). Verifier 2 verified the definitions with their lemmas in stage 3.
```

### 90. `aF1-notes.md`: list (b), after item 18: the answers of the author of the sources to the items 6 to 9, 12 and 14 and to list (c), items 7 and 8

Group: F-notes. Source of the new facts: structure/paper-appendices-reading.md, version 2, Sections 3.3, 3.4 (item 4), 3.5 and 4.6; log logs_f1_nodes_distinct.txt and logs_f1_group22.txt in structure/paper-appendices-reading.zip

Old:

```
speaks of "the three conditions of Definition `def:Qbar`"; the definition has (Q1), (Q2) and the requirement of four different blocks.
```

New:

```
speaks of "the three conditions of Definition `def:Qbar`"; the definition has (Q1), (Q2) and the requirement of four different blocks.

Answers of the author of the sources to items of this list (`structure/paper-appendices-reading.md`, version 2 of 19 November 2026, Sections 3.3 to 3.5 and 4.6; they are statements of the author, not of a second agent):

- Item 6: the writer's reading is right; the line is a correct output of a test that was written before the cases with $\ell=\ell'$ were counted separately.
- Item 7: its six maps of the reference plane that keep the top include the identity.
- Item 8: the statement is true and is now computed: the 22 maps generate a group of 196,608 elements, which is the order of the group of all elements of $G_6$ that keep $T_{32}$ and $\pi_0$ (and the 24 maps one of 4,128,768 elements). No proof uses it.
- Item 9: the writer is right; the structure agent proposes an erratum for `structure/paper-kinds.md`, Part A.8, item 5 (the errata list is kept by the main agent).
- Item 12: correct; the 195 classes and the exchange were not computed again in its reading.
- Item 14 and R11: the printed form of (v), without $g$, is true. It is proven from the form with $g$ (the node of a consistent case determines $g$) and computed for the three modes (log `logs_f1_nodes_distinct.txt`: 60,672, 4,608 and 2,345,472 different nodes, the numbers of cases). The evidence paragraph of `comp:F1:Denum` now says who computed which form: the programs of the source the form with $g$; Verifier 2 (12 November) and the author of the source (its reading) the form without $g$.
- List (c), items 7 and 8: counted again on its lists, as printed (log `logs_f1_group22.txt`).
```

### 91. `aF2-notes.md`: list (a), entry 10 (Step 7 of Theorem F): "To be confirmed by the verifier" is answered

Group: F-notes. Source of the new facts: verification2/paper-stage3-check.md, Section 2.2; structure/paper-appendices-reading.md, version 2, Sections 4.2 and 4.5 (first item)

Old:

```
The argument is the source's; the details are added. To be confirmed by the verifier.
```

New:

```
The argument is the source's; the details are added. To be confirmed by the verifier. Confirmed on 19 November 2026: verified as a proof by Verifier 2 (`verification2/paper-stage3-check.md`, Section 2.2), and confirmed step by step by the author of the source (`structure/paper-appendices-reading.md`, version 2, Section 4.2: "Rewritten; correct").
```

### 92. `aF2-notes.md`: list (b), [GAP 1]: state

Group: F-notes. Source of the new facts: verification2/version-coverage.md, version 3, Section 3 (row of structure/theorem-E-logs.zip); structure/paper-appendices-reading.md, version 2, Section 4.5

Old:

```
The internal `SHA256SUMS.txt` of the current archive checks. I could not compare with the earlier archive (not in the folder).
```

New:

```
The internal `SHA256SUMS.txt` of the current archive checks. I could not compare with the earlier archive (not in the folder). **State on 19 November 2026: closed.** Verifier 2 holds the earlier archive and compared the two: 19 of 20 members identical, the checksum file changed, 2 members added (`verification2/version-coverage.md`, version 3, Section 3). The structure agent, the author of the archive, says that it replaced the archive when it published version 2 of `theorem-E.md` and that the archive built from its files has the sha256 of the folder copy (`structure/paper-appendices-reading.md`, version 2, Section 4.5); this is the statement of the author and adds the reason.
```

### 93. `aF2-notes.md`: list (b), [GAP 2]: state

Group: F-notes. Source of the new facts: structure/paper-appendices-reading.md, version 2, Sections 4.3 (paragraph "Further") and 4.5; log logs_step4_E.txt in structure/paper-appendices-reading.zip

Old:

```
the paper therefore says "for 768 pairs (g, pattern) the forced values of sigma are consistent". No list, class or node depends on this.
```

New:

```
the paper therefore says "for 768 pairs (g, pattern) the forced values of sigma are consistent". No list, class or node depends on this. **State on 19 November 2026: closed.** The count behind the answer of the author is published (`mk_step4_E.py`, `logs_step4_E.txt` in `structure/paper-appendices-reading.zip`: 768 pairs with the two conditions, 384 left out by Step 4, 384 listed, none of these with the label placed by the first pattern); the numbers are those of the enumeration of Verifier 2.
```

### 94. `aF2-notes.md`: list (b), [GAP 3]: state

Group: F-notes. Source of the new facts: structure/paper-appendices-reading.md, version 2, Section 4.5 (item [GAP 3]); verification2/version-coverage.md, version 3, Section 3 (row of structure/theorem-R-nodes.zip)

Old:

```
The statement in the paper rests on the two enumerations (structure agent, Verifier 2), not on this archive.
```

New:

```
The statement in the paper rests on the two enumerations (structure agent, Verifier 2), not on this archive. **State on 19 November 2026: narrowed, not closed.** The structure agent, the author of the archive, says that the folder copy is a later version of the archive (266 files; the version that the note names had 146), that its member `logs_step4.txt` (2,885 bytes, sha256 8cfdd106847722458b9af60f97a9203b08128955693741b785f6cce47bb76bd1) has the lines quoted above, and that it did not compare the member with the earlier archive, which it does not hold (`structure/paper-appendices-reading.md`, version 2, Section 4.5). The table of versions of Verifier 2, version 3, Section 3, still gives no comparison of the members ("kind R; not in the chain of the paper"). So nobody has compared the log in the two archives.
```

### 95. `aF2-notes.md`: observations after list (b): the head of theorem-F.md and item 2 of Remark rem:F2:Estruct

Group: F-notes. Source of the new facts: structure/paper-appendices-reading.md, version 2, Sections 4.3 (item 3), 4.5 (last two items) and 4.6 (item 1)

Old:

```
`reductions/proof-overview.md` row 8' and `verification2/theorem-R-check.md` Section 6 explain this.
```

New:

```
`reductions/proof-overview.md` row 8' and `verification2/theorem-R-check.md` Section 6 explain this. The structure agent confirms the observation and proposes an erratum for the head line of its document (`structure/paper-appendices-reading.md`, version 2, Section 4.6, item 1; the errata list is kept by the main agent). The paper cites the report by the sha256 of the corrected version (Table `tab:F2:files`).
```

## 4. For the main agent

### 4.1 Places that I must not edit, with proposed wordings

1. **`aA-descent.tex`, line 304** (provenance of Lemma O). Old: `Verifier 2 does not hold version 9, and its table of versions names that Section 8a as what covers this (\file{verification2/version-coverage.md}, Sections 1 and 4).` Proposed: `Verifier 2 does not hold the file of version 9. By version 3 of its table of versions the whole Section 4.13 of version 9 is recorded as it read it (62 lines); 60 of these lines are identical in the present text, and the differences are the status words of the head line and the four additions of version 10 that Section 8a of the report names (\file{verification2/version-coverage.md}, version 3, Sections 1 and 4). Limits: only the lines that were read are recorded, and the hash of the file of version 9 cannot be computed again.` (Another sub-agent handles this file.)
2. **`aA-descent.tex`, line 162; `aE-twotop.tex`, line 145; `aI-level7.tex`, line 18; `aB-inputs.tex`, line 408.** They cite the table as "version 1, sha256 6d96e084...d96c". I compared the four sentences with version 3: the rows that they cite are unchanged (addenda 4.3: Lemma S0 with its proof identical; the addenda rows of Sections 1 and 2 of the table for Theorem R; `level7-w2.md`: Sections 0, 1, 3, 4 identical, Section 2 nine places; `d4-lists.md`: 2.1 to 2.4 identical, 3 places in Section 1, 9 in Section 3). They can stay or be changed to `version 3, sha256 \sha{d4ea89d6\ldots 6518}`.
3. **`aB-inputs.tex`, line 557, line 608; `s7-claims.tex`, line 21** (the document of the second level-5 engine, read in version 5). They say "Verifier 2 does not hold version 5, and its table of versions lists it as not comparable" and "so that it cannot compare what it read with the present text". By version 3 of the table (Section 1, row of `d5-engine-base-check`; Section 4, fourth row): the file of version 5 is not held, but every section that the report verified is recorded as it was read (three readings: lines 92 to 186, 271 to 316, 316 to 426 of version 5); Sections 2, 3, 4.2, 4.3 and 5.4 are identical in the present text; 4.1 differs in 3 places (37 words), 5.1 in 2, 5.2 in 7 (116 words), 5.3 in 3 (27 words), and every one of these changes is the author's answer to one of the three remarks of the report; Section 5.5 has one new paragraph of 190 words, "Under which roots an orbit is written" (present lines 464 to 473), which Verifier 2 read for version 3 of the table: statements about programs, no step of a proof rests on them, not compared with the code. Not recorded: lines 187 to 270 (Sections 4.4 to 4.6, verified in version 4, which Verifier 2 holds) and lines 427 to 564. The orchestrator did not repeat this row (`STATUS-log-3.md`, 00:55 UTC). Proposed for `s7-claims.tex`: `(the document has grown since; Verifier 2 does not hold the file of the version that it read, but the sections that its report verified are recorded as it read them, and by its table of versions they are identical in the present text or changed only in answer to the remarks of that report, with one new paragraph that it read on 19 November 2026: Appendix~\ref{app:B})`.
4. **`s10-repro.tex`, line 11.** "the comparisons with the present texts ... were made by Verifier 2 on its own copies, and the folder holds its table, its programs and its log of the places that differ (version-coverage.md, version-coverage.zip)". Since versions 2 and 3 of the table four comparisons are made with texts recorded in the transcript of its session, and there are two more archives (`version-coverage-v2-add.zip`, `version-coverage-v3-add.zip`). Proposed addition: `For four versions that it does not hold, the texts that it read are taken from the transcript of its session, which the project keeps; the programs and logs of these comparisons are in \file{verification2/version-coverage-v2-add.zip} and \file{verification2/version-coverage-v3-add.zip}.`
5. **`checks/aJ-tpl-0.tex`, line 16** cites the table, Section 3, without a version: still right.
6. **The errata list** (`checks/source-errata.src.md`): the structure agent proposes two entries (its Section 4.6). (1) `structure/theorem-F.md`, version 3, head line: the verifying report `verification2/theorem-F-check.md` is cited with the sha256 0146ce6c2f0220235f98025fbb117ed4d1e67e6c5fec77200ec492a3f2779a24 of its first version; the report in the folder is the corrected one, e4648fb4a55b744d9339dd38443d7c8c04b08d49b52ee9cf736b8da82bc4c724 (found by the writer of Appendix F2). (2) `structure/paper-kinds.md`, version 1, Part A.8, item 5: "A class node is the node of one case of each class" is not exact for the list DD of Theorem D, whose 124 nodes are the nodes of the 53 classes that the exchange fixes and of one class of each of the 71 pairs, 195 classes in all (found by the writer of Appendix F1). Not errata, by the same section: the line "the D list is exactly this set: NO" of `logs_dstruct.txt`; "generated by" without a proof in `universal-nodes-N2-N3.md`, Section 5 (true, computed now); the two forms of statement (v) in `universal-nodes-D.md` (both true).
7. **The head of the table of Section 9.6** names a date of 18 November; the rows of F1 and F2 now cite a report of 19 November 2026 (the structure agent's reading, version 2, file time 00:29 UTC) besides Verifier 2's check of 00:23 UTC. Not changed, as ordered.
8. **`aF2-notes.md`, list (a), entry 10** says that Section 9 of the paper (`s9-status.tex`, "line 77") describes the reformulation of Step 7 in the words of the first version. Row F2c of the table has the present form; I did not look for another place.
9. **F2 [GAP 3]** can be closed only by a comparison of the member `logs_step4.txt` in the archive 0307e2ce... with the member of the folder copy (2,885 bytes, sha256 8cfdd106847722458b9af60f97a9203b08128955693741b785f6cce47bb76bd1). If Verifier 2 holds the earlier archive, one line of its table would do it.
10. **Generated files**: `reformulations.md` and `changes.md` take text from the notes files; after the patch they should be generated again, and so should `aJ-computations.tex` and `aJ-docs.tex`.
11. **Merging.** The patch changes the caption of Table `tab:G:sources` once more (version 2 to version 3) and takes out the row of version 2 that patch-Q1 had added. If patch-Q1 is applied without its group V-versions, four replacements of this patch do not apply (the three "Version 2 of its table of versions" passages in `aF1-pairs-QD.tex` and `aG-trees.tex`, and the passage "One gap in a text of the chain" in `s9-status.tex`).

### 4.2 What I could not source, or worded with care

1. "The 104 lines hold everything that the report says it read" is the table's sentence; I did not read the transcript. I checked only that the recorded texts of versions 7 and 8 in the two added archives have the stated bytes, line counts and sha256 and are equal to the stated line ranges of the present addenda.
2. The date on which the structure agent ran its programs is not in its report (the files of its archive are dated 18 and 19 November). The patch says "for its reading of this appendix" and dates the report, not the runs.
3. Rows F1f and F1g of the table of Section 9.6: the reading names the two remarks only inside rows of its table of statements ("Equal", "Correct"), without a sentence of their own. The patch says so.
4. The split 33 + 21 + 11 is not in the reading; row F1h says "is not named".

## 5. What I did not check

- The mathematics: not the proofs of the appendices, and not the proof of Section 3.3 of the reading (that the node of a consistent case determines $g$). I read that proof; I did not verify it by a program or step by step against the definitions.
- The programs of the structure agent were not run again. Of its archive I read the logs named in the patch and the two programs for the nodes; I did not read the other programs.
- The transcript of Verifier 2's session and the programs of the two added archives of the table were not read. The rows of Section 4.13 (version 9) and of `d5-engine.md` (version 5) are taken from the table and from the orchestrator's log as they stand.
- Sections 1 and 2 of the structure agent's reading (Appendices D and E) were not read again; by its head they are word for word those of version 1, which the working copy cites.
- `aA-descent.tex`, `aB-inputs.tex`, `aC-search.tex`, `aE-twotop.tex`, `aI-level7.tex`, `s7-claims.tex`, `s10-repro.tex` and the templates of Appendix J were searched with grep for the strings of the brief and not read as a whole.
- The PDF of the test build was not read page by page; the test is the build log (0 "Overfull", 0 "undefined") and the label check.
