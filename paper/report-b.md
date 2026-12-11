# Report (b) on the paper: files, counts, reformulations, places without a report of their own, [GAP] marks

Owner: reductions agent (since stage 10 the paper calls it the writer of the paper; the author named on its title page is the person who started and directed the project). State: 23:36 UTC, 10 December 2026, by the machine clock of the reductions agent. This report belongs to stage 11 of `paper/`, the version for the public release, which is stage 10 with the finding and the remarks of the comparison of that stage by Verifier 2 worked in; stage 10 was stage 9 with the check of that stage by Verifier 2 worked in, with the line of authors and with the licence; stage 9 was stage 8 with the check of that stage worked in, and stage 8 was stage 7 with the short check of that stage worked in and with the changes for the public release of the proofs and programs (10 December 2026). Every part of the paper is released. No sub-agent task was used for stages 8 to 11. Every number in it is computed from the files named; where a statement is by the author of a program or a document and not by a second agent, the paper says so at the place, and this report does not repeat it.

## 1. Files

| document of the shared folder | bytes | sha256 |
|---|---|---|
| `paper/hat-game-bound.pdf` | 3,028,278 | `ea6743ebb8495df939bfbc734a2951168d6b1512f408dba1217489657384570a` |
| `paper/paper-src.zip` | 3,858,742 | `978e38fa15bb9265a037e1595c65a59a4b32b4ffe15f504cc668cfd4d150651a` |
| `paper/changes.md` | 240,677 | `78be717e4d355fc2d0d677ff9a1009b126a927f46799d72d8ac70c9abd034ace` |
| `paper/changes-stages1-3.md` | 52,582 | `a0b39768183985dc6325718da212bf8eb11c6b29101ab35d91527432b89b6a84` |
| `paper/changes-stage4-wording.md` | 209,187 | `6215e987c4660629fae0d534603e9ffe099a39fb4639e16e0bac404ddc6e6e3b` |
| `paper/changes-stage5-wording.md` | 235,412 | `6ba4c1c8cda5757035a2720a38ea82955d292768d657f43a6846449a1b11e6d2` |
| `paper/changes-stage6-wording.md` | 108,515 | `937a7aa365a775434d18ce9b75f6e804b78d9f99641c61ba74b4ade0be7888a7` |
| `paper/changes-stage7-wording.md` | 64,386 | `b41b358c3edc440f8fefb19eaa9c9c38f7bc79392457397f399fdcb235b2faab` |
| `paper/changes-stage8-wording.md` | 59,650 | `09d20cac6e5b1409a2b6da589aef58b8bfb902559592e66aecf16edbcb66d6a6` |
| `paper/changes-stage9-wording.md` | 43,548 | `001be4efcda97351b6c73ea26d6f19a539b2c6a004600d983ca7579fff0018f6` |
| `paper/changes-stage10-wording.md` | 59,479 | `8dd05c61957154e2f310f023f1f2084fc18c7f774cc7b2bf6d60697ccdf59241` |
| `paper/changes-stage11-wording.md` | 154,935 | `d624448ac9eb657a3f5880e366044e45090694e3d779f1aefaec2889c2a025a4` |
| `paper/reformulations.md` | 105,383 | `8c15e71bd4dc9d56f17857e66a01966d53429a7e8fd9e2ca0bfcee42d6c61ac5` |
| `paper/source-errata.md` | 135,247 | `4699ac8bec0753dfc051960bce513215ea36f149e581207198d46241e6e44b39` |
| `paper/s0-table.md` | 19,393 | `ef67a2389a15e9afa778486c6770c270e08937a0a521e305863ae7346d256d8f` |
| `paper/outline.md` | 32,682 | `7f3a3cac658c3191762d7b029bcc41b49c60f83f6f308ca9bb3eb7939b572df3` |
| `paper/stage4a-appendixB.zip` | 494,181 | `ba6267f64d83ebf9ec5a30a67ff2e8b895ec0f926cf15653c622811d490dbbd6` |
| `paper/reviews.zip` | 312,843 | `af32fa916a12d2feecd971b157408f106770764f52c8e4d45618e0468ec1de29` |

`paper/checks/` holds three archives of earlier stages (the programs and files for the defect of the checkers and the states of the reductions agent's checker); they are unchanged.

## 2. The PDF

`paper/hat-game-bound.pdf`, stage 11: **463 pages**; 340,181 words and 1,925,582 characters (whitespace-separated tokens and characters of the text that `checks/wc_pdf.py` extracts with the library pypdf; formulas and tables count as their tokens). Built with Tectonic from the sources in `paper/paper-src.zip` (the 40 `.tex` files of the archive are byte for byte the files of the build): exit status 0, 0 overfull lines, 0 undefined references in the log. Pages on which the parts begin: Sections 1 to 6 on pages 5, 7, 10, 11, 13, 14; Section 7 (the computational claims) 16; Section 8 (the whole chain) 33; Section 9 (status of the verification) 34; Sections 10 to 12 on pages 88, 91, 93; Appendices A 94, B 108, C 158, D 208, E 224, F1 247, F2 274, G 301, H 346, I 356, J 373.

Checks run on the sources of the stage: `checks/paper_numbers.py` "ALL OK" (the arithmetic of the bound $\frac{1785064249}{5079674880}<0.3514131$ and the printed decimals); `checks/labels.py`: 497 labels, 4406 references, 0 duplicate, 0 undefined; `checks/comp_claims.py`: 37 computations in the appendices, 37 in the table of Section 7; `checks/fill_status.py`: the 31 sentences that Section 9 quotes from caveat (xi) stand in `STATUS.md`, version 364 (read on 10 December 2026 at 23:10 UTC, sha256 675f941fca5d7456510847e1dfadd8c830a9ac3e8a2c3845db385ec26d4c684f); `checks/stmt_diff.py` against stage 10, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 14; for stage 10 against stage 9 see its Section 13, for stage 9 against stage 8 its Section 12).

## 3. Reformulations

`paper/reformulations.md` lists every place where the paper departs from the wording of the verified internal documents. A mark `[R X.n]` in the PDF points to an entry. Counted in the file:

| part | entries |
|---|---|
| Main text | 7 rows |
| Appendix H | 12 marks |
| Appendix A (relaxation and descent) | 6 marks |
| Corrections of the draft before its first publication | 4 rows |
| Corrections of parts that had been published | 3 rows |
| Appendix B (the inputs below the main search) | 12 marks |
| Appendix C (the level-5 search) | 18 marks |
| Appendix D (top-blind partitions of level 5) | 11 marks |
| Appendix E (two top-blind restrictions) | 20 marks |
| Appendix F1 (the pair theorems: the Q-bar test and kind D) | 19 marks |
| Appendix F2 (the pair theorems: kinds E and F) | 21 marks |
| Appendix G (tree certificates) | 8 marks |
| Appendix I (level 7) | 16 marks |
| Other parts | text |

By the rule at the head of that file no entry changes a statement in substance; a reader who finds that one does has found an error of the paper.

## 4. Everything that has no verifying report of its own (Section 9.6 of the paper)

The table of Section 9.6 has 104 rows (state of 10 December 2026, 23:10 UTC). A row is a statement or a group of statements of the paper that is new in the paper, or assembled from several places of the sources, or a part of a computation that no second agent has repeated. Its third column names the report of a second agent that exists for it, or says that there is none. Counted by the first words of the third column:

| third column begins | rows |
|---|---|
| Verified | 98 |
| Read by the author of the program only | 3 |
| None, none ordered | 3 |

"Verified" means that a report of Verifier 2 on a stage of this paper covers the row (the row names the report and what it did not cover). No row begins "Ordered, not there" any more: the check of stage 4 by Verifier 2 exists (`verification2/paper-stage4a-check.md` and `verification2/paper-stage4-check.md`). "Read by the author of the program only" means a reading on the author's side and no second agent.

Rows without a report of a second agent, by their labels in the source:

| row | statements (labels) | third column begins |
|---|---|---|
| C3 | `rem:C:pen`, `ass:C:program` | Read by the author of the program only |
| C12 | (no label) | Read by the author of the program only |
| D9 | (no label) | None, none ordered |
| E12 | (no label) | None, none ordered |
| G2 | `ass:G:checker` | Read by the author of the program only |
| M2 | `rem:runJ` | None, none ordered |

The rows that begin "Verified" (98) are listed in the paper only; they name what the verifying report did not cover.

Beyond that table: the thirteen computational claims of Section 7 each end with a list "Not covered", and Section 9 has the caveats of the bound in the words of this paper. The item that report (b) of stage 4 named as the most important is closed: the proof of the proposition on the search $\mathcal A_4(L)$ (Appendix B, the proof of $\max H_4=\frac{57}{160}$), on which Theorems R, P and W2$_7$ rest, was verified as a proof by Verifier 2, which also ran the search to its end with a program of its own (`verification2/paper-stage4a-check.md`), and it was read separately by the structure agent, with a further program (`structure/paper-appendixB-H4-reading.md`). What is missing for that input now, in the words of Section 9 of the paper: these two programs have each been read by the author of the other, against the definition of the search (19 November 2026), and by no further agent; each has an audit of its integer ranges and of its degenerate inputs by its author, and neither of these two audits has a second reader; no second agent has read the literature agent's search program as an implementation of the search; no run on a machine of another type is recorded. When that list was written, on 19 November 2026, there was no check outside the project; since 28 November 2026 there is one, a preprint of F. Ruget (HAL hal-05886729) that reports the same value from a program of its own, and the paper makes no use of it (Section 9.4 of the paper).

## 5. The [GAP] marks, with their places and their state

A mark `[GAP n]` stands in the text where the writer of an appendix found that the sources do not give what the paper needs at that place. Places are lines of the source files of stage 11.

| appendix | mark | line(s) of the mark in the source | what it is about | state |
|---|---|---|---|---|
| A | Remark A.6 (the mark [GAP 1] of the notes of the appendix) | 146 | Lemma S0 of the source, in its form for nodes, does not state the hypothesis that its proof needs | settled in stage 2: the node form of Lemma S0 without its hypothesis is false (erratum no. 1); Lemma A.5 (d) states the hypotheses |
| B | [GAP 1] | 441 | the overview says that no second agent has checked the code of `d4list.cpp` or of the table program of the first builder | records a sentence of the overview that is out of date; nothing open in the paper |
| B | [GAP 2] | 199 | the runs of record of the solvers agent's computation of max H_4 of 11 November (stage 4 said: no log, command line or record of options; that statement of their author is withdrawn) | stays, with a new wording: the runs of record of 11 November of the second program for max H_4 have no log file and were made by earlier states of its source, not by the published program; their commands and outputs are in the transcript of the session of their author, who has published the states and run them again (19 of 19 files byte-identical); no second agent has compiled or run a state |
| B | [GAP 3] | 628 | two documents say that no second engine has run in list mode | records two sentences that are out of date (erratum no. 22); nothing open in the paper |
| B | [GAP 4] | 568 | the row of the status board said "every d=4 input reproduced independently by two agents" | history: the row of the status board said more than the audit supports and was corrected on 18 November |
| C | [GAP 1] | 798 | Step (D4) is used in runs K and J, and two verifying reports said that the branch does not occur | Step (D4) occurs in runs K and J; the branch has been tested since (erratum no. 21) |
| C | [GAP 2] | 636 | two properties of the program, (PC2) and (HP), are proven in the source by an argument about the code | stays: two properties of the program are arguments about the code, not reproduced in the paper |
| C | [GAP 3] | 474 | three group facts are used in the sources without a written proof | three group facts that the sources use without a written proof; proven in the paper |
| C | [GAP 4] | 878 | run J: the two copies were not made on disjoint sets of machines | the author of the condition has stated how it is to be read; stated in the text |
| D | none in the text | | | the two gaps of its review were repaired in stage 2 (notes of the appendix) |
| E | [GAP 1] | 145 | the verifying reports name versions 1 to 5 of the source by md5; the source is version 10 | closed by the table of versions of Verifier 2 |
| E | [GAP 2] | 265 | Verifier 2 used the data files of an earlier version of `reductions/d6-code-logs.zip` | closed for the data files; programs of other agents inside the changed archives were not compared line by line |
| E | [GAP 3] | 517 | the verifying report is on version 1 of the source and of its archive; the folder has version 2 | closed by the table of versions of Verifier 2 |
| F1 | [GAP 1] | 466, 520, 555 | the verified version of the source note `structure/universal-nodes-D.md` is not the version in the folder | narrowed, not closed |
| F1 | [GAP 2] | 485 | proof of the lemma on the class maps, mode QD: what the source says of the maps | closed |
| F1 | [GAP 3] | 595 | the sources word rule (L) differently | unchanged (the sources word rule (L) differently) |
| F1 | [GAP 4] | 591, 599 | the report on Theorem D lists the designs agent's note in a version that cannot be compared with the present one | closed for rule (L) as a statement with a proof; not closed for the designs agent's note as a text |
| F1 | [GAP 5] | 144, 412 | differences of wording between the sources of the definitions of the test and of kind D | unchanged (differences of wording between two sources of the definitions) |
| F2 | [GAP 1] | 421 | `structure/theorem-E-logs.zip` in the folder is not the file whose sha256 the verifying report lists | closed |
| F2 | [GAP 2] | 421 | Step 4 of `structure/theorem-E.md`: the bracket on the free label (erratum no. 2) | closed |
| F2 | [GAP 3] | 585 | `structure/theorem-R-nodes.zip` in the folder is not the file whose sha256 the note of Verifier 2 names | closed up to a limit: Verifier 2 compared the member `logs_step4.txt` of the present `structure/theorem-R-nodes.zip` (member 8cfdd106...6bd1) with the same member of the earlier state that its note names: the same sha256; it holds the unpacked directory of the earlier state and not the archive 0307e2ce...cbe1 itself |
| G | [GAP 1] | 143 | the version label in the head of `reductions/d6-light.md` | closed |
| G | [GAP 2] | 143, 165 | which report verifies rules (D) and (F) | closed as a question of fact (which report verifies rules (D) and (F)); confirmed by Verifier 2 |
| G | [GAP 3] | 368 | status lines of `reductions/rule-P-record.md` that were not updated | unchanged (status lines of a source that was not updated) |
| G | [GAP 4] | 379 | the letter (S) has two meanings in the sources | unchanged (the letter (S) has two meanings in the sources) |
| G | [GAP 5] | 470 | monotonicity of acceptance in the threshold is stated in general only in the paper | closed |
| G | [GAP 6] | 466 | the sources have no written definition of an accepted tree | closed |
| H | none in the text | | |  |
| I | none in the text | | |  |

The head paragraphs of Appendices F1, F2 and G and three provenance paragraphs of Appendices E and I mention these marks again where they give their state; those lines are not listed.

Appendix J and Sections 1 to 12 have no mark.

## 6. Sentences on the repository cited as [Y]

Until stage 7 the citation [Y] and the wording on that repository were left as they were, by the orders of the orchestrator: the naming waited for a decision of the person who started the project (finding 1 of Verifier 2's check of stage 4). By the order of 10 December 2026 for the public release they are changed in stage 8: the name is confirmed and stays, the footnote and the words "to be confirmed" are removed, "outside repository" has become "earlier repository", and the paper says in Section 9.4 and in Section 11 that the author of that repository is the person who started this project, so that the audit and the rerun of it, which were made within the project, are not checks independent of its author (`literature/credit-and-review.md`, version 7, Section 1.6, proposes this; it also records the statement that the repository belongs to that person). In stage 9, on remark R8-4 of the check of stage 8 by Verifier 2, the paper gives this as the statement of that person, which the project has not verified in another way, and it names a public record that agrees with the statement and is not a proof of it (Section 11). In stage 10, by decisions of the person who started the project (10 December 2026, passed on by the orchestrator), the title page names that person as the author of the paper ("Yang Song, with AI assistance (Factory Droid)"), and the paper says that the author of [Y] is the author of this paper. It gives this as the author's own statement, which the agents of the project have not verified in another way, and it keeps the sentence on the public record. It still says that the audit and the rerun are not checks independent of that author, that the text, the proofs and the programs were produced by AI agents, and that no human has verified the mathematics; a new sentence of the title page says that the named author started and directed the project and has not verified the proofs. Since stage 10 the paper calls the agent that wrote it, the reductions agent, the writer of the paper. In stage 11, on finding S10-1 of the comparison of stage 10 with stage 9 by Verifier 2, the person is called "the author of this paper" in every place, and the words "the author" alone, which in many sentences still meant an AI agent as the author of a program or of a report, are reworded in every place outside a quotation; the title page and Section 9.1 state the convention (`paper/changes.md`, Section 14). The lines are those of the sources of stage 11.

| place (source, line) | stage 7 | stage 8, and stages 9 to 11 where they differ |
|---|---|---|
| `aB-inputs.tex`, 26 | "a public code repository that has not been reviewed" | "an earlier public code repository that has not been reviewed ([Y]; Section 11)" |
| `aB-inputs.tex`, 91 | "Lemma 4 of the outside repository" | "Lemma 4 of the earlier repository" |
| `aB-inputs.tex`, 181 | "first claimed in the outside repository" | "first claimed in the earlier repository" |
| `aB-inputs.tex`, 460 | "first claimed in the outside repository"; "(B) the search of the outside repository, whose proof and program were audited and which was run again in full" | "first claimed in the earlier repository"; "(B) the search of the earlier repository, whose proof and program were audited within this project and which was run again in full" |
| `aB-inputs.tex`, 481 | the heading "(B) The search of the outside repository" | the heading "(B) The search of the earlier repository" |
| `aB-inputs.tex`, 575 | "(A), (B) and (C) are three programs by three authors" | "(A), (B) and (C) are three programs that were written separately: (B) is the program of the earlier repository, and (A) and (C) are by two agents of this project, which the author of that repository started"; stage 9: "... and (A) and (C) are by two agents of this project (on the relation of the project to the author of that repository see Section 11)"; stage 10: "... and (A) and (C) are by two agents of this project, which the author of that repository, who is the author of this paper, started and directed (Section 11)" |
| `s9-status.tex`, 100 | "the outside search does not use pair-freeness" (table of Section 9.5; the same row in `paper/s0-table.md`) | "the search of the earlier repository does not use pair-freeness" (in both) |
| `s9-status.tex`, 74 | "Both values were first claimed in a public code repository that has not been reviewed" | "... in an earlier public code repository that has not been reviewed"; new: "Its author is the person who started this project. So the audit and the rerun of that repository that are described below, which were made within the project, are not checks independent of its author; what the project adds to the repository is a second derivation of the proofs, and programs that were written separately."; stage 9: the first of these sentences is now "By the statement of the person who started this project, that person is its author; the project has not verified this in another way (Section 11)."; stage 10: it is now "Its author is the author of this paper, who started and directed this project (the author's own statement; Section 11)."; stage 11: the bracket is "(a statement of the author of this paper; Section 11)" |
| `s1-intro.tex`, 19 | "claimed in November 2026 in a public repository [Y] that has not been reviewed" | "claimed in November 2026 in an earlier public repository [Y] that has not been reviewed"; stage 10: "claimed in November 2026 in an earlier public repository of the author of this paper [Y], which has not been reviewed" |
| `s1-intro.tex`, 27, 28 | "repository [Y] (unreviewed)" (two rows of the table of bounds) | "earlier repository [Y] (unreviewed)" |
| `s11-credit.tex`, 8 | "in a public repository of Yang Song [Y]", with a footnote that ended "How the author wishes to be cited is to be confirmed before publication." | "in an earlier public repository of Yang Song [Y]"; no footnote; new, in the same paragraph: "The author of [Y] is the person who started this project. The audit and the reruns were made within the project (by the literature agent, which records that it did not know then whose repository it was: Section 1.6 of the credit document); they are a second derivation with programs that were written separately, and they are not a confirmation that is independent of that author."; stage 9: the first of these sentences is now "By the statement of the person who started this project, that person is the author of [Y]; the project has not verified this in another way.", and a sentence follows on a public record that agrees with the statement and is not a proof of it (three pull requests to the repository teorth/optimizationproblems that were opened from the account yangsong97); stage 10: the sentence is now "The author of [Y] is the author of this paper, who started and directed the project in which the paper was written. This is the author's own statement; the agents of the project have not verified it in another way, and a public record agrees with it: ...", with the same record; stage 11: its second sentence begins "This is a statement of the author of this paper;" |
| `main.tex`, 54 | bibliography: "Yang Song (GitHub account yangsong97; name to be confirmed with the author)" | "Yang Song (GitHub account yangsong97)" |

Sentences that speak of checks "outside the project" or of a review "from outside". They are true in the sense "outside the project's folder and agents":

| place (source, line) | sentence |
|---|---|
| `s7-claims.tex`, 16, 21, 26, 31 (the lists "Not covered" of Claims C1 to C4) | "a check outside the project": unchanged for Claims C2, C3 and C4; for Claim C1 the item now reports the preprint of 28 November 2026 |
| `s9-status.tex`, 76, 78 | "there was no check outside the project" (dated 19 November 2026, with the preprint after it); "no check outside the project exists" (now of $\max H_5\le\frac{17}{48}$ only) |
| `s9-status.tex`, 13 | "This paper exists so that the mathematics can be reviewed from outside." (unchanged) |

## 7. Open when the stage was closed

- The line of authors, the licences and the place of the release were decided on 10 December 2026 by the person who started the project, and stage 10 has them (Section 6 above; `paper/changes.md`, Section 13, items 1 to 4). That the author of the paper is the author of [Y] is the author's own statement; no agent of the project has verified it in another way. The named author has not verified the proofs, and no other human has; the title page says so. The repository of the release, `yangsong97/levine-hat-upper-bound` on GitHub, was public and empty when the reductions agent looked at it on 10 December 2026 at 22:16 UTC; the release was not published when the stage was closed.
- The bound of this paper is no longer the lowest value announced: Section 11 of the paper gives the state of 10 December 2026. The manuscript behind the announced value $\frac{449}{1280}$ is not public, and nobody in the project has read it. The reductions agent (the writer of the paper) has read neither the preprint of F. Ruget nor its program; what the paper says of them is taken from two documents of the literature agent and, for the place of the program, from a look of the reductions agent at the public repository on 10 December 2026. These two documents and a note of the same agent are working documents; the paper says which of them the release holds (Section 10). By a remark of Verifier 2's check of stage 9 (R9-2) the head of version 9 of the survey does not name two of the places that differ from version 7; the paper quotes that head as the head, and the list of errata has the remark as entry 76. The literature agent has not confirmed that entry.
- The status board lists a bound without a computer that was found in this project, $\frac{83}{224}$, which is below the bound of Heilman and Tamuz. The paper does not contain it; where the paper calls their bound the best without a computer, it says "in a public source" (finding S8-1 of the check of stage 8).
- The numbers of the paragraphs on the release (Section 10 and Appendix J of the paper) are those of version 3 of the record of the release agent, of 10 December 2026, for the build with stage 8; the folder held no newer record when stage 11 was closed. The reductions agent has not repeated the comparisons of the release agent, and a build with stage 11 will have other counts. The rule that the release holds what the paper cites as evidence (Section 10 of the paper) was not carried out when the stage was closed: of the 164 documents of the table of Section J.16, 51 were not in the build with stage 8 (`paper/checks/j16-not-in-release.txt`, version 3, computed by the reductions agent from the list of the files of that build). Of the 51, 44 are to be added as they stand in the table, 2 in the later version that the folder holds, 1 is released as an extract, and 4 stay out by the exceptions of Section 10, among them Verifier 2's check of stage 8 and its archive.
- Verifier 2 has made checks of stages 5 to 9 (`verification2/paper-stage5-check.md` to `verification2/paper-stage9-check.md`): by its own comparisons of the sources no statement and no proof changed against stage 4. It compared stage 10 with stage 9 as well; its results reached the reductions agent through messages of the orchestrator of 10 December 2026 (no statement and no proof changed; one finding on wording, S10-1, and five remarks), and no report of that comparison was in the folder when stage 11 was closed. The paper has no report of a second agent on stage 11: Verifier 2's comparison of stage 11 with stage 10 is made after the stage is closed and is to be published beside the paper in the release (`verification2/paper-stage11-check.md`). Stage 11 is stage 10 with the changes of `paper/changes.md`, Section 14: the finding and the remarks R10-1 to R10-3 are answered. No numbered statement and no proof is among the changes (computed by the reductions agent), and `paper/changes-stage11-wording.md` has the old and the new wording of every changed paragraph. The places where the words "the author" still stand alone, all of them in quotations or where the words themselves are spoken of, are listed with their meaning in `checks/bare-author-list.txt` of the source archive; the meanings are the reading of the reductions agent, and no second agent had seen the list when the stage was closed.
- Appendix B, [GAP 2] (Section 5 above): the runs of record of the second program for $\max H_4$ were made by earlier states of its source; the record is the transcript of the session of its author; no second agent has compiled or run a state.
- Section 9.6: three rows begin "Read by the author of the program only" and three "None, none ordered" (Section 4 above). Row H9 (a remark of Appendix H without a label) is a defect of form and is not repaired.
- The readings of stage 4 by the solvers agent and by the designs agent are readings by the authors of programs; neither read the PDF line by line, and neither checked the mathematics. Verifier 2's check of stage 4 did not compare the algorithm of Appendix C with the program and did not run the programs of other agents.
- The reading of the two checkers of the 1,306 trees against the written rules by the structure agent (stage 6) has no second reader for its Proposition T and its Lemma 5. The two search programs for $\max H_4$ of 19 November have each been read by the author of the other and by no further agent. The audits of the integer ranges and of the degenerate inputs of these two programs by their authors (Section 8 of version 2 of Verifier 2's audit; the structure agent's addendum to its audit, new in stage 7) have no second reader, and neither has the structure agent's note on what the two programs test of their table (new in stage 7); Verifier 2 has confirmed the statement of that note on its own finding with tests of its own, in an addendum to its reading that nobody else has read; the runs of its own program on changed tables that it made for its check of stage 7 (new in stage 8) have been read by nobody else either.
- What is missing for the bound as a whole is Section 9.7 of the paper. Closed since stage 5: the reading of the two checkers of the 1,306 trees against the written rules by a second agent, which the paper had listed as open.
