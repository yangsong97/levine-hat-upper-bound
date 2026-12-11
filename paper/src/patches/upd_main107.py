#!/usr/bin/env python3
# upd_main107.py : stage 8, part 6: the count of the identifiers that are replaced when the archive is packed, in the
# record of the stage, is completed by the two files that are new in the archive.
P = '/home/factory-user/work/hats/paper/'
f = 'checks/changes-stage8-base.md'
s = open(P + f).read()
old = "and nothing else is changed in them: {IDREC}. `paper/changes-stage8-wording.md` shows"
new = "and nothing else is changed in them: {IDREC}; and two more in files that are new in this archive, one in the diff of Appendix J against stage 7 and one in the patch `upd_main97.py` of 19 November 2026. That makes 24 replacements in 20 files (the program that packs the archive prints the count and stops if a file of the archive still contains an identifier). `paper/changes-stage8-wording.md` shows"
assert s.count(old) == 1
open(P + f, 'w').write(s.replace(old, new))
print('written', f)
