# Rule G13 of the level-5 engine (restricted placements and choice of the branching vector in direct mode): check

Verifier 2, 2026-11-13. Requested by the orchestrator. This check is not a gate for any listed bound; it decides how the engine caveats are worded. Labels: **proven** (I re-derived the argument), **computed (exact)** (integer arithmetic, my own programs unless said otherwise), **code reading**, **estimate** (none used).

## 0. Verdict

| Part | Verdict | Kind |
|---|---|---|
| (1) Statement of G13 and its proof, integer form, list mode | **VERIFIED as a proof.** No gap, no error. | proven (Section 1) |
| (2a) Code of G13 in engine version 4 | **Agrees with the statement.** Read line by line: `penBound` (tables, exact re-check, last block), `PenChild`, `penMinL`, `directSolve`, `kExceeds`, `penThresh`. No error found. | code reading (Section 2) |
| (2b) Engine of run K (version 7.3) against version 4 | The block from `struct PenChild` to the end of `penBound` (115 lines, holds all of G13 except its use) and `kExceeds` with `penThresh` are **byte-identical in versions 4, 5, 6, 6.1, 6.2, 7, 7.2 and 7.3**, and so are the 13 lines of `directSolve` that apply G13. Around them, `directSolve` of 7.3 differs from version 4 in three places, all read. | computed (hashes) and code reading (2.4) |
| (3) Own test | At 136 nodes with 2 or 3 free vectors (260 runs, $\Gamma=\frac{589}2$ or $224$) and 2,600 (node, $\Gamma$, threshold) cases: my own count of the completions above the threshold = the leaves the engine reports with G13 = the leaves it reports without G13. Three deliberately wrong variants of the G13 lines are detected by the same test at every node tried. | computed (exact) (Section 3) |

Inputs I relied on without re-deriving them here:

- the oscillation lower bound handed to direct mode (OscLB of the entry node) is at most $\omega_5(P)$ for every completion $P$ of that node (L6(c) of the solver notes). G13 uses it only through the threshold that G9 and G10 already use in direct mode, so G13 adds no requirement of its own;
- the leaf evaluation (exact $H_5$ and $\omega_5$ of a complete partition). It is exercised in the test of Section 3 against my own evaluator, but I did not read it for this check;
- the binaries the runners used. I read and compiled the source; I cannot check which binary ran.

Not checked: see Section 5.

## 1. The proof (proven; re-derived)

### 1.1 Setting

Labels $(a,b)$, $a\in\{1,\dots,31\}$, $b\in\{0,1\}$, with $\chi_{(a,b)}(x)=+1$ iff $a\cdot x+b=1$ in $\mathbb F_2$, so $\chi_{(a,1)}=-\chi_{(a,0)}$. A partition of labels is pair-free if no block holds both labels of a vector. For a complete partition $P$ and independent uniform keep bits of its blocks,
$$\Phi_5(P)=\mathbb E\max_x\sum_c\pm\chi_c(x)\quad(+\text{ for kept labels}),\qquad 13440\,H_5(P)=3360+\tfrac{1680}{31}\Phi_5(P),\qquad \mathcal K_5=13440H_5-\kappa\,\omega_5,\ \ \kappa=\tfrac{\Gamma-224}{31}\ge0 .$$

A *direct-mode node* is a pair-free partition of the placed labels into $m$ blocks, with $F\le8$ free vectors (both labels unplaced; the engine stops on a half-placed vector). A *completion* is a pair-free partition of all 62 labels whose restriction to the placed labels is the node. In a completion the *placement* of a free vector $a$ is $o=(k_0,k_1)$: $k_0$ is the node block that the block of $(a,0)$ extends, or "new" if that block holds no placed label; $k_1$ the same for $(a,1)$. Pair-freeness gives $k_0\ne k_1$ unless both are new, and then the two new blocks are different. There are $m(m-1)+2m+1=m^2+m+1$ placements, and **every completion has exactly one placement for each free vector**.

Tables of the node, $K=2^m$, $z\in\{0,1\}^m$ the keep pattern of the node blocks: $T_z(x)$ the signed sum over the placed labels, $\mathrm{gap}_z(x)=(\max T_z-T_z(x))/4$, $S=\sum_z\max_xT_z(x)$. For a pair $(z,a)$: $AG_a(z)=H^+(a)=\{x:a\cdot x=1\}$ with orientation $y_a(z)=z$, or $AG_a(z)=$ the complement of $H^+(a)$ with $y_a(z)=\bar z$, or "none".

A *penalty system* is an integer $W\ge1$ and integers $w_a(z)$ with

- (P1) $0\le w_a(z)\le W$;
- (P2) $w_a(z)=0$ where $AG_a(z)$ is "none";
- (P3) $=$(F′): $\sum_{a:\,x\in AG_a(z)}w_a(z)\le W\,\mathrm{gap}_z(x)$ for all $z$, $x$.

$B_a[y]=\sum_{z:\,y_a(z)=y}w_a(z)$, and
$$L_a(k_0,k_1)=4\!\!\sum_{y_{k_0}=1,\,y_{k_1}=0}\!\!B_a[y],\quad L_a(k_0,\text{new})=2\!\sum_{y_{k_0}=1}\!B_a[y],\quad L_a(\text{new},k_1)=2\!\sum_{y_{k_1}=0}\!B_a[y],\quad L_a(\text{new},\text{new})=\sum_yB_a[y].$$

### 1.2 Lemma (the inequality with the exact term of each vector)

**For every penalty system and every completion $P$ with placements $o_a(P)$:**
$$K\,W\,\Phi_5(P)\ \le\ W S+F K W-\sum_{a\ \mathrm{free}}L_a(o_a(P)).$$

*Proof.* Fix $P$ and a keep pattern. The blocks of $P$ that extend node blocks carry the bits $z$ (uniform on $\{0,1\}^m$); the bits of the other ("new") blocks are independent of $z$ and of each other. For a free $a$ the two labels contribute $0$ if both or none are kept, $+2\chi_{(a,0)}$ if only $(a,0)$ is kept (sign $+$: value $+2$ on $H^+(a)$, $-2$ outside), $-2\chi_{(a,0)}$ if only $(a,1)$ is kept (sign $-$). Call $a$ *active* in the last two cases and write $h_a$ for the half on which it gives $+2$. So the signed sum at $x$ is $T_z(x)+\sum_{a\text{ active}}(4\cdot\mathbf 1[x\in h_a]-2)$. By (P3), $T_z(x)=\max T_z-4\,\mathrm{gap}_z(x)\le\max T_z-\frac4W\sum_{a:x\in AG_a(z)}w_a(z)$. Distribute the penalty terms over the vectors:

- active $a$ with $h_a=AG_a(z)$: $\mathbf 1[x\in AG_a(z)]\,(4-\tfrac{4w_a(z)}W)-2\le2-\tfrac{4w_a(z)}W$, because $0\le w_a(z)\le W$ (P1);
- active $a$ otherwise: at most $2$ (the penalty term is subtracted and is $\ge0$);
- inactive $a$: at most $0$.

Hence $\max_x(\text{signed sum})\le\max T_z+\sum_{a\text{ active}}\big(2-\tfrac{4w_a(z)}W\mathbf 1[h_a=AG_a(z)]\big)$. Take expectations; a free vector is active with probability $\frac12$ (its labels are in different blocks):
$$\Phi_5(P)\le\frac SK+F-\frac4W\sum_a\mathbb E\big[w_a(z)\,\mathbf 1[a\text{ active},\,h_a=AG_a(z)]\big].$$
The event in the bracket is: [$(a,0)$ kept, $(a,1)$ not kept, $y_a(z)=z$] or [$(a,0)$ not kept, $(a,1)$ kept, $y_a(z)=\bar z$]. With $y=y_a(z)$ and the placement $o$ of $a$:

- $(k_0,k_1)$: the bits are $z_{k_0},z_{k_1}$, and in both cases the event reads $y_{k_0}=1,\ y_{k_1}=0$; the expectation is $\frac1K\sum_{y_{k_0}=1,y_{k_1}=0}B_a[y]$;
- $(k_0,\text{new})$: the event reads $y_{k_0}=1$ and a fixed value of the independent new bit; expectation $\frac1{2K}\sum_{y_{k_0}=1}B_a[y]$;
- $(\text{new},k_1)$: the event reads $y_{k_1}=0$ and a fixed value of the new bit; expectation $\frac1{2K}\sum_{y_{k_1}=0}B_a[y]$;
- $(\text{new},\text{new})$: two different new blocks, one fixed value of two independent bits; expectation $\frac1{4K}\sum_yB_a[y]$.

In every case the expectation is $L_a(o)/(4K)$ (pairs with $AG$ "none" have $w=0$ by (P2)). Only the joint law of $z$ and the two bits of one vector enters, so new blocks shared between several free vectors do not matter. Multiply by $KW$. $\square$

### 1.3 The two bounds and the prune rule

- **G9:** $KW\Phi_5(P)\le N:=WS+FKW-\sum_a\min_oL_a(o)$ for every completion (replace each term by its minimum).
- **G13, restricted bound:** for every completion that places the free vector $a$ at $o$,
$$KW\Phi_5(P)\ \le\ N-\big(L_a(o)-\min_{o'}L_a(o')\big)$$
(keep the exact term of $a$, replace the others by their minima). This is the remark "restricted placements" after Theorem 1 of `structure/pruning-bounds.md` with $O_a=\{o\}$; in the form above it needs nothing beyond the lemma.
- **Prune rule.** Write $\tau=p/q$, $\Gamma=g/h$, OscLB $=\lambda/(16\cdot2^\mu)$ and $A=31(p-3360q)\,h\,16\cdot2^\mu+(g-224h)\,q\,\lambda$, $\ B=1680\,q\,h\,16\cdot2^\mu>0$. If $KW\Phi_5(P)\le N'$ and $N'B\le A\,KW$, then dividing by $31\,q\,h\,16\cdot2^\mu KW>0$ gives $13440H_5(P)\le\tau+\kappa\,\text{OscLB}$, hence $\mathcal K_5(P)\le\tau$ whenever OscLB $\le\omega_5(P)$.

### 1.4 The rule, and why no completion above the threshold is lost

*What the engine takes.* At a direct-mode node that the penalty bound does not prune, with the final penalty system (after all $R$ rounds), for each free vector $a$ let
$$C_a=\{o:\ (N-(L_a(o)-\min L_a))\,B>A\,KW\}$$
(the placements that the restricted bound does not exclude). The engine branches on the vector $a^*$ with the fewest elements in $C_a$ (the smallest vector among ties) and visits exactly the children $(a^*,o)$, $o\in C_{a^*}$. It drops the other $m^2+m+1-|C_{a^*}|$ placements of $a^*$ without evaluating them. Without this information (option `nog13`, no rounds, or more than `penmaxm` blocks) it visits all $m^2+m+1$ placements of the smallest free vector (rule G10).

**Proposition.** Let OscLB $\le\omega_5(P)$ for every completion $P$ of the node. Then every completion $P$ of the node with $\mathcal K_5(P)>\tau$ is a completion of exactly one visited child.

*Proof.* $P$ places $a^*$ at exactly one placement $o$ (1.1), so it is a completion of the child $(a^*,o)$ and of no other child. If $o\notin C_{a^*}$, the restricted bound and the prune rule give $\mathcal K_5(P)\le\tau$, a contradiction. $\square$

**Corollary (induction on the number of free vectors).** Below a node at which direct mode is entered, every completion with $\mathcal K_5>\tau$ reaches the exact leaf test, and reaches it once. At each node the engine does one of three things, each valid for that node alone: it prunes by G9 (or by L4, which is the lemma with $w=0$), so no completion is above $\tau$; or it branches by G10; or it branches by G13. The only data a node inherits are its labels and OscLB, and OscLB is valid for all completions of the entry node, hence for those of every node below it. Direct mode uses no clamp, no list and no normalisation, so the completions of a node are all pair-free extensions of its labels, whatever was done above it. **This is why the choice of the branching vector is free.**

If $C_a$ is empty for some $a$, the engine visits no child; this is correct, since every completion places $a$ somewhere.

### 1.5 List mode

In list mode the engine records exactly the complete partitions for which the leaf test finds $\mathcal K_5>\tau$ with the exact $H_5$ and $\omega_5$; $\tau$ is the threshold of the run (run K: $\tau=\frac{18739679}{3968}$, one unit of $\frac1{3968}$ below $f'=\frac{585615}{124}$). G13 uses this same $\tau$ (its threshold contains $\tau$, $\Gamma$ and OscLB only; the floor of the $d=4$ list does not enter). By 1.4 a child that G13 discards contains no partition that would be recorded, and G13 itself records nothing and changes no value. So:

- without pattern rules, the set recorded below an entry node is the same with and without G13;
- with pattern rules (run K: `rules=top`), every completion of the entry node with $\mathcal K_5>\tau$ is recorded or lies below a node closed by a rule. Which nodes are closed depends on the branching order, so the two sets need not be equal as sets; each closing is justified for the closed node by the rule itself, which is outside this check.

### 1.6 What the proof needs from the program

(P1), (P2), (P3) for the final system and that the sums $B_a$ are those of $w$: all four are re-checked in exact integers at every use (2.1). The tables $\mathrm{gap}$, $AG$, the orientation and $S$ are computed once per node; I read that code against the definitions (2.1), and the test of Section 3 exercises it. OscLB and $\Gamma\ge224$: inputs.

## 2. The code

Version 4: `solvers/solvers-code-v4.zip` (sha256 `3f824d638e7348af5381f06e966624e7c50d3a73498068bcf890b30cf3f594c2`), `src/d5glue.cpp`, sha256 `374bc5c72ded553f95cae4c7277e83e31de3917e2acc88c998eeb110ffff2a9e`, 929 lines. Engine of run K: version 7.3, `src/d5glue.cpp`, sha256 `2aad0536a689a9eae4a3ab68cce60c4baf7e219c02db5f6dfb60e5e695a1e368`, 1415 lines.

### 2.1 `penBound` in version 4 (lines 362–464): code reading

| Lines | What it does | Compared with |
|---|---|---|
| 365–366 | free vectors (stops on a half-placed vector); returns "not pruned" without branching information if $F>8$, $F=0$, or $m>$ `penmaxm` | 1.1 |
| 370–390 | $T_z$ by a Gray code over half of the patterns, the other half by $T\mapsto-T$; $S$; $\mathrm{gap}$ (stops if a gap is not a multiple of 4); the set of maximisers; $AG$ and the orientation: $H^+(a)$ with $y=z$ if no maximiser lies in $H^+(a)$, the complement with $y=\bar z$ if none lies outside, else none | definitions of 1.1. The sign convention is consistent: line 731 gives $\chi_{(a,0)}=+1$ on $H^+(a)$, bit $k$ of $z$ set means block $k$ kept |
| 403 | early exit with $w=0$ (bound L4), valid without a re-check | 1.3 |
| 405–431 | $R$ rounds of the heuristic; in round $r$ every packed pair gets $+r$, $W=\sum r$; $N$ of the round from the current $B$ (`penMinL`: minimum over the same $m^2+m+1$ placements); leaves the loop early only when pruned | validity does not rest on this part |
| 434–444 | **exact re-check**, executed whenever the node is pruned or branching information is requested: $w\le W$; $w>0$ only where $AG$ is not "none"; (F′) for all $z$, $x$; the sums $B$ equal the sums of $w$ by orientation | (P1)–(P3), $B$ |
| 445–463 | **G13**, only if not pruned: superset sums of $B_a$; table $L_a(k_0,k_1)$ with index $m$ for "new" and $(m,m)$ for two new blocks, $k_0=k_1<m$ excluded; minimum; keeps $o$ iff $(N_{\text{last}}-(L_a(o)-\min L_a))\cdot B>A\,K\,W$; picks the vector with the fewest kept placements, the first (smallest) one among ties | 1.2 (the four formulas), 1.4 |

Points I checked specifically:

- $N_{\text{last}}$ is the $N$ of the last round executed. When the G13 block runs the node was not pruned, so all $R$ rounds ran, and $W$, $B$ and $N_{\text{last}}$ belong to the same final system, which is the one re-checked.
- The first index of a placement is the block of $(a,0)$ and the second that of $(a,1)$, in the table, in `PenChild` and in `directSolve` (line 560 writes them to `LB(a,0)` and `LB(a,1)`); the formula $4\sum_{y_{k_0}=1,y_{k_1}=0}$ is the one for this order.
- The same threshold pair $(A,B)$ is used for the node bound (line 424) and for the restricted bound (line 458); it comes from `penThresh` (line 79), which is the formula of 1.3.
- Integer ranges: $|T|\le62$ and the doubled block sums fit in 8 bits; $\mathrm{gap}\le31$; with $W\le2080$ (enforced) $W\,\mathrm{gap}\le64480$ and a sum of at most 8 weights $\le16640$ fit in the unsigned 16-bit comparison of the re-check; $\sum_yB_a[y]\le KW\le2^{16}\cdot2080$ fits in 32 bits; $N$ and $L$ are 64-bit, the products with $A$, $B$ 128-bit.

### 2.2 `directSolve` in version 4 (lines 534–569): code reading

With no free vector: exact value and leaf test. Otherwise: with more than `penmaxm` blocks the bound L4 (only with G13 on; counted as `directNodesWithoutPenaltyBound`), else `penBound` with the threshold of the inherited OscLB, asking for branching information iff G13 is on. If information came back, the children are exactly the returned placements of the returned vector; else all placements of the smallest free vector. The placement $(m,m)$ becomes blocks $m$ and $m+1$. Each child is searched by the same function with the same OscLB. The counter `dskipped` is a statistic only. This is the rule of 1.4. Direct mode is entered at one place of the hyperplane-mode search, with the OscLB of the state at that node (7.3: line 998).

### 2.3 What the code does that the text does not say (no error)

- The "final penalty system" is the one after all $R$ rounds (`dpen`, default `pen`), not the best round.
- A vector with no surviving placement ends the node (1.4, last line).

### 2.4 Versions (computed: hashes; code reading for the differences)

| Piece | Result |
|---|---|
| `struct PenChild` … `return pruned;` of `penBound` (115 lines) | sha256 `c9ffb7494d4a4f79d3676eb61a921ea7fbdbd461b633556080807f009d2bb8fd` in every version: 4, 5, 6, 6.1, 6.2, 7 (zips in `solvers/`), 7.2 (`lists/v72_pieces_addon.zip`), 7.3 (`lists/v73_addon.zip`). Versions 5, 6 and 6.1 have one and the same `d5glue.cpp`. Versions 2 and 3 do not have the rule |
| `kExceeds` and `penThresh` (10 lines) | sha256 `7feaa70f3df1a2488728c8e12329dec0ccc56ed4f7c412996988e8d2e68de2db` in the same eight versions |
| The 13 lines of `directSolve` that apply G13 (from `PenChild pc;` to the check of the chosen vector; version 4: 545–557, version 7.3: 835–847) | sha256 `adecf7565e9fb6e969b96ae82234636546aed635dd386cac780081ac630a4c0e` in the same eight versions |
| `sweep5blk` (9 lines) | sha256 `00429d7b5cd781a48366e7eb4b93acd2451139e37f6873b3b520bc89a0a203a9` in 4 and in 7.3 |
| The rest of `directSolve` | 7.3 differs from 4 in three places: (a) a wrapper applies the pattern rules (and the `topcount` statistics) at every node and passes every other node unchanged to the old body, now `directNode`; (b) the storing of a leaf above $\tau$ moved into `leafAbove`, which computes $\omega_5$ by a vectorised routine with a sampled scalar cross-check and flushes in list mode; (c) (HP): a child may be handed to another thread as a task with a copy of the labels and the same arguments ($m_2$, free vectors $-1$, depth $+1$, OscLB); the first-level task waits for these tasks in a `taskgroup`. |

I read (a)–(c) only as far as G13 is concerned: the children visited are the same set, with the same arguments. I did not check the pattern rules, the vectorised $\omega_5$ or the task mechanics as such.

### 2.5 Run K

Headers of two shard logs of copy k1 (shard 0, sha256 `fd823b55bfb906a7b376c118853d27ccc04708f36805e7b4c6710ee5148ce448`; shard 19 piece 0/2, `a14ff994ced3fcd093df649935edfd265f717c4029b96a9c08c9a0516f51613b`): `tau=18739679/3968 … gamma=589/2 … pen=32 penquick=1 penmaxm=16 directf=8 … g13=1 dpen=32 … listmode=1 … rules=top`. Both report `directNodesWithoutPenaltyBound=0`, so the L4 branch of 2.2 was not used there; G13 was active (root 0 of shard 0: `dskipped=256,092,405`). I did not look at the other logs for this.

## 3. Own test (computed, exact)

### 3.1 Design

Program `g13_test.py` (mine). Object under test: the engine of run K, version 7.3, compiled by me from the source of 2 (`-O3 -march=native -fopenmp`), in its mode `directtest=<node>`, once with G13 and once with `nog13`.

- **Nodes:** recorded partitions of run K (`exceptions5.txt`, sha256 `44abee9af643d203dc3aca2d004d54f69f2d65e9cffd9936d8f4249c0512a9f2`) with the labels of 2 or 3 vectors removed: vectors (30,31), (24,25), (27,29) or (24,25,26). The 40 partitions are a fixed selection: the 21 lines of the kinds E, F and "none" of my record check, 10 lines with $\omega_5=\frac{25}{16}$, the first 3 lines of the file and 6 lines at the floor ($\mathcal K_5$ from $\frac{585615}{124}$ to $\frac{1173333}{248}$, six values of $\omega_5$).
- **Reference:** my own enumeration of all pair-free completions of the node and my own exact evaluator (integers $\sum_U\max$ and the $\omega_5$ numerator), from which I count the completions with $\mathcal K_5>\tau$ in integer arithmetic.
- **Compared,** at each of the 10 thresholds the engine uses (4 units apart; the first lies less than $\frac1{32}$ below the largest value at the node, the last 36 units lower): my count $=$ the engine's own brute-force count $=$ leaves reported by the bounded search with G13 $=$ leaves reported with `nog13`; also the number of completions. The engine in addition compares its bounded search with its own brute force as sets and stops if they differ.

A wrong discard by G13 of a child that contains a completion above the threshold makes the third number smaller than the first. So the test can fail.

### 3.2 Results

| Log | $\Gamma$ | free vectors | from | nodes | blocks placed | completions enumerated and evaluated by me | (node, threshold) cases | cases with at least one completion above | completions above the threshold, summed over the cases | direct nodes visited, G13 / `nog13` | result |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `g13_f2.log` | $\frac{589}2$ | 2: (30,31), (24,25), (27,29) | the 40 partitions | 120 | 5 to 8 | 342,296 | 1,200 | 1,200 | 85,106 | 108,152 / 1,036,444 | **all agree** |
| `g13_f3_small.log` | $\frac{589}2$ | 3: (24,25,26) | 3 of the 40 (numbers 22, 24, 27; 5 blocks placed) | 3 | 5 | 138,351 | 30 | 30 | 8,912 | 10,869 / 64,209 | **all agree** |
| `g13_f3.log` | $\frac{589}2$ | 3: (24,25,26) | number 1 of the 40 (run stopped after this node, see below) | 1 | 7 | 235,147 | 10 | 10 | 1,134 | 2,167 / 37,194 | **all agree** |
| `g13_g224_40.log` | $224$ | 2: the same three sets | the 40 partitions | 120 | 5 to 8 | 342,296 | 1,200 | 1,200 | 86,700 | 99,220 / 976,532 | **all agree** |
| `g13_f3_g224.log` | $224$ | 3: (24,25,26) | 4 of the 40 (numbers 3, 15, 25, 37) | 4 | 5 to 7 | 499,562 | 40 | 40 | 10,365 | 12,500 / 189,201 | **all agree** |
| `g13_f3_g224_b.log` | $224$ | 3: (24,25,26) | 12 more of the 40 (numbers 5, 7, 9, 11, 17, 20, 22, 24, 27, 29, 34, 39) | 12 | 5 to 8 | 2,046,916 | 120 | 120 | 29,706 | 36,729 / 579,297 | **all agree** |

In every case of every run: my count $=$ the engine's brute-force count $=$ the leaves of the bounded search with G13 $=$ the leaves with `nog13`, and the number of completions agrees with mine. The table counts runs; they concern 136 distinct nodes. G13 visits fewer nodes than `nog13` in the proportion shown in the last but one column, so the rule is exercised (placements are discarded) in these cases.

`g13_f3.log` was to cover four larger nodes with $\Gamma=\frac{589}2$ and 3 free vectors (numbers 1, 13, 18, 32 of the 40; 109,149 to 468,415 completions each). With $\Gamma\ne224$ the engine's direct test computes the exact $\omega_5$ of every completion, which took 37 minutes for the first node. I stopped the run at 01:17 UTC after the first node, to free the machine for the next job; that node agrees at all ten thresholds and is in the table. The other three nodes were not run.

### 3.3 Controls: three wrong variants of the G13 lines

To see that the test reacts, I compiled three variants of the 7.3 source, each differing from it in one line of the G13 block. Variant A subtracts $2(L_a(o)-\min L_a)$ instead of $L_a(o)-\min L_a$ in the line that keeps or discards a placement (discards too much). Variant B uses $L_a(k_1,k_0)$ in place of $L_a(k_0,k_1)$ in that line (the two labels exchanged). Variant C changes one of the four formulas of the table: $L_a(\text{new},k_1)=2\sum_{y_{k_1}=1}B_a[y]$ instead of $2\sum_{y_{k_1}=0}B_a[y]$. Nodes: the first 6 partitions (18 nodes), $\Gamma=\frac{589}2$.

- Variant A (`g13_mutA.log`): **18 of 18 nodes DIFFERENT**: at each of them the bounded search with the variant reports fewer leaves than my count at some threshold (the engine's own comparison stops the run there); with `nog13` the same binary agrees with my count at the thresholds reached.
- Variant B (`g13_mutB.log`): **18 of 18 nodes DIFFERENT**: at each of them the bounded search with the variant reports fewer leaves than my count at some threshold (the engine's own comparison stops the run there); with `nog13` the same binary agrees with my count at the thresholds reached.
- Variant C (`g13_mutC.log`): **18 of 18 nodes DIFFERENT**: at each of them the bounded search with the variant reports fewer leaves than my count at some threshold (the engine's own comparison stops the run there); with `nog13` the same binary agrees with my count at the thresholds reached.

### 3.4 What the test can and cannot show

It shows that at these nodes and thresholds the G13 code of version 7.3 loses no completion above the threshold (and, by the engine's own check, reports none twice), measured against an enumeration and an evaluator that share nothing with the engine. It cannot show more than that:

- the nodes have 2 or 3 free vectors; the real runs enter direct mode with 8, and nodes with 4 to 8 free vectors are not reached by this test (the same function is used, with larger tables);
- 10 thresholds per node, chosen by the engine relative to the largest value at the node; $\Gamma=\frac{589}2$ and $\Gamma=224$ only;
- the OscLB is the one the direct test computes at the node, not the one inherited in a real run; a wrong OscLB in a real run would not be seen here;
- nodes derived from recorded partitions of run K, not random nodes;
- the direct test does not use list mode, the pattern rules or (HP);
- counts are compared, not sets (the engine's own set comparison covers its bounded search against its own brute force).

## 4. Comparison with the structure agent's check

`structure/verification-solvers.md` (sha256 `6452b4dfe8312e795876198230f746a78537b7abdb19668601511ebf90245f36`), Section 6, gives the same argument for G13 in 6.1 (restricted bound, one placement per completion, free choice) and reads the same functions in 6.2. Its test 5 compares the engine's leaf sets with and without G13 in unguided runs from pair roots of level 4788 (53,084 and 17,885 leaves): that is engine against engine, but at real entry nodes with 8 free vectors. My test is the other way round: an independent reference, but small nodes. The two do not overlap and I did not re-run theirs.

## 5. Not checked

- The fictitious-play heuristic as such (the proof and the re-check make it irrelevant for validity).
- That OscLB of an entry node is a lower bound of $\omega_5$ on its completions (L6(c)); the hyperplane-mode part of the engine; rules G1–G8, G12, G14; the pattern rules; the leaf evaluation by reading; the (HP) task mechanics.
- Engine versions other than 4 and 7.3 beyond the three hashes of 2.4 (the rest of their `directSolve` was not read).
- The binaries used by the runners, and the logs of run K other than the two headers of 2.5.
- Nodes with more than 3 free vectors by a test of my own.

## 6. Files

Read (sha256): `solvers/README.md` `412e642e3ae14bd75a7ec4764f85e2662c936969962cfe1ec08d8aadde935462` (G9 lines 86–94, G10 95, G11 97, G13 101–109); `structure/pruning-bounds.md` `86b070bce838dc1c98e204132c11a4deedfdc01a6c9928c34cdc8a5d2ba4c724` (Theorem 1 and the remark "Restricted placements"); `structure/verification-solvers.md` `6452b4dfe8312e795876198230f746a78537b7abdb19668601511ebf90245f36` (Section 6); `solvers/solvers-code-v4.zip` `3f824d638e7348af5381f06e966624e7c50d3a73498068bcf890b30cf3f594c2`; the 7.3 source as in 2; `solvers/solvers-code-v5.zip`, `-v6.zip`, `-v6.1.zip`, `-v6.2.zip`, `-v7.zip`, `lists/v72_pieces_addon.zip`, `lists/v73_addon.zip` (only for the hashes of 2.4; the hashes of the zips are in `version_hashes.log`).

Mine, in `verification2/g13-check-logs.zip`: `g13_test.py`, the logs of Section 3, `version_hashes.py` with its output, the function diff of version 4 against 7.3, the three one-line variants as diffs, `SHA256SUMS`.
