from fractions import Fraction as Fr
import itertools, random, hashlib
# ---------- constants
def beta(j): return Fr(1, 2*(2**j-1)*(2**j-2))
U=13440
print("13440 beta_j:", {j: U*beta(j) for j in range(2,11)})
G=Fr(589,2)
k5=(G-224)/31; k6=k5-U*beta(6); k7=k6-U*beta(7)
print("kappa5,6,7", k5,k6,k7)
print("13440*31*beta5", U*31*beta(5))
def Gam(D): return 224+31*U*sum(beta(j) for j in range(6,D+1))
for D in range(6,13): print("Gamma",D,Gam(D), float(Gam(D)), Gam(D)>=G)
print("589*5201031", 589*5201031, "2*1532050112", 2*1532050112)
s710=U*sum(beta(j) for j in range(7,11)); print("sum7..10", s710, float(s710), "kappa6", float(k6), s710>=k6)
print(" cross:", k6.numerator*s710.denominator, s710.numerator*k6.denominator)
s79=U*sum(beta(j) for j in range(7,10)); print("sum7..9", s79, float(s79), s79>=k6)
s810=U*sum(beta(j) for j in range(8,11)); print("sum8..10", s810, float(s810), "kappa7", float(k7), s810>=k7)
print(" cross:", 3161*53743987, 7307296*23622)
print("k7+b7", k7+U*beta(7), Fr(3161+160*62,23622), 103*127, 186*127, 381*62)
print("c_{4,10}", U*sum(beta(j) for j in range(5,11)), float(U*sum(beta(j) for j in range(5,11))))
print("final frac", Fr(1785064249,5079674880), float(Fr(1785064249,5079674880)))
# ---------- brute force definitions
def dot(a,x): return bin(a&x).count('1')&1
class Inst:
    def __init__(s,d):
        s.d=d; s.m=2**d; s.labels=[(a,b) for a in range(1,s.m) for b in (0,1)]; s.n=len(s.labels)
        s.idx={l:i for i,l in enumerate(s.labels)}
        s.cov=[[1 if (dot(a,x)^b)==1 else 0 for x in range(s.m)] for (a,b) in s.labels]
        s.hyp=[[a for a in range(1,s.m) if dot(a,w)==0] for w in range(1,s.m)]
def blocks_of(part):
    bl={}
    for i,b in enumerate(part): bl.setdefault(b,[]).append(i)
    return list(bl.values())
def kept_sets(part):
    bl=blocks_of(part); k=len(bl)
    for mask in range(1<<k):
        Uset=[]
        for j in range(k):
            if mask>>j&1: Uset+=bl[j]
        yield Uset
def H(I,part):
    tot=0; cnt=0
    for Us in kept_sets(part):
        c=[0]*I.m
        for i in Us:
            cv=I.cov[i]
            for x in range(I.m): c[x]+=cv[x]
        tot+=max(c); cnt+=1
    return Fr(tot,cnt*I.n)
def osc_sub(I,Us,dirs):
    ds=set(dirs); c=[0]*I.m
    for i in Us:
        if I.labels[i][0] in ds:
            cv=I.cov[i]
            for x in range(I.m): c[x]+=cv[x]
    return max(c)-min(c)
def omega(I,part):
    tot=0; cnt=0
    for Us in kept_sets(part):
        tot+=min(osc_sub(I,Us,T) for T in I.hyp); cnt+=1
    return Fr(tot,cnt)
def randinv(d):
    while True:
        rows=[random.randrange(1,2**d) for _ in range(d)]
        # check invertible: columns images of basis
        imgs=set()
        span={0}
        ok=True
        for r in rows:
            if r in span: ok=False;break
            span|={s^r for s in span}
        if ok: return rows   # L(e_i)=rows[i]
def applyL(rows,a):
    r=0
    for i,v in enumerate(rows):
        if a>>i&1: r^=v
    return r
def restrict(I,Ilow,part,w):
    # transport: choose random linear bijection tau from T u {0} to F^{d-1}
    T=[a for a in range(1,I.m) if dot(a,w)==0]
    # basis of T
    basis=[]; span={0}
    for a in T:
        if a not in span:
            basis.append(a); span|={s^a for s in span}
    rows=randinv(I.d-1)
    tau={0:0}
    for coeffs in range(1,2**(I.d-1)):
        a=0;t=0
        for i in range(I.d-1):
            if coeffs>>i&1: a^=basis[i]; t^=rows[i]
        tau[a]=t
    q=[None]*Ilow.n
    for a in T:
        for b in (0,1):
            q[Ilow.idx[(tau[a],b)]]=part[I.idx[(a,b)]]
    return q
def randpart(n,k): 
    return [random.randrange(k) for _ in range(n)]
random.seed(12345)
I={d:Inst(d) for d in (1,2,3,4)}
def avgH(d,part): 
    return sum(H(I[d-1],restrict(I[d],I[d-1],part,w)) for w in range(1,2**d))/(2**d-1)
# tests L2, L5, Theorem 1, Theorem 2, transport independence
viol=0; ntest=0; eqL5=0
for d,N in ((2,150),(3,150),(4,12)):
    for _ in range(N):
        p=randpart(I[d].n, random.choice([2,3,4,5,6]))
        h=H(I[d],p); om=omega(I[d],p)
        rs=[restrict(I[d],I[d-1],p,w) for w in range(1,2**d)]
        hs=[H(I[d-1],r) for r in rs]
        av=sum(hs)/len(hs)
        ntest+=1
        if not h<=av: viol+=1
        if not h<=av-beta(d)*om: viol+=1
        if h==av-beta(d)*om: eqL5+=1
        # transport independence
        r2=restrict(I[d],I[d-1],p,1)
        if H(I[d-1],r2)!=hs[0]: viol+=1
        if d>=3:
            oms=[omega(I[d-1],r) for r in rs]
            if omega(I[d-1],r2)!=oms[0]: viol+=1
            if any(om<o for o in oms): viol+=1
            c=Fr(random.randrange(0,5),7)
            rhs=sum(hh-(c+beta(d))*oo for hh,oo in zip(hs,oms))/len(hs)
            if not h-c*om<=rhs: viol+=1
print("L2/L5/Thm1/Thm2/transport tests:",ntest,"violations",viol,"equalities in L5",eqL5)
# Lemma O
viol=0;nt=0
for d,N in ((2,100),(3,100),(4,10)):
    for _ in range(N):
        p=randpart(I[d].n, random.choice([2,3,4,5]))
        rows=randinv(d); u=random.randrange(2**d); s=random.randrange(2)
        q=[None]*I[d].n
        for (a,b) in I[d].labels:
            q[I[d].idx[(applyL(rows,a), b^dot(u,a)^s)]]=p[I[d].idx[(a,b)]]
        nt+=1
        if H(I[d],p)!=H(I[d],q): viol+=1
        if omega(I[d],p)!=omega(I[d],q): viol+=1
print("Lemma O tests:",nt,"violations",viol)
# Lemma S0
viol=0;nt=0
for d,N in ((2,200),(3,200),(4,15)):
    for _ in range(N):
        p=randpart(I[d].n, random.choice([1,2,3,4]))
        a=random.randrange(1,2**d)
        i0=I[d].idx[(a,0)]; i1=I[d].idx[(a,1)]
        p[i1]=p[i0]
        q=list(p); q[i0]=100; q[i1]=101
        nt+=1
        if H(I[d],q)<H(I[d],p): viol+=1
print("Lemma S0 tests:",nt,"violations",viol)
# half-placed node question at d=2 and d=3: node = all labels except (a,1) placed
def setparts(n):
    def rec(i,cur,k):
        if i==n: yield list(cur); return
        for b in range(k+1):
            cur.append(b); yield from rec(i+1,cur,max(k,b+1)); cur.pop()
    yield from rec(0,[],0)
d=2; found=0; total=0
for base in setparts(5):
    # labels order: put (a,1) with a=3 last (index 5)
    vals={}
    k=max(base)+1
    for b in range(k+1):
        vals[b]=H(I[2],base+[b])
    home=base[4]  # block of (3,0)
    best_pf=max(v for b,v in vals.items() if b!=home)
    total+=1
    if vals[home]>best_pf: found+=1; ex=(base,home,vals[home],best_pf)
print("d=2 half-placed nodes:",total,"with non-pair-free completion strictly above all pair-free completions:",found, ex if found else "")
random.seed(7); found=0; total=0; ex=None
for _ in range(3000):
    base=randpart(13, random.choice([2,3,4,5]))
    home=base[12]
    k=max(base)+1
    vh=H(I[3],base+[home])
    best=max(H(I[3],base+[b]) for b in range(k+1) if b!=home)
    total+=1
    if vh>best: found+=1; ex=(base,home,vh,best)
print("d=3 random half-placed nodes:",total,"found",found, ex if found else "")
