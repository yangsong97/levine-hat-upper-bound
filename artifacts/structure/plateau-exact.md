# Exact value at the plateau nodes: level-6 partitions that are 2-blind with a top up to a few defect labels

Author: structure agent. Version 2 (2026-11-12; v2: Section 4, items 1 and 2 on the oscillation term corrected after `structure/omega-lower-bound.md`: the minimum of $\omega_5$ on B\* is $\frac{25}{16}$, not $\frac74$, and the bound for top-blind partitions is now proven). Status labels: **[proven]**, **[computed]** (exact), **[conjectured]**. Programs and logs: `structure/plateau-exact.zip`. Context: the kind-D trees (`structure/universal-nodes-D.md`, `designs/kindD-tree-rules.md`) and rule (R) of `reductions/d6-shallow-addenda.md`, Section 4.2.

Summary.
- Theorem P **[proven]**: if all 96 class labels of a plane of level 6 lie in three blocks as a top says, except a set $L$ of at most 8 defect labels (each anywhere but in its home block), then $13440H_6(P)\le4725-\frac{20}{3}|L|$, with an exact formula for $|L|\le1$. Sharp values: 4725 ($L=\varnothing$), $\frac{14155}{3}=4718.33$ (one label in a block outside the top), $\frac{14135}{3}=4711.67$ and $\frac{14095}{3}=4698.33$ (one label in another block of the top).
- This is **not needed** for the kind-D statement: rule (R) on the sub-node of the conforming directions (reductions agent) closes the plateau nodes at 4725, which suffices. The theorem gives the true value there and shows that no completion of a plateau node comes near 4725.
- Section 4 answers the question what holds the floor 4725 and what could go below it.

## 1. Statement

Level 6: points $x\in\mathbb F_2^6$, labels $l=(a,b)$; $s_l(x)=+1$ if $l$ covers $x$ ($a\cdot x+b=1$) and $-1$ otherwise. For a partition $P$ a kept set $U$ is the union of a random set of blocks (each block kept independently with probability $\frac12$), $\hat f_U=\sum_{l\in U}s_l$, and
$$13440\,H_6(P)=3360+\tfrac{160}{3}\,\mathbb E_U\max_x\hat f_U(x),\qquad 13440\,H_4(P')=3360+224\,\mathbb E\max\hat f_{P'}$$
(as in Theorem R). Let $\pi=p+\langle u,v\rangle$ be a plane of level 6, with its 96 class labels in six classes of 16, its 30 sub-labels, and a top $t$ (three pairs of classes of different types; $t(\kappa)\in\{0,1,2\}$).

**Hypothesis.** $P$ is a partition of the 126 labels (pair-free or not), $X_0,X_1,X_2$ are three different blocks of $P$, and $L$ is a set of at most 8 class labels such that
- every class label $l\notin L$ lies in its home block $X_{h(l)}$, $h(l)=t(\text{class of }l)$;
- every $l\in L$ lies in a block $B(l)\ne X_{h(l)}$ (another block of the top, a block containing sub-labels or other defects, or a block of its own).

Let $P'$ be the partition of the 30 sub-labels (level 4, on $\mathbb F_2^6/\langle u,v\rangle$) whose blocks are: one block $Y$ of all sub-labels lying in $X_0\cup X_1\cup X_2$, and the non-empty intersections of the other blocks of $P$ with the sub-labels (the partition $P'$ of Theorem R).

**Theorem P [proven].**
$$\mathbb E\max\hat f_U\ \le\ 24+\sum_{l\in L}\kappa_l+\tfrac14\,\mathbb E\max\hat f_{P'},\qquad\text{with equality if }|L|\le1,$$
where $\kappa_l=-\frac18$ if $B(l)$ is none of $X_0,X_1,X_2$, and $\kappa_l\in\{-\frac14,-\frac12\}$ if $B(l)$ is another block of the top (both values occur; the value depends on the class of $l$ and on the block). Consequently
$$13440\,H_6(P)\ \le\ 4440+800\,H_4(P')+\tfrac{160}{3}\sum_{l\in L}\kappa_l\ \le\ 4725-\tfrac{20}{3}\,|L|,$$
using $\max H_4=\frac{57}{160}$ over all partitions of level 4 (the input of Theorem R). For $L=\varnothing$ this is the formula for 2-blind partitions with a top: $13440H_6(P)=4440+800H_4(P')$.

## 2. Proof

By a map of $G_6$ we may assume $p=0$, $u=1$, $v=2$. Write $x=(\xi,\eta)$, $\xi\in\mathbb F_2^2$ (bits 0, 1), $\eta\in\mathbb F_2^4$, and $a=(\alpha,\beta)$ in the same way; class labels have $\alpha\ne0$, sub-labels $\alpha=0$; $\pi=\{\eta=0\}$.

*(a) A whole class.* The 16 labels of the class $(\alpha,b)$ are $((\alpha,\beta),b)$, $\beta\in\mathbb F_2^4$, and $\sum_\beta s_{((\alpha,\beta),b)}(\xi,\eta)=(-1)^{b+1+\alpha\cdot\xi}\sum_\beta(-1)^{\beta\cdot\eta}=16\,[\eta=0]\,q_\kappa(\xi)$, where $q_\kappa(\xi)=\pm1$ is $+1$ iff the class covers the point $\xi$ of $\pi$. So a complete class contributes only on the plane.

*(b) The pattern function.* For a keep pattern $z\in\{0,1\}^3$ of $X_0,X_1,X_2$ let $Q_z(\xi)=\sum_\kappa z_{t(\kappa)}q_\kappa(\xi)$. $Q_{000}=Q_{111}=0$. For the six other $z$, $Q_z$ takes the values $2,0,0,-2$ on the four points of $\pi$; let $\xi^*_z$ be the point with $Q_z=2$. [computed for the 8 tops, all orders of the blocks and the six patterns, `kappa_table.py`; by hand: the classes are the six pairs of points of $\pi$, a top consists of the pairs $\{s_iq,\ s_is_{i+1}\}$, $i\in\mathbb Z/3$, for a numbering $s_0,s_1,s_2,q$ of the points.]

*(c) Decomposition.* Let $z$ be the keep pattern of $X_0,X_1,X_2$ and, for $l\in L$, $y_l$ the keep bit of $B(l)$, $\delta_l=y_l-z_{h(l)}\in\{-1,0,1\}$. If every class label were in its home block, the class labels would contribute $16[\eta=0]Q_z(\xi)$ by (a); the label $l\in L$ is counted there with $z_{h(l)}$ but is kept iff $y_l=1$. Hence
$$\hat f_U(\xi,\eta)=16\,[\eta=0]\,Q_z(\xi)+\sum_{l\in L}\delta_l\,s_l(\xi,\eta)+g_U(\eta),$$
where $g_U$ is the contribution of the kept sub-labels; it depends on $\eta$ only. Let $d'=\#\{l:\delta_l\ne0\}\le8$.

*(d) $z\notin\{000,111\}$.* At $(\xi^*_z,0)$ the value is $32+\sum_l\delta_ls_l(\xi^*_z,0)+g_U(0)\ge32-d'+g_U(0)$. At the other points of $\pi$ it is at most $0+d'+g_U(0)$. At a point with $\eta\ne0$ it is at most $d'+g_U(\eta)\le d'+g_U(0)+16$ (fact (ii) of the proof of Theorem R: exactly 8 of the 15 sub-directions have $\beta\cdot\eta=1$, each changes the value by at most 2). Since $d'\le8$, $32-d'\ge16+d'$, so
$$\max_x\hat f_U=32+\sum_{l\in L}\delta_l\,s_l(\xi^*_z,0)+g_U(0)\qquad\text{(exactly).}$$

*(e) $z\in\{000,111\}$.* Then $\hat f_U=\sum_l\delta_ls_l+g_U(\eta)$, so $\max_x\hat f_U\le\sum_l|\delta_l|+\max_\eta g_U(\eta)$. For $|L|=1$ this is an equality: for every $\eta$ there is a $\xi$ with $\delta_ls_l(\xi,\eta)=|\delta_l|$, because $\alpha_l\ne0$.

*(f) Expectation.* $\mathbb E[1_{z\notin\{000,111\}}\cdot32]=24$. $\mathbb E[1_{z\notin\{000,111\}}\,g_U(0)]=0$: every sub-label lies in $U$ together with $z\notin\{000,111\}$ with probability exactly $\frac38$ (in a block other than $X_0,X_1,X_2$: $\frac12\cdot\frac68$; in $X_i$: $\frac12-\frac18$), and the two labels of a sub-direction have opposite values at every point (proof of Theorem R). $\mathbb E[1_{z\in\{000,111\}}\max_\eta g_U(\eta)]=\frac14\mathbb E\max\hat f_{P'}$: given $z=000$ (or $111$) the sub-labels of $Y$ are all dropped (all kept) and the other blocks are kept independently (proof of Theorem R; blocks $B(l)$ that are none of the $X_i$ are among the other blocks). Therefore
$$\mathbb E\max\hat f_U\le24+\sum_{l\in L}\kappa_l+\tfrac14\mathbb E\max\hat f_{P'},\qquad\kappa_l=\mathbb E\big[1_{z\notin\{000,111\}}\,\delta_l\,s_l(\xi^*_z,0)\big]+\mathbb E\big[1_{z\in\{000,111\}}\,|\delta_l|\big],$$
with equality for $|L|\le1$. (Only the joint law of $(z,y_l)$ enters $\kappa_l$, so defects that share a block need no separate treatment.)

*(g) The constants.* If $B(l)$ is none of the $X_i$, $y_l$ is independent of $z$: $\kappa_l=\frac1{16}\sum_{z\ne000,111}(1-2z_{h(l)})\,s_l(\xi^*_z,0)+\frac18$. If $B(l)=X_j$, $y_l=z_j$ and $\delta_l=0$ for $z\in\{000,111\}$: $\kappa_l=\frac18\sum_{z\ne000,111}(z_j-z_{h(l)})\,s_l(\xi^*_z,0)$. Evaluated for the 8 tops, all classes and all $j$ [computed, `kappa_table.py`]: $-\frac18$ in the first case, $-\frac14$ or $-\frac12$ in the second. (By hand, with the notation of (b): $\xi^*_{\{i\}}=s_i$, $\xi^*_{\{i,i+1\}}=s_{i+1}$; the label covers $s_h$ and one of $q$, $s_{h+1}$; e.g. for a label outside the top the six signs sum to $-4$.)

*(h) Conclusion.* $\mathbb E\max\hat f_{P'}=60(H_4(P')-\frac14)\le\frac{51}{8}$. So $13440H_6(P)\le3360+\frac{160}3\big(24+\sum\kappa_l\big)+\frac{40}3\cdot60\,(H_4(P')-\frac14)=4440+800H_4(P')+\frac{160}3\sum_l\kappa_l\le4725-\frac{20}{3}|L|$. $\square$

Remarks. (1) $P$ need not be pair-free and nothing is assumed about the sub-labels; they may lie in the top blocks and in the blocks of the defects. (2) The bound $|L|\le8$ is used only in (d). (3) For $|L|\ge2$ the inequality in (e) can be strict (defects of the same type).

## 3. Checks and related computations [computed]

- `thmP_check.py` (exact fractions; all $2^m$ kept sets, 64 points; $P'$ evaluated on its 16 points): random tops, random defect sets with destinations inside and outside the top, random sub-labels, up to 14 blocks. 60 partitions with one defect: equality in all 60. 80 with up to 3 and 60 with up to 8 defects: 81 equalities, 59 strict inequalities, **0 violations** (`logs_thmP.txt`).
- Sharpness: with $P'$ a level-4 optimum ($H_4=\frac{57}{160}$) the values $\frac{14155}{3}$ and $\frac{14135}{3}$ are attained; they are the best completions found by the designs agent for the children "new fourth block" and "another block of the top" of DT node 0.
- Rule (R) at the plateau nodes, independently of the reductions agent (`ruleR.cpp`, written from the statement of Theorem R; all 10,416 planes, all triples of blocks): of the 13 classes of two top-blind members only two satisfy (R) at the node (type A, $|D|=36$; type B united with equal tops, $|D|=40$; both exactly 4725). The D class nodes with such a parent are, in the 0-based line numbering of the node files: **DT 0, 25, 30; DD 40, 41, 42, 43, 44, 77, 90, 94, 99, 100, 108, 110, 120** (`plateau_nodes.py`). For each of them the plateau node (all 48 class directions as the top says, free labels in new blocks) is closed by rule (R) on the 47 or 46 conforming directions: (R2) holds, $\frac18\sum M_z+\frac c2=24$ (`out_plateau.txt`). At the class nodes themselves (R) does not apply (e.g. DT 0: 35 conforming directions, (R2) fails): the tree must first reach 40 conforming directions.
- QD and UV nodes (`conform.cpp`: all planes, tops and assignments of the top blocks to blocks of the node): for each of the 90 children of the 21 QD class nodes at least 9 class directions are placed against any top, so rule (R) can never fire below a QD child; for the 5 UV nodes the minimum is 8. The QD trees are pure (D)+(F).

## 4. What holds the floor 4725, and what could go below it

**What holds it [proven].** By Theorem P with $L=\varnothing$, a level-6 partition that is 2-blind with a top has $13440H_6=4440+800H_4(P')$, and this is $4725$ exactly when the residual $P'$ is an optimum of level 4 ($H_4=\frac{57}{160}$). Such partitions exist (the known level-6 optima); 60 of their hyperplane restrictions are top-blind, and any two of these form a configuration of two top-blind members of type A or of type B (united, equal tops). So $\max13440H_6\ge4725$, the bound $13440H_6\le4725$ of Theorem W2 is sharp, and it is attained exactly in the two W2-sharp classes. A statement of the form "$13440H_6\le\tau$ for all partitions with two members above the floor" therefore needs $\tau\ge4725$ as soon as two of these top-blind restrictions lie above the floor; that this happens is reported by the designs agent (the child "free label in its home block" of DT node 0, a class node of two top-blind members, has a pair-free completion at exactly 4725) and is not re-checked here. [computed, by others] The other classes of two top-blind members are closed strictly below 4725 (Proposition R3: 4724.989, 4580.0, 4716.7); for the trees of the pair, UV and D nodes I have no statement about sharpness. With one defect label the plateau value drops to 4718.33 or less (Theorem P).

**Below 4725 at level 6: only through the oscillation term [the inequality is proven; its use is a proposal].** The quantity that bounds $V_2$ is $K_6=13440H_6-\kappa_6\,\omega_6$, $\kappa_6=\frac{103}{186}$, and the proofs of (G), (G$_D$) end with $K_6\le13440H_6\le4725$, dropping $\omega_6$. By Theorem 1 of `d6-feasibility.md`, $\omega_6(P)\ge\omega_5(P|_T)$ for every hyperplane. In every case of (G$_D$) the partition has a hyperplane $T_0$ with $K_5(P|_{T_0})>f$. Hence, with
$$\omega_*(f)=\inf\{\omega_5(Q):\ Q\text{ pair-free of level 5},\ K_5(Q)>f\},$$
the same trees and theorems give $K_6(P)\le4725-\kappa_6\,\omega_*(f)$, and the statement becomes $\tau=\max\big(4725-\kappa_6\,\omega_*(f),\ \frac{M+62f}{63}\big)$. No tree changes. What would be needed:
1. A proven lower bound for $\omega_*(f)$. For recorded partitions $\omega_5$ is in the run output. **Corrected in version 2** (details: `structure/omega-lower-bound.md`). [computed] B\*: minimum $\frac74$ on its first level (the 8 orbits with $K_5=\frac{1173333}{248}$), $\frac{55}{32}$ on the third level, $\frac{25}{16}$ on the fourth (10 orbits with $K_5=\frac{4687035}{992}=4724.8337$); kind D above $\frac{18899}4$: minimum $\frac{143}{64}$. For top-blind partitions the blind-closure runs give no list, so a theorem is needed; it is now **[proven, with an exhaustive level-3 enumeration]**: $\omega_5(Q)\ge\frac{29}{16}$ for every pair-free top-blind $Q$ with $K_5(Q)>4711.0010$, and $\ge\frac{121}{64}$ if $K_5(Q)>4724.2651$ (the value $\frac{31}{16}$ conjectured in version 1 holds only above $4727.4745$). With $\omega_*=\frac{25}{16}$: $4725-\frac{103}{186}\cdot\frac{25}{16}=4724.1347$, i.e. $0.351498$. (Version 1 said $4724.031$ with $\omega_*=\frac74$; that overlooked the fourth level of B\*.)
2. A lower floor. $\frac{M+62f}{63}\le4724.1347$ needs $f\le4723.871$, about 0.9 below $\frac{18899}{4}$: a new run, a larger recorded set (kind D with homes on level 3 and below, B\* level 4, possibly new kinds), and the kind test on it.
So this route gains at most about 0.87 units ($6.4\cdot10^{-5}$ in $V_2$) and costs a full further round; a run at $f=4724$, for which the level-4 lists exist, already gives $\frac{M+62\cdot4724}{63}=4724.2617$ ($0.351508$).

**Level 7 [formula proven, given $\max H_5$; the rest is a remark].** The same computation one level up: a level-7 partition that is 2-blind with a top has $\mathbb E\max\hat f=48+\frac14\mathbb E\max\hat f_{P'}$ with $P'$ of level 5, i.e. $H_7=\frac14+\frac{48+31(H_5(P')-\frac14)}{508}$. With $\max H_5=\frac{1401}{3968}$ this is at most $\frac{22809}{65024}=0.350778$, i.e. $4714.45$ in units of $\frac1{13440}$. So the family that is sharp at level 6 (4725) reaches only 4714.45 at level 7 (level 5: 4745.32, level 4: 4788; the sequence tends to $\frac7{20}=4704$). A level-7 version of the scheme would therefore have its floor near 4714.5 ($0.35078$) instead of 4725, but it needs the level-6 analogue of everything used now at level 5: certified statements about all level-6 partitions with $K_6$ above a floor near 4714 (their kinds, class nodes of level 7, trees). Nothing of this exists; I have not started any computation in that direction.

## 5. Files (`structure/plateau-exact.zip`)

`thmP_check.py`, `kappa_table.py` (Theorem P); `ruleR.cpp` (rule (R) on a node, all planes and triples of blocks), `plateau_nodes.py`, `plateau.nodes.txt`, `plateau.idx`, `out_plateau.txt`; `conform.cpp`, `qd_children.py`; logs.
