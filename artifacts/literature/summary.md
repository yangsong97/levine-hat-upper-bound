# Levine's hat game, two players: literature summary and state of the art

Author: literature agent. Version 9, 2026-12-10, 21:28 UTC (version 1: 2026-11-11; version 2: 2026-11-12; version 3: 2026-11-18, 20:16 UTC; version 4: 2026-11-18, 20:36 UTC; version 5: 2026-11-18, 22:41 UTC; version 6: 2026-12-08, 00:41 UTC; version 7: 2026-12-10, 19:05 UTC; version 8: 2026-12-10, 21:22 UTC). Sub-agent task: none. Status: literature read and proofs of the reductions checked by hand; the computations of the sources are reproduced in `literature/baseline-reproduction.md`, `literature/audit-17-48.md` and `literature/d5-engine.md`.

Changes in versions 8 and 9 (10 December 2026; the version for the public release): the repository [S77] is named by account, commit and date only; remarks on affiliations of named persons are left out; the row $57/160$ of Section 1.1, which carries the confirmation of [Rug], is brought up to date (date of the first public version; the program of [Rug] run by us on 10 December 2026; the row on the page of constant 99), and so is item 5 of Section 1.2.0 (pull request #666 is merged). No bound and no other statement is changed.

Changes in version 7 (version 6 had sha256 `3443461a4692cf2e7a188372d4f652b5c0a2270d47dc4e559f7b35b8e0532f11`): state of 10 December 2026. **(1) One new outside result, no new bound on $V_2$: in the repository of [Rug], since 6 Dec 2026, a computer-assisted proof that no strategy shared by both players wins more than 1433 of 4096 configurations on six hats. (2) A correction: version 6 said that the bound of 1437 wins on six hats is stated in no source; it is stated in the repository of [Rug] since 28 Nov 2026.** Changed: a new Section 1.2.0 before 1.2.1; one clause in the entry [Rug] of Section 2; the row $h=6$ and a new correction in Section 7; item 7 of Section 8. Nothing else is changed; Sections 1.2.1 and 1.2.2 stay as the states of 8 December and 18 November.

Changes in version 6 (version 5 had sha256 `6d118020ee00c478d53c85181226a6c383cdf3cf6a4e4ed83739fdf31d9ef619`): literature search repeated on 2026-12-08, with two new sources. **(1) [S77]: a public repository of 5 Dec 2026 announces $V_2\le449/1280=0.35078125$, which is below this workstream's bound; its manuscript and certificates are not public, so the claim cannot be checked. (2) [Rug]: a preprint of 28 Nov 2026 (F. Ruget, HAL) confirms $\max H_4=57/160$ with an independent program, proves $V_3\le27/80$, and publishes that 358 is the best count on five hats, which versions 2 to 5 of this summary called a result found nowhere else.** Changed: two rows and the three-player line in Section 1.1; Section 1.2 has a new first part for 8 December, and its old text is kept as the state of 18 November; Section 1.3 (the comparisons carry dates now); two entries in Section 2; one paragraph in Section 4.3; the row $h=5$, the paragraph after the table and a new correction in Section 7; items 6 and 7 of Section 8. Sections 3, 5 and 6 are unchanged. No number of versions 1 to 5 is changed.

Changes in version 5 (version 4 had sha256 `1b31cf4e6f1bfc477f2bf09ca776a4c17631ee9e2cd3adad706357a9d6f35993`): versions 1 to 4 called the repository [Y] "AI-assisted" as if the publication said so. Neither its note nor its README mentions an AI model; the source is the commit records. Changed in three places: the status column of the rows $57/160$ and $17/48$ in Section 1.1, and the entry [Y] in Section 2. In the row of [Q] the source of "AI-assisted" is now named (the README of [Q] says it). No number, no section number and no other statement is changed.

Changes in version 4 (2026-11-18, same day as version 3): **the section and theorem numbers of [BFG+] were wrong in versions 1 to 3 and are corrected**, checked against the published PDF (Integers 21A, A8): the matrix game is Section 3 of [BFG+] (3.1, 3.2, 3.4; I had written 4.1, 4.2, 4.4), the strategies are Section 2 (I had written 3), the Convergence Theorem is Theorem 4 and the bound for cyclic matrices Theorem 5 (I had written 5 and 6), the lemma on dual strategies is Lemma 7 (I had written D.1). The other numbers (Theorems 1, 2, 9, 10, 11, Conjecture 2, Remark 1, Appendices A, C, D, "Future Directions") were right. The hint bound is stated and argued in the text of [BFG+] Sec. 3.4; it is not a numbered lemma there (Section 3.2 below says so now). Nothing else is changed against version 3.

Changes in version 3: literature search repeated on 2026-11-18 (Section 1.2 rewritten: nothing new that touches a bound; the repository [Y] is unchanged); no row of Section 1.1 changes its content; decimals that are quoted as bounds are now rounded in the safe direction (Sections 1.1, 1.2, 1.3, 4.1, 8); bibliographic data of [BFG+], [FKK], [AFKK], [HT], [BCCZW], [MO] and [Y] checked against the sources and completed in Section 2 (one correction: the intermediate arXiv version of [BFG+] is by Kariv, van Alten and Yeroshkin, not by "Buhler et al."); the sentence "zbMATH was not available to me" of version 2 is withdrawn (Section 1.2).

Changes in version 2: literature search repeated on 2026-11-12; Section 1 rewritten (every bound with source, date and whether we re-checked it; result of the search; this workstream's bound); new sources [W], [Q], [OEIS], [LY], [Bank] in Section 2; status remarks brought up to date in Sections 3.5, 4 and 5.3; prior work on finite stacks corrected in Section 7; two items added in Section 8.

Conventions. Players A (Alice) and B (Bob). Stacks $X=(X_1,X_2,\dots)$ on A and $Z=(Z_1,Z_2,\dots)$ on B, i.i.d. fair bits, 1 = black. A names an index $f(Z)$ of her own stack, B names $g(X)$. They win iff $X_{f(Z)}=1$ and $Z_{g(X)}=1$. $V_2^{(h)}$ is the optimum with stacks of height $h$, and $V_2=\sup_h V_2^{(h)}=\lim_h V_2^{(h)}$ (this is the definition used in all sources; for infinite stacks one restricts to measurable strategies, because with the axiom of choice non-measurable strategies win almost surely, [BFG+] App. A).

Each statement below is tagged: **[proved in source]**, **[computed in source]**, **[checked by me]** (I re-derived the proof), **[my remark]** (not in the sources, proof included), **[claimed, unreviewed]**, **[conjecture]**.

---

## 1. Headline: bounds on $V_2$

### 1.1 Every bound published or posted, with source, date and whether we re-checked it

"Re-checked by us" refers to the agents of this workstream. "Read only" means that nobody here re-derived or recomputed the bound.

**Lower bounds on $V_2$ (classical strategies).**

| Value | Source | Date | Status in the source | Re-checked by us |
|---|---|---|---|---|
| $1/3$, then $22/63$ ($>0.349206$) | first-black-hat strategy (Khovanova's blog); three-hat strategy with reset (Roche), reported in [W] | 2011; 2013 to 2014 | elementary; superseded | not separately (the count 22 of 64 at three hats is recomputed in `literature/finite-game-values.md`) |
| $7/20=0.35$ | Carter, Reyes, Rosenberg, Tiefenbruck (proof reproduced in [W]); Kariv and Yeroshkin (arXiv:1407.4711v1); [BFG+] Thm 2; [OEIS]; further strategies of the same value in [BCCZW] | 1 April 2014 ([W]); 17 Jul 2014 (arXiv v1); 2021 ([BFG+]) | proved, elementary; **best lower bound**, conjectured optimal | yes: own proof of $V_2^{(h)}\ge\frac7{20}-\frac{3}{5\cdot4^h}$ and of the block-skipping step, with exact evaluation for $h\le8$ (`literature/finite-game-values.md`, `literature/verification-structure.md`) |

**Upper bounds on $V_2$.**

| Value | Source | Date | Status in the source | Re-checked by us |
|---|---|---|---|---|
| $3/8=0.375$ | Stromquist (reported in [W]); Alon; [MO]; [BFG+] Thm 1 | 2014 ([W]); 2019 ([MO]); 2021 ([BFG+]) | proved, elementary | yes: proof re-derived in three forms (Section 6.1) |
| $0.37406$, then $0.37193$ | Heilman–Tamuz [HT] | 12 Mar 2025 (arXiv v1, the only version) | proved, no computer; preprint | **no: read only** (argument summarised in Section 6.2; constants not recomputed) |
| $81/224$ ($\le0.361608$) | [BFG+] Sec. 3.1 | 2021 (Integers 21A; arXiv v8 of 27 Jun 2021) | **best peer-reviewed bound**; exhaustive computer search | yes: two agents, independent codes, both exhaustive and exact (`literature/baseline-reproduction.md`) |
| $3795217/10582656$ ($\le0.358627$) | write-up of 2 Nov 2026 in repo [Y] | 2 Nov 2026 | claimed, unreviewed; superseded | its own argument not re-checked; the value follows from the verified $57/160$ |
| $57/160=0.35625$ | repo [Y], "Theorem 1" ($\max H_4 = 57/160$ exactly) | 6 Nov 2026 (first commit of the repository; unchanged in the snapshot of 10 Nov 2026) | claimed; not peer reviewed, as the note says itself; the commit records name an AI model as author and co-author (Section 2, [Y]). **Since 28 Nov 2026 confirmed outside:** [Rug], Section 6: "we confirmed this value and its 11 classes of optimal solutions with a program written independently". Since 10 Dec 2026 recorded with that confirmation on the page of constant 99 of `teorth/optimizationproblems` (pull request #666), with the marker that the page uses for bounds whose verification is minimal | yes: written proof and two agents with independent exact branch-and-bound codes (`literature/baseline-reproduction.md`); since 19 Nov 2026 two more programs of other agents. The program of [Rug], public with its log at the tag `hats-paper-v1` of its repository, was compiled and run by us on 10 Dec 2026: 1,008,259 complete partitions scored, 47 equal to $57/160$, none above, the same 47 partitions and the same 11 orbits as the published log; a script of our own scores one partition of each of the 11 classes at exactly $57/160$ (Section 1.2.0, item 4; files in `tao-repo/pr2-checks.zip`) |
| $2383/6720$ ($\le0.354614$) | repo [Y], first version of "Theorem 2" | 6 Nov 2026 (first commit) | claimed, unreviewed; superseded | its run not re-checked; the value follows from the verified $17/48$ |
| $17/48$ ($\le0.354167$) | repo [Y], "Theorem 2" ($\max H_5 \le 17/48$), commit `22a8342` | 10 Nov 2026 | **the lowest outside bound whose argument and programs are public** (state of 8 Dec 2026; until 4 Dec 2026 also the lowest outside claim); not peer reviewed, as the note says itself; the commit records name an AI model as author and co-author (Section 2, [Y]) | yes: audit (proofs re-derived, code read in full, all 57 chunks rerun, inputs reproduced independently: `literature/audit-17-48.md`) and, since 2026-11-12, two engines written in this workstream without the authors' code (`literature/d5-engine.md`; the solvers agent's engine) |
| $449/1280=0.35078125$ | repo [S77], README: "The report states the computer-assisted upper bound $7/20\le V_2\le449/1280$" | 5 Dec 2026 (the only commit) | **announced; cannot be checked:** the manuscript and the certificates are named in a manifest and are not in the repository. ChatGPT-assisted and not a formal proof, by the README; not on arXiv; not peer reviewed. **The lowest value announced anywhere, below this workstream's bound** | **no: nothing to check is public.** Read only: the README and four further files |

**A claim for a different game (not a bound on $V_2$).**

| Value | Source | Date | Status in the source | Re-checked by us |
|---|---|---|---|---|
| strategies with one shared Bell pair: $1517/4352\approx0.348575$ at four hats, $1463/4160\approx0.351683$ at five hats, $7781/22100=\frac7{20}+\frac{23}{11050}\approx0.352081$ for infinite stacks | [Q] | 27 Oct 2026 (paper), 28 Oct 2026 (commit) | unreviewed; AI-assisted, as its README says (Section 2, [Q]); Lean formalisation of the four-hat part only | **no: read only** |

This is the only value above $7/20$ that anyone claims, and it is for a different game: the players share an entangled state. It is a lower bound on the value with entanglement, not on $V_2$, and [Q] says so; [Q] quotes $7/20$ and $81/224$ as the classical bounds.

Conjecture ([BFG+] Conj. 2, [AFKK], [BCCZW]): $V_2 = 7/20$.

### 1.2 Result of the search

#### 1.2.0 State on 2026-12-10 (looked up between 17:09 and 19:02 UTC; item 5 again at 21:20 UTC): what changed since 8 December

Tags: **[tested]** = I ran it or looked it up myself today; **[read]** = read in the named source; **[inferred]** = my conclusion.

1. **No new bound on $V_2$ and no new claim of one** [tested, within the limits of item 6]. [S77] is unchanged: still the single commit `b37d049` of 5 Dec 2026, manuscript and certificates not public. [Y] is unchanged: three commits, last push 2026-11-10 21:05:10 UTC. [Rug] is still version 1 on HAL (record last modified 1 Dec 2026).
2. **New outside result on finite stacks (six hats, one shared strategy)** [read; parts tested]. The repository of [Rug] has a commit after the tag of the preprint: `ee0b1ff82d8c44cc9883922029b83c178c2103d4` of 6 Dec 2026, tag `hats-six-hats`, directory `research/hats/six-hats/`. It records a computer-assisted proof that no strategy shared by both players wins more than 1433 of the 4096 configurations on six hats: an integer program split into 15,684 cases, each closed by SCIP 10 in floating point and again in exact rational arithmetic, about 4,770 thread-hours, no certificate. Open there: two different strategies. It also gives the bound 1448 for two different strategies (sum of six weight-class bounds). I confirmed with programs of my own that the tree of cases is complete, that the solver logs say what the record says and that the model is the game; I solved no case again (no SCIP here). Details: `literature/finite-game-values.md`, version 5, Section 6. Why it is not in 1.2.1: on 8 December I had read the preprint and not its repository.
3. **Correction on the bound 1437 for six hats** [read]. The file `docs/papers/hats/open-questions.md` of that repository, at the tag `hats-paper-v1` (commit `283be0dfee162d8ba6ea65bb631538f11a61d49d`, 28 Nov 2026), says that $H_5\le17/48$ "would give at most 1,437 hits on six hats, against our 1,448". So the statement of version 6 that 1437 is stated in no source was wrong (Section 7, correction of version 7).
4. **$57/160$: the outside confirmation can be re-run** [tested]. The program behind the sentence of [Rug] Section 6 is public at the tag (`research/hats/hint-search/hint4.c`, with its log). I compiled and ran it today: 11,215,821,171 nodes, 1,008,259 complete partitions scored, 47 equal to $57/160$, none above, the same 47 partitions and the same 11 orbits (250,880 partitions) as the published log; 22 minutes on 4 cores. A script of my own scores one partition of each of the 11 classes, and the optimum printed in [Y], at exactly $57/160$. The two programs share no code. Details: `tao-repo/pr2-notes.md`; files: `tao-repo/pr2-checks.zip`. This is the same program on another machine, so it is no third confirmation.
5. **Where the bounds are recorded in public since 8 December** [tested]: the page of constant 99 in `teorth/optimizationproblems` (T. Tao's collection of optimization constants). It records $7/20\le C_{99}$, the certified upper bound $81/224$, and $57/160$ and $17/48$ of [Y], both with the marker that the page uses for bounds whose verification is minimal; the row $57/160$ records the confirmation of [Rug]. Pull requests: #626 (the page with the bounds of the literature; from this workstream; merged 9 Dec 2026), #648 (the row $17/48$; opened from the account that owns [Y], not prepared in this workstream; merged 10 Dec 2026), #666 (a history row $57/160$ with the confirmation of [Rug]; from this workstream; opened 10 Dec 2026, 18:32 UTC, and merged the same day at 19:54 UTC as submitted, with the marker kept and the summary cell of the constant unchanged). The page names neither this workstream's bound nor $449/1280$.
6. Searched today: GitHub, through its public interface, for [Y], [S77] and the repository of [Rug] (commits, tags, releases); the HAL record of [Rug]; three general web searches (six hats and 1433; a new upper bound in 2026; Ruget and six hats), which returned the known sources and [Bank] only. **Not repeated today:** the arXiv listings, Semantic Scholar, OpenAlex, zbMATH, OEIS, MathOverflow. So "no new claim" in item 1 rests on the three repositories, HAL and the web searches.

#### 1.2.1 Search of 2026-12-08, 00:16 to 00:36 UTC: the state of knowledge on 8 December 2026

**Two new sources. One of them announces an upper bound on $V_2$ below every bound of this workstream.** Each line **[read by me today in the source]** unless marked.

1. **[S77], announced $V_2\le449/1280$.** Repository `sheilman77/levine_hat_problem`, created 2026-12-05 03:09 UTC, one commit `b37d049a8485639b14457024402c46c7a79538d4` of 03:27 UTC, one branch, no release, no fork, no issue; unchanged at 00:36 UTC on 8 December.
   - The README: "This distribution accompanies **Levine's two-player hat game: the best upper bound obtained**. The report states the computer-assisted upper bound $\frac7{20}\le V_2\le\frac{449}{1280}=0.35078125$. The theorem depends on the analytic reduction in the manuscript and the finite certificate included here. The sharp unrestricted upper bound 0.35 and an unrestricted upper bound below 0.3501 remain unproved by this work."
   - **What is public:** seven files (README, `REPRODUCING.md`, `ACKNOWLEDGMENTS.md`, `PROVENANCE.json`, `release_manifest.json` and two git files). **What is not:** the manuscript (a PDF of 221,233 bytes and its TeX source of 96,377 bytes, by the manifest) and the two certificate trees (26,905 files, 165 MB by the manifest; 26,855 files in the larger one). `PROVENANCE.json` has `"repository_deposit_status": "prepared_for_user_upload"`. So the method, the statement of the theorem and the certificate cannot be read by anybody outside today.
   - By the README: the work is "ChatGPT-assisted" (a grant of OpenAI); "This distribution is not a proof-assistant formalization"; "The global classification and recursive coupling trees were not all rerun during packaging"; the default check "does **not** traverse every original search tree". It cites "Frédéric Ruget's HAL paper and Yang Song's public GitHub note" and says that "Song's reported unrestricted bound 17/48 is distinguished from this package's 449/1280 result".
   - Not on arXiv (searches below), no journal, no HAL entry.
   - Arithmetic **[my remark]**: $449/1280=\frac7{20}+\frac1{1280}=\frac7{20}+\frac1{10\cdot2^7}$. This workstream's bound is larger by about $0.000632$; the limit of the route of this workstream ($299651/853440$, at most $0.3511097$) is larger too. What the number is the value of, I cannot say: the manuscript is not public.
2. **[Rug]: F. Ruget, "New bounds in Levine's hat game, and a substitution theorem", HAL hal-05886729, version 1, 28 Nov 2026.** Read in full (18 pages and a cover page; the proofs of its appendix read, not re-derived). It claims no new bound on $V_2$. What matters here:
   - It gives the known bounds as $7/20\le V_2\le81/224$ and adds: "The upper bound was lowered to 57/160 and then to 17/48 according to a recent computer-assisted note that has not been reviewed" (the repository [Y]).
   - Section 6: $H_4=57/160$, "we confirmed this value and its 11 classes of optimal solutions with a program written independently". **The first confirmation of $57/160$ by somebody outside this workstream and outside [Y].** It does not say that it checked $17/48$.
   - Proposition 17 (in Lean, with a bound on $H_d$ as a hypothesis): two strategies on $d+1$ hats win at most $2^d+2^{d+1}(2^{d+1}-2)H_d$ pairs. "With $H_4=57/160$ the proposition gives 358 as the best score on five hats, also for two different strategies, which answers a question of [Wagon]". **This is the result of `literature/finite-game-values.md`, Section 3. It is published there first; see the correction in Section 7.**
   - The pattern: with its strategies $C_{d+1}$ the inequality of Proposition 17 is an equality for $d=1,\dots,4$, the best partitions of [Y] for $d=5,6$ give the same values, "So $H_d\ge\frac7{20}+\Theta(2^{-d})$; if equality persists for every $d$, then $H_d\to7/20$ and the conjecture follows". This is the pattern of Section 4.3 below, with a reason for the lower bound.
   - Theorem 18 (a program, not Lean): $V_3\le27/80$.
   - Two strategies for the same count; lower bounds for a biased coin; the best counts 1, 5, 22, 89 and 358 on one to five hats by exhaustive search, and 1433 found and not exceeded on six hats.
   - "Declaration on the use of AI tools": written "in collaboration with Claude", most of the text drafted by the model; every numbered statement of its Sections 2 to 5 is checked in Lean, by its account. Sources: `github.com/douzebis/blog.atlant.is` (not read by me).
3. Answers to the four questions of 18 November, for 8 December: (1) Does anybody claim an upper bound on $V_2$ below $17/48$, or below ours? **Yes: [S77], below both, as an announcement without a public proof.** (2) A classical lower bound above $7/20$? No. (3) Has the repository [Y] changed? No (three commits, last push 2026-11-10 21:05:10 UTC, no fork, no issue). (4) New texts on the game since 18 November? Two: [Rug] and [S77].
4. Searched today: arXiv (the records of the five papers; all fields for "Levine" and "hat"; abstracts with "hat puzzle", "hat game" or "hat problem", newest first: the newest is still arXiv:2611.11759 on another game; [HT] has one version, [BCCZW] is at v2, [BFG+] at v8); HAL (two queries: one entry, [Rug]); a general web search (eight queries); GitHub (the repositories [Y] and [S77] through its public interface); MathOverflow 326669 (last activity 6 Apr 2019); the journal file of [BFG+], Khovanova's post and [W] (read again). Not repeated today: Semantic Scholar, OpenAlex, zbMATH, OEIS, the blog of Kalai, the repositories [Q] and of [BCCZW]. **How [S77] and [Rug] were missed, and found:** [S77] was created after the search of 18 November. [Rug] was submitted on 28 November, also after it; HAL was not among the services I searched before today. Both came up in a general web search made to re-check references for another task.
5. Not covered: as in 1.2.2. In particular a text of the manuscript of [S77] may exist where I did not look.

#### 1.2.2 Search of 2026-11-18, 20:01 to 20:08 UTC (earlier searches: 2026-11-11 and 2026-11-12, 23:36 to 23:52 UTC). The state of 18 November; superseded by 1.2.1 where they differ

**On 18 November 2026: no source claims an upper bound on $V_2$ below $17/48$ ($\le0.354167$); in particular none claims one below this workstream's $0.3514131$. No source claims a classical lower bound above $7/20$.** This is the result of 12 November, and the search of 18 November does not change it. **Since 5 December 2026 the first sentence is no longer true (1.2.1).**

The four questions of 18 November, each **[checked by me today, in the sources named below]**:

1. Does anybody claim an upper bound on $V_2$ below $17/48$, or below ours? No.
2. Does anybody claim a classical lower bound above $7/20$? No. (The only value above $7/20$ is still that of [Q], for the game with shared entanglement.)
3. Has the repository [Y] changed? No. GitHub reports three commits, the last one `22a83421f4cdcb70a0ad3df4ee82145335772f37` of 2026-11-10 21:05:08 UTC (last push 2026-11-10 21:05:10 UTC), one branch, no forks, no open issues. Its claim is still $V_2\le17/48$.
4. Is there a new paper or post on the game since 12 November? None found.

Searched on 18 November (the sources of 12 November, and three more that are marked "new"):

- **arXiv API**, twelve queries: "Levine" with "hat" or "hats" in titles, abstracts and all fields; "hat puzzle", "hat game", "hat problem"; and every submission from 1 to 18 November 2026 with "hat" or "hats" in the title, or in the abstract together with "stack", "Levine", "puzzle" or "game". The newest paper on the game is still [BCCZW] v2 (19 Apr 2026); [HT] still has one version; [BFG+] is at v8. The hat papers of November are about other games: arXiv:2611.11759 (9 Nov 2026; Baziotis, Park, Youn; the quantum value of a two-player game with one hat each in which a player guesses his colour or passes), arXiv:2611.11623 and arXiv:2611.04577 (hat guessing), arXiv:2511.09154v2 (revised 15 Nov 2026; hat-guessing puzzles). None of them mentions Levine's game in title or abstract; I read the introduction of the first, which is on a different game.
- **Semantic Scholar**, citation lists of arXiv:1407.4711 (2 citing papers), 2208.06858 (6), 2503.09042 (2), 2508.01737 (0), 2103.01541 (2): the newest citing paper is arXiv:2608.18963 (19 Aug 2026), which cites [AFKK] for independent sets and is not on the game. **OpenAlex (new)**: the same citing papers; its title search finds nothing else on the game.
- **zbMATH Open (new)**: entries for [BFG+] (two: the journal article and a reprint in a book, see Section 2), [AFKK], and preprint entries for [FKK], [HT], [BCCZW]; nothing else on the game. Version 2 of this summary said that zbMATH was not available to me. That was wrong: its public interface is open, and I had not tried it.
- **GitHub repository search**, six queries: three repositories, [Y], [Q] and the code of [BCCZW], all unchanged ([Q]: one commit of 28 Oct 2026; code of [BCCZW]: last commit 19 Apr 2026). The pull request of [Bank] was closed on 25 Oct 2026 and has not changed.
- **General web search**, sixteen queries: nothing new.
- **MathOverflow 326669** (through the Stack Exchange interface): last activity on the question 6 Apr 2019, newest comment 25 Apr 2022. Searches on MathOverflow and on Mathematics Stack Exchange (new): no other question on the game.
- **OEIS** A345255, A345257: last edited 8 Mar 2024; no other entry on the game.
- **Blogs**: Kalai (newest posts 17 and 7 Nov 2026, not on the game); Khovanova (newest post 18 Nov 2026, not on the game; the newest comment under the post of 2011 is of 2021).
- **[W]**: the server dates the page 16 Jun 2023 (sha256 of the HTML today `0e86f0a24b84d8f5797309e6aeb6c094418e70bf1dcee582b347582607aad35d`; I recorded no hash on 12 November, so "unchanged" rests on the server date).

From the earlier searches, unchanged: the newest text of [BCCZW] keeps $7/20$ and $81/224$ as the bounds; the human's "recently improved using computation" is either $81/224$ (2021) or the repo [Y] (Nov 2026).

Not covered by the search: sources that these services do not index; journal articles without a preprint; talks; private communication; text in languages other than English; anything posted after the search. MathSciNet was not available to me. GitHub's search inside files needs an account and was not used. Social media were seen only through the general web search. The acknowledgements of [BCCZW] mention work on the problem by Kuo-Han Ku that was presented to its authors; I found no public text of it **[only read]**.

### 1.3 This workstream's bound (ours, unpublished)

The best bound of this workstream (unchanged on 2026-11-18 and on 2026-12-08) is

$$V_2\le\frac{1785064249}{5079674880}\qquad(\le0.3514131;\ \text{gap to }7/20\text{ at most }0.0014131),$$

listed in `STATUS.md` on 2026-11-12 at 23:34 UTC (leaderboard row "Level 7, full rung at the next level-5 floor, with a fifth kind F"; line 46 of `STATUS.md`, on 12 and on 18 November). It is **ours and unpublished**: produced by the AI agents of this workstream, not peer reviewed, not posted anywhere; its verification is internal to the workstream (written proofs, and several agents with separately written programs). It is below $17/48$ by about $0.00275$ and below the best peer-reviewed bound $81/224$ by about $0.0102$. **When it was listed, on 12 November 2026, and until 4 December 2026, it was below every upper bound that our searches found claimed anywhere. Since 5 December 2026 it is above the announced $449/1280$ of [S77] by about $0.000632$.** In percentage points above $7/20$: $81/224$ leaves $1.1608$, $17/48$ leaves $0.4167$, ours leaves at most $0.1414$, the announced $449/1280$ leaves $0.0782$ (each rounded up). Of the gap that $17/48$ leaves, ours closes $66.0\%$ and the announced value $81.25\%$. On 8 December none of the three is refereed; the argument and the programs behind $17/48$ are public, those behind ours and behind $449/1280$ are not.

The method is the matrix hint of Section 3 with affine hints of dimension $D\ge10$, an oscillation correction, complete lists at levels 4 and 5, and structure theorems for levels 6 and 7 (`reductions/proof-overview.md`). What is proven, what is computed, who checked what, and the caveats (i) to (vii) are stated in that row of `STATUS.md`. They are not repeated here; the row is the reference. My own checks behind that row are the $d=4$ input list (`literature/d4-lists.md`, `literature/d4cut4722-bytecmp.md`) and the line-by-line check of the expected record of run K (`literature/expcheck-runK.zip`). I did not check the theory for levels 6 and 7 or the completeness of run K.

The leaderboard also has a computer-free bound $83/224$ ($\le0.370536$) found in this workstream, which is below the $0.37193$ of [HT]. It is ours and unpublished as well, and I did not check it myself. ([S77] says nothing public on a bound without a computer.)

**Remark on [Q] [my remark; conditional].** [Q] states its quantum advantage for five or more hats and for infinite stacks as conditional on the conjecture $V_2=7/20$, because $81/224$ is above its values. Since $V_2^{(h)}\le V_2$, the bound above would give $V_2^{(h)}\le0.3514131<1463/4160\le Q_h$ for every $h\ge5$, and $V_2<7781/22100$: an unconditional separation, provided that the constructions of [Q] are correct (not checked by us, and outside its Lean formalisation) and that our bound stands. (The announced $449/1280$ of [S77] would give the same, if it stands.) $17/48$ does not suffice for this; the leaderboard rows from $49218161/139991040$ ($\le0.351581$) on do. For five hats alone the exact classical value $358/1024$ is in [Rug] (28 Nov 2026) and in `literature/finite-game-values.md` (ours, unpublished), both from $\max H_4=57/160$; [Q] has it only from a floating-point solver.

For $n$ players: $V_n$ is strictly decreasing ([BFG+] Thm 11, [FKK], [AFKK]); $V_3 \le 89/256 = 0.34765625 < 7/20$ ([BFG+] Thm 9, cascaded hints, computer search), and since 28 Nov 2026 $V_3\le27/80=0.3375$ ([Rug] Thm 18, a search by program with a new hint for the second player; read only); [Rug] also raises the lower bounds for $V_3$, $V_4$, $V_5$ (checked in Lean, by its account); $V_n \ge (1-o(1))/\log_2 n$ (Winkler); $V_n\to 0$ is Levine's conjecture, open.

---

## 2. Sources

- **[BFG+]** J. Buhler, C. Freiling, R. Graham, J. Kariv, J. R. Roche, M. Tiefenbruck, C. Van Alten, D. Yeroshkin, *On Levine's notorious hat puzzle*, Integers 21A (2021), Paper A8, 52 pp. (Ron Graham Memorial Volume; received 26 Feb 2021, accepted 22 Jun 2021, published 23 Aug 2021). https://math.colgate.edu/~integers/graham8/graham8.pdf . arXiv:1407.4711v8 (27 Jun 2021), https://arxiv.org/abs/1407.4711 . Reprinted in: B. M. Landman, F. Luca, M. B. Nathanson, J. Nešetřil, A. Robertson (eds.), *Number Theory and Combinatorics: A Collection in Honor of the Mathematics of Ronald Graham*, De Gruyter Proceedings in Mathematics, De Gruyter, Berlin, 2022, pp. 115–165 (zbMATH; Crossref gives 115–166), doi:10.1515/9783110754216-008 (this is the "[BFG+22]" of [HT]; I have not seen the book). Earlier arXiv versions under other titles and author lists: v1 (17 Jul 2014), J. Kariv, D. Yeroshkin, *On a certain cooperative hat game*; v5 (30 Aug 2017), J. Kariv, C. van Alten, D. Yeroshkin, *Computing optimal strategies for a cooperative hat game* (version 2 of this summary gave "Buhler et al." as its authors: wrong); v6 (11 Mar 2021), the eight authors, *On Levine's infamous hat puzzle*. A text with the title of v5 is at https://mathweb.ucsd.edu/~ronspubs/pre_hat_game.pdf (not re-read today).
- **[FKK]** E. Friedgut, G. Kalai, G. Kindler, *The success probability in Lionel Levine's hat problem is strictly decreasing with the number of players, and this is related to interesting questions regarding Hamming powers of Kneser graphs and independent sets in random subgraphs*, arXiv:2103.01541v3 (9 Mar 2021; v1 2 Mar 2021). https://arxiv.org/abs/2103.01541 . Preprint only; its content went into [AFKK] (arXiv notes the overlap).
- **[AFKK]** N. Alon, E. Friedgut, G. Kalai, G. Kindler, *The success probability in Levine's hat problem, and independent sets in graphs*, SIAM J. Discrete Math. 37 (2023), no. 4, 2717–2729 (published 20 Nov 2023), doi:10.1137/22M1515975; arXiv:2208.06858v2 (21 Aug 2023; v1 14 Aug 2022). https://arxiv.org/abs/2208.06858
- **[HT]** S. Heilman, O. Tamuz, *A Fourier approach to Levine's hat puzzle*, arXiv:2503.09042v1 (12 Mar 2025; the only version). https://arxiv.org/abs/2503.09042 . No journal version found (arXiv, Crossref, zbMATH, 18 Nov 2026).
- **[BCCZW]** C. Bouquet, S. Chikhi, T. Charles, Y. Zhou, E. Wang, *An analytical framework for the Levine hats problem: new strategies, bounds and generalizations*, arXiv:2508.01737v2 (19 Apr 2026; v1 3 Aug 2025), 40 pages. https://arxiv.org/abs/2508.01737 . No journal version found (18 Nov 2026). Code: https://github.com/RayaneChikhi/An_analytical-framework_for-the_Levine-hats_problem
- **[MO]** G. Aubrun (question, 29 Mar 2019), *Guessing each other's coins*, MathOverflow 326669, with answers by "mihaild" (30 Mar 2019) and É. Maurel-Segala (2 Apr 2019) and comments. https://mathoverflow.net/questions/326669/
- **[Y]** GitHub `yangsong97/levine-hat-bounds`, commit `22a83421f4cdcb70a0ad3df4ee82145335772f37` (2026-11-10), "V2 <= 17/48". https://github.com/yangsong97/levine-hat-bounds . Three commits (6, 10 and 10 Nov 2026). The note in it (`paper/paper.md`, *Exact referee relaxations for Levine's two-player hat problem*, "Nov 4, 2026, revised Nov 10, 2026") is signed "@Yang"; the page of constant 99 in `teorth/optimizationproblems` cites it as "Y. Song" (its reference [Song2026], added through pull request #648 from the account that owns the repository). Not peer reviewed (the note says so itself: "computer-assisted and not yet peer reviewed"). Neither the note nor the README mentions an AI model; the commit records do: all three commits carry the author name "Claude" and the line "Co-Authored-By: Claude Opus 5.5". **Snapshot: `literature/yangsong97-levine-hat-bounds-22a8342.zip`** (whole tree without `.git`). Paper: `paper/paper.md`; earlier write-up: `paper/write-up-2026-11-02.md`; run record: `COMPUTATION.md`.
- **[Rug]** F. Ruget, *New bounds in Levine's hat game, and a substitution theorem*, preprint, HAL hal-05886729, version 1, submitted 28 Nov 2026 (the only version on 8 Dec 2026), 18 pages, licence CC BY 4.0. https://hal.science/hal-05886729v1 . The file of HAL: 625,260 bytes, sha256 `da97f764875499b030c213cff84fbf4844a8058dbc0f139e618a9247271a6e91` (not put into the shared folder; the licence would allow it). The author's name is also on the entries [OEIS]. Not peer reviewed. It declares a collaboration with an AI model (Claude) for the mathematics, the programs, the formal proofs and the text; statements of its Sections 2 to 5 are checked in Lean 4, the upper bound for three players and Sections 6 and 7 rest on programs, as it says. Sources and an account on the web: https://github.com/douzebis/blog.atlant.is (not read on 8 Dec 2026; read in part on 10 Dec 2026: the tag `hats-paper-v1` is commit `283be0dfee162d8ba6ea65bb631538f11a61d49d` of 28 Nov 2026 and holds the programs of the preprint; the tag `hats-six-hats` is commit `ee0b1ff82d8c44cc9883922029b83c178c2103d4` of 6 Dec 2026, see Section 1.2.0; the files I read carry MIT licence lines). Its three blog posts of 2020 on the strategies are cited there with an archive copy of 28 Sep 2020 (not read).
- **[S77]** GitHub `sheilman77/levine_hat_problem`, "Upper Bounds on Levine's Two Hat Problem", commit `b37d049a8485639b14457024402c46c7a79538d4` (5 Dec 2026, the only commit). https://github.com/sheilman77/levine_hat_problem . README: *Levine's two-player hat problem: computational accompaniment*; it announces $V_2\le449/1280$ and names a report *Levine's two-player hat game: the best upper bound obtained*, which is not in the repository. sha256 of the files read: README.md `da08e6edfa05d187e3f4336296fb6d7609b93e4842c3774a99b72eb2c0563aa3`, REPRODUCING.md `f0a2b08d7a10de65ffc2787dffe94de686b2c56e6fde842b02e070a9ad3173f9`, PROVENANCE.json `ea627eb82c59eaebf30688f5f4544e0cf3b41002723211a048559ff19b069660`, release_manifest.json `4bd8b2e5ed00cb4f9849430d0a101f3a82b68ee498e01710993d53987a295f49`. No licence. Not peer reviewed.
- **[W]** S. Wagon, *An infinitely puzzling hat problem*, Problem of the Week 1179, solution notes dated 1 April 2014. http://stanwagon.com/potw/current_solutions/s1179.html . Not a paper: results are reported without proofs, except for the $7/20$ strategy. Used here: Roche's $22/63$ strategy; $89/256$ optimal at four hats, asymmetric strategies included (integer programming by Roche and Wagon; by hand by Stromquist); $358/1024$ optimal among symmetric five-hat strategies (integer programming, confirmed by R. Pratt), with the unrestricted case asked as a question; explicit symmetric strategies of Carter and Reyes that win 1433, 5734 and 22937 configurations at 6, 7 and 8 hats; the $7/20$ strategy of Tiefenbruck, Reyes, Carter and Rosenberg with its proof; Stromquist's upper bounds $3/8$ for $V_2$ and 1496 wins at six hats.
- **[Q]** GitHub `emzeay/quantum-levine-hats`, commit `c60afb72d6071cd7cd4e31a597592e6a2c5b19da` (28 Oct 2026, the only commit); paper *Entanglement in Levine's Hat Game: Finite and Infinite Strategies with One Bell Pair*, dated 27 October 2026, no author named other than the repository. https://github.com/emzeay/quantum-levine-hats . Not peer reviewed; the README says the project "used OpenAI's Codex for exploration, Lean formalization, and initial drafting". The Lean 4 development covers the four-hat strategy and its extension by four-hat blocks (values tending to $125/357\approx0.350140$) and the classical four-hat optimum $89/256$; the five-hat strategy and the value $7781/22100$ are in the paper only. **Copy of the paper: `literature/quantum-levine-hats-paper-c60afb7.pdf`** (sha256 `2ff8e967c7eb8ad4946fa98ee0bdcb96a92967e42d7625c3277c494b52a07b41`).
- **[OEIS]** F. Ruget, A345255 (*Carter and Reyes sequence for the game of countably infinitely many hats*) and A345257 (*Tiefenbruck sequence for the game of countably infinitely many hats*), 12 Jun 2021. https://oeis.org/A345255 , https://oeis.org/A345257 . Two strategies of value $7/20$ written as integer sequences; the entries call it "an open problem whether strategies can achieve results better than 7/20". (They state the game with the colours exchanged.)
- **[LY]** Lei Yu, *On Average Distance, Level-1 Fourier Weight, and Chang's Lemma*, arXiv:2504.02593 (v1 3 Apr 2025, v2 25 Sep 2026). https://arxiv.org/abs/2504.02593 . Determines the largest level-1 Fourier weight at small densities, which is the inequality behind [HT]. States no bound for the hat game.
- **[Bank]** Challenge statement "levine-hat-two-player-value": GitHub `elder-plinius/V3R1T4S`, pull request 676 (closed draft), with an explainer in `r-nikhil/INVENTA` (`problems/levine-hat-two-player-value.md`). Asks for a verified upper bound below $81/224$ or a strategy above $7/20$; status date 2026-10-14; claims no bound.
- Blogs: T. Khovanova, *How many hats can fit on your head?* (2011), https://blog.tanyakhovanova.com/2011/04/how-many-hats-can-fit-on-your-head/ ; G. Kalai, *Open problem session of HUJI-COMBSEM: Problem #3, Ehud Friedgut – Independent sets and Lionel Levin's infamous hat problem* (12 Dec 2020), https://gilkalai.wordpress.com/2020/12/12/open-problem-session-of-huji-combsem-problem-3-ehud-friedgut-independent-sets-and-lionel-levins-infamous-hat-problem/ ; H. Swanson, https://mathmondays.com/hat-game . These contain no upper-bound argument beyond 3/8.

---

## 3. The matrix-hint method (the only method that has produced bounds below 0.37)

### 3.1 The matrix game

Let $M$ be an $m\times n$ 0/1 matrix. For a partition $P$ of the $n$ columns, keep each block independently with probability 1/2 and let $U$ be the union of kept blocks. Define

$$V(M;P)=\frac1n\,\mathbb E\max_{r}\ \#\{j\in U: M_{rj}=1\},\qquad V(M)=\max_P V(M;P).$$

([BFG+] Sec. 3.2; there with a general Bernoulli($p$) coin.)

### 3.2 Matrix-hint lemma **[proved in source; checked by me]**

**Lemma ([BFG+] Sec. 3.4; stated and argued there in the text, not as a numbered lemma).** If every column of $M$ contains exactly $m/2$ ones, then $V_2\le V(M)$.

*Proof (complete, in my words).* The referee draws: a column index $J$ uniform in $[n]$; rows $R_1,R_2,\dots$ i.i.d. uniform in $[m]$; B's stack $Z$ i.i.d. fair; all independent. Put $X_i=M_{R_i,J}$. For each fixed $J=j$ the bits $X_i$ are i.i.d. fair because column $j$ is balanced, so $(X,Z)$ has exactly the law of the original game. Now reveal the whole row sequence $R$ to **both** players and $J$ to **B only** (B sees $X$ anyway; given $R$ and $J$ he knows $X$). Extra information cannot lower the optimum, because the players may ignore it, and randomised strategies are convex combinations of deterministic ones.

Fix $R$. B's choice is a function $g_R(J)$ of the column alone (everything else he knows is determined by $R,J$), which is the same thing as a partition $P_R$ of the columns: block $=\{j: g_R(j)=k\}$. Block $k$ is "kept" iff $Z_k=1$; distinct blocks use distinct hats of B, so they are kept independently with probability 1/2. A sees $Z$ (hence $U$) and $R$, and picks an index $i$; her bit is $M_{R_i,J}$, so she effectively picks a row $r=R_i$. Conditional on $R$ and $Z$,

$$\Pr[\text{win}]=\frac1n\#\{j\in U: M_{r j}=1\}\le\frac1n\max_{r}\#\{j\in U:M_{rj}=1\}.$$

Taking expectation over $Z$ gives $\Pr[\text{win}\mid R]\le V(M;P_R)\le V(M)$, for every $R$. $\square$

Points that matter for re-use:

- **Why B's dependence on $R$ does not matter.** The bound holds conditionally on every realisation of $R$. B's partition $P_R$ may depend on $R$ in any way; it is still a partition of the columns, and $V(M)$ is the maximum over all partitions.
- **How deep picks are controlled.** Nothing is truncated. After the hint, A's infinite stack has only $m$ distinct hat types (rows) and B needs at most $n$ of his hats (one per block). The argument works verbatim for finite height $h$ (A is merely restricted to the rows that occur) and for measurable strategies on infinite stacks. Allowing A every row of $M$, whether or not it occurs in $R$, only increases the bound.
- **Only A gets a hint.** The roles can be swapped; hints to both players are used in [BFG+] only for 3 players.

### 3.3 Generalisations

- **Bernoulli($p$)** [BFG+ Sec. 3.4]: if every column has a fraction $p$ of ones, then $V_2(p)\le V(M;p)$, where blocks are kept with probability $p$.
- **Duplicate columns** [BFG+ App. C, Determinism and Replication Lemmas]: duplicate columns may be put in the same block without loss, and replicating every column the same number of times does not change $V(M)$.
- **Weighted version [my remark; same proof].** Let $\rho$ be a probability distribution on rows and $\pi$ one on columns, with $\sum_r\rho_r M_{rj}=\tfrac12$ for every column $j$. Draw $R_i\sim\rho$ i.i.d. and $J\sim\pi$. Then
  $$V_2\le V(M,\pi):=\max_P\ \mathbb E\max_r\sum_{j\in U}\pi_j M_{rj}.$$
  The row distribution $\rho$ enters only through the balance condition; the value does not depend on it. So the admissible hints are exactly: *0/1 matrices whose columns all lie in a hyperplane $\{c:\langle\rho,c\rangle=\tfrac12\}$ for some probability vector $\rho$*, with arbitrary column weights. None of the sources uses non-uniform $\rho$ or $\pi$ (duplicated columns in [BFG+] are rational $\pi$).
- **Erasure and perturbation** [BFG+ App. C]: deleting a fraction $\epsilon$ of columns changes $V(M)$ by at most $2\epsilon/(1-\epsilon)$; flipping entries so that each row changes in less than a fraction $\epsilon$ of its entries changes $V(M)$ by less than $\epsilon$.
- **Rows [my remark].** Deleting rows of $M$ can only lower $V(M)$ (A has fewer choices), but in general it destroys the balance condition. If a row-submatrix still satisfies the balance condition for some row distribution $\rho'$, it gives a bound at least as good as $M$.

### 3.4 Convergence theorem **[proved in source]**

[BFG+] Thm 4 (Convergence Theorem, Sec. 3.5), proof in App. C. Let $p=a/b$ and $m$ a multiple of $b$.

- $L_{m,p}$: all $2^m$ columns of length $m$, a column with $t$ ones repeated $a^t(b-a)^{m-t}$ times. $V(L_{m,p})$ is the value of the hat game in which B looks only at the first $m$ hats of A (and A picks among her first $m$ hats). Hence $V(L_{m,p})\le V_2(p)$.
- $U_{m,p}$: the $\binom{m}{mp}$ columns with exactly $mp$ ones, each once. By the hint lemma $V_2(p)\le V(U_{m,p})$.

**Theorem.** $\lim_{m\to\infty}\big(V(U_{m,p})-V(L_{m,p})\big)=0$. Since $V_2^{(m)}(p)\le V(L_{m,p})\le V_2(p)\le V(U_{m,p})$ and $V_2^{(m)}\to V_2$, both sequences converge to $V_2(p)$.

The proof (erase the columns that are more than $m\epsilon$ from balanced, replicate $m!$ times, move each column to its nearest balanced neighbours symmetrically, apply the perturbation lemma) gives $|V(U_m)-V(L_m)|\le 2\epsilon/(1-\epsilon)+\epsilon$ where $\epsilon$ must satisfy $\Pr[|\mathrm{Bin}(m,p)-mp|\ge m\epsilon]\le\epsilon$. That is a rate of order $\sqrt{\log m/m}$: useless numerically. **No convergence statement is known for the affine family $H_d$ of Section 4** ([Y] lists it as open).

### 3.5 Matrices tried in the sources and their values

| Matrix | Size | $V(M)$ | Source / status |
|---|---|---|---|
| identity $I_2$ ($=U_{2}$, $=$ affine $d=1$) | $2\times2$ | $3/8$ | [BFG+] Thm 1; exact |
| all weight-2 columns of length 4 ($=U_4$, $=$ affine $d=2$) | $4\times6$ | $3/8$ | [BFG+]; exact (exhaustive, Bell(6)=203) |
| all weight-3 columns of length 6 ($=U_6$) | $6\times20$ | $\ge 117/320=0.365625$ | [BFG+]; a partition with this value was found, exhaustive search not done. So $U_6$ is **worse** than the $8\times14$ affine matrix. |
| non-constant affine functions on $\mathbb F_2^3$ | $8\times14$ | $81/224$ | [BFG+]; exact (exhaustive, Bell(14)); 3920 optimal partitions |
| non-constant affine functions on $\mathbb F_2^4$ | $16\times30$ | $\ge 0.35625$ by hill climbing in [BFG+]; $=57/160$ exactly in [Y], verified by us | exhaustive search "currently seems infeasible" in [BFG+]; done by branch and bound in [Y] and, independently, in this workstream |
| affine, $d=5$ | $32\times62$ | $\in[1401/3968,\ 17/48]$ | [Y]; upper end verified by us (`literature/audit-17-48.md`, `literature/d5-engine.md`) |
| affine, $d=6$ | $64\times126$ | $\ge 45/128$ | [Y], annealing |
| $U_8$ (weight-4 columns of length 8) | $8\times70$ | not reported | |
| cyclic shifts of $1^a0^{b-a}$ | $b\times b$ | gives $V_2(a/b)\le \frac ab-(\frac ab)^b(1-\frac ab)$ and the dual bound | [BFG+] Thm 5; for $p=1/2$ this is $3/8$ |
| two unstructured $9\times12$ matrices | $9\times 12$ | $0.221307$ ($p=1/3$), $0.554641$ ($p=2/3$) | [BFG+] App. D; shows less structured matrices can beat the cyclic ones |

What the sources say about choosing $M$ ([BFG+] Sec. 3.1): the players may ignore the hint; every column must be balanced; "the stronger the hint, the weaker the bound", so one wants few rows and many columns; the cost is a loop over all partitions of the columns, Bell($n$). Their "promising family" is the affine one, size $2^k\times(2^{k+1}-2)$. Nothing is said about non-uniform row distributions or column weights.

**[BFG+] remark on complementary columns** (Future Directions): "we can safely assume that none of the column subsets within an optimal partition contains both a column and its bitwise complement". **[checked by me]** Proof: let a block $B$ contain $c$ and $\bar c$; replace it by $B\setminus\{c,\bar c\}$, $\{c\}$, $\{\bar c\}$. Condition on everything except the bits of these blocks, and let $\beta_z(r)$ be the row counts from all other columns when $B\setminus\{c,\bar c\}$ has bit $z$, $\mu_z=\max_r\beta_z(r)$. Before: the pair adds exactly $z$ to every row, expected max $=\tfrac12(\mu_0+\mu_1+1)$. After: for each $z$, the average over the four states of the two singleton bits is at least $\mu_z+\tfrac12$ (states 11 and 00 give $\mu_z+1$ and $\mu_z$; states 10 and 01 together give at least $2\mu_z+1$ because a maximising row contains a one of $c$ or of $\bar c$). So the value does not decrease. The same argument works in every matrix that contains complementary column pairs, in particular the affine ones.

---

## 4. The affine family $H_d$ (notation of [Y])

Labels (columns): pairs $(a,b)$, $a\in\mathbb F_2^d\setminus\{0\}$, $b\in\mathbb F_2$; $m_d=2(2^d-1)$ of them. Points (rows): $x\in\mathbb F_2^d$. Label $(a,b)$ covers $x$ iff $a\cdot x\oplus b=1$. For a partition $P$ of the labels,

$$H_d(P)=\frac1{m_d}\,\mathbb E\max_{x}\#\{(a,b)\in U:\ a\cdot x\oplus b=1\}.$$

This is $V(M_d;P)$ for the $2^d\times m_d$ matrix $M_d$ of non-constant affine functions; every column has $2^{d-1}$ ones. So **$V_2\le\max_P H_d(P)$ for every $d$** ([Y] Lemma 1 is the hint lemma for $M_d$; [Y] proves it with rows $R_i$ uniform in $\mathbb F_2^d$ and $J=(a,b)$ uniform).

### 4.1 Known values

| $d$ | size | $\max H_d$ | status |
|---|---|---|---|
| 1 | $2\times2$ | $3/8$ | exact |
| 2 | $4\times6$ | $3/8$ | exact |
| 3 | $8\times14$ | $81/224\approx0.361607$ | exact [BFG+], re-enumerated in [Y] |
| 4 | $16\times30$ | $57/160=0.35625$ | exact [Y]; verified by us |
| 5 | $32\times62$ | $\ge1401/3968$ ($>0.353074$), $\le17/48$ ($\le0.354167$) | lower: explicit partitions; upper: [Y], verified by us |
| 6 | $64\times126$ | $\ge45/128=0.3515625$ | explicit partition from annealing [Y] |

### 4.2 Structural lemmas for $H_d$

**Averaging over hyperplanes ([Y] Lemma 2) [checked by me].** For a hyperplane $T$ of the coefficient space $\mathbb F_2^d$ (a $(d-1)$-dimensional subspace), the labels with $a\in T$ form a copy of the $(d-1)$-dimensional problem. Then
$$H_d(P)\le\frac1{2^d-1}\sum_T H_{d-1}(P|_T).$$
Proof: let $c(x)$, $c_T(x)$ be the numbers of kept labels (resp. kept labels with $a\in T$) covering $x$. Each $a\ne0$ lies in $2^{d-1}-1$ hyperplanes, so $\sum_Tc_T=(2^{d-1}-1)c$ pointwise, hence $(2^{d-1}-1)\max_xc\le\sum_T\max_xc_T$ for every retention state. Take expectations and divide: $m_dH_d\le\frac{1}{2^{d-1}-1}\sum_Tm_{d-1}H_{d-1}(P|_T)$. For $a\in T$ with reduced basis $b_1,\dots,b_{d-1}$ and $a=\sum r_kb_k$, $a\cdot x=r\cdot\psi(x)$ with $\psi(x)_k=b_k\cdot x$ onto $\mathbb F_2^{d-1}$, so the restricted objective is exactly $H_{d-1}$ of the restricted partition; the blocks of $P|_T$ are kept independently with probability 1/2 because distinct blocks stay distinct. $\square$

Consequences: **$\max H_d$ is non-increasing in $d$**; and the same argument with any family of subspaces covering every $a\neq 0$ equally often gives, for 3-dimensional subspaces $W$ ("frames", 14 labels each, $N_d$ of them, $N_4=15$, $N_5=155$),
$$H_d(P)\le\frac1{N_d}\sum_WF_W(P|_W),\qquad F_W=\text{the }d=3\text{ objective on the 14 labels of }W.$$

**Symmetry ([Y] Lemma 3) [checked by me].** $H_d$ is invariant under $G_d=\mathrm{AGL}(d,2)\times\langle\sigma\rangle$ acting on labels by $(a,b)\mapsto(Ma,\ b\oplus a\cdot c\oplus s)$. Linear maps and translations permute the points. The swap $\sigma:b\mapsto b\oplus1$ is not induced by a permutation of points; it preserves $H_d$ because every point is covered by exactly $m_d/2$ labels and the set of non-kept labels has the same law as $U$: $\mathbb E\max_x c_{\sigma U}(x)=\mathbb E|U|-\mathbb E\min_x c_U(x)=m_d/2-\mathbb E\min_xc_U(x)=\mathbb E\max_x c_{U^c}(x)=\mathbb E\max_xc_U(x)$. $|G_3|=2688$, $|G_4|=645120$, $|G_5|=2\cdot32\cdot9999360$.

**Sorted affine subspaces ([Y] Lemma 4) [checked by me].** If the elements of a subspace of $\mathbb F_2^n$ are listed in increasing numerical order $o_0<o_1<\dots$, then $o_r=\sum_kr_kb_k$ for the reduced row-echelon basis ordered by leading bit. So if labels are placed in increasing order of $a$, every sub-frame or hyperplane receives its labels in an order that a linear isomorphism carries to the canonical order, and one prefix table serves all of them.

**Complementary labels [BFG+ remark, checked by me, Section 3.5].** Without loss of generality no block contains both $(a,0)$ and $(a,1)$. [Y] does not use this in its searches; the engines of this workstream do (they search "pair-free" partitions only).

### 4.3 Structure of optimal and best known partitions

- $d=3$: maximum $81/224$, i.e. $N=82944=324\cdot256$ in units $N=2^{14}\,\mathbb E\max$. 3920 optimal partitions; "8 types up to permutations of rows and columns" in [BFG+]; 5 orbits under $G_3$ in [Y] (the swap merges types). Score spectrum just below the top, in units of $1/896$: 324 (3920 partitions, 5 orbits), 322 (16128, 8), 321 (1344, 1), 320 (159712, 79), 319 (75264, 31), 318 (545104, 223), 317.75 (2256, 5), 317.5 (11648, 6), 317 (564928, 227). Minimum over all partitions is $N=57344$ (the one-block partition: $7/28=1/4$).
- $d=4$ [Y; reproduced by us, `literature/baseline-reproduction.md`]: maximum $57/160=4788/13440$, attained by 11 orbits under $G_4$, 250,880 labelled partitions; every optimum has 12 of its 15 frames at $324/896$, total frame loss 36 or 40 (units 1/896), and 5 or 6 blocks. One optimum (5 blocks, $a$ as 4-bit strings): $\{(0001,0),(0010,0),(0100,0),(0111,0),(1001,0),(1010,0),(1100,0),(1111,0)\}$, $\{(0001,1),(0010,1),(0101,0),(0110,0),(1000,1),(1001,1),(1010,1),(1011,0),(1101,0),(1110,0)\}$, $\{(0011,0),(1011,1)\}$, $\{(0011,1),(1000,0)\}$, $\{(0100,1),(0101,1),(0110,1),(0111,1),(1100,1),(1101,1),(1110,1),(1111,1)\}$. Values of $H_4$ above $4760/13440$ (units $1/13440$): 4788 (11 orbits), 4781 (48), 4774 (57), 4770.5 (15), 4768.75 (13), 4767.875 (11), 4767 (69), 4765.25 (34), 4763.5 (33); 291 orbits, 23,848,160 labelled partitions. The separate-frame average ("frame bound") alone has optimum $151/420$ (frame loss 28), attained by a partition whose true $H_4$ is only $45/128$.
- $d=5$ [Y, annealing]: best known $1401/3968$, by an 8-block partition (hyperplane values $8\times4788$, $20\times4781$, $1\times4606$, $2\times4588.5$) and by a 6-block partition ($16\times4788$, $8\times4781$, $4\times4774$, $1\times4606$, $2\times4599$). Assignment of the 8-block one (label index $2(a-1)+b$): `0 1 2 3 4 2 5 0 0 5 0 5 5 0 0 5 5 0 5 0 0 5 0 3 4 5 5 2 2 6 7 5 5 7 5 7 7 5 7 0 0 7 0 7 7 0 0 7 7 0 7 0 0 7 5 7 7 5 7 5 5 7`.
- $d=6$ [Y, annealing]: best known $45/128$, a 7-block partition (in `results/heuristics/anneal6.out` of the snapshot).

Drops of $\max H_d$: $0.01339$ ($d=2\to3$), $0.00536$ ($3\to4$), about $0.0032$ ($4\to5$, if $1401/3968$ is optimal) and about $0.0015$ ($5\to6$, if both best known partitions are optimal). [Y] reads this as convergence to $7/20$; that is extrapolation. All six known values fit the pattern noticed by the designs agent of this workstream: $7/20+\frac1{10\cdot2^d}$ for even $d$ and $7/20+\frac1{10\cdot2^d}-\frac1{10\cdot2^d\,m_d}$ for odd $d$ (exact for $d\le4$; for $d=5,6$ these are the best known partitions). **Since 28 Nov 2026 the pattern is in print, with a reason for one half of it:** by [Rug], Proposition 17, a strategy pair on $d+1$ hats with $w$ winning pairs gives $\max H_d\ge(w-2^d)/(2^{d+1}(2^{d+1}-2))$, and with $w=\lfloor(7\cdot4^{d+1}-8)/20\rfloor$ this is the formula above **[checked by me for $d=1,\dots,6$]**; [Rug] states it as "$H_d\ge\frac7{20}+\Theta(2^{-d})$; if equality persists for every $d$, then $H_d\to7/20$ and the conjecture follows". The announced bound of [S77] equals $\frac7{20}+\frac1{10\cdot2^7}$; whether it is a statement about $H_7$ is not public.

---

## 5. How the bounds were computed

### 5.1 $81/224$ [BFG+]
Exhaustive loop over all Bell(14) = 190,899,322 partitions of the 14 columns; for each, sum over the $2^K$ block subsets of the best row count. No pruning, no symmetry. Limit: Bell($n$) (Bell(20) $\approx5.2\cdot10^{13}$ for $U_6$, Bell(30) $\approx8.5\cdot10^{23}$ for $d=4$).

### 5.2 $57/160$: exact $d=4$ [Y Sec. 3–4]
1. Table of all Bell(14) $d=3$ scores, plus for every prefix of a restricted-growth string the maximum over all completions.
2. Frame bound: $H_4(P)\le(4860-R(P))/13440$ with $R(P)=\sum_W(324-896F_W)$ the total frame loss.
3. Branch and bound for a threshold $L$: by symmetry the best frame is $\{a<8\}$ and its restriction is one of the $G_3$-orbit representatives with loss $<L/15$; the 16 labels with $a\ge8$ are placed in increasing order; each of the other 14 frames is bounded by its prefix maximum, clamped at the root score; prune when the 15 bounds sum to at most $256(4860-L)$; score surviving leaves exactly.
4. $L=72$: 93 root orbits, $6.79\cdot10^9$ nodes, 16,671,664 leaves, best leaf $4788/13440=T_{72}$. Hence $\max H_4=57/160$. 156 s on 2 cores.
5. $L=104$ (with two symmetry reductions): lists all partitions with $H_4>4760/13440$; 1.9 h (paper) to 3.5 h (COMPUTATION.md) on 2 cores.

### 5.3 $17/48$: $d=5$ [Y Sec. 5]
Hierarchical search over partitions of 62 labels for a target $\tau$:
- Root: the hyperplane with the largest $H_4$ is moved to $\{a<16\}$ and its restriction to one of the $d=4$ orbit representatives with $H_4>\tau$ (291 orbits for $\tau=4760/13440$). If no hyperplane exceeds $\tau$, the hyperplane average gives $H_5\le\tau$.
- The 32 labels with $a\ge16$ are placed in increasing order. Each of the 30 other hyperplanes gets a cap: min of root value; frame bound; envelope $g(r)$ (largest $H_4$ with frame loss $\ge r$); "level cap" from the sorted list of all 23.8M labelled $d=4$ partitions above the floor; exact $H_4$ when complete.
- Prune when root $+$ 30 caps $\le31\tau$.
- "Coupled" bounds (needed below 4766.32, the best value the pure hyperplane average can give): for a group $G$ of hyperplanes, $\mathbb E\max_x\sum_Tc_T\le\mathbb E\max_x\sum_{T\in G}c_T+\sum_{T\notin G}30H_4(P|_T)$; unplaced labels are bounded by $3/4$ per unplaced complementary pair and $1/2$ per unplaced single label.
- Symmetry: 32-element kernel, lex-leader test to depth 12 under lifts of the root stabiliser.
- $\tau=4760$: 43,500 tasks, $7.15\cdot10^{10}$ nodes, 8.6 h on 2 cores; one surviving complete partition, exact $H_5=44747/126976<\tau$.

**My check of the pruning inequalities (proofs; for code and runs see the last item):**
- Hyperplane average, frame bound: Section 4.2. Correct.
- Envelope: valid provided $g$ is non-increasing and the forced loss is a lower bound for the final frame loss; needs the $L=104$ enumeration to be complete.
- Level cap: valid provided the list contains *every* labelled $d=4$ partition with $H_4$ above the floor.
- Coupled bound: $\max_x\sum_Tc_T\le\max_x\sum_{T\in G}c_T+\sum_{T\notin G}\max_xc_T$ is subadditivity of max. Residuals: adding one label raises any maximum of weighted counts by at most (its weight)$\cdot\mathbf 1$[its block is kept], expectation $1/2$ whatever block it joins; a complementary pair covers each point exactly once, so it adds at most $\mathbf 1$[either block kept], expectation $\le3/4$. Blocks of already placed labels never merge in a restricted-growth search, so the law of the placed part is final. Correct.
- Audit completed on 2026-11-12 (`literature/audit-17-48.md`): symmetry reductions proven, implementation read, all 57 chunks rerun with identical logs, $d=4$ inputs reproduced independently. The independent implementation of the $d=5$ search that was missing in version 1 exists since 2026-11-12: two engines written in this workstream without the authors' code (mine, `literature/d5-engine.md`; the solvers agent's) reach the same conclusion at $\tau=4760$.

Limits of the method stated in [Y]: $d=4$ alone cannot beat $57/160$ (exact). $d=5$ cannot beat $1401/3968\approx0.353075$ (explicit partition). Going below $17/48$ in $d=5$ needs the $d=4$ orbits with $H_4\le4760/13440$ as roots and in the level lists, and stronger coupling. $d=6$ by the same hierarchy needs complete lists of near-optimal $d=5$ partitions.

---

## 6. Other upper-bound techniques

### 6.1 The $3/8$ argument
(a) Hint form [BFG+ Thm 1]: $M=I_2$. (b) Symmetrisation [MO, Maurel-Segala–Singh]: average the win indicator over the four sign patterns $(\pm X,\pm Z)$; at most two of the four can win. (c) Orchestrator's form: for fixed $g$ and $y$ with complement $\bar y$, the sets $E_y,E_{\bar y}$ are complementary. These are the same argument.

### 6.2 Fourier approach [HT]
- $U_{f,g}=\frac14+\frac14W_{f,g}$ with $W_{f,g}=\mathbb E[X_{f(Y)}Y_{g(X)}]$ in $\pm1$ notation; maximising the probability that the two named hats have the same colour is the same problem.
- Bilinear form: $W_{f,g}=\sum_{i,j}F_{ij}G_{ji}$, $F_{ij}=\widehat{\mathbf 1_{f=j}}(i)$, $G_{ij}=\widehat{\mathbf 1_{g=j}}(i)$ (level-1 Fourier coefficients of the level sets). So $W\le\|F\|\,\|G\|$.
- Level-1 inequality: for $h:\{\pm1\}^n\to\{0,1\}$ of mean $\alpha$, $\sum_k\hat h(k)^2\le\min\{2\alpha^2\ln(1/\alpha),\ \alpha/2\}$ (Chang; and an elementary odd-part argument).
- **Deep picks** (Lemma 3.2): if $\Pr[g(X)\ge k]\le\epsilon<1/4$ then $W_{f,g}\le\frac12-(1-4\epsilon)2^{-k+1}$. Proof: $4W=\mathbb E[(X_{f(Y)}-X_{f(-Y)})(Y_{g(X)}-Y_{g(-X)})]$; on the event $Y_1=\dots=Y_{k-1}$ the second factor vanishes unless $g(X)\ge k$ or $g(-X)\ge k$.
- Dichotomy: either one player puts mass $<0.009079$ outside his 8 most used indices (then Lemma 3.2 with $k=9$), or both put more (then Chang bounds $\|F\|^2,\|G\|^2\le0.4962357$). Result $U\le0.37406$; with a quantitative stability version of the level-1 inequality, $U\le0.37193$.
- Limit: Cauchy–Schwarz decouples $f$ and $g$; the method cannot get near 0.36.
- [LY] sharpens the level-1 inequality at small densities. Used in the dichotomy above it could lower the constant slightly; nobody has worked this out, and the limit of the previous item remains.

### 6.3 Three players [BFG+ Thm 9]
A gets the $2\times2$ hint, B the $4\times6$ hint, C none. C sees one of 12 column pairs, so uses at most 12 hats; loop over C's strategies (several million up to symmetry), then B has 16 conditional strategies, A two rows. Value $267/768=89/256$.

### 6.4 Blockers [FKK, AFKK]
A blocker is a set of points meeting every winning set. Disjoint blockers of size $k$ covering measure $\beta$ in $B^t$ give $p(t+1)\le p(t)-2^{-2k-2}\beta/k$. For $t=1$ the blockers are the pairs $\{x,\bar x\}$, which is the $3/8$ argument. Tower-type constants; not useful for $V_2$.

---

## 7. Reductions of the strategy space and best responses

- Deterministic strategies suffice ([BFG+] Remark 1). $V_n^{(h)}$ is non-decreasing in $h$, $V_n$ non-increasing in $n$.
- **Best response** ([AFKK] Lemma 2.4 for $t=1$; orchestrator's formula): for fixed $g$ with level sets $S_j=\{x:g(x)=j\}$,
  $$\max_fU_{f,g}=\mathbb E_y\max_i\Pr_x\big[x_i=1,\ x\in\textstyle\bigcup_{j:y_j=1}S_j\big].$$
  So $V_2^{(h)}$ is a maximum over partitions of $\{0,1\}^h$ into at most $h$ classes. For finite $h$ the best response is computed stack by stack ([BCCZW] Sec. 5.4; their Thm 5.8 extends this to their "imaginary strategies").
- Equivalent forms for $p=1/2$: $\Pr[BB]=\Pr[WW]$, so maximising $\Pr[\text{same colour}]=2\Pr[BB]$ is equivalent ([MO] comments, [HT]); misère value $W_2=\tfrac12+V_2$ ([BFG+] Thm 10).
- Dual strategy ([BFG+] Lemma 7, in App. D): $V_2(p;S^d)=2p-1+V_2(1-p;S)$, where $S^d$ swaps the roles of the colours. For $p=1/2$ complementing all hats preserves the value.
- Truncated games: $L_{m}$ of Section 3.4 (B looks at $m$ hats of A). [BFG+] report exhaustive search for 3 hats and for symmetric strategies on 4 hats, hill climbing and genetic search up to 12 hats, nothing above $7/20$. [W] reports the optimum for unrestricted strategies on 4 hats (see the table below).

### Finite-stack values $V_2^{(h)}$

| $h$ | best known $4^hV_2^{(h)}$ | $V_2^{(h)}\ge$ | exact? | $\lfloor(7\cdot4^h-8)/20\rfloor$ |
|---|---|---|---|---|
| 1 | 1 | 0.25 | exact | 1 |
| 2 | 5 | 0.3125 | exact [MO] | 5 |
| 3 | 22 | 0.34375 | exact [W], [BFG+], [MO], [BCCZW] | 22 |
| 4 | 89 | 0.34765625 | **exact**. Reported in [W] (2014: integer programming by Roche and Wagon, asymmetric strategies included; hand proof by Stromquist; neither proof is available); proved in [Q] App. A (enumeration of $4^{14}$ maps, also in Lean); our own exhaustive enumeration of $4^{15}$ strategies (`literature/finite-game-values.md`). "It seems" in [MO]; hill climbing in [BCCZW] | 89 |
| 5 | 358 | 0.349609375 | **exact.** Published in [Rug] (28 Nov 2026): Proposition 17 with $\max H_4=57/160$, and three exhaustive programs. The same proof is in `literature/finite-game-values.md` Sec. 3 (ours, 11 Nov 2026, unpublished). Before that in the literature: optimal among symmetric strategies ([W]: integer programming, confirmed by Pratt), the unrestricted case being an open question in [W]; [Q] App. C reports 358 from a floating-point solver, "not yet a certified classical bound"; lower bound also in [MO], [BCCZW] | 358 |
| 6 | 1433 | 0.349853516 | lower bound [W] (Carter–Reyes), [MO], [BCCZW]; [Rug]: found by 2,392 runs of annealing and not exceeded. **Optimal for one strategy shared by both players** (repository of [Rug], 6 Dec 2026: 15,684 cases closed by SCIP in exact arithmetic, no certificate; cover, logs and model checked by me, no case solved again: `literature/finite-game-values.md` Sec. 6). For two different strategies optimality is open. Upper bounds on the count for two strategies: 1496 (Stromquist, in [W]); 1448 (repository of [Rug], from six weight-class bounds; does not use [Y]); 1437 (from $\max H_5\le17/48$ of [Y] and Proposition 17 of [Rug], $32+3968\cdot\frac{17}{48}<1438$; stated in the repository of [Rug] at its tag of 28 Nov 2026, and in `literature/finite-game-values.md`, unpublished) | 1433 |
| 7 | 5734 | 0.349975586 | lower bound [W] (Carter–Reyes, 2014); [BCCZW] report 5733 (hill climbing) | 5734 |
| 8 | 22937 | 0.349990845 | lower bound [W] (Carter–Reyes, 2014); [BCCZW] report 22936 (their $\mathscr S_5$ recursion) | 22937 |
| 9 | $\cdot$ | 0.3499908447 | lower bound [BCCZW] | |
| 10 | $\cdot$ | 0.3499984741 | lower bound [BCCZW] | |
| 13 | $\cdot$ | 0.3499999046 | lower bound [BCCZW] | |

Last column **[my remark]**: skipping monochromatic blocks of length $h$ turns an $h$-hat strategy winning $w$ of the $4^h$ configurations into an infinite strategy of value at least $(w-1)/(4^h-4)$ ([MO]; this gives $21/60$ for $h=3$ and $357/1020$ for $h=5$). So $V_2=7/20$ would force $w\le(7\cdot4^h-8)/20$. The counts $1, 5, 22, 89, 358, 1433, 5734, 22937$ for $h\le8$ meet this bound. They follow the recursion $x\mapsto4x+1$, $x\mapsto4x+2$ described in [W] (2014), which lists explicit strategies of Carter and Reyes for $h\le8$ and mentions, without proof, a recursive extension to all $h$ by Tiefenbruck, Reyes, Carter and Rosenberg. [BCCZW] report the smaller counts 5733 and 22936 for $h=7,8$. [Rug] proves $w_h\ge\lfloor7\cdot4^h/20\rfloor$ for every $h$ in Lean (its strategies $C_h$; the two floors are equal for every $h\ge1$, since $7\cdot4^h\bmod20$ is 8 or 12), says that the statement with a sketch of proof is in the book of Velleman and Wagon (*Bicycle or Unicycle?*, MAA Press, 2020, Problem 76; not seen by me), and that its author described the strategies in blog posts of 2020. So the proof of the next sentence is not the first one. A proof of $w_h\ge\lfloor(7\cdot4^h-8)/20\rfloor$ for every $h$ (finite truncation of strategy $S_1$ of [BFG+]: reset on a monochromatic triple with a shift of two levels, so that consecutive triples share a hat; found by the structure agent of this workstream), with exact evaluation for $h\le8$, is in `literature/finite-game-values.md` and `literature/verification-structure.md`. Conversely a single $h$-hat strategy with $w>(7\cdot 4^h-8)/20$ (for instance 1434 of 4096 at $h=6$) would refute the conjecture; for $h\le5$ there is none.

**Correction (version 2).** Version 1 of this summary and version 1 of `literature/finite-game-values.md` presented the exact value at $h=4$ and the counts 5734 and 22937 as new. They are not: all three are in [W] (2014), which I found only in the search of 2026-11-12. What I found nowhere else: a proof that 358 is optimal at $h=5$ for unrestricted strategies (an open question in [W]; in [Q] a floating-point computation), and the upper bound $w_6\le1437$.

**Correction (version 6).** Versions 2 to 5 said: "What I found nowhere else: a proof that 358 is optimal at $h=5$ for unrestricted strategies [...], and the upper bound $w_6\le1437$." Since 28 November 2026 the first is published in [Rug], with the same argument (a bound for $h=d+1$ hats from $\max H_d$) and with a Lean proof of the inequality; [Rug] also has the lower bound for every $h$ and names two earlier places for it. Our proofs are of 11 and 12 November 2026 and are unpublished, so for the public record these results are Ruget's. What is still in no source that I found: the number 1437 as a stated bound for six hats, which is one line from [Rug] and [Y]. **No text of this workstream should call the five-hat value, or the lower bound for every $h$, new.**

**Correction (version 7).** Version 6 said: "What is still in no source that I found: the number 1437 as a stated bound for six hats". It is in a source: the repository of [Rug], file `docs/papers/hats/open-questions.md` at the tag of 28 November 2026 ("would give at most 1,437 hits on six hats, against our 1,448"; Section 1.2.0, item 3). The preprint itself has neither number. I know of no statement on finite stacks in `literature/finite-game-values.md` that is new for the public record **[inferred]**. New since version 6: for one strategy shared by both players, 1433 is proved optimal on six hats by a computation in the same repository (6 December 2026; row $h=6$ above).

Other facts from [BCCZW]: $|7/20-V_2^{(h)}|\ge1/(5\cdot4^h)$, so no finite stack attains $7/20$; $7/20-V_2^{(h+3)}\le\frac1{16}(7/20-V_2^{(h)})$ and $7/20-V_2^{(h+5)}\le\frac1{256}(7/20-V_2^{(h)})$; for every odd $t\ge3$ there is a recursive strategy on blocks of $t$ hats with value $7/20$, and none for even $t$; a "continuous" relaxation (indices in $\mathbb R_+$) has value $1/2$, so it is useless as an upper bound; conjecture that restricting one player to genuine strategies restores $V_2$.

Strategies attaining $7/20$ [BFG+ Sec. 2]: blocks of three hats; skip monochromatic triples (all white **and** all black); on the first non-monochromatic triple of the partner: a single black hat $\Rightarrow$ name the same position; two black hats $\Rightarrow$ A names the position cyclically above the white one, B the position below. The 3-hat strategy wins 22/64 and is the unique optimum for 3 hats up to reordering. Four inequivalent $7/20$ strategies are known; they differ for $p\neq1/2$.

---

## 8. Open questions recorded in the sources

1. Is $V_2=7/20$? ([BFG+], [AFKK], [BCCZW])
2. Does $\max H_d\to V_2$ as $d\to\infty$? ([Y]; only the family $U_m$ is known to converge.)
3. Exact $\max H_5$ and $\max H_6$; [Y] conjectures about $0.3531$ and reports $\ge45/128=0.3515625$.
4. Value of the $6\times20$ hint $U_6$ (known $\ge117/320$) and of $U_8$.
5. Ways to cut the Bell($n$) cost of the hint method ([BFG+] Future Directions).
6. $V_n\to0$? ([BFG+], [FKK]) The best bounds for three players are now those of [Rug].
7. [W] (2014): is $358/1024$ optimal at five hats for unrestricted strategies? Answered yes in [Rug] (28 Nov 2026) and in `literature/finite-game-values.md` (the answer rests on $\max H_4=57/160$, verified by us and, by its account, by [Rug]). Is $1433/4096$ optimal at six hats? For one strategy shared by both players: yes, by a computation in the repository of [Rug] (6 Dec 2026; SCIP in exact arithmetic, no certificate; Section 1.2.0). For two different strategies: open; $1433\le w_6\le1437$.
8. Does $\max H_d$ equal the value that the strategies $C_{d+1}$ give, for every $d$? ([Rug]; true for $d\le4$; it would imply $V_2=7/20$.)
9. What does the announced $449/1280$ of [S77] rest on? Not public on 8 Dec 2026.
10. [Q]: the optimal quantum values at four and five hats, and whether entanglement helps for infinite stacks (see the remark in Section 1.3).
