#!/usr/bin/env python3
# upd_main98.py : stage 8, part 2.  The programs of the record and the files of the stage: checks/changes-stage8-base.md (written from
# /tmp/changes-stage8-base.md), checks/mk_changes.py, checks/mk_report_b.py, checks/mk_report_b_parts.py, README.txt.
import shutil
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P + f).read()
    assert s.count(old) == cnt, (f, old[:90], s.count(old))
    open(P + f, 'w').write(s.replace(old, new))
shutil.copy('/tmp/changes-stage8-base.md', P + 'checks/changes-stage8-base.md')
f = 'checks/mk_changes.py'
rep(f, "# Changes of the paper, stage by stage (stage 1 to stage 7)", "# Changes of the paper, stage by stage (stage 1 to stage 8)")
rep(f, "out.append(open(P+'checks/changes-stage7.md').read())\n", "out.append(open(P+'checks/changes-stage7.md').read())\nout.append(open(P+'checks/changes-stage8.md').read())\n")
f = 'checks/mk_report_b.py'
rep(f, "from the published files of stage 7 and the sources", "from the published files of stage 8 and the sources")
rep(f, "This report belongs to stage 7 of `paper/`, which is stage 6 with four documents that arrived after it worked in;", "This report belongs to stage 8 of `paper/`, which is stage 7 with Verifier 2's short check of that stage worked in;")
rep(f, "'paper/changes-stage7-wording.md', ", "'paper/changes-stage7-wording.md', 'paper/changes-stage8-wording.md', ")
f = 'checks/mk_report_b_parts.py'
rep(f, "/tmp/build7.txt and checks/report-b-tail.md for stage 7", "/tmp/build8.txt and checks/report-b-tail.md for stage 8")
rep(f, '"`paper/hat-game-bound.pdf`, stage 7: **%d pages**', '"`paper/hat-game-bound.pdf`, stage 8: **%d pages**')
rep(f, "`checks/stmt_diff.py` against stage 6, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 10).", "`checks/stmt_diff.py` against stage 7, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 11).")
rep(f, "open('/tmp/build7.txt', 'w')", "open('/tmp/build8.txt', 'w')")
rep(f, "`stmt_diff.py` against stage 6: 0 environments with a changed text.", "`stmt_diff.py` against stage 7: 0 environments with a changed text.")
rep(f, "and by its orders for stages 5, 6 and 7 they stay as they are", "and by its orders for stages 5 to 8 they stay as they are")
rep(f, "Stages 6 and 7 change nothing in Section 11.", "Stages 6, 7 and 8 change nothing in Section 11.")
rep(f, "The lines are those of the sources of stage 7.", "The lines are those of the sources of stage 8.")
rep(f, "- Verifier 2 has made short checks of stages 5 and 6 (`verification2/paper-stage5-check.md`, `verification2/paper-stage6-check.md`): by its own comparisons of the sources no statement and no proof changed against stage 4. No report of a second agent on stage 7 exists. Stage 7 is stage 6 with the changes of `paper/changes.md`, Section 10; no numbered statement and no proof is among them (computed), and `paper/changes-stage7-wording.md` has the old and the new wording of every changed paragraph.",
       "- Verifier 2 has made short checks of stages 5, 6 and 7 (`verification2/paper-stage5-check.md`, `verification2/paper-stage6-check.md`, `verification2/paper-stage7-check.md`): by its own comparisons of the sources no statement and no proof changed against stage 4. No report of a second agent on stage 8 exists. Stage 8 is stage 7 with the changes of `paper/changes.md`, Section 11: the finding and the remark of the check of stage 7 are answered, and the check is reported. No numbered statement and no proof is among the changes (computed), and `paper/changes-stage8-wording.md` has the old and the new wording of every changed paragraph.")
rep(f, "Verifier 2 has confirmed the statement of that note on its own finding with tests of its own, in an addendum to its reading that nobody else has read.",
       "Verifier 2 has confirmed the statement of that note on its own finding with tests of its own, in an addendum to its reading that nobody else has read; the runs of its own program on changed tables that it made for its check of stage 7 (new in stage 8) have been read by nobody else either.")
f = 'README.txt'
rep(f, "                      writes changes-stage7-wording.md (old and new wording against the sources of stage 6).",
       "                      writes changes-stage7-wording.md (old and new wording against the sources of stage 6);\n                      its Section 11 (stage 8) by checks/mk_changes8.py from checks/changes-stage8-base.md, which also\n                      writes changes-stage8-wording.md (old and new wording against the sources of stage 7).")
rep(f, "  changes-stage7-wording.md, reformulations.md,", "  changes-stage7-wording.md, changes-stage8-wording.md, reformulations.md,")
print('upd_main98 applied')
