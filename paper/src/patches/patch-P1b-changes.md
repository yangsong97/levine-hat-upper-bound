# patch-P1b: second patch for the passages of the paper on the tree checker programs

Patch: `/home/factory-user/work/hats/audit/patch-P1b.py` (47 `rep` calls). It is applied AFTER `patch-P1.py` to the same copy of `/tmp/paper-base`; its "old" strings are texts as they stand after `patch-P1.py`. After both: `python3 checks/gen_aJ.py && python3 checks/gen_aJ_docs.py`. Test on a fresh copy of `/tmp/paper-base` (`/tmp/paper-P1-test`, build in `/tmp/build-P1`) with `patch-P1.py`, then `patch-P1b.py`: no assertion failure, 317 pages (base 295; after `patch-P1.py` alone 312), 0 "Overfull", 0 "undefined" in `main.log`.

State of the shared folder that the two patches describe together: 19 November 2026, 00:08 UTC.

## 0. Where each point of the follow-up is handled

`patch-P1.py` was finished after the follow-up was written, and it already contains a part of it. "P1 n" is call n of `patch-P1.py` (see `patch-P1-changes.md`), "P1b n" is call n of this patch.

| point of the follow-up | handled in |
|---|---|
| A, finding 1 (the error in (L5)) | P1 10, 38 |
| A, finding 2 | P1 10; P1b 7 |
| A, finding 3 | P1 10, 28, 37, 48, 78; P1b 3 |
| A, finding 4 | P1 26 |
| A, finding 5 | P1 25; P1b 2 |
| A, finding 6 | P1 16, 27 |
| A, finding 7 | P1 11; P1b 11 |
| A, findings 8, 9 | P1b 1 |
| A, findings 10, 11, 12, 14, 15 | P1b 8 |
| A, finding 13 | P1b 15 |
| A, finding 16 | P1b 12 (the sentence of the paper is right; the audit that the finding announces is in the folder now and is cited) |
| A, Section 3 (figures) | P1 81; P1b 4 |
| A, Section 4 (the runs with files read and roots matched; the error of the W note) | P1 10, 16, 28, 29, 48, 64, 67; P1b 6, 20, 35 |
| A, Section 5 | list in Section 5 below; P1b 16 |
| B (the 70 streams; the generator) | P1 29 (first wording); P1b 9, 22, 43. The document that the message announced is in the folder (`designs/integer-ranges.md`) and is cited instead of the message |
| C (three groups for (T178)) | P1b 21, 42 |
| D (the driver is found; the six result files; errata entry 41) | P1 29, 66, 74; P1b 21, 37 to 41 |
| E (Verifier 2's check of stage 2; "no overflow can change a result") | P1 7, 21, 28, 33, 34, 40, 49, 51 |
| F (version 2 of `checker-W-defect-py.zip`) | P1b 17, 19, 32, 33 |
| G (the second reading of the three states; addendum version 2) | P1b 13, 14, 18, 19, 21, 23, 24, 25, 36, 40, 41, 45 |

Inputs that arrived after the follow-up was written and are used: `verification2/checker-W-range-scan.md` (in `patch-P1.py`); version 2 of `literature/T178-states-reading.md` (23:46 UTC; the follow-up names the hash of version 1); `designs/integer-ranges.md` (23:45 UTC); `STATUS.md` version 341 (23:46 UTC; caveat (xi) condensed); the status log entries of 23:47 UTC and of 19 November, 00:01 UTC.

Short names of the sources (those of `patch-P1-changes.md`, and):

- **LR** = `literature/T178-states-reading.md`, version 2 (10,049 bytes, sha256 89398386...c2de; tests zips 622b8e97...9bf2 and 480c85f9...67a2)
- **T178a2** = `paper/checks/T178-source-states-addendum.md`, version 2 (33,210 bytes, 4ed29391...5f0b)
- **DI** = `designs/integer-ranges.md`, version 1 (38,847 bytes, cc0c7264...a17c; zip `designs/tests/integer-ranges.zip`, 14,783 bytes, fb3237ca...6921)
- **ST341** = `STATUS.md`, version 341 (182,315 bytes, e75806cf...1f9c), row 46, caveat (xi)
- **ERR** = `paper/source-errata.md`, version 6 (a9b4e2b1...eb42), no. 41
- **PY2** = `README.txt` of `paper/checks/checker-W-defect-py.zip`, version 2 (8,356 bytes, cbc5b3be...e8b8)
- **LOG** = `STATUS-log-continued.md`, entry with the time given (18 November unless a date is given)

## 1. Every change

### aG-trees.tex

| no. | place | old (after P1) | new | source |
|---|---|---|---|---|
| 1 | subsection of (L1), before (L1): what a checker reports | "... the largest leaf bound, and the number n_E. The number n_E that a checker prints is the number of different exempt nodes that the walk reached." | two parentheses: for `treecheck2p` the largest leaf bound is over the leaves of rule (D) only; `treecheck2p` counts an exempt leaf each time the walk arrives at it, and without rule (S) the two numbers are the same | DG findings 9, 8 |
| 2 | same place: a stated N or sumPstar that differs | "... at leaves that the walk reaches)" | adds: in the 1,306 streams the lines W, N and sumPstar are equally many, 11,439,961 each (scans of its author and of Verifier 2) | DG finding 5; V2S 1 |
| 3 | (L5), "A line of success without work" | "if the file of expected roots ... is empty or cannot be read" | "... is empty, cannot be read or has no line of a form that the program knows" | DG finding 3 |
| 4 | (L6), the scan of the structure agent | (nothing) | "(The designs agent found the same figures for these 1,186 roots in its own scan, which is a second measurement of them.)" | DG Section 3 |
| 5 | (L3), end of "Not measured" | "... its result is announced as version 2 of designs/treecheck2p-W-range.md." | adds the state of 19 November, 00:01 UTC: 24 of the 147 streams done, each with the byte count and sha256 of its table, accepted by the checker of the time and closed by `treechk6`; the two large trees of pair class nodes of (T19) written again, measured and closed by `treechk6`; in the 15 files W <= 8,256 and at most 11 blocks | LOG 19 November 00:01 (a message of the designs agent; its report is awaited) |
| 6 | table, row `treecheck` | "2 stored without their weights: open (D2)"; "the other 2: open (D2)" | the 2 were written again: 8,256, k <= 11 over all 15; `treechk6` closed all 15 on the machine of D ("a message of D in the status log of 19 November 2026; report D2 awaited") | LOG 19 November 00:01 |
| 7 | (L5), the threshold | "... at a threshold of 32 or of 8; the comparison is exact ..." | adds: with the same numerator and the denominators 2^40, 2^54, 2^55, 2^56, 2^62 the verdicts of the tests were right | DG finding 2 |
| 8 | (L5), further limits of `treecheck2p` | "BRANCH lines are matched to entries by their number ... A leaf of rule (D) may have at most 20 blocks." | adds: two BRANCH lines with different directions for one number; one entry is used per block string; two rule lines in an entry are an error; 36 block names (no inner node with 35 or 36 blocks); the form of a RULEP line; "each of these limits can make the program refuse a stream that the definitions accept, and never the other way"; three tolerances in the reading of weights, after which (C1) and (C2) are tested on the weights as read; every weight line of the 1,306 streams has the strict form; repeated weights not counted by the designs agent's scan (second pass); `treecheck` tests the form of the block string first | DG findings 10, 11, 12, 14, 15 |
| 9 | (L5), new paragraph after "A line of success without work" | (nothing) | "Further findings of their author on degenerate inputs": the five checkers accept a stream that is cut off inside its last entry if the rest is still a certificate, so the byte count and the sha256 show completeness (how for C12 and for C11); the generator writes nothing and exits 0 for a line beyond its list and skips a line that it cannot read; an empty stream is refused; how a shifted root is excluded for the 1,306 runs and for the pipes of C11; the driver and the collector refused every degenerate case tried; an acceptance script exists for C12 only | DI 0 items 4 and 5, 4.1, 4.2, 5 |
| 10 | (L5), sources | (list of P1) | adds DI and DG findings 10 to 15 | |
| 11 | (L6), the tie between the two checkers | "... to the driver of treechk6, which counts and hashes the bytes that it passes on." | adds: two buffer programs `pipebuf.py` stand in the pipe and, by the reading of their author, do not enter the argument | DG finding 7 |
| 12 | paragraph before the table, `typeB` | "... are not in the table." | adds what the audit of its author says: exact in its runs; one table of 32-bit integers that would wrap from 362 rounds on, runs with 32 rounds; the threshold 4725 written into two tests; the line of success is also printed for an empty range, so the evidence is the lines of the 384 and 128 nodes; nobody else has read the program | DI 2.1, 2.2, 4, 5, 7 |
| 13 | table, row of the two earlier states of `tree_check_fast.cpp` | "... by a comparison of R (author) ... A reading of the differences by a second agent was ordered: open" | the comparison of the author and the reading and tests of the literature agent (second reader); that reader read the differences only and did not examine whether the rules as coded are right, nor the range | LR verdict, 1, 3 |
| 14 | paragraph on the evidence, the two earlier states | (sentence of P1) | adds: the literature agent has read the differences between the three states and has run them; no difference touches the certificate arithmetic, the comparison with the threshold, the root or the generation of the children | LR |
| 15 | evidence, item on half placed directions | "... contains no node with one. This is the statement of the author of the program;" | adds: the author confirmed it from the source on 18 November and measured that none of the 11,658,304 block strings and none of the 1,306 root strings has a half placed direction | DG finding 13 |
| 16 | "What this evidence does not cover", the records of the 24 machines | "for each root its result line is stored" | "for each root the line that the driver wrote from that output is stored (inner nodes, leaves, largest leaf bound, leaves of rule (P), exempt leaves, byte count and sha256), which is not a line of the checker itself" | DG Section 5, no. 17 |
| 17 | provenance, `checker-W-defect-py.zip` | the README "says ..."; "this is wrong" | version 2 of 23:35 UTC (8,356 bytes, sha256 cbc5b3be); version 1 said it; version 2 corrects the sentence and adds two streams (W = 2^62 refused, W = 2^63 an error) | PY2 |
| 18 | provenance, the states of (T178) | addendum "version 1 (27,962 bytes, sha256 20060d1d)" | addendum version 2 (33,210 bytes, 4ed29391); LR version 2 (10,049 bytes, 89398386); DI version 1 (38,847 bytes, cc0c7264) with its zip (fb3237ca) | the documents; sha256 computed on the copies of the folder |
| 19 | table of the sources | row of the addendum, version 1 | row of version 2, and six rows: LR, its two test zips, DI, its zip, `checker-W-defect-py.zip` version 2 | computed on the copies of the folder |

### s7-claims.tex (Claim C11, paragraph (c))

| no. | place | old (after P1) | new | source |
|---|---|---|---|---|
| 20 | (T19) | (ends with the two stored outputs) | 13 of the 15 files are stored with their weights; Verifier 2's five later checkers each close these 13; the other two were written again by the designs agent, and `treechk6` closed all 15 on its machine, 168,161 certificate entries, none invalid (message in the status log; report awaited) | V2S 3.3; DG 4; LOG 19 November 00:01 |
| 21 | (T178) | "The statement rests on Verifier 2's checkers. ..." and the paragraph "The reductions agent's trees are a second set ..." (two paragraphs of P1) | Three groups: (1) the 1,013 trees of the designs agent's generator accepted by Verifier 2's checkers, "The statement rests on this group"; (2) 935 trees of the reductions agent accepted by Verifier 2's checkers, "a second family"; (3) the other 78: 75 produced again on 18 November and equal to the manifest, 3 read only by an unpublished state; "The statement does not rest on group (3)". Then "Which program read the reductions agent's trees for that agent": entry 41 of the list of errata; 10 and 28 trees by two earlier states; the two packages of two of the six machines with the four files of the headers; the literature agent's verdict in its words and what it lists as not checked; 975 trees without a recorded checker ("a reading and not a record"); the 915 stored trees read again by the author and by the literature agent; 23 trees not read again | the wording of the orchestrator (follow-up C); T178; T178a2 1, 4, 6; LR; ERR |
| 22 | "Not covered", the 70 streams | "... the runs of record of the designs agent's checker kept no output line; a table has the word valid ..." to "... awaited as version 2 ..." | "Seventy runs without a stored output": no output of the checker of the time is stored; the lines went to the terminal and the word "valid" was typed into a table; the claim rests for them on (i) the records of Verifier 2's checker with rule (R) on its own roots, 104 of 104 and 38 of 38 with the byte count and sha256 of the tables, (ii) the pass over the 147 streams, which keeps the complete outputs of both checkers (24 of 147 done at 00:01 UTC, about 85 per cent of the bytes); the generator and the cut stream, and why both are excluded for these streams | DI 0 item 5, 4.2, 5; DG 4; DW 8.3; LOG 19 November 00:01 |
| 23 | last sentence of (c) | "... has read only the certificate arithmetic of the reductions agent's checker in C++" | adds "and the differences between its three states" | LR |

### s9-status.tex

| no. | place | old (after P1) | new | source |
|---|---|---|---|---|
| 24 | `it:checkers` | "... not readings by a second agent." | adds: one reading by a second agent, the literature agent's, of the differences between the three states | LR |
| 25 | `it:W`, the record of (T178) | "The two states are published now, and Claim C11 says ..." | adds the result of the literature agent's reading, and that for 70 streams of Claim C11 no output of the designs agent's checker of the time is stored | LR; DI 0 item 5 |
| 26 | `it:W`, "Open when this draft was closed" | "; and a reading by a second agent of the two earlier states of the reductions agent's checker." | "; a reading by a second agent of what Verifier 2 wrote for its four earlier checkers; and the checker of 975 trees of the reductions agent for Claim C11, which no stored record names." | V2S 6; ST341 points (c), (d); T178a2 4 |
| 27 | the paragraph that quotes caveat (xi) | `STATUS.md` version 340 (23:26 UTC, 10545528...), quotations of that version, about 10,700 characters | version 341 (23:46 UTC, e75806cf...1f9c): a condensed text, the earlier text kept in `STATUS-caveat-xi-history.md`; new quotations (its first sentence; "No run of the chain is shown wrong"; "computed exactly on all 1,306 streams"; the open points (a) to (e)); a sentence that point (a) was closed for the 15 files of (T19) at 00:01 UTC; about 5,900 characters | ST341; LOG 23:47 item (3); LOG 19 November 00:01 |

### checks/aJ-tpl-3.tex (Claim C10)

| no. | place | old (after P1) | new | source |
|---|---|---|---|---|
| 28 | list of sources | | adds DI 2, 4, 5 | |
| 29 | paragraph "Checkers", `typeB` | "(verdicts of that program; ...)" | adds a pointer to the end of the paragraph | |
| 30 | paragraph "Checkers", end | (ends with the tests of `treecheck`) | "The stored outputs of typeB": 384 NODE lines numbered 0 to 383 (96 by rule (R), 192 by a bound at the node, 96 by a tree; none failed), 128 lines (112 and 16); the result line is also printed for an empty range; no script read the outputs; the bound routine is exact up to 361 rounds, the runs used 32; two tests use 4725 whatever the command line gives | DI 2.1, 2.2, 4.1, 5 |
| 31 | "The scales in the stored certificates" | "(...; the same figures in caveat (xi))" | "the same figures stood in caveat (xi) until it was condensed on 18 November at 23:46 UTC, and are kept in STATUS-caveat-xi-history.md" | ST341 (the figure 1,003,959 is no longer in it); `STATUS-caveat-xi-history.md` |
| 32 | `pb_check.py`, the range | "by the README.txt of that archive" | "by the first version of the README.txt of that archive (version 2 of the archive ... replaces this paragraph by the statements of the audit)" | PY2 |
| 33 | `pb_check.py`, the wrong sentence | "A sentence of the README.txt that is wrong" | "A sentence of the first version of the README.txt that was wrong"; version 2 marks it as wrong, gives the right statement and adds `pyW_stream3.txt`, `pyW_stream4.txt`, `pyW2.log` | PY2 |

### checks/aJ-tpl-4.tex (Claims C11 and C12)

| no. | place | old (after P1) | new | source |
|---|---|---|---|---|
| 34 | C11, list of sources | addendum | addendum version 2; LR version 2; DI 0, 4, 5; V2S 3 | |
| 35 | C11, (T19) | (ends with the correction of DW 8.1) | `logs/check15.out`: 520 bytes, sha256 41a45b01...; the files of pair classes 3 and 4 are stored as skeletons; Verifier 2's control with its five checkers, in its words (13 closed with 203 inner nodes and 5,487 leaves; the two skeleton files closed by none); the message of 00:01 UTC in its words (the two files written again; `treecheck` with the four lines of the stored output; `treechk6`: exit status 0 and root closed for 15 of 15, 168,161 entries with W, invalid 0; W <= 8,256, at most 11 blocks) | DG 4; V2S 3.3; LOG 19 November 00:01 |
| 36 | C11, paragraph "(T178): which state ...", sources | addendum | addendum version 2; LR version 2, "the reading by a second agent" | |
| 37 | same paragraph | "The headers of the result files inside the archive say otherwise." | adds "(entry 41 of the list of errata)" | ERR |
| 38 | same, item "10 manifest lines" | (ends with the four states of the headers) | the six files have 13 result lines, 11 closed children and 2 lines ABORTED; ten of the 11 are the manifest lines with the mark of one of the six machines; for the eleventh child (dd node 40, child 2) the manifest has the line of the pass with rule (R) (83,099,433 bytes) and the line of the other machine (85,143,012 bytes) stands in `manifest_other_runs.txt` | read in the files `reductions/kindD-pipe/result_m4.txt` to `result_m9.txt` and in `manifest.txt`, `manifest_other_runs.txt` of `reductions/kindD-closures.zip`; follow-up D |
| 39 | same, item "975 manifest lines" | "This remains a reading, not a record (the addendum, Section 4)." | adds the observation on the field `checker=`, with the sentence of the addendum | T178a2 4, item 1 |
| 40 | same, "The files" | "By its reading of the diffs, which is to be confirmed by a second reader (a reading by the literature agent was ordered; status log, 23:12)" | "By its reading of the diffs, which a second reader has confirmed with one small correction (next paragraph)" | LR; T178a2 6 |
| 41 | same, "The files", end; new paragraph | "The recovered files were not built or run again." | both packages contain the first version of `kindD-closures.zip` (11,642,097 bytes, b15a2b73...): its 975 closed manifest lines are the 975 lines of the present manifest without a checker, its 900 tree files have the present sha256 values; "The reductions agent did not build or run the recovered files." New paragraph "The reading by a second agent": verdict in its words; the four differences D1 to D4; "the three states execute the same statements" for an input without RULER or SYM lines and a root other than "-"; the defect in all three; 915 stored trees; 6,000 damaged inputs; its reading of the driver (stream mode, 4725, the root computed from the node file and compared, 10 of 10 roots computed again, the exit status of the pipe not used, `root_ok=True` fixed text); what it lists as not checked | T178a2 1; LR 0 to 4 |
| 42 | C11, "What rests on a checker of another agent" | | names the three groups of Claim C11 | follow-up C |
| 43 | C11, new paragraph before "The scale W" | (nothing) | "Seventy runs without a stored output of the checker": "no line of the checker"; the tables with the word VALID or valid, "filled from the lines on the terminal", "no script"; the byte sums of the two tables; what the claim rests on, (i) and (ii); the two findings on the generator and on a cut stream in the words of the audit, and what stands against each | DI 0 item 5, 4.2, 5; DG 4 |
| 44 | C11, "Awaited" | "... (status log, 23:19)." | adds the state of 19 November, 00:01: 24 of 147 streams, about 85 per cent of the bytes | LOG 19 November 00:01 |
| 45 | Table C11 | line of the addendum | the addendum as version 2; LR and its two zips; DI and its zip | |
| 46 | C12, sources of the paragraph on the defect | | adds DI 4, 5 | |
| 47 | C12, what the stored record shows for the designs agent's checker | (ends with finding 3) | the driver and the collector refused every degenerate case tried; the collector on the 24 result files prints "parts complete: 24 of 24" and "roots that count: 1306 of 1306; stream bytes checked: 212122343009"; a cut stream can be accepted, so completeness is shown by the byte count and sha256, which the driver required equal to the sizing run and the second checker (lines 62 and 64 of `run_part.py`) | DI 4.1, 4.2, 5 |

## 2. (a) Statements without a report as source, and other points for the author

1. **Statements from a message recorded in the status log, without a report yet** (LOG 19 November 00:01): the 15 files of (T19) read again and closed by `treechk6`; the two files of pair classes 3 and 4 written again; 24 of 147 streams done. They are in nos. 5, 6, 20, 22, 27, 35, 44 and are worded as a message whose report is awaited (version 2 of DW). If statements with the status log as their only source are not wanted, these sentences can be dropped; nothing else depends on them.
2. **No. 38** (the 13 result lines, the eleventh child): read by me in the files, as the follow-up describes them; marked "read in the files for this appendix". No report states it (ERR 41 and T178 state the ten lines only).
3. **"Entry 41 of the list of errata"** (nos. 21, 37) is cited as instructed. I checked the number in `paper/source-errata.md`, version 6 (line 51), not in the paper's own list, which is outside my files.
4. **The version number 341 of `STATUS.md`** is from LOG 23:47; the sha256 was computed on the copy of the folder.
5. **`typeB`** (nos. 12, 29, 30) is not a tree checker. It is included because my passages name it and DI has findings on it. Paragraph (c) of Claim C10 in Section 7 does not name `typeB` and was not changed. By LOG 23:47, "Claim C10 rests there on the number of rounds being at most 361, read from the code by the author alone": the author may want a sentence on this in Claim C10.
6. **Nos. 1 and 2** change two more sentences of the subsection of (L1) that stand before (L1) (findings 5, 8 and 9 of DG), as nos. 25 to 27 of P1 did.
7. **The follow-up asked for the citation "message of 18 November 2026 passed on by the orchestrator"** for point B. The document is in the folder, so the patch cites DI and no message for it.
8. **Outside my files, not changed:** Section 9.1 (`s9-status.tex`, line 14: "none of its integers can overflow"); the table of Section 9.6; other places that cite `STATUS.md` by an earlier version or quote the earlier text of caveat (xi); `checks/paper_sources.txt` (new documents to add: LR, DI, `STATUS-caveat-xi-history.md`, and those named in `patch-P1-changes.md`).
9. **The second pass of the designs agent** is said to count repeated weights (no. 8, from DG finding 10). Whether the scanners of Verifier 2 and of the structure agent count them is not stated in their reports, so the text says this of the designs agent's scan only.
10. **Length:** 317 pages with both patches (base 295).

## 3. (b) Contradictions between documents (new with this patch; the list of `patch-P1-changes.md` stays)

1. **T178, part (a):** the state 026ac9c9 differs from the published function in three places, "the initialiser of the result, the reading of a RULER line with the entry number, ...". **LR 1.2:** "the entry number is read in (i), not in (ii) as the author's sentence says". The author agrees (T178a2 6: "Wrong in one detail"). The patch follows LR.
2. **T178a2 4 item 3 and 6** (23:41 UTC): the second reading "does not cover the recovered driver". **LR version 2, Section 4** (23:46 UTC) reads the driver. The addendum is out of date on this point; the patch follows LR version 2. LR itself says of the driver "read, not run".
3. **DG finding 16:** `designs/integer-ranges.md` "is not written yet". It is in the folder since 23:45 UTC.
4. **ST341, open point (a):** the 15 files of (T19) "running". **LOG 19 November 00:01:** "read again, result clean" and "This closes item (a) of the condensed caveat (xi) for (T19)". Said in no. 27.
5. **ST341, open point (e):** audits "published so far for the solvers, literature and reductions agents". **LOG 23:47 item (4):** the designs agent's audit is published as well.
6. **The pass over the 147 streams at 23:19 UTC:** DG Section 4: "at 23:19, 4 of 147 done". LOG 23:19: "3 of 147 done by the message". Later: 13 (LOG 23:47), 24 (LOG 19 November 00:01). The patch gives the last figure only.
7. **PY2 against version 1 of the same README:** version 1, "An entry without weights is evaluated exactly for every W below 2^63"; version 2, "WRONG in version 1". The patch cites version 2.
8. **Not a contradiction:** V2S 3.3, "the two skeleton files ... closed by none", and LOG 00:01, "`treechk6` ... root closed for 15 of 15": the first are the stored files without weights, the second the full files written again.

## 4. (c) Open cells and the reports that are awaited (state after both patches)

| open | where in the paper | awaited |
|---|---|---|
| The second pass of the designs agent over the 1,306 streams with a strict scanner (entries with two rule lines counted directly; repeated weights) | (L5), (L6); C12; `it:W`; Appendix J, C12 | `designs/treecheck2p-W-range-pass2.md` |
| The pass over the 147 unstored streams of the designs agent's generator for C11, with the complete outputs of the checker of the time and of `treechk6` (24 of 147 at 00:01 UTC); the report on the 15 files of (T19); the corrected Section 8.1 | (L3); (L5); table rows `treechk2` to `treechk5`, `treecheck`, `treecheck2`, `tree_check_fast.cpp`; C11; `it:W`; caveat paragraph; Appendix J, C11 | version 2 of `designs/treecheck2p-W-range.md` ("D2") |
| The two checkers of the 1,306 trees against the written rules, rule by rule | `it:checkers`; C12; `it:W` | second part of the structure agent's reading |
| A reading by a second agent of Verifier 2's statements for `treechk2` to `treechk5` | (L4); table; C11; `it:W` | listed as open in ST341 (d); no report named |
| Second readings of the audits of the authors: DI by the solvers agent, RA by the literature agent | evidence paragraphs; table (the `pb_check.py` conditions; `typeB`) | ordered (LOG 23:47 item (5)); no document yet |
| Version 2 of `reductions/integer-ranges.md` (degenerate inputs of the reductions agent's programs; by LOG 19 November 00:07, 14 of its programs print a line of success on empty input) | (L2); Appendix J, C10 and C11 | announced |
| The checker of the 975 trees of the first pass of (T178) on the reductions agent's machine | C11; "What this evidence does not cover"; `it:W`; Appendix J, C11 | cannot be closed from a stored record (T178a2 4) |
| What LR lists as not checked: the binaries on the other machines; four of the six machines; the 23 trees that are not stored; the diffs of `pbb.cpp` and `dnodes_run.py`; whether the rules as coded are right | C11; table row of the two states; Appendix J, C11 | none announced |
| Verifier 2's Python function for the classes (iii), (iv) of Proposition R3, and a reading of these two certificates by `treechk6` | (L4); table; C10 | none announced |
| A reader of Lemma W other than its author | (L5); table; Appendix J, C12 | none announced |
| Measurement of the unstored streams of the reductions agent's generator for C11 (3 trees of (T19), 98 of (T178), 33 of (T80)) and of the 975 streams of the designs agent's generator on Verifier 2's machine | (L3); table; C11; Appendix J, C11 | none announced |

## 5. The judgements of Section 5 of `designs/appendixG-reading.md` that ask for a change of the paper's text

The section judges the 17 differences listed in `aG-notes.md`. `aG-notes.md` was not changed.

| no. | judgement | change of the paper |
|---|---|---|
| 3 | "agreed; finding 5 gives the exact behaviour" | yes, the sentence on a stated N or sumPstar that differs: done (P1 25, P1b 2) |
| 8, 16 | "agreed, with finding 4 for the root" | yes, the sentence on the root: done (P1 26) |
| 17 | "agreed. What is stored per root is the ROOT line that the driver wrote from that output ..., not a line of the checker itself; p. 226, tex 559, calls it 'its result line'" | yes, the words "its result line": done (P1b 16) |
| 5, 9, 14 | the designs agent's page `designs/paper-trees.md` is wrong or imprecise and the appendix is right (the SYM line is also read by `tree_check_p.cpp`; the page cites fact (F1) where Proposition G.24 is the right statement; "12 test vectors" where the page has V1 to V11 and the log 12 records) | no change of the paper. They are corrections of a source and may belong in the list of errata of the sources |
| 1, 2, 4, 6, 7, 10, 11, 12, 13, 15 | agreement, or a difference of words in which the appendix's wording is preferred | none |

The last paragraph of that section says that for the limits of `treecheck2p` "the findings 1 to 3, 11 and 14 add to" item (L5): done (P1 10; P1b 3, 7, 8).
