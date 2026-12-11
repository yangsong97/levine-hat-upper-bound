# Level 7 at the floor $f_5=\frac{585615}{124}$: sizing of all class-node families at the thresholds of Theorem F, Section 6 (exploration, not checked)

Designs agent. Version 1. **Status: measurement.** Every number below is the output of the generator alone: one run per root in certificate mode, the stream counted and hashed but **not stored and not read by any checker**. A "closed" below means "the generator reports a complete tree"; it is **not** a certified statement. The certified trees are those at 4725 (level 6), at $\frac{393693857}{83328}$ and $\frac{14061085}{2976}$ (plateau nodes) and at $\frac{12700267}{2688}$ (D children); nothing in this note replaces or changes them.

## 0. Result

| family | threshold $\theta_N$ | rules | roots | closed | not closed | at the root | trees | inner nodes | (D) leaves | (P) leaves B / E | largest (D) bound | $\theta_N$ − largest | deepest level | stream bytes | generator CPU s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TT: plateau nodes $N_A$, $N_B$ (positions A and B-united, class (i)) | $\frac{98410111}{20832}$ = 4723.9877 | (F), (D), (P) | 2 | 2 | 0 | 0 | 2 | 2,363 | 59,594 | 508 / 2 | $\frac{2933596}{621}$ = 4723.9871 | 0.000546 | 11 | 215,577,148 | 16 |
| T$\bar Q$: the 5 UV class nodes | $\frac{98410111}{20832}$ = 4723.9877 | (F), (D), (P) offered | 5 | 5 | 0 | 2 | 3 | 14,401 | 546,743 | 0 / 0 | $\frac{37073855}{7848}$ = 4723.9876 | 2.3e-05 | 11 | 3,341,265,936 | 228 |
| $\bar Q\bar Q$: the 14 pair classes | $\frac{32802409}{6944}$ = 4723.8492 | (F), (D), (P) offered | 14 | 14 | 0 | 8 | 6 | 5,597 | 204,832 | 0 / 0 | $\frac{595205}{126}$ = 4723.8492 | 1.6e-05 | 9 | 1,676,690,616 | 166 |
| D: the 1,013 children of the 178 class nodes | $\frac{264553}{56}$ = 4724.1607 | (F), (D), (P) | 1,013 | 1,013 | 0 | 783 | 230 | 71,021 | 2,755,050 | 173 / 0 | $\frac{264553}{56}$ = 4724.1607 | 0 (equal) | 11 | 20,296,883,840 | 1,531 |
| E: the 104 roots of the 80 class nodes | $\frac{98417321}{20832}$ = 4724.3338 | (F), (D) | 104 | 104 | 0 | 53 | 51 | 84,439 | 4,689,772 | 0 / 0 | $\frac{32938055}{6972}$ = 4724.3338 | 1.7e-06 | 7 | 73,296,756,314 | 5,602 |
| F: the 168 roots of the 96 class nodes | $\frac{787352267}{166656}$ = 4724.4160 | (F), (D) | 168 | 168 | 0 | 72 | 96 | 39,839 | 3,183,970 | 0 / 0 | $\frac{20182705}{4272}$ = 4724.4160 | 2.0e-07 | 7 | 113,295,169,155 | 8,678 |
| **all** | | | 1,306 | 1,306 | 0 | | | 217,660 | 11,439,961 | 681 / 2 | | | | 212,122,343,009 | 16,222 |

**Every root of every family closes at its threshold [measured].** 1,306 roots, 217,660 inner nodes, 11,439,961 (D) leaves, 683 (P) leaves, 212,122,343,009 bytes of certificate stream (212.1 GB), 16,222 CPU seconds of the generator (one thread per root). Leaves of verdict E (exempt) occur only at the two plateau nodes, one each; every other stream has $n_E=0$. For the D children the largest (D) bound is equal to the threshold (leaves of $\bar Q$D children with the bound $\frac{264553}{56}$ exactly; the rule is $\le$; the checked sample QD 0/0 contains such a leaf).

The thresholds are those of the table in Section 6 of `structure/theorem-F.md` (version 1, sha256 48a3af27…) for the strict floor $f_5=\frac{585615}{124}$. The statement that a tree certifies is (G$_N$, $\theta$) of `reductions/level7-plan.md`, Section 2: every pair-free completion of the node with $13440H_6>\theta$ is 2-blind with a top; a tree without a leaf of verdict E certifies $13440H_6\le\theta$ for every pair-free completion.

## 1. What was run

- Generator: `nclose.cpp` in the state of the package `designs/tests/level7-D-children.zip` (binary `nclose20`; sources there under `src/`), 128 rounds, depth first, one thread. Command per root: `nclose <list> <num> <den> --line <i> --rounds 128 [--ruleP2 --classp | --ruleP2 --classfirst] --cert -`. The options `--classp` and `--classfirst` change only the order of branching.
- Rules: (F) branching on a free direction, (D) the additive penalty bound, (P) the plane rule of `reductions/rule-P-record.md` where it is listed. Rule (R) is not used anywhere. The single-label branching of rule (L) is already in the lists: the children of the D, ED and FD nodes are roots here.
- Driver: `size_roots.py` (and `size_D.py` for the D children); time limit per root 5,400 s (E, F), 10,800 s (the two FT roots, which a second driver ran in parallel), 7,200 s (UV, $\bar Q\bar Q$, TT), 3,600 s (D); no run reached its limit. The machine had 4 logical CPUs and ran up to 11 generator processes at once, so wall times mean nothing; the CPU seconds are those of the generator process.
- Roots: TT `nodes_TT.txt` (the two nodes of `plateau_AB.txt` of the verified plateau package); UV `nodes_UV.txt` (the 5 nodes of `universal-node-trees-v2.zip`, `nodes/uv_classes.nodes.txt`, in that order); $\bar Q\bar Q$ `nodes_QQ.txt` (the 14 nodes of `nodes/pair_classes.nodes.txt` there); D the lists `children_DT/QD/DD.txt` of `designs/tests/kindD-ruleR.zip` (82 + 69 + 862); E `children_E.txt` of `designs/tests/theoremE-trees-final.zip` (104); F `children_F.txt` (168 lines, new, Section 3).

## 2. Per list

### TT: plateau nodes $N_A$, $N_B$ (positions A and B-united, class (i)) at $\frac{98410111}{20832}$ — rules (F), (D), (P)

| list | roots | closed | at the root | trees | inner | (D) leaves | (P) B | (P) E | largest (D) bound | deepest | stream bytes | CPU s | largest tree: root, (D) leaves, bytes, CPU s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TT | 2 | 2 | 0 | 2 | 2,363 | 59,594 | 508 | 2 | $\frac{2933596}{621}$ = 4723.9871 | 11 | 215,577,148 | 16 | $N_A$: 57,756, 210,151,513, 15 |

(P) leaves of verdict B by the number $K$ of labels away: $K=1$: 24, $K=2$: 340, $K=3$: 96, $K=4$: 48. Leaves of verdict E: 2 (0 top-complete, 2 with free class labels).

### T$\bar Q$: the 5 UV class nodes at $\frac{98410111}{20832}$ — rules (F), (D), (P) offered

| list | roots | closed | at the root | trees | inner | (D) leaves | (P) B | (P) E | largest (D) bound | deepest | stream bytes | CPU s | largest tree: root, (D) leaves, bytes, CPU s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UV | 5 | 5 | 2 | 3 | 14,401 | 546,743 | 0 | 0 | $\frac{37073855}{7848}$ = 4723.9876 | 11 | 3,341,265,936 | 228 | UV 0: 546,689, 3,341,124,868, 228 |

### $\bar Q\bar Q$: the 14 pair classes at $\frac{32802409}{6944}$ — rules (F), (D), (P) offered

| list | roots | closed | at the root | trees | inner | (D) leaves | (P) B | (P) E | largest (D) bound | deepest | stream bytes | CPU s | largest tree: root, (D) leaves, bytes, CPU s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QQ | 14 | 14 | 8 | 6 | 5,597 | 204,832 | 0 | 0 | $\frac{595205}{126}$ = 4723.8492 | 9 | 1,676,690,616 | 166 | class 4: 154,749, 1,161,082,849, 106 |

### D: the 1,013 children of the 178 class nodes at $\frac{264553}{56}$ — rules (F), (D), (P)

| list | roots | closed | at the root | trees | inner | (D) leaves | (P) B | (P) E | largest (D) bound | deepest | stream bytes | CPU s | largest tree: root, (D) leaves, bytes, CPU s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DD | 862 | 862 | 679 | 183 | 13,987 | 485,551 | 77 | 0 | $\frac{29663005}{6279}$ = 4724.1607 | 9 | 3,304,491,530 | 259 | DD 40/4: 40,304, 414,205,054, 34 |
| DT | 82 | 82 | 64 | 18 | 2,636 | 83,518 | 96 | 0 | $\frac{16992806}{3597}$ = 4724.1607 | 9 | 516,591,233 | 36 | DT 0/1: 35,930, 217,638,038, 18 |
| QD | 69 | 69 | 40 | 29 | 54,398 | 2,185,981 | 0 | 0 | $\frac{264553}{56}$ = 4724.1607 | 11 | 16,475,801,077 | 1,236 | QD 1/2: 619,499, 5,270,394,046, 380 |

(P) leaves of verdict B by the number $K$ of labels away: $K=1$: 5, $K=2$: 138, $K=3$: 20, $K=4$: 10. Leaves of verdict E: 0 (0 top-complete, 0 with free class labels).

The largest trees: QD 1/2 619,499 leaves, 5.27 GB, 380 s; QD 0/2 516,505 leaves, 4.45 GB, 331 s; QD 2/2 361,457 leaves, 3.06 GB, 229 s; QD 0/1 262,005 leaves, 1.49 GB, 116 s; QD 1/1 106,817 leaves, 0.58 GB, 47 s; QD 2/1 103,515 leaves, 0.52 GB, 42 s; QD 0/0 90,767 leaves, 0.46 GB, 38 s; QD 1/0 83,651 leaves, 0.45 GB, 36 s.

### E: the 104 roots of the 80 class nodes at $\frac{98417321}{20832}$ — rules (F), (D)

| list | roots | closed | at the root | trees | inner | (D) leaves | (P) B | (P) E | largest (D) bound | deepest | stream bytes | CPU s | largest tree: root, (D) leaves, bytes, CPU s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ED | 30 | 30 | 0 | 30 | 70,590 | 3,945,270 | 0 | 0 | $\frac{32938055}{6972}$ = 4724.3338 | 7 | 63,587,797,072 | 4,910 | ED 2/4: 326,063, 7,421,271,415, 584 |
| EE | 60 | 60 | 45 | 15 | 43 | 1,992 | 0 | 0 | $\frac{15987145}{3384}$ = 4724.3336 | 4 | 12,802,394 | 1 | EE 43: 267, 1,513,408, 0 |
| EQ | 13 | 13 | 8 | 5 | 1,126 | 57,377 | 0 | 0 | $\frac{12160435}{2574}$ = 4724.3337 | 6 | 545,199,935 | 41 | EQ 0: 56,427, 537,000,027, 40 |
| ET | 1 | 1 | 0 | 1 | 12,680 | 685,133 | 0 | 0 | $\frac{69740615}{14762}$ = 4724.3338 | 7 | 9,150,956,913 | 650 | ET 0: 685,133, 9,150,956,913, 650 |

The largest trees: ET 0 685,133 leaves, 9.15 GB, 650 s; ED 2/4 326,063 leaves, 7.42 GB, 584 s; ED 4/4 316,413 leaves, 7.24 GB, 530 s; ED 1/4 313,449 leaves, 7.14 GB, 524 s; ED 0/4 187,351 leaves, 4.10 GB, 315 s; ED 2/3 303,807 leaves, 3.81 GB, 272 s; ED 5/4 175,957 leaves, 3.78 GB, 292 s; ED 3/4 144,853 leaves, 3.05 GB, 259 s.

### F: the 168 roots of the 96 class nodes at $\frac{787352267}{166656}$ — rules (F), (D)

| list | roots | closed | at the root | trees | inner | (D) leaves | (P) B | (P) E | largest (D) bound | deepest | stream bytes | CPU s | largest tree: root, (D) leaves, bytes, CPU s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1D | 42 | 42 | 0 | 42 | 16,793 | 1,342,122 | 0 | 0 | $\frac{321505955}{68052}$ = 4724.4160 | 7 | 47,181,452,799 | 3,688 | F1D 0/5: 208,893, 5,530,202,115, 348 |
| F1E | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | - | 0 | 18,389 | 0 | F1E 0: 1, 18,389, 0 |
| F1F1 | 19 | 19 | 18 | 1 | 1 | 109 | 0 | 0 | $\frac{2381105}{504}$ = 4724.4147 | 1 | 3,778,280 | 0 | F1F1 18: 91, 3,275,588, 0 |
| F1F2 | 18 | 18 | 18 | 0 | 0 | 18 | 0 | 0 | - | 0 | 427,433 | 0 | F1F2 11: 1, 70,384, 0 |
| F1Q | 12 | 12 | 8 | 4 | 6 | 462 | 0 | 0 | $\frac{3585830}{759}$ = 4724.4137 | 2 | 16,036,171 | 2 | F1Q 4: 217, 5,862,302, 1 |
| F1T | 1 | 1 | 0 | 1 | 2,774 | 221,579 | 0 | 0 | $\frac{6349615}{1344}$ = 4724.4159 | 5 | 7,681,649,013 | 544 | F1T 0: 221,579, 7,681,649,013, 544 |
| F2D | 42 | 42 | 0 | 42 | 17,484 | 1,397,546 | 0 | 0 | $\frac{20182705}{4272}$ = 4724.4160 | 7 | 50,522,032,431 | 3,892 | F2D 2/5: 218,311, 5,989,078,214, 378 |
| F2E | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | - | 0 | 20,436 | 0 | F2E 0: 1, 20,436, 0 |
| F2F2 | 19 | 19 | 18 | 1 | 1 | 109 | 0 | 0 | $\frac{151175}{32}$ = 4724.2188 | 1 | 3,790,831 | 0 | F2F2 18: 91, 3,283,700, 0 |
| F2Q | 12 | 12 | 8 | 4 | 6 | 462 | 0 | 0 | $\frac{4308665}{912}$ = 4724.4134 | 2 | 16,056,516 | 2 | F2Q 4: 217, 5,888,604, 1 |
| F2T | 1 | 1 | 0 | 1 | 2,774 | 221,561 | 0 | 0 | $\frac{1658270}{351}$ = 4724.4160 | 5 | 7,869,906,856 | 552 | F2T 0: 221,561, 7,869,906,856, 552 |

The largest trees: F2T 0 221,561 leaves, 7.87 GB, 552 s; F1T 0 221,579 leaves, 7.68 GB, 544 s; F2D 2/5 218,311 leaves, 5.99 GB, 378 s; F1D 0/5 208,893 leaves, 5.53 GB, 348 s; F2D 2/6 81,725 leaves, 4.80 GB, 359 s; F1D 0/6 76,211 leaves, 4.33 GB, 327 s; F2D 4/6 56,865 leaves, 3.37 GB, 239 s; F2D 1/6 56,253 leaves, 3.27 GB, 229 s.

## 3. The roots of Theorem F (new list)

`children_F.txt` (168 lines, sha256 439c353223b786cee63193635871c4bcb5a44f99e2536899ec5147ba2255d4cb; generator `kf_children.py` from `f_class_nodes_96.nodes.txt` and its index in `structure/theorem-F-nodes.zip`). Line format `F-CHILD <list> <class> <child> line <line of the node file> placed … home … | 6 asg_0 … asg_125`.

- FT, FQ, FE, FF nodes: the node itself (all completions): F1E 1, F1F1 19, F1F2 18, F1Q 12, F1T 1, F2E 1, F2F2 19, F2Q 12, F2T 1.
- FD nodes (6 per orbit): by rule (L) the label `second_free` in every block other than the block of its partner and other than `second_free_home`, or in a new block: 7 children per node, 42 per orbit. (Section 6 of `structure/theorem-F.md`: only the completions with `second_free` away from `second_free_home` have to be closed.)
- The script checks that every direction of a node is fully placed or fully free, except the one half-placed direction of an FD node, which must be `second_free`.

Bounds at the roots [computed, 128 rounds; first value orbit $F_1$, second $F_2$]: FT 4766.75 / 4766.64; FD children 4752.90 to 4761.87 / 4752.89 to 4761.81; FQ 4690.31 to 4740.75 / 4690.26 to 4740.93; FE 4721.26 / 4723.85; FF 4652.92 to 4727.43 / 4662.33 to 4727.35. Threshold 4724.4160.

## 4. Compared with the trees at the higher thresholds

| family | earlier threshold | inner / (D) leaves / bytes there | status there | at the new threshold | growth of the leaves |
|---|---|---|---|---|---|
| TT $N_A$ + $N_B$ | $\frac{393693857}{83328}$ = 4724.6286 | 2,141 / 53,034 / 185,651,763 | verified | 2,363 / 59,594 / 215,577,148 | +12.4 % |
| UV (5) | 4725 | 12,667 / 475,301 / — | level-6 trees of `universal-node-trees-v2.zip` | 14,401 / 546,741 / 3,341,265,936 | +15.0 % |
| $\bar Q\bar Q$ (14) | 4725 | 4,612 / 168,112 / — | level-6 trees of `universal-node-trees-v2.zip` | 5,597 / 204,824 / 1,676,690,616 | +21.8 % |
| D children (1,013) | $\frac{12700267}{2688}$ = 4724.8017 | 65,339 / 2,513,102 / 18,021,102,570 | verified twice | 71,021 / 2,755,050 / 20,296,883,840 | +9.6 % |
| E (104) | 4725 | 77,632 / 4,295,114 / 65,731,433,923 | verified | 84,439 / 4,689,772 / 73,296,756,314 | +9.2 % |
| F (168) | — | no trees before | — | 39,839 / 3,183,970 / 113,295,169,155 | — |

(Leaves of UV and $\bar Q\bar Q$ are counted without the roots that close at the node: 2 and 8.) The (P) leaves of the D children are the same 173 (all verdict B) in the same 27 children as at $\frac{12700267}{2688}$; the two plateau nodes keep one exempt leaf each. **UV and $\bar Q\bar Q$ need no (P) leaf**: rule (P) was offered and no `RULEP` record was written, so these streams are trees of (F) and (D) alone, and a valid one certifies $13440H_6\le\theta$ for every pair-free completion.

## 5. A sample put through the checker

To see that streams at these rational thresholds are checkable, 35 roots were generated again and piped into `treecheck2p` (the checker of the verified packages; exact integer comparison with $\theta$): the two plateau nodes, UV 1 to 4, all 14 pair classes, EE 43, EQ 1, 2, 3, eight roots of F (F1E, F2E, F1Q 4, F2Q 4, F1F1 18, F2F2 18, F1F2 0, F1D 1/2), D children DT 0/1, DD 40/4 and QD 0/0. **Result: 35 of 35 VALID, each with the same byte count and sha256 as in the sizing run** (3,345,280,439 bytes in all). This is a sample by my own checker, not a verification of the ladder: 208,777,062,570 of the 212,122,343,009 stream bytes were not read by any checker.

## 6. Cost of certified trees at these thresholds (estimate)

Measured for the D children at $\frac{12700267}{2688}$: generator 1,294 CPU s and checker (`treecheck2p`, one thread) 1,454 CPU s for 18.02 GB, that is about 81 CPU s of checking per GB. With the stream sizes above:

| family | stream GB | generator CPU s (measured) | checker CPU s (estimate) |
|---|---|---|---|
| TT | 0.22 | 16 | 17 |
| UV | 3.34 | 228 | 271 |
| $\bar Q\bar Q$ | 1.68 | 166 | 136 |
| D | 20.30 | 1,531 | 1,644 |
| E | 73.30 | 5,602 | 5,937 |
| F | 113.30 | 8,678 | 9,177 |
| all | 212.12 | 16,222 | 17,182 |

So a certified build of the whole ladder (generator piped into a checker, nothing stored) is about 9.3 CPU hours on this machine, and each further independent check about 4.8 CPU hours. The largest single stream is ET 0 (9.15 GB).

## 7. What this is and what it is not

- **[measured]** The generator closes every root of the six families at the thresholds of the table, with the rules listed. Largest (D) bounds are exact rationals as printed by the generator; all are $\le\theta_N$ (compared here as fractions).
- **[computed, exact, own checker]** The sample of Section 5 is valid.
- **Not certified:** the trees themselves. Nothing was stored; the sha256 of every stream is in the size files, so a later certified build with the same generator can be compared with this run byte for byte.
- **Not covered:** whether the thresholds are the right ones (that is the table of `structure/theorem-F.md`, which depends on the level-5 run at the floor $\frac{585615}{124}$ and on the values $w_X$); the TT nodes of classes (ii) to (iv) and the twisted nodes (no level-7 tree is planned for them, `reductions/level7-plan.md`, Section 3); the 19,100 pair nodes of the exception tests (a different statement, at 4725).
- The margins are small by construction: the generator stops refining a leaf as soon as its bound is $\le\theta$, so "threshold − largest bound" says nothing about how far below the threshold the family could be closed. The earlier ladders (`designs/lower-threshold-table.md`) are the evidence for that.

## 8. Files

`designs/tests/level7-next-floor-sizing.zip`: `sizes/size_<TAG>_<NUM>_<DEN>.tsv` (one line per root: state, inner nodes, (D) leaves, largest (D) bound, (P) leaves by verdict and $K$, deepest level, stream bytes, sha256 of the stream, CPU s, bound at the root), `roots/` (the labelled node lists, `children_F.txt`, `kf_children.py`, `rootbounds_F.out`), `tools/` (drivers, this note's table script, the sample script and its results), `summary.txt`, `README.txt`, `SHA256SUMS`.

sha256 of the zip: 08e9649073c20997ed4589c739e87868ec8ac65b8108517f302182d7aec911c3 (135150 bytes). sha256 of the size files: `size_TTP_98410111_20832.tsv` 2d4581028f2e6b5843412aa6a6afcfc703373597b52961e3e000567d63eb3b25; `size_UVP_98410111_20832.tsv` 1be9274413856c128a7f049dc8dc917010a943414cb79f023f5cfbc5af03606d; `size_QQP_32802409_6944.tsv` 881696a85b9d895dd67228d81bd0e7af066b33f8365291fdb624ac02e88000de; `size_D_264553_56.tsv` ea44a076d098734ac4de7eb9aa0264d7d59dacee293269c87f82fb6ccc59abd8; `size_E_98417321_20832.tsv` 26b9e597b8938096b2c5eb475396cf33521e6e22f1834be954379dbc20d228a2; `size_F_787352267_166656.tsv` cbffadc4dc9912d86a3dbfa2115839c11ffbc9fd747ce1869591760ad3856417; 
