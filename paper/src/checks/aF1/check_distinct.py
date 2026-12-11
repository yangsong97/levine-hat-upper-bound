# check_distinct.py : in the structure agent's lists no two lines have the same node (blocks renamed by first appearance), over all g.
D='/tmp/f1/'
import glob
def norm(s):
    ren={}; return ''.join('.' if ch=='.' else str(ren.setdefault(ch,len(ren))) for ch in s)
for name in ('pairs6_out.txt','qtop6_out.txt','dpat_DT.txt','dpat_QD.txt'):
    p=glob.glob(D+'**/'+name,recursive=True)[0]; n=0; S=set(); G=set()
    for l in open(p):
        t=l.split()
        if not t: continue
        s=t[-1]
        if len(s)!=126:
            # "6 asg..." format
            i=t.index('6',1) if '6' in t[1:] else None
            raise SystemExit('format '+name+' '+l[:80])
        n+=1; S.add(norm(s)); G.add((t[0],norm(s)))
    print(name,'lines',n,'distinct nodes',len(S),'distinct (g,node)',len(G))
