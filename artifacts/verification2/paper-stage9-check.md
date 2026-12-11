# Paper, stage 9: check (own diff against stage 8; the findings and remarks of stage 8; the new sentences on the release and the literature; the two repositories; identifiers)

Verifier 2. Written 22:05:27 UTC, 10 December 2026 (clock of my machine, read before this line was written).
**No sub-agent task was used for any part of this report.** Everything in it was read, compared, programmed and run by me in this session.

**Correction of a count in my report on stage 8** (`verification2/paper-stage8-check.md`, sha256
bcc8ef8c74322564016c7c057ee8f045af7d0d842fd5a43b15708b33185ace93; that file is not changed). Its Section 6 says of the table of files of
Appendix B: "89 rows; 78 rows of files equal in size and sha256 (77 by the program; the row of the copy of the earlier repository,
printed in two parts, by hand …), 9 rows of members of archives equal, and 1 row that names" version 6 of the credit document. These
parts add up to 88, not to 89. **Right is: 79 rows of files equal (78 by the program, 1 by hand), 9 rows of members of archives equal,
and 1 row that names version 6 of the credit document; 79 + 9 + 1 = 89.** The numbers 78 and 77 were those of my report on stage 7,
carried over by me into the sentence; the log of the stage-8 report itself (`s8_filetable_B.log`) has 78 by the program. The author of
the paper found it. I counted again on 10 December 2026 at 21:19 UTC, and again for this report on stage 9, where the table has the
same 89 rows [computed, `s9_B_count.py`: 78 + 1 + 1 + 9 = 89]. No verdict, finding or other count of that report rests on the two
numbers. Entry 75 of the list of errata of the paper (version 12) states the correction rightly.

**This report is written for a public reader.** It contains no identifier of a session, of a machine or of the folder of the project,
and its archive contains none [computed before publication]. The programs of the archive read the place of my copy of the folder from
the environment.

**What this is.** The check that the orchestrator ordered for stage 9 of `paper/`: (1) by my own diff of the sources, did any statement
or any proof change against stage 8; (2) are the findings S8-1, S8-2, S8-3 and the remarks R8-1, R8-2, R8-4, R8-5 of my stage-8 report
taken up rightly; (3) do the new sentences (the paragraph of Section 10 on which cited documents the release holds; Section 11; the box
of page 1) say what their sources say: the survey of the literature in its version 9, my stage-8 report, and the list of the files of
the release; (4) again: no person named or inferred behind the announcing repository, and no independence claimed for the checks of
the earlier repository [Y]; (5) identifiers in the text of the PDF and in the source archive.

**Files** (sha256 by my own `sha256sum`; all seven equal to the orchestrator's): `hat-game-bound.pdf`
a2aef2e0fe0dec312938d893cee7a0cdc894527bb1e0f6daaf0916c1f8aa6597 (461 pages); `paper-src.zip`
d1ca21357fe91ca021c43ac65a7a68510066e6dff29f4e210ef0bbbb17247c97 (388 members, 379 files, 11,971,986 bytes unpacked); `changes.md`
a2bdc0b261b7c4e38cd1a852c43c387f92b3237f4c64f51e586505bc42e8b2cb; `changes-stage9-wording.md`
001be4efcda97351b6c73ea26d6f19a539b2c6a004600d983ca7579fff0018f6; `source-errata.md`
089457e250543fc68905d49b7972c41318bd7a388f50a2d442174fea7df91421 (version 12; 75 numbers, 73 errata); `checks/j16-not-in-release.txt`
d3371cdceef7128e2910de194f80544b4897cabd1ddaef3ba4fb5b1858739caf; `report-b.md`
69d36f66d0d9fc0af9f96e7c9dde0d6ec5dcf71b8dfc32f1ea63da83a2b6102c. Base of the diff: `paper-src.zip` of stage 8,
7e72e04208c980510cf86e6486831c75b1800bcee21aa4283117b8202c2749f1 (364 members, 355 files), which I had checked. Sources of the new
sentences: `literature/summary.md`, version 9, 5021ef9a2eab169896dab2044ec1b9768e90f997b9862449a2665ada6747a123 (72,307 bytes), and
its version 7, f03e208908dc8b9adac9479b695633b1a1e2636b8c9cda9fdff895643590b053; my stage-8 report (above) with its archive
c5c4458a9f505faa3f2065f7176841802af6c3b4c8c81ace2385588cad2fbc2b; `release/tree.txt`,
74fe471fecc127c28764258de13f113203c7cf72da1eb46056cf4ddf0ff090b9 (1,381 lines); `release/README.md`,
987ac51abf0bb0d711967017440582c5bd6665b5ed98f26ee83321748bc6f20b, and `release/checks.md`,
c85cc43469035a3b6f889d8234462167b64506c77edb63ced4f73923b95d25ce (version 3 of both); `tao-repo/pr2-notes.md` in two versions (Section
7, S9-1). I read the source files of the archive; line numbers are theirs.

**Labels.** *computed* = a comparison of bytes, strings, counts or hashes with a script of mine on my machine. *compared* = a sentence
of the paper was held by me against the document, the report or the public page that it speaks of. Nothing was decided by floating
point. No statement of mathematics is verified in this report: none changed.

## 0. Verdict

| question | verdict |
|---|---|
| (1) No numbered statement and no proof changed since stage 8 | **TRUE** [computed, own diff]. All 445 environments of the kinds theorem, lemma, proposition, corollary, definition, remark, example, computation, claim, assumption and proof are the same strings, in the same order, in both stages; none of the 36 changed groups of lines touches one. With my reports on stages 5 to 8: none changed since stage 4 |
| (2) S8-1, S8-2, S8-3, R8-1, R8-2, R8-4, R8-5 | **all seven taken up rightly** [compared]; the old clauses are in no `.tex` file and on no page of the PDF, except as a quotation in the account of finding S8-1 [computed] |
| (3) The new sentences against their sources | **They say what the sources say** [compared and computed], with **two findings**: **S9-1**, one sha256 printed for a working note is not that of the file in the folder; **S9-2**, one clause on my remark R8-2 is not exact for one of the six sentences. The paragraph of Section 10 agrees with the list of the files of the release, number for number |
| (4) The two repositories | **No sentence says or suggests who is behind the announcing repository** [LHP]. **No sentence claims that a check of [Y] is independent of its author**; two places say that it is not [computed and compared] |
| (5) Identifiers | **None found** in the text of the PDF and in the 379 files of the source archive [computed]: no identifier of a session, of a machine or of the folder, in full or shortened; with a positive control and with the limits of Section 5 |

**No error and no gap in a statement or a proof: none of them changed.** Two findings on sentences outside the statements, both sent
to the orchestrator at 21:47:36 UTC, before this report. Four remarks.

## 1. The diff [computed]

`diff_files.py`: stage 8 has 355 files, stage 9 has 379; none is only in stage 8; 24 are only in stage 9 (`changes-stage9-wording.md`,
three files of `checks/` for the list of changes, `checks/j16-not-in-release.txt` with its program, eleven files `diffs/*.stage8.diff`,
`patches/upd_main108` to `114`); 24 are changed; 331 are equal byte for byte.

`diff89.py`, over the 46 `.tex` files (the templates `checks/aJ-tpl-*.tex` of Appendix J included): 33 are identical. In the 13 changed
files I cut out every environment of the eleven kinds named above, with its text: 445 in stage 8, 445 in stage 9; as strings 0 are only
in stage 8 and 0 only in stage 9; in every file they come in the same order with the same text; and of the changed groups of lines (aB
4, aC 2, main 4, s1 1, s3 1, s9 6, s10 3, s11 5, and 10 in the files of Appendix J; 36 in all) **none touches a line of such an
environment**.

So the sentence of page 1 (`main.tex`, line 16), "Since stage 4 no numbered statement and no proof has been changed", is true, and what
the paper adds, "For stages 5 to 8 Verifier 2 has confirmed this by comparisons of its own; for this stage it is computed by the
author", was right when it was written. With this report the comparison of stage 9 is also made by me.

For every changed line I made a word diff (`diff89_<file>.txt`) and a list of the new text (`np_*.txt`), and read all of them. In the
generated files of Appendix J the two changed paragraphs are those of the templates, as text [`s9_chk_gen5.py`]; the rest is rows of
tables and the numbers of the manifest (Section 6). New text that is mathematics of the paper: none. Of the 11 changed files that are
not `.tex`, none held or holds an identifier [`s9_nontex.py`]; they are the manifest, `README.txt`, the list of changes, the list of errata
with its source, and six programs, logs and lists of `checks/`.

## 2. The findings and remarks of stage 8

- **S8-1** (Section 11, `s11-credit.tex`, line 10; PDF page 90). Now: "the best bound obtained without a computer in a public source
  that we know of (state of 10 December 2026)". **Taken up rightly**; it is the first remedy of my report.
- **S8-2** (Section 11, line 14; PDF pages 90 and 91). Now: "the lowest bound whose argument and programs were public on that day is
  $\frac{17}{48}$ [Y], which is not peer reviewed; the bound of this paper dates from 12 November 2026, is not peer reviewed, and was
  not public on that day (this is the state before the release of this paper)". **Taken up rightly**: the clause of the two literature
  documents is there, and the sentence stays true after the release.
- **S8-3** (Section 10, `s10-repro.tex`, line 13, PDF pages 87 and 88; Appendix J, `checks/aJ-tpl-5.tex`, line 10, PDF pages 454 and
  455). The paper prints no sha256 of a file of the record of the release any more [computed: the two old values are in no `.tex` file
  and on no page]. It names the manifest of the release (`MANIFEST.sha256`) and the table `release-records/FILES.tsv`, and gives the
  counts as those "of the build with stage 8", from "version 3 of that record, of 10 December 2026". **Taken up rightly.** The counts
  are those of version 3 (Section 3).
- **R8-1** (the box of page 1). Now: "the changes that work in Verifier 2's short check of stage 7 (made on 19 and 20 November 2026 and
  not published then)". **Taken up rightly.**
- **R8-2** (dates). All six places now have the date in the sentence: the abstract ("that we know of on 10 December 2026", PDF page 2);
  Section 1, line 19 ("on that day", page 6); Section 11, line 6 ("that we know of on 10 December 2026", page 89); Section 3, line 21
  ("to our knowledge on 10 December 2026", page 11); Section 11, line 8 ("state of 10 December 2026; the searches are described below",
  page 89); Appendix B, line 460 ("the largest value of $H_5$ that we know of on 10 December 2026", page 141). **Taken up rightly.**
- **R8-4** (the relation of the author of [Y] to the project). Section 11, line 8 (page 89): "By the statement of the person who
  started this project, that person is the author of [Y]; the project has not verified this in another way." Section 9.4, line 74 (page
  55), says the same and points to Section 11; Appendix B, line 575, now only points to Section 11. **Taken up rightly.** The sentences
  that follow in Section 11, on a public record that "agrees with the statement and is not a proof of it", are new: Section 3.
- **R8-5** (documents that a reader of the release cannot open). Section 10 has a new paragraph, "Which of the documents that the paper
  cites are in the release" (line 15; PDF page 88); Section 11, line 3, and Section 9.4, line 76, now say of the credit document, of
  the survey and of the note `tao-repo/pr2-notes.md` what they are and whether the release holds them, and what rests on them alone.
  **Taken up rightly**; the numbers of the new paragraph are checked in Section 3.
- **The old clauses** [computed, `s9_pdf_old.py`]: 15 clauses of stage 8 that these findings and remarks were about are in no `.tex`
  file and on no page of the PDF, with one exception that is right: the old wording of S8-1 stands as a quotation where Section 9
  gives an account of that finding (page 40). The 15 new clauses are in the sources and in the PDF.
- **The new sentences about my stage-8 report** (Section 9, lines 19, 118, 187; Appendix B, lines 30 and 639; Appendix C, lines 18
  and 968; Appendix J, `checks/aJ-tpl-0.tex`, line 22, and two rows of the table of documents; the box; errata, entry 75): read against
  the report. Right in content [compared], with the one exception of finding S9-2: the five questions and the words of each verdict; the
  three findings with what was done; the seven remarks; my looks at the public pages; the tables of files (693 rows of Appendix J; 160
  rows of documents, 157 and 3; 795 lines of the manifest, 794 and 1; 55 rows of Appendix C, 53 and 2); the list of what I did not
  check. For the table of files of Appendix B the paper gives the corrected count, 88 of the 89 rows equal and one row with version 6
  of the credit document, and Section 9 names entry 75 of the errata for it. Mechanical check [computed, `quotes9.py`]: of the 13 new
  quotations in the changed lines, 11 are, as strings, in my reports or their archives, one is a title of a paragraph of the paper, and
  one is in another document of the folder.

## 3. The new sentences against their sources

**The paragraph of Section 10 on the documents in the release** (line 15; PDF page 88) against `release/tree.txt` [computed,
`s9_release_docs.py`, with my own reading of the table of documents and of the list; no program of the paper is used]:

| sentence of the paper | by my count |
|---|---|
| the table of the internal documents has 162 documents, "some of which are files of the manifest as well" | 162 rows, 162 different paths; 115 of them are lines of the manifest |
| "the build with stage 8 held the files of the manifest, with the two exceptions (a) and (b)" | of the 795 lines of the manifest of stage 8, 793 are in the list as `artifacts/PATH`; the two others are the copy of the earlier repository and the credit document |
| "and 113 of the 162 documents of the table" | 113 in the list, 49 not |
| "The 49 others are listed, with their sizes and sha256 values, in the file `checks/j16-not-in-release.txt`" | the file has 49 lines; they are the same 49 paths, each with the size and the sha256 of its row of the table; the file of the archive and the file of the folder are the same bytes |
| the status board is in the release as an extract; its log and the continuations of the log are not | `status/STATUS.md` is in the list (95,649 bytes); `STATUS.md`, `STATUS-log-continued.md` and `STATUS-log-3.md` are not |
| the transcripts of the sessions are not released | no path of the list is a transcript |
| the note `tao-repo/pr2-notes.md` "is of neither kind and is not released" | not a row of the table, not a line of the manifest, not in the list |
| "Among them are source documents of the provenance paragraphs and verifying reports" | the 49 by directory: reductions 12, structure 8, solvers 3, designs 3, literature 5, verification2 15, paper 1, the status board and one log |

Of the 113 documents in the build, 95 have the size and the sha256 of the table and 18 have other bytes; the paper says in general that
the values of the released files are not in every case those of Appendix J. The manifest of stage 9 has one line more than that of stage
8, my stage-8 report, which is not in that build (it is one of the 49).

**The counts of the release** (Section 10, line 13; `checks/aJ-tpl-5.tex`, line 10) against version 3 of `release/README.md` and
`release/checks.md` [compared]: 793 of the 795 files of the manifest of stage 8 released; 418 identical and 375 changed; 669
replacements of 163 identifiers, where the build with stage 7 had 714 of 164, "the difference is the paper's sources, which no longer
hold an identifier"; twelve members left out. All are in the record. From the list I count the same 793, 418 and 375 [computed].

**Section 11 and the survey of the literature** [compared]:

- Line 14 cites version 9 of `literature/summary.md` with the sha256 of the file in the folder [computed] and quotes its head:
  version 9 differs from version 7 in that "one repository is named by its account, its commit and its date only, remarks on
  affiliations of named persons are left out, and one row of a table and one item of Section 1.2.0 are brought up to date; 'No bound and
  no other statement is changed.'" That is what the head says, and the words in quotation marks are its words. My own diff of version 7
  against version 9 [computed] shows these changed places and no others: the head; the row of $57/160$ in Section 1.1; the heading and
  items 4 and 5 of Section 1.2.0; one item of a list in Section 1.2.1 and one parenthesis in Section 1.2.2, both taken out; one clause
  in each of the entries [Y], [Rug] and that of the announcing repository in Section 2. **No number of a bound is changed.** The sentences of Section 11 that I had held
  against version 7 stand against version 9: the passages that they rest on (the dates and the scope of the searches, Sections 1.2.0 to
  1.2.2; the row of $17/48$; the state on 8 and on 10 December) are in unchanged lines. Remark R9-2.
- Line 8, new: "three pull requests to the public repository `teorth/optimizationproblems` on GitHub, numbers 626, 648 and 666, all on
  this game, were opened from the account `yangsong97`, the account of the repository [Y], on 8, 9 and 10 December 2026 (looked up by
  the author of this paper on 10 December 2026), and by the record of the literature agent (the survey cited below, Section 1.2.0, item
  5) the first and the third come from this project." **True by my own look** (below) for the numbers, the account, the days and the
  page that they change; and item 5 of the survey says of #626 and #666 "from this workstream" and of #648 "opened from the account
  that owns [Y], not prepared in this workstream". The paper says rightly that this record "agrees with the statement and is not a
  proof of it".
- Section 9.4, line 76, new: the program behind the confirmation of $\max H_4$ in [Rug] is "public, with its logs: the file
  `research/hats/hint-search/hint4.c` and the directory `results` beside it, at the tag that the entry [Rug] of the bibliography
  names"; the entry [Rug] now names the repository `douzebis/blog.atlant.is`, the tag `hats-paper-v1` and the commit
  `283be0dfee162d8ba6ea65bb631538f11a61d49d`, "tagged on 28 November 2026". **True by my own look**, and as in the survey (Section 2,
  entry [Rug], and Section 1.2.0, items 3 and 4).
- Line 3, new: the credit document "is not part of the release, because it holds a table of named researchers". As in the record of
  the release (`release/README.md`, version 3, item 2 of its list of differences).

**My own looks at public pages** [compared; 21:45:30 to 21:45:40 UTC, 10 December 2026, through the public interface of GitHub;
`s9_web_looks.log` keeps what was looked for and not the pages]. Pull requests 626, 648 and 666 of `teorth/optimizationproblems` were
opened by the account `yangsong97` on 8 December (01:10:44 UTC), 9 December (14:58:37) and 10 December 2026 (18:32:17); each changes
the page `constants/99a.md`, the page of this game; all three are merged. In `douzebis/blog.atlant.is` the tag `hats-paper-v1` points
to the commit `283be0dfee162d8ba6ea65bb631538f11a61d49d`, tagged on 28 November 2026 at 18:51:34 UTC; at the tag the directory
`research/hats/hint-search` holds `hint4.c` and a directory `results` with six files of logs and lists; the commit record names the
author of the preprint. The repository [LHP] had one commit, of 5 December 2026, with seven files; the repository [Y] was last pushed
on 10 November 2026. I read neither the program nor the preprint.

**The box of page 1** [compared]: stage 9 is "stage 8 … with Verifier 2's check of that stage worked in"; the check "has three
findings, all on sentences outside the statements and proofs, and seven remarks"; the six items of what was changed are the changes of
Section 2 above and the two new passages of this section. Right.

**Two exceptions: findings S9-1 and S9-2** (Section 7).

## 4. The two repositories

**The announcing repository [LHP]** [computed, `s9_lhp.py`, and compared]. The paper speaks of it in 12 lines of 5 `.tex` files: the
abstract; Section 1, line 19, the last row of Table 1 and its caption; Section 11, lines 3, 12 and 14; Section 9, line 19 (the account
of my stage-8 report); and the entry [LHP] of the bibliography. I read all 12. The repository is named by its account, by its own
title, by its commit and by its date, in the entry [LHP] and its address and nowhere else in the `.tex` files (PDF pages 91 and 92); in
the files of the archive that are not `.tex` the account stands only in records of that entry (`changes-stage8-wording.md`, two files
of `diffs/`, one patch). **No sentence says or suggests who is behind the repository, and none connects it with a person.** In
addition I counted the words of a list of 14 words and phrases, which is not part of my archive, in all 379 files of the archive and on
all 461 pages: 13 have no place at all; the fourteenth is a common word that stands in three files, in one quotation on certificate
trees, which is about another matter.

**The earlier repository [Y]** [computed, `s9_indep.py`, and compared]. Of 426 places with one of the words "independen…", "outside",
"third party", "external", "confirm…", "second derivation", "written separately", 22 lie near a word for the repository; I read these
and every changed sentence that names [Y]. Two places say in so many words that the checks made in the project are not independent of
its author: Section 9.4, line 74 ("are not checks independent of its author"), and Section 11, line 8 ("they are not a confirmation
that is independent of that author"). The box of page 1 no longer has its sentence of stage 8 on this; it now reports the change of
R8-4. The quotation of my stage-8 verdict, "No sentence presents a check of [Y] as independent of its author", is literal. The other
places with these words are as in stage 8: they are about the programs of two agents of the project and about the preprint [Rug].
**No sentence claims that a check of [Y] is independent of its author.**

## 5. Identifiers [computed]

**What was searched** (`s9_ids.py`): every member of `paper-src.zip` as bytes, and the names of the members (379 files, 11,971,986
bytes; no archive inside); the text of the 461 pages of the PDF, extracted with pypdf, in three forms (as extracted; with all white space
removed; with the ends of lines after a hyphen joined; 1,911,746 characters); the raw bytes of the PDF; its document information, its
link annotations and its embedded files.

**For what:** strings of the form of a UUID; host names of the machines of the project (by the prefix that they have, which the program
reads from the environment); identifiers with a type prefix; paths of the folder and of the sessions; names of transcript files; lines
`host=`; IP addresses; e-mail addresses; and the first eight digits of each of 165 identifiers that I knew (163 from the names of the
transcript files, the folder, one more).

**Result.** Archive: 0 strings of the form of a UUID, 0 host names, 0 identifiers with a type prefix, 0 IP addresses, 0 e-mail
addresses, 0 beginnings of a known identifier. PDF text: 0 of every kind (one string of the form of an IP address, "4.1.4.4" on page 13,
is a number of a section). Raw bytes: 0. Document information: creator, producer and the date of creation (10 December 2026, 21:35:07)
only. 11 links with an address, 7 different, all public (the pages of Wagon and of Khovanova, the three repositories, HAL,
MathOverflow); no embedded file.

**Second search** (`s9_harvest.py`, `s9_ids2.py`): from all 1,867 files of my copy of the folder and the 40,322 members of its archives
(6.17 GB) I collected 331 different identifiers (168 of the form of a UUID, 163 host names). **None of them is in the text of the PDF or
in a file of the archive, in full or shortened** to its first eight or its last twelve digits. The list is not in my archive.

**Positive control** (`s9_ids_control.py`): the same search finds the identifier of a session on page 371 of the PDF of stage 7, in all
three forms of the text, and none in the PDFs of stages 8 and 9; and it finds the strings in typewriter type of stage 9 that are not
identifiers (a sha256 on pages 377 and 378, the two commits and the two repositories on pages 91 and 92, the placeholders
`machine-xxxxxxxx` and `id-xxxxxxxx` on page 454).

**What is left, and is not an identifier of a session, a machine or the folder:** `/home/factory-user`, the name of the account on the
machines, 166 times in 108 files of the archive; `.factory/spaces/[identifier…` and `session].jsonl`, the places where an identifier was
replaced by words; "droid space", the command of the platform, 9 times; in the PDF labels of the project such as `runner66`, "machine
A", "copy 1", and one `host=` in the sentence on the replacements. As in stage 8 (remark R8-7 there) I count these as no finding.

**Limits.** The text of the PDF was extracted with one library (pypdf); `pdftotext` is not on my machine. An identifier of a form that is
none of my patterns and none of the 331 collected strings would not be found. I did not look at the pictures of the pages. Outside the
order: of the other files of the directory `paper/` of the folder, which are not part of stage 9, seven older ones still hold such
strings, as in my stage-8 report [`s9_ids_paperdir.py`; counts only]; the files of stage 9, `checks/j16-not-in-release.txt` among them,
hold none.

## 6. The tables of files against the folder, and the PDF [computed]

Not part of the order; done as in stages 5 to 8, on the folder as it was at 21:46 UTC. Appendix B, table of files: 89 rows; 79 rows of
files equal in size and sha256 (78 by the program, and the row of the copy of the earlier repository, printed in two parts, by
`s9_B_count.py`), 9 rows of members of archives equal, and 1 row that names version 6 of the credit document where the folder holds
version 7; 79 + 9 + 1 = 89. Appendix C, table of sources: 56 rows, 54 equal; the other two name versions 2 and 3 of
`solvers/integer-ranges.md` as such. Appendix J: 189 rows of files, 14 rows of groups and 490 rows of archive members, 693 in all, all
equal; its table of documents 162 rows, 159 equal, 3 with an older version than the folder, which the head of the table names with the
size and the sha256 of the version in the folder; these are those of the folder. Manifest: 796 lines; 795 files equal the folder, 1 is
the line of version 6 of the credit document; the sizes of the 796 lines add up to 242,501,972 bytes, the number of Section 10. Table of
Section 9.6: 104 rows: 98 "Verified", 3 "Read by its author only", 3 "None"; of its 88 quotations 84 are in the reports named and 4 are
titles of paragraphs of the paper; the table of the 37 Computations is complete both ways. The status board has the sha256 that the head
of Section 9 names.

PDF: 461 pages; page 1 has "stage 9", "21:34", the bound and the sentences quoted in Section 1; the passages of Sections 2 to 4 are on
pages 1, 2, 6, 11, 40, 41, 55, 56, 87 to 92, 107, 141, 454 and 455. `source-errata.md`, version 12: one new entry, number 75, read
(head of this report); by its own head nothing else is changed, and my diff against version 11 shows the head and that entry only.

## 7. Findings and remarks

**Finding S9-1 (question 3; of the same kind as S8-3; reported 21:47:36 UTC).** Section 9.4, `s9-status.tex`, line 76 (PDF page 56):
"its note `tao-repo/pr2-notes.md`, sha256 2be3bd38…db24, Section 5, item 6; a working note of the project that is not part of the
release". The folder holds another file under that path: version 5 of the note, written at 21:25:32 UTC, before the stage was closed
(21:34) and published (21:37:59); 20,279 bytes, sha256 3293005685ce0c7a49e953f3cb9a47242ff528c98e183585c68e025d024506ec. The printed
value is that of version 4 (19,622 bytes, 2be3bd3888ef6e08aebabaeccd548c7516df663de851c6cf4075316d10ffdb24), which I had from stage 8.
Items 4 and 6 of Section 5 are the same text in both versions [computed], so the sentence of the paper stands in content. Remedy: the
sha256 of the version in the folder, or the words "version 4" beside the printed value. No statement and no proof is touched.

**Finding S9-2 (question 3; wording, small; reported 21:47:36 UTC).** Section 9, `s9-status.tex`, line 19 (PDF page 40): "R8-2, six
sentences on the state of knowledge had their date in another sentence or section, and of them it says 'None of these is wrong'". This
is not exact for one of the six. Of the sentence of Appendix B on the largest value of $H_5$ my report says "old text, with no date in
the appendix", and that two of the six "have none in their paragraph". Remedy: "… had their date in another sentence or section, or, in
one case, no date in its appendix …". The sentence of Appendix B itself is corrected rightly (Section 2).

**Remark R9-1** (the release, after this stage). On 10 December 2026, after stage 9 was published, the orchestrator decided that my
stage-8 report and its archive are left out of the release. Section 10 of stage 9 does not know this: its list of exceptions (a) to (e)
has no such entry, and `checks/j16-not-in-release.txt` marks the two files only as "new row of the table in stage 9". For the next
stage. (The reason is in that report itself: one paragraph of it and three members of its archive are not written for a public reader.)

**Remark R9-2** (the survey, not the paper). The head of version 9 of the survey lists what was changed since version 7 and adds "No
bound and no other statement is changed." My diff shows two changed places that this list does not name: the entry [Y] of its Section 2
(how the name of the author of [Y] is known: now from the page of the game in the public collection, through pull request #648) and
item 4 of its Section 1.2.0 (a pointer to files added). No bound is changed. The paper quotes the head as the head ("By its head"),
which is right.

**Remark R9-3** (Appendix B, line 30; PDF page 107). "By its count, 88 of the 89 rows of the table of files equal the folder or the
members of the archives". This is my count as corrected at the head of this report; the sentence of the stage-8 report itself adds up
to 87 and 1. Section 9 names entry 75 of the errata for the correction; Appendix B does not. A pointer there would make the two
places agree.

**Remark R9-4** (question 5; as R8-7). The name of the account on the machines (`/home/factory-user`, 108 files of the archive), the
words "droid space" (9 places) and, on page 1, the name of the platform remain. They are not identifiers of a session, a machine or the
folder.

## 8. Not checked

- The preprint [Rug] and its program: not read, not run by me. The repositories beyond the looks of Section 3. The searches of the
  literature agent: not repeated.
- Version 9 of the survey as a document: I compared it with version 7 by a diff and read the changed places and the head; I did not
  check it against the sources, except for the points of my own looks.
- The release package: I used the list of its files (`release/tree.txt`) and compared the numbers that the paper quotes with two files
  of its record. I did not build it, did not open its files and did not check its replacements. The rule of the release and the
  decisions of the orchestrator that Section 10 reports: taken as reported.
- Whether the person who started the project is the author of [Y]: the paper now gives it as that person's statement; the public
  record that it adds I looked up (Section 3).
- `changes.md`, Section 12, and `changes-stage9-wording.md` were not checked as documents; my diff is from the sources.
  `report-b.md`: not read beyond its hash. The eleven changed files that are not `.tex`: classified, not read line by line.
- The sentence of Step 1 of the algorithm of Appendix C: still not compared with the program.
- The PDF beyond its number of pages, its hash, the text searches and the places looked up.
- Everything that my reports on stages 1 to 8 list as not checked stays so.

## 9. Programs and logs

`verification2/paper-stage9-check.zip` (103 files): `diff_files.py`, `diff89.py` with their logs and the 13 word diffs;
`newparts.py` with the lists `np_*.txt`; `quotes9.py` with its logs; `s9_release_docs.py` with its log (Section 3);
`s9_web_looks.log`; `s9_lhp.py`, `s9_indep.py`, `s9_claims2.py` with their logs; `s9_ids.py`, `s9_ids2.py`, `s9_ids_control.py`,
`s9_harvest.py`, `s9_ids_paperdir.py`, `s9_pdf_links.py` with their logs; `s9_pdf_old.py`, `s9_pdf_light.py`, `s9_pages.py`,
`s9_pages2.py` with their logs; `s9_chk_gen5.py`, `chk_gen.py`; `s9_B_count.py` and the programs `s9_*.py` for the tables with their
logs, `run_tables.sh`; `s9_nontex.py`, `errata_diff.py`; `gen9.py`, which made the programs of this stage from those of stage 8;
`hashes9.txt`; `SHA256.txt`. **About this archive.** The programs read the place of my copy of the folder, the prefix of the host
names and the place of two lists from the environment (`V2_SPACE`, `V2_HOSTPREFIX`, `V2_PRIVATE`, `V2_KNOWN_IDS`); none of these
values is in the archive. Not in the archive: the list of the 331 collected identifiers; the list of 14 words of Section 4; my copies
of the survey in its two versions and of the note `tao-repo/pr2-notes.md`, with my diffs of them (version 7 of the survey and the note
are not public documents). The programs that search for identifiers print none: a string that is found is shown as its kind and its
length. Before publication every member of the archive and this report were searched for strings of the form of a UUID, for host
names, for the 331 collected identifiers in full and shortened, and for 13 of the 14 words: no hit [computed, `mkzip9.py`, which is
not a member].
