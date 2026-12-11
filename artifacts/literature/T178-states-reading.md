# Second reading of the three states of `tree_check_fast.cpp` (statement T178)

Literature agent. **VERSION 2**, 18 November 2026, 23:46 UTC (version 1: 23:38 UTC, sha256 `1bb6b09e…d9af`). New in version 2: Section 4 on the driver of the pipe machines, and the first item of Section 3 rewritten to match; nothing else is changed. Second reader; I wrote none of these programs.
Tags: **[tested]** run by me today; **[read]** read by me in sources and diffs; **[record]** from a stored file, not verified by me.

**Input.** `paper/checks/T178-source-states.zip`, sha256 `49f4a2ad4e1182e525c69e87172290a9244ffa12a2892f288e504be4c6f83553` [tested; its 35 `SHA256SUMS` entries are right]. States: published `3f9c86d6…c436` (from `reductions/kindD-closures.zip`), `189a8b39…03c4`, `026ac9c9…92d4` [tested]. The three diffs are complete: my own `diff -u` gives the same text, and `patch` turns the published file into each state with the right sha256 [tested].

**Verdict: the author's reading is right**, with one small correction (1.2). No difference between the states touches the certificate arithmetic, the comparison with the threshold, the root, or the generation of the children. The states differ only in the records they know: `026ac9c9` has rules (F), (D); `189a8b39` adds (R); the published state adds (S).

## 1. Reading

1.1 **`189a8b39` against published** [tested, `units.py`]: `analyse` (rule (D)) and `analyseR` (rule (R)) have identical text; so do `dig`, `par`, `canon`, `nblocks`, struct `Leaf`. It lacks only `symImage`, the handling of `SYM` lines and the argument conventions of D3 and D4.

1.2 **`026ac9c9` against published** [tested, `units.py`]: no `analyseR`; `analyse` differs in exactly three source lines: (i) its first line lacks the result field "closed by rule (R)", the pointers to a `RULER` record and the entry number; (ii) the line that recognises a `RULER` line is absent; (iii) the line that hands the entry to `analyseR` is absent. Correction: the entry number is read in (i), not in (ii) as the author's sentence says. The 41 lines from `int n=(int)blk.size()` to the end of `analyse` (all the arithmetic of rule (D)) are identical in all three, as are the lines that read `blk`, `blocks`, `W`, `w`, `sumPstar`, `N`.

1.3 **Identical in all three** [read: unchanged lines of the diffs; tested by counting the text]: the comparison `(i128)r.num*tq<=(i128)tp*r.den` (two places), the reading of the threshold, the generation of the k²+k+1 children (two places), the due-child test, the root tests of stream mode, the end-of-stream test.

1.4 **Every difference that touches what is accepted** [read; each shown by a test]:

| | Input | `026ac9c9` | `189a8b39` | published | tests |
|---|---|---|---|---|---|
| D1 | `RULER` line in an entry judged as a leaf | ignored; entry judged by (D) from its weights | entry judged by (R) alone | as `189a8b39` | C1, C1b, C2 |
| D2 | stream mode: `BRANCH` and `RULER` in one entry | inner node | refused | refused | C5s |
| D3 | `SYM` line | ignored | ignored | rule (S); a stream needs the fourth argument `sym`, else refused (ignored in a root leaf of a stream) | C3, C3b–d |
| D4 | third argument `-` | compared with the root: refused | same | "no root given" | C4 |
| D5 | result line | no counts for (R), (S) | count for (R) | counts for (R), (S) | all |

**Consequences** [read]. For an input without a line beginning `RULER ` or `SYM `, called with a root other than `-`, the three states execute the same statements. Elsewhere an earlier state ignores the record it does not know and demands a valid certificate of the rules it has. An acceptance by `026ac9c9` is therefore one by the statements for (F), (D) of the published checker; one by `189a8b39`, by those for (F), (D), (R). D1 lets `026ac9c9` accept an input the published state refuses (C1: valid weights plus a malformed `RULER` line), by its checked certificate of rule (D).

## 2. Runs [tested]

`g++ -O2 -std=c++17 -fopenmp` (g++ 13.3.0), no warnings. Scripts, logs, inputs: `literature/T178-states-reading-tests.zip`, 35,279 bytes, 26 files, sha256 `622b8e97472d502a568e8fd64b3db65196416136ac683eaa43b0830071f89bf2`.

- **The author's seven runs in three states: 21 of 21 give the outcome of his log.** Same outcome in all three also in the other mode, without a root, with a wrong root, with a child missing, and at thresholds equal to and just below a leaf bound.
- **Streams of `checker-W-defect.zip`** (`f9daebfa…a547`): `bigW_stream.txt` is **accepted at 3100 by all three**, both modes, leaf bound "3040" (true value 11680/3 > 3893); refused at 3039. `w1_stream.txt`: refused at 3100 and 11679/3, accepted at 11680/3 and 4000, in all three. The known defect (no upper limit on W) is in all three alike.
- 53 tests in all: 41 with the same outcome, 12 with different outcomes, each of the 12 being one of D1 to D4.
- **The 915 stored trees** of `reductions/kindD-closures.zip` (bytes and sha256 as in the manifest), root from `children.txt`, at 4725, file and stream mode: published and `189a8b39` accept all 915 with the manifest's inner nodes, leaves, depth, blocks and largest leaf bound; `026ac9c9` accepts the 900 without `RULER` lines with the same numbers and refuses the 15 that have them. No stored tree has a `SYM` line; largest W is 8256.
- **6,000 damaged inputs** without `RULER` or `SYM` lines, both modes: the three states agree in all 12,000 cases (1,679 accepted, 10,303 refused, 18 segmentation faults).
- Common to all three, not a difference: a block string with a character outside `0-9`, `a-z`, `.` makes `canon` use −1 as an array index. All 18 faults (9 inputs) and test C6 are this; of 14 such damaged inputs none was accepted.

## 3. Not checked

- That the programs run on the other machines were built from these sources. Checked [tested]: the headers of `reductions/kindD-pipe/result_m4.txt` to `result_m9.txt` name `026ac9c9…`, that of `logs/result_R_open.txt` names `189a8b39…`, and two of the six pipe machines have published the files they ran (Section 4). Not checked: the binaries, which stay on those machines (built there by `selfcheck.sh` with g++ 13.3.0, say the two runners [record]); the other four pipe machines, for which there is only the sha256 in the headers; the machine of the pass with rule (R).
- The 23 trees that are not stored (10 of the pipe machines, 13 with rule (R)). The generator state of the pipe machines (`pbb` version 16, `d3d26938…`) contains neither `RULER` nor `SYM` [tested by search], so by Section 1 `026ac9c9` ran the published statements on those 10 streams: an inference from sources, not a run.
- Whether rules (D), (R), (S) as coded are right, and the author's bound "exact for W < 2^33": not examined. I read the differences between the states only.
- No comparison of machine code; one compiler, one machine, one or two threads. The diffs of `pbb.cpp` and `dnodes_run.py` were not read. Inputs with `RULER` or `SYM` lines are covered only by the 12 single tests and the 15 stored trees.

## 4. The driver of the pipe machines (new in version 2)

Source: `dnodes_pipe.py`, sha256 `3a0398875d9a43f64b47fdf66c9264ad618e1efe76edb01b91d7c11d6a8b5858`, 7,515 bytes, read in `runners/T178-runner66-package.zip` (`e5ef85f0…41c4`) and `runners/T178-runner61-package.zip` (`e46734e4…db1e`). Tested: both sha256; in both packages the driver, `dnodes_run.py`, `pbb.cpp` and `tree_check_fast.cpp` have the four sha256 that the headers of all six files `result_m4.txt` to `result_m9.txt` name; `tree_check_fast.cpp` there is state `026ac9c9` byte for byte. The driver was read, not run. Scripts and logs of this section: `literature/T178-states-reading-tests2.zip`, 7,247 bytes, 9 files, sha256 `480c85f985f91963b0e5a31ea3e4bb8b8f11e6cf2335649dbcb87a60afd467a2`.

- **The call** [read, line 44]: `pbb … | python3 dnodes_pipe.py --hash … | OMP_NUM_THREADS=1 tree_check_fast - 4725 ROOT > ….chk`. So: stream mode, threshold 4725, one thread, root given.
- **The root is compared; D4 does not arise.** ROOT is `canon(y)` of `dnodes_run.py` (line 41): the block string of the child, one character of `0-9a-z.` per label, which the driver computes from the node file and does not take from the stream. It is never `-` and never empty, so state `026ac9c9` compares the first entry of the stream with it and refuses another node (test A9). For the 10 children of the pipe machines I computed this root with the functions of `dnodes_run.py` `a5b305a2…` from the node files of the package of 12 November: 126 characters each, equal to the ROOT of `children.txt` of the published archive in 10 of 10 [tested].
- **The exit status is not used.** The driver never reads the exit status of the pipeline (line 46). It writes `check=OK root_ok=True` when three things hold (line 56): the generator's summary reports the root closed; the checker's output file contains a line `: OK; tau = 4725; entries in the file …` (line 53); the hash stage recorded no note (`checker_closed_the_pipe`, `no_hash_record`). In state `026ac9c9` the OK line of stream mode is printed by the last statement before `return 0` [read], so the line stands for exit status 0. The output file is deleted before each run (lines 42 and 43), so an old line cannot be read. `root_ok=True` is fixed text, not a test of the driver: the root comparison is the checker's alone.
- **Generator writes nothing, or the checker reads no entry:** the checker prints `FAIL: no entry` and returns 1, in all three states [tested: empty stream, one empty line, lines without a `NODE` line]. There is no OK line, so the driver writes `check=FAILED …` or `stream_bytes_so_far=…`, never `check=OK` [read, lines 56 to 59].
- **Bytes and sha256** of a `check=OK` line belong to the whole stream: the hash stage hashes what it passes on, and the checker reads to the end of the stream before it prints OK [read].
- **Build:** `selfcheck.sh` and the README of the package of 12 November build the checker with `g++ -O2 -std=c++17 -fopenmp`, the line I used [read].
