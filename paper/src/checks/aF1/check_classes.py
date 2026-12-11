# check_classes.py : class maps of Appendix F1 applied to my own lists (written from the text of the appendix)
import sys, itertools, collections
def par(x): return bin(x).count('1')&1
def idx(a,b): return 2*(a-1)+b
cover={}; lab_of={}
for a in range(1,64):
    for b in (0,1):
        m=0
        for x in range(64):
            if par(a&x)^b: m|=1<<x
        cover[idx(a,b)]=m; lab_of[m]=idx(a,b)
FULL=(1<<64)-1
def perm_of(phi, ex):
    assert sorted(phi)==list(range(64))
    pm=[0]*126
    for l in range(126):
        m=cover[l]; im=0
        for x in range(64):
            if m>>x&1: im|=1<<phi[x]
        if ex: im=FULL^im
        pm[l]=lab_of[im]
    assert sorted(pm)==list(range(126)); return pm
def norm(s):
    ren={}; return ''.join('.' if ch=='.' else '0123456789abcdefgh'[ren.setdefault(ch,len(ren))] for ch in s)
def lin_img(phi,w):   # image of the vector w under the linear part
    r=0
    for k in range(6):
        if w>>k&1: r^=phi[1<<k]^phi[0]
    return r
phi_c={}
def fix(c):
    if c not in phi_c: phi_c[c]=perm_of([x^(32 if par(c&x) else 0) for x in range(64)],0)
    return phi_c[c]
# maps x -> x + (c.x+s) 32
G1=[([x^(32 if par(c&x)^s else 0) for x in range(64)],0) for c,s in [(0,1),(1,0),(2,0),(4,0),(8,0),(16,0)]]
# mode Q: 22 maps
GQ=list(G1)
for lam in (1,2):
    for u in (4,8,16): GQ.append(([x^(u if par(lam&x) else 0) for x in range(64)],0))
GQ.append(([(x&~3)|((x&1)<<1)|((x>>1)&1) for x in range(64)],0))
GQ.append(([x^(2 if x&1 else 0) for x in range(64)],0))
def blockOf(al,c): return {1:(0,1),3:(2,3),4:(0,2),5:(1,2),6:(1,3),7:(0,3)}[al][c]
Y6=[set() for _ in range(4)]
for a in range(1,64):
    al=(a>>2)&7
    if al not in (0,2):
        for b in (0,1): Y6[blockOf(al,b)].add(idx(a,b))
tgt=frozenset(frozenset(y) for y in Y6); n8=0; ncand=0
for cols in itertools.product(range(1,8),repeat=3):
    img=[0]*8
    for u in range(8):
        r=0
        for k in range(3):
            if u>>k&1: r^=cols[k]
        img[u]=r
    if len(set(img))!=8: continue
    for t in range(8):
        phi=[(x&35)|((img[(x>>2)&7]^t)<<2) for x in range(64)]
        for ex in (0,1):
            ncand+=1; pm=perm_of(phi,ex)
            if frozenset(frozenset(pm[i] for i in y) for y in Y6)==tgt: GQ.append((phi,ex)); n8+=1
print('pattern symmetries:',n8,'of',ncand,'; maps for a first member Q:',len(GQ))
# mode D: 24 maps
GD=list(G1)
for lam in (4,8,16):
    for w in (1,2,4,8,16):
        if w!=lam: GD.append(([x^(w if par(lam&x) else 0) for x in range(64)],0))
R=[set(),set(),set()]
for a in range(1,32):
    al,be=a&1,(a>>1)&1
    if not (al or be): continue
    for b in (0,1):
        c=(al,be,b); j=0 if c in ((1,0,0),(0,1,0)) else 1 if c in ((1,0,1),(1,1,0)) else 2
        R[j].add(idx(a,b))
tgtR=frozenset(frozenset(x) for x in R); n6=0
for A in itertools.product(range(1,4),repeat=2):
    if A[0]==A[1]: continue
    for t in range(4):
        phi=[(x&60)|((A[0] if x&1 else 0)^(A[1] if x&2 else 0)^t) for x in range(64)]
        for ex in (0,1):
            pm=perm_of(phi,ex)
            if frozenset(frozenset(pm[i] for i in x) for x in R)==tgtR: GD.append((phi,ex)); n6+=1
print('top symmetries:',n6,'; maps for a first member D:',len(GD))
def run(name, fn, gens, withfree, pub=None):
    G=[(perm_of(phi,ex), phi) for phi,ex in gens]
    keys={}; rows=[]
    for l in open(fn):
        t=l.split()
        if withfree: g,l1,l2,s=int(t[0]),int(t[1]),int(t[2]),t[3]
        else: g,l1,l2,s=int(t[0]),-1,-1,t[-1]
        k=(g,l1,l2,s); assert k not in keys; keys[k]=len(rows); rows.append(k)
    bynode={}
    for k in rows: assert (k[0],k[3]) not in bynode; bynode[(k[0],k[3])]=k
    parent=list(range(len(rows)))
    def find(i):
        while parent[i]!=i: parent[i]=parent[parent[i]]; i=parent[i]
        return i
    miss=0; wrongfree=0
    for i,(g,l1,l2,s) in enumerate(rows):
        for pm,phi in G:
            w=lin_img(phi,g); assert lin_img(phi,32)==32
            p2=None
            if w>=32:
                w^=32; c=w&-w; p2=fix(c)
            img=['.']*126
            for t,ch in enumerate(s):
                if ch!='.':
                    q=pm[t]
                    if p2: q=p2[q]
                    img[q]=ch
            def mv(l):
                if l<0: return -1
                q=pm[l]
                return p2[q] if p2 else q
            ns=norm(''.join(img))
            k2=bynode.get((w,ns))
            if k2 is None: miss+=1; continue
            if (k2[1],k2[2])!=(mv(l1),mv(l2)): wrongfree+=1
            a,b=find(i),find(keys[k2])
            if a!=b: parent[a]=b
    cls=collections.Counter(find(i) for i in range(len(rows)))
    if pub:
        ids=[]
        for g,ns in pub:
            k=bynode.get((g,ns)); assert k is not None, (name,g)
            ids.append(find(keys[k]))
        print(name,': published nodes',len(pub),'; all are listed nodes; classes hit',len(set(ids)),'of',len(cls))
    print(name,': cases',len(rows),'; images not in the list',miss,'; images whose free labels are not the images of the free labels',wrongfree,'; classes',len(cls),'; sizes',sorted(collections.Counter(cls.values()).items()))
import re
def pubnodes(nodefile, gs):
    out=[]
    for l,g in zip(open(nodefile),gs):
        t=l.split(); out.append((g,norm(''.join('.' if x=='-1' else x for x in t[1:]))))
    return out
def gsof(idxfile):
    return [int(re.search(r' g=(\d+)',l).group(1)) for l in open(idxfile)]
B='/tmp/f1/'
PPd=B+'pair-classes/pair-classes/'; UVd=B+'universal-nodes-UV/universal-nodes-UV/'; Dd=B+'universal-nodes-D/universal-nodes-D/'
run('PP','/tmp/f1/own_PP.txt',GQ,False,pubnodes(PPd+'pair_classes.nodes.txt',gsof(PPd+'pair_classes.idx')))
run('UV','/tmp/f1/own_UV.txt',GQ,True,pubnodes(UVd+'uv_classes.nodes.txt',gsof(UVd+'uv_classes.idx')))
run('QD','/tmp/f1/own_QD.txt',GQ,True,pubnodes(Dd+'bstar_d_classes.nodes.txt',gsof(Dd+'bstar_d_classes.idx')))
run('DT','/tmp/f1/own_DT.txt',GD,True,pubnodes(Dd+'d_top_classes.nodes.txt',gsof(Dd+'d_top_classes.idx')))
