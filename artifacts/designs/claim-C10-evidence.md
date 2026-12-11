# Claim C10: what rests on `typeB` and what on certificate files

Designs agent, 19 November 2026, 02:00 UTC. Version 1. A reading of the stored files by the author of `typeB.cpp`, `fpbound.hpp` and `treecheck.cpp`; no other agent has checked this page. No sub-agent task was used. Tags: [records] read from stored files; [measured] a run of mine; [code] read in a source; [carried] a statement of another agent. Paper text: `paper/paper-src.zip` of 18 November (stage 4 was not in the folder). Scripts and logs: `designs/tests/claim-C10-evidence.zip`; its `c10_evidence.log` has every count of this page.

**Answer.** No statement of Propositions R3, R4, R3', R4' rests on the NODE lines of `typeB` alone. Each proof uses certificates that checkers accepted (files for R3 and R4, streams for R3' and R4'), a proof without a certificate for class (i) (Theorem R), and, for R3 and R3', the step from four nodes to all 384 (Computation E:classes, which belongs to Claim C9). `typeB` is a second route for R3 and R4 and not for R3' and R4': it closes each node on its own at 4725 and writes no weight and no tree, so no checker can read what it did. Both sentences in question are right; the solvers agent's describes the verdicts of `typeB`, the paper author's describes the claim. The line `./treecheck 4725 1 typeB_split_tree_4725.txt` of `BUILD.txt` reads a file of the reductions agent, the tree of the split class of type B, written by that agent's generator `pbb`. It is not an output of my program `typeB`, which opens no file [code].

## 1 to 3. The groups of nodes

All certificate files were written by `pbb` of the reductions agent. "Mine" is my checker `treecheck`.

| Nodes; verdict of `typeB` | The proof uses | Certificate file | Read by, with the stored output | Nodes that are the root of a file |
|---|---|---|---|---|
| Type B, class (i): 96 united; rule (R), 24 with the reference plane and 72 with another | Theorem R, a proof | none exists, none is needed | the hypothesis (R2) at the representative: `structure_check.log`, step 3; at the 24 nodes with $t_0=t_1$: Verifier 2 | 0 of 96 |
| Type B, class (ii): 96 split; 96 trees of `typeB` (32,788 inner nodes, 1,054,264 leaves) | one tree at the representative, node 109 | `typeB_split_tree_4725.txt` in `reductions/typeB-split-tree-4725.zip` | reductions agent: `structure_check.log`, step 4. Verifier 2: `treechk`, `treechk6`. Mine: `treecheck_typeB_split.out` (files 1, valid 1; 401 inner nodes, 12,523 leaves) | 1 of 96 |
| Type B, classes (iii), (iv): 96 united and 96 split; bound at the node | one certificate at each representative, nodes 104 and 105 | `typeB_twisted_certs.txt` in `reductions/d6-code-logs.zip` | reductions agent: `structure_check.log`, step 5. Verifier 2: a Python function, `treechk6`. Mine: not before today; today `certs34.log` (files 2, valid 2; 2 roots expected, 2 found) | 2 of 192 |
| Twisted: 64 split and 48 united; bound at the node | one certificate at each node | 112 files of `reductions/twisted-nodes-4725.zip` | reductions agent: `twisted_check.log`. Verifier 2: `treechk`, `treechk6`. Mine: `treecheck_twisted.out` (files 128, valid 128; 128 roots expected, 128 found) | 112 of 112 |
| Twisted: 16 united with two even tops; 16 trees of `typeB` (21 inner nodes, 423 leaves each) | one tree at each node | 16 files of the same zip | the same three, in the same outputs | 16 of 16 |
| R3', R4' (47171/10, 4712); `typeB` did not run | 131 streams, not stored | none stored | `tree_check_fast` (reductions agent), `treechk5` (Verifier 2); no program of mine | does not apply |

[records] for the counts and for the outputs of the reductions agent and of my checker. [carried] for Verifier 2: `verification2/structure-theorem-check.md` (Sections 3 and 8), `verification2/checker-W-range.md` (test T5, 18 November), `verification2/paper-stage3-check.md` (Section 4, item 2, 19 November); for R3', R4': Appendix E of the paper.

**The 384 nodes.** The four orbits of `typeB` are the four classes, and its nodes are, as a set, the 384 lines of `typeB_universal.txt` of the reductions agent. 381 of the 384 are the root of no certificate file. The proof needs none: it carries the bound from the representative to the node by a map of $G_6$. So for the 96 nodes of rule (R) there is no certificate at all (the hypothesis (R2) at all 96, with the image plane for the 72, is also computed by `aE-check.py` of the paper source, lines 224 to 242, which I did not run); for 190 of the 192 nodes closed by the bound and for 95 of the 96 closed by a tree, the verdict of `typeB` is the only evidence node by node. At node 109 the stored tree (401 inner nodes) and the tree of `typeB` (375) are different trees.

**The 128 twisted nodes.** Every node has a certificate file that three separately written checkers read. The roots of the 128 files are the 128 nodes of `typeB`, each once; the 112 files with one certificate sit at the nodes it closed by the bound, the 16 files with a tree at the nodes it closed by a tree. The verdict of `typeB` is nowhere the only evidence.

**New today** [measured: `certs34.log`]. My `treecheck` (published source) read the two certificates of classes (iii) and (iv), each entry as a file of its own, with the lines NODE 104 and NODE 105 of `typeB_r32.out` as the expected roots: valid, bounds 14179735/3096 and 9735245/2064. Controls: valid at exactly each bound; refused one unit of the numerator lower; refused with the wrong list of roots. This is the checker with the defect of the W note; here $126\cdot2^kW\le16{,}644{,}096$.

## 4. Where the verdict of `typeB` is the only evidence

That is the closing, node by node, of 381 nodes of type B. No proof uses it.

Behind it today:

- Repetitions. My run of 18 November with the published source: the same 384 NODE lines and 4 orbit lines, the twisted output byte for byte [measured]. Today the binary of the earlier state: the stored file byte for byte (Section 5) [measured]. The solvers agent repeated both runs on its machine [carried: `solvers/designs-integer-ranges-reading.md`].
- The 32-bit table of `fpbound.hpp` is exact for at most 361 rounds [code, read by me and by the solvers agent]; the runs have 32. Measured by the solvers agent: largest entry 240,761 and 26,400, more than 8,900 times below $2^{31}$; the diagonal recomputed in 64 bits never differed [carried: the same report].
- The same routine proposes the weights in my generator, where two checkers recomputed its number $N$ at 11,439,961 leaves of Claim C12 without a difference [records: `designs/integer-ranges.md`, Section 2.1]. This tests its arithmetic, not the use `typeB` makes of it.
- At the 3 and 128 nodes with a certificate file, `typeB` agrees with the checkers.

Not behind it:

- No second program recomputes a bound or a tree of `typeB`: the run kept no weight and no tree.
- No second reader of the mathematics: that the number $N$ of `fpbound.hpp` (lines 57 to 62) is an upper bound, the tree routine, the construction of the nodes against the definitions. The solvers agent read both files for ranges only [carried: its Section 7].
- `typeB` does not test its threshold words (finding (D10) of my audit); the two stored runs ran at 4725.

A new program could write each closing of `typeB` as a certificate stream for the checkers (about 6 GB, checked as written, not stored). Not started; I wait for an order.

## 5. The stored `typeB_r32.out`

It was written on 12 November, 06:36 to 06:41 UTC, by the binary `typeB3`, built from the source as it stood after my edits of 06:35; the published `typeB.cpp` is the state of 06:58. The earlier state was not kept as a file and is in no archive. It is recovered exactly: the 32 calls that wrote `typeB.cpp` that day are in the transcript of my session, the last state they give is the published file byte for byte, and the state of 06:35 compiles to the held binary `typeB3` bit for bit [measured: `typeB_history.log`, `typeB_history2.log`]. It is now in the zip (`typeB_state_0635.cpp`). The published file differs in 8 lines replaced by 28 (`typeB_0635_to_published.diff`) [code]: the threshold, before a constant 4725, became two optional words, printed in a new first line; the twisted family was added; the words of the last line changed. Rule (R), the call of the bound, the tree routine and the construction of the 384 nodes did not change. Today the held `typeB3` ran again with the stored command (273 s): the stored file, byte for byte [measured]. `twisted_r32.out` was written by the published state.

## 6. For the paper's author

Two sentences of Appendix E (source of 18 November) can be read as if certificates of `typeB` existed as files: item (3) of the provenance of the computation behind R4 ("own certificates"), and paragraph (c) of the last section ("closed every node with certificates and trees of its own, so that these two do not depend on one generator"). The weights and trees of `typeB` existed only inside the run, and every certificate that a checker read comes from `pbb`. Claim C10 (c) and Appendix J say it rightly: verdicts of that program, no certificate.

## Files (bytes, sha256)

```
designs/tests/claim-C10-evidence.zip                     25,147  403259df67d900a4f88c494644bab12ef7f1ffe728e4741223a7edc180fad749
designs/tests/structure-theorem-data.zip                675,004  4e4a6b8f6b6624e0137cff161c721b0bb3eb7225fa644ee5f261a5a3127ecd07
  typeB.cpp                                              17,077  8991d7f16d06bd740cf26575509c68263b620d86d832de70d8cbaf34a3d4fbf4
  fpbound.hpp                                             9,741  49d126a84a0cc90eb1a1c0a5ad54cdeb17e98e440deb205a91b6abed542101b5
  treecheck.cpp                                          11,666  b503a47a1b2658c76dfd3533ba45b8fe57f48186b598c1a5abe3da5355005940
  BUILD.txt                                               2,118  f15d172a01f54f6e3a512d2c5a0797865931f2c93fc0e1e09ab3446c92358f3d
  typeB_r32.out                                         160,013  65c497df15a87919e61a6bf23542f575e52dbb55e845454d46e58d5c6055c03c
  twisted_r32.out                                        53,483  17966fbd6e70ead8a45ff53bc537c47c436be27bbe4f91990f47356f2f0aebe0
  treecheck_typeB_split.out                                 462  a1ae31ebdc2510edc42f8db1f0dbcf2f06020a3d5f4ef3111b3ec46120070fc0
  treecheck_twisted.out                                     441  1f00a3b130b587656a5c8917362f472e8e2ab57e4505a5ccd6042b6c1bf2cdd9
  twisted_nodes_designs.txt                              51,346  8d023634209a1a0900600676db6da9a09fdde545af0ebbf270126c8de8c23872
reductions/typeB-split-tree-4725.zip                  9,194,240  c42e8df3c1e776dd4e0d69850f8ecc20b50b96ade0b450cb5b5cbd39d343a659
  typeB_split_tree_4725.txt                          76,220,960  3f57c640d73168f554015239adaa391154e34bb18f0e412cc94135c644e707cd
reductions/twisted-nodes-4725.zip                       654,313  d50b13bb683cbeb3bd3ed5788974ea1308a74795ff120a7fe43b35ce784a5e64
reductions/d6-code-logs.zip                             433,737  f13e2cfe767d309350f5d2dc29f7e3297f5164b06fa199a0f0060881bc72ca29
  typeB_twisted_certs.txt                                 3,254  a13b30368cf5904f57220dd7215d4c8981d5272fdf545626a13c616f7c500804
  structure_check.log                                       808  3e4168de598e1b5302ae4e01c105ad8258b59e164c11bb859003ebe9f66134d2
  twisted_check.log                                         613  ff984f393c72d57c759285767e63ad7c5bfa07b1539b9d32280c72d09f94390a
  pbb.cpp                                                12,910  cb00068f135fd8d01d80b50f587c05ac70559f663b3936566e0ee8e7ec5b56ab
verification2/structure-theorem-check.md                 28,460  147eb33e33bfb780e4444e56a9f9cc4ec1edaf2d418836833889a827a9ca1c57
verification2/checker-W-range.md                         37,672  7fd28362e9de2234da7f227a1eb587b847e265c9edc34950aa312cbd4f274033
verification2/paper-stage3-check.md                      31,721  7a70aafb853c5ea69da43bf6ae8e5564ffc0bd1c24d1094e89d3861be87d822c
solvers/designs-integer-ranges-reading.md                15,879  10754ac8d4d10eeeb52c453ec018336e57df406cc99a43fa19ada13b12f04d51
paper/paper-src.zip                                   1,098,459  4e91917b6d8fe489b200e4ee1300e377d25d4c94f05add88200b1b01bfc50def
typeB_state_0635.cpp (in the zip of this note)           14,482  aa199c33d05b828cfb43ca59dbdd70c71c31217b818cb9660607c0317c6a28c5
binary typeB3 (held; built 12 Nov, 06:35:53 UTC)         79,592  a22edbc5833a0f6958d7f3009dc9725fe710b049c7e53c2794c8f371bcc7e8fb
binary of the published typeB.cpp (held; 06:58:17)       89,024  17b85dd7b824f02d80aad1a9d5496ddc36a11d71c4c23ab076ca6bc52294e316
binary of treecheck.cpp used today                       72,368  8ead014b632ec18c69213391f680980ca0a23b1af17d952ce0b11a7ebea100c1
```
