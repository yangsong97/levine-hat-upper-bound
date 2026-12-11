# Theorem E: class nodes for a level-6 partition with a restriction of kind E

Author: structure agent. Version 2 (2026-11-12, 14:14 UTC; version 2: wording of Sections 4 and 7 corrected after Verifier 2's check, no statement changed; version 1: 13:55 UTC). Status labels: **[proven]** (complete proof here), **[computed]** (exact; exhaustive at the level of patterns unless a sample is named), **[opinion]**. Companion of `structure/universal-nodes-D.md` (Theorem D) and `structure/lift-lemma.md` (Theorems PP, UV); same notation, same node format, same method. Nodes, programs, lists, logs: `structure/theorem-E-nodes.zip` (sha256 d77676025c1a671d3e0a256ba03f0260f6f46f74f5c2986757cdfdf107af6289); further logs and small scripts named below: `structure/theorem-E-logs.zip`. Checked by Verifier 2 (version 1: verified, no error, no gap; the trees are not part of that verdict; its written report is the reference).

## 0. Summary

Kind E is the kind of the 11 orbits at $K_5=\frac{4686459}{992}$ (`structure/new-kind-4724.md`): the partition is blind for one point hyperplane and is there a copy of the level-4 partition $Q_4^*$. Theorem E does for kind E what Theorem D does for kind D: a level-6 partition with a restriction of kind E on one hyperplane and a restriction that is top-blind, of kind D, a member of B\* or of kind E on a second hyperplane is a completion of a $G_6$-image of one of **80 class nodes** (ET 1, ED 6, EQ 13, EE 60). The reduction is proven (Section 3); the lists of cases and the classes are computed, by two independently written enumerations that agree case by case (Section 4).

The theorem covers every partition that passes the kind-E test, at any value of $K_5$. It does not cover the other kinds found below 4724.25 (Section 7).

## 1. Definitions

Labels, $G_D$, hyperplanes $T_w$, nodes, completions, top-blind, kind D ((D1), (D2)), member of B\* (system, pattern, mixture rule): as in `lift-lemma.md`, Section 1, and `universal-nodes-D.md`, Section 1. In particular a label $(a,b)$ is the function $x\mapsto a\cdot x+b$, an affine bijection $\phi$ of the points acts by $\ell\mapsto\ell\circ\phi^{-1}$, and $G_D$ contains the exchange $(a,b)\mapsto(a,b+1)$.

**$Q_4^*$.** The partition of the 30 labels of level 4 with the block string (label $(a,b)$ at position $2(a-1)+b$)
$$Q_4^*=\texttt{010123020404030515150525454535},$$
six blocks of sizes 8, 4, 3, 3, 4, 8 (blocks 0 to 5). **[computed]** $13440\,h_4(Q_4^*)=4774$; its stabiliser in $G_4$ (order 645,120) has order 4, so it has 161,280 images under $G_4$; under the affine maps alone (without the exchange) it has 80,640 images, and the exchanged partition is not among them (`swapcheck.py`; found independently by the reductions agent). So "image of $Q_4^*$" below always means: under the full group $G_4$, exchange included.

**Kind E (level 5).** Let $\Pi=\{x\in\mathbb F_2^5:d\cdot x=c\}$, $d\ne0$, be an affine hyperplane of the point space ("point hyperplane"). A label $(a,b)$ is constant on $\Pi$ iff $a=d$; the two labels $(d,0),(d,1)$ are the **sub-labels** of $\Pi$. The 60 other labels restrict to the 30 non-constant affine functions on $\Pi$, and each such function is the restriction of exactly two labels, $(a,b)$ and $(a+d,b+c)$ (they differ by $d\cdot x+c$, which vanishes on $\Pi$). Such a pair is a **class** of $\Pi$. A partition $Q$ of the 62 labels is **of kind E for $\Pi$** if

- **(E1)** the two labels of every class lie in one block of $Q$, and
- **(E2)** for an affine bijection $\iota:\mathbb F_2^4\to\Pi$, the partition $Q^\iota$ of the 30 labels of level 4 defined by "$\kappa\circ\iota$ and $\kappa'\circ\iota$ lie in one block iff the classes $\kappa,\kappa'$ lie in one block of $Q$" is an image of $Q_4^*$ under $G_4$.

Nothing is required of the two sub-labels. $Q$ is of kind E if it is of kind E for some $\Pi$.

**Lemma E0 [proven].** (a) (E2) does not depend on $\iota$. (b) Kind E is invariant under $G_5$. (c) If $Q$ is of kind E for $\Pi$, there is $\varphi\in G_5$ such that $\varphi(Q)$ is of kind E for $\Pi_0=\{x_4=0\}$ and, with $\iota_0(y)=y$ (the coordinates $x_0,\dots,x_3$), $\varphi(Q)^{\iota_0}=Q_4^*$: every label $(a,b)$ with $a\,\&\,15\ne0$ lies in the block of $\varphi(Q)$ with the number $Q_4^*[2((a\,\&\,15)-1)+b]$, and these are six different blocks.

*Proof.* (a) Another identification is $\iota'=\iota\circ\psi$ with $\psi$ an affine bijection of $\mathbb F_2^4$, and $\kappa\circ\iota'=(\kappa\circ\iota)\circ\psi$; so $Q^{\iota'}$ is the image of $Q^\iota$ under $\psi^{-1}\in G_4$. (b) An affine bijection $\phi$ takes $\Pi$ to the point hyperplane $\phi(\Pi)$, labels constant on $\Pi$ to labels constant on $\phi(\Pi)$, classes of $\Pi$ to classes of $\phi(\Pi)$, and with $\iota'=\phi\circ\iota$ the induced partition is unchanged: $(\kappa\circ\phi^{-1})\circ(\phi\circ\iota)=\kappa\circ\iota$. The exchange takes the class $\{(a,b),(a+d,b+c)\}$ to the class $\{(a,b+1),(a+d,b+c+1)\}$ of the same $\Pi$ and replaces $Q^\iota$ by its exchanged partition, again an image of $Q_4^*$ under $G_4$. (c) The affine bijections are transitive on the 62 point hyperplanes, so by (b) we may assume $\Pi=\Pi_0$. By (E2) and (a) there is $h\in G_4$ with $h(Q^{\iota_0})=Q_4^*$; $h$ is an affine bijection $\psi$ of $\mathbb F_2^4$, followed or not by the exchange. Let $\hat\psi(x)=(\psi(x_0,\dots,x_3),x_4)$ and $\varphi$ = $\hat\psi$ with the same exchange. $\hat\psi$ maps $\Pi_0$ to itself and acts on it as $\psi$, so $\varphi(Q)$ is of kind E for $\Pi_0$ with $\varphi(Q)^{\iota_0}=h(Q^{\iota_0})=Q_4^*$. The restriction of $(a,b)$ to $\Pi_0$ is the level-4 label $(a\,\&\,15,b)$. $\square$

So a partition of kind E is a $G_5$-image of a completion of the **reference pattern**: the 60 labels $(a,b)$, $a\,\&\,15\ne0$, in six blocks as $Q_4^*$ says (sizes 16, 8, 6, 6, 8, 16), the sub-labels $(16,0),(16,1)$ free.

**The test.** `etest.cpp` decides (E1), (E2) for a partition over all 62 pairs $(d,c)$, with a table of the 161,280 images. Selftest: 860 random $G_5$-images of the 43 partitions of the next paragraph are recognised, a top-blind partition is not.

**The pair-free partitions of kind E [computed].** In the reference pattern the two sub-labels can be placed pair-free in 43 ways (each in one of the six blocks or in a block of its own, not together). All 43 partitions have $K_5>4722$; they form 32 orbits:

| sub-labels | $13440H_5$ | $\omega_5$ | $K_5$ | placements | orbits |
|---|---|---|---|---|---|
| at least one alone | $\frac{293265}{62}=4730.0806$ | $\frac{41}{16}$ | $\frac{4686459}{992}=4724.2530$ | 13 | 11 |
| both in class blocks | $\frac{146580}{31}=4728.3871$ | $\frac{39}{16}$ | $\frac{4685061}{992}=4722.8438$ | 2 | 2 |
| | | $\frac52$ | $\frac{585615}{124}=4722.7016$ | 2 | 2 |
| | | $\frac{81}{32}$ | $\frac{9369699}{1984}=4722.6305$ | 8 | 4 |
| | | $\frac{41}{16}$ | $\frac{4684779}{992}=4722.5595$ | 10 | 9 |
| | | $\frac{83}{32}$ | $\frac{9369417}{1984}=4722.4884$ | 8 | 4 |

None of them is top-blind, of kind D or a member of B\* (`kind_test`: NONE on all 32 orbits), and none of the 148,690 orbits of kinds $\bar Q$, D above 4724 passes the E test. So above the strict floor $\frac{37484529}{7936}$ (run J) the kind-E orbits are the 11 with $\omega_5=\frac{41}{16}$; above 4722 they are 32 with $\omega_5\ge\frac{39}{16}$.

**Level 6.** $T_{32}$ = the labels with $a<32$, read as the labels of level 5. **Reference position of an E member on $T_{32}$:** the 60 labels $(a,b)$, $a<32$, $a\,\&\,15\ne0$, lie in the six different blocks $F_0,\dots,F_5$ of $P$ numbered by $Q_4^*[2((a\,\&\,15)-1)+b]$; sub-labels $(16,0),(16,1)$. This is the node $N_E$ (`e_universal.nodes.txt`; 60 placed labels).

## 2. Statement

**Theorem E [reduction proven in Section 3; lists of cases and classes computed, exhaustive at the level of patterns].** Let $P$ be a partition of the 126 labels of level 6 and $T\ne T'$ hyperplanes such that $P|_T$ is of kind E.

- **(ET)** If $P|_{T'}$ is top-blind, then $P$ is a completion of a $G_6$-image of the **one node** of `e_top_classes.nodes.txt`.
- **(ED)** If $P|_{T'}$ is of kind D ((D1), (D2) for some $(\rho',t',l')$), then $P$ is a completion of $\varphi(N)$ for one of the **6 nodes** $N$ of `e_d_classes.nodes.txt` and a $\varphi\in G_6$ such that the free label of $N$ does not lie, after $\varphi$, in its home block.
- **(EQ)** If $P|_{T'}$ is a member of B\*, then $P$ is a completion of a $G_6$-image of one of the **13 nodes** of `e_bstar_classes.nodes.txt`.
- **(EE)** If $P|_{T'}$ is of kind E, then $P$ is a completion of a $G_6$-image of one of the **60 nodes** of `e_e_classes.nodes.txt`.

(Blocks renamed. $P$ need not be pair-free. 80 nodes; all 80 in one file: `e_class_nodes_80.nodes.txt`, sha256 857968a7f30f7e9fcafcd6a77542d062fae90e4430de0b3a3e5300287a12d820.)

**Corollary (as in `lift-lemma.md`).** Let $\mathcal C$ be a property of level-6 partitions that is invariant under $G_6$. If every (pair-free) completion of the ET, EQ, EE nodes has $\mathcal C$, and every (pair-free) completion of the ED nodes in which the free label is outside its home block has $\mathcal C$, then every (pair-free) partition $P$ as in Theorem E has $\mathcal C$.

## 3. Proof of the reduction [proven; it uses the computed lists only where marked]

**Step 1 (reference position).** $G_6$ is transitive on hyperplanes, and the stabiliser of a hyperplane induces all of $G_5$ on its labels (every affine bijection of $\mathbb F_2^6/\langle w\rangle$ lifts to $\mathbb F_2^6$; the exchange commutes with restriction). By Lemma E0 (c) there is $\varphi\in G_6$ with $\varphi(T)=T_{32}$ such that the E member of $\varphi(P)$ on $T_{32}$ is in reference position. The other hyperplane becomes $T_w$, $w\ne32$. If $w\ge32$, the map $x\mapsto x+(c\cdot x)\,32$ with $c<32$, $c\cdot w=1$ fixes every label of $T_{32}$ ($a\cdot32=0$ for $a<32$) and takes $T_w$ to $T_{w-32}$. So we may assume: the E member on $T=T_{32}$ is in reference position, with blocks $F_0,\dots,F_5$, and $T'=T_g$, $1\le g\le31$. The four properties of $P|_{T'}$ are invariant under these maps.

**Step 2 (the second pattern).** $T_g$ is read as a level-5 space on $V=\mathbb F_2^6/\langle g\rangle$ (in the programs: on the points $x$ with $x_k=0$, $k$ the lowest bit of $g$, which represent the cosets). The second member has there
- (T) a plane $\rho'$ (one of 1,240) and a top $t'$ (one of 8), blocks $X'_0,X'_1,X'_2$: 48 placed labels;
- (D) the same and a free class label $l'$ (one of 48): 47 placed labels;
- (Q) a pattern of B\* (one of 208,320), blocks $B'_0,\dots,B'_3$: 48 placed labels, and its mixture labels;
- (E) a point hyperplane $\Pi'$ of $V$ (one of 62) and, for the identification $\iota'$ that the program fixes for $\Pi'$, the partition $P|_{T_g}^{\ \iota'}$, which by (E2) and Lemma E0 (a) is one of the 161,280 images of $Q_4^*$: 60 placed labels in six different blocks $S'_0,\dots,S'_5$.

In each case the blocks of the second pattern are different blocks of $P$.

**Step 3 (identification).** Let $S'_0,\dots,S'_{n-1}$ be the blocks of the second pattern ($n=3,3,4,6$). Define $\sigma(i)=j$ if $S'_i$ and $F_j$ are the same block of $P$, and $\sigma(i)$ undefined if $S'_i$ is none of $F_0,\dots,F_5$. Then $\sigma$ is a partial injection, and
1. if a label is placed by the first pattern in $F_j$ and by the second in $S'_i$, then $\sigma(i)=j$;
2. (Q) if a mixture label of class $(2,c)$ of the second member is placed by the first pattern in $F_j$, then $\sigma(c)=j$ or $\sigma(c+2)=j$ (it lies in $B'_c$ or $B'_{c+2}$ by the mixture rule).

These are the consistency conditions of the programs. They are necessary; nothing is claimed about sufficiency (a superfluous case does no harm).

**Step 4 (cases left out in ED).** The programs leave out the cases in which the free label $l'$ is placed by the first pattern in a block $F_j$ with $\sigma(\text{home of }l')=j$. There $l'$ would lie in its home block, against (D2). (**[computed]** In fact $l'$ is never placed by the first pattern in a consistent case: Section 5.)

**Step 5 (the node).** The node of the case $(g,\text{second pattern},\sigma)$ places the 60 labels of the reference pattern with the numbers $0,\dots,5$ and the labels of the second pattern with the number $\sigma(i)$, or with a new number for each $i$ where $\sigma$ is undefined. By 1. no label gets two numbers (the program stops otherwise). Equal numbers mean the same block of $P$ and different numbers different blocks, by the definition of $\sigma$ and because the blocks of each pattern are different. So $P$ is a completion of the node of its case, and its case is in the list of the mode, because the list contains every $(g,\text{second pattern},\sigma)$ that satisfies 1., 2. and is not left out by Step 4 (**[computed]**: Section 4).

**Step 6 (classes).** Consider the following maps of $G_6$. They fix $T_{32}$ and take the reference pattern to itself as a set of six label sets:
- the maps $x\mapsto x+(c\cdot x+s)\,32$, $c<32$, $s\in\{0,1\}$ (they fix every label of $T_{32}$);
- the shears $x\mapsto x+x_4\,w$, $w\in\{1,2,4,8\}$ (on $T_{32}$ they move a label within its class of $\Pi_0$ or fix it);
- the four elements of the stabiliser of $Q_4^*$ in $G_4$, acting on the coordinates $x_0,\dots,x_3$, with their exchange (**[computed]**: `dump_gensE.py` searches all 645,120 elements and checks for every generator that the six label sets are permuted).

Such a map $s$ takes a case to a case: the first pattern to itself, the second pattern on $T_g$ to a pattern of the same kind on $s(T_g)$ (planes, tops, free labels with their home blocks, patterns of B\* with their mixture labels, and by Lemma E0 (b) point hyperplanes with images of $Q_4^*$ are transported), $\sigma$ to the transported identification; conditions 1., 2. and the omission of Step 4 are preserved. If $s(T_g)=T_w$ with $w\ge32$, the map of Step 1 is applied afterwards. The node of the image case is the image of the node. **[computed]** (`orbitsD.cpp`, `logs_orbitsE.txt`): in each list every image of a listed case under each generator is a listed case (images outside the list: 0), and no two cases of a list have the same $(g,\text{node})$; the classes are the connected components. Hence the case of $P$ is the image of the case of its class representative under an element $s$ of $G_6$, and $s^{-1}(P)$ is a completion of the class node; in (ED) the free label and its home block correspond, so by (D2) the free label is outside its home block. $\square$

Remarks. (i) Any subgroup of the stabiliser of the reference pattern would do in Step 6; a smaller group gives more classes, never a gap. (ii) In (EE) the two members are not exchanged against each other (Step 7 of Theorem D has no analogue here): the 60 classes are classes for an ordered pair. Some of the 60 nodes are therefore $G_6$-images of each other; this costs trees, not correctness. (iii) Both forms of the second E member relative to the first (direct and exchanged) are in the EE list, because the second pattern runs over all 161,280 images.

## 4. The enumeration [computed]

Program `epat6.cpp` (own code, method of `dpat6.cpp`; `epat6 MODE OUT`): for $g=1,\dots,31$, all second patterns of Step 2, all partial injections $\sigma$ of the blocks of the second pattern into $F_0,\dots,F_5$ that extend the forced values, with conditions 1., 2. and the omission of Step 4. Counts of patterns are checked in the program (1,240 planes, 208,320 patterns of B\*, 161,280 images).

| mode | second member on $T_g$ | second patterns tested (all $g$) | consistent cases | $g$ that occur | classes = nodes | placed labels, blocks |
|---|---|---|---|---|---|---|
| ET | top-blind | 307,520 | 16 | 4, 7 | 1 | 84 labels, 6 blocks |
| ED | kind D | 14,760,960 | 384 | 4, 7 | 6 | 83, 6 |
| EQ | member of B\* | 6,457,920 | 208 | 3, 4, 7 | 13 | 84; 6 blocks (10 classes), 7 (3) |
| EE | kind E | 309,980,160 | 3,880 | all 31 | 60 | 90 to 94; 6 blocks (33), 7 (25), 8 (2) |

Checks.
- **Second enumeration**, written separately from the definitions (`echeck.py`: Python sets and numpy filters; labels by their traces on point sets; planes as point sets, tops as pairings of traces; patterns of B\* from all systems; images of $Q_4^*$ by its own breadth-first search; identifications as partial matchings), compared with the lists as sets of $(g,\text{node})$, all 31 $g$: **ET 16 = 16, ED 384 = 384, EQ 208 = 208, EE 3,880 = 3,880; "only here 0, only in the list 0" in every mode** (`logs_echeck_*.txt`). For ED it uses a different route: it first counts the conflicts of the full top-blind pattern with the first member and tries a free label only where one removed label can repair them.
- Re-run of `epat6` in all four modes: the four lists are reproduced byte for byte (`logs_epat6.txt`).
- Classes: `orbitsD.cpp` with the generators of `gensE.txt`; images outside the lists 0; no two cases with the same $(g,\text{node})$; class files reproduced (`logs_orbitsE.txt`).
- `mk_enodes.py` asserts that every class node contains $N_E$ with the same block numbers, and for ED that the 15 other labels of the pair of the free label lie in one block of the node (the home block).
- **Check on level-6 partitions built from real orbits:** not done by me. Verifier 2 did it (glued level-6 partitions from real orbits: ET 164 of 164, ED 148 of 148, EQ 246 of 246, EE 2,488 of 2,488 contain an image of a class node of their mode), together with its own enumeration (the same four sets of cases) and the classes under the full stabiliser of $(T_{32},\text{reference pattern})$ in $G_6$ (order 4,096; 0 images outside the lists; classes 1 / 6 / 13 / 60), as relayed by the orchestrator.

## 5. Structure of the lists [computed]

(`estruct.py`, `estruct2.py`, logs in `theorem-E-logs.zip`.)

1. **A top-blind second member exists only on $T_4$ and $T_7$** (in reference position; 8 cases each). There all three blocks of the top are identified with blocks of the E member: with $F_0$, $F_5$ and $F_1$ on $T_4$, with $F_0$, $F_5$ and $F_4$ on $T_7$. This agrees with the restrictions of a kind-E partition to its 31 hyperplanes: two of them are 2-blind with a top, one ($g=3$) carries a level-4 pattern of $\bar Q$ type, sixteen ($g\ge16$) are copies of $Q_4^*$.
2. **ED = ET with one label set free.** Every ED case is an ET case with the same $(g,\rho',t',\sigma)$ in which one class label $l'$ of the second plane is removed, and $l'$ is always outside $T_{32}$: each ET case has exactly 24 class labels of the second plane outside $T_{32}$, and each gives one ED case ($16\times24=384$). No free label of a D member is placed by the E pattern. Consequently a completion of an ED node with the free label in its home block is a completion of a $G_6$-image of the ET node.
3. **EQ:** $g\in\{3,4,7\}$ (16, 96, 96 cases); three or four of the four blocks of the member of B\* are identified with blocks of the E member.
4. **EE:** every $g$ occurs (32 cases for $g\ge8$ except $g=11$: 16; $g=4,7$: 1,152 each; $g=1,2,5,6$: 192; $g=3$: 56). Four, five or all six blocks of the second member are identified with blocks of the first (8, 1,584, 2,288 cases). In 1,536 cases (12 classes, the nodes with 94 placed labels) the second member places the two sub-labels $(16,0),(16,1)$ of the first; in the other 48 classes they are unplaced. In ET, ED, EQ the sub-labels of the E member are never placed by the second pattern.

## 6. The class nodes and what has to be closed

Files (`theorem-E-nodes.zip`; line $k$ of a `.nodes.txt` file belongs to line $k$ of the `.idx` file): `e_class_nodes_80.nodes.txt` = line 1 ET, lines 2 to 7 ED, lines 8 to 20 EQ, lines 21 to 80 EE; the same per mode in `e_top_classes`, `e_d_classes`, `e_bstar_classes`, `e_e_classes`. Index fields: class number, mode, cases, $g$ of the representative, parameters of the second pattern as in `epat6.cpp`, $\sigma$ (digit $i$: block $i$ of the second pattern is block number digit$-1$ of the first, 0 = a block of its own), for ED `second_free`, `second_free_home`, `second_top_blocks`, then `first_sub_labels`, placed labels, blocks, block sizes.

sha256: `e_top_classes.nodes.txt` cd321e14cff1805fbbd0212da771fb2196b409488a1e0e9725c11f65e0ce76df; `e_d_classes.nodes.txt` ec600ba095b47a38e4e4011cd99edf68952d85e3a79722e74bc545c54d46e4b8; `e_bstar_classes.nodes.txt` 440c04aa4cd13a6658dfa9c0efe5e8e57e18a40b1b6bbefeab8e4f25fd678b15; `e_e_classes.nodes.txt` d4f4756cfac6d6b283d3e909744f74a211584e7642c2f5f066e859c4f64fd0a1; `e_universal.nodes.txt` 6c7f45c919b867cb3b15c35b5bd24d63b927e3122c11ac3811ffe1dd505b5992.

**What has to be closed by trees.**
- ET, EQ, EE nodes: all completions. The unplaced labels are free without restriction, including unplaced sub-labels of the E member(s).
- ED nodes: the completions in which `second_free` is not in the block `second_free_home`; children as for the nodes of Theorem D (the label in each other block of the node or in a new block). By Section 5.2 closing an ED node for all completions is also correct, only redundant.
- $N_E$ is not a class node and need not be closed: every use of the theorem has two hyperplanes. (It has 66 free labels; the reductions agent measured a direct bound of 4913.3 at it.)

**Thresholds.** In Proposition S9a of `reductions/level7-plan.md` the nodes of a pair (E, Y) have to close at some $\theta\le f_6+\kappa_6\max(w_E,w_Y)$, $\kappa_6=\frac{103}{186}$, $f_6=\frac{M+62f_5}{63}$. With $w_E=\frac{41}{16}$ (floors $f_5\ge4722.8438$, where only the 11 orbits remain) and $f_5=\frac{37484529}{7936}$: $f_6=\frac{131203407}{27776}=4723.6250$, $\theta\le\frac{393728465}{83328}=4725.0440$, so $\theta=4725$ serves. For Corollary S8 (level 6 only) the threshold is 4725 as for all other nodes. With all 32 orbits ($f_5\ge4722$): $w_E=\frac{39}{16}$.

## 7. What is known about level 6 with an E member, and what the theorem does not cover

**An explicit level-6 partition [computed, exact].** "$Q_4^*$ along a 4-flat": every label $(a,b)$ of level 6 with $a\,\&\,15\ne0$ in the block $Q_4^*[2((a\,\&\,15)-1)+b]$, the six labels with $a\in\{16,32,48\}$ in three further blocks as a top of level 2 (9 blocks). Its restrictions to the 48 hyperplanes $T_{16},\dots,T_{63}$ are of kind E with $K_5=\frac{4686459}{992}$; $T_4$ and $T_7$ are top-blind ($K_5=\frac{1173051}{248}$), $T_3$ is a member of B\* ($K_5=\frac{4692909}{992}$), and the other 12 restrictions have no kind and $K_5\le\frac{4681701}{992}=4719.46$ (`lift_restr_all.py`; version 1 named only three of the 48 kind-E restrictions, pointed out by Verifier 2). So the partition contains images of the ET node, of an EQ node and of EE nodes. $13440\,H_6=\frac{28255}{6}=4709.1667$ (`lift_check.py`, exact rational arithmetic over all $2^9$ sign patterns). A local search over level-6 partitions whose restriction to $T_{32}$ is one of the 13 partitions of the first row of the table in Section 1, the 64 other labels free (21,257 restarts, `h6search.cpp`; a lower bound only), found this value and nothing above it. **[opinion]** So no completion of the 80 nodes is expected near 4725; whether the trees close at 4725 depends on the bounds, not on this.

**Not covered.** Theorem E is about partitions that pass the E test. Below 4724.25 there are pair-free orbits that are blind for no flat and pass none of the tests TOP, $\bar Q$, D, E **[computed; found by the solvers' probe at 4722 and closures under label moves, not by a census]**:
- two orbits at $K_5=\frac{37484529}{7936}=4723.3529$ ($13440H_5=\frac{586425}{124}$, $\omega_5=\frac{331}{128}$, stabiliser 48). For each of the three directions of a plane they look like the E pattern with the two 6-blocks re-split as 5+3 and 3+3; five broken classes for each direction. They are the highest known orbits outside $\{\bar Q,\text{D},\text{E}\}$ and fix the strict floor of run J;
- "E up to one label": 138 orbits with $K_5\le\frac{585615}{124}=4722.7016$ (one class label of an E partition displaced; the analogue of kind D for E);
- 20 further orbits of the family of the two (down to 4722.07).
All 160 have $Q_4^*$ as one of their 31 restrictions. A pair theorem for "E up to one label" would be Theorem E with one class label set free, by the method of Theorem D; it is not done.

## 8. Use (to be checked by the reductions agent and Verifier 2)

Let the recorded set of a level-5 run at a strict floor $f_5$ consist of partitions that are top-blind, pass the $\bar Q$ test, are of kind D, or pass the E test (no line NONE above the bound floor). Then two hyperplanes of a level-6 partition with $K_5>f_5$ give one of the pairs of Theorems W2, UV, PP, D or one of (ET), (EQ), (ED), (EE), and the partition is a completion of an image of one of the 14 + 5 + 178 + 80 class nodes (or of a top-blind pair). The hypothesis "passes the E test" is tested on the recorded representatives by `etest` (and by the reductions agent's own test, which agrees on the 11 orbits, on the 3,936 4-blind lifts above 4724 and on the 33 NONE orbits of the 4722 sample).

## 9. Files

`structure/theorem-E-nodes.zip`: `README.txt`; nodes and index files; `epat6.cpp`, `echeck.py`, `etest.cpp`, `dump_gensE.py`, `gensE.txt`, `orbitsD.cpp`, `mk_enodes.py`; lists `dpat_ET/ED/EQ/EE.txt`, class and member files; `logs_echeck_*.txt`, `logs_orbitsE.txt`; `SHA256SUMS.txt`.
`structure/theorem-E-logs.zip`: `logs_epat6.txt` (re-run), `swapcheck.py` + log (orbit sizes of $Q_4^*$), `estruct.py`, `estruct2.py` + logs (Section 5), `lift_check.py` + output and `h6search.cpp` + log (Section 7), the 43 placements with their values (`e_all43.txt`, `e_all43_values.txt`).
