import itertools, hashlib, sys
def par(x): return bin(x).count('1') & 1
Q4='010123020404030515150525454535'
F={1:'01012304141404012526011404041402121303707171701505061671707071',2:'01012304141404012526011404041402070703247474340705060774546474'}
# --- stabiliser of Q4* in G_4, elements g(a,b) = (La, b+u.a+s)
t4=frozenset(frozenset(i for i in range(30) if Q4[i]==ch) for ch in set(Q4))
nst=0; nst_noex=0; ngl=0
for cols in itertools.product(range(1,16),repeat=4):
    img=[0]*16
    for x in range(16):
        r=0
        for k in range(4):
            if x>>k&1: r^=cols[k]
        img[x]=r
    if len(set(img))!=16: continue
    ngl+=1
    for u in range(16):
        for s in (0,1):
            pm=[2*(img[i//2+1]-1)+((i&1)^par(u&(i//2+1))^s) for i in range(30)]
            # quick test on block 0
            if frozenset(frozenset(pm[i] for i in blk) for blk in t4)==t4:
                nst+=1; nst_noex+= (s==0)
print('GL(4,2)',ngl,'|G_4|',ngl*32,'stabiliser of Q4*',nst,'without exchange',nst_noex,'images',ngl*32//nst,'affine images',ngl*16//max(nst_noex,1))
# --- node files
D='/tmp/aF2/'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def nodes(p):
    out=[]
    for l in open(p):
        t=l.split(); assert t[0]=='6' and len(t)==127
        out.append([int(x) for x in t[1:]])
    return out
def idx(p): 
    out=[]
    for l in open(p):
        kv=dict(x.split('=',1) for x in l.split() if '=' in x); kv['_']=l.split(); out.append(kv)
    return out
E=nodes(D+'theorem-E-nodes/e_class_nodes_80.nodes.txt'); EI=idx(D+'theorem-E-nodes/e_class_nodes_80.idx')
print('E nodes',len(E), sha(D+'theorem-E-nodes/e_class_nodes_80.nodes.txt'))
for f in ['e_top_classes','e_d_classes','e_bstar_classes','e_e_classes','e_universal']:
    print(f, sha(D+'theorem-E-nodes/%s.nodes.txt'%f), sum(1 for _ in open(D+'theorem-E-nodes/%s.nodes.txt'%f)))
cat=b''.join(open(D+'theorem-E-nodes/%s.nodes.txt'%f,'rb').read() for f in ['e_top_classes','e_d_classes','e_bstar_classes','e_e_classes'])
print('80 = concatenation:', hashlib.sha256(cat).hexdigest()==sha(D+'theorem-E-nodes/e_class_nodes_80.nodes.txt'))
def lab(s):
    a,b=s.strip('()').split(','); return 2*(int(a)-1)+int(b)
from collections import Counter
stat=Counter()
for k,(nd,ix) in enumerate(zip(E,EI)):
    # N_E contained with same numbers
    for a in range(1,32):
        a4=a&15
        for b in (0,1):
            v=nd[2*(a-1)+b]
            if a4: assert v==int(Q4[2*(a4-1)+b]), (k,a,b)
    pl=sum(1 for v in nd if v>=0); nb=len(set(v for v in nd if v>=0))
    assert pl==int(ix['placed_labels']) and nb==int(ix['blocks'])
    assert all(not(nd[2*i]>=0 and nd[2*i]==nd[2*i+1]) for i in range(63))
    half=[i for i in range(63) if (nd[2*i]>=0)!=(nd[2*i+1]>=0)]
    mode=ix['_'][2]
    stat[(mode,pl,nb)]+=1
    if mode=='ED':
        fl=lab(ix['second_free']); home=int(ix['second_free_home'].replace('block',''))
        assert nd[fl]<0 and nd[fl^1]>=0 and nd[fl^1]!=home and half==[fl//2]
        et=E[0][:]; assert et[fl]==home; et[fl]=-1; assert et==nd
        print('ED',k+1,ix['second_free'],'home',home,'partner block',nd[fl^1],'children',nb-2+1, 'g',ix['g'])
    else: assert half==[] or mode=='EE', (k,half)
    if mode=='EE' and half: stat['EE half']+=1
print(sorted(stat.items(), key=str))
print('ET node:', ''.join('.' if v<0 else str(v) for v in E[0]))
print('N_E   :', ''.join('.' if v<0 else str(v) for v in nodes(D+'theorem-E-nodes/e_universal.nodes.txt')[0]))
print('g of ET', EI[0]['g'], [ (ix['_'][2],ix['g']) for ix in EI[:20]])
FN=nodes(D+'theorem-F-nodes/f_class_nodes_100.nodes.txt'); FI=idx(D+'theorem-F-nodes/f_class_nodes_100.idx')
F96=nodes(D+'theorem-F-nodes/f_class_nodes_96.nodes.txt')
print('F nodes',len(FN),len(F96), sha(D+'theorem-F-nodes/f_class_nodes_100.nodes.txt'), sha(D+'theorem-F-nodes/f_class_nodes_96.nodes.txt'))
assert F96==[nd for k,nd in enumerate(FN) if k+1 not in (24,25,83,84)]
order=['f1_t','f1_d','f1_q','f1_e','f1_f1','f1_f2','f2_t','f2_d','f2_q','f2_e','f2_f2']
cat=b''.join(open(D+'theorem-F-nodes/%s_classes.nodes.txt'%f,'rb').read() for f in order)
print('100 = concatenation:', hashlib.sha256(cat).hexdigest()==sha(D+'theorem-F-nodes/f_class_nodes_100.nodes.txt'))
stat=Counter(); starts={}
for k,(nd,ix) in enumerate(zip(FN,FI)):
    lst=ix['_'][2]; starts.setdefault(lst,k+1)
    a=int(lst[1]); s=F[a]
    assert all(nd[i]==int(s[i]) for i in range(62)), k
    pl=sum(1 for v in nd if v>=0); nb=len(set(v for v in nd if v>=0))
    assert pl==int(ix['placed_labels']) and nb==int(ix['blocks'])
    assert all(not(nd[2*i]>=0 and nd[2*i]==nd[2*i+1]) for i in range(63))
    half=[i for i in range(63) if (nd[2*i]>=0)!=(nd[2*i+1]>=0)]
    stat[(lst,pl,nb)]+=1
    if lst.endswith('D'):
        fl=lab(ix['second_free']); home=int(ix['second_free_home'].replace('block',''))
        ft=FN[starts['F%dT'%a]-1][:]; assert ft[fl]==home; ft[fl]=-1; assert ft==nd
        assert nd[fl]<0 and nd[fl^1]>=0 and nd[fl^1]!=home and half==[fl//2]
        print(lst,k+1,ix['second_free'],'home',home,'partner block',nd[fl^1],'children',nb-2+1,'g',ix['g'])
    else: assert half==[], (k,half)
    if 'needed' in ix and ix['needed']=='no': print('not needed: line',k+1,lst,'class',ix['_'][1],'exchanged',ix['exchanged_class'])
print('starts',starts)
print(sorted(stat.items()))
for a in (1,2): print('F%dT node:'%a, ''.join('.' if v<0 else str(v) for v in FN[starts['F%dT'%a]-1]))
# unplaced counts
print('unplaced range F', min(126-int(ix['placed_labels']) for ix in FI), max(126-int(ix['placed_labels']) for ix in FI))
for f in ['SHA256SUMS.txt']:
    pass
import subprocess
print(subprocess.run('cd /tmp/aF2/theorem-E-nodes && sha256sum -c SHA256SUMS.txt 2>&1 | grep -v ": OK" | head; cd ../theorem-F-nodes && sha256sum -c SHA256SUMS.txt 2>&1 | grep -v ": OK" | head; cd ../theorem-E-logs && sha256sum -c SHA256SUMS.txt 2>&1 | grep -v ": OK"|head',shell=True,capture_output=True,text=True).stdout or 'all SHA256SUMS OK')
