# Verifier 2: Theorem W2$_7$ (two hyperplane restrictions of a level-7 partition that are 2-blind with a top)

Author: Verifier 2 (independent check; own programs, exact arithmetic only). Version 1, 2026-11-12.
Object: `reductions/level7-w2.md` version 1 (24,451 bytes, sha256 c6d59ba0163d9441ec40296f630744ea3085a06b33d49bf42c1a36ec61935842) with `reductions/level7-w2.zip` (sha256 45a521459d93739443894f92b5b19db61482d74c2c82bf8bea528d4cba5a50ff). Both hashes confirmed on my copy.
Labels: **proven** (I re-derived the proof), **computed (exact)** (my own program, integers and fractions only), **data** (a file of another agent used as input, not as evidence), **not checked**.

Units: $13440\,H$. The theorem belongs to the preparation of a level-7 chain; no bound that is listed now uses it.

## 0. Verdict

**Theorem W2$_7$ is VERIFIED, given the inputs of Section 8.** No error and no gap was found. For a partition $P$ of the 254 labels of level 7, pair-free or not, with two different hyperplanes whose restrictions are 2-blind with a top:
$$13440\,H_7(P)\le\frac{599302}{127}=4718.9134\quad\Big(\text{given }\max H_5\le\tfrac{17}{48}\Big),\qquad\le\frac{18576087}{3937}=4718.3355\quad\Big(\text{given }\max H_5=\tfrac{1401}{3968}\Big).$$

| part of the file | verdict | how |
|---|---|---|
| Lemma AVG, Lemma C, crude bound (Section 1) | **VERIFIED as a proof** | re-derived; Lemma AVG also tested exactly on two level-7 partitions |
| Theorem R$_7$ (Section 2) | **VERIFIED as a proof** | the proof of Theorem R re-read line by line with level 7 in place of level 6; margin 32 and residual of level 5 are right |
| Lemma R2$_7$ | **VERIFIED by own computation** | 4 reference configurations and 400 random ones, all 8 tops: 3,232 nodes, no failure, total 48 |
| Corollary R1$_7$; the value $\frac{2394945}{508}$ is attained | **VERIFIED** (proof; attainment by own exact evaluation of a level-7 partition) | Sections 3, 6 |
| Proposition T$_7$, the proof with Lemma C | **VERIFIED as a proof**, every case | Section 2 |
| Proposition T$_7$, exhaustive computation | **VERIFIED by own computation** | own program: 79,360 / 496 / 29,760, none among the other 108,383,440 |
| the class nodes at level 7, inflation, the four classes of type B (Section 4) | **VERIFIED** (proof; own construction of all nodes at level 7) | Section 4 |
| Lemma INF | **VERIFIED as a proof**, and by own computation on 120,832 restrictions | Section 5 |
| Proposition R3$'$ | **VERIFIED by own computation** (my checker, my roots; the author's generator only produces the certificates) | Section 6 |
| Proposition R4$'$ | **VERIFIED by own computation** (the same) | Section 6 |
| Proposition AV and the proof of Theorem W2$_7$ (Sections 5, 6) | **VERIFIED as a proof**; constants recomputed | Section 7 |
| the [measured] statements (best completions known, direct bounds at the level-7 roots, "why not level-7 trees") and the remark on the floors $f_5$ of the chain | **NOT checked** | not used by the theorem |

Nothing was verified only by a re-run of the author's programs. `pairs_trichotomy_d.cpp`, `theoremR_check_d.py`, `inflate7.py`, `w2_level6.py`, `tree_check_fast.cpp` were not run and not read as evidence.

## 1. Section 1 of the file (**proven**)

- $H_d=\frac14+\frac1{2n_d}\mathbb E\max\hat f_U$ (the number of kept labels covering $x$ is $\frac{|U|}2+\frac12\hat f_U(x)$, $\mathbb E|U|=\frac{n_d}2$); $13440H_7=3360+\frac{3360}{127}\mathbb E\max\hat f_U$, $13440H_6=3360+\frac{160}3\mathbb E\max\hat f_U$, $\mathbb E\max\hat f=124(H_5-\frac14)$ at level 5: correct.
- Lemma AVG: a direction lies in $2^{d-1}-1$ hyperplanes; the maximum of a sum is at most the sum of the maxima; the trace of a kept set on $T_g$ has the law of a kept set of $P|_{T_g}$, and its function is constant on the cosets of $\langle g\rangle$; $\frac{n_{d-1}}{n_d(2^{d-1}-1)}=\frac1{2^d-1}$. Correct, for all partitions.
- Lemma C: linear algebra, correct.
- Crude bound $c_6$: Lemma AVG at level 6 with a bound for all partitions of level 5 (Lemma S0 reduces all partitions to pair-free ones).

## 2. Proposition T$_7$ (**proven**; **computed (exact)**)

*The proof.* I had verified Proposition T at level 6 case by case (`verification2/structure-theorem-check.md`, part E). The level-7 proof replaces every count of directions by Lemma C. Read again, case by case, with $E=\mathbb F_2^7/\langle w_0,w_1\rangle$ of dimension 5:

- Case I ($w_1\notin D_0$, $w_0\notin D_1$): $D_i\cap\langle w_0,w_1\rangle=\langle w_i\rangle$, so the images $\rho_i$ are planes and the type of $a\in G$ is $a|_{\operatorname{dir}\rho_i}$. (I.1) $S=\operatorname{dir}\rho_0\oplus\operatorname{dir}\rho_1$ has dimension 4 (this is where $\dim E\ge4$ is needed); Lemma C gives, for one type $\psi$ of $\pi_1$, directions of all three types of $\pi_0$: against (g2). (I.2) equal direction spaces: either $\rho_0=\rho_1$, which is (A) (the two preimages are non-parallel hyperplanes of a 4-dimensional affine space and meet in a plane with direction space $D_0\cap D_1$), or $\bar p_0+\bar p_1\notin\Delta$ and Lemma C gives two directions of one type with different third coordinates: against (g1). (I.3) one common direction: against (g1) if $\bar p_0+\bar p_1\notin S$, against (g3) otherwise.
- Case II: (II.1) against (g1) or (g3); (II.2) against (g1) or (g2).
- Case III: (III.1) $D_0=D_1$: (B) if $A_0=A_1$, otherwise against (g1); (III.2) $D_0\ne D_1$: $\bar d_0,\bar d_1$ are independent, and $a\cdot(p_0+p_1)$ is constant on the coset iff $\bar p_0+\bar p_1\in\langle\bar d_0,\bar d_1\rangle$ iff $A_0\cap A_1\ne\varnothing$: (T), or against (g1).

Each application of Lemma C is to a subspace $S\subseteq E$ of dimension at most 4 and, where two values are needed, to a vector outside $S$. The four combinations of "$w_1\in D_0$", "$w_0\in D_1$" are covered and the three cases exclude each other by their definitions. The rules (t1) to (t3), (g1) to (g3) do not mention the level. The proof is correct, at every level $d\ge6$.

*The exhaustion*, **computed (exact)** with my own program `tri_d.cpp` (my level-6 program `tri.cpp` with the level as a parameter; masks of 128 bits): normals $w_0=64$, $w_1=32$; 10,416 planes on each side; 108,493,056 pairs of planes; all 64 pairs of tops; a pair of tops is consistent if the identifications forced by common class labels never identify two of the three blocks of one side. The geometric type is decided from the definitions (A), (B), (T) with the sets $A_i$, $D_i$.

| type | configurations | consistent pairs of tops in each |
|---|---|---|
| (A) | 79,360 | 8 |
| (B) | 496 | 64 |
| (T) | 29,760 | 64 |
| none of the three | 108,383,440 | 0 |

No pair of planes has more than one type. The same program with level 6 gives 8,960 / 120 / 3,360 / 1,525,160, as my earlier program. Since $GL(7,2)$ is transitive on ordered pairs of different non-zero vectors, the exhaustion proves by itself what the theorem uses.

## 3. Theorem R$_7$, Lemma R2$_7$, Corollary R1$_7$

*Theorem R$_7$* (**proven**). The decomposition $\hat f_U=P_z+h_U+g_U$, $|h_U|\le m_U$, $\mathbb E\,m_U\le\frac c2$, fact (i) ($g_U$ constant on $\pi$) and fact (iii) ($P_{000}=P_{111}=0$) do not involve the level. Fact (ii): for $x\notin\pi$, $x+p$ is a non-zero point of $\mathbb F_2^7/\langle u,v\rangle\cong\mathbb F_2^5$; 16 of the 31 sub-directions are 1 there and each changes the value by at most 2: $g_U(x)-g_U(p)\le32$, which is the margin of (R2$_7$). The expectation step: every sub-label is kept together with "$z\ne000,111$" with probability $\frac38$; given $z\in\{000,111\}$ the sub-labels have the law of a kept set of the level-5 partition $P'$; $\frac14\cdot124(h-\frac14)=31(h-\frac14)$. Correct, for all completions.

*Lemma R2$_7$* (**computed (exact)**, `l7_check.py`, part 3). Nodes $\mu^7(\pi,w_0,w_1,t)$ built from the definition, for the reference configurations ($p=0$, $u=1$, $v=2$, $w_0=4$; type A: $w_1=8$; type B: $w_1=4+s$, $s=1,2,3$) and 100 random configurations of type A and of each sub-type of B, all 8 tops: 3,232 nodes. In all: (R2$_7$) holds, $P_{111}=0$, and

| type | nodes | placed class directions | $c$ | sorted $M_z$ | $\frac18\sum M_z+\frac c2$ |
|---|---|---|---|---|---|
| A | 808 | 72 | 24 | 48, 48, 48, 48, 48, 48 | 48 |
| B | 2,424 | 80 | 16 | 48, 48, 48, 48, 64, 64 | 48 |

(The same code at level 6: margin 16, 36 / 12 and 40 / 8, total 24, as in Lemma R2.) All configurations of a type and sub-type are images of the reference configuration under an affine map, which permutes tops and preserves (R2$_7$) and the $M_z$; with the reference configurations in my run the lemma is proven for all configurations. Types A and B are the only ones: $w_1\in\langle u,v,w_0\rangle\setminus\langle u,v\rangle$, $w_1\ne w_0$, means $w_1=w_0+s$.

*Corollary R1$_7$*: $3360+\frac{3360}{127}\big(48+31(h-\frac14)\big)=\frac{598850}{127}$ for $h=\frac{17}{48}$ and $\frac{2394945}{508}$ for $h=\frac{1401}{3968}$: recomputed. *Attained* (**computed (exact)**): the level-7 partition with the 192 class labels of the plane $0+\langle1,2\rangle$ in three blocks according to a top and the 62 sub-labels in six further blocks as a level-5 optimum ($13440H_5=\frac{147105}{31}$, an orbit of the certified list) has $13440H_7=\frac{2394945}{508}$ exactly (512 kept sets, 128 points). Its restrictions to all hyperplanes $T_w$, $w\notin\langle u,v\rangle$, are 2-blind with a top, so the constant of the theorem cannot be lowered below $4714.4587$.

## 4. The class nodes at level 7 (**proven**; nodes **computed (exact)**)

The proof of Theorem W (Section 4.4 of the addenda), the definition of the nodes $\nu_B$ (Section 4.3) and of the twisted nodes (Section 4.7) were re-read: they use the map $a\mapsto(a\cdot u,a\cdot v,a\cdot w_0,a\cdot w_1)$, the gluing of classes with common labels and the three properties of a top, nothing that depends on the level. So in positions (A) and (B) $P$ is a completion of $\mu^7(\pi,w_0,w_1,t_0)$ resp. of a node $\nu^7_B(t_0,t_1,\chi)$, and in position (T) of a node $\nu^7_T(t_0,t_1,\chi)$.

My module `nodes_d.py` builds the nodes $\mu$, $\nu_B$, $\nu_T$ from these words for any level and any configuration. Results of `l7_check.py`:

- level 6, reference configurations: the 384 nodes of type B and the 128 twisted nodes equal the node sets I verified before (and the node files of the zip, as data);
- level 7: 384 different nodes of type B, each with 80 placed and 47 free directions, 3 blocks (united) or 4 (split); 128 different twisted nodes, 88 placed, 39 free, 3 or 4 blocks; no placed pair; the two sides of a twisted node never disagree on a common label;
- inflation: by construction the block of a label is a function of $(a\cdot u,a\cdot v,a\cdot w_0,a\cdot p+b)$ resp. $(a\cdot w_0,a\cdot w_1,a\cdot d_0,a\cdot d_1,a\cdot p+b)$, the same function at both levels;
- the 2,688 pattern maps, lifted to level 7 as $(a,b)\mapsto(B(a\,\&\,7)\,|\,(a\,\&\,120),\ b+\ell\cdot(a\,\&\,7)+\varepsilon)$, are elements of $G_7$ (linear part additive and bijective, all 168 $B$); under them the 384 nodes of level 7 fall into four classes of 96, and the class of $(s,t_0,t_1,\chi)$ is the same at level 6 and at level 7 for all 384;
- class (i): the node $\mu^7$ of type B with top $t$ equals $\nu^7_B(t,t,\text{united})$; it satisfies (R2$_7$) with total 48; all 96 nodes of class (i) are its images under elements of $G_7$, all are united, and all united nodes with $t_0=t_1$ are among them. So Corollary R1$_7$ bounds every completion of a node of class (i).

## 5. Lemma INF (**proven**; **computed (exact)**)

The proof is correct: for $g\notin\langle u,v,w_0\rangle$ the images of $u,v,w_0$ in $V=\mathbb F_2^7/\langle g\rangle$ are independent; a direction $a\in T_g$ is a functional of $V$ with the same values at the images; by the inflation property the placed labels of the level-7 node in $T_g$ are the placed labels of the level-6 node of the image configuration, in the same blocks; the map $a\mapsto(a\cdot u,a\cdot v,a\cdot w_0,a\cdot g)$ is onto, so no block of the node loses all its labels, and the traces of different blocks of $P$ are different blocks of $P|_{T_g}$. The twisted case is the same with five functionals.

Computation (`l7_check.py`, part 5): for every node and every admissible $g$ the restriction of my level-7 node to $T_g$ is transported to level 6 by an explicit linear map with kernel $\langle g\rangle$ and compared, as a partial partition, with my level-6 node built directly for the image configuration with the same $(s,t_0,t_1,\chi)$:

| family | configuration | restrictions | different from the level-6 node |
|---|---|---|---|
| type B, 384 nodes $\times$ 120 normals | reference | 46,080 | 0 |
| type B | random ($p=56$, $u=25$, $v=5$, $w_0=46$) | 46,080 | 0 |
| twisted, 128 nodes $\times$ 112 normals | reference | 14,336 | 0 |
| twisted | random ($w_0=72$, $w_1=52$, $d_0=101$, $d_1=42$, $p=112$) | 14,336 | 0 |

The number of blocks is preserved in every case. For the two members ($g=w_0,w_1$): the restriction of every level-7 node contains all 96 class labels of the projected plane in three blocks according to a top (checked for all 384 + 128 nodes), so $13440H_6\le4725$ there by Theorem R.

## 6. Propositions R3$'$ and R4$'$ (**computed (exact)**, my checker)

`w2pipe.py`: the author's generator `pbb` (version 17, built from the zip; the source file is byte-identical to the one in `reductions/kindD-closures.zip`; floating point, it decides nothing) is run as a producer of certificates with the command of its driver, and its stream is piped into my stream checker `treechk5` (rules (D), (F); it generates the children itself and recomputes every certificate in integers) with **my** node as the root and the exact threshold. A node counts as closed only if my checker says so.

| nodes | threshold | closed | inner nodes | leaves | largest leaf bound |
|---|---|---|---|---|---|
| type B, class (ii), representative (split, $t_0=t_1$) | $\frac{47171}{10}$ | yes | 847 | 26,291 | $\frac{2929319}{621}=4717.0998$ |
| type B, class (iii), representative | $\frac{47171}{10}$ | yes | 0 | 1 | $\frac{14179735}{3096}=4580.018$ |
| type B, class (iv), representative | $\frac{47171}{10}$ | yes | 0 | 1 | $\frac{9735245}{2064}=4716.688$ |
| twisted, united, a top not even (48 nodes) | 4712 | 48 of 48 | 0 | 48 | $\frac{13660}3$ |
| twisted, united, both tops even (16 nodes) | 4712 | 16 of 16 | 2,216 | 54,896 | $\frac{14135}3=4711.667$ |
| twisted, split, a top not even (48 nodes) | 4712 | 48 of 48 | 0 | 48 | $4650$ |
| twisted, split, both tops even (16 nodes) | 4712 | 16 of 16 | 0 | 16 | $\frac{14110}3$ |

All 131 nodes closed; twisted nodes in all: 2,216 inner nodes, 55,008 leaves (8 trees with 132 / 3,303 and 8 with 145 / 3,559), as stated in the file. All 131 streams have the byte count and sha256 of the manifest of the zip (class (ii): 160,295,220 bytes, sha256 305d3b4e...05fc3c). The representatives of the zip are among my 384 nodes, and the representative of (ii) is the root of the tree I verified at 4725 before. Controls with the same streams: at exactly the largest leaf bound the root is closed, one unit of the numerator lower it is not (class (ii) at $\frac{2929318}{621}$, class (iv) at $\frac{9735244}{2064}$, a twisted tree at $\frac{14134}3$).

From the representatives to all nodes: the 96 nodes of each class are images of the representative under the pattern maps, which are induced by elements of $G_6$ (verified in my check of Proposition R3 and again in part 4 of `l7_check.py`); every other configuration is an affine image of the reference configuration. The trees cover the pair-free completions; the placed labels contain no pair, so Lemma S0 extends the bounds to all completions. So: every completion of a level-6 node of type B of class (ii), (iii) or (iv) has $13440H_6\le\frac{47171}{10}$, and every completion of a twisted level-6 node has $13440H_6\le4712$.

## 7. Proposition AV and the proof of the theorem (**proven**; constants **computed (exact)**)

(a) $\langle u,v,w_0\rangle$ contains $w_1=w_0+s$ and has 7 non-zero vectors: $w_0$, $w_1$ and five others; 120 normals lie outside. (b) $\langle w_0,w_1,d_0,d_1\rangle$ has dimension 4 ($\bar d_0,\bar d_1$ independent): $w_0$, $w_1$, 13 others, 112 outside. With Lemma AVG at level 7, Lemma INF, R3$'$ resp. R4$'$, 4725 for the two members and $c_6$ for the rest:

| | $c_6=4760$ | $c_6=\frac{147105}{31}$ |
|---|---|---|
| (a) $\frac{120\cdot\frac{47171}{10}+2\cdot4725+5c_6}{127}$ | $\frac{599302}{127}=4718.9134$ | $\frac{18576087}{3937}=4718.3355$ |
| (b) $\frac{112\cdot4712+2\cdot4725+13c_6}{127}$ | $\frac{599074}{127}=4717.1181$ | $\frac{18565379}{3937}=4715.6157$ |
| positions A and B class (i): Corollary R1$_7$ | $\frac{598850}{127}=4715.3543$ | $\frac{2394945}{508}=4714.4587$ |

The proof of the theorem: Proposition T$_7$ gives the three positions; (A): completion of $\mu^7$ of type A; (B): class (i) by Corollary R1$_7$, classes (ii) to (iv) by AV (a), where the level-6 node of a restriction has the same $(s,t_0,t_1,\chi)$ and hence the same class; (T): AV (b). The largest constant is that of AV (a). Correct.

Sanity, **computed (exact)**: 48 random completions of level-7 nodes (classes (ii) to (iv) and twisted), exact $13440H_7$: largest 4502.60 resp. 4332.28, no violation; Lemma AVG on two of them: $4468.70\le4488.85$ and $4267.80\le4324.38$.

## 8. Inputs I relied on without re-checking them here

1. $\max H_5\le\frac{17}{48}$ over the partitions of level 5 (the listed level-5 bound), for the constant $\frac{599302}{127}$; or $\max H_5=\frac{1401}{3968}$ for $\frac{18576087}{3937}$. The second I verified as a proof (`verification2/omega-check.md`, Section 8c), given (CERT$'_f$) of run A and $\max H_4=\frac{57}{160}$, neither of which I checked.
2. $\max H_4=\frac{57}{160}$ (in Theorem R at level 6, for the two members).
3. My earlier verdicts: Theorem R, Lemma R2, Corollary R1, Lemma S0, the gluing argument of Theorem W, Proposition T with its rules, the classes of Proposition R3, Proposition R4 (`verification2/shallow-addenda-check.md`, `verification2/structure-theorem-check.md`), Theorem 5 of `d6-light.md` (validity of a certificate of rule (D); `verification2/shallow-search-check.md`), and my checker `treechk5` with its controls (`verification2/theorem-D-check.md`).

## 9. Remarks on the text (none blocking)

1. Lemma R2$_7$ is stated as a check on 25 random configurations per type plus the transitivity remark. As a proof it needs one configuration of each type and sub-type, which the random sample need not contain explicitly; with the four reference configurations (in my run) the argument is complete. A sentence saying which configurations are the references would close this.
2. In the proof of Proposition AV the bound 4725 for the two members is taken from Corollary R1 of the addenda; that it applies is immediate (all class labels of the projected plane lie in the three top blocks), and it rests on $\max H_4=\frac{57}{160}$, which the table of Section 6 of the file does not list as an input.
3. "The file is meant to be self-contained next to Sections 4.2 to 4.7 of the addenda": it is; I needed Sections 4.2, 4.3, 4.4 and 4.7 only.

## 10. Programs and logs (`verification2/level7-w2-check-code.zip`)

`tri_d.cpp`, `tri6.log`, `tri7.log` (trichotomy); `nodes_d.py` (nodes at any level), `l7_check.py`, `l7_check.log` (Lemma R2, classes, Lemma INF, exact $H_7$, constants; needs numpy); `w2pipe.py`, `w2pipe_result.txt` (one line per node with byte count and sha256 of the stream), `w2pipe_sum.py`, `w2pipe_sum.log` (totals and controls); `treechk5.cpp`. The streams (287 MB) are not kept; `w2pipe.py` regenerates them in two minutes.
