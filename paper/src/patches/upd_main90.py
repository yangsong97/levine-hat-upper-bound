#!/usr/bin/env python3
# upd_main90.py : stage 7, part 3.  The programs of the record for stage 7 (mk_changes7.py from mk_changes6.py; mk_changes.py,
# mk_report_b_parts.py, mk_report_b.py adapted), README.txt, and one section number in entry 72 of the list of errata.
import re
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P + f).read()
    assert s.count(old) == cnt, (f, old[:90], s.count(old))
    open(P + f, 'w').write(s.replace(old, new))
rep('checks/source-errata.src.md', "solvers agent (same reading, Section 3, row F5 of its table of the findings)", "solvers agent (same reading, Section 4, row F5 of its table of the findings)")
# ---- mk_changes7.py
s = open(P + 'checks/mk_changes6.py').read()
for a, b in (('mk_changes6', 'mk_changes7'), ('stage 6', 'stage 7'), ('Stage 6', 'Stage 7'), ('stage6', 'stage7'), ('stage 5', 'stage 6'), ('stage5', 'stage6'),
             ('Section 9', 'Section 10'), ('build6', 'build7'),
             ('51df6d9ca20b429032c843d7a81e5509216dd353beae016d1274b086ad74b59b', 'bfda3d757cfd5505acd81ee78237cd7ad0e025cc135457895d9dbce7cf863caa')):
    assert a in s, a
    s = s.replace(a, b)
assert "OLD = '../paper-stage6-full'" in s and 'changes-stage7-base.md' in s and 'changes-stage7-wording.md' in s
open(P + 'checks/mk_changes7.py', 'w').write(s)
# ---- mk_changes.py
rep('checks/mk_changes.py', "# Changes of the paper, stage by stage (stage 1 to stage 6)", "# Changes of the paper, stage by stage (stage 1 to stage 7)")
rep('checks/mk_changes.py', "out.append(open(P+'checks/changes-stage6.md').read())\n", "out.append(open(P+'checks/changes-stage6.md').read())\nout.append(open(P+'checks/changes-stage7.md').read())\n")
# ---- mk_report_b_parts.py
f = 'checks/mk_report_b_parts.py'
rep(f, "writes /tmp/report_b_pdf.txt, /tmp/build6.txt and checks/report-b-tail.md for stage 6", "writes /tmp/report_b_pdf.txt, /tmp/build7.txt and checks/report-b-tail.md for stage 7")
rep(f, 't = "`paper/hat-game-bound.pdf`, stage 6: **%d pages**', 't = "`paper/hat-game-bound.pdf`, stage 7: **%d pages**')
rep(f, "`checks/fill_status.py`: the 27 sentences that Section 9 quotes from caveat (xi) stand in `STATUS.md`, version %s (read at %s UTC, sha256 %s); `checks/stmt_diff.py` against stage 5, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 9).",
       "`checks/fill_status.py`: the 31 sentences that Section 9 quotes from caveat (xi) stand in `STATUS.md`, version %s (read at %s UTC, sha256 %s); `checks/stmt_diff.py` against stage 6, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 10).")
rep(f, "open('/tmp/build6.txt', 'w')", "nq = len(eval('[' + re.search(r'quotes=\\[\\n(.*?)\\n\\]\\n', open(P + 'checks/fill_status.py').read(), re.S).group(1) + ']')); assert nq == 31, nq\nopen('/tmp/build7.txt', 'w')")
rep(f, "`stmt_diff.py` against stage 5: 0 environments with a changed text.'", "`stmt_diff.py` against stage 6: 0 environments with a changed text.'")
rep(f, "and by its orders for stages 5 and 6 they stay as they are", "and by its orders for stages 5, 6 and 7 they stay as they are")
rep(f, "Stage 6 changes nothing in Section 11.", "Stages 6 and 7 change nothing in Section 11.")
rep(f, "They are left as they are. The lines are those of the sources of stage 6.", "They are left as they are. The lines are those of the sources of stage 7.")
rep(f, "- Verifier 2 has made a short check of stage 5 (`verification2/paper-stage5-check.md`): by its own comparison of the sources no statement and no proof changed against stage 4. No report of a second agent on stage 6 exists. Stage 6 is stage 5 with the changes of `paper/changes.md`, Section 9; no numbered statement and no proof is among them (computed), and `paper/changes-stage6-wording.md` has the old and the new wording of every changed paragraph.",
       "- Verifier 2 has made short checks of stages 5 and 6 (`verification2/paper-stage5-check.md`, `verification2/paper-stage6-check.md`): by its own comparisons of the sources no statement and no proof changed against stage 4. No report of a second agent on stage 7 exists. Stage 7 is stage 6 with the changes of `paper/changes.md`, Section 10; no numbered statement and no proof is among them (computed), and `paper/changes-stage7-wording.md` has the old and the new wording of every changed paragraph.")
rep(f, "by the structure agent (new in stage 6) has no second reader for its Proposition T and its Lemma 5. The two search programs for $\\\\max H_4$ of 19 November have each been read by the author of the other and by no further agent.",
       "by the structure agent (stage 6) has no second reader for its Proposition T and its Lemma 5. The two search programs for $\\\\max H_4$ of 19 November have each been read by the author of the other and by no further agent. The audits of the integer ranges and of the degenerate inputs of these two programs by their authors (Section 8 of version 2 of Verifier 2's audit; the structure agent's addendum to its audit, new in stage 7) have no second reader.")
# ---- mk_report_b.py
f = 'checks/mk_report_b.py'
rep(f, "writes paper/report-b.md from the published files of stage 6 and the sources", "writes paper/report-b.md from the published files of stage 7 and the sources")
rep(f, "'paper/changes-stage6-wording.md', 'paper/reformulations.md'", "'paper/changes-stage6-wording.md', 'paper/changes-stage7-wording.md', 'paper/reformulations.md'")
rep(f, "This report belongs to stage 6 of `paper/`, which is stage 5 with the reports that arrived after it worked in;", "This report belongs to stage 7 of `paper/`, which is stage 6 with two reports that arrived after it worked in;")
rep(f, "these two programs have each been read by the author of the other, against the definition of the search (19 November 2026), and by no further agent;",
       "these two programs have each been read by the author of the other, against the definition of the search (19 November 2026), and by no further agent; each has an audit of its integer ranges and of its degenerate inputs by its author, and neither of these two audits has a second reader;")
rep(f, "Places are lines of the source files of stage 6.", "Places are lines of the source files of stage 7.")
# ---- README.txt
f = 'README.txt'
rep(f, "Stage 6 of 19 November 2026 (stage 5 with the reports that arrived after it worked in).", "Stage 7 of 19 November 2026 (stage 6 with two reports that arrived after it worked in).")
rep(f, "                      writes changes-stage6-wording.md (old and new wording against the sources of stage 5).\n",
       "                      writes changes-stage6-wording.md (old and new wording against the sources of stage 5);\n                      its Section 10 (stage 7) by checks/mk_changes7.py from checks/changes-stage7-base.md, which also\n                      writes changes-stage7-wording.md (old and new wording against the sources of stage 6).\n")
rep(f, "              X.stage4.diff: against stage 4; X.stage5.diff: against stage 5)", "              X.stage4.diff: against stage 4; X.stage5.diff: against stage 5; X.stage6.diff: against stage 6)")
rep(f, "  changes.md, changes-stage4-wording.md, changes-stage5-wording.md, changes-stage6-wording.md, reformulations.md,\n",
       "  changes.md, changes-stage4-wording.md, changes-stage5-wording.md, changes-stage6-wording.md,\n  changes-stage7-wording.md, reformulations.md,\n")
print('upd_main90 applied')
