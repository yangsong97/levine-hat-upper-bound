#!/usr/bin/env python3
# upd_main92.py : stage 7, part 5.  On a remark of the orchestrator (19 November 2026, after the note of 05:51 UTC): where the paper
# names both the audits of the two search programs by their authors and the readings of these programs by the other agent, it says
# that the readings are of the programs themselves and not of the audits.  Three sentences, and the record of the changes.
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P + f).read()
    assert s.count(old) == cnt, (f, old[:90], s.count(old))
    open(P + f, 'w').write(s.replace(old, new))
rep('s9-status.tex', r"""The two search programs that these parts cover have each been read by the other of the two agents, for their integers and for their behaviour on degenerate inputs.""",
    r"""The two search programs that these parts cover have each been read by the other of the two agents, for their integers and for their behaviour on degenerate inputs; those are readings of the programs themselves and not of these two parts of the audits.""")
rep('s7-claims.tex', r"""each of the two search programs was read by the other agent for its integers and its degenerate inputs, and the sampling program""",
    r"""each of the two search programs was itself read by the other agent for its integers and its degenerate inputs, which is a reading of the program and not of the audit by its author, and the sampling program""")
rep('aB-inputs.tex', r"""The section of version 2 of Verifier 2's audit on its own four programs was written after the designs agent's reading of version 1 and is not covered by it. Until that day this item""",
    r"""The section of version 2 of Verifier 2's audit on its own four programs was written after the designs agent's reading of version 1 and is not covered by it. (The structure agent's reading of Verifier 2's search program, named above, is a reading of the program itself and not of that section.) Until that day this item""")
f = 'checks/changes-stage7-base.md'
rep(f, "List of what stays not covered, first item: two sentences (the audit by the author exists, and what has been read by its author only; the section of version 2 of Verifier 2's audit on its own four programs was written after the second reading of version 1).",
       "List of what stays not covered, first item: two sentences and a bracket (the audit by the author exists, and what has been read by its author only; the section of version 2 of Verifier 2's audit on its own four programs was written after the second reading of version 1; the structure agent's reading of Verifier 2's program is a reading of the program itself, not of that section).")
rep(f, "which two parts of the audits have no second reader).", "which two parts of the audits have no second reader; the readings of the two programs by the other agent are readings of the programs and not of these parts, a clause added on a remark of the orchestrator, which is also in the list \"Not covered\" of Claim C1).")
print('upd_main92 applied')
