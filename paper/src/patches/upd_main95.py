#!/usr/bin/env python3
# upd_main95.py : stage 7, part 8.  One sentence of Appendix B reworded after the fifth build (it had "as it is is refused").
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P + f).read()
    assert s.count(old) == cnt, (f, old[:90], s.count(old))
    open(P + f, 'w').write(s.replace(old, new))
rep('aB-inputs.tex', r"""So a wrong entry on the orbit of a root that leaves the number of partitions with the root condition as it is is refused by Verifier 2's program and not by the structure agent's; in this one test it showed in the numbers of nodes and not in the leaves.""",
    r"""So one wrong entry on the orbit of a root that stays above the cut is refused by Verifier 2's program and not by the structure agent's; in this one test it showed in the numbers of nodes and not in the leaves.""")
print('upd_main95 applied')
