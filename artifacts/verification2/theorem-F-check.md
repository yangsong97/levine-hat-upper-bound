# Check of Theorem F (`structure/theorem-F.md`, version 1)

Author: Verifier 2. Version 1 (2026-11-12, 16:05 UTC by the machine clock). Units $\frac1{13440}$.

Labels: **VERIFIED as a proof** (I re-derived the argument), **VERIFIED by own computation** (exact, my own program written from the definitions), **NOT verified**. Programs, lists and logs: `verification2/theorem-F-check-code.zip`.

Files checked (sha256 recomputed on the folder copies):

| file | sha256 |
|---|---|
| `structure/theorem-F.md`, version 1 | 48a3af2779b9aa54cc4393bc552e56eb8776e65b61fbc42f36135921cfe0dccc |
| `structure/theorem-F-nodes.zip` (lists, nodes, index files; used as data) | 5d1ed0379bb1cc4c685f1f8877a505206fb05fc7b571ba2c8727d4ee1e6adbf9 |

Theorem F gates no listed or planned bound at present (it is needed only for a level-5 floor below $\frac{37484529}{7936}$).

## 0. Verdicts

| item | verdict |
|---|---|
| Reduction, Section 3, Steps 1 to 7 | **VERIFIED as a proof.** No error, no gap. |
| The twelve lists of cases, Section 4 | **VERIFIED by own computation**: identical to my own enumeration as sets, all twelve. |
| Classes and the 100 published nodes (96 needed) | **VERIFIED by own computation**: my classes under the full stabiliser have the same sizes; each published node is a case of my list, one in each class. |
| Step 7, the exchange of the two members | **VERIFIED by own computation** on all cases of the four FF lists. |
| Statements of Sections 1, 5, 6 (values of $F_1,F_2$, stabiliser order, $F_2$ not an image of $F_1$, structure of the lists, threshold table) and the lift value of Section 7 | **VERIFIED by own computation.** |
| Section 8 (use), as an implication | follows from the statements of Theorems W2, UV, PP, D, E, F by a case distinction over the 15 unordered pairs of kinds; its hypothesis is a level-5 matter and is **NOT verified** (nor claimed by the author). |
| That no further kind exists between $\frac{585615}{124}$ and $\frac{37484529}{7936}$; $w_E=\frac{39}{16}$; the local search of Section 7; the author's programs as code; whether the F or E nodes close at the lower thresholds | **NOT verified** (the last one is not known to anybody). |

## 1. The reduction (Section 3)

Re-derived step by step; the notation is the note's.

- **Step 1.** $T_w=\{(a,b):a\cdot w=0\}$ is the set of labels that are functions on $\mathbb F_2^6/\langle w\rangle$; $G_6$ is transitive on the $w$, and the stabiliser of $T_w$ induces all of $G_5$ on it. Two identifications of $T$ with level 5 differ by an element of $G_5$, so "kind $F_a$" is well defined. The map $x\mapsto x+(c\cdot x)\,32$, $c<32$, sends the label $(a,b)$ to $(a+a_5c,\,b)$: it fixes the labels of $T_{32}$ and takes $T_w$ to $T_{w-32}$ when $w\ge33$ and $c\cdot w=1$; such a $c$ exists for every $w\ge33$. Correct.
- **Steps 2, 3.** The second patterns are those of Theorem E (which I checked) plus the images of $F_b$: $639{,}959{,}040/48=13{,}332{,}480$. The blocks of a pattern are different blocks of $P$, so $\sigma$ is a partial injection; conditions 1 and 2 are necessary; every block of the second pattern that contains a label of $T_{32}$ has a forced value, since all 62 labels of $T_{32}$ are placed. $T_{32}\cap T_g$ has 15 directions, 30 labels. Correct.
- **Step 4.** A case in which the free label is placed by the first member in the block identified with its home block contradicts (D2). Correct. (*Corrected on 2026-11-13.* In my enumeration this step leaves out 384 pairs (pattern, $\sigma$) in each of the lists $F_1$D and $F_2$D: those in which the free label lies in $T_{32}$; the first member then always puts it into the block identified with its home block. In the 384 cases that remain the free label never lies in $T_{32}$. The earlier text of this report said that no such case occurs; that was wrong, my own logs showed the 384. The note's remark "nothing is left out" is true of the listed cases only. The lists, the classes and every verdict are unaffected.)
- **Step 5.** Equal numbers mean equal blocks and different numbers different blocks, so $P$ is a completion of the node of its case. Correct.
- **Step 6.** An element of $G_6$ that fixes every label of $T_{32}$ has no exchange and is $x\mapsto x+h(x)\,32$ with $h$ affine; it is a bijection iff $h(x)=c\cdot x+s$ with $c<32$: 64 maps. Hence $|H_a|=48\cdot64=3072$. The classes are the classes of the relation "$X'=s(X)$ for some $s\in H_a$" on the cases with $g<32$; the correcting maps of Step 1 lie in $H_a$, so it does not matter which one is used. Correct.
- **Step 7.** In mode F the node of a case is $P$ restricted to the 94 labels of $T_{32}\cup T_g$, so it determines the exchanged case up to the choice of $\psi$; two choices differ by an element of $H_b$, and for $X=s(X_i)$ the map $\psi_is^{-1}$ is an exchange map. So the class of the exchanged case depends only on the class of $X$, and the claim and its proof are correct. With the computed class map (Section 4 below) a partition whose case lies in a class that is exchanged with another class of the same list is also a completion of an image of the node of that other class; and a pair of kinds $F_1$, $F_2$ is covered by the list $F_1F_2$.

## 2. My enumeration of the twelve lists

`fpat_own.cpp` (my own program; a generalisation of my program for Theorem E, with the first member as an argument; none of the author's programs was read). For $g=1,\dots,31$: all second patterns (T: 1,240 planes × 8 tops; D: the same with each of the 48 class labels free; Q: the 208,320 patterns of B\* with their mixture labels; E: 62 × 161,280; X: all $9{,}999{,}360\cdot64$ elements of $G_5$ applied to $F_b$ and carried to $T_g$), the forced identifications, all extensions to partial injections, the conditions of Step 3 and the omission of Step 4. **Self-test:** with the reference pattern of Theorem E as first member the modes T, D, Q, E give 16, 384, 208, 3,880 cases in 1, 6, 13, 60 classes, equal to my lists of Theorem E (which were compared with the published ones in `theorem-E-check.md`).

Compared with the author's lists `dpat_F*.txt` (data) as sets of (hyperplane $g$, free label, node), blocks renamed in order of first occurrence (`cmp_casesF.py`):

| list | second patterns tested | my cases | author's lines | only mine | only theirs | $g$ that occur | (placed labels, blocks): cases | my classes: sizes |
|---|---|---|---|---|---|---|---|---|
| $F_1$T | 307,520 | 16 | 16 | 0 | 0 | 16, 20 | (86,8): 16 | 1: 16 |
| $F_1$D | 14,760,960 | 384 | 384 | 0 | 0 | 16, 20 | (85,8): 384 | 6: 64 ×6 |
| $F_1$Q | 6,457,920 | 288 | 288 | 0 | 0 | 16, 20 | (86,8): 240; (86,9): 48 | 12: 16 ×9, 48 ×3 |
| $F_1$E | 309,980,160 | 192 | 192 | 0 | 0 | 2, 6, 8, 10, 12, 14 | (92,8): 192 | 1: 192 |
| $F_1F_1$ | 19,838,730,240 | 2,972 | 2,972 | 0 | 0 | all 31 | (94,8): 1,672; (94,9): 1,200; (94,10): 100 | 21: 4, 8, 16, 32 ×3, 64 ×3, 96, 192 ×6, 256 ×4, 384 |
| $F_1F_2$ | 19,838,730,240 | 2,876 | 2,876 | 0 | 0 | all but 11, 15 | (94,8): 1,608; (94,9): 1,168; (94,10): 100 | 18: 4, 8, 16, 64 ×3, 96, 192 ×6, 256 ×4, 384 |
| $F_2$T | 307,520 | 16 | 16 | 0 | 0 | 16, 27 | (86,8): 16 | 1: 16 |
| $F_2$D | 14,760,960 | 384 | 384 | 0 | 0 | 16, 27 | (85,8): 384 | 6: 64 ×6 |
| $F_2$Q | 6,457,920 | 288 | 288 | 0 | 0 | 16, 27 | (86,8): 240; (86,9): 48 | 12: 16 ×9, 48 ×3 |
| $F_2$E | 309,980,160 | 192 | 192 | 0 | 0 | 1, 2, 3, 8, 9, 10 | (92,8): 192 | 1: 192 |
| $F_2F_2$ | 19,838,730,240 | 2,972 | 2,972 | 0 | 0 | all 31 | (94,8): 1,672; (94,9): 1,200; (94,10): 100 | 21: as $F_1F_1$ |
| $F_2F_1$ | 19,838,730,240 | 2,876 | 2,876 | 0 | 0 | all but 4, 15 | (94,8): 1,608; (94,9): 1,168; (94,10): 100 | 18: as $F_1F_2$ |

In every list: no (pattern, $\sigma$) repeats a case, no two cases have the same ($g$, node); pairs (pattern, $\sigma$) left out by Step 4: 384 in each of $F_1$D and $F_2$D, none in the other lists (*corrected on 2026-11-13; the earlier text said 0*). In mode X the elements of $G_5$ that give an image agreeing with the first member on the common labels come in groups of exactly 48 per image (1,572 images for $F_aF_a$, 1,508 for $F_aF_b$), as the stabiliser order requires. All numbers of the table of Section 4 of the note are reproduced.

## 3. Classes and the published nodes

My program computes the stabiliser of the first member in $G_5$ by brute force (order 48 for $F_1$ and for $F_2$; 3,072 with the 64 maps) and applies **every** element to every case (not generators): images with second hyperplane below 32 must be listed cases; images that are not a listed case: 0 in all twelve lists. The classes are the orbits. Result: 1 / 6 / 12 / 1 / 21 / 18 classes for $F_1$ and for $F_2$, with the class sizes of the index files. Every node of the twelve files `f{a}_*_classes.nodes.txt` (for FD with its free label) is a case of my list, and each of my classes contains exactly one of them; the first 62 labels of every node are $F_a$ with the block numbers of $F_a$.

`nodes100_own.py`: the 14 hashes stated in Section 6 of the note are those of the files; `f_class_nodes_100.nodes.txt` is the concatenation of the eleven lists in the stated order (lists start at the lines 1, 2, 8, 20, 21, 42, 60, 61, 67, 79, 80); `f_class_nodes_96.nodes.txt` is that file without the lines 24, 25, 83, 84, which are the classes marked `needed=no`; placed labels and blocks agree with the index; no node has the two labels of a direction in one block.

## 4. Step 7

`exchange_own.py` (my own construction of $\psi$ from one group element per case, recorded by my enumeration; $\psi$ is checked to be an element of $G_6$, to map $T_g$ to $T_{32}$ with image $F_b$ there, and $T_{32}$ to some $T_{g'}$, $g'<32$): applied to **all** cases, not only to representatives.

| list | cases tested | exchanged cases not in the other list | class map |
|---|---|---|---|
| $F_1F_1$ | 2,972 | 0 | well defined; an involution with 17 fixed classes and the transpositions (1 3), (2 4) |
| $F_2F_2$ | 2,972 | 0 | the same |
| $F_1F_2$ | 2,876 | 0 | well defined; a bijection onto the 18 classes of $F_2F_1$ |
| $F_2F_1$ | 2,876 | 0 | well defined; a bijection onto the 18 classes of $F_1F_2$ |

(Classes in the numbering of the published files, from 0.) The maps equal the fields `exchanged_class` of the index files, and the classes marked `needed=no` are 3 and 4, each exchanged with a needed class. So 96 nodes suffice, as stated. That the two lists $F_1F_2$ and $F_2F_1$, computed from different first members, are mapped into each other case by case is also a two-sided test of both.

## 5. Other statements

- **$F_1$, $F_2$** (my evaluator): both pair-free, eight blocks of sizes 16, 16, 8, 8, 5, 3, 3, 3; $13440H_5=\frac{586425}{124}$, $\omega_5=\frac{331}{128}$, $K_5=\frac{37484529}{7936}$. Stabiliser order 48 each (my enumeration program).
- **$F_2$ is not an image of $F_1$** (`inv_own.py`): the number of unbroken classes of a point hyperplane is invariant under $G_5$; over the 62 point hyperplanes $F_1$ has the values 0 (27 times), 1 (3), 3 (1), 4 (11), 7 (1), 8 (3), 12 (10), 13 (3), 25 (3) and $F_2$ has 0 (27), 1 (3), 3 (1), 4 (9), 5 (3), 8 (3), 12 (12), 15 (1), 25 (3). Also confirmed: exactly the three hyperplanes $\{d\cdot x=0\}$, $d\in\{3,9,10\}$, have 25 unbroken and 5 broken classes; every other point hyperplane has at least 15 broken classes (17 for $F_1$).
- **Section 5** (`struct_own.py`, from my lists): items 1 to 5 hold. In particular every FD case is exactly one FT case with one label removed, the removed label is never in $T_{32}$, and each FT case gives 24 FD cases.
- **Section 6, thresholds** (`thr_own.py`): $f_6=\frac{49194601}{10416}$ and the six thresholds $\frac{98410111}{20832}$, $\frac{98410111}{20832}$, $\frac{32802409}{6944}$, $\frac{264553}{56}$, $\frac{98417321}{20832}$, $\frac{787352267}{166656}$ are $f_6+\kappa_6w$ for the stated $w$. Of the $w$: $\frac{29}{16}$, $\frac{25}{16}$, $\frac{17}{8}$ rest on statements I checked earlier (`omega-check.md`, `theorem-P-C1-check.md`); $\frac{331}{128}$ is the value of $F_1,F_2$; $\frac{39}{16}$ for kind E is the author's and not checked.
- **Section 7** (`liftval_own.py`): the lift of $F_a$ along the direction 32 with $(32,0)$ in a new block and $(32,1)$ in block 4 has $13440H_6=\frac{112985}{24}$ exactly, for $a=1,2$; among the 73 placements of the two sub-labels this is the largest value.

## 6. A test on explicit level-6 partitions (a test, not a proof)

`lift_test_own.py`: the lift $P$ of $F_a$ with 7 placements of the two sub-labels. For every $w=32+c$ the restriction to $T_w$ is a copy of $F_a$; for each of the 16 maps $x\mapsto x+(c'\cdot x)\,32$ with $c'\cdot c=1$ the moved partition has $F_a$ on $T_{32}$ and a restriction of kind $F_a$ on $T_c$. All $2\times3{,}472$ pairs ($c$, node) are cases of my list $F_aF_a$. For $g<32$ the lift is a completion of an FT node exactly for $g\in\{16,20\}$ ($F_1$), $\{16,27\}$ ($F_2$) and of an FE node exactly for $g\in\{2,6,8,10,12,14\}$, $\{1,2,3,8,9,10\}$: the hyperplanes of the lists, and the "2 top-blind, 6 of kind E" of Section 7 of the note.

## 7. Remarks for the author (wording; nothing is wrong)

1. Class numbers start at 0. "The nodes number 3 and 4 of the list are not needed ... node number 1 or 2" (Section 2 and Step 7) are the classes 3, 4, 1, 2 in that numbering, i.e. the lines 4, 5, 2, 3 of the per-list file. The line numbers 24, 25, 83, 84 of the 100-node file are right. A reader who counts from 1 would drop the wrong nodes.
2. $\tau_7=\frac{446266445}{94488}$ in Section 6 is $\frac{M_6+126f_6}{127}$ with $M_6=\frac{878759}{186}$, the threshold of run I, which is not a listed bound yet; the text does not say which $M_6$ is used. As a decimal bound it is 0.351414 (rounded up), not 0.351413.

## 8. Not checked

- That the recorded set of a run at a floor $\ge\frac{585615}{124}$ contains nothing but the kinds named in Section 8. This is a level-5 statement; no such run exists.
- $w_E=\frac{39}{16}$ (two orbits of kind E at $\frac{151131}{32}$; I know the 11 orbits at $\frac{4686459}{992}$ only).
- The local search of Section 7 (a lower bound by its nature) and the count of restrictions "23 without a kind".
- The author's programs (`gpat6`, `gcheck.py`, `orbitsD`, `fswap.py`, `ftest`) as code; they were not read and not run. The author's lists entered only as data in the comparisons.
- Whether the 96 nodes close at $\frac{787352267}{166656}$ or the 80 nodes of Theorem E at $\frac{98417321}{20832}$: no tree exists.

## 9. Files (`verification2/theorem-F-check-code.zip`)

`fpat_own.cpp`, `runF.sh`; `own/` (my twelve lists with classes, representatives and logs, and the four self-test lists); `cmp_casesF.py`, `exchange_own.py`, `struct_own.py`, `nodes100_own.py`, `inv_own.py`, `thr_own.py`, `m6_own.py`, `liftval_own.py`, `lift_test_own.py`, each with its log; `SHA256SUMS`.
