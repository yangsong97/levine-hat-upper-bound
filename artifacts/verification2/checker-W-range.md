# Verifier 2: the range of $W$ in the tree checkers (`treechk6`, `treechk`), and what ties `treechk6` to `treecheck2p` on the 1,306 streams

Verifier 2, 18 November 2026, 21:55 UTC. Version 1. Answer to the orchestrator's points (a) to (e) after the finding that the designs agent's `treecheck2p` accepts a crafted stream with a false bound (row 46, caveat (xi)).

Labels: **proven** (argument written here), **computed** (my programs, integers only), **by reading** (of my own source), **re-run** (a program of another agent run as an object under test), **not checked**.

Read or used, with sha256:

- `treechk6.cpp` 10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c (328 lines; in `verification2/ladder-check-packet.zip` 7f57948ae8a30c12b031233afeadfffce6a61757e54e75255e1f25447fe6e0d9; built with `g++ -O2 -fopenmp`; binary on my machine and on all 24 fleet machines 730e944c27073b95a97f245ce8f70c965ab3ddeb4c2ada9685aadd1459e87085). Line numbers below are those of this file.
- `treechk.cpp`, my first checker, cb988f3ec52b71c882a93ec9a873058bb3d0d0e54217e2035e6d7807235ba709 (144 lines; in `verification2/structure-theorem-check-code.zip` d1fe0a88cf2eea11df7e2f9182f342e8f0fbafbf192d48b88293dc59e24b1e1a and `verification2/level6-run-check-code.zip` 2cc7c2ae40fc1a8c6f8d72f7e92f253834fde2b9be2a537fd7946c1c6e61e53e).
- `designs/tests/ladder-runner-packet.zip` 5172413c21dde53d5b7237738092699470f7beaf41db1e16d87c04b51207381c, as data: `run_root.sh` e0f20fd6530d397b82209cec3e783f8a68bedc27231291dc6817181f7af9eb9a, `run_part.py` 72090fc004843fe63daf4a7b588a47b7996ea874a9cb40a9605c5df70d356e46, `ladder.tsv` 757315ac9f852e1b39e55205dfb10de7bf4ed6a20dc5629f6651b47a0a9d7ddd. `src/treecheck2p.cpp` (10ae98b7628c5110973eeb10ea1438b91d6a4f9a22067d70cc6adf1015a5c2d6) and `src/nclose.cpp` were built and run as objects under test, **not read**; the binaries built here are 6e6d83a6a580f1d622504748dee7943bcc9c0b49f6b04dfadcaf37168b0d8baa (`treecheck2p`, the hash of the orchestrator's build and of the header of all 24 part files) and 0db3b2de68bcf3adf5e765ad7205d722c4c7ad290ca9d8481de9d6699562137f (`nclose`, also the hash in all 24 part files).
- The 24 files `designs/tests/ladder-results/ladder_part_P.txt` and the 24 files `ladder_part_P_checker2.zip`: the 48 hashes are in Section 8.
- `verification2/ladder-trees-check-logs.zip` dab6b2072b2234b33841a470e80a1fe37be793abe215f72dc7fc9374baebfc3a (the 1,306 records of my own computation of 12 November).
- `reductions/typeB-split-tree-4725.zip` c42e8df3c1e776dd4e0d69850f8ecc20b50b96ade0b450cb5b5cbd39d343a659, `reductions/twisted-nodes-4725.zip` d50b13bb683cbeb3bd3ed5788974ea1308a74795ff120a7fe43b35ce784a5e64.

Programs and logs of this note: `verification2/checker-W-range.zip` (Section 8).

## 0. Verdicts

- **(a) `treechk6`, limits: by reading and by test.** An entry with weights is used only if it has at most 16 blocks, $1\le W\le 2\cdot10^9$, and every weight is a digit string of at most 18 digits with value at most $2\cdot10^9$ and at most $W$. **An entry beyond a limit is skipped, not fatal**: it is counted in the field "invalid" of the first output line and closes nothing; the tree is accepted only if the root is closed without it. 63 runs on crafted streams, every outcome as predicted (Section 1, `limtests.log`). **The stream of the structure agent is refused** at 4300, 4240, 4239 and 100000: exit status 1, `root closed: NO`, `with W 1 (invalid 1, …`, `STATEMENT: none`. The control ($W=1$, no weights) gives 5040 exactly. **Re-run:** `treecheck2p` accepts the same stream at 4300 and at 4240 with "largest leaf bound 4240/1" and refuses it at 4239, as the orchestrator reported.
- **(b) Proposition W: proven**, given the rule theorems and given that the binary executes the source. Inside the limits every 64-bit quantity is at most $378\cdot2^{16}\cdot2\cdot10^9<4.96\cdot10^{16}<2^{63}\approx9.22\cdot10^{18}$, and the two 128-bit products of the final comparison are below $2^{127}$ by a factor 3.49 (Section 2).
- **(c) The tie.** Equality of byte count and sha256 between what `treechk6` read and the `sha256sum` branch of the same `tee`: **1,306 of 1,306, computed by me today** from the 24 part files and the 24 zips; before that it was established by the designs agent's scripts on the runners. That `treecheck2p` read these same bytes is **not established by a hash**: it rests on `tee`, on the exit statuses, and on five numbers per root that are equal in both checkers at all 1,306 roots. **New today (computed):** for every one of the 1,306 roots `treechk6` has accepted, **on my machine**, a stream with the byte count and sha256 of the fleet's line (1,156 on 12 November, the other 150 today). So the `treechk6` side of row 46 does not rest on any file written on a runner.
- **(d) No record of mine holds the largest $W$ or weight.** The argument from acceptance is correct for the entries that `treechk6` reads as certificates (11,439,961, none invalid, in my records of both runs), but **as an argument about what another parser reads it is not complete**: three properties of the streams are needed that my records do not show (Section 4). They are being settled by count: a scan of all 1,306 streams, produced again on my machine with the fleet's commands, is running (about three hours). Result: `verification2/checker-W-range-scan.md`, to follow.
- **(e) `treechk.cpp`: no upper limit on $W$, and it can accept a false statement** (computed, test T1: a class (ii) root "closed" at 3361 while a completion has $13440H_6=\frac{13600}{3}$). Exact whenever $378\cdot2^k\cdot W<2^{63}$. The stored streams it read for the chain (R3 class (ii) tree, the 128 files of R4) have $W\le528$ and at most 10 blocks: $378\cdot2^{10}\cdot528\approx2.0\cdot10^8$. Both were checked again today with `treechk6`: same numbers, no invalid entry.
- A correction to my report `S0-hypothesis-check.md` (an attribution, no verdict changes): Section 6.

## 1. (a) `treechk6`: the limits, and what happens beyond each

**What the program prints and returns** (lines 297 to 328):

| exit status | meaning | output |
|---|---|---|
| 0 | root closed and tree not rejected | the result lines, ending with `STATEMENT (n_E = 0): every pair-free completion P of the root has 13440 H_6(P) <= P/Q` (or the form with $n_E>0$) |
| 1 | root not closed | the result lines with `root closed: NO` and `STATEMENT: none (root not closed or tree rejected)` |
| 3 | root closed, but a RULEP line anywhere in the stream is invalid or does not close its leaf | `tree rejected … : YES` and `STATEMENT: none …` |
| 2 | format error in the stream, or bad arguments (threshold not positive, root string not 126 characters, file not found) | one message on standard error; **no result line** |

My driver `ladder_check.py` accepts only exit status 0 together with `root closed: YES`, the line "tree rejected … NO", the statement line, and a byte count of `treechk6` equal to the bytes it passed on.

**Limits on an entry with weights** (rule (D)). "Invalid" means: the entry is counted in `with W n (invalid i, …)` of the first output line and is not used; the node can still be closed by another entry or another rule.

| quantity | limit | where | beyond the limit | tests |
|---|---|---|---|---|
| number of blocks $k$ of the node | $k\le16$ | line 75 | invalid | L8a (16 blocks, $W=2\cdot10^9$: accepted with the exact bound $\frac{120055}{24}$), L8b (17 blocks) |
| $W$ | $1\le W\le2{,}000{,}000{,}000$ | line 75; read at line 188 into a signed 64-bit integer by stream extraction, which fails for values $\ge2^{63}$ and for non-numbers (then: invalid) | invalid | L1a ($2\cdot10^9$: valid), L1b ($2\cdot10^9+1$), L1c ($2^{58}$), L1d ($2^{63}-1$), L1e ($2^{63}$), L1f ($2^{64}+528$, which a wrapping parser would read as 528), L1g (30 digits), L1h (0), L1i (negative), L1j, L1k (no number) |
| a weight $w$ | digits only, at most 18 digits (line 107), $w\le2\cdot10^9$ (line 171), $0\le w\le W$ (line 84, (C1)) | | invalid | L2b ($W+1$), L2c, L2d ($2^{58}$), L2e (19 digits), L2f (negative), L2g, L2h, L2i |
| keep pattern $z$ of a weight | digits only, at most 18 digits, $z\le70000$ (line 171), $z<2^k$ (line 82) | | invalid | L3a, L3b, L3c |
| direction $a$ of a weight line | digits only, at most 18 digits, $a\le1000$ (line 171), $1\le a\le63$ and both labels of $a$ unplaced (line 82) | | invalid | L4a to L4d |
| a triple (direction, sign, pattern) | at most once per entry | line 83 | invalid | L5 |
| sign | `+` or `-` | line 169 | invalid | L6 |
| the node | no direction with exactly one label placed | line 76 | invalid | L7 |
| the inequalities (C2) | all $64\cdot2^k$ of them | lines 90 to 92 | invalid | L2a |

**Skipped, not rejected (tests L9a to L9c).** A stream with two entries for the same node, one with $W=2^{58}$ and one unchanged, is accepted in either order with "with W 2 (invalid 1": the entry beyond the limit is skipped and the good one is used. The entry with $W=2^{58}$ alone: exit 1, root not closed. So "the tree has an entry above $2\cdot10^9$" does not by itself reject a tree; what a record shows is the count of invalid entries.

**Thresholds.** $P$, $Q$ are read with `atoll`; $P\le0$ or $Q\le0$: exit 2, nothing printed (L11f to L11h). Comparisons are in 128-bit integers: the leaf with bound $\frac{415675}{88}$ is accepted at $\frac{415675\cdot10^{12}}{88\cdot10^{12}}$ and refused at $\frac{415675\cdot10^{12}-1}{88\cdot10^{12}}$; accepted at $P=2^{63}-1$, $Q=1$; refused at $\frac{4725}{2^{62}}$ (L11a to L11e). Arguments $\ge2^{63}$ are outside what I state (the behaviour of `atoll` is then not defined by the language). The thresholds of row 46 are $\frac{98410111}{20832}$, $\frac{32802409}{6944}$, $\frac{264553}{56}$, $\frac{98417321}{20832}$, $\frac{787352267}{166656}$.

**Format errors, exit 2** (L10a to L10f): an unknown line type, a carriage return, a line `w` without content, a line before the first NODE line, two BRANCH lines in one entry, an entry without a blk line. By reading only: two of BRANCH / RULER / RULEP / SYM of different kinds in one entry, a blk string that is not 126 characters.

**Three tolerances of the parser**, harmless for the soundness of `treechk6` (it certifies the certificate as it reads it) but relevant when another parser reads the same bytes:

1. Text after the number on a W line is not looked at: `W 528 abc` and `W 528abc` are read as 528 (L1l, L1m).
2. If an entry has several W lines, the last one counts (L1n: `W 2^58` then `W 528` is valid; L1o: the other order is invalid).
3. In an entry with a BRANCH or SYM line, the W line and the weights are not read at all; the entry is used for rule (F) or (S) only (L9d). The same for an entry with RULER or RULEP. Such an entry is not counted in "with W".

Weight lines have no such tolerance: every deviation from `w <digits> <+ or -> <digits>:<digits> …` makes the entry invalid. Lines `sumPstar` and `N` are read only for the two counts "stated N / sumPstar differs from mine"; lines `blocks` and `bound_approx` are ignored.

**The stream of the structure agent** (written here from the description: `NODE 1`, blk = 126 dots, `W 288230376151711744`, and for $a=1,\dots,47$ the lines `w a + 0:288230376151711744`, `w a - 0:288230376151711744`; 2,773 bytes, sha256 of my file bfa24c6cecb9f9493eaefeeba0103e81737d4af602a5ed3fdd2bb0c9aadbbece):

| program | threshold | result |
|---|---|---|
| `treechk6` | 4300, 4240, 4239, 100000 | exit 1; `root closed: NO`; `with W 1 (invalid 1`; `STATEMENT: none` (S1 to S4) |
| `treechk6`, control $W=1$, no weights | 5040 / 5039 | closed with bound $\frac{5040}{1}$ / not closed (S5, S6) |
| `treechk` (my first checker) | 4300 | exit 1, root not closed (the weights exceed its limit $2\cdot10^9$); control: 5040 (S7, S8) |
| `treecheck2p` (**re-run**, binary 6e6d83a6…) | 4300, 4240 | exit 0, `RESULT: ALL FILES VALID`, largest leaf bound 4240/1 (S9, S10) |
| `treecheck2p` | 4239 | exit 2, `RESULT: NOT ALL VALID` (S11) |
| `treecheck2p`, control | 5040 / 5039 | valid with 5040/1 / not valid (S12, S13) |

In exact arithmetic this "certificate" is none: at the root with no label placed there is one keep pattern, $P^*=P(x)=0$, and (C2) reads $\sum_a w\le0$. The true bound of the zero certificate is 5040.

Earlier tests of the same limits, still valid (`wtests.log`): a real leaf with $W$ and all weights multiplied by 3,787,878 ($W=1{,}999{,}999{,}584$) gives the same bound $\frac{415675}{88}$; multiplied by 3,787,879 it is invalid.

The same three limits (`W>2000000000LL`, `k>16`, `v>2000000000LL`) are in `treechk2`, `treechk3`, `treechk4`, `treechk5` and `treechk6` in all my published zips (computed by search); they are absent only in `treechk.cpp` (Section 5).

## 2. (b) Proposition W

**Proposition W.** Let $R$ be a string of 126 characters, $P$, $Q$ integers with $1\le P,Q<2^{63}$, and $S$ any sequence of bytes. If `treechk6 R P Q`, reading $S$, ends with exit status 0, then it has printed a STATEMENT line with $P/Q$, and the statement is true: for $n_E=0$, every pair-free completion $\mathcal P$ of the node $R$ has $13440\,H_6(\mathcal P)\le P/Q$; for $n_E>0$, every pair-free completion with $13440\,H_6(\mathcal P)>P/Q$ is 2-blind with a top for a plane of level 6.

*Given* (not proved here): (G1) the rules as theorems: rule (D) (Theorem 5 of `reductions/d6-light.md`, Section 4a.2: a node without a half-placed direction, weights with (C1), (C2), bound $3360+\frac{80N}{3\cdot2^kW}$ for every pair-free completion), rule (F) (the $k^2+k+1$ pair-free placements of the two labels of a free direction cover all pair-free completions), rule (R) (Theorem R), rule (P) (Proposition P-leaf of `reductions/rule-P-record.md`), rule (S) (invariance under $G_6$); my checks of these are in the reports named in `S0-hypothesis-check.md`, Section 8. In the 1,306 trees of row 46 only (D), (F), (P) occur. (G2) The binary executes the source as the C++ language defines it, with 32-bit `int`, 64-bit `long long` and 128-bit `__int128`. Compiler, OpenMP run-time and hardware are **not checked**.

*Proof.* **1. Exit 0 means: statement printed, root closed, tree not rejected** (lines 324 to 328). The closure is evaluated for the node $R$ of the command line (line 306), in the form "blocks renamed in the order of their first label"; this string determines the node, and the table of the stream is searched by it. The first NODE of the stream plays no role.

**2. A node gets a closed status in five ways only** (function `closeNode`, lines 245 to 280): (D) the table has for its string a valid certificate entry with bound $\le P/Q$; (R), (P) the same with a RULER or RULEP record that passed `checkR` or `checkP` and the threshold comparison; (F) a BRANCH direction $a$ with both labels unplaced in the node, and all $k^2+k+1$ children, generated by the program (lines 273 to 276: label $(a,0)$ in an old block $i$ or a new one, $(a,1)$ in an old block $j\ne i$ or a new one; the count is checked at line 277), have a closed status; (S) the image under a map that the program verified to be a bijection of the labels of the form $(a,b)\mapsto(La,b+u\cdot a+s)$ has a closed status. A node that is met again while its own closure is being evaluated counts as not closed. So closed statuses are assigned one after another, each from nodes closed before, and by induction on the order of assignment every node with a closed status satisfies the statement of its form (with the exempt alternative as soon as an exempt leaf was reached anywhere in the walk; then the weaker statement is printed for the root). This is rules (D), (F), (R), (P), (S) of (G1) and nothing else.

**3. Rule (D): what `checkCert` (lines 74 to 103) establishes, and the size of every intermediate.** Let the entry have $k\le16$ blocks, $K=2^k\le65536$, $1\le W\le2\cdot10^9$ (line 75; else invalid), $F$ the directions with both labels unplaced, $|F|\le63$ (a direction with one label placed: invalid, line 76).

| quantity (line) | type | bound | value of the bound at $k=16$, $W=2\cdot10^9$ |
|---|---|---|---|
| a parsed number: $a$, $z$, $w$ (107) | 64-bit | at most 18 digits, $<10^{18}$ | $<2^{59.8}$ |
| stored $a$, $z$, $w$ (171) | `int` | $a\le1000$, $z\le70000$, $w\le2\cdot10^9<2^{31}$ | exact conversion |
| block function `bf[blk][x]`, $P_z(x)$, $P^*_z$ (79, 88, 89) | `int` | absolute value $\le126$ | |
| `sumP` $=\sum_zP^*_z$ (89) | 64-bit | $0\le\cdot\le126K$ | 8,257,536 |
| `g2` $=P^*_z-P_z(x)$ (90) | `int` | $0\le\cdot\le252$, even (else invalid) | |
| weight `w[ix]` (84) | 64-bit | $0\le w\le W$ (else invalid) | $2\cdot10^9$ |
| `tot` $=\sum_{a\in F}w(a,s_a(x),z)$ (91) | 64-bit | $\le63W$ | $1.26\cdot10^{11}$ |
| `e.W*(g2/2)` (92) | 64-bit | $\le126W$ | $2.52\cdot10^{11}$ |
| `tp`, `tm`, `Sp[i]`, `Sm[i]`, `A[..]`, `B[..]` (95 to 100) | 64-bit | $\le KW$; `tm-Sm[i]`, `tp-Sp[i]` $\ge0$ | $1.31\cdot10^{14}$ |
| `tp+tm`, `2*(Sp[i]+(tm-Sm[i]))`, `2*(Sm[i]+(tp-Sp[i]))` (96, 98) | 64-bit | $\le4KW$ | $5.24\cdot10^{14}$ |
| `4*(A+B)` (101) | 64-bit | $\le8KW$ | $1.05\cdot10^{15}$ |
| `best` $=L_a$, `totmin` $=\sum_aL_a$ (96 to 102) | 64-bit | $0\le L_a\le2KW$, `totmin` $\le126KW$ | $1.65\cdot10^{16}$ |
| `2*e.W*sumP` (103) | 64-bit | $\le252KW$ | $3.30\cdot10^{16}$ |
| `(ll)nF*K*e.W` (103) | 64-bit | $\le63KW$ | $8.26\cdot10^{15}$ |
| `R.N` and its partial sums (103) | 64-bit | $-126KW\le N\le315KW$ | $4.13\cdot10^{16}$ |
| `den` $=3KW$ (210) | 128-bit | | $3.93\cdot10^{14}$ |
| `num` $=3360\,$`den`$\,+80N$ (210) | 128-bit | absolute value $\le40320KW$ | $5.28\cdot10^{18}$ |
| `num*TQ`, `TP*den` (211) | 128-bit | $<5.28\cdot10^{18}\cdot2^{63}$ and $<2^{63}\cdot3.93\cdot10^{14}$ | $4.87\cdot10^{37}$ and $3.63\cdot10^{33}$, against $2^{127}\approx1.70\cdot10^{38}$ |

Every 64-bit quantity is therefore at most $378\cdot2^{16}\cdot2\cdot10^9=49{,}545{,}216{,}000{,}000{,}000<2^{63}$ in absolute value (a factor 186 below), the `int` quantities are the stored $a$, $z$, $w$ and sums of absolute value at most 252, and both 128-bit products are below $2^{127}$ (the larger by a factor 3.49). No operation wraps. Hence: the stored $w$ are the numbers written in the stream; line 84 is (C1); lines 90 to 92 are (C2) at all $64K$ pairs $(z,x)$ ($g2$ is even, so `g2/2` is exact); lines 94 to 102 compute $L_a=\min$ over the $k^2+k+1$ pair-free placements, in units of four copies of each keep pattern: both labels in new blocks `tp+tm`; one label in the old block $i$ and the other new `2*(…)`; the two labels in old blocks $i\ne j$ `4*(A[i][j]+B[i][j])`; and line 103 is $N=2W\sum_zP^*_z+|F|2^kW-\sum_aL_a$. Line 211 is the comparison $3360+\frac{80N}{3KW}\le\frac PQ$ multiplied out with the positive denominators $3KW$ and $Q$. An entry that passes is a certificate of rule (D) with bound $\le P/Q$.

Index arithmetic: `((size_t)fidx[a]*2+s)*K+z` $<63\cdot2\cdot65536$; `1<<k` is evaluated only after $k\le16$ (lines 75, 210, 263).

**4. Rules (R) and (P).** All quantities of `checkR` and `checkP` are sums of at most 126 terms $\pm1$ over at most 64 points and six patterns (`int`, absolute values below $10^4$); `num` is $10335+20S+80c$ or $14175-20K$; the comparisons with $3P$ are 128-bit (lines 198, 199, 206). Nothing can wrap.

**5. Parallel reading.** Entries are processed in parallel by `process` (line 219), which reads the entry text and the two thresholds and writes one result object per entry; the table is filled afterwards in one thread (lines 220 to 229). There is no shared state that is written in parallel. $\square$

*What Proposition W does not say.* Nothing about a stream that is refused. Nothing if the process is killed or crashes (a stream with a very long chain of SYM entries could exhaust the stack; a crash is not exit status 0). And it is a statement about the program text: the formulas of step 3 were also tested against another program on every certificate of row 46: the generator writes its own $N$ and $\sum_zP^*_z$ into each entry, and in my records of both runs "leaves whose stated N differs from mine: 0; whose stated sumPstar differs: 0" at all 11,439,961 leaves (computed, `record_totals.log`).

## 3. (c) What ties the two checkers' readings of the 1,306 streams

**The pipe of one root in the fleet build** (`run_root.sh`, read as data): generator $\to$ `pipebuf.py` $\to$ `tee -p f1 f2 f3` $\to$ standard output $\to$ `treecheck2p`; `f1` $\to$ `sha256sum`; `f2` $\to$ `wc -c`; `f3` $\to$ `pipebuf.py` $\to$ my driver `ladder_check.py` $\to$ `treechk6`. My driver hashes and counts exactly the bytes it writes to the standard input of `treechk6`; `treechk6` counts the bytes it reads; the driver accepts only if the two counts are equal.

**Who established equality of byte count and sha256 between the reading of `treechk6` and the `sha256sum` branch, and from which files:**

1. On each runner, the designs agent's `run_part.py`: it writes "second checker ACCEPTED" only if the line of my driver contains the byte count and the sha256 of the `wc` and `sha256sum` branches. I read this in the script; I did not test the script.
2. The designs agent's `collect_results.py`: not examined by me.
3. My report of 12 November (`ladder-trees-check.md`, Section 4) read my 1,306 records only. The lines of the first checker were not read; that is the "not checked" of its Section 6.
4. **Today, by me, root by root** (computed; `fleet_rootwise.py`, `tie_check.py`), from the 24 files `ladder_part_P.txt` and the 24 files `ladder_part_P_checker2.zip` (hashes in Section 8) and my `roots1306.txt` (be41b1c161be2b35f0f06ce2579d5bb04768cb0d389185acbc7a0c708d250bce). For **1,306 of 1,306 roots**, each found exactly once:
   - byte count and sha256 of the ROOT line (the `wc` / `sha256sum` branches) = byte count and sha256 in the record of my driver; bytes counted by `treechk6` = bytes hashed by the driver;
   - the same byte count and sha256 are those of `ladder.tsv` of the packet (the sizing run);
   - threshold of the ROOT line = threshold of my roots file = threshold in my record;
   - the five numbers that the ROOT line takes from the output of `treecheck2p` equal those of `treechk6` in my record: inner nodes, leaves closed by a certificate, largest leaf bound (as a fraction), leaves closed by rule (P) with verdict B, exempt leaves. Totals on both sides: 217,660 inner nodes, 11,439,961 certificate leaves, 212,122,343,009 bytes;
   - the ROOT line says VALID, EQUAL, ACCEPTED; my record says ACCEPTED with exit status 0, no invalid entry, the right hashes of checker source and roots file; the CHECKER2 line is the line of my record.
   - The headers of all 24 part files name one `treecheck2p` binary (6e6d83a6…, the hash of my build today), one `nclose` binary, one `treechk6` binary.

**What this leaves open about the lines of the first checker:**

- (i) **No byte count and no hash from inside `treecheck2p`.** Its output has a count of entries, which the ROOT line does not carry. That it read the bytes that `sha256sum` hashed rests on three things: GNU `tee` writes the same bytes to all its outputs; all six processes of the pipe ended with exit status 0 (required by `run_part.py`); and `treecheck2p` reads its input to the end. The third is a property of its source, which I have not read (the structure agent's reading can settle it). Evidence, not proof: the five numbers above agree with `treechk6` at every root, including the largest leaf bound as an exact fraction.
- (ii) **The lines are text written on runners' machines.** The files show that they are complete and consistent; they cannot show that a runner's binaries were those of the packet. The same holds for the records of my driver in the 24 zips.
- (iii) Whether a verdict of `treecheck2p` is right is the question of its own exactness (caveat (xi) of row 46).

**New today, which makes my side independent of (ii)** (computed; `fleet150_run.py`, `tie_check.log`). On 12 November my own computation used my root lines, and for 150 children of kind-D nodes the generator then writes another stream than in the fleet (the blocks of the list line are numbered differently; `ladder-trees-check.md`, Section 4). Today I produced these 150 streams on my machine with the fleet's commands (`ladder.tsv`: list, line, threshold, options) and gave them to my driver: **150 of 150 have the byte count and sha256 of the fleet's ROOT line and are ACCEPTED** by `treechk6` with $n_E=0$, no invalid entry (1,405,843,314 bytes, 7,087 inner nodes, 243,091 leaves). With the 1,156 roots of 12 November whose stream is the fleet's: **for all 1,306 roots, `treechk6` has accepted on my machine a stream with the byte count and sha256 of the fleet's ROOT line**, at the threshold of `ladder.tsv`, with one binary, one source and one roots file.

For `treecheck2p` there is nothing comparable on my machine: apart from the five runs of Section 1 and one sample root (DT_6_0: valid, with the numbers of `treechk6`) I did not run it. If wanted, it can be put behind the generator on my machine for all 1,306 streams (a re-run of the author's program, about four hours, no fleet).

## 4. (d) The largest $W$ and weight in the 1,306 streams

**No record holds them.** My records hold the output of `treechk6`, which prints counts and the largest leaf bound, not $W$. The streams were never stored.

**What the records do give** (computed, `record_totals.log`; the same numbers in the 1,306 records of my own computation and in the 1,306 records of my driver in the fleet build): 11,658,304 NODE entries, all with different block strings, every one used by the walk; of these 217,660 with BRANCH, 683 with RULEP, 11,439,961 with W and no other rule; **invalid 0, valid but above the threshold 0**; largest number of blocks at a leaf 13. In every record the entries with BRANCH, with RULEP and with W add up to the NODE entries.

**The argument, and whether it is complete.**

- The premise "`treechk6` rejects every tree that has an entry above $2\cdot10^9$" is not what the program does: it skips such an entry (Section 1). The argument has to use the count "invalid 0" of each record. With it: **in every one of the 11,439,961 entries that `treechk6` read as a certificate, $1\le W\le2\cdot10^9$, every weight is at most $W$, and the node has at most 16 blocks** (in fact at most 13). This part is complete (given Section 1).
- To conclude that `treecheck2p` was inside its exact range, one needs in addition that **it read the same $W$ and weights from the same entries**. `treechk6` cannot guarantee this for a stream in which (1) an entry with a BRANCH or RULEP line also has a W line or weights, (2) an entry has two W lines, or (3) a W line has characters after the number (the three tolerances of Section 1). My records exclude none of the three. In the streams I have looked at, none occurs (the generator writes one W line per certificate entry and none in a BRANCH entry), but that is a sample.
- One also needs the range of `treecheck2p` itself. By the structure agent's reading ($126\cdot2^k\cdot W<2^{63}$, $k\le20$; **not checked by me**) and with $W\le2\cdot10^9$, $k\le16$: $126\cdot2^{16}\cdot2\cdot10^9\approx1.65\cdot10^{16}<2^{63}$.

So: **the argument is complete if the streams have none of (1), (2), (3), and that is a property of the bytes which is being counted now.** `scan_run.py` produces each of the 1,306 streams again on my machine with the fleet's command, hashes it, and passes it to my scanner `wmax` (new, 47 lines, reads numbers only): largest $W$, largest weight, largest $126\cdot2^k\cdot W$ over the entries, number of W lines and weight lines that are not of the strict form, entries with two W lines, entries with W or weights and another rule, weights above the $W$ of their entry. A stream counts only if its byte count and sha256 are those of the fleet's ROOT line. At the time of writing 6 streams are done (6 of 6 equal to the fleet's; largest $W$ so far 8256; W lines or weight lines off the strict form, entries with two W lines, entries with W and another rule: 0); the largest streams are read first. The result will be `verification2/checker-W-range-scan.md`; this note will not be changed.

## 5. (e) `treechk.cpp`, the first checker

**By reading.** Line 26: `k>16||e.W<1||e.bad`: no upper limit on $W$. $W$ is read at line 120 into a signed 64-bit integer without a check of the reading. Weights are limited to absolute value $2\cdot10^9$ at line 122 and to $0\le w\le W$ at line 40; $k\le16$. The 64-bit quantities that contain $W$ are `e.W*(g2/2)` (line 51) and `2*e.W*sumP + nF*K*e.W - totmin` (line 71); the final comparison (lines 88, 89) is 128-bit.

**Exact range (proven as in Section 2, step 3):** all 64-bit quantities are at most $378\cdot2^k\cdot W$ in absolute value, so the checker is exact whenever $378\cdot2^k\cdot W<2^{63}$: for $k\le16$ whenever $W\le372{,}321{,}397{,}765$; for $k\le10$ whenever $W\le2.38\cdot10^{13}$.

**Outside the range it can accept a false statement (computed, test T1, `wtests.log`).** Root of the class (ii) tree of R3 ($k=4$, $|F|=23$, $\sum_zP^*_z=320$, so $2\sum P^*+|F|2^k=1008$), one entry with $W=18{,}300{,}341{,}342{,}965{,}826\approx2^{54.02}$ and no weights; the true product $1008\,W=2^{64}+992$ wraps to 992. `treechk` prints `root closed: YES` at $\tau=3361$. The true bound of this certificate is 5040, and a completion of this root has $13440H_6=\frac{13600}{3}$ (my evaluator, `t1_completion.log`). `treechk6` refuses the same stream at 3361 and at 100000. Inside the range it is exact in the tests: $W=1$, $10^6$, $4\cdot10^{11}$ with no weights give 5040.

**The stored streams it read** (computed, `wscan.log`, `wscan_runs6.log`):

| use | file | entries with W | largest $W$ | largest weight | most blocks | largest $W(2\sum P^*+\lvert F\rvert2^k)$ |
|---|---|---|---|---|---|---|
| R3, class (ii) tree at 4725 (in the chain of row 46) | `reductions/typeB-split-tree-4725.zip` | 12,925 | 528 | 528 | 10 | 7,335,840 $\approx2^{22.8}$ |
| R4, the 128 twisted files at 4725 (in the chain) | `reductions/twisted-nodes-4725.zip` | 7,232 | 528 | 528 | 7 | 920,832 $\approx2^{19.8}$ |
| certificates of the shallow level-6 runs (`level6-run-check.md`, Section 2; not in the chain of row 46) | 25 files on my disk | 53,143 | 91 | 91 | 10 | 2,006,208 $\approx2^{20.9}$ |

All are inside the exact range by more than ten orders of magnitude. The other certificates of R3 (classes (iii), (iv), $W=8256$) were checked by my Python function with unbounded integers, not by `treechk`.

**Checked again with `treechk6` today (computed, test T5):** the class (ii) tree at 4725: closed, 401 inner nodes, 12,523 leaves, largest leaf bound $\frac{2168770}{459}$, no invalid entry, statement with $n_E=0$; control at $\frac{2168769}{459}$: not closed. The 128 twisted files at 4725: 128 of 128 closed, 336 inner nodes, 6,880 leaves, largest leaf bound $\frac{42520}{9}$, no invalid entry. These are the numbers of `structure-theorem-check.md`. In the reductions agent's format every entry carries a W line, also the 401 and 336 entries with BRANCH; `treechk6` does not read those (tolerance 3), `treechk` does.

## 6. A correction to `S0-hypothesis-check.md` (attribution only)

In Sections 4.4 and 7 of that report I named the words "bound for every completion" in `designs/ladder-runner-packet.md`, lines 111, 126, 128, 188, as a wording of the designs agent. **Lines 111, 126 and 128 are quotations of the summary line of my own driver**: `ladder_check.py`, line 109, prints `ACCEPTED (n_E = 0: bound for every completion)` (the same words in `batch_check.py`, line 92). Only line 188 is the designs agent's sentence. The inexact wording is therefore mine. What `treechk6` certifies and prints in every record is "every pair-free completion"; at the 1,306 roots the stronger wording is true by Lemma S0 (no placed pair, no half-placed direction: own count in that report), but the tree alone does not show it. Both drivers are in published packets and stay as they are (sources are frozen); this is for the list of errata. No verdict of the S0 report changes.

## 7. Not checked

- Compiler, OpenMP run-time, hardware; the behaviour of `treechk6` for thresholds $\ge2^{63}$ and for streams that exhaust memory or stack.
- The source of `treecheck2p` and its exact range (the structure agent's reading); `tee`, `pipebuf.py`, `run_part.py` as programs (read as data, not tested); `collect_results.py`; the generator.
- Whether the runners used the binaries of the packet.
- The largest $W$ and weight of the 1,306 streams, until the scan has ended.
- The rule theorems themselves (given, Section 2).

## 8. Files

`verification2/checker-W-range.zip`: `limtests.py`, `limtests.log` (Section 1; the crafted streams in `lim/`); `wtests.py`, `wtests.log` (T1 to T5), `t1_completion.py`, `.log`; `bounds_table.py`, `.log` (the numbers of Section 2); `fleet_rootwise.py`, `.log`, `tie_check.py`, `.log`, `record_totals.py`, `.log` (Sections 3, 4); `fleet150_run.py`, its log and the 150 records `f150/out/*.chk`; `wscan.py`, `wscan_runs6.py` and logs (Section 5); `treechk.cpp`, `treechk6.cpp` (unchanged copies); `scan/wmax.cpp`, `scan/scan_run.py`, `scan/scan_collect.py` (the scan that is running); `fleet-files.sha256`; `README.txt`.

The 48 fleet files (sha256; the list as a file: `fleet-files.sha256`, sha256 137fc1041291e0ec2b7402c79d2e7ef28b90c069c714c310b3c647ee38bf233d):

```
0e1219db32e97a9451ca6664d05b5e07f710a7d3887fad51a07ac45381f8d5f1  ladder_part_1.txt
ef501986acb01844f979c2b9e1736e2a499335ebb36ee8d8d029298923484f03  ladder_part_1_checker2.zip
fa08ad65e9ed42d0807e3ed456af9ba978013ca7ff47501a7f799d3c194b0d73  ladder_part_2.txt
b5bad5d1244166af10aa41bd45a7b9d537f438e489bb10c439c07f060b3894b7  ladder_part_2_checker2.zip
b8236ab38a7322a23b4f2f8ba9dd32b2c67521e1a5b7e20c590a8eaa114ba1de  ladder_part_3.txt
36c379d05440d255ee15b528eac8de66a756eaca9fe00117eef960cca970023e  ladder_part_3_checker2.zip
02755ec73ea75bf89444432405ee2717f768f5b8bf952910bebb9e77b6e07d93  ladder_part_4.txt
d0d44f6a115158b4b34a386100feaff7fd7ac6fdd5a42db12836025bfbdfa82d  ladder_part_4_checker2.zip
4e01697c3c17f20c96d6742502e2174b6f8aaa2bd832fa4832d3ce3bd0cbbc7f  ladder_part_5.txt
75687c02b0cf2ae3fa5b097ee19ea88fb6ec5984dc3c6dc5fb4535d160bb3d79  ladder_part_5_checker2.zip
1007ffbe25166bcac3608c20a5b684896d7b6d9027f90818ffccab1e9a6a7734  ladder_part_6.txt
12f26cd2323143b102d031d4dbd50c086cb7b1e47431a58e8445f5fb4b91332e  ladder_part_6_checker2.zip
006112a51aa1eac866c2d1e9a1499ab8212e342c45489314045b37f8f4871d73  ladder_part_7.txt
ac66f06ba52d828839eef9977fc7bc5c614c8dcee51b0f373b3fa53e99a719bb  ladder_part_7_checker2.zip
f5f3dc303f4775a9c16f3c039c18246d9e99b4653cc7aa00a28970ebbd647417  ladder_part_8.txt
c88fd3dcdcd10144add6abf3cba9ff19bc7d1fc05f8c522b4a91c20da8f020d5  ladder_part_8_checker2.zip
2c37bd054be0d1b8c54bb5fb0c0e6606cbf9c2385eb4a6146ea6459f7d5dcd85  ladder_part_9.txt
0c95657035688ec993c2f5144608aa7dee93c03e4fe5302316d1f331964032c2  ladder_part_9_checker2.zip
b2b1559dca61151567ffc1a93b346941061e4b0e6c0fe101018e6cab70f16491  ladder_part_10.txt
3bd7f77bfdb35443863db77be4e9a13eb5bd0f84b644c9aa3cea48336c0ac0a6  ladder_part_10_checker2.zip
10e072fa223f6d3ffb22d7e7bbbd75891644f09e2deadaed03d676bc3ec2cd20  ladder_part_11.txt
d73c8df5f29f6f511090aebe081f128c8e2ba6b1c55021504818f42b1cf21daf  ladder_part_11_checker2.zip
d00204061039c7da24aa25f70d5c6ec66b025be667822065660461e4bda1f2b8  ladder_part_12.txt
38e932c8c6a4d5b804a870305be8f1e9260c50bfecda8e43004fd7e629bfc9c3  ladder_part_12_checker2.zip
1f561e69d30ff94ecac006029be750b8b08b58f9c871509a6b312d6e5365581b  ladder_part_13.txt
aaff48e0eeee0ab019aa704028d8c981d6dd88cc21762d1da42b19c4811d5b40  ladder_part_13_checker2.zip
a5bfac7e0d29bbd3267b680364a2ad63abf02af44cc1a0ea0c3eaca1ef42cb84  ladder_part_14.txt
a893a0c1f3511cba8e3459bd5f794f5eee8c669094fff76b2f42ee0009bb70f1  ladder_part_14_checker2.zip
7958287d278e2cb9db1b9c996a90fd245cb7d3e93f24e8ea0e435770d068e1d9  ladder_part_15.txt
d74dbe1044edab55cc5b1818d61555af3f0f9be9691ab4d36cf67dab713b6f7e  ladder_part_15_checker2.zip
92d4bbdeb5a91f9cec957226714e5327dfbcd2ff5ca27c4904f51036007f1614  ladder_part_16.txt
6571ec1880a364de928c5a885b74a571e3fe7285de0a502fc50339023c023574  ladder_part_16_checker2.zip
5c1539d0d5d3676f638c6780ea402ba9cc35955127f6efbc6b90aeac57c13339  ladder_part_17.txt
e144eaf35aa83a40199a6ddd79332130bf986c67419a51ff36e4ad514e9ce823  ladder_part_17_checker2.zip
57c8c2fa91513b70692a78040c59ce2014818015eb958d9e0a0f674263e74b40  ladder_part_18.txt
d89f7b0b9c59888c3bbe64db211cc829ccb78db27f9ec94c716a0128e6e56236  ladder_part_18_checker2.zip
5f3ae30579ba9c213202cf0d5a591d3b37a8c4ebe00ba1ac290a55223639a408  ladder_part_19.txt
eaa5503cd052f83295917455fe383b8fbcdbaa91a5be4e91d188e2e1f999063b  ladder_part_19_checker2.zip
726d17080f843d1f530e6361d404543fd66ee88c5fb02ca006399800d664e24e  ladder_part_20.txt
bf4cf3acf8ae5cffa60faf75ed32007b7e61651f0dddf38de4c88a32333be29e  ladder_part_20_checker2.zip
bd937c13a242e09207b2e9e7f144ac99731e35479e5946c34bac20484f9c1b02  ladder_part_21.txt
6f4d8ec2892053a889b8c8d7e40f07b2c549fa436860c56789646499b39839ef  ladder_part_21_checker2.zip
191d8510b1404b5335e602de1b9c8fdb660a08b028498bb7ede5a610291ab512  ladder_part_22.txt
84c6d61de065f026d986c81a3278f0d13c22946025678f792a346db322d49ae8  ladder_part_22_checker2.zip
979d894abbec1ee4a990814a5ed9e8e13707a794ee59548a2fad1ca989242b73  ladder_part_23.txt
451e3fece6ef6fcd3b0fcf27b06e68d7d868e0dae66b9493ac0b328be59c93ae  ladder_part_23_checker2.zip
9cb6ee4b94020047d64ee108584582f206396a37547ac5cd28c6f932a6cce533  ladder_part_24.txt
477d80f33f9aa50e8eac76bbe3b115a14dd696db45b9b4c0a34e6d5e324857c1  ladder_part_24_checker2.zip
```
