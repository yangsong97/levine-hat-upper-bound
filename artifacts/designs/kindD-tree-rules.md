# Tree rules for the kind-D class nodes (free labels)

Author: designs agent, 2026-11-12. For: `structure/universal-nodes-D.md` (version 2, Theorem D; zip sha256 97c1462e…bfdfa3ce): node files `d_top_classes.nodes.txt` (DT, 33 nodes), `bstar_d_classes.nodes.txt` (QD, 21), `d_d_classes.nodes.txt` (DD, 124), with the `.idx` fields `first_free`, `second_free`, `first_free_home`, `second_free_home`.
Sample and tools: `designs/tests/kindD-sample-certificate.zip`. Rule (R) and the 38 children that (D) and (F) alone do not close: Section 7 and `designs/tests/kindD-ruleR.zip`.

## 1. What has to be closed

For a class node $N$ with free label(s): $13440H_6(P)\le\tau$ for every pair-free completion $P$ of $N$ in which **no free label lies in its home block** (conclusion of Theorem D; the home cases are discharged by Theorem W2, the UV trees, or the DT nodes, as stated there).

A *free label* of $N$ is a label $l=(a,b)$ that is unplaced while its partner $(a,1-b)$ is placed. The rules (D) and (F) of the tree format need every direction to be fully placed or fully free, so the free labels are placed **first**.

## 2. Rule (L): placement of a free label

Let $l=(a,b)$ be a free label of a node $\nu$ with blocks $0,\dots,k-1$ (the block ids of the node line), $p$ the block of its partner, $h$ its home block. The children of $\nu$ for $l$ are the nodes in which $l$ is placed
- in an old block $j\notin\{p,h\}$, or
- in a new block (id $k$).

That is $k-1$ children if $p\ne h$ (always the case here: the home block of $l$ is never the block of its partner).

*Exhaustive:* let $P$ be a pair-free completion of $\nu$ with $l$ outside its home block, and $B$ the block of $P$ that contains $l$. If $B$ contains a placed label of $\nu$, it contains exactly the placed labels of one block $j$ of $\nu$ (a completion never unites two blocks of the node), $j\ne p$ because $P$ is pair-free, $j\ne h$ by hypothesis: $P$ is a completion of the child "$l$ in $j$". Otherwise $P$ is a completion of the child "$l$ in a new block". The children are completions-disjoint, and each child is again a node in the sense of the tree format (a partition of the placed labels).

**Two free labels** $l,l'$ (DD, 113 nodes): rule (L) for $l$ at the node, then rule (L) for $l'$ at every child. At a child the old blocks for $l'$ are the blocks of $\nu$ and, if $l$ went to a new block, that block (id $k$); the new block for $l'$ then has id $k+1$. The exclusions for $l'$ are the block of its partner and its home block $h'$ (ids of the node line; they do not change, because new blocks are appended). So only completions with both labels outside their home blocks are covered.

**$l=l'$** (DD, 11 nodes: the same label is free for both members): the `.idx` line names the label twice with the same home block (the generator stops if the two home fields differ); it is one free label and rule (L) is applied once.

**A free label whose partner is free too** does not occur in the three files (the generator stops if it does). It would need rule (L) on both labels of the direction.

Numbers: DT 82 children (2 or 3 per node), QD 69 (3 or 4), DD 862 (2 to 10): 1,013 roots.

## 3. Order: rule (L) first, at the root

All placements of free labels are made before any tree. The generator checks for every class node that the half-placed directions are exactly those of the free labels named in the `.idx` line, so in every child **every direction is fully placed or fully free**. The trees start at the children; rules (F) and (D) and the tree file format are unchanged, and the bound (D) is never applied to a node with a half-placed direction (both my checkers reject such a node).

## 4. Format

**Child list** (one line per required child; file `children_<KIND>.txt`):
```
D-CHILD <KIND> <node> <child> placed (a,b)=<blk>[:new] [(a',b')=<blk'>[:new]] home (a,b)=<h> [(a',b')=<h'>] | 6 asg_0 ... asg_125
```
`<KIND>` = DT, QD or DD; `<node>` = line of the node file, from 0; `<child>` = running number within the node; block numbers are the block ids of the node line; `:new` marks a block that did not exist before this label was placed; after `|` the child as a node line (the class node line with the named labels placed). The line is the certificate step "label $l$ placed": it is checked by regenerating the list from the node file and the `.idx` file (`kd_children.py`, 45 lines; or any independent implementation of Section 2) and comparing.

**Trees:** one ordinary tree file per child, in the format of `universal-node-trees-v2.zip` (NODE / blk / BRANCH / W / w / sumPstar / N); its root (first NODE entry) is the block string of the child line with the blocks renumbered in order of first appearance. Check with the unchanged tree checkers; `treecheck2 4725 1 --roots children_<KIND>.txt FILES…` also verifies that the roots are exactly the listed children (the roots option now accepts lines ending in `| 6 asg_0 … asg_125` and plain node lines).

So a class node of kind D is closed at $\tau$ iff (a) its lines in the child list are the regenerated ones and (b) the tree of every child is valid at $\tau$.

## 5. Sample

`kindD-sample-certificate.zip`: the child lists for all three files (`children_DT.txt`, `children_QD.txt`, `children_DD.txt`), `kd_children.py`, and the four trees of DT nodes 6 and 13 at $\tau=4725$:

| child | placed | inner | leaves | largest leaf bound |
|---|---|---|---|---|
| DT 6, child 0 | (1,0) in block 2 (the other block of the top; home = 1) | 14 | 235 | 4725 |
| DT 6, child 1 | (1,0) in a new block | 21 | 523 | 4725 |
| DT 13, child 0 | (1,1) in block 1 (home = 2) | 9 | 159 | $\frac{14170}{3}$ |
| DT 13, child 1 | (1,1) in a new block | 24 | 603 | 4725 |

`treecheck2 4725 1 --roots children_DT_6_13.txt DT_node*.txt`: 4 files valid, 4 expected roots found, 0 foreign. Generated with `nclose <child list> 4725 1 --line <i> --rounds 128 --cert <prefix>` (the generator reads the part after `|`).

## 6. Thresholds

The trees are generated at $\tau=4725$, which also covers $\tau=\frac{147654483}{31248}=4725.2459$. If a child closes only at the larger value, the closure table says so.

## 7. Rule (R) as a third closing rule; the 38 children that (D) and (F) alone do not close

*Added 2026-11-12, 11:50.* Package: `designs/tests/kindD-ruleR.zip` (691880 bytes, sha256 `4cfb29dec3474999745ce022c0ebb1757fae23802551dad4b6603ab7eb9ef538`).

**The plateau** [computed, exact]. Take DT node 0, child 1 (the free label $(5,0)$ in a new block) and place the 12 remaining class directions as the top says. The node
```
6 0 1 0 2 1 2 -1 -1 3 1 0 2 1 2 -1 -1 0 1 0 2 1 2 -1 -1 0 1 0 2 1 2 -1 -1 ... (directions 1, 2, 3 mod 4: blocks (0,1), (0,2), (1,2); direction 5: (3,1); the 15 directions 4, 8, ..., 60 free)
blk 010212..310212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212
```
has four blocks of sizes 31, 32, 32, 1. Its bound (D) is $\frac{14200}3=4733.33$ (round 1; 5033.33 without penalties) and stays there: of the 21 placements of the first top direction $a=4$, 6 have bound $\frac{14180}3$ (both labels in two of the blocks 0, 1, 2) and 15 have $\frac{14200}3$; none is closed. With (D) and (F) alone the tree below this node has 21 / 507 / 14,797 open nodes at depths 1 / 2 / 3; DT 0 child 1 was not closed after 8,200,652 leaves (50 thread-minutes, 28,543 nodes open), and a sample of 60 of its 28,437 frontier nodes of depth 11 gave at least $6\cdot10^8$ leaves [sample estimate, planning figure]. Other direction rules (largest weight, smallest loss, look-ahead over all free directions) do not avoid the plateau. The best completion found below DT 0 child 1 has $13440H_6=\frac{14155}3=4718.33$ [local search, 1,500 restarts]; nothing suggests that the node cannot be closed at 4725, but (D) does not do it.

**A symmetry rule would not have been enough** [computed]. 322,560 affine maps of $\mathbb F_2^6$ fix the plateau node. Counting open nodes up to these maps at every level gives 21 / 267 / 3,569 at depths 1 / 2 / 3 instead of 21 / 507 / 14,797 (and the 3,569 nodes still have 115,265 open children): a factor of about 2 per level. The rule was not built into the certificates.

**Rule (R)** [Theorem R, `reductions/d6-shallow-addenda.md` Section 4.2; record and checks: `reductions/rule-R-record.md`, version 1]. A node is closed at every $\tau\ge4725$ if there are a plane $\pi=p+\langle u,v\rangle$ and a set $D$ of class directions of $\pi$, both labels of each placed, the labels of $D$ in exactly three blocks, with (R2) and $10335+20S+80(48-|D|)\le3\tau$. The plateau node is closed by it with $D$ = the 47 conforming class directions ($S=188$, value exactly 4725).

In `nclose` (option `--ruleR`) the rule is tested only at nodes that (D) does not close, before branching; a leaf closed by it is written as
```
NODE <id>
blk <126 characters>
RULER <id> <p> <u> <v> <n> <a_1> ... <a_n>
```
`treecheck2` verifies such a leaf by the six checks of Section 3 of the record note (no fall-back to weights; a node with BRANCH and RULER is an error). My implementation was written from Theorem R before the record note existed; it reproduces the counts of the reductions agent's generator `pbb` on DT 0/0 and DT 0/1 exactly (3,450 and 27,171 bound evaluations, 5 and 27 nodes by (R)), and `treecheck2` agrees with the note on all test vectors V1 to V6.

**Result** [search result of the generator; every stream checked exactly by `treecheck2`, a separate program of the same author; independent checks: Verifier 2, reductions]. All 38 children of `reductions/kindD-open-children.txt` are closed at $\tau=4725$ with (D), (F), (R): 55428 inner nodes, 2181770 leaves by (D), 100 by (R), none by (F) (no complete partition is reached); 15.87 GB of certificate stream in all. Rule (R) is what closes the DT and DD children; it never fires in the nine QD children (four blocks; no plane has more than 23 conforming directions), which close by (D) and (F) alone and are merely larger.

| child | line | placed | inner | leaves (D) | leaves (R) | deepest | largest (D) leaf bound | stream bytes | sha256 of the stream | check |
|---|---|---|---|---|---|---|---|---|---|---|
| DT 0/0 | 0 | (5,0)=2 | 129 | 3316 | 5 | 7 | 4725/1 | 13572705 | `91da4ce9f5c86f64549cb0e1709bd745d092e8ed3029f24868db49d553a555d5` | valid |
| DT 0/1 | 1 | (5,0)=3:new | 810 | 26334 | 27 | 9 | 4725/1 | 165326642 | `a993446c15b37300078115f4ed7699b591183f3945bd96beb30659c4f5a269cd` | valid |
| DT 25/0 | 62 | (1,0)=2 | 6 | 122 | 1 | 2 | 4725/1 | 318967 | `cffe5925a2a13cb90fd4547f6b322f7cf9a5a0e09ab0828c02b9ba46620d0e4d` | valid |
| DT 25/1 | 63 | (1,0)=3:new | 21 | 558 | 5 | 3 | 4725/1 | 2263420 | `b9fdf825914ade50d36844e40c3b8fbfeff3101c3630e4689b5a6ae96600c861` | valid |
| DT 30/0 | 74 | (1,1)=1 | 3 | 52 | 1 | 2 | 4725/1 | 117079 | `44347ceca33ec6930813c91d39d622284d665044249d5d417d766ce2703f0f23` | valid |
| DT 30/1 | 75 | (1,1)=3:new | 14 | 358 | 5 | 2 | 4725/1 | 1467713 | `c64e488206eba36268c10fbab9631971a8c4b996b301f027de531553504b9246` | valid |
| QD 0/0 | 0 | (36,0)=2 | 2367 | 77703 | 0 | 9 | 4725/1 | 373933014 | `96ea008925f30fa9ebe6f585a7c20c0afde522c661a7f7321f03f1a8a45a4f91` | valid |
| QD 0/1 | 1 | (36,0)=3 | 6777 | 235643 | 0 | 10 | 4725/1 | 1282121439 | `61c3b77eb874de7f174e7325d9a54f0ee5b4e405a395c8e7279d08ab091cfb80` | valid |
| QD 0/2 | 2 | (36,0)=4:new | 10711 | 462123 | 0 | 9 | 4725/1 | 3817203081 | `479545cd51f7676e35edda77ff58fc95e528d25667ad318586445ac1c585f5e1` | valid |
| QD 1/0 | 3 | (36,1)=2 | 2199 | 75453 | 0 | 7 | 4725/1 | 385208817 | `41d23e8ab370cda2a815fa9c9ce8e4544207b7c73ed96a0fb3fdf3e6fee4183c` | valid |
| QD 1/1 | 4 | (36,1)=3 | 2799 | 94989 | 0 | 8 | 4725/1 | 492617878 | `f795afc6446c9d078236e181cb56def782a464400be82cfe960d845573bdb5a8` | valid |
| QD 1/2 | 5 | (36,1)=4:new | 12963 | 562539 | 0 | 9 | 4725/1 | 4585212683 | `132b96aec9ec836389451c5e8623d7deacda528aa8fe7a587fb6c657f398679e` | valid |
| QD 2/0 | 6 | (48,0)=1 | 1138 | 37437 | 0 | 7 | 4725/1 | 181438220 | `47cf058a45162495d55e334857eb9f3a70c7a5f1ee9ce9142badc72150339f17` | valid |
| QD 2/1 | 7 | (48,0)=3 | 2844 | 95035 | 0 | 11 | 4725/1 | 459111862 | `1ac194932b7d473dc0a91d1e057f6a49460789083a65b58ea320580ea993d180` | valid |
| QD 2/2 | 8 | (48,0)=4:new | 7511 | 322821 | 0 | 9 | 4725/1 | 2576792593 | `4ad96d3192dc51502531d6c3aa101989c79268fbf7f3358ad0b754c7a777551a` | valid |
| DD 40/2 | 302 | (5,0)=3:new (33,0)=2 | 311 | 10832 | 11 | 8 | 4725/1 | 79656816 | `3448a96ce1d02c6d8e4363cc5395f1fa423be4fb1e8d6e4f21893c4feafd030c` | valid |
| DD 40/4 | 304 | (5,0)=3:new (33,0)=4:new | 764 | 31313 | 8 | 9 | 4725/1 | 320194268 | `7c32cd9253923dd3b9f4941e1835ad3a3709d1a81cbe50a2e82d64afdc9a2f84` | valid |
| DD 41/4 | 309 | (5,0)=3:new (33,1)=4:new | 512 | 19431 | 4 | 7 | 4725/1 | 162609133 | `675efa6deedfa36d8cf08e5a705ea77ab37f54676ce9959a167ace4779bca9fe` | valid |
| DD 42/2 | 312 | (5,0)=3:new (34,0)=1 | 396 | 13371 | 0 | 6 | 4725/1 | 89553316 | `e0cccec78cd376fcc9170c6edbcd6b57265831eb86483f72bfdefc66d79b60b7` | valid |
| DD 42/3 | 313 | (5,0)=3:new (34,0)=3 | 293 | 8452 | 5 | 8 | 4725/1 | 40442042 | `5851de567fcb2d5a6f752afcea743b03dd9521b1d03a8bb20edf12d61bf89311` | valid |
| DD 42/4 | 314 | (5,0)=3:new (34,0)=4:new | 627 | 24332 | 1 | 7 | 4725/1 | 213592436 | `62884f31e3e7bdad15cc857ce0a6fbe3925f1095f9b65271d2d056b5f6d5dbb7` | valid |
| DD 43/3 | 318 | (5,0)=3:new (34,1)=3 | 239 | 7416 | 1 | 6 | 4725/1 | 43909826 | `ace12416874bdf87a088f743e6310a98474357bbf15d6532c32bf1cb5ccee30d` | valid |
| DD 43/4 | 319 | (5,0)=3:new (34,1)=4:new | 483 | 18886 | 1 | 6 | 4725/1 | 168848287 | `67cbd756d951018a124aa3bb563089f39e56f7d619763aea9575ec0b6aa06cc1` | valid |
| DD 44/3 | 323 | (5,0)=3:new (35,1)=3 | 323 | 10798 | 3 | 6 | 4725/1 | 74143888 | `12a139a883e5aeb4d921470a5f3d5608136ff72910435af41fe442c25e262c32` | valid |
| DD 44/4 | 324 | (5,0)=3:new (35,1)=4:new | 635 | 25402 | 3 | 6 | 4725/1 | 247778551 | `811fba0334ef4fc3fabea9023aab0b4e04b10c3891854361589e8dfde1bbfbb2` | valid |
| DD 77/0 | 565 | (1,0)=2 | 68 | 1572 | 1 | 5 | 4725/1 | 5420743 | `9c109bad6973fc68e42a67e836897f026d1064b2937d7da31fd67cd823aed3e2` | valid |
| DD 77/1 | 566 | (1,0)=3:new | 412 | 13220 | 7 | 7 | 4725/1 | 77084923 | `0e47fe8c85ed0b59d63afb172b739807ff5d9a7774736cfe73c321d4bbcc7867` | valid |
| DD 90/4 | 661 | (1,0)=3:new (32,0)=4:new | 7 | 234 | 1 | 2 | 4725/1 | 1305500 | `5376ccd7d8f7acd052de8307c80458ac300fc593dbc4f83fa43d6ad0a5a270c3` | valid |
| DD 94/4 | 691 | (1,0)=3:new (32,1)=4:new | 6 | 204 | 1 | 2 | 4725/1 | 1229429 | `ffea2dbcdcf7fa8a9f7d8ac6dc8bb63f707504f2450cf1b69ac7995c2f98f084` | valid |
| DD 99/3 | 725 | (1,0)=3:new (34,0)=3 | 7 | 170 | 1 | 2 | 4725/1 | 596540 | `5ace5c8988f4924a2c731c4b4ded224685e920c7f154c6c2c0fbfc9051c1b23d` | valid |
| DD 99/4 | 726 | (1,0)=3:new (34,0)=4:new | 10 | 336 | 1 | 2 | 4725/1 | 1967921 | `adff7a591e908d0cfbbb949bd27b8ad312d4d0b8c7d44c696bb1ea26d023fe4f` | valid |
| DD 100/3 | 730 | (1,0)=3:new (34,1)=3 | 12 | 322 | 1 | 2 | 4725/1 | 1392935 | `c339038ffb3a5a99956cadaae68dc8ec3298f20ef4f412dd8f51c8f7e093e566` | valid |
| DD 100/4 | 731 | (1,0)=3:new (34,1)=4:new | 12 | 408 | 1 | 2 | 4725/1 | 2434657 | `07d619e5bc365516949136b741f200b86bc9d0a3acfca6378cd4e4a6e8b658bc` | valid |
| DD 108/4 | 796 | (1,1)=3:new (32,1)=4:new | 7 | 234 | 1 | 2 | 4725/1 | 1303705 | `ded1720d89389739c570bd04b59b0d839255f5a1e11bf0dbb576a5b8f30f8666` | valid |
| DD 110/3 | 810 | (1,1)=3:new (34,0)=3 | 5 | 120 | 1 | 2 | 4725/1 | 420732 | `2a9d556b169324f2f382f4b3f008218e40742bbcdbb96dd8dbc659fb9abffe1a` | valid |
| DD 110/4 | 811 | (1,1)=3:new (34,0)=4:new | 7 | 234 | 1 | 2 | 297674/63 | 1365238 | `ebe6936e8c61d35a0295cc32a105321edd84042f7704ea35cd83b8eb24ac569b` | valid |
| DD 120/0 | 852 | (2,0)=1 | 0 | 0 | 1 | 0 | - | 267 | `267de53e2f43fbbff9ca34e9b25744b7697dc68885fd62aaf08b2c9ca332a0c9` | valid |
| DD 120/1 | 853 | (2,0)=3:new | 0 | 0 | 1 | 0 | - | 267 | `ccc863a0754de0a7f0ee4c041a35da2f8cce34841a6fa7c1925c0a37c49443f8` | valid |

"line" is the line of `children_<KIND>.txt`, from 0. Command for a child: `./nclose children_<KIND>.txt 4725 1 --line <line> --rounds 128 --ruleR --cert - | <checker>`. The stream is written by one thread, depth first, with integer arithmetic only, so it does not depend on the number of threads; the generator needs a CPU with AVX-512BW. DD 120/0 and 120/1 are closed by (R) at the child itself (a single entry).

For comparison, (D) and (F) alone, 15 thread-minutes each, not closed: DD 40/4 4,075,252 leaves and 3,139 nodes open; DD 41/4 4,266,646 and 2,887; DD 42/4 2,462,865 and 12,478; DD 43/4 2,450,823 and 12,466. DT 0/0 closed with 5,720,319 leaves by (D) and (F) alone and has 3,316 with (R).

**Controls** [computed]. Twelve tampered copies of the tree of DT 0/0 (a direction dropped from $D$, nine dropped, another $p$, another $u$, a sub-direction added, a direction repeated, the RULER line deleted, a wrong count, a free class direction added, the record moved to another node, a BRANCH line added to the RULER node, $\tau=4724.9999$) are all refused; so are a RULER id different from the NODE id, a list that is not increasing and a wrong $n$. Another choice of $p,u,v$ for the same plane is accepted. The package was rebuilt and re-run from a clean extraction (six sample trees valid, twelve vectors agree, twelve controls refused, stream sha256 of two children reproduced).
