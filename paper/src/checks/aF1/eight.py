
def par(x): return bin(x).count('1')&1
YT={1:(0,1),3:(2,3),4:(0,2),5:(1,2),6:(1,3),7:(0,3)}
def mk(p,f1,f2,f3,e):
    Y=[0,0,0,0]
    for a in range(1,32):
        al=par(a&f1)|(par(a&f2)<<1)|(par(a&f3)<<2)
        if al in YT:
            for b in (0,1): Y[YT[al][par(a&p)^b^e]]|=1<<(2*(a-1)+b)
    return tuple(sorted(Y))
ref=mk(0,4,8,16,0); out=[]
for f1 in range(1,32):
  for f2 in range(1,32):
    if f2==f1: continue
    for f3 in range(1,32):
      if f3 in (f1,f2,f1^f2): continue
      if mk(0,f1,f2,f3,0)[0:0]!=(): pass
      for p in range(32):
        for e in (0,1):
          if mk(p,f1,f2,f3,e)==ref: out.append((p,f1,f2,f3,e))
print(sorted(out))
