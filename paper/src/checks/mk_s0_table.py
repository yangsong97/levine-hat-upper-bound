import hashlib,sys,os
S=__import__('os').environ['HATS_FOLDER']
def sha(p): return hashlib.sha256(open(S+p,'rb').read()).hexdigest()
z={k:sha(k) for k in ['reductions/d6-code-logs.zip','reductions/typeB-split-tree-4725.zip','reductions/twisted-nodes-4725.zip','reductions/level7-w2.zip','verification2/S0-hypothesis-check.md','verification2/S0-hypothesis-check.zip','structure/universal-nodes-UV.zip','structure/pair-classes.zip','structure/universal-nodes-D.zip','structure/theorem-E-nodes.zip','structure/theorem-F-nodes.zip','verification2/ladder-check-packet.zip','designs/tests/ladder-runner-packet.zip','reductions/kindD-closures.zip','reductions/level7-plateau-own.zip','structure/paper-kinds-test.zip']}
log=open('/home/factory-user/work/hats/paper/checks/n1_nodes.log').read().rstrip('\n').split('\n')
rows=[]
for l in log[1:-1]:
    w=l.rsplit(None,5)
    rows.append((w[0].strip(),w[1],w[2],w[3],w[4],w[5]))
T=sys.argv[1]
import datetime
D=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
o=[]
o.append(f"""# Where a bound passes from pair-free completions to all completions: the table for Lemma S0

Owner: reductions agent. State: {T} UTC, {D}, by the machine clock of the reductions agent. Published with the stages of `paper/`. **Version 3**. The one change against version 2 (of 18 November 2026), made for stage 8 of the paper: in Section 3, in the row of Claim C2, "the search of the earlier repository" stands where version 2 had "the outside search". The two changes of version 2 against version 1 are marked in Sections 3 and 6 (one row corrected, three sentences added), both from Verifier 2's check of stage 2. The paper has the short form of this table in Section 9 (Table "Where a bound passes from pair-free completions or partitions to all of them").

Sources of this page: `verification2/S0-hypothesis-check.md` (sha256 {z['verification2/S0-hypothesis-check.md']}; zip {z['verification2/S0-hypothesis-check.zip']}), Sections 2, 4, 5; the lists that the readers of the appendices of the paper made for this point (`paper/reviews/aX-review.md`, "point 7"; the readers are sub-agents of the reductions agent); my own count on the node files (`paper/checks/n1_nodes.py`, `n1_nodes.log`); my own evaluation of the counterexamples (`paper/checks/s0_examples.py`, `s0_examples.log`). Labels: [proven], [computed], [read].

Words: a direction is *half placed* in a node if exactly one of its two labels is placed; a *pair* is a direction whose two labels lie in one block.

## 1. The statement and its hypothesis

- **Partition form** (Lemma S0, first sentence; L1 of the solvers agent; Lemma A.5 (a), (b) of the paper) [proven]: moving both labels of a pair into two new blocks does not lower $H_d$; so the maximum of $H_d$ over all partitions is attained by a pair-free partition. No hypothesis.
- **Node form** (Lemma S0, second sentence; Lemma A.5 (d) of the paper) [proven with both hypotheses]: if the node has no half-placed direction and no block with both labels of a direction, a bound for its pair-free completions holds for all its completions.
- **Without "no half-placed direction" the node form is false** [computed, exact; Verifier 2, the orchestrator (levels 4, 6) and I (levels 4, 5, 6) with separately written programs, equal values]:

| node (Verifier 2's report, Section 2.2) | completion with the unplaced label in the block of its partner | largest pair-free completion |
|---|---|---|
| level 4, 9 blocks | $\\frac{{18137}}{{4}}=4534.25$ | $\\frac{{36253}}{{8}}=4531.625$ |
| level 5, 17 blocks | $\\frac{{71659035}}{{15872}}=4514.8082$ | $\\frac{{286397895}}{{63488}}=4511.0556$ |
| level 6, 10 blocks | $4460$ | $\\frac{{71255}}{{16}}=4453.4375$ |
| level 6, 18 blocks | $\\frac{{13540}}{{3}}=4513.3333$ | $\\frac{{27655205}}{{6144}}=4501.1727$ |

(values of $13440H_d$). By the report the proof of the node form also goes through if the placed label of a half-placed direction is alone in its block, and nothing more.

## 2. The four places where the node form is used

In the paper all four are in Appendix E and cite Lemma A.5 (d) through the lemma "pair-free completions suffice" of that appendix. All other nodes of these four propositions are closed by Theorem R or by one certificate of Theorem 5, which bound all completions by their own proofs.

| no. | place in the paper | place in the source | nodes at which the node form is used | node file (sha256 of the member) | archive (sha256) |
|---|---|---|---|---|---|
| 1 | Proposition R3 (a), class (ii), at 4725 | `reductions/d6-shallow-addenda.md`, Section 4.3 (line 289) | one node, the representative $N^{{\\mathrm{{(ii)}}}}$ of class (ii); the other 95 nodes of the class and the other configurations are images under $G_6$ | line 2 of `typeB_orbit_reps.txt` (b702de36484c7a6b241ae9c65db15e3d08f42a8491d3a95390524df2821e805f); root of `typeB_split_tree_4725.txt` (3f57c640d73168f554015239adaa391154e34bb18f0e412cc94135c644e707cd) | `reductions/d6-code-logs.zip` ({z['reductions/d6-code-logs.zip']}); `reductions/typeB-split-tree-4725.zip` ({z['reductions/typeB-split-tree-4725.zip']}) |
| 2 | Proposition R4, at 4725 | the same file, Section 4.7 (line 418) | the 16 united twisted nodes with two even tops, at the reference configuration (the other 112 twisted nodes have one certificate each) | lines 37, 39, 41, 43, 53, 55, 57, 59, 69, 71, 73, 75, 85, 87, 89, 91 of `twisted_nodes.txt` (798a0e24691c48f902f831a7be52de7081c9f145f39067683ac75872494e023f); trees `node_036.txt` to `node_090.txt` (file number = line number minus 1) | `reductions/d6-code-logs.zip`; `reductions/twisted-nodes-4725.zip` ({z['reductions/twisted-nodes-4725.zip']}) |
| 3 | Proposition R3$'$, at $\\frac{{47171}}{{10}}$ | `reductions/level7-w2.md`, Section 5 (line 83) | the node of no. 1 | `level6/typeB_orbit_reps.txt`, byte-identical to the file of no. 1; the tree was checked as it was produced and is not stored | `reductions/level7-w2.zip` ({z['reductions/level7-w2.zip']}) |
| 4 | Proposition R4$'$, at 4712 | the same file, Section 5 (lines 85, 86; Lemma S0 is not named there, the 16 trees need it) | the 16 nodes of no. 2 | `level6/twisted_nodes.txt`, byte-identical to the file of no. 2; trees not stored | `reductions/level7-w2.zip` |

**The two hypotheses at these nodes** [computed]: 0 half-placed directions and 0 pairs on all 4 + 384 type-B nodes, all 128 twisted nodes, every one of the 12,925 entries of the tree of no. 1 and of the 7,232 entries of the 128 files of no. 2, and the node files of `reductions/level7-w2.zip`. Counted by: Verifier 2 (`node_scan.py`; its Section 4.1); the structure agent (`halfplaced.py` in `structure/paper-kinds-test.zip`); me (`paper/checks/n1_nodes.log`, Section 7 below); the reader of Appendix E (`reviews/aE/check1.py`, `check4.py`). In the paper the reason is also given in words after the definitions of the nodes (Appendix E).

## 3. Places where the partition form is used (no hypothesis needed)

| place in the paper | what passes |
|---|---|
| Section 3; proof of the descent theorem and Lemma L7 (Appendix A) | $V_2\\le\\max_PH_D(P)$, and the maximum is attained by a pair-free partition of the top level; restrictions of pair-free partitions are pair-free |
| Claim C1 / Computation $\\max H_4$ (Appendix B) | the first program treats all partitions (no passage); the second program treats pair-free partitions, and part (b) gives the others |
| Claim C2 / Computation $\\max H_5$ (Appendices B, C) | the search of the earlier repository does not use pair-freeness (no passage); the two engines of the project treat pair-free partitions, and part (b) gives the others |
| Theorem R (plane bound), Theorem P | no passage: they apply Claim C1, in its form for all partitions, to a residual partition of level 4, which need not be pair-free even if $P$ is |
| Theorem R$_7$ (the plane bound of level 7; Appendix I) | no passage: it applies Claim C2 ($\\max H_5\\le\\frac{{17}}{{48}}$), in its form for all partitions, to its residual partition, which is the partition of the 62 sub-labels of a plane, of **level 5**; it need not be pair-free even if $P$ is, because one of its blocks unites the sub-labels of three blocks of $P$. **This is the place where the chain needs Claim C2 for partitions of level 5 that are not pair-free.** Claim C2 is stated for all partitions; its evidence for all partitions is the row "Claim C2" above |
| Theorem W2$_7$, the crude bound (Lemma I.4) | no passage: Claim C2; here the restrictions of level 5 are pair-free whenever $P$ is, so the form for all partitions is needed only because Theorem W2$_7$ is stated for all partitions |

*Corrected in version 2 of this table.* Version 1 had one row "Theorem R, Theorem R$_7$, Theorem P: they apply Claim C1 to a residual partition of level 4". For Theorem R$_7$ that was wrong: its residual partition is of level 5, and the claim applied is C2. Found by Verifier 2 (`verification2/paper-stage2-check.md`, sha256 5f08fda3e7db1a92317bc47f72fa5ffbb977aa5af9ae9d878e30287f2c7a4a55, Section 4 and finding 6). Appendix I of the paper had it right (paragraph "The input $\\max H_5\\le\\frac{{17}}{{48}}$"); the last row of the short table in Section 9 of the paper had the same error and is corrected with stage 4. The same report notes that its author's own report `verification2/S0-hypothesis-check.md`, Section 4.3, has the omission (it names the crude bound and not Theorem R$_7$); that is entry no. 38 of `paper/source-errata.md`.

## 4. Tree statements about pair-free completions that are used without any passage

| statement | roots | half-placed directions / pairs at the roots [computed] | to what it is applied, and why no passage is needed |
|---|---|---|---|
| (T19) at 4725: the 5 UV and 14 pair class nodes; (T14) at $\\frac{{3515297}}{{744}}$ | 19; 14 | 0 / 0 | statements about pair-free completions; applied to pair-free partitions of level 6 (Appendix H) |
| (T178) at 4725, through the 1,013 children under rule (L) | 1,013 children of the 178 class nodes of Theorem D | children 0 / 0; the 178 nodes: 65 with one half-placed direction, 113 with two, exactly the directions of the free labels | rule (L): a pair-free completion of a class node with no free label in its home block is a completion of exactly one child. The statement is about these completions only and is applied to pair-free partitions. The node form is NOT available at the 178 nodes |
| (T80) at 4725: 74 class nodes of Theorem E without free label and the 30 children of the 6 ED nodes | 104 | roots 0 / 0; the 6 ED nodes have one half-placed direction each | as for (T178) |
| the 1,306 trees at the five thresholds of run K (Claim C12) | 2 plateau nodes, 5 UV, 14 pair, 1,013 D children, 104 E roots, 84 F nodes, 84 FD children | 0 / 0 on all 1,306; the 12 FD nodes have one half-placed direction each | the statements $(\\mathrm G_N,\\theta)$, $(\\mathrm G^L_N,\\theta)$ of the paper are about pair-free completions (with no free label in its home block); Propositions S9a and S9a-F apply them to a pair-free partition |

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
|---|---|---|---|---|---|""")
for r in rows:
    o.append('| `%s` | %s | %s | %s | %s | %s |'%(r[0].replace('|','/'),'{:,}'.format(int(r[1])),r[2],r[3],r[4],r[5]))
o.append('')
o.append(log[-1].replace('TOTAL','Total:')+'.')
o.append('')
o.append("Archives: "+'; '.join('`%s` %s'%(k,z[k]) for k in ['structure/universal-nodes-UV.zip','structure/pair-classes.zip','structure/universal-nodes-D.zip','structure/theorem-E-nodes.zip','structure/theorem-F-nodes.zip','verification2/ladder-check-packet.zip','designs/tests/ladder-runner-packet.zip','reductions/level7-plateau-own.zip'])+'.')
o.append('')
o.append("Not counted by me: the trees of Propositions R3$'$, R4$'$ and the 1,306 trees (not stored); for the question of this page only their roots matter. Inner nodes of a tree with rule (F) keep both properties, because rule (F) places both labels of a free direction in two different blocks [proven in Appendix G].")
open('/home/factory-user/work/hats/paper/s0-table.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
print(len('\n'.join(o).encode()),'bytes;',len(rows),'rows')
