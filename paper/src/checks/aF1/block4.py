names=['P0','P1','P2','P3','P4','P5','P6','P7','P8','P9','P10','P11','P12','P13','U0','U1','U2','U3','U4']
L=[l.strip() for l in open('/tmp/f1/nineteen.txt')]
for n,s in zip(names,L):
    blocks=sorted(set(s)-{'.'})
    info=[]
    for b in blocks:
        dirs=[i//2+1 for i,ch in enumerate(s) if ch==b]
        info.append('%s:%d(outer %d)'%(b,len(dirs),sum(1 for d in dirs if d>=32)))
    half=sum(1 for d in range(63) if (s[2*d]=='.')!=(s[2*d+1]=='.'))
    print(n,' '.join(info),'half',half)
