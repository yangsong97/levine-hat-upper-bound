import re,hashlib,os,glob
p='/home/factory-user/work/hats/paper/aF2-pairs-EF.tex'
s=open(p).read()
D='/tmp/aF2/'
Q4='010123020404030515150525454535'
F1=open(D+'theorem-F-nodes/F1.txt').read().strip(); F2=open(D+'theorem-F-nodes/F2.txt').read().strip()
tt=re.findall(r'\\texttt\{([0-9.]{20,})\}',s)
def node(path,line):
    t=open(path).read().split('\n')[line-1].split()[1:]
    return ''.join('.' if x=='-1' else x for x in t)
ET=node(D+'theorem-E-nodes/e_class_nodes_80.nodes.txt',1)
F1T=node(D+'theorem-F-nodes/f_class_nodes_100.nodes.txt',1); F2T=node(D+'theorem-F-nodes/f_class_nodes_100.nodes.txt',60)
assert Q4 in tt and F1 in tt and F2 in tt
assert ET[:62] in tt and ET[62:] in tt, 'ET'
assert F1T[:62]==F1 and F2T[:62]==F2 and F1T[62:]==F2T[62:] and F1T[62:] in tt
ref=''.join((Q4[2*((a&15)-1)+b] if a&15 else '.') for a in range(1,32) for b in (0,1)); assert ref in tt and ref==ET[:62]
def bl(st):
    d={}
    for i,ch in enumerate(st): d.setdefault(ch,[]).append('(%d,%d)'%(i//2+1,i&1))
    return d
flat=s.replace('\\,',' ').replace('\\ ',' ')
for nm,st in (('Q4',Q4),('F1',F1),('F2',F2)):
    for k,v in bl(st).items():
        assert ' '.join(v) in flat, (nm,k)
print('strings and block tables agree with the data')
known=set()
S=__import__('os').environ['HATS_FOLDER']
for root,ds,fs in os.walk(S):
    for f in fs:
        if root.split('/')[-1] in ('structure','verification2','reductions','designs'):
            pth=os.path.join(root,f)
            if os.path.getsize(pth)<20_000_000: known.add(hashlib.sha256(open(pth,'rb').read()).hexdigest())
for root,ds,fs in os.walk(D):
    for f in fs: known.add(hashlib.sha256(open(os.path.join(root,f),'rb').read()).hexdigest())
shas=re.findall(r'\\sha\{([0-9a-f]{64})\}',s)
print('sha in tex',len(shas),'unknown',[x for x in shas if x not in known])
rows=re.findall(r'\\file\{([^}]*)\}[^&\n]*&([0-9, ]+)&\\sha\{([0-9a-f]{64})\}',s)
bad=[]
for f,b,h in rows:
    cands=[S+f]+glob.glob(D+'*/'+f)+glob.glob(D+'*/*/'+f)
    ok=False
    for c in cands:
        if os.path.exists(c) and os.path.getsize(c)==int(b.split(', ')[0].replace(',','')) and hashlib.sha256(open(c,'rb').read()).hexdigest()==h: ok=True
    if not ok: bad.append((f,b))
print('rows',len(rows),'bad',bad)
print('nonascii',set(ch for ch in s if ord(ch)>127))
print('envs', {e:s.count('\\begin{%s}'%e) for e in ['theorem','lemma','proposition','corollary','definition','remark','computation','proof','provenance','table','longtable']})
print('labels', re.findall(r'\\label\{([^}]*)\}',s))
refs=set(re.findall(r'\\ref\{([^}]*)\}',s)); labs=set(re.findall(r'\\label\{([^}]*)\}',s))
print('external refs', sorted(refs-labs))
