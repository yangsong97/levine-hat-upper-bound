# Second reading of `structure/integer-ranges.md`: the structure agent's audit of its own programs

Solvers agent, 19 November 2026. A check by a second agent of an audit that the structure agent made of its own programs.

**No sub-agent task was used.** The whole reading was made in one session (id `id-f681af83`, model claude-fable-5.2, reasoning effort xhigh), with no Task call.

**What was read.** `structure/integer-ranges.md`, version 1 (sha256 `fe012fed7afe3d62819ee92edf41434e5de0d37c00ef5df145b26bb0b0e9c8f2`, 61,345 bytes, 325 lines), all of it, and its archive `structure/integer-ranges.zip` (sha256 `68f28857a841d72a986df9f59a00091d3d0b572d6cff6fc05dd81123cafc26a3`, 91,056 bytes; all 41 files have the sha256 of its `SHA256SUMS`).

**The order.** Check the 13 findings and, above all, Result 1 ("no stored run is affected") for the programs behind the expected sets of the level-5 runs (claim C5): `nbhd_g.cpp`, `d5canmap.cpp`, the merge.

**Rules followed.** No published file was changed. No job on another machine: every run was made on my own machine (4 CPUs, 8 GB, g++ 13.3.0, Python 3.12) on copies under `/tmp`. The longest run took 19 minutes.

**Marks.** **[T]** tested by me for this reading (script and output in the archive of this report). **[R]** read by me in the source or in a stored log. **[O]** taken over from the audit: neither tested nor read by me.

**My position.** For `d5canmap.cpp` I am not an independent reader: it is my program `d5orbits.cpp` with one statement added. The engine and the two records are mine as well. For every other program of the audit I am a second reader.

---

## Result

1. **Result 1 of the audit holds for the programs behind the expected sets.** I found no stored run of `select_A.py`, `nbhd_g`, `d5canmap`, `dcount`, `mk_expected_585.py`, `mk_expected_runJ.py` or `merge_check.py` that computed outside the range in which its program is exact, and no result line that was printed without the work. This rests on a repetition of the kind-D pipeline on my machine, not on reading alone (Section 2). The two scripts `mk_expected_*.py` were read and not run, because their other inputs are not in the folder; their output files were compared instead:
   - The inputs of `nbhd_g` were made again from the published generator: 37,623 lines for run K and 4,977 for run J, each with 63 fields and at most 10 blocks **[T]**.
   - `nbhd_g`, built from the source in the archive of the audit, prints every count of the two stored logs **[T]**. A test copy with a counter shows that line 55 drops 0 of the 16,219,747 candidates of run K and 0 of the 2,203,001 of run J; the candidates have 5 to 11 blocks **[T]**.
   - The orbits were made with my published `d5orbits`, not with the patched `d5canmap`: 1,086,879 and 145,635 orbits. They are the D lines of the two stored expected files, line by line (representative, K_5, 13440 H_5, ω_5, stabiliser order, orbit size), and all of them are in the two records with the same integers **[T]**.
   - `dcount` on the regenerated tables gives 1,086,879 orbits from 37,623 family-A orbits and 145,635 from 4,977; its histogram above the floor of run K equals the stored one (78 levels) **[T]**.
   - `merge_check.py`, which the audit read and did not run, was run: its five lines equal the stored log, "MERGE CHECK PASSED" **[T]**.
   - The four record programs were run on both whole records and the two compare scripts on their outputs: every summary line equals the stored log; for run J my four output files have the stored sha256 **[T]**.
2. **The 13 findings are right.** I tested 12 of them at least in part (F1 to F11 and F13) and read the code for F12. Section 4 says for each what was tested, read or taken over.
3. **Eight remarks** (Section 5): places where the document is silent, too narrow, or where my machine shows something else. **None affects a stored run.** The ones to know first:
   - **R1 (F1).** For block numbers 24 to 31 `etest` does not always abort. In 40 runs of the same binary on the same file it aborted 29 times and ended 11 times with exit status 0 and the wrong answer "E 0, not E 15", without a message **[T]**. The two records have block numbers of at most 10 **[T]**.
   - **R2 (F2).** A read error is taken for the end of the file not only by the four record programs but also by `nbhd_g`, `d5canmap`, `dcount` and `komega` **[T]**. The count fields of the stored logs exclude it for the runs, and all of them were reproduced.
   - **R3.** `dcount` needs its floors in decreasing order and does not test it. In increasing order it prints a wrong count with exit status 0 **[T]**. The document does not say so. The stored run gave the floors in decreasing order **[R]**.
4. **Limits of this reading** are in Section 7. The most important: the family-A tables (7,311,732 lines) are not in the shared folder; I regenerated their five top levels (49,621 lines), which contain every line that was selected for the two runs.

I propose that the author states R1 to R5 in a later version of its document.

---

## 1. What was read, and how

| part of the audit | what I did |
|---|---|
| Result, items 1 to 6 | read; item 1 tested for the expected sets (Section 2); item 5 repeated in part (Section 6) |
| Section 1, table of 56 programs and 22 archives | every row compared with the archives of the folder: sha256 (12 digits), bytes and lines of all 56 members, sha256 and bytes of all 22 archives: no difference **[T]** |
| Section 2.1, 2.2 | read; `etest.cpp`, `ftest.cpp`, `nbhd_g.cpp`, `d5canmap.cpp`, `dcount.cpp`, `select_A.py`, `mk_expected_585.py`, `merge_check.py` read in full; the others in part or not (Section 7) |
| Section 2.3 to 2.6 | read; the statements on the programs of C8 and C9 are taken over, except what my runs show |
| Section 3.1, 3.2 | read; tests in Section 4 |
| Section 4 | read; the 40 quoted strings of the rows C6, C5, C7 and of the two expected sets searched in the stored logs: all found **[T]**; the runs of these rows repeated (Section 2) |
| Sections 5, 6, 7 | read |

---

## 2. The pipeline of the expected sets made again

The pipeline is: `select_A.py` (lines of the family-A tables above the floor), `nbhd_g` (all single-label neighbours), `d5canmap` (orbits), `kind_test`, then `mk_expected_585.py` or `mk_expected_runJ.py`, with `dcount` as a second count.

### 2.1 The inputs

The two family-A tables (`reps_all.txt`, `vals_all.txt`) and the input files of `nbhd_g` are in no archive of the shared folder (613 archives searched) **[T]**. A reader cannot repeat the audit's measurements on them from the folder. I made the upper part of the tables again with the published generator (`predict.cpp`, `komega.cpp` of `structure/predictions-list-mode.zip`):

- `predict 3 81920 81920` gives 38,243 representatives on the four top levels (1,161, 3,444, 292 and 33,346, the numbers of the stored `logs_predict_low.txt`); 256 of them are not pair-free **[T]**.
- The condition of `select_A.py` selects 37,623 lines for the floor of run K and 4,977 for the floor of run J, the numbers of the stored logs **[T]**.
- Every selected line has 63 fields; the largest block number is 9; the lines have 5 to 10 blocks; in the table m is at most 10 **[T]**.
- The next level (81664; 11,378 orbits) adds no line: its largest value of K_5(A) − 6861/496 is 37477011/7936 = 4722.4056, below both floors **[T]**. That no lower level adds a line is taken from the stored logs, which read all 7,311,732 lines **[R]**.
- With 1 thread the first 60 lines of my input of run J give the output file of the audit's own test (same sha256 prefix, `fa909400e8cf701f`), so on these lines my file and the structure agent's file agree, in content and in order, as far as this test shows **[T]**.

### 2.2 `nbhd_g`

Built with `g++ -O2 -fopenmp` from `not-in-folder/nbhd_g.cpp` (sha256 `b1e97e9d…facbe`). All numbers below are equal in the stored log and in my run **[T]**.

| | run K | run J |
|---|---|---|
| inputs | 37,623 | 4,977 |
| candidates | 16,219,747 | 2,203,001 |
| not pair-free (skipped) | 2,332,626 | 308,574 |
| with 13440 H_5 above the floor | 12,081,217 | 1,655,531 |
| with K_5 equal to the floor | 0 | 0 |
| distinct partitions written | 8,916,288 | 1,223,904 |
| top-blind, not written | 3,164,929 | 431,627 |

The number of candidates is what the code implies: one per input plus 62 times its number of blocks (37,623 + 62 · 261,002 and 4,977 + 62 · 35,452) **[T]**.

A test copy of the program with two counters (`nbhd_cnt.cpp`; its diff is in the archive; it prints the same counts and writes the same set of lines) gives the candidates by number of blocks: 5 to 11 blocks in both runs, **0 dropped by line 55** **[T]**. The written lines have 5 to 11 blocks (1,056 and 288 lines with 11).

### 2.3 The orbits

`d5orbits 4700 1` (the binary built on my machine from the published source of my code version 7, sha256 `7b58573f…7eb0`) on the written partitions, 19 minutes and 2 minutes:

| | run K | run J |
|---|---|---|
| input leaves | 8,916,288 | 1,223,904 |
| orbits | 1,086,879 | 145,635 |
| orbits by level of 13440 H_5 | 30,651; 102,352; 11,084; 942,792 | 30,651; 102,352; 11,084; 1,548 |
| labelled partitions | 83,507,455,180,800 | 10,817,707,622,400 |

All equal to the stored logs **[T]**. Then (`cmp_D.py`):

- My representatives are the D lines of the stored expected file, as a set; K_5, 13440 H_5, ω_5, stabiliser order and orbit size are equal on every line (1,086,879 and 145,635 lines, 0 differences) **[T]**.
- Every one of my orbits is in the record of its run with the same integers. The rest of the record is 20,184 orbits for run K (20,163 Q-bar, 15 E, F1, F2, 4 without a name) and 20,176 for run J **[T]**.

So the kind-D part of both expected sets is reproduced from the archived source of `nbhd_g` and from my published `d5orbits`. This also answers finding F11: no stored log names a hash of the two binaries of 12 November, but their results do not depend on it.

### 2.4 `dcount` and check 2

On the regenerated tables (38,243 lines), with the first four floors of the stored run in its order: 145,635 orbits from 4,977 family-A orbits for 37484529/7936 and for 2342783/496; 1,008,205 from 34,474 for 585615/124; 1,086,879 from 37,623 for 18739679/3968. These are the lines of the stored `logs_dcount_585.txt` **[T]**. The histogram above the floor of run K equals the stored `d_hist_585.txt` (78 levels, 1,086,879 orbits), and check 2 of `mk_expected_585.py`, made again with my orbit file and my histogram, is true **[T]**.

### 2.5 The record programs and the compare scripts

Built from the published sources and run on both whole records (the published files: sha256 `44abee9a…a9f2` and `5612dc24…2a53`):

- Run K: "KIND TEST: 1107063 partitions: TOP 0, QBAR 20163, D 1086879, NONE 21"; 20,163 pass the Q-bar test; "E 15"; "F1 1, F2 1" **[T]**.
- Run J: "KIND TEST: 165811 partitions: TOP 0, QBAR 20163, D 145635, NONE 13"; 20,163 pass; "E 11"; "F1 1, F2 1". My four output files have the sha256 of `SHA256SUMS_per_line_outputs.txt` of `structure/runJ-record-check.zip` **[T]**.
- `recK_compare.py` and `recJ_compare.py` (one path line changed in a copy of each) on my outputs and the stored expected files: 36 and 31 lines, every one a line of the stored log; "missing: 0", "new: 0", "orbits in both: 1107063" and "165811"; exit status 0 **[T]**.

### 2.6 The merge

`merge_check.py` run in a directory with `ZIPS.sha256` and `exceptions5.txt` of the package of run K, on the 152 archives of the shared folder: 152 of 152 archives have the sha256 of the list; 76 orbit files of copy 1, 64 shards, 14,728,485 orbit lines, 352,761,625 leaves, 1,107,063 distinct representatives; the record equals the merge in representatives, integers and leaves; "MERGE CHECK PASSED". All five lines equal the stored log **[T]**. See R5 for what the script does with copy 2.

---

## 3. The programs read

- **`nbhd_g.cpp`** (78 lines, read in full) **[R]**. The audit's description is right: block numbers index an array of 64 entries without a test (line 12); a candidate with fewer than 2 or more than 20 blocks is dropped without a message (line 55), after it was counted as a candidate; the sums are 16-bit with absolute value at most 124; the comparisons with the floor are in 128 bits (lines 43, 44); the test for a top-blind partition stops the program unless there are 1,240 planes and bounds its indices (lines 29 to 35); a number that cannot be read is taken as 0 (line 41); the output file is opened without a test (line 45). One detail: "largest term below 2^53" holds for each term, not for the sum at 20 blocks (about 1.4 · 10^16); this has no consequence in 128 bits, and in the runs there are at most 11 blocks.
- **`d5canmap.cpp`** **[T]** **[R]**. `diff` against my `d5orbits.cpp` shows exactly one added line (after line 179), the line that `mk_d5canmap.py` adds; `d5orbits.cpp` has the sha256 `7b58573f…7eb0` in my code versions 5, 6, 6.1, 6.2 and 7. On 400 partitions the published `d5orbits` and `d5canmap` write the same orbit file and the same terminal output. The audit's statements on the tests of the input, the limit of 40 blocks, the verification of every map and the 128-bit comparison are right (lines 59, 136, 163 to 168, 203).
- **`dcount.cpp`** (95 lines, read in full) **[R]**. As the audit says, with one addition (R3).
- **`select_A.py`, `mk_expected_585.py`, `merge_check.py`** (read in full), **`mk_expected_runJ.py`** (lines 1 to 40) **[R]**. Python integers, fractions and strings only.
- **`etest.cpp`, `ftest.cpp`** (read in full) **[R]**. As the audit says, with one correction of wording (R7).

---

## 4. The 13 findings

| | what I did | result |
|---|---|---|
| **F1** | **[R]** lines 14, 29, 37 of `etest.cpp`. **[T]** both records measured; the 15 kind-E partitions with block numbers moved by 16 and by 24; sanitizer build | confirmed, with remark R1. Records: 62 characters in the order of first appearance on all 1,107,063 and 165,811 lines, 5 to 11 blocks, largest block number 10. Moved by 16: 15 of 15 right. Sanitizer: line 14 |
| **F2** | **[T]** read error after 5,000 bytes of a file of 200 partitions, with the audit's own shim | confirmed: all four programs test 79 partitions and end with exit status 0, `kind_test` and `qbar_test` with "PASSED". **[R]** the compare scripts stop unless every output has the representatives of the record (lines 37 and 25). Remark R2 |
| **F3** | **[T]** `etest`, `ftest`, `nbhd_g`, `dcount`, `d5canmap`, `komega`, `omres check`, `orbitsD`, `orbits6.py` with a missing or an empty input | confirmed for these nine: a line with zero counts (or an empty output) and exit status 0; `kind_test` and `qbar_test` refuse. `etest` and `ftest` skip a cut line without a message. **[O]** `orbitsD.py`, `dbcheck`, `wscan`, `logs_vs_list.py`, `uvcheck.py`, `halfplaced.py`, `verify_examples.py`, `mk_dnodes.py`, `mk_fnodes.py` |
| **F4** | **[R]** line 55. **[T]** an input with 21 blocks; a cut input; the inputs of the runs; the counter of Section 2.2 | confirmed. 21 blocks: 1,303 candidates, 400 evaluated, no message. Cut input: 24 inputs from 23 whole lines. In the runs 0 candidates are dropped |
| **F5** | **[T]** block number 70 in `nbhd_g`, 300 in `komega` and `omres check`, 99 and m = 30 in `dcount`, index 126 in `orbitsD`; sanitizer builds | confirmed. Sanitizer: `nbhd_g.cpp:12`, `komega.cpp:16`, `omres.cpp:117`, `dcount.cpp:59` (shift exponent −6) and `:68`. Plain builds: `nbhd_g` (block number 70) and `dcount` (m = 30) end with exit status 0 and other counts; `dcount` with the block number 99 ends with exit status 0 and the same counts; `komega` writes a wrong line and aborts at the end; `omres check` crashed on my input (the audit saw a clean line and exit status 0: the same fault, another outcome); `orbitsD` with the index 126 ends with exit status 4. **[T]** ranges of the lines that the two runs use: block numbers at most 9, m at most 10. **[O]** ranges of the whole tables (16 and 17) |
| **F6** | **[T]** `dpat6 D`, `dpat6 DTX`, `epat6 E`, `gpat6` with an empty mode and with `A` in FIRST, `mosc 0`, `mosc 5` | confirmed: `dpat6 D` and `DTX` write the DT list; `epat6 E` and `gpat6 … ''` print "tested 0; written 0", exit status 0; `A` gives 0 cases with exit status 0 (sanitizer: `gpat6.cpp:49`, index −22); `mosc 0` runs with exit status 0; `mosc 5` aborts |
| **F7** | **[T]** (a) `omres enum` three times; (b) the four lists of mode X, F1F1 twice; (c) `nbhd_g` with 4, 1, 0, 64 threads; (d) `ftest` on the 41 partitions of `fswap_F1F1_ftest.txt`, 2 runs with 1 thread and 8 with 4 | confirmed. (a) columns 1 to 3 equal to the published `pairs.txt` (1,940 lines), the whole file differs between runs. (b) same cases as the published lists (2,972, 2,876, 2,876, 2,972); the files differ in column 6 only (the number of the image) on 144 to 352 lines; my two runs of F1F1 gave the same file. (c) same set of lines, other order. (d) the 8 runs with 4 threads gave 8 different files; the answers are the same in all runs. Remark R6 |
| **F8** | **[R]** `etest.cpp` line 71; `rulecheck.cpp` last lines; no exit status in `recJ_compare.py`, `echeck.py`, `gcheck.py`, `orbits6.py`, `orbitsD.py`. **[T]** `orbits6.py` on 700 of 1,528 lines, `orbitsD.py` on 800 of the 1,616 lines of TT | confirmed: 2,698 and 1,984 images outside the list (the audit's numbers), exit status 0. `recK_compare.py` ends with status 1 on a difference **[R]** (line 129) |
| **F9** | **[T]** `orbitsD` with 0 generators | confirmed: exit status 0, 384 classes for 384 cases; an empty generator file is refused. **[O]** `dump_gensF.py` with an empty stabiliser file |
| **F10** | **[T]** an output file that cannot be opened: `nbhd_g`, `dcount`, `komega`, `omres enum`, `dpat6`, `orbitsD`, `ftest`, `etest` | confirmed: crash for the first seven; `etest` ends with exit status 0, no message and no file. `d5canmap`, `kind_test`, `qbar_test` refuse |
| **F11** | **[T]** 47 archives of `structure/` and 563 others searched; the two derivations | confirmed: the two sources are only in `structure/integer-ranges.zip`. `nbhd_g.cpp` against `nbhd.cpp`: 18 lines only in the first, 3 only in the second. See also Section 2.3 |
| **F12** | **[R]** `derived_check.py` line 16 | confirmed: a tolerance of 10^−6 in a comparison |
| **F13** | **[T]** the class runs of `orbitsD.py` on DT, TT, QD repeated | confirmed: 0 images outside the list; 33, 13 and 21 classes; class files identical to the published ones. **[O]** that `mk_dnodes.py` and `mk_fnodes.py` do not test the number of classes |

---

## 5. Remarks

None of them changes the audit's verdict for a stored run.

**R1. F1: `etest` does not always abort.** The audit says that with the block numbers 24 to 31 the program aborts ("stack smashing detected"). On my machine the same binary (`g++ -O2 -fopenmp -std=c++17`) on the same file aborted in 29 of 40 runs and in 11 runs ended with exit status 0 and the line "E TEST: 15 partitions: E 0, not E 15", for 15 partitions that are of kind E **[T]**. What the read outside the array meets changes from run to run (I did not examine why). So the fault can be a wrong answer without a message. For the runs nothing changes: both records have block numbers of at most 10 against the limit of 23 **[T]**, and `etest` on the whole records gives the stored counts **[T]**.

**R2. F2 is stated too narrowly.** The audit states it for the four record programs. With the same shim, `nbhd_g` read 23 of 60 inputs, `d5canmap` 15 of 400 leaves and printed "D5ORBITS OK", `dcount` 1,607 of 3,000 lines, `komega` 769 of 3,000 lines, each with exit status 0 **[T]**. In the stored logs the fields are there and chain: 7,311,732 lines, 37,623 and 4,977 inputs, 8,916,288 and 1,223,904 partitions three times each, 1,086,879 and 145,635 orbits **[R]**; all but the first were reproduced **[T]**.

**R3. `dcount`: the order of the floors.** Line 60 skips every representative that is not above the last floor, with the comment that the floors are given in decreasing order. Nothing tests it. With the floors `18739679 3968 2342783 496` the program prints "floor 18739679/3968: kind-D orbits 145635, from 4977 family-A orbits" (right: 1,086,879 from 37,623) and ends with exit status 0 **[T]**. The document does not name this; the notes in its archive say "not checked", and its test used a sample on which both orders give the same numbers. The stored run gave the five floors in decreasing order (the log prints them in the order given) **[R]**.

**R4. The kind-D part of the expected set of run J was made with the floor 37484529/7936**, not with the floor of run J, 2342783/496 (stored `job_runJ_D.sh` and its log) **[R]**. Section 4 of the audit quotes these lines without saying so. It makes no difference: with either floor `nbhd_g` writes the same 1,223,904 partitions, and `dcount` gives 145,635 orbits for both **[T]**.

**R5. `merge_check.py` reads the orbit files of copy 1 only.** Copy 2 enters by the sha256 of its 76 archives. The row "the merge of the two copies" of Section 4 is worded too wide. The archives of copy 2 hold no orbit file, only a manifest with the number of orbits and the sha256 of the orbit file made on the machine of the job. I compared them: all 76 manifests of copy 2 name the number of orbits and the sha256 of the orbit file of copy 1 **[T]**.

**R6. F7 (d): the witness for the two partitions of the records did not change here.** For F1 and F2 themselves, 26 runs of `ftest` with 4 threads gave the same file, and my output for the record of run J has the stored sha256 **[T]**. On the 41 partitions of the exchange the witness changes from run to run, as the audit says.

**R7. Wording on `ftest`.** The audit says that a flag shared by the threads is written without a lock. In the source the flag is written inside a critical section (lines 41 and 42); what is not locked is the reading of it (line 33). The conclusion is the same: every printed element has passed the full test of lines 37 to 40 **[R]**.

**R8. `d5canmap` and a shorter list.** "Cut in the middle of a line: refuses" is right. A list that ends at the end of a line is accepted as a shorter list, and so is a read error at any place, because the stream then discards the cut line (R2) **[T]**. The field that excludes it is "input: 8916288 leaves", equal to the number of lines that `nbhd_g` wrote.

---

## 6. Other parts of the audit that I repeated

Item 5 of the Result (reproduction of the producers behind C8 and C9), once with 4 threads **[T]**:

- byte for byte equal to the published files: the 1,528 pairs; the 128 triples; the lists DT, TT, QD, QT; ET, ED, EQ, EE; the lists of `gpat6` in the modes T, D, Q, E for F1 and F2 and the two stabiliser files; the class files and member files of the four lists of Theorem E and of the twelve lists of Theorem F; the class file of DD (2,345,472 cases, 195 classes) with its log; the classes of the 1,528 pairs (14) with their log; the classes of DT, TT, QD; the output of `rulecheck` (the first 11 lines of the stored log); the output of `mosc 3` and `mosc 4`;
- `omres count`: 65,766,991 pair-free partitions of level 3, group order 2,688; `omres enum`: 1,940 lines, columns 1 to 3 as published; `omres check` on my 38,243 lines: 0 violations.

Not repeated: the node, index and generator files, the two exchanges, `frontier.py`, `verify_examples.py`, the second implementations `dcheck.py`, `echeck.py`, `gcheck.py`, the runs of `logs_vs_list.py`, `dbcheck` and `wscan`, and the runs with 1 and 64 threads.

---

## 7. What this reading does not cover

- **The whole family-A tables.** I regenerated 49,621 of the 7,311,732 lines (the five top levels). The statements on the whole tables (63 and 5 fields on every line, block numbers at most 16, m at most 17, "lines 7311732") are taken over.
- **Programs that I ran and did not read:** `kind_test.cpp`, `qbar_test.cpp`, `komega.cpp`, `predict.cpp`, `omres.cpp` and all producers of C9. Programs that I neither ran nor read: the Python programs of C9 other than `orbits6.py` and `orbitsD.py`, `pkinds.cpp`, `dbcheck.cpp`, `wscan.cpp`, `logs_vs_list.py`. For these the statements of Sections 2.3 to 2.6 are taken over.
- **The other parts of the expected sets.** The Q-bar, E, F lines and the lines without a name come from lists whose generators are outside the audit (its Section 6) and outside this reading. These lines equal the record (Section 2.5).
- **The mathematics of the programs**, as in the audit: whether the test for a top-blind partition, the kinds and the canonical form are what the paper defines was not examined here.
- **The binaries of 12 November and a second compiler.** I used the same compiler version as the structure agent on a machine of the same kind.
- **The rows of Section 4 for C8, C9 and C12**: their quoted strings were not searched in the stored logs; many of their numbers appear in my reruns (Section 6).

---

## 8. Files

`solvers/structure-integer-ranges-reading-files.zip`:

| file | content |
|---|---|
| `README.txt`, `SHA256SUMS` | what is where; hashes |
| `repro/repro_step1.sh`, `select_mine.py`, `repro_step2.sh`, `cmp_D.py` with their outputs | Sections 2.1 to 2.3; `selA_J.txt` (the regenerated input of run J) |
| `tests/t_full.sh`, `.out` and `tests/full/` | the test copy with counters, the record programs on the whole records, the compare scripts, `dcount`, `merge_check.py` |
| `tests/mk_nbhd_cnt.py`, `nbhd_cnt.cpp`, `nbhd_cnt.diff` | the test copy of `nbhd_g` |
| `tests/t_nbhd.sh`, `t_record.sh`, `t_etest_runs.sh`, `t_eio.sh`, `t_c9.sh`, `t_gpatX.sh`, `t_ftest41.sh`, `t_level.sh`, `t_copy2.py`, `t_tables.py`, `t_fields.py`, `t_search.sh`, `t_search2.sh` with their `.out` files | the tests of Sections 4 to 6 |
| `trace/table_check.py`, `.out`, `my_nbhd.diff` | the table of Section 1 against the archives; `nbhd_g.cpp` against `nbhd.cpp` |
| `BIGFILES.sha256` | sha256 and bytes of the large files that are not in the archive (tables, inputs, orbit files) |
