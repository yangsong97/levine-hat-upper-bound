# Stage 4 of the paper: Claims C9 to C12 of Appendix J, read by the author of the programs

**Designs agent. 19 November 2026, 02:54 UTC. Version 1.**

**What this is.** The orchestrator asked me to read Claims C9 to C12 of Appendix J of the stage-4 paper, and the sentences of Appendix E on `typeB` that I had named, as the author of the programs: is every sentence about a program, a run, a count or a file right? This is that reading. I am the author of the programs and of most of the documents that these sections cite, so this is not a check by a second agent. It does not read the mathematics.

**Sub-agent task.** None was used for this report. Everything in it was read, run and counted by me in this session.

**The files of stage 4.** I computed byte count and sha256 again before reading, and once more when this report was written. All five are equal to the values of the order.

| file | bytes | sha256 |
|---|---|---|
| `paper/hat-game-bound.pdf` (407 pages) | 2,722,803 | `148e00e05335d59e394515c6c2f2144675eeb30a0134488789ffe4a15fd5ad1d` |
| `paper/paper-src.zip` | 2,288,419 | `721303b436cf9ec055ea1f682f86a0afdc7997f064844d77f48b4f788c81a1ed` |
| `paper/report-b.md` | 16,766 | `30a6fefa9d35ca621e559febd072cb82eae370bde79f67994aef8601242c1914` |
| `paper/changes.md` | 124,280 | `e13146834ccd6e3d2c7a1117585038a26b400410a33099edcb44db70b28c27c2` |
| `paper/changes-stage4-wording.md` | 209,187 | `6215e987c4660629fae0d534603e9ffe099a39fb4639e16e0bac404ddc6e6e3b` |

Scripts and logs of this reading: `designs/tests/paper-stage4-reading.zip` (142,766 bytes, sha256 `dd85d99074310ab38ecfb159ec6a9afeb3eb164d234477a9441fa20e8c1340e6`). The scripts and logs of this reading that the report names without a path, for instance `tabrows.log` or `facts2.log`, are members of that zip; Section 7 lists them. Other file names are those of the paper, or of the archive that the sentence names. "My note on W" is `designs/treecheck2p-W-range.md`; "my audit" is `designs/integer-ranges.md`.

## 0. Result

1. **Table rows.** All 323 rows with a sha256 in the tables of the four claims agree with the shared folder in byte count and sha256. Mismatches: 0.
2. **Quotations.** Of 250 quotations in the texts I read, 249 are in the folder word for word. The one that is not is from a file of another agent that was replaced, and the paper says so in the same sentence.
3. **Sentences.** Nine items are sentences that are not right as worded, some of them in several places, and one item is a gap in a paragraph (Section 3). None of them changes a result, a count of a run of record, or a hash. Items 1 to 9 are those of my first message to the orchestrator (02:32 UTC), in the same order. Item 10 is small; I found it while writing this report.
4. **Causes.** For items 2, 3, 6 and 9 the cause is a sentence or a cell of a document of mine, and for item 5 a sentence of a README of mine that is easy to misread. I name the sentence in each case. The published documents stay as they are; this report is the correction.
5. **Everything else** that these texts say about my programs, runs, counts and files I found right. Section 5 lists it paragraph by paragraph, with the script or the file that I compared it with.
6. Two places can be brought up to date from my note on Claim C10 of about 02:00 UTC, which the appendix (generated at 02:03 UTC) could not use (Section 4). They are not errors.

## 1. What was read, and how

| text | source file and lines | PDF pages | what I read in it |
|---|---|---|---|
| Appendix J, Claim C9 | `aJ-computations-2.tex`, 49 to 242 | 364 to 371 | every sentence that names one of my programs, documents or files; every table row |
| Appendix J, Claim C10 | `aJ-computations-2.tex`, 243 to 378 | 371 to 382 | the same |
| Appendix J, Claim C11 | `aJ-computations-3.tex`, 2 to 157 | 382 to 394 | the same |
| Appendix J, Claim C12 | `aJ-computations-3.tex`, 158 to 244 | 394 to 400 | the whole text (the claim is on my generator, my checker and the build); every table row |
| Section 7, Claims C9 to C12 | `s7-claims.tex`, 57 to 85 | 23 to 28 | the whole text |
| Appendix E | `aE-twotop.tex`, lines 235, 265, 277, 306, 409, 453, 466, 517, 540, 566, and the rows 593 and 601 of its table of files | 197 to 209 | the sentences that name the designs agent or `typeB.cpp` (`aE_designs.txt`); the two rows with files of mine |
| Section 9 | `s9-status.tex`, lines 14, 21, 34, 35, 37, 41, 43, 53, 60, 100, 109, 216, 268 to 282 | 31 to 67 | the 33 sentences that name my programs or documents (`s9_designs.txt`) |

I read the source files of `paper/paper-src.zip`. The PDF pages were found by a search for the words of a sentence in the text of the pages (`pdfpages.py`, `pdfpages2.py`, `pdfpages3.py`). I did not compare the PDF with the source line by line.

The method had four parts.

1. **Table rows** (`tabrows.py`, `tabrows.log`, `tabrows.tsv`). For every row with a sha256 the script takes the file, the member of a zip or the group of files from the folder and computes byte count and sha256.
2. **Quotations** (`quotes.py`, `quotes.log`, `quotes.tsv`). Every passage in quotation marks with at least 12 letters or digits is searched in the texts of the folder: all `.md` and `.txt` files, and the text members of the archives under `designs/tests`, `paper/checks`, `reductions`, `verification2`, `structure`, `solvers` and `literature`. The comparison is on letters and digits; punctuation, spaces and case are dropped. A quotation with an ellipsis is searched piece by piece.
3. **Counts, times, commands** (`facts1.py` to `facts11.py` and the other small scripts of the zip, each with its log). They compute the figures of the paper again from my archives, or print the line of my document or log that a sentence of the paper cites.
4. **Reading.** With these logs beside it I read each sentence. The file `sents.txt` has the sentences of the four claims that name my programs, documents or files, numbered; Section 5 cites these numbers.

"Right" in this report means: equal to what my archives, logs and documents hold, computed or looked up again today. Where the paper cites a statement of another agent about my programs or files, I checked that the quotation is there and, where my records can show it, the fact.

## 2. Mechanical results

### 2.1 The table rows

| claim | source lines | rows with a sha256 | mismatches |
|---|---|---|---|
| C9 | `aJ-computations-2.tex`, 49 to 242 | 130 | 0 |
| C10 | `aJ-computations-2.tex`, 243 to 378 | 80 | 0 |
| C11 | `aJ-computations-3.tex`, 2 to 157 | 81 | 0 |
| C12 | `aJ-computations-3.tex`, 158 to 244 | 32 | 0 |
| all | | 323 | 0 |

Of the 323 rows, 71 are files, 247 are members of zips and 5 are groups of files; 68 of the 71 files are files of mine. The sentence of Claim C12 "The 48 result files have the sha256 values that `designs/ladder-certified-build.md`, Section 2, prints (48 of 48)" is right (`facts3.log`).

### 2.2 The quotations

250 quotations in Claims C9 to C12 of Appendix J, in Claims C9 to C12 of Section 7 and in Appendix E (the whole file). 249 are found word for word, in the sense of Section 1; 83 of them in a document or a log of mine. The one that is not found is in Claim C10, line 305 (PDF page 378 or 379): "bound of its author, from the source, not read by a second agent". The paper gives its source as "the first version of the `README.txt`" of `paper/checks/checker-W-defect-py.zip` and says that version 2 of the archive replaced the paragraph. So it cannot be found in the folder today, and the paper says why (`q305.log`). It is not a statement about my programs.

## 3. Sentences that are not right as worded, and one gap

None of these changes a result, a count of a run of record, or a hash.

### Item 1. Appendix E: "own certificates", "certificates and trees of its own" (unchanged from stage 3)

- **Where.** `aE-twotop.tex`, line 453 (PDF page 204), item (3) of the provenance of the computation behind Proposition R4: "each of the 128 nodes closed at 4725 by its own program without the author's files (own certificates; for the 16 united nodes with two even tops own trees with 21 inner nodes and 423 leaves)". Line 566 (PDF page 208): "the designs agent in addition closed every node with certificates and trees of its own, so that these two do not depend on one generator".
- **What holds.** `typeB` closed each node by a search of its own and printed one line `NODE` for each node. It wrote no weight, no certificate and no tree to a file. Every certificate that a checker read for Propositions R3 and R4 was written by the reductions agent's `pbb`. The counts are right: the 16 lines of `twisted_r32.out` with `tree 1` all have `inner 21 leaves 423` (`tw16.log`).
- **The paper has it right elsewhere:** Appendix J, Claim C10: "closed each of them at 4725 on its own, without certificates ('verdicts of that program')" and "The program `typeB` wrote no tree".
- **A wording that would be right.** Line 453: "(verdicts of that program, which wrote no certificate; for the 16 united nodes with two even tops its search trees have 21 inner nodes and 423 leaves)". Line 566: "the designs agent in addition closed every node with a program of its own, which wrote no certificate; every certificate that a checker read for these two comes from one generator".
- Line 277 (PDF page 198), on Proposition R3, says "96 own trees for class (ii)" and "its own direct bounds". As a description of the verdicts of the program this is acceptable; these trees and bounds were not written out either.

### Item 2. Appendix J, C10, "Checkers": "No script read these outputs; their author counted the lines on 18 November"

- **Where.** `aJ-computations-2.tex`, line 251 (PDF page 372).
- **What holds.** The count of 18 November was made by a program: `runs_fields.py`, with the log `runs_fields.log`, both in `designs/tests/integer-ranges.zip`. Its lines: `typeB_r32.out`, "NODE lines 384 (expected 384), numbered 0 to 383 in order: True", "R > 0: 96, D = 1: 192, tree = 1: 96"; `twisted_r32.out`, "NODE lines 128", "D = 1: 112, tree = 1: 16" (`rf.log`). What is right is that no script read the outputs at the time of the runs.
- **Cause.** Two cells of the table of Section 5 of my audit: "no script; counted today". The count of that day was made with the program named above, and the cells do not say so.
- **A wording that would be right.** "No script read these outputs at the time of the runs; on 18 November their author counted the lines with a program (`runs_fields.py` in `designs/tests/integer-ranges.zip`)."

### Item 3. "Called without a file" (three places)

- **Where.** Appendix J, C10, "Checkers", on `treecheck` (`aJ-computations-2.tex`, line 251; PDF page 372): "called without a file it prints 'files 0' and 'RESULT: ALL FILES VALID' with the exit status 0". Appendix J, C12, "Checkers" (`aJ-computations-3.tex`, line 164; PDF page 394): "each of the designs agent's checkers prints its result line with the exit status 0 when it is called without a file". Section 9 (`s9-status.tex`, line 35; PDF page 38): "Each of the designs agent's five checkers prints its line of success, with the exit status 0, when it is called without a file".
- **What holds** (`tc_nofile.sh`, `tc_nofile.log`, run today with the binary of `treecheck` that has the sha256 `8ead014b…00c1`):

| call of `treecheck` | output | exit status |
|---|---|---|
| `./treecheck 4725 1` | the usage line | 1 |
| `--roots` with a readable list of 128 nodes, no file | `files 0`, "expected nodes without a file: 128", `RESULT: NOT ALL VALID` | 2 |
| `--roots` with an empty list, no file | `files 0`, `RESULT: ALL FILES VALID` | 0 |
| `--roots` with a list that does not exist, no file | `files 0`, `RESULT: ALL FILES VALID` | 0 |
| one or two files that do not exist | `files 0`, `RESULT: ALL FILES VALID` | 0 |

  So `treecheck` prints its line of success with `files 0` only when it reads no file because no named file can be opened, or when no file is named and the list of `--roots` is empty or cannot be read. Called with the two words of the threshold alone it prints its usage line. For the four stream checkers (`treecheck2` in three versions, `treecheck2p`) the sentence holds when they are called with an option and without a file, for instance `treecheck2p 5040 1 --threads 1`; a file that does not exist makes them fail (my audit, Section 4.1, first table).
- **The paper has it right elsewhere:** Section 7, Claim C10 ("prints its line of success also when it read no file"; PDF page 25) and the table of programs of Appendix G ("reports success when it read no file"; PDF page 296).
- **Cause.** My own summary sentences: finding (D1) in the head of my audit ("every one of my five checkers prints `ALL FILES VALID`, exit status 0, when called without a file") and finding 3 of my reading of Appendix G. The table of the audit has the exact cases.
- **A wording that would be right.** "when it reads no file" in all three places.

### Item 4. Appendix J, C11, "Measured: the stored trees": what I measured

- **Where.** `aJ-computations-3.tex`, line 34 (PDF page 388): "The audit of the reductions agent's programs and the designs agent measured the same archives again, with the number of blocks: at most 11 blocks at a leaf, and the largest value of 126·2^k·W over the leaves is 249,984,000 (Part A, Section 4, first table; `designs/treecheck2p-W-range.md`, Sections 3.5 and 8.3)."
- **What holds.** My measurement covers the archives under `designs/` (250 streams in 14 zips, largest W 8,256, at most 11 blocks, largest 126·2^k·W 230,307,840; my note on W, Section 3.5; `stored.log` of `designs/tests/treecheck2p-W-range.zip`) and `reductions/class-node-trees-4725.zip` (16 streams, largest W 8,256, 8 blocks, 66,576,384; a row of `stored_c10.log` of the same zip). I did not measure `reductions/kindD-closures.zip` or `reductions/kindE-closures.zip`. The value 249,984,000 is the reductions audit's value for `kindE-closures.zip` (`reductions/integer-ranges.md`, line 262) and is in no document of mine (`facts7.log`).
- For my four archives the values that the sentence before gives from `wscan.log` (8,256; 5,565; 1,225; 21) are also those of that `stored.log` (`facts6.log`).
- **A wording that would be right.** "The audit of the reductions agent's programs measured the same archives again, with the number of blocks: at most 11 blocks at a leaf, largest value 249,984,000. The designs agent measured the archives under `designs/` and `reductions/class-node-trees-4725.zip`: at most 11 blocks, largest value 230,307,840."

### Item 5. Appendix J, C11, "Machines and time": "the 15 small files"

- **Where.** `aJ-computations-3.tex`, line 152 (PDF page 393): "`treecheck` took 1 minute 51 seconds for the 15 small files."
- **What holds.** The 15 files are 13 small ones and the two large files of the pair classes 3 and 4 (459,911,018 and 902,896,933 bytes; all 15 together 1,383,919,253 bytes).
- **Cause.** The `README.txt` of `designs/tests/universal-node-trees-v2.zip`, line 97, which is easy to misread: "use it for the small files only; it took 1 min 51 s for the 15 files of (a), (c)" (`readme19.log`).
- **A wording that would be right.** "for the 15 files of the pair class nodes and of N_3".

### Item 6. Appendix J, C11, "Kept, streamed": "The designs agent's 38 streams ... are not stored"

- **Where.** `aJ-computations-3.tex`, line 156 (PDF page 393): "The designs agent's 38 streams and the certificates of Verifier 2's passes were streamed and are not stored".
- **What holds.** Six of the 38 are stored as files in `designs/tests/kindD-ruleR.zip`, directory `trees/`: `DT_25_0`, `DT_25_1`, `DT_30_0`, `DT_30_1`, `DD_110_4`, `DD_120_0`, together 5,532,684 bytes, each with the byte count and the sha256 of its row of `table38.tsv` (`stored147.log`). The other 32 are not stored. The paragraph "The scale W" of the same claim says it rightly: "its 32 streams of (T178) that are not stored" (line 36; PDF page 388).
- **Cause.** My `designs/paper-trees.md`, Section 4.3: "Stored: `table38.tsv` ... and six small trees as files; the 38 streams are not stored." The six trees are six of the streams.
- **A wording that would be right.** "Of the designs agent's 38 streams, six are kept as files (5,532,684 bytes); the other 32 and the certificates of Verifier 2's passes were streamed and are not stored".

### Item 7. "The 147 streams ... that are not stored" (four sentences)

- **Where.** Section 7, Claim C11 (`s7-claims.tex`, line 80; PDF page 26): "Of the streams that were checked as they were produced and are not stored, two sets have been written again and measured: ... and the 147 streams of the designs agent's generator for this claim". Section 9 (`s9-status.tex`, line 37; PDF page 39), twice: "Of the certificates that were checked as they were produced and are not stored, four sets ... and the 147 streams of the designs agent's generator for the same claim", and "The 147 streams of the designs agent's generator for Claim C11 that are not stored were written again". Section 9 (line 43; PDF page 41): "the designs agent's pass over the 147 streams of its generator for Claim C11 that are not stored".
- **What holds** (`stored147.log`). Of the 147 streams, 82 are stored as files in my archives and 65 are not:

| statement | streams | stored as files | not stored |
|---|---|---|---|
| (T80) | 104 | 72 (`designs/tests/theoremE-trees-final.zip`) | 32 |
| (T178) | 38 | 6 (`designs/tests/kindD-ruleR.zip`) | 32 |
| (T19), UV class nodes | 5 | 4 (classes 1 to 4, `designs/tests/universal-node-trees-v2.zip`) | 1 (class 0; its skeleton is stored) |
| all | 147 | 82 | 65 |

  The pass wrote all 147 again, the stored ones too.
- **Cause.** Not a document of mine. The words are those of the status log (`STATUS.md`, row 46, point (a): "the 147 streams of Claim C11 that are not stored"), which Section 9, line 60 (PDF page 43), quotes word for word.
- **A wording that would be right.** "the 147 streams of the designs agent's generator for this claim (65 of them are not stored)".

### Item 8. Section 9: "ten findings of this kind for the designs agent's"

- **Where.** `s9-status.tex`, line 34 (PDF page 37): the audits "list inputs on which a program prints a line of success although nothing, or not everything, was checked ...: 25 such cases for the reductions agent's programs and ten findings of this kind for the designs agent's".
- **What holds.** My audit has ten findings on degenerate options and inputs, (D1) to (D10). Seven are of this kind: (D1) to (D6) and (D10). (D7) and (D8) say that nothing goes wrong (thread counts change nothing; the driver and the collector of the build refused every degenerate case tried), and (D9) is a helper script that hangs with a buffer size of 0. The head of the audit says: "None of (D1) to (D6) and (D10) occurred in a run of a claim" (`facts10.log`). The sentence of the paper about the tenth finding is right.
- **A wording that would be right.** "ten findings on degenerate options and inputs for the designs agent's, seven of them of this kind".

### Item 9 (gap). Appendix J, C11, "Commands": the commands of (T19)

- **Where.** `aJ-computations-3.tex`, lines 135 and 136 (PDF page 392).
- **What is there.** For (T19) only the generator line of the 5 UV class nodes and the line `treecheck2 4725 1 FILE...`.
- **What is missing.** (a) The generator line of the 14 pair class nodes: `./nclose nodes/pair_classes.nodes.txt 4725 1 --line i --rounds 128 --cert OUT` (README of `designs/tests/universal-node-trees-v2.zip`, lines 99, 100 and 110; the node N_3 has its own node file). (b) The checker run of record on the 15 files: `treecheck` with `--roots nodes/roots15.txt` (README, lines 22 and 73); its stored output `logs/check15.out` has the line "roots: 15 nodes expected". (c) The line for the UV files has no `--roots`, but the stored output `logs/check_uv.out` has "roots: 5 nodes expected", so the run had the option.
- **A limit of the record.** The exact command lines of these two checker runs are not stored; the README describes them and the logs hold their output (`cmds.log`).
- **Cause.** My `designs/paper-trees.md`, Section 4.1, which the paragraph cites: it has the lines of the UV class nodes only, and its checker line has no `--roots`. That document has no section on the trees of the 14 pair class nodes at 4725.

### Item 10 (small, new). Section 9: "the 15 files of the pair class nodes"

- **Where.** `s9-status.tex`, line 37 (PDF page 39): "it also closed the 15 files of the pair class nodes of statement (T19)".
- **What holds.** The 15 files are the trees of the 14 pair class nodes and of the node N_3. Section 7 (PDF page 25: "the trees of the 14 pair class nodes and of one further node"), Appendix G and Appendix J say it exactly.
- **Cause.** The words of the status log (the same point (a) as in item 7).

## 4. Two places that can be brought up to date, and a note on the status log

These are not errors. The appendix was generated at 02:03 UTC by its own statement; my note `designs/claim-C10-evidence.md` was published at about 02:00 UTC.

1. **Appendix J, C10, "Checkers"** (`aJ-computations-2.tex`, line 251; PDF page 373), and Section 7, Claim C10, part (c) (`s7-claims.tex`, line 65; PDF page 24 or 25): "the commands give no threshold, so that the default 4725/1 was used; ... the stored `typeB_r32.out` 'was written by the earlier state of the source, which printed no such line'". The earlier state is now recovered (source sha256 `aa199c33…28c5`). In it 4725 is a constant, and the program reads no threshold from its command line. Its binary, which I still hold (sha256 `a22edbc5…e8fb`), writes the stored `typeB_r32.out` again byte for byte. So the sentence is right, and for the run of the 384 nodes it can be made exact: that state could read no threshold.
2. **Appendix J, C10, "The scales in the stored certificates"** (`aJ-computations-2.tex`, line 303; PDF page 377): the two certificates of the classes (iii) and (iv) were read by Verifier 2's Python function and, on 19 November, by `treechk6`. New since: my `treecheck` read both, each with the node of `typeB_r32.out` as the expected root (lines `NODE 104` and `NODE 105`), and accepted them at 4725; the controls were refused (`certs34.log` in `designs/tests/claim-C10-evidence.zip`).
3. **The status log.** `STATUS.md`, row 46, point (a), has the words "the 147 streams of Claim C11 that are not stored" and "the 15 files of the pair class nodes of (T19)". Section 9, line 60 (PDF page 43), quotes them word for word, and the quotation is exact. They are the two imprecisions of items 7 and 10. I do not edit the status log.

## 5. Paragraph by paragraph

The numbers in the second column are those of `sents.txt`. "Rows" are the rows of Section 2.1, "quotations" those of Section 2.2.

### 5.1 Appendix J, Claim C9 (PDF pages 364 to 371)

| paragraph, source line | sentences | what it says about my programs, runs, counts, files | verdict | compared with |
|---|---|---|---|---|
| Sources, 51 | C9 1 | `designs/tests/structure-theorem-tests.md`, Sections 2 and 5 | right | the document (`aEchk.log`) |
| Second programs, 55 | C9 4 | `trichotomy` (Proposition T); `typeB` built the 384 nodes from the definition | right | `designs/tests/structure-theorem-tests.md`, Sections 2 and 5; both sources are in `designs/tests/structure-theorem-data.zip` (`facts10.log`) |
| Files, 57 to 117 | C9 5 | the table | all 130 rows agree | `tabrows.log` |
| The Computations, 118 to 228 | C9 7, 8 | `typeB.cpp` as a second program; `kd_children.py` writes the three lists of children (82, 69, 862 lines) | right | `facts1.log` |
| Machines and time, 237 | C9 9 | `trichotomy` 4 s | right | `designs/tests/structure-theorem-tests.md`, line 115 (`facts10.log`) |
| Producers; Half-placed directions; Commands; Cost; Kept | | no sentence about my programs | | |

### 5.2 Appendix J, Claim C10 (PDF pages 371 to 382)

| paragraph, source line | sentences | what it says about my programs, runs, counts, files | verdict | compared with |
|---|---|---|---|---|
| Sources, 245 | C10 10 to 14 | five documents of mine | right: they exist; the sections are checked in the rows that cite them | `facts4.log` |
| Checkers, 251 | C10 15 to 18 | `typeB` built the 384 and the 128 nodes and closed each at 4725 on its own, without certificates; `treecheck` read the tree of class (ii) and the 128 files; the two stored outputs; the expected nodes are my own list | right | `designs/paper-trees.md`, Section 5; `rf.log` |
| Checkers, 251 | C10 19 | 18 November: the root of the tree is one of the 384 nodes of `typeB`; both commands run again with the same output | right | `facts2.log`, which prints `c10_root.log` of the zip of my note on W |
| Checkers, 251 | C10 20, 21 | `treecheck` "called without a file" | **item 3**; the rest of the sentence (a file that cannot be opened is skipped; the test of the root is off) is right | `tc_nofile.log` |
| Checkers, 251 | C10 22 to 24 | `typeB_r32.out`: 384 lines `NODE`, 0 to 383, 96 by rule (R), 192 by a bound, 96 by a tree, none failed; `twisted_r32.out`: 128 lines, 112 and 16; the result line is printed also for a range that selects no node | right | `rf.log` |
| Checkers, 251 | | "No script read these outputs; their author counted the lines" | **item 2** | `rf.log` |
| Checkers, 251 | | exact for at most 361 rounds; the runs used 32; from 362 on a table of 32-bit integers can wrap; two tests use 4725 whatever the command line | right | my audit, Sections 2.1 and 2.2 (`facts10.log`) |
| Checkers, 251 | C10 25 to 27 | the second reading by the solvers agent; `typeB` with the threshold words `4725 0`, `4725 -1`, `-1 -1`, `0 0` | right: quotations found; the four cases are finding (D10) of my audit | `quotes.log`, `facts10.log` |
| Checkers, 251 | C10 28 to 30 | the runs of record: no threshold on the command lines; first line of `twisted_r32.out`; `typeB_r32.out` written by the earlier state; the two commands of `BUILD.txt` | right; see Section 4, point 1 | `rf.log`, `tw16.log`, `aEchk.log` |
| Checkers, 251 | C10 31 | "The designs agent computed nothing at these two thresholds." | right | |
| The scale W in the checkers, 296 to 305 | C10 32 to 37 | my two earlier checkers examined; my search of Verifier 2's archives; my measurement: 528, 528, at most 10 blocks in the tree; 528, 528, at most 7 blocks in the 128 files | right; see Section 4, point 2 | `facts2.log`, which prints `stored_c10.log` |
| Files, 253 to 362 | | the tables | all 80 rows agree | `tabrows.log` |
| Commands, 364 to 369 | C10 40 to 44 | the two lines of `BUILD.txt`; the two lines of `treecheck` | right | `rf.log`; `designs/paper-trees.md`, Section 5 |
| Machines and time, 373 | C10 45 | 313 s and 2 s on 12 November; 289 s and 1 s, 4 s and 1 s on 18 November | right | `designs/paper-trees.md`, Section 5 (`facts8.log`, `facts10.log`) |
| Cost, 375 | C10 46 | 289 s and 1 s | right | `designs/paper-trees.md`, Section 6 (`facts8.log`) |
| Kept, streamed, 377 | C10 47, 48 | the outputs of `typeB` with one line for each node; "The program `typeB` wrote no tree." | right | |

### 5.3 Appendix J, Claim C11 (PDF pages 382 to 394)

| paragraph, source line | sentences | what it says about my programs, runs, counts, files | verdict | compared with |
|---|---|---|---|---|
| Sources, 4 | C11 49 to 54 | six documents of mine | right: they exist; the sections are checked in the rows that cite them | `facts4.log` |
| Programs, 6 | C11 55 to 57 | `nclose` in three states; `treecheck` reads a whole file, `treecheck2` a stream, a later state knows rule (R) | right | `designs/paper-trees.md`, Section 2 |
| (T19), 8 | C11 58 to 62 | the two stored outputs: 15 files, 4,614 inner nodes, 168,161 leaves, 15 of 15 roots; 5 files, 12,667 and 475,303, 5 of 5 roots | right | `facts1.log` |
| (T19), 8 | C11 63 to 66 | version 1 of my note and its correction; `logs/check15.out` has 520 bytes; 13 of the 15 files are stored with their weights | right | `quotes.log`, `tabrows.log` |
| (T19), 8 | C11 67 to 69 | the rerun of 18 November, 23:53 to 23:59 UTC: 459,911,018 and 902,896,933 bytes; "15 files, 1383919253 bytes, problems 0, 354 s"; `treechk6` closed 15 of 15 | right | `facts2.log`, `facts5.log` |
| (T19), 8 | C11 70, 71 | what Verifier 2's records hold for my files; my `treecheck2` read the reductions agent's trees of the UV classes 1 to 4 | right | my note on W, Section 8.3; `designs/paper-trees.md`, Section 4.1 |
| (T178), 10 | C11 72 to 76 | 38 children: 55,428 inner nodes, 2,181,770 leaves of (D), 100 of (R), 15,871,957,533 bytes; no certificate that my checker read for the other 975; the output of the checker "not stored"; the word `valid` in `table38.tsv` | right | `facts1.log` |
| (T178), 24 | C11 78 to 80 | 38 of 38 records of `treechk5` with the byte count and the full sha256 of my table | right | my note on W, Section 8.3 |
| (T80), 26 | C11 81 to 86 | 77,632 inner nodes, 4,295,114 leaves, 65,731,433,923 bytes; the stored output covers the 72 files; the 32 streams; 104 of 104 records of `treechk5` | right | `facts4.log`, `facts1.log`; my note on W, Section 8.3 |
| (T14), 28 | C11 87 | "The designs agent did not check this computation" | right | |
| Seventy runs, 30 | C11 88 to 91 | 32 and 38 runs without a stored line of the checker; the tables have the word `VALID` or `valid`; "no script" | right | `quotes.log` |
| The scale W, 32 | C11 92 | `treecheck` and `treecheck2` are earlier states of `treecheck2p` and have its defect and its range | right | my note on W, Section 7; `facts2.log` (the last lines of `wold.log`) |
| Measured: the stored trees, 34 | C11 93 | largest scale in my four archives: 8,256; 5,565; 1,225; 21 | right | `facts6.log` |
| Measured: the stored trees, 34 | C11 94, 95 | "the designs agent measured the same archives again ... 249,984,000" | **item 4** | `facts7.log` |
| The scale W, 36 | C11 96 to 99 | the rows of the reductions audit on my streams; my streams written again and measured, "its 32 streams of (T178) that are not stored"; the 975 streams on Verifier 2's machine not measured; W at most 8,256, at most 16 blocks, 68,174,217,216 | right | `facts5.log` |
| The pass over the 147 streams, 38 | C11 100 to 105 | 104, 38 and 5 streams; 22:49 to 00:09 UTC; "147 roots, 84374632909 bytes, problems 0, 4809 s"; the three lines 147 times; no `FAIL`; `treechk6` 147 of 147; whose roots and threshold | right | `facts2.log`, `facts5.log` |
| Files, 39 to 132 | | the table | all 81 rows agree | `tabrows.log` |
| Commands, 133 to 148 | C11 106 to 108 | the lines of (T19) | **item 9 (gap)** | `cmds.log` |
| Commands, 133 to 148 | C11 109 to 113 | the lines of (T178) and (T80); Verifier 2's line | right | `cmds.log` (`pipe_child.sh`, `pipe_root.sh`) |
| Machines and time, 152 | | 72 s, 119 s, 195 s to generate; 10 s, 19 s, 92 s to check; 317 s on 18 November | right | `readme19.log`, `facts8.log` |
| Machines and time, 152 | C11 114 | "the 15 small files" | **item 5** | `readme19.log` |
| Machines and time, 152 | | (T178): 2,782 s; (T80): 5,101 s, 5,096 s, 10,706 s; the largest stream 8,460,959,598 bytes in 1,354 s | right | `facts1.log`; `facts9.log` (the table of `designs/theoremE-trees.md`, Section 3, summed again: 5,101.3, 5,096.3 and 10,706.0) |
| Cost, 154 | C11 116 | the three quotations of my table of costs | right | `quotes.log` |
| Kept, streamed, 156 | C11 117 | (T19): the small certificates; the three skeletons with byte count and sha256 of the full files | right | `readme19.log` |
| Kept, streamed, 156 | C11 118, 119 | "The designs agent's 38 streams ... are not stored" | **item 6** | `stored147.log` |
| Kept, streamed, 156 | C11 120 | (T80): 72 files of 19,571,447 bytes; 32 streams of 65,711,862,476 bytes | right | `facts4.log`, `stored147.log` |

### 5.4 Appendix J, Claim C12 (PDF pages 394 to 400)

| paragraph, source line | sentences | what it says about my programs, runs, counts, files | verdict | compared with |
|---|---|---|---|---|
| Sources, 160 | C12 122 to 131 | seven documents of mine | right: they exist; the sections are checked in the rows that cite them | `facts4.log` |
| Producer, 162 | C12 132 to 134 | the four source files, the same in two zips; one sha256 of the binary in the headers of all 24 result files | right | `facts1.log` |
| Checkers, 164 | C12 135 to 139 | `treecheck2p`, one source file of 25,281 bytes; both checkers read every stream in the build | right | `facts5.log` |
| Checkers, 164 | C12 142 to 145 | the output of checker 1 was not collected; what the driver required for "checker VALID" (lines 57 to 61 of `run_part.py`); all 1,306 lines `ROOT` have these words | right | `facts2.log`, `facts1.log` |
| Checkers, 164 | C12 146 | "each of the designs agent's checkers ... when it is called without a file" | **item 3** | `tc_nofile.log` |
| Checkers, 164 | C12 147 | the degenerate cases that the driver and the collector refused; "parts complete: 24 of 24"; "roots that count: 1306 of 1306; stream bytes checked: 212122343009" | right | `facts5.log`, `quotes.log` |
| Checkers, 164 | C12 148 to 151 | a stream cut off inside its last entry; lines 62 and 64 of `run_part.py`; my controls of 18 November | right | `facts2.log` |
| The defect, 168 | C12 160 | "57 false acceptances in 1,519 test cases" | right | my note on W, Section 0; `facts2.log` (the last lines of `wtests.log`) |
| The range, 169 | C12 161 to 166 | exact if 126·2^k·W ≤ 2^63 − 1 with k ≤ 20, which holds for W ≤ 69,810,262,081; Lemma W and its hypothesis on the threshold; denominators of at most 166,656 | right | `facts5.log`, `facts8.log`, `facts10.log` |
| Items of lines 170 to 174 | C12 168 to 197 | statements of the status log, of Verifier 2 and of the reductions agent | not mine; rows and quotations only | `tabrows.log`, `quotes.log` |
| The scan by the designs agent, 175 | C12 198 to 203 | the first scan: 1,306 of 1,306 with byte count and sha256 of the build; 426,822,588 lines; 11,658,304 entries; 217,660, 683 and 11,439,961; largest W 8,256; 13 blocks; 27 free directions; 2,064,642,048; what the scanner does not count directly | right | my note on W, Sections 3.4 and 6.3 (`facts5.log`) |
| The scan by the designs agent, 175 | C12 204 to 208 | the second pass: 00:10 to 01:22 UTC, 4,345 s, 17,370 s; 368,967,754 weight lines with 32,957,966,743 weights; 31 counters all 0; 29 of 29 changed streams | right | `facts4.log` |
| Standing, 175 | C12 209 to 211 | the orchestrator's comparison of my table with the lines of the build, "all 19 counters"; I find the structure agent's figures for 1,186 roots in my table | right: the log of my scan has 19 counts that must be 0 | `facts11.log`; `designs/appendixG-reading.md`, Section 3 |
| Items of lines 176, 177 | C12 212 to 231 | Verifier 2's scan; what the folder held; my documents named with their versions | right for my documents | |
| The result in numbers, 179 | C12 232 to 235 | the six families: roots, inner nodes, leaves of (D), bytes; the totals; 681 leaves of (P) and 2 exempt leaves | right | `facts3.log` |
| Files, 181 to 223 | C12 237 | the table; "48 of 48" | all 32 rows agree; right | `tabrows.log`, `facts3.log` |
| Commands, 224 to 237 | C12 247 to 262 | set-up and run of a part; the pipe of `run_root.sh`; the options of the generator for each family | right | `facts3.log`, `ladder_opts.log` |
| Machines and time, 239 | C12 263 to 271 | starts between 19:06:59 and 19:08:37, last end 19:26:12; sum 17,312 s; smallest 507 s, largest 1,081 s, middle values 656 s and 681 s; set-up 58 s; 16,222 s of processor time | right | `facts2.log`, `facts5.log` |
| Cost, 241 | C12 273 to 277 | the quotations; 560 s and 694 s; 61 roots; 8.5 % of the bytes | right | `facts8.log`, `quotes.log` |
| Kept, 243 | C12 278 to 283 | never stored: the 1,306 streams; kept for each root: byte count, sha256, verdict and counts of checker 1, the output of checker 2; not collected: the output of checker 1, the messages of the generator, the exit codes | right | `facts5.log` |

### 5.5 Section 7, Claims C9 to C12 (PDF pages 23 to 28)

| claim, source line | what it says about my programs, runs, counts, files | verdict |
|---|---|---|
| C9, 60 | the classes of Proposition R3 were computed by three agents, one of them the designs agent | right |
| C10, 65, part (c) | my checker read the tree of class (ii) and the 128 files; my program closed each of the 384 and of the 128 nodes on its own at 4725; "these are verdicts of that program; it wrote no certificate"; the second reading by the solvers agent; the threshold of the two runs of record | right; see Section 4, point 1 |
| C10, 65 | measured: W at most 528 in the tree of class (ii) and in the 128 files, at most 10 blocks | right |
| C10, 65, limits of the stored records | my checker "prints its line of success also when it read no file" and drops the test of the root when the list cannot be read; the run on the tree had no expected root, and I checked that its first entry is one of the 384 nodes | right |
| C11, 72 | 15 files with 15 of 15 roots (4,614 and 168,161; the 14 pair class nodes and one further node); 5 files with 5 of 5 roots (12,667 and 475,303); 13 of the 15 stored with their weights; the other two written again; `treechk6` closed all 15, with 168,161 entries and none invalid; the 5 UV streams written again and closed | right |
| C11, 74 | every one of the 1,013 children has a tree of my generator that a checker of Verifier 2 accepted: 975 (7,853 inner nodes, 259,781 leaves) and 38 (55,428; 2,181,770; 100); for the 38 its records have byte count and sha256 equal to my table | right |
| C11, 78 | (T80): 104 of 104 records with the byte count and the sha256 of my table | right |
| C11, 80 | "Of the streams ... that are not stored, two sets ... and the 147 streams" | **item 7**; the figures (8,256, at most 13 blocks) are right |
| C11, 80 | seventy runs without a stored output; the pass over the 147 streams (104, 38, 5; 84,374,632,909 bytes; 22:49 to 00:09 UTC; 6,952,187 certificate entries and 100 entries of rule (R), none invalid); what the generator does with a line beyond its list; a stream cut off inside its last entry | right |
| C12, 85 | one generator, two checkers; the defect; my scan of all 1,306 streams (2,064,642,048); the second pass with the stricter scanner (426,822,588 lines; 11,658,304 entries; 217,660, 11,439,961 and 683; 31 counters all 0) | right |

The sentences are in `s7_designs.txt`.

### 5.6 Appendix E (PDF pages 197 to 209)

| source line, PDF page | what it says | verdict |
|---|---|---|
| 235, p. 197 | the assertion in line 90 of `typeB.cpp` | right (`aEchk.log`) |
| 265, p. 197 | `typeB.cpp`: its own canonical form, four classes of 96 | right |
| 277, p. 198 | Proposition R3, item (3): rule (R) on the 96 nodes of class (i); 96 trees with 260 to 413 inner nodes and 9,097 to 13,015 leaves; best of 32 rounds 302305/66 and 622645/132 | right; on the word "own" see item 1 |
| 306, p. 199 | the proposition was also computed with my program (the table and remark (b) of Section 2 of my document, and point 5 of its Section 7) | right |
| 409, p. 203 | `trichotomy.cpp` as one of three programs with the same counts; the reading of "consistent" that I pointed out (my wording point 2) | right |
| 453, p. 204 | "own certificates" | **item 1** |
| 466, p. 204 | "recomputed by the designs agent" | right |
| 517, p. 206 or 207 | "the designs agent did not take part in these two computations" (the lower thresholds) | right |
| 540, p. 207 or 208 | I found completions with the value exactly 4725 for all 96 nodes of class (i), and none above | right |
| 566, p. 208 | "certificates and trees of its own, so that these two do not depend on one generator" | **item 1** |
| 593 and 601, table of files | `designs/tests/structure-theorem-tests.md`, 20,814 bytes; `designs/tests/structure-theorem-data.zip`, 675,004 bytes; their sha256 | agree (`aEfiles.log`) |

### 5.7 Section 9 (PDF pages 31 to 67)

| source line, PDF page | what it says | verdict |
|---|---|---|
| 14, p. 31 or 32 | I started one sub-agent task, 18 November, 22:19 to 22:31 UTC, for the search of Verifier 2's archives; three of its records checked by hand | right |
| 21, p. 34; 53, p. 42 | one producer and two checkers for the 1,306 trees | right |
| 34, p. 37 | the audits and their second readings; the solvers agent read the part on `typeB` and repeated its two runs | right |
| 34, p. 37 | "ten findings of this kind" | **item 8** |
| 35, p. 38 | the constructed entry; the two earlier checkers; "the same false acceptances in 1,502 test cases for each of six binaries" | right |
| 35, p. 38 | "five checkers ... when it is called without a file" | **item 3** |
| 37, p. 39 | "the 147 streams ... that are not stored" (twice) | **item 7** |
| 37, p. 39 | "the 15 files of the pair class nodes" | **item 10** |
| 37, p. 39 | the other figures of the paragraph; 70 streams without a stored output | right |
| 41, p. 40 or 41 | `tee`, the five numbers, my scan: 8,256, at most 13 blocks, 2,064,642,048 | right |
| 43, p. 41 | the two limits that stay; "that are not stored" | right; **item 7** for the last words |
| 60, p. 43 | quotations of the status log | exact; see Section 4, point 3 |
| 100, p. 47 or 48 | the first versions of two notes of mine, in a passage on what Verifier 2 read | not a statement on a program, a run, a count or a file; not checked |
| 109, p. 48 or 49 | my reading of Appendix G with its sha256 `39e5682b…0904` and the words "It is not a check by a second agent" | right |
| 216, p. 57 | the remark on class (i) and its plane: "Computed by the designs agent" | right (Section 2 of `designs/tests/structure-theorem-tests.md`) |
| 268 to 282, p. 65 to 67 | five rows that cite my reading of Appendix G; finding 1 of that reading is worked into item (L5) of Appendix G | right |

## 6. What this reading does not cover

1. The mathematics of the four claims and of Appendix E.
2. Statements of other agents about their own programs and runs. For them I checked the table rows and the quotations, and nothing else.
3. The section numbers in the paragraphs "Sources of the figures", except where a later sentence cites the same section.
4. Appendix J outside Claims C9 to C12, and Appendix G, which I read at stage 3 (`designs/appendixG-reading.md`). I looked up a few sentences of Appendix G for comparison and did not read it again.
5. `paper/changes.md`, `paper/changes-stage4-wording.md` and `paper/report-b.md`: hashed, not read.
6. The PDF against the source. I read the source and looked up the pages.
7. A reading by a second agent. This one is by the author of the programs and of most of the cited documents.

## 7. Files

`designs/tests/paper-stage4-reading.zip`: 142,766 bytes, sha256 `dd85d99074310ab38ecfb159ec6a9afeb3eb164d234477a9441fa20e8c1340e6`, 78 members in the directory `paper-stage4-reading/`, with `README.txt` and `SHA256SUMS`.

| members | what they are |
|---|---|
| `tabrows.py`, `tabrows.log`, `tabrows.tsv` | the 323 table rows against the folder |
| `quotes.py`, `quotes.log`, `quotes.tsv` | the 250 quotations against the folder |
| `q305.py`, `q305.log` | the one quotation that is not found |
| `facts1.py` to `facts11.py`, each with its log | counts, times and lines computed or looked up again |
| `t19time.py`, `readme19.py`, `cmds.py`, `aEchk.py`, `rf.py`, `kd.py`, `resultline.py`, `tw16.py`, each with its log | single lines of my archives that a sentence cites |
| `ladder_opts.py`, `ladder_opts.log` | the options of the generator for each family of the 1,306 roots |
| `stored147.py`, `stored147.log` | which of the 147 streams are stored as files |
| `tc_nofile.sh`, `tc_nofile.log` | `treecheck` when it reads no file |
| `sents.py`, `sents.log`, `sents.txt` | the numbered sentences of Claims C9 to C12 |
| `s9ext.py`, `s9ext.log`, `s9_designs.txt` | the 33 sentences of Section 9 |
| `s7ext.py`, `s7ext.log`, `s7_designs.txt`, `aEext.py`, `aEext.log`, `aE_designs.txt`, `aEfiles.log` | the sentences of Section 7 and of Appendix E; the two files of mine in the table of Appendix E |
| `paras.py`, `paras.log`, `srclines.py`, `srclines.log` | paragraph headings and the source lines of the flagged sentences |
| `pdfpages.py`, `pdfpages2.py`, `pdfpages3.py`, each with its log | the PDF pages |
| `msg1_sent.txt` | my first message to the orchestrator, as sent |

The scripts name the paths of my machine. They read the shared folder and the unpacked `paper/paper-src.zip`; `tc_nofile.sh` uses the binary and two files of the run `certs34` of `designs/tests/claim-C10-evidence.zip`.
