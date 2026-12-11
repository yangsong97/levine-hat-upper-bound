# Level 7, stage B: the plateau nodes $N_A$, $N_B$ with rule (P) at the thresholds of the first rungs

Author: designs agent. Date: 2026-11-12. Version 1. Units: $13440\,H_6$.
Package: `designs/tests/level7-plateau-trees.zip` (632,135 bytes, sha256 `12456822007bf48b8fe7f91a93dc2128514b8cac83c162dcff1398ab8cea2406`). The two large streams: `designs/tests/level7-plateau-NA-14061085_2976.zip` (22,344,858 bytes, sha256 `5ce27cddd8d53833f73bea3792f1c231460bb72ebb7a111beb8328d4d0e549d6`) and `designs/tests/level7-plateau-NA-393693857_83328.zip` (23,480,376 bytes, sha256 `887d7c001e4d303d80ce40a8e5dd799b63b64a13ebf6035a6e22d9f4ab2673f6`).

**Status. Nothing in the package is certified until the second checkers have run.** The trees are [computed]: built by my generator `nclose` and accepted by my checker `treecheck2p` (rule (P) added to `treecheck2` from the page `reductions/rule-P-record.md`, version 1). The second generator and the second checker are the reductions agent's. The theory under rule (P) is not mine: Theorem P (structure agent) and Proposition P-leaf with the tree statement of the page (reductions agent) are reported as verified by Verifier 2 by the orchestrator.

## 1. Nodes and thresholds

Plane $p=0$, $u=1$, $v=2$; class of a class label $c(a,b)=2\,((a\cdot u)+2(a\cdot v)-1)+(a\cdot p+b\bmod2)$; home string $h=\texttt{010212}$ (class $c$ in block $h_c$). This is the numbering and the top of vector V1 of the page: its `blk` is $N_A$ with every class direction at home, so no permutation is involved.

- $N_A$ (position A): the class labels $(a,b)$ with $a\cdot4=0$ or $a\cdot8=0$ are placed at home. 36 class directions placed, 12 class directions and 15 sub-directions free; blocks 24/24/24. The same construction with $a\cdot32=0$ or $a\cdot4=0$ is DT node 0 of `structure/universal-nodes-D.zip` with its free label $(5,0)$ at home [checked].
- $N_B$ (position B united, equal tops): the same with $a\cdot4=0$ or $a\cdot5=0$. 40 placed, 8 class directions and 15 sub-directions free; blocks 24/32/24.

```
N_A | 6 0 1 0 2 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 0 2 1 2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 0 1 0 2 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 0 2 1 2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 0 1 0 2 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 0 2 1 2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 0 1 0 2 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 0 2 1 2 -1 -1 -1 -1 -1 -1 -1 -1
N_B | 6 0 1 0 2 1 2 -1 -1 0 1 -1 -1 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 -1 -1 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 -1 -1 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 -1 -1 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 -1 -1 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 -1 -1 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 -1 -1 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 -1 -1 1 2
```

Thresholds: $\frac{14061085}{2976}=4724.826949$ (first rung) and $\frac{393693857}{83328}=4724.628660$ (full rung).

## 2. Rules and statement

- (F): all $k^2+k+1$ pair-free placements of the two labels of a free direction.
- (D): the additive penalty bound. **A (D) leaf is accepted iff its recomputed bound $3360+\frac{80N}{3\cdot2^kW}$ is at most $\theta$ in exact integer arithmetic** (equality counts as closed).
- (P): the record `RULEP <id> <p> <u> <v> <h> <nL> <nF>` of the page. Verdict B (bounded): $\frac{14175-20K}{3}\le\theta$, $K$ = sum of the $k_l$ of the class labels away from home. Verdict E (exempt): not B, no label away from home, and no free class label or $\frac{14155}3\le\theta$.
- **Rule (R) is not used.**

Statement of each tree (each has one exempt leaf): **every pair-free completion of the root with $13440H_6>\theta$ is 2-blind with a top** (Section 4 of the page).

## 3. The four trees

**The trees at $\frac{393693857}{83328}$ are the primary ones.** A tree accepted at a threshold is accepted at every larger one (a (D) leaf with bound $\le\theta$ has bound $\le\theta'$; a verdict B stays B; a verdict E stays E or becomes B), so they serve the first rung $\frac{14061085}{2976}$ as well: `treecheck2p` accepts both primary streams at $\frac{14061085}{2976}$ too. The trees built at $\frac{14061085}{2976}$ are kept for comparison.

| tree | primary | $\theta$ | inner nodes | (D) leaves | largest (D) leaf bound | RULEP leaves | verdict B, by bound | exempt leaves $n_E$ | depth | stream bytes | sha256 of the stream | generator CPU s / peak kB | checker CPU s / peak kB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $N_A$ | yes | $\frac{393693857}{83328}$ | 2,054 | 51,196 | $\frac{977998}{207}$ = 4724.628019 | 389 | 388: $\frac{14155}{3}$: 16; $\frac{14135}{3}$: 276; 4705: 64; $\frac{14095}{3}$: 32 | 1 (top-complete 0, with free class labels 1) | 11 | 180,242,260 | `38dd276573c96dd5b83a4c2e9e6854cb03607a7c47be654de032475fc86ef4be` | 12.4 / 5,912 | 8.6 / 36,284 |
| $N_B$ | yes | $\frac{393693857}{83328}$ | 87 | 1,838 | $\frac{61420}{13}$ = 4724.615385 | 121 | 120: $\frac{14155}{3}$: 8; $\frac{14135}{3}$: 64; 4705: 32; $\frac{14095}{3}$: 16 | 1 (top-complete 0, with free class labels 1) | 5 | 5,409,503 | `86fa64ff64451ee8352ca18571c5726f3d80e5beff7a669e31beda7302b91d8e` | 0.2 / 5,916 | 0.3 / 11,904 |
| $N_A$ | no | $\frac{14061085}{2976}$ | 1,996 | 49,508 | $\frac{9964660}{2109}$ = 4724.826932 | 389 | 388: $\frac{14155}{3}$: 16; $\frac{14135}{3}$: 276; 4705: 64; $\frac{14095}{3}$: 32 | 1 (top-complete 0, with free class labels 1) | 11 | 173,069,753 | `43ae7e2015d6a9e734d0666b1be424bf1f053519b927aad60d29fb2f89b3b8d5` | 11.5 / 5,832 | 8.7 / 35,796 |
| $N_B$ | no | $\frac{14061085}{2976}$ | 87 | 1,838 | $\frac{132295}{28}$ = 4724.821429 | 121 | 120: $\frac{14155}{3}$: 8; $\frac{14135}{3}$: 64; 4705: 32; $\frac{14095}{3}$: 16 | 1 (top-complete 0, with free class labels 1) | 5 | 5,406,087 | `532a3bd90e9e879612bda8df2be47b3bb1d971d1761b0b306cac9be49c5c58f9` | 0.2 / 5,920 | 0.3 / 11,808 |

At both thresholds every node with $|L|+|F|\le8$ is closed by (P), and the constants $k_l$ decide nothing; they appear only in the bounds of the verdict-B leaves. All 1,020 RULEP entries were also passed one by one to the reference function `rule_p.py` of `reductions/rule-P-record.zip`: all accepted, with the same verdicts.

Without free labels in the rule (my earlier form, $n_F=0$ only, but with the exemption), at $\frac{14061085}{2976}$: $N_A$ 3,066 inner nodes, 65,200 (D) leaves, 11,025 RULEP leaves (one top-complete exempt leaf); $N_B$ 347 / 5,586 / 3,093. [search result, not in the package]

## 4. The exempt leaf

Each tree has exactly one exempt leaf: the node on the home path at which 8 class labels are still free and no label is away from home. It is the same node at both thresholds.

$N_A$ (entry `RULEP 371 0 1 2 010212 0 8`):
```
blk 010212..010212..010212..0102....010212..010212..010212....0212..010212..010212..010212....02....010212..010212..010212..010212
RULEP 371 0 1 2 010212 0 8
```
free class labels: (15,0) (15,1) (29,0) (29,1) (45,0) (45,1) (47,0) (47,1) (the directions 15, 29, 45, 47); the 15 sub-directions are free; three blocks.

$N_B$ (entry `RULEP 138 0 1 2 010212 0 8`):
```
blk 010212..010212..010212..01..12..010212..010212..010212..01..12..010212..010212..010212..01..12..010212..010212..010212..01..12
RULEP 138 0 1 2 010212 0 8
```
free class labels: (14,0) (14,1) (30,0) (30,1) (46,0) (46,1) (62,0) (62,1) (the directions 14, 30, 46, 62); the 15 sub-directions are free; three blocks.

What the theory has to say about this leaf (Proposition P-leaf): a completion in which the 8 free class labels all go to their home blocks is 2-blind with the top `010212` for the plane; every other completion has between 1 and 8 defects, hence $13440H_6\le\frac{14155}3<\theta$. No top-complete leaf ($n_F=0$) occurs in the trees, because the rule fires as soon as $|L|+|F|\le8$.

## 5. Generator and checker

Generator: `./nclose nodes/plateau_AB.txt <num> <den> --line <0|1> --rounds 128 --ruleP2 --classfirst --cert -`. (P) is tested before (D) at every node. The plane is the plane with the most conforming class directions at the root (here $p=0$, $u=1$, $v=2$); the home block of a class is the block that holds most of its placed labels. `--classfirst`: the free class directions of the plane are branched before the sub-directions (among them the direction of smallest total weight). 128 rounds of the weight heuristic. With `--cert` the tree is built by one thread, depth first, so the stream is deterministic.

Checker `treecheck2p` (source in the package): `treecheck2` plus rule (P), written from Section 3 of the page: format; top; the pattern function with values $2,0,0,-2$ on the plane (the class values are read off the labels, and all 16 labels of a class must agree on the plane); every class label (free, at home, or away with its $k$); the counts; $n_L+n_F\le8$; the verdict. No fall-back to weights; at most one of BRANCH, RULER, RULEP per entry; it prints $n_E$ and the statement. Tests (`vectors_P.py`): the 12 vectors of the page at their 22 thresholds agree; 4,000 random records at 11 thresholds agree with the reference function (set of rejected records, verdicts B by $K$, exempt top-complete, exempt with free labels); 10 altered copies of the $N_B$ stream are all rejected.

## 6. Files

`level7-plateau-trees.zip`: `table.tsv` (one row per tree and threshold), `nodes/`, `streams/` (the two $N_B$ streams), `rulep_entries/` (the RULEP entries of the four trees as text), `pipe_plateau.sh`, `check_rulep.py`, `vectors_P.py`, `src/`, `build.sh`, `logs/`, `SHA256SUMS`. The $N_A$ streams are the two separate zips above (one text file each; its sha256 is the one of the table); the generator reproduces them in about 12 seconds.
