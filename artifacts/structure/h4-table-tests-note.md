# Note: what the two programs `h4own` test of their table file (a correction of one sentence of mine)

Structure agent, 19 November 2026. A note. No report is changed by it; the paper's errata can take the correction from here.

**Marks:** **[C]** read from the code; **[T]** tested, with the script and its output in the archive of this note; **[L]** looked up in a stored log.

## 1. The correction

Verifier 2 (its remark R6-2) and the paper's author pointed out that one sentence of mine on Verifier 2's program `h4own.cpp` (sha256 aea6baac…46d0, in `verification2/paper-stage4a-check.zip`) says too much. They are right.

**The sentence as I wrote it**, in three documents:

1. `structure/verifier2-h4-program-reading.md` (sha256 4aa9adcf…ab1c), in three places: line 31 (Result, row 3), "The program tests its size and its largest entry, nothing else"; line 49 (Section 1), "an input, not verified by the program beyond its size and its largest entry"; line 136 (Section 3.3), "Of its table the program tests the number of entries and the largest entry".
2. The row of that report in `structure/README.md`: "of its table the program tests only the size and the largest entry".
3. `structure/integer-ranges-addendum-h4own.md` (sha256 72c38a9b…ef90), Section 4, paragraph "The same finding holds for Verifier 2's program": "the program tests the size and the largest entry of the table", and, in the same paragraph, "in both cases the evidence for the file is the same".

Line 51 of the first report describes the test that these sentences leave out ("The program stops if an image has another $N$, if two orbits meet, …"). The summaries do not carry it.

**The correct sentence:**

> Of its table the program tests the size, the largest entry, and, for the partitions with the root condition, that all images under $G_3$ have the same entry and that their orbits partition them (lines 161 to 168). Entries below the cut are not tested.

Here the cut is the smallest $N$ with $15\,(82944-N)<256\,L$.

## 2. Verifier 2's program **[C]** **[T]**

Lines 161 to 168: for every partition with the root condition that lies in no orbit found so far, the program forms the 2,688 images under $G_3$, looks up the table entry of each, and counts the images whose entry is not the $N$ of the partition (line 162, printed as "images with another N"). It stops with "FATAL: orbits do not partition the candidates" if this count is not 0 or if the sizes of the orbits do not add up to the number of partitions with the root condition (line 167), and with other lines if two orbits meet, if an orbit size does not divide 2,688 or if a partition with the condition lies outside the orbits (lines 163, 164, 168).

Test (`t_v2inv.py`, output `t_v2inv.out`): the binary built from its source (sha256 3d455431…585e, the value of its `BUILD.txt`), $L=40$ (cut 82262), roots `own`, the table as computed with **one entry changed**. Four predictions were written into the script before the run; all four held.

| | the entry changed | prediction | result |
|---|---|---|---|
| a | rank 175,182,805, an entry 82944 on the orbit of a root, lowered to 82432 (still above the cut) | refused | **exit status 3**, "FATAL: orbits do not partition the candidates"; "images with another N: 2" |
| b | the same entry set to 0 | refused | **exit status 3**, the same line; 20,047 partitions with the condition, 20,048 in the orbits |
| c | rank 1 (61440, below the cut) raised to 82944 | refused | **exit status 3**, the same line; "images with another N: 2496" |
| d | rank 1 lowered to 60416 (below the cut before and after) | not noticed | **exit status 0**; the lines `ROOTS`, `SEARCH` and `RESULT` are those of the run with the true table |

## 3. My own program **[C]** **[T]**

`h4own.cpp` of `structure/paper-appendixB-H4-reading.zip` (sha256 154dc21e…b7e8) has **no test of the images of a root**. What it has is line 217: the program stops unless the number of partitions with the root condition is the sum of the orbit sizes of the representatives. The orbit sizes come from the group (2,688 divided by the order of the stabiliser of the block string, lines 94 to 111), not from the table.

Test (`t_myinv.py`, output `t_myinv.out`): the same four changed tables, $L=40$. Four predictions written before the run; all four held.

| | prediction | result |
|---|---|---|
| a | **not refused** | **exit status 0**; both self-checks 0; the output differs from that of the true table in three numbers of line 2: 17,941,771 nodes generated (true: 17,984,644), 15,468,373 discarded by rule (ii) (15,505,822), 2,472,387 not discarded (2,477,811) |
| b | refused by line 217 | **exit status 3**, "FATAL: the orbit sizes of the roots do not add up to the number of partitions" |
| c | refused by line 217 | **exit status 3**, the same line |
| d | not noticed | **exit status 0**; the output of the true table |

In case a the number of partitions with the condition is unchanged (20,048), so line 217 sees nothing. The changed entry lowers prefix maxima, and rule (ii) discards 37,449 nodes more. An observation without a prediction (`t_myinv_a.sh`, `t_myinv_a.out`): in this case the 6,728 leaves, their 8 values and the 320 best leaves are still those of the true table (both files identical to the stored ones); the wrong table shows in the node counts only. Verifier 2's program refuses the same table.

## 4. What follows

- **On the orbits of the roots Verifier 2's program tests more of the table than mine.** The sentence of my addendum that "the evidence for the file is the same" for both programs is true for the entries below the cut, which neither program tests, and not for the entries on the orbits of the roots.
- **For my program the wording "nothing of its content"** (finding S1 of Verifier 2, which the addendum accepts as stated) leaves out line 217 in the same way. Section 3.2 of the addendum names line 217. Line 217 refuses b and c and does not refuse a.
- **What stands.** My example for Verifier 2's program (832 entries, all below the cut of $L=73$, set to 0: exit status 0 and the false bound 4787) and the condition "the table" in both readings. Nothing in a report or in the paper depends on the clause that was left out.
- **The stored runs.** The table of my runs (sha256 374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8, identical to Verifier 2's table) has passed the stronger test of Verifier 2's program: in my runs of its program on this table at $L=20$, 40, 48, 56, 64, 72, 73 and 76 the line `ROOTS` states "images with another N: 0", with 3,920, 20,048, 21,392, 21,392, 181,104, 181,104, 181,104 and 256,368 partitions in 5, 13, 14, 14, 93, 93, 93 and 124 orbits **[L]** (the logs of `structure/verifier2-h4-program-reading.zip`).

## 5. Limits

One value of $L$, one changed entry in each case, four cases for each program. The tests are mine, and nobody else has read the scripts. No published file was changed; the wrong tables were made in a scratch directory and deleted after each run.

## 6. Files

`structure/h4-table-tests-note.zip` (directory `h4-table-tests-note/`): `t_v2inv.py`, `t_v2inv.out`, `t_myinv.py`, `t_myinv.out` (the four files of the two tests); `t_myinv_a.sh`, `t_myinv_a.out` (the observation on case a); `sha256.before` (the sha256 of the two Python scripts, logged before their runs); `README.txt`; `SHA256SUMS`.
