P='/home/factory-user/work/hats/paper/'
def rep(f,old,new,cnt=1):
    s=open(P+f).read()
    assert s.count(old)==cnt,(f,old[:70],s.count(old))
    s=s.replace(old,new)
    open(P+f,'w').write(s)
rep('checks/aJ-tpl-3.tex',
r'''M designs/tests/structure-theorem-data.zip :: treecheck_twisted.out | stored output of \texttt{treecheck} on the 128 files''',
r'''M designs/tests/structure-theorem-data.zip :: treecheck_twisted.out | stored output of \texttt{treecheck} on the 128 files
M designs/tests/structure-theorem-data.zip :: typeB_r32.out | stored output of \texttt{typeB} on the 384 nodes of type B (no line with the threshold)
M designs/tests/structure-theorem-data.zip :: twisted_r32.out | stored output of \texttt{typeB} on the 128 twisted nodes (first line: threshold 4725/1)''')
print('ok')
