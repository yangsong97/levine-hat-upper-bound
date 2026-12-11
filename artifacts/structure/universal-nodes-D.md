# Universal class nodes for the third kind: a member that is top-blind up to one free class label (kind D)

Author: structure agent. Version 3 (2026-11-12; version 3: second enumeration complete for all three lists, check on level-6 partitions built from real orbits, levels 6 to 8 of family A searched; version 2: the conclusion of Theorem D states explicitly that the free labels are not in their home blocks, Section 2 and Step 6; home blocks in the index files; results of the second enumeration; optional stronger variant, Section 9). Status labels: **[proven]**, **[computed]** (exact, exhaustive at the level of patterns unless a sample is named), **[conjectured]**. Companion of `structure/lift-lemma.md` (Theorems PP and UV) and `structure/universal-nodes-UV.md`; same notation, same node format (level 6; directions $a=1,\dots,63$; label $(a,b)$ at index $2(a-1)+b$; line `6 asg_0 ... asg_125`, block id or `-1` = free). Programs, lists, logs: `structure/universal-nodes-D.zip`. Test program for single partitions: `structure/kind-test.zip`. Predicted orbits: `structure/kindD-orbits.zip`.

## 1. Definitions

Level 5: points $\mathbb F_2^5$, 62 labels $(a,b)$. A **plane** is $\rho=\{p,p+u,p+v,p+u+v\}$ (1,240 planes). The trace of a label on $\rho$ is the vector of its four values $a\cdot x+b$. The 48 labels whose trace has weight 2 are the **class labels** of $\rho$; the 14 others (constant trace) are the blind labels. A **class** is the set of the 8 labels with a given trace (6 classes); two classes are of the same type if their traces are complementary. A **top** is a division of the six classes into three pairs of classes of different types (8 tops). With $\alpha=a\cdot u$, $\beta=a\cdot v$, $\gamma=a\cdot p+b$ the classes are $C_{\alpha\beta\gamma}$, $(\alpha,\beta)\ne(0,0)$, and the type is $(\alpha,\beta)$.

- **Top-blind** for $(\rho,t)$ (addenda, Section 4.9): for each of the three pairs of $t$ the 16 labels of the pair lie in one block of $P$, and the three blocks $X_0,X_1,X_2$ are different.
- **Kind D** for $(\rho,t,l)$, $l$ a class label of $\rho$:
  - **(D1)** for each pair of $t$, its labels other than $l$ lie in one block, and the three blocks $X_0,X_1,X_2$ are different (so 47 class labels are placed as the top says);
  - **(D2)** $l$ does not lie in its home block (the block $X_i$ of the 15 other labels of its pair).

  Nothing else is assumed about $l$: it may lie in another of the three blocks or in any other block. (D1) alone is equivalent to "top-blind for $(\rho,t)$, or kind D for $(\rho,t,l)$". For a given plane, the top and the label $l$ are determined by $P$ (each class has at least 7 of its 8 labels in its block).
- **Member of B\***: as in `lift-lemma.md`, Section 1 (the $\bar Q$ test).

`kind_test` (`structure/kind-test.zip`) decides for a single partition, over all 1,240 planes and all 208,320 $\bar Q$ patterns: TOP (top-blind for some plane), QBAR, D ((D1) and (D2) for some plane), NONE. So the tested notion D is exactly the hypothesis of Theorem D below, not a weaker one.

Level 6: hyperplane $T_g=\{(a,b):a\cdot g=0\}$ (the labels constant on the cosets of $\langle g\rangle$; a level-5 space on $\mathbb F_2^6/\langle g\rangle$), $g=1,\dots,63$. $P|_T$ = restriction of $P$ to the labels of $T$. A **node** is a partial assignment of block numbers to labels; $P$ is a **completion** of a node $N$ if for any two labels placed by $N$: they lie in the same block of $P$ iff $N$ gives them the same number. $G_6$ = affine bijections of $\mathbb F_2^6$, with or without the exchange $b\mapsto b+1$, acting on labels.

## 2. Statement

**Theorem D [reduction steps proven in Section 3; the enumerations and the classes computed, exhaustive at the level of patterns].** Let $P$ be a partition of the 126 labels of level 6 and $T\ne T'$ hyperplanes such that $P|_T$ is of kind D, i.e. (D1) and (D2) hold for some $(\rho,t,l)$ on $T$.

- **(DT)** If $P|_{T'}$ is top-blind, then $P$ is a completion of a $G_6$-image of one of the **33 nodes** of `d_top_classes.nodes.txt`.
- **(QD)** If $P|_{T'}$ is a member of B\*, then $P$ is a completion of a $G_6$-image of one of the **21 nodes** of `bstar_d_classes.nodes.txt`.
- **(DD)** If $P|_{T'}$ is of kind D ((D1), (D2) for some $(\rho',t',l')$ on $T'$), then $P$ is a completion of a $G_6$-image of one of the **124 nodes** of `d_d_classes.nodes.txt`.

(Blocks renamed. $P$ need not be pair-free. 178 nodes in all.)

**In each case the conclusion holds in this sharper form: $P$ is a completion of $\varphi(N)$ for a class node $N$ and a $\varphi\in G_6$ such that no free label of $N$ lies, after $\varphi$, in its home block.** Here each node $N$ has one free label (DT, QD) or two (DD; in some classes the two are the same label), and the home block of a free label is the block of $N$ that contains the 15 other labels of its pair (fields `first_free`, `first_free_home`, `second_free`, `second_free_home` of the `.idx` files; for a label that is free for both members the two home blocks are the same block of the node).

**What has to be closed by trees.** For a class node $N$: the completions of $N$ in which every free label is outside its home block (the free label in another block of its top, in another block of the node, or in a new block). The completions with a free label in its home block are not part of the statement: there that member is top-blind, and the configuration is one of Theorem W2 (the other member top-blind), of Theorem UV (the other member in B\*: the five UV nodes), or of (DT) (the other member of kind D with its own free label outside its home block). The child "free label in its home block" of a DT node is a class node of two top-blind members; such nodes have completions at exactly 4725 and cannot be closed by a tree below that.

What the nodes place. A node places 47 class labels of the D member (all except its free label) and the 48 class labels of the top-blind member, the 48 pattern labels $Y_0\cup\dots\cup Y_3$ of the member of B\*, or the 47 class labels of the second D member. **The free labels are unplaced in every node** (Section 5): nothing about the position of a free label is used, except (D2) in the proof.

The case "free label in its home block" is not a case of Theorem D: then (D2) fails and the member is top-blind for $(\rho,t)$; such pairs are covered by Theorem W2 (both top-blind), Theorem UV (B\* and top-blind) or (DT).

**Use (analogue of statement (G) of `verification2/universal-nodes-check.md`; to be checked by Verifier 2).** Let $f<M$, $\tau=\max(4725,\frac{M+62f}{63})$. Assume (CERT$'_f$) with a recorded set in which every recorded partition is top-blind, or passes the $\bar Q$ test, or is of kind D (`kind_test`: no line NONE), and assume that the 14 pair nodes, the 5 UV nodes and the 178 nodes of this note are closed at $\tau$ by rules valid for every completion and invariant under $G_6$. Then two hyperplanes with $K_5>f$ give one of: both top-blind (W2); B\*, top-blind (UV); B\*, B\* (PP); D, top-blind (DT); B\*, D (QD); D, D (DD); hence $13440\,H_6(P)\le\tau$ as in (G). $\frac{M+62f}{63}\le4725$ iff $f\le\frac{145295517}{30752}=4724.750163$; at $f=4725$ the value is $\frac{M+292950}{63}=4725.2459$ (0.351581).

## 3. Proof of the reduction [proven]

**Step 1 (reference position).** For (DT) and (DD) let $T$ carry the D member; for (QD) exchange the names so that $T$ carries the member of B\*. The stabiliser of a hyperplane in $G_6$ induces all of $G_5$ on it. $G_5$ is transitive on planes; the stabiliser of a plane induces the 48 maps of the plane (24 affine maps, with or without the exchange), and these are transitive on the 8 tops (6 of the 48 fix the reference top; [computed], `orbitsD.py`). For B\*, $G_5$ is transitive on systems (lift lemma, Step A). So there is $\varphi\in G_6$ with $\varphi(T)=T_{32}$ taking $(\rho,t)$ to the reference plane and top
$$\rho_0=\{0,1,2,3\},\quad \alpha=a_0,\ \beta=a_1,\ \gamma=b\ (a<32),\quad t_0=\{C_{100},C_{010}\},\{C_{101},C_{110}\},\{C_{011},C_{111}\}\ \text{with blocks }X_0,X_1,X_2,$$
respectively the system of the member of B\* to $(0;4,8,16;0)$. The other hyperplane becomes $T_w$, $w\ne32$. If $w\ge32$, the map $x\mapsto x+(c\cdot x)\,32$ with $c<32$, $c\cdot w=1$ fixes every label of $T_{32}$ and takes $T_w$ to $T_{w-32}$. So we may assume $T=T_{32}$ in reference position and $T'=T_g$, $1\le g\le31$. The properties top-blind, kind D, member of B\* are invariant under these maps (they are defined by planes, traces and systems).

**Step 2 (the second pattern).** On $T_g$, read in $\mathbb F_2^6/\langle g\rangle$, the second member has a plane $\rho'=p+\langle u,v\rangle$ (one of 1,240), a top $t'$ (one of 8) and, if it is of kind D, a free class label $l'$ (one of 48); blocks $X'_0,X'_1,X'_2$.

**Step 3 (identification).** Let the first member have the blocks $F_0,\dots,F_{n-1}$ ($n=3$: $X_0,X_1,X_2$; $n=4$: $B_0,\dots,B_3$); they are different blocks of $P$, and so are $X'_0,X'_1,X'_2$. Define $\sigma(i)=j$ if $X'_i$ and $F_j$ are the same block of $P$, and $\sigma(i)$ undefined if $X'_i$ is none of the $F_j$. Then $\sigma$ is a partial injection, and:
1. if a label is placed by the first pattern in $F_j$ and by the second in $X'_i$ (free labels are placed by neither), then $\sigma(i)=j$;
2. (first member in B\*) if a mixture label of class $(2,c)$ is placed by the second pattern in $X'_i$, then $\sigma(i)\in\{c,c+2\}$ (mixture rule).

These are the consistency conditions of the program. They are necessary; nothing is claimed about sufficiency (a superfluous case does no harm).

**Step 4 (cases left out).** The program leaves out the cases in which the free label $l$ of a D member is placed by the other pattern in a block that $\sigma$ identifies with the home block of $l$. In such a case $l$ would lie in its home block, against (D2). So they do not occur.

**Step 5 (the node).** The node of the case $(g,l,\rho',t',l',\sigma)$ places the labels of the first pattern (without $l$) with the numbers $0,\dots,n-1$ and the labels of the second pattern (without $l'$) with the number $\sigma(i)$, or with a new number for each $i$ where $\sigma$ is undefined. By 1. no label gets two numbers (the program stops otherwise). Equal numbers mean the same block and different numbers different blocks, by the definition of $\sigma$ and because the blocks of each pattern are different. So $P$ is a completion of this node.

**Step 6 (classes).** The listed cases are joined by maps of $G_6$ that fix $T_{32}$ and the reference pattern (first member D: 6 maps $x\mapsto x+(c\cdot x+s)32$, 12 shears $x\mapsto x+(\lambda\cdot x)w$ with $\lambda\in\{4,8,16\}$, $w\in\{1,2,4,8,16\}\setminus\{\lambda\}$, the 6 symmetries of the reference top; first member in B\*: the 22 maps of `orbits6.py`), followed, when the second hyperplane becomes $T_w$ with $w\ge32$, by the map of Step 1. Each map $s$ acts on cases: it takes the patterns, the free labels and $\sigma$ of a case to those of a case in reference position (the first pattern is fixed as a set of three, respectively four, blocks; for a D member $s$ permutes the class labels of the reference plane and takes home blocks to home blocks), and the node of the image case is the image of the node; the image is listed ([computed]: 0 images outside the list in each mode). In each list no two cases have the same $(g,\text{node})$ ([computed]), so the classes of nodes computed by the programs are classes of cases. Hence the case of $P$ is the image, under an element $s$ of $G_6$, of the case of its class representative, with free labels and home blocks corresponding; $s^{-1}$ takes $P$ to a completion of the class node in which, by (D2), no free label lies in its home block.

**Step 7 (exchange of the members in (DD)).** For a case of (DD) let $\varphi\in G_6$ take $T_g$ to $T_{32}$ and the second pattern to the reference pattern (Step 1 with the roles exchanged). The image of the node is the node of a listed case with the members exchanged ([computed] for the 195 class representatives: all 195 images are listed cases; the induced map on classes is an involution with 53 fixed classes and 71 pairs). So the class node of a class and that of its exchanged class are $G_6$-images of each other, with free labels and home blocks corresponding (the exchanged case is a case, and cases are determined by their nodes), and one node per pair suffices: $53+71=124$. $\square$

## 4. The enumeration [computed]

Program `dpat6.cpp` (own code; `dpat6 MODE OUT`), for $g=1,\dots,31$, all 1,240 planes of $\mathbb F_2^6/\langle g\rangle$ (found as distinct sets of six classes; count checked), the 8 tops, all free labels, all partial injections (34 from three blocks to three, 73 from three to four), with conditions 1, 2 and the omission of Step 4:

| mode | first member on $T_{32}$ | second member on $T_g$ | pattern pairs tested | consistent cases | classes | nodes published |
|---|---|---|---|---|---|---|
| DT | kind D (48 free labels) | top-blind | 14,760,960 | 60,672 | 33 | 33 |
| QD | member of B\* | kind D (48 free labels) | 14,760,960 | 4,608 | 21 | 21 |
| DD | kind D | kind D | 708,526,080 | 2,345,472 | 195 | 124 (after Step 7) |
| TT (for comparison) | top-blind | top-blind | 307,520 | 1,616 | 13 | not needed (Theorem W2) |
| QT (for comparison) | member of B\* | top-blind | 307,520 | 128 | 5 | the nodes of Theorem UV |

Checks.
- Mode QT of this program gives exactly the 128 triples of Theorem UV (the list of `qtop6.cpp`, an earlier program), node by node.
- Classes: `orbitsD.py` (Python) and `orbitsD.cpp` (C++, needed for DD) give byte-identical class files for DT, QD, TT; 0 images outside the list in every mode; no two cases with the same $(g,\text{node})$.
- Exchange (Step 7): `swapD.py` + `orbitsD` look-up: 195 of 195 exchanged representatives are listed cases; involution.
- Second enumeration, written separately from the definitions (`dcheck.py`: Python sets, classes by traces, tops as pairings of traces, identifications as partial matchings), compared as sets of $(g,\text{node})$ with the lists (`logs_dcheck.txt`): **QD, all 31 $g$: 4,608 cases, identical. DT, all 31 $g$: 60,672 cases, identical. DD, $g\in\{1,4,7,13,30\}$ with the first free label in $\{(1,0),(5,0),(7,1),(21,1)\}$: 75,144 cases, identical.** **DD, $g=1,2,3,4$ complete: $3\times737{,}024+4{,}800$ cases, identical** (`logs_dcheck2.txt`). The DD list has 4,800 cases for every $g\ge4$, and the class maps act transitively on the normals $g=4,\dots,31$ (`g_orbits.py`: two orbits, $\{1,2,3\}$ and $\{4,\dots,31\}$); the set of consistent cases is invariant under the class maps (they transport patterns, free labels and $\sigma$), the list is closed under them (0 images outside), and the maps are injective, so for $g\ge5$ the list (4,800 cases) contains the image of the true set at $g=4$ (4,800 cases) and is equal to the true set. So all three lists are confirmed by the second enumeration.
- **Level-6 partitions built from real orbits** (`realcheck.py`, `logs_realcheck.txt`): for 100 orbits of kind D (60 above 4725, 40 below) the cylinder lift of the home partition to level 6 with one or two labels moved has 32 hyperplanes with top-blind or kind-D restrictions; for 900 pairs (D, top-blind) and 2,100 pairs (D, D; 1,481 with the same free label for both members) the first member was moved to the reference position by a map of $G_6$ found by that program and the node of the pair looked up: **all 3,000 are listed cases** (3 classes of DT and 5 of DD occur; the lifts are special configurations, so this tests the transport and the node construction, not the completeness).
- Not checked by a second party yet. Verifier 2 checks the enumeration.

## 5. Structure of the lists [computed]

Program `dstruct.py`, over the complete lists:

1. **In no consistent case is a free label placed by the other member.** (If the other pattern places the free label at all, every consistent identification puts it into its home block: the omitted cases of Step 4.) Hence in all 178 nodes the free labels are unplaced.
2. **Every case is a case without free labels, with the free labels removed.** With the same $(g,\rho',t',\sigma)$: every DT case is a TT case, every QD case a QT case (one of the 128 triples of Theorem UV), every DD case a TT case; the node is the node of that case minus the free labels.
3. Conversely: DT = all (TT case, $l$) with $l$ a class label of the first plane that the second pattern does not place (60,672). QD = all (QT case, $l'$) with $l'$ a class label of the second plane that is not one of the 48 pattern labels of the first member ($128\times36=4{,}608$). DD = all (TT case, $l$, $l'$) with $l$ placed by the first pattern only and $l'$ by the second only (2,328,576), together with all (TT case, $l=l'$) with $l$ a class label of both planes (16,896).

**Corollary [proven from Theorem D and 1.-3.].** In the situation of Theorem D, moving the free label(s) into the home block(s) gives a partition $P^\circ$ whose restrictions to $T$ and $T'$ are top-blind and top-blind (cases DT, DD), respectively in B\* and top-blind (case QD), in a consistent position: $P^\circ$ is a completion of a $G_6$-image of a TT node, respectively of one of the five UV nodes. So every configuration of Theorem D is a configuration of Theorem W2 or UV with one or two labels moved; a D node is a W2/UV class node with one or two labels set free.

Remark for closing the nodes. The completions of a D node with the free label in its home block are completions of a TT or UV node; so a D node cannot be closed below what holds for those. No further statement about closability is made here.

## 6. The class nodes

Files in the archive: `d_top_classes.nodes.txt` (33 lines), `bstar_d_classes.nodes.txt` (21), `d_d_classes.nodes.txt` (124); line $k$ of a `.nodes.txt` file belongs to line $k$ of the `.idx` file (class number of the class file, cases, $g$, free labels, plane $(p;u,v)$ and top number of the second pattern as in `dpat6.cpp`, $\sigma$ (digit $i$: block $X'_{i-1}$ is the block number digit$-1$ of the first pattern, 0 = none), placed labels, blocks, block string). `first_free_home`, `second_free_home`: the home block (block number in the node) of each free label. For DD the `.idx` line also names the exchanged class.

sha256: `d_top_classes.nodes.txt` 979b09cb04a2d2b4194d6f8d895f60ad2394b59e23b8cc31798a80cb855056b2; `bstar_d_classes.nodes.txt` 2c6ae458ad872a35b207a86495733bcca8c02a00d463011d14f894f49244f876; `d_d_classes.nodes.txt` 78e911acc7e29c61e97a2169cdadf9c3f3242cf098b98e4abd22b20b58646b21.

### 6.1 (DT): kind D on $T_{32}$, top-blind on $T_g$ (33 classes)

| class | cases | $g$ | free label of the first member (its home block in the node) | free label of the second member (its home block) | second plane $(p;u,v)$ | top | $\sigma$ | placed labels | blocks | labels per block |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 5376 | 4 | (5,0) (home: block0) | none (home: -) | (0;1;2) | 0 | 123 | 71 | 3 | 23,24,24 |
| 1 | 2688 | 1 | (1,0) (home: block1) | none (home: -) | (0;4;32) | 1 | 132 | 87 | 3 | 32,27,28 |
| 2 | 2688 | 1 | (1,0) (home: block1) | none (home: -) | (0;4;32) | 0 | 132 | 87 | 3 | 32,27,28 |
| 3 | 2688 | 1 | (1,0) (home: block1) | none (home: -) | (0;4;32) | 0 | 130 | 87 | 4 | 16,27,28,16 |
| 4 | 2688 | 1 | (1,0) (home: block1) | none (home: -) | (0;4;32) | 1 | 130 | 87 | 4 | 16,27,28,16 |
| 5 | 2688 | 1 | (1,0) (home: block1) | none (home: -) | (2;4;32) | 1 | 312 | 87 | 3 | 32,27,28 |
| 6 | 2688 | 1 | (1,0) (home: block1) | none (home: -) | (2;4;32) | 0 | 312 | 87 | 3 | 32,27,28 |
| 7 | 2688 | 1 | (1,0) (home: block1) | none (home: -) | (2;4;32) | 0 | 310 | 87 | 4 | 16,27,28,16 |
| 8 | 2688 | 1 | (1,0) (home: block1) | none (home: -) | (2;4;32) | 1 | 310 | 87 | 4 | 16,27,28,16 |
| 9 | 2688 | 1 | (1,1) (home: block2) | none (home: -) | (0;4;32) | 0 | 132 | 87 | 3 | 28,28,31 |
| 10 | 2688 | 1 | (1,1) (home: block2) | none (home: -) | (0;4;32) | 1 | 132 | 87 | 3 | 28,28,31 |
| 11 | 2688 | 1 | (1,1) (home: block2) | none (home: -) | (0;4;32) | 0 | 130 | 87 | 4 | 28,28,15,16 |
| 12 | 2688 | 1 | (1,1) (home: block2) | none (home: -) | (0;4;32) | 1 | 130 | 87 | 4 | 28,28,15,16 |
| 13 | 2688 | 1 | (1,1) (home: block2) | none (home: -) | (2;4;32) | 0 | 312 | 87 | 3 | 28,28,31 |
| 14 | 2688 | 1 | (1,1) (home: block2) | none (home: -) | (2;4;32) | 1 | 312 | 87 | 3 | 28,28,31 |
| 15 | 2688 | 1 | (1,1) (home: block2) | none (home: -) | (2;4;32) | 0 | 310 | 87 | 4 | 28,28,15,16 |
| 16 | 2688 | 1 | (1,1) (home: block2) | none (home: -) | (2;4;32) | 1 | 310 | 87 | 4 | 28,28,15,16 |
| 17 | 1344 | 1 | (2,0) (home: block0) | none (home: -) | (0;4;32) | 1 | 132 | 87 | 3 | 27,32,28 |
| 18 | 1344 | 1 | (2,0) (home: block0) | none (home: -) | (0;4;32) | 0 | 132 | 87 | 3 | 27,32,28 |
| 19 | 1344 | 1 | (2,0) (home: block0) | none (home: -) | (0;4;32) | 0 | 130 | 87 | 4 | 27,16,28,16 |
| 20 | 1344 | 1 | (2,0) (home: block0) | none (home: -) | (0;4;32) | 1 | 130 | 87 | 4 | 27,16,28,16 |
| 21 | 1344 | 1 | (2,0) (home: block0) | none (home: -) | (2;4;32) | 0 | 312 | 87 | 3 | 27,32,28 |
| 22 | 1344 | 1 | (2,0) (home: block0) | none (home: -) | (2;4;32) | 1 | 312 | 87 | 3 | 27,32,28 |
| 23 | 1344 | 1 | (2,0) (home: block0) | none (home: -) | (2;4;32) | 0 | 310 | 87 | 4 | 27,16,28,16 |
| 24 | 1344 | 1 | (2,0) (home: block0) | none (home: -) | (2;4;32) | 1 | 310 | 87 | 4 | 27,16,28,16 |
| 25 | 192 | 1 | (1,0) (home: block1) | none (home: -) | (0;2;32) | 1 | 132 | 79 | 3 | 32,23,24 |
| 26 | 192 | 1 | (1,0) (home: block1) | none (home: -) | (0;2;32) | 0 | 132 | 79 | 3 | 32,23,24 |
| 27 | 192 | 1 | (1,0) (home: block1) | none (home: -) | (0;2;32) | 0 | 130 | 79 | 4 | 16,23,24,16 |
| 28 | 192 | 1 | (1,0) (home: block1) | none (home: -) | (0;2;32) | 1 | 130 | 79 | 4 | 16,23,24,16 |
| 29 | 192 | 1 | (1,1) (home: block2) | none (home: -) | (0;2;32) | 0 | 132 | 79 | 3 | 24,24,31 |
| 30 | 192 | 1 | (1,1) (home: block2) | none (home: -) | (0;2;32) | 1 | 132 | 79 | 3 | 24,24,31 |
| 31 | 192 | 1 | (1,1) (home: block2) | none (home: -) | (0;2;32) | 0 | 130 | 79 | 4 | 24,24,15,16 |
| 32 | 192 | 1 | (1,1) (home: block2) | none (home: -) | (0;2;32) | 1 | 130 | 79 | 4 | 24,24,15,16 |

### 6.2 (QD): member of B\* on $T_{32}$, kind D on $T_g$ (21 classes)

| class | cases | $g$ | free label of the first member (its home block in the node) | free label of the second member (its home block) | second plane $(p;u,v)$ | top | $\sigma$ | placed labels | blocks | labels per block |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 256 | 8 | none (home: -) | (36,0) (home: block0) | (0;4;16) | 0 | 123 | 71 | 4 | 19,20,20,12 |
| 1 | 256 | 8 | none (home: -) | (36,1) (home: block1) | (0;4;16) | 0 | 123 | 71 | 4 | 20,19,20,12 |
| 2 | 256 | 8 | none (home: -) | (48,0) (home: block0) | (0;4;16) | 0 | 123 | 71 | 4 | 19,20,20,12 |
| 3 | 256 | 16 | none (home: -) | (32,0) (home: block2) | (0;8;32) | 1 | 341 | 87 | 4 | 28,12,23,24 |
| 4 | 256 | 16 | none (home: -) | (32,0) (home: block2) | (0;8;32) | 0 | 341 | 87 | 4 | 28,12,23,24 |
| 5 | 256 | 16 | none (home: -) | (32,0) (home: block2) | (0;8;32) | 1 | 342 | 87 | 4 | 12,28,23,24 |
| 6 | 256 | 16 | none (home: -) | (32,0) (home: block2) | (0;8;32) | 0 | 342 | 87 | 4 | 12,28,23,24 |
| 7 | 256 | 16 | none (home: -) | (32,0) (home: block2) | (0;8;32) | 0 | 340 | 87 | 5 | 12,12,23,24,16 |
| 8 | 256 | 16 | none (home: -) | (32,0) (home: block2) | (0;8;32) | 1 | 340 | 87 | 5 | 12,12,23,24,16 |
| 9 | 256 | 16 | none (home: -) | (32,1) (home: block0) | (0;8;32) | 1 | 341 | 87 | 4 | 27,12,24,24 |
| 10 | 256 | 16 | none (home: -) | (32,1) (home: block0) | (0;8;32) | 0 | 341 | 87 | 4 | 27,12,24,24 |
| 11 | 256 | 16 | none (home: -) | (32,1) (home: block1) | (0;8;32) | 1 | 342 | 87 | 4 | 12,27,24,24 |
| 12 | 256 | 16 | none (home: -) | (32,1) (home: block1) | (0;8;32) | 0 | 342 | 87 | 4 | 12,27,24,24 |
| 13 | 256 | 16 | none (home: -) | (32,1) (home: block4) | (0;8;32) | 0 | 340 | 87 | 5 | 12,12,24,24,15 |
| 14 | 256 | 16 | none (home: -) | (32,1) (home: block4) | (0;8;32) | 1 | 340 | 87 | 5 | 12,12,24,24,15 |
| 15 | 128 | 16 | none (home: -) | (8,0) (home: block3) | (0;8;32) | 1 | 341 | 87 | 4 | 28,12,24,23 |
| 16 | 128 | 16 | none (home: -) | (8,0) (home: block3) | (0;8;32) | 0 | 341 | 87 | 4 | 28,12,24,23 |
| 17 | 128 | 16 | none (home: -) | (8,0) (home: block3) | (0;8;32) | 1 | 342 | 87 | 4 | 12,28,24,23 |
| 18 | 128 | 16 | none (home: -) | (8,0) (home: block3) | (0;8;32) | 0 | 342 | 87 | 4 | 12,28,24,23 |
| 19 | 128 | 16 | none (home: -) | (8,0) (home: block3) | (0;8;32) | 0 | 340 | 87 | 5 | 12,12,24,23,16 |
| 20 | 128 | 16 | none (home: -) | (8,0) (home: block3) | (0;8;32) | 1 | 340 | 87 | 5 | 12,12,24,23,16 |

### 6.3 (DD): 124 classes

By (placed labels, blocks): (70,3): 5, (71,3): 1, (78,3): 12, (78,4): 12, (79,3): 2, (79,4): 2, (86,3): 42, (86,4): 42, (87,3): 3, (87,4): 3. The table is `d_d_classes_table.md` in the archive (124 rows).

## 7. The orbits of kind D that are known [computed], and what is not known

Source: every single-label move (to another block or to a new block) from every representative of the five top levels of family A (49,365 orbits = the complete levels $N_s=82944,\dots,81664$); kept: pair-free, $K_5>\frac{18899}4$, not top-blind. Such a partition is of kind D by definition.

| from level | 13440 $H_5$ of the neighbours | orbits | labelled partitions | $K_5$ |
|---|---|---|---|---|
| 1 ($N_s=82944$, 1,161 orbits) | $\frac{146685}{31}=4731.7742$ | 30,651 | 2,068,187,627,520 | 15 values, $\frac{4688139}{992}=4725.9466$ to $\frac{1172211}{248}=4726.6573$ |
| 2 ($N_s=82432$, 3,444 orbits) | $4730.0806$ | 37,536 | 2,826,059,120,640 | 8 values, $\frac{9373905}{1984}=4724.7505$ to $\frac{18748797}{3968}=4724.9992$ |
| 3, 4, 5 | | 0 | | |

Every one of the 68,187 orbits: `kind_test` gives D with exactly one plane, not top-blind, not in B\*, and **the free label lies in a fourth block** (`to=out`), never in another block of the top. $K_5$ per value: `logs_mk_expected.txt` in `structure/kindD-orbits.zip`.

Closure tests at depth 1 (all single-label moves, pair-free, $K_5>\frac{18899}4$, not top-blind):
- from the 8,085 orbits of B\* above $\frac{18899}4$: 128,263 partitions, **all members of B\***;
- from the 68,187 orbits of kind D: 375,009 partitions, **all of kind D**, and they lie in exactly the 68,187 known orbits (0 new orbits, 0 known orbits not reached); exactly one top-blind neighbour per orbit (the home partition);
- from family A: kind D by definition (the table).

So no fourth kind lies within one label move of the three known kinds above $\frac{18899}4$.

**Not known / not proven.** (a) That the two files contain all orbits of kind D above the floors. Evidence: the set is closed under single-label moves (above), and the levels 6, 7, 8 of family A ($N_s=81408,81344,81280$; 99,126 pair-free orbits) have **no** single-label neighbour that is pair-free, not top-blind and above $\frac{18899}{4}$ (47,590,940 candidates). Open: homes on levels below 8, or top-blind partitions outside the computed levels. (b) That no fourth kind exists above $\frac{18899}4$ or above 4725 **[conjectured]**; the measurement run decides. (c) Whether the 178 nodes can be closed at 4725.

## 8. Optional stronger variant: the free label in a fourth block

In all 68,187 known orbits of kind D the free label lies in none of the three blocks of its top (`kind_test`: `to=out`). If a recorded set has this property for every D line, the hypothesis (D2) can be replaced by

- **(D2$'$)** $l$ lies in none of the three blocks $X_0,X_1,X_2$ of $(\rho,t)$.

**Theorem D$'$ [proven from Theorem D].** In the situation of Theorem D with (D2$'$) for every D member, $P$ is a completion of a $G_6$-image of one of the nodes of `d_top_classes_strong.nodes.txt` (49 nodes), `bstar_d_classes_strong.nodes.txt` (48), `d_d_classes_strong.nodes.txt` (399).

*Proof.* By Theorem D in its sharper form, an image $\tilde P$ of $P$ is a completion of a class node $N$, and by (D2$'$) (invariant under the maps) each free label of $N$ lies in a block of $\tilde P$ that is none of the three blocks of its own pattern. That block is either a block of $N$ that is not one of these three, or a block that contains no placed label of $N$. The strong nodes of $N$ are all these possibilities: each free label in a block of $N$ other than the three blocks of its own pattern, or in a new block; two free labels in new blocks: the same new block or two different ones; a label that is free for both members: a new block (every block of $N$ belongs to one of the two patterns). So $\tilde P$ is a completion of exactly one strong node of $N$. $\square$

Program `mk_strong.py`; index files `*_strong.idx` (parent class and the block of each free label). Per class 1 or 2 strong nodes (DT), 2 or 3 (QD), 1, 2 or 5 (DD). For QD the mixture rule of the member of B\* is not used to discard strong nodes (a free label that is a mixture label of the first member may be listed in a block that the rule forbids; superfluous nodes do no harm). These nodes are the children "another block of the node / new block" of the weak nodes; the children "another block of the top" are dropped. Use only if the weak nodes do not close; the test of the hypothesis is then "every D line of `kind_test` has `to=out`" (for a partition with several D planes the field refers to the first one, which suffices when it says `out`).

## 9. Files (`structure/universal-nodes-D.zip`)

`dpat6.cpp` (enumeration), `orbitsD.py`, `orbitsD.cpp`, `dump_gens.py`, `orbits6.py` (classes), `swapD.py` (exchange), `dstruct.py` (Section 5), `dcheck.py` (second enumeration), `mk_dnodes.py`, `mk_strong.py`; lists `dpat_DT.txt`, `dpat_QD.txt`, `dpat_TT.txt`, `dpat_QT.txt` (the DD list, 354 MB, is not included: `dpat6 DD` writes it in two minutes); class files `dpat_*_classes.txt`; node, index and table files; logs. Build and run: `README.txt` in the archive.
