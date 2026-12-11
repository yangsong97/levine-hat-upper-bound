# Where a bound passes from pair-free completions to all completions: the table for Lemma S0

Owner: reductions agent. State: 20:17 UTC, 2026-12-10, by the machine clock of the reductions agent. Published with the stages of `paper/`. **Version 3**. The one change against version 2 (of 18 November 2026), made for stage 8 of the paper: in Section 3, in the row of Claim C2, "the search of the earlier repository" stands where version 2 had "the outside search". The two changes of version 2 against version 1 are marked in Sections 3 and 6 (one row corrected, three sentences added), both from Verifier 2's check of stage 2. The paper has the short form of this table in Section 9 (Table "Where a bound passes from pair-free completions or partitions to all of them").

Sources of this page: `verification2/S0-hypothesis-check.md` (sha256 da3dfb30eef1d97012ac32c67efae245a225e6f804f6cd204a240038a8faa0b6; zip 29d22421d8860f77a7b0111b2f674bd8cf392626a4307508f9f6e2946bc2dd49), Sections 2, 4, 5; the lists that the readers of the appendices of the paper made for this point (`paper/reviews/aX-review.md`, "point 7"; the readers are sub-agents of the reductions agent); my own count on the node files (`paper/checks/n1_nodes.py`, `n1_nodes.log`); my own evaluation of the counterexamples (`paper/checks/s0_examples.py`, `s0_examples.log`). Labels: [proven], [computed], [read].

Words: a direction is *half placed* in a node if exactly one of its two labels is placed; a *pair* is a direction whose two labels lie in one block.

## 1. The statement and its hypothesis

- **Partition form** (Lemma S0, first sentence; L1 of the solvers agent; Lemma A.5 (a), (b) of the paper) [proven]: moving both labels of a pair into two new blocks does not lower $H_d$; so the maximum of $H_d$ over all partitions is attained by a pair-free partition. No hypothesis.
- **Node form** (Lemma S0, second sentence; Lemma A.5 (d) of the paper) [proven with both hypotheses]: if the node has no half-placed direction and no block with both labels of a direction, a bound for its pair-free completions holds for all its completions.
- **Without "no half-placed direction" the node form is false** [computed, exact; Verifier 2, the orchestrator (levels 4, 6) and I (levels 4, 5, 6) with separately written programs, equal values]:

| node (Verifier 2's report, Section 2.2) | completion with the unplaced label in the block of its partner | largest pair-free completion |
|---|---|---|
| level 4, 9 blocks | $\frac{18137}{4}=4534.25$ | $\frac{36253}{8}=4531.625$ |
| level 5, 17 blocks | $\frac{71659035}{15872}=4514.8082$ | $\frac{286397895}{63488}=4511.0556$ |
| level 6, 10 blocks | $4460$ | $\frac{71255}{16}=4453.4375$ |
| level 6, 18 blocks | $\frac{13540}{3}=4513.3333$ | $\frac{27655205}{6144}=4501.1727$ |

(values of $13440H_d$). By the report the proof of the node form also goes through if the placed label of a half-placed direction is alone in its block, and nothing more.

## 2. The four places where the node form is used

In the paper all four are in Appendix E and cite Lemma A.5 (d) through the lemma "pair-free completions suffice" of that appendix. All other nodes of these four propositions are closed by Theorem R or by one certificate of Theorem 5, which bound all completions by their own proofs.

| no. | place in the paper | place in the source | nodes at which the node form is used | node file (sha256 of the member) | archive (sha256) |
|---|---|---|---|---|---|
| 1 | Proposition R3 (a), class (ii), at 4725 | `reductions/d6-shallow-addenda.md`, Section 4.3 (line 289) | one node, the representative $N^{\mathrm{(ii)}}$ of class (ii); the other 95 nodes of the class and the other configurations are images under $G_6$ | line 2 of `typeB_orbit_reps.txt` (b702de36484c7a6b241ae9c65db15e3d08f42a8491d3a95390524df2821e805f); root of `typeB_split_tree_4725.txt` (3f57c640d73168f554015239adaa391154e34bb18f0e412cc94135c644e707cd) | `reductions/d6-code-logs.zip` (f13e2cfe767d309350f5d2dc29f7e3297f5164b06fa199a0f0060881bc72ca29); `reductions/typeB-split-tree-4725.zip` (c42e8df3c1e776dd4e0d69850f8ecc20b50b96ade0b450cb5b5cbd39d343a659) |
| 2 | Proposition R4, at 4725 | the same file, Section 4.7 (line 418) | the 16 united twisted nodes with two even tops, at the reference configuration (the other 112 twisted nodes have one certificate each) | lines 37, 39, 41, 43, 53, 55, 57, 59, 69, 71, 73, 75, 85, 87, 89, 91 of `twisted_nodes.txt` (798a0e24691c48f902f831a7be52de7081c9f145f39067683ac75872494e023f); trees `node_036.txt` to `node_090.txt` (file number = line number minus 1) | `reductions/d6-code-logs.zip`; `reductions/twisted-nodes-4725.zip` (d50b13bb683cbeb3bd3ed5788974ea1308a74795ff120a7fe43b35ce784a5e64) |
| 3 | Proposition R3$'$, at $\frac{47171}{10}$ | `reductions/level7-w2.md`, Section 5 (line 83) | the node of no. 1 | `level6/typeB_orbit_reps.txt`, byte-identical to the file of no. 1; the tree was checked as it was produced and is not stored | `reductions/level7-w2.zip` (5501fb307533886256d7f79bff9a9d1b16cba7670cb762bbe45e520639c9eea3) |
| 4 | Proposition R4$'$, at 4712 | the same file, Section 5 (lines 85, 86; Lemma S0 is not named there, the 16 trees need it) | the 16 nodes of no. 2 | `level6/twisted_nodes.txt`, byte-identical to the file of no. 2; trees not stored | `reductions/level7-w2.zip` |

**The two hypotheses at these nodes** [computed]: 0 half-placed directions and 0 pairs on all 4 + 384 type-B nodes, all 128 twisted nodes, every one of the 12,925 entries of the tree of no. 1 and of the 7,232 entries of the 128 files of no. 2, and the node files of `reductions/level7-w2.zip`. Counted by: Verifier 2 (`node_scan.py`; its Section 4.1); the structure agent (`halfplaced.py` in `structure/paper-kinds-test.zip`); me (`paper/checks/n1_nodes.log`, Section 7 below); the reader of Appendix E (`reviews/aE/check1.py`, `check4.py`). In the paper the reason is also given in words after the definitions of the nodes (Appendix E).

## 3. Places where the partition form is used (no hypothesis needed)

| place in the paper | what passes |
|---|---|
| Section 3; proof of the descent theorem and Lemma L7 (Appendix A) | $V_2\le\max_PH_D(P)$, and the maximum is attained by a pair-free partition of the top level; restrictions of pair-free partitions are pair-free |
| Claim C1 / Computation $\max H_4$ (Appendix B) | the first program treats all partitions (no passage); the second program treats pair-free partitions, and part (b) gives the others |
| Claim C2 / Computation $\max H_5$ (Appendices B, C) | the search of the earlier repository does not use pair-freeness (no passage); the two engines of the project treat pair-free partitions, and part (b) gives the others |
| Theorem R (plane bound), Theorem P | no passage: they apply Claim C1, in its form for all partitions, to a residual partition of level 4, which need not be pair-free even if $P$ is |
| Theorem R$_7$ (the plane bound of level 7; Appendix I) | no passage: it applies Claim C2 ($\max H_5\le\frac{17}{48}$), in its form for all partitions, to its residual partition, which is the partition of the 62 sub-labels of a plane, of **level 5**; it need not be pair-free even if $P$ is, because one of its blocks unites the sub-labels of three blocks of $P$. **This is the place where the chain needs Claim C2 for partitions of level 5 that are not pair-free.** Claim C2 is stated for all partitions; its evidence for all partitions is the row "Claim C2" above |
| Theorem W2$_7$, the crude bound (Lemma I.4) | no passage: Claim C2; here the restrictions of level 5 are pair-free whenever $P$ is, so the form for all partitions is needed only because Theorem W2$_7$ is stated for all partitions |

*Corrected in version 2 of this table.* Version 1 had one row "Theorem R, Theorem R$_7$, Theorem P: they apply Claim C1 to a residual partition of level 4". For Theorem R$_7$ that was wrong: its residual partition is of level 5, and the claim applied is C2. Found by Verifier 2 (`verification2/paper-stage2-check.md`, sha256 5f08fda3e7db1a92317bc47f72fa5ffbb977aa5af9ae9d878e30287f2c7a4a55, Section 4 and finding 6). Appendix I of the paper had it right (paragraph "The input $\max H_5\le\frac{17}{48}$"); the last row of the short table in Section 9 of the paper had the same error and is corrected with stage 4. The same report notes that its author's own report `verification2/S0-hypothesis-check.md`, Section 4.3, has the omission (it names the crude bound and not Theorem R$_7$); that is entry no. 38 of `paper/source-errata.md`.

## 4. Tree statements about pair-free completions that are used without any passage

| statement | roots | half-placed directions / pairs at the roots [computed] | to what it is applied, and why no passage is needed |
|---|---|---|---|
| (T19) at 4725: the 5 UV and 14 pair class nodes; (T14) at $\frac{3515297}{744}$ | 19; 14 | 0 / 0 | statements about pair-free completions; applied to pair-free partitions of level 6 (Appendix H) |
| (T178) at 4725, through the 1,013 children under rule (L) | 1,013 children of the 178 class nodes of Theorem D | children 0 / 0; the 178 nodes: 65 with one half-placed direction, 113 with two, exactly the directions of the free labels | rule (L): a pair-free completion of a class node with no free label in its home block is a completion of exactly one child. The statement is about these completions only and is applied to pair-free partitions. The node form is NOT available at the 178 nodes |
| (T80) at 4725: 74 class nodes of Theorem E without free label and the 30 children of the 6 ED nodes | 104 | roots 0 / 0; the 6 ED nodes have one half-placed direction each | as for (T178) |
| the 1,306 trees at the five thresholds of run K (Claim C12) | 2 plateau nodes, 5 UV, 14 pair, 1,013 D children, 104 E roots, 84 F nodes, 84 FD children | 0 / 0 on all 1,306; the 12 FD nodes have one half-placed direction each | the statements $(\mathrm G_N,\theta)$, $(\mathrm G^L_N,\theta)$ of the paper are about pair-free completions (with no free label in its home block); Propositions S9a and S9a-F apply them to a pair-free partition |

In the 178 + 6 + 12 = 196 class nodes with a half-placed direction the unplaced labels with a placed partner are exactly the free labels of the index files, and the home block is a block of the node different from the block of the partner (Verifier 2, `idx_compare.py`: 0 differences). No tree of the chain is rooted at a node with a half-placed direction. A tree for such a node could never be read as a bound for all its completions without a separate argument (Section 1).

What the readers of the appendices of the paper found for this point: Appendix D: no passage; Appendix E: the four places of Section 2 and no other; Appendix F1: no passage, and no sentence that says or uses that something holds for every completion of one of the 178 nodes; Appendix F2: no passage; Appendix G: no passage, only Theorem 5 / rule (D) needs "no half-placed direction" and the check of rule (D) enforces it, rules (F), (R), (P), (S) are valid at nodes with half-placed directions; Appendix I: uses the four places through Appendix E; Appendix B: only the partition form (Section 3); Appendix H: no passage: every statement about a partition of level 6 has pair-free as a hypothesis, every tree, threshold or class-node statement is applied to a partition already shown pair-free (17 places listed by the reader), and for every node with a free label the proof states that the free label is outside its home block; the three statements for all completions that it quotes from Appendix E (Theorem W2, Propositions R3$'$, R4$'$) are applied to pair-free partitions only, so that Appendix H would stand unchanged if they were stated for pair-free completions. Appendix C: one passage, for $H_5$ only, by part (b) of the lemma (the partition form; the threshold run at 4760 behind Claim C2), and it is correct; no statement for pair-free completions is applied to a partition that need not be pair-free; the search has "no half-placed direction" and "no block with both labels of a direction" as standing properties of its nodes, the reader found their proof incomplete for the nodes of one step of the search and gave the missing argument, which is now in the appendix. After their revision Appendices B, F1 and H each have a paragraph that says that no passage from pair-free completions to all completions is made (Appendix B: "No passage to all completions"; Appendix F1: "Half placed directions"; Appendix H: the remark "How a tree statement is to be read").

## 5. Statements "pair-free or not" that are true and not needed for the listed bound

Propositions R3, R4, R3$'$, R4$'$ and Theorems W, S, W2, W2$_7$ are stated for all completions or all partitions. That is true, by the four places of Section 2. For the listed bound it is not needed: in the chain every tree statement and every pair theorem is applied to a pair-free partition (Verifier 2's report, verdict item 7 and Section 4.2).

## 6. Sentences of internal documents that say "every completion" where a tree gives pair-free completions

These are entries of `paper/source-errata.md`: no. 1 (Lemma S0), no. 18 (paragraph "Use" of `structure/universal-nodes-D.md`; the chain uses Verifier 2's statement for the 178 nodes and Corollary S7 instead), no. 19 ("only redundant", ED and FD nodes), no. 20 (rules (D), (F) at the 19 nodes; inside the hypothesis), no. 24 (rule (L) in the overview), no. 26 (overview, link G), no. 27 (`designs/ladder-runner-packet.md`), no. 28 (wording omissions in two reports of Verifier 2). None of them is used by the chain in the wider form.

**Added in version 2** (missing in version 1; found by Verifier 2, `verification2/paper-stage2-check.md`, Section 4 and finding 7). Three sentences of the sources, under "what has to be closed by trees", say "all completions" at nodes where the node form applies. They are not errata, because they are true there, and they are listed here so that the list is complete:
- `structure/theorem-E.md` (43159eb95e19acf0871e89557c1bbfc3b3b0a495140fcb6184ed8465c139e144), line 127: "ET, EQ, EE nodes: all completions. The unplaced labels are free without restriction, including unplaced sub-labels of the E member(s)."
- `structure/theorem-F.md` (565f737d399067ef994a299e5fc829d3a1097e7dda376d1f63bf14d8cc683acf), line 147: "FT, FQ, FE, FF nodes: all completions. The unplaced labels are free without restriction."
- `designs/theoremE-trees.md` (c79c1b56f39a9016740eaf1131184d6a2209b93ae212ec027eb2d6bd366acc58), line 28: "ET (1 node), EQ (13), EE (60): the class node itself, all completions."

By Verifier 2's count these 74 + 84 nodes have 0 half-placed directions and 0 pairs, so the node form gives all completions from the pair-free ones; the chain does not use the sentences (its report `S0-hypothesis-check.md`, Section 4.4): the trees at these nodes are applied to pair-free partitions only. Erratum no. 19 is about the next line of the two structure files (the ED and FD nodes).

## 7. My count on the node files

`paper/checks/n1_nodes.py`; block strings as in the paper (one character per label, a dot for an unplaced label).

| file | nodes | with a half-placed direction | half-placed directions | with a pair | sha256 of the file |
|---|---|---|---|---|---|
| `reductions/level7-w2.zip:level7-w2/level6/typeB_orbit_reps.txt` | 4 | 0 | 0 | 0 | b702de36484c7a6b241ae9c65db15e3d08f42a8491d3a95390524df2821e805f |
| `reductions/level7-w2.zip:level7-w2/level6/twisted_nodes.txt` | 128 | 0 | 0 | 0 | 798a0e24691c48f902f831a7be52de7081c9f145f39067683ac75872494e023f |
| `reductions/d6-code-logs.zip:typeB_universal.txt` | 384 | 0 | 0 | 0 | 90994e9652eb6bbc2a3f4091932c19f0f21bff438c7898562303f3f4c6da57df |
| `reductions/d6-code-logs.zip:typeB_orbit_reps.txt` | 4 | 0 | 0 | 0 | b702de36484c7a6b241ae9c65db15e3d08f42a8491d3a95390524df2821e805f |
| `reductions/typeB-split-tree-4725.zip:typeB_split_tree_4725.txt` | 12,925 | 0 | 0 | 0 | 3f57c640d73168f554015239adaa391154e34bb18f0e412cc94135c644e707cd |
| `reductions/twisted-nodes-4725.zip:*node_*.txt (128 members; hash of the member hashes)` | 7,232 | 0 | 0 | 0 | d73fb1eabb0ab0dcdc9ed68f0875de7674ab75fd39487efc85f32031a702a901 |
| `reductions/level7-plateau-own.zip:level7-plateau-own/nodes/NA.node` | 1 | 0 | 0 | 0 | 98cac2d5a5be1ed3f41862a7253578ccefc7d7528a5baa3069adc70064807023 |
| `reductions/level7-plateau-own.zip:level7-plateau-own/nodes/NB.node` | 1 | 0 | 0 | 0 | 2a9ed449536d38001b7399699d7c8f9f7f164bccb7c11538bed7a4554e194427 |
| `structure/universal-nodes-UV.zip:universal-nodes-UV/uv_classes.nodes.txt` | 5 | 0 | 0 | 0 | cf1831dd05fb0831405ef788f4ff0eed952d299e35d6e56be6fb0a6f98293dad |
| `structure/pair-classes.zip:pair-classes/pair_classes.nodes.txt` | 14 | 0 | 0 | 0 | d04d6aaaf98f36d687dc35cc6f84196d087961aee6752c900b98a74a153e55b2 |
| `structure/universal-nodes-D.zip:universal-nodes-D/d_top_classes.nodes.txt` | 33 | 33 | 33 | 0 | 979b09cb04a2d2b4194d6f8d895f60ad2394b59e23b8cc31798a80cb855056b2 |
| `structure/universal-nodes-D.zip:universal-nodes-D/bstar_d_classes.nodes.txt` | 21 | 21 | 21 | 0 | 2c6ae458ad872a35b207a86495733bcca8c02a00d463011d14f894f49244f876 |
| `structure/universal-nodes-D.zip:universal-nodes-D/d_d_classes.nodes.txt` | 124 | 124 | 237 | 0 | 78e911acc7e29c61e97a2169cdadf9c3f3242cf098b98e4abd22b20b58646b21 |
| `structure/theorem-E-nodes.zip:e_class_nodes_80.nodes.txt` | 80 | 6 | 6 | 0 | 857968a7f30f7e9fcafcd6a77542d062fae90e4430de0b3a3e5300287a12d820 |
| `structure/theorem-F-nodes.zip:f_class_nodes_96.nodes.txt` | 96 | 12 | 12 | 0 | 62039191aab6b7a60baeaba25b532035459fc15b72500212236aac9954bc7b45 |
| `structure/theorem-F-nodes.zip:f_class_nodes_100.nodes.txt` | 100 | 12 | 12 | 0 | ef4a0822045389fb3a555aaffa3cac5b4be3d61eefac59e521491be9be727538 |
| `verification2/ladder-check-packet.zip:ladder-check-packet/roots1306.txt` | 1,306 | 0 | 0 | 0 | be41b1c161be2b35f0f06ce2579d5bb04768cb0d389185acbc7a0c708d250bce |
| `designs/tests/ladder-runner-packet.zip:ladder-runner-packet/roots/root_strings.txt` | 1,306 | 0 | 0 | 0 | e508a5440f138952a6074104ff1eeeb6eac45dbd23455725a97163fa28a10e64 |

Total: nodes 23764, with a half-placed direction 208, half-placed directions 321, with both labels of a direction in one block 0.

Archives: `structure/universal-nodes-UV.zip` 99c87f6dc94fca18a964eed99b8e8fa86e4db891b96942e1249639affbf18880; `structure/pair-classes.zip` a59fdc2496be31a2986d2458ae2f7dbba750ae2fd7838aabcd3b634236c6697e; `structure/universal-nodes-D.zip` 09e2e3b22abfeee26d2686bf0aed74ef561426e72aaa2d20b1be52cf24d8be33; `structure/theorem-E-nodes.zip` d77676025c1a671d3e0a256ba03f0260f6f46f74f5c2986757cdfdf107af6289; `structure/theorem-F-nodes.zip` 5d1ed0379bb1cc4c685f1f8877a505206fb05fc7b571ba2c8727d4ee1e6adbf9; `verification2/ladder-check-packet.zip` 7f57948ae8a30c12b031233afeadfffce6a61757e54e75255e1f25447fe6e0d9; `designs/tests/ladder-runner-packet.zip` 5172413c21dde53d5b7237738092699470f7beaf41db1e16d87c04b51207381c; `reductions/level7-plateau-own.zip` bc5b176066cf96e7cce1426290b5fbfb6b5fc5c1aecbb706c43d804e25e8ed97.

Not counted by me: the trees of Propositions R3$'$, R4$'$ and the 1,306 trees (not stored); for the question of this page only their roots matter. Inner nodes of a tree with rule (F) keep both properties, because rule (F) places both labels of a free direction in two different blocks [proven in Appendix G].
