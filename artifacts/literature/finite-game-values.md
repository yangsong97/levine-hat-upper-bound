# Finite-stack values $V_2^{(h)}$: exact results for $h\le5$ and a lower bound for every $h$

Author: literature agent. Version 5, 2026-12-10, 19:02 UTC (version 1: 2026-11-11; version 2: 2026-11-12; version 3: 2026-11-18, sha256 `4ce4947e0bef01bc0a424089f01f20780794bc1aedd21a33fe0fe6ca9ca77815`; version 4: 2026-12-08, 00:41 UTC, sha256 `2245f3d69ddbe7a8df201db48d0d3a8d981bf4682770b057527c6bff47d8ab0c`). Sub-agent task: none. Version 5 adds the block that follows and Section 6, extends the row $h=6$ of the table, and adds one sentence to the paragraph "Equivalence" and one line to Section 5; nothing else is changed. (Version 4 added the correction on priority below and changed one cell of the table.)

**Addition and correction in version 5 (six hats).** Tags in the parts added by version 5: [tested] = I ran it or looked it up myself on 10 December 2026; [read] = read in the named source; [inferred] = my conclusion.

(a) *New outside result.* On 6 December 2026 F. Ruget added to the repository of his preprint a computer-assisted proof that **no strategy shared by both players wins more than 1433 of the 4096 configurations on six hats** [read]. With the known strategy, the best score of a shared strategy on six hats is exactly 1433. The case of two different strategies, which is what $w_6$ means in this document, stays open: $1433\le w_6\le1437$. The source, the argument, what I checked and what I did not are in Section 6. The result is no upper bound on $V_2$.

(b) *Correction of version 4.* Version 4 says of the bound $w_6\le1437$ that it "is not stated there; it follows in one line". That is right for the preprint [tested: its text has neither 1437 nor 1448] and wrong for its repository. The file `docs/papers/hats/open-questions.md` at the tag `hats-paper-v1` (28 November 2026) says that $H_5\le17/48$ "would give at most 1,437 hits on six hats, against our 1,448", and "The note stops at `H_5 <= 17/48`, which gives 1,437" [read; the file at the tag has sha256 `93c81f5bba2a3e3a563b18ce4210f1191dd5968b56095b8728877ec7005b3ba8`]. So on the public record the consequence 1437 is Ruget's as well, resting on the bound $17/48$ of [Y]; and he has a bound of his own, 1448, that does not use [Y] (Section 6).

**Correction in version 4 (priority).** Versions 1 to 3 call the upper bound at $h=5$ "new as far as I found". Since 28 November 2026 it is published: F. Ruget, *New bounds in Levine's hat game, and a substitution theorem*, HAL hal-05886729, Proposition 17 and the sentence after it ("With $H_4=57/160$ the proposition gives 358 as the best score on five hats, also for two different strategies"), with the same argument as Section 3 below and a Lean proof of the inequality. The same preprint proves the lower bound of Section 2 for every $h$ in Lean and names earlier places for it (the author's blog posts of 2020; Velleman and Wagon, *Bicycle or Unicycle?*, 2020, Problem 76). This document was written on 11 and 12 November 2026 and is unpublished, so for the public record both results are Ruget's. The bound $w_6\le1437$ is not stated there; it follows in one line from his Proposition 17 and the bound $17/48$. See `literature/summary.md`, version 6, Sections 1.2.1 and 7.

Earlier note: Version 3 corrects one reference: the case analysis of [BFG+] cited in Section 2 is in its Section 2.4, not 3.4 (checked against the published PDF); Table 1 of [BFG+] is in its Section 2.3. Nothing else is changed. Code and logs: `literature/finite-game-code-logs.zip` (unchanged).

**Correction in version 2 (prior work).** Version 1 called three results new that are not. Wagon's notes of 1 April 2014 ([W] in `literature/summary.md`) report that 89 is optimal at $h=4$ for unrestricted strategies (integer programming by Roche and Wagon; a hand proof by Stromquist; the proofs are not in the notes), list explicit strategies of Carter and Reyes with 5734 wins at $h=7$ and 22937 wins at $h=8$, and mention, without proof, a recursive extension along the sequence $1, 5, 22, 89, 358, 1433,\dots$ (the lower bound of Section 2) by Tiefenbruck, Reyes, Carter and Rosenberg. A repository of 28 Oct 2026 ([Q] in the summary) also proves the value at $h=4$ by enumeration. I found these sources only on 2026-11-12. The computations and proofs below are unchanged; they remain independent confirmations. What I found nowhere else: the proof that 358 is optimal at $h=5$ for unrestricted strategies (asked as an open question in [W]; reported from a floating-point solver, without a certificate, in [Q]), and the upper bound $w_6\le1437$. The table, Section 2 and Section 3 are corrected accordingly; nothing else is changed.

$V_2^{(h)}$ is the optimal winning probability when both players wear $h$ hats; $w_h=4^hV_2^{(h)}$ is the largest number of winning configurations. $V_2=\sup_hV_2^{(h)}$.

## Results

| $h$ | $w_h$ | $V_2^{(h)}$ | status | $\lfloor(7\cdot4^h-8)/20\rfloor$ |
|---|---|---|---|---|
| 1 | 1 | 1/4 | exact (exhaustive) | 1 |
| 2 | 5 | 5/16 | exact (exhaustive) | 5 |
| 3 | 22 | 11/32 | exact (exhaustive; known, [BFG+]) | 22 |
| 4 | **89** | **89/256** | **exact**: exhaustive over all $4^{15}$ strategies (Section 1). Reported earlier in [W] (2014) and proved by enumeration in [Q] (2026); "it seems" in [MO], "likely sharp" in [BCCZW] | 89 |
| 5 | **358** | **179/512** | **exact; the upper bound for unrestricted strategies is published in Ruget's preprint of 28 Nov 2026 (correction of version 4 above)**: lower bound by explicit strategy (known since 2014), upper bound from $\max H_4=57/160$ (Section 3). In [W]: optimal among symmetric strategies only | 358 |
| 6 | $\ge1433$ | $\ge0.349853516$ | lower bound (known); upper bound $w_6\le1437$ from $\max H_5\le17/48$ (claimed in [Y], verified in this workstream: `literature/audit-17-48.md`, `literature/d5-engine.md`); earlier upper bound 1496 (Stromquist, in [W]). **Added in version 5: for one strategy shared by both players the best score is exactly 1433** (Ruget, 6 Dec 2026, by computer; Section 6); for two different strategies the question stays open; without [Y] the upper bound is 1448 (Ruget; Section 6) | 1433 |
| 7 | $\ge$ **5734** | $\ge0.349975586$ | lower bound; already in [W] (Carter–Reyes, 2014); [BCCZW] report 5733 | 5734 |
| 8 | $\ge$ **22937** | $\ge0.349990845$ | lower bound; already in [W] (Carter–Reyes, 2014); [BCCZW] report 22936 | 22937 |
| all $h$ | $\ge\lfloor(7\cdot4^h-8)/20\rfloor$ | $\ge\frac7{20}-\frac{2}{5\cdot4^h}$ ($h$ odd), $\ge\frac7{20}-\frac{3}{5\cdot4^h}$ ($h$ even) | proved (Section 2); the sequence is stated in [W] (2014) without proof | |

**Equivalence.** $V_2=7/20$ holds if and only if $w_h=\lfloor(7\cdot4^h-8)/20\rfloor$ for every $h$ (Section 4). It holds for $h\le5$. The first open case is $h=6$: is 1433 of 4096 optimal? (Added in version 5: yes when both players must use the same strategy, by a computation of Ruget of 6 December 2026; open for two different strategies, which is what $w_6$ means here. Section 6.)

Credit: the recursion of Section 2 and the reformulation used in Section 3 were found by the structure agent of this workstream, and the deduction of $V_2^{(5)}$ was pointed out by the orchestrator. The proofs below are my own derivations, written before the structure agent's write-up was available; the exhaustive computation for $h=4$ and the exact evaluations are mine.

## 1. Exhaustive computation for $h\le4$

For a strategy $g$ of B (A's stack $x\mapsto$ index in B's stack) the best response of A wins
$$\mathrm{wins}(g)=\sum_{y\in\{0,1\}^h}\max_i\#\{x:\ x_i=1,\ y_{g(x)}=1\}$$
configurations, and $w_h=\max_g\mathrm{wins}(g)$. The stack $x=0$ never wins, so $g(0)$ is irrelevant. `finite_exact.cpp` enumerates all $h^{2^h-1}$ remaining strategies with integer counts.

| $h$ | strategies | $w_h$ | strategies attaining $w_h$ |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 8 | 5 | 4 |
| 3 | 2187 | 22 | 36 |
| 4 | 1,073,741,824 | 89 | 6,912 |

Just below the maximum at $h=4$: 88 (67,584 strategies), 87 (322,560), 86 (1,150,848). One optimal $g$ for $h=4$ (stacks $x=0..15$, bit $i$ = hat $i+1$, values are hat numbers minus one): `0 0 0 0 1 0 1 0 2 2 2 2 1 3 1 0`.

## 2. Lower bound for every $h$: $V_2^{(h+2)}\ge\frac{21}{64}+\frac1{16}V_2^{(h)}$

**Construction.** Let $S_0$ be the 3-hat strategy of [BFG+] Table 1 (the player who sees the black-hat set $\{1\},\{2\},\{1,2\},\{3\},\{1,3\},\{2,3\}$ names hat $1,3,1,2,2,3$). Given an optimal pair of strategies for $h$ hats, define a pair for $h+2$ hats: a player looks at hats 1–3 of the partner; if they are not all equal, she plays $S_0$ on hats 1–3; if they are all equal, she applies the $h$-hat strategy to hats $3,\dots,h+2$ of both stacks (hat 3 is used twice). This is the finite truncation of strategy $S_1$ of [BFG+] (reset with a shift of two levels), which they analyse for infinite stacks only.

**Proof of the inequality.** Let $M_A$, $M_B$ be the events that the first three hats of A, of B, are monochromatic; they are independent with probability $1/4$.
- Neither (probability $9/16$): both play $S_0$; the two triples are uniform over the 36 pairs of non-monochromatic triples, of which $S_0$ wins 15 ([BFG+] Sec. 2.4, case (a): $3+6+6$ configurations; confirmed by the exact evaluation below). Contribution $15/64$.
- Both (probability $1/16$): given $M_A$, hat 3 of A is black or white with probability $1/2$ and hats $4,\dots$ are independent of it; the same for B. So the hats $3..h+2$ of both players are uniform, and the players win with probability $V_2^{(h)}$. Contribution $V_2^{(h)}/16$.
- $M_A$ only (probability $3/16$): A plays inside her monochromatic triple, so she is right iff it is black (probability $1/2$). B names a hat $j\ge3$ that depends on A's stack only. Given that B's triple is not monochromatic, his hat $j$ is black with probability $1/2$ (for $j=3$ by the colour-swap symmetry of that event, for $j\ge4$ by independence), independently of A's stack. Contribution $(3/16)(1/4)=3/64$.
- $M_B$ only: the same, $3/64$.

Total $21/64+V_2^{(h)}/16$. $\square$

**Consequence.** $w_{h+2}\ge21\cdot4^{h-1}+w_h$. Since $\lfloor(7\cdot4^{h+2}-8)/20\rfloor=\lfloor(7\cdot4^h-8)/20\rfloor+21\cdot4^{h-1}$ and $w_1=1$, $w_2=5$, induction gives $w_h\ge\lfloor(7\cdot4^h-8)/20\rfloor$ for all $h$.

**Exact evaluation** (`finite_strategies.py`, all $4^h$ configurations): the strategies built this way from the brute-force optima at $h=1,2$ win $1, 5, 22, 89, 358, 1433, 5734, 22937$ configurations for $h=1,\dots,8$, equal to $\lfloor(7\cdot4^h-8)/20\rfloor$ and to $21\cdot4^{h-3}+\mathrm{wins}(h-2)$ in every case.

**Against the literature.** [BCCZW] prove $7/20-V_2^{(h+3)}\le\frac1{16}(7/20-V_2^{(h)})$ and $7/20-V_2^{(h+5)}\le\frac1{256}(7/20-V_2^{(h)})$ (non-overlapping blocks) and report $w_7\ge5733$ (hill climbing), $w_8\ge22936$, $w_9\ge91748$, $w_{10}\ge367000$. The overlapping recursion gives $7/20-V_2^{(h+2)}\le\frac1{16}(7/20-V_2^{(h)})$, hence $w_7\ge5734$, $w_8\ge22937$, $w_9\ge91750$, $w_{10}\ge367001$, and the rate $7/20-V_2^{(h)}\le\frac{3}{5}4^{-h}$, which is the best possible rate if $V_2=7/20$ (Section 4) and improves the rate $C_\varepsilon4^{-(1-\varepsilon)h}$ of the rate-of-convergence theorem of [BCCZW]. [BCCZW] also show $|7/20-V_2^{(h)}|\ge\frac15 4^{-h}$. (Added in version 2: the counts 5734 and 22937 are already in [W], 2014, as explicit strategies of Carter and Reyes; the comparison in this paragraph is with [BCCZW] only.)

## 3. $V_2^{(5)}=358/1024$ from $\max H_4=57/160$

Notation: $m=2^d$, $n=2m-2$, $H_d$ the affine hint objective (`summary.md` Sec. 4).

**Step 1 (two constant labels).** Add the labels $(0,0)$ and $(0,1)$ to the $n$ non-constant ones: all $2m$ affine functions $f(x)=c\oplus a\cdot x$, label covers $x$ iff $f(x)=1$. For a partition $P'$ of the $2m$ labels put $\mathrm{ext}(P')=\frac1{2m}\mathbb E\max_x\#\{\text{kept labels covering }x\}$. The label $(0,0)$ covers nothing and $(0,1)$ covers every point, so the count at every $x$ equals $c_P(x)+\mathbf 1[\text{block of }(0,1)\text{ kept}]$, where $P$ is the restriction to the non-constant labels. The indicator does not depend on $x$ and has expectation $1/2$ whatever block $(0,1)$ lies in, and the law of the retention of the blocks of $P$ is unchanged. Hence
$$2m\,\mathrm{ext}(P')=n\,H_d(P)+\tfrac12,\qquad\mathrm{ext}_d:=\max_{P'}\mathrm{ext}(P')=\frac{(2m-2)\max_PH_d(P)+\frac12}{2m}.$$

**Step 2 (hats).** $f\mapsto u=(f(0),f(e_1),\dots,f(e_d))$ is a bijection from affine functions to $\{0,1\}^{d+1}$. For $x\in\mathbb F_2^d$, $f(x)=\bigoplus_{i\in S(x)}u_i$ with $S(x)=x$ if $|x|$ is odd and $S(x)=\{0\}\cup x$ if $|x|$ is even; $x\mapsto S(x)$ is a bijection onto the odd-size subsets of $\{0,\dots,d\}$. So the extended game is: A's stack $u$ of $d+1$ i.i.d. fair hats is the column; B partitions the $2^{d+1}$ stacks into any number of blocks; A names an odd subset $S$ and scores the kept columns with $\bigoplus_{S}u=1$. Singletons are the real hats.

**Step 3.** For a strategy $g$ of B in the $(d+1)$-hat game, $\mathrm{wins}(g)/4^{d+1}$ is the value of the extended game for the partition $\{g=j\}_j$ (blocks kept iff B's hat $j$ is black: independent fair bits) with A restricted to singleton rows; the normalisations agree because $2m=2^{d+1}$. Removing the two restrictions (at most $d+1$ blocks, singleton rows) can only increase the value:
$$V_2^{(d+1)}\le\mathrm{ext}_d=\frac{(2m-2)\max H_d+\frac12}{2m}.$$

**Step 4 (numbers).**

| $d$ | $\max H_d$ | $\mathrm{ext}_d$ | $V_2^{(d+1)}$ |
|---|---|---|---|
| 1 | 3/8 | 5/16 | 5/16 (exhaustive) |
| 2 | 3/8 | 22/64 | 22/64 (exhaustive) |
| 3 | 81/224 | 89/256 | 89/256 (exhaustive) |
| 4 | 57/160 | 358/1024 | $\le358/1024$ by Step 3, $\ge358/1024$ by Section 2 |
| 5 | $\le17/48$ ([Y]; verified in this workstream) | $\le1437.33/4096$ | $w_6\le1437$; $w_6=1433$ would follow from $\max H_5=1401/3968$ |

For $d=3$ the upper bound from the hint computation and the exhaustive enumeration of the 4-hat game agree exactly; they are independent computations (Bell(14) partitions of 14 labels on one side, $4^{15}$ strategies on the other). For $d\le4$ the extended game has exactly the value of the finite game: neither extra blocks nor the "virtual" XOR hats help.

**Remark.** If $\mathrm{ext}_d=V_2^{(d+1)}$ held for all $d$, then $\max H_d=(2mV_2^{(d+1)}-\frac12)/(2m-2)\to V_2$, i.e. the affine hint bounds would converge to $V_2$ (open in the literature), and the closed form conjectured for $\max H_d$ ($7/20+\frac1{10m}$ for even $d$, $7/20+\frac1{10m}-\frac1{10mn}$ for odd $d$) would be equivalent to $w_h=\lfloor(7\cdot4^h-8)/20\rfloor$.

## 4. Why $V_2=7/20$ is equivalent to the formula for all $h$

Skipping monochromatic blocks ([MO], [BFG+]): from an $h$-hat pair of strategies with $w$ winning configurations build an infinite strategy that works in blocks of $h$ hats and moves to the next block whenever the partner's block is monochromatic. With $N=2^h$: both blocks monochromatic has probability $4/N^2$ and restarts the game; exactly one monochromatic has probability $2\cdot\frac2N\cdot\frac{N-2}N$ and wins with probability $1/4$; otherwise the players win on $w_{nn}$ of the $(N-2)^2$ pairs, where $w_{nn}=w-(N-1)$ because every $h$-hat strategy wins exactly $N-1$ configurations in which some block is monochromatic ($N/2-1$ with A all black, $N/2-1$ with B all black, 1 with both). So the infinite strategy has value $v=\frac{w_{nn}+N-2}{N^2-4}=\frac{w-1}{4^h-4}$.

Hence $V_2\ge(w_h-1)/(4^h-4)$, and $V_2=7/20$ forces $w_h\le(7\cdot4^h-8)/20$; with Section 2, $w_h=\lfloor(7\cdot4^h-8)/20\rfloor$. Conversely the formula gives $V_2=\lim w_h/4^h=7/20$. A single $h$-hat strategy with more than $(7\cdot4^h-8)/20$ wins (for instance 1434 of 4096 at $h=6$) would refute the conjecture.

## 5. Files

`finite_exact.cpp` (exhaustive, $h\le4$), `finite_strategies.py` (construction of Section 2 and exact evaluation, $h\le8$), `logs/finite_exact.log`, `logs/finite_strategies.log`.

Added in version 5, for Section 6: `literature/six-hats-checks.zip` (`owncheck.py`, `owncover.py`, `ownaudit.py` with their outputs, the outputs of the published check and tests, the hashes of the ledgers, a README). Ruget's own files are not copied; they are named by commit and digest in Section 6.

## 6. Six hats, one shared strategy: Ruget's computation of 6 December 2026 (added in version 5)

**Source** [tested unless tagged]. Repository `github.com/douzebis/blog.atlant.is`, commit `ee0b1ff82d8c44cc9883922029b83c178c2103d4` (author date 6 Dec 2026, 06:14:30 UTC; tag `hats-six-hats`), directory `research/hats/six-hats/`; its README has 17,386 bytes, sha256 `69d73ee20402783d5db3c754d9d0e98cc340c6ce7ab4ecbc9c727421faa2dac5`, and calls itself "documentation of a computation, not an article". The solver logs are the file `hats-six-hats-logs.tar.xz` of the release `hats-six-hats` (published 6 Dec 2026, 09:22:56 UTC): 7,967,716 bytes, sha256 `6192b36b6f85f38ebcd25d1ddaee4770961de2043a2d8f1f522741b74892e8bb`, equal to the digest printed in the README. The result is in no paper: the HAL record hal-05886729 is still version 1 (looked up at 18:56 UTC), and three web searches found no other announcement.

**Convention.** These programs use the opposite colour to the preprint and to this document: the players point at white hats. Below, the *weight* of a stack is its number of hats of the colour the players point at (black, in this document).

**Claim** [read]. Two players, six hats each, the same strategy for both: at most 1433 winning configurations of 4096. Not claimed: two different strategies ("open"); a proof without a computer; a certificate ("SCIP's exact mode is trusted; no certificate was produced or checked").

**Argument** [read: the README; four of the five programs in full (633 lines); of the dispatcher (1,557 lines) the parts that define the cases, the ledger, the reading of the logs and the check].

1. *Weight classes.* If one player's stack is known to lie in a family $F$, the wins $(s,b)$ with $s\in F$ number at most a quantity $U(F)$, for any two strategies (the hint argument of [BFG+] Section 3). For $F$ = the stacks of weight $w$ on six hats, $U$ is 63, 267, 468, 427, 191 for $w=1,\dots,5$, and 32 for the stack of weight 6. Sum: 1448, so **no pair of strategies wins more than 1448**. The values for $w=1,5$ come from an enumeration; those for $w=2,3,4$ are each the optimum of an integer program for two strategies with one stack restricted to the class, split into 4, 50 and 4 cases and solved by SCIP 10.0.2 in exact rational arithmetic on 6 December 2026 (73 thread-hours). Weight 3 was first obtained on 15 November 2026 with floating-point runs.
2. *Model for one shared strategy.* 62 stacks (the two of a single colour are left out; they contribute 63 wins whatever the strategy), a 0/1 variable per stack and position (372), a variable per pair of stacks, the score as objective. The five weight-class inequalities are rows of the model; 2,015 inequalities of the same kind for pairs of stacks $\{t,t\oplus v\}$ are given to the solver as optional cuts.
3. *Cases.* A case fixes the strategy's choice for some stacks of weight 3, in the order 7, 11, 13, 14, 19, 21, 22, 25, 26 (stacks as numbers). It is closed when SCIP reports the model with these choices and "score above 1433.5" infeasible. A case not closed in 900 s is split on the next stack, with one new case per class of choices under the renamings of the six positions that keep the fixed choices and that stack.
4. *Record.* 15,684 closed cases with 5 to 9 choices fixed, 3,181 splits. First pass in floating point (3 to 4 Dec, 26 h 20 min, 1,960 thread-hours, 12,710,954 nodes). Second pass: every closed case solved again from the same model in SCIP's exact mode (4 to 5 Dec, 2,731 thread-hours); all 15,684 closed again, 52 of them only with cutting planes switched off. 20 cases also closed with the solver HiGHS. In all about 4,770 thread-hours on one machine with 40 cores. Each run writes a ledger in which every line carries the SHA-256 of the previous one and every closed case the digests of its model and of its solver log.

**What I checked on 10 December 2026** [tested]. Scripts and outputs: `literature/six-hats-checks.zip`.

1. *The published check.* `hats_dispatch.py verify` on the four ledgers, with the log archive unpacked: for six hats "hash chain: 18894 entries", "solver logs: 18808 checked, 0 problems", "cover: 15684 closed cases needed, 0 cases open", "COMPLETE"; with `--again`: "closed again in mode exact: 15684 of the 15684 closed cases of the cover". For weights 2, 3, 4: 6, 50, 6 logs and 4, 50, 4 cases, "COMPLETE". Every line equals the published `verify.txt`. The published unit tests: 32 run, "OK", 2 skipped because they need SCIP.
2. *The cover, with a program of my own* (`owncover.py`, none of his code). Hash chains of the four ledgers: unbroken, last digests as published. I recomputed the classes of choices at each of the 3,181 splits from the definition (renamings $\sigma$ of the positions with $\sigma(\text{stack})=\text{stack}$ and $\sigma(\text{fixed choices})=\text{fixed choices}$; for the weight classes, pairs of renamings, one for each player's positions) and walked the tree: complete for all four records, and all 15,684 (4, 50, 4) closed cases are needed. Closed cases by number of fixed choices: 294, 4,437, 8,401, 2,454, 98 for 5 to 9, as the README says.
3. *The logs, with the same program.* For each closed case: the log has the digest written in the ledger, its first line names the case and the digest of the manifest, the objective limit 1433.5 (267.5, 468.5, 427.5) is set, and there is exactly one status line, "problem is solved [infeasible]": 0 problems in 15,684 + 58 logs. Second pass: each of the 15,684 cases has a line "closed" in mode "exact" with the model digest of the ledger, and its log shows exact mode switched on, the limit and "infeasible": 0 problems; 52 carry the extra command. All 58 logs of the weight classes show exact mode.
4. *The model* (`ownaudit.py`). I let his writer produce the model without fixed choices (3,204,343 bytes) and read it with a parser of my own: 62 rows "= 1", 3,782 rows "<= 0", 5 weight rows, 2,015 optional cuts, 372 binary variables. On 401 shared strategies (one with 1433 wins, built as in Section 2 from a shared base; 150 random; 250 near the first) the objective of the model equals the number of wins counted directly over all 4096 pairs, and no row or cut is violated. The right sides of the weight rows are 62, 262, 458, 417, 186, which is (63, 267, 468, 427, 191) minus (1, 5, 10, 10, 5), the wins against the stack of weight 6 that the model leaves out; the subtraction is sound because the score does not depend on the choice made when seeing that stack [checked by hand]. The right sides of all 2,015 cuts equal my own enumeration of $U$ for two stacks. The left sides of the 5 weight rows and of 60 cuts drawn at random equal direct counts on 40 strategies. The model of a case is the model above plus one row per fixed choice (one case looked at). Model digests: for 80 closed cases drawn at random the text his writer produces has the digest of the ledger; for the weight classes, all 58.
5. *Small bounds and a known strategy* (`owncheck.py`). $U$ for weights 1, 5, 6 by enumeration of all $6^6$ assignments: 63, 191, 32. The pair of strategies of Section 2 on six hats wins 1433; counted by the weight of one player's stack: 63, 266, 468, 418, 186, 32 (the same for the other player). No class bound is violated; total slack 15 = 1448 − 1433, so a strategy with 1434 wins could lose at most 14 against the class bounds, as the README says.
6. *The symmetry argument*, by hand: renaming the positions maps a shared strategy to a shared strategy with the same wins; in the model with two strategies the two players' positions can be renamed separately.

**What these checks do not cover.**

- **No case was solved again by me**: this machine has no SCIP. That each of the 15,684 + 58 models has no solution above its limit rests on what SCIP wrote. SCIP's exact mode produced no certificate, so an error in it would pass every check above. What speaks against such an error [read]: floating point and exact mode agree on all 15,684 cases, and HiGHS on 20.
- The bounds 267, 468, 427 rest on the 58 exact runs. I confirmed their cover, logs and model digests, not the solving. The six-hat proof needs them: they are rows of its model.
- The model was compared with the game on 401 strategies and by reading the writer (195 lines), not proved line by line; model digests were recomputed for 80 of the 15,684 cases.
- Items 2 and 3 show that the tree of cases is complete and that the logs say what the ledger says. They cannot show that the logs come from the runs described; the chain of digests only ties ledger, models and logs together.
- The README gives "219 MB and 50,700 files" for the unpacked archive; I count 50,383 files with 189 MB (50,711 entries with the directories). I did not look for the reason.

**What follows for this document.**

- *Shared strategy, $h=6$*: the best score is exactly 1433, subject to trust in SCIP's exact mode. This is the six-hat analogue of the statement of [W] that 358 is optimal at $h=5$ among shared ("symmetric") strategies.
- *Two different strategies*: unchanged, $1433\le w_6\le1437$. $w_6=1433$ would follow from $\max H_5=1401/3968$ (Section 3, Step 4), or from the same case search on a model with two strategies; Ruget's notes name both routes [read].
- *Upper bounds on $w_6$ on the public record*, in order: 1496 (Stromquist, 2014, in [W]); 1448 (Ruget: named at the tag of 28 November 2026, with all three class bounds in exact arithmetic since 6 December 2026; does not use [Y]); 1437 (from $\max H_5\le17/48$ of [Y] and Proposition 17; stated in Ruget's repository on 28 November 2026; in this document since version 2 of 12 November 2026 at the latest, unpublished).
- *From bounds on $V_2$.* Section 4 gives $w_h\le1+(4^h-4)V_2$, so $w_6\le1+4092\,V_2$ [tested: exact fractions]. With $17/48$: 1450. With the workstream's bound $1785064249/5079674880$ (not public): 1438. Neither improves 1437. With the announced bound $449/1280$ ([S77] in `literature/summary.md`; unverified, manuscript not public): 1436, which would be new if that bound holds.
- *For the conjecture.* By Section 4 a six-hat pair of strategies with 1434 wins would refute $V_2=7/20$. That door is now closed for shared strategies and stays open for two different ones.
