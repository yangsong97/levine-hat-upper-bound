# Check of the new rules of the independent engine (`literature/d5-engine.md` version 4, Sections 4.4, 4.5, 4.6, 5.4)

Checker: Verifier 2. Second read of the four sections that are new in versions 7 and 8 of `hsearch`. Everything reported as computed is exact (integers); my test scripts and logs are in `verification2/d5-engine-v4-check-code.zip`.

Read: `literature/d5-engine.md`, 44,874 bytes, md5 `b36b21ca…`. Code read in part: `literature/hsearch8-kit-v1.zip`, `hsearch8.cpp` (sha256 `6f19fccd…9835`, 882 lines) and `mklist3.cpp` (sha256 `625e2cf6…c161`, 78 lines).

## 1. Verdict

| Section | Statement | Verdict |
|---|---|---|
| 4.4 | Weighted split bound, Test C, and the three uses of the table $A_S$ (node, after "declared low" steps, member pre-test) | **VERIFIED** |
| 4.5 | Oscillation table $\varphi_2$ | **VERIFIED** (tables recomputed) |
| 4.6 | Child pre-test with the penalty systems of the parent, Test D | **VERIFIED** |
| 5.4 | Reduced member lists: transforming a prefix by the sign map before the look-up loses nothing | **VERIFIED** |

No error and no gap in the four sections. The code that implements them agrees with the text in the parts I read (Section 4). What I did not check is in Section 6; in particular Sections 3 to 5.2 of the document (the engine's own completeness argument) still have no second-agent report, so a run of `hsearch8` is covered by this report only as far as the four new rules are concerned.

## 2. What was re-derived

**4.4.** The restatement is the integer form of `reductions/split-bound.md` Section 4 (the version I verified in `verification2/split-bound-check.md`; same md5 `13d6eda5…`): $W_z=c\,R_z$, $A_S=\sum_z\max_{t\ne0}[D_t(W_z)-2\cdot\mathbf 1[t\in S]\ell_t(z)]$, $c\,\mathbb E\max\hat f\le\sum_{w\in S}\mathbb E\max g_w+A_S/2^{K+1}$, and (SB) is Corollary 2 there. Checked in addition:

- Units: $13440H_5=3360+\frac{13440}{124}\mathbb E\max\hat f$; $\mathbb E\max g_w=\frac{h_w-3360}{224}=\frac{2N_w}{2^{30}}-15$ (from $30H_4=\frac{15}2+\frac12\mathbb E\max g$).
- Classes. For free directions $F=a_0+V$ the rule "generic hyperplanes with equal or complementary $T_w\cap F$" gives exactly the cosets $w+W$ of Proposition 3. Element counts: 8 free directions: 7 classes of 4 and 1 full hyperplane; 4 free: 3 classes of 8 and 3 full; 2 free: 1 class of 16 and 7 full. So never more than 8 elements and 255 designs, and the covering number is at most 15. The theorem needs only the covering condition, which the program checks directly, so validity does not depend on the classification being right.
- Condition (L) for $\ell_t(z)=\varphi(|D(z)\cap T_t|)$: the half-kept directions of $T_t$ in a completion contain $D(z)\cap T_t$, $\mathrm{osc}\ge\mathrm{mosc}\ge\varphi$, $\varphi$ non-decreasing. The halving of the sweep is right: $W_{\bar z}=-W_z$, $D_t(-W)=D_t(W)$, $D(\bar z)=D(z)$.
- The three uses. (1) Node: the caps of 4.1 bound $h_w$ for every partition of the node. (2) After "declared low" steps: the partitions that remain have these hyperplanes not in the list, so $F_2$ is a valid cap; $A_S$ and $\omega_{\rm node}$ do not change. (3) Member pre-test: a child never merges two blocks of the node, so every partition below a child of $Q$ is a completion of the present node; it has $h_{t_i}=$ value of $Q$, the other caps are valid for it, and $\omega_{\rm node}$ of the present node is a lower bound. The test depends on $Q$ only through its value.

**4.5.** Validity is the argument of 4.1 with another non-decreasing minorant of mosc. The tables are recomputed (Section 3).

**4.6.** For a completion $P$ of the parent and a kept set with pattern $z$ the lemma of 4.3 gives $\max_xc_U\le M_z+\#\{\text{both labels kept}\}+\sum_{a\ \rm active}(1-p_a(z,s_a))$; taking expectations,
$$62H_5(P)\le2^{-K}\sum_zM_z+\tfrac34f-\sum_aL_a(o_a(P)),\tag{$*$}$$
with $o_a(P)$ the placement of the two labels of $a$ relative to the $K$ blocks of the parent. This is the theorem of 4.3 before "minimum over $o$". The two points that make it applicable to a child: (i) a child never merges parent blocks, so $o_a$ is well defined for the directions it places, and a block that is new in the child stays outside the $K$ parent blocks in every completion, so its keep bit is fair and independent of $z$; (ii) $L_a(o)$ depends on the joint law of $z$ and the bits of the two blocks of $a$ only, so new blocks shared with other labels do no harm (linearity of expectation). The four formulas for $4W2^KL_a$ are re-derived. The cumulative systems after rounds 1, 2, 4, 8, 16 have $W=1,3,10,36,136$ (round $r$ has weight $r$) and satisfy (F) by summation of the per-round packings. Test D uses $\omega_{\rm node}$ of the parent, which bounds $\omega_5$ of every completion of the child.

**5.4.** $\sigma_{c,s}\in G_4$ (linear part the identity, functional $(c,0)$), so $\mathcal L$ is closed under $S$ and values are preserved. The proof of the claim is correct: $\sigma(Q)$ extends $\sigma(u)$, has its frame part, hence is in $\mathcal L_{\rm red}$; conversely $\sigma^{-1}(Q')\in\mathcal L$ extends $u$. Two points the text leaves implicit, both harmless: (i) if several $\sigma$ give the smallest frame part, the proof works for each of them, so any tie rule is right; (ii) every prefix of the engine consists of whole directions and contains the frame $q=1,\dots,7$, because the free part of a hyperplane is a coset of 8, 4, 2 or 1 directions or empty (the program checks this when it builds the coordinates).

## 3. Own tests (computed, exact)

- **Tables (4.5).** mosc for the 15 directions of a hyperplane of level 5, all subsets and all signs: $0,1,2,2,2,3,4,4,4,4,4,4,4,5,5,4$; for the 7 directions at level 4, all $3^7$ patterns: $0,1,2,2,2,3,4,4$. Largest non-decreasing minorant: $0,1,2,2,2,3,4,\dots,4$. The earlier $\varphi$ is below it everywhere. As stated.
- **Split bound (4.4), from the definitions of the section.** 900 nodes (list partitions and random partitions; 8, 4 and 2 free directions, 150 nodes of each kind), 3 completions each, all designs: 515,700 instances of $c\,2^{K+1}\!\sum_U\max\hat f_U\le2^{K+1}\sum_{w\in S}\sum_U\max g^U_w+2^mA_S$: **0 violations**, 94 equalities. Class sizes and covering numbers as in Section 2 in every node. Controls: with $\ell_t+1$ in place of $\ell_t$: 837 violations; with the minimum over $t$ in place of the maximum: 278,041 violations.
- **Penalty bound with known placements (4.3, 4.6), brute force at levels 3 and 4.** Random nodes, random penalty systems satisfying (F), and **every** pair-free completion (all placements into node blocks or new blocks, new blocks shared in all ways):

| level, free directions | nodes | completions | violations of ($*$) | formula against direct sum of $L_a(o)$ | children (first free direction placed) | child bound below its best completion | child bound attained |
|---|---|---|---|---|---|---|---|
| 3, 1 | 1,200 | 21,656 | 0 | 0 mismatches | 21,656 | 0 | 21,263 |
| 3, 2 | 800 | 222,920 | 0 | 0 | 10,712 | 0 | 2,497 |
| 3, 3 | 120 | 466,510 | 0 | 0 | 1,230 | 0 | 108 |
| 4, 1 | 800 | 13,510 | 0 | 0 | 13,510 | 0 | 13,296 |
| 4, 2 | 320 | 91,432 | 0 | 0 | 4,338 | 0 | 1,231 |

  Controls: (F) broken by one unit at one pattern: 9,947 and 3,794 completions violate ($*$); the largest $L_a(o)$ in place of the actual placement: 30,204 of 238,248 and 12,915 of 14,516 violate.
- **Reduced list (5.4) on a real $G_4$-closed list.** $\mathcal L$ = all labelled images of five orbits of `F4760.orbits` (orbit sizes 1,120, 6,720, 40,320, 161,280, 322,560; my image counts equal the stated sizes): 532,000 keys; $\mathcal L_{\rm red}$: 33,712 keys (ratio 15.78). For 18,133 prefixes of 14, 22, 26, 28 and 30 labels (member prefixes and perturbed ones; 3,294 without extension; 221 with several minimising $\sigma$) and every minimising $\sigma$ (18,366 pairs): $\sigma(\{Q\in\mathcal L\text{ extending }u\})=\{Q'\in\mathcal L_{\rm red}\text{ extending }\sigma(u)\}$ in every case; 426,845 members compared.

## 4. Code read (targeted)

Read in `hsearch8.cpp`: lines 49 to 154 (list, reduced list, coordinates), 168 to 181 (`omegaSum`), 261 to 369 (split bound), 390 to 517 (penalty bound and the table for Test D), 518 to 534 (`kernelCanonical`), 543 to 710 (`evalCaps`, `expand`, `terminalOne`, `terminalSplit`, `process`), the initialisation of `TM`, `PHI`, `COVER` (727 to 735); `mklist3.cpp` in full. Result: the code agrees with the text.

- **Test C.** `splitPrep`: classes by $\min(m,F\oplus m)$ with $m=T_w\cap F$, full hyperplanes as single elements, at most 8 elements (otherwise the bound is not used), the covering condition checked for every element and every free direction (fatal). `splitSweep`: per-block vectors $\sum s_b\chi_a$, $Q_e=\mathrm{cov}_e\hat f_z-\sum n_e(a)f_z(a)\chi_a$, $W$ = sum over the elements of the design, bracket = $\max_t[D_t-2\varphi\cdot\mathbf 1(t\in S)]$, sum over half of the patterns ($A_S=2A[s]$); the pattern with no half-kept direction is skipped (its bracket is 0). 16-bit lanes suffice ($|W|\le31\cdot15$). `splitTest`: $X/2^{NS+K+1}=\sum_{w\in S}(2\,\mathrm{cap}_w/2^{NS}-NS/2)+A_S/2^{K+1}$ and the cut condition $13440\,X\,L_2\le2\,NL\,c\,2^{NS+K+1}R_2$ with $R_2/L_2=\tau-3360+\kappa\omega_{\rm node}$, 256-bit products; no cut if $R_2\le0$. The three uses are at lines 680/684 (node caps), 699/704 (after the processed candidates are set to the floor) and 583 (value of the member in place of the cap, evaluated once per level).
- **Test D.** The table `L[sn][i][p][q]` has $p$ = block of the label $b=1$, $q$ = block of $b=0$, index $K$ = "new", with the four formulas of 4.3 from the superset sums; `expand` (lines 602 to 607) subtracts the table entry for the parent's free directions that lie in the hyperplane of the child, with the child's blocks (a block index $\ge K$ of the parent counts as new), and the minimum for the others, and compares with the parent's $K$, $W$ and $\omega$. The table of a round is stored only if the round did not discard the node.
- **Reduced list.** `xfPrefix` takes the first of the 16 codes with the smallest frame part, builds the swap mask for all 15 directions and the block permutation; `xfMember` applies the inverse; `expand` stops the run if a member does not extend the transformed prefix or if the back-transformed member does not extend the original prefix. Every look-up of the list in the file (lines 562, 576, 787, 812) goes through `xfPrefix`, every member read through `xfMember`, membership through `isMember`. `mklist3` generates all 645,120 images of each pair-free orbit above the floor, requires the number of distinct images to equal the orbit size and at most 16 blocks, and keeps a key iff its frame part is $\le$ all 16 images, with the same convention as `xfPrefix`.
- **$\varphi_2$.** The old formula is filled first; with `-phi2` the table $0,1,2,2,2,3,4,4$, then 4, replaces it, with a fatal check that no entry decreases.
- `run.sh` of the kit uses `-hybrid -split -phi2 -penchild -checkpen 1000 -checksplit 1000`, the reduced list above 4746 and the roots of `F4740.orbits`.

## 5. Remarks (no action required)

1. In the spine the cap of a declared-low hyperplane is set to the floor $F_2$, not to $\min(F_2,\mathrm{lim}_t)$. This is valid (a non-member has value $\le F_2$) and only slightly weaker than the text of 4.1.
2. `evalCaps` treats a placed part with more than 16 blocks as "no member extends it". This relies on every list member having at most 16 blocks, which `mklist3` enforces when it builds the list.
3. 5.4 could say that ties between sign maps are harmless (Section 2).

## 6. Not checked

- Sections 3 to 5.2 of the document and `main` of `hsearch8.cpp` (first level, tasks, the hybrid checks; lines 714 to 882), `scoreComplete` and the exact $\omega_5$ at leaves. The run at $\tau=4742$ with `-hybrid` relies on Section 5.3, which I read earlier (`verification2/overview-audit.md`, Section 5, item 8), given Sections 3 to 5.2.
- I did not compile or run `hsearch8`, and did not reproduce the validation runs of Section 6 of the document (item 11: full list and reduced list give identical lines).
- The fictitious play itself (which penalties are chosen) was not analysed; it does not matter for validity as long as (F) holds, which the construction gives and `-checkpen` re-checks on a sample.
