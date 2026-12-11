# Universal class-only nodes for a member of B\* against a top-blind member (replacements for the nodes $U$ and $V$)

Author: structure agent. Status labels: **[proven]**, **[computed]**. Version 1 (2026-11-12). Companion of `structure/universal-nodes-N2-N3.md` (two members of B\*). Node lines in the format of `reductions/exception-nodes-K4730.zip` (level 6; directions $a=1,\dots,63$ as vectors of $\mathbb F_2^6$; label $(a,b)$ has index $2(a-1)+b$; line `6 asg_0 ... asg_125`, block id or `-1` = free). Programs, lists and logs: `structure/universal-nodes-UV.zip`.

## 1. Statement

**Theorem UV [reduction steps proven in Section 4; the enumeration and the classes computed, exhaustive at the level of patterns].** Let $P$ be a partition of the 126 labels of level 6 with two hyperplanes $T\ne T'$ such that $P|_T$ is a member of B\* (it is $\bar Q$-blind for a pattern and obeys the mixture rule; any level of B\*) and $P|_{T'}$ is top-blind. Then $P$ is a completion of the image, under an element of $G_6$, of one of the **five class-only nodes** of Section 5 (blocks renamed). The five nodes place only class labels: the 48 $\bar Q$ class labels of the pattern on $T$ and the 48 class labels of the plane on $T'$.

Consequences.
- If the five nodes are closed at a threshold $\tau$ by rules that hold for every completion and are invariant under $G_6$ (rules (D), (F)), then $13440\,H_6(P)\le\tau$ for every such $P$. No list of exception orbits enters: the nodes $U(e,g,\rho,\pi)$ and $V(e,g,\ell,t,Z)$ of `reductions/d6-shallow-addenda.md`, Section 4.8, for **every** exception $e$ in B\* are completions of images of these five nodes.
- By type of the normal of $T\cap T'$ in the pattern of $P|_T$ (types O, T, W of `structure/bstar-orbits.zip`): type O never occurs (a restriction of type O of a member of B\* is never top-blind for a consistent pattern); type T occurs only with the plane not through the direction of $T$ (case (U) of the reductions agent: one class, node $U^\*$); type W occurs only with the plane through that direction (case (V): four classes, nodes $V^\*_a,\dots,V^\*_d$), and only for two of the three normals of type W.
- Not covered: exceptions that are not $\bar Q$-blind (the third kind, $K_5\le 1172211/248$).

**Check against the published per-orbit nodes [computed].** All 20,928 nodes $U$ (all lifts) and all 1,536 nodes $V$ of `reductions/exception-nodes-K4730.zip` for the 654 orbits with $K_5>4730$ are completions of images of the five nodes (program `uvcheck.py`: the root $e$ is moved to the reference position with its coordinate system from `structure/bstar-orbits.zip`, then containment is tested literally): $U\to$ class 0 (20,928 nodes, 654 orbits); $V\to$ classes 1, 2 (304 nodes each, $Z$ = one of the two other blocks of the pattern) and classes 3, 4 (464 nodes each, $Z$ = another block of $e$ or a new block); 38 orbits each. No node is left over, and each is covered by exactly one triple of Section 3.

## 2. Setting

Reference position. $T=T_{32}$ (directions $1,\dots,31$), pattern $\pi_0$ = system $(0;4,8,16;0)$: for $a<32$, $\alpha=\lfloor a/4\rfloor$, $c=b$;
- $\alpha=0$: sub-directions 1, 2, 3 (six labels, free);
- $\alpha=2$: mixture directions 8, 9, 10, 11; the label $(a,c)$ lies in $B_c$ or $B_{c+2}$ (mixture rule of B\*);
- $\alpha\in\{1,3,4,5,6,7\}$: the label $(a,b)$ lies in $B_j$, $j$ from the table ($Y_j\subseteq B_j$, four different blocks):

| $\alpha$ | 1 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| $b=0$ | $B_0$ | $B_2$ | $B_0$ | $B_1$ | $B_1$ | $B_0$ |
| $b=1$ | $B_1$ | $B_3$ | $B_2$ | $B_2$ | $B_3$ | $B_3$ |

Second hyperplane $T_g=\{(a,b):a\cdot g=0\}$, $g\in\{1,\dots,31\}$; $G=T_{32}\cap T_g$ (15 directions); the 16 outer directions are the $a\ge32$ with $a\cdot g=0$.

Top-blind pattern on $T_g$ (addenda, Section 4.9, read in $\mathbb F_2^6/\langle g\rangle$): a plane $\rho=p+\langle u,v\rangle$ ($p,u,v$ representatives modulo $g$; $u,v,u+v\notin\langle g\rangle$); for a label of $T_g$: $\alpha'=a\cdot u$, $\beta'=a\cdot v$, $\gamma'=a\cdot p+b$ (well defined because $a\cdot g=0$); class labels: $(\alpha',\beta')\ne(0,0)$; six classes $C_{\alpha'\beta'\gamma'}$ of 8 labels; a top $t$ = three pairs of classes of different types; $P|_{T_g}$ is top-blind for $(\rho,t)$ iff each class lies in one block and two classes share a block iff they form a pair of $t$. The three blocks are $X_0,X_1,X_2$.

Identification. $\sigma$: a partial injection from $\{X_0,X_1,X_2\}$ to $\{B_0,\dots,B_3\}$; $\sigma(i)=j$ means "$X_i$ and $B_j$ are the same block of $P$", $\sigma(i)$ undefined means "$X_i$ is none of the four blocks" (73 partial injections).

**Consistency.** $(\rho,t,\sigma)$ is *consistent* (for $g$) if
1. a label of $G$ that lies in $Y_j$ and in a class of $X_i$ forces $\sigma(i)=j$;
2. a mixture label of $\pi_0$ of class $(2,c)$ that lies in a class of $X_i$ forces $\sigma(i)\in\{c,c+2\}$.

Sub-labels of $\pi_0$ and sub-labels of $\rho$ impose nothing.

**Node of a triple.** $N(g,\rho,t,\sigma)$: placed are the 48 labels of $Y_0\cup\dots\cup Y_3$ (in $B_0,\dots,B_3$) and the 48 class labels of $\rho$ on $T_g$ (class of the pair $i$ in $X_i$); $X_i$ is the block $B_{\sigma(i)}$ if $\sigma(i)$ is defined, a block of its own otherwise. By 1. no label gets two different blocks (the program stops if one does).

## 3. The enumeration [computed]

Program `qtop6.cpp` (own code): $g=1,\dots,31$; all 1,240 planes of $\mathbb F_2^6/\langle g\rangle$ (found as distinct sets of six classes); the 8 tops; the 73 partial injections: $31\times1240\times8\times73$ triples tested with conditions 1, 2.

Result: **128 consistent triples.**

| type of $g$ for $\pi_0$ | normals $g$ | case | consistent planes | (plane, top) | (plane, top, $\sigma$) |
|---|---|---|---|---|---|
| O (24 normals) | | | 0 | 0 | 0 |
| T | 8, 12, 24, 28 | (U): $32\notin\langle u,v,g\rangle$ | 32 (8 per normal) | 32 | 32, all three blocks identified |
| W | 16, 20 (not 4) | (V): $32\in\langle u,v,g\rangle$ | 4 (2 per normal) | 32 (all 8 tops) | 96: 64 with three blocks identified, 32 with two |

Case (U) on normals of type W and case (V) on normals of type T do not occur.

Classes. `orbits6.py` (the program used for the pair classes): 22 elements of $G_6$ that fix $T_{32}$ and the pattern $\pi_0$ (6 maps $x\mapsto x+(c\cdot x+s)32$; 8 maps fixing $\operatorname{dir}\tilde F$ pointwise; 8 symmetries of the pattern), each as a permutation of the 126 labels; after a map, a second hyperplane $T_w$ with $w\ge32$ is moved to $T_{w-32}$ by a map $x\mapsto x+(c\cdot x)32$ with $c\cdot w=1$, which fixes $T_{32}$ labelwise. Every image of a node of the list is a node of the list (0 of $128\times22$ images outside); union-find gives **5 classes**:
| class | name | type of $g$ | case | triples | plane $(p;u,v)$ | top | $\sigma$ | placed directions | of these inner, placed by the top pattern only | blocks | labels per block | nodes of the reductions agent covered |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | U* (T-flat, plane not through 32) | T | U | 32 | (0; 4, 16) | 0 | 123 | 36 | 0 | 4 | 20,20,20,12 | 20928 U in 654 orbits |
| 1 | V*_a (W-flat, Z = a block of the pattern) | W | V | 32 | (0; 8, 32) | 0 | 341 | 44 | 4 | 4 | 28,12,24,24 | 304 V in 38 orbits |
| 2 | V*_b (W-flat, Z = a block of the pattern) | W | V | 32 | (0; 8, 32) | 1 | 341 | 44 | 4 | 4 | 28,12,24,24 | 304 V in 38 orbits |
| 3 | V*_c (W-flat, Z a fifth block) | W | V | 16 | (0; 8, 32) | 0 | 340 | 44 | 4 | 5 | 12,12,24,24,16 | 464 V in 38 orbits |
| 4 | V*_d (W-flat, Z a fifth block) | W | V | 16 | (0; 8, 32) | 1 | 340 | 44 | 4 | 5 | 12,12,24,24,16 | 464 V in 38 orbits |

"Triples": size of the class. "Inner, placed by the top pattern only": directions of $T_{32}$ that are sub- or mixture directions of $\pi_0$ and class directions of $\rho$; in classes 1 to 4 these are the four mixture directions 8, 9, 10, 11, which the blind line forces into two of the four blocks (pure mixtures).

Tops of the representatives, classes written $\alpha'\beta'\gamma'$: top 0 = $\{100,010\},\{101,110\},\{011,111\}$; top 1 = $\{100,010\},\{101,111\},\{011,110\}$; the pairs are $X_0,X_1,X_2$ in this order.

## 4. Proof of Theorem UV, given the computed list and classes

Let $P$, $T$, $T'$ be as in the theorem.

(a) *Reference position of the member of B\*.* $G_6$ is transitive on hyperplanes; the stabiliser of $T_{32}$ in $G_6$ (affine maps whose linear part fixes the vector 32, and the exchange of $b$) induces all of $G_5$ on the labels of $T_{32}$: every affine bijection of $\mathbb F_2^5=\mathbb F_2^6/\langle32\rangle$ is induced by an affine bijection of $\mathbb F_2^6$ that acts on the bits 0 to 4 and keeps bit 5, and $|G_5|=2\,|\mathrm{AGL}(5,2)|$. A member of B\* is by definition the image under $G_5$ of a partition in standard position. So after an element of $G_6$: $T=T_{32}$ and $P|_{T_{32}}$ has the pattern $\pi_0$ with the mixture rule.

(b) *$g<32$.* $T'=T_g$ with $g\ne32$. If $g\ge32$, choose $c<32$ with $c\cdot g=1$ (possible because $g\bmod32\ne0$) and apply $\phi(x)=x+(c\cdot x)\,32$, an affine involution. It maps the label $(a,b)$ to $(a+(a\cdot32)c,\ b)$: it fixes every label of $T_{32}$, and it maps $T_g$ onto $T_{g+32}$, because $(a+(a\cdot32)c)\cdot(g+32)=a\cdot g+(a\cdot32)(c\cdot g+1+c\cdot32)=a\cdot g$ ($c\cdot g=1$, $c\cdot32=0$). Top-blindness of the restriction is invariant.

(c) *The triple of $P$ is consistent.* $P|_{T_g}$ is top-blind for some $(\rho,t)$, with blocks $X_0,X_1,X_2$ of $P$, pairwise different; $B_0,\dots,B_3$ are pairwise different blocks of $P$. Define $\sigma(i)=j$ iff $X_i=B_j$: a partial injection. A label in $Y_j$ and in a class of $X_i$ lies in $B_j$ and in $X_i$, so $X_i=B_j$: condition 1. A mixture label of class $(2,c)$ in a class of $X_i$ lies in $X_i$ and, by the mixture rule, in $B_c$ or $B_{c+2}$: condition 2. So $(\rho,t,\sigma)$ is one of the 128 triples.

(d) *$P$ is a completion of $N(g,\rho,t,\sigma)$.* Every placed label of the node has in $P$ the block the node gives it ($Y_j\subseteq B_j$, classes of the pair $i$ in $X_i$). Two node blocks are equal iff the corresponding blocks of $P$ are equal: the $B_j$ are different, the $X_i$ are different, and $X_i=B_j$ in $P$ iff $\sigma(i)=j$ iff the node identifies them. So two placed labels share a block of $P$ iff they share a block of the node.

(e) *Classes.* If the triple of $P$ and the representative triple $R$ of its class are joined by a chain of the maps of Section 3, the product $h\in G_6$ of these maps satisfies $h(N(R))=N(g,\rho,t,\sigma)$ up to the names of the blocks (this is what the program tests: equality of the image node with a listed node), so $P$ is a completion of $h(N(R))$. Only this property of the maps is used; that they generate the whole stabiliser of $(T_{32},\pi_0)$ is not needed. $\square$

What is computed and not proven by hand: the list of the 128 triples (exhaustive loop of `qtop6.cpp`), and the five classes (`orbits6.py`). Independent evidence: the check of Section 1 against 22,464 nodes built by the reductions agent from the 654 orbits with its own program.

## 5. Variants of the third block ($Z$) in case (V)

In case (V) the classes $C_{010},C_{011}$ of $\rho$ lie in $G$ (the blind line of $e|_G$: 8 directions = the four directions of one $\bar Q$ class pair and the four mixture directions) in $X_0=B_j$, $X_1=B_{j'}$; the third top block $X_2=Z$ contains only outer labels (16 labels).
- $Z$ = one of the two other blocks of the pattern ($B_k$, $k\ne j,j'$): classes 1, 2 (four blocks).
- $Z$ = none of $B_0,\dots,B_3$: classes 3, 4. In the node $Z$ is a fifth block with the 16 outer labels only. Whether $Z$ is a block of $e$ that holds sub-labels of $\pi_0$ or a new block is decided by free labels (the six sub-labels of $T_{32}$), so every such variant is a completion of the same node; no variant needs its own node. ($Z$ can never be a block that holds a mixture label or a $\bar Q$ label of $e$ other than through $B_k$: those blocks are $B_0,\dots,B_3$.)

In case (U) there is no choice: the three top blocks are three of $B_0,\dots,B_3$ (each top block has 8 labels in $G$ on 4 directions, more than the 3 sub-directions can supply), and all 24 class labels of $\rho$ in $G$ are $\bar Q$ labels of $\pi_0$: the node $U^\*$ is $\pi_0$ plus the 12 outer class directions of $\rho$.

## 6. The five nodes
### Class 0: U* (T-flat, plane not through 32)

- second hyperplane $T_g$, $g=8$; plane $\rho=p+\langle u,v\rangle$ of $\mathbb F_2^6/\langle g\rangle$ with $(p;u,v)=(0;4,16)$, top number 0 of the program; identification $\sigma=123$ (digit $i$: top block $X_{i-1}$ is the block $B_{\sigma-1}$, 0 = none of the four)
- placed directions (36): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 36 37 38 39 48 49 50 51 52 53 54 55
- directions of $T_{32}$ that are sub- or mixture directions of $\pi_0$ and are placed by the top-blind pattern: none
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......01010101........2323232302020202121212121313131303030303........01010101................0202020212121212................
```

### Class 1: V*_a (W-flat, Z = a block of the pattern)

- second hyperplane $T_g$, $g=16$; plane $\rho=p+\langle u,v\rangle$ of $\mathbb F_2^6/\langle g\rangle$ with $(p;u,v)=(0;8,32)$, top number 0 of the program; identification $\sigma=341$ (digit $i$: top block $X_{i-1}$ is the block $B_{\sigma-1}$, 0 = none of the four)
- placed directions (44): 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- directions of $T_{32}$ that are sub- or mixture directions of $\pi_0$ and are placed by the top-blind pattern: 8 9 10 11
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 2 3 2 3 2 3 2 3 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 2 0 2 0 2 0 2 0 2 0 2 0 2 0 2 0 3 0 3 0 3 0 3 0 3 0 3 0 3 0 3 0 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......0101010123232323232323230202020212121212131313130303030320202020202020203030303030303030................................
```

### Class 2: V*_b (W-flat, Z = a block of the pattern)

- second hyperplane $T_g$, $g=16$; plane $\rho=p+\langle u,v\rangle$ of $\mathbb F_2^6/\langle g\rangle$ with $(p;u,v)=(0;8,32)$, top number 1 of the program; identification $\sigma=341$ (digit $i$: top block $X_{i-1}$ is the block $B_{\sigma-1}$, 0 = none of the four)
- placed directions (44): 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- directions of $T_{32}$ that are sub- or mixture directions of $\pi_0$ and are placed by the top-blind pattern: 8 9 10 11
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 2 3 2 3 2 3 2 3 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 2 0 2 0 2 0 2 0 2 0 2 0 2 0 2 0 0 3 0 3 0 3 0 3 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......0101010123232323232323230202020212121212131313130303030320202020202020200303030303030303................................
```

### Class 3: V*_c (W-flat, Z a fifth block)

- second hyperplane $T_g$, $g=16$; plane $\rho=p+\langle u,v\rangle$ of $\mathbb F_2^6/\langle g\rangle$ with $(p;u,v)=(0;8,32)$, top number 0 of the program; identification $\sigma=340$ (digit $i$: top block $X_{i-1}$ is the block $B_{\sigma-1}$, 0 = none of the four)
- placed directions (44): 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- directions of $T_{32}$ that are sub- or mixture directions of $\pi_0$ and are placed by the top-blind pattern: 8 9 10 11
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 2 3 2 3 2 3 2 3 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 2 4 2 4 2 4 2 4 2 4 2 4 2 4 2 4 3 4 3 4 3 4 3 4 3 4 3 4 3 4 3 4 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......0101010123232323232323230202020212121212131313130303030324242424242424243434343434343434................................
```

### Class 4: V*_d (W-flat, Z a fifth block)

- second hyperplane $T_g$, $g=16$; plane $\rho=p+\langle u,v\rangle$ of $\mathbb F_2^6/\langle g\rangle$ with $(p;u,v)=(0;8,32)$, top number 1 of the program; identification $\sigma=340$ (digit $i$: top block $X_{i-1}$ is the block $B_{\sigma-1}$, 0 = none of the four)
- placed directions (44): 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- directions of $T_{32}$ that are sub- or mixture directions of $\pi_0$ and are placed by the top-blind pattern: 8 9 10 11
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 2 3 2 3 2 3 2 3 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 2 4 2 4 2 4 2 4 2 4 2 4 2 4 2 4 4 3 4 3 4 3 4 3 4 3 4 3 4 3 4 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......0101010123232323232323230202020212121212131313130303030324242424242424244343434343434343................................
```

## 7. Files (`structure/universal-nodes-UV.zip`)

- `uv_classes.nodes.txt` (5 node lines, classes 0 to 4), `uv_classes.idx` (class, type, size, $g$, plane, top, $\sigma$, counts, block string).
- `qtop6_out.txt`: the 128 consistent triples (g, type of g, case, number of identified blocks, $\sigma$, `p,u,v,top`, node string); `qtop6_classes.txt`.
- Programs: `qtop6.cpp` (enumeration; 0.4 s), `orbits6.py` (classes), `uvcheck.py` (check against the nodes of the reductions agent), `mk_uv.py` (node lines and tables). Logs: `logs_qtop6.txt`, `logs_orbits_uv.txt`, `logs_uvcheck.txt`.
- Not in the zip: closures of the five nodes (designs agent), the formal use in Proposition E5 (reductions agent).
