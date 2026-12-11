#!/usr/bin/env python3
# upd_main104.py : stage 8, changes for the public release (10 December 2026), part 3: the record of the stage
# (Section 11 of paper/changes.md, the wording file), report (b).  This program contains no identifier.
import re, os
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)

# ---------------------------------------------------------------- checks/changes-stage8-base.md
f = 'checks/changes-stage8-base.md'
rep(f, "## 11. Stage 8: Verifier 2's short check of stage 7 worked in\n", "## 11. Stage 8: Verifier 2's short check of stage 7 worked in, and the changes for the public release\n")
rep(f, "is stage 7 with the changes listed here. Stage 7 was published on 19 November 2026 at 06:22 UTC.",
    "is stage 7 with the changes listed here, in two parts. Part A (items 1 to 7) works in Verifier 2's short check of stage 7; it was made on 19 and 20 November 2026 and was not published then. Part B (items 8 to 14) has the changes that the orchestrator ordered on 10 December 2026 for the public release of the proofs and programs. Stage 7 was published on 19 November 2026 at 06:22 UTC.")
rep(f, "The changes are in paragraphs on evidence, in provenance paragraphs, in tables, and in Sections 7 and 9.",
    "The changes of Part A are in paragraphs on evidence, in provenance paragraphs, in tables, and in Sections 7 and 9; those of Part B are in the abstract, in Sections 1, 3, 7, 9, 10 and 11, in the bibliography, in paragraphs of Appendix B outside its statements and proofs, in two paragraphs of Appendix J, and on the title page.")
rep(f, "\nOne document of another agent is worked in: **Verifier 2's short check of stage 7**", "\n### Part A. Verifier 2's short check of stage 7 (19 and 20 November 2026)\n\nOne document of another agent is worked in: **Verifier 2's short check of stage 7**")
rep(f, "what was changed after that time is in the last but two paragraph of item 7.", "what was changed after that time is in the paragraph \"Changed after 06:50 UTC\" of item 7 and in Part B.")
rep(f, "4. **New sentences that report the check.** The box on the title page. Section 9.1,", "4. **New sentences that report the check.** The box on the title page (rewritten once more in Part B, item 12). Section 9.1,")
rep(f, "6. **The list of errata**, version 11 (74 numbers, 72 errata, as in version 10). No new number.", "6. **The list of errata**, version 11 (74 numbers, 72 errata, as in version 10; one more change of this version is in Part B, item 11). No new number.")
rep(f, "7. **Generated parts, the title page, the programs of the record.** Appendix J was generated again from the folder ({MANIFEST}); the table of the internal documents has {DOCROWS} rows (two new: the check and its archive).",
    "7. **Generated parts, the title page, the programs of the record.** Appendix J was generated again from the folder ({MANIFEST}); the table of the internal documents has {DOCROWS} rows (two new: the check and its archive). For the three documents that have changed in the folder since 20 November see Part B, item 13.")
rep(f, "The box \"State of this draft\" on the title page names stage 8, says what the stage is, and keeps short accounts of what stages 6 and 7 had worked in. `README.txt`: stage 8.",
    "The box \"State of this draft\" on the title page named stage 8, said what the stage is, and kept short accounts of what stages 6 and 7 had worked in (for its present form see Part B, item 12). `README.txt`: stage 8.")
s = get(f)
i = s.index("    Not changed in this stage, although a report names it: Section 11, and every sentence that calls the repository [Y] \"outside\"")
j = s.index("    Final build of the stage: {BUILD}")
assert i < j and s[j:].strip() == "Final build of the stage: {BUILD}"
PARTB = r'''    On 20 November 2026 the orchestrator held the stage back; Section 11 and every sentence that called the repository [Y] "outside" were then unchanged (the naming waited for a decision of the person who started the project). They are changed now: Part B, item 9.

### Part B. The changes for the public release of the proofs and programs (10 December 2026)

Ordered by the orchestrator on 10 December 2026: the five groups of changes below "and no others", and no statement and no proof may change. Sources of the order, as read by the author of the paper on 10 December 2026: `literature/credit-and-review.md`, version 7 of 8 December 2026 (81,786 bytes, sha256 99eeef2aa785db070d81ce57ac4b76d01ee7f58a39b162efd60d4415fda43ff9), Sections 1.6 and 1.7; `literature/summary.md`, version 7 of 10 December 2026 (71,200 bytes, sha256 f03e208908dc8b9adac9479b695633b1a1e2636b8c9cda9fdff895643590b053), Sections 1.2.0 to 1.2.2 and the entry [Rug] of Section 2; the record of the release agent, `release/README.md` (sha256 91e9f80ddde7d63d750cdcdeaedf01b660be29e28edb899135817e022324d7c0), `release/checks.md` (3a5b361ebf4de453d08bc56ebce519b2888021ed4aaae9c838584906f2fd2cb8), `release/scan-report.md` (9acdc206aba36e6370537be37a100d2a401e6be5562f2b5324b4efe21082ea91) and `release/open-questions.md` (479c1f72767680d252252a251ce4704048d1a616433cd5593c4dd17d29d66514). Sub-agent task: none. The programs that made the changes are `patches/upd_main102.py`, `upd_main103.py` and `upd_main104.py` of the source archive; every replacement in them is asserted.

8. **The state of the literature, with its dates.** Stage 7 said that no source claims an upper bound for $V_2$ below $\frac{17}{48}$. That was so from 12 November to 4 December 2026 and is false since 5 December 2026, when a public repository announced $V_2\le\frac{449}{1280}=0.35078125$; and a preprint of 28 November 2026 confirms $\max H_4=\frac{57}{160}$ from outside the project.
   - Abstract: one new sentence after the bound ("The bound dates from 12 November 2026; a lower value, $\frac{449}{1280}$, was announced on 5 December 2026 without a public proof (state of 10 December 2026).").
   - Section 1.2: the table of bounds is dated ("that we know of on 10 December 2026"); two new sentences on the date of the bound of this paper and on the announcement. Table 1: a last row for $\frac{449}{1280}$ ("repository [LHP] (announced)", method "not public"); the caption has the dates.
   - Section 3, paragraph after the first inequality: "new here" has become "new here, to our knowledge", with a pointer to Section 11.
   - Section 7, text after Claim C1, list "Not covered": the last item, "a check outside the project", now says that none existed on 19 November 2026 and that a preprint has since reported the same value and the same number of classes of optimal partitions, of which the paper makes no use. The claim itself is unchanged. The same item of Claims C2, C3 and C4 is unchanged: no check outside the project is known for them.
   - Section 9.3: at the end of the first item (the input $\max H_4$), "there is no check outside the project" is dated, and five new sentences report the preprint of F. Ruget, the run of its program by the literature agent on 10 December 2026 and the limits (not peer reviewed; not audited line by line; the same program on another machine is no further confirmation). At the end of the third item, "No check outside the project exists" is now said of $\max H_5\le\frac{17}{48}$ only.
   - Section 11: the first paragraph names version 7 of the credit document and says what the section follows; "the best bound known without a computer before this work" is dated; [Rug] is in the two lists of further reading; the paragraph "What is new here, to our knowledge" has the date and three new sentences (the preprint contains none of the items; of the announced work only the value is public); the paragraph "The state of the literature" is rewritten: the searches with their dates, the announcement, what could not be read, the preprint, the state on 10 December 2026 in one sentence, and what the searches do not cover.
   - Bibliography: two new entries, [LHP] (the announcing repository, named by its account and name, with its only commit) and [Rug].
   - Looked up by the author of the paper itself on 10 December 2026, about 19:55 UTC: the announcing repository has one commit (b37d049a8485639b14457024402c46c7a79538d4, 5 December 2026) with seven files, among them no manuscript and no certificate file; the record of the preprint at HAL (hal-05886729, version 1, 28 November 2026). Everything else on the two sources is taken from the two documents of the literature agent; the author of the paper has read neither the preprint nor its program.
   - Where the wording departs from the proposals of Section 1.7 of the credit document: the state is that of 10 December (the proposals have 8 December; the survey has since looked again); the sentence of the abstract stands after the bound and names its date; the dates of the last row of Table 1 are in the caption, because the table would be too wide; Section 11 adds that the announced value is below the limit of the route of this paper (Section 12 is unchanged); the repository is cited by a bibliography entry, and no person is named for it.

9. **The repository [Y].** The name is confirmed by the public use that the holder of the account makes of it (message of the orchestrator of 10 December 2026).
   - Section 11: the footnote on the name is removed ("How the author wishes to be cited is to be confirmed before publication"); the bibliography entry [Y] no longer says "name to be confirmed with the author". The name stays.
   - "Outside repository" has become "earlier repository": Appendix B (five places, among them the heading "(B) The search of the earlier repository"); "an earlier public repository" in Sections 1.2, 9.3 and 11, in the first paragraph of Appendix B and in two rows of Table 1; in the table of Section 9.5, "the outside search" has become "the search of the earlier repository".
   - No wording that presents the audit and the rerun of [Y] as independent of its author. New sentences in Section 9.3 and in Section 11: the author of that repository is the person who started this project; the audit and the reruns were made within the project and are not checks independent of that author; what the project adds is a second derivation and programs that were written separately. Section 11 also reports that the literature agent, which made the audit, records that it did not know then whose repository it was. Appendix B: "(B) ... whose proof and program were audited within this project"; and "(A), (B) and (C) are three programs by three authors" has become a sentence that says who wrote which. The paper says nothing on who its authors are.
   - `paper/s0-table.md`, version 3: the same change of one phrase in its Section 3. `paper/report-b.md`, Section 6, lists the places with their lines.

10. **The release package.** Section 10: the sentence "A release package ... has not been made" is replaced by a paragraph "The release". Appendix J, Section J.14: a new paragraph "The manifest and the release". Both say that the sizes and sha256 values of Appendix J are those of the files in the project's folder and are kept, and that `release-records/FILES.tsv` of the release has, for every released file, the value of Appendix J and the value of the released file. The numbers are from the record of the release agent and were not computed again by the author of the paper: 791 of the 793 files of the manifest of stage 7 released; 417 identical, 374 changed; 714 replacements of 164 identifiers and twelve members left out in the whole package. The order said that the 374 files differ "only by replaced machine and session identifiers"; by `release/checks.md` five of them are archives that differ by left-out members as well, and the paper says so.

11. **Identifiers.** Stage 7 printed the name of a file of transcripts with the identifier of a session (Appendix J, Section J.1; page 371 of the PDF of stage 7). The sentence now names "the session transcript of the solvers agent" with its size, 33,547,617 bytes, and its sha256 (49bc8486de615958b4b7399f5fc9cb49912b27aaa8fbebea059424fecc8d3c61, computed again on 10 December 2026). The whole source was searched for identifiers of sessions, of machines and of the folder (the forms of a UUID and of a host name of a machine of the project). Counted in the files of the working copy that go into the source archive: 29 occurrences of two identifiers (20 of the identifier of the folder, 9 of that of the solvers agent's session), no host name. They are gone: the place of Appendix J (template and generated file, 2); the list of errata, no. 55 (source and generated file, 2; version 11 of the list says so in its head); the notes `CONVENTIONS.md`, `aB-notes.md`, `aG-notes.md` (3) and `checks/prepared-solvers-states.md` (1), where a description in square brackets stands in the place of the identifier; the record `changes-stage5-wording.md` (1, the same); 14 programs under `checks/` (16), which now read the place of the copy of the folder from the environment (`README.txt`: `HATS_FOLDER`, `HATS_SPACE`, `HATS_TRANSCRIPT`); and the output `checks/d4search_states_transcript.out` (4), which was made again on 10 December 2026 with the changed program (102 lines as before; lines 1 and 99 differ, in the identifiers only). In the diffs and patches of earlier stages that the archive takes over from the archive of stage 7, and in the new diff of Appendix J, an identifier is replaced by a description in square brackets when the archive is packed, and nothing else is changed in them: {IDREC}. `paper/changes-stage8-wording.md` shows the old wording of the paragraph of Appendix J with `[identifier of the session]`. Not changed: the files of earlier stages that are in the folder under `paper/` and are not part of the source archive.

12. **The title page.** The line of authors is a macro, set in one line at the head of `main.tex` (`\PaperAuthors`; its value is unchanged, "[authors: to be decided]"). The date line "Draft of 18 November 2026" has become "Stage 8, 10 December 2026". The box is headed "State of this text"; it says what the two parts of the stage are and lists the five groups of changes of Part B. To keep it on the first page, the short accounts of what stages 6 and 7 had worked in are taken out (Sections 9 and 10 of this file have them), and of the account of Part A two sentences (on a remark about the box of stage 7, and on Verifier 2's run on five tables, which the text after Claim C1 reports).

13. **Appendix J and the generated parts.** Appendix J was generated again on the day of the stage. Three documents have a later version in the folder than on 20 November 2026: `literature/credit-and-review.md` (version 7), `literature/summary.md` (version 7) and `literature/finite-game-values.md` (version 5). The generators keep for them the lines of the versions that the paper names (new file `checks/pinned.txt`; the log `checks/gen_aJ.log` names each), and the head of the table of documents (Section J.15) names the three with their present sizes and sha256. {MANSAME} The provenance paragraphs of Appendices A and B that name version 5 of the survey and version 6 of the credit document, and the row of the credit document in the table of files of Appendix B, are unchanged: they say what was read, and that table is dated 19 November 2026.

14. **Records and programs.** `README.txt`: the stage, the three variables of the environment, the pinned lines, what was done to the identifiers. `checks/mk_changes8.py`: the counts of this section, and the mark in the wording file. `checks/mk_report_b.py` and `checks/mk_report_b_parts.py`: the stage; Section 6 of the report now lists what was changed for [Y]. `checks/mk_s0_table.py`: version 3 of the table. The list of errata: no. 55 (item 11); version 11 is published with this stage for the first time.

    Not changed in Part B, although a source of the order names it: Section 12 (the credit document remarks that the announced value is below the limit of the route; Section 11 says it); the sentence of Section 9.3 that both values were first claimed in a repository that has not been reviewed (it is still so).

    Final build of the stage: {BUILD}
'''
buf[f] = s[:i] + PARTB
assert buf[f].count('{BUILD}') == 1

# ---------------------------------------------------------------- checks/mk_changes8.py
f = 'checks/mk_changes8.py'
rep(f, "import sys, os, re, subprocess, filecmp, glob\n", "import sys, os, re, subprocess, filecmp, glob, zipfile, hashlib\nUU = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')\n")
rep(f, "No numbered statement and no proof is among the changed paragraphs (`checks/stmt_diff.py`).' % (T, D), '']",
    "No numbered statement and no proof is among the changed paragraphs (`checks/stmt_diff.py`). In the old wording of one paragraph of Appendix J (`checks/aJ-tpl-1.tex`) the name of a file contained the identifier of a session; it is shown here as `[identifier of the session]`. Sub-agent task: none.' % (T, D), '']")
rep(f, "open('changes-stage8-wording.md', 'w').write('\\n'.join(out) + '\\n')",
    "wtxt = '\\n'.join(out) + '\\n'; nmask = len(UU.findall(wtxt)); assert nmask == 1, nmask\nopen('changes-stage8-wording.md', 'w').write(UU.sub('[identifier of the session]', wtxt))")
rep(f, "base = open('checks/changes-stage8-base.md').read()\n",
    "# identifiers in the diffs and patches that the archive takes over from the archive of stage 7 (replaced when the archive is packed)\n"
    "S = os.environ['HATS_FOLDER']\n"
    "zb = open(S + 'paper/paper-src.zip', 'rb').read(); assert hashlib.sha256(zb).hexdigest().startswith('572e6f68')\n"
    "Z = zipfile.ZipFile(S + 'paper/paper-src.zip'); nid = {'diffs': [0, 0], 'patches': [0, 0]}; nhost = 0\n"
    "for n in Z.namelist():\n"
    "    for d in nid:\n"
    "        if n.startswith('paper-src/%s/' % d) and not n.endswith('/'):\n"
    "            t = Z.read(n).decode('utf8', 'replace'); k = len(UU.findall(t)); nhost += len(re.findall(r'mission-[0-9a-f]{8}-\\.\\.\\.', t))\n"
    "            if k: nid[d][0] += k; nid[d][1] += 1\n"
    "assert nhost == 1, nhost\n"
    "idrec = '%d occurrences in %d diffs and %d occurrences in %d patch files of the archive of stage 7, and one host name of a machine, cut short, in one further patch file' % (nid['diffs'][0], nid['diffs'][1], nid['patches'][0], nid['patches'][1])\n"
    "held = '../paper-stage8-held/artifacts.sha256'\n"
    "same = open(held).read() == open('artifacts.sha256').read() and open('../paper-stage8-held/artifacts-members.sha256').read() == open('artifacts-members.sha256').read()\n"
    "mansame = ('The two manifests are, byte for byte, those of the build of 20 November 2026 (computed).' if same else 'The manifests differ from those of the build of 20 November 2026 (computed).')\n"
    "assert same\n"
    "base = open('checks/changes-stage8-base.md').read()\n")
rep(f, "('{MANIFEST}', 'manifest of the files: %s lines; members of archives: %s lines' % (mm.group(1), mb.group(1))), ('{DOCROWS}', str(docrows))):",
    "('{MANIFEST}', 'manifest of the files: %s lines; members of archives: %s lines' % (mm.group(1), mb.group(1))), ('{DOCROWS}', str(docrows)), ('{IDREC}', idrec), ('{MANSAME}', mansame)):")

# ---------------------------------------------------------------- checks/mk_report_b.py
f = 'checks/mk_report_b.py'
rep(f, "This report belongs to stage 8 of `paper/`, which is stage 7 with the short check of that stage by Verifier 2 worked in; every part of the paper is released.",
    "This report belongs to stage 8 of `paper/`, which is stage 7 with the short check of that stage by Verifier 2 worked in and with the changes for the public release of the proofs and programs (10 December 2026); every part of the paper is released. No sub-agent task was used for this stage.")
rep(f, "no run on a machine of another type is recorded; and there is no check outside the project.')",
    "no run on a machine of another type is recorded. When that list was written, on 19 November 2026, there was no check outside the project; since 28 November 2026 there is one, a preprint of F. Ruget (HAL hal-05886729) that reports the same value from a program of its own, and the paper makes no use of it (Section 9.3 of the paper).')")

# ---------------------------------------------------------------- checks/mk_report_b_parts.py
f = 'checks/mk_report_b_parts.py'
s = get(f)
i = s.index("rows = []\nrows.append(('`aB-inputs.tex`, ' + lines('aB-inputs.tex', 'it is Lemma 4 of the outside repository')")
j = s.index("## 7. Open when the stage was closed")
k = s.index("- Verifier 2 has made short checks of stages 5, 6 and 7")
NEW6 = r'''rows = []
def row(f, needle, old, new, n=1):
    r = lines(f, needle); assert len(r.split(', ')) == n, (f, needle, r)
    rows.append(('`%s`, %s' % (f, r), old, new))
row('aB-inputs.tex', 'were first claimed in an earlier public code repository', '"a public code repository that has not been reviewed"', '"an earlier public code repository that has not been reviewed ([Y]; Section 11)"')
row('aB-inputs.tex', 'it is Lemma 4 of the earlier repository', '"Lemma 4 of the outside repository"', '"Lemma 4 of the earlier repository"')
row('aB-inputs.tex', 'The value was first claimed in the earlier repository', '"first claimed in the outside repository"', '"first claimed in the earlier repository"')
row('aB-inputs.tex', 'The statement was first claimed in the earlier repository', '"first claimed in the outside repository"; "(B) the search of the outside repository, whose proof and program were audited and which was run again in full"', '"first claimed in the earlier repository"; "(B) the search of the earlier repository, whose proof and program were audited within this project and which was run again in full"')
row('aB-inputs.tex', '(B) The search of the earlier repository', 'the heading "(B) The search of the outside repository"', 'the heading "(B) The search of the earlier repository"')
row('aB-inputs.tex', '(A), (B) and (C) are three programs that were written separately', '"(A), (B) and (C) are three programs by three authors"', '"(A), (B) and (C) are three programs that were written separately: (B) is the program of the earlier repository, and (A) and (C) are by two agents of this project, which the author of that repository started"')
row('s9-status.tex', 'the search of the earlier repository does not use pair-freeness', '"the outside search does not use pair-freeness" (table of Section 9.5; the same row in `paper/s0-table.md`)', '"the search of the earlier repository does not use pair-freeness" (in both)')
row('s9-status.tex', 'Its author is the person who started this project', '"Both values were first claimed in a public code repository that has not been reviewed"', '"... in an earlier public code repository that has not been reviewed"; new: "Its author is the person who started this project. So the audit and the rerun of that repository that are described below, which were made within the project, are not checks independent of its author; what the project adds to the repository is a second derivation of the proofs, and programs that were written separately."')
row('s1-intro.tex', 'in an earlier public repository', '"claimed in November 2026 in a public repository [Y] that has not been reviewed"', '"claimed in November 2026 in an earlier public repository [Y] that has not been reviewed"')
row('s1-intro.tex', 'earlier repository \\cite{Y} (unreviewed)', '"repository [Y] (unreviewed)" (two rows of the table of bounds)', '"earlier repository [Y] (unreviewed)"', 2)
row('s11-credit.tex', 'in an earlier public repository of Yang Song', '"in a public repository of Yang Song [Y]", with a footnote that ended "How the author wishes to be cited is to be confirmed before publication."', '"in an earlier public repository of Yang Song [Y]"; no footnote; new, in the same paragraph: "The author of [Y] is the person who started this project. The audit and the reruns were made within the project (by the literature agent, which records that it did not know then whose repository it was: Section 1.6 of the credit document); they are a second derivation with programs that were written separately, and they are not a confirmation that is independent of that author."')
row('main.tex', 'Yang Song (GitHub account \\texttt{yangsong97})', 'bibliography: "Yang Song (GitHub account yangsong97; name to be confirmed with the author)"', '"Yang Song (GitHub account yangsong97)"')
keep = []
keep.append(('`s7-claims.tex`, ' + lines('s7-claims.tex', "a check outside the project") + ' (the lists "Not covered" of Claims C1 to C4)', '"a check outside the project": unchanged for Claims C2, C3 and C4; for Claim C1 the item now reports the preprint of 28 November 2026'))
keep.append(('`s9-status.tex`, ' + lines('s9-status.tex', "check outside the project"), '"there was no check outside the project" (dated 19 November 2026, with the preprint after it); "no check outside the project exists" (now of $\\max H_5\\le\\frac{17}{48}$ only)'))
keep.append(('`s9-status.tex`, ' + lines('s9-status.tex', "This paper exists so that the mathematics can be reviewed from outside"), '"This paper exists so that the mathematics can be reviewed from outside." (unchanged)'))
for f_ in ('aB-inputs.tex', 's9-status.tex', 's1-intro.tex', 's11-credit.tex', 's7-claims.tex', 's10-repro.tex', 'main.tex'):
    assert 'outside repository' not in open(P + f_).read() and 'outside search' not in open(P + f_).read(), f_
tail = """## 6. Sentences on the repository cited as [Y]

Until stage 7 the citation [Y] and the wording on that repository were left as they were, by the orders of the orchestrator: the naming waited for a decision of the person who started the project (finding 1 of Verifier 2's check of stage 4). By the order of 10 December 2026 for the public release they are changed in stage 8: the name is confirmed and stays, the footnote and the words "to be confirmed" are removed, "outside repository" has become "earlier repository", and the paper says in Section 9.3 and in Section 11 that the author of that repository is the person who started this project, so that the audit and the rerun of it, which were made within the project, are not checks independent of its author (`literature/credit-and-review.md`, version 7, Section 1.6, proposes this; it also records the statement that the repository belongs to that person). The paper says nothing on who its own authors are; the line of authors of the title page is a macro with the value "[authors: to be decided]". The lines are those of the sources of stage 8.

| place (source, line) | stage 7 | stage 8 |
|---|---|---|
""" + '\n'.join('| %s | %s | %s |' % r for r in rows) + """

Sentences that speak of checks "outside the project" or of a review "from outside". They are true in the sense "outside the project's folder and agents":

| place (source, line) | sentence |
|---|---|
""" + '\n'.join('| %s | %s |' % r for r in keep) + """

"""
'''
NEW7HEAD = '''## 7. Open when the stage was closed

- The line of authors of the paper, and with it whether the repository [Y] is to be called earlier work of an author (Section 6 above): a decision of the person who started the project. The licence and the place of the public release are open as well; the paper names neither.
- The bound of this paper is no longer the lowest value announced: Section 11 of the paper gives the state of 10 December 2026. The manuscript behind the announced value $\\\\frac{449}{1280}$ is not public, and nobody in the project has read it. The author of the paper has read neither the preprint of F. Ruget nor its program; what the paper says of them is taken from two documents of the literature agent.
- The numbers of the paragraphs on the release (Section 10 and Appendix J of the paper) are those of the record of the release agent of 10 December 2026, which was made from stage 7; the author of the paper has not repeated its comparisons, and a release that is built again from stage 8 will have other counts.
'''
s = s[:i] + NEW6 + 'tail += """' + NEW7HEAD + s[k:]
buf[f] = s
rep(f, "No report of a second agent on stage 8 exists. Stage 8 is stage 7 with the changes of `paper/changes.md`, Section 11: the finding and the remark of the check of stage 7 are answered, and the check is reported.",
    "No report of a second agent on stage 8 exists. Stage 8 is stage 7 with the changes of `paper/changes.md`, Section 11: the finding and the remark of the check of stage 7 are answered, the check is reported, and the changes for the public release are made.")

for f, s in buf.items(): open(P + f, 'w').write(s)
print('written', sorted(buf))
