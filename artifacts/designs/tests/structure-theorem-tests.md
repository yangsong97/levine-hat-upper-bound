# Tests of the structure theorem and of Section 4.7 (`reductions/d6-shallow-addenda.md`, versions 2 and 3)

Author: designs agent. Everything below was computed with my own programs, written from the text of the addenda (definitions at the start of Section 4; Sections 4.2, 4.3, 4.5, 4.7) and of `reductions/d6-light.md`, Section 4a.2 (the certificate). Code of the reductions agent is used in one place only, as a cross-check (`test_R`), and its data files are read by my checker in Section 6. Labels: **exact** (integer arithmetic, every object of the stated set checked), **sample** (a stated subset), **search** (local search: gives lower limits, proves nothing).

Statements tested. Theorem S: if every element of a level-5 list has (L1), (L2), (L3), then every level-6 partition (pair-free or not) with two hyperplanes whose restrictions are images of list elements has $13440H_6\le4725$. Section 4.7: Proposition T (trichotomy) and Proposition R4 (twisted class-only nodes).

## 0. Results

| | Test | Outcome |
|---|---|---|
| 1 | (L1), (L2), (L3) on the lists | **Hold for every orbit [exact]:** 1,161 of 1,161; 4,605 of 4,605; 37,935 of 37,935. |
| 2 | Proposition R3: the 384 class-only nodes of type B | **Confirmed [exact]:** all 384 closed at 4725, each node separately. The author's tree of orbit (ii) passes my checker. |
| 3 | Rule (R) on every required two-member node of every root of the 1,161 list | **Prediction confirmed [exact]:** 19,244,420 nodes on the flats with normal outside $\operatorname{dir}(\pi)$, all closed by (R); the 10,854 nodes on the other three flats per root all belong to the four kinds. Agreement with `test_R` on 12,014 of 12,014 nodes compared. |
| 4 | Search for a completion of a two-member node with $13440H_6>4725$ | **Not found [search]** in 5,290 nodes (4,778 real two-member nodes, the 384 class-only nodes of type B, the 128 twisted nodes); positive control 660 of 660. Largest value 4725. |
| 5 | Proposition T, exhaustion over $1{,}240^2$ pairs of planes and 64 pairs of tops | **Confirmed [exact]:** (A) 8,960 configurations with 8 consistent pairs each, (B) 120 with 64, (T) 3,360 with 64, none in the other 1,525,160. |
| 6 | Proposition R4: the 128 twisted class-only nodes | **Confirmed [exact]:** all 128 closed at 4725, each separately, by my program; the author's 128 files pass my checker. Local search inside them: largest value 4650. |

Nothing in these tests contradicts Sections 4.2 to 4.5 or 4.7. Points where the text or a file format can be misread are in Section 7.

## 1. (L1), (L2), (L3) on the lists [exact]

Program `lcheck.cpp`. For every line of an orbit file: all 1,240 planes of level 5 (2-blind: the labels of each of the six classes in one block; top: exactly three blocks, each of two non-complementary classes); for each of the 31 normals $g$ the restriction to $T_g$ (first four independent directions of $T_g$ as basis) and all 140 planes of level 4; for the three normals in $\operatorname{dir}(\pi)$ in addition all 120 lines of level 4. The numbers of planes (1,240; 140) and lines (120) are asserted at start.

| list | file (sha256 of `orbits5.txt`) | orbits | (L1) | (L2) restrictions | (L3) restrictions | failing orbits |
|---|---|---|---|---|---|---|
| floor $\frac{18803685}{3968}$ | `d5list_tau18803685_3968_run1_runner3.zip` (7be170e9…a417dc) | 1,161 | 1,161 | 32,508 of 32,508 | 3,483 of 3,483 | 0 |
| floor $\frac{9399775}{1984}$ | `d5list_tau9399775_1984_run2_runner2.zip` (0b069b6e…fe62fa) | 4,605 | 4,605 | 128,940 of 128,940 | 13,815 of 13,815 | 0 |
| floor $\frac{18945}4$ | `d5list_tau18945_4_run2_runner5.zip` (33f896ab…fb2736) | 37,935 | 37,935 | 1,062,180 of 1,062,180 | 113,805 of 113,805 | 0 |

In all three lists every partition is pair-free, has exactly one blindness plane, every restriction of the first kind has exactly one plane, every restriction of the second kind has no plane and exactly one line (each histogram in the logs has a single entry). $K_5$ ranges: 4739.779234 to 4740.489919 (15 values); 4738.014617 to 4740.489919 (35 values); 4736.392137 to 4740.489919 (81 values). 17 s for the three lists.

## 2. Proposition R3: the 384 class-only nodes of type B [exact]

Program `typeB.cpp` with my direct-bound code `fpbound.hpp` (the additive penalty bound of Theorem 5; it stops at the round that reaches the threshold, re-checks the penalty conditions of that system, and compares with the threshold in integers).

- The 384 nodes are rebuilt from the definition in Section 4.3 ($p=0$, $u=1$, $v=2$, $w_0=4$, $s\in\{1,2,3\}$, $w_1=w_0+s$; the 8 tops are enumerated as the perfect matchings of the six classes without a complementary pair; 40 directions placed, 23 free; it is asserted that the block of $(a,b)$ depends on $(a\,\&\,7,b)$ only).
- Orbits under the 2688 maps $(\tau,b)\mapsto(B\tau,b+\ell\cdot\tau+\varepsilon)$ by my own canonical form (minimum over the 2688 images with renamed blocks): **4 orbits of 96 nodes**, as stated.
- **Every one of the 384 nodes is closed at 4725 on its own** (the orbit argument is not used for the verdict):

| orbit | nodes | closed by | numbers |
|---|---|---|---|
| (i) united, contains the 24 nodes with $t_0=t_1$ | 96 | rule (R): 24 with the reference plane, 72 with another of the 10,416 planes | 4725; the direct bound alone gives at best $\frac{938675}{198}=4740.78$ (32 rounds) |
| (ii) split, contains the 24 nodes with $t_0=t_1$ | 96 | free-direction tree, direct bound (32 rounds) at every child; verdict "bound $\le4725$" | all 96 trees close; 260 to 413 inner nodes and 9,097 to 13,015 leaves per tree, deepest chain 5; largest leaf bound $\frac{4725}1$ (equality occurs, because the verdict is "$\le4725$") |
| (iii) united, other pairs of tops | 96 | direct bound at the node | reaches the threshold at round 1 with $\frac{13900}3=4633.33$; best of 32 rounds $\frac{302305}{66}=4580.379$ |
| (iv) split, other pairs of tops | 96 | direct bound at the node | reaches the threshold at round 7 with at most $\frac{297590}{63}=4723.65$; best of 32 rounds $\frac{622645}{132}=4717.008$ |

The trees cover the pair-free completions; Lemma S0 extends the bound to all completions (not re-proved here; the local search of Section 4, which is not restricted to pair-free completions, found nothing above 4725). 313 s on 4 threads.

The author's tree of orbit (ii) (`reductions/typeB-split-tree-4725.zip`) checked with my checker `treecheck.cpp` (Section 6): valid at 4725, 401 inner nodes, 12,523 leaves, deepest chain 5, largest leaf bound $\frac{2168770}{459}=4724.989$; the stated $N$ equals my recomputed $N$ at every leaf.

Remarks. (a) The branching direction in my trees is the free direction with the smallest total weight in the last penalty system. With "smallest index" the trees of (ii) do not stay small (stopped unfinished at 60,000 nodes). The verdict does not depend on the rule. (b) Rule (R) with the plane of the two members closes only the 24 nodes of orbit (i) with $t_0=t_1$; the other 72 need another plane (for instance $p=4$ instead of $p=0$ for $s=1$ and my tops 0 and 3). In the real two-member nodes this case did not occur (Section 3). (c) A second pass with the strict threshold 4724.9999999, for a comparison of tree sizes with the author's, was not finished when this file was written.

## 3. Rule (R) on real two-member nodes

Program `d6pair.cpp` (the prototype of the shallow search), options `--noS --ruleR 1 --nobound --special FILE`. Nodes: for every root $Q_0$ on $T_{32}$, every list image $c$ on $T_w$, $w<32$, with $c|_G=Q_0|_G$, $K_5(c)\le K_5(Q_0)$ and $K_5(c)>(63\tau-K_5(Q_0))/62$ (condition (c) of Section 4b.2), one per orbit of the 32 maps fixing $T_{32}$ pointwise, every partial injection of the private blocks. Rule (R) as in Section 4.2 with $D$ = all placed class directions of the plane: the labels of $D$ in exactly three blocks, (R2) for the six patterns, $\sum_zM_z+4(48-|D|)\le192$; planes: the 8 lifts of the blindness plane of the root, then all 10,416 planes.

### 3.1 The 1,161 list, all roots [exact]

$f=\frac{18803685}{3968}$, $\tau=\frac{65813263}{13888}$; 1,161 roots; 35,991 flats; **19,255,274 nodes**.

| flats | nodes | closed by (R) | left |
|---|---|---|---|
| normal outside $\operatorname{dir}(\pi_{Q_0})$ (28 per root) | 19,244,420 | 19,244,420, all with a lift of the root's plane | **0** |
| normal in $\operatorname{dir}(\pi_{Q_0})$ (3 per root) | 10,854 (6 to 48 per root) | 3,483 | 7,371 |

Classification of the 10,854 nodes of the second row (`classify_nodes.cpp`): for each node all planes of level 6 with $32,w\notin\operatorname{dir}(\pi)$ for which both members are 2-blind with a top; then the pattern of the placed class labels in the coordinates $\tau(a)=(a\cdot u,a\cdot v,a\cdot32)$, $b'=b+a\cdot p$, its canonical form under the 2688 maps, and the comparison with the canonical forms of the 384 reference nodes.

| | nodes | rule (R) |
|---|---|---|
| planes found per node | exactly 4 for every node (Lemma S2, case 2) | |
| type A | 0 | |
| type B, kind (i) | 3,483 | all closed, each with a lift of the root's plane |
| type B, kind (ii) | 1,944 | none |
| type B, kind (iii) | 3,483 | none |
| type B, kind (iv) | 1,944 | none |
| type B, not among the 384 patterns | **0** | |
| no common plane | **0** | |

So every node that (R) leaves is a completion of a class-only node of kind (ii), (iii) or (iv), which Section 2 closes at 4725.

Cross-check with the reductions agent's `test_R` (`ruleR_nodes.py`, all planes, own class test): 1,160 sample nodes of the generic flats (12 roots at stride 97, every 150th node): both close 1,160 of 1,160. All 10,854 nodes of the special flats: agreement on 10,854 (3,483 closed by both, 7,371 by neither). Disagreements: 0.

(A first version of my classifier reported 610 nodes as "not among the 384": an array bound for block ids $\ge8$ in the canonical form. Found by working one node by hand; after the correction every node is classified. The counts of rule (R) were not affected.)

Side number: the tie rule (T) of Theorem 9 would drop 2,641,051 of the 19,255,274 nodes (13.7%).

### 3.2 Lower lists

Not finished when this file was written: a sample of roots of the 4,605 list (set-up of my frame tables for that list still running). (L1) to (L3) hold on that list and on the 37,935 list (Section 1), so by Lemma S2 the same picture is expected.

## 4. Search for a counterexample [search]

Program `h6search.cpp`: for a node, local search over **all** completions (a free label may go into any existing block or a new one; pairs allowed; at most 13 blocks), moves of one label and of the two labels of a direction, best improvement, restarts from random completions; the score $F/2^k$ is compared exactly; "above 4725" is the integer test $128F>5670\cdot2^k$.

| nodes | restarts per node | best value found per node | nodes reaching exactly 4725 | above 4725 |
|---|---|---|---|---|
| positive control: 660 nodes that contain a planted partition (the 330 partitions of Verifier 2's planted set as transported to a root, each with two random second hyperplanes, the labels outside $T_{32}\cup T_w$ freed) | 60 | the planted value is reached or exceeded on 660 of 660 | 420 | 0 |
| 1,160 real two-member nodes on generic flats (12 roots at stride 97, every 150th node) | 100 | 4711.67 to 4725 | 48 | 0 |
| 3,618 real two-member nodes on the special flats (every third of the 10,854): kind (i), 1,205 nodes | 60 | 4724.17 or 4725 | 482 | 0 |
| kind (ii), 650 nodes | 60 | 4702.92 to 4714.1667 | 0 | 0 |
| kind (iii), 1,102 nodes | 60 | 4575 on every node | 0 | 0 |
| kind (iv), 661 nodes | 60 | 4708.33 to 4714.1667 | 0 | 0 |
| the 384 class-only nodes of type B: (i) | 60 | 4725 on all 96 | 96 | 0 |
| (ii) | 60 | 4714.1667 ($F=5657$, $k=7$) on 95, 4711.67 on 1 | 0 | 0 |
| (iii) | 60 | 4575 on all 96 | 0 | 0 |
| (iv) | 60 | 4714.1667 on all 96 | 0 | 0 |
| the 128 twisted class-only nodes (Section 6) | 100 | at most 4650 | 0 | 0 |

Every best completion found is pair-free. Reading against the bounds of Section 2: attained for orbit (i); 5.02 below the bound for (iii) ($\frac{14179735}{3096}=4580.018$ of the addenda); 2.52 below for (iv) (4716.688); 10.83 below 4725 for (ii). The values for (ii) and (iv) are higher than the 4680.21 and 4664.58 of `climb_node.py`, and than the 4703.75 of my earlier Section-4 search (which only looked at completions with a third list member).

Earlier data that bear on the claim (reported before, same conclusion): the Section-4 search below the 38 open two-member nodes of 20 roots (184,112 nodes) produced 1,496 complete pair-free partitions with exactly three list-image hyperplanes, largest $13440H_6=4703.75$; the planted set contains the affine optima with $13440H_6=4725$, none larger.

## 5. Proposition T [exact]

Program `trichotomy.cpp` (4 s), written from the statement. $w_0=32$, $w_1=16$; side $i$ = the labels with $a\cdot w_i=0$, point space $\mathbb F_2^6/\langle w_i\rangle$ (representatives with the bit of $w_i$ equal to 0), 1,240 planes per side (asserted). For every pair of planes and every pair of tops: a label of $G$ that is a class label on both sides identifies the block of its class on side 0 with the block of its class on side 1; the pair of tops is consistent if no two different blocks of one side become identified (equivalently: in the $3\times3$ incidence matrix of the blocks every row and column has at most one entry). Types by the set definitions of the statement ($A_i$ = preimage of $\pi_i$, $D_i=\operatorname{dir}A_i$ as sets of points).

| type | configurations | consistent pairs of tops |
|---|---|---|
| (A): $w_1\notin D_0$, $w_0\notin D_1$, $A_0+\langle w_1\rangle=A_1+\langle w_0\rangle$ | 8,960 | exactly 8 in each; every $t_0$ has exactly one $t_1$ |
| (B): $A_0=A_1$ | 120 | all 64 in each |
| (T): $w_1\in D_0$, $w_0\in D_1$, $D_0\ne D_1$, $A_0\cap A_1\ne\varnothing$ | 3,360 | all 64 in each |
| none of the three | 1,525,160 | 0 in each |

No configuration satisfies two of the three definitions. Total 1,537,600. These are the author's numbers.

## 6. Proposition R4: the 128 twisted class-only nodes [exact]

**Own closing.** `typeB.cpp` with `FAMILY=T`: the 128 nodes rebuilt from the text ($w_0=1$, $w_1=2$, $d_0=4$, $d_1=8$, $p=0$; root side: $a\cdot w_0=0$, $(a\cdot w_1,a\cdot d_0)\ne(0,0)$, class $(a\cdot w_1,a\cdot d_0,b)$; second side: $a\cdot w_1=0$, $(a\cdot w_0,a\cdot d_1)\ne(0,0)$, class $(a\cdot w_0,a\cdot d_1,b)$; $X_\gamma$ contains the class $(0,1,\gamma)$ of both sides and the class that $t_i$ joins to it; the other two classes of side $i$ in $Z_i$; asserted: 44 directions placed, and the two sides agree on the labels of the four common directions). Each node separately, threshold 4725, integer verdicts, 2 s:

| group | nodes | closed by | my numbers | author |
|---|---|---|---|---|
| united, $t_0$ or $t_1$ not even | 48 | direct bound at the node | best of 32 rounds $\frac{13660}3=4553.33$ (at the first round below 4725: $\frac{13840}3$) | 4553.33 |
| united, $t_0$ and $t_1$ even | 16 | free-direction tree | each tree 21 inner nodes, 423 leaves, deepest chain 3; largest leaf bound at the closing round $\frac{14174}3=4724.67$, best of 32 rounds $\frac{877985}{186}=4720.35$; at the node itself $\frac{14300}3=4766.67$ | 21 / 423; $\frac{42520}9=4724.44$; 4766.67 |
| split, $t_0$ or $t_1$ not even | 48 | direct bound at the node | best of 32 rounds 4650 (first round below 4725: 4720) | 4650 |
| split, $t_0$ and $t_1$ even | 16 | direct bound at the node | $\frac{14110}3=4703.33$ | 4703.33 |

All 128 closed. Rule (R) closes none of them (all 10,416 planes), as expected.

**The author's files.** My checker `treecheck.cpp` (written from Section 4a.2 of `d6-light.md` and the format description in `pb_README.txt`): for a branched node it generates the $k^2+k+1$ pair-free placements of the direction itself, renumbers the blocks of each child by first appearance and looks the child up by its block string; for a leaf it recomputes $P_z$, $P^*_z$, $g_z$ for all $2^k\cdot64$ pairs, checks (C1) and (C2), computes $L_a$ over **all** placements and $N$, and compares $3360+\frac{80N}{3\cdot2^kW}$ with 4725 in integers.

- `reductions/twisted-nodes-4725.zip`: 128 files, all valid at 4725; 112 single certificates, 16 trees with 21 inner nodes and 423 leaves; in total 336 inner nodes and 6,880 leaves; largest leaf bound $\frac{42520}9=4724.444$; stated $N$ and `sumPstar` equal to my recomputed values at every leaf. Each of my 128 nodes is the root of exactly one file and no file has another root.
- `reductions/typeB-split-tree-4725.zip`: see Section 2.

**Local search inside the twisted nodes** (100 restarts each): united, not both even: 4553.3333 on all 48 (equal to the bound: sharp); united, both even: 4650 on all 16; split, not both even: 4650 on all 48 (equal to the bound: sharp); split, both even: 4623.3333 on all 16. Above 4725: 0.

## 7. Wording points (none changes a result)

1. Tree files: the block string of the root occurs twice, as `NODE 1` (with a certificate above 4725 and no `BRANCH` line) and as `NODE 2` (with the `BRANCH` line). Read literally ("the first NODE is the root; a node without BRANCH line needs a certificate $\le$ TAU") the root fails. A checker has to treat a block string as branched if any entry with that string has a `BRANCH` line. My first pass rejected the 16 tree files for this reason.
2. Proposition T, [computed] paragraph: "blocks of the two sides that share a label" has to be read as: labels of $G$ that are class labels on both sides. A label that is a class label on one side and a sub-label on the other gives no identification. With this reading my counts equal the author's.
3. Proposition T states "exactly one of the following holds"; the exhaustion shows that a consistent pair of tops (a necessary condition for $P$) exists only in the three types, and that the three definitions exclude each other. That is what Theorem W2 uses.
4. Proposition R4, table: the bounds 4553.33, 4650, 4703.33 are those of the certificates in the files (best round). A program that stops at the first round below the threshold sees other numbers (4613.33, 4720, 4703.33). No conflict.
5. Section 4.3, orbit (i): rule (R) "applies to the representative". For 72 of the 96 nodes of the orbit the plane that works is not the reference plane; the statement is correct through the orbit argument, and my program finds such a plane for each of them directly.

## 8. The route by direct bounds, for comparison [exact, partial]

The closure run of the prototype at $\tau=\frac{65813263}{13888}$ with rule (D) at every node (16 rounds, then 128) was paused when the structure theorem arrived: 312 of 1,161 roots done, 8,345,528 nodes (node counts per root identical to the run of Section 3), (S) closes 0, (D) closes 8,345,412, 116 nodes open ($\beta$ 4767.07 to 4768.20), all 116 closed by the sum test with level-5 direct bounds as caps and also by a free-direction tree (2,090 to 9,158 children); above $\tau$: 0. Matched by block string with the classification of Section 3, **all 116 open nodes are of kind (ii)**. Mean 1.65 ms thread time per node with (D) against 0.03 ms with (R).

A second run (rule (R) first, (D) only on the nodes that (R) leaves; 754 of 1,161 roots when paused) gives rule (D) at $\tau$ by kind:

| kind | nodes | (D) at $\tau=4738.858$ | $\beta$ (at the round where the run stops) |
|---|---|---|---|
| (ii) | 419 | open on all | 4763.38 to 4768.20 |
| (iii) | 2,258 | closes all | 4680.40 to 4680.49 |
| (iv) | 418 | closes all | 4732.90 to 4738.82 |

So the nodes that the direct bound leaves open are exactly those of kind (ii), which is the kind for which Proposition R3 needs a tree.

## 9. Files

`designs/tests/structure-theorem-data.zip`:

- sources: `lcheck.cpp`, `typeB.cpp`, `fpbound.hpp`, `treecheck.cpp`, `trichotomy.cpp`, `classify_nodes.cpp`, `h6search.cpp`, `d6pair.cpp`, `glue_core.cpp`, `summarize_R.py`, `xcheck_testR.py`, `mk_control.py`, `control_stats.py`; build lines and command lines in `BUILD.txt`;
- Section 1: `lcheck_*.out`;
- Section 2: `typeB_r32.out`, `typeB_r32.err` (one line per node with its block string and verdict), `treecheck_typeB_split.out`;
- Section 3: `spec.out`, `spec.perroot` (per root and per flat: nodes, closed by (R)), `spec.nodes` (the 10,854 nodes of the special flats with their (R) flag), `spec.classify.out`, `spec.kinds.txt`, `spec.xcheck.out`, `xcheck_generic.out`;
- Section 4: `control_nodes.txt`, `control.out`, `generic_nodes.txt`, `generic.out`, `classonly_nodes.txt`, `classonly.out`, `special.out`, `twisted.out` (per node the best completion found, with its block string);
- Section 5: `trichotomy.out`;
- Section 6: `twisted_r32.out`, `twisted_r32.err`, `twisted_nodes_designs.txt`, `treecheck_twisted.out`.
