# Check of the level-7 plateau trees ($N_A$, $N_B$) with rule (P)

Author: Verifier 2. Version 2 (2026-11-12, 16:10 UTC by the machine clock). Changes against version 1: Section 3b (a second producer: the reductions agent's streams) and the corresponding lines of Section 0 and Section 6; the date of version 1 is corrected (it was written at about 15:15 UTC, not 15:45). No verdict changed. Units $\frac1{13440}$ (values are $13440H_6$).

Labels: **VERIFIED by own computation** (exact, my own program, written from the definitions), **VERIFIED as a proof**, **NOT verified**. All arithmetic is in integers. Programs, logs and the full outputs of the checker: `verification2/level7-plateau-check-code.zip`.

Files checked (sha256 recomputed on the folder copies):

| file | sha256 |
|---|---|
| `designs/tests/level7-plateau-trees.zip` (the two $N_B$ streams, node file) | 12456822007bf48b8fe7f91a93dc2128514b8cac83c162dcff1398ab8cea2406 |
| `designs/tests/level7-plateau-NA-393693857_83328.zip` (primary $N_A$ stream) | 887d7c001e4d303d80ce40a8e5dd799b63b64a13ebf6035a6e22d9f4ab2673f6 |
| `designs/tests/level7-plateau-NA-14061085_2976.zip` | 5ce27cddd8d53833f73bea3792f1c231460bb72ebb7a111beb8328d4d0e549d6 |
| `designs/level7-plateau-trees.md`, version 1 (claims compared; not a proof text) | ecae01cb43b83b75b4a2f622d8310055af86a19ec28423dd97dd14b660912402 |
| `reductions/rule-P-record.md`, version 1 (the rule; checked in `theorem-P-C1-check.md`) | a8c521ae2455919a481cfbe87b0b31823cb16729febdf8ecf8ecda366ec8a7fe |
| `reductions/level7-plateau-own.zip`, version 2 (second producer: one stream each for $N_A$, $N_B$) | bc5b176066cf96e7cce1426290b5fbfb6b5fc5c1aecbb706c43d804e25e8ed97 |

## 0. Verdicts

| item | verdict |
|---|---|
| The four streams at their thresholds; the two primary streams also at $\frac{14061085}{2976}$ | **VERIFIED by own computation**: accepted by my checker `treechk6` in all six runs, on my own roots; every number of the designs agent's table reproduced (Section 3). |
| The reductions agent's two streams (second producer), at both thresholds | **VERIFIED by own computation**: accepted by `treechk6` on my roots in all four runs, with the same exempt leaves (Section 3b). |
| The roots $N_A$, $N_B$ | **VERIFIED by own computation**: built from the definition of $\mu(\pi,w_0,w_1,t)$; equal to the first NODE of each stream (Section 2). |
| The exempt leaves | one per tree; each is the node I built myself (Section 4). |
| What the trees certify | (G$_N$, $\theta$) with $n_E=1$ for $N=N_A,N_B$ at $\theta=\frac{393693857}{83328}$, hence at $\frac{14061085}{2976}$ (Section 5). Not "$\le\theta$ for every completion". |

Relied on, checked elsewhere: Theorem P (given $\max H_4=\frac{57}{160}$), Proposition P-leaf and the tree statement with exempt leaves (`theorem-P-C1-check.md`, version 2); rules (F), (D) (`d6-light-check.md`). **Not checked here:** Corollary S9, in which these trees are used (that $N_A$ covers position A for all tops and configurations; that $N_B$ covers class (i); the treatment of the exempt leaf by Theorem W2$_7$); the generators of the designs agent and of the reductions agent and their checkers (a generator is only a producer). Since version 2 there are two producers (Section 3b).

## 1. The checker `treechk6`

`treechk6.cpp` (sha256 in the zip's `SHA256SUMS`) is my `treechk5.cpp` (rules (D), (F), (S), (R); used for (T19), (T178), (T80), Proposition R7) with the record `RULEP <id> <p> <u> <v> <h> <nL> <nF>`. The rule was written from Sections 1 to 3 of `rule-P-record.md`, first as a Python function (`rule` in `p_tests.py`; the one I used to check the page), then in C++; neither `treecheck2p` nor `rule_p.py` was read for it. For an entry with a RULEP line the checker does, in integers:

1. format: id equal to the NODE id, $0\le p\le63$, $1\le u,v\le63$, $u\ne v$, six characters in `<h>`, none `.`; numbers are digit strings;
2. top: three different characters, each twice, $h_0\ne h_1$, $h_2\ne h_3$, $h_4\ne h_5$;
3. for each of the six keep patterns $z$: $Q_z$ on the four points of the plane, computed as the sum over **all** class labels whose home block is kept, divided by 16 (the sum must be divisible by 16); the values must be $2,0,0,-2$; $x^*_z$;
4. every class label: free (counted in $n_F$), at home, or away (counted in $n_L$) with $k$ from the two formulas of Section 1 of the page, evaluated with the value of the label itself at $x^*_z$; $k$ must be an integer $\ge1$;
5. the counts equal `<nL>`, `<nF>`; 6. $n_L+n_F\le8$;
7. verdict B iff $(14175-20K)\,t_q\le3\,t_p$; else E iff $n_L=0$ and ($n_F=0$ or $14155\,t_q\le3\,t_p$); else not closed.

An entry has at most one of BRANCH, RULER, RULEP, SYM (otherwise the run stops with a format error). An entry with RULEP is never used for (D). **A RULEP line that fails any of 1 to 7 rejects the tree, wherever it stands** (exit code 3 even if the root is closed without it). If one block string has a bounded closure ((D), (R), (P) with verdict B) and an exempt one, the bounded one is used. The checker prints the number $n_E$ of exempt leaves reached, the verdict-B leaves by bound, and the statement; with the environment variable `TREECHK_EXEMPT` it writes the exempt leaves to a file.

Tests (`p_tests.py`, `regress6.py`; logs in the zip):

- the vectors V1 to V11 of the page at their thresholds: 22 statements, each through the C++ rule alone, through the Python rule, and as a one-entry stream: 0 deviations; V10 (wrong id) rejected;
- 6,000 random nodes with records (60% valid; the others with changed counts, permuted home string, changed plane, $u=v$, characters or length of `<h>` changed, another base point) at 9 thresholds: 54,000 records, verdicts B 19,093, E 3,221, not closed 5,172, invalid 26,514 by the Python rule; **the C++ rule gives the same verdict and the same $K$ in all 54,000**;
- a synthetic tree at $\frac{14061085}{2976}$: root with all 96 class labels at home except five free class directions and a residual of value $\frac{57}{160}$; one inner node, 56 leaves of rule (D) (with $W=1$ and no weights), one exempt leaf: accepted with $n_E=1$; the same tree at 4725 is accepted with $n_E=0$ (the exempt leaf becomes a bounded leaf with bound 4725); the root moved by a random map of $G_6$ is closed through a SYM record with the same $n_E$; a second tree with 13 verdict-B leaves (bounds $\frac{14135}{3}$, 4705, $\frac{14095}{3}$) and 44 (D) leaves: accepted with $n_E=0$, counts by bound as generated;
- 8 controls on the synthetic tree, each of which must fail and does: a leaf removed; `<nL>` changed; threshold $\frac{14154}{3}$; a home string that is not a top; BRANCH and RULEP in one entry; an invalid RULEP entry that the walk does not reach; home blocks permuted; another plane;
- 400 random pair-free completions of the synthetic root, exact values: 243 above the threshold, all 2-blind with the top of the records; the largest value of the others is $\frac{14155}{3}$;
- regression: on 96 certificates without RULEP (the 72 certificate files of (T80) at 4725; 12 trees with RULER records at 4725 and at 4724) every output line and the exit code of `treechk5` are reproduced by `treechk6`.

## 2. The roots

`mk_plateau_own.py` builds $\mu(\pi,w_0,w_1,t)$ from Lemma R2 of the addenda ("exactly the class directions lying in $T_{w_0}\cup T_{w_1}$ are placed, the label of class $\kappa$ in block $t(\kappa)$", $T_w=\{a:a\cdot w=0\}$) for $p=0$, $u=1$, $v=2$, the home string `010212` in the class numbering of the page, $w_0=4$ and $w_1=8$ ($N_A$) or $w_1=5$ ($N_B$):

```
N_A 010212..010212..010212..........010212..010212..010212..........010212..010212..010212..........010212..010212..010212........
N_B 010212..01..12..010212..01..12..010212..01..12..010212..01..12..010212..01..12..010212..01..12..010212..01..12..010212..01..12
```

$N_A$: 36 class directions placed, 12 free (13, 14, 15, 29, 30, 31, 45, 46, 47, 61, 62, 63), block sizes 24/24/24, $u,v,w_0,w_1$ independent (type A). $N_B$: 40 placed, 8 free (6, 14, 22, 30, 38, 46, 54, 62), block sizes 24/32/24, $w_0+w_1=u$ (type B). In both the 15 sub-directions are free. **Both strings equal the `blk` of the first NODE of each of the four streams**, the two lines of the designs agent's `nodes/plateau_AB.txt`, and the strings printed in `reductions/corollary-S9.md`, Section 2.

## 3. The runs

`run_plateau.py`; root on the command line = my string; all runs on my own machine. In all six runs: root closed YES, tree not rejected, failed nodes 0, children not found 0, empty error output, the root is the first NODE of the stream, nodes closed by (R) 0 and by (S) 0, exactly one exempt leaf.

| stream | bytes | sha256 of the stream | threshold | inner nodes | (D) leaves | largest (D) leaf bound | (P) leaves, verdict B (by bound $\frac{14155}{3}$ / $\frac{14135}{3}$ / 4705 / $\frac{14095}{3}$) | exempt $n_E$ | depth |
|---|---|---|---|---|---|---|---|---|---|
| $N_A$ primary | 180,242,260 | 38dd276573c96dd5b83a4c2e9e6854cb03607a7c47be654de032475fc86ef4be | $\frac{393693857}{83328}$ | 2,054 | 51,196 | $\frac{977998}{207}$ | 388 (16 / 276 / 64 / 32) | 1 | 11 |
| $N_A$ primary | | | $\frac{14061085}{2976}$ | 2,054 | 51,196 | $\frac{977998}{207}$ | 388 (16 / 276 / 64 / 32) | 1 | 11 |
| $N_A$ built at $\frac{14061085}{2976}$ | 173,069,753 | 43ae7e2015d6a9e734d0666b1be424bf1f053519b927aad60d29fb2f89b3b8d5 | $\frac{14061085}{2976}$ | 1,996 | 49,508 | $\frac{9964660}{2109}$ | 388 (16 / 276 / 64 / 32) | 1 | 11 |
| $N_B$ primary | 5,409,503 | 86fa64ff64451ee8352ca18571c5726f3d80e5beff7a669e31beda7302b91d8e | $\frac{393693857}{83328}$ | 87 | 1,838 | $\frac{61420}{13}$ | 120 (8 / 64 / 32 / 16) | 1 | 5 |
| $N_B$ primary | | | $\frac{14061085}{2976}$ | 87 | 1,838 | $\frac{61420}{13}$ | 120 (8 / 64 / 32 / 16) | 1 | 5 |
| $N_B$ built at $\frac{14061085}{2976}$ | 5,406,087 | 532a3bd90e9e879612bda8df2be47b3bb1d971d1761b0b306cac9be49c5c58f9 | $\frac{14061085}{2976}$ | 87 | 1,838 | $\frac{132295}{28}$ | 120 (8 / 64 / 32 / 16) | 1 | 5 |

These are the numbers of the designs agent's table. The streams hold 389 ($N_A$) and 121 ($N_B$) RULEP entries: no invalid one, none that does not close. Every one of them was also passed, entry by entry, to my Python rule at both thresholds: the same verdicts and bounds.

Controls (each must fail and does): the primary $N_A$ stream at 4724.628 (just below $\frac{977998}{207}=4724.628019$) and at $\frac{14154}{3}$; the primary $N_B$ stream at 4724.6153 (just below $\frac{61420}{13}=4724.615385$) and at $\frac{14154}{3}$; the two streams built at $\frac{14061085}{2976}$ at the lower threshold $\frac{393693857}{83328}$. Both primary streams are accepted at exactly their largest (D) bound. So each primary tree is accepted at every threshold from its largest (D) leaf bound upwards ($\frac{977998}{207}$ for $N_A$, $\frac{61420}{13}$ for $N_B$; both are above $\frac{14155}{3}$, which the exempt leaf needs).

## 3b. Second producer: the reductions agent's streams (added in version 2)

`reductions/level7-plateau-own.zip` (version 2 of that document, 14,154,318 bytes, sha256 bc5b176066cf96e7cce1426290b5fbfb6b5fc5c1aecbb706c43d804e25e8ed97) holds one stream for $N_A$ and one for $N_B$, built by the reductions agent's generator (`pbb` with rule (P)), independently of the designs agent's. Checked with the same checker on the same roots (`run_plateau_red.py`, log `run_plateau_red.log`, outputs in `out_red/`); the root file of the package and the first NODE of each stream equal my roots.

| stream | bytes | sha256 of the stream | thresholds | inner nodes | (D) leaves | largest (D) leaf bound | (P) leaves, verdict B (by bound $\frac{14155}{3}$ / $\frac{14135}{3}$) | exempt $n_E$ | depth |
|---|---|---|---|---|---|---|---|---|---|
| $N_A$ | 194,841,083 | 7fc1600442a02564593271c155726913e693e15655170cbb91b6246fa9db9d26 | $\frac{393693857}{83328}$ and $\frac{14061085}{2976}$ | 2,070 | 51,724 | $\frac{977998}{207}$ | 280 (16 / 264) | 1 | 11 |
| $N_B$ | 6,039,603 | 98ab0bd8b370c5635629fd9cdab29ce19dccd1db11c73db2f7d19f8cf6a0d776 | $\frac{393693857}{83328}$ and $\frac{14061085}{2976}$ | 87 | 1,902 | $\frac{61420}{13}$ | 56 (8 / 48) | 1 | 5 |

In all four runs: root closed YES, tree not rejected, failed nodes 0, no invalid RULEP entry and none that does not close. The exempt leaf is the same node as in the designs agent's trees (the root with every class direction at home except 15, 29, 45, 47 for $N_A$ and 14, 30, 46, 62 for $N_B$; $n_L=0$, $n_F=8$). Each stream holds one W entry above the threshold: the generator writes its root twice, first with a certificate that does not close it and then with its BRANCH; the checker pools the entries of a block string and a certificate above the threshold never closes a node, so this is harmless. Controls (each as expected): accepted at exactly the largest (D) leaf bound, rejected just below it and at $\frac{14154}{3}$.

So the statement of Section 5 now rests on two independently produced pairs of trees, both accepted by my checker; the trees differ (other branching, other numbers of (P) leaves) and have the same exempt leaf.
## 4. The exempt leaves

In every run $n_E=1$, and the leaf is not top-complete ($n_F=8$). Reported by the checker (block string, plane 0 1 2, home string `010212`, $n_L=0$, $n_F=8$) and compared with the node I built: the root with every class direction at home except four.

- $N_A$: free class directions 15, 29, 45, 47.
- $N_B$: free class directions 14, 30, 46, 62.

Equal in all six runs. In both leaves no class label is away from home, the 15 sub-directions are free, and there are three blocks.

## 5. What is certified, and what is not

By Section 4 of `rule-P-record.md` (which I verified as a proof): for $N=N_A$ and $N=N_B$ and $\theta=\frac{393693857}{83328}$,

> every pair-free completion $P$ of $N$ with $13440H_6(P)>\theta$ is 2-blind with a top for a plane of level 6;

more precisely, such a $P$ is a completion of the exempt leaf in which all 96 class labels of the plane $\{0,1,2,3\}$ lie in the home blocks of the home string `010212` (no SYM record occurs in the streams). This is (G$_N$, $\theta$) with $n_E=1$. The same holds at $\frac{14061085}{2976}$ and at every threshold above the largest (D) bound of the tree.

Not certified, and not true: "$13440H_6(P)\le\theta$ for every pair-free completion". A completion with all class labels at home and a residual of value $\frac{57}{160}$ has value exactly 4725 (my test below). So these trees must not be used for a level-6 bound. The completions of the exempt leaf with all class labels at home are left unbounded at level 6; their treatment (two such restrictions of a level-7 partition, Theorem W2$_7$) belongs to Corollary S9 and is not part of this check.

A direct test of the statement (`completions_test.py`; a test, not a proof): 1,200 pair-free completions of $N_A$ and $N_B$ with exact values (all class labels at home with a residual of value $\frac{57}{160}$ or with random sub-labels; 1 to 3 class labels away from home; free class directions at random): 305 are above $\theta$, **all 305 have all 96 class labels at home**; the largest value of a completion that is not at home is $\frac{14155}{3}$; no candidate violation.

## 6. Files (`verification2/level7-plateau-check-code.zip`)

`treechk6.cpp`; `p_tests.py`, `regress6.py` with logs; `mk_plateau_own.py`, `roots_own.txt`; `run_plateau.py` with log and the six full outputs of the checker (`out/`), the exempt-leaf files; `run_plateau_red.py` with log and the four outputs for the second producer (`out_red/`); `completions_test.py` with log; `SHA256SUMS`. The designs agent's files are used as data only.
