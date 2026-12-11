# Universal class-only nodes of the level-6 pattern $\bar Q$: $N_2$, $N_3$ (and the lift positions of types (T,T), (W,W))

Author: structure agent. Status labels: **[proven]**, **[computed]**. Format of the node lines: that of `reductions/exception-nodes-K4730.zip` (level 6; directions $a=1,\dots,63$ as vectors of $\mathbb F_2^6$; label $(a,b)$ has index $2(a-1)+b$; line `6 asg_0 ... asg_125`, block id or `-1` = free). Generator: `mk_n2n3.py` (in `structure/bstar-orbits.zip` from its next version; 40 lines, reproduced by the definitions below).

## 1. The level-6 pattern in the reference position

Coordinate system $\tilde\kappa=(p;e_1,e_2,e_3;\varepsilon)=(0;4,8,16;0)$ of $\mathbb F_2^6$: $\tilde F=\langle4,8,16\rangle=\{0,4,\dots,28\}$, $\tilde W=\langle4,16\rangle$. For a label $(a,b)$, $a\in\{1,\dots,63\}$:
$$\alpha=(a\cdot4)+2\,(a\cdot8)+4\,(a\cdot16)=\lfloor a/4\rfloor\bmod 8,\qquad c=b .$$
- $\alpha=0$: sub-directions $1,2,3,32,33,34,35$ (7 directions, 14 labels);
- $\alpha=2$: mixture directions $8,9,10,11,40,41,42,43$ (8 directions; class $(2,c)$ = the 8 labels $(a,c)$);
- $\alpha\in\{1,3,4,5,6,7\}$: 48 $\bar Q$ directions; the label $(a,b)$ belongs to $Y_j$ with $j$ from the table

| $\alpha$ | 1 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| $b=0$ | $Y_0$ | $Y_2$ | $Y_0$ | $Y_1$ | $Y_1$ | $Y_0$ |
| $b=1$ | $Y_1$ | $Y_3$ | $Y_2$ | $Y_2$ | $Y_3$ | $Y_3$ |

(each $Y_j$: 3 classes of 8 labels = 24 labels). A partition $P$ of the 126 labels is *$\bar Q$-blind of level 6 for $\tilde\kappa$* if $Y_j\subseteq B_j$ for four different blocks $B_0,\dots,B_3$ of $P$. For a normal $w\notin\operatorname{dir}\tilde F$ the restriction $P|_{T_w}$ is then $\bar Q$-blind of level 5 for the projection of $(\tilde F,\tilde W)$, with the same four blocks (`structure/bstar-orbits.zip`, README).

## 2. The nodes

**Definition.** For normals $w_0,w_1(,w_2)$: the node in which exactly the labels of the $\bar Q$ directions $a$ with $a\cdot w_i=0$ for at least one $i$ are placed, the label $(a,b)$ in block $j$ if it belongs to $Y_j$. Four blocks; no mixture label and no sub-label is placed.

- $N_2$: $w_0=32$, $w_1=1$ ($w_0,w_1,w_0+w_1\notin\operatorname{dir}\tilde F$). Placed: the $\bar Q$ directions except those with bit 5 and bit 0 both set.
- $N_3$: $w_0=32$, $w_1=1$, $w_2=2$ (independent modulo $\operatorname{dir}\tilde F$). Placed: the $\bar Q$ directions except those with bits 5, 0, 1 all set.

**What they cover.**
- **[proven, given the computed uniqueness of Section 3]** If two hyperplane restrictions $P|_{T_{w_0}}$, $P|_{T_{w_1}}$ of a partition $P$ of level 6 are members of B\* in relative position (O,O), then $P$ is a completion of the image of $N_2$ under an element of $G_6$ (blocks renamed). All such images form one orbit of $G_6$, so a bound for all completions of $N_2$ holds for all of them. Statement and proof: `structure/lift-lemma.md` (follows).
- Three members whose normals are independent modulo $\operatorname{dir}\tilde F$ of the common pattern: completion of an image of $N_3$ (one orbit again). If $w_0+w_1+w_2\in\operatorname{dir}\tilde F$, the three members are covered by $N_2$ only; the fourth full hyperplane $T_{w_0+w_1+w_2}$ is then top-blind (sum in $\operatorname{dir}\tilde F\setminus\tilde W$) or of type W (sum in $\tilde W$).
- **More is known about a completion that comes from two members of B\*:** the six mixture directions lying in $T_{32}\cup T_1$ (8, 9, 10, 11, 40, 42) obey the mixture rule: $(a,0)\in B_0$ or $B_2$, $(a,1)\in B_1$ or $B_3$. A tree for $N_2$ may branch on these $4^6$ cases only instead of all placements of these directions.
- **[proven, given Theorem W2 of `reductions/d6-shallow-addenda.md`]** A completion in which all 48 $\bar Q$ directions are placed by the table (a partition that is $\bar Q$-blind of level 6) has $13440H_6\le4725$: for the four normals $g\in\operatorname{dir}\tilde F\setminus\tilde W$ ($g=8,12,24,28$) the hyperplane $T_g$ contains three class types completely, in three blocks, two non-complementary classes each, so $P|_{T_g}$ is 2-blind with a top for the plane $\tilde F/\langle g\rangle$; two top-blind members. (In the terms of Section 4.3 there: two such hyperplanes are in position B, and $P$ is a completion of a class-only node $\nu_B$; closed by Proposition R3, not by the direct bound (D).) **[proven, Theorem 3 of `structure/construction.md`; computed exactly on 25 examples]** If moreover the mixture classes are pure, $13440H_6\le\frac{28285}6=4714.1667$, attained when the 14 sub-labels form an optimum of level 3; the examples with mixed mixture labels have the same values.

**Lift positions of the other two relative types** (they exist, but for (T,T) they are not the only configurations; see the message of the structure agent and `structure/lift-lemma.md`):
- $N_2^T$: $w_0=32$, $w_1=40=32+8$, $8\in\operatorname{dir}\tilde F\setminus\tilde W$: both members in relative position (T,T), their fourth blocks united ($B_3$).
- $N_2^{W,a}$: $w_1=36=32+4$; $N_2^{W,b}$: $w_1=48=32+16$ ($4,16\in\tilde W$; $f=20$ is equivalent to $f=16$ under the symmetries of the pattern).

## 3. Computed input

`restr31.cpp` / `wpat.cpp` on one representative of each of the 8,085 orbits of B\* with $K_5>4724.75$ (levels 1 to 3 completely, level 4 above 4724.75; list in `structure/bstar-orbits.zip`): each of the 24 restrictions of type O is $\bar Q$-blind of level 4 for exactly one of the 10,080 level-4 patterns and is not top-blind; the restrictions of types T and W are $\bar Q$-blind of level 4 for no pattern. By invariance under $G_5$ this holds for every member of these orbits.

## 4. Node lines
### N_2: normals 32, 1

- placed directions (36): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 36 38 44 46 48 50 52 54 56 58 60 62
- labels per block $B_0,\dots,B_3$: 18, 18, 18, 18
- free $\bar Q$ directions (12): 37 39 45 47 49 51 53 55 57 59 61 63
- free mixture directions (8): 8 9 10 11 40 41 42 43; free sub-directions (7): 1 2 3 32 33 34 35
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 0 1 -1 -1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 -1 -1 2 3 -1 -1 0 2 -1 -1 0 2 -1 -1 1 2 -1 -1 1 2 -1 -1 1 3 -1 -1 1 3 -1 -1 0 3 -1 -1 0 3 -1 -1
```
- block string (block ids = $j$ of $B_j$; `.` = free):
```
......01010101........2323232302020202121212121313131303030303........01..01..........23..23..02..02..12..12..13..13..03..03..
```
- block string with the blocks renumbered in order of first appearance:
```
......01010101........2323232302020202121212121313131303030303........01..01..........23..23..02..02..12..12..13..13..03..03..
```

### N_3: normals 32, 1, 2

- placed directions (42): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 36 37 38 44 45 46 48 49 50 52 53 54 56 57 58 60 61 62
- labels per block $B_0,\dots,B_3$: 21, 21, 21, 21
- free $\bar Q$ directions (6): 39 47 51 55 59 63
- free mixture directions (8): 8 9 10 11 40 41 42 43; free sub-directions (7): 1 2 3 32 33 34 35
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 -1 -1 0 2 0 2 0 2 -1 -1 1 2 1 2 1 2 -1 -1 1 3 1 3 1 3 -1 -1 0 3 0 3 0 3 -1 -1
```
- block string (block ids = $j$ of $B_j$; `.` = free):
```
......01010101........2323232302020202121212121313131303030303........010101..........232323..020202..121212..131313..030303..
```
- block string with the blocks renumbered in order of first appearance:
```
......01010101........2323232302020202121212121313131303030303........010101..........232323..020202..121212..131313..030303..
```

### N_2^T (lift position of type (T,T), fourth blocks united): normals 32, 40

- placed directions (36): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 44 45 46 47 56 57 58 59 60 61 62 63
- labels per block $B_0,\dots,B_3$: 16, 16, 16, 24
- free $\bar Q$ directions (12): 36 37 38 39 48 49 50 51 52 53 54 55
- free mixture directions (8): 8 9 10 11 40 41 42 43; free sub-directions (7): 1 2 3 32 33 34 35
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3
```
- block string (block ids = $j$ of $B_j$; `.` = free):
```
......01010101........2323232302020202121212121313131303030303........................23232323................1313131303030303
```
- block string with the blocks renumbered in order of first appearance:
```
......01010101........2323232302020202121212121313131303030303........................23232323................1313131303030303
```

### N_2^{W,a} (lift position of type (W,W), $f=e_1$): normals 32, 36

- placed directions (40): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 36 37 38 39 44 45 46 47 52 53 54 55 60 61 62 63
- labels per block $B_0,\dots,B_3$: 20, 20, 20, 20
- free $\bar Q$ directions (8): 48 49 50 51 56 57 58 59
- free mixture directions (8): 8 9 10 11 40 41 42 43; free sub-directions (7): 1 2 3 32 33 34 35
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 -1 -1 -1 -1 -1 -1 -1 -1 1 2 1 2 1 2 1 2 -1 -1 -1 -1 -1 -1 -1 -1 0 3 0 3 0 3 0 3
```
- block string (block ids = $j$ of $B_j$; `.` = free):
```
......01010101........2323232302020202121212121313131303030303........01010101........23232323........12121212........03030303
```
- block string with the blocks renumbered in order of first appearance:
```
......01010101........2323232302020202121212121313131303030303........01010101........23232323........12121212........03030303
```

### N_2^{W,b} (lift position of type (W,W), $f=e_3$): normals 32, 48

- placed directions (40): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63
- labels per block $B_0,\dots,B_3$: 20, 20, 20, 20
- free $\bar Q$ directions (8): 36 37 38 39 44 45 46 47
- free mixture directions (8): 8 9 10 11 40 41 42 43; free sub-directions (7): 1 2 3 32 33 34 35
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3
```
- block string (block ids = $j$ of $B_j$; `.` = free):
```
......01010101........2323232302020202121212121313131303030303................................02020202121212121313131303030303
```
- block string with the blocks renumbered in order of first appearance:
```
......01010101........2323232302020202121212121313131303030303................................02020202121212121313131303030303
```


## 5. All relative positions of two members of B\*: the complete list of 14 classes **[computed, exhaustive]**

(Added in version 2 of this file. Sections 1 to 4 are unchanged; the five node lines of Section 4 are those that the designs agent closed at 4725.)

**Enumeration** (`pairs6.cpp`, 12 s). Reference pattern $\pi_0$ on $T_{32}$ = the pattern of Section 1 restricted to the directions $1,\dots,31$. Second hyperplane $T_g$, $g=1,\dots,31$ (the third hyperplane through $G=T_{32}\cap T_g$ is the image of $T_g$ under a map that fixes every label of $T_{32}$). For each of the 208,320 patterns $\pi$ on $T_g$ (coordinate systems $(p;f_1,f_2,f_3;\varepsilon)$ of $\mathbb F_2^6/\langle g\rangle$, vectors written with the lowest bit of $g$ cleared) and each of the 209 partial injections $\sigma$ of the blocks of $\pi_0$ into the blocks of $\pi$ ("block $i$ of $\pi_0$ is block $\sigma(i)$ of $\pi$; the other blocks of the two patterns are different"), the pair $(\pi,\sigma)$ is *consistent* if
1. a label of $G$ in $Y^0_i$ and in $Y_j$ forces $\sigma(i)=j$;
2. a mixture label of $\pi_0$ of class $(2,c)$ lying in $Y_j$ forces $\sigma^{-1}(j)\in\{c,c+2\}$;
3. a label of $Y^0_i$ that is a mixture label of $\pi$ of class $(2,c')$ forces $\sigma(i)\in\{c',c'+2\}$;
4. a label that is a mixture label of both, of classes $(2,c)$ and $(2,c')$, requires $\sigma(i)\in\{c',c'+2\}$ for some $i\in\{c,c+2\}$.

These conditions hold for every partition $P$ of level 6 with $P|_{T_{32}}$ in B\* for $\pi_0$ and $P|_{T_g}$ in B\* for $\pi$, where $\sigma$ records which blocks of the two members are the same block of $P$. The *node* of $(\pi,\sigma)$ places exactly the $\bar Q$ labels of $\pi_0$ (48 labels of $T_{32}$) and the $\bar Q$ labels of $\pi$ (48 labels of $T_g$), in the blocks $0,\dots,3$ of $\pi_0$ and, for a block of $\pi$ that is not identified, a further block; $P$ is a completion of it.

**Result.** 1,528 consistent pairs: type (O,O) 384, (T,T) 192, (W,W) 952; no pair with different types of the two normals. Under the stabiliser of $(T_{32},\pi_0)$ in $G_6$ (generated by the 64 maps $x\mapsto x+(c\cdot x+s)\,32$, the maps fixing $\tilde F$ pointwise and the bit 5, and the 8 symmetries of the pattern; `orbits6.py`: the list is closed under all 22 generators, 0 images outside) they form **14 classes**:
| class | type | pairs | $g$ | system of the second pattern | $\sigma$ | placed directions | blocks | labels per block | one level-6 pattern | orbits among the 654 that use it | name |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | OO | 384 | 1 | 0,4,8,16,0 | 1234 | 36 | 4 | 18,18,18,18 | yes | 654 | N_2 |
| 1 | TT | 64 | 8 | 0,16,20,52,1 | 4210 | 36 | 5 | 16,16,16,12,12 | no | 654 | T twisted, split |
| 2 | TT | 64 | 8 | 0,16,20,52,1 | 4213 | 36 | 4 | 16,16,16,24 | no | 654 | T twisted, united |
| 3 | TT | 32 | 8 | 0,4,16,52,0 | 2340 | 36 | 5 | 16,16,16,12,12 | no | 654 | T aligned, split |
| 4 | TT | 32 | 8 | 0,4,16,52,0 | 2341 | 36 | 4 | 16,16,16,24 | yes | 654 | T aligned, united (image of N_2^T) |
| 5 | WW | 384 | 16 | 0,1,8,32,0 | 1234 | 44 | 4 | 22,22,22,22 | no | 0 |  |
| 6 | WW | 384 | 16 | 0,1,8,33,0 | 2314 | 44 | 4 | 22,22,22,22 | no | 0 |  |
| 7 | WW | 32 | 4 | 0,16,8,32,0 | 1324 | 40 | 4 | 20,20,20,20 | no | 38 |  |
| 8 | WW | 32 | 16 | 0,4,8,36,0 | 2314 | 40 | 4 | 20,20,20,20 | no | 38 |  |
| 9 | WW | 32 | 16 | 0,8,4,32,0 | 1234 | 44 | 4 | 24,24,20,20 | no | 38 |  |
| 10 | WW | 32 | 16 | 0,8,12,40,0 | 1423 | 44 | 4 | 24,24,20,20 | no | 38 |  |
| 11 | WW | 32 | 16 | 0,32,8,4,0 | 1324 | 40 | 4 | 20,20,20,20 | no | 38 |  |
| 12 | WW | 16 | 16 | 0,4,8,32,0 | 1234 | 40 | 4 | 20,20,20,20 | yes | 654 | image of N_2^{W,b} |
| 13 | WW | 8 | 4 | 0,32,8,16,0 | 1234 | 40 | 4 | 20,20,20,20 | yes | 654 | image of N_2^{W,a} |

("pairs" = size of the class; "orbits among the 654" = number of the 654 orbits with $K_5>4730$ for which some second member realises the class, from the full node lists of `exnodes_q.cpp`, which agree with `reductions/exception-pair-nodes-K4730.zip`: OO and WW sets equal, sha256 of the sorted node lines identical; the TT set of the reductions agent is contained in mine.)

**Statement [computed, as described; proof of the reduction steps in `structure/lift-lemma.md`, to follow].** If two different hyperplane restrictions of a partition $P$ of the 126 labels of level 6 belong to B\*, then $P$ is a completion of the image of one of the 14 class nodes under an element of $G_6$ (blocks renamed). Nothing is used of the sub-labels, of the mixtures or of any list of orbits.

**The fourth block $Z$ in type (T,T).** In type (T,T) the second member has three blocks in common with $e$ (the top blocks on $G$) and a fourth block $Z$ with no $\bar Q$ label in $G$. *United* (classes 2, 4): $Z$ is the fourth pattern block of $e$. *Split* (classes 1, 3): $Z$ is any other block: in the split node $Z$ is a fifth block that carries only the 12 outer labels, and the node places no label of $e$ outside its pattern. So every variant of a concrete pair node in which $Z$ is a block of $e$ other than its four pattern blocks (with or without labels in $G$, whatever other labels of $e$ it contains) or a new block is a completion of the split node; no variant needs a node of its own. ($Z$ cannot be one of the three top blocks.)

**Which classes are needed.** For the 654 orbits: classes 0, 1, 2, 3, 4, 12, 13 (all orbits) and 7, 8, 9, 10, 11 (the 38 orbits with pure mixtures, whose W restrictions admit 2 or 4 W patterns). Classes 5, 6 are not realised by the 654 (not tested for the lower levels of B\*); the statement above needs all 14.

**Recipe for the map onto a concrete pair node $(e,g,x)$.** Let $\kappa_e=(p;e_1,e_2,e_3;\varepsilon)$ be the system of $e$ (columns 14 to 18 of `bstar_orbits5.txt`). Step 1 (all types): the affine bijection $\psi$ of the points with $\psi(0)=p$ and linear part $4\mapsto e_1$, $8\mapsto e_2$, $16\mapsto e_3$, $32\mapsto32$, $1,2\mapsto$ any two vectors below 32 completing a basis, followed by the complement of all labels if $\varepsilon=1$; on labels: $(a,b)\mapsto$ the label of the function $x\mapsto a\cdot\psi^{-1}(x)+b\,(+\varepsilon)$. It maps $\pi_0$ onto the pattern of $e$ and $T_{g'}$ onto $T_{Ag'}$. Step 2: the pre-image of the concrete node under this map is the node of one of the 1,528 pairs (after the map $x\mapsto x+(c\cdot x)32$, $c\cdot g'=1$, if the second normal is not below 32); the pair is found by containment among the pairs with the same $g'$ (at most 384 candidates). Step 3: an element of the stabiliser that maps the class representative onto that pair (a word in the 22 generators, found once for each of the 1,528 pairs by breadth-first search). For the three positions that come from one level-6 pattern the map can be written down directly: (O,O), node $U^*(e,g,L)$ with lift $(p+t_0 32;\,e_1+t_1 32,e_2+t_2 32,e_3+t_3 32)$: linear part $4,8,16\mapsto$ the lifted $e_i$, $32\mapsto32$, $1\mapsto g$, origin $\mapsto$ the lifted $p$, applied to $N_2$. A table with an explicit label permutation for every node of `reductions/exception-pair-nodes-K4730.zip` (`exc4730.xnodes.txt`) follows as `structure/pair-classes.zip`.
## 6. Node lines of the 14 class representatives

### Class 0 (OO): N_2

- second hyperplane $T_g$, $g=1$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,4,8,16,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=1234$ (0 = none)
- placed directions (36): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 36 38 44 46 48 50 52 54 56 58 60 62
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 0 1 -1 -1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 -1 -1 2 3 -1 -1 0 2 -1 -1 0 2 -1 -1 1 2 -1 -1 1 2 -1 -1 1 3 -1 -1 1 3 -1 -1 0 3 -1 -1 0 3 -1 -1
```
- block string:
```
......01010101........2323232302020202121212121313131303030303........01..01..........23..23..02..02..12..12..13..13..03..03..
```

### Class 1 (TT): T twisted, split

- second hyperplane $T_g$, $g=8$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,16,20,52,1)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=4210$ (0 = none)
- placed directions (36): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 48 49 50 51 52 53 54 55
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 4 2 4 2 4 2 4 2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 0 4 0 4 0 4 0 4 4 1 4 1 4 1 4 1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......01010101........232323230202020212121212131313130303030342424242........................0404040441414141................
```

### Class 2 (TT): T twisted, united

- second hyperplane $T_g$, $g=8$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,16,20,52,1)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=4213$ (0 = none)
- placed directions (36): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 48 49 50 51 52 53 54 55
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 3 2 3 2 3 2 3 2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 0 3 0 3 0 3 0 3 3 1 3 1 3 1 3 1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......01010101........232323230202020212121212131313130303030332323232........................0303030331313131................
```

### Class 3 (TT): T aligned, split

- second hyperplane $T_g$, $g=8$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,4,16,52,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=2340$ (0 = none)
- placed directions (36): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 52 53 54 55
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 4 1 4 1 4 1 4 1 4 0 4 0 4 0 4 0 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 4 2 4 2 4 2 4 2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......01010101........23232323020202021212121213131313030303034141414140404040........................42424242................
```

### Class 4 (TT): T aligned, united (image of N_2^T)

- second hyperplane $T_g$, $g=8$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,4,16,52,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=2341$ (0 = none)
- placed directions (36): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 52 53 54 55
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 3 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 3 2 3 2 3 2 3 2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......01010101........23232323020202021212121213131313030303033131313130303030........................32323232................
```

### Class 5 (WW)

- second hyperplane $T_g$, $g=16$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,1,8,32,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=1234$ (0 = none)
- placed directions (44): 1 3 4 5 6 7 9 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- node line:
```
6 0 1 -1 -1 0 1 0 1 0 1 0 1 0 1 -1 -1 2 3 -1 -1 2 3 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 0 2 1 2 0 2 1 2 0 2 1 2 0 2 1 2 1 3 0 3 1 3 0 3 1 3 0 3 1 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
01..0101010101..23..23232323230202020212121212131313130303030302120212021202121303130313031303................................
```

### Class 6 (WW)

- second hyperplane $T_g$, $g=16$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,1,8,33,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=2314$ (0 = none)
- placed directions (44): 1 3 4 5 6 7 9 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- node line:
```
6 0 1 -1 -1 0 1 0 1 0 1 0 1 0 1 -1 -1 2 3 -1 -1 2 3 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 2 1 2 0 2 1 2 0 2 1 2 0 2 1 2 0 0 3 1 3 0 3 1 3 0 3 1 3 0 3 1 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
01..0101010101..23..23232323230202020212121212131313130303030321202120212021200313031303130313................................
```

### Class 7 (WW)

- second hyperplane $T_g$, $g=4$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,16,8,32,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=1324$ (0 = none)
- placed directions (40): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 40 41 42 43 48 49 50 51 56 57 58 59
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 -1 -1 -1 -1 -1 -1 -1 -1 2 1 2 1 2 1 2 1 -1 -1 -1 -1 -1 -1 -1 -1 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......01010101........232323230202020212121212131313130303030301010101........23232323........21212121........03030303........
```

### Class 8 (WW)

- second hyperplane $T_g$, $g=16$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,4,8,36,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=2314$ (0 = none)
- placed directions (40): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 2 1 2 1 2 1 2 1 2 0 2 0 2 0 2 0 0 3 0 3 0 3 0 3 1 3 1 3 1 3 1 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......01010101........232323230202020212121212131313130303030321212121202020200303030313131313................................
```

### Class 9 (WW)

- second hyperplane $T_g$, $g=16$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,8,4,32,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=1234$ (0 = none)
- placed directions (44): 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 0 2 0 2 0 2 0 2 1 3 1 3 1 3 1 3 1 2 1 2 1 2 1 2 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......0101010101010101232323230202020212121212131313130303030302020202131313131212121203030303................................
```

### Class 10 (WW)

- second hyperplane $T_g$, $g=16$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,8,12,40,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=1423$ (0 = none)
- placed directions (44): 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 0 3 0 3 0 3 0 3 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 1 0 2 0 2 0 2 0 2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......0101010101010101232323230202020212121212131313130303030303030303212121213131313102020202................................
```

### Class 11 (WW)

- second hyperplane $T_g$, $g=16$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,32,8,4,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=1324$ (0 = none)
- placed directions (40): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 0 2 0 2 0 2 0 2 2 1 2 1 2 1 2 1 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......01010101........232323230202020212121212131313130303030302020202212121211313131303030303................................
```

### Class 12 (WW): image of N_2^{W,b}

- second hyperplane $T_g$, $g=16$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,4,8,32,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=1234$ (0 = none)
- placed directions (40): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......01010101........232323230202020212121212131313130303030302020202121212121313131303030303................................
```

### Class 13 (WW): image of N_2^{W,a}

- second hyperplane $T_g$, $g=4$; system of the second pattern $(p;f_1,f_2,f_3;\varepsilon)=(0,32,8,16,0)$; identification: block $i$ of $\pi_0$ = block $\sigma(i)$ of the second pattern, $\sigma=1234$ (0 = none)
- placed directions (40): 4 5 6 7 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 40 41 42 43 48 49 50 51 56 57 58 59
- node line:
```
6 -1 -1 -1 -1 -1 -1 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 0 2 0 2 0 2 0 2 1 2 1 2 1 2 1 2 1 3 1 3 1 3 1 3 0 3 0 3 0 3 0 3 0 1 0 1 0 1 0 1 -1 -1 -1 -1 -1 -1 -1 -1 2 3 2 3 2 3 2 3 -1 -1 -1 -1 -1 -1 -1 -1 1 2 1 2 1 2 1 2 -1 -1 -1 -1 -1 -1 -1 -1 0 3 0 3 0 3 0 3 -1 -1 -1 -1 -1 -1 -1 -1
```
- block string:
```
......01010101........232323230202020212121212131313130303030301010101........23232323........12121212........03030303........
```
