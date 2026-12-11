#!/usr/bin/env python3
# aD-check.py : small exact checks made by the writer of Appendix D (aD-topblind.tex). Integers and fractions only.
# Needs the two archives unpacked:  structure/omega-lower-bound.zip  into  /tmp/aD/olb/   and
# verification2/omega-check-code.zip  into  /tmp/aD/occ/   (unzip -d). Run: python3 aD-check.py
# Part 1: counts (inclusion and exclusion, Stirling numbers, numbers of configurations).
# Part 2: the two tables pairs.txt and tb_pairs.txt; Table 1 of the appendix; the row 29/16.
# Part 3: Theorem O on the seven examples of Table 2: formulas at level 3 against the definition at level 5.
# Part 4: the example of the remark "the hypothesis pair-free is needed" (string 00000102323223, S = {1,2}) from the definition at level 5.import sys, itertools
from fractions import Fraction as Fr
from math import comb
import numpy as np

# ---------- 1. counts
def stirling_table(n):
    S=[[0]*(n+1) for _ in range(n+1)]; S[0][0]=1
    for i in range(1,n+1):
        for k in range(1,i+1): S[i][k]=k*S[i-1][k]+S[i-1][k-1]
    return S
S=stirling_table(14)
bell=[sum(S[i]) for i in range(15)]
tot=sum((-1)**j*comb(7,j)*bell[14-j] for j in range(8))
print('inclusion-exclusion count of pair-free partitions of 7 pairs:', tot)
byk={k:sum((-1)**j*comb(7,j)*S[14-j][k] for j in range(8)) for k in range(1,15)}
print('by k:', byk, 'sum', sum(byk.values()))
hdr_part={2:64,3:46592,4:1446368,5:9196992,6:20447056,7:20453376,8:10564304,9:3047520,10:511392,11:50400,12:2842,13:84,14:1}
print('by k equals header of tb_pairs.txt:', all(byk[k]==hdr_part[k] for k in hdr_part), 'k=1:', byk[1])
cfg=lambda k:1+comb(k,2)+comb(k,3)
print('configurations over all partitions:', sum(byk[k]*cfg(k) for k in byk))
hdr_orb={2:2,3:46,4:732,5:3888,6:8328,7:8249,8:4399,9:1352,10:279,11:44,12:8,13:1,14:1}
print('orbits:', sum(hdr_orb.values()), 'configurations over orbit minima:', sum(hdr_orb[k]*cfg(k) for k in hdr_orb))

# ---------- 2. tables
M=Fr(2351283,496)
rows=[]
for l in open('/tmp/aD/olb/omega-lower-bound/pairs.txt'):
    a=l.split(); eR=int(a[0]); W=int(a[1]); cnt=int(a[2]); mask=int(a[3]); ex=[int(x) for x in a[4].split(',')]
    ER=Fr(eR,2**14); H=(144480+840*ER)/31; om=Fr(W,2**18); K=H-Fr(141,62)*om
    rows.append((K,om,H,ER,cnt,mask,ex))
print('pairs.txt lines', len(rows), 'sum of counts', sum(r[4] for r in rows), 'distinct (H,om)', len(set((r[2],r[1]) for r in rows)))
tb=[]
for l in open('/tmp/aD/occ/omega-check-code/tb_pairs.txt'):
    if l.startswith('#'): continue
    a=l.split(); B=int(a[0]); Om=int(a[1]); Kn=int(a[2]); n1=int(a[3]); n2=int(a[4])
    ER=Fr(B,2**16); H=(144480+840*ER)/31; om=Fr(Om,2**18); K=H-Fr(141,62)*om
    assert K==Fr(Kn,16252928)
    tb.append((K,om,H,ER,n1,n2))
print('tb_pairs lines', len(tb), 'sum all', sum(r[4] for r in tb), 'sum orbit minima', sum(r[5] for r in tb))
d1={(r[2],r[1]):r[4] for r in rows}; d2={(r[2],r[1]):r[5] for r in tb}
print('equal as sets:', set(d1)==set(d2), ' counts over orbit minima equal on all lines:', d1==d2)
rows.sort(key=lambda r:(-r[0],r[1]))
print('max K', rows[0][0], rows[0][0]==M, 'omega there', rows[0][1], 'H', rows[0][2])
print('max 13440 H_5', max(r[2] for r in rows), ' min/max omega', min(r[1] for r in rows), max(r[1] for r in rows))
print('min K', min(r[0] for r in rows), float(min(r[0] for r in rows)))
cur=None; steps=[]
for r in rows:
    if cur is None or r[1]<cur:
        cur=r[1]; steps.append(r)
        print('step: K=%s (%.6f) omega=%s H=%s (%.6f) E(R)=%s ex=%s mask=%d'%(r[0],float(r[0]),r[1],r[2],float(r[2]),r[3],','.join(map(str,r[6])),r[5]))
for t in [Fr(4673313,992),Fr(4686471,992),Fr(18739679,3968),Fr(585615,124),Fr(4724)]:
    c=[r for r in rows if r[0]>t]
    print('t=%s (%.6f): #pairs above %d, min omega %s, attained at K in %s'%(t,float(t),len(c),min(r[1] for r in c),[str(r[0]) for r in c if r[1]==min(x[1] for x in c)]))
print('pairs with K>4724 and omega<2:', [(str(r[0]),'%.4f'%float(r[0]),str(r[1])) for r in rows if r[0]>4724 and r[1]<2])
print('number of pairs with K=4673313/992:', [(str(r[1]),str(r[2])) for r in rows if r[0]==Fr(4673313,992)])
print('number of pairs with K=4686471/992:', [(str(r[1]),str(r[2])) for r in rows if r[0]==Fr(4686471,992)])

# ---------- 3. Theorem O on the examples of the steps: definition at level 5 against the level-3 formula
def par(x): return bin(x).count('1')&1
def level3(P,mask):
    k=max(P)+1
    def stats(blocks):
        kk=len(blocks); sE=0; sW=0
        for y in range(1<<kk):
            F=[0]*8
            for i in range(kk):
                if y>>i&1:
                    for lab in blocks[i]:
                        a=lab//2+1; b=lab&1
                        for z in range(8): F[z]+=(1 if b else -1)*(-1 if par(a&z) else 1)
            sE+=max(F)
            best=None
            for g in range(1,8):
                G=[sum((1 if (lab&1) else -1)*(-1 if par((lab//2+1)&z) else 1) for i in range(kk) if y>>i&1 for lab in blocks[i] if par((lab//2+1)&g)==0) for z in range(8)]
                o=Fr(max(G)-min(G),2)
                best=o if best is None or o<best else best
            sW+=best
        return Fr(sE,1<<kk), Fr(sW,1<<kk)
    blocksP=[[i for i in range(14) if P[i]==b] for b in range(k)]
    merged=[i for i in range(14) if mask>>P[i]&1]
    blocksR=[blocksP[b] for b in range(k) if not mask>>b&1]+([merged] if merged else [])
    EP,_=stats(blocksP); ER,wR=stats(blocksR)
    return EP,ER,wR
def build5(P,mask):
    k=max(P)+1; ids={}; nxt=0; new=3
    for b in range(k):
        if mask>>b&1: ids[b]=nxt; nxt+=1
        else: ids[b]=new; new+=1
    c=[ids[b] for b in P]
    top={(0,1,0):0,(1,0,0):0,(0,1,1):1,(1,1,0):1,(1,0,1):2,(1,1,1):2}
    for a in range(8,32):
        for b in range(2):
            c.append(top[((a>>3)&1,(a>>4)&1,b)])
    return c
def level5(c):
    ids=sorted(set(c)); k=len(ids)
    A=np.array([[(-1)**par(a&x) for x in range(32)] for a in range(1,32)],dtype=np.int64)  # 31 x 32
    V=np.zeros((k,31),dtype=np.int64)
    for i,blk in enumerate(c):
        a=i//2+1; b=i&1; V[ids.index(blk)][a-1]+= (1 if b else -1)
    hyp=[np.array([1 if par(a&g)==0 else 0 for a in range(1,32)],dtype=np.int64) for g in range(1,32)]
    sM=0; sO=Fr(0)
    for y in range(1<<k):
        f=np.zeros(31,dtype=np.int64)
        for i in range(k):
            if y>>i&1: f+=V[i]
        sM+=int((f@A).max())
        best=None
        for h in hyp:
            G=(f*h)@A
            o=int(G.max()-G.min())
            best=o if best is None or o<best else best
        sO+=Fr(best,2)
    Emax=Fr(sM,1<<k); om=sO/(1<<k)
    H=Fr(1,4)+Emax/124
    pf=all(c[2*i]!=c[2*i+1] for i in range(31))
    return 13440*H, om, pf, k
for r in steps:
    P=r[6]; mask=r[5]
    EP,ER,wR=level3(P,mask)
    Hf=(144480+840*ER)/31; omf=EP-ER/4+wR/4
    H5,om5,pf,k=level5(build5(P,mask))
    print('example %s mask %d: formula (13440H5, omega5)=(%s,%s); definition=(%s,%s); pair-free %s; blocks %d; equal %s; equal to table %s; E(P)=%s E(R)=%s omega3(R)=%s'%(','.join(map(str,P)),mask,Hf,omf,H5,om5,pf,k,(Hf,omf)==(H5,om5),(Hf,omf)==(r[2],r[1]),EP,ER,wR))

# ---------- 4. the example that is not pair-free (the functions below replace those of part 3; build5 uses the top t_0 of the proof of Lemma D.10 (ii))
from fractions import Fraction as Fr
import numpy as np
def par(x): return bin(x).count('1')&1
def level3(P,mask):
    k=max(P)+1
    def stats(blocks):
        kk=len(blocks); sE=0; sW=0
        for y in range(1<<kk):
            labs=[lab for i in range(kk) if y>>i&1 for lab in blocks[i]]
            F=[sum((1 if (lab&1) else -1)*(-1 if par((lab//2+1)&z) else 1) for lab in labs) for z in range(8)]
            sE+=max(F); best=None
            for g in range(1,8):
                G=[sum((1 if (lab&1) else -1)*(-1 if par((lab//2+1)&z) else 1) for lab in labs if par((lab//2+1)&g)==0) for z in range(8)]
                o=Fr(max(G)-min(G),2); best=o if best is None or o<best else best
            sW+=best
        return Fr(sE,1<<kk), Fr(sW,1<<kk)
    blocksP=[[i for i in range(14) if P[i]==b] for b in range(k)]
    merged=[i for i in range(14) if mask>>P[i]&1]
    blocksR=[blocksP[b] for b in range(k) if not mask>>b&1]+([merged] if merged else [])
    EP,_=stats(blocksP); ER,wR=stats(blocksR)
    return EP,ER,wR
def build5(P,mask):
    k=max(P)+1; ids={}; nxt=0; new=3
    for b in range(k):
        if mask>>b&1: ids[b]=nxt; nxt+=1
        else: ids[b]=new; new+=1
    c=[ids[b] for b in P]
    top={(1,0,0):0,(0,1,0):0,(1,0,1):1,(1,1,0):1,(0,1,1):2,(1,1,1):2}   # the top t_0 of the proof of Lemma D.10 (ii)
    for a in range(8,32):
        for b in range(2): c.append(top[((a>>3)&1,(a>>4)&1,b)])
    return c
def level5(c):
    ids=sorted(set(c)); k=len(ids)
    A=np.array([[(-1)**par(a&x) for x in range(32)] for a in range(1,32)],dtype=np.int64)
    V=np.zeros((k,31),dtype=np.int64)
    for i,blk in enumerate(c): V[ids.index(blk)][i//2] += (1 if (i&1) else -1)
    hyp=[np.array([1 if par(a&g)==0 else 0 for a in range(1,32)],dtype=np.int64) for g in range(1,32)]
    sM=0; sO=Fr(0)
    for y in range(1<<k):
        f=np.zeros(31,dtype=np.int64)
        for i in range(k):
            if y>>i&1: f+=V[i]
        sM+=int((f@A).max()); best=None
        for h in hyp:
            G=(f*h)@A; o=int(G.max()-G.min()); best=o if best is None or o<best else best
        sO+=Fr(best,2)
    return 13440*(Fr(1,4)+Fr(sM,1<<k)/124), sO/(1<<k), all(c[2*i]!=c[2*i+1] for i in range(31)), k
P=[int(ch) for ch in '00000102323223']; mask=(1<<1)|(1<<2)
print('directions of level 3 with both labels in one block:', [j+1 for j in range(7) if P[2*j]==P[2*j+1]])
EP,ER,wR=level3(P,mask); Hf=(144480+840*ER)/31; omf=EP-ER/4+wR/4
c5=build5(P,mask); H5,om5,pf,k=level5(c5)
print('e3(P)=%s e3(P/S)=%s omega3(P/S)=%s'%(EP,ER,wR))
print('formula: 13440H5=%s omega5=%s K5=%s (%.6f)'%(Hf,omf,Hf-Fr(141,62)*omf,float(Hf-Fr(141,62)*omf)))
print('definition at level 5: 13440H5=%s omega5=%s K5=%s; pair-free %s; blocks %d'%(H5,om5,H5-Fr(141,62)*om5,pf,k))
print('K5 > 4673313/992:', H5-Fr(141,62)*om5>Fr(4673313,992), ' omega5 < 27/16:', om5<Fr(27,16))
print('blocks of the class labels:', sorted(set(c5[14:])), ' level-5 string:', ''.join(map(str,c5)))
print('decimals', float(Fr(4673877,992)), float(Fr(9395193,1984)), float(Fr(4679751,992)))
