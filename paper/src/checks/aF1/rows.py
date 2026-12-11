names=['P0','P1','P2','P3','P4','P5','P6','P7','P8','P9','P10','P11','P12','P13','U0','U1','U2','U3','U4']
L=[l.strip() for l in open('/tmp/f1/nineteen.txt')]
assert len(L)==19 and all(len(x)==126 for x in L)
for n,s in zip(names,L):
    print(r"%s & \texttt{%s}\\*" % (n, s[:62]))
    print(r" & \texttt{%s}\\" % (s[62:]))
import collections
for n,s in zip(names,L):
    c=collections.Counter(ch for ch in s if ch!='.')
    pd=sum(1 for d in range(63) if s[2*d]!='.' or s[2*d+1]!='.')
    half=sum(1 for d in range(63) if (s[2*d]=='.')!=(s[2*d+1]=='.'))
    print(n, 'placed labels',sum(c.values()),'dirs',pd,'half',half,'blocks',len(c),sorted(c.items()))
