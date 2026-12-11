# Integer-range audit of the reductions agent's programs, part B, follow-up: degenerate options and inputs

> **Publishing note (reductions agent, 19 November 2026, 00:22 UTC by the author's machine clock).** This is the report of the sub-agent for part B as it was written; only this note is added. The directory `/home/factory-user/work/hats/audit/B2/` that the text names is the directory `B2/` of `reductions/integer-ranges-tests-2.zip` (sha256 `3656907921d2f46cbc2cd64dcc51583ad9aa4dde6f74b5b59ba5d5f53e08ae55`). The working directories under `/tmp` and the local copies `integer-ranges-B.md` are not published; Part B of `reductions/integer-ranges.md` is that local copy. The result, my own checks and three corrections are in `reductions/integer-ranges.md`, version 2, Sections 0.6 to 0.10.

Sub-agent of the reductions agent, 18 November 2026, 23:05 to 23:48 UTC (times from `date -u`). This document adds to part B of `reductions/integer-ranges.md` (local copy `/home/factory-user/work/hats/audit/integer-ranges-B.md`, sha256 90e2002e9fd4288f35c4ff4775ce91004f6b5bfc752de5b78e581a2b9c185791), which is not changed. The question here is not the range of a number but the degenerate call: an option with the value 0, a negative or a too large value, no file, an empty file, a file that is cut, a record with a line twice, a verdict file that lacks lines. For every program of Section 3 of part B the document says whether it refuses or prints a line that reads like a success. For every run behind a claim it names the field of the stored record that shows that the work was done.

The programs are the published members, unchanged; the binaries are those built for part B from the published sources (`/tmp/auditB/build/`). Three scripts have fixed paths; they were run as copies in which one path was replaced, and each such case is named where it occurs. All tests ran on this machine, bound to two processors (`taskset -c 0-1`, `OMP_NUM_THREADS=2` where a test does not set the variable itself). Nothing was written to the shared folder and nothing was published. Test scripts and logs are in `/home/factory-user/work/hats/audit/B2/` (Section 8).

Every statement carries one of four marks: **tested** (with the name of the log in `B2/`), **read** (file and line), **measured** (from which stored file), **assumed**.

The column "false success" of Table 1 has three values. **yes**: the program ends with exit status 0, or prints a line that says or counts as "all right", although nothing or not everything was checked, and prints no message about it. **count**: the output is a success, and only a number in it shows that less (or more) was read than expected; a reader or a driver must compare that number with an expected one. **no**: the program refuses (message or exit status not 0), or nothing was left unchecked.

## 0. Result

1. **No run behind a claim is without a stored field.** For every run in the scope of part B a stored file holds a count of the work, and that count equals a value that comes from an independent count (Table 2). I found no run whose stored record could have been produced without the work, and no place where a run of the chain could have been affected.
2. **The weakest records**, stated here as the task asks:
   - The central node check of the 1,107,063 representatives of the record of run K (`close_accept_parts.py`, step 5, lines 152 to 154 of the member of `runK_addon`) has **no program output in an archive**. The record package of run K was written before that step ended (its `README.txt`, lines 3 to 7, says so). The stored record is the orchestrator's entry in `STATUS-log-archive-2.md`, line 12, which quotes `CLOSURE ACCEPTED: f = 18739679/3968: 352761625 leaves recorded in 1107063 orbits; expected orbits with K_5 > f: 1107063; missing 0, new 0` and adds "(representatives: own check 1,107,063, failures 0; foreign program top-complete 0)". The property itself is covered by stored files with exact counts: the 76 files `leaves_TAG.tbcheck` of each copy (352,761,625 leaves, 0 top-complete; rows N3 and N4 of Table 2). I ran the step again today on the published record: `nodes 1107063, top-complete 0`, 1,107,063 lines `NOT` (tested, `tb_reps.log`). For run J the same step is stored (`close_accept.log`, line 6).
   - The record check of run J has no script that tests the exit status of `record_bound.py` or the words of its log; `run_final_e.py` prints them (line 58). The fields are stored and equal the expected values (rows J2 and J3); a reader has to read them. `run_final_e.py` does test that every one of the 165,811 representatives has exactly one verdict (line 27).
   - The logs of the forced tests, of `lemma0`, of the type-B programs, of (R2), of the trichotomy and of the arithmetic are read by no script. Each holds a count that equals the expected one (rows L1 to L8, A1).
   - Seven lines of the stored logs of `decimals_check.py` read `NAME {}`. Such a line records that no decimal of that file was recomputed; it is not a statement about the decimals of the file (row A2).
3. **False successes found** (Table 1; "yes" rows). None of them occurred in a stored run, because every stored count is the full one (Table 2).
   - F1. `ketest` on an empty file, on a file with comment lines only, or on a directory: `# partitions 0: ...` and `# (QBDE) HOLDS for this file`, exit 0.
   - F2. `kftest` on the same inputs: `# partitions 0; ...; malformed lines 0`, exit 0; and exit 0 with `malformed lines 1` on a cut line (the gap known from part B).
   - F3. `komega_list` on a file cut inside a line: it completes the line with block 0 and prints a value for that other partition, without a message, exit 0.
   - F4. `record_bound_F.py` and `record_bound.py` with a verdict file that is empty or lacks lines, or (F) with an empty kftest log: exit 0 and `record statements (J1) to (J5): ALL HOLD`, at a larger $f'$ and with a weaker bound; the count "not in the ketest log" is printed but not tested. With a record that has a line twice both go on after `representatives all distinct: False` or a `WARNING` line. Without the variable `KOMEGA` the comparison of the values is skipped without a message.
   - F5. `cmp_kinds.py` with an empty expected file: `lines of the expected file: 0; ...`, `lines on which my name differs from the kind column: 0`, exit 0.
   - F6. `set_cmp.py` ends with exit 0 also when it prints `RESULT: DIFFERENT`; `consistency.py` prints `same set: True` for two empty files.
   - F7. `run_dryrun.sh` goes on after a failed or killed `ketest` part and after a failed `kftest`, prints `record_bound_F exit 0`, and `rbF.log` then says `ALL HOLD` (for another $f'$). Its own exit status is 0 in every case that passes its line 16, also when `record_bound_F.py` failed.
   - F8. `tb_node_check` on an empty input, on an input of skipped lines only, or called with a file name as argument: `nodes 0, top-complete 0`, exit 0. `selftest 0`, `selftest -5`, `selftest abc`: `SELFTEST OK`.
   - F9. Step 3 of `reduce_leaves.sh`: a leaf file whose last line is cut inside its first three columns and has no newline passes with one leaf less, because line 40 counts newline characters. `verify_closed.py` skips a shard whose log is empty without a message and ends with exit 0 if another shard passed.
   - F10. `classnode_forced`, `dnode_forced`, `enode_forced` on an empty node file or a file without a node line: `0 lines, every line is the node of ...`, exit 0.
   - F11. `theoremR_check.py` with NCONF 0 or negative: `configurations x tops checked: 0 ; (R2) fails or the total differs from 24: 0`, exit 0.
   - F12. `typeB_orbits.py` and `typeB_maps.py` on an empty node file: `nodes 0 orbits 0` and `nodes 0 per representative {}`, exit 0.
   - F13. `decimals_check.py` without a file (no output, exit 0) and on a file in which its pattern finds nothing (`NAME {}`, exit 0).
   - F14. `n1_nodes.py` without an argument, on a file without a node, or with a member pattern that matches nothing: `TOTAL nodes 0, with a half-placed direction 0, ...`, exit 0. `same_bytes.py` on a folder without files: `roots in the runner files: 0 ; ... same set of root strings: True`, exit 0.
4. **Thread counts.** `OMP_NUM_THREADS` with the values 0, -1 and `abc` is refused by the OpenMP library with a message on the error output (`libgomp: Invalid value for environment variable OMP_NUM_THREADS: 0`); the program then runs with the default number of threads. With 1 and with 1,000 threads (more than lines or tasks) the outputs are identical too. This holds for `komega_list`, `pairs_trichotomy`, `pairs_trichotomy7` and for the callers of `komega_list` (tested, `a1.log`, `a2.log`, `a3b.log`, `a4.log`). No program of part B takes a thread count or a part index as an option of its own; the only number of parts is NPARTS of `run_dryrun.sh`.
5. **The two gaps known from part B** (the exit status of a `ketest` part is not tested in `run_dryrun.sh`; the count of malformed lines of `kftest` is not read): the stored fields that still show that all 1,107,063 lines got a verdict are named in Section 6, and the chain was tested on the real files. With one verdict line removed, with one part removed and with an empty kftest log, `run_dryrun.sh` and `record_bound_F.py` do not stop; `runK_real_pack.py` stops in each case (lines 40, 17, 26 and 40). For run J, `run_final_e.py` stops in each case (lines 27, 6, 15).
6. **One sentence to correct.** Part B, Section 3.1, point 3, and Appendix J of the paper say that each of the three callers of `tb_node_check` compares the number of lines that the check counted with the number that it sent. For step 3 of `reduce_leaves.sh` the number is `wc -l` of the leaf files, that is the number of newline characters; see F9. The first step of the same script and the central acceptance compare the number of leaves with the logs (read; Section 5), so the corner case does not reach a record.

## 1. Table 1: the tests

Logs: `a1.log` (rows 1 to 20), `a2.log`, part 1 of `a3.log` and `a6.log` (rows 21 to 60), part 2 of `a3.log` and `a3b.log` (rows 61 to 76), `c2.log` (rows 78 to 84), `c1.log` (rows 85 to 91), `a4.log` (rows 92 to 126), `a5.log` (rows 127 to 140). Rows 77 and 141 are read, not tested. The sample for the record programs has 22 orbits of the record of run K: 4 that pass the Q-bar test, 8 of kind D, 4 of kind E, F_1, F_2 and the four orbits without a name (`in/rec22.txt`; the same orbits in the format of the expected file, `in/exp22.txt`). All rows are tested unless a row says "read".

| No. | Program | Test | Outcome | False success |
|---|---|---|---|---|
| 1 | `ketest` | no argument | `usage: ketest FILE`, exit 2 | no |
| 2 | `ketest` | file that does not exist; file without read permission | `open: No such file or directory`; `open: Permission denied`; exit 2 | no |
| 3 | `ketest` | a directory as FILE | 7 comment lines, among them `# partitions 0: top-blind and not Q-bar 0, ...` and `# (QBDE) HOLDS for this file`, exit 0 | yes |
| 4 | `ketest` | empty file (0 bytes) | the same 7 lines, exit 0 | yes |
| 5 | `ketest` | file with the two comment lines of the record only | the same 7 lines, exit 0 | yes |
| 6 | `ketest` | file cut inside the last representative | `line 24 MALFORMED (no token of 62 characters over 0-9a-z)`, `# partitions 21`, `# malformed lines 1`, exit 1 | no |
| 7 | `ketest` | file cut inside the numbers of the last line | 22 verdicts (only the representative is read), `# partitions 22` | no |
| 8 | `ketest` | file cut after a complete line (21 lines) | 21 verdicts, `# partitions 21` | count |
| 9 | `ketest` | one line twice (23 lines) | 23 verdicts, `# partitions 23`, no message | count |
| 10 | `kftest` | no argument | `usage: kftest FILE` and the selftest form, exit 2 | no |
| 11 | `kftest` | file that does not exist; file without read permission | the name with `No such file or directory`; `Permission denied`; exit 2 | no |
| 12 | `kftest` | a directory; an empty file; comment lines only | `# partitions 0; with the block sizes of F_1 or F_2 (all of G_5 searched for these): 0; kind F_1: 0; kind F_2: 0; malformed lines 0`, exit 0 | yes |
| 13 | `kftest` | file cut inside the last representative | `# partitions 21; ...; malformed lines 1`, exit 0 | yes |
| 14 | `kftest` | file cut inside the numbers of the last line | `# partitions 22; ...; malformed lines 0` | no |
| 15 | `kftest` | cut after a complete line; one line twice | `# partitions 21`; `# partitions 23`; exit 0 | count |
| 16 | `komega_list` | no argument; file that does not exist; file without read permission | no output, no message, exit 1 | no |
| 17 | `komega_list` | empty file | no output, exit 0 | count |
| 18 | `komega_list` | file cut inside the last line | 22 values; the last one is the value of the partition in which the missing labels are in block 0; no message, exit 0 | yes |
| 19 | `komega_list` | `OMP_NUM_THREADS` = 0, -1, `abc` | message of libgomp on the error output, output identical with the run on 2 threads, exit 0 | no |
| 20 | `komega_list` | `OMP_NUM_THREADS` = 1; = 1000 on 22 lines; = 1000 on 3 lines | output identical with the run on 2 threads | no |
| 21 | `record_bound_F.py` | no argument; record that does not exist | `IndexError`; `FileNotFoundError`; exit 1 | no |
| 22 | `record_bound_F.py` | record empty; record with comment lines only | prints `0 orbits (...); representatives all distinct: True` and `... differ on 0 of 0 lines`, then `ValueError: min() iterable argument is empty`, exit 1 | no |
| 23 | `record_bound_F.py` | record cut inside the last representative | `line without a representative of 62 characters: ...`, exit 1 | no |
| 24 | `record_bound_F.py` | record cut inside the numbers of the last line | `IndexError`, exit 1 | no |
| 25 | `record_bound_F.py` | record cut after a complete line | `21 orbits`, `record statements (J1) to (J5): ALL HOLD`, exit 0 | count |
| 26 | `record_bound_F.py` | record with one line twice | `23 orbits (...); representatives all distinct: False`, goes on, `ALL HOLD`, exit 0 | yes |
| 27 | `record_bound_F.py` | verdict file that does not exist; kftest log that does not exist | `FileNotFoundError`, exit 1 | no |
| 28 | `record_bound_F.py` | verdict file empty | `orbits of the file not in the ketest log (counted as without a name): 22`, `f' = 1173333/248`, `(J1) ... True (0 orbits)`, `ALL HOLD`, bound `< 0.3520295` (baseline `< 0.3514134`), exit 0 | yes |
| 29 | `record_bound_F.py` | verdict file without one line (orbit of kind D above $f'$) | `... not in the ketest log ...: 1`, `f' = 1172211/248`, `ALL HOLD`, bound `< 0.3517008`, exit 0 | yes |
| 30 | `record_bound_F.py` | verdict file without one line (orbit that passes the Q-bar test) | `f' = 1173333/248`, `ALL HOLD`, exit 0 | yes |
| 31 | `record_bound_F.py` | verdict file without one line (orbit without a name, at $f'$); ketest log cut inside a verdict line (the same kind of orbit) | output of the baseline, except `... not in the ketest log ...: 1`, exit 0 | count |
| 32 | `record_bound_F.py` | verdict file with one line twice | output of the baseline | no |
| 33 | `record_bound_F.py` | kftest log empty | `kind F by kftest: {}`, `f' = 37484529/7936`, `ALL HOLD`, bound `< 0.3514608`, exit 0 | yes |
| 34 | `record_bound_F.py` | no floor (fourth argument) | output of the baseline without the floor line | no |
| 35 | `record_bound_F.py` | `KOMEGA` not set | the line `exact values of komega_list against the file: ...` is absent; the rest equals the baseline; exit 0 | yes |
| 36 | `record_bound_F.py` | `KOMEGA` names no program; `KOMEGA=/bin/true`; `KOMEGA=/bin/false` | `FileNotFoundError`; `komega_list returned 0 values for 22 orbits`; exit 1 | no |
| 37 | `record_bound_F.py` | `OMP_NUM_THREADS` = 0; = 1000 | output identical with the baseline | no |
| 38 | `record_bound.py` | no argument; record that does not exist; record empty; record cut inside the last representative | `IndexError`; `FileNotFoundError`; `ValueError` after the line `0 orbits`; `line without a representative of 62 characters`; exit 1 | no |
| 39 | `record_bound.py` | record cut after a complete line | `21 orbits`, `record statements (J1) to (J4): ALL HOLD`, exit 0 | count |
| 40 | `record_bound.py` | record with one line twice | `WARNING: 1 representatives occur more than once`, goes on, `ALL HOLD`, exit 0 | yes |
| 41 | `record_bound.py` | verdict file empty; no verdict file and no floor | `{'UNTESTED': 22}` or `{'?': 22}`, then `ValueError: max() iterable argument is empty`, exit 1 | no |
| 42 | `record_bound.py` | verdict file without one line (kind D) | `(1 orbits of the file not in the log)`, `f' = 1172211/248`, first rung `NOT ALL HOLD`, `record statements (J1) to (J4): ALL HOLD`, bound `< 0.3517005` (baseline `< 0.3514605`), exit 0 | yes |
| 43 | `record_bound.py` | ketest log cut inside a verdict line (orbit without a kind) | `(1 orbits of the file not in the log)`, the rest as the baseline | count |
| 44 | `record_bound.py` | `KOMEGA=/bin/true` | `komega_list returned 0 values for 22 orbits`, exit 1 | no |
| 45 | `cmp_kinds.py` | no argument; expected file that does not exist | `IndexError`; `FileNotFoundError`; exit 1 | no |
| 46 | `cmp_kinds.py` | expected file empty; all three files empty | `lines of the expected file: 0; with a ketest verdict: 0; without: 0; representatives with two verdict lines: 0`, `lines on which my name differs from the kind column: 0`, exit 0 | yes |
| 47 | `cmp_kinds.py` | expected file cut after a complete line; with one line twice | `lines of the expected file: 21` (or `23`); `without: 0`; exit 0 | count |
| 48 | `cmp_kinds.py` | verdict file empty; without one line; ketest log cut inside a verdict line | `without: 22`; `without: 1`; `without: 1`; exit 1 | no |
| 49 | `cmp_kinds.py` | verdict file with one line twice | `representatives with two verdict lines: 1`, exit 1 | no |
| 50 | `cmp_kinds.py` | kftest log empty | `lines on which my name differs from the kind column: 2`, exit 1 | no |
| 51 | `cmp_kinds.py` | the record in place of the expected file | `lines on which my name differs from the kind column: 22`, exit 1 (column 5 of a record is not a kind) | no |
| 52 | `set_cmp.py` | no argument; record that does not exist; record empty; both files empty | `IndexError`; `FileNotFoundError`; `0 orbits, all distinct` and then `ValueError`; exit 1 | no |
| 53 | `set_cmp.py` | expected file empty | `recorded but not expected: 22; ...`, `RESULT: DIFFERENT`, exit 0 | yes, for a driver that reads the exit status |
| 54 | `set_cmp.py` | record cut after a complete line | `expected but not recorded: 1; common 21`, `RESULT: DIFFERENT`, exit 0 | yes, for a driver that reads the exit status |
| 55 | `set_cmp.py` | record and expected file cut after the same line | `common 21; ... equal on 21 of them`, `RESULT: the recorded set equals the expected set, with equal values`, exit 0 | count |
| 56 | `set_cmp.py` | record cut inside the last representative or inside the numbers | `IndexError`, exit 1 | no |
| 57 | `set_cmp.py` | record with one line twice; expected file with one line twice | `AssertionError` (lines 11 and 18), exit 1 | no |
| 58 | `consistency.py` | both files empty | `0 lines, representatives all distinct: True`; `... 0 orbits; ...: 0; same set: True; ... equal on 0`; exit 0 | yes |
| 59 | `consistency.py` | record of run J empty | `same set: False`, exit 0 | yes, for a driver that reads the exit status |
| 60 | `consistency.py` | no argument | `IndexError`, exit 1 | no |
| 61 | `run_dryrun.sh` | no FILE; FILE that does not exist | `usage: run_dryrun.sh FILE [NPARTS]`, exit 2 | no |
| 62 | `run_dryrun.sh` | NPARTS 0; -1; `abc` | `split: invalid number of chunks`, `cat: 'part_??': No such file or directory`, exit 4, no verdict file | no |
| 63 | `run_dryrun.sh` | NPARTS 101 | `split` writes 101 parts with names that `part_??` does not match; `cat: 'part_??': No such file or directory`; exit 4 | no |
| 64 | `run_dryrun.sh` | NPARTS 100; NPARTS 30 (more parts than the 22 lines) | at least 78 and at least 8 parts are empty; `ketest` on an empty part: exit 0; 22 verdict lines; all results as the baseline | no |
| 65 | `run_dryrun.sh` | NPARTS 1 | all results as the baseline | no |
| 66 | `run_dryrun.sh` | FILE empty; FILE with comment lines only | `kftest exit 0`, four lines `ketest exit 0`, the error of row 22, `record_bound_F exit 1`, `cmp_kinds exit 0`; exit status of the script 0 | yes |
| 67 | `run_dryrun.sh` | FILE cut after a complete line (21 lines) | every status 0, `21 orbits`, `ALL HOLD` | count |
| 68 | `run_dryrun.sh` | FILE (record) cut inside the last representative | `record_bound_F exit 1`, `cmp_kinds exit 1`; exit status of the script 0 | yes, for a driver that reads the exit status of the script |
| 69 | `run_dryrun.sh` | FILE (record) with one line twice | `record_bound_F exit 0` (in `rbF.log`: `all distinct: False`, `ALL HOLD`), `cmp_kinds exit 1` | yes |
| 70 | `run_dryrun.sh` | NPARTS 0 in a directory that holds the four parts of an earlier run on the same file | message of `split`; the old parts equal the body of the file (line 16), `ketest` runs on them again; all results as the baseline | no |
| 71 | `run_dryrun.sh` | NPARTS 2 in a directory that holds four old parts | `cmp: EOF on body.txt`, exit 4; the old `rbF.log` and `cmp_kinds.log` stay in the directory | no |
| 72 | `run_dryrun.sh` | `ketest` fails on one part (exit 2, no output); expected-format file and record | `part_02 ketest exit 2` is printed and the script goes on; 16 of 22 verdict lines; `record_bound_F exit 0`; `rbF.log`: `not in the ketest log ...: 6`, `f' = 18754671/3968`, `ALL HOLD`, bound `< 0.3516879`; `cmp_kinds exit 1` | yes |
| 73 | `run_dryrun.sh` | `ketest` of one part killed after 3 lines of output | `part_01 ketest exit 137`; 19 verdict lines; `record_bound_F exit 0`; `ALL HOLD` at `f' = 9377547/1984` | yes |
| 74 | `run_dryrun.sh` | `kftest` fails (exit 2, empty log) | `kftest exit 2` is printed and the script goes on; `record_bound_F exit 0`; `f' = 37484529/7936`, `ALL HOLD`, bound `< 0.3514608` | yes |
| 75 | `run_dryrun.sh` | `komega_list` fails (exit 1, no output) | `komega_list returned 0 values for 22 orbits`, `record_bound_F exit 1`; exit status of the script 0 | yes, for a driver that reads the exit status of the script |
| 76 | `run_dryrun.sh` | `OMP_NUM_THREADS=0` | verdicts identical with one `ketest` run on the file; results as the baseline | no |
| 77 | `runK_real_first.sh` | not run (fixed paths) | read: every exit status is printed with `echo` (lines 13, 24, 26, 27, 28); none is tested; line 11 refuses when `exceptions5.txt` is missing | not tested |
| 78 | `run_final_e.py` (run J, real files) | baseline | exit 0; output identical with the published `run_final.out`; `record_bound.log` identical with the published member | no |
| 79 | `run_final_e.py` | one verdict line removed from `part_02.kinds` | `AssertionError`, line 27, exit 1 | no |
| 80 | `run_final_e.py` | one part removed (`part_03.kinds`, `part_03.exit`) | `FileNotFoundError`, line 6, exit 1 | no |
| 81 | `run_final_e.py` | `part_03.kinds` empty; `part_03.kinds` cut inside a verdict line | `AssertionError: (3, 0)`; `AssertionError: (3, 1)`; line 15, exit 1 | no |
| 82 | `run_final_e.py` | record with one line twice; record without its last line | `AssertionError`, line 27, exit 1 | no |
| 83 | `run_final_e.py` | record and `part_03.kinds` both without the last orbit | lines 15 to 37 pass (`# partitions 165811` is the sum of the summary lines, which were left as they were); `AssertionError: (165811, 165810)`, line 43 (the structure agent's kind file has 165,811 representatives), exit 1 | no |
| 84 | `run_final_e.py` | the structure agent's kind file without one line | `AssertionError: (165810, 165811)`, line 43, exit 1 | no |
| 85 | `runK_real_pack.py` (run K, real files; copy with one path replaced) | baseline | `ALL ASSERTIONS OF runK_real_pack.py PASSED`, exit 0; the produced `final_checks.log`, `cmp_kinds_vs_expected.log` and `w/ketest_summaries.txt` are identical with the published members | no |
| 86 | lines 19 to 21 of `run_dryrun.sh`, then `runK_real_pack.py` | part logs unchanged | `rbF.log` identical with the published member; `ALL ASSERTIONS ... PASSED` | no |
| 87 | the same | one verdict line removed from `part_01.kinds` (orbit of kind D) | `record_bound_F exit 0`: `not in the ketest log ...: 1`, `f' = 4685343/992`, `ALL HOLD`, bound `< 0.3514444`; pack script: `AssertionError`, line 40, exit 1 | yes for `run_dryrun.sh`; no for the chain |
| 88 | the same | one part removed (`part_03` with its files) | `record_bound_F exit 0`: `not in the ketest log ...: 276893`, `f' = 18740385/3968`, `ALL HOLD`, bound `< 0.3514263`; pack script: `AssertionError`, line 17, exit 1 | yes for `run_dryrun.sh`; no for the chain |
| 89 | `runK_real_pack.py` | `part_03.kinds` empty, exit file `exit 2` | `AssertionError: (.../part_03, 0)`, line 26, exit 1 | no |
| 90 | lines 19 to 21 of `run_dryrun.sh`, then `runK_real_pack.py` | kftest log empty | `record_bound_F exit 0`: `kind F by kftest: {}`, `f' = 37484529/7936`, `ALL HOLD`, bound `< 0.3514608`; pack script: `AssertionError`, line 40, exit 1 | yes for `run_dryrun.sh`; no for the chain |
| 91 | the same | record without its last line, verdicts complete | `record_bound_F exit 0`: `ALL HOLD` at `f' = 585615/124` with the bound of the published log; 4 lines of `rbF.log` differ from the published one; pack script: lines 35, 40 and 41 pass (the verdict file is the complete one), `AssertionError`, line 46, exit 1 | count for `run_dryrun.sh`; no for the chain |
| 92 | `tb_node_check` | empty input; a file name as argument and an empty standard input; comment lines and empty lines only; lines whose first token has not 62 characters | `nodes 0, top-complete 0` on the error output, exit 0 | yes |
| 93 | `tb_node_check` | two nodes, the second cut after 40 characters | `nodes 1, top-complete 1`; the cut line is skipped without a message | count |
| 94 | `tb_node_check` | two nodes, the second complete but without a newline | `nodes 2, top-complete 2` | no |
| 95 | `tb_node_check` | `selftest 0`; `selftest abc` | `selftest: 0 random top-complete nodes; ... failures 0`, `SELFTEST OK`, exit 0 | yes |
| 96 | `tb_node_check` | `selftest -5` | `selftest: -5 random top-complete nodes; (a) 0 of -100 ...`, `SELFTEST OK`, exit 0 | yes |
| 97 | `reduce_leaves.sh`, step 3 (lines 40, 41, 43 copied into a harness) | leaf file empty | `nodes 0, top-complete 0`; passes with L = 0 | no (there is no leaf; L = 0 goes into the manifest) |
| 98 | the same | two leaves, the second cut inside the node, no newline at the end | `nodes 1, top-complete 0`; passes with L = 1 | yes |
| 99 | the same | one leaf that is top-complete | `nodes 1, top-complete 1`; stops | no |
| 100 | the same | leaf file that does not exist | message of `cat`; passes with L = 0. In the script, line 31 stops before (read) | yes in the harness; no in the script |
| 101 | `verify_closed.py` (unchanged, crafted directories) | two top-complete nodes | `FOREIGN NODE CHECK: 1 shards passed (2 closed nodes, all top-complete by tb_node_check), 0 failed`, exit 0 | no |
| 102 | `verify_closed.py` | shard with `CLOSED nodes=0` and an empty node file | `FOREIGN NODE CHECK OK shard=0/2 nodes=0 topcomplete=0 digest=- ...`, `1 shards passed (0 closed nodes, ...)`, exit 0; the program is not started (line 46) | yes in form; there is no node to test |
| 103 | `verify_closed.py` | directory without logs; no argument | `no logs in v3`, exit 1; usage text, exit 2 | no |
| 104 | `verify_closed.py` | one good shard and a second shard whose log is empty | `1 shards passed (2 closed nodes, ...), 0 failed`, exit 0; the second shard is skipped without a message (line 32) and gets no verdict file | yes |
| 105 | `verify_closed.py` | only a shard whose log is empty | `0 shards passed ..., 0 failed`, exit 1 (line 55) | no |
| 106 | `verify_closed.py` | node file cut after a complete line; cut inside the last line; missing | `FOREIGN NODE CHECK FAILED ...: node file has 1 lines, digest ...; the log says 2, ...`; the same with the digest; `no node file`; exit 1 | no |
| 107 | `verify_closed.py` | PROGRAM = `/bin/true`; PROGRAM = a script that answers `nodes 0, top-complete 0` | `FOREIGN NODE CHECK FAILED ...: the program reports '...', ...; expected nodes 2, top-complete 2`, exit 1 | no |
| 108 | `verify_closed.py` | one of two nodes not top-complete; PROGRAM that does not exist | `FAILED ...: the program reports 'nodes 2, top-complete 1', 1 lines NOT`, exit 1; `FileNotFoundError`, exit 1 | no |
| 109 | `classnode_forced`, `dnode_forced` | no argument; file that does not exist | no output, exit 2 | no |
| 110 | `classnode_forced` | empty file; file without a line that starts with `6 ` | `# FILE: 0 lines, every line is the node of a pair/triple: only forced labels are placed`, exit 0 | yes |
| 111 | `dnode_forced` | empty file; file without a line that starts with `6 ` | `# FILE: 0 lines, every line is the node of a case: only forced labels are placed, the free labels are unplaced`, exit 0 | yes |
| 112 | `classnode_forced pair` | file cut after a complete line (13 of 14); one line twice (15) | `13 lines, every line is ...`; `15 lines, every line is ...`; exit 0 | count |
| 113 | `classnode_forced pair` | file cut inside the last line | `14 lines, SOME LINE FAILS`, exit 1 | no |
| 114 | `classnode_forced` | mode word `xyz` on the pair file; mode `uv` on the pair file | `xyz` is taken as `pair` (line 27 compares with `uv` only): success line; `uv`: `SOME LINE FAILS`, exit 1 | no |
| 115 | `dnode_forced` | file cut after a complete line (32 of 33); tag `xyz` on the dt file | `32 lines, every line is ...`, exit 0; `xyz` is taken as `dd` (line 50): `SOME LINE FAILS`, exit 1 | count; no |
| 116 | `enode_forced` | no argument; node file that does not exist | no output, exit 2 | no |
| 117 | `enode_forced` | node file empty, index empty or complete | `# 0 lines: ET 0, ED 0, EQ 0, EE 0; ...`, `# every line is the node of a case: ...`, exit 0 | yes |
| 118 | `enode_forced` | node file complete, index empty or with 79 lines | `index file too short`, exit 1 | no |
| 119 | `enode_forced` | node file cut after a complete line (79), index complete | `# 79 lines: ET 1, ED 6, EQ 13, EE 59; ...`, success line, exit 0; the unused index line is not noticed | count |
| 120 | `pairs_trichotomy` | `OMP_NUM_THREADS` = 0, -1, `abc` | message of libgomp; output identical with the published log (10 lines), exit 0 | no |
| 121 | `pairs_trichotomy` | `OMP_NUM_THREADS` = 1; = 1000 | output identical with the published log | no |
| 122 | `pairs_trichotomy7` | `OMP_NUM_THREADS` = 0 | the 11 lines of output are the first 11 lines of the published log, which has four more lines (an empty line and three lines of the command `time`); exit 0 | no |
| 123 | `lemma0` | an argument and `OMP_NUM_THREADS=0` (the program reads neither) | the line of the stored log, exit 0 | no |
| 124 | `theoremR_check_d.py` | no argument | `IndexError`, exit 1 | no |
| 125 | `theoremR_check_d.py` | `6 1 0`; `6 1 -3`; `7 1 0` (NCONF 0 or negative) | reference part unchanged: `nodes 32; (R2) fails or the total differs: 0`; control part: `configurations x tops checked: 0; (R2) fails or the total differs: 0`; exit 0 | count (the control part only) |
| 126 | `theoremR_check.py` | `1 0`; `1 -3` | `configurations x tops checked: 0 ; (R2) fails or the total differs from 24: 0`, exit 0 | yes |
| 127 | `typeB_orbits.py` | node file and index empty | `nodes 0 orbits 0`, exit 0; writes a file of representatives of 1 byte | yes |
| 128 | `typeB_orbits.py` | node file and index cut after 383 lines | `nodes 383 orbits 4`, one orbit `of size  95`, exit 0 | count |
| 129 | `typeB_orbits.py` | node file missing; node file cut inside the last line | `FileNotFoundError`; `IndexError`; exit 1 | no |
| 130 | `typeB_maps.py` | node file empty | `nodes 0 per representative {}`, exit 0 | yes |
| 131 | `typeB_maps.py` | node file cut after 383 lines; file of representatives empty | `nodes 383 per representative {0: 96, 1: 95, 2: 96, 3: 96}`, exit 0; `AssertionError: node 0 is not an image of a representative`, exit 1 | count; no |
| 132 | `decimals_check.py` | no file | no output, exit 0 | yes |
| 133 | `decimals_check.py` | empty file; file in which the pattern finds nothing (the file holds the decimal 0.3514131 twice, not after a fraction) | `empty.txt {}`; `nopattern.txt {}`; exit 0 | yes |
| 134 | `decimals_check.py` | file that does not exist, alone or before a good file | `FileNotFoundError`, exit 1; the good file is not read | no |
| 135 | `n1_nodes.py` | no argument; a zip with a member pattern that matches nothing | header line and `TOTAL nodes 0, with a half-placed direction 0, half-placed directions 0, with both labels of a direction in one block 0`, exit 0 | yes |
| 136 | `n1_nodes.py` | empty file; file without a node | a row with `0 0 0 0` and the same TOTAL line, exit 0 | yes |
| 137 | `n1_nodes.py` | file that does not exist | `FileNotFoundError`, exit 1 | no |
| 138 | `same_bytes.py` (copy; the folder it reads replaced by an empty directory) | no file | `roots in the runner files: 0 ; records of the second checker: 0 ; same set of root strings: True`, four more lines with 0, exit 0 | yes |
| 139 | `chk6_records.py` (copy, the same replacement) | no file | `0 archives of the build`, `0 records; root closed in 0`, then `ValueError: max() iterable argument is empty`, exit 1 | no |
| 140 | `s0_examples.py` (copy; its input directory replaced by an empty one) | no input file | the part for level 4, which reads no file, is printed; then `FileNotFoundError`, exit 1 | no |
| 141 | `l7nums.py`, `l7rung3.py`, `paper_numbers.py`, `lemmaN_check.py`, `lemma0`, `pairs_trichotomy*` | no input and no option | read: no `argv`, no `open`, no file name in the sources | none to test |

Kinds of test of the task that do not exist for these programs: a part index (no program takes one; `run_final_e.py` and `runK_real_pack.py` have the number 4 fixed in the source, lines 6 and 14 of the first, line 17 of the second, read); a thread count as an option of the program (the OpenMP programs read the environment variable only).

## 2. Table 2: the runs behind the claims

"Expected" names a count that was not made by the program whose log is tested. Line numbers are those of the stored member (measured, `fields.log`, `measure_nodes.log`, `a6.log`). Archive sha256: `reductions/runK-record-check.zip` 197e05728e6be36f3cf62301c8efb62bbca314610dc4f29aaa115b8a828d7b98; `reductions/runK-dryrun.zip` 461cf8c3737f40371a0e2e3e8c78c1f664ef1f69f895c90013d4f8ccbce848c9; `reductions/runJ-record-check.zip` 70f8cee8e3ec688079cad5dab8fcc9b2e5f1bd2e4e2c0df5cfc5c1bb8eb7e98a; `solvers/runs/runK_recorded_1107063.zip` 591458e230d9d009a0e4d88ac0d403e507e5dca048971c42dbebff033adbb71e; `solvers/runs/runJ_recorded_165811.zip` dbd43d93f5951b25e3b0efd33139c1867896d101b1cbba38779ee7aaeaedea9a.

| Row | Run (claim) | Stored field (archive : member, line) | Value | Expected value and its source | Script that tests the field (file, line) |
|---|---|---|---|---|---|
| K1 | Record check of run K (C6, C:recK): kinds by `ketest`, final pass on the record | `runK-record-check.zip` : `runK-record-check/w/ketest_summaries.txt`, lines 3, 11, 19, 27 (`# partitions N`) and 7, 15, 23, 31 (`# malformed lines 0`); `final_checks.log`, line 14 | 276,793 + 276,659 + 276,718 + 276,893 = 1,107,063; malformed 0; kind D only 1,086,879, Q-bar 20,163, kind E only 15, none of the four 6 | 1,107,063 orbit lines of the record: `runK_recorded_1107063.zip` : `accF.out`, line 2 (orchestrator); 1,107,063 lines of the structure agent's expected file (measured, `a6.log`). Equal | `runK_real_pack.py`, line 35 (asserts the totals), line 26 (7 comment lines in each part log) |
| K2 | the same: one verdict line per orbit | `runK-dryrun.zip` : `runK-dryrun/logs/kinds_all.verdicts.xz`; `runK-record-check.zip` : `final_checks.log`, lines 17 and 22; `cmp_kinds_vs_expected.log`, line 1; `w/rbF.log`, line 3 | 1,107,063 lines for 1,107,063 distinct representatives, sha256 65ce017f105bf1d9c79680fa7dd8b00fbc06c30a673347cd448ec1b48b931140; `dry run: EQUAL`, `identical`; `with a ketest verdict: 1107063; without: 0; representatives with two verdict lines: 0`; `not in the ketest log ...: 0` | 1,107,063, as K1. Equal | `runK_real_pack.py`, lines 40 and 41 (sha256 and `cmp` with the dry run's file), line 50 (`cmp_kinds.py` on the expected file must end with status 0), line 59 (record = expected set) |
| K3 | the same: kind F by `kftest` | `runK-record-check.zip` : `w/kftest_K.log`, line 3; `first.out`, line 7 | `# partitions 1107063; ...: 2; kind F_1: 1; kind F_2: 1; malformed lines 0` | 1,107,063, as K1. Equal | no script reads the numbers. `runK_real_pack.py`, line 40, asserts the sha256 of the file (d1a7110efbd447d4e4692b1427445aa7f6e875d3d8533e471db51d73c11d7339; the stored file has this sha256 and this line, measured), line 48 (`cmp` with the first pass), line 16 (the words `kftest exit 0`) |
| K4 | the same: exact values on every line | `w/rbF.log`, lines 1 and 2 | `1107063 orbits (...); representatives all distinct: True`; `... differ on 0 of 1107063 lines` | 1,107,063. Equal | `record_bound_F.py`, lines 38 and 41 (stop); `runK_real_pack.py`, line 54 (the words `differ on 0 of 1107063 lines`), line 60 (sha256 of the record) |
| K5 | the same: (J1) to (J5) | `w/rbF.log`, lines 12, 13, 16 to 21 | `f' = 585615/124`; above $f'$ 1,028,383, at $f'$ 78,680, below 0; (J3) on 1,008,220, (J4) on 15, (J5) on 2 orbits; `ALL HOLD` | 1,028,383 and 78,680: `accF.out`, lines 5 and 6 (orchestrator's exact values); sum 1,107,063. Equal | `runK_real_pack.py`, lines 52 to 58 (19 phrases of the log, among them the counts) |
| K6 | the same: comparison with the structure agent's kinds | `cmp_kinds_vs_expected.log`, lines 1, 4 to 10, 12 | D 1,086,879, E 15, F1 1, F2 1, NONE 4, QBAR 20,163 (sum 1,107,063); `differs ...: 0`; `exit 0` | the kind column of the expected file (structure agent). Equal | `runK_real_pack.py`, line 50 |
| K7 | the same: set comparison | `setcmp.log`, lines 1, 4, 6 | `1107063 orbits, all distinct`; `recorded but not expected: 0; expected but not recorded: 0; common 1107063; ... equal on 1107063`; `RESULT: the recorded set equals ...` | 1,107,063. Equal | `runK_real_pack.py`, line 59 (the two phrases) |
| K8 | the same: exit statuses of the four `ketest` parts | `w/run_dryrun.out`, lines 2 to 5 | 1, 0, 0, 1 | 1 means a line with none of the four kinds: parts 0 and 3 hold 2 and 4 such lines (`ketest_summaries.txt`, lines 3 and 27) | printed only (`runK_real_pack.py`, line 18, which asserts that the error outputs are empty) |
| J1 | Record check of run J (C7, C:runJ): kinds by `ketest` | `runJ-record-check.zip` : `runJ-record-check/ketest_summaries.txt`, lines 3, 11, 19, 27; `run_final.out`, lines 2 and 8; `my_kinds.log.xz` | 41,499 + 41,435 + 41,455 + 41,422 = 165,811; `# partitions 165811`; 165,818 lines, 165,811 verdict lines for 165,811 distinct representatives, sha256 725ea944588060d89463bbb418cf8d41aa4c2a21fd39b470cc730dfaad810584 | 165,811 orbits: `runJ_recorded_165811.zip` : `close_accept.log`, lines 4 and 7; 165,811 lines of the structure agent's `J.kind`. Equal | `run_final_e.py`, line 15 (7 comment lines per part), line 20 (no representative twice), line 27 (every representative of the record has one verdict, in the order of the record), line 43 (same set as `J.kind`) |
| J2 | the same: exact values | `record_bound.log`, lines 1 and 2 | `165811 orbits`; `... differ on 0 of 165811 lines` | 165,811. Equal | `record_bound.py`, lines 43 and 46 (stop). `run_final_e.py`, line 58, prints the exit status and does not test it |
| J3 | the same: (J1) to (J4) | `record_bound.log`, lines 3, 5, 9, 18 to 21, 23, 29 | `(0 orbits of the file not in the log)`; `f' = 37484529/7936`; above $f'$ 165,809; (J3) on 145,646, (J4) on 11 orbits; `ALL HOLD` twice | 165,809 = 165,811 - 2; the two orbits at $f'$ are the two lines of `runJ_recorded_165811.zip` : `at_fprime.txt`. Equal | none; read by a person |
| J4 | the same: comparison with the structure agent's kinds | `run_final.out`, lines 11 and 12 | (QBAR, QB) 20,163, (D, D) 145,635, (E, E) 11, (NONE, NONE) 2, sum 165,811; `orbits on which the two kind tests disagree: 0` | 165,811. Equal | `run_final_e.py`, line 43 (same representatives), lines 49 and 51; the number of disagreements is printed, not tested |
| J5 | the same: set comparison | `setcmp.log`, lines 1, 4, 6 | `165811 orbits, all distinct`; `common 165811; ... equal on 165811`; `RESULT: the recorded set equals ...` | 165,811. Equal | none; read by a person |
| N1 | Run K (C5, C:runK), copy 1: closed nodes tested by `tb_node_check` on the job machines | 76 members `shard_i.closedcheck` of the 76 archives `solvers/runs/d5_tau18739679_3968_f4722_1_g589_2_list_top*_k1_*.zip` (fields `nodes=`, `topcomplete=`) | sum of `nodes=` 199,743; sum of `topcomplete=` 199,743; each file equal to `CLOSED nodes=` of its log; no file with `nodes=0` | 199,743: sum of the `CLOSED` lines of the 76 logs (engine); `runK_recorded_1107063.zip` : `accC.out`, line 3 (`closed nodes: 199743`, `verdict files of all 64 shards with closed nodes`). Equal | `check_d5_runs_lowmem.py` (`v73_addon`), lines 161 to 169 (per shard: the verdict file must name the shard, the node count of the log, the same number top-complete, the digest), lines 296 to 299; `close_accept_parts.py` (`runK_addon`), line 69 |
| N2 | Run K, copy 2: the same | 76 members of the archives `*_k2_*.zip` | 199,743 and 199,743 | as N1; `accC.out`, line 5. Equal | as N1 |
| N3 | Run K, copy 1: recorded leaves tested by `tb_node_check` on the job machines | 76 members `leaves_TAG.tbcheck` of the archives `*_k1_*.zip` | sum of `nodes` 352,761,625; `top-complete 0` in each; each count equals `total leaves` of its manifest and the sum of `above=` of its logs | 352,761,625: sum of `above=` of the logs (engine); `accC.out`, line 7. Equal | `close_accept_parts.py` (`runK_addon`), lines 113 and 119. Its output for run K is not a member of an archive: the record package quotes `manifests: 76 tags cover the 64 shards` (`README.txt`, line 27), the status log quotes `CLOSURE ACCEPTED` (Section 0) |
| N4 | Run K, copy 2: the same | 76 members of the archives `*_k2_*.zip` | 352,761,625; `top-complete 0` in each | as N3. Equal | `compare_copies.py`, line 69; `accC.out`, line 7 (`copy 2: foreign verdict 'top-complete 0' ... at each of the 76 jobs with leaves`) |
| N5 | Run K, control job (shard 55) | `..._ctl_s55.zip` : `shard_55.closedcheck`, `leaves_ctl_s55.tbcheck` | `nodes=2904 topcomplete=2904`; `nodes 3688541, top-complete 0` | 2,904 and 3,688,541: the `CLOSED` and `SUMMARY` lines of the log of the job, and the same shard assembled from its pieces in both copies (`accA.out`, lines 7 and 17). Equal | not read here |
| N6 | Run K: the 1,107,063 representatives, central step 5 | no member of an archive; `STATUS-log-archive-2.md`, line 12 | "foreign program top-complete 0", no count | tested today: `nodes 1107063, top-complete 0` (`tb_reps.log`) | `close_accept_parts.py` (`runK_addon`), line 154, before the line `CLOSURE ACCEPTED` (read) |
| N7 | Run J (C7, C:runJ), copies 1 and 2: closed nodes | 64 members `shard_i.closedcheck` of the archives `d5_tau2342783_496_f4723_1_g589_2_list_top_copy1_m*.zip` and 64 of `..._copy2_m*.zip` | 193,530 and 193,530 in each copy | 193,530: sum of the `CLOSED` lines; `runJ_recorded_165811.zip` : `close_accept.log`, line 1, and `close_accept_copy2.log`, line 1. Equal | as N1 (`runJ_addon`: `close_accept_parts.py`, line 66) |
| N8 | Run J, copies 1 and 2: recorded leaves | 64 members `leaves_TAG.tbcheck` per copy | 50,951,542; `top-complete 0` in each | 50,951,542: sum of `above=`; `close_accept.log`, line 3 (`manifests: 64 tags cover the 64 shards; 50951542 leaves, each tested by the foreign program ...`), `close_accept_copy2.log`, line 3. Equal | `close_accept_parts.py` (`runJ_addon`), lines 85 and 91 |
| N9 | Run J: the 165,811 representatives | `close_accept.log`, line 6; `close_accept_copy2.log`, line 6 | `representatives, foreign program: nodes 165811, top-complete 0` | 165,811. Equal; tested again today (`tb_reps.log`) | `close_accept_parts.py` (`runJ_addon`), line 123 |
| L1 | Forced labels of the pair classes (C9, C:lists) | `reductions/class-node-trees-4725.zip` : `s6/classnode_forced_pair.log`, line 15; `s6/classnode_forced_uv.log`, line 6 | `14 lines, every line is ...` (14 lines `line i:`); `5 lines, ...` | 14 and 5 node lines of the structure agent's files (measured). Equal | none |
| L2 | Forced labels of the kind-D class nodes | `reductions/kindD-closures.zip` : `kindD-closures/extra/dnode_forced_dt.log`, line 34; `dnode_forced_qd.log`, line 22; `dnode_forced_dd.log`, line 125 | 33, 21, 124 lines | 33, 21, 124 node lines (measured). Equal | none |
| L3 | Forced labels of the 80 class nodes of Theorem E | `reductions/corollary-S8E.zip` : `corollary-S8E/enode_forced_80.log`, lines 81 and 82 | `80 lines: ET 1, ED 6, EQ 13, EE 60; sums of the fields cases=: ET 16, ED 384, EQ 208, EE 3880` | 80 node lines (measured). Equal | none |
| L4 | `lemma0` | `class-node-trees-4725.zip` : `s6/lemma0.log`, line 1 | `systems 1666560; patterns 208320; patterns with exactly 8 systems 208320; ... 0` | 1,666,560 is stated in line 1 of the source; $8\cdot208{,}320=1{,}666{,}560$. Equal | the exit status of the program tests the four numbers (part B, read); no script reads the log |
| L5 | Type-B classes | `reductions/d6-code-logs.zip` : `typeB_orbits.log`, line 1; member `typeB_orbit_maps.txt` (output of `typeB_maps.py`; the line that it prints is not stored) | `nodes 384 orbits 4`; 384 lines | 384 lines of `typeB_universal.txt` (measured). Equal | none |
| L6 | (R2) at levels 6 and 7 | `reductions/level7-w2.zip` : `level7-w2/logs/theoremR_check_6.log` and `theoremR_check_7.log`, lines 1 and 6 | `nodes 32; (R2) fails or the total differs: 0`; `configurations x tops checked: 800; ... 0` | 32 = 4 types times 8 tops (source, lines 56 to 60, read); 800 = 4 times 25 times 8 (lines 17, 64, 65, read). Equal | the exit status (line 82); no script reads the log |
| L7 | (R2), first program (random nodes) | `d6-code-logs.zip` : `theoremR_check.log`, line 2 | `configurations x tops checked: 800 ; (R2) fails or the total differs from 24: 0` | 32 per unit of NCONF (tested: 32 and 64 for NCONF 1 and 2), so the run had NCONF 25. Not zero | none |
| L8 | Trichotomy of pairs | `d6-code-logs.zip` : `pairs_trichotomy.log`, lines 1 to 5, 10; `level7-w2.zip` : `level7-w2/logs/trichotomy6.log` and `trichotomy7.log`, lines 1 to 5, 11 | level 6: planes 1,240; configurations 8,960 + 120 + 3,360 + 1,525,160 = 1,537,600; level 7: planes 10,416; 79,360 + 496 + 29,760 + 108,383,440 = 108,493,056; `CLAIM HOLDS` | $1240^2=1{,}537{,}600$; $10416^2=108{,}493{,}056$. Equal | the exit status of the program; no script reads the log |
| A1 | Arithmetic (C13, C:arith) | `reductions/corollary-S9.zip` : `corollary-S9/l7nums.log`; `reductions/corollary-S9-F.zip` : `corollary-S9-F/l7rung3.log`; `paper/checks/paper_numbers.log`; `corollary-S9/lemmaN_check.log` | 24 lines, 8 with `True`, none with `False`; 11 lines, 7 with `True`, none with `False`; 28 lines `OK`, no line `FAIL`, last line `ALL OK`; last line `LEMMA N CHECK PASSED` | the programs have no input, so there is no count of work to compare; the four logs were reproduced byte for byte in part B | none |
| A2 | Decimals | 11 members `decimals_check.log` (list in Section 4.9) | 42 lines with a file name; 35 with counts (from 1 to 57 pairs), 7 with `{}`; no line `WRONG` | none; the count of a line is the number of pairs "fraction, sign, decimal" that the pattern found. Not zero in 35 lines, zero in 7 | `runK_real_pack.py`, line 75 (exit status 0 for the three files of the package of run K); otherwise none |
| S1 | Stored records of the build (C:ladder) and counts for Lemma S0 | `paper/checks/same_bytes.log`, lines 1 to 3; `chk6_records.log`, lines 1 and 2; `n1_nodes.log`, lines 2 to 7; `s0_examples.log`, lines 13, 36, 52, 76, 83 | 1,306 roots and 1,306 records, same set, 1,306 equal byte counts and sha256; 24 archives, 1,306 records, closed in 1,306; 4, 128, 384, 4, 12,925 and 7,232 nodes with 0 and 0; 4 lines `VERDICT`, `ALL EQUAL` | 1,306 trees; the node counts 384, 4, 128, 12,925, 7,232 of Verifier 2 as quoted in Appendix J. Equal | none |

## 3. Set-up

- **Sources.** Published members unpacked for part B under `/tmp/auditB/z/` (the sha256 of each is in Section 1 of part B). Binaries: `/tmp/auditB/build/`. The scripts of the solvers agent that call `tb_node_check` were read and, for `verify_closed.py`, run from `solvers/solvers-code-v7.zip` and the add-on archives (`runK_addon`, `runJ_addon`, `v73_addon`), unpacked under `/tmp/auditB/z/sol/`.
- **Inputs** (`mk_inputs.py`, log `mk_inputs.log`): `in/rec22.txt` (22 orbit lines of the record of run K with its two comment lines), `in/exp22.txt` (the same 22 orbits in the format of the structure agent's expected file), and for each the variants empty, comment lines only, cut inside the last representative, cut inside the numbers of the last line, cut after a complete line, one line twice, without read permission (`in/unreadable.txt`; its mode was set back to 644 after the tests); inputs of `komega_list` made from the same lines.
- **Copies with a replaced path** (the member itself is not changed): `runK_real_pack.py` with `/tmp/runKreal` replaced by `/tmp/auditB2/chain/runKreal` (4 lines differ: the comment line 2 and lines 4, 62, 76); `same_bytes.py` and `chk6_records.py` with the path of the shared folder replaced by an empty directory (1 line each); `s0_examples.py` with `/tmp/s0v2` replaced by an empty directory (1 line).
- **Real files for the chain tests.** The working directories of the two record checks are still on this machine: `/tmp/runKreal` (record of run K, the four part logs of the final pass, 1,107,063 verdict lines) and `/tmp/runJfinal` (run J). They were read only; the tests worked in scratch copies with symbolic links to the large files. The files `w/rbF.log`, `w/kftest_K.log`, `w/cmp_kinds.log`, `w/run_dryrun.out` and `w/kftest_selftest.log` of `/tmp/runKreal` are identical with the published members (tested, `c1.log`).
- **Limits.** `run_dryrun.sh` starts one `ketest` process per part; it ran under `taskset -c 0-1`. Each of its runs takes about 35 seconds because of its line 14 (`kftest --selftest`); the first test script `a3.sh` was stopped by the time limit of the calling tool after the test of row 68, and the remaining tests are in `a3b.sh`.

## 4. Remarks per program

### 4.1 `ketest`, `kftest`, `komega_list`

- F1, F2 (rows 3 to 5, 12, 13). Who reads these outputs: `run_dryrun.sh` prints the exit status and does not read the line `(QBDE) HOLDS` (lines 17 and 18, read); `run_final_e.py` prints `every part says (QBDE) HOLDS` for information (line 38) and tests the verdict lines against the record (line 27); `runK_real_pack.py` adds the numbers of partitions of the parts and asserts the sum (line 35). An empty part is legitimate when NPARTS is larger than the number of lines (row 64).
- F3 (row 18). The callers `record_bound_F.py` and `record_bound.py` write the input of `komega_list` themselves (lines 32, 33 and 37, 38), compare the number of values with the number of orbits (lines 38 and 43) and every value with the record (lines 39 to 41 and 44 to 46); a line cut in that file would give a difference and the stop (read). Row 36 shows the first test (tested).
- Row 16: `komega_list` without an argument does not crash; it returns 1 without a message (tested; part B had left this open).

### 4.2 `record_bound_F.py`, `record_bound.py`

- F4, missing verdicts (rows 28 to 31, 33, 42, 43). An orbit without a verdict is counted as an orbit without a name (lines 50 to 53 of `record_bound_F.py`; lines 53 to 58 of `record_bound.py`, read). Then $f'$ is the largest $K_5$ among the orbits without a name, so $f'$ can only grow, the statements (J1) to (J5) are made for fewer orbits, and the bound that is printed is weaker. In the tests the bound went from `< 0.3514134` to `< 0.3514608`, `< 0.3517008` and `< 0.3520295`. The program does not print a wrong statement; it prints a true statement about another $f'$ under the same words `ALL HOLD` and with exit status 0. A reader of the words alone is misled; a reader of $f'$, of the count in line 3 or of the bound is not. For run K the driver reads $f'$, the counts and the bounds (row K5).
- If the orbit that lacks a verdict has $K_5=f'$ and no name (row 31), nothing changes but the count in line 3. This is harmless in substance: such an orbit needs no name.
- F4, record with a line twice (rows 26, 40). `set_cmp.py` refuses such a record (row 57), and `runK_real_pack.py` asserts the sha256 of the record (line 60).
- F4, `KOMEGA` (row 35). The variable is set in `run_dryrun.sh` (line 20), `runK_real_first.sh` (line 27) and `run_final_e.py` (line 56), read. The stored logs hold the line (rows K4, J2).
- Rows 22 and 38: on an empty record both programs print two lines that read like passes (`0 orbits`, `differ on 0 of 0 lines`) before they end with an error and exit status 1.

### 4.3 `cmp_kinds.py`, `set_cmp.py`, `consistency.py`

- F5 (row 46): the exit status tests `dis or missing or dup` (line 31), and all three are 0 for an empty expected file. `runK_real_pack.py` asserts the exit status and the words `differs ...: 0` (line 50) but not the number of lines of the expected file; the number is fixed by line 59 (the record equals the expected set, 1,107,063 common orbits).
- F6 (rows 53, 54, 58, 59): neither script ends with a status that depends on its result. `runK_real_first.sh` prints the status and the last line of `setcmp.log` (line 13); `runK_real_pack.py` asserts the words of the RESULT line and the count 1,107,063 (line 59). `consistency.py` is behind no claim; its log is in the package of the dry run.

### 4.4 `run_dryrun.sh`

- F7. The script has no `set -e` and tests an exit status in lines 10 to 13 and 16 only (read). After line 16 every status is printed. Its own exit status is that of `sha256sum` in line 22 (rows 66, 68, 75).
- NPARTS: 0, negative values and non-numbers are refused by `split`, and line 16 then ends the script with status 4, because the parts do not add up to the file. With 101 or more parts `split` uses three digits and the pattern `part_??` finds nothing: status 4. With more parts than lines some parts are empty; the verdicts are complete (rows 62 to 65).
- A directory that is not empty (rows 70, 71). The header of the script asks for an empty directory. Old parts that do not add up to the file give status 4. Old parts that do add up to it are used again, and `ketest` is run on them again, so the result is right. Old output files stay in the directory when the script ends with status 4; a reader who looks at `rbF.log` without the output of the script sees the old run.
- The test on the record itself always prints `cmp_kinds exit 1`, because column 5 of a record is not a kind (row 51 and part B).

### 4.5 `tb_node_check`

- F8. The program reads the standard input only; a file name as argument is not read, and the answer is `nodes 0, top-complete 0` (row 92). For the leaves and the representatives "top-complete 0" is the wanted answer, so the count N is the only field that shows that lines were read. All three callers pipe the nodes in and compare N (Section 5).
- A line whose first token has not 62 characters is skipped and not counted (row 93). A last line without a newline is read (row 94).
- `selftest N` reads N with `atoi` (line 26, read): 0, a negative number and a non-number give `SELFTEST OK` after no test (rows 95, 96). The callers do not use the selftest for a verdict.

### 4.6 Forced tests

- F10 (rows 110, 111, 117). The final line is printed from the flag `all`, which starts as true (read: `classnode_forced.cpp`, line 79; `dnode_forced.cpp`, line 68; `enode_forced.cpp`, line 110). The number of lines in that same line is the field that shows the work; in the stored logs it is 14, 5, 33, 21, 124 and 80, the numbers of node lines of the structure agent's files (rows L1 to L3).
- A wrong mode word is not refused (rows 114, 115): `classnode_forced` takes every word other than `uv` as `pair`, `dnode_forced` takes every word other than `qd` and `dt` as `dd`. With the wrong mode the stored node files fail (tested for `uv` on the pair file and for `dd` on the dt file).
- `enode_forced` reads one index line per node line; a missing index line stops it (row 118), a surplus one is not noticed (row 119).

### 4.7 `theoremR_check_d.py`, `theoremR_check.py`, `pairs_trichotomy*`, `lemma0`

- The reference part of `theoremR_check_d.py` (32 nodes) has no option; NCONF touches the control part only (row 125). `theoremR_check.py` is the first program with random nodes only, and with NCONF 0 it checks nothing and ends with status 0 (F11, row 126). The stored logs say 32 and 800, and 800 (rows L6, L7).
- `pairs_trichotomy*` and `lemma0` read no input and no option. The claim of the trichotomy is tested as "no consistent pair of the type other" and would hold for an empty loop; the stored logs hold the numbers of configurations, which add up to the square of the number of planes (row L8).

### 4.8 `typeB_orbits.py`, `typeB_maps.py`

- F12 (rows 127, 130). Neither program compares the number of nodes with 384. `typeB_orbits.py` asserts that the group has 168 elements (line 33) and writes the representatives; on a node file of 383 lines it prints an orbit of size 95 without a message (row 128). The stored log says `nodes 384 orbits 4` and the stored map file has 384 lines (row L5).

### 4.9 `decimals_check.py`

- F13 (rows 132, 133). The stored logs (measured, `fields.log`): `corollary-S9-F` (3 lines; `README.txt {}`), `corollary-S9-R` (1 line), `corollary-S9` (3 lines), `outlook` (1 line), `record-bound/logs` (4 lines; `README.txt {}`), `record-check-R` (20 lines; `{}` for `logs/0_real_frk.log`, `logs/C1_pattern_file_missing_wrapper.log`, `logs/C7_unknown_key_R1G.log`, `logs/C8_key_R1R4_twice.log`, `logs/C9_line_with_three_fields.log`), `runG-record-check` (1), `runH-record-check` (1), `runJ-record-check` (2), `runK-dryrun/logs` (3), `runK-record-check` (3). Appendix J describes the program as recomputing the decimals that follow a fraction and one of the signs = and <, and says that a decimal that stands alone is not read; the seven lines `{}` agree with that description and carry no claim.
- A file that does not exist ends the program before the files after it are read (row 134).

### 4.10 `n1_nodes.py`, `same_bytes.py`, `chk6_records.py`, `s0_examples.py`

- F14 (rows 135, 136, 138). The statement drawn from `n1_nodes.log` is "0 and 0" (no half-placed direction, no pair), which is also what the program prints for no node. The node count of each row is the field that shows the work: 4, 128, 384, 4, 12,925 and 7,232 in the stored log, the counts that Appendix J quotes from Verifier 2 (row S1). `same_bytes.py` prints `same set of root strings: True` for two empty sets; the stored log says 1,306 and 1,306.

## 5. The three callers of `tb_node_check` when the answer is "nodes 0, top-complete 0"

1. **`verify_closed.py`** (`solvers/solvers-code-v7.zip`, sha256 of the member 8de12c24...; read, and tested in `a4.log`, rows 101 to 108). It starts the program only if the log names at least one closed node (line 46). It then requires exit status 0, the count of the program equal to the number N of the log, the same number top-complete, and no line `NOT` (line 50). The answer `nodes 0, top-complete 0` to N > 0 nodes gives `FOREIGN NODE CHECK FAILED` and exit status 1 (row 107). For N = 0 it writes the verdict `nodes=0 topcomplete=0` without the program (row 102); `check_d5_runs_lowmem.py` asks for a verdict file only for a shard with closed nodes (line 161). In the stored runs no verdict file has `nodes=0` (measured).
   A shard whose log is empty or does not start with `d5glue` is skipped without a message (line 32, row 104). It then has no verdict file. If its log on the central machine names closed nodes, `check_d5_runs_lowmem.py` ends with `D5 CLOSURE COVERAGE INCOMPLETE` and exit status 1 (lines 169, 296 to 298, read). In `reduce_leaves.sh`, line 32 requires the first line of every shard log before `verify_closed.py` is called (read).
2. **`reduce_leaves.sh`, step 3** (`runK_addon`, sha256 of the member 2f5d8c3c...; lines 40 to 43 read; tested in a harness that copies lines 40, 41 and 43, rows 97 to 100). The expected answer is `nodes L, top-complete 0` with L = `wc -l` of the leaf files. An empty leaf file gives L = 0 and passes; that is right, there is no leaf, and L = 0 goes into the manifest (line 56). A leaf file whose last line is cut inside its first three columns and has no newline passes with L one less than the number of lines sent (F9, row 98). The same script, before step 3, runs `check_d5_runs_lowmem.py --digest`, whose last line says `per-root counts equal to the logs` (line 34 and the manifests, measured for one job); and the central acceptance compares the leaves of the manifest with `above=` of the log (`close_accept_parts.py` of `runK_addon`, line 113; `compare_copies.py`, line 133; read). In the stored archives every `.tbcheck` count equals the total of its manifest and the sum of `above=` of its logs (measured, `measure_nodes.log`: the counter of differences is not printed, it is 0).
3. **`close_accept_parts.py`, step 5** (`runK_addon`, lines 145 to 156, read; not run here). The representatives are the keys of the merged record; their number must equal the number of orbits that the merge printed (line 145), and the answer of the program must be exactly `nodes %d, top-complete 0` with that number (line 154). With no orbit file at all the script takes the other branch and stops if the logs name leaves (line 156). So the answer `nodes 0, top-complete 0` passes only for a record of 0 orbits.

## 6. The two known gaps: stored fields and chain tests

**Gap 1: the exit status of a `ketest` part is written to a file and printed, not tested** (`run_dryrun.sh`, lines 17 and 18). Stored fields that show that all 1,107,063 lines of the record of run K got a verdict (measured, `fields.log`):

- `runK-record-check.zip` : `runK-record-check/w/ketest_summaries.txt`, lines 3, 11, 19, 27: 276,793 + 276,659 + 276,718 + 276,893 = 1,107,063 partitions; lines 7, 15, 23, 31: `malformed lines 0`.
- the same archive : `final_checks.log`, line 14: `ketest totals: partitions 1107063: ...`; line 17: the sha256 of `kinds_all.verdicts` with `dry run: EQUAL`; line 22: `cmp kinds_all.verdicts with the dry run's file: identical`.
- `runK-dryrun.zip` : `runK-dryrun/logs/kinds_all.verdicts.xz`: the file itself, 1,107,063 verdict lines for 1,107,063 distinct representatives, sha256 65ce017f....
- `runK-record-check.zip` : `cmp_kinds_vs_expected.log`, line 1: `lines of the expected file: 1107063; with a ketest verdict: 1107063; without: 0; representatives with two verdict lines: 0`, together with `setcmp.log`, line 4 (the record and the expected file hold the same 1,107,063 representatives).
- the same archive : `w/rbF.log`, line 3: `orbits of the file not in the ketest log (counted as without a name): 0`.

**Gap 2: the count of malformed lines of `kftest` is not read by `record_bound_F.py`** (it reads lines with `verdict=` only, lines 47 to 49). Stored field: `runK-record-check.zip` : `w/kftest_K.log`, line 3: `# partitions 1107063; ...; malformed lines 0` (also `first.out`, line 7). No script reads the two numbers; `runK_real_pack.py`, line 40, asserts the sha256 of the whole file.

**Chain tests on the real files of run K** (`c1.sh`, `c1.log`; rows 85 to 91). After each change, lines 19 to 21 of `run_dryrun.sh` were repeated as they stand (the verdict file from the part logs, `record_bound_F.py` with `komega_list` on all lines, `cmp_kinds.py`), then the pack script was run.

| Change | `run_dryrun.sh`, lines 19 to 21 | `runK_real_pack.py` | Other test of the chain |
|---|---|---|---|
| none | `record_bound_F exit 0`; `rbF.log` identical with the published member | all assertions pass | |
| one verdict line removed from `part_01.kinds` | does not stop: `record_bound_F exit 0`, `not in the ketest log ...: 1`, `f' = 4685343/992`, `ALL HOLD`, bound `< 0.3514444`; 20 lines of `rbF.log` differ from the published one | stops: `AssertionError`, line 40 (sha256 of the verdict file) | `cmp_kinds.py` on the expected file: `without: 1`, exit 1 (line 50 would stop) |
| one part removed | does not stop: `record_bound_F exit 0`, `not in the ketest log ...: 276893`, `f' = 18740385/3968`, `ALL HOLD`, bound `< 0.3514263` | stops: `AssertionError`, line 17 (four parts) | `cmp_kinds.py` on the expected file: `without: 276893`, exit 1 |
| log of one part empty, exit file `exit 2` | (not repeated) | stops: `AssertionError`, line 26 (7 comment lines per part) | |
| kftest log empty | does not stop: `record_bound_F exit 0`, `f' = 37484529/7936`, `ALL HOLD`, bound `< 0.3514608`; 23 lines of `rbF.log` differ from the published one | stops: `AssertionError`, line 40 (sha256 of the kftest log) | `cmp_kinds.py` on the expected file: `differs from the kind column: 2`, exit 1 |
| record without its last line, verdicts complete | does not stop: `record_bound_F exit 0`, `ALL HOLD` at `f' = 585615/124` with the same bound; 4 lines of `rbF.log` differ from the published one | stops: `AssertionError`, line 46 (`rbF.log` may differ from the dry run's in line 1 only); line 60 (sha256 of the record) would stop it too (read) | |

So the chain stops in every case, and it stops in `runK_real_pack.py`, not before. The words `ALL HOLD` and `record_bound_F exit 0` are printed in every case; what differs is $f'$, the counts and the bound, and these are what the pack script asserts (lines 52 to 58). The published package cannot be written by the script unless every assertion passed: the files are copied in lines 62 to 76, after the assertions (read), and `final_checks.log`, line 29, says `ALL ASSERTIONS OF runK_real_pack.py PASSED`.

**Chain tests on the real files of run J** (`c2.sh`, `c2.log`; rows 78 to 84). `run_final_e.py` stops with an `AssertionError` at line 27 when a verdict line is missing, when the record has a line twice or lacks a line; at line 6 or 15 when a part is missing, empty or cut; at line 43 when record and verdicts are cut in the same way or when the structure agent's kind file lacks a line. Run J has no `kftest`. What `run_final_e.py` does not test is the exit status of `record_bound.py` and the result of the comparison of the kinds; both are printed (rows J2 to J4).

## 7. Not examined, and what is assumed

- `runK_real_first.sh` was not run (fixed paths, and its part of the chain is repeated by the final pass); its lines were read (row 77).
- `close_accept_parts.py`, `check_d5_runs_lowmem.py`, `compare_copies.py` and `reduce_leaves.sh` belong to the solvers agent. They were read at the lines named; only `verify_closed.py` and three copied lines of `reduce_leaves.sh` were run. Their own degenerate inputs are not the subject of this document.
- The node files of the closed nodes and the leaf files stayed on the job machines; the verdict files in the archives are the record (rows N1 to N8). That the verdict files were written by the published `verify_closed.py` is assumed; each names the sha256 of the source of `tb_node_check` (d5af9bb1..., measured: no verdict file names another).
- That the published `runK_real_pack.py` and `run_final_e.py` are the scripts that wrote the published packages is assumed; the baselines reproduce `final_checks.log`, `cmp_kinds_vs_expected.log`, `w/ketest_summaries.txt`, `run_final.out` and `record_bound.log` byte for byte (tested, `c1.log`, `c2.log`).
- The test of a file without read permission was made for `ketest`, `kftest` and `komega_list` only; the Python scripts open their files with `open` and end with an exception and exit status 1 for a missing file (tested), and the same is assumed for a file without read permission.
- Sizes of the tests: the record programs on 22 orbits, the chain tests on the full records (1,107,063 and 165,811 orbits).

## 8. Files

All in `/home/factory-user/work/hats/audit/B2/`. Scratch directories under `/tmp/auditB2/` are not kept as evidence.

| File | sha256 | Content |
|---|---|---|
| `a1.log` | 965fd77911beaa7ab0e58cde5e5617c369bb7e72d3f7c65df2592743a2940470 | log |
| `a1.sh` | 8f5e6584c31ae734bb445adf914959a06ae1af23231dfcde1f83472ee2726aa4 | tests of `ketest`, `kftest`, `komega_list` |
| `a2.log` | cdd2e04bce5caea14f5fe4af83f99e74cb1bd94aaab5a9347af329c87dc09a4d | log (key lines of each output) |
| `a2.sh` | e2f5dc27eda9224f803f70f2a3d886ed71e6d3daf14670676e96239ec3cf44ee | tests of `record_bound_F.py`, `record_bound.py`, `cmp_kinds.py`, `set_cmp.py`, `consistency.py` |
| `a3.log` | 1d282235e95469e3449619eb1921f3cb880e29a5763bd9643eae15ee9e8ed128 | log; ends inside the test of one line twice, which `a3b.sh` repeats |
| `a3.sh` | c78a4118c785c9a6b0219d815ec084883c1c50c89c862d98a1841c8aef180936 | last lines of `record_bound_F.py` in the degenerate cases; `run_dryrun.sh`, first tests |
| `a3b.log` | da53a3385c16c26bd76615f7a39133fa6f973316da7922aba7b8f7f0890e2f60 | log |
| `a3b.sh` | 120d5f8b4d7b00f7fed423bac940869488ef4763563bb5f2cad740257555aa69 | `run_dryrun.sh`, remaining tests |
| `a4.log` | 82315a57fefb72b51e8778e0ae131ed5ab15a0a0b678e27db3fb8e7b37dbc2b7 | log |
| `a4.sh` | 871850a04bbc1bcedf446b0aef21e4e32ec3d6a4ad7180c16e9d39ccbadace3a | `tb_node_check`, step 3 of `reduce_leaves.sh`, `verify_closed.py`, forced tests, trichotomy, `lemma0`, (R2) |
| `a5.log` | 2214ba11bcfbe0d60e902ce8085ad3808f1cb4295ce49daae473ce8d27a85182 | log |
| `a5.sh` | 273138a4a703527710b0958413e32e950d4e7a4bd12ef8010439485df3726563 | type-B programs, `decimals_check.py`, `n1_nodes.py`, `same_bytes.py`, `chk6_records.py`, `s0_examples.py` |
| `a6.log` | ca7fa371157b4a0935ba0e41af3995e03c7cb274a5ef66ac5e4eed1e56152148 | log |
| `a6.sh` | e75a1cfffdc4eed7fb98cb91758e2e400e6f7fee609b9d2ea7726c1226208154 | last lines of `record_bound.py` in the degenerate cases; small facts; sha256 of the archives |
| `c1.log` | a43e1251122e8b97a065a6f62ad438ddc606fc79a18e1c5a29d64f546c6c4c16 | log |
| `c1.sh` | 99dec062b382828260f78ba8e595d04efd1fb76326e65e31a33d1375915edd08 | chain test on the real files of run K |
| `c2.log` | ddc2e8a1a46badef3255358ecaba8f8d4e46148e28562cb32ad9cef847bb8cf2 | log |
| `c2.sh` | 29eae622f5d79356f8ed93e2d612ed0a305d243851a66b4775933a4b39ec8572 | chain test on the real files of run J |
| `fields.log` | c63f200d96eb183fd7aa7b06785741d7b4b259d26535bd80ca216bcdda57c544 | log |
| `fields.sh` | d64ebacc5317a84c05a58091a0b6920de5ee363a6608d8cafe09fd5738e0e50d | the fields of the stored logs, with line numbers |
| `measure_nodes.log` | 62a334b0616a4e41ef28cf4520a7cf4d6bef2142b6dc55abb6c62926c2a9184e | log |
| `measure_nodes.py` | 919c4aca5f2835289ec5f04733b2f7405bc048e325473e6b398903c223ca69e3 | the verdict files of the node check in the job archives of runs K and J |
| `mk_inputs.log` | ef8a54a147f75a00768090d74900bfba07fb44ef5dfcda9695f438cffb02ab6b | its output |
| `mk_inputs.py` | 0b09de0a109a017871402476059a7ba4f15e8d5531ea7d81122aa2dc80b54477 | makes the inputs in `in/` |
| `tb_reps.log` | f0f47d955693e6ee8480e0d390cdb632f5a67bdac3fad1e2386ed6ed99304f47 | `tb_node_check` on the representatives of the records of runs K and J |
| `in/comments.txt` | e9f497bddb8ab9801bdf93ab012fc619ab527ef4a253349df14ac205b3604f9a | input |
| `in/empty.txt` | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | input |
| `in/exp22.txt` | bcaf28c4a41a4f1570b03b5c14240483c3177a64c3f378f8f9af00bc7d33f934 | input |
| `in/exp22_cutline.txt` | c12af892f83c82df64971a46f62c9053abe514532d24df318b9856941f1a8933 | input |
| `in/exp22_dup.txt` | b8924a08b8be5ce91c7787c5cdb88099312d53ad4cbd52ff68b2fa85ce2b2b42 | input |
| `in/komega22.in` | 916db74bfa95dd2fb0f4a15289e458da8718c5db629c42b278bffa547fdfd4bc | input |
| `in/komega22_cutmid.in` | 38684691a41189a4c0db52d597119c6d46d946d271ef1d54922a6fe21d80aaea | input |
| `in/komega3.in` | 4300a45384ffbb92b9f189362aadf2f0c9ecba759c4594820121db7003da84da | input |
| `in/rec22.txt` | dc6d8bd367cb0f537ee03c1ce42f8af5a8a446156f8dbc9bc209825273c58847 | input |
| `in/rec22_cutline.txt` | 260c4d075cc9077129c4e055f6a7bfe53846e5a7b476f76eeee5430678765feb | input |
| `in/rec22_cutmid.txt` | 476d5c7aec58ad740ec0477e696c8b853fabf2b0a89bcc14e6af2bd242733b1f | input |
| `in/rec22_cutnum.txt` | a0207c4c3423e1fcd66aed6646f76b6068e86e362265fc1ba2b8bdd894ed8173 | input |
| `in/rec22_dup.txt` | 5825d17b59d30c1e4023f042d0b806fcf7bb5f2014b413f110bd6b5397a1dc99 | input |
| `in/unreadable.txt` | dc6d8bd367cb0f537ee03c1ce42f8af5a8a446156f8dbc9bc209825273c58847 | input |
