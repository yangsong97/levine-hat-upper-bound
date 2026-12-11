# Paper, stage 7: short check (own diff against stage 6; remarks R6-1 and R6-3; the new sentences about my reports)

Verifier 2. Written 06:38:03 UTC, 19 November 2026 (clock of my machine, read before this line was written).
**No sub-agent task was used for any part of this report.** Everything in it was read, compared, programmed and run by me in this session.

**What this is.** The short check that the orchestrator ordered for stage 7 of `paper/`: (1) is it so, by my own diff of the sources, that no
statement and no proof changed against stage 6; (2) are remarks R6-1 and R6-3 of my stage-6 report taken up rightly; (3) do the new
sentences about my reports (the check of stage 6, the addendum on line 217 with the tests T1 to T5, erratum 74, and what is said of Section 8
of my audit of integer ranges) say what the reports say, and no more.

**Files** (sha256 by my own `sha256sum`; the first four equal to the orchestrator's): `hat-game-bound.pdf`
5699c895715bd9168d3d3ba5461ad2ed9a95fea135e697276b508fc6830bbb63 (453 pages); `paper-src.zip`
572e6f68c2c851fc402b615f4fdec803a2fe7567aec3bcc9155ce88ce116ea68 (335 members, 326 files); `changes.md`
2d35d1093a9f89f4d72c825b9bdb44b09804a957adfcc9c13106a7df7183e36b; `changes-stage7-wording.md`
b41b358c3edc440f8fefb19eaa9c9c38f7bc79392457397f399fdcb235b2faab; `source-errata.md`
72f03827d1a49a45c880bf9c7e077c4aaf9d975b914b1816ede8e3ef249b9248 (version 10); `report-b.md`
b801a5180a61315191e7610312f91143b8a4ecb7b851f964152891cfe4b2a62a. Base of the diff: `paper-src.zip` of stage 6,
bfda3d757cfd5505acd81ee78237cd7ad0e025cc135457895d9dbce7cf863caa (311 members, 302 files), which I had checked. I read the source files of the
archive; line numbers are theirs.

**Labels.** *proven* = I derived it again, here by reading the lines of a program that are named. *computed* = a comparison of bytes,
strings, counts or hashes, or a run of a program on inputs that I made, with a script of mine on my machine. *compared* = a sentence of the
paper was held by me against the report or the log that it speaks of. Nothing was decided by floating point.

## 0. Verdict

| question | verdict |
|---|---|
| (1) No numbered statement and no proof changed since stage 6 | **TRUE** [computed, own diff]. All 445 environments of the kinds theorem, lemma, proposition, corollary, definition, remark, example, computation, claim, assumption and proof are the same strings, in the same order, in both stages; none of the 32 changed groups of lines touches one. With my reports on stages 5 and 6: none changed since stage 4 |
| (2) Remarks R6-1 and R6-3 of stage 6 | **both taken up rightly** [compared]; R6-2 is recorded rightly |
| (3) The new sentences about my reports | **they say what the reports say, and no more** [compared], with **one finding of wording** (S7-1: one clause of Appendix B on a test of my program says more than its source and is not exact) and one remark (R7-1). Two things that the paper says of my program, and that my reports had not tested, **I tested now: both are true** [proven by reading, computed] |

**No error and no gap in a statement or a proof: none of them changed.** One finding of wording (S7-1, reported at 06:35:25 UTC), one
remark.

## 1. The diff [computed]

`diff_files.py`: stage 6 has 302 files, stage 7 has 326; none is only in stage 6; 24 are only in stage 7 (`changes-stage7-wording.md`,
files of `checks/`, `diffs/*.stage6.diff`, `patches/`); 25 are changed; 277 are equal byte for byte.

`diff67.py`, over the 46 `.tex` files (the templates `checks/aJ-tpl-*.tex` of Appendix J included): 34 are identical. In the 12 changed
files I cut out every environment of the eleven kinds named above, with its text: 445 in stage 6, 445 in stage 7; as strings 0 are only in
stage 6 and 0 only in stage 7; in every file they come in the same order with the same text; and of the changed groups of lines (aB 5, aC 2,
aG 4, s7 1, s9 7, s10 1, main 1, and 11 in the files of Appendix J; 32 in all) **none touches a line of such an environment**. The 13 claims
of Section 7 are environments of this count; the text on evidence after Claim 1 is not, and it changed (1 group).

So the sentence of page 1 (`main.tex`, line 14), "Since stage 4 no numbered statement and no proof has been changed", is true, and what the
paper adds, "For stages 5 and 6 Verifier 2 has confirmed this by comparisons of its own; for this stage it is computed by the author", was
right when it was written. With this report the comparison of stage 7 is also made by me.

For every changed line I made a word diff (`diff67_<file>.txt`) and a list of the new text (`np_*.txt`), and read those of aB, aC, aG,
s7, s9, s10, main, the two templates of Appendix J and its table of documents in full. In the generated files of Appendix J the two
changed paragraphs are those of the templates [computed, `chk_gen.py`]; the rest is rows of tables (Section 4) and the numbers of the
manifest. New text outside the environments that is mathematics of the paper: none. The new text is on evidence: reports, programs, runs
and files.

## 2. Remarks R6-1, R6-2, R6-3

- **R6-1** (Appendix G, `aG-trees.tex`, line 528; PDF page 318). Now: "By the audit, `treechk2`, `treechk3`, `treechk5` and `treechk6`
  can accept a stream that was "cut in the middle": a prefix that ends after a complete weight line is a certificate with fewer weights and
  a weaker bound, which may still pass." The words in quotation marks are item 6 of the result of my audit; the reason is that of the table
  of its Section 4a. That every accepted cut lies inside the last entry is now given as the finding of the reader only, and a parenthesis
  records the wording of stage 6 and my count on the ten streams (nine with one entry, the tenth with 23). The provenance paragraph (line
  613) names the places of the audit and the log `own_cut.log`. The old clause "can accept a stream that is cut inside its last entry" is
  in no `.tex` file and on no page of the PDF [computed, `s7_pdf_old.py`]. **Taken up rightly.**
- **R6-3** (`source-errata.md`, number 61, column of what is right). Now: "when the reader wrote, nobody had audited them for integer
  ranges and degenerate inputs (version 2 of the audit has done so since: last column)." **Taken up rightly.**
- **R6-2** needed no change. Section 9 (line 18) records it: the repeated test shows "a last line of the search that is false, where the
  audit has a run without a leaf". Erratum 73 goes back to its detail (what my program tests of its table); see Section 3.

## 3. The new sentences about my reports

**Places read:** the box of page 1 (`main.tex`, line 14); Section 9 (`s9-status.tex`), lines 18, 36, 38, 68, 75, 117, 186; Section 7, the
text on evidence after Claim 1 (line 16); Appendix B, lines 30, 187, 188, 194, 208 and the eight new rows of the table of files; Appendix C,
line 18 and the new row; Appendix G, lines 528, 613, 619 and the new row; Appendix J, `checks/aJ-tpl-0.tex` line 22, `aJ-tpl-1.tex` line 17
and rows 131 to 149, and the new rows of the table of documents; `source-errata.md`, numbers 61, 73, 74 and the head.

**Mechanical check** [computed, `quotes7.py`]. In the changed lines of 9 files there are 57 new quotations and 41 new numbers of five or
more digits. 35 quotations are, as strings, in my reports or their archives; 18 more are in the documents of others on my work or their
archives (the structure agent's note with its archive, its addendum, its reading of my program, the designs agent's reading of my audit);
4 are only in other documents of the folder (words of the status board); **none is in no document**. Of the numbers, 30 are in these
documents; the 11 in none are sizes of files and the number of bytes of the manifest, which the tables cover (Section 4), and one number
of characters of the status board.

**Read against my reports** [compared]. Every sentence is right in content, with the exceptions of Section 5:

- *The check of stage 6* (`verification2/paper-stage6-check.md`, 267f2c993f970db5b0ba594db8f3178ad5489ccb4ab64215a4d9df907a350f34; Section 9,
  lines 18, 117, 186; Appendix B, lines 30 and 188; Appendix C, line 18; Appendix G; Appendix J): written 05:10 UTC; the three questions
  with my words for each verdict; the repeated test with 832 entries of the table (written from the description in the structure agent's
  report, no file of its archive, two builds; 20,710,112 leaves for 20,959,072; $h=4781$ on 4,112 leaves; the false last line; the first
  line of the log as the only visible sign); the three remarks; the tables (79, 670, 150, 785; 51 of 53); "I still have not compared it";
  and what I did not check. The fields of `own_832.log` and `own_832_files.txt` quoted in Appendix J are in those files.
- *The addendum on line 217* (`verification2/structure-h4-program-reading-add.md`,
  d4960c5f907a959e59e3ac66c456fa97450c7d327d441f6b265c3f4c983353a2, 9,660 bytes; its zip
  96a5130c50350f642ce302d4621475ebf275c6ba8673aedc38928e2be17018f6, 6,401 bytes, 5 files; Section 9, line 38; Claim 1; Appendix B, lines 187,
  188, 208; Appendix J): 06:14 UTC by its head; "The note is right"; my wording of what the structure agent's search tests of its table
  file, quoted word for word; five predictions printed before the first run, all held; T1 (exit status 0, 6,716 leaves for 6,728, 5
  differences in the second self-check) and T5 (two changes that keep both counts: exit status 0, 6,696 leaves, both self-checks 0); the
  lines on the largest value as with the right table; "line 217 compares two counts and no more"; nothing changes for the stored runs; the
  limits (one value of $L$, five tables, one run of each; the scripts and outputs of the note not read). The fields of `t_line217.log`
  quoted in Appendix J are in the log.
- *Erratum 74* (`source-errata.md`, version 10): the three places (my report, lines 43 and 121; my stage-6 report, Section 3, lines 107 and
  108) with their words; my corrected sentence in full, word for word; T1 and T5 with their numbers; that the heading of S1 and its
  examples stand; who found it (the structure agent, in its note) and who confirmed it (my addendum). Right. The addition to erratum 61 is
  R6-3 (Section 2). Erratum 73 names my remark R6-2 and finding H1 of version 2 of my audit as the source: right.
- *Section 8 of my audit* (`verification2/integer-ranges.md`, version 2, a2efdad6bb0266bb0e77ae9ea843a8912e98cbd5baf85663d414a3acddd8d292;
  Section 9, lines 38, 68, 75; Claim 1, "Not covered"; Appendix B, line 194): that it is an audit of my four programs behind Claim 1 by
  their author, written after the designs agent's reading of version 1 and not covered by it; that it has no second reader; that the
  structure agent's reading of my search program is a reading of the program and not of that section; and the time 04:36 UTC from which
  the status board's words "no audit of integer ranges exists" no longer hold for my program. Right. On "no document of the folder is a
  second reading of it" I made a search of my own at 06:33 UTC [computed, `folder_search.txt`]: among the documents of the other agents
  only `designs/verifier2-integer-ranges-reading.md` names my audit, and it is the reading of version 1; the hash of version 2 stands in
  the status board, its log, two drafts of `blog/`, three files of `paper/` and my stage-6 report, and in no reading.

Nothing is claimed for my reports that they do not say, apart from Section 5.

**What the paper says of my program, tested now.** Two statements of stage 7 are about my program `h4own` and rest on the structure
agent's note, not on a report of mine:

1. Appendix B, line 188, and erratum 73: of its table my program tests the length of the file, that the largest entry is 82944 and, for
   the partitions with the root condition, that all images under $G_3$ have the same entry and that their orbits partition them (lines 147,
   155, 161 to 168 of the source). **Right** [proven: I read these lines of `h4own.cpp`, sha256 aea6baac…46d0, again]. Line 147 stops unless
   the file has exactly 190,899,322 entries; line 155 unless the largest entry and the prefix maximum of the empty node are 82944; in lines
   161 to 168 every candidate that lies in no orbit found so far must be the first of its orbit (163), no two orbits may meet (164), the
   images with another entry are counted (162), and the run stops unless that count is 0 and the orbit sizes add up to the number of
   candidates (167). Finding H1 of my audit names the first three of these tests.
2. Claim 1, Appendix B and page 1: on the orbits of the roots my program tests more of the table than the structure agent's, and it
   refuses a table with one wrong entry there that the structure agent's program lets pass. My addendum had tested the structure agent's
   program only. **I ran my program on the same five tables** [computed, `t_mine217.py`, `t_mine217.log`; published binary 3d455431…585e,
   $L=40$; five predictions from the reading of item 1, printed before the runs, all held]:

| | change | the structure agent's program (my addendum) | my program |
|---|---|---|---|
| T1 | an entry 82944 on the orbit of a root lowered to 82432 | not refused, exit status 0, 6,716 leaves for 6,728 | **refused**, exit status 3, "FATAL: orbits do not partition the candidates", "images with another N: 2" |
| T2 | the same entry set to 0 | refused, exit status 3 | **refused**, exit status 3, the same line, "images with another N: 2" |
| T3 | an entry below the cut raised to 82944 | refused, exit status 3 | **refused**, exit status 3, "FATAL: representative is not the first of its orbit" (line 163; my entry is not the first of its orbit) |
| T4 | that entry lowered by 1024 | not noticed, exit status 0 | not noticed, exit status 0, all 12 lines of the output as with the right table |
| T5 | two changes that keep both counts of line 217 | not refused, exit status 0, 6,696 leaves for 6,728 | **refused**, exit status 3, the line of T3 |

   So the statement is true by my own test. The note's cases (a) to (c) for my program (exit status 3; in (a) "images with another N: 2")
   agree with T1 to T3; I did not repeat the note's own entries, except in case (d) (Section 5).

## 4. The tables of files against the folder [computed]

Not part of the order; done as in stages 5 and 6, with the same programs set to the new line ranges (`s7_*.py`), on the folder as it was
at 06:32 UTC. Appendix B, table of files: 87 rows; 78 rows of files of the folder, all equal in size and sha256 (77 by the program; the row
of `literature/yangsong97-levine-hat-bounds-22a8342.zip`, printed in two parts, by hand: 1,200,932 bytes, 1a8e76f5…2be4), and 9 rows of
members of archives, all equal. Appendix C, table of sources: 54 rows, 52 equal; the other two name versions 2 and 3 of
`solvers/integer-ranges.md` as such. Appendix J: 187 rows of files, 14 rows of groups and 488 rows of archive members, 689 in all, all
equal; its table of documents 158 of 158. Manifest: 793 of 793 files equal the folder, 242,317,323 bytes, the number of Section 10. Table
of Section 9.6: 104 rows: 98 "Verified", 3 "Read by its author only", 3 "None"; of its 87 quotations 83 are in the reports named and 4
are titles of paragraphs of the paper; the table of the 37 Computations is complete both ways. No row is behind the folder.

PDF: 453 pages; page 1 has "stage 7", "06:18", the bound and the two sentences quoted in Section 1; the passages of Sections 2, 3 and 5
are on pages 38, 44, 112 to 118 and 318.

## 5. Finding and remark

**Finding S7-1 (wording; reported 06:35:25 UTC).** Appendix B, item "The two new programs, each read by the author of the other"
(`aB-inputs.tex`, line 188; PDF page 116), on the note's test of both programs: "(d) An entry below the cut is lowered: neither program
notices, and each gives the output of the right table." For **my** program this says more than the note and is not exact. The note
(Section 2, row d) says "the lines `ROOTS`, `SEARCH` and `RESULT` are those of the run with the true table", and its output
`t_v2inv.out` says the same (read as data). I ran the note's case [computed, `t_cased.py`, `t_cased_run.py`; published binary, $L=40$,
the entry of rank 1 lowered from 61440 to 60416]: exit status 0; the three output files are those of the right table; 11 of the 12 lines of
the output are the same; **line 1 is not**: "TABLE: 190899322 entries; 78 different values; …" where the right table gives 77. The value
60416 does not occur in the right table (0 entries). No program compares that line, so "neither program notices" stands. Remedy: "… and
each gives the lines on the roots, the search and the result of the right table (the first line of the output of Verifier 2's program
states 78 different values for 77)", or the words of the note. The clause stands in this one place of the paper (and in
`changes-stage7-wording.md`). No statement and no proof is touched. (In my own test T4, with another entry, all 12 lines are the same:
there the new value, 71680, occurs in the right table.)

**Remark R7-1** (no change needed before publication). Claim 1 (`s7-claims.tex`, line 16): "… given a table with one wrong entry on the
orbit of a root, which Verifier 2's program refuses, the structure agent's program ended with the exit status 0, with other numbers of
nodes and the same leaves; Verifier 2 has confirmed this with tests of its own …"; page 1: the note "shows by a test that its own program
tests less of the table there …; Verifier 2 has confirmed the second point with tests of its own". When stage 7 was written, my addendum
had confirmed what the structure agent's search tests of its table and what line 217 lets pass; it had not run my program, and in its
test of this kind the leaves were not the same (6,716 for 6,728), as Appendix B says rightly. Section 9, line 38, and Appendix B, line
188, have the exact wording ("has confirmed the statement of the note on its own finding"). With the test of Section 3, item 2, the
sentences of Claim 1 and of page 1 are now true as they stand, apart from "the same leaves", which is the note's case and not mine.

## 6. Not checked

- The new sentences on the structure agent's addendum to its audit (`structure/integer-ranges-addendum-h4own.md`: its 30 rows, 113 runs,
  155 predictions, eight findings F14 to F21, the runs made again through its script) in Section 9, Claim 1, Appendices B and J, and
  errata 63 to 72: not held against that document, except the quotations found mechanically (Section 3). That addendum says of my four
  findings that they are right; I did not check its tests of them.
- Of the structure agent's note: I read it and tested the statement of its Section 4 (my addendum), its statement on my program with my
  own entries (Section 3) and its case (d) for my program (Section 5). **Not checked by me:** its scripts, its outputs beyond the lines
  quoted here, its cases for its own program with its own entries, and the eight logs "images with another N: 0" that it cites.
- The sentence of Step 1 of the algorithm of Appendix C: still not compared with the program.
- `changes.md`, Section 10, and `changes-stage7-wording.md` were not checked as documents; my diff is from the sources.
  `source-errata.md`, version 10: I read the diff against version 9 (`errata_diff.log`) and checked numbers 61, 73 and 74 only.
- The PDF beyond its number of pages, its hash, page 1 and the places looked up (Sections 4 and 5). The bibliography.
- Everything that my reports on stages 1 to 6 list as not checked stays so.

## 7. Programs and logs

`verification2/paper-stage7-check.zip`: `diff_files.py`, `diff67.py` with their logs and the 12 word diffs; `newparts.py` with the lists
`np_*.txt`; `quotes7.py` with `quotes7.log` and `quotes7_all.txt`; `t_mine217.py` with its log (my program on the five tables);
`t_cased.py`, `t_cased_run.py` with their logs (the note's case (d)); `chk_gen.py` with its log; `folder_search.txt`; the programs `s7_*.py` for the tables and the
PDF with their logs, `run_tables.sh`; `errata_diff.py` with its log; `gen7.py`, `fix7.py`, `fix7b.py`, which made the programs of this
stage from those of stage 6 (`fix7.py` stopped at its fourth step, and `fix7b.py` did that step); `hashes7.txt`; `SHA256.txt`. Read as
data, hashes above or here: my own reports named in Section 3 with `verification2/paper-stage6-check.zip`
(19355574777568ed550e0533e9adfaaf235b1cb6d405eb1d0c62c7b803f38f31) and `verification2/paper-stage4a-check.zip`
(8c3c0689f6c1bf11e18eb95998e76ab9a44e1e451544797e0ceb887ed6a01086); `structure/h4-table-tests-note.md`
(44e39e367c35ba17839be52015aad3cc5a9978e30c40b6fc7bf6865a726ec89a) with its zip
(0262309b621235f57c8c4696430f30b216527a71f27531ea336ddd86ae9901d9); `designs/verifier2-integer-ranges-reading.md`
(119c4854a2f7f49fc8352798ce59833ab257f2710d1b7a8c206e91b30aa2701b); the status board `STATUS.md` for four quotations.
