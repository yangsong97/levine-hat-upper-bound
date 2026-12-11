import sys, re, itertools, collections, hashlib
B='/tmp/f1/'
def par(x): return bin(x).count('1')&1
def idx(a,b): return 2*(a-1)+b
YT={1:(0,1),3:(2,3),4:(0,2),5:(1,2),6:(1,3),7:(0,3)}
def qsys(g,p,f1,f2,f3,eps):
    Y=[set() for _ in range(4)]; M=[set(),set()]; S=set()
    for a in range(1,64):
        if par(a&g): continue
        al=par(a&f1)|(par(a&f2)<<1)|(par(a&f3)<<2)
        for b in (0,1):
            c=par(a&p)^b^eps
            if al==0: S.add(idx(a,b))
            elif al==2: M[c].add(idx(a,b))
            else: Y[YT[al][c]].add(idx(a,b))
    return Y,M,S
tops=[]
for x in range(2,6):
    for y in range(2,6):
        if y==x or (y>>1)==(x>>1): continue
        t=[2]*6; t[0]=0; t[x]=0; t[1]=1; t[y]=1; tops.append(t)
assert len(tops)==8
def plane(g,p,u,v,ti):
    X=[set(),set(),set()]
    for a in range(1,64):
        if par(a&g): continue
        ty=par(a&u)+2*par(a&v)
        if not ty: continue
        for b in (0,1): X[tops[ti][2*(ty-1)+(par(a&p)^b)]].add(idx(a,b))
    return X
def norm(s):
    ren={}; return ''.join('.' if ch=='.' else '0123456789abcdefgh'[ren.setdefault(ch,len(ren))] for ch in s)
def line2str(l):
    t=l.split(); assert t[0]=='6' and len(t)==127
    return ''.join('.' if x=='-1' else x for x in t[1:])
Y0,M0,S0=qsys(32,0,4,8,16,0)
assert [len(y) for y in Y0]==[12]*4 and len(M0[0])==4 and len(S0)==6
# ---- A1: the 14 pair class nodes
nodes=[line2str(l) for l in open(B+'pair-classes/pair-classes/pair_classes.nodes.txt')]
idxl=[l.split() for l in open(B+'pair-classes/pair-classes/pair_classes.idx')]
out=[]
for n,(s,t) in enumerate(zip(nodes,idxl)):
    kv=dict(x.split('=') for x in t[2:-1]); g=int(kv['g']); p,f1,f2,f3,eps=map(int,kv['sys'].split(',')); sig=[int(ch)-1 for ch in kv['sigma']]
    Y,M,S=qsys(g,p,f1,f2,f3,eps)
    # consistency (1)-(4)
    inv=[-1]*4
    for i in range(4):
        if sig[i]>=0: inv[sig[i]]=i
    ok=True
    for i in range(4):
        for j in range(4):
            if Y0[i]&Y[j] and sig[i]!=j: ok=False
    for c in range(2):
        for j in range(4):
            if M0[c]&Y[j] and inv[j] not in (c,c+2): ok=False
            if Y0[j]&M[c] and sig[j] not in (c,c+2): ok=False
        for d in range(2):
            if M0[c]&M[d] and not any(sig[i] in (d,d+2) for i in (c,c+2)): ok=False
    node=['.']*126
    for i in range(4):
        for l in Y0[i]: node[l]=str(i)
    nx=4
    for j in range(4):
        b=inv[j] if inv[j]>=0 else nx
        if inv[j]<0: nx+=1
        for l in Y[j]:
            assert node[l] in ('.',str(b)); node[l]=str(b)
    node=''.join(node)
    assert ok and node==s and node==t[-1], n
    out.append(node)
print('A1: 14 pair class nodes rebuilt from (g, system, sigma): equal to pair_classes.nodes.txt and .idx; conditions (1)-(4) hold')
# ---- A2: the 5 UV nodes
nodes=[line2str(l) for l in open(B+'universal-nodes-UV/universal-nodes-UV/uv_classes.nodes.txt')]
idxl=[l.split() for l in open(B+'universal-nodes-UV/universal-nodes-UV/uv_classes.idx')]
for n,(s,t) in enumerate(zip(nodes,idxl)):
    kv=dict(x.split('=') for x in t[2:-1]); g=int(kv['g']); p,u,v=map(int,kv['plane'].split(',')); ti=int(kv['top']); sig=[int(ch)-1 for ch in kv['sigma']]
    X=plane(g,p,u,v,ti); ok=True
    for i in range(3):
        for j in range(4):
            if Y0[j]&X[i] and sig[i]!=j: ok=False
        for c in range(2):
            if M0[c]&X[i] and sig[i] not in (c,c+2): ok=False
    node=['.']*126
    for i in range(4):
        for l in Y0[i]: node[l]=str(i)
    nx=4
    for i in range(3):
        b=sig[i] if sig[i]>=0 else nx
        if sig[i]<0: nx+=1
        for l in X[i]:
            assert node[l] in ('.',str(b)); node[l]=str(b)
    node=''.join(node)
    assert ok and node==s and node==t[-1], n
    out.append(node)
print('A2: 5 UV class nodes rebuilt from (g, plane, top, sigma): equal to uv_classes.nodes.txt and .idx; conditions (1),(2) hold')
open('/tmp/f1/nineteen.txt','w').write('\n'.join(out)+'\n')
# ---- C: tops and the 48 maps of the plane
pts=[0,1,2,3]
classes=[frozenset(s) for s in itertools.combinations(pts,2)]
alltops=set()
def is_top(t): return all(len(a&b)==1 for a,b in t)
import itertools as it
def pairings(lst):
    if not lst: yield []; return
    a=lst[0]
    for i in range(1,len(lst)):
        for r in pairings(lst[1:i]+lst[i+1:]): yield [(a,lst[i])]+r
for pr in pairings(classes):
    if is_top(pr): alltops.add(frozenset(frozenset(x) for x in pr))
assert len(alltops)==8
# reference top {C100,C010},{C101,C110},{C011,C111}: class (al,be,ga) covers q_ij (point i+2j) iff ga+i*al+j*be=1
def cls(al,be,ga): return frozenset(i+2*j for i in (0,1) for j in (0,1) if (ga+i*al+j*be)&1)
ref=frozenset([frozenset([cls(1,0,0),cls(0,1,0)]),frozenset([cls(1,0,1),cls(1,1,0)]),frozenset([cls(0,1,1),cls(1,1,1)])])
assert ref in alltops
fixn=0; orb=set()
for perm in it.permutations(pts):
    for ex in (0,1):
        def act(c):
            im=frozenset(perm[x] for x in c)
            return frozenset(pts)-im if ex else im
        img=frozenset(frozenset(act(c) for c in pr) for pr in ref)
        assert img in alltops
        orb.add(img); fixn+= img==ref
print('C: tops',len(alltops),'; maps of the plane fixing the reference top:',fixn,'of 48; orbit of the reference top:',len(orb))
# ---- D: the 178 nodes, home blocks, children
Dn=B+'universal-nodes-D/universal-nodes-D/'
REF=plane(32,0,1,2,0)
tot=0; allch={}
for mode,stem in (('DT','d_top_classes'),('QD','bstar_d_classes'),('DD','d_d_classes')):
    nodes=[line2str(l) if False else l.split()[1:] for l in open(Dn+stem+'.nodes.txt')]
    idxs=[l for l in open(Dn+stem+'.idx')]
    cnt=collections.Counter(); kids=[]; same=0; hist=collections.Counter()
    for n,(asg,l) in enumerate(zip(nodes,idxs)):
        asg=[int(x) for x in asg]
        f=lambda k: re.search(k+r'=(\S+)',l).group(1)
        g=int(f('g')); p,u,v=map(int,f('second_plane').split(',')); ti=int(f('top')); sig=[int(ch)-1 for ch in f(' sigma')]
        def lab(s):
            if s=='none': return None
            m=re.match(r'\((\d+),(\d+)\)',s); return idx(int(m.group(1)),int(m.group(2)))
        l1=lab(f('first_free')); l2=lab(f('second_free'))
        first=[set(x) for x in (REF if mode[0]=='D' else Y0)]; second=[set(x) for x in plane(g,p,u,v,ti)]
        nf=len(first)
        h1=h2=None
        if l1 is not None:
            h1=[j for j in range(nf) if l1 in first[j]]; assert len(h1)==1; h1=h1[0]; first[h1].discard(l1)
        if l2 is not None:
            hh=[i for i in range(3) if l2 in second[i]]; assert len(hh)==1; hh=hh[0]; second[hh].discard(l2)
        node=[-1]*126
        for j in range(nf):
            for x in first[j]: node[x]=j
        nx=nf; blk2=[]
        for i in range(3):
            b=sig[i] if sig[i]>=0 else nx
            if sig[i]<0: nx+=1
            blk2.append(b)
            for x in second[i]:
                assert node[x] in (-1,b); node[x]=b
        ns=norm(''.join('.' if x<0 else str(x) for x in node)); as_=''.join('.' if x<0 else str(x) for x in asg)
        assert ns==norm(as_), (mode,n)
        ren={}
        for x,y in zip(node,asg):
            if x>=0: assert ren.setdefault(x,y)==y
        if l2 is not None: h2=blk2[hh]
        h1=ren[h1] if h1 is not None else None; h2=ren[h2] if h2 is not None else None
        # idx home fields
        def hb(s): return None if s=='-' else int(s.replace('block',''))
        assert hb(f('first_free_home'))==h1 and hb(f('second_free_home'))==h2, (mode,n)
        free=[]
        if l1 is not None: free.append((l1,h1))
        if l2 is not None and l2!=l1: free.append((l2,h2))
        if l1 is not None and l1==l2: assert h1==h2; same+=1
        half=sorted(2*d+(0 if asg[2*d]<0 else 1) for d in range(63) if (asg[2*d]<0)!=(asg[2*d+1]<0))
        assert half==sorted(x for x,_ in free), (mode,n,half,free)
        for x,h in free: assert asg[x^1]>=0 and asg[x^1]!=h
        k=max(asg)+1; hist[(sum(1 for x in asg if x>=0),k)]+=1
        def rec(arr,i):
            if i==len(free): yield arr; return
            x,h=free[i]; kk=max(arr)+1
            for b in range(kk+1):
                if b==arr[x^1] or b==h: continue
                c=list(arr); c[x]=b
                yield from rec(c,i+1)
        ch=list(rec(asg,0)); cnt[len(ch)]+=1
        for c in ch: kids.append((n,norm(''.join('.' if x<0 else str(x) for x in c))))
    # compare with the designs agent's lists
    des=[]
    for l in open(B+'kdsample/kindD-sample-certificate/children_%s.txt'%mode):
        t=l.split(); n=int(t[2]); a=l.split('|')[1].split()[1:]
        des.append((n,norm(''.join('.' if x=='-1' else x for x in a))))
    assert sorted(des)==sorted(kids) and len(set(kids))==len(kids)
    print('D:',mode,'nodes',len(nodes),'rebuilt from the idx data and equal to the node file; home fields equal; l=l\':',same,'; (placed labels, blocks):',sorted(hist.items()),'; children',len(kids),'per node',sorted(cnt.items()),'; equal to designs children list: yes')
    tot+=len(kids)
print('D: children in all',tot)
