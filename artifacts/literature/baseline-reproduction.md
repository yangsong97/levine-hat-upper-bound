# Baseline reproduction: exact values of the affine hint games for d = 3 and d = 4

Author: literature agent. Date: 2026-11-11. Code, logs and data: `literature/baseline-code-logs.zip`.

## Result

| Statement | Value | How established here | Status |
|---|---|---|---|
| $\max_P H_1=\max_P H_2$ | $3/8$ | exhaustive, plain Python with exact fractions | **verified** |
| $\max_P H_3$ | $81/224\approx0.361607$ | exhaustive over all Bell(14) = 190,899,322 partitions, integer arithmetic | **verified**, reproduces [BFG+] |
| $\max_P H_4$ | $57/160=0.35625$ | exhaustive branch and bound, integer arithmetic | **verified**, reproduces "Theorem 1" of [Y] |
| $\max_P H_5$ | $\ge1401/3968\approx0.353075$ | explicit partition, exact fractions | **verified** (lower bound for the relaxation, not a bound on $V_2$) |
| $\max_P H_6$ | $\ge45/128\approx0.351563$ | explicit partition, exact fractions | **verified** (same remark) |
| $\max_P H_5\le17/48$ | | | **not yet verified by me**; audit in progress |

Consequently, with the hint lemma below, **$V_2\le57/160=0.35625$ is established independently of the repository [Y]**: by a written proof (Sections 1–3) and an exhaustive exact computation done with code written only from the mathematical description, before I read any of [Y]'s source code. The computation agrees with [Y] in every number that can be compared (Section 5).

Notation as in `literature/summary.md`: labels $(a,b)$, $a\in\mathbb F_2^d\setminus\{0\}$, $b\in\mathbb F_2$, label index $2(a-1)+b$; label $(a,b)$ covers $x\in\mathbb F_2^d$ iff $a\cdot x\oplus b=1$; for a partition $P$ of the $m_d=2(2^d-1)$ labels, each block is kept independently with probability 1/2, $U$ is the union of the kept blocks, and
$$H_d(P)=\frac1{m_d}\,\mathbb E\max_x\#\{(a,b)\in U: a\cdot x\oplus b=1\}.$$

## 1. Why $V_2\le\max_PH_d(P)$ (proof)

Referee: draw a label $J=(a,b)$ uniformly, rows $R_1,R_2,\dots\in\mathbb F_2^d$ i.i.d. uniform, B's stack $Z$ i.i.d. fair, all independent, and set $X_i=a\cdot R_i\oplus b$. For fixed $J$ the $X_i$ are i.i.d. fair because $a\neq0$; so $(X,Z)$ has the law of the game. Reveal $R$ to both players and $J$ to B. For fixed $R$, B's index is a function $g_R(J)$, i.e. a partition $P_R$ of the labels; block $k$ is kept iff $Z_k=1$, independently with probability 1/2. A, who knows $Z$ and $R$, names an index $i$ and wins iff $J\in U$ and $J$ covers $R_i$. Given $R,Z$ this has probability $\frac1{m_d}\#\{J\in U:J\text{ covers }R_i\}\le\frac1{m_d}\max_x\#\{J\in U:J\text{ covers }x\}$. Averaging over $Z$: $\Pr[\text{win}\mid R]\le H_d(P_R)\le\max_PH_d(P)$. The players can ignore the extra information, so the original value is at most this. Valid for every finite stack height and for measurable strategies on infinite stacks. $\square$

## 2. The inequalities used by the $d=4$ search (proofs)

**Frames.** For a non-zero $n\in\mathbb F_2^4$ let $W_n=\{a\ne0:a\cdot n=0\}$ (7 elements, 14 labels). Let $c(x)$ be the number of kept labels covering $x$ and $c_n(x)$ the number of those with $a\in W_n$. Every $a\ne0$ lies in exactly 7 of the 15 frames, so $\sum_nc_n(x)=7c(x)$ and, for every retention state, $7\max_xc\le\sum_n\max_xc_n$. Put $N_n(P)=2^{14}\,\mathbb E\max_xc_n(x)$. Taking expectations,
$$H_4(P)=\frac{\mathbb E\max_xc}{30}\le\frac{\sum_nN_n(P)}{7\cdot30\cdot2^{14}}=\frac{\sum_nN_n(P)}{256\cdot13440}.\tag{F}$$

**A frame is a copy of the $d=3$ game.** List the elements of $W_n$ in increasing order $o_1<\dots<o_7$. Then $o_r=\bigoplus_{k:r_k=1}o_{2^k}$ (checked for all 15 frames by the program at start-up). With $\psi(x)=(o_1\cdot x,o_2\cdot x,o_4\cdot x)\in\mathbb F_2^3$, which is onto, $o_r\cdot x=r\cdot\psi(x)$. Hence label $(o_r,b)$ covers $x$ iff the $d=3$ label $(r,b)$ covers $\psi(x)$, and $N_n(P)$ equals the $d=3$ score $N$ (in units $2^{14}\,\mathbb E\max$) of the partition induced on the 14 labels of $W_n$, read in the order $(o_1,0),(o_1,1),\dots,(o_7,1)$. Distinct blocks stay distinct, so the induced blocks are kept independently with probability 1/2. In particular $N_n(P)\le82944$ ($=81/224$).

**Symmetry.** $H_4$ and the multiset of frame scores are invariant under $G_4$: $(a,b)\mapsto(Ma,b\oplus a\cdot c\oplus s)$, $M\in GL(4,2)$, $c\in\mathbb F_2^4$, $s\in\mathbb F_2$. For $s=0$: label $(Ma,b\oplus a\cdot c)$ covers $y$ iff $(a,b)$ covers $M^{\mathsf T}y\oplus c$. For the swap $s=1$: every point is covered by exactly 15 labels, so $c_{U^c}=15-c_U$; the complement $U^c$ has the law of $U$, and $c_{\sigma U}(x)=|U|-c_U(x)$; so $\mathbb E\max c_{\sigma U}=15-\mathbb E\min c_U=\mathbb E\max c_{U^c}=\mathbb E\max c_U$. The same computation inside a frame shows frame scores are preserved. $G_4$ permutes the frames transitively, and the stabiliser of the frame $W_8=\{1,\dots,7\}$ induces on its 14 labels the full group $G_3$ (order 2688).

## 3. The branch and bound and why it is exhaustive

Fix an integer $L$ and $T_L=(4860-L)/13440$ (note $15\cdot82944=256\cdot4860$).

*Claim.* Every partition $P$ of the 30 labels satisfies $H_4(P)\le\max(T_L,\text{largest exact value among the leaves})$.

*Search.* Roots: one representative $R$ of every $G_3$-orbit of $d=3$ partitions with $15(82944-N_R)<256L$. For each root, labels $0..13$ are fixed to $R$ and labels $14..29$ ($a=8,\dots,15$) are placed in increasing order, each into an existing block or a new one. Each of the 14 other frames meets $W_8$ in its three smallest elements, so it receives its 6 root labels first and its 8 new labels in its own canonical order; its current state is a prefix of a restricted-growth string, and its final score is at most the maximum of the $d=3$ table over all completions of that prefix. A child is discarded (i) if a frame that has just been completed scores more than $N_R$, or (ii) if $N_R+\sum_{n\ne8}\min(\text{prefix maximum}_n,N_R)\le256(4860-L)$. Complete partitions that are not discarded (leaves) are evaluated exactly: $N_{30}=2^{30}\,\mathbb E\max_xc(x)$ by a Gray-code walk over all $2^K$ block subsets.

*Proof of the claim.* Let $P$ be arbitrary and $N^*=\max_nN_n(P)$. If $15(82944-N^*)\ge256L$ then $\sum_nN_n\le15N^*\le256(4860-L)$ and (F) gives $H_4(P)\le T_L$. Otherwise choose $g\in G_4$ with $gP$ having its best frame at $W_8$ and $(gP)|_{W_8}=R$ a root ($N_R=N^*$); the program checks that the root list contains every $d=3$ partition with $15(82944-N)<256L$ (count in the full table $=$ sum of orbit sizes). Follow the path of $gP$ in the search below $R$. Rule (i) never fires, because no frame of $gP$ beats $N_R$. Prefix maxima only decrease along a path and are at least the final frame scores, so if rule (ii) fires anywhere then $\sum_nN_n(gP)\le256(4860-L)$ and $H_4(P)=H_4(gP)\le T_L$ by (F). If it never fires, $gP$ is a leaf and $H_4(P)$ is at most the best leaf. $\square$

All arithmetic is in integers; the comparison of the best leaf with $T_L$ is $448N_{30}$ against $(4860-L)2^{30}$.

## 4. Runs

Machine: 4 logical CPUs (2 cores), 8 GB. All runs use 4 threads.

| Program | What | Result | Time |
|---|---|---|---|
| `d3table` | all Bell(14) partitions of the $d=3$ game | max $N=82944$ ($81/224$), attained by 3920 partitions; min $57344$; 77 distinct values | 22 s |
| `d3orbits` | orbits of all 1,380,304 partitions with $N\ge81152$ under $G_3$ | 585 orbits; score invariant under all 2688 elements for every one of them (0 violations) | 8.4 min |
| `d4bb`, $L=40$ | | 13 roots, 17,984,631 nodes, 6,728 leaves, best leaf $4788/13440$ | 1.6 s |
| `d4bb`, $L=56$ | | 14 roots, 343,525,627 nodes, 530,680 leaves, best leaf $4788/13440$ | 4.3 s |
| **`d4bb`, $L=72$** | $T_{72}=4788/13440=57/160$ | **93 roots, 6,791,056,166 nodes, 16,671,664 leaves, best leaf $N_{30}=11475615744$, exactly $57/160$, on 832 leaves** | 66 s |
| `d4bb`, $L=72$, `-kernel` | same with the 16-element kernel symmetry | 1,265,421,661 nodes, 3,612,910 leaves; identical set of 242 distinct values and identical envelope (max $H_4$ per frame-bound sum) | 15 s |
| `check_exact.py` | plain-Python exact checks, see Section 6 | all pass | 1.6 s |

$d=3$ score levels (units $1/896$; partitions; orbits under $G_3$; orbits under $\mathrm{AGL}(3,2)$ without the swap): 324 (3920; 5; 8), 322 (16128; 8; 16), 321 (1344; 1; 2), 320 (159712; 79; 144), 319 (75264; 31; 62), 318 (545104; 223; 430), 317.75 (2256; 5; 10), 317.5 (11648; 6; 12), 317 (564928; 227; 442). The 8 orbits without the swap match the "8 types" of [BFG+].

**Theorem ($d=4$).** $\max_PH_4(P)=57/160$. *Proof.* Run $L=72$: $T_{72}=4788/13440$, and the best leaf equals $4788/13440$; by the claim $\max H_4\le57/160$, and the leaves attain it. $\square$

Values of $H_4\cdot13440$ just below the optimum that occur among the leaves of the $L=72$ run: 4788, 4781, 4774, 4770.5, 4768.75, 4767.875, 4767, 4765.25, 4763.5, 4760, 4756.5, ... . (These leaves all have total frame loss below 72; the complete list of partitions above 4760 needs $L\ge100$, which is running.)

Structure of the optimum (from the 832 optimal leaves, recomputed in Python): 5 or 6 blocks; 12 of the 15 frames at $81/224$; total frame loss 36 or 40.

## 5. Comparison with the repository [Y]

My programs were written from the mathematical description only. Numbers that both sides report:

| Quantity | Mine | [Y] |
|---|---|---|
| $d=3$ level counts 324 … 317 | 3920, 16128, 1344, 159712, 75264, 545104, 2256, 11648, 564928 | identical |
| orbits under $G_3$ per level | 5, 8, 1, 79, 31, 223, 5, 6, 227 | identical |
| $L=40$: roots / nodes / leaves | 13 / 17,984,631 / 6,728 | 13 / 18.0 M / 6,728 |
| $L=56$ | 14 / 343,525,627 / 530,680 | 14 / 343.5 M / 530,680 |
| $L=72$ | 93 / 6,791,056,166 / 16,671,664 | 93 / 6.79 B / 16,671,664 |
| optimal leaves at $L=72$ | 832 | 832 |
| best value | 57/160 | 57/160 |

The leaf sets are determined by the mathematics (a complete partition is a leaf iff it extends a root, no frame beats the root and the frame sum exceeds the threshold), so equal leaf counts mean both programs enumerate the same sets.

## 6. Independent checks (`check_exact.py`, exact fractions, definitions only)

- $\max H_1=\max H_2=3/8$ by exhaustive enumeration; the $2\times2$ and $4\times6$ hints of [BFG+] give $3/8$.
- $V_2^{(h)}=1/4,\ 5/16,\ 11/32$ for $h=1,2,3$ by brute force over all strategies of B with A's best response.
- One-sided truncated games (B looks at $t$ hats of A, A names one of those $t$ hats): $1/4,\ 5/16,\ 11/32$ for $t=1,2,3$; if A may also name a hat B does not look at: $5/16,\ 21/64,\ 89/256$.
- 300 random $d=3$ partitions and 112 orbit representatives rescored from the definition against the table: 0 mismatches.
- All 832 optimal $d=4$ leaves: exact value $57/160$; the 15 frame scores recomputed from the definition (maximum over all 16 points, no use of the isomorphism) sum to the program's frame sum; $H_4\le$ mean frame score.
- The explicit optimum printed in [Y]'s paper: $57/160$.
- The 8-block $d=5$ partition of [Y]: $H_5=1401/3968$; its 31 hyperplane values are $8\times4788$, $20\times4781$, $1\times4606$, $2\times4588.5$, mean $4764.74$ (units $1/13440$). The 7-block $d=6$ partition of [Y]: $H_6=45/128$.
- 40 random elements of $G_4$ (with and without swap) preserve $H_4$ on random partitions.
- Complementary-pair lemma: on 300 random $d=3$ partitions with a pair $(a,0),(a,1)$ in one block, moving both to singleton blocks never lowers the value.

## 7. What limits the published method, and what raising the parameter gives

The parameter is the dimension $d$ of the affine hint ($2^d$ rows, $2(2^d-1)$ columns).

| $d$ | bound on $V_2$ | cost | remark |
|---|---|---|---|
| 3 | $81/224=0.361607$ | Bell(14) $=1.9\cdot10^8$ partitions, 22 s | published [BFG+] |
| 4 | $57/160=0.35625$ (exact value of the relaxation) | $6.8\cdot10^9$ nodes, 66 s | verified here |
| 5 | between $0.353075$ and $0.354167$ | [Y]: $7\cdot10^{10}$ nodes, 8.6 h on 2 cores, plus about 3.5 h for the $d=4$ lists, for $17/48$ | upper end claimed, not yet verified |
| 6 | at least $0.351563$ | unknown | lower bound verified |

So the affine family can give at most $0.35625-0.353075=0.0032$ more at $d=5$ and at most $0.0047$ more at $d=6$; it cannot reach $7/20$ at any $d\le6$. Each step in $d$ has cost several orders of magnitude so far ($d=3$: seconds by brute force; $d=4$: a minute, but only with the frame decomposition; $d=5$: about half a day with hyperplane lists and coupling, and still 0.0011 above the best known partition).

What limited [BFG+] was the Bell-number loop (Bell(30) $\approx8.5\cdot10^{23}$ for $d=4$). The decomposition "average over sub-hints, each solved exhaustively, then branch and bound" removes that limit for $d=4$.

## 8. Files in `baseline-code-logs.zip`

- `rgs.h`, `d3table.cpp`, `d3orbits.cpp`, `d4bb.cpp`, `check_exact.py`: sources. Build: `g++ -O3 -march=native -std=c++17 -pthread`.
- `logs/`: `d3table.log`, `d3orbits.log`, `d4_L40.log`, `d4_L56.log`, `d4_L72.log`, `d4_L72_kernel.log`, `check_exact.log`.
- `data/d3_hist.txt` (full $d=3$ histogram), `data/d3_orbits_317plus.txt` (585 orbit representatives), `data/d4_L72_top.*` (the 832 optimal leaves: $N_{30}$, block count, frame sum, block of each label), `data/d4_L72_env.txt` (envelope), `data/d4_L72_env.txt.values` (all 242 leaf values with counts).
- Not included: `d3_scores.bin` (764 MB; regenerate with `./d3table data/d3_scores.bin 4`).

Commands:
```
./d3table data/d3_scores.bin 4
./d3orbits data/d3_scores.bin 81152 data/d3_orbits_317plus.txt
./d4bb data/d3_scores.bin data/d3_orbits_317plus.txt 72 4 -dump data/d4_L72_top 4788 -env data/d4_L72_env.txt
python3 check_exact.py data
```
