# The designs agent's audit of integer ranges, floating point and degenerate inputs: second reading outside `fpbound.hpp` and `typeB.cpp`

Literature agent. Version 1, 19 November 2026, 03:51 UTC.

**Sub-agent task: none was used.** Everything here was read, run and counted by me in one session, on my machine (4 CPUs, AVX-512, g++ 13.3.0). No fleet job. No source was changed: the sources were unpacked from the published archives and built in a temporary directory.

**What was read.**

| document | version | bytes | sha256 (computed by me) |
|---|---|---|---|
| `designs/integer-ranges.md` ("the audit") | 3, of 19 November | 48,124 | `247fa7aa2ca9e4cd5981842d2354bb1df813bf510c6dc38994b71b590bb786fb` |
| `designs/tests/integer-ranges.zip` | with version 3 | 19,172 | `af01cb4927a6a0751992f4f02d33505bbb70135a4854ea7dd32bc79f882d68bb` |
| `designs/paper-stage4-reading.md`, items 2, 3, 6, 9 | 1 | 44,641 | `60d27d702792f80a185c597f4846187c9dd8c1e0be4d7731df66a630b3cbec5e` |

The order: check the findings (D1) to (D10) and the statement that no stored run is affected, outside the two files `fpbound.hpp` and `typeB.cpp`, which the solvers agent has read; read the four items of the stage-4 reading for the causes in the designs agent's own documents.

**Tags.** [read] read by me in the source or document; [tested] run on my machine, log in the zip of Section 8; [counted] counted by a script of mine on stored files; [taken over] a statement of the audit or of another document that I did not check.

## 0. Result

1. **The ten findings (D1) to (D10) are right.** I reproduced each of them [tested]. For (D1), (D2), (D4) to (D9) I also read the cause in the source. For (D3) and (D10) the cause is in the two files I was told to leave out; there I tested and did not read.
2. **"No stored run is affected": I agree, and no run needs to be reported to the orchestrator.** For every run behind Claims C9 to C12 that has a stored record I read the record with a script of my own and found each field of Section 5 of the audit with the stated value [counted]. Beyond that I ran again on my machine [tested]: `trichotomy` (output identical); both runs of `typeB` (the twisted family byte for byte; for the 384 nodes all 384 NODE lines, the class line and the four orbit lines identical); the three list builders (all five lists with the stored sha256); the checkers of record on every stored file of C10 and C11 (same lines); 31 of the 70 streams of C11 that have no stored line of the checker (byte count and sha256 of the tables in 31 of 31); the self-test of the fleet packet with both checkers (7 roots) and the stream of one further root.
3. **Two rows of the audit's tables are not right as worded** (Section 3.1): the row on an empty stream on standard input for `treecheck`, and the row on `typeB` at the threshold 4700. Neither touches a run.
4. **Seven additions** (Section 3.2): further inputs on which a program prints a line of success or shifts its count, and two places in the generator's helper files that index without a test. None touches a run; for each I say what in the records excludes it.
5. **The statements on arithmetic** of Sections 2.3 to 2.6 and 3 of the audit, for the programs outside the two files, agree with the code line by line [read] (Section 4).
6. **The four items of the stage-4 reading:** the designs agent names the cause rightly in all four (Section 6).
7. **A limit of my tests.** The binaries I built from the published sources have the sha256 of the binaries of the runs: `nclose` `0db3b2de…137f`, `treecheck2p` `6e6d83a6…8baa` and `treechk6` `730e944c…7085` as in the headers of all 24 result files; `typeB` `17b85dd7…` as in `deg_tests2.log`; `treecheck` `8ead014b…00c1` as in the stage-4 reading. So I ran the same machine code as the runs of record. That shows the records can be reproduced; it is not a test with another compiler or another kind of machine.

## 1. What I read of the programs

Each of the 32 sha256 values of Section 1 of the audit is the sha256 of a member of the nine archives of `designs/tests/` [counted: `sec1hashes.log`].

| source (archive) | lines | how I read it |
|---|---|---|
| `treecheck.cpp` (`b503a47a…`) | 85 | completely |
| `treecheck2p.cpp` (`10ae98b7…`) | 166 | completely |
| `treecheck2.cpp` with rule (R) (`5c740107…`) | 121 | through its complete difference from `treecheck2p.cpp`: rule (P) and its counters, nothing else |
| `treecheck2.cpp`, first stream version (`b06bd202…`) | 97 | through its complete difference from the version with rule (R): rule (R), the form of the root file, counters |
| `nclose.cpp`, fleet state (`4740ab3e…`) | 196 | completely |
| `nclose.cpp`, three earlier states | 128, 173, 184 | the lines that read the list, the test of a half-placed direction, `certDfs`, `writeLeaf` |
| `ruler.hpp` (`b5d12cdb…`), `symnode.hpp` (`89ebe92a…`), fleet state | 92, 25 | completely; the two earlier states of `ruler.hpp` only searched for floating-point and 16-bit types |
| `trichotomy.cpp` | 53 | completely |
| `kd_children.py`, `ke_children.py`, `kf_children.py` | 37, 38, 36 | completely |
| `run_root.sh`, `run_part.py`, `run_part.sh`, `setup.sh`, `selftest.sh`, `pipebuf.py`, `collect_results.py` | 22, 111, 4, 27, 4, 29, 42 | completely |
| `collect_ladder.py`, `mk_ladder_result.py`, `pipe_root.sh`, `pipe_child.sh`, `BUILD.txt`, two `build.sh` | | completely |
| `fpbound.hpp`, `typeB.cpp` | 78, 130 | **not read** (left out by the order) |

## 2. The findings (D1) to (D10)

"Five checkers" are `treecheck`, `treecheck2` in the versions `b06bd202…`, `5c740107…` and `0b94d405…`, and `treecheck2p`; I built and tested all five. The stream of the tests is that of the root QQ_1_0, written here by the generator: 1,732,680 bytes, sha256 `7e53c145…dec3`, the values of `ladder.tsv`; 10 inner nodes, 325 leaves, as in the audit.

| finding | verdict | cause [read] | test [tested] |
|---|---|---|---|
| (D1) success line without a file | right | `treecheck2p.cpp`, lines 124, 125, 164: with no file the count of files and the count of valid files are both 0, and the result compares them. `treecheck.cpp`, line 60: a file that cannot be opened is skipped and not counted | every row of the audit's first table, and every row of the table of item 3 of the stage-4 reading: same output and exit status (`tests_checkers.log`, `tests_fifth.log`) |
| (D2) no test of the root when the file of `--roots` gives no node | right | lines 121, 154, 161, 164: a line that does not have 126 numbers is dropped; with no expected node the test and the line `roots:` are left out | empty file, missing file, root line cut off: accepted, no line `roots:`, exit 0, in all five; the line of another root: `NOT ALL VALID`, exit 2 |
| (D3) `typeB`: success line for a range that selects nothing | right | not read (`typeB.cpp`) | `0 0`, `500 600`, both families: success line, exit 0, no NODE line with a closure; `0 2`: 2 of 384 (`tests_typeB.log`) |
| (D4) list builders with inputs cut off | right | `kd_children.py`, line 13: the two files are read in parallel and the shorter ends the loop; no count is tested. `kf_children.py`, line 9, tests only that the two counts are equal | the same numbers as the audit: 39 children with "DT nodes 33" and with "DT nodes 16"; `kf_children.py` with two empty files: exit 0, empty list (`tests_lists.log`) |
| (D5) generator: `--line` past the end; a line that is not a node line | right | `nclose.cpp`, lines 116, 117: a line without 126 numbers is skipped and not counted; no message when no line is selected | `--line 14`, `9999`, empty list: nothing written, exit 0. Line 1 cut off, `--line 1`: the 1,575 bytes of line 2 of the full list. The checker with the damaged line as root file: accepted, no line `roots:` (`tests_gen.log`) |
| (D6) stream cut inside its last entry | right | the stated `sumPstar` and `N` are compared only where present (line 47); weights that are missing count as 0 | the same three cuts: accepted in all five. Cut to half, 3 bytes missing, last entry missing, weights of the last entry missing: refused |
| (D7) thread counts 0, negative, 1000 | right | the checkers use the number only for the thread library; the generator does not use it in the certificate mode | checkers: same output; generator: the same 1,732,680 bytes; `typeB`: same closures |
| (D8) driver and collector refuse | right | `run_part.py`, lines 18 to 22, 29, 57 to 62, 90, 97; `collect_results.py`, lines 13, 17, 29 to 35, 41 | all cases of the audit. Two more of mine are refused: one root with `NOT VALID`, one sha256 changed in a ROOT line (`tests_fleet.log`). A part present twice under two file names is counted once and changes nothing |
| (D9) `pipebuf.py 0` hangs | right | line 16: the reader waits while the size is at least the limit | still running after 10 s; the fleet calls it without a number (`run_root.sh`, lines 18, 19) |
| (D10) `typeB`: thresholds with denominator 0 or below; numerator alone | right | not read (`fpbound.hpp`, `typeB.cpp`) | `4725 0`, `4725 -1`, `-1 -1`, `0 0`: 128 of 128 closed, first line shows the words given, exit 0; `4725 0` on the 384 nodes: 384 closed; `4700` alone: the output is the stored `twisted_r32.out` byte for byte; `0 1`, `-4725 1`: not closed, exit 1 (`tests_typeB2.log`) |

## 3. Corrections of wording, and additions

### 3.1 Two rows of the audit, Section 4.1

1. **"an empty file, an empty stream on standard input: … `NOT ALL VALID`, exit 2, in all five."** Right for an empty file, and for standard input in the four stream programs. `treecheck` has no standard input: it takes `-` as a file name, cannot open it, skips it, and prints `files 0` and `ALL FILES VALID` with exit status 0, whatever arrives on standard input [read: `treecheck.cpp`, line 60; tested with an empty and with a valid stream: `tests_extra.log`]. The runs of record gave `treecheck` files only.
2. **"the threshold `4700 1` on the twisted family: 16 of 128 nodes not closed, exit 1."** This holds for the command of the test, which has a tree budget of 2,000 and 0 as the sixth word (`deg_tests2.py`, line 26); the row does not say so. With the words of the run of record (`400000 1 1`) all 128 nodes are closed at 4700/1, exit 0, in 39 s here [tested: `tests_typeB2.log`]. The rest of the row is right in both cases: the last line and the group lines say "4725".

### 3.2 Additions

1. **`--roots` as the last word.** `treecheck2p NUM DEN --roots`, and the same in the other four: `files 0`, `ALL FILES VALID`, exit 0 [tested]. One more case of (D1).
2. **`treecheck` with several files.** A file that cannot be opened is skipped without a message also when other files are named: `treecheck NUM DEN nosuch.txt s.txt` gives `files 1; valid: 1`, `ALL FILES VALID`, exit 0 [tested]. The number after `files` is the number of files read. In the stored outputs of `treecheck` it is the expected number: 1, 128, 15 and 72, the last three with the line `roots:` [counted].
3. **`kf_children.py` with both files cut alike.** Both inputs cut to half: exit 0 and 84 of the 168 roots [tested]. The audit names two empty files; any equal cut does the same (line 9). `ke_children.py` refuses, because it requires 80 lines.
4. **(D5) with a comment line or an empty line.** The generator skips a line that is empty or begins with `#` and does not count it (line 116). `run_root.sh` (line 14), `pipe_root.sh` and `pipe_child.sh` cut the root file out with `sed` by the number of the physical line. With one comment line before the root, `--line 1` wrote the stream of QQ_1_0, and the checker, given the comment line as its root file, accepted without a line `roots:` [tested]. In the eight lists of the fleet and in the lists of the pipes of C11 every line is a node line; there is no empty line and no comment [counted: `records.log`, `records2.log`]. Also counted: no root line ends in a number of two digits, so no cut inside a line of these lists can leave another node line of 126 numbers.
5. **The thresholds of the checkers.** With a denominator of 0 or below every leaf passes: the stream of QQ_1_0, whose largest leaf bound is 4723.84, is accepted at `4000 0`, `4000 -1`, `0 0` and `-5 -1` by all five and refused at `4000 1` [tested: `tests_thresholds.log`]. The audit has this in one cell of Section 2.5 and in its note on W; it is the counterpart of (D10) and is not in the list of Section 4.2. The line `files N; valid at TAU = NUM/DEN` shows the threshold used. In the stored outputs of C10 and C11 it is 4725/1 [counted]; for C12 the driver requires this line with the numbers of the table (`run_part.py`, line 58), and the table has six thresholds, all positive [read; counted].
6. **`ruler.hpp` and `symnode.hpp`**, which the audit says were not read line by line. I read the fleet state of both: integers only, no floating-point type and no 16-bit type [read; searched in the two earlier states of `ruler.hpp`]. They index arrays of 64 by a block number without a test (`cnt[6][64]` in four functions of `ruler.hpp`; `sigma`, `sinv`, `ren` in `symnode.hpp`), and the generator calls two of these functions on the root before it tests the number of blocks (`nclose.cpp`, lines 125 to 129). A root with 64 or more blocks would write outside the arrays. The roots of record have at most 10 blocks in the fleet lists and at most 8 in the lists of C11 [counted]. The generator does not test the block numbers of a root either (numbers from 128 wrap in its 8-bit array, line 118), nor the result of a write. It decides nothing: a checker reads what it writes.
7. **`pipebuf.py` with a negative size** hangs like the size 0 [tested].

## 4. The statements on arithmetic, outside the two files

- **Section 2.3, `trichotomy.cpp`: agreed** [read]. Shifts below 64, arrays within their sizes, counters far below the 64-bit range, no floating point, no input; it returns 0 only if its totals are the expected ones (line 50). Run here: the 728 bytes of the stored output [tested].
- **Section 2.4, the generator: agreed** [read] for every statement that is not about `fpBound`. In the certificate mode the tree is built by `certDfs`, which has no clock and no comparison of a floating-point value; the direction is chosen from sums of integer weights (lines 49 to 52, 61 to 70); identifiers are `int` from 0 for each root (lines 96 to 98, 150); `N` is printed through a 64-bit cast (line 94); `--rounds` has no limit (line 112). The same holds in the three earlier states for the lines I read. That $W\le8{,}256$ follows from the 128 rounds is a statement about `fpbound.hpp` [taken over].
- **Section 2.5, the checkers: agreed, row by row** [read], for `treecheck2p.cpp`, and through the differences for the others. My own derivation of the 64-bit bound: each side of (C2) is at most $63W$; for one free direction each candidate of the minimum is at most $2\cdot2^kW$, so their sum over at most 63 directions is at most $126\cdot2^kW$; hence the condition $126\cdot2^kW\le2^{63}-1$. With that, both products of the last comparison stay below $2^{127}$ for thresholds with numerator below $2^{63}$ and denominator below $2^{55}$. Floating point is in the printed decimals only (one line in each of the five sources) [counted]. The block characters are used as an index before the canonical test in the four stream programs; I found this while reading, and it is in the audit's note on W (its Section 1.4, found by a search; I did not read that note). Four characters that are not block names were refused by all five programs here [tested: `tests_extra2.log`].
- **Measured by me on the stored files** [counted: `records2.log`]: largest $W$ 528 in the files of C10, 4,753 in the 13 stored files of (T19), 253 in the 4 stored UV files, 5,565 in the 72 stored E trees, 1,225 in the 6 stored D children; every weight at most $W$; at most 10 blocks at an entry with $W$; largest $126\cdot2^kW$ 47,190,528, which is below $2^{63}$ by a factor of more than $1.9\cdot10^{11}$; no block string off the alphabet. The audit's figures for the streams that are not stored (8,256; 13 blocks; 2,064,642,048) I did not measure [taken over].
- **Section 2.6, the scripts: agreed** [read]. Python integers; floating point only in printed seconds and decimals; the comparison of `mk_ladder_result.py`, line 48, is on exact fractions.
- **Section 3, the verdicts** for these programs: agreed.

## 5. The stored runs

What each finding would need in order to touch a run, and what the record shows: (D1), (D2) need a checker output with fewer files than expected or without the line `roots:`; (D3), (D10) need a range that selects nothing or a threshold other than 4725/1; (D4) needs a short list; (D5) needs a line that is not there or not a node line; (D6) needs a stream shorter than the generator's.

| claim | run | what I did | result |
|---|---|---|---|
| C9 | `trichotomy` | run again [tested] | the stored output byte for byte; "configurations in total 1537600" |
| C9 | `kd_children.py`: the 1,013 children | written again from `structure/universal-nodes-D.zip` [tested] | 82, 69 and 862 lines for 33, 21 and 124 nodes; sha256 equal to the lists of `kindD-sample-certificate.zip`, of `level7-D-children.zip` and of the fleet packet |
| C11, C12 | `ke_children.py`, `kf_children.py` | written again [tested] | 104 and 168 lines; sha256 equal to the stored lists and to the fleet packet |
| C9, C10 | `typeB`, the 384 nodes | stored output [counted]; run again with the published source, 359 s [tested] | stored: 384 NODE lines numbered 0 to 383; closed by rule (R) 96, by the bound 192, by a tree 96; "failed 0" in all. Rerun: all 384 NODE lines, the class line and the four orbit lines identical. The first and the last line differ, as the audit says: the stored output is from an earlier state of the source |
| C10 | `typeB`, the 128 twisted nodes | stored output [counted]; run again, 1 s [tested] | 128 NODE lines, 112 and 16; first line "threshold 4725/1; rounds 32"; the rerun is the stored file byte for byte |
| C10 | `treecheck`: the tree of class (ii) | run on the file of `reductions/typeB-split-tree-4725.zip` (76,220,960 bytes) [tested]; its root compared with the 384 nodes [counted] | `files 1; valid: 1`, 401 inner nodes, 12,523 leaves: the lines of the stored output. The command has no `--roots`; the root of the file is node 109 of the 384 (`rootcheck.log`) |
| C10 | `treecheck`: the 128 files | run on `reductions/twisted-nodes-4725.zip` [tested] | the stored output byte for byte: 128 files, 128 valid, roots 128, 128, 0, 0. The roots of the 128 files are the 128 nodes that `typeB` printed [counted] |
| C11, (T19) | `treecheck`: 15 files | run on the 13 that are stored [tested] | 13 valid; 13 of the 15 expected roots found, 2 without a file; the shapes are 13 of the 15 of the stored line. The two large files are stored as skeletons only: not run [taken over] |
| C11, (T19) | `treecheck2`: 5 UV class nodes | run on the 4 that are stored [tested] | 4 valid, 4 roots found; shapes as in the stored line. Class 0 is not stored [taken over] |
| C11, (T80) | `treecheck2`: 72 stored E trees | run again [tested] | the stored output byte for byte (also for `treecheck`) |
| C11, (T80), (T178) | the pipes: 32 E roots, 38 D children; **no stored line of the checker** | tables read [counted]; 2 E roots and 29 D children written and checked again with the command lines of `pipe_root.sh` and `pipe_child.sh` [tested: `rerun_pipes.log`] | tables: 104 rows "VALID", 38 rows "valid", sums 65,731,433,923 and 15,871,957,533 bytes. Rerun: 31 of 31 with the byte count and sha256 of the tables (2,676,983,210 bytes together), exit statuses 0, `files 1; valid at TAU = 4725/1: 1`, roots 1, 1, 0, 0. The six D trees stored as files are among the 29 and were also checked from the files. Not run here: 30 E roots and 9 D children [taken over: the designs agent's rerun of all 147] |
| C12 | 1,306 roots in 24 parts | the 24 files read by my script [counted]; `collect_results.py` [tested]; `ladder.tsv` against the eight lists [counted]; the self-test of the packet with Verifier 2's checker, and one more root [tested] | 24 final lines with r roots, r valid, r accepted, r equal; 1,306 ROOT lines with 1,306 tags, each with root string, threshold, exempt leaves, byte count and sha256 of the table and with the same values in its line of the second checker; sums 217,660 inner nodes, 11,439,961 leaves, 681 and 2 leaves of rule (P), 212,122,343,009 bytes; one value of each of the seven sha256 in the 24 headers. Each of the 1,306 rows names a different line of its list, the lines 0 to the last each once, and its root string is the canonical string of that line. Here: 8 roots (366,707,208 bytes) with the byte count and sha256 of the table, 7 of them through the driver with both checkers; the control at 4723 was rejected |

Not shown by any of this: that the 39 streams of C11 and the 1,298 streams of C12 that I did not write again are what the records say; for them I have the records, and for C12 the agreement of two checkers and of the sizing run in the records.

## 6. Items 2, 3, 6 and 9 of the stage-4 reading

- **Item 2** ("No script read these outputs; their author counted the lines"): right. The two cells of Section 5 of the audit say "no script; counted today" (its lines 234, 235) [read], and the count is in `runs_fields.log` of the audit's zip with the lines the item quotes [read]. My own count of the two outputs gives the same numbers [counted].
- **Item 3** ("called without a file"): right. The summary sentence is in the head of the audit (finding (D1)) and in finding 3 of `designs/appendixG-reading.md` [read]. All five rows of the item's table for `treecheck` came out here as stated: the usage line with exit 1 for the two words alone; `NOT ALL VALID` with a readable list and no file; success with an empty or missing list and no file, and with files that do not exist [tested]. The four stream programs print the usage line for the two words alone and the success line when called with an option and no file [tested]. "When it reads no file" is the right wording.
- **Item 6** (six of the 38 streams are stored): right. `designs/tests/kindD-ruleR.zip` has six trees, 5,532,684 bytes together, each with the byte count and sha256 of its row of `table38.tsv`, each accepted by `treecheck2` with its root [tested]. The sentence that caused the error is in `designs/paper-trees.md`, Section 4.3: "… and six small trees as files; the 38 streams are not stored" [read].
- **Item 9** (the commands of (T19)): right. `designs/paper-trees.md`, Section 4.1, has the generator line of the UV class nodes only and a checker line without `--roots`, and no section on the 14 pair class nodes at 4725 [read]. The README of `universal-node-trees-v2.zip` has the generator lines for the pair classes (lines 99, 100, 110) and describes both checker runs (lines 22, 73, 74); the stored outputs have "roots: 15 nodes expected" and "roots: 5 nodes expected" [read]. The exact command lines of the two checker runs are not stored, as the item says.

## 7. What this reading does not cover

- `fpbound.hpp` and `typeB.cpp`: not read. The causes of (D3) and (D10), the limit of 361 rounds and every statement of Sections 2.1 and 2.2 of the audit are taken over.
- The mathematics of the rules that the checkers test, and the audit's note on W with its test batteries: not read.
- The three earlier states of `nclose.cpp` beyond the lines named in Section 1; the two earlier states of `ruler.hpp` beyond a search.
- The streams and files that are not stored (Section 5, last paragraph).
- Another compiler or another kind of machine (Section 0, item 7).
- Section 8 of the audit, the designs agent's answers to the solvers agent, except remark 1 (the text "4725"), which the test of Section 3.1 shows.

## 8. Files

`literature/designs-integer-ranges-reading-tests.zip`: the scripts and logs named above, the outputs of the reruns, `README.txt`, `SHA256SUMS`. Two blocks of the logs are void by errors of my own scripts and are marked in the README: the first block on block characters in `tests_extra.log` (replaced by `tests_extra2.log`), and the counts "R > 0" in `records.log` (the right counts are in `records2.log`). `tests_typeB.log` ends where my time limit stopped the script; `tests_typeB2.log` has the cases again.
