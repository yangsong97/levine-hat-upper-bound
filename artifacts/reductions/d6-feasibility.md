# The inherited oscillation term: bounds on $\max H_D$ ($D\ge6$) from a $d=5$ (or $d=4$) computation, and what a real $d=6$ search would need

Author: reductions agent. Status labels: **[proven]** (complete proof here), **[computed]** (exact integer arithmetic, program named), **[conjecture]**, **[estimate]**.
Programs and logs: `reductions/d6-code-logs.zip` (file list in Section 9).

## 0. Summary

| # | Statement | Status |
|---|---|---|
| 1 | Inheritance: $\omega_d(P)\ge\omega_{d-1}(P|_T)$ for every partition $P$ of level $d\ge3$ and every hyperplane $T$. | proven (Theorem 1); sharp |
| 2 | $H_d(P)-c\,\omega_d(P)\le\frac1{m-1}\sum_T\big[H_{d-1}(P|_T)-(c+\beta_d)\,\omega_{d-1}(P|_T)\big]$ for $c\ge0$. | proven (Theorem 2) |
| 3 | For $D>e\ge2$: $\max H_D\le\max_Q\big[H_e(Q)-c_{e,D}\,\omega_e(Q)\big]$, $c_{e,D}=\beta_{e+1}+\dots+\beta_D$; the maxima may be restricted to pair-free partitions. | proven (Corollary 3) |
| 4 | Engine form at $e=5$: replace the coefficient 224 of the oscillation term by $\Gamma\le\Gamma_D$; "no leaf" proves $\max H_D\le\tau/13440$. $\Gamma_6=\frac{832}3$, $\Gamma_7=\frac{110624}{381}$, $\Gamma_{10}=\frac{1532050112}{5201031}=294.5666\ldots$, $\lim\Gamma_D=294.6329\ldots$; $\Gamma=\frac{589}2$ is valid. | proven (Section 4) |
| 5 | Rung $e=4$, needs no $d=5$ search: $V_2\le\max H_{10}\le\frac{4788-9.5}{13440}=\frac{9557}{26880}=0.355543$, from the verified list of the 291 orbits of $d=4$ partitions above 4760 and their exact $\omega_4$. | proven + computed (Section 5) |
| 6 | End point of the trick at $e=5$: on all 6,105,121 orbits of the structure agent's family A above 4735 and on family B, the largest $K_6$ is $\frac{14225}3$ units ($\frac{2845}{8064}=0.352803$), attained at optimal lifts with $\omega_5=\frac{17}8$; with $\Gamma=\frac{589}2$ it is $\frac{2351283}{496}$ units ($0.352715$); limit $D\to\infty$: $4740.4808$ units ($0.352714$). | computed; "these are the maxima over all partitions" is a conjecture |
| 7 | A real $d=6$ search with threshold $\tau_6$ needs the complete list of $d=5$ partitions with $K_6>\tau_6$; in family A alone: none above 4741.67, 1,161 orbits down to 4740.0, about 4,600 at 4739, $1.5\cdot10^5$ at 4736, at least $6.1\cdot10^6$ at 4731. Out of reach before $d=5$ is solved at its optimum. | computed counts; assessment |

Units: $1/13440$ ("units"). $7/20=4704$, conjectured $\max H_5=\frac{1401}{3968}=4745.32$, $\max H_6\ge\frac{45}{128}=4725$.

---

## 1. Notation and the facts used

Level $d$: points $x\in\mathbb F_2^d$, $m=2^d$; labels $(a,b)$, $a\in\mathbb F_2^d\setminus\{0\}$, $b\in\mathbb F_2$; $(a,b)$ covers $x$ iff $a\cdot x+b=1$. $P$ is a partition of the $n=2(m-1)$ labels; each block is kept independently with probability $\frac12$; $U$ is the set of kept labels; $H_d(P)=\frac1n\mathbb E\max_x\#\{\ell\in U:\ell\text{ covers }x\}$. $V_2\le\max_PH_d(P)$ for every $d$ (hint lemma).

For a kept set $U$ put $f_U(a)=\mathbf 1[(a,1)\in U]-\mathbf 1[(a,0)\in U]$. For a linear subspace $S$ of the coefficient space $\mathbb F_2^d$ let $\Lambda(S)$ be the labels with $a\in S$ and
$$g^U_S(x)=\sum_{a\in S\setminus0}f_U(a)(-1)^{a\cdot x},\qquad c^S_U(x)=\#\{\ell\in U\cap\Lambda(S):\ell\text{ covers }x\}=\tfrac12|U\cap\Lambda(S)|+\tfrac12g^U_S(x),$$
$$\mathrm{osc}_S(U)=\max_xc^S_U(x)-\min_xc^S_U(x)=\tfrac12\big(\max_xg^U_S-\min_xg^U_S\big).$$
(The second formula for $c^S_U$ is $\mathbf 1[a\cdot x+b=1]=\frac12(1-(-1)^b(-1)^{a\cdot x})$ summed over $U\cap\Lambda(S)$.)

A *hyperplane* is $T=t^\perp=\{a:a\cdot t=0\}$, $t\ne0$; there are $m-1$ of them. $P|_T$ is the partition of $\Lambda(T)$ into the non-empty traces of the blocks of $P$; it is a partition of level $d-1$ (points: the cosets $x+\langle t\rangle$; a label of $\Lambda(T)$ is constant on these cosets). Define
$$\omega_d(P)=\mathbb E_U\Big[\min_T\mathrm{osc}_T(U)\Big]\quad(\text{minimum over the }m-1\text{ hyperplanes}),\qquad\beta_d=\frac1{2(m-1)(m-2)} .$$

Facts used (all already verified in this workstream):

- **(F1) pair-free** (`solvers/README.md` L1): $\max_PH_d(P)$ is attained by a partition in which no block contains both $(a,0)$ and $(a,1)$. Restrictions $P|_T$ of pair-free partitions are pair-free.
- **(F2) refined hyperplane average** (`structure/notes-limits-and-solvers.md` B3, checked in `literature/verification-structure.md`): for every partition $P$ of level $d\ge2$,
$$H_d(P)\le\frac1{m-1}\sum_TH_{d-1}(P|_T)-\beta_d\,\omega_d(P).$$
- **(F3) views of subspaces** (`solvers/README.md` L6(a)): if $S'\subseteq S$ are subspaces then $\mathrm{osc}_{S'}(U)\le\mathrm{osc}_S(U)$ for every $U$.
  *Proof (repeated for completeness).* For $a\in S$: $\frac1{|S'^\perp|}\sum_{v\in S'^\perp}(-1)^{a\cdot(x+v)}=(-1)^{a\cdot x}\mathbf 1[a\in S']$, because $(S'^\perp)^\perp=S'$. Hence $g_{S'}(x)=\frac1{|S'^\perp|}\sum_{v\in S'^\perp}g_S(x+v)$, an average of translates of $g_S$; so $\max g_{S'}\le\max g_S$ and $\min g_{S'}\ge\min g_S$. $\square$

## 2. Inheritance of the oscillation term

**Theorem 1 [proven].** Let $d\ge3$, $P$ a partition of the labels of level $d$ and $T$ a hyperplane. Then
$$\omega_d(P)\ \ge\ \omega_{d-1}(P|_T).$$

*Proof.* Fix $T=t^\perp$ and a kept set $U$.

(i) The hyperplanes of the coefficient space of the instance $T$ are the subspaces $W'\subset T$ of dimension $d-2$. For such $W'$ the function $g^U_{W'}$ involves only labels of $\Lambda(W')\subseteq\Lambda(T)$ and is constant on the cosets of $\langle t\rangle$ (as $a\cdot t=0$ for $a\in W'$). So the oscillation of $W'$ computed inside the instance $T$ for the kept set $U\cap\Lambda(T)$ is the number $\mathrm{osc}_{W'}(U)$ defined at level $d$.

(ii) Let $W$ be a hyperplane of level $d$. If $W\ne T$ then $W'=W\cap T$ has dimension $d-2$ and $\mathrm{osc}_W(U)\ge\mathrm{osc}_{W'}(U)$ by (F3). If $W=T$ then $\mathrm{osc}_T(U)\ge\mathrm{osc}_{W'}(U)$ for every $(d-2)$-dimensional $W'\subset T$, again by (F3). Hence
$$\min_W\mathrm{osc}_W(U)\ \ge\ \min_{W'\subset T,\ \dim W'=d-2}\mathrm{osc}_{W'}\big(U\cap\Lambda(T)\big).$$

(iii) The blocks of $P|_T$ are traces of distinct blocks of $P$, so they are kept independently with probability $\frac12$: $U\cap\Lambda(T)$ has exactly the law of the kept set of $P|_T$. Taking expectations in (ii), the left side is $\omega_d(P)$ and the right side is $\omega_{d-1}(P|_T)$. $\square$

Remarks. (a) Every $(d-2)$-dimensional $W'\subset T$ is $W\cap T$ for exactly two hyperplanes $W\ne T$, but the proof does not need this. (b) The inequality is sharp: equality $\omega_d(P)=\max_T\omega_{d-1}(P|_T)$ occurred in 158 of 762 random partitions ($d=3,\dots,6$), for instance for the optimal $d=3$ partition `0 1 0 2 0 3 0 4 1 4 2 4 3 4` ($\omega_3=\frac14$). (c) **[computed]** `dval`, `randtest.py`, `randtest2.py`: (F2) and Theorem 1 were evaluated exactly on 1,354 partitions ($d=3,\dots,7$: 762 random, 592 perturbations of optimal ones): 0 violations of either.

**Theorem 2 [proven].** For $d\ge3$, every partition $P$ of level $d$ and every real $c\ge0$,
$$H_d(P)-c\,\omega_d(P)\ \le\ \frac1{m-1}\sum_T\Big[H_{d-1}(P|_T)-(c+\beta_d)\,\omega_{d-1}(P|_T)\Big]\ \le\ \max_T\Big[H_{d-1}(P|_T)-(c+\beta_d)\,\omega_{d-1}(P|_T)\Big].$$

*Proof.* By (F2), $H_d(P)-c\,\omega_d(P)\le\frac1{m-1}\sum_TH_{d-1}(P|_T)-(c+\beta_d)\,\omega_d(P)$. Since $c+\beta_d\ge0$ and $\omega_d(P)\ge\omega_{d-1}(P|_T)$ for each of the $m-1$ hyperplanes (Theorem 1), $(c+\beta_d)\,\omega_d(P)\ge\frac{c+\beta_d}{m-1}\sum_T\omega_{d-1}(P|_T)$. An average is at most the maximum. $\square$

**Corollary 3 [proven].** For $e\ge2$ and a real $c\ge0$ let $K^{(c)}_e(Q)=H_e(Q)-c\,\omega_e(Q)$ for partitions $Q$ of level $e$. For $D>e$ put $c_{e,D}=\beta_{e+1}+\beta_{e+2}+\dots+\beta_D$. Then
$$V_2\ \le\ \max_PH_D(P)\ \le\ \max\big\{K^{(c)}_e(Q):\ Q\text{ pair-free partition of level }e\big\}\qquad\text{for every }0\le c\le c_{e,D}.$$

*Proof.* Let $P_D$ be a pair-free maximiser of $H_D$ (F1). Apply Theorem 2 with $c=0$ at level $D$: there is a hyperplane $T$ with $H_D(P_D)\le K^{(\beta_D)}_{D-1}(P_{D-1})$, $P_{D-1}=P_D|_T$, which is pair-free. Apply Theorem 2 to $P_{D-1}$ with $c=\beta_D$: there is $P_{D-2}=P_{D-1}|_{T'}$, pair-free, with $K^{(\beta_D)}_{D-1}(P_{D-1})\le K^{(\beta_D+\beta_{D-1})}_{D-2}(P_{D-2})$. After $D-e$ steps, $H_D(P_D)\le K^{(c_{e,D})}_e(P_e)$ with $P_e$ pair-free of level $e$ (all levels involved are $\ge e+1\ge3$). Finally $K^{(c)}_e\ge K^{(c_{e,D})}_e$ for $c\le c_{e,D}$ because $\omega_e\ge0$. $\square$

So the oscillation term of the refined average, evaluated at level $e$, pays again at every higher level, with the geometrically decreasing weights $\beta_{e+1},\beta_{e+2},\dots$ ($\beta_{j+1}\approx\beta_j/4$).

## 3. Constants

In units, $13440\,\beta_j=\dfrac{6720}{(2^j-1)(2^j-2)}$:

| $j$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| $13440\,\beta_j$ | $32$ | $\frac{224}{31}$ | $\frac{160}{93}$ | $\frac{160}{381}$ | $\frac{224}{2159}$ | $\frac{32}{1241}$ | $\frac{160}{24893}$ |
| decimal | 32 | 7.225806 | 1.720430 | 0.419948 | 0.103752 | 0.025786 | 0.006428 |

$\kappa_D:=13440\,c_{5,D}$ and $\Gamma_D:=224+31\,\kappa_D$ (exact, `constants.py`):

| $D$ | $\kappa_D$ | decimal | $\Gamma_D$ | decimal |
|---|---|---|---|---|
| 6 | $\frac{160}{93}$ | 1.7204301 | $\frac{832}{3}$ | 277.3333333 |
| 7 | $\frac{25280}{11811}$ | 2.1403776 | $\frac{110624}{381}$ | 290.3517060 |
| 8 | $\frac{450592}{200787}$ | 2.2441294 | $\frac{1901440}{6477}$ | 293.5680099 |
| 10 | $\frac{11839328}{5201031}$ | 2.2763425 | $\frac{1532050112}{5201031}$ | 294.5666180 |
| 12 | | 2.2783479 | | 294.6287842 |
| $\infty$ | | 2.2784814330 | | 294.6329244232 |

The limit is not needed for any bound (every finite $D$ gives a valid bound on $V_2$); in closed form $\sum_{j\ge6}\frac1{(2^j-1)(2^j-2)}=\frac1{62}-\frac12\sum_{j\ge6}\frac1{2^j-1}$, so $\kappa_\infty=6720\big(\frac1{62}-\frac12(E-\frac{1709}{1085})\big)$ with the Erdős–Borwein constant $E=\sum_{j\ge1}\frac1{2^j-1}$ (irrational); hence no exact rational end point exists for $D\to\infty$, only for each finite $D$.
Convenient valid choices: $\Gamma=\frac{832}3$ ($D=6$), $\Gamma=290$ (valid for $D\ge7$), $\Gamma=\frac{589}2=294.5$ (valid for $D\ge10$, since $294.5<\Gamma_{10}$).

For the rung $e=4$: $13440\,c_{4,D}=\frac{224}{31}+\kappa_D$: $\frac{224}{31}$ ($D=5$), $8.946237$ ($D=6$), $9.502149$ ($D=10$); the value $9.5$ is valid for $D\ge10$.

## 4. Engine form at $e=5$ (for `d5glue`)

Notation of `solvers/README.md`: $Q$ a pair-free partition of the 62 labels, $h_w=13440\,H_4(Q|_{T_w})$, $w=1,\dots,31$. (F2) at $d=5$ reads $\sum_wh_w\ge31\cdot13440\,H_5(Q)+224\,\omega_5(Q)$ (L5).

**Corollary 4 [proven].** Let $\Gamma$ be a rational number with $224\le\Gamma\le\Gamma_D$ and $\kappa=\frac{\Gamma-224}{31}$ (so $0\le\kappa\le\kappa_D$). Define $\mathcal K(Q)=13440\,H_5(Q)-\kappa\,\omega_5(Q)$. Then:

1. If $\mathcal K(Q)\le\tau$ for every pair-free partition $Q$ of level 5, then $\max H_D\le\tau/13440$, hence $V_2\le\tau/13440$. (Corollary 3 with $e=5$, $c=\kappa/13440\le c_{5,D}$.)
2. If $\mathcal K(Q)>\tau$ then $13440\,H_5(Q)>\tau$ and
$$\sum_{w=1}^{31}h_w\ >\ 31\,\tau+\Gamma\,\omega_5(Q).$$
   (Because $\sum_wh_w\ge31\cdot13440H_5(Q)+224\,\omega_5(Q)=31\,\mathcal K(Q)+(31\kappa+224)\,\omega_5(Q)$.)

**Consequences for the rules G1–G8.** Read "$13440H_5(P)>\tau$" as "$\mathcal K(P)>\tau$" throughout:

- Everything that was derived from $13440H_5(P)>\tau$ alone stays valid, since $\mathcal K(P)>\tau$ implies it: the root is a list member with $h_{16}>\tau$ and all $h_w\le h_{16}$ (G1), the choice of $T^*$ and the kernel reductions (G2), the list floor rule ($f\le\tau$; a hyperplane that is not a list member has $h\le f$), caps (G4, G8), clamps.
- Every use of L5 gets $\Gamma$ in place of 224: G2 becomes $h_{16}+30\,h_{w_1}>31\tau+\Gamma\,\mathrm{OscLB}(\text{root})$; G3 becomes $h_{T_0}>31\tau+\Gamma\,\mathrm{OscLB}-(\sum_Ch+\sum_{I\setminus T_0}\mathrm{cap})$; the node test is $\sum_Ch+\sum_I\mathrm{cap}>31\tau+\Gamma\,\mathrm{OscLB}$.
- Wherever a direct bound $B\ge13440\,H_5(P')$ (valid for all completions $P'$ of the node; G6, the additive penalty bound) is compared with $\tau$: cut the node if $B-\kappa\,\mathrm{OscLB}\le\tau$, i.e. $31B-(\Gamma-224)\,\mathrm{OscLB}\le31\tau$. (Valid: $\mathcal K(P')\le B-\kappa\,\omega_5(P')\le B-\kappa\,\mathrm{OscLB}$.)
- A complete partition is a leaf "above $\tau$" iff $31\cdot13440\,H_5(P)-(\Gamma-224)\,\omega_5(P)>31\tau$ with the **exact** $H_5$ and the **exact** $\omega_5(P)=\mathbb E_U\min_{w}\mathrm{osc}_{T_w}(U)$ (all 31 hyperplanes complete; expectation over the $2^k$ keep patterns of the $k$ blocks of $P$).
- Statement proved by a run with parameters $(\tau,\Gamma,f\le\tau)$ that reports no leaf: $\mathcal K(Q)\le\tau$ for all pair-free $Q$; by item 1, $V_2\le\max H_D\le\tau/13440$ for every $D$ with $\Gamma_D\ge\Gamma$.

**Which lower bounds $\mathrm{OscLB}$ are legitimate.** The only requirement, unchanged from the $\Gamma=224$ engine, is:

> for every complete pair-free partition $P'$ of the 62 labels that belongs to the subtree of the node (a completion of the placed labels that satisfies the assumptions made on the path, e.g. clamps), $\ \mathrm{OscLB}\le\omega_5(P')=\mathbb E_{U}\min_{w=1,\dots,31}\mathrm{osc}_{T_w}(U)$, the expectation over the keep patterns of the blocks of $P'$ itself.

The quantity is a $d=5$ quantity; nothing about a level-6 object enters the engine. Legitimate: (a) `solvers/README.md` L6(c): $\mathbb E_\varepsilon\min_W\max\big(\varphi(|D_{\rm placed}(\varepsilon)\cap W|),\ \max\{\mathrm{osc}_{W'}(\varepsilon):W'\subseteq W\text{ complete}\}\big)$ with a non-decreasing $\varphi$ below the size minimum of mosc ($\min(s,2)$, $\lceil\sqrt s\rceil$, the table $0,1,2,2,2,3,4,4,\dots$); (b) `structure/pruning-bounds.md` Prop. 5 (set table with the envelope over unplaced directions); (c) the exact minimum of $\mathrm{osc}_T$ over all states of the unplaced directions of $T$; (d) the value of any ancestor; (e) the maximum of legitimate bounds; (f) at a leaf, $\omega_5$ itself. Not legitimate: the oscillation of the placed part of an incomplete hyperplane; mosc of the placed part of $D\cap T$ without the envelope (mosc is not monotone); anything valid only for completions with a property that the node does not enforce.

**Gain [estimate from computed data].** The extra margin in the node test is $(\Gamma-224)\,\mathrm{OscLB}$. With $\mathrm{OscLB}\approx1.35$ to $1.5$ at pair roots (`structure/pruning-bounds.md` Section 6) this is 72 to 80 units of the sum for $\Gamma=\frac{832}3$ and 95 to 106 for $\Gamma=\frac{589}2$, i.e. a run behaves like an $H_5$ run whose threshold is 2.3 to 3.4 units higher; near leaves ($\omega_5\approx2.1$ to $2.5$) 3.6 to 5.7 units.

## 5. The same at $e=4$: a bound from the verified $d=4$ list alone

**Proposition 5 [proven + computed].** $V_2\le\max H_{10}\le\dfrac{4788-\frac{19}2}{13440}=\dfrac{9557}{26880}=0.3555432\ldots$

*Proof.* Corollary 3 with $e=4$, $D=10$ and $c=\frac{19/2}{13440}\le c_{4,10}$ ($13440\,c_{4,10}=\frac{224}{31}+\frac{11839328}{5201031}=9.50215>9.5$): $\max H_{10}\le\max_Q\big[H_4(Q)-c\,\omega_4(Q)\big]$ over partitions $Q$ of the 30 labels of level 4. If $13440H_4(Q)\le4760$ the bracket is at most $4760$ units since $\omega_4\ge0$. Otherwise $Q$ is, up to the symmetry group (which preserves $H_4$ and $\omega_4$), one of the 291 orbit representatives of the complete list above 4760 (`literature/d4-lists.md`, `solvers/README.md`: two independent enumerations). For these, $13440H_4$ and $\omega_4$ were computed exactly (`rung4.py`, `dval`; the values of $H_4$ agree with the list file):

| $13440H_4$ | orbits | $\min\omega_4$ | $\max\omega_4$ | $\max(13440H_4-\frac{19}2\omega_4)$ |
|---|---|---|---|---|
| 4788 | 11 | $1$ (6 orbits) | $\frac98$ (5 orbits) | 4778.5 |
| 4781 | 48 | $\frac{17}{16}$ | $\frac{17}{16}$ | 4770.91 |
| 4774 | 57 | $\frac{13}{16}$ | $\frac{19}{16}$ | 4766.28 |
| 4770.5 | 15 | $\frac98$ | $\frac{37}{32}$ | 4759.81 |
| 4768.75 | 13 | $\frac98$ | $\frac98$ | 4758.06 |
| 4767.875 | 11 | $\frac98$ | $\frac98$ | 4757.19 |
| 4767 | 69 | $\frac{17}{16}$ | $\frac{37}{32}$ | 4756.91 |
| 4765.25 | 34 | $\frac{35}{32}$ | $\frac{37}{32}$ | 4754.86 |
| 4763.5 | 33 | $\frac{17}{16}$ | $\frac{75}{64}$ | 4753.41 |

The maximum is $4788-\frac{19}2$. $\square$

With the exact constants: $\max H_5\le\frac{148204}{31\cdot13440}=0.355712$ ($D=5$, $\kappa=\frac{224}{31}$; this is the "root only" bound of a $d=5$ search), $\max H_6\le0.355584$, $\max H_{10}\le0.355543$. For comparison: verified by the team $57/160=0.35625$; claimed $17/48=0.354167$. The ingredients are only (F2), (F3), the verified $d=4$ list and 291 exact evaluations of $\omega_4$ (a sweep over at most $2^8$ sign classes each).

## 6. The end point at $e=5$: what is $\max_Q\mathcal K(Q)$?

A run of Section 4 can succeed only for $\tau\ge\max_Q\mathcal K(Q)$. Exact evaluations (`komega`, `dval`, `scan_famA.py`, `famA_table.py`):

**[computed] Known optimal partitions.** The 30 partitions of `designs/partitions/affine_d5.json` and $P_5$: $\omega_5\in[2.140625,\,2.4375]$.

**[computed] Family A of `structure/predictions-d5.md`** (2-blind lifts with a triple top), all 6,105,121 orbit representatives with $13440H_5>4735$ generated by the structure agent's `predict` and evaluated from the definition: the exact $H_5$ equals the predicted value for every one of them (0 mismatches), and

| $s$ | $13440H_5$ | orbits | $\min\omega_5$ | $\max\omega_5$ | $\max K$, $D=6$ | $\max K$, $D=10$ |
|---|---|---|---|---|---|---|
| 324 | 4745.3226 | 1,161 | 2.125 (58 orbits) | 2.4375 | **4741.6667** | **4740.4854** |
| 322 | 4743.6290 | 3,444 | 2.109375 | 2.46875 | 4740.0000 | 4738.8274 |
| 321 | 4742.7823 | 292 | 2.195312 | 2.390625 | 4739.0054 | 4737.7850 |
| 320 | 4741.9355 | 33,346 | 2.0 | 2.5 | 4738.4946 | 4737.3828 |
| 319 | 4741.0887 | 11,378 | 2.132812 | 2.421875 | 4737.4194 | 4736.2337 |
| 318 | 4740.2419 | 96,869 | 2.09375 | 2.4375 | 4736.6398 | 4735.4758 |
| 317.75 … 316.25 | 4740.03 … 4738.76 | 107,629 | $\ge2.117$ | $\le2.406$ | $\le4736.21$ | $\le4734.98$ |
| 316 | 4738.5484 | 385,924 | 1.875 | 2.5625 | 4735.3226 | 4734.2802 |
| 315.75 … 314.25 | 4738.34 … 4737.07 | 846,053 | $\ge2.117$ | $\le2.383$ | $\le4734.54$ | $\le4733.32$ |
| 314 | 4736.8548 | 1,056,365 | 1.90625 | 2.46875 | 4733.5753 | 4732.5156 |
| 313.75 … 312.25 | 4736.64 … 4735.37 | 1,791,337 | $\ge2.101$ | $\le2.367$ | $\le4732.86$ | $\le4731.64$ |
| 312 | 4735.1613 | 1,771,323 | 1.84375 | 2.625 | 4731.9892 | 4730.9643 |

(full table per level: `famA_table.log`). Over the whole family $\omega_5\in[1.84375,\,2.625]$.

**[computed] Family B** (3-blind lifts, 392 partitions at 4735.1613): $\omega_5\in\{1.84375,1.875,1.9375\}$, $K\le4731.99$.

**[computed] Annealing on $K$** (`kclimb`, a weak annealer, 12 random starts and 9 starts at family A members; superseded by the designs agent's runs): random starts reach $K_6=4732.15$ ($h=4735.16$, $\omega_5=1.75$); starts at family A members return to $K_6=4741.6667$ and never exceed it.

**A priori [proven + computed].** Let $\mathcal K_6(Q)>\frac{14225}3$. Then $13440H_5(Q)>4741.67+\frac{160}{93}\omega_5(Q)$; the best hyperplane restriction $Q|_T$ has $13440H_4>4741.67$ (hyperplane average), and $\omega_5(Q)\ge\omega_4(Q|_T)$ (Theorem 1). Every $d=4$ partition above 4740 has $\omega_4\ge\frac12$ (`list_omega4.py` on the literature agent's list of 4,451 orbits; the minimum $\frac12$ occurs at level 4760, the list above 4760 has $\omega_4\ge\frac{13}{16}$). So $13440H_5(Q)>4742.52$: only partitions above 4742.52 can compete (in family A: the three top levels), and they would need $\omega_5<1.141$ at 4743.63 and $\omega_5<0.649$ at 4742.78, against the observed minima $2.109$ and $2.195$.

**Conjecture.** For every $D\ge6$, $\max_Q\big[13440H_5(Q)-\kappa_D\,\omega_5(Q)\big]=\frac{147105}{31}-\frac{17}8\kappa_D$, attained by optimal 2-blind lifts with $\omega_5=\frac{17}8$ (58 orbits; one representative, 6 blocks: `0 4 0 4 0 5 1 6 4 6 4 6 1 6 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 0 2 0 2 0 2 0 2 0 2 0 2 0 2 0`). This would follow from: (i) $\max H_5=\frac{1401}{3968}$, (ii) every optimal $Q$ has $\omega_5\ge\frac{17}8$, (iii) no $Q$ with $13440H_5<4745.32$ has a smaller $\omega_5$ by the required margin. Conjectured end points:

| run parameter | conjectured $\max\mathcal K$ (units) | as a bound on $V_2$ |
|---|---|---|
| $\Gamma=224$ (plain $H_5$) | $\frac{147105}{31}=4745.3226$ | $\frac{1401}{3968}=0.3530746$ |
| $\Gamma=\frac{832}3$ ($D=6$) | $\frac{14225}3=4741.6667$ | $\frac{2845}{8064}=0.3528026$ |
| $\Gamma=\frac{110624}{381}$ ($D=7$) | $\frac{1806235}{381}=4740.7743$ | $\frac{361247}{1024128}=0.3527362$ |
| $\Gamma=\frac{589}2$ ($D\ge10$) | $\frac{2351283}{496}=4740.4899$ | $\frac{783761}{2222080}=0.3527150$ |
| $\Gamma=\Gamma_{10}$ | $\frac{44959867619}{9484233}=4740.4854$ | $0.3527147$ |
| limit $D\to\infty$ | $\frac{147105}{31}-\frac{17}8\kappa_\infty=4740.4808\ldots$ (irrational, Section 3) | $0.3527143$ |

So the trick moves the end point of the $d=5$ ladder from $0.353075$ to $0.352715$ ($-4.83$ units), and every intermediate threshold by 2.3 to 5.7 units.

## 7. A real $d=6$ search: what it needs

**[computed] Shape of the known optima** (`dval` on the 32 partitions of `designs/partitions/affine_d6.json` and on $P_6$, all with $H_6=\frac{45}{128}=4725$): every one has 48 hyperplanes at $4745.32$ and 3 low ones ($4535\ldots4573$); the other 12 are all at $\frac{146790}{31}=4735.16$ for 19 of the 33 partitions, and 4 at $4735.16$ plus 8 at $\frac{293475}{62}=4733.47$ for the remaining 14 (corrected after the independent check); hyperplane average $4733.87$ to $4735.16$; $\omega_6=4.375$ to $5.0625$; refined average $4726.29$ or $4726.45$. So (F2) is within 1.3 to 1.45 units of the truth at the $d=6$ optimum: the hyperplane method itself would be sharp enough. The largest $\omega_5$ of a restriction is $3.45$ to $3.75$ (attained on the three poor hyperplanes); the top-level restrictions have $\omega_5=2.125$ to $2.4375$. ($P_7$: $H_7=4714.46$, refined average $4715.34$, $\omega_7=10.2$.)

**[proven] Roots.** Let $P$ be a partition of level 6 with $13440H_6(P)>\tau_6$ and $\mathcal K_6(Q)=13440H_5(Q)-\frac{160}{93}\omega_5(Q)$. By Theorem 2 the average over the 63 hyperplanes of $\mathcal K_6(P|_T)$ exceeds $\tau_6$. Hence a gluing search may take as root the hyperplane with the largest $\mathcal K_6$, and it needs the **complete** list of pair-free $d=5$ partitions $Q$ with $\mathcal K_6(Q)>\tau_6$ (roots; hyperplanes outside the list have $\mathcal K_6\le$ floor). The list is closed under $G_5$ (order 639,959,040).

**[computed] Size of that list inside family A** (lower bounds for the true list; `famA_table.py`; where two numbers are given the count lies between them, the histogram of $\omega_5$ having bins of width $\frac18$):

| $\tau_6$ | family A orbits with $\mathcal K_6>\tau_6$ | levels involved |
|---|---|---|
| $\ge4741.67$ | 0 | (Section 4 suffices; no $d=6$ engine) |
| 4741 … 4740.5 | 1,161 | 4745.32 |
| 4740 | 1,161 … 1,185 | + first orbits of 4743.63 |
| 4739 | 4,605 … 4,741 | 4745.32, 4743.63, 4742.78 |
| 4738 | 17,799 … 34,730 | down to 4741.94 |
| 4737 | about 49,500 | down to 4741.09 |
| 4736 | about 146,000 | down to 4740.24 |
| 4735 | 231,000 … 250,000 | down to 4739.2 |
| 4733 | 1.46 … 1.97 million | down to 4737 |
| 4731 | at least 6.08 million (family A list ends at 4735.16) | down to 4735.16 |
| 4725 (the optimum) | not computed; needs levels down to about 4728.6 | |

Each orbit has up to $6.4\cdot10^8$ images. Partitions outside family A are not counted; the best partition that is not 2-blind found by the designs agent's targeted attacks has $H_5=\frac{699}{1984}$, i.e. 4735.16 units (`designs/tests/REPORT.md`), the level of family B.

**What the $d=5$ runs would have to deliver.** Completeness of the list $\{Q:\mathcal K_6(Q)>\tau_6\}$ is a $d=5$ run of Section 4 with threshold $\tau_6$ that returns all leaves. For $\tau_6<4741.67$ this is a run *below* the conjectured $d=5$ end point: it must enumerate the plateau of optimal partitions (1,161 orbits, $9.2\cdot10^9$ labelled, in family A alone) and prove that nothing else exists. That is the full solution of $d=5$ at its optimum. The present runs are at thresholds 4755 to 4762, where the engine already has $7.5\cdot10^5$ pair roots.

**[estimate] Cost of the $d=6$ search itself**, once such a list exists: second hyperplanes are list members agreeing with the root on a common $d=4$ instance (30 labels), for each of the 31 such instances; a pair root has 47 of 63 directions placed (16 free: a coset of a 4-space), $k\approx8$ to $14$ blocks, one oscillation sweep costs $2^{k-1}\cdot63\cdot64$ operations (0.1 to 10 ms). With 1,161 root orbits ($\tau_6\approx4740.5$) this is $10^5$ to $10^7$ pair roots, hours to days on 30 cores, for a gain of about 1 unit over Section 4 (the pair-root oscillation bound replaces $\omega_5(\text{root})$). Every further unit of $\tau_6$ multiplies the root list by 3 to 10 (table). The optimum 4725 needs both the 12 hyperplanes at 4735.16 and good caps for the three poor hyperplanes (4535 to 4573); with caps at a list floor of 4735 the averages cannot go below about 4735 at all, so a direct node bound (additive penalties at level 6) would have to carry the search. I see no way to reach thresholds below about 4739 with the present method, and nothing below 4741.67 before the $d=5$ plateau is certified.

**Assessment.** $d=6$ proper is out of reach now. The realistic $d=6$-type gain is Section 4 (same engine, $\Gamma>224$), with end point $0.352715$ instead of $0.353075$. Nothing has to be recorded during the $d=5$ runs for a later $d=6$ search, except that leaves should print the exact $\omega_5$.

**Blind completions [proven].** (a) Every 2-blind partition of level 6 has $H_6\le\frac{45}{128}$ (`structure/construction.md` Theorem 4 with $\mathrm{ext}_4=\frac{358}{1024}$, which follows from the verified $\max H_4=\frac{57}{160}$). (b) Let $\Pi$ be an affine plane of the point space with direction space $\Delta$, and $t\notin\Delta$. If $P$ is blind with respect to $\Pi$ then $P|_{t^\perp}$ is blind with respect to the image of $\Pi$ in the quotient by $t$ (the classes of $P|_{t^\perp}$ are the traces of the classes of $P$). Conversely, if $t_1,t_2$ are linearly independent modulo $\Delta$ and the restrictions of $P$ to $t_1^\perp$, $t_2^\perp$, $(t_1+t_2)^\perp$ are blind with respect to the images of $\Pi$, then $P$ is blind with respect to $\Pi$.
*Proof of the converse.* A class is $C=\{(a,b):a\in a_0+N,\ b=b_0+(a-a_0)\cdot q\}$ with $N=\Delta^\perp$, $q\in\Pi$. The map $N\to\mathbb F_2^2$, $\nu\mapsto(\nu\cdot t_1,\nu\cdot t_2)$ is onto because $t_1,t_2$ are independent modulo $\Delta=N^\perp$. So each pattern $(a\cdot t_1,a\cdot t_2)\in\{00,01,10,11\}$ occurs in $C$; labels with pattern $00$ or $01$ lie in $\Lambda(t_1^\perp)$, with $00$ or $10$ in $\Lambda(t_2^\perp)$, with $00$ or $11$ in $\Lambda((t_1+t_2)^\perp)$. The three traces of $C$ are each inside one block and all contain the labels of pattern $00$; so $C$ is inside one block. $\square$
So in a level-6 search with $\tau_6\ge4725$ a completion in which three such hyperplanes are blind lifts over a common plane can be discarded. This does not remove any root: a completion of a blind root need not be blind, and I found no closed-form bound for the non-blind completions of a blind root (it would be a restricted form of the blindness lemma of `reductions/blindness-notes.md`, whose open pieces are (K) and the mixed case).

## 8. Can the trick be pushed further with the same engine?

Short answer: by more levels (already included: $D=10$ instead of $D=6$ moves the end point by another 1.18 units), not by a sharper inheritance.

**(a) One level down inside the engine: nothing to gain [proven].** $\omega_5(P)\ge\omega_4(P|_T)$ for every hyperplane $T$ is Theorem 1 at level 5. The engine's $\mathrm{OscLB}$ already contains it: at a root it is at least $\omega_4(\text{root})$ and at a pair root at least $\max(\omega_4(P|_{T_{16}}),\omega_4(P|_{T_1}))$, because the views of the complete hyperplanes and of their frames enter the minimum over $W$ (L6(c)). Rewriting the node test with caps on $h_T-\gamma\,\omega_4(P|_T)$ instead of $h_T$ and no oscillation term is weaker than the present test: $\sum_T\lambda_T\,\omega_4(P|_T)\le\max_T\omega_4(P|_T)\le\mathrm{OscLB}$ for any weights $\lambda$.

**(b) Tables for $|D(U)\cap W|$ in terms of the 4-dimensional piece $W\cap T$: nothing to gain [proven].** For a hyperplane $W\ne T$ of level 6 and $W'=W\cap T$: $g_W=g_{W'}+\sum_{a\in W\setminus T,\ a\text{ active}}\pm\chi_a$. If no direction of $W\setminus T$ is active, $g_W=g_{W'}$ exactly, so every lower bound for $\mathrm{osc}_W(U)$ that is valid for all states of the 16 directions of $W\setminus T$ is at most $\mathrm{osc}_{W'}(U)$ (in the language of `structure/pruning-bounds.md`: the envelope of mosc over the unplaced directions satisfies $\min_E\mathrm{mosc}(S\cup E)\le\mathrm{mosc}(S)\le\mathrm{osc}_{W'}$). An improvement must therefore use *how often* outside directions are active, i.e. pair-freeness (each direction outside $T$ is active with probability exactly $\frac12$), and the way the completion correlates this activity with the keep pattern of $P|_T$.

**(c) Sharper inheritance from one restriction: at most 1.3 units, not recommended [computed].** The best possible statement of this kind is $\omega_6(P)\ge\Omega(P|_T)$ with $\Omega(Q):=\inf\{\omega_6(P):P\text{ pair-free of level 6},\ P|_T=Q\}$; it gives $\max H_6\le\max_Q[H_5(Q)-\beta_6\,\Omega(Q)]$. Upper bounds for $\Omega(Q)$ by annealing over the placements of the 64 outside labels (`comp6.cpp`, exact evaluation of every reported completion):

| $Q$ | $\omega_5(Q)$ | smallest $\omega_6$ found over completions | $13440H_6$ of that completion |
|---|---|---|---|
| the conjectured maximiser of $\mathcal K$ (Section 6, 6 blocks) | 2.125 | 2.84375 (two seeds) | 4215, 4152 |
| `affine_d5[3]` (6 blocks) | 2.1875 | 3.0 | 4293 |
| $P_5$ (8 blocks) | 2.4375 | 3.15625 | 4238 |

So $\Omega(Q)-\omega_5(Q)\le0.72$ for the maximiser: the end point for $D=6$ could move from 4741.67 to no lower than 4740.43 (1.24 units), and proving it would need, at every leaf of the $d=5$ search, a certified lower bound for a minimisation over all placements of 32 outside directions. The completions with small $\omega_6$ have $H_6\approx4150$ to $4450$: small $\omega_6$ and large $H_6$ exclude each other, but only through the values of the other hyperplanes, which a functional of one restriction cannot see.

**(d) Two restrictions.** Using $\omega_6(P)\ge\mathrm{OscLB}(P|_T\cup P|_{T'})$ for two hyperplanes is the pair-root step of a real $d=6$ search and needs the complete $d=5$ list of Section 7.

**(e) Where the remaining loss is.** For the known $d=6$ optima: hyperplane average 4733.9 to 4735.2 against the maximum 4745.32 (about 11 units, lost by Theorem 2 when the average is replaced by the maximum), and $\frac{160}{93}(\omega_6-\omega_5)\approx4$ units from the inheritance. Both are properties of the whole level-6 partition (three poor hyperplanes, twelve at 4735.16); neither is visible from one $d=5$ restriction.
## 9. Files (`reductions/d6-code-logs.zip`)

- `dval.cpp`: exact evaluator for one partition of level $d\le7$: $H_d$, the $m-1$ hyperplane values, $\omega_d$, and $\omega_{d-1}$ of every hyperplane restriction; `known.txt`, `known_short.log`, `known_full_d5.log`, `known_full_d6.log` (designs' partitions and $P_3,\dots,P_7$).
- `randtest.py`, `randtest2.py`, `randtest.log`: tests of (F2) and Theorem 1.
- `komega.cpp`: exact $H_5$ and $\omega_5$ for lists of $d=5$ partitions (OpenMP); `komega_famA_312.out` (per level: counts, $\min/\max\omega_5$, histogram, a minimiser), `famA_table.py`, `famA_table.log`; `scan_famA.py`, `scan_famA.log` (top three levels, exact fractions); `famB_omega.log`.
- `rung4.py`, `rung4.log`: Section 5. `list_omega4.py`, `list_omega4_F4740.log`: exact $\omega_4$ of the 4,451 orbits above 4740 (input: `literature/d4-lists-orbits.zip`).
- `constants.py`, `constants.log`: Section 3.
- `kclimb.cpp`, `kclimb_*.log`: annealing on $K$.
- `comp6.cpp`, `comp6_*.log`, `run_comp6.sh`: Section 8(c).

Reproduction: `g++ -O2 -march=native -o dval dval.cpp; g++ -O2 -march=native -fopenmp -o komega komega.cpp`; `predict 3 79872 79872 famA_reps_312.txt` (structure agent's program, 1 minute, 795 MB); `./komega famA_reps_312.txt` (4.5 minutes on 4 cores); `python3 rung4.py` (needs `orb_S104.txt` from `structure/code-and-data.zip`).
