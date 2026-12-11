# Theorem F: class nodes for a level-6 partition with a restriction in one of the two orbits at $K_5=\frac{37484529}{7936}$

Author: structure agent. Version 3 (2026-11-13, 02:20 UTC: only the bracket at the end of Step 4 is changed against version 2, after a finding of Verifier 2; version 2: 2026-11-12, 16:55 UTC; version 1: 15:15 UTC. Version 2 changes wording only: the class numbers in (FF), Step 7 and Section 5 are said to start at 0; in Section 6 the constant $M_6$ is named and the decimal of $\tau_7$ is rounded up; Section 8 has the result of the frame enumeration that was running. No statement, list, node or threshold is changed; the node files and the zip are those of version 1). Status labels: **[proven]** (complete proof here), **[computed]** (exact; exhaustive at the level of patterns unless a sample is named), **[known-only]** (found, not a census), **[opinion]**. Companion of `structure/theorem-E.md` (Theorem E), `structure/universal-nodes-D.md` (Theorem D) and `structure/lift-lemma.md`; same notation, same node format, same method. Nodes, programs, lists, logs: `structure/theorem-F-nodes.zip` (sha256 5d1ed0379bb1cc4c685f1f8877a505206fb05fc7b571ba2c8727d4ee1e6adbf9). Version 1 was checked by Verifier 2: verified, no error, no gap (`verification2/theorem-F-check.md`, sha256 0146ce6c2f0220235f98025fbb117ed4d1e67e6c5fec77200ec492a3f2779a24). Not checked there, as marked below: that no further kind exists between $\frac{585615}{124}$ and $\frac{37484529}{7936}$, the value $w_E=\frac{39}{16}$, and whether any node closes at the thresholds of Section 6.

## 0. Summary

**Kind F** is the name used here for the two orbits $F_1,F_2$ of pair-free partitions at $K_5=\frac{37484529}{7936}=4723.3529$: the highest known orbits that are not top-blind, not of kind D, not members of B\* and not of kind E. They fix the bound floor of run J. To lower the level-5 floor below $\frac{37484529}{7936}$ (down to $\frac{585615}{124}=4722.7016$, step (2) of my map of 14:15 UTC) a pair theorem for them is needed; this is Theorem F.

Theorem F does for the two orbits what Theorem E does for kind E: a level-6 partition with a restriction of kind F on one hyperplane and a restriction that is top-blind, of kind D, a member of B\*, of kind E or of kind F on a second hyperplane is a completion of a $G_6$-image of one of **100 class nodes** (96 of them are enough, Step 7):

| second member | first member $F_1$ | first member $F_2$ |
|---|---|---|
| top-blind (FT) | 1 | 1 |
| kind D (FD) | 6 | 6 |
| member of B\* (FQ) | 12 | 12 |
| kind E (FE) | 1 | 1 |
| image of $F_1$ (FF) | 21 (19 needed) | (18, covered by the list $F_1F_2$) |
| image of $F_2$ (FF) | 18 | 21 (19 needed) |

The reduction is proven (Section 3); the lists of cases and the classes are computed, by two independently written enumerations that agree case by case in all twelve lists (Section 4).

The first member is a completely placed partition (62 labels in eight blocks), so the nodes are large: 85 to 94 of the 126 labels are placed.

**Thresholds.** Kind F is needed only for the level-7 chain (Proposition S9a of the reductions agent), and there every family of class nodes has to be closed again below 4725. At the floor $\frac{585615}{124}$ the F nodes need $\theta\le\frac{787352267}{166656}=4724.4160$ and the E nodes $\theta\le\frac{98417321}{20832}=4724.3338$; the table for all families is in Section 6. The trees that exist close at 4725 only, and nobody knows yet whether the nodes close at the lower thresholds. The best completion of an F node that I know has $13440H_6=\frac{112985}{24}=4707.7083$ (Section 7).

What the theorem does **not** say: that no other orbit exists between $\frac{585615}{124}$ and $\frac{37484529}{7936}$. That is a statement about level 5 and has to come from a level-5 run at the lower floor (Section 8).

## 1. Definitions

Labels, $G_D$, hyperplanes $T_w$, nodes, completions, top-blind, kind D ((D1), (D2)), member of B\* (system, pattern, mixture rule): as in `lift-lemma.md`, Section 1, and `universal-nodes-D.md`, Section 1. Kind E, $Q_4^*$: `theorem-E.md`, Section 1. A label $(a,b)$ is the function $x\mapsto a\cdot x+b$; it has the index $2(a-1)+b$ in a block string. The elements of $G_5$ act on labels as the maps $(a,b)\mapsto(Ba,\ b+a\cdot t+e)$, $B\in GL(5,2)$, $t\in\mathbb F_2^5$, $e\in\{0,1\}$ ($e=1$: with the exchange); $|G_5|=9{,}999{,}360\cdot64=639{,}959{,}040$.

**The two partitions.**
$$F_1=\texttt{01012304141404012526011404041402121303707171701505061671707071}$$
$$F_2=\texttt{01012304141404012526011404041402070703247474340705060774546474}$$
Both are pair-free and have eight blocks, of sizes 16, 16, 8, 8, 5, 3, 3, 3 (in $F_1$ the blocks 0, 1, 4, 7, 2, 3, 5, 6; in $F_2$ the blocks 0, 4, 1, 7, 2, 3, 5, 6). **[computed, exact]** For both: $13440H_5=\frac{586425}{124}=4729.2339$, $\omega_5=\frac{331}{128}$, $K_5=\frac{37484529}{7936}=4723.352949$.

**[computed]** (`gpat6`, mode S, and `ftest`: exhaustive search over all elements of $G_5$, no canonical form used.) The stabiliser of $F_a$ in $G_5$ has order 48 ($a=1,2$; `stab_F1.txt`, `stab_F2.txt`); so each has $639{,}959{,}040/48=13{,}332{,}480$ images. $F_2$ is not an image of $F_1$. In both stabilisers 44 of the 48 elements permute the eight blocks non-trivially.

Description **[computed]** (`fdescr.py`, `fdescr2.py`; not used in the proof). For exactly three point hyperplanes, $\{d\cdot x=0\}$ with $d\in\{3,9,10\}$ (the directions of a plane), 25 of the 30 classes of the hyperplane lie in one block and 5 are broken; for every other point hyperplane at least 15 classes are broken. So $F_a$ is not of kind E, and not "kind E up to one label". For each of the three hyperplanes the four big blocks (16, 16, 8, 8 labels) are unions of classes, as the four big blocks of a partition of kind E are; the 14 other labels are grouped 5 + 3 + 3 + 3 (in kind E: two blocks of 6 and the two sub-labels), with one unbroken class among them. Each of $F_1,F_2$ has $Q_4^*$ as one of its 31 restrictions to level 4 (`census-below-4724.md`).

**Kind F (level 5).** A partition $Q$ of the 62 labels is **of kind $F_a$** ($a=1,2$) if it is the image of $F_a$ under an element of $G_5$, and **of kind F** if it is of kind $F_1$ or of kind $F_2$. By definition this is invariant under $G_5$. All 62 labels are placed; there are no free labels and no parameters.

**The test.** `ftest.cpp` decides for a partition whether it is of kind $F_1$, of kind $F_2$ or neither, by a direct search for a group element (after a comparison of the block sizes), and prints the element. Selftest: $F_1$, $F_2$ and six random images of each are recognised with the right index, $F_1$ with one label moved is not (`logs_ftest_self.txt`). For lists of canonical representatives it is enough to compare with the canonical forms of the two strings.

**Level 6.** $T_{32}$ = the labels with $a<32$, read as the labels of level 5. **Reference position of a member of kind $F_a$ on $T_{32}$:** the label $(a',b)$, $a'<32$, lies in the block $F_j$ of $P$ with $j=F_a[2(a'-1)+b]$, and $F_0,\dots,F_7$ are eight different blocks of $P$; in short $P|_{T_{32}}=F_a$.

## 2. Statement

**Theorem F [reduction proven in Section 3; lists of cases and classes computed, exhaustive at the level of patterns].** Let $P$ be a partition of the 126 labels of level 6, $T\ne T'$ hyperplanes, $a\in\{1,2\}$, and let $P|_T$ be of kind $F_a$.

- **(FT)** If $P|_{T'}$ is top-blind, then $P$ is a completion of a $G_6$-image of the **one node** of `f{a}_t_classes.nodes.txt`.
- **(FD)** If $P|_{T'}$ is of kind D ((D1), (D2) for some $(\rho',t',l')$), then $P$ is a completion of $\varphi(N)$ for one of the **6 nodes** $N$ of `f{a}_d_classes.nodes.txt` and a $\varphi\in G_6$ such that the free label of $N$ does not lie, after $\varphi$, in its home block.
- **(FQ)** If $P|_{T'}$ is a member of B\*, then $P$ is a completion of a $G_6$-image of one of the **12 nodes** of `f{a}_q_classes.nodes.txt`.
- **(FE)** If $P|_{T'}$ is of kind E, then $P$ is a completion of a $G_6$-image of the **one node** of `f{a}_e_classes.nodes.txt`.
- **(FF)** If $P|_{T'}$ is of kind $F_b$, then $P$ is a completion of a $G_6$-image of one of the nodes of `f{a}_f{b}_classes.nodes.txt`: **21 nodes** for $(a,b)=(1,1)$ and for $(2,2)$, **18 nodes** for $(1,2)$ and for $(2,1)$. If $a=b$, the nodes of the classes 3 and 4 of the list are not needed (the class numbers start at 0, so these are the lines 4 and 5 of the file): $P$ is then also a completion of a $G_6$-image of the node of class 1 or 2 (lines 2 and 3) of the same list (Step 7).

(Blocks renamed. $P$ need not be pair-free.) A pair of hyperplanes with restrictions of kinds $F_1$ and $F_2$ is covered by the list $F_1F_2$ (take $T$ = the hyperplane of kind $F_1$); the list $F_2F_1$ is redundant and serves as a check. So the nodes of the theorem are the **100 nodes** of `f_class_nodes_100.nodes.txt` (sha256 ef4a0822045389fb3a555aaffa3cac5b4be3d61eefac59e521491be9be727538), in this order: $F_1$T 1, $F_1$D 6, $F_1$Q 12, $F_1$E 1, $F_1F_1$ 21, $F_1F_2$ 18, $F_2$T 1, $F_2$D 6, $F_2$Q 12, $F_2$E 1, $F_2F_2$ 21; and 96 of them are enough (all but the lines 24, 25, 83, 84).

**Corollary (as in `lift-lemma.md`).** Let $\mathcal C$ be a property of level-6 partitions that is invariant under $G_6$. If every (pair-free) completion of the FT, FQ, FE, FF nodes has $\mathcal C$, and every (pair-free) completion of the FD nodes in which the free label is outside its home block has $\mathcal C$, then every (pair-free) partition $P$ as in Theorem F has $\mathcal C$.

## 3. Proof of the reduction [proven; it uses the computed lists only where marked]

**Step 1 (reference position).** $G_6$ is transitive on hyperplanes, and the stabiliser of a hyperplane induces all of $G_5$ on its labels (every affine bijection of $\mathbb F_2^6/\langle w\rangle$ lifts to $\mathbb F_2^6$; the exchange commutes with restriction). "$P|_T$ is of kind $F_a$" means: read through an identification of the labels of $T$ with the labels of level 5 that comes from an affine bijection of the point spaces, $P|_T$ is an image of $F_a$ under $G_5$; two such identifications differ by an element of $G_5$, so this does not depend on the identification. Hence there is $\varphi\in G_6$ with $\varphi(T)=T_{32}$ and $\varphi(P)|_{T_{32}}=F_a$. The other hyperplane becomes $T_w$, $w\ne32$. If $w\ge32$, the map $x\mapsto x+(c\cdot x)\,32$ with $c<32$, $c\cdot w=1$ fixes every label of $T_{32}$ and takes $T_w$ to $T_{w-32}$. So we may assume: $P|_{T_{32}}=F_a$ with blocks $F_0,\dots,F_7$ of $P$, and $T'=T_g$, $1\le g\le31$. The five properties of $P|_{T'}$ are invariant under these maps.

**Step 2 (the second pattern).** $T_g$ is read as a level-5 space on $V=\mathbb F_2^6/\langle g\rangle$ (in the programs: through the coordinates $x_i$, $i\ne k$, $k$ the lowest bit of $g$). The second member has there
- (T) a plane $\rho'$ (one of 1,240) and a top $t'$ (one of 8), blocks $X'_0,X'_1,X'_2$: 48 placed labels;
- (D) the same and a free class label $l'$ (one of 48): 47 placed labels;
- (Q) a pattern of B\* (one of 208,320), blocks $B'_0,\dots,B'_3$: 48 placed labels, and its mixture labels;
- (E) a point hyperplane $\Pi'$ of $V$ (one of 62) and one of the 161,280 images of $Q_4^*$: 60 placed labels in six blocks;
- (F) one of the 13,332,480 images of $F_b$ under $G_5$: all 62 labels of $T_g$ in eight blocks.

In each case the blocks of the second pattern are different blocks of $P$.

**Step 3 (identification).** Let $S'_0,\dots,S'_{n-1}$ be the blocks of the second pattern ($n=3,3,4,6,8$). Define $\sigma(i)=j$ if $S'_i$ and $F_j$ are the same block of $P$, and $\sigma(i)$ undefined if $S'_i$ is none of $F_0,\dots,F_7$. Then $\sigma$ is a partial injection, and
1. if a label is placed by the first pattern in $F_j$ and by the second in $S'_i$, then $\sigma(i)=j$;
2. (Q) if a mixture label of class $(2,c)$ of the second member is placed by the first pattern in $F_j$, then $\sigma(c)=j$ or $\sigma(c+2)=j$.

These are the consistency conditions of the programs. They are necessary; nothing is claimed about sufficiency. Because the first member places all 30 labels of $T_{32}\cap T_g$, condition 1. says in mode (F) that the two partitions agree on these 30 labels; the blocks of either member that contain none of the 30 labels may or may not coincide, and the programs take every possibility.

**Step 4 (cases left out in FD).** The programs leave out the cases in which the free label $l'$ is placed by the first pattern in a block $F_j$ with $\sigma(\text{home of }l')=j$. There $l'$ would lie in its home block, against (D2). (**[computed]** For each of $F_1$, $F_2$, 768 pairs (D pattern, $\sigma$) satisfy condition 1. In 384 of them $l'$ lies in $T_{32}$ and the first pattern places it in the block identified with its home block; these are the pairs left out. In the 384 listed cases $l'$ never lies in $T_{32}$, Section 5. Version 2 said here that nothing is left out; Verifier 2 found the error (`verification2/theorem-R-check.md`, Section 6). Log: `logs_step4.txt` in `structure/theorem-R-nodes.zip`.)

**Step 5 (the node).** The node of the case $(g,\text{second pattern},\sigma)$ places the 62 labels of $T_{32}$ with the numbers of $F_a$ and the labels of the second pattern with the number $\sigma(i)$, or with a new number for each $i$ where $\sigma$ is undefined. By 1. no label gets two numbers (the program stops otherwise). Equal numbers mean the same block of $P$ and different numbers different blocks. So $P$ is a completion of the node of its case, and its case is in the list of the mode, because the list contains every $(g,\text{second pattern},\sigma)$ that satisfies 1., 2. and is not left out by Step 4 (**[computed]**: Section 4).

**Step 6 (classes).** Let $H_a$ be the group of all elements of $G_6$ that fix $T_{32}$ and take the partition $F_a$ of its labels to itself. It is generated by
- the maps $x\mapsto x+(c\cdot x+s)\,32$, $c<32$, $s\in\{0,1\}$ (they fix every label of $T_{32}$; these 64 maps are all elements of $G_6$ with this property), and
- the 48 elements of the stabiliser of $F_a$ in $G_5$, acting on the coordinates $x_0,\dots,x_4$, with their exchange;

$|H_a|=3072$. (**[computed]** `dump_gensF.py` builds every stabiliser element twice, as a label map from $(B,t,e)$ and as a point map, compares, and checks that each generator fixes $T_{32}$ and permutes the eight blocks.) An element $s\in H_a$ takes a case to a case: the first member to itself, the second pattern on $T_g$ to a pattern of the same kind on $s(T_g)$, $\sigma$ to the transported identification; conditions 1., 2. and the omission of Step 4 are preserved. If $s(T_g)=T_w$ with $w\ge32$, the map of Step 1 is applied afterwards. The node of the image case is the image of the node. **[computed]** (`orbitsD.cpp`, `logs_orbitsF.txt`): in each list every image of a listed case under each generator is a listed case (images outside the list: 0), and no two cases of a list have the same $(g,\text{node})$; the classes are the connected components. Hence the case of $P$ is the image of the case of its class representative under an element $s$ of $G_6$, and $s^{-1}(P)$ is a completion of the class node; in (FD) the free label and its home block correspond, so by (D2) the free label is outside its home block.

**Step 7 (exchange of the two members, FF only).** Let $P|_{T_{32}}=F_a$ and $P|_{T_g}$ of kind $F_b$, with the case $X$ in the list $F_aF_b$. In mode (F) the node of $X$ is the partition $P$ restricted to the 94 labels of $T_{32}\cup T_g$. By Step 1 for the hyperplane $T_g$ there is $\psi\in G_6$ with $\psi(T_g)=T_{32}$, $\psi(P)|_{T_{32}}=F_b$ and $\psi(T_{32})=T_{g'}$, $g'<32$. Then $\psi(P)$ has a case $X'$ in the list $F_bF_a$, the **exchanged case**, and its node is $\psi(\text{node of }X)$.

*Claim.* If the exchanged case of the representative $X_i$ of the class $i$ of $F_aF_b$ lies in the class $j$ of $F_bF_a$, then every $P$ whose case lies in the class $i$ is a completion of a $G_6$-image of the class node $j$ of $F_bF_a$.

*Proof.* Let $X=s(X_i)$, $s\in H_a$, and let $\psi_i$ be an exchange map for $X_i$, $X_i'=\psi_i(X_i)=s'(X_j)$ with $s'\in H_b$, $X_j$ the representative of the class $j$. Then the node of $X$ is $s\,\psi_i^{-1}s'$ applied to the node of $X_j$, and $P$ is a completion of the node of $X$. $\square$

**[computed]** (`fswap.py`; the exchange map is built from a group element that `ftest` finds by direct search, the membership of the exchanged case in the other list is tested exactly; for all class representatives and 20 further cases of each list, `logs_fswap.txt`): no exchanged case is outside the other list. For $F_1F_1$ and for $F_2F_2$ the exchange fixes 17 classes and exchanges the classes 1 ↔ 3 and 2 ↔ 4 (class numbers as in the index files, starting at 0). For $F_1F_2$ it is a bijection onto the 18 classes of $F_2F_1$. So in the lists $F_1F_1$ and $F_2F_2$ the nodes of the classes 3 and 4 are not needed (a partition whose case lies in class 3 or 4 is a completion of an image of the node of class 1 or 2), and the list $F_2F_1$ is not needed.

Remarks. (i) $H_a$ is the full stabiliser, so the classes are as coarse as this method allows for ordered pairs. (ii) The claim of Step 7 uses the exchanged case of the class representative only; the 20 further cases per list are a check.

## 4. The enumeration [computed]

Program `gpat6.cpp` (own code; `gpat6 FIRST MODE OUT [SECOND]`; the first pattern is an argument, here $F_1$ or $F_2$): for $g=1,\dots,31$, all second patterns of Step 2, all partial injections $\sigma$ of the blocks of the second pattern into $F_0,\dots,F_7$ that extend the forced values, with conditions 1., 2. and the omission of Step 4. Modes T, D, Q, E are those of `epat6.cpp` of Theorem E; in mode X (second member of kind F) the program runs through all 639,959,040 elements of $G_5$ and all 31 $g$ and keeps each different image that agrees with the first member on the common labels. Counts of patterns are checked in the program (1,240 planes, 208,320 patterns of B\*, 161,280 images of $Q_4^*$, 9,999,360 elements of $GL(5,2)$).

| list | second member on $T_g$ | second patterns tested (all $g$) | consistent cases | $g$ that occur | classes = nodes | placed labels, blocks |
|---|---|---|---|---|---|---|
| $F_1$T | top-blind | 307,520 | 16 | 16, 20 | 1 | 86 labels, 8 blocks |
| $F_1$D | kind D | 14,760,960 | 384 | 16, 20 | 6 | 85, 8 |
| $F_1$Q | member of B\* | 6,457,920 | 288 | 16, 20 | 12 | 86; 8 blocks (9 classes), 9 (3) |
| $F_1$E | kind E | 309,980,160 | 192 | 2, 6, 8, 10, 12, 14 | 1 | 92, 8 |
| $F_1F_1$ | image of $F_1$ | 19,838,730,240 | 2,972 | all 31 | 21 | 94; 8 blocks (12), 9 (7), 10 (2) |
| $F_1F_2$ | image of $F_2$ | 19,838,730,240 | 2,876 | all but 11, 15 | 18 | 94; 8 (10), 9 (6), 10 (2) |
| $F_2$T | top-blind | 307,520 | 16 | 16, 27 | 1 | 86, 8 |
| $F_2$D | kind D | 14,760,960 | 384 | 16, 27 | 6 | 85, 8 |
| $F_2$Q | member of B\* | 6,457,920 | 288 | 16, 27 | 12 | 86; 8 (9), 9 (3) |
| $F_2$E | kind E | 309,980,160 | 192 | 1, 2, 3, 8, 9, 10 | 1 | 92, 8 |
| $F_2F_2$ | image of $F_2$ | 19,838,730,240 | 2,972 | all 31 | 21 | 94; 8 (12), 9 (7), 10 (2) |
| $F_2F_1$ (check) | image of $F_1$ | 19,838,730,240 | 2,876 | all but 4, 15 | 18 | 94; 8 (10), 9 (6), 10 (2) |

(In the mode X column "second patterns tested" counts group elements times $g$; each image occurs 48 times.)

Checks.
- **Second enumeration**, written separately from the definitions (`gcheck.py`: Python sets and numpy filters; labels by their traces on point sets; planes as point sets, tops as pairings of traces; patterns of B\* from all systems; images of $Q_4^*$ by its own breadth-first search; identifications as partial matchings), compared with the lists as sets of $(g,\text{node})$, all 31 $g$: **identical in all twelve lists**: $F_a$T 16 = 16, $F_a$D 384 = 384, $F_a$Q 288 = 288, $F_a$E 192 = 192 ($a=1,2$), $F_1F_1$ 2,972 = 2,972, $F_1F_2$ 2,876 = 2,876, $F_2F_1$ 2,876 = 2,876, $F_2F_2$ 2,972 = 2,972; **"only here 0, only in the list 0" in every list** (`logs_gcheck_TD.txt`, `logs_gcheck_QEX.txt`). In mode X it uses a different route than `gpat6`: not a run through $G_5$, but for every hyperplane $W$ of the directions of the second member all 20,160 linear bijections of the 15 common directions onto $W$, all sign rules and the exchange, compared with the first member on the 30 common labels; each match is extended in its 32 ways. For D it first counts the conflicts of the full top-blind pattern with the first member and tries a free label only where one removed label can repair them.
- `gcheck.py` itself was tested on the reference pattern of Theorem E against the lists of `theorem-E-nodes.zip`: ET 16 = 16, ED 384 = 384, EQ 208 = 208, EE 3,880 = 3,880, identical. `gpat6` with the reference pattern of Theorem E as first pattern reproduces the four lists ET, ED, EQ, EE of `epat6` byte for byte (`logs_gpat6_selfcheck.txt`).
- The lists $F_1F_2$ and $F_2F_1$ describe the same configurations from the two sides. They have the same number of cases (2,876), the same number of classes (18) with the same sizes (4, 8, 16, 64 ×3, 96, 192 ×6, 256 ×4, 384) and the same numbers of blocks, and the exchange of Step 7 maps the classes of one bijectively to the classes of the other.
- Classes: `orbitsD.cpp` with the generators of `gensF1.txt`, `gensF2.txt` (54 generators each); images outside the lists 0; no two cases with the same $(g,\text{node})$.
- `mk_fnodes.py` asserts that every class node contains $F_a$ on $T_{32}$ with the same block numbers, for FD that the 15 other labels of the pair of the free label lie in one block of the node (the home block), and for FF that all labels of $T_g$ are placed.
- **Test on level-6 partitions** (`freal.py`, `logs_freal.txt`; not on patterns): 97 explicit partitions with $P|_{T_{32}}=F_a$: the lifts of $F_1$ and of $F_2$ along the direction 32 with four placements of the labels $(32,0),(32,1)$; the 88 twisted lifts (the labels with $a>32$ placed through a stabiliser element that permutes the blocks); the best partition of the local search of Section 7. For each of their 6,014 other restrictions the kind was determined by the test programs (`kind_test`, `etest`, `ftest`), which do not use the lists. 615 restrictions have a kind (top-blind 98, kind E 102, kind $F_a$ 415; none has two kinds), and **in all 615 cases the partition is a completion of the node of a listed case with the same $g$** (for kind F: $(g,\ P$ restricted to $T_{32}\cup T_g)$ is a listed case). Kind D, members of B\* and pairs $F_1$, $F_2$ do not occur in these partitions, so (FD), (FQ) and the list $F_1F_2$ are not tested this way.
- **Not done:** a second party has not checked the lists.

## 5. Structure of the lists [computed]

(`fstruct.py`, `logs_fstruct.txt`.)

1. **A top-blind second member exists only on two hyperplanes**: $T_{16}$ and $T_{20}$ for $F_1$, $T_{16}$ and $T_{27}$ for $F_2$ (8 cases each). All three blocks of the top are identified with blocks of the first member.
2. **FD = FT with one label set free.** Every FD case is an FT case with the same $(g,\rho',t',\sigma)$ in which one class label $l'$ of the second plane is removed, and $l'$ is always outside $T_{32}$: each FT case has exactly 24 class labels of the second plane outside $T_{32}$, and each gives one FD case ($16\times24=384$). Consequently a completion of an FD node with the free label in its home block is a completion of a $G_6$-image of the FT node.
3. **FQ:** the same two hyperplanes (144 cases each); three or four of the four blocks of the member of B\* are identified with blocks of the first member (48, 240 cases).
4. **FE:** six hyperplanes, 32 cases each, one class. All six blocks of the E member are blocks of the first member. The two sub-labels of the E member lie outside $T_{32}$ and are unplaced in the node (92 = 62 + 60 − 30 placed labels).
5. **FF:** 768 cases on each of the two hyperplanes of item 1, between 28 and 112 on the others. Six, seven or all eight blocks of the second member are blocks of the first (100, 1,200, 1,672 cases in $F_aF_a$; 100, 1,168, 1,608 in $F_1F_2$).

## 6. The class nodes and what has to be closed

Files (`theorem-F-nodes.zip`; line $k$ of a `.nodes.txt` file belongs to line $k$ of the `.idx` file; node format of `universal-nodes-D.zip`: "6 asg_0 … asg_125", block number or −1): `f_class_nodes_100.nodes.txt` = lines 1 ($F_1$T), 2–7 ($F_1$D), 8–19 ($F_1$Q), 20 ($F_1$E), 21–41 ($F_1F_1$), 42–59 ($F_1F_2$), 60 ($F_2$T), 61–66 ($F_2$D), 67–78 ($F_2$Q), 79 ($F_2$E), 80–100 ($F_2F_2$); the same per list in `f1_t_classes`, `f1_d_classes`, `f1_q_classes`, `f1_e_classes`, `f1_f1_classes`, `f1_f2_classes`, `f2_…`; `f2_f1_classes` is the check list. `f_class_nodes_96.nodes.txt`: the same without the lines 24, 25, 83, 84 (the classes 3, 4 of $F_1F_1$ and of $F_2F_2$; class numbers start at 0, class $c$ of $F_1F_1$ is line $21+c$, class $c$ of $F_2F_2$ is line $80+c$). Index fields: class number, list, cases, $g$ of the representative, parameters of the second pattern as in `gpat6.cpp` (`img` for a second member of kind F: it is given by the node), $\sigma$ (digit $i$: block $i$ of the second pattern is block number digit−1 of the first, 0 = a block of its own), for FD `second_free`, `second_free_home`, `second_top_blocks`, for FF `exchanged_class` and `needed`, then placed labels, blocks, block sizes.

sha256: `f_class_nodes_100.nodes.txt` ef4a0822045389fb3a555aaffa3cac5b4be3d61eefac59e521491be9be727538; `f_class_nodes_96.nodes.txt` 62039191aab6b7a60baeaba25b532035459fc15b72500212236aac9954bc7b45; `f1_t_classes.nodes.txt` d7561c14ad617689ade4e8a851148fc10ae8fd40d1871382586caf1c3f7dd967; `f1_d_classes.nodes.txt` 812faceeb769631c4992b38ae19499a0bd3d787ab503676f0a8342d4240ee300; `f1_q_classes.nodes.txt` 4b0bfc1a302866267358af21d710be17c8e2afe6d94ee3e0678fe5c5785540de; `f1_e_classes.nodes.txt` 75e48506ba9fb92485aa85d17608fa361910287e0d7c3cd503be2810942d6f27; `f1_f1_classes.nodes.txt` 9e5b4b677c37b3eb0c6211788cd322f80d67e557a39cb17ab44f302b66296331; `f1_f2_classes.nodes.txt` 1d63563939b5dc69f8ca7b7a447dedc150259d6a9e690e57f2c75b48518b7f1b; `f2_t_classes.nodes.txt` a7106b99c48d0da998c4d54cf93e7554d353ebd0ce150292eb409be876d06527; `f2_d_classes.nodes.txt` 5ad87b904bdf0444191f2a12768af6f658370e94f38dd55a226c66932cff297a; `f2_q_classes.nodes.txt` dd0d11bd2f668521149c86c6fb83f4da5888d44e80f31ca423480bdad35ceb72; `f2_e_classes.nodes.txt` a6a169021dd5e05ae610f8ab97847f3630f54dafad9702f7429a27e9665274ca; `f2_f2_classes.nodes.txt` 7667a7646a96062e22a0813142f3c909578a45a9e80b664177d85541da35b15f; `f2_f1_classes.nodes.txt` 7a8ddf9b1002b0ed03cd9c5ed931376f751145ed3ee1b8cc0a10df314342997b.

**What has to be closed by trees.**
- FT, FQ, FE, FF nodes: all completions. The unplaced labels are free without restriction.
- FD nodes: the completions in which `second_free` is not in the block `second_free_home`; children as for the nodes of Theorem D. By Section 5.2 closing an FD node for all completions is also correct, only redundant.
- 96 nodes are enough (Step 7); closing all 100 is also correct.
- No universal node is needed: every use of the theorem has two hyperplanes.

**Thresholds: one table for the tree builders.** Two uses have to be kept apart.

*(a) Level 6 alone* (Corollary S8E, Propositions S8E-R and S8E-b of `reductions/corollary-S8E.md`). All class trees are used at 4725 (the 14 pair classes also at $\frac{3515297}{744}$). This chain ends at $\theta_T=\frac{14058613}{2976}=4723.9963$ (0.351488) and gains nothing from a level-5 floor below $\frac{290528307}{61504}=4723.7303$. Kind F is not needed for it: the two orbits lie on the bound floor of run J, not above it.

*(b) Level 7* (Proposition S9a of `reductions/level7-plan.md`). Every class node $N$ of a pair of kinds $(X,Y)$ has to be closed again, in the sense of the statement (G$_N$, $\theta$) of that plan, at some $\theta_N\le f_6+\kappa_6\max(w_X,w_Y)$, where $\kappa_6=\frac{103}{186}$, $f_6=\frac{M+62f_5}{63}$ and $w_X$ is a lower bound of $\omega_5$ on the pair-free partitions of kind $X$ with $K_5>f_5$. Kind F is needed as soon as $f_5<\frac{37484529}{7936}$. **At the floor $f_5=\frac{585615}{124}=4722.7016$** (strict; the lowest floor that needs no kind beyond F, as far as is known): $f_6=\frac{49194601}{10416}=4722.983967$, and **[computed, exact]**

| family of class nodes | pairs of kinds | nodes | $\max(w_X,w_Y)$ | threshold $\theta_N\le$ |
|---|---|---|---|---|
| Theorem W2 (top-blind pairs: positions A, B, twisted) | TT | as in `level7-plan.md`, Section 2 | $\frac{29}{16}$ | $\frac{98410111}{20832}=4723.9877$ |
| Theorem UV | T$\bar Q$ | 5 | $\frac{29}{16}$ | $\frac{98410111}{20832}=4723.9877$ |
| Theorem PP | $\bar Q\bar Q$ | 14 | $\frac{25}{16}$ | $\frac{32802409}{6944}=4723.8492$ |
| Theorem D | TD, $\bar Q$D, DD | 178 (33 + 21 + 124) | $\frac{17}{8}$ | $\frac{264553}{56}=4724.1607$ |
| Theorem E | ET, ED, EQ, EE | 80 | $\frac{39}{16}$ | $\frac{98417321}{20832}=4724.3338$ |
| **Theorem F** | FT, FD, FQ, FE, FF | 96 (of 100) | $\frac{331}{128}$ | $\frac{787352267}{166656}=4724.4160$ |

and then, with $M_6=\frac{878759}{186}$ (the level-6 bound of Corollary S8 at the floor of run I; it is not in the notation list of the companion notes), $\tau_7=\frac{M_6+126f_6}{127}=\frac{446266445}{94488}=4722.9960$, that is $V_2\le0.351414$ (rounded up), if the rest of the level-7 chain holds.

The $w$ used: $w_T=\frac{29}{16}$ **[proven]** (Corollary O3 of `omega-lower-bound.md`); $w_{\bar Q}=\frac{25}{16}$, $w_D=\frac{17}{8}$ **[computed]** (`census-below-4724.md`: the census is exhaustive for these two kinds; the set of B\* orbits is the same 20,163 at every floor between 4717.78 and 4723.55, and $\frac{17}{8}$ is the minimum of kind D at every floor from $\frac{2342783}{496}$ down to 4718); $w_E=\frac{39}{16}$ **[computed]** (above $\frac{585615}{124}$ the orbits of kind E are the 11 with $\frac{41}{16}$ and the 2 at $\frac{151131}{32}$ with $\frac{39}{16}$; kind E has 32 orbits in all); $w_F=\frac{331}{128}$. The binding values are those read from the record of the run at that floor.

**What is not known.** All class trees that exist, and those of Theorem E that are being checked now, close at 4725 only. At the floor $\frac{585615}{124}$ the 80 nodes of Theorem E would have to close again at $\frac{98417321}{20832}=4724.3338$ and the 96 nodes of Theorem F at $\frac{787352267}{166656}=4724.4160$ (and all other families at the values of the table). **Nobody knows yet whether they do**; the generator has to try. The only evidence is from below: the best completions found have $13440H_6=4709.17$ (E) and $4707.71$ (F), Section 7. No run at the lower floor is decided.

## 7. What is known about level 6 with a member of kind F

**Lower bound [computed, exact].** The lift of $F_1$ along the direction 32 (every label $(a,b)$ with $a\,\&\,31\ne0$ in the block of $(a\,\&\,31,b)$, $(32,0)$ in a new block, $(32,1)$ in the block 4; nine blocks) has $13440\,H_6=\frac{112985}{24}=4707.7083$. A local search over level-6 partitions whose restriction to $T_{32}$ is $F_1$ or $F_2$, the 64 other labels free (7,232 restarts, `h6search.cpp`, `logs_h6search_F.txt`; a lower bound only), found this value and nothing above it. For comparison: 4709.1667 with a member of kind E. **[opinion]** So no completion of the 100 nodes is expected within 16 units of the thresholds of Section 6; whether the trees close there depends on the bounds, not on this.

**Restrictions of a lift [computed]** (`freal.py`). The lift of $F_a$ along a direction has, besides $T_{32}$: 31 restrictions of kind $F_a$ (the hyperplanes that do not contain the direction of the lift; they are copies of $F_a$), 2 top-blind restrictions, 6 of kind E and 23 without a kind (the same for every placement of the two sub-labels that was tried). So the lists FT, FE and $F_aF_a$ are not empty for a reason: they contain the pairs of hyperplanes of the lift.

## 8. Use (to be checked by the reductions agent and Verifier 2)

Let the recorded set of a level-5 run at a strict floor $f_5\ge\frac{585615}{124}$ consist of partitions that are top-blind, pass the $\bar Q$ test, are of kind D, pass the E test, or are images of $F_1$ or $F_2$ (no other line above the bound floor). Then two hyperplanes of a level-6 partition with $K_5>f_5$ give one of the pairs of Theorems W2, UV, PP, D, E or one of (FT), (FD), (FQ), (FE), (FF), and the partition is a completion of an image of one of the 14 + 5 + 178 + 80 + 96 class nodes (or of a top-blind pair).

Whether the hypothesis holds is a level-5 question that I cannot settle: **[known-only]** above $\frac{585615}{124}$ I know, besides $\bar Q$ and D, exactly the 13 orbits of kind E (11 at $\frac{4686459}{992}$, 2 at $\frac{151131}{32}$) and $F_1,F_2$. An exhaustive enumeration of the partitions that contain the four big blocks of the E pattern as blocks (all 119,928,232 pair-free groupings of the 14 other labels, exact $K_5$, floor 4722) has ended **[computed]**: 95 orbits above 4722, all among the 192 known ones; above $\frac{37484529}{7936}$ five orbits of kind E, then $F_1$ and $F_2$, then the two E orbits at $\frac{151131}{32}$, and nothing else above $\frac{585615}{124}$ (`census-below-4724.md`, version 2, Section 5a). So *within that frame* the families found by closures are complete. 97 of the 192 known orbits lie outside the frame, and there the enumeration says nothing; it cannot replace a run. Run J decides it above its own floor $\frac{2342783}{496}=4723.3528$ only (expected there: the 11 orbits of kind E and, on the bound floor, $F_1$ and $F_2$). For the interval from $\frac{585615}{124}$ to $\frac{2342783}{496}$ a run of the solvers at the lower floor is needed; none is decided.

## 9. Files

`structure/theorem-F-nodes.zip`: `README.txt`; nodes and index files; `gpat6.cpp`, `gcheck.py`, `ftest.cpp`, `dump_gensF.py`, `gensF1.txt`, `gensF2.txt`, `stab_F1.txt`, `stab_F2.txt`, `orbitsD.cpp`, `mk_fnodes.py`, `fstruct.py`, `fswap.py`, `freal.py`, `fdescr.py`, `fdescr2.py`, `thresholds.py`, `thresholds_table.py`, `mk_ftest_self.py`, `h6search.cpp`, the job scripts; lists `dpat_F*.txt`, class and member files; logs; `SHA256SUMS.txt`.
