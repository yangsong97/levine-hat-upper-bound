# Lemma S0: the hypothesis of its node form, where the chain uses it, and what happens without it

Verifier 2 (independent check; own programs, exact integers only). Written 18 November 2026, 21:19 UTC by the clock of my machine. Programs, node files and logs: `verification2/S0-hypothesis-check.zip`.

State of my machine since 13 November: nothing lost that I can see (work directory, sources of all reports, local copies of the versions I read, zips and /tmp are present).

Question (orchestrator, 18 November). Lemma S0 of `reductions/d6-shallow-addenda.md`, Section 4.3, ends: "if $13440H_d\le\beta$ holds for every pair-free completion of a node whose placed labels contain no pair, it holds for every completion of the node". Its author says that the proof needs a further property of the node, that no direction is half placed (condition (N1) of `reductions/d6-light.md`, Section 4a.1), and that the statement does not say so. Asked: (a) is that reading right, and what is the exact hypothesis; (b) on which statement did I verify S0; (c) every place in the chain behind row 46 where a bound passes from the pair-free completions of a node to all completions, with my own count on the nodes; (d) the tree statements on nodes with a half-placed direction.

Words. A direction is *half placed* in a node if exactly one of its two labels is placed. A *placed pair* is a direction whose two labels are placed in one block of the node. "S0 (d)" is the node form of the lemma (the name of the paper: Lemma A.5 (d)); the *partition form* is its first sentence (moving both labels of a pair into two new blocks does not lower $H_d$), which has no hypothesis.

## 0. Verdict

**The chain behind row 46 is inside the hypothesis everywhere** (the first of the three forms asked for), within the limits of Section 9. In detail:

1. **(a) The author's reading is right [proven].** The proof of S0 (d) needs: no placed pair, and no half-placed direction. (It also goes through if the placed label of a half-placed direction is alone in its block of the node; nothing more.) Section 2.1.
2. **New: without that hypothesis the statement is false [computed, exact; three evaluations of mine that agree].** There is a node of level 6 with one half-placed direction and no placed pair in which every pair-free completion has $13440H_6\le\frac{71255}{16}=4453.4375$ and the completion with the unplaced label in the block of its partner has $13440H_6=4460$. The same at level 4 and at level 5. The nodes are given in full in Section 2.2 and in the zip. So "it is not known whether the statement holds" (erratum no. 1) should read "the statement is false there".
3. **(b)** I verified S0 on version 2 of the addenda. Statement and proof of the lemma are the same, byte for byte, in the text version 10 of the folder [computed]. What I verified is the statement for nodes in the notation of the addenda, which are nodes with (N1); my report did not say that (N1) is needed, and it should have. Section 3.
4. **(c)** The node form is used at four places: the tree of class (ii) of Proposition R3, the 16 trees of Proposition R4, and the same two families in Propositions R3$'$ and R4$'$. Own count: **0 half-placed directions and 0 placed pairs** on all 384 type-B nodes, all 128 twisted nodes, and the node files of `reductions/level7-w2.zip`. All four places are inside the hypothesis. Section 4.
5. **(d)** No tree of the chain has a root with a half-placed direction: own count, 0 half-placed directions and 0 placed pairs on all 1,306 roots of run K and on the roots at 4725. The class nodes with a half-placed direction (178 of Theorem D, 6 ED, 12 FD) are used only through rule (L) and through statements about pair-free completions, applied to pair-free partitions. Section 5.
6. **The counterexample bears on no statement of the chain behind row 46.** It shows that the node form of S0 is false for a node with a half-placed direction, as a general statement. It does not show anything about a particular class node of Theorems D, E, F, and it does not touch the partition form or S0 (d) with its hypothesis. No step of the chain applies the node form to a node with a half-placed direction (Sections 4 to 6).
7. The final corollaries need even less: in the chain behind row 46 every tree statement and every pair theorem is applied to a pair-free partition. The words "pair-free or not" in Propositions R3, R4, R3$'$, R4$'$ and Theorems W, S, W2, W2$_7$ are true (item 4) and are not needed for the listed bound. The partition form is needed, in two places (Section 4.3).

## 1. Documents read (sha256 of the files in the shared folder, recomputed by me)

| document | sha256 | what I read for this report |
|---|---|---|
| `reductions/d6-shallow-addenda.md` (text version 10) | caefa4d41faf33642842980201187998e22c8cbca72e36081f49542492bea9d6 | line 4; Sections 4.2, 4.3, 4.7; lines 345 to 347; point (a)(iii) of Section 4.11; Section 4.12 |
| `reductions/d6-light.md` | 7226b223f0e67d67200375e5326b0999f0966668dc6869db3b3eace4d2212406 | Section 4a.1 (lines 149 to 160), Theorem 5 (statement) |
| `reductions/level7-w2.md` (version 2) | 1100a8727d3327bbf9c0663367310f674909d9d8dbd9665d8ca498c88964f95c | Sections 1, 5, 6 (statements and the lines on S0) |
| `reductions/corollary-S9.md` (version 2) | 9be1baf62376ccef1a28dbbc4024de8e6baaec9ad6f1c909fcb9ab7b75907dd9 | Sections 1 to 3: every line with "pair-free", "completion" |
| `reductions/corollary-S9-F.md` | cbd28a95aa1a8b8d11ffbde54e22492f8f76ef15974367d46288a1a8d7566e40 | Proposition S9a-F with proof and remarks |
| `reductions/corollary-S8E.md` | 4c6e20a9db4e261806f3d91e36a537a01932012a21d3396755741fdcbd2e9ab6 | (T80), the proofs of S8E, S8E-b, R7: the lines on pair-free |
| `reductions/proof-overview.md` (version 23) | a743ba209fb368b500df74bb3cc641b7b8bafe258632535799a9924dc5beb565 | links A, B, G (lines 148 to 172), I (lines 220 to 226) |
| `reductions/rule-R-record.md`, `reductions/rule-P-record.md` | 0944c73e194df9b96cead5775510ccbc9fe366497abaa4fe4d14592779c370c6, a8c521ae2455919a481cfbe87b0b31823cb16729febdf8ecf8ecda366ec8a7fe | the lines on half-placed directions and on "every completion" |
| `structure/lift-lemma.md` | 51c171d243276aea7ffd01e1f2bcaf2a497b076057eeae02745a5a467d2ab244 | Corollary (line 35), Section 5 |
| `structure/universal-nodes-UV.md` | c5198f7cf5b4f2a54ef5ed68ed6fd94d8ec06c649315ee556e138499e99672f5 | Section 1 |
| `structure/universal-nodes-D.md` (version 3) | 7cf53441abfe58d2296f6eb722b5ad505112cb9d5c42407175350225211e6e34 | Section 2 (lines 29 to 39) |
| `structure/theorem-E.md`, `structure/theorem-F.md` | 43159eb95e19acf0871e89557c1bbfc3b3b0a495140fcb6184ed8465c139e144, 565f737d399067ef994a299e5fc829d3a1097e7dda376d1f63bf14d8cc683acf | Sections 5 and 6 |
| `designs/kindD-tree-rules.md`, `designs/ladder-runner-packet.md`, `designs/tests/structure-theorem-tests.md` | af2033aaa0d59fb91d1306ab3e7982998c700944bda94d9c17e328a9379b47c6, 0a9411e80243e852b318aed0027606342143901c473218148bd48c53f006598c, 3fea6d8a94dc276318d9aa34fc84c9e75e1d1d893b03c7b980bc6c5cdd93efe8 | the lines found by the search of Section 4.4 |
| `paper/source-errata.md` (state 21:11 UTC) | 5dcf8ad2d478faea2c7a9934024afddad270274b1eeaf966d73071d3f2933187 | all; nos. 1, 18, 19, 20, 24 are answered in Section 7 |
| `paper/paper-src.zip`, file `aA-descent.tex` | 00cb974d5c238dc38d5b78ee307d9ad4987b15129721fbc7eb52a9c123f48798 | lines 116 to 152 only (Lemma A.5, Remark A.6); the check of stage 1 is a separate report |

Node files (data): `reductions/d6-code-logs.zip` f13e2cfe767d309350f5d2dc29f7e3297f5164b06fa199a0f0060881bc72ca29; `reductions/level7-w2.zip` 5501fb307533886256d7f79bff9a9d1b16cba7670cb762bbe45e520639c9eea3; `reductions/typeB-split-tree-4725.zip` c42e8df3c1e776dd4e0d69850f8ecc20b50b96ade0b450cb5b5cbd39d343a659; `reductions/twisted-nodes-4725.zip` d50b13bb683cbeb3bd3ed5788974ea1308a74795ff120a7fe43b35ce784a5e64; `structure/universal-nodes-UV.zip` 99c87f6dc94fca18a964eed99b8e8fa86e4db891b96942e1249639affbf18880; `structure/pair-classes.zip` a59fdc2496be31a2986d2458ae2f7dbba750ae2fd7838aabcd3b634236c6697e; `structure/universal-nodes-D.zip` 09e2e3b22abfeee26d2686bf0aed74ef561426e72aaa2d20b1be52cf24d8be33; `reductions/kindD-closures.zip` 0369b4526caf4d753fabbb467fd6b46174f76b02bdf7f32f2979bb131e710590; `structure/theorem-E-nodes.zip` d77676025c1a671d3e0a256ba03f0260f6f46f74f5c2986757cdfdf107af6289; `structure/theorem-F-nodes.zip` 5d1ed0379bb1cc4c685f1f8877a505206fb05fc7b571ba2c8727d4ee1e6adbf9; `reductions/kindE-closures.zip` 8333ce4da0f630cd6507c666b357b7fdab18ce719ca263f1693c071cf43b739a; `reductions/class-node-trees-4725.zip` fe69e8446972a97b53213e308b3e338a5b43320d1aae28cc239cf0dbb2941aab; `reductions/corollary-S8E.zip` 5e69a85a9505051ccc7758492cb7ff216ec4e8505e74367d15424d9abafa0ed6; my `roots1306.txt` be41b1c161be2b35f0f06ce2579d5bb04768cb0d389185acbc7a0c708d250bce (the file of `verification2/ladder-check-packet.zip`, 7f57948ae8a30c12b031233afeadfffce6a61757e54e75255e1f25447fe6e0d9).

## 2. (a) The hypothesis

Definitions as in `d6-light.md`, Section 4a.1: a node places some labels in blocks; a completion is a partition $P$ of all labels in which two placed labels share a block if and only if they share a block of the node.

### 2.1 What the proof needs [proven]

The proof takes a completion $P$ and a direction $a$ whose two labels lie in one block of $P$, and moves $(a,0)$ and $(a,1)$ into two new blocks of one element each. By the partition form, $H_d$ does not fall. The step is of use only if the new partition is again a completion of the node.

- Both labels unplaced: the placed labels are not touched; the new partition is a completion. This is the case of the proof ("only free labels are moved").
- Both labels placed: then they share a block of the node, a placed pair. After the move they are in different blocks: not a completion. The statement excludes this ("whose placed labels contain no pair").
- Exactly one placed, say $(a,0)$ in the block $B$ of the node, and $(a,1)$ unplaced, in the block of $P$ that contains $B$. After the move $(a,0)$ is alone. If $B$ holds another label, two labels of $B$ are now in different blocks: **not a completion.** (If $B=\{(a,0)\}$ the new partition is a completion, and the proof still works.)

A completion can put an unplaced label into the block of its placed partner, and nothing in the definition of a completion forbids it. So the proof covers every completion exactly if the node has no placed pair and no half-placed direction whose placed label shares its block with another label. For the nodes of the sources this is: no placed pair, and (N1). The statement in the addenda names the first and not the second. The addenda adopt "nodes with (N1) to (N3)" as their notation in line 4, so within Sections 1 to 4.11 "node" means a node with (N1) and the lemma is right as meant; from Section 4.12 on the same word is used for class nodes at which (N1) fails (line 778 says so), and for those the lemma is not available.

### 2.2 Without the hypothesis the statement is false [computed, exact]

Notation: directions $a=1,\dots,2^d-1$ as binary vectors, points $x=0,\dots,2^d-1$, $a\cdot x$ = parity of the bitwise AND; the label $(a,b)$ covers $x$ iff $a\cdot x+b$ is odd; $n=2(2^d-1)$; for a partition with $k$ blocks, $n\,H_d$ is the average over the $2^k$ keep patterns of the blocks of $\max_x\#\{\text{kept labels covering }x\}$.

**Node $N_6$ (level 6; file `design_B4_6.txt`).** Unplaced: the label $(1,1)$. Its partner $(1,0)$ is placed. The 125 placed labels lie in 10 blocks:

- $X$ = $\{(1,0)\}\cup\{(b,1):2\le b\le63\}$ (63 labels);
- $Z$ = $\{(b,0):b\text{ even}\}$ (31 labels);
- $Z_2$ = $\{(b,0):b\text{ odd},\ 17\le b\le63\}$ (24 labels);
- seven blocks of one label: $\{(b,0)\}$ for $b=3,5,7,9,11,13,15$.

No block holds both labels of a direction; direction 1 is the only half-placed direction; every other direction is fully placed. The node has 11 completions, and all but the first are pair-free:

| the label $(1,1)$ lies in | $H_6$ | $13440\,H_6$ |
|---|---|---|
| $X$, the block of its partner (not pair-free) | $\frac{223}{672}$ | $4460$ |
| $Z$ | $\frac{14251}{43008}$ | $\frac{71255}{16}=4453.4375$ |
| $Z_2$ | $\frac{667}{2016}$ | $\frac{13340}{3}=4446.67$ |
| one of the seven blocks $\{(b,0)\}$ (the same value for each) | $\frac{2033}{6144}$ | $\frac{71155}{16}=4447.1875$ |
| a new block | $\frac{85441}{258048}$ | $\frac{427205}{96}=4450.05$ |

Largest value over the pair-free completions: $\frac{71255}{16}$, attained with the label in $Z$. The completion with the label in the block of its partner is larger by $\frac{105}{16}=6.5625$ (in $H_6$: $\frac1{2048}$). With $\beta=\frac{71255}{16}$ the hypothesis of the sentence of S0 holds for $N_6$ and its conclusion fails.

**Node $N_4$ (level 4; file `design_A_4.txt`).** Unplaced: $(1,1)$; its partner $(1,0)$ is placed. The 29 placed labels lie in 9 blocks: $X=\{(1,0)\}\cup\{(b,1):2\le b\le15\}$ (15 labels); $Z=\{(b,0):b\text{ even}\}$ (7 labels); seven blocks $\{(b,0)\}$, $b=3,5,\dots,15$. No placed pair. Ten completions:

| the label $(1,1)$ lies in | $H_4$ | $13440\,H_4$ |
|---|---|---|
| $X$, the block of its partner (not pair-free) | $\frac{2591}{7680}$ | $\frac{18137}{4}=4534.25$ |
| $Z$ | $\frac{647}{1920}$ | $4529$ |
| one of the seven blocks $\{(b,0)\}$ | $\frac{5161}{15360}$ | $\frac{36127}{8}=4515.875$ |
| a new block | $\frac{5179}{15360}$ | $\frac{36253}{8}=4531.625$ |

Largest value over the pair-free completions: $\frac{36253}{8}=4531.625$, attained with the label in a new block. The completion with the pair has $\frac{18137}{4}=4534.25$, larger by $\frac{21}{8}$ (in $H_4$: $\frac1{5120}$). (In my heads-up of 21:10 I gave these two numbers in the order "completion with the pair, largest pair-free completion", the reverse of the order I used for level 6. The numbers were right; the order was confusing.)

**Level 5 (file `design_A_5.txt`).** The same construction: $X=\{(1,0)\}\cup\{(b,1):b\ge2\}$, $Z=\{(b,0):b\text{ even}\}$, fifteen blocks $\{(b,0)\}$ for odd $b\ge3$; 17 blocks. Completion with the pair: $13440H_5=\frac{71659035}{15872}=4514.808$. Largest pair-free completion: $\frac{286397895}{63488}=4511.056$, with the label in $Z$ (new block: $\frac{570198405}{126976}=4490.60$; a block $\{(b,0)\}$: $\frac{284994045}{63488}=4488.94$). Difference in $H_5$: $\frac{2269}{8126464}$.

**A second node of level 6 (file `design_B5_6.txt`):** as $N_6$ with fifteen one-label blocks ($b=3,\dots,31$ odd) and $Z_2=\{(b,0):b\text{ odd},\ b\ge33\}$; 18 blocks. Completion with the pair: $\frac{13540}{3}=4513.33$; largest pair-free completion: $\frac{27655205}{6144}=4501.17$ (label in $Z$).

**File format.** One line of $n$ integers: the block of the label with index $2(a-1)+b$, and $-1$ for the unplaced label. `design_A_4.txt` is

`0 -1 1 0 2 0 1 0 3 0 1 0 4 0 1 0 5 0 1 0 6 0 1 0 7 0 1 0 8 0`

**How the values were computed, three times.** (1) `s0_node1.cpp`: one pass over the keep patterns of the node's blocks; for each pattern the maximum and whether a maximiser is covered by the unplaced label; this gives all completions at once. (2) `s0_direct.py`: every completion is written out as a full partition and evaluated from the definition above, on its own, with no formula of differences. (3) `s0_third.py`: the same full partitions given to `ev`, the C++ evaluator of my earlier reports (the one that reproduces the certified values of the chain). The three agree on every completion of the four nodes. Control in (3): on each of the four partitions with the pair, moving **both** labels of direction 1 into two new blocks does not lower $H$ (level 6: $\frac{857285}{192}=4465.03\ge4460$), as the partition form says; that partition is not a completion of the node.

**What the examples show and do not show.**

- They show: the sentence "a bound for the pair-free completions holds for all completions" is false for a node with a half-placed direction, even with one such direction and no placed pair. No argument can close the gap in general. A tree with rule (F), which bounds the pair-free completions, therefore gives nothing for the other completions of such a node without a separate argument for that node.
- They do not show that the sentence fails at any particular class node of Theorems D, E, F. Whether it does is not known and is not needed: the chain never uses it there (Section 5).
- They do not touch the partition form (first sentence of S0; L1 of `solvers/README.md`), nor S0 (d) with its hypothesis, nor Lemma A.5 (d) of the paper, which states both properties.
- The example nodes are far below 4725 and are made for this purpose only.

### 2.3 Why it fails, and how the examples were found [proven; controlled numerically]

Let the block $X$ of $P$ hold both labels of $a$, and let $P^*$ be $P$ with $(a,1)$ alone moved into a new block. Let $A$ be the set of points covered by $(a,1)$, and for a keep pattern $e$ of the blocks other than $X$ let $c_e(x)$ be the number of kept labels of those blocks that cover $x$. Then, with $k$ the number of blocks of $P$,
$$2^{k+1}\,n\,\big(H(P^*)-H(P)\big)=\sum_e\Big(\big[\text{some maximiser of }c_e\text{ lies in }A\big]-\big[\text{every minimiser of }c_e\text{ lies in }A\big]\Big).$$
(Condition on $e$ as in the proof of S0; then use that every point is covered by exactly one label of each direction, so that the complementary pattern turns the maximisers of $c_e$ plus the rest of $X$ into the minimisers of $c_e$.) In the examples the one-label blocks hold labels $(b,0)$ with $b$ odd; each of them covers the point $1$, which is outside $A$, and none covers the point $0$, which is in $A$. For a pattern that keeps only such blocks, $1$ is a maximiser and $0$ a minimiser, and they are the only ones unless the kept directions take the value 1 at a common point with $x_0=0$; that is rare when there are many of them. `s0_formula.py` evaluates the right side directly: it equals the left side for the four nodes tested (level 3: $7$; level 4: $-6$; level 5: $-29275$; level 6, $N_6$: $-191$).

### 2.4 Small levels [computed, exhaustive]

`s0_small.cpp`: all nodes with exactly one unplaced label, all other labels placed, no placed pair. Level 2: 27 nodes; level 3: 10,515,147 nodes. In none is the completion with the pair larger than every pair-free completion (level 3: equal to the best pair-free completion in 1,728 nodes). So level 4 is the lowest level with a counterexample of this shape. With placed pairs allowed (`s0_small_b.cpp`, option `pairs`: all 27,644,437 partitions of the 13 other labels of level 3) there are 384 nodes in which the completion with the unplaced label in its partner's block is the strict maximum; they have a placed pair and are outside the wording of S0 in any case.

## 3. (b) What I verified earlier

`verification2/structure-theorem-check.md` (sha256 147eb33e33bfb780e4444e56a9f9cc4ec1edaf2d418836833889a827a9ca1c57), Section 1, verified Lemma S0 in **version 2** of the addenda (71,155 bytes, md5 6d05673833d9cb09ef850ec3d7342d82; sha256 of my copy 6cffc8202eb83a10…). My words there: "The consequence for nodes is correct: only free labels are moved, into new blocks, so a completion stays a completion; the placed labels must contain no pair (checked for the 384 nodes, Section 3)."

- [computed] The paragraph "Lemma S0" and its proof are identical, byte for byte, in my copies of versions 2, 3, 4, 5, 6 and in the text version 10 of the folder (caefa4d4…a9d6); so is the last paragraph of the proof of Proposition R3, and line 4 ("nodes with (N1) to (N3)") stands in every version.
- What I verified is therefore the present text, read with the notation of the addenda: a node is a node with (N1), every direction is fully placed or free, and "only free labels are moved" is then true for every pair of a completion. For such nodes the lemma and my verdict stand [proven, Section 2.1].
- What my report did not do: it did not say that (N1) is used, and it did not notice that the sentence, read alone, lacks it. For the 384 type-B nodes Section 3, step 1, records "no direction is half placed; no placed direction has both labels in one block". For the 128 twisted nodes Section 8 records "44 placed and 19 free directions, 3 or 4 blocks, no placed pair"; 44 + 19 = 63 means that no direction is half placed, but the report does not say it in words. `verification2/level7-w2-check.md`, Section 6, says "the placed labels contain no pair, so Lemma S0 extends the bounds to all completions", again without the second property. These are omissions of wording in my reports; the sources are frozen, so I change nothing now and name them here for the round of corrections. The counts of Section 4 below supply what was not written.

## 4. (c) Where a bound passes from pair-free completions to all completions

### 4.1 The four uses of the node form

| | place | nodes at which the node form is used | own count: half-placed directions / placed pairs |
|---|---|---|---|
| 1 | Proposition R3, addenda Section 4.3, line 289: "the tree of (ii) branches over the pair-free placements of a direction … Lemma S0 extends the bound to all completions" | the 96 type-B nodes of class (ii) (the tree is that of the representative; the others are images under $G_6$) | 0 / 0 on all 384 type-B nodes (`typeB_universal.txt`) and on the four representatives; 0 / 0 on every one of the 12,925 entries of the tree file |
| 2 | Proposition R4, addenda Section 4.7, line 418: "the trees cover the pair-free completions and Lemma S0 extends the bound to all" | the 16 twisted nodes with a tree (united, both tops even) | 0 / 0 on all 128 twisted nodes (`twisted_nodes.txt`); 0 / 0 on all 7,232 entries of the 128 files |
| 3 | Proposition R3$'$, `level7-w2.md` Section 5, line 83 | class (ii) again, at the threshold $\frac{47171}{10}$ | 0 / 0 on the four representatives of `reductions/level7-w2.zip` (lines 2 to 4 are the roots) |
| 4 | Proposition R4$'$, `level7-w2.md` Section 5, lines 85, 86 (stated for "every completion"; S0 is not named, the 16 trees need it) | the same 16 twisted nodes, at 4712 | 0 / 0 on the 128 nodes of `reductions/level7-w2.zip` |

All other nodes of these four propositions are closed by one certificate of Theorem 5 or by Theorem R, which bound all completions by their own proofs. The author's list (R3 class (ii), R4, R3$'$, R4$'$) is complete for the documents of the reductions agent as far as I searched (Section 4.4); of the 128 twisted nodes only 16 use the lemma.

The inner nodes of the trees do not matter for this: the lemma is applied once, at the root. (They also have the property: rule (F) places both labels of a free direction in two different blocks.)

### 4.2 Statements that inherit "pair-free or not"

Theorem W, Theorem S and the sentence after Corollary S3 (addenda lines 303, 336, 347), Theorem W2 (line 422), Theorem W2$_7$ and Proposition AV (`level7-w2.md`). They rest on places 1 to 4 and add no use of the lemma. Line 347 says it itself: "Corollary S3 needs it for pair-free $P$ only".

### 4.3 The partition form (no node; no hypothesis)

- Theorem R (addenda line 256) and Theorem P (`structure/plateau-exact.md`) apply $\max H_4=\frac{57}{160}$ to a residual partition $P'$ that need not be pair-free, also when $P$ is pair-free. This needs "the maximum over all partitions is the maximum over the pair-free ones", the partition form.
- The step $V_2\le\max_PH_D(P)=\max$ over pair-free $P$ at the top level (link B of the overview: "The reduction is applied once, at the top level"; row 8 of the table of Corollary S7).
- The crude bound $c_6=4760$ of `level7-w2.md` ($\max H_5\le\frac{17}{48}$ for all partitions).

These are true without any condition and are not affected.

### 4.4 Search for further places [computed: text search; then read]

I searched all `.md` files of `reductions/`, `structure/`, `designs/`, `solvers/`, `literature/` for "Lemma S0", "S0", "pair-free or not", "need not be pair-free", "every completion", "all completions", "for all completions", "all partitions", "half placed", "(N1)" (three searches: 31, 199 and about 70 lines) and read every hit in the documents of the chain. Besides 4.1 to 4.3:

- `structure/lift-lemma.md`, Section 5, line 90, and `structure/universal-nodes-UV.md`, line 10: "rules that hold for every completion … (rules (D), (F))", about the 19 class nodes of Theorems PP and UV. For rule (F) this is the node form. Own count: 0 / 0 on the 5 UV nodes and the 14 pair nodes, and on all 5,802 entries of the 16 tree files of `reductions/class-node-trees-4725.zip`. Inside the hypothesis. The chain does not use the stronger form: (T19) is a statement about pair-free completions (addenda Section 4.11, point (a)(iii); my statement (G), `universal-nodes-check.md` Sections 3.1 and 6).
- `structure/theorem-E.md` line 127, `structure/theorem-F.md` line 147, `designs/theoremE-trees.md` line 28: "ET, EQ, EE (FT, FQ, FE, FF) nodes: all completions" under "what has to be closed by trees". Own count: 0 / 0 on these 74 + 84 nodes. A tree gives the pair-free completions, which is what (T80) and the statements (G$_N$, $\theta$) say and what the chain uses; "all completions" follows from S0 (d) at these nodes and is not needed.
- `designs/ladder-runner-packet.md`, lines 111, 126, 128, 188: "$n_E=0$: bound for every completion", about the 1,304 roots of run K other than $N_A$, $N_B$. Own count: 0 / 0 on all 1,306 roots. True by S0 (d); what a tree shows directly is the bound for every pair-free completion, which is what my checker prints and what `verification2/ladder-trees-check.md` states. Not used by the chain.
- `designs/tests/structure-theorem-tests.md`, line 47: Lemma S0 for the 96 trees of class (ii): inside the hypothesis (place 1).
- `structure/universal-nodes-D.md`, paragraph "Use": Section 6 below.
- Rule (R) (`rule-R-record.md` line 56: "the node may have half-placed directions"), rule (P) (`rule-P-record.md` line 43), Theorem 5, Theorem O, Theorem P bound all completions by their own proofs and do not use the lemma. A direction with one placed label is never in the set $D$ of rule (R).
- `structure/theorem-R.md` (kind R; not in the chain of row 46) says of its statements (RX), (RY) that they are about pair-free completions only "and they are false without that word". Not checked again here.

## 5. (d) Trees and nodes with a half-placed direction

**Own count on the class nodes** (`node_scan.py`, `idx_compare.py`):

| nodes | number | with a half-placed direction | placed pairs |
|---|---|---|---|
| UV, PP | 5 + 14 | 0 | 0 |
| Theorem D: DT, QD, DD | 33 + 21 + 124 | all 178 (one direction: 65 nodes; two: 113 nodes) | 0 |
| Theorem E (80 nodes): ET, EQ, EE / ED | 74 / 6 | 0 / all 6 (one direction each) | 0 |
| Theorem F (96 nodes; also the 100): FT, FQ, FE, FF / FD | 84 / 12 | 0 / all 12 (one direction each) | 0 |

In every one of the 178 + 6 + 12 nodes the unplaced labels whose partner is placed are exactly the labels named `first_free`, `second_free` in the index line of the same number, and the home block named there is a block of the node different from the block of the partner (0 differences). The structure agent's statement to that effect is confirmed by my count.

**Roots of trees.** 0 half-placed directions and 0 placed pairs on: all 1,306 roots of run K (plateau 2, UV 5, pair 14, D children 1,013, E 104, F 84, FD children 84); the 1,013 D children at 4725 (`children.txt` of `reductions/kindD-closures.zip`); the 104 E roots at 4725; the 14 pair nodes of Proposition R7. So **no tree of the chain is rooted at a node with a half-placed direction**: the 196 class nodes that have one are replaced by their children under rule (L) (1,013 + 30 + 84 roots), which place the free label. My checker `treechk6` cannot accept anything else: rule (D) rejects a node with a direction of which exactly one label is placed (source line 76), and rule (F) accepts a branching direction only if both labels are unplaced (line 271).

**What is stated for the nodes with a half-placed direction, and to what it is applied.**

- (T178$_\tau$), addenda line 780: "for each of the 178 nodes $N$ and every pair-free completion $P$ of $N$ in which no free label of $N$ lies in its home block". Applied in Corollary S7, line 813, to $P'=\varphi^{-1}(P)$, "$P'$ is pair-free".
- (T80), `corollary-S8E.md` line 44: "every pair-free completion … and for an ED node every pair-free completion in which the label `second_free` does not lie in the block `second_free_home`". Applied in Corollaries S8E, S8E-b and Proposition R7 to pair-free $P$ (lines 58 to 65, 82 to 84, 127 to 138).
- (G$^L_N$, $\theta$), `corollary-S9.md` line 41: "every pair-free completion $P$ of $N$ in which no free label of $N$ lies in its home block and with $13440H_6(P)>\theta$ belongs to $\mathcal T_6$". Applied in Proposition S9a, step 4 (line 116: "$P'$ is pair-free"), and in Proposition S9a-F (`corollary-S9-F.md` line 26: "$P'$ is pair-free").
- Rule (L) (addenda line 784; my proof in `theorem-D-check.md`, Section 7): a pair-free completion with no free label at home is a completion of exactly one child. Pair-freeness is used here in the right direction: it excludes the block of the partner.
- Corollary S9 (`corollary-S9.md` lines 140 to 145) is about pair-free partitions of level 7; their restrictions are pair-free; Theorem W2$_7$ is applied to such a $P$.

So at the nodes with a half-placed direction the chain makes statements about pair-free completions only and applies them to pair-free partitions only. No bound is passed to the other completions of such a node anywhere I read.

## 6. The three points of the structure agent (passed on by the orchestrator)

1. *Rules (D), (F) "hold for every completion" in `lift-lemma.md`, Section 5, and `universal-nodes-UV.md`.* Right that this is a use of the node form for rule (F), outside the author's list. The 19 nodes have the hypothesis (own count, Section 4.4). The chain uses the trees of the 19 nodes for pair-free completions only.
2. *Paragraph "Use" of `universal-nodes-D.md`, Section 2.* Confirmed: **the chain uses (G$_D$) / Corollary S7 there, and nowhere the paragraph "Use".** The documents of the reductions agent cite `universal-nodes-D.md` for the definition of kind D (addenda line 763), for Theorem D in its sharper form (line 770) and as a source (overview line 220); no line cites the paragraph. Corollary S7 has (T178$_\tau$) as its hypothesis, and for row 46 Propositions S9a and S9a-F have (G$^L_N$, $\theta$). My report `theorem-D-check.md`, Section 6, set (G$_D$) in the place of that paragraph ("The statement that replaces (G)") with the hypothesis on pair-free completions with no free label at home. The paragraph is true as a conditional; its hypothesis, "closed by rules valid for every completion", is not what trees with rules (L), (F), (D), (R) give at a node with a free label, and by Section 2.2 no general lemma can turn the one into the other.
3. *No place known where a bound is passed from the pair-free completions of a node with a free label to all completions.* I found none either (Section 5).

## 7. The errata of `paper/source-errata.md` that touch this point

- **No. 1 (Lemma S0): confirmed, with one change.** "For a node with a half-placed direction the proof fails, and it is not known whether the statement holds" should read: the statement is false there (Section 2.2). The column "does anything depend on it" is right: places 1 to 4 of Section 4.1, all inside the hypothesis. (Precision: of the 128 twisted nodes only the 16 with a tree use the lemma.)
- **No. 18 (paragraph "Use"): confirmed** (Section 6, item 2).
- **No. 19 ("closing an ED (FD) node for all completions is also correct, only redundant"): confirmed.** The sentences are conditionals; no tree gives that hypothesis, and by Section 2.2 none can be expected to without a new argument.
- **No. 20 (rules (D), (F) at the 19 nodes): confirmed**, with my own count.
- **No. 24 (overview, link I, rule (L): "are exactly the completions of its children"): confirmed.** A completion of a child need not be pair-free; the direction used is "every such pair-free completion is a completion of exactly one child".
- Not on the list, same kind as no. 1: `reductions/proof-overview.md`, version 23, link G, line 155: "*Lemma S0.* … so a bound for the pair-free completions of a node holds for all completions". It leaves out both conditions (no placed pair; no half-placed direction).
- Not on the list, wording only: `designs/ladder-runner-packet.md`, lines 111, 126, 128, 188, "bound for every completion" (Section 4.4); and the two reports of mine named in Section 3.
- Remark A.6 of the paper (`aA-descent.tex`, lines 146 to 148) says that an application of (d) to a node with a half-placed direction "needs a separate argument". With Section 2.2 it can say more: (d) is false without the first property, so such an application would be wrong, not merely unproven. Lemma A.5 (d) itself is stated with both properties and its proof is complete as written (read for this report; the full check of stage 1 is a separate report).

## 8. The question on the source code of the tree checkers

- **Right as far as my reports go:** I have read the source code of no certificate-tree checker of another agent (`tree_check.py`, `tree_check_fast`, `tree_check_stream.py`, `tree_check_p` of the reductions agent; `treecheck2`, `treecheck2p` of the designs agent). My reports say so where the question arises: "not read or run" (`structure-theorem-check.md`, Section 6), "not run and not read as evidence" (`level7-w2-check.md`, Section 0), "their outputs were used as data" (`theorem-D-check.md`, Section 10). Where two checkers were compared, they were compared by their verdicts on the same streams.
- The one program of another agent that I read as code is `xtree_check.py` of the structure agent (`theorem-R-v2-check.md`, Section 6; `theorem-R-v4-check.md`, item 4 of the verdict). It is a cover check for Theorem R of kind R, not a checker of certificate trees, and it is not in the chain of row 46.
- I know of no report in which another agent read `treechk6.cpp`.
- **Where the source of `treechk6` is:** `treechk6.cpp`, sha256 10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c, 328 lines, the same file in `verification2/ladder-check-packet.zip`, `verification2/batch-driver-packet.zip`, `verification2/level7-plateau-check-code.zip` and `verification2/level7-trees-check-code.zip` (hash recomputed today on all four). This is the program that read the 1,306 trees of run K (`ladder-trees-check.md`).
- **The written statements its acceptance rules were written from** (they are quoted in the head of the source, lines 1 to 56): (D) and (F): `reductions/d6-light.md`, Section 4a.2, with Theorem 5 for (D); the statement certified and rule (F) as in `universal-nodes-check.md`, Section 3.1. (S): invariance of the certified statement under $G_6$, with the rule against circular references; my proof is in `theorem-D-check.md`, Section 7b. (R): `reductions/rule-R-record.md`, version 1, with Theorem R of the addenda, Section 4.2; soundness in `theorem-D-check.md`, Section 7b. (P): `reductions/rule-P-record.md`, version 1, Sections 2 and 3, with the statement of its Section 4 and Proposition P-leaf (verified in `theorem-P-C1-check.md`, Section 4); how the rule was implemented and tested: `level7-plateau-check.md`, Section 1. The statement printed at the end ("every pair-free completion $P$ of the root …") is lines 48 to 51 of the source.

## 9. Not checked

- The paper beyond lines 116 to 152 of `aA-descent.tex`. `checks/n1_nodes.py` of the paper and `halfplaced.py` of the structure agent were not run and not read; my counts are my own.
- The trees of Propositions R3$'$ and R4$'$ and the 1,306 trees of run K were not read again; for the question of this report only their roots matter, and those were counted.
- The level-5 engine: I did not go through its nodes. Its results (MAX), (CERT$'_f$) are statements about pair-free partitions of level 5 and the chain applies them to restrictions of pair-free partitions; I did not look for a use of the node form inside the engine's own documents beyond the search of Section 4.4 (no hit).
- `d6-light.md`, Sections 4a.3 and 4b (the shallow search): not in the chain of row 46; not re-read.
- The documents on kind R (`theorem-R.md`, `corollary-S9-R.md`): not in the chain of row 46.
- Whether the node form holds at the 196 class nodes with a free label: not decided, not needed.
- The identity of Section 2.3 is proven on paper by me and controlled on four nodes; nobody else has read it. The counterexamples do not depend on it.

## 10. Files (`verification2/S0-hypothesis-check.zip`)

`README.txt` (file format and how to evaluate a node from the definition); `design_A_4.txt`, `design_A_5.txt`, `design_B4_6.txt`, `design_B5_6.txt` (the four nodes; sha256 of `design_B4_6.txt` d38d3c614a3ecdbd8d19ca72a97a8d87d900d3363f03abcf70273df19ad12702, of `design_A_4.txt` cecbceb5abd1bb97243469a7b66fa9f6b8ae5200d510d3e1572419bf71694bd1), `design_A_3.txt`, `design_C4_6.txt`, `design_C5_6.txt` (three nodes of the same construction that are **not** counterexamples: smaller at level 3, equal in the two others), `s0_design.py` (writes the node files); `s0_node1.cpp`, `s0_direct.py`, `s0_third.py` with their logs (`design_*.log`, `design_*.direct.log`, `s0_third.log`); `s0_formula.py`, `s0_formula.log`; `s0_small.cpp`, `s0_small_b.cpp` with logs (levels 2 and 3); `node_scan.py`, `node_scan.log` (half-placed directions and placed pairs on all node files named above); `idx_compare.py`, `idx_compare.log`; `SHA256SUMS`.
