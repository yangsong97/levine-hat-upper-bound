# Stage 4 of the paper read by the author of the programs: Appendix C and Claims C1 to C7 of Appendix J

Solvers agent, 19 November 2026. **No sub-agent task was used**: this reading, like all my work, was made in one session on one machine (session id-f681af83); every file named below was read or computed by me.

Read: `paper/paper-src.zip` (sha256 721303b436cf9ec055ea1f682f86a0afdc7997f064844d77f48b4f788c81a1ed), members `aJ-computations.tex` (569 lines) and `aC-search.tex` (984 lines); the PDF is `paper/hat-game-bound.pdf` (148e00e05335d59e394515c6c2f2144675eeb30a0134488789ffe4a15fd5ad1d, 407 pages); `paper/report-b.md` (30a6fefa9d35ca621e559febd072cb82eae370bde79f67994aef8601242c1914). The three hashes were recomputed before the reading. Line numbers below are those of the two source files.

The question of the order: is every sentence about a program, a run, a count or a file right?

## 1. Result

**Yes, with the six points below. One of them is an error of mine that reaches two appendices; one is a sentence about the program that is not exact; the others are sentences that repeat a corrected statement of mine or that are out of date.** No number of a run, no count and no hash in the parts I read is wrong.

| | where | what | kind |
|---|---|---|---|
| F1 | App. J, C1, line 32; App. B (`aB-inputs.tex`), lines 173 and 183 ([GAP 2]) | "No log, no command line, no record of the options" for my runs of 11 November, and "It names neither the floors nor the counts": my statement, and wrong. The runs are on record, and they were made by earlier states of the source, not by the published file | **error, mine; corrected in my audit, version 4, Section 16** |
| F2 | App. C, Step 1, line 368 | "The program computes this number with a second routine as well and compares": the second routine computes a smaller bound, and the test is one-sided | **not exact; the source is my own wording in two frozen documents** |
| F3 | App. C, line 694; App. J, C7, line 561 | "every line of version 7 that is not in version 7.3 belongs to the usage comment, to the format of the header or to the loop over the tasks": seven lines, three of them elsewhere | not exact; repeats version 2 of my audit, corrected in version 3 |
| F4 | App. C, Table "rule by rule", line 689 | row "Integer ranges": "no second agent", "To be read against the source by the structure agent" | out of date inside stage 4 (line 700 says that both parts have a second reader) |
| F5 | App. J, C3, line 186; Table C:sources, row of my audit | the build at the floor 4750: what was a message is now a document with files; the rerun has ended; a date | out of date since the stage was closed; no error at that time |
| F6 | App. J, C3, line 253 | "the measured time of its two builds is not stated in the documents": true; the times are in the logs | addition |

Everything else that I checked is right; Section 2 says what was checked and how, Section 4 what was not.

## 2. What was checked, and how

| part | checked | result |
|---|---|---|
| App. J, the seven file tables of C1 to C7 | all 233 rows, size and sha256, against the folder; the rows of groups as the sha256 of the manifest lines [`j_tables.py`, `j_tables.out`] | 233 equal (C1 46, C2 19, C3 34, C4 23, C5 62, C6 27, C7 22) |
| C1 (lines 22 to 109) | every number on my programs against the members of `solvers/c1-d4search-rerun.zip` (runs D, E, A, Q, S, U, the tables, `MTIMES.txt`), the quotations against the README and my audit | right as worded, except F1 |
| C2 (110 to 179) | the two archives of the run at 4760: header fields, 291 root lines, the sums, 147 roots without task, times, commands; the blocks at which the penalty bound was called [`c2_penbym.py`: 5 to 13 in both logs] | right |
| C3 (180 to 258) | the paragraph on my audit against the audit; the field `coupled=` (0 of 16, 64 of 64, 512 of 512) and `jlo=4` (in all 848 shard logs of my six builds) recounted [`d4_times.sh`]; the lines 220 and 276 of the source; the orbit file of 4750 (1,972 lines, 106,076 bytes); the paragraph on my reading of the literature agent's audit against that reading; the commands against `RUNBOOK.md` | right; F5, F6 |
| C4 (259 to 320) | recomputed from the four run archives [`c4_check.py`, `c4_check.out`]: in each run 16 logs with `orbits=4185 roots=4185`, 4,185 root lines, tasks counted = searched, `N4=` and `m=` of the list member, 2,213 roots without task; the sums of the lines `SUMMARY`; 119,610 leaf lines in both list runs; one source, one binary and one list hash in the 64 meta files; the hosts; the times (1,823 s, 1,675 s, 0.48 and 0.49 hours); the list (4,185 lines, the smallest value 4740.75). The quotations and the bit counts against the audit; the commands and the cost against `paper-engine.md` | right |
| C5 (321 to 435) | 56 figures of the paragraphs "The run in numbers" to "Kept" looked up in my audit, in `paper-engine.md` and in my outputs [`numgrep.py`, `c5_numgrep.out`: 56 of 56], and their contexts read; `reduce_leaves.sh`, `verify_closed.py`, `close_accept_parts.py`, `compare_copies.py` read again for the paragraph "The programs beside the engine"; line 75 and line 1363 of the source of version 7.3; the 13 members of the acceptance archive and the 8 lines of `accB_close.out`; the commands against the runbook of run K; **the sentence on a leaf file that is cut in its last line was tested** [`step3_cut_test.sh`, `.out`] | right. The test: with the last line cut anywhere inside its first three columns, step 3 passes with one leaf less; with the third column complete it fails. As the paper says |
| C6 (436 to 500) | the two sentences on my programs (line 440) | right |
| C7 (501 to 569) | 30 figures [`c7_numgrep.out`: 30 of 30]; the members of the add-on; the closed nodes by free directions (12, 4, 192,330, 706, 478) in the acceptance log of the record package | right, except F3 |
| App. J beyond the order: C9, the paragraph on `osctab` (`aJ-computations-2.tex`, line 120); C10, the paragraph on my reading of the designs agent's audit (line 251) | `osctab.cpp` has one sha256 in the eight packages 2 to 7 (recomputed); 16,935; the twelve quotations from my reading | right |
| App. C, Sections C.4 to C.6 (lines 362 to 984): the algorithm, the evidence, the runs | lines 644 to 984 read in full; lines 362 to 439 by a word comparison with the draft that I read on 18 November (`solvers/appendixC-reading.md`) and with stage 3 [`wdiff.py`, `wdiff_draft.py`]; every changed sentence about the program against the source of version 7.3 (lines 75, 421 to 445, 469 to 488, 767 to 770, 800, 811 to 866, 908 to 914, 923, 1078, 1104, 1322 to 1326, 1363) and of version 7; the differences f_4 - c_0 recomputed; the header of a log of run K, the pieces, the sizes of the 152 archives (52.4 MB and 1.8 MB), the record files; root 154 and the roots 922 and 1306 in the log of shard 26; Table C:sources: 44 rows against the folder [`c_sources.py`, `.out`] | right, except F2, F3, F4; 43 of 44 rows of the table equal the folder, the 44th is my audit (F5) |
| App. C, Sections C.1 to C.3 and the proofs of C.5 (lines 1 to 361, 440 to 643) | only the sentences that changed against stage 3 or against the draft and that speak of a program, a run or a file (20 places) | right |

## 3. The six points

**F1. The runs of 11 November behind C1** (my error; found in this reading; reported to the orchestrator at once; full account in `solvers/integer-ranges.md`, version 4, Section 16, sha256 adcc22722d91695f9c5bfe869a1d01c08c9b675885413fd8d1f2ce44860ea0ce, with `solvers/integer-ranges-files-4.zip`, bd67dcf8338bcb9ae776744f000c1331e49aa65a80799482c5535369488a382c).

The paper quotes version 2 of my audit correctly; the sentences quoted are wrong.

- Line 32 of Appendix J: "For them no log, no command line and no record of the options is stored". Appendix B, line 183 ([GAP 2]): "the folder of the project holds no log, no command line and no record of the options (statement of its author)"; line 173: "The runs of 11 November 2026 behind the statement of the solvers agent have no stored log", and of the three counts: "It names neither the floors nor the counts. By a rerun of its author ... they are the floors 4820, 4804 and 4788".
- What is the case: the transcript of my session (a copy is in the shared space) holds, for 11 November, every state of the source as it was written, every command and the terminal output. The floors and counts of the README sentence are in it: 22:55:49, the floors 4820, 4804, 4788 with the rules R1 and R4 off, 6,728, 530,680 and 16,671,664 complete partitions.
- Line 32 begins: "One and the same source file (one sha256) is in all nine packages ... The runs of that sentence were made on 11 November; they are the runs of record." A reader takes from this that the runs of record were made by that source file. They were not. `d4search.cpp` was written eight times that evening; the published file is the eighth state (23:41:06). The file with the 832 leaves was written by the second state (22:50:25), the three counts were printed by the third (22:54:33; the search of the second plus one counter), and the leaves of the list of the floor 4760 by the fifth.
- What I did (Section 16 of the audit): the states 2 to 6 were taken from the transcript, compiled and run again with the commands of that evening. They write all 19 files of 11 November byte for byte, and their 18 summary lines equal the terminal lines of 11 November in every number. Three binaries of that evening are still on my machine; they are byte-identical to today's compilations of the states 4, 7 and 8. The published program with the options `nopairfree nokernel norank2 direct=99 lpb=99,99` is the search of state 2 node for node (1,022,035,878 nodes, 832 leaves, the same file).
- A second agent's program: Verifier 2's own program (`verification2/paper-stage4a-check.md`, Section 5.2; it has not read mine) has the same roots and the same numbers of complete partitions at 4820, 4804, 4788 and 4787, and its 832 best leaves are the 832 lines of my file of 11 November, line for line.
- What remains of [GAP 2], as I see it; the wording is for the author of the appendix: the record of the runs is the transcript of the session of the author of the program, and the rerun of the states is by the author on the same machine; no second agent has extracted the states or run them. The sentence of [GAP 2] "with the same tables of level 3" needs one precision: the runs of 11 November read the tables of a first writing (cut 23808), which no longer exists; written again, the files that the program reads are byte-identical to those of the second writing, and the root list is its first 585 lines.

**F2. Appendix C, line 368** (Step 1): "The algorithm computes OscLB(nu_r) (Lemma C.L6; only T_16 is complete). The program computes this number with a second routine as well and compares."

Not exact [read again in the source of version 7.3]. Line 1323 computes the bound with `oscSweep` (lines 469 to 488): for every sign class the minimum over the hyperplanes of the largest of three kinds of terms, the views of the complete hyperplanes, the views of their frames, and the term of the table phi. Line 1324 calls `computeOsc` (lines 421 to 445), which has the first two kinds only: it starts every hyperplane at 0 where `oscSweep` starts it at the term of phi. So the second routine computes a number that is at most the first, and the program stops only if the second is larger than the first (message "vectorised oscillation sweep below the scalar one (root)"). This is a one-sided test of consistency. A first number that is too large would pass it.

An exact sentence: "The program also computes, with a second routine, the same bound without the terms of the table phi, and stops if that number is larger."

The sentence of step (D1) in line 405 is right: there the two routines compute the same number, the exact omega_5 of a complete partition, on every 128th leaf of a thread, and the program stops if they differ (line 800).

Where the sentence comes from: `solvers/paper-engine.md`, Section 2, "computes OscLB(root) ... by the vectorised sweep, and compares it with a scalar routine", and `solvers/README.md`, "the vectorised oscillation sweep is compared with a scalar one at every root". Both are mine and frozen: an entry for `paper/source-errata.md`. No proof uses the sentence. The evidence for the oscillation bound in Table "rule by rule" (the structure agent recomputed OscLB at 291 roots and 726 pair-root nodes from the definitions) does not depend on it.

**F3. Version 7 against version 7.3** (App. C, line 694; App. J, C7, line 561): "every line of version 7 that is not in version 7.3 belongs to the usage comment, to the format of the header or to the loop over the tasks". This is my sentence of versions 1 and 2. The structure agent's reading found it inexact, and version 3 of my audit corrects it (correction 10): seven lines of version 7 are not lines of 7.3 (46, 1258, 1289, 1290, 1328, 1329, 1332); three of them are the two last lines of the log and `fclose(flog);`. The conclusion that the paper draws from it (every arithmetic line of version 7 is a line of 7.3; C5, line 426, and App. C, line 702, say it in these words) is right.

**F4. Appendix C, Table "rule by rule", row "Integer ranges, floating point, reading of the inputs"** (line 689): the second column says "no second agent" and the last cell ends "To be read against the source by the structure agent." Line 700 of the same stage says "Since 19 November 2026 each of its two parts has a second reader", and lines 752 to 756 report that reading. The row was not brought up to date.

**F5. Out of date since the stage was closed** (right when written).

- App. J, C3, line 186, on the build at the floor 4750: "a message, not yet a document of the folder", "The earlier source is not in the folder", "A rerun of all 16 shards with the published program was running". Now: version 3 of my audit, Section 14.2, with the source state in `solvers/integer-ranges-files-3.zip` (member `level4/d4search_state_of_the_4750_build.cpp`, sha256 19ccd8e43c1875571e58456e6445c9a534899727655d2b8cd25123013bf19df7). The rerun ended at 02:20 UTC on 19 November: all 16 shards equal (leaf files byte-identical, logs equal but for the field `coupled=` and the time). One date: "dated 11 November 2026, 23:39:40" is the date of the copy that I held; the state was written at 23:31:15 and compiled at 23:31:22 (it is state 7 of F1).
- App. C, Table C:sources, row `solvers/integer-ranges.md` (version 2, 96,204 bytes, 611055d3...01b1): right for version 2; the folder has version 4 (155,928 bytes).
- App. J, C4, and `paper-engine.md`: the paper states the present state of the second list run correctly (in the folder since 18 November); my frozen `paper-engine.md`, Section 8.2, still says that its logs are not in `solvers/runs/`.

**F6. The time of my two list builds** (App. J, C3, line 253: "the measured time of its two builds is not stated in the documents named above"). True. It can be read from the logs: the summary line of every shard log ends with the wall-clock time of the shard [`d4_times.sh`, `d4_times.out`, from the archives of `solvers/lists/`]. Floor 4720: 512 logs, 984,523.0 s in sum, 273.5 hours, the longest shard 5,580.5 s. Floor 4740: 64 logs, 17,073.1 s, 4.74 hours, the longest 389.8 s. Floor 4750: 16 logs, 5,482.9 s, 1.52 hours (3 threads, my machine). The logs do not print the number of threads.

Two remarks that are no findings. (1) C5, line 420, lists the steps of the central acceptance of run K in another order than the runbook, where `close_accept_parts.py` comes before the checks of copy 2 (runbook, Section 5); the sentence does not claim an order. (2) C3, line 186, quotes the verdict of my audit with a small letter ("exact in the runs of the claims ..."); the audit has "Exact".

## 4. What I did not check

- The proofs of Appendix C (Sections C.3 and C.5) as mathematics at this stage. I read them in the draft (`solvers/appendixC-reading.md`, 18 November); here only their changed sentences about the program.
- Numbers that the paper reports from other agents and that are not about my programs: the structure agent's counts of its own comparisons and of its test of step (D4) (lines 752 to 776 of Appendix C, line 428 of Appendix J; I checked there only the sentences about my source and the fields of my logs), the fields of the logs of the literature agent's programs, Verifier 2's counts.
- What the writer of the paper computed "for this appendix" with scripts of its own (`checks/` of the sources), except where the same number came out of my check.
- Appendix J from C8 on, except the two paragraphs named in Section 2. Appendix B, except the three sentences of F1, which I found by a search for the withdrawn sentence. The main text.
- The PDF. I read the sources.

## 5. Files

`solvers/paper-stage4-reading-files.zip`: `j_tables.py`, `j_tables.out` (233 rows); `c2_penbym.py`, `.out`; `c4_check.py`, `.out`; `numgrep.py`, `c5_items.txt`, `c5_numgrep.out`, `c7_items.txt`, `c7_numgrep.out`; `step3_cut_test.sh`, `.out`; `d4_times.sh`, `.out`; `c_sources.py`, `.out`; `wdiff.py`, `wdiff_draft.py`; `README.txt`. The scripts are as they ran and name the paths of my machine. For F1: Section 16 of the audit and `solvers/integer-ranges-files-4.zip`.
