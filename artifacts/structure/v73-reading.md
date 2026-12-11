# Reading of engine v7.3: idle threads take children of direct-mode nodes (rule (HP)); v7.3 with pieces

Author: structure agent (reader, as for v7.2). 2026-11-12, 18:17 UTC. Status labels: **[verified by reading]** (I read the code and can state why), **[tested]** (run on my machine; programs and logs in `structure/v73-reading.zip`), **[not verified]**.
Object: `solvers/lists/v73_addon.zip` (sha256 30cc4240cd1669cf30bbd40049502faa978e289c2c449e236f8c475e8eec60ee), `solvers/RUNBOOK-v7.3.md` (sha256 2fa7f93cc2d12c7a2e3a053374ddcd93ba3b206463d3293824887c758108e7a7), `solvers/README.md` Section 14 (the copy I read has sha256 cf5de7790503fba46d60e4b92694da0c198687869e8dbdcc8b1bdc903db1c325), on top of `solvers-code-v7.zip` + `runJ_addon.zip` + `v72_pieces_addon.zip`.

## 0. Verdict

**Is rule (HP) true as stated: for every root, the same multiset of leaf lines and of closed-node lines and the same counters of the root line as v7.2 and v7, for every number of threads and every schedule of the handed-over children? Yes**, with the exceptions that the author names (time fields, `leafOmegaChecked`, the partition named on the `BEST` line, the order of the lines). **[verified by reading]** for the four points of attack (Section 3), and **[tested]** with a comparison of my own: 72 runs of v7.3 on three small shards against the v7 binary, and 6 runs on single roots at run J's parameters against the fleet's v7 record, up to 138,922 children handed over in one run, on 2 to 16 threads of a machine with 4 cores that was busy with another job (Section 6).

The argument I checked, in one paragraph. A handed-over child is searched by the same function `directSolve` with the same arguments as in v7.2, on a copy of the 62 labels, by a searcher object that belongs to the thread that runs it. `directSolve` and everything below it read only their arguments and constants, and write only counters, lines and scratch buffers that are filled before they are read; no frame above a direct-mode call reads anything that the call left behind. So it does not matter which thread runs a child, nor when. The two facts this rests on, "a searcher is used only by its own thread" and "a thread takes up a child only at a point where its searcher holds no unfinished computation that the child could disturb", follow from the code and from the OpenMP rules for tied tasks; I also checked the first with an assertion in a test build, and it never fired.

**The two script changes** (my suggestions 1 and 2 for v7.2) do what they say **[verified by reading]**; the refusals of the author's test are reproduced **[tested]**.

**v7.3 with pieces, and shards that exist only in pieces.** Is the union of the P pieces of a shard made with v7.3 the record of the plain shard (of v7.3, v7.2 and v7)? **Yes** **[verified by reading]** (Section 5.1), **[tested]** line by line on three small shards (24 piece runs, P = 3, 4, 5) and through the author's tools. A shard may be run only in pieces: soundness needs only that every first-level task is searched by some piece, which the coverage rule of the assembly shows from the logs, and that no handed-over child is left when a root line is written (point (iv)); equality with a plain shard is not used. What is lost without a plain copy is a comparison, and Section 5.3 says what I ask for in its place. **Conditions for the acceptance** (Section 5.3): (P1) one engine version for the whole run; (P2) each copy of a pieced shard assembled from piece runs of its own; (P3) the piece zips are the record and are kept; (P4) once per run, one pieced shard also as a plain shard, compared with the pieces of both copies. (P1) and (P2) are enforced by the scripts.

**The layout planned for the floor $\frac{585615}{124}$** (copy 2 without orbit files): I would sign the variant with the same P in both copies and the hashes of the orbit files compared, with the six central checks of Section 5.4. The central script for it did not exist when I wrote this; I have not read it.

**Not covered:** the bit path. Its acceptance script does not know pieces (Section 5.5).

**Nothing blocks the use of v7.3, plain or in pieces, with the parts path.** Five remarks are in Section 7. The one that concerns the orchestrator is 7.1: a run made with v7.3 has both copies made with v7.3 (one source hash), so the standard acceptance never compares it with a v7 record. The qualification by the reference shard of the runbook does that for the list of run J; for a run on a new list, condition (P4) with the v7 binary does it.

## 1. What I read

Completely: `CHANGES-v7.3.txt`; `d5glue_v7.2_to_v7.3.diff`; `scripts_v7.2_to_v7.3.diff`; `help_test.sh`; the runbook; README Section 14. For Section 5 also `solvers/ESTIMATE-585615_124.md` (sha256 28b977feb65761e4a3ada1ad0f03ccc6c4898f5925b821bbdf01059379c30fdc), `solvers/SCHEME-bit-path.md` and the manifest step of `close_accept_bits.py`.
In `src/d5glue.cpp` (v7.3, sha256 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368), whole functions: `directSolve`, `directNode`, `helpChild`, `solve`, `placeCand`, `pairRoot`, `leafAbove`, `tbNode`, `closedRecord`, `flushAbove`, `Stats::add`, `sweep5blk`, `oscExactComplete`, `splitCut`, the end of `penBound` (the output for the children), the loop over the first-level tasks and the root line (lines 1340 to 1375); and by search over the whole file every `static` and `thread_local` declaration, every `omp` pragma, every use of `collect`, `TEAM`, the `HELP_` variables and `omp_get_thread_num`.
From the reading of v7.2 I use: the body of `penBound`, `computeOsc` and the other users of thread-local buffers fill what they read (`structure/v72-pieces-reading.md`, Section 3); the diff v7.2 → v7.3 does not touch them.

## 2. What I verified about the package [tested]

- `diff` of the v7.2 source (sha256 8b971af6…cd7c) and the v7.3 source gives `d5glue_v7.2_to_v7.3.diff` byte for byte: 56 lines on the v7.3 side, 6 on the v7.2 side. `sha256sum -c HASHES.txt`: 85 of 85. `make` in a fresh tree gives `bin/d5glue` 140f17f53c97f0a37f0da8b3927d80c6f72ceba0437167add4a18dbdcd319bf0, the hash the author states (g++ 13.3.0).
- `run_piece.sh`, `assemble_pieces.py`, `reduce_leaves.sh`, `check_d5_runs.py`, `run_d5.sh`, `verify_closed.py` are byte-identical to v7.2; my diff of the two changed scripts is the published one.

## 3. Why (HP) holds: the four points of attack [verified by reading]

Notation: line numbers of the v7.3 source. Outside planted tests, `topcount` and `directtest` (with any of them `TEAM` is null and nothing is handed over).

**(i) `directSolve(child)` is a function of the child and the root.** Its arguments are the label array, `m`, `nfree`, `alive`, `depth`, `lbW`, `lbM`, `f2`. `alive` is read only under `if (PLANT)` (lines 814, 832, 851 to 854, 865); `depth` is only passed on; `f2` is read only under `if (PLANT)` (832). So the empty list that `helpChild` passes (line 1037) is equivalent to the list of the plain call. What direct mode reaches:

| function | reads | writes |
|---|---|---|
| `patternOf` → `tbNode` (180) | the labels, the table `TBP` (constant) | nothing |
| `closedRecord` (221) | labels, `nfree`, the root index `ABOVE_ROOT` (set before the parallel region) | the digest in the searcher's `st`; the line, under `critical(closedfile)` |
| `sweep5blk` (394), `oscExactComplete` (493) | labels at the indices 0 … 61 only, constant tables | local arrays |
| `leafAbove` (796) | labels, `m`, the sum, `lbW`, `lbM`; `st.leafOsc & 127` chooses the leaves that get the scalar re-check | counters and the leaf buffer of `st`; `flushAbove` under `critical(abovefile)` |
| `penBound` (539) | labels, `m`, the thresholds | thread-local buffers (filled before they are read); the placements of the children are copied into the `PenChild` of the caller's stack (line 637), a struct with arrays, not pointers |
| `directNode` (825) | the above | counters of `st`; `st.bestS` (a maximum; the partition named depends on the order) |

No function of this list reads a member of the searcher other than `st` and `collect`, and `st` enters a decision only in the two places named (the sample of re-checked leaves, the best partition). In a plain run direct mode works on a 62-byte array on the stack of `solve` (line 997), so the 62-byte copy of a handed-over child (line 857) is the same kind of object; nothing reads beyond index 61.

**(ii) Nothing after a child's call reads what the child wrote.** The frames that can be alive on a thread when a child runs somewhere else, or when a foreign child runs on this thread:
- `directNode`: after the loop over the children it restores the two labels of the branching vector (864) and returns. Its data are the list of placements `l0`, `l1` (stack, copied from the `PenChild` before the loop, line 845), `a`, `nch`, the arguments. Inside the loop it writes the two labels of the child into `blk` and, when the child is handed over, copies `blk` at once (857): the copy is made when the task is created, before the loop goes on.
- `directSolve`: after `directNode` only code of `topcount`.
- `solve` (997 to 998): after `directSolve` it adds the time and returns. The frames of `solve` and `placeCand` above it continue with their own `State` objects (stack; `State C = S` at 908, 1003, 1013), the root data and local arrays (`cap`, `nc`, `total`); they read no counter of `st`, and no thread-local buffer without filling it first (the only buffer outside `penBound` and `computeOsc` is `ell` in `splitCut`, 891, filled by `splitEll` in the same call).
- `pairRoot`: nothing after `placeCand`.
So a call of `directSolve` leaves nothing behind on which later code of the thread depends. This is what makes a child movable, and it is also why a foreign child may run on a searcher between two of its own calls.

**(iii) Where a thread can start a handed-over child, and in which state its searcher is then.** `helpChild` (1033) is a static function: it takes the searcher `TEAM[omp_get_thread_num()]`, never the searcher of the thread that created the task; the task is tied (no `untied` clause), so it stays on the thread that started it. Hence the invariant: **a searcher is used only by its own thread**, in first-level tasks (`W[tid]`, line 1356) and in handed-over children alike; its counters and buffers are never touched by two threads.
A thread starts a task only at a task scheduling point. In the parallel region these are: the creation of a task (859), the end of the `taskgroup` (after `pairRoot` has returned), the barrier at the end of the region, and the completion of a handed-over child. There is no such point inside a `critical` section, inside `penBound` or inside any other function that holds a scratch buffer.
- At the end of the taskgroup, at the barrier and after a completed child the thread has no frame of the search: its searcher holds nothing but counters.
- At the creation of a task the thread is in the loop of `directNode` at the place where v7.2 calls `directSolve(child)`. If the runtime starts a task there (libgomp does so only for the new task itself, when more than 64 tasks per thread are waiting; the OpenMP rules would also allow another descendant of the thread's own task), the effect on this searcher is that of a call of `directSolve` at that place, and by (ii) the frames above do not depend on which child that call searches; the foreign child works on its own copy of the labels.
So in every case the child's call is the same function of the same arguments as in v7.2, and its increments go to the counters of some searcher of the root.

**(iv) The root line waits for all children.** Every first-level task runs inside `#pragma omp taskgroup` (1355): the thread leaves it only when all tasks created in it, and their descendants, are complete. The parallel region ends with its barrier only when no task of the region is left. After the region `TEAM` is set to null, the engine stops if `HELP_PENDING` is not zero (1361), and only then are the `st` of all searchers added (the v7.2 code). The counters of the root line and the closed-node digest are sums (the digest: a sum of hashes modulo 2^256), `best` is a maximum, the leaf lines and closed-node lines are unions; so the result does not depend on which searcher held what.

**The rule that decides when a child is handed over** (`HELP_IDLE`, `HELP_PENDING`, `HELP_FLAG`, `helpmin`, `helptest`) reads and writes only its own variables and chooses between line 859 and line 862, which by the above give the same result. The loop over the first-level tasks (a shared counter in place of `schedule(dynamic, 1)`) gives every index to exactly one thread; the test "number of `pairRoot` calls = number of indices of this piece" of v7.2 is kept.

**Not covered by this argument**, as in v7 and v7.2: undefined behaviour (a read of memory that was never written). The sanitizer build of Section 6.4 found none on the cases it ran.

## 4. The two script changes [verified by reading]

- (S1) `close_accept_parts.py` (lines 86 to 88, 99 to 100): every line of `pieces_i.txt` must carry `manifest_sha256` (64 hex digits), and the manifest file of every piece tag in the directory must have that sha256. The part file is bound through the manifest, as before. So a manifest and part file of one piece under the tag of another piece are refused whatever their leaf counts.
- (S2) `check_d5_runs_lowmem.py DIR1 DIR2` (lines 277 to 287): the `log_sha256` values of all tables `pieces_*.txt` of the two directories must be disjoint.
Both act only where a table `pieces_i.txt` exists.

## 5. v7.3 with pieces; shards that exist only in pieces

### 5.1 A v7.3 piece is the v7.2 piece [verified by reading]

- The task list `prs` of a root is built before the parallel region (lines 1327 to 1339); the diff does not touch these lines. The piece filter is the same test on the same index, `(int)(i % (size_t)PIECE_N) != PIECE_I` (line 1353), in place of the same test inside the `parallel for` of v7.2. The number `ndo` of tasks of the piece (1343), the stop if the number of `pairRoot` calls differs from it (1363), and the fields `tasks`, `tasksdone`, `taskdig` of the root line (1381 to 1383) are unchanged.
- So piece p/P under v7.3 calls `pairRoot` for exactly the tasks of piece p/P under v7.2, and by Section 3 every call, with its children wherever they run, writes the lines and adds the counts of the v7.2 call. With (PC1) and (PC2) of `structure/v72-pieces-reading.md` (Sections 2 to 4 there): the union of the P pieces made with v7.3 is the plain shard of v7.3, of v7.2 and of v7 (leaf lines and closed-node lines as multisets, every counter as a sum, with the exceptions of (HP)).
- The storage that v7.3 adds (`TEAM`, `HELP_IDLE`, `HELP_PENDING`, `HELP_GIVEN`, `HELP_FLAG`, the counter `nextTask`) is set anew at every root (1348 to 1349) and enters only the choice between lines 859 and 862 and the choice of the next index. So the table "what outlives a task" of the v7.2 reading (Section 3 there) stays complete: nothing that outlives a task enters the search.
- In a piece the threads run out of first-level tasks earlier than in the plain shard, so more children are handed over. Nothing new happens: it is the case "thread at the barrier" of point (iii).

### 5.2 The scripts for pieces [verified by reading]

`run_piece.sh` and `assemble_pieces.py` are byte-identical to v7.2, so the v7.2 reading applies as it stands: a shard is assembled only from the pieces 0 … P−1, each exactly once, with equal headers, source hash, list hash, command and task digests; a missing, doubled or foreign piece cannot pass. Because header, source hash and command must be equal, all pieces of one copy of a shard come from one version. Because the two-copy call demands one source hash in each directory, equal to `HASHES.txt` and equal in both directories, a run is made with one version. New in v7.3 are (S1) and (S2) of Section 4.

### 5.3 A shard that exists only in pieces

In run J the pieced shards were further copies and were compared with plain copies. In a run where a shard is made only in pieces there is no plain copy of it.

- **Soundness does not need a plain copy.** The certificate needs that every first-level task of every root of the shard was searched, and that the search below a task is valid. The first is (PC1): the engine's stop at line 1363 and, from the logs, the coverage rule of `assemble_pieces.py` (`tasksdone = pairRoots = #{j < T : j ≡ p mod P}` in every piece, one task digest per root, the sum equal to T). The second is v7's mathematics together with point (iv). (PC2), the equality with the plain shard, is not used.
- **What a plain copy adds is a comparison:** that the union does not depend on the cut. Two pieced copies with the same P compare the machines and the thread schedules, as two plain copies do; they would agree with each other on a fault that depends only on (root, task index, P). I know no such fault, and line 1353 leaves little room for one. But a comparison at full size exists so far only for v7.2 (shards 51 and 50 of run J against their plain copies).

Conditions for the acceptance of a run that has shards in pieces only:

- **(P1) One version.** All shards and pieces of both copies are made from one source (enforced by the scripts, Section 5.2).
- **(P2) Each copy of a pieced shard is assembled from piece runs of its own.** No piece run stands in both copies (enforced by (S2)). A piece directory is empty before its job starts (runbook, Section 5).
- **(P3) The record of a pieced copy is its P piece zips.** `pieces_i.txt` and the `ASSEMBLED` line bind their logs, meta files, digests and manifests by sha256. The zips are kept with the copy.
- **(P4) One comparison with a plain shard, once per run.** One of the pieced shards is run a further time as a plain shard and compared with the assembled pieces of both copies by `assemble_pieces.py --compare` (every root line up to the time fields, the per-root leaf digests, the SUMMARY, RULE and CLOSED lines). If the plain run is made with the v7 binary, it is at the same time the comparison of v7.3 with v7 on the new list (remark 7.1). `--compare` accepts a plain run of another binary; the author's `piece_test.sh` uses it that way.

(P4) is a test and not part of the proof. I ask for it because it costs one job and is the only place where the run is compared with something that was not made with the same cut and the same engine version.

**Different P in the two copies** is an alternative to (P4) when both copies publish their orbit files: every pieced shard is then a full-size test that the union does not depend on the cut. The scripts accept such copies **[tested]** (Section 6.5).

### 5.4 The layout planned for the floor $\frac{585615}{124}$: copy 2 without orbit files

As the orchestrator described it to me (18:05 UTC): copy 1 publishes its orbit files; copy 2 publishes its logs, meta files, leaf digests, foreign verdicts and the manifests with the sha256 of its orbit files; 18 piece jobs per copy; a new central script compares the jobs of the two copies. **I have not seen that script.** My view on the three variants that were put to me **[opinion, with the reasons]**:

- (i) The same P in both copies, pairs compared by the hash of the orbit file. **I would sign this**, with (P1) to (P4) and the checks below. The hash is then the only comparison of the two reductions (leaf file to orbit file), and it exists only if both copies are cut alike. A byte comparison of every reduction is worth more than the cut test, and (P4) supplies the cut test.
- (ii) Different P, pairs compared only by `RERUN IDENTICAL`. Not as it stands: the reductions of copy 2 for the pieced shards, which are the heaviest shards, would be compared with nothing. Copy 1 would still be protected by the leaf-count sums of the acceptance and by the expected set, so this is the loss of the second copy at that step, not a hole in the certificate.
- (iii) Different P, and copy 2 publishes its orbit files for the pieced shards. Sound; it needs more new central code than (i): per shard the merge of each copy's pieces, and the comparison of representative, S5, m, Wt, stabiliser order, orbit size, and the leaves summed over the pieces.

What the central script must check in variant (i):

1. Copy 1: the full acceptance as in run J (assembly of the pieced shards, `check_d5_runs_lowmem.py DIR1`, `close_accept_parts.py DIR1` with the tables `pieces_i.txt`).
2. Copy 2: assembly of its own pieces; `check_d5_runs_lowmem.py DIR2` (`D5 CLOSURE COVERAGE OK`); per tag the manifest checks of copy 1 except the read of the orbit file: the foreign verdict `top-complete 0` on exactly its leaves, the report `D5ORBITS OK` of `d5orbits_stream` on that number of leaves, the leaf counts per shard equal to the logs.
3. `check_d5_runs_lowmem.py DIR1 DIR2`: `RERUN IDENTICAL`.
4. Pairing: the jobs of the two copies correspond one to one by (set of shards, p/P), and no job of either copy is left over. Per pair: per shard the same number of leaves; the same number of orbits; the same sha256 of the orbit file; and in copy 1 that sha256 is the sha256 of the published file. (This uses that the orbit file is a function of the set of leaf lines and not of their order; in runs I and J the two copies of a shard had equal hashes. If it failed for a pair, the check would refuse two honest copies, which is the safe side.)
5. The two members of a pair are different runs: the sha256 of their shard logs differ. (S2) does this for pieces. For plain shards no script does it, and in this layout it matters: a copy-2 zip that is the copy-1 zip without its orbit file would pass every other check.
6. The acceptance text says that `exceptions5.txt` of copy 2 is not computed, and why it would equal that of copy 1: the merge is a function of the orbit files, and these are byte-identical by check 4.

### 5.5 The bit path is not covered

`solvers/lists/bit_path_tools.zip` (sha256 408d27d32a41d1cb90beab8df8031b28e037c45b03997cce52608c4032b1847a) predates pieces. `close_accept_bits.py` has no handling of `pieces_i.txt` and stops with "shard i is in two manifests" (line 93) when a shard has one manifest per piece; `assemble_pieces.py` copies the files of the parts path for every piece tag, not the bit files `seen_T.bits` and `new_T.txt`. I read no more of the bit path than this. By its own text (`SCHEME-bit-path.md`, Section 5) no complete copy with leaves has gone through it. The orchestrator has decided for the parts path.

## 6. Tests on my machine [tested]

4 cores. During all tests another job of mine used the four cores (at times a third job as well), so the engine's threads were often taken off the processor; this gives more interleavings than an idle machine. Programs and logs are in the zip.

**6.1 My own comparison on three small shards** (`reader_test73.py`; the engine is called directly; reference: the v7 binary on 4 threads). Compared in every run: the leaf file and the closed-node file as sorted lines, and the root lines with a parser of my own (every counter; for pieces the sums over the pieces, digests modulo $2^{256}$). Nothing of the author's scripts is used.

| shard | leaves, closed nodes, roots, counters | runs of v7.3 | children handed over per run, normal rule | forced (`helptest`) |
|---|---|---|---|---|
| list 4730, 4/2000 | 2,272, 620, 7, 242 | 22, all equal | 69 to 5,342 | 17,321 to 125,778 |
| list 4740, 0/4185 | 0, 801, 1, 47 | 24, all equal | 0 to 88 | 2,551 to 15,884 |
| list 4730, 3/2000 | 2,272, 620, 7, 243 | 26, all equal | 18 to 4,047 | 9,791 to 118,411 |

Per shard: the normal rule on 2, 4 and 8 threads; `nohelp`; `helpmin=1`; `helptest helpmin=1` on 2, 3, 4, 8 and 16 threads, three repeats on 4 threads, with `OMP_WAIT_POLICY=passive` (4 threads) and `active` (6 threads); `helptest` with the default `helpmin` (3); and the shard in P pieces (P = 3, 4, 5 for the three shards) with `helptest helpmin=1` on 4 threads and under the normal rule on 3 threads, the union of the pieces compared with the plain v7 shard (a piece counts as a run: 24 piece runs). The v7.2 binary on the same three shards: equal.

**6.2 At run J's parameters, against the fleet's record** (`runj_test73.py`). Single roots of shard 63/64 of run J (list of floor 4723, τ = 2342783/496, the options of run J) with v7.3, compared with the fleet's v7 copy of that shard (`…_copy1_m63.zip`): every counter of the root line, the closed-node digest, the best value, and the leaf digest, computed by my program from my leaf file, against `shard_63.leafdig`.

| root | rule, threads | leaves, closed nodes | children handed over | result |
|---|---|---|---|---|
| 63 | normal, 4 | 41,798, 672 | 4,066 | equal, 48 counters |
| 63 | forced, 4 | 41,798, 672 | 138,922 | equal, 48 counters |
| 319 | forced, 8 | 1,536, 88 | 51,114 | equal, 47 counters |
| 511 | normal, 4 | 39,943, 0 | 480 | equal, 45 counters |
| 511 | forced, 3 | 39,943, 0 | 119,583 | equal, 45 counters |
| 575 | `helpmin=1`, 4 | 39,151, 0 | 57,150 | equal, 45 counters |

**6.3 The invariant of point (iii) in a test build** (`mk_harness.py`, `harness.diff`: 10 lines added, 5 replaced, no rule touched). Every searcher carries the number of its thread; every direct-mode node stops the program if `omp_get_thread_num()` differs from it; counters say where handed-over children start. 8 runs (two shards; normal rule, `helpmin=1`, forced; 2 to 16 threads): all outputs equal to v7, and the owner check never fired. Children that started while the running thread was inside a first-level task of its own: 0. Inside another handed-over child: 0. Greatest nesting: 1. So with libgomp, in these runs, a child always started on a thread that held no frame of the search: on the creating thread after its `pairRoot` call had returned (69,098 of 72,903 children in one forced run), or on another thread that had no first-level task at that moment (2,913 of 2,925 children in one run under the normal rule). The case "a task starts at the point of its creation" of point (iii) did not occur; it is covered by the argument only.

**6.4 Sanitizer build** of the unpatched v7.3 source (`-fsanitize=address,undefined`, `-O1`): 4 runs (normal rule, forced twice, `nohelp`); outputs equal to v7; no message of either sanitizer.

**6.5 Two copies of a shard cut differently** (`job_twoP.sh`), on the complete small run of the author's `piece_test_full.sh` (list 4750, 8 shards, τ = 4750). Its copy has shard 0 from 4 pieces. I ran shard 0 again in 3 pieces with the runner tools and assembled it with the plain shards 1 to 7: `PIECES ASSEMBLED` (247 roots, 67,571 tasks, 5 closed nodes); `D5 CLOSURE COVERAGE OK`; two-copy call, 4 pieces against 3 pieces: `RERUN IDENTICAL` (1,972 roots); 3 pieces against the all-plain copy: `RERUN IDENTICAL`; `CLOSURE ACCEPTED`. My own comparison of the 247 root lines of shard 0 (time fields removed): 4 pieces = 3 pieces = plain; the leaf digest files are byte-identical and the CLOSED lines equal. This shard has no leaves above τ; the case with leaves is 6.1 (shards with 2,272 leaves in 3 and in 5 pieces, each union equal to the plain shard line by line).

**6.6 The author's tests, reproduced.** `help_test.sh`: `HELP TEST PASSED: 30 runs equal to the v7 binary`. `piece_test.sh` on (list 4740, shard 0/4185, 3 pieces) and on (list 4730, shard 4/2000, 5 pieces): `PLAIN v7.3 = v7` four times each, `PIECES ASSEMBLED`, `PIECES EQUAL TO PLAIN` twice each (against the plain v7.3 run and against the v7 run). `piece_test_full.sh`: `D5 CLOSURE COVERAGE OK`, `RERUN IDENTICAL`, `CLOSURE ACCEPTED` twice, and 21 refusals, among them the two new ones: (S1) "manifest of the piece tag …: its sha256 differs from manifest_sha256 of pieces_0.txt", (S2) "the two copies share 4 piece logs". `selftest_d5.sh`: `SELFTEST PASSED`.

## 7. Remarks (none blocking)

1. **A v7.3 run is never compared with a v7 record by the standard calls.** Both copies of a run must have one source hash (`check_d5_runs_lowmem.py`, as in v7.2). Two v7.3 copies that agree are a test of (HP) at full size, because their schedules differ; they are not a comparison with v7. The runbook's qualification (reference shard 63/64 of run J against the v7 reference lines and leaf digest) is such a comparison for the list of run J. For a run on another list (the floor $\frac{585615}{124}$) I suggest one shard made also with the v7 binary and compared per root (counters, leaf digest, closed-node digest), once per run; with pieces this is condition (P4). This is the orchestrator's decision, not a defect of the package.
2. **(S2) can refuse two honest copies** if two runs of the same piece write byte-identical logs. That needs all time fields equal, so it can happen only for pieces that take no measurable time; it errs on the safe side.
3. **Text.** README Section 14 says "no script changes"; the add-on changes `close_accept_parts.py` and `check_d5_runs_lowmem.py` (the runbook and `CHANGES-v7.3.txt` say so). In the proof, the list of task scheduling points should name the completion of a handed-over child, and the sentence "a thread starts a handed-over child only at …" should rest on the invariant that a searcher is used only by its own thread (static `helpChild`, tied tasks); that invariant is what excludes two threads on one set of counters, and the text does not state it.
4. **Test options.** `nohelp`, `helpmin=K`, `helptest` are not in the header of the log (they change no output); the command in the meta file shows them. If a production run must not carry them, `run_d5.sh` could refuse `helptest`.
5. **Two plain copies are not checked to be two runs.** (S2) refuses a piece run that stands in both copies; for plain shards no script compares the log hashes of the two copies. With two full copies a doubled zip is visible in the published files. In a layout where copy 2 publishes no orbit files (Section 5.4) the central script should make that check.

## 8. What I did not verify

- The timings of the author (root 51 and the reference shard of run J at full size); of run J I ran four single roots of the light shard 63 (Section 6.2), no heavy root.
- Other OpenMP runtimes than libgomp of g++ 13.3: the argument of Section 3 uses only the OpenMP rules, the tests only this runtime.
- The mathematics of the search (unchanged by the diff), `d5orbits_stream`, `merge_d5_orbits.py`, `tb_node_check` (unchanged files).
- Behaviour on other machine classes (the binary needs AVX-512).
- v7.3 pieces at full size: no comparison of a pieced v7.3 shard of a production run with a plain shard exists yet (condition (P4)).
- The central script of the layout of Section 5.4, the switch `NOPART=1` and the zips with bzip2: not written or not published when I wrote this.
- The bit path (Section 5.5).

## 9. Files

`structure/v73-reading.zip`: `reader_test73.py`, `summ_reader73.py`, `runj_test73.py`, `mk_harness.py` and `harness.diff` (the test build: an owner check of the searcher at every direct-mode node and statistics; no rule touched), `job_reader73.sh`, `job_harness73.sh`, `job_author73.sh`, `job_runj73.sh`, `job_twoP.sh`, the logs `logs_reader73.txt`, `logs_harness73.txt`, `logs_author73.txt`, `logs_runj73.txt`, `logs_twoP.txt`, `SHA256SUMS.txt`.
