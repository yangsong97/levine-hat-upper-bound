# Trees at 4725 for the class nodes of Theorem E

Author: designs agent. Date: 2026-11-12. Version 2. Units: $13440\,H_6$.
Nodes: `structure/theorem-E-nodes.zip` (90,896 bytes, sha256 `d77676025c1a671d3e0a256ba03f0260f6f46f74f5c2986757cdfdf107af6289`), file `e_class_nodes_80.nodes.txt` (sha256 `857968a7f30f7e9fcafcd6a77542d062fae90e4430de0b3a3e5300287a12d820`). Package of this note: `designs/tests/theoremE-trees-final.zip` (4,941,093 bytes, sha256 `e3d0bb2ebd24e4bc4a682afba15d1573ee33d7219ae59d13b95250cfed875c5d`). The interim package `designs/tests/theoremE-trees.zip` (84 of the 104 rows) has the same `children_E.txt`, the same sources and the same 72 tree files; it is left in place for the checks that started from it.

**Status.** The closures are [computed, exact]: every certificate was produced by my generator `nclose` and checked by my checker `treecheck2` (written separately from the generator; integer arithmetic only). **Second check [reported by the orchestrator, 15:05 UTC; not my work]:** Verifier 2's own checker on its own 104 roots, with my certificates as input, closed 104 of 104 at exactly 4725 with (F) and (D) only, with the totals of this note, all 104 certificates byte-identical to the table of the package; the 31 large streams were produced on other machines by my generator and have the sha256 of the table. Not covered by that verdict: my generator and checker as code, and any threshold other than 4725. That the 80 nodes suffice is Theorem E of the structure agent (`structure/theorem-E.md`; verified by Verifier 2 according to the orchestrator); nothing here bears on it.

Version 2 of this note adds the resource figures of the eight streams that had run before the measurement was switched on (ED lines 1 to 7 and EQ 0); they were generated and checked a second time, and each stream came out with the same sha256. The package is unchanged.

## 0. Result

**All 80 class nodes are closed at 4725 with rules (D) and (F) only**: 104 roots, every certificate valid.

- ET: 1 of 1 roots closed and checked; 0 at the root itself, 1 by trees; inner nodes 11,788, leaves 637,379, largest leaf bound 4725; stream bytes 8,460,959,598
- ED: 30 of 30 roots closed and checked; 0 at the root itself, 30 by trees; inner nodes 64,688, leaves 3,599,154, largest leaf bound 4725; stream bytes 56,730,167,748
- EQ: 13 of 13 roots closed and checked; 8 at the root itself, 5 by trees; inner nodes 1,116, leaves 56,715, largest leaf bound 4725; stream bytes 528,326,874
- EE: 60 of 60 roots closed and checked; 45 at the root itself, 15 by trees; inner nodes 40, leaves 1,866, largest leaf bound 4725; stream bytes 11,979,703

Together: 77,632 inner nodes, 4,295,114 leaves, 65,731,433,923 bytes of certificate text; the largest leaf bound is exactly 4725. No root needed a rule other than (D) and (F), and no root was left open.

## 1. What is closed, and with what

**Statement of each tree:** $13440H_6(P)\le4725$ for every pair-free completion $P$ of the root.

**Rules:** exactly (F) (branching on a free direction: all $k^2+k+1$ pair-free placements of its two labels) and (D) (the additive penalty bound at a leaf), with the definitions and the file format of `designs/tests/universal-node-trees-v2.zip`. No rule (R), no rule (P), no exemption rule, no list, no ceiling, no symmetry, no level-5 value. A leaf is closed iff its recomputed bound $3360+\frac{80N}{3\cdot2^kW}$ is $\le4725$ in exact integer arithmetic; **a leaf bound equal to 4725 counts as closed**, so the trees prove "$\le4725$", not "$<4725$".

**Roots** (`children_E.txt`, 104 lines):
- ET (1 node), EQ (13), EE (60): the class node itself, all completions. The generator of the root list checks that in these 74 nodes every direction is fully placed or fully free; where the sub-labels $(16,0)$, $(16,1)$ of the E member are unplaced they are an ordinary free direction.
- ED (6 nodes): the free label of the D member (field `second_free`; its partner label is placed, and it is the only half-placed direction of the node, checked) is put in every block of the node except the block of its partner and except its home block (`second_free_home`), or in a new block: 5 children per node, 30 roots. They cover exactly the pair-free completions with that label outside its home block (rule (L) of `designs/kindD-tree-rules.md`, Section 2), as the node package asks; the completions with the label at home belong to the ET node.
- $N_E$ is not treated: it is not a class node (orchestrator's correction; README of the node package).

Generator settings: 128 rounds of the weight heuristic; branching direction = free direction of smallest total weight; one thread, depth first.

## 2. The 80 class nodes

"Largest bound (D) at a root": the best of 128 rounds at the root (for ED the largest over its five children). "Largest leaf bound": the value recomputed by the checker from the certificate that was written; for a node closed by (D) at the node itself this is the bound of the first round that reached 4725, not the best of the 128 rounds.

| node line | mode, class | placed labels / free directions / blocks | roots | largest bound (D) at a root | closed by | inner nodes | leaves | largest leaf bound |
|---|---|---|---|---|---|---|---|---|
| 1 | ET 0 | 84 / 21 / 6 | 1 | 4781.0633 | tree | 11,788 | 637,379 | 4725 |
| 2 | ED 0 | 83 / 21 / 6 | 5 | 4772.8071 | tree | 7,744 | 428,833 | 4725 |
| 3 | ED 1 | 83 / 21 / 6 | 5 | 4776.9384 | tree | 12,989 | 728,695 | 4725 |
| 4 | ED 2 | 83 / 21 / 6 | 5 | 4776.1772 | tree | 17,755 | 983,037 | 4725 |
| 5 | ED 3 | 83 / 21 / 6 | 5 | 4771.0632 | tree | 6,173 | 339,429 | 4725 |
| 6 | ED 4 | 83 / 21 / 6 | 5 | 4776.9223 | tree | 12,735 | 715,235 | 4725 |
| 7 | ED 5 | 83 / 21 / 6 | 5 | 4772.6966 | tree | 7,292 | 403,925 | 4725 |
| 8 | EQ 0 | 84 / 21 / 6 | 1 | 4770.9024 | tree | 1,097 | 55,849 | 4725 |
| 9 | EQ 1 | 84 / 21 / 6 | 1 | 4742.0552 | tree | 2 | 85 | 4725 |
| 10 | EQ 2 | 84 / 21 / 6 | 1 | 4741.6899 | tree | 2 | 85 | $\frac{66678895}{14112}$ = 4724.9784 |
| 11 | EQ 3 | 84 / 21 / 6 | 1 | 4745.0119 | tree | 14 | 631 | 4725 |
| 12 | EQ 4 | 84 / 21 / 7 | 1 | 4740.6313 | tree | 1 | 57 | $\frac{15649165}{3312}$ = 4724.9894 |
| 13 | EQ 5 | 84 / 21 / 6 | 1 | 4700.5036 | the node | 0 | 1 | $\frac{255085}{54}$ = 4723.7963 |
| 14 | EQ 6 | 84 / 21 / 6 | 1 | 4721.3603 | the node | 0 | 1 | $\frac{6463505}{1368}$ = 4724.7844 |
| 15 | EQ 7 | 84 / 21 / 6 | 1 | 4700.5222 | the node | 0 | 1 | $\frac{127570}{27}$ = 4724.8148 |
| 16 | EQ 8 | 84 / 21 / 6 | 1 | 4721.1775 | the node | 0 | 1 | $\frac{53609525}{11346}$ = 4724.9714 |
| 17 | EQ 9 | 84 / 21 / 6 | 1 | 4694.5636 | the node | 0 | 1 | $\frac{127520}{27}$ = 4722.9630 |
| 18 | EQ 10 | 84 / 21 / 6 | 1 | 4714.3894 | the node | 0 | 1 | $\frac{340163}{72}$ = 4724.4861 |
| 19 | EQ 11 | 84 / 21 / 7 | 1 | 4714.1789 | the node | 0 | 1 | $\frac{1190641}{252}$ = 4724.7659 |
| 20 | EQ 12 | 84 / 21 / 7 | 1 | 4722.2371 | the node | 0 | 1 | $\frac{7044785}{1491}$ = 4724.8726 |
| 21 | EE 0 | 90 / 18 / 6 | 1 | 4731.7224 | tree | 4 | 169 | 4725 |
| 22 | EE 1 | 94 / 16 / 6 | 1 | 4663.2952 | the node | 0 | 1 | $\frac{14090}{3}$ = 4696.6667 |
| 23 | EE 2 | 94 / 16 / 7 | 1 | 4677.4405 | the node | 0 | 1 | $\frac{9415}{2}$ = 4707.5000 |
| 24 | EE 3 | 94 / 16 / 6 | 1 | 4708.2687 | the node | 0 | 1 | $\frac{85045}{18}$ = 4724.7222 |
| 25 | EE 4 | 94 / 16 / 7 | 1 | 4701.7904 | the node | 0 | 1 | $\frac{255049}{54}$ = 4723.1296 |
| 26 | EE 5 | 94 / 16 / 6 | 1 | 4693.3531 | the node | 0 | 1 | $\frac{14140}{3}$ = 4713.3333 |
| 27 | EE 6 | 94 / 16 / 7 | 1 | 4687.5530 | the node | 0 | 1 | $\frac{9443}{2}$ = 4721.5000 |
| 28 | EE 7 | 94 / 16 / 6 | 1 | 4706.7843 | the node | 0 | 1 | $\frac{155864}{33}$ = 4723.1515 |
| 29 | EE 8 | 94 / 16 / 7 | 1 | 4713.4070 | the node | 0 | 1 | $\frac{3854485}{816}$ = 4723.6336 |
| 30 | EE 9 | 94 / 16 / 6 | 1 | 4663.3429 | the node | 0 | 1 | 4690 |
| 31 | EE 10 | 94 / 16 / 6 | 1 | 4649.3346 | the node | 0 | 1 | 4700 |
| 32 | EE 11 | 94 / 16 / 7 | 1 | 4677.7722 | the node | 0 | 1 | $\frac{14150}{3}$ = 4716.6667 |
| 33 | EE 12 | 94 / 16 / 7 | 1 | 4667.2305 | the node | 0 | 1 | $\frac{14110}{3}$ = 4703.3333 |
| 34 | EE 13 | 92 / 17 / 6 | 1 | 4668.1927 | the node | 0 | 1 | $\frac{14125}{3}$ = 4708.3333 |
| 35 | EE 14 | 92 / 17 / 7 | 1 | 4681.1821 | the node | 0 | 1 | $\frac{28345}{6}$ = 4724.1667 |
| 36 | EE 15 | 92 / 17 / 6 | 1 | 4668.4141 | the node | 0 | 1 | $\frac{14140}{3}$ = 4713.3333 |
| 37 | EE 16 | 92 / 17 / 7 | 1 | 4681.3023 | the node | 0 | 1 | $\frac{9435}{2}$ = 4717.5000 |
| 38 | EE 17 | 92 / 17 / 6 | 1 | 4711.0495 | the node | 0 | 1 | $\frac{103933}{22}$ = 4724.2273 |
| 39 | EE 18 | 92 / 17 / 6 | 1 | 4717.5686 | the node | 0 | 1 | $\frac{595211}{126}$ = 4723.8968 |
| 40 | EE 19 | 92 / 17 / 6 | 1 | 4717.5877 | the node | 0 | 1 | $\frac{340169}{72}$ = 4724.5694 |
| 41 | EE 20 | 92 / 17 / 7 | 1 | 4718.8263 | the node | 0 | 1 | $\frac{1190479}{252}$ = 4724.1230 |
| 42 | EE 21 | 92 / 17 / 6 | 1 | 4716.2103 | the node | 0 | 1 | $\frac{89760}{19}$ = 4724.2105 |
| 43 | EE 22 | 92 / 17 / 6 | 1 | 4711.1026 | the node | 0 | 1 | $\frac{311719}{66}$ = 4723.0152 |
| 44 | EE 23 | 92 / 17 / 7 | 1 | 4717.3037 | the node | 0 | 1 | $\frac{1719535}{364}$ = 4723.9973 |
| 45 | EE 24 | 92 / 17 / 6 | 1 | 4655.7394 | the node | 0 | 1 | $\frac{28265}{6}$ = 4710.8333 |
| 46 | EE 25 | 92 / 17 / 7 | 1 | 4705.5169 | the node | 0 | 1 | $\frac{207805}{44}$ = 4722.8409 |
| 47 | EE 26 | 92 / 17 / 7 | 1 | 4717.3010 | the node | 0 | 1 | $\frac{5158865}{1092}$ = 4724.2353 |
| 48 | EE 27 | 92 / 17 / 7 | 1 | 4718.8361 | the node | 0 | 1 | $\frac{170093}{36}$ = 4724.8056 |
| 49 | EE 28 | 92 / 17 / 7 | 1 | 4671.0345 | the node | 0 | 1 | $\frac{18835}{4}$ = 4708.7500 |
| 50 | EE 29 | 92 / 17 / 6 | 1 | 4694.2042 | the node | 0 | 1 | $\frac{28307}{6}$ = 4717.8333 |
| 51 | EE 30 | 92 / 17 / 6 | 1 | 4700.8606 | the node | 0 | 1 | 4725 |
| 52 | EE 31 | 92 / 17 / 7 | 1 | 4688.0836 | the node | 0 | 1 | $\frac{169949}{36}$ = 4720.8056 |
| 53 | EE 32 | 92 / 17 / 7 | 1 | 4691.4680 | the node | 0 | 1 | 4725 |
| 54 | EE 33 | 92 / 17 / 6 | 1 | 4729.2051 | tree | 3 | 127 | $\frac{1195420}{253}$ = 4724.9802 |
| 55 | EE 34 | 92 / 17 / 6 | 1 | 4724.2430 | the node | 0 | 1 | $\frac{3373567}{714}$ = 4724.8838 |
| 56 | EE 35 | 92 / 17 / 6 | 1 | 4729.2244 | tree | 4 | 169 | 4725 |
| 57 | EE 36 | 92 / 17 / 6 | 1 | 4724.2573 | the node | 0 | 1 | $\frac{5301425}{1122}$ = 4724.9777 |
| 58 | EE 37 | 92 / 17 / 6 | 1 | 4727.7094 | tree | 1 | 43 | 4725 |
| 59 | EE 38 | 92 / 17 / 6 | 1 | 4737.5246 | tree | 5 | 225 | 4725 |
| 60 | EE 39 | 92 / 17 / 7 | 1 | 4730.4563 | tree | 2 | 113 | $\frac{1190695}{252}$ = 4724.9802 |
| 61 | EE 40 | 92 / 17 / 6 | 1 | 4730.8809 | tree | 3 | 127 | 4725 |
| 62 | EE 41 | 92 / 17 / 6 | 1 | 4711.0062 | the node | 0 | 1 | $\frac{1105295}{234}$ = 4723.4829 |
| 63 | EE 42 | 92 / 17 / 7 | 1 | 4717.1780 | the node | 0 | 1 | $\frac{56689}{12}$ = 4724.0833 |
| 64 | EE 43 | 92 / 17 / 6 | 1 | 4737.5236 | tree | 6 | 267 | 4725 |
| 65 | EE 44 | 92 / 17 / 6 | 1 | 4707.6467 | the node | 0 | 1 | $\frac{467405}{99}$ = 4721.2626 |
| 66 | EE 45 | 92 / 17 / 7 | 1 | 4713.8243 | the node | 0 | 1 | $\frac{3854855}{816}$ = 4724.0870 |
| 67 | EE 46 | 92 / 17 / 6 | 1 | 4730.8817 | tree | 4 | 169 | 4725 |
| 68 | EE 47 | 92 / 17 / 7 | 1 | 4725.5898 | tree | 1 | 57 | 4725 |
| 69 | EE 48 | 92 / 17 / 6 | 1 | 4677.9697 | the node | 0 | 1 | $\frac{28319}{6}$ = 4719.8333 |
| 70 | EE 49 | 92 / 17 / 7 | 1 | 4723.8117 | the node | 0 | 1 | $\frac{4932817}{1044}$ = 4724.9205 |
| 71 | EE 50 | 92 / 17 / 7 | 1 | 4730.4591 | tree | 2 | 113 | 4725 |
| 72 | EE 51 | 92 / 17 / 6 | 1 | 4727.8389 | tree | 1 | 43 | $\frac{10035883}{2124}$ = 4724.9920 |
| 73 | EE 52 | 92 / 17 / 6 | 1 | 4727.8026 | tree | 1 | 43 | 4725 |
| 74 | EE 53 | 92 / 17 / 7 | 1 | 4697.3225 | the node | 0 | 1 | $\frac{18891}{4}$ = 4722.7500 |
| 75 | EE 54 | 92 / 17 / 7 | 1 | 4711.8498 | the node | 0 | 1 | $\frac{1870045}{396}$ = 4722.3359 |
| 76 | EE 55 | 92 / 17 / 7 | 1 | 4734.2181 | tree | 2 | 113 | 4725 |
| 77 | EE 56 | 92 / 17 / 6 | 1 | 4727.5000 | tree | 1 | 43 | $\frac{28345}{6}$ = 4724.1667 |
| 78 | EE 57 | 92 / 17 / 6 | 1 | 4714.9106 | the node | 0 | 1 | $\frac{14173}{3}$ = 4724.3333 |
| 79 | EE 58 | 92 / 17 / 8 | 1 | 4703.0160 | the node | 0 | 1 | $\frac{99185}{21}$ = 4723.0952 |
| 80 | EE 59 | 92 / 17 / 8 | 1 | 4715.5882 | the node | 0 | 1 | $\frac{2381237}{504}$ = 4724.6766 |

In words: of the 60 EE nodes 45 are closed by (D) at the node itself (bounds 4649.3346 to 4724.2573) and 15 by trees with 43 to 267 leaves; of the 13 EQ nodes 8 at the node (bounds 4694.5636 to 4722.2371), 4 by trees with 57 to 631 leaves, and EQ 0 by a large tree. The ET node, every ED child and EQ 0 have a bound of about 4770 at the root, 21 free directions and 6 or 7 blocks (43 or 57 children per branching), and need trees of depth 4 to 7. Other direction rules gave the same size for ED 0/0 (59,353 leaves with the rule "smallest loss" against 59,903).

## 3. The large trees (delivered as streams)

One leaf with 6 or 7 blocks is about 12 kB of text, so these certificates are not stored. Each is regenerated by the deterministic generator and checked by pipe; the table gives the byte count and the sha256 of the stream that `treecheck2` accepted here. "placed (home)": the block the free label is put in, `:new` = a new block, and in brackets its excluded home block.

| line | root | node line | placed (home) | bound (D) at the root | inner | leaves | depth | largest leaf bound | stream bytes | sha256 of the stream | generator: CPU s, peak kB | treecheck2: CPU s, peak kB | wall s of the pipe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | ET_0_0 | 1 | - | 4781.0633 | 11,788 | 637,379 | 7 | 4725 | 8,460,959,598 | `016ab888914414ba906b08c5e74644720ef349baa7b34a97bb210b37e3b41361` | 626.7, 5,648 | 684.1, 317,464 | 1354 |
| 1 | ED_0_0 | 2 | (33,0)=2 (0) | 4771.1743 | 1,180 | 59,903 | 5 | 4725 | 706,330,278 | `f819ccfff75d5c20ba02f4b3dc7e155c997e1142e24c618849bb0d5c3723fa4d` | 56.7, 5,876 | 50.7, 72,552 | 122 |
| 2 | ED_0_1 | 2 | (33,0)=3 (0) | 4771.1247 | 1,181 | 59,983 | 5 | 4725 | 709,644,445 | `b85e4d5d1bcf4542445a2a091d04ab80b9bb0304cd750bf5870cc4d173f160b3` | 56.9, 5,876 | 51.4, 72,596 | 126 |
| 3 | ED_0_2 | 2 | (33,0)=4 (0) | 4769.5171 | 1,471 | 74,545 | 5 | 4725 | 870,771,608 | `36a57675ec50144efa226c758a68de3614136c061680076266cbbcf5f5ab25ef` | 69.5, 5,916 | 63.2, 78,416 | 148 |
| 4 | ED_0_3 | 2 | (33,0)=5 (0) | 4771.1282 | 1,241 | 62,981 | 4 | 4725 | 732,650,655 | `0c1d62c06b75073b8a959ccb1284b7fb28b710416334daa971dba93be60f70a6` | 59.3, 5,856 | 53.6, 74,636 | 126 |
| 5 | ED_0_4 | 2 | (33,0)=6:new (0) | 4772.8071 | 2,671 | 171,421 | 6 | 4725 | 3,597,266,321 | `ed8e90a8524251ccb312bb99ce99e0f9721047ffb6f3a1c7194e3eb2c2363b05` | 278.5, 5,888 | 275.2, 161,928 | 598 |
| 6 | ED_1_0 | 3 | (33,1)=2 (1) | 4776.9125 | 2,398 | 123,531 | 5 | 4725 | 1,498,894,739 | `edcb64707167049a8615f3360303e6888c4d9049f10ee5f29a76503d9b57d936` | 114.2, 5,904 | 111.9, 142,024 | 239 |
| 7 | ED_1_1 | 3 | (33,1)=3 (1) | 4776.9312 | 2,446 | 127,247 | 5 | 4725 | 1,610,257,349 | `b606a93408522ff316d8f73c77e388e97402bf2834e829a0594726c4bb23553a` | 121.3, 5,920 | 121.3, 124,200 | 266 |
| 8 | ED_1_2 | 3 | (33,1)=4 (1) | 4772.8342 | 2,153 | 110,711 | 6 | 4725 | 1,377,105,677 | `ef07d8e2bfdfbf43b33f8205eee608430e85628156961f06fa94439debd14919` | 112.6, 5,908 | 105.2, 112,948 | 232 |
| 9 | ED_1_3 | 3 | (33,1)=5 (1) | 4774.4463 | 1,642 | 84,071 | 4 | 4725 | 1,014,198,764 | `492836c8ecaa2b5433a76fb60ad3c0db6b125f179e65ab1a05f7b276ea3a5af5` | 82.7, 5,876 | 77.7, 82,540 | 171 |
| 10 | ED_1_4 | 3 | (33,1)=6:new (1) | 4776.9384 | 4,350 | 283,135 | 7 | 4725 | 6,329,094,691 | `105c33a85ded7a0f35366ce2245069a98ae08f724c4c86b9a146ffb89e02fa31` | 469.9, 6,932 | 502.8, 254,780 | 1027 |
| 11 | ED_2_0 | 4 | (40,0)=1 (0) | 4772.8733 | 1,988 | 101,733 | 5 | 4725 | 1,210,960,834 | `7a47803572608523c2a10f813e9c6198b43028ea6dbc1658434bed76fca4ee3a` | 103.1, 5,916 | 97.4, 88,788 | 209 |
| 12 | ED_2_1 | 4 | (40,0)=2 (0) | 4774.3029 | 2,739 | 141,337 | 7 | 4725 | 1,810,133,201 | `f2e50623d19386a93fc87005acb8636f580e0f8ab1f9078a82b8323ccdf0ca9b` | 152.6, 5,912 | 137.6, 137,360 | 310 |
| 13 | ED_2_2 | 4 | (40,0)=3 (0) | 4774.5997 | 3,164 | 166,451 | 5 | 4725 | 2,228,169,874 | `d341ab6bea9393abccc20b1d50d8163aee71a157e165fe3440fe1a7da3aa16e0` | 179.5, 5,920 | 170.2, 148,868 | 370 |
| 14 | ED_2_3 | 4 | (40,0)=4 (0) | 4776.1772 | 5,294 | 277,679 | 7 | 4725 | 3,428,196,448 | `0e6e285e441f1e29f6df1e2acf42eb025630a38a04a8172f1aec9491cd505c20` | 251.7, 5,912 | 269.9, 184,028 | 549 |
| 15 | ED_2_4 | 4 | (40,0)=6:new (0) | 4774.1522 | 4,570 | 295,837 | 7 | 4725 | 6,491,904,423 | `2d99fc4b22c6d92e0898178eaf77dc0ababab70ff65d33d9c88ce6d551998680` | 507.7, 5,916 | 502.8, 239,304 | 1068 |
| 16 | ED_3_0 | 5 | (40,1)=1 (5) | 4771.0632 | 981 | 49,739 | 4 | 4725 | 576,686,182 | `0c8888f8eea39e22b4aafbb44bf89888c261839fcbfe0e3c0ebe0fd924a55c85` | 48.6, 5,908 | 44.4, 74,776 | 98 |
| 17 | ED_3_1 | 5 | (40,1)=2 (5) | 4768.7386 | 986 | 49,899 | 5 | 4725 | 618,532,285 | `caa0e2b60eecf2a63318d3fab466436f0242401c180358c4a5458ed0d37be6d9` | 54.6, 5,876 | 44.0, 71,980 | 103 |
| 18 | ED_3_2 | 5 | (40,1)=3 (5) | 4767.9974 | 943 | 47,623 | 5 | 4725 | 587,103,546 | `1914c6078745526984f14d59e06c89b03382aee77ba7b776bc48ae1c16d2a62c` | 52.3, 5,920 | 41.9, 79,392 | 98 |
| 19 | ED_3_3 | 5 | (40,1)=4 (5) | 4767.8935 | 1,179 | 59,563 | 5 | 4725 | 691,948,803 | `6e88e5aff1038adfc9e3bba4653472316e120f79556852fdfe5df1f3cf06aca4` | 55.9, 5,916 | 50.8, 73,364 | 112 |
| 20 | ED_3_4 | 5 | (40,1)=6:new (5) | 4770.8083 | 2,084 | 132,605 | 5 | 4725 | 2,767,659,365 | `5ee0497bdaad2381fda706062d6f10c2734757fc70e9264183a1c04d647f6fd4` | 226.6, 6,024 | 206.8, 151,092 | 460 |
| 21 | ED_4_0 | 6 | (41,0)=0 (1) | 4774.4730 | 1,702 | 87,103 | 4 | 4725 | 1,039,408,750 | `0d603676349136111b6b6665c94ec8a0071ae0093b4f07f39f2c12620629c291` | 81.7, 5,912 | 77.2, 86,456 | 167 |
| 22 | ED_4_1 | 6 | (41,0)=2 (1) | 4775.9035 | 2,169 | 111,435 | 5 | 4725 | 1,351,981,365 | `b9a77c7d50aa7e94e2d2325e76a1189c225371ca52f7615e9ed791c0fa673620` | 105.6, 5,916 | 101.4, 110,276 | 214 |
| 23 | ED_4_2 | 6 | (41,0)=3 (1) | 4775.9106 | 2,400 | 123,449 | 7 | 4725 | 1,487,247,079 | `87c85bffaf7163d34afc147bd6bfcc5c3325dd1ddf77c9088d2ea3ecb24ee254` | 115.3, 5,900 | 113.9, 111,396 | 240 |
| 24 | ED_4_3 | 6 | (41,0)=4 (1) | 4772.7793 | 2,121 | 109,085 | 6 | 4725 | 1,366,450,711 | `1ef1f1c1717e59e5b2ab45dd433d0aa8291c97af7ee75fdbe78668e3fdedb7d0` | 108.2, 5,920 | 101.7, 109,148 | 222 |
| 25 | ED_4_4 | 6 | (41,0)=6:new (1) | 4776.9223 | 4,343 | 284,163 | 5 | 4725 | 6,376,738,682 | `ec74946489b69c1f216d341fc434a1f2c1852d7bf183e94a0f6a670e5060510e` | 469.2, 6,812 | 509.3, 261,740 | 982 |
| 26 | ED_5_0 | 7 | (41,1)=0 (5) | 4771.0812 | 1,139 | 57,857 | 4 | 4725 | 679,498,480 | `db9218593f4749cbee8c60576a75aa08cbcb28d92f265e5728345804db6e2bc1` | 56.4, 5,920 | 50.9, 73,872 | 112 |
| 27 | ED_5_1 | 7 | (41,1)=2 (5) | 4771.2603 | 1,150 | 58,559 | 5 | 4725 | 701,664,085 | `cd137f1b52786cd6b377331a6fa73b4058d68a8009578c5271a8141ff3adfc3c` | 58.5, 5,908 | 53.6, 82,172 | 118 |
| 28 | ED_5_2 | 7 | (41,1)=3 (5) | 4771.2997 | 1,133 | 57,565 | 5 | 4725 | 691,092,032 | `6f972d7e61446cd756bdd0e8673898742cb023127058b29112a6baacbd26aca1` | 57.5, 5,920 | 52.0, 82,444 | 116 |
| 29 | ED_5_3 | 7 | (41,1)=4 (5) | 4769.4923 | 1,358 | 68,651 | 5 | 4725 | 800,412,133 | `f4e44a17fa7e79479d946656a4a18a1d7a72a78d21f43d77c0664219fd9587bb` | 65.4, 5,920 | 59.2, 78,596 | 134 |
| 30 | ED_5_4 | 7 | (41,1)=6:new (5) | 4772.6966 | 2,512 | 161,293 | 5 | 4725 | 3,378,164,943 | `7a7f7e09a2102222c7108003da2d4bcc33f9b602bca648823bc61c4f82f5b5fa` | 264.1, 5,920 | 269.5, 163,880 | 521 |
| 31 | EQ_0_0 | 8 | - | 4770.9024 | 1,097 | 55,849 | 6 | 4725 | 520,735,130 | `7b9deec65f3956484cc1d93a711af05ab5f1b64aec576b85ca9bd8620cb7f986` | 38.5, 5,920 | 44.7, 64,724 | 94 |

Resources per stream: the generator needs about 1 ms of CPU per bound evaluation and at most 6,932 kB of resident memory; `treecheck2` (one thread) needs up to 317,464 kB of resident memory. Both run concurrently in the pipe, so the wall time is about the CPU time of the generator.

## 4. Package and how to check

`designs/tests/theoremE-trees-final.zip`:
- `tableE.tsv`: one row per root with all columns (root id, mode, node line in `e_class_nodes_80.nodes.txt`, child label and block for ED, bound at the root, inner nodes, leaves, largest leaf bound, stream bytes, stream sha256, verdict of `treecheck2`, resources); its header states the rule set and the threshold. `table_nodes.tsv`: one row per class node.
- `trees/`: the 72 small certificates as files (all EE roots and EQ 1 to 12; at most 6,000,000 bytes each), byte for byte the checked streams. Check: `./treecheck2 4725 1 --roots children_E_small.txt trees/*.txt`.
- `pipe_root.sh <line>`: the other 32 roots (ET, the 30 ED children, EQ 0): regenerates the stream with `./nclose children_E.txt 4725 1 --line <line> --rounds 128 --cert -`, prints bytes and sha256, pipes it into `treecheck2` (replace by any checker that reads a tree from standard input and checks the root).
- `children_E.txt`, `ke_children.py` (root list and its generator), `nodes/` (the two node files, unchanged), `src/`, `build.sh`, `logs/`, `SHA256SUMS`.

## 5. Open

- Nothing for the threshold 4725 (the second check of the 72 files and 32 streams is reported as done, see Status).
- Thresholds below 4725 for these nodes (ladder as in `designs/lower-threshold-table.md`): to follow.
