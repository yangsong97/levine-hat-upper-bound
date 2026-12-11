# Paper, stage 11: check (own diff against stage 10; the word "author"; the remarks of my reading of stage 10; persons, identifiers and dates; the PDF against its sources)

Verifier 2. Written 23:41:03 UTC, 10 December 2026 (clock of my machine, read before this line was written).
**No sub-agent task was used for any part of this report, nor for my reading of stage 10.** Everything in it was read, compared,
programmed and run by me in this session.

**This report is written for a public reader.** It contains no identifier of a session, of a machine or of the folder of the project,
and its archive contains none [computed before publication]. The programs of the archive read the place of my copy of the folder from
the environment.

**What my reading of stage 10 found.** I wrote no report on stage 10. By the order of the orchestrator I sent the results as messages
(10 December 2026, 22:39 and 22:51 UTC, with two corrections of counts of my own at 22:51 and 22:52), and this report states them.
Stage 10: `hat-game-bound.pdf` f60b179ca5bcb65e939009e3f82a4b1340a7fff660e9f118ed6196a2bba8609f (462 pages), `paper-src.zip`
0fbcf1fa6bf716ff4ef2187bba1942026ca3800e5f6084c8fcd59c255eedc07d (413 members, 404 files), compared with stage 9, which I had checked.

- No statement and no proof changed [computed]: 445 environments, the same strings in the same order; none of the 63 changed groups of
  lines in 17 `.tex` files touches one.
- The findings S9-1 and S9-2 and the remarks R9-1 and R9-3 of my stage-9 report were taken up rightly [compared].
- **One finding, S10-1.** Stage 10 put a person on the title page as the author and called the agent that wrote the text "the writer
  of the paper". But the words "the author", "the authors", "the author's" without an addition still stood for an AI agent in many
  sentences, so that under the new title page they read as if the named author had written and run programs. One of them, in
  Appendix E, said "in the two files of the author named above", the words by which the title page speaks of the person. My count for
  stage 10 [computed, `roles_count.py`, 34 `.tex` files]: 940 places of the word "author"; 256 of them bare; of these 89 with no
  earlier place of the word in the paragraph (86 for an agent, 2 for the person, 1 for authors of a publication), 143 after a naming
  of the author of an item, 21 inside quotations, 3 after a naming of the person. Further points of the same kind: "the editor" as a
  third name of the reductions agent (17 places); "a sub-agent of the author", "the session of the author", "the machine of the
  author"; "the authors" in the plural for the earlier repository [Y]; and a count of the record of changes that was too low.
- No sentence said or suggested who is behind the announcing repository, none claimed that a check of [Y] is independent of its
  author, and no identifier was found [computed and compared].
- Five remarks. R10-1: the reason that Section 10 gave for one exception of the release said more than a public reader needs; I
  proposed a shorter one. R10-2: the paper named a report of mine on stage 10 that was not going to exist. R10-3: the list of what my
  stage-9 check did not cover left out one item of my list. R10-4: as R9-4 (the name of the account on the machines, the words
  "droid space" and the name of the platform remain; they are no identifiers). R10-5: the line of authors alone reads as if the
  person had written with assistance; the note under it says who did what; no finding.

**What this is.** The check that the orchestrator ordered for stage 11 of `paper/`, the version for the release, against stage 10:
(1) by my own diff, the 445 environments of statements and proofs: unchanged, or every change; (2) S10-1 with my count program: is
every bare "the author" and every "editor" that meant an agent mended; every remaining place with my verdict; the convention on the
title page and in Section 9.1; (3) the remarks R10-1 to R10-5; (4) nothing says or suggests that a human verified or wrote the proofs;
nobody is named or suggested behind the announcing repository; no identifiers; every "new", "best", "lowest" has its date, and nothing
implies that the bound of this paper is the lowest value announced; (5) the PDF is built from the sources in the archive.

**Files** (sha256 by my own `sha256sum`; equal to the orchestrator's). `hat-game-bound.pdf`
ea6743ebb8495df939bfbc734a2951168d6b1512f408dba1217489657384570a (463 pages). `paper-src.zip` was issued twice. The first issue, 6e565075f488cbf7d5834b3eb204bde90a0f56c211f1c8f5cb186e04a5bb2b0d (441 members, 432
files, 14,071,159 bytes unpacked), is the one that I read first. **The second issue,
978e38fa15bb9265a037e1595c65a59a4b32b4ffe15f504cc668cfd4d150651a (441 members, 432 files, 14,074,483 bytes unpacked), published at 23:34
UTC after finding S11-1, is the archive that this report is about**; every count of this report was computed on it, or computed on the
first issue and computed again on it. `changes.md` 78be717e4d355fc2d0d677ff9a1009b126a927f46799d72d8ac70c9abd034ace (Section 14; with
the first issue it was 01deea256a3a291cf178f3b46fd4e55847c230c08bd9495985207abaaf9b099e); `changes-stage11-wording.md`
d624448ac9eb657a3f5880e366044e45090694e3d779f1aefaec2889c2a025a4;
`changes-stage10-wording.md` 8dd05c61957154e2f310f023f1f2084fc18c7f774cc7b2bf6d60697ccdf59241 (version 2); `source-errata.md`
4699ac8bec0753dfc051960bce513215ea36f149e581207198d46241e6e44b39 (version 13, unchanged); `report-b.md` as it
was at 23:20 UTC (it was being made again for the second issue when this report was closed, so that I give no sha256 of it);
`changes-stages1-3.md`
a0b39768183985dc6325718da212bf8eb11c6b29101ab35d91527432b89b6a84 (unchanged). Base of the diff: the files of stage 10 named above. I read
the source files of the archive; line numbers are theirs, page numbers are those of the PDF.

**Labels.** *computed* = a comparison of bytes, strings, counts or hashes with a script of mine on my machine. *compared* = a sentence
of the paper was held by me against the document, the report or the public page that it speaks of. Nothing was decided by floating
point. No statement of mathematics is verified in this report: none changed.

## 0. Verdict

| question | verdict |
|---|---|
| (1) Statements and proofs | **Unchanged** [computed, own diff]. All 445 environments of the kinds theorem, lemma, proposition, corollary, definition, remark, example, computation, claim, assumption and proof are the same strings, in the same order, in stages 10 and 11; none of the 145 changed groups of lines touches one. With my reports on stages 5 to 9 and my reading of stage 10: none changed since stage 4 |
| (2) S10-1, the word "author" | **Mended rightly** [computed and compared]. Bare "the author(s)('s)": 256 places in stage 10, **27 in stage 11, none of which speaks of an agent in the paper's own words**: 21 are inside quotations of reports (15 in the text, 6 more in templates), 6 are places where the words themselves are spoken of. "Editor": 17 places, now 2, both in the sentence that reports the finding. The convention stands on the title page and in Section 9.1. Every remaining place is listed in Section 2 |
| (3) R10-1 to R10-5 | R10-1, R10-2, R10-3: **taken up rightly**. R10-4, R10-5: no change was needed, and none was made. For R10-1 the first archive of stage 11 still had the old words in one program: **finding S11-1, found and mended** (Section 7) |
| (4) Persons, identifiers, dates | **Nothing says or suggests that a human verified or wrote the proofs. No sentence says or suggests who is behind the announcing repository. No identifier found** in the text of the PDF and in the 432 files of the source archive. No sentence on priority or on the state of knowledge is new or changed; every "best" and "lowest" has its date; the paper says in three places that a lower value was announced, so **nothing implies that its bound is the lowest value announced** [computed and compared] |
| (5) The PDF and the sources | **The PDF has the text of the sources of the archive** [computed]: 463 pages; of 7,306 pieces of eight words from the changed lines, all are in the text of the PDF; the bare places of "the author" in the text of the PDF are the 21 of the sources. I could not compile the sources: my machine has no TeX |

**No error and no gap in a statement or a proof: none of them changed.** One finding, S11-1, on a program of the source archive, sent
to the orchestrator at 23:28 UTC and mended in the second issue of the archive. Three remarks.

## 1. The diff [computed]

`diff_files.py`, `diff1011.py`, `s11_subst.py`. Archive of stage 10: 404 files. Archive of stage 11, in both issues: 432 files; 372
equal, 32 changed, 28 new, none gone. New: `changes-stage11-wording.md`; `checks/bare_author.py` with its table and its list;
`checks/changes-stage11.md`, `checks/changes-stage11-base.md`, `checks/mk_changes11.py`; 16 files `diffs/*.stage10.diff`; five patch
programs `patches/upd_main122.py` to `upd_main126.py`. Changed: 20 `.tex` files and 12 others (`README.txt`, `changes.md`, five
programs and logs of `checks/`, and five records of stage 10, Section 3 below). The second issue of the archive differs from the first
in 4 files: `patches/upd_main123.py`, `changes.md` and the two sources of its Section 14 in `checks/`. The other 428 files, among them
all 46 `.tex` files, are the same bytes, and the PDF is the same file [computed, `s11_reissue.py`].

Of the 46 `.tex` files 26 are identical. The 20 others, with their changed groups of lines: `aB-inputs.tex` 15, `aC-search.tex` 16,
`aD-topblind.tex` 1, `aE-twotop.tex` 6, `aF1-pairs-QD.tex` 2, `aF2-pairs-EF.tex` 2, `aG-trees.tex` 23, `aI-level7.tex` 1, `main.tex` 3,
`s7-claims.tex` 10, `s9-status.tex` 12, `s10-repro.tex` 2, `s11-credit.tex` 2; the generated files `aJ-computations.tex` 10,
`aJ-computations-2.tex` 6, `aJ-computations-3.tex` 10 and their templates `checks/aJ-tpl-1.tex` 8, `-2` 2, `-3` 6, `-4` 8; 145 in all.
(The record of changes counts changed paragraphs, not groups, and its base for `s10-repro.tex` has one phrase in the new wording, so
that its numbers differ from mine in four files.) **Environments: 445 in stage 10, 445 in stage 11; only in one stage: 0; the same
strings in the same order; changed groups that touch an environment: 0.** The changed lines of the generated files of Appendix J are
lines of their templates, or rows and times that the generator writes [computed, `s11_misc.py`].

Inside the changed lines the words changed in 321 places [computed, `s11_subst.py`; the list is `s11_subst_all.txt`]. I read all 321.
Most of them are the mending of S10-1 (Section 2); the others are the stage and its hour (23:10 UTC), the box of page 1, the account of
my reading of stage 10 in Section 9.1, the reason of exception (e) in Section 10, and one item in a list of Section 9.1 (Section 3).

## 2. The word "author" (S10-1) [computed and compared]

**The count** (`roles_count.py`; its head states the rules; 34 `.tex` files, the generated files of Appendix J and their templates
both counted; logs `roles_count_stage9.log` to `roles_count_stage11.log`, lists `roles_lists_stage11.txt`).

| | stage 9 | stage 10 | stage 11 |
|---|---|---|---|
| places of the word "author" | 970 | 940 | 855 |
| "author of this paper", "of [Y]", "of that repository", "named above" | 39 | 17 | 23 |
| "author of" an item (a program, a report, a document, …) | 405 | 396 | 499 |
| "its", "their", "the same" author | 232 | 233 | 247 |
| **bare: "the author", "the authors", "the author's"** | 257 | **256** | **27** |
| other (labels, table heads, "that author", "three authors", …) | 37 | 38 | 59 |
| "writer" | 48 | 103 | 104 |
| "editor" | 17 | 17 | 2 |

In stage 9 the phrase "author of this paper" still meant the agent; from stage 10 on it means the person. The 16 places of that phrase in
stage 11, and the 7 places that speak of the author or the authors of the earlier repository [Y], all mean the person or persons
[compared, all 23 read]. "The author named above" stands nowhere any more. The writer of the paper counts with a program of its own
(`checks/bare_author.py`, which I did not use): 258 places in stage 10 and 27 in stage 11. The two counts differ by 2 in stage 10, the
number of the places of "the author named above", which my program counts with the phrases for the person, and agree in stage 11.

**The 27 bare places that remain, with my verdict.** They are 21 different places and 6 copies of them in templates of Appendix J.

| place (PDF page) | what it is | who is meant | verdict |
|---|---|---|---|
| `main.tex` 12 (p. 1) | the convention: "says 'the author' alone" | the words themselves | right |
| `main.tex` 16 (p. 1) | the box: "where *the author* alone meant an AI agent" | the words themselves | right |
| `s9-status.tex` 13 (p. 34), twice | the convention: "'the author' in a passage about such an item"; "'the authors' of the earlier repository" | the words themselves | right |
| `s9-status.tex` 19 (p. 42) | the account of the finding: "the words *the author* without an addition" | the words themselves | right |
| `aB-inputs.tex` 557 (p. 147) | the new sentence that says whom "the authors" means in the two quotations beside it | the words themselves | right |
| `aB-inputs.tex` 557 (p. 147), three times | quotation of the row of the bound 17/48 of the status board: "the authors ran", "the authors' program" | the authors of the repository [Y] | right: a quotation, and the sentence after it says whom it means |
| `aB-inputs.tex` 563 (p. 147) | quotation of the audit of the literature agent: "the authors ran" | the authors of the repository [Y] | right, as before |
| `aE-twotop.tex` 540 (p. 243) | quotation of my report `verification2/level7-w2-check.md`: "the author's generator" | the reductions agent | right: I wrote it of that agent |
| `aF2-pairs-EF.tex` 518 (pp. 295, 296), twice | quotations of my report `verification2/theorem-F-check.md`: "none of the author's programs was read"; "The author's lists" | the structure agent | right: I wrote it of that agent |
| `s7-claims.tex` 76 (p. 29) | quotation of the literature agent's reading `literature/T178-states-reading.md`: "the author's reading is right" | the reductions agent | right |
| `s9-status.tex` 69 (p. 57) | quotation of the status board: "each by the author's side" | the authors of the audited programs, agents | right |
| `aJ-computations-2.tex` 55 (p. 417); template 3, line 52 | quotation of my report on Theorem F, as above | the structure agent | right |
| `aJ-computations-2.tex` 261 (p. 425); template 3, line 250 | quotation of the solvers agent's reading: "A reading of the author's audit" | the designs agent | right |
| `aJ-computations-2.tex` 317 (p. 428); template 3, line 302 | quotation of the head of `reductions/integer-ranges.md`: "a reading by the author's side" | the reductions agent | right |
| `aJ-computations-3.tex` 20 (pp. 438, 439), twice; template 4, line 21 | quotations of the literature agent's reading: "the author's reading is right"; "the author's bound" | the reductions agent | right |
| `aJ-computations-3.tex` 174 (p. 449); template 4, line 171 | quotation of `designs/treecheck2p-W-range.md`: "as the author" | the designs agent | right |

The 12 different quoted wordings are in the documents named, word for word [computed, `s11_bare_quotes.py`, on my copy of the folder].
The list of the paper, `checks/bare-author-list.txt` (21 places, the templates in the place of the generated files), has the same
places as mine and the same meanings; the record of changes says that no second agent had seen that list. In the text of the PDF the
bare words stand in 21 places, on the pages named above, and "editor" in 2, both on page 42 [computed, `s11_pdf_roles.py`].

**The 59 other places** (the last row but two of the table of counts) I read as well. They are "that author" after a naming in the
same sentence; labels and table heads ("Author: the reductions agent", "program; author; language"); "(V2, author)" and the like in a
table of checkers; "three authors", "neither author" of agents that are named; "author's statement" after the agent is named in the
same item; the entry [Y] of the bibliography ("name an AI model as author and co-author"); the line of authors and its macro; the
name of a file; and the words "whose author is meant" in the two sentences on the finding. One of the 59 means the person: "not a confirmation that is independent of that author", in
Section 11, in the paragraph on the repository [Y].

**The convention.** Title page, note on authorship: "The author of this paper, who is named above, started and directed the project
and has not verified the proofs." and, before the licence, "In this paper the author of a program, of a report or of a document of the
project is always an AI agent, also where a passage about such an item says 'the author' alone or quotes a report; the person named
above is called only the author of this paper." Section 9.1 (p. 34) says the same with two additions: quotations of reports keep their
words and fall under the convention; two sources quoted in Appendix B speak of "the authors" of the earlier repository, and the
authors of the publications of the bibliography are persons. Both sentences are right for the text as it is: I found no place where
the author of an item of the project is a person, and no bare place for the person. Remark R11-1 is on the word "only".

**The agents that the text now names.** Where a place said "the author" of an agent, stage 11 says "the reductions agent" (and "the
reductions agent's"), "the solvers agent", "the structure agent", "the literature agent", "the designs agent", or "the author of the
program" (of the programs, the builder, the engine, the report, the audit, the sources, the archive, the checker), or "that author",
"its author", "their author" after a naming. I read each new naming in my list with the words around it and held it against the path
of the document that the paragraph cites or against the sentence that names the owner of the program; 21 places I read in the whole
paragraph (Appendix B, lines 413, 436, 617, 624; Appendix C, 360; Appendix E, 265; Appendix F2, 421; Appendix G, 165, 523, 531, 533,
594, 606; Appendix J, `aJ-computations.tex` 30, 40 and `aJ-computations-2.tex` 319 to 326; Section 9, line 39); one against the folder
(Appendix G, line 594: the test with 16,800 certificates is in `reductions/d6-light.md`). **No wrong agent found** [compared]. In
Appendix E all 19 places are the reductions agent, whose programs, files and generator the same sentences name; "in the two files of
the reductions agent named above" is the place that had the words of the title page. "The editor" is "the reductions agent" in all
places; "a sub-agent of the author" is "a sub-agent of the reductions agent" in six places; the session and the machine "of the
author" are those of the solvers agent, and once of the designs agent. For the repository [Y], Section 7 and Appendix B now say "were
run in the repository" and "a test of the repository"; the two quotations keep "the authors", with the new sentence beside them.

## 3. The remarks of my reading of stage 10 [compared and computed]

- **R10-1, taken up.** Section 10, exception (e) (`s10-repro.tex`, line 15; p. 90): my report on stage 8 and its archive "are left out,
  because parts of them are not written for a public reader (decision of the orchestrator of 10 December 2026)". The record of
  changes (Section 14, item 6) says that the new words also stand in the records of stage 10, and that the old words are not
  repeated. I compared those records with the files of stage 10 [computed, `s11_records10.py`]: in `changes-stage10-wording.md`,
  `checks/changes-stage10.md`, `checks/changes-stage10-base.md`, `diffs/s10-repro.tex.stage9.diff`, `patches/upd_main117.py` and in
  Section 13 of `changes.md` exactly one place is changed, the same in all, and nothing else. So these records give stage 10 with one
  phrase in its later wording; the record says so (remark R11-2). One program of the first archive of stage 11 still had the old
  words: finding S11-1, mended (Section 7).
- **R10-2, taken up.** The box of page 1 and Section 9.1 (p. 43) name `verification2/paper-stage11-check.md`, this report, as the one
  that is published beside the paper; so do the record of changes and `report-b.md`. The name of a report on stage 10 stands only in
  records of the changes [computed, `s11_misc.py`]. Section 9.1 says rightly that I sent the results on stage 10 as messages and that
  no report of them was in the folder; what it reports of them is what I sent.
- **R10-3, taken up.** The list of what my stage-9 check did not cover has the item "the report of the writer of the paper that
  accompanies each stage (report (b)), which it did not read beyond its hash" (p. 42).
- **R10-4, R10-5: no change, as intended.** The line of authors and the first sentence of the note are those of stage 10, the note now
  with "The author of this paper, who is named above". The name of the account on the machines stands in 120 files of the archive,
  "droid space" in 12 places; the name of the platform is on the title page.
- **The count of the record of changes** (Section 13, item 2, had named "five more places"): Section 14, item 10, restates it. Its
  numbers are those of the writer's program; mine are in Section 2.

## 4. Persons, repositories, dates [computed and compared]

**No human is said to have verified or written the proofs.** "No human has verified the mathematics" stands on page 1 and in Section
1 (p. 6), "no human has checked the mathematics" in Section 9.1 (p. 34); the note of page 1 says that the text, the proofs and the
programs were produced by AI agents and that the author of this paper "has not verified the proofs". The words "person", "persons",
"people" stand in 17 places (`s11_persons.py`): the convention and the account of the finding (new), "not an independent second
person" of an agent in its own words, the persons of the literature, and the items of my reports on the author of [Y]. "By hand"
stands in the same 14 places as in stage 10, each of an agent or of the audit of [Y] by the literature agent. With the 23 + 59 + 27
places of "author" of Section 2: no sentence says or suggests that a person read, checked, verified or wrote a proof, a program or the
text.

**The announcing repository [LHP]** (`s11_lhp.py`). The paper speaks of it in the same 12 lines of 5 `.tex` files as in stage 10; 9 of
the lines are identical; two lines of Appendix G changed elsewhere (they have the word "announced" of a report that is awaited); the
third is the account of my reading of stage 10, with the new clause "no sentence suggests a person behind the announcing
repository". The repository is named by its account, its own title, its commit and its date, in the entry [LHP] and nowhere else in
the `.tex` files. **No sentence says or suggests who is behind it, and none connects it with a person.** In addition I counted a
list of 16 words and phrases, which is not part of my archive, in all files of the archive and on all 463 pages, and made one test
for two words in one line. In the archive named above 15 of the 16 have no place at all, and the other is a common word in one
quotation on certificate trees, which is about another matter; in the first archive of stage 11 one more had one place, that of
finding S11-1. The test of pairs: no line. My own
look at the public pages (23:29 UTC, 10 December 2026; `s11_web_looks.log`): the repository [LHP] has one commit, of 5 December 2026,
and seven files, none of them a manuscript or a certificate; the repository named in Section 10 for the release exists, is public and
is empty.

**The earlier repository [Y]** (`s11_indep.py`). Of 427 places with one of the words "independen…", "outside", "confirm…", "second
derivation", "written separately", 23 are near the repository; I read them. Section 9.4 keeps "are not checks independent of its
author" and Section 11 keeps "they are not a confirmation that is independent of that author". **No sentence claims that a check of [Y]
is independent of its author.** That its author is the author of this paper is given as "a statement of the author of this paper", which
the agents "have not verified … in another way" (pp. 57, 92).

**Dates** (`s11_claims2.py`, `s11_cmp_logs.py`, `s11_lowest.py`). The words of priority and of the state of knowledge that my earlier
checks searched for ("new", "first", "best", "lowest", "known", "announced", "not reviewed", …) stand in 118 places in stage 10 and in
118 in stage 11, in the same sentences; seven of the lines changed elsewhere. So what my reports on stages 8 and 9 found holds: each
such sentence has its date in the sentence, in its paragraph, in its caption or in the section that it refers to. On the title page,
in the abstract and in Sections 1, 11 and 12, "best" and "lowest" stand in 6 places, each with a date in its sentence, on lines
identical to stage 10. The abstract (p. 2) says that "a lower value, 449/1280, was announced on 5 December 2026 without a public
proof (state of 10 December 2026)"; Table 1 (p. 6) has that value as its last row; Section 11 (p. 93) says "the lowest value
announced is 449/1280, of 5 December 2026, without a public proof". **Nothing implies that the bound of this paper is the lowest value
announced.**

## 5. Identifiers [computed]

`s11_ids.py`, `s11_ids2.py`, `s11_ids_control.py`, `s11_pdf_links.py`, `s11_harvest.py`, as in my reports on stages 8 and 9. In the
432 files of the source archive and in their names: no string of the form of an identifier of a session, of a machine or of the
folder, no host name, no e-mail address. In the text of the PDF (as extracted, with all white space removed, and with line ends
after a hyphen removed), in its raw bytes, in its document information and in its 11 link targets (7 different, all public pages):
none. Second search: of the 331 identifiers that I collected from my copy of the folder (1,875 documents, 40,498 members of archives),
none is in the PDF or in a file of the archive, in full or shortened. Positive control: the same extraction finds the identifier
that the PDF of stage 7 printed; the PDFs of stages 8 to 11 have none. Limits: text inside pictures is not searched (the PDF has no
embedded file); an identifier written in another form than those searched would not be found.

## 6. The PDF against the sources; the tables of files [computed]

**The PDF** (`s11_pages.py`, `s11_pdf_roles.py`, `s11_pdf_light.py`). 463 pages, as the record of changes says; its document
information gives 23:10:11 UTC of 10 December 2026 as the time of its making, and the box of page 1 gives 23:10 UTC for the stage.
Page 1 has the line of authors, the note with the two new sentences, "stage 11" and the box. I cut every changed line of the `.tex`
files of the PDF (the templates left out) into pieces of eight words and looked each piece up in the text of the PDF: 7,306 pieces;
7,304 found by the program (4 of them only after a hyphen at a line end was taken out, 51 only across a page break or after a word
of a command), and the other 2 looked up by me, on pages 26 and 438. The passages that this report quotes are on the pages named. The wordings of stage 10 that
stage 11 replaced ("the author named above", "editor of the paper", "The author's checker", and four more) are on no page. Together
with Section 2: the PDF has the text of the sources of the archive. I did not build the PDF from the sources (no TeX on my machine),
and I did not compare the pages that no changed line touches with the sources again.

**The tables of files against the folder**, as it was at 23:37 UTC; not part of the order; the same results as for stage 10, whose
tables are unchanged. Appendix B: 89 rows; 79 rows of files and 9 rows of members of archives equal, 1 row names version 6 of the
credit document where the folder holds version 7. Appendix C: 57 rows, 55 equal, 2 name earlier versions of a document as such.
Appendix J: 693 rows, all equal; its table of documents: 164 rows, 161 equal, 3 with an older version, which the head of the table
names. Manifest: 797 lines, 796 equal, 1 the line of the credit document; the sizes add up to 242,535,789 bytes, the number of
Section 10. Of the 164 documents 113 are in the list of the files of the build of the release and 51 are not; of the 51, 4 stay
out, 1 is released as an extract, 2 only in a later version, 44 are to be added, as Section 10 says [`s11_release_docs.py`]. The
table of Section 9.6: 104 rows (98 "Verified", 3 "Read by the author of the program only", 3 "None"); the table of the 37
computations is complete both ways. `source-errata.md` is version 13, byte for byte the file that I read for stage 10.

## 7. Finding and remarks

**Finding S11-1 (question 3, R10-1; reported 23:28 UTC; mended).** The record of changes of stage 11 says that the old reason of
exception (e) is replaced in the paper and in the records of stage 10, and that the old words are not repeated. In the source
archive of stage 11 as it was first published (`paper-src.zip`, 6e565075f488cbf7d5834b3eb204bde90a0f56c211f1c8f5cb186e04a5bb2b0d) the
patch program that made the replacement, `patches/upd_main123.py`, still carried them: the pattern by which it found the place (line
32) was the old sentence but for two words, and a test two lines below held a piece of one of the two. A reader of the archive could
have put the old wording together. The words name nobody; it is the matter of R10-1. I found the place by a phrase of my list of
words (Section 4).

**Mended.** The archive was issued a second time (10 December 2026, 23:34 UTC; sha256 above). In it the program addresses the place by
a line number, the sha256 of the old line and two offsets, and has none of the old words; a new item 14 of Section 14 of `changes.md`
records the second issue and its cause. I compared the two issues [computed, `s11_reissue.py`]: 4 files differ, those named in
Section 1; every `.tex` file and the PDF are the bytes that I had checked. I ran my list of words over all 432 members of the second
issue again: the phrase has no place in it, and the other words stand as Section 4 says [computed, `s11_lhp.py`]. The two forms of
the program differ in one comment, in the line of its imports and in the part that makes this replacement. I applied the table of
the second form with code of my own to the files of stage 10: at each of its five places the old line has the sha256 that the table
names, and the line after the replacement is the line of stage 11, in both issues [computed, `s11_patch_check.py`]. So the second
form gives the same bytes at these places, and the rest of the program is unchanged. I did not run the program itself.

**Remark R11-1** (the convention). "The person named above is called only the author of this paper." The same person is also called
the author of the earlier repository: "the author of [Y]", "the author of that repository", "its author", "that author", "the same
author" (7 places of the count and some possessives, in Sections 9.1, 9.4 and 11, in Appendix B and in the box of page 1). Each of
these places names the repository, and Sections 9.4 and 11 say that its author is the author of this paper. Nobody is misled; the
word "only" is not exact.

**Remark R11-2** (the records of stage 10). Five files of the archive that record stage 10, and Section 13 of `changes.md`, now have
one phrase in the wording of stage 11 (Section 3). So `patches/upd_main117.py` and `diffs/s10-repro.tex.stage9.diff` no longer give
stage 10 byte for byte. The record of changes says this itself (Section 14, item 6), and the change is one place in each file.

**Remark R11-3** (as R10-4, R9-4). The name of the account on the machines (`/home/factory-user`), the words "droid space" and the
name of the platform remain. They are not identifiers of a session, a machine or the folder.

## 8. Not checked

- The mathematics: nothing changed, nothing was verified again.
- The meanings of the bare places beyond Section 2: where the text now says "the author of the program" without naming an agent, I
  checked that the paragraph names the program, not who wrote it.
- `changes.md`, Section 14, and `changes-stage11-wording.md` as documents: I read Section 14 once and compared its statements on the
  word "author", on the records of stage 10 and on my messages with my own results; my diff is from the sources. Its counts by its
  own program I did not repeat. `report-b.md`: its head and the places that name my reports. The 12 changed files that are not
  `.tex`: classified; the five records of stage 10 compared in full; the others not read line by line.
- The program `checks/bare_author.py` of the paper: not read, not run. The patch programs of the archive: not run; for the second
  form of `patches/upd_main123.py` see Section 7.
- The PDF beyond Section 6. The release package: not built, not opened. The preprint [Rug] and its program, the repositories beyond
  my looks, the searches of the literature agent: as in my report on stage 9.
- Whether the author of this paper is the author of [Y]: the paper gives it as that person's statement; I did not look the public
  record up again for this stage.
- Everything that my reports on stages 1 to 9 list as not checked stays so.

## 9. Programs and logs

`verification2/paper-stage11-check.zip` (127 files): `diff_files.py`, `diff1011.py` with their logs and the 20 word diffs
`diff1011_*.txt`; `s11_subst.py` with its log and the list of the 321 places; `roles_count.py` with its logs for stages 9, 10 and 11
and the lists; `s11_bare_quotes.py`, `s11_pdf_roles.py`, `s11_pages.py`, `s11_pdf_light.py` with their logs; `s11_records10.py`,
`s11_misc.py`, `s11_nontex.py`, `s11_rule_a.py` with their logs; `s11_lhp.py`, `s11_indep.py`, `s11_persons.py`, `s11_claims2.py`,
`s11_cmp_logs.py`, `s11_lowest.py` with their logs; `s11_web_looks.log`; `s11_ids.py`, `s11_ids2.py`, `s11_ids_control.py`,
`s11_harvest.py`, `s11_ids_paperdir.py`, `s11_pdf_links.py` with their logs; the programs `s11_*.py` for the tables, `s11_release_docs.py`,
`run_tables.sh`, `chk_gen.py`, `errata_diff.py`, `quotes11.py` with their logs; `s11_reissue.py` and `s11_patch_check.py` with their
logs; `s11_mask.py`;
`gen11.py`, which made the programs of this stage from those of my reading of stage 10; `hashes11.txt`; `SHA256.txt`. Of my reading
of stage 10 the archive has the count (`roles_count_stage10.log`) and the diff (`stage10_diff910.log`, `stage10_diff_files.log`).
**About this archive.** The programs read the place of my copy of the folder, the prefix of the host names and the place of two
lists from the environment (`V2_SPACE`, `V2_HOSTPREFIX`, `V2_PRIVATE`, `V2_KNOWN_IDS`); none of these values is in the archive. Not in
the archive: the list of the 331 collected identifiers; the list of 16 words and phrases and the test of pairs of Section 4. In two
of my lists (`diff1011_s10-repro.tex.txt`, `s11_subst_all.txt`) the old reason of exception (e), which my diff shows as old text, is
replaced by a placeholder (`s11_mask.py` prints the number of places), because the record of changes does not repeat it. The programs
that search for identifiers print none: a string that is found is shown as its kind and its length. Before publication every member
of the archive and this report were searched for strings of the form of a UUID, for host names, for e-mail addresses, for the 331
collected identifiers in full and shortened, and for 15 of the 16 words: no hit [computed, `mkzip11.py`, which is not a member].
