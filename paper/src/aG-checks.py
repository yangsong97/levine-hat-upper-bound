# aG-checks.py : small exact checks for Appendix G (tree certificates), run by the author of the appendix.
# Usage: python3 aG-checks.py [DIR] [SHARED]
#   DIR (optional) = the directory "selftest" of verification2/ladder-check-packet.zip (unzipped); it holds the one-entry
#   streams UV02.txt and PAIR02.txt used in part 3.  Without DIR part 3 is skipped.
#   SHARED (optional) = the shared folder (the directory that contains verification2/ and designs/).  With it, part 8 reads the
#   2 x 1,306 stored records of the checker treechk6 (Verifier 2's own run and the 24 machines).  Without it part 8 is skipped.
#   Parts 8 and 9 were added for the revision of 2026-11-18 (after the review): 8 counts on the records; 9 arithmetic of Section G.8.
# Exact arithmetic only (Python integers and Fraction; numpy integer arrays for sums of +-1 over 64 points).  About 3 seconds.
# Parts: 1 tops and constants k; 2 Theorem P on random partitions; 3 rule (D) on two sample entries; 3b Theorem 5 against
# brute force at level 3; 4 rule (P) on the test vectors of reductions/rule-P-record.md; 5 rule (R) on the vectors of
# reductions/rule-R-record.md; 6 arithmetic identities; 7 Lemma G.12 (structure of a top) in its epsilon form.
import itertools, random, re, sys, os
SELFTEST = sys.argv[1] if len(sys.argv) > 1 else None
from fractions import Fraction as Fr
import numpy as np
random.seed(12345)
def par(x): return bin(x).count('1') & 1
PTS = range(64)
# s[(a,b)][x] = +1 if label covers x (a.x+b=1) else -1
def svec(a,b): return np.array([1 if (par(a&x)^b)==1 else -1 for x in PTS], dtype=np.int64)
S = {(a,b): svec(a,b) for a in range(1,64) for b in (0,1)}

# ---------- 1. tops: the 8 tops, Q_z, x*_z, k table
def classes(p,u,v):
    cl = {}
    for a in range(1,64):
        au,av = par(a&u), par(a&v)
        if not (au or av): continue
        for b in (0,1):
            c = 2*(au+2*av-1) + (par(a&p)^b)
            cl.setdefault(c,[]).append((a,b))
    return cl
def plane_pts(p,u,v): return [p, p^u, p^v, p^u^v]
def tops():
    out=[]
    cs = list(range(6))
    def rec(rem, cur):
        if not rem: out.append(cur); return
        c = rem[0]
        for d in rem[1:]:
            if d//2 != c//2:
                rec([e for e in rem if e not in (c,d)], cur+[(c,d)])
    rec(cs, [])
    return out
T = tops()
assert len(T)==8, len(T)
def check_top_tables(p,u,v):
    cl = classes(p,u,v); pts = plane_pts(p,u,v)
    assert all(len(cl[c])==16 for c in range(6))
    q = {c: [int(S[cl[c][0]][x]) for x in pts] for c in range(6)}
    for c in range(6):
        for l in cl[c]: assert [int(S[l][x]) for x in pts]==q[c]
        # whole class sums to 16*[x in plane]*q_c(x)
        tot = sum(S[l] for l in cl[c])
        for x in PTS:
            assert tot[x] == (16*q[c][pts.index(x)] if x in pts else 0)
    kvals = {}
    for t in T:
        for perm in itertools.permutations(range(3)):
            home = {}
            for i,(c,d) in enumerate(t): home[c]=perm[i]; home[d]=perm[i]
            xs = {}
            for z in itertools.product((0,1),repeat=3):
                Q = [sum(q[c][i] for c in range(6) if z[home[c]]) for i in range(4)]
                if z in ((0,0,0),(1,1,1)): assert Q==[0,0,0,0]
                else:
                    assert sorted(Q)==[-2,0,0,2]; xs[z]=Q.index(2)
            for c in range(6):
                m = home[c]
                num = sum((1-2*z[m])*q[c][xs[z]] for z in xs)   # 16*(kappa - 1/8)
                kap_out = Fr(num,16)+Fr(1,8)
                kvals.setdefault('out',set()).add(-8*kap_out)
                for j in range(3):
                    if j==m: continue
                    kap = Fr(sum((z[j]-z[m])*q[c][xs[z]] for z in xs),8)
                    kvals.setdefault('in',[]).append(-8*kap)
    return kvals
kv = check_top_tables(0,1,2)
assert kv['out']=={Fr(1)}, kv['out']
from collections import Counter
cnt = Counter(kv['in']); assert set(cnt)=={Fr(2),Fr(4)} and cnt[Fr(2)]==cnt[Fr(4)], cnt
kv2 = check_top_tables(37,11,52); assert kv2['out']=={Fr(1)} and set(kv2['in'])=={Fr(2),Fr(4)}
print("1. tops: 8 tops; Q_z in {2,0,0,-2} for the six non-constant patterns, 0 for 000,111; k=1 outside, k in {2,4} inside (equally often): OK")

# ---------- 2. Theorem P on random partitions (exact)
def Emax(blocks, restrict=None):
    # blocks: list of lists of labels; returns E max_x fhat as Fraction
    k = len(blocks)
    vec = [sum((S[l] for l in B), np.zeros(64,dtype=np.int64)) for B in blocks]
    tot = 0
    for zz in range(1<<k):
        f = np.zeros(64,dtype=np.int64)
        for i in range(k):
            if zz>>i & 1: f = f+vec[i]
        tot += int(f.max())
    return Fr(tot, 1<<k)
def test_thmP(ntests):
    eq=0; strict=0
    for it in range(ntests):
        while True:
            p = random.randrange(64); u = random.randrange(1,64); v = random.randrange(1,64)
            if u!=v: break
        cl = classes(p,u,v); pts = plane_pts(p,u,v)
        q = {c: [int(S[cl[c][0]][x]) for x in pts] for c in range(6)}
        t = random.choice(T); perm = random.choice(list(itertools.permutations(range(3))))
        home = {}
        for i,(c,d) in enumerate(t): home[c]=perm[i]; home[d]=perm[i]
        nextra = random.randrange(0,5)
        nb = 3+nextra
        blocks = [[] for _ in range(nb)]
        nL = random.choice([0,1,1,2,3,5,8])
        allcl = [(l,c) for c in range(6) for l in cl[c]]
        L = random.sample(allcl, nL)
        Lset = {l for l,_ in L}
        for l,c in allcl:
            if l not in Lset: blocks[home[c]].append(l)
        xs = {}
        for z in itertools.product((0,1),repeat=3):
            if z in ((0,0,0),(1,1,1)): continue
            Q = [sum(q[c][i] for c in range(6) if z[home[c]]) for i in range(4)]
            xs[z]=pts[Q.index(2)]
        K = Fr(0)
        for l,c in L:
            m = home[c]
            dest = random.choice([j for j in range(nb) if j!=m] + ['new'])
            if dest=='new':
                blocks.append([l]); k = Fr(-sum((1-2*z[m])*int(S[l][xs[z]]) for z in xs)-2,2)
            else:
                blocks[dest].append(l)
                if dest<3: k = Fr(-sum((z[dest]-z[m])*int(S[l][xs[z]]) for z in xs))
                else: k = Fr(-sum((1-2*z[m])*int(S[l][xs[z]]) for z in xs)-2,2)
            assert k in (1,2,4); K += k
        sub = [(a,b) for a in range(1,64) if not (par(a&u) or par(a&v)) for b in (0,1)]
        assert len(sub)==30
        where = {}
        for l in sub:
            j = random.randrange(len(blocks)+1)
            if j==len(blocks): blocks.append([l])
            else: blocks[j].append(l)
        blocks = [B for B in blocks]
        assert all(len(B)>0 for B in blocks[:3])
        blocks2 = [B for B in blocks if B]
        E6 = Emax(blocks2)
        # residual P'
        Y = [l for B in blocks[:3] for l in B if l in sub]
        Pp = ([Y] if Y else []) + [[l for l in B if l in sub] for B in blocks[3:]]
        Pp = [B for B in Pp if B]
        E4 = Emax(Pp)
        rhs = 24 - K/8 + E4/4
        assert E6 <= rhs, (E6, rhs)
        if nL<=1: assert E6==rhs, (E6,rhs,nL)
        if E6==rhs: eq+=1
        else: strict+=1
        H6 = 3360 + Fr(160,3)*E6
        H4 = Fr(1,4)+E4/60
        assert H6 <= 4440 + 800*H4 - Fr(20,3)*K
        assert E4 <= Fr(51,8)   # uses max H_4 = 57/160 (not proven here; just observed)
    return eq, strict
eq, strict = test_thmP(120)
print("2. Theorem P on 120 random partitions (random plane, top, 0..8 defects, random sub-labels): 0 violations; equalities %d, strict %d; equality in every case with |L|<=1" % (eq, strict))

# ---------- 3. Theorem 5 / rule (D): own checker on two sample entries
def check_cert(text):
    lines = text.strip().split('\n')
    blk = None; W=None; w = {}; statedN=None; statedS=None
    for ln in lines:
        f = ln.split()
        if not f: continue
        if f[0]=='blk': blk = f[1]
        elif f[0]=='W': W = int(f[1])
        elif f[0]=='w':
            a = int(f[1]); sg = f[2]
            for tok in f[3:]:
                z,val = tok.split(':'); w[(a,sg,int(z))] = int(val)
        elif f[0]=='sumPstar': statedS = int(f[1])
        elif f[0]=='N': statedN = int(f[1])
        elif f[0]=='BRANCH': return None
    names = []
    for ch in blk:
        if ch!='.' and ch not in names: names.append(ch)
    k = len(names); Kk = 1<<k
    F = []
    for a in range(1,64):
        c0, c1 = blk[2*(a-1)], blk[2*(a-1)+1]
        assert (c0=='.')==(c1=='.')      # (N1)
        if c0=='.': F.append(a)
    bf = [np.zeros(64,dtype=np.int64) for _ in range(k)]
    for a in range(1,64):
        for b in (0,1):
            ch = blk[2*(a-1)+b]
            if ch!='.': bf[names.index(ch)] += S[(a,b)]
    for (a,sg,z),val in w.items():
        assert a in F and 0<=z<Kk and 0<=val<=W            # (C1)
    def wt(a,sg,z): return w.get((a,sg,z),0)
    chi = {a: np.array([1 if par(a&x)==0 else -1 for x in PTS]) for a in F}
    sumP = 0
    for z in range(Kk):
        Pz = sum((bf[i] for i in range(k) if z>>i&1), np.zeros(64,dtype=np.int64))
        Ps = int(Pz.max()); sumP += Ps
        for x in PTS:
            g2 = Ps-int(Pz[x]); assert g2>=0 and g2%2==0
            tot = sum(wt(a,'+' if chi[a][x]==1 else '-',z) for a in F)
            assert 2*tot <= W*g2, ('C2 fails', z, x)       # (C2)
    sumL = 0
    for a in F:
        best = None
        cands = []
        for i in range(k):
            for j in range(k):
                if i!=j:
                    cands.append(4*(sum(wt(a,'+',z) for z in range(Kk) if (z>>i&1) and not (z>>j&1)) + sum(wt(a,'-',z) for z in range(Kk) if not (z>>i&1) and (z>>j&1))))
            cands.append(2*(sum(wt(a,'+',z) for z in range(Kk) if z>>i&1) + sum(wt(a,'-',z) for z in range(Kk) if not z>>i&1)))
            cands.append(2*(sum(wt(a,'-',z) for z in range(Kk) if z>>i&1) + sum(wt(a,'+',z) for z in range(Kk) if not z>>i&1)))
        cands.append(sum(wt(a,'+',z)+wt(a,'-',z) for z in range(Kk)))
        assert len(cands)==k*k+k+1
        sumL += min(cands)
    N = 2*W*sumP + len(F)*Kk*W - sumL
    return k, len(F), W, sumP, N, statedS, statedN, 3360+Fr(80*N, 3*Kk*W)
for name in (('UV02','PAIR02') if SELFTEST else ()):
    txt = open(os.path.join(SELFTEST, '%s.txt' % name)).read()
    r = check_cert(txt)
    assert r[3]==r[5] and r[4]==r[6], r
    print("3. rule (D), own checker on the one-entry stream %s: k=%d |F|=%d W=%d sumPstar=%d N=%d (equal to the stated values), bound %s = %.6f" % ((name,)+r[:5]+(r[7], float(r[7]))))

# brute-force test of Theorem 5 at level 3 (tiny): random nodes, random feasible weights W=1 found greedily, all completions
def level_test(d, ntests):
    m = 1<<d; n = 2*(m-1)
    def sv(a,b): return [1 if (par(a&x)^b)==1 else -1 for x in range(m)]
    viol = 0; eqc = 0; below_trivial=0
    for it in range(ntests):
        dirs = list(range(1,m)); nf = random.randrange(1,3)
        F = random.sample(dirs, nf)
        k = random.randrange(1,4)
        placed = [(a,b) for a in dirs if a not in F for b in (0,1)]
        while True:
            asg = {l: random.randrange(k) for l in placed}
            if len(set(asg.values()))==k: break
        Kk = 1<<k
        P = [[sum(sv(a,b)[x] for (a,b) in placed if z>>asg[(a,b)]&1) for x in range(m)] for z in range(Kk)]
        Ps = [max(P[z]) for z in range(Kk)]
        # weights W=1: for each z choose greedily weights in {0,1} with (C2)
        w = {}
        for z in range(Kk):
            g = [(Ps[z]-P[z][x])//2 for x in range(m)]
            load = [0]*m
            cand = [(a,sg) for a in F for sg in (1,-1)]
            random.shuffle(cand)
            for (a,sg) in cand:
                pts = [x for x in range(m) if (1 if par(a&x)==0 else -1)==sg]
                if all(load[x]+1<=g[x] for x in pts):
                    for x in pts: load[x]+=1
                    w[(a,sg,z)] = 1
        def wt(a,sg,z): return w.get((a,sg,z),0)
        sumL = 0
        for a in F:
            c = []
            for i in range(k):
                for j in range(k):
                    if i!=j: c.append(4*(sum(wt(a,1,z) for z in range(Kk) if (z>>i&1) and not (z>>j&1)) + sum(wt(a,-1,z) for z in range(Kk) if not (z>>i&1) and (z>>j&1))))
                c.append(2*(sum(wt(a,1,z) for z in range(Kk) if z>>i&1)+sum(wt(a,-1,z) for z in range(Kk) if not z>>i&1)))
                c.append(2*(sum(wt(a,-1,z) for z in range(Kk) if z>>i&1)+sum(wt(a,1,z) for z in range(Kk) if not z>>i&1)))
            c.append(sum(wt(a,1,z)+wt(a,-1,z) for z in range(Kk)))
            sumL += min(c)
        N = 2*sum(Ps) + nf*Kk - sumL
        bound = Fr(1,4)+Fr(N,4*n*Kk)
        if sumL>0: below_trivial+=1
        # all completions: free labels each to old block 0..k-1 or new blocks (set partitions of the rest)
        free = [(a,b) for a in F for b in (0,1)]
        best = Fr(0)
        def rec(i, asg2, nnew):
            nonlocal best
            if i==len(free):
                nb = k+nnew
                tot = 0
                full = dict(asg); full.update(asg2)
                vec = [[0]*m for _ in range(nb)]
                for (a,b),blkid in full.items():
                    s_ = sv(a,b)
                    for x in range(m): vec[blkid][x]+=s_[x]
                for zz in range(1<<nb):
                    f = [0]*m; cntU = 0
                    for bi in range(nb):
                        if zz>>bi&1:
                            for x in range(m): f[x]+=vec[bi][x]
                    cntU = sum(1 for l,bi in full.items() if zz>>bi&1)
                    tot += max((cntU+f[x])//2 for x in range(m))     # number of kept labels covering x
                H = Fr(tot, n*(1<<nb))
                if H>best: best=H
                return
            for bi in range(k+nnew+1):
                asg2[free[i]] = bi
                rec(i+1, asg2, nnew + (1 if bi==k+nnew else 0))
            del asg2[free[i]]
        rec(0, {}, 0)
        if bound < best: viol += 1
        if bound == best: eqc += 1
    return viol, eqc, below_trivial
v3 = level_test(3, 150)
print("3b. Theorem 5 against brute force at level 3 (150 random nodes, 1 or 2 free directions, 1 to 3 blocks, all completions, pair-free or not, H_3 from its definition): bound below the true maximum in %d cases; equal in %d; below the trivial bound in %d" % v3)

# ---------- 4. rule (P): own implementation on the vectors of the source
def rule_p(blk, p,u,v,h, theta):
    if len(set(h))!=3 or any(h.count(c)!=2 for c in set(h)) or h[0]==h[1] or h[2]==h[3] or h[4]==h[5]: return ('X',None)
    X = sorted(set(h)); home = [X.index(c) for c in h]
    cl = classes(p,u,v); pts = plane_pts(p,u,v)
    q = {c: [int(S[cl[c][0]][x]) for x in pts] for c in range(6)}
    xs = {}
    for z in itertools.product((0,1),repeat=3):
        if z in ((0,0,0),(1,1,1)): continue
        Q = [sum(q[c][i] for c in range(6) if z[home[c]]) for i in range(4)]
        if sorted(Q)!=[-2,0,0,2]: return ('X',None)
        xs[z] = pts[Q.index(2)]
    nL=nF=0; K=0
    for c in range(6):
        for (a,b) in cl[c]:
            ch = blk[2*(a-1)+b]
            if ch=='.': nF+=1
            elif ch==h[c]: pass
            else:
                nL+=1; m = home[c]
                if ch in X:
                    j = X.index(ch); K += -sum((z[j]-z[m])*int(S[(a,b)][xs[z]]) for z in xs)
                else:
                    K += (-sum((1-2*z[m])*int(S[(a,b)][xs[z]]) for z in xs)-2)//2
    if nL+nF>8: return ('X',(nL,nF))
    b0 = Fr(14175-20*K,3)
    if b0<=theta: return ('B',b0,nL,nF)
    if nL==0 and (nF==0 or Fr(14155,3)<=theta): return ('E',b0,nL,nF)
    return ('N',b0,nL,nF)
V1 = "010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212"
V2 = "010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..0102.........."
V3 = "010212..310212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212"
V5 = "010212..310012..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212......12"
V11= "01....0223322030....033220022320322302..3003..2302203203....3002233220..0330..3220022330....03..3003..2032230203....3023022032"
assert len(V1)==len(V2)==len(V3)==len(V5)==len(V11)==126
h='010212'
assert rule_p(V1,0,1,2,h,Fr(4725))[:2]==('B',Fr(4725)) and rule_p(V1,0,1,2,h,Fr(4724))[0]=='E' and rule_p(V1,0,1,2,h,Fr(4700))[0]=='E'
assert rule_p(V2,0,1,2,h,Fr(4725))[0]=='B' and rule_p(V2,0,1,2,h,Fr(14061085,2976))[0]=='E' and rule_p(V2,0,1,2,h,Fr(14155,3))[0]=='E' and rule_p(V2,0,1,2,h,Fr(14154,3))[0]=='N' and rule_p(V2,0,1,2,h,Fr(4725))[2:]==(0,8)
assert rule_p(V3,0,1,2,h,Fr(14155,3))==('B',Fr(14155,3),1,0) and rule_p(V3,0,1,2,h,Fr(14154,3))[0]=='N'
V4a = V3[:8]+'1'+V3[9:]; V4b = V3[:8]+'2'+V3[9:]
assert rule_p(V4a,0,1,2,h,Fr(14095,3))[:2]==('B',Fr(14095,3)) and rule_p(V4a,0,1,2,h,Fr(14094,3))[0]=='N'
assert rule_p(V4b,0,1,2,h,Fr(14135,3))[:2]==('B',Fr(14135,3)) and rule_p(V4b,0,1,2,h,Fr(14134,3))[0]=='N'
assert rule_p(V5,0,1,2,h,Fr(14075,3))==('B',Fr(14075,3),2,4) and rule_p(V5,0,1,2,h,Fr(14074,3))[0]=='N'
assert rule_p(V1,0,1,2,'010122',Fr(4725))[0]=='X'
assert rule_p(V1,0,1,4,h,Fr(4725))==('X',(32,16))
assert rule_p(V11,37,11,52,'302023',Fr(14155,3))==('B',Fr(14155,3),1,2) and rule_p(V11,37,11,52,'302023',Fr(14154,3))[0]=='N'
print("4. rule (P): own implementation reproduces the statements of the source on V1, V2, V3, V4 (both), V5, V7, V9, V11")

# ---------- 5. rule (R): the two valid vectors and V3 of the source
def rule_r(blk,p,u,v,D):
    blocks=[]
    for a in D:
        assert par(a&u) or par(a&v)
        for b in (0,1):
            c = blk[2*(a-1)+b]; assert c!='.'
            if c not in blocks: blocks.append(c)
    if len(blocks)!=3: return None
    plane = plane_pts(p,u,v); Ssum=0; ok=True; Ms=[]; outs=[]
    for z in ((1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1)):
        P = np.zeros(64,dtype=np.int64)
        for a in D:
            for b in (0,1):
                if z[blocks.index(blk[2*(a-1)+b])]: P += S[(a,b)]
        M = max(int(P[x]) for x in plane); o = max(int(P[x]) for x in PTS if x not in plane)
        Ms.append(M); outs.append(o)
        if o > M-16: ok=False
        Ssum += M
    return ok, Ms, outs, Fr(10335+20*Ssum+80*(48-len(D)),3)
R1 = "010212..310212..010212..010212..010212..010212..010212..010212..010212......10..010212..01......010212..........010212........"
D1 = [1,2,3,6,7,9,10,11,13,14,15,17,18,19,21,22,23,25,26,27,29,30,31,33,34,35,41,42,43,45,49,50,51,57,58,59]
r = rule_r(R1,0,1,2,D1); assert r[0] and r[1]==[24]*6 and r[2]==[8]*6 and r[3]==4725, r
R2 = V3
D2 = [a for a in range(1,64) if a%4!=0 and a!=5]
r = rule_r(R2,0,1,2,D2); assert len(D2)==47 and r[0] and sorted(r[1])==[31,31,31,31,32,32] and r[3]==4725, r
R3 = "010212..310212..010212..010212..010212..010212..010212..010212..010212..........010212..........010212..........010212........"
D3 = [1,2,3,6,7,9,10,11,13,14,15,17,18,19,21,22,23,25,26,27,29,30,31,33,34,35,41,42,43,49,50,51,57,58,59]
r = rule_r(R3,0,1,2,D3); assert not r[0]
print("5. rule (R): vectors V1 (M_z=24, outside 8, bound 4725), V2 (S=188, bound 4725) valid, V3 fails (R2)")

# ---------- 6. arithmetic
assert Fr(13440,2*126)==Fr(160,3) and Fr(13440,4*126)==Fr(80,3)
S_=Fr(7); c_=Fr(5)
assert 3360+Fr(160,3)*(S_/8+c_/2+Fr(51,32)) == Fr(10335,3)+Fr(20,3)*S_+Fr(80,3)*c_
assert 3360+Fr(160,3)*(24+Fr(51,32))==4725
assert 60*(Fr(57,160)-Fr(1,4))==Fr(51,8)
assert 3360+Fr(160,3)*24 + Fr(160,3)*Fr(1,4)*60*(Fr(57,160)-Fr(1,4)) == 4725 and 3360+1280-200==4440 and 4440+800*Fr(57,160)==4725
assert 4725-Fr(20,3)==Fr(14155,3) and 4725-Fr(40,3)==Fr(14135,3) and 4725-Fr(80,3)==Fr(14095,3)
for th in (Fr(98410111,20832),Fr(32802409,6944),Fr(264553,56),Fr(98417321,20832),Fr(787352267,166656)):
    assert Fr(14155,3) <= th < 4725
print("6. arithmetic identities: OK; 14155/3 <= each of the five thresholds < 4725")
print("14155/3 =", float(Fr(14155,3)), " thresholds:", [float(x) for x in (Fr(98410111,20832),Fr(32802409,6944),Fr(264553,56),Fr(98417321,20832),Fr(787352267,166656))])

# ---------- 7. Lemma G.12 in its epsilon form, for all 8 tops and all 6 numberings of the pairs, plane {0,1,2,3} and a general plane
def s(a,b,x): return 1 if (par(a&x)^b)==1 else -1
def run(p,u,v):
    pts=[p,p^u,p^v,p^u^v]
    cl={}
    for a in range(1,64):
        au,av=par(a&u),par(a&v)
        if not(au or av): continue
        for b in (0,1):
            cl.setdefault((au,av,par(a&p)^b),[]).append((a,b))
    classes=list(cl)
    cov={c: frozenset(x for x in pts if s(*cl[c][0],x)==1) for c in classes}
    assert all(len(cov[c])==2 for c in classes) and len(set(cov.values()))==6
    # tops: partitions into three pairs of different types
    tops=[]
    def rec(rem,cur):
        if not rem: tops.append(cur); return
        c=rem[0]
        for d in rem[1:]:
            if (c[0],c[1])!=(d[0],d[1]): rec([e for e in rem if e not in (c,d)],cur+[(c,d)])
    rec(classes,[])
    assert len(tops)==8
    n=0
    for t in tops:
        for perm in itertools.permutations(range(3)):
            tnum={}
            for i,(c,d) in enumerate(t): tnum[c]=perm[i]; tnum[d]=perm[i]
            pair=[[c for c in classes if tnum[c]==i] for i in range(3)]
            centre=[]
            for i in range(3):
                inter=cov[pair[i][0]]&cov[pair[i][1]]; assert len(inter)==1; centre.append(next(iter(inter)))
            assert len(set(centre))==3
            q=[x for x in pts if x not in centre][0]
            sgn=[e for e in (1,-1) if all(frozenset((centre[i],centre[(i+e)%3])) in (cov[pair[i][0]],cov[pair[i][1]]) for i in range(3))]
            assert len(sgn)==1; e=sgn[0]
            for i in range(3):
                assert set((cov[pair[i][0]],cov[pair[i][1]]))=={frozenset((centre[i],q)),frozenset((centre[i],centre[(i+e)%3]))}
            def Q(z,x): return sum((1 if x in cov[c] else -1) for c in classes if z[tnum[c]])
            xs={}
            for z in itertools.product((0,1),repeat=3):
                vals=[Q(z,x) for x in pts]
                if sum(z) in (0,3): assert vals==[0,0,0,0]; continue
                if sum(z)==1:
                    i=z.index(1); exp={centre[i]:2,q:0,centre[(i+e)%3]:0,centre[(i-e)%3]:-2}; xs[z]=centre[i]
                else:
                    i=[j for j in range(3) if z[j] and z[(j+e)%3]][0]
                    exp={centre[(i+e)%3]:2,centre[i]:0,q:0,centre[(i-e)%3]:-2}; xs[z]=centre[(i+e)%3]
                assert all(Q(z,x)==exp[x] for x in pts)
            for c in classes:
                m=tnum[c]; lab=cl[c][0]
                sv={z: s(*lab,xs[z]) for z in xs}
                kout=Fr(-(2+sum((1-2*z[m])*sv[z] for z in xs)),2); assert kout==1
                kp=-sum((z[(m+e)%3]-z[m])*sv[z] for z in xs); km=-sum((z[(m-e)%3]-z[m])*sv[z] for z in xs)
                if cov[c]==frozenset((centre[m],q)): assert (kp,km)==(4,2)
                else:
                    assert cov[c]==frozenset((centre[m],centre[(m+e)%3])) and (kp,km)==(2,4)
            n+=1
    return n
print("7. Lemma G.12 (a),(b),(c) in the epsilon form: checked for", run(0,1,2), "+", run(37,11,52), "(top, numbering) pairs: OK")

# ---------- 8. (optional) the records of the checker treechk6 for the 1,306 roots: which rules occur, counts, bytes
# Usage: python3 aG-checks.py [DIR] [SHARED]   with SHARED = the shared folder (the directory that contains verification2/ and designs/)
def records_of(zf):
    out = {}
    for name in zf.namelist():
        if name.endswith('.chk'): out[os.path.basename(name)[:-4]] = zf.read(name).decode()
    return out
def tally(recs):
    import collections
    t = collections.Counter(); maxk = 0
    pats = {'inner': r"^inner nodes (\d+), leaves (\d+)", 'R': r"^nodes closed by \(R\) (\d+)", 'PB': r"^nodes closed by \(P\) with verdict B \(bounded\) (\d+)",
            'nE': r"n_E = (\d+) \(top-complete", 'S': r"^nodes closed by \(S\) (\d+)", 'SYM': r"with SYM (\d+)", 'RULEP': r"^entries with RULEP (\d+)",
            'Ndiff': r"stated N differs from mine: (\d+); whose stated sumPstar differs: (\d+)", 'bytes': r"^stream_bytes (\d+)", 'k': r"largest number of blocks at a leaf (\d+)", 'W': r"with W (\d+) \(invalid (\d+), valid but above tau (\d+)"}
    for name, txt in recs.items():
        t['records'] += 1
        if re.search(r"^VERDICT ACCEPTED", txt, re.M): t['accepted'] += 1
        if re.search(r"^root closed: YES", txt, re.M): t['root closed'] += 1
        if 'STATEMENT (n_E = 0): every pair-free completion P of the root has 13440 H_6(P) <=' in txt: t['statement, bounded form, pair-free'] += 1
        if re.search(r"^VERDICT ACCEPTED \(n_E = 0: bound for every completion\)", txt, re.M): t['driver line "bound for every completion"'] += 1
        for key, pat in pats.items():
            m = re.search(pat, txt, re.M); assert m, (name, key)
            if key == 'inner': t['inner nodes'] += int(m.group(1)); t['leaves (first count of the record)'] += int(m.group(2))
            elif key == 'Ndiff': t['stated N differs'] += int(m.group(1)); t['stated sumPstar differs'] += int(m.group(2))
            elif key == 'k': maxk = max(maxk, int(m.group(1)))
            elif key == 'W': t['entries with W'] += int(m.group(1)); t['entries with W, invalid'] += int(m.group(2)); t['entries with W, valid but above the threshold'] += int(m.group(3))
            else: t[{'R':'closed by (R)','PB':'closed by (P), verdict B','nE':'n_E','S':'closed by (S)','SYM':'entries with SYM','RULEP':'entries with RULEP','bytes':'stream bytes'}[key]] += int(m.group(1))
    t['largest number of blocks at a leaf'] = maxk
    return t
if len(sys.argv) > 2:
    import zipfile, io
    SH = sys.argv[2]
    z = zipfile.ZipFile(os.path.join(SH, 'verification2/ladder-trees-check-logs.zip'))
    inner = [n for n in z.namelist() if n.endswith('own_records.zip')][0]
    own = records_of(zipfile.ZipFile(io.BytesIO(z.read(inner))))
    fleet = {}
    for P in range(1, 25):
        fleet.update(records_of(zipfile.ZipFile(os.path.join(SH, 'designs/tests/ladder-results/ladder_part_%d_checker2.zip' % P))))
    for nm, recs in (("Verifier 2's own run", own), ("the 24 machines", fleet)):
        t = tally(recs)
        print("8. records of treechk6, %s:" % nm, ', '.join('%s %s' % (k, format(v, ',')) for k, v in t.items()))
    assert set(own) == set(fleet) and len(own) == 1306
    def root(txt): return re.search(r"^root (\S+)", txt, re.M).group(1)
    hp = pr = 0
    for nm in own:
        r = root(own[nm]); assert r == root(fleet[nm]) and len(r) == 126
        for a in range(63):
            x, y = r[2*a], r[2*a+1]
            if (x == '.') != (y == '.'): hp += 1
            if x != '.' and x == y: pr += 1
    print("8. the 1,306 root strings are the same in both sets of records; half placed directions %d, directions with both labels in one block %d" % (hp, pr))
else:
    print("8. skipped (no shared folder given)")

# ---------- 9. arithmetic of the limits paragraph of Section G.8
W = 2**57; N = 2*W*40                                   # complete partition into two blocks with sum of P*_z = 40, no free direction
Nw = (N + 2**63) % 2**64 - 2**63                        # the value of N in a signed 64-bit integer
assert Nw == -3*2**61 and Fr(3360) + Fr(80*Nw, 3*4*W) == 3040 and Fr(3360) + Fr(80*N, 3*4*W) == Fr(11680, 3)
assert 128*129//2 == 8256 and 32*33//2 == 528
assert 2*2**20*126 < 2**28 and 63*2**20 < 2**26 and 63*4*2**20 < 2**28 and 2**29*2**33 < 2**63
print("9. the stream with W = 2^57: exact bound 11680/3, with N in 64 bits 3040; 1+...+128 = 8256, 1+...+32 = 528; 2^29 W < 2^63 for W < 2^33: OK")
