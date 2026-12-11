import itertools, hashlib, sys
from fractions import Fraction as Fr
def par(x): return bin(x).count('1') & 1
Q4='010123020404030515150525454535'
F1='01012304141404012526011404041402121303707171701505061671707071'
F2='01012304141404012526011404041402070703247474340705060774546474'
def blocks(s):
    d={}
    for i,ch in enumerate(s):
        if ch!='.': d.setdefault(ch,[]).append(i)
    return d
def pairfree(s):
    return all(s[2*i]!=s[2*i+1] or s[2*i]=='.' for i in range(len(s)//2))
def HW(s,d):
    # exact 13440*H_d and omega_d
    n=len(s); nd=n//2; B=blocks(s); keys=sorted(B); k=len(keys)
    pts=range(1<<d)
    sgn=[[1-2*par(a&x) for x in pts] for a in range(nd+1)]
    hyps=[[a for a in range(1,nd+1) if not par(a&w)] for w in range(1,nd+1)]
    totmax=0; totosc=Fr(0)
    for m in range(1<<k):
        f=[0]*(nd+1)
        for j,key in enumerate(keys):
            if m>>j&1:
                for i in B[key]:
                    a=i//2+1; b=i&1
                    f[a]+= 1 if b==1 else -1
        g=[sum(f[a]*sgn[a][x] for a in range(1,nd+1)) for x in pts]
        totmax+=max(g)
        mo=None
        for T in hyps:
            gT=[sum(f[a]*sgn[a][x] for a in T) for x in pts]
            o=Fr(max(gT)-min(gT),2)
            if mo is None or o<mo: mo=o
        totosc+=mo
    H=Fr(1,4)+Fr(totmax,(1<<k)*2*n)
    return 13440*H, totosc/(1<<k)
print('Q4* sizes',sorted(len(v) for v in blocks(Q4).values()),[ (k,len(v)) for k,v in sorted(blocks(Q4).items())],'pairfree',pairfree(Q4))
h4,w4=HW(Q4,4); print('13440 H4(Q4*)=',h4,'omega4',w4)
for nm,s in (('F1',F1),('F2',F2)):
    print(nm,'sizes',[(k,len(v)) for k,v in sorted(blocks(s).items())],'pairfree',pairfree(s))
    h,w=HW(s,5); K=h-Fr(141,62)*w
    print(nm,'13440H5=',h,float(h),'omega5=',w,'K5=',K,float(K))
print('check', Fr(586425,124)-Fr(141,62)*Fr(331,128), Fr(37484529,7936))
# 43 placements
ref=['.']*62
for a in range(1,32):
    a4=a&15
    if a4:
        for b in (0,1): ref[2*(a-1)+b]=Q4[2*(a4-1)+b]
i0=2*(16-1); 
from collections import Counter
cnt=Counter(); n43=0
opts=list('012345')+['A','B']
for x in list('012345')+['A']:
    for y in list('012345')+['B']:
        if x==y: continue
        s=ref[:]; s[i0]=x; s[i0+1]=y; s=''.join(s)
        n43+=1
        h,w=HW(s,5); K=h-Fr(141,62)*w
        alone = (x=='A') or (y=='B')
        cnt[(alone,h,w,K)]+=1
print('placements',n43)
for k,v in sorted(cnt.items(), key=lambda t:-t[0][3]): print(k[0],k[1],k[2],k[3],float(k[3]),v)
# invariants: number of unbroken twin pairs per point hyperplane
def inv(s):
    out=[]
    for d in range(1,32):
        for c in (0,1):
            unb=0
            seen=set()
            for a in range(1,32):
                if a==d: continue
                for b in (0,1):
                    a2=a^d; b2=b^c
                    key=frozenset([(a,b),(a2,b2)])
                    if key in seen: continue
                    seen.add(key)
                    if s[2*(a-1)+b]==s[2*(a2-1)+b2]: unb+=1
            assert len(seen)==30
            out.append((d,c,unb))
    return out
for nm,s in (('F1',F1),('F2',F2)):
    iv=inv(s); print(nm,'histogram unbroken:',sorted(Counter(u for d,c,u in iv).items()), '25 at', [(d,c) for d,c,u in iv if u==25])
# kind E hyperplanes for reference: Q4 lifted has 30 unbroken at (16,0)
s=''.join(ref).replace('.','9'); print('ref pattern unbroken hist', sorted(Counter(u for d,c,u in inv(s)).items())[-3:])
