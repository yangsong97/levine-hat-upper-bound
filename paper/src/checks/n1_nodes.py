#!/usr/bin/env python3
# n1_nodes.py : for every node of level 6 in the given files, count the half-placed directions
# (exactly one of the two labels placed) and the directions with both labels in one block.
# Usage: n1_nodes.py ZIP:member ... | n1_nodes.py FILE ...
# Node formats read: a line (or the part of a line after '|') "6 v0 ... v125" with v = block number or -1;
# a token of 126 characters from [0-9A-Za-z.] (block string, '.' = unplaced).
import sys,re,zipfile,hashlib,fnmatch
def nodes_of(text):
    out=[]
    for line in text.split('\n'):
        part=line.split('|')[-1].split()
        if len(part)==127 and part[0]=='6':
            try: out.append([int(x) for x in part[1:]]); continue
            except ValueError: pass
        for tok in line.split():
            if len(tok)==126 and re.fullmatch(r'[0-9A-Za-z.]+',tok):
                out.append([-1 if c=='.' else ord(c) for c in tok])
    return out
def stat(v):
    half=sum(1 for a in range(63) if (v[2*a]<0)!=(v[2*a+1]<0))
    pair=sum(1 for a in range(63) if v[2*a]>=0 and v[2*a]==v[2*a+1])
    return half,pair
tot=[0,0,0,0]
print('%-78s %6s %9s %9s %9s  %s'%('file','nodes','with half','half dirs','with pair','sha256 of the file'))
for arg in sys.argv[1:]:
    if ':' in arg:
        z,m=arg.split(':',1); zf=zipfile.ZipFile(z)
        names=[n for n in zf.namelist() if fnmatch.fnmatch(n,m)]
        items=[(z.split('/docs/')[-1]+':'+n,zf.read(n)) for n in sorted(names)]
    else:
        items=[(arg,open(arg,'rb').read())]
    if len(items)>3:  # many members: one summary line
        N=[];h=hashlib.sha256()
        for n,b in items: N+=nodes_of(b.decode('utf-8','replace')); h.update(hashlib.sha256(b).hexdigest().encode())
        items2=[(arg.split('/docs/')[-1]+' (%d members; hash of the member hashes)'%len(items),None,N,h.hexdigest())]
    else:
        items2=[(n,b,nodes_of(b.decode('utf-8','replace')),hashlib.sha256(b).hexdigest()) for n,b in items]
    for n,b,N,hh in items2:
        st=[stat(v) for v in N]
        wh=sum(1 for h,p in st if h); hd=sum(h for h,p in st); wp=sum(1 for h,p in st if p)
        print('%-78s %6d %9d %9d %9d  %s'%(n,len(N),wh,hd,wp,hh))
        tot[0]+=len(N);tot[1]+=wh;tot[2]+=hd;tot[3]+=wp
print('TOTAL nodes %d, with a half-placed direction %d, half-placed directions %d, with both labels of a direction in one block %d'%tuple(tot))
