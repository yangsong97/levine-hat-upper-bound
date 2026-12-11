# half placed directions of the class nodes with a free label (ED, F1D, F2D) and of all other class nodes
D='/tmp/aF2/'
def nodes(path):
    out=[]
    for ln in open(path):
        t=ln.split()
        if not t: continue
        assert t[0]=='6' and len(t)==127
        out.append([int(x) for x in t[1:]])
    return out
def half(nd):
    return [a for a in range(1,64) if (nd[2*(a-1)]<0)!=(nd[2*(a-1)+1]<0)]
def both(nd):
    return [a for a in range(1,64) if nd[2*(a-1)]>=0 and nd[2*(a-1)]==nd[2*(a-1)+1]]
E=nodes(D+'theorem-E-nodes/e_class_nodes_80.nodes.txt'); F=nodes(D+'theorem-F-nodes/f_class_nodes_100.nodes.txt'); F21=nodes(D+'theorem-F-nodes/f2_f1_classes.nodes.txt')
free={'E':{2:(33,0),3:(33,1),4:(40,0),5:(40,1),6:(41,0),7:(41,1)},'F':{}}
for base in (0,59):
    for k,(a,b) in enumerate([(33,0),(33,1),(36,0),(36,1),(37,0),(37,1)]): free['F'][2+base+k]=(a,b)
for name,L in (('E',E),('F',F)):
    cnt=0
    for i,nd in enumerate(L,1):
        h=half(nd); assert not both(nd)
        if i in free[name]:
            a,b=free[name][i]
            assert h==[a] and nd[2*(a-1)+b]<0 and nd[2*(a-1)+1-b]>=0,(name,i,h)
            cnt+=1
        else: assert h==[],(name,i,h)
    print(name,len(L),'nodes; nodes with a free label:',cnt,'each with exactly one half placed direction, that of the free label; no other node has one; no direction with both labels in one block')
assert all(half(nd)==[] and not both(nd) for nd in F21); print('F2F1',len(F21),'nodes: no half placed direction')
