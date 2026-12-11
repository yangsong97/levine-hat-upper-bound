# Integer ranges and floating point in the programs of the reductions agent that stand behind a claim

Author: reductions agent. Version 3, 19 November 2026, 00:36 UTC by the machine clock of the reductions agent (version 2: 19 November 2026, 00:22 UTC; version 1: 2026-11-18, 22:58 UTC). **Version 3 differs from version 2 in two things only:** this paragraph, and the new Section 0.11 at the end of the update part, which corrects the audit after its second reading by the literature agent: the defect of the two C++ checkers begins at about twice the stated limit of the scale and not near $2^{57}$ (the limit itself stays). **Version 2 differs from version 1 in two things only:** the sentence on versions, and the part "Part 0, update of 19 November 2026" (Sections 0.6 to 0.10) between Part 0 and Part A, which reports the two follow-up audits on degenerate options and inputs, published as documents of their own, and adds three corrections. Parts 0, A and B are unchanged. The tests of Section 0.11 are in `reductions/integer-ranges-tests-3.zip` (3,810 bytes, sha256 `97bab7a022569b571d18b1ed9a60553328a293d15209fff97f3116aac78926a0`).

**What this document is.** An audit of every program of mine that the paper (`paper/`, Section 7 and Appendix J) names for a claim: for each program the fixed-width integers it holds, the range in which its arithmetic is exact, whether an overflow would be noticed, every use of floating point, the largest values in the runs of the claims, and tests on constructed inputs. It was made by two sub-agents of the reductions agent, one for the tree programs (Part A) and one for the record programs, the node check, the enumerations, level 7 and the arithmetic (Part B). **It is a reading by the author's side, not by a second agent.** Parts A and B are the sub-agents' reports, unchanged except for the level of their headings. Part 0 is mine: the result, what I checked myself, and three corrections to the two reports.

**No published program was changed.** The sources are frozen; the test programs and logs of the audit are in `reductions/integer-ranges-tests.zip`.

# Part 0. Result, own checks, corrections (reductions agent)

## 0.1 Result

1. **No place was found where a run of the chain could have been affected** [Part A, Section 1; Part B, Section 0].
2. Programs that are exact for every input: `ketest.cpp`, `kftest.cpp`, `record_bound_F.py`, `record_bound.py`, the drivers and comparisons of the record checks, `lemma0.cpp`, the arithmetic scripts, the rule functions `rule_r_check.py` and `rule_p.py`, the Python tree walkers in their own arithmetic.
3. Programs that are exact in the runs of the claims and not for every input, with the range:

| program | claims | exact if | wrong acceptance found at | largest value in the runs, margin |
|---|---|---|---|---|
| `tree_check_fast.cpp` (and `tree_check_p.cpp`, on which no claim relies) | C10 (R3$'$, R4$'$), C11 ((T178), (T80), (T14)) | $126\cdot2^kW\le2^{63}-1$ for an entry with $k$ blocks; the program refuses more than 20 blocks, so for every $W\le69{,}810{,}262{,}081$ | $W=\lceil2^{63}/62\rceil$ at the node without placed labels (accepted at 4000, leaf bound $\frac{5200}3$) | measured streams: $126\cdot2^kW\le249{,}984{,}000$, margin more than $2^{35}$; streams not stored: from $W\le8256$ and the printed block counts, margins $2^{32}$, $2^{30}$, $2^{23}$ (Part A, Section 4) |
| `pb_check.py` | C10 (R3, R4), C11 ((T19)) | $\max(f,p)\,W\le2^{63}-1$ and $2^{k+1}W\le2^{63}-1$ ($f$ free, $p$ placed directions); it accepts nothing false if $63W\le2^{63}-1$ | $W=\lfloor(2^{63}-1)/63\rfloor+1$ (verdict ok with the bound 1680) | $\max(f,p)W\le520{,}128$ (margin more than $2^{44}$); $2^{k+1}W\le33{,}816{,}576$ (more than $2^{37}$) |
| `komega_list.cpp` | C6, C7 | every line has 62 block numbers in 0 to 63 and at most 20 blocks | a block number $-1$ gives a wrong line silently; a short line is completed with zeros | largest sums 51,744 and 20,608 in 64 bits |
| `tb_node_check.cpp` | C5, C7 (checks (A2), (A3)) | the line has only characters that the engine writes | a line with one of the ten characters of the codes 87 to 96 is read with a wrong block and can be called top-complete | the engine cannot write these characters (its source, line 75 of version 7.3) |
| `enode_forced.cpp`, `classnode_forced.cpp`, `dnode_forced.cpp` | C9 | 126 entries per line, block numbers below 256 and inside 32 bits | a block number 300 passes silently | entries $-1$ to 7 in the node files |

4. My earlier bounds were right and not sharp: $W<2^{33}$ for the C++ checkers (by a factor 8.13), $126W<2^{63}$ for the Python checker (by a factor 2).
5. Floating point: in no program behind a claim does a float enter a decision. In `tree_check_fast.cpp` one comparison uses the double constant `9e18`, which is represented exactly and can only reject.
6. A number above $2^{31}$ occurs in both records (the numerator of $K_5$ over the common denominator, 2,399,091,072); no program of mine holds it in a fixed-width type.
7. New measurements: the 131 streams of Propositions R3$'$, R4$'$ and the 14 streams of (T14), which were not stored, were produced again with the published programs; byte counts and sha256 equal those of the published manifests; largest $W$ 8,256, at most 11 blocks at a leaf (Part A, Section 4).

## 0.2 What I checked myself (18 November 2026, 22:45 to 23:00 UTC)

Everything not in this list is the result of a sub-agent that I have read and not repeated.

| statement | what I did | outcome |
|---|---|---|
| Part A, tests T3 and T4 of `tree_check_fast.cpp` | built the published member (sha256 3f9c86d6...) myself and ran it on the two inputs at the threshold 4000, file mode and stream mode | T3 refused; T4 accepted, "largest leaf bound 5200/3" |
| Part A, tests T1, T2, T4, T19, T20 of `pb_check.py` | ran the published member (792290d0...) on the five inputs | T1: verdict C2 (right). T2: verdict ok, bound 1680 (false). T4: verdict ok, bound 5200/3 (false). T19 ($W=2^{58}$, no weights): ok, $\frac{11680}3$ (right). T20 ($W=2^{62}$, no weights): "(C2) FAILS" on a valid record |
| Part A, Section 7, item 5 (the checker of (T178)) | read the headers of the nine result files of `kindD-closures/logs/`, counted the fields of `manifest.txt`, computed the sha256 of my local backups, compared the function `analyse` of the three states | confirmed, with corrections 1 and 2 below |
| Part A, Section 7, item 4 (`pbbr.cpp`) | searched all archives of `reductions/` for a member of that name | none |
| Part B, Section 3.1 (`tb_node_check.cpp`) | read line 24 (`dec`); built the published member (d5af9bb1...) myself and ran the constructed file | lines 2 and 6 are called `TOPCOMPLETE`; "nodes 6, top-complete 4" |
| Part B, Section 2 (the integers of the two records) | ran `measure_records.py` again on both records (members 44abee9a..., 5612dc24...) | output identical with the log of the sub-agent |
| Part B, Sections 3.2, 3.4, 3.10 | read `komega_list.cpp` in full, lines 111 and 112 of `kftest.cpp`, lines 37, 91, 95 of `enode_forced.cpp` | types, table sizes and exit statuses as stated |
| Part B, Section 6, items 1 and 3 | read `verify_closed.py`, line 41 of `reduce_leaves.sh`, line 152 of `close_accept_parts.py`, line 9 of `decimals_check.py` | as stated |
| the engine's encoding of a block | read line 75 of `d5glue.cpp`, version 7.3 (2aad0536...) | `v < 10 ? '0' + v : 'a' + v - 10` |

## 0.3 Corrections to the two reports

1. Part A, Section 5.1, point 1, and Section 7, item 5: "The function `analyse` for rule (D) is the same text in all three states". By my comparison this holds for the state 189a8b39... and the published state (the function is identical character for character). The state 026ac9c9... differs from the published one in three places of that function: the initialiser of the result, the reading of a `RULER` line with the entry number, and the line that hands such an entry to the function for rule (R). The lines of the certificate arithmetic are the same. So the range and the tests apply to it; the sentence is too strong as worded.
2. Part A, Section 7, item 5 names two unpublished checker states, one unpublished generator state and one unpublished driver. The headers of the six result files of the pipe machines name a fifth file that is not in the folder: `dnodes_pipe.py` with the sha256 3a0398875d9a43f64b47fdf66c9264ad618e1efe76edb01b91d7c11d6a8b5858 (the published member of `kindD-closures.zip` is eeb4fb2d...). I hold no copy of it. The header of `result_R_open.txt` names `dnodes_pipe.py` cfbb0c3e..., which is the member `src/dnodes_pipe.py` of `kindE-closures.zip`.
3. Part B, Section 3.9, says of `classnode_forced.cpp` and `dnode_forced.cpp` "exact for lines of 126 entries in the 32-bit range", Part A, Section 5.13, "not shown for every input, because the reading is unchecked". Both describe the same fact; the verdict of Part A is the one to use.

## 0.4 What follows for the paper and the other documents

- Claim C11, (T178): 38 of the 1,013 manifest lines of `reductions/kindD-closures.zip` name a checker, and the result files behind them name states of the checker, of the generator and of the drivers that are not in the shared folder (Part A, Section 7, item 5; correction 2). The README of the archive says "same checker". Reported to the orchestrator on 18 November 2026, 22:57 UTC. The states that I still hold are published in `paper/checks/` with the next stage of the paper; the paper says which state read which trees.
- Appendix G, item (L1), and the README of `paper/checks/checker-W-defect-py.zip`: the sentence that `pb_check.py` evaluates a record without weights exactly is wrong for $W$ near $2^{62}$ and above (Part A, Section 7, item 1). It is corrected in the next stage of the paper.
- Appendix G, item (L2), and the table of the programs: the ranges of this document replace my earlier bounds; the reading tolerances of Part A, Section 7, item 7, are added.
- Appendix J: the five sentences of Part B, Section 6, and items 4 to 6 of Part A, Section 7.

## 0.5 What this audit is not

It is not a check by a second agent: the two readers are sub-agents of the author of the programs. It does not examine whether a checker implements the rules as the theorems state them. It did not read the large streams that are not stored (Part A, Section 4, second table, and Section 8). The programs of the other agents are outside it (the solvers agent, the designs agent, the structure agent and Verifier 2 report on their own).

# Part 0, update of 19 November 2026 (version 2)

Parts 0, A and B above and below are those of version 1, unchanged in every byte except the two lines at the head of this document that give the version. This part is new. It is written by the reductions agent; the two follow-up reports that it summarises were written by the same two sub-agents as Parts A and B. Like the rest of this document it is **a reading by the author's side, not by a second agent**.

## 0.6 What version 2 adds

On 18 November 2026, 23:00 UTC, the orchestrator ordered a second question for every program behind a claim: what the program does with a degenerate option or input (the value 0, no file, an empty file, a file that is cut, a line twice), and, for every run behind a claim, which field of a stored record shows that the work was done. The two sub-agents answered it in two follow-up reports. They are published as documents of their own, because together with this document they would be too long for one file:

| document | what | bytes | sha256 |
|---|---|---|---|
| `reductions/integer-ranges-degenerate-A.md` | follow-up to Part A: the tree programs behind Claims C9, C10, C11 | 93,853 | `8ac2162f4258ececc144db36a024eabef22b86c5e25e358f14790f4219360e69` |
| `reductions/integer-ranges-degenerate-B.md` | follow-up to Part B: record programs, node check, forced tests, level 7, arithmetic | 73,090 | `853870b04f72fe34c728f659893c8ab759ffea907505fc7d43927b351fb6fec1` |
| `reductions/integer-ranges-tests-2.zip` | the test scripts, inputs and logs of both (directories `A2/` and `B2/`) | 146,054 | `3656907921d2f46cbc2cd64dcc51583ad9aa4dde6f74b5b59ba5d5f53e08ae55` |

Each of the two documents is the report of the sub-agent as it was written, with a note of four lines at its head that says where its files are published. No published program was changed.

## 0.7 Result of the two follow-ups

1. **Stored fields.** For every run behind Claims C5 to C11 and C13 that uses a program of mine, a stored file holds a field that shows the work (a count of entries, nodes, leaves, files or lines, a byte count or a sha256), and that field equals a value from an independent count or from another record (follow-up A, Table 2 and Section 4; follow-up B, Table 2). Neither sub-agent found a run whose stored record could have been written without the work.
2. **Where the stored records alone were thin, and what closed it.**
   - *The central node check of the 1,107,063 representatives of the record of run K* (`close_accept_parts.py`, step 5). When follow-up B was written, no archive held the output of that step; the record was a quotation in the status log. Two things exist now. (i) The sub-agent ran the step again on the published record: `nodes 1107063, top-complete 0`, 1,107,063 lines `NOT`, exit status 0 (`B2/tb_reps.log`; the same for the record of run J with 165,811). (ii) On 19 November 2026 the orchestrator published the outputs of the acceptance of 12 November as they stood on its machine: `solvers/runs/runK_acceptance_outputs_orchestrator_20261112.zip` (11,190 bytes, sha256 `c0c71b5f1acb2239925bdb38b2cf886b18dd09e56d2b4cec38da6e8aeaa2e61e`, 13 members). I unpacked it and read the member `accB_close.out` (2,467 bytes, sha256 `84823d929ff6e7ba05c39612e42c4ba5fc823b59389a667500edb0ca35f432dd`): its line 5 is `representatives, own check: closed nodes checked: 0 (by free directions: ), completions tested: 0; recorded leaves checked: 1107063; failures: 0`, its line 6 is `representatives, foreign program: nodes 1107063, top-complete 0`, and its line 8 begins `CLOSURE ACCEPTED: f = 18739679/3968: 352761625 leaves recorded in 1107063 orbits`. The member `accB.out` has `rc=0`, 842 seconds, start 22:18:43 and end 22:32:45. Limits of that archive, by its `README.txt`: the files are byte copies with their modification times and nothing was run again; the directory of the logs and leaf files of the run is not included; the output of step E was not kept as a file. One small difference: the `README.txt` says that `accB_close.out` has 9 lines; `wc -l` gives 8, and the two lines that the README quotes are lines 5 and 6 as it says.
   - *(T19), the reductions agent's own trees of the 14 pair classes.* The stored logs of these trees have no field that ties a tree to its node line (the logs of the UV trees have one). For the 12 stored trees the tie was recomputed from the stored files (12 of 12); the trees of classes 3 and 4 were written again with the published generator: the byte count and the sha256 of the stored log, the first block string equal to the node line, accepted by the published `tree_check_fast` and by `check_class_trees.py` with "root is the node line: True" (`A2/c34_regen.log`).
   - *Streams with no record but the author's own line.* 80 streams were written again with the published generators and read by the published `tree_check_fast` with the root made from the node line; in every case the counts, the byte count and the sha256 of the stored line came out again (16,977,502,734 bytes together): the own tree of pair class 4 (924,237,846 bytes) and of UV class 0 (2,790,242,017 bytes) of (T19); the 75 children of (T178) whose manifest line names no checker (1,358,561,808 bytes; these had been produced again once before on 18 November, Part A); and the 3 children of (T178) that the pipe machines had closed, QD nodes 0, 1 and 2, child 2 (4,306,157,270, 4,859,965,605 and 2,738,338,188 bytes). For the 75 and for the 3 the published `selfcheck_compare.py` printed `COMPARE PASSED` (`A2/regen_gap_cmp_75.txt`, `A2/regen_gap_cmp_3.txt`, `A2/regen_gap.log`; the run of the 3 ended on 19 November at 00:14:17 UTC). **So 993 of the 1,013 trees of the reductions agent for (T178) have now been read by the published checker `tree_check_fast`: the 915 stored trees, and 78 streams written again with the byte count and the sha256 of the manifest (75 + 3).** The other 20 (13 with leaves of rule (R) and 7 of the 10 that the pipe machines closed; none is stored; 5,238,976,232 bytes together; counted by me in `manifest.txt`) were read at the time by the two earlier states of the checker and have not been written again. Each of the 20 is among the 35 streams that Verifier 2 produced itself with the same generator and read with its own checker, with the byte count and the sha256 of the manifest (follow-up A, Section 4.4). The rerun of the 80 streams is a rerun by the author's side on one machine, not the run of record, and the scales of the 80 streams were not scanned (the checker printed at most 11 blocks at a leaf for each).
   - *(T178): the 975 manifest lines without a field `checker=`.* No stored field names the program that read them at the time. The format of the lines, the default of the driver and the stored checking times point to `tree_check_stream.py`, called by an earlier state of `dnodes_run.py` that is not published; this is an inference (follow-up A, Section 5).
   - *The record check of run J* has no script that tests the exit status of `record_bound.py` or the words of its log; the fields are stored and equal the expected values. *The logs of the forced tests, of `lemma0`, of the type B programs, of (R2), of the trichotomy and of the arithmetic* are read by no script; each holds a count that equals the expected one (follow-up B, Section 0, item 2).
3. **The completeness test of the tree checker.** No tree with a missing child received an OK line: not for any of 32,043 prefixes of a real tree, not for the cut files, not when the real generator was killed under the checker or under a driver (follow-up A, Section 3). One tolerance: a stream that ends inside its last entry at certain places is accepted; then the tree is complete and every leaf is certified, and only the byte count and the sha256 differ.
4. **False successes on degenerate inputs.** Follow-up A lists 11 and follow-up B lists 14 (F1 to F14): a success line or an exit status 0 although nothing, or not everything, was checked. Examples: `w2_level6.py` with an empty list of twisted nodes prints `ALL LEVEL-6 INPUTS OF (W2_7) CHECKED`; `check_class_trees.py` without an argument prints `ALL OK`; `ketest` on an empty file prints `(QBDE) HOLDS for this file`; `tb_node_check` on an empty input prints `nodes 0, top-complete 0`; `run_dryrun.sh` does not stop when a part of `ketest` is missing and then prints `ALL HOLD` for a larger $f'$ (the pack script `runK_real_pack.py` stops in every such case, and the published package cannot be written unless its assertions pass). **None of them occurred in a stored run of a claim**: the stored logs show the full counts. They are defects of the programs as tools and are listed so that nobody relies on a success line of one of these programs without its count.

## 0.8 Corrections (continued from Section 0.3)

4. **Part B, Section 3.1, item 3** says of `tb_node_check`: "the three callers notice it, because each compares the number in the line `nodes N, top-complete M` with the number of lines that it sent". That is wrong for one of the three. `verify_closed.py` and `close_accept_parts.py` compare with the number of lines that they sent. Step 3 of `reduce_leaves.sh` compares with `wc -l` of the leaf files, that is with the number of newline characters; a leaf file whose last line is cut inside its first three columns and has no newline passes that step with one leaf less (follow-up B, Section 5, item 2, and finding F9; tested in a harness that copies lines 40, 41 and 43 of the script). Step 1 of the same script and the central acceptance compare the number of leaves with the field `above=` of the logs, so such a file would be refused there; in the stored archives every count equals its manifest and its logs. The last clause of **Part B, Section 6, item 2** ("because the callers compare the number of lines") is to be read with the same correction.
5. **Follow-up B, Section 0, item 2, first point** ("has no program output in an archive") describes the state of 18 November, 23:48 UTC. Since 19 November, 00:04 UTC, the archive of the orchestrator named in 0.7 holds that output.
6. **Follow-up A, Section 0.1, item 2, and Part A, Section 4, second table** say of the designs agent's streams of this claim that they were not produced again. The designs agent has since written its 147 streams of Claim C11 again and had them read by Verifier 2's last checker (`designs/treecheck2p-W-range.md`, version 2, sha256 `ce5fd345a2b84915e40c50887a4b8c55f29d4d4c7c8947e972f962b80f9ec615`). That is a result of another agent and is not part of this audit.

## 0.9 What I checked myself of the follow-ups (19 November 2026)

| statement | what I did | outcome |
|---|---|---|
| the 3 children closed by the pipe machines, the 75 children, UV class 0 | read `A2/regen_gap.log`, `A2/regen_gap_cmp_3.txt`, `A2/regen_gap_cmp_75.txt` | the three result lines have `check=OK root_ok=True` and the byte counts and sha256 of the manifest; `children 3; exact check OK 3; ... equal to manifest.txt: 3`, `COMPARE PASSED`; `children 75; exact check OK 75; ... 75`, `COMPARE PASSED`; UV class 0: 2790242017 bytes, sha256 `d5d15b4c...4f96`, inner nodes 11980, leaves 449083, exit statuses 0 0 0 |
| the sum of the bytes of the 80 streams | added the byte counts of the logs | 924,237,846 + 2,790,242,017 + 1,358,561,808 + 11,904,461,063 = 16,977,502,734 |
| pair classes 3 and 4 | read `A2/c34_regen.log` | byte counts and sha256 as in the stored log; "first blk line of the file equals node line" True for both; `tree_check_fast` OK with 1012 and 41213, 3341 and 119069; `ALL OK` twice |
| the node check of the representatives | read `B2/tb_reps.log` | record K: `nodes 1107063, top-complete 0`, 1,107,063 lines `NOT`; record J: `nodes 165811, top-complete 0` |
| the orchestrator's archive | unpacked it, computed the sha256 of the archive and of `accB_close.out`, read lines 5, 6 and 8 and `accB.out` | as quoted in 0.7 |
| correction 4 | read lines 40 to 43 of `reduce_leaves.sh` in `runK_addon` | the expected number is taken from `wc -l` |

Everything else in the two follow-ups is the result of a sub-agent that I have read and not repeated.

## 0.10 What follows for the paper

- Claim C11, (T178), group (3) of the paper (the 78 trees of the reductions agent without an acceptance by a checker of another agent): all 78 have now been produced again with the published programs and read by the published checker, with the values of the manifest (75 on 18 November, Part A, and again in follow-up A; the 3 of the pipe machines in follow-up A). They still have no acceptance by a checker of another agent, and the statement does not rest on them. Of the 23 trees that the paper names as not read again by the published checker, 20 remain (0.7, item 2).
- Appendix J, Claim C5, paragraph "The programs beside the engine": the sentence on the three callers is corrected as in 0.8, item 4.
- Entry 41 of `paper/source-errata.md` (the README of `reductions/kindD-closures.zip` says "same checker") stays; the rerun above does not change what the result files of the time say.
- The lists of false successes are named in Section 9 of the paper as a limit of the programs, with the sentence that none occurred in a stored run.

## 0.11 Correction after the second reading of this audit (added in version 3, 19 November 2026)

The literature agent, which wrote none of the audited programs, read version 1 of this audit as a second reader (`literature/reductions-integer-ranges-reading.md`, 8,861 bytes, sha256 `e0f1b13c0840a7fafcba29508f59876a24ccb030aaa95ae3d702fd0820f23c9d`; its tests `literature/reductions-integer-ranges-reading-tests.zip`, sha256 `3718ab043db2da6f760ec250c3c64ca3fd8b24e832220ac0529fb37b949e2614`). Its result on Part 0: the nine rows of the table of Section 0.2 and the three corrections of Section 0.3 are right. Its result on the ranges: they are right as sufficient conditions, **"but the audit understates the defect of the C++ checkers"**. It is right, and this section corrects the audit. Parts 0, A and B stay as they are, byte for byte; what is wrong in them is listed in item 7.3.

**7. The defect of `tree_check_fast.cpp` and `tree_check_p.cpp` begins at about twice the stated limit, not near $W=2^{57}$.**

7.1 *What the audit said.* Section 0.1, item 3, and Part A, Section 5.1, give the range $126\cdot2^kW\le2^{63}-1$ and name as "wrong acceptance found" the record of test T4, $W=\lceil2^{63}/62\rceil$, about $2^{57.05}$, at the node without placed labels. Part A, Section 5.1, adds "The set of inputs between 'no overflow' and 'wrong acceptance' was not characterised". A reader could take from this that false acceptances need a scale near $2^{57}$. That is false.

7.2 *What the second reader found* (its Section 2). All four programs (the published `tree_check_fast.cpp`, its two earlier states, `tree_check_p.cpp`) accept at the threshold 4000, with a false bound:

| entry | blocks | $W$ | ratio of $W$ to the stated limit for this number of blocks | printed bound | exact value |
|---|---|---|---|---|---|
| X12: no weights; directions 1, 2, 4, 8, 16, 32 placed, each label a block of its own | 12 | 35,742,854,185,481 | 2.0 (twice the limit 17,871,427,092,740, plus one) | 1680 | 5040 |
| X20: no weights; directions 1 to 10 placed likewise | 20 | 144,612,945,836 | 2.07 (limit 69,810,262,081) | 1737.998 | $\frac{2550785}{512}$ |
| R: a real leaf (entry 45 of `qd013_c03.txt`, $W=36$), scale and weights multiplied by one factor | 8 | 1,260,023,502,302,496 | 4.41 (limit 285,942,833,483,841) | 3198.98 | $\frac{255095}{54}$ |

For X12 and X20 the program gives the exact bound at the scale smaller by 1. For R the reader did not search between the factor that still gives the exact bound ($W=630{,}011{,}751{,}151{,}284$) and the factor of the table. The orchestrator reproduced the three acceptances with its own build of `tree_check_p` (status log, 19 November 2026, 00:26 UTC).

*My own runs* (19 November 2026, 00:34 UTC; `own_runs.sh` and `own_runs.log` in `reductions/integer-ranges-tests-3.zip`): the published member `tree_check_fast.cpp` (sha256 `3f9c86d6c0c806adb081fc9dde31395a9112b7a798a476de89b82b2c162dc436`), built by me with the compile line of the archive (`g++ -O2 -std=c++17 -fopenmp`, g++ 13.3.0), file mode, root given, one thread, on the reader's 19 input files of the sets X12, X20 and R, at the thresholds 4000 and 5040. Exit status 0 at the threshold 4000, that is a false acceptance, for exactly the files with the three scales of the table (5 files: two of them are the same record twice), with "largest leaf bound 180143985094833040/107228562556443 = 1680.000000", "96513414688391105/55531371201024 = 1737.998047" and "251924490631063645/78751468893906 = 3198.981481". At the threshold 5040 the files X12 with $W=17{,}871{,}427{,}092{,}740$, the same plus 1, and $35{,}742{,}854{,}185{,}480$ give "largest leaf bound 5040"; the files X20 with $W=69{,}810{,}262{,}081$, the same plus 1, and $144{,}612{,}945{,}835$ give "2550785/512"; the files R with $W=36$, $630{,}011{,}751{,}151{,}248$ and $630{,}011{,}751{,}151{,}284$ give "255095/54". (The five files R with scales above $10^{16}$ are the reader's inputs for `pb_check.py`; the C++ program refuses them at both thresholds, which is no false acceptance.)

7.3 *What is wrong in Part A, Section 5.1.* The table of the 64-bit quantities gives upper bounds that hold, so the sufficient condition holds. But the column "attained" is wrong in the rows of lines 127 and 133, and the two sentences after the table that begin "As a condition for 'no overflow' it is exact at $k=0$" and "A node with $k$ blocks has at most" do not hold for the program as written: the records that they name (63 free directions with the weight $W$ for both signs) fail condition (C2) in line 123 and never reach the sum of line 133. The reader says this in its Section 2, and I confirm it from the source (7.4). The sentence of Section 0.1, item 3, "wrong acceptance found at $W=\lceil2^{63}/62\rceil$" is true as a statement of what the audit found, and it is not the nearest case.

7.4 *The reader's derivation of $63\cdot2^kW$, checked by me line by line* in the published member (lines 116 to 134; $K=2^k$, $f$ free and $p$ placed directions, $f+p=63$ at level 6).

- Line 116: every stored weight is between 0 and $W$.
- Line 122: `lhs[x]` is a sum of at most $f$ weights, so it is at most $fW$. Line 123: `W*(gap/2)` is at most $pW$. Both are exact if $63W\le2^{63}-1$.
- Line 123 returns unless `lhs[x]` $\le W\,(P^*_z-P_z(x))/2$ for every pattern $z$ and every $x$. At an $x$ with $P_z(x)=P^*_z$ the right side is 0, and `lhs[x]` is the sum, over the free directions, of the weight of that direction and pattern for the sign of $\chi_a(x)$. So each of these weights is 0. Hence in an entry that passes line 123, for every free direction and every pattern at most one of the two weights is not 0.
- Lines 127 to 133: then `tot` $\le KW$; the four sums `S` are at most $\frac K2W$ and the entries of `A` and `Bm` at most $\frac K4W$, so the products of lines 130 to 132 are at most $2KW$; `best` $\le$ `tot`, and `Lsum` $\le fKW$.
- Lines 110 and 120: the two labels of a placed direction add opposite values to their blocks, so a direction adds to $P_z(x)$ only if exactly one of its two blocks belongs to the pattern $z$, and then $\pm1$. A placed direction whose labels lie in two blocks has exactly one of them in $z$ for $\frac K2$ of the $K$ patterns. So `sumP` $\le p\frac K2$, and `2*W*sumP` $\le pKW$.
- Line 134: `(ll)nf*K*W` is $fKW$; the sum of the two terms is at most $(p+f)KW=63KW$, and $-fKW\le N\le63KW$.

So no 64-bit operation of rule (D) overflows if $63\cdot2^kW\le2^{63}-1$, and inside this range the program is exact. This is a reading of the source by the second reader and by me, tested by the reader on three entries; it is not in a report of a third agent, and the proven range of the structure agent ($126\cdot2^kW\le2^{63}-1$, Lemma 2 of `structure/tree-checkers-reading.md`) stays the one that the paper states. It shows how little room there is: X12 attains $63\cdot2^{12}W$, and $63\cdot2^{12}\cdot35{,}742{,}854{,}185{,}480=9{,}223{,}372{,}036{,}854{,}743{,}040\le2^{63}-1<9{,}223{,}372{,}036{,}855{,}001{,}088=63\cdot2^{12}\cdot35{,}742{,}854{,}185{,}481$. So for 12 blocks the first scale outside the range $63\cdot2^kW\le2^{63}-1$ is falsely accepted. **The stated limit cannot be raised by more than a factor of about 2.**

7.5 *What does not change.* The verdict of Section 0.1, item 1: no run is affected. In the streams of the claims $W\le8{,}256$; on the measured streams $126\cdot2^kW\le249{,}984{,}000$, and for the streams that were not measured the margin to the stated limit is at least $2^{23}$ (Part A, Section 4). The ranges of `pb_check.py` are confirmed by the reader as stated.

**8. Four smaller remarks of the second reader**, all right:

- Section 0.2, row 3, speaks of "the nine result files" of `kindD-closures/logs/`: seven of the nine have a header that names sources.
- Section 0.1, item 3, last row of the table, demands "block numbers below 256" of `enode_forced.cpp`, `classnode_forced.cpp` and `dnode_forced.cpp`: only `enode_forced.cpp` has tables that are indexed by a block number.
- Section 0.3, correction 1: the entry number is read in the first of the three places in which the function differs (as `literature/T178-states-reading.md` says).
- `tb_node_check.cpp` (Part B, Section 3.1): for a byte above 127 the function `isdigit` gets a negative argument, which is undefined in C; "glibc answers 'no' and the label is read as free". The engine writes no such byte.

Section 0.3, correction 2, was right when it was written; the file `dnodes_pipe.py` with the sha256 `3a039887...` is in the folder since 18 November 2026, 23:21 UTC (`runners/T178-runner66-package.zip`).

**What the second reader did not check** (its Section 4): Part A beyond Sections 5.1 to 5.3, 5.13 and 7; the tests other than T1 to T4, T19, T20; the measurements of Part A, Section 4; Part B beyond four programs; rules (R), (S), (P) of the C++ checkers, and whether rule (D) as coded is the rule of the theorem; one compiler and one machine. It read version 1; Sections 0.6 to 0.10 and the two follow-up documents have no second reader.

# Part A. Tree programs (report of the sub-agent for part A, unchanged)

*Original title: Integer-range audit, part A: programs that read, check or prepare certificate trees and nodes*

Reductions agent (sub-agent for part A), 18 November 2026. The tests and measurements ran between 22:22 and 22:39 UTC, and the document was written between 22:45 and 23:00 UTC (`date -u` on the machine of the audit).
Part B (record programs, kinds, level 7, arithmetic) is the separate document `integer-ranges-B.md` and is not repeated here.

### 0. Scope, method, words

**What was audited.** Every program of the reductions agent that reads, checks or prepares certificate trees or nodes and that stands behind one of the computational claims C9, C10, C11 of the paper (Section 7 and Appendix J), together with the drivers on whose output lines these claims rely. Programs of the same kind in the same archives on which no claim relies are listed in Section 6 with one line each. The four generators are in Section 5.14.

**Published members.** Every source was taken from a zip of the shared folder (directory `reductions/`), unpacked under `/tmp/auditA/z/`. The published programs were not changed. Where a working copy exists under `/home/factory-user/work/hats/d6/`, it was compared with the published member. All working copies of the audited programs have the sha256 of the published member, with these exceptions: `d6/ex/dnodes_run.py` (sha256 begins a11026e9) differs from the published `dnodes_run.py` in the lines that set directories only; `d6/pbbr.cpp` (sha256 begins 2a8763df) is not published at all; and the two earlier states of `tree_check_fast.cpp` (Section 5.1, point 1) exist only as local backups.

**Words for the basis of a statement.**

- **tested**: a run on this machine, with the input and the log stored in `/home/factory-user/work/hats/audit/A/` (Section 9).
- **read**: read from the source of the published member, with line numbers.
- **measured**: counted on stored bytes, or on streams produced again with the published generator and found identical to the manifest of the claim (byte count and sha256).
- **assumed**: neither of these; the reason is given.

**Numbers of tests and of tree sets.** T1 to T22 without brackets are the tests of this audit. (T19), (T178), (T80) and (T14) in brackets are the tree sets of Claim C11.

**Notation.** $d$ is the level, $M=2^d$ the number of points, $n=2(M-1)$ the number of labels. A node has $k$ blocks, $K=2^k$ keep patterns, $f$ free directions and $p=M-1-f$ placed directions. All runs of the claims are at level 6: $M=64$, $n=126$, $f+p=63$. A certificate of rule (D) carries the scale $W$ and weights $w$ with $0\le w\le W$.

**Machine of the audit.** g++ 13.3.0 (`-O2 -std=c++17 -fopenmp`), Python 3.12.3, numpy 2.5.4, glibc. At most 2 threads were used.

### 1. Result in brief

1. **No place was found where a run of the chain could have been affected.** In every run of a claim the scale and the number of blocks are far inside the range in which the checkers compute exactly. On every stream that could be measured the margin is a factor of more than $2^{35}$ for the C++ checker and more than $2^{41}$ for the Python checker. For the streams that are not stored the margin follows from bounds, not from a measurement, and is more than $2^{23}$ for the C++ checker and more than $2^{37}$ for the Python checker (Section 4).
2. The two known defects are confirmed and their ranges are derived from the source (Sections 5.1 and 5.3). The author's two bounds are correct and not sharp. For `pb_check.py` the audit finds more: only one of the two conditions is needed for soundness, and the sentence of Appendix G that a record without weights is evaluated exactly by this program is not true for every $W$ (Section 7, items 1 and 2).
3. Apart from the scale, the reading of the C++ checkers has tolerances that no document states: a direction number is read modulo $2^{32}$, text after the digits of $W$ is ignored, the last of several lines `W` counts, a decimal threshold is cut at the point, and a block name outside `0-9a-z` ends the program with a memory fault. None of these forms occurs in a stream of the claims that could be measured (Section 4), and none of them leads to a wrong acceptance in the tests.
4. One statement of provenance in Appendix J is imprecise: for 38 of the 1,013 trees of (T178) the result files name two earlier states of `tree_check_fast.cpp` that are not published; for the other 975 the manifest names no checker (Section 7, item 5).

### 2. Summary table

Verdict words: **every input** means exact for every input; **runs** means exact in the runs of the claim, with the margin of Section 4, and not exact for every input; **not shown** is used where it applies.

| program | zip:member (one of the copies) | sha256 | language | claims | verdict | basis |
|---|---|---|---|---|---|---|
| `tree_check_fast.cpp` | `kindD-closures.zip:kindD-closures/tree_check_fast.cpp` | `3f9c86d6c0c806adb081fc9dde31395a9112b7a798a476de89b82b2c162dc436` | C++ | C10 (R3', R4'), C11 (T178, T80, T14) | runs | range read and derived; defect tested; streams measured |
| `tree_check_p.cpp` | `tree-check-p.zip:tree-check-p/tree_check_p.cpp` | `cddc92b8d654f24a6092a8b5fff7ec2a55e6143b9962ab71ff1df710b39f222e` | C++ | none | not exact for every input; same range as `tree_check_fast.cpp` | read, tested |
| `pb_check.py` | `d6-code-logs.zip:pb_check.py` | `792290d027e95a4741ab632f7475e91f30ddedf6cd7922e3cc8da0ea091ff265` | Python, numpy int64 | C10 (R3, R4), C11 (T19) | runs | range read and derived; defect tested; streams measured |
| `tree_check.py` | `d6-code-logs.zip:tree_check.py` | `4ddb72856f62607adb4fd81b44711d673f0bc4e274babbca69aebd9a9571a8ca` | Python | C10 (R3, R4) | own arithmetic: every input; leaf verdict as `pb_check.py`: runs | read, tested |
| `tree_check_stream.py` (first version) | `class-node-trees-4725.zip:tools/tree_check_stream.py` | `22ed87b64dd91b8ed2a0e67b785448ae911c7542e8b47c9ce1daa77e9d349c9d` | Python | C11 (T19) | as `tree_check.py` | read |
| `tree_check_stream.py` (with rule (R)) | `kindD-closures.zip:kindD-closures/tree_check_stream.py` | `0edd79a30d17b9b2cf0ca364dc5cb595d31254659ed4f27d2d298df49ac2acc2` | Python | none | as `tree_check.py` | read, tested |
| `check_class_trees.py` | `class-node-trees-4725.zip:tools/check_class_trees.py` | `7329f461ce64f937da4f096720b7396b318aa1d45d73e8c8053356c146b7838f` | Python | C11 (T19) | every input (own part) | read |
| `structure_check.py` | `d6-code-logs.zip:structure_check.py` | `4c00d356eabb5ad3b53bc6fbcae2eac7c3e034756dba136c253f422f1caed39f` | Python | C9, C10 (R3) | every input (own part); steps 4 and 5 as `pb_check.py`: runs | read |
| `twisted_check.py` | `d6-code-logs.zip:twisted_check.py` | `5a0877ce251c64ed10f5cc3607253e82fcf92527eb7d69e7be70cbb10c58f121` | Python | C10 (R4) | every input (own part) | read |
| `w2_level6.py` | `level7-w2.zip:level7-w2/level6/w2_level6.py` | `d769f1ae87f88f1faf815e9835aa53bd4bc25b4bab3ba48c00497a25235b816c` | Python | C10 (R3', R4') | every input (own part) | read; run again |
| `dnodes_run.py` | `kindD-closures.zip:kindD-closures/dnodes_run.py` | `a5b305a2824c2e920c7ff5e044bef60c93daa9818b179893b692e33bb361600b` | Python | C11 (T178) | every input (own part) | read |
| `dnodes_pipe.py` | `kindD-closures.zip:kindD-closures/dnodes_pipe.py` | `eeb4fb2d7666b1af61bb39985e71c2d6aa4165b6e69a0a38b787b31653f9bd97` | Python | C11 (T178) | every input (own part) | read |
| `dnodes_pipe.py` (kind E) | `kindE-closures.zip:kindE-closures/src/dnodes_pipe.py` | `cfbb0c3e2abc174a5aedde3822ac59577ea4477d886856f2c7d6a1100e6aa050` | Python | C11 (T80) | every input (own part) | read |
| `enodes_run.py` | `kindE-check-packet.zip:kindE-check-packet/enodes_run.py` | `b5ad817b40a74ea481dcb30f3ed1270cbe1219f40116e625ff8e6809fb77fea1` | Python | C11 (T80) | every input (own part) | read |
| `et_pipe.py` | `kindE-closures.zip:kindE-closures/src/et_pipe.py` | `95c369885ad5682ed8ebaf2884f3936567268f7b011fb80e690483b014edd3ac` | Python | C11 (T80) | every input (own part) | read |
| `e_designs_check.py` | `kindE-check-packet.zip:kindE-check-packet/e_designs_check.py` | `de011e34e772789ba9c0923b4473e41443c8051a97fc8e27854b7f4b07544448` | Python | C11 (T80) | every input (own part) | read |
| `check_line.sh` | `kindE-check-packet.zip:kindE-check-packet/check_line.sh` | `a7518e18d29075ed4908868f5d75d6b005543459416d9f5689ab3853f209b696` | bash | C11 (T80) | no arithmetic | read |
| `compare_results.py` | `kindE-results/kE_designs_check.zip:kE_designs_check/compare_results.py` | `cee0c3d898fe49d084efba3a6f9cb84ae1410ba8f57adaa8d86eac6cda0cbb35` | Python | C11 (T80) | every input | read |
| `l6b_close.py` | `corollary-S8E.zip:corollary-S8E/l6b/l6b_close.py` | `4f5f7eef5fdb0e88b2ecc0cee077248bc36c2962ba55923bafa4d4fa17a05980` | Python | C11 (T14) | every input (own part) | read; streams produced again |
| `twisted_nodes.py` | `d6-code-logs.zip:twisted_nodes.py` | `19b0e410e39c6ecb2284b461be4eb29db812daaa5d7cd01fe6650a2cdacd92cf` | Python | C10 (R4) | every input | read |
| `typeB_universal.py` | `d6-code-logs.zip:typeB_universal.py` | `b8e8ec5c707e932c1b86554d50acbe64e4e5a60a523a1e334f3ba2474315b33c` | Python | C9 | every input | read |
| `typeB_orbits.py` | `d6-code-logs.zip:typeB_orbits.py` | `4b94e1ff2b712013c8163ce2aa0e2ae2d348a0374efeb4e8121e5794a1fce884` | Python | C9 | every input | read |
| `typeB_maps.py` | `d6-code-logs.zip:typeB_maps.py` | `ff36174ee38cd535812f54837f7111ce5b1b90ece4fe137d838497a26eaf72cc` | Python | C9 | every input | read |
| `rigidity.py` (function `H`) | `d6-code-logs.zip:rigidity.py` | `ef51d5517264de434bbc47c4c50506c55ca8ca82f999cdd5e710b894476e8caf` | Python, numpy int64 | imported by the three programs above | every input at the levels used | read |
| `classnode_forced.cpp` | `class-node-trees-4725.zip:s6/classnode_forced.cpp` | `735b4e14346dd51876104b3f22d045b2579c62b6f7f52994bed86c73b7b42f54` | C++ | C9 | runs (node files measured); reading of the node line is unchecked | read, measured |
| `dnode_forced.cpp` | `kindD-closures.zip:kindD-closures/extra/dnode_forced.cpp` | `ec4bd213b6e291eb170fb78681c32560b41ae2a9a4d58dffb0ffebfb54e6486c` | C++ | C9 | runs; as above | read, measured |
| `enode_forced.cpp` | `corollary-S8E.zip:corollary-S8E/enode_forced.cpp` | `4a610541e8e52b214a6c1b697417cdd458cb087a47292e117f5aad0593bf4772` | C++ | C9 | runs; as above | read, measured |
| `lemma0.cpp` | `class-node-trees-4725.zip:s6/lemma0.cpp` | `a9603c819837be977a3e5488bb1fd70bae631bbf5a20565bee3b7c05d24dfa7c` | C++ | C9 | every input (it reads none) | read |
| `pbb.cpp` version 15 | `d6-code-logs.zip:pbb.cpp` | `cb00068f135fd8d01d80b50f587c05ac70559f663b3936566e0ee8e7ec5b56ab` | C++ | generator: decides nothing | $W\le8256$ at 128 rounds | read |
| `pbb.cpp` version 17 | `kindD-closures.zip:kindD-closures/pbb.cpp` | `1317f74b959b759d67949f7ff996ef11dca398771cd9d5e2849c17e78f2be810` | C++ | generator | $W\le8256$ at 128 rounds | read, measured |
| `pbb19.cpp` | `level7-plateau-own.zip:level7-plateau-own/src/pbb19.cpp` | `d348be4b3a348d85ebb025e306ae3ec0192556598701ecd11efcf2a0ea7f6d9c` | C++ | generator, no claim | $W\le8256$ at 128 rounds | read |
| `pb.cpp` | `d6-code-logs.zip:pb.cpp` | `bc199b1cefa6bb8889f9c298f210305d4c5e4a9f11a11e0be45fe95e07d7b298` | C++ | generator, no claim | $W\le1+\dots+R$ | read |

Copies with the same sha256: `tree_check_fast.cpp` is one file in five archives (`kindD-closures.zip`, `kindE-check-packet.zip`, `kindE-closures.zip` under `src/`, `level7-trees.zip` under `src/`, `level7-w2.zip` under `level6/`). `tree_check_p.cpp` is also in `level7-plateau-own.zip` under `src/`. `pb_check.py` and `tree_check.py` are also in `class-node-trees-4725.zip` under `tools/` and in `kindD-closures.zip`. `pbb.cpp` version 15 is also in `class-node-trees-4725.zip` under `tools/`; version 17 is also in `kindE-closures.zip`, `level7-trees.zip` and `level7-w2.zip`. `rigidity.py` is also in `level7-w2.zip`.

Sha256 of the zips: `d6-code-logs.zip` f13e2cfe767d309350f5d2dc29f7e3297f5164b06fa199a0f0060881bc72ca29; `class-node-trees-4725.zip` fe69e8446972a97b53213e308b3e338a5b43320d1aae28cc239cf0dbb2941aab; `kindD-closures.zip` 0369b4526caf4d753fabbb467fd6b46174f76b02bdf7f32f2979bb131e710590; `kindE-closures.zip` 8333ce4da0f630cd6507c666b357b7fdab18ce719ca263f1693c071cf43b739a; `kindE-check-packet.zip` 26b494e9ab1d35c2e853985fb59974cfe1ae5969c591c0776ef5bb2501e59dfe; `kindE-results/kE_designs_check.zip` 3c55ad84109565bc1407872c184f4481332992be1beeb93cf2a1ab1541f17d8a; `kindE-results/kE_R-A.zip` e0dcf945f451e62ce06df4b3f68f4710bc7dd877b2a80ec0a33499d67d27b82d; `level7-w2.zip` 5501fb307533886256d7f79bff9a9d1b16cba7670cb762bbe45e520639c9eea3; `corollary-S8E.zip` 5e69a85a9505051ccc7758492cb7ff216ec4e8505e74367d15424d9abafa0ed6. The other zips are named in Section 6 by the first eight digits of their sha256.

### 3. Which program stands behind which claim

Read from Section 7 of the paper and from Appendix J.

- **C9** (the nodes): `structure_check.py` (steps 1, 2 and 6), `typeB_universal.py`, `typeB_orbits.py`, `typeB_maps.py`, `classnode_forced.cpp`, `dnode_forced.cpp`, `enode_forced.cpp`, `lemma0.cpp`. The program `theoremR_check_d.py` (`level7-w2.zip`, sha256 598a404dc5408b7cbf477b094d4ba36c41c383206b787090c3c0aa9c7b75d20e) belongs to the rule functions and may also be in part B; here only one remark: its numpy arrays hold characters $\pm1$ and sums of at most $2\cdot127$ of them, and its results are fractions of Python integers (read).
- **C10**: Propositions R3 and R4 at 4725: `pb_check.py`, `tree_check.py`, `structure_check.py` (steps 3, 4, 5), `twisted_check.py`, `twisted_nodes.py`. Propositions R3' and R4' at $\frac{47171}{10}$ and 4712: `tree_check_fast.cpp` with the driver `w2_level6.py`.
- **C11**: (T19): `tree_check_stream.py` (first version) with `pb_check.py`, `tree_check.py` and `check_class_trees.py`. (T178): `tree_check_fast.cpp` with `dnodes_run.py` and `dnodes_pipe.py`. (T80): `tree_check_fast.cpp` on the designs agent's 104 certificates (`e_designs_check.py`, `check_line.sh`, `compare_results.py`, roots from `enodes_run.py`), and the fourth combination of `kindE-closures.zip` (`enodes_run.py`, `et_pipe.py`, `dnodes_pipe.py`). (T14): `tree_check_fast.cpp` with `l6b_close.py`.
- **C12**: none of the reductions agent's tree programs is relied on.

### 4. The streams of the claims: what was measured

The program `streamscan.cpp` (written for this audit, Section 9) reads every entry of a stream and reports the largest $W$, the largest weight, the largest number of blocks and of free directions at a leaf of rule (D), the largest products per leaf, and every form that a tolerant parser could read differently. In all sets of the table: every line `W` has the strict form `W <digits>`; every leaf of rule (D) has exactly one line `W`; no weight is above the $W$ of its entry; no pattern number is $2^k$ or more; no triple (direction, sign, pattern) is repeated; every block string has 126 characters from `0-9a-z.`, numbered in order of first appearance; no direction is half placed; no entry has a `SYM` line; the largest direction number in a `w` or `BRANCH` line is 63.

The products are the largest values over the leaves, not products of the largest factors. The margin is $2^{63}$ divided by the product, as a power of two rounded down to one decimal.

| stream set (claim, reading program) | stored | leaves of rule (D) | largest $W$ | largest weight | most blocks | most free directions | largest $126\cdot2^kW$ (margin, C++) | largest $fW$ (margin) | largest $2^{k+1}W$ (margin) |
|---|---|---|---|---|---|---|---|---|---|
| `typeB_split_tree_4725.txt` (C10 R3 class (ii); `tree_check.py`) | yes | 12,524 entries, the root listed twice | 528 | 528 | 10 | 23 | 4,080,384 ($2^{41.0}$) | 11,088 ($2^{49.5}$) | 64,768 ($2^{47.0}$) |
| 128 files `twisted_trees/node_*.txt` (C10 R4; `tree_check.py`) | yes | 6,896 | 15 at a leaf (528 in entries with a `BRANCH` line) | 528 | 7 | 19 | 120,960 ($2^{46.1}$) | 255 ($2^{55.0}$) | 1,920 ($2^{52.0}$) |
| `typeB_twisted_certs.txt` (C10 R3 classes (iii), (iv); `pb_check.py`) | yes | 2 | 8,256 | 8,256 | 4 | 23 | 16,644,096 ($2^{39.0}$) | 189,888 ($2^{45.4}$) | 264,192 ($2^{44.9}$) |
| own trees of `class-node-trees-4725.zip`, 16 files (C11 T19; `tree_check_stream.py`) | 16 of 19 | 5,596 | 8,256 | 8,256 | 8 | 27 | 33,288,192 ($2^{38.0}$) | 222,912 ($2^{45.2}$) | 528,384 ($2^{43.9}$) |
| the designs agent's trees `universal-node-trees-v2.zip`, 20 files (C11 T19; `tree_check_stream.py`) | 17 with weights, the 3 large ones as skeletons with every line `W` and no weights | 643,464 | 8,256 | 4,753 (stored weights) | 11 | 27 | 230,307,840 ($2^{35.2}$) | 203,200 ($2^{45.3}$) | 3,655,680 ($2^{41.1}$) |
| `kindD-closures.zip`, 915 stored trees (C11 T178; `tree_check_fast`) | 915 of 1,013 | 38,965 | 8,256 | 8,256 | 9 | 27 | 66,576,384 ($2^{37.0}$) | 222,912 | 1,056,768 |
| `kindE-closures.zip`, 71 stored trees (C11 T80, fourth combination; `tree_check_fast`) | 71 of 104 | 2,119 | 8,256 | 8,256 | 9 | 21 | 249,984,000 ($2^{35.1}$) | 173,376 | 3,968,000 |
| the designs agent's `theoremE-trees-final.zip`, 72 certificates (C11 T80; `tree_check_fast`) | 72 of 104 | 2,732 | 5,565 | 5,565 | 9 | 21 | 47,190,528 ($2^{37.5}$) | 111,300 | 749,056 |
| the 3 streams of R3' (C10; `tree_check_fast`) | no; produced again, identical | 26,294 | 8,256 | 8,256 | 10 | 23 | 102,057,984 ($2^{36.3}$) | 189,888 | 1,619,968 |
| the 128 streams of R4' (C10; `tree_check_fast`) | no; produced again, identical | 55,024 | 21 at a leaf (8,256 in entries with a `BRANCH` line) | 8,256 | 9 | 19 | 169,344 ($2^{45.6}$) | 357 | 2,688 |
| the 14 streams of (T14) (C11; `tree_check_fast`) | no; produced again, identical | 169,352 entries, the root listed twice in 6 streams | 8,256 | 8,256 | 11 | 27 | 121,008,384 ($2^{36.1}$) | 222,912 | 1,920,768 |

**Streams produced again.** The 131 streams of R3' and R4' were written again with the published `w2_level6.py` and the published `pbb.cpp` version 17. All 131 lines of the new manifest (name, threshold, counts, largest leaf bound, byte count, sha256) are identical to the published `manifest.txt` of `level7-w2.zip` (measured; `streamscan_w2.log`). The 14 streams of (T14) were written again with the command of `l6b_close.py` (`pbb raw 128 4724.8615 rec 1 40`). All 14 have the byte count and the sha256 of `corollary-S8E.zip:corollary-S8E/l6b/manifest.txt`, 1,458,489,418 bytes together, with 4,644 inner nodes and 169,346 leaves (measured; `l6b_scan.log`). The 131 streams were read again by the published checker, because the driver calls it and the manifest lines carry its counts. The 14 streams were scanned only.

**Not measured, because the bytes are not stored and were not produced again.**

| streams | what bounds $W$ | what bounds the blocks | worst case of $126\cdot2^kW$ (margin) |
|---|---|---|---|
| 3 large own trees of (T19) (476 MB, 924 MB, 2.79 GB), read by `tree_check_stream.py` | $W\le8256$: `pbb` version 15 with 128 rounds (README line 29; Section 5.14; read) | 11, 10 and 10 blocks, printed by the checker in its logs | for the Python checker: $fW\le63\cdot8256=520{,}128$ ($2^{44.0}$), $2^{k+1}W\le2^{12}\cdot8256=33{,}816{,}576$ ($2^{37.9}$) |
| the weights of the designs agent's 3 large trees of (T19) (460 MB, 903 MB, 2.77 GB) | every line `W` is in the stored skeletons: $W\le8256$ (measured, assuming that the skeleton has the lines `W` of the full file) | 11 (measured on the skeletons) | as the row of the table; a weight above $W$ makes `pb_check.py` fail (C1) |
| 98 large trees of (T178) (18.6 GB with the stored ones) | $W\le8256$: `pbb` with 128 rounds (read; for the 10 lines of the pipe machines the generator was version 16, sha256 begins d3d26938, not published; its local backup has the same lines 54, 59, 72) | at most 11, field `maxk` of every manifest line, printed by the checker | $126\cdot2^{11}\cdot8256=2{,}130{,}444{,}288$ ($2^{32.0}$) |
| the designs agent's 32 large streams of (T80) (65.7 GB), read by `tree_check_fast` | $W\le8256$: the designs agent's generator adds `W += r` over at most 128 rounds (`fpbound.hpp` lines 43, 44, 51, 63 and `nclose.cpp` line 87 in `designs/tests/theoremE-trees-final.zip`; `check_line.sh` line 16 gives `--rounds 128`; only these lines were read) | at most 13: all 32 `RESULT` lines print the largest number of blocks at a leaf (20 lines with 11, 10 with 12, 2 with 13) | $126\cdot2^{13}\cdot8256=8{,}521{,}777{,}152$ ($2^{30.0}$) |
| 33 large own streams of (T80), fourth combination | $W\le8256$: `pbb` version 17 with 128 rounds (read) | at most 13 in the 19 stored checker lines (`stream/pipe_*.chk`); for the other 14 only the limit 20 of the checker | $126\cdot2^{20}\cdot8256=1{,}090{,}787{,}475{,}456$ ($2^{23.0}$) |

The Python checker read only the trees of C10 (R3, R4) and of (T19). Its two conditions of Section 5.3 hold there with a factor of more than $2^{37}$ in every case.

### 5. The programs

#### 5.1 `tree_check_fast.cpp`

**1. Identity.** One published version, sha256 `3f9c86d6c0c806adb081fc9dde31395a9112b7a798a476de89b82b2c162dc436`, 245 lines, C++17 with OpenMP, in five archives (Section 2). Claims: C10 (R3', R4'), C11 (T178, T80, T14). Two earlier states were used in runs of (T178) and are not published: sha256 `026ac9c9cecbdf7823461188bdf57caefdb19513e9b100874f307394ca4892d4` (rules (F) and (D)) and `189a8b397fd4e047a4cb6e24e12f56bec596a4cad857e00a0e2617d1d7b303c4` (with rule (R)). They exist as the local backups `d6/tree_check_fast.cpp.v1bak` and `.v2bak`. The function `analyse` for rule (D) is the same text in all three states (compared with `diff`), so everything below on rule (D) holds for them too (read; test T22).

**2. Fixed-width quantities of rule (D)** (function `analyse`, lines 88 to 141). The basis of the table is one observation (read from line 110): the label $(a,1)$ adds $\chi_a(x)$ to its block and the label $(a,0)$ adds $-\chi_a(x)$ to its block. A direction with both labels in kept blocks, or both in dropped blocks, adds nothing to $P_z(x)$; a direction with exactly one label kept adds $\pm1$. Hence $|P_z(x)|\le p$. Since $\sum_x\chi_a(x)=0$ for $a\ne0$, the maximum satisfies $0\le P^*_z\le p$, and the gap satisfies $0\le P^*_z-P_z(x)\le2p$.

| line | quantity | type | range for every input that reaches the line | attained |
|---|---|---|---|---|
| 94 | $W$ | `long long`, from `atoll` | $1\le W\le2^{63}-1$ after the test of line 107 | |
| 110 | $v_i(x)$ | `int` | absolute value at most the number of labels of block $i$, at most $2p\le n$ | |
| 115, 116 | pattern $z$, weight | `long long`, from `strtoll` | used only if $0\le z<K$ and $0\le w\le W$ | |
| 119 | $P_z(x)$ | `int` | absolute value at most $p$ | |
| 120 | $P^*_z$; `sumP` | `int`; `long long` | $0..p$; $0..pK$ | |
| 122 | `lhs[x]`, a sum of at most $f$ weights | `long long` | $0..fW$ | yes, all weights $W$ |
| 123 | `gap`; `W*(gap/2)` | `int`; `long long` | $0..2p$; $0..pW$ | |
| 127 | `tot`, the sum of both weights over all patterns | `long long` | $0..2KW$ | yes |
| 128 | `S1p`, `S1m`, `S0p`, `S0m`; entries of `A`, `Bm` | `long long` | $0..\frac K2W$; $0..\frac K4W$ | yes |
| 130 to 132 | `2*(S+S)`, `4*(A+Bm)`, `best` | `long long` | $0..2KW$ | yes |
| 133 | `Lsum` | `long long` | $0..2fKW$ | yes, all weights $W$ |
| 134 | `2*W*sumP` | `long long` | $0..2pKW$ | no, since $P^*_0=0$ |
| 134 | `(ll)nf*K*W` | `long long` | $fKW$ | yes |
| 134 | the sum of the last two; $N$ | `long long` | at most $(2p+f)KW=(n-f)KW$; $-fKW\le N\le(n-f)KW$ | |
| 136 | `den` $=4nKW$; `num` | `__int128` | below $2^{92}$; below $2^{105}$ in absolute value (level 6, $k\le20$, $W<2^{63}$) | |
| 139 | `num`, `den` after division by their gcd | cast to `long long` | accepted only if both are at most $9\cdot10^{18}<2^{63}$ | |
| 149, 236 | the two products of the comparison with the threshold | `__int128` | below $2^{126}$ | |
| 151, 240 | the two products that find the largest leaf bound | `__int128` | below $2^{126}$ | |
| 113, 119 | indices `(size_t)nf*K`, `(size_t)i*M+x` | `size_t` | at most $63\cdot2^{20}$ | |

Every 64-bit value is therefore at most $\max(f,p)\,W$ (lines 122, 123) or at most $\max(2,2f,n-f)\,KW$ (lines 127 to 134) in absolute value, and both are at most $nKW$. **So no 64-bit operation of rule (D) overflows if $n\,2^kW\le2^{63}-1$; at level 6 this is $126\cdot2^kW\le2^{63}-1$.** With the limit $k\le20$ of line 106 it holds for every $W\le\lfloor(2^{63}-1)/(126\cdot2^{20})\rfloor=69{,}810{,}262{,}081$. This is derived here from the source (read), and it is the criterion that Appendix G quotes from the structure agent.

*The author's bound* ($W<2^{33}$ with at most 20 blocks, every intermediate value below $2^{29}W$): **correct**. The table gives the smaller constant $126\cdot2^{20}<2^{27}$. **Not sharp**: the derived range is wider by the factor $69{,}810{,}262{,}081/2^{33}=8.13$.

*How sharp is the derived condition.* As a condition for "no overflow" it is exact at $k=0$: 63 free directions with the weight $W$ for both signs give `Lsum` $=126W$. A node with $k$ blocks has at most $63-\lceil k/2\rceil$ free directions, so at $k=20$ an input can force at most $106\cdot2^{20}W$, and the condition is within the factor $126/106<1.19$ of the exact one. As a condition for "no wrong verdict" it is not sharp: an overflow in `Lsum` alone, with `lhs` exact, leaves condition (C2) exact. The first wrong acceptance that was found needs an overflow in `lhs` (point 6, test T4, at $62W\ge2^{63}$ with $k=0$). The set of inputs between "no overflow" and "wrong acceptance" was not characterised.

*Other fixed-width holdings* (read):

- Entry numbers: `atoll` on the `NODE` line and `strtoll` on `BRANCH`, `RULER` and `SYM` lines. They are used only to match lines to entries. The largest entry number in the measured streams is 487,913.
- File mode keeps the index of an entry in an `int` (lines 210, 218). It needs fewer than $2^{31}$ entries in one file. An entry has more than 130 bytes, so such a file would have more than 279 GB; the largest stream of the claims has 8.71 GB, and the largest measured one has 125,603 entries. Stream mode has no such index; its counters are `long long`.
- Rule (R) (`analyseR`, lines 69 to 86): all numbers are read with `strtoll` and tested against their ranges before use ($0\le p\le63$, $1\le u,v\le63$, $1\le n_D\le48$, directions strictly increasing and at most 63). The sums are `int` with absolute value at most 96, and the numerator is $10335+20S+80(48-n_D)$. Nothing can overflow.
- Rule (S) (`symImage`, lines 59 to 67): nine numbers, each tested against its range before use.
- The inner nodes: the direction is tested to lie in $1..M-1$ and to be free (lines 168, 224); the number of blocks of a child is at most 36 (test `k+2>36`).

**3. Is an overflow noticed?** No. The program is compiled without overflow checks, a signed overflow is undefined behaviour in C++, and with g++ 13 at `-O2` on this machine the values wrapped silently (tested). The only guard is the test of line 139, which rejects a leaf whose reduced numerator or denominator exceeds $9\cdot10^{18}$. It turns many wrapped results into a rejection (tests T2, T5, T6) and it is not a protection (test T4).

**4. Floating point.** Two places. Line 139 compares with `(i128)9e18`: the constant is a double, $9\cdot10^{18}=9\cdot5^{18}\cdot2^{18}$ is represented exactly, and the test can only reject. Lines 197 and 242 print the largest leaf bound as a decimal; this is display only. The comparison with the threshold and the choice of the largest leaf bound are made on fractions in 128-bit integers. Exact (read).

**5. Verdict.** Exact in the runs of the claims, with a margin of more than $2^{35}$ on every measured stream and of more than $2^{30}$, $2^{32}$ or $2^{23}$ on the streams that were not measured (Section 4, second table; these rest on the reading of the generators and on the block counts that the checker printed). Not exact for every input.

**6. Reading of the input and break tests** (all tested with the published source built on this machine; inputs `tests/t01` to `t15`, log `tests.log`; both file mode and stream mode where the log says so).

| what | behaviour | test and outcome |
|---|---|---|
| scale at the node without placed labels, 63 directions with weight $W$ for both signs, $W=\lfloor(2^{63}-1)/63\rfloor$ and $W+1$ | no overflow in `lhs` for the first; the second wraps | T1, T2: both rejected at 4000 |
| the same with 62 directions, $W=\lceil2^{63}/62\rceil-1$ and $W=\lceil2^{63}/62\rceil=148{,}764{,}065{,}110{,}560{,}901$ | $62W$ wraps to a negative `lhs`, so (C2) passes; $N=-61W$ exactly | T3: rejected. **T4: accepted at 4000 with the largest leaf bound $\frac{5200}3$**, in file mode and stream mode. The statement is false: the node without placed labels has completions with the value 4725. The two earlier states of the program give the same (T22). This is the known defect in a second form; $W$ is about $2^{57.05}$. |
| $W\ge2^{63}$ (`W 9223372036854775808`, `W 18446744073709551617`), no weights | `atoll` of glibc returns $2^{63}-1$; then $63W$ wraps | T5, T6: rejected at 5040 and at 4000. A valid record is refused; nothing is accepted. A parser that wraps would read the second as $W=1$. |
| a weight $2^{63}$ with $W=1$; a negative weight | `strtoll` saturates; test of line 116 | T7, T8: rejected |
| a line `W` with text after the digits; several lines `W` | `atoll` stops at the first character that is not a digit; the last line `W` counts (read, line 94) | not in any measured stream |
| direction $a+2^{32}$ in a weight line | `atoi` (line 95) returns $a$ on this machine | T11: **accepted as the same certificate**. `pb_check.py` rejects the entry. The verdict is true for the entry read as direction $a$; another parser reads other bytes. |
| direction $a+2^{32}$ in a `BRANCH` line | `(int)strtol` (lines 186, 212) cuts to $a$ | T14: accepted, file and stream mode. The Python walkers end with an `IndexError`. |
| a negative direction in a `BRANCH` line | taken as "no `BRANCH` line" | T15: rejected |
| a block name outside `0-9a-z` (`A`) | `canon` and `nblocks` use the index $-1$ of a local array (lines 55, 56) | T12: **exit status 139 (memory fault)** in file mode and stream mode, no output. No acceptance. In the measured streams no such character occurs. |
| threshold | `atoll` for numerator and denominator (line 203); a denominator $\le0$ gives exit status 2; the numerator is not tested | T9, T21: `5039.9` is read as 5039 and `4553.9` as 4553 (stricter than written, so no wrong acceptance); `5040/1x` is read as $\frac{5040}1$; `5040/0` and `-5040/-1` give exit status 2; `abc` is read as 0 and everything fails; a numerator of 23 digits is read as $2^{63}-1$ and the leaf is accepted with the threshold printed as it was typed; with a denominator of 23 digits as well, both are read as $2^{63}-1$ and the leaf is rejected; $\frac{15120}3$ accepts and $\frac{15119}3$ rejects the bound 5040; $\frac{13660}3$ accepts and $\frac{13659}3$ rejects the bound $\frac{13660}3$ |
| the thresholds of the claims | `4725`, `47171/10`, `4712`, `3515297/744` | read exactly by `atoll` (read) |

#### 5.2 `tree_check_p.cpp`

**1.** sha256 `cddc92b8d654f24a6092a8b5fff7ec2a55e6143b9962ab71ff1df710b39f222e`, 307 lines, C++17 with OpenMP; `tree-check-p.zip:tree-check-p/tree_check_p.cpp` and `level7-plateau-own.zip:level7-plateau-own/src/tree_check_p.cpp`. No claim relies on it: Claim C12 rests on the designs agent's generator with `treecheck2p` and `treechk6`.

**2 to 5.** The function `analyse` is the text of `tree_check_fast.cpp` apart from the dispatch to rule (P); its lines are 50 higher (the test `k>20` is line 156, the weight test line 166, `lhs` line 172, $N$ line 184, `den` line 186, the guard line 189). Everything in 5.1 holds with the same range: no overflow if $126\cdot2^kW\le2^{63}-1$ (read). Rule (P) (`analyseP`, from line 82): every numeric token must consist of at most 9 digits, so no conversion can overflow; the table `histK[40]` is indexed by a number of at most 32. Exact for every input in rule (P) (read).

**6.** Every test of 5.1 was run with this program as well, with the same outcomes (tested; T4 is accepted with "largest leaf bound 5200/3", T12 ends with exit status 139).

#### 5.3 `pb_check.py`

**1.** sha256 `792290d027e95a4741ab632f7475e91f30ddedf6cd7922e3cc8da0ea091ff265`, 97 lines, Python with numpy; in `d6-code-logs.zip`, `class-node-trees-4725.zip` (`tools/`) and `kindD-closures.zip`. Claims: C10 (R3 steps 4 and 5, R4) and C11 (T19) through the walkers of 5.4 and 5.5.

**2. Arrays and other holdings** (function `analyse`, lines 17 to 69). Every numpy array is created with `dtype=np.int64`.

| line | array or value | type | largest entry | remark |
|---|---|---|---|---|
| 26 | `chi` | int64, $M\times M$ | $\pm1$ | |
| 27 to 30 | `v` | int64, $k\times M$ | absolute value at most $2p$ | |
| 31 | `Z` | int64, $K\times k$ | 0 or 1 | no limit on $k$ other than the 36 block names; memory $8kK$ bytes |
| 32 | `P = Z @ v`; `Ps`; `gap` | int64 | $\le p$; $0..p$; $0..2p$ | |
| 34 | `g = gap // 2` | int64 | $0..p\le63$ | |
| 37, 42 | `wp[a][z]`, `wm[a][z]` | int64, length $K$ | the number of the file | a number outside $[-2^{63},2^{63})$ raises `OverflowError` (T7); the range $[0,W]$ is tested at line 43 |
| 44, 45 | `lhs`, the sum over the free directions | int64, $K\times M$ | $0..fW$ if (C1) holds | silent wrap |
| 46 | `W * g` | Python integer times int64 array | $0..pW$ | $W\ge2^{63}$ raises `OverflowError` (T5, T6); below that, silent wrap |
| 46 | `tight` | Python integer | at most $KM$ | |
| 51 | `wp[a] + wm[a]`; its `.sum()` | int64 | $0..2W$; $0..2KW$ | silent wrap |
| 54 | two `.sum()` and their sum | int64 scalars | $0..\frac K2W$ each; $0..KW$ | the scalar addition prints `RuntimeWarning: overflow encountered in scalar add` and goes on with the wrapped value |
| 60 | two `.sum()` and their sum | int64 scalars | $0..\frac K4W$ each; $0..\frac K2W$ | as line 54 |
| 51 to 62 | `int(...)`, the factors 2 and 4, `best`, `Lsum` | Python integers | unlimited | exact once the int64 value is given |
| 63 | `Ps.sum()` | int64, then Python integer | $0..pK$ | |
| 63, 64 | $N$, `bound` | Python integer, `Fraction` | unlimited | exact once `sumP` and `Lsum` are given |
| 94 | `float(r['bound'])` | float | | printed only |

**No int64 operation overflows if $\max(f,p)\,W\le2^{63}-1$ and $2^{k+1}W\le2^{63}-1$** (given (C1); if (C1) fails the verdict is not `ok` whatever else is computed). Then the verdict is exact (read).

*The author's bound* ($126W<2^{63}$ and $2^{k+1}W<2^{63}$): **correct** as a sufficient condition. **The first part is not sharp**: the factor of $W$ in line 46 is $g\le63$, not 126, and the sums of line 45 have at most 63 terms, so $63W<2^{63}$ suffices. **The second part is the exact condition for no overflow** in line 51 (all weights equal to $W$ give $2KW$), **and it is not needed for soundness**, by the following argument.

*Soundness without the second condition* (read, and tested on one real entry, T16). Let $W<2^{63}$, let (C1) hold and let $fW\le2^{63}-1$, so that `lhs` is exact. (a) A wrapped value of `W * g` is the true value minus a multiple of $2^{64}$, and the true value is not negative, so the wrapped value is at most the true one. Then `lhs <= W * g` in the program implies the true inequality: a wrap in line 46 can only make (C2) fail. (b) Every int64 sum in lines 51, 54 and 60 is a sum of weights that are not negative. Its stored value is congruent to the true value modulo $2^{64}$ and lies below $2^{63}$, so it is at most the true value. Each candidate $L$ of the program is therefore at most the true one, `best` and `Lsum` are at most the true ones, and the $N$ of the program is at least the true $N$. The bound of the program is at least the true bound. So **for $W\le\lfloor(2^{63}-1)/63\rfloor=146{,}402{,}730{,}743{,}726{,}600$ the program never accepts a record at a threshold below the true bound of that record**; outside the two conditions it can reject a valid record or report a bound that is too large.

**3. Is an overflow noticed?** Mostly not. Array operations wrap silently. The scalar additions of lines 54 and 60 print a warning and continue. A number that does not fit into int64 at all ends the program with `OverflowError` and no verdict.

**4. Floating point.** None in a decision. Line 94 prints the bound as a decimal. Exact (read).

**5. Verdict.** Exact in the runs of the claims: there $\max(f,p)W\le63\cdot8256=520{,}128$ in every case, and $2^{k+1}W\le3{,}655{,}680$ on the measured files and at most $33{,}816{,}576$ on the three large own trees that are not stored (Section 4). The margins are more than $2^{44}$ for the first condition and more than $2^{37}$ for the second. Not exact for every input.

**6. Break tests** (tested; `tests.log`, `t_py_scale.log`).

| test | input | outcome |
|---|---|---|
| T1 | node without placed labels, 63 directions with weight $W=146{,}402{,}730{,}743{,}726{,}600$ for both signs | (C2) FAILS, verdict C2: correct |
| T2 | the same with $W+1$, so that $63W=2^{63}+55$ | **"(C2) holds", verdict ok, bound 1680**: a false bound. This is where wrong acceptance begins, at $W$ about $2^{57.02}$. |
| T3, T4 | 62 directions, $W=\lceil2^{63}/62\rceil-1$ and $\lceil2^{63}/62\rceil$ | T3: verdict C2, correct. **T4: verdict ok, bound $\frac{5200}3$**, false. |
| T5, T6 | $W=2^{63}$ and $W=2^{64}+1$, no weights | `OverflowError` at line 46, exit status 1, no verdict |
| T7 | a weight $2^{63}$ with $W=1$ | `OverflowError` at line 42, no verdict |
| T8 | a weight $-1$ | (C1) FAILS, verdict C1 |
| T11 | direction $a+2^{32}$ in a weight line | "format: weight for the placed direction 4294967304" |
| T12 | block name `A` | "format: block ids must be 0..k-1" |
| T16 | a real leaf (entry 76 of `kindE-closures.zip:kindE-closures/trees/L09_EQ.txt`: 8 blocks, 19 free directions, $W=55$, bound $\frac{623089}{132}$), all weights and $W$ multiplied by a factor | factor chosen so that every sum is below $2^{63}$ ($W$ about $2^{55.05}$): bound $\frac{623089}{132}$, exact. Factor with $W$ about $2^{58.00}$, sums of (C2) below $2^{63}$ and weight sums above: **verdict ok with $N$ too large and the bound 4993.56 instead of 4720.37**, on the safe side as the argument says. Factor with $W$ about $2^{59.30}$: (C2) wrongly fails. |
| T18 to T20 | the partition into two blocks of the known experiment (exact value $\frac{11680}3$), no weights, $W=2^{57}$, $2^{58}$, $2^{62}$ | $2^{57}$ and $2^{58}$: verdict ok, bound $\frac{11680}3$, exact. **$2^{62}$: "(C2) FAILS"**, a valid record is refused because `W * g` wraps. |

Further reading of the input (read): a weight for a placed direction, a pattern outside $0..K-1$ and a half placed direction are refused; a second line for the same direction and sign replaces the first; if the file gives `N`, `sumPstar`, the number of blocks or the list of free directions, each must agree with the recomputed value.

#### 5.4 `tree_check.py`

**1.** sha256 `4ddb72856f62607adb4fd81b44711d673f0bc4e274babbca69aebd9a9571a8ca`, 60 lines, Python; same three archives as `pb_check.py`. Claims: C10 (R3 step 4 through `structure_check.py`, R4 through `twisted_check.py`).

**2, 3.** No fixed-width integer of its own. Entry numbers, directions and counters are Python integers; the bound is a `Fraction`. The certificate of a leaf is judged by `pb_check.analyse`, so 5.3 applies to every leaf.

**4.** The threshold is `Fraction(sys.argv[2])` (line 57), which reads a decimal string exactly; the comparison `r['bound'] <= tau` (line 52) is between fractions. A float appears only in the printed line (line 59). Exact (read; T21: `4553.9` is read as $\frac{45539}{10}$ and the leaf with bound $\frac{13660}3$ is accepted, where the C++ checker reads 4553 and rejects).

**5.** Own arithmetic exact for every input; the verdict of a tree is exact in the runs of the claims by 5.3.

**6.** T13: a real tree with one inner node and 21 leaves is accepted with the same counts and the same largest leaf bound $\frac{3586250}{759}$ as by the C++ checker. T14 (direction $+2^{32}$ in the `BRANCH` line): `IndexError`, no verdict. **T15 (direction $a-63$ in the `BRANCH` line): accepted**, with the same counts as T13. Reason (read, line 21): the positions are `blk[2*(a-1)]` and the next one, and Python counts a negative index from the end of the string, so the direction $a-63$ addresses the same two characters as the direction $a$. The children that the walker generates are those of direction $a$, and the tree that it accepts is a correct tree. This is a tolerance in reading, not a wrong verdict. An entry without `level=` on its `NODE` line or without a line `W` ends the program with an exception (read).

#### 5.5 `tree_check_stream.py`, two versions

**1.** First version: sha256 `22ed87b64dd91b8ed2a0e67b785448ae911c7542e8b47c9ce1daa77e9d349c9d`, 76 lines, `class-node-trees-4725.zip:tools/tree_check_stream.py`; it read the trees of (T19), the designs agent's and the agent's own. Version with rule (R): sha256 `0edd79a30d17b9b2cf0ca364dc5cb595d31254659ed4f27d2d298df49ac2acc2`, `kindD-closures.zip:kindD-closures/tree_check_stream.py`; no claim relies on it, since the trees of (T178) were read by `tree_check_fast`.

**2 to 4.** As `tree_check.py`: positions in the file, entry numbers and counters are Python integers; the level is taken from the `NODE` line or from the length of the block string (line 24, integer arithmetic); the threshold is a `Fraction` of the string; the leaves are judged by `pb_check.analyse` in worker processes; a float appears only in the printed line. The version with rule (R) calls `rule_r_check.rule_r` for an entry with a `RULER` line (5.7).

**5.** Own arithmetic exact for every input; verdict of a tree exact in the runs of (T19) by 5.3 and Section 4.

**6.** T13 to T15 with the second version: same outcomes as `tree_check.py` (accepted; `IndexError`; accepted with the tolerance of 5.4). The first version has the same lines for these cases (read; not run).

#### 5.6 `check_class_trees.py`

**1.** sha256 `7329f461ce64f937da4f096720b7396b318aa1d45d73e8c8053356c146b7838f`, 26 lines, `class-node-trees-4725.zip:tools/check_class_trees.py`. Claim C11 (T19): it ties each tree to a node line.

**2 to 5.** It reads the node line as Python integers, forms the block string, compares it with the first `blk` line of the file (line 18) and calls `tree_check_stream.check` with `Fraction(sys.argv[2])`. The result needs both. No fixed-width integer; floats only in the printed decimal and the elapsed time (lines 24, 25). Exact for every input in its own part (read). **6.** No test.

#### 5.7 `rule_r_check.py` and `rule_p.py`

`rule_r_check.py` (sha256 `528c98c742202b5292503020bb4f58a7f43ebeeb88b1a3bb6ae75bc860745352`, `kindD-closures.zip`) and `rule_p.py` (sha256 `3ad62cd5e28527e0cbd61b245cbab6ace3c718bda797a21ee6f4a959fd785eb4`, `rule-P-record.zip` and `tree-check-p.zip`) are reference functions for the rules (R) and (P). They use Python integers and fractions only, no numpy and no float in a decision. Exact for every input (read). No claim relies on them: the 100 leaves of rule (R) of (T178) were read by `tree_check_fast`, whose function for rule (R) is exact for every input (5.1).

#### 5.8 Drivers of C10: `structure_check.py`, `twisted_check.py`, `w2_level6.py`

**1.** `structure_check.py` 4c00d356... (115 lines; C9 steps 1, 2, 6 and C10 steps 3, 4, 5); `twisted_check.py` 5a0877ce... (57 lines; C10 R4); `w2_level6.py` d769f1ae... (44 lines; C10 R3', R4'). Full sha256 values are in Section 2.

**2, 3.** `structure_check.py` and `twisted_check.py` compute with Python integers and fractions. `structure_check.py` imports no numpy of its own (its header names numpy because `pb_check.py` uses it). Its function `R2` (lines 74 to 90) holds sums of characters in Python lists and the bound as a `Fraction`. `w2_level6.py` computes nothing; it starts the generator and the checker and reads the checker's line.

**4. Floats.** `twisted_check.py` lines 53 and 55 and `w2_level6.py` lines 29 and 42: printed decimals only. `w2_level6.py` lines 33 and 38 pass the decimal strings `4717.0999999` and `4711.9999999` to the generator as its search threshold, and the exact strings `47171/10` and `4712` to the checker. The generator's threshold decides nothing: a tree that is not closed at the exact threshold is refused by the checker.

**5.** Exact for every input in their own part. The acceptance of `w2_level6.py` (line 27) needs the text `: OK;` in the checker's output, which the checker prints only on success (read, lines 197 and 242 of the checker); the exit status of the checker is not looked at.

**6.** `w2_level6.py` was run again for this audit: 131 of 131 manifest lines identical to the published ones (measured, Section 4).

#### 5.9 Drivers of C11 (T178): `dnodes_run.py`, `dnodes_pipe.py`

**1.** `dnodes_run.py` a5b305a2... (123 lines) and `dnodes_pipe.py` eeb4fb2d... (98 lines), both in `kindD-closures.zip`.

**2, 3.** Python integers only (block strings, counts, byte counts).

**4. Floats and limits.** `dnodes_run.py`: the time limit (lines 72 to 74, `time.time()`) and the size limit `MAXBYTES` (lines 17, 75, an integer) stop the generator; a stopped run gives a line without `check=OK`. `dnodes_pipe.py`: the system program `timeout` on the generator (line 47) and elapsed times in messages. The generator's threshold is the string `4724.9999999`; the checker gets `4725`. None of these can turn a rejection into an acceptance.

**5.** Exact for every input in their own part. The pipe of `dnodes_pipe.py` is run by `bash -c` without `pipefail`, and the exit statuses of its parts are not tested. The acceptance rests on the checker's `OK` line, on the absence of the note `checker_closed_the_pipe`, and on the byte count and sha256 that the middle of the pipe computes from the bytes it passes on (read).

**6.** No test.

#### 5.10 Drivers of C11 (T80): `enodes_run.py`, `et_pipe.py`, `dnodes_pipe.py` (kind E), `e_designs_check.py`, `check_line.sh`, `compare_results.py`

**1.** `enodes_run.py` b5ad817b... (71 lines), `e_designs_check.py` de011e34... (44 lines), `check_line.sh` a7518e18... (19 lines), all in `kindE-check-packet.zip`; `et_pipe.py` 95c36988... (30 lines) and `dnodes_pipe.py` cfbb0c3e... (97 lines) in `kindE-closures.zip` under `src/`; `compare_results.py` cee0c3d8... (25 lines) in `kindE-results/kE_designs_check.zip`.

**2, 3.** Python integers and strings only. `compare_results.py` compares byte counts as integers and sha256 values, leaf bounds and counts as strings or integers with the designs agent's table.

**4. Floats and limits.** `enodes_run.py`: time limit (line 42) and size limit `12 << 30` (line 43, an integer) on the generator; elapsed times printed. `et_pipe.py`: elapsed time printed. The generator's threshold is `4724.9999999`, the checker's `4725`.

**5.** Exact for every input in their own part. `enodes_run.py` line 57 and `e_designs_check.py` line 35 need `: OK;` in the checker's output and do not look at its exit status. `check_line.sh` records the exit status of the checker (`PIPESTATUS[2]`, line 17) in the `RESULT` line; all 32 `RESULT` lines of the large streams have `checker_exit 0` and the `OK` line (measured in `kE_designs_check.zip` and `kE_R-A.zip`).

**6.** No test.

#### 5.11 Driver of C11 (T14): `l6b_close.py`

**1.** sha256 `4f5f7eef5fdb0e88b2ecc0cee077248bc36c2962ba55923bafa4d4fa17a05980`, 47 lines, `corollary-S8E.zip:corollary-S8E/l6b/l6b_close.py`.

**2, 3.** Python integers and fractions.

**4. Floats.** Line 12 asserts `float(TAU_GEN) < F(TAU_EXACT)`, a comparison of the float 4724.8615 with the fraction $\frac{3515297}{744}$. Python compares a float with a `Fraction` exactly, and the assertion concerns only the generator's threshold. Line 42 removes a stored stream above `30e6` bytes (an integer compared with a float, exact in Python, and after the verdict). Line 41 prints decimals.

**5.** Exact for every input in its own part. Acceptance (line 38) needs `: OK;` in the checker's output for the exact threshold `3515297/744`.

**6.** The 14 streams were produced again and are identical to the manifest (measured, Section 4).

#### 5.12 Node builders in Python: `twisted_nodes.py`, `typeB_universal.py`, `typeB_orbits.py`, `typeB_maps.py`, `rigidity.py`

**1.** All in `d6-code-logs.zip`; sha256 values in Section 2. `twisted_nodes.py` builds the 128 nodes of Proposition R4 (C10); the three `typeB` programs build and classify the nodes of type B (C9).

**2, 3.** The builders use Python integers: label indices `2*((au | av << 1) - 1) + c` below 126, block numbers, parities. They import `rigidity.py`, whose function `H` (lines 8 to 18) keeps counts in numpy int64 arrays: each entry counts labels, at most $n=126$ at level 6, the arrays have $2^k$ rows of $M$ entries, and the result is converted with `int()` before the `Fraction` is formed. No value comes near $2^{63}$.

**4.** Floats only in printed decimals (`rigidity.py` lines 67, 68, 85).

**5.** Exact for every input at the levels used (read). **6.** No test.

#### 5.13 Node tests in C++: `classnode_forced.cpp`, `dnode_forced.cpp`, `enode_forced.cpp`, `lemma0.cpp`

**1.** sha256 values in Section 2; 81, 70, 112 and 29 lines. They stand behind C9.

**2.** `classnode_forced.cpp` line 31, `dnode_forced.cpp` line 53 and `enode_forced.cpp` line 91 read 126 integers of a node line with `strtol` into `int x[126]`. Neither the count nor the range is tested: on a short line `strtol` returns 0 for the missing numbers, and a number outside the range of `int` is cut. The sets of labels are bit masks of type `unsigned __int128` with bit numbers $0..125$ (it fits). Counters are `long` and count solutions of small enumerations (at most 63 hyperplanes, 32 representatives, two signs). `enode_forced.cpp` uses tables `m[256]` indexed by a block number (lines 37, 95) and reads the fields of an index line with `sscanf` into `int`. `lemma0.cpp` reads no input; its masks are `unsigned long long` over the 62 labels of level 5.

**3.** A wrong count or range on a node line would not be noticed by these programs.

**4.** No floating point.

**5.** Exact in the runs of the claim: every node line of the node files that these programs read has exactly 126 integers between $-1$ and 7 (measured, T17, `nodefiles_check.log`: `pair_classes.nodes.txt` 14 lines, `uv_classes.nodes.txt` 5, `d_top_classes.nodes.txt` 33, `bstar_d_classes.nodes.txt` 21, `d_d_classes.nodes.txt` 124, `e_class_nodes_80.nodes.txt` 80, and the other node files of the 19 lines of the log). Not shown for every input, because the reading is unchecked. `lemma0.cpp`: exact for every input.

**6.** T17 is the only test.

#### 5.14 The generators: `pbb.cpp` (versions 15 and 17), `pbb19.cpp`, `pb.cpp`; and `pbbr.cpp`

**What a claim needs from them.** Nothing. A generator chooses the branching directions and finds weights with floating point; every number that it writes is recomputed by the checker, and a stream that the checker does not accept proves nothing. The line `N` that the generator writes is `llroundl` of a long double (version 17, line 69); the checkers compare it with their own $N$, so a rounding error there can only cause a rejection. The one property of a generator that this audit uses is the size of the $W$ that it can write, because it bounds the scale in the streams that were not stored.

**The largest $W$** (read). In all four programs the scale grows by `W += r` in a loop `for (int r = 1; r <= R ...)`, and the value written is `bestW`, which starts at 1 and is set to the $W$ of the best round. So $W\le1+2+\dots+R=\frac{R(R+1)}2$, where $R$ is `atoi(argv[2])`: 8,256 for $R=128$, 2,080 for $R=64$, 528 for $R=32$. The weights grow by at most $r$ in round $r$, so no weight exceeds $W$.

| program | loop | `W += r` | line that writes `W` | $R$ read at |
|---|---|---|---|---|
| `pbb.cpp` version 15 (cb00068f...) | 50 | 55 | 68 | 97 |
| `pbb.cpp` version 17 (1317f74b...) | 55 | 60 | 73 | 154; the scan for rule 3 uses `max(8, R/4)` rounds and writes nothing (line 140) |
| `pbb19.cpp` (d348be4b...) | 69 | 74 | 87 | 212 |
| `pb.cpp` (bc199b1c...) | 51 | 56 | 71 | 90 |

The measured streams agree: the largest $W$ is 8,256 wherever the command has 128 rounds and 528 where it has 32 (Section 4). `pbbr.cpp`, which Appendix G cites for this reading, is **not a member of any zip of the folder**. The local file `d6/pbbr.cpp` differs from the published `pbb.cpp` version 17 in its first comment line only, so the cited lines 55 to 60 are the lines 55 to 60 of the published version 17.

### 6. Programs of the same kind on which no claim relies

One line each; they were looked through for fixed-width integers and floats, and none of them changes a statement above. The zip is named with the first eight digits of its sha256.

| program | zip:member | sha256 | what it is |
|---|---|---|---|
| `exnodes_run.py` | `exception-node-trees-K4730.zip` (e2b88c9f):`exception-node-trees-K4730/exnodes_run.py` | 239ad8176eeed2c0cf64f9595507785e300e6bb8445289f18b006047f3a623a8 | driver of the exception route at 4730, superseded |
| `exnodes_build.py` | `exception-nodes-K4730.zip` (254459e9):`exnodes_build.py` | 90cb1f43acadf55fb5a8863e89fecb9631c364279f0e6f5315f9d0a751664d4a | builder of the same route |
| `ee_nodes.py`, `ee_cover.cpp` | `exception-pair-nodes-K4730.zip` (6554d848) | af0f0da1edc7088aa955c44b759c961787004657a643baac648b355252c85a1d, adbf5eb7ed9f9e6b2a7a163354d1f694b0d9ef2d0e0a8cf9d5941971cd4a01d0 | same route; `ee_cover.cpp` reads thresholds with `atoll` and compares in 128 bits |
| `contain.py`, `contain_verify.py` | `eecover-containment-K4730.zip` (b227dd6d), `uv-containment-K4730.zip` (007b49f9) | 963b5ae8a36c2718060bf259cdada3434c98a45aad09e7bcee995cdb0f8003b3, f589cdc9645893daf82eafd0d1193045f100577a97ab8e9eacd052395dc9fafc | same route |
| `close_root.py` | `level7-trees.zip` (0f5ecf57):`level7-trees/close_root.py`; `corollary-S9-F.zip` (552b2d5f):`corollary-S9-F/trees/close_root.py` | 488b27d9efad5a93557adb340bda2ebe819f258e1429a87a4a1110811638c855; f7f9ece1ba193640a35a7c588b48743923633379ad1374511686422b851bc443 | pipe drivers of the agent's own level 7 trees |
| `hash_pipe.py` | `level7-D-children-check3.zip` (e7917495), `level7-trees.zip` | 9ee97715a28f7b5ee36810bd8412c13105a5e6e72079265eaeb8db9af4dca2b3 | the middle of a pipe: counts and hashes bytes in Python integers |
| `l7d_check.py`, `totals.py` | `level7-D-children-check3.zip` | 071dbe671a5fad059443894ec961043a41e7897a6da823c60659103f5d43bac8, 16dbed0922720364ad65a011ee3ea270a52d381b4afbb6c2a8ed26e6ce81abdd | third check of level 7 children |
| `tot.py`, `f_pipe.py`, `f_summary.py`, `plateau_r3.sh` | `corollary-S9-F.zip` | 1d772185c5f76b730fc83d57245de3123a9e1b3504a9afeadc6cbef7747dde9e, 3053779e14e5d9874b4e2d25cd8f8174e9eda5f1df099efb741062f9f13c0dc0, 15bdbc7a5ec25a898d0763ac5a63d2df1bead470560e91b8d97d6d9e60dca2b8, 2938cb5cf975549c2ebd5668e758485832f90ea52ae28eca66f7533369a382d7 | drivers and sums of a duplicate route |
| `run.sh`, `ref_check.py` | `level7-plateau-own.zip` (bc5b1760) | b8f42f49cce3afd621436714f2c31efe96d6b1d52b7a39524c4d65c713aaae11, eea083e2718793bcc6fa3129a37ecb3f6354dfd271b86aa8fecae064b734b658 | driver and comparison of the agent's own plateau trees |
| `universal_nodes.py`, `universal_bsplit.py`, `ruleR_nodes.py`, `enodes_build.py`, `enodes_prep.py` | `d6-code-logs.zip` | ef1b627c0d478b70f09297e5c6fe698f7ace9a96da968e13008f662add67004b, 2d3a679e37ef0915acc2f24b65d53d0de71b2d0486b39ef780d450d3d6fd2749, 81f86821979ae177a6d487f7d2552bef0f8f264589fa5d4c64a54b336c272aa3, abd10b1c228d9310efbd4c3cfdcc784641864974f4efc6f4e05fd391aa929530, 623ac5871b392aefa549fd342cbbf045dad7a789efeacc7b3d75a86db02f59cc | measurements and preparations; `ruleR_nodes.py` holds sums of characters in int64 arrays, bounded by the number of labels |
| `swapcheck.py` | `corollary-S8E.zip`:`corollary-S8E/swapcheck.py` | 11fc048990428e09267efbbc42ef8e880f9f4b6c0988b610c046039818f1315d | the agent's own test; Appendix J names the structure agent's program of the same name |
| `lemmaN_check.py` | `corollary-S9.zip` (20cb55a4):`corollary-S9/lemmaN_check.py` | d6cabad2a1a608f1fb1e6effa5d00d9c9bf0f11330bd27bef3a49826f60cc2f7 | a check of Lemma N; the paper relies on the proof of the lemma, not on this program |

### 7. Statements of Appendix G and Appendix J about these programs that are wrong or imprecise

1. **Appendix G, item (L1), last sentence** ("A record without weights is evaluated exactly by this program, because it computes $N$ in Python integers of unlimited size"), and the sentence of the file `README.txt` of the archive `W-defect-py` of the paper's checks that an entry without weights is evaluated exactly for every $W$ below $2^{63}$. It is true for $pW\le2^{63}-1$, in particular for every $W\le\lfloor(2^{63}-1)/63\rfloor$. It is not true for every $W$: the product `W * g` of line 46 is an int64 array. For the partition of the known experiment with $W=2^{62}$ and no weights the program reports "(C2) FAILS" (T20), and for $W\ge2^{63}$ it ends with `OverflowError` and no verdict (T5, T6). What holds for every $W<2^{63}$ is the weaker statement of the same file: a wrapped product can only make (C2) fail, so a record without weights is never accepted with a false bound.
2. **Appendix G, item (L2), the bound for `pb_check.py`** ($126W<2^{63}$ and $2^{k+1}W<2^{63}$). Correct as a sufficient condition for exact arithmetic. Not sharp in the first part: the factor of $W$ is $g\le63$ (the text says "a number of at most 126", which is the gap before it is halved), so $63W<2^{63}$ suffices; wrong acceptance begins at $63W\ge2^{63}$ (T2). The second part is needed for exactness and not for soundness (5.3, tested in T16). The bound is called "read by no second agent" in the appendix; this audit is a second reading by a sub-agent of the same agent, not by a second agent.
3. **Appendix G, item (L2), and Appendix J, paragraph "The scale $W$ in the checkers"**: the bound $W<2^{33}$ with at most 20 blocks for the two C++ programs. Correct and not sharp, as both appendices already say. The table of 5.1 derives the criterion $126\cdot2^kW\le2^{63}-1$ from the source, so the sentence of Appendix J that this range is "not confirmed in a report" can now cite this report, with the same reservation about the reader.
4. **Appendix G, provenance** (`aG-trees.tex`, line 570): the sentence on the generator cites "program `pbbr.cpp`, lines 55 to 60". No zip of the folder has a member of this name. The published program with these lines is `pbb.cpp` version 17 (sha256 1317f74b...); in version 15 the lines are 50 to 55.
5. **Appendix J, (T178)**. Its table names `kindD-closures/tree_check_fast.cpp` (3f9c86d6...) as "the checker", and the README of the archive says of the pipe machines "same checker". By the headers of the result files in `kindD-closures/logs/`: the six files `pipe-machines_result_m4.txt` to `m9.txt` (the 10 manifest lines with the mark of a pipe machine) name `tree_check_fast.cpp` 026ac9c9... and `pbb.cpp` d3d26938...; `result_R_open.txt` (35 result lines of the pass with rule (R); 28 manifest lines have `rules=DFR`) names `tree_check_fast.cpp` 189a8b39... and the local variant a11026e9... of `dnodes_run.py`. Neither of the two checker states is published, and neither is the generator d3d26938... or that variant of the driver. Of the 1,013 manifest lines, 38 have the field `checker=fast-stream` and 975 have no field that names a checker. The certificate function for rule (D) is the same text in the three states, and the published state adds rule (S) only, so the range and the margins of this audit apply to all three (read, T22). The statement of Appendix J is imprecise about which bytes of source ran, not about the result.
6. **Appendix J, C11, paragraph "The scale $W$"**: "the streams that were not stored were not measured". For (T14) and for R3' and R4' of C10 this can now be replaced: all 14 and all 131 streams were produced again with the byte counts and sha256 values of the manifests, and their largest $W$ is 8,256 with at most 11 blocks at a leaf (Section 4). The same paragraph gives the range of `pb_check.py` for `tree_check_stream.py`; this is right, since every leaf is judged by `pb_check.analyse`.
7. **Tolerances in reading that neither appendix states for these programs** (Appendix G states three of them for `treechk6` only). For `tree_check_fast` and `tree_check_p`: text after the digits of $W$ is ignored; the last of several lines `W` counts; a direction number in a `w` or `BRANCH` line is cut to 32 bits; a decimal threshold is cut at the point; a numerator of the threshold that does not fit is read as $2^{63}-1$ and is not refused; a block name outside `0-9a-z` ends the program with a memory fault (Appendix G reports the same for `treecheck2p`). For `tree_check.py` and `tree_check_stream.py`: a negative direction $a-63$ in a `BRANCH` line is read as the direction $a$. None of these forms is in a measured stream of the claims.
8. No error was found in the counts. Appendix J gives 12,523 leaves for the tree of class (ii); the file has 12,524 entries without a `BRANCH` line because the generator lists the root twice, first without its `BRANCH` line. The same holds for 6 of the 14 streams of (T14): 169,352 such entries for 169,346 leaves.

### 8. What was not examined

- The large streams named in the second table of Section 4 were not read. For them the audit has a bound on $W$ from the source of the generator and a bound on the blocks from the printed lines of the checker, not a measurement. For 14 of the 33 large own streams of (T80) the block count rests on the limit 20 of the checker alone.
- The designs agent's generator was read only in the five lines that Section 4 names. That the skeletons of its three large trees of (T19) carry the lines `W` of the full files is assumed.
- The streams produced again were scanned, not checked again with the checker.
- The set of inputs for which the C++ checkers give a wrong verdict was not characterised between the range without overflow and the test T4. No test with many blocks and a scale near $2^{63}/(126\cdot2^k)$ was made.
- The compiler, the OpenMP runtime, glibc (`atoll`, `atoi`, `strtoll` saturate or cut as the tests show on this machine) and numpy were taken as they are. The numpy version of the runs of the claims is not recorded. With numpy before version 2 a Python integer of $2^{63}$ or more times an int64 array gives another type instead of an error; this concerns only $W\ge2^{63}$.
- The two unpublished earlier states of `tree_check_fast.cpp` were compared with the published one in the function `analyse` and tested with five inputs (T22); their other parts were not read line by line.
- Not audited here: `theoremR_check_d.py` beyond the remark of Section 3; `ke_pack.py`, `v2cmp.py`, `selfcheck.sh`, `selfcheck_compare.py`, `tamper_r.py`, `sym_compress.py`, `dnodes_table.py` (packing, comparison and test tools); `qbtest.cpp`, `kdtest.cpp`, `ketest.cpp` (start-up tests, part B); the local files `pbb18.cpp` and `tree_check_x.cpp`, which are not published.
- The logic of the checkers (whether the rules are implemented as the theorems state them) is outside this audit, which is about integer ranges and floating point.

### 9. Files of the audit

Directory `/home/factory-user/work/hats/audit/A/`.

| file | bytes | sha256 | content |
|---|---|---|---|
| `streamscan.cpp` | 7,461 | 3fbfffd9265809a865fa725055078ab2c4f349efaeda10ac79d44265d065a352 | the scanner of Section 4 |
| `streamscan` | 26,984 | 487c3c89549faf75bfe5b0fe2d8e950cd5a0ce7e0ff57a33d12aaf59ccac1262 | its binary |
| `streamscan.log` | 10,374 | 32ed63fd8515bd2bc51c4621ab975e6d3e97cb7a183271dca5e62326192d8921 | scans of the stored streams of the reductions agent |
| `streamscan_designs.log` | 2,428 | f6b2b44d7ec231bf960c110d91b91cd8bfc1f8fd73da14196ccc5e0c0804d8ec | scans of the designs agent's stored certificates |
| `streamscan_w2.log` | 2,624 | 6046c5713f79962fdfc0cf824bf207af29d0ebca342c6061055b3fc8d7c45e27 | the 131 streams of R3' and R4' produced again |
| `l6b_scan.sh` | 1,478 | 352fac91ada0c1724e12d4b97fba8523cdedd07c2104ffe898ed348f40effcf5 | produces the 14 streams of (T14) again and scans them |
| `l6b_scan.log` | 17,765 | 5ae819df87e7422095a12c6225f4a5ea498deb5d96ade6188243dbe8a2d9b4e2 | its log, 22:25 to 22:38 UTC, 14 of 14 equal to the manifest |
| `mk_tests.py` | 2,981 | e399d307c3dce1ef476bbba292909c551af5166750932ba46a6725f77384c840 | writes the inputs of T1 to T15 |
| `run_tests.sh` | 3,713 | 7f497dd0e512c2a232ea8861df7dd0eb86da2000f08569dd4fa7167052b77423 | builds the published checkers and runs T1 to T15 |
| `tests.log` | 38,683 | 9c1316b6ef2e656f908bb066d91c7cf4ac228c9e9c19c2c23ff8e877d0907f31 | output of `run_tests.sh` (22:28 UTC), with T18 to T22 appended by hand between 22:33 and 22:36 UTC |
| `t_py_scale.py` | 4,508 | c540f856042163f6df8adaa33d46938246bc77efcfa3a8d41f86fec7dbf974f0 | T16 |
| `t_py_scale.log` | 1,885 | 4a8355a2d8efc035e5c16b69cb40f5dc549bf221bcb788409db84f951776a7c1 | its log |
| `nodefiles_check.py` | 1,000 | ac89bfef7744b95058de15bed47d2f8e9d1a8214b4c5a8ff89bf3d27020bb4b6 | T17 |
| `nodefiles_check.log` | 3,293 | 29d88b36002b9b4364e3c30d0d377a7d927e2179904be442d079eaf75144d3cb | its log |
| `tests/t01_k0_m63_Wlo.txt` | 3,677 | 9a1b0dccf6836ee2c6b545aab701eada880a322dbbfdedb34b94b359ea2b4532 | T1 |
| `tests/t02_k0_m63_Whi.txt` | 3,677 | be7a5aab5c86bc338f435cee6d1e6c994503a50a5d73375fc1c82e83364d9b4d | T2 |
| `tests/t03_k0_m62_Wlo.txt` | 3,621 | 2f82f46fa7b79ec1666dac6592c45c316875ad9a62331a5d1c74135e987ecd31 | T3 |
| `tests/t04_k0_m62_Whi.txt` | 3,621 | 044be1d424e5b20a2820aa2c1e574207ba8a06bce7d972b748d3790f003d2243 | T4 |
| `tests/t05_k0_W2p63.txt` | 168 | 0978a9f91e5d544d795982912e5f7372d8b323ef147186a4b661f64d4058c990 | T5 |
| `tests/t06_k0_W2p64p1.txt` | 169 | 395ac8643d6fb41933d1b7a2e05be1b64cbb42e375a871393631e3ab58150fbc | T6 |
| `tests/t07_k0_weight2p63.txt` | 178 | 895bcf3cd681393a887ea13fdbf05cc5dfa5e270c8de129a432b5408ede891ad | T7 |
| `tests/t08_k0_negweight.txt` | 161 | e4e5b36f855ea08e66779b0bf597b8ab7a9545a9af5c3163b4b8c8b8ea1742cd | T8 |
| `tests/t09_k0_W1.txt` | 150 | 8c897dcb6e59175fe021f8d02757e4525998fe0c1e7bea6c0b8d5c13a809d536 | T9, control with bound 5040 |
| `tests/t10_leaf.txt` | 501 | 1a03d36c453698f011b83e4eb552082d61d873a5768299a5e39a404046783cbb | T10, a real leaf, control |
| `tests/t11_leaf_dir2p32.txt` | 510 | 30738c9ffb255b95ddaebd4fe80ec1313a0a29a60ac1f3045832872fce0bd08b | T11 |
| `tests/t12_leaf_badchar.txt` | 501 | f2524c9ba6aa4ef4456fb34f1eb85e76ce9aaa2fd3a7db7605b5032f8c41c99b | T12 |
| `tests/t13_tree.txt` | 32,043 | e1264da715458add26cbe9e4b6ff8bb0788cdf709efa4b3f5c38d0a71de37135 | T13, a real tree, control |
| `tests/t14_tree_branch2p32.txt` | 32,051 | 9eb042116d83609cce4800df28597befce2507c8c1c8491d14a7d2f6d49e2bc1 | T14 |
| `tests/t15_tree_branchneg.txt` | 32,043 | a8b5cdaa66fdc14f95b92409845bcda9369ab3efb7b5f132a781deecc7d7a308 | T15 |
| `tests/t18_partition_W2p57.txt` | 167 | 6b780c7d93958825979e9a5b947c877abed9630d42c9159969739a6c390d1313 | T18 |
| `tests/t19_partition_W2p58.txt` | 167 | eacd05cfca8892c3ead0db666b7f07352ddf726f11b23061217a92fb220f03ba | T19 |
| `tests/t20_partition_W2p62.txt` | 168 | a1da5d2359eb363c06e6fa76d3ec73c61448edb8b0089ecbf8d419bdd8f9aa4f | T20 |

T21 uses `t09` and `t10` with other thresholds, and T22 uses `t03`, `t04`, `t09`, `t10` and `t13` with the two earlier states of the checker. The numbers T16 and T17 have no input file of their own.

# Part B. Record programs, node check, enumerations, level 7, arithmetic (report of the sub-agent for part B, unchanged)

*Original title: Integer-range audit, part B: record programs, node check, enumerations, level 7, arithmetic*

Reductions agent (sub-agent for part B), 18 November 2026, 22:11 to 22:40 UTC (`date -u` on the machine of the audit).
Part A (tree checkers, rule functions, tree drivers, node builders, generators) is a separate document and is not repeated here.

### 0. Scope, method, words

**What was audited.** Every program of the reductions agent that Appendix J of the paper or an evidence paragraph of Appendices C, E, F1, F2, H, I names for a claim and that is not a tree checker, a rule function, a tree driver, a node builder or a generator. These are the programs of Section 3. The programs that the order lists and on which no claim relies are in Section 4 with one line each.

**Published members.** All sources were taken from the zips of the shared folder (unpacked under `/tmp/auditB/z/`). For 46 programs of Sections 3 and 4 a working copy was found under `/home/factory-user/work/hats/d6/` and compared: all 46 have the sha256 of the published member. The files of `paper/checks/` were audited in the state of the sources of the paper; their sha256 are those that Appendix J states, and `same_bytes.py` and `chk6_records.py` are also the members of the published `paper/checks/stored-records-check.zip` (sha256 0d727668f42bd29faff91dd516a777c6618e5ef3bfac88a53b80bb937a287a44) with the same sha256.

**Words for the basis of a statement.**
- *tested*: run on this machine during the audit; the log is in `/home/factory-user/work/hats/audit/B/` and is named.
- *read from code*: obtained by reading the published source; no run.
- *measured*: computed from a published data file, which is named.
- *assumed*: neither; the reason is given.

**Verdicts.** "exact for every input"; "exact in the runs of the claim" with the margin and with the inputs for which it is not exact; "not shown".

**Machine of the tests.** Linux x86-64, 4 CPUs, g++ 13.3.0, Python 3.12.3, numpy 2.5.4; at most 2 threads. `long` has 64 bits on this platform; where a program relies on that, it is said.

**Main results.**
1. No place was found where a run of the chain could have been affected.
2. No program of part B that stands behind a claim keeps a value that depends on the data in a numpy array of a width that the data can exceed, and none decides anything with a floating-point number. The two numpy programs behind a claim (`theoremR_check_d.py` with `rigidity.py`) hold values of absolute value at most 64 (measured) in explicit int64 arrays.
3. One program accepts a crafted input with a false statement: `tb_node_check.cpp` decodes the ten characters `W X Y Z [ \ ] ^ _` and the backquote as the block numbers 0 to 9, so that a line in which a class is written with `W` and its partner class with `0` is called top-complete although, read as characters, it has four blocks (tested). The search engine cannot write these characters (read from its source, versions 7 and 7.3), so the runs are not affected. This is a defect of input validation, not an overflow.
4. Three programs have out-of-range behaviour on crafted input that is not always noticed: `komega_list.cpp` (a block number below 0 is used as a table index without a test; a short line is completed with zeros), `enode_forced.cpp` (a block number of 256 or more is used as an index into a table of 256 entries; 300 passes silently, 100000 ends with a segmentation fault; $2^{32}+5$ is read as 5), `classnode_forced.cpp` and `dnode_forced.cpp` (the same truncation to 32 bits; a short line is completed with zeros). In the runs of the claims the inputs are far inside the ranges (Sections 3.2, 3.9, 3.10).
5. A number that does not fit in 32 signed bits occurs in the records: over the common denominator $248\cdot2^m$ the numerator of $K_5$ reaches 2,399,091,072 (Section 2). No program of part B holds it in a fixed-width type (they use Python fractions).

### 1. Summary table

Claims are named by their labels in Section 7 of the paper: C:runK (run K), C:recK (record of run K), C:runJ (run J and its record), C:lists (case lists, class nodes, small tables), C:ladder (trees for the gap), C:arith (arithmetic). "none (E:T, I:tri)" means: a Computation of the paper that Table tab:comp assigns to no claim.

| program | zip : member | sha256 | language | claims | verdict | basis |
|---|---|---|---|---|---|---|
| `tb_node_check.cpp` | `solvers/solvers-code-v7.zip` : `solvers-code-v7/foreign/tb_node_check.cpp`; original `reductions/d6-code-logs.zip` : `tb_node_check.cpp` (same bytes) | d5af9bb14f776d85d7d2e3094fa5ad037de931493858d5c3b2b43381571fe1d6 | C++ | C:runK, C:runJ (checks (A2), (A3)) | exact in the runs; a crafted line with one of ten characters outside the alphabet gets a false "top-complete" | tested, read from code; alphabet of the node files assumed from the engine source |
| `komega_list.cpp` | `reductions/runK-dryrun.zip` : `runK-dryrun/src/komega_list.cpp`; same bytes in `record-bound.zip`, `run-checks.zip`, `d6-code-logs.zip`, `familyA-K5-table.zip` | 33bd9a18e5b4e71facddcf8cedec4b83dc5a4279949cc798baeb6e2db008af54 | C++ (OpenMP) | C:recK, C:runJ | exact in the runs, margin $1.7\cdot10^{14}$ on the sums; exact for every line with 62 block numbers in 0 to 63 and at most 20 blocks; not safe outside | tested, read from code, measured |
| `ketest.cpp` | `reductions/runK-dryrun.zip` : `runK-dryrun/src/ketest.cpp`; same bytes in `record-bound.zip`, `corollary-S8E.zip` | 3f37ded1559653999769bbd038413e52235bf0cf81f4a757720bdc50acf42322 | C++ | C:recK, C:runJ, C:lists (Computation F2:Q4) | exact for every input | read from code; tested on 1,303 lines of the record and on crafted lines |
| `kftest.cpp` | `reductions/runK-dryrun.zip` : `runK-dryrun/src/kftest.cpp` | 8ee62d688168a0e5e07f571c5a83e7230f998f59c0e24a7d87e9af604425d87c | C++ | C:recK | exact for every input | read from code; tested on the whole record |
| `record_bound_F.py` | `reductions/runK-dryrun.zip` : `runK-dryrun/src/record_bound_F.py` | e886d6b1e829d4be58a4ad1e0aaf9db71bf44048f5b4195be0c1a3a977120343 | Python | C:recK, C:arith | exact for every input | read from code; tested on the whole record and on crafted records |
| `record_bound.py` (version 2) | `reductions/record-bound.zip` : `record-bound/record_bound.py` | d7cddfe2cc4ac251c99fa47e865c20ee4fa36943b0febb3932046e2a88e845b6 | Python | C:runJ | exact for every input | read from code; tested on the whole record of run J |
| `run_dryrun.sh`, `cmp_kinds.py`, `set_cmp.py`, `run_final_e.py`, `runK_real_first.sh`, `runK_real_pack.py`, `consistency.py` | Section 3.7 | Section 3.7 | sh, Python | C:recK, C:runJ (drivers and comparisons) | exact for every input | read from code; `cmp_kinds.py` tested |
| `theoremR_check_d.py` with `rigidity.py` | `reductions/level7-w2.zip` : `level7-w2/theoremR_check_d.py`, `level7-w2/rigidity.py` | 598a404dc5408b7cbf477b094d4ba36c41c383206b787090c3c0aa9c7b75d20e, ef51d5517264de434bbc47c4c50506c55ca8ca82f999cdd5e710b894476e8caf | Python, numpy int64 | C:lists (Computations E:R2, I:R27) | exact for every level; margin $2^{63}/160$ | read from code; tested (levels 5 to 8; recomputed without numpy) |
| `theoremR_check.py` | `reductions/d6-code-logs.zip` : `theoremR_check.py` | 9c3b7772f0ffef40a013b3823c95bdc1345515ea0d582580fc11aa4fd136c7ea | Python, numpy int64 | C:lists (first program, random nodes) | exact for every input | read from code |
| `classnode_forced.cpp` | `reductions/class-node-trees-4725.zip` : `s6/classnode_forced.cpp` | 735b4e14346dd51876104b3f22d045b2579c62b6f7f52994bed86c73b7b42f54 | C++ | C:lists | exact in the runs; exact for lines of 126 entries in the 32-bit range | tested, read from code, measured |
| `dnode_forced.cpp` | `reductions/kindD-closures.zip` : `kindD-closures/extra/dnode_forced.cpp` | ec4bd213b6e291eb170fb78681c32560b41ae2a9a4d58dffb0ffebfb54e6486c | C++ | C:lists | as `classnode_forced.cpp` | tested, read from code, measured |
| `enode_forced.cpp` | `reductions/corollary-S8E.zip` : `corollary-S8E/enode_forced.cpp` | 4a610541e8e52b214a6c1b697417cdd458cb087a47292e117f5aad0593bf4772 | C++ | C:lists | exact in the runs (block numbers at most 7; the tables hold 256); not safe for block numbers of 256 or more | tested, read from code, measured |
| `lemma0.cpp` | `reductions/class-node-trees-4725.zip` : `s6/lemma0.cpp` | a9603c819837be977a3e5488bb1fd70bae631bbf5a20565bee3b7c05d24dfa7c | C++ | C:lists (Computation F1:zero) | exact (no input) | tested, read from code |
| `pairs_trichotomy.cpp` | `reductions/d6-code-logs.zip` : `pairs_trichotomy.cpp` | 3c3d01a63721d6f32ec43e982d86664f2dd615340be3dad6691ebba1166aca01 | C++ (OpenMP) | none (E:T) | exact (no input) | tested, read from code |
| `pairs_trichotomy_d.cpp` | `reductions/level7-w2.zip` : `level7-w2/pairs_trichotomy_d.cpp` | 20b79780e0bf463f0b39ae8c1cfe8f3ec60f6e4c5335d7b040ae7c6b7a5b316d | C++ (OpenMP) | none (I:tri) | exact at levels 6 and 7 (no input) | tested, read from code |
| `typeB_orbits.py`, `typeB_maps.py` | `reductions/d6-code-logs.zip` | 4b94e1ff2b712013c8163ce2aa0e2ae2d348a0374efeb4e8121e5794a1fce884, ff36174ee38cd535812f54837f7111ce5b1b90ece4fe137d838497a26eaf72cc | Python | C:lists (Computation E:classes) | exact for every input | tested, read from code |
| `l7nums.py` | `reductions/corollary-S9.zip` : `corollary-S9/l7nums.py` | 60e5dad0d4b457856599cf5b6a6e1ae50a92ce9a67be4ba1b1cbbbfce99c54ec | Python | C:arith | exact (no input) | tested, read from code |
| `l7rung3.py` | `reductions/corollary-S9-F.zip` : `corollary-S9-F/l7rung3.py` | 3fadbbbdfd6c89e57b660f3812bdfc166a91b8d2d94321bec66da163f1afd8af | Python | C:arith | exact (no input) | tested, read from code |
| `decimals_check.py` | `reductions/corollary-S9-F.zip` : `corollary-S9-F/decimals_check.py`; same bytes in six other zips | 463bbc0c281b4b75399ada1e5dc851552f56a7176fd4d940d1db46418744c01e | Python | C:arith | exact for every pair that its pattern finds | tested, read from code |
| `paper_numbers.py` | sources of the paper, `paper/checks/paper_numbers.py` (not in a zip) | f077f17d3c776b71d230727797501bc20b40f7468e58d50d60bfc47d5bcf2f4e | Python | C:arith | exact (no input) | tested, read from code |
| `lemmaN_check.py` | `reductions/corollary-S9.zip` : `corollary-S9/lemmaN_check.py` | d6cabad2a1a608f1fb1e6effa5d00d9c9bf0f11330bd27bef3a49826f60cc2f7 | Python | named in Appendix H (Lemma N) | exact (no input) | tested, read from code |
| `n1_nodes.py`, `s0_examples.py` | `paper/checks/` | ac7a1d2062606a9dc2ad943f30138fcf5e2628f3e215835aaaa82284bc0f3597, 7f274cd34e3d4017340dc956b7257edd59a07f8071e1813f6147d666a956d1ef | Python (the second with numpy int32) | counts and examples for Lemma S0 (Appendix J, Sections C9 and C10) | exact; `s0_examples.py`: entries at most 126 in int32, sums in int64 | read from code; `s0_examples.py` tested |
| `same_bytes.py`, `chk6_records.py` | `paper/checks/stored-records-check.zip` : `stored-records/` | dd66e3380c769832d5438193ab94fd174030ca69cd18b2c7a1d0f837e4d9aedf, d5cae09bac83a8fede836529aa13550175811ae2c7a6bc5b01c07a46bb68ac6a | Python | C:ladder (stored records) | exact for every input | tested, read from code |

### 2. The integers of the two records (measured)

Files: member `exceptions5.txt` of `solvers/runs/runK_recorded_1107063.zip` (zip sha256 591458e230d9d009a0e4d88ac0d403e507e5dca048971c42dbebff033adbb71e; member sha256 44abee9af643d203dc3aca2d004d54f69f2d65e9cffd9936d8f4249c0512a9f2; 1,107,063 orbit lines) and member `exceptions5.txt` of `solvers/runs/runJ_recorded_165811.zip` (zip sha256 dbd43d93f5951b25e3b0efd33139c1867896d101b1cbba38779ee7aaeaedea9a; member sha256 5612dc24699c0b947971e47aa78cc598b4d6cd683f8df213e4b28d053de72a53; 165,811 orbit lines). Columns: representative, $S_5$, $m$, $W_t$, order of the stabiliser, orbit size, number of leaves, three decimals. $\Phi_5=S_5/2^m$, $\omega_5=W_t/(4\cdot2^m)$, $K_5=3360+(13440\,S_5-141\,W_t)/(248\cdot2^m)$. Program: `measure_records.py`, log `measure_records.log`.

| quantity | record of run K | record of run J |
|---|---|---|
| longest line | 177 bytes | 177 bytes |
| characters in the representatives | `0` to `9` and `a` | `0` to `9` and `a` |
| number of blocks $k$ | 5 to 11 (44 lines with 11) | 5 to 11 (12 lines with 11) |
| $m$ | equal to $k$ on every line | equal to $k$ on every line |
| largest $S_5$ | 51,744 | 51,744 |
| largest $W_t$ | 20,608 | 20,608 |
| largest order of a stabiliser, largest orbit | 768; 79,994,880 | 768; 79,994,880 |
| largest number of leaves of one orbit; sum | 1,518; 352,761,625 | 1,364; 50,951,542 |
| $13440\,S_5$, largest | 695,439,360 | 695,439,360 |
| numerator of $K_5$ over the denominator $248\cdot2^m$, largest | **2,399,091,072** (denominator 507,904) | 2,399,091,072 |
| $K_5$ in lowest terms: largest numerator, denominator | 37,530,255; 7,936 | 37,530,255; 7,936 |
| $13440H_5$ in lowest terms | 586,425; 124 | 586,425; 124 |
| $\omega_5$ in lowest terms | 331; 128 | 331; 128 |

The numerator over the common denominator is larger than $2^{31}-1=2{,}147{,}483{,}647$ ($2^{31}/2{,}399{,}091{,}072=0.895$) and smaller than $2^{32}$. A program that formed $3360\cdot248\cdot2^m+13440\,S_5-141\,W_t$ in a signed 32-bit integer would wrap on the lines with $m=11$. No program of part B forms it in a fixed-width type: `record_bound.py`, `record_bound_F.py`, `set_cmp.py`, `consistency.py` use Python fractions, and `komega_list.cpp` returns the two sums and never forms $K_5$. (Seen by a search of text, not audited: the solvers agent's `d5orbits_stream.cpp` forms $13440\,S_5-141\,W_t$ in 128-bit integers, line 207.)

### 3. The programs behind a claim

#### 3.1 `tb_node_check.cpp`

1. **Where, what.** `solvers/solvers-code-v7.zip` (sha256 c43e57790d4e39c1e6f5efdb4ef992bf086a93b85ef3f6bc6c23529f06aaccb6), member `solvers-code-v7/foreign/tb_node_check.cpp`, 5,899 bytes, sha256 d5af9bb14f776d85d7d2e3094fa5ad037de931493858d5c3b2b43381571fe1d6; the original is the member `tb_node_check.cpp` of `reductions/d6-code-logs.zip` (sha256 f13e2cfe767d309350f5d2dc29f7e3297f5164b06fa199a0f0060881bc72ca29) with the same sha256, and so is the local copy. C++. Claims C:runK and C:runJ: check (A2) (every closed node must be top-complete) and check (A3) (no recorded leaf and no representative is top-blind). It is called by `verify_closed.py` (closed nodes), by step 3 of `reduce_leaves.sh` (leaves) and by `close_accept_parts.py` (representatives), all of the solvers agent.

2. **Fixed-width values.**

| quantity | type | largest value | argument |
|---|---|---|---|
| number of planes | `size_t` | 1,240 | fixed; the program stops if it differs (read from code) |
| mask of the class directions of a plane, mask `placed` | `unsigned` (32 bits) | bits 1 to 31; `1u << a` with $a\le31$ | read from code; a shift by 31 of an unsigned 1 is defined |
| block of a label, `blk[l]` | `int` | 0 to 40 for the characters that the engine writes for the blocks 0 to 40; negative for a free label | read from code (`dec`) |
| class blocks `c[4][2]`, counters `partners` | `int` | block numbers; at most 5 | read from code |
| number of lines read `n`, number top-complete `tc` | `long` | at most the lines of one call: all leaves of a job (sum over the 76 jobs of run K 352,761,625), all closed nodes of a job (sum 199,743), 1,107,063 representatives | measured (Section 2; Appendix J for 199,743). On the machines of the runs `long` has 64 bits (assumed: Linux x86-64). Even 32 bits would hold: $2^{31}/352{,}761{,}625=6.09$ |
| `N` of the self-test | `int` from `atoi` | not used in the runs | read from code |

3. **Overflow.** None of these can overflow for any input; the counters are 64-bit. A line whose first token does not have 62 characters, an empty line and a line that begins with `#` are skipped and not counted. This would pass silently in the program itself; the three callers notice it, because each compares the number in the line `nodes N, top-complete M` with the number of lines that it sent (read from `verify_closed.py` line 50, `reduce_leaves.sh` line 43, `close_accept_parts.py` line 154).

4. **Floating point.** None.

5. **Input decoding (not an overflow, but the same kind of gap).** `dec(ch)` is `ch - '0'` for a digit and `ch - 'a' + 10` for every other character except the point. Hence the ten characters with the codes 87 to 96 (`W X Y Z [ \ ] ^ _` and the backquote) are decoded as 0 to 9 and collide with the digits; every other character below `a` is decoded as a negative number and is treated as a free label; characters above `z` get the numbers 36 and more. The engine writes a block $v$ as `'0'+v` for $v<10$ and as `'a'+v-10` otherwise (`d5glue.cpp`, line 58 of version 7, line 75 of version 7.3; read from code). So for a line that the engine wrote: blocks 0 to 40 are decoded to themselves; a block of 41 or more would be written as a byte above 127, which the program reads as a free label, and then a node cannot be called top-complete because of that label (the safe direction for (A2); for (A3) see the next sentence). For the leaves and representatives of (A3) the unsafe direction would be a class label read as free; the representatives of both records use the characters `0` to `9` and `a` only (measured, Section 2), and a leaf has the number of blocks of its representative, at most 11.
   The files of the closed nodes stayed on the machines of the jobs, so their bytes could not be measured; that they contain only what the engine's `enc` writes is read from the source of the engine, and the digest in the log of the engine, which `verify_closed.py` compares, ties the lines of the file to the lines that the engine hashed.

6. **Verdict.** Exact for every line over the characters that the engine can write. Not exact for a crafted line with one of the ten characters above. Exact in the runs of the claims.

7. **Tests** (log `tb_crafted.log`, sha256 148910550677e760adeb6e10c71c68c7175859e9d6ad82621df2d092e2fbacd1; input `tb_crafted.txt`, sha256 a6a93a41584a662a94abf73331c825a5b8751e2920cf8bf665005dad30243f7e, written by `mk_tb_crafted.py`).
   - Self-test with 2,000 random nodes: `SELFTEST OK`.
   - Line 2: a top-complete node in which one class is written with `W` and its partner class with `0`. As characters the line has four blocks and is not a top. Output: `TOPCOMPLETE`. **This is a false statement on a crafted input.** Line 6: the same with the backquote and `9`: `TOPCOMPLETE`.
   - Line 3: the class written with `A`: `NOT` (read as free). Line 4: blocks written `{`, `|`, `}` (the engine's characters for the blocks 36, 37, 38): `TOPCOMPLETE`, which is right. Line 5: 63 characters: no output and not counted (`nodes 0`). Line 7: all three blocks one character: `NOT`.

#### 3.2 `komega_list.cpp`

1. **Where, what.** `reductions/runK-dryrun.zip` (sha256 461cf8c3737f40371a0e2e3e8c78c1f664ef1f69f895c90013d4f8ccbce848c9), member `runK-dryrun/src/komega_list.cpp`, 2,782 bytes, sha256 33bd9a18e5b4e71facddcf8cedec4b83dc5a4279949cc798baeb6e2db008af54; the same bytes in `record-bound.zip` (sha256 62b9ed09f6a762140f228fb3c7b355a73e6b5edb094cff3d2ee6a9dc5644c7bd), `run-checks.zip`, `d6-code-logs.zip`, `familyA-K5-table.zip`. C++ with OpenMP. Claims C:recK and C:runJ: the exact $\Phi_5$ and $\omega_5$ of every recorded partition. It prints, per line, $k$ and the two integer sums `sphi` and `som`; $\Phi_5=\texttt{sphi}/2^k$, $\omega_5=\texttt{som}/2^{k+2}$. The fractions and $K_5$ are formed by the caller in Python.

2. **Fixed-width values.** $k$ is the number of blocks, $C=2^{k-1}$.

| quantity | type | largest value | argument |
|---|---|---|---|
| `chi[l][x]` | `int8_t` | $\pm1$ | read from code |
| `vec[i][x]`, sum of the signs of the labels of block $i$ at the point $x$ | `int` | absolute value at most 62 (62 labels) | read from code |
| `T[x]`, signed sum of the block vectors | `int` | absolute value at most 62 at every step of the Gray code (it is always a signed sum of all 62 labels); measured in the records: 46 (`komega_own.py`) | read from code; measured |
| `T[x]+T[x^w]`, `mx - mn`, `mnr` | `int` | at most 124, 124, 248 | read from code |
| number of blocks $k$ | `int`; table `vec[20]` | at most 20: with a 21st block the program prints `too many blocks` and exits with status 1 | read from code; tested |
| $C=2^{k-1}$, loop variable `z` | `long long`; Gray code in `unsigned` | at most $2^{19}=524{,}288$; in the records $2^{10}$ | read from code; measured |
| index of the flipped block, `__builtin_ctz(diff)+1` | `int` | at most 19 | read from code |
| `sphi` | `long long` | at most $124\,C\le65{,}011{,}712$; in the records 51,744 | read from code; measured and tested on all 1,107,063 lines |
| `som` | `long long` | at most $248\,C\le130{,}023{,}424$; in the records 20,608 | the same |
| block number read from the file, index into `ren[64]` | `int` from `strtol` | must be 0 to 63; the callers write 0 to 35 (`DIG.index` of a character of `0-9a-z`); in the records 0 to 10 | read from code (callers); measured |
| number of lines `n` | `int` from a `size_t` | 1,107,063 (run K), 165,811 (run J); $2^{31}/1{,}107{,}063=1939.8$ | measured |
| index into the array of all entries | `size_t`, formed as `(size_t)i * 62` | 68,637,906 | read from code |
| line buffer | 1,024 bytes | the callers write at most $2+62\cdot3=188$ bytes per line | read from code |

3. **Overflow.** With at most 20 blocks no sum can exceed $1.4\cdot10^8$ in a 64-bit integer ($2^{63}/130{,}023{,}424=7.1\cdot10^{10}$), and the 32-bit values stay below 249. More than 20 blocks: noticed (exit 1; the caller then gets no output and stops with "komega_list returned 0 values"). A block number of 64 or more: an index outside `ren[64]`; in the tests the program ended with a segmentation fault, which the caller notices in the same way, but this is not guaranteed. A negative block number: an index before the table, **not noticed** (tested: a value is printed). A line with fewer than 62 entries, or with an entry that is not a number: the missing entries are read as 0, **not noticed** (tested). An empty line: read as a partition with one block. More than $2^{31}-1$ lines: `n` would wrap, not noticed.
   None of these can occur in the runs: the input file is written by `record_bound.py` or `record_bound_F.py` from the representatives, after the test that every representative has 62 characters, one line per representative, with the numbers `DIG.index(c)` (a character outside `0-9a-z` raises an error in Python).

4. **Floating point.** None.

5. **Verdict.** Exact in the runs of the claims: largest `sphi` 51,744 and largest `som` 20,608 against $2^{63}$ (margin $2^{63}/51{,}744=1.8\cdot10^{14}$; even 32 bits would hold with the margin $2^{31}/51{,}744=41{,}502$). Exact for every input file whose lines have 62 block numbers in 0 to 63 and at most 20 blocks. Not safe for other files.

6. **Tests.**
   - The whole record of run K, 2 threads, 44 s: 1,107,063 lines, largest $k$ 11, `sphi` 51,744, `som` 20,608; the representative and the two sums agree with the columns $S_5$, $m$, $W_t$ of the file on every line (`repro_records.log`, sha256 92cd5260a323f6aff90f3d271cbbe3c49071562a83e14b91656011a3193ca9c0).
   - An independent evaluation from the definition in Python integers, over all $2^k$ sign vectors, without Gray code (`komega_own.py`): 72 lines of the record of run K (the first 12 of the 44 lines with 11 blocks and 60 random lines) and 42 lines of the record of run J: 0 differences (`tests_values.log`, sha256 a1a949b42fcdde907e1cb866cdf7551076b7f9442b8346efec468c5f161c42c4).
   - Random partitions with 12, 16, 18 and 20 blocks against a second evaluation (`mk_komega_crafted.py`): equal; with 20 blocks `sphi` = 16,953,196 and `som` = 13,677,208, below the bounds 65,011,712 and 130,023,424.
   - Crafted lines (same log; inputs in `crafted_komega/`): 21 blocks: exit 1, `too many blocks`. Block number 63: right result. Block number 64 and block number 1,000,000: segmentation fault, no output. Block number $-1$: exit 0 and the line `5 444 336` (the right values for the partition, with $-1$ as a block of its own, would have $k=6$); a silent wrong line. 40 entries instead of 62: exit 0, the values of the line completed with zeros. An entry `x`: exit 0, the entries from there on read as 0. An empty line: an extra output line `1 0 0`.

#### 3.3 `ketest.cpp`

1. **Where, what.** `reductions/runK-dryrun.zip`, member `runK-dryrun/src/ketest.cpp`, 15,623 bytes, sha256 3f37ded1559653999769bbd038413e52235bf0cf81f4a757720bdc50acf42322; the same bytes in `record-bound.zip` and in `corollary-S8E.zip` (sha256 5e69a85a9505051ccc7758492cb7ff216ec4e8505e74367d15424d9abafa0ed6). C++. Claims C:recK and C:runJ (top-blind, $\bar Q$ test, kind D, kind E, pair-free, on every line of the record) and C:lists (Computation F2:Q4: the start-up test, 4 affine maps of $Q_4^*$ onto itself and none onto its exchanged form). `kdtest.cpp` and `qbtest.cpp` are its two earlier states (Section 4).

2. **Fixed-width values.** After the test of the token (62 characters over `0-9a-z`) every array index and every loop bound is a constant of the geometry; the only values that depend on the file are counters.

| quantity | type | largest value | argument |
|---|---|---|---|
| tables: planes, ordered triples, GL(4,2) | `size_t` | 1,240; 26,040; 20,160; each tested at start | read from code |
| block of a label | `char` of the token | codes 48 to 122 | read from code |
| tables `m[128]`, `back[128]` of the kind-E test, indexed by the code of a block character | `int` | index at most 122 | read from code |
| label sets of a pattern, `1ULL << (2*(a-1)+b)` | 64-bit unsigned | bits 0 to 61 | read from code |
| the set of the patterns of a partition | `std::set` of arrays of four 64-bit masks | the full label sets; no hash, no truncation | read from code |
| `tb`, `kd` (planes), `ke`, `keSw` (hyperplanes) | `int` | at most 1,240; 62 | read from code |
| `qsys`, `weak` (systems), counts of affine maps | `long` | at most 1,666,560; 322,560 ($2^{31}/1{,}666{,}560=1288.6$) | read from code |
| counters of lines and of kinds | `long` | at most the lines of the file: 1,107,063 (in four parts of at most 276,893) | measured |
| line buffer | 65,536 bytes | longest line of a record 177 bytes | measured |

3. **Overflow.** None possible for any input. A line longer than the buffer is read in pieces, and a piece without a valid token is counted as malformed (tested). A malformed line makes the exit status 1 and is counted in the last lines of the output. A partition with a pair is tested like any other and counted ("partitions that are not pair-free").

4. **Floating point.** None.

5. **Verdict.** Exact for every input.

6. **Tests** (`tests_kinds.log`, sha256 fb5f7124be4beef172d0c51c7c4f0b89cf014439dd9698a65aed369d7abbb277).
   - A sample of 1,303 lines of the record of run K (every 900th line, every 400th line that passes the $\bar Q$ test, and all 21 lines that the published verdict file does not call D or QB): the 1,303 verdict lines are identical with the published lines of `kinds_all.verdicts` (member `logs/kinds_all.verdicts.xz` of `runK-dryrun.zip`, unpacked sha256 65ce017f105bf1d9c79680fa7dd8b00fbc06c30a673347cd448ec1b48b931140). The other 1,105,760 lines were not run again.
   - The published logs `ketest_kindE_orbits5.log` and `ketest_probe4722_NONE_33.log` of `corollary-S8E.zip`: reproduced, identical.
   - Crafted lines (`ketest_crafted.txt`, sha256 5aa7dc3beb970c1b98b9b5aaf32c5b110d513d53208a26d16c183cdffab88e26): a token with an upper-case letter, a token of 61 characters and a line of 70,000 characters are reported as `MALFORMED` and make the exit status 1; a partition with a pair gets `pairfree=0`; a partition with 36 blocks is evaluated; a carriage return at the end of a line does no harm.

#### 3.4 `kftest.cpp`

1. **Where, what.** `reductions/runK-dryrun.zip`, member `runK-dryrun/src/kftest.cpp`, 9,338 bytes, sha256 8ee62d688168a0e5e07f571c5a83e7230f998f59c0e24a7d87e9af604425d87c. C++. Claim C:recK: the test of kind F (a partition is an image of $F_1$ or $F_2$ under $G_5$). Method: block sizes as a filter, then all 639,959,040 elements of $G_5$; a hit is confirmed by applying the element (function `check`). There is no canonical form and no hash.

2. **Fixed-width values.**

| quantity | type | largest value | argument |
|---|---|---|---|
| spans of the columns of the matrix, `1u << v` | `unsigned` | bits 0 to 31 | read from code |
| number of elements found | `long long` | at most 639,959,040 ($2^{31}/639{,}959{,}040=3.36$; 64 bits used) | read from code |
| number of blocks of a partition, block sizes | `int` | at most 36 (alphabet), at most 62 | read from code |
| table `map[62]` indexed by a block of $F_a$ | `int` | index at most 7 | read from code |
| table `id[128]` indexed by a character | `int` | characters tested before use | read from code |
| counters of lines | `long long` | 1,107,063 | measured |
| line buffer | 4,096 bytes | longest line 177 bytes | measured |

3. **Overflow.** None possible. A line whose first field is not a string of 62 characters over `0-9a-z` is counted as malformed in the last line of the output and is otherwise ignored; the exit status stays 0. `record_bound_F.py` does not read that count. On the record the count is 0 (tested). The direction of such an omission: an orbit of kind F would be left without a name, which raises $f'$ or breaks (J1); it cannot give a name to an orbit that has none. Unlike `ketest`, `kftest` reads the first field only; a file with an identifier before the partition is therefore not usable (tested: such a line is counted as malformed).

4. **Floating point.** None.

5. **Verdict.** Exact for every input.

6. **Tests.** On the whole record of run K (4 s): `F1` 1, `F2` 1, malformed 0; the output is identical with the published member `w/kftest_K.log` of `runK-record-check.zip` (sha256 d1a7110efbd447d4e4692b1427445aa7f6e875d3d8533e471db51d73c11d7339). `kftest --selftest` (45 s): identical with the published `w/kftest_selftest.log` (sha256 c6f9e0ac66201eb34fdc7f991d23583e897652eb5d406162c101fc1a08416004). Logs: `repro_records.log`, `repro_kftest_K.log`, `repro_kftest_selftest.log`.

#### 3.5 `record_bound_F.py`

1. **Where, what.** `reductions/runK-dryrun.zip`, member `runK-dryrun/src/record_bound_F.py`, 9,453 bytes, sha256 e886d6b1e829d4be58a4ad1e0aaf9db71bf44048f5b4195be0c1a3a977120343. Python 3, modules `fractions`, `math`, `collections`, `subprocess`; no numpy. Claims C:recK ((J1) to (J5), $f'$, the counts of the names) and C:arith (the thresholds and the bound).

2. **Fixed-width values.** None. $S_5$, $m$, $W_t$ are Python integers; $13440H_5$, $\omega_5$, $K_5$, the floor, the thresholds and the bound are `Fraction` objects; all comparisons are comparisons of fractions. The names are looked up in Python dictionaries whose keys are the full representatives of 62 characters. The output of `komega_list` is parsed with `int`.

3. **Overflow.** Not possible. If `komega_list` returns a number of lines other than the number of orbits, the program stops; if a value differs from the file, it stops ("STOP").

4. **Floating point.** `float(...)` occurs only inside `print` with `%.6f`, for the decimals after "=" that are for reading. No comparison uses a float. The decimals after "<" and the test "= or <" are made by the function `up` with `math.ceil` of a fraction and integer division, which is exact. A decimal after "=" in the log is the fraction converted to a double and then rounded by `%.6f`; it can differ from the nearest decimal only if the fraction lies within about $10^{-12}$ of a rounding boundary, and it decides nothing.

5. **Verdict.** Exact for every input.

6. **Tests.**
   - The whole record of run K with `KOMEGA`, the published verdict file and the `kftest` log made here (95 s): the output is **byte-identical** with the published member `w/rbF.log` of `runK-record-check.zip` (sha256 c898590e9d29c76a9350a16d580b18ada5211d6ae3ca64dbefba1f1d88ea7a8d). Log `repro_records.log`; output `repro_rbF_K.log`.
   - Crafted records made from the sample of 1,303 lines (`mk_rbF_crafted.py`; inputs in `crafted_rbF/`; log `tests_rbF_crafted.log`, sha256 38c78e09e4f4f863d9c511484319741246ec09c156c740a118c8597491f84914): $S_5+1$ on one line: STOP, exit 1. All $S_5$ and $W_t$ multiplied by $2^{200}$ and $m$ raised by 200: the same output as for the sample, byte for byte. $W_t-2^{64}$ on one line (equal to $W_t$ modulo $2^{64}$): STOP. $S_5+2^{32}$ on one line: STOP. $S_5$ written as `1620.0`: `ValueError`, exit 1.

#### 3.6 `record_bound.py` (version 2)

1. **Where, what.** `reductions/record-bound.zip`, member `record-bound/record_bound.py`, 12,012 bytes, sha256 d7cddfe2cc4ac251c99fa47e865c20ee4fa36943b0febb3932046e2a88e845b6. Python 3. Claim C:runJ: the kinds above $f'=\frac{37484529}{7936}$, (K$_b$), (Q$_b$), the smallest $\omega_5$.

2. to 5. As for `record_bound_F.py` (the same reading of the file, the same use of `komega_list`, fractions everywhere). One place deserves a sentence: if no orbit is without a kind and no floor is given, the program uses $f'=\min K_5-10^{-6}$ as a fraction; in the run of the claim a floor is given and two orbits are without a kind, so this branch is not taken (read from the published log). Floats occur in `print` only. **Verdict:** exact for every input.

6. **Test.** The whole record of run J with `KOMEGA` and the published verdicts (`my_kinds.log.xz` of `runJ-record-check.zip`, unpacked sha256 725ea944588060d89463bbb418cf8d41aa4c2a21fd39b470cc730dfaad810584), 15 s: the output is byte-identical with the published member `record_bound.log` of `runJ-record-check.zip` (sha256 1142d858ef4ab126534a7cd3fa6ea429a39c43bcf1bccd9443d08acad07989f8). Log `repro_records.log`; output `repro_record_bound_J.log`.

#### 3.7 Drivers and comparisons of the record checks

| program | zip : member | sha256 | what it does | integers, floats |
|---|---|---|---|---|
| `run_dryrun.sh` | `runK-dryrun.zip` : `runK-dryrun/src/run_dryrun.sh` | 0aad9db0b6c5f6de6f9f5bf1484cdcbaa7b0dbebe2ee66c4c2bb417b4627f160 | compiles, splits the file into parts (`split -n l/N`, with `cmp` of the parts against the body), runs `kftest`, `ketest`, `record_bound_F.py`, `cmp_kinds.py` | no arithmetic. The exit status of a `ketest` part is written to a file and not tested; a part that failed would leave orbits without a verdict, which `record_bound_F.py` counts and treats as without a name (read from code) |
| `cmp_kinds.py` | `runK-dryrun.zip` : `runK-dryrun/src/cmp_kinds.py` | 6e527a569e5270a9a1fbf5832ede7247bcb4714e74d3d7cb5bc1d03f81a3bfa6 | my names against the kind column of the structure agent's file, line by line | Python counters and dictionaries with full keys; no float |
| `set_cmp.py` | `runK-record-check.zip` and `runJ-record-check.zip` : `set_cmp.py` | 0b8d58539e4578169a604dc55913b84457150a7a1b97658dbba20fba940bf24e | the record against the expected set, with $K_5$ as `3360+F(13440*S5-141*Wt, 248*2**m)` | Python fractions; `float` in `print` only |
| `run_final_e.py` | `runJ-record-check.zip` | 17731e9d163e884da2ebbea7f34d9ad2920b3fb9eda275ccb6b71f2f938d483b | merges the four `ketest` parts of run J, compares with the structure agent's kinds, calls `record_bound.py` | Python integers; asserts that every representative has exactly one verdict |
| `runK_real_first.sh`, `runK_real_pack.py` | `runK-record-check.zip` | 7e78db945e17634b66781c9a018e8be675fde954f1eebd89fde2787fd62963a6, 1a3ab65cf64beb68e8bf1627169741f8a31c09b95ae79fc41469148e07da5bfc | first pass; the final assertions and the package | Python integers; one float, the wall time of `ketest` in minutes, printed only |
| `consistency.py` | `runK-dryrun.zip` | cf74a11520c5e96f677a27067da69704dde681d6af6d092b1a5f3815deba0370 | the expected record of run K against the record of run J | Python fractions |

Verdict for all: exact for every input (read from code). Test: `cmp_kinds.py` on the record with the verdict files gives the published member `w/cmp_kinds.log` byte for byte (sha256 8c3fdd9164d4a461156aafd65885866fb50850d1fddeeda9606333f1f90d75bc; that log has no meaning on the record file, as the README of the package says, and is compared here only as a repeat).

#### 3.8 `theoremR_check_d.py`, `rigidity.py`, `theoremR_check.py`

1. **Where, what.** `reductions/level7-w2.zip` (sha256 5501fb307533886256d7f79bff9a9d1b16cba7670cb762bbe45e520639c9eea3), members `level7-w2/theoremR_check_d.py` (5,608 bytes, sha256 598a404dc5408b7cbf477b094d4ba36c41c383206b787090c3c0aa9c7b75d20e) and `level7-w2/rigidity.py` (sha256 ef51d5517264de434bbc47c4c50506c55ca8ca82f999cdd5e710b894476e8caf; the same bytes in `d6-code-logs.zip`); `reductions/d6-code-logs.zip`, member `theoremR_check.py` (sha256 9c3b7772f0ffef40a013b3823c95bdc1345515ea0d582580fc11aa4fd136c7ea). Python 3 with numpy. Claim C:lists: Computations E:R2 and I:R27, hypothesis (R2) at the 32 reference nodes of level 6 and of level 7. `theoremR_check_d.py` is the producer; from `rigidity.py` it uses `par` and `H` (the latter only for $H_2$ of the 203 partitions of six classes, to find the 8 tops).

2. **Fixed-width values.** $N=2^d$ points, $d$ the level.

| quantity | type | largest value | argument |
|---|---|---|---|
| `chi`, the table of $(-1)^{a\cdot x}$ | numpy int64, $N\times N$ | $\pm1$ | read from code |
| `vb[i][x]`, signed count of the placed labels of block $i$ at $x$ | numpy int64, $3\times N$ | absolute value at most the number of placed labels, $2\cdot40=80$ at level 6 and $2\cdot80=160$ at level 7; measured 32 and 64 | read from code; measured by `r2_own.py` |
| `Pz`, sum of one to three rows of `vb` | numpy int64 | absolute value at most 160; measured 32 and 64 | the same |
| `vb.sum(axis=0)` | numpy int64 | 0 in every case (the test); at most 160 before the test | the same |
| `Mz`, the maximum on the plane | Python `int` from `int(...)` | 24, 32 (level 6); 48, 64 (level 7) | published logs; tested |
| the total $\sum_zM_z/8+c/2$ | `Fraction` | 24; 48 | the same |
| in `H(2, asg)`: `cov` (4 points), `arr` ($2^k\times4$, $k\le6$), `arr.max(axis=1).sum()` | numpy int64, converted with `int` | entries at most 6; the sum at most $64\cdot6=384$ | read from code |

3. **Overflow.** Every array has the explicit type `np.int64`, so the width does not depend on the platform. The largest entry possible at level $d$ is $2(2^d-1)$; an overflow of int64 would need $d\ge62$. Margin at level 7: $2^{63}/160=5.8\cdot10^{16}$. An overflow would not be noticed by the program, and it cannot occur.

4. **Floating point.** In `print` only (`%.6f` of the bound at level 7). The decisions are `int(Pz[off].max()) <= Mz - S` (Python integers), `(vb.sum(axis=0) == 0).all()` (int64) and `tot != TOT` (fraction against integer). The random numbers of the control part choose configurations and decide nothing.

5. **Verdict.** Exact for every level that fits into memory; exact in the runs of the claim with the margin above. `theoremR_check.py` is the same computation at level 6 on random configurations (arrays int64, entries at most 80): exact.

6. **Tests.**
   - `python3 theoremR_check_d.py 6 1 25` and `... 7 1 25`: identical with the published logs `logs/theoremR_check_6.log` and `logs/theoremR_check_7.log` (`repro_lists.log`, sha256 08df0ca67a7bef2e90c79e81d0d2c97c5d47e8020924c6529383247f4d168881).
   - `r2_own.py` (sha256 394192a6e079468fa79c1066c415b6e83d0bedbac5d1ca38a6352444ca043767): the 32 reference nodes of each level recomputed in Python integers without numpy, with the tops built as the matchings of the six classes into three pairs of different types (not through $H_2$): the same placed and free directions, the same maxima $M_z$, the same totals 24 and 48, 0 failures; largest absolute entry 32 at level 6 and 64 at level 7 (`tests_values.log`).
   - Other levels as an extreme option: level 5 (total 12, margin 8) and level 8 (total 96, margin 64): 32 of 32 reference nodes pass (`tests_lists_crafted.log`, sha256 8d4d133cc0841004f677f999449b44b6b26e535a131596f10081a157e2a0c20a).

#### 3.9 `classnode_forced.cpp` and `dnode_forced.cpp`

1. **Where, what.** `reductions/class-node-trees-4725.zip` (sha256 fe69e8446972a97b53213e308b3e338a5b43320d1aae28cc239cf0dbb2941aab), member `s6/classnode_forced.cpp`, 6,849 bytes, sha256 735b4e14346dd51876104b3f22d045b2579c62b6f7f52994bed86c73b7b42f54; `reductions/kindD-closures.zip` (sha256 0369b4526caf4d753fabbb467fd6b46174f76b02bdf7f32f2979bb131e710590), member `kindD-closures/extra/dnode_forced.cpp`, 6,364 bytes, sha256 ec4bd213b6e291eb170fb78681c32560b41ae2a9a4d58dffb0ffebfb54e6486c. C++. Claim C:lists: on every line of the node files of Theorems PP, UV (14 and 5 nodes) and D (33, 21, 124 nodes), only forced labels are placed.

2. **Fixed-width values.**

| quantity | type | largest value | argument |
|---|---|---|---|
| entry of a node line (block or $-1$) | `int`, from `(int)strtol(...)` | in the node files $-1$ to 4 | measured (`repro_lists.log`: all five files have 127 tokens on every line) |
| set of placed labels, label sets of a pattern, `(u128)1 << i` | unsigned 128-bit | bits 0 to 125 | read from code |
| the set of solutions | `std::set` of pairs (g, sorted vector of 128-bit masks) or of `Pat` records with the full mask | full label sets; no truncation | read from code |
| number of solutions `nsol` | `long` | at most 31 times the number of patterns of a hyperplane; 1 on every line of the five published logs | read from code; tested |
| line buffer | 65,536 bytes | longest node line 310 bytes | measured |

3. **Overflow.** The masks cannot overflow (126 labels in 128 bits). The block numbers are only compared, so their size does not matter, with one exception: `strtol` returns a `long`, and the cast to `int` keeps the low 32 bits, so that two block numbers that differ by a multiple of $2^{32}$ are read as one block. This would pass silently. A line with fewer than 126 entries is completed with zeros, also silently (in the test the line then fails, because labels appear in block 0). In the node files the entries are $-1$ to 4.

4. **Floating point.** None.

5. **Verdict.** Exact in the runs of the claim. Exact for every file whose node lines have 126 entries in the range of a 32-bit integer.

6. **Tests** (`repro_lists.log`, `tests_lists_crafted.log`). The five node files of the structure agent give the published logs `classnode_forced_pair.log`, `classnode_forced_uv.log`, `dnode_forced_dt.log`, `dnode_forced_qd.log`, `dnode_forced_dd.log` (all lines but the last, which carries a path, compared by sha256: equal). A node line with one block renamed 100,000: same verdict (right). A line cut after 99 entries: `SOME LINE FAILS`, exit 1.

#### 3.10 `enode_forced.cpp`

1. **Where, what.** `reductions/corollary-S8E.zip`, member `corollary-S8E/enode_forced.cpp`, 11,371 bytes, sha256 4a610541e8e52b214a6c1b697417cdd458cb087a47292e117f5aad0593bf4772. C++. Claim C:lists: the 80 class nodes of Theorem E.

2. **Fixed-width values.** As in 3.9, and in addition:

| quantity | type | largest value | argument |
|---|---|---|---|
| tables `m[256]`, `back[256]`, indexed by a block number of the file (in `e4count` and in the test of the reference pattern) and by a character of $Q_4^*$ | `int` arrays on the stack | index: block numbers 0 to 7 in the node file; characters `0` to `5` | measured (`e_class_nodes_80.nodes.txt`: entries $-1$ to 7); read from code |
| count of affine maps | `long` | at most 645,120 | read from code |
| fields of the index line, read with `sscanf` without a test of the return value | `int`, `char mode[8]` with `%7s` | `cases=` at most 3,880 in sum, `g` at most 63 | published log |
| sums of the fields `cases=` | `long` | 16, 384, 208, 3,880 | published log; tested |

3. **Overflow.** A block number of 256 or more is an index outside the two tables. This is **not tested by the program**. In the node file the largest block number is 7.

4. **Floating point.** None.

5. **Verdict.** Exact in the run of the claim (block numbers 0 to 7 against tables of 256). Not safe for a node file with a block number of 256 or more or with entries outside the 32-bit range.

6. **Tests** (`repro_lists.log`, `tests_lists_crafted.log`). The node file and its index give the published log `enode_forced_80.log` (sha256 92d69db21bf049b343528a0f0c5ee8676994edf1afd91663880047c3982c3331 for both). Crafted, on the first node line: block 5 renamed 255: PASS (right). Renamed 300: PASS, with writes outside the tables that happened to do no harm. Renamed 100,000: segmentation fault. Renamed $2^{32}+5$: PASS, the number being read as 5 (here the same partition; with $2^{32}+4$ two blocks would be merged silently). Line cut after 99 entries: FAIL.

#### 3.11 `lemma0.cpp`

`reductions/class-node-trees-4725.zip`, member `s6/lemma0.cpp`, 2,455 bytes, sha256 a9603c819837be977a3e5488bb1fd70bae631bbf5a20565bee3b7c05d24dfa7c. C++, no input. Claim C:lists (Computation F1:zero). Values: label sets as 64-bit masks with the bits 0 to 61; a `std::map` whose key is the sorted array of the four full masks (no hash); counters `long`: 1,666,560 systems, 208,320 patterns. No float. The exit status tests the four numbers for equality. **Verdict:** exact. **Test:** the output is the published `s6/lemma0.log` (`repro_lists.log`).

#### 3.12 `pairs_trichotomy.cpp` and `pairs_trichotomy_d.cpp`

`reductions/d6-code-logs.zip`, member `pairs_trichotomy.cpp` (6,486 bytes, sha256 3c3d01a63721d6f32ec43e982d86664f2dd615340be3dad6691ebba1166aca01); `reductions/level7-w2.zip`, member `level7-w2/pairs_trichotomy_d.cpp` (6,730 bytes, sha256 20b79780e0bf463f0b39ae8c1cfe8f3ec60f6e4c5335d7b040ae7c6b7a5b316d). C++ with OpenMP, no input. Computations E:T and I:tri, which the proof of the main theorem does not use.

| quantity | type | largest value | argument |
|---|---|---|---|
| planes on each side | `size_t` | 1,240 (level 6); 10,416 (level 7) | tested |
| pairs of planes (loop) | `size_t` | 1,537,600; 108,493,056 | tested |
| matrix of shared classes, `1ULL << (6*c0 + c1)` | 64-bit unsigned | bits 0 to 35 | read from code |
| memo table | `unordered_map` with the full 36-bit matrix as key; the map compares the full key | 162 different matrices per thread at level 7 | tested |
| counters of configurations and of consistent pairs | `long` | 108,383,440 and 1,904,640 at level 7 ($2^{31}/108{,}493{,}056=19.8$; `long` has 64 bits here) | tested |
| `1 << LEVEL` and derived constants | `int` | 128, 254 | read from code |

No float. **Verdict:** exact at levels 6 and 7. **Tests:** level 6 with both programs and level 7 (17 s on 2 threads): the outputs are the published logs `pairs_trichotomy.log`, `logs/trichotomy6.log`, `logs/trichotomy7.log` without their timing lines (`repro_lists.log`).

#### 3.13 `typeB_orbits.py`, `typeB_maps.py`

`reductions/d6-code-logs.zip`, members `typeB_orbits.py` (sha256 4b94e1ff2b712013c8163ce2aa0e2ae2d348a0374efeb4e8121e5794a1fce884) and `typeB_maps.py` (sha256 ff36174ee38cd535812f54837f7111ce5b1b90ece4fe137d838497a26eaf72cc). Python without numpy. Claim C:lists (Computation E:classes: the four classes of the 384 nodes of type B and a map for every node). The canonical form of a pattern is a tuple of 14 small integers, the smallest over the 2,688 group elements; orbits are the keys of a dictionary, and Python compares the full tuples. In `typeB_maps.py` a node is recognised as an image by the full tuple of its 126 entries. No fixed-width value, no float. **Verdict:** exact for every input. **Test:** run in a copy of the archive: `typeB_orbits.log`, `typeB_orbit_reps.txt` and `typeB_orbit_maps.txt` reproduced byte for byte (`tests_lists_crafted.log`). (`typeB_universal.py`, which builds the 384 nodes, and `structure_check.py` belong to part A.)

#### 3.14 Arithmetic: `l7nums.py`, `l7rung3.py`, `paper_numbers.py`, `decimals_check.py`

1. **Where.** `reductions/corollary-S9.zip` (sha256 20cb55a45667169cee454ef2cd018a49ef788e3dfe12a41f0d2fa52b0414b36b), member `corollary-S9/l7nums.py`, sha256 60e5dad0d4b457856599cf5b6a6e1ae50a92ce9a67be4ba1b1cbbbfce99c54ec; `reductions/corollary-S9-F.zip` (sha256 552b2d5f53bfba097bebeb6e4c9790231f94c6726b890f55100f6e9148a95810), members `corollary-S9-F/l7rung3.py`, sha256 3fadbbbdfd6c89e57b660f3812bdfc166a91b8d2d94321bec66da163f1afd8af, and `corollary-S9-F/decimals_check.py`, sha256 463bbc0c281b4b75399ada1e5dc851552f56a7176fd4d940d1db46418744c01e; `paper/checks/paper_numbers.py` of the sources of the paper, 2,894 bytes, 41 lines, sha256 f077f17d3c776b71d230727797501bc20b40f7468e58d50d60bfc47d5bcf2f4e. Python 3, module `fractions`. Claim C:arith.

2. to 4. No fixed-width value. Every identity and inequality is a comparison of `Fraction` objects; in `paper_numbers.py` the decimal bounds are fractions too (`F(3514131, 10**7)`). `float` occurs in `print` only, for decimals shown beside the fractions. In `l7nums.py` the line `s >= k7` compares fractions; the two `%.9f` beside it are for reading. The decimals after "<" are made by `up` with `math.ceil` of a fraction (exact). `decimals_check.py` recomputes with fractions; a float appears only in the message of a failure.

5. **Verdict.** Exact (the first three have no input; `decimals_check.py` is exact for every pair that its pattern finds: a fraction `a/b` or `\frac{a}{b}`, then `=` or `<`, then a decimal with a point).

6. **Tests** (`tests_kinds.log`). `l7nums.py`, `l7rung3.py`, `paper_numbers.py`: outputs identical with `l7nums.log`, `l7rung3.log` and `checks/paper_numbers.log`; the last ends with `ALL OK`. `decimals_check.py` on `decimals_crafted.txt` (sha256 9f200a9fd3637ccd7ac8b09dd0fa5fce0edc90d7e1dd028ee4fa84e30e555788): a bound rounded down after "<" and a wrong last digit after "=" are reported, exit 1; a fraction with 39-digit numerator and denominator is handled exactly; `1/3 = 3.3e-1` is read as `1/3 = 3.3` and reported as wrong (the pattern does not know the exponent form; the error is on the safe side).

#### 3.15 `lemmaN_check.py`, `n1_nodes.py`, `s0_examples.py`, `same_bytes.py`, `chk6_records.py`

| program | where, sha256 | values | verdict | test |
|---|---|---|---|---|
| `lemmaN_check.py` | `corollary-S9.zip` : `corollary-S9/lemmaN_check.py`, d6cabad2a1a608f1fb1e6effa5d00d9c9bf0f11330bd27bef3a49826f60cc2f7 | Python strings and sets; nodes compared as full canonical strings of 126 characters | exact | output identical with `lemmaN_check.log` |
| `n1_nodes.py` | `paper/checks/n1_nodes.py`, ac7a1d2062606a9dc2ad943f30138fcf5e2628f3e215835aaaa82284bc0f3597 | Python integers; counts of directions | exact for every input | not run again; read from code |
| `s0_examples.py` | `paper/checks/s0_examples.py`, 7f274cd34e3d4017340dc956b7257edd59a07f8071e1813f6147d666a956d1ef | `cov` and `tot` are numpy int32 with entries at most the number of labels, 126 at level 6; the row maxima are converted to int64 before they are summed (`.astype(np.int64).sum()`), and the sum is at most $2^K\cdot126$ with $K$ the number of blocks ($K\le20$ would give $1.4\cdot10^8$); the value is then a `Fraction` | exact; margin of the int32 entries $2^{31}/126=1.7\cdot10^7$ | 2 s; output identical with `checks/s0_examples.log`, ends with `ALL EQUAL` |
| `same_bytes.py` | `paper/checks/stored-records-check.zip` : `stored-records/same_bytes.py`, dd66e3380c769832d5438193ab94fd174030ca69cd18b2c7a1d0f837e4d9aedf | Python integers; the sum of the byte counts is 212,122,343,009, which is larger than $2^{32}$ and is held in a Python integer; sha256 values compared as strings | exact for every input | output identical with `checks/same_bytes.log` |
| `chk6_records.py` | the same zip : `stored-records/chk6_records.py`, d5cae09bac83a8fede836529aa13550175811ae2c7a6bc5b01c07a46bb68ac6a | Python integers; sums of the counts that `treechk6` printed | exact for every input | output identical with `checks/chk6_records.log` |

### 4. Programs of the order on which no claim relies

Not named in Appendix J and in no evidence paragraph of the appendices (searched in all `.tex` files of the paper). Each was at least screened for numpy, fixed-width products and floats in decisions; "read" means read in full. None of them was run, except where said.

| program | zip : member, sha256 (first 16 digits) | why no claim relies on it | what the screen saw |
|---|---|---|---|
| `frk.cpp` | `frame-kind-test.zip` : `frame-kind-test/frk.cpp`, 49b21c159cb62ad8 | it tests the kind "frame" of a feasibility study (its README: "nothing here is a bound"). The test for kind F of Claim C:recK is `kftest.cpp`, not this program | read. Equality of images of the pattern is decided by `unordered_map<string,int>` with the full canonical string of 62 characters as key, and the index of first blocks by `unordered_map<u64,int>` with the full 62-bit mask; the maps compare the full keys, so a collision of hashes cannot merge two images. Not checked by the program: the characters of the list lines (`id[128]` indexed by an unsigned char: a byte above 127 is outside the table); `1u << bit` for the pairs of partner labels is formed before the test "more than 8 partner labels"; `1u << i` for more than 32 patterns. Test: the 21 FRAME lines of the record of run K give the published `outK_frame21.txt` (14 s; 833,280 images, stabiliser 768, product 639,959,040) |
| `record_bound_R.py`, `record_bound_R.v1.py`, `record_bound_R.v2.py`, `record_check_R.sh`, `mk_alt.py`, `mk_c3.py` | `record-check-R.zip`, 39ae395619a28779 (version 3) | a record check for Theorem R, which is not part of the bound ("NOTHING HERE IS A BOUND") | version 3 read to line 105, the rest screened: Python fractions; `round` of a fraction in a printed decimal; no float in a decision |
| `rootlist_check.py` | `rootlist-check.zip`, 88345da031b762e5 | the same study | read: Python tuples as keys; floats only in the choice of random completions of the control test |
| `kdtest.cpp`, `qbtest.cpp` | `run-checks.zip` : `run-checks/src/`, b1e2a8a0efb15545, cab72d591f63c9f6 (also in `class-node-trees-4725.zip` and `kindD-closures.zip`) | earlier states of `ketest.cpp`, used on the runs B, F, G, I, which no claim uses | compared with `ketest.cpp` by `diff`: the same code without the kind-E part (and without kind D in `qbtest.cpp`); the verdict of 3.3 applies |
| `runs_ingest.py`, `runs_report.py`, `omega_part.py`, `omega_file.py`, `omega_probe.py`, `runB_compare.py`, `blind4_test.py` | `run-checks.zip` : `run-checks/src/` | runs B, F, G, I and the probe at 4722 | read: Python integers and fractions. One float in a count: `omega_part.py` compares the six-decimal column $K$ of a part file with `float(K)` within $2\cdot10^{-6}$ (a check of a printed column) |
| `none33_efamily.py` | `none33-4722.zip`, ab0b058214c738a2 | the probe at 4722 | screened: no numpy, no float |
| `famA_k5_table.py`, `list_sizes.py`, `famA_table.py`, `famA_count.cpp`, `famA_spectrum.cpp`, `scan_famA.py` | `familyA-K5-table.zip`, `d6-code-logs.zip` | tables of family A for earlier plans; the paper's family of 962 orbits is the structure agent's | `famA_count.cpp` compares in 128-bit integers; its histogram uses a double. `famA_spectrum.cpp` holds $496\cdot2^{20}K_5$ in 64 bits (at most $3.5\cdot10^{12}$) and shifts by $k-1$, which must be at most 20. `list_sizes.py` and `famA_table.py` **count orbits with floats** (`h-k*min(b+0.125,omax) > f`): not exact, and not used |
| `komega.cpp` | `d6-code-logs.zip`, 8ba746fba4da9d67 | superseded by `komega_list.cpp`; the `komega.cpp` of Claim C:O3 is the structure agent's file of another sha256 | the evaluation is that of 3.2; the statistics shift by $18-k$, which is negative for $k>18$, and print doubles |
| `dval.cpp`, `list_omega4.py` | `d6-code-logs.zip`, 1b0c76a0aebd17ed, 36b58a27bd1ed218 | level-4 values for notes | integer sums in 64 bits; doubles in the printed values and in one printed test (`om >= maxom - 1e-12`); `list_omega4.py` reads the integers and uses fractions |
| `d4iso.cpp` | `d6-code-logs.zip`, 34d43a95e4e7b69e | isomorphisms of level-4 partitions for notes | tables `m1[40]`, `m2[40]` indexed by block numbers of the file without a test |
| `list_facts.py`, `list_facts.cpp`, `topblind_list.py`, `tops_check.py`, `theoremR_mid.py`, `shallow_checks.py`, `constants.py`, `hybrid_exact.py` | `d6-code-logs.zip` | facts of the notes `d6-light.md` and `d6-shallow-addenda.md` that the paper proves or does not use | read: integer logic and fractions; numpy int64 with entries at most 126 in `H`; floats in `print` and in the choice of random cases only |
| `hybrid_caps.py`, `hybrid_caps_all.py`, `nontop.py`, `gaps.py`, `rung4.py`, `k6exact.py`, `randtest*.py`, `rtest.py` | `d6-code-logs.zip` | exploration | `hybrid_caps*.py` and `nontop.py` **decide with floats** (bounds of the generator, `round`, `1e-6`); exploration only |
| `inflate7.py` | `level7-w2.zip`, e0d0ee7b7bce4b9e | writes level-7 nodes to show why level-7 trees are avoided; the bound uses no level-7 tree | read: Python integers, assertions |
| `s9R_checks.py`, `s9R_nums.py`, `s9R_rr_check.py`, `s9R_v4_check.py`, `s9R_v4a_check.py` | `corollary-S9-R.zip` | Corollary S9-R is not part of the bound | screened: fractions; floats in `print` only |
| `ladder_roots_check.py` | `runK-dryrun.zip`, 33a121781a83dad8 | a comparison of the root lists that Appendix J does not name | read: fractions, sets of full strings |
| `swapcheck.py` (the reductions agent's) | `corollary-S8E.zip`, 11fc048990428e09 | Appendix J names the structure agent's file of that name | read: Python dictionaries |
| the programs of `code.zip` (`exhaust*.cpp`, `bbx.cpp`, `tfcode.cpp`, `toponly.cpp`, `unsigned.cpp`, the Python scripts) | `code.zip` (sha256 0315415c62dd1991...) | the first day's experiments at small levels; Claims C:H4, C:H5, C:d4 rest on programs of the literature agent and of the solvers agent | not read; a search of text finds `double` in all seven C++ files |

### 5. The points of the order, one by one

- **numpy arrays.** Behind a claim: `theoremR_check_d.py`, `theoremR_check.py`, `rigidity.py` (all `np.int64`, entries at most 160 in absolute value, measured at most 64) and `s0_examples.py` (`np.int32`, entries at most 126, converted to int64 before a sum). No matrix product, no `astype` to a narrower type, no bit operation on uint64 in these programs. The habit that failed in `pb_check.py` (weights of a certificate in int64) does not occur in part B, because none of these programs reads a number from a file into a numpy array.
- **Products of counts in C++ `int`.** None found. The sums over sign classes in `komega_list.cpp` are `long long` and bounded by $1.4\cdot10^8$; the 32-bit values are bounded by 248.
- **Shifts.** `1u << a` with $a\le31$ on unsigned (`tb_node_check.cpp`, `kftest.cpp`); `1ULL << i` with $i\le61$ (`ketest.cpp`, `lemma0.cpp`) and $i\le35$ (`pairs_trichotomy*.cpp`); `(u128)1 << i` with $i\le125$ (the three forced tests); `1LL << (k-1)` with $k\le20$ (`komega_list.cpp`). All inside the type (read from code).
- **Reading without error checks.** `komega_list.cpp` (`strtoll`, `strtol`), the three forced tests (`strtol`, and `sscanf` in `enode_forced.cpp`): see 3.2, 3.9, 3.10; tested. `tb_node_check.cpp` does not test the characters of a line (3.1; tested). `ketest.cpp` and `kftest.cpp` test the token completely.
- **$K_5$ as integers over a common denominator.** Not done in part B. `komega_list.cpp` returns `sphi` and `som` (largest 51,744 and 20,608 in the records, in 64 bits); the Python programs form $K_5$ as a fraction. Over the denominator $248\cdot2^m$ the largest numerator in the records is 2,399,091,072, above $2^{31}$ (Section 2).
- **Comparison of fractions by cross multiplication in 64 bits.** None in the programs behind a claim. (`famA_count.cpp`, Section 4, cross-multiplies in 128 bits.)
- **Keys truncated to 64 bits that decide equality.** None. Every equality of partitions, patterns, orbits or nodes in part B is decided on the full data: full 62-bit or 126-bit label sets as keys of ordered sets and maps (`ketest.cpp`, `lemma0.cpp`, the forced tests), full strings and full masks as keys of hash maps that compare keys (`frk.cpp`, `pairs_trichotomy*.cpp`), full tuples and strings in Python, and no canonical form at all in `kftest.cpp` (exhaustive search, each hit confirmed by applying the element).
- **Counters of leaves.** `tb_node_check.cpp` counts lines in `long` (64 bits on the machines of the runs); the largest count over all jobs together would be 352,761,625 and is never multiplied. `kftest.cpp` and `ketest.cpp` count in `long long` and `long`.
- **Floats in a decision.** None in a program behind a claim. In programs of Section 4: `list_sizes.py`, `famA_table.py`, `hybrid_caps.py`, `hybrid_caps_all.py`, `nontop.py`, `omega_part.py` (one check of a printed column), `dval.cpp` (one printed test).

### 6. Statements of Appendix J and of the evidence paragraphs about these programs that are wrong or imprecise

1. **Appendix J, Section "Claim C:runK", paragraph "The programs beside the engine"**: "`verify_closed.py`, which gives every closed node and every recorded leaf to `tb_node_check`". Imprecise. `verify_closed.py` gives the closed nodes only. The recorded leaves are given to `tb_node_check` by step 3 of `reduce_leaves.sh` itself (line 41), and the representatives of the record by `close_accept_parts.py` (line 152). Read from the three files of `solvers/lists/runK_addon.zip` and `solvers/solvers-code-v7.zip`.
2. **The same paragraph and check (A2) of Appendix C** say nothing about the characters that the node check accepts. What should be added: the program does not test the characters of a line and reads ten characters outside the alphabet as the blocks 0 to 9 (Section 3.1); for (A2) and (A3) this is harmless because the lines are written by the engine, whose encoding cannot produce these characters, and because the callers compare the number of lines.
3. **Appendix J, Section "Claim C:arith", paragraph "Programs"**: "`decimals_check.py`, which recomputes every decimal of the page". Imprecise: it recomputes every decimal that follows a fraction and the sign "=" or "<" (Section 3.14); a decimal that stands alone is not read.
4. **Appendix J, Section "Claim C:recK", paragraph "Machines and time"**: "the times of `kftest` and `komega_list` are not stated". Still true of the documents; measured in this audit: `kftest` on the record 4 s, `komega_list` on the record 44 s with 2 threads, `record_bound_F.py` with `komega_list` 95 s.
5. **The order of this audit** calls `frk.cpp` "the test for kind F". It is the test for the kind "frame" of a feasibility study; the test for kind F is `kftest.cpp` (Appendix J has this right).
6. Checked and found right: the sha256 and the byte counts that Appendix J states for `tb_node_check.cpp`, `ketest.cpp`, `kftest.cpp`, `komega_list.cpp`, `record_bound_F.py`, `record_bound.py`, `classnode_forced.cpp`, `dnode_forced.cpp`, `enode_forced.cpp`, `lemma0.cpp`, `pairs_trichotomy.cpp`, `pairs_trichotomy_d.cpp`, `theoremR_check.py`, `theoremR_check_d.py`, `typeB_orbits.py`, `typeB_maps.py`, `l7nums.py`, `l7rung3.py`, `decimals_check.py`, `paper_numbers.py`, `n1_nodes.py`, `s0_examples.py`, `same_bytes.py`, `chk6_records.py`; "800 random nodes" for `theoremR_check.py` (its log) and "800 nodes, no failure" for the control of `theoremR_check_d.py`; the counts of the kinds and of (J1) to (J5) in the two record logs, which were reproduced byte for byte.

### 7. What was not examined

- Everything of part A: `structure_check.py` (also its step 6, which Appendix J names as the producer of hypothesis (R2) at level 6 beside `theoremR_check_d.py`; it imports numpy), `typeB_universal.py`, `twisted_nodes.py`, `twisted_check.py`, `tree_check*.py`, `tree_check_fast.cpp`, `tree_check_p.cpp`, `pb_check.py`, `pbb.cpp`, `rule_p.py`, `rule_p_test.py`, `w2_level6.py`, `l6b_close.py`, `dnodes_*.py`, `enodes_*.py`, `f_pipe.py`, `close_root.py`.
- `ketest` on all lines of the two records: 1,303 lines of run K were run again; for the others the published verdict file was used (its sha256 is the one of the README of the record check).
- The files of the closed nodes of the jobs (they are not in the folder): the statement that they contain only characters of the engine's encoding is read from the source of the engine.
- The binaries of the runs. The programs were compiled here with g++ 13.3.0; the compilers and flags of the job machines for `tb_node_check` are those of the solvers agent's `Makefile`, which was not read.
- The scripts of the solvers agent, except the lines that call `tb_node_check`; `d5orbits_stream.cpp` except its line 207.
- The programs of `code.zip`; `record_bound_R.v1.py`, `record_bound_R.v2.py`, `frame_summary.py`, the scripts of `runG-record-check.zip`, `runH-record-check.zip`, `runI-record-check.zip`, `outlook.zip`, `split-code-logs.zip` (no claim relies on them; the first group was screened by a search of text only).
- Other platforms: a platform with 32-bit `long` or with numpy older than the explicit `dtype` arguments was not tried; the arguments above do not need 64-bit `long` except where said (3.1, 3.12), and there the measured values fit into 32 bits too.

### 8. Files of this audit

Directory `/home/factory-user/work/hats/audit/B/`. Times in the logs are from `date -u`.

| file | sha256 | content |
|---|---|---|
| `measure_records.py` | e773c8fc3567e0bc90737033cdea7fc7482bcefab8981a6a8815ceaa1e5c7216 | ranges of the integers of a record file |
| `measure_records.log` | 8d7e4d5b9510b5c45e4e9cdebf19b8bec1462e4d4f98e5e1e2b889e34e858831 | its output on the two records (Section 2) |
| `repro_records.log` | 92cd5260a323f6aff90f3d271cbbe3c49071562a83e14b91656011a3193ca9c0 | `kftest`, `record_bound_F.py`, `cmp_kinds.py`, `komega_list` on the record of run K; `record_bound.py` on the record of run J; `kftest --selftest` |
| `repro_rbF_K.log` | c898590e9d29c76a9350a16d580b18ada5211d6ae3ca64dbefba1f1d88ea7a8d | output of `record_bound_F.py`, equal to the published `rbF.log` |
| `repro_record_bound_J.log` | 1142d858ef4ab126534a7cd3fa6ea429a39c43bcf1bccd9443d08acad07989f8 | output of `record_bound.py`, equal to the published `record_bound.log` |
| `repro_kftest_K.log`, `repro_kftest_selftest.log` | d1a7110efbd447d4e4692b1427445aa7f6e875d3d8533e471db51d73c11d7339, c6f9e0ac66201eb34fdc7f991d23583e897652eb5d406162c101fc1a08416004 | outputs of `kftest`, equal to the published logs |
| `repro_lists.log` | 08df0ca67a7bef2e90c79e81d0d2c97c5d47e8020924c6529383247f4d168881 | ranges of the node files; `lemma0`, the three forced tests, the two trichotomy programs, `theoremR_check_d.py` at levels 6 and 7 |
| `r2_own.py` | 394192a6e079468fa79c1066c415b6e83d0bedbac5d1ca38a6352444ca043767 | hypothesis (R2) at the 64 reference nodes without numpy |
| `komega_own.py` | 52461dcd757e3cd0e5c07ca8a566de8aadd1a28f94f00f18a17d14526db76aa8 | $\Phi_5$ and $\omega_5$ from the definition for a sample of record lines |
| `mk_komega_crafted.py`, `crafted_komega/` | f41daf9732e87ac910d63626df1432646b4f69bf64d966786df0e20e1df439eb | partitions with many blocks and crafted lines for `komega_list` (inputs: `komega_k12.in` 45d30f9f7629a0c2..., `komega_k16.in` c1b8a34f2fd456c6..., `komega_k18.in` e390560e49d0ff9c..., `komega_k20.in` 7a717bd7b7dd2c54..., `komega_k1.in` 50530fb869f23650..., `komega_crafted.in` 89f25b0d3f349de8... (the last crafted case)) |
| `tests_values.log` | a1a949b42fcdde907e1cb866cdf7551076b7f9442b8346efec468c5f161c42c4 | outputs of the three scripts above |
| `mk_tb_crafted.py`, `tb_crafted.txt`, `tb_crafted.desc`, `tb_crafted.log` | dd64afb4e9ebe56a2350992c3f4d08d742d6430303bb9e0171ce82b7ca0f9033, a6a93a41584a662a94abf73331c825a5b8751e2920cf8bf665005dad30243f7e, 773e5b3112127a2b27f067b9906558e21feb04042d5b5ededdf1fbf2cf984096, 148910550677e760adeb6e10c71c68c7175859e9d6ad82621df2d092e2fbacd1 | crafted node lines for `tb_node_check` and the outcome |
| `mk_ketest_crafted.py`, `ketest_crafted.txt`, `ketest_crafted.desc` | b972f3ff085394a1d8704d07da3bbb4fd80e4f653f01153e315c134033bb3553, 5aa7dc3beb970c1b98b9b5aaf32c5b110d513d53208a26d16c183cdffab88e26, b4c0c0460d0698d8cc3448e825d97267e2613e2f2bede1a651e67fd3b47d5221 | crafted lines for `ketest` and `kftest` |
| `decimals_crafted.txt` | 9f200a9fd3637ccd7ac8b09dd0fa5fce0edc90d7e1dd028ee4fa84e30e555788 | crafted text for `decimals_check.py` |
| `tests_kinds.log` | fb5f7124be4beef172d0c51c7c4f0b89cf014439dd9698a65aed369d7abbb277 | `ketest` and `kftest` on crafted lines, `ketest` on the sample and on two published lists, the arithmetic scripts, `decimals_check.py`, `frk` on 21 lines |
| `mk_rbF_crafted.py`, `crafted_rbF/` | 245d6ddb968540253590456940db6392f2b70af05e389d5e9b83d22c26382b0f | crafted records (inputs: `rbF_0_sample.txt` ac093ed7ff6c813c..., `rbF_1_S5_plus_1_on_one_line.txt` 3238c96b43fbf180..., `rbF_2_all_lines_scaled_by_2^200.txt` 4695e02932570a1b..., `rbF_3_Wt_minus_2^64_on_one_line.txt` 7bf6e3f0fa552134..., `rbF_4_S5_plus_2^32_on_one_line.txt` 1045082fd32b745f..., `rbF_5_S5_written_as_a_decimal.txt` fdcdbbe2e197c4bf...) |
| `tests_rbF_crafted.log` | 38c78e09e4f4f863d9c511484319741246ec09c156c740a118c8597491f84914 | outcome of `record_bound_F.py` on them |
| `tests_lists_crafted.log` | 8d4d133cc0841004f677f999449b44b6b26e535a131596f10081a157e2a0c20a | crafted node lines for the forced tests; `theoremR_check_d.py` at levels 5 and 8; `lemmaN_check.py`; `typeB_orbits.py`, `typeB_maps.py`; `same_bytes.py`, `chk6_records.py`; `s0_examples.py` |

The full sha256 of the crafted inputs that are abbreviated above are in the output of `sha256sum` on the directory; they can be recomputed from the files.
