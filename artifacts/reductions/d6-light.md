# "d=6 light": continuing the ladder below the $d=5$ end point with a partial $d=5$ list

Author: reductions agent. Version 7 (v2: Section 3 on what the list runs must certify, ties; v3: cap$(T)\ge f$ in test 2, case $M\le f$ in Theorem 3, lower limit on $\Gamma$; findings of the independent check; v4: Section 6a on pruned lists; v5: wording of Section 6a after the independent check, `verification2/d6-light-check.md`, which verifies Sections 1 to 4; v6: Section 4a, the direct bound at a node as an additional test 4, with the conditions a certificate must satisfy, proof, thresholds for general $k$ and test vectors; Section 4b, the shallow search (root, second member, sum test, direct bound) with its completeness theorem for $\tau\ge\frac{M+62f}{63}$; one row added to the table of constants in Section 2; Sections 1 to 4 are otherwise unchanged; v7: three additions to Section 4b after its independent check, listed at the end of Section 4b.7; no statement of v6 is changed). Labels: **[proven]**, **[computed]** (exact), **[estimate]**. Units of $1/13440$ throughout.
Depends on `reductions/d6-feasibility.md` (Theorems 1, 2, Corollary 3: the inherited oscillation correction).

## 0. Summary

| | Statement | Status |
|---|---|---|
| 1 | For $D\ge10$: $\ 13440\max H_D\le\max_PK_6(P)$, and for every pair-free level-6 partition $P$: $K_6(P)\le\widetilde K_6(P)\le\frac1{63}\sum_TK_5(P|_T)$, with $K_5=13440H_5-\frac{141}{62}\omega_5$ (the engine's $K$ for $\Gamma=\frac{589}2$), $K_6=13440H_6-\frac{103}{186}\omega_6$, $\widetilde K_6=\frac1{63}\sum_T13440H_5(P|_T)-\frac{141}{62}\omega_6(P)$. | proven (Lemma 1) |
| 2 | Let $\mathcal L$ be the complete list of pair-free $d=5$ partitions with $K_5>f$ and $M=\max_{\mathcal L}K_5$. A level-6 partition with $K_6>\tau$ has $n>63\frac{\tau-f}{M-f}$ hyperplanes whose restrictions are in $\mathcal L$ ("members"), and the member hyperplanes leave at most $32/n$ directions uncovered. | proven (Proposition 2) |
| 3 | Hence, if $\tau\ge f+\frac{16}{63k}(M-f)$ and no level-6 partition that is a gluing of members plus at most $k$ further directions ($k=1,2,4,8$) has $K_6>\tau$, then $V_2\le\tau/13440$. With $k=2$: $\tau=\frac{8M+55f}{63}$. | proven (Theorem 3) |
| 4 | The gluing search (Section 4) is valid for every $f$, $\tau$; a counterexample cannot be lost. | proven (Proposition 4) |
| 4a | Direct bound at a node: for integer weights satisfying (C1), (C2), $13440H_6(P)\le3360+\frac{80N}{3KW}$ for every completion $P$ of the node. As test 4 it may close any node (it is needed for $k\ge4$ free directions, e.g. $k=8$: $\tau=f+\frac2{63}(M-f)$); with one member placed it gives nothing. | proven (Theorem 5, Propositions 6 to 8); 11 test vectors; brute-force test at levels 3, 4 |
| 4b | **Shallow search.** If $\tau\ge\frac{M+62f}{63}$ and every two-member node (root $Q_0$ with $K_5>\tau$ on $T_{32}$; a list image $c$ with $\frac{63\tau-K_5(Q_0)}{62}<K_5(c)\le K_5(Q_0)$ on a second hyperplane, agreeing with $Q_0$ on the common 4-flat; every identification of private blocks), up to the symmetries fixing the root, is closed by the sum test or by the direct bound, then $V_2\le\tau/13440$. With family A: $f=4738.83$ gives 4738.86 ($0.352594$), $f=4737.79$ gives 4737.83 ($0.352517$), $f=4736.25$ gives 4736.32 ($0.352405$). | proven (Theorem 9); second-agent check pending; needs certified lists |
| 5 | The bound obtained is essentially the list floor: $\tau=f+0.127\,(M-f)$. With family A as the list: $f=4738.83$ (1,185 orbits) gives 4739.04 ($0.352607$); $f=4738.0$ (4,605 orbits) gives 4738.32 ($0.352553$); $f=4736.25$ (37,935) gives 4736.79 ($0.352440$); $f=4735.0$ (about $10^5$) gives 4735.70 ($0.352358$); $f=4733.0$ (about $7\cdot10^5$) gives 4733.95 ($0.352229$). | computed from the family A table; the lists must be certified by the $d=5$ engine |
| 6 | The seven-hyperplane functionals $E_j$ are valid but not needed; single-restriction corrections and frame caps cannot break the end point; the only lever is the list floor $f$. | proven / computed (Sections 5, 6) |

## 1. The chain at level 6

Notation: for a pair-free partition $P$ of level $d$ (labels $(a,b)$, $a\in\mathbb F_2^d\setminus0$): $H_d(P)$, $\omega_d(P)=\mathbb E_U\min_T\mathrm{osc}_T(U)$ (minimum over the $2^d-1$ hyperplanes), $\beta_d=\frac1{2(2^d-1)(2^d-2)}$; $13440\beta_6=\frac{160}{93}$.
From `d6-feasibility.md`: (L5) $H_d(P)\le\mathrm{avg}_TH_{d-1}(P|_T)-\beta_d\,\omega_d(P)$; (Theorem 1) $\omega_d(P)\ge\omega_{d-1}(P|_T)$ for every hyperplane $T$; (Corollary 3) $\max H_D\le\max_Q[H_e(Q)-c\,\omega_e(Q)]$ over pair-free level-$e$ partitions, for $0\le c\le\beta_{e+1}+\dots+\beta_D$.

Fix $\Gamma$ with $\Gamma_6=\frac{832}3\le\Gamma\le\Gamma_D$ (in the runs $\Gamma=\frac{589}2$, valid for $D\ge10$; the lower limit makes $\kappa_6=\frac{\Gamma-832/3}{31}\ge0$, as Corollary 3 requires) and
$$\kappa_5=\frac{\Gamma-224}{31}=\frac{141}{62},\qquad\kappa_6=\kappa_5-\frac{160}{93}=\frac{103}{186},$$
$$K_5(Q)=13440H_5(Q)-\kappa_5\omega_5(Q),\qquad K_6(P)=13440H_6(P)-\kappa_6\omega_6(P),\qquad\widetilde K_6(P)=\frac1{63}\sum_T13440H_5(P|_T)-\kappa_5\,\omega_6(P).$$

**Lemma 1 [proven].** (a) $13440\max H_D\le\max_PK_6(P)$, the maximum over pair-free partitions of level 6. (b) For every pair-free $P$ of level 6: $K_6(P)\le\widetilde K_6(P)\le\frac1{63}\sum_TK_5(P|_T)$.

*Proof.* (a) Corollary 3 with $e=6$ and $c=\kappa_6/13440$: $0\le\kappa_6\le\frac{\Gamma_D-224}{31}-\frac{160}{93}=13440(\beta_7+\dots+\beta_D)$. Only pair-free partitions occur: $\max H_D$ is attained on pair-free partitions (splitting a block that contains $(a,0),(a,1)$ does not decrease $H_D$), and a restriction of a pair-free partition is pair-free (its blocks are subsets of blocks). (b) By (L5) at $d=6$, $13440H_6\le\frac1{63}\sum_T13440H_5(P|_T)-\frac{160}{93}\omega_6(P)$; subtract $\kappa_6\omega_6(P)$: this is $K_6\le\widetilde K_6$. By Theorem 1, $\omega_6(P)\ge\omega_5(P|_T)$ for each $T$, hence $\kappa_5\omega_6(P)\ge\frac1{63}\sum_T\kappa_5\omega_5(P|_T)$. $\square$

So the form "$\max H_D\le E_6:=\max_P\mathrm{avg}_TK_5(P|_T)$" is correct, with exactly the engine's $K_5$ for $\Gamma=\frac{589}2$ inside the average; and the true $\omega_6$ may be kept: a completely known $P$ is tested with $K_6(P)$ (exact $H_6$ and $\omega_6$), which is smaller.
**[computed]** On $P_6$ (designs agent's values: $H_6=4725$, $\omega_6=\frac{81}{16}$, $\mathrm{avg}_T13440H_5=4735.16$, $\mathrm{avg}_TK_5=4729.56$): $K_6=4722.20\le\widetilde K_6=4723.65\le\mathrm{avg}_TK_5=4729.56$.

## 2. What a counterexample looks like

Let $f$ be a number and $\mathcal L$ a set of pair-free $d=5$ partitions, closed under the symmetry group $G_5$ (affine group of $\mathbb F_2^5$ and the global exchange of the two labels of every direction; order 639,959,040) and under renaming of blocks, with

(H) $\ \mathcal L\supseteq\{Q:\ K_5(Q)>f\}$, and $M\ge K_5(Q)$ for all pair-free $Q$ (if $\mathcal L=\{K_5>f\}$ exactly, $M=\max_{\mathcal L}K_5$, or $M=f$ if $\mathcal L=\varnothing$).

For a pair-free $P$ of level 6 call a hyperplane $T_w$ ($w\in\mathbb F_2^6\setminus0$, $T_w=\{a:a\cdot w=0\}$) a **member** if $P|_{T_w}\in\mathcal L$ (identifying $T_w\cup\{0\}$ with $\mathbb F_2^5$ by any linear isomorphism; $\mathcal L$ is closed). Let $\mathcal M\subseteq\mathbb F_2^6\setminus0$ be the set of normals of members, $n=|\mathcal M|$, and $F=\{a\ne0:\ a\cdot w=1\ \forall w\in\mathcal M\}$ the set of directions that lie in no member hyperplane.

**Proposition 2 [proven].** Let $f<\tau$, $f<M$, and let $P$ satisfy $\frac1{63}\sum_TK_5(P|_T)>\tau$ (in particular if $K_6(P)>\tau$). Then
(a) $n\,(M-f)>63\,(\tau-f)$;
(b) $F=\varnothing$, or $|F|=2^{6-r}$ with $r=\operatorname{rank}\mathcal M$ and $n\le2^{r-1}=32/|F|$;
(c) consequently $|F|<\dfrac{32\,(M-f)}{63\,(\tau-f)}$. In particular, for $k\in\{1,2,4,8,16\}$: $\ \tau\ge f+\frac{16}{63k}(M-f)\ \Rightarrow\ |F|\le k$; and $\tau\ge f+\frac{32}{63}(M-f)\Rightarrow F=\varnothing$.

*Proof.* (a) A non-member has $K_5\le f$ by (H), a member has $K_5\le M$: $63\tau<\sum_TK_5\le nM+(63-n)f$. (b) $n\ge1$ by (a). If $a_0\in F$, then $F=\{a_0+v:\ v\cdot w=0\ \forall w\in\mathcal M\}$ (none of these is 0, because $a_0\cdot w=1$ for $w\in\mathcal M$), so $|F|=|\mathcal M^\perp|=2^{6-r}$. The functional $w\mapsto a_0\cdot w$ is non-zero on $\langle\mathcal M\rangle$ and equal to 1 on $\mathcal M$, so $\mathcal M$ lies in a coset of a hyperplane of $\langle\mathcal M\rangle$: $n\le2^{r-1}$. (c) If $F\ne\varnothing$: $|F|\le32/n<32(M-f)/(63(\tau-f))$. If $\tau\ge f+\frac{16}{63k}(M-f)$ this is $<2k$, and $|F|$ is a power of 2. $\square$

(The rank argument "8 distinct normals span dimension $\ge4$" is the special case $n\ge8\Rightarrow|F|\le4$; (b) is sharper: already $n\ge5$ gives $|F|\le4$, $n\ge9$ gives $|F|\le2$, $n\ge17$ gives $|F|\le1$, $n\ge33$ gives $F=\varnothing$. Three members on a line $w,w',w+w'$ already cover all 63 directions.)

**Theorem 3 [proven].** Assume (H), $k\in\{1,2,4,8,16\}$ and $\tau\ge f+\frac{16}{63k}(M-f)$ (or $k=0$ and $\tau\ge f+\frac{32}{63}(M-f)$). Let $\mathcal P_k(\mathcal L)$ be the set of pair-free level-6 partitions whose member hyperplanes leave at most $k$ directions uncovered. If $K_6(P)\le\tau$ for every $P\in\mathcal P_k(\mathcal L)$, then $\max_PK_6(P)\le\tau$, hence $\max H_D\le\tau/13440$ for the $D$ of Lemma 1 and
$$V_2\le\frac{\tau}{13440}.$$

*Proof.* Let $c=\frac{16}{63k}$ (resp. $\frac{32}{63}$); $0<c\le1$. If $M\le f$, then $\tau\ge f+c(M-f)\ge M$ (because $(1-c)(f-M)\ge0$), and $K_6(P)\le\frac1{63}\sum_TK_5(P|_T)\le M\le\tau$ for every $P$ by Lemma 1(b) and (H): nothing to prove. If $M>f$, the hypothesis gives $\tau>f$, so Proposition 2 applies: if $K_6(P)>\tau$ then $\frac1{63}\sum_TK_5(P|_T)>\tau$ (Lemma 1(b)), so $P\in\mathcal P_k(\mathcal L)$ by Proposition 2(c), contradicting the assumption on $\mathcal P_k(\mathcal L)$. Finally Lemma 1(a) and $V_2\le\max H_D$. $\square$

$\mathcal P_k(\mathcal L)$ is finite: such a $P$ is determined by its members (each one of finitely many images of list elements) on the covered directions, and by the blocks of at most $2k$ further labels.

**Constants.** $\tau_k(f)=f+\frac{16}{63k}(M-f)$:

| free part to be completed by hand | members forced | $\tau-f$ |
|---|---|---|
| none ($k=0$) | $n\ge33$ | $0.508\,(M-f)$ |
| 1 direction (2 labels) | $n\ge17$ | $0.254\,(M-f)$ |
| 2 directions (4 labels) | $n\ge9$ | $0.127\,(M-f)$ |
| 4 directions (8 labels) | $n\ge5$ | $0.063\,(M-f)$ |
| 8 directions (16 labels) | $n\ge3$ | $0.032\,(M-f)$ |
| 16 directions (32 labels) | $n\ge2$ | $0.016\,(M-f)$ |

Recommendation: $k=2$, $\tau=\frac{8M+55f}{63}$. Going from $k=2$ to $k=4$ or 8 gains $0.06\,(M-f)$ resp. $0.10\,(M-f)$, i.e. 0.15 to 0.25 units for $M-f=2.5$, and costs a direct-mode completion of 4 or 8 directions at level 6; $k=1$ loses $0.13\,(M-f)$. (The proposal "8 members, rank 4, 8 free labels" is $k=4$ with the constant $\frac19$ instead of the sharp $\frac4{63}$.) In the search of Section 4 the choice of $k$ is not an input: the sum test decides. For $k\ge4$ the completion of the free part is not done by enumeration but with the direct bound of Section 4a (test 4).

**Remarks.** (i) $M$ enters with weight $\frac{16}{63k}$ only. Sharpening the value of members (their true $K_5$, the pair term of Section 6, the true $\omega_6$) therefore moves $\tau$ by at most 0.13 per unit: **the bound is essentially the list floor $f$**. (ii) Nothing is assumed about hyperplanes that are not members except $K_5\le f$; in particular no direct bound at level 6 is needed (it becomes useful as an additional test when $k\ge4$: Section 4a). (iii) $K_5\le M$ for members rests on the same list being complete above $f$; no separate run "nothing above $M$" is needed.

## 3. What the list runs must certify

**The statement.** For a floor $f$ and $\Gamma=\frac{589}2$, with $K_5(Q)=13440H_5(Q)-\frac{141}{62}\omega_5(Q)$ and $\omega_5(Q)=\mathbb E_U\min_T\mathrm{osc}_T(U)$ (minimum over all 31 hyperplanes, exact):

> (CERT$_f$) Every pair-free partition $Q$ of the 62 labels of level 5 with $K_5(Q)>f$ is equivalent under $G_5$ (and renaming of blocks) to a partition of the output set $\mathcal R_f$.

Here $G_5$ is generated by the linear maps $a\mapsto Aa$, $A\in GL(5,2)$, acting on labels by $(a,b)\mapsto(Aa,b)$; the 32 translations $x_0$, acting by $(a,b)\mapsto(a,\,b+a\cdot x_0)$; and the global exchange $(a,b)\mapsto(a,1-b)$. Its order is $32\cdot9{,}999{,}360\cdot2=639{,}959{,}040$. $H_5$, $\omega_5$ and $K_5$ are invariant under $G_5$ (the exchange maps $\hat f_U$ to $-\hat f_U=\hat f_{U^c}$).

- This is what the $d=5$ engine proves when run at threshold $\tau_5=f$ with $\Gamma=\frac{589}2$ in list mode: it reports every leaf with $K_5>f$ (rule (iv) of G11, with exact $H_5$ and $\omega_5$), and its search covers every pair-free $Q$ with $K_5>f$ up to the symmetries it uses, all of which are elements of $G_5$.
- **Supersets are allowed.** The gluing step sets $\mathcal L$ = the closure of $\mathcal R_f$ under $G_5$. Elements with $K_5\le f$ in the output do no harm: Proposition 2 uses only "non-member $\Rightarrow K_5\le f$" and "$K_5\le M$ for all $Q$", with $M:=\max(f,\max_{\mathcal R_f}K_5)$.
- **Duplicates and representatives.** The output may contain several partitions of the same orbit, in any order, and any element of an orbit may serve as its representative; nothing in Sections 2 and 4 depends on the choice. The gluing step needs each orbit once: reduce $\mathcal R_f$ by a canonical form under $G_5$ and block renaming (e.g. the lexicographically smallest block string with blocks numbered in order of first appearance; or any complete invariant), and keep for each orbit one block string and the exact $H_5$ (as $13440H_5$), $\omega_5$, $K_5$.
- **Comparing two engines.** Two independent runs at the same $f$ need not produce the same output set. They agree if their sets of canonical forms restricted to $K_5>f$ are equal: by (CERT$_f$) for both runs, each of these sets equals the set of all orbits with $K_5>f$. Values are compared as exact rationals. (Useful cross-checks, not part of the proof: orbit counts per level against family A; orbit length $|G_5|/|\mathrm{Stab}|$; the multiset of the 31 hyperplane values per orbit.)
- Only pair-free $Q$ are required (Lemma 1: all restrictions of a pair-free level-6 partition are pair-free). A non-pair-free partition in the output must be removed before the gluing step or kept as a harmless superset element; it is never needed.
- Completeness above $f$ is the only property used. In particular no separate statement "nothing above $M$" is needed, and the list need not be "the plateau".

**[computed] Expected lists** (family A of `structure/predictions-d5.md`, all 6,105,121 orbits evaluated exactly, `d6-feasibility.md` Section 6; other families are not excluded until the engine has run). $K_5$ ranges per level of $13440H_5$: 4745.32: 4739.78 … 4740.49 (1,161 orbits); 4743.63: 4738.01 … 4738.83 (3,444); 4742.78: 4737.35 … 4737.79 (292); 4741.94: 4736.25 … 4737.38 (33,346); 4741.09: 4735.58 … 4736.23 (11,378); 4740.24: 4734.70 … 4735.48 (96,869).

| floor $f$ | orbits with $K_5>f$ | $\tau=\frac{8M+55f}{63}$ | bound on $V_2$ |
|---|---|---|---|
| 4740.49 (empty list: the present end point) | 0 | 4740.49 | 0.352715 |
| 4739.70 | 1,161 (the optimal plateau) | 4739.80 | 0.352664 |
| 4738.83 | 1,185 | 4739.04 | 0.352607 |
| 4738.00 | 4,605 | 4738.32 | 0.352553 |
| 4737.39 | 4,857 | 4737.78 | 0.352514 |
| 4737.00 | 6,843 | 4737.44 | 0.352488 |
| 4736.25 | 37,935 | 4736.79 | 0.352440 |
| 4735.58 | about 49,300 | 4736.20 | 0.352396 |
| 4735.00 | 91,397 … 144,962 | 4735.70 | 0.352358 |
| 4734.00 | 184,139 … 224,141 | 4734.82 | 0.352293 |
| 4733.00 | 671,570 … 742,987 | 4733.95 | 0.352229 |
| 4731.00 | 2.99 … 3.52 million | 4732.21 | 0.352099 |

(Floors $\ge4736.25$: exact counts of pair-free orbits from `reductions/familyA-K5-table.zip`, which lists the representatives with exact $H_5$, $\omega_5$, $K_5$; all representatives of the three top levels are pair-free, 308 of the 33,346 at level 4741.94 are not and are excluded. Lower floors: `list_sizes.py`, from the 1/8-histogram of $\omega_5$, not filtered for pair-freeness; two numbers where the histogram leaves the count open.)

The method stops, in principle, only at $\max K_6$ (about 4722.6: $H_6=4725$, $\omega_6\ge4.375$ on the known optima); in practice at the smallest $f$ for which the $d=5$ engine can enumerate and certify all leaves.

## 4. The gluing step: specification

Level 6: directions $a=1..63$ (bit masks), label $(a,b)$ has index $2(a-1)+b$, $T_w=\{a:a\cdot w=0\}$, $w=1..63$ (31 directions, 62 labels each). Three hyperplanes $T_w,T_{w'},T_{w+w'}$ meet in a common 4-flat (15 directions) and cover all 63 directions; two hyperplanes meet in a $d=4$ instance (15 directions, 30 labels); $j$ independent hyperplanes leave $2^{6-j}$ directions uncovered and make all hyperplanes $T_w$, $w$ an odd-weight combination of the $j$ normals, complete ($2^{j-1}$ hyperplanes).

**State.** `blk[126]` (block or free), $m$ blocks; for every hyperplane: complete or not; if complete its exact $H_5,\omega_5,K_5$; a flag "clamped" ($P|_T\notin\mathcal L$ is assumed in the subtree).

**Root.** $T_{32}=\{a<32\}$ carries a representative $Q_0$ of an orbit of $\mathcal L$ with $K_5(Q_0)>\tau$; every orbit with $K_5>\tau$ is used as a root. WLOG $K_5(P|_T)\le K_5(Q_0)$ for all $T$: the root is a hyperplane with the largest $K_5$.

*Ties.* Many members have equal $K_5$. The normalisation only says "$T_{32}$ is **one of** the hyperplanes of $P$ with the largest $K_5$, and $P|_{T_{32}}$ is the chosen representative of its orbit". Therefore every comparison with the root must be **non-strict**: a candidate or a completed hyperplane is rejected only if its $K_5$ is strictly larger than $K_5(Q_0)$; hyperplanes with $K_5=K_5(Q_0)$, of the root's orbit or of another orbit, must be accepted. With this rule a partition with $t$ hyperplanes of maximal $K_5$ is found $t$ times (from each of them as root, possibly as images of each other); that is harmless. An implementation that wants fewer repetitions may use a finer total preorder instead: fix an order of the orbits ($K_5$ descending, then orbit index ascending), take as root a hyperplane whose orbit comes first, and reject a candidate or a completed hyperplane only if its orbit comes **strictly before** the root's orbit. Hyperplanes of the root's own orbit must still be accepted without further condition (no rule of the form "the second member has a larger index than the root within the orbit" is justified, because the stabiliser of the root has already been used to fix the representative). The stabiliser of $Q_0$ in $G_5$ and the maps of level 6 that fix $T_{32}$ pointwise may be used to reduce the choices of the second hyperplane, but only as a group acting on the node; this is optional.

**Tests at a node** (each alone is sufficient to discard the node):
1. A hyperplane that has become complete is evaluated exactly. Discard the node if its $K_5>K_5(Q_0)$ (strictly), or if it is clamped and its restriction is in $\mathcal L$ (in particular if it is clamped and its $K_5>f$; with $\mathcal L=\{K_5>f\}$ the two conditions coincide). A clamped hyperplane that completes with a restriction outside $\mathcal L$ is kept with its exact value, which is $\le f$.
2. Sum test: discard unless $\sum_{T\ \rm complete}K_5(P|_T)+\sum_{T\ \rm incomplete}\mathrm{cap}(T)>63\tau$, where for an incomplete hyperplane
$$\mathrm{cap}(T)=\begin{cases}f&\text{if $T$ is clamped,}\\ \max\big\{f,\ \max\{K_5(c):\ c\in\mathcal L\ \text{consistent with the placed labels of }T,\ K_5(c)\le K_5(Q_0)\}\big\}&\text{otherwise}\end{cases}$$
(the inner maximum is $-\infty$ if there is no such $c$, so $\mathrm{cap}(T)\ge f$ in every case). The maximum with $f$ is needed: an unclamped incomplete hyperplane may still be a non-member of a partition in the node, with any $K_5\le f$, and when $\mathcal L$ is a strict superset of $\{K_5>f\}$ its consistent elements may all have $K_5<f$.
3. (optional) Let $\Omega$ be a lower bound of $\omega_6$ over the completions of the node (e.g. $\mathbb E\,o_{\rm pair}$ of Section 6 for two placed members; the views of all complete hyperplanes in general). In test 2 the term of a complete hyperplane may be replaced by $13440H_5-\kappa_5\max(\omega_5,\Omega)$, and the cap of an incomplete unclamped hyperplane by $\max\{f,\ \max_c[13440H_5(c)-\kappa_5\max(\omega_5(c),\Omega)]\}$ over its consistent elements $c$. Valid because $K_6\le\widetilde K_6$ (proof below).
4. (optional) Direct bound: discard the node if a certified upper bound $B$ of $13440H_6$ over the completions of the node satisfies $B-\kappa_6\Omega\le\tau$. Statement, certificate conditions and proof: Section 4a (Theorem 5, Proposition 7).

**Branching.** Choose an incomplete, unclamped hyperplane $T$ (fewest candidates first). Children: (i) for every image $c$ of a list element on $T$ (**every** element of $\mathcal L$, also those with $K_5\le f$ if $\mathcal L$ is a superset) that is consistent with the placed labels of $T$ (a bijection between the blocks of $c$ that contain placed labels and the node's blocks meeting $T$) and has $K_5(c)\le K_5(Q_0)$, and for every injective assignment of the remaining blocks of $c$ to node blocks without a label in $T$ or to new blocks: place the labels of $T$; (ii) the child "$T$ is not a member": clamp $T$, meaning that in this subtree $P|_T\notin\mathcal L$ is assumed, which implies $K_5(P|_T)\le f$ by (H); nothing else is assumed about $T$, and its labels stay free.
Candidate generation is by index look-up, as in the $d=5$ engine: the second hyperplane agrees with the root on a $d=4$ instance (15 of its 31 directions), a third independent one has 23 directions fixed, a fourth 27.

**Leaves.** (i) All 126 labels placed: report $P$ iff $K_6(P)>\tau$ (exact $H_6$ and $\omega_6$; a cheaper sufficient test is $\frac1{63}\sum_TK_5\le\tau$). (ii) Every incomplete hyperplane is clamped and free directions remain: if test 2 (all caps equal to $f$ here) does not discard the node, place the free directions in all pair-free ways (for a direction: $(a,0)$ and $(a,1)$ into two different blocks, existing or new; $m^2+m+1$ ways) and treat each result as in (i); test 1 may be applied to the completed hyperplanes (a completion in which a clamped hyperplane has its restriction in $\mathcal L$ belongs to another branch), but is not needed for validity, since (i) tests $K_6$ exactly. With more than two free directions the enumeration is replaced by test 4 and, where that fails, by branching on one free direction at a time (Section 4a.3).

**Proposition 4 [proven].** For every $f\le\tau$ and every $\mathcal L$ with (H): if the search reports nothing, then $\max_PK_6(P)\le\tau$.

*Proof.* Let $K_6(P)>\tau$, $P$ pair-free. By the symmetry of level 6 (the affine group of $\mathbb F_2^6$ is transitive on hyperplanes, and the stabiliser of $T_{32}$ induces the affine group of level 5 on it; the global label exchange is a symmetry of both levels) we may assume that $T_{32}$ has the largest $K_5$ among the hyperplanes of $P$ and that $P|_{T_{32}}$ is the representative of its orbit. By Lemma 1(b), $K_5(P|_{T_{32}})\ge\frac1{63}\sum_TK_5(P|_T)\ge K_6(P)>\tau\ge f$, so $P|_{T_{32}}\in\mathcal L$ and it is one of the roots. Say a node *contains* $P$ if $P$ extends its placed labels with the same block structure and every clamped hyperplane is a non-member of $P$. The root contains $P$. If a node contains $P$ and branches on $T$: either $P|_T\in\mathcal L$, then $P|_T$ is one of the candidates of (i) (it is consistent, has $K_5\le K_5(Q_0)$, and induces an assignment of its other blocks), and that child contains $P$; or $P|_T\notin\mathcal L$ and child (ii) contains $P$. No test discards a node containing $P$: test 1 by the normalisation and the definition of "contains"; test 2 because $\sum_TK_5(P|_T)>63\tau$ and each term is at most the term used: a complete hyperplane contributes its exact value; an incomplete clamped one is a non-member of $P$, so $K_5(P|_T)\le f=\mathrm{cap}(T)$; an incomplete unclamped one is either a non-member, $K_5(P|_T)\le f\le\mathrm{cap}(T)$, or a member, and then $P|_T$ is a consistent element with $K_5\le K_5(Q_0)$, so $K_5(P|_T)\le\mathrm{cap}(T)$; test 3 (clamped incomplete hyperplanes keep the term $f$) because $63\tau<63K_6(P)\le\sum_T\big(13440H_5(P|_T)-\kappa_5\omega_6(P)\big)$ (Lemma 1(b)), and for each $T$, by $\omega_6(P)\ge\max(\Omega,\omega_5(P|_T))$, the summand is at most $13440H_5(P|_T)-\kappa_5\max(\omega_5(P|_T),\Omega)\le K_5(P|_T)$, which is at most $f$ for a non-member and at most the stated maximum for a member. Every branching step completes or clamps a hyperplane, so after finitely many steps $P$ is in a leaf, where it is reported. $\square$

Proposition 2 says how early the search dies when $\tau\ge f+\frac8{63}(M-f)$: a node in which all incomplete hyperplanes are clamped and at least 4 directions are free has at most 8 complete hyperplanes and fails test 2 ($8M+55f\le63\tau$). With fewer than 9 members a partition cannot reach $\tau$; with 9 it is determined up to 2 directions.

**[estimate] Cost.** Roots: the elements with $K_5>\tau$ (for $f=4738.83$, $\tau=4739.04$: the 1,161 plateau orbits). Second hyperplanes: for each of the 31 $d=4$ restrictions of the root, the list elements having an equal restriction (the plateau partitions share few $d=4$ types: values 4788, 4774, …). A pair has 16 free directions, all inside the third hyperplane of the line; the 60 other hyperplanes have 23 directions placed, so most have no consistent element and test 2 kills the node unless at least $63\frac{\tau-f}{M-f}\ge8$ hyperplanes can still be members. One exact evaluation of a complete $P$ costs $2^{m-1}\cdot64$ operations for $H_6$ and $2^{m-1}\cdot63\cdot32$ for $\omega_6$ ($m\le14$: below 20 ms). I expect the gluing step to be small compared with producing the list; the unknown is the number of consistent pairs (the number of plateau images sharing a $d=4$ restriction).

## 4a. The direct bound at a node (test 4): statement for the certificate-grade program

This section adds one test to the search of Section 4: an upper bound for $13440H_6$ over **all** completions of a node, certified by a system of integer weights. It is Theorem 1 of `structure/pruning-bounds.md` (the additive penalty bound, stated there for every level $d$), written in integers; the proof is repeated here in that form so that the section can be implemented and checked on its own. Test vectors: `reductions/d6-direct-bound-vectors.txt`.

### 4a.1 Node and completions

Level $d$ (in the search $d=6$; statement and proof are the same for every $d$): $m=2^d$ points, $n=2(m-1)$ labels, $\chi_a(x)=(-1)^{a\cdot x}$. The label $(a,b)$ covers $x$ iff $a\cdot x+b=1$: $(a,1)$ covers $x$ iff $\chi_a(x)=+1$, $(a,0)$ iff $\chi_a(x)=-1$. The *contribution* of the label $(a,b)$ is the function $(-1)^{b+1}\chi_a$.

A **node** is the block string of the search state and nothing else:

- (N1) a set $F$ of **free** directions: for $a\in F$ neither $(a,0)$ nor $(a,1)$ is placed; for $a\notin F$ both are placed. No direction is half placed.
- (N2) the placed labels are partitioned into non-empty blocks $B_0,\dots,B_{k-1}$; $K=2^k$.

A **completion** of the node is a partition $P$ of all $n$ labels such that two placed labels lie in one block of $P$ **if and only if** they lie in one $B_i$. So $P$ has $k$ pairwise distinct blocks $C_i\supseteq B_i$ and any number of *new* blocks, which consist of free labels only. $P$ need not be pair-free.

- (N3) **What the search must guarantee:** every partition for which the subtree below the node is responsible is a completion of the node.

How (N1) to (N3) hold in the search of Section 4:

- (N1): labels are placed a whole hyperplane at a time (root, children of type (i)) or, when free directions are completed by hand, a whole direction at a time. As long as nothing has been placed by hand, $F=\{a:\ a\cdot w=1$ for every placed hyperplane $T_w\}$.
- (N2): the $B_i$ are the blocks of `blk`.
- (N3): "the node contains $P$" (proof of Proposition 4) says exactly that $P$ extends the placed labels with the same block structure. A child of type (i) maps the blocks of the candidate that contain placed labels bijectively to the node's blocks meeting $T$ and the remaining ones injectively to other node blocks or to new blocks; so it never merges two blocks of the node and never splits one. Clamping places nothing.
- The normals of the members, the clamps and the values of the complete hyperplanes do not enter the bound. It is a function of the block string.
- **Warning.** A program that leaves open whether two of its blocks are the same block of $P$ (for instance blocks of two members that are "not yet matched") does not have (N3) in that state: the proof uses that the keep bits of $B_0,\dots,B_{k-1}$ are independent. The bound may be applied only after the identification of the blocks has been decided, once for each alternative.

### 4a.2 The certificate and the bound

For a keep pattern $z\in\{0,1\}^k$ ($z_i=1$: block $i$ is kept):
$$P_z(x)=\sum_{i:\,z_i=1}\ \sum_{(a,b)\in B_i}(-1)^{b+1}\chi_a(x),\qquad P^*_z=\max_xP_z(x),\qquad g_z(x)=\tfrac12\big(P^*_z-P_z(x)\big).$$
$g_z(x)$ is a non-negative integer: $P_z(x)$ is a sum of one term $\pm1$ for each kept placed label, so all values of $P_z$ have the same parity.

A **certificate** is an integer $W\ge1$ and integers $w_a^+(z),w_a^-(z)$ for $a\in F$ and $z\in\{0,1\}^k$ such that

- **(C1)** $0\le w_a^\pm(z)\le W$ for all $a$, $z$ and both signs;
- **(C2)** for every $z$ and every point $x$: $\displaystyle\sum_{a\in F}w_a^{\sigma_a(x)}(z)\ \le\ W\,g_z(x)$, where $\sigma_a(x)\in\{+,-\}$ is the sign of $\chi_a(x)$.

These are $2^k\cdot2^d$ inequalities; in each of them every free direction enters with exactly one of its two weights, the one whose sign agrees with $\chi_a(x)$.

**Placements.** For a completion $P$ and a free direction $a$: $(i,j)$ with $i\ne j$ if $(a,1)\in C_i$ and $(a,0)\in C_j$; $(i,*)$ if $(a,1)\in C_i$ and $(a,0)$ lies in a new block; $(*,j)$ if $(a,1)$ lies in a new block and $(a,0)\in C_j$; $(*,*)$ if the two labels lie in two different new blocks. These are $k(k-1)+2k+1$ placements. (The remaining case, both labels in one block, occurs only if $P$ is not pair-free.) Define the integers
$$\begin{aligned}
L_a(i,j)&=4\Big[\sum_{z:\,z_i=1,z_j=0}w_a^+(z)+\sum_{z:\,z_i=0,z_j=1}w_a^-(z)\Big],&
L_a(i,*)&=2\Big[\sum_{z:\,z_i=1}w_a^+(z)+\sum_{z:\,z_i=0}w_a^-(z)\Big],\\
L_a(*,j)&=2\Big[\sum_{z:\,z_j=1}w_a^-(z)+\sum_{z:\,z_j=0}w_a^+(z)\Big],&
L_a(*,*)&=\sum_z\big(w_a^+(z)+w_a^-(z)\big),
\end{aligned}$$
$$N\ =\ 2W\sum_zP^*_z\ +\ |F|\,K\,W\ -\ \sum_{a\in F}\ \min_oL_a(o),$$
the minimum over all $k(k-1)+2k+1$ placements $o$.

**Theorem 5 [proven] (direct bound).** Let the node satisfy (N1), (N2) and let $(W,w)$ satisfy (C1) and (C2). Then for every completion $P$ of the node, pair-free or not,
$$4nKW\,\big(H_d(P)-\tfrac14\big)\ \le\ N,\qquad\text{that is}\qquad 13440\,H_d(P)\ \le\ B:=3360+\frac{13440\,N}{4nKW}\qquad\Big(d=6:\ B=3360+\frac{80\,N}{3KW}\Big).$$

*Proof.* Let $P$ be a completion with blocks $C_0,\dots,C_{k-1}$ ($C_i\supseteq B_i$, pairwise distinct by the definition of a completion) and new blocks $D_1,\dots,D_r$. Every block is kept independently with probability $\frac12$; let $z_i$ be the keep bit of $C_i$ and $y_j$ that of $D_j$. Then $z$ is uniform on $\{0,1\}^k$, and $y$ is uniform and independent of $z$. Let $U$ be the set of kept labels and $\hat f_U(x)=\sum_{(a,b)\in U}(-1)^{b+1}\chi_a(x)$. The label $(a,b)$ covers $x$ iff $(-1)^{b+1}\chi_a(x)=1$, so the number of labels of $U$ covering $x$ is $\frac12|U|+\frac12\hat f_U(x)$; and $\mathbb E|U|=\frac n2$. Hence
$$H_d(P)=\frac1n\,\mathbb E\max_x\#\{\ell\in U:\ \ell\text{ covers }x\}=\frac14+\frac1{2n}\,\mathbb E\max_x\hat f_U(x).\tag{1}$$
Call a free direction $a$ *active with sign $+$* if $(a,1)\in U$ and $(a,0)\notin U$, *active with sign $-$* if $(a,0)\in U$ and $(a,1)\notin U$, and *inactive* otherwise; if both labels are kept their contributions cancel. Let $A$ be the set of active directions and $s_a$ their signs. A placed label of $B_i$ is kept iff $z_i=1$, and by (N1) every other label belongs to a free direction, so
$$\hat f_U(x)=P_z(x)+\sum_{a\in A}s_a\chi_a(x).\tag{2}$$
*Pointwise step.* Fix the keep bits and a point $x$, and let $A^-=\{a\in A:\ \sigma_a(x)\ne s_a\}$. Then $\sum_{a\in A}s_a\chi_a(x)=|A|-2|A^-|$, and
$$\sum_{a\in A}w_a^{s_a}(z)=\sum_{a\in A\setminus A^-}w_a^{\sigma_a(x)}(z)+\sum_{a\in A^-}w_a^{s_a}(z)\ \le\ \sum_{a\in F}w_a^{\sigma_a(x)}(z)+W\,|A^-|\ \le\ W\,g_z(x)+W\,|A^-|,$$
using $w\ge0$ (the first sum is extended to all of $F$), $w\le W$ (second sum) and (C2). So $2g_z(x)+2|A^-|\ge\frac2W\sum_{a\in A}w_a^{s_a}(z)$ and
$$P_z(x)+\sum_{a\in A}s_a\chi_a(x)=P^*_z-2g_z(x)+|A|-2|A^-|\ \le\ P^*_z+\sum_{a\in A}\Big(1-\frac{2\,w_a^{s_a}(z)}W\Big).$$
The right side does not depend on $x$. With (2):
$$\max_x\hat f_U(x)\ \le\ P^*_z+\sum_{a\in F}\mathbf 1[a\text{ active}]\,\Big(1-\frac{2\,w_a^{s_a}(z)}W\Big).\tag{3}$$
*Expectation.* $\mathbb E\,P^*_z=\frac1K\sum_zP^*_z$ because $z$ is uniform. The expectation $e_a$ of the summand of $a$ in (3) depends only on the joint law of $z$ and of the keep bits of the blocks that contain $(a,1)$ and $(a,0)$:

- $(a,1)\in C_i$, $(a,0)\in C_j$, $i\ne j$: $a$ is active with sign $+$ iff $z_i=1,z_j=0$ and with sign $-$ iff $z_i=0,z_j=1$. So $e_a=\frac1K\big[\sum_{z_i=1,z_j=0}(1-\frac{2w_a^+(z)}W)+\sum_{z_i=0,z_j=1}(1-\frac{2w_a^-(z)}W)\big]=\frac12-\frac{L_a(i,j)}{2KW}$.
- $(a,1)\in C_i$, $(a,0)$ in a new block with bit $y$ (uniform and independent of $z$): sign $+$ iff $z_i=1,y=0$; sign $-$ iff $z_i=0,y=1$. So $e_a=\frac1{2K}\big[\sum_{z_i=1}(1-\frac{2w_a^+(z)}W)+\sum_{z_i=0}(1-\frac{2w_a^-(z)}W)\big]=\frac12-\frac{L_a(i,*)}{2KW}$.
- $(a,1)$ in a new block with bit $y$, $(a,0)\in C_j$: sign $+$ iff $y=1,z_j=0$; sign $-$ iff $y=0,z_j=1$. So $e_a=\frac1{2K}\big[\sum_{z_j=0}(1-\frac{2w_a^+(z)}W)+\sum_{z_j=1}(1-\frac{2w_a^-(z)}W)\big]=\frac12-\frac{L_a(*,j)}{2KW}$.
- two different new blocks: their bits are uniform, independent of each other and of $z$, so for every $z$ each sign has probability $\frac14$: $e_a=\frac1{4K}\sum_z\big(2-\frac{2(w_a^+(z)+w_a^-(z))}W\big)=\frac12-\frac{L_a(*,*)}{2KW}$.
- both labels in one block (old or new): $a$ is never active, $e_a=0\le\frac12-\frac{L_a(*,*)}{2KW}$. Indeed $L_a(*,*)\le KW$: for each $z$ let $x^*$ be a maximiser of $P_z$; (C2) at $x^*$ reads $\sum_aw_a^{\sigma_a(x^*)}(z)\le0$, so $w_a^{\sigma_a(x^*)}(z)=0$, and the other weight is at most $W$ by (C1).

Whether a new block is shared by several free directions plays no role: (3) is a sum over the directions and only the expectation of each summand is used. In every case $e_a\le\frac12-\frac1{2KW}\min_oL_a(o)$, so
$$\mathbb E\max_x\hat f_U(x)\ \le\ \frac1K\sum_zP^*_z+\frac{|F|}2-\frac1{2KW}\sum_{a\in F}\min_oL_a(o)=\frac N{2KW},$$
and (1) gives $H_d(P)\le\frac14+\frac N{4nKW}$. $\square$

**Remarks.**

1. *Relation to `structure/pruning-bounds.md`.* With $c_a(z,\pm)=2w_a^\pm(z)/W$, (C1) is "$c\in[0,2]$", (C2) is condition (F) there, $\frac12-\frac{L_a(o)}{2KW}=V_a(o)$, and Theorem 5 is Theorem 1 there. Condition (F') there is (C2) grouped by sign classes (points with the same signs $(\sigma_a(x))_{a\in F}$; only the smallest $g_z$ of a class matters), and its integer form stores a weight for one sign per $(a,z)$ only. That is no restriction: by the last case of the proof, (C2) at a maximiser of $P_z$ forces one of $w_a^+(z),w_a^-(z)$ to be 0 for every $a$ and $z$. A checker need not test this separately; it follows from (C2).
2. *Hypotheses used.* (N1) for (2); the definition of a completion for the law of the keep bits ($C_0,\dots,C_{k-1}$ are distinct blocks, so $z$ is uniform; new blocks have bits independent of $z$); (C1) and (C2) in the pointwise step. *Not used:* the level $d$; the shape of $F$; pair-freeness of $P$ or of the node; members, clamps, the list; the way the weights were found; any optimality of the weights.
3. *Special cases.* $w\equiv0$, $W=1$: the trivial bound $B_0=3360+\frac{13440}{4nK}\big(2\sum_zP^*_z+|F|K\big)$. $F=\varnothing$: $N=2W\sum_zP^*_z$ and $B=13440\,H_d(P)$ exactly, for the complete partition $P$ of the node.
4. *Subtree.* A completion of a descendant of the node is a completion of the node. So $B$ is valid for the whole subtree below the node.
5. *(C1) cannot be dropped.* (C2) alone allows $w_a^s(z)$ up to $W\min\{g_z(x):\sigma_a(x)=s\}$, which can exceed $W$; the number computed from such a system can be below the true maximum (vector 10 of the test file: 4723.33 at a node with a completion of value 4725; 55 of 1,226 such systems in the brute-force test of Section 4a.6).
6. *Replacing the minimum.* $\min_oL_a(o)$ may be replaced by any smaller number (for instance 0), never by a larger one: a program that takes the minimum over a subset of the placements, or uses $L_a$ of a "typical" placement, states a number that is not a bound (vector 11). The only legitimate restriction is to a set $O_a$ of placements when it is proven that every partition of the subtree places $a$ in $O_a$; this is not part of the specification here.

**Proposition 6 [proven] (one member: nothing beyond the trivial bound).** Suppose there is $t\ne0$ with $a\cdot t=0$ for every placed direction and $a\cdot t=1$ for every free direction (a root node: exactly the hyperplane $T_t$ is placed). Then (C2) forces $w\equiv0$, and at level 6, with $Q_0$ the partition on $T_t$: $B=B_0=\frac{31}{63}\,13440H_5(Q_0)+2560$ (4895 for the end-point partitions).

*Proof.* $P_z(x+t)=P_z(x)$ for all $x$ and $\chi_a(x+t)=-\chi_a(x)$ for $a\in F$. If $x^*$ maximises $P_z$, so does $x^*+t$, and (C2) at these two points gives $w_a^+(z)=w_a^-(z)=0$ for every $a\in F$. Value: $P_z$ is the function $\hat f$ of $Q_0$ extended constantly along $t$, so by (1) at level 5 ($n=62$) $\frac1K\sum_zP^*_z=124\,(H_5(Q_0)-\frac14)$, and $B_0=3360+\frac{80}3\big(248\,(H_5(Q_0)-\frac14)+32\big)=\frac{31}{63}\,13440H_5(Q_0)+2560$. $\square$ (This is Proposition 2 of `structure/pruning-bounds.md`.)

### 4a.3 Test 4

**Test 4 (optional, at any node of the search).** Compute any certificate for the node and its $B$. Let $\Omega\ge0$ be a number with $\omega_6(P)\ge\Omega$ for every pair-free $P$ contained in the node: $\Omega=0$; or the largest exact $\omega_5$ of a complete hyperplane of the node (Theorem 1 of `d6-feasibility.md`: $\omega_6(P)\ge\omega_5(P|_T)$, and $P|_T$ is the same for every $P$ of the node if $T$ is complete); or the lower bound of test 3. Discard the node if
$$B-\kappa_6\,\Omega\ \le\ \tau .$$
Exact form at level 6 with $\kappa_6=\frac{103}{186}$ (the value for $\Gamma=\frac{589}2$; in general $\kappa_6=\frac{\Gamma-832/3}{31}$), $\tau=p/q$, $\Omega=u/v$, $q,v>0$:
$$q\,v\,\big(624960\,KW+4960\,N\big)-103\,u\,q\,KW\ \le\ 186\,KW\,v\,p;\qquad\text{for }\Omega=0:\quad q\,\big(10080\,KW+80\,N\big)\le3\,KW\,p .$$

**Proposition 7 [proven].** Proposition 4 remains true for the search with test 4: for every $f\le\tau$ and every $\mathcal L$ with (H), if the search reports nothing then $\max_PK_6(P)\le\tau$.

*Proof.* In the proof of Proposition 4 only the claim "no test discards a node that contains $P$" has to be extended. Let $P$ be pair-free with $K_6(P)>\tau$, contained in the node. By (N3) $P$ is a completion of the node, so $13440H_6(P)\le B$ by Theorem 5; $\kappa_6\ge0$ (Section 1) and $\omega_6(P)\ge\Omega$, so $\tau<K_6(P)=13440H_6(P)-\kappa_6\omega_6(P)\le B-\kappa_6\Omega$. Test 4 does not discard the node. $\square$

**If test 4 does not discard the node,** nothing has been learnt and the search continues as in Section 4. At a node where every incomplete hyperplane is clamped (leaf (ii) of Section 4) the completion of the free part can be done one direction at a time instead of all at once: choose a free direction $a$ and create the $k^2+k+1$ children given by its pair-free placements $(i,j)$ with $i\ne j$, $(i,*)$, $(*,j)$, $(*,*)$ (a new block becomes a block of the child, so later free labels can join it; $(*,*)$ creates two blocks). Every pair-free $P$ contained in the node is contained in exactly one child, each child satisfies (N1) to (N3), and tests 1, 2 and 4 apply to it (test 1 to the hyperplanes that have become complete, test 2 with the cap $f$ for the clamped incomplete ones). The recursion ends at complete partitions, which are tested exactly with $K_6$ (leaf (i)).

### 4a.4 What makes a claimed bound valid

A statement "$13440H_6(P)\le B$ for every partition of the subtree of this node" is proven as soon as the following have been checked; how the weights were found is irrelevant (greedy, fictitious play as in `structure/pruning-bounds.md` Section 2, an LP solver in floating point followed by rounding down, anything; a system that fails a check is simply not used).

1. The block string is the state of the search and satisfies (N1) to (N3) (Section 4a.1; a property of the search program, not of the certificate).
2. $P_z(x)$, $P^*_z$ and $g_z(x)$ for all $2^k$ patterns and $2^d$ points, in integers, from the block string as defined in Section 4a.2 (sign convention: $(a,1)$ contributes $+\chi_a$, $(a,0)$ contributes $-\chi_a$; bit $i$ of $z$ is the keep bit of block $i$).
3. (C1) for all $2\,|F|\,2^k$ weights.
4. (C2) for all $2^k\cdot2^d$ pairs $(z,x)$ (or, equivalently, for the point with the smallest $g_z$ in each sign class).
5. $L_a(o)$ for **all** $k(k-1)+2k+1$ placements of every free direction, and the minimum over all of them (Remark 6).
6. $N$ and the comparison of test 4 in exact integer arithmetic. At level 6, $0\le N\le126\,KW$ (because $0\le P^*_z\le63-|F|$ and $0\le\min_oL_a(o)\le KW$); the products in the comparison need integers of more than 64 bits when $p$, $q$ are large.

Two ways to use this, to be combined as the orchestrator decides: (A) the search program performs checks 2 to 6 itself on the final $(W,w)$ of every node it closes with test 4 (the cost is that of one round of fictitious play: $2^k\cdot64\cdot|F|$ additions for (C2)); (B) it also writes the certificate of each such node (block string, $W$, the non-zero weights, $N$) in the format of the test file, and an independent checker repeats checks 2 to 6. `pb_check.py` (70 lines, integers and fractions only) is such a checker.

Traps seen while writing the reference programs: the certificate must be the system from which the stated $N$ was computed (with fictitious play, the system of the round that gave the stated bound, not that of the last round); $z=0$ has $P_z\equiv0$, so all its weights are 0; `pb.cpp` prints $B$ in floating point and is a measurement tool, not a certificate program.

### 4a.5 Which nodes, and the thresholds for general $k$

Test 4 is valid at every node and for every $f\le\tau$ (Proposition 7). Where it is needed is seen from the following statement, which is Proposition 2 read at nodes.

**Proposition 8 [proven].** Assume (H) and $M\ge f$. Consider a node of the search of Section 4 in which nothing has been placed by hand, all incomplete hyperplanes are clamped, and $F\ne\varnothing$. Then exactly $32/|F|$ hyperplanes are complete, and test 2 discards the node if $\tau\ge f+\frac{32}{63\,|F|}(M-f)$. Consequently, for $k\in\{1,2,4,8,16\}$ and $\tau\ge\tau_k(f)=f+\frac{16}{63k}(M-f)$, every such node that survives test 2 has $|F|\le k$ (and at least $32/k$ complete hyperplanes).

*Proof.* Let $\mathcal C_0$ be the set of normals of the hyperplanes the search has placed and $r$ its rank. The placed directions are those of $\bigcup_{w\in\mathcal C_0}T_w$, so $F=\{a:\ a\cdot w=1\ \forall w\in\mathcal C_0\}=a_0+\mathcal C_0^\perp$ for any $a_0\in F$, and $|F|=2^{6-r}$. $T_w$ is complete iff it contains no free direction, i.e. iff $(a_0+v)\cdot w=1$ for all $v\in\mathcal C_0^\perp$, i.e. iff $w\in(\mathcal C_0^\perp)^\perp=\langle\mathcal C_0\rangle$ and $a_0\cdot w=1$. The functional $w\mapsto a_0\cdot w$ is non-zero on $\langle\mathcal C_0\rangle$ (it is 1 on $\mathcal C_0$), so there are $2^{r-1}=32/|F|$ such $w$. In test 2 a complete hyperplane contributes its exact $K_5\le M$ (by (H)) and each of the other $63-32/|F|$ hyperplanes contributes $f$: the sum is at most $63f+\frac{32}{|F|}(M-f)\le63\tau$, and the node is discarded. If $|F|\ge2k$ then $f+\frac{32}{63|F|}(M-f)\le f+\frac{16}{63k}(M-f)\le\tau$ because $M\ge f$; and $|F|$ is a power of 2. $\square$

So for $\tau\ge\tau_k(f)$ the only nodes with a free part that the search must close by other means than the sum test are those with at most $k$ free directions; in the search of Section 4 they are closed by enumerating $(m^2+m+1)^{|F|}$ pair-free completions. Test 4 replaces that enumeration, and it can be applied earlier, as soon as the second or third member has been placed, before any clamping: if it discards the node, the whole subtree (further members, clamps, completions) is closed.

| $k$ | $\tau_k(f)$ | members forced (Proposition 2) | clamped nodes left by test 2 | how they are closed |
|---|---|---|---|---|
| 2 | $f+\frac8{63}(M-f)$ | $n\ge9$ | $\le2$ free directions, $\ge16$ complete hyperplanes | enumeration ($(m^2+m+1)^2$ completions); test 4 optional |
| 4 | $f+\frac4{63}(M-f)$ | $n\ge5$ | $\le4$ free, $\ge8$ complete (four independent members) | test 4; otherwise branch on a free direction |
| **8** | $f+\frac2{63}(M-f)$ | $n\ge3$ | $\le8$ free, $\ge4$ complete (three independent members and the fourth hyperplane they complete) | test 4; otherwise branch on a free direction |
| 16 | $f+\frac1{63}(M-f)$ | $n\ge2$ | $\le16$ free, $\ge2$ complete (two members) | test 4; otherwise a third member or branching |
| (32) | any $\tau<\tau_{16}(f)$ | $n\ge1$ | the root with every other hyperplane clamped, 32 free | test 4 is the trivial bound there (Proposition 6): not usable |

*The search for $k=8$ in words* (a consequence of Propositions 4 and 7, not a new claim): roots with $K_5>\tau$; every consistent second member on every other hyperplane, then test 4 (16 free directions); if the node stays open, every consistent third member: on the third hyperplane of the line the partition is complete and is tested exactly, on an independent hyperplane 8 directions are free and test 4 is applied again; a node that is still open is treated by Section 4 as before (further members, the clamp children, test 2, and finally branching on free directions). The clamp children are needed for completeness exactly as in Section 4; test 4 only removes subtrees. For $k=16$ the search stops at the second member; that search is specified completely, with its own completeness theorem, in Section 4b.

**[measured] How often test 4 closes** (`after-endpoint.md` Section 4; weights by 32 rounds of fictitious play; the true maximum of $13440H_6$ is at least 4725 at the nodes cut from optimal partitions). Three independent members, 990 nodes cut from the 33 optimal level-6 partitions: $B\le4725.1$ on 988, $B=4735$ on two (vector 5). Four independent members, 990 nodes: all $\le4725.09$. Two members, 990 nodes: all $\le4736$, 924 $\le4726$ with 128 rounds. Two plateau partitions glued along a 4-flat with all blocks identified (3,483 nodes): all $\le4736$; with the blocks that miss the flat kept separate, 14% stay near 4770. **Not measured:** three-member nodes that are arbitrary consistent gluings of list members; that the test closes them at once is a guess until a dry run shows it. Validity never depends on it. Time: about 3 ms per three-member node and 5 ms per two-member node in `pb.cpp` (32 rounds, one thread, including the exact evaluation of the source partition).

### 4a.6 Test vectors and tests of the statement

`reductions/d6-direct-bound-vectors.txt` (conventions and line format in its header): 8 valid certificates and 3 invalid ones, each recomputed by `pb_check.py` (`pb_check_vectors.log`: all entries as expected).

| vector | node | $k$ | $|F|$ | $W$ | $N$ | $B$ (exact) |
|---|---|---|---|---|---|---|
| 1 | optimum 0, root $T_{32}$ alone | 6 | 32 | 1 | 3684 | 4895 (trivial; Proposition 6) |
| 2 | optimum 32, members $T_{22},T_{34}$ | 8 | 16 | 528 | 6920320 | $\frac{85055}{18}=4725.2778$ |
| 3 | optimum 0, members $T_{15},T_{16},T_{49}$ | 7 | 8 | 1 | 6552 | 4725 (sharp) |
| 4 | optimum 0, members $T_{10},T_{34},T_{41}$ | 7 | 8 | 528 | 3459584 | $\frac{467780}{99}=4725.0505$ |
| 5 | optimum 12, members $T_4,T_{27},T_{54}$ | 6 | 8 | 1 | 3300 | 4735 |
| 6 | optimum 0, members $T_{10},T_{15},T_{16},T_{49}$ | 7 | 4 | 1 | 6552 | 4725 (sharp) |
| 7 | plateau representative 0 on $T_{32}$ and its mirror image on $T_{16}$ | 6 | 16 | 1 | 3300 | 4735 |
| 8 | optimum 0, complete | 7 | 0 | 1 | 6552 | 4725 ($=13440H_6$) |
| 9 | vector 3 with one weight raised by 1 | 7 | 8 | 1 | 6548 | invalid, (C2) fails; stated $\frac{28345}6=4724.17<4725$ |
| 10 | vector 3 with 313 weights raised to $2>W$ | 7 | 8 | 1 | 6544 | invalid, (C1) fails, (C2) holds; stated $\frac{14170}3=4723.33<4725$ |
| 11 | vector 4 with $N$ from $L_a(*,*)$ instead of the minimum | 7 | 8 | 528 | 3249312 | invalid $N$ (correct: 3459584); stated 4642.08 |

"Optimum $J$" is partition number $J$ of `d6_optima_33.txt` (33 partitions with $13440H_6=4725$); the source partition is a completion of the node, which is why the values stated by vectors 9 and 10 are false.

**[computed] Brute-force test of Theorem 5** (`pb_brute.py`, logs `pb_brute_*.log`). Levels 3 and 4: 4,200 random nodes (1 to 3 free directions, 1 to 4 blocks), for each the exact maximum of $13440H_d$ over **all** completions (4,507,722 completions enumerated, pair-free or not; $H_d$ from its definition by counting covering labels, sharing no code with the checker), against 16,800 random certificates satisfying (C1) and (C2), in exact fractions: the bound is never below the true maximum; it equals it in 12,561 cases; in 2,738 cases it is below the trivial bound, and in 1,805 of these it equals the true maximum. Of 1,226 random systems satisfying (C2) but not (C1), 55 give a number below the true maximum (Remark 5).

**[computed] Agreement with the other implementations** (`after-endpoint.md` Section 4): at level 5, on the 465 two-hyperplane nodes of the 8-block partition, the trivial and the greedy bound of `pb.cpp` agree with the solvers' `pen2=` output to all printed digits, and the fictitious-play bound with the structure agent's within the differences caused by tie-breaking.

## 4b. The shallow search: root, second member, sum test, direct bound

This section specifies the search that is run for the bounds below the $d=5$ end point and proves that it is complete (Theorem 9, the analogue of Proposition 4). It is self-contained up to the results listed in Section 4b.7, and it does not use Propositions 2 and 4 or Theorem 3. It applies when $\tau\ge f+\frac1{63}(M-f)$, the threshold at which a second member is forced.

### 4b.1 Input, assumptions, symmetries

- $\Gamma=\frac{589}2$, $K_5=13440H_5-\frac{141}{62}\omega_5$, $K_6=13440H_6-\frac{103}{186}\omega_6$ (Section 1). For a hyperplane $T$ of level 6 and a partition $P$, $K_5(P|_T)$ is computed after identifying $T\cup\{0\}$ with $\mathbb F_2^5$ by any linear bijection ($K_5$ is invariant under $G_5$, so the choice does not matter).
- A floor $f$ and the output $\mathcal R_f$ of a list run that certifies (CERT$_f$) of Section 3: pair-free partitions of the 62 labels of level 5, one per orbit, with exact $13440H_5$, $\omega_5$, $K_5$. $\mathcal L$ is the closure of $\mathcal R_f$ under $G_5$ and renaming of blocks, and $M:=\max\big(f,\ \max_{\mathcal R_f}K_5\big)$. Then
 (H1) every pair-free level-5 partition $Q$ with $K_5(Q)>f$ lies in $\mathcal L$;
 (H2) $K_5(Q)\le M$ for every pair-free level-5 partition $Q$ (by (H1): if $K_5(Q)>f$ then $Q$ is equivalent to an element of $\mathcal R_f$).
- A threshold $\tau$ with
$$\tau\ \ge\ \frac{M+62f}{63}\ =\ f+\frac{M-f}{63}.$$
- $G_6$: the maps of the 126 labels of level 6 of the form $(a,b)\mapsto(Aa,\ b+a\cdot x_0+\varepsilon)$ with $A\in GL(6,2)$, $x_0\in\mathbb F_2^6$, $\varepsilon\in\mathbb F_2$. They form a group. For $\varepsilon=0$ the image label covers $x'$ iff the original label covers $A^{\mathsf T}x'+x_0$, a bijection of the points; for $\varepsilon=1$ covering is complemented, which replaces $\hat f_U$ by $-\hat f_U=\hat f_{U^c}$, and $U^c$ has the law of $U$. So $G_6$ maps partitions to partitions and preserves pair-freeness, $H_6$, $\omega_6$ and $K_6$. An element $g$ maps the labels of a hyperplane $T$ onto the labels of $AT$ by a map of the same form one level lower, so $K_5(g(P)|_{AT})=K_5(P|_T)$. $G_6$ is transitive on the hyperplanes, and the elements that map the labels of $T_{32}$ onto themselves induce on these labels exactly the group $G_5$ of Section 3.
- For a hyperplane $T$ let $\mathcal L_T$ be the set of partitions of the 62 labels of $T$ that are images of elements of $\mathcal L$ under a map $(a,b)\mapsto(\lambda a,\ b+\ell(a)+\varepsilon)$, $\lambda:\mathbb F_2^5\to T\cup\{0\}$ a linear bijection, $\ell$ a linear functional (because $\mathcal L$ is closed under $G_5$, one fixed $\lambda$ and $\ell=0$, $\varepsilon=0$ give the same set). By (H1): a pair-free partition $c$ of the labels of $T$ with $K_5(c)>f$ lies in $\mathcal L_T$.

### 4b.2 Roots and two-member nodes

**Roots.** For every orbit of $\mathcal R_f$ with $K_5>\tau$: a representative $Q_0$, placed on $T_{32}=\{a<32\}$ with direction $a$ of level 5 on direction $a$ of level 6 (label indices 0 to 61 unchanged). Any representative of the orbit may be used.

**Required nodes.** For a root $Q_0$ and a hyperplane $T\ne T_{32}$, a *two-member node* is a partition $\nu$ of the 94 labels of $T_{32}\cup T$ such that

- (a) $\nu|_{T_{32}}=Q_0$;
- (b) $c:=\nu|_T\in\mathcal L_T$;
- (c) $\dfrac{63\tau-K_5(Q_0)}{62}\ <\ K_5(c)\ \le\ K_5(Q_0)$.

$\mathcal N(Q_0)$ is the set of all two-member nodes of $Q_0$, for all 62 hyperplanes $T$. The upper comparison in (c) is **non-strict**: candidates with $K_5(c)=K_5(Q_0)$, of the root's orbit or of another orbit, are required, without any further condition. The lower limit in (c) is at least $f$ (because $K_5(Q_0)\le M$ and $63\tau\ge M+62f$); a program may replace it by $f$, or by nothing, and process more nodes than required.

**Enumeration.** Let $G=T\cap T_{32}$ (a 4-flat: 15 directions, 30 labels). By (a) and (b), $c|_G=Q_0|_G$ as partitions of these 30 labels. Conversely let $c\in\mathcal L_T$ with $c|_G=Q_0|_G$ and (c). A block of $c$ that contains a label of $G$ is united with the block of $Q_0$ that contains this label (well defined, since the two restrictions to $G$ are the same partition). Call the remaining blocks of $c$ and of $Q_0$ *private*. In a node, a private block of $c$ is united with one private block of $Q_0$ or with none, and no two private blocks of $c$ are united with the same block of $Q_0$. (Let $X$ be the block of $\nu$ containing a private block $D$ of $c$; $X\cap$ labels$(T)=D$. If $X$ contains labels of $T_{32}$, these form one block $E$ of $Q_0$, and $E$ contains no label of $G$, otherwise that label would lie in $D$. Two private blocks of $c$ lie in different blocks of $\nu$ because $\nu|_T=c$.) So the nodes with $\nu|_T=c$ are exactly the partial injections $\varphi$ from the private blocks of $c$ to the private blocks of $Q_0$: $\sum_j\binom pj\binom qj\,j!$ nodes if there are $q$ and $p$ private blocks. **Every one of them is required and is a node of its own.** A bound computed for one identification says nothing about another: Theorem 5 needs the block structure of the placed labels, (N3) of Section 4a.1.

**The node as a block string.** With $T=T_w$, $w<32$: the placed directions are $T_{32}\cup T_w$ (47 directions, 94 labels); the free directions are $F=\{a\ge32:\ a\cdot w=1\}$ (16 directions, 32 labels); they lie in the third hyperplane through $G$, $T_{w\oplus32}=G\cup F$. The other 60 hyperplanes have 23 directions placed. $\nu$ satisfies (N1), (N2), and a partition $P$ of the 126 labels is a completion of $\nu$ iff its restriction to the 94 placed labels is $\nu$.

### 4b.3 Symmetry reductions

Let $\Gamma(Q_0)$ be the group of all $g\in G_6$ that map the labels of $T_{32}$ onto themselves and satisfy $g(Q_0)=Q_0$ as a partition (blocks may be permuted). For $\nu\in\mathcal N(Q_0)$ and $g\in\Gamma(Q_0)$, $g(\nu)$ is a two-member node of $Q_0$ at the hyperplane $g(T)$, with $K_5(g(c))=K_5(c)$: $\Gamma(Q_0)$ acts on $\mathcal N(Q_0)$.

**Rule.** The program must process at least one node of every $\Gamma(Q_0)$-orbit of $\mathcal N(Q_0)$. Reduction by a subgroup (more nodes) is always allowed. The reduction must come from a group: a node may be skipped only because a named image of it under an element of $\Gamma(Q_0)$ is processed (for instance: a node is processed iff its block string is the smallest among its images under the subgroup used). The object that is reduced is the **node**, i.e. the partition of the 94 labels ($c$ together with the identifications of its private blocks), not $c$ as a bare partition of the labels of $T$: an element of the stabiliser of the root permutes the blocks of the root, so two nodes whose second members are images of each other need not be images of each other. A canonical form must therefore be computed for the 94-label block string under the group elements used.

Subgroups that may be used:

1. *The 64 maps that fix every label of $T_{32}$.* They are $(a,b)\mapsto(a,b)$ for $a<32$ and $(a,b)\mapsto(a\oplus v,\ b+\varepsilon')$ for $a\ge32$, with $v\in\{0,\dots,31\}$, $\varepsilon'\in\{0,1\}$ (linear part $a\mapsto a\oplus\mathrm{bit}_5(a)\,v$, translation $x_0=32\varepsilon'$). They lie in $\Gamma(Q_0)$ for every $Q_0$. For $w<32$ such a map sends $T_w$ to $T_w$ if $v\cdot w=0$ and to $T_{w\oplus32}$ otherwise. Consequences: (i) it suffices to place the second member on the hyperplanes $T_w$ with $w\in\{1,\dots,31\}$, one for each 4-flat of $T_{32}$; (ii) for fixed $w$, the nodes at $T_w$ may be reduced modulo the 32 maps with $v\cdot w=0$ (they fix the labels of $T_{32}$ and of $G$ and permute the 32 labels of $T_w\setminus G$).
2. *The stabiliser of the root.* Every $s\in G_5$ with $s(Q_0)=Q_0$ is the restriction to $T_{32}$ of 64 elements of $\Gamma(Q_0)$. So the 31 flats $G$ may be reduced to one per orbit of the stabiliser of $Q_0$ on the 4-flats of $T_{32}$, and the nodes at a fixed $T_w$ may be reduced further by the elements of $\Gamma(Q_0)$ that map $T_w$ to itself.
3. *Optional finer tie rule* (as in Section 4; stated and proven as clause (T) of Theorem 9): fix a total order of the orbits of $\mathcal R_f$ ($K_5$ descending, then orbit index) and require the root to be a hyperplane whose orbit comes first; then a candidate $c$ whose orbit comes **strictly before** the root's orbit may be rejected. Candidates of the root's own orbit must be accepted.

Not allowed: any rule that is not of this kind, in particular conditions that compare the second member with the root inside one orbit.

### 4b.4 The two tests at a node

For $\nu\in\mathcal N(Q_0)$ at the hyperplane $T$, with $c=\nu|_T$, let $\mathcal P(\nu)$ be the set of pair-free partitions $P$ of the 126 labels such that $P$ is a completion of $\nu$, $K_5(P|_{T'})\le K_5(Q_0)$ for every hyperplane $T'$, and $K_5(P|_{T'})\le K_5(c)$ for every $T'\ne T_{32}$. The node is **closed** if (D) or (S) holds.

**(D) Direct bound.** A certificate $(W,w)$ for the block string of $\nu$ satisfying (C1) and (C2) of Section 4a.2, with
$$B-\kappa_6\,\Omega\ \le\ \tau,\qquad B=3360+\frac{80N}{3KW},\quad\kappa_6=\tfrac{103}{186},\quad\Omega=0\ \text{ or }\ \Omega=\max\big(\omega_5(Q_0),\omega_5(c)\big)$$
(exact comparison: Section 4a.3; $N$, $K$, $W$ are the integers of Section 4a.2 for the block string of $\nu$). The bound covers **all** completions of the node: every way of putting the 32 labels of the 16 free directions into existing or new blocks.

**(S) Sum test.** Numbers $\mathrm{cap}(T')$ for the 61 hyperplanes $T'\notin\{T_{32},T\}$ with
$$K_5(Q_0)+K_5(c)+\sum_{T'}\mathrm{cap}(T')\ \le\ 63\,\tau,$$
where each cap is of the form
$$\mathrm{cap}(T')=\max\Big\{f,\ \max\{K_5(c'):\ c'\in\mathcal L_{T'},\ K_5(c')\le K_5(c),\ c'\text{ and }\nu\text{ induce the same partition of }S_{T'}\}\Big\}$$
for a set $S_{T'}$ of placed labels of $T'$ chosen by the program (an empty inner set gives $f$). $S_{T'}$ = all placed labels of $T'$ (46 labels; 30 for $T'=T_{w\oplus32}$) gives the smallest cap; $S_{T'}$ = the 30 labels of $T'\cap T_{32}$ gives a table look-up by the $d=4$ restriction of the root; $S_{T'}=\varnothing$ gives $\mathrm{cap}=K_5(c)$. Any larger number is also a valid cap. (With all caps equal to $K_5(c)$ the test never closes a required node, by (c).) The comparison $K_5(c')\le K_5(c)$ is non-strict.

**Lemma (validity of the tests) [proven].** If $\nu$ is closed, then $K_6(P)\le\tau$ for every $P\in\mathcal P(\nu)$.

*Proof.* (D): $P$ is a completion of $\nu$, so $13440H_6(P)\le B$ by Theorem 5. $\omega_6(P)\ge\Omega$: trivially for $\Omega=0$, and by Theorem 1 of `d6-feasibility.md` ($\omega_6(P)\ge\omega_5(P|_{T'})$ for every hyperplane) applied to $T_{32}$ and $T$, where $P$ restricts to $Q_0$ and $c$. With $\kappa_6\ge0$: $K_6(P)=13440H_6(P)-\kappa_6\omega_6(P)\le B-\kappa_6\Omega\le\tau$.
(S): each cap bounds $K_5(P|_{T'})$ for $P\in\mathcal P(\nu)$. Let $c''=P|_{T'}$; it is pair-free. If $c''\notin\mathcal L_{T'}$ then $K_5(c'')\le f$ by (H1). Otherwise $K_5(c'')\le K_5(c)$ by the definition of $\mathcal P(\nu)$, and $c''$ induces the same partition as $\nu$ on every set of placed labels of $T'$, because $P$ extends $\nu$; so $c''$ is one of the $c'$ of the inner maximum. Hence, by Lemma 1(b), $63K_6(P)\le\sum_{T'}K_5(P|_{T'})\le K_5(Q_0)+K_5(c)+\sum\mathrm{cap}(T')\le63\tau$. $\square$

A cap is safe exactly when the maximum is taken over **all** list images that agree with the node on $S_{T'}$ (or over more). An index that misses images makes the cap too small; this is the point to check in an implementation of (S).

### 4b.5 Completeness

**Theorem 9 [proven; to be checked by a second agent].** Assume the input of Section 4b.1, in particular (CERT$_f$) and $\tau\ge\frac{M+62f}{63}$. Suppose that for every root $Q_0$ and every node $\nu\in\mathcal N(Q_0)$ there is $g\in\Gamma(Q_0)$ such that $g(\nu)$ is closed by (D) or by (S). Then $K_6(P)\le\tau$ for every pair-free partition $P$ of level 6. Consequently $13440\max H_D\le\tau$ for $D\ge10$ and
$$V_2\ \le\ \frac\tau{13440}.$$
*Optional clause (T), finer tie rule.* Fix a total order $\prec$ of the orbits of $\mathcal R_f$ in which an orbit with larger $K_5$ comes before an orbit with smaller $K_5$ (orbits with equal $K_5$ in any fixed order, e.g. by orbit index). The conclusion also holds if the hypothesis is required only for the nodes $\nu\in\mathcal N(Q_0)$ in which the orbit of $c=\nu|_T$ does **not** come strictly before the orbit of $Q_0$. (Nodes whose second member lies in the root's own orbit remain required.)

*Proof.* Suppose $P$ is pair-free of level 6 with $K_6(P)>\tau$. By Lemma 1(b), $\sum_{T'}K_5(P|_{T'})\ge63K_6(P)>63\tau$.

*Step 1 (root).* Let $T_0$ be a hyperplane with the largest $K_5(P|_{T_0})$. It is at least the average, so $K_5(P|_{T_0})>\tau\ge f$, and by (CERT$_f$) $P|_{T_0}$ is equivalent under $G_5$ to the representative $Q_0$ of an orbit of $\mathcal R_f$; $K_5(Q_0)>\tau$, so $Q_0$ is a root. $G_6$ is transitive on hyperplanes and the maps preserving $T_{32}$ induce all of $G_5$ on it; so some $h\in G_6$ maps $T_0$ to $T_{32}$ and $P|_{T_0}$ to $Q_0$. Replace $P$ by $h(P)$: it is pair-free, has the same $K_6$, and its hyperplanes have the same values $K_5$ up to the permutation induced by $h$. Now $P|_{T_{32}}=Q_0$ and $K_5(P|_{T'})\le K_5(Q_0)$ for every $T'$.

*Step 2 (second member).* Let $T_1\ne T_{32}$ be a hyperplane with the largest $K_5$ among the other 62, and $c=P|_{T_1}$. Then $63\tau<K_5(Q_0)+62\,K_5(c)$, i.e. $K_5(c)>\frac{63\tau-K_5(Q_0)}{62}\ge\frac{63\tau-M}{62}\ge f$, using (H2) and the hypothesis on $\tau$. So $c$ is pair-free with $K_5(c)>f$: $c\in\mathcal L_{T_1}$ by (H1). And $K_5(c)\le K_5(Q_0)$ by Step 1. Hence the restriction $\nu_P$ of $P$ to the 94 labels of $T_{32}\cup T_1$ satisfies (a), (b), (c): $\nu_P\in\mathcal N(Q_0)$. $P$ is a completion of $\nu_P$ and $K_5(P|_{T'})\le K_5(c)$ for all $T'\ne T_{32}$ by the choice of $T_1$: $P\in\mathcal P(\nu_P)$.

*Step 3 (symmetry).* By hypothesis there is $g\in\Gamma(Q_0)$ with $g(\nu_P)$ closed. $g(P)$ is pair-free with $K_6(g(P))=K_6(P)>\tau$; its restriction to $T_{32}\cup g(T_1)$ is $g(\nu_P)$; $g$ fixes $T_{32}$, maps $T_1$ to $g(T_1)$ and permutes the other hyperplanes, preserving their values $K_5$. So $g(P)\in\mathcal P(g(\nu_P))$.

*Step 4.* By the lemma of Section 4b.4, $K_6(g(P))\le\tau$. Contradiction.

The last statement is Lemma 1(a) and $V_2\le\max_PH_D(P)$. $\square$

*Proof of clause (T).* Call a hyperplane $T'$ of $P$ a member if $K_5(P|_{T'})>f$; by (CERT$_f$) its restriction belongs to an orbit of $\mathcal R_f$. Members exist (Step 1: the largest value exceeds $\tau\ge f$). In Step 1 choose $T_0$ among the members such that the orbit of $P|_{T_0}$ is first in the order $\prec$. Because $\prec$ puts larger $K_5$ first, $T_0$ has the largest $K_5$ among the members, hence among all hyperplanes, so Step 1 goes through unchanged; and no member has an orbit strictly before the orbit of $Q_0$. In Step 2, $T_1$ is a member ($K_5(c)>f$), so the orbit of $c$ is not strictly before the orbit of $Q_0$: $\nu_P$ is one of the nodes for which the hypothesis is required. In Step 3, $g$ preserves the orbit of every hyperplane restriction, so $g(\nu_P)$ satisfies the same condition. Step 4 is unchanged. $\square$

Remarks. (i) The hypothesis $\tau\ge\frac{M+62f}{63}$ is used only in Step 2, to put the second member into the certified list; it cannot be weakened in this scheme (below it a root at $M$ may have no second member above $f$, and the root alone cannot be closed: Proposition 6). (ii) Ties need no care beyond the non-strict comparisons: $T_0$ and $T_1$ are *some* hyperplanes with the largest values, and all tests are valid for $\mathcal P(\nu)$, which is defined with non-strict inequalities. A partition with several maximal hyperplanes is covered at several nodes. (iii) *Monotone in $\tau$:* if a run at $\tau_0\ge\frac{M+62f}{63}$ records for every processed node whether (S) holds at $\tau_0$ and otherwise the smallest value $\beta(\nu)=B-\kappa_6\Omega$ it found, then it proves the theorem's hypothesis for every $\tau\ge\max\{\tau_0,\ \max\beta(\nu)\}$, the maximum over the nodes not closed by (S): for a larger $\tau$ there are fewer roots and fewer required nodes, (S) at $\tau_0$ implies (S) at $\tau$ (the caps do not depend on $\tau$), and (D) holds.

### 4b.6 Open nodes, and what a run must record

If a required node is closed neither by (S) nor by (D) with the weights tried, the program may:

1. try other weights (more rounds of fictitious play, another heuristic; any system passing (C1), (C2) counts);
2. branch on one free direction: the $k^2+k+1$ pair-free placements of its two labels (Section 4a.3) give children that satisfy (N1) to (N3), and every $P\in\mathcal P(\nu)$ is a completion of exactly one child; the node is closed if every child is closed by (D) (with the same $\Omega$), recursively;
3. continue with the search of Section 4 below the node, with test 4 (Propositions 4 and 7): more code, not needed for a first certificate. The exact rules for a node that (D) and (S) leave open, the completeness of every combination of them (including the branch in which no further hyperplane is a member, which only a free-direction tree or a sum test closes) and a further kind of cap for the sum test are in `reductions/d6-shallow-addenda.md`, Section 1 (Propositions A1 to A3);
4. stop. The run then lists the open nodes and proves nothing for this $\tau$. This is acceptable for a first certificate; by Remark (iii) a run in which all nodes are closed by (S) or have a finite $\beta(\nu)$ still proves a bound, with $\tau=\max\{\tau_0,\max\beta\}$.

**Start-up assertion.** The program asserts $63\tau\ge M+62f$ in exact arithmetic, with $M$ the largest $K_5$ of the list actually loaded and $f$ the floor certified for that list, and aborts otherwise. This is the hypothesis of Theorem 9 used in Step 2 (the analogue of the root assertion of the level-5 engine): without it a root at $M$ could have no second member in the list, and the search would be incomplete.

**Records.** Per root: orbit, $K_5(Q_0)$; per hyperplane $T_w$ processed: number of candidate images $c$ before and after the symmetry reduction, number of nodes (with the identifications $\varphi$), numbers closed by (S) and by (D), the largest $\beta(\nu)$, the open nodes. For (D): the exact checks 2 to 6 of Section 4a.4 inside the program for every node, and certificates in the format of the test file for an independent checker (all nodes or a sample, as the orchestrator decides).

**Count check for the candidates [proven; a cross-check, not used in Theorem 9].** For a root $Q_0$, a hyperplane $T$ with $G=T\cap T_{32}$, and a list orbit with representative $R$: the number of $c\in\mathcal L_T$ in the orbit of $R$ with $c|_G=Q_0|_G$ equals
$$\frac{32}{|\mathrm{Stab}_{G_5}(R)|}\ \sum_{G'}\ \#\{h:\ h(R|_{G'})=Q_0|_G\},$$
the sum over the 31 4-flats $G'$ of level 5 and $h$ over the $645{,}120$ maps of the form $(a,b)\mapsto(\lambda a,b+\ell(a)+\varepsilon)$ from the labels of $G'$ to the labels of $G$. (Count the maps $g$ from level 5 to $T$ with $g(R)|_G=Q_0|_G$ by the flat $G'=g^{-1}(G)$ and the restriction $h=g|_{G'}$; each $h$ has exactly 32 extensions $g$, and each $c$ arises from $|\mathrm{Stab}(R)|$ maps $g$.) Checked by brute force one level pair lower (`shallow_checks.py`, 60 cases, no mismatch). The symmetry reduction by the 32 maps of Section 4b.3 divides this number by the orbit lengths; summing the orbit lengths of the processed candidates must give the number above.

### 4b.7 What the section uses, and the resulting bounds

Results used in Theorem 9 and nowhere else assumed:

| | Result | Where | Checked by |
|---|---|---|---|
| 1 | $V_2\le\max_PH_D(P)$ for every $D$ and Lemma 1(a): $13440\max H_D\le\max_PK_6(P)$ over pair-free level-6 $P$, for $D\ge10$ and $\Gamma=\frac{589}2$ | Section 1; `d6-feasibility.md` Corollary 3 | `verification2/d6-light-check.md`, `structure/verification-reductions.md` |
| 2 | Lemma 1(b): $K_6(P)\le\frac1{63}\sum_TK_5(P|_T)$ | Section 1 | `verification2/d6-light-check.md` |
| 3 | (CERT$_f$): the list run at floor $f$ returns every orbit of pair-free level-5 partitions with $K_5>f$ | Section 3; the list run and its code check | to be established for each floor |
| 4 | Theorem 5 (direct bound) = Theorem 1 of `structure/pruning-bounds.md` | Section 4a.2, proof included | brute-force test of Section 4a.6; second-agent check pending |
| 5 | $\omega_6(P)\ge\omega_5(P|_T)$ (only if $\Omega>0$ is used in (D)) | `d6-feasibility.md` Theorem 1 | `structure/verification-reductions.md` |
| 6 | Invariance of $H_6,\omega_6,K_6$ and of the values $K_5$ of the hyperplanes under $G_6$; the 64 maps of Section 4b.3 | Section 4b.1, 4b.3 | `shallow_checks.py` (numerical) |
| 7 | $\kappa_6=\frac{103}{186}\ge0$ | Section 1 | |

Not used: Proposition 2, Theorem 3, Proposition 4, clamps, Section 6. Their role is taken by the counting in Step 2.

**[computed] Thresholds** $\tau=\frac{M+62f}{63}$ for the planned floors, with $M=\frac{2351283}{496}$ (the largest $K_5$ of family A; in a run $M$ is read from the certified list):

| floor $f$ | $\tau=\frac{M+62f}{63}$ | bound on $V_2$ | for comparison $\frac{8M+55f}{63}$ |
|---|---|---|---|
| $4739.70$ | $\frac{246844229}{52080}=4739.7125$ | 0.352657 | 4739.8003 |
| $\frac{18803685}{3968}=4738.8319$ | $\frac{65813263}{13888}=4738.8582$ | 0.352594 | 4739.0424 |
| $4738$ | $\frac{148054259}{31248}=4738.0395$ | 0.352533 | 4738.3162 |
| $\frac{37599099}{7936}=4737.7897$ | $\frac{131598037}{27776}=4737.8326$ | 0.352517 | 4738.1326 |
| $\frac{18945}4=4736.25$ | $\frac{49333481}{10416}=4736.3173$ | 0.352405 | 4736.7884 |
| $\frac{9395193}{1984}=4735.4803$ | $\frac{98651183}{20832}=4735.5599$ | 0.352348 | 4736.1165 |

**[measured by the designs agent, relayed by the orchestrator; not my computation]** Family-A list at $f=4739.70$, nodes from its own gluing prototype: about 14,300 two-member nodes per root after the reduction by the 32 maps; the sum test closes 31% of them; on 998 sampled survivors (16 free directions, 6 to 11 blocks) the direct bound with 32 rounds of fictitious play has maximum 4729.64, with 16 rounds 4732.19, so (D) closes all of them at every $\tau$ of the table. My synthetic pairs with separate private blocks, where the direct bound stays near 4770 (Section 4a.5), were not seen among the survivors of the sum test; such nodes must be closed by (S), or by branching.

**Changes from version 6 to version 7 (Section 4b only; Section 4a is unchanged).** (1) Theorem 9: the optional clause (T) and its proof are new text; the theorem and its proof as in version 6 are unchanged, and item 3 of Section 4b.3 now points to the clause. (2) Section 4b.3, Rule: one sentence added (the canonical form is that of the 94-label node, not of the second member alone). (3) Section 4b.6: the start-up assertion $63\tau\ge M+62f$ is new. Independent check of version 6: Verifier 2, interim verdict (Theorem 9, the private-block rule, the symmetry rule, the sum test, Theorem 5, Propositions 6 to 8, Remark (iii), the count formula: verified, no error, no gap; its own vector check and toy end-to-end test were still running). Further results on the shallow search (tests that close many nodes at once, rigidity) are in `reductions/d6-shallow-addenda.md`.

**Change from version 7 to version 8.** One sentence added to item 3 of Section 4b.6 (pointer to `reductions/d6-shallow-addenda.md`, Section 1). No statement or proof changed.

## 5. Assessment of the sub-family functionals $E_j$

$E_j=\max_P\max_{W,\dim W=j}\mathrm{avg}_{w\in W\setminus0}K_5(P|_{T_w})$ satisfies $\max H_D\le E_6\le E_5\le\dots\le E_1=M$ **[proven]**: the average over all 63 hyperplanes is the average over all $j$-dimensional $W$ of the $W$-averages, and each $(j+1)$-dimensional average is an average of $j$-dimensional ones. With the designs agent's values ($E_2=M$, $E_3\ge M-0.07$, $E_4\ge4738.49$, $E_5\ge4732.80$, $E_6\ge4729.56$) the small $j$ are useless, and for a proof they are no cheaper than Theorem 3: as soon as the members cover all but $k$ directions the partition is known and can be tested with $K_6$ itself. Counting inside a 7-set forces a member line only if $5$ of $7$ are members ($M-f\ge\frac73(M-\tau)$), counting over all 63 needs $M-f\ge\frac{63}{55}(M-\tau)$.

"At least 3 low hyperplanes" **[computed]**: on the 33 optimal $d=6$ partitions available to me (`nontop.py`: $P_6$ and `affine_d6.json`) and on the designs agent's 297, the 15 non-top normals together with 0 form a 4-dimensional subspace and the 3 low ones a 2-dimensional subspace. A lemma "every level-6 partition has three hyperplanes with $K_5\le L$" would give $\tau=M-\frac3{63}(M-L)$ at once (4732.5 for $L=4572$), but it is a statement about all level-6 partitions and I see no proof short of the search; the gluing search uses the same phenomenon implicitly (a partition with at least 9 members is known completely, and then its low hyperplanes are computed, not assumed).

## 6. Where the chain loses, and what cannot work

**[computed] Loss per level** (true values $\max H_d$ assumed to follow the pattern: 4745.32, 4725, 4714.46, 4709.25, 4706.62, 4705.31 for $d=5..10$; floor of the matrix-hint method at $D$: $4704+1344/2^D$). End point 4740.49 against 4705.31 at $D=10$: 35.2 units lost. Per step (true drop / captured by the inherited term with $\omega_5=\frac{17}8$ / lost): $5\to6$: 20.3 / 3.66 / 16.7; $6\to7$: 10.5 / 0.89 / 9.7; $7\to8$: 5.2 / 0.22 / 5.0; $8\to9$: 2.6 / 0.05 / 2.6; $9\to10$: 1.3 / 0.01 / 1.3.
Inside $5\to6$ (designs agent, exact, $P_6$): $4725\le4726.45$ (refined average with the true $\omega_6$) $\le4730.92$ (inherited $\omega$) $\le4741.13$ (max over $T$) $\le4741.67$: 61% of the slack is "average over $T\le$ maximum over $T$", i.e. treating the 63 restrictions as independent.

**[proven] No single-restriction correction through frames.** Let $Q$ be a level-5 partition on $T_0$, $R$ a hyperplane of $T_0$ ($d=4$ instance) and $T',T''$ the two other hyperplanes of level 6 through $R$. For any pair-free $Q',Q''$ on $T',T''$ with $Q'|_R=Q''|_R=Q|_R$ there is a pair-free level-6 partition restricting to $Q,Q',Q''$ (unite the blocks through each block of $Q|_R$; $T_0,T',T''$ pairwise meet in $R$ only). So frame information of one restriction bounds each neighbour only by $\max\{K_5(Q'):Q'\supseteq Q|_R\}\ge K_5(Q)$: no gain at the top. Constraints between restrictions appear only between hyperplanes through different frames of $T_0$, i.e. need at least two placed hyperplanes: a level-6 computation.

**[proven] Pair term** (usable as test 3). For hyperplanes $T_0,T_1$ of a level-6 $P$, $G=T_0\cap T_1$, and every kept set $U$:
$$\min_T\mathrm{osc}_T(U)\ \ge\ o_{\rm pair}(U):=\min\Big\{\mathrm{osc}_{T_0},\ \mathrm{osc}_{T_1},\ \mathrm{osc}_G,\ \min_{w\notin\langle w_0,w_1\rangle}\max\big(\mathrm{osc}_{T_w\cap T_0},\mathrm{osc}_{T_w\cap T_1}\big)\Big\},$$
because every hyperplane $T_w$, $w\notin\langle w_0,w_1\rangle$, contains the two 4-flats $T_w\cap T_0$, $T_w\cap T_1$, $T_{w_0+w_1}\supset G$, and the oscillation of a hyperplane is at least that of the view of any of its sub-hyperplanes (L6(a)). So $\omega_6(P)\ge\omega_{\rm pair}:=\mathbb E_Uo_{\rm pair}(U)\ge\max(\omega_5(P|_{T_0}),\omega_5(P|_{T_1}))$, a function of $P|_{T_0\cup T_1}$ only, and $K_6(P)\le$ the average over pairs of $\frac12(13440H_5(Q_0)+13440H_5(Q_1))-\kappa_5\omega_{\rm pair}$. **[computed, designs agent]** As an end-point correction the pair term gains nothing: an explicit glued pair of end-point partitions, cut from an optimal $d=6$ partition, has $\omega_{\rm pair}=\frac{17}8$ and attains $\frac{2351283}{496}=M$ exactly. By Remark (i) of Section 2 it could in any case lower $\tau$ by at most $0.13$ per unit; it remains an optional pruning aid (test 3).

**[estimate] Sharper inheritance** ($\omega^+(Q)=\inf$ of $\omega_6$ over the level-6 extensions of $Q$ in place of $\omega_5(Q)$; annealed value 2.84375 for the end-point partitions): at most 1.63 units, needs a certified minimisation over 64 labels per list element. Superseded by Theorem 3.

## 6a. Can the list be pruned to partitions that can occur?

**What is valid [proven].** Sections 2 and 4 use the list only through two properties of the hyperplanes of a counterexample $P$ (a pair-free level-6 partition with $K_6(P)>\tau$): a hyperplane whose restriction is not in the list has $K_5\le f$, and one whose restriction is in the list has $K_5\le M$ and appears among the candidates. So the list may be replaced by any set $\mathcal L'$ (closed under $G_5$) with

> (CERT$'_{f,\tau}$) for every pair-free level-6 $P$ with $K_6(P)>\tau$ and every hyperplane $T$: $K_5(P|_T)>f\ \Rightarrow\ P|_T\in\mathcal L'$,

and $M\ge\max K_5$ over the restrictions that can occur. Proposition 2 then holds with its hypothesis read as $K_6(P)>\tau$ (not merely $\frac1{63}\sum_TK_5(P|_T)>\tau$: (CERT$'_{f,\tau}$) speaks about counterexamples only, and "$P|_T\notin\mathcal L'\Rightarrow K_5(P|_T)\le f$" is available only for them). Theorem 3 and Proposition 4 use Proposition 2 and the list only in this way, so their statements and proofs are unchanged. So a list run may discard a leaf $Q$ whenever it has a proof that $Q$ is not a hyperplane restriction of any counterexample.

**A criterion that is valid and non-trivial: frames of roots [proven].** Let $T_0$ be a hyperplane of $P$ with the largest $K_5$, $Q_0=P|_{T_0}$; $K_5(Q_0)>\tau$. Every other hyperplane $T$ meets $T_0$ in a 4-flat, so $P|_T$ contains the $d=4$ partition $Q_0|_{T\cap T_0}$ as a hyperplane restriction, and $K_5(P|_T)\le K_5(Q_0)$. Hence (CERT$'_{f,\tau}$) holds for
$$\mathcal L'=\{Q:K_5(Q)>\tau\}\ \cup\ \{Q:\ f<K_5(Q)\le\tau,\ Q\text{ has a hyperplane restriction equal (up to }G_4)\text{ to one of some }Q_0\text{ with }K_5(Q_0)>\tau\}.$$
The list run must then certify: (a) all pair-free $Q$ with $K_5>\tau$ (they are the roots; none can be dropped); (b) of the band $f<K_5\le\tau$ only the partitions sharing a $d=4$ restriction with a partition of (a). The gluing search is unchanged (its candidates contain a frame of the root by construction).

**How much this saves [estimate].** Only the band $(f,\tau]$ is affected, and $\tau-f=\frac8{55}(M-\tau)$: with the family-A counts the band holds roughly a third to a half of the orbits above $f$ (e.g. $f=4736.25$, $\tau=4736.79$: between 6,843 and 37,935 orbits lie above $\tau$). Whether many band partitions fail to share a frame with a partition above $\tau$ is not known (it can be counted on the family-A table by canonicalising the $31$ restrictions of each orbit); the frames at 4788 and 4774 are shared by most top partitions, so I expect little. And the engine reaches a leaf before it can discard it: the saving is in output and in the gluing step, not in the search tree of the list run, unless the criterion is turned into a rule for inner nodes.

**Why nothing stronger is available [proven / argued].**
1. *Partitions above $\tau$ cannot be pruned by any single-frame test.* Each is a potential root, and "has a second member through a frame" is always true: through every frame $R$ of $Q$ the two other hyperplanes can carry copies of $Q$ itself (Section 6: any two extensions of $R$ can be glued to $Q$). A test that looks at one frame at a time is vacuous.
2. *Tests on several frames jointly are the gluing search itself*, and they need the candidates, i.e. the list: "can $Q$ be glued to 8 further members" is decided by running Section 4 from the root $Q$ with all list elements of $K_5\le K_5(Q)$ that contain a frame of $Q$. This can be organised as a fixed point after the list exists (drop every element that is in no gluing with $n\ge9$ members, repeat; members of a counterexample survive every round), which shrinks the input of the gluing step but not the list run.
3. *Counting does not force strong members.* With a complete list only above $f'>\tau$, a counterexample could consist of 63 hyperplanes with $K_5\in(\tau,f']$; the inequality $n'(M-f)+n''(f'-f)>63(\tau-f)$ gives no lower bound on the number $n'$ of hyperplanes above $f'$. So completeness above $\tau$ (in fact above $f=\tau-\frac8{55}(M-\tau)$, up to the frame criterion) is necessary for this method: the list size at the target threshold is its intrinsic cost.

So: yes in the limited form above (band $(f,\tau]$, frame criterion), no for the partitions above $\tau$.

## 7. Files

`nontop.py`, `nontop.log` (subspace structure of the non-top hyperplanes), `list_sizes.py`, `list_sizes.log` (family A orbits above a floor, $\Gamma=\frac{589}2$), `famA_table.log` (levels and ranges of $K$ in family A); for Section 4a: `pb.cpp` (measurement tool and certificate dump), `pb_check.py` (exact checker of certificates), `mkvectors.py`, `pb_check_vectors.log`, `pb_brute.py` and `pb_brute_*.log` (brute-force test of Theorem 5), `d6_optima_33.txt`, `gen_double.py`: all in `reductions/d6-code-logs.zip`. Test vectors: `reductions/d6-direct-bound-vectors.txt`.
