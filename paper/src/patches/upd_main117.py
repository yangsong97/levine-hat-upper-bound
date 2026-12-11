#!/usr/bin/env python3
# upd_main117.py : stage 10, part 3: by a decision of the orchestrator of 10 December 2026 Verifier 2's check of stage 8 and
# its archive are not part of the release.  Section 10 names them as an exception, with the reason in the words of the
# decision; Section 9.1 says it where the report is cited; the program of the list of the documents of table J.16 that a
# build does not hold marks the rows that stay out.
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
f = 's10-repro.tex'
rep(f, r"(e) A document that the scan of the release agent for secrets and personal data rules out is left out.",
    r"(e) Verifier 2's check of stage 8 of this paper and its archive (\file{verification2/paper-stage8-check.md}, \file{verification2/paper-stage8-check.zip}) are left out, because parts of them are not written for a public reader (decision of the orchestrator of 10 December 2026). Section~\ref{sec:status} reports the verdicts, the findings and the remarks of that check, and cites the report with its sha256. (f) A document that the scan of the release agent for secrets and personal data rules out is left out.")
rep(f, r"the build with stage 8 held the files of the manifest, with the two exceptions (a) and (b), and 113 of the 162 documents of the table.",
    r"the build with stage 8 held the files of the manifest of that stage, with the two exceptions (a) and (b), and 113 of the 162 documents of the table.")
rep(f, r"Among them are source documents of the provenance paragraphs and verifying reports that Section~\ref{sec:status} names.",
    r"Among them are source documents of the provenance paragraphs and verifying reports that Section~\ref{sec:status} names. Of the 49, four stay out by the exceptions (b), (c) and (e), the status board is released as an extract, and two can be released only in the later version that the folder holds (the survey and one more document of the literature agent, \file{literature/finite-game-values.md}); the other 42 are to be added as they stand in the table.")
f = 's9-status.tex'
rep(f, r"its programs and logs are in \file{verification2/paper-stage8-check.zip}; again with a diff of its own of the source files against those of the stage before).",
    r"its programs and logs are in \file{verification2/paper-stage8-check.zip}; again with a diff of its own of the source files against those of the stage before; by a decision of the orchestrator the report and its archive are not part of the release, Section~\ref{sec:repro}).")
f = 'checks/j16_not_in_release.py'
rep(f, "    if p == 'literature/credit-and-review.md': rem.append('left out by the release agent on purpose (it holds a table of named researchers)')\n",
    "    if p == 'literature/credit-and-review.md': rem.append('stays out: left out by the release agent on purpose (it holds a table of named researchers; Section 10 of the paper, exception (b))')\n"
    "    if p == 'STATUS-log-continued.md': rem.append('stays out (Section 10 of the paper, exception (c))')\n"
    "    if p in ('verification2/paper-stage8-check.md', 'verification2/paper-stage8-check.zip'): rem.append('stays out by a decision of the orchestrator of 10 December 2026 (Section 10 of the paper, exception (e))')\n")
rep(f, "'# (stage 9: %d rows) that are not in the build", "'# (stage 10: %d rows) that are not in the build")
rep(f, "    if old is not None and p not in old: rem.append('new row of the table in stage 9')\n",
    "    if old is not None and p not in old: rem.append('new row of the table since stage 8')\n")
rep(f, "        '# A document PATH counts as released if that list has the line artifacts/PATH.  Not released: %d of %d.' % (n, len(rows)),",
    "        '# A document PATH counts as released if that list has the line artifacts/PATH.  Not released: %d of %d.' % (n, len(rows)),\n"
    "        '# Rows with the remark \"stays out\" are not to be added to the release; the other rows are to be added (for a row with the',\n"
    "        '# remark \"the folder holds a later version\", in the version of the folder).',")
for f, s in buf.items(): open(P + f, 'w').write(s)
print('written', sorted(buf))
