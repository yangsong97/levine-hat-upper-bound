# Pruning bounds at gluing nodes of the $d=5$ search

Author: structure agent. Status of every statement is marked **[proven]**, **[computed]** (exact arithmetic) or **[empirical]**.
Code, logs and tables: `structure/code-and-data.zip` (files named in Section 9).

## Summary

| Bound | Uses | Status | Cost per node ($d=5$, $K=2^k$ keep patterns) | Tightness at two-hyperplane nodes |
|---|---|---|---|---|
| T (trivial, = direct bound) | placed part | proven | one sweep, $32K$ | 85 units above the truth (median) |
| GR (nested greedy penalties) | placed part | proven | one sweep, about $300K$ | median 20 to 39, max 169 |
| **FP-$R$** (additive penalties by $R$ rounds of fictitious play) | placed part | proven for every $R$; penalties are re-checked exactly at run time | $R$ sweeps; measured 0.5 ms median for $R=32$, $k\le10$ | **median 0.2 to 2.4, 91 to 95% of nodes within 5 units, max 11** on the best known partitions |
| LP (optimal additive penalties) | placed part | proven; reference only | LP solver, seconds | limit of the additive family |
| oscillation term $\omega$ with exact table | refined hyperplane average | proven + computed table | one table lookup per hyperplane and keep pattern | adds about 1 unit over the literature agent's lemma at these nodes |
| $d=4$ cap for a non-member hyperplane (Section 7) | placed part of the hyperplane | proven | FP at $d=4$, cacheable | 22 units below the floor 4760 on average (FP-32) |

Units: $1/13440$ throughout ("units"). The truth is the largest $H_5$ (resp. $H_4$) over all completions of the node.

Main facts for the solver:

1. **[computed]** At $d=5$, on 1500 random gluings of two list partitions with both hyperplane values $\ge4774$, FP-32 gives a bound $\le4755$ for 91% of the nodes and $\le4745.32$ for 49%. On the same nodes the hyperplane average with exact "best incomplete view" caps is never below 4763, and the refined average (caps minus the oscillation term) never below 4755.7. The two-hyperplane node is where a direct bound on $\mathbb E\max$ beats the averages by 20 units.
2. **[computed]** At $d=4$ the truth is known for every two-frame node (complete list above 4760). FP-32 is exact up to 1.6 units on every sampled node whose best completion is 4788 or 4781 (600 nodes); 0 violations in 8,700 nodes.
3. **[proven]** At a root node (one hyperplane placed) additive penalties give nothing beyond T. The averages are the only tool there.
4. **[computed]** The additive family has an intrinsic loss of 15 to 30 units on nodes whose best completion is far from optimal ($d=4$ levels 4774 and below): the LP optimum shows the same loss. Such nodes need branching or the averages.

## 0. Notation

$m=2^d$ points, $n=2(m-1)$ labels $(a,b)$, $a\in\mathbb F_2^d\setminus0$, $b\in\mathbb F_2$; $(a,b)$ covers $x$ iff $a\cdot x+b=1$; $\chi_a(x)=(-1)^{a\cdot x}$. So $(a,1)$ covers $x$ iff $\chi_a(x)=+1$ and $(a,0)$ covers $x$ iff $\chi_a(x)=-1$.

For a kept set $U$ of labels, $c_U(x)=\tfrac12|U|+\tfrac12\hat f_U(x)$ with
$$\hat f_U(x)=\sum_{(a,1)\in U}\chi_a(x)-\sum_{(a,0)\in U}\chi_a(x),\qquad H_d(P)=\tfrac14+\frac{\mathbb E\max_x\hat f_U(x)}{2n}.$$
(The solvers' code uses $\Phi=2\,\mathbb E\max\hat f$.)

**Node.** A set $F$ of *free* directions (both labels unplaced) and a partition of all other labels into $k$ non-empty blocks $B_1,\dots,B_k$; $K=2^k$. A *completion* is a partition of all labels whose restriction to the placed labels is $\{B_i\}$; its blocks are the $B_i$ enlarged by free labels, and *new* blocks made of free labels only. Two-hyperplane node: $F=\{a:a\cdot t_0=a\cdot t_1=1\}$ ($2^{d-2}$ directions); root node: $F=\{a:a\cdot t_0=1\}$.

For $z\in\{0,1\}^k$ (keep pattern of the placed blocks):
$$P_z(x)=\sum_{i:z_i=1}\ \sum_{(a,b)\in B_i}(-1)^{b+1}\chi_a(x),\qquad P^*_z=\max_xP_z(x),\qquad \mathrm{gap}_z(x)=P^*_z-P_z(x).$$
All values of $P_z$ have the parity of the number of kept placed labels, so every gap is an even integer.

In a completion with a given keep pattern of all blocks, a free direction $a$ is *active* if exactly one of $(a,0),(a,1)$ is kept, with *sign* $s_a=+1$ if $(a,1)$ is kept and $-1$ if $(a,0)$ is kept. Then
$$\hat f_U(x)=P_z(x)+\sum_{a\ \mathrm{active}}s_a\chi_a(x).\tag{0.1}$$

## 1. The additive penalty bound

**Definition.** A *penalty system* is a family of numbers $c_a(z,s)\in[0,2]$ ($a\in F$, $z\in\{0,1\}^k$, $s=\pm1$) with
$$\sum_{a\in F}c_a\big(z,\chi_a(x)\big)\ \le\ \mathrm{gap}_z(x)\qquad\text{for all }z\text{ and all }x.\tag{F}$$

**Lemma 1 [proven].** For a penalty system, every $z$, every $A\subseteq F$ and signs $(s_a)_{a\in A}$:
$$\max_x\Big[P_z(x)+\sum_{a\in A}s_a\chi_a(x)\Big]\ \le\ P^*_z+\sum_{a\in A}\big(1-c_a(z,s_a)\big).$$

*Proof.* Fix $x$ and let $A^-=\{a\in A:\chi_a(x)\ne s_a\}$. Then $P_z(x)+\sum_As_a\chi_a(x)=P^*_z-\mathrm{gap}_z(x)+|A|-2|A^-|$. On the other hand
$$\sum_{a\in A}c_a(z,s_a)=\sum_{a\in A\setminus A^-}c_a(z,\chi_a(x))+\sum_{a\in A^-}c_a(z,s_a)\le\sum_{a\in F}c_a(z,\chi_a(x))+2|A^-|\le\mathrm{gap}_z(x)+2|A^-|,$$
using $c\ge0$ for the first sum, $c\le2$ for the second, and (F). Subtracting gives the claim at $x$. $\square$

**Placements.** For a completion and $a\in F$ let $i$ be the index of the placed block that received $(a,1)$, or $*$ if $(a,1)$ is in a new block, and $j$ the same for $(a,0)$. The *placement* of $a$ is $(i,j)$, $(i,*)$, $(*,j)$, $(*,*)$ (two different new blocks), or $\varnothing$ if both labels are in one block. For a placement $o$ define
$$\begin{aligned}
V_a(i,j)&=\frac1K\sum_z\Big(\mathbf 1[z_i=1,z_j=0]\,(1-c_a(z,+))+\mathbf 1[z_i=0,z_j=1]\,(1-c_a(z,-))\Big),\\
V_a(i,*)&=\frac1{2K}\sum_z\Big(\mathbf 1[z_i=1]\,(1-c_a(z,+))+\mathbf 1[z_i=0]\,(1-c_a(z,-))\Big),\\
V_a(*,j)&=\frac1{2K}\sum_z\Big(\mathbf 1[z_j=1]\,(1-c_a(z,-))+\mathbf 1[z_j=0]\,(1-c_a(z,+))\Big),\\
V_a(*,*)&=\frac1{4K}\sum_z\big(2-c_a(z,+)-c_a(z,-)\big),\qquad V_a(\varnothing)=0 .
\end{aligned}$$

**Theorem 1 [proven].** For every penalty system and every completion $P$ of the node,
$$\mathbb E\max_x\hat f_U(x)\ \le\ \frac1K\sum_zP^*_z+\sum_{a\in F}\max_oV_a(o),\qquad H_d(P)\le\frac14+\frac1{2n}\Big(\frac1K\sum_zP^*_z+\sum_{a\in F}\max_oV_a(o)\Big),$$
the maximum over the $k(k-1)+2k+1$ placements other than $\varnothing$.

*Proof.* Fix the completion. The keep bits of its blocks are independent and uniform; the block containing $B_i$ has bit $z_i$, so $z$ is uniform on $\{0,1\}^k$. By (0.1) and Lemma 1 with $A$ the set of active directions, for every keep pattern
$$\max_x\hat f_U(x)\le P^*_z+\sum_{a\in F}\mathbf 1[a\text{ active}]\,\big(1-c_a(z,s_a)\big).$$
Take expectations. The summand of $a$ depends only on $z$ and on the bits of the blocks containing $(a,1)$ and $(a,0)$. For placement $(i,j)$: $a$ is active iff $z_i\ne z_j$, with sign $+$ iff $z_i=1$; expectation $V_a(i,j)$. For $(i,*)$: the bit $w$ of the new block is independent of $z$; $a$ is active with sign $+$ iff $z_i=1,w=0$ and with sign $-$ iff $z_i=0,w=1$; expectation $V_a(i,*)$. $(*,j)$ is symmetric. For $(*,*)$ the two new bits are independent of $z$ and of each other: each sign with probability $\frac14$. For $\varnothing$ the direction is never active. That new blocks may be shared between several free directions is irrelevant: only the joint law of $z$ and the (at most two) bits of one direction enters its summand. Finally $V_a(\varnothing)=0\le V_a(*,*)$: if $x$ maximises $P_z$ then (F) gives $c_a(z,\chi_a(x))=0$, so $c_a(z,+)+c_a(z,-)\le2$ for every $z$. $\square$

Remarks.
- **[proven]** *Convexity.* (F) is a system of linear inequalities, so a convex combination of penalty systems is a penalty system.
- **[proven]** *Restricted placements.* If the search knows that only placements in a set $O_a$ can occur for $a$ (for instance because the restriction to the third hyperplane $T_{t_0+t_1}$, which contains all free directions, must be a list partition extending the common frame), the maximum may be taken over $O_a$; the bound then holds for the completions that respect the restriction.
- **[proven, not implemented]** *Half-placed directions.* The same proof works label by label: an unplaced label $(a,b)$ contributes $(-1)^{b+1}\chi_a(x)$ when kept; give it penalties $c(z)\in[0,2]$ for its only sign, include it in (F), and use the values $\frac1K\sum_{z_j=1}(1-c(z))$ (existing block $j$) and $\frac1{2K}\sum_z(1-c(z))$ (new block). For a direction with both labels unplaced the pair treatment above is stronger (both kept cancels exactly).
- Validity never depends on how the penalties were found. A solver can use any heuristic and re-check (F) in integers.

## 2. Three penalty choices, in integer form

Write $\sigma(x)=(\chi_a(x))_{a\in F}$. Points with equal $\sigma$ form *sign classes*; at a two-hyperplane node the classes are the $2^{d-1}$ pairs $\{x,x+t_0+t_1\}$ (16 at $d=5$), at a root node the $2^d$ single points. For a class $C$ put $g_z(C)=\frac12\min_{x\in C}\mathrm{gap}_z(x)$, a non-negative integer. For $a\in F$, $s=\pm1$: $\gamma_a^s(z)=\min\{g_z(C):\sigma_a(C)=s\}$. A maximiser of $P_z$ lies in one of the two halves, so at most one of $\gamma_a^\pm(z)$ is positive; call that sign $s_a(z)$ (the *penalisable sign*) and its value $\gamma_a(z)$.

Penalties are stored as integers: $c_a(z,s_a(z))=2w_a(z)/W$ with integers $0\le w_a(z)\le W$, and $c=0$ for the other sign. Condition (F) becomes
$$\sum_{a:\ \sigma_a(C)=s_a(z)}w_a(z)\ \le\ W\,g_z(C)\qquad\text{for all }z\text{ and all classes }C.\tag{F'}$$
Write $w_a^+(z)=w_a(z)$ if $s_a(z)=+1$ and $0$ otherwise, $w_a^-(z)$ likewise. Define the integers
$$\begin{aligned}
L_a(i,j)&=4\Big[\sum_{z_i=1,z_j=0}w_a^+(z)+\sum_{z_i=0,z_j=1}w_a^-(z)\Big],&
L_a(i,*)&=2\Big[\sum_{z_i=1}w_a^+(z)+\sum_{z_i=0}w_a^-(z)\Big],\\
L_a(*,j)&=2\Big[\sum_{z_j=1}w_a^-(z)+\sum_{z_j=0}w_a^+(z)\Big],&
L_a(*,*)&=\sum_z\big(w_a^+(z)+w_a^-(z)\big).
\end{aligned}$$
Then $V_a(o)=\frac12-\frac{L_a(o)}{2KW}$ and Theorem 1 reads

$$\boxed{\ 2KW\cdot\mathbb E\max\hat f\ \le\ N:=2W\sum_zP^*_z+|F|\,KW-\sum_{a\in F}\min_oL_a(o),\qquad H_d\le\frac14+\frac N{4nKW}\ }$$

**Prune rule.** For a threshold $\tau=p/(13440\,q)$: every completion has $H_d\le\tau$ if $13440\,q\,N\le4nKW\,(p-3360\,q)$.

All $L_a(o)$ come from the superset sums $\zeta^\pm_a(S)=\sum_{z\supseteq S}w^\pm_a(z)$ for $|S|\le2$ (one in-place transform of size $K$ per direction and sign, $kK/2$ additions): $\sum_{z_i=1,z_j=0}w^+=\zeta^+(\{i\})-\zeta^+(\{i,j\})$, and so on.

**T [proven].** $w\equiv0$, $W=1$: $2K\,\mathbb E\max\hat f\le2\sum_zP^*_z+|F|K$. This is the direct bound of the existing codes.

**GR [proven].** $W=1$. For each $z$ sort the directions with $\gamma_a(z)>0$ by increasing $\gamma_a(z)$ (ties by index): $a_1,\dots,a_r$. Put $w_{a_j}(z)=\min\big(1,\ \gamma_{a_j}(z)-\sum_{i<j}w_{a_i}(z)\big)$.
*Feasibility.* By induction $\sum_{i\le j}w_{a_i}\le\gamma_{a_j}$, so all $w\ge0$. For a class $C$ let $j^*$ be the largest $j$ with $\sigma_{a_j}(C)=s_{a_j}(z)$. Every such $j$ has $g_z(C)\ge\gamma_{a_j}$, hence the left side of (F') is at most $\sum_{i\le j^*}w_{a_i}\le\gamma_{a_{j^*}}\le g_z(C)$. $\square$

**FP-$R$ [proven for every $R$].** Fictitious play between the penalty chooser and the placement chooser, with linear round weights. State: integers $w_a(z)$ (initially 0), demand weights $u_a(z)$ (initially 0), $W=0$. For $r=1,\dots,R$:

1. *Packing.* For each $z$: take the directions with $\gamma_a(z)>0$ in order of decreasing $u_a(z)$ (ties: smaller $\gamma_a(z)$ first, then index). Keep residuals $\rho(C)=g_z(C)$. For each direction in this order: if $\rho(C)\ge1$ for every class $C$ with $\sigma_a(C)=s_a(z)$, add $r$ to $w_a(z)$ and subtract 1 from those $\rho(C)$.
2. $W\leftarrow W+r$. Compute $L_a(o)$ for all $a,o$; let $o_a$ be a minimiser; evaluate $N_r$ by the boxed formula. Keep the smallest bound seen so far (compare the fractions $N_r/W_r$).
3. *Demand.* For each $a$ and each $z$ with $\gamma_a(z)>0$: add $4r$, $2r$ or $r$ to $u_a(z)$ if under $o_a$ the direction is active with sign $s_a(z)$ at $z$ with probability $1$, $\frac12$ or $\frac14$ (types $(i,j)$; $(i,*)$ or $(*,j)$; $(*,*)$), nothing otherwise.

*Validity.* The packing of one round, taken alone with $W=1$, satisfies (F') because residuals never become negative. After $r$ rounds $w$ is the sum of the round packings with weights $1,\dots,r$ and $W=\sum_{i\le r}i$, so (F') holds for $(w,W)$ by convexity. Theorem 1 applies to every round, hence to the minimum over rounds. $\square$ The reference implementation re-checks (F') for the final $(w,W)$ with the flag `-check`.

**Cost.** Per round: $K$ packings (each at most $|F|$ directions times the classes of one half) plus $2|F|$ transforms of size $K$ plus $|F|(k^2+k+1)$ placements. The gaps, classes and penalisable signs are computed once per node ($32K$). Early exit as soon as the prune rule fires is valid because every round gives a valid bound.

**LP [proven; reference].** The best penalty system minimises the bound of Theorem 1; this is a linear program (variables $c_a(z,s)$ and one $\theta_a\le\frac12-V_a(o)$ per direction). `exp_node_lp.py` solves it in floating point; it is used here only to measure how far FP is from the optimum. **[empirical]** FP approaches the LP value: on 28 sampled two-hyperplane nodes of the best known $d=5$ partitions the LP excess is 0 to 3.4 units (10.2 at the special nodes of Section 5), and FP-64 over all 930 such nodes has 90% quantile 3.7 and maximum 10.5; at $d=4$ the per-level medians of FP-64 and of the LP agree within 1 unit at six of seven levels and within 4 at the seventh (`logs_d4_nodes.txt`, 225 nodes). No convergence proof is claimed, and none is needed for validity.

## 3. Limits of the additive family

**Proposition 2 [proven] (root nodes).** At a root node every penalty system is identically zero, so Theorem 1 reduces to T.

*Proof.* All placed directions satisfy $a\cdot t_0=0$, so $P_z(x+t_0)=P_z(x)$; all free directions satisfy $a\cdot t_0=1$, so $\chi_a(x+t_0)=-\chi_a(x)$. If $x^*$ maximises $P_z$, so does $x^*+t_0$, and (F) at these two points gives $c_a(z,\chi_a(x^*))=0$ and $c_a(z,-\chi_a(x^*))=0$. $\square$

The same computation shows what additive penalties cannot see in general: two maximisers of $P_z$ with different sign vectors. If $x_1,x_2$ both have gap 0, direction $a$ is satisfied only at $x_1$ and $a'$ only at $x_2$, then with both active the true maximum is $P^*_z$ (deficit 2) but (F) forces both penalties to vanish (deficit 0).

**[computed]** Consequences seen in the data:
- Root nodes of the best known $d=5$ partitions: T, GR, FP coincide, 76 to 173 units above the value of the partition.
- $d=4$ two-frame nodes whose best completion is 4774 or lower: the LP optimum is 12 to 28 units above the truth (median per level; `logs_d4_nodes.txt`, 25 nodes per level). Nodes with best completion 4788 or 4781: LP excess 0 on every sampled node (50 nodes).
- Adding "virtual" empty blocks to model shared new blocks does not change the LP value (tested with 1 and 2 virtual blocks at $d=4$ and $d=5$, identical values): additive penalties cannot use a shared coin.

What would go beyond: penalties on pairs of directions (the placement maximisation then couples directions), or branching on the placement of one direction and applying Theorem 1 below. Not done here.

## 4. Measured tightness, $d=4$: two frames glued, truth known exactly

**How the truth is obtained [computed].** `d4truth.cpp` expands the 291 orbits of $d=4$ partitions with $H_4>4760$ under the full symmetry group (order 645,120), checks every orbit size against the list and that the orbits are disjoint (23,848,160 labelled partitions), and tabulates the restriction to the labels of two fixed frames ($a\le11$, 22 labels). Because the list is closed under the group and the group is transitive on pairs of frames, the true best completion of any two-frame node is the largest list value with that restriction, or at most 4760 if there is none. There are 6,954,128 two-frame nodes with a completion above 4760 (123,712 with truth 4788; 478,256 with 4781; 1,253,344 with 4774). This depends on the completeness of the list, which the literature and solvers agents verified independently.

**Nodes with known truth [computed]** (`logs_nodebound_d4.txt`; 300 random nodes per level; excess = bound − truth):

| true best completion | T median / max | GR median / max | FP-8 median / q90 / max | FP-32 median / q90 / max | FP-64 max |
|---|---|---|---|---|---|
| 4788 | 56 / 168 | 0 / 168 | 0 / 9.3 / 22.9 | 0 / 0.6 / 1.6 | 0.4 |
| 4781 | 42 / 91 | 0 / 91 | 0 / 2.0 / 15.9 | 0 / 0 / 1.1 | 0.3 |
| 4774 | 56 / 182 | 28 / 154 | 28 / 56 / 77 | 7.2 / 56 / 77 | 77 |
| 4770.5 | 73.5 / 150.5 | 49 / 136.5 | 29.9 / 51.5 / 80.5 | 28 / 42.9 / 80.5 | 80.5 |
| 4768.75 | 70 / 120.8 | 40.2 / 64.8 | 23.3 / 29.6 / 37.2 | 21 / 28 / 31.5 | 31.5 |
| 4767.875 | 61.2 / 105.9 | 28.9 / 63.9 | 15.9 / 21.6 / 32.3 | 14.9 / 21 / 24.5 | 24.5 |
| 4767 | 77 / 154 | 49 / 119 | 31.1 / 49.8 / 77 | 28.2 / 49 / 77 | 77 |
| 4765.25 | 66.5 / 117.2 | 31.5 / 61.2 | 17.9 / 26.3 / 41.6 | 17.5 / 24.5 / 28.1 | 28 |
| 4763.5 | 70 / 150.5 | 38.5 / 122.5 | 24.6 / 32.9 / 42 | 24.5 / 31.6 / 42 | 42 |

Validity: 0 violations (bound below truth) in 2,700 + 3,222 nodes with known truth; (F') re-checked exactly on all 8,700 nodes, 0 failures.

**Random gluings of two list frames [computed]** (6,000 gluings; 2,778 have no completion above 4760). Share of those 2,778 nodes with bound at most the threshold:

| bound | $\le4760$ | $\le4774$ | $\le4788$ | $\le4798$ |
|---|---|---|---|---|
| T | 0.137 | 0.196 | 0.270 | 0.299 |
| GR | 0.295 | 0.405 | 0.498 | 0.580 |
| FP-8 | 0.407 | 0.603 | 0.792 | 0.862 |
| FP-16 | 0.523 | 0.711 | 0.849 | 0.929 |
| FP-32 | 0.557 | 0.748 | 0.870 | 0.935 |
| FP-64 | 0.572 | 0.755 | 0.879 | 0.935 |

(4788 is the optimum; 4798 is the analogue of the planned $d=5$ threshold, 10 units above the best known value.) Time: median 0.29 ms, mean 0.45 ms per node for $R=64$ including T and GR, single thread.

## 5. Measured tightness, $d=5$

**Two-hyperplane nodes of the best known partitions [computed]** (`logs_nodebound_d5src.txt`; all 465 pairs $\{t_0,t_1\}$ of $P_5$ and of the 8-block partition of [Y]; both have $H_5=1401/3968=4745.32$; excess over that value, which is a lower bound for the truth and equals it if 4745.32 is the maximum):

| | T median | GR median / max | FP-8 median / max | FP-16 median / max | FP-32 median / max | FP-64 median / max | within 5 units (FP-32) |
|---|---|---|---|---|---|---|---|
| $P_5$ | 84.7 | 20.3 / 40.6 | 4.1 / 10.2 | 1.0 / 10.2 | 0.2 / 10.2 | 0.1 / 10.2 | 95% |
| [Y] 8 blocks | 86.4 | 39.0 / 169.4 | 12.9 / 27.5 | 4.7 / 14.7 | 2.4 / 11.3 | 1.9 / 10.5 | 91% |

The 10.2 on $P_5$ occurs at the 5% of nodes where two blocks of $P_5$ consist of free labels only; the LP optimum has the same excess there (Section 3). Time: 2.3 ms median for $R=64$, $k=8$. Root nodes: no gain over T (Proposition 2).

**Random gluings of two list partitions [computed]** (`logs_nodebound_d5glue.txt`, `logs_compare_caps.txt`). $T_0=\{a<16\}$ carries a random labelled partition of the $d=4$ list, $T_1=\{a:a_3=0\}$ a random list partition with the same restriction to the common frame; blocks not meeting the frame are matched at random or left separate. The truth is not known for these nodes; by the audited claim of [Y] it is at most 4760, and at most 4745.32 if the best known value is optimal.

For comparison the same nodes were bounded by the averages with *exact* caps: for each of the 29 incomplete hyperplanes the "best incomplete view" is the true best completion of a $d=4$ two-frame node (28 hyperplanes) or of a single frame (the hyperplane $T_{t_0+t_1}$), read from the table of Section 4 (cap 4760 if no list partition extends it); caps clamped at the smaller of the two glued values (search normalisation). A = average of the 31 values; RA = A minus $7.2258\,\omega$ with the oscillation bound of Section 6.

1500 gluings with both hyperplane values $\ge4774$ ($k\le10$; FP-32 median 0.54 ms, max 5.9 ms per node):

| bound | min | q25 | median | q75 | q90 | max | share $\le4745.33$ | $\le4750$ | $\le4755$ | $\le4760$ |
|---|---|---|---|---|---|---|---|---|---|---|
| T | 4697.9 | 4826.6 | 4830.0 | 4833.4 | 4891.0 | 4918.1 | 0.039 | | 0.039 | 0.039 |
| GR | 4589.5 | 4786.0 | 4796.1 | 4823.2 | 4831.7 | 4918.1 | 0.047 | | 0.057 | 0.080 |
| FP-8 | 4589.5 | 4752.6 | 4756.2 | 4760.0 | 4763.6 | 4803.5 | 0.105 | | 0.404 | 0.756 |
| FP-16 | 4589.5 | 4745.3 | 4747.6 | 4750.0 | 4754.3 | 4797.6 | 0.251 | | 0.906 | 0.937 |
| **FP-32** | 4589.5 | 4742.9 | 4745.5 | 4747.6 | 4752.7 | 4794.8 | 0.487 | 0.890 | **0.910** | 0.940 |
| A (exact caps) | 4763.4 | 4778.1 | 4779.0 | 4779.2 | 4779.6 | 4786.2 | 0 | 0 | 0 | 0 |
| RA (lemma $\omega$) | 4755.7 | 4768.1 | 4768.8 | 4769.3 | 4772.0 | 4779.0 | 0 | 0 | 0 | 0.039 |
| RA (table $\omega$) | 4755.7 | 4767.2 | 4768.0 | 4768.4 | 4771.7 | 4779.0 | 0 | 0 | 0 | 0.039 |
| min(FP-32, RA) | 4589.5 | 4742.9 | 4745.5 | 4747.6 | 4752.7 | 4766.3 | 0.487 | 0.890 | 0.910 | 0.940 |

At threshold 4755: 1365 nodes pruned by FP-32 only, 0 by RA, 135 by neither.

1500 gluings over all list levels ($k\le12$; FP-32 median 1.4 ms, mean 2.0 ms, max 33 ms per node):

| bound | median | q90 | max | share $\le4755$ | $\le4760$ |
|---|---|---|---|---|---|
| FP-32 | 4742.5 | 4769.6 | 4803.8 | 0.774 | 0.816 |
| RA (table $\omega$) | 4754.1 | 4763.4 | 4779.0 | 0.585 | 0.798 |
| min(FP-32, RA) | 4742.5 | 4755.9 | 4767.2 | 0.855 | 0.955 |

At threshold 4755: pruned by both 756, by FP only 405, by RA only 121, by neither 218. So the two bounds are complementary on low-level gluings and FP dominates on high-level ones.

Same comparison on the 930 two-hyperplane nodes of $P_5$ and [Y] (caps not clamped, since $t_0,t_1$ are arbitrary there): A median 4781.7, RA median 4771.5, min 4755.5; FP-64 median 4745.4, max 4755.8.

Caveat: the caps use the floor 4760 of the available list. With the floor-4740 list the caps of hyperplanes without a list completion above 4760 would drop by up to 20 each; on the high-level gluings 94% of the nodes have at most 3 such hyperplanes among the 29, so A drops by at most 2 units there.

Consistency check of the caps (`logs_check_capsbound.txt`) **[computed]**: on 104 two-hyperplane nodes of $P_5$ and [Y] (3,224 node-hyperplane pairs) every cap is at least the true hyperplane value of the partition, exact values agree, and every hyperplane whose true value exceeds 4760 is found in the table.

**Cross-check of the implementation [computed]** (`logs_check_nodebound.txt`): for 265 nodes ($d=4$ and $d=5$) the final penalties of `nodebound` were dumped, re-checked for (F) and the bound recomputed with exact fractions by the independent Python library; T and GR were recomputed as well. 0 mismatches.

## 6. The oscillation term of the refined hyperplane average

Refined average (`structure/notes-limits-and-solvers.md`, verified in `literature/verification-structure.md`):
$$H_d(P)\le\frac1{m-1}\sum_TH_{d-1}(P|_T)-\frac{\mathbb E_U[\min_T\mathrm{osc}_T(U)]}{2(m-1)(m-2)},\qquad \mathrm{osc}_T(U)=\max_xc^T_U(x)-\min_xc^T_U(x).$$
One unit of the expectation is worth $13440/(2\cdot31\cdot30)=7.2258$ units at $d=5$ and $32$ units at $d=4$.

$D(U)$ = set of directions with exactly one of $(a,0),(a,1)$ kept. On a hyperplane $T$, $c^T_U-\text{mean}=\frac12g$ with $g=\sum_{a\in D(U)\cap T}\pm\chi_a$, so $\mathrm{osc}_T(U)=\frac12(\max g-\min g)$.

**Definition.** For a set $S$ of non-zero directions of a hyperplane $T\cong\mathbb F_2^{d-1}$: $\mathrm{mosc}(S)=\min_{\varepsilon\in\{\pm1\}^S}\frac12\big(\max_x-\min_x\big)\sum_{a\in S}\varepsilon_a\chi_a(x)$. It is invariant under $GL(T)$. By definition $\mathrm{osc}_T(U)\ge\mathrm{mosc}(D(U)\cap T)$.

**Lemma 3 [proven]** (the literature agent's lemma). $\mathrm{mosc}(S)\ge\min(|S|,2)$, with $\mathrm{mosc}=1$ iff $|S|=1$.
*Proof.* $g$ is integer valued, all values have the parity of $s=|S|$, $\sum_xg(x)=0$ and the mean of $g^2$ is $s$ (Parseval). $s=0$: $g=0$. $s=1$: $g=\pm\chi_a$, range 2. $s\ge2$ even: $g\ne0$ has mean 0 and even values, so $\max\ge2$, $\min\le-2$. $s\ge3$ odd: values are odd; if all were $\pm1$ the mean square would be $1<s$; so some $|g(x)|\ge3$, and the opposite sign occurs because the mean is 0: range $\ge4$. $\square$

**Lemma 4 [proven].** $\mathrm{mosc}(S)\ge\lceil\sqrt{|S|}\,\rceil$.
*Proof.* Popoviciu: variance $\le(\max-\min)^2/4$; the variance of $g$ is $|S|$; $\mathrm{mosc}$ is an integer. $\square$ (Bhatia–Davis with the parity constraint gives the same numbers.)

**Exact table [computed]** (`mosc.cpp`, all $2^{15}$ subsets and all sign patterns at $d=5$; $2^7$ at $d=4$; `logs_mosc.txt`).

| $|S|$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mosc, $d=5$ hyperplane: smallest | 0 | 1 | 2 | 2 | 2 | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 4 |
| mosc, $d=5$ hyperplane: largest | 0 | 1 | 2 | 3 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 4 |
| $\varphi(s)$ = smallest mosc over $|S|\ge s$ | 0 | 1 | 2 | 2 | 2 | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| $\lceil\sqrt s\rceil$ | 0 | 1 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | 4 | 4 |

At $d=4$ (frames, 7 directions): smallest mosc by size $0,1,2,2,2,3,4,4$; so $\varphi_3(s)=0,1,2,2,2,3,4,4$. Sets of size 3 and 4 have mosc 2 exactly when they are $\{a,b,a+b\}$ or $\{a,b,c,a+b+c\}$ (35 and 105 sets at $d=5$), 3 or 4 otherwise.

**mosc is not monotone under inclusion [computed].** $S=\{1,2,4\}$ has mosc 3 and $S\cup\{7\}$ has mosc 2; there are 16,935 pairs $S\subset S\cup\{a\}$ with a strict decrease at $d=5$ (28 at $d=4$). A node bound must therefore not apply the table to the placed part of $D$ directly.

**Node bound.** At a node let $\Pi$ be the set of directions with both labels placed, $R_T=T\setminus\Pi$ the other directions of $T$, and for a keep pattern $z$ of the existing blocks $D_N(z)\subseteq\Pi$ the set of placed pairs with exactly one label kept. For a function $\mu\le\mathrm{mosc}$ on subsets of $T$ put
$$\ell^N_T(S)=\min_{E\subseteq R_T}\mu(S\cup E)\quad(S\subseteq T\cap\Pi),\qquad \omega_\mu(N)=\frac1K\sum_z\min_T\ \ell^N_T\big(D_N(z)\cap T\big).$$

**Proposition 5 [proven].** (a) For every completion of $N$, $\mathbb E_U[\min_T\mathrm{osc}_T(U)]\ge\omega_\mu(N)$. (b) If $N'$ is obtained from $N$ by placing more labels, $\omega_\mu(N')\ge\omega_\mu(N)$. (c) If $\mu$ is monotone under inclusion, $\ell^N_T=\mu$.

*Proof.* (a) The kept/not kept status of a placed label is the bit of its existing block, whatever is added to that block later. So for $U$ with pattern $z$ on the existing blocks, $D(U)\cap\Pi=D_N(z)$ and $D(U)\cap T=(D_N(z)\cap T)\cup E$ with $E=D(U)\cap R_T$. Hence $\mathrm{osc}_T(U)\ge\mathrm{mosc}(D(U)\cap T)\ge\mu((D_N(z)\cap T)\cup E)\ge\ell^N_T(D_N(z)\cap T)$. Take the minimum over $T$ and the expectation; $z$ is uniform. (b) $\Pi\subseteq\Pi'$ and $R'_T\subseteq R_T$. A pattern $z'$ of $N'$ restricts to a pattern $z$ of $N$ (uniform), and $D_{N'}(z')\cap T=(D_N(z)\cap T)\cup E_0$ with $E_0\subseteq(\Pi'\setminus\Pi)\cap T\subseteq R_T$. For $E'\subseteq R'_T$ the set $E_0\cup E'$ is a subset of $R_T$, so $\ell^{N'}_T(D_{N'}(z')\cap T)\ge\ell^N_T(D_N(z)\cap T)$. (c) is clear. $\square$

Half-placed directions belong to $R_T$, not to $\Pi$. For a hyperplane with $R_T=\varnothing$ the exact $\mathrm{osc}_T(U)$ may replace $\ell_T$ (it is at least mosc and no longer changes); on all node sets below this changed nothing.

Choices of $\mu$: $\min(|S|,2)$ (Lemma 3, monotone), $\lceil\sqrt{|S|}\rceil$ (monotone), $\varphi(|S|)$ (monotone, strongest function of the size alone), mosc itself with the envelope $\ell^N_T$ (strongest function of the set $D\cap T$).

**Measured [computed]** (`logs_omega_d5.txt`; means over the node set, in count units; multiply by 7.2258 for units of $H_5$):

| node set | lemma | $\lceil\sqrt{\ }\rceil$ | $\varphi$(size) | exact table with envelope | exact $\mathbb E\min$ osc of the placed part (not a bound; ceiling) |
|---|---|---|---|---|---|
| two-hyperplane nodes of $P_5$ (465) | 1.229 | 1.274 | 1.274 | 1.351 | 1.758 |
| two-hyperplane nodes of [Y] 8 blocks (465) | 1.349 | 1.385 | 1.390 | 1.500 | 1.713 |
| random gluings, both values $\ge4774$ (1500) | 1.317 | 1.335 | 1.335 | 1.408 | 1.595 |
| random gluings, all levels (1500) | 1.321 | 1.361 | 1.371 | 1.470 | 1.628 |
| root nodes of $P_5$ / [Y] (31 each) | 1.065 / 1.074 | 1.083 / 1.085 | 1.083 / 1.088 | 1.083 / 1.098 | 1.137 / 1.122 |
| complete $P_5$ / [Y] | 1.3125 / 1.531 | 1.594 / 1.711 | 1.594 / 1.750 | 1.594 / 2.094 | 2.4375 / 2.281 (true) |

So at two-hyperplane nodes the exact table adds $0.09$ to $0.15$ (0.7 to 1.1 units of $H_5$) over the lemma. No valid lower bound at the node can exceed the last column: the completion that puts both labels of every free direction into one new block has exactly that value. That leaves 1 to 3 more units for sign-aware versions. On 24 nodes the exact minimum over all states of the unplaced directions (sign aware, 81 or 6561 states per hyperplane and pattern) was 1.06 to 1.97 against 1.06 to 1.73 for the table. Near leaves the table matters more (complete [Y] partition: $2.09$ against $1.53$, i.e. 4 units).

**Implementation.** $D_N(z)$ is the XOR of the block masks $\beta_i$ ($\beta_i$ has bit $a$ set iff $a\in\Pi$ and block $i$ contains exactly one label of $a$), so it follows a Gray code with one XOR. Size-only versions need the 31 numbers $|D\cap T|$: split $D$ into two 16-bit halves, store for each half the vector of 31 partial counts, add the two vectors, map through $\varphi$ and take the minimum (three byte-vector operations). The set version needs the mask of $D\cap T$ in coordinates of $T$ (one lookup per hyperplane after the same split) and the table $\ell^N_T$, which depends on the node only through $R_T$: at a two-hyperplane node $R_T$ is one of three types (empty; an affine plane of 4 directions; the 8 free directions for $T_{t_0+t_1}$), so three tables of $2^{15}$ bytes per node type suffice after moving $R_T$ to a standard position. A node-independent alternative is the envelope over all supersets, $\mathrm{env}(S)=\min_{S'\supseteq S}\mathrm{mosc}(S')$ (second half of the table files): it is monotone, valid at every node, and differs from $\varphi(|S|)$ only for $|S|\in\{4,5\}$ (values 2 or 3, resp. 3 or 4), so the set lookup is then needed only for hyperplanes with count 4 or 5.

## 7. Cap for an incomplete hyperplane that is not a list member ($d=4$ instance of Theorem 1)

**Statement [proven].** Let $T$ be a hyperplane of the $d=5$ coefficient space that is not complete at the node, and let $N_T$ be the $d=4$ node obtained by restricting everything to the labels of $T$: its blocks are the non-empty traces of the node's blocks on the placed labels of $T$, its free directions are the unplaced directions of $T$ (at a pair root: the coset of a 2-space, 4 directions, 22 labels placed). For every completion $P$ of the $d=5$ node, $P|_T$ is a completion of $N_T$ (traces of blocks; a block of $P$ with no placed label of $T$ becomes a new block of $N_T$). Hence every bound of Section 2 evaluated on $N_T$ with $d=4$, $n=30$, is a valid cap:
$13440\,H_4(P|_T)\ \le\ 3360+\frac{13440\,N(N_T)}{120\,K_TW}=3360+\frac{112\,N(N_T)}{K_TW}.$
It can be combined with every other cap by taking the minimum, and it is monotone along the search if the minimum over the ancestors is kept.

This is exactly the situation measured in Section 4. On the 2,778 random two-frame nodes without a list completion above 4760 (`logs_nodebound_d4.txt`), with cap $=\min(\text{floor},\text{bound})$ **[computed]**:

| bound | share below 4760 | mean cap (floor 4760) | share below 4740 | mean cap (floor 4740) |
|---|---|---|---|---|
| T | 0.123 | 4755.9 | 0.094 | 4738.1 |
| GR | 0.257 | 4750.0 | 0.180 | 4734.4 |
| FP-8 | 0.389 | 4742.4 | 0.274 | 4728.8 |
| FP-16 | 0.505 | 4739.6 | 0.299 | 4727.3 |
| FP-32 | 0.537 | 4737.8 | 0.322 | 4726.5 |

So against the floor 4760 the cap of a non-member drops by 22 units on average with FP-32 (10 with GR), against a floor 4740 by 13.5 (5.6 with GR). Cost: $d=4$ nodes have 16 points and 8 sign classes; measured 0.29 ms median for $R=64$ including T and GR ($k\le11$), so roughly 0.05 ms for $R=8$. The same $d=4$ two-frame node occurs under many pair roots (its key is the restricted growth string of the 22 placed labels in coordinates of $T$), so the caps should be cached by that key.

Two limits, both from Section 4: (a) for a non-member whose best completion is far below the floor the additive bound is typically 15 to 30 units above the truth, so the cap is far from tight; (b) the hyperplane $T_{t_0+t_1}$, which contains the frame only (8 free directions in a coset of a 3-space inside $T$), is a *root* node of the $d=4$ instance, where Theorem 1 gives nothing (Proposition 2).
## 8. Recommendations

1. At two-hyperplane nodes run GR, then FP with early exit ($R\le16$ prunes most of what $R=32$ prunes; see the tables). Take the minimum with the refined average. Nodes that survive both need branching; Theorem 1 applies unchanged below (fewer free directions).
2. At root nodes use the averages only.
3. For the oscillation term use $\varphi(|D\cap T|)$ instead of $\min(|D\cap T|,2)$ everywhere (free, monotone), and the set table with the envelope where a unit matters. Never use mosc of a partial set without the envelope.
4. If the search can certify that only some placements of a free direction are compatible with the lists, restrict the maximum in Theorem 1 to them.
5. Replace the list floor by the $d=4$ cap of Section 7 for incomplete hyperplanes that are not list members, cached by the $d=4$ node key.

Open requests, not yet covered here: rules that restrict the second hyperplane given the root; non-additive (pair) penalties.

## 9. Files (in `structure/code-and-data.zip`)

- `nodebound.cpp`: reference implementation of T, GR, FP-$R$ in integers; input one node per line ($d$, block id of each label, $-1$ for unplaced); flags `-R<rounds>`, `-check` (exact re-check of (F')), `-dump` (final penalties).
- `nodelib.py`, `fplib.py`: independent exact Python library (Fractions). `check_nodebound.py`: cross-check.
- `exp_node_lp.py` (LP optimum, needs scipy), `exp_node_s12.py`, `exp_node_fp.py`, `exp_node_fpvar.py`, `exp_node_virt.py`, `exp_d4_nodes.py`: experiments behind Sections 2 and 3.
- `d4truth.cpp`: truth table of $d=4$ two-frame nodes, node samplers (`sample`, `junk`, `glue5`). `mknodes.py`, `node_stats.py`.
- `capsbound.cpp`, `compare_bounds.py`, `check_capsbound.py`: averages with exact caps.
- `mosc.cpp` (tables `mosc3.bin`, `mosc4.bin`: mosc then its superset envelope, one byte per subset, bit $a-1$ for direction $a$), `omega.cpp`.
- Logs: `logs_nodebound_d4.txt`, `logs_nodebound_d5src.txt`, `logs_nodebound_d5glue.txt`, `logs_compare_caps.txt`, `logs_check_nodebound.txt`, `logs_mosc.txt`, `logs_omega_d5.txt`, `logs_node_lp.txt`, `logs_d4_nodes.txt`, `logs_d4truth_build.txt`.

Reproduction (about 2 minutes on 4 cores): `g++ -O2 -fopenmp -o d4truth d4truth.cpp; ./d4truth build inputs/orb_S104.txt big/d4_table.bin; ./d4truth sample big/d4_table.bin 300 31 > s.txt; python3 mknodes.py d4 s.txt > s.nodes; g++ -O2 -o nodebound nodebound.cpp; ./nodebound -check -R64 < s.nodes > s.out; python3 node_stats.py d4src s.out`.
