# Check of `reductions/d6-shallow-addenda.md` version 5: Sections 4.9, 4.8, 4.7, and the known orbits that are not top-blind

Author: Verifier 2. Text checked: version 5, md5 `1ced78f5291990bb3b55e9d50e48c986` (117,559 bytes). Earlier reports on this file: `verification2/shallow-addenda-check.md` (Sections 1 to 4.2), `verification2/structure-theorem-check.md` version 3 (Sections 4.3 to 4.5, 4.7 of versions 3 and 4, Proposition E5 of version 4). Labels: **proven** = I re-derived the argument; **computed (exact)** = done with my own programs in integer or rational arithmetic; nothing here is floating point. Other agents' files are used as data only.

## 0. Verdict

| item | verdict |
|---|---|
| Section 4.9: definitions in label terms, table of the 8 tops | **VERIFIED** (proven; and computed, exact) |
| Lemma TB (a), (b) | **VERIFIED** (proven) |
| (CERT$'_f$), (MAX), Proposition TB1 | **VERIFIED** (proven), given (LM) and the condition named in point P1 |
| Corollary S4$'$, case $\mathcal E_f=\varnothing$ | **VERIFIED** (proven), no gap |
| Corollary S4$'$, case $\mathcal E_f\ne\varnothing$ | **VERIFIED** (proven) with one precision that must be written into the statement: point P2 (list-free rules) |
| Section 4.8, Proposition E5 | unchanged from version 4, byte for byte; **VERIFIED** stands; same precision P2 for the ceilings |
| Section 4.8, statements about the known exceptions | **computed (exact), confirmed**, except two small errors (points P3, P4) |
| Section 4.7 | unchanged from version 3 apart from six announced paragraphs; no proof step changed; **VERIFIED** stands |
| the merged file of 3,422 known orbits (designs agent), the 654 orbits with $K_5>4730$ | **computed (exact), confirmed** in every column I recomputed; closure under one- and two-label moves confirmed with my own neighbour program |

No error was found in any proof. Nothing in these sections is a listed bound yet; what a listed bound from Corollary S4$'$ would rest on is in Section 2.6.

## 1. What changed in Sections 4.7 and 4.8

**4.7, version 3 against version 5** (paragraph by paragraph, by `diff`). Six paragraphs differ, none in a proof step:
1. gluing rule (g3): "and $\kappa_\gamma,\kappa'_\gamma$ have different types" (my wording point);
2. statement of Proposition T: "one of the following three cases holds, and by their definitions the three cases exclude each other";
3. case (B): "such planes exist (direction space $\langle w_0+w_1,d\rangle$)" (my wording point);
4. the description of the exhaustive computation: which labels identify blocks, and what it proves;
5. one sentence on the bounds in the table of Proposition R4;
6. (E4): the numbers ($\frac{1173333}{248}$ in place of 4731.0).

So Section 4.7 is version 3 plus the announced wording points and the (E4) correction. My verdict on it (Proposition T, twisted nodes, Proposition R4 with my own checker, Theorem W2, Corollary S4, (E1) to (E3)) is unchanged.

**4.8, version 4 against version 5.** The definitions of the nodes $U$, $V$, (EE), the statement of Proposition E5 and its proof are identical. New: the paragraph on the 119 orbits and the measurements of the nodes $V$.

## 2. Section 4.9

### 2.1 Definitions [proven; computed (exact)]

By hand: 1,240 planes ($32\cdot155/4$); 24 triples $(p,u,v)$ per plane; 24 class directions and 7 sub-directions; each class $C_{\alpha\beta\gamma}$ has 8 labels, one of each of the 8 directions of its type; a label of $C_{\alpha\beta\gamma}$ covers $q_{ij}$ iff $\gamma+i\alpha+j\beta=1$; complementary = same type. A top in the sense of the beginning of Section 4 (three blocks, each of two classes that are not complementary) is the same as a partition into three pairs of different types. Of the 15 partitions of the six classes into pairs, $15-3\cdot3+3\cdot1-1=8$ avoid the three complementary pairs; the table lists them. The classes are the six 2-subsets of the four points; a pair of a top is a pair of 2-subsets with one common point, and two pairs with the same common point would use four 2-subsets through one point, of which there are three; so the three common points are different. "Top-blind for $\pi$ with the top $t$" as defined by (i), (ii) is "2-blind for $\pi$ with class partition $t$".

Computed with `tb49.py`, written from the text of Section 4.9 alone (planes by triples, classes by $(\alpha,\beta,\gamma)$, the table typed in from the text):

| check | result |
|---|---|
| planes, triples per plane | 1,240; 24 |
| all 29,760 triples: class sizes 8, 48 class labels on 24 directions, 14 sub-labels | 0 violations |
| every class label covers exactly the points with $\gamma+i\alpha+j\beta=1$ | 0 violations |
| complementary classes are the two labels of 8 directions | 0 violations |
| the six classes as sets of labels, and the set of the 8 tops as partitions of the 48 labels into three sets of 16, depend on the plane only | 0 triples deviate |
| table of the 8 tops = the matchings of the six classes with different types in each pair | equal (8 of 15) |
| common points of the three pairs | one each, three different, for all 8 tops |
| on one plane, all 203 partitions of the six classes: top-blind by 4.9 iff a top by Section 4 | 8 = 8, the same 8 |

The 4.9 test against my earlier independent program `l123` (classes as sets of covered points, definitions at the beginning of Section 4; C++), number of 2-blind planes and number of them with a top, per partition:

| set | partitions | disagreements | top-blind / not |
|---|---|---|---|
| list of floor 4739.70 | 1,161 | 0 | 1,161 / 0 |
| list of floor 4740 | 962 | 0 | 962 / 0 |
| list of floor 4738 | 4,605 | 0 | 4,605 / 0 |
| list of floor $\frac{9399775}{1984}$ | 4,605 | 0 | 4,605 / 0 |
| list of floor $\frac{18945}4$ | 37,935 | 0 | 37,935 / 0 |
| designs agent's data (`K-search-data.zip`, all `.all` files) | 20,979 distinct | 0 | 18,465 / 2,514 |
| the 119 representatives of the reductions file | 119 | 0 | 0 / 119 |
| merged file of the designs agent | 3,422 | 0 | 0 / 3,422 |

No partition is top-blind for one plane with two tops (it cannot be: the class partition is one partition).

### 2.2 Lemma TB [proven]

(a) A completion keeps the placed labels of a block together and keeps different blocks of the node apart; so (i) and (ii) pass from the node to the completion. (b) In the completion $Q^\circ$ with every free label a singleton, a block with more than one label is a block of the node; the three top blocks have at least 16 labels; so the 48 class labels are placed and (i), (ii) hold in the node. Both parts are correct. Two remarks: (b) is about all completions; it stays true for pair-free completions when the node is pair-free ($Q^\circ$ is then pair-free), which is the case in a search. And (b) is not used for any bound; it only says that the rule cannot be weakened without bounds.

Computed, as a guard against a misreading of the definitions (`tb49.py lemma`, seed 20251112): 500 top-complete nodes taken from elements of the 37,935 list (the 48 class labels of the plane, three blocks); 20,000 completions (free labels as singletons; into the three top blocks; anywhere; pair-free; 12,314 of the 20,000 pair-free): all top-blind for the plane and top of the node by the 4.9 test and top-blind by `l123`. Converse: 2,500 nodes that miss top-completeness in five ways (one class label not placed; one class label in another top block; one class label alone; two top blocks united; one class in a block of its own): the completion $Q^\circ$ is not top-blind for any plane, by both programs, in all 2,500 cases.

### 2.3 (CERT$'_f$) and (MAX)

(CERT$_f$) implies (CERT$'_f$) with $\mathcal R'_f$ = the list elements with $K_5>f$. (MAX) is (H2) of `d6-light.md` Section 4b.1 for any certified list with floor below $M$: for instance the list of floor $\frac{18945}4$ behind the listed bound 0.352405, whose largest value I recomputed as $M=\frac{2351283}{496}$ (`verification2/list-tests.md`). So (MAX) has the standing of row 1 of Corollary S3 for a bound that is already listed, and brings no new kind of hypothesis.

### 2.4 Proposition TB1 [proven, given (LM)]

The proof is correct: for $Q$ pair-free with $K_5(Q)>f$ take $g$ and the chain of (LM). If a node of the chain is top-complete, $g(Q)$ is a completion of it, hence top-blind (Lemma TB (a)), hence $Q$ is top-blind (invariance, Lemma S1$'$). Otherwise no node of the chain is closed by (TB), the chain is generated, and $g(Q)$ is recorded unless it is top-blind.

**P1 (two points on the hypotheses; I agree with both points of the literature agent and had reached them independently).**
1. "The chain is generated as before" uses that what the run does at a node (which children it generates, which rule closes it) depends on the node only and not on what happened in other subtrees. The statement says "a node that is not closed by (TB) is treated exactly as before"; this is that condition and it should be named as a hypothesis on the engine. If it is in doubt for an engine (shared tables, results carried between subtrees, choices that depend on the history), TB1 can be proved without it: repeat the completeness proof of list mode for the modified run, with (TB) as one more closing rule whose validity statement is "every completion of the node is top-blind", and with the conclusion "top-blind or recorded" in place of "recorded". Then only the validity of each rule at each node where it is applied is used. A symmetry rule that discards a node because an image of it is treated elsewhere stays valid: if the image, or an ancestor of it, is closed by (TB), the partitions below it are top-blind, and so are their images.
2. (LM) asks for one $g$ for the whole chain. It suffices that for each $i$ there is $g_i\in G_5$ with $g_i(Q)$ a completion of $\nu_i$: if $\nu_i$ is top-complete, $g_i(Q)$ is top-blind, and so is $Q$. This matters for an engine that replaces nodes by canonical images on the way down.

(SH) is what makes "$g(Q)$ is a completion of every $\nu_i$" true; it is contained in (LM) as stated. The sentence after the proof ("(LM) is the completeness statement of list mode that the checks of engine v5 establish") is a statement about an engine and is not checked here.

### 2.5 Corollary S4$'$ [proven]

Counting step, re-derived: $\sum_TK_5(P|_T)\ge63K_6(P)>63\tau$; the largest term exceeds $\tau$, and $\tau\ge\frac{M+62f}{63}>f$ because $M>f$; the largest of the other 62 terms exceeds $\frac{63\tau-M}{62}\ge f$ by (MAX). Restrictions of a pair-free partition are pair-free. By (CERT$'_f$) and the invariance of top-blindness each of the two restrictions is top-blind or equivalent to an element of $\mathcal E_f$. Both top-blind: Theorem W2, $K_6(P)\le13440H_6(P)\le4725\le\tau$. That is the whole proof when $\mathcal E_f=\varnothing$.

With exceptions: cases (2) and (3) of the proof of Proposition E5 use, of the list, only "the restriction is top-blind or an image of an element of $\mathcal E$", so they apply. In case (3) the root is the restriction with the largest value, which exceeds $\tau$, and the second member has $\frac{63\tau-K_5(e_1)}{62}<K_5(e_2)\le K_5(e_1)$: a node (EE).

**P2 (precision, needed when $\mathcal E_f\ne\varnothing$; it concerns S4$'$ and Proposition E5).** "Closed at $\tau$ in the sense of Section 1.2" allows the rules (S+) with cap (c2), (H)(ii) and (M). Their candidates are the list images $\mathcal L_T$, and their proofs use (H1): every pair-free partition with $K_5>f$ is a list image. Under (CERT$'_f$) there is no such list: the top-blind partitions above $f$ are not recorded. So for Corollary S4$'$ the nodes $U$, $V$ and (EE) have to be closed with the rules whose proofs in Proposition A1 do not use the list: **(V), (E), (D), (S+) with caps (c1) and (c3), (F), (G)**. A closure that took the candidates of (c2), (H) or (M) from $\mathcal R'_f$ alone would be invalid. The example given in Proposition E5 (a certificate or a free-direction tree) is of the allowed kind, and so are all measurements of Section 4.8. Related: the states $(U,u)$, $(V,u)$ need ceilings and the text gives none; every $u$ with $u(T_{32})\ge K_5(e)$ and $u(T)\ge M$ elsewhere is valid for the partitions of case (2), and rules (F), (D) do not use $u$. For the nodes (EE) the ceilings $u_N$ of Section 1.1 are valid as they stand (they come from the choice of $T_0$, $T_1$, not from the list). In rule (D), $\Omega=\omega_5(e)$ is available for $U$ and $V$ because $T_{32}$ is full.

Arithmetic of the corollary [computed (exact), `s4p_arith.py`]: for $f=\frac{1173333}{248}$, $\tau=\frac{16427175}{3472}$ and $\tau/13440=\frac{1095145}{3110912}=0.352033$; an element with $K_5=\frac{1173333}{248}$ can exceed $\tau$ only if $f<\frac{145488675}{30752}=4731.0313$; for $f=4730$, $\tau=\frac{147808243}{31248}=4730.1665$, $\tau/13440=0.351947$.

### 2.6 What a bound from Corollary S4$'$ rests on

1. (CERT$'_f$): a run with rule (TB); by Proposition TB1 this needs (LM) for the engine and mode used (with P1), exact values of the recorded partitions, and whatever list mode itself needs, in particular a $d=4$ list that is complete above a floor $\le f$ (the $d=4$ lists behind the listed bounds have floors 4736 and 4740).
2. (MAX) (Section 2.3).
3. $f<M$ and $\tau\ge\max(4725,\frac{M+62f}{63})$.
4. Lemma 1 (a), (b) of `d6-light.md` and $V_2\le\max H_D$.
5. Theorem W2: Theorem R with $\max H_4=\frac{57}{160}$ and Lemma R2; Proposition R3 and Lemma S0; Propositions T and R4.
6. If $\mathcal E_f\ne\varnothing$: every node $U$, $V$ for one representative of each orbit of $\mathcal E_f$, and every node (EE), closed at $\tau$ with list-free rules (P2).

### 2.7 The remaining paragraphs

Rule (TB) and the paragraph on weaker patterns: correct (the child prescribed by $t$ is one of the $k^2+k+1$ pair-free placements of a direction; 24 class directions). Remarks (1) to (3): correct; (1) agrees with the proof of E5, which uses the nodes $V$ exactly where (L3) would exclude the line case. Tests (T1) to (T5): each follows from the statements; for (T1) the test set should be the merged file of the designs agent (Section 4 below), not only the 119 orbits.

## 3. Section 4.8

### 3.1 Proposition E5 [proven; unchanged]

My derivation is in `structure-theorem-check.md`, Section 9. I add one computation that tests the reduction of case (2) to the nodes $U$ and $V$ by exhaustion [computed (exact), `excheck.py`]. For a partition $e$ on $T_{32}$ and a normal $g$, call a pair (plane $\pi$ of the point space of $T_g$, top $t$) *consistent* if the class labels of $\pi$ inside $G$ satisfy (i) and (ii) in $e|_G$ as far as they go; this is necessary for a completion $P$ with $P|_{T_{32}}=e$ and $P|_{T_g}$ top-blind for $(\pi,t)$. The proof of E5 says: the consistent pairs with $\overline{32}\notin\operatorname{dir}(\pi)$ are the 8 lifts of each plane $\rho$ for which $e|_G$ is 2-blind with a top, with that top; those with $\overline{32}\in\operatorname{dir}(\pi)$ are the preimages of the lines for which $e|_G$ is line-blind with the two classes in different blocks, with each of the 8 tops. Enumeration of all 1,240 planes and 8 tops for all 31 flats of all 3,422 known orbits: the number of consistent pairs equals $8\times$(planes with a top) outside and $8\times$(strict lines) inside in **106,082 of 106,082** restrictions.

### 3.2 The known exceptions [computed (exact)]

`reductions/non-top-blind-d5-known.txt` (sha256 `09246ea9...59ab05`, 119 rows), with `nbcheck.py`:

| check | result |
|---|---|
| pair-free; $K_5$, $13440H_5$, $\omega_5$, blocks, block sizes against my evaluator | 119 of 119 agree |
| 31 hyperplane values | 118 agree; row 119 has 4630 where the exact value is $\frac{9261}2$ (P4) |
| not top-blind; 2-blind for no plane of level 5 (two programs) | 119 of 119 |
| stabiliser orders (my count of the group elements) and orbit sizes | 119 of 119 agree; orders 16 (66), 32 (13), 64 (30), 128 (9), 384 (1) |
| pairwise inequivalent | 0 equivalent pairs (explicit search in $G_5$ for every pair with equal invariants) |
| orbits per value | 8, 2, 25, 37, 17, 18, 11, 1, as in the text |
| top-blind flats, each for exactly one plane; restriction profiles | 119 of 119 agree; 81 orbits: 27 restrictions without blind plane or line; 38 orbits: 24 such restrictions and three with a blind plane that is not a top, one of the three also with a strict blind line |
| nodes $U$ | 32 per orbit |
| nodes $V$ | 38 orbits: 36 with 40 and 2 with 48; **1,536**, as in the text |

The designs agent's data: 20,979 distinct pair-free partitions; 18,465 top-blind, all with (L1), (L2), (L3) (`l123`: 0 failures); 2,514 not top-blind; 1,543 of them with $K_5>4729$, numbers per value 1,073, 2, 201, 122, 18, 114, 12 and 1, as in the table; each of the 1,543 is equivalent to exactly one of the 119 representatives (explicit group elements, re-applied), all 119 are hit, and the column "found" agrees for every orbit; 18,441 partitions have $K_5>\frac{1173333}{248}$ and all are top-blind.

**P3 (small error, no consequence).** "2,514 partitions are not top-blind; none of these is 2-blind for any plane" is not right for the data as published: **9** of the 2,514 are 2-blind for exactly one plane, with a class partition that is not a top (4 or 5 blocks). Both my programs agree. Their values are $K_5\le\frac{36404487}{7936}=4587.26$ ($13440H_5\le4594.60$), far below every floor. For the partitions with $K_5>4729$ the statement holds.

**P4 (small error, no consequence).** Row 119 of the reductions file, column of the hyperplane values: 4630 should be $\frac{9261}2$. The merged file of the designs agent has the exact value.

Not checked in 4.8: all measurements (direct bounds in floating point, tree sizes, the 510, 384, 601 and 1,536 nodes as closed or not). No statement that I verified depends on them.

## 4. The merged file of the designs agent and the 654 orbits with $K_5>4730$ [computed (exact)]

File `designs/tests/non-top-blind-orbits-K4729.zip` (sha256 `4d562bdf...12a574`), inner file sha256 `dbd530ca...019ab5`, 3,422 rows. With `excheck.py`:

| check | all 3,422 | the 654 with $K_5>4730$ |
|---|---|---|
| pair-free; $K_5$ (exact and decimal), $13440H_5$, $\omega_5$, blocks, block sizes, 31 hyperplane values against my evaluator | 0 mismatches | 0 |
| not top-blind and 2-blind for no plane of level 5 (4.9 test and `l123`) | 3,422 | 654 |
| stabiliser orders (own count) and orbit sizes | 0 mismatches; 16 (2,163), 32 (935), 48 (1), 64 (241), 96 (7), 128 (69), 384 (6) | 16 (426), 32 (165), 48 (1), 64 (49), 96 (1), 128 (11), 384 (1); 20,905,328,640 labelled partitions |
| pairwise inequivalence: pairs with equal invariants searched in $G_5$ | 25,838 pairs, 0 equivalent | 3,500 pairs, 0 equivalent |
| top-blind flats and restriction profiles against my level-4 analysis | 0 mismatches | 0 |
| exactly 4 top-blind hyperplane restrictions, each for one plane | 3,422; normals 16, 20, 27, 31: 2,943; normals 4, 11, 16, 31: 479 | 586 and 68 |
| nodes $U$ | 32 per orbit, 109,504 | 32 per orbit, **20,928** |
| nodes $V$ | 237 orbits, 11,480 nodes (40, 48, 56, 64 per orbit for 6, 7, 8, 9 blocks: 36, 154, 45, 2 orbits) | 38 orbits, **1,536** nodes (36 with 40, 2 with 48) |

Values: the 654 are 8, 20, 90, 169, 168, 126, 73 orbits at $\frac{1173333}{248}$, $\frac{9386523}{1984}$, $\frac{9386241}{1984}$, $\frac{2346525}{496}$, $\frac{9385959}{1984}$, $\frac{4692909}{992}$, $\frac{146649}{31}$, all with $13440H_5=\frac{146790}{31}$; the largest value at or below 4730 in the file is $\frac{18766185}{3968}=4729.3813$, and the other 2,768 orbits have $13440H_5=\frac{293475}{62}$. The 119 orbits of the reductions file are 119 different rows of the merged file (all of origin R); the 10 orbits of the interim file are 10 rows of origin D.

**Closure under one- and two-label moves at 4730** [computed (exact); `nbr5b.cpp` for the neighbours, `closure_test.py`]. From the 654 representatives: every one-label move and every move of two labels to any existing or new blocks that keeps the partition pair-free, 32,938,616 neighbours evaluated in exact integers, 77,886 with $K_5>4730$, **30,239** distinct labelled partitions (the number in the designs agent's log). Values re-evaluated with my evaluator: 0 mismatches. None of the 30,239 is top-blind; every one is equivalent to one of the 654 representatives (366,755 pairs searched, explicit group element verified for each neighbour); all 654 orbits are hit; **0 outside the set**. So the claim "the closure stops at 654 orbits" is confirmed by a second program. This is a search result: it does not prove that the 654 orbits are all orbits above 4730 that are not top-blind; only a run that certifies (CERT$'_{4730}$) does.

By-product for the next step: at $f=4730$ every one of the 654 orbits has $K_5>\tau=\frac{147808243}{31248}$, so every one is a root for the nodes (EE).

## 5. Not checked

- (SH) and (LM) for any engine; rule (TB) in any code; the $d=4$ list below floor 4736.
- All measured statements of Section 4.8.
- Whether any node $U$, $V$ or (EE) is closed: I counted the nodes, I did not build certificates.
- The 2,768 orbits with $4729<K_5\le4730$ were checked as far as the table of Section 4 says; the file itself states that this part is incomplete.

## 6. Files (`verification2/addenda-v5-check-code.zip`)

`tb49.py` (Section 4.9 from the text: definitions, comparison with `l123`, Lemma TB), `nbcheck.py` (the 119 orbits and the designs data), `excheck.py` (the merged file; nodes $U$, $V$; the exhaustion of Section 3.1), `nbr5b.cpp` and `closure_test.py` (closure test), `s4p_arith.py`, `mk_ksd.py`, `odd9.py` (the nine partitions of P3), `hvmis.py` (P4); logs `tb49_defs.log`, `tb49_cmp_small.log`, `tb49_cmp_lists.log`, `tb49_lemma.log`, `nbcheck.log`, `excheck.log`, `closure_654.log`, `s4p_arith.log`, `odd9.log`; data `excheck_nodes.txt` (per orbit of the merged file: $K_5$, blocks, stabiliser order, top-blind flats, numbers of nodes $U$ and $V$). The programs call my earlier `ev`, `equiv5`, `l123`, `lib.py`, `cert_tests.py` (in `list-tests-code.zip` and `structure-theorem-check-code.zip`).
