#!/usr/bin/env python3
# upd_main115.py : stage 10, part 1: the programs of the record and of report (b) are adapted to the stage (diff base: the
# sources of stage 9), README.txt.  No text of the paper is changed by this program.
import re, os
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)

# ---------------------------------------------------------------- checks/mk_changes10.py (from mk_changes9.py)
s = get('checks/mk_changes9.py')
def sub(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (s.count(old), old[:90]); s = s.replace(old, new)
sub("# checks/mk_changes9.py HH:MM : stage 9.  Writes changes-stage9-wording.md (old and new wording of every paragraph changed since\n# stage 8, by checks/sdiff.py) and checks/changes-stage9.md (Section 12 of paper/changes.md) from checks/changes-stage9-base.md.\n# The line of the final build is read from /tmp/build9.txt.",
    "# checks/mk_changes10.py HH:MM : stage 10.  Writes changes-stage10-wording.md (old and new wording of every paragraph changed since\n# stage 9, by checks/sdiff.py) and checks/changes-stage10.md (Section 13 of paper/changes.md) from checks/changes-stage10-base.md.\n# The line of the final build is read from /tmp/build10.txt.")
sub("OLD = '../paper-stage8-full'", "OLD = '../paper-stage9-full'")
i = s.index("out = ['# Stage 9: old and new wording"); j = s.index("rows = []\n")
s = s[:i] + "out = ['# Stage 10: old and new wording of every paragraph changed since stage 9', '',\n       'Owner: reductions agent. Generated %s UTC, %s, by `checks/mk_changes10.py` with `checks/sdiff.py`, from the sources of stage 10 against the sources of stage 9 (`paper/paper-src.zip` of stage 9, sha256 d1ca21357fe91ca021c43ac65a7a68510066e6dff29f4e210ef0bbbb17247c97). `paper/changes.md`, Section 13, says why each place was changed. Appendix J is generated from the six templates `checks/aJ-tpl-0.tex` to `checks/aJ-tpl-5.tex` of the source archive, and its changes are shown in the templates; the rows of its tables of files are not sentences and are listed as changed lines. No numbered statement and no proof is among the changed paragraphs (`checks/stmt_diff.py`). Sub-agent task: none.' % (T, D), '']\n" + s[j:]
sub("open('changes-stage9-wording.md', 'w').write(wtxt)", "open('changes-stage10-wording.md', 'w').write(wtxt)")
sub("only in stage 8: %d; only in stage 9: %d;", "only in stage 9: %d; only in stage 10: %d;")
sub("same = open('../paper-stage8-full/artifacts.sha256').read() == open('artifacts.sha256').read() and open('../paper-stage8-full/artifacts-members.sha256').read() == open('artifacts-members.sha256').read()",
    "same = open('../paper-stage9-full/artifacts.sha256').read() == open('artifacts.sha256').read() and open('../paper-stage9-full/artifacts-members.sha256').read() == open('artifacts-members.sha256').read()")
sub("mansame = ('The two manifests are, byte for byte, those of stage 8 (computed).' if same else 'The manifests differ from those of stage 8 (computed): %s lines of files now.' % mm.group(1))",
    "mansame = ('The two manifests are, byte for byte, those of stage 9 (computed).' if same else 'The manifests differ from those of stage 9 (computed): %s lines of files now.' % mm.group(1))")
sub("base = open('checks/changes-stage9-base.md').read()", "base = open('checks/changes-stage10-base.md').read()")
sub("open('/tmp/build9.txt').read().strip()", "open('/tmp/build10.txt').read().strip()")
sub("open('checks/changes-stage9.md', 'w').write(base)", "open('checks/changes-stage10.md', 'w').write(base)")
sub("print('changes-stage9-wording.md', os.path.getsize('changes-stage9-wording.md'), 'bytes;', 'checks/changes-stage9.md', os.path.getsize('checks/changes-stage9.md'), 'bytes;', stmt)",
    "print('changes-stage10-wording.md', os.path.getsize('changes-stage10-wording.md'), 'bytes;', 'checks/changes-stage10.md', os.path.getsize('checks/changes-stage10.md'), 'bytes;', stmt)")
assert 'stage8' not in s and 'build9' not in s and 'stage9' not in s.replace('paper-stage9-full', ''), [l[:120] for l in s.split('\n') if 'stage8' in l or 'stage9' in l.replace('paper-stage9-full', '')]
buf['checks/mk_changes10.py'] = s

# ---------------------------------------------------------------- checks/mk_changes.py
f = 'checks/mk_changes.py'
rep(f, "# Changes of the paper, stage by stage (stage 1 to stage 9)", "# Changes of the paper, stage by stage (stage 1 to stage 10)")
rep(f, "out.append(open(P+'checks/changes-stage9.md').read())", "out.append(open(P+'checks/changes-stage9.md').read())\nout.append(open(P+'checks/changes-stage10.md').read())")

# ---------------------------------------------------------------- checks/mk_report_b_parts.py, checks/mk_report_b.py
f = 'checks/mk_report_b_parts.py'
rep(f, "writes /tmp/report_b_pdf.txt, /tmp/build9.txt and checks/report-b-tail.md for stage 9", "writes /tmp/report_b_pdf.txt, /tmp/build10.txt and checks/report-b-tail.md for stage 10")
rep(f, 't = "`paper/hat-game-bound.pdf`, stage 9: **%d pages**;', 't = "`paper/hat-game-bound.pdf`, stage 10: **%d pages**;')
rep(f, "`checks/stmt_diff.py` against stage 8, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 12; for stage 8 against stage 7 see its Section 11).",
    "`checks/stmt_diff.py` against stage 9, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 13; for stage 9 against stage 8 see its Section 12, for stage 8 against stage 7 its Section 11).")
rep(f, "open('/tmp/build9.txt', 'w')", "open('/tmp/build10.txt', 'w')")
rep(f, "`stmt_diff.py` against stage 8: 0 environments with a changed text.'", "`stmt_diff.py` against stage 9: 0 environments with a changed text.'")
rep(f, "The lines are those of the sources of stage 9.", "The lines are those of the sources of stage 10.")
rep(f, "| place (source, line) | stage 7 | stage 8, and stage 9 where it differs |", "| place (source, line) | stage 7 | stage 8, and stage 9 where it differs (stage 10 as stage 9) |")
f = 'checks/mk_report_b.py'
rep(f, "writes paper/report-b.md from the published files of stage 9 and the sources", "writes paper/report-b.md from the published files of stage 10 and the sources")
rep(f, "'paper/changes-stage8-wording.md', 'paper/changes-stage9-wording.md', 'paper/reformulations.md',", "'paper/changes-stage8-wording.md', 'paper/changes-stage9-wording.md', 'paper/changes-stage10-wording.md', 'paper/reformulations.md',")
rep(f, "This report belongs to stage 9 of `paper/`, which is stage 8 with the check of that stage by Verifier 2 worked in; stage 8 was stage 7 with the short check of that stage by Verifier 2 worked in and with the changes for the public release of the proofs and programs (10 December 2026). Every part of the paper is released. No sub-agent task was used for stages 8 and 9.",
    "This report belongs to stage 10 of `paper/`, the version for the public release, which is stage 9 with the check of that stage by Verifier 2 worked in; stage 9 was stage 8 with the check of that stage worked in, and stage 8 was stage 7 with the short check of that stage worked in and with the changes for the public release of the proofs and programs (10 December 2026). Every part of the paper is released. No sub-agent task was used for stages 8, 9 and 10.")
rep(f, "Places are lines of the source files of stage 9.", "Places are lines of the source files of stage 10.")

# ---------------------------------------------------------------- README.txt
f = 'README.txt'
s = get(f)
i = s.index("Stage 9 of "); j = s.index("Author: reductions agent of the project.")
buf[f] = s[:i] + "Stage 10 of December 2026 (the version for the public release: stage 9 with Verifier 2's check of that stage\nworked in; stage 9 was stage 8 with the check of that stage worked in; stage 8 was stage 7 with Verifier 2's short\ncheck of that stage worked in and with the changes for the public release of the proofs and programs). " + s[j:]
rep(f, "                      writes changes-stage9-wording.md (old and new wording against the sources of stage 8).\n",
    "                      writes changes-stage9-wording.md (old and new wording against the sources of stage 8);\n"
    "                      its Section 13 (stage 10) by checks/mk_changes10.py from checks/changes-stage10-base.md, which\n"
    "                      also writes changes-stage10-wording.md (old and new wording against the sources of stage 9).\n")
rep(f, "              X.stage7.diff: against stage 7; X.stage8.diff: against stage 8)", "              X.stage7.diff: against stage 7; X.stage8.diff: against stage 8; X.stage9.diff: against stage 9)")
rep(f, "  changes-stage7-wording.md, changes-stage8-wording.md, changes-stage9-wording.md, reformulations.md,", "  changes-stage7-wording.md, changes-stage8-wording.md, changes-stage9-wording.md, changes-stage10-wording.md,\n  reformulations.md,")

for f, s in buf.items():
    if f == 'checks/mk_changes9.py': continue        # unchanged; only read
    open(P + f, 'w').write(s)
print('written', sorted(k for k in buf if k != 'checks/mk_changes9.py'))
