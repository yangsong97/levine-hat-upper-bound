#!/usr/bin/env python3
# upd_main114.py : stage 9, part 7: three corrections of wording in the new text, found by the author when it read the record
# of the changed paragraphs: when the two files of the record of the release had been replaced (Section 9.1 and the box of the
# title page), and a pronoun in the box.
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
rep('s9-status.tex', r"(The two files had been replaced after the stage was closed; by the check, the numbers that the paper quoted stood in the new files as well.)",
    r"(The release agent had replaced the two files after the author of the paper had read them and before the stage was published; by the check, the numbers that the paper quoted stood in the new files as well.)")
rep('main.tex', r"printed the sha256 of two files of the record of the release, which were replaced afterwards; they now name",
    r"printed the sha256 of two files of the record of the release, which had been replaced before the stage was published; they now name")
rep('main.tex', r"gives the old and the new wording of each changed paragraph; its Sections 7 to 11 and the files \file{paper/changes-stage4-wording.md}",
    r"gives the old and the new wording of each changed paragraph; Sections 7 to 11 of the first file and the files \file{paper/changes-stage4-wording.md}")
for f, s in buf.items(): open(P + f, 'w').write(s)
print('written', sorted(buf))
