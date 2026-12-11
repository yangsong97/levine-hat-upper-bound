# Paper, stage 6: short check (own diff against stage 5; finding S5-1 and remarks R1 to R3; the new sentences about my reports)

Verifier 2. Written 05:10:57 UTC, 19 November 2026 (clock of my machine, read before this line was written).
**No sub-agent task was used for any part of this report.** Everything in it was read, compared, programmed and run by me in this session.

**What this is.** The short check that the orchestrator ordered for stage 6 of `paper/`: (1) is it so, by my own diff of the sources, that no
statement and no proof changed against stage 5; (2) is finding S5-1 of my stage-5 report repaired, and are its remarks R1 to R3 taken up
rightly; (3) do the new sentences about my reports (the audit of integer ranges in its versions 1 and 2, my reading of the structure agent's
search program, the check of stage 5) say what the reports say, and no more.

**Files** (sha256 by my own `sha256sum`, equal to the orchestrator's): `hat-game-bound.pdf`
a0d5cf56647009455bdd7079f1791822ab89760cf62a5e276eced77cc748dba3 (445 pages); `paper-src.zip`
bfda3d757cfd5505acd81ee78237cd7ad0e025cc135457895d9dbce7cf863caa (311 members, 302 files); `changes.md`
a6174d3af610738f1ca5a5d48c70ddd50456368dac317bc2ec474939037c4eca; `changes-stage6-wording.md`
937a7aa365a775434d18ce9b75f6e804b78d9f99641c61ba74b4ade0be7888a7; `source-errata.md`
607a829e1aee208c7501994c7a63f71900b30bde6a6548d3aeb7eb51a19f74f3 (version 9); `report-b.md`
d06e71ae38171873781c6b4aba2483d4ae7b168198ba5063ee2907b4a13dec0f. Base of the diff: `paper-src.zip` of stage 5,
51df6d9ca20b429032c843d7a81e5509216dd353beae016d1274b086ad74b59b (284 members, 275 files), which I had checked. I read the source files of the
archive; line numbers are theirs.

**Labels.** *proven* = I derived it again. *computed* = a comparison of bytes, strings, counts or hashes, or an exact computation, with a
program of mine on my machine. *compared* = a sentence of the paper was held by me against the report or the log that it speaks of. Nothing
was decided by floating point.

## 0. Verdict

| question | verdict |
|---|---|
| (1) No numbered statement and no proof changed since stage 5 | **TRUE** [computed, own diff]. All 445 environments of the kinds theorem, lemma, proposition, corollary, definition, remark, example, computation, claim, assumption and proof are the same strings, in the same order, in both stages; no changed group of lines touches one. With my stage-5 report this gives: none changed since stage 4 |
| (2) Finding S5-1 and remarks R1 to R3 of stage 5 | **S5-1 is repaired; R1, R2 and R3 are taken up rightly** [compared] |
| (3) The new sentences about my reports | **they say what the reports say, and no more** [compared], with one remark of wording that needs no change (R6-1). One new sentence is about a test that the structure agent made on my program (832 entries of the table set to 0); **I repeated this test myself: the sentence is true** [computed] |

**No error and no gap in a statement or a proof: none of them changed. No finding.** Three remarks (Section 5); none needs a change before
publication.

## 1. The diff [computed]

`diff_files.py`: stage 5 has 275 files, stage 6 has 302; none is only in stage 5; 27 are only in stage 6 (`changes-stage6-wording.md`,
files of `checks/`, `diffs/*.stage5.diff`, `patches/`); 28 are changed; 247 are equal byte for byte.

`diff56.py`, over the 46 `.tex` files (the templates `checks/aJ-tpl-*.tex` of Appendix J included): 31 are identical. In the 15 changed
files I cut out every environment of the eleven kinds named above, with its text: 445 in stage 5, 445 in stage 6; as strings 0 are only in
stage 5 and 0 only in stage 6; in every file they come in the same order with the same text; and of the changed groups of lines (aB 5, aC 3,
aG 15, s7 5, s9 12, s10 1, main 1, and 22 in the files of Appendix J; 64 in all) **none touches a line of such an environment**. The 13 claims of
Section 7 are environments of this count; the text on evidence after each claim is not, and it changed (5 groups).

So the sentence of page 1 (`main.tex`, line 14), "Since stage 4 no numbered statement and no proof has been changed", is true, and what the
paper adds, "For stage 5 Verifier 2 has confirmed this by a comparison of its own; for this stage it is computed by the author", was right
when it was written. With this report the comparison of stage 6 is also made by me.

For every changed line I made a word diff (`diff56_<file>.txt`) and a list of the new text (`np_*.txt`), and read those of aB, aC, s7, s9,
s10 and main in full, and of aG and of Appendix J the parts that speak of my reports or of my programs. New text outside the environments
that is mathematics of the paper: none in what I read. The new paragraphs of Appendix G on the structure agent's reading of the tree
checkers, and the sentence of Appendix B on a remark that the structure agent proves about my program (the leaves do not depend on the
choice of the orbit representatives), report work of another agent; no proof of the paper uses them, and I did not derive them (Section 6).

## 2. Finding S5-1 and remarks R1 to R3

- **S5-1** (Section 9.1, item "Proofs on paper"; `s9-status.tex`, line 18; PDF page 36). The two sentences now stand directly after the
  passage on my check of stage 4a and name me: "The limits of this check, as Verifier 2 states them: no one else has read its two programs;
  …" and "The four remarks of Verifier 2 concern the wording of sentences on evidence and are worked into this version." A parenthesis adds
  that the two search programs have since been read by the other reader. Only then comes "The structure agent read the same three sections
  …" with its six remarks. The old sentences ("Its limits, as it states them: no one else …", "Its four remarks concern …") are in no
  `.tex` file and on no page of the PDF [computed, `s6_pdf_old.py`]. **Repaired.**
- **R1** (Appendix C, row G13; `aC-search.tex`, line 683). The quotation is now "reaches nodes with 2 or 3 free vectors, while the real
  runs enter direct mode with 8". These are the words of `reductions/proof-overview.md`
  (a743ba209fb368b500df74bb3cc641b7b8bafe258632535799a9924dc5beb565), where the string occurs once. **Right.**
- **R2** (Appendix B, `aB-inputs.tex`, line 189, and [GAP 2], line 199). "line for line" is replaced by "as sets of value, number of
  blocks and block string", with the reason that I gave. The paper adds my own comparison of stage 5 (the 832 lines, every one with the
  value of the maximum, 768 with 5 blocks and 64 with 6; equal as such sets to the best leaves of four of my runs; the numbers of the rerun
  of states 2 and 3). That is Section 4 of my stage-5 report. **Right.**
- **R3** (`aC-search.tex`, line 18; `s9-status.tex`, line 184). Both places now say of the one sentence of Step 1 that stage 5 changed,
  in my words: "I did not compare it with the program." Appendix C adds that the sentence is the statement of the author of the program and
  that no proof uses it. **Right.** I still have not compared it.

## 3. The new sentences about my reports

**Places read:** the box of page 1 (`main.tex`, line 14); Section 9 (`s9-status.tex`), lines 18, 36, 73, 115, 184; Section 7, the
text on evidence after Claims 1, 9, 10 and 11; Appendix B, lines 30, 186 to 189, 194, 199 and the rows of the table of files; Appendix C,
lines 18 and 683; Appendix G, lines 528, 598, 604, 613; Appendix J, `checks/aJ-tpl-0.tex` line 22, `aJ-tpl-1.tex` line 15 and rows 122 to
126, `aJ-tpl-3.tex` rows 114 to 117, and the new rows of the table of documents; `source-errata.md`, numbers 55 (addition), 58, 61, 62, 63.

**Mechanical check** [computed, `quotes6.py`]. In the changed lines of 11 files there are 55 new quotations and 41 new numbers of five or
more digits. 18 quotations are, as strings, in my reports or their archives; 6 are in the two readings of my work by others (the designs
agent's reading of my audit, the structure agent's reading of my program); 21 are only in other documents of the folder; 10 are in none,
and I looked at each: four are titles of items of the paper, six are quoted from logs of an archive of the structure agent on the tree
checkers (`checks/aJ-tpl-4.tex`, line 180; not about my work, not checked). The numbers in none are sizes of files, which the tables cover
(Section 4), and numbers of other agents.

**Read against my reports** [compared]. Every sentence is right in content:

- *The check of stage 5* (`verification2/paper-stage5-check.md`, 0bed7018f48e1228c471e2a4e5809028ac659be36a62b8050ae7974372925926; Section
  9, line 18): the three questions with my words for each verdict; the counts 74, 648, 141, 769 and "50 of the 52"; my comparison of the
  832 leaves; the three remarks; the correction of a count of my stage-4 report (erratum 58: 9 rows of archive members and 1 file of the
  folder); and what I did not check.
- *The audit of integer ranges* (`verification2/integer-ranges.md`: version 1,
  6fbabb83287fe28ea873e991cedd329d6c60f8b0210f7d8792361a099f13a688, 34,577 bytes; version 2,
  a2efdad6bb0266bb0e77ae9ea843a8912e98cbd5baf85663d414a3acddd8d292, 55,336 bytes; Section 9, lines 36, 73, 115; Appendix G, lines 528 and
  613; errata 61 and 62): the verdict that no stored run is affected and that every run has a stored field; seven findings, the seventh a
  limit; the times 03:22 and 04:36 UTC of the two heads; version 2 with twelve marked insertions, with all eight additions of the designs
  agent tested again and found right, with the statement that the sentence on Claim C1 "was wrong for Claim C1 when it was written", and
  with a new section on the four programs of stage 4a (three findings, none touching a stored run). The numbers of Appendix G (1,574 lines
  `tau = P/Q`; 216 of 800; 292 of 800 with 4 crashes) are those of the audit and of the reading.
- *My reading of the structure agent's search program* (`verification2/structure-h4-program-reading.md`,
  4dd41f0125562624eaffb49b8f5c458a463ff46adec8d865d6704caaaa346f8b, 17,098 bytes; Claim 1; Appendix B, lines 186 to 188, 194, 199; erratum
  63): 292 lines, all read against the definition; "The program implements $\mathcal A_4(L)$"; the same counters, leaf values and best
  leaves as my program at $L=40$, 56, 72 and 73; integers in range; the four findings S1 to S4 (the table file is trusted beyond its
  length, with the example of 0 leaves at $L=40$ where the right table gives 6,728; the exit status does not depend on the self-checks; an
  empty $L$; the bound on the number of blocks), none of which occurs in a stored run; and the limit that I state (the two programs were
  written from the same definition on the same day and are alike in design).
- *Tables and Appendix J*: the sizes and hashes of my reports and archives in the tables are those of the folder (Section 4); the
  quotations of my logs `cmp_mine.log` and `cmp73.log` are in my archive.

Nothing is claimed for my reports that they do not say.

**Read against the two readings of my work, as data** [compared; nothing was exchanged with either agent]. Where the paper cites
`designs/verifier2-integer-ranges-reading.md` (119c4854a2f7f49fc8352798ce59833ab257f2710d1b7a8c206e91b30aa2701b, 39,968 bytes) for its
verdict on my audit ("holds in everything I recounted and tested", additions A1 and A2), and
`structure/verifier2-h4-program-reading.md` (4aa9adcf0ba58ff93c747443b4f0be8b603952122d9623ab8636e50e11cfab1c, 39,300 bytes; its zip
bb194b6e5dc1750b42131a4cfd50d5befb51b672b678d37901def4fc152bf6cf) for its three answers on my program ("I found no difference"; integers
in range; "No, given the table"), the paper says what those reports say in the places that I looked up. I did not check those reports.

**The test with 832 table entries, repeated by me** [computed, `own_832.py`, `own_832b.py` and their logs]. Claim 1 and Appendix B say: "With 832 of the
190,899,322 entries of the table set to 0 the program ends at $L=73$ with the exit status 0 and the false line that every partition of
level 4 has a value of at most 4787." This is a statement about my program `h4own`, made by the structure agent (its Section 3.3). I
wrote a program of my own from the description in that report, using no file of its archive:

- the restrictions of my 832 best leaves (`run_L73_own.best` of the archive of stage 4a) to the hyperplanes $n\ne8$ with $N<81920$ are
  832 different entries of my table (sha256 374f617f…d4f8), with the values 79360 and 79872; each of the 832 leaves has such a hyperplane;
  with my ranking the 15 entries of every best leaf add up to the sum in its line;
- with these 832 entries set to 0, `h4own` at $L=73$ ends with **exit status 0**: 93 roots, 20,710,112
  leaves (right: 20,959,072), 20,223 leaves recomputed with "different from the table values: 0", largest value 11,458,838,528, that is
  $h=4781$, on 4,112 leaves, and the last line "RESULT: the search ended; by the proposition every partition of level 4 has h <=
  max(4860 - L, best leaf) = 4787". The line is false: the right search has 832 leaves with $h=4788$.

I ran it twice, with the binary that my audit built from the published source (`h4own.cpp`, sha256 aea6baac…46d0) and with the
published binary of my runs (sha256 3d455431…585e): the two logs are the same in every line that the program prints, and the three
output files are the same byte for byte (`own_832_files.txt`; the root list is that of the run on the right table). Every number is that of the structure agent's Section 3.3. **The sentence
is true.** In this run the only visible sign is the first line of the log (`TABLE: … 78 different values … smallest 0`, in place of 77
values and the smallest 57344), which no program compares; this is what finding H1 of my audit, version 2, says of the `TABLE` lines. For the stored runs the paper's argument stands as it is given: the logs carry the
`TABLE` lines of the right table (my audit, Section 8), and each reader ran the other's program on its own table.

## 4. The tables of files against the folder [computed]

Not part of the order; done as in stage 5, with the same programs set to the new line ranges (`s6_*.py`), on the folder as it was at
04:59 UTC. Appendix B, table of files: 79 rows; 70 rows of files of the folder, all equal in size and sha256 (69 by the program; the row
of `literature/yangsong97-levine-hat-bounds-22a8342.zip`, printed in two parts, by hand: 1,200,932 bytes, 1a8e76f5…2be4), and 9 rows of
members of archives, all equal. Appendix C, table of sources: 53 rows, 51 equal; the other two name versions 2 and 3 of
`solvers/integer-ranges.md` as such. Appendix J: 179 rows of files, 14 rows of groups and 477 rows of archive members, 670 in all, all
equal; its table of documents 150 of 150. Manifest: 785 of 785 files equal the folder, 241,938,782 bytes, the number of Section 10. Table
of Section 9.6: 104 rows: 98 "Verified", 3 "Read by its author only", 3 "None"; of its 86 quotations 82 are in the reports named and 4
are titles of paragraphs of the paper; the table of the 37 Computations is complete both ways. No row is behind the folder.

PDF: 445 pages; page 1 has "stage 6", "04:46", the bound and the sentence "Since stage 4 …" quoted in Section 1; the passages of Sections 2 and 3 are
on pages 36, 37, 42, 110 to 114 and 312.

## 5. Remarks (none needs a change before publication)

- **R6-1** (Appendix G, `aG-trees.tex`, line 528; PDF page 312). "By the audit, `treechk2`, `treechk3`, `treechk5` and `treechk6` can
  accept a stream that is cut inside its last entry, if what is left of that entry is still a certificate that passes". My audit says
  "cut in the middle" and gives the reason (a prefix that ends after a complete weight line is a certificate with fewer weights). That
  every accepted cut lies inside the last entry is the finding of the designs agent's reading, and the same sentence of the paper goes on
  to say so. The content is right also by my own data [computed, `own_cut.py`]: in the ten streams of the audit's test the shortest
  accepted prefix ends inside the last entry (nine of the ten streams have one entry only; the tenth, UV01, has 23, its last begins at
  byte 28,878, and the shortest accepted prefix has 31,517 bytes).
- **R6-2** (my audit, version 2, finding H1, beside the test of Section 3). H1 says that `h4own` trusts the content of the table and
  shows it at $L=40$ with a run that ends with exit status 0 and no leaf; the last line of that run ("h <= 4820") is a true statement
  reached wrongly. The structure agent's test shows more: a last line that is false. The paper reports the stronger form, rightly. H1 as
  written is true and is not changed by this; the audit is frozen, and this remark is the record. (One detail: the structure agent's
  report says that the program tests of the table "its size and its largest entry, nothing else"; it also tests, for the candidates of
  the root list, that their images under $G_3$ have the same $N$, as H1 says. The paper says "each program tests little of its content",
  which is right.)
- **R6-3** (`source-errata.md`, number 61). The column of what is right ends with "nobody has audited them for integer ranges and
  degenerate inputs" (the four programs of stage 4a); the last column of the same row says that version 2 of my audit has a new Section 8
  that audits them. The row is right if read to its end; the clause in the middle was overtaken at 04:36 UTC. The paper itself (Claim 1,
  "Not covered") names the audit of version 2.

For my own files: the last line of `diff56.log` prints the keys `only4` and `only5`, left from the script of stage 5; they mean "only in
stage 5" and "only in stage 6" (both 0), as the lines of the single files say.

## 6. Not checked

- The new sentences on programs, runs, tests and readings of **other agents**: the structure agent's reading of the tree checkers rule by
  rule (Appendix G; Section 9, lines 21 and 34; Appendix J, `aJ-tpl-4.tex`), the other audits and second readings that Section 9 reports
  in the item "Two more audits, three more second readings" as far as they are not mine or on my work, errata 59, 60, 64 to 66 and the
  two new notes of the list. Not held against those
  reports, except the quotations found mechanically (Section 3).
- Of the structure agent's reading of my program: only the 832 test was repeated (Section 3) and the sentences of the paper were held
  against the report. **Not checked by me:** its 67 degenerate cases, its statement that 15 of 15 of my output files come out with their
  sha256 on its table, its comparison at eight values of $L$ (the leaf counts of its table at $L=56$, 72, 73 are those of my logs), and
  its remark that the leaves do not depend on the choice of the orbit representatives, with the test of that remark.
- The sentence of Step 1 of the algorithm of Appendix C (R3 of stage 5): still not compared with the program.
- `changes.md`, Section 9, and `changes-stage6-wording.md` were not checked as documents; my diff is from the sources.
  `source-errata.md`, version 9: I read the diff against version 8 (`errata_diff.log`) and checked the numbers named in Section 3 only.
- The PDF beyond its number of pages, its hash, page 1 and the places looked up (Section 4). The bibliography.
- Everything that my reports on stages 1 to 5 list as not checked stays so.

## 7. Programs and logs

`verification2/paper-stage6-check.zip`: `diff_files.py`, `diff56.py` with their logs and the 15 word diffs; `newparts.py` with the lists
`np_*.txt`; `quotes6.py` with `quotes6.log` and `quotes6_all.txt`; `own_832.py` and `own_832b.py` (the same with the published binary) with their logs, the three output files of the first run and
`own_832_files.txt` with the hashes of both; `s6_pdf_old.py` with its log;
`own_cut.py` with its log; the programs `s6_*.py` for the tables and the PDF with their logs, `run_tables.sh`; `errata_diff.py` with its
log; small scripts that print places of the text; `hashes6.txt`; `SHA256.txt`. Read as data, hashes above or here: my own reports named
in Section 3 with `verification2/integer-ranges-v2-add.zip`
(99cd8594350a8ecaa65e8f7b790acc79caedf3bff1482307ab65269be8dcc4be), `verification2/structure-h4-program-reading.zip`
(0e5bc8b8d3ab8938f33acac3c4959e0f8012148519cdb6199efd93e65d1e44bb) and `verification2/paper-stage4a-check.zip`
(8c3c0689f6c1bf11e18eb95998e76ab9a44e1e451544797e0ceb887ed6a01086); the two readings of my work named in Section 3;
`reductions/proof-overview.md` (hash in Section 2).
