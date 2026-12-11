# Integer audit, part A, follow-up: degenerate options and inputs of the tree programs behind C9, C10, C11

> **Publishing note (reductions agent, 19 November 2026, 00:22 UTC by the author's machine clock).** This is the report of the sub-agent for part A as it was written; only this note is added. The directory `/home/factory-user/work/hats/audit/A2/` that the text names is the directory `A2/` of `reductions/integer-ranges-tests-2.zip` (sha256 `3656907921d2f46cbc2cd64dcc51583ad9aa4dde6f74b5b59ba5d5f53e08ae55`). The working directories under `/tmp` and the local copies `integer-ranges-A.md` are not published; Part A of `reductions/integer-ranges.md` is that local copy. The result, my own checks and three corrections are in `reductions/integer-ranges.md`, version 2, Sections 0.6 to 0.10.

Reductions-side audit, sub-agent of part A. Written 18 and 19 November 2026 (machine clock, `date -u`: tests from 23:06 UTC on 18 November to 00:14 UTC on 19 November). Scope: the published members named in the task, unchanged (`tree_check_fast.cpp`, `pb_check.py`, `tree_check.py`, `tree_check_stream.py` first version, `check_class_trees.py`, `structure_check.py`, `twisted_check.py`, `w2_level6.py`, `dnodes_run.py`, `dnodes_pipe.py` in both versions, `enodes_run.py`, `et_pipe.py`, `e_designs_check.py`, `check_line.sh`, `compare_results.py`, `l6b_close.py`, the node builders, `classnode_forced.cpp`, `dnode_forced.cpp`, `enode_forced.cpp`, `lemma0.cpp`). The document `integer-ranges-A.md` is not changed. Tests, scripts and logs are in `/home/factory-user/work/hats/audit/A2/` (Section 7). Nothing was published and nothing under the paper folder was touched.

## 0. Results first

**0.1 Stored fields.** Every run behind C9, C10 and C11 has, in a stored file, a field that shows the work (entries, inner nodes, leaves, files, bytes or sha256), and for every run that field equals a value from an independent count or from another record (Table 2, Section 4). **No run was found whose only stored record could have been written without the work being done.** Three things must be said beside this, because in them the stored records alone were thinner than the rest and the gap was closed by a test here:

1. **(T19), own trees of the 14 pair classes: the stored logs have no root-tie field.** `own_pair_small.log` and `own_pair_03_04.log` are outputs of `tree_check_stream.py`, which is given no root; they do not say that the tree `Ck.txt` begins at node line $k$. For the 12 stored trees the tie follows from the stored files (recomputed here: 12 of 12). For class 3 it follows from the designs agent's regeneration and from the regeneration here; for class 4 from the regeneration here alone (same byte count and sha256 as the stored log, first block string equal to node line 4). The UV logs do have the field. The other combination of (T19), the designs agent's trees read by `check_class_trees.py`, has "root is the node line: True" on every stored line.
2. **(T19) own trees of pair class 4 and UV class 0, and (T178) 78 of the 1,013 children: the only stored record was the author's own line** (counts, byte count, sha256); no tree is stored and no other agent has a record on the same stream. All of these streams were generated again here with the published generators and read by `tree_check_fast` with the root made from the node line: pair class 4 (`c34`), UV class 0, the 75 children whose line names no checker, and the 3 children closed by the pipe machines (`rg`). In every case the counts, the byte count and the sha256 of the stored line came out again (80 streams, 16,977,502,734 bytes).
3. **(T178): the 975 manifest lines without a `checker=` field.** No stored field names the program that read them. Line format, the driver's default and the stored checking times point to `tree_check_stream.py` called by an earlier, unpublished state of `dnodes_run.py`; this is an inference (Section 5). It does not matter for the claim: all 975 streams have now been read by `tree_check_fast` (900 stored trees and 75 regenerated streams, all with the manifest's values).

**0.2 The completeness test.** A tree with a missing child never received an OK line: not for any of 32,043 prefixes of a real tree in either mode, not for the cut files, not when the real generator was killed by KILL, TERM, INT, `timeout` or `head` under `tree_check_fast -`, `dnodes_pipe.py`, `et_pipe.py`, `enodes_run.py`, `l6b_close.py` (Section 3). The one tolerance: a stream that ends **inside its last entry** at certain places is accepted; then the tree is complete and every leaf is certified, and only the byte count and sha256 differ from the complete stream.

**0.3 False successes found** (a success line or exit status 0 although nothing, or not everything, was checked). None of them occurred in a stored record of a claim: the stored logs show the expected counts.

1. `classnode_forced`, `dnode_forced`, `enode_forced` on an **empty node file**: "# FILE: 0 lines, every line is the node of …" (`enode_forced`: "# 0 lines: …" and "# every line is the node of a case …"), exit 0. A part of the file passes in the same way with its smaller count.
2. `w2_level6.py` with an **empty `twisted_nodes.txt`**: "twisted nodes 0; closed and exactly checked at 4712: 0" and then "ALL LEVEL-6 INPUTS OF (W2_7) CHECKED", exit 0. A shortened list passes with its count.
3. `check_class_trees.py` **without a FILE:LINE argument**: "ALL OK", exit 0.
4. `pb_check.py` alone on an **empty file**: "all entries as expected", exit 0.
5. `compare_results.py` **without a result file or with an empty one**: "lines 0 (distinct 0): equal to tableE.tsv 0, mismatch 0", exit 0 (no success word; "mismatch 0").
6. `e_designs_check.py` with an **empty or incomplete `trees` directory**: "not accepted: 0" and exit 0; only the count of files and the line "… exactly the 60 EE roots and the EQ roots of lines 9 to 20: False" show it.
7. `dnodes_run.py`, `dnodes_pipe.py`, `enodes_run.py` with a **selection that selects nothing**: exit 0 with "children to run: 0" (and "done"), "DONE: 0 roots, check=OK 0"; no result line.
8. `dnodes_run.py` and `enodes_run.py` label a **generator that died without its summary** as "root_bound=node pbb=CLOSED evals=1". The field `check=` is not affected (it was ERROR or FAIL in every such test with a missing child).
9. `check_line.sh` **ignores the generator's exit status** and itself ends with exit 0; `l6b_close.py`, `dnodes_run.py`, `dnodes_pipe.py`, `enodes_run.py`, `et_pipe.py`, `e_designs_check.py` and `compare_results.py` end with exit 0 whatever their rows say (`compare_results.py` also when it prints "mismatch 1"). Their rows, not their exit status, are the record.
10. The **prefix tolerance** of 0.2 in every checker and every driver, except where bytes and sha256 are compared with an expected value (`e_designs_check.py`, `compare_results.py`, `selfcheck_compare.py`: tested, they refuse it).
11. Tolerances that are not false successes of a claim but accept an input that should be refused: `tree_check_fast` with root `-` or without a root accepts any root; `check_class_trees.py` accepts line -4 and `l6b_close.py` index -1 (Python counts from the end); `classnode_forced` takes any mode word other than `uv` as `pair`, `dnode_forced` any other word as D,D; `twisted_check.py` accepts extra files and adds them to the totals.

## Table 1. Tests (part (a))

Log references as in Section 1 (`t1` = `t1_checkers.log`, and so on, with the line number). "yes" in the last column means a false success in the sense of 0.3.

| program | test | outcome | false success |
|---|---|---|---|
| `tree_check_fast` | `OMP_NUM_THREADS` = 0, -1, `abc`, empty (`t1:19-64`) | libgomp message "Invalid value for environment variable OMP_NUM_THREADS"; full run, same OK line, exit 0 | no |
| | 1000 threads for 493 leaves; `OMP_THREAD_LIMIT=1` (`t1:39-67`) | same OK line, exit 0 | no |
| | no argument; no threshold (`t1:70-75`) | "usage: …", exit 2 | no |
| | file missing; mode 000; a directory; empty file, file mode (`t1:76-87`) | "open: No such file or directory"; "open: Permission denied"; "mmap: No such device"; "mmap: Invalid argument"; exit 2 | no |
| | empty stream, `/dev/null`, closed input, newline only, no NODE line (`t1:88-108`) | "FAIL: no entry", exit 1 | no |
| | root of another tree; empty root string (`t1:111-116, 126`) | "FAIL: the root of the file (stream) is not the given node", exit 1 | no |
| | root `-` or no root (`t1:117-125`) | OK, exit 0, whatever the root | tolerance (0.3, item 11) |
| | cut in a line, in an entry, at an entry boundary, after the root entry, before the last entry; one leaf deleted (`t1:131-166, 197-202, 209-244, 275-280`) | "FAIL: a child is missing from the file"; stream: "FAIL: the stream ended with N open inner nodes", "leaf without a valid certificate", "entry N is not a due child"; exit 1 | no |
| | last entry cut inside its weight lines, after a colon (`t1:173-184, 251-262`) | "FAIL: leaf without a valid certificate", exit 1 | no |
| | last entry cut after its last weight line, before the last token of that line, without final newline (`t1:167-172, 185-196, 245-250, 263-274`) | OK, exit 0, full counts | prefix tolerance (0.3, item 10) |
| | every prefix of a tree of 32,043 bytes, both modes (`sw`) | 230 accepted, all inside the last entry; 31,813 (31,812) exit 1; length 0 in file mode exit 2 | prefix tolerance only |
| | file given twice (`t1:203-208, 281-286`) | file mode: OK, entries doubled, inner and leaves unchanged; stream mode: "FAIL: entry 1 after the tree was complete" | no |
| | real generator killed (KILL, TERM, INT), `head -c` (`t3:422-433`) | "FAIL: the stream ended with 3 (5) open inner nodes" or "leaf without a valid certificate", exit 1 | no |
| `pb_check.py` alone | no argument; missing file (`t1:289-298`) | exception, exit 1 | no |
| | empty file; newline only (`t1:299-304`) | "all entries as expected", exit 0 | **yes** |
| | first entry only of two (`t1:320`) | "all entries as expected", exit 0 (no expected number of entries) | yes, if two were meant; `structure_check.py` l.97 tests the 2 |
| | no NODE line; half of the bytes; no W line (`t1:305-319, 332`) | TypeError; ValueError; KeyError; exit 1 | no |
| | entry without weights (`t1:324`); also without the lines N and sumPstar (`t1:328`) | "SOME ENTRIES NOT AS EXPECTED", exit 1; "all entries as expected" with the bound 14480/3 | no (a true bound, larger than 4725; no threshold in this program) |
| `tree_check.py` | no argument, no threshold, missing, empty, newline only, no NODE (`t1:339-371`) | exception, exit 1 | no |
| | cuts with a missing entry or a broken leaf (`t1:372-389, 393-400, 407`) | "FAIL: a child is missing from the file", "FAIL: leaf without a valid certificate", ValueError; exit 1 | no |
| | cuts inside the last entry (f, h2, i); file twice (`t1:390, 401-406, 410`) | OK, exit 0 | prefix tolerance |
| `tree_check_stream.py` | workers 0, -1 (`t1:418-427`) | "ValueError: Number of processes must be at least 1", exit 1 | no |
| | workers 1000; `abc` (`t1:428-435`) | OK with the same counts; ValueError | no |
| | missing, empty, newline only, no NODE (`t1:436-455`) | exception, exit 1 | no |
| | cuts (`t1:456-511`) | as `tree_check.py` | prefix tolerance only |
| `check_class_trees.py` | no FILE:LINE argument (`t1:518`) | "ALL OK", exit 0 | **yes** |
| | wrong node line; line 99; line -4 (`t1:526-538`) | "root is the node line: False … SOME FAILED", exit 1; IndexError; "ALL OK" (the right node, counted from the end) | no; no; tolerance |
| | tree or node file missing or empty; cut tree (`t1:539-562`) | exception, exit 1; "SOME FAILED", exit 1 | no |
| | `WORKERS` = 0; 64 (`t1:563-570`) | ValueError, exit 1; OK | no |
| `structure_check.py` | tree of step 4: root entry only; tree of another node; empty; missing (`t2:10-47`) | "step 4: FAIL", "SOME STEP FAILED", exit 1; IndexError; FileNotFoundError | no |
| | maps file empty; 100 lines; cut line (`t2:48-73`) | step 2 FAIL ([0, 0, 0, 0]; [26, 26, 24, 24]); IndexError | no |
| | certificate file empty; first entry only; cut by 40 bytes (`t2:74-101`) | step 5 FAIL; step 5 FAIL (2 entries required); IndexError | no |
| | representatives file with 3 lines; empty (`t2:102-118`) | IndexError | no |
| `twisted_check.py` | one file removed; cut before the last entry; cut in a line (`t2:129-140, 147-152`) | "… OK: 127; missing: 1", "CHECK FAILED", exit 1 | no |
| | one file cut inside its last entry (`t2:141`) | accepted | prefix tolerance |
| | one file empty; directory missing (`t2:153, 181`) | IndexError; exception | no |
| | directory empty or with `run.log` only (`t2:171-180`) | "0; missing: 128", "CHECK FAILED", exit 1 | no |
| | extra file of a foreign root; extra file repeating a node (`t2:159-170`) | "ALL 128 TWISTED NODES CLOSED AT 4725"; totals 337 and 6901; 6881 | tolerance (totals are sums over files) |
| node builders | controls (`t2:189-210`) | published files reproduced byte for byte (128, 384, 4, 384 lines) | no |
| | `typeB_orbits.py` on empty input, 10 lines, 3,000 bytes (`t2:211-230`) | "nodes 0 orbits 0" (and the smaller counts), exit 0; no success word | count line only |
| | `typeB_maps.py` on empty input; missing files (`t2:215-241`) | IndexError; exceptions | no |
| `classnode_forced`, `dnode_forced` | no file argument; missing file (`t2:293-296, 303-306, 313-316, 323-326`) | no output, exit 2 | no |
| | empty file; file without node lines (`t2:297-302, 307-312, 317-322, 327-332`) | "# FILE: 0 lines, every line is the node of …", exit 0 | **yes** |
| | first 3 of 14 (33) lines (`t2:333, 362`) | "3 lines, every line …", exit 0 | yes, if all lines were meant (count printed, not tested) |
| | a line cut; file cut in a line; wrong mode (`t2:338-351, 357`) | "SOME LINE FAILS", exit 1 | no |
| | unknown mode word `xyz` (`t2:352, 367`) | `classnode_forced xyz` on the pair file: run as `pair`, success line, exit 0; `dnode_forced xyz` on the DT file: run as D,D, "SOME LINE FAILS", exit 1 | tolerance (the word is not refused) |
| `enode_forced` | no argument; missing index (`t2:372-375`) | no output, exit 2 | no |
| | empty node file, empty or full index (`t2:376-379, 383-386`) | "# 0 lines: ET 0, ED 0, EQ 0, EE 0 …", "# every line is the node of a case …", exit 0 | **yes** |
| | 5 node lines with the full index (`t2:387`) | "# 5 lines …", success line, exit 0 | yes, if 80 were meant |
| | node file with an empty or short index (`t2:380, 392`) | "index file too short", exit 1 | no |
| `lemma0` | reads nothing (`t2:279, 397`) | the stored line; exit 0 iff the four numbers are the expected ones | no |
| `w2_level6.py` | twisted list empty (`t3:16`) | "twisted nodes 0; …: 0", "ALL LEVEL-6 INPUTS OF (W2_7) CHECKED", exit 0 | **yes** |
| | twisted list with 2 of 128 lines (`t3:6`) | "twisted nodes 2; …: 2", same last line | yes, if 128 were meant |
| | index shorter; representatives file with 3 lines or empty (`t3:24, 43-60`) | IndexError | no |
| | node line cut (`t3:34`) | "FAILURE", exit 1 | no |
| | generator dies (boundary, before the last entry, in a line); writes nothing (`t3:61-84, 95`) | FAIL rows, "FAILURE", exit 1 | no |
| | generator dies inside the last entry (`t3:85`) | accepted with other bytes and sha256 | prefix tolerance |
| | no generator; no checker; node file missing (`t3:103-133`) | exception, exit 1 | no |
| `dnodes_run.py` | WORKERS 0, -1; 50 (`t3:149-165`) | ValueError, exit 1; as the control | no |
| | ONLY empty; child that does not exist; `FREE_MAX` 0; node files empty (`t3:166-177, 242`) | "children to run: 0", exit 0, no manifest line | exit status only (0.3, item 7) |
| | ONLY missing; unknown tag; no argument; short index (`t3:178-195, 246`) | exception or AssertionError, exit 1 | no |
| | TIMEOUT 1 s (`t3:196`) | "pbb=TIMEOUT", no `check=` | no |
| | generator writes nothing (`t3:201`) | FileNotFoundError | no |
| | generator dies without summary, dump cut with a missing entry (`t3:207-221`) | "pbb=CLOSED evals=1 … check=ERROR … FAIL: a child is missing" | field `pbb=` misleading (0.3, item 8); verdict right |
| | summary CLOSED, dump cut with a missing entry (`t3:227-236`) | "check=ERROR" | no |
| | dump cut inside the last entry (`t3:222, 237`) | "check=OK", bytes=133833 | prefix tolerance |
| `dnodes_pipe.py` (both) | N at a time 0, -1; 50 (`t3:261-279`, `t4:361`) | ValueError, exit 1, result file with headers only; as the control | no |
| | todo empty or comments only (`t3:280-289`, `t4:367`) | "children to run: 0 … done", exit 0, 0 result lines | exit status only |
| | todo missing; child 99; node 999; tag `xx`; two fields; `DN_RULES=xyz` (`t3:290-319`, `t4:355`) | exception, exit 1 | no |
| | generator killed by `timeout` (3, 4, 8 s) (`t3:320-335`, `t4:372`) | "pbb=TIMEOUT … stream_bytes_so_far=…"; checker file: FAIL, open inner nodes | no |
| | generator writes nothing; dies without summary (4 cuts) (`t3:336-374`, `t4:397-408`) | "pbb=ABORTED", no check=OK | no |
| | summary CLOSED, stream cut with a missing entry (`t3:375-398`, `t4:379-390`) | "check=FAILED" | no |
| | summary CLOSED, stream cut inside the last entry (`t3:399`, `t4:391`) | "check=OK", bytes=133833 | prefix tolerance |
| | no checker binary (`t3:407`) | "missing … build it first", exit 1 | no |
| `enodes_run.py` | W 0, -1; 50 (`t4:26-42`) | ValueError, exit 1; as the control | no |
| | a name that selects nothing (`t4:43`) | "roots to close: 0", "DONE: 0 roots, check=OK 0", exit 0 | exit status only |
| | node file empty, 40 of 80 lines, cut; index empty or missing (`t4:111-140`) | AssertionError (80 required); FileNotFoundError | no |
| | TIMEOUT 1 s (`t4:59`) | "pbb=TIMEOUT after 5 s …", "check=OK 0" | no |
| | generator dies without summary or is killed; dump with a missing entry (`t4:70-84, 105`) | "pbb=CLOSED evals=1 … check=FAIL … a child is missing" | field `pbb=` misleading; verdict right |
| | dump cut inside the last entry (`t4:85, 100`) | "check=OK", bytes=675135 | prefix tolerance |
| | generator writes nothing; no checker (`t4:64, 141`) | FileNotFoundError | no |
| `et_pipe.py` | name that is not a root; no argument (`t4:155-162`) | IndexError, exit 1 | no |
| | generator writes nothing; dies without summary (4 cuts) (`t4:163-182`) | "pbb=ABORTED … check=FAIL" | no |
| | summary CLOSED, stream cut with a missing entry (`t4:183-194`) | "check=FAIL" | no |
| | summary CLOSED, stream cut inside the last entry (`t4:195`) | "check=OK", bytes=675135 | prefix tolerance |
| | real generator killed after 3 s, 9 s (`t4:199-208`) | "pbb=ABORTED … check=FAIL … 4 open inner nodes" | no |
| `e_designs_check.py` | `trees` empty; 71 of 72; 2 of 72 (`t4:242-265`) | "certificate files: 0 (71, 2); … not accepted: 0"; "…: False"; exit 0 | **yes** for a reader of "not accepted: 0"; the count and "False" show it |
| | file cut before its last entry; foreign tree; empty file; copy under another name (`t4:266-273, 282-305`) | "not accepted: 1" | no |
| | file cut inside its last entry (`t4:274`) | not accepted (bytes and sha256 differ from the table) | no (tolerance refused) |
| | `children_E.txt` empty, 50 lines (`t4:306-321`) | "roots of the designs agent: 0 (50) …; only here 104 (54)" | no success word; count shows it |
| | `tableE.tsv` empty or one line (`t4:322-336`) | IndexError | no |
| `check_line.sh` | stream cut with a missing entry; nothing (`t3:442-453, 460`) | "checker_exit 1" and the FAIL line | no |
| | stream cut inside the last entry (`t3:454`) | "checker_exit 0 … OK", bytes 863733 | prefix tolerance; refused by `compare_results.py` |
| | generator ends with status 1 after a complete stream (`t3:457`) | same RESULT line as the control | generator status ignored (0.3, item 9) |
| | line 999; no argument (`t3:463-468`) | "no such line in roots_reductions.txt", exit 2 | no |
| `compare_results.py` | no file; empty file (`t3:482-487`) | "lines 0 (distinct 0): equal to tableE.tsv 0, mismatch 0", exit 0 | **yes** for a reader of "mismatch 0" |
| | RESULT line of a cut stream accepted by the checker (`t3:478`) | "MISMATCH … equal to tableE.tsv 0, mismatch 1"; exit 0 | no (the line is right; the exit status is 0 also with a mismatch) |
| | RESULT line with FAIL; missing file (`t3:473, 488`) | AttributeError; exception; exit 1 | no |
| `l6b_close.py` | workers 0, -1; index 99; no argument (`t3:507-524, 529`) | ValueError; IndexError; exception; exit 1 | no |
| | index -1 (`t3:525`) | "pair-1 … OK", "DONE 1 nodes, 1 OK" | tolerance |
| | real generator killed after 6 s (`t3:535`) | "pair03 \| FAIL: … a child is missing", "DONE 1 nodes, 0 OK", exit 0 | no (row and count right; exit status 0) |

## Table 2. Stored records of the runs behind the claims (parts (b), (c))

The member and line of every field, and the other agents' members, are in Section 4. "V2" is Verifier 2. The last column names the script of the author that reads the field and tests it, or says that the author's scripts rely on the checker's word OK and only record the field.

| run | field | value in the stored record | expected value and its source | script that tests it |
|---|---|---|---|---|
| C9 `lemma0` | four counts, `lemma0.log` : 1 | 1666560; 208320; 208320; 0 | constants of `lemma0.cpp` l.28; run again here | `lemma0.cpp` l.28 (exit status) |
| C9 forced tests of the class nodes | line count in the last line of each log | 14; 5; 33; 21; 124; 80 | node lines of the published node files: 14; 5; 33; 21; 124; 80 (counted here); logs reproduced line for line here | none (count printed only; `enodes_run.py` l.14 and `l6b_close.py` l.44 assert 80 and 14 for the same node files) |
| C9 `structure_check.py` | `structure_check.log` : 1 to 7 | 384 nodes; [96, 96, 96, 96]; 32 nodes; ALL STEPS PASS | $3\cdot8\cdot8\cdot2=384$; $4\cdot96$ | `structure_check.py` l.57, step 2, l.115 |
| C10 R3 (ii) | inner, leaves, bound; tree file bytes, sha256, entries | 401; 12523; 2168770/459; 76,220,960 bytes; `3f57c640…`; 12,925 entries | V2 `treechk_4725.log` (401, 12523, same bound), `r3_xcheck.log` (12925, 401, 12523); designs `v2rec.tsv` (bytes, sha256) | `structure_check.py` step 4 (root and the word OK); counts recorded only |
| C10 R3 (iii), (iv) | two bounds | 14179735/3096; 9735245/2064 | V2 `r3_nodes.log`, `aE_check.log` | `structure_check.py` l.97 (2 entries), step 5 |
| C10 R4 | nodes found, missing, inner, leaves; 128 stored files | 128; 0; 336; 6880 | assert 128 (l.42); V2 `structure-theorem-check.md` l.156 (336, 6,880); designs (128 files; 112 + 16 trees of 21 and 423); rechecked here | `twisted_check.py` l.42, 54-57 |
| C10 R3$'$ | inner, leaves, bytes, sha256 of 3 streams | 847 and 26291, 160295220 bytes, `305d3b4e…`; 1195 bytes `0875411a…`; 2039 bytes `9d20ef24…` | V2 `w2pipe_result.txt` : 1 to 3, all fields equal | `w2_level6.py` l.27 (word OK); recorded only |
| C10 R4$'$ | count line; 128 manifest lines | 128 nodes, 128 closed; 2216; 55008 | V2 `w2pipe_result.txt` : 4 to 131, all five fields equal on 128 of 128 | `w2_level6.py` l.40, 44 (word OK per node); the number 128 is not tested by it |
| C11 (T19) designs' trees | 20 lines: root True, check OK, inner, leaves, bytes, sha256 | sums 17,281 and 643,464 | 17 stored trees of the designs zip (sha256 equal); its README for class 3, class 4, UV 0; V2 `chk_c3.log`, `chk_uv0.log`, `big3.log` | `check_class_trees.py` l.18, 23, 26 (root and word OK); counts recorded only |
| C11 (T19) own trees, 16 stored | entries, inner, leaves, bytes, sha256 | sums 206 and 5,590 | the 16 stored files (sha256, root tie, recheck here) | none stored beyond the checker's word; root tie in the stored log for UV 1 to 4 only |
| C11 (T19) own tree of pair class 3 | entries, inner, leaves, bytes, sha256 | 42226; 1012; 41213; 476139128; `3ac3c8fd…` | designs `reductions_big_trees_regenerated.txt` (same); regenerated here (`c34`) | none (word OK) |
| C11 (T19) own tree of pair class 4 | the same fields | 122411; 3341; 119069; 924237846; `c5a88155…` | no other agent; regenerated here with the same values (`c34`) | none (word OK) |
| C11 (T19) own tree of UV class 0 | the same fields, and line 31 (root True) | 461064; 11980; 449083; 2790242017; `d5d15b4c…` | no other agent; regenerated here with the same values and the root from node line 0 (`rg`) | none (word OK) |
| C11 (T178) | 1,013 manifest lines: check, root_ok, inner, leaves, bytes, sha256; totals | 1,013 check=OK; 64,357; 2,482,251; 18,621,763,393 bytes | `children.txt` (1,013, same set); 915 stored trees (rechecked here); V2 `redchk_v1.txt` (900 of 900) and `redpipe_r2.txt` (35 of 35); 75 regenerated here (75 of 75); the 3 pipe-machine children regenerated here (3 of 3) | `dnodes_run.py` l.94, 99 and `dnodes_pipe.py` l.57-60 (word OK, root); `selfcheck_compare.py` compares regenerated lines with the manifest |
| C11 (T80) designs' 72 files | accepted, not accepted, inner, leaves, truth value | 72; 0; 59; 2732; True | `tableE.tsv` (bytes, sha256, inner, leaves per file) | `e_designs_check.py` l.8, 33-35, 41 |
| C11 (T80) designs' 32 streams | 32 RESULT lines: bytes, sha256, checker exit, entries, inner, leaves | lines 0 to 31, all "checker_exit 0 … OK" | `tableE.tsv`: 32 of 32 equal; V2 `collect_table.txt` rows "des" (104 sha256 of the table) | `compare_results.py` l.20 |
| C11 (T80) own generator | 104 manifest lines; totals | 104; 77,719; 4,298,526; 67,510,505,270 bytes | V2 `collect_table.txt` rows "pbb": counts and bound equal 104 of 104, byte formula 104 of 104; 71 stored trees rechecked here; V2 `theorem-E-check.md` l.168 | `enodes_run.py` l.14, 57; `et_pipe.py` l.27; `v2cmp.py` l.28, 36 |
| C11 (T14) | 14 manifest lines; 14 rows "OK" | 14; 4,644; 169,346; 1,458,489,418 bytes | V2 `r7pipe_result.log`: all five fields equal 14 of 14, root tie 14 of 14 | `l6b_close.py` l.38, 44, 47 (word OK, 14 lines) |

## 1. Method, words, stand-ins

**Words.** *tested*: run here in this follow-up; the log is named with its line number (`t1:131` means line 131 of `A2/t1_checkers.log`; `t2` = `t2_static.log`, `t3` = `t3_drivers.log`, `t4` = `t4_kinde.log`, `sw` = `sweep.log`, `rc` = `records_check.log`, `c34` = `c34_regen.log`, `rg` = `regen_gap.log`). *read*: read in the source, file and line given. *measured*: taken from a stored file, which is named as zip : member : line. *assumed*: not checked.

**Programs.** All members are the published ones; their sha256 values are those of Section 2 of `integer-ranges-A.md` and are printed again at the head of each log. The checker binary is built from the published `tree_check_fast.cpp` (sha256 `3f9c86d6…`) with the compile line of its header. Two kinds of change were needed and are the only ones:

1. *Generator stand-ins.* To make a generator die at a chosen byte, the drivers are given `A2/gen_wrap.py` under the name of the generator (`pbb`); it runs the real published generator (`pbb.real`, built from the published `pbb.cpp`), keeps its dump, and then writes the dump complete (control), cut (`GENCUT` = half, boundary, lastentry, afterweights), with or without the generator's summary line, or nothing. For `check_line.sh` the generator `nclose` of the designs agent is replaced by `A2/nclose_standin.py`, which writes the stored certificate `EE_0_0.txt` complete or cut. The drivers and the checker are unchanged. The kills of the real generator (signals KILL, TERM, INT, `timeout`, `head -c`) use no stand-in.
2. *Directory names.* `enodes_run.py`, `et_pipe.py`, `e_designs_check.py` name fixed directories (`/home/factory-user/work/hats/d6/`, `/tmp/thE/`, `/tmp/en/`, `/tmp/en2/`, `/tmp/dE/`). These exist on this machine and hold the author's records, so the tests run copies in which only these strings are replaced: 3 strings in `enodes_run.py` (1 line), 1 string in `et_pipe.py` (1 line), 5 strings in `e_designs_check.py` (4 lines). The diffs are printed in `t4:7-16` and `t4:216-232`. `compare_results.py` (reads `/tmp/dEfinal/theoremE-trees/tableE.tsv`, which equals the copy in the designs zip) and `l6b_close.py` (reads the node file under `d6/ex/ctpub/`, equal to the published `l6b/pair_classes.nodes.txt`, `t3:500-501`) were run unchanged.

**Test trees.** `own_trees/uv_class01.txt` (32,043 bytes; 23 entries in file mode, 1 inner node, 21 leaves) and `own_trees/pair_class12.txt` (1,996,719 bytes; 513 entries, 19 inner nodes, 493 leaves) of `class-node-trees-4725.zip`; the certificate `EE_0_0.txt` (863,756 bytes, 4 inner nodes, 169 leaves) of the designs zip; the children `qd 12 0` (133,880 bytes) and `qd 2 0` (209,040,612 bytes) of `kindD-closures.zip`; the roots `L09_EQ` (675,185 bytes) and `L08_EQ` (542,508,950 bytes) of `kindE-closures.zip`. The cut copies are made by `A2/mk_trunc.py`: `a_midline` (half of the bytes, inside a line), `b_midentry_afterW` and `b2_midentry_halfweights` (inside an entry), `c_boundary` (at an entry boundary near the middle), `d_first_inner_only` (the root entry with its BRANCH line, all children missing), `e_last_entry_missing` (cut after the last complete entry before the last one: the last leaf is missing), `f_last_after_weights`, `g_last_half_weights`, `h_last_cut_after_colon`, `h2_last_cut_token`, `i_no_final_newline` (cuts inside the last entry), `j_one_leaf_deleted`, `k_empty`, `l_newline`, `m_no_node`, `n_twice`.

**What "false success" means here.** A line or exit status that a driver or a reader would take as "accepted" although nothing, or not everything that the line speaks about, was checked. A line that is printed together with a count (for example "0 lines") is listed as a false success when the success words do not depend on the count; whether the count in the *stored* log has the expected value is the subject of Section 4.

## 2. Tests, program by program (part (a))

### 2.1 `tree_check_fast.cpp` (the checker of all streams)

- **Thread count** (tested, `t1:13-67`). `OMP_NUM_THREADS` = 0, -1, `abc` and the empty string: libgomp prints "Invalid value for environment variable OMP_NUM_THREADS" on standard error and the program runs with the default number of threads; the output line is the same as with 1 thread ("OK; … inner nodes 19, leaves 493 …"), exit 0, in file mode and in stream mode. 1000 threads for 493 leaves, and `OMP_THREAD_LIMIT=1`: the same line. No setting makes the program skip leaves.
- **Arguments and files** (tested, `t1:70-108`). No argument or no threshold: "usage: …", exit 2. File missing: "open: No such file or directory", exit 2. File of mode 000: "open: Permission denied", exit 2. A directory: "mmap: No such device", exit 2. Empty file in file mode: "mmap: Invalid argument", exit 2. Empty stream, `/dev/null`, closed standard input, a file with a newline only, a text without a NODE line: "FAIL: no entry", exit 1.
- **Root** (tested, `t1:111-128`). Root of another tree: "FAIL: the root of the file is not the given node" (stream: "of the stream"), exit 1. Empty string as root: the same FAIL. Root `-` or no root argument: the tree is accepted whatever its root is. This is the documented meaning of `-`; the drivers behind the claims always pass the root made from the node line (read: `w2_level6.py` l.25, `dnodes_run.py` l.92, `dnodes_pipe.py` l.47-48, `enodes_run.py` l.52, `et_pipe.py` l.16, `e_designs_check.py` l.30, `check_line.sh` l.16, `l6b_close.py` l.35).
- **Cut files and streams** (tested, `t1:131-286`). Every cut that removes an entry, or part of an entry other than the last, is refused with exit 1: file mode "FAIL: a child is missing from the file"; stream mode "FAIL: the stream ended with N open inner nodes (children missing, …)", "FAIL: leaf without a valid certificate with bound <= tau", or "FAIL: entry N is not a due child of the innermost open node" (one leaf deleted from the middle). Accepted with exit 0 and the full counts are three cuts **inside the last entry**: after its last weight line (`f`: the lines `sumPstar`, `N`, `bound_approx` of the last entry are missing), before the last token of its last weight line (`h2`), and without the final newline (`i`). See Section 3.2: in these cases the tree is complete and every leaf, the last one too, has a certificate that the checker recomputes; the byte count and the sha256 differ from those of the complete stream.
- **File given twice** (tested, `t1:203-208, 281-286`). File mode: OK, "entries in the file" doubled (46 and 1026), inner nodes and leaves unchanged (the file mode looks entries up by block string). Stream mode: "FAIL: entry 1 after the tree was complete", exit 1.

### 2.2 `pb_check.py`, `tree_check.py`, `tree_check_stream.py` (first version), `check_class_trees.py`

- `pb_check.py` alone (tested, `t1:289-336`). No argument, missing file: exception, exit 1. **Empty file, or a newline only: "all entries as expected", exit 0** (the loop over the entries runs zero times; read l.87-97). **False success.** First entry only of the two-entry file: "all entries as expected" (the program does not know how many entries there should be). Text without NODE: TypeError. Half of the bytes: ValueError. An entry without its weight lines: the recomputed $N$ differs from the stated one, "SOME ENTRIES NOT AS EXPECTED", exit 1. An entry without weight lines and without the lines `N` and `sumPstar`: "all entries as expected" with the bound $\frac{14480}{3}=4826.67$ (a true bound; the stand-alone program compares with the values stated in the file, not with a threshold). No run behind a claim rests on the stand-alone line: `structure_check.py` step 5 requires exactly 2 entries (l.97) and compares the bounds.
- `tree_check.py` (tested, `t1:339-412`). No argument, no threshold, missing file, empty file, newline only, text without NODE: exception, exit 1. Cuts `a` to `e`, `g`, `j`: "FAIL: a child is missing from the file" or "FAIL: leaf without a valid certificate", exit 1. Cut `h`: ValueError, exit 1. Cuts `f`, `h2`, `i` and the doubled file: OK, as for the C++ checker in file mode.
- `tree_check_stream.py` (tested, `t1:415-511`). Workers 0 or -1: "ValueError: Number of processes must be at least 1", exit 1. Workers 1000: OK, same counts. Workers `abc`: ValueError. Missing, empty, newline-only file: exception, exit 1. Cuts: as `tree_check.py`.
- `check_class_trees.py` (tested, `t1:514-570`). **With the node file and the threshold but no FILE:LINE argument: prints "ALL OK", exit 0** (read l.11-12, 26: `allok` starts as True and the loop runs zero times). **False success.** Wrong node line: "root is the node line: False … SOME FAILED", exit 1. Line 99: IndexError. Line -4: accepted, "ALL OK" (Python counts from the end; -4 of 5 lines is line 1, the right node; the printed line says "line -4"). Missing or empty tree file, missing or empty node file: exception, exit 1. Cut tree: "SOME FAILED", exit 1. `WORKERS=0`: ValueError. `WORKERS=64` for 21 leaves: OK.

### 2.3 `structure_check.py`, `twisted_check.py`, node builders

- `structure_check.py` (tested, `t2:10-118`). Tree of step 4 reduced to its root entry: "step 4: FAIL … a child is missing", "SOME STEP FAILED", exit 1. A valid tree of another node in its place: step 4 FAIL (root test), exit 1. Empty tree file: IndexError; missing: FileNotFoundError. `typeB_orbit_maps.txt` empty: step 2 FAIL (nodes per representative [0, 0, 0, 0]); first 100 lines: FAIL ([26, 26, 24, 24]); cut inside a line: IndexError. `typeB_twisted_certs.txt` empty: step 5 FAIL; first entry only: FAIL (2 entries required, l.97); cut by 40 bytes: IndexError. `typeB_orbit_reps.txt` with 3 lines or empty: IndexError. **No false success.**
- `twisted_check.py` (tested, `t2:121-187`). Control: 128 files, "inner nodes 336, leaves 6880", as stored. One file removed: "… OK: 127; missing: 1", "CHECK FAILED", exit 1. One file cut before its last entry, or in the middle of a line: "CHECK FAILED". One file cut inside its last entry after the last weight line: accepted (the tolerance of 2.1). One file empty: IndexError. Directory empty or with `run.log` only: "0; missing: 128", "CHECK FAILED". Directory missing: exception. **An extra file whose root is not one of the 128 nodes: the last line is still "ALL 128 TWISTED NODES CLOSED AT 4725", and the totals change (inner 337, leaves 6901); an extra file that repeats a node: leaves 6881.** The statement of the last line is still true (all 128 nodes are found, read l.52-57); the totals are sums over files, not over nodes. The published directory has exactly 128 files `node_*.txt` (`rc`, Section 2), so the stored totals are sums over the 128 nodes.
- Node builders (tested, `t2:189-241`). `twisted_nodes.py` and `typeB_universal.py` read no input file; run again they write the published files byte for byte (128 and 384 lines). `typeB_orbits.py` and `typeB_maps.py` likewise reproduce the published files (4 and 384 lines). `typeB_orbits.py` on an empty input: "nodes 0 orbits 0", exit 0, a representative file of 1 byte; on 10 lines or on 3,000 bytes: it runs on what it finds, exit 0. These programs print no success word; their count line is the record ("nodes 384 orbits 4" in the stored log). `typeB_maps.py` on empty input: IndexError. Missing files: exceptions. The outputs are consumed by `structure_check.py`, which rebuilds the 384 nodes independently (step 1, l.57) and tests the maps (step 2), and by `twisted_check.py`, which rebuilds the 128 nodes (l.42).

### 2.4 Forced tests: `classnode_forced.cpp`, `dnode_forced.cpp`, `enode_forced.cpp`, `lemma0.cpp`

Controls (tested, `t2:279-292`): run on the published node files, the programs reproduce the stored logs line for line (14, 5, 33, 21, 124 and 80 lines; `lemma0` 1 line).

- No file argument or a missing file: no output, exit 2 (`t2:293-296, 303-306, 313-316, 323-326, 372-375`).
- **Empty node file, or a file without a line that begins with "6 "**: `classnode_forced` and `dnode_forced` print "# FILE: 0 lines, every line is the node of …" and end with exit 0 (`t2:297-302, 307-312, 317-322, 327-332`); `enode_forced` with an empty node file and an empty or full index prints "# 0 lines: ET 0, ED 0, EQ 0, EE 0; …" and "# every line is the node of a case …", exit 0 (`t2:376-379, 383-386`). **False success**: the success words and the exit status do not depend on the number of lines (read: `classnode_forced.cpp` l.79-80, `dnode_forced.cpp` l.68, `enode_forced.cpp` l.110). The count is printed.
- A part of the file: the first 3 of 14 lines: "3 lines, every line …", exit 0 (`t2:333`); the first 5 node lines of 80 with the full index: "# 5 lines …", exit 0 (`t2:387`). The count is printed and no script compares it with 14 or 80.
- A line cut after 60 numbers, or the file cut inside a line: "SOME LINE FAILS", exit 1 (`t2:338-346`). Node file with a shorter index: "index file too short", exit 1 (`t2:380, 392`).
- Wrong mode word: `uv` on the pair file and `pair` on the UV file: "SOME LINE FAILS", exit 1 (`t2:347, 357`). **An unknown mode word is not refused**: `classnode_forced` takes every word other than `uv` as `pair` (read l.27; `xyz` on the pair file passes, `t2:352`), `dnode_forced` takes every word other than `qd` and `dt` as D,D (read l.50; `xyz` on the DT file is run as D,D and ends with "SOME LINE FAILS", exit 1, `t2:367`).
- `lemma0` reads nothing; its exit status tests the four numbers 1666560, 208320, 208320, 0 (read l.28).

### 2.5 `w2_level6.py`

Tested, `t3:6-133`; the generator is the stand-in.

- **`twisted_nodes.txt` and `twisted_nodes.idx` empty: "twisted nodes 0; closed and exactly checked at 4712: 0; …" and then "ALL LEVEL-6 INPUTS OF (W2_7) CHECKED", exit 0; the manifest has 3 lines** (`t3:16-23`). With the first 2 of the 128 lines: "twisted nodes 2; … : 2" and the same last line (`t3:6-15`). **False success of the last line**: it depends only on `allok` (read l.30-44), and the program holds no expected number of twisted nodes. The count line shows the number.
- Index shorter than the node file: IndexError. A node line cut: "FAILURE", exit 1. `typeB_orbit_reps.txt` with 3 lines or empty: IndexError (`t3:24-60`).
- Generator dies (cut at an entry boundary, before the last entry, in the middle of a line): rows "FAIL: … a child is missing from the file" or "leaf without a valid certificate", last line "FAILURE", exit 1 (`t3:61-84`). Generator dies inside the last entry after its last weight line: accepted, with other byte counts and sha256 (160,295,169 instead of 160,295,220 bytes; 1,146 instead of 1,195; 1,990 instead of 2,039) (`t3:85-94`). Generator writes nothing: FAIL rows, "FAILURE" (`t3:95`). No generator, no checker binary, node file missing: exception, exit 1 (`t3:103-133`).

### 2.6 `dnodes_run.py`

Tested, `t3:139-252`.

- Controls with `CHECKER=fast` and `CHECKER=py`: both give the values of the published manifest line of `qd 12 0` (inner=3, leaves=71, bytes=133880, sha256 `1e282cdb…`). The line written has `checker=fast` or `checker=py` (read l.98); the published line of this child has no `checker=` field (Section 6).
- WORKERS 0 or -1: ValueError, exit 1. WORKERS 50 for one child: as the control.
- A selection that selects nothing (empty ONLY file, a child that does not exist, `FREE_MAX` = 0, empty node and index files): "children to run: 0", exit 0, no manifest line (`t3:166-177, 242`). No success word is printed; the exit status is 0.
- ONLY file missing, unknown tag, no argument: exception. Index shorter than the node file: AssertionError.
- TIMEOUT 1 s: the driver kills the generator; the line has "pbb=TIMEOUT" and no `check=` field; exit 0 (`t3:196`).
- Generator writes nothing: FileNotFoundError (`t3:201`).
- **Generator dies without its summary line: the line says "root_bound=node pbb=CLOSED evals=1"** (read l.82-84: when the summary is not found the driver takes the case "the node is closed at once"). The field `pbb=` is therefore not evidence that the generator ended well. The verdict field is not affected: for the cuts half, boundary, lastentry the line has "check=ERROR … FAIL: a child is missing" (`t3:207-221`); for the cut inside the last entry "check=OK" with bytes=133833 (`t3:222`).
- The driver's exit status is 0 in all these cases; acceptance is the string " check=OK " in the line, which needs the checker's "OK" and the root test (read l.94, 99).

### 2.7 `dnodes_pipe.py` (both versions)

Version of `kindD-closures.zip` (sha256 `eeb4fb2d…`): tested, `t3:254-420`. Version of `kindE-closures.zip`, `src/` (sha256 `cfbb0c3e…`): tested, `t4:343-408`; that package holds no `dnodes_run.py`, which the driver imports, and uses the program only in the mode `--hash` (the middle of the pipe of `et_pipe.py`); the driver tests ran it with `dnodes_run.py` and the nodes of `kindD-closures.zip`.

- Control: the published values of `qd 12 0`, with `checker=fast-stream`. With `DN_RULES=DFR`: the same and "rules=DFR rleaves=0". `DN_RULES=xyz`: AssertionError.
- "N at a time" 0 or -1: ValueError, exit 1; the result file then has its 3 header lines and no result line. 50 for one child: as the control.
- Todo list empty, or comments only: "children to run: 0 … done", exit 0, result file with 3 header lines and 0 result lines. Todo missing, child 99, node 999, tag `xx`, a line with two fields: exception, exit 1.
- TIMEOUT 3 s, 4 s, 8 s on `qd 2 0`: `timeout` kills the generator in the middle of the stream; line "pbb=TIMEOUT evals=-1 … stream_bytes_so_far=6696768" (23,627,360; 11,407,475); the checker's file says "FAIL: the stream ended with 3 (4) open inner nodes"; no "check=OK" (`t3:320-335`, `t4:372-378`).
- Generator writes nothing: "pbb=ABORTED … stream_bytes_so_far=0". Generator dies without summary (all four cuts): "pbb=ABORTED", no "check=OK", even where the checker accepted the cut inside the last entry (read l.60: status CLOSED, checker OK and an empty note are all required) (`t3:336-374`).
- Summary CLOSED but stream cut (half, boundary, lastentry): "check=FAILED" with the checker's FAIL text. Cut inside the last entry after the last weight line: "check=OK" with bytes=133833 and sha256 `d765413b…` instead of 133880 and `1e282cdb…` (`t3:375-406`, `t4:379-396`).
- Checker binary missing: "missing … build it first", exit 1.
- The middle of the pipe (`--hash`), both versions (`t3:411-420`): right byte count and sha256; empty input gives `e3b0c442… 0`; a reader that closes early gives the note "checker_closed_the_pipe", which makes the driver refuse (l.60).

### 2.8 `enodes_run.py`, `et_pipe.py`

`enodes_run.py` (tested, `t4:21-148`; copy with 3 directory strings replaced).

- Control `L09_EQ`: the published line (inner=2, leaves=85, bytes=675185, sha256 `19626492…`), "DONE: 1 roots, check=OK 1".
- W = 0 or -1: ValueError, exit 1. W = 50 for one root: as the control. TIMEOUT `abc`, no argument: exception.
- A name that selects nothing: "roots to close: 0" and "DONE: 0 roots, check=OK 0", exit 0 (`t4:43`). No false success word; the count is 0.
- Node file empty, with 40 of 80 lines, cut to 20,000 bytes; index empty: AssertionError (read l.14: exactly 80 node lines and 80 index lines). Index missing: FileNotFoundError.
- TIMEOUT 1 s on `L08_EQ`: "pbb=TIMEOUT after 5 s, 14777947 bytes written", "check=OK 0" (`t4:59`).
- Generator writes nothing: FileNotFoundError. **Generator dies without summary: "root_bound=node pbb=CLOSED evals=1"** (read l.49-50, the same default as in `dnodes_run.py`), then "check=FAIL … a child is missing from the file" for the cuts half, boundary, lastentry, and "check=OK … bytes=675135" for the cut inside the last entry (`t4:70-89`). Real generator killed from outside after 6 s on `L08_EQ`: "pbb=CLOSED evals=1 … check=FAIL … a child is missing", "DONE: 1 roots, check=OK 0" (`t4:105`).
- Summary CLOSED and dump cut: "check=FAIL" (boundary, lastentry); "check=OK" with 675,135 bytes for the cut inside the last entry (`t4:90-104`).
- Exit status 0 in all cases that reach the last line; acceptance is " check=OK " (read l.57, 71).

`et_pipe.py` (tested, `t4:151-214`; copy with 1 directory string replaced).

- Control `L09_EQ`: the published values, "mode=stream".
- A name that is not a root, no argument: IndexError, exit 1.
- Generator writes nothing: "pbb=ABORTED … check=FAIL … FAIL: no entry"; the hash record is `e3b0c442… 0`.
- Generator dies without summary: "pbb=ABORTED … check=FAIL" for all four cuts; for the cut inside the last entry the checker's own file says OK, and the driver still writes check=FAIL because the summary is missing (read l.27).
- Summary CLOSED, stream cut: half: "check=FAIL … leaf without a valid certificate"; boundary, lastentry: "check=FAIL … the stream ended with 2 (1) open inner nodes"; inside the last entry: "check=OK … bytes=675135 sha256=93a062d1…" instead of 675185 and `19626492…` (`t4:183-198`).
- **Real generator killed from outside after 3 s and after 9 s on `L08_EQ`** (7,448,419 and 22,253,305 of 542,508,950 bytes had passed): "pbb=ABORTED evals=-1 … check=FAIL … the stream ended with 4 open inner nodes" (`t4:199-208`).
- Checker binary missing: "check=FAIL checker_closed_the_pipe …".
- The program's exit status is 0 in all cases that reach the last line; acceptance is " check=OK ".

### 2.9 `e_designs_check.py`, `check_line.sh`, `compare_results.py`

`e_designs_check.py` (tested, `t4:233-336`; copy with 5 directory strings replaced). The program prints counts and one truth value, has no final success word, and ends with exit 0 whenever it reaches its end.

- Control: the three lines of the stored `e_designs_check.log` ("… common 104 …", "certificate files: 72; accepted …: 72; not accepted: 0; inner nodes 59, leaves 2732", "… exactly the 60 EE roots and the EQ roots of lines 9 to 20: True"); the file `roots_reductions.txt` it writes equals the published one.
- Directory `trees` empty: "certificate files: 0; accepted …: 0; not accepted: 0" and "…: False". With 71 of the 72 files: "71; … 71; not accepted: 0" and "False". With 2 files: "2; 2; 0", "False". The truth value (read l.39-41: the set of roots of the accepted files must equal the set of the 72 expected roots) is what shows a missing file; a reader who looks only at "not accepted: 0" would be misled.
- One file cut before its last entry: "not accepted: 1" (checker FAIL). One file cut inside its last entry after the last weight line: the checker says OK and the file is **not** accepted, because bytes and sha256 differ from `tableE.tsv` (read l.33, 35) (`t4:274`). A valid tree of a node that is not a root, an empty file: "FAIL: its root is not a root made here". A copy of an accepted file under another name: not accepted (no row of the table).
- `children_E.txt` empty or with 50 of 104 lines: the first line shows "roots of the designs agent: 0 (50) …; only here 104 (54)"; the other lines are as in the control. `tableE.tsv` empty or with one line: IndexError.

`check_line.sh` (tested, `t3:439-468`; generator replaced by the stand-in).

- Control line 44: "RESULT … bytes 863756 sha256 7941edec… checker_exit 0 -: OK; … inner nodes 4, leaves 169".
- Stream cut (`a`, `c`, `d`, `e`): "checker_exit 1" and the checker's FAIL line. Cut `f`: "checker_exit 0 … OK" with bytes 863733 and sha256 `c55047af…`.
- **The generator's exit status is not looked at** (read l.16-17: only `PIPESTATUS[2]`): a generator that writes the complete stream and ends with status 1 gives the same RESULT line as the control (`t3:457`). A generator that writes nothing: "bytes 0 … checker_exit 1 … FAIL: no entry".
- Line 999 or no argument: "no such line in roots_reductions.txt", exit 2. In all other cases the script itself ends with exit 0.

`compare_results.py` (tested, `t3:469-498`).

- RESULT line of the control: "EQUAL to tableE.tsv … equal to tableE.tsv 1, mismatch 0". RESULT line of the stream cut inside its last entry: **"MISMATCH"** (bytes and sha256) and "equal to tableE.tsv 0, mismatch 1"; the exit status is 0 all the same (the program has no exit statement; its last line is the record). A RESULT line with a FAIL text: AttributeError, exit 1.
- **No file, or an empty file: "lines 0 (distinct 0): equal to tableE.tsv 0, mismatch 0", exit 0.** No success word; a reader who looks only at "mismatch 0" would be misled. Missing file: exception.
- The published `large_results.log` and `line31.log`: 17 lines, 17 EQUAL.

### 2.10 `l6b_close.py`

Tested, `t3:502-540`. Control (classes 9 and 5): the manifest values, "DONE 2 nodes, 2 OK". Workers 0 or -1: ValueError, exit 1. Index 99: IndexError. **Index -1: accepted as "pair-1"** (Python counts from the end: node 13), "DONE 1 nodes, 1 OK". No argument: exception. The node file must have 14 lines (read l.44). Real generator killed from outside after 6 s on class 3: "pair03 | FAIL: … a child is missing from the file", "DONE 1 nodes, 0 OK", exit 0. The driver's exit status is 0 whatever the rows say; acceptance is "| OK |" in the row and the count in the last line (read l.38, 47).

## 3. The completeness test of the checker; what the drivers need for their success line (part (c))

### 3.1 Where the word OK is printed

Read in `tree_check_fast.cpp` (sha256 `3f9c86d6…`). Stream mode: the line "-: OK; …" is printed at l.197 only, after the end of the input, after the last batch of leaves has been checked (l.193), after the test that an entry was read (l.194) and after the test that the stack of open inner nodes is empty (l.195: otherwise "FAIL: the stream ended with N open inner nodes"). Each inner node puts all its $k^2+k+1$ children on its list of due children (l.169-171), an entry must be a due child of the innermost open node (l.166), and a node leaves the stack only when its list is empty (l.180). File mode: "OK" is printed at l.242 only, after every child of every inner node was found in the file (l.222: otherwise "FAIL: a child is missing from the file") and every leaf has passed (l.239). The exit status is 0 exactly when the OK line is printed (l.199, 244). In the Python checkers the verdict "OK" is returned at `tree_check.py` l.55 and `tree_check_stream.py` l.70, after the same two tests (l.43 and l.53; l.60 and l.68).

So an OK line cannot be printed while a child of an inner node is missing: neither in the middle of the stream nor at its end.

### 3.2 Probe: every prefix of a real tree

Tested, `sw` (`A2/sweep.py`). The checker was given **every** prefix of `uv_class01.txt` (all 32,043 lengths from 0 to 32,042), in stream mode and in file mode, with the right root.

| mode | prefixes | exit 0 with an OK line | exit 1 | exit 2 | smallest accepted length | accepted prefixes that end before the last entry begins (byte 28,938) |
|---|---|---|---|---|---|---|
| stream | 32,043 | 230 | 31,813 | 0 | 31,556 | 0 |
| file | 32,043 | 230 | 31,812 | 1 (length 0) | 31,556 | 0 |

An OK line and the exit status 0 always occur together. All 230 accepted prefixes end inside the last entry; 170 of them end before its last weight line begins, at places where the weights read so far (the missing ones count as zero) already give a certificate that the checker recomputes with a bound at most 4725. For `pair_class12.txt` a sample of 913 prefixes (every entry boundary and 400 random lengths) gave 2 accepted prefixes in each mode (lengths 1,994,403 and 1,994,645), both inside the last entry, which begins at byte 1,969,911.

The Python checkers (tested, `A2/sweep_py.py`, log `sweep_py.log`): `tree_check.check` was given all 32,044 lengths from 0 to 32,043 of the same tree: 211 accepted (the complete file and 210 proper prefixes), 21,877 with a FAIL verdict, 9,956 with an exception (exit status 1 of the program); the smallest accepted length is again 31,556 and no accepted prefix ends before the last entry begins. `tree_check_stream.check` with 1 worker on a sample of 864 lengths (every entry boundary, every length from 31,500 on, 300 random lengths) accepts exactly the same lengths. Every length that a Python checker accepts is accepted by `tree_check_fast` too; `tree_check_fast` accepts 20 lengths more, all inside the last entry: they end just after a keyword of a line (`w` or `sumPstar`, with or without the following blank), which the C++ parser reads as an empty line and the Python parser refuses with an exception.

**Result.** No prefix that lacks an entry is accepted. A prefix cut inside the last entry can be accepted; then the tree is complete, every inner node has all its children, and every leaf including the last has a certificate that the checker has recomputed in integers and found at most the threshold. The statement "the node is closed at the threshold" is then true. What is not true is "the checker read the generator's complete stream": the byte count and the sha256 are those of the prefix. This is the only tolerance of the completeness test, and it is the reason why the byte count and the sha256 are worth comparing (3.4).

### 3.3 Generator killed in the middle

| pipe | how the generator was stopped | bytes that reached the checker | line written | log |
|---|---|---|---|---|
| real `pbb` \| `tee` \| `tree_check_fast -` (`qd 2 0`, complete stream 209,040,612 bytes) | SIGKILL after 2 s and after 6 s; SIGTERM after 4 s; SIGINT after 5 s | 3.8 to 17.5 MB | "FAIL: the stream ended with 3 (5) open inner nodes", exit 1; pipe statuses 137 or 124, 0, 1 | `t3:422-429` |
| the same | `head -c 1000000`, `head -c 20000000` | 1,000,000; 20,000,000 | "FAIL: leaf without a valid certificate", exit 1; pipe statuses 141, 0, 1 | `t3:430-433` |
| `dnodes_pipe.py` (kindD version), `qd 2 0` | its own `timeout` of 3 s and 8 s | 6,696,768; 23,627,360 | "pbb=TIMEOUT … stream_bytes_so_far=…"; no check=OK | `t3:320-335` |
| `dnodes_pipe.py` (kindE version), `qd 2 0` | `timeout` of 4 s | 11,407,475 | the same | `t4:372-378` |
| `et_pipe.py`, `L08_EQ` (542,508,950 bytes) | `kill -9` of the generator after 3 s and 9 s | 7,448,419; 22,253,305 | "pbb=ABORTED … check=FAIL … the stream ended with 4 open inner nodes" | `t4:199-208` |
| `enodes_run.py`, `L08_EQ` | `kill -9` after 6 s | (file) | "pbb=CLOSED evals=1 … check=FAIL … a child is missing" | `t4:105-110` |
| `l6b_close.py`, class 3 | `kill -9` after 6 s | (file) | "pair03 \| FAIL: … a child is missing", "DONE 1 nodes, 0 OK" | `t3:535-540` |
| `check_line.sh` (stand-in generator) | stream cut at 4 places | cut | "checker_exit 1" and the FAIL line | `t3:442-453` |
| `w2_level6.py`, `dnodes_run.py`, `dnodes_pipe.py`, `enodes_run.py`, `et_pipe.py` (stand-in generator) | dump or stream cut at half, at an entry boundary, before the last entry; with and without the generator's summary | cut | FAIL, ERROR, FAILED or ABORTED; never OK | `t3:61-84, 207-221, 227-236, 343-366, 375-398`; `t4:70-84, 90-99, 167-178, 183-194, 379-390, 397-402` |

**A tree with missing children never got an OK line**, in none of these tests.

### 3.4 What each driver needs for its success line, and whether that could arise without the whole stream being read

| driver | condition for the success line (read) | what else is recorded | could the line arise without the checker reading the whole stream? |
|---|---|---|---|
| `w2_level6.py` | the checker's standard output contains ": OK;" and matches "inner nodes N, leaves N … largest leaf bound p/q" (l.26-27) | bytes and sha256 of the file that the checker read (l.29) | No: the string comes only from l.242 of the checker (3.1). The file is hashed after the check; it is the file the checker read. |
| `dnodes_run.py` | the checker's output matches ": (word); tau = 4725; entries in the file …" (l.94), the word is OK and the first block string of the file is the root made from the node line (l.91, 99) | bytes, sha256 of the file (l.95-99); `pbb=` (not reliable, 2.6) | No, for the same reason. |
| `dnodes_pipe.py` | generator summary found with status CLOSED (l.51-54), checker line with the word OK (l.57), and a hash record with no note (l.58-60); line numbers of the kindD version, the kindE version has the same statements one line earlier | bytes and sha256 of what passed the middle of the pipe | No. The middle passes on every byte it hashes; if the checker stops reading early the note "checker_closed_the_pipe" is written and the line is refused. The hash record can describe more than the checker accepted only if the checker has already failed. |
| `enodes_run.py` | ": OK;" and the count pattern (l.53, 57) | bytes, sha256 of the file | No. |
| `et_pipe.py` | summary CLOSED, checker word OK, empty note (l.24-27) | bytes, sha256 of the stream | No. |
| `e_designs_check.py` | ": OK;", the count pattern, and bytes and sha256 equal to `tableE.tsv` (l.33-35); set of roots equal to the expected 72 (l.41) | `check72.log` | No; and the prefix tolerance is excluded by the comparison with the table (tested, 2.9). |
| `check_line.sh` | none: it prints the checker's exit status and output (l.17-19) | bytes and sha256 from two branches of `tee` (l.16) | The RESULT line is a record, not a verdict. `compare_results.py` l.20 requires exit 0, "OK", and name, inner, leaves, bytes, sha256, largest leaf bound equal to `tableE.tsv`; the prefix tolerance is excluded (tested, 2.9). The two `tee` branches see every byte the generator wrote, also if the checker stopped early; then `checker_exit` is not 0. |
| `l6b_close.py` | ": OK;" and the count pattern (l.36-38) | bytes, sha256 of the file | No. |
| `twisted_check.py`, `structure_check.py`, `check_class_trees.py` | the verdict "OK" returned by the Python checker (function call, not a text match), and the root test | counts | No. |

The only way to a success line without the complete stream is the prefix tolerance of 3.2 (a stream that ends inside its last entry). Where it happens the recorded byte count and sha256 are those of the cut stream. For every stream behind C10 (R3$'$, R4$'$) and C11 the recorded byte count and sha256 equal an independent value (Section 4): another agent's run of the same generator, the designs agent's table, a stored tree, or the regeneration here. So the tolerance did not occur in any run behind a claim; and if it had, the claim would still hold, because the accepted tree is complete.

## 4. The stored record of every run behind a claim (parts (b) and (c))

All values in this section are *measured* from the named stored member unless marked otherwise; the comparisons were made by program (`A2/records_check.py`, output `rc`). "V2" is Verifier 2. A zip without a folder prefix is in `reductions/`.

### 4.1 Claim C9

| run | stored field (zip : member : line) | value | expected value and its source | equal |
|---|---|---|---|---|
| `lemma0` | `class-node-trees-4725.zip` : `s6/lemma0.log` : 1 | systems 1666560; patterns 208320; patterns with exactly 8 systems 208320; differing 0 | the four constants in `lemma0.cpp` l.28; run again here with the same line (`t2:279`) | yes |
| `classnode_forced pair` | the same zip : `s6/classnode_forced_pair.log` : 15 (count), 1 to 14 (one line per node, each with "exactly: 1") | 14 lines | 14 node lines in `nodes/pair_classes.nodes.txt` (counted, `rc`); the same file has 14 lines in `corollary-S8E.zip` (`l6b_close.py` l.44 asserts 14) | yes |
| `classnode_forced uv` | the same zip : `s6/classnode_forced_uv.log` : 6, 1 to 5 | 5 lines | 5 node lines in `nodes/uv_classes.nodes.txt` | yes |
| `dnode_forced dt`, `qd`, `dd` | `kindD-closures.zip` : `kindD-closures/extra/dnode_forced_dt.log` : 34; `dnode_forced_qd.log` : 22; `dnode_forced_dd.log` : 125 | 33; 21; 124 lines | node lines of `nodes/d_top_classes.nodes.txt`, `bstar_d_classes.nodes.txt`, `d_d_classes.nodes.txt`: 33, 21, 124 (counted); README l.13 | yes |
| `enode_forced` | `corollary-S8E.zip` : `corollary-S8E/enode_forced_80.log` : 81, 82 (the same file, sha256 `92d69db2…`, is in `kindE-closures.zip`) | "80 lines: ET 1, ED 6, EQ 13, EE 60" | 80 node lines in `structure/theorem-E-nodes.zip` : `e_class_nodes_80.nodes.txt` (counted); `enodes_run.py` l.14 asserts 80 | yes |
| `structure_check.py`, steps 1 to 6 | `d6-code-logs.zip` : `structure_check.log` : 1 to 7 | "384 … all different"; "[96, 96, 96, 96]"; step 6 "32 nodes"; "ALL STEPS PASS" | 384 is tested by the script (l.57); $4\cdot96=384$; for steps 4 and 5 see 4.2 | yes |
| type B builders | `d6-code-logs.zip` : `typeB_orbits.log` : 1 | "nodes 384 orbits 4" | rebuilt here byte for byte (`t2:189-210`); 384 and 4 classes are tested by `structure_check.py` steps 1 and 2 | yes |

The stored forced-test logs name their node file by a local path (`classtrees/…`, `uvtrees/…`, `/tmp/kd/universal-nodes-D/…`), not by a hash. That the logs belong to the published node files is *tested*: run on the published files the programs give the same lines (`t2:279-292`). No script compares the printed line count with the expected number; this matters because of the false success of 2.4 (a log "0 lines, every line is the node of …" would end with the same words). In the stored logs the counts are the expected ones.

### 4.2 Claim C10

| run | stored field (zip : member : line) | value | expected value and its source | equal |
|---|---|---|---|---|
| R3, class (ii), one tree | `d6-code-logs.zip` : `structure_check.log` : 4; the tree itself: `typeB-split-tree-4725.zip` : `typeB_split_tree_4725.txt` | inner nodes 401, leaves 12523, largest leaf bound 2168770/459; the file has 76,220,960 bytes, sha256 `3f57c640…07cd`, 12,925 entries (recomputed, `rc`) | V2 `verification2/structure-theorem-check-code.zip` : `treechk_4725.log` : 5 and 9 (401, 12523, 2168770/459), `r3_xcheck.log` : 1 (entries 12925, branch lines 401, leaves 12523); designs `designs/tests/treecheck2p-W-range.zip` : `treecheck2p-W-range/v2rec/v2rec.tsv` : 578 (76220960 bytes, the same sha256); `tree_check_fast` here: OK, 12925, 401, 12523 (`rc`) | yes |
| R3, classes (iii), (iv), two certificates | `structure_check.log` : 5 | bounds 14179735/3096 and 9735245/2064 | V2 `structure-theorem-check-code.zip` : `r3_nodes.log` : 22 (14179735/3096, $W=8256$); V2 `paper-stage2-check.zip` : `paper-stage2-check/aE_check.log` : 3 (both bounds); the number of entries, 2, is tested by `structure_check.py` l.97 | yes |
| R4, 128 trees | `d6-code-logs.zip` : `twisted_check.log` : 5, 6; the trees: `twisted-nodes-4725.zip` : `twisted_trees/node_000.txt` to `node_127.txt` and `run.log` (128 lines) | "nodes built from the definition: 128; nodes with a file whose root is the node and whose check is OK: 128; missing: 0"; inner nodes 336, leaves 6880 | 128 is asserted by the script (l.42); V2 `verification2/structure-theorem-check.md` l.156 (336 and 6,880) and `aE_check.log` : 6 ($16\cdot21=336$, $16\cdot423+112=6880$); designs `designs/tests/structure-theorem-tests.md` l.141 (128 files, 112 single certificates, 16 trees with 21 and 423); `tree_check_fast` here on the 128 files: OK 128, inner 336, leaves 6880, single certificates 112 (`rc`) | yes |
| R3$'$, three streams | `level7-w2.zip` : `level7-w2/level6/w2_level6.log` : 1 to 3; `level6/manifest.txt` : 1 to 3 | (ii): inner 847, leaves 26291, 160295220 bytes, sha256 `305d3b4e…`; (iii): 0 and 1, 1195 bytes, `0875411a…`; (iv): 0 and 1, 2039 bytes, `9d20ef24…` | V2 `verification2/level7-w2-check-code.zip` : `level7-w2-check-code/w2pipe_result.txt` : 1 to 3: inner, leaves, largest leaf bound, bytes, sha256 equal on all 3 (`rc`) | yes |
| R4$'$, 128 streams | `w2_level6.log` : 4, 9; `level6/manifest.txt` : 4 to 131 | "twisted nodes 128; closed and exactly checked at 4712: 128; inner nodes 2216, leaves 55008"; 128 manifest lines, none with FAIL | `w2pipe_result.txt` : 4 to 131: all five fields equal on 128 of 128 lines, each "CLOSED at 4712/1" (`rc`); 128 as in R4; `aE_check.log` : 6 ($8\cdot132+8\cdot145=2216$, $8\cdot3303+8\cdot3559+112=55008$, $3+128=131$) | yes |

For the 131 streams of R3$'$ and R4$'$ together: 131 lines here, 131 lines of V2, 131 names in common, 131 of 131 equal in inner nodes, leaves, largest leaf bound, byte count and sha256 (`rc`, Section 3); totals 3,063 inner nodes, 81,301 leaves, 286,959,916 bytes. Part A ran the driver again and got the same 131 lines.

### 4.3 Claim C11, (T19): the 19 class nodes

**Trees of the designs agent read by my checker** (`check_class_trees.py` with `tree_check_stream.py`). Stored: `class-node-trees-4725.zip` : `logs/check_designs_pair_small.log` (13 result lines: pair classes 0, 1, 2, 5 to 13 and the node N3), `logs/check_designs_pair_03_04.log` : 5 and 11, `logs/check_designs_uv_00.log` : 5, `logs/check_designs_uv_01_04.log` : 1 to 4. Each of the 20 result lines has "root is the node line: True; check: OK", inner, leaves, bytes and sha256 (`rc`: 20 lines, root True 20, OK 20; sums 17,281 inner nodes and 643,464 leaves).

| tree | value in the stored log | expected value and its source | equal |
|---|---|---|---|
| 17 trees stored in `designs/tests/universal-node-trees-v2.zip` (12 pair classes, N3, UV classes 1 to 4) | bytes and sha256 per line | the stored files, hashed here: 17 of 17 equal (`rc`) | yes |
| pair class 3 (regenerated by the author from the designs agent's generator) | inner 1011, leaves 41183, 459911018 bytes, sha256 `05f1de70…` | designs zip : `universal-node-trees-v2/README.txt` : 93 (1,011 / 41,183, 459,911,018, the same sha256); V2 `verification2/universal-nodes-check-code.zip` : `universal-nodes-check-code/logs/chk_c3.log` : 2 (sha256) | yes |
| pair class 4 | inner 3400, leaves 121491, 902896933 bytes, sha256 `8a38e02b…` | the same README (sha256 and byte count are in it, `rc`) | yes |
| UV class 0 | inner 12665, leaves 475249, 2771102452 bytes, sha256 `579321bb…` | the same README : 95; V2 `chk_uv0.log` : 1 and `verification2/theorem-D-check-code.zip` : `theorem-D-check-code/dtrees/big3.log` : 18 (sha256); `verification2/universal-nodes-check.md` l.105 (12,665 and 475,249) | yes |

The script tests the root (l.18), the verdict (l.23) and prints "ALL OK" only if both hold for every file (l.26); it compares no count with an expected value. The false success of 2.2 ("ALL OK" without any file) is excluded for the stored logs by their result lines.

**Own trees** (generator `pbb` version 15, checker `tree_check_stream.py`). Stored: `logs/own_pair_small.log` (12 classes, 5 lines each: generator summary, time, checker line with entries, inner, leaves, then "bytes N", then the `sha256sum` line), `logs/own_pair_03_04.log` (classes 3 and 4), `logs/own_uv.log` (5 classes and a last line 31 about the root of UV0), `logs/own_uv_1_4.log` (4 lines of `check_class_trees.py` for UV 1 to 4). These logs were written by commands typed or looped by hand (README l.29 gives the generator command); no published driver writes them.

| tree | stored field | value | expected value and its source | equal |
|---|---|---|---|---|
| 16 stored trees (`own_trees/`: pair classes 0, 1, 2, 5 to 13; UV 1 to 4) | checker line, "bytes", sha256 line of each class in `own_pair_small.log`, `own_uv.log` | per tree; sums 206 inner nodes, 5,590 leaves | the stored files, hashed here: 16 of 16 sha256 are in the logs; first block string = node line: 16 of 16; `tree_check_fast` with the root from the node line: OK 16 of 16, the same counts (`rc`) | yes |
| pair class 3 (not stored) | `logs/own_pair_03_04.log` : 3, 5, 6 | entries 42226, inner 1012, leaves 41213; 476139128 bytes; sha256 `3ac3c8fd…1d2f` | designs `designs/tests/exception-tests-data.zip` : `exception-tests-data/logs/reductions_big_trees_regenerated.txt` : 1 (regenerated: the same bytes and sha256; its checker: inner 1012, leaves 41213, entries 42226); regenerated here: the same bytes and sha256, first block string = node line 3, `tree_check_fast` and `check_class_trees.py` OK with the same counts (`c34`) | yes |
| pair class 4 (not stored) | `logs/own_pair_03_04.log` : 9, 11, 12 | entries 122411, inner 3341, leaves 119069; 924237846 bytes; sha256 `c5a88155…5c11` | no record of another agent was found. Regenerated here: the same bytes and sha256, first block string = node line 4, `tree_check_fast` OK (122411, 3341, 119069), `check_class_trees.py` "root is the node line: True; check: OK … ALL OK" (`c34`) | yes (tested here) |
| UV class 0 (not stored) | `logs/own_uv.log` : 3, 5, 6, 31 | entries 461064, inner 11980, leaves 449083; 2790242017 bytes; sha256 `d5d15b4c…4f96`; line 31 "root is the node line 0 of uv_classes.nodes.txt: True (checked separately after the run)" | no record of another agent was found (search for the sha256 and for 449,083 in the other agents' folders: 0 files, `A2/find_records_1.log`). Regenerated here through a pipe (generator command of README l.29 with `PBBSRC=uvclass0`; `tree_check_fast -` with the root made from node line 0): 2790242017 bytes, sha256 `d5d15b4c…4f96`, checker OK, inner 11980, leaves 449083, 461063 entries in stream mode (the file holds the root entry twice, hence 461064 in the stored line), `rg`; the control on UV class 1 gave the stored file byte for byte | yes (tested here) |

**A field that the stored logs of the own pair trees do not have: the root tie.** The lines of `own_pair_small.log` and `own_pair_03_04.log` are the output of `tree_check_stream.py`, which is given no root; nothing in these two logs says that `Ck.txt` is the tree of node line $k$ (for the UV trees the tie is stored: `own_uv_1_4.log` and line 31 of `own_uv.log`). What excludes a wrong root: for the 12 stored pair trees, the stored files themselves (sha256 in the log, first block string equal to the node line, recomputed here, `rc`); for class 3 the designs agent's regeneration from the node and the regeneration here; for class 4 only the regeneration here (`c34`). (T19) itself has the second combination above, in which every stored line carries the root tie.

### 4.4 Claim C11, (T178): the 1,013 children

Stored: `kindD-closures.zip` : `kindD-closures/manifest.txt` : 2 to 1014 (line 1 is a header); `README.txt` : 96 (totals); `children.txt` (1,013 children with root string and node line); `todo_closed.txt` (1,013 lines); `trees/` (915 files); `logs/` (7 result files).

| field | value | expected value and its source | equal |
|---|---|---|---|
| number of manifest lines, distinct children | 1,013 and 1,013 (DT 82, QD 69, DD 862) | `children.txt`: 1,013 children, the same set in the same order; `todo_closed.txt`: the same set; README l.16 (DT 82, QD 69, DD 862). The root string of `children.txt` is the canonical string of its node line on 1,013 of 1,013 lines (`rc`). README l.16-17 says these are the 1,013 nodes of the designs agent's `kindD-sample-certificate.zip` (*assumed* here, not recomputed) | yes |
| fields `pbb`, `check`, `root_ok`, `inner`, `leaves`, `depth`, `maxk`, `maxleaf`, `check_s`, `bytes`, `sha256` | present on 1,013 lines; pbb=CLOSED 1,013; check=OK 1,013; root_ok=True 1,013; 1,013 distinct sha256 | see the next rows | |
| totals | inner 64,357; leaves 2,482,251; of these by rule (R) 100; bytes 18,621,763,393 | README l.96 (the same four numbers); recomputed from the lines (`rc`) | yes |
| 915 children with a stored tree | bytes, sha256, inner, leaves of the line | the stored files: sha256 and bytes equal 915 of 915; first block string = root from the node line 915 of 915; `tree_check_fast` with that root OK 915 of 915; inner and leaves equal 915 of 915 (*tested*, `rc`) | yes |
| 900 of these | bytes, inner, leaves, largest leaf bound | V2 `verification2/theorem-D-check-code.zip` : `theorem-D-check-code/dtrees/redchk_v1.txt` : 1 to 900 (its checker `treechk5` on the tree files of package version 1, root = its own child): all CLOSED; all four fields equal on 900 of 900 (matched by the file name; V2 numbers the children of 90 DD lines in another order) | yes |
| 35 children with `checker=fast-stream` (the 28 with `rules=DFR` and 7 of the 10 closed by the pipe machines) | bytes, sha256, inner, leaves | V2 `…/dtrees/redpipe_r2.txt` : 1 to 35 (its own run of the same generator, its own checker): bytes, sha256, inner, leaves equal and "stream equal to the package's: yes" on 35 of 35; `logs/result_R_open.txt`: 35 result lines for the same 35 children, equal to the manifest lines in inner, leaves, bytes, sha256 | yes |
| 75 children: no `checker=` field, no stored tree, no record of V2 on the same stream (3,188,990 to 92,039,911 bytes each; 1,358,561,808 bytes together) | bytes, sha256, inner, leaves, depth, maxk, maxleaf | no stored record of another agent. Regenerated here with the published `dnodes_pipe.py` (generator `pbb.cpp` `1317f74b…`, `tree_check_fast` in stream mode) and compared by the published `selfcheck_compare.py`: "children 75; exact check OK 75; counts, largest leaf bound, byte count and sha256 of the stream equal to manifest.txt: 75; COMPARE PASSED" (*tested*, `rg`, `A2/regen_gap_result_75.txt`) | yes (tested here) |
| 3 children closed by the pipe machines (QD nodes 0, 1, 2, child 2; 4,306,157,270, 4,859,965,605 and 2,738,338,188 bytes) | bytes, sha256, inner, leaves; `src=pipe-machine:…` | `logs/pipe-machines_result_m5.txt`, `_m6.txt`, `_m7.txt`: result lines equal to the manifest lines, with a header that names the machine and the sha256 of the four sources; no record of another agent on the same stream (V2 closed these three children with its own generator, other streams: `…/dtrees/prechk_QD_p2.txt`). Regenerated here with the published `dnodes_pipe.py`: 3 of 3 with check=OK; `selfcheck_compare.py`: "children 3; exact check OK 3; counts, largest leaf bound, byte count and sha256 of the stream equal to manifest.txt: 3; COMPARE PASSED" (*tested*, `rg`, `A2/regen_gap_result_3.txt`) | yes (tested here) |

Count check: 915 stored + 98 not stored = 1,013; of the 98 not stored, 20 are in `redpipe_r2.txt` and 78 = 75 + 3 are the last two rows. 900 + 35 = 935 children have a record of V2 on the same stream; 78 have none (`rc`).

Scripts: the lines without `checker=` have the format of `dnodes_run.py` l.85, 99; the 38 lines with `checker=fast-stream` that of `dnodes_pipe.py` l.55, 61. No published script counts the manifest lines against 1,013; `selfcheck_compare.py` compares regenerated lines with the manifest field by field (inner, leaves, depth, maxk, maxleaf, bytes, sha256) and prints "COMPARE PASSED" only if the number of children is not 0 and all are equal (read, last lines).

### 4.5 Claim C11, (T80): the 104 roots, both combinations

**Certificates of the designs agent, read by `tree_check_fast`.** Stored: `kindE-results/kE_designs_check.zip` and `kindE-results/kE_R-A.zip`.

| run | stored field (member : line) | value | expected value and its source | equal |
|---|---|---|---|---|
| the 104 roots | `e_designs_check.log` : 1 | "roots of the designs agent: 104 (distinct 104); roots made here: 104; common 104; only designs 0; only here 0" | 104 is asserted (`e_designs_check.py` l.8); made here again from the node file: 104, the same strings (`rc`, `t4:234`) | yes |
| 72 certificate files | `e_designs_check.log` : 2, 3; `check72.log` : 1 to 72 | "certificate files: 72; accepted … with bytes/sha256 of tableE.tsv: 72; not accepted: 0; inner nodes 59, leaves 2732"; "… exactly the 60 EE roots and the EQ roots of lines 9 to 20: True"; 72 lines with both comparisons True | `designs/tests/theoremE-trees-final.zip` : `theoremE-trees/tableE.tsv` (72 rows "file": bytes, sha256, inner, leaves), tested by the script (l.33-35) and printed per file; the set of 72 roots (l.39-41); run again here on the stored certificates with the same three lines (`t4:233-241`) | yes |
| 32 large streams | `large_results.log` : 1 to 16 (lines 0 to 15); `line31.log` : 1 (line 31); `kE_R-A.zip` : `R-A.log` : 1 to 15 and `RESULT_16.txt` to `RESULT_30.txt` (lines 16 to 30); `table31.txt` : 1 to 32 | 32 RESULT lines for the line numbers 0 to 31, each with bytes, sha256, "checker_exit 0", "OK; … entries …; inner nodes …, leaves …" | `tableE.tsv` (32 rows "stream"): line number, bytes, sha256, inner, leaves equal on 32 of 32 (`rc`); `table31.txt`: 31 lines "EQUAL to tableE.tsv" and "lines 31 (distinct 31): equal to tableE.tsv 31, mismatch 0" (lines 0 to 30; line 31 is in `line31.log` and passes the same comparison, `t3:493`). Also V2 `verification2/theorem-E-check-code.zip` : `theorem-E-check-code/t80/collect_table.txt`, 104 rows "des": all CLOSED, their 104 sha256 are the 104 `stream_sha256` of `tableE.tsv` | yes |

72 + 32 = 104; `tableE.tsv` has 104 rows (72 "file", 32 "stream"), totals 77,632 inner nodes, 4,295,114 leaves, 65,731,433,923 bytes.

**Own generator and own checker (the fourth combination).** Stored: `kindE-closures.zip` : `kindE-closures/manifest.txt` : 1 to 104; `summary.txt` : 5; `run.log` (87 lines, 85 with check=OK); `stream/` (19 `.line` files and 19 pairs `pipe_*.sha`, `pipe_*.chk`); `trees/` (71 files); `v2cmp.log`; `verifier2/` (copies of two files of V2).

| field | value | expected value and its source | equal |
|---|---|---|---|
| manifest lines, names, roots | 104 lines, 104 distinct names, 104 distinct roots | 104 roots made by `enodes_run.py` from the node file (assert 80 nodes, l.14): the same names, 104 of 104 root strings equal (`rc`) | yes |
| totals | inner 77,719; leaves 4,298,526; bytes 67,510,505,270 | `summary.txt` : 5 (the same); V2 `verification2/theorem-E-check.md` l.168 (77,719 and 4,298,526) | yes |
| per root: inner, leaves, bytes, sha256 | 104 lines | a driver line with check=OK and the same four values exists for 104 of 104 roots: 85 in `run.log`, 19 in `stream/*.line`; for the 19 streams the stored hash record (2 fields, no note) and the stored checker output (": OK;" with the same counts) agree with the manifest, 19 of 19 (`rc`) | yes |
| 71 stored trees | bytes, sha256, inner, leaves | the stored files: sha256 and bytes equal 71 of 71; first block string = root made from the node file 71 of 71; `tree_check_fast` OK 71 of 71 with the same counts (*tested*, `rc`) | yes |
| all 104, against V2's run of the same generator | inner, leaves, largest leaf bound, bytes | V2 `theorem-E-check-code.zip` : `t80/collect_table.txt`, 104 rows "pbb" (the copy in `verifier2/` equals V2's member, `rc`): inner, leaves and largest leaf bound equal on 104 of 104; the byte counts differ on every root by exactly (number of NODE lines) $\times$ (difference of the lengths of the two root names), 104 of 104; total difference 7,405,468 bytes. `v2cmp.py` run again here on the published inputs gives the stored `v2cmp.log` (`rc`) | yes |

The sha256 values of this combination cannot equal V2's (every NODE line carries the root's name, and the two runs use different names); the equality is in counts, largest leaf bound and the byte formula. For the 71 stored trees the sha256 is tied to the tree by the stored file; for the other 33 (19 streams and 14 large files) the sha256 has no second source. Their counts and byte counts have (V2).

### 4.6 Claim C11, (T14): 14 streams

Stored: `corollary-S8E.zip` : `corollary-S8E/l6b/manifest.txt` : 1 to 14; `run1.log` : 1 to 15; `run2.log` (5 classes again).

| field | value | expected value and its source | equal |
|---|---|---|---|
| lines | 14, classes 0 to 13 | 14 node lines in `l6b/pair_classes.nodes.txt`; `l6b_close.py` l.44 asserts 14; `run1.log` : 15 "DONE 14 nodes, 14 OK" | yes |
| per class: inner, leaves, largest leaf bound, bytes, sha256 | totals: inner 4,644, leaves 169,346, bytes 1,458,489,418 | `run1.log`: 14 rows with "OK", each equal to the manifest line of its class in all five fields; `run2.log`: 5 of 5 equal. V2 `verification2/theorem-E-check-code.zip` : `theorem-E-check-code/s8e/r7pipe_result.log` : 1 to 14: "my root = author's node line: yes" 14 of 14; all five fields equal 14 of 14 (`rc`); `verification2/theorem-E-check.md` l.171 (4,644 and 169,346). Part A regenerated the 14 streams: 14 of 14 equal | yes |

`manifest.txt` has another format ("pair class 0 | threshold … | inner nodes …") than the rows that `l6b_close.py` prints ("pair00 | tau … | OK | inner … leaves …"); it was written by a step that is not in the zip. Its values equal the rows of `run1.log` (above).

### 4.7 Which script tests which field

| field | tested by (file, line) | scripts that rely on a word or an exit status only |
|---|---|---|
| root of the tree = the node | `tree_check_fast.cpp` l.159, l.219 (when the root is given); `check_class_trees.py` l.18; `dnodes_run.py` l.91; `twisted_check.py` l.50-54; `structure_check.py` step 4 | `tree_check.py`, `tree_check_stream.py` alone (no root) |
| all children present, every leaf certified | `tree_check_fast.cpp` l.166, 195, 222, 239; `tree_check.py` l.43, 53; `tree_check_stream.py` l.60, 68 | all drivers: they take the word OK (3.4) |
| inner, leaves, entries | printed by the checkers; compared with an expected value by `e_designs_check.py` l.34 (printed, not required), `compare_results.py` l.20, `selfcheck_compare.py`, `v2cmp.py` l.28 | `w2_level6.py`, `dnodes_run.py`, `dnodes_pipe.py`, `enodes_run.py`, `et_pipe.py`, `l6b_close.py`, `twisted_check.py`, `structure_check.py`, `check_class_trees.py` copy the counts into their line and test none |
| bytes, sha256 | computed by every driver; compared with an expected value by `e_designs_check.py` l.33, 35, `compare_results.py` l.20, `selfcheck_compare.py`; byte formula `v2cmp.py` l.28 | the other drivers record them only |
| number of nodes, files, lines | `structure_check.py` l.57 (384), l.97 (2); `twisted_check.py` l.42 (128), l.56 (none missing); `enodes_run.py` l.14 (80); `e_designs_check.py` l.8 (104), l.41 (the 72 roots); `l6b_close.py` l.44 (14); `v2cmp.py` l.36 (104); `lemma0.cpp` l.28 | `w2_level6.py` (no test of 128 or of 4 representatives), `classnode_forced.cpp`, `dnode_forced.cpp`, `enode_forced.cpp` (count printed, not tested), `check_class_trees.py` (no count), `compare_results.py` (count printed), `dnodes_run.py` and `dnodes_pipe.py` (no count of children; exit 0 with none), `pb_check.py` alone |
| generator ended well | `dnodes_pipe.py` l.51-54, 60 and `et_pipe.py` l.21, 27 (summary line required) | `dnodes_run.py` l.84 and `enodes_run.py` l.50 (a missing summary is read as CLOSED); `check_line.sh` l.17 (generator status ignored); `w2_level6.py` l.24 and `l6b_close.py` l.33 (generator output not looked at). In all of these the checker's verdict decides. |

Line numbers of `dnodes_pipe.py` are those of the version in `kindD-closures.zip`; the version in `kindE-closures.zip` has the same statements one line earlier.

## 5. (T178): the 975 manifest lines that name no checker

Of the 1,013 lines of `kindD-closures/manifest.txt`, 38 have `checker=fast-stream` (28 with `rules=DFR`, 10 with `src=pipe-machine:…`) and 975 have no `checker=` field (`rc`). What the stored records show about the program that read the 975:

1. **The driver that wrote them.** Their format, "… gen_s=… check=OK root_ok=True inner=… leaves=… depth=… maxk=… maxleaf=… (…) check_s=N bytes=… sha256=…", is that of `dnodes_run.py` l.85 and l.99 (the driver that stores the tree in a file and then calls a checker); `dnodes_pipe.py` always writes `checker=fast-stream` and `check_s=0` (l.61). But the published `dnodes_run.py` (sha256 `a5b305a2…`) writes `checker=fast` or `checker=py` before `check=` whenever it has parsed the checker's line (l.98); run here it does so (`t3:139-148`). So the 975 lines were written by a state of the driver without that statement, or the field was removed afterwards. That state is not published. The headers of the stored result files show that at least two states of `dnodes_run.py` existed on 12 November: `a5b305a2…` (the published one; `logs/pipe-machines_result_m4.txt` : 3) and `a11026e9…` (`logs/result_R_open.txt` : 3).
2. **Its checker.** The header comment of the published `dnodes_run.py` (l.9) says that the tree is checked by `tree_check_stream.py`; the default of the switch is `CHECKER='py'` (l.16), which calls `tree_check_stream.py FILE 4725 1` (l.93: one worker); `tree_check_fast` is called only with `CHECKER=fast` (l.92). README l.22 says "tree_check_fast (C++) or tree_check_stream.py (Python), same rules".
3. **The times.** `check_s` is 0 on all 38 lines with `checker=fast-stream`. On the 975 lines it is greater than 0 on 154 lines, up to 95 s (85,202,745 bytes), 67 s (92,039,911 bytes), 61 s (87,834,354 bytes). The 19 lines with more than 20,000,000 bytes have 851,169,401 bytes and 755 s together: 0.89 s per 1,000,000 bytes. The C++ checker needs about 0.03 s per 1,000,000 bytes on this machine (476,139,128 bytes in 16 s, `c34`: 23:10:58 to 23:11:14); the Python checker with 2 workers needed 219 s for the same file (`c34`), 0.46 s per 1,000,000 bytes, and about twice that with one worker. For the child `qd 12 0` (133,880 bytes) the published line has `check_s=1`; here `CHECKER=py` gave `check_s=1` and `CHECKER=fast` gave `check_s=0` (`t3:139-148`). The stored times are those of the Python checker, not of the C++ checker.
4. **No stored field.** No field of the manifest, no result file in `logs/`, and no line of the README names the program that read these 975 trees.

**Conclusion.** That the 975 lines were written by an earlier state of `dnodes_run.py` calling `tree_check_stream.py` (with `pb_check.py`) follows from the line format, the driver's default and the stored times; it is an inference, not a record. It does not follow from any stored field.

**What does not depend on the answer.** (i) 900 of the 975 trees are stored; they were read here by `tree_check_fast` with the root from the node line (900 of 900 OK, the manifest's counts, `rc`) and by V2 with its own checker (`redchk_v1.txt`, 900 of 900 equal). (ii) The other 75 were regenerated here through `tree_check_fast` in stream mode: 75 of 75 with the manifest's counts, byte count and sha256 (`rg`). So every one of the 975 children has now been read by the C++ checker, on the stream that the manifest records. (iii) The range result of part A holds for both checkers (C++: exact if $126\cdot2^kW\le2^{63}-1$; `pb_check.py`: sound for $63W<2^{63}$; all streams of the claims have $W\le8256$).

## 6. What was not tested

- Unreadable file (mode 000): tested for `tree_check_fast` only. For the Python programs and the drivers the missing file was tested, the unreadable one not.
- The real generator `nclose` of the designs agent was not built; `check_line.sh` was tested with a stand-in that writes a stored certificate.
- `enodes_run.py`, `et_pipe.py`, `e_designs_check.py` were tested as copies with replaced directory strings (Section 1), not as the published files.
- The driver part of the kindE version of `dnodes_pipe.py` was tested with `dnodes_run.py` of `kindD-closures.zip`, because its own package has none.
- The exhaustive prefix probe was made for one tree (every prefix, `tree_check_fast` in both modes and `tree_check.py`); for the larger tree 913 prefixes were sampled with `tree_check_fast`; `tree_check_stream.py` was probed on a sample of 864 prefixes of the small tree.
- A worker process of `tree_check_stream.py` that dies during the run, a full disk while the generator writes its dump, and a checker killed in the middle were not tested. (A dump cut at any entry boundary, which is what a full disk produces, was tested through the stand-in.)
- `w2_level6.py` was not run in full here (part A did, with the 131 published lines); here it ran on 2 twisted lines and the three type B roots.
- That the 1,013 children are the designs agent's 1,013 nodes (README l.16-17 of `kindD-closures.zip`) was not recomputed.

## 7. Files

All files of this follow-up are in `/home/factory-user/work/hats/audit/A2/` (27 files). The working copies under `/tmp/auditA2/` are not needed to read the logs. The files of part A (`/home/factory-user/work/hats/audit/A/` and `integer-ranges-A.md`) were not changed.

| file | bytes | sha256 | what it is |
|---|---|---|---|
| `c34_regen.log` | 2,083 | `3bd2b78d642bd9e4fad81ebf3213962b713fa26576d70a5870061386c40530d8` | its output (`c34`) |
| `c34_regen.sh` | 2,548 | `487cc9718604e71f45fee00458ab18634912b7ccd7932c0a959779ea8d94063c` | own trees of pair classes 3 and 4 written and checked again (Section 4.3) |
| `find_records.py` | 1,403 | `514f63013b946490ab2a95dbd720f69be32723c1577d85cd37903b6c85c4bda0` | search of the other agents' folders and zips for given values |
| `find_records_1.log` | 18,290 | `eab0fd140a61f75c25da6c84fa700a86fc6ca5c32a8aaa7227d4eaf8e80091c0` | its output |
| `gen_wrap.py` | 2,686 | `a3013cd63ed565895c38be2feb527dd6513d4702687e609dd9fc6a22f1da36b1` | stand-in for the generator `pbb` (Section 1) |
| `mk_trunc.py` | 3,047 | `6761bce476d82568dced9f037715da46e2dcdfbfaf4d7bc067b228ae53d27cf4` | makes the cut copies of a tree (Section 1) |
| `nclose_standin.py` | 1,082 | `3e27bd4dab7d5f46208eb135efc867c46d05c3ef5dc7051a14724905a8283ac0` | stand-in for the generator `nclose` (Section 1) |
| `records_check.log` | 28,792 | `22776e50033314ff1da5d5acbc03c27e883c4836d90dc655f8d55746877e6ffa` | its output (`rc`) |
| `records_check.py` | 29,700 | `8c3a048cd62bfb58b83221930c19e0244855c235995c69bad372c013d2e8cbd7` | the stored records against independent values; stored trees hashed and checked again (Section 4) |
| `regen_gap.log` | 3,618 | `cfb575247321136691a671df81ddb715c80b12cac79c0cbb80f2775e63aa0394` | its output (`rg`) |
| `regen_gap.sh` | 5,190 | `acbcf496c28788af736806eab2d5582371b355b5abce56a474a9cd3483645699` | UV class 0, the 75 children and the 3 pipe-machine children written and checked again (Section 4.3, 4.4) |
| `regen_gap_cmp_3.txt` | 613 | `a2f725bca147650fbdb73401c4e3653140772f4f4c9e9aad15e054dea2bb489a` | output of `selfcheck_compare.py` for them |
| `regen_gap_cmp_75.txt` | 1,983 | `f4cb2686e278cb771dc0bbbb2889be0ed182b41808007f8e7ebf4e1ab03601cd` | output of `selfcheck_compare.py` for them |
| `regen_gap_result_3.txt` | 1,589 | `3a89818c1eaf9dd2afbd8dd5a88c6d82a431c5d7934db20f19de17ee3f036a7f` | result file of `dnodes_pipe.py` for the 3 children |
| `regen_gap_result_75.txt` | 24,123 | `36bfebeb1db1d05383565a3e685e00ad8972941415f416c7bcb577d60b1f51b0` | result file of `dnodes_pipe.py` for the 75 children |
| `sweep.log` | 3,598 | `b2436035f2b7a54d554bfcab4904d2b10579bdaf7049f27fe7bef37e7c5acc8f` | its output (`sw`) |
| `sweep.py` | 2,605 | `bb1b58db477c680beb37bc580ae5b04a316b477e8b0d8ee2a1df3d406c3291aa` | every prefix of a tree given to the checker (Section 3.2) |
| `sweep_py.log` | 2,000 | `5c8bfaa171a3cca904655b84e4d78465eccb24b187ee2b743eca23de95d96cb7` | its output |
| `sweep_py.py` | 3,869 | `0e8d39da3e94d3fc5994c3be409cf5325b794b645fc3399752df2c86c0a2f7e3` | the same probe for `tree_check.py` and `tree_check_stream.py` (Section 3.2) |
| `t1_checkers.log` | 44,595 | `1c0b55b005b3e40b5330bc66f059e0b9e88e03cd61908816b0933998def89163` | its output (`t1`) |
| `t1_checkers.sh` | 8,092 | `954e130b29ee56633504210c9e2749445fefdae2bca170c89648b92f6fe6ddfc` | tests of the checkers (Section 2.1, 2.2) |
| `t2_static.log` | 35,179 | `152e9ab4ef66b44041bdb023d36f3a043281319a73f3749870ec6c82430aef03` | its output (`t2`) |
| `t2_static.sh` | 10,317 | `1485f88d37771cf8266d0de25aa7f24f5ebe690b07fe206cae5f117495a48313` | tests of `structure_check.py`, `twisted_check.py`, the node builders, the forced tests (Section 2.3, 2.4) |
| `t3_drivers.log` | 40,392 | `a25b804f31125f4c1011a2a5e0227a7e1ab8603321c9f55735836944677c546b` | its output (`t3`) |
| `t3_drivers.sh` | 20,386 | `3923b8fe0a2c0711998fef6feff5ed553e7f2b1fed2181d560d2161b1af7f693` | tests of the drivers and the kills of the real generator (Section 2.5 to 2.10, 3.3); its sections K, L, N were skipped and are in `t4_kinde.sh` |
| `t4_kinde.log` | 33,449 | `d6eb75b64db9c47112eee13dbb35c2dd2a262999460694f717aba8d5d04fc0be` | its output (`t4`) |
| `t4_kinde.sh` | 12,008 | `f16fff56f66562df9ea88f2d3fda351daf5752c53232b8a6d27d9843501ebb53` | tests of `enodes_run.py`, `et_pipe.py`, `e_designs_check.py`, the kindE version of `dnodes_pipe.py` (Section 2.7 to 2.9) |
