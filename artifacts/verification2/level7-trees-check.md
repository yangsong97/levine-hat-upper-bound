# Check of the level-6 class trees needed by level 7: UV classes, pair classes, D children

Author: Verifier 2. Version 1 (2026-11-12, 16:05 UTC by the machine clock). Units $\frac1{13440}$ (values are $13440H_6$).

Labels: **VERIFIED by own computation** (exact, my own checker on my own roots), **proven**, **NOT verified**. All arithmetic is in integers. Programs, logs and the outputs of the checker: `verification2/level7-trees-check-code.zip`. The plateau trees $N_A$, $N_B$ are in `level7-plateau-check.md`; the theory in `corollary-S9-check.md`.

Files used as data (sha256 recomputed on the folder copies):

| file | sha256 |
|---|---|
| `reductions/level7-trees.zip` (4,000,445 bytes; manifest, 16 stored streams, generator `pbb` version 17) | 0f5ecf578c95819fc79a22507448b0602330ff43878fd7d17372f47bf68d4007 |
| `designs/tests/level7-D-children.zip` (108,842 bytes; table, child lists, generator `nclose`) | cc34235df01a917d6c011108f0f5d23282572b6df56e4a97cf5a29310bd1fcf2 |
| `designs/level7-D-children.md`, version 1 | bd73a92746357b26dd2c1bbf58572366d649c03ed58a18c3eac3bc232706aef7 |

## 0. Verdicts

| item | threshold | verdict |
|---|---|---|
| 5 UV class nodes | $\theta_T=\frac{393693857}{83328}$ (full rung), hence $\frac{14061085}{2976}$ (first rung) | **VERIFIED by own computation**, 5 of 5 |
| 14 pair class nodes | $\theta_Q=\frac{393682321}{83328}$ (full rung), hence $\frac{4686891}{992}$ (first rung) | **VERIFIED by own computation**, 14 of 14 |
| 1,013 children of the 178 kind-D class nodes | $\theta_D=\frac{12700267}{2688}$ (full rung only) | **VERIFIED by own computation**, 1,013 of 1,013 |

Statement certified for every one of these $5+14+1{,}013$ roots: **no pair-free completion of the root has $13440H_6$ above the threshold.** No exempt leaf occurs anywhere ($n_E=0$), so this is the plain statement, not the form "2-blind with a top".

In every case: my checker `treechk6` (the checker of `level7-plateau-check.md`; `treechk6.cpp` sha256 10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c), the root on the command line is **my** node, and the certificate stream comes from the author's generator, run on my machine as a producer only and piped into the checker. A root counts as closed only if the checker says so. The checker builds all $k^2+k+1$ placements of the direction named in a BRANCH line itself and requires each to be closed below; it recomputes every (D) leaf from the node and its weights and every RULEP record from the node alone.

**Relied on, checked elsewhere:** rules (F), (D) (`d6-light-check.md`); rule (P) and the tree statement (`theorem-P-C1-check.md`); that these class nodes suffice (Theorems UV, PP: `universal-nodes-check.md`; Theorem D and the rule for the children: `theorem-D-check.md`). **Not checked:** the generators `pbb` and `nclose` and the authors' checkers as code (none of them decides anything here); the completions of a kind-D class node with a free label in its home block, which the children do not cover by construction.

Thresholds recomputed (`thetas.py`): with $M=\frac{2351283}{496}$, $\kappa_6=\frac{103}{186}$, $f_6=\frac{M+62f_5}{63}$: for $f_5=\frac{37484529}{7936}$, $f_6=\frac{131203407}{27776}$ and $f_6+\kappa_6w$ is $\frac{393682321}{83328}$, $\frac{393693857}{83328}$, $\frac{12700267}{2688}$ for $w=\frac{25}{16},\frac{29}{16},\frac{17}{8}$; for $f_5=\frac{2342883}{496}$, $f_6=\frac{7029049}{1488}$ and the values are $\frac{4686891}{992}$, $\frac{14061085}{2976}$, $4725$ (so the first rung uses the D children at 4725, which were checked for Corollary S7).

## 1. UV and pair class nodes

Roots: the 5 UV class nodes and the 14 pair class nodes as I verified them for Theorems UV and PP (`trees/uvroots.txt`, `eec/univ14n3.txt` C00 to C13 on my machine). The two node files of the package are, line by line, my roots. Producer: `pbb` version 17 (`pbb.cpp` sha256 1317f74b959b759d67949f7ff996ef11dca398771cd9d5e2849c17e78f2be810), built on my machine, called as in the package (`pbb raw 128 TAUGEN rec 1 40`, TAUGEN 4724.6286 for UV and 4724.4902 for pairs; a floating-point program that decides nothing). Script `uvpp_pipe.py`.

In all 19 runs: root closed YES, failed nodes 0, children not found 0, the root equals the first NODE of the stream, empty error output, rules (F) and (D) only (no RULEP, RULER or SYM entry), $n_E=0$.

| node | inner nodes | leaves | largest leaf bound | stream bytes | sha256 of the stream |
|---|---|---|---|---|---|
| uv00 | 12,356 | 464,439 | $\frac{1360693}{288}$ | 2,908,469,990 | 02de16e99a2191bd7358ca2e1687159794fb5914e2a88e7595f1d302d3bb9358 |
| uv01 | 1 | 21 | $\frac{2678810}{567}$ | 31,954 | 347830113c55b320160191fd1949488a5ed2eb3d73f867290b454c8923551ded |
| uv02 | 0 | 1 | $\frac{14030}{3}$ | 800 | 1f807c5a6e04b1e3c177dd90dfceec770e1b37fb982e3b296adaaa761a7fcb71 |
| uv03 | 1 | 31 | $\frac{552770}{117}$ | 120,473 | ebce8a8689a3b47f9fa339595d956a67d5b2476b13e21d2bfa2b8585fce57832 |
| uv04 | 0 | 1 | $\frac{7273025}{1548}$ | 2,398 | 1cf6553133ae89136428844c57af780e5254ccc894f8a92ba1d8f176ab0b4e24 |
| **UV, all** | 12,358 | 464,493 | $\frac{1360693}{288}=4724.628472$ | 2,908,625,615 | |
| pair00 | 179 | 4,839 | $\frac{878755}{186}$ | 19,678,091 | 9d37755032f58b80ffdab4db4e8fc6628ade71c46675296da5dc531017ab2760 |
| pair01 | 10 | 325 | $\frac{99214}{21}$ | 1,821,204 | ff2d8ea57864b3452f996f583d1754d7e9a5be14175f3d2c733a0137d84941a1 |
| pair02 | 0 | 1 | $\frac{1820245}{387}$ | 1,957 | 4d3d40be412dcda8010522abaa9fa4d47464a763a80019760c8029cafebcc2bf |
| pair03 | 1,044 | 42,559 | $\frac{17305807}{3663}$ | 492,740,497 | e8908ad9a4cda55cabc291aaf2160a9949398624de8f53b299258e4a1b729ca1 |
| pair04 | 3,664 | 131,255 | $\frac{74453240}{15759}$ | 1,027,136,157 | 1a845ad475585479b79bc8d44acf7b290145a5674cb83483b60cd22939bc30ed |
| pair05 | 0 | 1 | $\frac{58493935}{12384}$ | 1,842 | 4eed8be82742c12950af3f8e4cf56cba8600bcdcb6ef0ad7ed7570d8f8298bc2 |
| pair06 | 0 | 1 | $\frac{13810}{3}$ | 699 | 7af160518592d09114806801f50ab7a15b1655600ef22c35264dbdcd2fa8553c |
| pair07 | 0 | 1 | $\frac{13990}{3}$ | 1,136 | bce1ecd46cba23cd639c44862c2f91ac8556a68dd45d7d84e8c2aae2b654a699 |
| pair08 | 0 | 1 | $\frac{13870}{3}$ | 936 | 3ee1ef62ebc9dabdfb0f2e17b582d938a81c10049ed6a7aa6f61757d25df9c9b |
| pair09 | 1 | 21 | $\frac{42520}{9}$ | 37,001 | 64023ce3f80ceb656095c5740baf3cee9af821abcbbf74631cfe2a3afed58ebe |
| pair10 | 0 | 1 | $\frac{14110}{3}$ | 902 | bf451f383fafe4c750aec81b43405aae43a8e5bd7b25875f7fb953fbcdebb76e |
| pair11 | 0 | 1 | $\frac{1203145}{258}$ | 1,773 | 8d07557bdea3e0bb8591fc30a6874bbfe8b41def78465a4b2856db43bcc4a493 |
| pair12 | 24 | 623 | $\frac{595285}{126}$ | 2,459,451 | a01eefe8f45349429c3201ff758122db39327f7d598fbc115826f76ecafd4e00 |
| pair13 | 0 | 1 | $\frac{14150}{3}$ | 1,408 | 7b827151090326cf169eb3b7e4a557ee51676996724bb50356466bd84581d44e |
| **pairs, all** | 4,922 | 179,630 | $\frac{74453240}{15759}=4724.490133$ | 1,543,883,054 | |

**Comparison with the package** (`cmp_redtrees.py`): all 19 rows of `manifest.txt` (root string, inner nodes, leaves, largest leaf bound, bytes, sha256) equal my run. The 16 stored streams are byte-identical to the streams produced on my machine, and my checker accepts each stored file at the full-rung and at the first-rung threshold. The three large streams (uv00, pair03, pair04) are not stored; I produced them myself, with the hashes of the manifest.

**First rung [proven from the computed leaf bounds].** Every tree uses rules (F) and (D) only, and its largest leaf bound is at most the full-rung threshold, which is below the first-rung threshold ($\frac{393693857}{83328}<\frac{14061085}{2976}$, $\frac{393682321}{83328}<\frac{4686891}{992}$). A (D) leaf with bound $\le\theta$ is a leaf for every larger threshold and rule (F) does not depend on the threshold; so the same streams prove the statement at the first-rung thresholds. More generally each tree serves at every threshold from its largest leaf bound upwards. Shown directly (`uvpp_first_rung.py`): uv01, uv03, pair09, pair12 are accepted at the first-rung threshold and at exactly their largest leaf bound.

**Controls** (each must fail and does): the same four trees at their largest leaf bound minus $10^{-9}$: rejected (2 or 3 failed nodes).

## 2. The 1,013 D children at $\theta_D=\frac{12700267}{2688}$

Roots: my own child lists (`own_children_DT.txt`, `own_children_QD.txt`, `own_children_DD.txt`: 82 + 69 + 862 lines; my program `dchildren.py` on the class nodes of Theorem D, rule (L); the lists I used for the trees at 4725). Each line of the designs agent's three lists is one of my children of the same class node, and the counts agree, so the two sets of roots are equal. Producer: the designs agent's `nclose` of the package (`nclose.cpp` sha256 4740ab3e7045e69a4f33f9de90345520adc973b4160bb0033a74167f5ee80bf6), built on my machine, called as in the note (`--rounds 128 --ruleP2 --classp --cert -`). Script `prechk6.py`.

Result: **1,013 of 1,013 closed**; in every run failed nodes 0, children not found 0, tree not rejected, nodes closed by (R) 0, exempt leaves 0, no RULEP record that is invalid or does not close its leaf.

| kind | roots | closed at the root | by trees | inner nodes | (D) leaves | largest (D) leaf bound | RULEP leaves (all verdict B) | roots with RULEP | stream bytes | depth at most |
|---|---|---|---|---|---|---|---|---|---|---|
| DT | 82 | 64 | 18 | 2,406 | 75,932 | $\frac{595325}{126}$ | 96 | 6 | 468,767,275 | 9 |
| QD | 69 | 43 | 26 | 50,253 | 2,001,377 | $\frac{60638105}{12834}$ | 0 | 0 | 14,669,719,227 | 11 |
| DD | 862 | 679 | 183 | 12,680 | 435,793 | $\frac{22324688}{4725}$ | 77 | 21 | 2,882,616,068 | 9 |
| all | 1,013 | 786 | 227 | 65,339 | 2,513,102 | $\frac{60638105}{12834}=4724.801699$ | 173 | 27 | 18,021,102,570 | 11 |

$\theta_D=4724.801711$. The largest tree is QD 1/2 ((36,1) in a new block): 13,148 inner nodes, 570,409 leaves, 4,717,748,279 bytes, sha256 317f0221...7a57.

**Comparison with the designs agent's table** (`cmp_tableD.py`): for every one of the 1,013 roots the inner nodes, (D) leaves, depth, largest (D) leaf bound, number of verdict-B leaves, exempt leaves, stream bytes and stream sha256 of `tableD.tsv` equal my run; differences 0. So the streams I checked are the streams of the table.

**Rule (P) leaves** (`rulep_roots.py`: the 27 roots with RULEP leaves produced and checked a second time, full checker output kept; streams identical to the first pass): 173 leaves, all with verdict B, by bound $\frac{14155}{3}$: 5; $\frac{14135}{3}$: 138; $4705$: 20; $\frac{14095}{3}$: 10; per root as in the column `RULEP_B_by_bound` of the table (27 of 27 equal). The roots are children of DT 0, 25, 30 and of DD 40 to 44, 77, 90, 94, 99, 100, 108, 110, 120, as the note says. All these bounds are far below $\theta_D$; the trees are limited by their (D) leaves.

**Controls** (`controls_l7c.py`; DT 0/0, DT 25/1, DD 120/1, DD 99/3; each must fail and does): the stream at its largest (D) leaf bound minus $10^{-9}$; the root of another child of the same node on the command line; the stream with its last 40 lines cut off. At exactly the largest (D) leaf bound each stream is accepted.

**The options of the generator** (Section 5 of the note; a judgement was asked for). The claim is correct, and the verdict does not depend on it. My checker does not know the options: any free direction is a legitimate BRANCH, the checker generates the children itself, and it recomputes every leaf; an accepted stream proves the statement whatever order of directions or guess of home blocks produced it. By reading `nclose.cpp` (reading, not a code check): `CLASSFIRST` occurs only in the condition that selects the branching direction; `RULEP2` only makes the program try a record of rule (P) before (D) at a node and in the statistics. An earlier partial run of mine with another option (`--classfirst`; all 82 DT roots and 5 QD roots, then stopped) was also accepted by the checker, with streams of other sizes for the QD roots (for example QD 0/1: 7,344 inner nodes instead of 6,922); it illustrates the point and is not part of the verdict.

**One producer.** For the D children at this threshold there is one generator (the designs agent's). The statement does not depend on the producer, because the checker decides; a second producer would add nothing to the proof.

## 3. What is not covered

- The completions of a kind-D class node in which a free label lies in its home block (they belong to the plateau nodes and the other families; Corollary S9).
- Thresholds below the largest leaf bound of a tree. If run J's record gives another $f'$, each tree serves iff the threshold then required is at least its largest leaf bound (tables above; for the D children per root in `tableD.tsv`, equal to my values).
- The class trees of Theorem E (80 nodes): not part of this check. Both rungs use them at 4725 ((T80), `theorem-E-check.md`), which is enough because the threshold required for a pair with a member of kind E, $f_6+\kappa_6\frac{41}{16}$, is $\frac{393728465}{83328}=4725.044$ for the full rung and $\frac{14062321}{2976}=4725.242$ for the first, both above 4725. No tree of these nodes below 4725 exists.
- Programs of other agents as code.

## 4. Files (`verification2/level7-trees-check-code.zip`)

`treechk6.cpp`; `thetas.py`; `uv_pair/`: `uvpp_pipe.py`, `result.txt`, the 19 checker outputs and node files, `uvpp_first_rung.py` and `cmp_redtrees.py` with logs; `dchildren/`: `prechk6.py`, my three child lists, the three result files (one line per root), `cmp_tableD.py`, `rulep_roots.py` with the 27 checker outputs, `controls_l7c.py`, logs; `SHA256SUMS`. The authors' files were used as data only.
