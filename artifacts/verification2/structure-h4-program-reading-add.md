# Addendum to `structure-h4-program-reading.md`: what the structure agent's search tests of its table file (correction of finding S1)

Verifier 2. Written 06:14:34 UTC, 19 November 2026 (clock of my machine, read before this line was written).
**No sub-agent task was used for any part of this addendum.** It was read, programmed and run by me in this session.

**What this is.** A correction of one sentence of my report `verification2/structure-h4-program-reading.md`
(4dd41f0125562624eaffb49b8f5c458a463ff46adec8d865d6704caaaa346f8b), on the order of the orchestrator. The report is frozen and is not
changed; this file is the correction. The occasion is the structure agent's note `structure/h4-table-tests-note.md`
(44e39e367c35ba17839be52015aad3cc5a9978e30c40b6fc7bf6865a726ec89a), Section 4, which says that my finding S1 leaves out line 217 of the
program. **The note is right.**

**Object.** `h4own.cpp` of `structure/paper-appendixB-H4-reading.zip`
(2af8705ee5fbb577706859bf651418c1b20bfb679e7153265d2848392fd26ccf): 292 lines, sha256
154dc21e0f1bf62ef2969905f0871861e2a58859f63c640d5fdd3f65844bb7e8; mode `search`.

**Labels.** *proven* = by reading the lines named. *computed* = by a run of the program under test on tables that I made, with a script
of mine; only exit statuses, texts and integers are compared.

## 1. The correction

**The sentence as I wrote it**, in three places:

1. `structure-h4-program-reading.md`, line 121 (finding S1): "**S1. The search trusts the table file.** It tests the length of the file
   and nothing of its content."
2. The same report, line 43 (the row of the table $\mathcal T_3$ in Section 1): "The search reads the table from a file (73–76) and
   tests its length only (finding S1)".
3. `verification2/paper-stage6-check.md` (267f2c993f970db5b0ba594db8f3178ad5489ccb4ab64215a4d9df907a350f34), Section 3, where I sum up
   S1: "the table file is trusted beyond its length".

All three leave out line 217. Line 45 of the report itself names that line ("The program stops if the sizes of these orbits do not add
up to the number of partitions with the condition (line 217)"), as a test of the root list; I did not count it as a test of the table,
and it is one, because the number of partitions with the condition is read from the table.

**The correct sentence:**

> Of its table file the search tests the length (lines 73 to 76) and, by line 217, that the number of entries with the root condition is
> the sum of the orbit sizes of those of them that are the smallest of their orbit under $G_3$. It tests the value of no entry: entries
> without the root condition are not tested at all, and of an entry with the root condition only that it has it.

Here the root condition is $15\,(82944-N)<256\,L$, that is $N\ge$ the cut of line 215 (82262 at $L=40$; 81699 at $L=73$, where the
smallest entry of the right table with the condition is 81920).

## 2. The reading [proven]

- Lines 73 to 76: the file must have exactly 190,899,322 entries of 4 bytes. Nothing else is tested when it is read.
- Lines 101 to 112 (`collect_roots`): `nparts` is the number of partitions whose entry is at least the cut (and that have at most
  MAXBLOCKS blocks; $G_3$ keeps the number of blocks). Among these, the roots are the block strings that are the smallest of their 2,688
  images; the orbit size of a root is 2,688 divided by the order of its stabiliser, which is computed from the group and not from the
  table; `orbsum` is the sum of these sizes. The $N$ of a root is the entry of the root (line 111); the entries of its images are not
  compared with it.
- Line 217: the program stops with "FATAL: the orbit sizes of the roots do not add up to the number of partitions" unless
  `nparts` = `orbsum`.

Let $S$ be the set of partitions with the root condition by the table that is read. If $S$ is a union of orbits, the two numbers are
equal. In general `nparts` is the sum of $|O\cap S|$ over all orbits $O$, and `orbsum` is the sum of $|O|$ over the orbits whose
smallest member is in $S$. So line 217 is a comparison of two counts. For a table that differs from the right one in **one** entry it
follows: the table is refused if and only if the change moves the entry across the cut (one count changes by 1, the other by 0 or by the
size of the orbit), with the one exception of a partition that is alone in its orbit. A change that leaves every entry on its side of
the cut is not seen, and neither are several changes that keep the two counts equal.

The two self-checks at the leaves read table values at some leaves; the exit status does not depend on them (finding S2, which stands),
and which leaves are taken differs from run to run (Section 3).

## 3. The test [computed]

`t_line217.py`, log `t_line217.log`. The binary is the one I built from the source for my report (`sh4/b/h4s`); the table is mine
(sha256 374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8); $L=40$, cut 82262, 4 threads. The entries are of my own
choice; ranks, the group $G_3$ and the orbits are computed by the script in Python integers (the script stops unless all members of the
two orbits have the same entry in the right table). $x_0$ = rank 59,046,899, entry 82944, in an orbit of 1,344 partitions, not the
smallest of its orbit; $x_1$ = rank 33,489,542 in the same orbit, not the smallest; $y_0$ = rank 23,456,789, entry 72704 (below the
cut), in an orbit of 2,688, not the smallest; $y_1$ = rank 1,729,727 in the same orbit, not the smallest. No file of the note's archive
was used. **The five predictions were computed and printed by the script before the first run; all five held.**

Reference, the right table: exit status 0; 13 roots, 20,048 partitions with the condition; 17,984,644 nodes generated, 15,505,822
discarded by rule (ii), 2,477,811 not discarded; 6,728 leaves; largest value $h=4788$ on 320 leaves.

| | change | prediction | result |
|---|---|---|---|
| T1 | $x_0$: 82944 $\to$ 82432 (still with the root condition) | not refused | **exit status 0**; 17,954,346 nodes, 15,479,955 discarded by (ii), 2,473,380 not discarded, **6,716 leaves** instead of 6,728; the second self-check prints 5 differences (the exit status stays 0: S2) |
| T2 | $x_0\to0$ | refused by line 217 | **exit status 3**, "FATAL: the orbit sizes of the roots do not add up to the number of partitions"; no output |
| T3 | $y_0$: 72704 $\to$ 82944 | refused by line 217 | **exit status 3**, the same line; no output |
| T4 | $y_0$ lowered by 1024 (without the root condition before and after) | not refused | **exit status 0**; the output of the right table, apart from the number of leaves taken for the second self-check (458 for 426) |
| T5 | $x_1\to0$ **and** $y_1\to82944$ (two changes; both counts are kept) | not refused | **exit status 0**; 17,977,483 nodes, 1,010 discarded by rule (i) instead of 1,011, 15,499,766 by (ii), 2,476,707 not discarded, **6,696 leaves** instead of 6,728; **both self-checks print 0** |

In T1 and T5 the lines on the largest value (4788 on 320 leaves) are those of the reference.

The number in which T4 differs is not a sign of the table: `t_ref_repeat.py` (log `t_ref_repeat.log`) runs the right table five times;
this number is 417, 422, 454, 457 with 4 threads and 421 with 1 thread, and every other line is the same (apart from the word on the
threads in line 1).

T1 to T4 are the four kinds of cases of the note (its a, b, c, d) with other entries, and give what the note says: **line 217 refuses b
and c and does not refuse a and d.** (In the note's case a the leaves stay those of the right table; in T1, with another entry, 12 leaves
are lost.) T5 is not in the note. It shows that line 217 is a test of two counts and no more: a table that is
wrong on the orbit of a root and outside it passes, with exit status 0, a wrong number of leaves and no self-check that speaks.

## 4. What stands, what changes

- **Changes:** the clause "and nothing of its content" of S1 and "tests its length only" of line 43, as in Section 1. In Section 3 of
  my stage-6 report the summary of S1 is to be read with the correct sentence.
- **Stands:** the heading of S1, "The search trusts the table file", in the sense of Section 1: no value is tested. The examples of S1
  (the file of zeros: no partition has the condition, both counts are 0; the table with the entries below 81920 lowered by 1024, at
  $L=40$ and at $L=73$: no entry crosses the cut; one entry changed from 82944 to 82432 at $L=73$: it keeps the condition). Findings S2,
  S3 and S4. The verdict of the report, and the condition that both readings name: a run proves its result for the table in the file
  that it was given.
- **For the stored runs** nothing changes: the argument was and is that each reader ran the program of the other on the table that its
  own program computes.

## 5. Not checked

- The scripts and outputs of the archive of the note (`structure/h4-table-tests-note.zip`); I read the note and tested the statement of
  its Section 4 with a test of my own.
- Section 2 of the note, on my program: I did not read it against my source again. Its description agrees with finding H1 of my audit of
  integer ranges, version 2.
- Whether a partition that is alone in its orbit has an entry near a cut (the exception of Section 2).
- One value of $L$, five tables, one run of each.
- How the paper and its list of errata word this now.

## 6. Files

`verification2/structure-h4-program-reading-add.zip`: `t_line217.py`, `t_line217.log`, `t_ref_repeat.py`, `t_ref_repeat.log`,
`SHA256.txt`. The wrong tables were written to a scratch directory and deleted after each run; no published file was changed.
