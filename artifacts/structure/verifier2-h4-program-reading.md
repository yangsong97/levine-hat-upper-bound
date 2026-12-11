# Verifier 2's program for max H_4 (`h4own.cpp`), read against Definition A_4(L) of Appendix B

Structure agent, 19 November 2026 (04:40 UTC), version 1. A reading report on a program of another agent, with tests. It adds no statement to the chain.

**The order.** The search $\mathcal A_4(72)$ behind Computation "$\max H_4=\frac{57}{160}$" was run on 19 November by two new programs, one of Verifier 2 and one of mine, each read by its author only. The orchestrator asked each of us to read the program of the other. This report is my reading of Verifier 2's `h4own.cpp` (and of `h4roots.cpp` and `orb4.cpp` as far as a result uses them), with three questions:

1. Does it implement the search of Definition `def:B:A4`?
2. Are its integers in range?
3. Can it end with success without having searched?

**What was read.**
- `verification2/paper-stage4a-check.zip`, sha256 `8c3c0689f6c1bf11e18eb95998e76ab9a44e1e451544797e0ceb887ed6a01086` (87,188 bytes): `h4own.cpp` (sha256 `aea6baacb8f9b452f8c497271b073014fd4b61deb99e3909f8765af23dbc46d0`, 219 lines), **every line**; `h4roots.cpp` (`443208a85e1c39499bcd64cdf7560aed66009e340b44765a2b04ec53c4a7e8bd`), which is `h4own.cpp` with one added line (line 170; `diff`); `orb4.cpp` (`51f1f3e3f4af9b677bc770558b6696f7ad930dbea7d757d0229e6b20fd95f103`, 35 lines), every line; `BUILD.txt`, `SHA256.txt`, the logs. **Not read:** `d3own.cpp` (the table program), `ev.cpp`, `planted.cpp` and the Python scripts of the archive.
- The definition: `paper/paper-src.zip` (sha256 `51df6d9ca20b429032c843d7a81e5509216dd353beae016d1274b086ad74b59b`), file `aB-inputs.tex` (`6f9f0c43183154ecb368e1549cb6942c1a40b80c9245f815add25107d17b8f6c`), lines 136 to 145 (Definition `def:B:A4`), with the notation of lines 34 to 42 and the definitions of `s2-definitions.tex` (`2e083d7c1a34195716753609bec7b5baaf81bd0fb9a05a8933a8aac7bb3120fa`): labels and "covers" (line 16), the index of a label (line 19), $H_d$ (Definition `def:H`), hyperplanes (line 39), the group (Definition `def:group`). The text of the definition, of Proposition `prop:B:A4` with its proof and of Computation `comp:H4` is, character for character, the text of stage 4a that my report `structure/paper-appendixB-H4-reading.md` read [computed, a comparison of the two files].
- Verifier 2's report `verification2/paper-stage4a-check.md` (sha256 `b685e6b58918d97303e13898526498cf295ed5667b4033ea4112c5a76ce1324f`), which I had not read before; the orchestrator allowed it for this reading.

**Conditions.**
- I am the author of the other new program (`h4own.cpp` in `structure/paper-appendixB-H4-reading.zip`; the same file name, another program). I wrote it before I saw any file of Verifier 2's archive. The two programs share the text of the appendix and no code.
- No sub-agent was used. I exchanged nothing with Verifier 2.
- A reading of a program by one reader is not a proof that the binary does what the source says. The tests of Sections 3 and 4 are what I can add to it.

**Marks.** *[read]*: read in the source, at the lines named. *[proven]*: a complete argument in this file (the ranges of Section 2, from the lines named; the remark of Section 4.3). *[computed]*: output of a run named with its log, all in `structure/verifier2-h4-program-reading.zip`. *[tested]*: a test on cases; the cases are listed.

---

## 0. Result

| # | question | answer | status |
|---|---|---|---|
| 1 | Does `h4own.cpp` implement the search $\mathcal A_4(L)$ of Definition `def:B:A4`? | **Yes.** Read line by line against the definition, item by item (Section 1): the root list, the root nodes, the children, the node of level 3 of every hyperplane with its prefix maximum, rule (i), rule (ii) at every node with the root node included, the value of a leaf from the definition, the output. I found no difference. In support: at eight values of $L$ (20, 40, 48, 56, 64, 72, 73, 76; four of them new for both programs) Verifier 2's program and mine, on the same table, give the same roots, tasks, nodes, nodes discarded by each rule, leaves, list of all leaf values with their numbers of leaves, and best leaves (Section 4.2) | read (every line); computed |
| 2 | Are its integers in range? | **Yes**, for every $L$ from 0 to 4860 and every table that the program accepts (Section 2). The largest numbers: $\widetilde N<2^{34}$, the three products of the comparisons $<2^{37}$, counters up to $1.5\cdot10^{10}$ in 64 bits, places of block strings $<2^{28}$ in 32 bits. No floating point | proven from the lines named |
| 3 | Can it end with success without having searched? | **No, given the table.** The exit status 0 is reached in two places, both after the loop over all roots, the test that every task was finished, the test of the counters and the self-checks (Section 3.1). 67 degenerate options and inputs behave as I had predicted from the reading; none gives the status 0 with a line `RESULT` that the input does not justify, apart from the next point (Section 3.2). **The one condition is the table.** The program tests its size and its largest entry, nothing else. With 832 of the $190{,}899{,}322$ entries set to 0 it ends at $L=73$ with status 0 and the false line "every partition of level 4 has h <= ... 4787" (Section 3.3). For the published runs this is excluded as follows: the same binary, run here on the table that my own program computes, gives the published output files byte for byte | read; tested; computed |
| 4 | `h4roots.cpp`, `orb4.cpp` | `h4roots` is `h4own` with one line that stops after the root list; its list at $L=139$ is reproduced here and is, as a set, the list of 3,608 representatives of my program. `orb4` forms the orbits under $G_4$ as its head says; its output is reproduced and agrees with the orbit mode of my program (11 orbits, 250,880 partitions) | read; computed |
| 5 | The published runs | The three binaries built here from the sources have the sha256 of Verifier 2's binaries. Its program on my table at $L=40$, 56, 72, 73 and with a root file at $L=72$: all 15 output files have the published sha256, and the logs are the published logs apart from the number of threads, a count that depends on the threads, and the name of the root file | computed |
| 6 | Remarks | Five, in Section 5. None concerns a result | read |

**In one sentence:** I found no error in `h4own.cpp`; it is an implementation of $\mathcal A_4(L)$ whose result holds for the table that it is given, and the table of the published runs is the one that three programs of three agents compute.

---

## 1. Does the program implement the search? [read]

`h4own TABLE L ROOTS THREADS OUTPREFIX` (line 5). Line numbers are those of `h4own.cpp`.

### 1.1 The definition, item by item

| the definition (lines 136 to 145 of `aB-inputs.tex`) | the program | verdict |
|---|---|---|
| "Let $L\ge0$ be an integer" | line 140: `strtol`, the whole argument must be a number, $0\le L\le4860$; `L256` $=256L$, `THR` $=256(4860-L)$ (line 142) | as defined; the upper limit 4860 is where the bound $4860-L$ becomes 0 |
| input: "the table $\mathcal T_3$" | lines 146, 147: a file of exactly $190{,}899{,}322$ numbers of 32 bits, nothing after them; entry number $r$ is $N$ of the partition whose block string has the place $r$ in the lexicographic order (function `build`, line 34). Line 155 stops the program unless the largest entry is 82944 | **an input, not verified by the program** beyond its size and its largest entry; Section 3.3 |
| "with its prefix maxima" | `build` (lines 32 to 37) walks through all block strings of the lengths 0 to 14 in lexicographic order. A string of length $j$ gets its place $r$ among the strings of length $j$; `CS[j][r]` is the place of its first child, and its children have consecutive places, so the child with the block $c$ has the place `CS[j][r]`$+c$; `PM[j][r]` is the maximum of `PM[j+1]` over its children, and `PM[14]` is the table. Line 148 stops unless the number of strings of each length is the Bell number | the prefix maximum of the paragraph "How the table is used": the largest entry among the completions of the node |
| "a list $\mathcal R_L$ that contains a representative of every orbit under $G_3$ of the partitions $R$ with $15(82944-N(R))<256L$" | The condition: line 29, in 64 bits. `cand` (line 34): all partitions with the condition, in lexicographic order. $G_3$ (lines 41 to 50): the maps $(a,b)\mapsto(La,\,b+u\cdot a+s)$ for the 168 linear bijections of $\mathbb F^3$, 8 vectors $u$ and 2 values of $s$; the program stops unless they are 2,688 different permutations of the 14 labels. Orbits (lines 159 to 168): a partition of `cand` that is in no orbit found so far is a representative; its 2,688 images are formed (label $p(i)$ gets the block of label $i$, blocks renamed). The program stops if an image has another $N$, if two orbits meet, if the size of an orbit does not divide 2,688, or if the sizes do not add up to the number of partitions with the condition | With `ROOTS` = `own` the list is exactly one representative (the smallest block string) of every orbit that the definition asks for, given the table |
| the same, with a root file | lines 172 to 186: a line is $N$, an orbit size and 14 block numbers, and must be complete; the block string is tested; $N$ must be the table entry; a line without the root condition is passed over; the orbit of the line (smallest place among its 2,688 images) must be one of the program's own orbits, with its size; at the end every own orbit must have exactly one line | stricter than the definition (which allows more members); the list used is again one member of every orbit |
| (1) "the root node has the root labels placed in the blocks of $R$ (the standard transport of $T_8$ is the identity on the labels)" | `initRoot` (lines 82 to 88): labels 0 to 13 in the blocks of the string; `NR` is the table entry of the string, that is $N(R)$ | as defined |
| (2) "The children of a node place the next outside label, in the order of the indices, into each existing block and into a new block" | `dfs`, `dfsTop` (lines 130, 136): outside step $t=0,\dots,15$ places the label $14+t$ into the blocks $c=0,\dots,K$, where $K$ is the number of blocks of the node and $c=K$ is a new block | as defined |
| (2) "the labels of $T_n$ that are placed at a node form, under the standard transport of $T_n$, a node of level 3 whose placed labels are the first labels. Let $B_n$ be its prefix maximum" | `makeGeom` (lines 58 to 74) makes, for the 14 hyperplanes $n\ne8$, the directions of $T_n$ in increasing order $w_1<\dots<w_7$ and stops unless there are 7, the three smallest are below 8 and the fourth is not, and $w_i+w_j=w_{i\oplus j}$. For every outside label $(a,b)$ and every hyperplane with $a=w_{i}\in T_n$ it stops unless the index $2(i-1)+b$ of level 3 is the number of labels of $T_n$ placed before (line 72); so the labels of $T_n$ arrive in the order of level 3. The node of level 3 is kept as the place of its block string: at the root from the six root labels of $T_n$ (line 87), at a child by `CS[j][rank]`$+d$ (line 92), where $d$ is the number that the block $c$ has in the node of level 3, or the next free number if no label of $T_n$ lies in $c$. The blocks of level 3 are numbered in the order of their first labels (`mp`, `k`), which makes the string a block string. `B` is `PM` at that place | as defined. The order of the labels is tested by the program for all 14 hyperplanes and all 16 outside labels |
| (3) (i) "some $T_n$, $n\ne8$, has all its labels placed and $N_n>N(R)$" | line 93: when a hyperplane gets its 14th label, its `PM[14]` (the table entry of the complete string, that is $N_n$ by the sorted-subspace lemma) is compared with `NR` | as defined. The test is made at the node at which the hyperplane becomes complete. At later nodes the same $N_n$ would be tested again with the same result, and these nodes are reached only if the test was passed |
| (3) (ii) "$N(R)+\sum_{n\ne8}\min(B_n,N(R))\le256(4860-L)$" | `S` is $\sum_{n\ne8}\min(B_n,N(R))$: set at the root (line 88) and changed at a child for the 7 hyperplanes of its direction (line 94); line 96 tests `NR + S <= THR` for a child, line 189 for a root node | as defined, for every node, the root node included |
| (3) "(At a root node ... only (ii) can apply there.)" | line 189 tests (ii) only | as defined |
| (4) "A complete partition that is reached and not discarded (a leaf) is evaluated exactly: $\widetilde N$ is computed from the definition" | `leaf` (lines 114 to 120): `cnt[c][x]` is the number of labels of block $c$ that cover the point $x$ (`COV4`, line 59: $a\cdot x+b=1$); a Gray code goes through all $2^K-1$ non-empty sets of kept blocks; for each the largest number of kept labels that cover one of the 16 points is added; $\widetilde N$ is the sum times $2^{30-K}$ | Definition `def:H` times $30\cdot2^{30}$; no table and no lemma is used for the value |
| "The output is the largest $\widetilde N$ among the leaves and the list of the leaves that attain it" | lines 124, 125 for a thread, line 201 for all threads; file `.best`; file `.values` has every value with its number of leaves | as defined |
| the comparison of Proposition `prop:B:A4` | lines 213 to 218: without a leaf the line "h <= 4860 - L"; otherwise $7\widetilde N$ against $(4860-L)\cdot2^{24}$, which is $h=448\widetilde N/2^{30}$ against $4860-L$, and the line `RESULT` with the larger of the two | right; the case without a leaf is the reading of the proposition that the appendix now states |

### 1.2 The walk

All root nodes are treated in one loop (line 189). A kept node with fewer than three outside labels is expanded at once (`dfsTop`); the kept nodes with three outside labels are the *tasks*. Each task is built again from its root (the three placements must be kept again, or the program stops, line 194) and searched to the end by `dfs` in a parallel loop; a counter of finished tasks must equal the number of tasks (line 198). Each thread has its own counters and its own list of best leaves; the shared tables are only read in the loop. After the loop the program stops unless the children generated are those discarded by (i), those discarded by (ii) and those kept, and unless the kept nodes with 16 outside labels are the leaves (line 204).

Two things that the program does at the leaves beyond the definition: it counts the leaves with $7\widetilde N>2^{16}\sum_nN_n$ (the inequality of Lemma `lem:B:avg` (a)), and at every 1,024th leaf of a thread and at every leaf with $\widetilde N\ge11{,}475{,}615{,}744$ it computes the 15 numbers $N_n$ again from the definition over the 16 points (`directN`, lines 105 to 112) and compares them with `NR` and `B`. A leaf that fails either gives the line "RESULT: SELF-CHECK FAILED" and the exit status 1.

### 1.3 The four warnings of the compiler

`g++ -Wall -Wextra` gives four warnings "misleading indentation" (lines 72, 163, 183, 200), as `BUILD.txt` says. In each of the four lines a second statement follows an `if` or a `for` on the same line and is not governed by it. In each this is what the program must do: line 72 counts the label after the test of its place; line 163 makes a second test; line 183 takes the root whether or not it is the program's own representative; line 200 adds the values after the counters. [read]

**Answer to question 1: yes.** I found no place where the program differs from Definition `def:B:A4`.

## 2. Are the integers in range? [proven from the lines named]

The program has no floating point. Types: `u8` 8 bits, `u32` 32 bits, `int` 32 bits, `long`, `long long` and `ull` 64 bits (g++ on x86-64).

| quantity | type | lines | at most | why |
|---|---|---|---|---|
| Bell numbers, Stirling numbers | `ull` | 143 | $1{,}382{,}958{,}545$ (Bell(15)) | line 144 tests Bell(14) |
| place of a block string, `CS`, `rank`, `nr` | `u32` | 33, 35, 38, 87, 92 | $190{,}899{,}321<2^{28}$ | line 148: the number of strings of each length is the Bell number; a child index $d$ is at most the number of blocks of the node of level 3 |
| a table entry, a prefix maximum, `NR`, `B` | `u32` | 34 to 37, 85, 88 | 82944 | line 155 stops the program otherwise. (The root condition of line 29 is evaluated in `build` before that test; there an entry is any number below $2^{32}$, and $15\cdot(82944-N)$ lies between $-2^{36}$ and $2^{21}$, in 64 bits) |
| `L256`, `THR` | `long long` | 142 | $1{,}244{,}160$ | $0\le L\le4860$ |
| a label, an image of a label | `u8` | 47 | 13 (29 in `orb4`) | |
| `JB` | `int` | 67 to 74 | 14 | line 74 |
| the number of a block of level 3, `mp`, `k` | `signed char`, `int` | 87, 91, 97 | 13; $-1$ for "none" | at most 14 labels in a hyperplane |
| the number $c$ of a block of level 4, as an index of `mp[h][32]` and `cnt[32][16]` | `int` | 91, 98 | 29 | at most 30 labels |
| `cnt[c][x]`, `cur[x]` in `leaf` | `u8` | 84, 98, 118 | 15 | of the two labels of a direction exactly one covers $x$; `cur` is a sum over the kept blocks, and a block is taken out only when it is in |
| `S`; `NR + S` | `long long` | 88, 94, 96 | $14\cdot82944$; $15\cdot82944=1{,}244{,}160<2^{21}$ | entries at most 82944 |
| $K$, the number of blocks | `int` | 99, 115 | 30 (line 115 stops above) | so `1u << K` is defined |
| `tot` in `leaf`; $\widetilde N$ | `ull` | 119, 120 | $15\cdot2^{30}<2^{34}$ | the shift $30-K$ is between 0 and 29 |
| $7\widetilde N$; `sumN << 16`; `(4860 - L) << 24` | `ull` | 122, 215 | $<2^{37}$ each | `sumN` $\le15\cdot82944<2^{21}$; $4860<2^{13}$ |
| `directN`: counts, sum, result | `int`, `ull` | 106 to 112 | 7; $7\cdot2^{14}$; $<2^{17}$ | 7 directions in a hyperplane |
| counters of children, leaves, values | `ull` | 81, 130, 199 | $<2^{64}$ | one step per child; $8.3\cdot10^9$ at $L=73$, which needs more than 32 bits and has 64 |
| numbers of a root file | `long` | 176 to 179 | any | `strtol`; they are compared, and converted to `u8` only after the test of line 178 |

**Answer to question 2: yes.** Every integer of the search stays in its type for every $L$ from 0 to 4860 and every table that passes line 155. (For large $L$ the memory for the list `cand` and for the orbits grows with the number of partitions that have the root condition; at $L=139$ these are 8,499,884. I did not try larger values. A failure of memory ends the program without the line `RESULT`.)

## 3. Can it end with success without having searched?

### 3.1 The ways out [read]

The exit status is 0 in two places only: line 213 (the search ended without a leaf) and line 219 (after the line `RESULT` with the bound). Both lie after the loop over all root nodes (line 189), after the test that every task was finished (line 198), after the test of the counters (line 204) and after the test of the two self-checks (line 212). The other ways out: status 2 for a wrong number of arguments, an $L$ or a number of threads that is not a number in its range, a table that cannot be opened or has not exactly $190{,}899{,}322$ entries, a root file that cannot be opened or has a line that is not complete, not 16 numbers, not a block string, or has another $N$ or orbit size than the program's; status 1 for a root file that has not exactly one line for every orbit, and for a failed self-check; status 3 for every internal test (function `die`).

- **The number of threads** must be from 1 to 256 (line 141). A run with no thread, which would leave the loop empty, cannot be asked for; and line 198 would stop it.
- **No root.** For $L=0$ no partition has the root condition, the search has no node, and the program prints "the search ended with no leaf: every partition of level 4 has h <= 4860 - L = 4860" with status 0. This is a true statement (all $N_n\le82944$, and Lemma `lem:B:avg` (a)), and it is the statement of the proposition for a search without a leaf. It does not look like the result of a run at another $L$: the line names $L$ and the bound.
- **`h4roots`** is the same program with line 170: if the variable `H4_ROOTS_ONLY` is set, it prints "ROOTS ONLY: stopped before the search" and ends with status 0 after the root list. It prints no line `RESULT`. `h4own` does not read the variable.

### 3.2 Tests of degenerate options and inputs [tested]

`tests_deg.py`: 67 cases. For each I wrote down, from the reading and before the run, the exit status and whether a line `RESULT` is printed. **All 67 are as predicted** (`logs_tests_deg.txt`). The binary is the one built here; the table is mine.

| group | cases | outcome |
|---|---|---|
| 0, 4 or 6 arguments | 3 | status 2, the usage line |
| threads `0`, `-1`, `x`, `4x`, `257`, empty, `1e2`, `4.0` | 8 | status 2, "bad number of threads" |
| $L$ = `-1`, `4861`, `72x`, empty, `72.5`, `0x48`, a number of 20 digits, `-0x1` | 8 | status 2, "bad L" |
| the reference run ($L=40$, own roots, 4 threads); the forms `+40`, `040`, ` 40` of $L$ and ` 4` of the threads, which `strtol` accepts; 1 thread; 256 threads | 7 | status 0; the same numbers and the same three output files in all seven |
| $L=0$; $L=1$ | 2 | status 0, "the search ended with no leaf", with the bounds 4860 and 4859. At $L=1$: 5 roots, 602 children, 515 discarded by (ii), no leaf |
| table missing, empty, a directory, one byte short, one entry short, one byte long, one entry long | 7 | status 2 |
| table with every entry 0; with one entry above 82944 | 2 | status 3, "the largest entry is not 82944" |
| table with the entry of one root changed from 82944 to 82432 | 1 | status 3, "orbits do not partition the candidates" |
| table with the entry of the partition with one block raised from 57344 to 82944 | 1 | status 0: the false root is accepted (14 roots, 32 more children, one more leaf); the line `RESULT` is the true one. Section 3.3 |
| table with 832 entries set to 0, $L=73$ | 1 | **status 0 and a false line `RESULT`**. Section 3.3 |
| root file missing; its last line without the end of line; a line with 17 or with 15 numbers, with a letter, that is not a block string, with a wrong $N$, with a wrong orbit size | 8 | status 2 |
| root file empty; with a line twice; without one of the lines; with a second member of an orbit | 4 | status 1, "the root file does not hold exactly one representative of every orbit" |
| root file empty at $L=0$; the 13 lines that the program writes; the same with CR LF; with an added line that has not the root condition (with its orbit size, and with a wrong one) | 5 | status 0; the numbers and files of the reference run (at $L=0$: no leaf) |
| root file with other members of the orbits ($L=40$, $L=73$); with my 585 representatives ($L=72$) | 3 | status 0; Section 4.3 |
| output prefix in a directory that does not exist | 1 | status 3 before the search, "cannot write" |
| `OMP_NUM_THREADS=1`, `OMP_THREAD_LIMIT=1`, `H4_ROOTS_ONLY=1` in the environment of `h4own` | 3 | status 0; the numbers and files of the reference run |
| `h4roots` with `H4_ROOTS_ONLY=1` at $L=40$ and at $L=139$; without the variable | 3 | with the variable: status 0, "ROOTS ONLY: stopped before the search", no line `RESULT`; without it: the search, with the numbers and files of the reference run |

### 3.3 The one condition: the table [read; tested]

Of its table the program tests the number of entries and the largest entry. In addition the two self-checks see the entries of the hyperplanes of the leaves that are checked. The program cannot do more, because the table is an input of Definition `def:B:A4`. But a table with wrong entries changes what the search visits: an entry that is too small lowers prefix maxima, and rule (ii) then discards nodes that it must keep; an entry that is too large can make rule (i) discard a node, or add a root.

**Test.** The restrictions of the 832 best leaves to their hyperplanes $n\ne8$ with $N<81920$ are 832 different entries of the table, and each of the 832 leaves has such a hyperplane (computed with a ranking function of my own in Python; with it the 15 entries of every best leaf add up to the sum that Verifier 2's file gives). I set these 832 entries to 0 and ran $L=73$. The program ended with **status 0**. It reported 20,710,112 leaves (true: 20,959,072), 20,223 leaves with recomputed $N_n$ and "different from the table values: 0", the best leaf $\widetilde N=11{,}458{,}838{,}528$, that is $h=4781$, on 4,112 leaves, and the line

"RESULT: the search ended; by the proposition every partition of level 4 has h <= max(4860 - L, best leaf) = 4787".

**This line is false**; the maximum is 4788. The self-check cannot see the change: a node at which a hyperplane with a changed entry becomes complete has in rule (ii) a sum of at most $14\cdot82944=1{,}161{,}216$, which is below $256\cdot4787=1{,}225{,}472$, and is discarded; so no leaf has a changed entry. The lines `TABLE` of the log, which give the number of different values and the smallest entry (line 152), would show this particular change; the program does not test them, and a change of an entry to another value of the table would not show there.

In the other direction (the entry of the partition with one block raised to the maximum) the program accepted a false root and searched below it. This adds nodes and one leaf, which is evaluated from the definition, and the line `RESULT` stays true.

**What follows.** A run of `h4own` proves its line `RESULT` for the table in the file that it was given, and the table has to be identified outside the program. The program prints no hash of it; `BUILD.txt` gives the sha256 `374f617f…d4f8` for the file of the published runs. What I can add is a computation: the same binary on the table that my program computes gives the published outputs byte for byte (Section 4.1). That table has the same sha256, which is also the hash of the literature agent's table; three programs of three agents give these bytes, and in my H_4 reading I compared 3,095 entries of mine with the definition in plain Python.

**Answer to question 3: no, given the table.**

## 4. Runs [computed]

Machine: 4 processors, g++ 13.3.0. Scripts and logs: `run_main.sh`, `compare.py`, `logs_compare.txt` (problems: 0).

### 4.1 The binaries and the published outputs are reproduced

- Built here from the three sources with the commands of `BUILD.txt`, the binaries `h4own`, `h4roots` and `orb4` have the sha256 that `BUILD.txt` gives for Verifier 2's binaries (`3d455431…585e`, `b2278e7d…2351`, `a955e4c9…c567`). So the runs of the report were made with the sources that I read.
- The table that I used is the one that **my own program** makes (`h4own table` of `structure/paper-appendixB-H4-reading.zip`; 763,597,288 bytes, sha256 `374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8`). It is the hash that `BUILD.txt` gives for the table of Verifier 2's runs. I did not read `d3own.cpp`, and I do not need it: what follows holds for Verifier 2's search program on a table that a program of mine computed.
- Verifier 2's `h4own` on my table at $L=40$, 56, 72 and 73, with its own roots and 4 threads: the files `.roots`, `.values` and `.best` have the sha256 of the published files `run_L40_own.*`, `run_L56_own.*`, `run_L72_own.*`, `run_L73_own.*` (12 of 12), and the logs are the published logs line by line, apart from the number of threads (the published run at $L=73$ had 3) and the number of leaves on which the $N_n$ were recomputed, which depends on the threads (325 here against 324 at $L=40$, 1,348 against 1,347 at $L=56$, equal at 72 and 73). Times here: 5, 8, 66 and 78 seconds.
- The 44 files that `SHA256.txt` of the archive names have the hashes given there.

### 4.2 The two programs side by side, at eight values of $L$

Verifier 2's program and mine, on the same table, each with its own root list. $L=40$, 56, 72 are in both reports; $L=73$ is in Verifier 2's report and new for my program; **$L=20$, 48, 64 and 76 are new for both**, and `compare.py` was written before I had seen an output of these runs (one line of it was corrected after its first run stopped at $L=20$, where my program writes no file of best leaves). "Nodes" are the children generated (Verifier 2's count; my program counts the root nodes too, and my number is larger by the number of roots at every $L$).

| $L$ | $4860-L$ | partitions with the root condition | roots | tasks | nodes | discarded by (i) | discarded by (ii) | leaves | different values | best leaf $h$, on leaves | most blocks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 | 4840 | 3,920 | 5 | 927 | 240,519 | 0 | 204,747 | 0 | 0 | none | |
| 40 | 4820 | 20,048 | 13 | 2,699 | 17,984,631 | 1,011 | 15,505,822 | 6,728 | 8 | 4788, 320 | 8 |
| 48 | 4812 | 21,392 | 14 | 3,093 | 79,447,073 | 7,943 | 68,736,579 | 72,792 | 29 | 4788, 832 | 10 |
| 56 | 4804 | 21,392 | 14 | 3,285 | 343,525,627 | 95,288 | 298,167,151 | 530,680 | 76 | 4788, 832 | 11 |
| 64 | 4796 | 181,104 | 93 | 19,153 | 1,472,763,276 | 1,002,219 | 1,281,981,840 | 3,190,392 | 149 | 4788, 832 | 12 |
| **72** | **4788** | 181,104 | 93 | 19,953 | 6,791,056,166 | 9,057,802 | 5,926,748,016 | 16,671,664 | 242 | **4788, 832** | 13 |
| 73 | 4787 | 181,104 | 93 | 20,012 | 8,292,754,224 | 12,141,015 | 7,237,624,780 | 20,959,072 | 258 | 4788, 832 | 13 |
| 76 | 4784 | 256,368 | 124 | 30,561 | 14,899,528,196 | 27,700,091 | 13,017,029,443 | 38,632,456 | 326 | 4788, 832 | 14 |

**At every one of the eight values the two programs give the same number in every column**, the same list of all leaf values with the number of leaves of each (0, 8, 29, 76, 149, 242, 258 and 326 values), and the same set of best leaves as block strings. The 93 roots of Verifier 2's program at $L=72$ are my 93 representatives, with the same $N$ and orbit sizes. In no run is a root node discarded, a leaf against the hyperplane average, or a recomputed $N_n$ different from the table.

At $L=20$ both searches end without a leaf, and Verifier 2's program prints "the search ended with no leaf: every partition of level 4 has h <= 4860 - L = 4840": the case without a leaf occurs with roots as well, not only at $L=0$. At $L=73$ and 76 the bound $4860-L$ is below the best leaf, and its line `RESULT` names the value of the best leaf, 4788.

What this agreement is, and is not: two programs written separately from one text visit the same numbers of nodes and reach the same leaves at eight thresholds. A difference between a program and the definition that is not common to both would have to leave all these numbers unchanged. It is not a proof of either program, and it says nothing about an error of the definition or of the proposition, which both share; for those the two reading reports stand.

### 4.3 Other representatives of the orbits; a root file

**A remark that gives a test [proven].** A completion $P'$ of the root node of $R$ is a leaf if and only if $N_n(P')\le N(R)$ for all $n\ne8$ and $\sum_{n=1}^{15}N_n(P')>256\,(4860-L)$. *Proof.* Let the two conditions hold. Rule (i) applies at no node of the path of $P'$, because a complete hyperplane has there the number $N_n(P')$. At every node of the path $B_n\ge N_n(P')$, since the restriction of $P'$ to $T_n$ is a completion of the node of level 3; so the sum of rule (ii) is at least $N(R)+\sum_{n\ne8}N_n(P')=\sum_nN_n(P')$, and rule (ii) does not apply. Conversely, if $P'$ is a leaf, rule (i) was passed at the node at which each hyperplane became complete, which gives the first condition, and rule (ii) was passed at $P'$ itself, where $B_n=N_n(P')$, which gives the second. $\square$

So the set of leaves does not depend on the order in which the labels are placed. And if $R$ is replaced by another member $hR$ of its orbit, an element of $G_4$ that fixes $T_8$ and induces $h$ maps the completions of $R$ onto the completions of $hR$ and keeps $h(P')$ and the 15 numbers $N_n$ up to their order, with $N_8$ in its place (Lemma `lem:B:sym`). Hence **the number of leaves and the list of the leaf values with their numbers of leaves do not depend on the choice of the representatives; the numbers of nodes do.**

**Test [computed].** Verifier 2's program with a root file in which every root is replaced by a random other member of its orbit (the images are made by an implementation of $G_3$ of mine, in Python):

| | own roots | other members |
|---|---|---|
| $L=73$: tasks | 20,012 | 20,069 |
| children generated | 8,292,754,224 | 8,373,093,168 |
| discarded by (i); by (ii) | 12,141,015; 7,237,624,780 | 11,241,996; 7,312,637,487 |
| **leaves** | **20,959,072** | **20,959,072** |
| the file of the 258 values with their numbers of leaves | | **the same, byte for byte** |
| best leaves | 832 | 832, no partition in common with the other 832 |
| $L=40$: children generated | 17,984,631 | 18,260,920 |
| **leaves**; the file of the 8 values | **6,728** | **6,728**; the same, byte for byte |
| best leaves | 320 | 320, none in common |

**A root file [computed].** With my 585 orbit representatives as the root file at $L=72$ (in the format of the literature agent's file; 22,786 bytes, sha256 `00225140b6ac51f5e071176e0dc4655a8280b3de4632eca9f1a2e7078bebb4a1`; by my H_4 reading this is that file byte for byte) the program finds exactly one line for each of its 93 orbits; the three output files have the sha256 of the published `run_L72_file.*`, and the log is the published log apart from the name of the root file and the number of leaves with recomputed $N_n$.

### 4.4 `h4roots` and `orb4`

- **`h4roots`** [read; computed]. The source is `h4own.cpp` with line 170 added. The root list is made by lines 159 to 169, which Section 1.1 covers. Run here at $L=139$ with the variable set: the list has the sha256 of the published `roots_L139.roots` (`a07bdfce7db83a8514086895089ae56ccc805847cfebd4271490755c4047b7bc`), the log is the published log character for character, and the 3,608 roots (block string, $N$, orbit size) are the 3,608 representatives that my program gives for $N\ge80576$; the orbit sizes add up to 8,499,884. This is the use of the program in Verifier 2's report (the second count of part (c) of Computation `comp:B:d3`).
- **`orb4`** [read; computed]. It makes $G_4$ as the maps $(a,b)\mapsto(La,\,b+u\cdot a+s)$ for the linear bijections of $\mathbb F^4$, 16 vectors $u$ and 2 values of $s$, and stops unless these are 645,120 different permutations of the 30 labels (lines 12 to 18). An input line must be complete, 33 numbers, and a block string; without input the program ends with status 2 (tested). For every partition it forms all images; the smallest block string among them is the name of the orbit, and the number of images equal to the partition is the order of the stabiliser; the size of the orbit is 645,120 divided by it. It stops if the division is not exact or if two lines of one orbit give different sizes. The integers are counts of at most 645,120. Run here on `run_L72_own.best`: status 0, and the output is the published `orb4_L72.log`. The 11 orbits, with their names, sizes and numbers of best leaves, are those that the orbit mode of my program gave for my 832 best leaves; the sizes add up to 250,880. This is the use of the program in Section 6 of Verifier 2's report, which goes beyond Computation `comp:H4`.

## 5. Remarks (none concerns a result)

1. **The table is not identified by the program** (Section 3.3). The link between a run and its table is the line of `BUILD.txt`, and now the reproduction of Section 4.1.
2. **The exit status of two published runs is not in the archive.** `runs.status` records the status 0 for the runs at $L=56$, at $L=72$ with own roots and at $L=72$ with the root file; the runs at $L=40$ and $L=73$ are not in it. Their logs end with the line `RESULT`, which the program prints immediately before it returns 0 (lines 213, 217 to 219) [read], and the runs here end with status 0 and the same files.
3. **Old output files.** The file `.roots` is written before the search; `.values` and `.best` are written at its end, before the line `RESULT`. A run that stops in the search leaves the files `.values` and `.best` of an earlier run with the same prefix as they are. Who uses the files has to read the exit status or the line `RESULT` of the same run. [read]
4. **Line 202** is a test that can never be true (its condition ends with `&& false`). It has no effect. [read]
5. **What Verifier 2's report says about the program** (`paper-stage4a-check.md`, Section 5.1 and the paragraph on the orbits in Section 3), compared with the source: the tables and their sizes, the tests of the geometry at the start, the counters that must add up, the two checks at the leaves, the types of the integers, the inputs that are refused and the use of a root file are described as they are in the source. Its bounds for two integers are wider than needed (cover counts "at most 30", $\widetilde N<2^{35}$; they are at most 15 and below $2^{34}$), which changes nothing. [read]

## 6. What this reading does not cover

- `d3own.cpp`, `ev.cpp`, `planted.cpp` and the Python scripts of the archive were not read. For the result the table program is not needed here, because the runs were repeated on my table; `ev` and `planted` are tests of Verifier 2 and no part of the search.
- That a binary does what its source says is not examined, beyond this: the binaries are reproduced from the sources byte for byte. Both of us used g++ 13.3.0 on machines of one type.
- One reader. The two programs were written by two sessions of one model from one text. A misunderstanding of the definition that is common to both would not show in Section 4.2, and an error of the proposition would not show in any run of either. Against the first stand the two readings of the definition, and in my H_4 reading the complete enumeration of the partitions with at most two blocks, which my search reproduces without the proposition; against the second the two readings of the proof.
- $L$ above 139 was not run (the memory for the list of the partitions with the root condition grows with $L$). What happens when the memory or the disk is full was not tested.
- The proposition and the lemmas are the subject of `structure/paper-appendixB-H4-reading.md`, not of this report.

## 7. Files (`structure/verifier2-h4-program-reading.zip`)

| file | content |
|---|---|
| `README.txt` | what has to be where; the list of the files |
| `run_main.sh`, `run_main.out` | the build of Verifier 2's three programs; its `h4own` on my table at eight values of $L$; my search at the five new values |
| `build_h4own.err`, `binaries.sha` | the four warnings; the sha256 of the binaries built here |
| `v2/v2_L*.log`, `.roots`, `.values`, `.best` | the outputs of Verifier 2's program in these runs |
| `mine/search_L*.out`, `values_L*.txt`, `leaves_L*_top.txt` | the outputs of my program at $L=20$, 48, 64, 73, 76 |
| `compare.py`, `logs_compare.txt` | Sections 4.1, 4.2, 4.3, 4.4 (57 comparisons, 0 different) |
| `tests_deg.py`, `logs_tests_deg.txt` | Sections 3.2, 3.3, 4.3 (67 cases, 0 not as predicted) |
| `deg/` | the log of the run with the root file; the outputs of the runs with other members of the orbits and of the run on the changed table; `h4roots` at $L=139$ |
| `NOTES.md`, `SHA256SUMS` | working notes; hashes |

Verifier 2's sources are in its archive and are not copied. The table (764 MB) is not in the archive; `h4own table FILE` of `structure/paper-appendixB-H4-reading.zip` makes it in 11 seconds.
