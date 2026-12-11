# Tree certificates: format, rules, checkers, and the tree computations C10, C11, C12 of the paper

Designs agent. Version 1, 2026-11-18.

For the paper-style proof planned in `paper/outline.md` (version 1): its Section 7 (claims C10, C11, C12), Section 9 (status), Section 10 (reproducibility) and Appendices G and J. Written for a reader who has not seen the notes of this workstream.

**Status: a description. No new claim.** Every tree statement below was computed and checked before 13 Nov 2026 and is recorded in the documents named here; this page changes none of them and adds no statement to the proof. What I ran today repeats parts of earlier runs on my own machine (Sections 3.7, 4 and 5) and tests my checker on altered streams (Section 7.2); nothing in the proof rests on it.

**Tags.** Every figure has one of these tags, on the figure or on its table or paragraph:

- **[today]**: measured or recomputed on my machine on 18 Nov 2026 from the files of the shared folder;
- **[measured]**: measured by me before 13 Nov, in the document named;
- **[log]**: read today in a file that a program wrote during a run; the file is named;
- **[carried]**: carried over from a document, mine or another agent's, not recomputed; the document is named;
- **[estimate]**.

**Hashes.** Every sha256 on this page was recomputed today from the shared folder (complete values: Section 8). The only exceptions are hashes that a program printed during a run; they are tagged [log].

**Other agents.** What the reductions agent and Verifier 2 computed is named with their document and quoted as theirs. I describe their programs only as far as those documents and the headers of their files do.

**Units and names.** All values are $13440\,H_6$: "threshold 4725" means $H_6\le\frac{4725}{13440}$. The families of roots have several names in the notes: TT = plateau nodes $N_A$, $N_B$; UV = T$\bar Q$; $\bar Q\bar Q$ = QQ = pair classes (Theorem PP); D, E, F = the kinds of recorded partitions.

## 1. The tree certificate

### 1.1 Nodes, completions, and what a tree proves

*Level 6* [carried: `reductions/d6-light.md`, Section 4a.1 and 4a.2; `reductions/rule-P-record.md`, Section 1]. The points are the 64 vectors $x\in\mathbb F_2^6$, written as numbers 0 to 63. The directions are the numbers $a=1,\dots,63$, and $a\cdot x$ is the parity of the bitwise AND. There are 126 labels $(a,b)$, $b\in\{0,1\}$; the label $(a,b)$ covers $x$ if and only if $a\cdot x+b=1$ (mod 2), so the two labels of a direction cover complementary halves of the points. For a partition $P$ of the 126 labels, keep every block independently with probability $\frac12$; $H_6(P)$ is the expected largest number of kept labels covering one point, divided by 126. $P$ is *pair-free* if no block contains both labels of a direction.

A **node** is a set of placed labels with a partition into blocks $B_0,\dots,B_{k-1}$, such that every direction has both labels placed or both labels free. It is written as a string of 126 characters: character $2(a-1)+b$ is the name of the block of $(a,b)$ (`0` to `9`, then `a` to `z`, numbered in the order of first appearance) or `.` if the label is free.

A **completion** of a node is a partition $P$ of all 126 labels in which two placed labels lie in one block if and only if they lie in one block of the node. So $P$ has $k$ different blocks $C_i\supseteq B_i$ and any number of further blocks, and a free label may lie in any of them.

A **tree** for a root $N$ at a threshold $\theta$ is a finite tree of nodes with root $N$ in which

- an **inner node** has a free direction $a$, and its children are all $k^2+k+1$ nodes obtained by placing the two labels of $a$ without making a pair: in two different blocks of the node ($k(k-1)$ children), one in a block of the node and the other in a new block ($2k$), or in two different new blocks (1). This is rule (F);
- a **leaf** is closed by one of the leaf rules (D), (R), (P) of Section 1.3, each of which bounds $13440H_6$ over all completions of the leaf, or, in the case of an *exempt* leaf of rule (P), describes the completions above the threshold.

Every pair-free completion of a node is a completion of exactly one of its children. Hence [carried: `reductions/rule-P-record.md`, Section 4, with its proof] a tree that a checker accepts at $\theta$, with $n_E$ exempt leaves, proves

- $n_E=0$: $13440H_6(P)\le\theta$ for every pair-free completion $P$ of $N$;
- $n_E>0$: every pair-free completion $P$ of $N$ with $13440H_6(P)>\theta$ is 2-blind with a top for a plane of level 6 (definition: `rule-P-record.md`, Section 1: three blocks of $P$ contain the 96 class labels of a plane, each class in its home block).

In the notes this statement is called (G$_N$, $\theta$) (`reductions/corollary-S9.md`, Section 1). A tree accepted at $\theta$ is accepted at every larger threshold (fact (F1) there).

### 1.2 The stream

A certificate is a text stream (ASCII, one record per line). It is a sequence of **entries**. An entry begins with `NODE <id>` and `blk <126 characters>` (the node) and continues with the lines of one rule:

| lines after `blk` | meaning |
|---|---|
| `BRANCH <id> <a>` | inner node: rule (F) on the free direction $a$ |
| `W <W>`; lines `w <a> <+ or -> <z>:<value> ...`; `sumPstar <S>`; `N <N>` | leaf of rule (D): the integer $W$, the weights $w_a^\pm(z)$ that are not zero ($z$ = a set of blocks as a number, bit $i$ = block $i$), and the stated values of $\sum_zP^*_z$ and $N$ |
| `RULER <id> <p> <u> <v> <n> <a_1> ... <a_n>` | leaf of rule (R): a plane $p+\langle u,v\rangle$ and a set of $n$ directions |
| `RULEP <id> <p> <u> <v> <h> <nL> <nF>` | leaf of rule (P): a plane, a home string $h$ of six block names, two counts |
| `SYM <id> <L1> <L2> <L4> <L8> <L16> <L32> <u> <s>` | rule (S), a reference to the image of the node under a symmetry; read by Verifier 2's checker only; it occurs in no stream of this page |

The first entry is the root. My generator writes a tree depth first: the entry of an inner node, then the subtree of each child in turn. Neither checker relies on the order or on the identifiers: a child is found by its block string, with the blocks renamed in the order of their first label. A node without a free direction (a complete partition) is written as a leaf of rule (D) with `W 1` and no weights; the bound of rule (D) is then the exact value of the partition [carried: `d6-light.md`, Section 4a.2, Remark 3; today: `src/nclose.cpp`, line 102].

Example [today: file `trees/uv4725_class02.txt` in `designs/tests/universal-node-trees-v2.zip`, 674 bytes, shortened here]: the complete certificate of a root that rule (D) closes at the root itself.

```
NODE 0
blk ......0101010123232323232323230202020212121212131313130303030320202020202020200303030303030303................................
W 1
w 1 - 1:1 2:1 3:1 4:1 5:1 6:1 7:1 8:1 9:1 10:1 11:1 12:1 13:1 14:1
...
w 55 - 5:1 7:1 8:1
sumPstar 264
N 790
```

And the first lines of a tree with one inner node (`trees/uv4725_class01.txt`: 22 entries, one of them with `BRANCH`) [today]:

```
NODE 0
blk ......0101010123232323232323230202020212121212131313130303030320202020202020203030303030303030................................
BRANCH 0 56
NODE 1
blk ......0101010123232323232323230202020212121212131313130303030320202020202020203030303030303030................01..............
W 55
w 1 - 1:55 2:55 3:55 ...
```

A leaf of rule (D) with 6 or 7 blocks is about 12 kB of text [carried: `designs/theoremE-trees.md`, Section 3]. The trees of C12 together are 212 GB. For this reason almost no stream is stored: a generator writes the stream into a pipe, the checkers read it, and its byte count and sha256 are recorded (Sections 3 to 5 say for each computation what was stored).

### 1.3 The rules and where each is proven

"Checked in" names the report of Verifier 2 in which the proof was verified. For rules (F) and (D) see the note below the table.

| rule | what a checker requires | statement used | proven in | checked in |
|---|---|---|---|---|
| **(F)** inner node | $a$ is a free direction of the node; each of the $k^2+k+1$ children, generated by the checker itself, is in the stream and is closed | every pair-free completion of the node is a completion of exactly one child | `reductions/d6-light.md`, Section 4a.3 (last paragraph); for trees: `reductions/d6-shallow-addenda.md`, Section 1.2 (rule (F), Proposition A1) and Section 4.11, point (a)(iii) | `verification2/universal-nodes-check.md`, Section 3.1 (the rule in a tree); `verification2/shallow-addenda-check.md` (Proposition A1) |
| **(D)** leaf | (C1) $0\le w_a^\pm(z)\le W$; (C2) $\sum_{a\ \mathrm{free}}w_a^{\sigma_a(x)}(z)\le W\cdot\frac12(P^*_z-P_z(x))$ for all $2^k$ sets $z$ and all 64 points $x$, with $P_z$ recomputed from the node; $N=2W\sum_zP^*_z+\lvert F\rvert2^kW-\sum_a\min_oL_a(o)$ ($F$ = the set of free directions) recomputed, the minimum over all $k^2+k+1$ placements $o$; $3360+\frac{80N}{3\cdot2^kW}\le\theta$ in integers; no direction of the node is half placed | $13440H_6(P)\le3360+\frac{80N}{3\cdot2^kW}$ for every completion $P$, pair-free or not | Theorem 5 of `reductions/d6-light.md`, Section 4a.2 (Theorem 1 of `structure/pruning-bounds.md` in integers) | `verification2/shallow-search-check.md`, item 5 and Section 4 (Theorem 5) |
| **(R)** leaf | the six checks of `reductions/rule-R-record.md`, Section 3: a plane; $D$ = strictly increasing class directions of the plane with both labels placed; the labels of $D$ in exactly three blocks; condition (R2) at the 60 points off the plane; $\frac{10335+20\sum_zM_z+80(48-n)}{3}\le\theta$ | that value bounds $13440H_6$ for every completion | Theorem R, `reductions/d6-shallow-addenda.md`, Section 4.2, applied to the sub-node formed by the labels of $D$ (Section 4.12 there, "Rule (R) inside a tree"). Theorem R uses $\max H_4=\frac{57}{160}$ (claim C1 of the outline) | `verification2/shallow-addenda-check.md` (Theorem R); `verification2/theorem-D-check.md`, Section 7b (the rule on a sub-node, the record) |
| **(P)** leaf, verdict B (bounded) | the seven checks of `reductions/rule-P-record.md`, Section 3: plane and home string well formed; the pattern function is 2, 0, 0, −2 on the plane for the six sets of home blocks; every class label is free (count $n_F$), at home, or away from home with an integer weight $k\ge1$ (count $n_L$, sum $K$); the counts equal those of the record; $n_L+n_F\le8$; $\frac{14175-20K}{3}\le\theta$ | every completion has $13440H_6\le4725-\frac{20}{3}K$ | Theorem P, `structure/plateau-exact.md` (version 2); Proposition P-leaf, `reductions/rule-P-record.md`, Section 1. Uses $\max H_4=\frac{57}{160}$ | `verification2/theorem-P-C1-check.md` |
| **exempt leaf** = (P) leaf, verdict E | the same checks; not bounded; $n_L=0$; and $n_F=0$ or $\frac{14155}{3}\le\theta$ | every completion with $13440H_6>\theta$ is 2-blind with the top $h$ for the plane | Proposition P-leaf (ii), (iii); the tree statement with exempt leaves: `rule-P-record.md`, Section 4 | `verification2/theorem-P-C1-check.md` |
| **(S)** reference | the map $g(a,b)=(La,\ b+u\cdot a+s)$ of the record is a bijection of the labels, and the image of the node under $g$ is closed (no circular reference) | the statement of a node is invariant under the group $G_6$ | `verification2/theorem-D-check.md`, Section 7b (it is Verifier 2's rule); with exempt leaves: `rule-P-record.md`, Section 4 | `verification2/theorem-P-C1-check.md`, version 2, Section 4 (the tree statement, rule (S) included) |

Note on (F) and (D). Several reports of Verifier 2 name `verification2/d6-light-check.md` for these two rules (for example `verification2/ladder-trees-check.md`, Section 6: "rules (F), (D) (`d6-light-check.md`)"). That report checked version 4 of `d6-light.md`, and its text has neither "4a" nor "Theorem 5" [today: its version line; a search of the file]. The reports in the table are those that `paper/source-errata.md`, no. 13, gives in its place; I looked up the three places today and they are as stated there [today]. The entry of the errata list is not yet confirmed by Verifier 2 [carried: the list].

Three facts that are not rules of the stream:

- **Rule (L)**, for a class node with a *free label* (one label of a direction placed, the other not): the trees do not start at such a node. Before any tree the free label is placed in every block except the block of its partner label and its home block, or in a new block; the resulting children are the roots. They cover exactly the pair-free completions in which the free label is not in its home block. Proven in `designs/kindD-tree-rules.md`, Section 2; checked in `verification2/theorem-D-check.md` (verdict there: no objection, proven; the 1,013 children regenerated from Verifier 2's own data and equal to my lists).
- **Lemma S0** (`reductions/d6-shallow-addenda.md`, Section 4.3; checked in `verification2/structure-theorem-check.md`): a bound for all pair-free completions of a node whose placed labels contain no pair holds for all completions. It is used where a statement for all completions is needed (Propositions R3, R4, R3$'$, R4$'$). **Open since today:** row 46 of `STATUS.md` has a caveat (x): "(x) (added 2026-11-18, OPEN) Lemma S0 of `reductions/d6-shallow-addenda.md`, Section 4.3, is stated without a hypothesis that its proof needs (no half-placed direction in the node). By the author's account every use in this chain is inside the hypothesis; Verifier 2's independent check is running; see the log entries of 2026-11-18 from 20:42 UTC." [today: read in line 46]. A node in the sense of Section 1.1 has no half-placed direction, and rule (F) places both labels of a direction, so a tree whose root has none contains none. None of the 1,306 roots of C12 has one [today: counted in the root strings of `ladder.tsv` and of `roots1306.txt`: 0 half-placed directions in the 1,306 strings of the first file and 0 in the 1,306 of the second; the log of `STATUS.md`, entry of 21:02 UTC, has the same count from the reductions agent]. This page takes no position on the open point.
- **Thresholds are monotone**: (F1) of `reductions/corollary-S9.md`, Section 1; checked in `verification2/corollary-S9-check.md`.

Which rules occur where [log for C12 and the E roots: the records of both checkers; carried otherwise]: C12: (F), (D), (P), with 2 exempt leaves, no (R), no (S). C11: (F), (D) everywhere, and (R) in trees of the D children. C10: trees of (F), (D); one class of nodes there is closed by Theorem R directly, without a tree (Section 5). No stream of this page has a `SYM` line.

### 1.4 What the two checkers verify on a stream

Both checkers work with integers only and compare with the threshold as a fraction $p/q$ in 128-bit integers. Neither takes anything from the generator except the stream.

**`treecheck2p`** (mine; `src/treecheck2p.cpp`, 166 lines) [today: read from the source]. Call: `treecheck2p NUM DEN [--threads T] [--roots LIST] FILE...`, where a file `-` is the standard input.

1. It reads the stream once. Every entry with weights is checked when it is read, and its weights are then dropped: (C1); (C2) at all $2^k\cdot64$ pairs; $N$ with the minimum over all placements; the bound against $\frac{\text{NUM}}{\text{DEN}}$. A stated `N` or `sumPstar` that differs from the recomputed value at a leaf of the tree gives `NOT ALL VALID`. A node with a half-placed direction is never closed by (D).
2. Every `RULER` and `RULEP` record is checked when it is read, by the checks of the two record notes (functions `checkR`, `checkP`). An entry with such a record is judged by that rule alone; its weights, if any, are not used. A record together with a `BRANCH` line is an error. These two functions look only at the labels their rule names; unlike rule (D) they do not test whether some other direction of the node is half placed.
3. After the last line: every block string must have 126 characters and be in canonical form. The root is the first entry. From the root the tree is walked: at an entry with `BRANCH` the direction must be free in the node, the checker generates the $k^2+k+1$ children, renames their blocks, finds each among the entries and goes on; at every other entry the leaf must be closed. A missing child or a leaf that is not closed makes the file invalid.
4. With `--roots LIST` the root of the stream must be the node of a line of the list, and every listed node must be the root of exactly one file. On the fleet the list was the one line of the root.
5. Output: `RESULT: ALL FILES VALID` (exit code 0) or `NOT ALL VALID` (exit code 2); the numbers of inner nodes, of leaves closed by (D) ("leaves with a certificate"), by (R), by (P) with verdict B (by $K$), of exempt leaves $n_E$; the largest leaf bound as a fraction; and the statement the valid tree certifies, in one of the two forms of Section 1.1.

It has no rule (S): a `SYM` line is ignored, so an entry that has nothing else is not closed. It keeps about 300 bytes per node of the tree (peak 372 MB in my trial of parts 1 and 24 of the fleet packet [measured: `designs/ladder-runner-packet.md`, Section 4]). It grew in three steps: `treecheck` (reads a whole file; rules (F), (D)), `treecheck2` (the stream version; later with rule (R)), `treecheck2p` (with rule (P)); Section 2 says which version read which trees. Limits [today: read from the source]: a (D) leaf may have at most 20 blocks; $W$, the weights and their sums are 64-bit integers and the size of $W$ is not tested, while $N$ and the comparison with the threshold use 128 bits (the largest $W$ in the two streams of today's controls is 2,211 [today]); a line with an unknown keyword is skipped; without `--roots` the root is whatever the first entry is. Section 7.2 has the source, the texts it was written from, who has read it, and its negative controls.

**`treechk6`** (Verifier 2's; `treechk6.cpp` in `verification2/ladder-check-packet.zip`). What follows is from the header of that file and from `verification2/level7-plateau-check.md` and `verification2/ladder-trees-check.md`; it is Verifier 2's description, not mine. Call: `treechk6 ROOTBLK P Q`: root and threshold are arguments. In the runs of C12 they come from Verifier 2's own file `roots1306.txt` through its driver `ladder_check.py`, which refuses a key that is not one of its roots. A node is closed if and only if the stream has an entry with its block string that closes it by (D), (F), (S), (R) or (P); the children of (F) are generated by the checker; every entry with weights is verified when it is read; the tree is rejected if any `RULEP` line anywhere in the stream is invalid or does not close its leaf. It prints the same two forms of the statement with $n_E$. The driver writes a record `NAME.chk` with the complete output of the checker, the byte count and sha256 of the stream as it read it, and the sha256 of its roots file, its source and its binary. By its header it was written from `reductions/d6-light.md`, Section 4a.2, without code of the generator or of my checkers; by `level7-plateau-check.md` its rule (P) was written from `rule-P-record.md` without reading `treecheck2p`. Its earlier versions `treechk2` to `treechk5` read the trees at 4725 (Section 4).

**What the two have in common, and what is separate.** In common: the format and the definitions of the rules (the notes named in Section 1.3), and in C12 the stream itself. Separate: the code (two authors) and the lists of roots and thresholds (each checker gets them from its own author's list; the two lists of C12 are the same 1,306 strings with the same thresholds, Section 3.1). The generator and the first checker have the same author (me).

### 1.5 What an accepted tree does not cover

- That the roots are the right nodes. That is the content of the pair theorems (Appendices E and F of the outline) with rule (L).
- Completions that are not pair-free (Lemma S0 where needed), and, for the children of rule (L), completions with the free label in its home block (they belong to other cases of the theorems).
- The thresholds: they come from the level-5 record and the arithmetic (claims C6 and C13 of the outline).
- The generator. It decides nothing; a tree counts only if a checker accepts it.

## 2. Programs and versions

All sources are in zips of the shared folder. The table gives the first 16 hex digits of each sha256; Section 8 has the full values. The sha256 of a binary depends on compiler and machine. For C12 it was printed by every run [log]; for the packages of C11 no sha256 of a binary was recorded at the time, and the values below are those of binaries built today from the zips with the compile lines of each package (g++ 13.3.0 on my machine; `-O2 -march=native -fopenmp` for the generator, `-O2 -fopenmp` for the stream checkers, `-O2` for `treecheck`) [today].

| program | author | source files, sha256 | package | sha256 of the binary | used for |
|---|---|---|---|---|---|
| `nclose`, generator, version of the fleet build | designs | `nclose.cpp` `4740ab3e7045e69a`, `fpbound.hpp` `49d126a84a0cc90e`, `ruler.hpp` `b5d12cdb4f6448fb`, `symnode.hpp` `89ebe92a29c25673` | `designs/tests/ladder-runner-packet.zip`; the same four files in `designs/tests/level7-D-children.zip` | `0db3b2de68bcf3ad` [log: header of each of the 24 result files; today: the same value from both zips] | C12: every stream, on the fleet and in Verifier 2's own run |
| `treecheck2p`, checker 1 | designs | `treecheck2p.cpp` `10ae98b7628c5110` | the same two zips | `6e6d83a6a580f1d6` [log; today] | C12 on the fleet |
| `treechk6`, checker 2 | Verifier 2 | `treechk6.cpp` `10f72917409d85c0` | `verification2/ladder-check-packet.zip` | `730e944c27073b95` [log; today] | C12, on the fleet and in Verifier 2's own run |
| `ladder_check.py`, driver of checker 2 | Verifier 2 | `00e5133cad8ce8d9` | the same zip | | C12 |
| `nclose`, version of the E trees | designs | `nclose.cpp` `5adbe49f78e4fbfe`, `ruler.hpp` `988311cd83cdd78c`, `fpbound.hpp`, `symnode.hpp` as above | `designs/tests/theoremE-trees-final.zip` | `95b15a0268c29bca` [today] | C11: the 104 E roots at 4725 |
| `treecheck2`, stream checker with rule (R) | designs | `treecheck2.cpp` `5c7401073c7f68a4` | `theoremE-trees-final.zip`, `designs/tests/kindD-ruleR.zip` | `c21d7b1d13361fab` [today; the same value from both zips] | C11: the E roots; my 38 D children |
| `nclose`, version with rule (R) | designs | `nclose.cpp` `ea3cb665b0ae3974`, `ruler.hpp` `64a1418d1a7edf34`, `fpbound.hpp`, `symnode.hpp` as above | `designs/tests/kindD-ruleR.zip` | `f1f598336f17a916` [today] | C11: my 38 D children at 4725 |
| `nclose`, version of the class trees | designs | `nclose.cpp` `f44e5a6b899ec930`, `fpbound.hpp` as above | `designs/tests/universal-node-trees-v2.zip`; the same file in `designs/tests/kindD-sample-certificate.zip` | `23fbab61bb797a7e` [today] | C11: the 5 UV class nodes at 4725 |
| `treecheck` (reads a whole file), `treecheck2` (first stream version) | designs | `treecheck.cpp` `b503a47a1b2658c7`, `treecheck2.cpp` `b06bd2021e4b2cf1` | `universal-node-trees-v2.zip` (`treecheck.cpp` also in `designs/tests/structure-theorem-data.zip`) | `2fe6b9e42188509c`, `43c7c30ed83abfbf` [today] | C11: UV. C10: `treecheck` on the reductions agent's files |
| `typeB`, my direct-bound program for the nodes of Propositions R3 and R4 | designs | `typeB.cpp` `8991d7f16d06bd74`, `fpbound.hpp` as above | `designs/tests/structure-theorem-data.zip` | `17b85dd7b824f02d` [today] | C10: my second computation of R3 and R4 (Section 5) |
| `pbb` (version 17), `tree_check_fast`, `tree_check_stream.py`, `tree_check.py`, `tree_check_p` | reductions | not hashed by me. Named in `reductions/d6-shallow-addenda.md`, Section 6, and in the packages `reductions/d6-code-logs.zip`, `kindD-closures.zip`, `class-node-trees-4725.zip`, `corollary-S8E.zip`, `level7-w2.zip` | | | C10; C11 (Sections 4 and 5) |
| `treechk`, `treechk2` to `treechk5` | Verifier 2 | not hashed by me. Named in `verification2/structure-theorem-check.md`, `universal-nodes-check.md`, `theorem-D-check.md`, `theorem-E-check.md`, `level7-w2-check.md` and their code zips | | | C10, C11 |

The generator needs a CPU with AVX-512 (`avx512bw`). In certificate mode it builds and writes the tree with one thread, depth first; the weights come from a deterministic heuristic in integer arithmetic [carried: README of `universal-node-trees-v2.zip`]. So one binary writes the same stream again for the same root line; Sections 3.5 and 3.7 give the evidence. The stream can depend on the names of the blocks in the root line [carried: `verification2/ladder-trees-check.md`, Section 4].

## 3. C12: the 1,306 trees at the five thresholds of run K

Documents: `designs/ladder-certified-build.md` (the result), `designs/ladder-runner-packet.md` (the packet and my trial), `designs/level7-next-floor-sizing.md` (the sizing run), `verification2/ladder-trees-check.md` (Verifier 2's own complete computation and its reading of the fleet records).

### 3.1 Roots and thresholds

Six families of roots at five thresholds ($\theta_T$ serves two families). Lists: directory `roots/` of `designs/tests/ladder-runner-packet.zip`; one root per line, the node after `|`. [today: line counts and sha256 of the lists]

| family | roots | threshold $\theta$ | list (lines) | sha256 of the list | options of the generator | exempt leaves expected |
|---|---|---|---|---|---|---|
| TT: plateau nodes $N_A$, $N_B$ | 2 | $\theta_T=\frac{98410111}{20832}$ | `nodes_TT.txt` (2) | `c8da862a93f27554` | `--ruleP2 --classfirst` | 1 each |
| UV: the 5 UV class nodes | 5 | $\theta_T=\frac{98410111}{20832}$ | `nodes_UV.txt` (5) | `7d300fb886854401` | `--ruleP2 --classp` | 0 |
| $\bar Q\bar Q$: the 14 pair class nodes | 14 | $\theta_Q=\frac{32802409}{6944}$ | `nodes_QQ.txt` (14) | `9f9cf59ab0e99552` | `--ruleP2 --classp` | 0 |
| D: rule-(L) children of the 178 class nodes of Theorem D | 1,013 | $\theta_D=\frac{264553}{56}$ | `children_DT.txt` (82), `children_QD.txt` (69), `children_DD.txt` (862) | `9bfb61c11049581d`, `332442083dfa7770`, `21f461717b194a53` | `--ruleP2 --classp` | 0 |
| E: 74 class nodes of Theorem E and the 30 rule-(L) children of its 6 ED nodes | 104 | $\theta_E=\frac{98417321}{20832}$ | `children_E.txt` (104) | `56af3fa4c9275b83` | none | 0 |
| F: 84 class nodes of Theorem F and the 84 rule-(L) children of its 12 FD nodes | 168 | $\theta_F=\frac{787352267}{166656}$ | `children_F.txt` (168) | `439c353223b786ce` | none | 0 |

The options say which rules the generator may use ((P) with `--ruleP2`) and in which order it branches. No checker sees them.

Where the lists come from [carried: README of the packet; today: the files compared by sha256]: the D lists are the files of `designs/tests/kindD-ruleR.zip` and `designs/tests/level7-D-children.zip` (equal sha256 for all three lists in both zips; also equal in `kindD-sample-certificate.zip`); `children_E.txt` is the file of `designs/tests/theoremE-trees-final.zip` (equal sha256); `children_F.txt`, `nodes_UV.txt`, `nodes_QQ.txt`, `nodes_TT.txt` are the files of `designs/tests/level7-next-floor-sizing.zip` (equal sha256 for all four). The class nodes themselves are the structure agent's (`structure/universal-nodes-UV.zip`, `pair-classes.zip`, `universal-nodes-D.zip`, `theorem-E-nodes.zip`, `theorem-F-nodes.zip`); the two plateau nodes are those of `designs/tests/level7-plateau-trees.zip` (file `plateau_AB.txt`), described in `reductions/level7-inputs.md`, rows B1 and B2.

The second checker does not use these lists. It has its own file `roots1306.txt` (Verifier 2's, built from its own lists; sha256 `be41b1c161be2b35`) with name, family, threshold and root string of each of its 1,306 roots. The packet passes to it only the 126-character string of a root (`roots/root_strings.txt`, sha256 `e508a5440f138952`); its driver finds the root in its own file or refuses. The 1,306 strings of my lists and the 1,306 of `roots1306.txt` are the same set with the same thresholds: compared by the set-up and again at the start of every part [log: line "root strings and thresholds of ladder.tsv found in roots1306.txt of the second checker: 1306 of 1306" in each of the 24 result files; today: the same line in the rerun].

### 3.2 Commands

Set-up on a machine (Linux, g++ with OpenMP, python3, GNU coreutils, AVX-512, 4 CPUs, 8 GB) [carried: README of the packet]:

```
unzip ladder-runner-packet.zip && unzip ladder-check-packet.zip -d ladder-runner-packet && cd ladder-runner-packet && bash setup.sh
./run_part.sh P 24            # P = 1, ..., 24
```

`setup.sh` compares every file of both packets with their `SHA256SUMS`, builds the three programs, prints the sha256 of the binaries, runs Verifier 2's self-test and a self-test of seven small roots with one control. `run_part.sh` runs the roots of part P, two at a time. For one root (script `run_root.sh`):

```
nclose LIST NUM DEN --line i --rounds 128 [OPTIONS] --cert -  |  pipebuf.py  |  tee -p f1 f2 f3  |  treecheck2p NUM DEN --threads 1 --roots ROOTLINE -
sha256sum < f1          wc -c < f2          pipebuf.py < f3 | python3 ladder-check-packet/ladder_check.py ROOTSTRING OUTDIR
```

`pipebuf.py` is a memory buffer of at most 64 MB that copies its input unchanged; `f1`, `f2`, `f3` are named pipes; `ladder_check.py` runs `treechk6 ROOT P Q` with root and threshold from `roots1306.txt`. The byte count and the sha256 are taken at the one `tee` from which checker 1 reads. Checker 2 reads its branch of the same `tee` through a second buffer, and its driver hashes what it reads itself. A root counts only if every process ended with exit code 0, checker 1 printed `RESULT: ALL FILES VALID` for this root at this threshold with the expected $n_E$, checker 2 printed `ACCEPTED` with the same threshold, byte count, sha256 and $n_E$, and byte count and sha256 are those of the sizing run.

### 3.3 Result

[log: the `ROOT`, `CHECKER2` and `PART` lines of the 24 files `designs/tests/ladder-results/ladder_part_P.txt`, read again today by my script `facts.py`; the same figures are in `designs/ladder-certified-build.md`, Section 0, and, family by family, in the output of Verifier 2's `ladder_collect.py` on its records, quoted in Section 3 there]

| family | roots | valid (checker 1) | accepted (checker 2) | stream equal to the sizing run | inner nodes | leaves closed by (D) | leaves closed by (P), verdict B | exempt leaves | stream bytes |
|---|---|---|---|---|---|---|---|---|---|
| TT: $N_A$, $N_B$ | 2 | 2 | 2 | 2 | 2,363 | 59,594 | 508 | 2 | 215,577,148 |
| UV | 5 | 5 | 5 | 5 | 14,401 | 546,743 | 0 | 0 | 3,341,265,936 |
| $\bar Q\bar Q$ | 14 | 14 | 14 | 14 | 5,597 | 204,832 | 0 | 0 | 1,676,690,616 |
| D children | 1,013 | 1,013 | 1,013 | 1,013 | 71,021 | 2,755,050 | 173 | 0 | 20,296,883,840 |
| E | 104 | 104 | 104 | 104 | 84,439 | 4,689,772 | 0 | 0 | 73,296,756,314 |
| F | 168 | 168 | 168 | 168 | 39,839 | 3,183,970 | 0 | 0 | 113,295,169,155 |
| **all** | 1,306 | 1,306 | 1,306 | 1,306 | 217,660 | 11,439,961 | 681 | 2 | 212,122,343,009 |

In all: 1,306 trees with 217,660 inner nodes and 11,440,644 leaves, of which 11,439,961 are closed by rule (D), 681 by rule (P) with verdict B, and 2 are exempt (one in the tree of $N_A$, one in the tree of $N_B$). The two checkers report the same inner nodes, (D) leaves, largest leaf bound, (P) leaves and $n_E$ for every root (1,306 of 1,306 `CHECKER2` lines agree with their `ROOT` line in all of these and in byte count and sha256) [log]. The largest leaf bound per family is in `ladder-certified-build.md`, Section 0; for the family D it equals the threshold (the rule is "$\le$").

### 3.4 Machines and time

- 24 runner machines of the orchestrator's fleet, one part each; I ran none of the 24 parts that are counted [carried: `ladder-certified-build.md`, Section 1].
- Wall seconds per part, as printed by the part: sum 17,312 s = 4.81 machine-hours; smallest 507 s, largest 1,081 s, median 668.5 s (the two middle values are 656 s and 681 s) [log: the 24 `PART` lines]. The parts started between 19:06:59 and 19:08:37 UTC on 12 Nov 2026 and the last one ended at 19:26:12 UTC [log: header lines and `PART` lines]. The set-up of a machine is not in these figures (58 s in my trial [measured: `ladder-runner-packet.md`, Section 4]; 57 s today [today]).
- Binaries: one sha256 for each of the three programs in the headers of all 24 files (2 distinct header lines with hashes over the 24 files) [log].
- CPU time per program was measured only in my trial of parts 1 and 24 (17.96 GB of streams): `nclose` 1,404 s, `treecheck2p` 1,362 s, `treechk6` 1,146 s, the two buffers 341 s, `tee` 86 s; peak memory `treecheck2p` 372 MB, `treechk6` 438 MB [measured: `ladder-runner-packet.md`, Section 4].
- The generator alone, all 1,306 roots, in the sizing run: 16,222 CPU s [measured: `level7-next-floor-sizing.md`, Section 0].

### 3.5 What was stored and what was only streamed

| what | stored? | where |
|---|---|---|
| the 1,306 certificate streams, 212,122,343,009 bytes | **no**. They existed only in the pipes, on the fleet, in the sizing run and in Verifier 2's own run | |
| per root: byte count and sha256 of the stream; verdict, inner nodes, (D) leaves, largest leaf bound, (P) leaves, exempt leaves of checker 1; the verdict line of checker 2; seconds | yes | the 24 files `designs/tests/ladder-results/ladder_part_P.txt` (two lines per root) |
| per root: the complete output of `treechk6` with the header of its driver (root, threshold, bytes and sha256 as read, hashes of roots file, source, binary) | yes | the 24 files `ladder_part_P_checker2.zip` (`NAME.chk`); the two exempt leaves as `NA.exempt`, `NB.exempt` |
| per root: the complete output of `treecheck2p`, the messages of the generator, the exit codes | **no**. They were written to `work_part_P/` on the runner and not collected | |
| per root: byte count and sha256 expected from the sizing run | yes | `ladder.tsv` in the packet (sha256 `757315ac9f852e1b`); `designs/tests/level7-next-floor-sizing.zip` |
| programs, lists, scripts | yes | the two packets |
| the scripts that read the 24 files, and their output | yes | `designs/tests/ladder-collection.zip` |
| Verifier 2's own run: its 1,306 records and tables | yes (its files) | `verification2/ladder-trees-check-logs.zip` |

The 48 result files are 2,600,062 bytes in all; each has the sha256 of the table in `ladder-certified-build.md`, Section 2 (48 of 48 equal) [today].

That a stream can be written again: on the fleet every one of the 1,306 streams had the byte count and sha256 of the sizing run of my machine (1,306 of 1,306 lines say `sizing run EQUAL`) [log]; in Verifier 2's own run on its machine 1,156 streams had them, and the other 150, all children of D nodes, are other streams because its root lines name the blocks in another order [carried: its report, Section 4; today: its `own_table.tsv` compared with `ladder.tsv`]; today's rerun of two parts gave the same 61 streams again (Section 3.7).

### 3.6 Verifier 2's own complete computation, and the second producer

Not my computation; document: `verification2/ladder-trees-check.md`, version 1, with `verification2/ladder-trees-check-logs.zip`. By that report [carried]: its checker `treechk6` on its own 1,306 roots and thresholds, on its own machine (4 cores, 4 pipes at a time), from 18:22 to 21:03 UTC on 12 Nov; the producer of all 1,306 records was my `nclose` "in the state of `designs/tests/level7-D-children.zip`", built on its machine; 1,306 of 1,306 accepted; 217,660 inner nodes, 11,439,961 leaves, 212,122,343,044 bytes, none stored. Its byte total is 35 bytes above the fleet's because of the 150 streams named in Section 3.5 [today: sum of the bytes column of its `own_table.tsv`: 212,122,343,044].

Second producer, by the same report, Section 2 [carried]: the reductions agent's generator `pbb` (version 17; rules (F), (D)) for 25 roots, accepted by `treechk6` at the same thresholds: 22 roots in the test of its driver and three children of the FD node F1D_00 (streams of 1,855,594,578, 1,581,199,357 and 4,379,664,794 bytes). The 22 are listed in `dev_tests.log` of `ladder-check-packet.zip` (UV01, UV02, UV03, PAIR01, PAIR02, DT_1_0, QD_3_0, QD_4_0, DD_1_0, DD_2_1, EQ01, EQ08, EE00, EE05, F1Q_00, F1Q_01, F1E_00, F2E_00, F1F1_00, F1F2_00, F2F2_00, F2Q_04), with streams of 498 to 6,020,071 bytes [log]. None of the 22 streams is one of mine: none of their sha256 occurs in `ladder.tsv` [today].

### 3.7 Rerun today, and the cost of a rerun

[today] From the two zips of the shared folder, in an empty directory on my machine (4 CPUs, 7.8 GB, g++ 13.3.0), with the commands of Section 3.2:

- `setup.sh`: exit code 0, `SETUP OK`, 57 s; the three binaries have the sha256 of Section 2.
- part 24 (60 roots of five families, 8,808,106,472 bytes): last line `PART 24 of 24: 60 roots, 60 valid, 60 accepted by the second checker, 60 equal to the sizing run; 560 s`. Exit code 0, 560 s of wall time (on the fleet: 655 s [log]; my trial of 12 Nov: 609 s [measured]).
- part 1 (the largest stream alone, root ET 0/0, 9,150,956,913 bytes): last line `PART 1 of 24: 1 roots, 1 valid, 1 accepted by the second checker, 1 equal to the sizing run; 694 s`. Exit code 0, 694 s (on the fleet: 842 s [log]; my trial: 751 s [measured]).
- The two text files written today differ from the fleet's files of the same parts only in the start time, the seconds and the order of the lines: both files are identical to the fleet's after the start time and the seconds are removed and the lines sorted (the sha256 of the record zip, which contains times, is left out of the comparison) [today].

This repeats 61 of the 1,306 roots and 8.5 % of the bytes; it is not a new check of C12.

Cost of the whole build with both checkers [estimate]: the fleet's 17,312 s are 4.81 hours on one machine of the runners' kind, two pipes at a time; scaled by today's two parts (1,254 s against 1,497 s on the fleet) about 4.0 hours on a machine like mine; on 24 machines about 20 minutes of wall time after one minute of set-up. Memory below 3 GB for two pipes, disk below 30 MB [carried: README of the packet]. With one checker only: Verifier 2's own run took 2 h 41 min on one machine with four pipes at a time [carried: its report, Section 2].

## 4. C11: the trees behind (MAX$_6$)

Four families of trees, at 4725 and at $\frac{3515297}{744}$. Two of the four are mine in part; the summary first, then each family.

| family | roots | threshold | producers of certificates | checkers that read them | my part |
|---|---|---|---|---|---|
| the 5 UV class nodes | 5 | 4725 | `nclose` (mine); `pbb` (reductions) | mine (`treecheck2`); the reductions agent's `tree_check_stream.py`; Verifier 2's `treechk2`, with the roots taken from the structure agent's node lines | generator, first checker |
| the 14 pair class nodes (Proposition R7) | 14 | $\frac{3515297}{744}$ | `pbb` (reductions) | the reductions agent's `tree_check_fast`; Verifier 2's `treechk5` on its own roots | none |
| the 1,013 D children ((T178)) | 1,013 | 4725 | `pbb` (reductions), all 1,013; `nclose` (mine), all 1,013 on Verifier 2's machine | the reductions agent's `tree_check_fast`; Verifier 2's `treechk3`, `treechk5` on its own roots; mine (`treecheck2`) on 38 roots | second generator; lists of the children; first checker for 38 roots |
| the 104 E roots ((T80)) | 104 | 4725 | `nclose` (mine), all 104; `pbb` (reductions), all 104 | mine (`treecheck2`); Verifier 2's `treechk5` on its own roots; the reductions agent's `tree_check_fast` | generator, first checker |

### 4.1 The 5 UV class nodes at 4725

Package: `designs/tests/universal-node-trees-v2.zip` (it also has the 14 pair class nodes and $N_3$ at 4725; README inside).

- Roots: `nodes/uv_classes.nodes.txt`, 5 lines, sha256 `cf1831dd05fb0831`, copied from `structure/universal-nodes-UV.zip` [today: line count and sha256].
- Generator and command: `nclose` in the version of the class trees; `./nclose nodes/uv_classes.nodes.txt 4725 1 --line i --rounds 128 --cert PREFIX` writes a file, `--cert -` the stream. Rules (F), (D).
- Checker: `treecheck2 4725 1 FILE...` (or `-`).
- Counts [carried: README of the zip]: class 0: 12,665 inner nodes, 475,249 leaves, 2,771,102,452 bytes, sha256 `579321bb04552b79`; class 1: 1 inner node, 21 leaves; class 3: 1 inner node, 31 leaves; classes 2 and 4: closed at the root. In all 12,667 inner nodes and 475,303 leaves; largest leaf bound exactly 4725.
- Stored: the complete certificates of classes 1 to 4 (27,471, 674, 109,701 and 1,155 bytes [today]); for class 0 the *skeleton* (the certificate without its weight lines, 81,957,601 bytes [today]) and the byte count and sha256 of the full certificate. The full certificate of class 0 is not stored.
- Machine and time: my machine; class 0: 195 s to generate, 92 s to check with 4 threads [carried: README, measured then with other jobs running].
- Today [today]: `treecheck2` on the four stored files: 4 files, `RESULT: ALL FILES VALID`, 0.0 s. Class 0 written again and piped into `treecheck2` (1 thread): 2,771,102,452 bytes, sha256 `579321bb04552b79`, `RESULT: ALL FILES VALID`, 317 s of wall time; written once more without its weight lines and compared with the stored skeleton: identical.
- Other agents [carried]: the reductions agent checked my five files with its `tree_check_stream.py` and built its own trees with `pbb` (inventory in `reductions/d6-shallow-addenda.md`, Section 4.11; `reductions/class-node-trees-4725.zip`); Verifier 2 checked my five certificates with its `treechk2` on roots taken from the structure agent's node lines, class 0 on a file written again on its machine with the stated sha256 (`verification2/universal-nodes-check.md`, Section 3). In the other direction my `treecheck2` read the reductions agent's own trees of UV classes 1 to 4 (they are among the 16 small files of the version of that zip of 12 Nov; `designs/tests/exception-tests.md`, Section 3.7, which has the hash of that version; the zip has a later version today); its own tree of class 0 I did not check.

### 4.2 The 14 pair class nodes at $\frac{3515297}{744}$ (Proposition R7)

Not my computation, and I did not check it. Documents: `reductions/corollary-S8E.md`, Section 6 (Proposition R7: generator `pbb` version 17, checker `tree_check_fast FILE 3515297/744 ROOT`; table per class; 4,644 inner nodes and 169,346 leaves in all; manifest `l6b/manifest.txt` with byte count and sha256 of every stream in `reductions/corollary-S8E.zip`; the streams of classes 3 and 4 are not kept; "`l6b_close.py` regenerates all 14 in about 7 minutes") and `verification2/theorem-E-check.md`, version 3, Section 9 (Verifier 2's `r7pipe.py`: `pbb` as producer, its checker `treechk5`, its own root strings, the exact threshold; 14 of 14 closed, every stream byte-identical to the author's manifest). All figures in this paragraph are theirs [carried].

(My trees of the same 14 roots exist at 4725, in the zip of Section 4.1, and at $\theta_Q$, in C12. The outline, Section 6, item 1, does not use them for (MAX$_6$); nothing here changes that.)

### 4.3 The 1,013 D children at 4725

The author of this family is the reductions agent: Proposition R6 in `reductions/d6-shallow-addenda.md`, Section 4.12; generator `pbb` (version 17), checker `tree_check_fast`; package `reductions/kindD-closures.zip` (manifest with one line per child; the trees below 3 MB as files). Its figures [carried]: 1,013 children, 985 with trees of (F), (D) only, 28 with leaves of rule (R); 64,357 inner nodes, 2,482,251 leaves, 100 of them by rule (R).

My part:

- **The lists of the children** (rule (L)): `children_DT.txt` (82 lines), `children_QD.txt` (69), `children_DD.txt` (862), written by `kd_children.py` from the node files of `structure/universal-nodes-D.zip`; the same three files as in C12 (Section 3.1). Verifier 2 regenerated the children from its own data and found them equal (`verification2/theorem-D-check.md`, Section 0) [carried].
- **38 children with my own certificates**, the children of `reductions/kindD-open-children.txt` that rules (F), (D) alone do not close in reasonable size. Package `designs/tests/kindD-ruleR.zip`; note `designs/kindD-tree-rules.md`, Section 7. Command: `./nclose children_<KIND>.txt 4725 1 --line <line> --rounds 128 --ruleR --cert - | ./treecheck2 4725 1 --threads 1 --roots <root line> -` (script `pipe_child.sh`). Counts [log: `table38.tsv` of the zip, summed today]: 38 children, 38 valid; 55,428 inner nodes, 2,181,770 leaves by (D), 100 leaves by (R); 15,871,957,533 bytes; 2,782 s for the 38 pipes together (sum of the column `pipe_seconds`) on my machine. Stored: `table38.tsv` (byte count and sha256 of each stream, counts, verdict) and six small trees as files; the 38 streams are not stored.
- Today [today]: two of the 38 written and checked again with the script of the zip: DT 0/1: 165,326,642 bytes, sha256 `a993446c15b37300`, valid, 810 inner nodes, 26,334 leaves by (D), 27 by (R), 18 s; QD 0/0: 373,933,014 bytes, sha256 `96ea008925f30fa9`, valid, 2,367 inner nodes, 77,703 leaves by (D), 0 by (R), 44 s. Byte counts, sha256 and counts are those of `table38.tsv`.
- **The other 975 children**: I have no certificate of my own for them that my checker read. In a pass without certificates my generator closed all other DT and QD children and 368 of the 862 DD children before the pass was stopped (`designs/tests/exception-tests.md`, Sections 3.8 and 6) [measured]. But my generator was the producer for all of them on Verifier 2's machine, see the next item.

Verifier 2 (`verification2/theorem-D-check.md`, version 3, Section 7a) [carried]: its checkers on its own children; first pass, 975 children: my `nclose` run on its machine as producer (`nclose children_KIND.txt 4725 1 --line i --rounds 128 --cert -`), 975 closed, 7,853 inner nodes, 259,781 leaves, 1.42 GB; second pass, the 38 others: `nclose ... --ruleR` from `kindD-ruleR.zip`, 38 closed, every stream byte-identical to my `table38.tsv`. With `pbb` as producer its checker closed 935 of the 1,013 (900 tree files of the first version of the reductions agent's package and 35 streams). The report does not name the package from which it built `nclose` for the first pass; among its inputs it lists `designs/tests/kindD-sample-certificate.zip`, which has the three lists and the generator source of that date.

### 4.4 The 104 E roots at 4725

Package: `designs/tests/theoremE-trees-final.zip`; note `designs/theoremE-trees.md`.

- Roots: `children_E.txt`, 104 lines, sha256 `56af3fa4c9275b83` (the same file as in C12), written by `ke_children.py` from `e_class_nodes_80.nodes.txt` of `structure/theorem-E-nodes.zip`: 1 ET node, 13 EQ nodes, 60 EE nodes, and 5 rule-(L) children of each of the 6 ED nodes. Verifier 2's own 104 roots are the same set (`verification2/theorem-E-check.md`, Section 9) [carried].
- Generator and command: `./nclose children_E.txt 4725 1 --line <line> --rounds 128 --cert -` (`nclose` in the version of the E trees); rules (F), (D) only.
- Checker: `./treecheck2 4725 1 --threads 1 --roots <root line> -`, and for the stored files `./treecheck2 4725 1 --roots children_E_small.txt trees/*.txt`.
- Counts [log: `tableE.tsv` of the zip, summed today]: 104 roots, 104 valid; 77,632 inner nodes, 4,295,114 leaves, 65,731,433,923 bytes; by mode ET: 1 root, 11,788 inner nodes, 637,379 leaves, 8,460,959,598 bytes; ED: 30 roots, 64,688 inner nodes, 3,599,154 leaves, 56,730,167,748 bytes; EQ: 13 roots, 1,116 inner nodes, 56,715 leaves, 528,326,874 bytes; EE: 60 roots, 40 inner nodes, 1,866 leaves, 11,979,703 bytes.
- Stored: 72 certificates as files (19,571,447 bytes in all; every EE root and EQ 1 to 12); for the other 32 roots (ET, the 30 ED children, EQ 0; 65,711,862,476 bytes) only byte count and sha256 of the stream, in `tableE.tsv`. These 32 streams are not stored.
- Machine and time: my machine, 4 cores, three pipes at a time. Over the 32 streams: generator 5,101 CPU s, `treecheck2` 5,096 CPU s, sum of the wall times of the pipes 10,706 s; largest memory of the checker 317,464 kB [measured: the table of `designs/theoremE-trees.md`, Section 3, which has these figures for all 32 streams, summed today; `tableE.tsv` in the zip has them for 24 of the 32].
- Today [today]: `treecheck2` on the 72 stored files: 72 files, 72 expected roots found, `RESULT: ALL FILES VALID`, 0.4 s. The stream of EQ 0 (line 31) written and checked again with `pipe_root.sh`: 520,735,130 bytes, sha256 `7b9deec65f395648` (the value of `tableE.tsv`), valid, 1,097 inner nodes, 55,849 leaves, 65 s of wall time.
- Other agents [carried]: Verifier 2's `treechk5` on its own 104 roots closed 104 of 104 with my certificates, all on its own machine, the 31 largest also on runner machines with its packet `verification2/e80-pipe-packet.zip`, every certificate byte-identical to `tableE.tsv`; with `pbb` as second producer its checker closed 104 of 104 as well (77,719 inner nodes, 4,298,526 leaves, 67,503,099,802 bytes) (`verification2/theorem-E-check.md`, version 3, Section 9). The reductions agent's `tree_check_fast` accepted my 104 certificates on its own roots (`reductions/level7-inputs.md`, row B6).

## 5. C10: Propositions R3, R4, R3$'$, R4$'$

**Not my computation.** The certificates were produced by the reductions agent's generator `pbb` and checked by its checkers; Verifier 2 checked them with its own checkers on its own nodes. Documents, with their figures [carried, all theirs]:

- **R3** (384 class-only nodes of type B at 4725): `reductions/d6-shallow-addenda.md`, Section 4.3. Four classes of 96 nodes, one representative each: class (i) by Theorem R directly, without a tree; class (ii) by one tree of (F), (D) with 401 inner nodes and 12,523 leaves, largest leaf bound $\frac{2168770}{459}$; classes (iii), (iv) by one certificate each. Checker: `structure_check.py` with `tree_check.py`. The tree is stored (`reductions/typeB-split-tree-4725.zip`, "76 MB unpacked"; "regenerated in 12 s", "checked in about one minute"). Verifier 2: `verification2/structure-theorem-check.md`, Section 3 (its `treechk`, same counts).
- **R4** (128 twisted nodes at 4725): the same file, Section 4.7. 112 nodes by one certificate, 16 by trees with 21 inner nodes and 423 leaves each; 336 inner nodes and 6,880 leaves in all. Files stored in `reductions/twisted-nodes-4725.zip`; checker `twisted_check.py`. Verifier 2: `structure-theorem-check.md`, Section 8.
- **R3$'$, R4$'$** (131 nodes: the representatives of classes (ii), (iii), (iv) at $\frac{47171}{10}$; the 128 twisted nodes at 4712): `reductions/level7-w2.md`, Section 5. R3$'$: the tree of class (ii) has 847 inner nodes and 26,291 leaves (160,295,220 bytes). R4$'$: 2,216 inner nodes and 55,008 leaves in all. Generator `pbb`, checker `tree_check_fast`; byte counts and sha256 in `level6/manifest.txt` of `reductions/level7-w2.zip`; "`level6/w2_level6.py` regenerates and checks both propositions in two minutes". Verifier 2: `verification2/level7-w2-check.md`, Section 6 (`pbb` as producer, its `treechk5`, its own nodes: all 131 closed).

**My part in C10** is a second computation of R3 and R4 at 4725 and a check of the reductions agent's files; I computed nothing at $\frac{47171}{10}$ or 4712. Document: `designs/tests/structure-theorem-tests.md`, Sections 2 and 6; data and sources: `designs/tests/structure-theorem-data.zip` [measured, 12 Nov]:

- R3: my program `typeB.cpp` rebuilt the 384 nodes from the definition and closed each of them at 4725 on its own, without the reduction to four representatives: 96 by rule (R), 96 by trees of (F), (D) with 260 to 413 inner nodes and 9,097 to 13,015 leaves each, 192 by rule (D) at the node; 313 s on 4 threads. These are verdicts of that program. It wrote no certificate, so no checker read its trees.
- R4: the same program closed each of the 128 twisted nodes at 4725 (112 at the node, 16 by trees with 21 inner nodes and 423 leaves); 2 s.
- My checker `treecheck` read the reductions agent's files: the tree of class (ii) (valid at 4725; 401 inner nodes, 12,523 leaves, largest leaf bound $\frac{2168770}{459}$) and the 128 files of the twisted nodes (128 valid; 336 inner nodes, 6,880 leaves).
- Programs: `typeB.cpp` with `fpbound.hpp`, and `treecheck.cpp` (sha256 in Section 8); build lines and command lines in `BUILD.txt` of the zip: `./typeB 32 4 0 384 400000 1 1`, `FAMILY=T ./typeB 32 4 0 128 400000 1 1`, `./treecheck 4725 1 typeB_split_tree_4725.txt`, `./treecheck 4725 1 --roots twisted_nodes_designs.txt twisted_trees/node_*.txt`.
- Stored: the output of `typeB` with one line per node (block string, rule that closed it, counts): `typeB_r32.out`, `twisted_r32.out`; the output of `treecheck`: `treecheck_typeB_split.out`, `treecheck_twisted.out`. No tree of `typeB` was written or stored.
- Today [today], built from the zip and run with these commands: the 384 nodes: `RESULT: all nodes of the family closed at the threshold, each separately, exact integer verdicts (0 of 384 nodes not closed at 4725)`, 289 s on 4 threads, the 384 `NODE` lines are those of the stored output; the 128 twisted nodes: `RESULT: all nodes of the family closed at the threshold, each separately, exact integer verdicts (0 of 128 nodes not closed at 4725)`, 1 s, the 128 `NODE` lines are those of the stored output; `treecheck` on the reductions agent's tree of class (ii) (76,220,960 bytes, sha256 `3f57c640d73168f5`): valid, 401 inner nodes, 12,523 leaves, 4 s; on its 128 files of the twisted nodes: 128 valid, each of my 128 nodes the root of exactly one file, 336 inner nodes, 6,880 leaves, 1 s.

## 6. Cost of a rerun, in one table

| computation | certificate bytes | needs | time |
|---|---|---|---|
| C12, both checkers | 212,122,343,009 | the two packets; per machine 4 CPUs, 8 GB, AVX-512 | 4.81 machine-hours on the fleet [log]; about 4.0 hours on one machine like mine [estimate]; today: parts 24 and 1 in 560 s and 694 s [today] |
| C12, generator alone | the same | `nclose` | 16,222 CPU s [measured] |
| C11, E roots at 4725, my generator and checker | 65,731,433,923 | `theoremE-trees-final.zip` | sum of the pipes 10,706 s [measured]; with three pipes at a time about 1.0 hours on my machine [estimate] |
| C11, my 38 D children at 4725 | 15,871,957,533 | `kindD-ruleR.zip` | 2,782 s, sum of the pipes [measured] |
| C11, UV class nodes at 4725 | 2,771,241,453 | `universal-node-trees-v2.zip` | 317 s for class 0, generator and checker in a pipe [today] |
| C10, my second computation of R3 and R4 | none (no certificate) | `structure-theorem-data.zip` | 289 s for the 384 nodes on 4 threads, 1 s for the 128 twisted nodes [today] |
| C11, the D children as a whole; the pair classes at $\frac{3515297}{744}$; C10 | | the reductions agent's packages | its figures, quoted in Sections 4.2, 4.3 and 5; none measured by me |

Every one of these reruns needs only one machine and the zips of the shared folder. No stream has to be stored.

## 7. For the status section of the paper

### 7.1 The generators: caveat (iv) of row 46

The three paragraphs say what caveat (iv) of row 46 of `STATUS.md` says, in the order of the three questions. The caveat reads: "(iv) The certificates of the 1,306 trees come from one generator (the designs agent's), on the fleet and in Verifier 2's own complete computation alike; on the fleet they were read by two checkers, in Verifier 2's own computation by its checker; a second generator (the reductions agent's) was the producer for a sample of 25 roots only. A generator decides nothing, the checkers do." [today: read in line 46 of `STATUS.md`, the row of the bound 1785064249/5079674880]

**One generator.** Every certificate of the 1,306 trees that the two checkers read on the fleet was produced by one generator, the designs agent's program `nclose`. The certificates that Verifier 2's checker read in its own complete computation were produced by the same generator. A generator decides nothing; the checkers decide.

**The second generator.** A second generator, the reductions agent's program `pbb`, was the producer for a sample of 25 roots only: in Verifier 2's own computation, where its checker accepted these 25 trees at the same thresholds (`verification2/ladder-trees-check.md`, Section 2). On the fleet no certificate came from the second generator.

**What equal byte counts and equal sha256 show.** On the fleet the byte count and the sha256 of each stream were taken at the pipe from which the first checker reads, and the driver of the second checker computed both again from what it read; for each of the 1,306 roots the two pairs of values are equal. This shows that the two checkers read the same certificate, byte for byte, so that their two verdicts are verdicts on one object. (That the fleet streams also have the byte counts and sha256 of the sizing run is another comparison; it shows that the generator writes the same stream again, and nothing more.) It does not show that a certificate is right: that is decided by each checker, which recomputes every leaf and generates every child itself. It does not make two certificates out of one: an identical stream from the same generator is the same certificate, and equality of hashes says nothing about a second generator. And it says nothing about the roots and the thresholds, which each checker takes from the list of its own author.

### 7.2 The first checker `treecheck2p`: caveat (ix) of row 46

Row 46 has a caveat (ix) since today. It reads: "(ix) (added 2026-11-18, found while the paper-style proof was written) No report says that an agent other than its author has read the source code of any of the tree checkers (`tree_check_fast` and `tree_check_p` of the reductions agent, `treecheck2p` of the designs agent, `treechk6` of Verifier 2); a search of the folder by the orchestrator found none. That the checkers implement the acceptance rules rests on separately written checkers agreeing on the same streams, and on controls. A reading of `treecheck2p` and `treechk6` by the structure agent is ordered." [today: read in line 46 of `STATUS.md`]. The four items below are what I can state about my checker under this caveat. They are facts about a program and about tests by its author. They do not answer the caveat, which asks for a reading by another agent.

**1. The source and the binary.** The source is one file: `src/treecheck2p.cpp` in `designs/tests/ladder-runner-packet.zip`, 25,281 bytes, 166 lines, sha256 `10ae98b7628c5110973eeb10ea1438b91d6a4f9a22067d70cc6adf1015a5c2d6` [today]. It has no header of its own and uses the C++ standard library and OpenMP. `setup.sh` of the packet compares every file with its line in `SHA256SUMS`, stops if one differs, and then builds the binary with `g++ -O2 -fopenmp -o treecheck2p src/treecheck2p.cpp` [today: read in `setup.sh`, lines 10 and 17; the line of `SHA256SUMS` for this file has the sha256 above]. Each part printed the sha256 of the binary it used: `6e6d83a6a580f1d622504748dee7943bcc9c0b49f6b04dfadcaf37168b0d8baa` in all 24 result files [log]. The binary built today on my machine from the zip of the shared folder has the same sha256 [today]. Byte-identical copies of the source are in `designs/tests/level7-D-children.zip`, `designs/tests/level7-plateau-trees.zip` and `designs/tests/treecheck2p-controls.zip` [today].

**2. Who has read it.** As far as I know, nobody but me. I know of no report in which another agent says that it read this source or an earlier version of it (`treecheck`, `treecheck2`), and a search of the shared folder today found none [today: every `.md` and `.txt` file outside `designs/` and `blog/` searched for "treecheck", "designs agent's checker", "first checker" and "checker 1"; 10 files have a match: `STATUS-log-archive-2.md`, `STATUS.md`, `reductions/d6-shallow-addenda.md`, `reductions/level7-inputs.md`, `reductions/proof-overview.md`, `verification2/batch-driver-note.md`, `verification2/ladder-trees-check.md`, `verification2/level7-plateau-check.md`, `verification2/theorem-D-check.md`, `verification2/universal-nodes-check.md`; none of the matching lines reports that another agent read the source; row 46 and the log of `STATUS.md` order such a reading]. Four reports of Verifier 2 say that it was not read or not checked:

- `verification2/universal-nodes-check.md`, Section 7 ("Not checked"): "The generator `nclose.cpp`, the designs agent's checkers, the reductions agent's and the structure agent's programs (their outputs were used as data)."
- `verification2/theorem-D-check.md`, Section 10 ("Not checked"): "The structure agent's and the designs agent's programs (`dpat6`, `orbitsD`, `swapD`, `kind_test`, `kd_children.py`, `nclose`, `treecheck2`); their outputs were used as data."
- `verification2/level7-plateau-check.md`, Section 1, on the rule (P) of its own checker: "neither `treecheck2p` nor `rule_p.py` was read for it".
- `verification2/ladder-trees-check.md`, Section 6: "**Not checked:** the generators (they are producers); the designs agent's checker and the first-checker lines of the fleet run".

The reading that caveat (ix) orders (to be `structure/tree-checkers-reading.md`, by the log entry of 20:53 UTC in `STATUS.md`) was not in the shared folder when this page was assembled, at 21:18 UTC [today].

**3. What it was written from.** From written statements of the rules, in three steps [carried: the documents in brackets]:

- Rules (F) and (D), the root and the format (`treecheck`; `treecheck2` does the same checks on a stream): from `reductions/d6-light.md`, Section 4a.2 ("The certificate and the bound"), and from the description of the file format, `pb_README.txt` in `reductions/d6-code-logs.zip` [`designs/tests/structure-theorem-tests.md`, Section 6; `designs/tests/exception-tests.md`, Section 7].
- Rule (R) (`treecheck2`): from Theorem R (`reductions/d6-shallow-addenda.md`, Section 4.2), before the record note existed. It does the six checks of `reductions/rule-R-record.md`, Section 3, and agrees with that note on its test vectors V1 to V6 [`designs/kindD-tree-rules.md`, Section 7].
- Rule (P) (`treecheck2p`): from `reductions/rule-P-record.md`, version 1, Section 3 ("What the checker verifies for a RULEP line") [`designs/level7-plateau-trees.md`, Section 5]. That page also prints a reference function (`rule_p.py`, its Section 5), and my tests compare the checker with it. Agreement with `rule_p.py` therefore tests my code against the page, not the page.

The comment at the head of the source names the same texts [today: lines 6, 12, 14 and 69 of the source].

**4. Negative controls with a log.** A negative control is a stream, a threshold or a root that the checker must refuse.

| rule | control | log | when |
|---|---|---|---|
| (P) | `vectors_P.py`: the 12 test vectors of `rule-P-record.md` in 22 cases (vector, threshold); 4,000 random records, each at one of 11 thresholds, compared with `rule_p.py` (1,680 refused); 10 altered copies of the stream of $N_B$ at $\frac{393693857}{83328}$, 10 rejected, each with its reason | `logs/vectors_P.log` in `designs/tests/level7-plateau-trees.zip` [log] | 12 Nov |
| threshold | the control in the self-test of the fleet packet: the stream of $N_B$ at 4723 in place of $\theta_T$ must be refused | my trial: `designs/ladder-runner-packet.md`, Section 4 ("CONTROL TT_B_0 checked by treecheck2p at 4723/1 instead of 98410111/20832: rejected, as it must be") [measured]; the same line in today's set-up [today]. The set-up output of the 24 runners is not among the collected files | 12 Nov, today |
| (R) | `ctl_R.py`: 12 altered copies of the tree of the D child DT 0/0 at 4725; `vectors_R.py`: the vectors V1 to V6 of `rule-R-record.md` and five format cases. Both for `treecheck2`; scripts in `designs/tests/kindD-ruleR.zip` | **no log stored.** The results are stated in `designs/kindD-tree-rules.md`, Section 7 ("Twelve tampered copies ... are all refused") [carried] | 12 Nov |
| (F), (D), root, format | **none with a stored log before today** | | |
| all of these | today's run, next paragraph | `controls.log` in `designs/tests/treecheck2p-controls.zip` (sha256 `30dc1ce0a048acd4`) [today] | today |

Today's run [today: `controls.log`; the checker is the binary built from the fleet packet, with the sha256 of item 1; every stream that is altered was first compared with the byte count and sha256 of `ladder.tsv`]:

- `controls_fd.py` (new): 33 controls on the stream of the pair class node 1 (root QQ_1_0 at $\theta_Q$, 1,732,680 bytes, 10 inner nodes, 325 leaves), on the stream of $N_B$ and on single leaves of it. The 26 that must be refused are refused and the 7 that must be accepted are accepted (`RESULT: ALL CONTROLS AS EXPECTED`). Refused, each with a printed reason that fits the alteration: the threshold lowered below the largest leaf bound; a weight above $W$; $W$ below a weight; a weight that breaks (C2); a wrong stated $N$; a wrong stated `sumPstar`; the entry of a leaf removed; the certificate of a leaf removed; `BRANCH` on a placed direction; `BRANCH` on another free direction; the first half of the stream; the empty stream, with and without `--roots`; the stream given for another root; the entry of the root removed; a label of a leaf moved to another block; a `SYM` line in the place of a certificate; two `BRANCH` lines for one node; a leaf with a half-placed direction; a weight for a placed direction; a weight for a set of blocks out of range; a block string not in canonical form; the entry of the child of the root with two new blocks removed; the exempt leaf of $N_B$ at $\frac{14154}{3}$; the stream of $N_B$ at $\frac{14154}{3}$; a (P) leaf with $K=4$ at $\frac{14094}{3}$. Accepted: the stream as it is; the stream at exactly its largest leaf bound; one leaf alone; the stream of $N_B$ at $\theta_T$; its exempt leaf alone at $\theta_T$ and at $\frac{14155}{3}$; the (P) leaf with $K=4$ at $\frac{14095}{3}$.
- `vectors_P.py`, unchanged: its 15 lines of output are identical to the stored log of 12 Nov, ending with `ALL TESTS PASSED`.
- `ctl_R.py` and `vectors_R.py`, unchanged, with the `treecheck2p` binary in the place of `treecheck2`: 12 of 12 altered copies refused (the tree of DT 0/0 was written again for this: 13,572,705 bytes, sha256 `91da4ce9f5c86f64`, the values of `table38.tsv`); 12 of 12 cases of `vectors_R.py` as expected, 8 of which must be refused.

These are tests of a program by its author, on streams altered by the author, on the author's machine. No other agent has run or read them. Three of the controls (the stated $N$, the stated `sumPstar`, the canonical form) test this checker's reading of the format and not a rule of the mathematics.

The other support that caveat (ix) names is that separately written checkers agree on the same streams. For `treecheck2p` this is the agreement with `treechk6` on the 1,306 streams of the fleet (Section 3.3: for every root the same verdict, inner nodes, (D) leaves, largest leaf bound, (P) leaves and $n_E$). All 1,306 are streams that both checkers accept; the collected fleet records hold no stream that had to be refused.

## 8. Hashes recomputed today

[today] sha256 of the files of the shared folder named on this page, as they stood on 18 Nov 2026 at 21:18 UTC. `STATUS.md` changed several times during the day; every other file of the table that the outline also lists has the value of the outline, Section 8 (28 of the 28 files compared).

| file | bytes | sha256 |
|---|---|---|
| `paper/outline.md` | 26,755 | `33e216d8f703c82005e87275f60c529b02d76810944836b0da9e64b136046f67` |
| `STATUS.md` | 172,995 | `d448ebe52009cc5a3f980969d6ca4c7a0e79c2feee7a020e5e6be7157a0469b0` |
| `designs/ladder-certified-build.md` | 14,781 | `0d0f650cff0cf50a5c4182625813ccd8d3be36ff16c1df6b4a648e91996b1335` |
| `designs/ladder-runner-packet.md` | 21,878 | `0a9411e80243e852b318aed0027606342143901c473218148bd48c53f006598c` |
| `designs/level7-next-floor-sizing.md` | 18,198 | `7e2f4d19e8db698fa147087ce3d15f44b83056e45582678fdf651b0849f3ae63` |
| `designs/kindD-tree-rules.md` | 17,411 | `af2033aaa0d59fb91d1306ab3e7982998c700944bda94d9c17e328a9379b47c6` |
| `designs/theoremE-trees.md` | 21,557 | `c79c1b56f39a9016740eaf1131184d6a2209b93ae212ec027eb2d6bd366acc58` |
| `designs/tests/structure-theorem-tests.md` | 20,814 | `3fea6d8a94dc276318d9aa34fc84c9e75e1d1d893b03c7b980bc6c5cdd93efe8` |
| `designs/tests/exception-tests.md` | 24,147 | `c1cf9e677b1a8dfece0cb7762f67455ae35803f1768cf1ee55b1e476356703c3` |
| `designs/tests/ladder-runner-packet.zip` | 226,509 | `5172413c21dde53d5b7237738092699470f7beaf41db1e16d87c04b51207381c` |
| `designs/tests/ladder-collection.zip` | 94,671 | `70986c4ba99f562ce3bd36ee78402be2b736722872e82c2d733c85885fe8e1d2` |
| `designs/tests/level7-next-floor-sizing.zip` | 135,150 | `08e9649073c20997ed4589c739e87868ec8ac65b8108517f302182d7aec911c3` |
| `designs/tests/level7-D-children.zip` | 108,842 | `cc34235df01a917d6c011108f0f5d23282572b6df56e4a97cf5a29310bd1fcf2` |
| `designs/tests/theoremE-trees-final.zip` | 4,941,093 | `e3d0bb2ebd24e4bc4a682afba15d1573ee33d7219ae59d13b95250cfed875c5d` |
| `designs/tests/kindD-ruleR.zip` | 691,880 | `4cfb29dec3474999745ce022c0ebb1757fae23802551dad4b6603ab7eb9ef538` |
| `designs/tests/kindD-sample-certificate.zip` | 132,988 | `42232d751c2c8eff1b32e701eb21af4179bf9457fec2a5066d4a61d3579115cb` |
| `designs/tests/universal-node-trees-v2.zip` | 10,502,860 | `3dec380487160797e5341bcf79e9e6b9eaba3f8c3a6e3ecfdfe4254212b1d322` |
| `designs/tests/structure-theorem-data.zip` | 675,004 | `4e4a6b8f6b6624e0137cff161c721b0bb3eb7225fa644ee5f261a5a3127ecd07` |
| `verification2/ladder-check-packet.zip` | 188,117 | `7f57948ae8a30c12b031233afeadfffce6a61757e54e75255e1f25447fe6e0d9` |
| `verification2/ladder-trees-check.md` | 12,399 | `aa07c05037504bead4aad6bcd09a7a7386cccb702a2b08032a8c1626be25232a` |
| `verification2/ladder-trees-check-logs.zip` | 1,964,245 | `dab6b2072b2234b33841a470e80a1fe37be793abe215f72dc7fc9374baebfc3a` |
| `verification2/level7-plateau-check.md` | 15,654 | `d034c227b2b9a775479abde093bce8597e4625b16a1ed6fc24adeab9c10a8db0` |
| `verification2/theorem-D-check.md` | 35,215 | `b2d90e38c0eaaba9014855a6907b20ec1116c40956acc6a7f81f70735076bf7d` |
| `verification2/theorem-E-check.md` | 27,179 | `7565051be37c7b4223a787ef8f9ea2638062c87eb27633bafd91eebf411914e8` |
| `verification2/theorem-P-C1-check.md` | 13,325 | `b1452faa7a2e94445215710329d4f5428b958d79c5aa65ce7dcfebac629740c7` |
| `verification2/universal-nodes-check.md` | 27,771 | `701e57dd4213c814e4d81909e43c5f35b686d630d9c996df714bb335b10bfa02` |
| `verification2/structure-theorem-check.md` | 28,460 | `147eb33e33bfb780e4444e56a9f9cc4ec1edaf2d418836833889a827a9ca1c57` |
| `verification2/level7-w2-check.md` | 19,726 | `6e138d30840bc32fcae68789841b1c0a66552d9c815dffe96e77de0355bebdc7` |
| `verification2/d6-light-check.md` | 33,110 | `2cfd90409f3e5b121020e477785d181b25fd96429aada38c765c9ccf5f464071` |
| `verification2/shallow-search-check.md` | 22,534 | `c7325b2c0eb08ba4a119aa802f0fdc52a87951a6fd51da2fad8dc1a7bc67e945` |
| `verification2/shallow-addenda-check.md` | 13,190 | `abaef51408222ab7563bfa137e0cfc76c5d79b6578db6abfe717deb96192c3ef` |
| `verification2/corollary-S9-check.md` | 17,564 | `379f6cdde8b17f14bde6b514f309f51852d16483770bea3f13b3e030533a5c7e` |
| `verification2/overview-v17-reading.md` | 14,043 | `a8aebe8651e070de658404148905d68cae40ef712c4f0087fdb8ea4b37f3cfe2` |
| `verification2/e80-pipe-packet.zip` | 4,974,217 | `495ec13578051b2143b157a8293b858c02b9df0b76b59cdccfca061245bb6211` |
| `reductions/d6-light.md` | 83,830 | `7226b223f0e67d67200375e5326b0999f0966668dc6869db3b3eace4d2212406` |
| `reductions/d6-shallow-addenda.md` | 209,730 | `caefa4d41faf33642842980201187998e22c8cbca72e36081f49542492bea9d6` |
| `reductions/rule-P-record.md` | 25,809 | `a8c521ae2455919a481cfbe87b0b31823cb16729febdf8ecf8ecda366ec8a7fe` |
| `reductions/rule-R-record.md` | 10,073 | `0944c73e194df9b96cead5775510ccbc9fe366497abaa4fe4d14592779c370c6` |
| `reductions/corollary-S8E.md` | 28,445 | `4c6e20a9db4e261806f3d91e36a537a01932012a21d3396755741fdcbd2e9ab6` |
| `reductions/corollary-S8E.zip` | 38,532 | `5e69a85a9505051ccc7758492cb7ff216ec4e8505e74367d15424d9abafa0ed6` |
| `reductions/corollary-S9.md` | 32,907 | `9be1baf62376ccef1a28dbbc4024de8e6baaec9ad6f1c909fcb9ab7b75907dd9` |
| `reductions/corollary-S9-F.md` | 14,965 | `cbd28a95aa1a8b8d11ffbde54e22492f8f76ef15974367d46288a1a8d7566e40` |
| `reductions/level7-w2.md` | 26,704 | `1100a8727d3327bbf9c0663367310f674909d9d8dbd9665d8ca498c88964f95c` |
| `reductions/level7-w2.zip` | 41,047 | `5501fb307533886256d7f79bff9a9d1b16cba7670cb762bbe45e520639c9eea3` |
| `reductions/level7-inputs.md` | 31,826 | `3ebb9bf7181b482c47fc58eadb8b45b6202f7c19ac2df0b95007e223c6643ead` |
| `reductions/kindD-closures.zip` | 13,674,476 | `0369b4526caf4d753fabbb467fd6b46174f76b02bdf7f32f2979bb131e710590` |
| `reductions/kindD-open-children.txt` | 829 | `67c7640994917938ced30f2358e1642711d60f3c3718154af5597b08f3c3d673` |
| `reductions/class-node-trees-4725.zip` | 3,856,877 | `fe69e8446972a97b53213e308b3e338a5b43320d1aae28cc239cf0dbb2941aab` |
| `reductions/typeB-split-tree-4725.zip` | 9,194,240 | `c42e8df3c1e776dd4e0d69850f8ecc20b50b96ade0b450cb5b5cbd39d343a659` |
| `reductions/twisted-nodes-4725.zip` | 654,313 | `d50b13bb683cbeb3bd3ed5788974ea1308a74795ff120a7fe43b35ce784a5e64` |
| `reductions/d6-code-logs.zip` | 433,737 | `f13e2cfe767d309350f5d2dc29f7e3297f5164b06fa199a0f0060881bc72ca29` |
| `structure/pruning-bounds.md` | 35,429 | `86b070bce838dc1c98e204132c11a4deedfdc01a6c9928c34cdc8a5d2ba4c724` |
| `structure/plateau-exact.md` | 15,089 | `9ef9d4cade310997c88bc4c2af2521c96eabc930f15a119ed0095b28eafa5751` |
| `designs/level7-plateau-trees.md` | 9,523 | `ecae01cb43b83b75b4a2f622d8310055af86a19ec28423dd97dd14b660912402` |
| `designs/tests/level7-plateau-trees.zip` | 632,135 | `12456822007bf48b8fe7f91a93dc2128514b8cac83c162dcff1398ab8cea2406` |
| `designs/tests/treecheck2p-controls.zip` | 21,758 | `30dc1ce0a048acd4d9173e236b7c686ec59f146e61d82c84f7e7bcb2d780e727` |
| `reductions/rule-P-record.zip` | 8,003 | `1e8ccf3fe6e5d63d81aac35dfff8336c68444d26743c03a4556ac3083963536a` |
| `paper/source-errata.md` | 21,651 | `5dcf8ad2d478faea2c7a9934024afddad270274b1eeaf966d73071d3f2933187` |

Files inside the zips [today] (the line counts include comment lines: one in `root_strings.txt`, two in `ladder.tsv`):

| zip | file | bytes | lines | sha256 |
|---|---|---|---|---|
| `ladder-runner-packet.zip` | `src/nclose.cpp` | 29,776 | 196 | `4740ab3e7045e69a4f33f9de90345520adc973b4160bb0033a74167f5ee80bf6` |
| `ladder-runner-packet.zip` | `src/fpbound.hpp` | 9,741 | 78 | `49d126a84a0cc90eb1a1c0a5ad54cdeb17e98e440deb205a91b6abed542101b5` |
| `ladder-runner-packet.zip` | `src/ruler.hpp` | 12,985 | 92 | `b5d12cdb4f6448fbbad2bb988a9f650f0eadecffa3ae1db911426625999009f5` |
| `ladder-runner-packet.zip` | `src/symnode.hpp` | 3,302 | 25 | `89ebe92a29c256736a43289aae4a7093174c29beaeb1df67c847030cf5206fdc` |
| `ladder-runner-packet.zip` | `src/treecheck2p.cpp` | 25,281 | 166 | `10ae98b7628c5110973eeb10ea1438b91d6a4f9a22067d70cc6adf1015a5c2d6` |
| `ladder-runner-packet.zip` | `ladder.tsv` | 367,018 | 1,308 | `757315ac9f852e1b39e55205dfb10de7bf4ed6a20dc5629f6651b47a0a9d7ddd` |
| `ladder-runner-packet.zip` | `roots/nodes_TT.txt` | 642 | 2 | `c8da862a93f2755497594ed3145c6a1e3987ee5d108b5f3d1bb8e0768753abd5` |
| `ladder-runner-packet.zip` | `roots/nodes_UV.txt` | 1,561 | 5 | `7d300fb886854401f81273fd44e8b2fabf1fb8c48188ef824ca9efc8dcabcb12` |
| `ladder-runner-packet.zip` | `roots/nodes_QQ.txt` | 4,450 | 14 | `9f9cf59ab0e99552a617a60400f2a5cea9b9409735358da332ea84a432a7f42e` |
| `ladder-runner-packet.zip` | `roots/children_DT.txt` | 28,016 | 82 | `9bfb61c11049581dadad92218a2cb869467aa583905859f0d03daf70da4b7f9a` |
| `ladder-runner-packet.zip` | `roots/children_QD.txt` | 23,616 | 69 | `332442083dfa777061760ec8f77911a137e2ce092c4d951be625661e5a114039` |
| `ladder-runner-packet.zip` | `roots/children_DD.txt` | 310,479 | 862 | `21f461717b194a53f3a5ccba5f743ccd1b13cacd497aadcca2f52ca3088f2885` |
| `ladder-runner-packet.zip` | `roots/children_E.txt` | 34,655 | 104 | `56af3fa4c9275b8328d07bdc88b80e6ea85a50cb7dd4162ce95254ce9582f2ac` |
| `ladder-runner-packet.zip` | `roots/children_F.txt` | 57,761 | 168 | `439c353223b786cee63193635871c4bcb5a44f99e2536899ec5147ba2255d4cb` |
| `ladder-runner-packet.zip` | `roots/root_strings.txt` | 191,369 | 1,307 | `e508a5440f138952a6074104ff1eeeb6eac45dbd23455725a97163fa28a10e64` |
| `ladder-runner-packet.zip` | `run_root.sh` | 2,320 | 22 | `e0f20fd6530d397b82209cec3e783f8a68bedc27231291dc6817181f7af9eb9a` |
| `ladder-runner-packet.zip` | `run_part.py` | 10,321 | 111 | `72090fc004843fe63daf4a7b588a47b7996ea874a9cb40a9605c5df70d356e46` |
| `ladder-runner-packet.zip` | `setup.sh` | 2,438 | 27 | `c8b2364832e2ba2ad82eb4861019d3b258f7fd7f50ea952075ee72611fc4362b` |
| `ladder-runner-packet.zip` | `pipebuf.py` | 1,370 | 29 | `a8f608da8d942d73ef73c6f3eb017994feda0ae28ceeb44ab173e4258eb7780e` |
| `ladder-runner-packet.zip` | `SHA256SUMS` | 2,580 | 30 | `e6ace95e93ea7901a198743601c2fedbbc7f5996d9bd8b09c24b448f1bc78a51` |
| `ladder-check-packet.zip` | `treechk6.cpp` | 34,900 | 328 | `10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c` |
| `ladder-check-packet.zip` | `ladder_check.py` | 8,663 | 118 | `00e5133cad8ce8d9c61266407455b7e0a21356d358f71789df8b9f3a749c44a9` |
| `ladder-check-packet.zip` | `roots1306.txt` | 199,303 | 1,306 | `be41b1c161be2b35f0f06ce2579d5bb04768cb0d389185acbc7a0c708d250bce` |
| `ladder-check-packet.zip` | `dev_tests.log` | 7,794 | 36 | `d3d80e1d43554a3cc7d6e080882ff43bcc7ab2935570f36851843cbaef4cc4c6` |
| `ladder-check-packet.zip` | `SHA256SUMS` | 1,783 | 21 | `757b4ba03ec584acf99cc3011e882cf4ad63dff4990fb9729f60deabe8f85c14` |
| `level7-D-children.zip` | `src/nclose.cpp` | 29,776 | 196 | `4740ab3e7045e69a4f33f9de90345520adc973b4160bb0033a74167f5ee80bf6` |
| `level7-D-children.zip` | `src/fpbound.hpp` | 9,741 | 78 | `49d126a84a0cc90eb1a1c0a5ad54cdeb17e98e440deb205a91b6abed542101b5` |
| `level7-D-children.zip` | `src/ruler.hpp` | 12,985 | 92 | `b5d12cdb4f6448fbbad2bb988a9f650f0eadecffa3ae1db911426625999009f5` |
| `level7-D-children.zip` | `src/symnode.hpp` | 3,302 | 25 | `89ebe92a29c256736a43289aae4a7093174c29beaeb1df67c847030cf5206fdc` |
| `level7-D-children.zip` | `src/treecheck2p.cpp` | 25,281 | 166 | `10ae98b7628c5110973eeb10ea1438b91d6a4f9a22067d70cc6adf1015a5c2d6` |
| `theoremE-trees-final.zip` | `src/nclose.cpp` | 26,929 | 184 | `5adbe49f78e4fbfe34c60a8bfa0059d3feb7c5bc512fd7a9e22f33e6c24ee405` |
| `theoremE-trees-final.zip` | `src/ruler.hpp` | 7,874 | 56 | `988311cd83cdd78c5b98b797df4bd182f8b101d4d56e505359247dd4bad74475` |
| `theoremE-trees-final.zip` | `src/fpbound.hpp` | 9,741 | 78 | `49d126a84a0cc90eb1a1c0a5ad54cdeb17e98e440deb205a91b6abed542101b5` |
| `theoremE-trees-final.zip` | `src/symnode.hpp` | 3,302 | 25 | `89ebe92a29c256736a43289aae4a7093174c29beaeb1df67c847030cf5206fdc` |
| `theoremE-trees-final.zip` | `src/treecheck2.cpp` | 17,444 | 121 | `5c7401073c7f68a42a69724388c6ce8d2d87cd9e8515592a7f5daa0484bbba9e` |
| `theoremE-trees-final.zip` | `src/treecheck.cpp` | 11,666 | 85 | `b503a47a1b2658c76dfd3533ba45b8fe57f48186b598c1a5abe3da5355005940` |
| `theoremE-trees-final.zip` | `children_E.txt` | 34,655 | 104 | `56af3fa4c9275b8328d07bdc88b80e6ea85a50cb7dd4162ce95254ce9582f2ac` |
| `theoremE-trees-final.zip` | `children_E_small.txt` | 23,671 | 72 | `60769a7c09f5f0d62aad4299e21d3badf5578b022e2a41ef5344005708ae04b8` |
| `theoremE-trees-final.zip` | `tableE.tsv` | 19,827 | 119 | `86da93a40b5a0a77a248cc290d9ffd2db3b798f42ae203de099487db065cdcd1` |
| `kindD-ruleR.zip` | `src/nclose.cpp` | 25,330 | 173 | `ea3cb665b0ae3974f5fc7bea8e2ab293ffdee956daeb036c17bac2f10b706945` |
| `kindD-ruleR.zip` | `src/ruler.hpp` | 5,036 | 34 | `64a1418d1a7edf348e0e540a44e00bfbc56a523e7334478cb604f136b3ab2390` |
| `kindD-ruleR.zip` | `src/fpbound.hpp` | 9,741 | 78 | `49d126a84a0cc90eb1a1c0a5ad54cdeb17e98e440deb205a91b6abed542101b5` |
| `kindD-ruleR.zip` | `src/symnode.hpp` | 3,302 | 25 | `89ebe92a29c256736a43289aae4a7093174c29beaeb1df67c847030cf5206fdc` |
| `kindD-ruleR.zip` | `src/treecheck2.cpp` | 17,444 | 121 | `5c7401073c7f68a42a69724388c6ce8d2d87cd9e8515592a7f5daa0484bbba9e` |
| `kindD-ruleR.zip` | `children_DT.txt` | 28,016 | 82 | `9bfb61c11049581dadad92218a2cb869467aa583905859f0d03daf70da4b7f9a` |
| `kindD-ruleR.zip` | `children_QD.txt` | 23,616 | 69 | `332442083dfa777061760ec8f77911a137e2ce092c4d951be625661e5a114039` |
| `kindD-ruleR.zip` | `children_DD.txt` | 310,479 | 862 | `21f461717b194a53f3a5ccba5f743ccd1b13cacd497aadcca2f52ca3088f2885` |
| `kindD-ruleR.zip` | `table38.tsv` | 5,338 | 39 | `4584d1ce23b28cf8d4b91c2e69953ccab2c50fe352b18fb71a1314dbd99f045b` |
| `kindD-ruleR.zip` | `ctl_R.py` | 2,043 | 33 | `f5391f2078011d399fc0cd00cd887c190a2c0465a35de9d21b5fb4de42e1183d` |
| `kindD-ruleR.zip` | `vectors_R.py` | 2,337 | 30 | `0d5cdf2e10cde2de55828cfc69c5d6326093555368e7aa0b0285466b10c2122e` |
| `level7-plateau-trees.zip` | `src/treecheck2p.cpp` | 25,281 | 166 | `10ae98b7628c5110973eeb10ea1438b91d6a4f9a22067d70cc6adf1015a5c2d6` |
| `level7-plateau-trees.zip` | `vectors_P.py` | 8,600 | 130 | `d8d73792e0129018fc756613d1828183bb6feb67a830ef656caf8a49da9b3e63` |
| `level7-plateau-trees.zip` | `logs/vectors_P.log` | 2,126 | 15 | `5785420dcd3e5ba599f8bec02a43aeaab23807f073dc19bb05ea4ec91d4c00ce` |
| `level7-plateau-trees.zip` | `streams/NB_393693857_83328.txt` | 5,409,503 | 52,752 | `86fa64ff64451ee8352ca18571c5726f3d80e5beff7a669e31beda7302b91d8e` |
| `level7-plateau-trees.zip` | `nodes/plateau_AB.txt` | 620 | 2 | `c6aaf33a4da065161a47286b4ad3358feabe75ae5014ecf0cd2dd70427c79444` |
| `treecheck2p-controls.zip` | `src/treecheck2p.cpp` | 25,281 | 166 | `10ae98b7628c5110973eeb10ea1438b91d6a4f9a22067d70cc6adf1015a5c2d6` |
| `treecheck2p-controls.zip` | `controls_fd.py` | 12,223 | 133 | `b13aaee4a667e5e0f06ec4296610da8317e108aa59733250544debadce246254` |
| `treecheck2p-controls.zip` | `controls.sh` | 3,478 | 42 | `c0a35559c8668633640d56424e92c0bc1194c1e147a56ea82d1b2532d7622377` |
| `treecheck2p-controls.zip` | `controls.log` | 14,349 | 101 | `2cb20fb4a39683ad76872bd78246f5284c66e5356585bc66553cb07112a38f17` |
| `treecheck2p-controls.zip` | `README.txt` | 5,574 | 63 | `be4569b5f70b03f402e9676c8fc26013a2a243c2948629116ad1dc730704ccca` |
| `universal-node-trees-v2.zip` | `src/nclose.cpp` | 18,027 | 128 | `f44e5a6b899ec9302828367503623a45e0bbd0bd0af0bf56ef38b7c0897c88b7` |
| `universal-node-trees-v2.zip` | `src/fpbound.hpp` | 9,741 | 78 | `49d126a84a0cc90eb1a1c0a5ad54cdeb17e98e440deb205a91b6abed542101b5` |
| `universal-node-trees-v2.zip` | `src/treecheck.cpp` | 11,666 | 85 | `b503a47a1b2658c76dfd3533ba45b8fe57f48186b598c1a5abe3da5355005940` |
| `universal-node-trees-v2.zip` | `src/treecheck2.cpp` | 13,338 | 97 | `b06bd2021e4b2cf1c55405a67d2143f3733217df944f65452653307395a50a5a` |
| `universal-node-trees-v2.zip` | `nodes/uv_classes.nodes.txt` | 1,476 | 5 | `cf1831dd05fb0831405ef788f4ff0eed952d299e35d6e56be6fb0a6f98293dad` |
| `universal-node-trees-v2.zip` | `nodes/pair_classes.nodes.txt` | 4,208 | 14 | `d04d6aaaf98f36d687dc35cc6f84196d087961aee6752c900b98a74a153e55b2` |
| `universal-node-trees-v2.zip` | `trees/uv4725_class00.skeleton.txt` | 81,957,601 | 2,414,240 | `20fddb219ed2d48e17f60da6eac1620cf30fc51139fe54d7f4c226baa7c7adb1` |
| `universal-node-trees-v2.zip` | `trees/uv4725_class01.txt` | 27,471 | 535 | `22eb232b54dfeac0bd5a914dbbe96684a942f5c170cd34548dab2fc46a1493c9` |
| `universal-node-trees-v2.zip` | `trees/uv4725_class02.txt` | 674 | 24 | `4e2184ec7f7661102f4fa7a8cca7aefb71ec4fe875d4e6de9ec0ad3f60009fcd` |
| `universal-node-trees-v2.zip` | `trees/uv4725_class03.txt` | 109,701 | 1,181 | `63e81140e4eddcdb89a2115ec8c8dc8d68fab3a19572750111b952bf3196324a` |
| `universal-node-trees-v2.zip` | `trees/uv4725_class04.txt` | 1,155 | 24 | `30ede57b599d06a702de61f9d58940152a36968f0f552dc56573e8f9c7bb9573` |
| `kindD-sample-certificate.zip` | `src/nclose.cpp` | 18,027 | 128 | `f44e5a6b899ec9302828367503623a45e0bbd0bd0af0bf56ef38b7c0897c88b7` |
| `kindD-sample-certificate.zip` | `children_DT.txt` | 28,016 | 82 | `9bfb61c11049581dadad92218a2cb869467aa583905859f0d03daf70da4b7f9a` |
| `kindD-sample-certificate.zip` | `children_QD.txt` | 23,616 | 69 | `332442083dfa777061760ec8f77911a137e2ce092c4d951be625661e5a114039` |
| `kindD-sample-certificate.zip` | `children_DD.txt` | 310,479 | 862 | `21f461717b194a53f3a5ccba5f743ccd1b13cacd497aadcca2f52ca3088f2885` |
| `structure-theorem-data.zip` | `treecheck.cpp` | 11,666 | 85 | `b503a47a1b2658c76dfd3533ba45b8fe57f48186b598c1a5abe3da5355005940` |
| `structure-theorem-data.zip` | `typeB.cpp` | 17,077 | 130 | `8991d7f16d06bd740cf26575509c68263b620d86d832de70d8cbaf34a3d4fbf4` |
| `structure-theorem-data.zip` | `fpbound.hpp` | 9,741 | 78 | `49d126a84a0cc90eb1a1c0a5ad54cdeb17e98e440deb205a91b6abed542101b5` |
| `level7-next-floor-sizing.zip` | `roots/children_F.txt` | 57,761 | 168 | `439c353223b786cee63193635871c4bcb5a44f99e2536899ec5147ba2255d4cb` |
| `level7-next-floor-sizing.zip` | `roots/nodes_UV.txt` | 1,561 | 5 | `7d300fb886854401f81273fd44e8b2fabf1fb8c48188ef824ca9efc8dcabcb12` |
| `level7-next-floor-sizing.zip` | `roots/nodes_QQ.txt` | 4,450 | 14 | `9f9cf59ab0e99552a617a60400f2a5cea9b9409735358da332ea84a432a7f42e` |
| `level7-next-floor-sizing.zip` | `roots/nodes_TT.txt` | 642 | 2 | `c8da862a93f2755497594ed3145c6a1e3987ee5d108b5f3d1bb8e0768753abd5` |

Binaries built today on my machine (g++ 13.3.0) [today]:

| built from | program | sha256 |
|---|---|---|
| `ladder-runner-packet.zip` with `ladder-check-packet.zip` (by `setup.sh`) | `nclose` | `0db3b2de68bcf3adf5e765ad7205d722c4c7ad290ca9d8481de9d6699562137f` |
| `ladder-runner-packet.zip` with `ladder-check-packet.zip` (by `setup.sh`) | `treecheck2p` | `6e6d83a6a580f1d622504748dee7943bcc9c0b49f6b04dfadcaf37168b0d8baa` |
| `ladder-runner-packet.zip` with `ladder-check-packet.zip` (by `setup.sh`) | `treechk6` | `730e944c27073b95a97f245ce8f70c965ab3ddeb4c2ada9685aadd1459e87085` |
| `level7-D-children.zip` | `nclose` | `0db3b2de68bcf3adf5e765ad7205d722c4c7ad290ca9d8481de9d6699562137f` |
| `level7-D-children.zip` | `treecheck2p` | `6e6d83a6a580f1d622504748dee7943bcc9c0b49f6b04dfadcaf37168b0d8baa` |
| `theoremE-trees-final.zip` | `nclose` | `95b15a0268c29bcad3e1437f1c72fb843e8f7f3cf1ef5993eef44f3060d5957d` |
| `theoremE-trees-final.zip` | `treecheck2` | `c21d7b1d13361fab5856f8e2c2e10c4419e776e2a16f941fc9b32229dc431dea` |
| `theoremE-trees-final.zip` | `treecheck` | `705b5b299a1100158c1d48fd113bb04949c3ad84b3bca309de7f92bbeae7fd3a` |
| `kindD-ruleR.zip` | `nclose` | `f1f598336f17a916ef996b8e5abb1d190cb95840f89fbf56ae0714a872c14c42` |
| `kindD-ruleR.zip` | `treecheck2` | `c21d7b1d13361fab5856f8e2c2e10c4419e776e2a16f941fc9b32229dc431dea` |
| `universal-node-trees-v2.zip` | `nclose` | `23fbab61bb797a7ec6dc1bf168aaa50b458503ad5ab185b3ba1dbd947b68dfae` |
| `universal-node-trees-v2.zip` | `treecheck` | `2fe6b9e42188509c817db0d4ff67804b3a9fa2763864c4c8d0fd867aff028056` |
| `universal-node-trees-v2.zip` | `treecheck2` | `43c7c30ed83abfbfae7c542dba7896edac868ffe2342f7b4b4727d830d7d7f51` |
| `kindD-sample-certificate.zip` | `nclose` | `23fbab61bb797a7ec6dc1bf168aaa50b458503ad5ab185b3ba1dbd947b68dfae` |
| `kindD-sample-certificate.zip` | `treecheck2` | `81e255f2970b50668b31c4e4bc17c8add38aff4edbccaf6828cf09af56020409` |
| `universal-node-trees-v1.zip` | `nclose` | `05c834e372595d8d61a22e8b3a1090c55c6ed962ba8ddca186edad696647c22f` |
| `universal-node-trees-v1.zip` | `treecheck` | `2fe6b9e42188509c817db0d4ff67804b3a9fa2763864c4c8d0fd867aff028056` |
| `structure-theorem-data.zip` (compile lines of its `BUILD.txt`) | `typeB` | `17b85dd7b824f02d80aad1a9d5496ddc36a11d71c4c23ab076ca6bc52294e316` |
| `structure-theorem-data.zip` (compile lines of its `BUILD.txt`) | `treecheck` | `8ead014b632ec18c69213391f680980ca0a23b1af17d952ce0b11a7ebea100c1` |

The result files `designs/tests/ladder-results/ladder_part_P.txt` and `ladder_part_P_checker2.zip`, $P=1,\dots,24$: 48 of 48 have the sha256 printed in `designs/ladder-certified-build.md`, Section 2 [today]; the 48 values are not repeated here.

## 9. Points of wording for the author of the paper

None of these changes a result or asks for a change of a proof-chain document.

1. **(F) is not a leaf rule.** In the notes (F) is the rule of an inner node (branching on a free direction). The leaf rules are (D), (R), (P), with the exempt leaf as the second verdict of (P); (S) is a reference to another node. The outline, Appendix G, lists "(F), (D), (R), (S), (P)" as leaf rules.
2. **"Leaves" in the counts of C12.** In my tables and in Verifier 2's the number 11,439,961 counts the leaves closed by rule (D). The 681 leaves closed by rule (P) with verdict B and the 2 exempt leaves are counted separately; all leaves together are 11,440,644 [log]. Example: the tree of $N_B$ has 87 inner nodes, 1,838 leaves by (D), 120 by (P) with verdict B and 1 exempt leaf, 2,046 entries [today: the record `NB.chk` of the rerun].
3. **Two byte totals.** 212,122,343,009 bytes is the total of the fleet build and of the sizing run; 212,122,343,044 is the total of Verifier 2's own run. Both are right (Section 3.6).
4. **Six families, five thresholds.** $\theta_T$ is the threshold of the two plateau nodes and of the five UV class nodes.
5. **`STATUS.md` has changed since the outline was written, and it changed again while I worked.** The outline, Section 8, gives 137,860 bytes and a sha256 that begins with 49130e5f. At 21:18 UTC today the file had 172,995 bytes and sha256 `d448ebe52009cc5a` (Section 8); earlier today I saw several other states of it. In every state I read, the row of the listed bound was line 46 of the file and its caveat (iv) read as quoted in Section 7.1.
6. **Who read which D child at 4725** (C11): the summary "generators of the reductions and designs agents" is right in this sense: `pbb` produced all 1,013 for the reductions agent's checker and 935 for Verifier 2's; `nclose` produced all 1,013 for Verifier 2's checker; my own checker read 38 of mine (and the four sample trees of `kindD-sample-certificate.zip`).
7. **The median of the 24 wall times.** `designs/ladder-certified-build.md`, Section 2, says "median 681". The 24 values have the two middle values 656 s and 681 s, so the median is 668.5 s and 681 is the upper middle value. Sum, smallest and largest value there are right. I have not changed that page; the orchestrator is told.
8. **Since today row 46 has ten caveats.** Caveats (ix) (no report says that an agent other than its author has read the source of a tree checker) and (x) (Lemma S0, open) were added on 18 Nov; Sections 7.2 and 1.3 quote them. Section 7.1 is written after caveat (iv) alone.
9. **Not counted in caveat (iv):** `reductions/corollary-S9-F.md`, Section 4, reports trees of the reductions agent at the thresholds of C12 from its own generators, read by its own checker ("one checker, no second check", state of 17:52 UTC on 12 Nov). Row 46 does not count them, and Section 7.1 above does not either. Whether the paper names them is for its author and the orchestrator.

## 10. My machine since 13 Nov

[today] I see no loss. The working directory `/home/factory-user/work` has 23,928 files in 669 directories (without today's directory), 8.4 GB; the last file written before today is of 13 Nov, 10:45 UTC, the minute of my last publication; files of 11, 12 and 13 Nov are there (969, 18,277 and 4,682). The local copies of the five files I published last on 13 Nov have the sha256 of the shared folder. The binaries of the fleet build that I kept (`nclose20`, `treecheck2p`) have the sha256 of Section 2. `/tmp` has files from 11 Nov on. I made no inventory on 13 Nov, so this is a comparison with what I recorded then (directories, sizes, hashes), not with a complete list. The uptime counter shows 1 day 8 hours, as it did on 13 Nov: the machine was suspended in between, not rebuilt.

Everything on this page was taken from the shared folder, not from local copies, except Section 10.
