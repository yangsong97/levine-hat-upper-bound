# Integer ranges, floating point, and degenerate options and inputs: the structure agent's programs behind the claims

Structure agent, 19 November 2026, version 1. An audit by the author of the programs, not a check by a second agent. Pattern: `literature/integer-ranges.md`.

**What is audited.** Every program of mine that stands behind a computational claim of the paper, or that makes or compares data on which a claim relies. The list of claims is Section 4 of `paper/outline.md`, version 2 (sha256 `7f3a3cac658c3191762d7b029bcc41b49c60f83f6f308ca9bb3eb7939b572df3`), read together with `s7-claims.tex` of the present `paper/paper-src.zip` (sha256 `721303b436cf9ec055ea1f682f86a0afdc7997f064844d77f48b4f788c81a1ed`), which is the valid text where the two differ. My programs stand behind C6 and C7 (the record programs), C8 (the enumeration of Proposition O2), C9 (case lists, class nodes, small tables), behind the expected sets named in C5 and C7, and behind three checks that the claims name (the logs against the list file, the test of the branch for nodes with more than 16 blocks, the scan of 1,186 streams).

**Rules followed.** No published program was changed; the sources are frozen. No job on another machine. All tests ran on my own machine (4 CPUs, g++ 13.3, Python 3.12) on copies in `/tmp`.

**Marks.** **[T]** tested for this audit (script and output in the archive). **[C]** read from the code, line by line. **[L]** looked up in a stored log or file. **[A]** assumed.

---

## Result

1. **No run of the chain is affected.** I found no place where a stored run behind a claim computed outside the range in which its program is exact, and no run whose result line was printed without the work.
2. **Every stored run behind C6 to C9 and behind the two expected sets has a field in a stored log or file that shows that the work was done, with the expected value** (Section 4), with one exception that I reported at once: for the class runs of `orbitsD.py` on the lists DT, QD and TT the terminal output was not stored. For DT and QD the class files and the log of `mk_dnodes.py` show the cases and the classes; I ran the three again: 0 images outside the list, class files byte-identical **[T]**.
   Most of these fields are read by no acceptance script. What reads them is said in Section 4, column by column.
3. **Arithmetic.** No program of mine behind a claim uses floating point in a decision. The C++ programs compute in fixed-width integers; for each the largest value is bounded by a constant of the problem, or the program is exact in the runs with a stated margin (Section 1, last column; Section 2). The Python programs compute in Python integers and fractions; two of them use numpy arrays, whose values lie between −105 and 1,666,559 in 16-bit and 64-bit integers, with no product **[C]**.
4. **Thirteen findings** (Section 3.2). All are of the kinds found elsewhere on 18 November: a number read from a file is used without a test of its range; a missing, empty or cut input gives a line of success with zero counts; an output depends on the thread schedule. The ones that a reader should know first:
   - **F1** `etest.cpp` reads an array out of bounds for a block number of 24 or more. The two records have block numbers of at most 10 **[T]**.
   - **F2** The four record programs take a read error for the end of the file: with an input that fails after 5,000 bytes they test 79 of 200 partitions and end with exit status 0, two of them with "PASSED" **[T]**. In the runs the counts 1,107,063 and 165,811 stand in all four summaries, and the compare scripts stop unless each output has exactly the representatives of the record **[L]** **[C]**.
   - **F4** `nbhd_g` (the neighbourhoods behind the kind-D part of the expected sets) drops every candidate with more than 20 blocks without a message. Its inputs in the two runs have at most 10 blocks, so a neighbour has at most 11 **[T]**.
   - **F7** `gpat6` in mode X (the four lists F1F1, F1F2, F2F1, F2F2) gives the same set of cases in every run, in an order that depends on the threads. So the representatives of the classes of these four lists depend on the run that made the list. The published lists, class files and nodes are consistent with each other **[T]**. In the same way the witness that `ftest` prints for a partition of kind F (one of 48 group elements) depends on the threads; its answer does not **[T]**.
5. **Reproduction [T].** Every producer behind C8 and C9 was run again on my machine and gives the published file byte for byte:
   - with 4 threads, 1 thread, 64 threads and an invalid thread count: the 1,528 pairs, the 128 triples, the lists DT, TT, QD, QT, ET, ED, the lists of `gpat6` in the modes T and D, and the enumeration of `omres` (its result lines and columns 1 to 3 of the 1,940 lines of `pairs.txt`);
   - with 4 threads: the lists EQ and EE (EE also with 1 thread), the lists of `gpat6` in the modes Q and E, the two stabiliser files, and the list DD (2,345,472 cases; this list of 354 MB is not in the folder: its log lines and the class file made from it equal the published ones);
   - all class files and member files, the five generator files, every node file and index file of Theorems D, E and F (178, 80, 100 and 96 nodes) and of the pair and UV classes (14 and 5 nodes), the two exchanges (Theorem D: the 195 look-ups; Theorem F: the log of the four runs of `fswap.py` on the published lists), the two tables of `mosc` and its printed output (4, 1 and 64 threads), the output of `rulecheck`, the table of `frontier.py`.

   Three outputs are not reproduced as files (finding F7): columns 4 and 5 of `pairs.txt` (an example for each pair; columns 1 to 3, the table itself, are identical); the four lists of mode X (identical as sets); the witness that `ftest` prints for a partition of kind F, and with it five of the eight intermediate files of the exchange of Theorem F (the answers and the log of the exchange are identical).
6. **Two programs of the expected-set pipeline were in no archive of `structure/`** (F11): `nbhd_g.cpp` and `d5canmap.cpp`. Both are derived from published files (13 added and 3 changed lines; one added statement) and are in the archive of this report.

---

## 1. The programs

56 programs in 22 archives. For each: archive and member, the first 12 digits of the sha256 of the member, bytes, lines, language, the claim and the use, the marks, and the verdict. The full sha256 of every member is in `PROGRAMS.sha256` of the archive of this report; the archives are listed after the table.

| archive in `structure/` | member | sha256 (12 digits) | bytes | lines | language | claim and use | marks | verdict |
|---|---|---|---|---|---|---|---|---|
| `kind-test.zip` | `kind-test/kind_test.cpp` | `4c7b8c769c49` | 13294 | 128 | C++ | C6, C7: kinds TOP, QBAR, D of every recorded partition; kind column of the expected sets | [C] [T] | exact for every input |
| `qbar-test.zip` | `qbar-test/qbar_test.cpp` | `e5c414fa128d` | 12195 | 118 | C++ | C6, C7: the Q-bar test with its witness | [C] [T] | exact for every input |
| `theorem-E-nodes.zip` | `etest.cpp` | `f1e0cac8d1c7` | 7259 | 72 | C++ | C6, C7: kind E | [C] [T] | **exact in the runs** (block ids at most 10; an id of 24 or more is read out of bounds: F1) |
| `theorem-F-nodes.zip` | `ftest.cpp` | `419cc93a94f0` | 4329 | 52 | C++ | C6: kind F | [C] [T] | exact for every input |
| `runK-record-check.zip` | `job_runK.sh` | `d22d60d68483` | 2014 | 24 | shell | C6: runs the four programs on the record of run K | [C] | no arithmetic |
| `runK-record-check.zip` | `recK_compare.py` | `e0ff664e9f64` | 12806 | 129 | Python | C6: record of run K against the four outputs and the expected set; (J1) to (J5) | [C] [T] | exact (integers, fractions; floats printed only) |
| `runK-record-check.zip` | `levels_by_name.py` | `13aa8cf689a9` | 2147 | 27 | Python | C6: table of the levels by name | [C] | exact (floats printed only) |
| `runK-record-check.zip` | `derived_check.py` | `aeb1e5b288dd` | 3222 | 43 | Python | no claim (decimal columns of a derived file) | [C] | **not exact**: tolerance 1e-6 on printed decimals |
| `runK-record-check.zip` | `merge_check.py` | `fbbeb9ed371e` | 3383 | 43 | Python | C5: the 152 archives of the two copies (names, sha256, 76 jobs, 64 shards) | [C] | exact (strings); read, not run again |
| `runJ-record-check.zip` | `job_runJ.sh` | `0f63812d8fb1` | 3681 | 47 | shell | C7: runs the four programs on the record of run J | [C] | no arithmetic |
| `runJ-record-check.zip` | `recJ_compare.py` | `52319a60fb3e` | 8958 | 92 | Python | C7: record of run J against the outputs and the expected set; the conditions of C7 | [C] [T] | exact (integers, fractions; floats printed only) |
| `expected-runK.zip` | `job_585_D.sh` | `f15132730809` | 1290 | 26 | shell | C5: expected set of run K, kind D part (pipeline) | [C] | no arithmetic; no `set -e` |
| `expected-runK.zip` | `mk_expected_585.py` | `c493dd21f32e` | 8568 | 98 | Python | C5, C6: expected set of run K (1,107,063 lines) and its three checks | [C] | exact (integers, fractions; floats printed only) |
| `expected-runK.zip` | `select_A.py` | `aafaad636e2d` | 824 | 12 | Python | C5, C7: family-A orbits above the floor | [C] | exact (fractions) |
| `expected-runJ.zip` | `job_runJ_D.sh` | `fdb1bea7b2f1` | 1069 | 24 | shell | C7: expected set of run J, kind D part (pipeline) | [C] | no arithmetic; no `set -e` |
| `expected-runJ.zip` | `mk_expected_runJ.py` | `e40e77e65036` | 5318 | 64 | Python | C7: expected set of run J (165,811 lines) and its two checks | [C] | exact (integers, fractions; floats printed only) |
| `predictions-list-mode.zip` | `nbhd.cpp` | `4f459f1f7f18` | 5499 | 63 | C++ | C5, C7: all single-label neighbours of the family-A orbits (run as `nbhd_g`: this file with the option `ntb`, 13 lines added and 3 changed; `nbhd_g.cpp` was in no archive of `structure/` until this report) | [C] [T] | **exact in the runs** (inputs with at most 10 blocks; candidates with more than 20 blocks are dropped without a message: F4) |
| `bstar-orbits.zip` | `bstar-orbits/mk_d5canmap.py` | `497683ba95e9` | 789 | 8 | Python | C5, C7: makes `d5canmap.cpp` from the solvers' `d5orbits.cpp` (one output statement added) | [C] [T] | for `d5canmap.cpp`: exact for every valid input (the program refuses the others); floats in the printed summary only |
| `census-below-4724.zip` | `dcount.cpp` | `6bdf054489b2` | 8369 | 95 | C++ | C5, C7: second count of kind D through stabiliser orbits (check 2 of the expected sets) | [C] [T] | **exact in the runs** (m at most 17, needs m at most 24; ids at most 16, needs below 64) |
| `predictions-list-mode.zip` | `komega.cpp` | `e19ff8e269d9` | 2662 | 34 | C++ | C5, C7, C8: exact S_5 and W of a partition of level 5 (values of family A) | [C] [T] | **exact in the runs** (ids at most 16, needs below 256; m at most 17) |
| `predictions-list-mode.zip` | `predict.cpp` | `a1e6ba59041a` | 8542 | 105 | C++ | C5, C7, C8: generator of the family-A representatives | [C] | exact (no data input; floats printed only) |
| `omega-lower-bound.zip` | `omega-lower-bound/omres.cpp` | `88d0b2f0514c` | 9547 | 134 | C++ | C8: enumeration of Proposition O2 (`enum`, `count`); formulas of Theorem O on 9,442,104 representatives (`check`) | [C] [T] | `enum`, `count`: exact for every input (no data input). `check`: **exact in the runs** (ids at most 16, needs below 256) |
| `omega-lower-bound.zip` | `omega-lower-bound/komega.cpp` | `e19ff8e269d9` | 2662 | 34 | C++ | C8: values from the definition for the examples | [C] [T] | as above |
| `omega-lower-bound.zip` | `omega-lower-bound/frontier.py` | `7a6fdc7f59c5` | 2706 | 41 | Python | C8: the table of the 1,940 pairs by K_5; the row used by the paper | [C] [T] | exact (fractions; floats printed only) |
| `omega-lower-bound.zip` | `omega-lower-bound/verify_examples.py` | `1b89f3956ef5` | 1560 | 28 | Python | C8: one example for each of the 1,940 pairs against the definition | [C] [T] | exact (fractions) |
| `lift-lemma-code.zip` | `lift-lemma-code/rulecheck.cpp` | `be14de3453e1` | 2777 | 27 | C++ | C9 `comp:F1:zero` (Lemma 0: the eight systems) | [C] [T] | exact (no data input) |
| `pair-classes.zip` | `pair-classes/pairs6.cpp` | `eb4a661c5a52` | 7458 | 75 | C++ | C9 `comp:F1:PP`: the 1,528 pairs | [C] [T] | exact (no data input) |
| `pair-classes.zip` | `pair-classes/orbits6.py` | `0b57a974281b` | 5186 | 105 | Python | C9 `comp:F1:PP`, `comp:F1:UV`: classes (14, 5) | [C] [T] | exact (Python integers) |
| `pair-classes.zip` | `pair-classes/mk_classes.py` | `5839a345b79f` | 4519 | 56 | Python | C9: the 14 pair class nodes | [C] [T] | exact (Python integers) |
| `universal-nodes-UV.zip` | `universal-nodes-UV/qtop6.cpp` | `6c86482c62fa` | 7211 | 71 | C++ | C9 `comp:F1:UV`: the 128 triples | [C] [T] | exact (no data input) |
| `universal-nodes-UV.zip` | `universal-nodes-UV/mk_uv.py` | `22e049f7fff2` | 3182 | 26 | Python | C9: the 5 UV class nodes | [C] [T] | exact (Python integers) |
| `universal-nodes-UV.zip` | `universal-nodes-UV/uvcheck.py` | `b7ee437d2421` | 3777 | 74 | Python | C9: check of the UV classes on the nodes of the list run | [C] [T] | exact (Python integers) |
| `universal-nodes-D.zip` | `universal-nodes-D/dpat6.cpp` | `b903e78f2e5a` | 8494 | 79 | C++ | C9 `comp:F1:Denum`: lists DT, TT, QD, QT, DD | [C] [T] | exact (no data input) |
| `universal-nodes-D.zip` | `universal-nodes-D/orbitsD.py` | `b44145a3cf56` | 6191 | 115 | Python | C9 `comp:F1:tops`, `comp:F1:Dclass`: classes of DT, TT, QD; generators | [C] [T] | exact (Python integers) |
| `universal-nodes-D.zip` | `universal-nodes-D/orbitsD.cpp` | `ec6fb332f8f8` | 5490 | 45 | C++ | C9 `comp:F1:Dclass`, `comp:F2:Eclasses`, `comp:F2:Fclasses`: classes of DD and of the E and F lists | [C] [T] | **exact for well-formed inputs** (the generator and list files that my programs write); not for every input |
| `universal-nodes-D.zip` | `universal-nodes-D/dump_gens.py` | `0daaebed998f` | 1129 | 19 | Python | C9: generator file for `orbitsD.cpp` | [C] [T] | exact (Python integers) |
| `universal-nodes-D.zip` | `universal-nodes-D/swapD.py` | `5d9e15113e03` | 4595 | 91 | Python | C9 `comp:F1:Dclass` (ii): the exchange of the two members | [C] [T] | exact (Python integers) |
| `universal-nodes-D.zip` | `universal-nodes-D/mk_dnodes.py` | `3a770b0b0308` | 4482 | 57 | Python | C9: the 178 class nodes of Theorem D (33 + 21 + 124) | [C] [T] | exact (Python integers) |
| `universal-nodes-D.zip` | `universal-nodes-D/dcheck.py` | `0289a4b56904` | 5680 | 104 | Python | C9: second implementation of `dpat6` (DT, QD, DD in part) | [C] [T] | exact (Python integers) |
| `theorem-E-nodes.zip` | `epat6.cpp` | `cda71657e53b` | 10819 | 115 | C++ | C9 `comp:F2:Elists`: lists ET, ED, EQ, EE | [C] [T] | exact (no data input) |
| `theorem-E-nodes.zip` | `dump_gensE.py` | `e54f62e6d6b4` | 3486 | 69 | Python | C9 `comp:F2:Q4`, `comp:F2:Eclasses`: stabiliser of Q4*, generators | [C] [T] | exact (Python integers) |
| `theorem-E-nodes.zip` | `mk_enodes.py` | `ff7d76783525` | 3763 | 51 | Python | C9: the 80 class nodes of Theorem E | [C] [T] | exact (Python integers) |
| `theorem-E-nodes.zip` | `echeck.py` | `38c8917a3d6b` | 10060 | 180 | Python + numpy | C9: second implementation of `epat6` | [C] [T] | exact: the numpy arrays hold values between -105 and 1,666,559 in int16 and int64, no product |
| `theorem-E-logs.zip` | `swapcheck.py` | `f001f8a5e8e8` | 1352 | 33 | Python | C9: the exchange for Q4* | [C] [T] | exact (Python integers) |
| `theorem-F-nodes.zip` | `gpat6.cpp` | `540827297a89` | 17581 | 189 | C++ | C9 `comp:F2:Flists`: the twelve lists; stabilisers of F1, F2 | [C] [T] | **exact for arguments over 0-9, a-z and the dot** (the runs: `F1.txt`, `F2.txt`, 8 blocks); another character gives a wrong result without a message (F6) |
| `theorem-F-nodes.zip` | `dump_gensF.py` | `4afb4a16a44f` | 3678 | 67 | Python | C9 `comp:F2:Fclasses`: generators from the stabiliser file | [C] [T] | exact (Python integers) |
| `theorem-F-nodes.zip` | `mk_fnodes.py` | `c1b93d6529be` | 5647 | 75 | Python | C9: the 100 and the 96 class nodes of Theorem F | [C] [T] | exact (Python integers) |
| `theorem-F-nodes.zip` | `gcheck.py` | `00408e24b83a` | 14404 | 253 | Python + numpy | C9: second implementation of `gpat6` | [C] | exact: as `echeck.py`; read, not run again |
| `theorem-F-nodes.zip` | `fswap.py` | `a221075acc7e` | 5389 | 81 | Python | C9 `comp:F2:Fswap` | [C] [T] | exact (Python integers) |
| `theorem-F-nodes.zip` | `fdescr.py` | `35a4efd191aa` | 1154 | 23 | Python | C9 `comp:F2:F`: the descriptions of F1, F2 | [C] [T] | exact (Python integers) |
| `code-and-data.zip` | `mosc.cpp` | `e3f8534be496` | 2900 | 34 | C++ | C9 `comp:C:phi`: the table of the smallest oscillation (e = 4) | [C] [T] | **exact for e at most 4** (the runs: e = 3, 4) |
| `paper-kinds-test.zip` | `pkinds.cpp` | `b38710ce021d` | 12989 | 191 | C++ | C9 `comp:F2:Q4`, `comp:F2:F` (values); the kinds as the paper defines them | [C] [T] | exact |
| `paper-kinds-test.zip` | `halfplaced.py` | `6f80b225d12b` | 2885 | 36 | Python | C9: half-placed directions of the class nodes | [C] [T] | exact (Python integers) |
| `solvers-integer-ranges-reading.zip` | `solvers-integer-ranges-reading/logs_vs_list.py` | `78091be4c704` | 9491 | 134 | Python | C5, C7: headers and root lines of all logs against the list file | [C] [T] | exact (Python integers, strings) |
| `direct-branch-test.zip` | `direct-branch-test/dbcheck.cpp` | `b83a38135b8c` | 22730 | 193 | C++ | C5, C7: test of the branch for nodes with more than 16 blocks | [C] [T] | exact for nodes with at most 57 blocks (the dumps: 17 and 18 blocks) |
| `tree-checkers-reading.zip` | `tree-checkers-reading/wscan.cpp` | `6491a13f72bf` | 5041 | 35 | C++ | C12: scan of 1,186 streams (largest scale and weight, forms of the lines) | [C] [T] | exact; a number of more than 18 digits is counted as a line not in the strict form |

The archives (as of this report):

| archive | sha256 | bytes |
|---|---|---|
| `structure/bstar-orbits.zip` | `685feb5895d781128543020dc9719e8d692b974280301099ab338fe180e89f56` | 129,472 |
| `structure/census-below-4724.zip` | `c55928072a7debc466db2188f8f7f1e95565004df334bdaad10494108c35043a` | 146,820 |
| `structure/code-and-data.zip` | `a3ba176e7cfb978c9ba6f2d4228f2d4d61a77bd66715c3f4d19623993b08e428` | 253,242 |
| `structure/direct-branch-test.zip` | `8b4854e6260e04fd0ff8c9899d7d6ae062291bb67c2dfce1f35f2bc1bba1f230` | 790,546 |
| `structure/expected-runJ.zip` | `45d2b8240744ae9403bdc63b77eb27182da2981756ec3636fe5d82fe1646d585` | 509,338 |
| `structure/expected-runK.zip` | `e63e43e862032575e10c71bae45a368c840876b191768965feb0642f196c9e78` | 3,084,381 |
| `structure/kind-test.zip` | `c7a055024f5e9dc0385f6bec76aee2d2bd2eb4a546a91eb8b9be0363d05d7ea1` | 8,634 |
| `structure/lift-lemma-code.zip` | `97da0d3dee5086b7334f7779b8133c6dbb6f537b81e0162dcf58170b29f2e363` | 2,518 |
| `structure/omega-lower-bound.zip` | `9fd8e1f87ebccac62dc4cd37d91f58b728b668e71fcfb3c335d587fd9b335594` | 30,589 |
| `structure/pair-classes.zip` | `a59fdc2496be31a2986d2458ae2f7dbba750ae2fd7838aabcd3b634236c6697e` | 44,526 |
| `structure/paper-kinds-test.zip` | `838932145747022b51b2edc24b3b65fc82247a2ad789db193da103738a71cf61` | 80,869 |
| `structure/predictions-list-mode.zip` | `e70d2646f43bec76bb0d574825f722b000499471ad8b4c3b8ca1dc9738f7829e` | 336,456 |
| `structure/qbar-test.zip` | `e0e2fc3c2bf90f8ede7230d15c61c0f3484b10e2ecebd8d64b399863aa7420cf` | 13,688 |
| `structure/runJ-record-check.zip` | `2972ba31baa77cd3811dc223c95966179ccba4dcd48d08afa4a3b9ca243f1042` | 9,248 |
| `structure/runK-record-check.zip` | `a3bfd02f9e16b523b0b4232ec5f525570f431c2bf388dc7b6f947172e383dd8d` | 35,407 |
| `structure/solvers-integer-ranges-reading.zip` | `4a4ab5be64fa0e23b521401f9c9d33c595e64c4bda11ca88e597244643bba4bf` | 68,328 |
| `structure/theorem-E-logs.zip` | `bae08c86d674eb90cfecabebc08e19702e8714423e0c819c41c5ef971e631227` | 13,525 |
| `structure/theorem-E-nodes.zip` | `d77676025c1a671d3e0a256ba03f0260f6f46f74f5c2986757cdfdf107af6289` | 90,896 |
| `structure/theorem-F-nodes.zip` | `5d1ed0379bb1cc4c685f1f8877a505206fb05fc7b571ba2c8727d4ee1e6adbf9` | 262,396 |
| `structure/tree-checkers-reading.zip` | `66b281efbb9e291bfcc02b843fff43938c03e7fb3f14402fa4932c8356d94c85` | 122,696 |
| `structure/universal-nodes-D.zip` | `09e2e3b22abfeee26d2686bf0aed74ef561426e72aaa2d20b1be52cf24d8be33` | 586,145 |
| `structure/universal-nodes-UV.zip` | `99c87f6dc94fca18a964eed99b8e8fa86e4db891b96942e1249639affbf18880` | 15,515 |

Two files that the pipeline of the expected sets used and that were in no archive of `structure/` until this report (46 archives searched, script `t9d`; now in `structure/integer-ranges.zip`, directory `not-in-folder/`):

| file | sha256 | bytes | what it is |
|---|---|---|---|
| `nbhd_g.cpp` | `b1e97e9dbaad94f8aad0c5a9f083f7242766739726b03d1f42f1ee16d37facbe` | 7,317 | `nbhd.cpp` of `structure/predictions-list-mode.zip` with the option `ntb` (13 lines added, 3 lines changed into 5; 78 lines against 63; the diff is in the archive) **[T]** |
| `d5canmap.cpp` | `a21be0b1c2d70c7d6b8739ae4ef679a3c587b0eda9a7d5cc11ad212387c1d6f7` | 20,764 | the solvers agent's `d5orbits.cpp` (sha256 `7b58573f8fe6cc417f208d228f1476ddee0730ba4e7c4a0cf1444c2063737eb0`, the same file in its code versions 5, 6, 6.1, 6.2 and 7) with one statement added by `mk_d5canmap.py`, which writes the canonical form of every input line to a second file **[T]** |

**Programs added because of version 2 of the outline.** Version 2 widens C9 to the table φ of the search and to every Computation that the table `tab:comp` of the paper assigns to it. Added for this reason: `mosc.cpp` (`comp:C:phi`); `rulecheck.cpp` (`comp:F1:zero`); the count of the symmetries of the reference top in `orbitsD.py` (`comp:F1:tops`); `dump_gensE.py` and `pkinds.cpp` (`comp:F2:Q4`); `fdescr.py` (`comp:F2:F`); `fswap.py` and `swapD.py` (the exchanges, `comp:F2:Fswap` and `comp:F1:Dclass` (ii)). Version 2 also states the record conditions of C7; they are computed by `recJ_compare.py`, which was in the list before. The parts of C9 that version 2 adds and that are not mine: the hypothesis (R2), the four classes of type B, the children under rule (L), and the producer of the table φ.

**Programs of mine that are in an archive and behind no claim** are named in Section 6.

---

## 2. Arithmetic, program by program

Line numbers are those of the published members. "Exact for every input" means: every fixed-width value is bounded by a constant of the problem, whatever the input file holds, or the program refuses the input.

### 2.1 The record programs (C6, C7)

- **`kind_test.cpp`** **[C]**. No floating point. A partition is 62 characters, each tested to be 0-9 or a-z, so a block number is at most 35; the tables indexed by a block number have 64 entries. Masks of 62 bits in 64-bit words. The counts of the systems (1,666,560), of the patterns (208,320) and of the planes (1,240) are tested at the start and the program stops if one is wrong. `__builtin_ctzll` is applied to a mask of 12 labels, never to 0. Exact for every input.
- **`qbar_test.cpp`** **[C]**. The same construction; at the start it tests that every mask of a system has 12 labels. Exact for every input.
- **`etest.cpp`** **[C]** **[T]**. No floating point. In `norm30` (line 14) an array of 64 integers is indexed by a character that is a block number plus 40; for a block number of 24 or more this is outside the array, and nothing tests it (**F1**). The characters of an input line are not tested either. With partitions renamed to the block numbers 16 to 23 the answers are right; with the block numbers 24 to 31 the program aborts ("stack smashing detected"), and the build with the sanitizer names line 14. **In the two records every line is 62 characters of 0-9 and a-z in the order of first appearance, with 5 to 11 blocks; the largest block number is 10** **[T]**. Exact in the runs; margin 10 against 23.
- **`ftest.cpp`** **[C]**. Characters tested; an array of 128 entries indexed by a character; the arrays of 8 entries are guarded by a test of the number of blocks. The order 9,999,360 of GL(5,2) is tested. A flag shared by the threads is written without a lock; every element found is verified afterwards, so the answer does not depend on it. Which of the 48 elements is printed as the witness of a partition of kind F does depend on it (**F7**; two runs with 1 thread give the same file, two runs with 4 threads do not **[T]**). Exact for every input.
- **`recK_compare.py`, `recJ_compare.py`, `levels_by_name.py`** **[C]**. Python integers and fractions in every comparison; floating point only in printed decimals. `recK_compare.py` stops (assert, line 37) unless each of the four outputs has exactly the representatives of the record; `recJ_compare.py` does the same (line 25).
- **`derived_check.py`** **[C]**. Line 16 compares printed decimals with exact values with a tolerance of 10^−6: floating point in a decision (**F12**). No claim uses the decimal columns that it checks.
- **`merge_check.py`** **[C]**. Strings, hashes and Python integers.

### 2.2 The expected sets (C5, C7)

What the claims take from the expected sets is the comparison with the record: every line of the expected file was compared exactly with the record (representative, K_5, 13440 H_5, ω_5, stabiliser order, orbit size, kind), with no difference on 1,107,063 and on 165,811 lines **[L]**. An arithmetic error in the pipeline would have had to produce the same line as the engine and the record. For this reason the generators of the lists that the pipeline only reads (the 20,163 orbits of B*, the orbits of kind E, the orbits without a name) are not audited here (Section 6).

- **`select_A.py`, `mk_expected_585.py`, `mk_expected_runJ.py`** **[C]**. Fractions and Python integers; floating point only in the printed table of levels. `select_A.py` reads two files in parallel and stops at the shorter one; it prints the number of lines read.
- **`nbhd_g.cpp`** **[C]** **[T]**. Block numbers of the input are not tested (an array of 64 entries; a number of 64 or more is read out of bounds: sanitizer, line 12). **A candidate with fewer than 2 or more than 20 blocks is dropped without a message (line 55)** (**F4**). 16-bit sums of absolute value at most 124; S and W below 124 · 2^19 in 64 bits; the comparisons with the floor in 128 bits (largest term below 2^53). **The inputs of the two runs (37,623 and 4,977 lines) have 63 fields on every line and block numbers of at most 9, so at most 10 blocks, and a neighbour has at most 11** **[T]**. Exact in the runs; margin 11 against 20. The added lines of the option `ntb` are a test for a top-blind partition: a table of the 1,240 planes (the program stops unless there are 1,240) and arrays of 16 and of 3 entries whose indices the code bounds. A candidate above the floor that is top-blind is counted and not written; the count is printed (3,164,929 and 431,627 in the logs of the two runs **[L]**).
- **`d5canmap.cpp`** **[C]** **[T]**. Not my program in origin. The input is tested (62 characters of 0-9, a-z; pair-free; the file must open), more than 40 blocks stop the program, every map used is verified to be a group element, and the test "above f" is in 128-bit integers. Floating point (`double`) occurs in the printed columns and in the keys of the printed summary of levels (`llround(H*1e6)`); my scripts read the integer columns only **[C]**. On 400 lines the outputs with 4 threads, 1 thread and `threads=0` are identical, and the build with the sanitizer gives the same file with no finding **[T]**.
- **`dcount.cpp`** **[C]** **[T]**. The group has 1,008 elements exactly (printed). 128-bit integers; the shift `1 << (24 − m)` needs m ≤ 24, and m is read from the file without a test (sanitizer with m = 30: "shift exponent −6 is negative"; the plain binary gives no message). Arrays of 64 entries indexed by block numbers from the file. Floating point only in the printed average. **In the runs m ≤ 17 and the block numbers are at most 16** **[T]**. Exact in the runs.
- **`komega.cpp`** **[C]** **[T]**. 16-bit sums of absolute value at most 124; an array of 256 entries indexed by a block number from the file (a number of 300: a wrong line and an abort at the end; the sanitizer names line 16); the number of sign classes 2^(m−1) and the sums in 64 bits. **In the runs: block numbers at most 16, m ≤ 17, 63 fields on every line of the two tables** **[T]**. Exact in the runs.
- **`predict.cpp`** **[C]**. No data input. Arrays of 14 and 15 bytes for the partitions of level 3; counters in 64 bits; floating point only in printed columns.

### 2.3 The enumeration of Proposition O2 (C8)

- **`omres.cpp`** **[C]** **[T]**. No floating point. Modes `enum` and `count` read no data: the table of the 2,688 maps is filled without a test of its length, and the number is exactly 2,688 (printed as "group order 2688"); the sums are at most 16,384 · 56 in 64 bits; all shifts are by 0 to 14. Exact for every input. Mode `check` reads two files: a block number indexes an array of 256 entries without a test, and m is used as a shift of a 128-bit integer. With a block number of 300 in one line the plain binary prints "violations 0, 0, skipped 0" and ends with exit status 0; the build with the sanitizer names line 117 and reports a violation (**F5**). **In the runs: block numbers at most 16 and 12, m at most 17 and 13, S_5 ≤ 3,328,768, W ≤ 1,171,968** **[T]**. Exact in the runs.
- **`frontier.py`, `verify_examples.py`** **[C]**. Fractions in every comparison; floating point only printed.

### 2.4 Case lists, class nodes, tables (C9)

- **`pairs6.cpp`, `qtop6.cpp`, `dpat6.cpp`, `epat6.cpp`, `rulecheck.cpp`** **[C]**. No data input. Label sets are masks of 126 bits in 128-bit integers (bit index 2(a−1)+b ≤ 125), at level 5 masks of 62 bits in 64-bit words. Each of the four list programs tests the counts of its objects at the start and stops if one is wrong (`pairs6`: 208,320 patterns for every g; `qtop6`: 1,240 planes, 8 tops; `dpat6`: 1,240 planes, 8 tops, 48 class labels; `epat6`: 1,240 planes, 208,320 patterns, 161,280 images of Q4*). `rulecheck` prints its counts (1,666,560 systems, 208,320 patterns, 8 systems for every pattern) and tests none of them; it prints "RULECHECK OK" only if exactly 8 systems have the reference pattern and none of them has another rule. The counters of the pairs tested are 64-bit (largest: 708,526,080). Exact.
- **`gpat6.cpp`** **[C]** **[T]**. As above; the number of blocks of the first pattern is tested (at most 16). The characters of the argument FIRST are not tested: a character outside 0-9, a-z and the dot gives a negative index (sanitizer: line 49, index −22) and, in the plain binary, a result of 0 cases with exit status 0 (**F6**). The runs use the two strings of `F1.txt` and `F2.txt` (8 blocks, characters 0 to 7). The counter of mode X reaches 19,838,730,240 in 64 bits. Exact for arguments over the alphabet.
- **`orbitsD.cpp`** **[C]** **[T]**. The generator file is read without a test of the number of generators or of the indices (a position of 126 is written to the terminator of a string; larger ones are out of bounds); a line of the list that has not 126 characters stops the program (exit status 2); images outside the list give exit status 4. Exact for the generator and list files that my programs write.
- **`mosc.cpp`** **[C]** **[T]**. The argument e is not tested: an array of 16 entries holds 2^e values, so e ≤ 4; e = 5 aborts. The table entries are bytes of at most 15. The runs are e = 3 and e = 4. Exact for e ≤ 4.
- **`pkinds.cpp`** **[C]**. Integers bounded by constants; characters tested ("BAD" for a token that has not 62 characters).
- **The Python programs** `orbits6.py`, `orbitsD.py`, `mk_classes.py`, `mk_uv.py`, `uvcheck.py`, `dump_gens.py`, `swapD.py`, `mk_dnodes.py`, `dcheck.py`, `dump_gensE.py`, `mk_enodes.py`, `swapcheck.py`, `dump_gensF.py`, `mk_fnodes.py`, `fswap.py`, `fdescr.py`, `halfplaced.py` **[C]**: Python integers, strings and sets; no numpy, no floating point, no division other than the whole-number division `i // 2` of a label index (scan in `t9b`). `fswap.py` uses a random generator only to choose 20 further cases to test.
- **`echeck.py`, `gcheck.py`** **[C]**: numpy arrays of 16-bit integers hold only parities (0, 1), block numbers (−1 to 15), and the marks 99 and −100 − i with i < 6; arrays of 64-bit integers hold directions below 64 and row numbers below 1,666,560. The operations are `|`, `^`, shifts by at most 2, `2*(x−1)+b`, minimum, maximum and comparison. No value can leave its type.

### 2.5 The three checks that the claims name

- **`logs_vs_list.py`** (C5, C7: the header fields and the root lines of all logs against the list file) **[C]**: Python integers and strings; the comparison "above the floor" is `N4*448*TQ > TP*2**30` in Python integers.
- **`dbcheck.cpp`** (C5, C7: the branch for nodes with more than 16 blocks) **[C]**: no floating point; 16-bit sums of absolute value at most 63; sums over the 2^m kept sets in 64 bits (below 2^m · 63, so m ≤ 57); comparisons in 128 bits; arrays of 64 entries for block numbers of at most 61 (tested by the decoder). The nodes of the dumps have 17 and 18 blocks **[L]**.
- **`wscan.cpp`** (C12: the scan of 1,186 streams) **[C]**: counters in 64 bits; a number is read with `atoll` only after a test that it has at most 18 digits; a longer number makes its line "not strict", which the output counts.

### 2.6 Floating point: all places

| program | where | in a decision? |
|---|---|---|
| `derived_check.py` | line 16, tolerance 10^−6 | **yes**; no claim uses it (F12) |
| `d5canmap.cpp` (solvers' `d5orbits.cpp`) | printed columns; keys of the printed summary of levels | no; the test "above f" and the order of the output are exact |
| `canon5.py` (`predictions-list-mode.zip`; behind no claim) | `N4`: a matrix product in 64-bit floating point, then `rint` and a sum | yes, in the choice of the best hyperplane; exact, because every entry is an integer of at most 15 and every sum is below 2^53 **[C]**; equal to an integer evaluation on 6,150 partitions **[T]** |
| `dcount.cpp`, `predict.cpp`, the compare scripts, the table scripts | printed decimals | no |
| `scan_roots.py` (`tree-checkers-reading.zip`) | a limit in seconds that selects which roots are scanned | no (it selects the sample, not a result) |

---

## 3. Degenerate options and inputs

### 3.1 The tests **[T]**

Scripts `t1` to `t9d` with their outputs are in the archive. In each row "refuses" means an exit status other than 0 with a message.

| program | no file, unreadable, empty | cut in the middle of a line | wrong character or number | threads 0, 1, 64, invalid | output cannot be opened |
|---|---|---|---|---|---|
| `kind_test`, `qbar_test` | refuses (exit 2) | refuses (cut inside the 62 characters); a line cut after them is counted | refuses | output identical | refuses |
| `etest` | **"0 partitions", exit 0** | **the line is skipped without a message** (also every line with a tab or a carriage return) | **a line with `A` is tested as a partition** | identical | **exit 0, no message, no file** |
| `ftest` | **"partitions: 0", exit 0** | line skipped without a message | line skipped | identical on a sample without a partition of kind F; **the witness of a partition of kind F differs from run to run with 4 threads** (F7) | crash |
| all four record programs | **a read error is taken for the end of the file: 79 of 200 partitions, exit 0** (F2) | | | | |
| `recK_compare.py`, `recJ_compare.py` | stop (assert or exception) if an output is empty or a line short; with an empty expected file `recK` ends with "DIFFERENCES" and exit 1 | | | | **`recJ` prints "RESULT: DIFFERENCES" and exits 0** |
| `omres enum`, `count` | no data input | | | stdout identical; columns 1 to 3 of the table identical; **columns 4, 5 differ from run to run** | crash |
| `omres check` | **"lines 0: ... 0 ... 0 ... 0", exit 0** | **a cut line of the first file is not noticed** | block number 300: **no message** (plain); a changed S_5, W, m or a moved label: violation, exit 2; **the pair-free flag is not used** | | |
| `komega` | **empty output, exit 0, no message** | **a wrong line, exit 0** | block number 300: wrong line, then abort | | crash |
| `verify_examples.py` | with a `komega` that writes nothing: **"examples: 0 ... different: 0", exit 0** | | | | |
| `pairs6`, `qtop6`, `dpat6`, `epat6`, `gpat6` (modes T, D, Q, E, S) | no data input | | `dpat6 D` and `dpat6 DTX` **run as DT**; **`epat6 E` and `gpat6 FIRST ''`: "tested 0; written 0", exit 0**; `gpat6` with `A` in FIRST: **"written 0", exit 0** | lists byte-identical | `dpat6`: crash; the four others open the file in the same way **[C]** |
| `gpat6` mode X | | | | **same set of cases, other order and labels** (F7) | |
| `orbitsD` (C++) | list missing or empty: **"cases: 0 ... classes: 0", exit 0**; generator file missing, empty, cut: refuses | list: refuses | **0 generators: exit 0, every case its own class**; a wrong index: exit 4 | | crash |
| `orbits6.py`, `orbitsD.py` | empty list: **"0 ... classes: 0", exit 0**; missing: exception | exception | **a list with a part of its lines: the number of images outside the list is printed (2,698; 1,984), exit 0** | | |
| `mk_dnodes.py`, `mk_fnodes.py` | **an emptied class file: "classes 0", or a main file of 88 nodes, exit 0** | | | | |
| `mk_enodes.py` | emptied class file: stops (assert 80) | | | | |
| `dump_gensF.py` | **empty stabiliser file: 6 generators, exit 0** | | | | |
| `echeck.py`, `dcheck.py` | empty or cut list: "MISMATCH" (**exit 0 always**); `dcheck` with a g that has no cases and an empty list: "OK" (0 = 0, true) | | a g outside the list: "MISMATCH" | | |
| `uvcheck.py`, `halfplaced.py` | **no node files or an emptied one: "OK" with "nodes 0"** | | | | |
| `mosc` | no argument: crash | | e = 0 or a word: runs with e = 0, exit 0; e = 5, −1: abort | | |
| `nbhd_g` | **"inputs 0 ...", exit 0** | **the cut line is used as a partition** (missing numbers read as 0) | block number 70: out of bounds; **more than 20 blocks: dropped** | same set of lines, other order | crash |
| `dcount` | **"lines 0", exit 0** | **"lines 770", exit 0** | second file shorter: **"lines 2000", exit 0**; second file shifted by a line: refuses (exit 2) | identical | crash |
| `d5canmap` | **no input file or an empty one: "D5ORBITS OK", exit 0**; missing file: refuses | refuses | not pair-free, wrong character, denominator 0: refuses | identical | refuses |
| `dbcheck` | **"lines N 0 ...", exit 0** | refuses | wrong tag: refuses | | |
| `logs_vs_list.py` | no list archives: exception; **no run archive: an empty line of totals, exit 0** | | | | |
| `wscan` | **all fields 0, exit 0** | counted as a line not in the strict form | a number of 23 digits: line not strict | | |
| the four job scripts | **no `set -e`: the last line ("JOB ... DONE") is printed whatever happened** **[C]** | | | | |

My programs have no shards and no pieces. The only options that select a part of the work are the modes of the list programs and the list of normals g of `dcheck.py`; they are in the table.

A thread count of 0 in the variable `OMP_NUM_THREADS` is refused by the OpenMP library with a message, and the program runs with the default number. None of my programs takes a thread count on its command line except `d5canmap` (`threads=0`: runs, identical output).

### 3.2 The findings

None affects a run. For each: what protects the runs of the claims.

| | finding | marks | the runs |
|---|---|---|---|
| **F1** | `etest.cpp`: array read out of bounds for a block number of 24 or more; characters not tested | C T | both records: largest block number 10, all lines valid **[T]** |
| **F2** | `kind_test`, `qbar_test`, `etest`, `ftest`: a read error is taken for the end of the file | T | the summaries of all four programs name 1,107,063 and 165,811 partitions; the compare scripts stop unless every output has exactly the representatives of the record **[L]** **[C]** |
| **F3** | a missing, empty or unreadable input gives a line with zero counts and exit status 0: `etest`, `ftest`, `komega`, `omres check`, `orbitsD`, `orbits6.py`, `orbitsD.py`, `nbhd_g`, `dcount`, `d5canmap` ("D5ORBITS OK"), `dbcheck`, `wscan`, `logs_vs_list.py`, `uvcheck.py` ("UVCHECK OK"), `halfplaced.py`, `verify_examples.py`, `mk_dnodes.py`, `mk_fnodes.py`; `etest` and `ftest` skip a line that they cannot read without a message | T | the count fields of Section 4 |
| **F4** | `nbhd_g`: candidates with more than 20 blocks dropped without a message; a cut input line is used as a partition | C T | inputs: 63 fields on every line, at most 10 blocks **[T]** |
| **F5** | numbers read from a file and used without a test of their range: block numbers in `omres check` and `komega` (256), in `nbhd_g` and `dcount` (64); m in `dcount` (24); the indices of the generator file of `orbitsD`. `omres check` and `komega` do not notice a cut line; `omres check` reads the pair-free flag and does not use it | C T | block numbers at most 16, m at most 17, 63 and 5 fields on every line of the tables **[T]**; the formulas are checked on every line, pair-free or not |
| **F6** | options not tested: `dpat6` takes a mode of one or three letters for DT; `epat6 E` and `gpat6 FIRST ''` print a clean log with 0 cases; `gpat6` with a character outside the alphabet in FIRST gives 0 cases without a message; `mosc` does not test e | T | the stored logs name the mode and show the numbers of patterns tested, which are products of constants (Section 4) |
| **F7** | outputs that depend on the thread schedule: (a) columns 4 and 5 of `pairs.txt` (the example of a pair); (b) the order and the labels of the four lists of `gpat6` mode X, hence the choice of the class representatives of F1F1, F1F2, F2F1, F2F2; (c) the order of the lines of `nbhd_g`; (d) the witness (columns 2 to 8) that `ftest` prints for a partition of kind F, one of 48 elements, hence the files `fswap_*_ftest.txt` and `fswap_*_query.txt` of the exchange of Theorem F | T | (a) columns 1 to 3 identical in six runs; the 1,940 examples of the published file were checked against the definition. (b) the same set of cases in every run (2,972, 2,876, 2,876, 2,972); `orbitsD` on the published lists gives the published class files; any representative of a class serves. (c) the lines are reduced to orbits afterwards. (d) the answers F1, F2, NONE are the same in every run, and `ftest` verifies a witness before it prints it **[C]**; the log of the exchange (the class of every exchanged case) is reproduced line by line; no script compares a witness |
| **F8** | exit status: `etest`, `echeck.py`, `gcheck.py`, `orbits6.py`, `orbitsD.py` end with 0 whatever they found (the two orbit programs in Python print the number of images outside the list and do not test it; the C++ program does); `recJ_compare.py` prints "DIFFERENCES" and ends with 0; `rulecheck` ends with 0 when it prints "RULECHECK FAILED" because the number of systems is not 8 **[C]** | C T | the result lines of the stored logs (Section 4) |
| **F9** | `orbitsD` with 0 generators, or `dump_gensF.py` with an empty stabiliser file: exit status 0 and more classes; the log of `orbitsD` does not print the number of generators | T | fewer maps give more classes and lose no case: every class node is the node of a case of the list. The stored generator files are reproduced byte for byte (48 stabiliser elements each for F1 and F2) **[T]** |
| **F10** | the output file is opened without a test in `ftest`, `omres`, `komega`, `dpat6`, `orbitsD`, `nbhd_g`, `dcount` (crash) and in `etest` (no message, exit status 0, no file) | T | a crash is noticed; a missing output of `etest` stops the compare script |
| **F11** | `nbhd_g.cpp` and `d5canmap.cpp` were in no archive of `structure/` | T | both are in the archive of this report, with their derivation from published files |
| **F12** | `derived_check.py`: floating point in a comparison | C | no claim uses it |
| **F13** | `mk_dnodes.py` and `mk_fnodes.py` do not test the number of classes that they read; for the class runs of `orbitsD.py` on DT, QD, TT no terminal output is stored | T L | `logs_mk_dnodes.txt`: 33, 21, 124 nodes; `logs_mk_fnodes.txt`: 100 and 96; the three class runs repeated: 0 images outside the list, class files identical **[T]** |

---

## 4. The runs behind the claims and their fields

For every stored run: the stored log, the field that shows that the work was done with its value, where the expected value comes from, and what reads the field. "No script" means that the line was read by a person or by me for this audit **[L]**, and by no program. The quoted lines were searched in the stored logs by a script (`tests/chk_fields.py`): all are there, except three that are written here in a short form (`QUERY c c'`; the cases and the classes of the four lists of Theorem E).

| claim | run | stored log | field and value | expected value from | read by |
|---|---|---|---|---|---|
| C6 | the four record programs on the record of run K | `runK-record-check.zip`, `logs_realK.txt` | "representatives: 1107063, distinct: 1107063"; "KIND TEST: 1107063 partitions: TOP 0, QBAR 20163, D 1086879, NONE 21"; "QBAR TEST: 1107063 partitions ... 20163 PASS"; "E TEST: 1107063 partitions: E 15"; "partitions: 1107063 ; F1 1, F2 1"; "orbits in both: 1107063"; "expected, not recorded (missing): 0; recorded, not expected (new): 0" | the number of lines of the record (sha256 of the record in the first lines of the log) | `recK_compare.py`: stops unless each output has exactly the representatives of the record; compares every line with the expected file; exit status 1 on a difference. The count lines: no script |
| C5 | the merge of the two copies | `logs_merge_check.txt` | "exceptions5.txt: 1107063 orbits; representatives = those of the 76 orbit files, as a set: True"; "MERGE CHECK PASSED" | the 152 archives with their sha256 | the script itself |
| C7 | the four record programs on the record of run J | `runJ-record-check.zip`, `logs_runJ.txt` | "recorded_reps.txt (165811 lines)"; "KIND TEST: 165811 partitions: TOP 0, QBAR 20163, D 145635, NONE 13"; "QBAR TEST: 165811 partitions"; "E TEST: 165811 partitions: E 11"; "partitions: 165811 ; F1 1, F2 1"; "my output = J.kind of the zip, byte for byte"; "orbits in both: 165811" | the number of lines of the record | `recJ_compare.py` stops unless each output has exactly the representatives of the record; `job_runJ.sh` compares three of my outputs with the orchestrator's files by `cmp`. The result line of `recJ_compare.py`: no script (F8) |
| C5, C6 | expected set of run K | `expected-runK.zip`: `logs_job_585_D.txt`, `logs_mk_expected_585.txt`, `logs_dcount_585.txt` | "family-A lines 7311732; selected ...: 37623"; "inputs 37623 ... distinct partitions with K_5 > K0: 8916288"; "8916288" (lines of the file); "input: 8916288 leaves"; "orbits under G_5: 1086879"; "KIND TEST PASSED: 1086879 partitions: TOP 0, QBAR 0, D 1086879, NONE 0"; "B* orbits read: 20163; equal to the census list ...: True"; "1107063 orbits"; "check 1 ... True (165811 vs 165811)"; "check 2 ... True (78 levels, 1086879 orbits vs 1086879)"; "check 3 ... True"; "RESULT: ALL CHECKS PASSED"; `dcount`: "lines 7311732 ... not in normal form or mismatched 0"; "floor 18739679/3968: kind-D orbits 1086879, from 37623 family-A orbits" | the second count through stabiliser orbits (`dcount`): 37,623 family-A orbits and 1,086,879 orbits of kind D on both routes; then the record | `mk_expected_585.py` reads the orbit file and the histogram of `dcount` and compares the counts (checks 2, 3). The lines of `nbhd_g` and `d5canmap`: no script; the numbers chain (37,623; 8,916,288 three times; 1,086,879 three times) |
| C7 | expected set of run J | `expected-runJ.zip`: `logs_job_runJ_D.txt`, `logs_mk_expected_runJ.txt` | "selected ...: 4977"; "inputs 4977 ... distinct partitions with K_5 > K0: 1223904"; "1223904"; "input: 1223904 leaves"; "orbits under G_5: 145635"; "KIND TEST PASSED: 145635 partitions ... D 145635"; "165811 orbits"; "check: part above 4724 ... True (148690 vs 148690)"; "check: kind D per ... level equals the count through stabiliser orbits (dcount): True (47 levels, 145635 orbits vs 145635)" | `dcount`: "floor 2342783/496: kind-D orbits 145635, from 4977 family-A orbits" | `mk_expected_runJ.py` (the two checks); the other lines: no script |
| C8 | the enumeration | `omega-lower-bound.zip`, `logs_enum.txt` | "group order 2688"; "canonical pair-free level-3 partitions (orbits under G_3): 27329; sum of orbit sizes: 65766991"; "configurations (canonical P, merge): 1456597; distinct pairs (eR, W18): 1940"; second mode, without the symmetry: "pair-free level-3 partitions: 65766991" | 65,766,991 by the direct count of the second mode; the table of Verifier 2 | no script; the table was compared with Verifier 2's by Verifier 2 |
| C8 | the two formulas on the family-A tables | `logs_check_familyA.txt` | "lines 7311732: H_5 formula violations 0, omega_5 formula violations 0, skipped 0"; "lines 2130372: ... 0, ... 0, skipped 0" (together 9,442,104) | the numbers of lines of the two tables | exit status 2 on a violation; the counts: no script |
| C8 | examples and the row used | `logs_verify_examples.txt`, `logs_frontier.txt` | "examples: 1940 (one per distinct value pair); not pair-free: 0; ... different from the formula: 0"; "distinct (H_5, omega_5) pairs: 1940 ... max K_5 = 2351283/496 ... equals M: True" | 1,940 | no script |
| C9 | Lemma 0 (`comp:F1:zero`) | `lift-lemma-code.zip`, `logs_rulecheck.txt` | "systems 1666560, patterns 208320; systems per pattern: 8 systems: 208320 patterns"; "systems with the pattern pi_0: 8; with a different mixture rule: 0"; "RULECHECK OK" | constants | the program prints OK only for 8 and 0 |
| C9 | pairs and their classes (`comp:F1:PP`) | `pair-classes.zip`: the list `pairs6_out.txt` (1,528 lines), `logs_orbits6.txt` | "nodes: 1528 ; images that are not in the list (must be 0): 0"; "classes under the stabiliser of (T_32, pi_0): 14" | Verifier 2's enumeration | no script |
| C9 | triples and their classes (`comp:F1:UV`) | `universal-nodes-UV.zip`: `logs_qtop6.txt`, `logs_orbits_uv.txt`, `logs_uvcheck.txt` | "consistent (plane, top, identification) triples: 128"; "nodes: 128 ; images that are not in the list (must be 0): 0"; "classes ...: 5"; "nodes read: 22464; root not among the B* representatives: 0; nodes covered by more than one triple: 0" | Verifier 2's enumeration | no script |
| C9 | lists of Theorem D (`comp:F1:Denum`) | `universal-nodes-D.zip`: `logs_dpat_rerun.txt`, `logs_dpat_DD.txt`, `logs_dcheck.txt`, `logs_dcheck2.txt` | "mode DT: pattern pairs tested 14760960; consistent cases written 60672"; QD: 14760960, 4608; TT: 307520, 1616; QT: 307520, 128; "DT identical to the list used" (and QD, TT, QT); "mode DD: pattern pairs tested 708526080; consistent cases written 2345472"; second implementation: "cases found 4608 ... only here 0, only in the list 0", "DCHECK OK" for QD, DT and for DD with g = 1, 2, 3, 4 (737,024 three times and 4,800) and a part of five further g | pairs tested: 31 · 1,240 · 8 = 307,520, times 48 = 14,760,960, times 48 = 708,526,080 | the job script compares the lists by `cmp`; `dcheck.py` prints OK or MISMATCH (exit status always 0); the lines: no script |
| C9 | classes of Theorem D (`comp:F1:Dclass`) | `logs_orbitsD_DD.txt`, `logs_swap_DD.txt`, `logs_mk_dnodes.txt`; **no stored output for the class runs on DT, QD, TT** (F13) | "cases: 2345472 ... distinct (g, node): 2345472 ; images that are not in the list (must be 0): 0"; "classes: 195"; 195 lines "QUERY c c'"; "DT ...: cases 60672, classes 33, nodes written 33"; "QD ...: cases 4608, classes 21, nodes written 21"; "DD ...: cases 2345472, classes 195, nodes written 124" | the numbers of lines of the lists; 33 + 21 + 124 = 178 | `mk_dnodes.py` stops unless the exchange has 195 entries and is an involution; the numbers of classes: no script |
| C9 | lists of Theorem E (`comp:F2:Elists`) | `theorem-E-logs.zip`, `logs_epat6.txt`; `theorem-E-nodes.zip`, `logs_echeck_E?.txt` | "mode ET: second patterns tested 307520; consistent cases written 16"; ED: 14760960, 384; EQ: 6457920, 208; EE: "orbit of Q4* under the level-4 group: 161280 partitions", 309980160, 3880; "list dpat_ET.txt reproduced byte for byte (16 cases)" (and the three others); "ECHECK OK" four times | 31 · 208,320 = 6,457,920; 31 · 62 · 161,280 = 309,980,160 | the rerun script compares by `cmp`; the lines: no script |
| C9 | classes of Theorem E (`comp:F2:Eclasses`) | `theorem-E-nodes.zip`, `logs_orbitsE.txt` | for ET, ED, EQ, EE: "cases: 16 / 384 / 208 / 3880"; "images that are not in the list (must be 0): 0"; "classes: 1 / 6 / 13 / 60"; "class files reproduced" | 1 + 6 + 13 + 60 = 80 | `mk_enodes.py` stops unless there are 80 different nodes |
| C9 | lists of Theorem F (`comp:F2:Flists`) | `theorem-F-nodes.zip`: `logs_gpat6_F.txt`, `logs_gcheck_TD.txt`, `logs_gcheck_QEX.txt` | "stabiliser of FIRST in G_5: 48 elements" (twice); for each of F1, F2: mode T 307520, 16; D 14760960, 384; Q 6457920, 288; E 309980160, 192; X 19838730240 with 2972 and 2876 cases; "GCHECK OK" 6 and 10 times | 31 · 639,959,040 = 19,838,730,240 | no script |
| C9 | classes of Theorem F (`comp:F2:Fclasses`, `comp:F2:Fswap`) | `logs_orbitsF.txt`, `logs_mk_fnodes.txt`, `logs_fswap.txt` | twelve lists, each with its number of cases, "images that are not in the list (must be 0): 0" and its classes (1, 6, 12, 1, 21, 18, twice); "main file: f_class_nodes_100.nodes.txt (100 nodes)"; "f_class_nodes_96.nodes.txt (96 nodes); not needed: lines 24, 25, 83, 84"; "image cases that are not in the list ...: 0"; "well defined on classes: True ; a bijection of the classes: True" | Verifier 2's enumeration | `mk_fnodes.py` stops on its asserts (first member in the reference position, nodes different); the numbers: no script |
| C9 | the table φ (`comp:C:phi`) | `code-and-data.zip`, `logs_mosc.txt` | "e=4: 32768 subsets" and the rows by size; "violations of mosc >= min(\|S\|,2): 0" | 2^15 = 32,768 | no script |
| C9 | half-placed directions of the class nodes | `paper-kinds-test.zip`, `logs_halfplaced.txt` | the number of nodes of every file (5, 14, 33, 21, 124, 1, 6, 13, 60, and the files of Theorem F) with "nodes where the half-placed directions are not exactly these: 0" | the numbers of class nodes | no script |
| C5, C7 | the logs against the list file | `solvers-integer-ranges-reading.zip` (the log of `logs_vs_list.py`) | the line of totals: 1,742 logs and 501,285 root lines in 540 archives, no difference; for runs K and J 281 logs | the list files | no script; reported in `structure/solvers-integer-ranges-reading.md` |
| C5, C7 | the branch for nodes with more than 16 blocks | `direct-branch-test.zip`, the logs of the jobs | the numbers of lines of the dumps by kind and the counts of the report (40,202 nodes in each copy of run J) | the engine's own counts | no script; reported in `structure/direct-branch-test.md` |
| C12 | the scan of 1,186 streams | `tree-checkers-reading.zip`, `logs_scan_summary.txt` | per stream: bytes, lines, entries, largest scale and weight, lines not in the strict form | byte counts and sha256 of the build | `scan_summary.py` compares bytes and sha256 with the records of the build |

---

## 5. The new checks made for this audit **[T]**

1. **All producers behind C8 and C9 run again** (scripts `t3`, `t4`, `t5`, `t7`, `t9`, `t9c`): results in item 5 of the Result. Times on 4 CPUs: `dpat6 DD` 3 seconds and its classes 42 seconds; `gpat6` mode X about 1 minute for each of the four lists; `omres check` 39 and 9 seconds.
2. **The ranges of the inputs measured**: block numbers, numbers of blocks and numbers of fields in the two records, in the two family-A tables (7,311,732 and 2,130,372 lines), and in the inputs of `nbhd_g` of the two runs.
3. **The two compare scripts run again on the stored outputs**: their outputs equal the stored logs line by line (36 and 31 lines).
4. **Builds with the address and undefined-behaviour sanitizers** of `etest`, `gpat6`, `kind_test`, `komega`, `mosc`, `omres`, `orbitsD`, `nbhd_g`, `dcount`, `d5canmap`: on the reference inputs no finding and the same outputs; on the crafted inputs the findings F1, F5, F6 with their line numbers.
5. **A read error injected** (a small library that makes `read` fail after a given number of bytes; source `eio.c` in `structure/solvers-integer-ranges-reading.zip`): finding F2.
6. **`d5canmap.cpp` and `nbhd_g.cpp` traced to their sources** (script `t9`): `mk_d5canmap.py` applied to the `d5orbits.cpp` of the solvers agent's code version 7 gives the file that the pipeline used, byte for byte (one line added); `d5orbits.cpp` has the same sha256 in the code versions 5, 6, 6.1, 6.2 and 7 (`t9b`). The diff of `nbhd_g.cpp` against the published `nbhd.cpp` is `not-in-folder/nbhd_g.diff`.
7. **The class runs of `orbitsD.py` on DT, TT, QD repeated** (no stored output): 0 images outside the list; 33, 13, 21 classes; class files byte-identical.
8. **The stored outputs of the scripts beside the producers reproduced** (script `t9`): the five generator files; all node, index and table files of `mk_dnodes.py`, `mk_enodes.py`, `mk_fnodes.py`, `mk_classes.py`, `mk_uv.py`; the classes of the 128 triples with their log; the log of the exchange of Theorem D (`swapD.py`, then 195 look-ups in the list DD made again); the logs of `fdescr.py` and `swapcheck.py`: all byte-identical to the published files. The log of the exchange of Theorem F (`fswap.py`, four runs) is identical line by line; of its eight intermediate files three are byte-identical and five differ, because `ftest` printed another witness (F7; `t9b`, part F).

---

## 6. What this document does not cover

- **Programs of mine that were not read line by line for this audit.** They were scanned for numpy, floating point and division (list in `allscan.txt` of the archive: 488 source files in 45 archives). In the archives of the claims: the generators of the lists that the expected sets read (`qbar.cpp`, `bstar_*.py`, `restr31.cpp` of `bstar-orbits.zip`; the census scripts of `census-below-4724.zip` other than `dcount.cpp`), covered only by the argument of Section 2.2; the further checks beside the producers (`classmap.py`, `cmp_red.py`, `exnodes_q.cpp`, `liftcheck.py`, `mk_n2n3.py`; `dstruct.py`, `g_orbits.py`, `realcheck.py`, `mk_strong.py`; `estruct*.py`, `lift_check.py`, `lift_restr_all.py`, `h6search.cpp`; `freal.py`, `fstruct.py`, `thresholds*.py`); the small scripts of `solvers-integer-ranges-reading.zip`, `direct-branch-test.zip` and `tree-checkers-reading.zip` other than the three named in Section 2.5; `gcheck.py` and `merge_check.py` were read and not run again (the second needs the 152 archives of the two copies).
- **Archives behind no claim of the paper as listed**: the predictions and record checks of the earlier runs (G, H, I), the frame and sample-node archives, `plateau-exact.zip`, `theorem-R-nodes.zip`, `kindD-orbits.zip`, `new-kind-4724.zip`, the readings of the engine versions (`v7-check.zip`, `v72-pieces-reading.zip`, `v73-reading.zip`, `runK-tools-reading.zip`), `paper-appendices-reading.zip`. Scanned only. `paper-appendixB-H4-reading.zip` was made after the scan; its programs (`h4own.cpp`, `h4ls.cpp` and seven scripts) are behind no claim and are described in `structure/paper-appendixB-H4-reading.md`. `thmP_check.py` of `plateau-exact.zip` uses numpy arrays of 64-bit integers with sums of at most 126 terms of ±1.
- **The mathematics of the programs** (whether a program computes what its claim says) is not the subject here. For C6 to C9 it rests on the agreement with the programs of Verifier 2 and of the reductions agent, as the claims say.
- **The binaries and the machine.** The stored runs were made with the binaries of 12 November; for this audit the sources were compiled again, and the outputs are equal. Nothing else was done about the compiler or the hardware.
- **An acceptance script for the fields of Section 4.** None was written: the sources are frozen and the fields were read for this audit. A script that reads them would be a new program.
- **This audit has no second reader yet.**

---

## 7. Files

`structure/integer-ranges.zip`:

| file | content |
|---|---|
| `README.txt` | what is where |
| `NOTES.md` | the working notes: per program the lines read and the ranges; all test results |
| `PROGRAMS.sha256` | full sha256, bytes and lines of the 56 programs of Section 1 |
| `mk_tables.py` | makes the table of Section 1 from the archives of the folder |
| `tests/t1_record.sh` to `t9d_search.sh`, `t6_n4.py` with their `.out` files | the tests of Section 3 and the reproductions of Section 5 |
| `tests/chk_fields.py`, `chk_fields.out` | the quoted log lines of Section 4 searched in the stored logs |
| `not-in-folder/nbhd_g.cpp`, `nbhd_g.diff`, `d5canmap.cpp` | the two programs of finding F11 and the diff of the first against `nbhd.cpp` |
| `allscan.txt`, `pyscan.txt` | the scan of all source files for numpy, floating point and division |
| `SHA256SUMS` | hashes of all files |
