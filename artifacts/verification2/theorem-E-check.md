# Check of Theorem E (structure agent), of Corollary S8E (reductions agent) and of the roots of (T80)

Author: Verifier 2. Version 3 (2026-11-12, 16:40 UTC by the machine clock). Version 3: Section 9 and the lines on (T80) in Section 0 are completed: all 31 large streams re-run on my own machine (identical), the second producer complete (104 of 104); no verdict changed. Version 2 (about 15:05 UTC; its header said 15:15): (T80) is verified, Sections 0 and 9 rewritten for it, version 2 of `theorem-E.md` and the final package of the designs agent added. Version 1: 14:30 UTC. Units $\frac1{13440}$; $M=\frac{2351283}{496}$, $\kappa_5=\frac{141}{62}$, $\kappa_6=\frac{103}{186}$.

Labels used here: **VERIFIED as a proof** (I re-derived every step), **VERIFIED by own computation** (exact, my own program, written from the definitions), **only a re-run**, **NOT verified**. All computations are exact (integers, fractions). Programs and logs: `verification2/theorem-E-check-code.zip`.

Texts checked:

| text | version | sha256 |
|---|---|---|
| `structure/theorem-E.md` | 1 (read in full) | e7b7702d5f08fe1fea45111ecb5583da164eb6aa49cc94f14ac9bd8cba9c54fb |
| `structure/theorem-E.md` | 2 (differences to version 1 read: wording of Sections 4 and 7 only, see Section 6) | 43159eb95e19acf0871e89557c1bbfc3b3b0a495140fcb6184ed8465c139e144 |
| `structure/theorem-E-nodes.zip` | | d77676025c1a671d3e0a256ba03f0260f6f46f74f5c2986757cdfdf107af6289 |
| `structure/theorem-E-logs.zip` | | 84f41403f683055a5c76c6e1703f65a380d81b03d5ebd46430c4d1a4f671b599 |
| `reductions/corollary-S8E.md` | 2 (version 1 read first, then the differences) | 4c6e20a9db4e261806f3d91e36a537a01932012a21d3396755741fdcbd2e9ab6 |
| `reductions/corollary-S8E.zip` | 2 | 5e69a85a9505051ccc7758492cb7ff216ec4e8505e74367d15424d9abafa0ed6 |
| `designs/tests/theoremE-trees.zip` | 1 (interim) | 17c2287b1fee645e42cc36e842664882faa3c0db90923d46e9e1538eb17000c3 |
| `designs/tests/theoremE-trees-final.zip` | final | e3d0bb2ebd24e4bc4a682afba15d1573ee33d7219ae59d13b95250cfed875c5d |
| `designs/theoremE-trees.md` | (totals and tables compared; the note itself is not a proof text) | 75d1d9bcbff715a27a7c8dfc0a61606a344626fc8c10bde0ecace839116169e3 |

## 0. Verdicts

| item | verdict |
|---|---|
| Theorem E, Lemma E0 and Steps 1 to 6 of the reduction | **VERIFIED as a proof.** No error, no gap. |
| The four case lists (16 / 384 / 208 / 3,880) | **VERIFIED by own computation**: my enumeration gives the same sets of (g, free label, node). |
| The classes and the 80 class nodes (1 / 6 / 13 / 60) | **VERIFIED by own computation**: same classes; every case node is the image of a published node under an explicit element of $G_6$. |
| Table of the 43 placements; thresholds of Section 6; the explicit partition ($\frac{28255}{6}$) | **VERIFIED by own computation.** One correction of wording (Section 6 below). |
| Theorem E on level-6 partitions built from real orbits, all four modes | **VERIFIED by own computation** on 3,046 glued partitions (a test, not a proof). |
| Corollary S8E, Lemma E-inv, Lemma F, Proposition S8E-R (Sections 1 to 5) | **VERIFIED as proofs**, given their inputs. Arithmetic recomputed. |
| Proposition S8E-b (Section 6 of version 2) | **VERIFIED as a proof**, given its inputs. Arithmetic recomputed. |
| Proposition R7 (14 trees at $\frac{3515297}{744}$) | **VERIFIED by own computation** with my checker on my roots; the author's generator is the producer (Section 9). |
| (T80): roots | **VERIFIED by own computation**: designs' 104 roots = my 104 roots. |
| (T80): trees | **VERIFIED by own computation**: my checker closes all 104 roots at 4725/1 with the designs agent's certificates (rules (F) and (D) only), all 104 on my own machine (the 31 large streams also on the runners with my packet: identical). With a second producer (the reductions agent's generator) my checker also closes all 104 (Section 9). |

Inputs relied on and not checked by me: (CERT$'_f$) of any run; (MAX); the engine; the statements marked [opinion] or "local search" in `theorem-E.md`, Section 7; that kind E has exactly 11 orbits above the floor of run J (I checked only that the 13 placements with a sub-label alone form 11 orbits). The earlier inputs (T19), (T178), Theorems W2, PP, UV, D, Corollary O3, Lemma O are covered by my earlier reports.

## 1. The proof of Theorem E

**Lemma E0.** (a) With $\iota'=\iota\circ\psi$: $\kappa\circ\iota'=(\kappa\circ\iota)\circ\psi$, so $Q^{\iota'}=\psi^{-1}(Q^\iota)$; correct. (b) For an affine bijection $\phi$, $(\kappa\circ\phi^{-1})\circ(\phi\circ\iota)=\kappa\circ\iota$; the exchange maps a class of $\Pi$ to a class of the same $\Pi$ and replaces $Q^\iota$ by its exchanged partition, which is in the $G_4$-orbit because $G_4$ contains the exchange; correct. (c) The element $h\in G_4$ with $h(Q^{\iota_0})=Q_4^*$ is an affine map $\psi$ with or without the exchange; $\hat\psi=\psi\times\mathrm{id}$ fixes $\Pi_0$ and acts on it as $\psi$. By (a) and (b), $\varphi(Q)^{\iota_0}=\psi(Q^{\iota_0})$ (exchanged if $h$ has the exchange) $=Q_4^*$. Correct, and this is the point where the exchange is needed: under the affine maps alone $Q_4^*$ has 80,640 images and the exchanged partition is not one of them (my program: orbit 161,280, stabiliser 4).

**Step 1.** $G_6$ is transitive on the hyperplanes; the stabiliser of $T$ induces all of $G_5$ on its labels; the map $x\mapsto x+(c\cdot x)\,32$ with $c<32$, $c\cdot w=1$ fixes every label $(a,b)$, $a<32$ (because $a\cdot32=0$), and takes $T_w$ to $T_{w+32}$. Correct. The four properties of the second restriction are invariant under $G_5$ and under the readings of a restriction.

**Steps 2, 3.** The second pattern consists of blocks that are different blocks of $P$, so $\sigma$ is a partial injection; condition 1 (a label placed by both patterns) and condition 2 (mixture rule) are necessary. Correct.

**Step 4.** A case in which the first pattern puts the free label into the block identified with its home block contradicts (D2). Correct. (In my enumeration these are 384 patterns; no consistent case has the free label placed by the first pattern in another block.)

**Step 5.** $P$ is a completion of the node of its case. Correct.

**Step 6.** The three families of maps fix $T_{32}$ and the reference pattern: $x\mapsto x+(c\cdot x+s)\,32$ fixes every label of $T_{32}$; the shear $x\mapsto x+x_4w$ sends $(a,b)$ to $(a+(a\cdot w)16,\,b)$, the other label of its class or itself, and fixes $(16,b)$; the third family is the stabiliser of $Q_4^*$. They transport cases to cases. Correct. My own computation does not use these generators: see Section 3.

## 2. Own enumeration of the cases

Program `epat_own.cpp`, written from the definitions (first member: reference pattern on $T_{32}$; second member on $T_g$, $g=1,\dots,31$: planes and tops as in Section 4.9 of the addenda, kind D as (D1), (D2), patterns of B\* from all systems $(p;f_1,f_2,f_3;\varepsilon)$ with the table of `lift-lemma.md` and the mixture rule, kind E through a 4-dimensional section of $T_g\to T_g/\langle d\rangle$ and the 161,280 images of $Q_4^*$ generated in the program). It shares no code with the structure agent's programs.

| mode | second patterns tested | with consistent forced identifications | consistent (pattern, $\sigma$) = cases | $g$ | (placed labels, blocks): cases |
|---|---|---|---|---|---|
| ET | 307,520 | 16 | 16 | 4: 8, 7: 8 | (84,6): 16 |
| ED | 14,760,960 | 768 | 384 (384 left out by Step 4) | 4: 192, 7: 192 | (83,6): 384 |
| EQ | 6,457,920 | 160 | 208 | 3: 16, 4: 96, 7: 96 | (84,6): 160, (84,7): 48 |
| EE | 309,980,160 | 2,280 | 3,880 | all 31 (1,152 for 4, 7; 192 for 1, 2, 5, 6; 56 for 3; 16 for 11; 32 otherwise) | (90,6): 512, (92,6): 1,008, (92,7): 816, (92,8): 8, (94,6): 768, (94,7): 768 |

Comparison with the author's lists `dpat_ET/ED/EQ/EE.txt` (used as data; node strings renamed by first occurrence), as sets of (g, free label, node): **only mine 0, only theirs 0 in every mode** (`cmp_cases.log`). No two cases have the same (g, node). In ET, ED, EQ no node places a sub-label of the first member; in EE 1,536 cases do. These are the statements of Sections 4 and 5 of the text.

## 3. Classes

I computed the full stabiliser of ($T_{32}$, reference pattern) in $G_6$ by brute force: on $T_{32}$ every stabilising map fixes the direction 16 (the two unplaced labels), and a search over all linear maps with $L(16)=16$, all $u$, $s$ finds 64 elements; with the 64 choices of $L(32)\in32+T_{32}$ and of $u$ on 32 this gives **4,096** elements. All 4,096 are applied to every case; an image whose second hyperplane is $T_h$, $h\ge32$, is skipped (the group contains the map that brings it back), every image with $h<32$ must be a listed case with the image free label.

| mode | images with $h<32$ | images that are not a listed case | classes | sizes |
|---|---|---|---|---|
| ET | 32,768 | 0 | 1 | 16 |
| ED | 786,432 | 0 | 6 | 64 each |
| EQ | 425,984 | 0 | 13 | 16 each |
| EE | 7,946,240 | 0 | 60 | 4 (2), 8 (2), 16 (5), 32 (22), 64 (16), 128 (12), 512 (1) |

Same numbers and sizes as published. **Each of the 80 published class nodes is a case of my list, and they lie in 80 different classes of mine, one in each.** So every case node is the image of a published node under an element of the 4,096. For the six ED nodes the free label and the home block of the index file are those of my case. Classes by blocks: EQ 10 with 6 blocks, 3 with 7; EE 33 / 25 / 2 with 6 / 7 / 8 blocks; 12 EE classes with 94 placed labels (the text's table).

## 4. Index files and nodes

`e_extra.py`, part C, for all 80 nodes: the first pattern occupies the block numbers 0 to 5 as $Q_4^*$ says; `placed_labels`, `blocks`, `block_sizes`, `first_sub_labels` agree with the node strings; ED: `second_free` is unplaced, lies in $T_g$ and outside $T_{32}$; `second_free_home` is my home block; the 80-line file is the four files in the order ET, ED, EQ, EE (sha256 857968a7f30f7e9fcafcd6a77542d062fae90e4430de0b3a3e5300287a12d820). No node has a direction with both labels in one block. In the six ED nodes the partner label of the free label is placed (blocks 1, 0, 5, 0, 5, 1; home blocks 0, 1, 0, 5, 1, 5), and it is the only half-placed direction.

## 5. Table of Section 1 and thresholds

The 43 pair-free placements of the two sub-labels in the reference pattern, values by my evaluator, orbits by my equivalence program:

| sub-labels | $13440H_5$ | $\omega_5$ | $K_5$ | placements | orbits |
|---|---|---|---|---|---|
| at least one alone | $\frac{293265}{62}$ | $\frac{41}{16}$ | $\frac{4686459}{992}$ | 13 | 11 |
| both in class blocks | $\frac{146580}{31}$ | $\frac{39}{16}$ | $\frac{4685061}{992}$ | 2 | 2 |
| | | $\frac52$ | $\frac{585615}{124}$ | 2 | 2 |
| | | $\frac{81}{32}$ | $\frac{9369699}{1984}$ | 8 | 4 |
| | | $\frac{41}{16}$ | $\frac{4684779}{992}$ | 10 | 9 |
| | | $\frac{83}{32}$ | $\frac{9369417}{1984}$ | 8 | 4 |

32 orbits; identical to the text. Section 6: $f_6=\frac{131203407}{27776}$ and $f_6+\kappa_6\frac{41}{16}=\frac{393728465}{83328}=4725.0440$ recomputed. The two orbits at $\frac{37484529}{7936}$ (file of the reductions agent): $13440H_5=\frac{586425}{124}$, $\omega_5=\frac{331}{128}$, pair-free, inequivalent, of none of the four kinds by my tests.

## 6. Tests on level-6 partitions

**(a) The explicit partition of Section 7.** $13440H_6=\frac{28255}{6}$ confirmed (my evaluator; the same for all 8 tops of level 2 on the six sub-labels). **Correction of wording:** it has **48** restrictions of kind E, on $T_{16},\dots,T_{63}$, all with $K_5=\frac{4686459}{992}$ and both sub-labels alone, not three; $T_4$ and $T_7$ are top-blind and $T_3$ passes the $\bar Q$ test (the other 12 restrictions have no kind). So it tests (ET) and (EQ) as well: the exhaustive search finds in it $G_6$-images of the ET node, of one EQ node and of 10 EE nodes. The sentence "would test (EE) only" in Section 4 and "restrictions to $T_{16},T_{32},T_{48}$" in Section 7 understate it; nothing in the theorem depends on this. Version 2 of `theorem-E.md` adopts this correction in its Sections 4 and 7 (I read the differences; the numbers given there are the ones above; no statement and no proof step changed, so the verdicts of Sections 1 to 5 carry over).

**(b) Level-6 partitions glued from real orbits.** First member on $T_{32}$: the 43 placements (the first 13 are the 11 orbits at $\frac{4686459}{992}$). Second member: any of 190,919 real partitions of level 5: the 49,365 top-blind orbits of the certified list at 4735, the 141,511 orbits of the structure agent's predicted set of run I ($\bar Q$ 10,092, D 131,419 by my test), and the 43 placements. `glue_scan.cpp` finds, by exhaustive backtracking over $G_4$, every (target, $g$, real partition, hyperplane $h$) such that the two level-4 restrictions are equivalent: **1,951,049 pairs** out of 26,035,611 with equal block sizes.

| kind of the real partition | $g$ that occur | pairs (11 orbits / other 30 placements) |
|---|---|---|
| top-blind | 4, 7 | 216,072 / 244,664 |
| D | 4, 7 | 260,248 / 265,936 |
| $\bar Q$ | 3, 4, 7 | 204,384 / 280,816 |
| E | all 31 | 144,849 / 334,080 |

This is what Section 5 of the text says about $g$ (a pair on another $g$ would be a case missing from the lists). From a sample of 3,046 pairs (4 per (kind, $g$, target) for the 13 placements, 1 for the 30 others) the level-6 partition is built: $T_{32}$ carries the target, $T_g$ the transported real partition, the 32 labels outside both are left unplaced. For all 3,046 the restriction to $T_g$ is $G_5$-equivalent to the real partition (my equivalence program, certificate re-applied). Then an exhaustive search (my `ucover2`, every map found re-checked label by label) looks for a $G_6$-image of a class node of the mode inside the partition; for kind D the free label (plane and label from my kind test) is marked and written into its home block, so a hit maps free label to free label and home block to home block:

| mode | glued partitions | contain an image of a class node of the mode | different nodes hit |
|---|---|---|---|
| ET | 164 | 164 | 1 of 1 |
| ED | 148 | 148 | 6 of 6 |
| EQ | 246 | 246 | 12 of 13 |
| EE | 2,488 | 2,488 | 40 of 60 |

No failure. This covers all four modes with real orbits of each kind. It is a test of the reduction and of the definitions in the programs, not a proof.

## 7. The definitions of kind E

Three wordings: (E1), (E2) of `theorem-E.md`; the README of the node package; the definition with $(\Pi,\iota,Q',\beta)$, $Q'\in\{Q_4^*,\sigma Q_4^*\}$ in `corollary-S8E.md`. They define the same set: as $\iota$ runs over all affine identifications, $Q^\iota$ runs over an orbit of the affine maps of $\mathbb F_2^4$, and "this orbit contains $Q_4^*$ or $\sigma Q_4^*$" is "$Q^\iota$ lies in the $G_4$-orbit of $Q_4^*$", because $G_4$ is generated by the affine maps and the exchange $\sigma$, which commutes with them; (E1) and the injectivity of $\beta$ are the two directions of "iff" in (E2). My test program `kindE.cpp` implements this property ((E60) in its output) and, as an extra field, whether the form is direct: on the 11 representatives 6 are direct and 5 exchanged, as the reductions agent states. Lemma E-inv: with $g(l)=(-1)^s\,l\circ\varphi$, $\varphi(x)=L^{\mathsf T}x+u$, the data $(\varphi^{-1}(\Pi),\varphi^{-1}\circ\iota,\sigma^sQ',\beta')$ work for $g(Q)$; correct. It is Lemma E0 (b).

## 8. `reductions/corollary-S8E.md`

**Section 1** (definition, Lemma E-inv): VERIFIED as a proof, see Section 7.

**Section 2** (Theorem E in the form used, (T80)): the form used is Section 2 of `theorem-E.md`: "passes the $\bar Q$ test" is "member of B\*" (the three conditions of `lift-lemma.md`, Section 1, which my test implements), the clause on the free label in (ED) is the same. (T80) with rule (L) for the ED nodes covers exactly the pair-free completions with the free label outside its home block: the label lies in a block of the node other than its home block and the block of its partner, or in a block that is not a block of the node. 74 + 6·5 = 104 roots.

**Section 3** (Corollary S8E): VERIFIED as a proof. Step 1: $K_5(P|_{T_0})>\tau\ge\frac{M+62f}{63}>f$ uses $f<M$; $63\tau<M+62K_5(P|_{T_1})$ uses (MAX); both strict. Step 2: (CERT$'_f$), (QBDE) and the invariance of the four properties. Step 3: the new branch names the restriction called E as $T$; Theorem E and (T80) apply to $g^{-1}(P)$, which is pair-free. Step 4: $\omega_6(P)\ge\omega_5(P|_{T_0})\ge\omega_*$.

**Section 4** (Lemma F, Proposition S8E-R): VERIFIED as proofs. Lemma F matches the wording of (CERT$'_f$) in Section 4.9 of the addenda (a set of pair-free partitions, each with $K_5>f$). In S8E-R the case "top-blind" uses Corollary O3 above $\frac{4673313}{992}$, which holds because $\tau\ge\theta_T$; in the other case $\min(K_5(R),4725-\kappa_6\omega_5(R))\le\tau<K_5(R)$ forces the second term. The remark that the threshold does not decrease in $f'$ is correct.

**Section 5** (arithmetic; `s8e_numbers.py`): $\theta_T=\frac{14058613}{2976}$; $\tau=\frac{14059025}{2976}$; $\frac\tau{13440}=\frac{2811805}{7999488}$; $f'_0=\frac{290536959}{61504}$; $\frac{M+62f'}{63}=\frac{131203407}{27776}$ at $f'=\frac{37484529}{7936}$; $\tau_J=\frac{2342783}{496}$ lies $\frac1{7936}$ below the two orbits without a kind; the term of the ten orbits at $\frac{4687035}{992}$ is exactly $\tau$. All as stated. Rehearsal on the solvers' probe sample at 4722 (14,445 orbits; values by my evaluator, kinds by my tests): 1,924 orbits above $f'_0$ ($\bar Q$ 598, D 1,326, none without a kind); 1,595 orbits above $\tau$ with smallest $\omega_5=\frac{27}{16}$; $\Theta=\frac{4686273}{992}<\tau$. As stated.

**Section 6** (version 2; Proposition S8E-b): VERIFIED as a proof. Case (a): one of the two restrictions has $\omega_5\ge\frac{29}{16}$. Case (b): both are below $\frac{29}{16}$, hence not top-blind (Corollary O3 needs $f'\ge\frac{4673313}{992}$, assumed), hence equivalent to recorded partitions that pass the $\bar Q$ test by (Q$_{f'}$); Theorem PP and (T14$_{\theta_Q}$) give $13440H_6\le\theta_Q$. Arithmetic: $\frac{3515297}{744}=4725-\frac{103}{744}$; $\theta_Q-\kappa_6\frac{25}{16}=\theta_T$; $\frac{14058613}{39997440}$; $f'\le\frac{290528307}{61504}$. Proposition R7: see Section 9.

## 9. Trees

**Roots of (T80).** My 104 roots (`mk_roots.py`): the 74 class nodes of modes ET, EQ, EE from my case list, and my own five children of rule (L) for each ED node. The designs agent's 104 roots (`children_E.txt`): **equal as sets of node strings, 104 common, none only on one side**; modes agree root by root.

**Trees of (T80): VERIFIED by own computation.** Statement: at the threshold exactly 4725 (`tau = 4725/1`), every pair-free completion $P$ of each of the 74 class nodes of modes ET, EQ, EE has $13440H_6(P)\le4725$, and every pair-free completion of each of the 6 ED nodes in which the free label is not in its home block has $13440H_6(P)\le4725$ (the five children of rule (L), Section 8).

My checker `treechk5` (integers only; rules (F) and (D) of `reductions/d6-light.md`, Section 4a.2, which I verified as a proof in `d6-light-check.md`; every weight certificate is verified, the $k^2+k+1$ children of an inner node are generated by the checker) was run on each of my 104 root strings with the designs agent's certificate as input (the 72 files of its package; for the other 32 roots the stream of its generator `nclose`, piped). Result, collected by `collect.py` from the result files (`collect.log`, `collect_table.txt`):

- **104 of 104: "root closed: YES" at 4725/1**; in all 104: failed nodes 0, children not found in the stream 0, empty error output, the root given on the command line is the first NODE of the stream.
- Rules used: (F) and (D) only (nodes closed by (R): 0, by (S): 0 in every file).
- Totals: 77,632 inner nodes, 4,295,114 leaves, 65,731,433,923 bytes of certificate text. By mode: ET 11,788 / 637,379; ED 64,688 / 3,599,154; EQ 1,116 / 56,715; EE 40 / 1,866. Largest leaf bound: exactly 4725 on 47 roots, below 4725 on the other 57. These are the totals of the designs agent's note `designs/theoremE-trees.md`.
- **All 104 certificates are byte-identical to the designs agent's final table** (`tableE.tsv` of `theoremE-trees-final.zip`: bytes and sha256 of each stream or file, 104 of 104). The final package differs from the interim one, on which my packet is built, in four members only (`README.txt`, `SHA256SUMS`, `tableE.tsv`, `table_nodes.tsv`); `children_E.txt`, `src/` and the 72 tree files are identical (my comparison, member by member).

Where it ran:

| part | roots | inner nodes | leaves | bytes | machine (first run) | result zip (`verification2/e80-results/`), sha256 |
|---|---|---|---|---|---|---|
| files | EQ01 to EQ12, EE00 to EE59 (72) | 59 | 2,732 | 19,571,447 | mine | (`des_small.log`) |
| EQ00 | 1 | 1,097 | 55,849 | 520,735,130 | mine | (packet test) |
| D-ET | ET00 | 11,788 | 637,379 | 8,460,959,598 | runner | `e80_D-ET.zip` 59142289a406039a09e353ca9e1b6dd5eb8856fc943ab8136efc1695db85eaa3 |
| D-ED0 | 5 children of ED00 | 7,744 | 428,833 | 6,616,663,307 | runner | `e80_D-ED0.zip` 00950497c7359e42a55ec74897d74b52a928c5e17d833a4f0554b83cbd3cdad4 |
| D-ED1 | 5 children of ED01 | 12,989 | 728,695 | 11,829,551,220 | runner | `e80_D-ED1.zip` 3322354bb7b289ea13fa08ff60c3ab2d585b6cb5142709db147a1c82e71d5162 |
| D-ED2 | 5 children of ED02 | 17,755 | 983,037 | 15,169,364,780 | runner | `e80_D-ED2.zip` 7804fbde3f3a7273c83876c4372e3854d40119a487807c9686aa269d845bd5b9 |
| D-ED3 | 5 children of ED03 | 6,173 | 339,429 | 5,241,930,181 | runner | `e80_D-ED3.zip` ee5007f655e3c3fa2a45db0ea2948362abf0b224356f90a6765669461a9a6509 (also holds a second result for ET00, same stream) |
| D-ED4 | 5 children of ED04 | 12,735 | 715,235 | 11,621,826,587 | runner | `e80_D-ED4.zip` 0be4695d1261a50bfa39dc6c7e6e59fa0fa7727d56bf008f1ef72ade814f30f6 |
| D-ED5 | 5 children of ED05 | 7,292 | 403,925 | 6,250,831,673 | runner | `e80_D-ED5.zip` b726a0706cffa0f74ee19da6b27784201a79b65c450fda668137df250b9a9c64 |

The 31 streams of ET00 and of the ED children were first run by the compute runners with my packet `verification2/e80-pipe-packet.zip` (sha256 495ec13578051b2143b157a8293b858c02b9df0b76b59cdccfca061245bb6211: my checker source, my roots, my driver); version 2 of this report relied on the runners for them. **Since version 3 this reliance is gone: all 31 streams were produced and checked again on my own machine** (same packet, same generator as producer, same checker; logs `own31.log`, `own31b.log`, `own31c.log`, comparison `own31_cmp.py`): 31 of 31 "root closed: YES" at 4725/1, each with the bytes and the sha256 of the designs agent's final table and of the runners' result (totals 76,476 inner nodes, 4,236,533 leaves, 65,191,127,346 bytes). So every one of the 104 roots is closed by my checker on my own machine; the runners' results are a second, identical execution. (Two of these re-runs were started a second time by my own scheduling and stopped; the stopped runs left empty output files, which are not results and are not in the zip.)

**Second producer (complete in version 3).** The same checker on the same roots with the reductions agent's generator `pbb` (version 17) as producer: **104 of 104 closed at 4725/1**, none not closed, no result file with a failed check; rules (F) and (D) only. Totals: 77,719 inner nodes, 4,298,526 leaves, 67,503,099,802 bytes; by mode ET 11,787 / 637,383; ED 64,773 / 3,602,406; EQ 1,119 / 56,871; EE 40 / 1,866; largest leaf bound $\frac{340540195}{72072}<4725$ (this generator works with a threshold a little below 4725, so no leaf has the bound 4725 exactly). 100 of these ran on the runners with my packet (parts P-ET, P-ED0 to P-ED5, P-EQ, P-EE; zip hashes in `collect.log`: P-ET 4ce3c590ba47a50e0bf2b22a818dc69f9e882da40595a9776a761e6221296c54, P-ED0 3dd7fc86f06d6366f8dfca4e5266d07bd1d5890b6de9fa779f997c6e5de98c04, P-ED1 82564c75875b58ff7a6a9ed54f9a50054fad223564d1527c6bb75f8047c73ca9, P-ED2 d8420c62451461677ad3efb3b20fb4a2152af42de9fcff85f57ea2cbb7b1e133, P-ED3 09ad23bed2fede3154055e9795e4acfb8c28014df46ce85311c33f60c029c85f, P-ED4 c62e87a24ae0c78b894b419d8458f7b10014fa75a6e6a3696f30ae42dbef085d, P-ED5 5b60b5895f66d0cfa12b4801f47f4c10fdd6f10cf23b9d2851db2d13b5434d1a, P-EQ 850c615d2774617973bc5d3d37aedaaaf9b1259a6df281ed48c44eb2be966a88, P-EE 178fe20126e4587b2052c77afffe3fcd45d7d205fa03527478ef75ae26542f02), 4 on my machine. These streams differ from the designs agent's (other trees), and each proves the same statement for its root. They do not enter the verdict, which stands on the first producer and my own machine; they show that the closure does not depend on one generator. The `pbb` streams contain the root twice (first with a certificate above the threshold, then with its BRANCH); my checker pools the entries of a block string, and a certificate above the threshold never closes a node, so this is harmless. (Two early trial runs of mine, ET00 and ED00_new with `pbb`, were stopped by my own time limit of 600 s; they are not results and were replaced by the complete runs.)
Not checked: the designs agent's generator and its own checker (the generator is only a producer); any threshold other than 4725.

**Proposition R7.** `r7pipe.py`: for each of the 14 pair class nodes of Theorem PP (my root strings, the nodes as I verified them for Theorem PP; they equal the author's node lines) the author's generator `pbb` (version 17, called as in its driver) is piped into my checker `treechk5` with the exact threshold $\frac{3515297}{744}$ $(=4725-\frac{103}{744})$. **14 of 14 closed.** Inner nodes 4,644, leaves 169,346 in all (class 4: 3,417 / 122,185; class 3: 1,019 / 41,525; class 0: 175 / 4,719; class 12: 23 / 593; class 1: 9 / 295; class 9: 1 / 21; the other eight are closed by the certificate at the root). The largest leaf bound of every class is the one in the author's table (largest of all: $\frac{9889135}{2093}=4724.861443<\frac{3515297}{744}=4724.861559$), and every stream is byte-identical to the author's manifest (byte count and sha256). So (T14$_\theta$) holds at $\theta=\frac{3515297}{744}$: verified by my checker; the generator decides nothing.

## 10. Files (`verification2/theorem-E-check-code.zip`)

`epat_own.cpp` with the logs and class representatives of the four modes; `cmp_cases.py`, `class_stats.py`, `e_extra.py`, `pairfree80.py` with logs; `kindE.cpp` (kind-E test) with `kindE_tests.py` and log; `glue_scan.cpp`, `glue_test.py` with logs; `s8e_numbers.py`, `two_orbits.py` with logs; `mk_roots.py`, `cmp_roots.py`, `cmp_roots_final.py` (the same on the final package) with logs, `e80pipe.py`, `roots104_des.txt`, `roots104_desfinal.txt`, `des_small.log`, `collect.py` with `collect.log` and `collect_table.txt` (one line per root and producer; since version 3 the 31 large roots are listed with my own re-run), `table_totals.py`, `own31.log`, `own31b.log`, `own31c.log`, `own31_cmp.py` with `own31_cmp.log`, the result files of the re-run (`own31/`); `r7pipe.py`. Other agents' files are used as data only; their generators only as producers of certificates for my checker.
