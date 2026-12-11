# Check of `reductions/d6-shallow-addenda.md` version 1 (open nodes, identification-free sum test, tests on many nodes, plane bound)

Checker: Verifier 2. Read: `reductions/d6-shallow-addenda.md`, 43,670 bytes, md5 `0bf30d99…`; `reductions/d6-light.md` version 8 (83,830 bytes, md5 `275bbeca…`), which differs from the version 7 that I checked only by one pointer sentence and the change note (line diff). Everything reported as computed is exact (integers and rationals); scripts and logs: `verification2/shallow-addenda-check-code.zip`.

## 1. Verdict

| Part | Statement | Verdict |
|---|---|---|
| 1.1, 1.2 | States with ceilings; rules (V), (E), (D), (S+) with caps (c1), (c2), (c3), (F), (H), (M), (G); **Proposition A1** (closed at $\tau$ implies $K_6\le\tau$ on $\mathcal P(\nu,u)$) | **VERIFIED** |
| 1.2 | **Proposition A2** (closed at $\tau$ implies closed at every larger $\tau$) | **VERIFIED** |
| 1.2 | **Corollary A3** (Theorem 9 with "closed by these rules"; $\tau^*=\max(\tau_0,\max_N\tau_N)$) | **VERIFIED**; made explicit in Section 2 below |
| 1.3 | Items 1 to 4, the reading of the designs agent's procedure, remarks (a) to (c) | **VERIFIED**, with one condition to state (Section 3, R1) |
| 1.4 | Cap (c3) on the nodes 101 to 104 | **VERIFIED** (proof) and recomputed exactly |
| 1.5 | Records | sufficient; three additions suggested (Section 3, R3) |
| 2 | **Proposition A4** (a), (b), (c) and the remark on a direct bound for all identifications | **VERIFIED** |
| 3 | Mirror images, **Propositions A5, A6, A7**, the computed remarks | **VERIFIED** |
| 4.1 | The strong form of rigidity is false (counterexample) | **VERIFIED** by exact recomputation; one sentence is imprecise (R4) |
| 4.2 | **Theorem R**, **Lemma R2** (computed), **Corollary R1**, rule (R) | **VERIFIED**, given $\max H_4=\frac{57}{160}$ over all partitions of level 4 |

No error and no gap. Not checked: Section 5 (larger $D$), the [measured] lines, and every program of the author (Section 5 below).

## 2. Corollary A3, stated for a certificate run

What a run must deliver so that Corollary A3 applies, and what it then proves:

1. The run is made at a threshold $\tau_0$ with $63\tau_0\ge M+62f$ (asserted in exact arithmetic), for a list with (H1), (H2). It processes every root ($K_5>\tau_0$) and, up to $\Gamma(Q_0)$ and the tie rule (T), every two-member node required at $\tau_0$, or more nodes.
2. For a node $N$ that is closed at the node itself, let $S_N$ be the exact sum of the sum test and $\beta_N=B-\kappa_6\Omega$. Then $\tau_N=\min(S_N/63,\beta_N)$ is a value at which $(N,u_N)$ is closed: by (S+) at $\tau=S_N/63$, by (D) at $\tau=\beta_N$. This uses that neither the caps (c1), (c2), (c3) nor a certificate depends on $\tau$.
3. For a node closed through a tree, $\tau_N$ is the maximum over the leaves of the tree of the leaf's own value ($\min(S/63,\beta)$ at a leaf closed by (S+) or (D), $K_6$ at an (E) leaf, no contribution from a (V) leaf). (F), (H) and (G) steps do not depend on $\tau$. If the tree contains an (M) step whose condition and children were evaluated at some $\tau'$, then in addition $\tau_N\ge\tau'$: at a smaller threshold the condition may fail and more children are required.
4. Then $K_6(P)\le\tau^*:=\max(\tau_0,\max_N\tau_N)$ for every pair-free $P$ of level 6, and $V_2\le\tau^*/13440$. $\tau^*$ is never below $\tau_0$, whatever the $\tau_N$ are: the set of roots and nodes belongs to $\tau_0$.

Proof as in the text: a root at $\tau^*$ is a root at $\tau_0$; the lower limit of 4b.2(c) increases with $\tau$, so a node required at $\tau^*$ is required at $\tau_0$; by A2 it is closed at $\tau^*\ge\tau_N$; the tie rule and $\Gamma(Q_0)$ do not depend on $\tau$; then Theorem 9 with Proposition A1 in Step 4.

## 3. What was re-derived, and remarks

**A1, rule by rule.** (V): for a full $T$, $P|_T=\nu|_T$. (E): the only completion of a node without free directions is the node. (D): Theorem 5 and $\omega_6(P)\ge\omega_5(P|_T)=\omega_5(\nu|_T)$ for full $T$. (S+): Lemma 1(b); (c1) is the definition of $\mathcal P(\nu,u)$; (c2): $P|_T$ is pair-free, so either $K_5\le f$ or it is a list image by (H1), below the ceiling, agreeing with $\nu$ on every pair of placed labels; (c3): $P|_T$ is a completion of $\nu|_T$, Theorem 5 holds at level 5 with $B_5=3360+\frac{13440N}{4\cdot62\cdot2^{k'}W}$ (the general-$d$ form of the theorem), and $K_5\le13440H_5$. (F): the $k(k-1)+2k+1$ placements exhaust the pair-free positions of two labels. (H): either $K_5(P|_{T'})\le f$, or $P|_{T'}$ is a list image and the restriction of $P$ to the placed labels and $T'$ is one of the extensions. (M): if $K_6(P)>\tau$, the largest value $\kappa''$ on $\mathcal U$ satisfies $A+|\mathcal U|\kappa''>63\tau$, so $\kappa''>\lambda\ge f$; the hyperplane is a list image, and the lowered ceilings $\min(u,\kappa'')$ hold for $P$. (G): $K_5(g(P)|_T)=K_5(P|_{g^{-1}T})$; the stabiliser of the state permutes the children of (H)(ii) and of (M), including their ceilings. The induction is over finite derivations.

**A2.** As in the text; for (M) the condition persists and the children at $\tau_1$ are among those at $\tau$.

**R1 (condition for "the tree alone certifies the node").** A tree below the all-clamped state closes $(N,u)$ for every $u$ exactly when it uses only rules without ceilings: (F), (D), (E), (G) (and (S+) with caps (c3) only). If a leaf of that tree is closed by (V), or by (S+) with caps (c1) or (c2) at the ceiling $f$, the tree is a proof only together with the clamp steps above it. The text's item 1 assumes "(D) at the leaves"; item 2 and remark (a) should repeat that assumption.

**R2 (table of 1.3, row 4).** The row uses $f=\frac{37599099}{7936}$; the published floor is $\frac{9399775}{1984}=\frac{37599100}{7936}$. For the published floor the two columns are $\frac{296095591}{62496}=4737.8327$ and $\frac{592196539}{124992}=4737.8755$. The other rows, the values $M-62(M-f)$ of 1.4 and the row as printed are correct (recomputed exactly).

**R3 (records, 1.5).** Sufficient. Additions: for a cap (c3) the checker should recompute the level-5 block string from the level-6 node itself (the certificate depends on the identification, the bound does not); for (D) leaves the set $\mathcal F'$ behind $\Omega$; for (M) the threshold at which its condition was evaluated (Section 2, item 3).

**A4.** A block of $N_\varphi$ is $E$, $D$ or $E\cup D$; a private block is united only with a private block. So a mixed pair whose block of $Q_0$ or block of $c$ meets $G$ has the status "a label of $G$ lies in both blocks" for every $\varphi$. $\mathrm{cap}_0$, $\mathrm{cap}_1$ are caps of kind (c2) for every $(N_\varphi,u_{N_\varphi})$. Implementation point, as for (S) in 4b.4: the maximum must run over all list images with both prescribed 4-flat restrictions, or over more.

**A5, A6, A7.** The mirror map $g$ (identity on $T_a\cap T_b$, exchanging $a_0$ and $a_1$) is in $G_6$ and carries $\mathcal L_{T_a}$ to $\mathcal L_{T_b}$. A5: the mirror image of $Q_0$ is admitted, so every root cap is $K_1$. A6(a): the mirror image of $c$ on $T_{w\oplus32}$ agrees with $N$ on the labels of $G$, so that hyperplane always costs $K_2$; the necessary condition $K_1+2K_2+60f\le63\tau$ follows. A7: the 62 hyperplanes other than $T_{32}$ come in pairs through the 31 flats, the caps with $\Pi$ = pairs inside $T'\cap T_{32}$ are $s_{T'\cap T_{32}}(K_5(c))$, and $s_G(K_5(c))=K_5(c)$; $\Phi_{Q_0}$ is non-decreasing and right-continuous, so $\lambda(Q_0)$ exists, and $\lambda(Q_0)>\frac{63\tau-K_1}{62}$, so the new condition only removes nodes, each closed by (S+). The computed remarks agree with my list data (smallest $K_5$ of the 1,161 orbits $\frac{4701861}{992}$, $M-K_1\le0.7107$, $K_2-f\ge0.947$ and $0.079$ at the two floors).

**Theorem R.** Re-derived: the decomposition $\hat f_U=P_z+h_U+g_U$; (i) sub-directions are constant on $\pi$; (ii) off the plane $g_U(x)-g_U(p)\le16$ (8 of the 15 functionals, at most 2 each); (iii) $P_{000}=P_{111}=0$; the pointwise bounds; $\mathbb Em_U\le\frac c2$; $\Pr[\ell\in U,\ z\notin\{000,111\}]=\frac38$ for every sub-label in either case, hence $\mathbb E[1_{z\notin\{000,111\}}g_U(p)]=0$; the level-4 partition $P'$ with the single block $Y$, which may contain a pair, so the maximum of $H_4$ over **all** partitions is needed; $\frac14\cdot\frac{51}8$. Corollary R1: the pairs $(w_0,w_1)$ outside $\langle u,v\rangle$ are of type A or B and nothing else; $P$ is a completion of $\mu(\pi,w_0,w_1,t)$ because the three blocks are different; $3360+\frac{160}3(24+\frac{51}{32})=4725$. The discussion of united tops in types A and B is right. Rule (R) is sound for every $\tau\ge4725$ (every completion of $\nu$ is a completion of the sub-node $\mu$).
**Hypothesis.** $\max H_4=\frac{57}{160}$ over all partitions of level 4 (listed in `STATUS.md` as verified by two agents; with the pair lemma for partitions that are not pair-free). I did not re-verify it.

**R4 (wording, 4.1).** "Exactly 30 of its hyperplanes are blind members (those with $a_0\cdot w=1$, i.e. the hyperplanes not containing $a_0$)": 32 hyperplanes do not contain $a_0$; the 30 blind members are those of them whose normal is outside $\langle u,v\rangle$. The count 30 and the conclusion are right.

## 4. Own computations (exact)

- **Tables (1.3, 1.4).** All rows recomputed with rationals (see R2).
- **Cap (c3) on nodes 101 to 104 (1.4).** With my own restriction of the level-6 node to a hyperplane and my own level-5 direct bound (`dbound`, certificates re-checked by `db_check`): on $T_{31}$ and $T_{59}$ exactly the author's values $\frac{286965}{62}$, $\frac{1148595}{248}$, $\frac{143745}{31}$, $\frac{143745}{31}$. The author's eight certificates pass my checker ((C1), (C2), $N$), and their level-5 block strings are restrictions of the nodes under linear identifications (found by search). $K_1$, $K_2$, $\Omega$ of the four nodes agree with my evaluator. Sums: $\frac{49339901}{10416}$, $\frac{131568993}{27776}$, $\frac{98671067}{20832}$, $\frac{32892267}{6944}$ (sum/63), as stated; (S+) holds at $f=\frac{18803685}{3968}$ and $4739.70$ and fails at $\frac{18945}4$ and $\frac{9395193}{1984}$, as stated. My bounds on all 61 other hyperplanes: two near 4630, two between 4735 and 4746 ($T_{27}$, $T_{63}$), all others above 4782, $T_{36}$ at 4830, in agreement with the measured line.
- **A4 (a).** On the 13 published nodes (all 61 hyperplanes, all $\varphi$) and 12 synthetic pairs with up to three private blocks: 198,302 mixed pairs of $\Pi_1$, none with a status depending on $\varphi$, all equal to "common label of $G$". Every mixed pair outside $\Pi_1$ changes with $\varphi$ where both sides have private blocks. The computed remark holds: in nodes 101, 102, 105, 111, 112, 113 every direction of $T\setminus G$ has a label in a private block of $c$; in the other seven $c$ has no private block.
- **Tops.** 203 partitions of the six classes; $\max H_2=\frac38$; 8 tops, each with three blocks of two classes, none uniting the two classes of a direction.
- **Lemma R2.** 7 planes (one of them $p=0,u=11,v=18$), all 1,770 pairs of normals outside $\langle u,v\rangle$, all 8 tops: 99,120 nodes; (R2) and $\frac18\sum M_z+\frac c2=24$ hold in every node. Type A: 36 placed, 12 free, all $M_z=24$ (94,080 nodes); type B: 40 placed, 8 free, $M_z=24,24,24,24,32,32$ (5,040 nodes).
- **Theorem R on completions.** The inequality $\mathbb E\max\hat f_P\le\frac18\sum M_z+\frac m2+\frac14\mathbb E\max\hat f_{P'}$ evaluated exactly (my evaluator for $H_6$ and $H_4$) on 750 random completions of type-A nodes, 750 of type-B nodes and 1,600 of other nodes satisfying (R2) (labels thrown into the top blocks as well, pairs allowed): 0 violations, 77 equalities; the final bound never exceeded. Optimum 0 of the 33 optima is a completion of four of its own nodes with equality at 4725 and $13440H_4(P')=4788$: the bound is sharp.
- **Counterexample of 4.1.** Optimum 0 ($13440H_6=4725$) is 2-blind for exactly one of the 10,416 planes ($p=0$, $u=11$, $v=18$), with a top, and has 60 blind members (all normals except 11, 18, 25). With the two labels of direction 1, 2 or 3 in two new singleton blocks: pair-free, $13440H_6=4705$, 2-blind for no plane, exactly 30 blind members (R4).
- **List representatives.** Each of the 1,161 representatives of the list at $f=4739.70$ is 2-blind for exactly one plane of level 5 (8 lifts to level 6), with a top (pairs (lifts, lifts with a top) and their counts: `[((8, 8), 1161)]`).

## 5. Not checked

- The author's programs (`pbb.cpp`, `pb.cpp`, `hybrid_*.py`, `theoremR_*.py`, `rigidity.py`, `topblind_list.py`, `universal_nodes.py`); I used only the certificate file and the node file as data.
- The [measured] statements (free-direction trees of 1.4, the direct bounds quoted in 4.2 and 4.3), Section 4.3 and 4.4 (which make no claim beyond a description), Section 5.
- Any program that evaluates $\mathrm{cap}_0$, $\mathrm{cap}_1$ or $\Phi_{Q_0}$ on a real list (I have no index of list images at level 6).
- No end-to-end toy run of the rules (H), (M), (V); the proof of A1 is short enough that I relied on the derivation.
- $\max H_4=\frac{57}{160}$.
