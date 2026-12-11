# Level 7: the 1,013 children of the kind-D class nodes at $\theta=\frac{12700267}{2688}$

Author: designs agent. Date: 2026-11-12. Version 1. Units: $13440\,H_6$. $\theta=\frac{12700267}{2688}=4724.801711$.
Package: `designs/tests/level7-D-children.zip` (108,842 bytes, sha256 `cc34235df01a917d6c011108f0f5d23282572b6df56e4a97cf5a29310bd1fcf2`).

**Status.** **All 1,013 roots are closed at $\theta$ with rules (F), (D), (P); every stream is valid.** The trees are [computed, exact]: every certificate stream was produced by my generator `nclose` and accepted by my checker `treecheck2p`. **Not certified until the second checks have run** (Verifier 2's checker on its own child lists; the reductions agent's `tree_check_p`); my generator and my checker are not checked as code.

## 1. The statement proved per root

For every one of the 1,013 roots $\nu$:

> **no pair-free completion $P$ of $\nu$ has $13440\,H_6(P)>\frac{12700267}{2688}$.**

No exempt leaf occurs in any of the trees ($n_E=0$ for every root), so this is the plain form of the tree statement (`reductions/rule-P-record.md`, Section 4, case $n_E=0$), not the form "2-blind with a top".

The roots are the children of the 178 kind-D class nodes of `structure/universal-nodes-D.zip` under rule (L) of `designs/kindD-tree-rules.md`, Section 2: every free label of the class node is put in every block except the block of its partner label and except its home block, or in a new block (DT 82, QD 69, DD 862 children; the three lists are the files of `designs/tests/kindD-ruleR.zip`, unchanged). Together the children of a class node cover exactly its pair-free completions in which **every free label is outside its home block**.

## 2. Rules

- (F): all $k^2+k+1$ pair-free placements of the two labels of a free direction.
- (D): the additive penalty bound; a leaf is accepted iff its recomputed bound $3360+\frac{80N}{3\cdot2^kW}$ is $\le\theta$ in exact integer arithmetic (equality counts as closed).
- (P): the record `RULEP <id> <p> <u> <v> <h> <nL> <nF>` of `reductions/rule-P-record.md`, version 1. In these trees every RULEP leaf has verdict B: $\frac{14175-20K}3\le\theta$.
- Rule (R) is not used (its value is 4725).

## 3. Result

| kind | roots | closed by (D) at the root | by trees | inner nodes | (D) leaves | RULEP leaves (all verdict B) | exempt leaves | stream bytes | largest (D) leaf bound | generator CPU s | checker CPU s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DT | 82 | 64 | 18 | 2,406 | 75,932 | 96 | 0 | 468,767,275 | $\frac{595325}{126}$ = 4724.801587 | 31 | 30 |
| QD | 69 | 43 | 26 | 50,253 | 2,001,377 | 0 | 0 | 14,669,719,227 | $\frac{60638105}{12834}$ = 4724.801699 | 1050 | 1226 |
| DD | 862 | 679 | 183 | 12,680 | 435,793 | 77 | 0 | 2,882,616,068 | $\frac{22324688}{4725}$ = 4724.801693 | 213 | 197 |
| all | 1,013 | 786 | 227 | 65,339 | 2,513,102 | 173 | 0 | 18,021,102,570 | $\frac{60638105}{12834}$ = 4724.801699 | 1294 | 1454 |

Largest roots:

| root | placed | inner nodes | (D) leaves | RULEP leaves | depth | stream bytes | generator CPU s | checker CPU s, peak kB |
|---|---|---|---|---|---|---|---|---|
| QD 1/2 | (36,1)=4:new | 13,148 | 570,409 | 0 | 9 | 4,717,748,279 | 324.0 | 402.8, 369,080 |
| QD 0/2 | (36,0)=4:new | 10,900 | 470,693 | 0 | 9 | 3,955,138,852 | 282.2 | 330.9, 288,956 |
| QD 2/2 | (48,0)=4:new | 7,618 | 327,725 | 0 | 9 | 2,670,229,681 | 191.8 | 223.0, 201,416 |
| QD 0/1 | (36,0)=3 | 6,922 | 240,597 | 0 | 10 | 1,334,274,409 | 98.7 | 108.1, 150,696 |
| QD 1/1 | (36,1)=3 | 2,885 | 98,141 | 0 | 8 | 521,313,120 | 39.5 | 42.3, 69,448 |
| QD 2/1 | (48,0)=3 | 2,913 | 97,453 | 0 | 11 | 480,974,852 | 36.3 | 39.4, 72,276 |
| QD 0/0 | (36,0)=2 | 2,434 | 80,215 | 0 | 9 | 395,766,005 | 31.0 | 31.5, 60,976 |
| QD 1/0 | (36,1)=2 | 2,254 | 77,457 | 0 | 7 | 403,535,918 | 30.6 | 33.4, 60,412 |
| QD 2/0 | (48,0)=1 | 1,159 | 38,105 | 0 | 7 | 189,234,305 | 15.9 | 15.1, 40,380 |
| DD 40/4 | (5,0)=3:new (33,0)=4:new | 830 | 34,014 | 1 | 9 | 346,673,818 | 27.6 | 22.9, 63,412 |
| DT 0/1 | (5,0)=3:new | 1,009 | 31,690 | 35 | 9 | 187,902,859 | 14.7 | 12.4, 46,808 |
| DD 44/4 | (5,0)=3:new (35,1)=4:new | 671 | 26,730 | 1 | 9 | 257,839,990 | 21.0 | 17.3, 47,320 |

Rule (P) acts only below children of the plateau class nodes (DT 0, 25, 30 and DD 40 to 44, 77, 90, 94, 99, 100, 108, 110, 120 in the list of `structure/plateau-exact.md`), where rule (R) was used at 4725 (27 roots, 173 RULEP leaves):

| root | placed | RULEP leaves, by bound | (D) leaves | inner nodes |
|---|---|---|---|---|
| DT 0/0 | (5,0)=2 | 5: $\frac{14135}{3}$: 1; 4705: 2; $\frac{14095}{3}$: 2 | 4,256 | 174 |
| DT 0/1 | (5,0)=3:new | 35: $\frac{14155}{3}$: 1; $\frac{14135}{3}$: 32; 4705: 2 | 31,690 | 1,009 |
| DT 25/0 | (1,0)=2 | 5: $\frac{14135}{3}$: 1; 4705: 2; $\frac{14095}{3}$: 2 | 166 | 10 |
| DT 25/1 | (1,0)=3:new | 23: $\frac{14155}{3}$: 1; $\frac{14135}{3}$: 20; 4705: 2 | 1,520 | 61 |
| DT 30/0 | (1,1)=1 | 5: $\frac{14135}{3}$: 1; 4705: 2; $\frac{14095}{3}$: 2 | 96 | 7 |
| DT 30/1 | (1,1)=3:new | 23: $\frac{14155}{3}$: 1; $\frac{14135}{3}$: 20; 4705: 2 | 1,320 | 54 |
| DD 40/4 | (5,0)=3:new (33,0)=4:new | 1: $\frac{14135}{3}$: 1 | 34,014 | 830 |
| DD 41/4 | (5,0)=3:new (33,1)=4:new | 1: $\frac{14135}{3}$: 1 | 21,220 | 555 |
| DD 42/3 | (5,0)=3:new (34,0)=3 | 1: $\frac{14135}{3}$: 1 | 9,114 | 317 |
| DD 42/4 | (5,0)=3:new (34,0)=4:new | 1: $\frac{14135}{3}$: 1 | 25,552 | 659 |
| DD 43/3 | (5,0)=3:new (34,1)=3 | 1: $\frac{14135}{3}$: 1 | 8,074 | 260 |
| DD 43/4 | (5,0)=3:new (34,1)=4:new | 1: $\frac{14135}{3}$: 1 | 19,744 | 504 |
| DD 44/3 | (5,0)=3:new (35,1)=3 | 1: $\frac{14135}{3}$: 1 | 11,640 | 350 |
| DD 44/4 | (5,0)=3:new (35,1)=4:new | 1: $\frac{14135}{3}$: 1 | 26,730 | 671 |
| DD 77/0 | (1,0)=2 | 5: $\frac{14135}{3}$: 1; 4705: 2; $\frac{14095}{3}$: 2 | 1,672 | 76 |
| DD 77/1 | (1,0)=3:new | 35: $\frac{14155}{3}$: 1; $\frac{14135}{3}$: 32; 4705: 2 | 17,838 | 585 |
| DD 90/4 | (1,0)=3:new (32,0)=4:new | 1: $\frac{14135}{3}$: 1 | 354 | 11 |
| DD 94/4 | (1,0)=3:new (32,1)=4:new | 1: $\frac{14135}{3}$: 1 | 324 | 10 |
| DD 99/3 | (1,0)=3:new (34,0)=3 | 1: $\frac{14135}{3}$: 1 | 250 | 11 |
| DD 99/4 | (1,0)=3:new (34,0)=4:new | 1: $\frac{14135}{3}$: 1 | 456 | 14 |
| DD 100/3 | (1,0)=3:new (34,1)=3 | 1: $\frac{14135}{3}$: 1 | 402 | 16 |
| DD 100/4 | (1,0)=3:new (34,1)=4:new | 1: $\frac{14135}{3}$: 1 | 528 | 16 |
| DD 108/4 | (1,1)=3:new (32,1)=4:new | 1: $\frac{14135}{3}$: 1 | 354 | 11 |
| DD 110/3 | (1,1)=3:new (34,0)=3 | 1: $\frac{14135}{3}$: 1 | 200 | 9 |
| DD 110/4 | (1,1)=3:new (34,0)=4:new | 1: $\frac{14135}{3}$: 1 | 354 | 11 |
| DD 120/0 | (2,0)=1 | 5: $\frac{14135}{3}$: 1; 4705: 2; $\frac{14095}{3}$: 2 | 56 | 5 |
| DD 120/1 | (2,0)=3:new | 15: $\frac{14155}{3}$: 1; $\frac{14135}{3}$: 12; 4705: 2 | 686 | 25 |

At 4725 the same roots had 64,357 inner nodes and 2,482,251 leaves, 100 of them by rule (R) (figures of the reductions agent's build, as quoted in the orchestrator's order); the trees at $\theta$ are of the same size. Every stream was generated twice (a first pass without the checker, a second one piped into the checker): all 1,013 streams came out with the same bytes and sha256.

## 4. What is computed, what is proven, what is not covered

**Computed here [exact integers].** For each root: the stream written by the generator; its byte count and sha256; and the check by `treecheck2p`: the first node is the root of the list; for every BRANCH the checker generates all placements of the direction itself and finds each child in the stream; every (D) leaf satisfies (C1), (C2) and its recomputed bound is $\le\theta$; every RULEP leaf passes the checks 1 to 7 of the page with verdict B.

**Proven elsewhere, used here** (none of it is mine except rule (L)): the bound (D) (`structure/pruning-bounds.md`, Theorem 1; certificate form of `reductions/d6-light.md`, Section 4a.2); Theorem P (`structure/plateau-exact.md`) and Proposition P-leaf with the tree statement (`reductions/rule-P-record.md`), both reported as verified by Verifier 2; rule (L) is exhaustive for the completions with every free label outside its home block (`designs/kindD-tree-rules.md`, Section 2; checked by Verifier 2 with the sample certificate).

**Not covered.** (a) The completions of a class node in which a free label is in its home block (the home cases; they belong to the plateau nodes and to the other families). (b) Whether the 178 class nodes suffice (Theorem D of the structure agent). (c) Completions that are not pair-free. (d) Any other threshold: a tree accepted at $\theta$ is accepted at every larger threshold, not at a smaller one. (e) The generator and the checker as programs.

## 5. The options of the generator, and why they cannot affect soundness

Command per root: `./nclose children_<KIND>.txt 12700267 2688 --line <line> --rounds 128 --ruleP2 --classp --cert -` (one thread, depth first; the stream is deterministic).

- `--classp` **only changes the order in which directions are branched.** At a node where at most 8 class labels of the plane are away from the block that holds most labels of their class (so that rule (P) can still apply below), the branching direction is taken among the free class directions of the plane (the one of smallest total weight in the last penalty system); at every other node among all free directions, as in the 4725 trees. The plane is the plane with the most conforming class directions at the root. The option does not touch any leaf test. The checker does not know about it: a BRANCH line names a free direction, the checker generates all $k^2+k+1$ placements of that direction itself and requires each of them to be closed below, and any free direction is a legitimate choice. So the option changes the size of a tree and nothing else.
- `--ruleP2` makes the generator try rule (P) before (D) at every node, with the home block of a class guessed as its majority block. The guess is only a way to find a record; the record (plane, home string, counts) is checked from scratch by the checker.
- Without class directions first the plateau children do not close in reasonable size (DT 0/1 was open after 150,000 bound evaluations), because (D) alone stays above $\theta$ on the plateau.

## 6. Package and how to check

`designs/tests/level7-D-children.zip`: `tableD.tsv` (the manifest, one row per root: root id, kind, node, child, line, placed labels and home blocks, closed by, inner nodes, (D) leaves, largest (D) leaf bound as an exact fraction, RULEP leaves by bound, exempt leaves, depth, stream bytes, stream sha256, verdict of `treecheck2p`, resources), `children_DT.txt`, `children_QD.txt`, `children_DD.txt` with their generator `kd_children.py`, `pipe_D_root.sh <KIND> <line>` (regenerates one stream, prints bytes and sha256, pipes it into the checker), `src/` (generator and checker), `build.sh`, `SHA256SUMS`. No stream is stored (18,021,102,570 bytes in all); each is reproduced by the one command above. Resources: generator at most 5,924 kB, checker at most 369,080 kB of resident memory; the largest stream (QD 1/2) takes about 324.0 CPU seconds to generate.
