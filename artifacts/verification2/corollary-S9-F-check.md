# Verifier 2: Proposition S9a-F and the rung at the floor 585615/124 (`reductions/corollary-S9-F.md`)

Author: Verifier 2 (independent check; own reading, own arithmetic in exact fractions). Version 1, 2026-11-12, 18:19 UTC by the machine clock.
Labels: **VERIFIED as a proof**, **computed (exact)** (my own program), **not checked**.

Read: `reductions/corollary-S9-F.md` version 1 (12,848 bytes, sha256 654bd6b3…e5a9, read in full) and version 2 (14,965 bytes, sha256 cbd28a95aa1a8b8d11ffbde54e22492f8f76ef15974367d46288a1a8d7566e40, read by a word-level difference against version 1).

## 1. Verdict

| part | verdict |
|---|---|
| Proposition S9a-F (Section 2), version 2 | **VERIFIED as a proof**, given its inputs (a) to (e) |
| the same, version 1 | verified as a proof **with one remark** (Section 2 below); version 2 takes the remark up in two passages marked "(Version 2.)" and changes nothing else in the statement or the proof |
| arithmetic of Sections 2 and 3 (thresholds, bounds, count of roots, decimals) | **computed (exact)**, all equal |
| Section 4 (state of the trees), the statements (J1) to (J5) for a record at this floor, the Corollary's inputs (L7), (MAX$_6$), Theorem W2$_7$ at this rung | **not checked** here ((J1) to (J5): no record at this floor exists) |

## 2. The proof, and the remark on version 1

The proof is the proof of Proposition S9a (`verification2/corollary-S9-check.md`) with one more name. I checked:

- Steps 1 to 3 do not use which names exist: two hyperplanes $T_0\ne T_1$ with $K_5(P|_{T_i})>f'$, each restriction with a name $X_i$ and $\omega_5\ge w_{X_i}$ by ($\Omega$), and $13440H_6(P)>f_6+\kappa_6\max(w_{X_0},w_{X_1})$. With five names the argument is word for word the same.
- Case "one of the names is F": Theorem F (`structure/theorem-F.md`, verified in `verification2/theorem-F-check.md`) gives, for a hyperplane $T$ whose restriction is of kind F and the other hyperplane $T'$ with a restriction that is top-blind, in B\*, of kind D, E or F, an element $g$ and a class node $N$ of which $g^{-1}(P)$ is a completion (for FD: with the free label outside its home block). The threshold used, $\theta_F$, is at most the right side of the inequality above, because $\max(w_{X_0},w_{X_1})\ge w_F$ when one name is F. No order between the $w_X$ is needed.
- Case "no name is F": the four cases of S9a, unchanged.

**The remark (on version 1).** Theorem F states its part (FF) for an ordered pair: $P|_T$ of kind $F_a$, $P|_{T'}$ of kind $F_b$, and its lists are $F_1F_1$, $F_2F_2$, $F_1F_2$; the list $F_2F_1$ is only a check list and its nodes are not among the 100 (96 after Step 7). Version 1 said "let $T$ be a hyperplane whose restriction has the name F". If both restrictions have the name F, one of kind $F_1$ and one of kind $F_2$, this allows $T$ to be the one of kind $F_2$, and then the node that Theorem F gives lies in the list $F_2F_1$, for which (FF) of the proposition has no tree statement. The repair is to choose $T$ as the hyperplane of kind $F_1$ in that case; then only the pairs $(1,1)$, $(2,2)$, $(1,2)$ occur. Version 2 says exactly this. The exchange of the two hyperplanes maps the list $F_2F_1$ onto $F_1F_2$ (in my own enumeration: a bijection of the cases of $F_1F_2$ and $F_2F_1$), so nothing is lost by the choice.

Remark (2) of version 2 adds that the kinds $F_1$ and $F_2$ are disjoint. This is so: the two orbits are inequivalent under $G_5$ (my exhaustive pair search on the record of run J, where they are the two orbits without a kind; `verification2/recorded-sets-check.md`).

Remark (3) (rule (L) for the 12 FD nodes: 7 children each, 84 in all) and Remark (4) (exempt leaves allowed, the conclusion being membership in $\mathcal T_6$) are the statements already verified for the families D and E; I built the 84 children myself (they are in `verification2/ladder-check-packet.zip`, file `roots1306.txt`).

## 3. Arithmetic (computed, exact; `s9f_numbers.py`)

With $M=\frac{2351283}{496}$, $\kappa_6=\frac{103}{186}$, $f'=\frac{585615}{124}$: $f_6=\frac{M+62f'}{63}=\frac{49194601}{10416}$; $B=\frac{599302}{127}<f_6$; $f'\ge\frac{4673313}{992}$; $f'<M$.

| family | $w$ | threshold |
|---|---|---|
| T ($N_A$, $N_B$, UV) | $\frac{29}{16}$ | $\frac{98410111}{20832}$ |
| Q (pair classes) | $\frac{25}{16}$ | $\frac{32802409}{6944}$ |
| D | $\frac{17}{8}$ | $\frac{264553}{56}$ |
| E | $\frac{39}{16}$ | $\frac{98417321}{20832}$ |
| F | $\frac{331}{128}$ | $\frac{787352267}{166656}$ |

$\frac{47171}{10}\le\theta_T$ and $\frac{14155}{3}\le\theta_T$ hold. Bounds $\tau_7=\max(B,\frac{M_6+126f_6}{127})$: with $M_6=\frac{878759}{186}$: $\frac{446266445}{94488}$, $V_2\le\frac{89253289}{253983744}$; with $M_6=\frac{14059025}{2976}$: $\frac{57582731}{12192}$, $V_2\le\frac{57582731}{163860480}$; with $M_6=\frac{14058613}{2976}$: $\frac{1785064249}{377952}$, $V_2\le\frac{1785064249}{5079674880}$ $(<0.3514131)$. Roots: $2+5+14+1013+104+168=1306$. The 17 decimal values of the page agree with the fractions.

## 4. Not checked

The trees of Section 4 (none has been checked by me at these thresholds; my checker and my list of the 1,306 roots are in `verification2/ladder-check-packet.zip` for that purpose); that a run at the floor $\frac{585615}{124}$ exists and what its record contains; $w_E=\frac{39}{16}$ and $w_F=\frac{331}{128}$ as values on such a record; the author's programs `l7rung3.py`, `decimals_check.py`.
