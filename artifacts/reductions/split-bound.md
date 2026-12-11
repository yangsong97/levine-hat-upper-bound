# The weighted split bound at gluing nodes

Author: reductions agent. Version 3 (v2: measurements with all designs, LP weights; v3: Section 7a on the nodes that remain, pair caps). Status labels: **[proven]**, **[computed]** (exact unless stated), **[measured]** (engine runs; the engine copy used here evaluates the new bound in double precision and is a measurement tool, not a certificate).
Code, logs and test vectors: `reductions/split-code-logs.zip`, `reductions/split-bound-vectors.txt` (Section 9).

## 0. Summary

A node of the $d=5$ gluing search has some labels placed and a set of free directions. The search prunes with (i) the hyperplane average with caps and the oscillation term (L5), (ii) the additive penalty bound. Both fail on a family of pair roots that then costs most of the run time (Section 6). The bound below contains the plain average L2, the coupled form L3 and the refined average L5 as special cases and has free weights.

| | Statement | Status |
|---|---|---|
| S | For weights $\lambda_T\ge0$ on hyperplanes that cover every free direction with total weight 1: $\ \mathbb E\max\hat f\le\mathbb E_z\max_xR_z(x)+\sum_T\lambda_T\,\mathbb E\max g_T$, where $R_z$ is an explicit function of the placed labels. | proven (Theorem S) |
| S' | Refinement by the oscillation of the hyperplane orthogonal to the direction between a maximiser and a minimiser. | proven (Theorem S') |
| | Caps may replace the true hyperplane values; $K$-form for runs with $\Gamma>224$: prune if $B_{\rm ref}-\kappa\,\mathrm{OscLB}\le\tau$. | proven (Corollaries 1, 2) |
| | Integer form with equal weights on a union of classes of hyperplanes ("design"); every free direction is covered exactly $c$ times. | proven (Proposition 3) |
| | Exact test of S and S' on complete partitions (125,820 node/design cases): 0 violations. Planted-solution tests of the engine copy with the bound switched on (8 sets of 32, two of them with all 255 designs at every call): all pass (Section 5). | computed |
| | On all 6,907 pair roots that survive every existing rule at $\tau=4762$ (roots 0–10, 40–115): S' $\le4757.74$ for all, $\le4750$ for 80%; the existing bounds give L5 $\ge4762.26$, FP $\ge4762.26$ (median 4790 on the hardest roots); the best completions found by annealing are near 4727. | measured |
| | Engine copy: every node that survives the penalty bound is cut for $\tau\ge4758$ ($\Gamma=\frac{589}2$). Below, with all 255 designs: 99.9% at 4756, 99.4% at 4754, 54% to 71% on heavy roots at 4742 (greedy designs: 98.8%, 69%, 23% to 39%). Pair roots with 6 blocks and caps 4788/4781 are not cut by any design (Section 7). | measured |

## 1. Setting and conventions

Level $d=5$ (everything holds for every $d$ with $n=2(2^d-1)$ and $n'=2(2^{d-1}-1)$ in place of 62 and 30). Conventions of `solvers/d5-node-spec.md`.

- **Directions** $a\in A=\mathbb F_2^5\setminus\{0\}$, written as integers $1..31$; points $x\in\mathbb F_2^5$ ($0..31$); $a\cdot x$ = parity of the bitwise AND; $\chi_a(x)=(-1)^{a\cdot x}$.
- **Labels** $(a,b)$, $b\in\{0,1\}$, index $2(a-1)+b$. $P$ is a pair-free partition of the 62 labels (no block contains $(a,0)$ and $(a,1)$). A **kept set** $U$ is the union of the kept blocks, each block being kept independently with probability $\frac12$.
- $f_U(a)=\mathbf 1[(a,1)\in U]-\mathbf 1[(a,0)\in U]\in\{-1,0,1\}$, $\ \hat f_U(x)=\sum_{a\in A}f_U(a)\chi_a(x)$, and
$$H_5(P)=\frac14+\frac1{124}\,\mathbb E_U\max_x\hat f_U(x),\qquad 13440\,H_5(P)=3360+\frac{13440}{124}\,\mathbb E_U\max_x\hat f_U(x).$$
(Solvers' notation: $T_\varepsilon=2\hat f_U$ with $\varepsilon_k=+1$ iff block $k$ is kept, $\Phi_5=\mathbb E\max T_\varepsilon=2\,\mathbb E\max\hat f_U$, $13440H_5=3360+\frac{1680}{31}\Phi_5$.)
- **Hyperplanes** $T_w=\{a\in A:a\cdot w=0\}$, $w=1..31$ (15 directions, 30 labels). $g^U_w(x)=\sum_{a\in T_w}f_U(a)\chi_a(x)$. Since $a\cdot w=0$ for $a\in T_w$,
$$g^U_w(x+w)=g^U_w(x)\quad\text{for all }x.\tag{0}$$
The restriction $P|_{T_w}$ is a pair-free partition of level 4 (distinct blocks of the restriction lie in distinct blocks of $P$, so its kept sets are the sets $U\cap\{\text{labels of }T_w\}$ with the right law), and
$$h_w(P):=13440\,H_4(P|_{T_w})=3360+224\,\mathbb E_U\max_xg^U_w(x),\qquad\text{i.e.}\quad \mathbb E_U\max_xg^U_w=\frac{h_w(P)-3360}{224}.\tag{N}$$
(Solvers: $h_w=3360+112\,\Phi_4(P|_{T_w})$, the view of $T_w$ is $2g_w$; stored as $N4_w$ with $h_w=448\,N4_w/2^{30}$.)
- $\mathrm{osc}_w(U)=\frac12\big(\max_xg^U_w-\min_xg^U_w\big)$, a non-negative integer (all values of $g^U_w$ have the parity of the number of $a\in T_w$ with $f_U(a)\ne0$). $\omega_5(P)=\mathbb E_U\min_w\mathrm{osc}_w(U)$.

**Node.** A set $\Pi\subseteq A$ of *placed* directions (both labels placed) and the set $F=A\setminus\Pi$ of *free* directions (no label placed; the engine never places half a pair). The placed labels are partitioned into $k$ non-empty blocks $B_1,\dots,B_k$. A **completion** of the node is a pair-free partition $P$ of all 62 labels whose restriction to the placed labels is $\{B_1,\dots,B_k\}$: every $B_i$ lies in one block of $P$, and these $k$ blocks of $P$ are distinct (the free labels are added to them or form new blocks).

For a completion $P$ and a kept set $U$ let $z_i=\mathbf 1[B_i\subseteq U]$. Because the $k$ blocks of $P$ containing $B_1,\dots,B_k$ are distinct, the **keep pattern** $z=(z_1,\dots,z_k)$ is uniform on $\{0,1\}^k$, for every completion. For a placed direction $a$, with $(a,b)\in B_{i_b(a)}$,
$$f_U(a)=z_{i_1(a)}-z_{i_0(a)}=:f_z(a),$$
a function of the node and of $z$ only. Note $f_{\bar z}=-f_z$ for the complementary pattern $\bar z=1-z$.

**Weights.** Numbers $\lambda_w\ge0$, $w=1..31$; $\mathcal S=\{w:\lambda_w>0\}$. Covering condition:
$$\sum_{w:\,a\in T_w}\lambda_w=1\qquad\text{for every free direction }a\in F.\tag{C}$$
For placed $a$ put $\rho_a=1-\sum_{w:\,a\in T_w}\lambda_w$ (any sign), and
$$R_z(x)=\sum_{a\in\Pi}\rho_a\,f_z(a)\,\chi_a(x),\qquad D_t(R)=\max_x\big(R(x)-R(x+t)\big)\quad(t\ne0).$$
$R_z$ depends on the node, the weights and $z$, not on the completion. $D_t(R)\ge0$ (the numbers $R(x)-R(x+t)$ come in pairs of opposite sign), $D_t(R)\le\max R-\min R$, and $R_{\bar z}=-R_z$.

Hyperplanes of $\mathcal S$ need not be incomplete: a complete hyperplane (all 15 directions placed) may carry weight too; its value $h_w$ is then known exactly.

## 2. The bound

**Lemma 0 (identity).** For every completion $P$, every kept set $U$ with pattern $z$, and every $x$:
$$\hat f_U(x)=\sum_{w\in\mathcal S}\lambda_w\,g^U_w(x)+R_z(x).\tag{1}$$

*Proof.* $\sum_w\lambda_wg^U_w(x)=\sum_{a\in A}\big(\sum_{w:a\in T_w}\lambda_w\big)f_U(a)\chi_a(x)$. For free $a$ the coefficient is 1 by (C). For placed $a$ it is $1-\rho_a$ and $f_U(a)=f_z(a)$. So the sum equals $\hat f_U(x)-\sum_{a\in\Pi}\rho_af_z(a)\chi_a(x)$. $\square$

**Theorem S [proven].** For every completion $P$ of the node and all weights with (C),
$$\mathbb E_U\max_x\hat f_U(x)\ \le\ \mathbb E_z\max_xR_z(x)+\sum_{w\in\mathcal S}\lambda_w\,\mathbb E_U\max_xg^U_w(x),$$
where $\mathbb E_z$ is the average over the $2^k$ patterns.

*Proof.* In (1) take the maximum over $x$ term by term ($\lambda_w\ge0$), then the expectation over $U$. The term $\max_xR_z$ depends on $U$ only through $z$, which is uniform on $\{0,1\}^k$. $\square$

**Theorem S' [proven].** Let $\ell_w(z)$, $w\in\mathcal S$, be numbers such that
$$\mathrm{osc}_w(U)\ \ge\ \ell_w(z)\quad\text{for every completion $P$ under consideration and every kept set $U$ of $P$ with pattern }z.\tag{L}$$
Put $\lambda_t=0$ and $\ell_t=0$ for $t\notin\mathcal S$. Then for these completions
$$\mathbb E_U\max_x\hat f_U(x)\ \le\ \sum_{w\in\mathcal S}\lambda_w\,\mathbb E_U\max_xg^U_w(x)+\frac12\,\mathbb E_z\,M(z),\qquad M(z)=\max_{t\ne0}\Big[D_t(R_z)-2\lambda_t\,\ell_t(z)\Big].$$
If moreover $\ell\ge0$, the right side is at most that of Theorem S.

*Proof.* Fix $P$ and $U$ with pattern $z$; write $r_w=\max_xg^U_w-\min_xg^U_w=2\,\mathrm{osc}_w(U)$. Claim:
$$\max_x\hat f_U-\min_x\hat f_U\ \le\ \sum_{w\in\mathcal S}\lambda_wr_w+\max_{t\ne0}\big[D_t(R_z)-\lambda_tr_t\big].\tag{2}$$
*Case 1: $\hat f_U$ is not constant.* Take a maximiser $x_+$ and a minimiser $x_-$; $t_0=x_++x_-\ne0$. By (1),
$$\max\hat f_U-\min\hat f_U=\sum_{w\in\mathcal S}\lambda_w\big(g^U_w(x_+)-g^U_w(x_-)\big)+R_z(x_+)-R_z(x_++t_0).$$
If $t_0\in\mathcal S$, the summand $w=t_0$ vanishes by (0) ($x_-=x_++t_0$). Every other summand is at most $\lambda_wr_w$, and $R_z(x_+)-R_z(x_++t_0)\le D_{t_0}(R_z)$. So the left side is at most $\sum_{w\in\mathcal S}\lambda_wr_w-\lambda_{t_0}r_{t_0}+D_{t_0}(R_z)$, which is at most the right side of (2).
*Case 2: $\hat f_U$ is constant.* The left side is 0. For any fixed $t\ne0$ the right side of (2) is at least $\sum_{w\in\mathcal S,\,w\ne t}\lambda_wr_w+D_t(R_z)\ge0$.

By (L) and $\lambda\ge0$, $-\lambda_tr_t\le-2\lambda_t\ell_t(z)$, so (2) gives $\max\hat f_U-\min\hat f_U\le\sum_{w\in\mathcal S}\lambda_wr_w+M(z)$. Take the expectation over $U$. The complement $U^c$ of a kept set has the same law as $U$, and $f_{U^c}=-f_U$, hence $\hat f_{U^c}=-\hat f_U$, $g^{U^c}_w=-g^U_w$; therefore $\mathbb E(\max\hat f_U-\min\hat f_U)=2\,\mathbb E\max\hat f_U$ and $\mathbb Er_w=2\,\mathbb E\max g^U_w$. $M(z)$ depends on $U$ through $z$ only. Divide by 2.

Comparison with S: if $\ell\ge0$ then $M(z)\le\max_tD_t(R_z)\le\max R_z-\min R_z$, and $\mathbb E_z(\max R_z-\min R_z)=2\,\mathbb E_z\max R_z$ because $R_{\bar z}=-R_z$. $\square$

**Corollary 1 (caps) [proven].** Let $\mathrm{cap}_w$, $w\in\mathcal S$, be numbers, and let $P$ be a completion of the node with $h_w(P)\le\mathrm{cap}_w$ for all $w\in\mathcal S$. Then
$$13440\,H_5(P)\ \le\ B_{\rm plain}:=3360+\frac{13440}{124}\Big(\mathbb E_z\max_xR_z+\sum_{w\in\mathcal S}\lambda_w\,\frac{\mathrm{cap}_w-3360}{224}\Big),$$
and, if (L) holds for $P$,
$$13440\,H_5(P)\ \le\ B_{\rm ref}:=3360+\frac{13440}{124}\Big(\frac12\,\mathbb E_zM(z)+\sum_{w\in\mathcal S}\lambda_w\,\frac{\mathrm{cap}_w-3360}{224}\Big).$$

*Proof.* By (N), $\mathbb E\max g^U_w=(h_w(P)-3360)/224\le(\mathrm{cap}_w-3360)/224$, and these terms enter Theorems S and S' with coefficients $\lambda_w\ge0$. $\square$

*Which completions.* The hypothesis $h_w(P)\le\mathrm{cap}_w$ is exactly the one under which the engine's sum test at the node is valid: the engine's cap of an incomplete hyperplane $T_w$ (largest list member consistent with the placed labels of $T_w$ and within the clamp; the floor or the direct cap if $P|_{T_w}$ is not a list member; the clamp) is an upper bound for $h_w(P)$ for every completion that the subtree of the node is responsible for, and for a complete hyperplane the exact value is used. So the split bound may be applied wherever the sum test is applied, with the same caps, and cuts the node if $B\le\tau$.

**Requirements on $\ell_w(z)$.** Only (L): $\ell_w(z)$ is computed from the node and $z$ and is a lower bound for $\mathrm{osc}_w(U)$ (in the unit of $g$: half the range of $g^U_w$) for all completions of the subtree and all $U$ with pattern $z$. It is needed for $w\in\mathcal S$ only; $\ell=0$ is always allowed. Legitimate choices are the per-hyperplane lower bounds that the engine already uses for its oscillation term:
- $\ell_w(z)=\varphi\big(|D(z)\cap T_w|\big)$, $D(z)=\{a\in\Pi:f_z(a)\ne0\}$, $\varphi=(0,1,2,2,2,3,4,4,4,\dots)$ the non-decreasing minorant of mosc (`structure/pruning-bounds.md`, table and node bound: $\mathrm{osc}_w(U)\ge\mathrm{mosc}(D(U)\cap T_w)\ge\varphi(|D(U)\cap T_w|)$ and $D(U)\cap T_w\supseteq D(z)\cap T_w$);
- the oscillation of the view of a subspace of $T_w$ all of whose directions are placed (frames of complete hyperplanes; L6(a) of the solvers' README), and the exact $\mathrm{osc}_w$ if $T_w$ is complete;
- the maximum of such bounds.

All of these satisfy $\ell_w(\bar z)=\ell_w(z)$, which the integer form below uses to halve the work. The tests and measurements in this document use the first choice only.

**Special cases.** (a) $\lambda_w=\frac1{15}$ for all 31 hyperplanes: (C) holds (every direction lies in 15 hyperplanes), $\rho=0$, $R=0$, $M(z)=-\frac2{15}\min_w\ell_w(z)$, and Corollary 1 reads $13440H_5\le\frac1{31}\sum_w\mathrm{cap}_w-\frac{224}{31}\mathbb E_z\min_w\ell_w(z)$: the refined average L5 with caps. Theorem S gives the plain average L2. (b) $\lambda_w=\frac1{15}$ on the incomplete hyperplanes only: (C) holds because every hyperplane through a free direction is incomplete; $R_z=\frac1{15}\sum_{w\ \rm complete}g_w$; this is the coupled form L3. (c) New: other weights. At a pair root the best weights found leave out whole groups of hyperplanes (Sections 3, 6).

## 3. The $K$-form for runs with $\Gamma>224$

In a run with coefficient $\Gamma$ (`reductions/d6-feasibility.md`, Corollary 4; solvers' G11) the quantity to bound is
$$K(P)=13440\,H_5(P)-\kappa\,\omega_5(P),\qquad\kappa=\frac{\Gamma-224}{31}\ \ (\Gamma=\tfrac{589}2:\ \kappa=\tfrac{141}{62}),$$
and the run proves $K(P)\le\tau$ for all pair-free $P$. The engine keeps at every node a number $\mathrm{OscLB}$ with $\omega_5(P)\ge\mathrm{OscLB}$ for every completion of the node (inherited from an ancestor, L6(c)).

**Corollary 2 [proven].** If $P$ is a completion with $h_w(P)\le\mathrm{cap}_w$ ($w\in\mathcal S$), (L) holds and $\omega_5(P)\ge\mathrm{OscLB}$, then
$$K(P)\ \le\ B_{\rm ref}-\kappa\,\mathrm{OscLB}.$$
The node is cut if $B_{\rm ref}-\kappa\,\mathrm{OscLB}\le\tau$.

*Proof.* $13440H_5(P)\le B_{\rm ref}$ (Corollary 1) and $-\kappa\,\omega_5(P)\le-\kappa\,\mathrm{OscLB}$ ($\kappa\ge0$); add. $\square$

*No double counting.* The two inequalities concern two different functionals of $P$. Corollary 1 is an upper bound for $H_5(P)$ alone; it holds for $\kappa=0$, and the numbers $\ell_w(z)$ are used inside its proof (inequality (2), for each $U$ separately). $K$ is by definition $13440H_5$ minus $\kappa\omega_5$, so a valid upper bound for the first minus $\kappa$ times a valid lower bound for the second is a valid upper bound for $K$; no relation between the $\ell_w(z)$ and $\mathrm{OscLB}$ is needed or used. This is the pattern of rule (iii) of G11 ("every direct upper bound $B$ on $13440H_5$ is compared with $\tau+\kappa\,\mathrm{OscLB}$"). Consistency check: with uniform weights (special case (a)) and $\mathrm{OscLB}=\mathbb E_z\min_w\ell_w(z)$, Corollary 2 reads $K\le\frac1{31}\sum_w\mathrm{cap}_w-\frac{224+31\kappa}{31}\mathrm{OscLB}=\frac1{31}\big(\sum_w\mathrm{cap}_w-\Gamma\,\mathrm{OscLB}\big)$, which is the engine's sum test with $\Gamma$ (rule (ii) of G11).

## 4. Designs: an integer form

Let the free directions lie in a coset: $F\subseteq a_0+V$, where $V=W^\perp$ for a subspace $W\subseteq\mathbb F_2^5$ of dimension $r$ and $w\cdot a_0=1$ for the vectors $w$ of a basis of $W$. At a node with placed hyperplanes $T_{w_1},\dots,T_{w_r}$ ($w_i$ independent) the free directions are exactly $\{a:a\cdot w_i=1\ \forall i\}=a_0+V$ with $W=\langle w_1,\dots,w_r\rangle$: $r=2$, $|F|=8$ at a pair root ($w_1=16$, $w_2=w_1'$); $r=3$, $|F|=4$ with three hyperplanes.

For $w\ne0$ and $s\in V$: $a_0+s\in T_w$ iff $w\cdot s=w\cdot a_0$. Hence:

- $w\in W$, $w\cdot a_0=1$: $T_w$ contains no free direction ($2^{r-1}$ hyperplanes: the complete ones).
- $w\in W\setminus\{0\}$, $w\cdot a_0=0$: $T_w$ contains all of $a_0+V$ (*full* hyperplanes; $2^{r-1}-1$ of them: $T_{16+w_1'}$ at a pair root, three with three hyperplanes placed).
- $w\notin W$: the functional $\nu=w|_V$ is non-zero. The *class* of $w$ is the coset $w+W$ ($2^r$ hyperplanes, the same $\nu$); there are $2^{5-r}-1$ classes (7 classes of 4 at a pair root, 3 classes of 8 with three hyperplanes).

**Proposition 3 [proven].** Every class covers every direction of $a_0+V$ exactly $2^{r-1}$ times. Consequently, if $\mathcal S$ is the union of $j$ classes and $q$ full hyperplanes ($j+q\ge1$), every free direction lies in exactly $c=2^{r-1}j+q$ hyperplanes of $\mathcal S$, and $\lambda_w=\frac1c$ on $\mathcal S$ satisfies (C).

*Proof.* Fix the class $w+W$ and $s\in V$. For $u\in W$: $(w+u)\cdot s=w\cdot s$ (as $u\cdot s=0$) and $(w+u)\cdot a_0=w\cdot a_0+u\cdot a_0$. The map $u\mapsto u\cdot a_0$ is a non-zero linear functional on $W$ (it is 1 on a basis vector), so it takes each value on $2^{r-1}$ elements; hence exactly $2^{r-1}$ members $w+u$ of the class satisfy $(w+u)\cdot s=(w+u)\cdot a_0$, i.e. contain $a_0+s$. A full hyperplane contains every direction of $a_0+V$ once. $\square$

(At a pair root: each class has 4 hyperplanes and each free direction is in 2 of them; $c=2j+q$, $q\in\{0,1\}$, 255 designs. An implementation should assert the covering count directly: for every free $a$, $\#\{w\in\mathcal S:a\cdot w=0\}=c$.)

**Integer form.** For a design $\mathcal S$ with covering number $c$ let $n_{\mathcal S}(a)=\#\{w\in\mathcal S:a\in T_w\}$ and
$$W_z(x)=\sum_{a\in\Pi}\big(c-n_{\mathcal S}(a)\big)f_z(a)\chi_a(x)=c\,R_z(x)\in\mathbb Z .$$
Theorems S and S' multiplied by $c$:
$$c\,\mathbb E\max\hat f\ \le\ \mathbb E_z\max_xW_z+\sum_{w\in\mathcal S}\mathbb E\max g_w,\qquad
c\,\mathbb E\max\hat f\ \le\ \sum_{w\in\mathcal S}\mathbb E\max g_w+\frac12\,\mathbb E_z\max_{t\ne0}\Big[D_t(W_z)-2\cdot\mathbf 1[t\in\mathcal S]\,\ell_t(z)\Big].$$
With $\mathbb E\max g_w\le(\mathrm{cap}_w-3360)/224$ and $13440H_5=3360+\frac{13440}{124}\mathbb E\max\hat f$:
$$B_{\rm ref}=3360+\frac{13440}{124\,c}\Big(\sum_{w\in\mathcal S}\frac{\mathrm{cap}_w-3360}{224}+\frac1{2^{k+1}}\sum_{z}\max_{t\ne0}\big[D_t(W_z)-2\cdot\mathbf 1[t\in\mathcal S]\ell_t(z)\big]\Big),$$
and $B_{\rm plain}$ with $\frac1{2^k}\sum_z\max_xW_z$ in place of the last term. Since $W_{\bar z}=-W_z$, $D_t(-W)=D_t(W)$ and $\ell_t(\bar z)=\ell_t(z)$, the sum over $z$ may be taken over the $2^{k-1}$ patterns with $z_k=0$ and doubled. In the solvers' units ($\Phi_5=2\,\mathbb E\max\hat f$, $\Phi_4^{\rm cap}(w)=(\mathrm{cap}_w-3360)/112$, $\widetilde W_\varepsilon=2W_z=\sum_k\varepsilon_kv_k$ with $v_k=\sum_{(a,b)\in B_k}(c-n_{\mathcal S}(a))\chi_{(a,b)}$):
$$2^{k+1}c\,\Phi_5\ \le\ 2^{k+1}\sum_{w\in\mathcal S}\Phi_4^{\rm cap}(w)+\sum_{\varepsilon}\max_{t\ne0}\Big[D_t(\widetilde W_\varepsilon)-4\cdot\mathbf 1[t\in\mathcal S]\,\ell_t(\varepsilon)\Big].$$
All terms are integers after multiplication by the denominators of the caps. Each bracket maximum is $\ge0$ whenever some $t\notin\mathcal S$ exists (always: complete hyperplanes are not in a design), so partial sums over $z$ are non-decreasing and the evaluation can stop as soon as the threshold is exceeded. Cost of one design: one Gray-code sweep over $2^{k-1}$ patterns, per pattern 31 directional ranges of a 32-point vector (16 differences each).

**Choice of the design.** Any design gives a valid bound, so the choice needs no proof. Section 7 compares the greedy removal of classes with the exhaustive search over all 255 designs: the exhaustive search is clearly stronger. Weights need not be equal: the best weights are the solution of a linear program (for S: minimise $\mathbb E_z\mu_z+\sum\lambda_we_w$ subject to $\mu_z\ge R_z(x)$, (C), $\lambda\ge0$; $R_z$ is affine in $\lambda$; for S' the constraints are $\mu_z\ge R_z(x)-R_z(x+t)-2\lambda_t\ell_t(z)$). On the one node where the LP for S was solved (HiGHS, `splitbound.py`) its optimum coincided with the best design.

## 5. Tests

**Exact test of the inequalities [computed]** (`split_check.py`, integers and exact fractions). For a complete pair-free partition $P$ of level 5 (random blind completions and local optima, 6 to 12 blocks), keep the labels of two (resp. three) random hyperplanes as "placed", regard the other 8 (resp. 4) directions as free, and for **every** design (255 resp. 15) evaluate S and S' with the true values $\mathbb E\max g_w$ of $P$ as caps and $\ell_w(z)=\varphi(|D(z)\cap T_w|)$; the bound must be at least $c\,\mathbb E\max\hat f_U$ of $P$.

| run | partitions | node/design cases | S violated | S' violated | S' above S | equality in S' |
|---|---|---|---|---|---|---|
| `split_check.log` | 102 | 27,540 | 0 | 0 | 0 | 1 |
| `split_check2.log` (seed 11) | 182 | 49,140 | 0 | 0 | 0 | 1 |
| `split_check3.log` (seed 23) | 182 | 49,140 | 0 | 0 | 0 | 2 |

**Planted-solution tests of the engine copy [computed]** (`plant_split.py`, the solvers' planted test: the 32 partitions of `data/plant_d5.txt`, all with $13440H_5=4745.32$, $\omega_5\in[2.14,2.44]$; the engine aborts if any rule cuts a node that still contains an image of the planted partition; floor-4760 list). The split bound is called at every node that contains a planted image and survives the other rules.

| run | $\Gamma$ | $\tau$ | position of the split bound | designs | result | calls of the split bound on nodes containing a planted image |
|---|---|---|---|---|---|---|
| a | 224 | 4745 | after the penalty bound | greedy | 32 of 32 pass | 39,864, none cut |
| b | 224 | 4745.32 (planted value 4745.3226) | after | greedy | 32 of 32 pass | 39,864, none cut |
| b2 | 224 | 4745.32 | before the penalty bound | greedy | 32 of 32 pass | 39,864, none cut |
| c | $\frac{589}2$ | 4739 | after | greedy | 32 of 32 pass | 39,864, none cut |
| d | $\frac{589}2$ | $K(P)-0.001$ for each planted $P$ ($K(P)$ from 4739.78 to 4740.45) | after | greedy | 32 of 32 pass | 39,864, none cut |
| d2 | $\frac{589}2$ | $K(P)-0.001$ | before | greedy | 32 of 32 pass | 39,864, none cut |
| bx | 224 | 4745.32 | after | all 255 designs at every call (`splitexh=1`) | 32 of 32 pass | 39,864, none cut |
| dx | $\frac{589}2$ | $K(P)-0.001$ | after | all 255 designs at every call | 32 of 32 pass | 39,864, none cut |

Runs b, d, bx and dx are the sharp ones: the threshold is just below the value of the planted partition, so a bound that is too small by more than 0.003 resp. 0.001 units at any node on the way to a planted image makes the test fail.

**Engine value against exact arithmetic [computed].** `split_exact.py`, `split_vectors.py` recompute the bound of the engine copy in exact fractions from the dumped nodes: largest difference to the double value of the engine copy $4.9\cdot10^{-7}$ over 400 nodes (the engine copy compares with a tolerance $10^{-7}$; it is a measurement tool).

## 6. Why the engine needed it: the pair roots that survive everything

**[measured]** Run of `solvers/solvers-code-v2` at $\tau=4762$, floor 4760, `pen=32` (reproduced here: 291 roots, 754,401 pair roots, 6,933,783 nodes). Nodes per depth / expanded: depth 1: 3,050,936 / 7,113; depth 2: 27,429 / 6,933; 3: 45,489 / 4,949; 4: 830,471 / 3,656; 5: 819,032 / 1,126; 6: 801,424 / 878; 7: 798,682 / 874; 8: 540,149 / 70. So 3.9 of the 6.9 million nodes are below 7,113 pair roots that survive the sum test, the oscillation term and the penalty bound.

What these nodes are (root 58, value 4781, 30 survivors, all with two hyperplanes placed and 8 free directions): hyperplane average with caps 4774.23, OscLB 1.2188, so L5 gives 4765.42; additive penalty bound: T 4896, GR 4815, FP-32 4790.4 to 4790.9. Best completion found by annealing (`nodeclimb`, a lower bound for the truth): 4726.3 to 4727.1. The node stays alive, with the same 46 placed labels, through seven successive "this hyperplane is not a list member" steps, each of which tries 3 to 331 list candidates in all block identifications (about 4,000 children per step); it dies only when seven caps have dropped to the floor. The caps say that each of 26 hyperplanes can individually be completed to a list member of value 4774; jointly they cannot, and neither bound sees it.

**[measured]** Bounds on all surviving pair roots (`splitb`, exhaustive over the designs, $\ell_w=\varphi(|D\cap T_w|)$ only; units of 1/13440):

| roots (level) | nodes | L5 (engine) | FP-32 | L3 | L3 refined | best design, plain | best design, refined |
|---|---|---|---|---|---|---|---|
| 40–58 (4781) | 327 | 4763.8 … 4765.4 | 4787.5 … 4792.7 | 4770.4 … 4771.7 | 4763.8 … 4765.4 | 4751.6 … 4761.0 | **4747.2 … 4748.7** |
| 0–10 (4788) | 98 | 4765.2 … 4766.3 | 4790.9 … 4793.3 | 4771.3 … 4772.7 | 4765.2 … 4766.3 | 4749.2 … 4761.7 | **4747.7 … 4749.8** |
| 59–115 (4774) | 6,482 | 4762.3 … 4767.2 | 4762.3 … 4790.9 | 4769.5 … 4773.1 | 4760.7 … 4765.4 | 4749.8 … 4771.6 | **4741.9 … 4757.7** (median 4747.7) |

For the 6,482 nodes of the last row the refined best design is $\le4755$ for 97.3%, $\le4750$ for 80.2%, $\le4748$ for 50.0%; with the $K$-correction $-2.2742\,\mathrm{OscLB}$ ($\Gamma=\frac{589}2$): $\le4755$ for 99.9%, $\le4752$ for 97.1%, $\le4748$ for 84.1%. Many values are exactly a level of $H_5$ (2,672 nodes at 4741.94, 304 at 4745.32): there the bound is attained by a blind completion. On the example node the best design drops one class (the four hyperplanes $T_w$, $w\in8+\langle16,w_1\rangle$) and puts weight $\frac1{13}$ on the other 24 generic hyperplanes and on $T_{16+w_1}$; then $R=\frac1{13}\big(g_{T_{16}\setminus G}+g_{T_{w_1}\setminus G}\big)+\frac4{13}g_{G'}$ with $G=T_{16}\cap T_{w_1}$ and $G'=\{a\in G:a\cdot8=0\}$.

## 7. Engine measurements

All runs: engine copy `d5glue_split` (solvers' v2 plus the options below), `pen=32`, split bound called after the penalty bound on its survivors, $\ell_w=\varphi(|D\cap T_w|)$, double arithmetic. "Calls" = nodes that survive the sum test, the oscillation term and the penalty bound.

**Pruning mode (`split=1`, greedy designs) [measured].**

| $\tau$ | list floor | $\Gamma$ | pair roots | nodes without / with the split bound | time without / with | split calls, cut |
|---|---|---|---|---|---|---|
| 4762 | 4760 | 224 | 754,401 | 6,933,783 / – | 116 s (4 thr) / – | – |
| 4760 | 4760 | $\frac{589}2$ | 725,343 | 5,383,972 / 2,913,978 | 117 s (3 thr) / 57 s (4 thr) | 7,005, all cut |
| 4758 | 4750 | $\frac{589}2$ | 943,461 | 12,505,033 / 5,719,664 | 505 s (3 thr) / 127 s (4 thr) | 11,657, all cut |

At these thresholds nothing is expanded below a pair root. (The node count 5,719,664 at $\tau=4758$ equals that of the solvers' v3 run with direct mode: v3 does not count the nodes of direct mode.)

**Measurement mode (`split=3`: bound evaluated at every call, node not expanded) [measured].**

| $\tau$ | list floor | roots | pair roots | calls | cut (greedy design) | survive | largest ($K$-bound $-\tau$) among survivors |
|---|---|---|---|---|---|---|---|
| 4756 | 4750 | all 761 | 1,591,210 | 15,695 | 15,505 (98.8%) | 190 | 6.59 |
| 4754 | 4750 | all 762 | 1,793,193 | 29,239 | 20,071 (68.6%) | 9,168 | 9.11 |
| 4750 | 4750 | 0–12 (4788, 4781) | 503,046 | 170,132 | 169,695 (99.7%) | 437 | 15.82 |
| 4744 | 4740 | 10 (4788, 6 blocks) | 82,728 | 77,376 | 37,938 (49.0%) | 39,438 | 19.44 |
| 4744 | 4740 | 14 (4781, 6 blocks) | 41,158 | 58,432 | 37,096 (63.5%) | 21,336 | 15.99 |
| 4742 | 4740 | 9 (4788, 6 blocks) | 398,652 | 92,830 | 21,792 (23.5%) | 71,038 | 23.08 |
| 4742 | 4740 | 11 (4781, 6 blocks) | 91,598 | 67,631 | 26,343 (39.0%) | 41,288 | 17.99 |
| 4742 | 4740 | 0 (4788, 5 blocks) | 193,744 | 29,083 | 10,770 (37.0%) | 18,313 | 23.08 |
| 4742 | 4740 | 59 (4774) | 89,304 | 21,555 | 12,105 (56.2%) | 9,450 | 12.80 |

Histograms of the values are in the logs (`meas.out`, `vecgen.out`). (At $\tau=4758$ and above: pruning mode, table above, everything cut.)

Reading: with the greedy design the bound removes every survivor of the penalty bound down to $\tau=4758$, almost all at 4756, and a decreasing share below. The survivors with the largest values are pair roots with $m=6$ blocks below the roots of value 4788 and 4781: the caps of almost all 28 generic hyperplanes are 4788 or 4781 there, while the truth is at most 4745.32.

**Greedy against exhaustive designs [computed on the test vectors, exact].** The greedy chain (start from all classes, remove one class at a time while $B_{\rm ref}$ decreases) often stops far from the best of the 255 designs. On the 60 nodes of `reductions/split-bound-vectors.txt` (pair roots of heavy roots at $\tau=4742$, 4744, 4750): the best design is lower than the greedy one by 5.2 units on average (up to 17.7; equal on 8 of 60 nodes). With $\Gamma=\frac{589}2$ the $K$-form cuts 18 of the 60 nodes at $\tau=4742$ with the greedy design and 34 with the best design. The best design has $c=9$ (four classes and the full hyperplane) on 36 nodes, $c=1$ (the full hyperplane $T_{16+w_1}$ alone) on 17, $c=13$ on 7. The largest values (best design 4761.51, $K$-form 4758.52) belong to pair roots with 6 blocks in which nearly all caps are 4788 or 4781; these nodes are not cut at the pair-root level by any design and have to be expanded.

**Engine with all 255 designs (`splitexh=1`, measurement mode) [measured].**

| $\tau$ | list floor | roots | calls | cut, greedy | cut, all designs | survive | largest ($K$-bound $-\tau$) |
|---|---|---|---|---|---|---|---|
| 4756 | 4750 | all 761 | 15,695 | 15,505 | 15,677 (99.9%) | 18 | 6.59 |
| 4754 | 4750 | all 762 | 29,239 | 20,071 | 29,068 (99.4%) | 171 | 9.11 |
| 4750 | 4750 | 0–12 | 170,132 | 169,695 | 169,731 (99.8%) | 401 | 13.11 |
| 4742 | 4740 | 9 | 92,830 | 21,792 | 50,390 (54.3%) | 42,440 | 20.31 |
| 4742 | 4740 | 11 | 67,631 | 26,343 | 48,055 (71.1%) | 19,576 | 12.89 |
| 4742 | 4740 | 0 | 29,083 | 10,770 | 17,024 (58.5%) | 12,059 | 20.31 |

(`measx.out`. Times in measurement mode, where every design is evaluated in full: 274 s against 218 s at $\tau=4756$; 521 s against 131 s for roots 0–12 at 4750. In pruning mode the evaluation of a design stops as soon as its partial pattern sum exceeds the threshold.)

So with all designs the bound removes practically all survivors of the penalty bound down to $\tau=4754$ and more than half of them on the heavy roots at $\tau=4742$; the pair roots with 6 blocks and caps 4788/4781 remain (largest values 13 to 20 units above $\tau$).

**Linear-programming weights [computed, floating point].** `splitlp.py` solves the linear program for S' (Section 4) on the vector nodes with at most 8 blocks (51 of the 60): the optimum is below the best design by 6.6 units on average (at most 12.8; equal on one node). On the worst node (6 blocks, 26 caps at 4788 or 4781; best design 4761.51) the optimal weights give 4756.72, i.e. a $K$-form value of 4753.7: still not cut below about 4754. The optimal weights are supported on 14 to 25 hyperplanes and are not constant on classes. An engine could use them only with rational weights and an exact re-evaluation (any non-negative weights with (C) are valid); not pursued here.

## 7a. The nodes that remain, and what was tried on them

**What they are [computed].** For the 16 vector nodes with the largest best-design values, annealing over the completions (`nodeclimb`, three seeds, a lower bound for the truth) finds completions with $13440H_5=4745.32$ (the conjectured maximum) in 7 of them, among them the three worst (best design 4761.51, LP weights 4756.72), 4743.63 in 4, 4741.94 in 1, 4740.24 in 2, 4725.00 in 2. So the pair roots that no design cuts are ancestors of optimal and near-optimal partitions: the truth there is 0 to 5 units below $\tau+\kappa\,\omega$ for $\tau\approx4742$, while the bound is 11 to 16 units above the truth. No relaxation of this type will cut them at the pair-root level for $\tau\le4745$; they have to be enumerated (and in a list run below the end point they are where the leaves are).

**Pair caps [proven].** At a pair root (placed $T_{16}$, $T_{w_1}$; $u=16+w_1$) let $w\notin\{16,w_1,u\}$. For a free direction $a$: $a\cdot u=a\cdot16+a\cdot w_1=0$, so $a\cdot(w+u)=a\cdot w$: the hyperplanes $T_w$ and $T_{w+u}$ contain the **same** four free directions. The 28 generic hyperplanes are 14 such pairs (each class of Section 4 consists of two pairs).

**Proposition 5.** For every completion $P$ of the node (within the clamps), $h_w(P)+h_{w+u}(P)\le PC(w)$, where $PC(w)$ is the maximum of: (i) over every list candidate $c$ of $T_w$ within its clamp and consistent with the placed labels, and every identification of the blocks of $c$ that contain no placed label with new blocks or with node blocks without a label in $T_w$: $h(c)$ plus the exact value of $T_{w+u}$, which is then complete (only if that value respects the clamp of $T_{w+u}$); (ii) the same with $w$ and $w+u$ exchanged; (iii) the sum of the two non-member caps (minimum of clamp, list floor and direct cap). In the sum test and in the split bound with a design, $\mathrm{cap}_w+\mathrm{cap}_{w+u}$ may be replaced by $PC(w)$ (a design contains both members of a pair with the same weight).

*Proof.* If $P|_{T_w}$ is a list member, it is one of the candidates in (i), with the identification induced by $P$ (this is the completeness of the engine's candidate placement); it fixes the blocks of the 8 free labels of $T_w$, which are the 8 free labels of $T_{w+u}$, so $h_{w+u}(P)$ is the exact value computed. If $P|_{T_w}$ is not a member but $P|_{T_{w+u}}$ is: (ii). Otherwise both are at most their non-member caps. $\square$

**[measured]** (`d5glue_split` with `D5PAIRCAP=1`; nodes that survive the split bound with all designs): at $\tau=4742$, root 9 (253 nodes, every 100th survivor): 6.8 of the 14 pairs improve, the average of the 31 caps drops by 6.1 units (4.2 to 13.2), the best-design $K$-form by 1.7 on average (median 1.6, at most 12.0); cost 0.07 s per node (at most 0.7 s). At $\tau=4750$, roots 9–10 (328 nodes): cap average $-3.8$, best design $-2.4$ on average, 0.03 s per node. The worst nodes (6 blocks) are unchanged: their best designs do not contain the improved pairs. A table of pair caps indexed by the common 3-flat is not practical (the value depends on the 38 placed labels of the two hyperplanes); the enumeration on the fly costs what is stated.

**Full-hyperplane rule [proven, not useful].** Corollary 1 is monotone in each cap, so for any design $\mathcal S$ with covering number $c$ and $w\in\mathcal S$: a completion with $K(P)>\tau$ has $h_w(P)>\mathrm{cap}_w-\frac{31c}{15}\big(B_{\rm ref}-\kappa\,\mathrm{OscLB}-\tau\big)$ (the rule G3' is the case $c=15$ with all hyperplanes). With $\mathcal S=\{T_u\}$, $c=1$, one could branch on $T_u$ first: every candidate completes the partition. Measured at $\tau=4742$, root 9 (42,440 survivors): the threshold is above the list floor for 78% of the nodes, but $T_u$ then has a median of 48,608 candidates and 336,000 complete partitions per node ($7\cdot10^{10}$ in total for this root). Not competitive with direct mode.

**Linear-programming weights**: Section 7. They lower the worst nodes from 4761.51 to 4756.72 and are the strongest form of the bound, but do not change the conclusion.

## 8. Notes for an implementation in `d5glue`

1. Call it after the penalty bound, on its survivors only (the penalty bound removes 99.5% of the nodes it sees at a fraction of the cost). Unlike the penalty bound it depends on the caps, so it can be re-evaluated when clamps change.
2. Use the per-hyperplane oscillation bounds the engine already has (views of the frames of complete hyperplanes) for $\ell_w$; the measurements here use $\varphi(|D\cap T_w|)$ only.
3. Exact form: Section 4; compare $2^{k+1}c\cdot\frac{31}{1680}(\tau+\kappa\,\mathrm{OscLB}-3360)$ with the integer right side by cross-multiplication.
4. The design and its optimisation need no proof: any union of classes and full hyperplanes is valid; the program should assert that every free direction lies in exactly $c$ members of $\mathcal S$. Search all 255 designs at a pair root (with early exit on the partial pattern sum), not only the greedy chain.
5. The theorem does not need the coset structure: at any node, any non-negative weights with (C) are valid (e.g. in direct mode, when some of the 8 free directions have been placed, the designs of the original pair root still satisfy (C) for the remaining free directions; hyperplanes that have become complete may stay in $\mathcal S$ with their exact values).
6. The same bound applies at $d=4$ (frames as hyperplanes, caps from the $d=3$ table) for the cap of a non-member hyperplane.
7. Not done: linear-programming weights for S', combination with penalties for partially covered free directions.

## 9. Files

`reductions/split-bound-vectors.txt`: test vectors (format in its header). `reductions/split-code-logs.zip`:

- `split_check.py` and logs: exact test of Theorems S and S' on complete partitions.
- `split_exact.py`, `split_vectors.py`: exact rational evaluation of dumped nodes; generator of the test vectors.
- `d5glue_split.cpp`, `d5glue_split.patch.txt`: engine copy and its diff against `solvers/solvers-code-v2/src/d5glue.cpp` (options `gam16=GN/GD` for $\Gamma=16\,GN/GD$, `split=1` pruning after the penalty bound, `split=2` before it, `split=3` measurement, `splitexh=1` all designs; environment `D5SPLITDUMP`, `D5SPLITEVERY`, `D5SPLITSURV`, `D5DUMP` for node dumps). Measurement tool only: the split bound is evaluated in doubles with a tolerance.
- `plant_split.py` and logs: planted-solution tests.
- `splitlp.py` and log (LP weights for S' on the vector nodes), `vecstats.py`; `splitb.cpp` (all designs for dumped nodes, plain and refined, doubles), `splitbound.py` (LP for S on one node, scipy/HiGHS), `splitstats.py`, `nodeclimb.cpp` (annealing over the completions of a node), `logstats.py`, `stabest.py`.
- `pcstats.py`, `frstats.py`, `logs/pc_*.err.gz`, `logs/fr_4742_r9.stats`, `logs/worst_climb_*.out`: pair caps, full-hyperplane rule and annealing on the worst nodes (Section 7a).
- logs of all runs quoted.
