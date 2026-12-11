# Verifier 2: Theorem D (members of kind D), its 178 class nodes, the tree rule for free labels, the kind test

Author: Verifier 2 (independent check; own programs, exact arithmetic only). Version 3, 2026-11-12 (version 3: all 1,013 children closed, Section 7a; Corollary S7 of the addenda checked, Section 6a; version 2: Sections 7a, 7b, the rules (S) and (R), checker `treechk5`; the rest is version 1).
Labels: **proven** (I re-derived the proof), **computed (exact)** (my own program, integers only), **data** (a file of another agent used as input, not as evidence), **not checked**.

Units: $13440\,H$. $M=\frac{2351283}{496}$. "Pair-free": the two labels of a direction are never in one block. Label $(a,b)$ has index $2(a-1)+b$; the partner of a label is the other label of its direction.

## 0. Verdicts

| object | verdict |
|---|---|
| `structure/universal-nodes-D.md`, Theorem D as first stated ((DT) 33, (QD) 21, (DD) 124 nodes) | **VERIFIED** (Steps 1 to 7 proven; the three enumerations, the classes and the exchange reduction computed by my own programs) |
| the same note, version 2: sharper form (no free label in its home block), Section 2 and Steps 6, 7 | **VERIFIED** ((D2) transfers to the class nodes: free label to free label, home block to home block) |
| statement (G$_D$) of Section 6 below, replacing (G) | **proven**, given the inputs listed there; input 7 (the trees of the 178 nodes) is verified at 4725 |
| `designs/kindD-tree-rules.md`, rule (L) | **NO OBJECTION** (proven); the 1,013 children **VERIFIED** (regenerated from my own data, equal to the designs agent's lists) |
| `designs/tests/kindD-sample-certificate.zip`: trees of the four children of DT nodes 6 and 13 at 4725 | **VERIFIED**; so DT nodes 6 and 13 are closed at 4725 |
| trees of the 1,013 children at 4725 | **all 1,013 children VERIFIED closed** by my checker (Section 7a): 975 with rules (D), (F), 9 more with (D), (F) on large trees, 29 with (D), (F), (R); so all 178 class nodes are closed: (T178) holds |
| `reductions/d6-shallow-addenda.md` text version 8, Section 4.12 (Corollary S7, Proposition R6) | **VERIFIED** as a proof (Section 6a) |
| `reductions/rule-R-record.md` version 1, Sections 1 to 3 | **VERIFIED**; test vectors V1 to V6 agree |
| symmetry rule (S) for trees | **sound** (proven); in my checker, with controls (Section 7b) |
| plane rule (R) on a sub-node (Theorem R as a leaf rule) | **sound** (proven); in my checker, with controls (Section 7b) |
| kind test (third test of my `rectest`) | agrees with the structure agent's reference counts on 68,187 + 1,637 orbits; controls pass |

No error was found. What I did not check is listed in Section 10.

## 1. Files checked (sha256 confirmed on my copy)

| file | sha256 |
|---|---|
| `structure/universal-nodes-D.md` version 1, version 2 | bb276bf6...0981, c79b9b66b925c95809786218179a5edf7612452e170c5ae356f48e5ffb8d3697 |
| `structure/universal-nodes-D.zip` version 1, version 2 | cb822463...60d7, 97c1462e7bb73afc52e49e65c5c7fe4706f0ba3b08f773774ef34666bfdfa3ce |
| `d_top_classes.nodes.txt` (33 lines), `bstar_d_classes.nodes.txt` (21), `d_d_classes.nodes.txt` (124); the same in both versions | 979b09cb...56b2, 2c6ae458...f876, 78e911ac...6b21 |
| `structure/kind-test.zip`, `structure/kindD-orbits.zip` | c7a05502...7ea1, 5d546587...747e |
| `designs/kindD-tree-rules.md` | 37d86c792b9d509914d07a290cfae3f2282dc05eb47bc5fbecae4e45e16ebaba |
| `designs/tests/kindD-sample-certificate.zip` | 42232d751c2c8eff1b32e701eb21af4179bf9457fec2a5066d4a61d3579115cb |

Programs of other agents were not used as evidence. One of them was run to produce data for a comparison: `dpat6 DD` of the structure agent (its list of 2,345,472 cases is not in the archive).

## 2. Definitions and proof steps (**proven**, re-derived)

Kind D for $(\rho,t,l)$ at level 5: (D1) for each of the three pairs of the top $t$ of the plane $\rho$, its class labels other than $l$ lie in one block, and the three blocks are different; (D2) $l$ is not in its home block (the block of the 15 other labels of its pair).

- (D1) together with "$l$ in its home block" is, word for word, top-blind for $(\rho,t)$. So a restriction that satisfies (D1) is top-blind or of kind D, and "kind D" always includes (D2).
- Kind D is invariant under $G_5$: an affine bijection maps planes to planes, traces to traces, classes to classes of the same type relation; the exchange complements all traces.
- *Step 1.* The stabiliser of a hyperplane in $G_6$ induces all of $G_5$ on its labels. The 48 maps of a plane permute the 8 tops; 6 of them fix the reference top (computed), so the action is transitive. For $c<32$, $c\cdot w=1$, the map $x\mapsto x+(c\cdot x)32$ sends the label $(a,b)$ to $(a+(a\cdot32)c,b)$: it fixes every label of $T_{32}$ and takes $T_w$ to $T_{w-32}$. Correct.
- *Steps 2, 3.* $\sigma$ is a partial injection (the blocks of each pattern are different blocks of $P$). Conditions 1 and 2 are necessary; only necessity is used.
- *Step 4.* The cases left out have the free label of a D member in its home block; excluded by (D2). Correct, and this is the only place where (D2) is needed for the list.
- *Step 5.* The node places only labels forced by the two patterns, and two node blocks are equal iff the blocks of $P$ are. Correct.
- *Step 6 (version 2).* The class maps fix $T_{32}$ and the reference pattern, so they act on cases: the image of a case is a case in reference position whose node is the image of the node, whose free labels are the images of the free labels, and whose home blocks are the images of the home blocks. Since no two cases have the same node, classes of nodes are classes of cases. Correct.
- *Step 7.* Used only in the form "each of the 195 class nodes is the image under an element of $G_6$ of one of the 124, free labels and home blocks corresponding"; this I verified by a search that does not use the structure agent's exchange map (Section 5).

## 3. The enumeration (**computed (exact)**, `dpat_own.cpp`)

Written from the definitions (reference plane $\{0,1,2,3\}$ and top on $T_{32}$, respectively the pattern $\pi_0$; for $g=1,\dots,31$ all 1,240 planes of $\mathbb F_2^6/\langle g\rangle$, found as distinct sets of six classes; 8 tops; 48 free labels per D member; all partial injections; conditions 1, 2; omission of Step 4).

| mode | tested | consistent cases | left out by Step 4 | per $g$ | by (placed labels, blocks) |
|---|---|---|---|---|---|
| DT | 14,760,960 | 60,672 | 16,896 | $g=1,2,3$: 18,432 each; other $g$: 192 | (71,3) 5,376; (79,3) 768; (79,4) 768; (87,3) 26,880; (87,4) 26,880 |
| QD | 14,760,960 | 4,608 | 1,536 | $g=8,12,24,28$: 192; $g=16,20$: 1,920 | (71,4) 768; (87,4) 2,560; (87,5) 1,280 |
| DD | 708,526,080 | 2,345,472 | 1,377,792 | $g=1,2,3$: 737,024 each; other $g$: 4,800 | (70,3) 129,024; (71,3) 5,376; (78,3) 24,576; (78,4) 24,576; (79,3) 384; (79,4) 384; (86,3) 1,075,200; (86,4) 1,075,200; (87,3) 5,376; (87,4) 5,376 |
| TT (parents) | 307,520 | 1,616 | 0 | $g=1,2,3$: 464; other $g$: 8 | (72,3) 224; (80,3) 24; (80,4) 24; (88,3) 672; (88,4) 672 |
| QT (parents) | 307,520 | 128 | 0 | $g=8,12,24,28$: 8; $g=16,20$: 48 | (72,4) 32; (88,4) 64; (88,5) 32 |

- In no consistent case is a free label placed by the other member; in no case of DD with $l=l'$ do the two home blocks differ.
- No two cases have the same node string (60,672, 4,608, 2,345,472, 1,616, 128 distinct strings).
- My lists equal the structure agent's lists as sets of ($g$, $l$, $l'$, node with blocks renamed by first appearance): DT and QD against the published files; DD against the list written by `dpat6 DD` (2,345,472 lines; the two sorted files of normalised lines are byte-identical).
- My 128 QT nodes are the 128 triples of Theorem UV of my earlier program (`uv_own.txt`).

## 4. Classes (**computed (exact)**)

**My own maps** (23 generators fixing $T_{32}$ and the reference plane and top: 6 maps $x\mapsto x+(c\cdot x+s)32$, 12 shears, 5 symmetries of the top; each applied as a permutation of the 126 labels computed from the point sets, followed by the map of Step 1 when needed): every image of a listed node is a listed node (DT 1,395,456 images, DD 53,945,856, TT 37,168; 0 outside), and its case has the same hyperplane and exactly the images of the free labels as free labels (0 exceptions).
Classes: DT 33 (192 $\times$ 8, 1,344 $\times$ 8, 2,688 $\times$ 16, 5,376 $\times$ 1); DD 195 (192 $\times$ 4, 1,344 $\times$ 8, 1,536 $\times$ 32, 5,376 $\times$ 17, 10,752 $\times$ 64, 21,504 $\times$ 70); TT 13.

**Exhaustive search in $G_6$** (`ucover.cpp`: backtracking over the images of a basis; every map found is re-applied label by label by a separate routine; a node with a direction of which one label is placed is handled label by label):

| targets | universal nodes | result |
|---|---|---|
| my 33 DT class representatives | the 33 published DT nodes | each equivalent to exactly one; all 33 hit once |
| my 4,608 QD nodes (all cases) | the 21 published QD nodes | each contains an image of exactly one; 256 $\times$ 15 + 128 $\times$ 6 |
| my 195 DD class representatives | the 124 published DD nodes | each equivalent to exactly one; 53 published nodes hit by one class, 71 by two |
| the 178 published nodes | the 178 published nodes | no two different nodes with equal numbers of placed labels and blocks are equivalent: the 178 are pairwise inequivalent |

So the reduction $195\to124$ holds. With Section 3 this gives Theorem D as first stated: every case node is an image under $G_6$ of its class representative (my maps), and that is an image of a published node.

**The 178 published lines** are literally nodes of cases of my lists, with the same $g$ and the same free labels (33 of 33, 21 of 21, 124 of 124). Hence they place only labels forced by the two patterns and leave the free labels unplaced. In every node the partner of each free label is placed (33 + 21 + 237 free labels; 11 DD nodes have $l=l'$), and never in the home block.

Side result: each of the 33 DT nodes contains an image of a DD node (181 containments, 113 DD nodes involved). This is of no use for the trees: in a completion of the DT node one free label of the DD node is in its home block.

## 5. The sharper form: (D2) transfers to the class nodes (**computed (exact)**; argument **proven**)

For every case my program also writes the *parent*: the node with each free label written into its home block and marked. A map of $G_6$ between two parents that respects blocks and marks takes node to node, free label to free label, home block to home block. `ucover2.cpp` is the exhaustive search with marks (the map found is re-applied label by label, marks included; in every hit both sides have the same numbers of placed labels, blocks and marks, so the map is a bijection of the placed labels).

| targets (marked parents) | universal nodes (marked parents of the published nodes, taken from my lists) | result |
|---|---|---|
| my 33 DT class representatives | 33 | each corresponds to exactly one |
| my 4,608 QD cases | 21 | each corresponds to exactly one; 256 $\times$ 15 + 128 $\times$ 6 |
| my 195 DD class representatives | 124 | each corresponds to exactly one; 53 hit once, 71 twice |

Together with "the image case has the images of the free labels as free labels" under my maps (Section 4), this is the sharper form: **$P$ is a completion of $\varphi(N)$ for a class node $N$ and a $\varphi\in G_6$ such that no free label of $N$ lies, after $\varphi$, in its home block.**

The fields `first_free_home`, `second_free_home` of the version-2 `.idx` files equal my home blocks on all 33 + 21 + 248 entries.

**Home cases.** Logically nothing has to be covered: a restriction of kind D satisfies (D2) by definition; if a free label is in its home block, that restriction is top-blind for the same plane and top, and the pair of restrictions falls under Theorem W2, Theorem UV or (DT) applied to $P$ itself. As a cross-check at the level of nodes, literally on my lists:

- DT case with the free label at home = node of a TT case: 60,672 of 60,672 (all 1,616 TT cases occur);
- QD case with the free label at home = node of a QT case: 4,608 of 4,608 (all 128 occur);
- DD case with both free labels at home = node of a TT case: 2,345,472 of 2,345,472;
- DD case with $l'$ at home and $l$ free = node of a DT case with free label $l$: 2,328,576 of 2,328,576 (the cases with $l\ne l'$);
- DD with $l$ at home and $l'$ free, for my 195 representatives and the 124 published nodes (295 nodes with $l\ne l'$): corresponds, with marks, to exactly one of the 33 DT nodes, 295 of 295; the same for the other variant.

## 6. The statement that replaces (G) (**proven**, given the inputs)

**(G$_D$)** Let $f<M$ and $\tau=\max\big(4725,\frac{M+62f}{63}\big)$. Assume (CERT$'_f$) with a recorded set in which every recorded partition is top-blind, or passes the $\bar Q$ test, or is of kind D. Assume the 19 trees of (G) and, for each of the 178 class nodes $N$: $13440H_6(P)\le\tau$ for every pair-free completion $P$ of $N$ in which no free label of $N$ lies in its home block. Then $K_6(P)\le\tau$ for every pair-free partition $P$ of level 6, and $V_2\le\tau/13440$.

*Proof.* As for (G): a pair-free $P$ with $K_6(P)>\tau$ has hyperplanes $T_0\ne T_1$ with $K_5(P|_{T_i})>f$; each restriction is pair-free and is top-blind or equivalent to a recorded partition, so it has at least one of the kinds TOP, QBAR, D (all three are invariant under $G_5$ and under transports). Choose one kind for each restriction. TOP, TOP: Theorem W2. QBAR, TOP: Theorem UV and the 5 trees. QBAR, QBAR: Theorem PP and the 14 trees. D, TOP; QBAR, D; D, D: Theorem D in the sharper form gives $\varphi$ and $N$ such that $\varphi^{-1}(P)$ is a pair-free completion of $N$ with no free label in its home block; $H_6$ is invariant under $G_6$. In every case $13440H_6(P)\le\tau$, and $K_6\le13440H_6$: a contradiction. $\square$

Delicate points.
1. The case analysis is exhaustive iff the kind test gives NONE on no recorded line. A restriction that has two kinds at once does no harm: each theorem needs only its own hypothesis, and any choice works.
2. The test must check (D2), not only (D1). (A line with (D1) and without (D2) is top-blind for the same plane and is reported as TOP.)
3. (D2) is not part of a node. The trees may leave out the completions with a free label at home only because the conclusion of Theorem D excludes them; this is why the sharper form, with classes that respect free labels and home blocks, is needed (Section 5).
4. Every one of the 178 nodes has a direction of which exactly one label is placed. The leaf bound (Theorem 5 of `d6-light.md`) is stated for nodes whose directions are fully placed or fully free; it must not be applied to such a node. With rule (L) of Section 7 it never is.

Inputs, complete list: 1. (CERT$'_f$) in the strict form for the run at $f$. 2. The kind test on every recorded line, no NONE, by two programs; one-sided as in (G). 3. (MAX). 4. Theorem W2. 5. Theorems PP and UV. 6. Theorem D, sharper form (this report). 7. Trees for pair-free completions: the 19 at 4725 (verified earlier) and the 178 nodes at $\tau$, i.e. their 1,013 children of Section 7 (verified at 4725 for all 1,013 children, Section 7a). 8. The reduction to pair-free partitions and $V_2\le\max H$ as in Corollary S4$'$.

Numbers (**computed (exact)**): $\frac{M+62f}{63}\le4725$ iff $f\le\frac{145295517}{30752}=4724.750163$. At $f=4725$: $\tau=\frac{147654483}{31248}=4725.2459$, $\tau/13440=0.351581$.

## 6a. Corollary S7 of the addenda (text version 8, Section 4.12; sha256 299e3fc1...16e9): **verified**

Section 4.12 of `reductions/d6-shallow-addenda.md` contains kind D, Theorem D in the sharper form, (T178$_\tau$), rule (L), rule (R) on a sub-node, Proposition R6 and Corollary S7, which is statement (G$_D$) with the hypotheses (MAX), (CERT$'_f$) in the strict form, (QBD), (T19), (T178$_\tau$). Read as a proof (**proven**, re-derived):

- Steps 1 and 2 of Corollary S6 give $T_0\ne T_1$ with $K_5(P|_{T_i})>f$ strictly, each restriction pair-free and top-blind or the image of a recorded partition under $G_5$ and a transport. With (QBD) and the invariance of the three properties, each restriction has a property T, Q or D.
- The six unordered pairs are all treated: T, T by Theorem W2; Q, T by Theorem UV with (T19); Q, Q by Theorem PP with (T19); D, T; Q, D; D, D by Theorem D with (T178$_\tau$): $P'=\varphi^{-1}(P)$ is pair-free and a completion of $N$ with no free label at home, $H_6(P)=H_6(P')$. A restriction with several properties: any choice works.
- Rule (L) and rule (R) as stated there are the rules verified in Sections 7 and 7b. Proposition R6 ((T178)) is verified independently in Section 7a with the other generator.
- The eight-row input table is complete.

What the runs and tests must deliver. (1) (CERT$'_f$) exactly in the form "every pair-free $Q$ with $K_5(Q)>f$ is top-blind or $G_5$-equivalent to an element of $\mathcal R'_f$": the run must record exactly the leaves with $K_5>f$. (2) (QBD) is one-sided and must be tested on the same set $\mathcal R'_f$ for which (CERT$'_f$) is asserted; if that set is a file of orbit representatives, the reduction of the recorded leaves to the representatives (exact equivalence under $G_5$) belongs to input 1. (3) Of the kind test only "at least one property per line" is needed. Since a line with (D1) for some (plane, top, label) is top-blind or of kind D, (QBD) is equivalent to "top-blind, or $\bar Q$, or (D1) for some triple"; the verdict does not depend on how a test program treats (D2).

Numbers: at $f=\frac{18899}4$, $\frac{M+62f}{63}=\frac{147646795}{31248}=4724.99984<4725$, so $\tau=4725$ and the bound is $\frac{45}{128}$.

Remarks on the text, not blocking: "keep a bound (F) of $\frac{14200}3$" should read "bound (D)"; the sentence that rule (R) can apply only below 16 of the 178 nodes is the structure agent's computation, not checked by me and not used (it agrees with where (R) leaves occur in the trees of both generators); the inner-node and leaf totals of the table of Proposition R6 are those of the reductions agent's trees and were not recomputed by me.

## 7. Trees for the 178 nodes: rule (L) (`designs/kindD-tree-rules.md`)

Statement to be certified for a class node $N$: $13440H_6(P)\le\tau$ for every pair-free completion $P$ of $N$ in which no free label lies in its home block.

**Rule (L): proven.** Let $l$ be a free label, $p$ the block of its partner, $h$ its home block. In such a $P$, the block of $P$ that contains $l$ contains the placed labels of at most one block $j$ of the node (a completion does not unite two node blocks); $j\ne p$ because $P$ is pair-free, $j\ne h$ by hypothesis; otherwise $l$ is in a block without placed labels. So the children "$l$ in an old block other than $p$ and $h$" and "$l$ in a new block" are exhaustive. For two free labels the rule is applied to the second label at every child; the new block of the first label is then an old block. For $l=l'$ there is one free label with one home block. After that every direction is fully placed or fully free and the ordinary rules apply to each child as a root. Closed at 4725 implies closed at every $\tau\ge4725$.

**Children: computed (exact)**, `dchildren.py`, from my own marked parents (so the free labels and home blocks are mine, not the `.idx` fields); the program also checks for all 178 nodes that the directions with exactly one placed label are exactly those of the free labels and that the partner is placed outside the home block.

| file | class nodes | children | children per node |
|---|---|---|---|
| DT | 33 | 82 | 2 (17 nodes), 3 (16) |
| QD | 21 | 69 | 3 (15), 4 (6) |
| DD | 124 | 862 | 2 (6), 3 (5), 5 (59), 10 (54) |

1,013 in all. For every class node my set of child nodes equals the set in the designs agent's `children_DT.txt`, `children_QD.txt`, `children_DD.txt` (0 nodes differ).

**Sample trees: computed (exact)**, my unchanged checker `treechk2`, roots = my own children, $\tau=4725$:

| child | inner nodes | leaves | largest leaf bound | result |
|---|---|---|---|---|
| DT 6, free label in the other block of its top | 14 | 235 | 4725 | closed |
| DT 6, free label in a new block | 21 | 523 | 4725 | closed |
| DT 13, free label in the other block of its top | 9 | 159 | $\frac{14170}{3}$ | closed |
| DT 13, free label in a new block | 24 | 603 | 4725 | closed |

No failed, missing or invalid entry; every entry of the four files is used; the stated $N$ and $\sum P^*$ equal mine on every leaf.

**Stream checker `treechk3`** for trees too large for a file transfer: same rules and the same code for the leaf test as `treechk2`; one pass over standard input or over a list of files; every entry with weights is verified when it is read (in parallel), and only the table of block strings is kept. Validation: the four sample trees give the same counts; the 2.77 GB file of the class node $U^*$ read through a pipe gives root closed at 4725, 12,665 inner nodes, 475,249 leaves, depth 11, largest leaf bound 4725, stream sha256 579321bb...1e64, all as with the two-pass checker (49 s on 4 cores). Controls on a sample tree (`controls3.py`): one weight raised by 1 (60 of 60), a leaf entry removed (20 of 20), $W$ lowered by 1 (20 of 20), the branching direction replaced by a placed direction (9 of 9) or by another direction (9 of 9), $\tau=\frac{14169}{3}$, the class node with its free label unplaced as root, the other child as root, a leaf certificate offered for a node with a half-placed direction: in every case "not closed"; an unknown line type or a carriage return: format error.

### 7a. First pass over all 1,013 children (**computed (exact)**)

For every child the designs agent's generator `nclose` was run on my machine as a producer of a certificate (`nclose children_KIND.txt 4725 1 --line i --rounds 128 --cert -`), and its output was piped into my stream checker with **my** child as the root (`prechk.py`). The generator is not evidence; a child counts as closed only if my checker says so. Rules (D) and (F) only.

| file | children | closed at 4725 | not attempted | inner nodes | leaves | largest tree (leaves) | class nodes with all children closed |
|---|---|---|---|---|---|---|---|
| DT | 82 | 76 | 6 | 1,048 | 35,388 | 9,593 | 30 of 33 |
| QD | 69 | 60 | 9 | 20 | 582 | 61 | 18 of 21 |
| DD | 862 | 839 | 23 | 6,785 | 223,811 | 16,339 | 111 of 124 |
| all | 1,013 | 975 | 38 | 7,853 | 259,781 | | 159 of 178 |

1.42 GB of certificates; the largest leaf bound is 4725; no child that was attempted failed. Second generator: the 900 tree files of `reductions/kindD-closures.zip` (version 1, generator `pbb`) were also checked with my checker and my roots (`redchk.py`): 900 of 900 valid at 4725 (DT 71, QD 60, DD 769 children; 1,412 inner nodes, 35,484 leaves). The streams of the four sample children are byte-identical to the published sample files. The 38 children not attempted in this pass are those of `reductions/kindD-open-children.txt` (first version): with (D) and (F) alone their trees are large, or out of reach (the bound (D) stays at $\frac{14200}{3}$ on the nodes in which all class directions follow the top and only the 15 sub-directions of the plane are free). They are treated in the second pass below.

**Second pass: the 38 remaining children (computed (exact)).** Checker `treechk5` (rules (D), (F), (R)), roots = my children, generators run here as producers only.

*Designs agent's generator* (`designs/tests/kindD-ruleR.zip`, sha256 4cfb29de...f538): the nine QD children with (D), (F) (the streams are the same with and without `--ruleR`), the 29 DT and DD children with `nclose ... --ruleR --cert -`.

| kind | children | closed at 4725 | inner nodes | leaves closed by (D) | leaves closed by (R) | bytes of certificates |
|---|---|---|---|---|---|---|
| DT (nodes 0, 25, 30) | 6 | 6 | 983 | 30,740 | 44 | 183,066,526 |
| QD (nodes 0, 1, 2) | 9 | 9 | 49,309 | 1,963,743 | 0 | 14,153,639,587 |
| DD (13 nodes) | 23 | 23 | 5,136 | 187,287 | 56 | 1,535,251,420 |
| all | 38 | 38 | 55,428 | 2,181,770 | 100 | 15,871,957,533 |

All 38 streams are byte-identical to those of the designs agent's `table38.tsv` (same byte count and sha256), and the counts agree. The largest: QD node 1, free label in a new block: 562,539 leaves, 4,585,212,683 bytes, sha256 132b96ae...679e. DD node 120, both children: closed by (R) at the child itself.

**Result.** Every one of the 1,013 children is closed at 4725 by a certificate checked by my checker, which neither generator's author wrote: 975 in the first pass, 38 in the second. So for each of the 178 class nodes $N$: $13440H_6(P)\le4725$ for every pair-free completion $P$ of $N$ in which no free label of $N$ lies in its home block. This is (T178) of the addenda.

*Reductions agent's generator* (`reductions/kindD-closures.zip` version 2, sha256 657dd9b8...3fd2; `pbb` version 17 with `PBBRULER=1`), the 35 children of its `todo_closed_R.txt`: 35 of 35 closed by my checker with my roots (DT 6, QD 6, DD 23 children; 24,399 inner nodes, 839,621 leaves closed by (D), 100 by (R), 5,256,206,404 bytes), and all 35 streams are byte-identical to the package's `manifest.txt` (byte count and sha256; table `redpipe_r2.txt`). The 35 are the 38 children of the table above without the three children "free label in a new block" of QD nodes 0, 1, 2. They are disjoint from the 900 children of version 1, so 935 of the 1,013 children are closed by certificates of both generators on my checker. For the other 78 (DT 5, QD 3, DD 70) only the designs agent's generator was run through my checker; version 3 of the reductions agent's package (sha256 0369b452...0590) was not unpacked by me. This does not affect the result above: one valid certificate per child suffices.

### 7b. Two further rules

**Rule (S), symmetry: sound (proven).** What a tree certifies for a node is a property of the node alone, "every pair-free completion $P$ has $13440H_6(P)\le\tau$"; for $g\in G_6$, $P$ is a pair-free completion of $\nu$ iff $g(P)$ is one of $g(\nu)$, and $H_6$ is invariant. So $\nu$ is closed if $g(\nu)$ is; $g$ need not fix the root. The only danger is a circular justification. Since (F) increases the number of placed labels and (S) keeps it, a cycle can only consist of references; my checker evaluates closure depth-first and counts a node met again while its own closure is being evaluated as not closed on that path. Record: `SYM id L1 L2 L4 L8 L16 L32 u s` for $g(a,b)=(La,\,b+u\cdot a+s)$; the checker verifies that $L$ is a bijection of the directions and applies $g$ label by label. Controls (`controls4.py`): maps computed from point sets (affine map of the 64 points with or without the exchange; the parameters $(L,u,s)$ read off the label permutation and the formula confirmed on all 126 labels): root $h(R)$ with the record of $h^{-1}$ and the tree of $R$: closed, 20 of 20; chain of two: closed; two records referring to each other: not closed; the same with a second record that leads to the tree: closed; a wrong map, a non-bijective $L$, the identity: not closed; malformed records: format error; inside a tree, 8 pairs of equivalent leaves found by my exhaustive search, the leaf entry replaced by a reference: closed with one leaf less, and not closed when the entry of the target is removed; $\sum_z\max_xP_z(x)$ of random complete partitions is invariant under random $g$ (12 of 12). Rule (S) has not been needed so far.

**Rule (R), Theorem R on a sub-node: sound (proven).** Let $\nu$ be a node, $\pi=p+\langle u,v\rangle$ a plane and $D$ a set of class directions of $\pi$ such that both labels of every direction of $D$ are placed in $\nu$ and the labels of $D$ lie in exactly three blocks of $\nu$. The node $\mu$ formed by these labels satisfies the hypotheses of Theorem R of the addenda (Section 4.2, verified in `verification2/shallow-addenda-check.md`) with $c=48-|D|$, and every completion of $\nu$ is a completion of $\mu$. So if (R2) holds for $\mu$, every completion of $\nu$ has $13440H_6\le3360+\frac{160}3\big(\frac18\sum_zM_z+\frac{48-|D|}2+\frac{51}{32}\big)$. Points checked: a direction of $D$ must have both labels in $\mu$ (the step $P_{111}=0$ of the proof), so the direction of a free label is left out entirely; the class directions outside $D$ count as free for $\mu$ whatever $\nu$ does with them, because the proof uses only that such a direction is active with probability at most $\frac12$. If the directions of $D$ follow a top: each is active in exactly 4 of the 6 patterns and the active ones peak at one common point of the plane, so $\sum M_z=4|D|$ and the value is $\frac{|D|}2+\frac{48-|D|}2=24$, the bound exactly 4725; off the plane the full pattern cancels, so (R2) holds when at most 8 directions of the two active types are missing. No new input is needed beyond those of Theorem W2.
Checker (`treechk5`), record `RULER id p u v n a_1 ... a_n` of `reductions/rule-R-record.md` (version 1, sha256 0944c73e...70c6; its Sections 1 to 3 read as a statement: **verified**, no objection): $u\ne v$ non-zero; $n$ the number of directions; the $a_i$ strictly increasing class directions with both labels placed; exactly three blocks; $P_z$ from the labels of $D$ at all 64 points for the six patterns; (R2) at the 60 points off the plane; the bound compared with $\tau$ in integers. Controls (`controls5.py`) on the child "free label in a new block" of DT node 0: the node with all class directions following the top, $D$ = the 47 directions other than that of the free label: $\sum M_z=188$, bound exactly 4725; the child root itself (35 conforming directions): (R2) fails; the rule applies after 1 to 3 further conforming directions. Rejected: $D$ with the direction of the free label, with a sub-direction, with a repeated direction; another plane; $u=v$; a direction of $D$ with one label unplaced; directions placed against the top left in $D$. An independent implementation in Python agrees with the checker on validity and on the exact bound for 300 random nodes and records. Exact $13440H_6$ of 250 random completions of that node: at most 4699.17. The six test vectors of the note (`vectorsR.py`): V1, V2 valid with the stated $M_z$, the stated largest values off the plane and bound 4725; V3, V4, V5 (both variants) invalid; V6 not closed at $\frac{14174}3$: my checker and my Python implementation agree with the note on every vector. An invalid record means that the entry does not close its node (the weights of the same entry are not used).

## 8. The kind test (`rectest.cpp`, third test)

`rectest FILE withD`: per line, besides the fields of the first two tests, `kindD` = number of planes for which (D1) and (D2) hold, the first such plane, the free label, `dto=in|out` (free label in another block of its top or not), and `kind=TOP|QBAR|D|NONE` (first that applies); PASS iff the kind is not NONE.

**Computed (exact):** the designs agent's sample of the third kind (1,637 lines): all D, one plane each, `dto=out`; the structure agent's `expected_kindD_above4725.txt` (30,651 lines) and `expected_kindD_18899_4_to_4725.txt` (37,536 lines): all D, one plane each, `dto=out`, none top-blind, none passing the $\bar Q$ test; the 654 and the 8,085 orbits of B\*: QBAR; the 49,365 orbits of the list: TOP. These are the reference counts of the structure agent's tool.
Controls on 60 of the 30,651 orbits (`controlsD.py`): a random image under $G_5$: D (60 of 60); the free label moved to its home block: TOP; to the third block of its top: D with `dto=in`; to a new block: D; a second class label of the plane moved to a new block: NONE; a blind label of the plane moved to a new block: D.

**Closure rehearsal at $f=4725$** (a refutation test, not a proof), on the predicted recorded set = the 8,075 orbits of B\* and the 30,651 orbits of kind D (38,726 lines, pairwise inequivalent, all $K_5>4725$, smallest $\frac{4688139}{992}$): all one-label moves: 14,224,797 neighbours, 779,861 with $K_5>4725$, 311,387 distinct, 1,166 top-blind, 310,221 not top-blind and every one equivalent to a line of the set (group element verified), all 38,726 lines hit. Swaps and two-label moves at this floor were not run.

## 9. Rule (TB) of engine v7 (second reading; verdict sent earlier, recorded here)

`solvers/solvers-code-v7.zip` (sha256 c43e5779...ccb6). **No objection** to rule (TB) as implemented in `d5glue.cpp`: my own diff of version 5.1 against version 7 equals the diff in the package (224 lines); I checked where the rule acts (only at the entry of `directSolve`), the statement (SH) of the change notes, locality, and that `kExceeds` is strict. The node test `tbNode` (the lines of the source included verbatim as the object under test) was compared with my own test of "top-complete", written from Section 4.9 of the addenda and run over all 29,760 triples $(p,u,v)$: 305,840 nodes (131,696 positive, 174,144 negative), 0 disagreements, and every witness plane returned passes my test. Not checked: the acceptance scripts, (LM), the binaries.

## 10. Not checked

- (CERT$'_f$) for the runs at $f=4725$ and $f=\frac{18899}4$.
- Section 8 of `universal-nodes-D.md` (strong variant, 49 + 48 + 399 nodes) and Section 7 (the counts of known orbits of kind D), except what Section 8 above says about the two orbit files.
- That the predicted set at $f=4725$ is what a run records; (CERT$'_f$) for any run; the recorded sets of the runs B, F, G (not yet received).
- Section 7 of the current `designs/kindD-tree-rules.md` (17,411 bytes, sha256 af2033aa...47c6) as a text. Rule (L) was checked in the earlier version (sha256 37d86c79...baba); what Section 7 is about (rule (R) as a closing rule, the 38 children) is covered by Sections 7a and 7b above through my own checker.
- Section 4.13 of the addenda (text version 9, Corollary S8): not part of this report; verdict sent separately, report `verification2/omega-check.md` to follow.
- The structure agent's and the designs agent's programs (`dpat6`, `orbitsD`, `swapD`, `kind_test`, `kd_children.py`, `nclose`, `treecheck2`); their outputs were used as data.

## 11. Programs and logs (`verification2/theorem-D-check-code.zip`)

`dpat_own.cpp` (enumeration, classes, parents); `ucover.cpp`, `ucover2.cpp` (exhaustive search in $G_6$, without and with marks); `cmp_lists.py`, `cmp_big.py` (comparison of lists); `mk_univ_d.py`, `mk_univ_marked.py`, `member178.py`, `pairwise178.py`, `parents_chk.py`, `uc_summary.py`, `sigchk.py`; `dchildren.py`, `run_dchk.py` (rule (L), sample trees); `treechk2.cpp`, `treechk3.cpp`, `treechk4.cpp`, `treechk5.cpp` (stream checker with (D), (F), (S), (R)), `controls3.py`, `controls4.py`, `controls5.py`; `prechk.py`, `prechk_sum.py`, `redchk.py`, `redpipe.py`, `cmp38.py`, `vectorsR.py` and the result tables of both passes (one line per child with the byte count and sha256 of the stream); `rectest.cpp` (with the third test), `controlsD.py`; my lists of cases for DT, QD, TT, QT and of class representatives, the marked parents of the 178 nodes, my 1,013 children; all logs. Not included (size): my list of the 2,345,472 DD cases (650 MB; `dpat_own DD own_DD cases` writes it in 20 seconds).
