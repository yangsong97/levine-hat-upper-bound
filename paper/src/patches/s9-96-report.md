# Report on the new Section 9.6 and the new paragraph "Reports that read an earlier version"

Written for the author of the paper (the reductions agent). Nothing was published, and no file under `/home/factory-user/work/hats/paper/` was changed.

## 0. What was produced, and the test

- `/home/factory-user/work/hats/audit/s9-96-new.tex`: the new Section 9.6, from `\subsection{Statements of this paper without a verifying report of their own}\label{sec:status:noreport}` through the `\end{center}` after `\end{longtable}`.
- `/home/factory-user/work/hats/audit/s9-91-new.tex`: the new paragraph, one line, beginning `\paragraph{Reports that read an earlier version.}`.
- `/home/factory-user/work/hats/audit/s9-96-report.md`: this file.

**The table.** 103 rows (A 4, B 11, C 13, D 9, E 12, F1 10, F2 8, G 10, H 11, I 10, main text 5), with a heading row for each group. The rows name 178 different numbered statements (among them the remark of Appendix H that has no label, and two claims) and 27 places that are not numbered statements. Every row is preceded in the source by a comment line `%ROW <id> :: <labels of the numbered statements> :: <number of places without a number>`; the row ids below are these ids. The comment lines can stay or be removed; they print nothing.

**Test.** `/tmp/paper-base` was copied to `/tmp/paper-P4`; in `s9-status.tex` there the old paragraph (line 89 of the base) and the old subsection (lines 90 to 119, ending with the `\end{center}` after `\end{longtable}`) were replaced by the two new texts; the build was made in `/tmp/build-P4` with the command of the task. Result: tectonic exit status 0; `main.log` has 0 lines with "Overfull" and 0 lines with "undefined" (in any case of the letters); 308 pages (the same build of the unchanged base gives 295 pages). Section 9.6 begins on page 32; the table stands on pages 34 to 48 (pages as printed; found with two temporary labels in a second build directory, `/tmp/build-P4-pages`). Every `\ref` of the two texts was checked by a program against the `\label` commands of `/tmp/paper-base/*.tex` and of the author's working copy: none is missing. The texts contain no em dash, no en dash, no "half-placed" and no character outside ASCII.

**Three things that the author has to do when the texts are inserted.**
1. The head of the table contains the literal placeholder `{TIME}` ("state on 18 November 2026, {TIME} UTC"). It occurs once. As it stands it prints "TIME".
2. In the author's working copy (`s9-status.tex`, 56,211 bytes at 00:00 UTC on 19 November) the old paragraph is line 91 and the old subsection is lines 92 to 121; these lines are the same text as in `/tmp/paper-base`. The working copy differs from the base in lines 11, 14, 21 and 85 to 87.
3. The column specification is changed from 0.24 / 0.47 / 0.23 to 0.21 / 0.43 / 0.30 of the text width (the sum is the same). With the old third column the path `structure/paper-appendices-reading.md` cannot be broken into pieces that fit. Narrower first columns (0.17, 0.19) gave Overfull boxes in test builds.

**Length.** The table needs 15 pages. A first form with the wording of the pass files in full needed 21 pages; the second column was then shortened. Further ways to shorten it, none of which I took because each is a decision of the author: leave out the collective rows for verified text that was only regrouped (D8, E6, I10) and the two rows of small changes of form (F1j, G10); give the common state of a group once in its heading row; move the table to an appendix.

**The states of the third column.** Four of the five states of the task are used as the state of a row: "Verified", "Read by the author of the program only", "Ordered, not there", "None, none ordered". The state "Read by a sub-agent of the author of the paper only" is not the state of any row, because for every row either a report exists or a check is ordered or the subject is a check program of the paper. The opening says instead, once, that each of Appendices B to I was read by a reader who is a sub-agent of the author, and that the third column does not repeat it; rows B1, F1d and others keep the sentence on the reader in the second column where the pass files have it.

**What is in the table beyond the three passes.** Row A4 (eight statements of Appendix A) is made from the entries R A.1, R A.2, R A.6 and the unmarked entry of the list of reformulations, with Verifier 2's verdict "right" on each (`verification2/paper-stage1-check.md`, Section 4). No pass covered Appendix A. Rows A1 to A3 are the three rows of the old table.

## (a) Every statement that the passes list as not covered or partly covered, and its row

Count: 110 entries: 36 of the pass over D, E, H, I (29 "no" and 7 "partly"), 36 of the pass over F1, F2, G (32 and 4; five of them are parts of computations), 35 of the pass over B, C and the main text (30 and 5), and the three computations B.5 (c), C.37, C.38 of that pass. None is missing: a program checked for every entry that its label stands in the `%ROW` line of the row named and as a `\ref` in the first column of that row.

| pass | no. in the pass | label (or place) | status in the pass | row of the new table |
|---|---|---|---|---|
| DEHI | D.3 | `def:D:sub` | not covered | D1 |
| DEHI | D.10 | `lem:D:reduction` | partly | D1 |
| DEHI | D.14 | `rem:D:bell` | not covered | D4 |
| DEHI | D.16 | `ex:D:seven` | not covered | D5 |
| DEHI | D.17 | `cor:O3` | not covered | D6 |
| DEHI | D.19 | `rem:D:use` | not covered (2b) | D7 |
| DEHI | E.1 | `lem:E:proj` | not covered | E4 |
| DEHI | E.2 | `lem:E:transport` | not covered | E4 |
| DEHI | E.5 | `def:E:mu` | not covered | E2 |
| DEHI | E.7 | `lem:R2` | not covered | E5 |
| DEHI | E.8 | `cor:E:R1` | not covered (2b) | E6 |
| DEHI | E.13 | `prop:R3` | partly | E7 |
| DEHI | E.14 | `rem:E:classi` | not covered | E8 |
| DEHI | E.17 | `prop:T` | not covered | E9 |
| DEHI | E.24 | `cor:E:nodes` | partly | E10 |
| DEHI | E.27 | `prop:R3p` | partly | E11 |
| DEHI | E.28 | `prop:R4p` | partly | E11 |
| DEHI | H.1 | `lem:I` | not covered | H5 |
| DEHI | H.2 | `def:names` | not covered | H6 |
| DEHI | H.3 | `lem:H:facts` | not covered | H4 |
| DEHI | H.4 | `rem:H:trees` | partly | H4 |
| DEHI | H.11 | `lem:NB` | not covered | H7 |
| DEHI | H.13 | `def:T19` | not covered | H8 |
| DEHI | H.17 | (remark without a label, after `cor:MAX6`) | not covered | H9 |
| DEHI | H.20 | `prop:S9aF` | not covered (2b) | H10 |
| DEHI | H.21 | `rem:H:S9a` | not covered | H10 |
| DEHI | I.5 | `thm:I:R7` | not covered | I4 |
| DEHI | I.9 | `prop:I:T7` | not covered | I5 |
| DEHI | I.11 | `def:I:infl` | not covered | I6 |
| DEHI | I.12 | `def:I:patterns` | not covered | I6 |
| DEHI | I.14 | `lem:I:nodes` | not covered | I7 |
| DEHI | I.15 | `lem:I:lift` | not covered | I7 |
| DEHI | I.16 | `comp:I:classes` | partly | I3 |
| DEHI | I.17 | `cor:I:classi` | not covered | I8 |
| DEHI | I.20 | `lem:I:INF` | not covered (2b) | I9 |
| DEHI | I.21 | `prop:I:AV` | not covered | I9 |
| F1F2G | F1.1 | `lem:F1:action` | not covered | F1a |
| F1F2G | F1.2 | `lem:F1:normal` | not covered | F1a |
| F1F2G | F1.4 | `lem:F1:Qinv` | not covered (small) | F1j |
| F1F2G | F1.6 | `lem:F1:zero` | not covered | F1b |
| F1F2G | F1.7 | `def:F1:PPconf` | not covered (small) | F1j |
| F1F2G | F1.8 | `def:F1:UVconf` | not covered (small) | F1j |
| F1F2G | F1.11 | `comp:F1:PP` | not covered (part of a computation) | F1h |
| F1F2G | F1.16 | `rem:F1:PPUV` | not covered | F1f |
| F1F2G | F1.18 | `lem:F1:Dinv` | not covered (small) | F1j |
| F1F2G | F1.20 | `lem:F1:Dref` | not covered | F1c |
| F1F2G | F1.21 | `def:F1:Dcase` | not covered (small) | F1j |
| F1F2G | F1.25 | `comp:F1:Dclass` | not covered (part of a computation) | F1i |
| F1F2G | F1.28 | `def:F1:children` | not covered | F1e |
| F1F2G | F1.30 | `comp:F1:children` | not covered (part of a computation) | F1h |
| F1F2G | F1.31 | `rem:F1:ruleL` | not covered | F1g |
| F1F2G | F2.1 | `lem:F2:hyp` | not covered | F1a |
| F1F2G | F2.2 | `comp:F2:Q4` | not covered (part of a computation) | F2f |
| F1F2G | F2.4 | `lem:F2:E0` | not covered | F2a |
| F1F2G | F2.5 | `def:F2:Epattern` | not covered | F2a |
| F1F2G | F2.8 | `rem:F2:exch` | not covered | F2e |
| F1F2G | F2.17 | `thm:E` | partly | F2b |
| F1F2G | F2.22 | `rem:F2:Estruct` | not covered | F2g |
| F1F2G | F2.23 | `thm:F` | partly | F2b |
| F1F2G | F2.29 | `rem:F2:Fstruct` | not covered | F2g |
| F1F2G | F2.30 | `cor:F2:roots` | not covered | F2h |
| F1F2G | G.1 | `lem:G:compl` | not covered (small) | G10 |
| F1F2G | G.5 | `def:G:ruleD` | not covered | G3 |
| F1F2G | G.6 | `def:G:children` | partly | G4 |
| F1F2G | G.8 | `rem:G:other` | not covered (small) | G10 |
| F1F2G | G.13 | `def:G:home` | not covered (small) | G7 |
| F1F2G | G.14 | `thm:P` | partly | G7 |
| F1F2G | G.15 | `comp:G:sharp` | not covered (derivation) | G9 |
| F1F2G | G.16 | `prop:Pleaf` | not covered | G8 |
| F1F2G | G.17 | `def:G:ruleP` | not covered | G8 |
| F1F2G | G.25 | `rem:G:exempt` | not covered (small) | G10 |
| F1F2G | G.26 | `rem:G:free` | not covered (small) | G10 |
| BC-main | B.2 | `lem:B:avg` | not covered | B2 |
| BC-main | B.3 | `lem:B:sym` | not covered | B2 |
| BC-main | B.4 | `lem:B:placed` | not covered | B2 |
| BC-main | B.7 | `def:B:A4` | partly | B1 |
| BC-main | B.8 | `prop:B:A4` | partly | B1 |
| BC-main | B.11 | `lem:B:cut` | not covered | B2 |
| BC-main | B.12 | `lem:B:kernel` | not covered | B4 |
| BC-main | B.15 | `def:B:A4list` | not covered | B5 |
| BC-main | B.17 | `lem:B:phi` | not covered | B2 |
| BC-main | B.19 | `def:B:S4` | not covered | B6 |
| BC-main | B.20 | `lem:B:R2p` | not covered | B6 |
| BC-main | B.21 | `prop:B:d4search` | not covered | B6 |
| BC-main | B.23 | `rem:B:engine` | not covered | B7 |
| BC-main | B.24 | `def:B:Y` | not covered | B8 |
| BC-main | B.25 | `lem:B:Ycaps` | not covered | B8 |
| BC-main | B.26 | `lem:B:Ysym` | not covered | B8 |
| BC-main | B.27 | `prop:B:Y` | partly | B8 |
| BC-main | B.29 | `prop:B:Eprime` | not covered | B9 |
| BC-main | C.2 | `def:C:list` | not covered | C1 |
| BC-main | C.3 | `lem:C:pattern` | not covered | C2 |
| BC-main | C.8 | `lem:C:L6` | not covered | C2 |
| BC-main | C.13 | `rem:C:pen` | partly | C3 |
| BC-main | C.24 | `lem:C:place` | not covered | C5 |
| BC-main | C.26 | `lem:C:hyper` | not covered | C6 |
| BC-main | C.29 | `prop:C:LM` | not covered | C6 |
| BC-main | C.31 | `rem:C:TB1hyp` | not covered | C8 |
| BC-main | C.32 | `cor:C:cert` | not covered | C9 |
| BC-main | C.34 | `rem:C:accept` | not covered | C11 |
| BC-main | C.35 | `ass:C:program` | partly | C3 |
| BC-main | 2.4 | `def:restriction` | not covered | M1 |
| BC-main | 2.8 | `def:plane` | not covered | M1 |
| BC-main | 2.9 | `def:top` | not covered | M1 |
| BC-main | 2.10 | `def:node` | not covered | M1 |
| BC-main | 2.11 | `def:free` | not covered | M1 |
| BC-main | 4.1 | `rem:runJ` | not covered | M2 |
| BC-main | B.5 (c) | `comp:B:d3` | computation, one part with one agent's program | B10 |
| BC-main | C.37 | `comp:C:runK` | computation without a second program | C13 |
| BC-main | C.38 | `comp:C:runJ` | computation without a second program | C13 |

## (b) Corrections of existing rows

The 21 old rows are all contained in the new rows; several were split. Corrections, each with the pass that asked for it:

| old row | correction | pass |
|---|---|---|
| Lemmas `lem:D:compl` to `lem:D:eval` | "the source gives each in one sentence" replaced: part (iv) of `lem:D:reduction` is used by the source without being stated; the plane and the top of part (ii) are chosen here; `lem:D:eval` is assembled from four places; `def:D:sub` added (row D1) | DEHI, part 3, point 1; D-a, D-b |
| `lem:E:pf`; `thm:R` ... | all four propositions named (not only `prop:R3`, `prop:R4`); the sentence after `def:E:mu` added; "checked by programs of four agents" replaced by the four names (Verifier 2, the structure agent, the writer, a reader); "one sentence on an empty block" is now "two sentences"; the corollary is "assembled", with the fact that its provenance paragraph names no report (rows E1, E2, E3, E10) | DEHI, part 3, point 2 (a) to (e) |
| `lem:H:two` ... `rem:H:trees` | "one count proven in place" replaced by the description of the tops by numberings; words for `rem:H:trees` and for (F4) added; `cor:GAP6` with the floor of run K and the weights (rows H1 to H4) | DEHI, part 3, point 3 |
| `lem:I:4725`; `comp:I:classes` | "a part of Proposition R3 repeated as a computation" replaced: the four classes stated for patterns, derived from `comp:E:classes`, not a second computation (row I3) | DEHI, part 3, point 4 |
| `lem:I:nuE`, `lem:I:R34` | the third part of `lem:I:R34` and its paragraph named (row I1) | DEHI, part 3, point 5 |
| `lem:F2:Epat`, `lem:F2:second`; Step 5 | the description now fits each lemma; `lem:F2:E0` (b) and `def:F2:Epattern` named; for `lem:F2:second` the row says that the two forms are compared in the verifying report of the source; Step 5: the source has the fact as a computed remark, the paper adds that the node has a free label and a home block (rows F2a, F2b) | F1F2G, part 3, point 1 |
| `lem:F1:Dmaps`; `thm:D`, Step 4; `lem:ruleL` | "in a few lines" replaced by "a bracket of one step"; the conditions of the exchanged case and the existence of the map are named; the sentence on the route of Verifier 2 for the mode QD added; `def:F1:children` added (rows F1d, F1e) | F1F2G, part 3, point 2 |
| `thm:F`, Step 7; `cor:F2:Fcor` | "(the source states it for four of the lists)" replaced by "for the nodes of the lists of the theorem"; "the two facts" replaced by "the facts" (row F2c) | F1F2G, part 3, point 3 |
| `lem:G:top`; proof of `thm:P` | the hand derivation follows the verifying report, and what has no report is the form of the paper; the statement of `thm:P` and `def:G:home` added (row G7) | F1F2G, part 3, point 4 |
| `lem:G:F`; `rem:G:pf`, `rem:G:N1` | the clause "two internal notes ... use it in this generality" is left out (the pass: it fits one of the two notes only); `def:G:children` added; for points (2), (3) and the counts the report of Verifier 2 is named (rows G4, G5) | F1F2G, part 3, point 5 |
| `def:G:tree` ... `ass:G:checker` | split into G1 and G2; rows for `def:G:ruleD` and `def:G:ruleP` added (G3, G8) | F1F2G, part 3, point 6 |
| Appendix B, the method behind Claim C1 | the labels `def:B:A4`, `prop:B:A4`, `comp:H4` named; what is new against the source added; the count of the 93 orbits has a row of its own (rows B1, B10) | BC-main, part 3, point 2; B-1, B-8 |
| `def:B:complete`; `prop:B:Y` | split; the definition asks for exactly one member in every orbit; `def:B:Y`, `lem:B:Ycaps`, `lem:B:Ysym` added; the row says that the audit itself has no report of a second agent (rows B3, B8) | BC-main, part 3, point 3; B-6 |
| the row of Appendix C | split into C3, C4, C5, C7, C8, C10, C11; (HP) named; hypothesis (SH) and `lem:C:place` named; Step 2 named; the clause on the penalty heuristic has words in the first two columns; third column: the solvers agent's answers are now cited from its published document | BC-main, part 3, points 4 and 5 |
| `thm:main` with Section 7 | split into M3 (the proof, verified in stage 2) and M4 (the packaging; `C:lists`; the form of `C:arith`) | BC-main, part 3, point 6; M-3 |
| the sentence before the table | rewritten; the statement "each is marked in the text or listed in the list of reformulations" is replaced by the paragraph "Marks", which names the places for which it is false | DEHI, part 3, point 6; F1F2G, part 3, point 7; BC-main, part 3, point 1 |
| third column of every row | replaced by the state of the reports named in the task | task |

## (c) Decisions left to the author

1. **`lem:B:kernel` (B.12), row B4.** Facts, checked by me in the files: `verification2/d4list-source-check.md` (version 3) read `literature/d4-lists.md` with md5 b08e3d1f... and 21,258 bytes; the present file has 44,189 bytes (sha256 022c6ce0...cdc2). The report says "Gap in the text only: ... The proof is short; it is given in 2.5"; the present `d4-lists.md` says in two places that its Section 2.5 answers that remark. So the proof that the paper follows was written after the report. Decision: name the proof to Verifier 2 for stage 4, and say in the provenance paragraph which version the report read. The row says "Ordered, not there, for the proof printed here".
2. **`def:B:Y`, `lem:B:Ycaps`, `lem:B:Ysym`, `prop:B:Y` (B.24 to B.27), row B8.** No second agent has reported on `literature/audit-17-48.md`; `verification2/overview-audit.md` lists it as not examined (pass file). The row says that no report on the audit exists and does not say whether one is ordered. Decision: ask for a report on the audit, or leave the row as the statement of a limit.
3. **`prop:C:LM` (C.29), row C6.** The assembly has not been read by a verifying agent in this form. Decision: name it to Verifier 2 as a first reading for stage 4.
4. **Table `tab:chain` and the diagram of Section 8, row M5.** The row lists the findings of the pass (three rows without a numbered statement in the column "uses"; twenty statements used and without a row; `cor:C:cert` missing; Claims C1 and C3 in the diagram). Decision: correct the table and the diagram, or correct the sentence before the table. When that is done, row M5 has to be changed or removed.
5. **Claim C13 (`C:arith`) is not in the form (a), (b), (c)**; row M4 says so. Decision: bring the claim into the form or leave it.
6. **Claim C9 (`C:lists`)**: the sentence of the pass is in row M4. Decision: keep or drop.
7. **Computations `comp:C:runK`, `comp:C:runJ` (C.37, C.38), row C13.** The pass asks whether the table is meant to hold computations. I put the row in. Its third column says only that no second search program has run; whether one is ordered I could not determine.
8. **Verified text that was only cut into pieces or regrouped** (part 2b of the pass over D, E, H, I) and the ten statements that the pass over F1, F2, G marks as "small": the passes leave open whether they need rows. They are in rows D7, D8, E6, H10, I9, I10, F1j, G7, G10. Decision: keep or drop.
9. **The proof of `cor:O3`, row D6.** The pass asks the author to confirm that the source has no proof. I read `structure/omega-lower-bound.md`: Section 3 has the statement with the label "[proven, given O2]" (lines 76 and 77) and no proof text after it, and the structure agent's reading says of the paper's proof that it "is correct". The provenance paragraph of the corollary does not say that the proof is the paper's, and no mark stands there. Decision: add the sentence or a mark.
10. **The remark "Where the level-6 chain ends" (H.17), row H9.** It needs a label, a sentence in a provenance paragraph and an entry in the list of reformulations. The row names it by its place, because no label exists.
11. **Places without a mark** that the paragraph "Marks" and the rows name: one step of the proof of `lem:F1:Dref`; `rem:F1:ruleL`; `rem:G:other`; `rem:G:exempt`; points (1) and (3) of `rem:C:TB1hyp`; the two paragraphs "What the corollary rests on" in Appendix H; `lem:C:H6caps` and the last three columns of Table `tab:D:examples` (named in a provenance paragraph only). Decision: add marks and entries; then the paragraph "Marks" and the words "no mark in the text" in the rows have to be changed.
12. **The lists of reformulations of Appendices B and C** are not in `reformulations.md` ("Other appendices: To be added ..."). The paragraph "Marks" says so. It has to be changed when the lists are published.
13. **Provenance of `cor:S9`**: it does not say that the report read version 1 of the note (pass over B, C, main text, part 3, point 8). The new paragraph of Section 9.5 names the corollary with Lemma `lem:L7` and reports both comparisons of Verifier 2. Decision: add the sentence to the provenance paragraph.
14. **The proof of `thm:main`, row M3.** In `/tmp/paper-base` the proof names neither Claim C2 nor Claim C3. In the author's working copy (`s6-level7.tex`, changed at 23:28 UTC) the step "Level 7" now names Claims C1, C2, C9, C10. Row M3 is written for the working copy: it says that Claim C3 (`C:d4`) is not named and that one sentence was added after Verifier 2's check. Decision: name Claim C3 in the proof, and then shorten the row.
15. **The paragraph "Which text the reports read" of the opening** describes the changes since stage 2 as they are in the working copy at 00:02 UTC on 19 November: `aD-topblind.tex` unchanged; `aE-twotop.tex` three additions, all inside provenance paragraphs (lines 145, 265, 517); `aH-level6.tex` one word in line 12 and the provenance paragraph of line 48; `aI-level7.tex` the provenance paragraph of line 357; `s4-level5.tex` lines 17 and 38; `s6-level7.tex` line 42; `s5-level6.tex` and `s2-definitions.tex` unchanged. (Compared with `paper/paper-src.zip`, sha256 4e91917b...0def, whose files of these parts have the sha256 values that Verifier 2's report names.) The paragraph has to be read again when the stage is closed.
16. **Row G2** says that finding 1 of the designs agent's reading (the sentence of item (L5) "no wrong verdict occurred in 1,502 test cases for each program" is false by two cases per program) was not yet worked into the text. That sentence is line 515 of `aG-trees.tex` in the base and in the working copy. The clause has to go when the sentence is corrected. The list of reformulations and `aG-notes.md` still say "(L1) to (L5)"; the appendix has six items.
17. **Row A4**: keep or drop (it is not from a pass).
18. **`rem:G:other`**: the pass marks its own classification of this remark as assumed. The row follows the pass ("a summary of the writer").

## (d) Statements of the pass files that are wrong or out of date

1. **Pass over B, C, main text, part 3, point 5 (b)**: "I found no sentence ... that says that the solvers agent was asked to confirm the lemma". Out of date: `solvers/integer-ranges.md` (sha256 c8f0231c...f8c3), Section 9, has the heading "Three confirmations asked by the orchestrator", and its item 9.3 is "The lemma on (H6) (a cap cannot change at a pair-root node): noted; nothing to add". Row C7 cites it.
2. **The same pass, point 5 (a) and item C-3**: the confirmation of the clause on the penalty heuristic was known from a message only. It is published now: the same document, item 9.2, "true, with this reading", with the reading (the node is the stored array with its block numbers; the threshold contains the oscillation bound that the node carries; nothing else enters; soundness does not need the clause). Row C3 cites it.
3. **The same pass, part 3, point 7**: "`solvers/README.md` ... the file is now version 31". The number is right, but it is the version of the document in the project's folder (`droid space doc get` shows version 31, last update 12 November 23:40 UTC). The file has no version line; its head still reads "Rough first version (2026-11-12)". The new paragraph of Section 9.5 says it in this way. The two other cases of that point are confirmed: the sizes and the md5 of `d4-lists.md`, and the words of `addenda-v6-check.md`, Section 5 ("P1 ...: in the text as meant"). Also confirmed: `split-bound-check.md` read the present `split-bound.md` (37,388 bytes, md5 13d6eda5...).
4. **Pass over D, E, H, I, column "in the list of Verifier 2"** for H.21 (`rem:H:S9a`): "no". In the published report the first readings of Appendix H include "the additions in H.21". The other entries of that column agree with Sections 1.1 and 1.2 of the report. Row H10 says "first reading" for the additions of the remark.
5. **The same pass, table, H.1**, quotes the provenance paragraph "No report compares the two versions" of `corollary-S9.md`. Out of date: Verifier 2's check of stage 2, Section 1.1, compared them (Sections 1 to 4 identical).
6. **The same pass, part 3, point 2 (b)**: the count of four agents for the two properties of the nodes could not be confirmed from the appendix. Two of the four now have reports that say it: Verifier 2's check of stage 2, Section 2.1 (all 384 + 128 nodes), and the structure agent's reading, Section 2.5.
7. **Pass over F1, F2, G, part 2a, row 4**: "(the source defines them in one paragraph with the rule, for the class nodes)", marked there as assumed. I read `designs/kindD-tree-rules.md`, Section 2: the children are defined for "a free label of a node"; the words "for the class nodes" are not there. Row F1e leaves them out.
8. **The same pass, part 0**: `aG-trees.tex` changed while the pass ran (127,478 to 127,574 bytes). The difference between the file of stage 3 and the base is three lines of the last section (556, 563, 572), on the structure agent's reading of the checkers. No numbered statement and no provenance paragraph of a numbered statement is touched.
9. **The task text** gives the old paragraph as line 91 and the old subsection as lines 92 to 121. That is right for the working copy; in `/tmp/paper-base` they are line 89 and lines 90 to 119. The task text says that the structure agent calls Lemma D.13 "a first reading"; the words of its report are "New; correct". The row uses the words of the report.
10. **The passes did not examine the third column.** I determined it from the reports that the opening of the new Section 9.6 names, each read by me in the shared folder.

## (e) States of the third column that I could not determine from a report

1. **"Ordered, not there" for stage 3 and the structure agent's reading of F1 and F2**: read in the orchestrator's log (`STATUS-log-continued.md`, entry of 18 November, 22:38 UTC: the check of stage 3 by Verifier 2, "G with the first reading of G.19 to G.25, F1, F2"; "the reading of F1 and F2 by the structure agent"). **"Ordered" for stage 4** and for the check of the method behind Claim C1 "as a first reading": taken from the task text; in `STATUS.md` I found the sentence "The paper will carry the complete proof, and Verifier 2 is to check it as a first reading" and no entry that orders stage 4 by name.
2. **"None, none ordered"** in rows D9, E12 and M2 means: none among the orders named to me. I did not search all messages.
3. **Row B8**: whether a report on the audit of the literature agent is ordered. **Row C13**: whether a second search program is ordered. Both rows say only what exists.
4. **Rows D4, D7, D8, E4, E6, E7, E10, H7, I8, I9**: Verifier 2's report does not name these statements one by one. "Verified" rests on its table of verdicts ("D.1 to D.19", "E.1 to E.28", "H.1 to H.22", "I.1 to I.21": "VERIFIED as proofs", every statement) and on the lists of its Sections 1.1, 1.2, 2.1, 2.2.
5. **Rows H6, H8, H9**: for the definitions and remarks of Appendix H the report says "consistent with their use", and its table of verdicts says "VERIFIED as proofs, every statement". The rows quote the first.
6. **Rows D8, H11, I10 (the places in unnumbered text)**: the report says that it read the four appendix files completely; it does not say anything on these sentences one by one. Row H11 says that the two paragraphs are not named.
7. **Row E8**: the structure agent's reading does not name `rem:E:classi`; the row says so.
8. **Row C8**: the paragraph of the source and the points (1) to (5) of the remark were not compared by me one by one; the row cites Section 5 of `addenda-v6-check.md` for "the paragraph of the source behind points (1) to (5)", as the pass file describes it.
9. **Rows C4, C12**: the solvers agent read an earlier state of Appendix C (832 lines; the base has 876). The provenance paragraph of Section C.4 says that its findings are worked in. I did not compare the two states.
10. **"First reading"** stands only where Verifier 2's report uses these words (its Sections 1.1 and 1.2, Appendices H and I). For Appendices D and E the report has no such list; the rows cite the classes of its Section 6 instead ("a hypothesis written out", "wider than the source's statement, with a proof in the paper", "a computed statement replaced by a computation at reference nodes and a lemma", "new statements with proofs").

## Annex 1. Places of the passes that are not numbered statements, and their rows

| pass | item in the pass | place | row |
|---|---|---|---|
| DEHI | D-f | Section D.6 (d), checks made for this paper (not numbered) | D9 |
| DEHI | D-g | Section D.6 (c), three sentences marked as remarks of this paper (not numbered) | D9 |
| DEHI | E-k | Section E.9, last paragraph, the program of the writer (not numbered) | E12 |
| DEHI | 2b | D.9 `def:D:config` (class V, cut into definition and lemma) | D8 |
| DEHI | 2b | Section D.4, first paragraph, one added sentence (not numbered) | D8 |
| DEHI | 2b | E.15 `lem:E:nodesAB`, E.20 `lem:E:nodesT` with E.19 (class V, regrouped) | E6 |
| DEHI | 2b | E.6/E.7 `comp:E:R2` with `lem:R2` | E5 |
| DEHI | 2b | paragraph "Certificates and trees" of Section E.1 and the naming of the four representatives (not numbered) | E6 |
| DEHI | 2b | the two paragraphs "What the corollary rests on" after H.16 and H.22 (not numbered) | H11 |
| DEHI | 2b | I.4 `lem:I:crude`; I.6/I.7 `comp:I:R27`, `lem:I:R27` (class V, regrouped) | I10 |
| DEHI | 2b | sentences of the writer in unnumbered text of Appendix I (four places) | I10 |
| F1F2G | after F1.30 | the paragraph "Half placed directions" (not numbered; a report exists for its numbers) | F1h |
| BC-main | B-9 | four remarks of the writer and one paragraph in Appendix B (not numbered) | B11 |
| BC-main | C-4 | Section C.4, the algorithm (not numbered) | C12 |
| BC-main | M-3 | Claim C9 `C:lists` (covered in general by the old last row) | M4 |
| BC-main | Section 1, table of claims | Claim C13 `C:arith` not in the form (a), (b), (c) | M4 |
| BC-main | Section 1, steps of the proof | proof of Theorem 6.3: claims not named | M3 |
| BC-main | Section 1, Table `tab:chain` | the chain table and the diagram of Section 8 | M5 |

## Annex 2. Statements that the old table covered ("yes" in the passes), and their rows

| pass | no. | label | row |
|---|---|---|---|
| DEHI | D.2 | `lem:D:compl` | D1 |
| DEHI | D.4 | `lem:D:level3` | D1 |
| DEHI | D.6 | `lem:D:law` | D1 |
| DEHI | D.11 | `lem:D:eval` | D1 |
| DEHI | D.13 | `lem:D:cut` | D2 |
| DEHI | D.18 | `rem:D:pairfree` | D3 |
| DEHI | E.3 | `lem:E:pf` | E1 |
| DEHI | E.4 | `thm:R` | E1 |
| DEHI | E.9 | `def:E:nuB` | E2 |
| DEHI | E.10 | `lem:E:pattern` | E3 |
| DEHI | E.19 | `def:E:nuT` | E2 |
| DEHI | E.22 | `prop:R4` | E2 |
| DEHI | H.7 | `lem:H:two` | H1 |
| DEHI | H.9 | `lem:N` | H2 |
| DEHI | H.14 | `lem:H:4725` | H1 |
| DEHI | H.16 | `cor:MAX6` | H3 |
| DEHI | H.22 | `cor:GAP6` | H3 |
| DEHI | I.13 | `lem:I:nuE` | I1 |
| DEHI | I.18 | `lem:I:R34` | I1 |
| DEHI | I.19 | `lem:I:4725` | I2 |
| F1F2G | F1.24 | `lem:F1:Dmaps` | F1d |
| F1F2G | F1.26 | `thm:D` | F1d |
| F1F2G | F1.29 | `lem:ruleL` | F1e |
| F1F2G | F2.6 | `lem:F2:Epat` | F2a |
| F1F2G | F2.7 | `lem:F2:second` | F2a |
| F1F2G | F2.15 | `def:F2:pattern` | F2d |
| F1F2G | F2.16 | `lem:F2:img` | F2d |
| F1F2G | F2.24 | `cor:F2:Fcor` | F2c |
| F1F2G | G.7 | `lem:G:F` | G4 |
| F1F2G | G.12 | `lem:G:top` | G7 |
| F1F2G | G.19 | `def:G:tree` | G1 |
| F1F2G | G.20 | `def:G:accepted` | G1 |
| F1F2G | G.21 | `prop:tree` | G1 |
| F1F2G | G.22 | `rem:G:pf` | G5 |
| F1F2G | G.23 | `rem:G:N1` | G5 |
| F1F2G | G.24 | `prop:G:mono` | G6 |
| F1F2G | G.27 | `ass:G:checker` | G2 |
| BC-main | B.6 | `comp:H4` | B1 |
| BC-main | B.9 | `def:B:complete` | B3 |
| BC-main | C.21 | `lem:C:G2grp` | C4 |
| BC-main | C.23 | `lem:C:G2` | C4 |
| BC-main | C.25 | `lem:C:SH` | C5 |
| BC-main | C.27 | `lem:C:H6caps` | C7 |
| BC-main | C.30 | `prop:TB1` | C8 |
| BC-main | C.33 | `lem:C:pieces` | C10 |
| BC-main | C.36 | `rem:C:variants` | C11 |
| BC-main | 6.3 | `thm:main` | M3 |
| BC-main | 6.3 | `thm:main` | M4 |

## Annex 3. All rows of the new table

| row | numbered statements (labels) | places without a number |
|---|---|---|
| A1 | `lem:pairfree`, `rem:A:gap1` | 0 |
| A2 | `lem:A:restr` | 0 |
| A3 | `lem:O` | 0 |
| A4 | `def:A:instance`, `thm:A:hintgeneral`, `rem:A:delicate`, `thm:hint`, `lem:A:L2`, `lem:L5`, `cor:descent`, `lem:count6` | 0 |
| B1 | `def:B:A4`, `prop:B:A4`, `comp:H4` | 0 |
| B2 | `lem:B:avg`, `lem:B:sym`, `lem:B:placed`, `lem:B:cut`, `lem:B:phi` | 0 |
| B3 | `def:B:complete` | 0 |
| B4 | `lem:B:kernel` | 0 |
| B5 | `def:B:A4list` | 0 |
| B6 | `def:B:S4`, `lem:B:R2p`, `prop:B:d4search` | 0 |
| B7 | `rem:B:engine` | 0 |
| B8 | `def:B:Y`, `lem:B:Ycaps`, `lem:B:Ysym`, `prop:B:Y` | 0 |
| B9 | `prop:B:Eprime` | 0 |
| B10 | `comp:B:d3` | 0 |
| B11 | (none) | 5 |
| C1 | `def:C:list` | 0 |
| C2 | `lem:C:pattern`, `lem:C:L6` | 0 |
| C3 | `rem:C:pen`, `ass:C:program` | 0 |
| C4 | `lem:C:G2grp`, `lem:C:G2` | 1 |
| C5 | `lem:C:place`, `lem:C:SH` | 0 |
| C6 | `lem:C:hyper`, `prop:C:LM` | 0 |
| C7 | `lem:C:H6caps` | 0 |
| C8 | `prop:TB1`, `rem:C:TB1hyp` | 0 |
| C9 | `cor:C:cert` | 0 |
| C10 | `lem:C:pieces` | 0 |
| C11 | `rem:C:accept`, `rem:C:variants` | 0 |
| C12 | (none) | 1 |
| C13 | `comp:C:runK`, `comp:C:runJ` | 0 |
| D1 | `lem:D:compl`, `lem:D:level3`, `lem:D:law`, `lem:D:reduction`, `lem:D:eval`, `def:D:sub` | 0 |
| D2 | `lem:D:cut` | 0 |
| D3 | `rem:D:pairfree` | 0 |
| D4 | `rem:D:bell` | 0 |
| D5 | `ex:D:seven` | 0 |
| D6 | `cor:O3` | 0 |
| D7 | `rem:D:use` | 0 |
| D8 | `def:D:config` | 1 |
| D9 | (none) | 2 |
| E1 | `lem:E:pf`, `thm:R` | 0 |
| E2 | `def:E:mu`, `def:E:nuB`, `def:E:nuT`, `prop:R3`, `prop:R4`, `prop:R3p`, `prop:R4p` | 0 |
| E3 | `lem:E:pattern` | 0 |
| E4 | `lem:E:proj`, `lem:E:transport` | 1 |
| E5 | `lem:R2`, `comp:E:R2` | 0 |
| E6 | `cor:E:R1`, `lem:E:nodesAB`, `lem:E:nodesT` | 2 |
| E7 | `prop:R3` | 0 |
| E8 | `rem:E:classi` | 0 |
| E9 | `prop:T` | 0 |
| E10 | `cor:E:nodes` | 0 |
| E11 | `prop:R3p`, `prop:R4p` | 0 |
| E12 | (none) | 1 |
| F1a | `lem:F1:action`, `lem:F1:normal`, `lem:F2:hyp` | 0 |
| F1b | `lem:F1:zero` | 0 |
| F1c | `lem:F1:Dref` | 0 |
| F1d | `lem:F1:Dmaps`, `thm:D` | 0 |
| F1e | `def:F1:children`, `lem:ruleL` | 0 |
| F1f | `rem:F1:PPUV` | 0 |
| F1g | `rem:F1:ruleL` | 0 |
| F1h | `comp:F1:PP`, `comp:F1:children` | 1 |
| F1i | `comp:F1:Dclass` | 0 |
| F1j | `lem:F1:Qinv`, `lem:F1:Dinv`, `def:F1:PPconf`, `def:F1:UVconf`, `def:F1:Dcase` | 0 |
| F2a | `lem:F2:E0`, `def:F2:Epattern`, `lem:F2:Epat`, `lem:F2:second` | 0 |
| F2b | `thm:E`, `thm:F` | 0 |
| F2c | `thm:F`, `cor:F2:Fcor` | 0 |
| F2d | `def:F2:pattern`, `lem:F2:img` | 0 |
| F2e | `rem:F2:exch` | 0 |
| F2f | `comp:F2:Q4` | 0 |
| F2g | `rem:F2:Estruct`, `rem:F2:Fstruct` | 0 |
| F2h | `cor:F2:roots` | 0 |
| G1 | `def:G:tree`, `def:G:accepted`, `prop:tree` | 0 |
| G2 | `ass:G:checker` | 0 |
| G3 | `def:G:ruleD` | 0 |
| G4 | `def:G:children`, `lem:G:F` | 0 |
| G5 | `rem:G:pf`, `rem:G:N1` | 0 |
| G6 | `prop:G:mono` | 0 |
| G7 | `lem:G:top`, `def:G:home`, `thm:P` | 0 |
| G8 | `prop:Pleaf`, `def:G:ruleP` | 0 |
| G9 | `comp:G:sharp` | 0 |
| G10 | `lem:G:compl`, `rem:G:other`, `rem:G:exempt`, `rem:G:free` | 0 |
| H1 | `lem:H:two`, `lem:H:4725` | 0 |
| H2 | `lem:N` | 0 |
| H3 | `cor:MAX6`, `cor:GAP6` | 0 |
| H4 | `lem:H:facts`, `rem:H:trees` | 0 |
| H5 | `lem:I` | 0 |
| H6 | `def:names` | 0 |
| H7 | `lem:NB` | 1 |
| H8 | `def:T19` | 0 |
| H9 | (remark without a label) | 0 |
| H10 | `prop:S9aF`, `rem:H:S9a` | 0 |
| H11 | (none) | 2 |
| I1 | `lem:I:nuE`, `lem:I:R34` | 0 |
| I2 | `lem:I:4725` | 0 |
| I3 | `comp:I:classes` | 0 |
| I4 | `thm:I:R7` | 0 |
| I5 | `prop:I:T7` | 0 |
| I6 | `def:I:infl`, `def:I:patterns` | 2 |
| I7 | `lem:I:nodes`, `lem:I:lift` | 0 |
| I8 | `cor:I:classi` | 0 |
| I9 | `prop:I:AV`, `lem:I:INF` | 0 |
| I10 | `lem:I:crude`, `comp:I:R27`, `lem:I:R27` | 4 |
| M1 | `def:restriction`, `def:plane`, `def:top`, `def:node`, `def:free` | 0 |
| M2 | `rem:runJ` | 0 |
| M3 | `thm:main` | 0 |
| M4 | `thm:main`, `C:lists`, `C:arith` | 1 |
| M5 | (none) | 2 |
