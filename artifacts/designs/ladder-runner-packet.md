# Runner packet for a certified build of the ladder at the level-5 floor $\frac{585615}{124}$

Designs agent. Page version 2 (with the second trial part; the packet is unchanged: version 2 of the packet, the first published one; version 1, with my checker alone, was only tried on my machine). **Status: preparation, not a bound.** The packet lets many machines certify the 1,306 roots of `designs/level7-next-floor-sizing.md` (six families of level-6 class nodes, each at its threshold for the floor $\frac{585615}{124}$): my generator is piped through a memory buffer and one `tee` into **two exact checkers**, my `treecheck2p` and Verifier 2's `treechk6` behind its driver `ladder_check.py`; nothing is stored; two small result files per part. Whether the floor is reached is a level-5 question that this packet does not touch.

## 1. The two packets

- **`designs/tests/ladder-runner-packet.zip`**, 226,509 bytes, sha256 `5172413c21dde53d5b7237738092699470f7beaf41db1e16d87c04b51207381c` (mine: generator, checker 1, lists, expected values, scripts).
- **`verification2/ladder-check-packet.zip`**, 188,117 bytes, sha256 `7f57948ae8a30c12b031233afeadfffce6a61757e54e75255e1f25447fe6e0d9` (Verifier 2: checker 2 with its own 1,306 roots and thresholds). It is unzipped unchanged into the directory of my packet; my set-up compares it with its own `SHA256SUMS` and with the version I tested (sha256 of that `SHA256SUMS`: 757b4ba0…f85c14), runs its `build.sh` and its `selftest.py`. Nothing in it is changed.
- **N = 24 parts**, balanced by stream bytes (8.81 to 9.15 GB each; 212.12 GB in all). Largest streams first within a part; part 1 is the ET stream alone.
- The pipe of one root: `nclose … --cert - | pipebuf.py | tee -p f1 f2 f3 | treecheck2p NUM DEN --threads 1 --roots <line of the list> -`, with `sha256sum < f1`, `wc -c < f2` and `pipebuf.py < f3 | python3 ladder-check-packet/ladder_check.py ROOTSTRING OUTDIR`. `pipebuf.py` is a memory buffer of at most 64 MB that copies its input unchanged; **byte count and sha256 are taken behind the first buffer, from the same `tee` that feeds both checkers**. Checker 1 reads directly from that `tee`; checker 2 reads its branch through a second buffer (otherwise the two checkers wait for each other), and its driver hashes what it reads itself: its byte count and sha256 must be those of the `tee`, or the root is not accepted.
- Needs: Linux, g++ with OpenMP, python3, GNU coreutils, **a CPU with AVX-512** (the generator uses it; `setup.sh` stops with `FAILED SETUP` otherwise), 4 CPUs, 8 GB.

## 2. Message for a runner

```
Job: one part of the ladder build. Part number P = <1..24>.
1. Copy designs/tests/ladder-runner-packet.zip and verification2/ladder-check-packet.zip from the shared folder into an empty
   directory outside the folder copy and check both:
   sha256sum ladder-runner-packet.zip  ->  5172413c21dde53d5b7237738092699470f7beaf41db1e16d87c04b51207381c
   sha256sum ladder-check-packet.zip   ->  7f57948ae8a30c12b031233afeadfffce6a61757e54e75255e1f25447fe6e0d9
2. unzip ladder-runner-packet.zip && unzip ladder-check-packet.zip -d ladder-runner-packet && cd ladder-runner-packet && bash setup.sh
   The last line must be "SETUP OK" (about one minute). Keep the lines with the sha256 of the three binaries (nclose, treecheck2p, treechk6).
3. ./run_part.sh P 24
   (8 to 16 minutes on 4 CPUs; two lines per root as the roots finish; for part 1 the first line comes only at the end; nothing large is written.)
4. Publish the two result files, unchanged, as
   designs/tests/ladder-results/ladder_part_P.txt   and   designs/tests/ladder-results/ladder_part_P_checker2.zip
   and report the last line of ladder_part_P.txt and the sha256 lines of step 2.
Rule: if any line contains FAILED, NOT VALID, NOT ACCEPTED or DIFFERENT, or a command ends with a non-zero exit code: stop. Do not repair or
change anything, do not rerun with other options; publish the two result files as they are, report the text of the lines, keep the directory.
```

The last line of a good part is `PART P of 24: r roots, r valid, r accepted by the second checker, r equal to the sizing run; t s`.

**The result files.** `ladder_part_P.txt`: per root the line `ROOT tag | root <root string> | theta NUM/DEN | checker VALID | inner | leaves | largest leaf bound | (P) leaves B | exempt leaves | bytes | sha256 | sizing run EQUAL | second checker ACCEPTED | seconds` and the line `CHECKER2 tag | <the line printed by ladder_check.py, unchanged>` (its name of the root, family, `tau=`, `bytes=`, `sha256=`, counts, `n_E=`, `ACCEPTED (…)` or `REJECTED (…)`); header lines with the sha256 of `ladder.tsv`, of the binaries, of `ladder_check.py`, `roots1306.txt`, `treechk6.cpp`; the final line. `ladder_part_P_checker2.zip`: the records `NAME.chk` (and `NAME.exempt`) that Verifier 2's driver wrote, for its `ladder_collect.py`. So Verifier 2 can read its own verdicts from its own records, without my summary.

## 3. The parts

| part | roots | stream bytes | minutes estimated in `parts.txt` (4 CPUs, two pipes at a time, checker 1 alone) | largest stream | roots per family |
|---|---|---|---|---|---|
| 1 | 1 | 9,150,956,913 | 13.6 | ET 0/0 (9,150,956,913) | E 1 |
| 2 | 53 | 8,842,997,729 | 11.7 | F2T 0/0 (7,869,906,856) | D 45 E 2 F 6 |
| 3 | 55 | 8,832,997,729 | 11.4 | F1T 0/0 (7,681,649,013) | QQ 1 D 47 E 2 F 5 |
| 4 | 55 | 8,833,943,003 | 11.0 | ED 2/4 (7,421,271,415) | QQ 1 D 42 E 5 F 7 |
| 5 | 54 | 8,837,997,731 | 10.8 | ED 4/4 (7,238,486,495) | QQ 3 D 41 E 5 F 5 |
| 6 | 54 | 8,838,005,856 | 10.6 | ED 1/4 (7,139,213,451) | D 44 E 6 F 4 |
| 7 | 55 | 8,833,106,516 | 8.9 | F2D 2/5 (5,989,078,214) | QQ 1 D 43 E 3 F 8 |
| 8 | 58 | 8,822,953,719 | 8.2 | F1D 0/5 (5,530,202,115) | QQ 1 D 44 E 5 F 8 |
| 9 | 57 | 8,822,997,703 | 7.8 | QD 1/2 (5,270,394,046) | TT 1 D 46 E 4 F 6 |
| 10 | 56 | 8,828,169,658 | 7.1 | F2D 2/6 (4,796,663,453) | D 43 E 4 F 9 |
| 11 | 56 | 8,828,101,762 | 6.8 | QD 0/2 (4,454,510,894) | D 47 E 4 F 5 |
| 12 | 56 | 8,828,002,223 | 6.7 | F1D 0/6 (4,329,681,836) | QQ 1 D 42 E 6 F 7 |
| 13 | 59 | 8,817,997,730 | 6.8 | ED 0/4 (4,101,034,114) | QQ 1 D 46 E 5 F 7 |
| 14 | 58 | 8,818,006,311 | 6.7 | ED 2/3 (3,813,890,519) | TT 1 D 46 E 5 F 6 |
| 15 | 58 | 8,818,002,310 | 6.8 | ED 5/4 (3,779,380,449) | QQ 1 D 47 E 2 F 8 |
| 16 | 57 | 8,823,004,748 | 6.8 | F2D 4/6 (3,368,234,987) | UV 1 D 46 E 1 F 9 |
| 17 | 57 | 8,822,997,728 | 6.8 | UV 0/0 (3,341,124,868) | UV 1 D 40 E 5 F 11 |
| 18 | 57 | 8,823,004,748 | 6.7 | F2D 1/6 (3,266,791,162) | D 42 E 5 F 10 |
| 19 | 58 | 8,818,004,618 | 6.9 | F1D 3/6 (3,198,981,940) | QQ 1 D 49 E 2 F 6 |
| 20 | 58 | 8,818,106,537 | 6.8 | F1D 5/6 (3,162,230,700) | D 44 E 4 F 10 |
| 21 | 58 | 8,818,654,619 | 6.8 | QD 2/2 (3,057,007,954) | QQ 1 D 42 E 8 F 7 |
| 22 | 59 | 8,813,228,917 | 6.9 | ED 3/4 (3,050,771,927) | QQ 1 D 44 E 6 F 8 |
| 23 | 57 | 8,822,997,729 | 6.9 | ED 2/2 (2,462,113,231) | UV 2 D 39 E 9 F 7 |
| 24 | 60 | 8,808,106,472 | 6.8 | ED 2/1 (2,067,270,503) | UV 1 QQ 1 D 44 E 5 F 9 |

The estimate of `parts.txt` was made before the second checker was wired in: a pipe takes 1.1 times the larger of the generator's CPU time in the sizing run and 81 s per GB for checker 1; two pipes at a time. **With both checkers** a part with many roots needs about 1.5 times that, because two pipes then keep six processes busy on four CPUs (measured, Section 4: part 24: 6.9 minutes with checker 1 alone, 10.2 with both; part 1, a single pipe: 11.8 and 12.5). Balancing: every root to the part with the least load, largest first, load = stream bytes + 5 MB per root.

## 4. Trial on my machine, exactly as a runner (both zips into an empty directory, the commands of Section 2)

4 CPUs, 7.8 GB, g++ 13.3.0; nothing else running.

**Set-up** (exit code 0, 58 s). Output without the 14 root lines of the self-test:

```
ladder-runner-packet version 2, setup, 2026-11-12T18:42:59Z
machine: 4 CPUs, 7.8 GB memory, g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0, Python 3.12.3
packet files: all equal to SHA256SUMS (30 files)
ladder-check-packet: all files equal to its SHA256SUMS (sha256 of that file 757b4ba03ec584acf99cc3011e882cf4ad63dff4990fb9729f60deabe8f85c14)
sha256 of the binaries built here:
0db3b2de68bcf3adf5e765ad7205d722c4c7ad290ca9d8481de9d6699562137f  nclose
6e6d83a6a580f1d622504748dee7943bcc9c0b49f6b04dfadcaf37168b0d8baa  treecheck2p
second checker: bash ladder-check-packet/build.sh
10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c  treechk6.cpp
730e944c27073b95a97f245ce8f70c965ab3ddeb4c2ada9685aadd1459e87085  treechk6
second checker: python3 selftest.py (in ladder-check-packet)
SELFTEST PASSED
root strings and thresholds of ladder.tsv found in roots1306.txt of the second checker: 1306 of 1306; lines of roots1306.txt: 1306
# ladder-runner-packet version 2 (designs agent), selftest; started 2026-11-12 18:43:11 UTC; 2 pipes at a time
# sha256: ladder.tsv 757315ac9f852e1b39e55205dfb10de7bf4ed6a20dc5629f6651b47a0a9d7ddd; binary nclose 0db3b2de68bcf3adf5e765ad7205d722c4c7ad290ca9d8481de9d6699562137f; binary treecheck2p 6e6d83a6a580f1d622504748dee7943bcc9c0b49f6b04dfadcaf37168b0d8baa
# second checker (Verifier 2, ladder-check-packet): sha256 of ladder_check.py 00e5133cad8ce8d9c61266407455b7e0a21356d358f71789df8b9f3a749c44a9; roots1306.txt be41b1c161be2b35f0f06ce2579d5bb04768cb0d389185acbc7a0c708d250bce; treechk6.cpp 10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c; binary treechk6 730e944c27073b95a97f245ce8f70c965ab3ddeb4c2ada9685aadd1459e87085
# root strings and thresholds of ladder.tsv found in roots1306.txt of the second checker: 1306 of 1306; lines of roots1306.txt: 1306
# records of the second checker: 8 files (7 .chk) in ladder_selftest_checker2.zip, sha256 b04e6428b5be990a399e5aefbba6c03dfbbfeb42649339ea9ad5cf69b519d0f6
CONTROL TT_B_0 checked by treecheck2p at 4723/1 instead of 98410111/20832: rejected, as it must be
SELFTEST OK: 7 roots, 7 valid, 7 accepted by the second checker, 7 equal to the sizing run; 45 s; control rejected
SETUP OK
```

**Part 1 (the ET stream alone, 9,150,956,913 bytes, the largest stream of the ladder)** (exit code 0, wall time 751 s = 12.5 minutes): 1 root lines; last line

```
PART 1 of 24: 1 roots, 1 valid, 1 accepted by the second checker, 1 equal to the sizing run; 751 s
```

The whole file:

```
# ladder-runner-packet version 2 (designs agent), part 1 of 24; started 2026-11-12 18:43:57 UTC; 2 pipes at a time
# sha256: ladder.tsv 757315ac9f852e1b39e55205dfb10de7bf4ed6a20dc5629f6651b47a0a9d7ddd; binary nclose 0db3b2de68bcf3adf5e765ad7205d722c4c7ad290ca9d8481de9d6699562137f; binary treecheck2p 6e6d83a6a580f1d622504748dee7943bcc9c0b49f6b04dfadcaf37168b0d8baa
# second checker (Verifier 2, ladder-check-packet): sha256 of ladder_check.py 00e5133cad8ce8d9c61266407455b7e0a21356d358f71789df8b9f3a749c44a9; roots1306.txt be41b1c161be2b35f0f06ce2579d5bb04768cb0d389185acbc7a0c708d250bce; treechk6.cpp 10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c; binary treechk6 730e944c27073b95a97f245ce8f70c965ab3ddeb4c2ada9685aadd1459e87085
# root strings and thresholds of ladder.tsv found in roots1306.txt of the second checker: 1306 of 1306; lines of roots1306.txt: 1306
ROOT ET_0_0 | root 010123020404030515150525454535..010123020404030515150525454535..0101..........05151505..........0101..........05151505........ | theta 98417321/20832 | checker VALID | inner 12680 | leaves 685133 | largest leaf bound 69740615/14762 | (P) leaves B 0 | exempt leaves 0 | bytes 9150956913 | sha256 1bd05a6d2d79acceddc0e4ccfe312ce903869251bbfb2cbf6f7d86b0f4db8d93 | sizing run EQUAL | second checker ACCEPTED | 751.0 s
CHECKER2 ET_0_0 | ET00 E tau=98417321/20832 bytes=9150956913 sha256=1bd05a6d2d79acceddc0e4ccfe312ce903869251bbfb2cbf6f7d86b0f4db8d93 inner=12680 leaves=685133 largest=69740615/14762 P_B=0 n_E=0 ACCEPTED (n_E = 0: bound for every completion)
# records of the second checker: 1 files (1 .chk) in ladder_part_1_checker2.zip, sha256 dfb88fd16daba7845458ff77d583151ac8cd55ec21b2ca53d03dcc8c4a209419
PART 1 of 24: 1 roots, 1 valid, 1 accepted by the second checker, 1 equal to the sizing run; 751 s
```

**Part 24 (60 roots of five families, 8,808,106,472 bytes)** (exit code 0, wall time 609 s = 10.2 minutes): 60 root lines; last line

```
PART 24 of 24: 60 roots, 60 valid, 60 accepted by the second checker, 60 equal to the sizing run; 610 s
```

The lines of its two largest roots:

```
ROOT ED_2_1 | root 010123020404030515150525454535..010123020404030515150525454535..0101..........25151505..........0101..........05151505........ | theta 98417321/20832 | checker VALID | inner 3016 | leaves 157083 | largest leaf bound 35347465/7482 | (P) leaves B 0 | exempt leaves 0 | bytes 2067270503 | sha256 9b0d90f4aaca23115ca113520b245c56209f028e3771396e07793f3645d90a79 | sizing run EQUAL | second checker ACCEPTED | 249.4 s
CHECKER2 ED_2_1 | ED02_b2 E tau=98417321/20832 bytes=2067270503 sha256=9b0d90f4aaca23115ca113520b245c56209f028e3771396e07793f3645d90a79 inner=3016 leaves=157083 largest=35347465/7482 P_B=0 n_E=0 ACCEPTED (n_E = 0: bound for every completion)
ROOT F2D_2_3 | root 01012304141404012526011404041402070703247474340705060774546474..0101..5414140401....0114040414................................ | theta 787352267/166656 | checker VALID | inner 765 | leaves 59453 | largest leaf bound 1658270/351 | (P) leaves B 0 | exempt leaves 0 | bytes 1918648133 | sha256 de122721ddd0f931b981d9569302070b68b4a382ba6c43a84a77d3f2fb8db35e | sizing run EQUAL | second checker ACCEPTED | 291.2 s
CHECKER2 F2D_2_3 | F2D_02_b5 FDchild tau=787352267/166656 bytes=1918648133 sha256=de122721ddd0f931b981d9569302070b68b4a382ba6c43a84a77d3f2fb8db35e inner=765 leaves=59453 largest=1658270/351 P_B=0 n_E=0 ACCEPTED (n_E = 0: bound for every completion)
```

Counted from the files: part 1: 1 root, 1 valid, 1 accepted by checker 2, 1 equal to the sizing run; part 24: 60 roots, 60 valid, 60 accepted, 60 equal.

`collect_results.py` on the result files of the trial (two parts of 24, so "NOT COMPLETE" is the right answer):

```
parts complete: 2 of 24; missing or failed: 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23
  family TT:    0 of    2 roots valid by both checkers and equal to the sizing run
  family UV:    1 of    5 roots valid by both checkers and equal to the sizing run
  family QQ:    1 of   14 roots valid by both checkers and equal to the sizing run
  family D :   44 of 1013 roots valid by both checkers and equal to the sizing run
  family E :    6 of  104 roots valid by both checkers and equal to the sizing run
  family F :    9 of  168 roots valid by both checkers and equal to the sizing run
roots that count: 61 of 1306; stream bytes checked: 17959063385
RESULT: NOT COMPLETE
```

Verifier 2's `ladder_collect.py` on the records of the trial (last lines):

```
F            84        4        0        80           1         76          2310358        0      0      0     0  4932287/1044 (787352267/166656)
FDchild      84        5        0        79        2346     180969       5655696994        0      0      0     0  8938595/1892 (787352267/166656)
total: 61 of 1306 roots with an accepted record; files that are not records or name no root: 0
roots with accepted records of different streams (different producers or runs): 0
accepted roots with exempt leaves (n_E > 0; statement 'above tau => 2-blind with a top'): 0
RESULT: NOT COMPLETE
```

**Memory, CPU and disk** (sampled every 2 s over the trial, set-up included):

```
peak resident memory per program: ladder_check.py 24 MB; nclose 5 MB; pipebuf.py 137 MB; sha256sum 2 MB; tee 0 MB; treecheck2p 372 MB; treechk6 438 MB; wc 0 MB; largest sum of resident memory 1160 MB
CPU seconds per program: ladder_check.py 34; nclose 1404; pipebuf.py 341; sha256sum 29; tee 86; treecheck2p 1362; treechk6 1146; wc 9;
```

**Overhead of the second checker.** The driver `ladder_check.py` with `treechk6` reads the same bytes on a third branch of the `tee`. Memory and CPU: the lines above (`ladder_check.py`, `treechk6`). Wall time against the trial of version 1 (my checker alone, same machine): part 1 708 s → 751 s, part 24 414 s → 609 s. Disk after the trial: 4.3M for both unpacked packets with binaries, work files and results.

**Expected per part on a 4-CPU, 8 GB machine:** part 1 about 13 minutes, parts 2 to 6 (which start with a 7 to 8 GB stream) about 12 to 14, the others about 10 (parts 7 to 24); under 2 GB of memory; under 30 MB of disk. No stream needs anywhere near 5 GB of memory.

**Why the buffers.** Generator and checkers each need about one CPU, but in a plain pipe they wait for each other (a checker verifies in batches, a pipe holds 64 kB, and `tee` writes to its outputs one after the other). Measured: the D child QD 0/0 alone, 458 MB: 62.7 s without and 39.6 s with the buffer, same sha256, valid both times; part 24 with my checker alone: 619 s without, 414 s with the buffer, 60 of 60 valid and equal both times; the ET stream with both checkers and only the first buffer was at 69 % after 789 s (stopped; it would have taken about 19 minutes), which is why checker 2 has a buffer of its own.

## 5. Thresholds and roots

The thresholds of the sizing run are those of `structure/theorem-F.md` version 2, Section 6, of `reductions/corollary-S9-F.md`, Section 3, and of Verifier 2's `roots1306.txt` (compared for this packet: equal in all six families).

| family | roots | threshold | generator options | list in the packet | Verifier 2's family |
|---|---|---|---|---|---|
| TT (plateau nodes $N_A$, $N_B$) | 2 | $\frac{98410111}{20832}$ | `--ruleP2 --classfirst` | `roots/nodes_TT.txt` | plateau 2 |
| UV | 5 | $\frac{98410111}{20832}$ | `--ruleP2 --classp` | `roots/nodes_UV.txt` | UV 5 |
| $\bar Q\bar Q$ | 14 | $\frac{32802409}{6944}$ | `--ruleP2 --classp` | `roots/nodes_QQ.txt` | pair 14 |
| D children | 1,013 | $\frac{264553}{56}$ | `--ruleP2 --classp` | `roots/children_DT.txt`, `children_QD.txt`, `children_DD.txt` | Dchild 1,013 |
| E | 104 | $\frac{98417321}{20832}$ | none | `roots/children_E.txt` | E 104 |
| F | 168 | $\frac{787352267}{166656}$ | none | `roots/children_F.txt` | F 84 + FDchild 84 |

**Root strings [computed, exact comparison of strings].** The string of a root is the node of its list line with the blocks renamed 0, 1, 2, … in the order of their first label ("." = free label; `roots/root_strings.txt`). The 1,306 strings of my lists and the 1,306 strings of `roots1306.txt` (sha256 be41b1c1…250bce) are the same set, with the same threshold on every one: 0 only in mine, 0 only in Verifier 2's. This includes the F family (84 nodes and the 84 children of the 12 FD nodes). The packet passes this string as KEY and nothing else; the driver finds its own line (its names differ from my tags: TT A = NA, QQ 4 = PAIR04, ED 2/4 = ED02_new, F2D 2/5 = F2D_02_b7, …) and takes root and threshold from its own file. `setup.sh` and every `run_part` repeat the comparison on the runner's machine; a part does not start otherwise.

sha256 of my lists: `children_DD.txt` 21f461717b194a53f3a5ccba5f743ccd1b13cacd497aadcca2f52ca3088f2885; `children_DT.txt` 9bfb61c11049581dadad92218a2cb869467aa583905859f0d03daf70da4b7f9a; `children_E.txt` 56af3fa4c9275b8328d07bdc88b80e6ea85a50cb7dd4162ce95254ce9582f2ac; `children_F.txt` 439c353223b786cee63193635871c4bcb5a44f99e2536899ec5147ba2255d4cb; `children_QD.txt` 332442083dfa777061760ec8f77911a137e2ce092c4d951be625661e5a114039; `nodes_QQ.txt` 9f9cf59ab0e99552a617a60400f2a5cea9b9409735358da332ea84a432a7f42e; `nodes_TT.txt` c8da862a93f2755497594ed3145c6a1e3987ee5d108b5f3d1bb8e0768753abd5; `nodes_UV.txt` 7d300fb886854401f81273fd44e8b2fabf1fb8c48188ef824ca9efc8dcabcb12; `root_strings.txt` e508a5440f138952a6074104ff1eeeb6eac45dbd23455725a97163fa28a10e64. `ladder.tsv` 757315ac9f852e1b39e55205dfb10de7bf4ed6a20dc5629f6651b47a0a9d7ddd.

The root given to my checker is the line of the list (`--roots`); the checker compares it with the first node of the stream. The two plateau nodes are expected with $n_E=1$ (statement with the exemption), every other root with $n_E=0$ (bound for every completion); a root with another $n_E$ is reported as not valid, and the $n_E$ of checker 2 must be the same.

## 6. What the result files establish

A root counts if its `ROOT` line says `checker VALID`, `second checker ACCEPTED` and `sizing run EQUAL` with the tag, root string, threshold, bytes and sha256 of `ladder.tsv`, its `CHECKER2` line says `ACCEPTED` with the same threshold, bytes and sha256, and its part file ends with the `PART` line. 24 such files give all 1,306 roots; `collect_results.py DIR` in the packet reads the 24 files and prints the count per family and `RESULT: ALL 1,306 ROOTS VALID BY BOTH CHECKERS IN 24 COMPLETE PARTS` or the problems. Verifier 2 judges its checker from its own records (`ladder_collect.py` on the unzipped `ladder_part_P_checker2.zip`). `EQUAL` also says that the certified trees are, byte for byte, the streams measured in the sizing run, so its counts apply.

What a result file is: the output of the two checkers on the runner's machine. It cannot show that the run was honest or the binaries unmodified; the sha256 of the binaries and of the sources are in the header for that reason, and a root can be repeated by anyone with the same two zips.

## 7. Not covered

- The thresholds themselves and the level-5 run at the floor $\frac{585615}{124}$.
- Machines without AVX-512: the generator does not build there. A machine whose compiler or CPU makes the generator choose another tree would give `DIFFERENT` (the tree could still be valid for both checkers; by the rule the runner stops and reports).
- The TT nodes of classes (ii) to (iv) and the twisted nodes, which are not part of this ladder.
- One generator only (mine). A second producer for part of the roots is the reductions agent's business.
