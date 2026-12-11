# The affine hint games $H_d$: closed form of the conjectured optimum, the construction for every $d$, and the blind-partition formula

Author: structure agent. Version 2 (2026-11-13, 00:00 UTC); version 1 is the text that stood here from 2026-11-11, 23:55 UTC, until this change (sha256 abfd76a3fdf84e754b1cffc94521415e481f32c072b3071044af3105bc7b32c0). Version 2 changes wording only: the paragraph "Attribution" after the proof of Proposition 7 (Section 6) is rewritten, because it called "best values in the literature" and "new here" what is already in S. Wagon's notes of 2014, which the literature agent found on 2026-11-12. What is claimed as new is now only what that paragraph lists. No statement, proof, number, script or data file is changed. Everything here is labelled **[proven]** (complete proof in this file), **[computed]** (exact integer/rational arithmetic, script named) or **[conjecture]**; statements about the literature name their source. Code, data and logs: `structure/code-and-data.zip` (file list in Section 9).

## 0. Results

| # | Statement | Status |
|---|---|---|
| 1 | Extended game: with the two constant labels added, $2m\,\mathrm{ext}_d(P)=n\,H_d(P^\circ)+\tfrac12$. So $\max H_d=(2m\,\mathrm{ext}_d-\tfrac12)/(2m-2)$. | proven (Lemma 1) |
| 2 | The whole pattern of known values is the single formula $\mathrm{ext}_d=\lfloor 7\cdot4^d/5\rfloor/4^{d+1}$, i.e. $4^{d+1}\mathrm{ext}_d=\lfloor(7\cdot4^{d+1}-8)/20\rfloor=1,5,22,89,358,1433,5734,\dots$ | exact for $d\le4$ (given the verified $\max H_3,\max H_4$); conjecture for $d\ge5$ |
| 3 | **Blind-partition formula.** If $P$ (level $j+d$) is $j$-blind with class partition $Q$ and sub-partition $P'$: $\mathrm{ext}_{j+d}(P)=\mathrm{ext}_j(Q)+\dfrac{\pi_Q}{2^j}\big(\mathrm{ext}_d(P')-\tfrac14\big)$ | proven (Theorem 3); checked exactly on 344 random cases |
| 4 | **Maximum over 2-blind partitions** of level $d+2$ equals $\dfrac{21}{64}+\dfrac{\mathrm{ext}_d}{16}$ for every $d\ge0$; maximisers are exactly "triple top + optimal level-$d$ sub-partition (one sub-block may be spread over the top blocks)". | proven (Theorem 4; uses a table of 203 cases, computed) |
| 5 | **Construction for every $d$.** Explicit $P_d$ with $H_d(P_d)=\frac7{20}+\frac1{10\cdot2^d}$ ($d$ even) and $\frac7{20}+\frac1{10m}-\frac1{10mn}$ ($d$ odd). Hence $\max H_d\ge$ these values for all $d$. | proven (Theorem 5); recomputed exactly for $d\le8$ |
| 6 | Sandwich: $\mathrm{ext}_d\uparrow L$, $\max H_d\downarrow L$, $\max H_d-\mathrm{ext}_d=(\mathrm{ext}_d-\frac14)/(m-1)$, $V_2\le L$, $L\ge\frac7{20}$. | proven (Prop. 6) |
| 7 | Finite games: $V_2^{(h+2)}\ge\frac{21}{64}+\frac1{16}V_2^{(h)}$, so $4^hV_2^{(h)}\ge\lfloor(7\cdot4^h-8)/20\rfloor$ for all $h$. | proven (Prop. 7); strategies for $h\le8$ in `data/`, recounted |
| 8 | $V_2^{(h)}\le V^{(h,\infty)}\le\mathrm{ext}_{h-1}$; hence $V_2^{(4)}=89/256$ and $V_2^{(5)}=358/1024$ exactly. | proven given $\max H_3=81/224$, $\max H_4=57/160$ (Prop. 8) |
| 9 | Classification: $d=2$: 8 optima (the tops). $d=3$: 3920 optima $=784$ blind (2 orbits) $+3136$ non-blind (3 orbits). $d=4$: all 250,880 optima (11 orbits) are 2-blind lifts; exact count formula $140\cdot8\cdot8\cdot28$. Best known $d=5,6$ partitions are lifts. | computed (Section 8) |

The conjecture "$\max H_d$ follows the pattern for all $d$" is **equivalent** to: for every $d\ge2$ some optimal partition is 2-blind (Section 5.3). It implies $V_2=7/20$.

---

## 1. Notation and the extended game

$d\ge0$, $m=2^d$, $n=2m-2$. Labels $\Lambda_d=\mathbb F_2^d\times\mathbb F_2$; the label $(a,b)$ is the affine function $\ell_{a,b}(x)=a\cdot x+b$ on the points $x\in\mathbb F_2^d$ and *covers* $x$ iff $\ell_{a,b}(x)=1$. $\Lambda_d^\circ=\{(a,b):a\ne0\}$ (non-constant labels, the columns of the affine hint matrix). For a partition $P$ of a set of labels, each block is kept independently with probability $\frac12$, $U$ is the union of the kept blocks and $c_U(x)=\#\{\ell\in U:\ell(x)=1\}$.

- $H_d(P)=\frac1n\,\mathbb E\max_xc_U(x)$ for a partition $P$ of $\Lambda_d^\circ$ (the objective of the workstream).
- $\mathrm{ext}_d(P)=\frac1{2m}\,\mathbb E\max_xc_U(x)$ for a partition $P$ of $\Lambda_d$ (**extended game**), $\mathrm{ext}_d=\max_P\mathrm{ext}_d(P)$.

**Lemma 1 [proven].** Let $P$ be a partition of $\Lambda_d$ and $P^\circ$ its restriction to $\Lambda_d^\circ$ (empty blocks deleted). Then $2m\,\mathrm{ext}_d(P)=n\,H_d(P^\circ)+\frac12$ (for $d=0$: $2\,\mathrm{ext}_0(P)=\frac12$). Consequently
$$\mathrm{ext}_d=\frac{n\max H_d+\frac12}{2m},\qquad \max H_d=\frac{2m\,\mathrm{ext}_d-\frac12}{2m-2},\qquad \max H_d-\mathrm{ext}_d=\frac{\mathrm{ext}_d-\frac14}{m-1}.$$

*Proof.* The label $(0,0)$ covers no point and $(0,1)$ covers every point, so $c_U(x)=c_{U^\circ}(x)+\mathbf 1[(0,1)\in U]$ for all $x$, where $U^\circ=U\cap\Lambda_d^\circ$; hence $\max_xc_U=\max_xc_{U^\circ}+\mathbf 1[(0,1)\in U]$. The indicator has mean $\frac12$. $U^\circ$ is the union of the kept blocks of $P^\circ$, and distinct blocks of $P^\circ$ come from distinct blocks of $P$, so they are kept independently with probability $\frac12$. $\square$

In particular the placement of the two constant labels never matters, and I write $\mathrm{ext}_d(Q)$ also for a partition $Q$ of $\Lambda_d^\circ$ (meaning $(nH_d(Q)+\frac12)/2m$).

**Meaning.** The values $(\ell(0),\ell(e_1),\dots,\ell(e_d))$ of a uniform label are $d+1$ i.i.d. fair bits. So the extended game is: *B looks at $d+1$ hats of A; A (who sees B's whole stack) may name one of these hats or a "virtual" hat equal to the XOR of an odd number of them* (the value of $\ell$ at another point).

**Closed form of the pattern.** With $\mathrm{ext}_d=\lfloor7\cdot4^d/5\rfloor/4^{d+1}$, i.e. $\frac7{20}-\frac1{10\cdot4^d}$ for even $d$ and $\frac7{20}-\frac3{20\cdot4^d}$ for odd $d$, Lemma 1 gives $\max H_d=\frac7{20}+\frac1{10m}$ ($d$ even) and $\frac7{20}+\frac1{10m}-\frac1{10mn}$ ($d$ odd): for even $d$, $\frac{2m(7/20-1/(10m^2))-1/2}{2m-2}=\frac{(7m+2)(m-1)}{20m(m-1)}$; for odd $d$, $\frac{2m(7/20-3/(20m^2))-1/2}{2m-2}=\frac{7m^2-5m-3}{20m(m-1)}$, which equals $\frac7{20}+\frac1{10m}-\frac1{10mn}$. Values: $\mathrm{ext}_0,\dots,\mathrm{ext}_6=\frac14,\frac5{16},\frac{22}{64},\frac{89}{256},\frac{358}{1024},\frac{1433}{4096},\frac{5734}{16384}$.

**Lemma 2 (Fourier and range form) [proven].** For $U\subseteq\Lambda_d$ put $f_U(a)=\mathbf 1[(a,1)\in U]-\mathbf 1[(a,0)\in U]$ and $\hat f(x)=\sum_af(a)(-1)^{a\cdot x}$. Then $c_U(x)=\frac{|U|}2+\frac12\hat f_U(x)$, and
$$\mathrm{ext}_d(P)=\frac14+\frac1{4m}\mathbb E\max_x\hat f_U(x)=\frac14+\frac1{8m}\mathbb E\big[\max_x\hat f_U-\min_x\hat f_U\big]=\frac14+\frac1{4m}\mathbb E\max_{t\ne0,\,x}\sum_{a:\,a\cdot t=1}f_U(a)(-1)^{a\cdot x}.$$

*Proof.* $\mathbf 1[\ell_{a,b}(x)=1]=\frac12(1-(-1)^b(-1)^{a\cdot x})$; summing over $U$ gives the first identity, and $\mathbb E|U|=m$ the first formula. The union $U^c$ of the non-kept blocks has the law of $U$ and $f_{U^c}=-f_U$ (because $f_{\Lambda_d}=0$), so $\mathbb E\max\hat f_U=-\mathbb E\min\hat f_U$. Finally $\frac12(\hat f(x)-\hat f(x+t))=\sum_{a\cdot t=1}f(a)(-1)^{a\cdot x}$. $\square$

So the conjecture reads $\max_P\mathbb E\max_x\hat f_U(x)=\lfloor2m^2/5\rfloor/m$, and only labels over one affine hyperplane $\{a:a\cdot t=1\}$ of the coefficient space contribute to the range.

---

## 2. Blind partitions and the product formula

Fix $j\ge1$, $d\ge0$ and write the level $j+d$ as $a=(\alpha,\beta)\in\mathbb F_2^j\times\mathbb F_2^d$, $x=(u,y)$, $a\cdot x=\alpha\cdot u+\beta\cdot y$.

- *Classes*: for $\alpha\ne0$, $C(\alpha,c)=\{(\alpha,\beta,c):\beta\in\mathbb F_2^d\}$; $2(2^j-1)$ classes of $2^d$ labels. A class is the set of labels with a given non-constant restriction $u\mapsto\alpha\cdot u+c$ to the $j$-flat $\{y=0\}$.
- *Sub-labels*: $(0,\beta,c)$, identified with $\Lambda_d$.
- A partition $P$ of $\Lambda_{j+d}$ is **$j$-blind** (with respect to this splitting) if every class lies inside one block: B's choice ignores $\beta$ unless $\alpha=0$. Invariantly: $P$ is blind with respect to a $j$-dimensional affine flat $\Pi$ of the point space if any two labels with the same non-constant restriction to $\Pi$ are in the same block. (For $j=2$ this is the "blindness" of the reductions agent with $K=3$ reference hats.)

Data of a $j$-blind $P$:

- $Q$: the partition of the classes induced by $P$, i.e. a partition of $\Lambda_j^\circ$ (class $C(\alpha,c)\leftrightarrow$ label $(\alpha,c)$). Call the blocks of $P$ that contain classes *class blocks* $B_1,\dots,B_r$.
- $\Gamma_Q$: the graph on $\{1,\dots,r\}$ with, for each $\alpha\ne0$, an edge joining the class blocks of $C(\alpha,0)$ and $C(\alpha,1)$ (a loop if they coincide). $\pi_Q:=2^{c(\Gamma_Q)-r}$ with $c$ the number of connected components.
- $P'$: the partition of $\Lambda_d$ in which sub-labels lying in non-class blocks keep their blocks, and two sub-labels lying in class blocks are together iff their class blocks are in the same component of $\Gamma_Q$.

**Theorem 3 (blind-partition formula) [proven].**
$$\boxed{\ \mathrm{ext}_{j+d}(P)=\mathrm{ext}_j(Q)+\frac{\pi_Q}{2^j}\Big(\mathrm{ext}_d(P')-\frac14\Big)\ }$$
and $\pi_Q$ is the probability that the kept classes form a union of complementary pairs $\{C(\alpha,0),C(\alpha,1)\}$.

*Proof.* Let $z\in\{0,1\}^r$ be the bits of the class blocks and $w$ the bits of the other blocks. For a kept pattern let $n_z$ be the number of kept classes, $k_z(u)=\#\{\text{kept classes }(\alpha,c):\alpha\cdot u+c=1\}$, $K_z=\max_uk_z(u)$, and $s(y)$ the number of kept sub-labels covering $y$ (it does not depend on $u$).

(a) *Counts.* A label $(\alpha,\beta,c)$ of a class covers $(u,0)$ iff $\alpha\cdot u+c=1$, independently of $\beta$; for $y\ne0$ it covers $(u,y)$ iff $\beta\cdot y=1+\alpha\cdot u+c$, which holds for exactly $2^{d-1}$ values of $\beta$. Hence
$$c_U(u,0)=2^dk_z(u)+s(0),\qquad c_U(u,y)=2^{d-1}n_z+s(y)\ \ (y\ne0).$$

(b) For $y\neq0$: $s(y)-s(0)\le2^{d-1}$. Indeed $s(y)-s(0)\le\#\{\text{sub-labels covering }y\text{ but not }0\}=\#\{(\beta,0):\beta\cdot y=1\}=2^{d-1}$.

(c) *Flat patterns.* Each class covers exactly half of the points $u$ (as $\alpha\ne0$), so $\sum_uk_z(u)=2^{j-1}n_z$ and $K_z\ge n_z/2$. By Lemma 2 at level $j$, $k_z(u)=\frac{n_z}2+\frac12\sum_{\alpha\ne0}g_z(\alpha)(-1)^{\alpha\cdot u}$ with $g_z(\alpha)=\mathbf 1[C(\alpha,1)\text{ kept}]-\mathbf 1[C(\alpha,0)\text{ kept}]$; this is constant in $u$ iff $g_z=0$. Call $z$ *flat* if $g_z=0$, i.e. for every $\alpha\ne0$ the classes $C(\alpha,0),C(\alpha,1)$ are both kept or both not kept, i.e. $z$ is constant on every component of $\Gamma_Q$. If $z$ is not flat then $K_z-\frac{n_z}2\ge\frac12$, because $2K_z-n_z$ is a positive integer.

(d) *The maximum.* If $z$ is not flat, then for $y\ne0$, by (b) and (c), $c_U(u,y)\le2^{d-1}n_z+s(0)+2^{d-1}\le2^dK_z+s(0)$, so $\max_xc_U=2^dK_z+s(0)$. If $z$ is flat, $c_U(u,y)=2^{d-1}n_z+s(y)$ for all $(u,y)$ and $K_z=n_z/2$. In both cases
$$\max_xc_U(x)=2^dK_z+s(0)+\mathbf 1[z\text{ flat}]\,\big(\max_ys(y)-s(0)\big).$$

(e) *Expectations.* $k_z$ is exactly the count function of the level-$j$ game with partition $Q$, so $\mathbb EK_z=(2^{j+1}-2)H_j(Q)$. There are $2^d$ sub-labels with $c=1$ and each is kept with probability $\frac12$, so $\mathbb Es(0)=2^{d-1}$. $\Pr[z\text{ flat}]=2^{c(\Gamma_Q)}/2^r=\pi_Q$. Conditionally on $z$ being flat, the common bits of the components are i.i.d. fair and independent of $w$, so the kept sub-labels have exactly the law of the kept set of $P'$; hence $\mathbb E[\mathbf 1_{\rm flat}(\max_ys-s(0))]=\pi_Q(2^{d+1}\mathrm{ext}_d(P')-2^{d-1})$. Adding up,
$$2^{j+d+1}\mathrm{ext}_{j+d}(P)=2^d(2^{j+1}-2)H_j(Q)+2^{d-1}+\pi_Q2^{d+1}\big(\mathrm{ext}_d(P')-\tfrac14\big),$$
and division by $2^{j+d+1}$ together with Lemma 1 at level $j$ gives the formula. $\square$

Remarks. (i) For $d=0$ the statement is $\mathrm{ext}_j(P)=\mathrm{ext}_j(Q)$. (ii) The formula shows what the game "remembers": the sub-game is played only on flat patterns, and there only through an honest partition $P'$ of the lower level. (iii) By the symmetry group $\mathrm{AGL}(j+d,2)$ the theorem holds for blindness with respect to any $j$-flat. (iv) Checked in exact arithmetic on 344 random blind partitions with random merging, $(j,d)\in\{1,2,3\}\times\{0,\dots,3\}$: `blind_formula.py`, `logs_blind_formula.txt`.

Define for $v\in[\frac14,\frac38]$
$$\mathcal T_j(v)=\max_{Q\text{ partition of }\Lambda_j^\circ}\Big[\mathrm{ext}_j(Q)+\frac{\pi_Q}{2^j}\big(v-\tfrac14\big)\Big].$$
Since every pair $(Q,P')$ arises from a $j$-blind $P$ (take the classes of $Q$ as blocks and add $P'$), Theorem 3 gives:

**Corollary 3' [proven].** $\max\{\mathrm{ext}_{j+d}(P):P\ j\text{-blind}\}=\mathcal T_j(\mathrm{ext}_d)$. In particular $\mathrm{ext}_{j+d}\ge\mathcal T_j(\mathrm{ext}_d)$, with equality iff some optimal partition of level $j+d$ is $j$-blind.

---

## 3. The case $j=2$: the triple top

For three affinely independent points $q_0,q_1,q_2$ let $D(q,q')=\{\ell:\ell(q)=1,\ \ell(q')=0\}$ and
$$T_0=D(q_0,q_1),\qquad T_1=D(q_1,q_2),\qquad T_2=D(q_2,q_0).$$
These three sets are pairwise disjoint and their union is the set of labels that are not constant on $\{q_0,q_1,q_2\}$. In the coordinates of Section 2 with $j=2$, $q_0=(00,0)$, $q_1=(10,0)$, $q_2=(01,0)$: $T_0=\{(a,1):\alpha_1=1\}$, $T_2=\{(a,0):\alpha_2=1\}$, $T_1=\{(a,0):\alpha=(1,0)\}\cup\{(a,1):\alpha=(0,1)\}$; each is a union of two classes. As a partition of the six classes this is the **triple top**; a plane carries 8 tops (4 choices of three of its points, 2 cyclic orientations), which form one orbit of $\mathrm{AGL}(2,2)\times\langle\text{swap}\rangle$. In hat language: B names $j$ iff A's hat $j$ is black and hat $j+1$ is white; A names the $j$ with B's hat $j$ black and hat $j-1$ white. This is the three-hat rule of the $7/20$ strategy.

**Theorem 4 (maximum over 2-blind partitions) [proven, with a computed table of 203 cases].** For all $v\in[\frac14,\frac38]$, $\mathcal T_2(v)=\frac{21}{64}+\frac v{16}$, attained exactly by the 8 tops; every other class partition is smaller by at least $\frac1{128}$. Consequently, for every $d\ge0$,
$$\max\{\mathrm{ext}_{d+2}(P):P\text{ 2-blind}\}=\frac{21}{64}+\frac{\mathrm{ext}_d}{16},$$
and a 2-blind $P$ attains it iff $Q$ is a top and $P'$ is optimal for level $d$.

*Proof.* The pairs $(\mathrm{ext}_2(Q),\pi_Q)$ of all 203 partitions $Q$ of $\Lambda_2^\circ$ are (count in brackets): $(\frac{11}{32},\frac14)$ [8, the tops], $(\frac{43}{128},\frac18)$ [45], $(\frac{21}{64},\frac14)$ [30], $(\frac5{16},\frac12)$ [22], $(\frac5{16},\frac14)$ [63], $(\frac9{32},\frac12)$ [30], $(\frac14,1)$ [5] (`blind_formula.py`; $\pi_Q$ computed both from the definition and as $2^{c-r}$). For the tops, $\frac{11}{32}+\frac1{16}(v-\frac14)=\frac{21}{64}+\frac v{16}$. For each other pair the affine function $v\mapsto\mathrm{ext}_2(Q)+\frac{\pi_Q}4(v-\frac14)$ is below this one by at least $\frac1{128}$ at both endpoints $v=\frac14,\frac38$, hence on the whole interval. Apply Corollary 3'; $\mathrm{ext}_d\in[\frac14,\frac38]$ because $\mathrm{ext}_0=\frac14$, $\mathrm{ext}_d$ is non-decreasing (Prop. 6) and $\mathrm{ext}_d\le\max H_d\le\frac38$. $\square$

For a top, $\Gamma_Q$ is a triangle, so $P'$ is obtained by uniting **all** sub-labels that lie in the three top blocks into one block. Spelled out:

**Corollary 4' (lift with merging) [proven].** Let $P$ contain the top blocks $B_i\supseteq T_i$ ($i=0,1,2$) and distribute the sub-labels in any way over $B_0,B_1,B_2$ and further blocks. Then $\mathrm{ext}_{d+2}(P)=\frac{21}{64}+\frac1{16}\mathrm{ext}_d(P')$, where $P'$ consists of the further blocks and one block $M$ containing all sub-labels put into $B_0\cup B_1\cup B_2$. So one block of an optimal level-$d$ partition may be spread arbitrarily over the three top blocks at no cost.

Direct description of A's best response for a top (from the proof of Theorem 3): if B's three top hats are not all equal, A names $q_j$ with top hat $j$ black and top hat $j-1$ white (count $2\cdot2^d$ or $3\cdot2^d$ from the top plus $s(0)$); if they are all equal she plays the sub-game. Other values of $j$: $\mathcal T_1(v)=\frac14+\frac v4$ (so 1-blind partitions are never optimal at levels $\ge2$; at levels 2 and 3 their maximum is $\frac{21}{64}$ and $\frac{43}{128}$, i.e. $H_2=\frac{17}{48}$ and $H_3=\frac{39}{112}$, the reductions agent's values for $K=2$), and $\mathcal T_3(v)=\frac{89}{256}+\frac1{64}(v-\frac14)$ (Section 5.2).

---

## 4. The construction $P_d$ and its exact value

**Definition.** $P_0$: the two constant labels in separate blocks ($\mathrm{ext}_0=\frac14$). $P_1$: the four labels of $\Lambda_1$ in separate blocks ($H_1=\frac38$, $\mathrm{ext}_1=\frac5{16}$). $P_{d+2}$: the triple top on the two new coordinates, and $P_d$ on the sub-labels.

Explicitly, for $d=2k$ write $a=(\alpha^{(1)},\dots,\alpha^{(k)})$ with $\alpha^{(i)}\in\mathbb F_2^2$, and let $i(a)$ be the first index with $\alpha^{(i)}\ne0$. The label $(a,b)$ goes to block $(i(a),r)$, $r\in\{0,1,2\}$, where $r$ is determined by the triple $\tau=(b,\ b+\alpha^{(i)}_1,\ b+\alpha^{(i)}_2)$: $r$ is the position of the single 1 of $\tau$, or (position of the single 0) $-1$ mod 3. For $d=2k+1$ there is one more coordinate $a_0$ at the bottom and the two labels with all $\alpha^{(i)}=0$, $a_0=1$ are singletons. $P_d$ has $3\lfloor d/2\rfloor$ blocks of sizes $2^{d-1},2^{d-1},2^{d-1},2^{d-3},\dots$ (plus two singletons for odd $d$). In hat language $\tau$ is the triple (hat at the origin, the two hats of level $i$) on the event that all earlier levels were monochromatic: $P_d$ is B's half of the $(d+1)$-hat truncation of the strategy with consecutive triples sharing a hat (strategy $S_1$ of Buhler et al.), and a triple costs two dimensions because the colour of a monochromatic triple is reused as the constant term of the next level.

**Theorem 5 [proven].** $\mathrm{ext}_d(P_d)=\lfloor7\cdot4^d/5\rfloor/4^{d+1}$, and therefore, for the restriction $P_d^\circ$ to the non-constant labels,
$$H_d(P_d^\circ)=\frac7{20}+\frac1{10\cdot2^d}\ (d\text{ even}),\qquad H_d(P_d^\circ)=\frac7{20}+\frac1{10m}-\frac1{10mn}\ (d\text{ odd}).$$
Hence $\max H_d\ge$ these values for every $d$: the affine hint of dimension $d$ can never prove a bound on $V_2$ below $\frac7{20}+\frac1{10\cdot2^d}-\frac{[d\text{ odd}]}{10mn}$.

*Proof.* By Corollary 4', $\frac7{20}-\mathrm{ext}_{d+2}(P_{d+2})=\frac1{16}(\frac7{20}-\mathrm{ext}_d(P_d))$, because $\frac7{20}=\frac{21}{64}+\frac1{16}\cdot\frac7{20}$. With $\frac7{20}-\mathrm{ext}_0=\frac1{10}$ and $\frac7{20}-\mathrm{ext}_1=\frac3{80}$ this gives $\frac7{20}-\mathrm{ext}_d(P_d)=\frac1{10\cdot4^d}$ ($d$ even), $\frac3{20\cdot4^d}$ ($d$ odd), which is the stated formula; the values of $H_d$ follow from Lemma 1 (Section 1). $\square$

[computed] `verify_data.py` recomputes $H_d$ of the partitions `data/P_d*.txt` from the definition: $\frac38,\frac38,\frac{81}{224},\frac{57}{160},\frac{1401}{3968},\frac{45}{128},\frac{22809}{65024},\frac{897}{2560}$ for $d=1,\dots,8$.

---

## 5. What an upper bound for all $d$ reduces to

### 5.1 Sandwich

**Proposition 6 [proven].** (i) $\mathrm{ext}_d\le\mathrm{ext}_{d+1}$. (ii) $\max H_{d+1}\le\max H_d$ (hyperplane averaging, `literature/summary.md`). (iii) $0\le\max H_d-\mathrm{ext}_d=\frac{\mathrm{ext}_d-1/4}{m-1}\le\frac1{8(m-1)}$. Hence $L:=\lim\mathrm{ext}_d=\lim\max H_d$ exists, $\mathrm{ext}_d\le L\le\max H_d$ for every $d$, $V_2\le L$, and $L\ge\frac7{20}$.

*Proof.* (i) Given a partition $P$ of $\Lambda_d$, put the label $(\alpha,\beta,c)$ of level $d+1$ ($\alpha\in\mathbb F_2$) into the block of $(\beta,c)$. On the points $(0,y)$ the count is $2c_U(y)$, so the new value is at least $\mathrm{ext}_d(P)$. (iii) is Lemma 1 with $\frac14\le\mathrm{ext}_d\le\frac38$. $V_2\le\max H_d$ for all $d$ and $L\ge\lim\mathrm{ext}_d(P_d)=\frac7{20}$. $\square$

So "$\max H_d\to\frac7{20}$" $\iff$ "$\mathrm{ext}_d\le\frac7{20}$ for all $d$" $\iff L=\frac7{20}$, and each implies $V_2=\frac7{20}$. The converse ($V_2=\frac7{20}\Rightarrow L=\frac7{20}$) would need $\mathrm{ext}_d\le V_2$, i.e. that the virtual XOR hats do not help; this holds for $d\le4$ (Prop. 8) and is open in general.

### 5.2 The operators $\mathcal T_j$ and a strengthened objective

By Corollary 3', $\mathrm{ext}_{j+d}\ge\mathcal T_j(\mathrm{ext}_d)$ for all $j,d$. Since $\mathcal T_j$ is non-decreasing and continuous, iterating gives $L\ge$ the fixed point of $\mathcal T_j$, and:

**Proposition [proven].** If $L=\frac7{20}$ then, for every $j$ and every partition $Q$ of $\Lambda_j^\circ$,
$$\Phi_j(Q):=\mathrm{ext}_j(Q)+\frac{\pi_Q}{10\cdot2^j}\le\frac7{20}.\tag{SC$_j$}$$
Conversely a single $Q$ with $\Phi_j(Q)>\frac7{20}$ would give $L\ge\frac7{20}+\frac{\Phi_j(Q)-7/20}{1-\pi_Q2^{-j}}>\frac7{20}$, i.e. the affine family could not converge to $\frac7{20}$.

*Proof.* $\Phi_j(Q)=\mathrm{ext}_j(Q)+\frac{\pi_Q}{2^j}(\frac7{20}-\frac14)$ is the value of the lift of $Q$ over a sub-game of value $\frac7{20}$. If $v_0=\mathrm{ext}_0$ and $v_{i+1}=\mathrm{ext}_j(Q)+\pi_Q2^{-j}(v_i-\frac14)\le\mathrm{ext}_{j(i+1)}$, then $v_i$ converges to $v^*=(\mathrm{ext}_j(Q)-\pi_Q2^{-j-2})/(1-\pi_Q2^{-j})$ and $v^*-\frac7{20}=(\Phi_j(Q)-\frac7{20})/(1-\pi_Q2^{-j})$. $\square$

$\Phi_j$ is the natural "potential": it is the value when flat outcomes are followed by a continuation worth $\frac7{20}$ instead of $\frac14$; $\Phi_0\equiv\frac7{20}$, and under the triple lift $\Phi_{d+2}(P^+)-\frac7{20}=\frac1{16}(\Phi_d(P')-\frac7{20})$ (because $\pi(P^+)=\pi(P')/4$), so $\Phi(P_d)=\frac7{20}$ exactly for even $d$.

[computed] (SC$_j$) holds for $j=1,2$ (tables above) and for $j=3$ by exhaustive enumeration of all Bell(14) $=190{,}899{,}322$ partitions (`sc3.cpp`, 16 s): with $N=2^k\cdot14H_3(Q)$ and $F=2^k\pi_Q$, the Pareto-optimal pairs $(\pi_Q,\,14H_3(Q))$ are $(1,\frac72)$, $(\frac12,\frac92)$, $(\frac14,5)$, $(\frac18,\frac{81}{16})$; $\max\Phi_3=\frac7{20}-\frac1{1280}$, attained by 2128 partitions; the run also re-confirms $\max H_3=81/224$ with 3920 maximisers. Hence $\mathcal T_3(v)=\frac{89}{256}+\frac1{64}(v-\frac14)$ on $[\frac14,\frac38]$.

### 5.3 Reduction of the all-$d$ statement to blindness

**Theorem (equivalence) [proven].** The following are equivalent: (a) $\mathrm{ext}_d=\lfloor7\cdot4^d/5\rfloor/4^{d+1}$ for all $d$ (the pattern); (b) for every $d\ge2$ some optimal partition of $\Lambda_d$ is 2-blind with respect to some plane; (c) $\mathrm{ext}_{d+2}\le\frac{21}{64}+\frac1{16}\mathrm{ext}_d$ for all $d\ge0$. Each of them implies $L=V_2=\frac7{20}$.

*Proof.* (b)$\Leftrightarrow$(c) is Corollary 3' with Theorem 4 (and $\ge$ always holds). (c)$\Rightarrow$(a): with equality in (c) the recursion and the values $\mathrm{ext}_0=\frac14$, $\mathrm{ext}_1=\frac5{16}$ give the formula as in Theorem 5. (a)$\Rightarrow$(b): $P_d$ is 2-blind and attains the value. $\square$

Status of (b): true for $d=2,3,4$ [computed, Section 8]; at $d=3$ there are also optimal partitions that are not blind with respect to any plane. For $j=1$ blindness is false as a WLOG (Section 3).

Weaker statements that would still give $V_2=\frac7{20}$: any inequality $\mathrm{ext}_{d+2}\le A+B\,\mathrm{ext}_d$ with $B<1$ and $A/(1-B)=\frac7{20}$; or $\frac7{20}-\mathrm{ext}_{d+1}\ge\kappa(\frac7{20}-\mathrm{ext}_d)$ for some fixed $\kappa>0$.

---

## 6. Finite games

$V_2^{(h)}$: both players have $h$ hats. $V^{(h,\infty)}$: B looks at $h$ hats of A and A must name one of them, B has unlimited hats.

**Proposition 7 [proven].** $V_2^{(h+2)}\ge\frac{21}{64}+\frac1{16}V_2^{(h)}$ for all $h\ge1$. Consequently $w_h:=4^hV_2^{(h)}\ge\lfloor(7\cdot4^h-8)/20\rfloor$ for all $h$ (from $w_1=1$, $w_2=5$ and $w_{h+2}\ge21\cdot4^{h-1}+w_h$).

*Proof.* Let $(f,g)$ be optimal for $h$ hats. Hats are numbered $1,\dots,h+2$; the *triple* is hats $1,2,3$, the *tail* is hats $3,\dots,h+2$ (hat 3 is shared). A player whose partner's triple is not monochromatic uses the triple rule (A names the $j\in\{1,2,3\}$ with partner's hat $j$ black and hat $j-1$ white, B the $j$ with partner's hat $j$ black and hat $j+1$ white, indices cyclic); a player whose partner's triple is monochromatic applies $f$ (resp. $g$) to the partner's tail and names that hat of the own tail. Let $E_A$, $E_B$ be the events that A's, B's triple is monochromatic; they are independent of probability $\frac14$.

(i) On $E_A^c\cap E_B^c$ the 36 pairs of triples are equally likely. Let $j$ be B's choice ($x_j=1$, $x_{j+1}=0$). If $x$ has one black hat, they win iff $z_j=1$ and $z_{j-1}=0$: 2 of the 6 triples $z$. If $x$ has two black hats ($x_{j-1}=1$), they win iff $z_j=1$ and A's choice $i$ is not $j+1$; for the three non-monochromatic $z$ with $z_j=1$, namely $e_j$, $e_j+e_{j+1}$, $e_j+e_{j-1}$, A names $j,j,j-1$: 3 of 6. Total $(3\cdot2+3\cdot3)/36=\frac{15}{36}$.

(ii) On $E_A\cap E_B^c$: A names a hat of her monochromatic triple, of colour $x_3$. B names the hat of his tail given by $g$ applied to A's tail. Given the event, A's tail is uniform on $\{0,1\}^h$; B's tail is uniform as well ($z_3$ is uniform given $E_B^c$ by the symmetry $z\mapsto\bar z$, and $z_4,\dots$ are independent of the triple) and independent of $x$. So B's hat is black with probability $\frac12$ given $x$, and the winning probability is $\frac12\Pr[x_3=1]=\frac14$. (iii) $E_A^c\cap E_B$: $\frac14$ by the same argument.

(iv) On $E_A\cap E_B$ both tails are uniform and independent and the players use $(f,g)$ on them: $V_2^{(h)}$.

Total: $\frac9{16}\cdot\frac{15}{36}+2\cdot\frac3{16}\cdot\frac14+\frac1{16}V_2^{(h)}=\frac{21}{64}+\frac1{16}V_2^{(h)}$. $\square$

**Attribution and prior work** (rewritten in version 2; sources and their tags: `literature/summary.md`, version 2, and the correction block of `literature/finite-game-values.md`, version 2).

- *From the literature agent, not read by me.* The strategy with consecutive triples sharing a hat is the published strategy $S_1$ of Buhler et al., analysed there for infinite stacks. Bouquet et al. (arXiv:2508.01737) prove recursions with the steps $h+3$ and $h+5$ and report 5733 wins for $h=7$ and 22936 for $h=8$.
- *Read by me on 2026-11-12.* S. Wagon, solution notes to Problem of the Week 1179, dated 1 April 2014 (http://stanwagon.com/potw/current_solutions/s1179.html; the literature agent found them on 2026-11-12, after version 1 of this file). The notes list explicit strategies, credited to Carter and Reyes, that win 1433, 5734 and 22937 configurations at 6, 7 and 8 hats. They give the sequence $1,5,22,89,358,\dots$ of winning counts with the alternating recursion $x\mapsto4x+1$, $x\mapsto4x+2$, and say that Tiefenbruck, Reyes, Carter and Rosenberg showed how to extend strategies recursively along it; the notes prove the value $\frac7{20}$ of the infinite strategy and contain no proof of that finite extension. They report that 89 is optimal at 4 hats for all strategies (integer programming by Roche and Wagon, a hand proof by Stromquist; neither proof is in the notes) and that 358 is optimal at 5 hats among symmetric strategies. They ask whether 358 is optimal at 5 hats for all strategies and whether 1433 is optimal at 6 hats, where they quote an upper bound of 1496 by Stromquist.
- **Not new here.** The lower bounds $w_h\ge\lfloor(7\cdot4^h-8)/20\rfloor$ as numbers: for $3\le h\le8$ they are attained by the strategies listed in the notes, and for all $h$ they are the sequence stated there. The value $V_2^{(4)}=\frac{89}{256}$ of the Corollary below is reported in the notes as well. The strategies in `data/S_h7.txt`, `data/S_h8.txt` win 5734 and 22937 configurations ([computed] `verify_data.py`, also confirmed independently by the literature agent). These are the counts of Carter and Reyes of 2014, not an improvement on the literature; they exceed only the counts reported by Bouquet et al.
- **What this file adds to that.** A complete proof of the finite inequality of Proposition 7, and with it of $w_h\ge\lfloor(7\cdot4^h-8)/20\rfloor$ for every $h$. The literature agent wrote out a proof of its own (`literature/finite-game-values.md`, Section 2) and found none in the sources of its search; that is the result of a search, not a statement that no proof exists. The inequality improves the $h+3$ and $h+5$ recursions of Bouquet et al.; this comparison is with that paper only.
- **New as far as the literature agent's search found** (its judgement in `literature/finite-game-values.md`, version 2; I made no search of my own). The upper bound in $V_2^{(5)}=\frac{358}{1024}$ for all strategies (Corollary below, given $\max H_4=\frac{57}{160}$), which answers the first question of the notes; and the upper bound $V_2^{(6)}\le\frac{539}{1536}$ of the Corollary, given $\max H_5\le\frac{17}{48}$, which the literature agent's file states as at most 1437 wins at 6 hats.

**Proposition 8 [proven].** For every $h\ge1$: $V_2^{(h)}\le V^{(h,\infty)}\le\mathrm{ext}_{h-1}$.

*Proof.* Identify a stack $x\in\{0,1\}^h$ with the affine function $\ell$ on $\mathbb F_2^{h-1}$ with $\ell(0)=x_1$, $\ell(e_i)=x_{i+1}$; this is a bijection onto $\Lambda_{h-1}$. A strategy of B is a partition $P$ of $\Lambda_{h-1}$ (with at most $h$ blocks in $V_2^{(h)}$), B's hats are the independent block bits, and A names one of the points $0,e_1,\dots,e_{h-1}$; her best response wins with probability $2^{-h}\,\mathbb E\max_{x\in\{0,e_1,\dots\}}c_U(x)\le\mathrm{ext}_{h-1}(P)$. $\square$

**Corollary [proven, given the verified values $\max H_3=\frac{81}{224}$ and $\max H_4=\frac{57}{160}$].** $\mathrm{ext}_3=\frac{89}{256}$ and $\mathrm{ext}_4=\frac{358}{1024}$ by Lemma 1, so with Prop. 7: $V_2^{(4)}=V^{(4,\infty)}=\frac{89}{256}$ and $V_2^{(5)}=V^{(5,\infty)}=\frac{358}{1024}$. So $4^hV_2^{(h)}=\lfloor(7\cdot4^h-8)/20\rfloor$ for $h\le5$, the virtual XOR hats do not help for $d\le4$, and $h=6$ is the first open case: $\frac{1433}{4096}\le V_2^{(6)}\le\mathrm{ext}_5\le\frac{539}{1536}$ if $\max H_5\le\frac{17}{48}$. In general Lemma 1 turns every upper bound on $\max H_{h-1}$ into one on $V_2^{(h)}$.

---

## 7. Why this is the $7/20$ strategy

$\frac7{20}$ is the fixed point of $v\mapsto\frac{21}{64}+\frac v{16}$. In the original strategy a block is three fresh hats and the recursion happens when both triples are monochromatic (probability $\frac1{16}$). In the affine game the triple is $(\ell(q_0),\ell(q_1),\ell(q_2))$; it is monochromatic iff $\alpha=0$ (probability $\frac14$ in the extended game), B's three top hats are all equal with probability $\frac14$, and on that event the remaining function $\beta\cdot y+c$ is a fresh uniform label of level $d$. The terms of Theorem 3 are the four cases of the hat strategy: both non-monochromatic $\frac{15}{64}$; exactly one monochromatic $\frac3{64}+\frac3{64}$; both monochromatic $\frac1{16}\mathrm{ext}_d$. The excess of $\max H_d$ over $\frac7{20}$ comes only from the missing constant labels: the extended game sits *below* $\frac7{20}$ by $\Theta(4^{-d})$, and removing the event "all $d+1$ reference hats equal" (probability $2^{-d}$, worth only $\frac14$) raises the average by $(\mathrm{ext}_d-\frac14)/(m-1)\approx\frac1{10m}$.

---

## 8. The optimal partitions for $d\le4$ and the best known for $d=5,6$ [computed]

Scripts: `liftdetect.py`, `describe.py`, `lift_family.py`, `orbit_table.py`, `exp_d4_lifts.py`; logs `logs_*.txt`. "Blind" means 2-blind with respect to some affine plane; all planes (all cosets) were tested.

**$d=2$.** $\max H_2=\frac38$ is attained by exactly 8 of the 203 partitions: the 8 tops of the plane $\mathbb F_2^2$. Spectrum of $H_2$: $\frac38$ (8), $\frac{35}{96}$ (45), $\frac{17}{48}$ (30), $\frac13$ (85), $\frac7{24}$ (30), $\frac14$ (5).

**$d=3$** (3920 optimal partitions, 5 orbits under $G_3$; representatives in the label order $2(a-1)+b$):

| orbit size | block sizes | $\pi$ | blind? | description | representative |
|---|---|---|---|---|---|
| 112 | 4,4,4,1,1 | 1/8 | yes, one plane | $P_3$: top + the two labels of the level-1 sub-game as singletons | `0 1 0 1 2 3 0 4 1 4 1 4 0 4` |
| 672 | 5,4,4,1 | 1/8 | yes, one plane | $P_3$ with one singleton merged into a top block (Cor. 4') | `0 1 0 1 0 2 0 3 1 3 1 3 0 3` |
| 1344 | 4,4,3,3 | 1/8 | no | $P_3$ with the top block $\{(a,1):a_3=1\}$ split by a third functional into two halves $\{(a,1):a_3=1,a_2=e\}$, $e=0,1$, the half $e$ merged with the sub-label $(011,e)$ | `0 1 0 1 2 3 0 2 1 2 1 3 0 3` |
| 448 | 4,4,2,2,2 | 1/16 | no | with $a=(\alpha,\beta)$, $\alpha=a_3$: $Z=\{(0,\beta,0):\beta\ne0\}\cup\{(100,0)\}$, $O=\{(1,\beta,1)\}$, and the pairs $\{(0,\beta,1),(1,\beta,0)\}$, $\beta\ne0$. In hats: if the hat at $e_3$ is white B names by the hat at 0, if it is black by the differences of the hats at $0,e_1,e_2$ | `0 1 0 2 0 3 0 4 1 4 2 4 3 4` |
| 1344 | 4,4,2,2,1,1 | 1/32 | no | the previous one with one pair split into singletons | `0 1 0 2 0 3 0 4 1 4 2 4 5 4` |

The blind family has $14\cdot8\cdot7=784$ members: 14 affine planes, 8 tops, and for the sub-game either no merging or one of the two singletons into one of three top blocks. The three non-blind orbits are specific to $d=3$: no $d=4$ optimum is of this kind.

**$d=4$** (250,880 optimal partitions, 11 orbits): every one is blind with respect to exactly one affine plane, with a triple top, and $P'$ is one of the 8 optimal $d=2$ partitions. Count: $140$ planes $\times8$ tops $\times8$ choices of $P'\times(1+3\cdot3^2)=250{,}880$ (no merging, or one of the three 2-blocks of $P'$ spread over the three top blocks); `lift_family.py` builds the 224 members for one plane and one top and checks $H_4=\frac{57}{160}$ for each. The orbits: 2 with block sizes $(8,8,8,2,2,2)$ (no merging), 3 with $(10,8,8,2,2)$ (a 2-block merged into one top block), 6 with $(9,9,8,2,2)$ (a 2-block split over two top blocks); table with representatives in `logs_orbit_table.txt`. All have $\pi=\frac1{16}$.

*Top of the $d=4$ spectrum* (the 291 orbits with $H_4>\frac{4760}{13440}$ listed in the repository [Y]; units $1/13440$): 4788 (11 orbits, all lifts), 4781 (48 orbits, all lifts; $=$ lifts of the 45 partitions with $H_2=\frac{35}{96}$), 4774 (57 orbits, 43 of them lifts of $H_2=\frac{17}{48}$), and from 4770.5 downwards no orbit is blind. So the best non-blind partition at $d=4$ has $H_4\le\frac{4774}{13440}$, one step $\frac1{1024}$ of $\mathrm{ext}$ below the optimum.

**$d=5$, best known $\frac{1401}{3968}$.** The 8-block partition of [Y] is blind (plane $v=7$, $W=\{12,16,28\}$): a top whose $P'$ is a $(4,4,2,2,1,1)$ optimum of $d=3$; one 4-block of $P'$ is split $2+2$ over two top blocks (block sizes $18,18,16,4,2,2,1,1$). $P_5$ (`data/P_d5.txt`) is another optimum-value partition. If the pattern holds at $d=5$, the blind family alone gives $1240\cdot8\cdot930{,}944=9{,}234{,}964{,}480$ descriptions (plane, top, $P'$, spreading) of partitions with $H_5=\frac{1401}{3968}$ (sum over the 3920 optimal $P'$ of $1+\sum_B3^{|B|}$); at $d=3,4$ every optimal blind partition has exactly one such description, so this should be the number of partitions.

**$d=6$, best known $\frac{45}{128}$.** The 7-block partition of [Y] is a two-fold lift: top over a $(10,8,8,2,2)$ optimum of $d=4$, itself a top over an optimal $d=2$ partition, with merging at both levels. $P_6$ has 9 blocks.

---

## 9. Files (`structure/code-and-data.zip`)

- `hat.py`: exact evaluator ($H_d$, $\mathrm{ext}_d$), the lift, $P_d$; running it checks Theorem 5 for $d\le8$ and Corollary 4' on 205 random partitions.
- `verify_data.py`: standalone verifier of `data/P_d1..8.txt` (partitions) and `data/S_h1..8.txt` (finite strategies); `gen_data.py` produced the data; `finite_game.py` builds the strategies.
- `blind_formula.py`: Theorem 3 on random blind partitions; the table of 203 class partitions and $\mathcal T_2$.
- `sc3.cpp`: exhaustive $d=3$ enumeration of $(H_3,\pi)$; `logs_sc3.txt`.
- `liftdetect.py`, `describe.py`, `lift_family.py`, `orbit_table.py`, `exp_d4_lifts.py`: Section 8.
- `nogo_check.py`, `exp_refined_frame.py`: used in `structure/notes-limits-and-solvers.md`.
- `logs_*.txt`: outputs of all runs.

Commands: `python3 verify_data.py data`; `python3 hat.py`; `python3 blind_formula.py`; `g++ -O3 -march=native -std=c++17 -pthread -include functional -include array -o sc3 sc3.cpp && ./sc3 4`.
