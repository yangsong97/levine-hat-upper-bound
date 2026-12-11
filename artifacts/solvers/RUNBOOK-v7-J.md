# Runbook v7, run J: tau = 2342783/496 = 4723.352823, bound taken at f' = 37484529/7936 = 4723.352949 (add-on `runJ_addon.zip` = the add-on of run I + the d=4 list of floor 4723 + `data/expected_J_2342783_496.txt` + one small test file)

**State of this file:** complete (reference shard and planted tests done). The add-on zip has not changed since the first version.

Run J: `listmode topclose closednodes` at f = tau = 2342783/496 with the d=4 list of floor 4723
(`data/d4_lit_f4723_pairfree.txt`, 30,089 orbits, sha256 b61099ea855c98e4ceb2a0247543cc175890ae12f02ee24f166534391c8caf45;
its first 29,751 lines are the list of floor 4724 of runs H and I; 29,752 members are above tau and are roots: the 29,750
roots of run I with the same numbers, and two more). It certifies (CERT'_f) for f = 2342783/496 (strict) and, with the
recorded leaves above f', for every f' >= f.

**Why this tau.** The structure agent found two orbits with K_5 = 37484529/7936 exactly (13440 H_5 = 586425/124, omega_5 =
331/128, |Stab| = 48) that are not top-blind and of none of the kinds Q-bar, D, E (`data/floor_37484529_7936.txt`). The
floor at which a bound can be taken is therefore f' = 37484529/7936, strict: above it everything known is top-blind or of
the kinds Q-bar, D, E. The engine takes tau with a denominator of at most 4096, so the run is made at
tau = 2342783/496 = 37484528/7936, one unit of 1/7936 below f'. A run at f certifies every f' >= f with the recorded
orbits above f' (rule (G), README Section 12), so nothing is lost: the run records every orbit with K_5 > tau that is not
top-blind, the two at f' among them (they are not above f'), and the bound is read off with
`exceptions_exact.py DIR/exceptions5.txt 37484529 7936` (Section 4). (M + 62 f')/63 at f' = 37484529/7936 is
131203407/27776 = 4723.624964 (x 1/13440 = 0.3514602); which bound follows from the run is the orchestrator's statement
(Corollary S8 of the reductions agent and the theory of the kinds), not this file's.

| run | f (= tau) | d=4 list, floor | `<ARGS>` | directory `out5/<NAME>` | expected record | cost of one copy |
|---|---|---|---|---|---|---|
| J | 2342783/496 | `d4_lit_f4723_pairfree.txt`, 4723 | `data/d4_lit_f4723_pairfree.txt 2342783 496 4723 1` | `d5_tau2342783_496_f4723_1_g589_2_list_top` | `data/expected_J_2342783_496.txt` (sha256 0fff7be81353db8811d5d4681afd399e3b2dd02d8dcd48ed18056ddb81cbc1ae): 165,811 orbits = QBAR 20,163 + D 145,635 + E 11 + NONE 2 (the two at K_5 = f' exactly), the structure agent's prediction (structure/expected-runJ.zip); its part above 4686459/992 is `data/expected_I_4686459_992.txt` (141,511). `d5orbits` re-derives the file: 165,811 distinct orbits, every representative canonical, K_5, 13440 H_5, omega_5, stabiliser order and orbit size equal. The prediction is not proven complete: new orbits are findings and get the kind test | about 43 to 60 four-core machine-hours (reference shard 1043 s against 845 s in run I); a shard takes 12 to 81 minutes, the eight longest 83 to 285 |

Options: `pen=32 directf=8 gamma=589/2 listmode topclose closednodes`. 64 shards, every shard exactly once per copy, ONE
process with 4 threads per machine. **Memory: 4.59 GiB = 4,700 MiB as `free -m` counts** (a machine with less than 5200 MiB AVAILABLE must not take part:
`free -m | awk '/^Mem:/ {print $7}'` must print 5200 or more; never two jobs on one machine). Disk: under 4 GB per machine.
The root condition of G2 (h_16 + 30 f <= 31 tau + Gamma OscLB(root)) was checked beforehand for all 30,089 list members at
tau = 2342783/496, floor 4723 with the engine's own routines: it holds everywhere (smallest slack 194.81).
The d=4 list: the verdict `D4 LISTS EQUAL at floor 4723` of a second d=4 build (the build at floor 4720 covers it) is a
precondition of the bound, as for runs H and I at 4724.

**Order and split.** Shard i holds the roots i, i + 64, i + 128, ...; the heavy roots are among the first 64, so the shards
differ much in time. Estimated order, longest first, written shard(estimated minutes), from the times of runs G and I:

`50(285) 55(139) 57(111) 28(96) 47(95) 48(93) 46(89) 36(83) 58(?) 49(81) 19(72) 41(72) 38(68) 52(59) 42(55) 54(54) 53(49) 56(46) 43(44) 21(40) 51(38) 20(36) 24(36) 30(36) 25(36) 27(36) 15(35) 39(35) 33(35) 45(35) 22(34) 23(33) 18(33) 35(33) 31(32) 40(32) 29(32) 14(32) 26(30) 17(30) 32(29) 9(29) 37(28) 44(28) 11(28) 34(27) 12(27) 16(27) 13(27) 10(23) 0(22) 3(22) 1(21) 2(20) 8(19) 5(19) 7(18) 4(18) 63(18) 6(18) 62(16) 61(15) 59(13) 60(12)`

The estimate of a shard: the time of its first root in run I x 2.18 for the shards 11 to 58 (first root on the level
13440 h_4 = 4781; 2.18 is the ratio measured on root 51: 1687 s here against 775 s in run I) plus the rest of its
run I time x 1.23 (ratio of the reference shards of runs J and I on the solvers agent's machine, 1043 s and 845 s); 58 shards. For the 3 shards without a
run I time: the same from run G, x 1.59 (median ratio of the shard times of runs I and G); 2 shards have their time of run J itself. The shards 58 have no time from runs G and I yet; they are placed after the eight longest known ones.
Start the shards in this order: a machine that becomes free takes the next shard of the list (one shard per machine
is the simplest split). With two shards per machine pair a long one with a short one.
Shard 50 (root 50: 4,649 s of the shard's 5,203 s in run G at tau = 4725) is by far the longest; a root cannot be split.
The two copies can run at the same time on disjoint machines: nothing is shared; they are compared after each has
been accepted.

## 1. Set-up

A machine that has the add-on of run I and passed the reference shard of run I today with the binaries cadf846e…8c01
(`bin/d5glue`), 0c5ce3f2…6f4c (`bin/d5orbits_stream`), 714643e3…ec91 (`bin/tb_node_check`):
```
unzip -o <path>/runJ_addon.zip && sha256sum -c HASHES.txt | grep -v ': OK$'     # prints nothing
sha256sum bin/d5glue bin/d5orbits_stream bin/tb_node_check data/d4_lit_f4723_pairfree.txt   # the three values above and b61099ea…8caf45
free -m | awk '/^Mem:/ {print $7}'                                                # 5200 or more
```
and no new reference shard: the programs are the same files, the list is checked by its hash (by `sha256sum -c`, and again
by the engine against `FLOORS.txt`), and every shard is checked centrally (two copies, leaf digests, foreign checks).
A fresh machine: Section 1 of RUNBOOK-v7 (unzip `solvers-code-v7.zip`, make, HASHES), the three commands above, then the
reference shard of Section 2 (with other binary hashes `./selftest_d5.sh` first).
`runJ_addon.zip` contains every file of the run I add-on unchanged except `FLOORS.txt` (one line added) and `HASHES.txt`.

## 2. Reference shard 63/64 (fresh machines only; about 1043 seconds on four cores)

```
TAG=ref NOZIP=1 ./run_d5.sh data/d4_lit_f4723_pairfree.txt 2342783 496 4723 1 64 63 63 4 pen=32 directf=8 gamma=589/2 listmode topclose closednodes
grep -E '^(SUMMARY|RULE|CLOSED)' out5/d5_tau2342783_496_f4723_1_g589_2_list_top_ref/shard_63.log
```
must give (the SUMMARY line continues with `leafOmegaChecked=` and `time=`, which differ from run to run):
```
SUMMARY tau=2342783/496 floor=4723/1 shard=63/64 rootsTotal=29752 rootsDone=464 pairRoots=2518602 nodes=15676104 h4evals=15676104 completes=4754482 above=196838 pen=0/0 directCalls=75436 directNodesWithoutPenaltyBound=0 split=3595645/3671081 leafOmega=4754482
RULE top closed=760 byFree: 0:0 1:0 2:754 3:0 4:6 5:0 6:0 7:0 8:0
CLOSED nodes=760 digest=v2:3f7f8283b6c4d928123cc948eeeba1cf97370e93acb26e63d8892b92baec7ad5 nodefile=1
```
This shard records 196,838 leaves in 18,397 orbits: 16,437 above 4686459/992 (the record of run I in this shard: 16,437) and 1,960
below. 18,397 of the 18,397 are in `data/expected_J_2342783_496.txt` with the same exact K_5, 13440 H_5 and omega_5; 0 are new;
none is top-blind; lowest recorded K_5 18742359/3968; recorded orbits: 18397; minimum of omega_5: 27/16 = 1.687500, attained by 10 orbits (K_5 from 4686753/992 to 4686753/992; 13440*H_5: 146580/31).
Kind test of the structure agent on all of them: `KIND TEST PASSED: 18397 partitions: TOP 0, QBAR 600, D 17797, NONE 0`. Reduction of this shard: 39 seconds. Report "reference OK" or the three lines.

## 3. Production and reduction (machine with the shard list LIST of copy C, machine number K)

Before the start write the marker `solvers/runs/started/runJ_copy${C}_m$K.txt` (one line: runner, shard list, "reference
OK" or "reference of run I", start time, available memory in MiB).
```
LIST="<your shards, heaviest first>"; C=<copy>; K=<machine number>; N=d5_tau2342783_496_f4723_1_g589_2_list_top
nohup bash -c "for i in $LIST; do NOZIP=1 ./run_d5.sh data/d4_lit_f4723_pairfree.txt 2342783 496 4723 1 64 \$i \$i 4 pen=32 directf=8 gamma=589/2 listmode topclose closednodes || break; done" > run_J.log 2>&1 &
```
Expected time of a shard: 12 to 81 minutes; the eight longest (50, 55, 57, 28, 47, 48, 46, 36) 83 to 285 minutes (estimates, see above). Report a
shard that is still running after twice its estimated minutes, and in no case before 160 minutes (shard 50: 480 minutes),
with `tail -c 300 run_J.log`, `free -m` and `uptime`; do not stop it. The engine has no checkpoint: a stopped shard starts again from its first root.
When all shards of the machine have their `.done` file:
```
./reduce_leaves.sh $N copy${C}_m$K 2342783 496 $LIST
for i in $LIST; do echo "shard $i$(grep '^SUMMARY' out5/$N/shard_$i.log | grep -o ' above=[0-9]*') $(grep '^RULE top' out5/$N/shard_$i.log | grep -o 'closed=[0-9]*' | head -n 1) $(grep '^SUMMARY' out5/$N/shard_$i.log | grep -o 'time=[0-9.]*')"; done
sha256sum out5/${N}_copy${C}_m$K.zip
```
Last line of the first command: `REDUCTION OK: <n> shards, <L> leaves, orbits: <O> part_sha256 <...>; out5/d5_tau2342783_496_f4723_1_g589_2_list_top_copyC_mK.zip (...)`
(one to four minutes per million leaves). Publish that zip under `solvers/runs/`. ONE final message per machine: the `REDUCTION OK` line, the sha256
of the zip, the per-shard lines (`shard i above=... closed=... time=...`) and the wall time. Keep `shard_*.above` and
`shard_*.closed` on the machine until both copies are accepted.

## 4. Central acceptance (the zips of ALL machines of one copy unzipped flat into DIR1)

```
python3 close_accept_parts.py DIR1 2342783 496 data/expected_J_2342783_496.txt
python3 exceptions_exact.py DIR1/exceptions5.txt > DIR1/exceptions5_exact.txt 2> DIR1/levels.txt      # all recorded orbits, exact values, sorted by K_5; table of the levels in levels.txt
awk 'NR==FNR {if ($0 !~ /^#/) e[$1] = 1; next} !($1 in e)' data/expected_J_2342783_496.txt DIR1/exceptions5_exact.txt > DIR1/new_orbits_exact.txt     # the recorded orbits outside the expected file (empty if the prediction is complete)
python3 exceptions_exact.py DIR1/exceptions5.txt 37484529 7936 > DIR1/above_floor_exact.txt 2> DIR1/levels_above_floor.txt   # the recorded orbits with K_5 > f' = 37484529/7936 (strict): 165809 = QBAR 20163 + D 145635 + E 11
awk '$2 == "37484529/7936"' DIR1/exceptions5_exact.txt                                 # the recorded orbits at K_5 = f' exactly: the two of data/floor_37484529_7936.txt
python3 - DIR1/exceptions5_exact.txt <<'PY'                                            # recorded orbits with tau < K_5 < f' (none expected; exact comparison)
import sys; from fractions import Fraction as F
r = [l.split()[:4] for l in open(sys.argv[1]) if F(l.split()[1]) < F(37484529, 7936)]
print('recorded orbits with 2342783/496 < K_5 < 37484529/7936: %d' % len(r)); [print(' '.join(x)) for x in r[:50]]
PY
cut -d' ' -f1 DIR1/above_floor_exact.txt > DIR1/above_floor_reps.txt                   # bare representatives for the kind test (structure agent's programs): no TOP, no NONE apart from the 11 of kind E
python3 exceptions_exact.py DIR1/exceptions5.txt 4686459 992 2> /dev/null | wc -l      # recorded orbits with K_5 > 4686459/992: 141511 = the record of run I
python3 omega_table.py DIR1/exceptions5.txt 25 16 > DIR1/omega.txt; tail -n 1 DIR1/omega.txt; head -n 1 DIR1/omega.txt      # (Omega 1): minimum of omega_5 over ALL recorded orbits (prediction: 25/16)
python3 check_d5_runs_lowmem.py DIR1 DIR2 ; cmp DIR1/exceptions5.txt DIR2/exceptions5.txt && echo "orbit files identical"     # two copies
```
Expected last line of the first command:
`CLOSURE ACCEPTED: f = 2342783/496: L leaves recorded in 165811 orbits; expected orbits with K_5 > f: 165811; missing 0, new 0: the recorded set equals the expected set`
or `CLOSURE ACCEPTED WITH NEW ORBITS: ... missing 0, new N; ...` (the first 50 new orbits are printed; all of them are in
`new_orbits_exact.txt`: findings, they get the kind test; a new orbit of no kind with K_5 > 37484529/7936 moves the floor
up to its K_5, rule (G), Section 5 of RUNBOOK-v7-G.md: `exceptions_exact.py --fail FAIL`) or `CLOSURE ACCEPTANCE FAILED: ...`
(`MISSING`: an expected orbit was not recorded: error of the run or of the prediction).
The expected file contains the two orbits at K_5 = f' (they are above tau and must be recorded: the run then shows that it
reaches the floor value); the bound uses only `above_floor_exact.txt`. Every comparison is exact: integers in the engine
and in `d5orbits`, fractions in the scripts.
Without the expected file, or before all zips are in: `python3 close_accept_parts.py DIR1 2342783 496` (everything
recorded is "new"; coverage, floor, manifest, merge and top-blindness steps are the same; the kind test on the recorded
representatives is then the decisive check), and `--partial` with or without a file:
`python3 close_accept_parts.py --partial DIR 2342783 496 data/expected_J_2342783_496.txt` ends with
`PARTIAL, NOT AN ACCEPTANCE (n of 64 shards): ... missing M, new N` and leaves the orbits recorded so far in
`DIR/exceptions5.txt`. With `data/expected_I_4686459_992.txt` as the file, "missing 0" says that the record of run I is
contained in the record of run J.
(Omega 1): as in Section 4 of RUNBOOK-v7-I.md; `omega_table.py` on a subset: filter `DIR1/exceptions5.txt` by the first
column of `exceptions_exact.py DIR1/exceptions5.txt NUM DEN` and run it on the filtered file.

## 5. Levels below 4686471/992: predicted, and measured in the pre-checks

Predicted by the structure agent (orbits per level in `data/expected_J_2342783_496.txt`; the rows below are its part below 4686471/992,
the lowest level of run I; above it the levels are those of run I) and recorded in the pre-checks at this tau:
- root 115: 246 leaves in 13 orbits, 0 not in the expected file, 0 with different values, 13 on the levels of the table
- root 51: 925,484 leaves in 7,032 orbits, 0 not in the expected file, 0 with different values, 1,406 on the levels of the table
- reference shard 63/64: 196,838 leaves in 18,397 orbits, 0 not in the expected file, 0 with different values, 1,960 on the levels of the table.

| K_5 | 13440 H_5 | omega_5 | kind | predicted orbits | root 115: orbits (leaves) | root 51: orbits (leaves) | reference shard 63/64: orbits (leaves) |
|---|---|---|---|---|---|---|---|
| 4686459/992 = 4724.253024 | 293265/62 | 41/16 | E | 11 | 11 (226) | - | - |
| 9372801/1984 = 4724.194052 | 146580/31 | 59/32 | QBAR | 806 | - | - | 66 (256) |
| 9372777/1984 = 4724.181956 | 293265/62 | 83/32 | D | 1,584 | - | - | 77 (527) |
| 18745461/3968 = 4724.158518 | 146580/31 | 119/64 | QBAR | 64 | - | - | 8 (64) |
| 2343165/496 = 4724.122984 | 146580/31 | 15/8 | QBAR | 2,676 | - | - | 106 (1,084) |
| 18745179/3968 = 4724.087450 | 146580/31 | 121/64 | QBAR | 288 | - | - | 28 (192) |
| 9372519/1984 = 4724.051915 | 146580/31 | 61/32 | QBAR | 1,621 | - | - | 83 (272) |
| 18744897/3968 = 4724.016381 | 146580/31 | 123/64 | QBAR | 140 | - | - | 16 (128) |
| 4686189/992 = 4723.980847 | 146580/31 | 31/16 | QBAR | 2,507 | - | - | 96 (436) |
| 1209333/256 = 4723.957031 | 586425/124 | 297/128 | D | 2,424 | - | 456 (65,192) | 372 (3,894) |
| 604665/128 = 4723.945312 | 146580/31 | 125/64 | QBAR | 64 | - | - | - |
| 37489041/7936 = 4723.921497 | 586425/124 | 299/128 | D | 1,080 | - | - | 142 (1,495) |
| 9372237/1984 = 4723.909778 | 146580/31 | 63/32 | QBAR | 763 | - | - | - |
| 9372225/1984 = 4723.903730 | 586425/124 | 75/32 | D | 672 | - | 84 (12,792) | 72 (682) |
| 18744333/3968 = 4723.874244 | 146580/31 | 127/64 | QBAR | 64 | - | - | - |
| 37488477/7936 = 4723.850428 | 586425/124 | 303/128 | D | 1,344 | - | 168 (26,460) | 207 (2,203) |
| 146439/31 = 4723.838710 | 146580/31 | 2 | QBAR | 836 | - | - | 2 (56) |
| 37488195/7936 = 4723.814894 | 586425/124 | 305/128 | D | 1,224 | - | 240 (27,172) | 154 (1,499) |
| 18744027/3968 = 4723.797127 | 586425/124 | 153/64 | D | 816 | - | 120 (13,148) | 60 (558) |
| 9371943/1984 = 4723.761593 | 586425/124 | 77/32 | D | 1,344 | - | 168 (26,460) | 130 (1,377) |
| 37487631/7936 = 4723.743826 | 586425/124 | 309/128 | D | 816 | - | - | 117 (1,235) |
| 4685907/992 = 4723.696573 | 146580/31 | 33/16 | QBAR | 214 | - | - | - |
| 2342883/496 = 4723.554435 | 146580/31 | 17/8 | D | 372 | - | - | 12 (80) |
| 2342883/496 = 4723.554435 | 146580/31 | 17/8 | QBAR | 28 | - | - | - |
| 18742899/3968 = 4723.512853 | 586425/124 | 161/64 | D | 1,364 | - | 168 (26,136) | 115 (1,164) |
| 4685625/992 = 4723.412298 | 146580/31 | 35/16 | D | 792 | - | - | 40 (336) |
| 18742359/3968 = 4723.376764 | 146580/31 | 141/64 | D | 384 | - | - | 57 (573) |
| 37484529/7936 = 4723.352949 | 586425/124 | 331/128 | NONE | 2 | 2 (20) | 2 (46) | - |

The 11 orbits of kind E at 4686459/992 come from root 115 (13440 h_4 = 4774); the two orbits at 37484529/7936 are recorded
from root 115 and again from root 51 (13440 h_4 = 4781).

## 6. The floor value is reached: planted tests on the two orbits at K_5 = 37484529/7936 (once, any machine)

`data/floor_37484529_7936.txt`: the two orbits (structure agent) with K_5 = 37484529/7936 exactly (d5orbits-canonical,
13440 H_5 = 586425/124, omega_5 = 331/128, |Stab| = 48, kind NONE).
```
mkdir -p out5/strictJ; A="data/d4_lit_f4723_pairfree.txt"; O="pen=32 directf=8 gamma=589/2 topclose plantjobs=1"
./bin/d5glue $A 2342783 496 4723 1 out5/strictJ/at $O plantfile=data/floor_37484529_7936.txt > out5/strictJ/at.out 2>&1; tail -n 1 out5/strictJ/at.plants
./bin/d5glue $A 2342784 496 4723 1 out5/strictJ/hi $O plantfile=data/floor_37484529_7936.txt > out5/strictJ/hi.out 2>&1; tail -n 1 out5/strictJ/hi.plants
```
(`plantjobs=1`: every planted test is a process of its own with the full index.) Expected: `at` (the tau of the run):
`... reached as a leaf above tau: 2; ... FAILED: 0`; `hi` (tau = 2342784/496 = 37484544/7936, above the two orbits):
`... not above tau and no leaf reported: 2; FAILED: 0`.
Result on the solvers agent's machine: `at`: `PLANTFILE: 2 partitions: every kernel orbit of every image reached as a leaf above tau: 2; every image ended at a node closed by a pattern rule: 0; not above tau and no leaf reported: 0; FAILED: 0`; `hi`: `PLANTFILE: 2 partitions: every kernel orbit of every image reached as a leaf above tau: 0; every image ended at a node closed by a pattern rule: 0; not above tau and no leaf reported: 2; FAILED: 0`. In the production run itself both orbits are recorded from root 115
(pre-check: 246 leaves, 13 orbits = the 11 of kind E and these two).
