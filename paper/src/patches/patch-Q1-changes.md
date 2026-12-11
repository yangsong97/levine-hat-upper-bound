# patch-Q1: changes for the twelve findings of Verifier 2's check of stage 3

Sub-agent Q1 of the reductions agent, 19 November 2026. Patch: `/home/factory-user/work/hats/audit/patch-Q1.py` (101 calls of `rep`, in five groups). Base: `/tmp/paper-base3`. The working copy itself was not edited.

Inputs read completely: `verification2/paper-stage3-check.md` (31,721 bytes, sha256 7a70aafb853c5ea69da43bf6ae8e5564ffc0bd1c24d1094e89d3861be87d822c) with its archive `verification2/paper-stage3-check.zip` (68,665 bytes, dd4e50b5c64b1a498ba8273b8c8a50462d118f5fe6d51c5689df6dd4e0516bfe; all logs and the outputs of `item4/` read); `verification2/checker-W-range-scan.md` (7e49fd08...3a4d); `verification2/checker-W-range.md` (7fd28362...4033); `verification2/version-coverage.md`, which is now **version 2** (23,125 bytes, 6f1b5cdc8266e3e083788933d25e5797fb42bc83db21959ff63e68aaf82f0d3e); `README.txt`, `SHA256SUMS`, `pyW.log`, `pyW2.log` of `paper/checks/checker-W-defect-py.zip` (version 2, 8,356 bytes, cbc5b3be...e8b8).

Test (fresh copy of BASE, patch applied, `python3 checks/gen_aJ.py && python3 checks/gen_aJ_docs.py`, `python3 checks/labels.py`, `tectonic --keep-logs main.tex`): patch without assertion error; labels: 0 duplicate, 0 undefined; **367 pages, 0 lines with "Overfull", 0 with "undefined"**, 0 LaTeX warnings. For comparison, BASE without the patch and with the two generators run: 360 pages. A dry run on a copy of the working copy as it stood at 00:57 UTC: all 101 replacements apply (four of the ten files had changed against BASE by then).

## 1. GAPS AND CONTRADICTIONS

No error and no gap in a proof was found by me; I did not check the mathematics. The following points are contradictions between documents, or facts that are newer than BASE and that the brief did not name.

1. **Finding 7 and the count of programs.** The finding says that with the scan report the reading covers "five programs". By the two reports, `checker-W-range.md` reads two programs (`treechk6`, `treechk`), and `checker-W-range-scan.md`, Section 3, reads the five sources `treechk2.cpp` to `treechk6.cpp`. Together that is six programs. BASE said "two" and "its four other checkers", which is right. The patch names the programs: two in the first report, five sources in the addition, six programs in all. It does not write "five programs" for the total.
2. **`verification2/version-coverage.md` is version 2 since 00:30 UTC** (one minute after BASE was taken). The check of stage 3 cites the sha256 of version 1 (6d96e084...) and says that version 2 is due. Version 2 changes two rows. One of them matters for Appendices F1 and G: Section 4.12 of the addenda as Verifier 2 read it in version 8 is recorded (79 lines, 16,077 bytes) and is equal, byte for byte, to Section 4.12 of the present version 10. BASE says "This gap is open" in `aG-trees.tex` (provenance of rule (R)), in `aF1-pairs-QD.tex` (two provenance paragraphs), in `s9-status.tex` ("One gap is left in a text of the chain") and in `aH-level6.tex` (line 231). The patch corrects the first three files in a separate last group ("V-versions", four replacements), so that it can be dropped as a whole. `aH-level6.tex` is not named in the brief and is not touched (Section 4 below, item 5). The long paragraph of `s9-status.tex` that describes version 1 of the table (line 96) is not touched either (Section 4, item 6).
3. **`structure/paper-appendices-reading.md` is version 2 since 00:29 UTC**, with Appendices F1 and F2 added (68,935 bytes, sha256 1bc0b1ce8234c2087b667955eee4f3bfb46a14f3bfad1c0d2dab3ef3cf646eb4). BASE says in 18 rows of the table of Section 9.6 "Ordered, not there: ... the structure agent's reading", and in the paragraph "The third column" that this reading is announced for version 2. This report is not part of my assignment and I did not read it. The patch keeps the words "Ordered, not there: the structure agent's reading" in these rows (they stand outside every `old`), so they are false as soon as that report is taken up. Somebody has to change them.
4. **The generated files of BASE are older than the generator output.** `aJ-computations.tex` has 197,859 bytes in BASE; the generator, run on BASE without any patch, writes 288,740 bytes (with the patch 290,034). `aJ-docs.tex`: 14,640 bytes in BASE, 16,278 from the generator, 16,418 with the patch. The page count above is for the regenerated files. The generator also rewrites `artifacts.sha256`, `artifacts-members.sha256` and `checks/gen_aJ.log` in the directory in which it runs.
5. **Finding 12 also concerns a frozen source.** The incomplete list of lines (770, 884, 886, 973, 1003, 1104) is the list of the solvers agent's audit, `solvers/integer-ranges.md`, Section 9.1 ("The same integrality carries every other use of FloorCap: ..."), in version 1 and in the present version 2 (sha256 611055d3...01b1). Erratum 35 and the provenance paragraph of Appendix C copied it. In the source of version 7.3 the name `FloorCap` occurs in exactly twelve lines: 95 (declaration), 770, 884, 886, 970, 973, 974, 980, 1003, 1078 (assignment), 1104, 1326. I patched row 35 and the paragraph of Appendix C. Whether the sentence of the audit gets an entry of its own in the errata list is for the main agent; the head and the counts of the list are not changed by the patch.
6. **Finding 3, "(H18) is measured on all streams that `treechk6` read for the claims".** The reports show this for the runs of Verifier 2: the 1,306 streams, the 131 streams, the tree of class (ii) and the 128 files at 4725, and the file of the two certificates. For the 147 streams and the 15 files that `treechk6` read on the machine of the designs agent (version 2 of `designs/treecheck2p-W-range.md`) I know of no count of digits. The patch therefore says "on every stream that `treechk6` read for a claim of this paper in a run of Verifier 2".
7. **A log of the check and its text.** `files_check2.log` in the archive of the check says "Table F2:files: rows ok 56 bad 1", and the report says that bytes and sha256 are right for all 57 rows. The two agree: the one row is `kindE_orbits5.txt`, where the log compares a count of lines ("LINES kindE_orbits5.txt 11 13": the table says "11 partitions", the file has 13 lines) and finds bytes and sha256 equal ("DIFF kindE_orbits5.txt 1589 1589"). Nothing to change. In the same way "entries ok 47 bad 2" of `files_check.log` is finding 11.
8. **The head of the table of Section 9.6** says "state on 18 November 2026, {TIME} UTC". The rows of Appendices F1, F2 and G now name a report of 19 November 2026, 00:23 UTC. I did not change the head (Section 4, item 7).

## 2. The twelve findings

| no. | state in BASE before the patch | what the patch changes | not changed, and why |
|---|---|---|---|
| 1 | **partly.** The wrong sentence was already corrected in (L1) of `aG-trees.tex`, and the provenance paragraph cites version 2 of `checker-W-defect-py.zip`. Missing: that Verifier 2 ran the program. `s9-status.tex`, item on the defect, part (4): no wrong sentence. `aG-notes.md`, `checks/reformulations-base.md`: no occurrence. | `aG-trees.tex`: one passage at the end of (L1) on the four runs of Verifier 2; the provenance paragraph names finding 1 and the outputs `item4/pb_stream*.out`. `s9-status.tex`, item on the defect, part (4): one sentence. | `checks/aJ-tpl-3.tex`, item on `pb_check.py`: its last sentence "It is in no report of another agent" is overtaken; forbidden place (Section 4, item 2). Row `pb_check.py` of the table of programs: forbidden (Section 4, item 3). |
| 2 | **already answered** in (L3), (L6), row `treechk6`, `s9-status.tex` (item on the defect), `s7-claims.tex` (Claim C:ladder), `checks/aJ-tpl-4.tex` (lines 157 to 161). "Six streams" and "two scans running" stand only as dated quotations with the result after them. | nothing | |
| 3 | **already answered** in (L4), in the cell of row `treechk6`, in `s9-status.tex` and `s7-claims.tex`. | `aG-trees.tex`, (L4): two sentences. The hypothesis also holds in the file of the two certificates; it is measured on every stream of a run of Verifier 2. | The designs agent's pass: Section 1, item 6. |
| 4 | **partly.** Corollary W' and Proposition W_2 are in (L4) and in the cell. The row has `treechk4`, with "No report names treechk4 as the checker of a tree of a claim". "open (D2)" for streams of the designs agent's generator. | Row `treechk2` to `treechk5`: `treechk4` read no tree of a claim and was used for controls of rule (S); the hypotheses of the proof for `treechk2` (denominator of 0 or below accepted, no run with one; no number of 2^63 or more); the 131 streams measured by V2 (8,256, at most 10 blocks). | "No second agent has read these four programs: open" stays; it is still true. The cells on the unstored streams of Claims C10 and C11 ("open (D2)"): do not touch (Section 4, item 4). |
| 5 | **not answered.** | `aG-trees.tex`: both cells of the row; the sentence of (L4) "No report says that treechk6 read ..." replaced by the run of 19 November and the second reading of the function by its author; row `treechk6` (two cells); provenance; rows of the table of sources. `s9-status.tex` (item on the defect); `s7-claims.tex` (Claim C:R34); `checks/aJ-tpl-3.tex` (two sentences). | |
| 6 | **not answered.** | `aG-trees.tex`, (L3): the fourth tolerance, with the sentence that the comparison of (L6) is about the first three and that no such entry occurs in the 1,306 streams. | |
| 7 | **partly** ("two of its own programs", then "its four other checkers"). | `aG-trees.tex`, first item of "What this evidence does not cover": the programs are named; five sources in the addition; six programs in all. | "five programs" as the total is not written (Section 1, item 1). |
| 8 | **partly.** The versions of `d6-light.md` ([GAP 1]) and Sections 1.1, 1.2 of the addenda were already answered from `version-coverage.md`. Not answered: [GAP 2], [GAP 5], [GAP 6]; the rows of Section 9.6. | `aG-trees.tex`: [GAP 2] confirmed by finding 8; [GAP 5] and [GAP 6] closed by Section 1.2 of the check; a paragraph on the check in the introduction with the state of all six marks. `s9-status.tex`: rows G1 to G10. `aG-notes.md`: state of GAP 2, 5, 6 and of two items of list (c). | |
| 9 | **partly.** `main.tex` and the appendix have (L1) to (L6). `aG-notes.md` (lines 31 and 127) has "(L1) to (L5)" and "one defect"; so have the generated `reformulations.md` (line 211) and `changes.md` (line 247), and `checks/aJ-tpl-4.tex` (line 32). `checks/reformulations-base.md` has no occurrence. | `aG-notes.md`: line 31 "(L1) to (L6)"; in the row of the history table the old wording is kept as the state of that revision, and the present heading and items are added. | `checks/aJ-tpl-4.tex` line 32: forbidden (Section 4, item 1). `reformulations.md`, `changes.md`: generated; run the generators. |
| 10 | **not answered.** | `aF1-pairs-QD.tex`, evidence (c) of Computation comp:F1:PP: the line "per g: ..." of `logs/pairs_own.log` is quoted in full; "printed in no source document and in the text of no report". The log is added to the list of files as a member of its archive. `s9-status.tex`, row F1h. | |
| 11 | **not answered** (BASE: "in the directory reviews/aF1 of the paper and not in the shared folder"). | `aF1-pairs-QD.tex`, list of files: the two programs are members of `paper/reviews.zip` (312,843 bytes, af32fa91...de29). | If `paper/reviews.zip` is published again, its size and hash change. |
| 12 | **not answered.** | `checks/source-errata.src.md`, row 35 only: lines 970, 974 and 980, who found them, and that a sub-agent looked at them. `aC-search.tex`: the same list in the provenance paragraph before Section sec:C:proof, and a row for the report in the table of sources of Appendix C. | Head and counts of the errata list. `s9-status.tex` and `checks/aJ-tpl-2.tex` do not have the list (grep for 1003 and 1104: no hit). |

Beyond the findings (points (a) to (c) of the brief): one new paragraph "The check of this appendix by a second agent" in each of `aF1-pairs-QD.tex`, `aF2-pairs-EF.tex`, `aG-trees.tex`; additions to eleven provenance paragraphs of F1 and F2; `s9-status.tex`: the item "Proofs on paper", the paragraphs "The third column" and "Which text the reports read", and all 28 rows of Appendices F1, F2 and G in the table of Section 9.6; rows for the report and its archive in the tables of sources of `aG-trees.tex`, `aF1-pairs-QD.tex`, `aF2-pairs-EF.tex`, `aC-search.tex`; one row in `checks/paper_sources.txt`. `s8-chain.tex`, `s11-credit.tex` and `main.tex` have no sentence of the kind named in point (a) (grep for "stage-2-check", "stage2-check", "awaited", "not yet", "third stage", "stage 3"); they are not changed. Statements are cited by `\ref` only. The numbers G.19 and so on of the check were mapped through the labels and through `pdf_statements3.log` and `pdf_statements3_F.log` of its archive: G.19 def:G:tree, G.20 def:G:accepted, G.21 prop:tree, G.22 rem:G:pf, G.23 rem:G:N1, G.24 prop:G:mono, G.25 rem:G:exempt, G.26 rem:G:free, G.27 ass:G:checker; F1.24 lem:F1:Dmaps, F1.25 comp:F1:Dclass, F1.26 thm:D, F1.29 lem:ruleL, F1.30 comp:F1:children; F2.6 lem:F2:Epat, F2.7 lem:F2:second, F2.11 rem:F2:E43, F2.15 def:F2:pattern, F2.16 lem:F2:img, F2.17 thm:E, F2.23 thm:F, F2.30 cor:F2:roots.

## 3. Every replacement of the patch, in order

The groups are those of the patch: A-aG (21 replacements, `aG-trees.tex`), B-aF (24, Appendices F1 and F2), C-s9s7 (40, `s9-status.tex` and one in `s7-claims.tex`), D-other (12: templates of Appendix J, Appendix C, errata, notes, list of sources), V-versions (4: version 2 of the table of versions; can be dropped as a whole).
### 1. `aG-trees.tex`: introduction of Appendix G, after its last sentence: new paragraph "The check of this appendix by a second agent"

Group: A-aG. Source of the new facts: paper-stage3-check.md, Sections 0, 1.1, 1.2, 1.3, 7 (findings 1 to 9), 8; "How the PDF was compared with the source"; bytes and sha256 of the report and of its archive computed on the shared folder; the comparison of aG-trees.tex of paper/paper-src.zip (stage 3) with BASE made by me with diff (changed lines 141, 163, 200, 379, 496, 498 and from 509 on)

Old:

```
Table~\ref{tab:G:sources} at the end of the appendix gives the full values.
```

New:

```
Table~\ref{tab:G:sources} at the end of the appendix gives the full values.

\paragraph{The check of this appendix by a second agent.} Verifier 2 has checked this appendix in the third stage of its check of this paper (\file{verification2/paper-stage3-check.md}, version 1 of 19 November 2026, 00:23 UTC; 31{,}721 bytes, sha256 \sha{7a70aafb}; its programs and logs are in \file{verification2/paper-stage3-check.zip}, \sha{dd4e50b5}). Its verdict for the statements of Sections~\ref{sec:G:notation} to~\ref{sec:G:tree}, from Lemma~\ref{lem:G:compl} to Remark~\ref{rem:G:free}, is ``VERIFIED as proofs, every statement; every number computed again'' (its Sections 0 and 1.1), and for the three appendices of that stage ``No error and no gap in a statement or a proof of Appendices F1, F2 and G''. Definitions~\ref{def:G:tree} and~\ref{def:G:accepted}, Proposition~\ref{prop:tree}, Remarks~\ref{rem:G:pf}, \ref{rem:G:N1}, \ref{rem:G:exempt} and~\ref{rem:G:free} and Proposition~\ref{prop:G:mono} had not been read by a second agent before; for them the verdict is ``first reading; VERIFIED as proofs. No error and no gap'' (its Section 1.2). The check relied on the following and did not check it: Computation~\ref{comp:H4}, which is behind the rules (R) and (P) (``not checked by me in any report''), and Theorem~\ref{thm:R}, which Verifier 2 verified in its check of the second stage. It does not verify Assumption~\ref{ass:G:checker}, which is in its words ``an assumption about programs and machines''. It did not reproduce the count of 32 of 350 test nodes in Remark~\ref{rem:G:N1}. In Section~\ref{sec:G:checkers} it compared every sentence that names Verifier 2 as its source with its own reports and found each accurate, it computed the arithmetic again, and it did not check the statements about programs of other agents that it has not read. It read the source file of this appendix in the stage of 18 November 2026, 22:34 UTC, and it compared the PDF with the source by program (the numbered statements and the integers of four or more digits), not word by word. Since that stage the appendix has been changed in provenance paragraphs and in Section~\ref{sec:G:checkers} from the paragraph ``What a checker does'' on (computed for this paper by a comparison of the two source files); no statement and no proof of Sections~\ref{sec:G:notation} to~\ref{sec:G:tree} was changed. Nine of the twelve findings of the check concern this appendix: one wrong sentence in item (L1) about a program of the reductions agent, cells of Table~\ref{tab:G:programs} and sentences that later reports had overtaken, provenance, and wording. Of the marks [GAP 1] to [GAP 6] of this appendix, [GAP 5] and [GAP 6] are closed by this check; [GAP 1] and [GAP 2] are closed by the table of versions of Verifier 2, which the check confirms; [GAP 3] and [GAP 4], which note status lines and the use of a letter in the sources, are unchanged.
```

### 2. `aG-trees.tex`: provenance paragraph of Section sec:G:D, the sentence with the mark [GAP 2]

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 7, finding 8

Old:

```
that report states that it checked version 4 of \file{d6-light.md}, which has no Section 4a \textbf{[GAP 2]}.
```

New:

```
that report states that it checked version 4 of \file{d6-light.md}, which has no Section 4a \textbf{[GAP 2]}. Verifier 2 confirms this in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 7, finding 8): \file{d6-light-check.md} read version 4, which has no Section 4a, and the report that read Section 4a is \file{shallow-search-check.md}, in versions 6 and 7 of the file; Section 4a is identical from version 6 to the present text. So the mark is closed as a question of fact. The citations in the later reports stay as they are.
```

### 3. `aG-trees.tex`: provenance paragraph of Section sec:G:tree, the sentence after the mark [GAP 6]

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 1.2 (first paragraph and the items on Definitions G.19, G.20 and Proposition G.21, which are def:G:tree, def:G:accepted, prop:tree) and Section 7, finding 8

Old:

```
from the sources of Sections~\ref{sec:G:D} to~\ref{sec:G:S} and from the descriptions of the rules in the headers of the checkers.
```

New:

```
from the sources of Sections~\ref{sec:G:D} to~\ref{sec:G:S} and from the descriptions of the rules in the headers of the checkers. The mark is closed since 19 November 2026: Verifier 2 read the two definitions and Proposition~\ref{prop:tree} in its check of the third stage of this paper, as a first reading (``No report of mine had read a written definition of this kind''). It finds both definitions ``complete for the proof that uses them'' and the proposition ``Verified as a proof'', and it notes that the statement is about pair-free completions only and that the proposition says so (\file{verification2/paper-stage3-check.md}, Section 1.2).
```

### 4. `aG-trees.tex`: provenance paragraph of Section sec:G:tree, end of its first paragraph (Remarks rem:G:exempt, rem:G:free)

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 1.2 ("Remarks G.25, G.26: right"), Section 2.1 (the 1,013 children) and Section 2.2 (the 104 and 168 roots)

Old:

```
the property of the children is taken from the two statements of this paper that the remark names.
```

New:

```
the property of the children is taken from the two statements of this paper that the remark names. Verifier 2 read both remarks in the same check (``right''; its Section 1.2). It computed the property of the children again: among the 1{,}013 children of Computation~\ref{comp:F1:children} and among the 104 and 168 roots of Corollary~\ref{cor:F2:roots}, none has a half placed direction or a block with both labels of a direction (its Sections 2.1 and 2.2).
```

### 5. `aG-trees.tex`: provenance paragraph of Section sec:G:tree, end of its second paragraph (Remarks rem:G:pf, rem:G:N1)

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 1.2 (items on Remarks G.22, G.23); the log f1_zero.log of paper-stage3-check.zip (line "level 2, label (3,1) unplaced ...: nodes 52 ; ... : 11" and the example "number 4480 largest value of a completion 4760")

Old:

```
computed by the reviewer of this appendix and by nobody else.
```

New:

```
computed by the reviewer of this appendix and by nobody else. Both remarks were read by Verifier 2 in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 1.2), as a first reading. Of Remark~\ref{rem:G:pf} it says ``right'', and that it found no place other than the four of point (3) at which the paper passes to all completions, in Appendices~\ref{app:E}, \ref{app:H}, \ref{app:I}, \ref{app:F1} and~\ref{app:F2} and in this one; it had not read Sections~\ref{sec:claims} and~\ref{sec:chain}. Of Remark~\ref{rem:G:N1} it says that ``each row is right'' and that the sentence on (N1) at every vertex ``is proven by its two reasons''. It did not reproduce the count of 32 of 350 test nodes. It computed an illustration of its own of the same fact: at level 2, with one label unplaced and the five other labels placed, 11 of the 52 nodes have the number of Definition~\ref{def:G:cert}, with $W=1$ and no weights, below the largest value of a completion, and at one of them the two numbers are 4480 and 4760 (log \file{f1_zero.log} of its archive).
```

### 6. `aG-trees.tex`: provenance paragraph of Section sec:G:tree, third paragraph (Proposition prop:G:mono), the sentence with the mark [GAP 5]

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 1.2 (item on Proposition G.24, which is prop:G:mono) and Section 7, finding 8

Old:

```
No verifying report lists the general statement for trees with leaves of rule (P) as a verified proposition \textbf{[GAP 5]}.
```

New:

```
Until 19 November 2026 no verifying report listed the general statement for trees with leaves of rule (P) as a verified proposition \textbf{[GAP 5]}. The mark is closed: in its check of the third stage of this paper Verifier 2 verified Proposition~\ref{prop:G:mono} as a proof, ``for trees with leaves of rule (P) as well'' (\file{verification2/paper-stage3-check.md}, Section 1.2 and Section 7, finding 8).
```

### 7. `aG-trees.tex`: item (L1), after its last sentence (on pb_check.py)

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 7, finding 1 (numpy 2.5.4, Python 3.12.3; "(C2) FAILS", exit status 1; error at W = 2^63; "nothing false is accepted"; "a program that I have not read"); the outputs item4/pb_stream1.out (verdict ok, 7600/3), pb_stream2.out (5040), pb_stream3.out ("(C2) FAILS"), pb_stream4.err (OverflowError) of paper-stage3-check.zip, read by me

Old:

```
and for $W\ge2^{63}$ it ends with an error and without a verdict.
```

New:

```
and for $W\ge2^{63}$ it ends with an error and without a verdict. Verifier 2, a second agent, ran this program on the four test streams that its author published (numpy 2.5.4, Python 3.12.3) and found the outcomes that the author states: the record of (L5) in the format of this program gets the verdict ``ok'' with the bound $\frac{7600}3$; the control with $W=1$ gives 5040; the valid record with $W=2^{62}$ and no weights is refused (``(C2) FAILS'', exit status 1); and with $W=2^{63}$ the program stops with an error. In the last two runs nothing false is accepted. Verifier 2 ran the program and did not read it.
```

### 8. `aG-trees.tex`: item (L3), last paragraph: the tolerances of treechk6 in reading

Group: A-aG. Source of the new facts: checker-W-range-scan.md, Section 5, item 4 (test L1p) and Section 1 (row "entries with w lines and no W line: 0"); paper-stage3-check.md, Section 7, finding 6

Old:

```
These tolerances do not affect \file{treechk6} itself, which judges an entry as it reads it; they matter when another program reads the same bytes (item (L6)).
```

New:

```
In its report on the scan the author adds a fourth tolerance: an entry with weight lines and no line \texttt{W} is not counted as an entry with weights and closes nothing (its test L1p). These tolerances do not affect \file{treechk6} itself, which judges an entry as it reads it; they matter when another program reads the same bytes (item (L6)). The comparison of the two programs in (L6) is about the first three. An entry of the fourth kind does not occur in the 1{,}306 streams, by the scan of Verifier 2 (\file{verification2/checker-W-range-scan.md}, Section 1 and Section 5, item 4).
```

### 9. `aG-trees.tex`: item (L4), first paragraph: where the hypothesis on the digits is measured

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 4, item 2 ("(H18) holds" for typeB_twisted_certs.txt) and Section 7, finding 3

Old:

```
no number of a weight line has more than 4 digits there (\file{verification2/checker-W-range-scan.md}, Sections 1 and 2).
```

New:

```
no number of a weight line has more than 4 digits there (\file{verification2/checker-W-range-scan.md}, Sections 1 and 2). It holds as well in the file of the two certificates of the classes (iii) and (iv) of Proposition~\ref{prop:R3}, which \file{treechk6} read on 19 November 2026 (next paragraph). So the hypothesis is measured on every stream that \file{treechk6} read for a claim of this paper in a run of Verifier 2.
```

### 10. `aG-trees.tex`: item (L4), second paragraph: the two certificates of the classes (iii) and (iv)

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 4, items 1 and 2; the outputs item4/run_1.out, run_2.out, c1a.out, c1b.out, c2a.out, c2b.out of paper-stage3-check.zip, read by me (lines "root closed: YES", "with W 2 (invalid 0", "largest leaf bound = 14179735/3096", "largest leaf bound = 9735245/2064", "STATEMENT (n_E = 0)"); db_check.py in verification2/structure-theorem-check-code.zip (sha256 dc00ab06..., 106 lines; imports sys and fractions.Fraction; function check_entry), opened by me; typeB_twisted_certs.txt in reductions/d6-code-logs.zip (3,254 bytes, 2 NODE entries, 76 weight lines), counted by me

Old:

```
No report says that \file{treechk6} read the two single certificates of the classes (iii) and (iv) of Proposition~\ref{prop:R3}.
```

New:

```
The two single certificates of the classes (iii) and (iv) of Proposition~\ref{prop:R3} had been checked by a Python function of Verifier 2 and not by \file{treechk}. On 19 November 2026 Verifier 2 read them with \file{treechk6}. The file \file{typeB_twisted_certs.txt} (3{,}254 bytes, 2 entries, 76 weight lines; a member of \file{reductions/d6-code-logs.zip}) was given to the program twice, each time with the root of one entry, a root with 3 blocks for class (iii) and a root with 4 blocks for class (iv). Both runs end with the exit status 0 and with the statement without an exempt leaf at 4725, with no invalid entry and with the largest leaf bounds $\frac{14179735}{3096}$ and $\frac{9735245}{2064}$; the numbers $N$ and $\sum_zP^*_z$ are those of the file and of the Python function. As controls, each entry is accepted at exactly its bound and refused, with the exit status 1, when the numerator of the threshold is lowered by 1. In this file the largest $W$ and the largest weight are 8{,}256, no entry has more than 4 blocks, every line has the strict form, and no number of a weight line has more than 18 digits (its report on the third stage of this paper, \file{verification2/paper-stage3-check.md}, Section 4; the lines ``root closed: YES'', ``with W 2 (invalid 0'' and ``largest leaf bound = 14179735/3096'', respectively ``largest leaf bound = 9735245/2064'', of the two outputs in its archive were read for this paper). The Python function is \texttt{check\_entry} of the file \file{db_check.py} (106 lines, sha256 \sha{dc00ab06}). For the same report its author read it again, every line: the file imports \texttt{sys} and \texttt{fractions.Fraction} and nothing else, it uses no array library and no type of fixed width, and every number in it is a Python integer or a fraction. This is a reading by the author of the program and not by a second agent. The author states two limits: the function does not test $W\ge1$ (the file has $W=8{,}256$), and it parses numbers with the Python function \texttt{int}.
```

### 11. `aG-trees.tex`: Table tab:G:programs, row treechk6, second column

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 4, item 2

Old:

```
and the 131 trees of Propositions~\ref{prop:R3p}, \ref{prop:R4p}&$W\le2\cdot10^9$, weights
```

New:

```
and the 131 trees of Propositions~\ref{prop:R3p}, \ref{prop:R4p}. On 19 November 2026 the two certificates of the classes (iii), (iv) at 4725&$W\le2\cdot10^9$, weights
```

### 12. `aG-trees.tex`: Table tab:G:programs, row treechk6, fourth column

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 4, item 2 ("W = 8256, largest weight 8256, at most 4 blocks, all lines of the strict form, (H18) holds")

Old:

```
No number of a weight line has more than 4 digits in any of them (V2)
```

New:

```
No number of a weight line has more than 4 digits in any of them (V2). The two certificates of the classes (iii), (iv): 8{,}256 and 8{,}256, $k\le4$, no number of more than 18 digits in a weight line (V2)
```

### 13. `aG-trees.tex`: Table tab:G:programs, row treechk2 to treechk5, second column

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 7, finding 4 ("treechk4 read no tree of a claim; it was used for controls of rule (S)"); the paragraph "Controls" of the same section of the appendix (controls of rule (S) on treechk4)

Old:

```
No report names \file{treechk4} as the checker of a tree of a claim
```

New:

```
\file{treechk4} read no tree of a claim; it was used for controls of rule (S) (V2)
```

### 14. `aG-trees.tex`: Table tab:G:programs, row treechk2 to treechk5, third column

Group: A-aG. Source of the new facts: checker-W-range-scan.md, Section 3.2 (Proposition W_2 and "Two limits of treechk2"); paper-stage3-check.md, Section 7, finding 4

Old:

```
\file{treechk2}: a direct proof of V2 (author), for a threshold of two positive numbers, which the program does not test.
```

New:

```
\file{treechk2}: a direct proof of V2 (author), for a threshold of two positive numbers, which the program does not test (it accepts a denominator of 0 or below; no run was made with one), and for a file without a weight or a pattern number of $2^{63}$ or more.
```

### 15. `aG-trees.tex`: Table tab:G:programs, row treechk2 to treechk5, fourth column

Group: A-aG. Source of the new facts: checker-W-range-scan.md, Section 1, last paragraph (the 131 streams: largest W 8,256, at most 10 blocks); paper-stage3-check.md, Section 7, finding 4

Old:

```
(T14) and the 131 streams, produced again: 8{,}256, $k\le11$ (A).
```

New:

```
(T14) and the 131 streams, produced again: 8{,}256, $k\le11$ (A); the 131 streams also by V2: 8{,}256, $k\le10$.
```

### 16. `aG-trees.tex`: Table tab:G:programs, row "a Python function of V2", third column

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 4, item 1, and Section 7, finding 5

Old:

```
integers of unlimited size, by the statement of its author; examined by nobody else: open, and no report on it is announced
```

New:

```
integers and fractions of unlimited size only, no type of fixed width: read again by its author, every line (V2, 19 November 2026; the function \texttt{check\_entry} of \file{db_check.py}). This is a reading by the author of the program, not by a second agent; no second agent has examined the function, and no such reading is announced. Two limits that the author states: no test of $W\ge1$; numbers are parsed with the Python function \texttt{int}
```

### 17. `aG-trees.tex`: Table tab:G:programs, row "a Python function of V2", fifth column

Group: A-aG. Source of the new facts: paper-stage3-check.md, Section 4, item 2, and Section 7, finding 5

Old:

```
no report says that \file{treechk6} read these two certificates: open
```

New:

```
yes: \file{treechk6}, 19 November 2026 (V2): both accepted at 4725, with the numbers $N$ and $\sum_zP^*_z$ of the file and of the function and with no invalid entry; each is accepted at exactly its bound and refused with the numerator lowered by 1
```

### 18. `aG-trees.tex`: paragraph "What this evidence does not cover", first item: the reports of Verifier 2 on its own programs

Group: A-aG. Source of the new facts: checker-W-range.md (title and Sections 1, 2, 5: treechk6 and treechk); checker-W-range-scan.md, Section 3 (the five sources treechk2.cpp to treechk6.cpp); paper-stage3-check.md, Section 7, finding 7

Old:

```
The report of Verifier 2 of 18 November 2026 on the ranges is a reading of two of its own programs by their author. Its addition of the same day covers its four other checkers.
```

New:

```
The report of Verifier 2 of 18 November 2026 on the ranges is a reading of two of its own programs, \file{treechk6} and \file{treechk}, by their author. Its addition of the same day reads the sources of the five programs \file{treechk2} to \file{treechk6} and compares them. So the two reports together cover six programs, \file{treechk} and \file{treechk2} to \file{treechk6}, and both reports are readings by the author.
```

### 19. `aG-trees.tex`: provenance paragraph of Section sec:G:checkers, after the sentences on the archive checker-W-defect-py.zip

Group: A-aG. Source of the new facts: paper-stage3-check.md, Sections 4 and 7 (finding 1) and Section 9 (list of files); sha256 of paper-stage3-check.zip and of structure-theorem-check-code.zip computed on the shared folder

Old:

```
The program and the files of version 1 are unchanged in it.
```

New:

```
The program and the files of version 1 are unchanged in it. The runs of Verifier 2 on the four streams of version 2, in (L1): \file{verification2/paper-stage3-check.md}, Section 7, finding 1; the outputs are the files \file{item4/pb_stream1.out} to \file{item4/pb_stream4.out} and \file{item4/pb_stream4.err} of \file{verification2/paper-stage3-check.zip} (\sha{dd4e50b5}), and they were read for this paper. The reading of the two certificates of the classes (iii) and (iv) by \file{treechk6} and the second reading of the Python function by its author, in (L4) and in Table~\ref{tab:G:programs}: Section 4 of the same report, with the outputs \file{item4/run_1.out} and \file{item4/run_2.out} and the four outputs of the controls, \file{item4/c1a.out} to \file{item4/c2b.out}, in the same archive; the function is in \file{verification2/structure-theorem-check-code.zip} (\sha{d1fe0a88}). The fourth tolerance in (L3): \file{verification2/checker-W-range-scan.md}, Section 5, item 4.
```

### 20. `aG-trees.tex`: Table tab:G:sources, caption

Group: A-aG. Source of the new facts: the dates of the five new rows

Old:

```
as computed on the copies in the shared folder on 18 November 2026. For the documents
```

New:

```
as computed on the copies in the shared folder on 18 November 2026; the rows of the check of the third stage of this paper by Verifier 2 and of its archive, of version 2 of its table of versions, and of the archive with its Python function are of 19 November 2026. For the documents
```

### 21. `aG-trees.tex`: Table tab:G:sources, five new rows after the last row

Group: A-aG. Source of the new facts: bytes and sha256 computed by me on the shared folder on 19 November 2026 (paper-stage3-check.md 31,721 bytes; paper-stage3-check.zip 68,665; version-coverage.md version 2 23,125; structure-theorem-check-code.zip 44,043; its member db_check.py 5,421)

Old:

```
\path{verification2/checker-W-range-scan.zip}&&1{,}024{,}425&\texttt{c30261a86e500f63ddd19e93bba4320c\allowbreak 52d6dfcc1c9b52295ff3f7a1d0ff4120}\\
```

New:

```
\path{verification2/checker-W-range-scan.zip}&&1{,}024{,}425&\texttt{c30261a86e500f63ddd19e93bba4320c\allowbreak 52d6dfcc1c9b52295ff3f7a1d0ff4120}\\
\path{verification2/paper-stage3-check.md}&1&31{,}721&\texttt{7a70aafb853c5ea69da43bf6ae8e5564\allowbreak ffc0bd1c24d1094e89d3861be87d822c}\\
\path{verification2/paper-stage3-check.zip}&&68{,}665&\texttt{dd4e50b5c64b1a498ba8273b8c8a5046\allowbreak 2d118f5fe6d51c5689df6dd4e0516bfe}\\
\path{verification2/version-coverage.md}&2&23{,}125&\texttt{6f1b5cdc8266e3e083788933d25e5797\allowbreak fb42bc83db21959ff63e68aaf82f0d3e}\\
\path{verification2/structure-theorem-check-code.zip}&&44{,}043&\texttt{d1fe0a88cf2eea11df7e2f9182f342e8\allowbreak f0fbafbf192d48b88293dc59e24b1e1a}\\
\path{db_check.py}&in that zip&5{,}421&\texttt{dc00ab0678efafa41a344b62d06e01b9\allowbreak 0d8e14b3539d82ea84eee0d7df6aecaf}\\
```

### 22. `aF1-pairs-QD.tex`: introduction of Appendix F1, after its last sentence: new paragraph "The check of this appendix by a second agent"

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 0 (row of Appendix F1), Section 2.1, Section 7 (findings 10, 11), Section 8, "How the PDF was compared with the source"; logs f1_zero.log and f1_tables.log of paper-stage3-check.zip; the comparison of aF1-pairs-QD.tex of paper/paper-src.zip (stage 3) with BASE made by me with diff (changed lines 462, 516, 551, 587, 595 and one added line in the list of files)

Old:

```
All file names and the sha256 values of the files are collected in Section~\ref{sec:F1:files}.
```

New:

```
All file names and the sha256 values of the files are collected in Section~\ref{sec:F1:files}.

\paragraph{The check of this appendix by a second agent.} Verifier 2 has checked this appendix in the third stage of its check of this paper (\file{verification2/paper-stage3-check.md}, version 1 of 19 November 2026, Sections 0 and 2.1; hashes in Section~\ref{sec:F1:files}). Its verdict for the statements from Lemma~\ref{lem:F1:action} to Remark~\ref{rem:F1:ruleL} is ``VERIFIED as proofs'', and for the three appendices of that stage ``No error and no gap in a statement or a proof of Appendices F1, F2 and G''. The verdict includes the arguments in the proof of Lemma~\ref{lem:F1:Dmaps} that are new in this paper (``the place marked GAP 2 is closed by a proof''), Theorem~\ref{thm:D} with Steps 1 to 5 of its proof, and Lemma~\ref{lem:ruleL} with the case of two free labels. Computed again for that check, by programs of Verifier 2: Computation~\ref{comp:F1:zero}, with the eight symmetries of the pattern among the 2{,}688 maps; the six maps of Computation~\ref{comp:F1:tops}; the rows of Table~\ref{tab:F1:classes} and the strings of Table~\ref{tab:F1:strings}, which are its own roots in the same order; the three node files of Computation~\ref{comp:F1:Dclass}, which are its own list of the 178 class nodes in the same order, with the counts of Table~\ref{tab:F1:Dcounts}; and Computation~\ref{comp:F1:children}. Not computed by it: item (ii) of Computation~\ref{comp:F1:Dclass} in the form stated (``only its consequence''). Taken from its own logs of 12 November 2026 and not run again for that check: the consistent pairs and triples with their counts by type and for each $g$, and the three lists of consistent cases with the counts for each $g$, the numbers of cases left out by (H), the numbers of different nodes and the numbers of classes. It read the source file of this appendix in the stage of 18 November 2026, 22:34 UTC, and it compared the PDF with the source by program (the numbered statements, the integers of four or more digits and the block strings), not word by word. Since that stage the appendix has been changed in provenance paragraphs and in the list of files only (computed for this paper by a comparison of the two source files). Two of the twelve findings of the check concern this appendix: the numbers for each $g$ in the evidence of Computation~\ref{comp:F1:PP}, and the place of two files of the list of files. Of the marks of this appendix, the argument at [GAP 2] is verified by this check; [GAP 4] is covered for this paper, because the check verifies rule (L) in the form of this appendix; [GAP 1] stays narrowed to Section 4 of the source note, as the provenance paragraph after Remark~\ref{rem:F1:D} says; [GAP 3] and [GAP 5], which note differences of wording between the sources, are unchanged.
```

### 23. `aF1-pairs-QD.tex`: provenance paragraph of Section sec:F1:conv (Lemmas lem:F1:action, lem:F1:normal)

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.1 ("Verified as proofs: Lemmas F1.1 and F1.2 (a) to (d)")

Old:

```
Definition~\ref{def:group} writes the same group with $\varphi=\psi^{-1}$.
```

New:

```
Definition~\ref{def:group} writes the same group with $\varphi=\psi^{-1}$. The two lemmas in the form of this appendix were verified as proofs by Verifier 2 in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 2.1).
```

### 24. `aF1-pairs-QD.tex`: provenance paragraph after Lemma lem:F1:zero, last sentence

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.1 ("Lemma 0, given Computation F1.5"; "Computation F1.5: ... exactly 8 have the pattern pi_0; they are the eight printed")

Old:

```
Verified by Verifier 2 (\file{verification2/universal-nodes-check.md}, item (9) and Section~5).
```

New:

```
Verified by Verifier 2 (\file{verification2/universal-nodes-check.md}, item (9) and Section~5). The proof that is written out here was verified by Verifier 2 in its check of the third stage of this paper, given Computation~\ref{comp:F1:zero}, which it computed again (\file{verification2/paper-stage3-check.md}, Section 2.1).
```

### 25. `aF1-pairs-QD.tex`: evidence paragraph (c) of Computation comp:F1:PP: the numbers for each g (finding 10)

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 7, finding 10; the member logs/pairs_own.log of verification2/universal-nodes-check-code.zip (365 bytes, 3 lines, sha256 4c2969fb867a4dbb7091e9ead466db58b2d672a97bd16cddb7473bdf5c66598c), opened by me: its third line is the line quoted; sha256 of the zip 681cc0996b484ff58e33766b6cc9031ce23ac07077c8e56da3545d471fa69f59

Old:

```
They are in no source document and in no report. They were counted again for this appendix and by the reader, each in an enumeration of its own. The same holds for the sentence that the 1{,}528 nodes are pairwise different.
```

New:

```
They are printed in no source document and in the text of no report. A published log of a second agent has them: the log \file{logs/pairs_own.log} of the enumeration of Verifier 2, a member of \file{verification2/universal-nodes-check-code.zip}, has the line ``per g: 1:16 2:16 3:16 4:40 5:16 6:16 7:16 8:48 9:16 10:16 11:16 12:48 13:16 14:16 15:16 16:456 17:16 18:16 19:16 20:456 21:16 22:16 23:16 24:48 25:16 26:16 27:16 28:48 29:16 30:16 31:16'', which is 16 for 24 values of $g$, 40 for $g=4$, 48 for $g\in\{8,12,24,28\}$ and 456 for $g\in\{16,20\}$ (pointed out by Verifier 2 in its check of the third stage of this paper, \file{verification2/paper-stage3-check.md}, Section 7, finding 10; the line was read in the archive for this paper). They were counted again for this appendix and by the reader, each in an enumeration of its own. The sentence that the 1{,}528 nodes are pairwise different is in no source document and in no report; it was counted for this appendix and by the reader in the same way.
```

### 26. `aF1-pairs-QD.tex`: provenance paragraph after Lemma lem:F1:Dref, last sentence

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.1 ("kind D (F1.17) with its invariance and its reference form")

Old:

```
Lemma~\ref{lem:F1:Dref}: Step 1 of \file{structure/universal-nodes-D.md}, Section~3.
```

New:

```
Lemma~\ref{lem:F1:Dref}: Step 1 of \file{structure/universal-nodes-D.md}, Section~3. The proof in the form of this appendix was verified by Verifier 2 in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 2.1: kind D ``with its invariance and its reference form'').
```

### 27. `aF1-pairs-QD.tex`: evidence paragraph (c) of Computation comp:F1:Dclass: item (ii)

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 0 (row of Appendix F1) and Section 8

Old:

```
Verifier 2 did not compute (ii). It verified the consequence
```

New:

```
Verifier 2 did not compute (ii), neither in its report on the source nor in its check of the third stage of this paper, which says so. It verified the consequence
```

### 28. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:D: Lemma lem:F1:Dmaps and the mark [GAP 2]

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.1 (the item on Lemma F1.24, which is lem:F1:Dmaps)

Old:

```
Lemma~\ref{lem:F1:Dmaps}: Step 6 of that section.
```

New:

```
Lemma~\ref{lem:F1:Dmaps}: Step 6 of that section. The argument at the mark [GAP 2] in its proof (the pattern symmetries in the mode QD and the allowed sets of the mixture labels) is in no verified source; it is given here with a proof, and Verifier 2 verified that proof in its check of the third stage of this paper: ``the place marked GAP 2 is closed by a proof: the symmetries of the pattern by the invariance lemma and Lemma 0, and the conditions (1), (2), (H) for the image of a case'' (\file{verification2/paper-stage3-check.md}, Section 2.1).
```

### 29. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:D: the content of Section 4.12 of the addenda in this paper (first part)

Group: B-aF. Source of the new facts: wording only

Old:

```
For the content of Section 4.12 in this paper the table names statement (T178)
```

New:

```
The content of Section 4.12 in this paper is statement (T178)
```

### 30. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:D: the content of Section 4.12 of the addenda in this paper (second part)

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.1 ("Theorem D (F1.26), Steps 1 to 5, with the exchange by sigma* in Step 4; rule (L) (F1.29), with the case of two free labels")

Old:

```
which belongs to the third stage; no report of the third stage was in the folder when this was written.
```

New:

```
which Verifier 2 verified as proofs in the third stage (\file{verification2/paper-stage3-check.md}, Section 2.1: Theorem~\ref{thm:D} with Steps 1 to 5 of its proof, and rule (L) with the case of two free labels).
```

### 31. `aF1-pairs-QD.tex`: evidence paragraph (c) of Computation comp:F1:children: the split of the number 65

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.1 (items "Table D" and "Computation F1.30"); log f1_tables.log of paper-stage3-check.zip

Old:

```
the split $33+21+11$ was counted on the node files for this appendix and by the reader.
```

New:

```
the split $33+21+11$ was counted on the node files for this appendix and by the reader. Verifier 2 has since computed the split in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 2.1: 65 nodes with one half placed direction, $33+21+11$, and 113 with two). In the same check it computed the children again: 82, 69 and 862 children with the distributions stated, none with a half placed direction or a block with both labels of a direction, and equal as sets to the children of the designs agent's files.
```

### 32. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:ruleL: the cover of rule (L), mark [GAP 4]

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.1 (rule (L); Computation F1.30 with the formulas k-1 and (k-2)(k-1)+k)

Old:

```
For rule (L) the table names as cover the check of this appendix in the third stage of the check of this paper; no report of that stage was in the folder when this was written.
```

New:

```
For rule (L) the table names as cover the check of this appendix in the third stage of the check of this paper. That check exists since 19 November 2026: Verifier 2 verified Lemma~\ref{lem:ruleL} as a proof in the form of this appendix, with the case of two free labels, and it computed the children of Computation~\ref{comp:F1:children} again, with the two formulas for their number (\file{verification2/paper-stage3-check.md}, Section 2.1). So the mark [GAP 4] is covered for this paper. That the first version of the designs agent's note cannot be compared with the present one stays as it is.
```

### 33. `aF1-pairs-QD.tex`: Section sec:F1:files, list of files: new items for the check of the third stage and for version 2 of the table of versions

Group: B-aF. Source of the new facts: bytes and sha256 computed by me on the shared folder on 19 November 2026

Old:

```
\item \file{verification2/version-coverage.md} (version 1; 17{,}777 bytes):\\ \sha{6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c}
```

New:

```
\item \file{verification2/version-coverage.md} (version 1; 17{,}777 bytes):\\ \sha{6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c}
\item \file{verification2/version-coverage.md} (version 2 of 19 November 2026; 23{,}125 bytes):\\ \sha{6f1b5cdc8266e3e083788933d25e5797fb42bc83db21959ff63e68aaf82f0d3e}
\item \file{verification2/paper-stage3-check.md} (version 1 of 19 November 2026; 31{,}721 bytes):\\ \sha{7a70aafb853c5ea69da43bf6ae8e5564ffc0bd1c24d1094e89d3861be87d822c}
\item \file{verification2/paper-stage3-check.zip} (68{,}665 bytes):\\ \sha{dd4e50b5c64b1a498ba8273b8c8a50462d118f5fe6d51c5689df6dd4e0516bfe}
```

### 34. `aF1-pairs-QD.tex`: Section sec:F1:files, list of files: the log of Verifier 2 as a member of its archive (finding 10)

Group: B-aF. Source of the new facts: the member logs/pairs_own.log of verification2/universal-nodes-check-code.zip, hashed by me

Old:

```
\item \file{verification2/universal-nodes-check-code.zip} (148{,}462 bytes):\\ \sha{681cc0996b484ff58e33766b6cc9031ce23ac07077c8e56da3545d471fa69f59}
```

New:

```
\item \file{verification2/universal-nodes-check-code.zip} (148{,}462 bytes):\\ \sha{681cc0996b484ff58e33766b6cc9031ce23ac07077c8e56da3545d471fa69f59}
\begin{itemize}[nosep,leftmargin=1.2em]
\item \file{logs/pairs_own.log} (3 lines; 365 bytes):\\ \sha{4c2969fb867a4dbb7091e9ead466db58b2d672a97bd16cddb7473bdf5c66598c}
\end{itemize}
```

### 35. `aF1-pairs-QD.tex`: Section sec:F1:files, list of files: the place of the two programs of the reader (finding 11)

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.1 (last but one paragraph) and Section 7, finding 11; paper/reviews.zip (312,843 bytes, sha256 af32fa916a12d2feecd971b157408f106770764f52c8e4d45618e0468ec1de29), opened by me: members reviews/aF1/enum_f1.cpp (31,877 bytes, 8857f953...) and reviews/aF1/check1_nodes.py (14,072 bytes, 34066167...)

Old:

```
\item Programs of the reader, in the directory \file{reviews/aF1} of the paper and not in the shared folder: \file{enum_f1.cpp}
```

New:

```
\item Programs of the reader, in the directory \file{reviews/aF1} of the source of the paper. In the shared folder they have no place of their own. They are members of the archive \file{paper/reviews.zip} (312{,}843 bytes):\\ \sha{af32fa916a12d2feecd971b157408f106770764f52c8e4d45618e0468ec1de29}\\ They stand there in the directory \file{reviews/aF1}, with the sizes and the hashes that follow (hashed in the archive for this paper and by Verifier 2): \file{enum_f1.cpp}
```

### 36. `aF2-pairs-EF.tex`: introduction of Appendix F2, after its last sentence: new paragraph "The check of this part by a second agent"

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 0 (row of Appendix F2), Section 2.2, Section 2.3, Section 8, "How the PDF was compared with the source"; logs f2_own.log, f2_nodes.log, files_check2.log of paper-stage3-check.zip; the comparison of aF2-pairs-EF.tex of paper/paper-src.zip (stage 3) with BASE made by me with diff (changed lines 417, 581 and one added row of the table of files)

Old:

```
the trees that are built on the class nodes of this part are in another appendix and are not used here.
```

New:

```
the trees that are built on the class nodes of this part are in another appendix and are not used here.

\paragraph{The check of this part by a second agent.} Verifier 2 has checked this part in the third stage of its check of this paper (\file{verification2/paper-stage3-check.md}, version 1 of 19 November 2026, Sections 0 and 2.2; hash in Table~\ref{tab:F2:files}). Its verdict for the statements from Lemma~\ref{lem:F2:hyp} to Corollary~\ref{cor:F2:roots} is ``VERIFIED as proofs'', and for the three appendices of that stage ``No error and no gap in a statement or a proof of Appendices F1, F2 and G''. The verdict includes the statements that are new in this paper: Lemma~\ref{lem:F2:Epat}, and Definition~\ref{def:F2:pattern} with Lemma~\ref{lem:F2:img} (``new statements, right given the lemmas that they cite''). It includes Theorem~\ref{thm:E} with Steps 1 to 6 and Theorem~\ref{thm:F} with Steps 1 to 7 of their proofs, and the three corollaries. Computed again for that check, by programs of Verifier 2: the block tables and the values of Computations~\ref{comp:F2:Q4} and~\ref{comp:F2:F}; the numbers of unbroken twins of $F_1$ and $F_2$; the table of the 43 placements of Remark~\ref{rem:F2:E43}; the node files, with the tables of Computations~\ref{comp:F2:Eclasses} and~\ref{comp:F2:Fclasses} and with Tables~\ref{tab:F2:ED} and~\ref{tab:F2:FD}; and the roots of Corollary~\ref{cor:F2:roots}, which are its own roots in its list of the 1{,}306 roots. The check relied on Lemma~\ref{lem:I}(b), which Verifier 2 verified in its check of the second stage. Taken from its own logs of 12 November 2026 and not run again for that check: the four lists of cases of Theorem~\ref{thm:E} and the twelve lists of Theorem~\ref{thm:F} with the counts for each $g$, the classes with their sizes, the exchange maps, and the stabiliser of order 48. Not recomputed: the 32 orbits of Remark~\ref{rem:F2:E43}. It read the source file of this part in the stage of 18 November 2026, 22:34 UTC, and it compared the PDF with the source by program (the numbered statements, the integers of four or more digits and the block strings), not word by word. Since that stage this part has been changed in provenance paragraphs and in Table~\ref{tab:F2:files} only (computed for this paper by a comparison of the two source files). None of the twelve findings of the check concerns this part. The marks of this part are unchanged by the check: [GAP 1] and [GAP 2] were closed before, and [GAP 3] stays open.
```

### 37. `aF2-pairs-EF.tex`: provenance paragraph after Computation comp:F2:Q4: the value 4774

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.2 ("13440 H_4(Q_4^*) = 4774"); log f2_own.log

Old:

```
(a second program of the structure agent, \file{pkinds.cpp}). Hashes: Table~\ref{tab:F2:files}.
```

New:

```
(a second program of the structure agent, \file{pkinds.cpp}). Verifier 2 computed the value again in its check of the third stage of this paper ($\unit H_4(\Qs)=4774$; \file{verification2/paper-stage3-check.md}, Section 2.2). Hashes: Table~\ref{tab:F2:files}.
```

### 38. `aF2-pairs-EF.tex`: provenance paragraph of Section ssec:F2:kindE (Definition def:kindE to Lemma lem:F2:E0c), before its last sentence

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.2 ("Lemma E0 (a), (b); Lemma F2.6 (a), (b), (c), new in the paper; the second form (F2.7) and the remark on both forms")

Old:

```
(in its table of the texts checked: ``differences to version 1 read: wording of Sections 4 and 7 only''). Hashes: Table~\ref{tab:F2:files}.
```

New:

```
(in its table of the texts checked: ``differences to version 1 read: wording of Sections 4 and 7 only''). Lemma~\ref{lem:F2:E0}, Lemma~\ref{lem:F2:Epat}, Lemma~\ref{lem:F2:second} and Remark~\ref{rem:F2:exch} in the form of this part were verified as proofs by Verifier 2 in its check of the third stage of this paper; Lemma~\ref{lem:F2:Epat} is named there as ``new in the paper'' (\file{verification2/paper-stage3-check.md}, Section 2.2). Hashes: Table~\ref{tab:F2:files}.
```

### 39. `aF2-pairs-EF.tex`: provenance paragraph after Remark rem:F2:E43, last sentence

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 0 (row of Appendix F2), Section 2.2 ("The table of the 43 placements (13, 2, 2, 8, 10, 8, with the six values) as printed") and Section 8

Old:

```
(I checked only that the 13 placements with a sub-label alone form 11 orbits)''.
```

New:

```
(I checked only that the 13 placements with a sub-label alone form 11 orbits)''. In its check of the third stage of this paper Verifier 2 computed the table of the 43 placements again, with the six values; it did not recompute the 32 orbits there (\file{verification2/paper-stage3-check.md}, Sections 2.2 and 8).
```

### 40. `aF2-pairs-EF.tex`: provenance paragraph of Section ssec:F2:patterns (Definition def:F2:pattern, Lemma lem:F2:img)

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.2 (the item on Definition F2.15 and Lemma F2.16, which are def:F2:pattern and lem:F2:img)

Old:

```
Part C7, proposes this use of the words. Hashes: Table~\ref{tab:F2:files}.
```

New:

```
Part C7, proposes this use of the words. Verified by Verifier 2 in its check of the third stage of this paper: ``new statements, right given the lemmas that they cite'' (\file{verification2/paper-stage3-check.md}, Section 2.2). Hashes: Table~\ref{tab:F2:files}.
```

### 41. `aF2-pairs-EF.tex`: provenance paragraph of Section ssec:F2:thmE (Theorem thm:E)

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.2 ("Theorem E (F2.17), Steps 1 to 6")

Old:

```
Hashes of all files, and of the class node files inside the archives: Table~\ref{tab:F2:files}.
```

New:

```
The theorem and its proof in the form of this part, Steps 1 to 6, were verified by Verifier 2 in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 2.2). Hashes of all files, and of the class node files inside the archives: Table~\ref{tab:F2:files}.
```

### 42. `aF2-pairs-EF.tex`: provenance paragraph of Section ssec:F2:thmF (Theorem thm:F)

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.2 ("Theorem F (F2.23), Steps 1 to 7, with the definition of the exchange map by three properties, the Claim and the paragraph on the 96 nodes")

Old:

```
this sentence is not taken over (see the provenance of Theorem~\ref{thm:E}). Hashes: Table~\ref{tab:F2:files}.
```

New:

```
this sentence is not taken over (see the provenance of Theorem~\ref{thm:E}). The theorem and its proof in the form of this part, Steps 1 to 7, ``with the definition of the exchange map by three properties, the Claim and the paragraph on the 96 nodes'', were verified by Verifier 2 in its check of the third stage of this paper (\file{verification2/paper-stage3-check.md}, Section 2.2). Hashes: Table~\ref{tab:F2:files}.
```

### 43. `aF2-pairs-EF.tex`: provenance paragraph of Section ssec:F2:roots (Corollary cor:F2:roots), last sentence

Group: B-aF. Source of the new facts: paper-stage3-check.md, Section 2.2 ("the three corollaries (F2.18, F2.24, F2.30)"; "Corollary F2.30: the 104 and 168 roots built from the tables are my roots of the two families in my list of the 1,306 roots")

Old:

```
The facts on the partner of the free label were read again from the node files while this part was written.
```

New:

```
The facts on the partner of the free label were read again from the node files while this part was written. The corollary in this form, with its proof, was verified by Verifier 2 in its check of the third stage of this paper; the 104 and 168 roots that it built from the tables are its own roots of the two families in its list of the 1{,}306 roots, and none of them has a half placed direction or a block with both labels of a direction (\file{verification2/paper-stage3-check.md}, Section 2.2).
```

### 44. `aF2-pairs-EF.tex`: Section ssec:F2:files, first sentence: the date of the new row

Group: B-aF. Source of the new facts: date of the new row

Old:

```
when this part was written (18 November 2026)
```

New:

```
when this part was written (18 November 2026; the row of the check of the third stage by Verifier 2 is of 19 November 2026)
```

### 45. `aF2-pairs-EF.tex`: Table tab:F2:files: new row for the check of the third stage

Group: B-aF. Source of the new facts: bytes and sha256 computed by me on the shared folder on 19 November 2026

Old:

```
\file{verification2/version-coverage.md} (version 1)&17,777&\sha{6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c}\\
```

New:

```
\file{verification2/version-coverage.md} (version 1)&17,777&\sha{6d96e0841eec3fc467429983084ef50e25c04c1b764ef04308b0e02d1c6cd96c}\\
\file{verification2/paper-stage3-check.md} (version 1)&31,721&\sha{7a70aafb853c5ea69da43bf6ae8e5564ffc0bd1c24d1094e89d3861be87d822c}\\
```

### 46. `s9-status.tex`: Section 9.1, item "Proofs on paper", after its last sentence

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 0 (the table of verdicts and the sentence below it), Section 1.2, Section 7 (finding 1), Section 8; sha256 of the report computed on the shared folder

Old:

```
It did not check Sections~\ref{sec:claims} to~\ref{sec:outlook} and Appendices~\ref{app:B}, \ref{app:C}, \ref{app:F1}, \ref{app:F2}, \ref{app:G} and~\ref{app:J}, and it relied on the thirteen claims.
```

New:

```
It did not check Sections~\ref{sec:claims} to~\ref{sec:outlook} and Appendices~\ref{app:B}, \ref{app:C}, \ref{app:F1}, \ref{app:F2}, \ref{app:G} and~\ref{app:J}, and it relied on the thirteen claims. Verifier 2 has checked the third stage as well (\file{verification2/paper-stage3-check.md}, version 1 of 19 November 2026, sha256 \sha{7a70aafb\ldots 822c}): Appendices~\ref{app:F1}, \ref{app:F2} and~\ref{app:G} are ``VERIFIED as proofs'', every statement. For Appendices~\ref{app:F1} and~\ref{app:F2} it computed the tables, the node files, the children and the roots again with programs of its own, and for Appendix~\ref{app:G} every number. The definitions of a certificate tree and of its acceptance and Proposition~\ref{prop:tree} had not been read by a second agent before; its verdict on them is ``first reading; VERIFIED as proofs. No error and no gap''. Its verdict on the stage: ``No error and no gap in a statement or a proof of Appendices F1, F2 and G.'' The limits of this check, as it states them: it relied on $\max H_4=\frac{57}{160}$ (Claim~\ref{C:H4}), which it has checked in no report, and on statements that it had verified in the second stage; it took the counts of the case lists and of the classes of the pair theorems from its own logs of 12 November 2026 and did not run them again; of one computation it computed only the consequence that the proof needs (Computation~\ref{comp:F1:Dclass}, item (ii)); it does not verify the assumption on the runs of the checker programs (Assumption~\ref{ass:G:checker}), nor the statements of Appendix~\ref{app:G} about programs of other agents that it has not read; and it did not compare the PDF with the source word by word. It has twelve findings, on sentences about programs, on cells of tables that later reports had overtaken, and on provenance. One of them is an error: a sentence of Appendix~\ref{app:G} about a checker of the reductions agent, which the author of that checker had found itself after the stage was closed. The findings are worked into this version. Sections~\ref{sec:claims} to~\ref{sec:outlook} and Appendices~\ref{app:B}, \ref{app:C} and~\ref{app:J} have not been checked by Verifier 2.
```

### 47. `s9-status.tex`: Section 9.2, item it:W, part (4): the Python checker of the reductions agent

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 7, finding 1; output item4/pb_stream1.out of paper-stage3-check.zip

Old:

```
an entry for the node without placed labels is accepted with the bound 1680.
```

New:

```
an entry for the node without placed labels is accepted with the bound 1680. Verifier 2 ran this checker on the four test streams that its author published and found the outcomes that the author states, among them the acceptance with the bound $\frac{7600}3$; it ran the program and did not read it (Appendix~\ref{app:G}, item (L1)).
```

### 48. `s9-status.tex`: Section 9.2, item it:W, paragraph "What is known about the reach of the defect": the two certificates of the classes (iii) and (iv)

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 4, items 1 and 2

Old:

```
Verifier 2 had checked with a Python function that computes in integers of unlimited size (its statement).
```

New:

```
Verifier 2 had checked with a Python function that computes in integers and fractions of unlimited size (its statement; it read the function again on 19 November 2026, which is a reading by the author), and on 19 November 2026 it read them with its last checker as well: both are accepted at 4725, with the same numbers and no invalid entry.
```

### 49. `s9-status.tex`: paragraph "Reports that read an earlier version", part "What stays open after the table": Theorem thm:D and Lemma lem:ruleL

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.1

Old:

```
which belongs to the third stage of that check; no report of the third stage was in the folder when this was written.
```

New:

```
which Verifier 2 verified as proofs in the third stage of that check (\file{verification2/paper-stage3-check.md}, Section 2.1).
```

### 50. `s9-status.tex`: Section 9.6, paragraph "The third column": the four checks (first part)

Group: C-s9s7. Source of the new facts: wording only

Old:

```
\ref{app:A}) and stage 2 (Sections~\ref{sec:level5}
```

New:

```
\ref{app:A}), stage 2 (Sections~\ref{sec:level5}
```

### 51. `s9-status.tex`: Section 9.6, paragraph "The third column": the four checks (second part)

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, head line ("19 November 2026, 00:23 UTC. Version 1")

Old:

```
\ref{app:I}), whose reports exist; stage 3 (Appendices~\ref{app:F1}, \ref{app:F2}, \ref{app:G}) and stage 4
```

New:

```
\ref{app:I}) and stage 3 (Appendices~\ref{app:F1}, \ref{app:F2}, \ref{app:G}), whose reports exist (the report of stage 3 since 19 November 2026, 00:23 UTC); and stage 4
```

### 52. `s9-status.tex`: Section 9.6, paragraph "The third column": the four checks (third part)

Group: C-s9s7. Source of the new facts: wording only

Old:

```
to~\ref{sec:outlook}), whose reports did not exist.
```

New:

```
to~\ref{sec:outlook}), whose report did not exist.
```

### 53. `s9-status.tex`: Section 9.6, paragraph "The third column": the list of the reports that the column names

Group: C-s9s7. Source of the new facts: sha256 of paper-stage3-check.md computed on the shared folder

Old:

```
its check of stage 2, \file{verification2/paper-stage2-check.md} (\sha{5f08fda3\ldots 4a55});
```

New:

```
its check of stage 2, \file{verification2/paper-stage2-check.md} (\sha{5f08fda3\ldots 4a55}); its check of stage 3, \file{verification2/paper-stage3-check.md} (\sha{7a70aafb\ldots 822c});
```

### 54. `s9-status.tex`: Section 9.6, paragraph "Which text the reports read", after its last sentence

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, "Read" (the source files of stage 3), Section 0 (column "relied on, not checked here") and Section 8; the comparison of the three source files of paper/paper-src.zip (stage 3) with BASE made by me with diff

Old:

```
The two readings by authors of programs read earlier states of Appendices~\ref{app:C} and~\ref{app:G}.
```

New:

```
The two readings by authors of programs read earlier states of Appendices~\ref{app:C} and~\ref{app:G}. Verifier 2's check of stage 3 read the source files of stage 3, of 18 November 2026, 22:34 UTC. By a comparison of these files with the present ones, made for this paper, Appendices~\ref{app:F1}, \ref{app:F2} and~\ref{app:G} have been changed since then only in provenance paragraphs, in the lists of files, by one paragraph in each of them that reports this check, and in Section~\ref{sec:G:checkers} from the paragraph ``What a checker does'' on; no statement and no proof of the three appendices was changed. Where a row of these three appendices says ``Verified'', the limits of that check apply. It relied on Computation~\ref{comp:H4}, which Verifier 2 has checked in no report, and on Theorem~\ref{thm:R} and Lemma~\ref{lem:I}(b), which it verified in stage 2. It took the counts of the case lists and of the classes of Appendices~\ref{app:F1} and~\ref{app:F2} from its own logs of 12 November 2026 and did not run them again. It did not compute item (ii) of Computation~\ref{comp:F1:Dclass} in the form stated, the 32 orbits of Remark~\ref{rem:F2:E43} or the count ``32 of 350'' of Remark~\ref{rem:G:N1}. It does not verify Assumption~\ref{ass:G:checker}. And it did not compare the PDF with the source word by word.
```

### 55. `s9-status.tex`: table of Section 9.6, row F1a (Lemmas lem:F1:action, lem:F1:normal, lem:F2:hyp), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.1 ("Lemmas F1.1 and F1.2 (a) to (d)") and Section 2.2 ("Lemma F2.1 (a) to (d) (the 64 maps)")

Old:

```
collected in three lemmas with proofs.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
collected in three lemmas with proofs.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Sections 2.1 and 2.2: verified as proofs). Ordered, not there:
```

### 56. `s9-status.tex`: table of Section 9.6, row F1b (Lemma lem:F1:zero, proof), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.1 ("Lemma 0, given Computation F1.5"; Computation F1.5 computed)

Old:

```
(on the $\Qbar$ test for the systems of one pattern) is proven.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
(on the $\Qbar$ test for the systems of one pattern) is proven.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.1: verified as a proof, given Computation~\ref{comp:F1:zero}, which it computed again). Ordered, not there:
```

### 57. `s9-status.tex`: table of Section 9.6, row F1c (Lemma lem:F1:Dref, proof), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.1 ("kind D (F1.17) with its invariance and its reference form")

Old:

```
gives the count from a program. No mark in the text; in the notes of the writer only.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
gives the count from a program. No mark in the text; in the notes of the writer only.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.1: the reference form of kind D, verified as a proof). Ordered, not there:
```

### 58. `s9-status.tex`: table of Section 9.6, row F1d (Lemma lem:F1:Dmaps; Theorem thm:D, Step 4), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.1 (the item on Lemma F1.24 and Theorem D)

Old:

```
A reader of the appendix checked the added arguments by hand and by programs.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
A reader of the appendix checked the added arguments by hand and by programs.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.1: the lemma with the arguments that are new in the paper, ``the place marked GAP 2 is closed by a proof''; Theorem~\ref{thm:D}, Steps 1 to 5, with the exchange in Step 4). Ordered, not there:
```

### 59. `s9-status.tex`: table of Section 9.6, row F1e (Definition def:F1:children; Lemma lem:ruleL), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.1 ("rule (L) (F1.29), with the case of two free labels"; Computation F1.30 with the two formulas "without a deviation")

Old:

```
two sentences are added to the proof of the rule for a node with two free labels.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
two sentences are added to the proof of the rule for a node with two free labels.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.1: rule (L) verified as a proof, with the case of two free labels; the children and the two formulas for their number computed again, without a deviation). Ordered, not there:
```

### 60. `s9-status.tex`: table of Section 9.6, row F1f (Remark rem:F1:PPUV), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 0 (verdict for F1.1 to F1.31) and Section 2.1 ("...; the remarks.")

Old:

```
No proof uses the remark.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
No proof uses the remark.&\emph{Verified,} as a part of the appendix: \file{verification2/paper-stage3-check.md} (Section 2.1 names the remarks of the appendix among what it verified; it names no computation of its own for the map of item (3)). Ordered, not there:
```

### 61. `s9-status.tex`: table of Section 9.6, row F1g (Remark rem:F1:ruleL), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 0 (verdict for F1.1 to F1.31) and Section 2.1 ("...; the remarks.")

Old:

```
Not used. No mark in the text; in the notes of the writer only.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
Not used. No mark in the text; in the notes of the writer only.&\emph{Verified,} as a part of the appendix: \file{verification2/paper-stage3-check.md} (Section 2.1 names the remarks of the appendix among what it verified). Ordered, not there:
```

### 62. `s9-status.tex`: table of Section 9.6, row F1h (Computation comp:F1:PP, item (ii); Computation comp:F1:children), second column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.1 (Table D: "65 nodes have one half placed direction (33 + 21 + 11)") and Section 7, finding 10; the line "per g:" of logs/pairs_own.log in verification2/universal-nodes-check-code.zip, opened by me

Old:

```
They were counted by the writer and by a reader of the appendix. The paragraph is not in the sources
```

New:

```
They were counted by the writer and by a reader of the appendix. This was the state until 19 November 2026. Since then: the numbers for each $g$ are found in a published log of Verifier 2's own enumeration of 12 November 2026 (the line ``per g:'' of \file{logs/pairs_own.log} in \file{verification2/universal-nodes-check-code.zip}), which the text of its report does not print; and Verifier 2 computed the split in its check of stage 3. The paragraph is not in the sources
```

### 63. `s9-status.tex`: table of Section 9.6, row F1h, third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.1 (Computation F1.30; "From my logs of 12 November, not run again: the 1,528 pairs and 128 triples with their counts by type and by g") and Section 7, finding 10

Old:

```
its numbers are from a report of Verifier 2.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
its numbers are from a report of Verifier 2.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.1: Computation~\ref{comp:F1:children} computed again, with the split $33+21+11$; the numbers for each $g$ are from its logs of 12 November 2026 and were not run again; it says nothing on the sentence that the 1{,}528 nodes are pairwise different). Ordered, not there:
```

### 64. `s9-status.tex`: table of Section 9.6, row F1i (Computation comp:F1:Dclass, item (ii) and the last sentence of item (iii)), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 0 (row of Appendix F1), Section 2.1 (Table D) and Section 8

Old:

```
it was computed by the structure agent and counted by Verifier 2.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
it was computed by the structure agent and counted by Verifier 2.&\emph{Verified,} with one exception: \file{verification2/paper-stage3-check.md} (Sections 0, 2.1 and 8). Item (ii) in the form stated was not computed by Verifier 2 (``not computed (only its consequence), as the paper says''). The last sentence of item (iii) was computed again (no block of the 178 nodes has both labels of a direction). Ordered, not there:
```

### 65. `s9-status.tex`: table of Section 9.6, row F1j (Lemmas lem:F1:Qinv(c), lem:F1:Dinv(c); Definitions def:F1:PPconf, def:F1:UVconf, def:F1:Dcase), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 0 (verdict for F1.1 to F1.31) and Section 2.1 ("the definition of the Q-bar test and its invariance"; "kind D (F1.17) with its invariance")

Old:

```
are used for the node of every consistent case.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
are used for the node of every consistent case.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Sections 0 and 2.1: its verdict ``VERIFIED as proofs'' is for all statements of the appendix, and it names the two invariance lemmas). Ordered, not there:
```

### 66. `s9-status.tex`: table of Section 9.6, row F2a (Lemma lem:F2:E0(b); Definition def:F2:Epattern; Lemmas lem:F2:Epat, lem:F2:second), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.2 ("Lemma E0 (a), (b); Lemma F2.6 (a), (b), (c), new in the paper; the second form (F2.7)")

Old:

```
and the proof is written here.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
and the proof is written here.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.2: Lemma~\ref{lem:F2:E0}, Lemma~\ref{lem:F2:Epat}, ``new in the paper'', and the second form, verified as proofs). Ordered, not there:
```

### 67. `s9-status.tex`: table of Section 9.6, row F2b (Theorems thm:E and thm:F), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.2 ("Theorem E (F2.17), Steps 1 to 6; Theorem F (F2.23), Steps 1 to 7")

Old:

```
is taken from the program that computed the classes.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
is taken from the program that computed the classes.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.2: Theorem~\ref{thm:E}, Steps 1 to 6, and Theorem~\ref{thm:F}, Steps 1 to 7, verified as proofs). Ordered, not there:
```

### 68. `s9-status.tex`: table of Section 9.6, row F2c (Theorem thm:F, Step 7; Corollary cor:F2:Fcor), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.2 ("with the definition of the exchange map by three properties, the Claim and the paragraph on the 96 nodes; the three corollaries")

Old:

```
the source states it for the nodes of the lists of the theorem.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
the source states it for the nodes of the lists of the theorem.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.2: Step 7 ``with the definition of the exchange map by three properties, the Claim and the paragraph on the 96 nodes'', and the corollary, verified as proofs). Ordered, not there:
```

### 69. `s9-status.tex`: table of Section 9.6, row F2d (Definition def:F2:pattern; Lemma lem:F2:img), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.2 (the item on Definition F2.15 and Lemma F2.16)

Old:

```
the sources say this case by case.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
the sources say this case by case.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.2: ``new statements, right given the lemmas that they cite''). Ordered, not there:
```

### 70. `s9-status.tex`: table of Section 9.6, row F2e (Remark rem:F2:exch), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.2 ("the second form (F2.7) and the remark on both forms"; "Of the 645,120 elements of G_4, 4 map Q_4^* to itself, none of them with s = 1"); log f2_own.log

Old:

```
that paragraph is not used in a proof.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
that paragraph is not used in a proof.&\emph{Verified,} for the first paragraph: \file{verification2/paper-stage3-check.md} (Section 2.2: ``the remark on both forms''; of what that paragraph uses it computed again that 4 of the 645{,}120 elements of $G_4$ map $Q_4^*$ to itself, none of them with $s=1$). The fact of the second paragraph is not named in that report. Ordered, not there:
```

### 71. `s9-status.tex`: table of Section 9.6, row F2f (Computation comp:F2:Q4, item (i)), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.2 ("13440 H_4(Q_4^*) = 4774"); log f2_own.log

Old:

```
Recomputed for the appendix. Not used in a proof.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
Recomputed for the appendix. Not used in a proof.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.2: the value 4774 computed again). Ordered, not there:
```

### 72. `s9-status.tex`: table of Section 9.6, row F2g (Remarks rem:F2:Estruct, rem:F2:Fstruct, item 2), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 0 (verdict for F2.1 to F2.30) and Section 2.2 ("Tables ED and FD: each node is the T node with the free label unplaced")

Old:

```
Neither remark is used in a proof.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
Neither remark is used in a proof.&\emph{Verified,} as a part of the appendix: \file{verification2/paper-stage3-check.md} (Sections 0 and 2.2: its verdict is for all statements of the appendix; the two remarks are not named; computed again for Tables~\ref{tab:F2:ED} and~\ref{tab:F2:FD}: each node is the node of the list with a top, with the free label unplaced). Ordered, not there:
```

### 73. `s9-status.tex`: table of Section 9.6, row F2h (Corollary cor:F2:roots), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 2.2 ("the three corollaries"; "Corollary F2.30: the 104 and 168 roots built from the tables are my roots ...")

Old:

```
Here they are one corollary with a proof.&\emph{Ordered, not there:} Verifier 2's check of stage 3;
```

New:

```
Here they are one corollary with a proof.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 2.2: verified as a proof; the 104 and 168 roots built from the tables are its own roots of the two families in its list of the 1{,}306 roots). Ordered, not there:
```

### 74. `s9-status.tex`: table of Section 9.6, row G1 (Definitions def:G:tree, def:G:accepted; Proposition prop:tree), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 1.2

Old:

```
Ordered, not there: Verifier 2's check of stage 3, with a first reading of these statements.\\
```

New:

```
\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 1.2, a first reading: both definitions ``complete for the proof that uses them'', the proposition ``Verified as a proof'').\\
```

### 75. `s9-status.tex`: table of Section 9.6, row G2 (Assumption ass:G:checker with the items (L1) to (L6)), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 0 (second and third row), Section 1.3 and Section 8

Old:

```
\file{structure/tree-checkers-reading.md}. Ordered, not there: Verifier 2's check of stage 3.\\
```

New:

```
\file{structure/tree-checkers-reading.md}. Not verified by Verifier 2's check of stage 3 (\file{verification2/paper-stage3-check.md}, Sections 0, 1.3 and 8): the assumption is ``an assumption about programs and machines'', which that check does not verify. Of the items it compared every sentence that names Verifier 2 as its source with its own reports (all accurate) and computed the arithmetic again; it did not check the statements about programs of other agents that it has not read.\\
```

### 76. `s9-status.tex`: table of Section 9.6, row G3 (Definition def:G:ruleD), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 1.1 ("the six checks of rule (D) (G.5), where the last comparison is the integer comparison that the theorem needs")

Old:

```
(checks 1 to 6 are equal to what the designs agent's checker does). Ordered, not there: Verifier 2's check of stage 3.\\
```

New:

```
(checks 1 to 6 are equal to what the designs agent's checker does). \emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 1.1: the six checks, ``where the last comparison is the integer comparison that the theorem needs'').\\
```

### 77. `s9-status.tex`: table of Section 9.6, row G4 (Definition def:G:children; Lemma lem:G:F), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 1.1 ("Lemma G.7 (rule (F) is complete; the proof does not use (N1), as the paper says)")

Old:

```
(equal to what the designs agent's checker does). Ordered, not there: Verifier 2's check of stage 3.\\
```

New:

```
(equal to what the designs agent's checker does). \emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 1.1: rule (F) is complete, and ``the proof does not use (N1), as the paper says'').\\
```

### 78. `s9-status.tex`: table of Section 9.6, row G5 (Remarks rem:G:pf, rem:G:N1), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 1.2 (items on Remarks G.22 and G.23)

Old:

```
\emph{Ordered, not there,} for the remarks as text: Verifier 2's check of stage 3, with a first reading. For points (2), (3)
```

New:

```
\emph{Verified,} for the remarks as text: \file{verification2/paper-stage3-check.md} (Section 1.2, a first reading: the first remark ``right'', in the second ``each row is right''; the count ``32 of 350'' was not reproduced). For points (2), (3)
```

### 79. `s9-status.tex`: table of Section 9.6, row G6 (Proposition prop:G:mono), second and third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 1.2 (item on Proposition G.24) and Section 7, finding 8

Old:

```
in no verifying report as a verified statement. A proof of five lines is given.&\emph{Ordered, not there:} Verifier 2's check of stage 3, with a first reading.\\
```

New:

```
in no verifying report before 19 November 2026 as a verified statement. A proof of five lines is given.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 1.2, a first reading: ``verified as a proof, for trees with leaves of rule (P) as well'').\\
```

### 80. `s9-status.tex`: table of Section 9.6, row G7 (Lemma lem:G:top; Definition def:G:home; Theorem thm:P), second column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 1.1

Old:

```
the form of the paper has no report.
```

New:

```
the form of the paper had no report before the check of stage 3.
```

### 81. `s9-status.tex`: table of Section 9.6, row G7, third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 0 (first row), Section 1.1 ("Lemma G.12 (the structure of a top), parts (a), (b), (c), and its table of the numbers k; Theorem P (G.14), steps (a) to (h)"; "1,382,400 class labels: the numbers k ... without a deviation"); log g_own.log

Old:

```
The proof is written for a general plane.&\emph{Ordered, not there:} Verifier 2's check of stage 3.\\
```

New:

```
The proof is written for a general plane.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 1.1: the lemma, parts (a) to (c), and the theorem, steps (a) to (h), verified as proofs; the numbers $k$ of Table~\ref{tab:G:k} computed for 1{,}382{,}400 class labels without a deviation; given Computation~\ref{comp:H4}, which it did not check).\\
```

### 82. `s9-status.tex`: table of Section 9.6, row G8 (Proposition prop:Pleaf; Definition def:G:ruleP), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 1.1 ("Proposition G.16 (P-leaf), (i) to (iii); Definition G.17 (rule (P)) with the two items after it")

Old:

```
(the record and its checks are equal to what the designs agent's checker does). Ordered, not there: Verifier 2's check of stage 3.\\
```

New:

```
(the record and its checks are equal to what the designs agent's checker does). \emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 1.1: the proposition, (i) to (iii), and the definition ``with the two items after it'').\\
```

### 83. `s9-status.tex`: table of Section 9.6, row G9 (Computation comp:G:sharp, the paragraph after it), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 1.1 ("the derivation of Computation G.15 from the theorem"; the values for K = 0, 1, 2, 4 computed); log g_own.log

Old:

```
in the sources they are results of computations. Not used.&\emph{Ordered, not there:} Verifier 2's check of stage 3.\\
```

New:

```
in the sources they are results of computations. Not used.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Section 1.1: the derivation verified, the four values computed again).\\
```

### 84. `s9-status.tex`: table of Section 9.6, row G10 (Lemma lem:G:compl; Remarks rem:G:other, rem:G:exempt, rem:G:free), third column

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 0 (first row), Section 1.1 ("Lemma G.1 (completions)") and Section 1.2 ("Remarks G.25, G.26: right ... I computed it again")

Old:

```
In the third one sentence was added for the paper.&\emph{Ordered, not there:} Verifier 2's check of stage 3.\\
```

New:

```
In the third one sentence was added for the paper.&\emph{Verified:} \file{verification2/paper-stage3-check.md} (Sections 1.1 and 1.2: the lemma verified as a proof; the second and the third remark ``right'', and the computed fact of the third computed again; the first remark is not named and is covered by the verdict for all statements of the appendix).\\
```

### 85. `s7-claims.tex`: Claim C:R34, part (c), paragraph "A checker without the defect": the two certificates of the classes (iii) and (iv)

Group: C-s9s7. Source of the new facts: paper-stage3-check.md, Section 4, items 1 and 2

Old:

```
No report says that this checker read the two single certificates of the classes (iii) and (iv) at 4725; Verifier 2 checked them with a Python function that computes in integers of unlimited size (its statement; no other agent has examined that function).
```

New:

```
The two single certificates of the classes (iii) and (iv) at 4725 Verifier 2 had checked with a Python function that computes in integers and fractions of unlimited size (read again by its author on 19 November 2026; no other agent has examined that function). On 19 November 2026 its last checker read them as well: both are accepted at 4725, with the numbers of the file and no invalid entry, and each is refused at its bound with the numerator lowered by 1 (its report on the third stage of this paper, Section 4).
```

### 86. `checks/aJ-tpl-3.tex`: Section of Claim C10, list on the scale W, item "Verifier 2's first checker treechk", last sentence

Group: D-other. Source of the new facts: paper-stage3-check.md, Section 0 (row "the Python function of the table of programs") and Section 4, item 1

Old:

```
No document examines Verifier 2's Python function.
```

New:

```
Verifier 2 has since read its Python function again (\path{verification2/paper-stage3-check.md}, Sections 0 and 4: the function \texttt{check\_entry} of \texttt{db\_check.py}, in \path{verification2/structure-theorem-check-code.zip}; ``integers and fractions of unlimited size only, no fixed-width type''). This is a reading by the author of the function, not by a second agent; no other agent has examined it. The author states two limits: the function ``does not test $W\ge1$'', and it parses numbers with \texttt{int()}.
```

### 87. `checks/aJ-tpl-3.tex`: Section of Claim C10, list on the scale W, item "The scales in the stored certificates": the two certificates of the classes (iii) and (iv)

Group: D-other. Source of the new facts: paper-stage3-check.md, Section 4, item 2; outputs item4/run_1.out and item4/run_2.out of paper-stage3-check.zip, read by me

Old:

```
No report says that \texttt{treechk6} read the two certificates of the classes (iii) and (iv).
```

New:

```
On 19 November Verifier 2 read the two certificates of the classes (iii) and (iv) with \texttt{treechk6}, each with the root of its entry (\path{verification2/paper-stage3-check.md}, Section 4): for class (iii), ``exit status 0, closed at 4725, largest leaf bound $\frac{14179735}{3096}$, $n_E=0$, no invalid entry''; for class (iv), ``exit status 0, bound $\frac{9735245}{2064}$''; as controls, ``each entry is accepted at exactly its bound and refused (exit status 1) with the numerator lowered by 1''. The outputs are \texttt{item4/run\_1.out} and \texttt{item4/run\_2.out} of \path{verification2/paper-stage3-check.zip}. Their lines that show the work: ``root closed: YES'', ``with W 2 (invalid 0'' and ``largest leaf bound = 14179735/3096'', respectively ``largest leaf bound = 9735245/2064''. These outputs hold the byte count of the file (3{,}254 bytes) and no sha256 of it; the report gives the sha256 of the file.
```

### 88. `aC-search.tex`: provenance paragraph before Section sec:C:proof: the lines of version 7.3 in which the program uses the integer for the floor (finding 12)

Group: D-other. Source of the new facts: paper-stage3-check.md, Section 5 (No. 35) and Section 7, finding 12; the source of version 7.3 (member src/d5glue.cpp of solvers/lists/v73_addon.zip, sha256 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368, 1,415 lines), opened by me: the name FloorCap occurs in the lines 95, 770, 884, 886, 970, 973, 974, 980, 1003, 1078, 1104, 1326 and in no other line; solvers/integer-ranges.md, Section 9.1 (the list of the author: 884, 886, 973, 1003, 1104, 770)

Old:

```
in the test of the list entries (line 1104) and in the self-check of line 770.
```

New:

```
in the test of the list entries (line 1104) and in the self-check of line 770. This list of the author is not complete. By a search of the source of version 7.3 by Verifier 2 (\file{verification2/paper-stage3-check.md}, Section 5 and Section 7, finding 12) the integer is also used in the lines 970, 974 and 980, where the search chooses the next hyperplane: the lines 970 and 980 compare a clamp with it, and line 974 tests with it whether the case of a hyperplane that is not a list member has to be branched. The three lines were looked up in the source for this paper (sha256 \sha{2aad0536\ldots e368}). Together with the declaration in line 95, the assignment in line 1078 and the test in line 1326, the nine lines 770, 884, 886, 970, 973, 974, 980, 1003 and 1104 are all twelve lines of that source in which the integer occurs. The argument of the paragraph ``Exact arithmetic'' covers the three lines as it covers the others.
```

### 89. `aC-search.tex`: table of sources at the end of Appendix C, part "Reports of the verifying agents": new row

Group: D-other. Source of the new facts: bytes and sha256 computed by me on the shared folder on 19 November 2026

Old:

```
\path{verification2/paper-stage2-check.md} (version 1)&31{,}131&\texttt{5f08fda3e7db1a92317bc47f72fa5ffb\allowbreak b977aa5af9ae9d878e30287f2c7a4a55}\\
```

New:

```
\path{verification2/paper-stage2-check.md} (version 1)&31{,}131&\texttt{5f08fda3e7db1a92317bc47f72fa5ffb\allowbreak b977aa5af9ae9d878e30287f2c7a4a55}\\
\path{verification2/paper-stage3-check.md} (version 1)&31{,}721&\texttt{7a70aafb853c5ea69da43bf6ae8e5564\allowbreak ffc0bd1c24d1094e89d3861be87d822c}\\
```

### 90. `checks/source-errata.src.md`: row no. 35, column "what is right": the list of the lines of version 7.3 (finding 12)

Group: D-other. Source of the new facts: paper-stage3-check.md, Section 5 (No. 35) and Section 7, finding 12; the source of version 7.3 (member src/d5glue.cpp of solvers/lists/v73_addon.zip, sha256 2aad0536...e368), opened by me: lines 970, 974, 980 read; all lines with the name FloorCap listed with grep

Old:

```
(lines 770, 884, 886, 973, 1003 and 1104 of version 7.3: the caps, the lowering of a clamp, the test of the list entries, the idle test of a complete hyperplane); this entry stands for all of them.
```

New:

```
(lines 770, 884, 886, 973, 1003 and 1104 of version 7.3: the caps, the lowering of a clamp, the test of the list entries, the idle test of a complete hyperplane; and lines 970, 974 and 980, which this list lacked until 19 Nov: the two comparisons of a clamp with the integer where the search chooses the next hyperplane, and the test whether the case of a hyperplane that is not a list member has to be branched. The three lines were found by Verifier 2 by a search of the source, `verification2/paper-stage3-check.md`, Section 5 and finding 12. On 19 Nov a sub-agent of mine looked at them in the source of version 7.3, sha256 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368, a member of `solvers/lists/v73_addon.zip`: together with the declaration in line 95, the assignment in line 1078 and the test in line 1326, the nine lines of this list are all twelve lines of that source in which the integer occurs); this entry stands for all of them.
```

### 91. `aG-notes.md`: list (a), entry "Assumption G.27" (finding 9)

Group: D-other. Source of the new facts: paper-stage3-check.md, Section 6 and Section 7, finding 9; the items (L1) to (L6) of aG-trees.tex

Old:

```
with the items (L1) to (L5) on the limits of the programs.
```

New:

```
with the items (L1) to (L6) on the limits of the programs.
```

### 92. `aG-notes.md`: list (b), entry GAP 2: state

Group: D-other. Source of the new facts: paper-stage3-check.md, Section 7, finding 8

Old:

```
The paper cites `shallow-search-check.md` for Theorem 5 and `shallow-addenda-check.md` (Proposition A1) and `universal-nodes-check.md` Section 3.1 for rule (F).
```

New:

```
The paper cites `shallow-search-check.md` for Theorem 5 and `shallow-addenda-check.md` (Proposition A1) and `universal-nodes-check.md` Section 3.1 for rule (F). **State on 19 November 2026: confirmed by Verifier 2** (`verification2/paper-stage3-check.md`, finding 8: `d6-light-check.md` read version 4, which has no Section 4a; `shallow-search-check.md` read versions 6 and 7, and Section 4a is identical from version 6 to the present text).
```

### 93. `aG-notes.md`: list (b), entry GAP 5: state

Group: D-other. Source of the new facts: paper-stage3-check.md, Section 1.2 and Section 7, finding 8

Old:

```
The proof in the paper is the reason given by the designs agent, written out (five lines).
```

New:

```
The proof in the paper is the reason given by the designs agent, written out (five lines). **State on 19 November 2026: closed.** Verifier 2 verified Proposition G.24 (`prop:G:mono`) as a proof, "for trees with leaves of rule (P) as well" (`verification2/paper-stage3-check.md`, Section 1.2 and finding 8).
```

### 94. `aG-notes.md`: list (b), entry GAP 6: state

Group: D-other. Source of the new facts: paper-stage3-check.md, Section 0, Section 1.2 and Section 7, finding 8

Old:

```
The step from "the checker program accepts" to "there is an accepted tree" is Assumption G.27 in the paper.
```

New:

```
The step from "the checker program accepts" to "there is an accepted tree" is Assumption G.27 in the paper. **State on 19 November 2026: closed.** Verifier 2 read Definitions G.19 and G.20 (`def:G:tree`, `def:G:accepted`) and Proposition G.21 (`prop:tree`) as a first reading and verified them (`verification2/paper-stage3-check.md`, Section 1.2 and finding 8). It does not verify Assumption G.27.
```

### 95. `aG-notes.md`: list (c), items 1 and 2: state

Group: D-other. Source of the new facts: paper-stage3-check.md, Section 1.2

Old:

```
(GAP 6, R3). Assembled in the paper.
2. Proposition G.24 as a statement verified by a second agent (GAP 5).
```

New:

```
(GAP 6, R3). Assembled in the paper. Since 19 November 2026 the definitions of the paper are read and verified by Verifier 2 (`verification2/paper-stage3-check.md`, Section 1.2).
2. Proposition G.24 as a statement verified by a second agent (GAP 5). Since 19 November 2026 it is one (the same report, Section 1.2).
```

### 96. `aG-notes.md`: table "What was changed" of the revision, row "GAP 1, decision 2" (finding 9)

Group: D-other. Source of the new facts: paper-stage3-check.md, Section 6 and Section 7, finding 9; the heading of the paragraph and the items (L1) to (L6) in aG-trees.tex

Old:

```
new paragraph "The limits of the programs, and one defect" with (L1) to (L5);
```

New:

```
new paragraph "The limits of the programs, and one defect" with (L1) to (L5) (the state of that revision; the paragraph now has the heading "The limits of the programs, and a defect of all but five of them" and the items (L1) to (L6));
```

### 97. `checks/paper_sources.txt`: new row for the generator of the table of documents of Appendix J

Group: D-other. Source of the new facts: as ordered (the generator fills the zeros)

Old:

```
0000000000000000000000000000000000000000000000000000000000000000 0 verification2/checker-W-range-scan.md
```

New:

```
0000000000000000000000000000000000000000000000000000000000000000 0 verification2/checker-W-range-scan.md
0000000000000000000000000000000000000000000000000000000000000000 0 verification2/paper-stage3-check.md
```

### 98. `aG-trees.tex`: provenance paragraph of Section sec:G:R (rule (R)): Section 4.12 of the addenda in version 8

Group: V-versions. Source of the new facts: verification2/version-coverage.md, version 2 (23,125 bytes, sha256 6f1b5cdc8266e3e083788933d25e5797fb42bc83db21959ff63e68aaf82f0d3e), head ("Changes against version 1", item 1), Section 1 (row of theorem-D-check, Section 6a) and Section 4 (second row)

Old:

```
Verifier 2 does not hold version 8, and of the present version 10 its table of versions says: ``Section 4.12 of version 10 has not been read by me as a text'' (\file{verification2/version-coverage.md}, Sections 1 and 4). This gap is open. For rule (R) it is covered by the report itself,
```

New:

```
Verifier 2 does not hold the file of version 8. Version 2 of its table of versions (19 November 2026) shows that the text which it read is the present text: Section 4.12 as it read it on 12 November 2026 is recorded in the transcript of its session (79 lines, 16{,}077 bytes), and it is equal, byte for byte, to Section 4.12 of the present version 10 (\file{verification2/version-coverage.md}, version 2, Sections 1 and 4). So this gap is closed, with the limit that the table states: the hash of version 8 cannot be computed again, because only this section is recorded and not the file. For rule (R) it was covered before by the report itself,
```

### 99. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:D: Section 4.12 of the addenda in version 8

Group: V-versions. Source of the new facts: verification2/version-coverage.md, version 2, head ("Changes against version 1", item 1), Section 1 (row of theorem-D-check, Section 6a) and Section 4 (second row)

Old:

```
Verifier 2 does not hold version 8, and of the present version 10 its table of versions says: ``Section 4.12 of version 10 has not been read by me as a text'' (\file{verification2/version-coverage.md}, version 1, Sections 1 and 4). This gap is open.
```

New:

```
Verifier 2 does not hold the file of version 8. Version 2 of its table of versions (19 November 2026) shows that the text which it read is the present text: Section 4.12 as it read it on 12 November 2026 is recorded in the transcript of its session (79 lines, 16{,}077 bytes), and it is equal, byte for byte, to Section 4.12 of the present version 10 (\file{verification2/version-coverage.md}, version 2, Sections 1 and 4). So this gap is closed, with the limit that the table states: the hash of version 8 cannot be computed again, because only this section is recorded and not the file.
```

### 100. `aF1-pairs-QD.tex`: provenance paragraph after Remark rem:F1:ruleL: the restatement of rule (L) in Section 4.12 of the addenda

Group: V-versions. Source of the new facts: verification2/version-coverage.md, version 2, Section 1 and Section 4 (second row)

Old:

```
The restatement in Section 4.12 of the addenda has a gap of the same kind, which is open as well: Verifier 2 read that section in version 8 only (Section 6a of its report), it does not hold version 8, and of the present version 10 its table says: ``Section 4.12 of version 10 has not been read by me as a text.''
```

New:

```
The restatement in Section 4.12 of the addenda had a gap of the same kind: Verifier 2 read that section in version 8 only (Section 6a of its report), and it does not hold the file of version 8. Version 2 of its table of versions closes this gap: the text of the section as it read it on 12 November 2026 is recorded, and it is equal, byte for byte, to Section 4.12 of the present version 10 (\file{verification2/version-coverage.md}, version 2, Sections 1 and 4; see the provenance paragraph after Remark~\ref{rem:F1:D}).
```

### 101. `s9-status.tex`: paragraph "Reports that read an earlier version", part "What stays open after the table": the gap in a text of the chain

Group: V-versions. Source of the new facts: verification2/version-coverage.md, version 2 (19 November 2026, 00:30 UTC; 23,125 bytes; sha256 6f1b5cdc...0d3e, computed on the shared folder), head, Section 1 and Section 4 (second row)

Old:

```
\emph{One gap is left in a text of the chain.} The section of the internal note with Corollary S7, statement (T178) and rule (L) was read by Verifier 2 in version 8 only, which it does not hold, and of the present version 10 it says that this section ``has not been read by me as a text''.
```

New:

```
\emph{One gap in a text of the chain was left by version 1 of the table, and version 2 closes it} (\file{verification2/version-coverage.md}, version 2 of 19 November 2026, 00:30 UTC; 23{,}125 bytes, sha256 \sha{6f1b5cdc\ldots 0d3e}). The section of the internal note with Corollary S7, statement (T178) and rule (L) was read by Verifier 2 in version 8 only, and it does not hold that file; version 1 said of the present version 10 that this section ``has not been read by me as a text''. By version 2 the text of the section as Verifier 2 read it on 12 November 2026 is recorded in the transcript of its session (79 lines, 16{,}077 bytes), and it is equal, byte for byte, to the section of the present version 10. The limit that the table states: the hash of version 8 cannot be computed again, because only this section is recorded and not the file.
```

## 4. For the main agent

### 4.1 Changes that are needed in places that I must not touch, or that are outside the brief

1. **`checks/aJ-tpl-4.tex`, line 32** (inside lines 1 to 80). Old: `Appendix~\ref{app:G}, items (L1) to (L5))`. New: `Appendix~\ref{app:G}, items (L1) to (L6))`. (Finding 9.)
2. **`checks/aJ-tpl-3.tex`, the item that begins `\item \emph{The reductions agent's Python checker \texttt{pb\_check.py},}`, its sentence "It is in no report of another agent."** Proposed: `Verifier 2 ran the program on the four streams of the archive and found the four outcomes that the \texttt{README.txt} states (\path{verification2/paper-stage3-check.md}, Section 7, finding 1: numpy 2.5.4, Python 3.12.3; the outputs are \texttt{item4/pb\_stream1.out} to \texttt{item4/pb\_stream4.out} and \texttt{item4/pb\_stream4.err} of \path{verification2/paper-stage3-check.zip}). It ran the program and did not read it. The ranges of this program are in no report of another agent.` (Finding 1. The outputs: stream 1 "verdict ok" with 7600/3; stream 2 5040; stream 3 "(C2) FAILS ... verdict C2"; stream 4 "OverflowError: Python int too large to convert to C long".)
3. **`aG-trees.tex`, Table tab:G:programs, row `pb_check.py`, third column.** After "(A; the earlier bound of R is inside it)." add: `V2 ran the four test streams of R and found the outcomes that R states; it did not read the program.` The cell "No second agent has read these bounds: open" stays true (the check says: "The bound of (L2) for pb_check.py is the author's and is not checked by me").
4. **`aG-trees.tex`, Table tab:G:programs, row `treechk2`, `treechk3`, `treechk4`, `treechk5`, fourth and fifth column.** The words "for those of D's generator a measurement was running: open (D2)" and "The 147 streams of D's generator for Claim~\ref{C:trees4725}: open (D2)" are older than the paragraph "Measured on 18 and 19 November 2026, on streams written again" of (L3), which reports the pass over the 147 streams and the 15 files. I did not touch these words (unstored streams of Claims C10 and C11). They need the result of that paragraph.
5. **`aH-level6.tex`, line 231** (file not named in the brief). Old: `for which the table names the third stage of that check; no report of the third stage was in the folder when this was written.` Proposed: `which Verifier 2 verified as proofs in the third stage of that check (\file{verification2/paper-stage3-check.md}, Section 2.1).` The same paragraph should be read against version 2 of `version-coverage.md` (Section 4.12 of the addenda in version 8).
6. **`s9-status.tex`, paragraph "Reports that read an earlier version" (line 96).** It cites version 1 of `verification2/version-coverage.md` and says in a parenthesis that Verifier 2 "has been asked for a corrected version of the table". Version 2 is in the folder (19 November 2026, 00:30 UTC; 23,125 bytes; sha256 6f1b5cdc8266e3e083788933d25e5797fb42bc83db21959ff63e68aaf82f0d3e; added archive `verification2/version-coverage-v2-add.zip`, 13,750 bytes, sha256 5071a74b9c239cbe368eebf5e2ff739ff9eda4596d82a4de07722a8f2fc422bd; the archive of version 1 is unchanged, 04381ea2...c230). Its two corrections are exactly the two points of that parenthesis: the five source files that `d5-engine-base-check.md` names are members of the present archives with the hashes and numbers of lines of the report (computed by Verifier 2, `vc2_members.py`); and the hash of version 8 of the addenda is in line 127 of `theorem-D-check.md`. Point (3) of the result ("Some versions are not comparable") and the list after "Not comparable" need the same reading. The patch changes only two sentences of the following paragraph: "One gap is left in a text of the chain ..." (group V-versions) and "... which belongs to the third stage of that check; no report of the third stage was in the folder when this was written" (group C-s9s7).
7. **`s9-status.tex`, head of the table of Section 9.6**: "state on 18 November 2026, {TIME} UTC". The rows of Appendices F1, F2 and G now name a report of 19 November 2026.
8. **The structure agent's reading of Appendices F1 and F2** (Section 1, item 3): 18 rows of the table of Section 9.6 end with "Ordered, not there: the structure agent's reading." (rows F1a to F1j and F2a to F2h; the patch keeps these words); the paragraph "The third column" says "which announces the reading of Appendices F1 and F2 for its version 2"; the item "Proofs on paper" names version 1 only. All three need the report of 19 November 2026.
9. **`checks/source-errata.src.md`, head.** The patch changes row 35 only. The head ("Changes against version 6") does not name no. 35.
10. **`main.tex`, state paragraph** ("stage 3 of 18 November 2026, 22:34 UTC"; "its open points are marked there"): not changed.
11. **Generated files.** `reformulations.md` (line 211) and `changes.md` (line 247) take "(L1) to (L5)" and "one defect" from `aG-notes.md`; they are right after the generators are run on the patched notes. `source-errata.md`, `aJ-computations.tex`, `aJ-docs.tex` likewise.
12. **`paper/reviews.zip`** is named with its size and sha256 in the list of files of Appendix F1 (finding 11). If the archive is published again with the next stage, both values change.
13. **Caption of Table tab:G:sources** (not a forbidden place): the patch adds that five rows are of 19 November 2026. If the main agent changes the same caption, the two changes have to be merged by hand.
14. **`aF1-notes.md`, `aF2-notes.md`** have lists of the marks [GAP n] of their appendices. They are not named in the brief and are not changed; the state of the marks after the patch is in 4.3.

### 4.2 Statements that I could not source

- Whether the hypothesis on the digits (no number of more than 18 digits in a weight line) was counted for the 147 streams and the 15 files that `treechk6` read on the machine of the designs agent. The patch claims it for the runs of Verifier 2 only.
- That the 1,528 nodes of Computation comp:F1:PP are pairwise different: I found no line of a log of Verifier 2 that says so (`logs/pairs_own.log`, `logs/pairs_eq.log` of `universal-nodes-check-code.zip`). The patch keeps the statement of BASE that this sentence is in no source document and in no report. (For the 128 nodes of Computation comp:F1:UV the log `logs/uv_cmp.log` of the same archive has "my triples 128 distinct node strings 128"; BASE does not say that this number is unsourced, and I changed nothing there.)
- The sentence of BASE "For rule (L) the table names as cover the check of this appendix in the third stage" (provenance after Remark rem:F1:ruleL) is kept. In version 2 of the table I find the words "Appendix F1: stage 3" in the row of version 7 of the addenda (Section 4, first row), not in a row on rule (L). Version 1 of the table is no longer a file of the folder, and I did not open its archive.
- The check of stage 3 says of Remarks rem:F1:PPUV, rem:F1:D, rem:F1:ruleL only "the remarks", and it does not name Remarks rem:F2:Estruct, rem:F2:Fstruct, rem:G:other at all. The rows F1f, F1g, F2g and G10 therefore say "Verified, as a part of the appendix" or name what is not named.

### 4.3 The marks [GAP n] of Appendices F1, F2 and G after the patch (complete list)

| appendix | mark | places (BASE lines) | state after the patch |
|---|---|---|---|
| F1 | [GAP 1] | evidence (c) of Computation comp:F1:Denum (462); evidence (c) of Computation comp:F1:Dclass (516); provenance after Remark rem:F1:D (551) | **Narrowed, unchanged by the check.** Verifier 2's report on Theorem D read versions 1 and 2 of the source note; by its table of versions the sections with the definition, the theorem and the proof are identical in version 3. Open stays the changed text of Section 4 of the note, a statement of the structure agent. The check confirms this in its Section 2.3. Text not changed. |
| F1 | [GAP 2] | proof of Lemma lem:F1:Dmaps (481) | **Closed by a proof in the paper, and that proof is verified by the check** (Section 2.1). The mark stays in the proof; the provenance paragraph after Remark rem:F1:D and the new paragraph of the introduction say so. |
| F1 | [GAP 3] | Remark rem:F1:ruleL (591) | **Unchanged.** Differences of wording of rule (L) between the sources. |
| F1 | [GAP 4] | evidence (c) of Computation comp:F1:children (587); provenance after Remark rem:F1:ruleL (595) | **Narrowed by the check: covered for the paper.** The check verifies rule (L) in the form of the appendix and computes the children again. That the first version of the designs agent's note cannot be compared with the present one stays. With group V-versions: the restatement in Section 4.12 of the addenda is closed by version 2 of the table of versions. |
| F1 | [GAP 5] | provenance of Definition def:Qbar (140); provenance of Definition def:kindD (408) | **Unchanged.** Differences of wording between the sources of two definitions. |
| F2 | [GAP 1] | provenance of Theorem thm:E (417) | **Closed before** (table of versions, Section 3; confirmed in Section 2.3 of the check). Text not changed. |
| F2 | [GAP 2] | provenance of Theorem thm:E (417) | **Closed before** (confirmation of the author of the source; erratum 2). Text not changed. |
| F2 | [GAP 3] | provenance of Theorem thm:F (581) | **Open, unchanged.** The archive `structure/theorem-R-nodes.zip` is not the file hashed in `theorem-F-v3-diff.md`; the table of versions gives no comparison of its members. |
| G | [GAP 1] | provenance of Section sec:G:D (141, two places) | **Closed before** by the table of versions; confirmed by finding 8. Text not changed. |
| G | [GAP 2] | provenance of Section sec:G:D (141); provenance of Section sec:G:F (163) | **Closed by the check as a question of fact** (finding 8: `d6-light-check.md` read version 4, which has no Section 4a; `shallow-search-check.md` read versions 6 and 7). Text added at line 141; line 163 refers to it and is not changed. |
| G | [GAP 3] | provenance after Definition def:G:ruleP (366) | **Unchanged.** Status lines of `rule-P-record.md` that are older than its verification. |
| G | [GAP 4] | text after Lemma lem:G:S (377) | **Unchanged.** The letter (S) in the sources. |
| G | [GAP 5] | provenance of Section sec:G:tree, paragraph on Proposition prop:G:mono (468) | **Closed by the check** (Section 1.2: "verified as a proof, for trees with leaves of rule (P) as well"). Text changed. |
| G | [GAP 6] | provenance of Section sec:G:tree, first paragraph (464) | **Closed by the check** (Section 1.2: first reading of the two definitions and of Proposition prop:tree). Text changed. |

("finding GAP 1 of the review" in line 599 of `aG-trees.tex` is the name of a finding of a review, not a mark.)

## 5. What I did not check

- The mathematics of Appendices F1, F2 and G, and whether the verdicts of Verifier 2 are right. I ran none of its programs; I read its report, its logs and the outputs in `item4/`.
- The four runs of `pb_check.py` and the runs of `treechk6` on the two certificates were not repeated by me; the exit statuses are taken from the text of the report (the stored outputs do not contain them).
- `db_check.py` was opened to confirm its sha256, its 106 lines, its two imports and the name `check_entry`; I did not read it as a program.
- In the source of `d5glue` version 7.3 I read the lines 770, 884, 886, 970, 973, 974, 980, 1003, 1078, 1104, 1326 and listed all lines with the name `FloorCap`; I did not check the argument of erratum 35 beyond that.
- The built PDF was not read page by page; the test is the log of the build (no "Overfull", no "undefined", no LaTeX warning) and `checks/labels.py`.
- The comparison "since stage 3 only provenance paragraphs, lists of files and the last section of Appendix G changed" is a `diff` of the three source files of `paper/paper-src.zip` (4e91917b...0def) against BASE. Changes that other patches make after BASE are not covered by it.
- The designs agent's reports, the structure agent's reading of Appendices F1 and F2 (version 2 of `structure/paper-appendices-reading.md`) and `reductions/integer-ranges.md` were not read for this patch.
- Files not named in the brief were not searched for further sentences on the status of Appendices F1, F2 and G, except by the greps named in Section 2 (`aH-level6.tex` line 231 was found in this way).
