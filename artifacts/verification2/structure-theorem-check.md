# Check of the structure theorem (`reductions/d6-shallow-addenda.md`: Sections 4.3 to 4.5 of version 2; Sections 4.7 and 4.8 of versions 3 and 4)

Verifier 2. Text checked: `reductions/d6-shallow-addenda.md` version 2 (71,155 bytes, md5 `6d05673833d9cb09ef850ec3d7342d82`).
Data used: the tree file `typeB_split_tree_4725.txt` (sha256 `3f57c640d73168f554015239adaa391154e34bb18f0e412cc94135c644e707cd`) from `reductions/typeB-split-tree-4725.zip` (sha256 `c42e8df3...a659`); the files `typeB_twisted_certs.txt`, `typeB_universal.txt`, `typeB_orbit_reps.txt`, `typeB_orbit_maps.txt` from `reductions/d6-code-logs.zip` (version 10, sha256 `ba16e90e...`); the list files named in Section 4.
The author's programs were not read and not run. My programs and logs are in `verification2/structure-theorem-check-code.zip`.
Labels: **proven** (I re-derived the proof), **computed** (exact integer or rational arithmetic, my own code), **estimate**. No floating-point number enters a verdict.

## 0. Verdict

| item | statement | verdict |
|---|---|---|
| A | Lemmas S0, S1', S1, S2; Theorem W; Theorem S; Corollary S3 | **VERIFIED** as proofs. No error, no gap. |
| B | Proposition R3 (the 384 class-only nodes of type B: every completion has $13440H_6\le4725$) | **VERIFIED** with my own code. No error, no gap. One wording remark (R1). |
| C | (L1), (L2), (L3) on the published level-5 lists | **VERIFIED** [computed] with my own code: 0 failures on all six lists (eight files), Section 4. |
| D | search for a counterexample to Theorem S | done by the designs agent (`designs/tests/structure-theorem-tests.md`); a by-product of mine in Section 10. |
| E | Section 4.7 (versions 3, 4): Proposition T, Theorem W2, Corollary S4, (E1) to (E3); Proposition R4 | **VERIFIED**: proofs re-derived; Proposition T also by my own exhaustive computation; Proposition R4 recomputed with my own code. Section 8. |
| F | Section 4.8 (version 4): Proposition E5 | **VERIFIED** as a proof, given Theorem W2. The measured parts of 4.8 are not checked. Section 9. |

Consequence: Corollary S3 holds under exactly the six hypotheses of Section 2. For a given list, hypotheses 2, 3, 4, 5 (apart from the value $\max H_4=\frac{57}{160}$) and 6 are covered by this report and my earlier ones; hypothesis 1 (the list statement) and the value $\max H_4=\frac{57}{160}$ are not covered here.

## 1. Item A: the proofs

Each statement was re-derived from its hypotheses. What each one uses:

- **Lemma S0 (pairs)** [proven]. Fix the keep bits of all blocks except the block $X$ that contains both labels of the direction $a$. Every point is covered by exactly one of $(a,0)$, $(a,1)$. Before the move the conditional expectation of the maximum is $\frac12(m_1+1)+\frac12m_0$. After the move, for each value $k$ of the bit of the rest of $X$, the four cases of the two new bits give at least $\frac14(m_k+(m_k+1)+(2m_k+1))=m_k+\frac12$, because a maximiser of $c_k$ is covered by one of the two labels. The two expectations are equal or the new one is larger. The consequence for nodes is correct: only free labels are moved, into new blocks, so a completion stays a completion; the placed labels must contain no pair (checked for the 384 nodes, Section 3). The case in which $X$ consists of the two labels only is covered ($m_1=m_0$).
- **Lemma S1' (invariance)** [proven]. For $g:(a,b)\mapsto(Aa,b+a\cdot x_0+\varepsilon)$ the label $g(a,b)$ covers $x'$ iff $(a,b)$ covers $A^{\mathsf T}x'+x_0$ ($\varepsilon=0$) or does not cover it ($\varepsilon=1$). So classes go to classes, complementary classes to complementary classes, tops to tops, $T_h$ to $T_{A^{-\mathsf T}h}$ and $\operatorname{dir}(\pi)$ to $A^{-\mathsf T}\operatorname{dir}(\pi)$; the counts of blindness planes and lines of the restrictions are preserved. Also confirmed by computation (Section 4: 5,161 images of list elements under random elements of $G_5$ all pass).
- **Lemma S1** [proven]. (a) For $a\in T_g$ the triple $(a\cdot u,a\cdot v,a\cdot p+b)$ is defined modulo $g$, so a class of the projected plane is part of a class of $\pi$. (b) For $g\in\langle u,v\rangle$ and $a\in T_g$ with $a\cdot v'=1$, the pair $(a\cdot u,a\cdot v)$ is one fixed non-zero pair; the two sets in the definition of line-blind are parts of two classes.
- **Lemma S2 (common plane)** [proven]. Case 1 uses S1(a) for $Q_0$, (L3) for $c$ (to exclude $\overline{32}\in\operatorname{dir}(\pi_1)$), S1(a) for $c$, and (L2) for $Q_0$ (the two projected planes are the same plane). The two preimages $A_0,A_1$ are non-parallel hyperplanes of the 4-dimensional preimage $B$, so they meet in a plane whose directions contain neither 32 nor $w$. Case 2 uses (L3) for $Q_0$ twice (no plane; one line) and S1(a), S1(b) for $c$. The plane $p+\langle32+w,v\rangle$ lies in the common preimage and has neither 32 nor $w$ as a direction. Both cases are complete and the two cases exhaust all possibilities.
- **Theorem W** [proven, given Corollary R1 and Proposition R3]. Type A: every class has labels in $G=T_{w_0}\cap T_{w_1}$, so the three blocks and the top are the same on both sides and $P$ is a completion of $\mu(\pi,w_0,w_1,t_0)$. Type B: $P$ is a completion of $\nu_B(t_0,t_1,\cdot)$ for an **arbitrary pair** of tops, united or split. So the theorem needs Proposition R3 for all 384 nodes, not only for $t_0=t_1$; Proposition R3 covers all of them. Types A and B exhaust the pairs $w_0\ne w_1$ outside $\langle u,v\rangle$.
- **Theorem S** [proven, given Theorem W]. The reduction to $T_0=T_{32}$ uses only that $G_6$ is transitive on hyperplanes and preserves $H_6$; by Lemma S1' the two restrictions have (L1) to (L3); Lemma S2 gives the plane; (L1) gives the tops; Theorem W gives $13440H_6(P)\le4725$. $K_6\le13440H_6$ because $\kappa_6\omega_6\ge0$.
- **Corollary S3** [proven, given Theorem S]. Counting step: Lemma 1(b) gives $\sum_TK_5(P|_T)>63\tau$; the largest value is above $\tau\ge f$; with (H2) the second largest is above $\frac{63\tau-M}{62}\ge f$. Both restrictions are pair-free, so by (CERT$_f$) both are images of list elements with $K_5>f$. Theorem S then contradicts $K_6(P)>\tau\ge4725$. The step to $V_2$ is Lemma 1(a).

## 2. The hypotheses of Corollary S3 (complete list)

Corollary S3: $K_6(P)\le\tau$ for every pair-free $P$ of level 6, hence $V_2\le\tau/13440$. It uses exactly:

1. **(CERT$_f$)** for the list $\mathcal R_f$: every pair-free partition of level 5 with $K_5>f$ is equivalent under $G_5$ to an element of $\mathcal R_f$. This gives (H1) (both restrictions are list images) and (H2) ($K_5\le M=\max(f,\max_{\mathcal R_f}K_5)$ for every pair-free partition of level 5).
2. **(L1), (L2), (L3)** for one representative of every orbit of $\mathcal R_f$ with $K_5>f$.
3. **The threshold inequality** $\tau\ge\max\big(4725,\frac{M+62f}{63}\big)$.
4. **Lemma 1(a), (b)** of `d6-light.md` with $\Gamma=\frac{589}2$ ($\kappa_5=\frac{141}{62}$, $\kappa_6=\frac{103}{186}$), together with $V_2\le\max H_D$ (links A and B of the overview).
5. **Theorem R and Lemma R2** (Corollary R1). Theorem R uses $\max H_4=\frac{57}{160}$ over **all** partitions of level 4.
6. **Proposition R3 and Lemma S0.**

Nothing else is used: no search at level 6, no node, no test or cap of the shallow search, no symmetry of level 6 other than transitivity on hyperplanes.

Status of each hypothesis as far as my checks go:

| # | status |
|---|---|
| 1 | Not part of this report. It is the statement of the list run at the floor $f$. (Earlier reports of mine: the proof that a list-mode run gives it, `overview-audit.md` Section 9; leaf re-evaluations and list tests for the lists at 4739.70, 18803685/3968, 4738, 9399775/1984, 4740.) |
| 2 | Section 4 of this report [computed]: holds for every representative of every published list. |
| 3 | Arithmetic; values in Section 4. |
| 4 | Verified in `d6-light-check.md` and `overview-audit.md`. |
| 5 | Theorem R, Lemma R2, Corollary R1: verified in `shallow-addenda-check.md`, **given** $\max H_4=\frac{57}{160}$. I have not re-verified the value $\frac{57}{160}$. By Lemma S0 the maximum over all partitions equals the maximum over pair-free partitions, so the pair-free statement suffices. |
| 6 | Sections 1 and 3 of this report. |

## 3. Item B: Proposition R3

All steps in exact integer arithmetic with my own programs.

1. **The nodes** [computed] (`r3_nodes.py`). Built from the definition in the reference configuration $p=0$, $u=1$, $v=2$, $w_0=4$: three choices of $s$, $8\times8$ tops, united or split. Result: 384 different nodes; each has 40 placed and 23 free directions and 3 blocks (united) or 4 blocks (split); no direction is half placed; no placed direction has both labels in one block. As a set they equal the 384 lines of the author's `typeB_universal.txt`.
2. **The group** [computed]. Each of the $168\cdot8\cdot2=2688$ maps $(a,b)\mapsto(B(a\,\&\,7)\,|\,(a\,\&\,56),\ b+\ell\cdot(a\,\&\,7)+\varepsilon)$ is an element of $G_6$ (linear part $B\oplus I_3$, additive and bijective on the 63 directions, checked for all 168 $B$; translation $\ell$).
3. **Four closed nodes cover the 384** [computed]. The orbits of the four closed nodes of steps 5 to 7 under the 2688 maps are pairwise disjoint, and their union contains all 384 nodes, 96 from each orbit. The kinds agree with the table of the text: the 24 united nodes with $t_0=t_1$ lie in (i); the 24 split nodes with $t_0=t_1$ lie in (ii); the 168 united nodes with $t_0\ne t_1$ lie in (i) and (iii); the 168 split nodes with $t_0\ne t_1$ lie in (ii) and (iv). All 384 lines of the author's `typeB_orbit_maps.txt` map the stated representative onto the stated node (0 failures).
4. **Other configurations** [proven + computed]. For any plane $p+\langle u,v\rangle$ and any $w_0\notin\langle u,v\rangle$ the affine map $x\mapsto Mx+p$ with $M:1,2,4\mapsto u,v,w_0$ induces an element of $G_6$ with $\varepsilon=0$ that carries the reference family onto the family of that configuration. `r3_transport.py`: on 25 random configurations the image of the reference family equals the family built from the definition there.
5. **Orbit (i)** [computed]. Rule (R) on the representative (united, $t_0=t_1$): 40 class directions placed, $c=8$, $P_{000}=P_{111}=0$, $M_z=24,24,24,24,32,32$, (R2) holds, bound of Theorem R exactly 4725. The same on all 24 united nodes with $t_0=t_1$.
6. **Orbit (ii)** [computed] (`treechk.cpp`, my own tree checker in C++; 3 s). The checker takes the root from me, generates the $k^2+k+1$ pair-free children of a branched node itself, looks each child up by its block string (blocks renumbered by first appearance), and at each leaf checks the certificate: (C1); (C2) at all $2^k\cdot64$ pairs; $N$ with the minimum over all $k(k-1)+2k+1$ placements; bound $3360+\frac{80N}{3KW}\le\tau$ compared as integers. Result at $\tau=4725$:
   - root (my node $s=1$, $t_0=t_1$, split; equal to the first NODE of the file): **closed**;
   - 401 inner nodes, 12,523 leaves, deepest leaf at depth 5, at most 10 blocks at a leaf;
   - largest leaf bound $\frac{2168770}{459}=4724.989107$; margin $\frac{5}{459}$;
   - 0 leaves whose stated $N$ or $\sum P^*$ differs from mine; 12,924 of the 12,925 entries of the file are used.

   The checker fails when it should (`r3_xcheck.py`): root not closed at $\tau=\frac{2168769}{459}$ and at 4724; not closed with a leaf deleted (3 trials); not closed with one weight changed so that (C2) fails or the bound passes 4725; not closed with the branch direction replaced by a placed direction or by another free direction. Its certificate routine agrees with my earlier Python checker `db_check.py` on 167 leaves sampled over all numbers of blocks and on 167 copies with one weight changed (validity and $N$, 0 disagreements).
7. **Orbits (iii), (iv)** [computed]. Both certificates of `typeB_twisted_certs.txt` are valid ((C1), (C2), all placements): bounds $\frac{14179735}{3096}=4580.018$ and $\frac{9735245}{2064}=4716.688$. Their nodes are in my set (united resp. split, different tops).
8. **All completions, not only pair-free ones.** Theorem R and Theorem 5 are stated and proven for all completions. The tree covers the pair-free completions (each is a completion of exactly one child at each branching); Lemma S0 extends the bound to all completions, because the placed labels contain no pair (step 1). Exact test of Lemma S0 (`r3_extra.py`): 6,600 random partitions with a pair at levels 3, 4, 5; $H$ never decreased.

Additional [computed]: 6,000 random completions of the four closed nodes (pair-free or not), exact $13440H_6$ at most 4606.67; none above 4725.

## 4. Item C: (L1), (L2), (L3) on the lists

Own program `l123.cpp`, written from the definitions at the beginning of Section 4 of the text: planes $p+\langle u,v\rangle$ (1,240 at level 5 and 140 at level 4, counted by the program), classes $(a\cdot u,a\cdot v,a\cdot p+b)$, class partition, top, restriction through a basis of $T_g$, lines (120 at level 4). Every representative in the file is tested, whatever its $K_5$.

| list file (`orbits5.txt` of) | floor $f$ | sha256 of `orbits5.txt` | representatives | (L1): one plane, with a top | (L2): 28 restrictions, one plane each | (L3): 3 restrictions, no plane and one line | failures |
|---|---|---|---|---|---|---|---|
| `d5list_tau47397_10_run1_runner11.zip` | 47397/10 | `8cb54f0d...d6f8` | 1,161 | 1,161 | 32,508 | 3,483 | 0 |
| `d5list_tau18803685_3968_run1_runner3.zip` | 18803685/3968 | `7be170e9...17dc` | 1,161 | 1,161 | 32,508 | 3,483 | 0 |
| `d5list_tau4740_1_f4740_run1_runner3.zip` | 4740 | `92275c56...1548` | 962 | 962 | 26,936 | 2,886 | 0 |
| `d5list_tau4738_1_run1_runner12.zip` | 4738 | `a56f45ea...11a1` | 4,605 | 4,605 | 128,940 | 13,815 | 0 |
| `d5list_tau9399775_1984_run1_runner13.zip` and `..._run2_runner2.zip` (identical files) | 9399775/1984 | `0b069b6e...62fa` | 4,605 | 4,605 | 128,940 | 13,815 | 0 |
| `d5list_tau18945_4_run1_runner14.zip` and `..._run2_runner5.zip` (identical files) | 18945/4 | `33f896ab...2736` | 37,935 | 37,935 | 1,062,180 | 113,805 | 0 |

In every list: each representative is 2-blind for exactly one of the 1,240 planes, and with a top; each of its 28 restrictions with normal outside $\langle u,v\rangle$ is 2-blind for exactly one of the 140 planes; each of its 3 restrictions with normal in $\langle u,v\rangle$ is 2-blind for no plane and line-blind for exactly one of the 120 lines. (Not required, observed: the plane of each of the 28 restrictions carries a top, and these restrictions are line-blind for no line.) The counts agree with the author's logs `list_facts_1161.log`, `list_facts_4605.log`, `list_facts_37935.log`.

Checks of the program (`l123_x.py`):
- a second implementation in Python, organised differently (classes as sets of covered points; restrictions treated in the quotient $\mathbb F_2^5/\langle g\rangle$ without a basis), agrees with the C++ program on 100 list elements, on 150 negative controls and on 60 images under $G_5$: 0 disagreements;
- negative controls (`l123_ctl.py`): 150 altered or random partitions (one direction of a list element moved into two singleton blocks; two labels of different blocks exchanged; random). All 50 random partitions and all 86 alterations that touch a class label of the blindness plane have no blindness plane and fail all three properties. The 14 alterations that touch only labels of sub-directions of the plane (12 moves, 2 exchanges) keep (L1) to (L3), as they must: these labels do not enter the properties. Both programs agree on each control;
- invariance (Lemma S1'): 5,161 images of list elements under random elements of $G_5$ all have (L1) to (L3).

**Threshold values** [computed, arithmetic only]. $M=\frac{2351283}{496}$ is the largest $K_5$ of each list (re-evaluated by me for all lists except the one at 18945/4, where it is the value in the file; my list tests on that list are running). $\tau=\frac{M+62f}{63}$ exceeds 4725 for all these floors:

| floor $f$ | $\tau=\frac{M+62f}{63}$ | $\tau/13440$ |
|---|---|---|
| 4740 | 16457307/3472 = 4740.007776 | 0.352679150 |
| 47397/10 | 246844229/52080 = 4739.712538 | 0.352657183 |
| 18803685/3968 | 65813263/13888 = 4738.858223 | 0.352593618 |
| 4738 | 148054259/31248 = 4738.039523 | 0.352532703 |
| 9399775/1984 | 296095591/62496 = 4737.832677 | 0.352517312 |
| 18945/4 | 49333481/10416 = 4736.317300 | 0.352404561 |

Each value is a bound on $V_2$ only if all six hypotheses of Section 2 hold for that floor, in particular (CERT$_f$) for the list file named above.

## 5. Remarks

- **R1 (wording, Section 4.3).** "Under this group the 384 nodes … form four orbits of 96 nodes" is not literally true. The 2688 maps do not preserve the set of 384 nodes: each orbit has 672 patterns (stabiliser of order 4), of which 96 are among the 384. What the proof needs is true and checked: every one of the 384 nodes is the image of one of the four closed nodes under an element of $G_6$.
- **R2 (binding of the list).** Hypothesis 2 is a property of a file. A listing should name the list file by its sha256 and it must be the output of the run that certifies (CERT$_f$) at the same floor.
- **R3 ($\max H_4$).** Theorem R applies the level-4 maximum to a partition $P'$ that need not be pair-free. Lemma S0 shows that the maximum over all partitions equals the maximum over pair-free ones, so a pair-free statement of $\max H_4=\frac{57}{160}$ is enough.
- **R4 (consistency with the shallow search).** Not a check of the theorem, but a prediction that can fail: no completion of a two-member node of list images may have $13440H_6>4725$. This belongs to item D and to my check of the level-6 node files.

## 6. Not checked

- The author's programs (`structure_check.py`, `tree_check.py`, `pb_check.py`, `list_facts.py`, `typeB_*.py`) were not read or run. The tree was not regenerated.
- The value $\max H_4=\frac{57}{160}$ (hypothesis 5).
- (CERT$_f$) for the lists (hypothesis 1), and for the list at 18945/4 also the values in the file (my list tests on it are running).
- Item D (search for a counterexample) was done by the designs agent, not by me (Section 10 is a by-product).
- In Section 4.8 of version 4 only Proposition E5 was checked.

## 7. Files (`structure-theorem-check-code.zip`)

`r3_nodes.py`, `r3_nodes.log` (nodes, group, orbits, rule (R), certificates (iii), (iv), author's files as data); `treechk.cpp`, `treechk_4725.log` (tree checker and its run); `r3_xcheck.py`, `r3_xcheck.log` (comparison with `db_check.py`, negative tests); `r3_extra.py`, `r3_extra.log` (pairs, Lemma S0, random completions); `r3_transport.py`, `r3_transport.log`; `l123.cpp`, `l123_all.sh`, `l123_all.log` ((L1) to (L3) on all lists); `l123_x.py`, `l123_x_1161.log`, `l123_x_4605.log`, `l123_x_37935.log`, `l123_ctl.py`, `l123_ctl.log`; `s3_tau.py`, `s3_tau.log`; `tri.cpp`, `tri.log` (Proposition T); `r4_nodes.py`, `r4_nodes.log` (Proposition R4); `climb6.cpp`, `climbD.py`, `climbD_long.log` (Section 10); `db_check.py`, `lib.py`, `ev.cpp` (used by the above).

## 8. Section 4.7 of versions 3 and 4: any two top-blind members

Text: version 3 (md5 `852a2f7719af99a551beaebfc05912ca`), carried over to version 4 (md5 `f136db51d1c86b73f9441b2645f7a3d2`) by diff. In Section 4.7 version 4 changes the wording of the statement of Proposition T, the description of the exhaustive computation, one sentence on the table of Proposition R4 and paragraph (E4); the proofs are unchanged.

**Verdict.** Proposition T, the reduction to the twisted nodes, Theorem W2, Corollary S4 and (E1), (E2), (E3): **VERIFIED** as proofs, no error, no gap. Proposition R4: **VERIFIED** [computed, own code]. Two wording points at the end of this section.

**Proposition T (trichotomy)** [proven]. Re-derived step by step.
- Gluing rules. A class of $\pi_i$ lies in one block of $P$ and different blocks of the top are different blocks of $P$; so two classes of the two sides with a common label lie in one block. (g1) follows from (t1), (g2) from (t2), (g3) from (t3): the two blocks would be $\{\kappa_0,\kappa'_0\}$ and $\{\kappa_0^c,\kappa_0'^c\}$.
- Case I ($w_1\notin D_0$, $w_0\notin D_1$): the images $\rho_i$ in $E$ are planes. (I.1) trivial intersection of the direction spaces: a class of $\pi_1$ meets classes of three types of $\pi_0$, against (g2). (I.2) equal direction spaces: $\rho_0=\rho_1$ is case (A), and then $A_0,A_1$ are non-parallel hyperplanes of the common 4-dimensional preimage and meet in a plane with neither normal as a direction; $\rho_0\ne\rho_1$ contradicts (g1). (I.3) intersection of dimension 1: (g1) if $n\cdot(\bar p_0+\bar p_1)=1$, otherwise (g3) after choosing $\bar p_0=\bar p_1$, which is possible because $\bar p_0+\bar p_1$ lies in the sum of the two direction spaces.
- Case II ($w_1\in D_0$, $w_0\notin D_1$, or exchanged): (II.1) $\bar d\in\operatorname{dir}\rho_1$: (g1) or (g3); (II.2) $\bar d\notin\operatorname{dir}\rho_1$: (g1) or (g2).
- Case III ($w_1\in D_0$, $w_0\in D_1$): (III.1) $D_0=D_1$: $A_0=A_1$ is case (B), otherwise (g1); (III.2) $D_0\ne D_1$: $A_0\cap A_1\ne\varnothing$ is case (T), otherwise (g1); the equivalence "$a\cdot(p_0+p_1)$ constant on the four directions iff $A_0\cap A_1\ne\varnothing$" is correct.
- The cases are exhaustive (membership of $w_1$ in $D_0$ and of $w_0$ in $D_1$; dimension 0, 1, 2 of the intersection in Case I) and (A), (B), (T) exclude each other. In (A) and (B) there is a plane of level 6 with neither normal as a direction that projects onto both planes, so the hypothesis of Theorem W holds.

[computed, own program `tri.cpp`, 24 s] For $w_0=32$, $w_1=16$, all $1{,}240\times1{,}240$ pairs of planes and all 64 pairs of tops, with the geometric type decided from the definitions of (A), (B), (T): consistent pairs of tops exist for exactly the 8,960 pairs of type (A) (8 each), the 120 of type (B) (64 each) and the 3,360 of type (T) (64 each); none for the other 1,525,160 pairs; no pair has two types. These are the counts of the text.

**Twisted nodes** [proven]. In case (T) the two sides have common class labels only on the four directions of $G$ with $a\cdot d_0=a\cdot d_1=1$, where the class $(0,1,\gamma)$ of one side meets the class $(0,1,\gamma)$ of the other. So $P$ is a completion of one of the nodes $\nu_T(t_0,t_1,\text{united or split})$.

**Proposition R4** [computed, own code `r4_nodes.py` with my checker `treechk`; the files of `reductions/twisted-nodes-4725.zip`, sha256 `d50b13bb...`, used as data]. The 128 nodes built from the definition in the reference configuration: all different, 44 placed and 19 free directions, 3 or 4 blocks, no placed pair. Each has a file whose root is the node, and my checker closes all 128 at 4725:

| nodes | kind | inner nodes / leaves per node | largest bound |
|---|---|---|---|
| 48 | united, $t_0$ or $t_1$ not even | 0 / 1 | $\frac{13660}3$ |
| 16 | united, both even | 21 / 423 | $\frac{42520}9=4724.44$ |
| 48 | split, $t_0$ or $t_1$ not even | 0 / 1 | 4650 |
| 16 | split, both even | 0 / 1 | $\frac{14110}3$ |

336 inner nodes and 6,880 leaves in total, as in the text. Control: with the threshold one unit of the numerator below $\frac{42520}9$ the root is not closed. Other configurations are images of the reference configuration under an element of $G_6$ with $\varepsilon=0$ ($w_0,w_1,d_0,d_1$ are independent), as for Proposition R3; the trees cover the pair-free completions and Lemma S0 gives the rest.

**Theorem W2** [proven, given Theorem W and Proposition R4]. Proposition T; cases (A), (B): Theorem W; case (T): Proposition R4.

**Corollary S4** [proven, given Theorem W2]. The proof of Corollary S3 with top-blindness in place of (L1) to (L3); top-blindness is invariant by Lemma S1'. Its hypotheses, complete:
1. (CERT$_f$) for the list;
2. every list element with $K_5>f$ is top-blind (one representative per orbit suffices);
3. $\tau\ge\max(4725,\frac{M+62f}{63})$;
4. Lemma 1(a), (b) and $V_2\le\max H_D$;
5. Theorem R (with $\max H_4=\frac{57}{160}$) and Lemma R2;
6. Proposition R3 and Lemma S0;
7. Proposition T and Proposition R4.

For the three lists of Section 4, hypothesis 2 holds because (L1) holds (computed there).

**(E1), (E2), (E3)** [proven]. (E1): (CERT$_f$) restricted to $K_5>f'$ is (CERT$_{f'}$), and above $f'=\max(f,M_{\mathcal E})$ every element is top-blind. (E2): at most one restriction of a counterexample is top-blind (Theorem W2); the inequality $\sum_TK_5\le M+\min(m,62)M_{\mathcal E}+(62-\min(m,62))f$ holds whether or not a top-blind hyperplane exists, because $f\le M_{\mathcal E}\le M$; $m=0$ contradicts $63\tau\ge M+62f$. (E3): the normalisation of Theorem 9 gives a two-member node; either it involves an element of $\mathcal E$ and is closed by hypothesis, or Theorem W2 applies; $\tau\ge\max(4725,\frac{M+62f}{63})$ is needed and is assumed at the head of the paragraph.

**Wording points** (no effect on a statement): (g3) should say that $\kappa_\gamma$ and $\kappa'_\gamma$ have different types (they do in every use). Case (B) should say that a plane inside $A_0$ with $w_0,w_1\notin\operatorname{dir}(\pi)$ exists, e.g. with direction space $\langle w_0+w_1,d\rangle$ for $D_0=\langle w_0,w_1,d\rangle$.

## 9. Section 4.8 of version 4: Proposition E5

**Proposition E5: VERIFIED** as a proof, given Theorem W2, Lemma S1 and the normalisation of Theorem 9. Checked:
- The two members found by the counting step are images of list elements with $K_5>f$; three cases: both top-blind (Theorem W2), exactly one top-blind, none top-blind (a node (EE), whose root has $K_5>\tau$ and whose second member is in the range of Theorem 9).
- One top-blind member $Q$ on $T_w$, the other an image of $e\in\mathcal E$: an element of $G_6$ carries the image onto the representative $e$ on $T_{32}$, and an element fixing all labels of $T_{32}$ makes the second normal $g<32$. If $\overline{32}\notin\operatorname{dir}(\pi_Q)$: every class of $\pi_Q$ has labels in $G$, so $e|_G$ is 2-blind for the projection $\rho$ with the same top, $\pi_Q$ is one of the 8 lifts of $\rho$, and the 12 class directions of $\pi_Q$ outside $G$ have their labels in the blocks of $e$ that hold the classes on $G$: $P$ is a completion of $U(e,g,\rho,\pi_Q)$. If $\overline{32}\in\operatorname{dir}(\pi_Q)$: $\pi_Q$ is the preimage of its projection $\ell$, $e|_G$ is line-blind for $\ell$ with the two classes in different blocks, all 16 directions outside $G$ are class directions in four classes, and the third top block $Z$ is a block of $e$ other than $X_1,X_2$ or a block without a label of $T_{32}$: $P$ is a completion of $V(e,g,\ell,t,Z)$. The count 43 placed directions for $U$ is right ($31+12$).
- The argument does not depend on which of the two members has the larger $K_5$.

Hypotheses of Proposition E5: (CERT$_f$); $\tau\ge\max(4725,\frac{M+62f}{63})$ with $M$ an upper bound of $K_5$ over all pair-free partitions of level 5; every node $U$ and $V$ for one representative of each orbit of $\mathcal E$, all 31 hyperplanes $g$, all planes $\rho$ resp. lines $\ell$, all lifts, tops and blocks $Z$, closed at $\tau$; every node (EE) closed at $\tau$; Theorem W2; Lemma 1.

The remark on list runs ("it suffices to certify that every pair-free $Q$ with $K_5>f$ is top-blind or equivalent to a recorded partition; a node whose placed labels contain all 48 class labels of a plane in three blocks according to a top may be closed") is correct: a completion of such a node keeps the three blocks apart, so it is 2-blind for that plane with that top; and $M$ must then come from elsewhere (the end-point run).

Not checked in 4.8: the table of known exceptions, the sample statements and all measurements (direct bounds in floating point, tree sizes). They are marked computed or measured in the text and no listed bound depends on them.

## 10. By-product: my own search for completions above 4725

The counterexample search (item D) was done by the designs agent. Before that was decided I had run my own hill climbing (`climb6.cpp`, `climbD.py`; objective exact, every reported partition re-evaluated with my evaluator and checked to be a completion): 40 restarts of 100,000 steps at two temperatures for each of six nodes. Largest exact $13440H_6$ found: type A, two tops: 4725 (attained, not exceeded); type B class (i): 4725; class (ii): $\frac{28285}6=4714.17$; class (iii): 4575 (certificate $4580.02$); class (iv): $\frac{28285}6=4714.17$ (certificate $4716.69$). Nothing above 4725 [search result: an estimate of the maximum, not a proof].
