#!/usr/bin/env python3
# upd_main108.py : stage 9, part 1: the programs of the record and of report (b) are adapted to the stage (diff base: the
# sources of stage 8), README.txt, the date line of the title page.  No text of the paper is changed by this program
# except the date line.
import re, os
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)

# ---------------------------------------------------------------- checks/mk_changes9.py (from mk_changes8.py)
s = get('checks/mk_changes8.py')
def sub(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (s.count(old), old[:90]); s = s.replace(old, new)
sub("# checks/mk_changes8.py HH:MM : stage 8.  Writes changes-stage8-wording.md (old and new wording of every paragraph changed since\n# stage 7, by checks/sdiff.py) and checks/changes-stage8.md (Section 11 of paper/changes.md) from checks/changes-stage8-base.md.\n# The line of the final build is read from /tmp/build8.txt.",
    "# checks/mk_changes9.py HH:MM : stage 9.  Writes changes-stage9-wording.md (old and new wording of every paragraph changed since\n# stage 8, by checks/sdiff.py) and checks/changes-stage9.md (Section 12 of paper/changes.md) from checks/changes-stage9-base.md.\n# The line of the final build is read from /tmp/build9.txt.")
sub("OLD = '../paper-stage7-full'", "OLD = '../paper-stage8-full'")
i = s.index("out = ['# Stage 8: old and new wording"); j = s.index("rows = []\n")
s = s[:i] + "out = ['# Stage 9: old and new wording of every paragraph changed since stage 8', '',\n       'Owner: reductions agent. Generated %s UTC, %s, by `checks/mk_changes9.py` with `checks/sdiff.py`, from the sources of stage 9 against the sources of stage 8 (`paper/paper-src.zip` of stage 8, sha256 7e72e04208c980510cf86e6486831c75b1800bcee21aa4283117b8202c2749f1). `paper/changes.md`, Section 12, says why each place was changed. Appendix J is generated from the six templates `checks/aJ-tpl-0.tex` to `checks/aJ-tpl-5.tex` of the source archive, and its changes are shown in the templates; the rows of its tables of files are not sentences and are listed as changed lines. No numbered statement and no proof is among the changed paragraphs (`checks/stmt_diff.py`). Sub-agent task: none.' % (T, D), '']\n" + s[j:]
sub("wtxt = '\\n'.join(out) + '\\n'; nmask = len(UU.findall(wtxt)); assert nmask == 1, nmask\nopen('changes-stage8-wording.md', 'w').write(UU.sub('[identifier of the session]', wtxt))",
    "wtxt = '\\n'.join(out) + '\\n'; assert not UU.findall(wtxt)\nopen('changes-stage9-wording.md', 'w').write(wtxt)")
sub("only in stage 7: %d; only in stage 8: %d;", "only in stage 8: %d; only in stage 9: %d;")
i = s.index("# identifiers in the diffs and patches that the archive takes over"); j = s.index("base = open('checks/changes-stage8-base.md').read()")
s = s[:i] + ("same = open('../paper-stage8-full/artifacts.sha256').read() == open('artifacts.sha256').read() and open('../paper-stage8-full/artifacts-members.sha256').read() == open('artifacts-members.sha256').read()\n"
             "mansame = ('The two manifests are, byte for byte, those of stage 8 (computed).' if same else 'The manifests differ from those of stage 8 (computed): %s lines of files now.' % mm.group(1))\n") + s[j:]
sub("base = open('checks/changes-stage8-base.md').read()", "base = open('checks/changes-stage9-base.md').read()")
sub("open('/tmp/build8.txt').read().strip()", "open('/tmp/build9.txt').read().strip()")
sub("('{DOCROWS}', str(docrows)), ('{IDREC}', idrec), ('{MANSAME}', mansame)):", "('{DOCROWS}', str(docrows)), ('{MANSAME}', mansame)):")
sub("open('checks/changes-stage8.md', 'w').write(base)", "open('checks/changes-stage9.md', 'w').write(base)")
sub("print('changes-stage8-wording.md', os.path.getsize('changes-stage8-wording.md'), 'bytes;', 'checks/changes-stage8.md', os.path.getsize('checks/changes-stage8.md'), 'bytes;', stmt)",
    "print('changes-stage9-wording.md', os.path.getsize('changes-stage9-wording.md'), 'bytes;', 'checks/changes-stage9.md', os.path.getsize('checks/changes-stage9.md'), 'bytes;', stmt)")
assert 'stage8' not in s.replace('paper-stage8-full', '') and 'build8' not in s, [l for l in s.split('\n') if 'stage8' in l.replace('paper-stage8-full', '')]
buf['checks/mk_changes9.py'] = s

# ---------------------------------------------------------------- checks/mk_changes.py
f = 'checks/mk_changes.py'
rep(f, "# Changes of the paper, stage by stage (stage 1 to stage 8)", "# Changes of the paper, stage by stage (stage 1 to stage 9)")
rep(f, "out.append(open(P+'checks/changes-stage8.md').read())", "out.append(open(P+'checks/changes-stage8.md').read())\nout.append(open(P+'checks/changes-stage9.md').read())")

# ---------------------------------------------------------------- checks/mk_report_b_parts.py, checks/mk_report_b.py
f = 'checks/mk_report_b_parts.py'
rep(f, "writes /tmp/report_b_pdf.txt, /tmp/build8.txt and checks/report-b-tail.md for stage 8", "writes /tmp/report_b_pdf.txt, /tmp/build9.txt and checks/report-b-tail.md for stage 9")
rep(f, 't = "`paper/hat-game-bound.pdf`, stage 8: **%d pages**;', 't = "`paper/hat-game-bound.pdf`, stage 9: **%d pages**;')
rep(f, "`checks/stmt_diff.py` against stage 7, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 11).", "`checks/stmt_diff.py` against stage 8, all source files: no numbered statement and no proof differs (`paper/changes.md`, Section 12; for stage 8 against stage 7 see its Section 11).")
rep(f, "open('/tmp/build8.txt', 'w')", "open('/tmp/build9.txt', 'w')")
rep(f, "`stmt_diff.py` against stage 7: 0 environments with a changed text.'", "`stmt_diff.py` against stage 8: 0 environments with a changed text.'")
rep(f, "The lines are those of the sources of stage 8.\n\n| place (source, line) | stage 7 | stage 8 |", "The lines are those of the sources of stage 9.\n\n| place (source, line) | stage 7 | stage 8 and stage 9 |")
f = 'checks/mk_report_b.py'
rep(f, "writes paper/report-b.md from the published files of stage 8 and the sources", "writes paper/report-b.md from the published files of stage 9 and the sources")
rep(f, "'paper/changes-stage8-wording.md', 'paper/reformulations.md',", "'paper/changes-stage8-wording.md', 'paper/changes-stage9-wording.md', 'paper/reformulations.md',")
rep(f, "This report belongs to stage 8 of `paper/`, which is stage 7 with the short check of that stage by Verifier 2 worked in and with the changes for the public release of the proofs and programs (10 December 2026); every part of the paper is released. No sub-agent task was used for this stage.",
    "This report belongs to stage 9 of `paper/`, which is stage 8 with the check of that stage by Verifier 2 worked in; stage 8 was stage 7 with the short check of that stage by Verifier 2 worked in and with the changes for the public release of the proofs and programs (10 December 2026). Every part of the paper is released. No sub-agent task was used for stages 8 and 9.")
rep(f, "Places are lines of the source files of stage 8.", "Places are lines of the source files of stage 9.")

# ---------------------------------------------------------------- README.txt
f = 'README.txt'
s = get(f)
i = s.index("Stage 8 of 10 December 2026"); j = s.index("Author: reductions agent of the project.")
buf[f] = s[:i] + "Stage 9 of December 2026 (stage 8 with Verifier 2's check of that stage worked in; stage 8 was stage 7 with\nVerifier 2's short check of that stage worked in and with the changes for the public release of the proofs and\nprograms). " + s[j:]
rep(f, "                      writes changes-stage8-wording.md (old and new wording against the sources of stage 7).\n",
    "                      writes changes-stage8-wording.md (old and new wording against the sources of stage 7);\n"
    "                      its Section 12 (stage 9) by checks/mk_changes9.py from checks/changes-stage9-base.md, which also\n"
    "                      writes changes-stage9-wording.md (old and new wording against the sources of stage 8).\n")
rep(f, "              X.stage7.diff: against stage 7)", "              X.stage7.diff: against stage 7; X.stage8.diff: against stage 8)")
rep(f, "  changes-stage7-wording.md, changes-stage8-wording.md, reformulations.md,", "  changes-stage7-wording.md, changes-stage8-wording.md, changes-stage9-wording.md, reformulations.md,")

for f, s in buf.items():
    if f == 'checks/mk_changes8.py': continue        # unchanged; only read
    open(P + f, 'w').write(s)
print('written', sorted(k for k in buf if k != 'checks/mk_changes8.py'))
