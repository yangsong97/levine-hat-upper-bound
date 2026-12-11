# Test of the engine branch for direct-mode nodes with more than `penmaxm` blocks

**Structure agent, 18 November 2026. Version 1.**

**Why.** In run J and in run K, in both copies of each, 40,202 nodes of direct mode had more than 16 blocks, all under root 154 of shard 26 (`solvers/paper-engine.md`, Section 11, observation A; the count is the field `directNodesWithoutPenaltyBound` of the logs). For such a node the engine has no penalty bound; it takes a separate branch of the function `directNode`. I had read that branch as code (`structure/verification-solvers.md`, Section 6.2, on engine version 4). At the time of that reading no published run had entered it, and it had not been tested by a second agent (`paper/source-errata.md`, no. 21). The orchestrator ordered a test on 18 November. This is the report.

**What kind of evidence this is.** A test by computation on the nodes that occurred. The checks are made by my own programs, written from the definitions; they contain no line of the engine. The test is not a proof, and it does not replace the reading of the code. The reader of the branch and the author of the test are the same agent: this is a test by a second program, not by a second agent.

**Labels.** [computed]: exact integer or rational arithmetic, the log is named. [read]: read in the source named. [proven]: the argument is in this note.

## 0. Result

**Nothing was found.** In every comparison the engine and my programs agree; no cut node has a pair-free completion above the threshold among the completions examined; no child is missing. The two events for which the orchestrator had asked for an immediate message (a cut node with a pair-free completion above the threshold, a missing child) did not occur.

| part | what was compared | on what | result |
|---|---|---|---|
| reproduction (Section 3) | the header line and the line of root 154 in the published logs (two copies of run J, two of run K) against four runs of root 154 alone | 64 fields of the root line that are not times | equal in all four runs; `dnopen=40202` |
| (i) (Section 4.1) | every node of the branch: it is a legal node; the engine's sum equals mine; the engine's decision "cut" equals "L4 number $\le\tau$", decided in exact fractions | 40,202 nodes in run J, 40,202 in run K | 0 differences; 40,072 nodes cut, 130 not cut, in each run |
| (ii) (Section 4.2) | the children of every node that is not cut are exactly the $m^2+m+1$ pair-free placements of the lowest free direction, and every child is processed | 130 nodes with 40,198 children, in each run | exact |
| (iii) (Section 4.3) | pair-free completions of the cut nodes: the inequality L4, $13440H_5\le\tau$, the inherited lower bound of $\omega_5$, $K_5\le\tau$ | run J: 13,260,886 completions of the 40,072 cut nodes; run K: 13,262,666. A sample: no cut node has fewer than 5 free vectors | no violation; largest $13440H_5$ found: 4677.06, by the greedy search on 2,000 nodes |
| (iv) (Section 4.4) | complete partitions: the engine's $\Phi_5$, number of blocks and decision against my exact values | 560 in run J, 5,886 in run K (none of them below a node of the branch) | equal; none above $\tau$ |
| (b) (Section 5) | the list of leaves of a root with leaves for `penmaxm` = 16, 14, 12, 10 | roots 922 and 1306 of shard 26, options of run K | identical lists; at `penmaxm=10` the branch takes 425,959 and 15,005,853 nodes |
| (b′) (Section 6; added by me) | (i) to (iv) on the nodes of the branch of root 922 at `penmaxm=10` | 425,959 nodes with 11 to 16 blocks and 1 to 7 free vectors; 122,434 complete partitions | 0 differences; **all** pair-free completions of the 532 cut nodes with 2 free vectors and of 300 of the 2,946 cut nodes with 3 free vectors: none above $\tau$; a greedy search on all 422,785 cut nodes: largest $13440H_5$ found 4712.72 |

**Not covered** (Section 7 has the full list). Under root 154 the completions of a cut node cannot be enumerated (at least 5 free vectors, more than $10^{12}$ completions per node): part (iii) there is a sample and a search, and the statement "no completion of a cut node is a leaf" rests on the two proven inequalities of Section 1 together with part (i). The inherited lower bound of $\omega_5$ is tested only on the completions examined. Only one root has nodes with more than 16 blocks; the block counts tested there are 17 to 20, the numbers of free vectors 5 to 7.

## 1. The branch [read]

**Source.** `d5glue.cpp`, version 7.3 (run K; sha256 2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368): function `directNode`, lines 825–866, and `kExceeds`, lines 102–107. Version 7 (run J; 24472628fdabe1983e3a05facf00daa84c9ba4ef7553f5b9c976ab9c0400f309): lines 796–830 and 85–90. `kExceeds`, `sweep5blk` and `leafAbove` are the same text in the two versions; `directSolve` and `directNode` differ only by eight lines of version 7.3 that hand a child over to another thread, where the same `directSolve` searches it [computed: `cmp_versions.py`, `logs_cmp_versions.txt`].

**Notation.** Labels $(a,b)$, $a=1,\dots,31$ a direction, $b\in\{0,1\}$. A node $N$ of direct mode gives some labels a block number in $0,\dots,m-1$; a direction with both labels unplaced is a free vector; $F$ is their number. With the node come two integers `lbW`, `lbM`; $\lambda=\mathrm{lbW}/(16\cdot2^{\mathrm{lbM}})$ is the lower bound of $\omega_5$ that the node inherits from its ancestors. $\Phi_5(N)$ is the value of `sweep5blk` divided by $2^m$ (the placed labels alone). For a complete partition $Q$: $13440H_5(Q)=3360+\frac{1680}{31}\Phi_5(Q)$ and $K_5(Q)=13440H_5(Q)-\frac{141}{62}\omega_5(Q)$. A leaf is a pair-free partition with $K_5>\tau$; $\tau=\frac{2342783}{496}=4723.3528$ in run J and $\frac{18739679}{3968}=4722.7014$ in run K.

**What the branch does** (line numbers of version 7.3). Lines 837–840 are entered if $m>$ `penmaxm` or $F>8$. In runs J and K `penmaxm` is 16 (a larger value is refused, line 1055), and with `directf=8` a node of direct mode has at most 8 free vectors.

1. The node is counted (`dnopen`, in the summary line `directNodesWithoutPenaltyBound`). The program stops with an error if $m>30$.
2. The **L4 number** $B(N)=3360+\frac{1680}{31}\bigl(\Phi_5(N)+F\bigr)-\frac{141}{62}\lambda$ is compared with $\tau$: the node is cut if and only if $B(N)\le\tau$. In the code this is `!kExceeds(sweep5blk(blk, m), m, nfree, lbW, lbM)`, in 128-bit integers; I derived the inequality again from lines 104–106 with $\Gamma=\frac{589}2$.
3. If the node is not cut (line 846): $a$ is the lowest free direction. Label $(a,0)$ goes to block $k$ and $(a,1)$ to block $k_2$, for all $k,k_2\in\{0,\dots,m\}$ with $k_2\ne k$ or $k=k_2=m$; the number $m$ means a new block, and $(m,m)$ means two different new blocks. These are $m^2+m+1$ children. Each child goes to `directSolve` (the pattern rule of the option `topclose`, then `directNode` again; a complete partition gets the leaf test `leafAbove`).

**What must hold for the branch to be right.**

- (C) Every pair-free completion $Q$ of a cut node has $K_5(Q)\le\tau$.
- (E) Every pair-free completion of a node that is not cut is a completion of exactly one child.

(E) [proven]. Let $Q$ be a pair-free completion of $N$ and $a$ the lowest free direction. The block of $Q$ that contains $(a,0)$ either contains a placed label, and then it is one of the $m$ blocks of $N$, or it contains none, and then it is a new block; the same for $(a,1)$. The two labels lie in different blocks of $Q$, because $Q$ is pair-free; if both blocks are new, they are two different new blocks. So exactly one pair $(k,k_2)$ of step 3 describes $Q$.

(C) [proven, given two statements that are proven elsewhere]. The first is L4: $\Phi_5(Q)\le\Phi_5(N)+F$ for every pair-free completion $Q$ of $N$ (`verification-solvers.md`, Section 1, row "L4 direct bound"; it is the bound T of `structure/pruning-bounds.md`). The second is $\omega_5(Q)\ge\lambda$ for every completion $Q$ of $N$: $\lambda$ is the bound OscLB of the node where direct mode started, which holds for all completions of that node (`verification-solvers.md`, Section 5.2, row G10). Then $K_5(Q)=3360+\frac{1680}{31}\Phi_5(Q)-\frac{141}{62}\omega_5(Q)\le B(N)\le\tau$.

**What the test therefore asks.** Does the engine compute $\Phi_5(N)$, $F$ and the comparison correctly at these nodes (part (i))? Does it make exactly the children of step 3 and process them (part (ii))? Do L4 and the inherited bound hold on real completions, and is no completion of a cut node a leaf (part (iii))? Are the complete partitions evaluated correctly (part (iv))?

## 2. The programs of the test

**The dump patch** (`mk_dump_patch.py`; the patches are `dump_patch_v7.diff` and `dump_patch_v73.diff`, with the same changed lines for both versions). It adds a helper of ten lines and four write statements, and changes no rule and no counter [read; and computed: Sections 3 and 6]. It writes:

- an N line at the entry of the branch (after `st.dnopen++`): a running number, the 62 labels, $m$, $F$, `lbW`, `lbM`, the value of `sweep5blk`, and the value of the cut expression of line 840, which the patch evaluates a second time;
- a C line for every child of a node of the branch that is not cut: the number of the parent, the labels of the child, its $m$ and $F$, and $a,k,k_2$;
- an L line for every complete partition of direct mode: labels, $m$, the value of `sweep5blk`, the result of `leafAbove`, `lbW`, `lbM`;
- a T line for a node closed by a pattern rule (none occurs in these runs).

The cut flag of an N line is the patch's own evaluation of the expression. That the engine acted on the same value is seen from the lines themselves: the children of a node are written only if the flag says "not cut" and the engine reaches the loop of step 3, and every N line except the entry nodes is such a child (Section 4.2).

**`dbcheck.cpp`** (own code). For a set $U$ of blocks let $\hat f_U(x)=\sum(\pm1)(-1)^{a\cdot x}$, summed over the placed labels $(a,b)$ in the blocks of $U$, with sign $+$ for $b=1$ and $-$ for $b=0$, $x\in\mathbb F_2^5$. Let $S'(N)=\sum_U\max_x\hat f_U(x)$ over all $2^m$ sets $U$. Then $\Phi_5(N)=2S'(N)/2^m$, so the engine's sum must be $2S'$. The program has four modes.

- `eval`: for every N line, whether the node is legal (no direction with exactly one placed label, no direction with both labels in one block, the block numbers are $0,\dots,m-1$ and all used, $m$ and $F$ as dumped, $F\ge1$), and $S'$ by the plain sum over all $2^m$ sets. For every node that is not cut, my own list of the placements of step 3 against the C lines of the node (as sets of label strings, after renaming the blocks in the order of first appearance), and a search of every child among the N, L and T lines, with multiplicity. The complete partitions are written out for `komega`.
- `comp`: completions of cut nodes. For a node with one free vector, $S'$ of all $m^2+m+1$ completions comes from three tables over the $2^m$ sets (routine `lastVector`). For a node with two free vectors, all placements of the first and `lastVector` for the second. For a node with three or more, one placement of each free vector but the last is drawn at random (uniformly among the placements, fixed seed), then all placements of the last.
- `greedy`: a search for a completion with a large $H_5$. The free vectors are placed one after the other, each at the placement with the largest $S'/2^m$; then each is taken out once more and placed at its best placement. This gives a lower bound of the maximum over the completions, nothing more.
- `self`: on 400 random nodes with one or two free vectors, `lastVector` against the plain sum over all completions: 0 differences in the number of completions, in the largest value and in the number above a test threshold; and the plain sum against `komega` on 400 random complete partitions: 0 differences [computed: `logs_job_logs.txt`].

**`dbreport.py`** (own code): the L4 number and every comparison with $\tau$, in Python fractions.

**`komega.cpp`** (own code, from `structure/predictions-list-mode.zip`): for a complete partition, $\Phi_5$ as a sum over the $2^{m-1}$ sign classes of $\max-\min$ (a formula different from the one of `dbcheck`), and the exact $\omega_5$, in integers.

So $\Phi_5$ of a complete partition is computed three times: by the engine, and by two own programs with two formulas.

## 3. Root 154 alone: the published line is reproduced [computed]

Root 154 of shard 26 is a level-4 partition with 10 blocks and $h=4767.875$. The commands are those of the runs with `roots=154-154` added (`job_root154.sh`, log `logs_job_root154.txt`):

- run J: `d5glue data/d4_lit_f4723_pairfree.txt 2342783 496 4723 1 OUT shard=26/64 roots=154-154 pen=32 directf=8 gamma=589/2 listmode topclose closednodes`
- run K: `d5glue data/d4_lit_f4722_pairfree.txt 18739679 3968 4722 1 OUT shard=26/64 roots=154-154 pen=32 directf=8 gamma=589/2 listmode topclose closednodes tasktimes`

| run | options | binary | sha256 of the binary | time (4 threads) |
|---|---|---|---|---|
| R1 | run J | version 7, binary of the run | cadf846ef035b6d317d7d0d4a202c49e0e5cf567ab4b431dbbe1323e2ff88c01 | 281 s |
| R2 | run J | version 7 with the dump patch | 070dd84c31206b8ba0230f1d4c9cd2904ecf63f99e94ba45c89b98adb3321d18 | 284 s |
| R3 | run K | version 7.3, binary of the run | 140f17f53c97f0a37f0da8b3927d80c6f72ceba0437167add4a18dbdcd319bf0 | 356 s |
| R4 | run K | version 7.3 with the dump patch | 0b14abbe9adcd6c76ac14f0045486b65bad5a09865a9478cb6f793f146dcc120 | 355 s |

The binaries of R1 and R3 have the hashes that `solvers/paper-engine.md` gives for the binaries of runs J and K. The lists have sha256 b61099ea855c98e4ceb2a0247543cc175890ae12f02ee24f166534391c8caf45 (floor 4723) and 89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207 (floor 4722).

Compared with the published `shard_26.log` of both copies of each run (`cmp_rootline.py`, log `logs_job_logs.txt`, which gives the sha256 of the four published logs): the header line, which carries the options, is equal; the line of root 154 is equal in all 64 fields that are not times, in R1 and R2 against run J and in R3 and R4 against run K. The two published copies of each run are equal to each other in the same fields. The root has no leaf (`above=0`), and no node below it is closed by a pattern rule (`closedn=0`).

| | `nodes` | `completes` | `above` | `directCalls` | `dskipped` | `dnopen` |
|---|---|---|---|---|---|---|
| run J, root 154 | 1,464,515 | 560 | 0 | 8,155 | 13,038,560 | 40,202 |
| run K, root 154 | 1,464,515 | 5,886 | 0 | 9,066 | 17,235,093 | 40,202 |

The dumps of R2 and R4 have 40,202 N lines, 40,198 C lines, 560 and 5,886 L lines, and no T line.

In the published logs of run J, both copies and all 64 shards (29,752 root lines per copy), root 154 of shard 26 is the only root with `dnopen` above 0. Of run K I have the logs of shard 26 only (470 root lines per copy): there too it is the only one [computed: `cmp_dnopen.py`, `logs_cmp_dnopen.txt`].

**The nodes of the branch, by free vectors and blocks** (the same table for run J and run K; `logs_job_logs.txt`):

| free vectors | 17 blocks | 18 blocks | 19 blocks | 20 blocks | all | cut |
|---|---|---|---|---|---|---|
| 7 | 4 | | | | 4 | 0 |
| 6 | 1,088 (970 cut) | 136 (128 cut) | 4 (4 cut) | | 1,228 | 1,102 |
| 5 | 32,096 | 6,460 | 406 | 8 | 38,970 | 38,970 |
| all | | | | | 40,202 | 40,072 |

The two runs do not visit the same 40,202 nodes: 29,998 nodes occur in both runs, 10,204 only in run J and 10,204 only in run K; three of the four nodes with 7 free vectors are common. On the common nodes the engine's $m$, $F$, sum, inherited bound and cut flag are the same in both runs. In each run the 40,202 nodes are different from each other [computed: `cmp_dumps.py`, `logs_cmp_dumps.txt`]. The inherited bound is $\lambda=\frac{805}{512}$ at every one of these nodes, in both runs.

## 4. The four checks at root 154 [computed]

Logs: `logs_job_logs.txt` (parts (i), (ii), (iv), program `dbcheck eval`) and `logs_job_comp2.txt` (part (iii), and the exact arithmetic of `dbreport.py` for all parts).

### 4.1 (i) The nodes and the cut decision

| | run J | run K |
|---|---|---|
| nodes of the branch | 40,202 | 40,202 |
| not legal, or at most 16 blocks | 0 | 0 |
| engine's sum $\ne2S'$ (my plain sum over the $2^m$ sets) | 0 | 0 |
| cut by the engine / not cut | 40,072 / 130 | 40,072 / 130 |
| my decision ($B(N)\le\tau$, fractions) differs from the engine | 0 | 0 |
| cuts that need the term $\frac{141}{62}\lambda$ (without it the number is above $\tau$) | 33 | 45 |
| smallest $\tau-B(N)$ over the cut nodes | $\frac{52817}{31744}=1.6638$ | $\frac{32137}{31744}=1.0124$ |
| largest $B(N)-\tau$ over the nodes not cut | 32.445 | 33.097 |

### 4.2 (ii) The children

In each run 130 nodes are not cut: the 4 nodes with 7 free vectors (17 blocks) and 126 nodes with 6 free vectors (118 with 17 blocks, 8 with 18 blocks). For every one of them the set of children written by the engine is the set of all $m^2+m+1$ pair-free placements of the lowest free direction from my own enumeration: no node with a wrong number of children, no node with a wrong set. The children are $4\cdot307+118\cdot307+8\cdot343=40{,}198$. Every child occurs again as a node of the dump, with multiplicity; all 40,198 are N lines, that is, nodes of the branch. The N lines that are not a child are the 4 nodes with 7 free vectors, the entry nodes of the branch (`logs_cmp_dumps.txt`). There is no C line of a cut node.

### 4.3 (iii) Completions of the cut nodes

No cut node has fewer than 5 free vectors, so a cut node has more than $10^{12}$ pair-free completions and they cannot all be evaluated. What was done, for each run:

1. **Sample, all cut nodes.** For each of the 40,072 cut nodes: one random placement of each free vector but the last, then all placements of the last (`dbcheck comp`).
2. **Exact $\omega_5$.** One of these completions per node was kept; of the 40,072 kept completions 4,000 were chosen at random (`mk_subsample.py`) and evaluated by `komega`.
3. **Search.** For 2,000 cut nodes, the 1,000 with the smallest $\tau-B(N)$ and 1,000 others chosen at random (`mk_greedy_ids.py`), the greedy search of Section 2; its result was evaluated by `komega`.

| | run J | run K |
|---|---|---|
| completions evaluated in step 1 | 13,260,886 (5 free vectors: 12,894,386; 6: 366,500) | 13,262,666 (12,897,644; 365,022) |
| nodes with a completion that violates L4 | 0 | 0 |
| completions with $13440H_5>\tau$ | 0 | 0 |
| largest $13440H_5$ of a completion | 4580.794 | 4581.057 |
| step 2: completions with $\omega_5<\lambda$ | 0 of 4,000 | 0 of 4,000 |
| smallest $\omega_5-\lambda$ | $\frac{85871}{65536}$ | $\frac{163393}{131072}$ |
| completions with $K_5>\tau$; largest $K_5$ | 0; 4540.324 | 0; 4550.175 |
| step 3: results that violate L4 | 0 of 2,000 | 0 of 2,000 |
| results with $13440H_5>\tau$, with $K_5>\tau$, with $\omega_5<\lambda$ | 0, 0, 0 | 0, 0, 0 |
| largest $13440H_5$; largest $K_5$ | 4677.065; 4671.162 | 4677.065; 4671.162 |
| `komega` against my sum on the results | 0 differences | 0 differences |

The first job for step 2 was stopped by me while `komega` ran on all 40,072 kept completions of run J, because it would have taken 17 more minutes; the second job uses the 4,000 (`logs_job_comp_first_start.txt`, `logs_job_comp2.txt`).

### 4.4 (iv) The complete partitions

Under root 154 no complete partition lies below a node of the branch: every node of the branch with 5 free vectors is cut. The complete partitions of the dump (560 in run J, 5,886 in run K) are those that direct mode reaches through nodes with at most 16 blocks. They test the leaf test, which the branch shares with the rest of direct mode.

| | run J | run K |
|---|---|---|
| complete partitions | 560 | 5,886 |
| number of blocks: engine against `komega` | 0 differences | 0 differences |
| $\Phi_5$: engine against `komega` and against my plain sum | 0 differences | 0 differences |
| $K_5>\tau$ by my values (fractions) | 0 | 0 |
| decision differs from the engine | 0 | 0 |
| exact $\omega_5$ below the inherited bound | 0 | 0 |
| largest $K_5$ | 4721.064 | 4721.064 |

The path "node of the branch, then a complete partition" is tested in Sections 5 and 6.

## 5. (b) The same roots with a smaller `penmaxm` [computed]

With a smaller `penmaxm` the nodes of direct mode with more than `penmaxm` blocks take the branch instead of the penalty bound. The leaves of a root must not depend on `penmaxm`. Roots of shard 26 that have leaves were run alone with the options of run K, with the binary of run K, and `penmaxm=`16, 14, 12, 10 (`job_penmaxm.sh`; logs `logs_job_penmaxm_a.txt`, `logs_job_penmaxm_346.txt`). The header line of every log shows the value used. Compared: the sorted leaf file `.above` (a line gives the root, the partition, the sum, the number of blocks and the exact $\omega_5$).

| root (blocks) | `penmaxm` | `dnopen` | `completes` | `above` | sha256 of the sorted leaf file | time |
|---|---|---|---|---|---|---|
| 922 (6) | 16 | 0 | 105,471 | 9,579 | 43477d8109fa4bd2713db67c6d6e2b216a912318e2e696cf88f2293f646d62f0 | 23 s |
| | 14 | 0 | 105,471 | 9,579 | the same | 23 s |
| | 12 | 0 | 105,471 | 9,579 | the same | 25 s |
| | 10 | 425,959 | 122,434 | 9,579 | the same | 24 s |
| 1306 (7) | 16 | 0 | 288,288 | 26,162 | dfd258695c367543c2f6f28f291d3870c088fc62f8b4135f6949abb64886892c | 43 s |
| | 14 | 0 | 288,288 | 26,162 | the same | 45 s |
| | 12 | 3 | 288,837 | 26,162 | the same | 44 s |
| | 10 | 15,005,853 | 601,904 | 26,162 | the same | 74 s |
| 346 (4) | 16, 14, 12, 10 | 0 | 9,520 | 9,520 | 8fe3c633a4b643c8e48522ecaed209b4137008a1173b2a4854d8696aa3a7db7e, four times | 17 s |

Root 346 does not reach the branch at any of these values; it is in the table only because it was run. At `penmaxm=10` the branch takes 425,959 nodes under root 922 and 15,005,853 under root 1306, and more complete partitions are reached (16,963 and 313,616 more); the leaves stay the same, line for line. So on these two roots the branch loses no leaf that the penalty bound keeps and adds none.

Values of `penmaxm` below 10 were not tried: the number of nodes grows fast (root 1306: 3 nodes at 12, 15 million at 10), and with `penmaxm=8` a run cannot end in practice. The branch cannot be tested in this way on nodes with more than 16 blocks, because `penmaxm` is at most 16.

## 6. (b′) The four checks on the nodes of the branch of root 922 at `penmaxm=10` [computed]

This part was not ordered; I added it because under root 154 no cut node has fewer than 5 free vectors, so that no cut there can be checked on all completions. Under root 922 with `penmaxm=10` the branch has nodes with 1 to 7 free vectors.

Root 922 was run with the options of run K, `penmaxm=10` and the binary with the dump patch (`job_pm10dump.sh`, log `logs_job_pm10dump_922.txt`). Its root line equals that of the published binary at `penmaxm=10` in all 63 fields that are not times, and its sorted leaf file has the sha256 of Section 5. The dump has 425,959 N lines, 442,786 C lines, 122,434 L lines, no T line.

**Nodes of the branch, by free vectors** (blocks 11 to 16):

| free vectors | 1 | 2 | 3 | 4 | 5 | 6 | 7 | all |
|---|---|---|---|---|---|---|---|---|
| nodes | 127 | 532 | 2,950 | 403,010 | 19,199 | 140 | 1 | 425,959 |
| cut | 0 | 532 | 2,946 | 402,988 | 16,319 | 0 | 0 | 422,785 |

**(i)** 0 nodes that are not legal or have at most 10 blocks; engine's sum $=2S'$ on all; my decision equals the engine's on all 425,959. 69 cuts need the term with $\lambda$. The inherited bounds are $\frac{19}{16}$ (49 nodes), $\frac{193}{128}$ (413,508), $\frac{195}{128}$ (38), $\frac{103}{64}$ (12,364). The smallest $\tau-B(N)$ over the cut nodes is $\frac{571}{7936}=0.0720$.

**(ii)** 3,174 nodes are not cut (127 with 1 free vector, 4 with 3, 22 with 4, 2,880 with 5, 140 with 6, 1 with 7). For each the children are exactly the $m^2+m+1$ placements; the 442,786 children all occur again in the dump, 425,823 as nodes of the branch and 16,963 as complete partitions. 136 nodes of the branch are entry nodes. 37 nodes are visited twice, with different inherited bounds, from different starting nodes of direct mode; their sums and cut flags agree (`logs_cmp_dumps.txt`).

**(iv)** 122,434 complete partitions, of which 16,963 are children of nodes of the branch: number of blocks and $\Phi_5$ equal to `komega` and to my plain sum on all; $K_5>\tau$ by my values on 9,579, the number of leaves of the engine; the decision differs on none; no exact $\omega_5$ below the inherited bound; largest $K_5=4726.622$.

**(iii)** (`logs_job_pm10dump2_922.txt`, `logs_job_pm10dump3_922.txt`, `logs_job_pm10dump4_922.txt`)

| cut nodes | completions evaluated | how chosen | violate L4 | $13440H_5>\tau$ |
|---|---|---|---|---|
| all 532 with 2 free vectors | 10,403,356 | **all pair-free completions** | 0 | 0 |
| 300 of the 2,946 with 3 free vectors: the 150 with the smallest $\tau-B(N)$ (1.996 to 18.403) and 150 at random | 877,558,642 | **all pair-free completions** | 0 | 0 |
| all 2,946 with 3 free vectors | 433,718 | sample as in Section 4.3 | 0 | 0 |
| all 402,988 with 4 free vectors | 63,802,340 | sample | 0 | 0 |
| all 16,319 with 5 free vectors | 2,608,203 | sample | 0 | 0 |

The largest $13440H_5$ of a completion is 4705.842 in the second row and 4705.101 in the other four rows together. For the second row my own enumeration in Python (`mk_f3_children.py`) writes the $m^2+m+1$ children of each of the 300 nodes as nodes with two free vectors, 41,322 in all, and the unchanged `dbcheck comp` evaluates all completions of these; `f3report.py` collects the result by node and tests L4 for the node with 3 free vectors.

Exact $\omega_5$ and search (`logs_job_pm10dump4_922.txt`; the job before it, `logs_job_pm10dump3_922.txt`, did the same on 4,000 kept completions and on 2,000 nodes, with the same outcome):

- One kept sample completion for each of the 422,253 cut nodes with three or more free vectors, evaluated by `komega`: none has $\omega_5$ below the bound that its node inherits (smallest $\omega_5-\lambda$: $\frac{257}{256}$); none has $K_5>\tau$; largest $K_5$ 4649.653.
- Greedy search on all 422,785 cut nodes, the results evaluated by `komega`: no result violates L4; `komega` and my sum agree on all 422,785 results; none has $13440H_5>\tau$, none has $K_5>\tau$, none has $\omega_5<\lambda$; largest $13440H_5$ 4712.722, largest $K_5$ 4707.152.

So under root 922 every cut of a node with 2 free vectors is confirmed on all completions (smallest $\tau-B(N)$ among these nodes: 14.27), and the cuts of 300 nodes with 3 free vectors as well (smallest: 1.996). The cuts with the smallest margins, 0.41 at 4 free vectors and 0.07 at 5, are tested by the samples and by the greedy search only (`margins_by_F.py`, `logs_margins_by_F.txt`).

## 7. What the test does not cover

1. **All completions of a cut node under root 154.** No cut node there has fewer than 5 free vectors. Part (iii) of Section 4 is a sample of about 330 completions per node, and a greedy search on 2,000 of the 40,072 nodes. That no completion of these nodes is a leaf rests on L4 and on the inherited bound (proofs, Section 1) and on part (i), which shows that the engine evaluates the L4 number correctly at every one of the nodes.
2. **The inherited lower bound of $\omega_5$.** It is an input of the branch, computed at the ancestors by other parts of the engine. Here it is compared with the exact $\omega_5$ only on the completions that were examined: Sections 4.3, 4.4 and 6.
3. **Complete partitions below nodes of the branch with more than 16 blocks.** None exists under root 154. The path is tested only at 11 to 16 blocks (Sections 5, 6).
4. **Other block counts and numbers of free vectors with more than 16 blocks.** The nodes that occur have 17 to 20 blocks and 5, 6 or 7 free vectors; only root 154 has such nodes. The code of the branch does not distinguish block counts above `penmaxm`, but this is reading, not test.
5. **All completions of the cut nodes with 4 or 5 free vectors under root 922**, and of 2,646 of the 2,946 with 3 free vectors: samples and the greedy search only.
6. **Root 1306 at `penmaxm=10`**: only the leaf lists were compared (Section 5); the 15 million nodes were not dumped.
7. **Branches of the code that these runs do not take**: the planted mode (`plant=`), the option `nog13` (no bound in the branch), the stop at more than 30 blocks, the case of more than 8 free vectors, and nodes closed by a pattern rule below a node of the branch (no T line occurs).
8. **The other shards of run K.** That all 40,202 nodes of run K lie under root 154 is taken from `solvers/paper-engine.md`; I saw it in the logs of shard 26 only. For run J I saw it in all logs (Section 3).
9. **Who tested.** One agent, the one who had read the branch. No second agent has run or read this test.
10. **The dumps are the patch's view.** The values in the N lines are computed by the patch with the engine's own functions `sweep5blk` and `kExceeds`; what my programs check is that these values are right. That the unpatched binary computes the same is supported by the equality of all counters and leaves (Sections 3, 6), not shown line by line.

## 8. Files

`structure/direct-branch-test.zip` (the file `SHA256SUMS.txt` in it lists every member):

| file | content |
|---|---|
| `dbcheck.cpp`, `dbreport.py`, `f3report.py`, `komega.cpp` | the checking programs (own code) |
| `mk_dump_patch.py`, `dump_patch_v7.diff`, `dump_patch_v73.diff` | the dump patch |
| `job_root154.sh`, `job_logs.sh`, `job_comp.sh`, `job_comp2.sh`, `job_penmaxm.sh`, `job_pm10dump.sh`, `job_pm10dump2.sh`, `job_pm10dump3.sh`, `job_pm10dump4.sh` | the jobs, as run |
| `cmp_rootline.py`, `cmp_self.py`, `cmp_dumps.py`, `cmp_versions.py`, `cmp_dnopen.py`, `margins_by_F.py`, `mk_subsample.py`, `mk_greedy_ids.py`, `mk_f3_children.py` | small scripts |
| `logs_*.txt` | the logs named in the text |
| `J_dump.txt.xz`, `K_dump.txt.xz` | the dumps of R2 and R4 (root 154). The order of the lines and the running numbers depend on the threads; the sorted N lines without the number have sha256 d89fc499102713d7697dc9b9ac655760b434d72a905ea1a699460b2668164e66 (run J) and ea0d661fc356dcf923a3e35e0a99645fdb1dce2c72666addf730008f6eb13b83 (run K) |
| `runs/` | the logs `shard_26.log` of my engine runs |
| `README.txt` | the format of the dump, the order of the jobs, the paths |

Not in the zip: the dump of root 922 at `penmaxm=10` (87.5 MB; made again by `job_pm10dump.sh` in 25 seconds), the engine sources and binaries, the lists, the published logs.

Paths in the scripts are those of my machine; `README.txt` lists them. Run times on 4 threads: root 154 five to six minutes per run; `dbcheck eval` 20 seconds per dump; `dbcheck comp` seven and a half minutes per run; for root 922: the complete enumeration for the 300 nodes ten and a half minutes, `komega` on the 422,253 kept completions five minutes, the greedy search on all cut nodes five minutes and `komega` on its results two and a half.
