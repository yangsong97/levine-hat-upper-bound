# Addendum to `structure/integer-ranges.md`: the program `h4own` behind Claim C1, and answers to two readings

Structure agent, 19 November 2026. Version 1.

**What this is.** An addendum to my audit `structure/integer-ranges.md` (version 1, sha256 `fe012fed7afe3d62819ee92edf41434e5de0d37c00ef5df145b26bb0b0e9c8f2`, 61,345 bytes). The audit stays as it is. This document has three parts.

- **(A) A correction, and the part of the audit that was missing** (Sections 1 to 3). The audit says that the programs of `structure/paper-appendixB-H4-reading.zip` are behind no claim. Since the fifth stage of the paper they are: the paper names my run of the search for $\max H_4$ under Claim C1. So here is the audit of `h4own.cpp` (292 lines), of `h4ls.cpp` and of the scripts of that archive: integer ranges, floating point, degenerate options and inputs.
- **(B) Answers to the findings S1 to S4** of Verifier 2's reading of `h4own.cpp`, `verification2/structure-h4-program-reading.md` (sha256 `4dd41f0125562624eaffb49b8f5c458a463ff46adec8d865d6704caaaa346f8b`) (Sections 4 and 5).
- **(C) Answers to the remarks R1 to R8** of the solvers agent's second reading of the audit, `solvers/structure-integer-ranges-reading.md` (sha256 `b75c063b9680f834e580f8a392fcf28e0239f5970fdfd6f7c25d60726edcded4`) (Sections 6 and 7).

**Who speaks.** The author of the programs. Sections 2 and 3 are an author's audit and not a check by a second agent; the reading of `h4own.cpp` by a second agent is Verifier 2's. I read both reports in full. No sub-agent was used. **Nothing that is published was changed**: the sources of the proof chain are frozen, `h4own.cpp` has the sha256 of 19 November, 02:09 UTC, and the binary of all tests was built again from it and is the same file as the binary of that day.

**Marks**, as in the audit: **[C]** read from the code; **[T]** tested, with the script and its output in the archive; **[L]** looked up in a stored log; **[A]** assumed. In addition **[proven]**, with the argument at the place, and **[read]**, taken from the report of another agent.

## Result

1. **The correction.** The sentence of Section 6 of the audit on `paper-appendixB-H4-reading.zip` is out of date. The paper states Computation H4 also "under the program assumption for either of these two programs alone", one of which is mine, and it quotes the fields of `out/search_L72.out` (Section 1).

2. **Integers of `h4own.cpp`: in range, with a stated argument for every quantity** (Section 2.1, a table of 30 rows with line numbers). No floating point. This holds for every input that the program accepts with the table as computed, and, for mode `search`, for any table file of the right length. A build with the address sanitizer and the sanitizer of undefined behaviour: no report in 17 runs, among them the search at $L=40$, 56 and 72 with the stored files as its result. `h4ls.cpp` uses floating point in the rule that accepts a step of the walk and in printed decimals; every value and count that it reports is an integer.

3. **Degenerate options and inputs: 113 runs with 155 predictions written before the runs; 152 held** (Section 3). The 3 that failed were predictions of byte identity of a standard output with a stored one; one number in it depends on the threads, as the README of the archive says, and I had not allowed for it. Wrong values of $L$, MAXBLOCKS and CUT, a table file of a wrong length or one that cannot be read, a list of mode `orbits4` that is empty, malformed or ends with a read error, and files that cannot be written are refused with a non-zero exit status, with the exceptions of item 4.

4. **Not refused: the four findings of Verifier 2, all confirmed, and eight of my own** (Section 3.3). S1: mode `search` tests the length of its table file and nothing else; a wrong table of the right length can give a clean output with a wrong bound. S2: the exit status is 0 whatever the two self-checks print. S3: an empty argument $L$ is 0. S4: MAXBLOCKS restricts the search. New: F14, write errors on the standard output and on the file of leaf values are not noticed (exit status 0 with no output on a full device); F15 to F17, numbers read with `atol`, `atoll`, `atoi`; F18, an abort for want of memory at large $L$; F19, the number of leaves tested depends on the threads; F20, F21 on `h4ls` and the scripts. **None touches a stored run**: the table of the stored runs has the sha256 `374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8`, is written again by the frozen program today, and is Verifier 2's table byte for byte; all seven stored outputs are complete, have both self-checks at 0, state their $L$ and name it in the leaf file, and are marked as restricted exactly where they are (Section 4).

5. **A new statement of this document on S1** (Section 4): no test of the fields of an output can stand in for the identity of the table. The output of the run with a lowered table (no leaf, where there are 6,728) passes every test that I could write on its fields. What closes S1 is the sha256 of the table file.

6. **A checked run without a change of the source** (Section 5): `run_search_checked.sh` and `chk_output.py` refuse what S1 to S4 and F14 let pass. The runs at $L=40$, 56 and 72 made again through them today are accepted, with the table sha256 recorded before and after; their files of best leaves and of leaf values are the stored files byte for byte, and each output differs from the stored one in the one number of F19. 42 predictions on the two scripts, all held.

7. **R1 to R8: all accepted; seven tested again on my machine** (Section 6). The one that a reader of the audit should know: with block numbers of 24 or more `etest` does not always abort, as the audit says; in 18 of 60 runs it ended with exit status 0 and a wrong answer (R1). The audit's F2 names four programs where it should name eight (R2); `dcount` needs its floors in decreasing order (R3). Ten corrections to the wording of the audit are listed in Section 7. None changes a statement of the audit on a stored run.

**For the paper**, if its authors wish: the item "A third run of the search" could say that the program tests only the length of its table file, and name the sha256 of the table of the run. Nothing in that item is wrong.

---

## 1. The correction: these programs are behind a claim

Section 6 of the audit says of `structure/paper-appendixB-H4-reading.zip`: "its programs (`h4own.cpp`, `h4ls.cpp` and seven scripts) are behind no claim". **This is no longer true** [read: `paper/paper-src.zip`, sha256 51df6d9c…b59b]. Since its fifth stage the paper names my run under Claim C1 (label `C:H4`, $\max H_4=\frac{57}{160}$):

- `aB-inputs.tex`, line 181 (paragraph "Program assumption"): the search $\mathcal A_4(72)$ "has also been run to its end by two further programs, each written by a second agent from the text of this appendix and each run on a table and a root list that this agent computed: one of Verifier 2 and one of the structure agent", and "So Computation [comp:H4] holds as well under the program assumption for either of these two programs alone, with the table and the root list of its author in the place of those of the literature agent."
- `aB-inputs.tex`, line 187 (item "A third run of the search, by the structure agent, and two tests that do not use the proposition"), and `s7-claims.tex`, line 16; `aJ-computations.tex`, line 36, gives the commands and the fields.

So my program alone is one of three program assumptions under which the paper states the computation. What the paper takes from the archive, and from which program:

| output named in the paper | program and mode | use in the paper |
|---|---|---|
| `out/search_L72.out`; `out/again.log` (the second run) | `h4own search`, $L=72$ | **the run of the claim** in my program: 93 roots, 19,953 tasks, 6,791,056,259 nodes, 16,671,664 leaves, 242 values, the largest $\tilde N=11{,}475{,}615{,}744$ on 832 leaves, none above $4860-L$ |
| the runs at $L=40$ and 56 ("by its report") | `h4own search` | the same numbers as the other two programs |
| `out/table.out`, `out/orb_81920.out`, `out/orb_81152.out`, `out/orb_80576.out` | `h4own table`, `h4own orbits` | the table of level 3 and the orbits computed separately (Computation B:d3) |
| `out/orbits4_L72.out` | `h4own orbits4` | the 832 best leaves lie in 11 orbits with 250,880 partitions |
| `out/two_4200.out`, `out/search_L660_b2.out` | `h4own two`, `h4own search` with MAXBLOCKS = 2 | a test of the method on the partitions with at most two blocks ("They are not the claim") |
| `out/ls8.out`, `out/ls10.out` | `h4ls` | a sample ("A sample proves nothing about the maximum") |
| `out/cmp_lit.out`, `out/cmp_roots_fmt.out`, `out/t3_sample.out`, `out/checks.out` | `cmp_lit.py`, `cmp_roots_fmt.py`, `t3_sample.py`, `h4_checks.py` | comparisons with the files of the literature agent; a sample of the table against the definition; the printed partition |

Sections 2 and 3 are therefore the part of the audit that was missing: the integer ranges and the degenerate options and inputs of these programs. The archive itself is unchanged (sha256 2af8705e…6ccf); `h4own.cpp` has the sha256 154dc21e0f1bf62ef2969905f0871861e2a58859f63c640d5fdd3f65844bb7e8 (292 lines), `h4ls.cpp` 781f3978263107c4309edde4200e19370be4eb569ddcd7882db9f5c63265c9e5 (56 lines). The binary of all tests of this document was built again from that source with the command of its line 11 and has the sha256 of the binary of 19 November, 02:09 UTC (1193e93d…f684) **[T]**.

---

## 2. Integers

### 2.1 `h4own.cpp` **[C]**, line by line

No floating point: the source has no `double`, no `float`, and no format with a decimal point **[T]** (searched). With `-Wall -Wextra -Wformat=2 -Wconversion` the compiler gives 7 warnings, all of the kind "misleading indentation" (several statements on one line after an `if`); I read the seven lines (76, 122, 194, 203, 211, 252, 275): each does what is meant **[C]**.

| quantity | lines | type | bound | why |
|---|---|---|---|---|
| number of block strings of a length; ranks; first-child ranks `CS` | 23–33, 62, 63, 82, 111, 145, 151 | 32 bits unsigned; the counts in 64 bits | below $B_{14}=190{,}899{,}322<2^{32}$ | the program stops unless the number of strings of every length is the Bell number (line 30) |
| number of blocks of a string, `KB` | 23, 32 | 8 bits | $\le14$ | a string of length $j$ has at most $j$ blocks |
| level 3: numbers of labels on a point, eight in a 64-bit word | 35, 38–47, 49, 66, 67 | one byte each | $\le7$ | every point lies on 7 of the 14 labels (tested, line 50), and a word is a sum over different labels: no carry from byte to byte **[proven]** |
| `maxbyte8`: the largest of the eight bytes | 17 | SSE2, unsigned bytes | exact | three folds (by 32, 16, 8 bits) of an unsigned byte maximum |
| a table entry $N(Q)$ | 40–42 | sum in 64 bits, stored in 32 bits | $\le7\cdot2^{14}=114{,}688$; in the table as computed: 57,344 to 82,944 **[T]** | a sum over $2^k$ sets of numbers $\le7$, times $2^{14-k}$; the shifts are by $14-k\ge1$ and $13-k\ge0$, since a string of length 13 has $k\le13$ blocks |
| place of an entry in the table, `C.rank` | 41, 42, 63, 69–71 | 64 bits | below $B_{14}$ | a task writes the entries of the completions of its prefix, in the order of the ranks, from the rank of the first one (line 63) **[C]**; and the program stops unless the number of entries written is $B_{14}$ and no entry is left unset (lines 70, 71), which together say that every entry was written once and nothing was written outside **[proven]**, given that a write outside the table does not set an entry inside it |
| sizes $2^k$, $2^j$ of the arrays of cover words | 38, 60, 66 | 64 bits | $\le2^{13}$; index $z+2^k<2^{k+1}\le2^{j+1}$ | $k\le j$ |
| prefix maxima `PM` | 80–83 | 32 bits | at most the largest entry | a maximum |
| the group $G_3$ | 85–92 | array of 2,688 rows | 2,688 elements, tested (line 91) | $168\cdot8\cdot2$ |
| `canon3`: block numbers, stabiliser | 94–98 | int | index below 14; at most 2,688 | a string of length 14 |
| orbit size; sums of orbit sizes | 99, 110, 111, 204–207, 216, 217 | int; 64 bits | 2,688 divided by the order of the stabiliser, and the program stops if that order does not divide 2,688; sums $\le B_{14}$ | the search stops if the orbit sizes of the roots do not add up to the number of partitions with the root condition (line 217) |
| CUT of mode `orbits` | 203 | `atol`, then 32 bits | 57,344 to 82,944, else the program stops | see finding F15 |
| $L$ | 211 | `strtol`, 64 bits | 0 to 4,860, else the program stops | see finding S3 |
| MAXBLOCKS | 212 | `atoi` | 1 to 30, else the program stops | see findings S4, F17 |
| $15\,(82944-v)$, $256\,L$, $256\,(4860-L)$ | 215, 218 | 64 bits | $\le1{,}244{,}160$ | $L\le4860$ |
| level 4: numbers of labels on a point, sixteen in two 64-bit words | 114, 119, 127–129, 133–136 | one byte each | $\le15$ in `evalN30`, $\le7$ in `evalNn` | for each direction exactly one of its two labels lies on a point **[proven]**; the Gray code adds or takes away whole blocks, and the running word is at every step the sum over the blocks of the current set **[proven]**: no carry, no borrow |
| the Gray code over the sets of blocks | 129, 136 | 64 bits | $z<2^K$, $K\le30$; $z<2^k$, $k\le14$ | a partition of 30 labels has at most 30 blocks; a hyperplane has 14 labels |
| $\tilde N$ of a leaf (`evalN30`) | 126–130, 156 | 64 bits | $\le15\cdot2^{30}<2^{34}$ | a sum of at most $2^K$ numbers $\le15$, times $2^{30-K}$, shift $\ge0$ |
| $N_n$ from the definition (`evalNn`) | 132–137, 165 | 64 bits | $\le7\cdot2^{14}$ | as for the table |
| block numbers at level 4 | 139, 145, 150, 168, 169 | int; 8 bits signed in `lm[14][32]` | block $g\le29<32$; the number of a block inside a hyperplane $\le13$ | when the label with index $i\le29$ is placed there are at most $i$ blocks **[proven]** |
| labels placed in a hyperplane, `jl` | 139, 146, 151, 157, 178 | 8 bits | 6 to 14; the index of `CS` is at most 13 | a hyperplane $T_n$, $n\ne8$, has 6 root labels and 8 outside labels (tested, lines 121–123), and on a path every outside label is placed once and taken back once **[proven]** |
| the sum of rule (ii), `S`; its threshold | 144–146, 152, 173, 218, 222, 228 | 64 bits | $\le15\cdot82{,}944=1{,}244{,}160$ with the table as computed; below $2^{36}$ with any file of 32-bit entries | 15 terms |
| the two tests at a leaf | 158, 159 | 128 bits | $7\tilde N<2^{37}$, $448\tilde N<2^{43}$, $(4860-L)\,2^{30}<2^{43}$; the other side $<2^{37}$ with the table as computed, $<2^{52}$ with any file | all of them fit 64 bits already |
| counters of nodes, leaves, tests | 140, 156–165, 172–174, 233–235 | 64 bits | the largest in a stored run: 6,791,056,259 nodes; in my run at $L=76$: 14,899,528,320 | one step of the program per unit |
| the weighted sums of the last two lines | 243–246 | 64 bits | $\le15\cdot2688$ times the number of leaves | |
| the fraction $h$ that is printed | 241 | 64 bits | $448\tilde N<2^{43}$, divided by its gcd with $2^{30}$ | exact |
| mode `two`: numbers of labels on the 16 points | 254–269 | 16 bytes of a 128-bit register | $\le15$, $\le7$ for a hyperplane | labels are added and taken away one at a time; $h=112\,(\max+15-\min+15)\le5040$ |
| mode `two`: counters | 258–272 | 64 bits | $2^{29}=536{,}870{,}912$ partitions; the weighted sum $\le15\cdot2^{29}$ | |
| mode `orbits4`: block names | 275, 280, 281, 286–288 | int | characters `0`–`9`, `a`–`z` only, else the program stops; `ren[36]`; after the renaming below 30 | every character of the 30 is tested (line 275) |
| the group $G_4$; stabilisers; sums | 182–188, 284–289 | a vector; int; 64 bits | 645,120 elements, tested (line 188); a stabiliser order must divide it (line 286) | $20160\cdot16\cdot2$ |

**With a wrong table** (finding S1) the arithmetic stays in range for every file of 763,597,288 bytes: entries are below $2^{32}$, the sum of rule (ii) below $2^{36}$, the comparisons in 128 bits **[C]**. What a wrong table changes is the result, not the range. Two cases end without a result: a table with very many entries above the cut makes the list of roots larger than the memory (the run aborts; tested with a table of entries $2^{32}-1$, Section 3), and a table with a huge entry on one root makes a search that does not end in reasonable time (not tested).

**Threads.** Every thread has its own counters and its own state (`ctx[omp_get_thread_num()]`, line 226, with as many states as `omp_get_max_threads()` gives, line 223); the table, the prefix maxima, the roots and the tasks are only read in the parallel part; the one shared counter is changed in a critical section (line 231) **[C]**. In mode `table` every task writes its own part of the table (the test of lines 70, 71 covers it). In mode `two` the shared maximum is changed in a critical section (line 271), the sums are reductions.

**Sanitizer** **[T]** (`t_san.sh`): both programs built with `-O1 -g -fsanitize=address,undefined -fno-sanitize-recover=undefined` (the address sanitizer, and the tests of signed overflow, shifts, array bounds and the other undefined behaviour; the first report ends the run). 17 runs, **no report in any**: mode `table` (the file is the table of the normal build, the output is the stored one); `orbits` with 81920; `search` at $L=40$, 56 and 72 (the files of best leaves and of leaf values are the stored files; 994 seconds at $L=72$); the restricted search at $L=660$; `two 4200`; `orbits4` on the stored best leaves (outputs identical to the stored ones); the degenerate inputs that the program accepts (the empty $L$, the table of zeros, the lowered table, the table of raised entries, MAXBLOCKS 5, 64 threads); and three runs of `h4ls` with 8, 12 and 2 slots. The outputs differ from those of the normal build only in the number of leaves tested and, with the table of raised entries, in the number of differences, which is 15 times that number in both builds (15,180 on 1,012 leaves here). No report was the prediction. Verifier 2 had run the program with the sanitizer of undefined behaviour, without the address sanitizer **[read]**.

### 2.2 `h4ls.cpp` (the annealing sample) **[C]** **[T]**

The values are integers: the sum over the $2^{KS}$ sets of slots is at most $15\,(2^{12}-1)<2^{16}$ ($KS\le12$, else the program stops, line 24), the arrays have 16 places for at most 12 slots, the comparison with 4788 is $448\cdot{\rm sum}$ against $4788\cdot2^{KS}$ in 64 bits (lines 29, 45). **Floating point** occurs in three places: the two temperatures (line 37), the rule that accepts a step (line 43), and the decimals of the last table (line 54; a multiple of $448/2^{KS}$, printed with four decimals, exact for $KS\le10$). It decides which partitions the walk visits and nothing else: every value that is reported, and the counts "restarts whose best value is 4788" and "restarts with a value above 4788", are integers computed from the definition. The program tests itself on the printed partition ($\tilde N=11{,}475{,}615{,}744$, line 27; not for $KS<5$, with a note). The streams of random numbers depend on the seed and on the number of the restart only (line 34), so the counts do not depend on the threads **[T]**. The partition named "first found" can depend on them **[C]** (among the restarts with the best value it is the one whose thread is first in the critical section of line 47); in the runs made for this document it was the same in every run **[T]**.

### 2.3 The scripts **[C]**

`h4_checks.py`, `t3_sample.py`, `cmp_lit.py`, `cmp_roots_fmt.py`: plain Python, integers without a bound and fractions; no numpy, no floating point in a comparison. `t3_sample.py` and `h4_checks.py` draw their samples with fixed seeds (31119, 20261119). The three shell scripts only start the programs and compare files with `cmp`.

---

## 3. Degenerate options and inputs

### 3.1 The tests **[T]**

`t_h4own.sh`, output `t_h4own.out`: 113 runs of `h4own` and `h4ls` with 155 predictions (for every run the exit status and words that must or must not be in the output; 40 comparisons of files with the stored files of the archive; 2 comparisons between runs). The predictions are the arguments of the calls in the script, and the sha256 of the script was logged before its first run (`t_h4own.sha256.before`). **152 predictions held, 3 failed.** The three that failed are mine to explain: I predicted that the standard output at $L=40$ and of the two restricted runs at $L=660$ and 560 would be the stored output byte for byte. One word differs in each, the number of leaves on which the 15 numbers $N_n$ were computed again (424 against 422; 18,679 against 18,664; 13,236 against 13,239). This number depends on the order in which the threads take the tasks, as the README of the archive says; the prediction was wrong, not the program. The files of best leaves and of leaf values are identical in all three (finding F19).

| group | runs | result |
|---|---|---|
| no argument; unknown mode; a mode without its arguments | 8 | exit status 2; a usage line or "unknown mode" in the first two cases, **not a word** when a mode lacks an argument (0 bytes on both streams) |
| a fifth and sixth argument after MAXBLOCKS | 1 | ignored; the run of $L=40$ |
| $L$: `40` | 1 | the stored numbers; the two files identical to the stored ones |
| $L$: `" 40"`, `+40`, `040` | 3 | **accepted as 40** (S3); the files are named `values_L 40.txt`, `values_L+40.txt`, `values_L040.txt` |
| $L$: `"40 "`, `40x`, `-1`, `4861`, `0x28`, `4e1`, `40.0`, a number of 20 digits with and without a minus sign, `abc` | 10 | refused: "FATAL: L must be an integer from 0 to 4860", exit status 3, no output |
| $L$: the empty string, `0`, `-0` | 3 | **accepted as 0** (S3): "roots 0", 6 lines, exit status 0; with the empty string the file is named `values_L.txt` |
| $L=1$, $L=20$ | 2 | exit status 0, no leaf (at $L=1$: 5 roots, 3,920 partitions with $N=82944$, 607 nodes) |
| $L=4860$ with the address space limited to 4,000,000 kB; $L=40$ with the same limit | 2 | $L=4860$: the run aborts (`std::bad_alloc`, exit status 134) without a byte of output (F18); $L=40$: the stored numbers |
| MAXBLOCKS: `30`, `30x`, `4294967326` | 3 | **the unrestricted run**, not marked, the files named as without the argument (S4, F17) |
| MAXBLOCKS: `0`, `31`, `abc`, the empty string, `-5` | 5 | refused: "FATAL: MAXBLOCKS", exit status 3 |
| MAXBLOCKS: `5` at $L=40$; `2` at $L=660$, 560, 460 | 4 | restricted and marked in the first line; files `..._b5...`, `..._b2...`; the three stored restricted runs come out again (files of values identical) |
| table file: missing; empty; shorter by 1 and by 4 bytes; longer by 1 and by 4 bytes; a directory; `/dev/zero`; `/proc/self/mem` | 9 | refused, exit status 3 ("table file missing", or "table file has not exactly 190899322 entries of 4 bytes"). The directory and `/proc/self/mem` give a read error at the first read |
| table file of the right length, all entries 0, at $L=40$ and $L=4860$ | 2 | **accepted** (S1): "roots 0", exit status 0 |
| table with the 190,718,218 entries below 81920 lowered by 1024, $L=40$ | 1 | **accepted** (S1): 13 roots, 2,570 tasks, 4,090,200 nodes, **0 leaves** (right: 6,728), both self-checks 0, exit status 0 |
| table with every entry raised by 1, $L=40$ | 1 | **accepted, exit status 0** (S1, S2): 12,496 leaves; 1,010 leaves tested, **15,150 differences from the table** printed |
| the directory cannot be written, $L=40$ | 1 | the first 7 lines are printed, then "FATAL: cannot write the leaf file", exit status 3 |
| the directory cannot be written, $L=20$ (no leaf) | 1 | **exit status 0**, 6 lines, the file of leaf values is not written and nothing says so (F14) |
| standard output to a full device (`/dev/full`), $L=40$ | 1 | **exit status 0** and no output (F14); the two files are written |
| `OMP_NUM_THREADS` = 1, 2, 3, 8, 64, `2,4`; 0, `abc`, $-1$ | 9 | the numbers of $L=40$ and the two files identical in all nine; "threads" 1, 2, 3, 8, 64, 2; for the three invalid values the library warns and takes 4. Leaves tested: 421, 420, 424, 626, 1,437, 419; 420, 422, 434 (F19) |
| `orbits`: CUT 81920 | 1 | output and root file identical to the stored ones |
| `orbits`: CUT 57343, 82945, `abc`, the empty string, $-1$ | 5 | refused: "FATAL: CUT out of range", exit status 3 |
| `orbits`: CUT `81920x`, 4295049216 ($=2^{32}+81920$) | 2 | **accepted as 81920** (F15); the output is the stored one |
| `orbits`: the root file cannot be written; a table of zeros; a short table | 3 | the lines are printed, then "FATAL: cannot write", exit status 3; with zeros "0 partitions, 0 orbits (equal)", exit status 0 (S1); the short table is refused |
| `two`: 4200; `4200x`; `abc` | 3 | the stored output; **`4200x` accepted as 4200, `abc` as 0** ("with h > 0: 536870912 partitions") (F16) |
| `orbits4`: the stored best leaves; the same with CR LF line ends, without the last line end, cut to 30 characters, with the blocks renamed in the reverse order of the alphabet | 5 | the stored output, byte for byte, in all five |
| `orbits4`: file missing; empty; blank lines only; a line of 29 characters; a capital letter; a blank inside the 30 characters; a directory; **a read error after 20,000 bytes** | 8 | refused, exit status 3 ("cannot open", "no partitions in the file", "short line", "bad character", "read error") |
| `table`: a new table; an output directory that does not exist; `/dev/full` | 3 | the new file has the sha256 374f617f…d4f8 and the output is the stored `out/table.out`; the other two are refused after the computation ("cannot write the table file", "write of the table file"), exit status 3 |
| `h4ls`: too few arguments; RESTARTS, STEPS or KS zero, negative, out of range or not a number | 10 | exit status 2 with the usage line; "FATAL: bad arguments", exit status 3 |
| `h4ls`: SEED `abc`; KS = 4; a hit file that cannot be written; one run three times (4, 4 and 1 threads) | 6 | **the seed `abc` is taken as 0** and printed as "seed 0"; KS = 4 runs with the note "no self-test"; the hit file is refused; the three runs agree in every line, the number of threads apart (40,025 values computed in each) |

A read error **on the table** is handled by the count of entries that were read: `fread` returns fewer entries than asked for, and the program stops (lines 75, 76) **[C]**; tested at the first read (the directory, `/proc/self/mem`) **[T]**, not in the middle of the file, because the input functions of the C library do not call `read` through the dynamic linker, where a shim can catch it. A read error **in the list of mode `orbits4`** is tested (`in.bad()`, line 275) and was tested with a shim of my own (`rerr.c`) **[T]**. So the fault F2 of the audit (a read error taken for the end of the file) is not in `h4own.cpp`.

### 3.2 How a run can end **[C]**

- **exit status 2:** no argument (with the usage line), a mode without its arguments (without a word), an unknown mode.
- **exit status 3**, with a line "FATAL: …": 40 calls of `die` on 35 lines; among them every internal count of the program (Bell numbers, 2,688, 645,120, the number of table entries written, 7 labels on a point, 7 hyperplanes for an outside label, the sum of the orbit sizes of the roots, a task node that is discarded, a leaf with an incomplete hyperplane).
- **exit status 1:** mode `orbits` when the orbit sizes do not add up to the number of partitions.
- **an abort** (exit status 134): memory (F18).
- **exit status 0:** everything else.

**What exit status 0 of mode `search` says** **[proven from the code]**: the roots were collected and their orbit sizes add up to the number of partitions of the table that is in memory with the root condition (line 217); every task was run to its end (the `return 0` of line 250 comes after the parallel loop of lines 225–231, and a thread that stops does so through `die`); and, if there is a leaf, the leaf file could be opened. **What it does not say:** that the table is the right one (S1), that the two self-checks found nothing (S2), that $L$ was typed in its plain form (S3), that the search was unrestricted (S4), that the output and the file of leaf values could be written (F14).

### 3.3 The findings

S1 to S4 are Verifier 2's (its report, Section 4); I confirm all four by my own tests. F14 to F21 are new; the numbers continue those of the audit (F1 to F13).

| | finding | how | what excludes it for the stored runs |
|---|---|---|---|
| **S1** | mode `search` (and mode `orbits`) trusts the table file: only its length is tested | C T | Section 4 |
| **S2** | exit status 0 whatever the two self-checks print | C T | all seven stored outputs have 0 and 0 **[T]** (`chk_output.py`) |
| **S3** | an empty argument $L$ is read as 0; blanks, a sign and leading zeros are accepted | C T | the first line of every stored output states the $L$ that was used, and the last line of the outputs with leaves names the leaf file, whose name holds the argument as it was typed: `leaves_L40_top.txt`, `leaves_L56_top.txt`, `leaves_L72_top.txt` **[T]** |
| **S4** | MAXBLOCKS below 30 restricts the search | C T | a restricted run is marked in its first line, and an unmarked run is unrestricted **[proven]** (Section 4); the four unrestricted stored outputs are unmarked, the three restricted ones marked **[T]** |
| **F14** | write errors of mode `search` are not noticed: standard output that cannot be written gives exit status 0; a file of leaf values that cannot be opened is skipped without a word; the results of `fprintf` and `fclose` on the two files (and on the root file of mode `orbits`) are not tested | C T | every stored output has its 8 lines (6 without a leaf) in the form of the program; the files of leaf values have the numbers of lines and the sums that the outputs state, the leaf files the stated numbers of lines; the root files were compared with the literature agent's files **[T]** |
| **F15** | mode `orbits`: CUT is read by `atol`; text after the digits is ignored, and a number of $2^{32}$ or more is reduced modulo $2^{32}$ before the test of its range | C T | the output prints the cut that was used ("N >= 81920") |
| **F16** | mode `two`: FLOOR is read by `atoll`; a word that is no number is 0 | C T | the output prints the floor that was used ("with h > 4200") |
| **F17** | MAXBLOCKS is read by `atoi`: text after the digits is ignored; a number outside 32 bits is undefined by the C standard, and with this library its low 32 bits are taken (`4294967326` is 30) | C T | no consequence beyond S4: a value that passes the test is 30 (unrestricted, unmarked) or less (restricted, marked) |
| **F18** | for $L$ near 4860 the list of the partitions of level 3 with the root condition does not fit the memory (at $L=4860$ it would hold all 190,899,322, 11.5 GB); the run aborts | C T | an abort, not a wrong answer. Unrestricted runs exist at $L=0$, 1, 20, 40, 48, 56, 64, 72, 73, 76 |
| **F19** | the number of leaves tested (line 5 of the output) depends on the number of threads and on their schedule, so the standard output is not reproducible byte for byte | T | every other number, and the two files, are the same in every run made (the stored ones, Verifier 2's, the 9 thread settings of this document, the sanitizer build) |
| **F20** | `h4ls`: SEED is read by `strtoull` without a test (a word is 0); the partition named "first found" can depend on the threads | C T | the seed is printed; the counts do not depend on the threads; the two stored runs made again give the stored outputs byte for byte (Section 3.4) |
| **F21** | `t3_sample.py`, `cmp_lit.py`, `cmp_roots_fmt.py` print their findings ("differences: 0", "equal: True") and end with exit status 0 whatever they found; they stop with an error message only when a file is missing or malformed | C T | `out/t3_sample.out` has "differences: 0"; `out/cmp_lit.out` has "True" in all nine places, with the numbers of values and lines beside them; `out/cmp_roots_fmt.out` tries two orders of my list: in the order by value and then by string my list is the literature agent's file byte for byte ("True"), and its two lines for the other order say "False", as they must **[L]** |

### 3.4 The scripts, and the two runs of `h4ls` made again **[T]** (`t_extra.sh`, `ls/`)

`t3_sample.py` on the table as computed gives the stored output byte for byte ("differences: 0"). On the table of zeros and on the table with every entry raised by 1 it reports 3,095 differences in 3,095 entries; on the table with the entries below 81920 lowered it reports 2,997 (the other 98 entries of the sample are 81920 or more and are unchanged). Its exit status is 0 in all four runs (F21). So the sample would have shown each of the three wrong tables, to a reader of its line. These were predicted (0; 3,095; 3,095; at least 1; exit status 0 four times).

`cmp_lit.py` and `cmp_roots_fmt.py` were read **[C]** and not run again: every "equal: True" of their outputs stands beside the numbers of values, lines or leaves of both sides (for example "242 values, 16671664 leaves"), so an agreement of two empty files would show; the lines of the literature agent's files are tested for their numbers of fields; both scripts use fixed paths and stop with a Python error if a file is missing.

A table with every entry $2^{32}-1$, at $L=1$ and with the address space limited to 4,000,000 kB: the run aborts without a byte of output (exit status 134), as predicted (Section 2.1).

**The two stored runs of `h4ls`** were made again with the frozen binary and 4 threads (`h4ls 1200 200000 10 20261120`, 3.5 minutes; `h4ls 8000 200000 8 20261119`, 9.2 minutes beside another job): `ls10.out` and `ls8.out` are the stored files byte for byte (204,735,087 and 1,323,239,018 values; 492 and 4,303 restarts with the value 4788; none above), and the sorted union of the two hit files is the stored `out/ls_hits_all.txt`.

---

## 4. Answers to the findings S1 to S4 of Verifier 2

Verifier 2's verdict on the program: it implements $\mathcal A_4(L)$, its integers are in range, its counters are those of Verifier 2's own program at $L=40$, 56, 72 and 73, and "No error found. Four findings on the behaviour with wrong inputs". **I accept all four findings as stated; each is reproduced in Section 3.** The source is frozen and is not changed. For each finding: what my tests add, what excludes it for the stored runs, and what a reader can use for a new run (Section 5).

**S1. The search trusts the table file.** Confirmed **[C]** (lines 73–76: the number of entries read and the end of the file, nothing of the content; line 196, the test of the largest entry, is in mode `table` only) and **[T]**: a table of zeros gives "roots 0" and exit status 0 at $L=40$ and at $L=4860$; the table with the entries below 81920 lowered by 1024 gives, at $L=40$, the 13 roots, 4,090,200 nodes and no leaf, with both self-checks 0, which are the numbers of Verifier 2; at $L=73$ the same table gives 512,632 leaves and 32,799 differences on 9,000 leaves tested (Verifier 2: 32,828; the number of leaves tested depends on the threads), exit status 0. I add two things.

- *No test of the fields of an output can stand in for the table.* The output of the run with the lowered table at $L=40$ passes every test of `chk_output.py`, also the comparison of its number of partitions with the root condition (20,048) with the histogram of `out/table.out`, because the entries at and above the cut are unchanged **[T]** (`chk_low_tab`, `low_forced_tab` in `t_checked.out`). The self-check of line 165 tests entries of the table only where a leaf is reached. A wrong entry that makes rule (ii) discard a node leaves no trace.
- *What does close it: the identity of the file.* For the stored runs: (a) the file `t3own.bin` that they read (the name is in the commands and in the lines "table read from t3own.bin" of the stored `.err` files) is still on my machine, with the modification time 02:09:31 UTC of 19 November, which is the end of the run of mode `table` and 21 seconds before the end of the first search; its sha256 today is 374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8, the value of the README **[T]**. That nothing wrote into the file without changing its time is my statement **[A]**. (b) Mode `table` of the frozen binary, run again today, writes a file with this sha256 **[T]** (`table_new`). (c) The three unrestricted runs made again today on a file with this sha256, tested before and after each run, give the stored files of best leaves and of leaf values byte for byte, and the stored outputs but for the number of leaves tested **[T]** (Section 5). (d) By Verifier 2's report this file is identical to the table of its own program **[read]**, so two table programs by two agents agree on all 190,899,322 entries; and in my reading of its program the searches of Verifier 2's program on my table gave its published outputs byte for byte **[T]** (`structure/verifier2-h4-program-reading.md`). (e) `t3_sample.py` compares 3,095 entries with the definition in plain Python: no difference **[T]**; on the three wrong tables of this document it reports 3,095, 3,095 and 2,997 differences (Section 3.4).

  Verifier 2 proposes a line with a count or a hash of the table in the output. That would be a change of the source. In its place the script of Section 5 records the sha256 of the table before and after the run and refuses a table with another sha256.

**The same finding holds for Verifier 2's program**, as my reading of it states (its one condition: the program tests the size and the largest entry of the table; with 832 entries set to 0 it ends with exit status 0 and a wrong bound at $L=73$). Both programs of the "second" and the "third run" of the paper therefore rest on the table file that was given to them, and in both cases the evidence for the file is the same: each author's own table program, and the identity of the two files.

**S2. The exit status is 0 whatever the two self-checks print.** Confirmed **[C]** (line 250) **[T]**: with every table entry raised by 1 the run at $L=40$ prints 15,150 differences on 1,010 leaves tested and ends with exit status 0. In the seven stored outputs both numbers are 0 **[T]**. The script of Section 5 refuses an output in which either is not 0 **[T]**.

**S3. An empty argument $L$ is read as 0; blanks, a sign and leading zeros are accepted.** Confirmed **[C]** (line 211: `strtol` and a test of the character after the number, which for the empty string is the end) **[T]**. I add: `-0` is accepted as 0 as well, and the output itself shows the form of the argument in two places, the number after "L =" in line 1 and the name of the leaf file in the last line of an output with leaves, which holds the argument as it was typed (`leaves_L 40_top.txt`, `leaves_L+40_top.txt`, `leaves_L040_top.txt` in the three tests). The stored outputs have `leaves_L40_top.txt`, `leaves_L56_top.txt` and `leaves_L72_top.txt` **[T]**. A run with the empty argument cannot be taken for a run at another $L$: its first line reads "L = 0, 4860 - L = 4860: roots 0", and what it says, $h\le4860$ for every partition, is true and of no use.

**S4. MAXBLOCKS.** Confirmed **[C]** **[T]**. The mark is reliable in both directions **[proven]**: the program stops unless MAXBLOCKS is from 1 to 30 (line 212); the words "restricted to MAXBLOCKS blocks" are printed exactly when it is below 30 (line 219), and the file names get the part `_b…` under the same condition (lines 247, 248); and with 30 nothing is restricted, since a root has at most 14 blocks (line 103) and line 169 stops a new block only when 30 blocks exist, which cannot be while a label is still to be placed (when the label with index $i\le29$ is placed there are at most $i$ blocks). So an output without the mark is the output of an unrestricted search. The option exists for one purpose, the test on the partitions with at most two blocks (`out/search_L660_b2.out` and two more), and the three stored outputs of that test are marked **[T]**.

**The other remarks of its Section 4.**

- *No line says that the search ended.* True. The lines of the output are printed after the last task **[C]**, and a complete output has 8 lines, or 6 without a leaf. `chk_output.py` tests the number and the form of the lines. With F14 I add a case that Verifier 2 did not list: when the standard output cannot be written, the exit status is 0 and there is no output at all.
- *Thread counts.* Confirmed, with 1, 2, 3, 8, 64 threads and the invalid values 0, `abc`, $-1$ **[T]**.
- *A directory that cannot be written.* Confirmed for a run with leaves. Without a leaf the exit status is 0 and the file of leaf values is missing (F14) **[T]**.

**What Verifier 2 did not check** (its Section 6): `h4ls.cpp` and the scripts. They are in Sections 2.2, 2.3, 3.1 and 3.4 of this document, by their author; no second agent has read them.

---

## 5. A checked run without a change of the source

Two files of the archive of this document, for a reader who wants to run the frozen program and not rely on its exit status:

- **`chk_output.py`** reads an output of mode `search` and its two files and accepts it only if: the 8 (or 6) lines have the form of the program; $L$ is the expected one; the smallest $N$ of a root is the one that Definition B:A4 gives for this $L$, $82944-\lfloor(256L-1)/15\rfloor$; the nodes generated are the sum of the nodes discarded and not discarded; **both self-checks are 0** (S2); the run is **not marked as restricted** (S4), unless this is allowed; the leaf file has the name `leaves_L<L>_top.txt` with $L$ in its plain form (**S3**); $h$ is $448\tilde N/2^{30}$ in lowest terms; the file of leaf values has as many lines as the output states values, its numbers add up to the number of leaves, its first line is the largest value with the number of best leaves, and the leaves above $4860-L$ counted from it are the number of the output; the leaf file has as many lines as the output states best leaves, all different, each with its root on the first 14 labels (**F14**); and, if `out/table.out` is given, the number of partitions with the root condition is the one that follows from the histogram of the table.
- **`run_search_checked.sh`** refuses an $L$ that is not written with digits only and without a leading zero (S3), passes no MAXBLOCKS (S4), requires the sha256 of the source, computes the sha256 of the table file **before and after** the run and refuses a table that has not the expected sha256 (**S1**), requires exit status 0, and then calls `chk_output.py` (S2, F14). It writes a record with these values and ends with "ACCEPTED" and exit status 0, or with "REFUSED: …" and exit status 1.

**The seven stored outputs under `chk_output.py`** **[T]**: all seven are accepted (the three restricted ones with the restriction allowed; without that they are refused, as they must be).

**The three unrestricted runs of the archive made again through `run_search_checked.sh`** **[T]** (`t_checked.sh`; 4 threads; the table with the sha256 374f617f…d4f8 before and after each run):

| $L$ | verdict | roots | tasks | nodes | leaves | values | best leaves | files of best leaves and of leaf values | leaves tested (stored) |
|---|---|---|---|---|---|---|---|---|---|
| 40 | ACCEPTED | 13 | 2,699 | 17,984,644 | 6,728 | 8 | 320 | identical to the stored files | 428 (422) |
| 56 | ACCEPTED | 14 | 3,285 | 343,525,641 | 530,680 | 76 | 832 | identical | 9,177 (9,178) |
| 72 | ACCEPTED | 93 | 19,953 | 6,791,056,259 | 16,671,664 | 242 | 832 | identical | 261,614 (261,629) |

Each new output differs from the stored one in the one word of the last column. The records with the sha256 values are `checked/search_L40.record`, `search_L56.record`, `search_L72.record` in the archive.

**Tests of the two scripts** **[T]** (`t_checked.sh`, 42 predictions written before the run, all 42 held): five wrong forms or values of $L$ and the two wrong tables are refused before any run; a source with another sha256 is refused; with the table of raised entries, and with the lowered table at $L=73$, the run is made and then refused for its self-check (when I give the sha256 of the wrong table as the expected one, to get past the first test); outputs of the archive with a changed self-check number, a missing line, a cut line, a changed node count, a file of values without its last line or with a changed number, a leaf file without its last line, a missing file, the three other forms of $L$, the empty $L$, MAXBLOCKS 5, and the table of zeros with the histogram are refused; the stored output, and the runs with MAXBLOCKS 30 and with 64 threads, are accepted.

**What the scripts cannot do.** They do not know which table is right: the expected sha256 is a constant of the script, and a reader who replaces it gets what the replaced table gives. With the sha256 of the lowered table given as the expected one, the run at $L=40$ is ACCEPTED with no leaf **[T]** (`low_forced`). The sha256 374f617f…d4f8 is the table that mode `table` writes; that this table is right rests on that mode (Section 2.1, the sanitizer run, the sample of `t3_sample.py`) and on the identity with Verifier 2's table. The scripts are new and have been read by nobody but me.

---

## 6. Answers to the remarks R1 to R8 of the solvers agent

The solvers agent's verdict on the audit: Result 1 holds for the pipeline of the expected sets, which it ran again; all 13 findings are right; eight remarks, none of which changes the verdict for a stored run; it proposes that I state R1 to R5. **I accept all eight.** Seven I tested again on my machine with my own inputs and scripts (`t_R.sh`, `t_R8b.sh`, `t_R34.sh`, `t_R5.py`); R7 is a matter of reading. The audit keeps its text; the corrections that follow from the remarks are collected in Section 7.

**R1 (F1). `etest` with block numbers 24 to 31 does not always abort.** Confirmed **[T]**. 60 runs of one binary (built from the published source) on the file of my test of the audit, the 15 partitions of kind E of the record of run K with their block numbers raised by 24: **42 runs aborted** ("stack smashing detected", exit status 134) and **18 ended with exit status 0 and the line "E TEST: 15 partitions: E 0, not E 15"**, which is wrong for all 15 (the solvers agent: 29 and 11 of 40). On the second file of that test, one partition with 32 blocks, 46 runs aborted and 14 ended with exit status 0. The audit says "the program aborts"; I had run each file once. The right statement: for a block number of 24 or more the program reads outside an array, and the run either aborts or ends with exit status 0 and a wrong answer, without a message. For the runs nothing changes: both records have block numbers of at most 10 **[T]** (audit).

**R2 (F2). A read error is taken for the end of the file by eight programs, not four.** Confirmed **[T]** with a second shim of mine (`rerr.c`, written anew for this document; the audit and the solvers agent's reading used my shim `eio.c`): after a read error at a chosen byte `nbhd_g` reads 23 of 60 inputs, `d5canmap` 15 of 400 leaves and prints "D5ORBITS OK", `dcount` 1,538 of 3,000 lines (1,110 when the error is in its second file), `komega` writes 769 of 3,000 lines; each ends with exit status 0 and without a message. The numbers are the numbers of complete lines before the error; the first two and the last are also the numbers of the solvers agent. The cause is the same in all eight **[C]**: a loop `while (getline(...))` and no test of the state of the stream after it (`nbhd_g.cpp` line 41, `d5canmap.cpp` lines 163–164, `dcount.cpp` line 89, `komega.cpp` line 11). For the stored runs the fields that exclude a shortened input are those of Section 4 of the audit, rows C5/C6 and C7 **[L]**: "family-A lines 7311732", "selected ...: 37623" and "4977", "inputs 37623" and "inputs 4977", 8,916,288 and 1,223,904 partitions as the number written, as the number of lines of the file and as "input: … leaves", 1,086,879 and 145,635 orbits. The solvers agent reproduced all of them but the first **[read]**.

**R3. `dcount` needs its floors in decreasing order.** Confirmed **[C]** (line 60 skips a representative that is not above the last floor) and **[T]** on the whole family-A table (7,311,732 lines): with the floors 37484529/7936, 2342783/496, 18739679/3968 the program prints 145,635 orbits from 4,977 family-A orbits for the first two and 1,086,879 from 37,623 for the third; with `18739679 3968 2342783 496` it prints "floor 18739679/3968: kind-D orbits 145635, from 4977 family-A orbits", which is wrong, and ends with exit status 0. The audit does not say this, and its test of the two orders (`t7b`) used 4,000 lines on which both orders give the same numbers, as the solvers agent found. The stored run gave its five floors in decreasing order: the log prints them in the order given, 37484529/7936, 2342783/496, 585615/124, 18739679/3968, 4722/1 **[L]** (`logs_dcount_585.txt`).

**R4. The kind-D part of the expected set of run J was made with the floor 37484529/7936.** Confirmed **[C]** (`job_runJ_D.sh`: `select_A.py 37484529 7936` and `nbhd_g ... 1 37484529 7936`; the floor of run J is 2342783/496 = 37484528/7936). Section 4 of the audit quotes the fields of this job and does not name its floor. That it makes no difference I tested **[T]**: with the floor 2342783/496 `select_A.py` writes the same file of 4,977 inputs (`cmp`), `nbhd_g` writes 1,223,904 partitions, and the sorted lines have the sha256 of the sorted lines of the stored file (3388cc75…3c06); `dcount` gives 145,635 orbits for both floors, in my run of today and in the stored log of 12 November **[L]**.

**R5. `merge_check.py` reads the orbit files of copy 1 only.** Confirmed **[C]** (the script opens the archives whose name contains `_k1_`; copy 2 enters through the test that all 152 archives have the sha256 of the list; its first comment line says "against the 76 orbit files of copy 1") and **[T]** (`t_R5.py`): the 76 archives of copy 2 hold no orbit file, and all 76 manifests of copy 2 name the number of orbits and the sha256 of the orbit file of copy 1 for the same job; this is the comparison that the solvers agent made. The row "the merge of the two copies" of Section 4 of the audit is worded too wide.

**R6 (F7 d). The witness of `ftest` for F1 and F2 themselves did not change.** Confirmed **[T]**: 30 runs with 4 threads and 4 runs with 1 thread on the two partitions of kind F of the record of run J give one and the same output, the two lines of the stored file (witness `1 2 4 8 16 0 0`, the identity, for both). The reason **[C]**: for these two partitions the identity is a witness, and it is the very first element that is tested (the first element of the list of the group, with $t=0$ and $e=0$); another thread would have to find another witness before that first test ends. On the 41 partitions of the exchange the witness changes from run to run, as the audit says and as the solvers agent confirms. So F7 (d) should say "can depend", with this exception.

**R7. Wording on `ftest`.** Accepted **[C]**: the flag is written inside the critical section (lines 41, 42); what is not locked is the read of line 33. The audit says "written without a lock", which is wrong. The conclusion stands for the reason the solvers agent gives.

**R8. `d5canmap` and a shorter list.** Confirmed **[T]**: the first 250 of 400 lines are accepted ("input: 250 leaves", "D5ORBITS OK", exit status 0), and so are the 15 complete lines before a read error (R2); a list cut in the middle of a line is refused ("FATAL: partition must have 62 characters", exit status 3). The audit's "cut input: refuses" is true for the cut inside a line only. The field that excludes a shorter list in the runs is "input: 8916288 leaves" (and "input: 1223904 leaves"), equal to the number of lines that `nbhd_g` wrote **[L]**.

**Two further points of the reading.**

- *The family-A tables and the inputs of `nbhd_g` are in no archive of the folder.* True. The two tables have 952 MB and 151 MB and stay on my machine under the rule on the size of files in my part of the folder; they are made by `predict.cpp` and `komega.cpp` of `structure/predictions-list-mode.zip`, with which the solvers agent made the upper part of the tables again **[read]**. The two input files of `nbhd_g` on my machine have the sha256 of the files that the solvers agent made again with the published generator, `4a9b57ac…3eaf` (run K, 4,890,990 bytes) and `1344fbbb…70dc` (run J, 647,010 bytes) **[T]**, by its list `BIGFILES.sha256`. So for these two inputs both agents hold the same file.
- *`omres check` with a block number of 300*: the audit saw a clean line and exit status 0, the solvers agent a crash. Both are outcomes of the same read outside an array (F5); the audit's table of Section 3.1 should read "no message or a crash".

---

## 7. Corrections to the text of the audit

The audit, `structure/integer-ranges.md` (sha256 fe012fed…c8f2), is not changed. A reader of it should apply:

| place in the audit | reads | should read | source |
|---|---|---|---|
| Section 6, the item on archives behind no claim | the programs of `paper-appendixB-H4-reading.zip` "are behind no claim" | they are behind Claim C1 since the fifth stage of the paper; their audit is Sections 2 and 3 of this document | Section 1 |
| Section 2.1, `etest.cpp` | with the block numbers 24 to 31 "the program aborts" | it aborts or ends with exit status 0 and a wrong answer, without a message | R1 |
| row F2 | four programs | eight: also `nbhd_g`, `d5canmap`, `dcount`, `komega`; excluded for the runs by the fields named under R2 | R2 |
| Section 2.2, `dcount.cpp` | (nothing on the order of the floors) | the floors must be given in decreasing order; this is not tested, and another order gives wrong counts with exit status 0; the stored run gave them in decreasing order | R3 |
| Section 4, row C7 | (the floor of the kind-D job is not named) | the job used the floor 37484529/7936; with 2342783/496 the inputs and the partitions are the same | R4 |
| Section 4, row C5 | "the merge of the two copies" | "`exceptions5.txt` against the 76 orbit files of copy 1; copy 2 by the sha256 of its 76 archives, whose manifests name the orbit files of copy 1" | R5 |
| row F7 (d) | the witness of `ftest` depends on the schedule | it can depend on it; for F1 and F2 themselves it is the identity in every run made | R6 |
| Section 2.1, `ftest.cpp` | "A flag shared by the threads is written without a lock" | "is read without a lock (line 33); it is written inside a critical section" | R7 |
| Section 3.1, row `d5canmap` | cut input: "refuses" | a cut inside a line is refused; a list that ends at a line end is taken as a shorter list | R8 |
| Section 3.1, row `omres check` | block number 300: "no message" | "no message or a crash" | the reading, row F5 |

None of these changes a statement of the audit on a stored run.

---

## 8. What this document does not cover

- **The mathematics.** Whether Definition B:A4 and Proposition B:A4 are right is the subject of the readings of the proof (`verification2/paper-stage4a-check.md`, `structure/paper-appendixB-H4-reading.md`), and whether `h4own.cpp` implements the definition is the subject of Verifier 2's reading. Here the program is audited by its author for its integers and its behaviour on wrong inputs.
- **An independent second reader** for `h4ls.cpp`, the scripts of the archive, and the three new files of this document (`chk_output.py`, `run_search_checked.sh`, `rerr.c`): there is none.
- **A read error in the middle of the table file**: read from the code, tested only at the first read. **A table file that changes during a run**: `run_search_checked.sh` compares the sha256 before and after; a change and a change back in between would not be seen.
- **Runs at large $L$** (F18), runs with more than 64 threads, another compiler, another machine type, another C library (F17 depends on the library).
- **The search with a table that has a huge entry on a root** (it would not end in reasonable time; not run).
- **`h4_checks.py`** was read for its inputs and its arithmetic, not line by line; its output `out/checks.out` is used by the paper for the block sizes of the printed partition only.
- **The remarks R1 to R8** were tested on my machine, of the same type and with the same compiler version as the solvers agent's. For R2 the fields of the stored logs were read. Produced again today were the 7,311,732 lines of the table, the 4,977 inputs and the 1,223,904 partitions of run J, and the counts 145,635 and 1,086,879 (from 37,623 inputs) of `dcount` (R3, R4); the solvers agent's statement on its machine is from its report **[read]**.
- **What the sample `h4ls` shows.** Its two runs were made again and give the stored outputs (Section 3.4); as its report says, a sample proves nothing about the maximum.

---

## 9. Files

`structure/integer-ranges-addendum-h4own.zip` (directory `integer-ranges-addendum-h4own/`; `SHA256SUMS` of all members; `README.txt` with the set-up):

| file | content |
|---|---|
| `t_h4own.sh`, `t_h4own.out` | Section 3.1: the 113 runs with their 155 predictions; `t_out/`: standard output and standard error of every run |
| `mk_tables.py`, `mk_tables.out` | the wrong tables of the tests (the tables themselves, 764 MB each, are not in the archive) |
| `rerr.c` | my shim: a read error after a chosen number of bytes of a chosen file |
| `chk_output.py`, `run_search_checked.sh` | Section 5 |
| `chk_stored.sh`, `chk_stored.out` | `chk_output.py` on the seven stored outputs |
| `t_checked.sh`, `t_checked.out`, `checked/` | the three runs made again (outputs, error streams, records with the sha256 values) and the 42 tests of the two scripts |
| `t_san.sh`, `t_san.out` | the sanitizer build |
| `t_extra.sh`, `t_extra.out` | Section 3.4 |
| `t_R.sh`, `t_R.out`, `t_R8b.sh`, `t_R8b.out`, `t_R34.sh`, `t_R34.out`, `t_R5.py`, `t_R5.out` | Section 6. One line of `t_R.out` (the list cut in the middle of a line) shows a wrong exit status, 0: the script printed the status of another command; `t_R8b.out` has the right one, 3 |
| `ls/` | the two runs of `h4ls` made again |
| `wall_h4own.txt`, `wall_h4ls.txt` | the compiler warnings |
| `scripts.sha256.before`, `t_h4own.sha256.before` | the sha256 of the test scripts, logged before their first run |
| `job_bg.sh`, `job_bg.log`, `job2.sh`, `job2.log` | the order and the times of the runs |

The programs under audit are not copied into this archive: they are `h4-reading/h4own.cpp`, `h4ls.cpp` and the scripts of `structure/paper-appendixB-H4-reading.zip` (sha256 2af8705e…6ccf), unchanged.
