#!/usr/bin/env python3
# upd_main94.py : stage 7, part 7.  A field of stored logs that the note of the structure agent cites was looked up by the author of
# the paper: the eight logs v2/v2_L20.log ... v2/v2_L76.log of structure/verifier2-h4-program-reading.zip.  Two sentences (Appendix B;
# entry 73 of the list of errata) and the record.
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P + f).read()
    assert s.count(old) == cnt, (f, old[:90], s.count(old))
    open(P + f, 'w').write(s.replace(old, new))
rep('aB-inputs.tex', r"""the line of the roots states ``images with another N: 0'' (the logs of its reading of that program).""",
    r"""the line of the roots states ``images with another N: 0'' (the logs \file{v2/v2_L20.log} to \file{v2/v2_L76.log} of the archive of its reading of that program, looked up for this appendix: each of the eight has this count, with 5, 13, 14, 14, 93, 93, 93 and 124 orbits).""")
rep('checks/source-errata.src.md', """the output `t_v2inv.out` of the note read by me; the tests not repeated by me. |""",
    """the output `t_v2inv.out` of the note read by me; the tests not repeated by me. The eight lines "images with another N: 0" looked up by me in the logs `v2/v2_L20.log` to `v2/v2_L76.log` of `structure/verifier2-h4-program-reading.zip`. |""")
rep('checks/changes-stage7-base.md', "what the note says of the stored runs, and the limits of the note.", "what the note says of the stored runs (the eight lines of the stored logs that it cites were looked up by the author of the paper), and the limits of the note.")
print('upd_main94 applied')
