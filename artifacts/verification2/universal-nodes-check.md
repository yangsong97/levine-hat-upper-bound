# Verifier 2: the universal class nodes (two exception members; one exception member and a top-blind member), their trees, and the lift lemma

Author: Verifier 2 (independent check; own programs, exact arithmetic only). Version 2, 2026-11-12: adds Sections 6.2 (tests on recorded sets; rehearsal on the predicted set of the low run) and 6.3 (Corollary S6 of the addenda is statement (G)); the rest is version 1 unchanged. Version 3: Sections 6.3, 7 and 8 were garbled in the file of version 2 (text of Section 6.3 interleaved with Section 7); they are restored here, nothing else is changed. The kind-D analogue of (G) is in `verification2/theorem-D-check.md`.
Labels used: **proven** (I re-derived the proof), **computed (exact)** (my own program, integers only), **data** (a file of another agent used as input, not as evidence), **not checked**.

Units: $13440\,H$. $M=\frac{2351283}{496}$. "Pair-free": the two labels of a direction are never in one block.

## 0. Verdicts

| item | object | verdict |
|---|---|---|
| (1)-(4) | `reductions/d6-shallow-addenda.md` v6, Section 4.11, Steps 1 to 3 for the 654 orbits (sets $A_g(e)$, signature nodes, representatives), Lemma U9, "three or more members" | **VERIFIED** (computed on all 297,800,512 two-member nodes; U9 proven) |
| (5) | `reductions/eecover-containment-K4730.zip`: 19,100 rows | **VERIFIED**, row by row, and independently by exhaustive search in $G_6$ |
| (6) | `designs/tests/universal-node-trees-v1.zip`: trees of the 14 pair class nodes and of $N_3$ at 4725 | **VERIFIED**, all 15 (classes 3, 4 on regenerated files with the stated sha256) |
| (7) | `reductions/uv-containment-K4730.zip`: 2,616 + 20,928 + 1,536 rows | **VERIFIED**, row by row, and independently by exhaustive search in $G_6$ |
| (8) | `designs/tests/universal-node-trees-v2.zip`: trees of the 5 UV class nodes at 4725 | **VERIFIED**, all 5 (class 0 = $U^*$ on the regenerated file with the stated sha256) |
| (9) | `structure/lift-lemma.md`: Lemma 0, Theorem PP, Theorem UV, Corollary | **VERIFIED** (Steps A to D proven; Lemma 0, the lists of 1,528 pairs and 128 triples computed by my own programs; Step E replaced by my exhaustive search in $G_6$) |
| | consequence (G) of Section 6 for an arbitrary floor | **proven**, given the inputs listed there |

No error was found in any of these items. What I did not check is listed in Section 7.

## 1. Files checked (sha256 confirmed on my copy)

| file | sha256 |
|---|---|
| `reductions/d6-shallow-addenda.md` (version 6) | md5 87690dc1...be18 (as in `verification2/addenda-v6-check.md`) |
| `reductions/exception-pair-nodes-K4730.zip` | 6554d848...a8b1 |
| `reductions/eecover-containment-K4730.zip` | b227dd6d...715b |
| `reductions/exception-nodes-K4730.zip` | 254459e9...bc96 |
| `reductions/uv-containment-K4730.zip` | 007b49f9...3e69 |
| `structure/pair-classes.zip` (inner `pair_classes.nodes.txt`: d04d6aaa...55b2) | a59fdc24...697e |
| `structure/universal-nodes-N2-N3.md` (version 2) | 5baedf77...a11e |
| `structure/universal-nodes-UV.md`, `.zip` (inner `uv_classes.nodes.txt`: cf1831dd...3dad) | c5198f7c...72f5, 99c87f6d...8880 |
| `structure/lift-lemma.md`, `lift-lemma-code.zip` | 51c171d2...b244, 97da0d3d...e363 |
| `structure/bstar-orbits.zip` | 685feb58...9f56 |
| `designs/tests/universal-node-trees-v1.zip` | 2e725175...97d4 |
| `designs/tests/universal-node-trees-v2.zip` | 3dec3804...d322 |

Programs of other agents were not run as evidence, with one exception: the generator `nclose` of the designs agent was run to regenerate three certificate files that are too large for the shared folder; a certificate file is checked by my own checker and does not depend on the correctness of its generator.

## 2. Section 4.11 of the addenda for the 654 orbits (items (1) to (5))

All counts below are **computed (exact)** with my own programs (`ee4.cpp`, `eemaps.cpp`, `eecheck.py`, `contcheck.py`, `ucover.cpp`).

**Step 1, the sets $A_g(e)$.** For the 654 representatives and the 31 flats: 20,274 hyperplane restrictions, 1,930 isomorphism classes under $G_4$ (exhaustive canonical forms, $|G_4|=645{,}120$), 191,729,484 flat isomorphisms over all ordered pairs of orbits. $|A_g(e)|$ was computed in two ways, by the formula (isomorphisms times 32 extensions divided by the stabiliser) and by enumeration with removal of duplicates; both agree with `exc4730.ag.txt` on all 20,274 pairs $(e,g)$; $\sum|A_g(e)|=297{,}800{,}512$; no violation of (images $\times$ |Stab| = maps), no duplicate.

**Step 2, signature nodes.** From all 6,135,343,488 maps: 348,560 distinct signature nodes with private blocks new (OO 251,136; TT 80,208; WW 17,216); with all variants of the private blocks 384,704 (OO 251,136; TT 116,352; WW 17,216). The sha256 of my sorted node lines equal those stated in the README of `exception-pair-nodes-K4730.zip` for the three kinds. The kind of the flat for the second member always equals the kind for the root (0 mixed among all maps).

**Step 3, representatives.** The images of the 19,100 listed nodes under the maps of Lemmas U8 and U9 are exactly my 384,704 nodes: none of mine is missing, none of the images is not a signature node of mine. All 17,168 stabiliser lines of the file are valid stabiliser elements.

**Lemma U9: proven** (re-derived; the constant of the affine map on labels is $a'\cdot t+\varepsilon$, as stated).

**Three or more exception members: proven**; Proposition EE uses two members and nothing about the others. (The earlier counting attempt is false, as stated in the addenda; my sample of 2,100 three-member nodes is in `verification2/exception-triples-sample.zip`.)

**Step 4, containment table.** `contcheck.py`: each of the 19,100 rows was recomputed from the point sets $\{x: a\cdot x+b=1\}$: $\psi$ is a bijection, every placed label of the class node goes to a placed label of the pair node, the map of blocks is well defined and injective and equals the column "blocks"; 19,100 verified, 0 failures; per class: OO 0: 3,376; TT 1: 4,064, 2: 4,976, 3: 2,044, 4: 2,498; WW 7 to 11: 38 each, 12: 1,298, 13: 654. The 14 class lines equal the node lines of `structure/universal-nodes-N2-N3.md`, Section 6.
Independent of the table: `ucover` searches all of $G_6$ (backtracking over the images of a basis, every map found is re-checked label by label) for a containment; every one of the 19,100 nodes contains an image of a class node, with the same class as in the table. The search also shows: **class nodes 7 and 11 are equivalent under $G_6$**; the other class nodes are pairwise inequivalent. This is harmless (one tree would serve both).

## 3. The trees (items (6), (8))

### 3.1 What a tree certifies, and my checker

Statement certified for a node $\nu$: $13440\,H_6(P)\le4725$ for every **pair-free** completion $P$ of $\nu$.

`treechk2.cpp` (own program, written from `reductions/d6-light.md`, Section 4a.2, whose bound I verified in `verification2/d6-light-check.md`; no code of the designs agent). Input: the certificate file, the root as a block string **supplied by me from the structure agent's node lines**, and $\tau$. A node is accepted as closed iff

- (D) the file has an entry with the same block string (blocks numbered by first label) with weights $W$, $w(a,s,z)$ such that (C1) $0\le w\le W$; (C2) for all $2^k$ sets $z$ of blocks and all 64 points $x$: $\sum_{a\ \mathrm{free}}w(a,s_a(x),z)\le W\,(P^*_z-P_z(x))/2$; and, with $N=2W\sum_zP^*_z+|F|2^kW-\sum_aL_a$ recomputed by my program ($L_a$ = minimum over the $k^2+k+1$ pair-free placements of the two labels of $a$), $3360+\frac{80N}{3\cdot2^kW}\le\tau$ as a comparison of integers. No ceiling term enters ($\Omega=0$), no list, no symmetry; or
- (F) the file names a direction $a$ for this node, $a$ is free in the node, and **all** $k^2+k+1$ pair-free placements of $(a,0),(a,1)$, generated by my program ($k(k-1)$ with two different old blocks, $2k$ with one old and one new block, 1 with two different new blocks), are closed. A placement of both labels in one block is not a child; this is why the statement is about pair-free completions only.

Both rules are **proven** valid for pair-free completions: (F) is exhaustive for pair-free completions (each of the two labels lies in a block of $P$ that contains placed labels of exactly one block of the node, or in a block of $P$ without placed labels, and the two blocks differ); (D) is Theorem 5 of `d6-light.md` without the ceiling term.

**Controls of the checker** (class 9 file): each of 180 single weights of a leaf raised by 1: not closed (180 of 180); a leaf entry removed; the branching direction replaced by another free direction, and by a placed direction; the weights of two leaves exchanged; $W$ of a leaf lowered by 1; all weights of a leaf removed; the root of another class; $\tau$ one step below the largest leaf bound ($\frac{42519}{9}$ instead of $\frac{42520}{9}$; class 1 at $\frac{47249}{10}$): in every case "not closed".

### 3.2 Results, pair classes and $N_3$ (zip v1)

Roots: the 14 node lines of `structure/universal-nodes-N2-N3.md`, Section 6 (equal to `pair_classes.nodes.txt` in `structure/pair-classes.zip` and in the designs zip), and the line of $N_3$ of its Section 4. In every file: root closed, 0 failed nodes, 0 children missing, 0 invalid certificates, stated $N$ and $\sum P^*$ equal to mine at every leaf, every entry of the file used. **Computed (exact).**

| class | inner nodes | leaves | deepest leaf | largest leaf bound | verdict |
|---|---|---|---|---|---|
| 0 (OO, $N_2$) | 172 | 4,639 | 8 | 4725 | VERIFIED |
| 1 (TT) | 9 | 295 | 2 | 4725 | VERIFIED |
| 2 (TT) | 0 | 1 | 0 | 14174/3 | VERIFIED |
| 3 (TT) | 1,011 | 41,183 | 5 | 4725 | VERIFIED (regenerated file) |
| 4 (TT) | 3,400 | 121,491 | 8 | 4725 | VERIFIED (regenerated file) |
| 5 (WW) | 0 | 1 | 0 | 61420/13 | VERIFIED |
| 6 (WW) | 0 | 1 | 0 | 4640 | VERIFIED |
| 7 (WW) | 0 | 1 | 0 | 13990/3 | VERIFIED |
| 8 (WW) | 0 | 1 | 0 | 4720 | VERIFIED |
| 9 (WW) | 1 | 21 | 1 | 42520/9 | VERIFIED |
| 10 (WW) | 0 | 1 | 0 | 14110/3 | VERIFIED |
| 11 (WW) | 0 | 1 | 0 | 4690 | VERIFIED |
| 12 (WW) | 19 | 483 | 3 | 4725 | VERIFIED |
| 13 (WW) | 0 | 1 | 0 | 14150/3 | VERIFIED |
| $N_3$ | 2 | 41 | 2 | 4725 | VERIFIED |

Totals 4,614 inner nodes, 168,161 leaves, as in the designs agent's table. Classes 3 and 4: the full files were regenerated on my machine with the command of the README (`nclose ... --line 3|4 --rounds 128 --cert`): 459,911,018 bytes, sha256 05f1de70...1f77, and 902,896,933 bytes, sha256 8a38e02b...b17a, both equal to the stated values; without the weight lines each is byte-identical to the skeleton of the zip.

The largest leaf bound is exactly 4725 in classes 0, 1, 3, 4, 12 and $N_3$: the trees prove "$\le4725$" and nothing smaller.

### 3.3 Results, UV classes (zip v2)

Roots: the 5 node lines of `structure/universal-nodes-UV.md`, Section 6 (equal to `uv_classes.nodes.txt`). The tree and node files of v1 are unchanged in v2 (compared byte by byte).

| class | inner nodes | leaves | deepest leaf | largest leaf bound | verdict |
|---|---|---|---|---|---|
| 0 ($U^*$) | 12,665 | 475,249 | 11 | 4725 | VERIFIED (regenerated file) |
| 1 ($V^*_a$) | 1 | 21 | 1 | 3586250/759 | VERIFIED |
| 2 ($V^*_b$) | 0 | 1 | 0 | 14030/3 | VERIFIED |
| 3 ($V^*_c$) | 1 | 31 | 1 | 1020595/216 | VERIFIED |
| 4 ($V^*_d$) | 0 | 1 | 0 | 4725 | VERIFIED |

In every file: root closed, 0 failed nodes, 0 children missing, 0 invalid certificates, stated $N$ and $\sum P^*$ equal to mine at every leaf, every entry used. Class 0: the full file was regenerated on my machine (`nclose nodes/uv_classes.nodes.txt 4725 1 --line 0 --rounds 128 --cert`): 2,771,102,452 bytes, sha256 579321bb...1e64, equal to the stated value; without the weight lines byte-identical to the skeleton of the zip; my checker read the stored file (two passes, 3 min 25 s). Leaves by depth 2 to 11: 41, 12,719, 136,666, 203,588, 98,290, 19,829, 3,562, 388, 145, 21; at most 10 blocks at a leaf.
For class 4 the certificate in the file gives exactly 4725 (the designs agent's table quotes $\frac{7273025}{1548}$, the best of 128 rounds; the file holds the first round with a bound $\le4725$). This is a remark, not a defect.

## 4. The UV containment table (item (7))

`uvcontcheck.py` (own program, from the point sets, as for the pair table). **Computed (exact):**

| table | rows | verified | classes |
|---|---|---|---|
| nodes $U$, representatives | 2,616 | 2,616 | class 0 |
| nodes $U$, all lifts | 20,928 | 20,928 | class 0 |
| nodes $V$ | 1,536 | 1,536 | class 1: 304, 2: 304, 3: 464, 4: 464 |

Every node has exactly one row; every row matches its node in the index file (orbit, $g$, plane or line, top, lift, $Z$); $\psi$ is a bijection; every placed label of the class node goes to a placed label of the node; the map of blocks is well defined, injective and equal to the column "blocks". 0 failures.
The node files are those of `reductions/exception-nodes-K4730.zip` that I rebuilt from the definitions earlier (`verification2/addenda-v6-check.md`): `exc4730.unodes.txt` f36e5b92...3093, `exc4730.unodes_all.txt` eb1b4369...9696, `exc4730.vnodes.txt` 694fee33...9873.
Controls of the checker (300 rows of each table changed): $\varepsilon$ flipped, $t$ changed in one bit, two columns of $A$ exchanged, the class exchanged ($1\leftrightarrow2$, $3\leftrightarrow4$), two entries of "blocks" exchanged, the row attached to the next node: 0 of 300 rows still verified in every case.
Independent of the table: the exhaustive search `ucover` finds for every one of the 20,928 nodes $U$ an image of class 0 and of no other class, and for each of the 1,536 nodes $V$ exactly one class, with the same counts 304, 304, 464, 464.

## 5. The lift lemma (item (9))

### 5.1 Proof steps (**proven**, re-derived)

- *$G_5$ acts transitively on the 1,666,560 systems, and membership in B\* is invariant.* For a label $\ell$ and a system $\kappa=(p;f_1,f_2,f_3;\varepsilon)$: $a\cdot f_i=\ell(p+f_i)+\ell(p)$ and $c=\ell(p)+\varepsilon$, so the class of $\ell$ for $\kappa$ is a function of the values of $\ell$ at $p,p+f_1,p+f_2,p+f_3$ and of $\varepsilon$. An affine bijection $\phi$ with linear part $A$ therefore carries $\kappa$ to $(\phi(p);Af_1,Af_2,Af_3;\varepsilon)$, and the exchange carries it to $(p;f_i;\varepsilon+1)$, with the same classes for the image labels. The affine group is transitive on (point, independent triple).
- *Step A.* $L$ maps $T_w$ onto $T_{Lw}$; every element of $G_5$ is induced on the labels of $T_{32}$ by an element of $G_6$ that fixes $T_{32}$ (extension by the identity on bit 5; the exchange). Correct.
- *Step B.* For $c<32$, $c\cdot g=1$, $\phi(x)=x+(c\cdot x)32$: the label $(a,b)$ goes to $(a+(a\cdot32)c,b)$; labels of $T_{32}$ are fixed; $(a+(a\cdot32)c)\cdot(g+32)=a\cdot g$. Correct.
- *Step C.* The identification $\sigma$ is a partial injection determined by $P$ (blocks are equal or disjoint; the four blocks of a pattern, the three top blocks, are pairwise different). Conditions 1 to 4 (case PP) and 1, 2 (case UV) follow from the hypotheses. Only their necessity is used: leaving out conditions (for sub-labels) can only lengthen the list.
- *Step D.* The node of a pair or triple places the 48 labels of $\pi_0$ and the 48 labels of the second pattern (the sets $Y_j$, or the six classes of the plane), identified exactly as $\sigma$ says. Each of these placements is forced by the hypothesis on the respective hyperplane, and two node blocks are equal iff the blocks of $P$ are. So $P$ is a completion.
- *Step E.* Not used in the form of the text (22 maps). I use instead: if $P$ is a completion of $N$ and $N$ contains $h(R)$, then $P$ is a completion of $h(R)$; and the exhaustive search of Section 5.2.
- *Corollary.* $h^{-1}$ of a (pair-free) completion of $h(N)$ is a (pair-free) completion of $N$; elements of $G_6$ map the pair of labels of a direction to the pair of a direction. Correct.

### 5.2 Computed inputs, by my own programs (**computed (exact)**)

- **Lemma 0**, in a stronger form (`qbar_own.cpp`): all 1,666,560 systems give 208,320 patterns, 8 systems each; for **every** pattern the 8 systems have the same mixture labels with the same unordered pairs of allowed blocks (and the same $F$ and $W$): 0 clashes. Transitivity is not needed for Lemma 0 in this form.
- **Pairs** (`pairs_own.cpp`): $31\times208{,}320$ patterns $\times$ 209 identifications; 1,528 consistent pairs (OO 384, TT 192, WW 952, mixed 0). Each of my 1,528 nodes is the image under an element of $G_6$ of one of the 14 class nodes (exhaustive search; sizes 384, 64, 64, 32, 32, 384, 384, 64 for classes 7 and 11 together, 32, 32, 32, 16, 8).
- **Triples** (`uv_own.cpp`, written from Section 2 of `universal-nodes-UV.md`): $31\times1{,}240$ planes $\times$ 8 tops $\times$ 73 identifications = 22,448,960 cases; 128 consistent triples: type T (normals 8, 12, 24, 28): 32, all three top blocks identified; type W (normals 16, 20): 96, of which 64 with three and 32 with two identified blocks; type O: 0. My 128 node strings are literally the 128 of the structure agent's list (also per $g$). Exhaustive search: each of the 128 nodes contains an image of exactly one of the 5 class nodes (32, 32, 32, 16, 16); no class node contains an image of another, so the 5 are pairwise inequivalent.
- **Only forced labels are placed.** My programs build every node from the definitions (labels of $Y^0_j$ in block $j$, labels of the second pattern in their blocks, nothing else), and the 14 + 5 class node lines are literally among my node strings. Directly on the 19 lines (`classnodes_chk.py`): the placed labels of $T_{32}$ are the 48 labels of $\pi_0$ in the blocks of the table; further labels of $T_{32}$ are placed only in pair classes 5, 6 (directions 1, 3, 9, 11), 9, 10 and in UV classes 1 to 4 (directions 8 to 11), and these are pattern or class labels of the second pattern, forced by the hypothesis on $T_g$. No label is placed by a pattern for which it is a mixture label or a sub-label.

### 5.3 Verdict

Theorem PP, Theorem UV and the Corollary of `structure/lift-lemma.md` are **verified**: proofs re-derived, computed inputs reproduced by my own programs, classes confirmed by a search that does not use the structure agent's maps.

## 6. Consequence for an arbitrary floor (**proven**, given the inputs)

**(G)** Let $f<M$ and $\tau=\max\big(4725,\frac{M+62f}{63}\big)$. Assume (CERT$'_f$) with a recorded set $\mathcal R'_f$ in which **every recorded partition is top-blind or passes the $\bar Q$ test**. Then $K_6(P)\le\tau$ for every pair-free partition $P$ of level 6, and $V_2\le\tau/13440$.

*Proof.* Let $P$ be pair-free with $K_6(P)>\tau$. The counting step of Corollary S4$'$ (it uses (MAX) and Lemma 1(b) of `d6-light.md`) gives hyperplanes $T_0\ne T_1$ with $K_5(P|_{T_i})>f$; the restrictions are pair-free. By (CERT$'_f$) each is top-blind or equivalent to a recorded partition, hence top-blind or a member of B\* (both properties are invariant under $G_5$ and under transports). Both top-blind: Theorem W2. One top-blind, one in B\*: Theorem UV and the trees of the 5 UV class nodes. Both in B\*: Theorem PP and the trees of the 14 pair class nodes. In each case $13440H_6(P)\le4725\le\tau$, and $K_6\le13440H_6$: a contradiction. $\square$

Inputs, complete list:
1. (CERT$'_f$) for the run at the floor $f$ (Proposition TB1 with its hypotheses on the engine; a $d=4$ list complete above a floor $\le f$). This is the only proof obligation that depends on $f$.
2. The test "top-blind or $\bar Q$" on every recorded partition, by two programs. It is one-sided: a superfluous recorded partition, or one wrongly taken to be "not top-blind", does no harm. The values $K_5$ of the recorded partitions are not used in (G).
3. (MAX): $K_5\le M$ for pair-free partitions of level 5 (listed result; independent of $f$).
4. Theorem W2 (verified earlier).
5. Theorems PP and UV (this report).
6. The 19 trees at 4725 for pair-free completions (this report).
7. The reduction to pair-free partitions and $V_2\le\max H$ (as in Corollary S4$'$).

Not needed for (G): the per-orbit nodes $U$, $V$; Lemmas U8, U9; the sets $A_g(e)$, the signature nodes, both containment tables; (COV) as an enumeration; case (2) of Proposition E5; properties (L1) to (L3); any list of top-blind partitions; $N_3$.

Limits: (G) cannot give less than 4725. If a recorded partition is neither top-blind nor passes the $\bar Q$ test, (G) does not apply at that floor. Exact values: $f=\frac{9380085}{1984}$: $\tau=\frac{32831689}{6944}=4728.0658$, $\tau/13440=0.351791$; $f=\frac{1172211}{248}$: $\tau=\frac{49235149}{10416}=4726.8768$, $0.351702$ (here "$K_5>f$" excludes orbits with $K_5=\frac{1172211}{248}$).

For the 654 orbits at the floors 4730 and $\frac{18766185}{3968}$ there are now two routes to the hypotheses (a), (b) of Corollary S5: the tables (Sections 2, 4 with the trees of Section 3), and (G) (each of the 654 passes the $\bar Q$ test for exactly one pattern, computed with `qbar_own.cpp`).

### 6.1 Tool for input 2: `rectest.cpp`

Own program for the test "top-blind or $\bar Q$" on a recorded set (written from Section 4.9 of the addenda and Section 1 of `structure/lift-lemma.md`; it builds the table of the 208,320 patterns from all 1,666,560 systems, checks Lemma 0 for every pattern while doing so, and the 1,240 planes).
`rectest FILE`: one partition per line, first field = 62 characters. Output per line: the string, `PASS` or `FAIL`, `pairfree`, `qbar` = number of patterns for which it is a member of B\* (with the first system), `qbarblind` = number of patterns with conditions (i), (ii) only, `topblind` = number of (plane, top) for which it is top-blind (with the first plane). `PASS` iff `qbar` > 0 or `topblind` > 0. A summary and the exit code say whether every line passed. A malformed line counts as a failure.

Tests (**computed (exact)**):

| input | lines | result |
|---|---|---|
| the 654 orbits with $K_5>4730$ | 654 | 654 PASS: $\bar Q$ test passed for exactly one pattern each, none top-blind; same patterns and systems as my earlier program `qbar_own.cpp` |
| `bstar_orbits5.txt` and `bstar_orbits5_lower.txt` of `structure/bstar-orbits.zip` (data) | 4,153 + 3,932 = 8,085 | 8,085 PASS: $\bar Q$ test passed for exactly one pattern each, none top-blind |
| the 49,365 orbits of the list at $\frac{9395193}{1984}$ | 49,365 | 49,365 PASS: all top-blind, none passes the $\bar Q$ test |
| `designs/tests/third-kind-K4725.zip` (sample of the third kind, data) | 1,637 | 1,637 FAIL: not top-blind, `qbarblind` = 0 for every one |

Controls on 60 of the 654 orbits: a random image under $G_5$: PASS (60 of 60); a mixture label moved to its other allowed block: PASS; a mixture label moved to a pattern block that is not allowed, or to a new block: FAIL with `qbarblind` = 1 (the mixture rule decides); a pattern label moved to another pattern block: FAIL with `qbarblind` = 0; a sub-label moved to a new block: PASS.
So the statement of `lift-lemma.md` that the 8,085 orbits of B\* above 4724.75 pass the test for exactly one pattern holds for the orbits of the structure agent's files (that these files contain all of B\* above that value was not checked and is not needed for (G)).
### 6.2 Tests on a recorded set, and a rehearsal on the predicted set of the run at $f=\frac{1172211}{248}$

`recset.py FILE P Q TAG [--expect ...] [--closure MODE]` (own programs throughout: `rectest`, the evaluator `ev`, `equiv5`, `nbr5b`): (1) `rectest`; (2) pair-free and exact $K_5>f$ for every line, and the columns of the solvers' orbit format if present; (3) the lines are pairwise inequivalent under $G_5$ (explicit search on all pairs with equal invariants); (4) the set of strings equals an expected set; (5) closure, a refutation test of completeness and **not a proof**: every one-label move and every two-label move of every line that is pair-free and has $K_5>f$ must be top-blind or $G_5$-equivalent to a line (the group element is found by `equiv5` and re-applied in Python).

**Computed (exact):**

| set | $f$ | lines | neighbours evaluated | with $K_5>f$ | distinct | top-blind | equivalent to a line | not in the set |
|---|---|---|---|---|---|---|---|---|
| the 654 orbits | 4730 | 654 | 32,938,616 | 77,886 | 30,239 | 0 | 30,239 | 0 |
| predicted set of the low run: the lines of the structure agent's B\* files with $K_5>\frac{1172211}{248}$ | $\frac{1172211}{248}$ | 8,075 | 509,822,455 | 4,982,191 | 830,959 | 0 | 830,959 | 0 |

For the 8,075: all pass the $\bar Q$ test for exactly one pattern, none is top-blind; all pair-free; 24 distinct values, the smallest $\frac{302547}{64}=4727.297$, none equal to $f$; 52,048 pairs with equal invariants, 0 equivalent; in the closure test 11,677,336 equivalence pairs were tried and every one of the 8,075 orbits is hit. So the predicted set is closed under one- and two-label moves above $f$, and no partition of the third kind occurs among these neighbours. `data/expected_bstar_8085.txt` of `solvers/lists/d4_lit_f4726_addon.zip` contains these 8,075 strings (its 10 other lines have $K_5\le f$).

Comparison with the structure agent's tool (`structure/qbar-test.zip`, sha256 `e0e2fc3c...20cf`, used as data): `cmp_struct.py` compares my per-line output with its per-line output; on the 654 orbits the verdict, the first system, the number of patterns with (i), (ii) and the number of patterns with (i) to (iii) agree on every line.

### 6.3 Corollary S6 of the addenda

Corollary S6 of `reductions/d6-shallow-addenda.md`, version 7 (sha256 `489c1efd...4609`; Section 4.11), is statement (G) with the same inputs: $f<M$, (MAX), (CERT$'_f$) in the strict form "$K_5>f$", (QB) = every recorded partition is top-blind or passes the $\bar Q$ test, (T19) = the 19 trees at 4725 for pair-free completions; the proof has the same four steps. Differences of form only: "$\tau\ge\max(4725,\frac{M+62f}{63})$" in place of "$=$", and (MAX), (T19) written as hypotheses. I read its proof, its points (a) to (e) and its remarks (1) to (5): no objection. (Space version 8 of the file, md5 `1deea384...1121`, differs by one table cell according to the orchestrator; not re-read.)

## 7. Not checked

- (CERT$'_f$) at any floor below $\frac{1173333}{248}$: no run with rule (TB) has been checked by me. (Rule (TB) of engine v7 was read later: `verification2/theorem-D-check.md`, Section 9.)
- That $\mathcal E_f$ at the floors 4730 and $\frac{18766185}{3968}$ is the set of the 654 orbits.
- That the structure agent's files contain every orbit of B\* above 4724.75, and everything about the third kind of exceptions beyond the fact that the 1,637 sample orbits fail the test. (The third kind is treated in `verification2/theorem-D-check.md`.)
- The generator `nclose.cpp`, the designs agent's checkers, the reductions agent's and the structure agent's programs (their outputs were used as data).
- Section 5 of `lift-lemma.md` (remarks; not used).

## 8. Programs and logs (`verification2/universal-nodes-check-code.zip`)

`ee4.cpp`, `eemaps.cpp`, `eecheck.py` (Section 2); `contcheck.py`, `uvcontcheck.py` (tables); `ucover.cpp` (exhaustive containment search in $G_6$); `treechk2.cpp`, `run_chk.py`, `run_chk_uv.py`, `controls.py` (trees); `qbar_own.cpp`, `pairs_own.cpp`, `uv_own.cpp`, `uv_cmp.py`, `classnodes_chk.py` (lift lemma); `rectest.cpp` with `controls` (Section 6.1); `recset.py`, `cmp_struct.py`, `mk_pred.py` with the logs of the two closure tests (Section 6.2); `uvcont_controls.py`; my lists `pairs_own.txt` (1,528 pairs), `uv_own.txt` (128 triples); all logs. Not included (size): the signature node file (49 MB), the image file (50 MB), the regenerated certificate files (0.46, 0.90 and 2.8 GB; reproducible with the commands of the designs agent's README).
