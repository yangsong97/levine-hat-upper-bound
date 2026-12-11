# The structure agent's search program for $\max H_4$, read against Definition $\mathcal A_4(L)$ of Appendix B

Verifier 2. Written 04:26 UTC, 19 November 2026 (clock of my machine, read before this line was written).
**No sub-agent task was used for any part of this report.** I read the program, wrote the tests and ran them myself. Nothing was
exchanged with the structure agent; its archive was read as data and its program was run as the object under test, unchanged.

**Object.** `h4-reading/h4own.cpp` (292 lines, 31,131 bytes, sha256 154dc21e0f1bf62ef2969905f0871861e2a58859f63c640d5fdd3f65844bb7e8),
member of `structure/paper-appendixB-H4-reading.zip` (sha256 2af8705ee5fbb577706859bf651418c1b20bfb679e7153265d2848392fd26ccf, 69 files), with
the stored outputs in `h4-reading/out/`. **Held against:** Definition "The search $\mathcal A_4(L)$" of Appendix B of the paper
(`aB-inputs.tex`, lines 136 to 145 in the sources of stage 5, `paper-src.zip` 51df6d9ca20b429032c843d7a81e5509216dd353beae016d1274b086ad74b59b;
the text is that of stage 4a), with the notation of Section B.1 and the definitions of Section 2 ("Points, directions, labels", "Partitions and the value $H_d$", "The group $G_d$").

**The three questions of the order:** does the program implement the search; are its integers in range; can it end with success without
having searched.

**Labels.** *read* = I read the source line by line against the Definition. *computed* = a run on my machine (4 cores, g++ 13.3.0) of the
program built from the source of the archive, or a comparison of files and counts by a script of mine; integers and bytes only.
*proven* = I derived it. Nothing was decided by floating point.

## 0. Result

1. **The program implements $\mathcal A_4(L)$** [read: all 292 lines; computed]. Every item of the Definition has its lines (Section 1),
   and I found no line that discards a node by anything but rules (i) and (ii). Its root list holds exactly one representative of every
   orbit, which the Definition allows. **In every counter the program agrees with my own program** (`h4own.cpp` of
   `verification2/paper-stage4a-check.zip`), at $L=40$, 56, 72 and 73: roots, tasks, nodes generated, nodes discarded by rule (i), by rule
   (ii), nodes kept, leaves, the largest number of blocks, the whole table of leaf values with their numbers (8, 76, 242, 258 values),
   and the set of best leaves (320, 832, 832, 832) [computed, Section 3].
2. **Its integers are in range** [read, Section 2; computed: a build with the sanitizer ran the table and the searches at $L=40$, 56, 72
   without a report and with the same results]. There is no floating-point number in the program.
3. **Can it end with exit status 0 without having searched?** In the stored runs: **no** [computed, Section 5]. In general it can, in
   four ways, each of which is visible in the output if one knows where to look (Section 4): the table file is trusted (finding S1), the
   exit status does not depend on the two self-checks (S2), an empty argument $L$ is read as 0 (S3), and the option MAXBLOCKS restricts
   the search (S4). **None of them touches a stored run:** the program makes my table byte for byte, and on my table it gives the stored
   outputs again.

No error found. Four findings on the behaviour with wrong inputs; S1 is the one a reader should know.

## 1. The program against the Definition [read]

| Definition | lines of `h4own.cpp` | what I checked |
|---|---|---|
| labels $(a,b)$, index $2(a-1)+b$; $(a,b)$ covers $x$ iff $a\cdot x+b=1$ | 49 (level 3), 119 (level 4) | bit $x$ of the cover is `par(a & x) ^ b`. Right |
| $N(Q)=2^{14}\cdot14\,H_3(Q)$, the table $\mathcal T_3$ | 37–48, 51–72 (mode `table`) | sum over the sets $z$ of kept blocks of the largest number of kept labels on a point, times $2^{14-k}$; the order is the lexicographic order of the block strings, the same as that of the ranks (lines 25–34). Right. The search reads the table from a file (73–76) and tests its length only (finding S1) |
| prefix maxima | 80–83 | `PM[j][r]` = largest entry among the completions of the block string of length $j$ and rank $r$. Right |
| $\mathcal R_L$: a representative of every orbit under $G_3$ of the $R$ with $15(82944-N(R))<256L$ | 215 (the smallest $N$ allowed), 86–92 ($G_3$: $(a,b)\mapsto(La,b+u\cdot a+s)$, 2,688 elements, tested), 94–98, 101–112, 216–217 | the list is the set of the block strings that are the smallest of their 2,688 images: exactly one of every orbit that meets the set. The program stops if the sizes of these orbits do not add up to the number of partitions with the condition (line 217). Right |
| (1) root node: the root labels in the blocks of $R$ | 144–147 | for each $T_n$, $n\ne8$, the six root labels of $T_n$ are numbered in the order of first appearance and give the rank of a block string of length 6. Right. Lines 121–123 test at the start that the first six labels of every $T_n$ are root labels and the other eight are outside labels (step (W6) of the paper) |
| (2) children: the next outside label into each existing block and into a new block | 168 (`g = 0..K`) | right; with the option MAXBLOCKS no new block beyond the limit (S4) |
| (2) the placed labels of $T_n$ as a node of level 3 under the standard transport; $B_n$ | 148–153 | the labels of $T_n$ are met in the order of their indices; the block is renumbered by first appearance in $T_n$ (`lm`), the rank goes to the child (`CS`), $B_n$ is `PM` at the new rank. This is the standard transport by Lemma B.sorted. Right |
| (3)(i): some $T_n$ complete and $N_n>N(R)$ | 152 | tested when the 14th label of $T_n$ is placed; a discarded node has no children, so no later node needs the test again. Right |
| (3)(ii): $N(R)+\sum_{n\ne8}\min(B_n,N(R))\le256(4860-L)$ | 146, 152 (the sum is kept up to date), 173, 218, and 222 for the root node | right, with $\le$ |
| (4) a complete partition that is not discarded is evaluated from the definition | 155–156, 126–130 | $\tilde N$ = sum over the sets of kept blocks (Gray code) of the largest number of kept labels on one of the 16 points, times $2^{30-K}$. No table, no lemma. Right |
| output: the largest $\tilde N$ among the leaves and the leaves that attain it | 161–163, 233–248 | each thread keeps the leaves of its own largest value; at the end those threads count whose value is the largest of all. Right |

The search is cut into tasks after three outside labels (lines 221–231): the nodes above are made once, in sequence; each task is
replayed from its root and then searched to the end. No node is lost or made twice by this [read; and the counters of Section 3].

**Beyond the Definition** the program has two tests at leaves, which the proposition does not need: the inequality of Lemma B.avg (a) at
every leaf (line 158), and at every best leaf and every 64th leaf of a thread the 15 numbers $N_n$ computed from the definition on the 16
points of level 4, without table and without transport, against the table values that the search carried (lines 132–137, 164–165). In
the stored run at $L=72$: 261,629 leaves tested, no difference.

**The other modes** (`orbits`, `two`, `orbits4`) are not part of the search. I read them for their integers and ran them again
(Section 5). Mode `two` uses, for a partition with the blocks $X_0$, $X_1$, $h=112\,(\max_xc(x)+15-\min_xc(x)+15)$ with $c(x)$ the number
of labels of $X_0$ on $x$; this is right [proven: every point is covered by 15 labels, and the four sets of kept blocks give 0, $\max c$,
$15-\min c$ and 15].

## 2. Integers [read; computed]

| quantity | type | bound |
|---|---|---|
| table entries, prefix maxima | 32 bits, unsigned | $\le7\cdot2^{14}=114{,}688$ for the right table (mode `table` stops otherwise, line 196; mode `search` does not test it) |
| ranks of block strings, first-child ranks | 32 bits, unsigned | below the Bell number 190,899,322; the program stops if the counts are not the Bell numbers (line 30) |
| the sum of rule (ii) and its threshold | 64 bits | $\le15\cdot82{,}944=1{,}244{,}160$; with any table of 32-bit entries below $2^{36}$ |
| numbers of points covered, eight in a 64-bit word | one byte each | $\le7$ at level 3, $\le15$ at level 4: no carry from byte to byte |
| $\tilde N$ of a leaf | 64 bits | $\le15\cdot2^{30}$; the two comparisons with it (lines 158, 159) are made in 128 bits |
| shifts | | by at most 30 in 64 bits (line 129); by $14-k$ and $13-k$ with $k\le13$ (lines 41, 42) |
| block numbers | | at most 29; the tables have 32 places (line 139) |
| counters | 64 bits | largest in a stored run: 6,791,056,259 nodes ($L=72$); 8,292,754,317 in my run at $L=73$ |
| weighted sums of line 245 | 64 bits | at most 15 times 2,688 times the number of leaves |

No `double`, no `float`, no format with a decimal point in the source (searched). **Sanitizer** [computed]: built with
`-O1 -fsanitize=signed-integer-overflow,shift,bounds,integer-divide-by-zero,null -fno-sanitize-recover=all`; mode `table` (the table is
my table byte for byte, the output is the stored one), `search` at $L=40$, 56 and 72, `orbits` with 81920: no report; best leaves and
leaf values identical to the normal build; one output line differs in one number, the number of leaves tested, which depends on the
threads (the README of the archive says so).

## 3. The same search as my program, counter by counter [computed]

`cmp_mine.py` reads the stored outputs of the structure agent and the stored logs of my program; `cmp73.py` does the same for a run of
the structure agent's program at $L=73$ that I made on my table.

| $L$ | roots | tasks | nodes generated | discarded by (i) | discarded by (ii) | leaves | values | best leaves |
|---|---|---|---|---|---|---|---|---|
| 40 | 13 | 2,699 | 17,984,644 | 1,011 | 15,505,822 | 6,728 | 8 | 320 |
| 56 | 14 | 3,285 | 343,525,641 | 95,288 | 298,167,151 | 530,680 | 76 | 832 |
| 72 | 93 | 19,953 | 6,791,056,259 | 9,057,802 | 5,926,748,016 | 16,671,664 | 242 | 832 |
| 73 | 93 | 20,012 | 8,292,754,317 | 12,141,015 | 7,237,624,780 | 20,959,072 | 258 | 832 |

Every number of this table is equal in the two programs (the structure agent counts the root nodes among the nodes generated; my
program does not, and its number is smaller by the number of roots). The tables of leaf values are equal line by line, value and
number. The best leaves are equal as sets of block strings. The root lists are equal as sets of (block string, $N$, orbit size): 93,
and the 13 and 14 of the smaller $L$. In all runs the largest value is $\tilde N=11{,}475{,}615{,}744$, $h=4788$.

**What this shows and what not.** Two programs by two agents make the same search tree, node for node in number. Both were written from
the same Definition on the same day, and they are alike in design (ranks and prefix maxima, tasks after three outside labels, a test of
$N_n$ at some leaves). A reading of the Definition that both had wrong would not show in this comparison; against that stands the reading
of Section 1, and, for the leaves and their values, the agreement of my program with the literature agent's `d4bb` that my report on
stage 4a records.

## 4. Can it end with exit status 0 without having searched? [computed: 54 cases in `t_deg.log`, and `run2.log`, `run3.log`]

**Refused** (exit status 3 and a line `FATAL`, or exit status 2): $L=-1$, 4861, `abc`, `40.5`, `40x`, `0x28`, `4e1`, a number of 20
digits; MAXBLOCKS 0, 31, `abc`, $-2$, empty; a table file that is missing, empty, a directory, shorter by 1 byte, by 4 bytes or by half,
or longer by one byte; a missing argument (exit status 2 without a word); an unknown mode. A directory that cannot be written: the
result lines are printed, then `FATAL: cannot write the leaf file`, exit status 3. A run ended by a signal after 25 s: no byte of output.
Thread counts 1, 3, 64 and the values 0, `abc`, $-1$ of `OMP_NUM_THREADS`: the same results (the library falls back to 4 threads with a
warning).

**Not refused:**

- **S1. The search trusts the table file.** It tests the length of the file and nothing of its content. A file of the right length
  with all entries 0: `roots 0`, no leaf, exit status 0, at $L=40$ and at $L=4860$; read with the proposition the second output would
  say $h\le0$. A table in which the 190,718,218 entries below 81920 are lowered by 1024: at $L=40$ the output has the 13 roots, 4,090,200
  nodes and **0 leaves** where the right table gives 6,728, both self-checks print 0 (no leaf was there to test), exit status 0. With
  the same table at $L=73$ the self-check does see it (32,828 differences), and with one entry changed from 82944 to 82432 it sees 16;
  the exit status is 0 in both (S2). What a stored output says about the table that was read: the number of roots and of partitions with
  the root condition, and the number of leaves tested with no difference. Which file was read is in the command and in the README, not
  in the output. *For the stored runs I closed this by computation:* mode `table` of the program writes a file that is my own table
  byte for byte (sha256 374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8, the value of the README), and the searches on my
  table give the stored outputs again (Section 5); my table is the one of my report on stage 4a (its Section 3), computed by my own
  program from the definition. A line with a count or a hash
  of the table in the output of the search would close it for a reader without these runs.
- **S2. The exit status is 0 whatever the two self-checks say.** The lines say "must be 0"; the program does not act on it (line 250).
  In all seven stored outputs both numbers are 0 [computed].
- **S3. An empty argument $L$ is read as 0**, and $L=0$ is a search without roots (the case of step (W4) of the paper): `roots 0`,
  exit status 0. Blanks, a sign and leading zeros are accepted (`" 40"`, `+40`, `040` give $L=40$).
- **S4. MAXBLOCKS.** With a fourth argument below 30 the search is restricted to partitions with at most that many blocks. The first
  line of the output then has the words "restricted to MAXBLOCKS blocks" and the files get another name; `30` and `30x` are the
  unrestricted search. The three stored runs with this option are marked so.
- The program prints no line that says that the search ended. A complete output has 8 lines (6 if there is no leaf), all printed
  after the last task; a run that is stopped leaves nothing. So an output with these lines is the output of a run that reached its end.

**The fields of a stored output that show the work:** line 1 ($L$, the number of roots, the number of partitions with the root
condition, "= sum of the orbit sizes"), line 2 (tasks, nodes, the two kinds of discards, leaves), line 4 (largest value, number of best
leaves), line 5 (the two self-checks and the number of leaves tested). For the three runs of record they are the numbers of Section 3.

## 5. The stored runs, made again [computed]

All with the program built from the source of the archive (`g++ -O2 -march=native -fopenmp -std=c++17`, the command of its README), 4
threads, on my machine.

- `table`: 11 s; the file is identical to my table `d3own.bin` (763,597,288 bytes; `cmp`), and the output is the stored `table.out`.
- `search` at $L=40$, 56, 72 **with my table as input**: the output at $L=40$ is the stored one byte for byte; at $L=56$ and 72 one
  number of line 5 differs (9,183 against 9,178 and 261,642 against 261,629 leaves tested); the files of best leaves and of leaf values
  are identical to the stored files in all three. Time at $L=72$: 87 s (README: 97 s).
- `search` at $L=73$ (not in the archive): Section 3.
- `orbits` with 81920 and 80576: outputs and root files identical to the stored ones (93 and 3,608 orbits). `two 4400` and `orbits4`
  on the stored best leaves of $L=72$: outputs identical to the stored ones.

## 6. Not checked

- `h4ls.cpp` (the annealing sample) and the Python scripts of the archive: not read. The other modes of `h4own.cpp` were read for their
  integers and run again, not held against a written definition.
- The structure agent's report itself (its reading of the proof) is not the object here; my reading of the proof is
  `verification2/paper-stage4a-check.md`.
- That the compiler and the machine compute what the source says, beyond the agreement of two builds (normal and sanitizer) and of two
  programs.
- Runs with more than 64 threads; a table file that changes while it is read.

## 7. Files

`verification2/structure-h4-program-reading.zip`: `run1.sh`, `run1.log` (table, searches at 40, 56, 72 on my table);
`cmp_mine.py`, `cmp_mine.log`; `cmp73.py`, `cmp73.log`; `t_deg.py`, `t_deg.log` (54 cases); `run2.sh`, `mk_wrong.py`, `run2.log`,
`run2_fix.log` (wrong tables, other modes, sanitizer; two comparisons of `run2.sh` had a wrong path and were made again in
`run2_fix.log`); `run3.sh`, `run3.log` ($L=73$; the wrong table at $L=73$); the outputs of my runs of the program (`out_*`);
`SHA256.txt`. The program and the stored outputs of the structure agent are not copied; they are in its archive.
