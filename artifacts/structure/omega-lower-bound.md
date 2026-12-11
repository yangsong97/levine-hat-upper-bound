# A lower bound for $\omega_5$ on top-blind partitions

Author: structure agent. Version 1 (2026-11-12). Status labels: **[proven]**, **[computed]** (exact integer arithmetic), **[conjectured]**. Program and logs: `structure/omega-lower-bound.zip`.

Purpose. The oscillation route below 4725 uses $K_6(P)=13440H_6(P)-\frac{103}{186}\omega_6(P)\le4725-\frac{103}{186}\,\omega_5(P|_T)$ for a hyperplane $T$ with $K_5(P|_T)>f$. For recorded partitions $\omega_5$ is evaluated exactly. A blind-closure run does not list the top-blind partitions, so for them a theorem is needed. This file gives it.

## 0. Summary

- **Theorem O [proven].** For a level-5 partition $Q$ that is 2-blind with a top for a plane, $H_5(Q)$ and $\omega_5(Q)$ are explicit functions of two partitions $P$, $R$ of the 14 sub-labels (a level-3 instance): $\ \omega_5(Q)=\mathbb E(P)-\frac14\mathbb E(R)+\frac14\omega_3(R)$, $\ 13440H_5(Q)=\frac{144480+840\,\mathbb E(R)}{31}$.
- **Proposition O2 [computed, exhaustive].** Over all pair-free top-blind partitions of level 5 (27,329 orbits of pair-free level-3 partitions, 1,456,597 configurations) the pairs $(K_5,\omega_5)$ take 1,940 values; the smallest $\omega_5$ above each threshold is in the table of Section 3.
- **Corollary O3 [proven, given O2].** Every pair-free top-blind $Q$ of level 5 with $K_5(Q)>\frac{4673313}{992}=4711.0010$ has $\omega_5(Q)\ge\frac{29}{16}=1.8125$. If $K_5(Q)>\frac{4686471}{992}=4724.2651$, then $\omega_5(Q)\ge\frac{121}{64}=1.890625$. Without any condition on $K_5$: $\omega_5(Q)\ge\frac{27}{16}$. All three are attained.
- **Statement ($\Omega$2), the form used by Corollary S8 of `reductions/d6-shallow-addenda.md`, Section 4.13 [proven, given O2].** *For every pair-free top-blind partition $Q$ of level 5 with $K_5(Q)>4724$: $\ \omega_5(Q)\ge\frac{29}{16}$.* The needed constant is $\frac{23069}{17304}=1.33316$; $\frac{29}{16}=1.8125$. The constant $\frac{29}{16}$ is the true minimum for this floor: it is attained by pair-free top-blind partitions with $K_5=\frac{4686471}{992}=4724.2651$. The statement holds with every floor $f\ge\frac{4673313}{992}=4711.0010$ in place of 4724. With no condition on $K_5$ at all the true minimum over the pair-free top-blind partitions is $\frac{27}{16}=1.6875$, still above $\frac{23069}{17304}$.
- **Correction of an earlier statement of mine** (`structure/plateau-exact.md`, Section 4): the minimum of $\omega_5$ on B\* is not $\frac74$. It is $\frac74$ on the first level only; on the fourth level of B\* there are 10 orbits with $K_5=\frac{4687035}{992}=4724.8337$ and $\omega_5=\frac{25}{16}$ **[computed]**. The conjectured value $\frac{31}{16}$ for top-blind partitions was also wrong below $K_5=4727.4745$ (table of Section 3). Consequences in Section 5.

## 1. Statement

Level 5: points $x\in\mathbb F_2^5$, labels $(a,b)$, $a\ne0$; the label covers $x$ iff $a\cdot x+b=1$. For a kept set $U$: $f_U(a)=\mathbf 1[(a,1)\in U]-\mathbf 1[(a,0)\in U]$, $\hat f_U(x)=\sum_af_U(a)(-1)^{a\cdot x}$, $13440H_5=3360+\frac{3360}{31}\mathbb E_U\max_x\hat f_U$. For $g\ne0$: $T_g=\{a\ne0:a\cdot g=0\}$, $g^U_T(x)=\sum_{a\in T}f_U(a)(-1)^{a\cdot x}$, $\mathrm{osc}_T(U)=\frac12(\max_xg^U_T-\min_xg^U_T)$, $\omega_5(Q)=\mathbb E_U\min_g\mathrm{osc}_{T_g}(U)$, $K_5=13440H_5-\frac{141}{62}\omega_5$ (as in `reductions/proof-overview.md`).

Plane $\pi=p+\langle u,v\rangle$. A direction $a$ with $\tau(a)=(a\cdot u,a\cdot v)\ne(0,0)$ is a class direction of type $\tau(a)$ (three types, 8 directions each); its label $(a,b)$ has the class $(\tau(a),a\cdot p+b)$. A top is a map $t$ from the six classes to $\{0,1,2\}$ with two classes of different types on each value. $Q$ is 2-blind with the top $t$ for $\pi$ if there are three different blocks $X_0,X_1,X_2$ such that every class label lies in $X_{t(\text{class})}$.

Sub-labels: the 14 labels with $a\in N=\{a\ne0:a\cdot u=a\cdot v=0\}$. They form an instance of level 3 on $\mathbb F_2^5/\langle u,v\rangle$ (the label $(a,b)$ covers the coset of $x$ iff $a\cdot x+b=1$). Two partitions of the sub-labels:
- $P$: the trace of $Q$ (blocks = non-empty intersections of the blocks of $Q$ with the sub-labels);
- $R$: $P$ with the at most three blocks that come from $X_0,X_1,X_2$ merged into one block.

For a partition $S$ of the 14 labels of level 3: $\mathbb E(S)=\mathbb E_U\max_z\hat f_U(z)=28\,(H_3(S)-\frac14)$, and $\omega_3(S)=\mathbb E_U\min_{T'}\mathrm{osc}_{T'}(U)$, the minimum over the 7 hyperplanes of level 3 (3 directions each).

**Theorem O [proven].** Let $Q$ be 2-blind with a top for $\pi$ (pair-free or not). Then
$$\text{(a)}\quad\mathbb E_U\max_x\hat f_U=12+\tfrac14\mathbb E(R),\qquad 13440\,H_5(Q)=\frac{144480+840\,\mathbb E(R)}{31}=\frac{138600+23520\,H_3(R)}{31};$$
$$\text{(b)}\quad\omega_5(Q)=\mathbb E(P)-\tfrac14\mathbb E(R)+\tfrac14\,\omega_3(R).$$
Part (a) is the known value formula of family A (`structure/predictions-d5.md`, Section 1, with $s=896H_3(R)$); part (b) is new.

## 2. Proof

*(1) The top.* Both classes of a type cannot share a block, and a block cannot contain the classes of one type only, so every block contains classes of exactly two types and every type occurs in exactly two blocks, with its two classes in different blocks. Let $z\in\{0,1\}^3$ be the keep pattern of $X_0,X_1,X_2$ and $\sigma_\tau=z_{t(\tau,1)}-z_{t(\tau,0)}\in\{-1,0,1\}$. If $z$ is constant, all $\sigma_\tau=0$. If not, one block $X_i$ has a keep bit different from the two others, and $\sigma_\tau\ne0$ exactly for the two types that occur in $X_i$ (the active types); the third type is inactive.

*(2) Class directions.* For a class direction $a$ of type $\tau$ the label $(a,b)$ lies in $X_{t(\tau,a\cdot p+b)}$, hence $f_U(a)=z_{t(\tau,a\cdot p+1)}-z_{t(\tau,a\cdot p)}=(-1)^{a\cdot p}\sigma_\tau$.

*(3) Character sums.* For a subspace $W\supseteq\langle u,v\rangle$ let $A_W=\{a:a\cdot w=0\ \forall w\in W\}$. Then $\sum_{n\in A_W}(-1)^{(a_0+n)\cdot y}=|A_W|\,(-1)^{a_0\cdot y}\,[y\in W]$. The class directions of type $\tau$ are a coset of $A_{\langle u,v\rangle}$ (8 elements). Put $\chi_\tau(su+tv)=(-1)^{s\tau_1+t\tau_2}$. Then
$$\hat f_U(x)=C_U(x)+R_U(x),\quad C_U(x)=8\,[x\in\pi]\sum_\tau\sigma_\tau\chi_\tau(x+p),\quad R_U(x)=\sum_{a\in N}f_U(a)(-1)^{a\cdot x}.$$
$R_U$ depends only on the coset of $x$ modulo $\langle u,v\rangle$ (it is the function $\hat f$ of the kept sub-labels in the level-3 instance), and $|R_U|\le7$. If $z$ is not constant, the two active types are different non-zero functionals on $\langle u,v\rangle$, so $(\chi_\tau,\chi_{\tau'})$ takes each of the four sign pairs once: $C_U$ takes the values $16,0,0,-16$ on the four points of $\pi$, and $0$ elsewhere.

*(4) Part (a).* If $z$ is not constant, $\max_x\hat f_U=16+R_U(\pi)$, because all other values are at most $7<9\le16+R_U(\pi)$. If $z$ is constant, $\hat f_U=R_U$. Every sub-label lies in $U$ together with the event "$z$ not constant" with probability $\frac38$ (in a block other than the $X_i$: $\frac12\cdot\frac34$; in $X_i$: three of the six non-constant patterns have $z_i=1$), and $R_U(\pi)=\sum_{a\in N}(-1)^{a\cdot p}f_U(a)$, so $\mathbb E[\mathbf 1_{z\text{ not const}}R_U(\pi)]=0$. Given that $z$ is constant, $X_0\cup X_1\cup X_2$ is kept or dropped as a whole with probability $\frac12$ each and the other blocks independently: the kept sub-labels have the law of a kept set of $R$. Hence $\mathbb E\max\hat f_U=\frac34\cdot16+\frac14\mathbb E(R)$.

*(5) The hyperplanes when $z$ is not constant.*
- $g\notin\langle u,v\rangle$: the class directions of type $\tau$ in $T_g$ are a coset of $A_{\langle u,v,g\rangle}$ (4 elements), so by (3) their contribution to $g^U_T$ is $4\,[x+p\in\langle u,v,g\rangle]\,\sigma_\tau\chi_\tau$, and the class part of $g^U_T$ takes the values $8,0,0,-8$ on $\pi$. The rest, $\sum_{a\in N,a\cdot g=0}f_U(a)(-1)^{a\cdot x}$, is constant on $p+\langle u,v,g\rangle\supseteq\pi$. So $\max g^U_T-\min g^U_T\ge16$ and $\mathrm{osc}_{T_g}(U)\ge8$.
- $g\in\langle u,v\rangle\setminus0$: $T_g$ contains $N$ and the class directions of exactly one type $\tau_g$ (the one with $\tau_g\cdot g=0$); the three $g$ correspond to the three types. $g^U_T(x)=8\,[x\in\pi]\,\sigma_{\tau_g}\chi_{\tau_g}(x+p)+R_U(x)$. If $\tau_g$ is active, the values $\pm8+R_U(\pi)$ both occur on $\pi$: $\mathrm{osc}\ge8$. If $\tau_g$ is the inactive type, $g^U_T=R_U$ and $\mathrm{osc}_{T_g}(U)=\mathrm{osc}(R_U):=\frac12(\max R_U-\min R_U)\le7$.

So $\min_g\mathrm{osc}_{T_g}(U)=\mathrm{osc}(R_U)$.

*(6) The hyperplanes when $z$ is constant.* All class directions have $f_U=0$. For $g\in\langle u,v\rangle\setminus0$: $g^U_T=R_U$. For $g\notin\langle u,v\rangle$: $g^U_T=\sum_{a\in N\cap T_g}f_U(a)(-1)^{a\cdot x}$, which is the function $g^U_{T'}$ of the level-3 instance for its hyperplane $T'=N\cap T_g$; every hyperplane $T'$ of level 3 occurs ($T'=A_W\setminus0$ for a 3-dimensional $W\supset\langle u,v\rangle$; take $g\in W\setminus\langle u,v\rangle$). Since $g^U_{T'}(x)=\frac12(R_U(x)+R_U(x+g))$, $\mathrm{osc}_{T'}\le\mathrm{osc}(R_U)$. So $\min_g\mathrm{osc}_{T_g}(U)=\min_{T'}\mathrm{osc}_{T'}(U)$.

*(7) Part (b).* By (5), (6): $\omega_5(Q)=\mathbb E[\mathbf 1_{z\text{ not const}}\,\mathrm{osc}(R_U)]+\mathbb E[\mathbf 1_{z\text{ const}}\min_{T'}\mathrm{osc}_{T'}(U)]$. The second term is $\frac14\omega_3(R)$ by the law stated in (4). For the first: the kept sub-labels of a kept set of $Q$ have the law of a kept set of $P$, so $\mathbb E[\mathrm{osc}(R_U)]=\frac12(\mathbb E\max-\mathbb E\min)$ over kept sets of $P$, which is $\mathbb E(P)$ (the complement of a kept set has the same law and the function $-\hat f$). In the same way $\mathbb E[\mathbf 1_{z\text{ const}}\,\mathrm{osc}(R_U)]=\frac14\mathbb E(R)$. The difference is the first term: $\mathbb E(P)-\frac14\mathbb E(R)$. $\square$

Remark. $\mathbb E$ is not monotone under refinement, so $\mathbb E(P)<\mathbb E(R)$ is possible; this is where small values of $\omega_5$ come from.

## 3. The finite enumeration

**The finite problem.** A *configuration* is a pair $(P,S)$: $P$ a pair-free partition of the 14 labels of level 3, $S$ a set of 0, 2 or 3 blocks of $P$; $R=P/S$ is $P$ with the blocks of $S$ merged ($R=P$ if $S=\varnothing$). Every pair-free top-blind $Q$ gives a configuration ($S$ = the blocks of $P$ that come from $X_0,X_1,X_2$; a single such block gives the same $R$ as none). Conversely every configuration comes from a pair-free top-blind $Q$ (put the blocks of $S$ into different top blocks). By Theorem O, $H_5(Q)$, $\omega_5(Q)$, $K_5(Q)$ depend only on the configuration, and they are invariant under the group $G_3$ of level 3 (order 2688: affine maps and the exchange $b\mapsto b+1$) acting on $(P,S)$.

**Proposition O2 [computed, exact, exhaustive]** (`omres.cpp`, mode `enum`). There are 65,766,991 pair-free partitions of the 14 labels, in 27,329 orbits under $G_3$. Over the 27,329 canonical $P$ and all $S$ there are 1,456,597 configurations; they give 1,940 different pairs $(13440H_5,\omega_5)$ (`pairs.txt`). The largest $K_5$ is $M=\frac{2351283}{496}$ ($\omega_5=\frac{17}{8}$). With $w(t)=\min\{\omega_5(Q):Q$ pair-free, top-blind, $K_5(Q)>t\}$:

| range of $t$ | $w(t)$ | attained at $K_5$ | $13440H_5$ there |
|---|---|---|---|
| $\frac{18803685}{3968}\le t<M$ | $\frac{17}{8}$ | $\frac{2351283}{496}=4740.4899$ | 4745.3226 |
| $\frac{146859}{31}\le t<\frac{18803685}{3968}$ | $\frac{135}{64}$ | $\frac{18803685}{3968}=4738.8319$ | 4743.6290 |
| $\frac{4692909}{992}\le t<\frac{146859}{31}$ | $2$ | $\frac{146859}{31}=4737.3871$ | 4741.9355 |
| $\frac{18758619}{3968}\le t<\frac{4692909}{992}$ | $\frac{31}{16}$ | $\frac{4692909}{992}=4730.7550$ | 4735.1613 |
| $\frac{4686471}{992}\le t<\frac{18758619}{3968}$ | $\frac{121}{64}$ | $\frac{18758619}{3968}=4727.4745$ | 4731.7742 |
| $\frac{4673313}{992}\le t<\frac{4686471}{992}$ | $\frac{29}{16}$ | $\frac{4686471}{992}=4724.2651$ | 4728.3871 |
| $t<\frac{4673313}{992}$ | $\frac{27}{16}$ | $\frac{4673313}{992}=4711.0010$ | 4714.8387 |

Examples (block ids of the sub-labels in the order $2(a-1)+b$, $a=1,\dots,7$; merged blocks in brackets): $\frac{29}{16}$: `0,1,0,2,1,2,0,3,2,4,4,1,0,4` with $S=\{1,2,3\}$; $\frac{121}{64}$: `0,1,0,2,1,2,0,3,3,1,2,3,4,5` with $S=\{0,5\}$; $\frac{27}{16}$: `0,1,0,1,0,1,0,2,0,2,0,2,2,0`, $S=\varnothing$.

All pairs with $K_5>4724$ and $\omega_5<2$: $(4730.7550,\frac{31}{16})$, $(4730.6840,\frac{63}{32})$, $(4727.4745,\frac{121}{64})$, $(4727.2969,\frac{63}{32})$, $(4725.5678,\frac{127}{64})$, $(4724.2651,\frac{29}{16})$, $(4724.1230,\frac{15}{8})$, $(4724.0519,\frac{61}{32})$, $(4724.0164,\frac{123}{64})$.

**Corollary O3 [proven, given O2].** For every pair-free level-5 partition $Q$ that is top-blind (2-blind with a top for at least one plane):
$$K_5(Q)>\tfrac{4673313}{992}\ \Rightarrow\ \omega_5(Q)\ge\tfrac{29}{16};\qquad K_5(Q)>\tfrac{4686471}{992}\ \Rightarrow\ \omega_5(Q)\ge\tfrac{121}{64};\qquad\text{always }\ \omega_5(Q)\ge\tfrac{27}{16}.$$

**Minimum of $\omega_5$ per value level [computed]** (used for kind D in `structure/after-4725.md`): for the residual levels $s=896H_3(R)=324,322,321,320,319,318$ the minimum of $\omega_5$ over the pair-free top-blind partitions is $\frac{17}{8},\frac{135}{64},\frac{281}{128},2,\frac{273}{128},\frac{67}{32}$; for every level with $315\le s<318$ it is at least 2 (`logs_frontier.txt`).

## 4. Checks [computed]

1. *Completeness of the enumeration.* The sum of the orbit sizes $2688/|\mathrm{Stab}|$ over the 27,329 canonical partitions is 65,766,991. This equals the direct count of pair-free partitions (mode `count`, no symmetry) and the inclusion-exclusion value $\sum_j(-1)^j\binom7jB_{14-j}$ ($B$ = Bell numbers). The canonical form is the lexicographically smallest restricted-growth string among the 2688 images; a prefix is cut only when some image has a smaller determined prefix.
2. *Invariance.* $\mathbb E(P)$ and $\omega_3(P)$ of 200 images under random group elements equal those of the originals.
3. *Theorem O against the definition, line by line.* For all 7,311,732 + 2,130,372 = 9,442,104 orbit representatives of family A that I had evaluated earlier from the definition at level 5 (`komega.cpp`: all kept sets, 32 points, 31 hyperplanes; 40 value levels, pair-free or not), mode `check` recomputes $H_5$ and $\omega_5$ from the sub-labels by Theorem O: **0 differences** in $H_5$, **0 differences** in $\omega_5$.
4. *Every value of the table against the definition.* For each of the 1,940 value pairs, the example configuration is turned into a level-5 partition and evaluated from the definition with `komega`: 1,940 of 1,940 agree in $H_5$ and $\omega_5$, all pair-free (`verify_examples.py`). This covers the levels below the 40 of check 3, in particular the rows $\frac{121}{64}$, $\frac{29}{16}$, $\frac{27}{16}$.
5. *Consistency.* The largest $K_5$ of the enumeration is $M=\frac{2351283}{496}$; the minima and maxima of $\omega_5$ per level agree with the earlier family-A tables on all levels they share (`logs_frontier.txt` against `logs_famA_final4.txt` of `predictions-list-mode.zip`).

Not checked by a second agent. The program evaluates all $2^k$ kept sets of a partition with $k\le14$ blocks; all numbers are integers (sums over kept sets, scaled by powers of 2).

## 5. Use in the oscillation route, and the other kinds

**Statement [proven, given its inputs].** Let $f<M$, $\tau\ge\frac{M+62f}{63}$, and assume the inputs of the bound at 4725 for the floor $f$: (CERT$'_f$), (MAX), every recorded partition top-blind, in B\* or of kind D, and the class-node trees at 4725. Assume further that every pair-free level-5 $Q$ with $K_5(Q)>\tau$ that is top-blind or recorded has $\omega_5(Q)\ge w$. Then $K_6(P)\le\max(\tau,\,4725-\frac{103}{186}w)$ for every pair-free level-6 $P$.
*Proof.* Let $K_6(P)>\tau$. By Lemma 1(b) of `d6-light.md`, $\sum_TK_5(P|_T)\ge63K_6(P)>63\tau$, so some $T_1$ has $K_5(P|_{T_1})>\tau$, and since $K_5\le M$, some $T_2\ne T_1$ has $K_5(P|_{T_2})>\frac{63\tau-M}{62}\ge f$. Both restrictions are top-blind or equivalent to a recorded partition, so $13440H_6(P)\le4725$ by the statements behind the bound at 4725. By Theorem 1 of `d6-feasibility.md`, $\omega_6(P)\ge\omega_5(P|_{T_1})\ge w$. Hence $K_6(P)\le4725-\frac{103}{186}w$. $\square$
Only the member with $K_5>\tau$ needs the bound on $\omega_5$; requiring it for all $Q$ with $K_5>f$ is a little stronger and also suffices.

**What the three kinds give [computed].**

| kind | smallest $\omega_5$ known | where |
|---|---|---|
| top-blind, $K_5>4711.0010$ | $\frac{29}{16}$ (proven lower bound, attained) | $K_5=4724.2651$ |
| B\*, level 1 ($13440H_5=\frac{146790}{31}$) | $\frac74$ | $K_5=\frac{1173333}{248}=4731.1815$ |
| B\*, level 2 ($\frac{293475}{62}$) | $\frac{115}{64}$ | $K_5=4729.3813$ |
| B\*, level 3 ($\frac{146685}{31}$) | $\frac{55}{32}$ | $K_5=\frac{9380085}{1984}=4727.8654$ |
| B\*, level 4 ($\frac{146580}{31}$) | $\frac{25}{16}$ | $K_5=\frac{4687035}{992}=4724.8337$ (10 orbits) |
| kind D, $K_5>\frac{18899}{4}$ | $\frac{143}{64}$ | $K_5=4724.9992$ |

So with what is known today the smallest $\omega_5$ above 4724 is $\frac{25}{16}=1.5625$ (B\*), not $\frac74$. It is above the 1.334 needed for a run at $f=4724$ (bound $\frac{M+62\cdot4724}{63}=4724.2617$). The limit of the route becomes $4725-\frac{103}{186}\cdot\frac{25}{16}=\frac{14059025}{2976}=4724.1347$ ($0.351498$), reached for $f\le\frac{290536959}{61504}=4723.8710$, instead of the 4724.031 I stated before. This holds if no recorded partition above the bound has a smaller $\omega_5$; the run decides that, since $\omega_5$ of every recorded partition is evaluated exactly. If the partitions with a B\* member were treated separately (their class nodes closed below 4725), the top-blind value $\frac{29}{16}$ would give $\frac{14058613}{2976}=4723.9963$ **[not done; I do not know the true maximum of $H_6$ on those nodes]**.

## 6. Files (`structure/omega-lower-bound.zip`)

`omres.cpp` (sha256 88d0b2f0…fbee3c1f; `g++ -O2 -fopenmp`; modes `count`, `enum OUT`, `check REPS VALS`; the enumeration takes about 1 s), `frontier.py` (table of Section 3 from `pairs.txt`, exact fractions), `verify_examples.py` with `komega.cpp` (check 4), `pairs.txt` (1,940 lines: $2^{14}\mathbb E(R)$, $2^{18}\omega_5$, number of configurations, merge mask, example $P$; sha256 043da887…6dd89ece), logs `logs_enum.txt`, `logs_frontier.txt`, `logs_check_familyA.txt`, `logs_verify_examples.txt`. The family-A representatives of check 3 are not in the zip (1.2 GB); they are regenerated by `predict.cpp` of `structure/predictions-list-mode.zip`.
