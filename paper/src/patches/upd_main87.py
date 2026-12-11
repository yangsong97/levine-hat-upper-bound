#!/usr/bin/env python3
# upd_main87.py : stage 6, three sentences made exact (Verifier 2's audit, version 2; the README of the structure agent's archive)
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P + f).read(); n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    open(P + f, 'w').write(s.replace(old, new))
rep('s9-status.tex', r"""it tested the eight additions again and finds all eight right, it withdrew its sentence that no program of its own stands behind Claim~\ref{C:H4}, and it added a section on the four programs,""",
    r"""it tested the eight additions again and finds all eight right, it says of its sentence that no program of its own stands behind Claim~\ref{C:H4} that it was wrong when it was written, and it added a section on the four programs,""")
rep('aB-inputs.tex', r"""by the build file of Verifier 2's archive and by the notes of the structure agent's archive;""",
    r"""by the build file of Verifier 2's archive and by the file \file{README.txt} of the structure agent's archive;""")
rep('checks/source-errata.src.md', """Confirmed by the author of the audit in its version 2 (19 Nov, 04:36 UTC by its head): the sentence on Claim C1 is withdrawn, and a new Section 8 is its audit of the four sources (three findings, none touching a stored run).""",
    """Confirmed by the author of the audit in its version 2 (19 Nov, 04:36 UTC by its head): an insertion says of the sentence on Claim C1 that it "was wrong for Claim C1 when it was written", and a new Section 8 is its audit of the four sources (three findings, none touching a stored run).""")
print('ok')
