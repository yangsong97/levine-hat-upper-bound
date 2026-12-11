# Check of Theorem P (plateau nodes), of Proposition C1 and Corollary C2 (displaced class labels), and two version notes

Author: Verifier 2. Version 2 (2026-11-12, 15:00 UTC; version 2 adds Section 4 on `reductions/rule-P-record.md` and nothing else; version 1: 14:40 UTC). Units $\frac1{13440}$. All computations exact (my evaluator, fractions). Programs and logs: `verification2/theorem-P-C1-check-code.zip`.

| text | version | sha256 |
|---|---|---|
| `structure/plateau-exact.md` | 2 | 9ef9d4cade310997c88bc4c2af2521c96eabc930f15a119ed0095b28eafa5751 |
| `structure/census-below-4724.md` | 1 | 4189ce7ec22ed5e9149055acbf2c5b513f2dd286cfe656e2519a1513800823f3 |
| `reductions/level7-w2.md` | 2 | 1100a8727d3327bbf9c0663367310f674909d9d8dbd9665d8ca498c88964f95c |
| `structure/theorem-E.md` | 2 | 43159eb95e19acf0871e89557c1bbfc3b3b0a495140fcb6184ed8465c139e144 |

## 0. Verdicts

| item | verdict |
|---|---|
| Theorem P of `plateau-exact.md` (Sections 1, 2) | **VERIFIED as a proof**, given $\max H_4=\frac{57}{160}$ over all partitions of level 4 (not checked by me). Also tested exactly with my own program: no violation, equality where claimed, the four sharp values attained. |
| Proposition C1 of `census-below-4724.md` (Section 2), with the facts (T1) to (T4), (S) | **VERIFIED as a proof**; the facts about a top verified by my own enumeration; exact test with my own program. |
| Corollary C2 | **VERIFIED as a proof**, given $\max H_5=\frac{1401}{3968}$ over pair-free partitions (run A; not checked by me) and Theorem O (checked earlier: $\omega_5\ge\frac{27}{16}$ for pair-free top-blind partitions). Arithmetic recomputed. |
| `level7-w2.md` version 2 against version 1 | differences read: no statement and no number changed; **my verdict on version 1 carries over.** |
| `theorem-E.md` version 2 against version 1 | differences read: Sections 4 and 7 only; the new numbers of Section 7 recomputed; **my verdict on version 1 carries over.** |

Not checked: Sections 3 and 4 of `plateau-exact.md` beyond the statement of Theorem P (rule (R) at the plateau nodes, the QD and UV counts, the level-7 remark); everything in `census-below-4724.md` except Proposition C1 and Corollary C2 (the counts of kind D by floor, Propositions C3 and C4, the lists, the closures).

## 1. Theorem P

Statement: all class labels of a plane of level 6 in three blocks as a top says, except a set $L$ of at most 8 defect labels, each in a block other than its home block. Then $\mathbb E\max\hat f_U\le24+\sum_{l\in L}\kappa_l+\frac14\mathbb E\max\hat f_{P'}$, with equality for $|L|\le1$, and $13440H_6(P)\le4440+800H_4(P')+\frac{160}3\sum\kappa_l\le4725-\frac{20}3|L|$.

Steps re-derived.
- (a) A complete class sums to $16\,[\eta=0]\,q_\kappa(\xi)$. Correct.
- (b) The six classes are the six pairs of points of the plane; classes of the same type are complementary pairs; a block of a top consists of two pairs with one common point, and the 8 tops are the 8 decompositions $\{s_iq,\,s_is_{i+1}\}$, $i\in\mathbb Z/3$. For one kept block $Q_z=(2,0,0,-2)$ at $(s_i,q,s_{i+1},s_{i+2})$, for two kept blocks $\{i,i+1\}$ the value 2 is at $s_{i+1}$. Correct (by hand).
- (c) The decomposition with $\delta_l=y_l-z_{h(l)}$. Correct.
- (d) For a non-constant pattern the maximum is attained at $(\xi^*_z,0)$: there the value is at least $32-d'+g_U(0)$, at the other points of the plane at most $d'+g_U(0)$, off the plane at most $d'+g_U(0)+16$ (8 of the 15 sub-directions change sign, each contributes at most 2). $32-d'\ge16+d'$ is exactly $d'\le8$. Correct.
- (e) Constant pattern: $\max\le\sum|\delta_l|+\max_\eta g_U$, with equality for one defect because its label takes both signs along $\xi$ for every $\eta$. Correct.
- (f) $\mathbb E[1_{z\ne000,111}\,g_U(0)]=0$: every sub-label is kept together with a non-constant pattern with probability $\frac38$, whether it lies in a top block ($\frac12-\frac18$) or not ($\frac12\cdot\frac68$), and the two labels of a direction have opposite values. Given a constant pattern the kept sub-labels are a random kept set of $P'$. Linearity of the expectation suffices; no independence between defects and sub-labels is used. Correct.
- (g) The constants, by hand with (b): for a destination outside the top the six signs $(1-2z_h)\,s_l(\xi^*_z)$ are $-1,-1,-1,+1,-1,-1$ for a label of the class $\{s_h,q\}$ and $-1,+1,-1,-1,-1,-1$ for the class $\{s_h,s_{h+1}\}$: sum $-4$, $\kappa_l=-\frac4{16}+\frac18=-\frac18$. For a destination $X_j$: class $\{s_h,q\}$, $j=h+1$: sum $-4$, $\kappa=-\frac12$; $j=h+2$: sum $-2$, $\kappa=-\frac14$. Correct.
- (h) $\frac{160}3\big(24+\frac14\cdot60(H_4-\frac14)\big)+3360=4440+800H_4$; with $H_4\le\frac{57}{160}$ and $\kappa_l\le-\frac18$: $4725-\frac{20}3|L|$. Correct.

Own exact test (`thmP_own.py`; $\kappa_l$ computed from its definition, $H_6$ and $H_4(P')$ by my evaluator): 1,500 random partitions with the hypothesis, $|L|$ from 0 to 8, destinations inside and outside the top, sub-labels anywhere: **0 violations**; equality in all 136 cases with $L=\varnothing$ and all 423 with one defect; for $|L|\ge2$ 382 equalities and 559 strict inequalities; the only values of $\kappa_l$ are $-\frac18$ (outside the top) and $-\frac14$, $-\frac12$ (another top block). Sharp values, with $P'$ a level-4 optimum and no sub-label in a top block, for all 8 tops and all 96 labels: no defect 4725; defect in a new block $\frac{14155}3$ (768 of 768); defect in another top block $\frac{14135}3$ (768) or $\frac{14095}3$ (768).

## 2. Proposition C1 and Corollary C2

**Facts.** (T1) to (T4) follow from the structure of a top in Section 1 (b) (with the sign convention $l(x)=(-1)^{a\cdot x+b}$ the point $x^*$ is the point where the pattern function of the complementary pattern is 2); I also verified them by enumeration for the 8 tops (`c1_own.py`: 16 of 16 constant patterns, 48 of 48 non-constant, 48 of 48 (top, class)). (S): $\sum_{x'}s^2=8\sum d^2\le224$, so $(\max s-\min s)^2\le448$, and $s$ is even: oscillation at most 20. Correct.

**$\Phi$.** Non-constant pattern: the maximum of $T^D$ is at $x^*$ because $32-2k\ge20+2k$ for $k\le3$; constant pattern: $\max T^D\le\max s+2k$, with equality for one label moved outside the top. Expectations: destination outside the top: $-\frac12+\frac14$; destination $X_j$: $-1$ or $-\frac12$ by (T4). Correct, and exact in (a) and (b).

**$\omega$.** For a non-constant pattern $\min_t\operatorname{osc}v^A_t=2\operatorname{osc}s\le40$, attained at $t=(0,t^*)$, and every other $t$ has oscillation at least 64; for $D$ the correction $q_t$ has mean zero along $x''$ for every $x'$, so it cannot lower the oscillation where $v^A_t$ depends on $x'$ only, and elsewhere the oscillation is at least $64-8k\ge40$. Constant pattern: the same argument for every $t$. So $\omega_5(D)\ge\omega_5(A)$. In case (a) the minimum grows by 8 exactly when $c_l\ne0$ and $a_l\cdot t^*=0$ (probability $\frac12\cdot\frac14$), and is unchanged on constant patterns (a $t$ with $a_l\cdot t=1$ exists for every $t'$): $\omega_5(D)=\omega_5(A)+\frac18$. Correct.

**Numbers.** $\frac{1680}{31}\cdot\frac14=\frac{420}{31}$; $\frac{420}{31}+\frac{141}{62}\cdot\frac18=\frac{6861}{496}$. Corollary C2: $A$ is pair-free (the partner of a class label lies in the class of the same type and opposite value, which belongs to another pair of the top); $\frac{13440\cdot1401}{3968}=\frac{147105}{31}$; $\frac{147105}{31}-\frac{840}{31}=\frac{146265}{31}$; $\frac{146265}{31}-\frac{141}{62}\cdot\frac{27}{16}=\frac{4676673}{992}=4714.388$. All as stated.

**Own exact test** (`c1_own.py`, my evaluator for $H_5$ and $\omega_5$): 200 random top-blind partitions (random plane, top, sub-labels; pair-free or not). (a) 1,200 moves of one class label into a block outside the top: $13440H_5$ lower by $\frac{420}{31}$ and $\omega_5$ higher by $\frac18$ in all 1,200. (b) 800 moves into another top block: $-\frac{1680}{31}$ with $\omega_5$ unchanged (401) or $-\frac{840}{31}$ with $\omega_5$ higher by $\frac14$ (399). (c) 1,200 moves of two or three labels: $13440H_5$ lower by at least $\frac{420}{31}$ per label and $\omega_5$ not lower, in all 1,200.

## 3. Version notes

**`reductions/level7-w2.md`, version 2.** Differences from version 1: the header; in Lemma R2$_7$ the proof by four reference configurations with the transitivity argument (the remark of my report; the argument is correct: $w_1=w_0+s$, $s\in\{u,v,u+v\}$, gives the three sub-types of B; $GL(7,2)$ is transitive on independent quadruples and triples; the maps have $\varepsilon=0$ and preserve the classes and the top); in the proof of Proposition AV the reference to Corollary R1 with its input $\max H_4$; three rows of the input table; the file list (new version of `theoremR_check_d.py`, not rerun by me; my own program for Lemma R2$_7$ does not use it). No statement and no number is changed. The verdict of `verification2/level7-w2-check.md` holds for version 2.

**`structure/theorem-E.md`, version 2.** Differences from version 1: the header, the last item of Section 4 and the paragraph on the explicit partition in Section 7. Its new numbers recomputed (`expl_v2.py`): $K_5=\frac{1173051}{248}$ on $T_4$ and $T_7$, $\frac{4692909}{992}$ on $T_3$, at most $\frac{4681701}{992}$ (attained) on the 12 restrictions without a kind, $\frac{4686459}{992}$ on the 48 restrictions of kind E. The verdict of `verification2/theorem-E-check.md` holds for version 2.

## 4. `reductions/rule-P-record.md` (version 1, sha256 a8c521ae2455919a481cfbe87b0b31823cb16729febdf8ecf8ecda366ec8a7fe): added in version 2 of this report

| item | verdict |
|---|---|
| Proposition P-leaf (Section 1) | **VERIFIED as a proof**, given Theorem P. |
| The tree statement of Section 4 (exempt leaves; rule (S) included) | **VERIFIED as a proof.** |
| $k_l=1$ outside the three home blocks, $2$ or $4$ in another home block, and the two formulas for $k_l$ | **agree with step (g) of Theorem P** ($k_l=-8\kappa_l$): by hand and by my own computation. |
| Test vectors V1 to V11 | reproduced with my own implementation of the rule (written from Sections 1 to 3, not from `rule_p.py`). |

Not checked: `rule_p.py` and `rule_p_test.py` as code (I did not run them), Sections 7 and 8 (the comparison with the designs agent's test, advice for generators), the two thresholds of stage A. No checker of mine implements the record yet.

**The constants.** In step (g) of Theorem P, $\kappa_l=\frac1{16}\sum_z(1-2z_m)s_l(x^*_z)+\frac18$ for a destination outside the top and $\kappa_l=\frac18\sum_z(z_j-z_m)s_l(x^*_z)$ for the home block number $j$; multiplied by $-8$ these are the two formulas of the note. By hand (structure of a top as in Section 1 (b) above): a label of the class $\{s_m,q\}$ has $k=4$ in $X_{m+1}$ and $k=2$ in $X_{m+2}$; a label of the class $\{s_m,s_{m+1}\}$ has $k=2$ in $X_{m+1}$ and $k=4$ in $X_{m+2}$; $k=1$ outside. So each of the values 2 and 4 occurs for half of the (class, block) pairs, as the note says. Form of Theorem P used in the note: $4440+800H_4(P')+\frac{160}3\sum\kappa_l\le4725-\frac{20}3\sum k_l$: correct.

**Proposition P-leaf.** With $|L_\nu|+|F|\le8$ each of the three home names holds at least $32-8=24$ placed class labels, so the three names are three different non-empty blocks of the node and of every completion; a placed class label is in its home block in $P$ iff it is in the node, and a placed defect lies in $X_j$ in $P$ iff it lies in the home block number $j$ in the node, so its $k_l$ is the same; hence $L(P)=L_\nu\cup\{l\in F$ not at home in $P\}$, at most 8 labels, and Theorem P gives (i), (ii) (every $k_l\ge1$) and (iii) (the definition). Correct. The three verdicts follow: B from (i); E from (ii) and (iii), where for $F\ne\varnothing$ the condition $\frac{14155}3\le\theta$ is exactly what (ii) needs with $K=0$. A home name that does not occur among the placed labels is rejected by the count $|L_\nu|+|F|\le8$, so the checker needs no separate test for it.

**Section 4.** Induction over the tree as for the present statement: (F) covers every pair-free completion by a child; (D), (R) and (P) with verdict B give $13440H_6\le\theta$; at an exempt leaf every completion above $\theta$ is 2-blind with the top of the record. Rule (S) remains sound because the property "every pair-free completion of the node with $13440H_6>\theta$ is 2-blind with a top" depends on the node only and is invariant under $G_6$ ($H_6$ is invariant; a map of $G_6$ sends planes to planes, classes to classes, pairs of classes of different types to such pairs, the exchange included). Correct.

**Own computation** (`rulep_own.py`). (1) The 22 statements of Section 6 about V1 to V11 (verdict, $K$, leaf bound at each threshold named; the blk lines are read from the text): all reproduced. (2) 60 planes, all 48 home strings, every (class, destination): $k=1$ outside (17,280 cases), $k=2$ (17,280) or $4$ (17,280) inside, and $k=-8\kappa$ with $\kappa$ computed from its definition in step (f) of Theorem P in all of them. (3) Against exact values: reference plane, all 48 home strings, the residual a level-4 optimum, one class label displaced into each of the two other home blocks and into a new block: 13,824 partitions, $13440H_6=4725-\frac{20}3k$ exactly in every one ($\frac{14155}3$, $\frac{14135}3$, $\frac{14095}3$: 4,608 each).
