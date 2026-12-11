#!/usr/bin/env python3
# upd_main125.py : stage 11, part 4: the programs of the record for stage 11 (checks/mk_changes11.py from checks/mk_changes10.py,
# checks/mk_changes.py, checks/mk_report_b.py, checks/mk_report_b_parts.py) and README.txt.
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)

# ---------------------------------------------------------------- checks/mk_changes11.py
s = open(P + 'checks/mk_changes10.py').read()
for a, b in (('stage 10', 'stage \x0011'), ('Stage 10', 'Stage \x0011'), ('stage10', 'stage\x0011'), ('changes10', 'changes\x0011'), ('build10', 'build\x0011'),
             ('stage 9', 'stage 10'), ('Stage 9', 'Stage 10'), ('stage9', 'stage10'), ('\x00', ''), ('Section 13', 'Section 14')):
    assert a in s or a in ('Stage 9', '\x00'), a
    s = s.replace(a, b)
old = "OLD = '../paper-stage10-full'"; assert s.count(old) == 1
s = s.replace(old, "OLD = '../paper-stage10-base11'   # the sources of stage 10 with one phrase of Section 10 in its new wording (Section 14 of changes.md, item 6)")
old = "sha256 d1ca21357fe91ca021c43ac65a7a68510066e6dff29f4e210ef0bbbb17247c97). `paper/changes.md`, Section 14, says why each place was changed."; assert s.count(old) == 1
s = s.replace(old, "sha256 0fbcf1fa6bf716ff4ef2187bba1942026ca3800e5f6084c8fcd59c255eedc07d; in the diff base one phrase of Section 10, the reason of exception (e), stands in its new wording, by `paper/changes.md`, Section 14, item 6). `paper/changes.md`, Section 14, says why each place was changed.")
assert s.count("../paper-stage10-full/artifacts") == 2 and 'paper-stage9' not in s and 'stage 9' not in s
buf['checks/mk_changes11.py'] = s

# ---------------------------------------------------------------- checks/mk_changes.py
f = 'checks/mk_changes.py'
rep(f, "# Changes of the paper, stage by stage (stage 4 to stage 10)", "# Changes of the paper, stage by stage (stage 4 to stage 11)")
rep(f, "from stage 4 on, one section for each stage: Sections 7 to 13.", "from stage 4 on, one section for each stage: Sections 7 to 14.")
rep(f, "out.append(open(P+'checks/changes-stage10.md').read())", "out.append(open(P+'checks/changes-stage10.md').read())\nout.append(open(P+'checks/changes-stage11.md').read())")
rep(f, "and new.count('\\n## 13. Stage 10') == 1\n", "and new.count('\\n## 13. Stage 10') == 1 and new.count('\\n## 14. Stage 11') == 1\n")
rep(f, "for n_, t_ in (('changes-stages1-3.md', old13), ('changes.md', new)):\n    b_ = len(t_.encode()); assert b_ < 250000, (n_, b_)\n    open(P+n_,'w').write(t_); print(n_, b_, 'bytes')",
    "b_ = len(new.encode()); assert b_ < 250000, b_\nopen(P+'changes.md','w').write(new); print('changes.md', b_, 'bytes')\n"
    "# changes-stages1-3.md is the file of stage 10 and is not written again: its headings name the source files of that stage\n"
    "assert hashlib.sha256(open(P+'changes-stages1-3.md','rb').read()).hexdigest() == 'a0b39768183985dc6325718da212bf8eb11c6b29101ab35d91527432b89b6a84'\n"
    "print('changes-stages1-3.md: the file of stage 10, not written again')")
rep(f, "# mk_changes.py HH:MM : writes paper/changes.md (Sections 7 to 13) and, since stage 10, paper/changes-stages1-3.md (Sections 1 to 6).",
    "# mk_changes.py HH:MM : writes paper/changes.md (Sections 7 to 14).  paper/changes-stages1-3.md (Sections 1 to 6) was written in stage 10 and is kept.")

# ---------------------------------------------------------------- checks/mk_report_b.py
f = 'checks/mk_report_b.py'
rep(f, "# mk_report_b.py HH:MM : writes paper/report-b.md from the published files of stage 10 and the sources", "# mk_report_b.py HH:MM : writes paper/report-b.md from the published files of stage 11 and the sources")
rep(f, "'paper/changes-stage10-wording.md', 'paper/reformulations.md',", "'paper/changes-stage10-wording.md', 'paper/changes-stage11-wording.md', 'paper/reformulations.md',")
rep(f, "This report belongs to stage 10 of `paper/`, the version for the public release, which is stage 9 with the check of that stage by Verifier 2 worked in; stage 9 was",
    "This report belongs to stage 11 of `paper/`, the version for the public release, which is stage 10 with the finding and the remarks of the comparison of that stage by Verifier 2 worked in; stage 10 was stage 9 with the check of that stage by Verifier 2 worked in, with the line of authors and with the licence; stage 9 was")
rep(f, "No sub-agent task was used for stages 8, 9 and 10.", "No sub-agent task was used for stages 8 to 11.")
rep(f, "Places are lines of the source files of stage 10.", "Places are lines of the source files of stage 11.")

# ---------------------------------------------------------------- checks/mk_report_b_parts.py
f = 'checks/mk_report_b_parts.py'
rep(f, "/tmp/build10.txt and checks/report-b-tail.md for stage 10", "/tmp/build11.txt and checks/report-b-tail.md for stage 11")
rep(f, "`paper/hat-game-bound.pdf`, stage 10: **%d pages**", "`paper/hat-game-bound.pdf`, stage 11: **%d pages**")
rep(f, "`checks/stmt_diff.py` against stage 9, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 13; for stage 9 against stage 8 see its Section 12, for stage 8 against stage 7 its Section 11).",
    "`checks/stmt_diff.py` against stage 10, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 14; for stage 10 against stage 9 see its Section 13, for stage 9 against stage 8 its Section 12).")
rep(f, "open('/tmp/build10.txt', 'w')", "open('/tmp/build11.txt', 'w')")
rep(f, "`stmt_diff.py` against stage 9: 0 environments with a changed text.", "`stmt_diff.py` against stage 10: 0 environments with a changed text.")
rep(f, '''; stage 10: it is now "Its author is the author of this paper, who started and directed this project (the author\\'s own statement; Section 11)."''',
    '''; stage 10: it is now "Its author is the author of this paper, who started and directed this project (the author\\'s own statement; Section 11)."; stage 11: the bracket is "(a statement of the author of this paper; Section 11)"''')
rep(f, '''and a public record agrees with it: ...", with the same record''', '''and a public record agrees with it: ...", with the same record; stage 11: its second sentence begins "This is a statement of the author of this paper;"''')
rep(f, '| place (source, line) | stage 7 | stage 8, and stages 9 and 10 where they differ |', '| place (source, line) | stage 7 | stage 8, and stages 9 to 11 where they differ |')
rep(f, "Since stage 10 the paper calls the agent that wrote it, the reductions agent, the writer of the paper. The lines are those of the sources of stage 10.",
    "Since stage 10 the paper calls the agent that wrote it, the reductions agent, the writer of the paper. In stage 11, on finding S10-1 of the comparison of stage 10 with stage 9 by Verifier 2, the person is called \\\"the author of this paper\\\" in every place, and the words \\\"the author\\\" alone, which in many sentences still meant an AI agent as the author of a program or of a report, are reworded in every place outside a quotation; the title page and Section 9.1 state the convention (`paper/changes.md`, Section 14). The lines are those of the sources of stage 11.")
rep(f, "the folder held no newer record when stage 10 was closed. The reductions agent has not repeated the comparisons of the release agent, and a build with stage 10 will have other counts.",
    "the folder held no newer record when stage 11 was closed. The reductions agent has not repeated the comparisons of the release agent, and a build with stage 11 will have other counts.")
s = get(f)
a = s.index("- Verifier 2 has made checks of stages 5 to 9 ("); b = s.index("- Appendix B, [GAP 2] (Section 5 above)")
assert a < b and s[a:b].count('\n- ') == 0
NEWV = r"""- Verifier 2 has made checks of stages 5 to 9 (`verification2/paper-stage5-check.md` to `verification2/paper-stage9-check.md`): by its own comparisons of the sources no statement and no proof changed against stage 4. It compared stage 10 with stage 9 as well; its results reached the reductions agent through messages of the orchestrator of 10 December 2026 (no statement and no proof changed; one finding on wording, S10-1, and five remarks), and no report of that comparison was in the folder when stage 11 was closed. The paper has no report of a second agent on stage 11: Verifier 2's comparison of stage 11 with stage 10 is made after the stage is closed and is to be published beside the paper in the release (`verification2/paper-stage11-check.md`). Stage 11 is stage 10 with the changes of `paper/changes.md`, Section 14: the finding and the remarks R10-1 to R10-3 are answered. No numbered statement and no proof is among the changes (computed by the reductions agent), and `paper/changes-stage11-wording.md` has the old and the new wording of every changed paragraph. The places where the words "the author" still stand alone, all of them in quotations or where the words themselves are spoken of, are listed with their meaning in `checks/bare-author-list.txt` of the source archive; the meanings are the reading of the reductions agent, and no second agent had seen the list when the stage was closed.
"""
buf[f] = s[:a] + NEWV + s[b:]

# ---------------------------------------------------------------- README.txt
f = 'README.txt'
s = get(f)
a = s.index("Stage 10 of "); b = s.index("check of that stage worked in and with the changes for the public release of the proofs and programs).")
assert 0 < a < b
import re
m = re.match(r"Stage 10 of (\d{1,2} )?[A-Z][a-z]+ 2026 \(", s[a:]); assert m
old_head = s[a:b]
assert old_head.startswith(m.group(0) + "the version for the public release: stage 9 with Verifier 2's check of that stage")
new_head = old_head.replace(m.group(0) + "the version for the public release: stage 9 with Verifier 2's check of that stage",
    "Stage 11 of December 2026 (the version for the public release: stage 10 with the finding and the remarks of\nVerifier 2's comparison of that stage worked in; stage 10 was stage 9 with Verifier 2's check of that stage")
buf[f] = s[:a] + new_head + s[b:]
rep(f, "  changes.md          by checks/mk_changes.py, which since stage 10 writes Sections 7 to 13 (stages 4 to 10) to\n                      changes.md and Sections 1 to 6 (stages 1 to 3) to changes-stages1-3.md (the whole record has\n                      more than 256 KiB, the most that the folder takes for a text document);",
    "  changes.md          by checks/mk_changes.py, which writes Sections 7 to 14 (stages 4 to 11) to changes.md; Sections 1\n                      to 6 (stages 1 to 3) are the file changes-stages1-3.md, written in stage 10 and kept since (the\n                      whole record has more than 256 KiB, the most that the folder takes for a text document);")
rep(f, "                      also writes changes-stage10-wording.md (old and new wording against the sources of stage 9).",
    "                      also writes changes-stage10-wording.md (old and new wording against the sources of stage 9);\n                      its Section 14 (stage 11) by checks/mk_changes11.py from checks/changes-stage11-base.md, which\n                      also writes changes-stage11-wording.md (old and new wording against the sources of stage 10).")
rep(f, "  checks/d4_build_logs.py               the field \"coupled=\" in the shard logs of the three builds of the level-4 list",
    "  checks/bare_author.py [--write]       the places where \"the author\", \"the author's\" or \"the authors\" stands without \"of\"\n                                        after it, with the meaning of each from the table checks/bare-author-meanings.tsv\n                                        (output checks/bare-author-list.txt; new in stage 11)\n  checks/d4_build_logs.py               the field \"coupled=\" in the shard logs of the three builds of the level-4 list")
rep(f, "X.stage7.diff: against stage 7; X.stage8.diff: against stage 8; X.stage9.diff: against stage 9)", "X.stage7.diff: against stage 7; X.stage8.diff: against stage 8; X.stage9.diff: against stage 9;\n              X.stage10.diff: against stage 10)")
rep(f, "changes-stage7-wording.md, changes-stage8-wording.md, changes-stage9-wording.md, changes-stage10-wording.md,", "changes-stage7-wording.md, changes-stage8-wording.md, changes-stage9-wording.md, changes-stage10-wording.md,\n  changes-stage11-wording.md,")
for f_, s_ in buf.items():
    open(P + f_, 'w').write(s_)
print('upd_main125 applied:', sorted(buf))
