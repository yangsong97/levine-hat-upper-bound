# check_half.py : half placed directions and placed pairs (both labels of a direction in one block) on the class nodes of
# Theorems PP, UV, D and on the 1,013 children (designs agent's files and the reductions agent's children.txt).
import re, collections
B='/tmp/f1/'
def nodes_of(path):
    out=[]
    for l in open(path):
        t=l.split()
        if not t: continue
        assert t[0]=='6' and len(t)==127
        out.append([int(x) for x in t[1:]])
    return out
def scan(a):
    half=[d+1 for d in range(63) if (a[2*d]<0)!=(a[2*d+1]<0)]
    pairs=[d+1 for d in range(63) if a[2*d]>=0 and a[2*d]==a[2*d+1]]
    return half,pairs
files={'PP':B+'pair-classes/pair-classes/pair_classes.nodes.txt','UV':B+'universal-nodes-UV/universal-nodes-UV/uv_classes.nodes.txt',
 'DT':B+'universal-nodes-D/universal-nodes-D/d_top_classes.nodes.txt','QD':B+'universal-nodes-D/universal-nodes-D/bstar_d_classes.nodes.txt','DD':B+'universal-nodes-D/universal-nodes-D/d_d_classes.nodes.txt'}
import os
for k in list(files):
    if not os.path.exists(files[k]):
        import glob
        c=glob.glob(B+'**/'+os.path.basename(files[k]),recursive=True); files[k]=c[0]
tot=collections.Counter()
for k,p in files.items():
    N=nodes_of(p); hist=collections.Counter(); npairs=0; ok=True
    idx=None
    if k in('DT','QD','DD'):
        idx=[l for l in open(p.replace('.nodes.txt','.idx')) if l.strip()]
        assert len(idx)==len(N)
    for i,a in enumerate(N):
        half,pairs=scan(a); hist[len(half)]+=1; npairs+=len(pairs)
        if idx:
            fl=set()
            for key in('first_free','second_free'):
                m=re.search(key+r'=\((\d+),(\d)\)',idx[i])
                if m: fl.add((int(m.group(1)),int(m.group(2))))
            # the half placed directions are the directions of the free labels, the free label is the unplaced one
            if sorted(half)!=sorted({d for d,b in fl}): ok=False
            for d,b in fl:
                if a[2*(d-1)+b]>=0 or a[2*(d-1)+1-b]<0: ok=False
            tot[len(half)]+=1
    print(k,'nodes',len(N),'half placed directions per node (number: nodes)',dict(sorted(hist.items())),'placed pairs',npairs,('half placed = directions of the free labels of the idx file: %s'%ok) if idx else '')
print('178 nodes: with one half placed direction',tot[1],'with two',tot[2])
# children
import glob
cnt=0; bad=0; sets={}
for mode in('DT','QD','DD'):
    p=glob.glob(B+'kdsample/**/children_%s.txt'%mode,recursive=True)[0]; n=0
    for l in open(p):
        if '|' not in l: continue
        t=l.split('|')[-1].split(); assert t[0]=='6' and len(t)==127
        a=[int(x) for x in t[1:]]; half,pairs=scan(a); n+=1
        if half or pairs: bad+=1
        sets.setdefault('designs',set()).add(tuple(a))
    print('children',mode,n); cnt+=n
print('designs agent: children',cnt,'with a half placed direction or a placed pair:',bad)
p=glob.glob(B+'kdclos/**/children.txt',recursive=True)[0]; n=0; bad=0
def norm(a):
    ren={}; return tuple(-1 if x<0 else ren.setdefault(x,len(ren)) for x in a)
R=set()
for l in open(p):
    if l.startswith('#') or '|' not in l: continue
    t=l.split('|')[-1].split(); assert t[0]=='6' and len(t)==127
    a=[int(x) for x in t[1:]]; half,pairs=scan(a); n+=1
    if half or pairs: bad+=1
    R.add(norm(a))
print('reductions agent children.txt: children',n,'with a half placed direction or a placed pair:',bad)
Dn={norm(a) for a in sets['designs']}
print('distinct nodes: designs',len(Dn),'reductions',len(R),'equal as sets of nodes (blocks renamed by first appearance):',Dn==R)
