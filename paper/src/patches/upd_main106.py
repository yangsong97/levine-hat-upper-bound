#!/usr/bin/env python3
# upd_main106.py : stage 8, part 5: two places that took a fact from the folder as it is on 10 December 2026 where the
# sentence is about 18 November 2026.  (a) List of errata, no. 9: the sha256 of version 5 of the survey was computed from
# the file of the folder, which is version 7 now; it is written out.  (b) The table for Lemma S0: version 2 is of
# 18 November 2026.
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
f = 'checks/source-errata.src.md'
rep(f, "the file is version 5 since 22:41 UTC ({sha:literature/summary.md}), with the same section numbers",
    "version 5, of 22:41 UTC of the same day (6d118020ee00c478d53c85181226a6c383cdf3cf6a4e4ed83739fdf31d9ef619), has the same section numbers; the folder holds later versions since 8 December 2026, which were not compared for this list")
assert '{sha:literature/summary.md}' not in get(f)
rep(f, "changed on 10 December 2026 for the public release). Version 11 was written",
    "changed on 10 December 2026 for the public release); no. 9 (last column: version 5 of the survey is named by its sha256 and no longer as the file of the folder, which holds later versions since 8 December 2026). Version 11 was written")
rep('checks/mk_s0_table.py', "The one change against version 2 (of 19 November 2026), made for stage 8 of the paper:", "The one change against version 2 (of 18 November 2026), made for stage 8 of the paper:")
f = 'checks/changes-stage8-base.md'
rep(f, "The list of errata: no. 55 (item 11); version 11 is published with this stage for the first time.",
    "The list of errata: no. 55 (item 11), and no. 9 (last column: the list took the sha256 of version 5 of the survey from the file of the folder, which holds later versions since 8 December 2026; the value of version 5 is written out, and the sentence says that the later versions were not compared); version 11 is published with this stage for the first time.")
for f, s in buf.items(): open(P + f, 'w').write(s)
print('written', sorted(buf))
