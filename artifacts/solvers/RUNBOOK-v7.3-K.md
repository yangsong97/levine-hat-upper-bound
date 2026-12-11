# Runbook, run K: tau = 18739679/3968 = 4722.701361, bound read at f' = 585615/124 = 4722.701613

Engine v7.3. Tree: `solvers-code-v7.zip` + `runJ_addon.zip` + `v72_pieces_addon.zip` + `v73_addon.zip` + `solvers/lists/runK_addon.zip`
(sha256 d05f06f97952170f1c4997850f8787e56523be520ecb7324184fdaf9d16792bb), in a new directory.

**State of this file: complete, for the orchestrator's decision. It starts nothing: no job of run K goes to the fleet before the orchestrator says so**
(the control job of Section 4 is the exception; the orchestrator started it at 19:06 UTC on 2026-11-12). This file replaces `solvers/RUNBOOK-v7.3-K-draft.md`.
(a) Open: the orchestrator's decision (its own gates: the tree certificates and the theory at this floor).
(b) Done: the structure agent's reading of the tools of the add-on (`NOPART`, the zips with bzip2, `compare_copies.py`): `structure/runK-tools-reading.md`, does not block; its
corrections to the draft and the two central checks the orchestrator adopted from it are in this text (Section 5).
(c) Done: `D4 LISTS EQUAL at floor 4722` from the second d=4 build (build at floor 4720, 512 shards, merged 18:57 UTC; `solvers/lists/d4_list_f4720.zip`): the list of this run is
byte-identical to the cut of the second builder.
(d) Done: the expected file. `structure/expected-runK.zip` (sha256 e63e43e862032575e10c71bae45a368c840876b191768965feb0642f196c9e78), file `expected_recorded_f18739679_3968.txt` (sha256 f60a06a97e06b4d5be3ea74cad69ec9168c8eca9d6df09cf1ea4ca30472d42f1): 1,107,063 orbits = QBAR 20,163 + D 1,086,879 + E 15 + F1 1 + F2 1 + 4 without a kind (NONE). The centre uses it byte for byte as `data/expected_K_18739679_3968.txt` (Section 5); the runners do not need it. Re-derived on my machine with `d5orbits_stream` from the bare representatives: 1,107,063 distinct orbits, every representative of the file is the canonical representative of its orbit, K_5, 13440 H_5, omega_5, stabiliser order and orbit size equal for every orbit, every K_5 > tau; 1,028,383 orbits above 585615/124, 78,680 at 585615/124 exactly (D 78,674, E 2, NONE 4), none between tau and 585615/124; its part above 2342783/496 is the expected file of run J (165,811 orbits, the same values; the two orbits at 37484529/7936 are now named F1 and F2) and has the representatives of `recorded_reps.txt` of run J. The literature agent confirmed all lines with its own code (`literature/expcheck-runK.zip`).

Run K: `listmode topclose closednodes` at f = tau = 18739679/3968 with the d=4 list of floor 4722
(`data/d4_lit_f4722_pairfree.txt`, 30,179 orbits, sha256 89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207;
its first 30,089 lines are the list of floor 4723 of run J; 30,090 members are above tau and are roots: the 29,752 roots of
run J with the same numbers, and 338 more). It certifies (CERT'_f) for f = tau (strict) and, with the recorded orbits above
f', for every f' >= f (rule (G), README Section 12).

**Why this tau.** The bound is to be read at f' = 585615/124 = 18739680/3968: the structure agent predicts four orbits without
a kind with K_5 = 585615/124 exactly, and above that value only orbits that are top-blind or of the kinds Q-bar, D, E, F. The
engine takes tau with a denominator of at most 4096, so the run is made one unit of 1/3968 below f'. It records every orbit
with K_5 > tau that is not top-blind, those at f' exactly among them (predicted: 78,680 = 78,674 of kind D, 2 of kind E and
the four without a kind); the bound uses only the recorded orbits above f' (strict; predicted: 1,028,383). Values of K_5 strictly between tau and f' are possible in
principle (known orbits have denominators up to 31744); the prediction has no orbit there, and Section 5 lists whatever is recorded there.
(M + 62 f')/63 at f' = 585615/124 is 49194601/10416 = 4722.983967 (x 1/13440 = 0.3514125); which bound follows from the run is the orchestrator's statement
(Corollary S8 of the reductions agent and the theory of the kinds), not this file's.

**Acceptance rule (orchestrator).** (1) An expected orbit that was not recorded (missing > 0): nothing is listed. (2) Recorded
orbits that are not in the expected file (new) are findings: they are tested like every recorded orbit, belong to the record
and go to the kind tests. (3) The floor of the bound is f' = 585615/124 if every recorded orbit above it has a kind, otherwise
the largest K_5 of a recorded orbit without one. `close_accept_parts.py` states the two numbers separately and writes both
lists in full (Section 5).

| | |
|---|---|
| `<ARGS>` | `data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1` |
| options | `pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes` (`tasktimes` writes the side file `shard_S.tasks` and nothing else; the log, the leaf file and the closed-node file do not depend on it) |
| name N | `d5_tau18739679_3968_f4722_1_g589_2_list_top` |
| cut | 64 shards; 54 plain, 10 in pieces (shard 50 in 4; shards 58, 55, 49, 48, 19, 28, 47, 46, 36 in 2: 22 piece jobs): 76 jobs per copy, the same in both copies |
| memory | ONE job per machine, 4 threads. Memory: 4.6 GiB peak (measured: 4.60 GiB on the reference job on two machines, 4.63 GiB on shard 63/64). A machine with less than 5200 MiB AVAILABLE must not take part (`free -m \| awk '/^Mem:/ {print $7}'`) |
| disk | 83 bytes per recorded leaf; the largest job (13 to 15 million leaves) writes about 1.2 GB; under 3 GB per job with the files of the reduction |
| cost (estimate, `solvers/ESTIMATE-585615_124.md`) | 61 to 72 four-core machine-hours per copy; job list below: engine 51 machine-hours, reduction 14, 343 million leaves per copy |

## 0. Layout of the two copies (decided by the orchestrator)

- **Two copies, C = 1 and C = 2, cut into the same 76 jobs.** A job is one engine run (a plain shard, or one piece p of P
  of a shard), one call of `reduce_leaves.sh` with one tag, and one zip. Never reduce two shards in one call: the central
  script pairs the jobs of the two copies by (shard, piece) and stops if the copies are cut differently.
- **A machine works for one copy only.** The two copies can run at the same time; nothing is shared.
- **Copy 1 publishes its orbit files, copy 2 does not.** Copy 2 runs the same reduction with `NOPART=1`: the orbit file
  `part_<tag>.txt` is written, hashed into the manifest and stays on the machine; the zip holds everything else. The centre
  compares, job by job, the sha256 and the number of orbits of copy 2's manifests with the files of copy 1 (Section 5).
  A runner of copy 2 keeps `part_<tag>.txt` until the run is accepted: if a pair differs, that file is asked for.
- **Zips with bzip2** (`zip -Z bzip2 -9`, the default of the new `reduce_leaves.sh`): ordinary zip files, read by `unzip` 6.00
  and by Python.
- **Conditions of the structure agent's reader for shards that exist only in pieces** (`structure/v73-reading.md` Section 5.3):
  (P1) one engine version for the whole run: every job of both copies is made in a tree of this add-on (source sha256
  2aad0536…e368; the checkers refuse a directory with two source hashes);
  (P2) each copy of a pieced shard is assembled from piece runs of its own (`check_d5_runs_lowmem.py DIR1 DIR2` and
  `compare_copies.py` stop if a piece run stands in both copies), and the directory of a piece does not exist before its job starts;
  (P3) the P piece zips are the record of a pieced shard and are published and kept with the copy;
  (P4) one pieced shard is run a third time as a plain shard and compared with the assembled pieces of both copies: the control job.
- **Control job: shard 55, plain, with the v7 binary** (Section 4; started by the orchestrator on runner 63 at 19:06 UTC). Shard 55 is the cheapest of the pieced shards whose first root has
  one long first-level task, so the run compares v7.3 with v7 exactly where the threads of v7.3 help each other. Expected time with
  v7: about 171 minutes (run J: 125). Without a long task the cheapest would be shard 36 (about 100 minutes with v7).

## 1. Set-up of a runner (new directory)

```
mkdir runK && cd runK && unzip -q <path>/solvers-code-v7.zip && cd solvers-code-v7
unzip -o -q <path>/runJ_addon.zip && unzip -o -q <path>/v72_pieces_addon.zip && unzip -o -q <path>/v73_addon.zip && unzip -o -q <path>/runK_addon.zip
make                                                     # all binaries from the sources of this tree
sha256sum -c HASHES.txt | grep -v ': OK$'                # prints nothing (90 files)
sha256sum bin/d5glue bin/d5orbits_stream bin/tb_node_check data/d4_lit_f4722_pairfree.txt
free -m | awk '/^Mem:/ {print $7}'                       # 5200 or more
zip -q -Z bzip2 -9 /tmp/zt_$$.zip HASHES.txt && rm /tmp/zt_$$.zip && echo "zip writes bzip2"
```
Binaries on the runner class: `bin/d5glue` 140f17f53c97f0a37f0da8b3927d80c6f72ceba0437167add4a18dbdcd319bf0 (v7.3),
`bin/d5orbits_stream` 0c5ce3f2b0da0bae871c0e7602728dc1a808236191c79565b1563e565e686f4c, `bin/tb_node_check`
714643e39f2a0a4f6fc246677bdba350b44442031bdb51e945f648a2a66bec91; the list 89ad833b…6207. A machine that copies an existing tree
must delete `bin/d5glue` before `make`. If the last line does not appear: set `ZIPMETHOD=deflate` for every call of
`reduce_leaves.sh` on that machine and say so in the report (the script tests the zip program again before it starts).

**Reference job R (every runner, once; about 4 minutes): shard 319 of 1024** (accepted by the orchestrator; the values below are those of my machine
and were confirmed on two fleet machines, runner 63 with the v7 binary and runner 106 with this tree). It is no part of the run (the run is cut into 64).
```
N=d5_tau18739679_3968_f4722_1_g589_2_list_top; A="data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1"; O="pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes"
TAG=ref NOZIP=1 ./run_d5.sh $A 1024 319 319 4 $O
./reduce_leaves.sh ${N}_ref r319 18739679 3968 319 | tail -n 1
grep -E '^(SUMMARY|RULE|CLOSED)' out5/${N}_ref/shard_319.log; sha256sum out5/${N}_ref/shard_319.leafdig
```
Expected: `REDUCTION OK: 1 shards, 62491 leaves, orbits: 8496 part_sha256 584d230934c3b33ef3da70a88215c0cb4d01d896bb9c73664d3257f8dcab5689; ...`
and the three lines (SUMMARY up to `leafOmegaChecked=` and `time=`): 
```
SUMMARY tau=18739679/3968 floor=4722/1 shard=319/1024 rootsTotal=30090 rootsDone=30 pairRoots=190886 nodes=1552370 h4evals=1552370 completes=425421 above=62491 pen=0/0 directCalls=8190 directNodesWithoutPenaltyBound=0 split=320826/329016 leafOmega=425421
RULE top closed=298 byFree: 0:0 1:0 2:295 3:0 4:3 5:0 6:0 7:0 8:0
CLOSED nodes=298 digest=v2:61a458905d81841d6371c05785f3caf5f6763818033cfcec173fd5969c387c18 nodefile=1
```
Leaf digest file: sha256 c917dba825cf5dbb4e9e1c2dc0795afba36d2dfb8671d950f086994a72dd0dc5. Time: on my machine 185 s of engine (4.60 GiB) and 15 s of reduction; with the v7 binary on fleet runner 63: 234 s and 18 s. Report "reference OK" or the lines. The 30 roots of this job (319, 1343, ..., 30015) include roots
that are new at this tau; they record 62,491 leaves in 8,496 orbits and close 298 nodes by the pattern rule, so every step of the
reduction has work to do. The zip of the reference job is not published.
Checks of this job on my machine: (1) with the v7 binary in a tree built by the recipe of the control job (Section 4): SUMMARY, RULE and CLOSED lines equal to those above, the leaf digest file byte-identical, the same REDUCTION line (engine 204 s). (2) On fleet runner 63 with the v7 binary (19:08 UTC, the reference step of the control job): the same three lines, the same hash of the leaf digest file, the same REDUCTION line. (3) In 2 pieces with v7.3 through `run_piece.sh` (engine 92 s and 110 s; 15,619 and 46,872 leaves in 7,319 and 8,116 orbits; piece 1 reduced with `NOPART=1`), assembled and compared with the plain v7 run: `PIECES ASSEMBLED: shard 319/1024: 2 pieces, 30 roots, 190886 first-level tasks, each in exactly one piece; 62491 leaves, 298 closed nodes` and `PIECES EQUAL TO PLAIN: shard 319/1024: header equal, 30 root lines equal up to the time fields, per-root leaf counts and digests equal (62491 leaves), SUMMARY (up to time and leafOmegaChecked), RULE and CLOSED lines equal (298 closed nodes)`. That is condition (P4) in small, on the list and at the tau of the run. (4) A second machine with the v7.3 tree (message 0 of Section 8): fleet runner 106 (19:45 UTC): hashes of the set-up as expected, the same three lines, the same hash of the leaf digest file, the same REDUCTION line, engine 196 s, 4.60 GiB, reduction 15 s, zip 39,206 bytes. `leafOmegaChecked` is not one of the reference values: it counts a self-test (each thread re-evaluates every 128th leaf it scores with the scalar routine and stops the run if the two values differ), so it depends on how the leaves fall on the threads: 3326 on my machine and on runner 106, 3325 on runner 63
A machine with other binary hashes: `./selftest_d5.sh` (`SELFTEST PASSED`), the tests of `RUNBOOK-v7.3.md` Section 2, `./copies_test.sh`,
and shard 63/64 as a second reference: `TAG=ref63 NOZIP=1 ./run_d5.sh $A 64 63 63 4 $O; ./reduce_leaves.sh ${N}_ref63 ref_s63 18739679 3968 63`. On my machine: engine 1,156 s (4.63 GiB), reduction 209 s;
```
SUMMARY tau=18739679/3968 floor=4722/1 shard=63/64 rootsTotal=30090 rootsDone=470 pairRoots=2818834 nodes=18418508 h4evals=18418508 completes=13738299 above=1433161 pen=0/0 directCalls=85842 directNodesWithoutPenaltyBound=0 split=3887439/3973281 leafOmega=13738299
RULE top closed=970 byFree: 0:0 1:0 2:964 3:0 4:6 5:0 6:0 7:0 8:0
CLOSED nodes=970 digest=v2:cd72c4e05da7bbf194d21f42d5fa04baaf1a490454a277b1dfcf25ebcb2f7a31 nodefile=1
REDUCTION OK: 1 shards, 1433161 leaves, orbits: 130332 part_sha256 67fe96f9e37107fa269d51e88899ce004a9e7946948d28d250725269421c0dc7; ...
```
sha256 of `shard_63.leafdig`: e26151aa3e2a493f7d91681cc69dc8f919fcb9e14e245abc231a9316d9383c9a. The same lines and the same orbit file as the probe of 16:42 UTC (direct call of the engine). This directory is a reference and not the shard 63 of a copy

## 2. The jobs

One row per shard, longest job first. Minutes are estimates for the fleet's four-core machines: the times of run J (v7) per root,
scaled by the ratios of my probe at this tau (first root of the shard: 1.5 to 1.9 by its class; all other roots: 1.21) and
divided by 3.7 busy threads; leaves: run J x 2.9 to 9.3 by class; reduction: 145 s per million leaves (pieces: half or a quarter of the
shard's leaves x 1.5, because the leaves are not spread evenly over the pieces). I trust the order and the totals to within 20%, not the single minutes.

| shard | jobs | first root | run J, v7, whole shard (min) | engine per job (min) | leaves per job (million) | reduction per job (min) | job (min) | report if the engine still runs after (min) |
|---|---|---|---|---|---|---|---|---|
| 58 | 2 pieces | one long task | 215 | 99 (the piece with the long task; the other: 41) | 0.5 | 2 | 101 | 199 |
| 48 | 2 pieces | heavy | 81 | 58 | 7.4 | 27 | 84 | 115 |
| 38 | plain | heavy | 54 | 66 | 6.4 | 15 | 82 | 133 |
| 57 | plain | one long task | 91 | 75 | 1.8 | 4 | 79 | 150 |
| 47 | 2 pieces | heavy | 87 | 54 | 6.4 | 23 | 77 | 108 |
| 41 | plain | heavy | 47 | 58 | 6.5 | 16 | 74 | 117 |
| 50 | 4 pieces | heavy | 188 | 67 | 1.7 | 6 | 73 | 135 |
| 28 | 2 pieces | heavy | 75 | 55 | 4.8 | 17 | 72 | 110 |
| 55 | 2 pieces | one long task | 125 | 69 (the piece with the long task; the other: 46) | 0.8 | 3 | 72 | 137 |
| 42 | plain | heavy | 41 | 52 | 6.4 | 15 | 68 | 104 |
| 49 | 2 pieces | heavy | 58 | 42 | 6.5 | 24 | 66 | 84 |
| 46 | 2 pieces | heavy | 69 | 51 | 3.1 | 11 | 63 | 103 |
| 0 | plain | heavy | 24 | 31 | 13.1 | 32 | 63 | 62 |
| 1 | plain | heavy | 26 | 30 | 12.9 | 31 | 62 | 61 |
| 33 | plain | heavy | 37 | 48 | 5.6 | 13 | 61 | 95 |
| 36 | 2 pieces | heavy | 67 | 50 | 2.9 | 10 | 60 | 99 |
| 2 | plain | heavy | 22 | 29 | 12.9 | 31 | 60 | 60 |
| 19 | 2 pieces | heavy | 55 | 40 | 4.3 | 16 | 55 | 79 |
| 20 | plain | heavy | 33 | 43 | 4.1 | 10 | 53 | 87 |
| 3 | plain | light | 22 | 27 | 10.5 | 25 | 53 | 60 |
| 21 | plain | heavy | 32 | 42 | 4.1 | 10 | 52 | 84 |
| 24 | plain | heavy | 30 | 40 | 4.2 | 10 | 51 | 81 |
| 8 | plain | light | 20 | 25 | 10.3 | 25 | 50 | 60 |
| 7 | plain | light | 20 | 26 | 10.2 | 25 | 50 | 60 |
| 39 | plain | heavy | 28 | 37 | 5.3 | 13 | 50 | 74 |
| 25 | plain | heavy | 29 | 39 | 4.2 | 10 | 49 | 78 |
| 18 | plain | heavy | 28 | 39 | 4.0 | 10 | 49 | 79 |
| 14 | plain | heavy | 29 | 39 | 4.0 | 10 | 49 | 78 |
| 4 | plain | light | 19 | 23 | 10.1 | 24 | 48 | 60 |
| 5 | plain | light | 18 | 23 | 10.2 | 25 | 47 | 60 |
| 6 | plain | light | 17 | 23 | 10.2 | 25 | 47 | 60 |
| 52 | plain | one long task | 44 | 43 | 1.7 | 4 | 47 | 86 |
| 45 | plain | heavy | 28 | 36 | 4.2 | 10 | 46 | 72 |
| 40 | plain | heavy | 25 | 35 | 4.3 | 10 | 46 | 71 |
| 9 | plain | one long task | 36 | 32 | 5.5 | 13 | 45 | 64 |
| 43 | plain | heavy | 29 | 36 | 3.8 | 9 | 45 | 72 |
| 23 | plain | heavy | 29 | 37 | 3.4 | 8 | 45 | 74 |
| 27 | plain | heavy | 29 | 36 | 3.4 | 8 | 45 | 73 |
| 15 | plain | heavy | 28 | 36 | 3.4 | 8 | 44 | 72 |
| 30 | plain | heavy | 27 | 35 | 3.3 | 8 | 43 | 71 |
| 22 | plain | heavy | 27 | 35 | 3.3 | 8 | 43 | 71 |
| 34 | plain | heavy | 24 | 32 | 4.6 | 11 | 43 | 64 |
| 44 | plain | heavy | 25 | 31 | 4.6 | 11 | 43 | 63 |
| 37 | plain | heavy | 23 | 32 | 4.4 | 11 | 42 | 63 |
| 26 | plain | light | 31 | 35 | 2.5 | 6 | 41 | 70 |
| 53 | plain | one long task | 33 | 30 | 4.3 | 10 | 40 | 60 |
| 35 | plain | heavy | 22 | 31 | 4.1 | 10 | 40 | 61 |
| 29 | plain | heavy | 25 | 30 | 4.0 | 10 | 40 | 61 |
| 13 | plain | heavy | 25 | 33 | 2.8 | 7 | 40 | 67 |
| 51 | plain | one long task | 38 | 31 | 3.6 | 9 | 39 | 62 |
| 17 | plain | heavy | 26 | 32 | 2.8 | 7 | 39 | 64 |
| 31 | plain | heavy | 21 | 28 | 4.3 | 10 | 39 | 60 |
| 54 | plain | one long task | 41 | 35 | 1.6 | 4 | 39 | 69 |
| 11 | plain | heavy | 26 | 32 | 2.7 | 6 | 38 | 64 |
| 10 | plain | one long task | 34 | 27 | 4.2 | 10 | 37 | 60 |
| 56 | plain | one long task | 40 | 33 | 1.7 | 4 | 37 | 66 |
| 32 | plain | heavy | 19 | 26 | 4.5 | 11 | 37 | 60 |
| 16 | plain | heavy | 23 | 30 | 2.8 | 7 | 36 | 60 |
| 12 | plain | heavy | 21 | 27 | 3.0 | 7 | 35 | 60 |
| 63 | plain | light | 18 | 20 | 1.4 | 3 | 24 | 60 |
| 61 | plain | light | 15 | 18 | 1.3 | 3 | 21 | 60 |
| 59 | plain | light | 13 | 16 | 1.3 | 3 | 19 | 60 |
| 62 | plain | light | 14 | 15 | 1.4 | 3 | 19 | 60 |
| 60 | plain | light | 13 | 16 | 1.2 | 3 | 19 | 60 |

Order, longest job first, written shard(minutes) with xP for a shard in P pieces: `58x2(101) 48x2(84) 38(82) 57(79) 47x2(77) 41(74) 50x4(73) 28x2(72) 55x2(72) 42(68) 49x2(66) 46x2(63) 0(63) 1(62) 33(61) 36x2(60) 2(60) 19x2(55) 20(53) 3(53) 21(52) 24(51) 8(50) 7(50) 39(50) 25(49) 18(49) 14(49) 4(48) 5(47) 6(47) 52(47) 45(46) 40(46) 9(45) 43(45) 23(45) 27(45) 15(44) 30(43) 22(43) 34(43) 44(43) 37(42) 26(41) 53(40) 35(40) 29(40) 13(40) 51(39) 17(39) 31(39) 54(39) 11(38) 10(37) 56(37) 32(37) 16(36) 12(35) 63(24) 61(21) 59(19) 62(19) 60(19)`

**The cut.** The orchestrator decided the pieces: shard 50 in 4, and shards 58, 55, 48, 28, 47, 46, 36 and (decision of 18:50 UTC) 49 and 19 in 2.
My earlier statement that with 18 piece jobs a job takes up to about 75 minutes was too loose: shards 49 and 19 plain would have taken about 115 and 99
minutes with their reductions. With the cut above the jobs of 5 shards are still expected above 75 minutes: shard 58 in 2 pieces (101), shard 48 in 2 pieces (84), shard 38 plain (82), shard 57 plain (79), shard 47 in 2 pieces (77).
The tools do not care how many pieces a shard has, as long as both copies use the same number.

**Shard 58** holds the longest single first-level task met so far (run J, v7: one thread for about 9,500 s). Pieces cannot split a task;
v7.3 lets the idle threads work inside it. The row above assumes that this task grows like that of root 51 (x 1.4). Measured: root 58 of run J alone with v7.3 on my machine (4 threads; the machine also ran package tests, the d=4 merge and the check of the expected file, so the times are upper bounds): 6,318 s of wall time for the root against 12,201 s and 12,203 s with v7 on the fleet; the root line equals both fleet copies in all 61 fields that are not times, 36,728 leaves with the fleet's leaf digest, 1,454 closed nodes. Of its 7,081 first-level tasks the long one (index 7036) took 3,192 s with the other threads helping (66,413 children handed over in the root), where v7 held one thread for about 9,500 s; the next tasks take 621, 609, 459, 426 and 424 s. Task 7036 has an even index: **of the 2 pieces of shard 58, piece 0 is the long one.** With the growth of root 51 (x 1.4) piece 0 is expected at 90 to 100 minutes of engine and piece 1 at 35 to 40, as in the table; 4 pieces would bring the long one to about 75 minutes only.

**"Still running" rule.** Report a job whose engine is still running after the minutes of the last column (twice the estimate, and
never before 60 minutes) with `tail -c 300` of the `.out` file of the shard, `free -m` and `uptime`; do not stop it. The engine has
no checkpoint: a stopped job starts again from its first root. The reduction of a job with 13 to 15 million leaves takes about half an hour.

## 3. Commands of a job (runner of copy C)

Before the start write the marker `solvers/runs/started/runK_<tag>.txt` (one line: runner, job, "reference OK", start time, available
memory in MiB). Tags: plain shard S: `k<C>_s<S>`; piece p of P of shard S: `k<C>_s<S>pc<p>of<P>`.

Plain shard S:
```
C=<1 or 2>; S=<shard>; N=d5_tau18739679_3968_f4722_1_g589_2_list_top
A="data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1"; O="pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes"
nohup env NOZIP=1 ./run_d5.sh $A 64 $S $S 4 $O > run_K_s$S.log 2>&1 &
# when out5/$N/shard_$S.done exists:
if [ $C = 2 ]; then export NOPART=1; fi
./reduce_leaves.sh $N k${C}_s$S 18739679 3968 $S | tail -n 1
grep -E '^(SUMMARY|RULE|CLOSED)' out5/$N/shard_$S.log | sed -E '/^SUMMARY/ s/ (pairRoots|nodes|h4evals|completes|pen|directCalls|split|leafOmega|leafOmegaChecked)=[^ ]*//g'
sha256sum out5/${N}_k${C}_s$S.zip
```
Piece p of P of shard S:
```
C=<1 or 2>; S=<shard>; P=<pieces>; p=<piece, 0 .. P-1>; T=k${C}_s${S}pc${p}of$P; N=...; A=...; O=...     # as above
[ ! -e out5/${N}_pc${p}of$P ] || echo "STOP: out5/${N}_pc${p}of$P exists"       # see below
nohup ./run_piece.sh $A 64 $S $P $p 4 $O > run_K_$T.log 2>&1 &
# when out5/${N}_pc${p}of$P/shard_$S.done exists:
if [ $C = 2 ]; then export NOPART=1; fi
./reduce_leaves.sh ${N}_pc${p}of$P $T 18739679 3968 $S | tail -n 1
grep -E '^(SUMMARY|PIECE|RULE|CLOSED)' out5/${N}_pc${p}of$P/shard_$S.log | sed -E '/^SUMMARY/ s/ (pairRoots|nodes|h4evals|completes|pen|directCalls|split|leafOmega|leafOmegaChecked)=[^ ]*//g'
grep "^R $S " out5/${N}_pc${p}of$P/shard_$S.tasks; grep '^T ' out5/${N}_pc${p}of$P/shard_$S.tasks | sort -k6,6 -g -r | head -n 3
sha256sum out5/${N}_pc${p}of${P}_$T.zip
```
- Last line of `reduce_leaves.sh`: `REDUCTION OK: 1 shards, <L> leaves, orbits: <O> part_sha256 <...>; out5/<zip> (<bytes> bytes, sha256 <...>)`,
  for copy 2 followed by `; NOPART: the orbit file is not in the zip and stays in out5/...`. Anything else (`REDUCTION FAILED: ...`): report it, publish nothing.
- **Publish the zip** under `solvers/runs/` (plain: `<N>_k<C>_s<S>.zip`; piece: `<N>_pc<p>of<P>_k<C>_s<S>pc<p>of<P>.zip`). **ONE message per
  job:** the `REDUCTION OK` line, the sha256 of the zip, the log lines printed above (for a piece also the line `R S ...` and the three
  longest tasks), and the wall time of the engine.
- **Keep on the machine until the run is accepted:** `shard_S.above`, `shard_S.closed`, `shard_S.tasks` and (copy 2) `part_<tag>.txt`.
- **Copy 2, on request of the orchestrator after the run** (a sample test of the centre, Section 5): publish the kept orbit file of the job,
  `zip -q -Z bzip2 -9 -j out5/orbitfile_<tag>.zip out5/<directory of the job>/part_<tag>.txt`, as `solvers/runs/orbitfile_<tag>.zip`.
- **A piece starts in a clean place.** The directory `out5/<N>_pc<p>of<P>` is named by p and P only. If the check line prints STOP, the
  machine has made a piece with the same p and P before: move that directory away first (`mv out5/${N}_pc${p}of$P out5/kept_<its tag>`); it must be
  kept, not deleted. If it is the same job that failed or was stopped, delete it and start again.
- A machine may take a second plain job after the first; the reduction of the second then reads the leaf files of the first once more
  for its digest step (one to two minutes per GB), which changes nothing in the result.
- Zip sizes: measured on my machine: shard 63/64 (1,433,161 leaves, 130,332 orbits): 486,516 bytes with the orbit file (copy 1) and 22,058 bytes without (copy 2); the reference job: 39,185 and 6,762 bytes. An orbit line costs 3.0 to 3.6 bytes in the zip (five orbit files of the probe), everything else about 22 KB per job. Estimate for the run (other roots: 0.113 orbit lines per leaf as in shard 63; first roots: their lines in run J times the growth of their leaves, calibrated on roots 51, 59 and 19; a piece of 2 lists about 0.9 and a piece of 4 about 0.75 of the lines of its shard): 15.5 million orbit lines in the 76 orbit files of a copy (13.8 to 18), so **copy 1 about 54 MB (43 to 67), copy 2 about 2 MB**, the largest zip under 2 MB; control job, markers and one sample orbit file under 3 MB

## 4. Control job (one runner, once; condition (P4)): shard 55 plain with the v7 binary

A v7 tree in a directory of its own: `solvers-code-v7.zip` + `runJ_addon.zip` only, and from the add-on of run K the list and `FLOORS.txt`.
```
mkdir ctlK && cd ctlK && unzip -q <path>/solvers-code-v7.zip && cd solvers-code-v7 && unzip -o -q <path>/runJ_addon.zip && make
unzip -o -q <path>/runK_addon.zip data/d4_lit_f4722_pairfree.txt FLOORS.txt
sha256sum bin/d5glue src/d5glue.cpp data/d4_lit_f4722_pairfree.txt     # cadf846ef035b6d317d7d0d4a202c49e0e5cf567ab4b431dbbe1323e2ff88c01, 24472628fdabe1983e3a05facf00daa84c9ba4ef7553f5b9c976ab9c0400f309, 89ad833b…6207
N=d5_tau18739679_3968_f4722_1_g589_2_list_top; A="data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1"
nohup env NOZIP=1 ./run_d5.sh $A 64 55 55 4 pen=32 directf=8 gamma=589/2 listmode topclose closednodes > run_K_ctl.log 2>&1 &     # no tasktimes: v7 does not know it
./reduce_leaves.sh $N ctl_s55 18739679 3968 55 | tail -n 1
sha256sum out5/${N}_ctl_s55.zip
```
(`sha256sum -c HASHES.txt` in this tree names `FLOORS.txt` as changed: one line was added.) Expected time: about 171 minutes of engine
(with v7 the long task of root 55 runs on one thread) and 4 minutes of reduction; report it as still running after 342 minutes.
The zip is that of the v7 script (deflate, with the orbit file of the whole shard); publish it under `solvers/runs/`. The centre compares
its log and leaf digests with the assembled pieces of shard 55 of both copies (Section 5). It is a test and no part of the certificate.

## 5. Central acceptance (a tree of this add-on; binaries built)

DIR1, DIR2: the zips of the plain jobs of copy 1 and of copy 2, unzipped flat. Every piece zip is unzipped into a directory of its own.
```
mkdir -p DIR1 DIR2 PCS CTL
for z in <zips of the plain jobs of copy 1>; do unzip -q -o $z -d DIR1; done          # the same with copy 2 into DIR2
for z in <the piece zips of both copies>; do t=$(basename $z .zip); unzip -q $z -d PCS/k${t##*_k}; done      # PCS/k1_s50pc0of4, ..., PCS/k2_s36pc1of2
for c in 1 2; do for sp in 50:4 58:2 55:2 49:2 48:2 19:2 28:2 47:2 46:2 36:2; do s=${sp%:*}; P=${sp#*:}
  python3 assemble_pieces.py DIR$c $(for p in $(seq 0 $((P - 1))); do echo PCS/k${c}_s${s}pc${p}of$P; done) | tail -n 1; done; done     # 20 lines PIECES ASSEMBLED
unzip -p <path>/structure/expected-runK.zip expected_recorded_f18739679_3968.txt > data/expected_K_18739679_3968.txt; sha256sum data/expected_K_18739679_3968.txt   # f60a06a9…42f1
python3 close_accept_parts.py DIR1 18739679 3968 data/expected_K_18739679_3968.txt       # copy 1: coverage, floor, manifests, merge, representatives, comparison
python3 check_d5_runs_lowmem.py DIR2 | tail -n 1                                         # copy 2: D5 CLOSURE COVERAGE OK
python3 check_d5_runs_lowmem.py DIR1 DIR2 | tail -n 1                                    # RERUN IDENTICAL (all 30,090 roots; stops if a piece run stands in both copies)
python3 compare_copies.py DIR1 DIR2 | tail -n 1                                          # COPIES EQUAL BY JOB
unzip -q <zip of the control job> -d CTL
for c in 1 2; do python3 assemble_pieces.py --compare CTL TMP$c PCS/k${c}_s55pc0of2 PCS/k${c}_s55pc1of2 | tail -n 1; done      # twice PIECES EQUAL TO PLAIN (TMP1, TMP2: new empty directories)
```
What each line shows:
- `close_accept_parts.py DIR1 ...`: the acceptance of copy 1 as in run J (every root of the list in exactly one shard, floor bound to the list,
  every manifest against its files, the orbit files merged by equal representative into `DIR1/exceptions5.txt` (equal representatives carry
  equal integers, the leaves add up to those of the logs, no orbit at or below f), every representative pair-free and not top-blind by two
  programs, comparison with the expected file by representative). The script does not test that a representative is the canonical form of
  its orbit: that rests on `d5orbits_stream` on the runners and, for the expected orbits, on the re-derivation of the expected file
  (Section 6). A representative that was not canonical would show as an orbit listed twice or as one missing and one new orbit; it cannot hide one. New in this add-on: the line
  `comparison with the expected file: expected and not recorded (missing): M, listed in DIR1/missing_orbits5.txt; recorded and not expected (new): N, written in full (lines of exceptions5.txt) to DIR1/new_orbits5.txt`.
  Its last line is one of
  `CLOSURE ACCEPTED: f = 18739679/3968: L leaves recorded in O orbits; expected orbits with K_5 > f: E; missing 0, new 0: the recorded set equals the expected set`,
  `CLOSURE ACCEPTED WITH NEW ORBITS: f = 18739679/3968: L leaves recorded in O orbits; expected orbits with K_5 > f: E; missing 0, new N; the certified statement holds with the recorded set (DIR/exceptions5.txt); the new orbits are not in the expected set: report them (all of them are in DIR/new_orbits5.txt)`,
  `CLOSURE ACCEPTANCE FAILED: ...` (with missing > 0: an expected orbit was not recorded; rule (1): nothing is listed).
- `check_d5_runs_lowmem.py DIR2`: copy 2 covers all roots; its counts, leaf digests and closed-node verdicts are consistent.
- `check_d5_runs_lowmem.py DIR1 DIR2`: the two copies agree at every root in every deterministic count and in the digest of the leaves.
- `compare_copies.py DIR1 DIR2`: (C1) the copies are cut into the same jobs; (C2) per job the same leaf counts per shard, the same number of
  orbits, the same sha256 of the orbit file; (C3) every job of copy 2 has the foreign verdict `top-complete 0` on its leaves and a report of
  `d5orbits_stream` that ends with `D5ORBITS OK`, read all its leaves with all engine values confirmed and counts the orbits of the manifest;
  (C4) every orbit file of copy 1 is there and has the sha256 and the number of lines of its manifest; (C5) every shard is in exactly one plain
  job or in the P pieces of its table; (C6) the leaf numbers of the manifests are those of the logs; (C7) the two members of a pair are
  different runs (the logs differ). Last line `COPIES EQUAL BY JOB: ...` or `COPIES DIFFER: ...` with the reason.
- **`exceptions5.txt` of copy 2 is not computed**, because the centre does not have the orbit files of copy 2. It would be the file of copy 1:
  the orbit file of a job is a function of the set of its leaf lines, `exceptions5.txt` is a function of the orbit files of the jobs, and by
  (C2) the orbit files of copy 2 have the hashes of those of copy 1. What rests on the machines of copy 2: that the sha256 in a manifest is
  that of the file `d5orbits_stream` wrote from the leaf file of the job (one line of the script). The leaves themselves are compared with
  copy 1 by `RERUN IDENTICAL`. An acceptance text should say this in these words.
- Control job: `PIECES EQUAL TO PLAIN: shard 55/64: header equal, R root lines equal up to the time fields, per-root leaf counts and digests equal (L leaves), SUMMARY (up to time and leafOmegaChecked), RULE and CLOSED lines equal (C closed nodes); ...` for each copy: v7.3 in 2 pieces gives what v7 gives plain, on the new list.

Two more central checks, adopted by the orchestrator from the reading of the tools (`structure/runK-tools-reading.md`, remarks 5 and 6):
```
# (a) sample test of the one link that is taken on trust from copy 2: one job of copy 2, named by the orchestrator after the run, publishes its orbit file
unzip -q <path>/orbitfile_<tag2>.zip -d SAMPLE; sha256sum SAMPLE/part_<tag2>.txt; grep '^orbits:' DIR2/part_<tag2>.manifest     # the same sha256
cmp SAMPLE/part_<tag2>.txt DIR1/part_<tag1>.txt && echo "ORBIT FILE OF COPY 2 EQUAL TO THAT OF COPY 1: job <tag2> / <tag1>"         # <tag1> = the same job in copy 1 (k1_... for k2_...)
# (b) the record of run J inside the record of run K, by representative (v7.3 on the list of floor 4722 against v7 on the list of floor 4723)
python3 exceptions_exact.py DIR1/exceptions5.txt 2342783 496 2> /dev/null | cut -d' ' -f1 | sort > DIR1/reps_above_J.txt
unzip -p <path>/solvers/runs/runJ_recorded_165811.zip recorded_reps.txt | sort > DIR1/reps_runJ.txt
cmp DIR1/reps_above_J.txt DIR1/reps_runJ.txt && echo "RECORD OF RUN J = RECORD OF RUN K ABOVE 2342783/496: $(wc -l < DIR1/reps_runJ.txt) orbits, the same representatives"
```
(b) must print 165811. With `missing 0, new 0` against the expected file it is implied, because that file contains the expected set of run J line by
line; it is made in any case.

The record and the floor (copy 1; all comparisons exact):
```
python3 exceptions_exact.py DIR1/exceptions5.txt > DIR1/exceptions5_exact.txt 2> DIR1/levels.txt            # all recorded orbits, exact values, sorted by K_5; levels in levels.txt
python3 exceptions_exact.py DIR1/exceptions5.txt 585615 124 > DIR1/above_floor_exact.txt 2> DIR1/levels_above_floor.txt   # recorded orbits with K_5 > f' = 585615/124 (strict; predicted: 1,028,383 = QBAR 20,163 + D 1,008,205 + E 13 + F1 1 + F2 1)
awk '$2 == "585615/124"' DIR1/exceptions5_exact.txt > DIR1/at_floor_exact.txt; wc -l < DIR1/at_floor_exact.txt   # recorded at K_5 = f' exactly (predicted: 78,680 = D 78,674 + E 2 + 4 without a kind)
python3 - DIR1/exceptions5_exact.txt <<'PY'                                                                  # recorded orbits with tau < K_5 < f'
import sys; from fractions import Fraction as F
r = [l.split()[:4] for l in open(sys.argv[1]) if F(l.split()[1]) < F(585615, 124)]
print('recorded orbits with 18739679/3968 < K_5 < 585615/124: %d' % len(r)); [print(' '.join(x)) for x in r[:50]]
PY
cut -d' ' -f1 DIR1/above_floor_exact.txt > DIR1/above_floor_reps.txt        # bare representatives for the kind tests
python3 exceptions_exact.py DIR1/exceptions5.txt 2342783 496 2> /dev/null | wc -l      # recorded orbits with K_5 > 2342783/496: 165811 = the record of run J
python3 omega_table.py DIR1/exceptions5.txt 25 16 > DIR1/omega.txt; tail -n 1 DIR1/omega.txt; head -n 1 DIR1/omega.txt
```
Rule (3): every orbit of `above_floor_exact.txt` gets the kind tests (structure agent, reductions agent, Verifier 2, as for run J); if all have a
kind the floor is 585615/124; otherwise it is the largest K_5 of one without a kind (rule (G): `exceptions_exact.py` with that value).
`new_orbits5.txt` holds the new orbits as lines of `exceptions5.txt`; their exact values are the lines of `exceptions5_exact.txt` with the same first column.
Time and memory at the centre are not measured at this size. `close_accept_parts.py` on copy 1 of run J (165,811 orbits from 1,789,311 lines of 64 orbit
files, `exceptions5.txt` of 20 MB) took 267 s and 0.15 GiB on my machine beside another job; with 1.1 million orbits expect about half an hour, about 1 GiB
and an `exceptions5.txt` of about 135 MB. `compare_copies.py` on the two copies of run J: 3 s.

## 6. Pre-checks on my machine

- **Root condition of (G2)** (h_16 + 30 f <= 31 tau + Gamma OscLB(root); the engine stops at a root that violates it, so this is a pre-check of
  the parameters and no part of the proof): checked for all 30,179 members of the list at tau = 18739679/3968, floor 4722 with the engine's own routines (`exactH4`, `oscSweep`, `exceeds`; diagnostic build of the v7 source that stops after the list is read, as for runs F to J, README Section 12): it holds everywhere (0 members violate it), smallest slack 204.62, at member 344 with 13440 h_4 = 4760 (run J: 194.81). The 338 roots that are new at this tau (29752 to 30089) also ran through the v7.3 engine itself: exit 0, no leaf, smallest slack among them 344.91
- **Planted tests** on the four orbits without a kind at K_5 = 585615/124, as in `RUNBOOK-v7-J.md` Section 6: done on my machine (20:13 UTC). `data/floor_585615_124.txt` = the four representatives of kind NONE of the expected file (`grep -v '^#' data/expected_K_18739679_3968.txt | awk '$5 == "NONE" {print $1}' > data/floor_585615_124.txt`, sha256 fb30d284aa2c75641da1a6859ef85c73d12015479fec2f95918d7b55722e234f; each has K_5 = 585615/124, 13440 H_5 = 146580/31, omega_5 = 5/2, |Stab| = 32).
```
mkdir -p out5/strictK; A="data/d4_lit_f4722_pairfree.txt"; O="pen=32 directf=8 gamma=589/2 topclose plantjobs=1"
./bin/d5glue $A 18739679 3968 4722 1 out5/strictK/at $O plantfile=data/floor_585615_124.txt > out5/strictK/at.out 2>&1; tail -n 1 out5/strictK/at.plants
./bin/d5glue $A 18739681 3968 4722 1 out5/strictK/hi $O plantfile=data/floor_585615_124.txt > out5/strictK/hi.out 2>&1; tail -n 1 out5/strictK/hi.plants
```
  `at` (the tau of the run): `PLANTFILE: 4 partitions: every kernel orbit of every image reached as a leaf above tau: 4; every image ended at a node closed by a pattern rule: 0; not above tau and no leaf reported: 0; FAILED: 0`; `hi` (tau = 18739681/3968, one unit of 1/3968 above f'): `PLANTFILE: 4 partitions: every kernel orbit of every image reached as a leaf above tau: 0; every image ended at a node closed by a pattern rule: 0; not above tau and no leaf reported: 4; FAILED: 0`. So the run records the four orbits at the floor value, and they are not above it (50 s each; the orbits are reached from root 115)
- **Probe at this tau** (`solvers/ESTIMATE-585615_124.md`): shard 63/64, roots 51, 59, 115 and pieces of roots 19 and 50 ran with the binary of this
  tree; every leaf passed the foreign test (`top-complete 0`) and the recomputation of its values in `d5orbits_stream`.
- **Tests of the add-on** (`CHANGES-runK.txt` Section 6): `copies_test.sh` in a tree built from the five zips; `compare_copies.py` on the two
  complete copies of run J (64 jobs, 50,951,542 leaves).

## 7. Limits

- The job minutes are estimates from one machine and five roots; the fleet's machines differed by up to 30% in run J.
- The prediction of the record is not proven complete; that is why new orbits are findings and not errors.
- `NOPART`, the bzip2 zips and `compare_copies.py` are new in this add-on. They were tested at small size, on run J's files and on the reference jobs at
  the tau of the run, and read by the structure agent (`structure/runK-tools-reading.md`: does not block). No complete run with pieces has gone
  through all the calls at full size yet. The reductions of copy 2 are compared with copy 1 through the hashes of the orbit files and one sample file.
- A shard in pieces has no plain copy in this run except shard 55 (control job).

## 8. Job messages (texts for the runners; S = shard, P = number of pieces, p = piece)

**Message 0, set-up and reference job (every runner, once, before its first job).**
```
RUN K, set-up. One job at a time on this machine, 4 threads, nothing else running.
1. New directory:
   mkdir runK && cd runK && unzip -q <shared>/solvers/solvers-code-v7.zip && cd solvers-code-v7
   unzip -o -q <shared>/solvers/lists/runJ_addon.zip && unzip -o -q <shared>/solvers/lists/v72_pieces_addon.zip && unzip -o -q <shared>/solvers/lists/v73_addon.zip && unzip -o -q <shared>/solvers/lists/runK_addon.zip
   make
   sha256sum -c HASHES.txt | grep -v ': OK$'          # must print nothing
   sha256sum bin/d5glue bin/d5orbits_stream bin/tb_node_check data/d4_lit_f4722_pairfree.txt
   free -m | awk '/^Mem:/ {print $7}'                 # must be 5200 or more
   zip -q -Z bzip2 -9 /tmp/zt_$$.zip HASHES.txt && rm /tmp/zt_$$.zip && echo "zip writes bzip2"
   Expected hashes, in this order: 140f17f53c97f0a37f0da8b3927d80c6f72ceba0437167add4a18dbdcd319bf0, 0c5ce3f2b0da0bae871c0e7602728dc1a808236191c79565b1563e565e686f4c,
   714643e39f2a0a4f6fc246677bdba350b44442031bdb51e945f648a2a66bec91, 89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207.
   Another hash, less memory, or no line "zip writes bzip2": stop and report; do not start a job.
2. Reference job (about 4 minutes):
   N=d5_tau18739679_3968_f4722_1_g589_2_list_top; A="data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1"; O="pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes"
   TAG=ref NOZIP=1 ./run_d5.sh $A 1024 319 319 4 $O
   ./reduce_leaves.sh ${N}_ref r319 18739679 3968 319 | tail -n 1
   Expected: REDUCTION OK: 1 shards, 62491 leaves, orbits: 8496 part_sha256 584d230934c3b33ef3da70a88215c0cb4d01d896bb9c73664d3257f8dcab5689; ...
   That line: go on with your job. Anything else: stop and report the line.
```

**Message 1, plain shard S, copy 1.**
```
RUN K, copy 1, shard S (plain). Tag k1_sS. Expected: engine E minutes, reduction R minutes (table of the runbook).
Marker first: solvers/runs/started/runK_k1_sS.txt (one line: runner, "run K copy 1 shard S", "reference OK", start time, available memory in MiB).
   S=<S>; N=d5_tau18739679_3968_f4722_1_g589_2_list_top; A="data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1"; O="pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes"
   nohup env NOZIP=1 ./run_d5.sh $A 64 $S $S 4 $O > run_K_s$S.log 2>&1 &
When out5/$N/shard_$S.done exists:
   ./reduce_leaves.sh $N k1_s$S 18739679 3968 $S | tail -n 1
   grep -E '^(SUMMARY|RULE|CLOSED)' out5/$N/shard_$S.log | sed -E '/^SUMMARY/ s/ (pairRoots|nodes|h4evals|completes|pen|directCalls|split|leafOmega|leafOmegaChecked)=[^ ]*//g'
   sha256sum out5/${N}_k1_s$S.zip
Publish out5/${N}_k1_s$S.zip under solvers/runs/ with the same name. ONE final message: the line "REDUCTION OK: ...", the sha256 of the zip, the log lines
printed above, the wall time of the engine (started= and finished= of out5/$N/shard_$S.meta), and whether the machine was paused.
Keep out5/$N/shard_$S.above, shard_$S.closed and shard_$S.tasks until told otherwise.
While the job runs keep a timer that wakes you at least every 40 minutes (a machine whose agent is inactive for about two hours is paused).
If the engine is still running after T minutes (last column of the table): report with "tail -c 300 out5/$N/shard_$S.out", "free -m" and "uptime";
do not stop it. A line "REDUCTION FAILED: ..." or a failed engine: report it and publish nothing.
```

**Message 2, plain shard S, copy 2.** Message 1 with `k2` in place of `k1` everywhere (tag, marker, zip name) and the reduction line
```
   NOPART=1 ./reduce_leaves.sh $N k2_s$S 18739679 3968 $S | tail -n 1
```
whose last line ends with `; NOPART: the orbit file is not in the zip and stays in out5/...`, and one more sentence:
```
Keep also out5/$N/part_k2_s$S.txt (the orbit file; it is not in the zip). If the orchestrator asks for it after the run:
   zip -q -Z bzip2 -9 -j out5/orbitfile_k2_s$S.zip out5/$N/part_k2_s$S.txt      and publish it as solvers/runs/orbitfile_k2_s$S.zip
```

**Message 3, piece p of P of shard S, copy 1.**
```
RUN K, copy 1, shard S, piece p of P. Tag k1_sSpcpofP. Expected: engine E minutes, reduction R minutes (table of the runbook).
Marker first: solvers/runs/started/runK_k1_sSpcpofP.txt (as for a plain job).
   S=<S>; P=<P>; p=<p>; T=k1_s${S}pc${p}of$P; N=d5_tau18739679_3968_f4722_1_g589_2_list_top; A="data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1"; O="pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes"
   [ ! -e out5/${N}_pc${p}of$P ] || echo "STOP: out5/${N}_pc${p}of$P exists"
If that prints STOP: this machine has made a piece with the same p and P before; move that directory away (mv out5/${N}_pc${p}of$P out5/kept_<its tag>), keep it, and go on.
(If it is this very job that failed or was stopped: delete the directory and start again.)
   nohup ./run_piece.sh $A 64 $S $P $p 4 $O > run_K_$T.log 2>&1 &
When out5/${N}_pc${p}of$P/shard_$S.done exists:
   ./reduce_leaves.sh ${N}_pc${p}of$P $T 18739679 3968 $S | tail -n 1
   grep -E '^(SUMMARY|PIECE|RULE|CLOSED)' out5/${N}_pc${p}of$P/shard_$S.log | sed -E '/^SUMMARY/ s/ (pairRoots|nodes|h4evals|completes|pen|directCalls|split|leafOmega|leafOmegaChecked)=[^ ]*//g'
   grep "^R $S " out5/${N}_pc${p}of$P/shard_$S.tasks; grep '^T ' out5/${N}_pc${p}of$P/shard_$S.tasks | sort -k6,6 -g -r | head -n 3
   sha256sum out5/${N}_pc${p}of${P}_$T.zip
Publish out5/${N}_pc${p}of${P}_$T.zip under solvers/runs/ with the same name. ONE final message: the line "REDUCTION OK: ...", the sha256 of the zip, the
log lines, the line "R S ..." and the three longest tasks, the wall time of the engine, and whether the machine was paused.
Keep the directory out5/${N}_pc${p}of$P until told otherwise. Timer, "still running" rule and failures as for a plain job.
```

**Message 4, piece p of P of shard S, copy 2.** Message 3 with `k2` in place of `k1` (so `T=k2_s${S}pc${p}of$P`), the reduction line
```
   NOPART=1 ./reduce_leaves.sh ${N}_pc${p}of$P $T 18739679 3968 $S | tail -n 1
```
and the sentence about the orbit file: it is `out5/${N}_pc${p}of$P/part_$T.txt`; on request
`zip -q -Z bzip2 -9 -j out5/orbitfile_$T.zip out5/${N}_pc${p}of$P/part_$T.txt`, published as `solvers/runs/orbitfile_$T.zip`.

**Control job:** the message of Section 4 (sent by the orchestrator at 19:06 UTC to runner 63; its reference step gave the expected line).

**Machines.** One job per machine at a time. With 76 machines per copy every job starts at once and a copy is finished when its longest job is (about
100 minutes of job, 10 minutes of set-up and reference job). With fewer machines hand the jobs out in the order of Section 2, longest first; 40 machines per
copy give about 2.5 hours. A fresh machine needs the five zips, a C++ compiler with OpenMP and `make` (as for every earlier run; the binary must come out
with the hash above, which needs the machine class of the fleet with AVX-512), `python3`, `zip` with bzip2 and `unzip`, 5200 MiB of available memory and
3 GB of disk per job. The expected file is not needed on the runners.
