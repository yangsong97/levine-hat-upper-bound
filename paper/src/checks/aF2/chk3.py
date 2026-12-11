# The two forms of kind E (Q4* or chi Q4*) on the 11 partitions of kindE_orbits5.txt and on the 13 placements
# of the reference pattern with at least one constant label in a block of its own. See aF2-notes.md, list (e).
import sys
def par(x): return bin(x).count('1')&1
Q4="010123020404030515150525454535"
def norm(s):
    ren={}; o=[]
    for ch in s:
        if ch not in ren: ren[ch]=str(len(ren))
        o.append(ren[ch])
    return ''.join(o)
def perm_from(phi,ex):
    inv=[0]*16
    for x in range(16): inv[phi(x)]=x
    pm=[0]*30
    for a in range(1,16):
        for b in range(2):
            f=lambda y: par(a&inv[y])^b^ex
            b2=f(0); a2=0
            for k in range(4): a2|=(f(1<<k)^b2)<<k
            pm[2*(a-1)+b]=2*(a2-1)+b2
    return pm
gens=[]
for t in (1,2,4,8): gens.append(perm_from(lambda x,t=t:x^t,0))
for i in range(4):
    for j in range(4):
        if i!=j: gens.append(perm_from(lambda x,i=i,j=j: x^(((x>>j)&1)<<i),0))
def orbit(s0):
    s0=norm(s0); seen={s0}; q=[s0]; k=0
    while k<len(q):
        s=q[k]; k+=1
        for pm in gens:
            t=[None]*30
            for i in range(30): t[pm[i]]=s[i]
            t=norm(''.join(t))
            if t not in seen: seen.add(t); q.append(t)
    return seen
ex=perm_from(lambda x:x,1)
t=[None]*30
for i in range(30): t[ex[i]]=Q4[i]
Q4x=''.join(t)
OD=orbit(Q4); OX=orbit(Q4x)
print("affine orbit of Q4*:",len(OD),"of chi Q4*:",len(OX),"common:",len(OD&OX))
def test(Q):
    res=[]
    for d in range(1,32):
        for c in range(2):
            ok=True
            for a in range(1,32):
                if a==d: continue
                for b in range(2):
                    if Q[2*(a-1)+b]!=Q[2*((a^d)-1)+(b^c)]: ok=False
            if not ok: continue
            W=[]
            for w in range(1,32):
                if par(d&w): continue
                span={0}
                for q in W: span|={z^q for z in span}
                if w not in span: W.append(w)
                if len(W)==4: break
            x0=0
            if c:
                x0=next(x for x in range(32) if par(d&x))
            s=[None]*30
            for a in range(1,32):
                if a==d: continue
                a4=0
                for i in range(4): a4|=par(a&W[i])<<i
                for b in range(2):
                    k=2*(a4-1)+(par(a&x0)^b)
                    ch=Q[2*(a-1)+b]
                    assert s[k] in (None,ch)
                    s[k]=ch
            s=norm(''.join(s))
            if s in OD: res.append((d,c,'direct'))
            elif s in OX: res.append((d,c,'exchanged'))
            else: res.append((d,c,'E1 only'))
    return res
nd=nx=0
for line in open('/tmp/aF2/corollary-S8E/corollary-S8E/kindE_orbits5.txt'):
    if line.startswith('#') or not line.strip(): continue
    Q=line.split()[0]
    r=test(Q)
    forms=[x for x in r if x[2]!='E1 only']
    print(Q[:20]+'...',r)
    if len(forms)==1 and forms[0][2]=='direct': nd+=1
    if len(forms)==1 and forms[0][2]=='exchanged': nx+=1
print("direct for exactly one hyperplane:",nd,"exchanged for exactly one:",nx)
# the 13 placements of the reference pattern with at least one constant label alone
ref="010123020404030515150525454535"
base=list(ref+".."+ref)
alld=0
place=[]
for p in ['0','1','2','3','4','5','x']:
    for q in ['0','1','2','3','4','5','y']:
        if p==q: continue
        if p!='x' and q!='y': continue
        place.append((p,q))
print("placements with at least one alone:",len(place))
for p,q in place:
    s=base[:]; s[30]=p; s[31]=q
    r=[x for x in test(''.join(s)) if x[2]!='E1 only']
    if r==[(16,0,'direct')]: alld+=1
print("of them direct for Pi_0 only:",alld)
