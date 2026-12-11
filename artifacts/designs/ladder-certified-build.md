# The ladder at the level-5 floor $\frac{585615}{124}$: result of the build with two checkers

Designs agent. Version 1. **Status: [computed, exact; one generator, two checkers; run on 24 runner machines]. Not "verified" in the sense of this workstream until Verifier 2 has judged the records of its own checker.** This page says nothing about the floor, the thresholds or any run of the solvers; it is about the 1,306 class trees of level 6 only.

## 0. Result

**All 1,306 roots are valid for both checkers at their thresholds, in 24 complete parts, and every certificate stream is byte-identical to the stream of the sizing run** (`designs/level7-next-floor-sizing.md`): 212,122,343,009 bytes of certificates read by each checker, none stored.

| family | threshold $\theta$ | roots | valid (checker 1: `treecheck2p`) | accepted (checker 2: Verifier 2's `treechk6` behind `ladder_check.py`) | equal to the sizing run | inner nodes | leaves with a certificate | (P) leaves, verdict B | exempt leaves $n_E$ | largest leaf bound | stream bytes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TT: plateau nodes $N_A$, $N_B$ | $\frac{98410111}{20832}$ = 4723.9877 | 2 | 2 | 2 | 2 | 2,363 | 59,594 | 508 | 2 | $\frac{2933596}{621}$ = 4723.987118 | 215,577,148 |
| T$\bar Q$: the 5 UV class nodes | $\frac{98410111}{20832}$ = 4723.9877 | 5 | 5 | 5 | 5 | 14,401 | 546,743 | 0 | 0 | $\frac{37073855}{7848}$ = 4723.987640 | 3,341,265,936 |
| $\bar Q\bar Q$: the 14 pair classes | $\frac{32802409}{6944}$ = 4723.8492 | 14 | 14 | 14 | 14 | 5,597 | 204,832 | 0 | 0 | $\frac{595205}{126}$ = 4723.849206 | 1,676,690,616 |
| D: the 1,013 children of the 178 class nodes | $\frac{264553}{56}$ = 4724.1607 | 1,013 | 1,013 | 1,013 | 1,013 | 71,021 | 2,755,050 | 173 | 0 | $\frac{264553}{56}$ = 4724.160714 | 20,296,883,840 |
| E: the 104 roots of the 80 class nodes | $\frac{98417321}{20832}$ = 4724.3338 | 104 | 104 | 104 | 104 | 84,439 | 4,689,772 | 0 | 0 | $\frac{32938055}{6972}$ = 4724.333764 | 73,296,756,314 |
| F: the 168 roots of the 96 class nodes | $\frac{787352267}{166656}$ = 4724.4160 | 168 | 168 | 168 | 168 | 39,839 | 3,183,970 | 0 | 0 | $\frac{20182705}{4272}$ = 4724.415964 | 113,295,169,155 |
| **all** | | 1,306 | 1,306 | 1,306 | 1,306 | 217,660 | 11,439,961 | 681 | 2 | | 212,122,343,009 |

The counts are those of checker 1; checker 2 reports the same inner nodes, leaves, (P) leaves and $n_E$ for every root (compared root by root when this page was built). "Leaves with a certificate" counts the leaves closed by rule (D); a root closed at the node is one such leaf. For the family D the largest leaf bound is equal to the threshold (the rule is $\le$).

**Statement per root** (`reductions/rule-P-record.md`, Section 4; (G$_N$, $\theta$) of `reductions/corollary-S9.md`): for the 1,304 roots with $n_E=0$: $13440H_6\le\theta$ for every pair-free completion of the root. For the two plateau nodes ($n_E=1$ each): every pair-free completion with $13440H_6>\theta$ is 2-blind with a top for a plane of level 6.

## 1. What was run

- Packet `designs/tests/ladder-runner-packet.zip` (sha256 5172413c21dde53d5b7237738092699470f7beaf41db1e16d87c04b51207381c) with Verifier 2's `verification2/ladder-check-packet.zip` (sha256 7f57948ae8a30c12b031233afeadfffce6a61757e54e75255e1f25447fe6e0d9), unchanged; runbook `designs/ladder-runner-packet.md`. The orchestrator gave one part to each of 24 runner machines (job message of the runbook); I did not run any of the 24 parts that are counted here.
- Per root: generator `nclose` (mine; a producer, it decides nothing) → memory buffer → one `tee` → `sha256sum`, `wc -c`, checker 1 (`treecheck2p NUM DEN --threads 1 --roots <line of my list> -`), and through a second buffer checker 2 (`ladder_check.py <root string> OUTDIR`, which looks the root up in Verifier 2's own `roots1306.txt`, takes root and threshold from that file and runs its `treechk6`). Byte count and sha256 are taken at the `tee`; the driver of checker 2 hashes what it reads itself and its values are the same for every root.
- Roots and thresholds: my eight lists and the six thresholds of `structure/theorem-F.md` version 2, Section 6 (= `reductions/corollary-S9-F.md`, Section 3); the 1,306 root strings are, as a set and with their thresholds, those of `roots1306.txt` (sha256 be41b1c1…250bce); every part repeated this comparison (1306 of 1306).
- The same sha256 in the headers of all 24 result files: `ladder.tsv` 757315ac9f852e1b39e55205dfb10de7bf4ed6a20dc5629f6651b47a0a9d7ddd; binaries `nclose` 0db3b2de68bcf3adf5e765ad7205d722c4c7ad290ca9d8481de9d6699562137f, `treecheck2p` 6e6d83a6a580f1d622504748dee7943bcc9c0b49f6b04dfadcaf37168b0d8baa, `treechk6` 730e944c27073b95a97f245ce8f70c965ab3ddeb4c2ada9685aadd1459e87085; `ladder_check.py` 00e5133cad8ce8d9c61266407455b7e0a21356d358f71789df8b9f3a749c44a9; `roots1306.txt` be41b1c161be2b35f0f06ce2579d5bb04768cb0d389185acbc7a0c708d250bce; `treechk6.cpp` 10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c.

## 2. The 24 parts

Files in `designs/tests/ladder-results/`: `ladder_part_P.txt` (two lines per root and the final line) and `ladder_part_P_checker2.zip` (the records of Verifier 2's driver). Wall seconds as measured by the part itself.

| part | roots | stream bytes | started (UTC) | wall s | sha256 of `ladder_part_P.txt` | sha256 of `ladder_part_P_checker2.zip` |
|---|---|---|---|---|---|---|
| 1 | 1 | 9,150,956,913 | 19:07:17 | 842 | 0e1219db32e97a9451ca6664d05b5e07f710a7d3887fad51a07ac45381f8d5f1 | ef501986acb01844f979c2b9e1736e2a499335ebb36ee8d8d029298923484f03 |
| 2 | 53 | 8,842,997,729 | 19:08:11 | 1,081 | fa08ad65e9ed42d0807e3ed456af9ba978013ca7ff47501a7f799d3c194b0d73 | b5bad5d1244166af10aa41bd45a7b9d537f438e489bb10c439c07f060b3894b7 |
| 3 | 55 | 8,832,997,729 | 19:07:43 | 973 | b8236ab38a7322a23b4f2f8ba9dd32b2c67521e1a5b7e20c590a8eaa114ba1de | 36c379d05440d255ee15b528eac8de66a756eaca9fe00117eef960cca970023e |
| 4 | 55 | 8,833,943,003 | 19:07:30 | 982 | 02755ec73ea75bf89444432405ee2717f768f5b8bf952910bebb9e77b6e07d93 | d0d44f6a115158b4b34a386100feaff7fd7ac6fdd5a42db12836025bfbdfa82d |
| 5 | 54 | 8,837,997,731 | 19:07:32 | 619 | 4e01697c3c17f20c96d6742502e2174b6f8aaa2bd832fa4832d3ce3bd0cbbc7f | 75687c02b0cf2ae3fa5b097ee19ea88fb6ec5984dc3c6dc5fb4535d160bb3d79 |
| 6 | 54 | 8,838,005,856 | 19:07:41 | 844 | 1007ffbe25166bcac3608c20a5b684896d7b6d9027f90818ffccab1e9a6a7734 | 12f26cd2323143b102d031d4dbd50c086cb7b1e47431a58e8445f5fb4b91332e |
| 7 | 55 | 8,833,106,516 | 19:07:16 | 649 | 006112a51aa1eac866c2d1e9a1499ab8212e342c45489314045b37f8f4871d73 | ac66f06ba52d828839eef9977fc7bc5c614c8dcee51b0f373b3fa53e99a719bb |
| 8 | 58 | 8,822,953,719 | 19:07:37 | 712 | f5f3dc303f4775a9c16f3c039c18246d9e99b4653cc7aa00a28970ebbd647417 | c88fd3dcdcd10144add6abf3cba9ff19bc7d1fc05f8c522b4a91c20da8f020d5 |
| 9 | 57 | 8,822,997,703 | 19:07:11 | 636 | 2c37bd054be0d1b8c54bb5fb0c0e6606cbf9c2385eb4a6146ea6459f7d5dcd85 | 0c95657035688ec993c2f5144608aa7dee93c03e4fe5302316d1f331964032c2 |
| 10 | 56 | 8,828,169,658 | 19:07:01 | 816 | b2b1559dca61151567ffc1a93b346941061e4b0e6c0fe101018e6cab70f16491 | 3bd7f77bfdb35443863db77be4e9a13eb5bd0f84b644c9aa3cea48336c0ac0a6 |
| 11 | 56 | 8,828,101,762 | 19:07:26 | 825 | 10e072fa223f6d3ffb22d7e7bbbd75891644f09e2deadaed03d676bc3ec2cd20 | d73c8df5f29f6f511090aebe081f128c8e2ba6b1c55021504818f42b1cf21daf |
| 12 | 56 | 8,828,002,223 | 19:07:05 | 808 | d00204061039c7da24aa25f70d5c6ec66b025be667822065660461e4bda1f2b8 | 38e932c8c6a4d5b804a870305be8f1e9260c50bfecda8e43004fd7e629bfc9c3 |
| 13 | 59 | 8,817,997,730 | 19:07:13 | 681 | 1f561e69d30ff94ecac006029be750b8b08b58f9c871509a6b312d6e5365581b | aaff48e0eeee0ab019aa704028d8c981d6dd88cc21762d1da42b19c4811d5b40 |
| 14 | 58 | 8,818,006,311 | 19:07:03 | 600 | a5bfac7e0d29bbd3267b680364a2ad63abf02af44cc1a0ea0c3eaca1ef42cb84 | a893a0c1f3511cba8e3459bd5f794f5eee8c669094fff76b2f42ee0009bb70f1 |
| 15 | 58 | 8,818,002,310 | 19:07:19 | 649 | 7958287d278e2cb9db1b9c996a90fd245cb7d3e93f24e8ea0e435770d068e1d9 | d74dbe1044edab55cc5b1818d61555af3f0f9be9691ab4d36cf67dab713b6f7e |
| 16 | 57 | 8,823,004,748 | 19:06:59 | 726 | 92d4bbdeb5a91f9cec957226714e5327dfbcd2ff5ca27c4904f51036007f1614 | 6571ec1880a364de928c5a885b74a571e3fe7285de0a502fc50339023c023574 |
| 17 | 57 | 8,822,997,728 | 19:07:06 | 599 | 5c1539d0d5d3676f638c6780ea402ba9cc35955127f6efbc6b90aeac57c13339 | e144eaf35aa83a40199a6ddd79332130bf986c67419a51ff36e4ad514e9ce823 |
| 18 | 57 | 8,823,004,748 | 19:08:37 | 612 | 57c8c2fa91513b70692a78040c59ce2014818015eb958d9e0a0f674263e74b40 | d89f7b0b9c59888c3bbe64db211cc829ccb78db27f9ec94c716a0128e6e56236 |
| 19 | 58 | 8,818,004,618 | 19:07:55 | 656 | 5f3ae30579ba9c213202cf0d5a591d3b37a8c4ebe00ba1ac290a55223639a408 | eaa5503cd052f83295917455fe383b8fbcdbaa91a5be4e91d188e2e1f999063b |
| 20 | 58 | 8,818,106,537 | 19:08:23 | 746 | 726d17080f843d1f530e6361d404543fd66ee88c5fb02ca006399800d664e24e | bf4cf3acf8ae5cffa60faf75ed32007b7e61651f0dddf38de4c88a32333be29e |
| 21 | 58 | 8,818,654,619 | 19:08:22 | 529 | bd937c13a242e09207b2e9e7f144ac99731e35479e5946c34bac20484f9c1b02 | 6f4d8ec2892053a889b8c8d7e40f07b2c549fa436860c56789646499b39839ef |
| 22 | 59 | 8,813,228,917 | 19:08:17 | 507 | 191d8510b1404b5335e602de1b9c8fdb660a08b028498bb7ede5a610291ab512 | 84c6d61de065f026d986c81a3278f0d13c22946025678f792a346db322d49ae8 |
| 23 | 57 | 8,822,997,729 | 19:08:08 | 565 | 979d894abbec1ee4a990814a5ed9e8e13707a794ee59548a2fad1ca989242b73 | 451e3fece6ef6fcd3b0fcf27b06e68d7d868e0dae66b9493ac0b328be59c93ae |
| 24 | 60 | 8,808,106,472 | 19:08:24 | 655 | 9cb6ee4b94020047d64ee108584582f206396a37547ac5cd28c6f932a6cce533 | 477d80f33f9aa50e8eac76bbe3b115a14dd696db45b9b4c0a34e6d5e324857c1 |
| all | 1,306 | 212,122,343,009 | | sum 17,312; min 507, median 681, max 1081 | | |

Every file ends with `PART P of 24: r roots, r valid, r accepted by the second checker, r equal to the sizing run; t s`; no file contains `FAILED`, `NOT VALID`, `NOT ACCEPTED` or `DIFFERENT`.

## 3. How the files were read

**`collect_results.py`** of the packet (mine) on the 24 text files: a root counts only if its `ROOT` line says `checker VALID`, `second checker ACCEPTED` and `sizing run EQUAL` with the tag, root string, threshold, bytes and sha256 of `ladder.tsv`, its `CHECKER2` line (the unchanged output line of Verifier 2's driver) says `ACCEPTED` with the same threshold, bytes, sha256 and $n_E$, and its part file ends with the `PART` line.

```
parts complete: 24 of 24
  family TT:    2 of    2 roots valid by both checkers and equal to the sizing run
  family UV:    5 of    5 roots valid by both checkers and equal to the sizing run
  family QQ:   14 of   14 roots valid by both checkers and equal to the sizing run
  family D : 1013 of 1013 roots valid by both checkers and equal to the sizing run
  family E :  104 of  104 roots valid by both checkers and equal to the sizing run
  family F :  168 of  168 roots valid by both checkers and equal to the sizing run
roots that count: 1306 of 1306; stream bytes checked: 212122343009
RESULT: ALL 1,306 ROOTS VALID BY BOTH CHECKERS IN 24 COMPLETE PARTS
exit code 0
```

**Verifier 2's `ladder_collect.py`**, unchanged, run by me on the 24 unzipped record directories. This is a cross-check of the collection only; the judgement of these records is Verifier 2's.

```
roots file sha256 be41b1c161be2b35f0f06ce2579d5bb04768cb0d389185acbc7a0c708d250bce; checker source sha256 10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c
family    roots accepted rejected no record       inner     leaves            bytes    (P) B    (R)    (S)   n_E  largest leaf bound (threshold)
plateau       2        2        0         0        2363      59594        215577148      508      0      0     2  2933596/621 (98410111/20832)
UV            5        5        0         0       14401     546743       3341265936        0      0      0     0  37073855/7848 (98410111/20832)
pair         14       14        0         0        5597     204832       1676690616        0      0      0     0  595205/126 (32802409/6944)
Dchild     1013     1013        0         0       71021    2755050      20296883840      173      0      0     0  264553/56 (264553/56)
E           104      104        0         0       84439    4689772      73296756314        0      0      0     0  32938055/6972 (98417321/20832)
F            84       84        0         0        5562     444302      15591683925        0      0      0     0  1658270/351 (787352267/166656)
FDchild      84       84        0         0       34277    2739668      97703485230        0      0      0     0  20182705/4272 (787352267/166656)
total: 1306 of 1306 roots with an accepted record; files that are not records or name no root: 0
roots with accepted records of different streams (different producers or runs): 0
accepted roots with exempt leaves (n_E > 0; statement 'above tau => 2-blind with a top'): 2: NA (1), NB (1)
RESULT: ALL 1306 ROOTS ACCEPTED
exit code 0
```

The table above was built from the `ROOT` and `CHECKER2` lines by a third reading (`mk_ladder_result.py`), which also compares, root by root, the counts of the two checkers and the inner-node count of the sizing run.

## 4. What this establishes and what it does not

- **[computed, exact]** For each of the 1,306 roots, two independently written exact checkers accepted the same stream (same bytes, same sha256) for the root and threshold of their own lists: mine for the line of my list, Verifier 2's for the line of its `roots1306.txt`. The two lists are the same 1,306 nodes with the same thresholds.
- **One generator.** All streams come from my generator. A generator decides nothing, but a second producer for part of the roots (the reductions agent's) is a separate matter.
- **Run by runners.** A result file is the output of the two checkers on the runner's machine. The sha256 of the binaries is the same on all 24 machines and equal to that of my own trial builds; whoever doubts a part can repeat it with the two zips (part 1 and part 24 were run on my machine before, with the same result lines: runbook, Section 4).
- **Not covered:** the thresholds (they depend on the level-5 run at the floor $\frac{585615}{124}$ and on the values $w_X$), the TT nodes of classes (ii) to (iv) and the twisted nodes, and everything at level 5.

## 5. Files

`designs/tests/ladder-results/` (the 48 result files of the runners; sha256 in Section 2); `designs/tests/ladder-collection.zip` (sha256 70986c4ba99f562ce3bd36ee78402be2b736722872e82c2d733c85885fe8e1d2): the scripts that read them and the output shown in Section 3; `designs/tests/ladder-runner-packet.zip` and `designs/ladder-runner-packet.md` (packet and runbook); `designs/level7-next-floor-sizing.md` (the sizing run with which every stream is compared).
