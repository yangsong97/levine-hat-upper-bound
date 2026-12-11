import sys, collections
sys.path.insert(0,'/home/factory-user/v2work')
F1="01012304141404012526011404041402121303707171701505061671707071"
F2="01012304141404012526011404041402070703247474340705060774546474"
def blocks(s):
    d=collections.defaultdict(list)
    for i,ch in enumerate(s): d[ch].append(i)
    return d
def lab(i): return (i//2+1, i%2)
def dot(a,b): return bin(a&b).count('1')&1
for name,s in (("F1",F1),("F2",F2)):
    bl=blocks(s); size={ch:len(v) for ch,v in bl.items()}
    print(name,"block sizes",sorted(size.values(),reverse=True), {ch:size[ch] for ch in sorted(size)})
    # pair-free
    pf=all(s[2*(a-1)]!=s[2*(a-1)+1] for a in range(1,32))
    inv1=collections.Counter(tuple(sorted((size[s[2*(a-1)]],size[s[2*(a-1)+1]]))) for a in range(1,32))
    print("  pair-free",pf,"pair size multiset",sorted(inv1.items()))
    # restrictions to T_w: labels with a.w=0
    inv2=collections.Counter()
    for w in range(1,32):
        r=[s[2*(a-1)+b] for a in range(1,32) if dot(a,w)==0 for b in (0,1)]
        c=collections.Counter(r)
        inv2[tuple(sorted(c.values(),reverse=True))]+=1
    print("  restriction block-size vectors:")
    for k,v in sorted(inv2.items()): print("    ",k,v)
    # per-direction: number of classes {a: a.d=const?}  -- classes of a point hyperplane d.x=0: labels (a,b) and (a+d, b') pairs
    # class = {(a,b),(a^d,b)} for a not in {0,d}; (a,b) and (a^d,b) agree on hyperplane d.x=0
    inv3=collections.Counter()
    for d in range(1,32):
        unbroken=0; broken=0
        for a in range(1,32):
            if a==d or (a^d)<a: continue
            for b in (0,1):
                if s[2*(a-1)+b]==s[2*((a^d)-1)+b]: unbroken+=1
                else: broken+=1
        inv3[(unbroken,broken)]+=1
        if broken<=5: print("   d",d,"unbroken",unbroken,"broken",broken)
    print("  per point hyperplane {d.x=0} (unbroken, broken) classes:",sorted(inv3.items()))
    inv4=collections.Counter()
    for d in range(1,32):
        unbroken=0; broken=0
        for a in range(1,32):
            if a==d or (a^d)<a: continue
            for b in (0,1):
                if s[2*(a-1)+b]==s[2*((a^d)-1)+(1-b)]: unbroken+=1
                else: broken+=1
        inv4[(unbroken,broken)]+=1
        if broken<=5: print("   d(x=1 side)",d,"unbroken",unbroken,"broken",broken)
    print("  per point hyperplane {d.x=1}:",sorted(inv4.items()))
