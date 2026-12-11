#!/usr/bin/env python3
# kd_children.py NODEFILE IDXFILE TAG OUT : the children of the kind-D class nodes that have to be closed (designs agent).
# For every free label named in the .idx line (first_free, second_free; a label whose partner label is placed): the label is placed in every block of
# the node except the block of its partner (pair-freeness) and except its home block (first_free_home / second_free_home; excluded by (D2) of Theorem D),
# or in a new block. Two free labels: all combinations (the second label may also go to the new block opened by the first, or to a further new block).
# Output lines:  D-CHILD <TAG> <node> <child> placed <(a,b)=blk|blk:new>... home <(a,b)=h>... | 6 asg_0 ... asg_125
import sys, re
nodes=[list(map(int,l.split()[1:])) for l in open(sys.argv[1]) if l.split() and l.split()[0]=='6']
idx=[l for l in open(sys.argv[2]) if l.strip()]
tag=sys.argv[3]; out=open(sys.argv[4],'w'); tot=0; stats=[]
def fld(l,k):
    m=re.search(k+r'=(\S+)',l); return m.group(1) if m else None
for n,(a,l) in enumerate(zip(nodes,idx)):
    free=[]
    for w in ('first','second'):
        f=fld(l,w+'_free'); h=fld(l,w+'_free_home')
        if f and f!='none':
            m=re.match(r'\((\d+),(\d+)\)',f); lab=(int(m.group(1)),int(m.group(2))); hb=int(h.replace('block',''))
            if lab not in [x[0] for x in free]: free.append((lab,hb))
            else: assert dict(free)[lab]==hb      # l = l': the same label, the same home block
    # every half-placed direction must be one of the named free labels, and every named free label must be unplaced
    half=[(d+1,0 if a[2*d]<0 else 1) for d in range(63) if (a[2*d]<0)!=(a[2*d+1]<0)]
    bothfree=[lab for lab,_ in free if a[2*(lab[0]-1)]<0 and a[2*(lab[0]-1)+1]<0]
    assert sorted(half)==sorted(lab for lab,_ in free if lab not in bothfree), (n,half,free)
    assert not bothfree, ('free label whose partner is free too', n, bothfree)
    def rec(arr,i,placed):
        if i==len(free): yield arr,placed; return
        (d,b),hb=free[i]; li=2*(d-1)+b; partner=arr[li^1]; k=max(arr)+1
        for blk in list(range(k))+[k]:
            if blk==partner or blk==hb: continue
            c=list(arr); c[li]=blk
            yield from rec(c,i+1,placed+['(%d,%d)=%d%s'%(d,b,blk,':new' if blk==k else '')])
    ch=list(rec(a,0,[]))
    for j,(c,pl) in enumerate(ch):
        out.write('D-CHILD %s %d %d placed %s home %s | 6 %s\n'%(tag,n,j,' '.join(pl),' '.join('(%d,%d)=%d'%(lab[0],lab[1],hb) for lab,hb in free),' '.join(map(str,c)))); tot+=1
    stats.append(len(ch))
print(tag,'nodes',len(nodes),'children to close',tot,'per node min/max',min(stats),max(stats),'; nodes with two free labels',sum(1 for l in idx if fld(l,'first_free')!='none' and fld(l,'second_free')!='none' and fld(l,'first_free')!=fld(l,'second_free')),'; l = l\':',sum(1 for l in idx if fld(l,'first_free')!='none' and fld(l,'first_free')==fld(l,'second_free')))
