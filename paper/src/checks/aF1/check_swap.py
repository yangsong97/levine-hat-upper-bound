# check_swap.py : the 195 classes of the mode DD in dpat_DD_classes.txt, the exchange table logs_swap_DD.txt, and the 124 published nodes.
import collections
D='/tmp/f1/universal-nodes-D/universal-nodes-D/'
DIG='0123456789abcdefghijklmnopqrstuvwxyz'
swap={}
for l in open(D+'logs_swap_DD.txt'):
    t=l.split()
    if t and t[0]=='QUERY': swap[int(t[1])]=int(t[2])
assert len(swap)==195 and all(0<=v<195 for v in swap.values())
print('classes',len(swap),'involution',all(swap[swap[c]]==c for c in swap),'fixed',sum(1 for c in swap if swap[c]==c),'pairs',sum(1 for c in swap if swap[c]>c))
for mode,cf,nf in (('DT','dpat_DT_classes.txt','d_top_classes.nodes.txt'),('QD','dpat_QD_classes.txt','bstar_d_classes.nodes.txt'),('DD','dpat_DD_classes.txt','d_d_classes.nodes.txt')):
    kept=[]; n=0; cases=0
    for l in open(D+cf):
        t=l.split(); c=int(t[0]); kv=dict(x.split('=') for x in t[1:-1]); cases+=int(kv['cases']); n+=1
        if mode=='DD' and swap[c]<c: continue
        kept.append('6 '+' '.join(str(-1 if ch=='.' else DIG.index(ch)) for ch in t[-1]))
    pub=[l.strip() for l in open(D+nf) if l.strip()]
    print(mode,'classes in the class file',n,'cases',cases,'kept',len(kept),'equal to the node file line by line:',kept==pub)
