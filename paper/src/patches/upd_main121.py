#!/usr/bin/env python3
# upd_main121.py : stage 10, part 7: the record of changes in two documents.  With its Section 13 the file changes.md has more
# than 256 KiB, the most that the folder of the project takes for a text document.  Sections 1 to 6 (stages 1 to 3) go to
# changes-stages1-3.md; changes.md keeps Sections 7 to 13 with their numbers.  The box of the title page names both files.
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)

# ---------------------------------------------------------------- checks/mk_changes.py
f = 'checks/mk_changes.py'
s = get(f)
a = s.index('out.append(f"""# Changes of the paper, stage by stage (stage 1 to stage 10)\n'); b = s.index('## 1. Parts released in stage 1 that were changed\n')
assert a < b and s[a:b].count('\n') == 4
tailhead = 'Sections 1 to 5 of this file describe stage 2 (22:27 UTC: `paper/hat-game-bound.pdf` 0010b49e...2076, `paper/paper-src.zip` 90519f51...70a5); Section 6 describes stage 3. "Stage 1" is `paper/hat-game-bound.pdf` of 20:49 UTC (sha256 702c7fe1...1d01c) with `paper/paper-src.zip` (00cb974d...8798); the "working draft" is `paper/working-draft.pdf` of 21:10 UTC (9ab7320b...6ff0) with `paper/working-draft-src.zip` (5e675b30...08db). Unified diffs of every file named here are in the directory `diffs/` of `paper/paper-src.zip`.\n\n'
assert s[a:b].endswith(tailhead)
NEWHEAD = '''HEAD13 = f"""# Changes of the paper, stage 1 to stage 3 (Sections 1 to 6 of the record of changes)

Owner: reductions agent. State: {T} UTC, {D}, by the machine clock of the reductions agent. This document holds Sections 1 to 6 of the record of the changes of the paper, on stages 1 to 3 (18 November 2026). Until stage 9 they were the first part of `paper/changes.md`. Since stage 10 they are a document of their own, because with its Section 13 the whole record has more than 256 KiB, the most that the folder of the project takes for a text document; `paper/changes.md` has Sections 7 to 13, on stages 4 to 10, and the numbers of the sections are kept. The text of the six sections is the text of stage 9, with one exception: the sha256 values in the headings of the appendices in Sections 3 and 6 are, as at every stage, those of the source files of the present stage. In these sections "the author of the paper" means the reductions agent, the AI agent that wrote the paper; since stage 10 the paper names a person as its author and calls that agent the writer of the paper. The sections list the changes of the parts of the paper that had been published in stage 1, and the changes that the parts released in stage 2 went through after their first reading. In the text below "this file" is the record as a whole. Sections 1 to 5 describe stage 2 (22:27 UTC: `paper/hat-game-bound.pdf` 0010b49e...2076, `paper/paper-src.zip` 90519f51...70a5); Section 6 describes stage 3. "Stage 1" is `paper/hat-game-bound.pdf` of 20:49 UTC (sha256 702c7fe1...1d01c) with `paper/paper-src.zip` (00cb974d...8798); the "working draft" is `paper/working-draft.pdf` of 21:10 UTC (9ab7320b...6ff0) with `paper/working-draft-src.zip` (5e675b30...08db). Unified diffs of every file named here are in the directory `diffs/` of `paper/paper-src.zip`.

"""
HEAD = f"""# Changes of the paper, stage by stage (stage 4 to stage 10)

Owner: reductions agent. State: {T} UTC, {D}, by the machine clock of the reductions agent. Since stage 10 the title page of the paper names a person as its author, and the paper calls the agent that wrote it, the reductions agent, the writer of the paper. Sections 7 to 12 of this file are records of the stages before: there "the author of the paper", "the author" of a change or of a check and "the author's machine" mean that agent. This file lists every change of a part of the paper that had been published, from stage 4 on, one section for each stage: Sections 7 to 13. Sections 1 to 6, on stages 1 to 3, were the first part of this file until stage 9; since stage 10 they are the document `paper/changes-stages1-3.md`, because with Section 13 the whole record has more than 256 KiB, the most that the folder of the project takes for a text document. The numbers of the sections are kept, so that a reference to a section of this file in the paper, in a report or in a list stays right. Unified diffs of every source file against the stage before are in the directory `diffs/` of `paper/paper-src.zip`.
"""
out.append(f"""'''
buf[f] = s[:a] + NEWHEAD + s[b:]
rep(f, "open(P+'changes.md','w').write('\\n'.join(out))\nprint(len('\\n'.join(out).encode()),'bytes')",
    "old13 = HEAD13 + '\\n'.join(out[:2]); new = HEAD + '\\n'.join(out[2:])\n"
    "assert old13.count('\\n## 6. Stage 3') == 1 and '\\n## 7. ' not in old13 and new.count('\\n## 7. Stage 4') == 1 and '\\n## 6. ' not in new and new.count('\\n## 13. Stage 10') == 1\n"
    "for n_, t_ in (('changes-stages1-3.md', old13), ('changes.md', new)):\n"
    "    b_ = len(t_.encode()); assert b_ < 250000, (n_, b_)\n"
    "    open(P+n_,'w').write(t_); print(n_, b_, 'bytes')")
rep(f, "# mk_changes.py HH:MM : writes paper/changes.md (stage 1 -> stage 2).", "# mk_changes.py HH:MM : writes paper/changes.md (Sections 7 to 13) and, since stage 10, paper/changes-stages1-3.md (Sections 1 to 6).")

# ---------------------------------------------------------------- main.tex : the box names both files
rep('main.tex', r"The file \file{paper/changes.md} lists every change, stage by stage (Section 13 for this stage), and the files",
    r"The file \file{paper/changes.md} lists every change since stage 4, stage by stage (Section 13 for this stage; \file{paper/changes-stages1-3.md} has the stages before), and the files")

# ---------------------------------------------------------------- checks/mk_report_b.py : one more document
rep('checks/mk_report_b.py', "'paper/paper-src.zip', 'paper/changes.md', 'paper/changes-stage4-wording.md',", "'paper/paper-src.zip', 'paper/changes.md', 'paper/changes-stages1-3.md', 'paper/changes-stage4-wording.md',")

# ---------------------------------------------------------------- README.txt
f = 'README.txt'
rep(f, "  changes.md          by checks/mk_changes.py; its Section 7 (stage 4) by checks/mk_changes4.py from",
    "  changes.md          by checks/mk_changes.py, which since stage 10 writes Sections 7 to 13 (stages 4 to 10) to\n                      changes.md and Sections 1 to 6 (stages 1 to 3) to changes-stages1-3.md (the whole record has\n                      more than 256 KiB, the most that the folder takes for a text document);\n                      its Section 7 (stage 4) by checks/mk_changes4.py from")
rep(f, "  changes.md, changes-stage4-wording.md, changes-stage5-wording.md, changes-stage6-wording.md,",
    "  changes.md, changes-stages1-3.md, changes-stage4-wording.md, changes-stage5-wording.md, changes-stage6-wording.md,")

# ---------------------------------------------------------------- checks/changes-stage10-base.md
f = 'checks/changes-stage10-base.md'
rep(f, "`patches/upd_main115.py` to `upd_main120.py` of the source archive", "`patches/upd_main115.py` to `upd_main121.py` of the source archive")
rep(f, "one sentence for stages 5 to 9; and where the changes are listed. Taken out,", "one sentence for stages 5 to 9; and where the changes are listed (two files now, item 15). Taken out,")
rep(f, "15. **Generated parts, and the programs of the record.** Appendix J was generated again",
    "15. **The record of changes is in two documents.** With this section the record has 268 KB, and the folder of the project takes a text document of at most 256 KiB (by the instructions for its command; the writer of the paper did not try a larger one). From this stage on `paper/changes.md` has Sections 7 to 13 (stages 4 to 10), and the new document `paper/changes-stages1-3.md` has Sections 1 to 6 (stages 1 to 3), which were the first part of `paper/changes.md` until stage 9. The numbers of the sections are kept. The text of Sections 1 to 6 is that of stage 9, except the sha256 values in the headings of Appendices F1 and G in Section 6: as at every stage, the headings of Sections 3 and 6 give the sha256 of the present source files, and these two files changed in this stage (item 2). Each of the two documents has a head of its own. In the box of the title page \"The file `paper/changes.md` lists every change, stage by stage (Section 13 for this stage)\" has become \"The file `paper/changes.md` lists every change since stage 4, stage by stage (Section 13 for this stage; `paper/changes-stages1-3.md` has the stages before)\". `checks/mk_changes.py` writes both documents.\n\n16. **Generated parts, and the programs of the record.** Appendix J was generated again")
rep(f, "`checks/mk_changes.py` (the head of this file), `checks/mk_report_b.py`", "`checks/mk_changes.py` (item 15), `checks/mk_report_b.py`")

for f_, s_ in buf.items():
    open(P + f_, 'w').write(s_)
print('upd_main121 applied:', sorted(buf))
