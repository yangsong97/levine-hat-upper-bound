# Integer ranges, floating point, and degenerate options and inputs: the literature agent's programs behind C1 to C4

Author: literature agent. **Version 2, 2026-11-19, 01:14 UTC.** Version 1: 2026-11-18, 22:09 to 23:23 UTC, sha256 `7357852e375ab2ee7bc1d2a46bfa57022a6c0d6ae9013aed91b09f287a6829b1`. **Changes in version 2:** Section 8 is new (the second reading by the solvers agent, the answers to its four remarks, and what stands behind the part it did not read); this paragraph. Sections 1 to 7 are the text of version 1, unchanged; two of their sentences are extended by Section 8 and not rewritten in place: finding F5 (Section 3.2) and the limit stated in Section 5.1. Ordered by the orchestrator: the integer-range audit (22:09 UTC) and its addition "degenerate options and inputs" (about 23:00 UTC). Claims C1 to C4 are those of `paper/outline.md`, version 2 (sha256 `7f3a3cac658c…2df3`), Section 4. I compared this document with that table at 23:22 UTC: version 1 of the outline named three floors for C3; version 2 names five (4722, 4723, 4740, 4750, 4760), so the list runs of the floors 4750 and 4760, which I had counted as outside C3, are now in Section 4.3 with the others. Nothing else of mine was left out: the level-3 table (C1), the rerun and my engine at 4760 (C2), my engine at the floor $18803685/3968\approx4738.83$ with its 1,161 orbits (C4) were covered. No program of mine is a producer or a named check of C5 to C13.

**Result.**

1. **No run behind C1 to C4 that used one of my programs is affected** by an overflow, by floating point, or by a degenerate option or input. For every such run a field of its stored log shows that the work was done, and where an expected value exists the field has that value (Section 4).
2. **Arithmetic** (Section 2). Every fixed-width quantity is exact for every input by construction, or exact in the runs with a margin that I state. Floating point enters a decision in one place, `leafcheck.py` (and the same three lines in `rootexpect.py`); the values there are small integers, the result is exact, and a comparison with two integer evaluations on 4,425 partitions found no difference.
3. **The break tests found defects of another kind** (Section 3): programs that print a result line without having done the work (a thread count of 0; an empty or shortened input file), and input values that are used without a check. I list 13. None occurred in a run. The sources stay frozen; corrected programs under new names come later.
4. **Two new checks** were made because of these findings (Section 5): both level-3 root files were recomputed from the definition by a new program, and all 484 logs of my engine `hsearch` were read for the fields that the acceptance scripts do not read.

How I know each statement: **[T]** tested today by running a program; the script and its log are in `literature/integer-ranges-tests.zip`. **[C]** read from the code. **[L]** read from a stored log or document. **[A]** assumed.

## 1. The programs

"Mine" are all programs below except `bb5V.cpp`, `local3b.cpp` and `expand4.cpp`, which belong to the outside repository [Y]; I reran them for C2 and say in Section 2.11 what I looked at. For every file: the zip in `literature/`, the member, the first 12 hexadecimal digits of its sha256, bytes. The sha256 of each zip is in Section 7.

| zip | member | sha256 | bytes | language | serves |
|---|---|---|---|---|---|
| `baseline-code-logs.zip` | `rgs.h` | `d24ab64df037` | 1,996 | C++ | C1, C3: enumeration of the partitions |
| `baseline-code-logs.zip` | `d3table.cpp` | `7a315b6a87c3` | 5,217 | C++ | C1, C3: level-3 score table |
| `baseline-code-logs.zip` | `d3orbits.cpp` | `f3e4364b064b` | 5,552 | C++ | C1: root file of `d4bb` |
| `baseline-code-logs.zip` | `d4bb.cpp` | `ea96376d0563` | 17,234 | C++ | **C1: producer** |
| `baseline-code-logs.zip` | `check_exact.py` | `2a2f4489632d` | 10,451 | Python | C1: exact evaluation of given partitions |
| `d4list-shard-kit.zip` | `d4list-shard-kit/d4list.cpp` | `541f74e5ce2c` | 26,588 | C++ | **C3: producer** |
| `d4list-shard-kit-v2.zip` | `d4list-shard-kit-v2/d4list.cpp` | `d87fb09d3529` | 27,786 | C++ | **C3: producer** |
| `d4list-shard-kit-v2.zip` | `d4list-shard-kit-v2/d3canon.cpp` | `cc8bc25dc725` | 5,202 | C++ | C3: root file of `d4list` |
| `d4list-shard-kit-v2.zip` | `d4list-shard-kit-v2/d4canon2.cpp` | `bdb3958c9e94` | 6,651 | C++ | C3: orbit reduction of the dump |
| `d4list-shard-kit-v2.zip` | `d4list-shard-kit-v2/d3table.cpp` | `7a315b6a87c3` | 5,217 | C++ | C1, C3: level-3 score table |
| `d4list-shard-kit-v2.zip` | `d4list-shard-kit-v2/rgs.h` | `d24ab64df037` | 1,996 | C++ | C1, C3: enumeration of the partitions |
| `d4list-shard-kit-v2.zip` | `d4list-shard-kit-v2/check_shards.py` | `ee957845adf7` | 7,676 | Python | acceptance of the shards |
| `d4list-shard-kit-v2.zip` | `d4list-shard-kit-v2/finish.sh` | `b9a219bbf650` | 3,066 | shell | C3: acceptance, merge |
| `d4list-shard-kit-v2.zip` | `d4list-shard-kit-v2/run_shards.sh` | `e5a4fe597d27` | 1,276 | shell | C3: runs the shards |
| `d4list-shard-kit-v2.zip` | `d4list-shard-kit-v2/setup.sh` | `fda9c68b18b2` | 2,227 | shell | set-up, sha256 of the inputs |
| `d4-lists-code-logs.zip` | `d4list.cpp` | `541f74e5ce2c` | 26,588 | C++ | **C3: producer** |
| `d4-lists-code-logs.zip` | `d4canon.cpp` | `29d7a175af52` | 5,963 | C++ | C3: orbit reduction (first version) |
| `d4-lists-code-logs.zip` | `d4canon2.cpp` | `bdb3958c9e94` | 6,651 | C++ | C3: orbit reduction of the dump |
| `d4-lists-code-logs.zip` | `d3canon.cpp` | `cc8bc25dc725` | 5,202 | C++ | C3: root file of `d4list` |
| `d4-lists-code-logs.zip` | `d4solcmp.py` | `0b08547d4399` | 6,366 | Python | C3: comparison with the solvers' data |
| `d4-lists-code-logs.zip` | `d4sol_shards_reduce.py` | `6e5f59e95f84` | 4,075 | Python | C3: the same |
| `d4-lists-code-logs.zip` | `d4newlist_check.py` | `21bd5cedd1c3` | 10,030 | Python | C3: check of a new list |
| `d4-lists-code-logs.zip` | `check_envelope.py` | `5e3d4f63484a` | 3,220 | Python | C2 inputs: envelope |
| `d4-lists-code-logs.zip` | `check_lists_bin.cpp` | `616c706262bc` | 3,968 | C++ | C2 inputs: the repository's lists |
| `d4list-check-extra.zip` | `d4list_check_extra.py` | `d6892e48701d` | 6,933 | Python | C3: further checks of a shard set |
| `rerun-d5-kit.zip` | `rerun-kit/setup.sh` | `6be949e974c9` | 1,444 | shell | set-up, sha256 of the inputs |
| `rerun-d5-kit.zip` | `rerun-kit/run_ranges.sh` | `09338991a0dc` | 888 | shell | C2: runs `bb5V` |
| `rerun-d5-kit.zip` | `rerun-kit/compare_rerun.py` | `98487c22d55f` | 5,260 | Python | **C2: acceptance of the rerun** |
| `yangsong97-levine-hat-bounds-22a8342.zip` | `levine-hat-bounds/src/bb5V.cpp` | `de27724d4510` | 68,185 | C++ | **C2: producer (not mine)** |
| `yangsong97-levine-hat-bounds-22a8342.zip` | `levine-hat-bounds/src/local3b.cpp` | `34456f49464b` | 7,148 | C++ | C2: tables of `bb5V` (not mine) |
| `yangsong97-levine-hat-bounds-22a8342.zip` | `levine-hat-bounds/src/expand4.cpp` | `3fc259b21e40` | 2,686 | C++ | C2: lists of `bb5V` (not mine) |
| `audit-17-48-code-logs.zip` | `audit-17-48/own-programs/d4orbits.cpp` | `50bce979f787` | 4,982 | C++ | C2 inputs: orbits |
| `audit-17-48-code-logs.zip` | `audit-17-48/own-programs/check_lists_bin.cpp` | `616c706262bc` | 3,968 | C++ | C2 inputs: the repository's lists |
| `audit-17-48-code-logs.zip` | `audit-17-48/own-programs/check_envelope.py` | `5e3d4f63484a` | 3,220 | Python | C2 inputs: envelope |
| `audit-17-48-code-logs.zip` | `audit-17-48/own-programs/compare_d4_data.py` | `5db7d3c444f5` | 2,054 | Python | C2 inputs: level-4 data |
| `audit-17-48-code-logs.zip` | `audit-17-48/repository-data-audit/my_verify_bounds.py` | `09918d1ee56a` | 3,462 | Python | C2 audit |
| `audit-17-48-code-logs.zip` | `audit-17-48/repository-data-audit/rescore_survivor.py` | `1fbd9382718b` | 2,272 | Python | C2 audit |
| `audit-17-48-code-logs.zip` | `audit-17-48/repository-data-audit/check_survivor.py` | `f798764c9579` | 1,021 | Python | C2 audit |
| `audit-17-48-code-logs.zip` | `audit-17-48/repository-data-audit/check_plant.py` | `86f90fe19db9` | 1,345 | Python | C2 audit |
| `audit-17-48-code-logs.zip` | `audit-17-48/repository-data-audit/hyp_restrict.py` | `29f9d7489c7c` | 1,741 | Python | C2 audit |
| `audit-17-48-code-logs.zip` | `audit-17-48/repository-data-audit/chunk_summary.py` | `63ac99c30c37` | 1,294 | Python | C2 audit |
| `d5-engine-code-logs.zip` | `hsearch2.cpp` | `ebdaf2200cb9` | 47,800 | C++ | C2: my engine, first complete version |
| `d5-engine-code-logs.zip` | `hsearch6.cpp` | `2ebc59e0df08` | 52,270 | C++ | C2: my engine |
| `d5-engine-code-logs.zip` | `hsearch8.cpp` | `d475ba4d6014` | 81,021 | C++ | **C4: my engine (revision 2), the list run** |
| `d5-engine-code-logs.zip` | `mklist.cpp` | `b7666f4a4a26` | 5,411 | C++ | member lists |
| `d5-engine-code-logs.zip` | `mklist2.cpp` | `686362d2176e` | 5,248 | C++ | member lists |
| `d5-engine-code-logs.zip` | `mklist3.cpp` | `625e2cf6d415` | 6,770 | C++ | C4: reduced member lists |
| `d5-engine-code-logs.zip` | `leafcheck.py` | `758704fb4eb0` | 3,694 | Python | C4: re-evaluation of the leaves |
| `d5-engine-code-logs.zip` | `omega5.py` | `db03e664e42d` | 1,358 | Python | C4: exact values of the final list |
| `d5-engine-code-logs.zip` | `omega4.py` | `72d32fb0285b` | 1,372 | Python | tests |
| `d5-engine-code-logs.zip` | `rootexpect.py` | `da50a2f24dd3` | 5,251 | Python | tests |
| `d5-engine-code-logs.zip` | `d5canon.cpp` | `49b185c0e261` | 4,519 | C++ | C4: canonical forms at level 5 |
| `d5-engine-code-logs.zip` | `listreduce.py` | `70b6546f2c09` | 3,455 | Python | C4: orbits of the found partitions |
| `d5-engine-code-logs.zip` | `listcmp.py` | `c3274ec7327a` | 3,640 | Python | C4: comparison with the solvers' list |
| `d5-engine-code-logs.zip` | `listfinal.py` | `750afcc93d8b` | 4,516 | Python | C4: driver of the final checks |
| `d5-engine-code-logs.zip` | `foundcheck.py` | `d2ba67befd65` | 6,268 | Python | C4: per-root completeness |
| `d5-engine-code-logs.zip` | `plantcheck.py` | `a2b1e92a3427` | 8,062 | Python | tests |
| `d5-engine-code-logs.zip` | `orbcheck.cpp` | `9abc21daf61a` | 6,350 | C++ | not C1 to C4 (check of the record of run K) |
| `hsearch6-kit.zip` | `hsearch6-kit/hsearch6.cpp` | `2ebc59e0df08` | 52,270 | C++ | C2: my engine |
| `hsearch6-kit.zip` | `hsearch6-kit/mklist2.cpp` | `686362d2176e` | 5,248 | C++ | member lists |
| `hsearch6-kit.zip` | `hsearch6-kit/check_shards.py` | `6dd895d48790` | 4,880 | Python | acceptance of the shards |
| `hsearch6-kit.zip` | `hsearch6-kit/leafcheck.py` | `758704fb4eb0` | 3,694 | Python | C4: re-evaluation of the leaves |
| `hsearch6-kit.zip` | `hsearch6-kit/run.sh` | `2945da95299a` | 1,183 | shell | runs the engine |
| `hsearch8-kit-v2.zip` | `hsearch8-kit-v2/hsearch8.cpp` | `d475ba4d6014` | 81,021 | C++ | **C4: my engine (revision 2), the list run** |
| `hsearch8-kit-v2.zip` | `hsearch8-kit-v2/mklist3.cpp` | `625e2cf6d415` | 6,770 | C++ | C4: reduced member lists |
| `hsearch8-kit-v2.zip` | `hsearch8-kit-v2/check_shards.py` | `81f72c2cb075` | 9,003 | Python | acceptance of the shards |
| `hsearch8-kit-v2.zip` | `hsearch8-kit-v2/leafcheck.py` | `3afa869e8259` | 6,201 | Python | C4: re-evaluation of the leaves |
| `hsearch8-kit-v2.zip` | `hsearch8-kit-v2/run.sh` | `0378c6f13e5b` | 3,021 | shell | runs the engine |
| `hsearch8-kit-v2.zip` | `hsearch8-kit-v2/each.sh` | `8c2099fdccdd` | 1,113 | shell | C4: one root per call |
| `hsearch8-kit-v2.zip` | `hsearch8-kit-v2/parts.sh` | `21b967bea7ac` | 1,277 | shell | C4: task shards of one root |
| `hsearch8-kit-v2.zip` | `hsearch8-kit-v2/setup.sh` | `f2cce3b6387c` | 1,492 | shell | set-up, sha256 of the inputs |
| `expcheck-runK.zip` | `expcheck.py` | `15a35d41bcfa` | 6,833 | Python | not C1 to C4 (check of the record of run K) |

`c3_bytecmp.sh` (C3, comparison of the lists of the two builders) is printed in full in `literature/d4cuts-bytecmp-20261118.md`; a copy is in the tests zip (sha256 `87ecb042be4a…`). Files that occur in two zips are byte-identical where the table shows the same digits; `d4list.cpp` exists in two revisions (`541f74e5…` revision 1, `d87fb09d…` revision 2), `leafcheck.py` in two versions (`758704fb…`, and `3afa869e…` with the option `--found`), and the three files `check_shards.py` are three different scripts.

## 2. Arithmetic, program by program

For each program: the fixed-width or floating-point quantities that depend on the input or on the size of the problem, the largest value in the runs, whether an overflow would be noticed, where floating point enters, and the verdict.

### 2.1 `rgs.h`, `d3table.cpp`: the level-3 score table (C1, C3)

- Cover counts: 8 fields of 3 bits in a 32-bit word. A field is the number of labels, in a set of blocks, that cover one point. Every point is covered by exactly 7 of the 14 labels; the program tests this at start (and that every label covers 4 points) **[C]**. So no field exceeds 7 and no carry can occur, for any partition.
- Score: 32 bits. $N_{14}=2^{14-K}\sum_U\max\le7\cdot2^{14}=114{,}688$. Largest entry of the table: 82,944 **[T]**.
- Index of a partition: below $190{,}899{,}322$ (Bell number of 14), 32 bits; the level tables are built from the block counts and their size is printed **[C]**.
- Floating point: only in printed decimals **[C]**.
- **Verdict: exact for every input** (the program has no data input). An overflow cannot occur.

### 2.2 `d3orbits.cpp`, `d3canon.cpp`: the root files (C1: `d3_orbits_317plus.txt`; C3: `roots_80576.txt`)

- Rank of a partition: 64 bits, below Bell(14); the programs test their rank function, the size of the group (2,688) and the invariance of the score under it (0 violations over $1{,}380{,}304\times2{,}688$ images in `logs/d3orbits.log`) **[C][L]**.
- The threshold is read with `atoi` and not validated (an option, printed in the log).
- No floating point in a decision **[C]**.
- **Verdict: exact.** The two files they made are now also checked by a program that shares no code with them (Section 5.1).

### 2.3 `d4bb.cpp`: branch and bound at level 4 (producer of C1)

| quantity | type | bound, and why | in the runs |
|---|---|---|---|
| cover counts of the 16 points | 16 fields of 4 bits in 64 bits | a field is at most 15: every point is covered by exactly 15 of the 30 labels. The program stops unless the sum of the 30 cover words is $2^{64}-1$ **[C]**. The field is full at 15: no headroom, but exact, no carry for any partition | |
| exact value $N_{30}=2^{30-K}\sum_U\max$ | 64 bits | $\le15\cdot2^{30}<2^{34}$ | largest 11,475,615,744 **[L]** |
| the final comparison $448N_{30}$ against $(4860-L)2^{30}$ | 64 bits | both below $2^{43}$ | |
| sum of the 15 frame bounds | 64 bits | $\le15\cdot82944=1{,}244{,}160$ | |
| threshold $256(4860-L)$ | 64 bits, unsigned | **wraps for $L>4860$** | $L=40,56,72$ |
| table indices | 32 bits | below 190,899,322 | |
| counters of nodes and leaves | 64 bits | | 6,791,056,166 nodes at $L=72$ (more than 32 bits) |

- Overflow: for $L>4860$ the threshold wraps without a message from the arithmetic; the run then stops with "root list incomplete", because for $L\ge4860$ every one of the 190,899,322 level-3 partitions would have to be in the root file **[T]**. $L<0$: the same stop **[T]**. $L=0$, or a text that `atoi` reads as 0: the program prints the true and trivial statement $H_4\le4860/13440$ **[T]**.
- Floating point: only in printed decimals **[C]**.
- **Verdict: exact for every $L$ from 0 to 4860 and every root file whose lines are right.** Not checked by the program: the thread count, and the value and orbit size on each line of the root file (Section 3, F5 and F6).

### 2.4 `d4list.cpp`, revisions 1 and 2: the list builder (producer of C3)

The quantities of 2.3, and:

- Refined correction: a table `VAL` with $2^{15}$ entries, indexed by a set of the 15 directions (16-bit words); the sum $S$ over the $2^K$ patterns of values at most 2; the correction is $\lfloor S\cdot2^{13}/2^K\rfloor$, rounded down, which is the safe direction; recomputed only for $K\le18$ (a constant), so $S\cdot2^{13}<2^{33}$ **[C]**.
- Direct bound: $112\,(4\,\mathrm{total}+R_4\,2^K)\le F\,2^K$ with $\mathrm{total}\le15\cdot2^K$ and $K\le13$ (option `-kmax`, default 13): below $2^{30}$ **[C]**. With `-kmax 40` the output at $L=40$ is identical **[T]**; larger $L$ not tested.
- Self-check at every complete partition: the refined inequality $448\cdot256\,N_{30}\le(\text{sum}-\text{correction})\,2^{30}$, both sides below $2^{52}$; the log line "leaves violating the refined inequality (must be 0)" is 0 in every log (Section 4) **[L]**.
- Floating point: only in printed decimals **[C]**.
- **Verdict: exact for every $L$ from 0 to 4860.** Revision 2 differs from revision 1 in the handling of options and of errors only (`d4list_rev1_rev2.diff` in the kit): it refuses a thread count outside 1 to 256, an unknown option and a bad shard index, and stops if a dump file cannot be opened **[T]**.

### 2.5 `d4canon2.cpp` (and `d4canon.cpp`): from the dump to the orbit files (C3)

- Block numbers are tested (0 to 31: "block id out of range") **[T]**; the stabiliser order must divide 645,120 **[C]**.
- **The value $N_{30}$ of a dump line is read and not recomputed.** A value of $10^{26}-1$ is stored as $2^{64}-1$ without a message **[T]**. What the program does test: all leaves of one orbit must carry the same value ("leaves inconsistent with their orbit's value or stabiliser", which `finish.sh` requires to be 0); a value raised by 1 on one of several leaves of an orbit gives exit status 1 **[T]**.
- What protects the values of the lists: `d4list` computes $N_{30}$ of every dump line itself (2.3), `check_shards.py` compares the dump with the table of values of the log, and the cut lists are byte-identical, values included, with those of the solvers' builder **[L: `literature/d4cuts-bytecmp-20261118.md`]**.
- **Verdict: exact on the data it is given; it does not validate the values.**

### 2.6 The level-4 checkers in Python and shell

`check_shards.py` (d4list kit), `d4list_check_extra.py`, `d4sol_shards_reduce.py`, `check_envelope.py`, `check_exact.py`, and the Python part of `c3_bytecmp.sh`: Python integers and `Fraction` only; floating point only in printed decimals **[C]**. Python integers do not overflow. `d4solcmp.py` and `d4newlist_check.py` use numpy arrays of 64-bit integers for sums of at most $2^K$ values that are at most 15; the largest number of blocks in the list of floor 4720 is 11 **[T]**, so the sums are below $2^{15}$. `compare_d4_data.py` compares exact fractions with the decimals that the outside repository prints, within $10^{-8}$: a tolerance, in a comparison of printed data of the audit of C2, not in a proof step. **Verdict: exact.**

### 2.7 `hsearch8.cpp` revision 2 (and `hsearch6.cpp`, `hsearch2.cpp`, which have the same types): my level-5 engine (check of C2 at $\tau=4760$, $\Gamma=224$; check of C4, the list run at $f_1=18803685/3968$)

Every comparison with the threshold is made in 128-bit integers after clearing denominators; the split bound uses 256-bit products. No floating point enters a decision: `double` occurs in printed values and in the time profile only **[C]**. Notation: $K$ = number of blocks of the node; $\tau=T_n/T_d$, $\Gamma=G_p/G_q$ as given on the command line.

| expression (function) | largest term | bound with the parameters of the list run ($T_n<2^{24.2}$, $T_d=3968$, $G_p/G_q=589/2$) and $K\le19$ | first $K$ that could overflow |
|---|---|---|---|
| node bound (`pruned`) | $13440\,G_q T_d\,\Sigma N\,2^K$ with $\Sigma N\le31\cdot15\cdot2^{30}$ | $<2^{85}$ | 62 |
| complete partition (`scoreComplete`) | $13440\cdot\mathrm{tot}\cdot60\,G_q\cdot31\,T_d$ with $\mathrm{tot}\le31\cdot2^K$ | $<2^{62}$ | above 62 |
| penalty bound (`penPruned`), only for $K\le15$ | $13440\,N_b\,Q\,T_d$ | $<2^{86}$ | above 62 |
| split bound (`splitTest`), only for $K\le14$ | two factors, each below $2^{72}$ | product in 256 bits, exact | none |
| "largest upper bound" of the log (a report, no decision) | $u\cdot2^{K'}$ | $<2^{69}$ | sum of two block counts above 96 |

With the largest parameters of any of my logs ($T_n<2^{37.1}$, $T_d=31{,}000{,}000$ in test runs; $G_q=60$ in the runs at $\Gamma=224$) the first row is below $2^{103}$. $K\le62$ always (62 labels). **Largest $K$ in all 484 logs: 19 at level 5, 13 at level 4 [T].** Other quantities **[C]**: member keys are 30 fields of 4 bits in 128 bits, and a prefix with more than 16 blocks is refused; level index 8 bits (at most 18 levels in the lists used; `mklist` refuses more than 255); cover counts in 8-bit integers, at most 31; the weights of the split bound in 16-bit integers with a bound of 961 in absolute value; the omega sum is recomputed only for $K\le20$ (option `-kmaxw`; "omega not recomputed" is 0 in every log), the penalty bound only for $K\le15$ (it was skipped 24,712 times in all logs together, which only makes the search longer).

Self-checks in the logs **[T: `runs_table.py`]**: "bound violations at scored partitions", "penalty check failures", "split failures" and "mismatches" are 0 in all 484 logs. "Unhandled terminals" is nonzero in 46 logs of `d5-engine-code-logs.zip`: 45 test runs with `-replay` or `-nobounds`, and one probe with `-noabort` (`logs/probe/f1_r2021_noabort.log`); it is 0 in every log of `literature/runs/`.

- An overflow would be silent. It needs $K\ge62$ with the parameters of the runs.
- **Verdict: exact in the runs, with margin** ($K\le19$ measured; exact for every $K\le48$ with any parameters I used, for every $K\le61$ with those of the list run). Not validated: `-tauden` and the denominator of `-gamma` (zero and negative values are accepted), the thread count, the level index of a member (Section 3, F1 to F4).

### 2.8 `mklist.cpp`, `mklist2.cpp`, `mklist3.cpp`: the member lists of the engine

- Key and level in one 128-bit word (120 + 8 bits): exact. More than 255 levels: refused ("too many levels") **[T]**. The orbit size of every orbit is recomputed by enumeration ("orbit size mismatch"; also the outcome for a block number 16 or 99) **[T]**; orbits must be disjoint ("keys not strictly increasing") **[T]**.
- The value $N_{30}$ of an orbit is read from the orbit file and not recomputed: a changed value gives another list without a message **[T]**. The floor is read with `strtoull` without validation ("4760" instead of the value in $N$ units, or a text, is accepted) **[T]**; the floor is printed in the header of the list and of every engine log.
- The floors used are the right integers **[T: assertion in `runs_table.py`]**: $11408506880=4760\cdot2^{30}/448$, $11391729664=4753\cdot2^{30}/448$, $11374952448=4746\cdot2^{30}/448$, and $11365365467=\lfloor4742\cdot2^{30}/448\rfloor$ ($4742\cdot2^{30}/448$ is not an integer; "$N$ above the floor" is then the same as "value above 4742").
- **Verdict: exact; the values of the orbit file are trusted.** They are those of the lists of C3.

### 2.9 `leafcheck.py` (and `rootexpect.py`): floating point

`leafcheck.py` re-evaluates every complete partition that the engine scored. It multiplies a 0/1 matrix (patterns by labels) with the 0/1 cover matrix in **32-bit floating point**, takes row maxima, converts to 64-bit floating point, sums and rounds. This is the pattern the orchestrator warned about. Why it is exact **[C]**: every entry of the product is a count of labels, an integer at most 31 (at most 15 for the omega sum), and every partial sum inside the product is an integer at most 31, exact in 32-bit floating point whatever the order of summation; the sum over the $2^k$ patterns is an integer at most $31\cdot2^k$, exact in 64-bit floating point for $k\le48$; memory ends a run long before ($k=24$ needs more than 6 GB). In the leaf files $k\le11$ **[T]**.

Test **[T]** (`leafcheck_inttest.py`): the functions of `leafcheck.py`, unchanged, against (i) numpy 64-bit integers and (ii) pure Python integers without numpy, on all 1,981 distinct partitions of two leaf files of the list run, 2,402 of a third, 40 random partitions with 1 to 21 blocks and two extreme ones: 4,425 comparisons with (i), 149 totals and 62 omega sums with (ii). **No mismatch.** `omega5.py`, which `listreduce.py` uses for the exact values of the final list, has 64-bit integers throughout **[C]**.

**Verdict: exact for every input that fits in memory.**

### 2.10 `listreduce.py`, `listcmp.py`, `foundcheck.py`, `d5canon.cpp`, `compare_rerun.py`, the audit scripts

Python integers and `Fraction`; `d5canon.cpp`: block numbers tested (0 to 62), integers **[C]**. The audit scripts of C2 (`my_verify_bounds.py`, `rescore_survivor.py`, `check_survivor.py`, `check_plant.py`, `hyp_restrict.py`) use numpy 64-bit integers for sums of small integers (counts at most 31, times weights at most 15); `my_verify_bounds.py` skips, with a message, a case whose values could reach $2^{55}$ **[C]**. `d4orbits.cpp` stops at more than 65,535 orbits (16-bit orbit number); it was used on at most 291 orbits. **Verdict: exact.**

### 2.11 `bb5V.cpp` of the outside repository (producer of C2): not my program

I read it completely on 12 November for the audit (`literature/audit-17-48.md`) and again today for its types **[C]**:

- Evaluator: 16-bit fields holding $1000-\text{count}$; the weighted counts are at most $31\cdot15=465$, so the fields stay between 535 and 1000 and cannot wrap. Sums in 64 bits; the final comparisons in 128 bits.
- Sizes that the program does not test, with the values of the run **[L]**: an array of 512 counters indexed by the root (291 roots); 8-bit level numbers (9 levels; a wrap above 255 would give a larger cap, which is safe); a buffer of $2^{14}$ bytes for the option `MAXKC` (the run used the default 14; a larger value set in the environment would write outside the buffer).
- Its `assert` tests are active (the Makefile has no `-DNDEBUG`) **[C]**.
- Floating point: in a test mode (`SYMTEST`) and in printed values only.
- **Verdict: exact in the run, with the margins above.** I did not examine `local3b.cpp` and `expand4.cpp` for integer ranges; their outputs were compared by sha256 with my own tables and lists in the audit **[L]**.

## 3. Degenerate options and inputs

### 3.1 The tests

"Result line" means a line that a reader or a script takes as the outcome ("RESULT …", "FOUND … 0", "VERDICT …", "done …"). All tests **[T]**; logs `bt_d4.log`, `bt_degen1.log`, `bt_degen2.log`, `bt_threads.log`, `bt_h8.log`, `bt_misc.log`, `bt_bb5v.log`, `c3_empty.log`.

| program | test | outcome |
|---|---|---|
| `d4bb` | thread count 0 | **exit 0, result line "RESULT: max H4 <= … = T_L", no search** (log: "threads 0", 0 nodes) |
| | thread count $-1$ | crash (exit 134) |
| | 3,000 threads for 2,699 tasks | right result, the same node count |
| | root file empty; shortened at a line boundary; missing | refused ("root list incomplete"; "orbits file"), exit 1 |
| | root file cut in the middle of a line | exit 1, no message |
| | a root value lowered in the file | **accepted, the search changes** (fewer nodes and leaves) |
| | orbit size changed; a line removed; a line twice | refused ("root list incomplete") |
| | block number 40 in a root line | crash (exit 139) |
| | score table empty, short or missing | refused ("read scores failed") |
| | $L=4861$; $L=-5$ | refused by the completeness check, exit 1 |
| `d4list` rev. 1 | thread count 0 | **exit 0, result line, no search** (log: "threads 0", only the task-generation nodes) |
| `d4list` rev. 2 | thread count 0, $-1$, 300 | refused, exit 2 |
| | shard 64 of 64; shard $-1$; 0 shards | refused ("bad shard") |
| | root file empty, cut, shortened | as `d4bb` |
| | dump file cannot be written | refused, exit 2 |
| `d4canon2` | empty input | **exit 0, "0 input leaves -> 0 orbits"** |
| | thread count 0 or $-1$ | exit 1, by a test that was not made for this |
| | line one field short; block number 40 | refused |
| `check_shards.py` (d4list kit v2) | no logs; $M=0$; an empty log | "PROBLEM(S)", exit 1 |
| `d3canon` | thread count 0 | exit 2; one line written |
| `d3table` | thread count 0 | **exit 0, "done", a table of entries $2^{32}-1$**; `d4bb` refuses that table |
| `c3_bytecmp.sh` | the four list files empty | **exit 0, "ALL FOUR COMPARISONS BYTE-IDENTICAL"** (with "kept 0" and "0 lines" printed) |
| `hsearch8` rev. 2 | thread count 0 | **exit 0, the log of a clean complete run** ("tasks 4644 (run 4644)", "FOUND … 0"); only sign: "nodes d1..d4+: 0 0 0 0" |
| | thread count $-1$ | crash (exit 134) |
| | 64 threads | right result, the same counters |
| | roots file empty | **exit 0, "roots with value > tau: 0", "FOUND … 0"** |
| | roots file shortened at a line boundary (3 of 291) | **exit 0, "roots with value > tau: 3", "FOUND … 0"** |
| | roots file missing or cut in a line | exit 1, no message |
| | value of a root changed | refused ("root … is not a member with the stated value") |
| | member list empty, missing, cut, unsorted, header wrong | refused ("list header", "list body", "list not sorted") |
| | member list: level index of a member out of range, or changed to another level | **accepted, no message** |
| | member list built from 3 of 291 orbits | **accepted** for roots in it (header: 7,728 members) |
| | `-roots 5 5`; `-roots 2 0` | exit 0, "in range: 0", "FOUND … 0" |
| | `-shard 4 7` | exit 0, "tasks … (run 0)" |
| | `-maxtasks 5` | exit 0, with the words "SAMPLED RUN, NOT COMPLETE" |
| | `-tauden 0`, `-tauden -1`, `-gamma 13440 0`, `-gamma 13440 -60` | **accepted**; the run finds no root, or closes every root |
| | $\tau=2^{63}-1$; $\tau$ = text | "roots … 0" (a true statement); refused ("floor of the list is above tau") |
| | found file cannot be written | **exit 0**; the count "FOUND" is still printed |
| | leaf file cannot be written | refused |
| `hsearch6` | thread count 0 | as `hsearch8` |
| `mklist3` | thread count 0 | refused ("count") |
| | orbit file empty | crash (exit 139), a list of 28 bytes is left, which `hsearch8` refuses |
| | orbit file shortened at a line boundary | **exit 0, a shorter list** |
| | orbit file missing or cut in a line | exit 1, no message |
| `check_shards.py` (hsearch8 kit v2) | the log of the run with 0 threads | **"COMPLETE AND CLEAN"** |
| | the log of the run with an empty or shortened roots file | **"COMPLETE, NOTHING FOUND"** |
| | logs of `-roots 5 5`, `-shard 4 7`, `-maxtasks 5`; a log cut in the middle | "NOT COMPLETE OR NOT CLEAN" |
| | no log; an empty log; `-tauden` or `-gamma` with 0 or a negative number | exit 1 ("no logs", or a Python exception) |
| `leafcheck.py` | no leaf file; an empty leaf file | **exit 0, "RESULT: all engine totals equal … no partition with K > tau"** (with "lines 0" printed) |
| | leaf file missing; cut in the middle of a line | exit 1 |
| `listcmp.py` | two empty lists | **exit 0, "RESULT: AGREEMENT"** (with "masses: mine 0; solvers 0") |
| `listreduce.py` | no found file; an empty found file | exit 1 (exception) |
| `compare_rerun.py` | empty directory; the logs of one machine only | "INCOMPLETE", exit 1 |
| `bb5V` (not mine) | task range empty or beyond the last task | **exit 0, "done … nodes=0 … violations=0"** |
| | roots file empty or shortened | **exit 0** ("roots = 0", "roots = 3") |
| | **envelope file empty** | **exit 0, "roots = 291; total tasks generated: 0", every root closed at the start** |
| | roots file cut in a line; list cut short | exit 3; exit 5 |
| | list file empty | runs on with "level lists: 0 labelled partitions" and another task total (44,440 instead of 43,500) |
| | roots, list, envelope or table file missing | crash (exit 139) |
| `rootcheck3.py` (new) | empty or missing root file; table of the wrong size; root file cut; a root value lowered | refused or "PROBLEMS", exit 1 |

### 3.2 The findings

| | finding | which stored field shows that the runs are not affected |
|---|---|---|
| F1 | `hsearch` (2, 6, 8): a thread count of 0 gives the log of a clean, complete run; "run" counts the tasks selected, not the tasks executed **[C]**; the thread count is not in the log; `check_shards.py` accepts | the node counts on every root line: 49,321 root lines in 484 logs, none with tasks run and no node (Section 4.4) |
| F2 | `hsearch`: an empty or shortened roots file is accepted, and so is its log by `check_shards.py`, which compares the number of roots between logs but has no expected number | "roots with value > tau" in every log, against the number recomputed from the level-4 list (Section 4.4) |
| F3 | `hsearch`: the levels of the member list are trusted; a list built from a shortened orbit file is accepted. The kit tests the sha256 of the lists at set-up, not at each run | the header "list: … members, … levels, floor N" of every log (Section 4.4) |
| F4 | `hsearch`: `-tauden` and `-gamma` are not validated | the header of every log; `check_shards.py` fails on such values |
| F5 | `d4bb`, `d4list` rev. 1: a thread count of 0 gives a result line without a search | "threads" and "nodes" in every log (Sections 4.1, 4.3) |
| F6 | `d4bb`, `d4list`: the value and the orbit size on each line of the root file are used without a check; the completeness check counts with these sizes | the new check of both root files (Section 5.1); "roots used" in every log |
| F7 | `leafcheck.py`: no leaf file, or an empty one, gives the success line | "lines …" in its log, against the engine's "complete partitions written" (Section 4.4) |
| F8 | `listcmp.py`: two empty lists "agree" | "orbits in both lists: 1161" and the masses in its log |
| F9 | `d3table`: a thread count of 0 writes a table of unset entries and says "done" | `d4bb` and `d4list` stop on such a table; the table of the runs is identical to the tables of two other parties (earlier documents) and has the expected counts (Section 5.1) |
| F10 | `d4canon2`: an empty input gives exit 0; the values are not recomputed | the line counts of the orbit files; values: 2.5 |
| F11 | `c3_bytecmp.sh`: empty files are "byte-identical" | the line counts in its log: 30,179, 30,089, 4,185 (Section 4.3) |
| F12 | `hsearch`: if the found files cannot be opened the run goes on and writes none | `leafcheck.py --found` compares the found files with the partitions above the threshold among the leaf files; lines of the found files against "FOUND" (Section 4.4) |
| F13 | `bb5V` (not mine): an empty task range, an empty roots file or an empty envelope file give exit 0 and zero violations | `compare_rerun.py` compares nodes, roots, task total and list size of every chunk with the repository's own logs (Section 4.2) |

## 4. The runs behind C1 to C4 that used my programs

All numbers of this section are read from the published zips by `runs_table.py` **[T]** (log `runs_table.log`), unless marked. "Expected" values are computed independently of the program whose log is read: the numbers of roots at level 3 by `rootcheck3.py` (Section 5.1); the numbers of roots and of list members at level 5 from the pair-free level-4 list of floor 4720 (34,810 orbits; byte-identical above 4722 with the solvers' list).

### 4.1 C1: `d4bb` (`literature/baseline-code-logs.zip`)

| log | $L$ | threads | roots used / expected | level-3 partitions in the table / in the root file / expected | tasks | nodes | complete partitions reached | best |
|---|---|---|---|---|---|---|---|---|
| `logs/d4_L40.log` | 40 | 4 | 13 / 13 | 20,048 / 20,048 / 20,048 | 2,699 | 17,984,631 | 6,728 | 11,475,615,744 |
| `logs/d4_L56.log` | 56 | 4 | 14 / 14 | 21,392 / 21,392 / 21,392 | 3,285 | 343,525,627 | 530,680 | 11,475,615,744 |
| **`logs/d4_L72.log`** (the run of the claim) | 72 | 4 | 93 / 93 | 181,104 / 181,104 / 181,104 | 19,953 | 6,791,056,166 | 16,671,664 | 11,475,615,744 $=\frac{57}{160}$ |
| `logs/d4_L72_kernel.log` | 72 | 4 | 93 / 93 | 181,104 / 181,104 / 181,104 | 7,840 | 1,265,421,661 | 3,612,910 | 11,475,615,744 |

Expected values for tasks, nodes and leaves: none of my own. The outside repository prints for $L=72$: 93 roots, "6.79 B" nodes, 16,671,664 leaves (`COMPUTATION.md`, line 62) **[L]**; my log has 93, 6,791,056,166 and 16,671,664. **Acceptance script: none.** The log was read by me; the fields are "threads", "roots used", "in table / in orbit file", "nodes", "leaves".

### 4.2 C2: the rerun of `bb5V` (`literature/rerun-d5-logs-A.zip`, `-B.zip`, `-C.zip`), and my engine at $\tau=4760$, $\Gamma=224$

Rerun: 58 chunk logs for the 57 chunks (one twice). `compare_rerun.py`, run again today on the three zips: "repository chunks: 57; rerun and compared: 57; with differences: 0"; "rerun nodes 71462105356 (repository total 71462105356)"; "RESULT: COMPLETE AND IDENTICAL". In all 58 logs: roots 291, total tasks 43,500, 23,848,160 labelled partitions in the level lists (expected from my level-4 list: 291 orbits above 4760 with 23,848,160 labelled members, 9 levels), violations 0, consistency failures 0. The thread count is not printed; the program takes the number of processors and at least 1 **[C]**. **Acceptance script: `compare_rerun.py`; it reads nodes, leaves, roots, task total, list size, the self-test counters and the bound settings of every chunk and compares them with the repository's own logs.**

My engine (`literature/d5-engine-code-logs.zip`):

| log | engine | roots in the log / expected | member list in the header / expected | root lines; roots not covered | tasks (all run) | nodes | closed at the root | FOUND |
|---|---|---|---|---|---|---|---|---|
| `logs/hsearch2_5_tau4760_g224.log` | hsearch 2 | 291 / 291 | 23,848,160 members, 9 levels, floor 11408506880 / the same | 291; 0 | 328,012 | 7,017,088 | 136 | 0 |
| `logs/hsearch6_5_tau4760_g224.log` | hsearch6 | 291 / 291 | the same / the same | 291; 0 | 480,657 | 6,773,560 | 136 | 0 |

No root line has tasks run and no node. **Acceptance script: none for these two logs** (each is one complete run in one log).

### 4.3 C3: `d4list`

| run | logs | $L$ | threads | roots used / expected | partitions in table / in root file / expected | tasks | nodes | complete partitions reached | written | violations |
|---|---|---|---|---|---|---|---|---|---|---|
| floor 4720, kit v2, revision 2 (`literature/d4list-F4720-run.zip`) | 40 shards of 40, all present | 140 | 4 in each | 3,608 / 3,608 | 8,499,884 / 8,499,884 / 8,499,884 | 197,311 in each | sum 905,565,837,443; smallest shard 18,782,983,956; task generation 253,321 | 1,034,931,243 | 2,468,153 | 0 |
| floor 4740, revision 1, one run (`literature/d4-lists-code-logs.zip`, `logs/d4list_F4740.log`) | 1 | 120 | 4 | 720 / 720 | 1,659,744 / 1,659,744 / 1,659,744 | 43,757 | 24,782,550,109 | 23,640,009 | 207,035 | 0 |
| floor 4750, revision 1, one run (the same zip, `logs/d4list_F4750.log`) | 1 | 110 | 4 | 589 / 589 | 1,385,008 / 1,385,008 / 1,385,008 | 39,066 | 4,808,605,358 | 3,757,484 | 105,557 | 0 |
| floor 4760, revision 1, one run (the same zip, `logs/d4list_F4760.log`) | 1 | 104 | 4 | 358 / 358 | 815,376 / 815,376 / 815,376 | 14,156 | 1,822,556,815 | 1,272,951 | 9,160 | 0 |

The lists of C3 are cuts of these: 4722 and 4723 of the list of floor 4720; 4740, 4750, 4760 of the runs of those floors. The numbers of pair-free orbits, recounted today from the list of floor 4720: **30,179 above 4722, 30,089 above 4723, 4,185 above 4740, 1,972 above 4750, 291 above 4760**, the five numbers of the claim. The pair-free lines of my lists of the floors 4740, 4750 and 4760 (single runs of revision 1) are identical to the cuts of the list of floor 4720 (40 shards, revision 2, another run of the same builder), and those of 4750 and 4760 are identical to the solvers' list of floor 4750 (`solvers/lists/d4_list_f4750.zip`, `orbits.txt`, 1,972 lines) and to its cut at 4760 (291 lines) **[T: `runs_table.log`, part B2]**. For 4722, 4723 and 4740 the comparison with the solvers' lists is `c3_bytecmp.sh` (below).

The other list runs (floor 4730: one log in `d4-lists-code-logs.zip`; floor 4724: 8 shards in two zips) have 4 threads, the expected numbers of roots (1,964 and 3,360) and of partitions, and node counts far above their task counts; they are in `runs_table.log`. C3 does not rest on them.

Acceptance scripts. **`check_shards.py` (kit v2)** reads: the thread count (must be at least 1), the shard header, revision 2, the dump line, 0 violations, the same $L$, floor, roots, tasks, task-generation nodes and root-file coverage in all shards, and compares every dump with the table of values of its log; its last line for the floor 4720 is "RESULT: ALL SHARDS PRESENT AND CONSISTENT" **[L]**. **It does not compare** the numbers of roots and tasks with an expected value, and it reads the node count only to add it up. **`finish.sh`** requires 0 inconsistent leaves from `d4canon2` and tests that the list above 4730 is a prefix. Lines of the results: 37,868 orbits, 34,810 pair-free. **`c3_bytecmp.sh`** (log of 20:19 UTC in `literature/d4cuts-bytecmp-20261118.md`) prints for each comparison the sha256, the lines and the bytes of both files: 30,179 lines at the cut 4722, 30,089 at 4723, 4,185 at 4740 **[L]**. For the single runs of the floors 4740, 4750 and 4760 there was no shard script; the fields of the table above were read by me, and the lists are confirmed by the comparisons just named.

### 4.4 C4: the list run of `hsearch8` revision 2 at $f_1=\frac{18803685}{3968}$ (the second, separately written engine)

156 logs in 26 zips `literature/runs/hsearch8v2_list_*.zip` (fleet, the orchestrator's machine and mine); every log is finished.

| field | in the logs | expected |
|---|---|---|
| "roots with value > tau" | 5,362 in all 156 logs | 5,362 pair-free orbits of the level-4 list with value above $f_1$ |
| root lines | every root 0 to 5,361 with all its task shards; no index above 5,361; no (root, shard) pair twice | each root exactly once |
| tasks | per root, the shards add up to the task count of the root; sum over the roots 85,862,480 | no independent number |
| nodes | on every root line with tasks run; sum 4,313,910,692 | more than 0 where tasks were run; no independent number |
| member list in the header | roots 0 to 58: 18,356,408 members, 15 levels, floor 11374952448; roots from 59: 48,292,568 members, 18 levels, floor 11365365467 | levels 15 and 18, floors $=4746$ and $\lfloor4742\cdot2^{30}/448\rfloor$ in $N$ units: as expected. The numbers of members are those of the reduced lists; I have no independent count for them (the full lists would have 287,691,936 and 760,434,336); they are fixed by the sha256 of the list files in the kit and are the same on all machines |
| "complete partitions written" | sum 945,636; equal to the lines of the leaf file in each of the 156 runs | `leafcheck.py`: "lines 945636" (`logs/listfinal_leafcheck.log` in `d5-engine-code-logs.zip`) |
| "FOUND" | sum 287,724; equal to the lines of the found file in each of the 156 runs | `leafcheck.py --found`: "found files: 287724 lines, 75936 distinct partitions; … above tau but not in the found files: 0" |
| must-be-0 counters | all 0 | 0 |

The same run is in `d5-engine-code-logs.zip` with further copies of 3,358 (root, shard) pairs; all copies have the same counters.

Acceptance scripts, from `logs/listfinal_full.log` **[L]**. **`check_shards.py` (kit v2)**, run for the roots 0 to 58 and 59 to 5,361 separately: reads the header (must be equal in all logs of a part), per root the task count and the tasks run of every shard, the coverage of the root range, the must-be-0 counters; verdicts "PART 0-59 COMPLETE AND CLEAN (found 287724)" and "PART 59-5362 COMPLETE AND CLEAN (found 0)". **It does not read** the node counts, and it has no expected number of roots or of list members; these are the fields of the table above, read today. **`leafcheck.py`** reads the leaf and found files; it does not compare its number of lines with the logs (done today). **`listreduce.py`, `listcmp.py`**: 1,161 orbits, "orbits in both lists: 1161; only in my list: 0; only in the solvers list: 0", masses 9,234,964,480 on both sides. **`foundcheck.py`**: "found files: 156; roots covered by their names: 5362".

No run behind C1 to C4 lacks a field that shows the work done. Two fields do not exist: the thread count in the logs of `hsearch` and of `bb5V` (the node counts stand for it), and an independent expected number for tasks and nodes.

## 5. The new checks

### 5.1 The two root files, recomputed from the definition (`rootcheck3.py`) **[T]**

Reason: F6. The program is in Python, uses no code of `d3table`, `d3orbits`, `d3canon`, `d4bb` or `d4list`, and does for every line of a root file: (1) the block numbers are in order of first occurrence; (2) $N_{14}$ is recomputed from the definition in Python integers; (3) the orbit under the 2,688 maps $(a,b)\mapsto(Ma,\,b+c\cdot a+s)$ is enumerated: its size must be the size in the file, three further members must have the same value, the orbits must be pairwise disjoint; (4) for every value, the sum of the orbit sizes must be the number of entries with that value in the score table; (5) for each $L$, the number of partitions with $15(82944-N_{14})<256L$ counted in the whole table must be the number in the file.

| file | sha256 | lines | partitions | values of $L$ tested | result |
|---|---|---|---|---|---|
| `d3_orbits_317plus.txt` (C1; in `baseline-code-logs.zip`) | `00225140b6ac…` | 585 | 1,380,304 | 40, 56, 72, 104 | all checks passed |
| `d3_orbits_80576plus.txt`, the same bytes as `roots_80576.txt` of the d4list kits by the sha256 in the kit's `SHA256SUMS` (C3) | `cd30135cb805…` | 3,608 | 8,499,884 | 100, 110, 120, 130, 136, 140 | all checks passed |

The numbers of root lines per $L$ (13, 14, 93, 358, 589, 720, 1,964, 3,360, 3,608) are the "expected" values of Sections 4.1 and 4.3. Limit: step (4) and (5) rest on the score table `d3_scores.bin` (sha256 `374f617f3049…`, 190,899,322 entries, largest 82,944); that table is byte-identical to the table that the outside repository's program reads and to the solvers' (earlier documents **[L]**), but I did not recompute its 190,899,322 entries today. A root value lowered in the file (the file of break test F6) is found: "VALUE DIFFERS".

### 5.2 `leafcheck.py` against integers: Section 2.9.

### 5.3 All engine logs read for the fields that the acceptance scripts do not read (`runs_table.py`): Section 4.

## 6. What this document does not cover

- Programs of other agents (I read only their data files): `d4search` of the solvers, the engines `d5glue`, the record programs, the tree checkers.
- My programs that stand behind no claim of C1 to C4 were read for types but not all break-tested: `orbcheck.cpp` and `expcheck.py` (a check of the record of run K; 8-bit counts at most 31, 64-bit sums), `plantcheck.py`, `omega4.py`, `mosc_table.py`, `d4orbits.cpp`, `check_lists_bin.cpp`, the audit scripts.
- `hsearch2.cpp` and `hsearch6.cpp` were compared with `hsearch8.cpp` by reading (the same types and the same expressions for the parts they have); the break tests were made with `hsearch8` revision 2 and, for the thread count, with `hsearch6`.
- The arithmetic bounds of 2.3, 2.4 and 2.7 are arguments from the code with the largest values measured in the logs; I did not run the programs with instrumented range checks.
- The tests of Section 3.1 are single cases; a program that refuses one bad file may accept another.
- Compiler and machine: `g++` 13.3, `-O3 -march=native`, one machine. Undefined behaviour that happens to crash here (a block number out of range, a thread count of $-1$) may do something else elsewhere.
- Whether the mathematics of the bounds is right is not the subject of this document.

## 7. Files

`literature/integer-ranges-tests.zip` (44,413 bytes, 26 files, sha256 `7a6ea9cdcb929ef86fe833dd2278500d9397550ebe260b3c3a57a1eb9c21d9b6`): `rootcheck3.py` and its two logs; `leafcheck_inttest.py` and its log; `runs_table.py` and `runs_table.log`; the break-test scripts `bt_d4.sh`, `bt_threads.sh`, `bt_h8_ref.sh`, `bt_h8.sh`, `bt_misc.sh`, `bt_degen1.sh`, `bt_degen2.sh`, `bt_bb5v.sh` with their logs; `c3_bytecmp.sh` and `c3_empty.log`; `inventory.json` (the sha256 of every program of Section 1); `README.txt`. The scripts name the paths of my machine; the inputs are the published zips, the score table (made by `d3table`, 763,597,288 bytes, not in the shared folder) and the member lists built by the kits.

sha256 of the zips of Section 1, today:

- `literature/baseline-code-logs.zip`: `a8ae5957a703e3bbd3dbc45156e672c6f56b4120da3b2a9f6b41c346f77c6a00`
- `literature/d4list-shard-kit.zip`: `7271637eca54b79b3d7f75a8ceef192a06ccda12e4f78c2dd1ec8f490f6b6548`
- `literature/d4list-shard-kit-v2.zip`: `f081ee18d04117dea4f3406fe18fa7e0d2c4c1c63e1ea8c1d7846df47f058f0b`
- `literature/d4-lists-code-logs.zip`: `5aee663cbe8dbf53770b97c54d778bcea501c94e17d4ecc7ac1437ecb19dadd1`
- `literature/d4list-check-extra.zip`: `5f78eef8f853d8171d2e81917422e2244b44d51950edf2b1db69694e34615fac`
- `literature/rerun-d5-kit.zip`: `c008088a8cfee10b954f6591e7bc743f22c36f58d4e76d5250c8f5017e8469f8`
- `literature/yangsong97-levine-hat-bounds-22a8342.zip`: `1a8e76f52fc9e1b74569c48fa1ff26b4f1d3f9635ec6ee80342c729badce2be4`
- `literature/audit-17-48-code-logs.zip`: `f91155763a1b5f4e81c16f980c4780adc95f487ea41369c82cee285bc354714f`
- `literature/d5-engine-code-logs.zip`: `047f30ea5dae06b977212bcdb0624ea753f3b8d7baba4dd6484aa7fbcf11561e`
- `literature/hsearch6-kit.zip`: `c69bd85fd4143a91306cb3fd3f4cdfdefd63caf5635fe4943c0c371278091b59`
- `literature/hsearch8-kit-v2.zip`: `95835215a46a5cdeaec00166904a5760b39a8eed766ce78b874246397f4c3023`
- `literature/expcheck-runK.zip`: `5ea35e59d3e2277bb31714af49ca562d8fb89e2c02fb4a2474fa94bf8be95977`

## 8. Version 2: the second reading, its four remarks, and what it did not read

**The second reading** **[L]**: `solvers/literature-integer-ranges-reading.md` (solvers agent, sha256 `966d8699914e81ef6a319d87fea1f101f1730ec2a6eb882e15df08df007c2610`), of version 1 of this document. No correction. It read `d4bb.cpp` and `rgs.h` completely, `d4list.cpp` revision 2 in the lines of its arithmetic, and of `hsearch8.cpp` revision 2 the four tests and their multiplication; it confirmed the statements of 2.3, 2.4 and 2.7 that concern these lines. With a script of its own it recomputed the four rows of 4.1, the first row of 4.3 and the sums of 4.4 (156 logs), with expected numbers of level-3 partitions and roots from its own level-3 table: all equal.

**Its four remarks.** Tests: `v2_tests.sh` and its log, in `literature/integer-ranges-tests-2.zip` (7,915 bytes, 6 files, sha256 `789a34aaf6dc0e3601a20cb5291a57f6653791b4a15973b499ecd8a9e8061571`).

1. *`d4bb.cpp`, line 204: a word of the command line that is no known option is taken as the thread count.* Right **[C]**, and now tested **[T]** at $L=40$ (reference: threads 4, 17,984,631 nodes, 6,728 complete partitions):

   | command line after the root file | outcome |
   |---|---|
   | `40 4 -kernal` (misspelt), or `40 4 kernel` (no dash) | exit 0, "threads 0", 3,310 nodes (task generation only), 0 complete partitions, **the result line**: finding F5 by another way |
   | `40 -kernal 4` | exit 0, a complete run with 4 threads **without** the kernel rule ("kernel symmetry off"): the misspelt word is lost without a message |
   | `40 4 2` | the last number counts: "threads 2", the numbers of the reference |

   So F5 (Section 3.2) should read: a thread count of 0, *or a word that `atoi` reads as 0 after the thread count*, gives a result line without a search. `d4list` revision 1 has the same line (293) **[C]**; revision 2 refuses an unknown option **[T, version 1]**. In the runs: the four logs of 4.1 print "threads 4" and "kernel symmetry off" (three) or "on" (the run with `-kernel`), and the three logs of revision 1 in 4.3 print "threads 4, kernel symmetry on" **[L]**; the node counts are in the tables.
2. *Line 209: the test "the 30 cover words add up to $2^{64}-1$" alone does not prove that every field is 15.* Right. The test guards against a gross error in the table; the reason is the one that 2.3 gives first: of the two labels of a direction exactly one covers a given point. Now also computed **[T]**: the 30 words formed in Python from the definition of line 208 have the field sums 15, 15, …, 15 (16 fields); and field sums of 31 and 14 in two neighbouring fields would also add up to $2^{64}-1$, as the reader says.
3. *`d4bb` and `d4list` take the value and the orbit size of every root from the root file (F6).* Its table gives the same numbers of partitions and of orbits at the four thresholds of 4.1 and at $L=140$ (8,499,884 partitions, 3,608 roots) **[L]**. New, from my reading of its own audit (`literature/solvers-integer-ranges-level4-reading.md`) **[T]**: its level-3 table `d3_leaf.u16`, written by its program, equals my `d3_scores.bin` (`374f617f3049…`) minus 57,344 in all 190,899,322 entries. This replaces the limit of 5.1, where the equality with the solvers' table was taken from earlier documents. It remains true that no third program recomputed all entries from the definition; `rootcheck3.py` recomputes the values of the root lines.
4. *`shard_40_39.err` is not empty.* Right; version 1 says nothing about these files (the runbook of the kit says "nothing but progress lines on stderr"). **[T]**: of the 40 files `shard_40_*.err` in `literature/d4list-F4720-run.zip`, 39 are empty; `shard_40_39.err` has 799 bytes: 39 lines "task $N$ / 197311" with $N=5000,10000,\dots,195000$ and no other line. Why this shard alone **[C]**: `d4list.cpp` revision 2 prints the line after the task with index $i$ when $i+1$ is a multiple of 5,000 (line 273), and shard $s$ of 40 runs the tasks with $i\bmod40=s$ (line 266); $4999\bmod40=39$ and 5,000 is a multiple of 40, so every such task belongs to shard 39.

**What stands behind the part it did not read.**

- *The other 328 of the 484 logs.* **[T: `logs484.py`, written today, in the same zip]** They are: 16 logs of runs at level 5 in the other archives of `literature/runs/` (`hsearch6` at 4744 and 4746, `hsearch8` at 4742), and 312 logs in `literature/d5-engine-code-logs.zip`: 19 runs at level 4, 216 runs at level 5 (among them the two logs of the check of C2, and 172 logs at the threshold of the list run), 77 test logs. In these 328: largest $K$ 19 at level 5 and 13 at level 4; "bound violations", "penalty check failures", "split failures", "mismatches" 0 in every log; no root line with tasks run and no node; "unhandled terminals" nonzero in test logs only (sum 221,815). These are the numbers of 2.7 and 4.4. **Behind them stand two scripts of mine and nothing else**: `runs_table.py` (version 1) and `logs484.py` (new code, the same patterns for the log lines); both read only the published archives and anyone can run them. No second agent has read these logs. What rests on them: the check of C2 by my engine at $\tau=4760$, $\Gamma=224$, two logs (`logs/hsearch2_5_tau4760_g224.log`: 328,012 tasks, all run, 7,017,088 nodes, FOUND 0; `logs/hsearch6_5_tau4760_g224.log`: 480,657 tasks, all run, 6,773,560 nodes, FOUND 0; 291 roots, 136 closed at the root, largest $K$ 14 in both). At C2 my engine is a check beside the producer and the solvers' engine. The check of C4 rests on the 156 logs that were read.
- *The lines of `hsearch8.cpp` outside the four tests* (about 800 of 892). The statements marked [C] in 2.7 about them (keys of 4 bits per label with a refusal of more than 16 blocks; cover counts in 8 bits, at most 31; weights of the split bound in 16 bits, at most 961; level index in 8 bits) rest on (i) my own reading, the author's. (ii) Verifier 2 read the whole file, revision 2 (`d475ba4d…b21a`), against the description of the engine, and compiled and ran nothing; on integer sizes its report states the 128-bit products of the node test and of the complete partition (below $2^{127}$ for $K\le60$) and the 4-bit keys with the stop at 17 blocks in `mklist2` and `mklist3` **[L: `verification2/d5-engine-base-check.md`, sha256 `1876add7…9847`]**. So the 8-bit counts, the 16-bit weights and the level index have no second reader. (iii) What does not depend on a reading **[L: `runs_table.log`, part D]**: the self-check counters above, 0 in all 484 logs; in the list run, "all engine totals equal the independent exact values" for the 945,636 written lines (305,741 distinct partitions; log of `leafcheck.py`); and the result of the list run equal to the solvers' list, 1,161 orbits in both with the same exact values and stabiliser orders. (iv) No claim has `hsearch` as its producer.

**Not done for version 2.** No program was changed. The tests of remark 1 are single cases at $L=40$. Sections 1 to 7 were not read again.
