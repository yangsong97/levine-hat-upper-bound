import re
P='/home/factory-user/work/hats/paper/'
L=[l for l in open(P+'artifacts.sha256').read().split('\n') if l]
n=len(L); b=sum(int(l.split('  ')[1]) for l in L)
num=lambda x: f"{x:,}".replace(',','{,}')
s=open(P+'s10-repro.tex').read()
s2,k=re.subn(r'A manifest with the sha256 of [0-9{},]+ files \([0-9{},]+ bytes\)', lambda m: 'A manifest with the sha256 of %s files (%s bytes)'%(num(n),num(b)), s)
assert k==1
open(P+'s10-repro.tex','w').write(s2)
print('manifest files',n,'bytes',b)
