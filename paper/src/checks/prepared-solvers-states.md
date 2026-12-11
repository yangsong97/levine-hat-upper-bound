# Prepared before version 4 of the solvers agent's audit; applied in stage 5 (programs upd_main77.py and upd_main78.py): the runs of record of d4search of 11 November (Claims C1 and C3)

Note of stage 5: the sha256 values of the table below for the states 1 and 4 are those of the content without the final newline that the writing tool adds; the values of the audit (916212bb...c576 and e5bffd86...d423) are those of the files with it. The paper cites the values of the audit.

Occasion: message of the orchestrator of 19 November 2026 (after 02:29 UTC): by a finding of the solvers agent on its own audit, the runs of record of `d4search` for Claim C1 were made by earlier states of the source, not by the published file; the sentence "No log, no command line, no record of the options" of version 2 of its audit is wrong; the 4760 list was made from a leaf file written by state 5. The record will be Section 16 of version 4 of `solvers/integer-ranges.md`. **Apply only when version 4 is in the folder, and compare every sentence below with it first.**

## Looked up by the author of the paper in the copy of the transcript (program `checks/d4search_states_transcript.py`, output `checks/d4search_states_transcript.out`)

Copy: the session transcript of the solvers agent (`sessions/[identifier of the session].jsonl`), 33,547,617 bytes, sha256 49bc8486de615958b4b7399f5fc9cb49912b27aaa8fbebea059424fecc8d3c61 (the copy ends on 18 November). Times are those of the records, UTC, 11 November 2026.

| state | written | sha256 | bytes | what the transcript shows |
|---|---|---|---|---|
| 1 | 22:50:14 | 1da01700...cf50 | 11,743 | did not compile ("reference to 'fpos' is ambiguous") |
| 2 | 22:50:25 | 3a12eabb...6237 | 11,747 | 22:50:25 floors 4819, 4803 (13, 14 roots, 0 leaves above the floor); 22:50:36 floor 4787: "roots 91, nodes 193533664, exactly scored leaves 4502998, leaves above floor 236"; 22:51:26 `nopairfree`: 93 roots, 236 leaves above the floor; `nopairfree nokernel`: "floor 4787/1, 93 roots, pairfree=0 kernel=0", "roots 93, nodes 1022035878, exactly scored leaves 20959072, leaves above floor 832, time 69.0 s"; orbit program "total: 11 orbits, 250880 labelled partitions (from 832 input leaves)" (output at 22:52:52) |
| 3 | 22:54:33 | ec3ca79d...3ce6 | 12,000 | 22:54:33 floors 4787, 4780; 22:55:49 floors 4820, 4804, 4788 with `nopairfree nokernel`: roots 13, 14, 93; "exactly scored leaves" 6728, 530680, 16671664; "leaves above floor 0" each |
| 4 | 23:06:13 | bfe6e5ee...2c28 | 16,260 | floors 4787, 4780: SAME_LEAVES |
| 5 | 23:12:38 | 5a558b84...7878 | 20,124 | first state with the rule R2' ("rank2=1"): floor 4787 "roots 539, nodes 18006610 ..., exactly scored leaves 337782, leaves above floor 388", orbits "11 orbits, 250880 labelled partitions (from 388 input leaves)", SAME_ORBITS_4787; 23:13:30 floor 4760: "roots 2271, nodes 2093904403 (pruned by direct 1378465392, by LPB 17065622), exactly scored leaves 16256595, leaves above floor 15573, time 611.7 s" (output at 23:23:42) |
| 6 | 23:24:40 | 2ea3c844...5df2 | 23,189 | tests of the option `coupled=` at the floor 4770 |
| 7 | 23:31:15 | 19ccd8e4...9df7 | 23,448 | the state of the build at 4750 (as in version 3 of the audit) |
| 8 | 23:41:06 | 6337561d...656f | 23,603 | the published file |

Two remarks of the author of the paper, to be said as "ours":
- The 20,959,072 complete partitions that state 2 scored at the floor 4787 with the rules R1 and R4 off is the number of leaves of Verifier 2's own search at the parameter 73, which is the same floor (`run_L73_own.log`: "leaves (complete partitions not discarded) 20959072"). State 2 had the frame bound and no other bound.
- The three counts of state 3 at the floors 4820, 4804 and 4788 (6,728; 530,680; 16,671,664) are the leaf counts of `d4bb`, of Verifier 2's program and of the structure agent's program at the parameters 40, 56 and 72.

## Places to change (present working copy)

1. Appendix J, Claim C1, paragraph "Second program" (`checks/aJ-tpl-1.tex`): "One and the same source file ... in all nine packages" stays, with the addition that this file is the last of eight states and did not make the runs of record; the sentence with the quotation "No log, no command line, no record of the options" is replaced by the finding and by what the transcript shows (table above).
2. Appendix B, Section B.3, item "The second program": "The runs of 11 November 2026 behind the statement of the solvers agent have no stored log ([GAP 2] below)" and the sentences on the rerun "with the published source".
3. Appendix B, [GAP 2]: "the folder of the project holds no log, no command line and no record of the options (statement of its author)". New state of the mark: no log FILE is stored; the commands and outputs are in the transcript; the states of the source that made the runs are in no package (unless version 4 publishes them); the rerun was made with the published state 8.
4. Section 7, Claim C1: "and no log and no command line".
5. Section 7, Claim C3, and Appendix J, Claim C3: the list at the floor 4760 of the second builder came from a leaf file written by state 5.
6. Errata source: the entry on "without reductions" (the sentence "have no stored log, no command line and no record of the options"); a new entry for the sentence of version 2 of the audit.
7. `checks/mk_report_b.py`, state of [GAP] B 2.
8. Table of files of Appendix J C1: the transcript copy cannot be a row computed by `gen_aJ.py` (it is outside `docs/`); name it in the text with size and sha256.

To confirm against version 4 before applying: which runs its Section 16 assigns to which state; whether the states 2, 3 and 5 are published as files; the wording of its correction of the sentence of Section 7.1.
