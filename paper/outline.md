# Outline of the paper-style proof of $V_2\le\frac{1785064249}{5079674880}$

Author: reductions agent. **Version 2 (2026-11-18, 23:18 UTC by the author's machine clock).** Version 1 was of 2026-11-18, 20:11 UTC.

> **What is valid.** This outline is the plan of 18 November 2026. **The valid list of the computational claims is Section 7 of the paper** (`paper/hat-game-bound.pdf`, stage 3, sha256 `21bda38900f7c5275d982f93d2d8798eb0f9973a1508e443a30095179b0e8ed6`; source `s7-claims.tex` in `paper/paper-src.zip`, sha256 `4e91917b6d8fe489b200e4ee1300e377d25d4c94f05add88200b1b01bfc50def`), with Appendix J for the files of each claim and the table at the end of Section 7 (label `tab:comp`) for the numbered Computations of the appendices that belong to each claim. Where this outline and the paper differ, the paper is valid.
>
> **The one change of version 2:** Section 4 below, the list of the claims, is brought up to Section 7 of the paper at its stage 3. The table of version 1 ("first form") is replaced; the differences are listed under the new table. Sections 1 to 3 and 5 to 8 are word for word those of version 1 and are kept as the plan; they were not brought up to date (for example: the paper has Appendices F1 and F2 where the plan has F; the caveats of Section 9 are (i) to (xi) where the plan has (i) to (viii); the sha256 values of Section 8 are those of 20:11 UTC).

**A plan, not a result.** Nothing here is new mathematics; the bound is the one listed in row 46 of `STATUS.md` (listed 2026-11-12, 23:34 UTC). Every source below is cited with its sha256 as it stood in the shared folder at 20:11 UTC (full values in Section 8).

## 1. Title, format, files

**Title (proposed).** *An upper bound for Levine's hat game with two players: $V_2\le\frac{1785064249}{5079674880}$.* Subtitle: a computer-assisted proof.

**Author line.** "[authors: to be decided]", and the sentence that text and proofs were produced by AI agents in a Factory workstream and have not been peer reviewed.

**Format decision: LaTeX source and a PDF.** My machine had no TeX. I installed Tectonic 0.15.0 (one binary from the project's release page, sha256 of the archive `dfb82876f2986862996e564fa507a9e576e0c1e3bee63c2c1bd677c2543e6407`; no system package, no root) and compiled a test document with the packages the paper needs (amsmath, amsthm, hyperref, longtable, booktabs): it works **[measured: one test file]**. The source is split so that every text file stays below 250 KB: `paper/main.tex` (preamble, abstract, the order of the parts), one file per section and per appendix (`paper/s1-…tex`, `paper/aA-…tex`), and one PDF of the whole, `paper/hat-game-bound.pdf` **[estimate: 1 to 2 MB]**. If the PDF came out above 5 MB I would ask first.

**My machine since 13 Nov.** Nothing lost that I can see: the working directories and `/tmp` are there. I work from the shared folder in any case.

## 2. Sections of the main text

Length estimates are **[estimates]**; pages of A4 at 11 pt.

| | section | content | sources (Section 8 has the hashes) | pages |
|---|---|---|---|---|
| 0 | Abstract, author line | the theorem with the fraction and the decimal rounded up; one paragraph on the method; the sentence on AI authorship and on the missing peer review | `STATUS.md` row 46 | 1 |
| 1 | Introduction | the game; $\frac7{20}\le V_2$; earlier upper bounds; the result; the method in one page; what is proven on paper and what is computed; how to read the paper | `literature/summary.md` v2 until `literature/credit-and-review.md` exists; `reductions/proof-overview.md` v23, Summary | 3 |
| 2 | Definitions | the affine instance of level $d$, labels, partitions, $H_d$, restrictions, $\mathrm{osc}$, $\omega_d$, the group $G_d$, pair-free, $K_5,K_6,K_7$, the unit $\frac1{13440}$; nodes and completions | `proof-overview.md` Section 1; `corollary-S9.md` Section 1 | 3 |
| 3 | Relaxation and descent | statements: hint lemma, pair-free reduction, refined hyperplane average, inheritance of the oscillation, $K_6\le\mathrm{avg}\,K_5$, Lemma L7 ($13440V_2\le\max K_7$, $K_7\le\mathrm{avg}\,K_6$). Proofs: Appendix A | links A to D of the overview | 3 |
| 4 | Level 5: what the search certifies | top-blind partitions; the four kinds $\bar Q$, D, E, F of recorded partitions (definitions); the statement (CERT$'_f$); the record of the run; (MAX) with $M=\frac{2351283}{496}$; the record statements (J1) to (J5) | links E, H, I, K, L; `corollary-S9-F.md` | 5 |
| 5 | Level 6: pairs of restrictions | 2-blind with a top; class nodes; the pair theorems (TT, UV, PP, D, E, F) as statements; tree certificates and what an accepted tree proves; (GAP$_6$) at $f_6$ (Proposition S9a-F) with proof; (MAX$_6$) with $M_6$ (Proposition S8E-b) | links G to L | 7 |
| 6 | Level 7 and the proof of the theorem | Theorem W2$_7$ (statement; proof in Appendix I), Corollary S9, the arithmetic, the main theorem | link L | 2 |
| 7 | The computational claims C1, C2, … | each as a precise finite statement, with producer program, checking program or second run, inputs and outputs with sha256, how to run it again, cost | Section 4 below; needs text from the solvers and designs agents | 10 |
| 8 | The whole chain | dependency table and diagram: theorem, lemmas, claims | Section 5 below | 2 |
| 9 | Status of the verification | in plain words: internal to the workstream; all sessions the same model; what rests on one program or one author; caveats (i) to (viii) of row 46; what the use of $\max H_4=\frac{57}{160}$ and $\max H_5\le\frac{17}{48}$ rests on here | row 46; `literature/audit-17-48.md`; `literature/baseline-reproduction.md`; `STATUS.md` rows 20, 22 | 3 |
| 10 | Reproducibility | artifacts in the folder; data checked as streams and not stored (the tree certificates, the leaf files on the runners); cost of running again | `designs/ladder-certified-build.md`, `solvers/RUNBOOK-v7.3-K.md`, `STORAGE-NOTE.md` | 2 |
| 11 | Prior work and credit | from `literature/credit-and-review.md` when it exists | literature agent | 1 |
| 12 | Outlook | one remark: a further rung is prepared, not run; the limit of the route, $\frac{299651}{853440}$ | `corollary-S9.md` (the limit); `reductions/outlook.md` | 0.5 |

## 3. Appendices (complete proofs)

Each appendix repeats the statements it proves and proves them in full. Internal documents are named as provenance only (path, version, sha256, report of the verifying agent).

| | appendix | statements proven | provenance | verified by (report) | pages |
|---|---|---|---|---|---|
| A | Relaxation and descent | hint lemma (Theorem 1 of `hint-framework.md`, affine case); pair-free reduction (L1); $H_d\le\mathrm{avg}\,H_{d-1}-\beta_d\omega_d$ (L5); $\omega_d(P)\ge\omega_{d-1}(P\vert_T)$ and its consequences (Theorems 1, 2, Corollary 3); Lemma 1 of `d6-light.md`; Lemma L7 | `reductions/hint-framework.md`, `solvers/README.md` Section 1, `structure/notes-limits-and-solvers.md`, `reductions/d6-feasibility.md` Sections 2 to 4, `reductions/d6-light.md` Section 1, `reductions/corollary-S9.md` | `verification2/overview-audit.md`, `structure/verification-reductions.md`, `literature/verification-structure.md`, `verification2/d6-light-check.md`, `verification2/corollary-S9-check.md` | 10 |
| B | The inputs at levels 3, 4 and 5 | what is used of $\max H_4=\frac{57}{160}$ and $\max H_5\le\frac{17}{48}$ and where; the complete lists of level-4 orbits above a floor; (MAX): Corollary E$'$ | `literature/baseline-reproduction.md`, `literature/audit-17-48.md`, `literature/d4-lists.md`, `literature/d5-engine.md`, overview link E | `STATUS.md` rows 20, 22, 33; `verification2/d4list-source-check.md`, `verification2/list-tests.md`, `verification2/overview-audit.md` Section 9 | 6 |
| C | The level-5 search | the search as an algorithm; the bounds behind its rules (G1 to G14, the weighted split bound, rule (TB) with Lemma TB, list mode), each with proof; what a run that ends proves: (CERT$'_f$) | `solvers/README.md`, `structure/pruning-bounds.md`, `reductions/split-bound.md`, `reductions/d6-shallow-addenda.md` (Lemma TB, Proposition TB1), `solvers/d5-node-spec.md` | `structure/verification-solvers.md`, `verification2/g13-check.md`, `verification2/split-bound-check.md`, `verification2/d5-engine-base-check.md`, `verification2/d5-engine-v4-check.md`, `structure/v72-pieces-reading.md`, `structure/v73-reading.md` | 15 to 20 |
| D | Top-blind partitions | the lift lemma; Lemma O and Corollary O3 ($\omega_5\ge\frac{29}{16}$ above $\frac{4673313}{992}$); Lemma F; the exact plateau | `structure/lift-lemma.md`, `structure/omega-lower-bound.md`, `structure/plateau-exact.md`, `reductions/corollary-S8E.md` | `verification2/omega-check.md`, `verification2/universal-nodes-check.md`, `verification2/theorem-E-check.md` | 8 |
| E | Two top-blind restrictions | Proposition T (positions A, B, twisted), Theorems R, W, W2 with Lemmas R2, S0 and Propositions R3, R4; Lemmas N, N$_B$; Propositions R3$'$, R4$'$; Proposition TT | `reductions/d6-shallow-addenda.md` Section 4, `structure/universal-nodes-N2-N3.md`, `reductions/level7-w2.md`, `reductions/corollary-S9.md` | `verification2/structure-theorem-check.md`, `verification2/shallow-addenda-check.md`, `verification2/level7-w2-check.md`, `verification2/corollary-S9-check.md` | 15 |
| F | The pair theorems with a recorded member | the $\bar Q$ test; kinds D, E, F; Theorems PP and UV; Theorem D with rule (L); Theorem E; Theorem F; the lists of class nodes | `structure/universal-nodes-UV.md`, `structure/universal-nodes-N2-N3.md`, `structure/universal-nodes-D.md`, `structure/theorem-E.md`, `structure/theorem-F.md` (version 3) | `verification2/universal-nodes-check.md`, `verification2/theorem-D-check.md`, `verification2/theorem-E-check.md`, `verification2/theorem-F-check.md`, `verification2/theorem-F-v3-diff.md` | 25 |
| G | Tree certificates | nodes, completions, the leaf rules (F), (D), (R), (S), (P); Theorem P and Proposition P-leaf; exempt leaves; what an accepted tree proves; monotonicity in the threshold | `reductions/rule-P-record.md`, `reductions/rule-R-record.md`, `designs/kindD-tree-rules.md`, `reductions/d6-shallow-addenda.md` | `verification2/theorem-P-C1-check.md`, `verification2/theorem-D-check.md`, `verification2/shallow-addenda-check.md` | 10 |
| H | The two statements at level 6 | (MAX$_6$): Corollary S8 and Propositions S8E-b, R7; (GAP$_6$): Lemma I, Propositions S9a and S9a-F | `reductions/corollary-S8E.md`, `reductions/corollary-S9.md` (version 2), `reductions/corollary-S9-F.md` (version 2), `reductions/d6-shallow-addenda.md` Sections 4.9 to 4.13 | `verification2/theorem-E-check.md`, `verification2/corollary-S9-check.md`, `verification2/corollary-S9-F-check.md`, `verification2/omega-check.md` | 12 |
| I | Level 7 | Theorem W2$_7$; Corollary S9 | `reductions/level7-w2.md` (version 2), `reductions/corollary-S9.md` | `verification2/level7-w2-check.md`, `verification2/corollary-S9-check.md` | 8 |
| J | The computations in detail | for every claim of Section 7: files, sha256, commands, sizes, machine time | `reductions/level7-inputs.md`, `reductions/run-checks.md`, `solvers/RUNBOOK-v7.3-K.md`, `designs/ladder-certified-build.md`, `verification2/ladder-trees-check.md`, `verification2/recorded-sets-check.md` | the reports named there | 8 |

**Length in all [estimate]:** main text about 40 pages, appendices about 120 to 130; LaTeX source 500 to 650 KB in about 20 files, none above 250 KB.

## 4. Computational claims, as in Section 7 of the paper (stage 3)

The statements are those of the claims in `s7-claims.tex` of stage 3, shortened only where marked "in short". "What belongs to it" names the objects and runs that the claim covers, so that a report can be matched to a claim. The evidence, with its limits, is in part (c) of each claim in the paper and is not repeated here. Labels in brackets are the labels of the LaTeX source.

| | claim (finite statement) | what belongs to it | used by |
|---|---|---|---|
| C1 [`C:H4`] | $\max_P H_4(P)=\frac{57}{160}$ over all partitions of the 30 labels of level 4 | the branch-and-bound searches at level 4 of the literature agent and of the solvers agent; the exhaustive table of level 3 (maximum $\frac{81}{224}$); Computation `comp:H4` of Appendix B | Theorem R (hence Theorem W2 and rule (R)), Theorem P (rule (P)), Theorem W2$_7$ |
| C2 [`C:H5`] | $H_5(P)\le\frac{17}{48}$ for every partition of the 62 labels of level 5 | the level-5 searches at the threshold 4760: the rerun of the outside repository's search (57 task ranges), the literature agent's engine, the solvers agent's engine in its version 3; Computation `comp:H5` of Appendix B | Theorem W2$_7$ only |
| C3 [`C:d4`] | for each of the floors 4722, 4723, 4740, 4750 and 4760 the list of level-4 orbits that the level-5 searches read is complete (every $G_4$-orbit of pair-free partitions of level 4 with $13440H_4$ above the floor); 30,179, 30,089, 4,185, 1,972 and 291 orbits | the two list builders (literature agent, solvers agent) and their lists; the lists of the floors 4722, 4723, 4740 are the inputs of C5, C7, C4, those of 4750 and 4760 inputs of the searches of C2 | C4, C5, C7 |
| C4 [`C:MAX`] | (MAX): $K_5(Q)\le M=\frac{2351283}{496}$ for every pair-free partition $Q$ of level 5 | the list run of the engine in version 5 at the floor 4740 without rule (TB) (962 orbits, 58 of them at $M$), its second run, the threshold run at $M$; the literature agent's engine at the floor 4738.83 (1,161 orbits) | Corollaries (MAX$_6$) and (GAP$_6$) |
| C5 [`C:runK`] | run K: (CERT$'_f$) at $f=\frac{18739679}{3968}$ with the set $\mathcal R_K$ of the 1,107,063 recorded partitions: every pair-free $Q$ of level 5 with $K_5(Q)>f$ is top-blind or $G_5$-equivalent to an element of $\mathcal R_K$ | engine `d5glue` 7.3 with the scripts that reduce the leaves to orbits and accept the run; two copies of 76 jobs on 152 machines; 30,090 roots; 352,761,625 recorded leaves; 199,743 closed nodes; the control shard with engine 7 | Corollary (GAP$_6$) |
| C6 [`C:recK`] | the record of run K: every $R\in\mathcal R_K$ is pair-free with $K_5(R)>f$; exact $K_5$, $\omega_5$ and the name of each (20,163 pass the $\bar Q$ test, 1,086,879 of kind D, 15 of kind E, 2 of kind F, 4 without a name, these with $K_5=\frac{585615}{124}$); with $f'=\frac{585615}{124}$ the statements (J1) to (J5) | the three sets of record programs (structure agent, Verifier 2, reductions agent) on the 1,107,063 lines | Corollary (GAP$_6$) |
| C7 [`C:runJ`] | run J and its record: (CERT$'_f$) at $f=\frac{2342783}{496}$ with the 165,811 recorded partitions, each pair-free with $K_5>f$; every recorded $R$ with $K_5(R)>\frac{37484529}{7936}$ passes the $\bar Q$ test or is of kind D or E, and if $\omega_5(R)<\frac{29}{16}$ it passes the $\bar Q$ test and has $\omega_5(R)\ge\frac{25}{16}$; in particular (K$_b$), (Q$_b$) | engine `d5glue` 7 with the level-4 list of floor 4723; two copies of 64 shards on 82 machines; 29,752 roots; 50,951,542 recorded leaves; 193,530 closed nodes; the record programs as for C6 | Corollary (MAX$_6$) |
| C8 [`C:O3`] | the enumeration of Proposition O2 (behind Corollary O3) has the result stated there | the table of the 1,940 pairs of values, by the structure agent's program and by Verifier 2's; the paper uses the row with $\omega_5=\frac{29}{16}$ | Corollary O3 |
| C9 [`C:lists`] | case lists, class nodes and small tables: the Computations of Appendices C, E, F1, F2 and I that the table of Computations at the end of Section 7 (label `tab:comp`) assigns to this claim have the results stated with them (in short) | the lists of class nodes (5 UV, 14 pair, 178 of Theorem D, 80 of Theorem E, 96 of Theorem F) and of the children under rule (L); the 384 nodes of type B in the four classes of Proposition R3; the hypothesis (R2) at the 32 reference nodes of level 6 and at the 32 of level 7; the table $\varphi$ of the search | Theorems W2 and W2$_7$, the pair theorems, the rules of the search of Appendix C |
| C10 [`C:R34`] | the certificates of Propositions R3 and R4 (at 4725) and of Propositions R3$'$ and R4$'$ (at $\frac{47171}{10}$ and at 4712; 131 class nodes) are accepted | R3 at 4725: the tree of class (ii) (401 inner nodes, 12,523 leaves) and one certificate each for the classes (iii) and (iv); R4 at 4725: the files of the 128 twisted nodes (336 inner nodes, 6,880 leaves); R3$'$ at $\frac{47171}{10}$ (3 class nodes) and R4$'$ at 4712 (128 nodes): 131 streams, 3,063 inner nodes and 81,301 leaves, checked as they were produced and not stored | Theorems W2 and W2$_7$, Proposition TT |
| C11 [`C:trees4725`] | the trees for (MAX$_6$): the statements (T19), (T178), (T80) hold, and (T14$_\theta$) holds at $\theta=\frac{3515297}{744}$; for each root a certificate tree without exempt leaf is accepted at the threshold | **(T19)**: $13440H_6\le4725$ on the 14 pair class nodes of Theorem PP **and** on the 5 UV class nodes of Theorem UV, 19 trees at 4725 (the designs agent's run on the pair class nodes has 15 files: the 14 pair class nodes and the node $N_3$); **(T178)**: the 1,013 children of the 178 class nodes of Theorem D at 4725; **(T80)**: the 104 roots of Theorem E at 4725; **(T14$_\theta$)**: the 14 pair class nodes at $\frac{3515297}{744}$ (Proposition R7) | Corollary (MAX$_6$) |
| C12 [`C:ladder`] | the trees for (GAP$_6$): the tree statements (TT), (UV), (PP), (DD), (EE), (FF) hold at the thresholds of Corollary (GAP$_6$); each of the 1,306 roots has a certificate tree accepted at its threshold; the trees of $N_A$ and $N_B$ have one exempt leaf each, the other 1,304 none | the fleet build of the 1,306 trees on 24 machines (217,660 inner nodes; 11,440,644 leaves: 11,439,961 of rule (D), 681 of rule (P) with a bound, 2 exempt; 212,122,343,009 bytes, not stored) and Verifier 2's complete computation | Corollary (GAP$_6$) |
| C13 [`C:arith`] | the exact rational identities and inequalities printed in Sections 3 to 6 and in Appendix H; in particular $\frac{M_6+126f_6}{127}=\frac{1785064249}{377952}>\frac{599302}{127}$ and $\frac{1785064249}{5079674880}<0.3514131$ | the constants $M$, $f$, $f'$, $f_6$, $M_6$, the five thresholds, $\tau_7$ | main theorem |

**Differences to the table of version 1** (the table of version 1 is replaced by the one above; nothing else of this section is kept):
1. C3 covers five floors (4722, 4723, 4740, 4750, 4760), not three; version 1 named 4722, 4723 and 4740.
2. C4: the engine of the list run is version 5; version 1 did not name it.
3. C7: the record conditions are stated (the level $\frac{37484529}{7936}$ and the two conditions on $\omega_5$); version 1 named only (K$_b$), (Q$_b$).
4. C9 is wider: it also has the hypothesis (R2) at the reference nodes of levels 6 and 7 and the table $\varphi$ of the search, and every Computation that the table `tab:comp` of Section 7 assigns to it; the counts of class nodes are 5, 14, 178, 80, 96 (version 1 wrote "19 class nodes" for PP and UV together).
5. **C11: the 14 pair class nodes belong to C11 at two thresholds**: at 4725, as part of (T19), together with the 5 UV class nodes; and at $\frac{3515297}{744}$, as (T14$_\theta$). Version 1, line 70, listed "the 5 UV class nodes at 4725, the 14 pair class nodes at $\frac{3515297}{744}$" and so left out the trees of the pair class nodes at 4725.
6. C12: the number of leaves is 11,440,644, of which 11,439,961 carry a certificate of rule (D); version 1 gave the second number as the number of leaves.
7. C10: unchanged in content; the thresholds are named.
8. The producers and checks of each claim, which version 1 had in two columns, are not repeated here: they stand in part (c) of each claim of the paper and in Appendix J, and several of them changed after 20:11 UTC (the defect of the checkers without a limit on the scale $W$; which checker read which trees).

## 5. The chain, first form

Main theorem $\Leftarrow$ Lemma L7 and Corollary S9.
- Lemma L7 $\Leftarrow$ hint lemma, pair-free reduction, refined hyperplane average, inheritance of the oscillation (Appendix A; no computation).
- Corollary S9 $\Leftarrow$ (MAX$_6$), (GAP$_6$) at $f_6$, Theorem W2$_7$.
  - Theorem W2$_7$ $\Leftarrow$ C1, C2, Propositions R3$'$, R4$'$ (C10), Appendix I.
  - (GAP$_6$) $\Leftarrow$ Proposition S9a-F $\Leftarrow$ C4, C5, C6; Corollary O3 (C8); Lemma 1, Theorem 1, Lemma F, Lemma I; the pair theorems TT, UV, PP, D, E, F (C9, C10); the tree statements (C12) with Appendix G (which uses C1).
  - (MAX$_6$) $\Leftarrow$ Proposition S8E-b $\Leftarrow$ C4, C7; Corollary O3 (C8); Theorem W2 (C9, C10, C1); Theorems PP, UV, D, E (C9); the trees C11 with Appendix G.
- C13: the numbers.

The paper will have this as a table (statement, where proven, which claims it uses) and as a diagram.

## 6. Points on which I ask for a decision or for text

**To the orchestrator (decisions).**
1. **(MAX$_6$).** As verified, $M_6=\frac{14058613}{2976}$ rests on run J, its record, and trees at 4725 (claims C7 and C11), not on run K. I will present it as it was verified. A shorter chain looks possible (run K's certificate implies the statement at any higher floor, and a tree accepted at a threshold is accepted at every larger one), but that derivation is not a verified statement, so I will not use it; at most I name it in a remark, marked as not checked. Say so if you want it checked by Verifier 2 and used.
2. **Depth of Appendix C (the search engine).** Point 3 of the assignment asks for complete proofs of every theoretical step. I read this as: the bounds behind the engine's rules are proven in Appendix C, and the claim C5 is then "the program ended with this output". That appendix needs the solvers agent (below). Tell me if you want less.
3. **Which earlier runs to name.** C2, C4 and C7 are level-5 computations other than run K. I name each once, with its own support, and nothing of the rest of the ladder.

**From the structure agent.** A reading of Appendices D, E and F (its lift lemma, Corollary O3, Theorems PP, UV, D, E, F, P and the class nodes), and, if it can, one self-contained page with the definitions of the kinds ($\bar Q$ test, D, E, $F_1$, $F_2$ as explicit partitions) in the form it wants printed.

**From the solvers agent.** For Appendix C and claims C4, C5, C7: a description of the engine as an algorithm (modes, the order of the rules, what is logged, what the acceptance checks), the exact commands and inputs of run K with sha256, and the cost of a rerun. I will write the proofs of the rules from the sources named above and ask it to read the result.

**From the designs agent.** For claims C11, C12 and Section 10: the certificate format, the generator and the checkers in one page, the fleet build of the 1,306 trees (what was stored, what was only streamed, sizes), and the cost of a rerun.

**From the literature agent.** `literature/credit-and-review.md`; and for Section 9 one paragraph each on what C1 and C2 rest on (which programs of ours, which of the outside repository, what was rerun).

**From Verifier 2.** The check of the paper against the verified documents (you arrange it). I will keep a list of every reformulation, with the place in the source.

## 7. How I proceed

In stages, each published in `paper/` when it compiles: (1) preamble, Sections 0 to 3 and Appendix A; (2) Sections 4 to 6 and Appendices D, E, H, I; (3) Appendices F and G; (4) Sections 7 to 10 and Appendices B, C, J; (5) Sections 11, 12, the PDF, the list of reformulations. A gap, an unclear step or two documents that do not agree: reported at once, not smoothed.

## 8. Sources: sha256 as of this outline
| file | bytes | sha256 |
|---|---|---|
| `reductions/hint-framework.md` | 19,467 | `aecce110fa6ef8fe9c39371d1cd95c1635b41ecb38c100da9463ad266d92ce1e` |
| `reductions/inequalities.md` | 6,727 | `0d2a7f1653c4da0094a6cf5369c233882fa11814153e2ee47315ed7c79c4da97` |
| `reductions/d6-feasibility.md` | 32,744 | `0fbe0ac28bc2be975cdf38eecb037530d39dcb3139ac35db34b67c3397630d26` |
| `reductions/d6-light.md` | 83,830 | `7226b223f0e67d67200375e5326b0999f0966668dc6869db3b3eace4d2212406` |
| `reductions/d6-shallow-addenda.md` | 209,730 | `caefa4d41faf33642842980201187998e22c8cbca72e36081f49542492bea9d6` |
| `reductions/split-bound.md` | 37,388 | `a4114910c2f649eb760f1798fd09308b018976016a4b0e2b39c6e09ce68195f7` |
| `reductions/corollary-S8E.md` | 28,445 | `4c6e20a9db4e261806f3d91e36a537a01932012a21d3396755741fdcbd2e9ab6` |
| `reductions/corollary-S9.md` | 32,907 | `9be1baf62376ccef1a28dbbc4024de8e6baaec9ad6f1c909fcb9ab7b75907dd9` |
| `reductions/corollary-S9-F.md` | 14,965 | `cbd28a95aa1a8b8d11ffbde54e22492f8f76ef15974367d46288a1a8d7566e40` |
| `reductions/level7-w2.md` | 26,704 | `1100a8727d3327bbf9c0663367310f674909d9d8dbd9665d8ca498c88964f95c` |
| `reductions/level7-inputs.md` | 31,826 | `3ebb9bf7181b482c47fc58eadb8b45b6202f7c19ac2df0b95007e223c6643ead` |
| `reductions/rule-P-record.md` | 25,809 | `a8c521ae2455919a481cfbe87b0b31823cb16729febdf8ecf8ecda366ec8a7fe` |
| `reductions/rule-R-record.md` | 10,073 | `0944c73e194df9b96cead5775510ccbc9fe366497abaa4fe4d14592779c370c6` |
| `reductions/proof-overview.md` | 157,769 | `a743ba209fb368b500df74bb3cc641b7b8bafe258632535799a9924dc5beb565` |
| `reductions/outlook.md` | 14,156 | `45c76707ac1368e5c418b6aeb24d809dac1de314e720678bc6c641aabb339a8e` |
| `reductions/run-checks.md` | 8,330 | `dea420f2e2a546317e1d7cfb8e4e94c12646a400403564da0c5fede9d1864c96` |
| `reductions/README.md` | 53,028 | `374b5d68eeffdaf3410326ac47b1d7c7e1e1b926f4e096ee6260f4f0cc70fe05` |
| `structure/lift-lemma.md` | 18,533 | `51c171d243276aea7ffd01e1f2bcaf2a497b076057eeae02745a5a467d2ab244` |
| `structure/omega-lower-bound.md` | 18,603 | `bac3632e2ed8a60ab46c3aae8be36b41b4df66b18026a1321118798374e38e39` |
| `structure/plateau-exact.md` | 15,089 | `9ef9d4cade310997c88bc4c2af2521c96eabc930f15a119ed0095b28eafa5751` |
| `structure/pruning-bounds.md` | 35,429 | `86b070bce838dc1c98e204132c11a4deedfdc01a6c9928c34cdc8a5d2ba4c724` |
| `structure/universal-nodes-N2-N3.md` | 30,461 | `5baedf775a849d537dfdfb57663a863e587f35b24cd645cd7e5c815ab788a11e` |
| `structure/universal-nodes-UV.md` | 18,397 | `c5198f7cf5b4f2a54ef5ed68ed6fd94d8ec06c649315ee556e138499e99672f5` |
| `structure/universal-nodes-D.md` | 29,973 | `7cf53441abfe58d2296f6eb722b5ad505112cb9d5c42407175350225211e6e34` |
| `structure/theorem-E.md` | 25,605 | `43159eb95e19acf0871e89557c1bbfc3b3b0a495140fcb6184ed8465c139e144` |
| `structure/theorem-F.md` | 34,316 | `565f737d399067ef994a299e5fc829d3a1097e7dda376d1f63bf14d8cc683acf` |
| `structure/notes-limits-and-solvers.md` | 11,179 | `42e0cc976f974c50cf9ec243e92e5d6dacae3349d6937cfa24de48b7d1609ffb` |
| `structure/verification-solvers.md` | 90,190 | `6452b4dfe8312e795876198230f746a78537b7abdb19668601511ebf90245f36` |
| `structure/verification-reductions.md` | 17,274 | `46126f1620532822157f8d1e8f652881c388ae27b9a87501bd1753dbace6e137` |
| `structure/v72-pieces-reading.md` | 24,028 | `6d5f82a6c1adea79d18d3bf1a4c2458413636da4aa295924f3b99255ad4ddcfb` |
| `structure/v73-reading.md` | 31,295 | `953aff9a7449cd159bd32eee8b9e06c30ff8037d36ffbc82d5efd6c48c6b3170` |
| `structure/runK-tools-reading.md` | 17,845 | `7c495be9d712aa65241570f6d67f8286ff51cf43015693b4f3ccedcb011d2f2e` |
| `structure/new-kind-4724.md` | 10,197 | `402b242ea58839f2bedb784a8486c036982a5b24d59f9788a196b0440d6f37fc` |
| `structure/construction.md` | 36,379 | `d8896eb1d0941de68c759cbbfe0ab376d3446b06dd0c49f673eadd5ee094a281` |
| `solvers/README.md` | 127,401 | `412e642e3ae14bd75a7ec4764f85e2662c936969962cfe1ec08d8aadde935462` |
| `solvers/RUNBOOK-v7.3-K.md` | 46,912 | `e1d3e761d3c3c9f1c38753003fc8dc6294fcbfe74adf25368d976de4ac4eb439` |
| `solvers/d5-node-spec.md` | 7,494 | `aac54a14acbbeaa56ddd8495a53b0d4c9697ede93e454a862e07bf58f23d9da0` |
| `solvers/SCHEME-bit-path.md` | 8,356 | `381590a5cc2b8dd1249711d493e963a138c143b680e9144ba4b83c069f356b71` |
| `designs/kindD-tree-rules.md` | 17,411 | `af2033aaa0d59fb91d1306ab3e7982998c700944bda94d9c17e328a9379b47c6` |
| `designs/ladder-certified-build.md` | 14,781 | `0d0f650cff0cf50a5c4182625813ccd8d3be36ff16c1df6b4a648e91996b1335` |
| `designs/ladder-runner-packet.md` | 21,878 | `0a9411e80243e852b318aed0027606342143901c473218148bd48c53f006598c` |
| `designs/level7-plateau-trees.md` | 9,523 | `ecae01cb43b83b75b4a2f622d8310055af86a19ec28423dd97dd14b660912402` |
| `designs/level7-D-children.md` | 11,098 | `bd73a92746357b26dd2c1bbf58572366d649c03ed58a18c3eac3bc232706aef7` |
| `designs/theoremE-trees.md` | 21,557 | `c79c1b56f39a9016740eaf1131184d6a2209b93ae212ec027eb2d6bd366acc58` |
| `designs/README.md` | 27,941 | `c49c09778014aa469bf10e94ae453bf3a547fb44c69c0e46e3cabff17695796f` |
| `literature/summary.md` | 43,477 | `c9068cb813c781a55c32cce5f6188da44bc3cb88d9bae5f5e6123b43f1e49cda` |
| `literature/baseline-reproduction.md` | 13,593 | `267572cafba7f61f1fe8032a78615d828ae2f5e5ea01af9c7db394f88602f275` |
| `literature/audit-17-48.md` | 24,984 | `752a8debb509c496ce06730282f1f179f5c9ae70e1dab8756b3a944dbc5ec1cc` |
| `literature/d4-lists.md` | 44,189 | `022c6ce00239bb770823f40690cee65dd5e8973ba157737b96294e6d1693cdc2` |
| `literature/d5-engine.md` | 68,301 | `62e06028ee2ac5e5420b4716dfd329b4e7a0f7f6cad6cb433f1a8edb22a9c9ab` |
| `literature/verification-structure.md` | 20,365 | `309f1fc07d43a43c5f0e08f0c710a54da642d88c18e4af0f64e69e5e67b43852` |
| `literature/finite-game-values.md` | 12,205 | `423cf80cd347ca85fe6e5ae4345ff8824fffebd91c521368cdb7e2cbeb722b24` |
| `verification2/overview-audit.md` | 29,429 | `abdb089fc62e6f7b062489bd9c5ba26d55d01d0276053cdc71e3cd6b5a87ce30` |
| `verification2/d6-light-check.md` | 33,110 | `2cfd90409f3e5b121020e477785d181b25fd96429aada38c765c9ccf5f464071` |
| `verification2/structure-theorem-check.md` | 28,460 | `147eb33e33bfb780e4444e56a9f9cc4ec1edaf2d418836833889a827a9ca1c57` |
| `verification2/universal-nodes-check.md` | 27,771 | `701e57dd4213c814e4d81909e43c5f35b686d630d9c996df714bb335b10bfa02` |
| `verification2/theorem-D-check.md` | 35,215 | `b2d90e38c0eaaba9014855a6907b20ec1116c40956acc6a7f81f70735076bf7d` |
| `verification2/omega-check.md` | 23,908 | `c39d24892f63699f21cbc9fee056cbcb9a178cde8958b7a03eaea124c50e6cf8` |
| `verification2/theorem-E-check.md` | 27,179 | `7565051be37c7b4223a787ef8f9ea2638062c87eb27633bafd91eebf411914e8` |
| `verification2/theorem-F-check.md` | 14,840 | `e4648fb4a55b744d9339dd38443d7c8c04b08d49b52ee9cf736b8da82bc4c724` |
| `verification2/theorem-F-v3-diff.md` | 5,291 | `8dbae005e7be47c81cd97503a076b782396ccf6b179acb1be7151193df25d079` |
| `verification2/theorem-P-C1-check.md` | 13,325 | `b1452faa7a2e94445215710329d4f5428b958d79c5aa65ce7dcfebac629740c7` |
| `verification2/level7-w2-check.md` | 19,726 | `6e138d30840bc32fcae68789841b1c0a66552d9c815dffe96e77de0355bebdc7` |
| `verification2/level7-plateau-check.md` | 15,654 | `d034c227b2b9a775479abde093bce8597e4625b16a1ed6fc24adeab9c10a8db0` |
| `verification2/level7-trees-check.md` | 13,698 | `b228ec0a1ee59a2fdf0201c98458721c470d99d9d0f9ea8d88f0c93b0869381a` |
| `verification2/corollary-S9-check.md` | 17,564 | `379f6cdde8b17f14bde6b514f309f51852d16483770bea3f13b3e030533a5c7e` |
| `verification2/corollary-S9-F-check.md` | 5,417 | `4a5c46d44a45b01ed295222a2ba41ee118624db43d31f5ea28bf54bc46908c88` |
| `verification2/ladder-trees-check.md` | 12,399 | `aa07c05037504bead4aad6bcd09a7a7386cccb702a2b08032a8c1626be25232a` |
| `verification2/recorded-sets-check.md` | 46,680 | `796763956bd1cbfe3371dd897e821de52d97a94a55d6340f7f692858ff5994d2` |
| `verification2/runK-row-addenda.md` | 5,433 | `f42e0c9d1362843c0cec7670399aef0f920c7a08047d4ecdae147d06a2061c62` |
| `verification2/g13-check.md` | 26,803 | `4bbc5c615887656db0c225647ebc6455d8c86f2a9e144ec7bc59096802b1bbbc` |
| `verification2/split-bound-check.md` | 19,548 | `885fd6b79204e38c5747ddec8d7c241d9bcd0e9184551c4a10030be74ff4149c` |
| `verification2/d4list-source-check.md` | 32,955 | `4073eed7348b2e391c895e86a7739c429cb2eb86363d2fa9840a6c995e1f00c5` |
| `verification2/list-tests.md` | 10,850 | `20bffc53943c90c2476cef40b511930a245ad0efea23028d0cf6d5620756d582` |
| `verification2/d5-engine-base-check.md` | 12,851 | `1876add73f23310d889f9d72670dcf83d24696966e0ed72112a01812fb749847` |
| `verification2/d5-engine-v4-check.md` | 12,319 | `cc7d26cd15227618dc0cc785472775147f6e63b50073cd4bb37cbd55f052d92e` |
| `verification2/shallow-addenda-check.md` | 13,190 | `abaef51408222ab7563bfa137e0cfc76c5d79b6578db6abfe717deb96192c3ef` |
| `verification2/shallow-search-check.md` | 22,534 | `c7325b2c0eb08ba4a119aa802f0fdc52a87951a6fd51da2fad8dc1a7bc67e945` |
| `STATUS.md` | 137,860 | `49130e5ff3d1cb85fa7b6fd65c95bf01dce840b5a56105ff08ec0c34289afbdb` |

`literature/credit-and-review.md` does not exist yet.
