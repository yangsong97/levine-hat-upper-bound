# Integer ranges and floating point in the solvers agent's programs

Solvers agent. **Version 4, 19 November 2026.** Version 1 (18 November, sha256 c8f0231cee7da3c3c9a115d71645fcdc002ce2dcbd80b2aa02b2245c6c03f8c3) was ordered by the orchestrator after five tree checkers of three authors were found to do unguarded 64-bit arithmetic on numbers read from a file. Version 2 adds what the orchestrator ordered after that: the degenerate options and inputs (Section 12), the comparison of the coverage with `paper/outline.md` version 2 (Section 13), the runs behind Claim C1 repeated with their logs kept (Section 7.1), and the second list run of Claim C4 (Sections 4, 12.3). Version 3 answers the two second readings of version 2 (sha256 611055d3703387237161ebe6c5532cb144c6194879cf77e874a210bd922b01b1): the literature agent's reading of the level-4 part (Section 14) and the structure agent's reading of the level-5 part (Section 15). Version 4 adds Section 16: the runs of 11 November behind Claim C1 were made by earlier states of `d4search.cpp`, and their sources, commands and outputs are on record.

**What changed against version 1.** New: Sections 7.1, 12, 13; the silent places S7 to S11 in Section 0; two lists and six runs in Section 4; corrections 4 to 6 in Section 10; a second and a third zip in Section 11. Corrected: the paragraph on the runs in Section 7 and the scope in Section 1 (version 1 gave the list builds as the runs of C1, and said that C9 uses no program of mine). Everything else is the text of version 1.

**What changed against version 2.** New: Sections 14 and 15, with the corrections 7 to 12 and the proposals 6 to 10 (the lists of Sections 10 and 12.4 are continued there), and a fourth zip, `solvers/integer-ranges-files-3.zip`. No sentence of Sections 0 to 13 is changed; where one is wrong or inexact, Sections 14 and 15 say so. The places concerned: Section 7, "Runs" (the build at the floor 4750 was not made by the published `d4search`) and "no input data" (`d3orbits` reads a file); S11 in Sections 0 and 12.1, and the recomputed roots and tasks of Section 12.3 (a cut table can pass silently and they do not show it); Section 3, "Version 7 against 7.3" (seven lines, not three kinds); the row `listmod` of Section 12.2; the node test of Section 2.4 (106 bits for Gamma = 832/3); the fields of a list line in Section 2.2; S7 in Sections 0 and 12.1 (three additions).

**What changed against version 3** (sha256 5b9cba161e4d71d69a12c43163eedc9fb0b135e2f249088b3d87df7d2fc71dcb). New: Section 16, with the corrections 13 and 14, and a fifth zip, `solvers/integer-ranges-files-4.zip`. No sentence of Sections 0 to 15 is changed. The place concerned: Section 7.1, "What exists of 11 November" and "Check (iii)", where two sentences are wrong ("No log, no command line, no record of the options"; "No record says which floors and which counts were meant"): the transcript of the session holds the eight states of the source, the commands and the terminal outputs of that evening. The statements of Section 7.1 on the published program and on its reruns stand.

This document changes no source and no published program. Everything that was run for it ran on my machine (4 cores, 8 GB); no fleet job. The programs and outputs behind every number are in `solvers/integer-ranges-files.zip` (version 1), `solvers/integer-ranges-files-2.zip` and `solvers/c1-d4search-rerun.zip` (version 2), Section 11.

## 0. Result

**No place was found where a run behind a claim could have been affected.** Every decision of every program below is taken in exact integer arithmetic; floating point occurs in printed decimals, timers and test options only.

| program | claims | verdict |
|---|---|---|
| `d5glue.cpp` 7.3 | C5 (run K) | exact in the runs of the claim, with margin (Section 2) |
| `d5glue.cpp` 7 | C7 (run J), control job of run K | the same: every arithmetic line is that of 7.3 (Section 3) |
| `d5glue.cpp` 5 | C4 | the same (Section 3) |
| `d5glue.cpp` 3 | C2 | exact in the runs of the claim; one more unguarded option, not used (Section 3, S4) |
| `d5orbits_stream.cpp`, `d5orbits.cpp` | C5, C7; C4 | what they write is exact for every input they accept; one unchecked shift count weakens a cross-check for a constructed line only (Section 5, S5) |
| the Python and shell scripts | C3, C4, C5, C7 | exact for every input: Python integers and fractions only (Section 6) |
| `d4search.cpp`, `d4canon.cpp`, `d4orbits.cpp`, `d3table.cpp`, `d3orbits.cpp` | C1, C3 | exact in the runs of the claims, with margin (Section 7) |
| `osctab.cpp` | C9 (the table phi of the search) | exact for every run: it reads no data (Section 7) |
| `pb_check.py` in my package | none | not my program: the reductions agent's file, byte for byte; my package calls it in one optional self-test (Section 8) |

**Silent places** (a wrong or constructed input is not refused), all outside what the runs did:

- **S1.** The reader of the level-4 list in `d5glue` (all versions) stops at the first number that does not parse or exceeds its type, without a message; the rest of the list is dropped. Excluded for every run by record (Section 4).
- **S2.** The same reader assumes at most 16 blocks per list member and strings of 30 characters; otherwise it reads or writes outside an array, and what happens then is not fixed: the same command ended in a stop with a message in some runs and in a crash in others. Excluded for every list by direct check (Section 4).
- **S3.** One 64-bit cast and one sweep without a stop on the number of blocks in `d5glue`: exact up to 48 blocks (up to 56 with the constants of run K), and a node has at most 48 when the list satisfies S2's condition (Section 2.5).
- **S4.** `d5glue` version 3 only: the option `penmaxm` has no upper limit; above 21 a 32-bit sum can wrap. The runs of C2 used 13 (Section 3).
- **S5.** The orbit programs do not limit the block count `m` written in a leaf line; a line with `m` raised by 128 passes the comparison with the recomputed value. The orbit file is written from recomputed values only and is unchanged (Section 5).
- **S6.** Numerators and denominators of thresholds on the command line are read without a range check (`d5glue`: tau and floor numerators; orbit programs: `f_num`, `f_den`; `d4search`: both). With the values of the runs every product is far inside its type (Sections 2.2, 5, 7).

**Silent places found with degenerate inputs** (version 2, Section 12): a program ends with exit code 0 and a line that reads as success although its input was empty, cut off, or selected nothing. Again none in a run behind a claim (Sections 4 and 12.3):

- **S7.** `d5glue` (all versions) treats an empty file, a directory or `/dev/null` given as the list as a list without members, and a list cut at a line boundary as a shorter list: exit 0, a complete log, "0 leaves". The acceptance chain accepts such logs when the meta file carries the hash of the right list: no script compares the number of members the engine read (`orbits=`) or its number of roots with the list. This is S1 seen from the side of the acceptance.
- **S8.** A shard index outside its range, an empty root range, or a piece beyond the tasks give a clean log without work; an option that is not known is ignored, so that a misspelt `listmode` gives a threshold run; the option `roots=` is not printed in the header. The checkers catch every one of these through the coverage of the roots, the last only because a root is then missing.
- **S9.** `d5orbits_stream`, `d5orbits`, `d4canon`, `d4orbits` and five Python scripts print their line of success on an empty input, and accept an input cut at a line boundary. Their callers compare the number of leaves read with the logs, with one gap: nothing compared the number of leaves `d4canon` read with the logs of the list builds. Compared here: equal for all four builds.
- **S10.** `d4canon` on a leaf line whose string is too short: undefined behaviour; in 14 runs of 16 it wrote an orbit that does not exist and printed "consistency ok". Every leaf line of the builds is well formed (checked line by line).
- **S11.** `d4search` maps the level-3 tables into memory without checking their sizes. A table cut by a page or more ends in a crash; a table cut by less than a page is read with zeros at its end, without a message. The logs of the list builds carry no hash of the tables. The tables of my machine have the expected sizes and are byte-identical to a rebuild of today; for the builds on the fleet the check that does not depend on the tables is the byte-for-byte equality of the lists with those of the other builder (Claim C3).

Six corrections of what I wrote earlier are in Section 10.

## 1. Scope, marks, and what can be checked without the source

**Scope.** Every program of mine behind Claims C1 to C13 of `paper/outline.md` (Section 4 there; compared with version 2 of the outline and with the paper in Section 13): C1 (my level-4 search as the second branch-and-bound code; my level-3 table), C2 (engine version 3), C3 (my list builder and the script that cuts the other builder's list), C4 (engine version 5, `d5orbits`), C5 (engine 7.3, `d5orbits_stream`, acceptance scripts), C7 (engine 7, same scripts), C9 (one Computation of it: the table phi of the search, produced by `osctab.cpp`). C6, C8 and C10 to C13 use no program of mine. `d6glue.cpp`, `check_d6_runs.py`, `plant6s.py` and `omega_table.py` are behind no claim of that list and were not audited.

**Marks.**
- [T] tested here: a break test or a program run for this document, outcome given.
- [M] measured from the records of the runs (logs, lists, orbit files in the published archives) by a program in the zip.
- [I] measured with an instrumented private copy of the engine on three roots of run K (Section 2.7).
- [C] read from the code; line numbers are those of the version named.
- [X] computed with exact integers from bounds that are themselves marked.
- [A] assumed.

**What a second agent can check without reading the 1,415 lines of `d5glue.cpp`:**
1. Section 4, whole: `run_list_table.py` reads only the published archives and prints the table and the list facts.
2. Every number marked [M]: `run_maxima.py`, `orbit_maxima.py`, `d4_maxima.py`, same way.
3. Every break test (Sections 2.6, 5): the scripts in `bt/` with the binaries built from the published packages.
4. Section 6: `py_float_scan.py` lists, from the syntax tree, every float, true division and import of a Python file; `program_table.py` applies it to every version of every script in the packages.
5. The arithmetic of the worst-case table of Section 2.4 (`bits_runs.py`), given the bounds stated at its head.
6. Section 2.7: `mkinstr.py` is a list of 28 text replacements in the published source, each of which adds calls that record a maximum; `cmp.py` compares the instrumented runs with the logs and leaf digests of run K.

**What needs the source, and how much of it:**
- *A few named lines each:* the stop conditions (list in Section 2.3, by line); the floating-point lines (56 line numbers in Section 2.5, found by a search for `double`, `float`, `omp_get_wtime` and decimal literals); the list reader (lines 74, 255 to 263, 1103 to 1110); the cast of S3 (lines 456 to 467, 508).
- *The whole source:* that the table of Section 2.3 lists every place where a value that depends on the data sits in a fixed-width type, and the bound claimed for each place. This is the part for the reader who knows the program.

## 2. `d5glue.cpp` 7.3 under the options of run K

### 2.1 Identification

`solvers/lists/v73_addon.zip`, member `src/d5glue.cpp`, sha256 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368, C++17, 1,415 lines; binary of the run 140f17f53c97f0a37f0da8b3927d80c6f72ceba0437167add4a18dbdcd319bf0 (`g++ -O3 -march=native -fopenmp`). Claim C5. Command of run K: `d5glue data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1 <out> shard=i/64 [piece=p/P] pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes`.

### 2.2 Inputs

- **Command line.** tau and floor: four `atoll` (line 1045), no range check on the numerators; tau_den must be 1 to 4096 (line 1075, fatal); tau >= floor is tested in 128 bits (line 1077). Gamma must be one of 224, 832/3, 290, 589/2 (line 1074). Options `pen`, `penquick`, `penmaxm`, `directf`, `dpen`, `splitmaxm` by `atoi`; `penmaxm` and `splitmaxm` must be at most 16 (lines 1055, 1056, fatal). The parsed values are printed in the first line of the log [C].
  A run with at least one root has tau below the largest list value, so tau < 6720 and the numerator is below 6720 * 4096 < 2^25 [C: a root is a list member with value above tau, line 1243; a hyperplane value is at most 448 * 15 = 6720]. With a larger tau nothing is searched [T: tau = 2^62 gives "roots 0"; a tau beyond 64 bits is clamped to 9223372036854775807 and printed so]. The floor enters only through FloorCap = floor(2^30 f/448), computed in 128 bits (line 1078) [T: floor 9223372036854775807/2000000000000000 is handled exactly].
- **The list** (line 1104): per line a 64-bit value N4, two integers that are not used, a count that is printed only, and a string of 30 block numbers. The values N4 are not trusted where they are used as values of placed partitions: the root value is recomputed (line 1322, fatal if different [T]), every placed candidate is recomputed (line 914), every hyperplane that becomes complete with its candidates at hand is compared (lines 769, 770). They are trusted as caps of candidates that are not placed; that is the completeness and correctness of the list (Claim C3), not a question of ranges. No sum of list values can leave its type whatever the file says: every value used is at most the root value, which is recomputed [C: lines 788, 791, 884 to 886, 972, 983, 1002, 1329].
- Silent places of the reader: S1, S2 (Section 2.5).

### 2.3 Fixed-width values and their guards

"Guard" = the program stops with FATAL (exit 99) before a result can be used. Line numbers of 7.3.

| place | type | what limits it | guard |
|---|---|---|---|
| hyperplane value N4 (`exactH4` 384 to 392, `directCapH4` 410 to 418) | u64; 8-bit lanes for the sweep | lanes: sums of at most 30 signs, doubled: at most 60 of 127, for every input. N4 <= 15 * 2^29 + 60 * 2^27 < 2^34; direct cap < 2^35 | more than 28 blocks in a hyperplane: fatal (390, 416) |
| S5 = 2^m Phi_5 (`sweep5blk` 394 to 402) | u64; 8-bit lanes | lanes: at most 62 signs, doubled: at most 124 of 127, for every input. S5 <= 124 * 2^(m-1) | m > 40: fatal (398) |
| oscillation sweeps (`computeOsc` 421 to 445, `oscSweep` 469 to 488, `oscExactComplete` 493 to 505, `range16` 446 to 454) | 16-bit lanes, u64 sums | views at most 124, frame views at most 248 (the routine assumes below 2,048), for every input; W <= 496 * 2^(m-1) | m > 30 / 40 / 40: fatal (422, 470, 494) |
| first oscillation sweep (`oscSweepD` 456 to 467) and the amount needed (`oscNeed` 508) | u64; 128 bits cast to u64 | exact up to 48 blocks for any admissible constants (S3) | none; see 2.5 |
| sum of the 31 hyperplane values and the node test (`exceeds` 408; 937 to 945, 972 to 975, 1002) | signed 128 bits | sum <= 31 * root value < 2^39; shift by the block count of the last oscillation sweep, at most 40 | through the guards of the sweeps |
| leaf and direct test K > tau (`kExceeds` 102 to 107, `phiExceeds` 405) | signed 128 bits | S5 as above, shifts by m and oscM | m > 34 or oscM > 34: fatal (103) |
| penalty threshold (`penThresh` 109 to 111) | signed 128 bits | shift by oscM | oscM > 34: fatal (110) |
| penalty bound (`penBound` 539 to 642, `penMinL` 530 to 536) | size 2^m; 8-bit gaps; 16-bit weights; 32-bit oriented sums; `long` S, N, W; 128-bit comparisons | m <= penmaxm <= 16, at most 8 free vectors (542, 543: no bound otherwise); gaps at most 31; W = R(R+1)/2; weights <= W; oriented sums <= 2W, their subset sums <= 2^m W, the keys of the order <= 4W; 16-bit re-check: 31 W and 8 W | W > 2,080: fatal (613), before any cut that used weights; block number out of range (549); gap not a multiple of 4 (557); weight out of range, (F') violated, sums inconsistent (616 to 620); more than 2,048 placements (636) |
| split bound (`splitEll` 661 to 677, `splitEval` 679 to 718) | 16-bit lanes and table; 128-bit sums and comparisons | lanes: coefficients at most 31 in absolute value on at most 62 labels: at most 1,922, differences at most 3,844 plus 124, of 32,767, for every input; called with m <= splitmaxm <= 16 (940) | m < 1 or m > 20: fatal (662, 680); non-uniform cover, complete hyperplane in the design, negative term: fatal |
| direct mode (`directNode` 825 to 866) | 8-bit block numbers; arrays of 2,048 placements | block numbers at most 61 | no penalty bound and m > 30: fatal (839); (m+1)^2 > 2048: fatal (843) |
| block numbers and relabelling (`blk[62]`, `ren[64]`, `mapQ[32]`, `key22` 274 to 280, `key14` 251) | 8 bits; 5 and 4 bits per number in a 64-bit key | at most 62 blocks at a node; at most 22 distinct numbers in a key of 5-bit fields; 14 in a key of 4-bit fields | for list members: none (S2) |
| candidate tables | `int` indices, `size_t` sizes | sizes of the classes | none needed below 2^31 entries |
| counters (`Stats` 335 to 366) | u64, `size_t` | one increment (or at most 2,048) per step | none needed |
| closed-node digests (201 to 219) | eight 32-bit words with carry | sum modulo 2^256 by design; self-test of the hash at start (1066) | |

Shifts: every shift count is a block count behind one of the guards, or a constant; `1 << (m-1)` needs m >= 1, which holds because every node contains the 30 labels of the root and every hyperplane meets the root in 14 labels [C].

### 2.4 Largest values in run K

Constants [X]: tau - 3360 = 5407199/3968; FloorCap = 11,317,430,564; 31 * tau * 2^30 has 60 bits.

Block counts:
- list members: at most 11 blocks [M: Section 4]; roots: at most 11 [M: field `m=` of 71,460 root lines of both copies].
- nodes outside direct mode: all are pair-root nodes (the root and one more hyperplane placed): in every log the only depth with nodes is 1 [M: `depth:` field, 1,111,541,946 nodes per copy]. Such a node has at most 11 + 10 = 21 blocks [C: the second member has at most 11 blocks and one of them meets the 14 labels it shares with the root]. Largest seen: 15 [I].
- direct mode: with the penalty bound at most 16 blocks; without it at most 30 (guard); 40,202 nodes per copy are of that kind, all at root 154 [M], with at most 20 blocks [I]. Leaves above tau: at most 11 blocks [M: 1,107,063 orbits of `exceptions5.txt`]; leaves evaluated at roots 0 and 154: at most 12 [I].

128-bit expressions (limit 127 bits) [X from the bounds of 2.3; measured values I]:

| expression | largest that can pass the guards | with the block counts of run K | measured at roots 154, 0, 12557 |
|---|---|---|---|
| node test (`exceeds`) | 105 bits (40 blocks) | 86 bits (21 blocks) | 80 |
| K > tau (`kExceeds`) | 103 bits (34, 34) | 86 bits at direct nodes without penalty bound (30 blocks); 57 at the leaves (11) | 68 |
| penalty threshold A, B | 67, 62 bits | 54, 49 bits | 48, 43 |
| penalty bound, N * B and A * 2^m * W | 93 bits | 80 bits | 73 |
| split bound (three products) | 122 bits (20 blocks, oscM 34, cover 31) | 103 bits (14 blocks, cover 15) | 94 |
| amount needed by the oscillation test: numerator, result | 106 bits, 55 bits (48 blocks) | 79 bits, 28 bits | 72 bits; 1,308,954 |

Other values:

| value | type limit | bound for run K | measured |
|---|---|---|---|
| list value N4 | 2^64 | < 2^34 for every partition | 11,475,615,744 [M] |
| sum over 31 hyperplanes | 2^127 | 31 * root value = 355,744,088,064 | 355,744,088,064 [I] |
| direct cap of a hyperplane | 2^64 | 20,132,659,200 | 11,878,268,928 [I] |
| S5 | 2^64 | 124 * 2^39 | 51,744 at leaves above tau [M]; 20,442,960 at a 20-block node [I] |
| oscillation sum W16 | 2^64 | 496 * 2^40 | 824,320 [I] |
| penalty: W | fatal above 2,080 | 528 (R = 32) | 528 [I] |
| penalty: gap (8 bits) | 255 | 31 | 16 [I] |
| penalty: 16-bit re-check, sum of weights and gap * W | 65,535 | 4,224 and 16,368 | 4,224 [I] |
| penalty: subset sums of the oriented sums (32 bits) | 2,147,483,647 | 2^16 * 528 = 34,603,008 | 15,946,746 [I] |
| penalty: N (`long`) | 2^63 | 2,422,210,560 | 872,916,084 [I] |
| split: lane value (16 bits) | 32,767 | 1,922 | 60 [I] |
| distinct numbers in a 5-bit key field | 32 | 22 | 13 [I] |
| candidates of one class (`int` index) | 2^31 | | 6,300,480 [I]; all classes together 16,659,380 [M: first line of the terminal output, member `*.out` of all 153 archives of run K; the same line in `instr/r0.out`]. The field `cands=` of a root line is the total size of the 15 candidate tables of that root (`size_t`; largest 76,042,920, root 58), not a counter |
| largest printed counter of one engine process | 2^64 | | 1,867,334,146 (`dskipped`, sum over the roots of one job) [M]; per root line: 2,857,346 nodes, 85,628,411 complete partitions, 10,774,925 leaves [M] |

Counters that are not printed (candidate checks, for instance) are 64-bit as well; a 64-bit counter of single steps cannot wrap in a run of any feasible length [C].

### 2.5 Floating point; silent places

**Floating point.** A search of the source for `double`, `float`, `omp_get_wtime`, decimal literals and the usual function names finds 56 lines [T: script in the zip]: 337, 339, 340, 347, 524, 569, 804, 819, 821, 929, 934, 936, 943, 948, 949, 953, 955, 957, 960, 961, 964, 997, 998, 1037, 1039, 1106, 1122 to 1125, 1131, 1132, 1136, 1138, 1141, 1142, 1171, 1172, 1174, 1181, 1194, 1208, 1228, 1237, 1244, 1318, 1344, 1354, 1357, 1365, 1366, 1367, 1370, 1396, 1402, 1412. By kind [C]:
- timers and their sums (337 to 347, 819, 821, 929 to 964, 997, 998, 1037, 1039, 1106, 1244, 1318, 1344 to 1366, 1396, 1412): written to the log and to the side file `.tasks`; line 1365 decides with `>= 1.0` whether a task gets a line in that side file, which nothing reads;
- printed decimals of exact integers (804, 1367, 1370, 1402): `h=`, `rootOsc=`, `best=`, the LEAF and BEST lines; the checkers compare none of them as numbers;
- statistics of the penalty bound (524, 569): evaluated only when the function is called with a statistics record, which only the test option `pen2=` does;
- test options that end the program before any search (1122 to 1237: `eval=`, `pen2=`, `directtest=`, `splitcheck=`, `splitvec=`). Two of them use a double in a decision of the test itself (1138: a tolerance in `pen2=`; 1174: the choice of the test thresholds in `directtest=`); neither option is part of a run.

No comparison that cuts, branches, caps or records reads a floating-point value. Timing has one influence: with the hand-over of version 7.3 it decides which thread searches which child of a direct-mode node (lines 855 to 861); the children and their outputs do not depend on it [C; observed: the two copies of run K agree count by count and digest by digest].

**S1** (line 1104). `while (in >> N4 >> m >> osz >> stb >> r)` ends at the first token that is not a number or exceeds its type. [T: a 291-line list with N4 of line 3 raised by 2^64, or made non-numeric, or with m = 2^40: exit 0, "orbits=2 roots=2" in the header, the search runs on two orbits.] The checker `check_d5_runs_lowmem.py` takes the number of roots from the header and does not read the list; it does compare the sha256 of the list in the meta files with `HASHES*.txt`, so a different list is refused, but a truncated reading of the right list would not be. Excluded for the runs by Section 4. Proposed limit for the errata list (passed on by the orchestrator): the checker should compare `orbits=` with the number of lines of the list.

**S2** (lines 74, 255 to 263, 1104, 1109). The canonical form of a frame is computed with a 16-entry renumbering array indexed by the block numbers of the list member, and the string is read without a length check. A member with 17 or more blocks, or a short string, gives writes outside the array: undefined behaviour. [T, each of the three bad lists in seven runs of the same command: 17 blocks: FATAL "entry canonicalisation" seven times; 30 blocks: abort "stack smashing detected" six times, FATAL "entry canonicalisation" once; a 10-character string: FATAL "entry canonicalisation" four times, segmentation fault three times. 16 blocks: accepted and handled correctly. The outcome is not fixed, so none of the stops is a guarantee; no run of the 21 went on to search.] Excluded for every list by Section 4.

**S3** (lines 456 to 467, 508). The amount the oscillation term must reach is computed in 128 bits and cast to 64; the first sweep that is compared with it has no stop on the number of blocks (the second has, line 470). With the constants of run K the amount is below 2^(m+7) [X], in general below 2^(m+15) [X: the excess of the hyperplane sum over 31 tau is below 2^18 units]; the sweep's own sum is below 2^(m+6). So both are exact for m <= 48 whatever the admissible constants, and for m <= 56 with those of run K (the cast itself holds up to 57). A node has at most (blocks of the root) + 32 blocks, the 32 labels outside the root [C]; with S2's condition that is at most 48. In run K the function is called at pair-root nodes only (at most 21 blocks). A remark, not a defect of any run.

### 2.6 Break tests [T]

Released binary (140f17f5...), list `data/d4_f4760_orbits.txt` (291 orbits), tau = floor = 4760, `roots=0-0` and the options of run K unless said otherwise. Scripts and outputs: `bt/` in the zip (`bt1.out`, `bt2.out`; the six repetitions of T2, T2c, T3: `bt4.out`).

| test | input | outcome |
|---|---|---|
| T1, T1b, T1c | line 3 of the list: N4 + 2^64; non-numeric N4; m = 2^40 | exit 0, header `orbits=2 roots=2`: **silent** (S1) |
| T2 | one more member with 17 blocks | FATAL "entry canonicalisation" in 7 runs of 7 (S2) |
| T2b | one more member with 16 blocks | accepted, 292 orbits, run normal |
| T2c | one more member with 30 blocks | abort "stack smashing detected" in 6 runs of 7, FATAL "entry canonicalisation" in 1 (S2) |
| T3 | string of 10 characters in line 3 | FATAL "entry canonicalisation" in 4 runs of 7, segmentation fault (exit 139) in 3 (S2) |
| T4, T4b | tau = 2^62; tau = 99999999999999999999 | exit 0, "roots 0"; header shows the value, the second clamped |
| T4c, T4d | tau = -5; floor = -4760 | FATAL "tau must be >= floor"; FATAL "list entry at or below the floor" |
| T4e | floor = 9223372036854775807/2000000000000000 | accepted; run as with any floor below the list |
| T5, T5b, T5c | tau_den 4097; floor_den 0; `shard=0/0` | FATAL; FATAL; arithmetic exception (exit 136) |
| T6, U_pen64 | `pen=64` (W = 2,080, the largest allowed) | runs; on list 4740, root 0, the root line has the pair roots (16,067), nodes (28,319) and leaves (0) of the reference run U_pen32 with `pen=32`; inside direct mode the counts and the closed nodes differ (801 each, other digests), as they may with another number of rounds |
| U_pen65, U_pen400 | `pen=65`, `pen=400`, list 4740, root 0 | FATAL "penalty bound: too many rounds for the 16-bit check" (on list 4760, root 0, no node reaches the check: T6b, T6c end normally) |
| T7, T7b, T7c | `penmaxm=17`; `splitmaxm=17`; `gamma=590/2` | FATAL each |
| T8 | `eval=` of a partition with 31 blocks, 30 of them in a hyperplane | FATAL "too many blocks in a hyperplane" |
| T9 | N4 of the first list line + 1 | FATAL "root value in the list differs from the exact evaluation" |

### 2.7 The instrumented copy [I]

`mkinstr.py` (in the zip) makes a private copy of the published source by 28 text replacements; each adds calls that record the maximum of a quantity per thread and merge it under a lock; three stop conditions were added and never fired (the amount of S3 does not fit 64 bits; a negative oriented sum; a subset sum above 32 bits). The search is unchanged. Run with the command of run K and `roots=r-r` for r = 154 (the only root of runs J and K with direct-mode nodes above 16 blocks), 0 (largest number of leaves) and 12557 (a root with 11 blocks): 380 s, 837 s and 16 s. For each root all deterministic fields of the root line (those the checker compares, the rule fields and the digest of the closed nodes) and the number and digest of the leaf lines equal those of run K [T: `cmp.py`, output `instr/instr_compare.txt`; root 0: 9,780,850 leaves, digest equal]. The maxima are the "measured" column of 2.4; the files `r154.maxima`, `r0.maxima`, `r12557.maxima` are in the zip.

### 2.8 Verdict

**Exact in the runs of the claim, with margin.** The smallest margins are those of the design, not of the data: 8-bit lanes hold at most 124 of 127 and 16-bit re-check values at most 64,480 of 65,535 whatever the input, by the number of labels and by the stop at W = 2,080. Of the quantities that grow with the data the largest is the split bound, at most 103 of 127 bits in run K. For inputs in general the program is exact whenever it does not stop, provided the list is well formed with at most 16 blocks per member (S1, S2).

## 3. The other versions of `d5glue.cpp`

| version | package, member | sha256 | lines | claim |
|---|---|---|---|---|
| 7 | `solvers/solvers-code-v7.zip`, `solvers-code-v7/src/d5glue.cpp` | 24472628fdabe1983e3a05facf00daa84c9ba4ef7553f5b9c976ab9c0400f309 | 1,336 | C7 (run J), control job of run K |
| 5 | `solvers/solvers-code-v5.zip`, `solvers-code-v5/src/d5glue.cpp` | 2b1ff5e138dc7d9d7987c353380369386701334cb0f348f0f5f204a64c9895d7 | 1,152 | C4 |
| 3 | `solvers/solvers-code-v3.zip`, `solvers-code-v3/src/d5glue.cpp` | 17125d94c0281682457b0be71f1e38699e33c102f8fd3505e18ed555cf810921 | 851 | C2 |

**Version 7 against 7.3** [T: `diff`; C]. Every line of version 7 that is not in 7.3 is the usage comment, the header format and the loop over the first-level tasks. 7.3 adds the pieces, the task-time file and the hand-over of children; no arithmetic. Options of run J = those of run K. So Section 2 holds for run J and the control job with their constants (table below).

**Version 5 against 7.3** [T: `diff`; C]. The lines of version 5 that are not in 7.3 are: the usage comment; one line of option parsing; the bookkeeping and writing of the leaves at the end of a root (7.3 writes them in blocks and checks write errors, version 5 does not check them; the checker compares the lines of the leaf files with the `above=` counts of the log); the header and log lines; the loop over the first-level tasks; one line of the planted test. Every arithmetic line of version 5 is in 7.3 [T: the 24 functions and lines named in `chk_lines.py` are found verbatim in versions 7 and 5, the direct-mode function up to the hand-over lines]. Options of the runs of C4: those of run K without `topclose`.

**Version 3 against 7.3** [T: `diff` of the whole file and of `penBound`; `chk_lines.py`; C]. Found verbatim in both: `kExceeds`, `penThresh`, `exactH4`, `directCapH4`, `sweep5blk`, `phiExceeds`, `exceeds`, `computeOsc`, `range16`, `oscSweepD`, `oscSweep`, `oscNeed`, `penMinL`, the canonical form, the key of the candidate index, `consistent`, `capOf`, the list reader, FloorCap and the root test. Different:
- no split bound; no stabiliser reduction; direct mode without restricted placements and without its two stops (it has no array that depends on the block count; leaves are behind the stops of `kExceeds` and `sweep5blk`);
- the penalty bound is the same function without the last part (placements); its re-check has the same stop at W > 2,080 (line 390);
- Gamma may be any fraction between 224 and 294.7 with denominator up to 4,096 (line 652 of version 3); the largest 128-bit expression then has 116 bits at the guard [X]; the runs of C2 use 224;
- **S4**: `penmaxm` (default 13) has no upper limit. The subset sums of the penalty bound are 32-bit and reach 2^m W: with `pen=32` they fit up to 21 blocks, with 64 rounds up to 20 [X]. A larger value would wrap without notice. The runs of C2 used `penmaxm=13` [M: header of both logs]; the check "at most 16" exists from version 4 on.

**Constants and maxima of the runs** [M: `run_maxima.py` on every log of the published archives; X: `bits_runs.py`]:

| run | engine | tau, Gamma | nodes outside direct mode | direct-mode nodes without penalty bound | largest 128-bit expression: guard / block counts of the run | largest printed counter of one process |
|---|---|---|---|---|---|---|
| K, both copies | 7.3 | 18739679/3968, 589/2 | 1,111,541,946 per copy, all at depth 1 | 40,202, root 154 | split 122 / 103 bits | 1,867,334,146 |
| K, control job | 7 | same | 16,411,161, depth 1 | 0 | same | 1,872,125,771 |
| J, both copies | 7 | 2342783/496, 589/2 | 953,074,838 per copy, depth 1 | 40,202, root 154 | split 119 / 100 | 3,556,209,847 |
| C4, list run | 5 | 4740, 589/2 | 198,270,377, depth 1 | 0 | split 110 / 91 | 151,154,746 |
| C4, threshold runs (two) | 5 | 2351283/496, 589/2 | 198,173,366 each, depth 1 | 0 | split 119 / 100 | 151,046,831 |
| C2, both runs | 3 | 4760, 224 | 5,807,364 each, depth 1 | (no such counter) | node test 92 / 73 | 28,779,100 |

In the runs of C2 the full penalty bound was called outside direct mode at nodes of 5 to 13 blocks and at no other [M: `penByM`]. In every run the lists have at most 11 blocks per member (Section 4), so pair-root nodes have at most 21.

**Verdicts.** Versions 7 and 5: as 7.3. Version 3: exact in the runs of C2, with margin; S4 in addition to S1 to S3.

## 4. Every run against its list (S1, S2 excluded by record)

Program: `run_list_table.py SHARED_ROOT` (in the first zip; ten runs, four lists) and its extension `run_list_table2.py SHARED_ROOT` (in the second zip; sixteen runs, six lists, the relations between the lists). It takes each list from the published package, counts its lines and the lines above tau with integers (N4 * 448 * q > p * 2^30), and reads the first line of every log and every meta file in every archive of the run. Outputs: `run_list_table.out`, `run_list_table2.out` (last line: "ALL RUNS: orbits= and roots= of every log equal to the list; all relations hold").

**Lists** [M]:

| list | package and member | sha256 | lines | values N4 | largest number of blocks | every line: 5 fields, numbers in range, 30 characters, normal form, pair-free, field m = number of blocks |
|---|---|---|---|---|---|---|
| `d4_lit_f4722_pairfree.txt` | `solvers/lists/runK_addon.zip`, `data/` | 89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207 | 30,179 | 11,318,329,344 to 11,475,615,744 | 11 | yes |
| `d4_lit_f4723_pairfree.txt` | `solvers/lists/runJ_addon.zip`, `data/` | b61099ea855c98e4ceb2a0247543cc175890ae12f02ee24f166534391c8caf45 | 30,089 | 11,320,426,496 to 11,475,615,744 | 11 | yes |
| `d4_f4740_orbits.txt` | `solvers/solvers-code-v5.zip`, `solvers-code-v5/data/` | 1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40 | 4,185 | 11,362,369,536 to 11,475,615,744 | 10 | yes |
| `d4_f4750_orbits.txt` | `solvers/solvers-code-v3.zip`, `solvers-code-v3/data/` | f7e39288054d1e5809979ad219ec603e344f6bcd87a438b57d7a39b541c97227 | 1,972 | 11,391,729,664 to 11,475,615,744 | 10 | yes |
| `d4_f4760_orbits.txt` | `solvers/solvers-code-v3.zip`, `solvers-code-v3/data/` | 0f561f8968e33b071c792a0a38f4f233eb4b059c16e4901c2bf2dcae345b6d58 | 291 | 11,416,895,488 to 11,475,615,744 | 10 | yes |
| `d4_lit_f4736_pairfree.txt` | `solvers/solvers-code-v5.zip`, `solvers-code-v5/data/` | e2718b92c3b69c20bb7843b4d820521474178596d3e5333a5c21ac4a712e726c | 5,460 | 11,351,883,776 to 11,475,615,744 | 10 | yes |

The first five are the lists of the five floors of Claim C3. No run of mine reads the file of the floor 4760 as its list (the runs of C2 read the file of the floor 4750 and search its 291 members above 4760); the list of the floor 4736 is read by the supporting runs of C4 only.

**Relations between the list files** [M], each "yes" in `run_list_table2.out`:
- the 4750 file is the first 1,972 lines of the 4740 file and the 4760 file its first 291 lines, byte for byte; these are exactly the lines of the 4740 file above 4750 and above 4760;
- the lines above 4740 of the lists of the floors 4722, 4723 and 4736 are the 4740 file, line by line; the lines of the 4722 list above 4723 are the 4723 list, those above 4736 the 4736 list;
- my own build at the floor 4720 (`solvers/lists/d4_list_f4720.zip`): its files cut at 4722 and 4723 are the lists of runs K and J, byte for byte; my own builds at 4740, 4750 and 4736 (`d4_list_f4740.zip`, `d4_list_f4750.zip`, `d4_list_f4736.zip`, member `orbits.txt`) are the files of those floors.

So the five lists of C3 are nested as they must be, and each is the output of my builder as well as the file the runs read.

"Normal form": block numbers in order of first appearance; so the largest block number is the number of blocks minus 1, at most 10, against the 15 the reader can hold.

**Runs** [M]. "Equal" = the header of every log names this list, `orbits=` is the number of lines of the list, `roots=` is the number of lines above tau counted here, no line lies at or below the floor of the run, and every meta file carries the sha256 of the list.

| run | claim | engine (source sha256) | archives | logs | tau | floor | list lines | lines above tau | `orbits=`, `roots=` in the logs | meta files with the list hash | result |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K, copy 1 | C5 | 7.3 (2aad0536) | 76 | 76 (22 of pieces) | 18739679/3968 | 4722 | 30,179 | 30,090 | 30179, 30090 in all 76 | 76 of 76 | equal |
| K, copy 2 | C5 | 7.3 (2aad0536) | 76 | 76 (22 of pieces) | 18739679/3968 | 4722 | 30,179 | 30,090 | 30179, 30090 in all 76 | 76 of 76 | equal |
| K, control job (shard 55) | C5 | 7 (24472628) | 1 | 1 | 18739679/3968 | 4722 | 30,179 | 30,090 | 30179, 30090 | 1 of 1 | equal |
| J, copy 1 | C7 | 7 (24472628) | 64 | 64 | 2342783/496 | 4723 | 30,089 | 29,752 | 30089, 29752 in all 64 | 64 of 64 | equal |
| J, copy 2 | C7 | 7 (24472628) | 64 | 64 | 2342783/496 | 4723 | 30,089 | 29,752 | 30089, 29752 in all 64 | 64 of 64 | equal |
| C4, list run | C4 | 5 (2b1ff5e1) | 1 | 16 | 4740 | 4740 | 4,185 | 4,185 | 4185, 4185 in all 16 | 16 of 16 | equal |
| C4, threshold run, first | C4 | 5 (2b1ff5e1) | 1 | 16 | 2351283/496 | 4740 | 4,185 | 4,185 | 4185, 4185 in all 16 | 16 of 16 | equal |
| C4, threshold run, second | C4 | 5 (2b1ff5e1) | 1 | 16 | 2351283/496 | 4740 | 4,185 | 4,185 | 4185, 4185 in all 16 | 16 of 16 | equal |
| C2, run at 4760 | C2 | 3 (17125d94) | 1 | 1 | 4760 | 4750 | 1,972 | 291 | 1972, 291 | 1 of 1 | equal |
| C2, second run at 4760 | C2 | 3 (17125d94) | 1 | 1 | 4760 | 4750 | 1,972 | 291 | 1972, 291 | 1 of 1 | equal |
| C4, list run 2 (orchestrator's machine) | C4 | 5 (2b1ff5e1) | 1 | 16 | 4740 | 4740 | 4,185 | 4,185 | 4185, 4185 in all 16 | 16 of 16 | equal |
| C4, supporting list run | C4 | 5 (2b1ff5e1) | 1 | 16 | 18803685/3968 | 4736 | 5,460 | 5,362 | 5460, 5362 in all 16 | 16 of 16 | equal |
| C4, supporting list run | C4 | 5 (2b1ff5e1) | 1 | 16 | 4738 | 4736 | 5,460 | 5,366 | 5460, 5366 in all 16 | 16 of 16 | equal |
| C4, supporting list run | C4 | 5 (2b1ff5e1) | 1 | 16 | 47397/10 | 4736 | 5,460 | 4,187 | 5460, 4187 in all 16 | 16 of 16 | equal |
| C4, supporting list run, first | C4 | 5 (2b1ff5e1) | 1 | 16 | 9399775/1984 | 4736 | 5,460 | 5,366 | 5460, 5366 in all 16 | 16 of 16 | equal |
| C4, supporting list run, second | C4 | 5 (2b1ff5e1) | 1 | 16 | 9399775/1984 | 4736 | 5,460 | 5,366 | 5460, 5366 in all 16 | 16 of 16 | equal |

The last six rows are new in version 2. The second list run of C4 was published by the orchestrator on 18 November (`solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run2_orchestrator.zip`, 769,607 bytes, sha256 bc21189e8f58cf9f42ac9e6afd3c42a520ed8aab5f615aea9117cf305dd2076d); compared with run 1 root by root in Section 12.3. Of the supporting runs the paper names the one at 18803685/3968 (the floor of the second engine's list run); the other four are list runs of the same engine at nearby thresholds, in the folder but not named in the paper.

Archives: `solvers/runs/d5_tau18739679_3968_f4722_1_g589_2_list_top_k<c>_s*.zip` and `..._pc*of*_k<c>_s*.zip` (run K), `..._list_top_ctl_s55.zip`, `d5_tau2342783_496_f4723_1_g589_2_list_top_copy<c>_m*.zip` (run J), `d5_tau4740_1_f4740_1_g589_2_list_run1_runner3.zip`, `d5_tau2351283_496_f4740_1_g589_2_v5_runner12.zip` and `..._runner13.zip`, `d5_tau4760_f4750_g224.zip` and `..._rerun_runner1.zip`; supporting runs: `d5_tau18803685_3968_f4736_1_g589_2_list_run1_runner3.zip`, `d5_tau4738_1_f4736_1_g589_2_list_run1_runner12.zip`, `d5_tau47397_10_f4736_1_g589_2_list_run1_runner11.zip`, `d5_tau9399775_1984_f4736_1_g589_2_list_run1_runner13.zip`, `..._list_run2_runner2.zip`.

So in every run behind a claim, and in every supporting run, the engine read the whole list (S1 and S7 excluded), and every list is inside the reader's assumptions (S2 excluded; S3 with it).

## 5. The orbit programs

| program | package, member | sha256 | lines | claim |
|---|---|---|---|---|
| `d5orbits_stream.cpp` | `solvers/solvers-code-v7.zip`, `solvers-code-v7/src/` | d2d72dd21c14751b48d33c20ed209e6cb917e13a6933b941e6db24c18d3879db | 241 | C5, C7 (binary 0c5ce3f2...) |
| `d5orbits.cpp` | `solvers-code-v5.zip` and `solvers-code-v7.zip`, same file | 7b58573f8fe6cc417f208d228f1476ddee0730ba4e7c4a0cf1444c2063737eb0 | 228 | C4 |

The two differ in `main` only (reading in chunks) [T: `diff`]. Line numbers of the stream version.

**Values** [C]:
- Leaf line `A root partition S5 m oscW oscM`: four u64 and a `long`; a number that does not parse or exceeds 64 bits stops the program ("bad A line", line 198) [T]. Characters outside 0-9a-z stop it (200) [T]; so block numbers are at most 35, inside the 64-entry renumbering array.
- Sweep (59 to 73): plain `int` sums of at most 62 signs; u64 totals at most 124 * 2^39; stop at more than 40 blocks (60). Level-4 value of a restriction: sweep shifted by 30 minus its block count, below 2^36 (118).
- K_5: numerator 13440 * S5 - 141 * Wt in 128 bits (207); comparison with f and the sort in 128 bits (209, 215). In the records: S5 <= 51,744, Wt <= 20,608, numerator <= 692,533,632, at most 11 blocks, in runs K and J alike [M: `orbit_maxima.py` on `exceptions5.txt` of both records].
- `f_num`, `f_den` by `atoll`; `f_den >= 1` is checked; (f_num - 3360 f_den) is formed in 64 bits (215): exact for f_den below 2.7 * 10^15; the runs have 3968, 496 and 1 (S6).
- Every group element used is verified to be one and the image is recomputed from it (137), so a representative written is an image of an input partition whatever else happens.

**Floating point** [C]: lines 169, 179, 182 (timers), 208, 213, 214, 217, 223: the decimal columns H, omega, K of the orbit file and the level table of the terminal output (grouped by the rounded H, line 217). The mark `NOT_ABOVE_f`, the order of the file and the integer columns are exact. `exceptions_exact.py` recomputes the fractions from the integer columns and stops if a decimal column is off by more than 10^-5.

**S5** (lines 191, 192). The comparison of a leaf's values with the recomputed ones shifts by the `m` and `oscM` of the leaf line, which are not limited; a shift by 128 or more is undefined and here acts modulo 128. [T: a leaf line of run K with m and oscM raised by 128 is accepted by both programs and the orbit file is byte-identical to the one from the true lines; m raised by 64: FATAL; S5 + 1 and oscW + 1: FATAL.] The values of the leaf line are used for this comparison only; the orbit file is written from the recomputed S5, m, Wt. In the runs the lines come from the engine, which stops above 34 blocks; the records have at most 11.

**Verdict.** What the programs write is exact for every input they accept. The cross-check against the engine is complete for block counts below 64, which covers everything the engine can write.

## 6. Scripts

**Python.** `program_table.py` lists every version of every script in the packages with its sha256 and scans its syntax tree for float constants, true division, `float()`, `round()`, `math`, `numpy` and imports outside the standard exact ones [T; output `program_table.out`]. Result for the scripts behind claims: Python integers (unlimited) and `fractions.Fraction` only, no true division anywhere, floats at these places:

| script (versions in the packages) | claims | floats |
|---|---|---|
| `check_d5_runs.py` (3 versions), `check_d5_runs_lowmem.py` (3 versions) | C2, C4; C5, C7 | none |
| `assemble_pieces.py` | C5 | line 129: sums of the eight time fields; line 159: the largest of the printed `best=` values of the pieces becomes the `best=` of the shard. Counters are summed as integers, digests modulo 2^256. Neither field is compared by a checker |
| `close_accept_parts.py` (4 versions), `close_accept.py`, `compare_copies.py`, `check_floor.py`, `verify_closed.py`, `check_top_nodes.py`, `merge_d5_orbits.py`, `derive_lit_list.py` | C3, C5, C7 | none |
| `exceptions_exact.py` | C5, C7 | line 30: stops if a decimal column differs from the exact fraction by more than 10^-5; lines 37, 42: printing. Its output is the exact fractions |
| `compare_d5_orbits.py`, `check_d4_shards.py` | C4; C3 | printing and the sum of seconds |

The sha256 of each version is in `program_table.out`; those of the tree of run K are the 90 lines of its `HASHES.txt`.

Two properties worth stating [C]: `check_d5_runs_lowmem.py` reads counters with `int()` and compares them as integers; a leaf file is checked line by line (7 fields, 62 characters) and summed as digests modulo 2^256. `merge_d5_orbits.py` recomputes the mark `NOT_ABOVE_f` with integers and requires `stabiliser * orbit size = 639,959,040` on every line.

**Shell** (`run_d5.sh`, `run_piece.sh`, `reduce_leaves.sh`, `list_orbits.sh`, `run_shards.sh`, `merge_d4.sh`): shell arithmetic in `merge_d4.sh` only (a counter of duplicate archives and the loop over the shard numbers); numeric tests on exit codes, argument counts, the piece numbers and one line count [T: search for `$((`, `expr`, `bc`, `let` and the numeric test operators]. No quantity of the mathematics passes through the shell.

**Verdict.** Exact for every input.

## 7. The level-4 programs (C1, C3) and the table of the search (C9)

All in `solvers/solvers-code-v3.zip`, `-v5.zip`, `-v7.zip` with the same content [T: `program_table.out`]:

| program | sha256 | lines |
|---|---|---|
| `src/d4search.cpp` | 6337561d31f63dd1937b857fbdd8d892a13623b814c8e9694417ef67d5f9656f | 306 |
| `src/d4canon.cpp` | 1cc51886f4b21c5a7f92a640683e5befd4b692b3cd329feded6be0c318563eb5 | 81 |
| `src/d4orbits.cpp` | a397e9a319a6940657a7c2d1e90dcaa11218ca9d139bd39ac869d33424afdbdd | 54 |
| `src/d3table.cpp` | 6392d3ff2db07474c0999e50a2f09fc7867996ba8e171c11ec6b7fa3492d19c5 | 160 |
| `src/d3orbits.cpp` | c4edcaa0204254f0a6e65b22f497e7145173681001376a6bad7cb8e37d708555 | 85 |
| `src/osctab.cpp` | 0b4d8ce16f0f8bf77cd8a165e41795bd5cca6431914978b6ae18dbf433f8fd8e | 34 |

**Runs.** For C3: the builds of the list at the floors 4720 (512 shards; the lists above 4722 and 4723 are cut from it), 4740 (64 shards) and 4750 (16 shards), archives `solvers/lists/d4_list_f4720.zip`, `d4_list_f4740.zip` and `d4_list_f4750.zip`; a fourth build at 4736 (64 shards, `d4_list_f4736.zip`) made the list of the supporting runs of C4. Their records are in Section 12.3. For C1: **not these builds**. The builds treat pair-free partitions only and use every reduction; what the paper cites for C1 are runs of 11 November "with and without" the rules R1, R4 and R2'. Version 1 said "For C1 the same runs"; that was wrong (correction 4). Section 7.1 gives what exists of the runs of 11 November, and their repetition. What the builds do show is the statement for pair-free partitions: every list has the largest value N4 = 11,475,615,744, that is 4788 = 13440 * 57/160, on its first 11 lines [M]. For C9 (`osctab.cpp`): the program reads no data and has one run, which takes less than a second; repeated in Section 7.1.

**`d4search.cpp`** [C]:
- 8-bit lanes: sums of at most 30 signs, doubled at most 60; the pair bound adds a byte of at most 64 to twice a difference of at most 60: at most 184 of 255. 16-bit lanes of the coupled bound: labels weighted by at most 7 frames, at most 210, doubled 420. For every input.
- frame values: 16-bit, 4096 * Phi_3 <= 57,344; prefix indices 32-bit, below Bell(14) = 190,899,322; both from tables written by `d3table`.
- sums and comparisons: `long` and 128 bits; the largest product has about 50 bits before the 128-bit multiplication by the denominator. Exact value of a leaf: a sum of at most 2^30 bytes of at most 15, shifted by 30 minus the block count, at most 15 * 2^30. Block counts are at most 30, the number of labels; there is no stop and none is needed.
- counters u64: per shard up to 5,711,577,786 nodes, 4,361,850,104 at one label index (above 32 bits); over the 512 shards 2,262,558,317,636, summed in Python [M: `d4_maxima.py`].
- floor `p q` by `atoll`, unchecked; 256 (p - 3360 q) and 112 q in 64 bits (S6). The runs have q = 1 and p = 4720, 4740; the log prints them and `check_d4_shards.py` requires q = 1.
- the reader of the level-3 orbit list has the form of S1; here a stop guards it: the program ends with an error unless the smallest value read lies below what the floor needs (line 274), and the list is written in descending order, so a reading that stops early cannot lose a root [C].
- the level-3 tables are mapped into memory (lines 43 to 45, 222, 223) and their sizes are not checked: S11, tested in Section 12.2 [C, T].
- floating point: lines 279, 300, 301, 303: timer and printed decimals.

**`d4canon.cpp`, `d4orbits.cpp`** [C]: block numbers in 32-entry arrays (leaves written by `d4search`: at most 30 blocks); the reader of the leaf file has the form of S1 and S2 (no length check of the string; tested in Section 12.2, S10). By record: the orbit program says it read 1,097,725 and 177,938 leaves, the shards say they wrote 1,097,725 and 177,938; 34,810 and 4,185 orbits, as many as the lines of the orbit files; consistency "ok" [M: `d4_maxima.py`]. The lists are also compared byte for byte with the other builder's (Claim C3), which catches any loss. Floating point: one printed decimal each.

**`d3table.cpp`, `d3orbits.cpp`, `osctab.cpp`** [C]: no input data. Counts per point are bytes of at most 7 (15 in `osctab`); values 4096 * Phi_3 in 16 bits; the program checks its node counts against the Bell numbers and the histogram total against Bell(14). Floating point: printed decimals; `osctab.cpp` line 27 prints a column with a square root for comparison, the table itself is integer.

**Verdict.** Exact in the runs of the claims, with margin; for inputs in general the floor must be a fraction with small terms and the leaf files well formed.

### 7.1 Claim C1: the runs of 11 November and their repetition; the tables; the table phi (new in version 2)

**What the sources say.** `solvers/README.md`, Section 3, "Checks done": "(i) max H_4 = 57/160 with and without R1, R4, R2' (832 optimal leaves without reductions, 11 orbits, 250,880 labelled); (ii) the list above 4760: 291 orbits, 23,848,160 labelled partitions, identical per level to the list in the audited repo; (iii) leaf counts at three floors equal to the literature agent's independent enumerator". The paper quotes (i) and (iii) for C1, as evidence beside the literature agent's computation, on which its Computation `comp:H4` rests.

**What exists of 11 November.** No log, no command line, no record of the options. The runs were made on the machine of this document in the first hour of the program (its working directory was created at 22:46 UTC), while the program was still being changed. What exists are 19 leaf and orbit files with their modification times. They are in `solvers/c1-d4search-rerun.zip`, directory `old/`, with the times kept, and listed with sha256 in `old/MTIMES.txt`:

| file and time (11 November, UTC) | lines | configuration of the published program that gives the same set of lines today |
|---|---|---|
| `d4_f4819.txt` 22:50:29; `d4_f4803.txt` 22:50:30 | 0; 0 | any: no partition lies above these floors |
| `d4_f4787.txt` 22:50:49; `d4_f4787_v2.txt` 23:06:52 | 236 | `norank2` (run N) |
| `d4_f4787_npf.txt` 22:51:42 | 236 | `nopairfree norank2` (run O; the same set as N) |
| `d4_f4787_npf_nok.txt` 22:52:51 | 832 | `nopairfree nokernel norank2` (run D) |
| `d4_f4780.txt` 22:55:36; `d4_f4780_v2.txt` 23:08:36 | 1,548 | `norank2` (run P) |
| `d4_f4787_v3.txt` 23:12:50 | 388 | default (run A); `nopairfree` (run B) |
| `d4_f4780_v3.txt` 23:13:07 | 2,528 | default (G); `nopairfree` (H) |
| `d4_f4760.txt` 23:23:42 | 15,573 | default (L); `nopairfree` (M) |
| `d4_f4770_t.txt` 23:29:37 | 6,358 | default (J); `nopairfree` (K) |
| the four files `d4_f4787*_orbits.txt`, 22:51 to 23:12 | 11 each | one sha256 (9edc075c...512e): the first 11 lines of the published list |
| `d4_f4780_canon.txt` 23:30:39; `d4_f4780_brute.txt` 23:30:45 | 59 each | one sha256 (d01dbf38...9588): `d4canon` and `d4orbits` on the same leaves, the cross-check named in the README |
| `d4_f4760_orbits.txt` 23:30:45 | 291 | the published list of the floor 4760, byte for byte (0f561f89...6d58) |

So the files of 22:50 to 23:08 come from a state of the program that had the rules R1 and R4 and not yet R2'; the rule R2' was added at about 23:10 (the names `_v2`, `_v3` are mine of that hour). "832 optimal leaves without reductions" is the file of 22:52:51. Every file is reproduced as a set of lines by the published program (source 6337561d...) in the configuration named: the published source contains the earlier states as options [T].

**The repetition** [T: `run_c1.sh`, `run_c1b.sh`, `run_c1c.sh` and their outputs, 18 and 19 November; binary 1a219477... built from the published source; 4 threads; every log, leaf file and orbit file is in the zip, directory `new/`].

| run | floor | options | roots | tasks | nodes | complete partitions scored | leaves above the floor | largest value scored | seconds |
|---|---|---|---|---|---|---|---|---|---|
| A | 4787 | none (R1, R4, R2' on) | 539 | 23,760 | 18,006,610 | 337,782 | 388 | 4788 | 5 |
| B | 4787 | `nopairfree` | 544 | 23,880 | 18,010,411 | 338,752 | 388 | 4788 | 5 |
| C | 4787 | `nopairfree nokernel` | 544 | 23,880 | 86,633,470 | 1,278,198 | 1,440 | 4788 | 23 |
| N | 4787 | `norank2` | 91 | 3,974 | 86,486,141 | 219,957 | 236 | 4788 | 35 |
| O | 4787 | `nopairfree norank2` | 93 | 4,024 | 86,502,522 | 220,302 | 236 | 4788 | 35 |
| **D** | 4787 | `nopairfree nokernel norank2` (R1, R4, R2' off) | 93 | 4,024 | 481,162,534 | 1,306,532 | **832** | 4788 | 193 |
| **E** | 4788 | the same | 93 | 4,024 | 376,326,412 | 925,586 | **0** | 4788 | 155 |
| F | 4788 | `nopairfree` | 544 | 23,880 | 13,871,954 | 266,609 | 0 | 4788 | 4 |

Every leaf above 4787 has N4 = 11,475,615,744, which is exactly 4788. In each of A, B, C, N, O, D the orbit program finds 11 orbits with 250,880 partitions, "consistency ok", and writes the same orbit file (sha256 9edc075c...), the first 11 lines of the published list. Runs D and E together are statement (i): with the three rules off, no partition lies above 4788 (E) and 832 leaves have the value 4788 (D). "Without reductions" has to be read as "without R1, R4 and R2'": the choice of the root (R2) and the bounds R3, R5, R6 are on in every run.

Lower floors, leaves above the floor:

| floor | default | `nopairfree` | `norank2` | R1, R4, R2' off | orbits, in every configuration and for the old and the new files = the lines of the published list above the floor |
|---|---|---|---|---|---|
| 4780 | 2,528 (G) | 2,528 (H) | 1,548 (P) | 5,584 (I) | 59 |
| 4770 | 6,358 (J) | 6,358 (K) | | | 131 |
| 4760 | 15,573 (L) | 15,573 (M) | | | 291 |

[T: `c1c.out`, part 3, "ORBITS OF ALL LEAF FILES = PUBLISHED LIST: yes", for 24 leaf files: 14 of the repetition and 10 of 11 November.]

**Check (iii), "leaf counts at three floors".** No record says which floors and which counts were meant. They can be identified. With the frame bound alone (`direct=99 lpb=99,99`) and the three rules off, the published program reaches exactly as many complete partitions as the literature agent's `d4bb` at its three thresholds, from the same numbers of roots [T: runs Q, S, U; the other side: `logs/d4_L40.log`, `d4_L56.log`, `d4_L72.log` in `literature/baseline-code-logs.zip`, read for this document]:

| floor (L of `d4bb`) | roots: mine, `d4bb` | complete partitions scored: mine, `d4bb` | of them above the floor |
|---|---|---|---|
| 4820 (40) | 13, 13 | 6,728, 6,728 | 0 |
| 4804 (56) | 14, 14 | 530,680, 530,680 | 0 |
| 4788 (72) | 93, 93 | 16,671,664, 16,671,664 | 0 |

At the floors one unit lower, 4819 and 4803, where the two empty files of 11 November are, my numbers are 12,496 and 719,040; the comparison is with the floors 4860 - L. Three more equal counts: 832 leaves at the value 4788 with the kernel rule off (run D; `d4bb` at L = 72), 236 with it on (run N; `d4bb -kernel`), and 1,548 partitions above 4780 with the kernel rule (run P; the literature agent's list builder, `literature/d4-lists.md`). The two programs count nodes differently (838,585,170 against 6,791,056,166 at 4788), so only roots and complete partitions can be compared. This is a comparison of counts made with knowledge of the other program's numbers, not a blind one.

**The level-3 tables** [T: `run_tables.sh`, `tables.out`, `run_tables2.sh`, `tables2.out`; logs `d3table.log`, `d3orbits.log`]. Rebuilt on 18 November with `d3table` and `d3orbits` from the published sources: 190,899,322 partitions (the Bell number of 14), largest value N = 82,944, that is H_3 = 82944/229376 = 81/224, on 3,920 partitions in 5 orbits; 7,118 orbits, "consistency ok". The 29 table files that `d4search` reads, `d3_orbits.txt` and `d3_hist.txt` are byte-identical to the files of 11 November which every run above used, and the 29 sizes are 2 or 4 bytes times the Bell numbers (which excludes S11 on my machine). `d3_top.bin`, read by `d3orbits` only, differs as a file and holds the same 17,096,122 records in another order (the threads write it as they finish).

**The table phi (C9)** [T: `run_osctab.sh`, `osctab.out`, in the second zip]. `osctab` run again: the smallest oscillation of a set of s directions is 0, 1, 2, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 5, 5, 4 for s = 0 to 15, the row printed in Computation `comp:C:phi` of the paper, and the set function decreases at 16,935 pairs, as stated there. The constant `PHI` in the source of all four engine versions is 0, 1, 2, 2, 2, 3 and then 4 throughout: at every size at most the computed minimum, and the largest nondecreasing function with that property. The log of Verifier 2's program has the same sixteen numbers as `PHI`; the structure agent's log has the same 16,935. Ranges [C]: counts of at most 15 in 8-bit lanes, a table of 2^15 bytes, no input; an output file name in a missing directory ends in a crash, as for the other programs.

## 8. Programs in my package that are not mine, or behind no claim

- `pb_check.py` (sha256 792290d027e95a4741ab632f7475e91f30ddedf6cd7922e3cc8da0ea091ff265) is the reductions agent's checker, copied unchanged into `solvers-code-v7.zip`. It holds weights and sums in 64-bit numpy arrays (lines 26 to 46) and accepts a constructed certificate, as its author found. In my package it is called by `selftest_d6.sh` only, when numpy is present, on certificates dumped by `d6glue`; no claim C1 to C13 rests on that call. Its use by its author is the author's to account for.
- `foreign/tb_node_check.cpp` (sha256 d5af9bb14f776d85d7d2e3094fa5ad037de931493858d5c3b2b43381571fe1d6), the reductions agent's test of the closed nodes and of the recorded leaves, is called by `verify_closed.py` and `reduce_leaves.sh` for C5 and C7. Not audited here: it is the independent program of those steps and its ranges are for its author or a third reader.
- `d6glue.cpp`, `check_d6_runs.py`, `plant6s.py`, `omega_table.py`, `filter_d5_orbits.py`: behind no claim of the list; not audited.

## 9. Three confirmations asked by the orchestrator

**9.1 Erratum 35 of `paper/source-errata.md` (README, rule G2, the root inequality): confirmed.** The program computes FloorCap = floor(2^30 f/448) (7.3: line 1078; version 7: 1028; version 5: 886; version 3: 655; the same text) and tests, at every root, `exceeds(S0, 30 * FloorCap + N4(root))` (lines 1326, 1273, 1104, 819), that is h_16 + 30 f~ <= 31 tau + Gamma OscLB(root) with f~ = 448 FloorCap/2^30 <= f. That is weaker than the printed inequality when 2^30 f/448 is not an integer: f - f~ = 1/4194304 at 4722, 5/16777216 at 4723, 1/16777216 at 4740, 1/4194304 at 4750, 0 at 4760 [X], so 30 (f - f~) < 0.000012 units.

The conclusion holds because N4 of a hyperplane is an integer, so that h_T <= f and N4(T) <= FloorCap are the same statement. This needs an argument for hyperplanes with 29 or 30 blocks, where the program's formula 15 * 2^29 + Ssum * 2^(28 - blocks) is not visibly an integer (and the program stops, line 390): every range max T - min T is even, since all T(x) have the parity of the 30 labels; that settles 29 blocks. With 30 blocks every label is alone in its block, T(x) = 2 * sum over a of s_a chi_a(x) with s_a in {0, 1, -1}, and every range is a multiple of 4. The same integrality carries every other use of FloorCap: the cap and clamp of a hyperplane that is not a list member (lines 884, 886, 973, 1003), the test of the list entries (1104) and the self-check (770).

In the runs the printed inequality itself holds at every root with room [M: from `N4=` and `rootOsc=` of every root line, by `run_list_table.py`; `rootOsc` is printed to 4 decimals, which moves the numbers by at most 0.03]: smallest value of 31 tau + Gamma OscLB(root) - h_16 - 30 f: 204.6 units in run K (root 402), 237.0 in its control job, 194.8 in run J, 200.9 in the list run of C4, 216.1 in its threshold runs, 468.0 in the runs of C2.

**9.2 The penalty heuristic is a function of the node, the number of rounds and the threshold: true**, with this reading [C: `penBound`, lines 539 to 642]. The weights depend on exactly: the stored label array of the node (62 entries: block number or free), the number of blocks, the number of rounds R, the two threshold numbers thrA and thrB, and the option `penmaxm`. thrA and thrB (lines 109 to 111) are a function of tau, Gamma and the oscillation bound (oscW, oscM) the node carries.
- "The node" is the stored array, block numbers included: ties are broken by index, so a renumbering of the blocks could give other weights. The numbering of a node is fixed by its path from the pair root, the same in every run and thread.
- The oscillation bound in the threshold is the one computed at the node or inherited from the ancestor at which the number of complete hyperplanes last changed; in direct mode it is that of the pair-root node. It belongs to the path, not to the labels alone. The threshold also decides at which round the loop stops.
- Nothing else enters: no random number, no clock, no thread number, no floating point (the doubles of the function are in the statistics branch, used by `pen2=` only); the buffers are per thread and each is zeroed or completely rewritten before it is read (line 546; the loop of lines 553 to 566 writes all 2^m patterns; the scratch arrays of lines 598, 614 and 626 to 634 likewise). So earlier nodes and the order of visits leave no trace. The same holds for the branching information returned to direct mode.
- Soundness does not need the clause: a cut that used weights is taken only after the exact re-check of (F'), of 0 <= w <= W and of the oriented sums (lines 611 to 621). The clause is what makes two copies agree count by count, which is observed in runs J and K.

**9.3 The lemma on (H6)** (a cap cannot change at a pair-root node): noted; nothing to add.

## 10. Corrections of earlier statements of mine

1. Message to the orchestrator of 22:29 UTC, item 2, last line: "the largest per-root counter in run K is 4,027,758,707 (dskipped, root 50), so 32 bits would not have been enough there". That number is the sum over the four pieces of root 50, formed by `assemble_pieces.py` in Python, and it is below 2^32. Correct: the largest counter held by one engine process is 1,867,334,146 in run K and 3,556,209,847 in run J (the sum of `dskipped` over the roots of one job); the second is above a signed 32-bit integer. The counters are 64-bit either way.
2. The same message says "27 break tests": 27 runs of the engine, one of them the reference run with `pen=32`; 9 more runs concern the orbit programs, one of them a reference run (Section 5). Since then: 18 repetitions (`bt4.out`).
3. The same message says that a list line with a short string stops with FATAL "entry canonicalisation". That was the outcome of the first run. Repeated, the same command ends with that FATAL or with a segmentation fault, and the 30-block list with "stack smashing detected" or with the FATAL (Section 2.5, S2). The conclusion is unchanged: the reader must not be given such a list, and no list of a run is of that kind (Section 4).
4. Version 1 of this document, Section 7: "For C1 the same runs", namely the list builds at the floors 4720 and 4740. Wrong: those builds treat pair-free partitions with every reduction and belong to C3. The runs the paper cites for C1 are those of 11 November "with and without" the rules R1, R4, R2'; they have no stored log. What exists of them, and their repetition, is Section 7.1. Found when I compared this document with version 2 of the outline; told to the orchestrator on 18 November, 23:28 UTC.
5. Version 1, Sections 0 and 1: "C6 and C8 to C13 use no program of mine". Wrong for C9: the paper's table of Computations assigns the table phi of the search (`comp:C:phi`) to C9, and its producer is my `osctab.cpp`. Version 1 audited that program, under the level-4 programs, and gave it to the wrong claims. Corrected in Sections 0, 1, 7, 7.1 and 13.
6. `solvers/README.md`, Section 3, "Checks done" (a frozen source; for the errata list). (a) "832 optimal leaves without reductions" means: without the rules R1, R4 and R2'; the rule R2 and the bounds are on. (b) "(iii) leaf counts at three floors equal to the literature agent's independent enumerator" names neither the floors nor the counts nor the configuration. By the repetition they are: floors 4820, 4804, 4788 (the thresholds L = 40, 56, 72 of `d4bb`), frame bound only, the three rules off, complete partitions reached 6,728, 530,680 and 16,671,664 (Section 7.1). (c) The checks (i) and (iii) of that list had no log; they have one now.

## 11. Files

`solvers/integer-ranges-files.zip`:

| file | what |
|---|---|
| `run_list_table.py`, `run_list_table.out` | Section 4 and the numbers of 9.1 |
| `run_maxima.py`, `run_maxima.out` | maxima of every log of every run (Sections 2.4, 3) |
| `orbit_maxima.py`, `orbit_maxima.out` | maxima of the orbit files of the records of runs K and J (Section 5) |
| `d4_maxima.py`, `d4_maxima.out` | the two level-4 builds (Section 7) |
| `program_table.py`, `program_table.out`, `py_float_scan.py` | versions and sha256 of every audited file; float scan of the Python files (Section 6) |
| `bits_runs.py`, `bits_runs.out`, `bits_v73.py` | worst-case sizes of the 128-bit expressions (Sections 2.4, 3) |
| `erratum35.py`, `erratum35.out` | the differences f - f~ (Section 9.1) |
| `cpp_float_lines.py`, `cpp_float_lines.out`, `chk_lines.py`, `chk_lines.out` | the search for floating-point lines in the C++ sources (Sections 2.5, 5, 7); the check of the line numbers quoted here and of the functions that are the same in versions 7, 5, 3 (Section 3) |
| `instr/mkinstr.py`, `instr/run_instr.sh`, `instr/cmp.py`, `instr/instr_compare.txt`, `instr/r*.maxima`, `instr/r*.log`, `instr/r*.out` | the instrumented copy (Section 2.7). The lines of root 0 in `instr_compare.txt` are the output of `cmp.py` of 22:44 UTC, taken before the 794 MB leaf file of that root was deleted |
| `bt/mk.py`, `bt/run_bt.sh`, `bt/run_bt2.sh`, `bt/run_bt3.sh`, `bt/run_bt4.sh`, `bt/bt1.out`, `bt/bt2.out`, `bt/bt3.out`, `bt/bt4.out` | the break tests (Sections 2.6, 5) |
| `README.txt` | how to run each of them |

The four programs of the first four rows and `program_table.py` need only the shared folder: `python3 <program> <root of the shared folder>`.

`solvers/integer-ranges-files-2.zip` (version 2; the first zip is unchanged):

| file | what |
|---|---|
| `run_list_table2.py`, `run_list_table2.out` | Section 4: six lists, sixteen runs, the relations between the lists |
| `work_fields.py`, `work_fields.out` | Section 12.3: every field of every log of the engine runs, against the lists |
| `d4_work_fields.py`, `d4_work_fields.out` | Section 12.3: the four level-4 list builds |
| `run_deg1.sh`, `deg1.out` | Section 12.2: `d5glue` 7.3 |
| `run_deg2.sh`, `deg2.out` | Section 12.2: the run scripts and the acceptance chain |
| `run_deg3.sh`, `deg3.out`, `deg3_first_execution_cutstring.txt` | Section 12.2: the orbit programs, `d4search`, `d4canon`, `d4orbits`, the Python scripts, the foreign program |
| `run_deg4.sh`, `deg4.out` | Section 12.2: `d5glue` 7, 5 and 3 |
| `run_deg5.sh`, `deg5.out` | Section 12.2: `d4canon` and `d4orbits` on the cut string, ten runs each; `d4search` with damaged tables |
| `run_deg6.sh`, `deg6.out` | Section 12.3: tasks and roots of the four builds, recomputed |
| `run_osctab.sh`, `osctab.out` | Section 7.1: the table phi |
| `README.txt` | how to run each of them |

The first three programs need only the shared folder. The test scripts need the tree of run K and the level-3 tables; the paths of my machine are at the head of each.

`solvers/c1-d4search-rerun.zip` (version 2):

| file | what |
|---|---|
| `run_c1.sh`, `c1.out` | Section 7.1: floor 4787 in four configurations (A to D), floor 4788 in two (E, F); comparison with the files of 11 November |
| `run_c1b.sh`, `c1b.out` | the floors 4780, 4770, 4760 (G to M) |
| `run_c1c.sh`, `c1c.out` | the configuration without R2' (N, O, P); the frame bound alone at 4820, 4819, 4804, 4803, 4788 (Q to U); the orbits of all 24 leaf files against the published list |
| `new/` | the log, the leaf file and (floor 4787) the orbit file of each run A to U; the orbit files of part 3 of `run_c1c.sh` |
| `old/` | the 19 files of 11 November with their modification times; `old/MTIMES.txt` lists time, bytes, lines and sha256 |
| `tables/` | `run_tables.sh`, `tables.out`, `run_tables2.sh`, `tables2.out`, `d3table.log`, `d3orbits.log`: the level-3 tables rebuilt and compared |
| `README.txt` | what is what |

## 12. Degenerate options and inputs

Ordered by the orchestrator on 18 November, 23:00 UTC, for every program behind a claim: (a) what the program does with a thread count of 0, a negative one, or one larger than the number of tasks; with no input file, an unreadable one, an empty one, an empty list, a list or stream cut off inside a line; with a shard or piece index out of range; with a range that selects nothing. Does it refuse, or does it print a line of success and end with exit code 0? (b) For every run behind a claim: which stored field shows that the work was done, with the value that is expected. (c) Which acceptance script reads that field, and which does not.

All tests ran on my machine with the released binaries; the sha256 of each binary is at the head of each output. Scripts and outputs: `solvers/integer-ranges-files-2.zip` (Section 11). "**Silent**" = exit code 0 and a last line that reads as success, although the input was not the intended one.

### 12.1 Result

No run behind a claim is affected: for every run the stored fields have their expected values (12.3), and for every run this was checked here against the list itself, which the acceptance scripts do not do.

What the tests found, in the order of weight:

1. **A list that is empty or cut at a line boundary gives a clean log, and the acceptance chain accepts it if the meta file carries the hash of the right list** (S7). The engine prints the number of members it read (`orbits=`) and nothing compares that number with the list. Tested through the real scripts: "CLOSURE ACCEPTED" on logs with `orbits=0 roots=0`. The hash in the meta file is computed by `run_d5.sh` in a separate reading of the file, so the two readings agree unless the file changes or is read wrongly between them; I know of no way this happened, and Section 4 shows for every run that it did not.
2. **Selections that select nothing end with success** (S8): shard index out of range, an empty root range, a piece beyond the tasks; and an option that is not known is ignored. All of these are caught by the checkers through the coverage of the root indices, except that the option `roots=` is not printed in the header.
3. **The orbit programs and several scripts print their line of success on no input** (S9). Their callers compare the number of leaves read with the logs; one caller's check was missing for the level-4 orbit program and is supplied here (12.3).
4. **`d4canon` on a leaf line with a short string writes a wrong orbit and says "consistency ok"** (S10); `d4search` reads a table file that is cut by less than a memory page as if it ended in zeros (S11). Neither occurred: the leaf files of the builds are well formed line by line, and the table files of my machine are byte-identical to a rebuild of today and have their expected sizes. The shard logs of the list builds record no hash of the tables.
5. Thread counts are harmless everywhere: 0, negative and non-numeric values are rejected by the OpenMP runtime with a warning and the default is used; 1, 300, 2,000, 3,000 threads give the same result, field by field.
6. A missing output directory ends `d5glue` (all versions), `d4search`, `d4canon` and `d4orbits` with a segmentation fault (exit 139): the output file pointer is not checked. No result is written.

### 12.2 (a) The tests

**`d5glue` 7.3** [T: `run_deg1.sh`, `deg1.out`]. Binary 140f17f5..., list `data/d4_f4760_orbits.txt` (291 lines), tau 4770, floor 4760, options of run K. Reference: 131 roots, 18,046 first-level tasks, 89,293 nodes, no leaf. The engine has no thread option; the number of threads comes from the environment variable `OMP_NUM_THREADS`.

| case | input | outcome |
|---|---|---|
| threads | 0, -2, `abc` | warning "libgomp: Invalid value for environment variable OMP_NUM_THREADS"; complete run; all 131 root lines equal to the reference in every deterministic field |
| threads | 1, 300, 2000 | the same 131 root lines |
| list | does not exist; not readable | FATAL "cannot open list", exit 99, no log |
| list | empty file; a directory; `/dev/null` | **silent**: exit 0; complete log with `orbits=0 roots=0`, SUMMARY `rootsTotal=0 rootsDone=0`, last line "CLOSELIST: 0 leaves ..." |
| list | cut inside the first number of the last line | **silent**: exit 0, `orbits=290` (S1) |
| list | cut after the third field of line 200 | **silent**: `orbits=199` |
| list | cut after line 200 | **silent**: `orbits=200`; here the 131 roots are still all read, and all 131 root lines differ from the reference (fewer candidates) |
| list | cut inside the string of a line | FATAL "entry canonicalisation" in 3 runs of 3; undefined behaviour, not a guarantee (S2) |
| list | no newline at the end; an empty line in the middle | complete run, equal to the reference |
| shard | `shard=2/2`, `-1/2`, `5/2`; `shard=1` (read as 1/1) | **silent**: exit 0; header, no root line, SUMMARY `rootsTotal=131 rootsDone=0`, last line "CLOSELIST: 0 leaves ..." |
| shard | `shard=0/0` | arithmetic exception (exit 136); the log has the header only |
| shard | `shard=x` | the option is ignored: full run as 0/1 |
| shard | `shard=0/-2` | exit 0, one root line (the header shows `shard=0/-2`) |
| roots | `roots=5-4`; `roots=1000-2000` | **silent**: exit 0, no root line, `rootsDone=0`. The header does not show the option |
| roots | `roots=x`; `roots=3` | ignored, full run; the roots from number 3 on (128 root lines) |
| piece | `piece=2/2`, `-1/2`, `0/1`, `0/70000`, `1/2x`; `piece=` without `listmode` | FATAL |
| piece | `piece=999/1000` (more pieces than any root has tasks) | exit 0; 131 root lines, each with `tasksdone=0`; line `PIECE ... tasks=18046 tasksdone=0`. Correct: the piece is empty and the log says so |
| output | prefix in a directory that does not exist | segmentation fault (exit 139) after the list was read; no log |
| option | `listmod` for `listmode` | **silent**: ignored; header `listmode=0`; a threshold run, last line "RESULT: no complete partition ..." |
| option | `topclos` for `topclose` | FATAL "closednodes needs a pattern rule in list mode" |
| arguments | fewer than six | usage text, exit 1 |

Version 7.3 stops with FATAL "first-level task bookkeeping" if the number of tasks searched differs from the number of tasks counted (line 1363) [C]; the older versions have no such line and need none (one loop over all tasks).

**`d5glue` 7, 5, 3** [T: `run_deg4.sh`, `deg4.out`]. Version 7: the binary of the control job (cadf846e...); versions 5 and 3: built for this test from the published sources, with the hashes of the binaries named in the meta files of the runs (b471e029..., 90d1a277...). Same list, tau and floor; options of the runs of each version (version 5 in list mode and in threshold mode; version 3: reference 244,694 tasks, 1,342,556 nodes). Every outcome is that of 7.3: threads 0, 1, 300: root lines equal to the reference; list missing: FATAL; **empty list: silent**, exit 0, `orbits=0 roots=0` and, in threshold mode, the last line "RESULT: no complete partition ..."; **cut list: silent**, `orbits=199`; **`shard=2/2` and `roots=5-4`: silent**, no root line; `shard=0/0`: exit 136; unknown option: ignored; missing output directory: exit 139.

**The run scripts and the acceptance chain** [T: `run_deg2.sh`, `deg2.out`]. The published scripts of run K (`run_d5.sh`, `run_piece.sh`, `reduce_leaves.sh`, `assemble_pieces.py`, `close_accept_parts.py`, `check_d5_runs_lowmem.py`, `compare_copies.py`) in a scratch copy of the tree; a run of 2 shards with the list and thresholds above.

| case | what was done | outcome |
|---|---|---|
| H0 | reference, 2 shards | run "done"; "REDUCTION OK"; "CLOSURE ACCEPTED" |
| H1 | a second copy with the thread argument 0 | meta file `threads=0`; runtime warning; accepted; "COPIES EQUAL BY JOB" against H0 |
| H2 | shards 2 and 3 of 2 | `run_d5.sh` "done", `reduce_leaves.sh` "REDUCTION OK" (**silent** at these two steps); "CLOSURE ACCEPTANCE FAILED: coverage"; also refused when such a log is put in the place of shard 1 |
| H3 | `roots=5-4`; `roots=3` | `run_d5.sh` "done"; `reduce_leaves.sh` "REDUCTION FAILED: step 1"; acceptance fails |
| H4 | an empty file under the name of the list | run "done", "REDUCTION OK"; acceptance fails, by the list hash in the meta file only. **With the hash of the real list in the meta files: "CLOSURE ACCEPTED ... nothing recorded"**, on logs with `orbits=0 roots=0`; `check_floor.py` re-hashes the real file and agrees (S7) |
| H5 | the list cut after 200 of 291 lines | the same: refused by the hash only; **with the real hash: "CLOSURE ACCEPTED"** on logs with `orbits=200`. A comparison of this copy with a good copy fails ("the two runs have different options": the headers differ) |
| H6 | a log cut after 20 lines, cut after 5,000 bytes, without its last line, empty, missing, unreadable; meta files missing; one shard twice; manifest, foreign verdict or leaf digest missing | refused, each of the eleven (the unreadable log by a Python exception, exit 1) |
| H7 | `listmod` for `listmode` | `run_d5.sh` "done"; `check_d5_runs_lowmem.py` prints "D5 COVERAGE OK" (a correct statement about a threshold run); `close_accept_parts.py` refuses |
| H8 | pieces: shard 1 in 2 pieces | piece numbers 2/2, 0/1, -1/2 refused by `run_piece.sh`; a piece log given to the checker: refused; one piece alone, or one piece twice: "PIECES NOT ASSEMBLED"; both: assembled, "PIECES EQUAL TO PLAIN", accepted |

**`d5orbits_stream` (runs K, J) and `d5orbits` (C4)** [T: `run_deg3.sh`, `deg3.out`; 4 leaf lines of run K as input].

| input | outcome (both programs unless said) |
|---|---|
| no file argument | usage, exit 1 |
| an option but no file; an empty file; a directory (stream version) | **silent**: "D5ORBITS OK", "input: 0 leaves", orbit file with its two header lines, exit 0 |
| file missing or unreadable | FATAL "cannot open input" |
| cut inside the partition, or after the field m | FATAL "bad A line" |
| cut inside the last number of the last line (of its two digits one is left) | FATAL "omega_5 given for a leaf differs from the recomputed value" |
| cut at a line boundary | **silent**: accepted with one leaf fewer; the report says "input: 3 leaves" |
| last line without newline | all 4 leaves, orbit file identical |
| lines without the engine's values | accepted; the report says "0 with values from the engine" |
| `threads=0`, `threads=-3`, `threads=500`, `OMP_NUM_THREADS=0` | orbit file identical to the reference |
| `f_den` 0; `chunk=0`; output in a missing directory | FATAL each |
| `f_num` = `abc` | accepted as f = 0/3968 (S6); the header of the orbit file shows it |

**`d4search`** [T: `run_deg3.sh`, `deg3.out`; `run_deg5.sh`, `deg5.out`]. Floor 4786, options of the builds; reference 539 roots, 23,760 tasks, 19,919,113 nodes, 388 leaves.

| case | input | outcome |
|---|---|---|
| threads | 0, 1, 3000 | the reference, same leaf file |
| shard | 0/2 and 1/2 | 224 + 164 leaves; together the leaf set of the reference |
| shard | `shard=2/2`, `-1/2` | **silent**: exit 0, summary line with nodes 0, empty leaf file |
| shard | `shard=0/0`; `shard=x` | exit 136; ignored (full run) |
| data | directory missing | error message, exit 1 |
| data | `d3_orbits.txt` cut off | guarded: the same result when the roots that are needed were read; otherwise exit 3 "root list does not reach low enough"; empty file: exit 3 |
| data | a table file empty | "mmap: Invalid argument", exit 1 |
| data | a table file cut to half its size (`d3_pmax_13.u16`, `d3_leaf.u16`, `d3_fc_13.u32`) | segmentation fault (exit 139) |
| data | `d3_leaf.u16` shorter by its last 2 bytes | **silent**: exit 0, here the same 388 leaves; the missing entry is read as 0 (S11) |
| data | `d3_top.bin` cut to half its size | no effect: `d4search` does not open this file (only `d3orbits` does) |
| floor | denominator 0 | **silent**: exit 0, "0 tasks", "roots 0" |
| output | missing directory | segmentation fault after the search header |

**`d4canon`, `d4orbits`** [T: `run_deg3.sh`, `run_deg5.sh`]. Reference: 388 leaves, 11 orbits, 250,880 partitions.

| input | outcome |
|---|---|
| file missing; file empty | **silent**, both programs: "total: 0 orbits, 0 labelled partitions (from 0 input leaves)", `d4canon` adds "consistency ok"; exit 0; empty orbit file |
| cut inside a number, or at a line boundary | **silent**: one leaf fewer ("from 387 input leaves"); the 11 orbits are still found here |
| cut inside the string of the last line | undefined behaviour. `d4canon`: "total: 12 orbits, 412160 labelled partitions (from 388 input leaves); consistency ok", exit 0, in 14 runs of 16 (**silent**, with a wrong orbit in the file); "11 orbits ...; consistency FAILED", exit 2, in the other 2. `d4orbits`: arithmetic exception (exit 136) in 16 runs of 16 (S10) |
| threads 0 | orbit file identical |
| output in a missing directory | segmentation fault |

The 16 runs: 3 in `deg3.out`, 10 in `deg5.out`, and 3 of a first execution of `run_deg3.sh`, of which the lines are kept in `deg3_first_execution_cutstring.txt`. The two "FAILED" outcomes are both of that first execution; the outcome depends on the state of the process, as undefined behaviour does.

**Python scripts** [T: `run_deg3.sh`]. On an empty directory, a missing directory or a missing file every script refuses (`check_d5_runs_lowmem.py`, also with `--digest`; `check_d5_runs.py`; `check_floor.py`; `verify_closed.py`; `close_accept_parts.py`, also with `--partial`; `close_accept.py`; `compare_copies.py`; `assemble_pieces.py`; `check_d4_shards.py`, also with N = 0), with these exceptions, all **silent**:

| script | input | outcome |
|---|---|---|
| `merge_d5_orbits.py` | one orbit file that has its header only | "D5 ORBITS MERGED: 1 files, 0 input lines, 0 orbits", exit 0 |
| `exceptions_exact.py` | empty file; header only | "0 orbits", exit 0 |
| `check_top_nodes.py` | empty file | "TOP NODES OK" |
| `compare_d5_orbits.py` | two empty files | "D5 ORBIT LISTS EQUAL: 0 orbits" |
| `derive_lit_list.py` | empty file; file cut at a line boundary | "read 0 orbits, kept 0"; "read 50 orbits, kept 50", exit 0. Cut inside a line: refused ("malformed line") |

The foreign program `tb_node_check` (not audited here, Section 8), for the record: on no input "nodes 0, top-complete 0", exit 0; on 3 good strings and one of 40 characters "nodes 3, top-complete 0": the malformed line is neither counted nor refused. My scripts compare its count with the number of lines given to it (`close_accept_parts.py`: "the foreign verdict on its n leaves"; `reduce_leaves.sh`).

### 12.3 (b), (c) The fields that show the work, their expected values, and who reads them

**The engine runs** [M: `work_fields.py SHARED_ROOT`, output `work_fields.out`, last line "ALL RUNS: every field has its expected value"; lists and headers: `run_list_table2.py`, Section 4].

| field of the stored record | expected value | read by an acceptance script? |
|---|---|---|
| header `orbits=` | number of lines of the list | **no**. Checked here (Section 4) |
| header `roots=` | number of list lines above tau, counted with integers from the list | the checkers take it as the number of roots; **none compares it with the list**. Checked here |
| header `shard=i/n`, options | i = number of the log; n and the options equal in all logs | yes: `check_d5_runs_lowmem.py` (and `check_d5_runs.py` for C2, C4) |
| one root line per root | root numbers 0 to `roots` - 1, each exactly once over the shards (with pieces: once in each piece of its shard) | yes: the same checkers ("all N roots covered") |
| `N4=` and `m=` of the root line of root r | value and block count of the r-th list member above tau, in the order of the list | **no**. Checked here for every root line of every run |
| per root: tasks counted (`pairRootCands=`) and tasks searched (`pairRoots=`) | equal; with pieces: `tasksdone=` of the pieces of a root add up to `tasks=`, with one task digest | pieces: yes, `assemble_pieces.py` ("each in exactly one piece"). Plain shards: the checker reads `pairRoots` for the sums only; the equality is checked here (and enforced inside engine 7.3) |
| SUMMARY `rootsDone=`, sums of nodes, tasks, leaves | number of root lines of the shard; sums of the root lines | yes: the checkers. `rootsTotal=` is not read by them; checked here (= `roots`) |
| last line (CLOSELIST / LIST / RESULT) | present, with the number of leaves of the SUMMARY | yes: the checkers (a log without it is "not finished") |
| leaves: lines of the leaf files or of their digests | = `above=` of the root lines | yes: the checkers (leaf files line by line, or `.leafdig` in the low-memory checker) |
| leaves read by the orbit program ("input: n leaves (n with values ...") | = leaves of the logs of the same shards | yes: `reduce_leaves.sh` (`grep "^input: $L leaves"`), `close_accept_parts.py`, `compare_copies.py`; for C4: by hand in the record, checked here |
| leaves behind the merged orbit file | = total of the manifests = leaves of all logs | yes: `close_accept_parts.py` |
| foreign verdict on the leaves and on the closed nodes | "nodes n" with n = the number given | yes: `close_accept_parts.py`, `verify_closed.py` |
| meta file: sha256 of list, source, binary; exit code; threads | list and source as in `HASHES*.txt` | yes for list and source (`check_d5_runs_lowmem.py`, `check_floor.py`); exit code and thread count are recorded, not judged |

The number of tasks of a root has no source outside the engine: "expected" means the number the engine counted before it searched, and the agreement of independent executions (two copies; for one shard of run K the older engine version).

The values, run by run [M]. "Roots without task": roots whose candidate tables leave no first-level task; they have a root line with 0 tasks and 0 nodes. "Differ": in one of the fields N4, m, tasks counted, tasks searched, nodes, complete partitions scored, leaves.

| run | logs | roots: expected = root lines found | first-level tasks: counted = searched | nodes | leaves: logs = leaf files or manifests = orbit program | orbits recorded | roots without task | second execution |
|---|---|---|---|---|---|---|---|---|
| K, copy 1 and copy 2 (C5) | 76 each (22 of pieces) | 30,090 (35,730 root lines with the pieces) | 168,538,996 | 1,111,541,946 | 352,761,625 | 1,107,063 | 24,055 | 0 of 30,090 roots differ between the copies |
| K, control job, engine 7 | 1 (shard 55 of 64) | 470 | 2,467,181 | 16,411,161 | 3,688,541 | | 376 | against copy 1: 0 of the 470 root lines differ |
| J, copy 1 and copy 2 (C7) | 64 each | 29,752 | 152,096,516 | 953,074,838 | 50,951,542 | 165,811 | 23,963 | 0 of 29,752 roots differ between the copies |
| C4, list run 1 and list run 2 (orchestrator's machine) | 16 each | 4,185 | 25,080,742 | 198,270,377 | 119,610 (16 leaf files each) | 962 (run 1) | 2,213 | 0 of 4,185 root lines differ in a deterministic field; the leaf files are the same set of lines (sha256 of the sorted lines 37472a74...f41664) |
| C4, threshold runs, first and second | 16 each | 4,185 | 25,070,222 | 198,173,366 | 0 | | 2,213 | 0 of 4,185 roots differ |
| C2, both runs | 1 each | 291 | 952,151 | 5,807,364 | 0 | | 147 | 0 of 291 roots differ |
| C4 evidence, tau 18803685/3968 | 16 | 5,362 | 25,479,030 | 200,186,923 | 142,054 | 1,161 | 3,386 | |
| C4 evidence, tau 4738 | 16 | 5,366 | 26,657,147 | 208,033,831 | 619,034 | 4,605 | 3,360 | |
| C4 evidence, tau 47397/10 | 16 | 4,187 | 25,090,608 | 198,325,931 | 141,914 | 1,161 | 2,215 | |
| C4 evidence, tau 9399775/1984, first and second | 16 each | 5,366 | 26,724,497 | 208,223,565 | 619,034 | 4,605 | 3,356 | 0 of 5,366 root lines differ; leaf files the same set of lines |

The 119,610 leaf lines of the list run of C4 contain 97,244 different strings; these are 95,541 different partitions once the blocks are renumbered in order of first appearance, the number in the report of the orbit program ("95541 distinct block strings") and in the paper [M: `work_fields.out`].

**The level-4 list builds (C3)** [M: `d4_work_fields.py SHARED_ROOT`, output `d4_work_fields.out`; T: `run_deg6.sh`, `deg6.out`].

| field | expected value | read by |
|---|---|---|
| shard log, summary line: `shard i/n` | every i from 0 to n - 1 exactly once | `check_d4_shards.py` |
| the same line: floor, number of tasks, number of roots; header: options | equal in all shards; **and equal to what the program computes on my machine**: a run with a shard index outside the range sets up the task list and searches nothing [T: `deg6.out`] | equality between shards: `check_d4_shards.py`. The recomputation: here |
| leaves above the floor (log) | = lines of the leaf file of the shard | `check_d4_shards.py` |
| leaf lines well formed (3 fields, a 30-character string of block numbers) | every line | **no script**; checked here: 0 malformed lines in all leaf files |
| `d4canon`: "from n input leaves" | = sum of the leaves of the logs | **no script** (`merge_d4.sh` prints the line and does not compare it). Checked here |
| `d4canon`: "consistency ok"; number of orbits | = lines of the orbit file | printed by `merge_d4.sh`; the count checked here |
| the list against the other builder's | byte-identical | `merge_d4.sh` ("D4 LISTS EQUAL"), stored log for the build at 4720; Section 4 for the others |

| build | shard logs | tasks, roots: logs = recomputed here | smallest number of nodes of a shard | leaves: logs = leaf files = read by `d4canon` | orbits = lines of the list |
|---|---|---|---|---|---|
| floor 4720 | 512 | 1,549,892; 23,394 | 3,392,250,792 | 1,097,725 (512 leaf files in 128 archives of `solvers/shards/`) | 34,810 |
| floor 4740 | 64 | 284,114; 4,604 | 757,336,195 | 177,938 | 4,185 |
| floor 4750 | 16 | 221,426; 3,806 | 696,060,586 | 93,656 | 1,972 |
| floor 4736 | 64 | 593,762; 10,365 | 1,485,821,989 | 226,196 | 5,460 |

So no shard of a build is an empty selection (every shard has billions or hundreds of millions of nodes), the leaf files are complete and well formed (which excludes S10), and the orbit program read all of them (which excludes the empty or cut input of S9). What the logs do not record: a hash of the binary and of the table files. For the tables see S11 and Section 7; the equality with the list of a separately written program (Claim C3) is the check that does not depend on them.

**Claim C1.** The runs of 11 November have no stored log, so there is no field to read (told to the orchestrator on 18 November, 23:28 UTC). The repetition has a log for each run with the options, the numbers of roots, tasks, nodes and complete partitions, the leaves above the floor and the largest value scored; the leaf file of each run has the number of lines of its log, and the orbit program read that number (Section 7.1).

### 12.4 What I propose for corrected programs

For the errata list, to be decided by the orchestrator; no published program was changed.

1. The checker compares `orbits=` with the number of lines of the list and `roots=` with the number of lines above tau (it is given the list by name in the header and by hash in `HASHES*.txt`). This closes S1 and S7 together.
2. The engine refuses a list with no member, a shard index outside 0 to n - 1, n < 1, an empty root range, and an option it does not know; it prints `roots=` in the header.
3. The orbit programs, `d4canon`, `d4orbits` and the scripts of the table above refuse an input without a line; `d4canon` and `d4orbits` check the length of the string.
4. `d4search` checks the size of each table file against the Bell number and prints the sha256 of the tables and of itself in the log; `merge_d4.sh` compares the number of leaves `d4canon` read with the logs.
5. Every program checks that its output file was opened.

## 13. Coverage against `paper/outline.md` version 2

Compared with Section 4 of `paper/outline.md` version 2 (sha256 7f3a3cac658c3191762d7b029bcc41b49c60f83f6f308ca9bb3eb7939b572df3) and, where the two differ, with the paper: `s7-claims.tex` (the claims and the table of Computations, label `tab:comp`) and Appendices B, C and J in `paper/paper-src.zip` (1,098,459 bytes, sha256 4e91917b6d8fe489b200e4ee1300e377d25d4c94f05add88200b1b01bfc50def).

| claim | my programs and runs behind it, by the outline and the paper | where in this document | in version 1? |
|---|---|---|---|
| C1 | `d4search.cpp` as the second program of Computation `comp:H4` ("with and without" its rules R1, R4, R2'; 832 optimal leaves; 11 orbits with 250,880 partitions), with `d4canon.cpp`; `d3table.cpp` and `d3orbits.cpp` as a separately written program of the level-3 table (Computation `comp:B:d3`) | ranges: Section 7; the runs: 7.1; degenerate inputs: 12.2 | the programs yes; **the runs no**: version 1 named the list builds in their place (correction 4). Added: the runs repeated with their logs, the leaf files of 11 November, the rebuild of the tables |
| C2 | engine version 3, two runs at 4760 with the list of the floor 4750 | Sections 3, 4, 12 | yes. Added: degenerate inputs of version 3, the work fields |
| C3 | `d4search`, `d4canon`, `merge_d4.sh`, `check_d4_shards.py`, `derive_lit_list.py`; the five lists of the floors 4722, 4723, 4740, 4750, 4760; my builds at 4720 (512 shards), 4740 (64) and 4750 (16) | Sections 4, 7, 12.3 | four lists, two builds. **Added: the list of the floor 4760** (291 lines; no run reads it as its list, so the table of runs of version 1 did not reach it), the relations between the five lists, the build at 4750, the build at 4736 (the list of the supporting runs of C4), the work fields of the four builds, the leaf files line by line |
| C4 | engine version 5: the list run at 4740 and its second run, the two threshold runs at M; `d5orbits`; my list at 18803685/3968, which the paper compares with the second engine's | Sections 3, 4, 5, 12 | the first list run and the threshold runs. **Added: the second list run** (its logs were published on 18 November) **and the five supporting list runs** |
| C5 | engine 7.3, `d5orbits_stream`, the run and acceptance scripts; two copies of 76 jobs; the control job with engine 7 | Sections 2, 4, 5, 6, 12 | yes. Added: degenerate inputs through the real scripts, the work fields |
| C7 | engine 7 and the same programs; two copies of 64 shards | Sections 3 to 6, 12 | yes. Added: as for C5 |
| C9 | one of its Computations has a program of mine as producer: `comp:C:phi`, the table phi of the search, `osctab.cpp` | Section 7 | the program yes, among the level-4 programs; **the claim no**: version 1 said that C9 uses no program of mine (correction 5). Added: the program run again, its table against the paper, against the constant in the four engine versions and against the logs of the two other programs |
| C6, C8, C10 to C13 | none | | |

On C6: its record programs are other agents'; the 1,107,063 lines they read were written by my programs of C5, which Sections 5 and 12 cover.

Three places where the paper says that something of mine is not on record, and what is on record now:

1. Appendix J on C1: "The command lines, the logs, the machine and the time of that run are not stated". True of the runs of 11 November. The repetition has all four (Section 7.1).
2. Appendix J on the table of level 3: for my `d3table.cpp` and `d3orbits.cpp` "the documents name no log". The logs of a rebuild of 18 November are in the third zip; the tables are byte-identical to those of 11 November (Section 7.1).
3. Appendix J on C4: the logs of the second list run "are not in `solvers/runs/`". They are now.

These are for the errata of the sources; I have changed no document of the proof chain.

## 14. Answer to the second reading of the level-4 part (literature agent)

Read: `literature/solvers-integer-ranges-level4-reading.md`, sha256 780a0f41c4ed77ff43452cde9fb07e048add4586d980b4e8749e6cd45ab29216 (9,521 bytes), of 19 November. The reader agrees with the verdict of Section 7 and states four things that version 2 does not say. All four are right. The orchestrator asked for each: right or not, and what excludes it for the builds of record; and for the first, where the build at the floor 4750 comes from. Files of this section: `solvers/integer-ranges-files-3.zip`, directory `level4/` (Section 14.7). Marks as in Section 1; [R] = taken from the reader's document, not repeated by me.

### 14.1 Result

1. **The build at the floor 4750 was made by a binary of an earlier state of `d4search.cpp`.** Right. That state is held. It differs from the published source in one line, the `fprintf` of the first line of the log; no line of the search differs. Its binary is reproduced byte for byte.
2. **The build was repeated with the published program** on my machine: in all 16 shards the leaf file is byte-identical and the log is equal but for the field `coupled=` of the first line and the times; the merged leaf file, the list and the output of `d4canon` are byte-identical to the published members (Section 14.2 (d)).
3. **New for all builds:** the leaf files of the six builds of `d4search` in `solvers/lists/` agree with each other: for every pair of floors f < f', the leaves above f' of the build at f are exactly the leaves of the build at f' (15 pairs, 0 differences). The value and the block count of every line of the lists and of the leaf files were recomputed by a program written for this section: 0 differences in 3,165,782 lines (Section 14.3).
4. **S11 is wider than I stated.** Right; my sentence "a table cut by a page or more ends in a crash" is wrong (correction 8). **`d3orbits` reads a file.** Right; "no input data" is wrong for it (correction 9). **`d4canon` copies value and block count; `jlo=` has no range check.** Right. What excludes each for the builds: Sections 14.4 to 14.6.

### 14.2 The build at the floor 4750

**(a) Which state of the source** [M, T: `build_states.sh`, `build_states.out`; `transcript_4750.py`, `transcript_4750.out`].

| | sha256 | bytes, lines | where |
|---|---|---|---|
| state that made the build | 19ccd8e43c1875571e58456e6445c9a534899727655d2b8cd25123013bf19df7 | 23,448; 306 | on my machine, `/tmp/pkgtest/solvers-code/src/d4search.cpp`, dated 11 November 23:39:40 UTC; in no published archive until now; in the zip of this section as `d4search_state_of_the_4750_build.cpp` |
| published source | 6337561d31f63dd1937b857fbdd8d892a13623b814c8e9694417ef67d5f9656f | 23,603; 306 | all nine packages; my working copy is dated 23:41:06 |
| binary of the earlier state | 1898e0cedd2f13e113bd7d025bd0b014172784f5710e9cc95e68a9d6c321dcad | 150,832 | `work/solvers/bin/d4search` (dated 23:31:22) and `/tmp/pkgtest/solvers-code/bin/d4search` (23:39:51) |
| binary of the published source | 1a219477b838098d5cb59f71fcced22c250f3b1712d73d1429fcba5351a21d57 | 151,128 | `work/solvers/bin/d4search_new` (23:41:13); the binary of Section 7.1 |

The difference is one line, 276 (file `d4search_line276.diff`):

```
<     fprintf(stderr, "floor %lld/%lld, %zu roots, pairfree=%d kernel=%d rank2=%d direct>=%d lpb=%d..%d jlo=%d\n", p, q, roots.size(), (int)PAIRFREE, (int)KERNEL, (int)RANK2, DIRECT_FROM, LPB_FROM, LPB_TO, JLO);
---
>     fprintf(stderr, "floor %lld/%lld, %zu roots, pairfree=%d kernel=%d rank2=%d coupled=%s direct>=%d lpb=%d..%d jlo=%d\n", p, q, roots.size(), (int)PAIRFREE, (int)KERNEL, (int)RANK2, [](){ static string c; for (int t = 16; t < 30; t++) if (COUPLED[t]) c += to_string(t) + ","; if (c.empty()) c = "none"; return c.c_str(); }(), DIRECT_FROM, LPB_FROM, LPB_TO, JLO);
```

The published line prints which labels carry the coupled bound; the earlier line does not. The option `coupled=` itself, its parsing (line 220) and the bound (line 188) are the same text in both states. Compiled today with the line of the package's Makefile (`g++ -O3 -march=native -fopenmp -std=c++17`, g++ 13.3.0) the earlier state gives the binary 1898e0ce... and the published source gives 1a219477..., both byte for byte.

That this binary ran the build, from the files [M]:
- My session transcript has the content of every file I wrote. The record of 23:31:15 UTC on 11 November writes `src/d4search.cpp` with 23,448 bytes and sha256 19ccd8e4... (this change added the option `shard=i/n`), writes the driver `run_d4.sh` and compiles `bin/d4search`. The record of 23:41:06 writes the file again with 23,603 bytes and sha256 6337561d... (the field `coupled=` added to line 276) and compiles it to `bin/d4search_new`; the first package was published at 23:41:23 with that source.
- The driver (574 bytes, sha256 77851872...b24d, unchanged since 23:31:15) calls `./bin/d4search data $F 1 $OUT/leaves_$i.txt coupled=22,26,28 shard=$i/$N`, one shard after the other. The file `bin/d4search` was not written after 23:31:22.
- The build of record was started at 23:38:31 with `./run_d4.sh 4750 16 3`; its logs are dated 23:44:28 to 01:09:55. (A first start at 23:31:37 was given up: at 23:36:36 the level-3 tables were rebuilt with the cut 23040, `./bin/d3table data 23040` and `./bin/d3orbits data`, and the directory of the first start was removed.)
- The 19 members of `solvers/lists/d4_list_f4750.zip` are byte-identical to the files of that run directory, which still exists and also holds the 16 separate leaf files.

**(b) Machines and binary.** One machine: mine (4 cores, 8 GB, the machine of every test of this document), 3 threads, 91 minutes. The binary was compiled on that machine at 23:31:22. The tables it read are the 29 table files and `d3_orbits.txt` of `work/solvers/data`, written at 23:36:41 to 23:38:31 on 11 November and not since; they are the files of Section 7.1, byte-identical to the rebuild of 18 November from the published sources, with the sha256 that the reader obtained on its machine [R].

**(c) What the list is used for, and what the documents say.**
- The list is `d4_f4750_orbits.txt`, 1,972 lines, sha256 f7e39288054d1e5809979ad219ec603e344f6bcd87a438b57d7a39b541c97227: the member `orbits.txt` of the build, and `data/d4_f4750_orbits.txt` of the packages from `solvers-code-v3.zip` on [M].
- Claims: the floor 4750 is one of the five floors of **C3**. The runs of record that read the file are the two runs of **C2** (engine version 3, tau = 4760, Gamma = 224), which search its 291 members above 4760 (Section 4, rows "C2"). No run of C4, C5 or C7 reads it.
- `solvers/README.md` (frozen): Section 3 describes `d4search.cpp` as the list builder; the table of Section 6 has "d=4 pair-free list above 4750/13440 | 1,972 orbits, 269,789,856 labelled | COVERAGE OK; equal to the pair-free part of the literature agent's list". It names no binary and no source hash for this build. A reader takes the published program for the builder: **implied, not said**.
- `solvers/RUNBOOK.md`: does not mention the floor 4750; its commands are those of the fleet builds.
- `literature/d4-lists.md` (line 193): "the solvers agent's independent enumeration at floor 4750 (its own code and pruning)". No version named.
- **This document, versions 1 and 2: implied, and in one place wrong** (correction 7). Section 7 lists the build at 4750 among "the builds of the list" under the table of the published sources. Section 12.3 says of the header of the shard logs that the options are "equal in all shards; and equal to what the program computes on my machine". For this build the first line is not what the published program prints. My own output `d4_work_fields.out` shows the line without the field, and I did not see what it meant; `run_deg6.sh` then recomputed tasks and roots at 4750 *without* the option `coupled=22,26,28`. The two numbers do not depend on that option (3,806 roots and 221,426 tasks with it [T: the rerun below]), so the row of the table is right, but the reading of the source in Section 7 did not cover the binary of this build.
- The paper. Stage 3 (`paper/paper-src.zip` of 18 November, sha256 4e91917b...0def): Appendix J, Claim C3, names for my builder "a build at floor 4740 in 64 shards on 4 machines, and a build at floor 4720 in 512 shards" and no build at 4750. Stage 4 (`paper/paper-src.zip` of 19 November, sha256 721303b436cf9ec055ea1f682f86a0afdc7997f064844d77f48b4f788c81a1ed), the same paragraph and the paragraph on my audit: names the build at 4750 as "a third build, at the floor 4750 in 16 shards ..., whose orbit file is the list file that the runs of Claim [C2] read", reports the reader's finding and my message of 19 November, and says: "The statement of the claim for the floor 4750 is derived from the list of the cut 4722 (Appendix B, Lemma B:cut) and not from this build", and "Which state of the source made the build is in no document of the folder". Appendix B takes the lists of the higher floors as the first lines of one file, the list of the floor 4722 (30,179 lines, cut from the builds at the floor 4720). So in the paper the list of the floor 4750 rests on the builds at 4720 (mine: 512 shards on the fleet, all 512 first lines with the field) and on the equality of the file f7e39288... with the first 1,972 lines of that list [T: `build_states.out`, last lines]. The paper does not say that the published program made the build at 4750. With this section the state of the source is in the folder; the date 23:39:40 that the paper gives from my message is the date of the copy that is held, and the state was written at 23:31:15.

**(d) What stands for the build.**
1. The difference of the two states is the text of one log line (above).
2. **The rerun with the published program** [T: `rerun4750.sh`, `rerun4750.out`; `cmp4750.sh`, `cmp4750.out`; the 16 logs in `rerun4750_logs/`]. Binary 1a219477..., the command of the driver with the same options, the same tables, 4 threads, on my machine, on 19 November from 01:09:37 to 02:20:02 UTC; no fleet. The reader had rerun shard 0; I ran all 16.

| | result |
|---|---|
| leaf files `leaves_i.txt`, i = 0 to 15 | **16 of 16 byte-identical** to those of 11/12 November (93,656 lines in all) |
| first line of the log | in 16 of 16: `floor 4750/1, 3806 roots, pairfree=1 kernel=1 rank2=1 coupled=22,26,28, direct>=20 lpb=21..23 jlo=4`, which is the old line with the field added |
| all other lines of the log (nodes by label index; tasks, roots, nodes, the three pruning counts, leaves scored, leaves above the floor; the levels) | **16 of 16 equal** but for the time |
| sum of the nodes | 12,295,650,897 in both |
| `leaves_all.txt`, `orbits.txt`, `orbits.log` made from the rerun | byte-identical to the members of `solvers/lists/d4_list_f4750.zip` (sha256 10971f8e..., f7e39288..., 14541972...58f0) |
| time | 70 minutes; sum of the `time` fields 4,222.8 s with 4 threads, against 5,482.9 s with 3 threads on 11/12 November (the small tests of this section ran on the machine at the same time) |

3. **The other builds found the same leaves** (Section 14.3): the 93,656 leaves of this build are exactly the leaves above 4750 of the builds at 4740, 4736, 4730, 4724 and 4720, which were made on fleet machines from the published package, each machine with tables of its own (their 832 first log lines have the field `coupled=`; the logs carry no hash of the binary).
4. The list is byte-identical to the first 1,972 lines of the lists of the builds at 4740 and 4720 and of the lists of runs K and J [T: `build_states.out`, last lines; Section 4], and to the pair-free part of the other builder's list of the floor 4750 [R].

### 14.3 Two checks over all builds (new)

`solvers/lists/` holds six builds of `d4search`: the four of Section 12.3 and two more that are behind no claim, at the floors 4724 (128 shards, 974,440 leaves, 29,751 orbits) and 4730 (64 shards, 446,395 leaves, 12,986 orbits). Their 192 first log lines have the field `coupled=22,26,28,`. The fields of Section 12.3 hold for them as for the other four [M: `six_builds.py`, `six_builds.out`: 848 logs in all, every shard index once, one first line per build, the leaves of the logs equal to the lines of the leaf files and to the number `d4canon` read].

**The leaf sets** [T: `leafsets.py`, output in `v3_lists.out`]. The floor enters the search of `d4search` in seven comparisons, each of the form "cut if the bound is at most the floor" or "keep if the value is above the floor" (lines 152, 166, 188, 193, 197 and the root test 266, 284) [C]; the rules that use the symmetry do not read it. So, if the bounds are right, a search at a floor f writes every leaf that a search at a higher floor f' writes, and no other leaf above f'. Tested on the stored leaf files:

| build at | leaf lines | different lines; lines not above the floor | equal to the leaves above its floor of the builds at |
|---|---|---|---|
| 4720 (512 shards, fleet) | 1,097,725 | 1,097,725; 0 | |
| 4724 (128 shards, fleet) | 974,440 | 974,440; 0 | 4720 |
| 4730 (64 shards, fleet) | 446,395 | 446,395; 0 | 4720, 4724 |
| 4736 (64 shards, fleet) | 226,196 | 226,196; 0 | 4720, 4724, 4730 |
| 4740 (64 shards, fleet) | 177,938 | 177,938; 0 | 4720, 4724, 4730, 4736 |
| 4750 (16 shards, my machine, the earlier binary) | 93,656 | 93,656; 0 | 4720, 4724, 4730, 4736, 4740 |

All 15 comparisons: no line on one side only. What this shows: a leaf lost by one build (a damaged table, a wrong option, a wrong binary on one machine, a bound that cuts too much at one floor and not at another) would have to be lost in the same way by every other build whose floor lies below its value. What it does not show: the 123,285 leaves of the build at 4720 between 4720 and 4724 have no second leaf set; the lists of runs K and J (floors 4722 and 4723) contain orbits of that range. For them the check is the byte equality of the list with the other builder's (Claim C3).

**Values and block counts** [T: `rescore4.cpp`, sha256 e33d3159...3924, 54 lines, written for this section; it shares no line with `d4search.cpp` or `d4canon.cpp`]. From the string of 30 block numbers alone it counts the blocks and computes N = 2^(30-m) times the sum, over the 2^m sets of blocks, of the largest number of labels of the set that cover one point. Compared with the first two fields of every line:

| files | lines | block count differs | value differs | with a pair in one block | not in normal form |
|---|---|---|---|---|---|
| the six lists `orbits.txt`, and the cuts at 4722 and 4723 | 89,164 + 60,268 | 0 | 0 | 0 | 0 |
| the leaf files of the six builds | 3,016,350 | 0 | 0 | 0 | 0 |

(89,164 = 34,810 + 29,751 + 12,986 + 5,460 + 4,185 + 1,972; the cuts are 30,179 and 30,089 lines. Each list is the first lines of the list of the next lower floor, byte for byte [T: `prefix_chain.sh`, `prefix_chain.out`], so the different lines are the 34,810 of the list of 4720.)

### 14.4 S11 is wider than stated: right

Version 2 (Section 0, S11; Section 12.1, item 4): "A table cut by a page or more ends in a crash; a table cut by less than a page is read with zeros at its end." The first half is wrong (correction 8). `d4search` maps each table with the length of the file (lines 43 to 45) and maps 29 files one after the other (lines 222, 223) [C]; where another mapping lies directly behind a table, a read past its end meets that mapping and not an unmapped page. The reader found this for 20 of the 29 tables [R]. My own tests, floor 4787, default options, published binary, 2 threads [T: `v3_tests.sh`, `v3_tests.out`]:

| table | bytes kept | exit code | leaves (reference 388) | roots, tasks | nodes (reference 18,006,610) |
|---|---|---|---|---|---|
| `d3_pmax_11.u16` | 1,000,000 of 1,357,140 | 0 | **364** | 539; 23,760 | 9,080,474 |
| `d3_pmax_10.u16` | 200,000 of 231,950 | 0 | 388 | 539; 23,760 | 11,112,490 (9,696,111 in an earlier execution) |
| `d3_pmax_9.u16` | 21,146 of 42,294 | 0 | **0** | 539; 23,760 | 119,595 |
| `d3_fc_7.u32` | 1,752 of 3,508 | 0 | **0** | 539; 23,760 | 24,197 |
| `d3_pmax_13.u16` | half | 139 | no output | | |

These outcomes are the reader's, repeated here (the second number of nodes of the second row shows that what is read behind the cut is not fixed). In the silent cases the log has its usual lines, and the numbers of roots and of tasks are those of the reference. **So the recomputation of roots and tasks in Section 12.3 cannot show a damaged table**; it checks the root file and the options. The number of nodes does change, but nothing compares it.

What excludes a damaged table:
- **On my machine** (the build at 4750, its rerun, the runs of Section 7.1): the tables have the sizes of the Bell numbers and the sha256 of the rebuild from the published sources (Section 7.1), which the reader reproduced [R]; the reader also compared the leaf table with its own in all 190,899,322 values [R].
- **On the fleet** (the builds at 4720, 4740, 4736, and 4724, 4730): each machine made its tables with the two commands of the runbook; the logs carry no hash of them, and the tables cannot be seen now. Three things stand for them. (i) The lists are byte-identical to the other builder's (Claim C3): a damaged table can change a list only by losing orbits. (ii) Section 14.3: every leaf above 4724 was found by two to six builds on different machines, and every leaf above 4750 also by the build on tables with known hashes. (iii) The reader reran shard 0 of 64 of the build at 4740 with tables of its own: log equal, leaf file byte-identical [R].
- Not excluded by a second leaf set, as said in 14.3: the range from 4720 to 4724 of the build at 4720; there (i) alone.

### 14.5 `d3orbits` reads a file; `d3table` does not check its writes; the runbook: right

Section 7 of version 2 says of `d3table.cpp`, `d3orbits.cpp` and `osctab.cpp` "no input data". Wrong for `d3orbits` (correction 9): it reads `d3_top.bin` (line 48), with a loop that ends at the first record that is not complete, without a message [C]. (Section 7.1 and the table of 12.2 of version 2 do name the file as read by `d3orbits`; the sentence of Section 7 contradicts them.) `d3table` writes its 31 files with `fwrite` and `fclose` and tests neither; for `d3_top.bin` and `d3_hist.txt` it does not test `fopen` either (lines 142 to 153) [C]. `RUNBOOK.md`, Section 2, gives the two commands and the lines that "must print", among them "total orbits 7118; consistency ok"; no command tests an exit code [C], and the terminal output of the table step of the fleet machines is not in the archives [M].

My tests [T: `v3_tests.out`]: with an empty `d3_top.bin`, `d3orbits` prints "total orbits 0; consistency ok" and ends with exit code 0; `d4search` on that root file stops with exit code 3 ("does not reach low enough"). With `d3_top.bin` cut to its first 1,000,000 records (of 17,096,122), `d3orbits` prints "consistency FAILED" and ends with exit code 2, **and has written `d3_orbits.txt`**, with 7,114 of 7,118 orbits (the reader: 7,097; the order of the records in the file differs from machine to machine). The four orbits lost have the values 23040, 23040, 23168 and 23360; at the floor 4750 a root has a value above 23,722, so there the root list is the complete one (3,806 roots, 221,426 tasks). The write error of `d3table` I read and did not test [R: tested by the reader with a file size limit].

What excludes it for the builds:
- A root file that lacks an orbit: every orbit of a cut root file is a true orbit with its true value and representative, so the number of roots can only fall. **All 848 shard logs of the six builds print the number of roots, and of tasks, that the published program computes on my machine from the complete tables** (roots 23,394; 21,750; 12,640; 10,365; 4,604; 3,806) [M: `six_builds.out`; T: `deg6.out` of version 2 for the floors 4720, 4740 and 4736; `roots_tasks_2.sh`, `roots_tasks_2.out` for 4724, 4730 and, this time with the option `coupled=22,26,28`, for 4750].
- A root file that ends too early is refused by the test of line 274, which the reader examined for every integer floor [R].
- Tables written short: Section 14.4.

### 14.6 `d4canon` copies value and block count; `jlo=` is not range-checked: right

`d4canon` reads N4 and m from the leaf line (line 48) and writes them into the orbit line (line 75); it compares only that all leaves of an orbit carry the same m and the same stabiliser order (line 72) [C]. Tested [T: `v3_tests.out`], on the 2,528 leaves of a run at the floor 4780: with every value raised by 1, and with every block count raised by 1, `d4canon` ends with exit code 0 and "consistency ok", and all 59 lines of the orbit file are wrong. `rescore4` finds 59 wrong values in the first file and 59 wrong block counts in the second.

`d4search` takes `jlo=` with `atoi` (line 218) and uses it as the lower end of loops over the entries `JLO` to 7 of an array of 9 (lines 127, 134, 196, 197) [C]. Tested at the floor 4787: `jlo=-1` gives exit code 0 and 0 leaves instead of 388; `jlo=8` gives the 388 leaves with more nodes (the bound R6 is then never applied).

What excludes it for the builds:
- `jlo`: all 848 first log lines print `jlo=4`, the default; no command of the runbook or of my driver gives the option [M, C].
- Value and block count: (i) the leaf lines of a build go from `d4search` to `d4canon` without another program between them; (ii) **every line of every list and of every leaf file has the value and the block count that `rescore4` computes from its string** (Section 14.3); the reader tested the leaf lines of four builds with its own program [R]; (iii) the lists are byte-identical to the other builder's, and value and block count are fields of the lines compared; (iv) in the level-5 runs the engine recomputes the value of every root and of every placed candidate (Section 2.2).

### 14.7 Corrections 7 to 9, proposals, files

Corrections (the list of Section 10 continued):

7. Versions 1 and 2, Section 7 ("Runs") and Section 12.3: the build at the floor 4750 is given among the builds of the published `d4search`, and 12.3 says that the options in the header of its logs equal what the published program computes. The build was made by the binary 1898e0ce... of the source state 19ccd8e4..., one line before the published state; its first log line has no field `coupled=`; the coupled bound was on at the labels 22, 26 and 28. `run_deg6.sh` recomputed its tasks and roots without that option. Found by the literature agent. Section 14.2.
8. Version 2, Section 0 (S11) and Section 12.1 (item 4): "A table cut by a page or more ends in a crash". Wrong where another table is mapped behind the cut one: exit code 0 and fewer leaves or none. Section 12.3: the recomputed roots and tasks do not show a damaged table. Found by the literature agent. Section 14.4.
9. Versions 1 and 2, Section 7: "`d3table.cpp`, `d3orbits.cpp`, `osctab.cpp`: no input data". `d3orbits` reads `d3_top.bin`. Found by the literature agent. Section 14.5.

Proposals for corrected programs (the list of Section 12.4 continued; nothing is changed now):

6. `d3orbits` compares the number of records it read with the number `d3table` counted (the histogram), refuses an empty file, and writes no orbit file when its consistency test fails. `d3table` tests every `fopen`, `fwrite` and `fclose`. The runbook tests the exit codes and keeps the terminal output of the table step with the shard logs.
7. `d4canon` recomputes value and block count from the string, as the level-5 orbit programs do, and refuses a difference. `d4search` refuses `jlo` outside 0 to 8.
8. Proposal 4 as it stands (table sizes against the Bell numbers, sha256 of the tables and of the binary in the log) closes S11 in the wider form too.

Files, `solvers/integer-ranges-files-3.zip`, directory `level4/`:

| file | what |
|---|---|
| `d4search_state_of_the_4750_build.cpp`, `d4search_line276.diff` | the earlier state of the source (a record; not a program of the chain) and its difference to the published source |
| `build_states.sh`, `build_states.out` | both states compiled; hashes and dates of sources, binaries, driver, tables; the archive against the run directory |
| `transcript_4750.py`, `transcript_4750.out` | the records of my session transcript of 11 November, 23:31 to 23:42 UTC |
| `rerun4750.sh`, `rerun4750.out`, `cmp4750.sh`, `cmp4750.out`, `rerun4750_logs/` | the rerun with the published program and its comparison; the 16 logs |
| `rescore4.cpp`, `leafsets.py`, `v3_lists.sh`, `v3_lists.out`; `prefix_chain.sh`, `prefix_chain.out` | Section 14.3 |
| `six_builds.py`, `six_builds.out`; `roots_tasks_2.sh`, `roots_tasks_2.out` | the fields of the 848 shard logs; roots and tasks recomputed |
| `v3_tests.sh`, `v3_tests.out` | the tests of Sections 14.4 to 14.6 |

## 15. Answer to the second reading of the level-5 part (structure agent)

Read: `structure/solvers-integer-ranges-reading.md`, sha256 b38628eb939f4b319cdbe8fcf91f8bd371ca0cc8f088f641f3c407073aefc624 (37,290 bytes), of 19 November. The reader confirms Sections 2 to 6 and the level-5 part of Section 12, and excludes S7 for the stored runs by a comparison of its own (every engine log of `solvers/runs/` against its list file: 1,742 logs, 501,285 root lines, no difference) [R]. With Section 4 of this document that makes two separately written comparisons. I agree with everything it states that I checked; what I checked is said below. Files: directory `level5/` of the same zip.

### 15.1 S7: the three additions

1. **A read error is enough, and it cuts cleanly at any byte.** Agreed. Reason [C: line 1104; the behaviour of the stream library]: when `read` fails, the stream is set to a bad state and the extraction that was under way fails as a whole, so the loop ends with the complete entries before the error. When the *file* ends inside a string, the extraction succeeds with a short string, and the entry is processed (S2: undefined behaviour). Tested with a library of my own, not the reader's [T: `eioread.c`, `s7_readerror.sh`, `s7_readerror.out`], on the list of the floor 4760 (291 lines), released binary 7.3, options of run K, tau = 4770:

| the engine receives | exit code, terminal | header of the log |
|---|---|---|
| the whole list (library loaded, limit beyond the end) | 0; the two usual lines | `orbits=291 roots=131`; 131 root lines |
| a read error after 5,000 bytes (inside the string of line 93) | 0; no message of the engine | **`orbits=92 roots=92`**; 92 root lines; the usual last line |
| a read error at the first byte | 0; no message of the engine | **`orbits=0 roots=0`** |
| the file cut to 5,000 bytes | 139 (segmentation fault), no log | |

The first three are the reader's results. The last differs from the reader's FATAL "entry canonicalisation" and from my three executions of Section 12.2: it is the undefined behaviour of S2, as correction 3 says. So the sentence of Section 12.1, item 1, "the two readings agree unless the file changes or is read wrongly between them", has a case that needs no changed file, and the tests H4 and H5, where I replaced the hash in the meta files by hand, are not the only way to the accepted log.
2. **A short reading in a part of the jobs is refused; only the same short reading in every job of both copies passes.** Agreed [C: `check_d5_runs_lowmem.py`, line 223: all logs of a run must have one header, of which `orbits=` and `roots=` are fields; line 269: the second copy must have the same header]. My tests H4 and H5 gave the short list to every shard, so version 2 does not show this limit. It makes S7 narrower for the runs with many jobs on many machines: runs K and J would have needed the same short reading in 152 and 128 jobs.
3. **Line 770 of the engine is a partial stop.** Agreed [C: lines 767 to 770]. Section 2.2 names lines 769 and 770 as a comparison of values; it does not say that line 770 stops a run when a hyperplane that becomes complete, with a value above the floor, is not among the candidates of the list. The stop needs the candidates of that hyperplane to be held in memory at the node, so it is not a guarantee [R: it did not fire in the reader's runs with shortened lists].

### 15.2 What the root coverage is measured against

Agreed, as the reader states it [C]. `check_d5_runs_lowmem.py` takes the number of roots from the header the engine wrote: per log `nroots = int(h["roots"])` and the root lines must be those with index congruent to the shard (line 92); over the run the indices must be 0 to `roots` - 1 (line 229). The script opens logs, leaf, digest, verdict and meta files and `HASHES*.txt`, and never the list. `check_floor.py` re-hashes the list file, tests every line against the floor and counts the lines (lines 52 to 61); it prints the count and compares it with nothing. This is what Section 12.3 says in one sentence ("the checkers take it as the number of roots; none compares it with the list"); the reader gives the lines.

### 15.3 The six remarks

| remark | right? | my check |
|---|---|---|
| 1. Section 3, version 7 against 7.3: seven lines of version 7 are not lines of 7.3, not only the usage comment, the header and the task loop | **right** (correction 10) | [T: `remarks_check.out`] lines 46, 1258, 1289, 1290, 1328, 1329, 1332 of version 7: the usage comment, the header, the two lines of the loop, the two last lines of the log, and `fclose(flog);`. No arithmetic in them |
| 2. Section 12.2, `listmod` for `listmode`: "silent" holds only without `topclose` | **right** (correction 11) | [T] my test G8 had the options `pen=32 directf=8 gamma=589/2 listmod`: exit 0, `listmode=0`. With `listmod topclose closednodes`: exit 99, FATAL "pattern rules and topcount need listmode (or plant)" (line 1062). With the options of run K this misspelling cannot pass |
| 3. S7: the three additions | **right** | Section 15.1 |
| 4. Section 12.3, "in the order of the list": right because the list files are already in the order of line 1105 | **right** | [T] the six list files of Section 4 are in that order (value descending, then the string), 5 fields in every line. The engine numbers its roots after sorting; with an unsorted list the root index would not be the line number |
| 5. Section 2.4, node test: 106 bits, not 105, for Gamma = 832/3 | **right** (correction 12) | [X] left side of line 408 at the guards (tau_den 4096, N4 below 2^34, 31 hyperplanes, 40 blocks): 104 bits for Gamma = 224 and 290, 105 for 589/2, 106 for 832/3. My "105" is the value for the Gamma of runs K and J under the heading "largest that can pass the guards". No stored run has Gamma = 832/3 [M: no archive name with it]. The limit is 127 |
| 6. Section 2.2, the fields of a list line | **right** (correction 12) | [C: lines 1103, 1104, 1367] the fields are N4, the block count m (stored, and printed in the root line), the orbit size and the stabiliser order (both read and not used), the string. Version 2 says "two integers that are not used, a count that is printed only", which has the fields in the wrong order and the wrong roles |

Corrections (continued):

10. Versions 1 and 2, Section 3: "Every line of version 7 that is not in 7.3 is the usage comment, the header format and the loop over the first-level tasks." There are seven such lines; the three not named are the two last lines of the log and `fclose(flog);`. The conclusion (every arithmetic line of version 7 is a line of 7.3) stands. Found by the structure agent.
11. Version 2, Section 12.2: the row "`listmod` for `listmode`: silent" holds for a command without pattern rules; with `topclose` the engine refuses. Found by the structure agent.
12. Versions 1 and 2, Section 2.4: the node test can reach 106 bits (Gamma = 832/3), not 105. Section 2.2: the fields of a list line are N4, m, orbit size, stabiliser order, string. Found by the structure agent.

### 15.4 Proposals

The reader agrees with proposal 1 of Section 12.4 and adds two; I take both (continued numbering):

9. The engine tests the state of the stream after its reading loop (end of file reached, no error) and stops otherwise; with proposal 2 it also refuses a list without a member.
10. `check_floor.py`, which already counts the lines of the list, compares its count with `orbits=` of the logs.

### 15.5 The expected set and the reading of the list

The reader's finding (d) [R]: the comparison of the record of run K with the structure agent's expected set would not have shown a list that was read short. I agree with the argument (the claim of the run is that nothing else exists, and the set is not a census), and I have not repeated the test with shortened lists.

**No document of mine cites the expected set as evidence that the whole list was read** [T: `expected_cites.py`, `expected_cites.out`]. The 28 documents of `solvers/` name the expected set or an expected file in 169 places, in 13 documents; the script prints each place with its surroundings. I read the 21 places whose surroundings speak of completeness, coverage, a certificate or what something shows, and looked through the others (file names in commands, counts, the lines the scripts print). What they say:
- `solvers/README.md`: "They are predictions, not proofs of completeness: an acceptance with `missing 0, new 0` says the run recorded exactly the predicted orbits" (on the expected files of runs H and I); "the certificate never depends on the expected file" (Section on the add-on of run K).
- `solvers/paper-engine.md`: "The expected record is a prediction used for comparison, not a census: completeness rests on the run and its closure checks", and that the comparison cannot show that a leaf or an orbit is missing.
- `solvers/RUNBOOK-v7-J.md`, the sentence nearest to such a use: the expected file contains the two orbits at the floor value, "they are above tau and must be recorded: the run then shows that it reaches the floor value". This is a statement about two orbits of the output, not about the list.
- This document: S7 is excluded by Section 4 (the header of every log against the list file), not by the expected set; Section 12.3 names the comparison with the expected set nowhere as a check of the reading.

Files, directory `level5/`: `eioread.c`, `s7_readerror.sh`, `s7_readerror.out` (15.1); `remarks_check.sh`, `remarks_check.out` (15.3); `expected_cites.py`, `expected_cites.out` (15.5).

## 16. Claim C1: the runs of 11 November were made by earlier states of `d4search.cpp`; their commands and outputs are on record (new in version 4)

Found on 19 November while I read Appendix J of the paper (stage 4) against my files, and reported to the orchestrator at once. Everything below was done on my machine in a scratch directory; no published program and no frozen document was changed. Marks as in the rest of the document: [M] measured from a record, [T] tested, [C] read from the code.

### 16.1 Result

1. **Two sentences of Section 7.1 are wrong** (corrections 13 and 14 below). "No log, no command line, no record of the options" and "No record says which floors and which counts were meant". The record exists: the transcript of my session, which the platform writes at every call, holds every state of every source file as it was written, every command, and the terminal output of every run of 11 November. I had not looked there when I wrote version 2. A copy of the transcript is in the shared space (`sessions/id-f681af83.jsonl`); its records 0 to 230 cover 11 November from 22:24:36 to 23:45:00 UTC, which contains every writing of the five level-4 sources up to the published state and every run named below.
2. **The runs of 11 November behind the sentence of the README on C1 were not made by the published program.** `d4search.cpp` was written eight times that evening, each time as a whole file. The published source (6337561d...) is the eighth state, written at 23:41:06. The file with the 832 leaves (22:52:51) was written by the second state; the three counts of check (iii) (22:55:49) were printed by the third. Version 2 said this only loosely ("while the program was still being changed"; "a state of the program that had the rules R1 and R4 and not yet R2'"). The state that built the list of the floor 4750 (Section 14.2) is the seventh of the eight.
3. **Each state gives again what it gave on 11 November** [T]. The states 2 to 6, compiled today and run with the commands of the transcript, write all 19 files of 11 November byte for byte, and their 18 summary lines equal the terminal lines of 11 November in every number (roots, nodes, nodes cut by each bound, complete partitions scored, leaves). Three binaries of that evening still exist on my machine; they are byte-identical to today's compilations of the states 4, 7 and 8.
4. **What Section 7.1 says about the published program stands.** The runs A to U of 18 and 19 November were made with the published program and are what the paper cites; the table "configuration of the published program that gives the same set of lines" is right in every row. New: the published program in the configuration of state 2 is the search of state 2 node for node (16.5).
5. **A program of a second agent that has not read mine gives the same numbers** (comparison ordered by the orchestrator, 16.7): Verifier 2's own program has the same numbers of roots and of complete partitions at the four floors 4820, 4804, 4788 and 4787, and its 832 best leaves are, line for line, the 832 lines of the file of 22:52:51.

### 16.2 The record and how the states were taken from it

The transcript is a file of JSON lines, one record per message, call or result. A call that writes a file carries the path and the complete content. `extract_states.py` reads the records 0 to 230, takes every such call for the five level-4 sources and writes the content to a file (the writing tool adds a final newline when the content has none; the script does the same). `list_writes.py` lists every call of 11 November that writes or edits a file and every command that copies or patches a source: `d4search.cpp` was changed by whole-file writes only, eight of them; there is no edit call, no `sed -i` and no patch [M: `list_writes.out`]. `list_commands.py` lists every command that calls one of the programs [M: `list_commands.out`, 22 commands]. Run on the local transcript and on the copy in the shared space, `extract_states.py` gives the same 13 files with the same sha256 [M: `h_local.txt`, `h_space.txt`].

Two of the states can be checked against files that were not taken from the transcript: state 4 is `work/solvers/src/d4search_v2.cpp`, a copy made at 23:12:38 on 11 November, and state 7 is the copy in the first package test of 23:39:40 (Section 14.2); both identical [M: `extract_states.out`]. State 8 is the published source.

`d3table.cpp` (22:46:32), `d3orbits.cpp` (22:48:24), `d4orbits.cpp` (22:51:26) and `d4canon.cpp` (23:29:38) were written once and are published as written [M: sha256 equal to the members of the packages].

### 16.3 The eight states of `d4search.cpp`

| state | written (UTC) | bytes; lines | sha256 | against the state before [T: `diff`] |
|---|---|---|---|---|
| 1 | 22:50:14 | 11,744; 179 | 916212bb83885339ef7b2308e1aec7a094529e732f7faa7dcfc98a13713fc576 | first writing. Does not compile ("reference to 'fpos' is ambiguous"); replaced after 11 seconds; no run |
| 2 | 22:50:25 | 11,747; 179 | 3a12eabbc58bdfdf40f5d325e461fbd5838e50343acb1a820bd7cc721d876237 | one name changed in three lines. Rules R1 to R4 and the frame bound; options `nopairfree`, `nokernel` |
| 3 | 22:54:33 | 12,000; 180 | ec3ca79dd90eaa3c3277732aefa3b6a4b872c969740b82196e41870b414c3ce6 | adds a count of the nodes by label index and its printed line (3 lines changed, 1 added). The search is that of state 2 |
| 4 | 23:06:13 | 16,261; 231 | e5bffd868e840c86274837dc888c40b61354269896887a9319f449fcd165d423 | adds the direct bound and the bound LPB (options `direct=`, `lpb=`, `jlo=`) |
| 5 | 23:12:38 | 20,124; 271 | 5a558b84706a5cf70121aa8e067d96b4e979775e6505166ec64fd5a24ec87878 | adds rule R2' (option `norank2`) |
| 6 | 23:24:40 | 23,189; 302 | 2ea3c844300824d45f4aa119cab7515a50c4a915312747a8f27755aaf91e5df2 | adds the coupled bound (option `coupled=`) |
| 7 | 23:31:15 | 23,448; 306 | 19ccd8e43c1875571e58456e6445c9a534899727655d2b8cd25123013bf19df7 | adds the option `shard=` (4 lines). Built the list of the floor 4750 (Section 14.2) |
| 8 | 23:41:06 | 23,603; 306 | 6337561d31f63dd1937b857fbdd8d892a13623b814c8e9694417ef67d5f9656f | one line: the first line of the log prints `coupled=`. **The published source** |

One more source existed that evening: `d4x.cpp` (22:59:04, 14,744 bytes, sha256 d4a3c63cd7ca77162f292d352a2e96e16e0bd5d91ce298fc46566b56d5a4f73d), a copy of state 3 with an option that measures how many nodes a bound would cut at one depth. It was run four times at the floor 4787 with the output file `/dev/null` and wrote no file; it is behind no statement. It is in the zip as a record.

**Binaries** [T: `state_binaries.sh`, `state_binaries.out`]. Every state was compiled on 11 November by the command that also ran it, `g++ -O3 -march=native -fopenmp -std=c++17 -o bin/d4search src/d4search.cpp`. Compiled today in the same way (same machine, g++ 13.3.0), from a file with that name:

| state | binary today | binary of 11 November still on my machine |
|---|---|---|
| 4 | 8be6ba0728c90bc86cb057135a26b71d4d46d5c5e8215a81401f2511cda8038f | `bin/d4search_v2` (23:12:38): byte-identical |
| 7 | 1898e0cedd2f13e113bd7d025bd0b014172784f5710e9cc95e68a9d6c321dcad | `bin/d4search` (23:31:22), the binary of the build at 4750: byte-identical |
| 8 | 1a219477b838098d5cb59f71fcced22c250f3b1712d73d1429fcba5351a21d57 | `bin/d4search_new` (23:41:13), the binary of the reruns of Section 7.1: byte-identical |
| 2, 3, 5, 6 | 7c3dde2a...2d18, 2d507cbb...1adf, e9e4bb30...3413, e6413e0e...5ec2 | none kept |

The rerun of 16.5 was started before I made this comparison and used binaries compiled from files named `d4search_state<n>_<time>.cpp`. A binary carries the name of its source file, so those five binaries differ as files from the ones above; their sections `.text`, `.rodata`, `.data`, `.init_array` and `.fini_array` are identical [T: `state_sections.sh`, `state_sections.out`].

### 16.4 The commands of 11 November and the 19 files [M: `list_commands.out`, `cmp_terminal.out`; file times from `old/MTIMES.txt` of `solvers/c1-d4search-rerun.zip`]

All with `data` as the table directory and the denominator 1. "Line" is the summary line of the program: roots; nodes; complete partitions scored; leaves above the floor.

| state, call (UTC) | floor, options | line of 11 November | file written (time) |
|---|---|---|---|
| 2, 22:50:25 | 4819 | 13; 689,413; 2,979; 0 | `d4_f4819.txt` (22:50:29), empty |
| 2, 22:50:25 | 4803 | 14; 11,315,494; 168,965; 0 | `d4_f4803.txt` (22:50:30), empty |
| 2, 22:50:36 | 4787 | 91; 193,533,664; 4,502,998; 236 | `d4_f4787.txt` (22:50:49) |
| 2, 22:51:26 | 4787, `nopairfree` | 93; 193,554,850; 4,504,283; 236 | `d4_f4787_npf.txt` (22:51:42) |
| **2, 22:51:26** | **4787, `nopairfree nokernel`** | **93; 1,022,035,878; 20,959,072; 832** | **`d4_f4787_npf_nok.txt` (22:52:51)** |
| 3, 22:54:33 | 4787, no output file | the line of state 2 at 4787 | none |
| 3, 22:54:33 | 4780 | 122; 712,234,016; 18,420,160; 1,548 | `d4_f4780.txt` (22:55:36) |
| **3, 22:55:49** | **4820, 4804, 4788, each `nopairfree nokernel`, output `/dev/null`** | **13; 2,471,971; 6,728; 0. 14; 44,733,555; 530,680; 0. 93; 838,585,170; 16,671,664; 0** | none |
| 4, 23:06:13 | 4787 | 91; 86,486,141 (cut by the direct bound 44,440,930, by LPB 5,204,055); 219,957; 236 | `d4_f4787_v2.txt` (23:06:52); `cmp` with `d4_f4787.txt`: equal |
| 4, 23:06:13 | 4780 | 122; 257,150,925 (147,250,681; 14,205,160); 1,012,133; 1,548 | `d4_f4780_v2.txt` (23:08:36); `cmp` with `d4_f4780.txt`: equal |
| 5, 23:12:38 | 4787 | 539; 18,006,610 (6,800,973; 342,415); 337,782; 388 | `d4_f4787_v3.txt` (23:12:50) |
| 5, 23:12:38 | 4780 | 744; 61,278,832 (29,098,207; 846,039); 944,431; 2,528 | `d4_f4780_v3.txt` (23:13:07) |
| 5, 23:13:30 | 4760 | 2,271; 2,093,904,403 (1,378,465,392; 17,065,622); 16,256,595; 15,573 | `d4_f4760.txt` (23:23:42) |
| 6, 23:24:40 | 4770, four runs into one file: `coupled=` (empty), `coupled=22`, `coupled=22,26,28`, `coupled=22,24,26,28` | 744 roots and 6,358 leaves in each; nodes 312,114,605, 301,179,983, 297,712,896, 295,845,094; scored 4,319,227, 4,319,219, 3,038,128, 3,038,128 | `d4_f4770_t.txt` (23:29:37, the file of the fourth run; the md5 printed after each run is the same four times and is that of the file kept) |

The orbit programs, published sources: `d4orbits` on the four leaf files at 4787 (22:51 to 23:12): "11 orbits, 250880 labelled partitions" from 236, 236, 832 and 388 leaves, four orbit files with one sha256; `cmp` of the orbit file of state 5 with that of state 2: equal. At 23:30:39, `d4canon` and `d4orbits` on `d4_f4780_v3.txt`: 59 orbits, 1,571,360 partitions, the two files equal by `cmp`; then `d4canon` on `d4_f4760.txt`: "291 orbits, 23848160 labelled partitions (from 15573 input leaves); consistency ok", the file `d4_f4760_orbits.txt` (23:30:45).

So, for the three checks of `solvers/README.md`, Section 3:

- **(i) "max H_4 = 57/160 with and without R1, R4, R2' (832 optimal leaves without reductions, 11 orbits, 250,880 labelled)".** Without: state 2 at 4787 with `nopairfree nokernel` (832 leaves, all with the value 4788, in 11 orbits), and state 3 at 4788 with the same options (no leaf above 4788 among 16,671,664 complete partitions). Rule R2' and the bounds other than the frame bound did not exist in these states. With R1 and R4: state 2 at 4787 (236 leaves, the same 11 orbits) and at 4803 and 4819 (none). With R1, R4 and R2': state 5 at 4787 (388 leaves, the same orbit file).
- **(ii) "the list above 4760: 291 orbits, 23,848,160 labelled partitions".** The leaves are those of state 5 (23:13:30 to 23:23:42); the orbit file was made by the published `d4canon`. It is `data/d4_f4760_orbits.txt` of the packages (0f561f89...6d58), and it equals the first 291 lines of every list built later by the published program (Section 14.3).
- **(iii) "leaf counts at three floors equal to the literature agent's independent enumerator".** State 3, 22:55:49, the floors 4820, 4804 and 4788 with R1 and R4 off: 6,728, 530,680 and 16,671,664 complete partitions from 13, 14 and 93 roots. These are the floors and counts that Section 7.1 identified from the published program (runs Q, S, U, with the same numbers of nodes as state 3). I had read the literature agent's three numbers before I wrote the program (they are in the result of a reading of 22:33:34 and in a message that I received at 22:55:36), and I reported the agreement to the orchestrator at 22:56:54: as Section 7.1 says, not a blind comparison.

### 16.5 The states run again [T: `rerun_states.sh`, `rerun_states.out`, logs in `rerun_logs/`; 19 November, 02:29 to 02:52 UTC; 4 threads]

Level-3 tables as they were at that hour (16.6): written again in a scratch directory with `d3table DIR 23808` and `d3orbits DIR`. Then, for each of the states 2 to 6, every command of the table above that writes a file or prints a count, and the commands of the orbit programs.

- **Files: 19 of the 19 files of 11 November are reproduced byte for byte** (22 comparisons: the file at 4770 is written four times). Among them `d4_f4787_npf_nok.txt` (832 lines, sha256 ce47d775fd6e5bdf6a3659daa94eac94bb8c14333b0ff630760be99bf475474c), `d4_f4760.txt` (15,573 lines) and `d4_f4760_orbits.txt` (291 lines).
- **Terminal lines: 18 of 18 summary lines of the rerun equal a line of the transcript of 11 November** in all fields but the time [T: `cmp_terminal.py`, `cmp_terminal.out`]. The records 0 to 230 have 23 different summary lines; the five others are four of `d4x` and the line of shard 0 of the build at 4750 (state 7, Section 14.2).
- State 1 does not compile today either (the compiler messages are in `rerun_logs/build_s1.err`).
- **The published program in the configuration of state 2** [T: `pub_state2config.sh`, `pub_state2config.out`]: `d4search DATA 4787 1 FILE nopairfree nokernel norank2 direct=99 lpb=99,99` with the published binary (1a219477...) and the tables of Section 7.1: exit status 0; 93 roots, 1,022,035,878 nodes (none cut by the coupled bound, by the direct bound or by LPB), 20,959,072 complete partitions scored, 832 leaves: the numbers of state 2, and the leaf file is byte-identical to `d4_f4787_npf_nok.txt` of 11 November. With these options the published program is the search of state 2 node for node at this floor. At the floors 4820, 4804 and 4788 the runs Q, S and U of Section 7.1 (the same options, 18 and 19 November) have the roots, the nodes and the complete partitions of state 3 (2,471,971, 44,733,555 and 838,585,170 nodes).

Not repeated: the call of state 3 at 4787 without an output file (its line is that of state 2); a test of state 7 at the floor 4780 in three shards (23:31:15; 59 orbits from 2,528 leaves, "consistency ok"); one call of state 8 at 4803 that printed the first two lines of the log (23:41:06); the four runs of `d4x`.

### 16.6 The level-3 tables were written twice on 11 November [M: `list_commands.out`, `find_marks.out`]

- 22:46:32: `d3table data 23808` ("top records: 1380304 (val >= 23808)"); 22:48:25: `d3orbits data` ("total orbits 585; consistency ok"). Every run of the states 2 to 6 read these tables and this root list of 585 orbits.
- 23:31:37: first start of the build at the floor 4750 (state 7). Seen at 23:36:29: the log of shard 0 ends with the message of the program "root list d3_orbits.txt does not reach low enough (min val 23808) for this floor", and no shard had written a leaf file. This is the stop that Section 7 names as the guard of the reader of the root list; here it fired on a real run. (The driver `run_d4.sh` printed "finished" all the same and left the files `leaves_all.txt`, `orbits.txt` and `orbits.log` in the directory, made from no leaf; it is not a published script.)
- 23:36:36: `d3table data 23040` ("top records: 17096122 (val >= 23040)") and `d3orbits data` ("total orbits 7118; consistency ok"), then the directory of the failed start was removed. 23:38:31: the build at 4750 was started again; this is the build of Section 14.2.

So the "files of 11 November" of Section 7.1 and of Section 14.2 (written 23:36:41 to 23:38:31) are the second writing, and the runs of 22:50 to 23:30 read the first, which no longer exists. Written again today with the cut 23808 [T: `rerun_states.out`]: the same two lines ("top records: 1380304", "total orbits 585"); the 29 table files that `d4search` reads and the histogram are byte-identical to those of the second writing (30 of 30): the cut only selects the records of `d3_top.bin` [C: `d3table.cpp`, lines 14 and 85]; and the root list of 585 lines is, as values and representatives, the first 585 lines of the list of 7,118.

### 16.7 Verifier 2's program against the states 2 and 3 (ordered by the orchestrator) [T: `v2cmp.py`, `v2cmp.out`]

`verification2/paper-stage4a-check.md` (sha256 b685e6b5...324f), Section 5.2, reports four runs of a program that Verifier 2 wrote for the proposition of Appendix B of the paper; its Section 0 says of `d4bb`, `d3table`, `d3orbits` and `d4search`: "I have not read or run any of them". I read its table and, as data, the logs and the files of best leaves in `verification2/paper-stage4a-check.zip` (8c3c0689f6c1bf11e18eb95998e76ab9a44e1e451544797e0ceb887ed6a01086); I did not read its program.

| L of Verifier 2; floor 4860 - L | Verifier 2: roots; leaves | my state: roots; complete partitions scored | |
|---|---|---|---|
| 40; 4820 | 13; 6,728 | state 3: 13; 6,728 | equal |
| 56; 4804 | 14; 530,680 | state 3: 14; 530,680 | equal |
| 72; 4788 | 93; 16,671,664 | state 3: 93; 16,671,664 | equal |
| 73; 4787 | 93; 20,959,072 | state 2: 93; 20,959,072 | equal |

- The best leaves: Verifier 2's files `run_L73_own.best`, `run_L72_own.best` and `run_L56_own.best` have 832 lines each. As triples (value N4, number of blocks, block string of 30 labels) each of them is exactly the set of the 832 lines of `d4_f4787_npf_nok.txt`: 832 in common, none on either side alone. (The two programs use the same order of the labels and the same numbering of the blocks; this is why the strings can be compared as they stand.) Its file at L = 40 has 320 lines, all among the 832. All 832 have N4 = 11,475,615,744, which is 4788; 768 have 5 blocks and 64 have 6, as its Section 5.4 says.
- What cannot be compared: the nodes. The programs count them differently (state 2: 1,022,035,878 at 4787; Verifier 2: 8,292,754,224 placements tried, 1,042,988,429 kept).
- What this is: an agreement of two programs of two authors in the roots, in the number of complete partitions that pass the frame bound at four floors, and in the optimal leaves line for line. Verifier 2 had not read my program; I had read the literature agent's counts at L = 40, 56, 72 before I wrote mine (16.4), and Verifier 2's report cites the same counts of the literature agent. The count at L = 73 (20,959,072) I had from no other program on 11 November: its first occurrence in the transcript is my terminal output of 22:52:52, and it is in Verifier 2's log of 19 November.

### 16.8 Corrections 13 and 14; what changes elsewhere

Corrections (the list of Sections 10, 14.7 and 15 continued):

13. Versions 2 and 3, Section 7.1, "What exists of 11 November": "No log, no command line, no record of the options." Wrong. The transcript of the session has the command lines, the options, the terminal output and the source of every run (16.2 to 16.4). The 19 files are not all that exists.
14. Versions 2 and 3, Section 7.1, "Check (iii)": "No record says which floors and which counts were meant." Wrong: the call of 22:55:49 and my message of 22:56:54 name them. The identification that Section 7.1 made from the published program is the right one.

Precisions, no errors:

- Section 7.1, "So the files of 22:50 to 23:08 come from a state of the program that had the rules R1 and R4 and not yet R2'; the rule R2' was added at about 23:10": right; exactly, the states 2, 3 and 4, and R2' came with state 5 at 23:12:38. Not said there: these states also lack the bounds that came with state 4 (the files of 22:50 to 22:55) and the coupled bound of state 6.
- Section 7.1, table, last column: every configuration named there gives the same set of lines as the state that wrote the file. The file at 4770 was written with `coupled=22,24,26,28`, an option that the published program still has; its lines are those of the default.
- Section 7.1, "byte-identical to the files of 11 November which every run above used": the runs above are those of 18 and 19 November; the files are the second writing of 11 November (16.6).
- Section 7, "Runs", and Section 14.2 are not touched: they concern the builds of the lists, which were made by the published program, and the build at 4750, made by state 7.

For the paper (`paper/source-errata.md` and Appendix J, Claim C1; for the reductions agent, who keeps them): the sentence of my version 2 that Appendix J quotes, "No log, no command line, no record of the options", is withdrawn. What can be said instead: the runs of 11 November were made by the second and third state of the source, which are kept with their commands and outputs in the transcript and in the zip named below, and which give the same files and the same numbers today; the published program gives the same sets of leaves in the configurations of Section 7.1; and Verifier 2's own program gives the same counts and the same 832 leaves.

**Limits.** (1) The transcript is a record of my own session, written by the platform and not by me; a second agent can read the copy in the shared space and extract the states with `extract_states.py` or with a script of its own, but nobody has done so. (2) For the states 2, 3, 5 and 6 no binary of 11 November exists. That these sources are what ran rests on the transcript (the compilation is in the same command as the runs) and on the fact that they reproduce every file and every number; for the states 4, 7 and 8 the binaries of that evening are byte-identical to today's. (3) The states are records. They are not programs of the proof chain, they were never published as such, and nothing should be run with them; the published program contains each of them as a configuration, as far as the runs above show. (4) This section is by the author of the programs. The comparison of 16.7 uses a program of a second agent; the rest is not a check by a second agent.

### 16.9 Files

`solvers/integer-ranges-files-4.zip`, directory `c1-states/`:

- `states/`: the eight states of `d4search.cpp` (`d4search_state<n>_<hhmmss>.cpp`), `d4x_state1_225904.cpp`, and the four sources that were written once, as taken from the transcript; `SHA256SUMS`.
- `extract_states.py`, `extract_states.out`, `h_local.txt`, `h_space.txt`; `list_writes.py`, `list_writes.out`; `list_commands.py`, `list_commands.out`; `find_marks.py`, `find_marks.out` (16.2, 16.4, 16.6).
- `state_binaries.sh`, `state_binaries.out`; `state_sections.sh`, `state_sections.out` (16.3).
- `rerun_states.sh`, `rerun_states.out`, `rerun_logs/` (the terminal output of every run of the rerun and the compiler messages); `cmp_terminal.py`, `cmp_terminal.out`; `pub_state2config.sh`, `pub_state2config.out` and its log (16.5). The leaf and orbit files of the rerun are not in the zip: they are byte-identical to the 19 files in `old/` of `solvers/c1-d4search-rerun.zip`.
- `v2cmp.py`, `v2cmp.out` (16.7).
