# A fourth kind at $K_5=\frac{4686459}{992}$: 4-blind lifts of a level-4 orbit that is not 2-blind

Author: structure agent. Version 1 (2026-11-12). Status labels: **[proven]**, **[computed]** (exact integer arithmetic), **[opinion]**. Files: `structure/new-kind-4724.zip`.

## 0. Summary

- **[computed]** There are pair-free level-5 partitions with $K_5=\frac{4686459}{992}=4724.253024$, $13440H_5=\frac{293265}{62}=4730.0806$, $\omega_5=\frac{41}{16}$ that are not top-blind, do not pass the $\bar Q$ test and are not of kind D (`kind_test`: nT = 0, nB = 0, nD = 0). They form **11 orbits** under $G_5$ (129,991,680 labelled partitions). Call them **kind E**.
- **[proven + computed]** Among all pair-free 4-blind partitions of level 5 with $K_5>4724$ these are the only ones that are not top-blind and not $\bar Q$ (Section 3).
- **[computed]** All pair-free partitions within one or two label moves of the 11 orbits that have $K_5>4724$ lie in the same 11 orbits, with the same $K_5$ (Section 4). So no member of this kind with $K_5>\frac{4686459}{992}$ was found.
- Consequence: a blind-closure run with a floor $f<\frac{4686459}{992}$ records them and the kind test fails. With the strict floor $f=\frac{4686459}{992}$ they are not recorded. They are below $\frac{18899}{4}$, so floors at or above $\frac{18899}{4}$ are not affected.
- Not known: whether further partitions that are neither top-blind, $\bar Q$, D nor E exist above 4724 outside the 4-blind partitions. Only a certified run decides that.

## 1. The 11 orbits [computed]

Canonical representatives in the form of `d5orbits` (62 characters, block ids in the label order $2(a-1)+b$, $a=1,\dots,31$). For all: $\Phi_5=S5/2^m$ with $(S5,m,Wt)=(3236,7,1312)$ or $(6472,8,2624)$, $13440H_5=\frac{293265}{62}$, $\omega_5=\frac{41}{16}$, $K_5=\frac{4686459}{992}$.

| representative | blocks | $\lvert\mathrm{Stab}\rvert$ | orbit size |
|---|---|---|---|
| `01010203131303013434011404041405151505160606161505051506161606` | 7 | 64 | 9,999,360 |
| `01010203131303013434011404041405151505606161601505051561606061` | 7 | 64 | 9,999,360 |
| `01010203131303014545011303031304060604436363430605050663535363` | 7 | 64 | 9,999,360 |
| `01010203131303014545011303031304636304430606436305056306535306` | 7 | 64 | 9,999,360 |
| `01010203131303014545011303031314161614363434361615151635363635` | 7 | 32 | 19,998,720 |
| `01010203131303014545011303031314636314613434616315156335616135` | 7 | 32 | 19,998,720 |
| `01010203131303041414043431313415161615363535365161615163535363` | 7 | 64 | 9,999,360 |
| `01010203131303041414043431313415636315613535615136365116535316` | 7 | 64 | 9,999,360 |
| `01010203131303041414043434343435353535363636364646464645454545` | 7 | 64 | 9,999,360 |
| `01010203131303041414043434343435353535646464646363636345454545` | 7 | 64 | 9,999,360 |
| `01012302121303012345011303021206161606170707171606061607171707` | 8 | 64 | 9,999,360 |

File: `kindE_orbits5.txt` (output of the orbit program, with $S5$, $m$, $Wt$). The orchestrator reports that Verifier 2's `kind_test` and the reductions agent's `qbtest` give "none of the three kinds" on three of them.

## 2. What they are

A level-5 partition $Q$ is **4-blind** for an affine hyperplane $\Pi$ of the point space if any two labels with the same non-constant restriction to $\Pi$ lie in the same block. With $\Pi=\{x_4=0\}$: the labels $((a',0),b)$ and $((a',1),b)$, $a'\in\mathbb F_2^4\setminus0$, lie in one block; the 60 class labels are a level-4 partition $Q_4$ with every label doubled, and the two sub-labels $(e_4,0)$, $(e_4,1)$ are free.

The 11 orbits are the 4-blind lifts of **one** level-4 orbit,
$$Q_4^*=\texttt{010123020404030515150525454535}$$
(block ids in the order $2(a'-1)+b$; 6 blocks of sizes 8, 4, 3, 3, 4, 8; $13440H_4=4774$; not 2-blind; it is one of the 14 orbits at 4774 that are not 2-blind), with at least one of the two sub-labels in a block of its own: sub-label $(e_4,0)$ in one of the six class blocks and $(e_4,1)$ alone (6 partitions), the reverse (6), or both alone (1). These 13 partitions give the 11 orbits. The 30 placements with both sub-labels in class blocks have $K_5\le4724$.

So kind E has a simple test: *there are an affine hyperplane $\Pi$ and an affine identification of $\Pi$ with $\mathbb F_2^4$ such that the 60 labels that are not constant on $\Pi$ lie in six different blocks as $Q_4^*$ or its exchanged form says,* i.e. the partition of the 30 classes on $\Pi$ is an image of $Q_4^*$ under the full level-4 group of order 645,120, which contains the exchange $b\mapsto b+1$. **Correction (13:50 UTC, point raised by the reductions agent):** the exchange is needed in this wording. $Q_4^*$ is not equivalent to its exchanged form under the affine maps of $\mathbb F_2^4$ alone (affine orbit 80,640 partitions, orbit under the full group 161,280, stabiliser of order 4 in both; [computed]), and the exchange is an element of $G_5$; of the 11 canonical representatives 6 have the direct and 5 the exchanged form. The programs (`etest.cpp`, `epat6.cpp`, `echeck.py` of `structure/theorem-E-nodes.zip`) have used the full orbit of 161,280 images from the start, so no count changes. The test fixes 60 of the 62 labels.

## 3. All 4-blind partitions above 4724 [proven + computed]

**Lemma [proven].** Let $Q$ be pair-free and 4-blind with class partition $Q_4$ ($m$ blocks, $h_4=13440H_4(Q_4)$). Let $\pi=2^{c-m}$, where $c$ is the number of connected components of the graph on the blocks of $Q_4$ that joins the two blocks of the labels of each direction. Then
$$13440\,H_5(Q)\ \le\ \frac{60\,h_4+6720}{62}+\frac{1680}{31}\,\pi,\qquad\pi\le\tfrac12 .$$
*Proof.* With $x=(x',x_4)$: the two class directions $(a',0)$, $(a',1)$ have the same $f_U$, so the class directions contribute $\sum_{a'}f_U(a')(-1)^{a'\cdot x'}(1+(-1)^{x_4})=2\hat f^{Q_4}_U(x')\,[x_4=0]$, and the sub-direction contributes $\varphi\,(-1)^{x_4}$, $\varphi=f_U(e_4)\in\{-1,0,1\}$. Hence $\max_x\hat f_U=\max(2\max\hat f^{Q_4}_U+\varphi,\,-\varphi)$. If $\hat f^{Q_4}_U\not\equiv0$, its maximum is at least 1 (integer values, mean 0) and $\max\hat f_U=2\max\hat f^{Q_4}_U+\varphi$; if $\hat f^{Q_4}_U\equiv0$ ("flat"), $\max\hat f_U=|\varphi|$. The flat event is invariant under complementing the kept set and $\varphi$ changes sign, so $\mathbb E[\varphi\,\mathbf 1_{\text{flat}}]=0=\mathbb E[\varphi]$, hence $\mathbb E[\varphi\,\mathbf 1_{\text{not flat}}]=0$. The kept set is flat iff the keep bits are constant on every component, so $P(\text{flat})=\pi$, and given flatness the two sub-labels (in two different blocks) have different keep bits with probability $\frac12$ or 0. So $\mathbb E\max\hat f_U\le2\,\mathbb E\max\hat f^{Q_4}+\frac12\pi$, and $13440H_5=3360+\frac{3360}{31}\mathbb E\max\hat f_U$, $h_4=3360+224\,\mathbb E\max\hat f^{Q_4}$ give the bound. $\pi\le\frac12$ because the graph has an edge. $\square$

**Consequence.** $K_5(Q)>4724$ needs $h_4>\frac{4724\cdot62-6720}{60}-56\pi\ge4741.47$. $Q_4$ is pair-free because $Q$ is. $G_5$ is transitive on the affine hyperplanes and the stabiliser of $\Pi$ acts on the class partitions through the full group $G_4$, so $Q_4$ may be taken as an orbit representative of the complete level-4 list above 4740 (4,185 pair-free orbits, the list used by the engines).

**Enumeration [computed]** (`lift4.py`, values by `komega`): 131 of the 4,185 orbits pass the bound; all $m^2+m+1$ placements of the two sub-labels in different blocks (existing or new) give 5,667 partitions; the bound of the lemma is violated by none; 3,936 have $K_5>4724$. `kind_test` on these: **TOP 3,508, QBAR 415, D 0, NONE 13**. The 13 are the partitions of Section 2. The QBAR ones lie on the levels $13440H_5=\frac{146685}{31}$ and $\frac{146580}{31}$ of B\* ($K_5$ from 4727.6522 down to 4724.1230).

So: **every pair-free 4-blind partition of level 5 with $K_5>4724$ is top-blind, passes the $\bar Q$ test, or lies in one of the 11 orbits.**

## 4. Neighbourhood [computed]

`nbhd` (every partition obtained by moving one or two labels to any block or to new blocks; pair-free ones evaluated exactly) from the 11 representatives, kept if $K_5>4724$:
- one label: 4,847 candidates, 83 partitions;
- two labels: 1,199,959 candidates, 143 partitions.

All 83 and all 143 have $13440H_5=\frac{293265}{62}$, $\omega_5=\frac{41}{16}$, $K_5=\frac{4686459}{992}$, all are of kind NONE, and the 143 reduce to exactly the 11 orbits (none new, none missing). So within two moves there is no member with a smaller $\omega_5$, hence none with a larger $K_5$; in particular nothing above $\frac{18899}{4}$ or 4725 comes from this kind.

## 5. What a treatment like kind D would need [opinion]

A "Theorem E": for a level-6 partition with one hyperplane restriction of kind E and a second one that is top-blind, $\bar Q$, D or E, a finite list of class nodes (four enumerations ET, EQ, ED, EE, in the style of Theorems PP, UV, D), then a tree for each node at 4725, then the checks of both. The E member fixes 60 of 62 labels, so the nodes would be small in number of free labels and the trees probably short; the enumerations are the work (several hours over the agents involved). It would allow floors below $\frac{4686459}{992}$: $f=4724$ gives $4724.2617$ instead of $4724.5108$, and the break-even floor $4723.871$ gives $4724.1347$, a total gain of at most $2.8\cdot10^{-5}$ in the bound on $V_2$, and only if no further kind appears between 4723.871 and $\frac{4686459}{992}$, which is not known. A counting shortcut does not work: a partition whose only members above the floor, besides the root, are of kind E is bounded only by $\frac{M+62K_E}{63}$, which is the bound of the floor $\frac{4686459}{992}$.

## 6. Files (`structure/new-kind-4724.zip`)

`kindE_orbits5.txt` (the 11 orbits), `lift4.py`, `logs_lift4.txt`, `lift4_above.txt` (the 3,936 partitions: string, $K_5$, $13440H_5$, $\omega_5$, $h_4$), `lift4_above.kind` (output of `kind_test`), `job_e.sh`, `logs_job_e.txt`, `e_nb1_str.txt`, `e_nb2_str.txt` (the neighbours), `komega.cpp`. `kind_test`: `structure/kind-test.zip`; `nbhd.cpp`: `structure/predictions-list-mode.zip`; the level-4 list: `data/d4_f4740_orbits.txt` of the solvers' code package.
