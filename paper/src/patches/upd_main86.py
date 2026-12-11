#!/usr/bin/env python3
# upd_main86.py : stage 6: checks/mk_report_b_parts.py and checks/mk_report_b.py adapted
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    buf[f] = s.replace(old, new)
F = 'checks/mk_report_b_parts.py'
rep(F, "writes /tmp/report_b_pdf.txt and checks/report-b-tail.md for stage 5 (run", "writes /tmp/report_b_pdf.txt, /tmp/build6.txt and checks/report-b-tail.md for stage 6 (run")
rep(F, 't = "`paper/hat-game-bound.pdf`, stage 5: **%d pages**;', 't = "`paper/hat-game-bound.pdf`, stage 6: **%d pages**;')
rep(F, "`checks/fill_status.py`: the 19 sentences that Section 9 quotes from caveat (xi) stand in `STATUS.md`, version %s (read at %s UTC, sha256 %s); `checks/stmt_diff.py` against stage 4, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 8).",
       "`checks/fill_status.py`: the 27 sentences that Section 9 quotes from caveat (xi) stand in `STATUS.md`, version %s (read at %s UTC, sha256 %s); `checks/stmt_diff.py` against stage 5, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 9).")
rep(F, "open('/tmp/build5.txt', 'w')", "open('/tmp/build6.txt', 'w')")
rep(F, "`stmt_diff.py` against stage 4: 0 environments with a changed text.'", "`stmt_diff.py` against stage 5: 0 environments with a changed text.'")
rep(F, "By a message of the orchestrator of 19 November 2026 the citation [Y] and the wording on that repository were not changed in stage 4, and by its order for stage 5 they stay as they are: the naming waits for a decision of the person who started the project.",
       "By a message of the orchestrator of 19 November 2026 the citation [Y] and the wording on that repository were not changed in stage 4, and by its orders for stages 5 and 6 they stay as they are: the naming waits for a decision of the person who started the project.")
rep(F, "In stage 5 one sentence was added to the first paragraph of Section 11: it names version 6 and says that the section does not yet follow its Section 1.6.",
       "In stage 5 one sentence was added to the first paragraph of Section 11: it names version 6 and says that the section does not yet follow its Section 1.6. Stage 6 changes nothing in Section 11.")
rep(F, "They are left as they are. The lines are those of the sources of stage 5.", "They are left as they are. The lines are those of the sources of stage 6.")
rep(F, "- No report of a second agent on stage 5 exists. Stage 5 is stage 4 with the changes of `paper/changes.md`, Section 8; no numbered statement and no proof is among them (computed), and `paper/changes-stage5-wording.md` has the old and the new wording of every changed paragraph.",
       "- Verifier 2 has made a short check of stage 5 (`verification2/paper-stage5-check.md`): by its own comparison of the sources no statement and no proof changed against stage 4. No report of a second agent on stage 6 exists. Stage 6 is stage 5 with the changes of `paper/changes.md`, Section 9; no numbered statement and no proof is among them (computed), and `paper/changes-stage6-wording.md` has the old and the new wording of every changed paragraph.")
rep(F, "- What is missing for the bound as a whole is Section 9.7 of the paper; nothing of it is closed by this stage except the first reading of the proof of $\\\\max H_4=\\\\frac{57}{160}$ by a second agent.",
       "- The reading of the two checkers of the 1,306 trees against the written rules by the structure agent (new in stage 6) has no second reader for its Proposition T and its Lemma 5. The two search programs for $\\\\max H_4$ of 19 November have each been read by the author of the other and by no further agent.\n- What is missing for the bound as a whole is Section 9.7 of the paper. Closed since stage 5: the reading of the two checkers of the 1,306 trees against the written rules by a second agent, which the paper had listed as open.")
F = 'checks/mk_report_b.py'
rep(F, "# mk_report_b.py HH:MM : writes paper/report-b.md from the published files of stage 5 and the sources", "# mk_report_b.py HH:MM : writes paper/report-b.md from the published files of stage 6 and the sources")
rep(F, "'paper/changes-stage5-wording.md', 'paper/reformulations.md',", "'paper/changes-stage5-wording.md', 'paper/changes-stage6-wording.md', 'paper/reformulations.md',")
rep(F, "This report belongs to stage 5 of `paper/`, which is stage 4 with the reports on stage 4 worked in; every part of the paper is released.", "This report belongs to stage 6 of `paper/`, which is stage 5 with the reports that arrived after it worked in; every part of the paper is released.")
rep(F, "What is missing for that input now, in the words of Section 9 of the paper: no agent other than their authors has read these two programs;", "What is missing for that input now, in the words of Section 9 of the paper: these two programs have each been read by the author of the other, against the definition of the search (19 November 2026), and by no further agent;")
rep(F, "Places are lines of the source files of stage 5.", "Places are lines of the source files of stage 6.")
for f, s in buf.items():
    open(P + f, 'w').write(s)
print('ok', list(buf))
