# Check of the shallow search: `reductions/d6-light.md` Sections 4a and 4b (Theorems 5 and 9)

Checker: Verifier 2 (independent of the author; no code shared). Everything reported as computed is exact (integers and rationals). Code and logs: `verification2/shallow-search-check-code.zip`.

Versions. Checked in full: version 6 (80,028 bytes, md5 `2b6b83d9…`). Carried over to version 7 (83,309 bytes, md5 `40b0c86a…`) by a line diff: version 7 differs from version 6 in the header line, one sentence added to the Rule of Section 4b.3, the pointer in item 3 of 4b.3, clause (T) of Theorem 9 with its proof, the start-up assertion in 4b.6, and the change list at the end of 4b.7. Section 4a is identical in the two versions. Test vectors: `reductions/d6-direct-bound-vectors.txt` (60,600 bytes).

## 1. Verdict

**No error and no gap in Sections 4a and 4b.** Every statement was re-derived by hand; the numerical tests of Section 5 agree with it.

| Item | Subject | Verdict | Basis |
|---|---|---|---|
| 1 | Theorem 9: counting step, the two normalisations with non-strict ties, range of required second members, roots | **VERIFIED** | proof re-derived (3.1); toy end-to-end test (5.5) |
| 2 | Private blocks: all partial injections are separate required nodes; nothing about block identity is undecided at a node; (N1) to (N3) hold | **VERIFIED** | proof re-derived (3.2); the broken variant without identifications loses partitions (5.5) |
| 3 | Symmetry: reduction by $\Gamma(Q_0)$ as a group acting on nodes, with non-strict ties; the 64 maps | **VERIFIED** | proof re-derived (3.3); toy run with the reduction loses nothing (5.5) |
| 4 | Sum test (S) | **VERIFIED** | proof re-derived (3.4); cap inequality tested on 2,474,660 caps, 0 violations (5.6) |
| 5 | Direct bound (D), Theorem 5 in integers, checks of 4a.4, $\Omega$ | **VERIFIED** | proof re-derived (4); the 11 vectors with my own checker and with the author's (5.1); own brute force over all completions (5.2) |
| 6 | Remark (iii): a run at $\tau_0$ proves every $\tau\ge\max(\tau_0,\max\beta)$ | **VERIFIED** | proof (3.5) |
| 7 | Threshold arithmetic | **VERIFIED** | computed (5.3) |
| 8 | Toy end-to-end test with broken variants | done: the correct search loses nothing in 10 settings; six of the eight broken variants lose partitions or close a node that contains a counterexample | 5.5 |
| | Version 7: clause (T), the 94-label rule, the start-up assertion | **VERIFIED** | 3.6 |
| | Propositions 6, 7, 8; integer form of test 4; count formula of 4b.6 | **VERIFIED** | proofs; computed checks (5.3, 5.4) |

Remarks (none is a gap):

- R1. Theorem 9 proves a bound only together with: (CERT$_f$) for the list actually loaded; the hypothesis $63\tau\ge M+62f$; and a program that satisfies the list of Section 6 below. None of these is part of the document, and none was checked here.
- R2. `pb_check.py` is described as "integers and fractions only"; it imports numpy (integer arrays). With the sizes that occur ($N\le126\,KW$) no overflow is possible, so this affects nothing, but the description should say so.
- R3. Two of my broken variants did not fail in the toy (5.5): "second member only above $\tau$" and "bound of the node without identifications reused for the node with identifications". Both are unsound in general; the toy data simply contain no case where it shows. The rules that forbid them are proven, not merely tested.

## 2. What the statements are, as I read them

- **Theorem 5 (4a.2).** Node: a block string in which every direction is fully placed or free. Completion: any partition of all labels whose restriction to the placed labels has exactly the node's blocks. For integers $W\ge1$, $w_a^\pm(z)$ with (C1) $0\le w\le W$ and (C2) $\sum_{a\in F}w_a^{\sigma_a(x)}(z)\le W\,g_z(x)$ for all $z,x$: $13440H_d(P)\le3360+\frac{13440N}{4nKW}$ for every completion $P$, pair-free or not, with $N=2W\sum_zP^*_z+|F|KW-\sum_a\min_oL_a(o)$, the minimum over all $k(k-1)+2k+1$ placements.
- **Theorem 9 (4b.5).** Assume (CERT$_f$), $M=\max(f,\max K_5)$, $63\tau\ge M+62f$. If for every root $Q_0$ (list orbit with $K_5>\tau$, placed on $T_{32}$) and every two-member node $\nu$ (a partition of the 94 labels of $T_{32}\cup T$ with $\nu|_{T_{32}}=Q_0$, $c=\nu|_T$ a list image, $\frac{63\tau-K_5(Q_0)}{62}<K_5(c)\le K_5(Q_0)$) some image $g(\nu)$, $g\in\Gamma(Q_0)$, is closed by (S) or (D), then $K_6(P)\le\tau$ for every pair-free level-6 $P$, hence $V_2\le\tau/13440$.

## 3. Theorem 9: the proof, step by step

**3.1 Counting and normalisations (item 1).**
- $\tau\ge f$: from $63\tau\ge M+62f$ and $M\ge f$.
- Root. For pair-free $P$ with $K_6(P)>\tau$, Lemma 1(b) gives $\sum_{T'}K_5(P|_{T'})>63\tau$. A hyperplane $T_0$ with the largest $K_5$ has $K_5>\tau\ge f$, so by (CERT$_f$) its restriction is an image of a list representative $Q_0$ with $K_5(Q_0)>\tau$. Hence "roots = list orbits with $K_5>\tau$" is enough. $G_6$ is transitive on hyperplanes and the maps preserving $T_{32}$ induce all of $G_5$ on it (checked: linear part, the functional $a\cdot x_0$ restricted to $T_{32}$, and $\varepsilon$ give exactly the maps $(a,b)\mapsto(A'a,b+\ell(a)+\varepsilon)$), so $P$ can be moved to have $P|_{T_{32}}=Q_0$ with all 63 values unchanged up to a permutation.
- Second member. $T_1$ = one of the other 62 with the largest $K_5$, $c=P|_{T_1}$: $63\tau<K_5(Q_0)+62K_5(c)$, so $K_5(c)>\frac{63\tau-K_5(Q_0)}{62}\ge\frac{63\tau-M}{62}\ge f$, using $K_5(Q_0)\le M$ (H2) and the hypothesis on $\tau$. So $c$ lies in the certified list, and list elements at or below $f$ are never needed. $K_5(c)\le K_5(Q_0)$ by the choice of $T_0$.
- Ties. $T_0$ and $T_1$ are *some* maximal hyperplanes. The required set contains every $c$ with $K_5(c)\le K_5(Q_0)$, non-strictly, including candidates of the root's own orbit, and $\mathcal P(\nu)$ is defined with non-strict inequalities. So $P\in\mathcal P(\nu_P)$ for $\nu_P=P|_{T_{32}\cup T_1}$ whichever maximal hyperplanes are chosen. Correct.
- The lower limit in (c) is $\ge f$; replacing it by anything smaller only adds nodes.

**3.2 Private blocks (item 2).** Let $G=T\cap T_{32}$. In a node, $\nu|_G$ is the restriction of both $Q_0$ and $c$, so the blocks of $c$ and of $Q_0$ that meet $G$ are matched bijectively. For a private block $D$ of $c$ in the block $X$ of $\nu$: $X\cap\mathrm{labels}(T)=D$; if $X$ meets $T_{32}$ it does so in one block $E$ of $Q_0$, and $E$ has no label of $G$ (such a label would lie in $D$). A non-private block of $c$ cannot meet a private block of $Q_0$ for the same reason. Two private blocks of $c$ lie in different blocks of $\nu$. Conversely every partial injection from the private blocks of $c$ to those of $Q_0$ gives a partition of the 94 labels that restricts to $Q_0$ and to $c$. So the nodes over $c$ are exactly the partial injections, each is required (a counterexample can realise any of them), and each is a different block string. A node is a complete partition of the 94 placed labels; the 32 other labels belong to 16 free directions. So (N1), (N2) hold, and "$P$ is a completion of $\nu$" is "$P$ restricted to the 94 labels is $\nu$": (N3). Blocks consisting only of free labels are the new blocks of Theorem 5.

**3.3 Symmetry (item 3).** For $g\in\Gamma(Q_0)$: $g(\nu)$ restricts to $g(Q_0)=Q_0$ on $T_{32}$ and to $g(c)$ on $g(T)\ne T_{32}$, a list image with the same $K_5$, so $\Gamma(Q_0)$ acts on $\mathcal N(Q_0)$. It maps $\mathcal P(\nu)$ onto $\mathcal P(g\nu)$, because $g$ fixes $T_{32}$, permutes the other 62 hyperplanes and preserves every $K_5$; the non-strict inequalities are preserved. So one node per orbit suffices. The 64 maps: $a\mapsto a\oplus\mathrm{bit}_5(a)v$ is linear and invertible, the translation is $x_0=32\varepsilon'$; they are the only elements of $G_6$ fixing every label of $T_{32}$ (a functional plus constant vanishing on all of $T_{32}$ forces $\varepsilon=0$ and $x_0\in\{0,32\}$); $T_w\mapsto T_{w\oplus32(v\cdot w)}$ for $w<32$. Hence the 62 hyperplanes pair up over the 31 flats, and the 32 maps with $v\cdot w=0$ act on the nodes at $T_w$.

**3.4 Sum test (item 4).** For $P\in\mathcal P(\nu)$ and $T'\notin\{T_{32},T\}$, $c''=P|_{T'}$ is pair-free. If it is not a list image, $K_5(c'')\le f$ by (CERT$_f$). If it is, then $K_5(c'')\le K_5(c)$ by the definition of $\mathcal P(\nu)$ and $c''$ induces on every set of placed labels of $T'$ the partition that $\nu$ induces, so it is one of the $c'$ of the inner maximum. With Lemma 1(b): $63K_6(P)\le K_5(Q_0)+K_5(c)+\sum\mathrm{cap}\le63\tau$. The proof needs the inner maximum over **all** list images consistent with the node on $S_{T'}$, the non-strict comparison $K_5(c')\le K_5(c)$, and the maximum with $f$.

**3.5 Remark (iii) (item 6).** For $\tau\ge\tau_0$: the roots at $\tau$ are among the roots at $\tau_0$; the lower limit in (c) increases with $\tau$, so the required nodes at $\tau$ are among those at $\tau_0$; the caps do not contain $\tau$, so (S) at $\tau_0$ implies (S) at $\tau$; (D) holds at $\tau$ when $\beta(\nu)\le\tau$; and $63\tau\ge M+62f$ persists. Correct.

**3.6 Version 7.** Clause (T): with $T_0$ chosen as a member hyperplane whose orbit is first in an order that puts larger $K_5$ first, $T_0$ has the largest $K_5$ among members and therefore among all hyperplanes (non-members have $K_5\le f$), no member has an orbit strictly before the root's, the second member is a member, and $g\in\Gamma(Q_0)$ preserves the orbit of every restriction. Correct. The added sentence of 4b.3 (the canonical form is that of the 94-label node) is correct and needed: an element of the root's stabiliser permutes the root's blocks, hence the targets of the identifications. The start-up assertion is exactly the hypothesis used in Step 2.

## 4. Theorem 5 and Section 4a (item 5)

- (1), (2): the number of kept labels covering $x$ is $\frac12|U|+\frac12\hat f_U(x)$ with $(a,1)\mapsto+\chi_a$, $(a,0)\mapsto-\chi_a$; a free direction with both labels kept contributes 0. Correct.
- Pointwise step: $\sum_As_a\chi_a(x)=|A|-2|A^-|$ and $\sum_Aw_a^{s_a}(z)\le Wg_z(x)+W|A^-|$ by $w\ge0$, $w\le W$ and (C2). Correct; (C1) is used here and cannot be dropped.
- Expectations: the five cases give $e_a=\frac12-\frac{L_a(o)}{2KW}$ for the four placement types (I recomputed each coefficient: 4, 2, 2, 1), and $e_a=0\le\frac12-\frac{L_a(*,*)}{2KW}$ when both labels are in one block, because (C2) at a maximiser of $P_z$ forces one of the two weights to vanish, so $L_a(*,*)\le KW$. Hence the bound holds for **every** completion, pair-free or not, and for every way of sharing new blocks. $z$ is uniform because the $k$ blocks of the node lie in $k$ different blocks of the completion: this is where (N3) is needed, and why a bound computed for one identification says nothing about another.
- Constants: $\frac{13440}{4\cdot126}=\frac{80}3$; $0\le N\le126\,KW$ at level 6.
- Proposition 6 (root alone: only the trivial bound, $\frac{31}{63}13440H_5(Q_0)+2560=4895$ at the end point): correct.
- Test 4 and Proposition 7: $K_6(P)\le B-\kappa_6\Omega$ for every pair-free $P$ contained in the node, with $\Omega=0$ or the largest exact $\omega_5$ of a complete hyperplane (inheritance, Theorem 1 of `d6-feasibility.md`). At a two-member node $\Omega=\max(\omega_5(Q_0),\omega_5(c))$. Integer form $q\,v\,(624960KW+4960N)-103\,u\,q\,KW\le186\,KW\,v\,p$: re-derived, and tested (5.3).
- Proposition 8 (complete hyperplanes $=32/|F|$; test 2 closes a clamped node when $\tau\ge f+\frac{32}{63|F|}(M-f)$): correct.
- The six checks of 4a.4 are the right ones and are sufficient: they are precisely the hypotheses of the theorem plus exact evaluation of $N$ and of the comparison.

## 5. Numerical tests

**5.1 Test vectors.** My checker `db_check.py` (Python integers, written from Section 4a.2) on `d6-direct-bound-vectors.txt`: vectors 1 to 8 satisfy (C1) and (C2), and my $\sum_zP^*_z$, $N$ and exact bound equal the stated ones ($4895$, $\frac{85055}{18}$, $4725$, $\frac{467780}{99}$, $4735$, $4725$, $4735$, $4725$); vector 9 violates (C2) only; vector 10 violates (C1) only; vector 11 is a valid certificate with a wrong stated $N$ (correct $N=3459584$). 11 of 11 as the file expects. The author's `pb_check.py` gives the same 11 verdicts on my machine.

**5.2 Theorem 5 against brute force (own code on both sides).** Certificates from my own program `dbound.cpp` (unit packings with a simple fictitious play, 0, 1, 4 and 16 rounds); every certificate re-checked by `db_check.py`; true maximum from `ev.cpp` over all completions.

| Level | Nodes | Completions enumerated | Certified bounds | Bound below the true maximum | Bound equal to it | Bound below the trivial bound |
|---|---|---|---|---|---|---|
| 3 | 1,500 random (1 to 3 free directions, 1 to 4 blocks, pair-free or not) | 5,070,585 | 6,000 | **0** | 4,225 | 1,509 |
| 4 | 500 random (1 to 3 free directions, 1 to 5 blocks) | 573,784 | 2,000 | **0** | 1,388 | 660 |

All 8,000 certificates were re-checked by `db_check.py`: 0 mismatches. The completions include those that are not pair-free and those that share new blocks.

Level 6: 4,240 nodes cut from the 330 planted level-6 partitions (2,885 with two placed hyperplanes and 16 free directions, 1,355 with three and 8 free). The source partition is a completion of the node, so a valid bound cannot be below its $13440H_6$. Bound below the source value: **0**; equal to it: 1,199; 72 of the certificates re-checked by `db_check.py`, 0 mismatches. (My certificates use 16 rounds only; the excess over the source value goes up to 48.3 with two hyperplanes and 25.8 with three. This says nothing about how tight a good certificate is.)

**5.3 Arithmetic.** Thresholds $\frac{M+62f}{63}$ with $M=\frac{2351283}{496}$: $f=4739.70\to\frac{246844229}{52080}=4739.7125$; $f=\frac{18803685}{3968}\to\frac{65813263}{13888}=4738.8582$; $f=4738\to\frac{148054259}{31248}=4738.0395$; $f=\frac{37599099}{7936}\to\frac{131598037}{27776}=4737.8326$; $f=\frac{18945}4\to\frac{49333481}{10416}=4736.3173$; $f=\frac{9395193}{1984}\to\frac{98651183}{20832}=4735.5599$. All six equal the table of 4b.7. Integer form of test 4 against its rational definition: 200,000 random cases, 0 mismatches. Proposition 8 on 146,696 random sets of normals: 0 violations.

**5.4 Count formula of 4b.6**, one level pair lower (level 4 from level-3 partitions, all 2,688 maps enumerated): 60 cases, 54 with a non-zero count, 0 mismatches.

**5.5 Toy end-to-end test of Theorem 9** (`toy_shallow.py`). Level 3 (14 labels, 7 hyperplanes, root on $T_4$) from lists of level-2 partitions; $K_3=13440H_3-k_3\omega_3$, $K_2=13440H_2-(k_3+160)\omega_2$; condition $7\tau\ge M+6f$; nodes are partitions of the 10 labels of two hyperplanes with 2 free directions; (S) and (D) literally as in 4b.4, with certificates from `dbound.cpp`. Ground truth: all 65,766,991 pair-free partitions of level 3 (brute force of my earlier report), so the set $\{K_3>\tau\}$ is known completely.

Tested for every setting: (i) no node closed by (S) or (D) contains a partition of $\mathcal P(\nu)$ with $K_3>\tau$; (ii) for every $P$ with $K_3>\tau$ and $T_4$ maximal, and **every** choice of a maximal second hyperplane, the node $P|_{T_4\cup T_1}$ is among the processed nodes (in the variant with symmetry reduction: one of its 8 images).

| $k_3$ | $f$ | $\tau$ | list | roots | nodes | closed by (S) | by (D) | open | partitions with $K_3>\tau$, $T_4$ maximal | (partition, second hyperplane) pairs | closed nodes with a counterexample | required nodes missing | lost | same with symmetry reduction: nodes / unsound / missing / lost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40 | 4710 | 4849 | 53 | 53 | 160,038 | 2,160 | 112,158 | 45,720 | 768 | 2,304 | 0 | 0 | 0 | 20,937 / 0 / 0 / 0 |
| 40 | 4710 | 4814 | 53 | 53 | 160,038 | 0 | 43,500 | 116,538 | 4,096 | 6,720 | 0 | 0 | 0 | 20,937 / 0 / 0 / 0 |
| 40 | 4380 | 4755 | 83 | 53 | 163,206 | 0 | 2,976 | 160,230 | 54,400 | 155,136 | 0 | 0 | 0 | 21,489 / 0 / 0 / 0 |
| 40 | 4875 | 4899 | 8 | 8 | 768 | 0 | 576 | 192 | 0 | 0 | 0 | 0 | 0 | 96 / 0 / 0 / 0 |
| 40 | 4710 | 4850 | 53 | 53 | 160,038 | 2,160 | 113,550 | 44,328 | 0 | 0 | 0 | 0 | 0 | 20,937 / 0 / 0 / 0 |
| 0 | 4720 | 4799 | 53 | 53 | 160,038 | 0 | 5,876 | 154,162 | 41,728 | 101,376 | 0 | 0 | 0 | 20,937 / 0 / 0 / 0 |
| 0 | 4400 | 4755 | 83 | 53 | 163,206 | 0 | 2,760 | 160,446 | 153,280 | 632,640 | 0 | 0 | 0 | 21,489 / 0 / 0 / 0 |
| 100 | 4695 | 4755 | 53 | 53 | 160,038 | 0 | 2,784 | 157,254 | 17,920 | 26,880 | 0 | 0 | 0 | 20,937 / 0 / 0 / 0 |
| 200 | 4670 | 4755 | 53 | 53 | 160,038 | 0 | 4,346 | 155,692 | 2,560 | 6,720 | 0 | 0 | 0 | 20,937 / 0 / 0 / 0 |
| 40 | 4710 | 4760 | 53 | 53 | 160,038 | 0 | 2,784 | 157,254 | 54,400 | 155,136 | 0 | 0 | 0 | 20,937 / 0 / 0 / 0 |

Open nodes are not failures: my certificates are weak (12 rounds) and the toy lists are tiny (87 partitions in 4 levels). The test concerns validity and completeness, not how many nodes close.

Reading of the table. A partition is *lost* if none of the nodes that contain it is processed and open; a run that loses partitions could claim a false bound. In all settings the correct search (with and without the reduction by the 4 maps fixing $T_w$) has no unsound closure, no missing node and no lost partition. The broken variants show which requirement protects against what:

| Broken variant | settings in which it fails | partitions lost (total) | closed nodes containing a counterexample | required nodes not processed |
|---|---|---|---|---|
| B1: strict tie rule, second member required to have $K_2(c)<K_2(Q_0)$ | 8 of 10 | 184,528 | 0 | 293,088 |
| B9: inside equal $K_2$, second member accepted only if it is not smaller than the root in a fixed order (a rule that is not a group action) | 8 of 10 | 69,557 | 0 | 129,852 |
| B2: identifications of private blocks dropped (only the node with all private blocks separate) | 7 of 10 | 33,856 | 0 | 476,736 |
| B3: caps of (S) from one representative per orbit instead of all list images | 2 of 10 | 4,874 | 13,542 | 0 |
| B4: strict comparison $K_2(c')<K_2(c)$ in the cap | 1 of 10 | 11,520 | 5,376 | 0 |
| B7: second members only with $K_2(c)>\tau$ instead of the limit of (c) | 0 of 10 | 0 | 0 | 0 |
| B5: $N$ computed from $L_a(*,*)$ instead of the minimum over all placements (evaluated on the nodes that contain counterexamples) | 3 of 8 | | 960 of 58,656 such nodes wrongly closed | |
| B6: bound of the node without identifications reused for a node with identifications (same nodes) | 0 | | 0 of 43,536 | |
| for comparison, the correct (D) on the same nodes | | | 0 of 58,656 | |

B1, B9 and B2 fail by not processing required nodes; B3, B4 and B5 fail by closing nodes that contain counterexamples. In the setting $\tau=4899$ the variant B1 processes no node at all and would "claim the bound"; it is true there only because no counterexample exists.

**5.6 The two inequalities behind the validity lemma, on partitions that are not counterexamples** (`toy_caps.py`): for sampled pair-free level-3 partitions with $T_4$ maximal and $K_2(P|_{T_4})>\tau$, at the node of each maximal second hyperplane.

| $k_3$ | $f$ | $\tau$ | partitions | caps tested | cap $<K_2(P|_{T'})$: correct | B3 | B4 | cap without the maximum with $f$ | nodes | (partition, node) pairs | $13440H_3(P)>B$ | $=B$ | $\omega_3(P)<\Omega$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40 | 4380 | 4755 | 30,000 | 621,525 | 0 | 156,611 | 520,804 | 0 | 17,794 | 124,305 | 0 | 228 | 0 |
| 0 | 4400 | 4755 | 30,000 | 616,400 | 0 | 154,676 | 514,796 | 0 | 18,074 | 123,280 | 0 | 227 | 0 |
| 100 | 4695 | 4755 | 30,000 | 617,710 | 0 | 134,741 | 516,156 | 13,708 | 17,880 | 123,542 | 0 | 176 | 0 |
| 40 | 4710 | 4814 | 30,000 | 619,025 | 0 | 135,648 | 518,018 | 13,678 | 17,968 | 123,805 | 0 | 205 | 0 |

The correct cap is never below the value it has to bound, and the bound $B$ and $\Omega$ are never on the wrong side. The three weakened caps fail on a large fraction of the cases; the cap without the maximum with $f$ fails when the list is far from containing everything.

## 6. What an implementation must guarantee (for the code check)

Each line is a hypothesis of Theorem 9 or of Theorem 5 that the program, not the document, has to deliver.

1. Start-up: $63\tau\ge M+62f$ in exact arithmetic, $M$ from the list actually loaded, $f$ the floor certified for it.
2. Roots: every list orbit with $K_5>\tau$.
3. Second members: for every root and every 4-flat $G$ of $T_{32}$ (or one flat per orbit of the root's stabiliser, with the group element that justifies it), **all** images $c$ on $T_w$ of **all** list orbits with $c|_G=Q_0|_G$ as set partitions and $K_5(c)\le K_5(Q_0)$, non-strictly. The count formula of 4b.6 is a usable cross-check.
4. Identifications: every partial injection between private blocks is a node of its own; a bound or cap computed for one is never reused for another.
5. Symmetry: only as a group acting on the 94-label node (canonical form of the 94-label block string under the elements used). No rule comparing the second member with the root inside an orbit, except clause (T).
6. (S): each cap is the maximum of $f$ and of $K_5(c')$ over **all** list images $c'$ on $T'$ that agree with the node on the chosen set of placed labels and have $K_5(c')\le K_5(c)$, non-strictly.
7. (D): for the system $(W,w)$ from which the stated $N$ is computed: (C1), (C2) at all $2^k\cdot64$ pairs, $L_a(o)$ for all $k(k-1)+2k+1$ placements, $N$, and the comparison with $\tau$ in exact integers; $\Omega$ only 0 or $\max(\omega_5(Q_0),\omega_5(c))$ with the exact $\omega_5$.
8. Records as in 4b.6, so that Remark (iii) can be applied and a second program can re-check certificates.

Tests that would catch the failures of 5.5 at level 6: a run in which the tie rules, the identifications or the cap index are deliberately weakened must change the node counts; the validity inequalities of 5.6 (every cap $\ge K_5(P|_{T'})$, $B\ge13440H_6(P)$, $\Omega\le\omega_6(P)$) can be tested on the 330 partitions of `verification2/planted-level6.zip`, whose 63 exact triples per partition are in that file.

## 7. Not checked

- Any program that implements the search (`pb.cpp` was not read; only its certificates in the vector file were checked).
- (CERT$_f$) for any list beyond the refutation tests of `verification2/list-tests.md`.
- The measurements quoted in 4a.5 and 4b.7 (how often the tests close nodes), and `reductions/d6-shallow-addenda.md`.
- Sections 5 to 7 of `d6-light.md`.
