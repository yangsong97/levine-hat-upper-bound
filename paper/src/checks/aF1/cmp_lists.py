import sys
def norm(s):
    ren={}; return ''.join('.' if ch=='.' else '0123456789abcdefgh'[ren.setdefault(ch,len(ren))] for ch in s)
B='/tmp/f1/'
def cmpf(mine, theirs, kind):
    A=set()
    for l in open(mine):
        t=l.split(); A.add(tuple(t))
    Bs=set()
    for l in open(theirs):
        t=l.split()
        if kind=='PP' or kind=='UV': Bs.add((t[0], norm(t[-1])))
        else: Bs.add((t[0], t[1], t[2], norm(t[-1])))
    if kind=='UV': A=set((t[0],t[3]) for t in A)
    print(kind, 'mine', len(A), 'theirs', len(Bs), 'only mine', len(A-Bs), 'only theirs', len(Bs-A))
cmpf(B+'own_PP.txt', B+'pair-classes/pair-classes/pairs6_out.txt','PP')
cmpf(B+'own_UV.txt', B+'universal-nodes-UV/universal-nodes-UV/qtop6_out.txt','UV')
cmpf(B+'own_DT.txt', B+'universal-nodes-D/universal-nodes-D/dpat_DT.txt','DT')
cmpf(B+'own_QD.txt', B+'universal-nodes-D/universal-nodes-D/dpat_QD.txt','QD')
