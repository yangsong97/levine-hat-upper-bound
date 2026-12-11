# Check of the base of the independent engine (`literature/d5-engine.md` version 5: Sections 2, 3, 4.1 to 4.3, 5.1 to 5.3, 5.5; `hsearch2.cpp`, `hsearch6.cpp`, `hsearch8.cpp`: first level, node processing, leaf scoring)

Verifier 2. This report completes `verification2/d5-engine-v4-check.md`, which covered Sections 4.4, 4.5, 4.6 and 5.4. With the two reports every section of the proof part of the document (Sections 2 to 5) has a second-agent check.

Text read: `literature/d5-engine.md` version 5, 54,519 bytes, md5 `8083656ae3b393f285508a90858f6ddf`.
Code read: `hsearch8.cpp` revision 2 (sha256 `d475ba4d...b21a`, 892 lines, from `literature/hsearch8-kit-v2.zip`): now the whole file, over two sessions; revision 1 to revision 2 changes 39 lines (option `-leafnear` and one printed line only). `hsearch6.cpp` revision 2 (sha256 `2ebc59e0...1d1d`, 619 lines, from `literature/hsearch6-kit.zip`) and `hsearch2.cpp` (sha256 `ebdaf220...1dd0`, 584 lines, from `literature/d5-engine-code-logs.zip`): read through their differences from `hsearch8.cpp` and from each other (38 and 37 lines). `mklist2.cpp` (`686362d2...4f69`), `mklist3.cpp` (`625e2cf6...c161`): the block limit only.
Labels: **proven** (I re-derived the proof), **computed** (exact, own code). Nothing was compiled or run.

## 1. Verdict

| Section | Statement | Verdict |
|---|---|---|
| 2, 3 | Objects; reduction to roots | **VERIFIED** |
| 4.1 | Caps; refined average; $\omega_{\rm node}\le\omega_5(P)$; Test A | **VERIFIED**, one sentence missing (remark 1) |
| 4.2 | General $\Gamma$; leaf rule with exact $h_5$ and exact $\omega_5$ | **VERIFIED**, given Corollary 4 of `d6-feasibility.md` (checked in my earlier reports as Lemma 1 of `d6-light.md`) |
| 4.3 | Additive penalty bound in counting form; Test B | **VERIFIED** |
| 5.1 | Inner nodes: children, exhaustiveness, terminal enumeration, member pre-test | **VERIFIED** |
| 5.2 | First level, version 2 and version 6 | **VERIFIED** |
| 5.3 | Two-floor rule | **VERIFIED** (read before in `overview-audit.md`; re-derived now with Sections 3 to 5.2 checked) |
| 5.5 | List mode; parts of a root; member floors per root | **VERIFIED** |
| code | `main` (roots, first level, tasks, hybrid checks), `process`, `evalCaps`, `expand`, `terminalOne`, `terminalSplit`, `scoreComplete`, `exactTotal`, `omegaSum`, `exactOmegaSum`, `loadList`, `kernelCanonical` | agree with the text. No error found. One rule of the code is not in the text (remark 3); it is valid. |

No error and no gap that affects a result. Three remarks on the text (Section 4).

## 2. What was re-derived

**Section 3.** $\mathcal K(P)>\tau$ gives $h_5(P)>\tau$ ($\kappa\omega_5\ge0$), and by $31h_5\le\sum_th_t$ the largest hyperplane value is above $\tau$. $G_5$ is transitive on hyperplanes and the stabiliser of $T_{16}$ induces all of $G_4$ on the 30 labels of $T_{16}$, so $P|_{T_{16}}$ can be made equal to the stored representative; $h_t(P)\le h_R$ because $T_{16}$ carries the largest value. Restrictions of pair-free partitions are pair-free.

**4.1.** Each case of the cap is an upper bound of $h_t(P)$ for $P$ in the node: complete member (its value); complete non-member, declared low, or no member extension ($\le F_2$ because the list is complete above $F_2$, and $\le\mathrm{lim}_t$); otherwise the largest value in the range, which is above $F_2$, so it also covers the case that $P|_{T_t}$ is not a member. The case "more than 16 blocks": remark 1. The node is empty if a complete hyperplane is a member with value above $\mathrm{lim}_t$ or is a member although declared low. Oscillation: the $K$ blocks of the node are $K$ different blocks of $P$, so their bits are uniform and independent; the half-kept directions of $T_t$ under $U$ contain $D(z)\cap T_t$; $\varphi$ is non-decreasing and below the oscillation (tables recomputed in the earlier report). Test A: $31\mathcal K=31h_5-(\Gamma-224)\omega_5\le\sum_th_t-\Gamma\omega_5\le\sum_t\mathrm{cap}_t-\Gamma\omega_{\rm node}$.

**4.3.** Lemma: at a point $x$ the left side is $M_z-\mathrm{gap}_z(x)+|A|-|A^-|$, and $\sum_Ap_a(z,s_a)\le\mathrm{gap}_z(x)+|A^-|$ by (F), $p\ge0$, $p\le1$. Theorem: a free direction of a pair-free completion has both labels kept with probability $\frac14$ (adds 1 everywhere) and is active with probability $\frac12$ (lemma); so $\mathbb E\max\le2^{-K}\sum_zM_z+\frac34f-\sum_aL_a(o_a)$. The four integer formulas for $4W2^KL_a$ re-derived: $4[A(i)-A(ij)+B(j)-B(ij)]$, $2[A(i)+B(\varnothing)-B(i)]$, $2[B(j)+A(\varnothing)-A(j)]$, $A(\varnothing)+B(\varnothing)$. Test B follows with $h_5=\frac{13440}{62}\mathbb E\max$ and $\omega_{\rm node}\le\omega_5$.

**5.1.** A partition $P$ of the node lies in exactly one child: the first $t_i$ with $P|_{T_{t_i}}$ a member; the member extends the placed part and has value $\le\mathrm{lim}_{t_i}$; a block of the member without placed labels cannot lie in a node block that has a label in $T_{t_i}$, so it goes injectively to a node block without a label in $T_{t_i}$ or is new; $t_1,\dots,t_{i-1}$ are not members. If no $t_i$ is a member, all are declared low and the free labels are placed in all pair-free ways (new blocks may be shared). Hyperplanes outside the list $t_1,\dots,t_r$ have no member extension or are already low. Member pre-test: caps do not increase towards children and $\omega$ does not decrease, so the parent's sum with the value of $Q$ in place of $\mathrm{cap}_{t_i}$ bounds every child of $Q$.

**5.2.** The 32 kernel maps are elements of $G_5$ ($a\mapsto a+(a\cdot16)u$, translation $16c$) and fix the root labels. On normals they act by $t\mapsto t+(u\cdot t)16$: $u\cdot t=1$ exchanges $T_t$ and $T_{t+16}$, the 16 maps with $u\cdot t=0$ fix both. Version 2: for $P$ take the first frame with a member hyperplane; a kernel map brings the member to $T_t$, $t<16$, and to its smallest image; earlier frames have no member. Version 6: $v$ = largest value of a hyperplane other than the root hyperplane (a level of the list if one of them is a member), $k$ = first frame with a hyperplane of value $v$; all $t\ne16$ have $h_t\le v$, and the hyperplanes of earlier frames have a value below $v$, hence at most the next lower level or $F_2$. If the root is discarded with all caps clamped at $v$ it is discarded for every lower level. The case "no other hyperplane is a member" is tested separately and the program stops if it does not close.

**5.3.** Case 1 and Case 2 are exhaustive; in Case 1, $v$ is a level with $F_2<v\le h_R$; in Case 2 the program's quantity is at least $h_R+30\min(F_2,h_R)$. A root with $h_R\le F_2$ has no level $v\le h_R$, so it has no tasks and is decided by the Case 2 test.

**5.5.** The earlier proofs show that an image of any pair-free $Q$ with $\mathcal K(Q)>\tau$ reaches a complete node; the leaf rule writes it. The tasks of a root share nothing but the order in which split designs are tried. The proposition of 5.3 is per root, so different roots may use member lists with different floors; the root index counts the pair-free roots above $\tau$ in file order and does not depend on the member list.

## 3. Code against text

- **Leaf scoring** (`scoreComplete`, `exactTotal`, `omegaSum`, `exactOmegaSum`). `exactTotal`: sum over all $2^K$ keep patterns of $\max_x$ (kept labels covering $x$), by a Gray code over the patterns without the last block and the identity "complement pattern has maximum $31-\min$". `exactOmegaSum`: sum over all $2^K$ patterns of $\min_t(\max_x-\min_x)$ of the kept labels with direction in $T_t$, all 31 hyperplanes. The partition is written iff $13440\,\frac{tot}{62\cdot2^K}-\kappa\,\frac{S}{2^K}>\tau$, tested in integers; first with the size bound of $\omega$ (a necessary condition), then, for $\Gamma>224$, with the exact $\omega_5$. The comparison is strict. Integer form re-derived: $\kappa=\frac{2\cdot30\,GP-13440\,GQ}{2\cdot30\,GQ\cdot31}$.
- **Test A** (`pruned`): $13440\,GQ\,q\,\Sigma N\,2^K-GP\,q\,S\,30\cdot2^{30}\le31\,p\,GQ\,30\cdot2^{30}\,2^K$ for $\tau=p/q$, with caps in units $N_t=2^{30}\,30\,H_4$. Correct.
- **Caps** (`evalCaps`): the cases of 4.1 in the order: root; declared low and incomplete; more than 16 blocks; no member extension; complete member (node dropped if declared low or above its limit); otherwise $\min$(largest value in the range, limit).
- **Children** (`expand`): members of the range with value at most the limit; pre-tests; all injective partial maps of the new blocks of the member to node blocks without a label in the hyperplane (backtracking loop checked: fresh block first, then each unused block); new blocks renumbered by first occurrence.
- **Terminal nodes**: `terminalOne` enumerates the $K^2+K+1$ pair-free placements of the last direction; `terminalSplit` places a 2-subset (or 1-subset) of the free coset in all pair-free ways with restricted growth for new blocks, the remaining free directions are again a coset; 8 or 16 free directions without candidates stop the run (`UNHANDLED`, exit code 3).
- **First level** (`main`). Roots: pair-free, value above $\tau$; a root above the member floor must be a member with the stated value. Version 6 (`hsearch6`, `hsearch8`): levels from the top, skipping levels above $h_R$; `closed` when Test A discards the root with all candidate caps clamped at $v$; tasks = members of value exactly $v$ on the hyperplane $t<16$ of each frame, smallest of their 16 kernel images, with $\mathrm{lim}=v$, and the next lower level (or $F_2$) for the hyperplanes of earlier frames; then the Case 2 test with every candidate at $F_2$, and `UNHANDLED` if it does not close. Version 2 (`hsearch2`): frames in order, members of value $\le h_R$, earlier frames declared low, stop when Test A discards, `UNHANDLED` if the root is not closed when all frames are low; roots must be above the member floor. Both agree with 5.2. Every list look-up in `main` of `hsearch8` goes through the transformation of reduced lists.
- **List loader**: keys sorted strictly, levels above the floor; a key has 4 bits per label.

## 4. Remarks on the text (no result affected)

1. **4.1, "or it has more than 16 blocks".** The cap $\min(F_2,\mathrm{lim}_t)$ for a placed part with more than 16 blocks is valid only because no member has more than 16 blocks. The text does not say why. It is true for every list file: the key format has 4 bits per label, and the builders `mklist2` and `mklist3` stop with "more than 16 blocks" if an image of a listed orbit has 17 blocks. One sentence should be added.
2. **"Test A fails" is used in two opposite senses.** In 5.1 ("if it fails with 1 free direction the two labels are placed") it means that the node is not discarded; in 5.2 and 5.3 ("when Test A fails at the root with all caps clamped at $v$ the lower levels fail too") it means that the root is discarded. The code is unambiguous. "Discards" and "does not discard" would remove the ambiguity.
3. **A rule of `main` that 5.2 does not state.** Within a level $v$, no task is created for a frame once Test A discards the root with the hyperplanes of the earlier frames clamped at the next lower level (line 817 of `hsearch8.cpp`). This is valid: a partition whose first frame of value $v$ is this frame has those hyperplanes below $v$, so the clamped caps are upper bounds for it. The proof of 5.3 should mention this third way in which a partition of Case 1 is disposed of.
4. Integer sizes: with $\Gamma=\frac{589}2$ and denominators of $\tau$ up to 3968 the 128-bit products in `pruned` and `scoreComplete` stay below $2^{127}$ for every number of blocks $K\le60$; larger $K$ cannot be reached because the leaf evaluation enumerates $2^{K-1}$ patterns.

## 5. Own tests [computed, exact]

- `d5e_t5.py`: 250 partitions of level 5 (150 list elements, 100 random pair-free): refined average $31h_5\le\sum_th_t-224\omega_5$ violated 0 times (1 equality). 3,000 nodes (complete, and with a coset of 1, 2, 4, 8, 16 directions un-placed; both tables $\varphi$): $\omega_{\rm node}>\omega_5$ in 0 cases; $\sum_th_t-\Gamma\omega_{\rm node}<31\mathcal K$ in 0 cases.
- The penalty bound of 4.3 was tested in the earlier report (test T3: all completions of 3,240 random nodes of levels 3 and 4; 0 violations).

## 6. Not checked

- Nothing was compiled or run; the validation runs of Section 6 of the document and the result table of Section 1 (logs, counts, hashes of the runs) were not re-examined here.
- `hsearch2.cpp` and `hsearch6.cpp` were read through their differences from `hsearch8.cpp`, not line by line. `hsearch3.cpp`, `hsearch7.cpp` and the helper scripts (`check_shards.py`, `leafcheck.py`, `parts.sh`) were not read.
- Completeness of the inputs (roots file above $\tau$, member list above $F_2$) is a hypothesis of every run, as the document says.

## 7. Files

`d5e_t5.py`, `d5e_t5.log` are added to `verification2/d5-engine-v4-check-code.zip`.
